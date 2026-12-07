"""Only synthetic XML/ZIPs in temporary repositories; no CVAT connection."""
import io
from pathlib import Path
import stat
import subprocess
import xml.etree.ElementTree as ET
import zipfile

import pytest

from scripts import sanitize_exports as s


IDENTITY = b"<username>SYNTHETIC_ACCOUNT</username><email>fixture@example.invalid</email>"
XML = (b'<?xml version="1.0" encoding="UTF-8"?>\r\n<annotations><version>1.1</version>'
       b'<meta><task><name>day21-g03-state-g03-c1</name><owner>' + IDENTITY +
       b'</owner><assignee>' + IDENTITY + b'</assignee><labels><label><name>face_state</name>'
       b'<attributes><attribute><name>owner</name></attribute></attributes></label></labels>'
       b'<segments><segment><assignee>' + IDENTITY + b'</assignee></segment></segments>'
       b'</task></meta>\r\n<track id="0" label="face_state" group_id="47">'
       b'<box frame="3" xtl="1.50" ytl="2" xbr="10" ybr="20" outside="0">'
       b'<attribute name="driver_id">drv-g03</attribute><attribute name="owner">KEEP</attribute>'
       b'</box></track><image id="4" name="g03-c1.png" width="100" height="100">'
       b'<skeleton label="mattrai" group_id="47"><points label="14" frame="4" '
       b'points="12.345,67.89" occluded="1" outside="0"/></skeleton></image></annotations>')


def zip_bytes(xml=XML, extras=(), wrapper=False):
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
        if wrapper:
            z.writestr("labels/", b"")
        info = zipfile.ZipInfo("labels/annotations.xml" if wrapper else "annotations.xml", (2020, 1, 2, 3, 4, 6))
        info.compress_type = zipfile.ZIP_DEFLATED
        info.external_attr = (stat.S_IFREG | 0o600) << 16
        z.writestr(info, xml)
        for name, data in extras:
            z.writestr(name, data)
    return buf.getvalue()


@pytest.fixture
def root(tmp_path):
    subprocess.run(["git", "init", "--quiet", str(tmp_path)], check=True, capture_output=True)
    (tmp_path / ".gitignore").write_text("/.local/sanitize_exports/\n", encoding="utf-8")
    return tmp_path


def put(root, stage="before", name="export.zip", blob=None):
    path = root / "exports" / stage / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(zip_bytes() if blob is None else blob)
    return path


def test_exact_annotation_bytes_and_archive_metadata():
    original = zip_bytes(wrapper=True)
    cleaned, count = s.cleaned_archive(original)
    assert count == 3
    assert s.digest(cleaned) != s.digest(original)
    with zipfile.ZipFile(io.BytesIO(original)) as old, zipfile.ZipFile(io.BytesIO(cleaned)) as new:
        expected = XML.replace(IDENTITY, b"")
        assert new.read("labels/annotations.xml") == expected
        assert new.testzip() is None
        for a, b in zip(old.infolist(), new.infolist()):
            assert (a.filename, a.date_time, a.external_attr, a.compress_type, a.extra, a.comment) == (
                b.filename, b.date_time, b.external_attr, b.compress_type, b.extra, b.comment)
        # Independent tree comparison for every non-meta element.
        before = ET.fromstring(XML)
        after = ET.fromstring(expected)
        before.remove(before.find("meta"))
        after.remove(after.find("meta"))
        assert ET.tostring(before) == ET.tostring(after)
        assert after.find("track/box/attribute[@name='owner']").text == "KEEP"
    assert s.cleaned_archive(cleaned) == (cleaned, 0)


@pytest.mark.parametrize("owner", [b"<owner/>", b"<owner></owner>", b"<owner />"])
def test_already_empty_is_byte_identical(owner):
    xml = b"<annotations><meta>" + owner + b"</meta></annotations>"
    blob = zip_bytes(xml)
    assert s.cleaned_archive(blob) == (blob, 0)


def test_unicode_cdata_comments_and_nested_metadata():
    content = "<username>Tài khoản giả lập</username><!--fixture--><![CDATA[fixture@example.invalid]]>".encode()
    xml = b'\xef\xbb\xbf<annotations><meta><project><owner>' + content + b'<assignee>nested</assignee></owner></project></meta></annotations>'
    cleaned, count = s.clean_xml(xml)
    assert count == 1
    assert cleaned == b'\xef\xbb\xbf<annotations><meta><project><owner></owner></project></meta></annotations>'
    assert s.clean_xml(cleaned) == (cleaned, 0)


@pytest.mark.parametrize("extra", ["image.jpg", "video.mp4", "readme.txt", "labels.json", "images/", "extra.xml", "../outside", "/absolute", "a\\b", "a:stream", "a//b", "a/./b"])
def test_extra_or_unsafe_members_rejected(extra):
    with pytest.raises(s.UnsafeExport):
        s.cleaned_archive(zip_bytes(extras=[(extra, b"")]))


