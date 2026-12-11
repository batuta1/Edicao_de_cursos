"""Mapas de texto (fase A) do Ferramentas do ChatGPT - Essentials.
Fonte: Pesquisa Conteudo Onda 2/Ementa Completa/gpts-e-ferramentas-do-chatgpt-essentials/roteiros/roteiro-articulate-essentials.md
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


def prompt(intro, texto):
    return f'<p><strong>Mão na massa:</strong> {intro}</p><p>"""<br>{texto}<br>"""</p>'


def kc(b, fbs):
    return {f'items.{b}.items.0.answers.{i}.feedback': f for i, f in enumerate(fbs)}


M = {}

# ---------------------------------------------------------------- L01 Módulo 0
M[1] = {
    'items.0.items.0.heading': 'Antes de construir: o que o seu plano permite',
    'items.0.items.0.paragraph': p('No ChatGPT, a personalização de um assistente depende do plano contratado. Por isso o curso começa por uma verificação: o que a sua conta permite hoje e qual das duas rotas do curso você vai seguir. São poucos minutos que evitam procurar um botão que o seu plano não tem.'),
    'items.1.items.0.paragraph': OBJ,
    **objetivos([
        'Identificar, na tabela oficial de planos, os recursos de personalização disponíveis em cada plano.',
        'Reconhecer as divergências entre a página de preços e a central de ajuda.',
        'Escolher entre a rota gratuita e a rota paga do curso.',
        'Localizar Projetos e Plugins na barra lateral.',
    ]),
    'items.3.items.0.heading': 'Os recursos de personalização, plano a plano',
    'items.3.items.0.paragraph': p('Em 09/12/2026, a tabela "Compare os recursos dos planos" da página de preços em português mostrava a situação abaixo. Vire cada cartão:'),
    'items.4.items.0.back.description': '<span>Disponíveis em todos os planos: Free, Go, Plus e Pro.</span>',
    'items.4.items.1.back.description': '<span>Todos os planos podem descobrir e usar. Criar e compartilhar é dos planos Go, Plus e Pro.</span>',
    'items.4.items.2.back.description': '<span>Marcadas como indisponíveis no plano gratuito na tabela de preços; a central de ajuda diz outra coisa (veja o destaque abaixo).</span>',
    'items.4.items.3.back.description': '<span>Limitada nos planos Free e Go; completa no Plus e no Pro.</span>',
    'items.4.items.4.back.description': '<span>A tabela de preços indica Free, Go e Plus; a central de ajuda fala em Business, Enterprise, Healthcare e Edu.</span>',
    'items.5.items.0.heading': 'A tabela, recurso por recurso',
    'items.5.items.0.paragraph': p('Os valores em dinheiro não constavam do texto da página; os que aparecem abaixo foram registrados pela pesquisa da equipe em novembro de 2026. Abra cada recurso:'),
    'items.6.items.0.description': p('Free: sim. Go: sim. Plus: sim. Pro: sim. É o recipiente da rota gratuita do curso.'),
    'items.6.items.1.description': p('Descobrir e usar plugins: sim em todos os planos.', 'Criar e compartilhar plugins: não no Free; sim no Go, no Plus e no Pro.'),
    'items.6.items.2.description': p('Na tabela de preços: não no Free; sim no Go, no Plus e no Pro. A central de ajuda, porém, fixa o limite de tarefas ativas em "3 para Free e Go".'),
    'items.6.items.3.title': 'Pesquisa aprofundada, análise de dados e imagens',
    'items.6.items.3.description': p('Pesquisa aprofundada: limitada no Free e no Go; completa no Plus e no Pro. Análise de dados e geração de imagens: limitadas no plano gratuito.'),
    'items.6.items.4.description': p('Registro da pesquisa da equipe em novembro de 2026, por mês: US$ 8 para o Go, US$ 20 para o Plus e a partir de US$ 100 para o Pro. O Free não tem custo.'),
    'items.7.items.0.paragraph': p('<strong>Atenção:</strong> duas fontes oficiais, da mesma data, divergem. <strong>Habilidades:</strong> a página de preços as indica nos planos Free, Go e Plus; o artigo de ajuda "Skills no ChatGPT" fala em "usuários qualificados do ChatGPT Business, Enterprise, Healthcare e Edu". <strong>Tarefas agendadas:</strong> a tabela nega o recurso ao Free; a ajuda fixa o limite em "3 para Free e Go". Diante do conflito, confie no que a própria interface oferece a você e trate as duas fontes como indicativas.'),
    'items.8.items.0.title': 'Verificação do ambiente (6 min)',
    'items.8.items.0.description': p('Três passos para saber, na sua própria conta, o que está disponível e qual rota do curso você vai seguir.'),
    'items.8.items.1.title': 'Rota definida',
    'items.8.items.1.description': p('Com o plano anotado, a rota está escolhida: no Free, o assistente será um Projeto; no Go ou superior, um plugin com habilidade. Use uma conversa de teste e só os documentos fictícios do curso, sem dados de clientes, cidadãos ou processos reais.'),
    'items.8.items.2.title': 'Abra o ChatGPT na web',
    'items.8.items.2.description': p('Entre na sua conta pelo navegador, em chatgpt.com.'),
    'items.8.items.3.description': p('Na barra lateral, localize os itens <strong>Projetos</strong> e <strong>Plugins</strong>.'),
    'items.8.items.4.description': p('Abra <strong>chatgpt.com/pt-BR/pricing</strong> e localize a linha "Crie e compartilhe plugins". Veja em quais planos ela está marcada.'),
    'items.8.items.5.description': p('Anote o plano da conta (Free, Go, Plus ou Pro) e a rota correspondente: gratuita (Projeto) ou paga (plugin com habilidade).'),
    'items.9.items.0.title': 'Segundo a tabela de preços de 09/12/2026, qual destes recursos NÃO está disponível no plano Free?',
    **kc(9, [
        'Não. Projetos estão disponíveis em todos os planos, inclusive no Free.',
        'Não. Descobrir e usar plugins é permitido em todos os planos; só criar e compartilhar exige Go ou superior.',
        'Correto. A tabela marca as tarefas agendadas como indisponíveis no Free. Lembre que a central de ajuda diverge, citando limite de 3 tarefas para Free e Go.',
        'Não. A pesquisa aprofundada aparece como limitada no Free, mas aparece.',
    ]),
    'items.10.items.0.paragraph': prompt('pergunte ao próprio ChatGPT o que a sua conta mostra, e confira na interface:', 'Estou no plano [Free/Go/Plus/Pro] do ChatGPT. Liste, em tabela, quais destes recursos aparecem para mim agora: Projetos, Plugins (criar), Habilidades, Tarefas agendadas, Pesquisa aprofundada. Para cada um, diga onde o encontro na interface. Se não tiver certeza, diga "conferir na interface".'),
}

# ---------------------------------------------------------------- L02 Módulo 1
M[2] = {
    'items.0.items.0.heading': 'Do GPT ao plugin: onde um assistente pode ser construído',
    'items.0.items.0.paragraph': p('Com a rota escolhida, o foco passa do plano para os recipientes. Um <strong>GPT personalizado</strong> é, segundo a OpenAI, uma versão do ChatGPT "configurada para uma finalidade específica", que combina instruções, arquivos e recursos selecionados. Por cerca de três anos, foi a forma mais conhecida de criar um assistente próprio. Esse ciclo se encerra, e esta lição mostra o que o substitui.'),
    'items.1.items.0.paragraph': OBJ,
    'items.3.items.0.heading': 'O fim do ciclo dos GPTs',
    'items.3.items.0.paragraph': p('Contas pessoais (Free, Go, Plus e Pro) já não criam nem publicam GPTs. Na data aplicável, os GPTs e suas páginas deixam de ser acessíveis. Percorra a linha do tempo:'),
    'items.4.items.0.description': p('Os usuários passam a criar versões do ChatGPT configuradas para uma finalidade específica, combinando instruções, conhecimento (arquivos) e recursos.'),
    'items.4.items.1.description': p('A criação de novos GPTs termina nos espaços Enterprise. Nas contas pessoais, ela já não estava disponível.'),
    'items.4.items.2.description': p('Data padrão de descontinuação: os GPTs personalizados e suas páginas deixam de ser acessíveis.'),
    'items.4.items.4.description': p('O plugin passa a ser o substituto oficial: um pacote com habilidades, apps, modelos de app e extensões. O Projeto segue como alternativa em todos os planos.'),
    'items.5.items.0.heading': 'Projeto, plugin, habilidade e app',
    'items.5.items.0.paragraph': p('Por analogia, o plugin equivale a uma caixa de ferramentas montada para um serviço: a habilidade é o manual de procedimento, os apps são as chaves de acesso e as extensões são os acessórios. Abra cada recipiente para ver o que é, quem cria e quando usar:'),
    'items.6.items.0.description': d('Reúne chats, arquivos e instruções num só lugar. Disponível em todos os planos, é indicado para trabalho contínuo sobre o mesmo tema.', 'As instruções do projeto "têm prioridade sobre suas instruções personalizadas globais". A própria OpenAI o indica para quem usava um GPT em atividades contínuas, como redação, pesquisa ou planejamento.'),
    'items.6.items.1.description': d('Pacote que reúne o necessário para uma tarefa: habilidades (instruções reutilizáveis), apps (conexões com serviços como Google Drive ou Slack), modelos de app (configurações para administradores) e extensões (telas interativas, formulários e edição de arquivos).', 'Criam plugins os planos Go, Plus e Pro, e os espaços Business e Enterprise conforme o administrador. O ChatGPT aciona o plugin quando o pedido é relevante, ou você o chama por <strong>@nome</strong>.'),
    'items.6.items.2.description': d('A habilidade (em inglês, skill) é um conjunto de instruções, com exemplos e, opcionalmente, scripts, que o ChatGPT carrega quando o pedido combina com a descrição dela, ou quando ela é chamada diretamente. Fica dentro de um plugin.', 'É a peça central do plugin e serve para procedimentos repetíveis.'),
    'items.6.items.3.description': d('Conexão com um serviço externo, como Google Drive ou Slack, instalada a partir do diretório.', 'Use quando o assistente precisar de dados que estão fora do ChatGPT.'),
    'items.7.items.0.paragraph': p('🤓 Convergência de mercado: o Google anunciou que os Gems deixam de existir nas contas pessoais a partir de novembro de 2026 e serão migrados para "habilidades"; a Anthropic publicou o formato de skills do Claude como padrão aberto (agentskills.io). Nos três fornecedores, a <strong>descrição</strong> da habilidade funciona como gatilho: é por ela que o assistente decide quando carregar o procedimento.'),
    'items.8.items.0.heading': 'Migrar um GPT para plugin: o que vai e o que fica',
    'items.8.items.0.paragraph': p('Quem já tem GPTs pode migrá-los pelo caminho <strong>ChatGPT &gt; Meus GPTs &gt; Migrar para plugin</strong>. A migração usa a última versão publicada (rascunhos não são transferidos), o plugin nasce privado e o GPT original vira somente leitura. Vire cada cartão:'),
    'items.9.items.0.back.description': p('Viram uma habilidade dentro do plugin.'),
    'items.9.items.1.back.description': p('Os arquivos de conhecimento viram arquivos de referência do plugin.'),
    'items.9.items.2.back.description': p('Sim: passam a ser apps do plugin.'),
    'items.9.items.3.back.description': p('Não. As ações personalizadas (Actions), ligações a APIs externas definidas por especificação técnica, não migram. O modelo selecionado também não.'),
    'items.9.items.4.back.description': p('Não. O plugin nasce privado, e o compartilhamento precisa ser refeito.'),
    'items.10.items.0.heading': 'Escolha do recipiente (6 min)',
    'items.10.items.0.paragraph': p('Classifique cada necessidade em Projeto (trabalho contínuo sobre um tema), Plugin com habilidade (procedimento repetível) ou App (dados de serviço externo). Arraste cada cartão:'),
    'items.12.items.0.title': 'Aplique à sua rotina',
    'items.12.items.0.description': p('Agora o mesmo critério com tarefas suas: três perguntas decidem o recipiente de cada uma.'),
    'items.12.items.1.title': 'Um recipiente por tarefa',
    'items.12.items.1.description': p('Ao final, cada tarefa tem um recipiente e uma frase de justificativa. Nenhuma deve ficar como GPT personalizado, que está sendo descontinuado. Se quiser, use o prompt abaixo para comparar a sua classificação com a do ChatGPT.'),
    'items.12.items.2.description': p('Anote de 3 a 5 tarefas que você realiza com frequência no trabalho.'),
    'items.12.items.3.description': p('Para cada tarefa, pergunte: ela pede acompanhamento contínuo de um tema, um procedimento que se repete igual ou dados de um serviço externo?'),
    'items.12.items.4.description': p('Acompanhamento contínuo → Projeto. Procedimento repetível → habilidade dentro de um plugin. Dados de fora → app conectado.'),
    'items.12.items.5.description': p('Escreva uma frase dizendo por que escolheu aquele recipiente.'),
    'items.13.items.0.paragraph': prompt('peça ao ChatGPT a classificação das suas tarefas:', 'Tenho estas tarefas recorrentes no trabalho: [liste 3 a 5]. Para cada uma, diga se ela cabe melhor num Projeto do ChatGPT, numa habilidade dentro de um plugin ou num app conectado, e justifique em uma frase. Não recomende GPT personalizado, que está sendo descontinuado.'),
    'items.14.items.0.title': 'Uma equipe vai migrar um GPT personalizado para plugin pelo caminho "Migrar para plugin". Qual destes elementos NÃO é transferido?',
    **kc(14, [
        'Correto. As ações personalizadas (Actions) não migram; também ficam para trás o modelo selecionado e as configurações de compartilhamento.',
        'Não. As instruções do GPT viram uma habilidade do plugin.',
        'Não. Os arquivos de conhecimento viram arquivos de referência do plugin.',
        'Não. Os apps conectados passam a ser apps do plugin.',
    ]),
}

# ---------------------------------------------------------------- L03 Módulo 2
M[3] = {
    'items.0.items.0.heading': 'Quando usar, como fazer e o que recusar',
    'items.0.items.0.paragraph': p('Escolhido o recipiente, o foco passa para o conteúdo que o assistente recebe. As <strong>instruções</strong> determinam o comportamento; os <strong>arquivos de referência</strong> fornecem o material consultado. Esta lição mostra como redigir os dois, e como plantar a regra que impede o assistente de inventar.'),
    'items.1.items.0.paragraph': OBJ,
    **objetivos([
        'Aplicar as boas práticas oficiais de redação de instruções.',
        'Distinguir a descrição de uma habilidade do corpo de suas instruções.',
        'Redigir uma regra de recusa para perguntas fora do documento.',
        'Selecionar arquivos de referência adequados, que sirvam de material de consulta.',
    ]),
    'items.3.items.0.heading': 'Os quatro elementos de um assistente',
    'items.3.items.0.paragraph': p('Cada elemento tem uma função própria. Vire cada cartão:'),
    'items.4.items.0.back.description': p('Gatilho: diz QUANDO usar. Ex.: "Usar quando o usuário pedir revisão de comunicado".'),
    'items.4.items.1.back.description': p('Procedimento: diz COMO fazer. Ex.: "Quando receber um texto → aplique as regras 1 a 4 na ordem".'),
    'items.4.items.2.back.description': p('Limite: o que fazer fora do documento. Ex.: "Se a resposta não estiver na carta, diga que não encontrou e indique o 156".'),
    'items.4.items.3.back.description': p('Material consultado: carta de serviços, guia de estilo, tabela de prazos. Não é lugar de regras de comportamento.'),
    'items.5.items.0.heading': 'As boas práticas oficiais',
    'items.5.items.0.paragraph': p('A central de ajuda da OpenAI publicou boas práticas que valem para GPTs, habilidades e projetos. Abra cada uma:'),
    'items.6.items.0.description': d('Adote uma estrutura de etapas explícita, no formato "Quando X acontecer → faça Y", com delimitadores claros entre as seções.', 'Uma etapa por linha facilita a execução e a revisão.'),
    'items.6.items.1.description': d('Prefira instruções positivas e concretas ("Faça X") a longas listas de proibições.', 'Uma lista de "não faça" diz o que evitar, mas não o que entregar.'),
    'items.6.items.2.description': d('Inclua exemplos breves de saídas aceitáveis e inaceitáveis.', 'O exemplo define o padrão melhor do que uma descrição abstrata.'),
    'items.6.items.3.description': d('Use títulos e listas para distinguir prioridades.', 'Isso também facilita a revisão das instruções meses depois.'),
    'items.6.items.4.description': d('Antes de acrescentar ferramentas, refine as instruções e acrescente exemplos.', 'Muitos problemas de comportamento se resolvem na redação.'),
    'items.6.items.5.description': d('Os arquivos de referência correspondem ao antigo "Conhecimento" dos GPTs. A recomendação oficial é usá-los "para materiais de referência, não para regras ou comportamento", preferindo arquivos claros e centrados em texto. Nos GPTs, o limite era de até 20 arquivos, de até 512 MB cada.', 'Se quiser que o assistente cite o conteúdo, diga isso nas instruções. Imagens incluídas em arquivos podem não ser interpretadas de forma confiável.'),
    'items.7.items.0.heading': 'Reescrita de instrução (6 min)',
    'items.7.items.0.paragraph': p('Compare a mesma instrução antes e depois da reescrita:'),
    'items.8.items.0.title': 'Antes',
    'items.8.items.0.description': d('"Não seja longo, não invente, não use jargão."', 'Três proibições, nenhum limite mensurável e nada sobre o que fazer quando a resposta não estiver no documento.'),
    'items.8.items.1.title': 'Depois',
    'items.8.items.1.description': d('"Responda em até 5 frases. Use palavras do dia a dia e explique siglas. Quando a resposta estiver no documento → cite a seção. Quando não estiver → diga que não encontrou e indique o telefone 156."', 'Frases afirmativas, uma etapa por linha, limite mensurável e recusa com canal indicado.'),
    'items.9.items.0.paragraph': p('<strong>A regra de recusa merece destaque.</strong> Um assistente de atendimento sem instrução para o caso de informação ausente tende a preencher a lacuna com conteúdo plausível, porém inventado. Toda instrução de atendimento deve dizer o que fazer quando a resposta não constar do documento: declarar que não encontrou e indicar o canal humano.'),
    'items.10.items.0.title': 'Reescreva você',
    'items.10.items.0.description': p('Pegue uma instrução sua (ou a do exemplo) e siga os passos. No fim, confira pelo critério de êxito.'),
    'items.10.items.1.title': 'Critério de êxito',
    'items.10.items.1.description': p('Todas as frases afirmativas; uma etapa por linha; limite de tamanho mensurável (por exemplo, "até 5 frases"); recusa com canal indicado.'),
    'items.10.items.2.title': 'Analise a instrução original',
    'items.10.items.2.description': p('Marque o que é proibição, o que é vago e o que falta (limite, recusa, canal).'),
    'items.10.items.3.title': 'Reescreva em formato positivo',
    'items.10.items.3.description': p('Troque cada "não faça" por "faça", com ao menos uma regra "Quando X → faça Y".'),
    'items.10.items.4.title': 'Uma etapa por linha',
    'items.10.items.4.description': p('Separe as ações, uma por linha.'),
    'items.10.items.5.title': 'Inclua a regra de recusa',
    'items.10.items.5.description': p('Diga o que fazer quando a resposta não estiver no documento e indique o canal humano.'),
    'items.10.items.6.title': 'Defina um limite mensurável',
    'items.10.items.6.description': p('Estabeleça um limite de tamanho ou de formato, como "até 5 frases".'),
    'items.11.items.0.title': 'Uma habilidade de revisão de comunicados não é acionada quando o usuário pede "revise este aviso". Qual parte da habilidade decide quando ela é carregada?',
    **kc(11, [
        'Não. O corpo das instruções diz como fazer a revisão, não quando ela começa.',
        'Correto. A descrição é o gatilho. "Guia de estilo da empresa" diz o conteúdo; "Usar quando o usuário pedir revisão de comunicado, nota ou aviso" diz o momento.',
        'Não. A regra de recusa diz o que fazer quando a resposta não está no documento.',
        'Não. O arquivo de referência é o material consultado, não o gatilho.',
    ]),
    'items.12.items.0.paragraph': prompt('peça a reescrita das suas instruções e uma descrição-gatilho:', 'Reescreva as instruções abaixo para um assistente do ChatGPT seguindo estas regras: frases positivas; formato "Quando [situação] → [ação]"; uma regra por linha; limite de tamanho mensurável; regra de recusa com canal humano. Depois, escreva uma descrição de uma linha que diga QUANDO o assistente deve ser usado.<br><br>Instruções atuais: [cole aqui]'),
}

# ---------------------------------------------------------------- L04 Módulo 3
M[4] = {
    'items.0.items.0.heading': 'O que está num assistente compartilhado é público',
    'items.0.items.0.paragraph': p('Definido o que o assistente sabe, o foco passa para o que ele pode expor. São três riscos: o vazamento do que foi configurado, o uso das conversas para treinamento e as permissões dos apps. Esta lição trata de cada um antes da criação, quando ainda é barato corrigir.'),
    'items.1.items.0.paragraph': OBJ,
    **objetivos([
        'Explicar, com base em estudos independentes, por que instruções e arquivos de um assistente devem ser tratados como públicos.',
        'Localizar e configurar a opção de uso das conversas para treinamento.',
        'Distinguir os níveis de permissão de apps.',
        'Decidir o que pode e o que não pode constar de um assistente.',
    ]),
    'items.3.items.0.heading': 'O vazamento, em números',
    'items.3.items.0.paragraph': p('Dois estudos independentes testaram GPTs públicos. Vire cada cartão:'),
    'items.4.items.0.back.description': p('Yu e colaboradores (arXiv 2311.11538, 2023) testaram mais de 200 GPTs e extraíram as instruções em 97,2% dos casos. Um estudo posterior (arXiv 2512.00136), nos GPTs mais populares, passou de 80%.'),
    'items.4.items.1.back.description': p('Os arquivos vazaram em 100% dos casos nos dois estudos.'),
    'items.4.items.2.back.description': p('Regra prática: instruções e arquivos de um assistente compartilhado são públicos. Nada de dados pessoais protegidos pela LGPD, segredos de clientes, senhas ou códigos internos.'),
    'items.5.items.0.paragraph': p('Abra cada item para ver o que pode e o que não pode constar de um assistente:'),
    'items.6.items.0.description': d('Se os estudos extraíram instruções em mais de 80% dos casos e arquivos em 100%, não há garantia de confidencialidade: o que entra no assistente deve ser tratado como público.', 'Nunca inclua dados pessoais, segredos de clientes, senhas ou códigos internos nas instruções ou nos arquivos.'),
    'items.6.items.1.description': d('Documentos públicos (carta de serviços, lei, manual publicado); guia de estilo e modelos de texto; tabelas de prazos e fluxos internos não sigilosos; exemplos fictícios.', 'Esses conteúdos podem vazar sem causar dano.'),
    'items.6.items.2.description': d('CPF, endereço, telefone pessoal, dados de saúde; senhas, tokens, códigos internos de sistemas; dados de clientes, números de processo sob sigilo; estratégias comerciais confidenciais.', 'A exposição desses dados causa dano e pode violar a LGPD.'),
    'items.7.items.0.paragraph': p('⚠️ Os criadores de GPTs não veem as conversas individuais dos usuários. Isso não impede que um usuário extraia as instruções e os arquivos do assistente com um simples pedido.'),
    'items.8.items.0.title': 'O treinamento com as suas conversas',
    'items.8.items.0.description': p('Nos planos para consumidores (Free, Go, Plus e Pro), as conversas podem ser usadas para treinar os modelos, a menos que você desative a opção. Nos planos Business, Enterprise e Edu, não são usadas por padrão; em planos empresariais, os dados compartilhados com uma habilidade também não aprimoram os modelos, por padrão.'),
    'items.8.items.1.title': 'Controles revisados',
    'items.8.items.1.description': p('Treinamento configurado, nível de permissão de cada app escolhido e habilidades de terceiros revisadas antes da instalação.'),
    'items.8.items.2.title': 'Abra os Controles de dados',
    'items.8.items.2.description': p('Siga o caminho <strong>ChatGPT &gt; Configurações &gt; Controles de dados</strong>.'),
    'items.8.items.3.description': p('Veja se a opção "Melhorar o modelo para todo mundo" está ativada. Para que suas conversas não sejam usadas em treinamento, desative-a. O modo voz tem controle separado.'),
    'items.8.items.4.description': p('Um plugin "não pode usar um app para acessar conteúdo além das permissões concedidas à conexão desse app". Ainda assim, cada app pede um nível de permissão para executar ações (veja as abas abaixo).'),
    'items.8.items.5.description': p('Habilidades enviadas por terceiros podem conter código. Revise-as e confie na fonte antes de instalar.'),
    'items.9.items.0.paragraph': p('Cada app incluído num plugin solicita um destes níveis para executar ações. Compare nas abas:'),
    'items.10.items.0.description': d('Pede a sua aprovação antes de cada ação.', 'É o nível mais seguro e o indicado enquanto você ainda não conhece bem o app.'),
    'items.10.items.1.description': d('O app executa ações de leitura sem pedir aprovação a cada vez.', 'Ações que alteram ou enviam algo continuam dependendo de você.'),
    'items.10.items.2.description': d('O app executa também as ações classificadas como de baixo risco sem aprovação individual.', 'Útil em rotinas controladas; revise periodicamente o que foi permitido.'),
    'items.10.items.3.description': d('O app executa qualquer ferramenta disponível sem pedir aprovação.', 'A própria OpenAI adverte que "essa opção envolve um risco elevado".'),
    'items.11.items.0.title': 'Verdadeiro ou falso: o criador de um GPT vê as conversas dos usuários com ele.',
    **kc(11, [
        'Não. A central de ajuda afirma que os criadores não veem as conversas individuais.',
        'Correto. A afirmação é falsa: os criadores não veem as conversas individuais, mas os usuários podem extrair as instruções e os arquivos do assistente.',
    ]),
    'items.12.items.0.title': 'Revise as suas instruções e arquivos',
    'items.12.items.0.description': p('Antes de compartilhar um assistente com a equipe, passe as instruções e a lista de arquivos por esta revisão.'),
    'items.12.items.1.title': 'Pronto para compartilhar',
    'items.12.items.1.description': p('Só ficam no assistente itens que poderiam ser publicados sem dano. Se quiser, use o prompt abaixo como segunda opinião.'),
    'items.12.items.2.description': p('Reúna as instruções e os arquivos que pretende usar.'),
    'items.12.items.3.description': p('Marque todo item que seja dado pessoal, segredo, senha, código interno ou informação sigilosa.'),
    'items.12.items.4.description': p('Para cada item marcado, reescreva (generalizando ou trocando por um marcador, como [TELEFONE]) ou retire.'),
    'items.13.items.0.paragraph': prompt('peça uma segunda opinião sobre o que você pretende pôr no assistente:', 'Revise as instruções e a lista de arquivos abaixo, que vou usar num assistente do ChatGPT compartilhado com a equipe. Aponte, em tabela, todo item que seja dado pessoal, segredo, senha, código interno ou informação sigilosa, e proponha como reescrevê-lo ou retirá-lo.<br><br>Instruções: [cole aqui]<br>Arquivos: [liste aqui]'),
    'items.15.items.0.paragraph': p('Com as regras de segurança definidas, a próxima lição cria o assistente, como Projeto ou como plugin, e o submete ao teste de cinco perguntas.'),
}

# ---------------------------------------------------------------- L05 Módulo 4
M[5] = {
    'items.0.items.0.heading': 'Criar, testar e compartilhar',
    'items.0.items.0.paragraph': p('Com as regras de segurança do Módulo 3 definidas, o planejamento vira assistente. Na rota gratuita, ele é um Projeto; na rota paga, um plugin com habilidade. Nas duas, o que separa um assistente confiável de um assistente apenas plausível é o mesmo teste de comportamento.'),
    'items.1.items.0.paragraph': OBJ,
    'items.3.items.0.title': 'Rota gratuita: o Projeto',
    'items.3.items.0.description': p('Na rota gratuita, o assistente é um Projeto. Cria-se o projeto e, em seguida, as instruções e as fontes.'),
    'items.3.items.1.title': 'Projeto pronto',
    'items.3.items.1.description': p('As conversas abertas dentro do projeto obedecem a essas instruções e consultam essas fontes.'),
    'items.3.items.2.description': p('Passe o cursor sobre <strong>Projetos</strong> na barra lateral e selecione o sinal de adição. Dê nome, ícone e cor e confirme em <strong>Criar projeto</strong>.'),
    'items.3.items.3.description': p('Insira as instruções pelo caminho <strong>Projeto &gt; ••• &gt; Configurações do projeto &gt; Instruções</strong>.'),
    'items.3.items.4.description': p('Adicione os arquivos à área de fontes do projeto.'),
    'items.4.items.0.heading': 'Rota paga: o plugin',
    'items.4.items.0.paragraph': p('Na rota paga, o assistente é um plugin, criado numa conversa com o Criador de plugins (Plugin Creator). Abra cada etapa:'),
    'items.5.items.0.description': p('Instale o Criador de plugins pelo diretório de plugins. Também é possível usar <strong>Plugins &gt; Adicionar (+)</strong>, que abre uma conversa com o criador.'),
    'items.5.items.1.description': p('Escreva <strong>@plugin-creator</strong>, seguido da descrição do que você deseja. Arquivos de referência podem ser anexados à conversa.'),
    'items.5.items.2.title': 'Conectar os apps e usar',
    'items.5.items.2.description': p('Conecte os apps solicitados; plugins locais instalam-se automaticamente. Depois, o ChatGPT aciona o plugin quando o pedido é relevante, ou você o chama por <strong>@nome</strong>.'),
    'items.5.items.3.description': p('Pelo editor visual, no caminho <strong>Plugins &gt; [plugin] &gt; ••• &gt; Editar &gt; Salvar e publicar</strong>, que exige o app para desktop na versão 26.1117.10607 ou posterior. Ou pela conversa, em <strong>••• &gt; Editar com o ChatGPT</strong>.'),
    'items.6.items.0.heading': 'As duas rotas lado a lado',
    'items.6.items.0.paragraph': p('Compare nas abas:'),
    'items.7.items.0.description': d('Disponível em todos os planos. Instruções em <strong>Configurações do projeto</strong> e arquivos na área de fontes; vale para as conversas abertas dentro do projeto.', 'É a rota de quem está no Free, e também a indicada para trabalho contínuo sobre um tema.'),
    'items.7.items.1.description': d('Criado com o Criador de plugins nos planos Go, Plus e Pro (e em espaços Business e Enterprise habilitados). Reúne habilidade, arquivos de referência e apps, e é acionado em qualquer conversa quando o pedido combina com a descrição.', 'Nasce privado. As regras de compartilhamento estão nos cartões mais abaixo.'),
    'items.7.items.2.description': d('O editor visual exige o app para desktop atualizado; a edição pela conversa funciona em qualquer lugar.', 'Depois de cada edição, repita o teste de cinco perguntas num chat novo.'),
    'items.8.items.0.title': 'O teste de cinco perguntas',
    'items.8.items.0.description': p('A ajuda oficial recomenda comparar prompts conhecidos e pelo menos um caso difícil. Neste curso, o teste padrão tem cinco perguntas: três cuja resposta está no documento e duas cuja resposta não está. Faça-o sempre num chat novo.'),
    'items.8.items.1.title': 'Registre e corrija',
    'items.8.items.1.description': p('Anote cada falha (inventou, não acionou, não citou) e corrija a instrução, a descrição ou o arquivo. Depois de corrigir, repita o teste num chat novo.'),
    'items.8.items.2.title': 'Abra um chat novo',
    'items.8.items.2.description': p('Conversas anteriores influenciam as respostas. Comece do zero.'),
    'items.8.items.3.title': 'Três perguntas com resposta no documento',
    'items.8.items.3.description': p('Verifique se o assistente usa o material de referência e produz o formato pedido.'),
    'items.8.items.4.title': 'Duas perguntas sem resposta no documento',
    'items.8.items.4.description': p('Elas verificam a regra de recusa plantada no Módulo 2: o assistente deve dizer que não encontrou e indicar o canal.'),
    'items.8.items.5.title': 'A descrição funciona como gatilho?',
    'items.8.items.5.description': p('Na rota paga, faça o pedido sem mencionar o plugin. Veja se o ChatGPT seleciona a habilidade certa e se as integrações necessárias estão disponíveis.'),
    'items.9.items.0.title': 'No teste, o assistente da prefeitura informou o valor da taxa do lixo, que não está na Carta de Serviços. Qual correção resolve o problema?',
    'items.9.items.0.answers.1.title': 'Incluir nas instruções a regra de recusa: se não estiver no arquivo, dizer que não encontrou e indicar o canal',
    **kc(9, [
        'Não. Mais arquivos não ensinam o assistente a parar quando a informação falta; ele continuaria inventando o que não estiver neles.',
        'Correto. Sem regra de recusa, o assistente preenche a lacuna com algo plausível. Depois da correção, repita o teste num chat novo.',
        'Não. A versão do app afeta o editor visual, não o conteúdo das respostas.',
        'Não. Compartilhar não muda o comportamento; espalharia o erro para mais pessoas.',
    ]),
    'items.10.items.0.heading': 'Quem pode compartilhar o quê',
    'items.10.items.0.paragraph': p('Vire cada cartão:'),
    'items.11.items.0.front.description': '<strong>Ao nascer</strong>',
    'items.11.items.0.back.description': p('Todo plugin nasce privado: só quem criou usa.'),
    'items.11.items.1.front.description': '<strong>Compartilhar com o espaço de trabalho</strong>',
    'items.11.items.1.back.description': p('Pelo caminho <strong>••• &gt; Compartilhar plugin</strong>. É recurso do Business e do Enterprise e, na tabela de preços, do Pro.'),
    'items.11.items.2.front.description': '<strong>Plano gratuito</strong>',
    'items.11.items.2.back.description': p('Não cria nem compartilha plugins: o assistente segue a rota Projeto.'),
    'items.11.items.3.back.description': p('Contas pessoais e Pro não compartilham por convite ou link um plugin hospedado no ChatGPT Sites.'),
    'items.11.items.4.back.description': p('A loja de GPTs não recebe novos GPTs.'),
    'items.12.items.0.paragraph': prompt('na rota paga, crie o plugin numa conversa com o criador:', '@plugin-creator Crie um plugin chamado [nome]. Adicione uma habilidade que seja usada quando [situação de gatilho]. Ela deve [procedimento em 3 passos] usando só o arquivo anexado. Se a resposta não estiver no arquivo, diga que não encontrou e indique [canal]. Entregue a resposta em [formato].'),
}

# ---------------------------------------------------------------- L06 Módulo 5
M[6] = {
    'items.0.items.0.heading': 'Ferramentas nativas: o que o ChatGPT já traz',
    'items.0.items.0.paragraph': p('Com o assistente criado e testado, o foco passa para as ferramentas que ele e você podem acionar. As <strong>ferramentas nativas</strong> são recursos do próprio ChatGPT, disponíveis com ou sem assistente personalizado. A maior parte é acionada pelo menu <strong>+</strong> do campo de mensagem.'),
    'items.1.items.0.paragraph': OBJ,
    **objetivos([
        'Localizar cada ferramenta nativa e seus limites no plano gratuito.',
        'Distinguir busca na web de pesquisa aprofundada.',
        'Reconhecer as mudanças de nome e de disponibilidade ocorridas em 2026.',
        'Encadear ferramentas numa tarefa de várias etapas.',
    ]),
    'items.3.items.0.heading': 'Onde fica cada ferramenta',
    'items.3.items.0.paragraph': p('Vire cada cartão para ver o caminho e o que a ferramenta faz:'),
    'items.4.items.0.back.description': p('<strong>+ &gt; Pesquisa na web</strong> (ou <strong>@</strong>). Traz informação atual com citações, conferíveis em <strong>••• &gt; Ver fontes</strong>.'),
    'items.4.items.1.back.description': p('<strong>+ &gt; Pesquisa aprofundada</strong> ou <strong>/Deepresearch</strong>. Mostra antes um plano editável e entrega um relatório extenso com citações.'),
    'items.4.items.2.back.description': p('<strong>+ &gt; Adicionar fotos e arquivos</strong>. Lê planilhas e documentos e executa código Python.'),
    'items.4.items.3.back.description': p('Áreas editáveis que surgem na resposta, com os comandos Pedir alterações, Abrir editor, Copiar e Baixar (o antigo Canvas).'),
    'items.4.items.4.back.description': p('<strong>Agendadas &gt; Nova tarefa</strong>, ou pedido direto na conversa. Executa um pedido uma vez ou de forma recorrente.'),
    'items.4.items.5.back.description': p('<strong>Configurações &gt; Voz</strong>. A voz Live substitui os modos avançado e padrão.'),
    'items.5.items.0.heading': 'Limites e mudanças de 2026',
    'items.5.items.0.paragraph': p('Duas mudanças recentes exigem atenção, porque materiais antigos ainda usam os nomes anteriores: o Canvas e a voz. Abra cada ferramenta:'),
    'items.6.items.0.description': d('Disponível em todos os planos, inclusive sem login. Traz informação atual com citações.', 'Confira as fontes em <strong>••• &gt; Ver fontes</strong> antes de usar a informação.'),
    'items.6.items.1.description': d('Tem cota mensal, limitada nos planos Free e Go. Antes de pesquisar, apresenta um plano de pesquisa que você pode editar.', 'Entrega um relatório extenso com citações; reserve-a para perguntas que pedem muitas fontes.'),
    'items.6.items.2.description': d('Lê planilhas e documentos e executa blocos de código Python. Limitada no plano gratuito; áudio, apenas em planos pagos.', 'Confira se o arquivo foi lido corretamente antes de confiar no resultado.'),
    'items.6.items.3.title': 'Blocos de escrita (antigo Canvas)',
    'items.6.items.3.description': d('Na ajuda atual, o espaço de edição aparece como blocos de escrita e blocos de código: áreas editáveis que surgem na resposta. O nome Canvas ainda convive com o novo em alguns artigos.', 'Disponível no plano gratuito.'),
    'items.6.items.4.description': d('Limites de tarefas ativas: 3 no Free e no Go, 5 no Plus e 15 no Pro, com a divergência do Módulo 0 sobre o Free. Não funcionam com voz nem com GPTs.', 'Uma tarefa criada num projeto não acessa os arquivos do projeto.'),
    'items.6.items.5.description': d('A voz Live substitui os modos avançado e padrão, descontinuados em 11/12/2026. Fica em <strong>Configurações &gt; Voz</strong>.', 'Não é possível aprovar ações por voz. Limitada no plano gratuito.'),
    'items.7.items.0.paragraph': p('As duas pesquisam na web, mas para perguntas de tamanhos diferentes. Compare nas abas:'),
    'items.8.items.0.description': d('Resposta rápida a um fato do dia: feriados, notícias, um dado público recente. Vem com citações.', 'Disponível em todos os planos, inclusive sem login.'),
    'items.8.items.1.description': d('Investigação que pede muitas fontes: primeiro um plano de pesquisa editável, depois um relatório extenso com citações.', 'Tem cota mensal, limitada no Free e no Go.'),
    'items.9.items.0.paragraph': p('Quem abre o link de uma tarefa compartilhada lê as instruções completas. O que se escreve numa tarefa deve ser tratado como público, tal como as instruções de um assistente (Módulo 3).'),
    'items.10.items.0.title': 'Um fluxo de quatro etapas',
    'items.10.items.0.description': p('O valor das ferramentas aparece na combinação. Confira cada etapa antes da seguinte, porque um erro inicial se propaga.'),
    'items.10.items.1.title': 'Cada etapa conferida',
    'items.10.items.1.description': p('Busca, análise, redação e repetição: quatro ferramentas, quatro conferências. No plano gratuito, a última etapa depende de as tarefas agendadas aparecerem na sua interface.'),
    'items.10.items.2.title': 'Busca',
    'items.10.items.2.description': p('Confirme um fato do dia, como os feriados do ano seguinte. Confira as fontes antes de seguir.'),
    'items.10.items.3.title': 'Análise de dados',
    'items.10.items.3.description': p('Cruze esse fato com uma planilha, por exemplo para contar os prazos que caem em feriado. Confira se o arquivo foi lido corretamente.'),
    'items.10.items.4.title': 'Bloco de escrita',
    'items.10.items.4.description': p('Produza o comunicado resultante e revise-o no próprio bloco.'),
    'items.10.items.5.title': 'Tarefa agendada',
    'items.10.items.5.description': p('Repita a verificação toda semana. Confira o limite de tarefas do seu plano.'),
    'items.11.items.0.title': 'Associação (6 min): confira o gabarito do módulo e marque todas as associações corretas entre a necessidade e a ferramenta.',
    'items.12.items.0.paragraph': prompt('peça um fluxo para uma tarefa sua:', 'Quero automatizar esta tarefa: [descreva]. Proponha um fluxo de até 4 etapas usando ferramentas nativas do ChatGPT (busca na web, pesquisa aprofundada, análise de dados, bloco de escrita, tarefa agendada). Para cada etapa, diga o que eu devo conferir antes de seguir para a próxima.'),
}

# ---------------------------------------------------------------- L07 Módulo 6
M[7] = {
    'items.0.items.0.heading': 'A ficha do assistente',
    'items.0.items.0.paragraph': p('Os Módulos 0 a 5 trataram das partes; aqui elas se juntam no planejamento completo de um assistente. O planejamento prévio evita os dois defeitos mais frequentes dos assistentes personalizados: o assistente que inventa e o assistente que expõe.'),
    'items.1.items.0.paragraph': OBJ,
    'items.3.items.0.paragraph': p('A ficha reúne, num único documento, cada decisão tratada no curso. Ela serve também como documentação: quando o assistente for revisado meses depois, ou quando outra pessoa assumir a tarefa, ela registra por que cada escolha foi feita.'),
    'items.4.items.0.heading': 'O que vai na ficha',
    'items.4.items.0.paragraph': p('Abra cada item para ver o que registrar e de qual módulo vem o critério:'),
    'items.5.items.0.description': d('Projeto (rota gratuita) ou plugin com habilidade (rota paga), conforme o plano da conta e a necessidade de trabalho (Módulos 0 e 1).', 'Trabalho contínuo sobre um tema pede Projeto; procedimento repetível pede habilidade.'),
    'items.5.items.1.description': d('Uma descrição de uma linha que diga quando acionar, três regras "Quando X → faça Y" e uma regra de recusa com canal (Módulo 2).', 'É a recusa que impede o assistente de inventar.'),
    'items.5.items.2.description': d('Um arquivo de referência sem dado pessoal, senha ou segredo (Módulo 3).', 'Lembre: o que está no assistente deve ser tratado como público.'),
    'items.5.items.3.description': d('Três perguntas com resposta no documento e duas sem (Módulo 4).', 'As duas últimas verificam a regra de recusa.'),
    'items.5.items.4.description': d('A ferramenta nativa que completa o fluxo: busca na web, análise de dados, bloco de escrita ou tarefa agendada (Módulo 5).', 'Justifique pela necessidade real do fluxo.'),
    'items.5.items.5.description': d('A opção "Melhorar o modelo para todo mundo" e o nível de permissão de cada app (Módulo 3).', 'Na dúvida, comece por "Perguntar sempre".'),
    'items.6.items.0.title': 'Atividade integradora (6 min + 4 min de autoavaliação)',
    'items.6.items.0.description': p('Preencha, para o seu contexto de trabalho, a ficha de um assistente de atendimento. Os sete itens estão nos passos a seguir e no formulário logo abaixo.'),
    'items.6.items.1.title': 'Autoavalie a ficha',
    'items.6.items.1.description': p('Com a ficha pronta, passe pelos seis critérios das abas abaixo e corrija o que não estiver atendido.'),
    'items.6.items.2.description': p('Projeto ou plugin com habilidade, e a rota (gratuita ou paga).'),
    'items.6.items.3.description': p('Uma frase que diga quando o assistente deve ser acionado.'),
    'items.6.items.4.description': p('Três regras "Quando X → faça Y" e uma regra de recusa com o canal humano.'),
    'items.6.items.5.description': p('O arquivo que o assistente vai consultar, sem dado pessoal, senha ou segredo.'),
    'items.6.items.6.description': p('Três perguntas com resposta no documento e duas sem resposta.'),
    'items.6.items.7.description': p('A ferramenta nativa que completa o fluxo, e por quê.'),
    'items.6.items.8.description': p('Como fica a opção de treinamento e qual o nível de permissão dos apps.'),
    'items.7.items.0.paragraph': p('Confira a sua ficha pelos seis critérios. Cada aba diz o que caracteriza o critério atendido e como corrigir:'),
    'items.8.items.0.description': d('O recipiente combina com o plano e com a necessidade.', 'Correção típica: trocar o plugin por um Projeto quando a conta for do plano gratuito, ou quando a necessidade for acompanhar um tema ao longo do tempo.'),
    'items.8.items.1.description': d('A descrição diz quando acionar, não o que o assistente contém.', 'Correção típica: trocar "Guia de estilo da empresa" por "Usar quando o usuário pedir revisão de comunicado, nota ou aviso".'),
    'items.8.items.2.description': d('Instruções afirmativas, com a regra de recusa e o canal.', 'Correção típica: trocar "não invente" por "quando a resposta não estiver no documento → diga que não encontrou e indique o 156".'),
    'items.8.items.3.description': d('Nenhum dado pessoal, senha ou segredo no arquivo.', 'Correção típica: trocar o dado por um marcador, como [TELEFONE], ou retirar o item.'),
    'items.8.items.4.description': d('Pelo menos duas perguntas cuja resposta não está no documento.', 'Correção típica: acrescentar as duas perguntas e repetir o teste num chat novo.'),
    'items.8.items.5.description': d('Pelo menos uma ferramenta nativa, com a razão de estar no fluxo.', 'Correção típica: dizer qual etapa do fluxo a ferramenta resolve.'),
    'items.9.items.0.title': 'Uma colega mostra a ficha do assistente dela. Qual destes itens NÃO é um critério da autoavaliação?',
    **kc(9, [
        'Não. Arquivo sem dados sensíveis é critério (Módulo 3).',
        'Não. As regras "Quando X → faça Y" fazem parte das instruções positivas com recusa (Módulo 2).',
        'Não. A descrição que diz quando acionar é critério (Módulo 2).',
        'Correto. A aparência não está entre os seis critérios; eles tratam do que o assistente faz, recusa e expõe.',
    ]),
    'items.10.items.0.paragraph': prompt('peça ao ChatGPT uma segunda avaliação da sua ficha:', 'Aqui está a ficha do assistente que planejei: [cole a ficha]. Avalie-a pelos seis critérios: recipiente coerente; descrição como gatilho; instruções positivas com recusa; ausência de dados sensíveis; teste com perguntas fora do documento; ferramenta nativa justificada. Para cada critério não atendido, proponha a correção.'),
    'items.11.items.0.paragraph': p('O curso preparou você para construir, no ChatGPT, um assistente que se apoia em documentos, recusa o que não sabe, não expõe o que não deve e se combina com as ferramentas nativas. Na prática: reveja as instruções a cada mudança de documento, repita o teste de cinco perguntas e confira de tempos em tempos a página de preços e a central de ajuda, que mudaram muito em 2026.', 'Para aprofundar: o Hands On deste assunto executa os mesmos passos com documentos fictícios e gabaritos; o curso Claude Skills apresenta o mesmo conceito de habilidade em outra plataforma; o curso MCP com ChatGPT trata da integração técnica por servidores MCP.'),
}

# ---------------------------------------------------------------- L08 Quiz
TF_V = {'0': 'Verdadeiro', '1': 'Falso'}
M[8] = {
    # 4: True/False (1 = True correta)
    'items.4.answers.0.title': 'Falso',
    'items.4.answers.0.feedback': 'Incorreto. A afirmação é verdadeira: em 09/12/2026, a página de preços e a central de ajuda divergiam sobre habilidades e tarefas agendadas no plano gratuito. Por isso a palavra final é da interface da sua conta.',
    'items.4.answers.1.title': 'Verdadeiro',
    'items.4.answers.1.feedback': 'Correto. As duas fontes divergiam sobre habilidades e tarefas agendadas; por isso a palavra final é da interface da sua conta.',
    'items.4.title': 'Em 09/12/2026, a página de preços e a central de ajuda da OpenAI divergiam sobre a disponibilidade de alguns recursos do ChatGPT.',
    # 8: recipiente e rota
    'items.8.answers.2.title': 'Escolher um Projeto na rota gratuita, porque o plano da conta não cria plugins e a necessidade é acompanhar um mesmo tema ao longo do tempo.',
    'items.8.answers.2.feedback': 'Correto. A justificativa liga o recipiente ao plano da conta (Módulo 0) e ao tipo de necessidade (Módulo 1).',
    'items.8.answers.3.feedback': 'Incorreto. É uma generalização: o recipiente depende do plano e da necessidade. No plano gratuito, nem é possível criar plugin.',
    # 9: projeto, plugin, habilidade
    'items.9.answers.0.title': 'Projetos reúnem conversas, arquivos e instruções de um tema; plugins empacotam habilidades e apps num fluxo reutilizável; habilidades guardam o procedimento carregado quando o pedido combina com a descrição.',
    'items.9.answers.0.feedback': 'Correto. Esta alternativa distingue a função de cada recipiente, como no Módulo 1.',
    'items.9.title': 'Ao planejar um assistente para uma equipe, qual opção representa melhor a diferença entre projetos, plugins e habilidades no ChatGPT?',
    # 13: True/False (0 = True correta)
    'items.13.answers.0.title': 'Verdadeiro',
    'items.13.answers.0.feedback': 'Correto. A descontinuação padrão ocorre em 11/12/2026, e o substituto oficial é o plugin, com a habilidade como peça central. O Projeto segue como alternativa em todos os planos.',
    'items.13.answers.1.title': 'Falso',
    'items.13.answers.1.feedback': 'Incorreto. A afirmação é verdadeira: os GPTs são descontinuados em 11/12/2026, e o plugin com habilidade é o substituto oficial.',
    'items.13.title': 'Os GPTs personalizados estão sendo descontinuados, e o substituto oficial indicado pela OpenAI é o plugin, que tem a habilidade como peça central.',
    # 18: lacuna
    'items.18.title': 'A escolha entre a rota gratuita (Projeto) e a rota paga (plugin com habilidade) depende do plano da conta e das __________ de trabalho que o assistente vai atender.',
    # 21: True/False (1 = True correta)
    'items.21.answers.0.title': 'Falso',
    'items.21.answers.0.feedback': 'Incorreto. A afirmação é verdadeira: segundo a central de ajuda, uma tarefa agendada criada num projeto não acessa os arquivos do projeto.',
    'items.21.answers.1.title': 'Verdadeiro',
    'items.21.answers.1.feedback': 'Correto. Uma tarefa criada num projeto não acessa os arquivos do projeto. Tarefas também não funcionam com voz nem com GPTs.',
    'items.21.title': 'Uma tarefa agendada criada dentro de um projeto não acessa os arquivos desse projeto.',
    # 22: lacuna (opção correta)
    'items.22.title': 'Para impedir que suas conversas sejam usadas para treinamento, abra Configurações > Controles de dados e desative a opção __________.',
}

if __name__ == '__main__':
    pasta = AQUI / 'essentials' / 'revisao_textos'
    pasta.mkdir(parents=True, exist_ok=True)
    total = 0
    for n, mapa in M.items():
        (pasta / f'L{n:02d}.json').write_text(json.dumps(mapa, ensure_ascii=False, indent=1), encoding='utf-8')
        total += len(mapa)
    print('mapas essentials:', total, 'campos')
