# Plano de Aula — Construindo Servidores MCP (Essentials)

> *» IA: Cover — título verbatim; não traduzir "MCP", "Claude", "Claude Code", "SDK", "Inspector" nem nomes de comandos e de código.*

## Identificação

> *» IA: Table — verbatim.*

| Campo | Definição |
|---|---|
| Curso | Construindo Servidores MCP (Essentials) |
| Natureza | Autoinstrucional, introdutório e prático |
| Carga horária | 126 minutos |
| Público-alvo | Desenvolvedores e equipes de TI (trilha Construindo com MCP) |
| Pré-requisitos | MCP - Essentials; Claude Code no VSCode - Hands On; leitura de código Python simples; uso básico do terminal |
| Recursos necessários | Computador com internet; uv (Python 3.11+); Node.js 22.23.4+, 24.22.1+ ou 26.12.1+; Claude Desktop (plano gratuito basta para o servidor local); Claude Code com plano Pro ou superior (opcional: rota A) |

### Objetivo Geral

> *» IA: Text — verbatim.*

O curso tem por finalidade capacitar o participante a planejar, construir, testar, conectar e
publicar um servidor MCP próprio, com ferramentas bem descritas e cuidados mínimos de segurança, a
partir do SDK oficial e com apoio do Claude Code. Como produto final, o participante elabora a ficha
de projeto de um servidor para o seu contexto profissional, pronta para ser construída na trilha
Hands-on.

### Competências a Desenvolver

> *» IA: List — verbatim, sem acréscimos.*

Concluído o curso, o participante deverá demonstrar capacidade de:

1. Preparar e conferir o ambiente de desenvolvimento de servidores MCP.
2. Distinguir papéis, primitivas e transportes do protocolo e reconhecer código de SDK obsoleto.
3. Redigir nome, descrição, esquema, anotações e erros de ferramentas que o modelo escolhe
   corretamente.
4. Ler e revisar um servidor simples quanto ao protocolo e à segurança mínima.
5. Testar um servidor no MCP Inspector e conectá-lo a um host, diagnosticando falhas pelos logs.
6. Escolher e justificar a forma de publicação adequada a cada público e host.

### Estrutura e Sequência dos Módulos

> *» IA: Text — verbatim.*

Os módulos seguem a ordem do trabalho real — preparar, entender, desenhar, construir, testar e
conectar, publicar — e cada um pressupõe o anterior. O Módulo 6 reúne as decisões numa ficha de
projeto.

> *» IA: Table — verbatim.*

| Módulo | Título | Referência | Tempo |
|---|---|---|---|
| 0 | Preparação e Verificação Inicial | Tutorial "Build an MCP server"; documentação do MCP Inspector | 13 min |
| 1 | Anatomia de um Servidor MCP | Server concepts; Architecture; changelog 2026-07-28; What's new in v2 (SDK Python) | 21 min |
| 2 | Desenho de Ferramentas: Nome, Descrição e Esquema | Especificação Tools; skill build-mcp-server; arXiv:2602.18914; arXiv:2507.16044 | 21 min |
| 3 | Construir com Segurança | Build an MCP server; Build with Agent Skills; Security Best Practices | 24 min |
| 4 | Testar e Conectar | MCP Inspector; Connect to local MCP servers; documentação MCP do Claude Code | 16 min |
| 5 | Publicar | Ajuda do Claude (conectores personalizados); Cloudflare; Registry Quickstart; MCPB | 21 min |
| 6 | Síntese e Aplicação Integrada | Módulos 0 a 5 | 10 min |

---

# Módulo 0 — Preparação e Verificação Inicial

> *» IA: ▼▼▼ INÍCIO DA LIÇÃO — "Módulo 0" — todo o conteúdo até o ▲▲▲ FIM correspondente é UMA única lição no Rise; não dividir nem fundir, mesmo que haja títulos dentro de exemplos de código. ▼▼▼*

> *» IA: Statement — nota de encadeamento; verbatim.*

> Ponto de partida do curso: antes de qualquer código, confere-se o ambiente e escolhe-se a rota.

### Objetivos de Aprendizagem

> *» IA: List — verbatim, sem acréscimos.*

Ao final deste módulo, o participante deverá ser capaz de:

1. Identificar as quatro peças do ambiente e a função de cada uma.
2. Conferir se as versões instaladas atendem aos mínimos exigidos.
3. Escolher entre a rota com Claude Code e a rota com código pronto.

