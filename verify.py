from pathlib import Path
import hashlib,json
root=Path('abadco')
assets=json.loads((root/'docs/ASSET_MANIFEST.json').read_text())['assets']
for a in assets:
 b=(root/a['path']).read_bytes()
 assert len(b)==a['bytes'] and hashlib.sha256(b).hexdigest()==a['sha256'],a['path']
print(len(assets),'assets OK')
