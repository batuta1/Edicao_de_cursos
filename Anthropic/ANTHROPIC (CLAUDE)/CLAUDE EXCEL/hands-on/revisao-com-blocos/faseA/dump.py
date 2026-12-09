import json, sys
c = json.load(open(sys.argv[1], encoding='utf-8'))
def walk(o, path):
    if isinstance(o, dict):
        for k, v in o.items():
            if k in ('settings','id','media','type','family','variant','metadata'): continue
            walk(v, path + '.' + k)
    elif isinstance(o, list):
        for i, v in enumerate(o): walk(v, f'{path}[{i}]')
    elif isinstance(o, str) and len(o) > 1 and not o.startswith('cm') :
        print(f'  {path}: {o}')
for l in sorted(c['course']['lessons'], key=lambda l: l['position']):
    print('='*20, l['position'], l['title'])
    for i, b in enumerate(l['items']):
        print(f'-- [{i}] {b["type"]}/{b.get("family")}/{b.get("variant")}')
        walk(b.get('items'), '')
        for k in ('title',):
            if b.get(k): print('  TITLE', b[k])
