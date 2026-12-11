# Plano de Aula — GPTs e Ferramentas do ChatGPT (Essentials)

> *» IA: Cover — título verbatim; não traduzir "ChatGPT", "GPT", "Plugins", "Plugin Creator", "@plugin-creator", "skill-creator" nem opções de interface.*

## Identificação

> *» IA: Table — verbatim.*

| Campo | Definição |
|---|---|
| Curso | GPTs e Ferramentas do ChatGPT (Essentials) |
| Natureza | Autoinstrucional, introdutório e prático |
| Carga horária | 124 minutos |
| Público-alvo | Usuários frequentes do ChatGPT, de escritórios e departamentos jurídicos, do setor público, de negócios e de comunicação (trilhas Personalização; Agentes e assistentes jurídicos; Fluxos, atendimento e transparência; Automação, atendimento e agentes no negócio; Automação e assistentes de conteúdo) |
| Pré-requisitos | Uso do ChatGPT no dia a dia: conversar, anexar arquivos e usar projetos (ChatGPT Chat - Essentials e Hands On). Nenhum conhecimento de programação |
| Recursos necessários | Computador com internet e conta ChatGPT. O plano gratuito permite Projetos e as ferramentas nativas em modo limitado. Criar plugins e agendar tarefas exige plano Go, Plus ou Pro (ou espaço de trabalho Business ou Enterprise habilitado pelo administrador) |

### Objetivo Geral

> *» IA: Text — verbatim.*

O curso tem por finalidade capacitar o participante a montar, no ChatGPT, um assistente personalizado — instruções, arquivos de referência e, quando o plano permite, integração com serviços externos —, a testá-lo contra invenções, a protegê-lo contra vazamentos e a combiná-lo com as ferramentas nativas da plataforma. Como produto final, o participante elabora a ficha de um assistente de atendimento pronta para ser criada como Projeto ou como plugin com habilidade.

### Competências a Desenvolver

> *» IA: List — verbatim, sem acréscimos.*

Concluído o curso, o participante deverá demonstrar capacidade de:

1. Verificar o que o próprio plano permite e escolher a rota de trabalho adequada.
2. Distinguir GPT personalizado, Projeto, plugin, habilidade e app, e explicar a migração dos GPTs.
3. Redigir instruções testáveis, descrições de habilidade e regras de recusa, com arquivos de referência adequados.
4. Decidir o que pode constar de um assistente e configurar treinamento e permissões.
5. Criar, editar, testar e compartilhar um Projeto ou um plugin.
6. Selecionar e encadear as ferramentas nativas do ChatGPT para uma tarefa.

### Estrutura e Sequência dos Módulos

> *» IA: Text — verbatim.*

Os módulos seguem a ordem de construção de um assistente: verificar o ambiente, conhecer os recipientes disponíveis, redigir o que o assistente fará, proteger antes de criar, criar e testar e, por fim, combinar o assistente com as demais ferramentas. Cada módulo pressupõe o anterior.

> *» IA: Table — verbatim.*

| Módulo | Título | Referência | Tempo |
|---|---|---|---|
| 0 | Preparação e Verificação Inicial | chatgpt.com/pt-BR/pricing (09/12/2026); ajuda "Skills no ChatGPT" e "Tarefas agendadas no ChatGPT" | 13 min |
| 1 | Do GPT ao Plugin | Ajuda "Perguntas frequentes sobre a descontinuação e migração de GPTs personalizados", "Plugins no ChatGPT", "Projetos no ChatGPT" | 21 min |
| 2 | Instruções e Arquivos de Referência | Ajuda "Criando e editando GPTs"; developers.openai.com "Skills" | 21 min |
| 3 | Segurança e Privacidade antes de Criar | arXiv 2311.11538 e 2512.00136; ajuda "Controles de dados" e "Gerenciar permissões de apps" | 21 min |
| 4 | Criar, Testar e Compartilhar | Ajuda "Plugins no ChatGPT", "Projetos no ChatGPT", "Como hospedar um plugin com o ChatGPT Sites" | 22 min |
| 5 | Ferramentas Nativas do ChatGPT | Ajuda de busca, pesquisa aprofundada, arquivos, imagens, blocos de escrita, tarefas agendadas e voz | 16 min |
| 6 | Síntese e Aplicação Integrada | Módulos 0 a 5 | 10 min |

> *» IA: Statement — preservar o emoji.*

> 🧭 A OpenAI descontinua os GPTs personalizados em 11/12/2026. Contas pessoais já não criam nem publicam GPTs. Este curso ensina o que os substitui — Projeto, plugin e habilidade — e trata o GPT apenas como história e como migração. Os caminhos de menu vêm da central de ajuda em português; recomenda-se conferi-los na própria interface, que muda com frequência.

---

# Módulo 0 — Preparação e Verificação Inicial

> *» IA: ▼▼▼ INÍCIO DA LIÇÃO — "Módulo 0" — todo o conteúdo até o ▲▲▲ FIM correspondente é UMA única lição no Rise; não dividir nem fundir, mesmo que haja títulos dentro de exemplos de código. ▼▼▼*

> *» IA: Statement — nota de encadeamento; verbatim.*

> Ponto de partida do curso: antes de construir qualquer assistente, verifica-se o que o plano contratado permite e qual rota de trabalho se aplica.

### Objetivos de Aprendizagem

