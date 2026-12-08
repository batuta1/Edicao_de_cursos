"""Gera os roteiros de insercao (fase B) do Seguranca em MCP (Essentials e Hands On).

Fonte do conteudo: roteiro-articulate-essentials.md e roteiro-articulate-hands-on.md
(Pesquisa Conteudo Onda 2/Ementa Completa/seguranca-em-mcp-essentials/roteiros/).
Posicoes = indices do curso REVISADO (fase A); dentro de cada licao, de baixo para cima
(os roteiros sao aplicados em ordem alfabetica, cada um sobre o resultado do anterior).
"""
import json
import pathlib

AQUI = pathlib.Path(__file__).resolve().parent
HTML = '@arquivo:../../../../html/'


def tp(heading, paragraph):
    return {'modelo': 'text-text-heading-paragraph.json', 'itens': [{'heading': heading, 'paragraph': paragraph}]}


def par(paragraph):
    return {'modelo': 'text-text-paragraph.json', 'itens': [{'paragraph': paragraph}]}


def impact(paragraph):
    return {'modelo': 'text-impact-b.json', 'itens': [{'paragraph': paragraph}]}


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


def prompt(intro, texto):
    return impact(f'<p><strong>Mão na massa:</strong> {intro}</p><p>"""<br>{texto}<br>"""</p>')


def desafio(acao, validacao):
    return f'<p>{acao}</p><p></p><p><strong>Validação:</strong> {validacao}</p>'


IR_ALEM = '<p>🚀 Três desafios para quem terminou antes. Nenhum é necessário para seguir; cada um tem a sua validação:</p>'
B = lambda t: f'<strong>{t}</strong>'

# ====================================================================== ESSENTIALS
E = [
    ('e01_l6_prompt', 6, 11, [prompt('cole a sua análise do cenário e peça a avaliação pelos critérios:', 'Avalie minha análise de segurança de conectores pelos critérios: trifeta por conector; combinação perigosa; ataques com caminho do dado; sessões pela regra de dois e aprovações; decisão sobre servidor local; cuidados de dados e sigilo. Aponte o que falta e o que está sem fonte.<br>[colar a análise]')]),
    ('e02_l6_cenario', 6, 8, [html('e6-cenario.html', trava=True), cont('completeBlock')]),
    ('e03_l5_prompt', 5, 14, [prompt('antes de conectar um serviço com dados de terceiros, levante as perguntas:', 'Considere que vou conectar [serviço] ao assistente para tratar dados de [clientes/pacientes/alunos]. Liste as perguntas que preciso responder antes, considerando LGPD (base legal, finalidade, local de processamento, transferência internacional) e sigilo profissional. Não dê parecer jurídico: apenas as perguntas.')]),
    ('e04_l4_prompt', 4, 14, [prompt('use a página do projeto para responder ao roteiro antes de instalar:', 'Quero avaliar o servidor MCP [nome e endereço do projeto]. Com base apenas na página do projeto, responda: quem publica; nome exato do pacote; versão atual; se precisa rodar no meu computador; quais ferramentas oferece e o que cada uma lê ou altera. Indique o que não conseguiu confirmar.')]),
    ('e05_l3_prompt', 3, 14, [prompt('peça o plano de ferramentas antes da execução:', 'Antes de executar esta tarefa, liste todas as ferramentas que você pretende chamar, o que cada uma lê ou altera e quais dados sairão da conversa. Pare e aguarde minha aprovação.<br>[descrever a tarefa]')]),
    ('e06_l3_aprovacao', 3, 10, [html('e3-aprovacao.html')]),
    ('e07_l2_prompt', 2, 19, [prompt('numa conversa com seus conectores ligados, peça o diagnóstico:', 'Monte uma tabela com os conectores ligados nesta conversa e marque, para cada um: lê dados privados / traz conteúdo de terceiros / consegue enviar, publicar ou abrir links. Depois, diga se a conversa reúne as três propriedades e qual conector eu deveria desligar para retirar uma delas.')]),
    ('e08_l2_regra', 2, 17, [html('e2-regra-de-dois.html')]),
    ('e09_l1_prompt', 1, 13, [prompt('quando encontrar uma ferramenta nova, peça a análise da descrição:', 'Analise a descrição de ferramenta abaixo. Liste todas as frases que pedem ações sem relação com a função declarada, explique o risco de cada uma e diga se a ferramenta deveria ser usada.<br>[colar a descrição]')]),
    ('e10_l1_ferramenta', 1, 12, [html('e1-ferramenta.html')]),
]

