"""Mapas de texto (fase A) do DeepL - Essentials.
Fonte: Pesquisa Conteudo Onda 2/Ementa Completa/deepl-essentials/roteiros/roteiro-articulate-essentials.md
Gera essentials/revisao_textos/LNN.json. Uso: python -I mapas_essentials.py
"""
import json, pathlib

AQUI = pathlib.Path(__file__).resolve().parent
OBJ = '<p>Ao final desta lição, você será capaz de:</p>'


def p(*partes):
    return ''.join(f'<p>{x}</p>' for x in partes)


def d(a, b):
    return f'<p>{a}</p><p></p><p>{b}</p>'


def objetivos(lista, bloco=2):
    return {f'items.{bloco}.items.{i}.paragraph': f'<p>{t}</p>' for i, t in enumerate(lista)}


def modelo(intro, linhas):
    return f'<p><strong>Mão na massa:</strong> {intro}</p><p>"""<br>' + '<br>'.join(linhas) + '<br>"""</p>'


def kc(b, fbs):
    return {f'items.{b}.items.0.answers.{i}.feedback': f for i, f in enumerate(fbs)}


M = {}

# ---------------------------------------------------------------- L01 Módulo 0
M[1] = {
    'items.0.items.0.heading': 'Ponto de partida: o primeiro rascunho',
    'items.0.items.0.paragraph': p(
        'Tradução automática é a tradução produzida por software, sem a intervenção de um tradutor humano no momento em que o texto é gerado. O DeepL é um serviço desse tipo, mantido pela empresa alemã DeepL SE, com sede em Colônia, e lançado em 28 de agosto de 2017. Segundo a central de ajuda, o modelo atual é um modelo de linguagem de grande dimensão (LLM, na sigla em inglês) próprio, "especializado em traduções".',
        'Convém compará-lo a um assistente muito rápido que entrega o primeiro rascunho: o rascunho poupa tempo, mas ainda precisa de revisão antes de ser usado. Antes de traduzir, esta lição apresenta o que o DeepL oferece e o que cada plano permite.'),
    'items.1.items.0.paragraph': OBJ,
    'items.4.items.0.back.description': '<span>Tradução produzida por software, sem a intervenção de um tradutor humano no momento em que o texto é gerado.</span>',
    'items.4.items.1.back.description': '<span>O rascunho automático é o primeiro resultado da máquina: poupa tempo, mas ainda precisa de revisão. A tradução revisada é a que passou por essa revisão humana antes de ser usada.</span>',
    'items.4.items.2.back.description': '<span>Serviço de tradução automática da empresa alemã DeepL SE, lançado em 2017. O modelo atual é um LLM próprio, "especializado em traduções".</span>',
    'items.5.items.0.paragraph': '<p>Interessam a este curso quatro recursos e as plataformas em que o DeepL funciona. Outros produtos da empresa, como o DeepL Voice, o DeepL Agent e a interface de programação (API), não são tratados aqui.</p>',
    'items.6.items.0.description': d('O Tradutor traduz texto, arquivos e imagens.', 'O acesso inicial é feito pelo navegador, sem login, em <strong>DeepL &gt; Tradutor</strong>, endereço <a href="https://www.deepl.com/pt-BR/translator">deepl.com/pt-BR/translator</a>. No topo da página aparecem as abas "Traduzir texto", "Traduzir arquivos" e "Traduzir fala".'),
    'items.6.items.1.description': d('Os glossários fixam a tradução de termos: a instituição decide uma vez como cada termo é traduzido, e a escolha passa a valer em todos os textos.', 'São o tema da lição 4.'),
    'items.6.items.2.description': d('O grau de formalidade escolhe o tratamento formal ou informal da tradução.', 'É recurso dos planos pagos, tema da lição 3.'),
    'items.6.items.3.description': d('O DeepL Write revisa e reescreve textos na mesma língua.', 'Entra no fim do trabalho, na revisão, tema da lição 6.'),
    'items.6.items.4.description': d('O DeepL funciona no site, em aplicativos para Windows e Mac, em aplicativos para Android e iOS, em extensões para Chrome, Edge e Firefox e em suplementos para Word, Outlook e PowerPoint.', 'O aplicativo de desktop e o suplemento do Word são retomados na lição 5.'),
    'items.7.items.0.paragraph': '<p>📌 A página de preços acessada do Brasil mostra valores em dólar: o Individual custava US$ 10,49 por mês, ou US$ 8,74 por mês com cobrança anual, em 9 de dezembro de 2026. Há teste grátis de 30 dias no Individual e no Team, que exige meio de pagamento. Os planos antigos (Starter, Advanced e Ultimate) não são mais vendidos, mas ainda aparecem em artigos da ajuda.</p>',
    'items.8.items.0.paragraph': '<p>A gratuidade tem limites e um custo em privacidade, retomado na lição 2. Os itens abaixo resumem o que a página de preços e a central de ajuda informavam em 9 de dezembro de 2026, comparando o plano gratuito, o Individual (pago) e o Team ou superior:</p>',
    'items.9.items.0.description': d('Gratuito: 50.000 caracteres por mês. Individual: 300.000 caracteres. Team ou superior: 1 milhão por usuário, ou ilimitado.', 'O limite de texto define quanto você consegue traduzir colando trechos na caixa do tradutor.'),
    'items.9.items.1.description': d('Gratuito: 1 arquivo por mês, até 5 MB, com conta; o arquivo traduzido não é editável. Individual: 3 arquivos, até 30 MB. Team ou superior: 20 ou mais.', 'No gratuito, a única tradução de arquivo do mês precisa ser bem usada.'),
    'items.9.items.2.description': d('Gratuito: 1 glossário, com 5 entradas por par de idiomas. Individual: 1 glossário, com 5 entradas. Team ou superior: 5 glossários com 1.000 entradas, ou ilimitados.', 'Cinco entradas bastam para os exercícios deste curso.'),
    'items.9.items.3.description': d('Gratuito: não. Individual: sim. Team ou superior: sim.', 'Sem o menu de formalidade, o tratamento (por exemplo, "o senhor" ou "você") é ajustado na revisão.'),
    'items.9.items.4.description': d('Gratuito: sim, "por um período limitado". Individual: não. Team ou superior: não.', 'É a diferença que mais pesa na decisão sobre o que pode ser enviado, tema da lição 2.'),
    'items.10.items.0.description': '<p>Localize o tradutor e as opções de português (7 min). Ao final, registre o plano em uso e dois limites dele.</p>',
    'items.10.items.1.description': '<p><strong>Critério de êxito:</strong> as duas opções de português localizadas e o plano registrado com dois limites.</p>',
    'items.10.items.2.description': '<p>Abra <strong>DeepL &gt; Tradutor</strong> no endereço <a href="https://www.deepl.com/pt-BR/translator">deepl.com/pt-BR/translator</a>.</p>',
    'items.10.items.5.description': '<p>Registre, numa anotação, o plano em uso (gratuito, Individual, teste ou outro) e os dois limites mais relevantes dele para o trabalho com documentos, segundo os itens acima.</p>',
    # KC: era autoavaliação; vira questão sobre o critério de êxito (a correta continua a 0)
    'items.11.items.0.title': 'Qual registro mostra que o exercício de localização foi concluído?',
    'items.11.items.0.answers.0.title': 'As duas opções de português localizadas e o plano registrado com dois limites',
    'items.11.items.0.answers.0.feedback': 'Correto. "Português (Brasil)" e "Português" localizadas no seletor de destino, e o plano anotado com os dois limites mais relevantes para o trabalho com documentos.',
    'items.11.items.0.answers.1.title': 'As duas opções de português localizadas, sem anotar o plano',
    'items.11.items.0.answers.1.feedback': 'Não. Falta o plano: os limites dele decidem, mais adiante, se um arquivo pode ser traduzido e quantos termos cabem no glossário.',
    'items.11.items.0.answers.2.title': 'O plano anotado com dois limites, sem localizar as opções de português',
    'items.11.items.0.answers.2.feedback': 'Não. Falta localizar "Português (Brasil)" e "Português" no seletor de destino: a escolha entre as duas é a decisão mais importante para o público brasileiro.',
    'items.11.items.0.answers.3.title': 'Só a opção "Português" localizada, porque ela já serve para o Brasil',
    'items.11.items.0.answers.3.feedback': 'Não. "Português" sozinho produz vocabulário de Portugal; para o Brasil, o destino é "Português (Brasil)". As duas precisam ser localizadas.',
    'items.12.items.0.paragraph': '<p>⚠️ Se o site exibir uma verificação de segurança ("Verificando se a conexão é segura"), recomenda-se respondê-la pessoalmente: trata-se de um controle do próprio site, não de um erro.</p>',
    'items.13.items.0.paragraph': modelo('modelo editável para registrar o ambiente de trabalho:', [
        'FICHA DO AMBIENTE — DeepL',
        'Plano em uso: [gratuito / Individual / teste até __/__/____ / outro]',
        'Conta criada: [sim / não]',
        'Texto por mês: [ ] caracteres',
        'Arquivos por mês: [ ] | tamanho máximo: [ ] MB | arquivo editável: [sim / não]',
        'Glossários: [ ] | entradas por par: [ ]',
        'Formalidade disponível: [sim / não]',
        'Textos usados para treino: [sim / não]']),
}

