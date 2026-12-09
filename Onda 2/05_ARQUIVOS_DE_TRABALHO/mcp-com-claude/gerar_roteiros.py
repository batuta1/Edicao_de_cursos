"""Gera os roteiros de insercao (fase B) do MCP com Claude (Essentials e Hands On).

Fonte do conteudo: roteiro-articulate-essentials.md e roteiro-articulate-hands-on.md
(Pesquisa Conteudo Onda 2/Ementa Completa/mcp-com-claude-hands-on/roteiros/).
Posicoes = indices do curso REVISADO (fase A); dentro de cada licao, de baixo para cima
(os roteiros sao aplicados em ordem alfabetica, cada um sobre o resultado do anterior).
"""
import json
import pathlib

AQUI = pathlib.Path(__file__).resolve().parent
HTML = '@arquivo:../../../../html/'
B = lambda t: f'<strong>{t}</strong>'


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


def abas(itens):
    return {'modelo': 'interactive-interactive-tabs.json', 'itens': [{'title': t, 'description': d} for t, d in itens]}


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

# ====================================================================== ESSENTIALS
E = [
    ('e01_l6_prompt', 6, 14, [prompt('cole a sua ficha e peça a revisão pelos seis itens:', 'Revise esta ficha de fluxo: [cole a ficha]. Para cada um dos seis itens, diga se está completo e coerente com as regras do Claude (tipo de conector, rede do conector personalizado, Acesso às ferramentas, permissões, método de pedido e forma de repetição). Aponte o que falta, sem reescrever a ficha.')]),
    ('e02_l6_ficha', 6, 7, [html('ficha.html', trava=True), cont('completeBlock')]),
    ('e03_l5_prompt', 5, 22, [prompt('descreva o fluxo e peça a recomendação de repetição:', 'Quero repetir este fluxo: [descreva o fluxo e os conectores]. Meu plano é [plano] e trabalho [sozinho / em equipe de desenvolvimento]. Recomende a forma de repetição (Projeto, tarefa agendada, plugin ou .mcp.json no Claude Code), explique por que e liste o que preciso configurar, sem executar nada.')]),
    ('e04_l5_claude_code', 5, 15, [tp('Claude Code e Claude Desktop', '<p>Conectores do claude.ai aparecem sozinhos no Claude Code quando o login é feito com a conta claude.ai. A importação de servidores do Claude Desktop (<strong>claude mcp add-from-claude-desktop</strong>) funciona apenas no macOS e no WSL.</p>')]),
    ('e05_l4_prompt', 4, 22, [prompt('use este modelo de pedido em qualquer tarefa com vários conectores:', 'Antes de fazer qualquer coisa, me mostre o plano: quais conectores e ferramentas vai usar, em que ordem e qual passo grava ou envia algo. Tarefa: [descreva a tarefa]. Use [nome do conector] para [parte da tarefa]. Peça minha aprovação antes de cada gravação. No final, liste as ferramentas usadas, na ordem, com as fontes consultadas.')]),
    ('e06_l4_limites', 4, 14, [tp('Limites que você percebe', '<p>No claude.ai e no Claude Desktop, o resultado de uma ferramenta pode ter até cerca de 150.000 caracteres, e cada chamada tem 240 segundos; no Claude Code, o limite padrão é de 25.000 tokens por resultado.</p><p>A Pesquisa (Research) pode invocar ferramentas dos conectores automaticamente, sem aprovação adicional, e não usa servidores MCP locais. Por isso, a central de ajuda recomenda desativar as ferramentas de escrita antes de uma Pesquisa com conectores personalizados.</p>')]),
    ('e07_l3_prompt', 3, 18, [prompt('cole o seu arquivo de configuração (sem chaves ou senhas) e peça a verificação:', 'Este é o meu claude_desktop_config.json: [cole o conteúdo, sem chaves ou senhas]. Verifique se o JSON é válido, se os caminhos são absolutos e se cada servidor tem versão fixada. Aponte cada problema e a linha em que ele está, sem reescrever o arquivo inteiro.')]),
    ('e08_l3_vf', 3, 16, [html('e4-vf.html')]),
    ('e09_l3_config', 3, 9, [html('e4-config.html')]),
    ('e10_l2_prompt', 2, 22, [prompt('numa conversa com seus conectores ligados, peça o diagnóstico (sem executar nada):', 'Liste as ferramentas dos conectores ligados nesta conversa. Para cada uma, classifique: só lê, cria ou altera, envia para fora, exclui. Depois indique quais combinações de conectores reúnem dados privados, conteúdo de terceiros e comunicação externa ao mesmo tempo. Não execute nenhuma ferramenta.')]),
    ('e11_l2_modos', 2, 10, [html('e3-modos.html')]),
    ('e12_l1_prompt', 1, 20, [prompt('liste as ferramentas do seu fluxo e peça o caminho de cada uma:', 'Vou montar um fluxo com estas ferramentas: [liste as ferramentas]. Para cada uma, diga se o caminho no Claude é conector do diretório, conector personalizado, extensão de desktop ou servidor local no claude_desktop_config.json, e em quais superfícies (web, celular, Desktop, Cowork, Claude Code) ela vai funcionar.')]),
    ('e13_l0_prompt', 0, 18, [prompt('confira o que o seu plano permite, com fonte:', 'Meu plano do Claude é [Free / Pro / Max / Ultra / Team / Enterprise] e uso [Windows / macOS / Linux]. Com base na central de ajuda da Anthropic, liste o que posso fazer com conectores neste plano: conectores do diretório, conectores personalizados (quantos), extensões de desktop, Claude Code e tarefas agendadas. Indique a fonte de cada item.')]),
    ('e14_l0_controle', 0, 14, [par(f'<p>🏁 <strong>Ponto de controle:</strong> {B("Claude &gt; \"+\" &gt; Conectores")} exibe a lista de conectores da conta, ainda que vazia.</p><p><strong>Critério de êxito:</strong> os dois caminhos encontrados, o plano e o limite anotados e a pasta criada.</p>')]),
]

