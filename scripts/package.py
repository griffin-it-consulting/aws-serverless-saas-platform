"""Build a reproducible architecture archive with a per-file SHA-256 manifest."""
import hashlib
import json
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXCLUDED = {'.git', 'dist', '.venv', '__pycache__', 'node_modules', '.terraform', 'work'}
NAME = 'aws-serverless-saas-platform-architecture-v3.zip'

def tree(folder):
    # Prune before descending: provider folders can exceed the Windows path limit.
    for path in folder.iterdir():
        if path.name in EXCLUDED:
            continue
        if path.is_dir():
            yield from tree(path)
        else:
            yield path

def sources():
    for path in sorted(tree(ROOT)):
        relative = path.relative_to(ROOT)
        if path.name == 'manifest.json':
            continue
        if path.name.startswith('.env') or path.suffix in {'.tfstate', '.tfplan', '.pyc'}:
            continue
        yield relative.as_posix(), path.read_bytes()

def package():
    files = list(sources())
    manifest = {
        'product': 'aws-serverless-saas-platform',
        'edition': 'architecture',
        'files': {name: hashlib.sha256(data).hexdigest() for name, data in files},
    }
    manifest_data = (json.dumps(manifest, indent=2, sort_keys=True) + '\n').encode('utf-8')
    (ROOT / 'manifest.json').write_bytes(manifest_data)
    files.append(('manifest.json', manifest_data))
    destination = ROOT / 'dist'
    destination.mkdir(exist_ok=True)
    archive = destination / NAME
    with zipfile.ZipFile(archive, 'w', compression=zipfile.ZIP_STORED) as package_file:
        for name, data in sorted(files):
            entry = zipfile.ZipInfo('aws-serverless-saas-platform/' + name, date_time=(2026, 1, 1, 0, 0, 0))
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            package_file.writestr(entry, data)
    checksum = hashlib.sha256(archive.read_bytes()).hexdigest()
    (destination / 'checksums.sha256').write_text(f'{checksum}  {NAME}\n', encoding='ascii')
    print(json.dumps({'archive': str(archive), 'sha256': checksum, 'files': len(files)}))
    return archive

if __name__ == '__main__':
    package()
