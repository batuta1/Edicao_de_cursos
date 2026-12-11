"""Mostra gabaritos (correct), sorting (item->pile) e matching de todas as licoes. Uso: python -I info_interativos.py pasta"""
import json, pathlib, sys
for arq in sorted(pathlib.Path(sys.argv[1]).glob('licao_*.json')):
    L = json.loads(arq.read_text(encoding='utf-8'))['lesson']
    for i, b in enumerate(L['items']):
        t = b.get('type'); v = b.get('variant')
        if t == 'knowledgeCheck':
            for q in b['items']:
                print(arq.name[:9], i, v, 'q.correct=', repr(q.get('correct'))[:80], 'corrects=', repr(q.get('corrects'))[:80])
                for j, a in enumerate(q['answers']):
                    print('    ', j, 'C' if a.get('correct') else '-', a.get('id'), a['title'][:70])
        elif v == 'sorting':
            piles = {p['id']: p['title'] for p in b['piles']}
            print(arq.name[:9], i, 'sorting')
            for it in b['items']:
                pk = {k: it[k] for k in it if 'pile' in k.lower()}
                print('    ', it['title'][:50], '->', {k: piles.get(x, x) for k, x in pk.items()})
        elif 'answers' in b:
            print(arq.name[:9], i, t, b.get('title','')[:60])
            for j, a in enumerate(b['answers']):
                print('    ', j, 'C' if a.get('correct') else '-', a.get('title','')[:60], '=>', a.get('matchTitle'))