### Texto Descritivo

> *» IA: Text — pode dividir em blocos menores; não resumir; não traduzir nomes de ferramentas.*

O desenvolvimento de um servidor MCP apoia-se em quatro peças. O SDK Python oficial, distribuído no
pacote `mcp` (versão 2.x), contém o código que transforma funções comuns em ferramentas do
protocolo; convém compará-lo a um adaptador de tomada, que permite ligar um aparelho comum a uma
rede padronizada. O uv é o gerenciador que instala o Python e as bibliotecas de cada projeto e
registra as versões utilizadas.

O Node.js é exigido pelo MCP Inspector, a ferramenta oficial de teste. Cumpre registrar que o
Inspector aceita apenas as versões 22.23.4 ou superior, 24.22.1 ou superior e 26.12.1 ou superior:
uma versão de Node suficiente para outros programas pode não bastar. O Claude Desktop, disponível
para macOS 11+, Windows 10+ e Linux (em fase beta), atua como host do servidor local e funciona no
plano gratuito.

Duas rotas são admitidas. Na rota A, o Claude Code escreve o servidor sob orientação do
participante; exige plano Pro ou superior. Na rota B, utiliza-se o código pronto fornecido no curso,
sem custo. Ambas conduzem ao mesmo servidor, e as instalações (uv, Node e Claude Desktop) não entram
na carga horária.

> *» IA: Table — verbatim; preservar os comandos.*

| Comando | Resultado esperado |
|---|---|
| `uv --version` | número de versão do uv |
| `uv python find ">=3.11"` | caminho de um Python 3.11 ou superior (se falhar: `uv python install 3.12`) |
| `node --version` | v22.23.4+, v24.22.1+ ou v26.12.1+ |

> *» IA: Statement — preservar o emoji.*

> ⚠️ Node abaixo do mínimo: instalar a versão LTS atual a partir de nodejs.org e reabrir o terminal.
> O comando `uv` não reconhecido logo após a instalação também se resolve reabrindo o terminal.

### Exercício Prático

> *» IA: Process — passos verbatim; preservar os comandos; critério em Statement.*

**Conferência do ambiente (6 min)**

1. Abrir o terminal.
2. Executar os três comandos da tabela.
3. Registrar as versões obtidas e a rota escolhida.

🏁 Ponto de controle: `Terminal > node --version` exibe uma versão dentro dos mínimos.

**Critério de êxito:** as três verificações atendem aos mínimos e a rota está definida.

### Mão na massa

> *» IA: Statement — prompt verbatim; manter as aspas triplas.*

"""
Estou preparando o computador para construir servidores MCP em Python. Sistema: [Windows / macOS /
Linux]. Saídas dos comandos: uv --version → [colar]; node --version → [colar]. O MCP Inspector exige
Node 22.23.4+, 24.22.1+ ou 26.12.1+. Diga o que falta instalar ou atualizar, com os comandos oficiais
para o meu sistema.
"""

> *» IA: ▲▲▲ FIM DA LIÇÃO — "Módulo 0" — encerre esta lição aqui; o que vier a seguir é outra lição. ▲▲▲*

---

# Módulo 1 — Anatomia de um Servidor MCP

> *» IA: ▼▼▼ INÍCIO DA LIÇÃO — "Módulo 1" — todo o conteúdo até o ▲▲▲ FIM correspondente é UMA única lição no Rise; não dividir nem fundir, mesmo que haja títulos dentro de exemplos de código. ▼▼▼*

> *» IA: Statement — nota de encadeamento; verbatim.*

> Pressupõe o ambiente conferido no Módulo 0; o foco passa do usuário de conectores para o lado de quem constrói o servidor.

### Objetivos de Aprendizagem

> *» IA: List — verbatim, sem acréscimos.*

Ao final deste módulo, o participante deverá ser capaz de:

1. Distinguir host, client e server.
2. Classificar uma necessidade como tool, resource ou prompt, indicando quem controla cada uma.
3. Diferenciar os transportes stdio e Streamable HTTP.
4. Reconhecer código escrito para a geração anterior dos SDKs.

### Texto Descritivo

> *» IA: Text — pode dividir em blocos menores; não resumir.*