# ---------------------------------------------------------------- L02 Módulo 1
M[2] = {
    'items.0.items.0.heading': 'Antes de colar: o que pode ir ao DeepL',
    'items.0.items.0.paragraph': p('A diferença entre o plano gratuito e os pagos não se limita a quantidades. Antes de qualquer uso vem uma decisão: este texto pode ser enviado? Esta lição dá os critérios para responder: o que a política do DeepL diz sobre os textos, o que o CNJ e a OAB exigem, o limite da fé pública e a anonimização.'),
    'items.1.items.0.paragraph': OBJ,
    'items.2.items.3.paragraph': '<p>Classificar textos em "pode ir", "pode ir depois de anonimizar" e "não pode ir".</p>',
    'items.3.items.0.paragraph': '<p>Treinar, nesse contexto, significa usar o texto como exemplo para aperfeiçoar o modelo, de modo análogo a um caderno de exercícios corrigidos que serve para ensinar a próxima turma. Veja o que cada plano faz com o que você envia:</p>',
    'items.4.items.0.description': d('A política de privacidade é explícita quanto à versão gratuita: "Processamos os conteúdos que você carrega e suas traduções ou versões melhoradas por um período limitado a fim de treinar nossas redes neurais e melhorar nossos algoritmos".', 'A mesma política orienta que textos com dados pessoais exigem assinatura paga.'),
    'items.4.items.1.description': d('Nos planos pagos, segundo a política, os textos "não serão armazenados permanentemente" e não são usados para melhorar os serviços.', 'A página de preços acrescenta que eles "nunca são usados para treinar os modelos de IA do DeepL".'),
    'items.4.items.2.description': d('Um artigo da ajuda sobre infraestrutura afirma que o texto "não é armazenado", sem distinguir planos.', 'Por prudência, adote a regra mais restritiva: na versão gratuita, o texto pode ser usado para treino.'),
    'items.5.items.0.paragraph': '<p>📌 Na versão gratuita, o texto pode ser usado para treino, e textos com dados pessoais exigem assinatura paga. A política de privacidade do DeepL não menciona a Lei Geral de Proteção de Dados (LGPD).</p>',
    'items.6.items.0.heading': 'As normas brasileiras e o limite da fé pública',
    'items.6.items.0.paragraph': '<p>Duas normas brasileiras pesam sobre a decisão de envio, e há um limite que nenhuma ferramenta supera: a fé pública.</p>',
    'items.7.items.0.description': d('Para o Poder Judiciário, a Resolução CNJ 615/2025, art. 19, §3º, IV, veda o uso de IA generativa externa com documentos sigilosos ou protegidos por segredo de justiça, "salvo quando devidamente anonimizados na origem" ou quando adotados mecanismos que garantam a proteção.', 'Um processo em segredo de justiça, portanto, não vai ao DeepL gratuito.'),
    'items.7.items.1.description': d('Para a advocacia, a Recomendação OAB 001/2024 organiza-se em quatro pilares: legislação aplicável, confidencialidade e privacidade, prática jurídica ética e comunicação sobre o uso de IA generativa.', 'A confidencialidade do cliente vem antes da conveniência da ferramenta.'),
    'items.7.items.2.title': 'Lei 14.195/2021 e CPC, art. 192',
    'items.7.items.2.description': d('Pela Lei 14.195/2021, art. 27, §1º, "Nenhuma tradução terá fé pública se não for realizada por tradutor e intérprete público". O Código de Processo Civil, art. 192, parágrafo único, exige que o documento estrangeiro juntado aos autos venha acompanhado de versão firmada por tradutor juramentado.', 'Depreende-se que o DeepL serve para compreender e para produzir rascunhos de trabalho, e não para produzir tradução oficial.'),
    'items.9.items.0.back.description': '<p>Tradução para compreender o texto ou para uso interno, como um rascunho revisado. Não tem valor oficial.</p>',
    'items.9.items.1.back.description': '<p>Tradução feita por tradutor e intérprete público (o tradutor juramentado). Só ela tem fé pública e serve para processo, cartório ou órgão público.</p>',
    'items.9.items.2.back.description': '<p>Substituir nomes, CPF, endereços, telefones e números de processo ou de prontuário por marcadores, como [NOME] e [CPF], antes de enviar o texto.</p>',
    'items.10.items.0.paragraph': '<p>Quando o texto contém dados pessoais, mas o conteúdo em si não é sigiloso, a solução é anonimizar antes de enviar. Convém lembrar que um número de prontuário ou de processo identifica a pessoa tanto quanto o nome. Três critérios para a versão gratuita:</p>',
    'items.11.items.0.paragraph': '<p><strong>Dados identificáveis:</strong> nome, CPF, endereço, telefone, número de processo ou de prontuário devem ser anonimizados antes do envio.</p>',
    'items.11.items.1.paragraph': '<p><strong>Dados sensíveis:</strong> textos com dado de saúde identificável, de menor de idade ou sob segredo de justiça não vão à versão gratuita.</p>',
    'items.11.items.2.paragraph': '<p><strong>Textos públicos:</strong> documentos já publicados podem ir, desde que a instituição autorize o uso do DeepL.</p>',
    'items.12.items.0.title': 'Decisão de envio (6 min)',
    'items.12.items.0.description': '<p>Seis trechos fictícios, cada um com uma decisão: "pode ir", "pode ir depois de anonimizar" ou "não pode ir" para a versão gratuita do DeepL.</p>',
    'items.12.items.1.description': '<p><strong>Critério de êxito:</strong> cinco ou seis acertos, com T2 e T3 obrigatoriamente em "não pode ir". O gabarito vem logo depois da atividade.</p>',
    'items.12.items.2.description': '<p>Leia os seis trechos:</p><ul><li>T1: trecho de norma estrangeira publicada no site oficial.</li><li>T2: anotação de prontuário com iniciais, idade, número do prontuário e diagnóstico.</li><li>T3: petição em processo que tramita em segredo de justiça, envolvendo menor de idade.</li><li>T4: e-mail de fornecedor com nome, endereço, CPF e telefone.</li><li>T5: folheto público de campanha de vacinação.</li><li>T6: minuta interna de política de trabalho remoto, sem nomes nem dados pessoais.</li></ul>',
    'items.12.items.3.description': '<p>Classifique cada um em "pode ir", "pode ir depois de anonimizar" ou "não pode ir" para a versão gratuita, usando os critérios desta lição.</p>',
    'items.13.items.0.paragraph': '<p>Arraste cada trecho para a categoria adequada para a versão gratuita: <strong>"Pode ir"</strong>, <strong>"Pode ir depois de anonimizar"</strong> ou <strong>"Não pode ir"</strong>.</p>',
    # sorting: gabarito do Rise tinha T2 em "anonimizar" e T4 em "não pode ir"; os textos foram trocados entre os cartões
    'items.14.items.1.title': 'T4: e-mail de fornecedor com nome, endereço, CPF e telefone',
    'items.14.items.2.title': 'T3: petição em segredo de justiça, envolvendo menor de idade',
    'items.14.items.3.title': 'T2: anotação de prontuário com iniciais, idade, nº do prontuário e diagnóstico',
    'items.15.items.0.paragraph': '<p><strong>Gabarito:</strong> T1 e T5 podem ir; T4 pode ir depois de anonimizar; T6 pode ir se a política interna permitir; T2 e T3 não podem ir (dado de saúde identificável; segredo de justiça e menor de idade).</p><p><strong>Critério de êxito:</strong> cinco ou seis acertos, com T2 e T3 obrigatoriamente em "não pode ir".</p>',
    'items.16.items.0.paragraph': modelo('modelo editável de verificação antes de colar um texto:', [
        'ANTES DE COLAR NO DeepL',
        '[ ] O texto é público ou já foi publicado?',
        '[ ] Contém nome, CPF, endereço, telefone, número de processo ou de prontuário? -&gt; anonimizar',
        '[ ] Contém dado de saúde, de menor de idade ou segredo de justiça? -&gt; não enviar à versão gratuita',
        '[ ] A instituição autoriza o uso do DeepL (e em qual plano)?',
        '[ ] O destino exige tradução oficial (cartório, processo, órgão público)? -&gt; tradutor público',
        'Decisão: [pode ir / anonimizar e enviar / não enviar]']),
}

