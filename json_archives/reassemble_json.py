#!/usr/bin/env python3
"""Decode one Base64 JSON archive, or reassemble an ordered JSON manifest."""
import argparse
import base64
import hashlib
import json
from pathlib import Path


def load(path):
    return json.loads(path.read_text(encoding='utf-8'))


def safe_name(name):
    if not name or Path(name).name != name or name in ('.', '..'):
        raise ValueError(f'Unsafe filename: {name!r}')
    return name


def decode(row):
    if row['encoding'] != 'base64':
        raise ValueError('Unsupported encoding')
    data = base64.b64decode(row['data'], validate=True)
    if len(data) != row['size'] or hashlib.sha256(data).hexdigest() != row['sha256']:
        raise ValueError('Part size or SHA-256 mismatch')
    return data


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('source', type=Path, help='manifest.json or a standalone .zip.json')
    p.add_argument('--output', type=Path, help='Output ZIP (default: beside the source)')
    args = p.parse_args()
    root = args.source.resolve().parent
    manifest = load(args.source)
    name = safe_name(manifest['filename'])
    out = args.output.resolve() if args.output else root / name
    if out.exists():
        raise FileExistsError(out)
    tmp = out.with_name(out.name + '.partial')
    digest = hashlib.sha256()
    size = 0
    created = False
    try:
        with tmp.open('xb') as f:
            created = True
            if 'parts' in manifest:
                for i, part in enumerate(manifest['parts'], 1):
                    row = load(root / safe_name(part['name']))
                    if row['filename'] != name or row['part'] != i or row['total_parts'] != len(manifest['parts']):
                        raise ValueError('Part order or archive identity mismatch')
                    if row['size'] != part['size'] or row['sha256'] != part['sha256']:
                        raise ValueError('Manifest and part metadata mismatch')
                    data = decode(row)
                    digest.update(data)
                    size += len(data)
                    f.write(data)
                    print(f'Verified part {i}/{len(manifest["parts"])}')
            else:
                data = decode(manifest)
                digest.update(data)
                size += len(data)
                f.write(data)
            if size != manifest['size'] or digest.hexdigest() != manifest['sha256']:
                raise ValueError('Final archive integrity check failed')
        # Hard link ensures no existing file is overwritten.
        out.hardlink_to(tmp)
        tmp.unlink()
    except BaseException:
        if created:
            tmp.unlink(missing_ok=True)
        raise
    print(f'Wrote {out}\nBytes: {size}\nSHA-256: {digest.hexdigest()}')


if __name__ == '__main__':
    main()