Retomando o MCP - Essentials: o host é o aplicativo de inteligência artificial (Claude Desktop,
Claude Code, ChatGPT); o client é a conexão que o host mantém com cada servidor; o server é o
programa que oferece capacidades. Este curso trata do servidor, isto é, do lado que se constrói.

Um servidor oferece três primitivas. As ferramentas (tools) são funções que o modelo decide chamar,
como consultar um CEP. Os recursos (resources) são dados somente leitura oferecidos como contexto,
controlados pela aplicação, como o manual de uma equipe. Os prompts são modelos de instrução
escolhidos pelo usuário, como um roteiro para planejar prazos. Saber quem controla cada primitiva
orienta o desenho: o que o modelo deve decidir sozinho é ferramenta; o que o usuário escolhe é
prompt.

> *» IA: Table — verbatim.*

| Primitiva | O que é | Quem controla | Exemplo |
|---|---|---|---|
| Tool (ferramenta) | Função que o modelo decide chamar | Modelo | consultar um CEP |
| Resource (recurso) | Dado somente leitura oferecido como contexto | Aplicação | manual da equipe |
| Prompt | Modelo de instrução escolhido pelo usuário | Usuário | planejar um prazo |

> *» IA: Text — verbatim.*

O transporte é o canal entre client e server. No stdio, o host inicia o servidor como processo local
e troca mensagens pela entrada e pela saída padrão, à semelhança de uma linha telefônica direta
entre duas salas do mesmo prédio. No Streamable HTTP, o servidor ocupa um endereço da internet,
normalmente terminado em `/mcp`, e atende a vários usuários. O antigo HTTP+SSE encontra-se em
descontinuação desde 2025.

A revisão vigente do protocolo, 2026-07-28, tornou-o sem estado: deixou de existir o aperto de mão
inicial (`initialize`) e a sessão, e cada pedido passou a declarar a sua versão. Os SDKs mudaram de
geração na mesma época. Esse conceito será retomado no Módulo 4, quando o servidor for testado nas
duas "eras" do protocolo.

> *» IA: Table — verbatim; manter código sem alteração.*

| Código da geração anterior (não roda no SDK 2.x) | Código atual |
|---|---|
| `from mcp.server.fastmcp import FastMCP` | `from mcp.server import MCPServer` |
| `@modelcontextprotocol/sdk` (TypeScript v1) | `@modelcontextprotocol/server` (TypeScript v2) |

### Exercício Prático

> *» IA: Knowledge Check — uma questão de associação por item, ou seis questões de múltipla escolha com as opções tool / resource / prompt; gabarito verbatim.*

**Classificação de necessidades (6 min)**

Classificar cada necessidade como tool, resource ou prompt:

1. Consultar o saldo de estoque de um produto.
2. Política de reembolso da empresa.
3. Roteiro "resumir reunião".
4. Abrir um chamado de suporte.
5. Dicionário de dados de um sistema.
6. Modelo de relatório semanal.

**Gabarito:** 1 tool; 2 resource; 3 prompt; 4 tool; 5 resource; 6 prompt.

### Mão na massa

> *» IA: Statement — prompt verbatim; manter as aspas triplas.*

"""
Trabalho com [descrever o sistema ou a área]. Liste cinco capacidades que um servidor MCP poderia
oferecer ao Claude sobre esse contexto e classifique cada uma como tool, resource ou prompt,
explicando quem controla cada uma (modelo, aplicação ou usuário).
"""

> *» IA: ▲▲▲ FIM DA LIÇÃO — "Módulo 1" — encerre esta lição aqui; o que vier a seguir é outra lição. ▲▲▲*

---

# Módulo 2 — Desenho de Ferramentas: Nome, Descrição e Esquema

> *» IA: ▼▼▼ INÍCIO DA LIÇÃO — "Módulo 2" — todo o conteúdo até o ▲▲▲ FIM correspondente é UMA única lição no Rise; não dividir nem fundir, mesmo que haja títulos dentro de exemplos de código. ▼▼▼*

> *» IA: Statement — nota de encadeamento; verbatim.*

> Pressupõe as primitivas do Módulo 1; o foco passa ao que o modelo efetivamente lê para escolher uma ferramenta.

### Objetivos de Aprendizagem

> *» IA: List — verbatim, sem acréscimos.*

Ao final deste módulo, o participante deverá ser capaz de:

1. Aplicar as regras de nome de ferramenta da especificação.
2. Redigir descrições que informem o que a ferramenta faz, quando usá-la e o que devolve.
3. Descrever e limitar parâmetros e tipar a saída no SDK Python.
4. Empregar anotações e erros de execução de forma adequada.