# ---------------------------------------------------------------- L03 Módulo 2
M[3] = {
    'items.0.items.0.heading': 'O primeiro uso: um trecho na variante brasileira',
    'items.0.items.0.paragraph': p('Decidido o que pode ir, vem o primeiro uso. A tradução de texto é a porta de entrada do DeepL, e a escolha do destino é a decisão mais importante para o público brasileiro.', 'Nesta lição você traduz um trecho, distingue as duas opções de português e conhece os recursos que ajustam termos isolados: as alternativas, o Dicionário e o grau de formalidade.'),
    'items.1.items.0.paragraph': OBJ,
    'items.3.items.0.description': '<p>O procedimento é curto e fica em <strong>DeepL &gt; Tradutor &gt; Traduzir texto</strong>.</p>',
    'items.3.items.1.description': '<p>Colar o texto, conferir a origem, escolher o destino e ler a tradução à direita. A escolha do destino é o tema da próxima seção.</p>',
    'items.3.items.2.description': '<p>Em <strong>DeepL &gt; Tradutor &gt; Traduzir texto</strong>, cole o texto na caixa da esquerda, que exibe a orientação "Escreva ou cole o texto aqui.".</p>',
    'items.3.items.3.description': '<p>O idioma de origem pode ficar em "Detectar idioma", que o identifica automaticamente.</p>',
    'items.3.items.6.description': '<p>O botão "Inverter idiomas de origem e de destino" troca o sentido da tradução.</p>',
    'items.4.items.0.paragraph': '<p>Como idioma de origem, o DeepL não distingue variantes do português. Como destino, separa "Português (Brasil)" de "Português", que a ajuda descreve como todas as variedades da língua exceto a brasileira. Expanda cada item:</p>',
    'items.5.items.0.description': d('Selecionar "Português (Brasil)" alinha o vocabulário ao uso brasileiro: "arquivo", "equipe", "usuário".', 'É a escolha para documentos destinados ao público brasileiro.'),
    'items.5.items.1.description': d('Escolher apenas "Português" produz vocabulário de Portugal, como "ficheiro" em vez de "arquivo", "equipa" em vez de "equipe" e "utilizador" em vez de "usuário".', 'A própria central de ajuda do DeepL em português, que é traduzida automaticamente, exibe esse vocabulário, o que ilustra o risco.'),
    'items.5.items.2.description': d('A variante errada não deixa a tradução incorreta, mas faz o texto soar estrangeiro ao leitor brasileiro.', 'Confira o destino antes de copiar a tradução; na revisão (lição 6), o vocabulário de Portugal é um dos erros típicos a procurar.'),
    'items.6.items.0.paragraph': '<p>💡 <strong>Analogia:</strong> escolher o destino "Português" para um texto brasileiro equivale a contratar um revisor excelente, porém de Lisboa; o texto fica correto, mas soa estrangeiro ao leitor brasileiro.</p>',
    'items.7.items.0.paragraph': '<p>Três recursos ajustam a tradução depois que ela aparece na caixa da direita:</p>',
    'items.8.items.0.back.description': '<p>Clique numa palavra ou expressão da tradução e escolha outra opção proposta pela ferramenta.</p>',
    'items.8.items.1.back.description': '<p>O painel "Dicionário" mostra acepções de um termo. Nem toda combinação de idiomas tem dicionário; nesse caso, o painel informa a indisponibilidade.</p>',
    'items.8.items.2.back.description': '<p>Escolhe entre tratamento formal e informal (por exemplo, "o senhor" e "você"). É recurso dos planos pagos: na versão gratuita, o menu não está disponível.</p>',
    'items.9.items.0.paragraph': '<p>Onde o grau de formalidade existe e o que fazer quando ele não está disponível:</p>',
    'items.10.items.0.description': d('Em idiomas como português (variantes brasileira e portuguesa), espanhol, francês, alemão e italiano, e só nos planos pagos.', 'Na versão gratuita, o menu não está disponível.'),
    'items.10.items.1.description': d('Quando disponível, o menu de formalidade escolhe entre tratamento formal e informal, por exemplo, "o senhor" e "você".', 'Sem o menu, ajuste o tratamento na revisão, tema da lição 6.'),
    'items.10.items.2.description': d('A formalidade altera o tratamento, não o vocabulário: ela não transforma "ficheiro" em "arquivo".', 'Quem resolve o vocabulário é a escolha do destino.'),
    **kc(11, [
        'Não. "Ficheiro", "partilhe" e "equipa", da versão A, são vocabulário de Portugal; "arquivo", "compartilhe" e "equipe", da B, são do Brasil.',
        'Correto. "Ficheiro", "partilhe" e "equipa" são vocabulário de Portugal, produzido pelo destino "Português". A formalidade altera o tratamento, não o vocabulário, e não está disponível no plano gratuito. Repita a tradução no tradutor e confira.',
        'Não. A formalidade altera o tratamento, não o vocabulário regional, e não está disponível no plano gratuito.',
        'Não. As alternativas trocam palavras isoladas dentro do mesmo destino; o vocabulário de cada versão é de uma variante diferente.',
    ]),
    'items.12.items.0.paragraph': '<p>🏁 <strong>Ponto de controle:</strong> em <strong>DeepL &gt; Tradutor &gt; Traduzir texto</strong>, traduza "Download the file and share it with your team." com o destino em "Português (Brasil)": a palavra "arquivo" aparece na tradução.</p>',
    'items.13.items.0.paragraph': modelo('modelo editável de parâmetros de tradução:', [
        'PARÂMETROS DA TRADUÇÃO',
        'Texto: [título ou trecho]',
        'Origem: [Detectar idioma / inglês / espanhol / outro]',
        'Destino: Português (Brasil)',
        'Tratamento desejado: [formal / informal] -&gt; disponível no meu plano? [sim / não, ajustar na revisão]',
        'Termos a conferir nas alternativas ou no Dicionário: [termo 1], [termo 2], [termo 3]']),
}

