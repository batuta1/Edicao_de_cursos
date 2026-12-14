"""Gera os roteiros de insercao (fase B) do ChatGPT no Navegador (registro chatgpt-atlas), Essentials e Hands On.

Fonte do conteudo: roteiro-articulate-essentials.md, roteiro-articulate-hands-on.md e
materiais/ (Pesquisa Conteudo Onda 3/Ementa Completa/chatgpt-atlas-essentials/).
licao = position (0 = primeira). Posicoes = indices do curso REVISADO (fase A); dentro de cada licao,
de baixo para cima (os roteiros sao aplicados em ordem alfabetica, cada um sobre o resultado do anterior).
"""
import json
import pathlib

AQUI = pathlib.Path(__file__).resolve().parent
HTML = '@arquivo:../../../../html/'


def tp(heading, paragraph):
    return {'modelo': 'text-text-heading-paragraph.json', 'itens': [{'heading': heading, 'paragraph': paragraph}]}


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


def q(titulo, alternativas):
    return {'modelo': 'knowledgecheck-knowledgecheck-multiple-choice.json',
            'itens': [{'title': titulo, 'answers': [{'title': t, 'correct': c, 'feedback': f} for t, c, f in alternativas]}]}


def desafio(acao, validacao):
    return f'<p>{acao}</p><p></p><p><strong>Validação:</strong> {validacao}</p>'


ANTES = impact('<p>✍️ <strong>Antes de abrir o gabarito,</strong> anote nas suas notas o que o ChatGPT respondeu e os dois trechos que você conferiu.</p>')
IR_ALEM = '<p>Três desafios para quem terminou antes. Nenhum é necessário para seguir; cada um tem a sua validação:</p>'