### Texto Descritivo

> *» IA: Text — pode dividir em blocos menores; não resumir; preservar os números e as referências.*

O modelo decide chamar uma ferramenta apenas a partir de três elementos: o nome, a descrição e o
esquema de entrada (inputSchema), que é a lista dos parâmetros com seus tipos. Estudo independente
com 10.831 servidores identificou falhas de descrição generalizadas — 73% com nomes de ferramenta
repetidos e milhares de parâmetros descritos de forma incorreta — e demonstrou que descrições
corretas elevam a probabilidade de escolha de 20% para 72% em disputa com servidores equivalentes
(Wang et al., arXiv:2602.18914). Outro estudo, sobre 116 servidores oficiais, mostrou que 92% apenas
embrulham uma API REST e expõem, em mediana, 19% das operações disponíveis (Mastouri et al.,
arXiv:2507.16044): escolher o que expor é decisão de desenho, não detalhe.

A especificação recomenda nomes de 1 a 128 caracteres, compostos apenas de letras ASCII, dígitos,
sublinhado, hífen e ponto, sem espaços. No SDK Python, a docstring da função torna-se a descrição da
ferramenta. Cumpre registrar um comportamento verificado no SDK 2.3.0: a seção `Args:` da docstring
não se converte em descrição dos parâmetros. Para descrever e limitar um parâmetro, utiliza-se
`Annotated[int, Field(description="…", ge=1995, le=2100)]`, que gera a descrição e os limites no
esquema.

A saída também pode ser estruturada. Quando a função devolve um tipo declarado — por exemplo, um
`TypedDict` com os campos rua, bairro, cidade e uf —, o SDK gera um esquema de saída (outputSchema)
e entrega o resultado em `structuredContent`; um dicionário sem tipo volta apenas como texto.

As anotações (readOnlyHint, destructiveHint, idempotentHint, openWorldHint) informam o comportamento
esperado da ferramenta, mas constituem dicas: a especificação determina que o cliente não confie
nelas quando o servidor não for confiável. Os erros de execução retornam com a marca `isError` e uma
mensagem útil, para que o modelo se corrija; no SDK Python, obtém-se esse efeito levantando
`ToolError("mensagem")`.

> *» IA: Table — verbatim.*

| Situação | Padrão recomendado (skill oficial build-mcp-server) |
|---|---|
| Até cerca de 15 ações | Uma ferramenta por ação, com descrição e esquema enxutos |
| Dezenas ou centenas de ações | Duas ferramentas: uma procura a ação, a outra a executa |

### Exercício Prático

> *» IA: Process — passos verbatim; critério em Statement.*

**Reescrita de uma ferramenta (6 min)**

Ferramenta original: nome `get`, descrição "pega dados", parâmetro `x`. Ela consulta um CEP.

1. Propor um nome válido e expressivo.
2. Redigir a descrição em três partes: o que faz, quando usar, o que devolve.
3. Descrever o parâmetro com formato e exemplo.
4. Indicar a anotação adequada.

**Critério de êxito:** nome como `consultar_cep`; descrição com as três partes; parâmetro "CEP com 8
dígitos, só números (ex.: 01310100)"; readOnlyHint verdadeiro.

### Mão na massa

> *» IA: Statement — prompt verbatim; manter as aspas triplas.*

"""
Revise as ferramentas abaixo como se você fosse o modelo que vai escolher entre elas. Para cada uma,
diga se o nome segue as regras do MCP (1 a 128 caracteres, sem espaço), se a descrição diz o que faz,
quando usar e o que devolve, e se cada parâmetro tem formato e exemplo. Proponha a versão corrigida.
[colar nome, descrição e parâmetros das ferramentas]
"""

> *» IA: ▲▲▲ FIM DA LIÇÃO — "Módulo 2" — encerre esta lição aqui; o que vier a seguir é outra lição. ▲▲▲*

---

# Módulo 3 — Construir com Segurança

> *» IA: ▼▼▼ INÍCIO DA LIÇÃO — "Módulo 3" — todo o conteúdo até o ▲▲▲ FIM correspondente é UMA única lição no Rise; não dividir nem fundir, mesmo que haja títulos dentro de exemplos de código. ▼▼▼*