# ---------------------------------------------------------------- L04 Módulo 3
M[4] = {
    'items.0.items.0.heading': 'Glossários: a terminologia da casa',
    'items.0.items.0.paragraph': p('Na lição anterior você ajustou termos isolados, um de cada vez. O glossário fixa a terminologia da instituição para todos os textos.', 'Convém compará-lo à lista de termos que todos os revisores de uma equipe seguem: a instituição decide uma vez, e a escolha passa a valer em todos os textos.'),
    'items.1.items.0.paragraph': OBJ,
    'items.4.items.0.back.description': '<p>A lista de termos acompanhados da tradução que deve ser usada obrigatoriamente. Cada linha, chamada entrada, reúne um termo no idioma de origem e a tradução preferida no idioma de destino.</p>',
    'items.4.items.1.back.description': '<p>As entradas são adaptadas à gramática do destino. A entrada "marketing authorisation holder → detentor do registro" pode aparecer como "detentores do registro", e isso está correto.</p>',
    'items.4.items.2.back.description': '<p>O glossário registra decisões da instituição: uma vez tomadas, valem em todos os textos traduzidos com ele.</p>',
    'items.5.items.0.paragraph': '<p>As regras oficiais de construção são poucas e rígidas:</p>',
    'items.6.items.0.description': d('Cada entrada deve ser única e não pode trazer traduções alternativas.', 'Duas traduções para o mesmo termo desfazem a padronização que o glossário existe para garantir.'),
    'items.6.items.1.description': d('Termos que não devem ser traduzidos, como o nome de um órgão estrangeiro, também entram no glossário: nesse caso, a tradução da entrada repete o original.', 'Exemplo: Northbridge Health Products Authority → Northbridge Health Products Authority.'),
    'items.6.items.2.description': d('Variantes, como o português do Brasil, só podem ser indicadas no lado de destino.', 'O lado de origem traz o termo como ele aparece no original.'),
    'items.6.items.3.description': d('A ajuda recomenda incluir termos específicos da instituição ou da marca, termos do setor, termos próprios do público e termos que não devem ser traduzidos.', 'No plano gratuito cabem só cinco entradas: escolha as que mais se repetem e as que mais erram.'),
    'items.7.items.0.paragraph': '<p>📌 Segundo a ajuda, "as entradas do glossário são automaticamente adaptadas para se adequarem às regras gramaticais do idioma de destino", e "não há necessidade de inserir formas no plural".</p>',
    'items.8.items.0.paragraph': '<p>Quantos glossários e entradas cada plano permite, e onde as entradas ficam guardadas:</p>',
    'items.9.items.0.description': d('1 glossário, com 5 entradas por par de idiomas, sem importação de arquivo CSV.', 'As entradas ficam no navegador: segundo a ajuda, elas "não podem ser utilizadas em outro browser ou em outro dispositivo".'),
    'items.9.items.1.description': d('1 glossário, com 5 entradas, sem importação de arquivo CSV.', 'As entradas ficam na conta: valem em qualquer navegador em que você entrar.'),
    'items.9.items.2.description': d('5 glossários, com 1.000 entradas por par de idiomas, e importação de arquivo CSV.', 'As entradas ficam na conta, com compartilhamento entre os membros da equipe.'),
    'items.9.items.3.description': d('Glossários e entradas ilimitados, com importação de arquivo CSV.', 'As entradas ficam na conta, com compartilhamento.'),
    'items.10.items.0.paragraph': '<p>⚠️ Os rótulos das telas de glossário foram extraídos da central de ajuda; a ajuda em português é traduzida automaticamente e pode divergir da interface. Em caso de diferença, recomenda-se seguir a interface.</p>',
    'items.11.items.0.description': '<p>Segundo a ajuda, a criação manual tem seis passos, do botão "+ Novo glossário" à aplicação na tradução.</p>',
    'items.11.items.1.description': '<p>Os idiomas da tradução devem coincidir com os do glossário: um glossário inglês → Português (Brasil) não se aplica a uma tradução para "Português".</p>',
    'items.11.items.2.description': '<p>Abra <strong>DeepL &gt; Tradutor &gt; Glossários &gt; + Novo glossário &gt; Criar um glossário manualmente &gt; Continuar</strong>.</p>',
    'items.11.items.3.description': '<p>Informe o nome do glossário e a combinação de idiomas (por exemplo, inglês para Português (Brasil)).</p>',
    'items.11.items.4.description': '<p>Digite o termo em "Origem" e a tradução em "Destino".</p>',
    'items.11.items.5.description': '<p>Acrescente cada novo par em "Adicionar par de termos".</p>',
    'items.11.items.6.description': '<p>Conclua em "Criar glossário".</p>',
    'items.11.items.7.description': '<p>Para aplicar, selecione o glossário na barra de ferramentas do tradutor; a opção "Nenhum definido" desliga o glossário.</p>',
    'items.12.items.0.paragraph': '<p>Nos planos de equipe, o controle de estilo vai além dos termos. Esses recursos ficam como referência; o curso trabalha com o glossário, disponível em todos os planos.</p>',
    'items.13.items.0.back.description': '<p>Listas de convenções da casa, a partir do plano Team.</p>',
    'items.13.items.1.back.description': '<p>Banco de frases já aprovadas, no plano Business.</p>',
    'items.13.items.2.back.description': '<p>Junto com as regras de estilo e a memória de tradução, integram o chamado Customization Hub.</p>',
    **kc(14, [
        'Não. O motivo não é a duplicidade, mas a forma como o glossário lida com a gramática.',
        'Correto. O glossário adapta a gramática no idioma de destino, então não há necessidade de inserir plurais, e cada entrada deve ser única, sem alternativas.',
        'Não. O glossário funciona em várias combinações de idiomas.',
        'Não. A regra de entrada única, sem alternativas, vale em todos os planos.',
    ]),
    'items.15.items.0.title': 'Cinco termos para o CP-07/2026 (6 min)',
    'items.15.items.0.description': '<p>O CP-07/2026 é um documento fictício de consulta pública, em inglês, que acompanha os exercícios até o fim do curso. Aqui você escolhe os termos do glossário dele.</p>',
    'items.15.items.1.description': '<p><strong>Critério de êxito:</strong> cinco entradas únicas, sem plural, sem alternativas, incluindo ao menos um termo que não se traduz. O gabarito de referência vem logo abaixo.</p>',
    'items.15.items.2.title': 'Leia o trecho',
    'items.15.items.2.description': '<p>Leia o trecho abaixo, extraído do documento fictício de consulta pública CP-07/2026 (não traduza o texto de apoio):</p><p>"The Northbridge Health Products Authority intends to make the leaflet easier to read. Marketing authorisation holders shall provide a patient information leaflet. Where the app stores readings, the marketing authorisation holder acts as data controller. This consultation paper seeks the views of stakeholders."</p>',
    'items.15.items.3.title': 'Escolha cinco termos',
    'items.15.items.3.description': '<p>Escolha cinco termos para um glossário inglês → Português (Brasil), respeitando o limite do plano gratuito.</p>',
    'items.15.items.4.title': 'Escreva a tradução da casa',
    'items.15.items.4.description': '<p>Para cada termo, escreva a tradução da casa, no singular e sem alternativas.</p>',
    'items.16.items.0.paragraph': '<p><strong>Gabarito de referência:</strong></p><ul><li>Northbridge Health Products Authority → Northbridge Health Products Authority (não se traduz)</li><li>marketing authorisation holder → detentor do registro</li><li>patient information leaflet → folheto de informações ao paciente</li><li>data controller → controlador</li><li>consultation paper → documento de consulta pública</li></ul>',
    'items.17.items.0.paragraph': modelo('modelo editável de glossário (duas colunas, uma entrada por linha, sem cabeçalho; nos planos Team ou superiores pode ser salvo como "CSV UTF-8 (delimitado por vírgulas)" e importado):', [
        '[termo de origem 1],[tradução da casa 1]',
        '[termo de origem 2],[tradução da casa 2]',
        '[termo de origem 3],[tradução da casa 3]',
        '[termo de origem 4],[tradução da casa 4]',
        '[nome que não se traduz],[nome que não se traduz]']),
}