> *» IA: List — verbatim, sem acréscimos.*

Ao final deste módulo, o participante deverá ser capaz de:

1. Identificar, na tabela oficial de planos, os recursos de personalização disponíveis em cada plano.
2. Reconhecer as divergências entre a página de preços e a central de ajuda.
3. Escolher entre a rota gratuita e a rota paga do curso.
4. Localizar `Projetos` e `Plugins` na barra lateral.

### Texto Descritivo

> *» IA: Text — pode dividir em blocos menores; não resumir; preservar os breadcrumbs.*

No ChatGPT, a personalização de um assistente depende do plano contratado. Em 09/12/2026, a tabela "Compare os recursos dos planos" da página de preços em português apresentava a seguinte situação:

- **Projetos:** disponíveis em todos os planos.
- **Plugins:** todos os planos podem descobrir e usar; criar e compartilhar é dos planos Go, Plus e Pro.
- **Tarefas agendadas:** marcadas como indisponíveis no plano gratuito.
- **Pesquisa aprofundada, análise de dados e geração de imagens:** limitadas no plano gratuito.

Os valores em dinheiro não constavam do texto da página. A pesquisa da equipe registrou, em novembro de 2026, US$ 8 para o Go, US$ 20 para o Plus e a partir de US$ 100 para o Pro, por mês.

> *» IA: Table — verbatim.*

| Recurso (página de preços, 09/12/2026) | Free | Go | Plus | Pro |
|---|---|---|---|---|
| Projetos | Sim | Sim | Sim | Sim |
| Descobrir e usar plugins | Sim | Sim | Sim | Sim |
| Criar e compartilhar plugins | Não | Sim | Sim | Sim |
| Tarefas agendadas | Não | Sim | Sim | Sim |
| Pesquisa aprofundada | Limitado | Limitado | Sim | Sim |

> *» IA: Text — não resumir.*

Cumpre registrar duas divergências entre fontes oficiais, ambas da mesma data:

1. **Habilidades.** A página de preços indica habilidades nos planos Free, Go e Plus. O artigo de ajuda "Skills no ChatGPT" afirma que elas estão disponíveis para "usuários qualificados do ChatGPT Business, Enterprise, Healthcare e Edu".
2. **Tarefas agendadas.** A tabela de preços nega o recurso ao plano gratuito. O artigo de ajuda fixa o limite de tarefas ativas em "3 para Free e Go".

Diante de informações conflitantes, recomenda-se confiar no que a própria interface oferece ao usuário e tratar as duas fontes como indicativas.

Em razão dessas diferenças, o curso adota duas rotas equivalentes:

- **Rota gratuita:** o assistente é construído como Projeto e combinado com as ferramentas nativas disponíveis.
- **Rota paga (Go ou superior):** o assistente é construído como plugin com habilidade, e a repetição é feita por tarefa agendada.

Os conceitos são os mesmos nas duas rotas; muda apenas o recipiente. Convém ainda reservar uma conversa de teste e utilizar exclusivamente os documentos fictícios do curso, sem dados de clientes, cidadãos ou processos reais.

### Exercício Prático

> *» IA: Process — preservar os breadcrumbs; critério → Statement.*

**Verificação do ambiente (6 min)**

1. Abrir o ChatGPT na web e localizar, na barra lateral, os itens `Projetos` e `Plugins`.
2. Abrir `chatgpt.com/pt-BR/pricing` e localizar a linha "Crie e compartilhe plugins".
3. Anotar o plano da conta e a rota correspondente (gratuita ou paga).

> *» IA: Statement — preservar o emoji.*

> 🏁 Ponto de controle: os dois itens localizados na barra lateral; o plano e a rota anotados.

### Mão na massa

> *» IA: Statement — conteúdo verbatim; preservar as aspas triplas.*

"""
Estou no plano [Free/Go/Plus/Pro] do ChatGPT. Liste, em tabela, quais destes recursos aparecem para mim agora: Projetos, Plugins (criar), Habilidades, Tarefas agendadas, Pesquisa aprofundada. Para cada um, diga onde o encontro na interface. Se não tiver certeza, diga "conferir na interface".
"""

> *» IA: ▲▲▲ FIM DA LIÇÃO — "Módulo 0" — encerre esta lição aqui; o que vier a seguir é outra lição. ▲▲▲*

---

# Módulo 1 — Do GPT ao Plugin: o Mapa dos Assistentes Personalizados

> *» IA: ▼▼▼ INÍCIO DA LIÇÃO — "Módulo 1" — todo o conteúdo até o ▲▲▲ FIM correspondente é UMA única lição no Rise; não dividir nem fundir, mesmo que haja títulos dentro de exemplos de código. ▼▼▼*

> *» IA: Statement — nota de encadeamento; verbatim.*

> Pressupõe a rota escolhida no Módulo 0; o foco passa do plano para os recipientes em que um assistente pode ser construído.

### Objetivos de Aprendizagem

> *» IA: List — verbatim, sem acréscimos.*

Ao final deste módulo, o participante deverá ser capaz de:

1. Explicar o que é um GPT personalizado e por que ele está sendo descontinuado.
2. Distinguir Projeto, plugin, habilidade e app.
3. Descrever o que migra e o que não migra de um GPT para um plugin.
4. Escolher o recipiente adequado para uma necessidade de trabalho.

### Texto Descritivo