> *» IA: Statement — nota de encadeamento; verbatim.*

> Pressupõe o desenho de ferramentas do Módulo 2; o foco passa ao código e aos cuidados que antecedem o primeiro uso real.

### Objetivos de Aprendizagem

> *» IA: List — verbatim, sem acréscimos.*

Ao final deste módulo, o participante deverá ser capaz de:

1. Reconhecer a estrutura mínima de um servidor nos SDKs Python e TypeScript.
2. Explicar por que um servidor stdio não pode escrever na saída padrão.
3. Descrever como o Claude Code, com o plugin oficial, conduz a construção de um servidor.
4. Aplicar os cinco cuidados mínimos de segurança.

### Texto Descritivo

> *» IA: Text — pode dividir em blocos menores; não resumir; manter blocos de código sem alteração.*

Em Python, o servidor nasce de `mcp = MCPServer("nome")`; cada ferramenta é uma função decorada com
`@mcp.tool()`; a execução termina em `mcp.run(transport="stdio")`. Em TypeScript (versão 2 do SDK),
cria-se `new McpServer({...})` dentro de uma função `createServer()`, registra-se cada ferramenta com
`server.registerTool(...)` e serve-se com `serveStdio(createServer)`. A função precisa devolver uma
instância nova a cada chamada, porque o SDK atende clientes das duas eras do protocolo.

Num servidor stdio, a saída padrão (stdout) transporta exclusivamente as mensagens do protocolo.
Qualquer texto impresso nela — com `print()` em Python ou `console.log()` em TypeScript — corrompe
essas mensagens e interrompe a conexão. Os registros de acompanhamento devem ir para a saída de
erros (stderr), por meio do módulo `logging` em Python ou de `console.error()` em TypeScript.

O Claude Code dispõe de um plugin oficial para essa tarefa, o `mcp-server-dev`, instalado com os
comandos `/plugin marketplace add anthropics/claude-plugins-official` e `/plugin install
mcp-server-dev`. A skill `build-mcp-server`, nele incluída, começa por perguntas — a que o servidor
se conecta, quem o utilizará, quantas ações terá, se haverá interação com o usuário e qual
autenticação o serviço exige — e só então propõe o modelo de implantação e o código. Recomenda-se
exigir do agente o SDK 2.x, porque grande parte do código público ainda segue a geração anterior.

Antes do primeiro uso real, cinco cuidados mínimos devem estar presentes. Ameaças mais amplas, como
o envenenamento de ferramentas e os riscos da cadeia de suprimentos, são objeto do curso Segurança
em MCP.

> *» IA: Table — verbatim.*

| Cuidado | Fundamento |
|---|---|
| Começar com ferramentas somente leitura (readOnlyHint) | Uma escolha equivocada do modelo não altera dados |
| Validar toda entrada (formato e faixa) | O modelo pode enviar valores inesperados |
| Manter chaves em variável de ambiente, nunca no código | O código costuma ir para repositórios |
| Não buscar endereço arbitrário fornecido pelo modelo | Evita SSRF, isto é, o uso do servidor para alcançar a rede interna |
| Não repassar a outro serviço o token recebido do cliente | O "token passthrough" é vedado pelo guia oficial de segurança |

### Exercício Prático

> *» IA: Knowledge Check — quatro questões de múltipla escolha (defeito × categoria) ou uma de seleção múltipla; gabarito verbatim; manter código sem alteração.*

**Revisão de um servidor defeituoso (6 min)**

Identificar o problema de cada trecho:

1. `print("iniciando servidor")` num servidor stdio.
2. `API_KEY = "abc123"` no início do arquivo.
3. Ferramenta `baixar(url)` que busca qualquer endereço recebido.
4. Descrição de ferramenta: "faz coisas".

**Gabarito:** 1 corrompe as mensagens do stdout; 2 segredo no código; 3 risco de SSRF; 4 descrição
vaga, que prejudica a escolha pelo modelo.

### Mão na massa

> *» IA: Statement — prompt verbatim; manter as aspas triplas.*

"""
/mcp-server-dev:build-mcp-server
Quero um servidor MCP em Python com o SDK oficial mcp 2.x (classe MCPServer, não FastMCP), transporte
stdio, sobre [descrever a fonte de dados pública]. Ferramentas somente leitura, com parâmetros
descritos por Annotated e Field, saída tipada com TypedDict, erros com ToolError e nenhum print().
Antes de escrever código, apresente o plano das ferramentas.
"""