# ---------------------------------------------------------------- L05 Módulo 4
M[5] = {
    'items.0.items.0.heading': 'O documento inteiro, com formatação',
    'items.0.items.0.paragraph': p('Com o glossário pronto, o foco passa do trecho de texto para o arquivo inteiro. Segundo a ajuda, "todos os elementos do arquivo, incluindo o corpo do texto, títulos, legendas e até mesmo notas de rodapé", são traduzidos, e "o arquivo traduzido manterá a formatação, as imagens e as fontes originais".', 'Antes de enviar, porém, é preciso conferir se o arquivo cabe no plano, pelo formato e pelo tamanho, e quanto da cota mensal ele consome.'),
    'items.1.items.0.paragraph': OBJ,
    'items.3.items.0.description': '<p>A tradução de arquivo traduz o documento inteiro de uma vez. O recurso exige conta: mesmo no plano gratuito, é preciso estar conectado.</p>',
    'items.3.items.1.description': '<p>Cada idioma de destino consome uma tradução da cota mensal, e as traduções não usadas não passam para o mês seguinte.</p>',
    'items.3.items.2.description': '<p>Em <strong>DeepL &gt; Tradutor &gt; Traduzir arquivos</strong>, selecione ou arraste o arquivo.</p>',
    'items.3.items.3.description': '<p>Escolha um ou mais idiomas de destino. Cada um consome uma tradução da cota mensal.</p>',
    'items.3.items.4.description': '<p>Opcionalmente, selecione o glossário (até cinco por tradução) e o tom, se o plano permitir.</p>',
    'items.3.items.5.description': '<p>Inicie a tradução.</p>',
    'items.3.items.6.description': '<p>Ao final, baixe o arquivo traduzido e revise-o antes de usar.</p>',
    'items.4.items.0.paragraph': '<p>O que a tradução de arquivo preserva, o que ela exige e como consome a cota:</p>',
    'items.5.items.0.description': d('Segundo a ajuda, são traduzidos "todos os elementos do arquivo, incluindo o corpo do texto, títulos, legendas e até mesmo notas de rodapé", e o arquivo traduzido mantém a formatação, as imagens e as fontes originais.', 'A mesma ajuda adverte que "diferenças no comprimento das palavras podem causar alterações no layout".'),
    'items.5.items.1.description': d('A tradução de arquivos exige estar conectado a uma conta DeepL, mesmo no plano gratuito.', 'Sem login, a opção de envio de arquivos não fica disponível.'),
    'items.5.items.2.description': d('Cada idioma de destino selecionado consome uma tradução da cota mensal: um arquivo traduzido para três idiomas consome três traduções.', 'As traduções não usadas não passam para o mês seguinte.'),
    'items.6.items.0.paragraph': '<p>Formatos e limites de tamanho na conta gratuita e nos planos Individual e Team. Clique em cada aba:</p>',
    'items.7.items.0.description': d('Word (.docx), PowerPoint (.pptx) e PDF: 5 MB e 100.000 caracteres. RTF e ODT: 5 MB. Imagens PNG e JPG: 3 MB.', 'Excel (.xlsx), texto (.txt) e HTML estão indisponíveis na conta gratuita.'),
    'items.7.items.1.description': d('Word (.docx), PowerPoint (.pptx) e PDF: 30 MB e 1 milhão de caracteres. Excel (.xlsx): 20 MB. Texto (.txt): 1 MB. HTML: 5 MB. RTF e ODT: 30 MB. Imagens PNG e JPG: 10 MB.', 'Nesses planos, o arquivo traduzido pode ser editado, ao contrário do que acontece na conta gratuita.'),
    'items.7.items.2.description': d('Na conta gratuita, "seus arquivos traduzidos não serão editáveis"; Excel, TXT e HTML não são aceitos.', 'Se o arquivo não couber no plano, há dois caminhos: a tradução de texto, por partes, ou outro plano.'),
    'items.8.items.0.paragraph': '<p>⚠️ Na conta gratuita, o arquivo traduzido não é editável: a revisão precisa ser registrada à parte ou feita pela tradução de texto.</p>',
    'items.9.items.0.paragraph': '<p>Três cuidados merecem destaque. Expanda cada item:</p>',
    'items.10.items.0.description': d('Segundo a ajuda, em PDF digitalizado "a qualidade da digitalização pode afetar a qualidade da tradução".', 'Havendo o original em Word, envie-o no lugar do PDF.'),
    'items.10.items.1.title': 'Arquivos com idiomas de origem diferentes',
    'items.10.items.1.description': d('Ao traduzir de uma vez arquivos com idiomas de origem diferentes, não fixe a origem.', 'Deixada em "Detectar idioma", a origem é identificada em cada arquivo.'),
    'items.10.items.2.description': d('Retomando a lição 2, enviar um arquivo na versão gratuita equivale a enviar todo o seu conteúdo para processamento, com possível uso em treino.', 'O arquivo passa pela mesma decisão de envio de qualquer texto.'),
    'items.11.items.0.paragraph': '<p>Além do site, há outras portas de entrada para traduzir:</p>',
    'items.12.items.0.back.description': '<p>O aplicativo de desktop (Windows 10 de 64 bits ou macOS 15) traduz o texto copiado com Ctrl+C+C, no Windows, ou ⌘+C+C, no Mac. Segundo a ajuda, o Ctrl+C sozinho não envia nada ao DeepL.</p>',
    'items.12.items.1.back.description': '<p>Instala-se em <strong>Word &gt; Arquivo &gt; Obter suplementos</strong> (Windows) ou <strong>Word &gt; Início &gt; Suplementos</strong> (web). Traduz trechos dentro do documento; o glossário e a tradução do documento inteiro exigem plano pago, e o documento traduzido é salvo como nova cópia, preservando o original.</p>',
    'items.12.items.2.front.description': '<p>Em que versões do Word o suplemento funciona?</p>',
    'items.12.items.2.back.description': '<p>Word 2019 ou posterior no Windows (exceto Office 2019 Volume/Professional Plus), Word 2016 ou posterior no Mac, Microsoft 365 ou Word para a web.</p>',
    **kc(13, [
        'Não. O PDF é aceito, mas o limite da conta gratuita é 5 MB, e este tem 8,4 MB.',
        'Não. O Excel (.xlsx) está indisponível na conta gratuita, qualquer que seja o tamanho.',
        'Correto. Pela tabela de formatos da ajuda, o DOCX respeita os dois limites da conta gratuita: menos de 5 MB e menos de 100.000 caracteres.',
        'Não. O texto (.txt) está indisponível na conta gratuita.',
    ]),
    'items.14.items.0.paragraph': '<p>🏁 <strong>Ponto de controle:</strong> em <strong>DeepL &gt; Tradutor &gt; Traduzir arquivos</strong>, a lista de formatos aceitos aparece na área de envio.</p>',
    'items.15.items.0.paragraph': modelo('modelo editável de envio de arquivo:', [
        'ENVIO DE ARQUIVO AO DeepL',
        'Arquivo: [nome] | formato: [docx / pptx / pdf / outro] | tamanho: [ ] MB | caracteres: [ ]',
        'Passou na verificação da lição 2? [sim / não]',
        'Cabe no meu plano? [sim / não] -&gt; se não: [tradução de texto por partes / outro plano]',
        'PDF digitalizado? [sim / não] -&gt; existe o original editável? [sim / não]',
        'Destino: Português (Brasil) | glossário: [nome]',
        'Traduções de arquivo restantes no mês: [ ]']),
}

