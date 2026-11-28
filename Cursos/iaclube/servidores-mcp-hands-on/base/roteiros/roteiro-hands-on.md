# Construindo Servidores MCP Para Leigos — Roteiro Final (Hands-on)

**Público-Alvo:** desenvolvedores e equipes de TI (trilha T6 — Construindo com MCP).

**Objetivo Geral:** você vai construir um servidor MCP com dados públicos brasileiros, testá-lo no
MCP Inspector, ligá-lo ao Claude e publicá-lo na internet — e terminar com um segundo servidor,
feito do zero, que o Claude usa para responder sobre inflação.

**Pré-requisitos:** MCP - Essentials; Claude Code no VSCode - Hands On; o Essentials deste assunto;
ler Python simples e usar o terminal.

## Estrutura do Curso

- **Preparação** (7 min).
- **Nível 1 — Construir e testar:** Oficinas 1 e 2.
- **Nível 2 — Conectar e publicar:** Oficinas 3 e 4.
- **Projeto Final:** servidor de indicadores do Banco Central.
- **A Parte dos Dez.**

Carga horária: 116 minutos (ver `carga-horaria/carga-horaria-hands-on.md`), sem contar instalações e
o tempo do deploy.

---

## Antes de Arregaçar as Mangas

### O que é o curso

- **📸 Sugestão de Prints:** pasta `servidor-brasil` aberta no VS Code, com `server.py` e
  `pyproject.toml` visíveis; terminal ao lado com `uv --version` e `node --version`.

Mão na massa do começo ao fim: você não vai ler sobre servidores, vai fazer dois.

**O que você precisa ter aberto agora:**

- Terminal e editor de código (VS Code serve).
- uv instalado (`uv --version` responde).
- Node.js LTS: `node --version` precisa mostrar v22.23.4+, v24.22.1+ ou v26.12.1+ (o Inspector
  exige).
- Claude Desktop (plano Free basta para as Oficinas 1 a 3).
- Rota A: Claude Code (plano Pro ou superior). Rota B: o código pronto deste roteiro (arquivo
  `materiais/server.py`).
- Para a Oficina 4: conta gratuita na Cloudflare.

> 🔑 **Regra de ouro:** servidor que "está rodando" não é servidor que funciona. Só conta o que o
> Inspector chamou e o Claude usou.

### Preparação (7 min)

1. No terminal, crie o projeto: `uv init servidor-brasil`, depois `cd servidor-brasil`.
2. Instale o SDK: `uv add "mcp[cli]"`.
3. Confira a versão: `uv run python -c "import importlib.metadata as m; print(m.version('mcp'))"`
   precisa mostrar 2.x.
4. Rota A: abra o Claude Code na pasta e instale o plugin oficial:
   `/plugin marketplace add anthropics/claude-plugins-official` e `/plugin install mcp-server-dev`.

> Solução de problemas: versão 1.x do `mcp` — rode `uv add "mcp[cli]>=2"`; Node abaixo do mínimo —
> instale a LTS atual de nodejs.org e reabra o terminal.

## Descrição

- **Objetivos da Aula:** preparar o projeto e escolher a rota.
- **Habilidades Esperadas:** criar sozinho um projeto uv com o SDK MCP 2.x.

---

## Oficina 1 — Seu primeiro servidor: consultar CEP

### O problema e o passo a passo

- **📸 Sugestão de Prints:** Inspector web, aba Tools, ferramenta `consultar_cep` selecionada, campo
  `cep` preenchido com `01310100` e o resultado estruturado (rua, bairro, cidade, uf) abaixo do botão
  "Execute Tool".

**Problema:** a equipe de atendimento perde tempo completando endereços. Você vai dar ao Claude uma
ferramenta que consulta CEP na BrasilAPI (pública, sem chave).

