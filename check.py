from pathlib import Path
import json
from urllib.parse import urlparse
import sys
resources = json.loads(Path('resources.json').read_text())
assert len({r['url'] for r in resources}) == len(resources) >= 4
for row in resources:
    url = urlparse(row['url'])
    assert url.hostname and url.scheme == 'https' and row['url'] in Path('README.md').read_text()
    if ' '.join(sys.argv[1:]).lower() in row['name'].lower():
        print(row['name'],row['url'])
