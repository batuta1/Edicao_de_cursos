"""Copia os materiais do curso para src/codigo/ e gera os scripts de reserva (criar_*.py),
usados quando a LMS bloqueia o download. Uso: python -I gerar_codigo.py"""
import pathlib, shutil, zipfile

AQUI = pathlib.Path(__file__).resolve().parent
MAT = AQUI.parents[3] / 'Pesquisa Conteudo Onda 3' / 'Ementa Completa' / 'gemini-code-assist-essentials' / 'materiais'
COD = AQUI / 'src' / 'codigo'
COD.mkdir(parents=True, exist_ok=True)
for nome in ('pratica-antigravity.zip', 'gabarito-antigravity.zip', 'AGENTS-modelo.md'):
    shutil.copyfile(MAT / nome, COD / nome)


def script(zipnome, pasta, saida):
    linhas = ['# Recria a pasta "%s" na pasta atual. Uso: python %s' % (pasta, saida),
              '# (no macOS e no Linux: python3 %s). Não apaga nem sobrescreve nada.' % saida,
              'from pathlib import Path', '', 'ARQUIVOS = {}', '']
    for info in zipfile.ZipFile(MAT / zipnome).infolist():
        if info.is_dir():
            continue
        texto = zipfile.ZipFile(MAT / zipnome).read(info).decode('utf-8')
        assert "'''" not in texto and not texto.endswith('\\'), info.filename
        linhas.append("ARQUIVOS['%s'] = r'''%s'''" % (info.filename, texto))
        linhas.append('')
    linhas += ['for nome, texto in ARQUIVOS.items():',
               '    destino = Path(nome)',
               '    if destino.exists():',
               '        raise SystemExit(f"{nome} já existe: apague a pasta antiga ou rode em outra pasta.")',
               'for nome, texto in ARQUIVOS.items():',
               '    Path(nome).parent.mkdir(parents=True, exist_ok=True)',
               "    Path(nome).write_text(texto, encoding='utf-8', newline='\\n')",
               'print(f"Pronto: {len(ARQUIVOS)} arquivos criados em %s/.")' % pasta, '']
    (COD / saida).write_text('\n'.join(linhas), encoding='utf-8')
    return saida


for z, p, s in (('pratica-antigravity.zip', 'pratica-antigravity', 'criar_pratica.py'),
                ('gabarito-antigravity.zip', 'gabarito', 'criar_gabarito.py')):
    script(z, p, s)
print('codigo:', sorted(x.name for x in COD.iterdir()))
