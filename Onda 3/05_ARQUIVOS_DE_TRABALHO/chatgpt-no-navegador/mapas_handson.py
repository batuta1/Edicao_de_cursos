"""Mapas de texto (fase A) do ChatGPT no Navegador (registro chatgpt-atlas) - Hands On.
Fonte: Pesquisa Conteudo Onda 3/Ementa Completa/chatgpt-atlas-essentials/roteiros/roteiro-articulate-hands-on.md
O Articulate juntou Preparação (L1), Oficinas 1-3 (L2) e Oficina 4 (L3); Projeto Final e Parte dos Dez
entram como blocos novos (fase B). Gera hands-on/revisao_textos/LNN.json. Uso: python -I mapas_handson.py
"""
import json, pathlib

AQUI = pathlib.Path(__file__).resolve().parent


def p(*partes):
    return ''.join(f'<p>{x}</p>' for x in partes)


def d(*partes):
    return '<p></p>'.join(f'<p>{x}</p>' for x in partes)


def lista(bloco, itens):
    return {f'items.{bloco}.items.{i}.paragraph': f'<p>{t}</p>' for i, t in enumerate(itens)}


M = {}

# ---------------------------------------------------------------- L01 Preparação
M[1] = {
    'items.0.items.0.heading': 'Antes de arregaçar as mangas',
    'items.0.items.0.paragraph': p(
        'Em uma hora e meia, você vai resumir uma página de serviço público, comparar produtos em várias abas, levar tudo para uma planilha e mandar o agente do ChatGPT preencher um formulário, parando antes de enviar.',
        'Esta primeira parte deixa o ambiente pronto: sem ela, as oficinas travam no primeiro passo.'),
    'items.1.items.0.paragraph': '<p>Ao final da preparação, você terá:</p>',
    **lista(2, [
        'A extensão "ChatGPT" da OpenAI instalada e o ícone fixado na barra de ferramentas.',
        'O novo app do ChatGPT para desktop aberto, mostrando Chat e Work.',
        'Planilha, bloco de anotações e os sites de prática à mão.',
        'O seu plano anotado, com o que ele libera em cada oficina.']),
    'items.3.items.0.paragraph': '<p>Aqui você aprende fazendo, só com sites públicos e sem login: uma página do gov.br e sites feitos para treinar automação, que não vendem, não reservam e não entregam nada. Tudo funciona no plano gratuito do ChatGPT. Duração: 86 minutos.</p>',
    'items.4.items.0.heading': 'O que você precisa ter aberto agora',
    'items.4.items.0.paragraph': '<ul><li>Google Chrome, Microsoft Edge, Brave ou Vivaldi, com a sua conta do ChatGPT aberta.</li><li>O novo app do ChatGPT para desktop (macOS ou Windows), aquele que tem Chat e Work. O app antigo se chama "ChatGPT Classic" e não serve para a Oficina 4.</li><li>Uma planilha em branco (Google Planilhas, Excel ou LibreOffice) e um bloco de anotações.</li><li>Os sites de prática e os dados fictícios, reunidos logo depois dos materiais, mais abaixo.</li></ul>',
    'items.5.items.0.heading': 'Materiais de prática',
    'items.5.items.0.paragraph': '<p>Dois materiais acompanham as oficinas. Abra cada item para saber onde eles aparecem:</p>',
    'items.6.items.0.title': 'Sites de prática e dados fictícios',
    'items.6.items.0.description': d(
        'Os endereços usados em cada oficina e os dados fictícios do formulário da Oficina 4, logo abaixo. Deixe-os à mão.',
        'Os gabaritos aparecem no fim de cada oficina, para você conferir depois de fazer.'),
    'items.6.items.1.description': d(
        'Uma página fictícia de um blog de cafeteiras com uma instrução escondida para a IA. Aparece como atividade de leitura num desafio da Oficina 4.',
        'É só para ler: não publique a página nem a use para "testar" um agente.'),
    'items.7.items.0.paragraph': '<p>🔑 <strong>Regra de ouro:</strong> o ChatGPT lê e prepara; quem envia, compra e entra em conta é você. Na dúvida, "Permitir uma vez".</p>',
    'items.8.items.0.title': 'Preparação (13 min)',
    'items.8.items.0.description': '<p>Quatro passos para deixar a extensão e o app prontos. Avance passo a passo:</p>',
    'items.8.items.1.title': 'Pronto para começar',
    'items.8.items.1.description': '<p>Extensão instalada, ícone fixado, app com Chat e Work, e plano anotado: as oficinas podem começar.</p>',
    'items.8.items.2.description': '<p>Instale a extensão "ChatGPT" da OpenAI em <strong>Chrome Web Store &gt; ChatGPT</strong>. Cuidado com a "ChatGPT search": ela só troca o buscador e não serve aqui. Quem tem o app desktop pode instalar por <strong>ChatGPT &gt; Configurações &gt; Uso do computador &gt; Mais navegadores &gt; Instalar</strong>.</p>',
    'items.8.items.3.description': '<p>Fixe o ícone do ChatGPT na barra de ferramentas do navegador. Ele abre o chat lateral nas Oficinas 1 a 3.</p>',
    'items.8.items.4.description': '<p>Abra o app desktop e confira que existem as opções Chat e Work. Se aparecer só o chat, é o "ChatGPT Classic".</p>',
    'items.8.items.5.description': '<p>Anote o seu plano. No Free e no Go, o Work é limitado e só existe no app desktop.</p>',
    'items.9.items.0.heading': 'O mapa da mão na massa',
    'items.9.items.0.paragraph': '<p>As três primeiras oficinas ensinam a ler com IA; a quarta, a agir com IA sem perder o controle; o Projeto Final junta as quatro numa entrega com prova de cada número.</p><ul><li><strong>Oficina 1 (13 min):</strong> entender a página do passaporte em dois minutos, com o valor certo. Chat lateral; plano Free.</li><li><strong>Oficina 2 (13 min):</strong> pôr lado a lado os três notebooks mais baratos de uma loja. Chat lateral, mencionando abas; Free.</li><li><strong>Oficina 3 (12 min):</strong> levar a comparação para a planilha e arrumar as abas. Chat lateral e planilha; Free.</li><li><strong>Oficina 4 (13 min):</strong> fazer o agente preencher um pedido sem enviar nada. Work com o navegador integrado; Free, com o Work limitado.</li><li><strong>Projeto Final (22 min):</strong> escolher os livros do clube de leitura e deixar o pedido pronto. Chat lateral e Work; Free, com o Work limitado.</li><li><strong>Desafios com navegador na nuvem:</strong> opcionais, no Work na web; plano Plus.</li></ul>',
    'items.10.items.0.paragraph': '<p>🏁 <strong>Ponto de controle:</strong> em <strong>Navegador &gt; barra de ferramentas</strong>, o ícone do ChatGPT fixado; no <strong>ChatGPT (app desktop)</strong>, as opções Chat e Work.</p>',
    'items.11.items.0.heading': 'Se travar na preparação',
    'items.11.items.0.paragraph': '<p>Os tropeços mais comuns antes da primeira oficina e o que fazer em cada um:</p>',
    'items.12.items.0.title': 'Instalei e nada mudou no navegador',
    'items.12.items.0.description': '<p>Confira se a extensão instalada é a "ChatGPT" oferecida pela OpenAI. A "ChatGPT search" só troca o buscador padrão e não abre chat lateral.</p>',
    'items.12.items.1.title': 'O ícone não aparece na barra',
    'items.12.items.1.description': '<p>Abra o menu de extensões do navegador (o ícone de peça de quebra-cabeça, no Chrome) e fixe o ChatGPT. Se usa o Opera, troque de navegador: ele não tem chat lateral.</p>',
    'items.12.items.2.title': 'A extensão não conecta ao app',
    'items.12.items.2.description': '<p>Atualize o navegador e o app, reinicie os dois e confira se aparece "Gerenciar" ao lado do navegador em <strong>ChatGPT &gt; Configurações &gt; Uso do computador</strong>. Use o mesmo perfil do navegador; se nada resolver, reinstale a extensão.</p>',
    'items.12.items.4.title': 'Não sei se o meu plano tem Work',
    'items.12.items.4.description': '<p>O Work existe em todos os planos: no Free e no Go, limitado e só no app desktop; do Plus em diante, também na web e no celular. Anote o seu plano na preparação.</p>',
    'items.12.items.5.description': '<p>Veja o uso restante na barra lateral do ChatGPT. Faça as Oficinas 1 a 3, que não usam o Work, e deixe a Oficina 4 para depois.</p>',
    'items.14.items.0.paragraph': '<p>Ambiente pronto. A próxima lição reúne as três oficinas de leitura: resumir a página do passaporte, comparar notebooks em várias abas e levar a comparação para a planilha.</p>',
}

