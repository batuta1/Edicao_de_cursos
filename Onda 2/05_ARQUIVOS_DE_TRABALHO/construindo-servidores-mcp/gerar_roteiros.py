"""Gera os roteiros de insercao (fase B) do Construindo Servidores MCP (Essentials e Hands On).

Fonte do conteudo: roteiro-articulate-essentials.md e roteiro-articulate-hands-on.md
(Pesquisa Conteudo Onda 2/Ementa Completa/construindo-servidores-mcp-hands-on/roteiros/).
Posicoes = indices do curso REVISADO (fase A); dentro de cada licao, de baixo para cima
(os roteiros sao aplicados em ordem alfabetica, cada um sobre o resultado do anterior).
"""
import json
import pathlib

AQUI = pathlib.Path(__file__).resolve().parent
HTML = '@arquivo:../../../../html/'


def tp(heading, paragraph):
    return {'modelo': 'text-text-heading-paragraph.json', 'itens': [{'heading': heading, 'paragraph': paragraph}]}


def lista(itens):
    return {'modelo': 'list-list-numbered.json', 'itens': [{'paragraph': x} for x in itens]}


def acc(itens):
    return {'modelo': 'interactive-interactive-accordion.json', 'itens': [{'title': t, 'description': d} for t, d in itens]}


def cont(tipo=''):
    item = {'title': 'Continue'}
    if tipo:
        item['type'] = tipo
    return {'modelo': 'divider-continue-continue.json', 'itens': [item]}


def html(arquivo, trava=False, largura='1'):
    b = {'modelo': 'html-html-inline.json', 'itens': [{'srcdoc': HTML + arquivo}], 'settings': {'width': largura}}
    if trava:
        b['settings']['hasCustomCompletion'] = True
    return b


def desafio(acao, validacao):
    return f'<p>{acao}</p><p></p><p><strong>Validação:</strong> {validacao}</p>'


IR_ALEM = '<p>🚀 Três desafios para quem terminou antes. Nenhum é necessário para seguir; cada um tem a sua validação:</p>'

# ====================================================================== ESSENTIALS
E = [
    ('e01_l6_ficha', 6, 11, [html('e6-ficha.html', trava=True), cont('completeBlock')]),
    ('e02_l4_caminhos', 4, 12, [html('e4-caminhos.html')]),
    ('e03_l3_defeitos', 3, 10, [html('e3-defeitos.html')]),
    ('e04_l2_nomes', 2, 12, [html('e2-nomes.html')]),
    ('e05_l1_geracao', 1, 12, [html('e1-geracao.html')]),
    ('e06_l0_node', 0, 11, [html('e0-node.html')]),
]

# ====================================================================== HANDS ON
O1 = [
    ('Ferramenta de bancos', desafio('Crie <strong>consultar_banco(codigo)</strong> sobre https://brasilapi.com.br/api/banks/v1/{codigo}.', 'o código 1 devolve "Banco do Brasil S.A."')),
    ('Ache o seu log no Console', desafio('Depois de consultar um CEP, abra <strong>MCP Inspector &gt; Console</strong> e ache a linha do logger.info.', '"consultando CEP 01310100" aparece no Console, e a ferramenta continua respondendo.')),
    ('CEP com hífen', desafio('Faça a ferramenta aceitar CEP com hífen: troque o pattern por ^\\d{5}-?\\d{3}$ e remova o hífen antes de chamar a API.', '01310-100 devolve Avenida Paulista.')),
]
O2_TRAVAR = [
    ('Uma era lista as ferramentas e a outra não', '<p>Atualize o SDK: <strong>uv add "mcp[cli]&gt;=2"</strong>.</p>'),
    ('O resultado vem só como texto, sem estrutura', '<p>O retorno está como dict solto: use TypedDict ou list[...].</p>'),
    ('O ano 26 é aceito', '<p>Faltou ge=1900, le=2199 no Field.</p>'),
]
O2 = [
    ('Só os feriados em dia útil', desafio('Crie <strong>feriados_em_dia_util(ano)</strong>, que devolve só os feriados que caem de segunda a sexta.', '2026 devolve 12.')),
    ('Recurso com parâmetro', desafio('Transforme a ajuda num recurso com parâmetro, <strong>ajuda://{topico}</strong>.', 'ele aparece na lista de modelos de recurso do Inspector.')),
    ('Chamada pelo Inspector CLI', desafio('Rode <strong>--method tools/call --tool-name listar_feriados --tool-arg ano=2026</strong> no Inspector CLI.', 'a resposta traz os 14 feriados em JSON.')),
]
O3 = [
    ('Piore a descrição de propósito', desafio('Troque a descrição de listar_feriados por "lista coisas", reinicie o Claude e refaça os pedidos 2 e 3.', 'você registra se o Claude ainda escolhe a ferramenta e restaura a descrição boa.')),
    ('Use o prompt pelo menu', desafio('Abra <strong>Claude Desktop &gt; + &gt; Connectors &gt; servidor-brasil &gt; planejar_prazo</strong>.', 'o Claude chama listar_feriados antes de propor o cronograma.')),
    ('Rota A: escopo project', desafio('Repita o claude mcp add com <strong>--scope project</strong>.', 'aparece na pasta um arquivo .mcp.json com o servidor, pronto para ir ao repositório da equipe.')),
]
O4 = [
    ('Porte também listar_feriados', desafio('Porte listar_feriados para o servidor remoto e publique de novo.', 'o Claude responde quantos feriados de 2026 caem numa segunda-feira (4).')),
    ('Empacote como MCPB', desafio('Empacote o servidor local da Oficina 3 como MCPB: <strong>npm install -g @anthropic-ai/mcpb</strong>, depois <strong>mcpb init</strong> e <strong>mcpb pack</strong> na pasta.', 'abrir o .mcpb no Claude Desktop mostra a tela de instalação.')),
    ('Prepare a entrada no MCP Registry', desafio('Gere o server.json com <strong>mcp-publisher init</strong> e valide com <strong>mcp-publisher validate</strong>, sem publicar.', 'a descrição tem até 100 caracteres e a validação passa.')),
]