> *» IA: ▲▲▲ FIM DA LIÇÃO — "Módulo 3" — encerre esta lição aqui; o que vier a seguir é outra lição. ▲▲▲*

---

# Módulo 4 — Testar e Conectar

> *» IA: ▼▼▼ INÍCIO DA LIÇÃO — "Módulo 4" — todo o conteúdo até o ▲▲▲ FIM correspondente é UMA única lição no Rise; não dividir nem fundir, mesmo que haja títulos dentro de exemplos de código. ▼▼▼*

> *» IA: Statement — nota de encadeamento; verbatim.*

> Pressupõe um servidor construído conforme o Módulo 3; o foco passa à verificação e à ligação com um host.

### Objetivos de Aprendizagem

> *» IA: List — verbatim, sem acréscimos.*

Ao final deste módulo, o participante deverá ser capaz de:

1. Testar ferramentas, recursos e prompts no MCP Inspector.
2. Explicar por que o teste deve ocorrer nas eras `legacy` e `modern`.
3. Escolher o caminho de conexão adequado a cada host.
4. Localizar e interpretar os logs de conexão do Claude Desktop.

### Texto Descritivo

> *» IA: Text — pode dividir em blocos menores; não resumir; preservar os breadcrumbs e os comandos.*

O MCP Inspector é um cliente de teste oficial com três formas: web (padrão, aberta com `npx
@modelcontextprotocol/inspector`), linha de comando (`--cli`) e terminal (`--tui`). No SDK Python, o
comando `uv run mcp dev server.py` abre o servidor diretamente no Inspector. A aba Tools permite
escolher uma ferramenta, preencher o formulário gerado do esquema e executá-la com o botão Execute
Tool; as abas Resources e Prompts fazem o mesmo para as outras primitivas; a aba Protocol mostra as
mensagens trocadas; a aba Console mostra a saída de erros de um servidor stdio.

Retoma-se aqui o fio condutor do Módulo 1. Como clientes antigos e novos convivem, o Inspector testa
por padrão a era `legacy` (com o aperto de mão das revisões até 2025-11-25), e o tutorial oficial
recomenda repetir o teste com a opção `--protocol-era modern`, que corresponde à revisão 2026-07-28.
Um servidor só está pronto quando responde às duas.

> *» IA: Table — verbatim; preservar os breadcrumbs e os caminhos.*

| Host | Caminho | Observação |
|---|---|---|
| Claude Desktop (servidor local) | `Claude > Settings > Developer > Edit Config` (arquivo `claude_desktop_config.json`) | Caminho absoluto; encerrar o aplicativo pela bandeja (Windows) ou com Cmd+Q (macOS) |
| Claude Code | `claude mcp add --transport stdio <nome> -- <comando>` | Escopos `local`, `project` (`.mcp.json`) e `user`; `claude mcp list` mostra o estado |
| Claude (servidor remoto) | `Customize > Connectors > + Add > Add custom connector` | Apenas HTTPS público, porta 443 |
| ChatGPT (servidor remoto) | `ChatGPT > Plugins > + > Add custom MCP server` | Depende do plano e da política do workspace |

> *» IA: Text — verbatim; preservar os caminhos.*

Os registros de conexão do Claude Desktop ficam em `mcp.log`, e a saída de erros de cada servidor em
`mcp-server-NOME.log`, nas pastas `%APPDATA%\Claude\logs` (Windows), `~/Library/Logs/Claude`
(macOS) e `~/.config/Claude/logs` (Linux).

> *» IA: Statement — preservar o emoji e os breadcrumbs.*

> 🏁 Ponto de controle: `Claude Desktop > + > Connectors` exibe o nome do servidor configurado.

### Exercício Prático

> *» IA: Knowledge Check — quatro questões de múltipla escolha; gabarito verbatim.*

**Caminhos de conexão (6 min)**

Indicar o caminho adequado:

1. Servidor pessoal, no próprio computador.
2. Servidor da equipe, versionado no repositório.
3. Servidor remoto, numa conta Claude gratuita.
4. Servidor hospedado na intranet da empresa, como conector do Claude.

**Gabarito:** 1 arquivo de configuração do Claude Desktop ou `claude mcp add`; 2 `.mcp.json` com
escopo `project`; 3 conector personalizado (o plano gratuito admite um); 4 não conecta sem liberar
os endereços IP da Anthropic, pois a conexão parte da nuvem.