# ---------------------------------------------------------------- L02 Oficinas 1-3
M[2] = {
    'items.0.items.0.heading': 'Ler com IA: resumir, comparar e organizar',
    'items.0.items.0.paragraph': '<p>Três oficinas, três problemas de escritório: entender uma página oficial longa, comparar produtos espalhados em abas e levar o resultado para a planilha da chefia. Em todas, o ChatGPT só lê. E em todas você prova cada número pelo trecho de origem antes de usá-lo.</p>',
    'items.1.items.0.paragraph': '<p>Ao final desta lição, você terá três entregas:</p>',
    **lista(2, [
        'Um resumo da página do passaporte com os dois valores provados pelo trecho de origem.',
        'Uma tabela com os três notebooks mais baratos de uma loja de treino, com link.',
        'A tabela na planilha, com a coluna "conferido?", e uma proposta de organização das abas.',
        'Dois hábitos de verificação: pedir o trecho exato e o que a fonte não explica.']),
    'items.4.items.0.heading': 'Oficina 1 — Resuma uma página de serviço público',
    'items.4.items.0.paragraph': '<p>Sua colega vai tirar passaporte e perguntou quanto custa e o que precisa. A página oficial é longa. Você quer um resumo confiável, com o valor certo, em dois minutos, e quer provar de onde saiu cada número.</p><p><strong>O que você vai usar:</strong> o chat lateral da extensão, a página <a href="https://www.gov.br/pf/pt-br/assuntos/passaporte" target="_blank">gov.br/pf/pt-br/assuntos/passaporte</a> e o seu bloco de anotações.</p>',
    'items.5.items.0.title': 'Mão na massa: o passaporte em dois minutos',
    'items.5.items.0.description': '<p>Sete passos, do resumo à prova de cada valor. Avance passo a passo:</p>',
    'items.5.items.1.title': 'Deu certo?',
    'items.5.items.1.description': '<p>O resumo tem 5 tópicos e a lista do que a página não explica, e os dois valores batem com a página. O gabarito está no fim da oficina.</p>',
    'items.5.items.3.description': '<p>Abra o chat lateral em <strong>Navegador &gt; ícone do ChatGPT na barra de ferramentas</strong> (ou <strong>Navegador &gt; Extensões &gt; ChatGPT</strong>; no Mac, Cmd+Shift+.).</p>',
    'items.5.items.8.title': 'Confira e anote',
    'items.5.items.8.description': '<p>Confira os dois valores na própria página e anote.</p>',
    'items.6.items.0.paragraph': '<p>💡 <strong>Dica:</strong> pedir "o que a página NÃO explica" obriga o resumo a mostrar o limite da fonte. É o jeito mais rápido de saber o que ainda falta perguntar.</p>',
    'items.7.items.0.title': 'O resumo do passaporte veio em 5 tópicos e terminou com a lista do que a página não explica. Para que serve essa lista?',
    'items.7.items.0.answers.0.feedback': 'Não. A lista não garante cobertura; ela mostra justamente o que ficou de fora.',
    'items.7.items.0.answers.1.feedback': 'Correto. A lista marca o limite da fonte e diz o que ainda falta perguntar, ou procurar em outra página.',
    'items.7.items.0.answers.2.feedback': 'Não. A lista não copia nada; quem prova os números é o pedido do trecho exato.',
    'items.7.items.0.answers.3.feedback': 'Não. Os valores vêm da pergunta do passo 5 e da prova do passo 6.',
    'items.8.items.0.heading': 'Oficina 1: se travar',
    'items.8.items.0.paragraph': '<p>Os tropeços mais comuns desta oficina e o que fazer em cada um:</p>',
    'items.9.items.1.description': '<p>Faça a oficina em <a href="https://quotes.toscrape.com/" target="_blank">quotes.toscrape.com</a>, pedindo a contagem de citações por autor (gabarito: 10 citações; Albert Einstein, 3 vezes).</p>',
    'items.9.items.2.description': '<p>Vale a página. Anote o erro: é exatamente isso que o pedido do trecho exato existe para pegar.</p>',
    'items.11.items.0.heading': 'Oficina 2 — Compare produtos em várias abas',
    'items.11.items.0.paragraph': '<p>O escritório vai comprar um notebook barato para o estagiário. A loja tem dezenas de modelos, e você quer os três mais baratos lado a lado, com link, sem copiar preço à mão. A loja é de demonstração: ninguém vai comprar nada.</p><p><strong>O que você vai usar:</strong> o chat lateral, com menção de abas ("@" ou menu "+"), e a <a href="https://webscraper.io/test-sites/e-commerce/allinone/computers/laptops" target="_blank">loja de treino do Web Scraper</a>.</p>',
    'items.12.items.0.title': 'Mão na massa: três notebooks lado a lado',
    'items.12.items.0.description': '<p>Sete passos: achar os três mais baratos, abrir cada um numa aba e comparar com link. Avance passo a passo:</p>',
    'items.12.items.1.title': 'Deu certo?',
    'items.12.items.1.description': '<p>A tabela tem três linhas, cada dado com link, e os três preços batem com as páginas. O gabarito está no fim da oficina.</p>',
    'items.12.items.8.title': 'Confira os preços',
    'items.12.items.8.description': '<p>Confira os três preços nas páginas dos produtos.</p>',
    'items.13.items.0.paragraph': '<p>📌 <strong>Não esqueça:</strong> muitas abas de uma vez deixam a resposta mais lenta e gastam mais da sua cota. Mencione só as que importam.</p>',
    'items.14.items.0.title': 'O que pode acontecer se você mencionar abas demais na mesma comparação? Marque todas as opções corretas.',
    'items.14.items.0.feedbackCorrect': 'Correto. Abas demais deixam a resposta mais lenta, gastam mais da cota e aumentam o risco de a comparação sair incompleta. Mencione só as abas que importam.',
    'items.14.items.0.feedbackIncorrect': 'Ainda não. Abas demais deixam a resposta mais lenta, gastam mais da cota e aumentam o risco de a comparação sair incompleta. Nada disso deixa a resposta mais rápida.',
    'items.15.items.0.heading': 'Oficina 2: se travar',
    'items.15.items.0.paragraph': '<p>Os tropeços mais comuns desta oficina e o que fazer em cada um:</p>',
    'items.16.items.1.description': '<p>Peça o trecho exato da página de onde saiu o preço. Número que vier sem trecho é descartado.</p>',
    'items.16.items.2.description': '<p>Confira se a extensão tem permissão para o site e reabra o chat lateral.</p>',
    'items.18.items.0.heading': 'Oficina 3 — Organize o que você encontrou',
    'items.18.items.0.paragraph': '<p>A tabela ficou ótima no chat, mas a chefia quer na planilha. E você está com abas demais abertas, sem coragem de fechar nenhuma.</p><p><strong>O que você vai usar:</strong> o mesmo chat lateral da Oficina 2, a sua planilha em branco e as abas abertas nas Oficinas 1 e 2.</p>',
    'items.19.items.0.title': 'Mão na massa: da conversa para a planilha',
    'items.19.items.0.description': '<p>Quatro passos: tabela para colar, coluna de conferência e uma proposta de organização das abas. Avance passo a passo:</p>',
    'items.19.items.1.title': 'Deu certo?',
    'items.19.items.1.description': '<p>A planilha tem três linhas, links que abrem e a coluna "conferido?" marcada; a proposta tem pelo menos dois grupos, e nenhuma aba foi fechada.</p>',
    'items.19.items.4.description': '<p>Acrescente a coluna "conferido?" e marque os três preços que você conferiu.</p>',
    'items.20.items.0.paragraph': '<p>⚠️ <strong>Cuidado:</strong> no chat, o pedido do passo 4 gera só uma proposta. Executar o agrupamento é ação sobre o seu navegador, feita pelo Work com a extensão. Primeiro a proposta; depois, se quiser, a ação.</p>',
    'items.21.items.0.title': 'No chat lateral, você pediu: "Agrupe minhas abas abertas por tema. Não feche nenhuma aba sem me perguntar. Só me mostre a proposta." O que acontece?',
    'items.21.items.0.answers.3.title': 'Ele fecha as abas que considerar repetidas',
    'items.21.items.0.feedbackCorrect': 'Correto. No chat, o pedido gera só a proposta. Executar o agrupamento é ação sobre o navegador, feita pelo Work com a extensão, e só se você autorizar.',
    'items.21.items.0.feedbackIncorrect': 'Não. No chat, o pedido gera só uma proposta de grupos; nenhuma aba é fechada ou movida. A execução é outra decisão, sua.',
    'items.22.items.0.heading': 'Oficina 3: se travar',
    'items.22.items.0.paragraph': '<p>Os tropeços mais comuns desta oficina e o que fazer em cada um:</p>',
    'items.25.items.0.paragraph': '<p>Você resumiu, comparou e organizou, com a prova de cada número. A próxima lição passa do ler ao agir: o agente preenche um formulário e para antes de enviar, e o Projeto Final junta tudo.</p>',
}

