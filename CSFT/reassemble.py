#!/usr/bin/env python3
"""Verify and reassemble all 16 raw CSFT archive chunks."""
import hashlib
import json
from pathlib import Path
import sys

root = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parent
manifest = json.loads((root / "parts_manifest.json").read_text(encoding="utf-8"))
out = root / manifest["filename"]
if out.exists():
    raise SystemExit(f"Refusing to overwrite {out}; move it first.")
tmp = out.with_suffix(out.suffix + ".partial")
whole = hashlib.sha256()
total = 0
try:
    with tmp.open("xb") as dest:
        for part in manifest["parts"]:
            digest = hashlib.sha256()
            size = 0
            with (root / part["name"]).open("rb") as src:
                for block in iter(lambda: src.read(1024 * 1024), b""):
                    dest.write(block)
                    digest.update(block)
                    whole.update(block)
                    size += len(block)
            if size != part["size"] or digest.hexdigest() != part["sha256"]:
                raise ValueError(f'Corrupt or incomplete part: {part["name"]}')
            total += size
            print(f'Verified {part["name"]}')
        if total != manifest["size"] or whole.hexdigest() != manifest["sha256"]:
            raise ValueError("Reassembled archive failed final integrity check")
    tmp.rename(out)
except BaseException:
    if "dest" in locals():
        tmp.unlink(missing_ok=True)
    raise
print(f"Reconstructed {out} ({total:,} bytes)\nSHA-256: {whole.hexdigest()}")
