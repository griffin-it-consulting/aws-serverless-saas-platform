"""Validate architecture assets using only the Python standard library."""
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXCLUDED = {'.git', 'dist', '.venv', '__pycache__', '.terraform'}

def tree(folder):
    # Prune before descending: provider folders can exceed the Windows path limit.
    for path in folder.iterdir():
        if path.name in EXCLUDED:
            continue
        if path.is_dir():
            yield from tree(path)
        else:
            yield path

def validate():
    errors = []
    checked = 0
    for path in sorted(tree(ROOT)):
        checked += 1
        try:
            if path.suffix == '.json':
                json.loads(path.read_text(encoding='utf-8'))
            if path.suffix == '.svg':
                ET.parse(path)
            if path.suffix == '.md':
                content = path.read_text(encoding='utf-8')
                links = re.findall(r'\]\(([^)]+)\)', content)
                links += re.findall(r'(?:src|href)="([^"]+)"', content)
                for link in links:
                    if link.startswith(('https://', 'http://', '#', 'mailto:')):
                        continue
                    target = (path.parent / link.split('#')[0]).resolve()
                    if not target.is_relative_to(ROOT.resolve()) or not target.exists():
                        errors.append(f'{path.relative_to(ROOT)}: missing or external local link {link}')
        except (ValueError, ET.ParseError) as exc:
            errors.append(f'{path.relative_to(ROOT)}: {exc}')
    catalog = json.loads((ROOT / 'architecture/diagrams/source.json').read_text(encoding='utf-8'))
    if len(catalog) != 14:
        errors.append('Expected fourteen architecture diagrams')
    for name, diagram in catalog.items():
        for extension in ('svg', 'mmd'):
            if not (ROOT / f'architecture/diagrams/{name}.{extension}').is_file():
                errors.append(f'Missing diagram {name}.{extension}')
        for start, end, _ in diagram['edges']:
            if not (0 <= start < len(diagram['nodes']) and 0 <= end < len(diagram['nodes'])):
                errors.append(f'Invalid edge in {name}')
    # Only these read-only workflows are allowed: this edition deploys nothing.
    forbidden = [p for p in ROOT.glob('.github/workflows/*.y*ml') if p.name not in {'checks.yml', 'security.yml'}]
    if forbidden:
        errors.append('Architecture edition should only include the checks and security workflows')
    for error in errors:
        print(error, file=sys.stderr)
    print(json.dumps({'files_checked': checked, 'diagrams': len(catalog), 'errors': len(errors)}))
    return 1 if errors else 0

if __name__ == '__main__':
    raise SystemExit(validate())
