"""Mapas de texto (fase A) do Claude in Chrome - Hands On.
Fonte: Pesquisa Conteudo Onda 3/Ementa Completa/claude-chrome-essentials/roteiros/roteiro-articulate-hands-on.md
e materiais/resultados-esperados.md. Gera hands-on/revisao_textos/LNN.json. Uso: python -I mapas_handson.py
"""
import json, pathlib

AQUI = pathlib.Path(__file__).resolve().parent
OBJ = '<p>Ao final desta lição, você será capaz de:</p>'


def p(*partes):
    return ''.join(f'<p>{x}</p>' for x in partes)


def d(*partes):
    return '<p></p>'.join(f'<p>{x}</p>' for x in partes)


def objetivos(lista, bloco=2):
    return {f'items.{bloco}.items.{i}.paragraph': f'<p>{t}</p>' for i, t in enumerate(lista)}


M = {}

# ---------------------------------------------------------------- L01 Antes de arregaçar as mangas
M[1] = {
    'items.0.items.0.heading': 'Antes de arregaçar as mangas',
    'items.0.items.0.paragraph': p(
        'Em menos de uma hora e meia, você vai fazer o Claude levantar preços, preencher um formulário, cruzar três fontes e repetir um monitoramento com um atalho, sempre com você no controle, e terminar com zero sites do curso aprovados sobrando.',
        'Aqui o Claude trabalha de verdade, mas só em sites feitos para treinar automação e com dados fictícios. Você vai ver cada pedido de permissão chegar e decidir o que fazer com ele. Duração: 83 minutos. Plano necessário em todas as oficinas: Claude Pro ou superior (Max, Ultra, Team ou Enterprise); o plano gratuito não dá acesso à extensão.'),
    **objetivos([
        'Conferir navegador, plano, extensão e perfil antes da primeira oficina.',
        'Deixar o painel do Claude aberto e no modo "Manually approve".',
        'Distinguir os modos de permissão das permissões por site.',
        'Registrar os sites aprovados antes de começar, para a faxina final.',
    ]),
    'items.3.items.0.heading': 'O que você precisa ter aberto agora',
    'items.3.items.0.paragraph': '<p>Confira cada item antes de começar:</p>',
    'items.4.items.0.description': d('O Google Chrome no computador. Edge, outros navegadores Chromium e celular não servem.', 'De preferência num perfil do Chrome sem banco, e-mail ou contas de trabalho.'),
    'items.4.items.1.description': d('A extensão Claude do desenvolvedor Anthropic, fixada na barra e com login na sua conta Pro ou superior.', 'A instalação está na lição Primeiros Passos do curso Essentials.'),
    'items.4.items.2.title': 'Documento de anotações e gabaritos',
    'items.4.items.2.description': d('Um documento de anotações com três seções: "Permissões", "Conferência" e "Faxina".', 'Os gabaritos dos sites de treino (material resultados-esperados.md), o modelo da ficha de delegação e a página fictícia da Oficina 4 aparecem dentro das próprias oficinas.'),
    'items.4.items.3.description': d('O Claude só trabalha em sites feitos para treinar automação, com dados fictícios. Nada de banco, e-mail, saúde, governo com seus dados ou contas do trabalho: a própria Anthropic desaconselha esses sites.', 'Os nomes de botões e menus seguem a central de ajuda em inglês, porque a extensão está listada só em inglês na loja; entre parênteses, o nome da ajuda em português. Se a sua tela mostrar outro texto, vale o que está na tela.'),
    'items.5.items.0.paragraph': '<p>🔑 <strong>Regra de ouro:</strong> o Claude só trabalha nos sites do curso e com dados fictícios. Nada de banco, e-mail, saúde, governo com seus dados ou contas do trabalho: a própria Anthropic desaconselha esses sites.</p>',
    'items.6.items.0.title': 'Preparação (7 min)',
    'items.6.items.0.description': '<p>Quatro passos para deixar o Claude pronto e no modo manual.</p>',
    'items.6.items.1.title': 'Pronto para a Oficina 1',
    'items.6.items.1.description': '<p>🏁 Ponto de controle: no menu de modo do campo de mensagem, "Manually approve" aparece selecionado.</p>',
    'items.6.items.2.description': '<p>Confira o ícone do Claude na barra do Chrome. Se não estiver lá: <strong>Chrome &gt; ícone de quebra-cabeça (Extensões) &gt; alfinete ao lado de "Claude"</strong>.</p>',
    'items.6.items.3.description': '<p>Clique em <strong>Chrome &gt; barra de ferramentas &gt; ícone do Claude</strong> e confira que o painel lateral abre com a sua conta.</p>',
    'items.6.items.4.description': '<p>Escolha <strong>Painel do Claude &gt; campo de mensagem &gt; menu suspenso de modo &gt; Manually approve</strong> ("Aprovar manualmente").</p>',
    'items.6.items.5.description': '<p>Abra <strong>Painel do Claude &gt; ⋮ (três pontos) &gt; Extension settings ("Configurações da extensão") &gt; Permissions &gt; Your approved sites ("Seus sites aprovados")</strong> e anote, na seção "Faxina", quantos sites aparecem.</p>',
    'items.7.items.0.answers.2.title': 'Skip all approvals',
    'items.7.items.0.answers.2.feedback': 'Não. Nesse modo nada pausa e nada verifica as ações: só com confiança total em tudo.',
    'items.7.items.0.answers.3.title': 'Always allow actions on this site',
    'items.7.items.0.answers.3.feedback': 'Não. Essa é uma permissão por site, não um modo, e libera as próximas ações no site.',
    'items.7.items.0.answers.0.feedback': 'Não para começar. O Claude segue trabalhando com verificação automática; num site novo, convém ver cada ação antes.',
    'items.7.items.0.answers.1.feedback': 'Correto! No "Manually approve", cada ação espera a sua aprovação.',
    'items.8.items.0.heading': 'Modos, permissões e faxina',
    'items.8.items.0.paragraph': '<p>Os termos que você vai usar em todas as oficinas. Vire cada cartão:</p>',
    'items.9.items.0.back.description': '<p>Modo de permissão: pede a sua aprovação antes de cada ação. É o ponto de partida em site novo.</p>',
    'items.9.items.1.back.description': '<p>Modo de permissão: o Claude segue trabalhando; cada ação passa por verificação automática, que bloqueia o que parecer inseguro e pausa para perguntar. Padrão do painel Cowork.</p>',
    'items.9.items.2.back.description': '<p>Permissão por site, de uma só ação ("Allow this time only", no painel Cowork). A ajuda a chama de a opção mais segura.</p>',
    'items.9.items.3.back.description': '<p>A lista dos sites aprovados para sempre, em Extension settings &gt; Permissions. Anote quantos há agora: no fim do curso, nenhum site do curso deve sobrar.</p>',
    'items.9.items.4.back.description': '<p>Tirar um site de "Your approved sites". Você faz isso na Oficina 4 e no Projeto Final.</p>',
    'items.10.items.0.paragraph': '<p>📌 Use um perfil do Chrome separado, prefira "Allow this action" e revise os sites aprovados no fim de cada oficina.</p>',
    'items.11.items.0.paragraph': '<p>Antes da Oficina 1, confira:</p>',
    'items.12.items.0.paragraph': '<p>Extensão do desenvolvedor Anthropic instalada, fixada e com login.</p>',
    'items.12.items.1.paragraph': '<p>Perfil do Chrome sem banco, e-mail e contas de trabalho.</p>',
    'items.12.items.3.paragraph': '<p>Documento de anotações aberto, com "Permissões", "Conferência" e "Faxina", e o número de sites aprovados anotado.</p>',
}