# ---------------------------------------------------------------- L06 Módulo 5
M[6] = {
    'items.0.items.0.heading': 'Revisar: conferir o que foi produzido',
    'items.0.items.0.paragraph': p('Pós-edição é a revisão humana de uma tradução automática com o fim de alcançar a qualidade exigida pelo uso. Na prática, a revisão compara três elementos: o original, a tradução e o glossário.', 'Convém compará-la à conferência de um extrato bancário: não basta que o extrato pareça organizado; cada lançamento precisa ser cotejado com o comprovante.'),
    'items.1.items.0.paragraph': OBJ,
    'items.3.items.0.heading': 'Pós-edição: conceitos',
    'items.3.items.0.paragraph': '<p>Três conceitos para começar:</p>',
    'items.4.items.1.back.description': '<p>O original, a tradução e o glossário. A revisão confere a tradução contra os outros dois.</p>',
    'items.4.items.2.back.description': '<p>Estabelece requisitos para a pós-edição completa ("full, human post-editing") e para a competência de quem a realiza.</p>',
    'items.5.items.0.paragraph': '<p>A tradução automática produz textos fluentes, e a fluência esconde os erros. Os mais frequentes em documentos de trabalho:</p>',
    'items.6.items.0.description': '<p>Em documento americano, a data é mês/dia/ano: 11/04/2026 é 4 de novembro de 2026, e não 11 de abril.</p>',
    'items.6.items.1.description': '<p>1,250 em inglês corresponde a 1.250 em português (mil duzentos e cinquenta). Um separador trocado muda o valor.</p>',
    'items.6.items.2.description': '<p>Uma negação perdida inverte uma obrigação.</p>',
    'items.6.items.3.description': '<p>Uma frase do original simplesmente não aparece na tradução.</p>',
    'items.6.items.4.description': '<p>"Eventually" significa "por fim", e não "eventualmente".</p>',
    'items.6.items.5.description': '<p>O nome de um órgão ou de uma pessoa é traduzido quando deveria ficar no original.</p>',
    'items.6.items.6.description': '<p>"Shall", "should" e "may" são vertidos com força diferente da original: obrigação, recomendação e faculdade não se equivalem.</p>',
    'items.6.items.7.description': '<p>Retomando a lição 3: "ficheiro", "equipa" e "utilizador" num texto para o público brasileiro.</p>',
    'items.7.items.0.paragraph': '<p>⚠️ A fluência esconde os erros: cada elemento precisa ser conferido, não basta o texto parecer natural. Retomando a lição 4, o glossário adapta a gramática: um termo no plural ou flexionado continua correto.</p>',
    'items.8.items.0.description': '<p>A pós-edição segue uma ordem: comparar, procurar os erros típicos, corrigir, passar no Write e registrar.</p>',
    'items.8.items.1.description': '<p>O Write entra depois da pós-edição, nunca no lugar dela.</p>',
    'items.8.items.2.description': '<p>Ponha lado a lado o original, a tradução automática e o glossário.</p>',
    'items.8.items.3.description': '<p>Leia frase a frase e procure números, datas, negações, omissões, falsos cognatos, nomes próprios, verbos normativos e termos de Portugal.</p>',
    'items.8.items.4.description': '<p>Corrija cada erro, com fidelidade ao original e ao glossário.</p>',
    'items.8.items.5.description': '<p>Só depois, passe o texto em <strong>DeepL &gt; Write</strong> com "Somente correções", para gramática, ortografia e pontuação.</p>',
    'items.8.items.6.description': '<p>Registre as correções e as alterações do Write que você recusou, com o motivo.</p>',
    **kc(9, [
        'Não. O Write e o dicionário são ferramentas; os três elementos comparados são o original, a tradução e o glossário.',
        'Correto. A revisão compara o original, a tradução automática e o glossário.',
        'Não. O plano de assinatura não entra na comparação; o que falta é a tradução automática.',
        'Não. As alternativas ajudam a ajustar termos, mas o terceiro elemento comparado é o glossário.',
    ]),
    'items.10.items.0.paragraph': '<p>O DeepL Write fica em <strong>DeepL &gt; Write</strong> (endereço <a href="https://www.deepl.com/pt-BR/write">deepl.com/pt-BR/write</a>). Expanda cada item:</p>',
    'items.11.items.0.description': '<p>Corrige e reescreve textos na mesma língua, inclusive em português do Brasil. Em "Ferramentas de edição", a opção "Somente correções" limita a intervenção a erros de gramática, ortografia e pontuação, e "Exibir alterações" mostra o que foi mudado.</p>',
    'items.11.items.1.description': '<p>O Write não compara o texto com o original e não conhece o glossário. Por isso, não substitui a pós-edição e deve ser usado depois dela, apenas para a forma.</p>',
    'items.11.items.2.description': '<p>Sem conta, aceita até 1.500 caracteres por vez; assinantes do Tradutor pago, até 2.000. O Write Pro é contratado à parte. O grau de formalidade no Write existe apenas para o alemão.</p>',
    'items.11.items.3.description': '<p>Os artigos da ajuda divergem quanto à disponibilidade dos estilos e tons em português. Confira as opções na própria interface.</p>',
    'items.12.items.0.paragraph': '<p>⚠️ O DeepL Write melhora a forma, mas não confere a fidelidade ao original. Uma frase omitida ou uma negação perdida continuam erradas depois de "corrigidas" pelo Write.</p>',
    'items.13.items.0.title': 'Dois erros escondidos (6 min)',
    'items.13.items.0.description': '<p>Uma tradução fluente, com dois erros escondidos. Compare com o original frase a frase.</p>',
    'items.13.items.1.description': '<p><strong>Critério de êxito:</strong> os dois erros marcados e corrigidos. O gabarito vem logo abaixo; tente antes de abrir.</p>',
    'items.13.items.2.description': '<p>Leia o original e a tradução, frase a frase.</p>',
    'items.13.items.3.description': '<p>Marque os erros encontrados e escreva a correção.</p>',
    'items.13.items.4.title': 'Original e tradução',
    'items.13.items.4.description': '<p><strong>ORIGINAL:</strong> In 2025, the NHPA received 1,250 adverse event reports related to home blood pressure monitors. Eventually, the NHPA concluded that the current leaflets do not meet the needs of their readers.</p><p><strong>TRADUÇÃO:</strong> Em 2025, a NHPA recebeu 1.520 notificações de eventos adversos relacionadas a monitores de pressão arterial de uso doméstico. Eventualmente, a NHPA concluiu que os folhetos atuais não atendem às necessidades de seus leitores.</p>',
    'items.14.items.0.paragraph': '<p><strong>Gabarito:</strong></p><ol><li>"1.520" deve ser "1.250" (número trocado);</li><li>"Eventualmente" deve ser "Por fim" (falso cognato).</li></ol><p><strong>Critério de êxito:</strong> os dois erros marcados e corrigidos.</p>',
    'items.15.items.0.paragraph': '<p><strong>Mão na massa:</strong> modelo editável de registro de pós-edição:</p><p><strong>PÓS-EDIÇÃO — [documento]</strong></p><p>Revisor: [nome] | data: [ ]</p><table><thead><tr><th>Trecho</th><th>Problema (número, data, negação, omissão, falso cognato, nome próprio, glossário, termo de Portugal)</th><th>Correção</th></tr></thead><tbody><tr><td>[ ]</td><td>[ ]</td><td>[ ]</td></tr><tr><td>[ ]</td><td>[ ]</td><td>[ ]</td></tr></tbody></table><p>Passagem no DeepL Write: <strong>[Somente correções]</strong> | alterações recusadas e motivo: [ ]</p>',
    'items.16.items.0.heading': 'O DeepL e os assistentes gerais',
    'items.16.items.0.paragraph': '<p>Assistentes gerais, como ChatGPT, Claude e Gemini, também traduzem. Estudos independentes apresentam resultados variáveis:</p>',
    'items.17.items.0.front.description': '<p>Textos biomédicos (2023)</p>',
    'items.17.items.0.back.description': '<p>Um estudo de 2023 encontrou o ChatGPT atrás do DeepL e do Google Tradutor em textos biomédicos.</p>',
    'items.17.items.1.front.description': '<p>Relatos de defeitos de software (2025)</p>',
    'items.17.items.1.back.description': '<p>Um estudo de 2025 com relatos de defeitos de software encontrou o DeepL à frente na maioria das métricas.</p>',
    'items.17.items.2.front.description': '<p>O que falta saber</p>',
    'items.17.items.2.back.description': '<p>Nenhum estudo localizado avalia o DeepL em documentos jurídicos, regulatórios ou de saúde em português do Brasil. As afirmações de superioridade publicadas nas páginas do DeepL são da própria fabricante.</p>',
}

