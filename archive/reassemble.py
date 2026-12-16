#!/usr/bin/env python3
"""Rebuild the original ZIP from its ordered parts, verifying SHA-256."""
import argparse
import hashlib
import json
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--dir', type=Path, default=Path(__file__).resolve().parent,
                        help='Directory containing parts_manifest.json and all parts')
    parser.add_argument('--output', type=Path, help='Destination ZIP path')
    args = parser.parse_args()
    root = args.dir.resolve()
    manifest = json.loads((root / 'parts_manifest.json').read_text(encoding='utf-8'))
    output = args.output or root / manifest['archive']
    output = output.resolve()
    if output.exists():
        raise SystemExit(f'Refusing to overwrite: {output}')
    parts = manifest['parts']
    if len(parts) != 15:
        raise SystemExit('Expected exactly 15 parts')
    for i, part in enumerate(parts, 1):
        expected = f"{manifest['archive']}.part{i:02d}"
        if part['name'] != expected or Path(expected).name != expected:
            raise SystemExit('Invalid part name or order')
        path = root / expected
        if not path.is_file() or path.stat().st_size != part['size']:
            raise SystemExit(f'Missing or wrong-sized part: {path.name}')
    temp = output.with_name(output.name + '.partial')
    whole = hashlib.sha256()
    total = 0
    created = False
    try:
        with temp.open('xb') as dst:
            created = True
            for i, part in enumerate(parts, 1):
                digest = hashlib.sha256()
                with (root / part['name']).open('rb') as src:
                    while chunk := src.read(4 * 1024 * 1024):
                        digest.update(chunk)
                        whole.update(chunk)
                        dst.write(chunk)
                        total += len(chunk)
                if digest.hexdigest() != part['sha256']:
                    raise ValueError(f"Checksum mismatch: {part['name']}")
                print(f'Verified part {i:02d}/{len(parts)}', flush=True)
            if total != manifest['size'] or whole.hexdigest() != manifest['sha256']:
                raise ValueError('Reassembled archive failed final verification')
    except BaseException:
        # Only remove the temporary file created by this invocation.
        # If opening it failed because it already exists, preserve it.
        if created:
            temp.unlink(missing_ok=True)
        raise
    temp.rename(output)
    print(f'Complete: {output}\nSHA-256: {whole.hexdigest()}')


if __name__ == '__main__':
    main()
