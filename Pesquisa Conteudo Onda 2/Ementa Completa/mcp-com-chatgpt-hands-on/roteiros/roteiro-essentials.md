# MCP com ChatGPT — Roteiro Final (Essentials)

**Público-Alvo:** profissionais que querem delegar tarefas de várias etapas e curiosos técnicos
(trilha T3 — Agentes e MCP, posição 6 de 10).

**Objetivo Geral:** capacitar o participante a compreender como o MCP chega ao ChatGPT na forma de
apps e plugins, a configurar conexões com permissões adequadas, a usá-las em conversas e na pesquisa
aprofundada e a executar fluxos com ações aprovadas e conferidas no serviço de origem.

**Pré-requisitos:** MCP - Essentials; ChatGPT Chat - Essentials. Nenhum conhecimento de programação.

## Estrutura do Curso

- **Nível 0 — Preparação:** Módulo 0.
- **Nível 1 — Fundamentos:** Módulos 1 (de MCP a plugins) e 2 (segurança e permissões).
- **Nível 2 — Uso:** Módulos 3 (conectar e consultar) e 4 (fluxos com ações).
- **Nível 3 — Empresa:** Módulo 5 (servidores MCP personalizados).
- **Síntese:** Módulo 6.

Carga horária: 126 minutos (ver `carga-horaria/carga-horaria-essentials.md`).

---

## Módulo 0 — Preparação e Verificação Inicial

### Plano, conta de teste e onde fica cada coisa

- **📸 Sugestão de Prints:** barra lateral do ChatGPT na web com o item "Plugins" destacado; tela
  `Configurações > Plugins` aberta.

| Recurso (página de preços, 28/11/2026) | Grátis | Go | Plus | Pro |
|---|---|---|---|---|
| Descobrir e usar plugins | Sim | Sim | Sim | Sim |
| Plugins | Limitado | Sim | Sim | Sim |
| Criar e compartilhar plugins | Não | Sim | Sim | Sim |
| Aplicativos para pesquisa aprofundada | Limitado | Limitado | Sim | Sim |

Recomenda-se o plano Go ou superior. Servidor MCP personalizado é recurso de Business, Enterprise e
Edu. Recomenda-se uma conta Google criada só para o curso, para não expor arquivos pessoais ou de
trabalho. O diretório fica em `Plugins` (barra lateral); versões antigas do aplicativo mostram
`Apps`.

### Pílula Hands-on (6 min)

Localizar `Plugins` na barra lateral e `Configurações > Plugins`; anotar o plano da conta.
Critério: os dois lugares encontrados e o plano registrado.

## Descrição

- **Objetivos da Aula:** situar os requisitos de plano e o ambiente de trabalho seguro do curso.
- **Habilidades Esperadas:** verificar sozinho o que o próprio plano permite.

---

## Módulo 1 — De MCP a Plugins: o Vocabulário do ChatGPT

### App, plugin, habilidade e servidor MCP

- **📸 Sugestão de Prints:** página de um plugin no diretório, mostrando apps incluídos e o selo
  "Verificado pela OpenAI".

| Termo na interface | O que é | Relação com o MCP |
|---|---|---|
| App (aplicativo conectado) | Conecta o ChatGPT a um serviço, como Google Drive ou Slack | É um servidor MCP com ferramentas e, às vezes, interface |
| Plugin | Pacote instalável com apps, habilidades e extensões | Embala um ou mais servidores MCP |
| Habilidade | Instruções reutilizáveis de fluxo de trabalho | Não exige serviço externo |
| Extensão | Interface interativa, menções, edição de arquivos | Interface opcional de um app |

Linha do tempo: testes de conectores em março de 2025; apps e Apps SDK (baseado em MCP) em outubro
de 2025; diretório de apps em dezembro de 2025; passagem para o diretório de plugins em 2026
(compartilhado com o Codex). O diretório organiza-se em Públicos, Seu espaço de trabalho, Pessoais e
Instalados; o selo "Verificado pela OpenAI" não substitui a avaliação de segurança da organização.

### Pílula Hands-on (6 min)

Associar quatro definições aos termos app, plugin, habilidade e servidor MCP. Gabarito na tabela.

## Descrição

- **Objetivos da Aula:** traduzir o vocabulário da interface para os conceitos do MCP.
- **Habilidades Esperadas:** identificar, na página de um plugin, o que ele instala e a que se
  conecta.

---

## Módulo 2 — Segurança e Permissões antes do Primeiro Uso

### Permissões, dados e injeção de prompt

- **📸 Sugestão de Prints:** `Configurações > Plugins > Permissões` com as quatro opções visíveis.

| Permissão | Efeito |
|---|---|
| Perguntar sempre | Aprovação antes de ler ou alterar |
| Permitir ações de leitura | Lê sem perguntar; pergunta antes de alterar |
| Permitir ações de baixo risco | Aprova sozinho o que é de baixo risco |
| Permitir todas as ações | Executa sem perguntar (risco elevado; não existe no seletor padrão da conta) |

Ações que a OpenAI trata como de maior risco: enviar e-mail, mensagem ou convite; criar, editar ou
excluir arquivo ou registro; mudar acesso ou compartilhamento; transações; compartilhar dados
sensíveis. Em Free, Go, Plus e Pro, a OpenAI pode usar informações acessadas em apps para treinar
modelos se "Melhorar o modelo para todos" estiver ativado; a Memória pode guardar o que os apps
trouxeram. Injeção de prompt: conteúdo externo (e-mail, documento) pode trazer instruções
escondidas; estudo de 2026 descreve a contaminação do contexto compartilhado entre apps
("cross-app context poisoning"), e o caso ZombieAgent (corrigido em dez/2025) combinou memória e
conectores.