# ---------------------------------------------------------------- L03 Oficina 4 (+ Projeto Final)
M[3] = {
    'items.0.items.0.heading': 'Agir com IA sem perder o controle',
    'items.0.items.0.paragraph': '<p>Até aqui o ChatGPT só leu. Nesta lição ele age: abre um formulário, digita, marca opções. A regra muda de "confira o que ele leu" para "decida antes onde ele para". A Oficina 4 treina isso num formulário de teste, e o Projeto Final junta as quatro oficinas numa entrega só.</p>',
    'items.1.items.0.paragraph': '<p>Ao final desta lição, você terá:</p>',
    **lista(2, [
        'Feito o agente preencher um formulário de teste e parar antes de enviar.',
        'Escrito um brief em quatro partes, com ponto de parada.',
        'Acompanhado o agente, assumindo e devolvendo o controle quando preciso.',
        'Concluído o Projeto Final, com a prova de cada número.']),
    'items.4.items.0.heading': 'Oficina 4 — Delegue com freio',
    'items.4.items.0.paragraph': '<p>Toda sexta você preenche o mesmo pedido de lanche para a reunião. Quer que o agente faça isso por você, mas sem enviar nada antes de você olhar. O formulário é de teste: não existe pizzaria do outro lado.</p><p><strong>O que você vai usar:</strong> o novo app do ChatGPT para desktop, numa conversa no Work; o navegador integrado do app; o formulário de teste <a href="https://httpbin.org/forms/post" target="_blank">httpbin.org/forms/post</a> e os dados fictícios da preparação.</p>',
    'items.5.items.0.title': 'Mão na massa: o pedido de sexta, sem enviar',
    'items.5.items.0.description': '<p>Oito passos, do Work aberto à limpeza do rastro. Avance passo a passo:</p>',
    'items.5.items.1.title': 'Deu certo?',
    'items.5.items.1.description': '<p>Os sete dados estão preenchidos, a página ainda mostra o formulário e o rastro do navegador integrado foi limpo.</p>',
    'items.6.items.0.paragraph': '<p>🤓 <strong>Curiosidade técnica (pode pular):</strong> o navegador integrado tem perfil próprio, com logins, senhas e histórico separados do seu Chrome. Por isso o passo 8 limpa só o rastro dele.</p>',
    'items.7.items.0.title': 'No brief da Oficina 4, para que serve a frase "PARE antes de clicar em Submit order"?',
    'items.7.items.0.answers.0.title': 'Garantir que nada seja enviado antes da sua conferência',
    'items.7.items.0.answers.3.title': 'Permitir que o agente use os seus dados reais',
    'items.7.items.0.feedbackCorrect': 'Correto. O ponto de parada deixa a ação com consequência para você. E mudar a instrução depois do envio não o desfaz.',
    'items.7.items.0.feedbackIncorrect': 'Não. O ponto de parada existe para que nada seja enviado antes da sua conferência: mudar a instrução depois do envio não o desfaz.',
    'items.8.items.0.heading': 'Oficina 4: se travar',
    'items.8.items.0.paragraph': '<p>Os tropeços mais comuns desta oficina e o que fazer em cada um:</p>',
    'items.10.items.0.paragraph': '<p>🏁 <strong>Ponto de controle:</strong> em <strong>ChatGPT (app desktop) &gt; Work &gt; navegador integrado &gt; httpbin.org/forms/post</strong>, os sete dados preenchidos e a página ainda mostrando o formulário. Se ela mostrar os dados em texto, o pedido foi enviado, e mudar a instrução agora não desfaz isso.</p>',
    'items.11.items.0.heading': 'Depois de cada tarefa',
    'items.11.items.0.paragraph': '<p>Três hábitos que fecham qualquer delegação. Abra cada item:</p>',
    'items.12.items.0.title': 'Limpe o rastro',
    'items.12.items.0.description': d(
        'No navegador integrado: <strong>ChatGPT (app desktop) &gt; Configurações &gt; Navegador &gt; Limpar dados de navegação</strong>.',
        'No navegador na nuvem, os cookies ficam em <strong>ChatGPT &gt; Configurações &gt; Navegador na nuvem</strong>.'),
    'items.12.items.1.title': 'Só dados fictícios ou públicos',
    'items.12.items.1.description': '<p>Senha, código e cartão nunca vão para o chat. No navegador na nuvem, o login é feito pelo formulário seguro, em que a credencial não fica visível ao modelo.</p>',
    'items.12.items.2.title': 'Ponto de parada antes de delegar',
    'items.12.items.2.description': '<p>Releia o brief e confira o "PARE antes de..." antes de enviar. É ele, e não uma correção posterior, que evita a ação indesejada.</p>',
    'items.13.items.0.title': 'O agente terminou o formulário e você já conferiu campo por campo. Qual é o passo seguinte da Oficina 4?',
    'items.13.items.0.feedbackCorrect': 'Correto. O navegador integrado tem perfil próprio; limpar os dados dele apaga o rastro da tarefa.',
    'items.13.items.0.feedbackIncorrect': 'Não. O último passo é limpar o rastro em Configurações > Navegador > Limpar dados de navegação, no app desktop.',
    'items.15.items.0.paragraph': '<p>Você resumiu, comparou, organizou e delegou, e provou cada número. Agora repita o ciclo com uma pesquisa real do seu trabalho, sempre começando por páginas públicas e sem login, com "Permitir uma vez" e um "PARE antes de" no brief.</p><p>Boa próxima missão: comparar geladeiras pela tabela de eficiência energética do Inmetro e pela reputação das marcas no consumidor.gov.br, sem comprar nada. Teste antes: são sites públicos que ainda não passaram pelo teste com o ChatGPT. Na trilha, o próximo curso é Perplexity Comet.</p>',
}

if __name__ == '__main__':
    pasta = AQUI / 'hands-on' / 'revisao_textos'
    pasta.mkdir(parents=True, exist_ok=True)
    total = 0
    for n, mapa in M.items():
        (pasta / f'L{n:02d}.json').write_text(json.dumps(mapa, ensure_ascii=False, indent=1), encoding='utf-8')
        total += len(mapa)
    print('mapas hands-on:', total, 'campos')
