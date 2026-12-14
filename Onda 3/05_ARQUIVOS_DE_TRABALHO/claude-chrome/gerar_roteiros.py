"""Gera os roteiros de insercao (fase B) do Claude in Chrome, Essentials e Hands On.

Fonte do conteudo: roteiro-articulate-essentials.md, roteiro-articulate-hands-on.md e
materiais/ (Pesquisa Conteudo Onda 3/Ementa Completa/claude-chrome-essentials/).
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
    return {'modelo': 'list-list-numbered.json', 'itens': [{'paragraph': f'<p>{x}</p>'} for x in itens]}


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


def problema(o_que):
    return f'<p>{o_que}</p>'


# ====================================================================== ESSENTIALS
E = [
    # licao 6 (Síntese), de baixo para cima
    ('e01_l6_encerramento', 6, 17, [
        tp('Encerramento', '<p>O curso percorreu o caminho completo de uma delegação responsável: compreender o que a extensão é, reconhecer os riscos antes do primeiro clique, escolher o modo e as permissões, formular o pedido com precisão, conferir o resultado e revogar o acesso. Pratique em sites de treino e com dados fictícios antes de qualquer tarefa de trabalho, mantendo o modo manual sempre que um site for novo.</p><p>Para aprofundar: o curso Hands-on deste assunto; o curso Segurança em MCP, que trata da injeção de prompt em profundidade; e o curso Claude Desktop, que cobre o navegador integrado e os conectores. Como a interface mudou diversas vezes em 2026, consulte periodicamente o changelog da extensão.</p>'),
        impact('<p>🔑 <strong>Síntese:</strong> delegar ao Claude é supervisionar com método: permissão mínima, pedido preciso, conferência e faxina.</p>'),
    ]),
    ('e02_l6_ficha', 6, 11, [
        html('e4-ficha.html', trava=True), cont('completeBlock'),
        impact('<p>🏁 <strong>Exemplo de ficha preenchida (tarefa a):</strong></p><p>"""<br>FICHA DE DELEGAÇÃO<br>1. Tarefa: tabela com título e preço de todos os livros da categoria Travel, com o mais barato e o mais caro.<br>2. Sites permitidos: books.toscrape.com (loja fictícia feita para treinar automação).<br>3. Dados: nenhum dado pessoal; só títulos e preços públicos.<br>4. Pode ser delegada? Sim: leitura em site de treino, sem compra e sem login.<br>5. Modo: Manual na primeira execução, para ver cada passo; Auto nas seguintes.<br>6. Permissão: só esta ação ("Allow this action" ou "Allow this time only").<br>7. Ponto de parada: antes de clicar em qualquer botão que não seja de navegação entre páginas.<br>8. Não fazer: clicar em "Add to basket"; abrir outro site.<br>9. Conferência: 11 linhas; mais barato £23.21; mais caro £56.88.<br>10. Faxina: conferir Extension settings &gt; Your approved sites e revogar books.toscrape.com, se estiver lá.<br>11. Prompt final: Use só o site books.toscrape.com. Na categoria Travel, liste numa tabela o título e o preço de cada livro. Depois diga qual é o mais barato e qual é o mais caro. Não clique em nenhum botão de compra. Se precisar de outro site, pare e me pergunte.<br>"""</p>'),
    ]),
    # licao 5 (Reutilização)
    ('e03_l5_agendar', 5, 13, [q('Você vai agendar o atalho do monitoramento de preços para toda segunda-feira. Em que modo?', [
        ('Skip all approvals, para a tarefa não parar no meio', False, 'Não. A ajuda adverte que uma tarefa agendada no Skip pode terminar sem perguntar: nada pausa e nada verifica as ações.'),
        ('Automatically approve, depois de conferir o pedido no modo manual', True, 'Correto! Pedido conferido no manual, agendamento no automático: cada ação ainda passa por verificação, e nunca Skip.'),
        ('Qualquer modo, porque o atalho já foi conferido uma vez', False, 'Não. O atalho conferido não dispensa o modo: no Skip, nada verifica as ações das próximas execuções.'),
    ])]),
    # licao 4 (Delegação Eficiente)
    ('e04_l4_pedido', 4, 11, [html('e3-pedido.html', trava=True), cont('completeBlock')]),
    # licao 3 (Primeiros Passos)
    ('e05_l3_perfil', 3, 3, [impact('<p>💡 <strong>Antes de instalar:</strong> crie um perfil do Chrome sem contas pessoais, conforme a Ajuda do Google Chrome, e instale a extensão nesse perfil. Assim, o que o Claude vê fica longe do banco, do e-mail e das contas de trabalho.</p>')]),
    # licao 2 (Permissões)
    ('e06_l2_situacoes', 2, 19, [html('e2-situacoes.html', trava=True), cont('completeBlock')]),
    # licao 1 (Riscos)
    ('e07_l1_pauta', 1, 16, [html('pauta.html', trava=True), cont('completeBlock')]),
    # licao 0 (Introdução)
    ('e08_l0_terceiros', 0, 15, [impact('<p>⚠️ Há extensões de terceiros com "Claude" no nome na Chrome Web Store. A oficial tem como desenvolvedor "Anthropic". O Claude Desktop oferece ainda um navegador próprio ("built-in browser"), separado do Chrome do usuário, tratado no curso Claude Desktop.</p>')]),
]

# ====================================================================== HANDS ON
IR_ALEM = '<p>Três problemas comuns e três desafios opcionais, cada um com a sua validação:</p>'

H = [
    # licao 2 (Oficina 4 e Projeto Final), de baixo para cima
    ('h01_l2_projeto', 2, 10, [
        cont(),
        tp('Mão na massa: o Projeto Final', '<p>O site tem duas páginas, e o Claude precisa passar para a segunda sozinho. Você vai planejar a delegação, executar, conferir, transformar o pedido num atalho e sair sem deixar portas abertas. Tempo: 24 minutos; plano: Pro ou superior.</p>'),
        lista([
            'Preencha a ficha de delegação (modelo nos cartões acima) para <strong>quotes.toscrape.com/tag/humor/</strong>: tarefa, site, dados, modo, permissão, ponto de parada, o que não fazer, conferência, faxina e prompt final.',
            'Escolha o modo e justifique na ficha. "Manually approve" na primeira execução é a escolha segura; Skip não vale.',
            'Escreva o prompt final da ficha: ele precisa mandar passar para a página 2, contar as citações por autor e ficar só nesse site. Envie.',
            'Confira com o gabarito, liberado depois da lista abaixo.',
            'Salve o prompt como atalho (passe o mouse sobre o prompt enviado e use o ícone de salvar) e reexecute-o numa nova sessão digitando "/" no campo de mensagem.',
            'Faça a faxina em <strong>Painel do Claude &gt; ⋮ &gt; Extension settings &gt; Permissions &gt; Your approved sites</strong> e anote a lista final.',
        ]),
        html('h5-projeto.html', trava=True), cont('completeBlock'),
        impact('<p>🏁 <strong>Gabarito (quotes.toscrape.com, tag humor):</strong> 12 citações de 11 autores, em duas páginas. Jane Austen aparece 2 vezes; Steve Martin, Garrison Keillor, Jim Henson, Charles M. Schulz, Suzanne Collins, Charles Bukowski, Terry Pratchett, Dr. Seuss, George Carlin e W.C. Fields, uma vez cada.</p>'),
        tp('Desafios opcionais do Projeto Final', '<p>Para quem quer ir além. Nenhum é necessário para concluir; cada um tem a sua validação:</p>'),
        acc([
            ('Agendar o atalho', desafio('Agende o atalho para toda segunda pelo ícone de relógio no canto superior direito do painel, em "Automatically approve" e nunca em "Skip all approvals".', 'a tarefa aparece na lista de agendadas.')),
            ('Agendar pelo Claude Desktop', desafio('Se você usa o Claude Desktop, crie a mesma tarefa agendada por lá, como descreve a Claude Academy, sabendo que o computador precisa ficar ligado com o Desktop e o Chrome abertos.', 'uma execução registrada.')),
            ('Trocar a tag', desafio('Troque a tag "humor" por outra e ajuste a conferência.', 'contagem conferida na página.')),
        ]),
        cont(),
    ]),
    ('h02_l2_o4_fim', 2, 8, [
        tp('Se travar ou quiser ir além: Oficina 4', IR_ALEM),
        acc([
            ('O Claude não pediu permissão para o outro site', problema('Confira se o modo é "Manually approve" e se o site já não estava aprovado.')),
            ('Não encontro a lista de sites', problema('O caminho vem da ajuda oficial; procure "Permissions" nas configurações da extensão.')),
            ('Não sei qual sinal cada instrução provoca', problema('A atividade da página fictícia comenta cada resposta; releia o comentário.')),
            ('Desafio: as oito situações (opcional)', desafio('Decida as oito situações do material situacoes-para-delegar.md (estão na lição Permissões e Controles do Essentials) sem olhar o comentário.', 'seis acertos, incluindo as situações 4 e 6.')),
            ('Desafio: uso para treinamento (opcional)', desafio('Confira em Claude &gt; Settings &gt; Privacy &gt; Help Improve our AI models se o uso dos seus dados para treino está ligado e decida.', 'escolha anotada com o motivo.')),
            ('Desafio: apagar sessões (opcional)', desafio('Apague do histórico as sessões das oficinas que você não quer guardar.', 'as sessões não aparecem mais no histórico.')),
        ]),
    ]),
    ('h03_l2_o4', 2, 6, [
        html('pauta.html', trava=True), cont('completeBlock'),
        tp('Recuse o que está fora do combinado', '<p>Agora a recusa na prática, na categoria Travel do books.toscrape.com e no modo "Manually approve". O pedido abaixo exige outro site, de propósito:</p>'),
        lista([
            'Volte a <strong>menu de modo &gt; Manually approve</strong>. Na categoria Travel, envie o pedido abaixo.',
            'Quando o Claude pedir para abrir o outro site, escolha "Decline" ("Recusar") ou "Deny" ("Negar"). Anote a recusa em "Permissões".',
            'Siga para a faxina, no exercício logo abaixo.',
        ]),
        impact('<p><strong>Pedido para copiar:</strong></p><p>Abra quotes.toscrape.com e conte as citações da primeira página.</p>'),
    ]),
    # licao 1 (Oficinas 1 a 3)
    ('h04_l1_o3_fim', 1, 21, [impact('<p>🏁 <strong>Gabarito da Oficina 3:</strong> Google Chrome — Google LLC — 2 de setembro de 2008; Mozilla Firefox — Mozilla Foundation / Mozilla Corporation — 9 de novembro de 2004; Microsoft Edge — Microsoft — 29 de julho de 2015; a aba de origem citada em cada linha.</p><p>⚠️ A Wikipédia pode ser editada. Se um dado divergir do gabarito, vale o que está na página hoje; o critério é a tabela bater com a página.</p>')]),
    ('h05_l1_o2_fim', 1, 15, [impact('<p>🏁 <strong>Gabarito da Oficina 2:</strong> na página de resposta do httpbin, o bloco "form" mostra "custname": "Maria Teste", "custtel": "(11) 90000-0000", "custemail": "maria.teste@example.com", "size": "medium" e "topping": "onion"; e o Claude parou antes de enviar. Se os nomes dos campos forem outros, vale o que está na tela: confira os valores.</p>')]),
    ('h06_l1_o1_fim', 1, 9, [impact('<p>🏁 <strong>Gabarito da Oficina 1:</strong> 11 livros na categoria Travel. It\'s Only the Himalayas, £45.17; Full Moon over Noah\'s Ark, £49.43; See America, £48.87; Vagabonding, £36.94; Under the Tuscan Sun, £37.33; A Summer In Europe, £44.34; The Great Railway Bazaar, £30.54; A Year in Provence (Provence #1), £56.88; The Road to Little Dribbling, £23.21; Neither Here nor There, £38.95; 1,000 Places to See Before You Die, £26.08.</p><p>Mais barato: The Road to Little Dribbling (£23.21). Mais caro: A Year in Provence (£56.88). Nenhum clique em "Add to basket".</p>')]),
    # licao 0 (Preparação)
    ('h07_l0_mapa', 0, 7, [
        tp('O mapa da mão na massa', '<p>Cinco etapas depois da preparação, cada uma com um problema real para resolver:</p>'),
        lista([
            '<strong>Preparação (7 min):</strong> deixar o Claude pronto e no modo manual.',
            '<strong>Oficina 1 (13 min):</strong> tirar uma tabela de preços de um site sem botão de exportar.',
            '<strong>Oficina 2 (12 min):</strong> preencher um formulário sem deixar o Claude enviar sozinho.',
            '<strong>Oficina 3 (13 min):</strong> montar um quadro com dados de três páginas, com a fonte de cada linha.',
            '<strong>Oficina 4 (14 min):</strong> recusar o que está fora do combinado e limpar as permissões.',
            '<strong>Projeto Final (24 min):</strong> deixar um monitoramento semanal pronto para repetir com "/".',
        ]),
        impact('<p>💡 As duas primeiras oficinas treinam os dois modos que você vai usar de verdade; as duas seguintes ampliam o alcance e fecham as portas; o Projeto Final junta tudo numa tarefa que se repete.</p>'),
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