1. Rota A: peça ao Claude Code:
   > Crie em server.py um servidor MCP em Python com o SDK oficial mcp 2.x (classe MCPServer, não
   > FastMCP). Uma ferramenta somente leitura, consultar_cep(cep), que consulta
   > https://brasilapi.com.br/api/cep/v2/{cep} e devolve rua, bairro, cidade e uf como TypedDict. O
   > parâmetro deve ter descrição e exigir 8 dígitos (Annotated + Field). CEP não encontrado vira
   > ToolError. Transporte stdio. Nada de print(): logs com logging.
   Rota B: copie para `server.py` a primeira parte de `materiais/server.py` (até `consultar_cep`) e a
   linha final `mcp.run(transport="stdio")`.
2. Leia o que o agente escreveu e confira três pontos: `from mcp.server import MCPServer`;
   `Annotated[str, Field(description=..., pattern=r"^\d{8}$")]`; nenhum `print(`.
3. Abra no Inspector: `uv run mcp dev server.py`. O navegador abre com a URL que traz o token.
4. Na aba **Tools**, escolha `consultar_cep`, digite `01310100` e clique em **Execute Tool**.
5. Repita com `00000000` e com `1234`.

### Deu certo?

`01310100` → Avenida Paulista, Bela Vista, São Paulo, SP. `00000000` → erro "CEP 00000000 não
encontrado.". `1234` → erro de validação (o padrão de 8 dígitos barrou antes de chamar a API).

### Solução de Problemas

| Problema | O que fazer |
|---|---|
| `ImportError: ... fastmcp` | O código é do SDK antigo: troque por `from mcp.server import MCPServer` |
| O Inspector não abre | Confira `node --version` contra os mínimos |
| Erro sem mensagem ("Error executing tool") | Exceção não tratada: transforme o caso em `ToolError("mensagem")` |

### Pílula Hands-on

Descobrir na aba **Protocol** a mensagem `tools/call` enviada e a resposta recebida.

## Descrição

- **Objetivos da Aula:** escrever uma ferramenta com esquema, validação e erro legível; testá-la.
- **Habilidades Esperadas:** criar e testar sozinho uma ferramenta somente leitura sobre uma API
  pública.

---

## Oficina 2 — Mais ferramentas, um prompt e um recurso

### O problema e o passo a passo

- **📸 Sugestão de Prints:** aba Prompts do Inspector com `planejar_prazo` preenchido; terminal com a
  saída do Inspector CLI listando `consultar_cep` e `listar_feriados`.

**Problema:** o time de projetos quer prazos que considerem feriados nacionais.

1. Acrescente `listar_feriados(ano)` sobre `https://brasilapi.com.br/api/feriados/v1/{ano}`, com o
   ano entre 1900 e 2199 descrito em `Field`, e retorno `list[Feriado]` (`data`, `nome`).
2. Acrescente o prompt `planejar_prazo(ano, tarefa)` com `@mcp.prompt()` e o recurso
   `ajuda://como-usar` com `@mcp.resource(...)` (Rota B: copie de `materiais/server.py`).
3. Teste no Inspector web: aba **Tools** (`listar_feriados`, ano 2026), aba **Prompts**
   (`planejar_prazo`), aba **Resources** (`ajuda://como-usar`).
4. Teste nas duas eras pelo Inspector CLI:
   `npx @modelcontextprotocol/inspector --cli uv --directory . run server.py --protocol-era modern --method tools/list`
   e o mesmo com `--protocol-era legacy`.

> 💡 Dica: a seção `Args:` da docstring não vira descrição do parâmetro. Quem descreve parâmetro é o
> `Field(description=...)`.

### Deu certo?

2026 → 14 feriados, o primeiro `2026-01-01` "Confraternização mundial". As duas eras listam as duas
ferramentas.

### Solução de Problemas

| Problema | O que fazer |
|---|---|
| Uma era lista e a outra não | Atualize o `mcp` (`uv add "mcp[cli]>=2"`) |
| `structuredContent` vazio | O retorno está como `dict` solto: tipifique com `TypedDict` ou `list[...]` |
| Ano 26 aceito | Falta `ge=1900, le=2199` no `Field` |

## Descrição

