"""Monta os HTMLs finais (documento completo + CSS/JS comuns) a partir de src/*.body.html.
{{codigo:ARQ}} e' trocado pelo conteudo de src/codigo/ARQ, com escape de HTML.
{{base64:ARQ}} e' trocado pelo arquivo src/codigo/ARQ em Base64 (para link de download data:).
Uso: python -I build.py   (le e grava ao lado deste arquivo)
Cada src comeca com uma linha <!--titulo: ...-->.
"""
import base64, html, pathlib, re

AQUI = pathlib.Path(__file__).resolve().parent
CSS = (AQUI / "src" / "comum.css").read_text(encoding="utf-8")
JS = (AQUI / "src" / "comum.js").read_text(encoding="utf-8")
EXTERNO = re.compile(r'''(?:\b(?:src|href)\s*=\s*["']?|url\(\s*["']?|@import\s+["'])(?:https?:)?//''', re.I)


def codigo(m):
    return html.escape((AQUI / "src" / "codigo" / m.group(1)).read_text(encoding="utf-8").rstrip("\n"), quote=False)


for src in sorted((AQUI / "src").glob("*.body.html")):
    corpo = src.read_text(encoding="utf-8")
    m = re.match(r"<!--titulo: (.*?)-->\s*", corpo)
    assert m, f"{src.name}: falta a linha de titulo"
    titulo, corpo = m.group(1), corpo[m.end():]
    corpo = re.sub(r"\{\{codigo:([\w.-]+)\}\}", codigo, corpo)
    corpo = re.sub(r"\{\{base64:([\w.-]+)\}\}", lambda m: base64.b64encode((AQUI / "src" / "codigo" / m.group(1)).read_bytes()).decode(), corpo)
    doc = ("<!doctype html>\n<html lang=\"pt-BR\">\n<head>\n<meta charset=\"utf-8\">\n"
           "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">\n"
           f"<title>{titulo}</title>\n<style>\n{CSS}\n</style>\n<script>\n{JS}\n</script>\n</head>\n<body>\n{corpo}\n</body>\n</html>\n")
    assert not EXTERNO.search(doc), f"{src.name}: referencia externa"
    destino = AQUI / src.name.replace(".body.html", ".html")
    destino.write_text(doc, encoding="utf-8")
    print("gerado", destino.name, len(doc), "bytes")