### Mão na massa

> *» IA: Statement — prompt verbatim; manter as aspas triplas.*

"""
Conecte o servidor MCP desta pasta ao Claude Code com escopo local, usando
uv --directory [caminho absoluto] run server.py. Depois rode claude mcp list e, se o estado não for
Connected, leia o detalhe em claude mcp get e corrija a configuração.
"""

> *» IA: ▲▲▲ FIM DA LIÇÃO — "Módulo 4" — encerre esta lição aqui; o que vier a seguir é outra lição. ▲▲▲*

---

# Módulo 5 — Publicar

> *» IA: ▼▼▼ INÍCIO DA LIÇÃO — "Módulo 5" — todo o conteúdo até o ▲▲▲ FIM correspondente é UMA única lição no Rise; não dividir nem fundir, mesmo que haja títulos dentro de exemplos de código. ▼▼▼*

> *» IA: Statement — nota de encadeamento; verbatim.*

> Pressupõe um servidor testado e conectado localmente (Módulo 4); o foco passa a torná-lo utilizável por outras pessoas.

### Objetivos de Aprendizagem

> *» IA: List — verbatim, sem acréscimos.*

Ao final deste módulo, o participante deverá ser capaz de:

1. Distinguir as quatro formas de publicar um servidor MCP.
2. Explicar os requisitos de rede do conector personalizado do Claude.
3. Descrever o caminho gratuito de hospedagem adotado no curso.
4. Reconhecer quando um servidor exige autenticação.

### Texto Descritivo

> *» IA: Text — pode dividir em blocos menores; não resumir.*

Publicar um servidor MCP pode significar quatro coisas distintas, cada uma adequada a um público.

> *» IA: Table — verbatim.*

| Forma | Para quem | Como |
|---|---|---|
| Servidor remoto | Qualquer pessoa, sem instalação | Hospedagem com Streamable HTTP; forma recomendada |
| Pacote npm ou PyPI | Desenvolvedores | Execução com `npx` ou `uvx` na máquina do usuário |
| MCPB (`.mcpb`) | Usuários do Claude Desktop | `mcpb init` e `mcpb pack`; instalação com um clique |
| MCP Registry | Descoberta por clientes | `server.json` e `mcp-publisher`; serviço em preview |

> *» IA: Text — verbatim.*

O caminho gratuito adotado no curso é o Cloudflare Workers, cujo plano Free admite 100.000
requisições por dia. O modelo oficial `remote-mcp-authless` gera um servidor no endereço
`https://<nome>.<conta>.workers.dev/mcp`. Observa-se que o conector personalizado do Claude conecta a
partir da nuvem da Anthropic, e não do computador do participante; por isso exige HTTPS público na
porta 443, e um endereço `localhost` não funciona. O plano gratuito admite um conector personalizado,
e a edição de um conector exige removê-lo e adicioná-lo novamente.

O MCP Registry armazena apenas metadados: verifica o espaço de nomes do servidor (por exemplo,
`io.github.usuario/clima`), mas não verifica quem controla a URL remota, e limita a descrição a 100
caracteres. Os servidores que precisam identificar o usuário empregam OAuth 2.1: o cliente recebe uma
resposta 401, descobre o servidor de autorização, conduz o login e repete o pedido com um token.
Recomenda-se publicar sem login apenas servidores somente leitura sobre dados públicos.

### Exercício Prático

> *» IA: Knowledge Check — duas questões de múltipla escolha; gabarito verbatim.*

**Escolha da publicação (6 min)**

1. Por que `http://localhost:8000/mcp` não funciona como conector personalizado do Claude?
   (a) porque falta o caminho `/mcp`; (b) porque a conexão parte da nuvem da Anthropic e exige HTTPS
   público na porta 443; (c) porque o plano gratuito não admite conectores.
2. Qual forma atende a quem não tem Python nem Node instalados e precisa que o servidor leia arquivos
   locais? (a) servidor remoto; (b) pacote PyPI; (c) MCPB.

**Gabarito:** 1 (b); 2 (c).

### Mão na massa

> *» IA: Statement — prompt verbatim; manter as aspas triplas.*

"""
Meu servidor MCP [descrever: o que faz, se lê arquivos locais, se precisa de login, quem vai usar].
Compare para ele as quatro formas de publicação (remoto, npm/PyPI, MCPB, MCP Registry) e recomende
uma, considerando custo zero e o conector personalizado do Claude (HTTPS público, porta 443).
"""