- **Objetivos da Aula:** usar as três primitivas e testar nas duas eras.
- **Habilidades Esperadas:** acrescentar ferramenta, prompt e recurso e testá-los sem ajuda.

---

## Oficina 3 — Ligue ao Claude

### O problema e o passo a passo

- **📸 Sugestão de Prints:** Claude Desktop com o menu `+ > Connectors` aberto mostrando
  `servidor-brasil`; janela de aprovação de ferramenta; saída de `claude mcp list` com
  "✔ Connected".

**Problema:** o servidor só serve se um assistente usar.

1. Descubra o caminho absoluto da pasta (`pwd` no macOS/Linux; `cd` no Prompt de Comando).
2. Abra o arquivo de configuração: `Claude > Settings > Developer > Edit Config`
   (Windows: `%APPDATA%\Claude\claude_desktop_config.json`; macOS:
   `~/Library/Application Support/Claude/claude_desktop_config.json`).
3. Escreva (troque o caminho; no Windows use `/` ou `\\`):
   ```json
   {
     "mcpServers": {
       "servidor-brasil": {
         "command": "uv",
         "args": ["--directory", "C:/Users/SEU_USUARIO/servidor-brasil", "run", "server.py"]
       }
     }
   }
   ```
4. Saia do Claude de verdade (Windows: ícone na bandeja > Quit; macOS: Cmd+Q) e abra de novo.
5. Confira em `+ > Connectors` que `servidor-brasil` aparece.
6. Rode o conjunto de avaliação (abaixo), aprovando cada chamada.
7. Rota A: ligue também ao Claude Code:
   `claude mcp add --transport stdio servidor-brasil -- uv --directory C:/Users/SEU_USUARIO/servidor-brasil run server.py`
   e confira com `claude mcp list`.

| Pedido | Deve chamar | Gabarito |
|---|---|---|
| Qual é o endereço do CEP 01310100? | `consultar_cep` | Avenida Paulista, Bela Vista, São Paulo-SP |
| Quantos feriados nacionais de 2026 caem numa segunda-feira? | `listar_feriados` | 4: 16/02, 07/09, 12/10, 02/11 |
| Algum feriado nacional de 2026 cai no domingo? | `listar_feriados` | 05/04 (Páscoa) e 15/11 (Proclamação da República) |
| Complete o endereço do CEP 00000000. | `consultar_cep` | Informa que o CEP não foi encontrado |
| Qual é a capital da França? | nenhuma | Responde sem ferramenta |

### Deu certo?

Os quatro primeiros pedidos chamaram a ferramenta certa e bateram com o gabarito; o quinto não chamou
nenhuma. No Claude Code, `claude mcp list` mostra `✔ Connected`.

### Solução de Problemas

| Problema | O que fazer |
|---|---|
| Servidor não aparece | JSON inválido, caminho relativo ou app só minimizado; veja `mcp.log` em `%APPDATA%\Claude\logs` |
| "uv" não encontrado | Use o caminho completo (`where uv` / `which uv`) no campo `command` |
| `✘ Failed to connect` no Claude Code | Leia o detalhe em `claude mcp get servidor-brasil` |

### Pílula Hands-on

Abrir `mcp-server-servidor-brasil.log` e achar a linha do `logging` registrada pela consulta de CEP.

## Descrição

- **Objetivos da Aula:** conectar o servidor local ao Claude Desktop e ao Claude Code e avaliar a
  escolha de ferramentas.
- **Habilidades Esperadas:** configurar um host, diagnosticar pelos logs e montar um conjunto de
  avaliação.

---

## Oficina 4 — Publique na internet

### O problema e o passo a passo

- **📸 Sugestão de Prints:** saída do `wrangler deploy` com a URL `.workers.dev`; tela
  `Customize > Connectors > Add custom connector` com nome e URL preenchidos e "No sign in" marcado.

**Problema:** um colega quer usar a consulta de CEP no Claude dele, sem instalar nada.

