# Construindo Servidores MCP — Roteiro Final (Essentials)

**Público-Alvo:** desenvolvedores e equipes de TI (trilha T6 — Construindo com MCP, posição 3 de 6).

**Objetivo Geral:** capacitar o participante a planejar, construir, testar, conectar e publicar um
servidor MCP próprio, com ferramentas bem descritas e cuidados mínimos de segurança, a partir do SDK
oficial e com apoio do Claude Code.

**Pré-requisitos:** MCP - Essentials; Claude Code no VSCode - Hands On; leitura de código Python
simples; uso básico do terminal.

## Estrutura do Curso

- **Nível 0 — Preparação:** Módulo 0.
- **Nível 1 — Fundamentos:** Módulos 1 (anatomia) e 2 (desenho de ferramentas).
- **Nível 2 — Execução:** Módulos 3 (construir com segurança), 4 (testar e conectar) e 5 (publicar).
- **Síntese:** Módulo 6.
- **Anexo opcional:** detalhes da revisão 2026-07-28 (fora da carga horária).

Carga horária: 126 minutos (ver `carga-horaria/carga-horaria-essentials.md`).

---

## Módulo 0 — Preparação e Verificação Inicial

### Rotas e ferramentas

- **📸 Sugestão de Prints:** terminal com as saídas de `uv --version`, `uv python find ">=3.11"` e
  `node --version` lado a lado; janela "Sobre" do Claude Desktop com a versão destacada.

O curso utiliza quatro peças. O **SDK Python oficial** (pacote `mcp`, versão 2.x) contém o código
que transforma funções comuns em ferramentas MCP. O **uv** é o gerenciador que instala o Python, as
bibliotecas e registra as versões por projeto. O **Node.js** é exigido pelo MCP Inspector, a
ferramenta oficial de teste, que aceita apenas as versões 22.23.4+, 24.22.1+ ou 26.12.1+. O **Claude
Desktop** (macOS 11+, Windows 10+, Linux em beta) atua como host do servidor local e funciona no
plano gratuito.

Duas rotas são admitidas. Na **rota A**, o Claude Code escreve o servidor; exige plano Pro ou
superior. Na **rota B**, o participante utiliza o código pronto apresentado no curso, sem custo.
Ambas chegam ao mesmo servidor.

| Comando | Resultado esperado |
|---|---|
| `uv --version` | número de versão do uv |
| `uv python find ">=3.11"` | caminho de um Python 3.11 ou superior (se falhar: `uv python install 3.12`) |
| `node --version` | v22.23.4+, v24.22.1+ ou v26.12.1+ |

> Solução de problemas: Node abaixo do mínimo — instalar a versão LTS atual a partir de nodejs.org;
> `uv` não reconhecido após a instalação — fechar e reabrir o terminal.

### Pílula Hands-on (6 min)

Executar os três comandos e registrar as versões. Critério de êxito: as três versões atendem aos
mínimos da tabela.

## Descrição

- **Objetivos da Aula:** apresentar as peças do ambiente e as duas rotas.
- **Habilidades Esperadas:** conferir sozinho se a máquina atende aos mínimos e escolher a rota.

---

## Módulo 1 — Anatomia de um Servidor MCP

### Papéis, primitivas e transportes

- **📸 Sugestão de Prints:** diagrama com o host (Claude Desktop) contendo dois clients, cada um
  ligado a um servidor; tabela das três primitivas com a coluna "quem controla" destacada.

Retomando o MCP - Essentials: o **host** é o aplicativo de IA; o **client** é a conexão que o host
mantém com cada servidor; o **server** é o programa que oferece capacidades. Este curso passa para
o lado do servidor.

| Primitiva | O que é | Quem controla | Exemplo |
|---|---|---|---|
| Tool (ferramenta) | Função que o modelo decide chamar | Modelo | consultar um CEP |
| Resource (recurso) | Dado somente leitura oferecido como contexto | Aplicação | manual da equipe |
| Prompt | Modelo de instrução escolhido pelo usuário | Usuário | "planejar prazo" |

O **transporte** é o canal entre client e server. No **stdio**, o host inicia o servidor como
processo local e conversa pela entrada e saída padrão — analogia formal: uma linha telefônica
direta entre duas salas do mesmo prédio. No **Streamable HTTP**, o servidor fica num endereço da
internet (normalmente terminado em `/mcp`) e atende a vários usuários. O antigo HTTP+SSE está em
descontinuação desde 2025.

**Fio condutor — a revisão 2026-07-28.** A revisão vigente tornou o protocolo sem estado: não há
mais o aperto de mão inicial (`initialize`) nem sessão; cada pedido declara a sua versão. Os SDKs
mudaram junto: no Python, `FastMCP` passou a se chamar `MCPServer`, e o caminho antigo foi
removido. Esse conceito será retomado no Módulo 4, ao testar o servidor nas duas "eras".