> *» IA: Text — pode dividir em blocos menores; não resumir; preservar os breadcrumbs.*

Um **GPT personalizado** é, segundo a OpenAI, uma versão do ChatGPT "configurada para uma finalidade específica", que combina instruções, conhecimento (arquivos) e recursos selecionados. Por cerca de três anos, foi a forma mais conhecida de criar um assistente próprio. Esse ciclo se encerra:

- contas pessoais (Free, Go, Plus e Pro) já não criam nem publicam GPTs;
- a criação em espaços Enterprise terminou em 26/10/2026;
- a descontinuação padrão ocorre em 11/12/2026;
- espaços FedRAMP e adiamentos aprovados vão até 28/02/2027.

Na data aplicável, os GPTs e suas páginas deixam de ser acessíveis.

O substituto oficial é o **plugin**: um pacote que reúne o necessário para uma tarefa. Ele pode conter quatro tipos de peça:

- **habilidades** — instruções reutilizáveis;
- **apps** — conexões com serviços externos, como Google Drive ou Slack;
- **modelos de app** — configurações para administradores;
- **extensões** — telas interativas, formulários e edição de arquivos.

A **habilidade** (em inglês, skill) é a peça central. Trata-se de um conjunto de instruções, com exemplos e, opcionalmente, scripts, que o ChatGPT carrega quando o pedido do usuário combina com a descrição da habilidade, ou quando é chamada diretamente. Por analogia, o plugin equivale a uma caixa de ferramentas montada para um serviço: a habilidade é o manual de procedimento, os apps são as chaves de acesso e as extensões são os acessórios.

> *» IA: Table — verbatim.*

| Recipiente | O que é | Quem cria | Quando usar |
|---|---|---|---|
| GPT personalizado | Versão do ChatGPT com instruções, conhecimento e recursos | Nenhuma conta pessoal; descontinuado em 11/12/2026 | Apenas para migrar o que já existe |
| Projeto | Chats, arquivos e instruções num só lugar | Todos os planos | Trabalho contínuo sobre o mesmo tema |
| Plugin | Pacote com habilidades, apps e extensões | Go, Plus, Pro; Business e Enterprise conforme o administrador | Fluxo reutilizável acionado quando relevante ou por `@` |
| Habilidade | Instruções carregadas quando o pedido combina com a descrição | Dentro do plugin | Procedimento repetível |
| App | Conexão com serviço externo | Instalado do diretório | Quando o assistente precisa de dados de fora |

> *» IA: Text — não resumir; preservar os breadcrumbs.*

O **Projeto** permanece como alternativa disponível em todos os planos. Ele reúne conversas, arquivos e instruções relacionados, e as instruções do projeto "têm prioridade sobre suas instruções personalizadas globais". A própria OpenAI o indica para quem usava um GPT em atividades contínuas, como redação, pesquisa ou planejamento.

Quem já possui GPTs pode migrá-los pelo caminho `ChatGPT > Meus GPTs > Migrar para plugin`. Na migração:

- as instruções tornam-se uma habilidade;
- os arquivos de conhecimento tornam-se arquivos de referência;
- os apps conectados passam a apps do plugin;
- a migração usa a última versão publicada, e rascunhos não são transferidos;
- o plugin nasce privado, e o GPT original torna-se somente leitura.

Não são transferidos:

- as **ações personalizadas** (Actions) — ligações a APIs externas definidas por especificação técnica;
- o modelo selecionado;
- as configurações de compartilhamento.

Registra-se, por fim, um conceito que será retomado nos Módulos 2 e 4: na habilidade, a **descrição** funciona como gatilho. É por ela que o ChatGPT decide quando carregar o procedimento.

> *» IA: Statement — preservar o emoji.*

> 🤓 Convergência de mercado: o Google anunciou que os Gems deixam de existir nas contas pessoais a partir de novembro de 2026 e serão migrados para "habilidades"; a Anthropic publicou o formato de skills do Claude como padrão aberto (agentskills.io). Os três fornecedores convergem para o mesmo conceito.

### Exercício Prático

> *» IA: Process — verbatim; gabarito → Statement.*

**Escolha do recipiente (6 min)**

Classificar cada necessidade em Projeto, Plugin com habilidade ou App:

1. Acompanhar por três meses a redação de um parecer, com os arquivos do caso.
2. Aplicar sempre o mesmo checklist de revisão de comunicados.
3. Ler planilhas que estão no Google Drive.
4. Organizar a campanha de lançamento de um produto.
5. Responder dúvidas com base na Carta de Serviços, em qualquer conversa.
6. Buscar mensagens no Slack.
7. Padronizar a triagem de consultas jurídicas.
8. Planejar a mudança de escritório.

> *» IA: Statement — verbatim.*

**Gabarito:**

- Projeto: 1, 4 e 8 (trabalho contínuo sobre um tema).
- Plugin com habilidade: 2, 5 e 7 (procedimento repetível).
- App: 3 e 6 (dados de serviço externo).

### Mão na massa

> *» IA: Statement — conteúdo verbatim; preservar as aspas triplas.*

"""
Tenho estas tarefas recorrentes no trabalho: [liste 3 a 5]. Para cada uma, diga se ela cabe melhor num Projeto do ChatGPT, numa habilidade dentro de um plugin ou num app conectado, e justifique em uma frase. Não recomende GPT personalizado, que está sendo descontinuado.
"""