1. Crie o projeto remoto a partir do modelo oficial:
   `npm create cloudflare@latest -- servidor-brasil-remoto --template=cloudflare/ai/demos/remote-mcp-authless`
   (responda **No** para AGENTS.md, git e deploy).
2. Em `src/index.ts`, troque as ferramentas de exemplo pela versão TypeScript de `consultar_cep`
   (Rota A: peça ao Claude Code "porte consultar_cep para este modelo, com z.string().regex e
   isError quando o CEP não existir"; Rota B: copie o bloco abaixo).
3. Confira os tipos: `npm run type-check`.
4. Rode localmente: `npm start` e teste:
   `npx @modelcontextprotocol/inspector --cli http://localhost:8788/mcp --transport http --method tools/list`.
5. Publique: `npx wrangler@latest deploy` (na primeira vez, o navegador pede login na Cloudflare).
   Anote a URL `https://servidor-brasil-remoto.<sua-conta>.workers.dev/mcp`.
6. No Claude: `Customize > Connectors > + Add > Add custom connector` → nome "Servidor Brasil" → URL →
   **Continue** → **Continue** → Authentication: **No sign in** → **Add**.
7. Numa conversa: `+ > Connectors` → ligue "Servidor Brasil" → pergunte o endereço do CEP 01310100.

```typescript
server.registerTool(
  "consultar_cep",
  {
    description: "Consulta um CEP brasileiro e devolve rua, bairro, cidade e UF.",
    inputSchema: z.object({
      cep: z.string().regex(/^\d{8}$/).describe("CEP com 8 dígitos, só números (ex.: 01310100)"),
    }),
  },
  async ({ cep }) => {
    const r = await fetch(`https://brasilapi.com.br/api/cep/v2/${cep}`);
    if (!r.ok) {
      return { content: [{ type: "text", text: `CEP ${cep} não encontrado.` }], isError: true };
    }
    const d = (await r.json()) as { street: string; neighborhood: string; city: string; state: string };
    return { content: [{ type: "text", text: `${d.street}, ${d.neighborhood}, ${d.city}-${d.state}` }] };
  },
);
```

> ⚠️ Cuidado: este servidor fica público e sem login. Só publique assim ferramentas somente leitura
> sobre dados públicos.

### Deu certo?

O Claude chamou `consultar_cep` pelo conector e respondeu "Avenida Paulista, Bela Vista, São
Paulo-SP".

### Solução de Problemas

| Problema | O que fazer |
|---|---|
| Conector não conecta | A URL precisa ser HTTPS pública e terminar em `/mcp`; `localhost` nunca funciona |
| Free já tem um conector personalizado | Remova o antigo em `Customize > Connectors` (o Free admite um) |
| Abrir a URL no navegador dá erro | Normal: `/mcp` espera um cliente MCP, não um navegador |

## Descrição

- **Objetivos da Aula:** publicar um servidor remoto gratuito e conectá-lo como conector.
- **Habilidades Esperadas:** fazer deploy e cadastrar o conector sem ajuda.

---

## Projeto Final — Servidor de indicadores do Banco Central

### A missão

- **📸 Sugestão de Prints:** Inspector com `ipca_acumulado` retornando `acumulado_pct: 4.26`;
  conversa no Claude respondendo o IPCA de 2025.

A área financeira quer perguntar ao Claude sobre inflação oficial. Construa do zero o servidor
`indicadores-bcb` com `ipca_mensal(ano)` e `ipca_acumulado(ano)` sobre a série 433 do SGS
(`https://api.bcb.gov.br/dados/serie/bcdata.sgs.433/dados?formato=json&dataInicial=01/01/{ano}&dataFinal=31/12/{ano}`),
saída estruturada, anos de 1995 a 2100, e erro legível quando o Banco Central não tiver dados
(ele responde HTTP 404).