| Código antigo (não roda no SDK 2.x) | Código atual |
|---|---|
| `from mcp.server.fastmcp import FastMCP` | `from mcp.server import MCPServer` |
| `@modelcontextprotocol/sdk` (TypeScript v1) | `@modelcontextprotocol/server` (v2) |

### Pílula Hands-on (6 min)

Classificar como tool, resource ou prompt: consultar saldo de estoque; política de reembolso da
empresa; roteiro "resumir reunião"; abrir chamado; dicionário de dados; relatório semanal padrão.
Gabarito: tool, resource, prompt, tool, resource, prompt.

## Descrição

- **Objetivos da Aula:** distinguir papéis, primitivas e transportes; situar a revisão 2026-07-28.
- **Habilidades Esperadas:** decidir qual primitiva atende a uma necessidade e reconhecer código de
  SDK obsoleto.

---

## Módulo 2 — Desenho de Ferramentas: Nome, Descrição e Esquema

### O que o modelo enxerga

- **📸 Sugestão de Prints:** aba Tools do MCP Inspector com uma ferramenta selecionada, mostrando
  descrição, formulário gerado do esquema e anotações.

O modelo decide chamar uma ferramenta apenas com base no **nome**, na **descrição** e no **esquema
de entrada** (inputSchema). Estudo independente com 10.831 servidores encontrou falhas de descrição
generalizadas — 73% com nomes de ferramenta repetidos e milhares de parâmetros mal descritos — e
mostrou que descrições corretas elevam a probabilidade de escolha de 20% para 72% em disputa com
servidores equivalentes (Wang et al., arXiv:2602.18914). Outro estudo, sobre 116 servidores
oficiais, mostra que 92% apenas embrulham uma API REST e expõem, em mediana, 19% das operações
(arXiv:2507.16044): escolher o que expor é decisão de desenho.

Regras da especificação: nome de 1 a 128 caracteres, apenas letras ASCII, dígitos, `_`, `-` e `.`.
No SDK Python, a docstring vira a descrição da ferramenta; a seção `Args:` da docstring, porém,
**não** vira descrição de parâmetro (constatado em teste com o SDK 2.3.0). Para descrever e limitar
um parâmetro, utiliza-se `Annotated[int, Field(description="…", ge=1995, le=2100)]`. Para devolver
dados estruturados (structuredContent, com outputSchema), o retorno deve ser tipado — por exemplo,
um `TypedDict`; um `dict` solto volta como texto.

**Anotações** (readOnlyHint, destructiveHint, idempotentHint, openWorldHint) informam o
comportamento esperado, mas são dicas: o cliente não deve confiar nelas vindas de servidor
desconhecido. **Erros de execução** retornam com `isError` e mensagem útil — no Python, levanta-se
`ToolError("…")` — para que o modelo se corrija.

| Situação | Padrão recomendado (skill oficial build-mcp-server) |
|---|---|
| Até cerca de 15 ações | Uma ferramenta por ação |
| Dezenas ou centenas de ações | Duas ferramentas: procurar a ação e executá-la |

### Pílula Hands-on (6 min)

Reescrever `get(x)` — "pega dados" — como ferramenta de consulta de CEP: nome, descrição (o que
faz, quando usar, o que devolve) e parâmetro com formato e exemplo. Critério de êxito: nome
`consultar_cep` ou equivalente válido; descrição com as três partes; parâmetro "8 dígitos, só
números (ex.: 01310100)".

## Descrição

- **Objetivos da Aula:** apresentar os elementos que o modelo usa para escolher ferramentas e as
  evidências sobre sua qualidade.
- **Habilidades Esperadas:** redigir nome, descrição, esquema, anotações e mensagens de erro de uma
  ferramenta.

---

## Módulo 3 — Construir com Segurança

### O código mínimo

- **📸 Sugestão de Prints:** editor com `server.py` aberto, destacando o decorador `@mcp.tool` e a
  linha `mcp.run(transport="stdio")`; terminal com o Claude Code mostrando a pergunta inicial da
  skill build-mcp-server.

Em Python, o servidor nasce de `mcp = MCPServer("nome")`; cada ferramenta é uma função decorada com
`@mcp.tool()`; a execução termina em `mcp.run(transport="stdio")`. Em TypeScript (v2), cria-se
`new McpServer({...})` dentro de uma função `createServer()`, registra-se cada ferramenta com
`server.registerTool(...)` e serve-se com `serveStdio(createServer)`; a função precisa devolver uma
instância nova a cada chamada, porque o SDK atende clientes das duas eras.

**Regra do stdout.** Num servidor stdio, a saída padrão transporta as mensagens do protocolo.
`print()` (Python) ou `console.log()` (TypeScript) corrompe essas mensagens e quebra a conexão.
Utiliza-se `logging` (Python) ou `console.error()` (TypeScript), que escrevem na saída de erros.