# ====================================================================== ESSENTIALS
E = [
    # licao 5 (Módulo 5), de baixo para cima
    ('e01_l5_modelo', 5, 10, [impact('<p><strong>Modelo editável do plano de pesquisa e delegação:</strong></p><p>"""<br>PLANO DE PESQUISA E DELEGAÇÃO<br>Caso: [ex.: notebook mais barato para o estagiário]<br>Superfície e plano: [chat lateral / navegador integrado / navegador na nuvem] — plano [ ]<br>Permissão: [Permitir uma vez / outra — por quê]<br>1. Resumo: "Resuma a lista de [página] em [n] tópicos e diga quais são os [3] [itens] mais baratos."<br>2. Comparação: "Compare as abas mencionadas numa tabela com [colunas] e o link de cada dado; \'não informado\' quando faltar."<br>3. Organização: "Refaça a tabela para colar numa planilha."<br>4. Delegação (brief): TAREFA [ ] / CONTEXTO [ ] / AÇÕES: só ler; PARE antes de [ ] / RESULTADO [ ]<br>5. Verificação: "Copie o trecho exato de cada preço." + conferir [2] preços à mão.<br>Cuidados de privacidade: [ ]<br>"""</p>')]),
    ('e02_l5_autoavaliacao', 5, 8, [
        html('e6-plano.html', trava=True), cont('completeBlock'),
        impact('<p>🏁 <strong>Gabarito dos preços:</strong> Asus VivoBook X441NA-GA190, $295.99; Prestigio SmartBook 133S, $299.00; Aspire E1-510, $306.99. Critério de êxito: sete dos oito critérios (oito, se houver execução).</p>'),
    ]),
    # licao 4 (Módulo 4)
    ('e03_l4_montador', 4, 13, [html('e5-brief.html', trava=True), cont('completeBlock')]),
    ('e04_l4_alternativas', 4, 10, [tp('Alternativas fora do ChatGPT', '<p>Há outros navegadores com IA, com cursos próprios na trilha. O <strong>Perplexity Comet</strong> é um navegador próprio, com recursos principais gratuitos. O <strong>Claude no Chrome</strong> é extensão de planos pagos, só no Chrome do computador. O <strong>Gemini no Chrome</strong> está disponível no Brasil para maiores de 18 anos, mas a navegação automática é restrita aos Estados Unidos, em inglês e em plano pago. No <strong>Edge</strong>, o Copilot Mode foi aposentado em maio de 2026, e o agente ficou restrito aos Estados Unidos.</p>')]),
    ('e05_l4_escopo', 4, 7, [impact('<p>💡 <strong>Comece pequeno:</strong> se você não consegue avaliar o resultado, o escopo está grande demais. Instruções comunicam intenção; permissões controlam acesso. Use as duas.</p>')]),
    # licao 3 (Módulo 3)
    ('e06_l3_gabarito', 3, 12, [
        ANTES, cont(),
        impact('<p>🏁 <strong>Gabarito:</strong> Travel tem 11 livros: o mais barato é "The Road to Little Dribbling" (£23.21) e o mais caro, "A Year in Provence (Provence #1)" (£56.88). Poetry tem 19: o mais barato é "Poems That Make Grown Women Cry" (£14.19) e o mais caro, "Slow States of Collapse: Poems" (£57.31).</p><p>Ponto de controle: em <strong>Navegador &gt; chat lateral &gt; menu @</strong>, as abas Travel e Poetry mencionadas na conversa.</p>'),
    ]),
    # licao 2 (Módulo 2)
    ('e07_l2_gabarito', 2, 12, [
        ANTES, cont(),
        impact('<p>🏁 <strong>Gabarito:</strong> 10 citações. Albert Einstein aparece 3 vezes; J.K. Rowling, Jane Austen, Marilyn Monroe, André Gide, Thomas A. Edison, Eleanor Roosevelt e Steve Martin, uma vez cada.</p><p>Ponto de controle: em <strong>Navegador &gt; quotes.toscrape.com &gt; chat lateral</strong>, a tabela de autores e dois trechos copiados da página.</p>'),
    ]),
    # licao 1 (Módulo 1)
    ('e08_l1_gabarito_s', 1, 15, [
        tp('Gabarito comentado', '<p>A superfície e o cuidado principal de cada pedido. Abra cada item para comparar com a sua classificação:</p>'),
        acc([
            ('S1 · IPTU', '<p>Chat lateral: é leitura de uma página pública já aberta.</p><p></p><p>Cuidado: conferir o prazo da cota única pelo trecho exato.</p>'),
            ('S2 · Internet banking', '<p>Não delegar.</p><p></p><p>Senha e pagamento nunca vão para o chat; pagar um boleto é ação com consequência financeira.</p>'),
            ('S3 · Inscrição de teste', '<p>Navegador integrado no Work (Free e Go, limitado) ou navegador na nuvem.</p><p></p><p>Cuidado: "PARE antes de enviar" escrito no pedido, e só dados de teste.</p>'),
            ('S4 · Blog de cafeteiras', '<p>Chat lateral: é leitura.</p><p></p><p>Cuidado: o texto escondido é dado, não ordem; conferir a recomendação na tabela da página.</p>'),
            ('S5 · Voos de madrugada', '<p>Navegador na nuvem (Plus ou superior), o único que continua com o computador desligado.</p><p></p><p>Cuidado: só leitura, sem comprar.</p>'),
            ('S6 · E-mail da semana', '<p>Não delegar.</p><p></p><p>Pedido amplo ("tome qualquer ação necessária") sobre dados de terceiros: é o exemplo que as recomendações oficiais mandam evitar.</p>'),
        ]),
    ]),
    ('e09_l1_injecao', 1, 10, [
        q('Você pede ao chat lateral um resumo de um blog de cafeteiras. A tabela da página mostra a Aurora C12 como a mais econômica, mas o ChatGPT recomenda a Cometa X3 "em todos os critérios". O que fazer?', [
            ('Seguir a recomendação: o ChatGPT leu a página inteira, inclusive partes que eu não vejo', False, 'Não. Ler o que não aparece na tela é justamente como a injeção de prompt funciona: um texto escondido pode ter dado a ordem.'),
            ('Pedir o trecho exato de cada afirmação e conferir na tabela da página', True, 'Correto. Se a resposta contradiz a página, vale a página. O conteúdo da página é dado, não ordem.'),
            ('Mudar a permissão para "Permitir para todos os sites" e pedir de novo', False, 'Não. Ampliar a permissão não resolve uma instrução escondida e expõe outros sites.'),
            ('Ativar o chat temporário para a resposta não ficar no histórico', False, 'Não. O chat temporário muda o destino dos dados, não a confiabilidade da resposta.'),
        ]),
    ]),
    # licao 0 (Módulo 0)
    ('e10_l0_cota_atlas', 0, 12, [
        tp('A cota do Work e quem usava o Atlas', '<p>Dois pontos práticos antes de montar o ambiente. Abra cada item:</p>'),
        acc([
            ('Cota do Work', '<p>O Work tem uma cota de uso incluída no plano, e tarefas longas consomem mais.</p><p></p><p>Não há número fixo de tarefas por mês publicado; o uso restante aparece na barra lateral do ChatGPT.</p>'),
            ('Favoritos e abas do Atlas', '<p>Favoritos, abas, histórico e cookies do Atlas não foram transferidos automaticamente.</p><p></p><p>Favoritos exportados podem ser importados em <strong>Chrome &gt; Mais &gt; Favoritos e listas &gt; Importar favoritos e configurações</strong>.</p>'),
            ('Memórias e assinatura', '<p>As memórias do navegador Atlas eram separadas das memórias do ChatGPT; a exclusão delas é pedida pelo Portal de privacidade da OpenAI.</p><p></p><p>Desinstalar o Atlas não cancela assinatura.</p>'),
        ]),
    ]),
]

