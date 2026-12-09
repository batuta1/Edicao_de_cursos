"""Empacota um curso Rise no formato legacy (payload em scormcontent/index.html, deserialize("BASE64")).

Troca so o Base64 dentro do index.html; todas as outras entradas do zip saem identicas byte a byte.
Uso: python empacotar_legacy.py curso.json ORIGINAL.zip SAIDA.zip
Com --sombra SAIDA_SOMBRA.zip, grava tambem uma copia com scormcontent/runtime-data.js (formato default)
so para rodar o verificar_scorm.py da skill inserir-blocos-scorm. A sombra nunca vai para a LMS.
"""
import argparse, base64, json, pathlib, re, sys, zipfile

ALVO = 'scormcontent/index.html'
PADRAO = re.compile(r'deserialize\("([A-Za-z0-9+/=]+)"\)')


def main():
    p = argparse.ArgumentParser()
    p.add_argument('curso'); p.add_argument('original'); p.add_argument('saida')
    p.add_argument('--sombra')
    a = p.parse_args()
    for s in [a.saida] + ([a.sombra] if a.sombra else []):
        if pathlib.Path(s).exists():
            sys.exit(f'{s} ja existe. Nada foi gravado.')
    curso = json.loads(pathlib.Path(a.curso).read_text(encoding='utf-8-sig'))
    b64 = base64.b64encode(json.dumps(curso, ensure_ascii=False, separators=(',', ':')).encode('utf-8')).decode('ascii')
    if json.loads(base64.b64decode(b64).decode('utf-8')) != curso:
        sys.exit('round-trip falhou')
    with zipfile.ZipFile(a.original) as zin:
        idx = zin.read(ALVO).decode('utf-8')
        achados = PADRAO.findall(idx)
        if len(achados) != 1:
            sys.exit(f'esperava 1 deserialize("...") no index.html, achei {len(achados)}')
        novo_idx = PADRAO.sub(lambda m: f'deserialize("{b64}")', idx, count=1)
        entradas = [(i.filename, i.date_time, novo_idx.encode('utf-8') if i.filename == ALVO else zin.read(i.filename))
                    for i in zin.infolist()]
        alvos = [(a.saida, False)] + ([(a.sombra, True)] if a.sombra else [])
        for destino, sombra in alvos:
            with zipfile.ZipFile(destino, 'w', zipfile.ZIP_DEFLATED) as zout:
                for nome, data, dados in entradas:
                    zout.writestr(zipfile.ZipInfo(nome, data), dados, compress_type=zipfile.ZIP_DEFLATED)
                if sombra:
                    zout.writestr('scormcontent/runtime-data.js', f'__jsonp("runtime-data.js","{b64}");')
        # conferencia
        with zipfile.ZipFile(a.saida) as zs:
            if sorted(zs.namelist()) != sorted(zin.namelist()):
                sys.exit('lista de arquivos mudou')
            mudou = [n for n in zin.namelist() if n != ALVO and zs.read(n) != zin.read(n)]
            if mudou:
                sys.exit(f'arquivos alterados fora do alvo: {mudou}')
            volta = PADRAO.findall(zs.read(ALVO).decode('utf-8'))[0]
            if json.loads(base64.b64decode(volta).decode('utf-8')) != curso:
                sys.exit('payload gravado nao bate com o curso')
    print(f'OK: {a.saida} ({len(zin.namelist())} arquivos; so {ALVO} mudou)')
    c = curso['course']
    print(f'titulo: {c["title"]} | licoes: {len(c["lessons"])} | blocos: {sum(len(l["items"]) for l in c["lessons"])}')


if __name__ == '__main__':
    main()
