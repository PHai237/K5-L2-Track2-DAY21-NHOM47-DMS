"""Local CVAT ZIP metadata cleanup. Dry-run by default; never contacts CVAT.

Only annotations.xml (optionally inside wrapper directories) is accepted.
The contents of metadata owner/assignee elements are cleared by byte slicing;
all bytes outside those contents, including all annotations, stay identical.
Original archives are backed up by SHA256 under .local/sanitize_exports/.
After --apply, regenerate normalize/check/compare outputs in NEW directories.
Existing review logs must be retained and reconciled by the reviewer.
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import io
import os
from pathlib import Path, PurePosixPath
import stat
import subprocess
import tempfile
from xml.parsers import expat
import zipfile


STAGES = {"before": 6, "after": 6, "overlap": 2}
BACKUPS = Path(".local/sanitize_exports/backups")
MAX_BYTES = 512 * 1024 * 1024


class UnsafeExport(Exception):
    """Only constant error codes may be shown to the user."""


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def clean_xml(data: bytes) -> tuple[bytes, int]:
    """Validate UTF-8 CVAT XML and clear only meta owner/assignee interiors."""
    try:
        data.decode("utf-8-sig")
    except UnicodeError:
        raise UnsafeExport("XML_ENCODING") from None
    parser = expat.ParserCreate()
    stack: list[str] = []
    opened: list[tuple[int, bool] | None] = []
    spans: list[tuple[int, int]] = []
    roots = []
    meta_count = 0

    def forbidden(*_args):
        raise UnsafeExport("XML_DTD_OR_ENTITY")

    def declaration(_version, encoding, _standalone):
        if encoding and encoding.lower().replace("-", "") not in ("utf8", "ascii"):
            raise UnsafeExport("XML_ENCODING")

    def start(name, attrs):
        nonlocal meta_count
        if ":" in name or any(k == "xmlns" or k.startswith("xmlns:") for k in attrs):
            raise UnsafeExport("XML_NAMESPACE")
        if not stack:
            roots.append(name)
        if stack == ["annotations"] and name == "meta":
            meta_count += 1
        target = stack[:2] == ["annotations", "meta"] and name in ("owner", "assignee")
        marker = None
        if target:
            # CVAT identity fields have no attributes. Refuse unfamiliar forms
            # rather than leaving a potential identity in an attribute behind.
            if attrs:
                raise UnsafeExport("IDENTITY_ATTRIBUTES")
            index = parser.CurrentByteIndex
            end = data.index(b">", index) + 1
            marker = (end, data[index:end].rstrip().endswith(b"/>"))
        opened.append(marker)
        stack.append(name)

    def end(_name):
        marker = opened.pop()
        if marker and not marker[1]:
            spans.append((marker[0], parser.CurrentByteIndex))
        stack.pop()

    parser.StartElementHandler = start
    parser.EndElementHandler = end
    parser.XmlDeclHandler = declaration
    parser.StartDoctypeDeclHandler = forbidden
    parser.EntityDeclHandler = forbidden
    parser.ExternalEntityRefHandler = forbidden
    try:
        parser.Parse(data, True)
    except (expat.ExpatError, ValueError):
        raise UnsafeExport("INVALID_XML") from None
    if roots != ["annotations"] or meta_count != 1:
        raise UnsafeExport("NOT_CVAT_XML")

    # Nested identity elements are covered by their outermost span.
    outer = []
    for first, last in sorted(spans, key=lambda s: (s[0], -s[1])):
        if not outer or first >= outer[-1][1]:
            outer.append((first, last))
    result = data
    changed = 0
    for first, last in reversed(outer):
        if last > first:
            result = result[:first] + result[last:]
            changed += 1
    return result, changed


def read_archive(blob: bytes):
    """CRC-check every entry; reject anything beyond one annotation XML."""
    if len(blob) > MAX_BYTES:
        raise UnsafeExport("ZIP_SIZE_LIMIT")
    try:
        with zipfile.ZipFile(io.BytesIO(blob)) as archive:
            infos = archive.infolist()
            if sum(i.file_size for i in infos) > MAX_BYTES:
                raise UnsafeExport("ZIP_SIZE_LIMIT")
            seen = set()
            files = []
            directories = []
            for info in infos:
                name = info.filename
                parts = name.rstrip("/").split("/")
                if (not name or "\\" in name or ":" in name
                        or any(ord(c) < 32 for c in name)
                        or any(p in ("", ".", "..") for p in parts)
                        or name.casefold().rstrip("/") in seen):
                    raise UnsafeExport("ZIP_UNSAFE_PATH")
                seen.add(name.casefold().rstrip("/"))
                mode = stat.S_IFMT(info.external_attr >> 16)
                if mode not in (0, stat.S_IFDIR if info.is_dir() else stat.S_IFREG):
                    raise UnsafeExport("ZIP_SPECIAL_ENTRY")
                if info.flag_bits & 1:
                    raise UnsafeExport("ZIP_ENCRYPTED")
                if info.is_dir():
                    if info.file_size:
                        raise UnsafeExport("ZIP_EXTRA_CONTENT")
                    directories.append(name)
                else:
                    files.append(info)
            if len(files) != 1 or PurePosixPath(files[0].filename).name != "annotations.xml":
                raise UnsafeExport("ZIP_EXTRA_CONTENT")
            parents = {str(p) + "/" for p in PurePosixPath(files[0].filename).parents if str(p) != "."}
            if any(d not in parents for d in directories):
                raise UnsafeExport("ZIP_EXTRA_CONTENT")
            if archive.testzip() is not None:
                raise UnsafeExport("ZIP_CRC")
            return infos, archive.comment, files[0].filename, archive.read(files[0])
    except (zipfile.BadZipFile, RuntimeError, NotImplementedError, EOFError, ValueError, OSError):
        raise UnsafeExport("INVALID_ZIP") from None


def cleaned_archive(blob: bytes) -> tuple[bytes, int]:
    infos, comment, xml_name, original = read_archive(blob)
    cleaned, count = clean_xml(original)
    if not count:
        return blob, 0
    output = io.BytesIO()
    with zipfile.ZipFile(output, "w") as archive:
        archive.comment = comment
        for info in infos:
            archive.writestr(copy.copy(info), cleaned if info.filename == xml_name else b"")
    candidate = output.getvalue()
    new_infos, new_comment, new_name, new_xml = read_archive(candidate)
    # Exact byte equality after erasing ONLY the allowed metadata contents is
    # stronger than comparing normalized geometry or reserialized XML trees.
    if (new_name != xml_name or new_comment != comment
            or [i.filename for i in new_infos] != [i.filename for i in infos]
            or new_xml != cleaned or clean_xml(new_xml) != (cleaned, 0)):
        raise UnsafeExport("ANNOTATION_CHANGED")
    return candidate, count


def ensure_backup_location(root: Path, destination: Path):
    expected = root / BACKUPS
    # Never follow junctions/symlinks into submission or another location.
    if expected.resolve() != expected or destination.resolve() != destination:
        raise UnsafeExport("BACKUP_UNSAFE_PATH")
    ignored = subprocess.run(
        ["git", "-C", str(root), "check-ignore", "--quiet", "--no-index", "--",
         destination.relative_to(root).as_posix()],
        capture_output=True, check=False,
    )
    if ignored.returncode != 0:
        raise UnsafeExport("BACKUP_NOT_GITIGNORED")


def backup_path(root: Path, path: Path, original: bytes) -> Path:
    """Keep every version of the same source filename under its own digest."""
    return root / BACKUPS / path.relative_to(root) / (digest(original) + ".zip")


def preserve_backup(root: Path, path: Path, original: bytes) -> Path:
    backup = backup_path(root, path, original)
    ensure_backup_location(root, backup)
    if backup.exists() and not backup.is_file():
        raise UnsafeExport("BACKUP_PATH_CONFLICT")
    try:
        # A previous interrupted attempt may already have saved this exact ZIP.
        # Validate and reuse it without requesting write access to that file.
        if not backup.exists():
            backup.parent.mkdir(parents=True, exist_ok=True)
            try:
                with backup.open("xb") as stream:
                    stream.write(original)
                    stream.flush()
                    os.fsync(stream.fileno())
            except FileExistsError:
                # Another process may have created it after the existence check.
                # Its bytes must still pass the same verification below.
                pass
    except FileExistsError:
        raise UnsafeExport("BACKUP_PATH_CONFLICT") from None
    except OSError:
        raise UnsafeExport("BACKUP_WRITE_FAILED") from None
    try:
        saved = backup.read_bytes()
    except OSError:
        raise UnsafeExport("BACKUP_READ_FAILED") from None
    if saved != original:
        raise UnsafeExport("BACKUP_MISMATCH")
    read_archive(saved)
    return backup


def apply_one(root: Path, path: Path, original: bytes, cleaned: bytes):
    if path.read_bytes() != original:
        raise UnsafeExport("SOURCE_CHANGED")
    preserve_backup(root, path, original)
    try:
        fd, temporary = tempfile.mkstemp(prefix=".sanitize-", suffix=".tmp", dir=path.parent)
    except OSError:
        raise UnsafeExport("OUTPUT_CREATE_FAILED") from None
    try:
        try:
            with os.fdopen(fd, "wb") as stream:
                stream.write(cleaned)
                stream.flush()
                os.fsync(stream.fileno())
        except OSError:
            raise UnsafeExport("OUTPUT_WRITE_FAILED") from None
        if Path(temporary).read_bytes() != cleaned:
            raise UnsafeExport("OUTPUT_MISMATCH")
        read_archive(Path(temporary).read_bytes())
        if path.read_bytes() != original:
            raise UnsafeExport("SOURCE_CHANGED")
        try:
            os.replace(temporary, path)
        except OSError:
            raise UnsafeExport("SOURCE_REPLACE_FAILED") from None
    finally:
        Path(temporary).unlink(missing_ok=True)


def run(root: Path, apply: bool = False) -> int:
    root = root.resolve()
    plans = []
    errors = 0
    total = 0
    print("APPLY" if apply else "DRY-RUN")
    # No archive names, XML values, or raw exceptions in terminal output.
    for stage, expected in STAGES.items():
        folder = root / "exports" / stage
        paths = []
        if folder.is_symlink() or folder.resolve() != folder:
            print(f"{stage}: ERROR EXPORT_UNSAFE_PATH")
            errors += 1
            continue
        if not folder.exists():
            print(f"{stage}: MISSING (0/{expected})")
            continue
        if not folder.is_dir():
            print(f"{stage}: ERROR EXPORT_NOT_DIRECTORY")
            errors += 1
            continue
        def walk_error(_error):
            raise UnsafeExport("EXPORT_UNREADABLE")
        try:
            for directory, dirs, files in os.walk(folder, onerror=walk_error):
                if any((Path(directory) / d).resolve() != Path(directory) / d for d in dirs):
                    raise UnsafeExport("EXPORT_UNSAFE_PATH")
                paths.extend(Path(directory) / f for f in files if f.lower().endswith(".zip"))
        except (UnsafeExport, OSError):
            print(f"{stage}: ERROR EXPORT_UNREADABLE")
            errors += 1
        print(f"{stage}: ZIP={len(paths)}/{expected}" + (" INCOMPLETE" if len(paths) != expected else ""))
        for index, path in enumerate(sorted(paths), 1):
            total += 1
            try:
                if path.resolve() != path or not path.is_file():
                    raise UnsafeExport("ZIP_UNSAFE_PATH")
                original = path.read_bytes()
                cleaned, count = cleaned_archive(original)
                if count:
                    backup = backup_path(root, path, original)
                    ensure_backup_location(root, backup)
                    plans.append((path, original, cleaned))
                print(f"{stage}: ZIP#{index:03d} " + (f"WOULD_CLEAN fields={count}" if count else "CLEAN") + " CRC_OK ANNOTATION_IDENTICAL")
            except UnsafeExport as exc:
                print(f"{stage}: ZIP#{index:03d} ERROR {exc}")
                errors += 1
            except Exception:
                print(f"{stage}: ZIP#{index:03d} ERROR PROCESSING_FAILED")
                errors += 1
    print(f"SUMMARY zip={total} need_cleanup={len(plans)} errors={errors}")
    if errors:
        print("BLOCKED: no ZIP written.")
        return 1
    if apply:
        written = 0
        try:
            for path, original, cleaned in plans:
                apply_one(root, path, original, cleaned)
                written += 1
        except UnsafeExport as exc:
            print(f"ERROR APPLY_FAILED code={exc} written={written}; backups retained; rerun dry-run.")
            return 1
        except Exception:
            print(f"ERROR APPLY_FAILED code=UNEXPECTED_IO written={written}; backups retained; rerun dry-run.")
            return 1
        print(f"UPDATED={written}; originals backed up under .local/sanitize_exports/backups/.")
        if written:
            print("SHA256 changed. Rerun normalize, check, compare into NEW output directories; retain review logs.")
    else:
        print("No files written. Use --apply after reviewing this result.")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true", help="Back up and atomically replace validated ZIPs locally.")
    args = parser.parse_args()
    try:
        return run(Path(__file__).resolve().parents[1], args.apply)
    except Exception:
        print("ERROR RUN_FAILED (details suppressed to protect personal metadata)")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