@pytest.mark.parametrize("xml", [
    b"<annotations>", b"<other/>", b"<annotations/>",
    b"<annotations><meta/><meta/></annotations>",
    b'<!DOCTYPE annotations [<!ENTITY p "private">]><annotations><meta><owner>&p;</owner></meta></annotations>',
    b'<annotations><meta><owner username="private"/></meta></annotations>',
    b'<annotations xmlns="unexpected"><meta/></annotations>',
    b'<?xml version="1.0" encoding="ISO-8859-1"?><annotations><meta/></annotations>',
    "<annotations><meta/></annotations>".encode("utf-16"),
])
def test_invalid_or_unsupported_xml_rejected(xml):
    with pytest.raises(s.UnsafeExport):
        s.cleaned_archive(zip_bytes(xml))


def test_duplicate_and_symlink_members_rejected():
    duplicate = zip_bytes(extras=[("ANNOTATIONS.XML", XML)])
    with pytest.raises(s.UnsafeExport):
        s.cleaned_archive(duplicate)
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as z:
        info = zipfile.ZipInfo("annotations.xml")
        info.create_system = 3
        info.external_attr = (stat.S_IFLNK | 0o777) << 16
        z.writestr(info, XML)
    with pytest.raises(s.UnsafeExport):
        s.cleaned_archive(buf.getvalue())


def test_crc_corruption_rejected():
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_STORED) as z:
        z.writestr("annotations.xml", XML)
    blob = bytearray(buf.getvalue())
    offset = blob.index(b"SYNTHETIC_ACCOUNT")
    blob[offset] ^= 1
    with pytest.raises(s.UnsafeExport):
        s.cleaned_archive(bytes(blob))


def test_dry_run_scans_incomplete_stages_and_never_prints_personal_values(root, capsys):
    path = put(root, name="SYNTHETIC_ACCOUNT.zip")
    nested = put(root, "after", "nested/SECOND.ZIP")
    original = path.read_bytes()
    snapshot = {p: p.read_bytes() for p in root.rglob("*") if p.is_file()}
    assert s.run(root) == 0
    assert snapshot == {p: p.read_bytes() for p in root.rglob("*") if p.is_file()}
    output = capsys.readouterr().out
    assert "zip=2 need_cleanup=2 errors=0" in output
    assert "overlap: MISSING" in output
    assert "SYNTHETIC_ACCOUNT" not in output and "fixture@example.invalid" not in output
    assert path.read_bytes() == nested.read_bytes() == original


def test_apply_backup_integrity_repeat_and_review_log_preserved(root):
    path = put(root)
    original = path.read_bytes()
    review = root / "qc/review_log.csv"
    review.parent.mkdir()
    review.write_bytes(b"existing review: preserve exactly\n")
    assert s.run(root, apply=True) == 0
    cleaned = path.read_bytes()
    assert cleaned != original and path.name == "export.zip"
    backups = [p for p in (root / s.BACKUPS).rglob("*.zip") if p.is_file()]
    assert len(backups) == 1 and backups[0].read_bytes() == original
    assert backups[0].name == s.digest(original) + ".zip"
    assert "submission" not in backups[0].relative_to(root).parts
    before_mtime = path.stat().st_mtime_ns
    assert s.run(root, apply=True) == 0
    assert path.read_bytes() == cleaned and path.stat().st_mtime_ns == before_mtime
    assert [p for p in (root / s.BACKUPS).rglob("*.zip") if p.is_file()] == backups
    assert review.read_bytes() == b"existing review: preserve exactly\n"


def test_all_archives_validated_before_any_apply(root, capsys):
    good = put(root)
    bad = put(root, "after", blob=zip_bytes(extras=[("photo.jpg", b"fake")]))
    broken = put(root, "overlap", blob=b"not a ZIP")
    original = good.read_bytes()
    assert s.run(root, apply=True) == 1
    assert good.read_bytes() == original
    assert bad.exists() and broken.read_bytes() == b"not a ZIP"
    assert not (root / s.BACKUPS).exists()
    output = capsys.readouterr().out
    assert "zip=3 need_cleanup=1 errors=2" in output
    assert "BLOCKED: no ZIP written" in output


def test_backup_must_be_ignored(root):
    path = put(root)
    original = path.read_bytes()
    (root / ".gitignore").write_text("")
    assert s.run(root, apply=True) == 1
    assert path.read_bytes() == original
    assert not (root / s.BACKUPS).exists()


def test_existing_corrupt_backup_blocks_replacement(root):
    path = put(root)
    original = path.read_bytes()
    backup = root / s.BACKUPS / path.relative_to(root) / (s.digest(original) + ".zip")
    backup.parent.mkdir(parents=True)
    backup.write_bytes(b"bad backup")
    assert s.run(root, apply=True) == 1
    assert path.read_bytes() == original and backup.read_bytes() == b"bad backup"


def test_source_changed_after_validation_blocks_apply(root):
    path = put(root)
    original = path.read_bytes()
    cleaned, _ = s.cleaned_archive(original)
    path.write_bytes(b"changed source")
    with pytest.raises(s.UnsafeExport, match="SOURCE_CHANGED"):
        s.apply_one(root, path, original, cleaned)
    assert path.read_bytes() == b"changed source"


