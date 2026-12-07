"""Replay this annotation checkpoint locally, without media or a CVAT connection.

Run from the repository root. Output must be a new directory. Only public
provenance paths are canonicalized; annotation tables and reports are untouched.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
SUB = ROOT / 'submission'


def canonicalize(value):
    if isinstance(value, list):
        return [canonicalize(v) for v in value]
    if isinstance(value, dict):
        out = {k: canonicalize(v) for k, v in value.items()}
        for key, public in {
            'config': 'config/lab.yaml', 'manifest_dir': 'submission/manifest',
            'reference': 'normalized/after', 'prediction': 'normalized/overlap',
        }.items():
            if key in out:
                out[key] = public
        return out
    return value


def inventory():
    with (SUB / 'inventory_sha256.csv').open(encoding='utf-8', newline='') as f:
        rows = list(csv.DictReader(f))
    actual = {p.relative_to(SUB).as_posix() for p in SUB.rglob('*')
              if p.is_file() and '__pycache__' not in p.parts
              and p.name != 'inventory_sha256.csv'}
    expected = {r['path'] for r in rows}
    if actual != expected or len(rows) != len(expected):
        raise RuntimeError('INVENTORY_FILE_SET_MISMATCH')
    for row in rows:
        rel = Path(row['path'])
        if rel.is_absolute() or '..' in rel.parts:
            raise RuntimeError('INVENTORY_UNSAFE_PATH')
        p = SUB / rel
        if p.is_symlink() or hashlib.sha256(p.read_bytes()).hexdigest() != row['sha256']:
            raise RuntimeError('INVENTORY_HASH_MISMATCH')


def run(args):
    result = subprocess.run([sys.executable, '-m', 'dms_lab', *args], cwd=ROOT,
                            env={**os.environ, 'PYTHONUTF8': '1'}, capture_output=True)
    if result.returncode:
        # Keep raw command logs local; don't print input metadata or credentials.
        raise RuntimeError('PIPELINE_FAILED_' + args[0].upper())


def equal_json(a, b):
    return canonicalize(json.loads(a.read_text(encoding='utf-8'))) == canonicalize(
        json.loads(b.read_text(encoding='utf-8')))


def replay(out):
    sys.path.insert(0, str(ROOT))
    from scripts.sanitize_exports import cleaned_archive
    inventory()
    out = out.resolve()
    if out.exists() or out == SUB or SUB in out.parents:
        raise RuntimeError('OUTPUT_MUST_BE_NEW_AND_OUTSIDE_SUBMISSION')
    exports = sorted((SUB / 'exports').rglob('*.zip'))
    if len(exports) != 14 or any(cleaned_archive(p.read_bytes())[1] for p in exports):
        raise RuntimeError('ZIP_CLEANLINESS_FAILED')
    out.mkdir(parents=True)
    for stage, n in [('before', 6), ('after', 6), ('overlap', 2)]:
        if len(list((SUB / 'exports' / stage).glob('*.zip'))) != n:
            raise RuntimeError('ZIP_COVERAGE_FAILED')
        run(['normalize', '--config', 'config/lab.yaml', '--manifest', 'submission/manifest',
             '--input', f'submission/exports/{stage}', '--out', str(out / 'normalized' / stage)])
        run(['check', '--config', 'config/lab.yaml', '--input', str(out / 'normalized' / stage),
             '--out', str(out / 'qc' / stage)])
        if stage != 'overlap':
            for name in ['issues.csv', 'summary.json', 'report.html']:
                if (out / 'qc' / stage / name).read_bytes() != (SUB / 'qc' / stage / name).read_bytes():
                    raise RuntimeError('CHECK_REPORT_MISMATCH')
    run(['compare', '--config', 'config/lab.yaml', '--ref', str(out / 'normalized/after'),
         '--pred', str(out / 'normalized/overlap'), '--intersect', '--out', str(out / 'qc/agreement.json')])
    run(['qc', '--input', 'submission/qc/qc_input_after.yaml', '--before',
         'submission/qc/qc_input_before.yaml', '--out', str(out / 'qc/qc_summary.json')])
    for p in (SUB / 'normalized').iterdir():
        new = out / 'normalized/after' / p.name
        same = equal_json(p, new) if p.suffix == '.json' else p.read_bytes() == new.read_bytes()
        if not same:
            raise RuntimeError('NORMALIZED_OUTPUT_MISMATCH')
    for name in ['agreement.json', 'qc_summary.json']:
        if not equal_json(SUB / 'qc' / name, out / 'qc' / name):
            raise RuntimeError('QC_OR_AGREEMENT_MISMATCH')
    print('PASS: inventory; 14 clean ZIPs/CRC; normalized; Before/After CSV/JSON/HTML; agreement; QC.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    try:
        replay(args.out)
    except RuntimeError as exc:
        print('ERROR:', exc)
        sys.exit(1)