> *» IA: ▲▲▲ FIM DA LIÇÃO — "Módulo 1" — encerre esta lição aqui; o que vier a seguir é outra lição. ▲▲▲*

---

# Módulo 2 — Instruções e Arquivos de Referência

> *» IA: ▼▼▼ INÍCIO DA LIÇÃO — "Módulo 2" — todo o conteúdo até o ▲▲▲ FIM correspondente é UMA única lição no Rise; não dividir nem fundir, mesmo que haja títulos dentro de exemplos de código. ▼▼▼*

> *» IA: Statement — nota de encadeamento; verbatim.*

> Pressupõe a distinção entre recipientes do Módulo 1; o foco passa do recipiente para o conteúdo que o assistente recebe.

### Objetivos de Aprendizagem

> *» IA: List — verbatim, sem acréscimos.*

Ao final deste módulo, o participante deverá ser capaz de:

1. Aplicar as boas práticas oficiais de redação de instruções.
2. Distinguir a descrição de uma habilidade do corpo de suas instruções.
3. Redigir uma regra de recusa para perguntas fora do documento.
4. Selecionar arquivos de referência adequados.

### Texto Descritivo

> *» IA: Text — pode dividir em blocos menores; não resumir.*

As **instruções** determinam o comportamento do assistente; os **arquivos de referência** fornecem o material que ele consulta. A central de ajuda da OpenAI publicou boas práticas que valem para GPTs, habilidades e projetos:

- Adotar estrutura de etapas explícita, no formato "Quando X acontecer → faça Y", com delimitadores claros entre as seções.
- Preferir instruções positivas e concretas ("Faça X") a longas listas de proibições.
- Incluir exemplos breves de saídas aceitáveis e inaceitáveis.
- Usar títulos e listas para distinguir prioridades.
- Antes de acrescentar ferramentas, refinar as instruções e acrescentar exemplos.

Na habilidade, a redação divide-se em duas partes, e a confusão entre elas é a causa mais comum de habilidades que não são acionadas. A documentação para desenvolvedores orienta escrever a **descrição** "em torno do objetivo do usuário e das condições que devem acionar o fluxo", deixando etapas e requisitos de saída para o corpo das instruções. Em síntese:

- a descrição responde à pergunta "quando usar";
- o corpo responde à pergunta "como fazer".

Uma descrição como "Guia de estilo da empresa" informa o conteúdo, mas não o momento. Uma descrição como "Usar quando o usuário pedir revisão de comunicado, nota ou aviso" informa o gatilho.

Os **arquivos de referência** correspondem ao antigo "Conhecimento" dos GPTs. A recomendação oficial é usá-los "para materiais de referência, não para regras ou comportamento", preferir arquivos claros e centrados em texto e, quando se desejar que o assistente cite o conteúdo, dizê-lo expressamente nas instruções. Imagens incluídas em arquivos podem não ser interpretadas de forma confiável. Nos GPTs, o limite era de até 20 arquivos, de até 512 MB cada.

> *» IA: Table — verbatim.*

| Elemento | Função | Exemplo |
|---|---|---|
| Descrição (habilidade) | Gatilho: quando usar | "Usar quando o usuário pedir revisão de comunicado" |
| Instruções | Procedimento: como fazer | "Quando receber um texto → aplique as regras 1 a 4 na ordem" |
| Regra de recusa | Limite: o que fazer fora do documento | "Se a resposta não estiver na carta, diga que não encontrou e indique o 156" |
| Arquivo de referência | Material consultado | Carta de Serviços, guia de estilo, tabela de prazos |

> *» IA: Text — não resumir.*

A **regra de recusa** merece destaque. Um assistente de atendimento sem instrução para o caso de informação ausente tende a preencher a lacuna com conteúdo plausível, porém inventado. Recomenda-se, por isso, que toda instrução de atendimento diga expressamente o que fazer quando a resposta não constar do documento: declarar que não encontrou e indicar o canal humano.

### Exercício Prático

> *» IA: Process — verbatim; critério → Statement.*

**Reescrita de instrução (6 min)**

1. Considerar a instrução: "Não seja longo, não invente, não use jargão."
2. Reescrevê-la no formato positivo, com ao menos uma regra "Quando X → faça Y".
3. Acrescentar uma regra de recusa com canal indicado.

> *» IA: Statement — verbatim.*

**Critério de êxito:**

- todas as frases afirmativas;
- uma etapa por linha;
- limite de tamanho mensurável (por exemplo, "até 5 frases");
- recusa com canal indicado.

**Exemplo de resposta:** "Responda em até 5 frases. Use palavras do dia a dia e explique siglas. Quando a resposta estiver no documento → cite a seção. Quando não estiver → diga que não encontrou e indique o telefone 156."

### Mão na massa

> *» IA: Statement — conteúdo verbatim; preservar as aspas triplas.*

"""
Reescreva as instruções abaixo para um assistente do ChatGPT seguindo estas regras: frases positivas; formato "Quando [situação] → [ação]"; uma regra por linha; limite de tamanho mensurável; regra de recusa com canal humano. Depois, escreva uma descrição de uma linha que diga QUANDO o assistente deve ser usado.

Instruções atuais: [cole aqui]
"""