def test_atomic_replace_failure_keeps_original_and_backup(root, monkeypatch):
    path = put(root)
    original = path.read_bytes()
    def fail(*_args):
        raise OSError("synthetic failure")
    monkeypatch.setattr(s.os, "replace", fail)
    assert s.run(root, apply=True) == 1
    assert path.read_bytes() == original
    assert len([p for p in (root / s.BACKUPS).rglob("*.zip") if p.is_file()]) == 1
    assert not list(path.parent.glob(".sanitize-*.tmp"))


def test_same_zip_updated_multiple_times_keeps_every_original(root):
    path = put(root, stage="after")
    originals = []
    for frame in [4, 8, 12]:
        # Same task filename, genuinely changed annotation on each new export.
        xml = XML.replace(b'frame="3"', f'frame="{frame}"'.encode())
        raw = zip_bytes(xml)
        originals.append(raw)
        path.write_bytes(raw)
        assert s.run(root, apply=True) == 0
        expected, _ = s.cleaned_archive(raw)
        assert path.read_bytes() == expected
        assert s.cleaned_archive(expected) == (expected, 0)
        assert all(s.backup_path(root, path, old).read_bytes() == old for old in originals)
    backups = [p for p in (root / s.BACKUPS).rglob("*.zip") if p.is_file()]
    assert len(backups) == len(originals) == 3
    snapshot = {p: (p.read_bytes(), p.stat().st_mtime_ns) for p in backups + [path]}
    assert s.run(root, apply=True) == 0
    assert snapshot == {p: (p.read_bytes(), p.stat().st_mtime_ns) for p in snapshot}


def test_retry_after_interruption_reuses_backup_without_reopening_for_write(root, monkeypatch):
    path = put(root, stage="after")
    raw = path.read_bytes()
    cleaned, _ = s.cleaned_archive(raw)
    backup = s.backup_path(root, path, raw)
    backup.parent.mkdir(parents=True)
    backup.write_bytes(raw)
    original_mtime = backup.stat().st_mtime_ns
    original_open = Path.open

    def guarded_open(self, mode="r", *args, **kwargs):
        if self == backup and any(c in mode for c in "wax+"):
            raise PermissionError("fixture@example.invalid SYNTHETIC_ACCOUNT")
        return original_open(self, mode, *args, **kwargs)

    monkeypatch.setattr(Path, "open", guarded_open)
    assert s.run(root, apply=True) == 0
    assert path.read_bytes() == cleaned
    assert backup.read_bytes() == raw and backup.stat().st_mtime_ns == original_mtime


def test_backup_directory_collision_has_safe_code_and_keeps_source(root, capsys):
    path = put(root, stage="after")
    raw = path.read_bytes()
    backup = s.backup_path(root, path, raw)
    backup.mkdir(parents=True)
    assert s.run(root, apply=True) == 1
    assert path.read_bytes() == raw and backup.is_dir()
    assert "code=BACKUP_PATH_CONFLICT written=0" in capsys.readouterr().out


def test_replace_failure_reports_safe_stage_and_retry_succeeds(root, monkeypatch, capsys):
    path = put(root, stage="after", name="SYNTHETIC_ACCOUNT.zip")
    raw = path.read_bytes()
    replace = s.os.replace

    def fail(*args):
        raise PermissionError("fixture@example.invalid SYNTHETIC_ACCOUNT")

    monkeypatch.setattr(s.os, "replace", fail)
    assert s.run(root, apply=True) == 1
    output = capsys.readouterr().out
    assert "code=SOURCE_REPLACE_FAILED written=0" in output
    assert "fixture@example.invalid" not in output and "SYNTHETIC_ACCOUNT" not in output
    assert path.read_bytes() == raw
    backup = s.backup_path(root, path, raw)
    assert backup.read_bytes() == raw
    timestamp = backup.stat().st_mtime_ns
    monkeypatch.setattr(s.os, "replace", replace)
    assert s.run(root, apply=True) == 0
    assert s.cleaned_archive(path.read_bytes())[1] == 0
    assert backup.read_bytes() == raw and backup.stat().st_mtime_ns == timestamp


def test_backup_write_failure_reports_safe_stage(root, monkeypatch, capsys):
    path = put(root, stage="after")
    raw = path.read_bytes()
    backup = s.backup_path(root, path, raw)
    original_open = Path.open

    def denied_open(self, mode="r", *args, **kwargs):
        if self == backup and mode == "xb":
            raise PermissionError("fixture@example.invalid SYNTHETIC_ACCOUNT")
        return original_open(self, mode, *args, **kwargs)

    monkeypatch.setattr(Path, "open", denied_open)
    assert s.run(root, apply=True) == 1
    output = capsys.readouterr().out
    assert "code=BACKUP_WRITE_FAILED written=0" in output
    assert "fixture@example.invalid" not in output and "SYNTHETIC_ACCOUNT" not in output
    assert path.read_bytes() == raw