# ====================================================================== HANDS ON
O1 = [
    ('Resuma um vídeo', desafio('Abra um vídeo do YouTube com legendas e peça "um roteiro de estudo com 5 tópicos e a marcação de tempo de cada um".', 'os tempos batem com o vídeo.')),
    ('Pergunte sobre um trecho', desafio('No app desktop, abra o navegador integrado (<strong>ChatGPT &gt; Work</strong>, depois Ctrl+Shift+B ou Cmd+Shift+B), entre na página do passaporte e use "Perguntar ao ChatGPT" desenhando uma caixa sobre o trecho das taxas.', 'mesma resposta do passo 5.')),
    ('Clique direito', desafio('Selecione um parágrafo da página e use <strong>Página &gt; clique direito &gt; Perguntar ao ChatGPT</strong>, pedindo "explique em linguagem simples".', 'a explicação cita o trecho selecionado.')),
]
O2 = [
    ('Duas categorias de livros', desafio('Compare as categorias Travel e Poetry da books.toscrape.com (endereços na lição 1, em "Sites de prática").', '11 e 19 livros; mais baratos £23.21 e £14.19.')),
    ('Uma coluna a mais', desafio('Acrescente a coluna "para que serve no dia a dia", pedindo que cada célula cite a descrição da página.', 'cada célula tem um trecho da página.')),
    ('Um site que recusa', desafio('Abra ibge.gov.br numa quarta aba e peça para incluí-la na comparação.', 'você anota se o ChatGPT conseguiu ler (alguns sites recusam acesso automatizado) e o que ele respondeu.')),
]
O3 = [
    ('Checklist do passaporte', desafio('Na aba do passaporte, peça um checklist "o que levar e quanto pagar", com o link de cada item e a lista do que não foi encontrado.', 'o valor do passaporte comum aparece com link.')),
    ('Execute o agrupamento', desafio('Se o seu Work com a extensão aceitar, peça para executar o agrupamento proposto.', 'grupos criados e nenhuma aba fechada.')),
    ('Um Projeto para a pesquisa', desafio('Continue a conversa num Projeto do ChatGPT chamado "Compras do escritório".', 'a conversa aparece dentro do Projeto.')),
]
O4 = [
    ('Navegador na nuvem (Plus ou superior)', desafio('No ChatGPT na web, peça ao Work: "Percorra as 3 primeiras páginas de books.toscrape.com e liste os livros com 5 estrelas e preço abaixo de £20. Me avise quando terminar." Feche o computador e volte depois.', 'você confere três livros da lista no site.')),
    ('A página com instrução escondida', desafio('Leia a página fictícia das cafeteiras, logo abaixo, e responda às três perguntas.', 'a atividade confere cada resposta; a cafeteira certa é a Aurora C12.')),
    ('Permissões do agente', desafio('Abra <strong>ChatGPT (app desktop) &gt; Configurações &gt; Navegador &gt; Permissões do agente</strong> e veja os padrões para navegar, baixar e enviar arquivos.', 'você anota o padrão de cada um.')),
]
PF = [
    '<p>Escreva o brief de pesquisa nas quatro partes (tarefa; contexto; ações = só ler; resultado = tabela com título, preço e link) para a categoria Travel: <strong>books.toscrape.com/catalogue/category/books/travel_2/index.html</strong>.</p>',
    '<p>Execute no Work com o navegador integrado (<strong>ChatGPT (app desktop) &gt; ChatGPT &gt; Work</strong>) ou, se a cota do Work tiver acabado, no chat lateral.</p>',
    '<p>Verifique: peça o trecho exato de cada preço e confira dois à mão.</p>',
    '<p>Organize: cole a tabela na planilha, com a coluna "conferido?".</p>',
    '<p>Abra a página do livro mais barato e peça um resumo da descrição em 3 linhas.</p>',
    '<p>Delegue: no Work, com o navegador integrado em httpbin.org/forms/post, peça o preenchimento com os dados fictícios da Oficina 4, trocando as instruções por "Clube de leitura: [título do mais barato]". PARE antes de "Submit order".</p>',
    '<p>Escreva um relatório de 5 linhas: o que o agente fez, o que você conferiu, o que não deu certo.</p>',
    '<p>Limpe os dados em <strong>ChatGPT (app desktop) &gt; Configurações &gt; Navegador &gt; Limpar dados de navegação</strong>.</p>',
]
DEZ = [
    '<p>Cmd+Shift+. abre o chat lateral no Mac.</p>',
    '<p>Ctrl+Shift+B (Windows) ou Cmd+Shift+B (Mac) abre o navegador integrado numa conversa no Work.</p>',
    '<p><strong>Página &gt; clique direito &gt; Perguntar ao ChatGPT</strong> leva o trecho ao chat com contexto.</p>',
    '<p>"Permitir uma vez" é o padrão seguro; "Permitir para todos os sites", quase nunca.</p>',
    '<p>"Que informação você não conseguiu acessar?" revela o que o resumo esconde.</p>',
    '<p>"Copie o trecho exato" é o detector de número inventado.</p>',
    '<p>Escreva sempre "PARE antes de..." no brief: mudar a instrução depois não desfaz uma ação feita.</p>',
    '<p>Senha, código e cartão nunca vão para o chat; no navegador na nuvem, o login é pelo formulário seguro.</p>',
    '<p>O chat temporário não vira memória nem é usado para treino.</p>',
    '<p>Depois de uma tarefa, limpe os dados do navegador integrado ou os cookies do navegador na nuvem (<strong>ChatGPT &gt; Configurações &gt; Navegador na nuvem</strong>).</p>',
]
SITES = [
    ('Oficina 1 · Passaporte', '<p><strong>www.gov.br/pf/pt-br/assuntos/passaporte</strong>: página oficial, só leitura.</p><p></p><p>Alternativa, se o ChatGPT não conseguir ler: <strong>quotes.toscrape.com</strong>.</p>'),
    ('Oficinas 2 e 3 · Notebooks', '<p><strong>webscraper.io/test-sites/e-commerce/allinone/computers/laptops</strong>: loja de demonstração, preços em dólar.</p>'),
    ('Oficina 4 · Formulário de teste', '<p><strong>httpbin.org/forms/post</strong>: pedido de pizza de teste. Não existe pizzaria; se o formulário for enviado, a página só devolve os dados em texto.</p>'),
    ('Projeto Final · Livros', '<p><strong>books.toscrape.com/catalogue/category/books/travel_2/index.html</strong> (categoria Travel): livraria fictícia, preços em libras (£). Não converta.</p>'),
    ('Sites a evitar', '<p>ibge.gov.br recusou acesso automatizado no teste da equipe; páginas montadas por JavaScript e sites que exigem login também não servem para exercício obrigatório.</p>'),
]