> *» IA: ▲▲▲ FIM DA LIÇÃO — "Módulo 2" — encerre esta lição aqui; o que vier a seguir é outra lição. ▲▲▲*

---

# Módulo 3 — Segurança e Privacidade antes de Criar

> *» IA: ▼▼▼ INÍCIO DA LIÇÃO — "Módulo 3" — todo o conteúdo até o ▲▲▲ FIM correspondente é UMA única lição no Rise; não dividir nem fundir, mesmo que haja títulos dentro de exemplos de código. ▼▼▼*

> *» IA: Statement — nota de encadeamento; verbatim.*

> Pressupõe a redação de instruções e a escolha de arquivos do Módulo 2; o foco passa do que o assistente sabe para o que ele pode expor.

### Objetivos de Aprendizagem

> *» IA: List — verbatim, sem acréscimos.*

Ao final deste módulo, o participante deverá ser capaz de:

1. Explicar, com base em estudos independentes, por que instruções e arquivos de um assistente devem ser tratados como públicos.
2. Localizar e configurar a opção de uso das conversas para treinamento.
3. Distinguir os níveis de permissão de apps.
4. Decidir o que pode e o que não pode constar de um assistente.

### Texto Descritivo

> *» IA: Text — pode dividir em blocos menores; não resumir; preservar os breadcrumbs.*

O primeiro risco de um assistente personalizado é o **vazamento** do que foi configurado nele. Em 2023, o estudo de Yu e colaboradores (arXiv 2311.11538) testou mais de 200 GPTs e obteve dois resultados:

- extração do prompt de sistema — as instruções — em 97,2% dos casos;
- vazamento dos arquivos em 100% dos casos.

Um estudo posterior (arXiv 2512.00136) chegou a números semelhantes nos GPTs mais populares:

- vazamento de instruções acima de 80%;
- vazamento de arquivos de conhecimento em 100%.

Depreende-se uma regra prática: **instruções e arquivos de referência de um assistente compartilhado devem ser tratados como públicos.** Não devem conter dados pessoais protegidos pela Lei Geral de Proteção de Dados (LGPD), segredos de clientes, senhas ou códigos internos.

O segundo risco é o **uso das conversas para treinamento** de modelos. Nos planos para consumidores — Free, Go, Plus e Pro —, os dados podem ser usados para treinamento, a menos que o usuário desative a opção pelo caminho `ChatGPT > Configurações > Controles de dados > Melhorar o modelo para todo mundo`. O modo voz possui controle separado. Nos planos Business, Enterprise e Edu, os dados não são usados para treinamento por padrão. Em planos empresariais, os dados compartilhados com uma habilidade também não aprimoram os modelos, por padrão.

O terceiro risco diz respeito aos **apps** incluídos num plugin. A ajuda é clara: um plugin "não pode usar um app para acessar conteúdo além das permissões concedidas à conexão desse app". Ainda assim, cada app solicita um nível de permissão para executar ações:

- **Perguntar sempre:** pede aprovação antes de cada ação.
- **Permitir ações de leitura.**
- **Permitir ações de baixo risco.**
- **Permitir todas as ferramentas:** a própria OpenAI adverte que "essa opção envolve um risco elevado".

Habilidades enviadas por terceiros podem conter código; recomenda-se revisá-las e confiar na fonte antes de instalá-las.

> *» IA: Table — verbatim.*

| Pode constar do assistente | Não pode constar |
|---|---|
| Documentos públicos (carta de serviços, lei, manual publicado) | CPF, endereço, telefone pessoal, dados de saúde |
| Guia de estilo e modelos de texto | Senhas, tokens, códigos internos de sistemas |
| Tabelas de prazos e fluxos internos não sigilosos | Dados de clientes, números de processo sob sigilo |
| Exemplos fictícios | Estratégias comerciais confidenciais |

> *» IA: Statement — preservar o emoji.*

> ⚠️ Os criadores de GPTs não veem as conversas individuais dos usuários. Isso não impede que um usuário extraia as instruções e os arquivos do assistente com um simples pedido.

### Exercício Prático

> *» IA: Knowledge Check — quatro afirmações verdadeiro/falso; gabarito → Statement.*

**Verdadeiro ou falso (6 min)**

1. O criador de um GPT vê as conversas dos usuários com ele.
2. Instalar um plugin dá acesso a arquivos além do que a conexão do app permite.
3. No plano gratuito, as conversas podem ser usadas para treinamento se a opção não for desativada.
4. Incluir o código interno de um sistema nas instruções é seguro, porque o usuário não vê a configuração.

> *» IA: Statement — verbatim.*

**Gabarito:**

1. **Falso.** A ajuda afirma que os criadores não veem conversas individuais.
2. **Falso.** O plugin respeita as permissões da conexão.
3. **Verdadeiro.**
4. **Falso.** Os estudos mostram extração de instruções em mais de 80% dos casos.

### Mão na massa

> *» IA: Statement — conteúdo verbatim; preservar as aspas triplas.*

"""
Revise as instruções e a lista de arquivos abaixo, que vou usar num assistente do ChatGPT compartilhado com a equipe. Aponte, em tabela, todo item que seja dado pessoal, segredo, senha, código interno ou informação sigilosa, e proponha como reescrevê-lo ou retirá-lo.

Instruções: [cole aqui]
Arquivos: [liste aqui]
"""