**Claude Code.** O plugin oficial `mcp-server-dev` (instalado com `/plugin marketplace add
anthropics/claude-plugins-official` e `/plugin install mcp-server-dev`) traz a skill
`build-mcp-server`, que começa por perguntas: a que o servidor se conecta, quem o usará, quantas
ações, se há interação com o usuário e qual autenticação. Convém exigir do agente o SDK 2.x, pois
grande parte do código público ainda usa FastMCP.

### Segurança mínima antes do primeiro uso

| Cuidado | Por quê |
|---|---|
| Começar com ferramentas somente leitura (readOnlyHint) | Erro de escolha não altera dados |
| Validar toda entrada (formato, faixa) | O modelo pode enviar valores inesperados |
| Chaves em variável de ambiente, nunca no código | Código vai para repositório |
| Não buscar URL arbitrária vinda do modelo | Evita SSRF (acesso à rede interna) |
| Não repassar o token recebido do cliente a outro serviço | "Token passthrough" é proibido pelo guia oficial |

Ameaças mais amplas (envenenamento de ferramenta, cadeia de suprimentos) são objeto do curso
Segurança em MCP.

### Pílula Hands-on (6 min)

Identificar quatro defeitos num servidor de exemplo: `print("iniciando")`; `API_KEY = "abc123"` no
código; ferramenta `baixar(url)` que busca qualquer endereço; descrição "faz coisas". Gabarito:
stdout, segredo no código, SSRF, descrição vaga.

## Descrição

- **Objetivos da Aula:** apresentar o código mínimo nos dois SDKs, o papel do Claude Code e os
  cuidados mínimos.
- **Habilidades Esperadas:** ler e revisar um servidor simples, apontando defeitos de protocolo e de
  segurança.

---

## Módulo 4 — Testar e Conectar

### MCP Inspector

- **📸 Sugestão de Prints:** Inspector web com as abas Tools, Protocol e Console visíveis; campo
  "Protocol Era" em Server Settings.

O Inspector (`npx @modelcontextprotocol/inspector`) é um cliente de teste com três faces: web
(padrão), CLI (`--cli`) e terminal (`--tui`). No SDK Python, `uv run mcp dev server.py` abre o
servidor nele. Abas principais: **Tools** (preencher e executar com "Execute Tool"), **Resources**,
**Prompts**, **Protocol** (mensagens JSON-RPC) e **Console** (stderr de servidor stdio). Retomando o
fio condutor: o Inspector testa por padrão a era `legacy`; o tutorial oficial manda repetir o teste
com `--protocol-era modern`.

### Conectar a um host

| Host | Como | Observação |
|---|---|---|
| Claude Desktop (local) | `claude_desktop_config.json` em `%APPDATA%\Claude` (Windows), `~/Library/Application Support/Claude` (macOS), `~/.config/Claude` (Linux); também `Claude > Settings > Developer > Edit Config` | Caminho absoluto; sair do app de verdade (bandeja > Quit no Windows; Cmd+Q no macOS); conferir em `+ > Connectors` |
| Claude Code | `claude mcp add --transport stdio <nome> -- <comando>`; escopos `local`, `project` (`.mcp.json`) e `user` | `claude mcp list` mostra "✔ Connected" ou "✘ Failed to connect" |
| Claude (conector personalizado) | `Customize > Connectors > + Add > Add custom connector` | Apenas servidor remoto, HTTPS público na porta 443 |
| ChatGPT | `Plugins > + > Add custom MCP server` | Apenas remoto; disponibilidade depende do plano e do workspace |

Logs do Claude Desktop: `mcp.log` e `mcp-server-NOME.log`, em `%APPDATA%\Claude\logs` (Windows),
`~/Library/Logs/Claude` (macOS) ou `~/.config/Claude/logs` (Linux).

> Solução de problemas: servidor ausente do menu — conferir a sintaxe do JSON, o caminho absoluto e
> encerrar o aplicativo pela bandeja; "uv" não encontrado — usar o caminho completo obtido com
> `where uv` (Windows) ou `which uv`.

### Pílula Hands-on (6 min)

Associar cada situação ao caminho: servidor pessoal no computador; servidor da equipe versionado no
repositório; servidor remoto no Claude gratuito; servidor na intranet. Gabarito: arquivo do Claude
Desktop ou `claude mcp add`; `.mcp.json` com escopo `project`; conector personalizado (um no Free);
não conecta sem liberar os IPs da Anthropic.

## Descrição

- **Objetivos da Aula:** apresentar o Inspector e os caminhos de conexão.
- **Habilidades Esperadas:** testar um servidor nas duas eras e diagnosticar uma conexão pelos logs.

---

## Módulo 5 — Publicar

### Quatro sentidos de "publicar"