> Solução de problemas: "Permitir todas as ações" ativado por engano — voltar a "Perguntar sempre"
> em `Configurações > Plugins > Permissões`.

### Pílula Hands-on (6 min)

Escolher a permissão para quatro situações. Gabarito: ler documentos — Permitir ações de leitura;
criar eventos — Perguntar sempre; enviar e-mail a clientes — Perguntar sempre; pesquisa
aprofundada — Permitir ações de leitura (ela só lê).

## Descrição

- **Objetivos da Aula:** apresentar permissões, uso de dados e riscos antes de conectar.
- **Habilidades Esperadas:** configurar sozinho uma permissão adequada ao risco.

---

## Módulo 3 — Conectar e Consultar

### Instalar, conectar, chamar e conferir

- **📸 Sugestão de Prints:** tela de autorização do Google com a lista de permissões; conversa com
  `@Google Drive` digitado.

Passos: `Plugins` > escolher o plugin > `Instalar plugin` > `Conectar` > entrar na conta > revisar
permissões. Na conversa: `@` ou `+`. A seleção vale para a mensagem. Encontrar o nome de um arquivo
não prova que o conteúdo foi lido: pede-se a leitura do arquivo específico (pelo link, numa
conversa nova). Na pesquisa aprofundada, apps compatíveis entram como fonte e só são lidos.

> Solução de problemas: app não aparece — verificar `Apps` e `Plugins`, plano e conta; "O ChatGPT
> precisa de todas as permissões solicitadas" — `Tentar novamente` e `Selecionar tudo`; arquivo
> encontrado mas não lido — colar o link do arquivo.

### Pílula Hands-on (6 min)

Ordenar os passos de conexão e indicar onde se desconecta (`Configurações > Plugins`).

## Descrição

- **Objetivos da Aula:** apresentar o ciclo de conexão e uso.
- **Habilidades Esperadas:** conectar, consultar e desconectar um app sem ajuda.

---

## Módulo 4 — Fluxos com Ações

### Ler, agir com aprovação, conferir

- **📸 Sugestão de Prints:** cartão de aprovação de uma ação de criação de evento.

O fluxo seguro tem quatro tempos: ler e listar; propor a ação; aprovar uma a uma; conferir no
serviço de origem (a mensagem do ChatGPT não prova que a ação ocorreu). Desfazer depende do serviço
(excluir o evento na Agenda). Recursos de automação: tarefas agendadas e tarefas acionadas por
eventos (nova mensagem do Gmail, canal do Slack, pull request do GitHub), que pausam quando uma ação
exige aprovação. Plugin Creator (Go ou superior): `@plugin-creator` cria um plugin com habilidades e
apps.

### Pílula Hands-on (6 min)

Ordenar os quatro tempos de um fluxo e apontar o erro num relato em que o usuário aceitou
"Permitir todas as ações" e não conferiu a Agenda.

## Descrição

- **Objetivos da Aula:** apresentar o fluxo seguro com ações e as automações.
- **Habilidades Esperadas:** planejar um fluxo com pontos de aprovação e conferência.

---

## Módulo 5 — Servidores MCP Personalizados e Uso em Empresa

### Quem pode, como e com que controles

- **📸 Sugestão de Prints:** formulário "Add custom MCP server" com o aviso de risco.

Disponível para Business, Enterprise e Edu, na web. Business: só administradores e proprietários
criam e publicam; Enterprise/Edu: administradores podem conceder "Create plugins with MCPs" por
função. Passos: `Plugins > + > Add custom MCP server` > nome > URL HTTPS pública ou `Tunnel` >
autenticação > "I understand and want to continue" > `Create as a plugin`. Não é preciso Developer
Mode. Em Business os apps vêm ativados por padrão; em Enterprise/Edu, um conjunto selecionado.
Comparação: no Claude, um usuário individual (inclusive Free, com um conector) adiciona servidor
remoto próprio; no ChatGPT, depende de conta empresarial.

### Pílula Hands-on (6 min)

Decidir se três pessoas podem adicionar servidor personalizado (usuária Plus; membro comum de
Business; administradora de Enterprise). Gabarito: não; não; sim.

## Descrição

- **Objetivos da Aula:** apresentar o servidor personalizado e os controles de empresa.
- **Habilidades Esperadas:** indicar a quem pedir e o que verificar para conectar um servidor da
  empresa.

---

## Módulo 6 — Síntese e Aplicação Integrada

### Plano de fluxo seguro

- **📸 Sugestão de Prints:** modelo de plano preenchido com a "Pauta – Semana de Planejamento".

Atividade integradora: plano de um fluxo com app(s), permissões, pontos de aprovação, conferência,
desfazer e desconexão.

| Critério | Atendido? |
|---|---|
| Apps e plano necessários identificados | |
| Permissão escolhida para cada etapa | |
| Pontos de aprovação e de conferência no serviço | |
| Risco de injeção de prompt considerado | |
| Como desfazer e desconectar | |

## Descrição

- **Objetivos da Aula:** integrar os módulos num plano.
- **Habilidades Esperadas:** planejar sozinho um fluxo seguro com dados externos.

---

## Rastreabilidade da auditoria

| Achado | Destino |
|---|---|
| E1 Preparação | Módulo 0 |
| E2 Interface obsoleta | Todos (Plugins); Módulo 5 (Developer Mode desnecessário) |
| E3 Vocabulário | Módulo 1 |
| E4 Segurança | Módulo 2, antes do uso |
| E5 Planos | Módulo 0 |
| E6 Uso | Módulo 3 |
| E7 Ações | Módulo 4 |
| E8 Servidor personalizado | Módulo 5 |
| E9 Síntese | Módulo 6 |
| E10 Mão na massa | Roteiro Articulate |
| E11 Carga | 126 min |