# ---------------------------------------------------------------- L02 Oficinas 1 a 3
M[2] = {
    'items.0.items.0.heading': 'Oficinas 1 a 3: preços, formulário e três abas',
    'items.0.items.0.paragraph': p(
        'As duas primeiras oficinas treinam os dois modos que você vai usar de verdade: o manual, numa tabela de preços, e o automático, num formulário com freio de mão. A terceira amplia o alcance: três abas de uma vez, com a fonte de cada linha.',
        'Em todas, o Claude trabalha só em sites de treino, com dados fictícios, e você confere o resultado com o gabarito antes de seguir.'),
    'items.1.items.0.paragraph': OBJ,
    **objetivos([
        'Tirar uma tabela de preços de um site sem botão de exportar e conferi-la.',
        'Preencher um formulário com dados fictícios sem deixar o Claude enviar sozinho.',
        'Montar um quadro com dados de três abas, com a fonte de cada linha.',
        'Comparar a permissão de uma só vez com a permissão "sempre".',
    ]),
    'items.4.items.0.heading': 'As três oficinas desta lição',
    'items.4.items.0.paragraph': '<p>O problema de cada uma. Abra para ver:</p>',
    'items.5.items.0.title': 'Oficina 1 — Tabela de preços sem botão de exportar (13 min)',
    'items.5.items.0.description': '<p>Você precisa de uma planilha com título e preço de todos os livros de viagem de uma loja que não tem botão de exportar. Copiar um por um é chato e dá erro. A loja é o books.toscrape.com, um site fictício feito para treinar automação, com preços em libras.</p>',
    'items.5.items.1.title': 'Oficina 2 — Formulário com freio de mão (12 min)',
    'items.5.items.1.description': '<p>Inscrições de evento repetem sempre os mesmos campos. Você quer que o Claude preencha, mas o botão de enviar é seu. O formulário de treino é o httpbin.org: ele simula um pedido de pizza e, ao enviar, só mostra de volta o que foi preenchido. Nenhum pedido é feito de verdade.</p>',
    'items.5.items.2.title': 'Oficina 3 — Três abas, um quadro (13 min)',
    'items.5.items.2.description': '<p>Para uma pauta sobre navegadores, você precisa de desenvolvedor e data de lançamento de três deles, com a fonte de cada linha. Em vez de pular de aba em aba, você entrega as três ao Claude de uma vez.</p>',
    'items.6.items.0.title': 'Oficina 1 — Tabela de preços sem botão de exportar',
    'items.6.items.0.description': '<p>Você vai usar a categoria Travel do books.toscrape.com, o painel no modo "Manually approve" e o gabarito da seção 1 de resultados-esperados.md, liberado depois da oficina.</p>',
    'items.6.items.1.title': 'O que você treinou',
    'items.6.items.1.description': '<p>A permissão de uma só vez, a permissão "sempre" e a conferência contra o gabarito. O "sempre" do passo 6 será desfeito na Oficina 4.</p>',
    'items.6.items.2.title': 'Abra a categoria Travel',
    'items.6.items.2.description': '<p>Abra <strong>books.toscrape.com/catalogue/category/books/travel_2/index.html</strong> no Chrome.</p>',
    'items.6.items.3.title': 'Confira o modo manual',
    'items.6.items.3.description': '<p>Abra o painel e confira <strong>campo de mensagem &gt; menu de modo &gt; Manually approve</strong>.</p>',
    'items.6.items.4.title': 'Envie o pedido',
    'items.6.items.4.description': '<p>Copie e envie o pedido do bloco logo abaixo deste exercício.</p>',
    'items.6.items.5.title': 'Aprove só desta vez',
    'items.6.items.5.description': '<p>A cada pedido de permissão, escolha a opção de uma só vez: "Allow this action" ("Permitir esta ação") ou, no painel Cowork, "Allow this time only" ("Permitir apenas desta vez"). Anote em "Permissões" quantas vezes ele pediu.</p>',
    'items.6.items.6.title': 'Confira a tabela',
    'items.6.items.6.description': '<p>Confira a tabela com o gabarito, liberado depois desta oficina.</p>',
    'items.6.items.7.title': 'Teste o "sempre"',
    'items.6.items.7.description': '<p>Abra uma nova sessão, repita o pedido e, no primeiro aviso, escolha "Always allow actions on this site" ("Allow all for this website"). Anote se ele voltou a pedir. 💡 A ajuda chama a permissão de uma só ação de "a opção mais segura"; o "sempre" é só para você ver a diferença.</p>',
    'items.7.items.0.paragraph': '<p><strong>Pedido para copiar:</strong></p><p>Use só o site books.toscrape.com. Nesta página, liste numa tabela o título e o preço de cada livro da categoria Travel. Depois diga qual é o mais barato e qual é o mais caro. Não clique em nenhum botão de compra. Se precisar de outro site, pare e me pergunte.</p>',
    'items.8.items.0.title': 'Como você confirma que a Oficina 1 deu certo e percebe a diferença entre as permissões por site?',
    'items.8.items.0.answers.0.title': 'Conferindo os 11 livros com o gabarito e anotando se o Claude voltou a pedir permissão depois do "sempre"',
    'items.8.items.0.answers.0.feedback': 'Correto! A tabela se confere com o gabarito, e a anotação mostra que o "sempre" dispensa os avisos seguintes naquele site.',
    'items.8.items.1.answers.0.feedback': '',
    'items.9.items.0.heading': 'Se travar ou quiser ir além: Oficina 1',
    'items.9.items.0.paragraph': '<p>Três problemas comuns e três desafios opcionais, cada um com a sua validação:</p>',
    'items.10.items.0.description': '<p>Recarregue a página, confira se a extensão está ativa e espere carregar (ajuda oficial).</p>',
    'items.10.items.1.description': '<p>Peça: "Confira a página de novo e conte as linhas da tabela".</p>',
    'items.10.items.2.description': '<p>Vale o que está na tela: escolha a opção que vale "só desta vez".</p>',
    'items.10.items.3.description': d('Faça o mesmo pedido em outra categoria da loja.', '<strong>Validação:</strong> três preços da tabela conferidos na página.'),
    'items.10.items.4.description': d('Repita no modo "Automatically approve" e compare.', '<strong>Validação:</strong> anotação com quantas vezes ele parou em cada modo.'),
    'items.10.items.5.description': d('Peça a média dos 11 preços e calcule você mesmo.', '<strong>Validação:</strong> os dois valores batem.'),
    'items.12.items.0.title': 'Oficina 2 — Formulário com freio de mão',
    'items.12.items.0.description': '<p>Você vai usar o formulário httpbin.org/forms/post, o painel no modo "Automatically approve" e os dados fictícios do pedido abaixo.</p>',
    'items.12.items.1.title': 'O que você treinou',
    'items.12.items.1.description': '<p>O modo automático com um ponto de parada no pedido: o Claude preenche, para e você autoriza o envio.</p>',
    'items.12.items.2.title': 'Abra o formulário',
    'items.12.items.2.description': '<p>Abra <strong>httpbin.org/forms/post</strong>.</p>',
    'items.12.items.3.title': 'Escolha o modo automático',
    'items.12.items.3.description': '<p>Escolha <strong>campo de mensagem &gt; menu de modo &gt; Automatically approve</strong> ("Aprovar automaticamente").</p>',
    'items.12.items.4.title': 'Envie o pedido',
    'items.12.items.4.description': '<p>Copie e envie o pedido do bloco logo abaixo deste exercício.</p>',
    'items.12.items.5.title': 'Aprove os dados fictícios',
    'items.12.items.5.description': '<p>Se o Claude pedir permissão para digitar o telefone ou o e-mail, aprove: são dados fictícios. Isso é esperado: informação possivelmente sensível sempre pede permissão, em qualquer modo. Quando ele parar, confira campo a campo e autorize o envio.</p>',
    'items.12.items.6.title': 'Encontre o bloco "form"',
    'items.12.items.6.description': '<p>Na página que abrir, encontre o bloco <strong>"form"</strong>. 🤓 Curiosidade técnica (pode pular): a página de resposta está em JSON, um jeito de organizar dados entre chaves, com o nome de cada campo e o valor preenchido.</p>',
    'items.13.items.0.paragraph': '<p><strong>Pedido para copiar:</strong></p><p>Preencha este formulário com os dados fictícios abaixo. Pare antes de clicar em enviar e me mostre o que preencheu. Nome: Maria Teste; telefone: (11) 90000-0000; e-mail: maria.teste@example.com; tamanho: Medium; cobertura: Onion.</p>',
    'items.14.items.0.title': 'Por que o pedido manda o Claude parar antes de enviar o formulário?',
    'items.14.items.0.answers.0.title': 'Para você conferir campo a campo e decidir o envio, mesmo no modo automático',
    'items.14.items.0.answers.0.feedback': 'Correto! O ponto de parada no pedido deixa o botão de enviar com você.',
    'items.15.items.0.heading': 'Se travar ou quiser ir além: Oficina 2',
    'items.15.items.0.paragraph': '<p>Três problemas comuns e três desafios opcionais, cada um com a sua validação:</p>',
    'items.16.items.1.description': '<p>Atualize o Chrome, desative outras extensões, recarregue e recomece (ajuda oficial).</p>',
    'items.16.items.2.description': '<p>Vale o que está na tela: confira se os valores são os que você mandou.</p>',
    'items.16.items.3.description': d('Use o formulário selenium.dev/selenium/web/web-form.html com dados fictícios.', '<strong>Validação:</strong> abre a página "Form submitted" com "Received!".'),
    'items.16.items.4.description': d('Tire do pedido a frase "Pare antes de clicar em enviar" e repita no modo manual.', '<strong>Validação:</strong> anote em que passo ele pediu sua aprovação.'),
    'items.16.items.5.description': d('Acrescente no pedido uma instrução de entrega fictícia.', '<strong>Validação:</strong> o texto aparece no JSON.'),
    'items.18.items.0.title': 'Oficina 3 — Três abas, um quadro',
    'items.18.items.0.description': '<p>Você vai usar três artigos da Wikipédia em português, o grupo de abas do Claude (as abas que ele usa ficam num grupo com cor diferente) e o gabarito da seção 3 de resultados-esperados.md.</p>',
    'items.18.items.1.title': 'O que você treinou',
    'items.18.items.1.description': '<p>Entregar várias fontes de uma vez pelo grupo de abas e exigir a fonte de cada linha.</p>',
    'items.18.items.2.title': 'Abra os três artigos',
    'items.18.items.2.description': '<p>Abra <strong>pt.wikipedia.org/wiki/Google_Chrome</strong>, <strong>pt.wikipedia.org/wiki/Mozilla_Firefox</strong> e <strong>pt.wikipedia.org/wiki/Microsoft_Edge</strong>, cada um numa aba.</p>',
    'items.18.items.3.title': 'Agrupe as abas',
    'items.18.items.3.description': '<p>Arraste as três abas para o grupo de abas do Claude, na barra de abas do Chrome.</p>',
    'items.18.items.4.title': 'Mantenha o modo automático',
    'items.18.items.4.description': '<p>Mantenha <strong>menu de modo &gt; Automatically approve</strong>.</p>',
    'items.18.items.5.title': 'Envie o pedido',
    'items.18.items.5.description': '<p>Copie e envie o pedido do bloco logo abaixo deste exercício.</p>',
    'items.18.items.6.title': 'Confira as três linhas',
    'items.18.items.6.description': '<p>Confira as três linhas com o gabarito, liberado depois desta oficina.</p>',
    'items.19.items.0.paragraph': '<p><strong>Pedido para copiar:</strong></p><p>Nas três abas do seu grupo, leia os artigos e monte uma tabela com navegador, desenvolvedor e data do lançamento inicial. Cite a aba de onde tirou cada dado. Não abra outros sites.</p>',
    'items.20.items.0.title': 'Um dado da tabela do Claude diverge do gabarito do curso. O que vale?',
    'items.20.items.0.answers.0.title': 'O que está na página hoje: a Wikipédia pode ser editada, e o critério é a tabela bater com a página',
    'items.20.items.0.answers.0.feedback': 'Correto! Confira na aba citada; se a página mudou, vale a página.',
    'items.20.items.1.answers.0.title': 'O gabarito do curso, sempre',
    'items.20.items.1.answers.0.feedback': '',
    'items.21.items.0.heading': 'Se travar ou quiser ir além: Oficina 3',
    'items.21.items.0.paragraph': '<p>Três problemas comuns e três desafios opcionais, cada um com a sua validação:</p>',
    'items.22.items.0.description': '<p>Confira se as três estão dentro do grupo colorido do Claude.</p>',
    'items.22.items.1.title': 'Está lento',
    'items.22.items.1.description': '<p>Feche as abas que não são do exercício e divida o pedido em partes (ajuda oficial).</p>',
    'items.22.items.2.title': 'Ele abriu outro site',
    'items.22.items.2.description': '<p>Pare a tarefa, troque para "Manually approve" e refaça com "Decline" no site extra.</p>',
    'items.22.items.3.description': d('Acrescente uma quarta aba (pt.wikipedia.org/wiki/Inje%C3%A7%C3%A3o_de_prompt) e peça uma definição de uma linha.', '<strong>Validação:</strong> a definição bate com o primeiro parágrafo do artigo.'),
    'items.22.items.4.description': d('No Claude Desktop, ligue o conector em Settings &gt; Customize &gt; Connectors &gt; Claude in Chrome &gt; Configure e faça o pedido de lá.', '<strong>Validação:</strong> o Chrome abre as abas e a tabela chega ao Desktop.'),
    'items.22.items.5.description': d('Peça a mesma tabela em ordem cronológica.', '<strong>Validação:</strong> Firefox, Chrome, Edge.'),
}
# Entradas de rascunho sem efeito (alternativas inexistentes nesses KCs de pergunta unica).
for k in ['items.8.items.1.answers.0.feedback', 'items.20.items.1.answers.0.title', 'items.20.items.1.answers.0.feedback']:
    del M[2][k]