# ---------------------------------------------------------------- L07 Módulo 6
M[7] = {
    'items.0.items.0.heading': 'Do envio à revisão: um único plano',
    'items.0.items.0.paragraph': p('As lições anteriores percorreram as ações da tarefa de traduzir um documento mantendo terminologia e estilo: traduzir o documento, manter a terminologia, manter o estilo e revisar com glossário. A sequência começa antes da tradução, com a decisão de envio, e termina depois dela, com a revisão e com a indicação honesta do que o resultado é: uma tradução de trabalho, sem fé pública.',
                                   'A atividade integradora aplica essa sequência ao CP-07/2026, uma consulta pública fictícia de duas páginas, em inglês, de uma agência estrangeira de produtos para a saúde, sobre folhetos de monitores de pressão arterial de uso doméstico. O documento contém data em formato americano, números com separadores ingleses, verbos normativos, uma cláusula sobre dados pessoais e o nome de um órgão que não se traduz. O arquivo é um DOCX de 4,4 KB, com cerca de 2.600 caracteres.'),
    'items.1.items.0.paragraph': OBJ,
    **objetivos([
        'Planejar a tradução de um documento de trabalho do envio à revisão.',
        'Justificar cada decisão com a política do DeepL, os limites do plano e as normas aplicáveis.',
        'Avaliar o próprio plano por critérios objetivos.',
    ]),
    'items.3.items.0.paragraph': '<p>A sequência das etapas, do início ao fim:</p>',
    'items.4.items.0.description': '<p>O documento pode ir ao DeepL? Retomando a lição 2: dados pessoais, dados sensíveis, normas do CNJ e da OAB e autorização da instituição.</p>',
    'items.4.items.1.description': '<p>Tradução de texto ou de arquivo, conforme o formato, o tamanho e a cota do plano (lição 5).</p>',
    'items.4.items.2.description': '<p>"Português (Brasil)" e o tratamento adequado ao público (lição 3).</p>',
    'items.4.items.3.description': '<p>As entradas que impõem a terminologia da casa, incluindo os termos que não se traduzem (lição 4).</p>',
    'items.4.items.4.description': '<p>A tradução e a pós-edição contra o original e o glossário, com o Write apenas para a forma (lição 6).</p>',
    'items.4.items.5.description': '<p>A frase de uso que acompanha a tradução e declara que ela não tem fé pública.</p>',
    'items.5.items.0.paragraph': '<p>Cada decisão da ficha se justifica por um destes critérios:</p>',
    'items.6.items.0.description': '<p>Na versão gratuita, o texto pode ser usado para treino, e textos com dados pessoais exigem assinatura paga. A decisão de envio parte daqui.</p>',
    'items.6.items.1.description': '<p>A Resolução CNJ 615/2025 e a Recomendação OAB 001/2024 pesam sobre documentos sigilosos; a Lei 14.195/2021 e o CPC reservam a fé pública ao tradutor público.</p>',
    'items.6.items.2.description': '<p>Formato, tamanho, caracteres e cota mensal decidem o caminho: texto ou arquivo.</p>',
    'items.7.items.0.title': 'Ficha de tradução do CP-07/2026 (6 min)',
    'items.7.items.0.description': '<p>Seis decisões, na ordem do trabalho real, para o CP-07/2026.</p>',
    'items.7.items.1.description': '<p>Depois de preencher, compare com o exemplo resolvido e faça a autoavaliação pelos seis critérios (4 min).</p>',
    'items.7.items.2.description': '<p>Decida se o documento pode ir ao DeepL gratuito e justifique.</p>',
    'items.7.items.3.description': '<p>Escolha o caminho (texto ou arquivo) compatível com o plano.</p>',
    'items.7.items.4.description': '<p>Indique o idioma de destino.</p>',
    'items.7.items.5.description': '<p>Liste as cinco entradas do glossário.</p>',
    'items.7.items.6.description': '<p>Indique três pontos prioritários de revisão.</p>',
    'items.7.items.7.description': '<p>Redija a frase de uso que acompanhará a tradução.</p>',
    'items.8.items.0.heading': 'Exemplo resolvido: a ficha do CP-07/2026',
    'items.8.items.0.paragraph': '<p>Compare a sua ficha com esta, aba por aba:</p>',
    'items.9.items.0.description': d('Pode ir ao DeepL gratuito: o documento é fictício e não contém dados pessoais.', 'Com um documento real, a mesma pergunta passaria pelos critérios da lição 2.'),
    'items.9.items.1.description': d('Arquivo: o DOCX tem 4,4 KB e cerca de 2.600 caracteres, abaixo de 5 MB e de 100.000 caracteres, e o plano gratuito permite uma tradução de arquivo por mês.', 'A tradução de arquivo preserva títulos, lista e tabela.'),
    'items.9.items.2.description': d('Northbridge Health Products Authority → Northbridge Health Products Authority (não se traduz); marketing authorisation holder → detentor do registro; patient information leaflet → folheto de informações ao paciente; data controller → controlador; consultation paper → documento de consulta pública.', 'Destino: "Português (Brasil)".'),
    'items.9.items.3.description': d('Três pontos entre os erros típicos da lição 6, por exemplo: a data em formato americano, os números com separadores ingleses e os verbos normativos ("shall", "should", "may").', 'O nome do órgão, que não se traduz, também merece conferência.'),
    'items.9.items.4.description': d('"Tradução de trabalho feita com DeepL e revisada por [nome]; não é tradução juramentada e não tem fé pública."', 'A frase informa ao destinatário o que a tradução é e o que ela não é.'),
    **kc(10, [
        'Não. A decisão de envio e o destino são só duas das seis etapas.',
        'Correto. O fluxo completo justifica cada etapa pela política, pelos limites do plano e pelas normas, define as prioridades de revisão e registra a frase de uso.',
        'Não. Traduzir e passar no Write deixa de fora a decisão de envio, o glossário, a pós-edição e a frase de uso.',
        'Não. Glossário e revisão são etapas do fluxo, mas faltam a decisão de envio, o caminho, o destino e a frase de uso.',
    ]),
    'items.11.items.0.paragraph': modelo('modelo editável da ficha de tradução, para reutilização com documentos reais:', [
        'FICHA DE TRADUÇÃO',
        'Documento: [ ] | idioma de origem: [ ] | páginas: [ ]',
        '1. Envio: [pode ir / anonimizar / não enviar] — motivo: [ ]',
        '2. Caminho: [texto / arquivo] — plano: [ ] — cota restante: [ ]',
        '3. Destino: Português (Brasil) | tratamento: [formal / informal]',
        '4. Glossário: [nome] — entradas: [ ]',
        '5. Revisão: prioridades [ ], [ ], [ ] — revisor: [ ]',
        '6. Uso: "Tradução de trabalho feita com DeepL e revisada por [nome]; não é tradução juramentada e não tem fé pública."']),
    'items.12.items.0.paragraph': '<p><strong>Critérios de avaliação (autoavaliação):</strong></p><ul><li>Decisão de envio justificada pela política (o documento é fictício e não contém dados pessoais).</li><li>Caminho compatível com o plano (DOCX abaixo de 5 MB e de 100.000 caracteres, uma tradução de arquivo por mês no gratuito).</li><li>Destino "Português (Brasil)".</li><li>Glossário com cinco entradas válidas, incluindo um termo que não se traduz.</li><li>Três pontos de revisão escolhidos entre os erros típicos da lição 6.</li><li>Frase de uso que exclui a fé pública.</li></ul>',
    'items.13.items.0.heading': 'Encerramento: a rotina e os próximos passos',
    'items.13.items.0.paragraph': '<p>O curso preparou você para empregar o DeepL como ferramenta de trabalho: decidir o que pode ser enviado, traduzir na variante brasileira, fixar a terminologia com glossário, traduzir documentos dentro dos limites do plano e revisar antes de usar. Para levar adiante:</p>',
    'items.14.items.0.back.description': '<p>Aplique a ficha de tradução a cada documento novo até que a decisão de envio e a revisão se tornem hábito.</p>',
    'items.14.items.1.back.description': '<p>Confira os limites e preços do plano periodicamente: eles mudam com frequência.</p>',
    'items.14.items.2.back.description': '<p>O curso DeepL - Hands On, que executa a ficha de ponta a ponta sobre o CP-07/2026; os vídeos sobre glossários da DeepL Academy; e, para quem revisa traduções com frequência, a norma ISO 18587:2017.</p>',
    'items.15.items.0.paragraph': '<p><strong>Síntese:</strong> o DeepL entrega o primeiro rascunho; a decisão de envio, a terminologia e a revisão continuam sendo do profissional.</p>',
}