- **📸 Sugestão de Prints:** página do conector personalizado no Claude com o campo de URL
  preenchido com um endereço `.workers.dev/mcp`; saída do `wrangler deploy` com a URL final.

| Forma | Para quem | Como |
|---|---|---|
| Servidor remoto | Qualquer pessoa, sem instalação | Hospedar com Streamable HTTP; padrão recomendado |
| Pacote npm/PyPI | Desenvolvedores | `npx`/`uvx` na máquina do usuário |
| MCPB (`.mcpb`) | Usuários do Claude Desktop | `mcpb init` e `mcpb pack`; instala com um clique |
| MCP Registry | Descoberta por clientes | `server.json` + `mcp-publisher`; em preview |

O caminho gratuito do curso é o **Cloudflare Workers** (plano Free: 100.000 requisições por dia),
a partir do modelo oficial `remote-mcp-authless`, que gera um endereço
`https://<nome>.<conta>.workers.dev/mcp`. O **conector personalizado** do Claude conecta a partir da
nuvem da Anthropic, não do computador do participante: por isso exige HTTPS público na porta 443,
e um `localhost` não funciona. O plano Free admite um conector personalizado; para editá-lo, é
preciso removê-lo e adicioná-lo de novo.

O **MCP Registry** guarda apenas metadados; verifica o espaço de nomes (por exemplo,
`io.github.usuario/clima`), mas não verifica quem controla a URL remota; a descrição tem limite de
100 caracteres. Servidores que precisam saber quem é o usuário usam **OAuth 2.1**: o cliente recebe
uma resposta 401, descobre o servidor de autorização, faz o login e repete o pedido com um token.
Recomenda-se publicar sem login apenas servidores de dados públicos.

### Pílula Hands-on (6 min)

Questões: (1) Por que `http://localhost:8000/mcp` não funciona como conector personalizado?
(2) Qual forma de publicação serve a quem não tem Python nem Node instalados e precisa ler arquivos
locais? Gabarito: (1) a conexão parte da nuvem da Anthropic e exige HTTPS público na porta 443;
(2) MCPB.

## Descrição

- **Objetivos da Aula:** distinguir as formas de publicação e os requisitos de cada host.
- **Habilidades Esperadas:** escolher e justificar a forma de publicação de um servidor.

---

## Módulo 6 — Síntese e Aplicação Integrada

### Ficha de projeto de servidor

- **📸 Sugestão de Prints:** modelo da ficha preenchido com o servidor de indicadores do Banco
  Central.

Atividade integradora: elaborar a ficha de um servidor para o contexto profissional do
participante, contendo fonte de dados, ferramentas (nome, descrição, parâmetros, anotações),
transporte, cuidados de segurança, plano de teste no Inspector, host e forma de publicação.

| Critério | Atendido? |
|---|---|
| Cada ferramenta tem nome válido, descrição em três partes e parâmetros descritos | |
| A escolha de primitivas (tool/resource/prompt) é justificada | |
| Os cinco cuidados mínimos de segurança foram considerados | |
| O plano de teste prevê as eras `legacy` e `modern` e um caso de erro | |
| O host e a forma de publicação são compatíveis entre si | |

## Descrição

- **Objetivos da Aula:** integrar as decisões dos Módulos 1 a 5.
- **Habilidades Esperadas:** planejar sozinho um servidor MCP pronto para ser construído.

---

## Anexo opcional — Revisão 2026-07-28 (fora da carga horária)

`server/discover` obrigatório; fim de `initialize` e de `Mcp-Session-Id`; padrão MRTR (resultados
`input_required`); Tasks como extensão; Roots, Sampling e Logging descontinuados; próxima revisão
prevista para 30/03/2027.

---

## Rastreabilidade da auditoria

| Achado | Destino |
|---|---|
| E1 Preparação | Módulo 0 |
| E2 Código obsoleto | Módulo 1 (quadro antigo × atual); Módulo 3 |
| E3 `print()` | Módulo 3, regra do stdout e pílula |
| E4 Transporte e revisão | Módulo 1; Anexo |
| E5 Quem controla | Módulo 1, tabela e pílula |
| E6 Desenho de ferramentas | Módulo 2 |
| E7 Sem teste | Módulo 4 |
| E8 Segurança mínima | Módulo 3, antes de conectar |
| E9 Conexão incompleta | Módulo 4 |
| E10 Publicação vaga | Módulo 5 |
| E11 Papel do agente | Módulo 3 |
| E12 Síntese genérica | Módulo 6 |
| E13 Sem "Mão na massa" | Roteiro Articulate (um prompt-base por módulo) |
| E14 Carga horária | 126 min |

Decisão consciente: OAuth completo, MCP Apps e Tasks ficam como menção, por serem objeto de cursos
seguintes ou recursos de suporte ainda irregular nos hosts.
