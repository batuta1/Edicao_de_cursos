import json, pathlib, sys
arq = next(pathlib.Path(sys.argv[1]).glob(f'licao_{int(sys.argv[2]):02d}_*.json'))
b = json.loads(arq.read_text(encoding='utf-8'))['lesson']['items'][int(sys.argv[3])]
def strip(n):
    if isinstance(n, dict): return {k: strip(v) for k, v in n.items() if k not in ('media',)}
    if isinstance(n, list): return [strip(x) for x in n]
    return n
s = json.dumps(strip(b), ensure_ascii=False, indent=1); print(s[:int(sys.argv[4]) if len(sys.argv)>4 else 3000])