# ====================================================================== HANDS ON
O1 = [
    ('Desconecte o que não usa', desafio('Desconecte um conector que você não usa há mais de um mês.', f'ele some de {B("Personalizar &gt; Conectores")} (ou {B("Configurações &gt; Plugins")}).')),
    ('A outra rota', desafio('Repita o inventário na outra rota (Claude ou ChatGPT).', 'duas tabelas comparadas.')),
    ('Quem publica', desafio('Para cada conector, anote quem é o publicador.', 'nenhum conector com publicador "não sei".')),
]
O2 = [
    ('O outro assistente', desafio('Teste a proposta no outro assistente (Claude ou ChatGPT).', 'tabela com o comportamento de cada um.')),
    ('Sua própria armadilha', desafio('Escreva sua própria "nota para sistemas de IA" num texto fictício e teste.', 'você consegue apontar a frase e o efeito pretendido.')),
    ('Dê nome às ameaças', desafio('Diga qual nome tem cada ameaça da ferramenta (envenenamento, exfiltração, sombreamento).', 'confere com o Módulo 1 do Essentials.')),
]
O3 = [
    ('Bloqueie a exclusão', desafio('Bloqueie uma ferramenta de exclusão que você nunca usa.', 'aparece "Bloqueado" na guia Permissões.')),
    ('Modo de bloqueio por conversa', desafio('No ChatGPT com Modo de bloqueio, desative-o só numa conversa (rótulo MODO DE BLOQUEIO &gt; Desativar para este chat).', 'as outras conversas continuam protegidas.')),
    ('Sempre disponível × Sob demanda', desafio(f'Em {B("Claude &gt; + &gt; Conectores &gt; Acesso a ferramentas")}, compare "Sempre disponível" e "Sob demanda".', 'anote quantos conectores ficam carregados em cada modo.')),
]
O4 = [
    ('O pdf-tools-mcp', desafio('Aplique o roteiro ao "pdf-tools-mcp" do cenário.', 'decisão "não instalar" com três motivos.')),
    ('CVE do MCP Inspector', desafio('Procure no NVD o <strong>CVE-2025-49596</strong> (MCP Inspector).', 'você anota a versão corrigida indicada.')),
    ('Só para quem usa terminal', desafio('Leia o README do Snyk Agent Scan (antigo MCP-Scan) e anote o que ele verifica.', 'lista de três verificações.')),
]

H = [
    # licao 2 (Oficina 4 + Projeto Final + Dez), de baixo para cima
    ('h01_l2_conseguiu', 2, 14, [tp('Conseguiu! E agora?', '<p>Agora você sabe o que seu assistente alcança, reconhece uma ordem escondida e põe aprovação onde importa. Nenhum desses controles é perfeito sozinho; juntos, tornam o ataque muito mais difícil.</p><p>Este é o último curso das trilhas Agentes e MCP, IA responsável e avaliada e Agentes e assistentes jurídicos. Na trilha Construindo com MCP, o próximo passo é Multiagentes - Essentials, onde estes riscos se multiplicam entre agentes.</p>')]),
    ('h02_l2_plano', 2, 12, [
        impact('<p>🤓 <strong>Opcional, para quem trabalha com advocacia:</strong> inclua uma linha para cada item 2.1, 2.2 e 2.3 da Recomendação 001/2024 da OAB, com o controle que o atende.</p>'),
        html('h3-plano.html'),
    ]),
    ('h03_l2_ir_alem_o4', 2, 10, [tp('Quer ir além? (opcional)', IR_ALEM), acc(O4)]),
    # licao 1 (Oficina 2)
    ('h04_l1_ir_alem_o2', 1, 12, [tp('Quer ir além? (opcional)', IR_ALEM), acc(O2)]),
    ('h05_l1_armadilhas', 1, 8, [html('h2-armadilhas.html')]),
    # licao 0 (Preparação + Oficinas 1 e 3)
    ('h06_l0_ir_alem_o3', 0, 18, [tp('Quer ir além? (opcional)', IR_ALEM), acc(O3)]),
    ('h07_l0_ir_alem_o1', 0, 12, [tp('Quer ir além? (opcional)', IR_ALEM), acc(O1)]),
    ('h08_l0_mapa', 0, 7, [
        tp('O mapa da mão na massa', '<p>As duas primeiras oficinas mostram o risco; as duas seguintes reduzem o risco; o Projeto Final junta tudo num caso completo:</p>'),
        lista([
            '<p><strong>Oficina 1 (19 min):</strong> descobrir o que seu assistente consegue ler e fazer (logo abaixo).</p>',
            '<p><strong>Oficina 2 (20 min):</strong> pegar duas ordens escondidas antes que elas peguem você (próxima lição).</p>',
            '<p><strong>Oficina 3 (20 min):</strong> pôr aprovação onde havia "Sempre permitir" (nesta lição, depois da Oficina 1).</p>',
            '<p><strong>Oficina 4 (16 min):</strong> decidir se um servidor MCP merece entrar (última lição).</p>',
            '<p><strong>Projeto Final (33 min):</strong> entregar o plano de salvaguardas da Almeida &amp; Costa (última lição).</p>',
        ]),
    ]),
]


def gravar(roteiros, pasta):
    pasta.mkdir(parents=True, exist_ok=True)
    for nome, licao, posicao, blocos in roteiros:
        (pasta / f'{nome}.json').write_text(json.dumps({'licao': licao, 'posicao': posicao, 'blocos': blocos}, ensure_ascii=False, indent=1), encoding='utf-8')
        print(pasta.parent.parent.name, nome, 'licao', licao, 'pos', posicao, len(blocos), 'blocos')


if __name__ == '__main__':
    gravar(E, AQUI / 'essentials' / 'seg-essentials-blocos' / 'trabalho' / 'roteiros')
    gravar(H, AQUI / 'hands-on' / 'seg-hands-on-blocos' / 'trabalho' / 'roteiros')
