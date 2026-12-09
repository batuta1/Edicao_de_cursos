import json, sys, pathlib, re, unicodedata
curso = json.load(open(sys.argv[1], encoding='utf-8'))
out = pathlib.Path(sys.argv[2]); out.mkdir()
idx = []
for n, l in enumerate(sorted(curso['course']['lessons'], key=lambda l: l['position']), 1):
    t = unicodedata.normalize('NFKD', l['title']).encode('ascii','ignore').decode()
    t = re.sub(r'[^A-Za-z0-9]+', '_', t).strip('_')[:60]
    f = out / f'licao_{n:02d}_{t}.json'
    json.dump({'numero_da_licao': n, 'position_original': l['position'], 'title': l['title'], 'lesson': l}, open(f,'w',encoding='utf-8'), ensure_ascii=False, indent=2)
    idx.append({'numero_da_licao': n, 'arquivo': f.name, 'title': l['title'], 'id': l['id']})
json.dump(idx, open(out/'indice_licoes.json','w',encoding='utf-8'), ensure_ascii=False, indent=2)
print(idx)