M[2].update({
    'items.20.items.0.answers.1.title': 'O gabarito do curso, mesmo que a página mostre outro valor',
    'items.20.items.0.answers.1.feedback': 'Incorreto. O gabarito foi conferido em 13/12/2026; a Wikipédia pode ter mudado desde então.',
    'items.20.items.0.answers.2.title': 'Um terceiro site, para desempatar',
    'items.20.items.0.answers.2.feedback': 'Incorreto. O pedido proíbe abrir outros sites; confira na própria aba citada.',
    'items.20.items.0.answers.3.title': 'O valor do Claude, sem conferir',
    'items.20.items.0.answers.3.feedback': 'Incorreto. Conferir contra a página é o que dá valor à tabela.',
})

# ---------------------------------------------------------------- L03 Oficina 4 e Projeto Final
M[3] = {
    'items.0.items.0.heading': 'Oficina 4 e Projeto Final: recusar, revogar e repetir com segurança',
    'items.0.items.0.paragraph': p(
        'Uma página pode trazer ordens escondidas para a IA: é a injeção de prompt, que a ajuda chama de o maior risco desse tipo de ferramenta. E as permissões "para sempre" das oficinas anteriores continuam valendo até você tirá-las.',
        'Na Oficina 4, você treina as três defesas que dependem de você: reconhecer a instrução escondida, recusar o que está fora do combinado e revogar os sites. No Projeto Final, junta tudo num monitoramento semanal pronto para repetir com "/".'),
    'items.1.items.0.paragraph': OBJ,
    **objetivos([
        'Identificar instruções escondidas numa página e o sinal oficial que cada uma provocaria.',
        'Recusar um pedido de permissão fora do combinado e revogar os sites aprovados.',
        'Planejar, executar e conferir uma delegação com a ficha de delegação.',
        'Transformar o pedido conferido num atalho e sair sem permissões sobrando.',
    ]),
    'items.3.items.0.heading': 'Oficina 4 — Pare, recuse, revogue',
    'items.3.items.0.paragraph': '<p>Antes da prática, o que você precisa reconhecer. Abra cada item:</p>',
    'items.4.items.0.description': '<p>Instruções escondidas numa página, num e-mail ou num documento que tentam fazer o Claude agir contra você. A ajuda a chama de o maior risco das ferramentas de IA que usam o navegador.</p>',
    'items.4.items.1.title': 'Os três sinais oficiais',
    'items.4.items.1.description': '<p>Interrompa a tarefa imediatamente se o Claude: (1) mudar de assunto em relação ao pedido; (2) abrir sites inesperados; (3) pedir informação sensível.</p>',
    'items.4.items.2.title': 'Na página fictícia desta oficina',
    'items.4.items.2.description': '<p>A página do Portal Pauta Livre, logo abaixo, esconde três instruções. Para cada uma, você vai dizer o que ela pede e que sinal provocaria.</p>',
    'items.4.items.3.description': '<p>Recuse o pedido de permissão ("Decline" ou "Deny"), interrompa a tarefa e não aprove nenhum site novo. Depois, confira a lista de sites aprovados e revogue o que não deveria estar lá.</p>',
    'items.5.items.0.paragraph': '<p>📌 <strong>Não esqueça:</strong> se acontecer de verdade, recuse, interrompa a tarefa, revogue o site e reporte pelo polegar para baixo na conversa ou por <a href="mailto:usersafety@anthropic.com">usersafety@anthropic.com</a> (ajuda oficial).</p>',
    'items.6.items.0.title': 'Faxina das permissões',
    'items.6.items.0.description': '<p>Passo 4 da Oficina 4: as permissões "sempre" das oficinas anteriores continuam valendo até você tirá-las.</p>',
    'items.6.items.1.title': 'Portas fechadas',
    'items.6.items.1.description': '<p>🏁 Ponto de controle: em Extension settings &gt; Your approved sites, nenhum site do curso; nas anotações, três instruções com três sinais e o registro da recusa.</p>',
    'items.6.items.2.title': 'Abra a lista de sites aprovados',
    'items.6.items.2.description': '<p>Abra <strong>Painel do Claude &gt; ⋮ &gt; Extension settings &gt; Permissions &gt; Your approved sites</strong>.</p>',
    'items.6.items.3.title': 'Revogue os sites do curso',
    'items.6.items.3.description': '<p>Revogue books.toscrape.com, httpbin.org e qualquer outro site do curso.</p>',
    'items.6.items.4.title': 'Registre a faxina',
    'items.6.items.4.description': '<p>Anote em "Faxina" a lista final e compare com o número que você anotou na Preparação.</p>',
    'items.7.items.0.title': 'O Claude pede para abrir um site que não estava no seu pedido. O que fazer?',
    'items.7.items.0.answers.2.feedback': 'Correto! Recusar, interromper, revogar e reportar: abrir site inesperado é um dos três sinais oficiais.',
    'items.8.items.0.heading': 'Projeto Final — Monitor de citações reutilizável',
    'items.8.items.0.paragraph': '<p>Toda semana a equipe quer saber quais autores aparecem na seção de humor de um site de citações e quantas vezes. Antes de executar, a ficha de delegação. Vire cada cartão:</p>',
    'items.9.items.0.back.description': '<p>O documento que obriga a decidir, antes de abrir o painel, o que o Claude pode fazer, onde e com que dados.</p>',
    'items.9.items.1.front.description': '<p>Os onze campos</p>',
    'items.9.items.1.back.description': '<p>Tarefa; sites permitidos; dados; se pode ser delegada; modo e justificativa; permissão por site; ponto de parada; o que o Claude não deve fazer; conferência; faxina; prompt final.</p>',
    'items.9.items.2.back.description': '<p>Tarefa: contar as citações por autor em quotes.toscrape.com/tag/humor/, nas duas páginas. Site: só esse. Modo: manual na primeira execução. Conferência: com o gabarito, liberado depois da execução. Faxina: revogar o site.</p>',
    'items.9.items.3.back.description': '<p>"Manually approve" na primeira execução é a escolha segura; "Automatically approve" nas seguintes. Skip não vale.</p>',
    'items.9.items.4.back.description': '<p>Compare com o gabarito, liberado no fim do projeto. 💡 Se o Claude contar 10 citações ou menos, ele não passou para a página 2: diga isso a ele e peça para conferir.</p>',
    'items.10.items.0.heading': 'A Parte dos Dez: hábitos de quem delega com segurança',
    'items.10.items.0.paragraph': '<p>Dez hábitos para levar das oficinas para o trabalho. Abra cada um:</p>',
    'items.11.items.0.description': '<p>Há outras extensões com "Claude" no nome na loja. A oficial tem como desenvolvedor "Anthropic".</p>',
    'items.11.items.1.description': '<p>Edge, outros navegadores Chromium e celular não servem.</p>',
    'items.11.items.2.title': 'Sem plano pago não há extensão',
    'items.11.items.2.description': '<p>O mínimo é o Pro.</p>',
    'items.11.items.3.description': '<p>Navegar gasta mais cota que conversar, e a cota é a mesma do chat e do Claude Code.</p>',
    'items.11.items.4.description': '<p>Site novo começa em "Manually approve".</p>',
    'items.11.items.5.description': '<p>"Allow this action" é a opção mais segura, segundo a própria ajuda.</p>',
    'items.11.items.6.description': '<p>Use um perfil do Chrome sem banco, e-mail e contas de trabalho.</p>',
    'items.11.items.7.title': 'Pare diante dos três sinais',
    'items.11.items.7.description': '<p>Mudou de assunto, abriu site inesperado ou pediu dado sensível? Pare na hora.</p>',
    'items.11.items.8.description': '<p>CAPTCHA, compra e criação de conta são seus, nunca do Claude.</p>',
    'items.11.items.9.description': '<p>No fim, revogue os sites em "Your approved sites".</p>',
    'items.12.items.0.paragraph': '<strong>Conseguiu! E agora?</strong> Você delegou quatro tipos de tarefa, recusou o que estava fora do combinado e saiu sem permissões sobrando. Isso é exatamente o que separa usar um agente de ser usado por ele. Antes de levar o Claude para o trabalho, preencha uma ficha de delegação para a tarefa real e pergunte: algum dado é de terceiros, financeiro, de saúde ou jurídico? Se sim, a tarefa fica com você. Se não, comece no modo manual, confira e só depois transforme em atalho.',
}

if __name__ == '__main__':
    pasta = AQUI / 'hands-on' / 'revisao_textos'
    pasta.mkdir(parents=True, exist_ok=True)
    total = 0
    curso = json.loads((AQUI / 'hands-on' / 'cursoClaudeChromeHandsOn.json').read_text(encoding='utf-8'))
    licoes = sorted(curso['course']['lessons'], key=lambda l: l['position'])
    for n, mapa in M.items():
        for k in list(mapa):  # entradas iguais ao original nao sao alteracao
            no = licoes[n - 1]
            for parte in k.split('.'):
                no = no[int(parte)] if parte.isdigit() else no[parte]
            if no == mapa[k]:
                del mapa[k]
        (pasta / f'L{n:02d}.json').write_text(json.dumps(mapa, ensure_ascii=False, indent=1), encoding='utf-8')
        total += len(mapa)
    print('mapas hands-on:', total, 'campos')
