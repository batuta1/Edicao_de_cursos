"""Mostra matchTitle e feedbacks de questao das licoes. Uso: python -I quiz_info.py pasta_licoes"""
import json, pathlib, sys
for arq in sorted(pathlib.Path(sys.argv[1]).glob('licao_*.json')):
    L = json.loads(arq.read_text(encoding='utf-8'))['lesson']
    for i, q in enumerate(L['items']):
        if 'answers' not in q and q.get('type') != 'knowledgeCheck':
            continue
        qs = q.get('items', [q]) if q.get('type') == 'knowledgeCheck' else [q]
        for qq in qs:
            if qq.get('type') in ('MATCHING', 'FILL_IN_THE_BLANK') or qq.get('feedbackCorrect'):
                print(arq.name[:9], i, qq.get('type'))
                for a in qq.get('answers', []):
                    print('   ', a.get('title'), '=>', a.get('matchTitle'))
                for k in ('feedback', 'feedbackCorrect', 'feedbackIncorrect'):
                    if qq.get(k):
                        print('   ', k, '=', qq[k])