H = [
    # licao 0 (Preparação + Oficina 1), de baixo para cima
    ('h01_l0_ir_alem', 0, 17, [tp('Quer ir além? (opcional)', IR_ALEM), acc(O1)]),
    ('h02_l0_codigo', 0, 12, [html('h1-server.html')]),
    ('h03_l0_mapa', 0, 3, [
        tp('O mapa da mão na massa', '<p>As oficinas vão em sequência; cada uma termina com algo que o Inspector ou o Claude comprovam:</p>'),
        lista([
            '<p><strong>Oficina 1 (22 min):</strong> dar ao Claude uma consulta de CEP que não aceita lixo.</p>',
            '<p><strong>Oficina 2 (16 min):</strong> somar feriados, um prompt e um recurso, testando nas duas eras (próxima lição).</p>',
            '<p><strong>Oficina 3 (19 min):</strong> ligar o servidor ao Claude e provar que ele escolhe a ferramenta certa (próxima lição).</p>',
            '<p><strong>Oficina 4 (24 min):</strong> pôr o servidor na internet e usá-lo como conector (última lição).</p>',
            '<p><strong>Projeto Final (28 min):</strong> construir do zero um servidor de inflação oficial (última lição).</p>',
        ]),
    ]),
    # licao 1 (Oficinas 2 e 3)
    ('h04_l1_ir_alem_o3', 1, 19, [tp('Quer ir além? (opcional)', IR_ALEM), acc(O3)]),
    ('h05_l1_config', 1, 13, [html('h3-config.html')]),
    ('h06_l1_o2_extras', 1, 10, [
        tp('Se travar na Oficina 2', '<p>🚑 Abra o item que corresponde ao seu problema:</p>'), acc(O2_TRAVAR),
        tp('Quer ir além? (opcional)', IR_ALEM), acc(O2),
    ]),
    ('h07_l1_codigo', 1, 6, [html('h2-feriados.html')]),
    # licao 2 (Oficina 4 + Projeto Final)
    ('h08_l2_gabarito', 2, 17, [html('h5-gabarito.html')]),
    ('h09_l2_ir_alem_o4', 2, 9, [tp('Quer ir além? (opcional)', IR_ALEM), acc(O4)]),
    ('h10_l2_codigo', 2, 5, [html('h4-remoto.html')]),
]


def gravar(roteiros, pasta):
    pasta.mkdir(parents=True, exist_ok=True)
    for nome, licao, posicao, blocos in roteiros:
        (pasta / f'{nome}.json').write_text(json.dumps({'licao': licao, 'posicao': posicao, 'blocos': blocos}, ensure_ascii=False, indent=1), encoding='utf-8')
        print(pasta.parent.parent.name, nome, 'licao', licao, 'pos', posicao, len(blocos), 'blocos')


if __name__ == '__main__':
    gravar(E, AQUI / 'essentials' / 'mcp-essentials-blocos' / 'trabalho' / 'roteiros')
    gravar(H, AQUI / 'hands-on' / 'mcp-hands-on-blocos' / 'trabalho' / 'roteiros')
