import json, pathlib, sys
pasta, mapas = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
for arq in sorted(pasta.glob('licao_*.json')):
    d = json.loads(arq.read_text(encoding='utf-8'))
    mp = mapas / f"L{d['numero_da_licao']:02d}.json"
    if not mp.exists(): continue
    for c, v in json.loads(mp.read_text(encoding='utf-8')).items():
        no = d['lesson']
        for p in c.split('.')[:-1]: no = no[int(p)] if p.isdigit() else no[p]
        if no.get(c.split('.')[-1]) == v: print(mp.name, c, repr(v)[:60])
