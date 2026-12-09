"""Troca o titulo de um pacote Rise no formato legacy (curso dentro do index.html).

Altera: course.title e course.exportSettings.title (no Base64 do index.html), <title> do index.html,
<title> do imsmanifest.xml e getCourseTitle() do scormdriver/preloadIntegrity.js.
Confere no fim que so esses 3 arquivos mudaram e que o titulo antigo sumiu de todos.
Uso: python retitular_legacy.py ENTRADA.zip SAIDA.zip "Titulo antigo" "Titulo novo"
"""
import base64, html, json, pathlib, re, sys, zipfile

ent, sai, antigo, novo = sys.argv[1:5]
if pathlib.Path(sai).exists():
    sys.exit(f'{sai} ja existe. Nada foi gravado.')
PADRAO = re.compile(r'deserialize\("([A-Za-z0-9+/=]+)"\)')
ALVOS = {'scormcontent/index.html', 'imsmanifest.xml', 'scormdriver/preloadIntegrity.js'}

with zipfile.ZipFile(ent) as z:
    dados = {i.filename: (i.date_time, z.read(i.filename)) for i in z.infolist()}

# 1. curso
idx = dados['scormcontent/index.html'][1].decode('utf-8')
(b64,) = PADRAO.findall(idx)
curso = json.loads(base64.b64decode(b64).decode('utf-8'))
c = curso['course']
assert c['title'] == antigo and c['exportSettings']['title'] == antigo, 'titulo no JSON diferente do esperado'
c['title'] = novo
c['exportSettings']['title'] = novo
novo_b64 = base64.b64encode(json.dumps(curso, ensure_ascii=False, separators=(',', ':')).encode('utf-8')).decode('ascii')
assert json.loads(base64.b64decode(novo_b64).decode('utf-8')) == curso
idx = PADRAO.sub(lambda m: f'deserialize("{novo_b64}")', idx, count=1)
n = idx.count(f'<title>{html.escape(antigo)}</title>')
assert n == 1, f'<title> no index.html: {n}'
idx = idx.replace(f'<title>{html.escape(antigo)}</title>', f'<title>{html.escape(novo)}</title>')

# 2. manifest
man = dados['imsmanifest.xml'][1].decode('utf-8')
n = man.count(f'<title>{html.escape(antigo)}</title>')
assert n == 2, f'<title> no manifest: {n}'
man = man.replace(f'<title>{html.escape(antigo)}</title>', f'<title>{html.escape(novo)}</title>')

# 3. driver
drv = dados['scormdriver/preloadIntegrity.js'][1].decode('utf-8')
assert drv.count(f"return '{antigo}'") == 1
drv = drv.replace(f"return '{antigo}'", f"return '{novo}'")

novos = {'scormcontent/index.html': idx, 'imsmanifest.xml': man, 'scormdriver/preloadIntegrity.js': drv}
with zipfile.ZipFile(sai, 'w', zipfile.ZIP_DEFLATED) as zo:
    for nome, (dt, b) in dados.items():
        zo.writestr(zipfile.ZipInfo(nome, dt), novos[nome].encode('utf-8') if nome in novos else b,
                    compress_type=zipfile.ZIP_DEFLATED)

with zipfile.ZipFile(sai) as z:
    assert sorted(z.namelist()) == sorted(dados)
    mudou = sorted(n for n in dados if z.read(n) != dados[n][1])
    assert set(mudou) == ALVOS, mudou
    for nome in z.namelist():
        if nome.endswith(('.html', '.xml', '.js')):
            assert antigo not in z.read(nome).decode('utf-8', 'ignore'), f'titulo antigo ainda em {nome}'
    volta = json.loads(base64.b64decode(PADRAO.findall(z.read('scormcontent/index.html').decode())[0]))
    assert volta == curso
print(f'OK: {sai}\n  arquivos alterados: {mudou}\n  titulo: {novo}')