> *» IA: ▲▲▲ FIM DA LIÇÃO — "Módulo 5" — encerre esta lição aqui; o que vier a seguir é outra lição. ▲▲▲*

---

# Módulo 6 — Síntese e Aplicação Integrada

> *» IA: ▼▼▼ INÍCIO DA LIÇÃO — "Módulo 6" — todo o conteúdo até o ▲▲▲ FIM correspondente é UMA única lição no Rise; não dividir nem fundir, mesmo que haja títulos dentro de exemplos de código. ▼▼▼*

> *» IA: Statement — nota de encadeamento; verbatim.*

> Pressupõe os Módulos 0 a 5; o foco passa à integração das decisões numa ficha de projeto.

### Objetivos de Aprendizagem

> *» IA: List — verbatim, sem acréscimos.*

Ao final deste módulo, o participante deverá ser capaz de:

1. Planejar um servidor MCP completo para o próprio contexto profissional.
2. Justificar cada decisão de desenho, segurança, teste e publicação.
3. Avaliar a própria ficha pelos critérios do curso.

### Texto Descritivo

> *» IA: Text — verbatim.*

A construção de um servidor bem-sucedido decorre de decisões tomadas antes do código: o que expor,
como descrever, como proteger, como verificar e onde publicar. A ficha de projeto reúne essas
decisões num único documento e serve de entrada para a trilha Hands-on, na qual o servidor é de fato
construído.

A ficha contém: fonte de dados; ferramentas, com nome, descrição, parâmetros e anotações; recursos e
prompts, quando houver; transporte; cuidados de segurança; plano de teste no Inspector; host; e forma
de publicação. Convém que a primeira versão contenha apenas ferramentas somente leitura.

### Exercício Prático

> *» IA: Process — atividade integradora em passos; tabela de critérios em Checklist.*

**Atividade integradora: ficha de projeto de servidor (6 min)**

1. Escolher uma fonte de dados pública ou interna do contexto profissional.
2. Definir até quatro ferramentas, com nome, descrição em três partes, parâmetros e anotações.
3. Indicar transporte, host e forma de publicação.
4. Listar os cuidados de segurança e o plano de teste.

> *» IA: Checklist — critérios verbatim.*

**Critérios de avaliação**

| Critério | Atendido? |
|---|---|
| Cada ferramenta tem nome válido, descrição em três partes e parâmetros descritos | |
| A escolha de primitivas (tool, resource, prompt) está justificada | |
| Os cinco cuidados mínimos de segurança foram considerados | |
| O plano de teste prevê as eras `legacy` e `modern` e um caso de erro | |
| O host e a forma de publicação são compatíveis entre si | |

### Mão na massa

> *» IA: Statement — prompt verbatim; manter as aspas triplas.*

"""
Avalie a ficha de projeto do meu servidor MCP pelos critérios abaixo e aponte o que falta:
nomes válidos e descrições em três partes; primitivas justificadas; somente leitura, validação de
entrada, segredos fora do código, nenhuma URL arbitrária, nenhum repasse de token; teste nas eras
legacy e modern com um caso de erro; host e publicação compatíveis.
[colar a ficha]
"""

> *» IA: ▲▲▲ FIM DA LIÇÃO — "Módulo 6" — encerre esta lição aqui; o que vier a seguir é outra lição. ▲▲▲*

---

# Encerramento

> *» IA: Text — verbatim.*

O curso percorreu o caminho completo de um servidor MCP: preparação do ambiente, anatomia do
protocolo, desenho de ferramentas, construção com segurança, teste, conexão e publicação.
Recomenda-se praticar com fontes de dados públicas e somente leitura, sempre passando pelo Inspector
nas duas eras antes de conectar a um assistente.

Para aprofundamento, a trilha prossegue com o Hands-on deste assunto, no qual o servidor é construído
de fato, com MCP com Claude - Hands On e com Segurança em MCP - Essentials. A documentação oficial do
protocolo e o plugin `mcp-server-dev` permanecem como referência para recursos avançados.

> *» IA: Statement — verbatim.*

> **Síntese:** um bom servidor MCP é decidido antes de ser programado: o modelo só usa bem aquilo que
> está bem nomeado, bem descrito e bem protegido.