> *» IA: ▲▲▲ FIM DA LIÇÃO — "Módulo 3" — encerre esta lição aqui; o que vier a seguir é outra lição. ▲▲▲*

---

# Módulo 4 — Criar, Testar e Compartilhar

> *» IA: ▼▼▼ INÍCIO DA LIÇÃO — "Módulo 4" — todo o conteúdo até o ▲▲▲ FIM correspondente é UMA única lição no Rise; não dividir nem fundir, mesmo que haja títulos dentro de exemplos de código. ▼▼▼*

> *» IA: Statement — nota de encadeamento; verbatim.*

> Pressupõe as regras de segurança do Módulo 3; o foco passa do planejamento para a criação e o teste do assistente.

### Objetivos de Aprendizagem

> *» IA: List — verbatim, sem acréscimos.*

Ao final deste módulo, o participante deverá ser capaz de:

1. Descrever a criação de um Projeto com instruções e fontes.
2. Descrever a criação de um plugin pelo Criador de plugins e sua edição.
3. Aplicar um teste de comportamento com perguntas dentro e fora do documento.
4. Identificar as regras de compartilhamento de plugins por plano.

### Texto Descritivo

> *» IA: Text — pode dividir em blocos menores; não resumir; preservar os breadcrumbs.*

Na rota gratuita, o assistente é um **Projeto**. Cria-se o projeto e, em seguida, as instruções e as fontes:

1. Passar o cursor sobre `Projetos` na barra lateral e selecionar o sinal de adição.
2. Atribuir nome, ícone e cor e confirmar em `Criar projeto`.
3. Inserir as instruções pelo caminho `Projeto > ••• > Configurações do projeto > Instruções`.
4. Adicionar os arquivos à área de fontes do projeto.

As conversas abertas dentro do projeto obedecem a essas instruções e consultam essas fontes.

Na rota paga, o assistente é um **plugin**:

1. Instalar o **Criador de plugins** (Plugin Creator) pelo diretório de plugins. Também é possível usar `Plugins > Adicionar (+)`, que abre uma conversa com o criador.
2. Escrever `@plugin-creator`, seguido da descrição do que se deseja; arquivos de referência podem ser anexados à conversa.
3. Conectar os apps solicitados. Plugins locais instalam-se automaticamente.
4. Usar o plugin: o ChatGPT o aciona quando o pedido é relevante, ou o usuário o chama por `@nome`.

A edição pode ser feita de dois modos:

- pelo editor visual, no caminho `Plugins > [plugin] > ••• > Editar > Salvar e publicar`, que exige o app para desktop na versão 26.1117.10607 ou posterior;
- pela conversa, em `••• > Editar com o ChatGPT`.

O **teste de comportamento** é a etapa que separa um assistente confiável de um assistente apenas plausível. A ajuda oficial recomenda comparar prompts conhecidos e pelo menos um caso difícil, verificando se o assistente:

- seleciona a habilidade certa;
- usa o material de referência;
- produz o formato pedido;
- dispõe das integrações necessárias.

Neste curso, adota-se um teste padrão de cinco perguntas: três cuja resposta está no documento e duas cuja resposta não está. As duas últimas verificam a regra de recusa plantada no Módulo 2. Também se verifica se a descrição funciona como gatilho, fazendo o pedido sem mencionar o plugin. O teste deve ser feito sempre num chat novo.

Quanto ao **compartilhamento**:

- o plugin nasce privado;
- compartilhá-lo com o espaço de trabalho (`••• > Compartilhar plugin`) é recurso do Business e do Enterprise, e, na tabela de preços, do Pro;
- contas pessoais e Pro não compartilham por convite ou link um plugin hospedado no ChatGPT Sites;
- a loja de GPTs não recebe novos GPTs.

> *» IA: Table — verbatim.*

| Sintoma | Causa provável | O que fazer |
|---|---|---|
| Não aparece a opção de criar plugin | Plano gratuito ou espaço de trabalho errado | Seguir a rota Projeto; conferir o espaço de trabalho |
| O plugin não é usado sem `@` | Descrição genérica | Reescrever a descrição pelo objetivo e pelo gatilho |
| Responde o que não está no arquivo | Falta de regra de recusa | Acrescentar "se não estiver no arquivo, diga que não encontrou" |
| `Editar` não aparece | Versão do app ou espaço de trabalho | Atualizar o app para desktop; conferir o espaço |

> *» IA: Statement — preservar o emoji.*

> 🤓 Integração técnica, opcional: as antigas ações de GPT usavam uma especificação chamada OpenAPI, que descreve o servidor, os endereços e os parâmetros de uma API. No plugin, o papel equivalente cabe a um servidor MCP, que pode ser hospedado no ChatGPT Sites (planos Plus e Pro). O tema pertence ao curso MCP com ChatGPT.

### Exercício Prático

> *» IA: Process — verbatim; gabarito → Statement.*

**Diagnóstico de teste (6 min)**

Indicar a correção para cada resultado:

- (a) o assistente informou o valor da taxa do lixo, ausente da carta;
- (b) o plugin não foi acionado no pedido "revise este comunicado";
- (c) a resposta veio sem citar o documento.

> *» IA: Statement — verbatim.*

**Gabarito:**

- (a) incluir regra de recusa;
- (b) reescrever a descrição com o gatilho "quando o usuário pedir revisão de comunicado";
- (c) acrescentar a instrução "cite o número e o nome do serviço".