1. Planeje: nomes, descrições, parâmetros, anotações (ficha do Módulo 6 do Essentials).
2. Construa (Rota A com o Claude Code e a skill `build-mcp-server`; Rota B a partir das Oficinas 1–2).
3. Teste no Inspector nas duas eras, com um caso de sucesso e um de erro (ano 2027).
4. Conecte ao Claude Desktop ou ao Claude Code.
5. Rode três pedidos de avaliação e um negativo.

Gabarito (conferido em 28/11/2026): IPCA acumulado de 2025 = 4,26% (igual à série 13522 do BCB em
dez/2025); maior mês de 2025 = fevereiro, 1,31%; único mês negativo = agosto, −0,11%; 2027 → erro "O
Banco Central não tem dados do IPCA para 2027." Código de referência:
`materiais/projeto-final-gabarito-indicadores.py`.

### Como saber que terminou

- [ ] `tools/list` mostra as duas ferramentas com descrição e parâmetro descrito.
- [ ] `ipca_acumulado(2025)` devolve 4,26 em `structuredContent`.
- [ ] Ano 2027 devolve erro legível; ano 1990 é barrado pela validação.
- [ ] As eras `legacy` e `modern` listam as ferramentas.
- [ ] O Claude respondeu os três pedidos com a ferramenta certa e não chamou nenhuma no negativo.
- [ ] Nenhum `print(` e nenhuma chave no código.

## Descrição

- **Objetivos da Aula:** integrar planejar, construir, testar e conectar num servidor novo.
- **Habilidades Esperadas:** entregar sozinho um servidor MCP funcional sobre uma API pública.

---

## A Parte dos Dez — Hábitos de quem constrói servidor

1. Comece pela ficha (o que expõe, para quem), não pelo código.
2. Nome sem espaço, descrição em três partes: o que faz, quando usar, o que devolve.
3. Descreva parâmetro com `Field(description=...)`, não com a docstring.
4. Retorno tipado gera saída estruturada.
5. Erro tem mensagem: `ToolError`, nunca exceção solta.
6. Em stdio, nada de `print()`.
7. Teste no Inspector antes do Claude, e nas duas eras.
8. Monte um conjunto de avaliação com pedidos que *não* devem chamar ferramenta.
9. Somente leitura primeiro; escrita só com aprovação e com estudo do curso Segurança em MCP.
10. Desconfie de tutorial com `FastMCP` do SDK oficial ou `@modelcontextprotocol/sdk`: é a geração anterior.

## Conseguiu! E agora?

Dois servidores, um deles na internet. O próximo passo da trilha é MCP com Claude - Hands On
(fluxos de trabalho com conectores) e, depois, Segurança em MCP. Desafios para continuar: empacotar
o servidor local como `.mcpb` (`mcpb init` e `mcpb pack`) e registrá-lo no MCP Registry com
`mcp-publisher`.

---

## Rastreabilidade da auditoria

| Achado | Destino |
|---|---|
| H1 Preparação | Antes de Arregaçar, Preparação |
| H2 Código obsoleto | Preparação (SDK 2.x); Oficina 1, passo 2; Parte dos Dez, item 10 |
| H3 Sem problema real | Oficinas 1 e 2 (BrasilAPI) |
| H4 Sem teste | Oficinas 1 e 2 (Inspector web e CLI, duas eras) |
| H5 Descrições e erros | Oficinas 1 e 2 (`Field`, `ToolError`, `TypedDict`) |
| H6 Conexão | Oficina 3 |
| H7 Publicação | Oficina 4 (Workers + conector); MCPB e Registry em "E agora?" |
| H8 Gabaritos | Todas (conferidos em 28/11/2026) |
| H9 Segurança mínima | Regra de ouro; Oficina 4 (⚠️); Parte dos Dez |
| H10 Projeto Final fraco | Projeto Final BCB com checklist |
| H11 Se travar / Quer ir além | Tabelas reais; três desafios por oficina no roteiro Articulate |
| H12 Carga horária | 116 min |

Decisão consciente: ChatGPT como host ficou de fora das oficinas (depende de plano e política de
workspace sem tabela pública); aparece no Essentials como caminho de conexão.
