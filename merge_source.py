import json

PATCH_FILE = 'source.patch.py'
SRC_FILE = 'source.json'

ns = {}
with open(PATCH_FILE, encoding='utf-8') as f:
    exec(f.read(), ns)
apps = ns['PATCH']

with open(SRC_FILE, encoding='utf-8') as f:
    data = json.load(f)

assert isinstance(data.get('apps'), list), 'source.apps must be a list'
assert isinstance(apps, list) and len(apps) == 5, 'patch must contain 5 apps'

index = {a['bundleIdentifier']: i for i, a in enumerate(data['apps'])}
for a in apps:
    bid = a['bundleIdentifier']
    assert a.get('version') and a.get('downloadURL'), bid
    if bid in index:
        data['apps'][index[bid]] = a
    else:
        index[bid] = len(data['apps'])
        data['apps'].append(a)

assert len(data['apps']) == 39, 'expected 39 apps after merge, got %d' % len(data['apps'])

with open(SRC_FILE, 'w', encoding='utf-8') as f:
    f.write(json.dumps(data, ensure_ascii=False, separators=(',', ':')) + chr(10))

print('merged %d patch apps; total %d' % (len(apps), len(data['apps'])))