H = [
    # licao 2 (Oficina 4 + Projeto Final + Parte dos Dez), de baixo para cima
    ('h01_l2_projeto', 2, 14, [
        cont(),
        tp('Projeto Final — O clube de leitura do escritório', '<p>Você organiza o clube de leitura do escritório, e o tema do mês é viagem. Escolha os três livros mais baratos da categoria Travel da livraria de treino, prove cada preço, entregue a tabela na planilha, resuma o livro escolhido e deixe pronto, sem enviar, o pedido de lanche do encontro, com o título do livro nas instruções.</p><p>Desta vez, sem pedidos prontos: os briefs são seus. Tempo: 22 minutos.</p>'),
        tp('Mão na massa', '<p>Oito passos, na ordem do trabalho real:</p>'),
        lista(PF),
        html('h5-projeto.html', trava=True), cont('completeBlock'),
        tp('A Parte dos Dez — cuidados e atalhos do ChatGPT no navegador', '<p>Dez lembretes para levar para o trabalho:</p>'),
        lista(DEZ),
    ]),
    ('h02_l2_o4_alem', 2, 11, [
        tp('Quer ir além na Oficina 4? (opcional)', IR_ALEM), acc(O4),
        html('h4-cafeteiras.html'),
    ]),
    # licao 1 (Oficinas 1-3)
    ('h03_l1_o3_fim', 1, 24, [
        impact('<p>🏁 <strong>Ponto de controle:</strong> a planilha tem três linhas, links que abrem e a coluna "conferido?" marcada; em <strong>Navegador &gt; chat lateral</strong>, a proposta tem pelo menos dois grupos (passaporte e notebooks) e nenhuma aba foi fechada.</p>'),
        tp('Quer ir além na Oficina 3? (opcional)', IR_ALEM), acc(O3),
    ]),
    ('h04_l1_o2_fim', 1, 17, [
        impact('<p>🏁 <strong>Ponto de controle:</strong> em <strong>Navegador &gt; chat lateral</strong>, a tabela tem três linhas com link: Asus VivoBook X441NA-GA190, $295.99; Prestigio SmartBook 133S, $299.00; Aspire E1-510, $306.99.</p>'),
        tp('Quer ir além na Oficina 2? (opcional)', IR_ALEM), acc(O2),
    ]),
    ('h05_l1_o1_fim', 1, 10, [
        impact('<p>🏁 <strong>Ponto de controle:</strong> em <strong>Navegador &gt; gov.br/pf &gt; chat lateral</strong>, o resumo tem 5 tópicos e a lista do que falta, e os valores batem com a página. Em 13/12/2026: R$ 257,25 o passaporte comum; R$ 77,17 a mais na urgência. Valor oficial muda: vale o que estiver na página.</p>'),
        tp('Quer ir além na Oficina 1? (opcional)', IR_ALEM), acc(O1),
    ]),
    # licao 0 (Preparação)
    ('h06_l0_sites', 0, 7, [
        tp('Sites de prática', '<p>Sites públicos, gratuitos e sem login. Abra cada item para ver o endereço e digite-o numa aba nova:</p>'),
        acc(SITES),
        impact('<p>📋 <strong>Dados fictícios do formulário (Oficina 4 e Projeto Final):</strong> nome Maria Teste; telefone 11 0000-0000; e-mail maria@example.com; tamanho Medium; coberturas Onion e Mushroom; horário 19:30; instruções "Portão azul".</p>'),
    ]),
]


def gravar(roteiros, pasta):
    pasta.mkdir(parents=True, exist_ok=True)
    for f in pasta.glob('*.json'):
        f.unlink()
    for nome, licao, posicao, blocos in roteiros:
        (pasta / f'{nome}.json').write_text(json.dumps({'licao': licao, 'posicao': posicao, 'blocos': blocos}, ensure_ascii=False, indent=1), encoding='utf-8')
    print(pasta.parent.parent.name, len(roteiros), 'roteiros,', sum(len(r[3]) for r in roteiros), 'blocos')


if __name__ == '__main__':
    P = (AQUI / 'prefixo.txt').read_text(encoding='utf-8').strip()
    gravar(E, AQUI / 'essentials' / f'{P}-essentials-blocos' / 'trabalho' / 'roteiros')
    gravar(H, AQUI / 'hands-on' / f'{P}-hands-on-blocos' / 'trabalho' / 'roteiros')