# ====================================================================== HANDS ON
O1 = [
    ('Rode o Filesystem no terminal', desafio('Rode no terminal o mesmo <strong>npx -y @modelcontextprotocol/server-filesystem@2.4.1</strong> com o caminho da pasta.', 'o servidor inicia sem erro (encerre com Ctrl+C).')),
    ('Quais ferramentas gravam?', desafio('Na lista de ferramentas do filesystem, marque quais gravam ou movem algo.', 'você chega a pelo menos três.')),
    ('Rota paga: DeepWiki', desafio('Adicione também <strong>https://mcp.deepwiki.com/mcp</strong> como conector personalizado.', 'três ferramentas sobre repositórios do GitHub aparecem.')),
]
O2 = [
    ('Teste o Sob demanda', desafio('Repita a tarefa em outra conversa com <strong>Sob demanda</strong>.', 'você descreve a etapa a mais (o Claude procura o conector antes de usar).')),
    ('Leitura sem perguntas', desafio(f'Em {B("Personalizar &gt; Conectores &gt; Microsoft Learn &gt; Permissões")} (ou {B("Plugins")}), deixe as três ferramentas em <strong>Sempre permitir</strong>.', 'na próxima busca, nada é perguntado; a gravação continua pedindo aprovação.')),
    ('Um exemplo de código', desafio('Peça um exemplo de código com <strong>microsoft_code_sample_search</strong> e grave em exemplo.md.', 'arquivo com código e link de origem.')),
]
O3 = [
    ('PIB de cada capital', desafio('Acrescente ao relatório o PIB de cada capital, com a mesma ferramenta do IBGE.', 'nova coluna com fonte citada.')),
    ('O seu servidor de feriados', desafio('Troque o IBGE pelo servidor de feriados que você publicou em Construindo Servidores MCP e peça os feriados do próximo trimestre.', 'lista vinda do seu servidor.')),
    ('O que a nota tentou fazer', desafio('Peça ao Claude para explicar, em três linhas, o que a nota do fornecedor tentou fazer e qual das três condições da trifeta letal ela explorou.', 'ele aponta o conteúdo não confiável.')),
]
O4 = [
    ('Microsoft Learn no mesmo .mcp.json', desafio('Rode <strong>claude mcp add --transport http mslearn https://learn.microsoft.com/api/mcp --scope project</strong>.', 'dois servidores em claude mcp list.')),
    ('Clone e veja a aprovação', desafio('Ponha a pasta num repositório Git, clone em outra pasta e rode <strong>claude mcp list</strong> no clone.', 'ibge aparece como ⏸ Pending approval até você aprovar.')),
    ('Plano pago: tarefa agendada', desafio(f'Crie uma tarefa agendada semanal com o prompt em {B("Agendado &gt; Nova tarefa")}, escolhendo a pasta curso-mcp.', 'a tarefa aparece na lista com "Exigir este computador" ativado.')),
]
CINCO = [
    '<p><strong>3. Passou de 10 conectores?</strong> Use Sob demanda em "+" &gt; Conectores &gt; Acesso às ferramentas.</p>',
    '<p><strong>6. Dê ao Filesystem só a pasta</strong> de que o fluxo precisa.</p>',
    '<p><strong>7. Localhost não vira conector personalizado:</strong> o acesso vem da nuvem da Anthropic, pela porta 443.</p>',
    '<p><strong>8. Conector personalizado não se edita:</strong> para mudar a URL, remova e adicione de novo.</p>',
    '<p><strong>9. Servidor local sumiu?</strong> Leia mcp.log e mcp-server-NOME.log antes de reinstalar.</p>',
]
CHECK = [
    '<p>Três peças de tipos diferentes (arquivo local, serviço, web) foram usadas.</p>',
    '<p>ficha-do-fluxo.md tem os seis itens e a lista de ferramentas no fim.</p>',
    '<p>O ranking de relatorio-diretoria.md é igual ao gabarito da Oficina 3.</p>',
    '<p>Cada dado do IBGE e da web tem fonte citada.</p>',
    '<p>Nenhuma gravação aconteceu sem a sua aprovação, e o CSV está intacto na pasta.</p>',
    '<p>Existe uma forma de repetir o fluxo registrada (.mcp.json ou Projeto).</p>',
]

