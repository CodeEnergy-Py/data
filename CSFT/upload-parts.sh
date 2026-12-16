#!/usr/bin/env bash
set -euo pipefail
repo=CodeEnergy-Py/data
tag=csft-complete-v22-parts
cd "${1:-$(dirname "$0")}"
command -v gh >/dev/null || { echo 'Install GitHub CLI (gh) first.' >&2; exit 1; }
gh auth status
python3 - <<'PY'
import hashlib, json, pathlib
m=json.loads(pathlib.Path('parts_manifest.json').read_text())
whole=hashlib.sha256(); total=0
for p in m['parts']:
    h=hashlib.sha256(); n=0
    with open(p['name'],'rb') as f:
        for b in iter(lambda:f.read(1024*1024),b''):
            h.update(b); whole.update(b); n+=len(b)
    if n!=p['size'] or h.hexdigest()!=p['sha256']:
        raise SystemExit('Bad part: '+p['name'])
    total+=n
if total!=m['size'] or whole.hexdigest()!=m['sha256']:
    raise SystemExit('Archive checksum mismatch')
print('All 16 parts verified.')
PY
if ! gh release view "$tag" --repo "$repo" >/dev/null 2>&1; then
  gh release create "$tag" --repo "$repo" --title 'CSFT complete archive — 16 parts' --notes 'Download all numbered parts, parts_manifest.json and reassemble.py. Run python reassemble.py to verify and reconstruct the original ZIP.' --draft
fi
python3 - <<'PY'
import json, pathlib, subprocess
repo='CodeEnergy-Py/data'; tag='csft-complete-v22-parts'
m=json.loads(pathlib.Path('parts_manifest.json').read_text())
assets=json.loads(subprocess.check_output(['gh','release','view',tag,'--repo',repo,'--json','assets']))['assets']
existing={a['name']:a for a in assets}
for name in [p['name'] for p in m['parts']]+['parts_manifest.json','reassemble.py']:
    p=pathlib.Path(name)
    if name in existing:
        if existing[name]['size']!=p.stat().st_size:
            raise SystemExit('Existing asset has different size: '+name)
        print('Already exists (size matched; verify hash after download):',name)
        continue
    subprocess.run(['gh','release','upload',tag,str(p),'--repo',repo],check=True)
PY
printf 'Assets uploaded to draft release. Review and publish: https://github.com/%s/releases\n' "$repo"
