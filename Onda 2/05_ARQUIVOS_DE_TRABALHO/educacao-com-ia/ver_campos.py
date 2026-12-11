"""Mostra titulos completos de sorting e as chaves das questoes. Uso: python -I ver_campos.py pasta_licoes"""
import json, pathlib, sys
p = pathlib.Path(sys.argv[1])
for arq in sorted(p.glob('licao_*.json')):
    L = json.loads(arq.read_text(encoding='utf-8'))['lesson']
    for i, b in enumerate(L['items']):
        if b.get('variant') == 'sorting':
            for it in b['items']:
                print(arq.name[:9], i, 'SORT', repr(it['title']))
        if b.get('type') in ('MULTIPLE_RESPONSE', 'FILL_IN_THE_BLANK', 'MATCHING'):
            print(arq.name[:9], i, b['type'], {k: v for k, v in b.items() if not isinstance(v, (list, dict))})
            print('   ans keys', sorted(b['answers'][0].keys()))
        if b.get('type') == 'knowledgeCheck':
            q = b['items'][0]
            print(arq.name[:9], i, 'KC keys', sorted(q.keys()), 'ans', sorted(q['answers'][0].keys()), 'fb=', repr(q.get('feedback'))[:80])