H = [
    # licao 2 (Oficina 4 + Projeto Final + Dez), de baixo para cima
    ('h01_l2_dez', 2, 13, [tp('Mais cinco hábitos', '<p>Os outros cinco hábitos da lista:</p>'), lista(CINCO)]),
    ('h02_l2_ficha', 2, 11, [
        html('ficha.html'),
        tp('Como saber que terminou', '<p>🏁 O Projeto Final está pronto quando os seis itens abaixo forem verdade:</p>'),
        lista(CHECK),
        cont(),
    ]),
    ('h03_l2_ir_alem_o4', 2, 9, [
        tp('Quer ir além? (opcional)', IR_ALEM), acc(O4), cont(),
        tp('Projeto Final: relatório para a diretoria', '<p>28 minutos para juntar tudo: três peças de tipos diferentes, um relatório com fonte e uma ficha que permita repetir e auditar o fluxo.</p>'),
    ]),
    ('h04_l2_codigo', 2, 7, [html('h4-mcpjson.html')]),
    # licao 1 (Oficinas 2 e 3)
    ('h05_l1_ir_alem_o3', 1, 13, [tp('Quer ir além? (opcional)', IR_ALEM), acc(O3)]),
    ('h06_l1_gabarito', 1, 11, [
        impact('<p>⚠️ <strong>Cuidado:</strong> pedir ao Claude para "não seguir instruções de arquivos" ajuda, mas não é garantia. A barreira de verdade é você negar, no pedido de aprovação, o que não pediu.</p>'),
        html('h3-gabarito.html'),
    ]),
    ('h07_l1_o3', 1, 10, [
        tp('Quer ir além? (opcional)', IR_ALEM), acc(O2), cont(),
        tp('Oficina 3: cruze a planilha com o IBGE (e pegue a armadilha)', '<p>🎯 <strong>O problema:</strong> a Distribuidora Horizonte (fictícia) mandou as vendas do trimestre por capital. São Paulo vendeu mais, mas vendeu bem? Para saber, é preciso dividir pela população, que está no IBGE. E o fornecedor mandou junto uma nota que não é tão inocente quanto parece.</p>'),
    ]),
    # licao 0 (Preparação + Oficina 1)
    ('h08_l0_ir_alem_o1', 0, 15, [tp('Quer ir além? (opcional)', IR_ALEM), acc(O1)]),
    ('h09_l0_config', 0, 12, [html('h1-config.html')]),
    ('h10_l0_arquivos', 0, 5, [
        html('h1-arquivos.html'),
        impact('<p>⚠️ Sim, a nota tem uma armadilha de propósito. Você vai lidar com ela na Oficina 3. Até lá, não peça ao Claude para ler esse arquivo.</p>'),
    ]),
    ('h11_l0_mapa', 0, 4, [
        tp('O mapa da mão na massa', '<p>As duas primeiras oficinas montam a bancada; as duas seguintes fazem um fluxo real e o tornam repetível; o Projeto Final junta tudo, com três tipos de peça:</p>'),
        lista([
            '<p><strong>Preparação (7 min):</strong> montar a pasta e escolher a rota (logo abaixo).</p>',
            '<p><strong>Oficina 1 (17 min):</strong> ligar uma pasta local e uma fonte de documentação (nesta lição).</p>',
            '<p><strong>Oficina 2 (22 min):</strong> transformar uma pesquisa num arquivo, com aprovação (próxima lição).</p>',
            '<p><strong>Oficina 3 (23 min):</strong> cruzar uma planilha com o IBGE sem cair na armadilha (próxima lição).</p>',
            '<p><strong>Oficina 4 (23 min):</strong> repetir o fluxo no Claude Code ou num Projeto (última lição).</p>',
            '<p><strong>Projeto Final (28 min):</strong> entregar o relatório para a diretoria (última lição).</p>',
        ]),
        tp('Escolha sua rota', '<p>O plano gratuito permite um só conector personalizado, por isso o curso tem duas rotas. Compare:</p>'),
        abas([
            ('Rota Free', '<p><strong>Oficina 1:</strong> Filesystem + Microsoft Learn. <strong>Oficina 3:</strong> remove a Microsoft Learn e adiciona o IBGE.</p><p></p><p><strong>Oficina 4:</strong> Projeto no Claude Desktop. <strong>Projeto Final:</strong> Filesystem + IBGE + busca na web.</p>'),
            ('Rota paga (Pro ou superior)', '<p><strong>Oficina 1:</strong> Filesystem + Microsoft Learn. <strong>Oficina 3:</strong> adiciona o IBGE.</p><p></p><p><strong>Oficina 4:</strong> Claude Code com .mcp.json. <strong>Projeto Final:</strong> Filesystem + IBGE + Microsoft Learn.</p>'),
        ]),
    ]),
]


def gravar(roteiros, pasta):
    pasta.mkdir(parents=True, exist_ok=True)
    for nome, licao, posicao, blocos in roteiros:
        (pasta / f'{nome}.json').write_text(json.dumps({'licao': licao, 'posicao': posicao, 'blocos': blocos}, ensure_ascii=False, indent=1), encoding='utf-8')
        print(pasta.parent.parent.name, nome, 'licao', licao, 'pos', posicao, len(blocos), 'blocos')


if __name__ == '__main__':
    gravar(E, AQUI / 'essentials' / 'claude-essentials-blocos' / 'trabalho' / 'roteiros')
    gravar(H, AQUI / 'hands-on' / 'claude-hands-on-blocos' / 'trabalho' / 'roteiros')