# ---------------------------------------------------------------- L08 Quiz
M[8] = {
    # 4: matching com dois pares quase iguais (alternativas) -> quatro recursos distintos do tradutor
    'items.4.title': 'Associe cada recurso do tradutor do DeepL ao que ele faz.',
    'items.4.answers.0.title': 'Alternativas',
    'items.4.answers.0.matchTitle': 'Trocar uma palavra ou expressão da tradução por outra opção proposta pela ferramenta',
    'items.4.answers.1.title': 'Painel "Dicionário"',
    'items.4.answers.1.matchTitle': 'Mostrar as acepções de um termo, quando a combinação de idiomas tem dicionário',
    'items.4.answers.2.title': 'Botão "Inverter idiomas de origem e de destino"',
    'items.4.answers.2.matchTitle': 'Trocar o sentido da tradução',
    'items.4.answers.3.title': '"Detectar idioma"',
    'items.4.answers.3.matchTitle': 'Identificar automaticamente o idioma de origem',
    'items.4.feedbackCorrect': 'Correto. As alternativas trocam um termo da tradução; o Dicionário mostra acepções, quando disponível para o par de idiomas; o botão de inverter troca o sentido; e "Detectar idioma" identifica a origem.',
    'items.4.feedbackIncorrect': 'Incorreto. Revise a lição 3: as alternativas trocam um termo da tradução, o Dicionário mostra acepções, o botão de inverter troca o sentido da tradução e "Detectar idioma" identifica a origem.',
    # 7: matching de planos
    'items.7.title': 'Associe cada plano do DeepL ao limite de glossários e ao lugar em que as entradas ficam guardadas.',
    'items.7.answers.0.matchTitle': '1 glossário, 5 entradas por par de idiomas, sem CSV; as entradas ficam no navegador',
    'items.7.answers.1.matchTitle': '1 glossário, 5 entradas, sem CSV; as entradas ficam na conta',
    'items.7.answers.2.matchTitle': '5 glossários, 1.000 entradas por par, com CSV; as entradas ficam na conta, com compartilhamento',
    'items.7.answers.3.matchTitle': 'Glossários e entradas ilimitados, com CSV; as entradas ficam na conta, com compartilhamento',
    'items.7.feedbackCorrect': 'Correto. Gratuito e Individual têm o mesmo limite (1 glossário, 5 entradas), mas o gratuito guarda as entradas no navegador; Team e Business/Enterprise importam CSV e compartilham as entradas.',
    'items.7.feedbackIncorrect': 'Incorreto. Compare dois eixos: o limite (1 glossário e 5 entradas no Gratuito e no Individual; 5 com 1.000 no Team; ilimitados no Business/Enterprise) e o lugar das entradas (navegador no Gratuito; conta nos demais).',
    # 12: True/False (1 = True correta)
    'items.12.answers.0.title': 'Falso',
    'items.12.answers.0.feedback': 'Incorreto. A afirmação é verdadeira: o rascunho automático é o primeiro resultado da máquina; a tradução revisada é a que passou depois pela revisão humana.',
    'items.12.answers.1.title': 'Verdadeiro',
    'items.12.answers.1.feedback': 'Correto. O rascunho automático poupa tempo, mas ainda precisa de revisão antes de ser usado.',
    # 19: lacuna fraca ("documentos adequados") -> anonimizar
    'items.19.title': 'Quando o texto contém nome, CPF ou telefone, mas o conteúdo em si não é sigiloso, a solução antes de enviá-lo à versão gratuita do DeepL é __________ o texto.',
    'items.19.answers.0.title': 'anonimizar',
    # 20: True/False (1 = True correta)
    'items.20.answers.0.title': 'Falso',
    'items.20.answers.0.feedback': 'Incorreto. A afirmação é verdadeira: o registro e uso consciente é a última etapa, depois da tradução e da revisão, e inclui a frase de uso que declara que não há fé pública.',
    'items.20.answers.1.title': 'Verdadeiro',
    'items.20.answers.1.feedback': 'Correto. A última etapa registra as decisões e acompanha a tradução da frase de uso, que informa as limitações do resultado.',
    # 21: True/False (0 = True correta)
    'items.21.answers.0.title': 'Verdadeiro',
    'items.21.answers.0.feedback': 'Correto. "Eventually" significa "por fim", e não "eventualmente": um falso cognato muda o sentido sem quebrar a fluência.',
    'items.21.answers.1.title': 'Falso',
    'items.21.answers.1.feedback': 'Incorreto. A afirmação é verdadeira: falsos cognatos, como "eventually" vertido para "eventualmente", estão entre os erros típicos.',
    # 22: enunciado longo demais
    'items.22.title': 'Qual afirmação descreve corretamente as vantagens dos planos pagos do DeepL em relação ao gratuito?',
    'items.22.answers.1.feedback': 'Essa opção mistura um elemento correto (mais caracteres) com outros incorretos: os planos pagos têm formalidade e não usam os textos para treino.',
    'items.22.answers.3.title': 'Os planos pagos oferecem mais caracteres e arquivos por mês, permitem ajuste de formalidade e não usam os textos enviados para treino.',
    'items.22.answers.3.feedback': 'Correto. É o que a tabela da lição 1 mostra: mais capacidade, formalidade e textos fora do treino.',
}

if __name__ == '__main__':
    pasta = AQUI / 'essentials' / 'revisao_textos'
    pasta.mkdir(parents=True, exist_ok=True)
    total = 0
    for n, mapa in M.items():
        (pasta / f'L{n:02d}.json').write_text(json.dumps(mapa, ensure_ascii=False, indent=1), encoding='utf-8')
        total += len(mapa)
    print('mapas essentials:', total, 'campos')
