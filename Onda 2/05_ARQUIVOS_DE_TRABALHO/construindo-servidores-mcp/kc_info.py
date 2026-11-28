import json, pathlib, sys
for arq in sorted(pathlib.Path(sys.argv[1]).glob('licao_*.json')):
    L = json.loads(arq.read_text(encoding='utf-8'))['lesson']
    for i, b in enumerate(L['items']):
        if b.get('type') in ('knowledgeCheck',) or b.get('family') is None and 'answers' in b:
            qs = b.get('items', [b])
            for q in qs:
                print(arq.name[:9], i, b.get('type'), q.get('type'), 'correct=', q.get('correct'))
                for j,a in enumerate(q.get('answers', [])):
                    print('   ', j, a.get('id'), 'correct' if a.get('correct') else '', 'fb=', repr(a.get('feedback'))[:30], 'match=', repr(a.get('matchTitle'))[:60])
                print('    keys q:', sorted(k for k in q.keys()))
                for k in ('feedback','feedbackCorrect','feedbackIncorrect'):
                    if k in q: print('    ',k,'=',repr(q[k])[:100])