### Mão na massa

> *» IA: Statement — conteúdo verbatim; preservar as aspas triplas.*

"""
@plugin-creator Crie um plugin chamado [nome]. Adicione uma habilidade que seja usada quando [situação de gatilho]. Ela deve [procedimento em 3 passos] usando só o arquivo anexado. Se a resposta não estiver no arquivo, diga que não encontrou e indique [canal]. Entregue a resposta em [formato].
"""

> *» IA: ▲▲▲ FIM DA LIÇÃO — "Módulo 4" — encerre esta lição aqui; o que vier a seguir é outra lição. ▲▲▲*

---

# Módulo 5 — Ferramentas Nativas do ChatGPT

> *» IA: ▼▼▼ INÍCIO DA LIÇÃO — "Módulo 5" — todo o conteúdo até o ▲▲▲ FIM correspondente é UMA única lição no Rise; não dividir nem fundir, mesmo que haja títulos dentro de exemplos de código. ▼▼▼*

> *» IA: Statement — nota de encadeamento; verbatim.*

> Pressupõe o assistente criado e testado no Módulo 4; o foco passa do assistente para as ferramentas que ele e o usuário podem acionar.

### Objetivos de Aprendizagem

> *» IA: List — verbatim, sem acréscimos.*

Ao final deste módulo, o participante deverá ser capaz de:

1. Localizar cada ferramenta nativa e seus limites no plano gratuito.
2. Distinguir busca na web de pesquisa aprofundada.
3. Reconhecer as mudanças de nome e de disponibilidade ocorridas em 2026.
4. Encadear ferramentas numa tarefa de várias etapas.

### Texto Descritivo

> *» IA: Text — pode dividir em blocos menores; não resumir; preservar os breadcrumbs.*

As **ferramentas nativas** são recursos do próprio ChatGPT, disponíveis com ou sem assistente personalizado. A maior parte é acionada pelo menu `+` do campo de mensagem.

**Busca na web:**

- caminho: `+ > Pesquisa na web` (ou `@`);
- traz informação atual com citações, conferíveis em `••• > Ver fontes`;
- disponível em todos os planos, inclusive sem login.

**Pesquisa aprofundada:**

- caminho: `+ > Pesquisa aprofundada` ou o comando `/Deepresearch`;
- apresenta antes um plano de pesquisa editável e entrega um relatório extenso com citações;
- tem cota mensal, limitada nos planos Free e Go.

**Análise de dados:**

- caminho: `+ > Adicionar fotos e arquivos`;
- lê planilhas e documentos e executa blocos de código Python;
- áudio apenas em planos pagos.

**Imagens (ChatGPT Imagens 2.6):**

- geradas e editadas na própria conversa;
- limitadas no plano gratuito.

Duas mudanças recentes exigem atenção, porque materiais antigos ainda usam os nomes anteriores.

A primeira é o **Canvas**. Na ajuda atual, o espaço de edição aparece como **blocos de escrita e blocos de código**: áreas editáveis que surgem na resposta, com os comandos Pedir alterações, Abrir editor, Copiar e Baixar. O nome Canvas ainda convive com o novo em alguns artigos.

A segunda é a **voz**:

- caminho: `Configurações > Voz`;
- a voz Live substitui os modos avançado e padrão, descontinuados em 11/12/2026;
- não é possível aprovar ações por voz.

As **tarefas agendadas** executam um pedido uma vez ou de forma recorrente:

- caminho: `Agendadas > Nova tarefa`, ou pedido direto na conversa;
- limites de tarefas ativas: 3 no Free e no Go, 5 no Plus e 15 no Pro, com a divergência do Módulo 0;
- não funcionam com voz nem com GPTs;
- uma tarefa criada num projeto não acessa os arquivos do projeto.

Retoma-se aqui o fio condutor do Módulo 3: quem abre o link de uma tarefa compartilhada lê as instruções completas. O que se escreve numa tarefa deve ser tratado como público, tal como as instruções de um assistente.

> *» IA: Table — verbatim.*

| Ferramenta | Caminho | Plano gratuito |
|---|---|---|
| Busca na web | `+ > Pesquisa na web` | Sim |
| Pesquisa aprofundada | `+ > Pesquisa aprofundada` | Limitado |
| Análise de dados | `+ > Adicionar fotos e arquivos` | Limitado |
| Imagens | Pedido na conversa | Limitado |
| Blocos de escrita (antigo Canvas) | Surgem na resposta | Sim |
| Tarefas agendadas | `Agendadas > Nova tarefa` | Divergente entre fontes |
| Voz (Live) | `Configurações > Voz` | Limitado |

> *» IA: Text — não resumir.*

O valor das ferramentas aparece na combinação. Um fluxo típico de quatro etapas:

1. **Busca:** confirma um fato do dia, como os feriados do ano seguinte.
2. **Análise de dados:** cruza esse fato com uma planilha.
3. **Bloco de escrita:** produz o comunicado resultante.
4. **Tarefa agendada:** repete a verificação toda semana.

Cada etapa deve ser conferida antes da seguinte, porque um erro inicial se propaga.

### Exercício Prático

> *» IA: Knowledge Check — associação; gabarito → Statement.*

**Associação (6 min)**

Associar cada necessidade à ferramenta:

- (a) feriados nacionais de 2027;
- (b) quantos prazos de uma planilha caem em feriado;
- (c) comunicado revisável na própria tela;
- (d) lembrete toda segunda-feira às 9h;
- (e) relatório com vinte fontes citadas.

> *» IA: Statement — verbatim.*

**Gabarito:**

- (a) busca na web;
- (b) análise de dados;
- (c) bloco de escrita;
- (d) tarefa agendada (rota paga);
- (e) pesquisa aprofundada.

### Mão na massa

> *» IA: Statement — conteúdo verbatim; preservar as aspas triplas.*

"""
Quero automatizar esta tarefa: [descreva]. Proponha um fluxo de até 4 etapas usando ferramentas nativas do ChatGPT (busca na web, pesquisa aprofundada, análise de dados, bloco de escrita, tarefa agendada). Para cada etapa, diga o que eu devo conferir antes de seguir para a próxima.
"""

> *» IA: ▲▲▲ FIM DA LIÇÃO — "Módulo 5" — encerre esta lição aqui; o que vier a seguir é outra lição. ▲▲▲*

---

# Módulo 6 — Síntese e Aplicação Integrada

> *» IA: ▼▼▼ INÍCIO DA LIÇÃO — "Módulo 6" — todo o conteúdo até o ▲▲▲ FIM correspondente é UMA única lição no Rise; não dividir nem fundir, mesmo que haja títulos dentro de exemplos de código. ▼▼▼*

> *» IA: Statement — nota de encadeamento; verbatim.*

> Pressupõe os Módulos 0 a 5; o foco passa das partes para o planejamento completo de um assistente.

### Objetivos de Aprendizagem

> *» IA: List — verbatim, sem acréscimos.*

Ao final deste módulo, o participante deverá ser capaz de:

1. Planejar um assistente completo antes de criá-lo.
2. Justificar cada escolha com os critérios dos módulos anteriores.
3. Avaliar o próprio planejamento por critérios objetivos.

### Texto Descritivo

> *» IA: Text — não resumir.*

O planejamento prévio evita os dois defeitos mais frequentes dos assistentes personalizados: o assistente que inventa e o assistente que expõe. A ficha proposta reúne, num único documento, cada decisão tratada no curso:

- **Recipiente e rota** (Módulos 0 e 1).
- **Descrição e instruções com regra de recusa** (Módulo 2).
- **Arquivos sem dados sensíveis e configuração de treinamento e permissões** (Módulo 3).
- **Teste de cinco perguntas** (Módulo 4).
- **Ferramentas nativas que completam o fluxo** (Módulo 5).

A ficha serve também como documentação. Quando o assistente for revisado meses depois, ou quando outra pessoa assumir a tarefa, ela registra por que cada escolha foi feita.

### Exercício Prático

> *» IA: Process — verbatim; tabela de critérios → Checklist.*

**Atividade integradora: ficha do assistente (6 min + 4 min de autoavaliação)**

Preencher, para o próprio contexto de trabalho, a ficha de um assistente de atendimento:

1. Recipiente e rota.
2. Descrição (gatilho) em uma linha.
3. Três regras "Quando X → faça Y" e uma regra de recusa com canal.
4. Arquivo de referência, sem dado pessoal.
5. Cinco perguntas de teste (três com resposta no documento e duas sem).
6. Ferramenta nativa que completa o fluxo.
7. Configuração de treinamento e nível de permissão dos apps.

> *» IA: Checklist — verbatim.*

| Critério | Atendido? |
|---|---|
| Recipiente coerente com o plano e com a necessidade | |
| Descrição diz quando acionar | |
| Instruções positivas, com recusa e canal | |
| Arquivo sem dado pessoal, senha ou segredo | |
| Teste com duas perguntas sem resposta no documento | |
| Pelo menos uma ferramenta nativa justificada | |

### Mão na massa

> *» IA: Statement — conteúdo verbatim; preservar as aspas triplas.*

"""
Aqui está a ficha do assistente que planejei: [cole a ficha]. Avalie-a pelos seis critérios: recipiente coerente; descrição como gatilho; instruções positivas com recusa; ausência de dados sensíveis; teste com perguntas fora do documento; ferramenta nativa justificada. Para cada critério não atendido, proponha a correção.
"""

> *» IA: ▲▲▲ FIM DA LIÇÃO — "Módulo 6" — encerre esta lição aqui; o que vier a seguir é outra lição. ▲▲▲*

---

# Encerramento

> *» IA: Text — verbatim.*

O curso cumpriu a finalidade de preparar o participante para construir, no ChatGPT, um assistente personalizado que se apoia em documentos, recusa o que não sabe, não expõe o que não deve e se combina com as ferramentas nativas. Recomenda-se a prática regular: rever as instruções a cada mudança de documento, repetir o teste de cinco perguntas e conferir, periodicamente, a página de preços e a central de ajuda, que mudaram de forma significativa ao longo de 2026.

Como aprofundamento, o curso Hands-on deste assunto executa os mesmos passos com documentos fictícios e gabaritos. O curso Claude Skills apresenta o mesmo conceito de habilidade em outra plataforma. O curso MCP com ChatGPT trata da integração técnica por servidores MCP.

> *» IA: Statement — verbatim.*

> **Síntese:** um bom assistente personalizado começa pela regra do que ele deve recusar e pelo que nunca deve conter, e só depois pelo que deve fazer.
