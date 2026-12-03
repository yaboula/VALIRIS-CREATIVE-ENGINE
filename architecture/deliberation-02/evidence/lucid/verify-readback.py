"""Compare latest saved per-page Lucid readbacks with the final architecture specification."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import html
import json
import re
from PIL import Image

root = Path(__file__).parent
spec = json.loads((root / 'architecture-map-specification.json').read_text())
metadata = json.loads(json.loads((root / 'metadata-final.json').read_text())['content'][0]['text'])

def walk(value):
    if isinstance(value, dict):
        if value.get('id') and ('label' in value or 'sourceId' in value or 'targetId' in value):
            yield value
        for item in value.values():
            yield from walk(item)
    elif isinstance(value, list):
        for item in value:
            yield from walk(item)

def plain(text):
    return html.unescape(re.sub(r'<[^>]+>', '', re.sub(r'<br\s*/?>', '\n', text, flags=re.I))).strip()

results = []
for index, expected in enumerate(spec['pages'], 1):
    result = json.loads((root / f'readback-page-{index}-final.json').read_text())
    wrapper = json.loads(result['content'][0]['text'])
    page = json.loads(wrapper['text'])['pages'][0]
    objects = list(walk(page['requestedChunks']))
    by_id = {obj['id']: obj for obj in objects}
    failures = []
    for shape in expected['shapes']:
        actual = by_id.get(shape['id'])
        if actual is None:
            failures.append({'id': shape['id'], 'issue': 'missing shape'})
            continue
        if plain(shape['text']) != actual['label']:
            failures.append({'id': shape['id'], 'issue': 'text mismatch'})
        box = {k.strip(): float(v) for k, v in (part.split(':') for part in actual['properties']['BoundingBox'].split(','))}
        if box != shape['boundingBox']:
            failures.append({'id': shape['id'], 'issue': 'geometry mismatch'})
        urls = [action['url'] for action in shape.get('actions', []) if action['type'] == 'url']
        if (urls[0] if urls else None) != actual['properties'].get('Link'):
            failures.append({'id': shape['id'], 'issue': 'url mismatch'})
    for line in expected['lines']:
        actual = by_id.get(line['id'], {})
        if (line['endpoint1']['shapeId'], line['endpoint2']['shapeId']) != (actual.get('sourceId'), actual.get('targetId')):
            failures.append({'id': line['id'], 'issue': 'edge mismatch'})
    wanted_ids = {item['id'] for item in expected['shapes'] + expected['lines']}
    for extra in set(by_id) - wanted_ids:
        failures.append({'id': extra, 'issue': 'unexpected item'})
    results.append({'pageId': page['pageId'], 'title': page['pageTitle'], 'expectedShapes': len(expected['shapes']), 'actualShapes': sum('label' in item for item in objects), 'expectedLines': len(expected['lines']), 'actualLines': sum('sourceId' in item or 'targetId' in item for item in objects), 'linksVerified': sum(any(a['type'] == 'url' for a in s.get('actions', [])) for s in expected['shapes']), 'totalChunks': page['totalChunks'], 'chunksRead': len(page['requestedChunks']), 'snapshotFingerprint': page['snapshotFingerprint'], 'mismatches': failures})

comparison = {'documentId': metadata['documentId'], 'observedRevision': metadata['version'], 'checkedAtUtc': datetime.now(timezone.utc).isoformat(), 'scope': 'Complete latest saved per-page readbacks compared for ids, plain text, shape geometry, edge endpoints and URL destinations. Pages 1, 2 and 4 were read after creation; page 3 was read again after its only subsequent content edit. No click navigation or typography certification.', 'pages': results, 'totalShapes': sum(r['actualShapes'] for r in results), 'totalLines': sum(r['actualLines'] for r in results), 'totalLinks': sum(r['linksVerified'] for r in results), 'mismatchCount': sum(len(r['mismatches']) for r in results)}
(root / 'persistence-comparison.json').write_text(json.dumps(comparison, ensure_ascii=False, indent=2), encoding='utf-8')
manifest = []
for path in sorted(root.glob('page-*.png')):
    with Image.open(path) as image:
        image.verify()
    with Image.open(path) as image:
        manifest.append({'file': path.name, 'width': image.width, 'height': image.height, 'sha256': hashlib.sha256(path.read_bytes()).hexdigest(), 'bytes': path.stat().st_size})
(root / 'png-manifest.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding='utf-8')
print(json.dumps({'revision': comparison['observedRevision'], 'shapes': comparison['totalShapes'], 'lines': comparison['totalLines'], 'urls': comparison['totalLinks'], 'mismatches': comparison['mismatchCount'], 'pngFiles': len(manifest)}))
raise SystemExit(1 if comparison['mismatchCount'] else 0)
