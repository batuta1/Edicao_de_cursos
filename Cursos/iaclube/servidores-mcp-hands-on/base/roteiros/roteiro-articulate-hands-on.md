# Construindo Servidores MCP Para Leigos — Curso Hands-on

> *» IA: Cover — título e subtítulo; preservar verbatim; não traduzir "MCP", "Claude", "Claude Code", "Inspector", "SDK" nem nomes de comandos e de código.*

*Em menos de duas horas, você vai construir dois servidores MCP com dados públicos do Brasil, testar
cada ferramenta, ligar tudo ao Claude e deixar um deles no ar, na internet, de graça.*

# Antes de Arregaçar as Mangas

> *» IA: Text — parágrafo verbatim.*

Aqui você não lê sobre servidores: você faz dois. Um consulta CEP e feriados na BrasilAPI; o outro
calcula a inflação oficial com dados do Banco Central. Duração: 116 minutos, sem contar instalações e
a espera do deploy.

> *» IA: Checklist — itens verbatim; preservar os comandos.*

**O que você precisa ter aberto agora:**

- Terminal e um editor de código (o VS Code serve).
- uv instalado: `uv --version` responde.
- Node.js LTS: `node --version` mostra v22.23.4+, v24.22.1+ ou v26.12.1+ (o Inspector exige).
- Claude Desktop (o plano Free basta para as Oficinas 1 a 3).
- Rota A: Claude Code (plano Pro ou superior). Rota B: o código pronto deste curso.
- Para a Oficina 4: uma conta gratuita na Cloudflare.

> *» IA: Statement — preservar o emoji.*

> 🔑 **Regra de ouro:** servidor que "está rodando" não é servidor que funciona. Só conta o que o
> Inspector chamou e o Claude usou.

> *» IA: Process — preparação em quatro passos; preservar os comandos.*

**Preparação (7 min)**

1. No terminal: `uv init servidor-brasil` e depois `cd servidor-brasil`.
2. Instale o SDK oficial: `uv add "mcp[cli]"`.
3. Confira a versão: `uv run python -c "import importlib.metadata as m; print(m.version('mcp'))"` →
   precisa começar com 2.
4. Rota A: abra o Claude Code na pasta e rode `/plugin marketplace add anthropics/claude-plugins-official`
   e `/plugin install mcp-server-dev`.

> *» IA: Statement — preservar o emoji.*

> 💡 Dica: se aparecer versão 1.x, rode `uv add "mcp[cli]>=2"`. Tutorial com `FastMCP` do SDK
> oficial é da geração anterior: não copie.

# O Mapa da Mão na Massa

> *» IA: Table — verbatim.*

| Oficina | O problema que você vai resolver | Tempo |
|---|---|---|
| 1 | Dar ao Claude uma consulta de CEP que não aceita lixo | 22 min |
| 2 | Somar feriados, um prompt e um recurso, testando nas duas eras | 16 min |
| 3 | Ligar o servidor ao Claude e provar que ele escolhe a ferramenta certa | 19 min |
| 4 | Pôr o servidor na internet e usá-lo como conector | 24 min |
| Projeto Final | Construir do zero um servidor de inflação oficial | 28 min |

> *» IA: Text — frase verbatim.*

As oficinas vão em sequência; cada uma termina com algo que o Inspector ou o Claude comprovam.

---

# Oficina 1 — Seu primeiro servidor: consultar CEP

> *» IA: ▼▼▼ INÍCIO DA LIÇÃO — "Oficina 1" — todo o conteúdo até o ▲▲▲ FIM correspondente é UMA única lição no Rise; não dividir nem fundir, mesmo que haja blocos de código no meio. ▼▼▼*

### 🎯 O Problema

> *» IA: Text — verbatim.*

A equipe de atendimento perde tempo completando endereço. Você vai dar ao Claude uma ferramenta que
consulta o CEP na BrasilAPI (pública, sem chave) — e que recusa CEP mal digitado antes de gastar
uma chamada.

### 🧰 O que você vai usar

> *» IA: List — verbatim.*

- A pasta `servidor-brasil` da preparação.
- O Claude Code (rota A) ou o código abaixo (rota B).
- O MCP Inspector, que abre no navegador.

### 👐 Mão na massa

> *» IA: Process — passos verbatim; preservar os comandos, o texto citado e os breadcrumbs; manter blocos de código sem alteração.*

1. Rota A: peça ao Claude Code:
   > Crie em server.py um servidor MCP em Python com o SDK oficial mcp 2.x (classe MCPServer, não
   > FastMCP). Uma ferramenta somente leitura, consultar_cep(cep), que consulta
   > https://brasilapi.com.br/api/cep/v2/{cep} e devolve rua, bairro, cidade e uf como TypedDict. O
   > parâmetro deve ter descrição e exigir 8 dígitos (Annotated + Field). CEP não encontrado vira
   > ToolError. Transporte stdio. Nada de print(): logs com logging.

   Rota B: crie `server.py` com o código do bloco abaixo.
2. Leia o arquivo e confira três coisas: `from mcp.server import MCPServer`; o `Field(...)` com
   `pattern`; nenhum `print(`.
3. Abra no Inspector: `uv run mcp dev server.py`. O navegador abre sozinho, com uma URL que traz um
   token.
4. Vá em `MCP Inspector > Tools > consultar_cep`, digite `01310100` e clique em **Execute Tool**.
5. Repita com `00000000` e depois com `1234`.
6. Abra `MCP Inspector > Protocol` e ache a mensagem `tools/call` que levou o CEP e a resposta que
   voltou com `structuredContent`.

> *» IA: Statement — código verbatim; manter o bloco de código sem alteração.*

```python
import logging
from typing import Annotated, TypedDict

import httpx2
from pydantic import Field
from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError
from mcp.types import ToolAnnotations

logger = logging.getLogger(__name__)
mcp = MCPServer("servidor-brasil")
SO_LEITURA = ToolAnnotations(readOnlyHint=True, openWorldHint=True)


class Endereco(TypedDict):
    rua: str
    bairro: str
    cidade: str
    uf: str


@mcp.tool(annotations=SO_LEITURA)
async def consultar_cep(
    cep: Annotated[str, Field(description="CEP com 8 dígitos, só números (ex.: 01310100)", pattern=r"^\d{8}$")],
) -> Endereco:
    """Consulta um CEP brasileiro e devolve rua, bairro, cidade e UF. Use quando precisar completar um endereço."""
    logger.info("consultando CEP %s", cep)
    async with httpx2.AsyncClient() as cliente:
        resposta = await cliente.get(f"https://brasilapi.com.br/api/cep/v2/{cep}", timeout=20)
    if resposta.status_code != 200:
        raise ToolError(f"CEP {cep} não encontrado.")
    d = resposta.json()
    return {"rua": d["street"], "bairro": d["neighborhood"], "cidade": d["city"], "uf": d["state"]}


if __name__ == "__main__":
    mcp.run(transport="stdio")
```

> *» IA: Statement — preservar o emoji.*

> 🤓 Curiosidade técnica: `httpx2` já vem com o SDK, então não precisa instalar nada além do
> `mcp[cli]`.

### ✅ Deu certo?

> *» IA: Statement — verbatim; preservar o emoji e os breadcrumbs.*

🏁 Ponto de controle: em `MCP Inspector > Tools`, `01310100` devolve Avenida Paulista, Bela Vista,
São Paulo, SP; `00000000` devolve o erro "CEP 00000000 não encontrado."; `1234` é barrado pela
validação.

### 🚑 Se travar

> *» IA: Accordion — um item por linha da tabela; verbatim.*

| Problema | O que fazer |
|---|---|
| `ImportError` citando `fastmcp` | É código da geração anterior: troque por `from mcp.server import MCPServer` |
| O Inspector não abre | Confira `node --version` contra os mínimos e reabra o terminal |
| Erro só com "Error executing tool", sem mensagem | Alguma exceção escapou: trate o caso com `ToolError("mensagem")` |

### 🚀 Quer ir além?

> *» IA: Accordion — marcado como OPCIONAL; três itens verbatim.*

1. Crie `consultar_banco(codigo)` sobre `https://brasilapi.com.br/api/banks/v1/{codigo}`. Validação:
   o código 1 devolve "Banco do Brasil S.A."
2. Depois de consultar um CEP, abra `MCP Inspector > Console` e ache a linha do `logger.info`.
   Validação: "consultando CEP 01310100" aparece no Console, e a ferramenta continua respondendo.
3. Faça a ferramenta aceitar CEP com hífen: troque o `pattern` por `^\d{5}-?\d{3}$` e remova o
   hífen antes de chamar a API. Validação: `01310-100` devolve Avenida Paulista.

> *» IA: ▲▲▲ FIM DA LIÇÃO — "Oficina 1" — encerre esta lição aqui; o que vier a seguir é outra lição. ▲▲▲*

---

# Oficina 2 — Mais ferramentas, um prompt e um recurso

> *» IA: ▼▼▼ INÍCIO DA LIÇÃO — "Oficina 2" — todo o conteúdo até o ▲▲▲ FIM correspondente é UMA única lição no Rise; não dividir nem fundir, mesmo que haja blocos de código no meio. ▼▼▼*

### 🎯 O Problema

> *» IA: Text — verbatim.*

O time de projetos quer prazos que considerem os feriados nacionais. Você vai acrescentar uma
segunda ferramenta, um prompt pronto e um recurso de ajuda — e provar que o servidor funciona com
clientes novos e antigos.

### 🧰 O que você vai usar

> *» IA: List — verbatim.*

- O `server.py` da Oficina 1.
- O Inspector web e o Inspector CLI.

### 👐 Mão na massa

> *» IA: Process — passos verbatim; preservar os comandos e os breadcrumbs; manter blocos de código sem alteração.*

1. Acrescente ao `server.py`, antes da linha `if __name__ == "__main__":`, o bloco abaixo (rota A:
   peça ao Claude Code exatamente isso, descrevendo os três itens).
2. Teste no Inspector web: `MCP Inspector > Tools > listar_feriados` com ano `2026`;
   `MCP Inspector > Prompts > planejar_prazo` com ano `2026` e uma tarefa;
   `MCP Inspector > Resources > ajuda://como-usar`.
3. Teste nas duas eras do protocolo:
   `npx @modelcontextprotocol/inspector --cli uv --directory . run server.py --protocol-era modern --method tools/list`
   e o mesmo comando com `--protocol-era legacy`.

> *» IA: Statement — código verbatim; manter o bloco de código sem alteração.*

```python
class Feriado(TypedDict):
    data: str
    nome: str


@mcp.tool(annotations=SO_LEITURA)
async def listar_feriados(
    ano: Annotated[int, Field(description="Ano com quatro dígitos (ex.: 2026)", ge=1900, le=2199)],
) -> list[Feriado]:
    """Lista os feriados nacionais do Brasil em um ano, com data (AAAA-MM-DD) e nome."""
    async with httpx2.AsyncClient() as cliente:
        resposta = await cliente.get(f"https://brasilapi.com.br/api/feriados/v1/{ano}", timeout=20)
    if resposta.status_code != 200:
        raise ToolError(f"Não consegui obter os feriados de {ano}.")
    return [{"data": f["date"], "nome": f["name"]} for f in resposta.json()]


@mcp.prompt()
def planejar_prazo(ano: str, tarefa: str) -> str:
    """Planeja o prazo de uma tarefa levando em conta os feriados nacionais do ano."""
    return (f"Use a ferramenta listar_feriados para o ano {ano} e proponha um cronograma "
            f"para a tarefa: {tarefa}. Aponte os feriados que caem em dia útil.")


@mcp.resource("ajuda://como-usar")
def como_usar() -> str:
    """Explica o que este servidor faz."""
    return "Servidor somente leitura com CEP e feriados nacionais (fonte: BrasilAPI)."
```

> *» IA: Statement — preservar o emoji.*

> 💡 Dica: a seção `Args:` da docstring não vira descrição do parâmetro. Quem descreve parâmetro é o
> `Field(description=...)` — confira no formulário do Inspector.

### ✅ Deu certo?

> *» IA: Statement — verbatim; preservar o emoji.*

🏁 Ponto de controle: `listar_feriados(2026)` devolve 14 feriados, o primeiro "2026-01-01 —
Confraternização mundial"; as eras `modern` e `legacy` listam `consultar_cep` e `listar_feriados`.

### 🚑 Se travar

> *» IA: Accordion — um item por linha da tabela; verbatim.*

| Problema | O que fazer |
|---|---|
| Uma era lista as ferramentas e a outra não | Atualize o SDK: `uv add "mcp[cli]>=2"` |
| O resultado vem só como texto, sem estrutura | O retorno está como `dict` solto: use `TypedDict` ou `list[...]` |
| O ano 26 é aceito | Faltou `ge=1900, le=2199` no `Field` |

### 🚀 Quer ir além?

> *» IA: Accordion — marcado como OPCIONAL; três itens verbatim.*

1. Crie `feriados_em_dia_util(ano)`, que devolve só os que caem de segunda a sexta. Validação: 2026
   devolve 12.
2. Transforme a ajuda num recurso com parâmetro, `ajuda://{topico}`. Validação: ele aparece na lista
   de modelos de recurso do Inspector.
3. Rode `--method tools/call --tool-name listar_feriados --tool-arg ano=2026` no Inspector CLI.
   Validação: a resposta traz os 14 feriados em JSON.

> *» IA: ▲▲▲ FIM DA LIÇÃO — "Oficina 2" — encerre esta lição aqui; o que vier a seguir é outra lição. ▲▲▲*

---

# Oficina 3 — Ligue ao Claude

> *» IA: ▼▼▼ INÍCIO DA LIÇÃO — "Oficina 3" — todo o conteúdo até o ▲▲▲ FIM correspondente é UMA única lição no Rise; não dividir nem fundir, mesmo que haja blocos de código no meio. ▼▼▼*

### 🎯 O Problema

> *» IA: Text — verbatim.*

Servidor só serve se um assistente usar. Você vai ligar o seu ao Claude Desktop (e ao Claude Code, na
rota A) e provar, com um conjunto de pedidos, que o Claude escolhe a ferramenta certa — e não chama
nenhuma quando não deve.

### 🧰 O que você vai usar

> *» IA: List — verbatim.*

- Claude Desktop (plano Free serve).
- Claude Code (rota A).
- O caminho absoluto da pasta `servidor-brasil`.

### 👐 Mão na massa

> *» IA: Process — passos verbatim; preservar os breadcrumbs, os caminhos e os comandos; manter blocos de código sem alteração.*

1. Descubra o caminho absoluto da pasta: `pwd` (macOS/Linux) ou `cd` (Prompt de Comando do Windows).
2. Abra o arquivo de configuração: `Claude > Settings > Developer > Edit Config`. Ele fica em
   `%APPDATA%\Claude\claude_desktop_config.json` (Windows) ou
   `~/Library/Application Support/Claude/claude_desktop_config.json` (macOS).
3. Escreva o bloco abaixo, trocando o caminho pelo seu (no Windows, use `/` ou `\\`).
4. Feche o Claude de verdade: no Windows, ícone na bandeja do sistema > **Quit**; no macOS, Cmd+Q.
   Abra de novo.
5. Confira em `Claude Desktop > + > Connectors` que `servidor-brasil` aparece.
6. Faça os cinco pedidos da tabela, aprovando cada chamada de ferramenta.
7. Abra `mcp-server-servidor-brasil.log` na pasta de logs e ache a linha "consultando CEP".
8. Rota A: ligue também ao Claude Code:
   `claude mcp add --transport stdio servidor-brasil -- uv --directory C:/Users/SEU_USUARIO/servidor-brasil run server.py`
   e confira com `claude mcp list`.

> *» IA: Statement — código verbatim; manter o bloco de código sem alteração.*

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

> *» IA: Table — verbatim.*

| Pedido | Deve chamar | Gabarito |
|---|---|---|
| Qual é o endereço do CEP 01310100? | `consultar_cep` | Avenida Paulista, Bela Vista, São Paulo-SP |
| Quantos feriados nacionais de 2026 caem numa segunda-feira? | `listar_feriados` | 4: 16/02, 07/09, 12/10 e 02/11 |
| Algum feriado nacional de 2026 cai no domingo? | `listar_feriados` | 05/04 (Páscoa) e 15/11 (Proclamação da República) |
| Complete o endereço do CEP 00000000. | `consultar_cep` | Informa que o CEP não foi encontrado |
| Qual é a capital da França? | nenhuma | Responde sem chamar ferramenta |

> *» IA: Statement — preservar o emoji.*

> 📌 Não esqueça: fechar a janela não fecha o Claude Desktop. Sem sair pela bandeja (ou Cmd+Q), a
> configuração nova não é lida.

### ✅ Deu certo?

> *» IA: Statement — verbatim; preservar o emoji.*

🏁 Ponto de controle: os quatro primeiros pedidos chamaram a ferramenta certa e bateram com o
gabarito; o quinto não chamou nenhuma. Na rota A, `claude mcp list` mostra `✔ Connected`.

### 🚑 Se travar

> *» IA: Accordion — um item por linha da tabela; verbatim.*

| Problema | O que fazer |
|---|---|
| O servidor não aparece em Connectors | JSON inválido, caminho relativo ou app só minimizado; leia `mcp.log` em `%APPDATA%\Claude\logs` (Windows) ou `~/Library/Logs/Claude` (macOS) |
| "uv" não encontrado no log | Ponha o caminho completo do uv no campo `command` (`where uv` no Windows; `which uv` no macOS) |
| `✘ Failed to connect` no Claude Code | Leia o detalhe com `claude mcp get servidor-brasil` |

### 🚀 Quer ir além?

> *» IA: Accordion — marcado como OPCIONAL; três itens verbatim.*

1. Piore de propósito a descrição de `listar_feriados` para "lista coisas", reinicie o Claude e
   refaça os pedidos 2 e 3. Validação: você registra se o Claude ainda escolhe a ferramenta e
   restaura a descrição boa.
2. Use o prompt pelo menu: `Claude Desktop > + > Connectors > servidor-brasil > planejar_prazo`.
   Validação: o Claude chama `listar_feriados` antes de propor o cronograma.
3. Rota A: repita o `claude mcp add` com `--scope project`. Validação: aparece na pasta um arquivo
   `.mcp.json` com o servidor, pronto para ir ao repositório da equipe.

> *» IA: ▲▲▲ FIM DA LIÇÃO — "Oficina 3" — encerre esta lição aqui; o que vier a seguir é outra lição. ▲▲▲*

---

# Oficina 4 — Publique na internet

> *» IA: ▼▼▼ INÍCIO DA LIÇÃO — "Oficina 4" — todo o conteúdo até o ▲▲▲ FIM correspondente é UMA única lição no Rise; não dividir nem fundir, mesmo que haja blocos de código no meio. ▼▼▼*

### 🎯 O Problema

> *» IA: Text — verbatim.*

Um colega quer a consulta de CEP no Claude dele, sem instalar nada. Você vai publicar a ferramenta
na Cloudflare (plano gratuito) e cadastrá-la como conector personalizado.

### 🧰 O que você vai usar

> *» IA: List — verbatim.*

- Node.js e uma conta gratuita na Cloudflare.
- O modelo oficial de servidor remoto sem login da Cloudflare (TypeScript).
- O Claude (web ou Desktop).

### 👐 Mão na massa

> *» IA: Process — passos verbatim; preservar os comandos e os breadcrumbs; manter blocos de código sem alteração.*

1. Crie o projeto remoto:
   `npm create cloudflare@latest -- servidor-brasil-remoto --template=cloudflare/ai/demos/remote-mcp-authless`
   e responda **No** para AGENTS.md, para git e para o deploy. Depois, `cd servidor-brasil-remoto`.
2. Abra `src/index.ts` e, dentro de `createServer()`, troque as ferramentas de exemplo (`add` e
   `calculate`) pelo bloco abaixo. Rota A: peça ao Claude Code "porte consultar_cep para este
   modelo, com z.string().regex e isError quando o CEP não existir".
3. Confira os tipos: `npm run type-check`.
4. Rode localmente com `npm start` e, em outro terminal, teste:
   `npx @modelcontextprotocol/inspector --cli http://localhost:8788/mcp --transport http --method tools/list`.
5. Publique: `npx wrangler@latest deploy`. Na primeira vez, o navegador pede para entrar na
   Cloudflare. Anote a URL `https://servidor-brasil-remoto.<sua-conta>.workers.dev/mcp`.
6. No Claude: `Customize > Connectors > + Add > Add custom connector` → nome "Servidor Brasil" → URL
   → **Continue** → **Continue** → em Authentication, **No sign in** → **Add**.
7. Numa conversa: `+ > Connectors` → ligue "Servidor Brasil" → pergunte o endereço do CEP 01310100.

> *» IA: Statement — código verbatim; manter o bloco de código sem alteração.*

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

> *» IA: Statement — preservar o emoji.*

> ⚠️ Cuidado: este servidor fica público e sem login. Publique assim só ferramentas somente leitura
> sobre dados públicos.

### ✅ Deu certo?

> *» IA: Statement — verbatim; preservar o emoji.*

🏁 Ponto de controle: na conversa, o Claude chamou `consultar_cep` pelo conector "Servidor Brasil" e
respondeu "Avenida Paulista, Bela Vista, São Paulo-SP".

### 🚑 Se travar

> *» IA: Accordion — um item por linha da tabela; verbatim.*

| Problema | O que fazer |
|---|---|
| O conector não conecta | A URL precisa ser HTTPS pública e terminar em `/mcp`; `localhost` nunca funciona, porque a conexão parte da nuvem da Anthropic |
| O plano Free já tem um conector personalizado | Remova o antigo em `Customize > Connectors` (o Free admite um) |
| Abrir a URL no navegador dá erro | É normal: `/mcp` espera um cliente MCP, não um navegador |

### 🚀 Quer ir além?

> *» IA: Accordion — marcado como OPCIONAL; três itens verbatim.*

1. Porte também `listar_feriados` para o servidor remoto e publique de novo. Validação: o Claude
   responde quantos feriados de 2026 caem numa segunda-feira (4).
2. Empacote o servidor local da Oficina 3 como MCPB: `npm install -g @anthropic-ai/mcpb`, depois
   `mcpb init` e `mcpb pack` na pasta. Validação: abrir o `.mcpb` no Claude Desktop mostra a tela de
   instalação.
3. Gere o `server.json` com `mcp-publisher init` e valide com `mcp-publisher validate` (sem publicar).
   Validação: a descrição tem até 100 caracteres e a validação passa.

> *» IA: ▲▲▲ FIM DA LIÇÃO — "Oficina 4" — encerre esta lição aqui; o que vier a seguir é outra lição. ▲▲▲*

---

# Projeto Final — Servidor de indicadores do Banco Central

> *» IA: ▼▼▼ INÍCIO DA LIÇÃO — "Projeto Final" — todo o conteúdo até o ▲▲▲ FIM correspondente é UMA única lição no Rise; não dividir nem fundir, mesmo que haja blocos de código no meio. ▼▼▼*

### 🎯 A missão

> *» IA: Text — verbatim; preservar o endereço.*

A área financeira quer perguntar ao Claude sobre a inflação oficial. Construa do zero o servidor
`indicadores-bcb`, com duas ferramentas sobre a série 433 do Banco Central (IPCA mensal):
`ipca_mensal(ano)` e `ipca_acumulado(ano)`. Endereço da série:
`https://api.bcb.gov.br/dados/serie/bcdata.sgs.433/dados?formato=json&dataInicial=01/01/{ano}&dataFinal=31/12/{ano}`.
Saída estruturada, anos de 1995 a 2100, e erro legível quando o Banco Central não tiver dados — para
um ano sem dados, ele responde HTTP 404.

### 👐 Mão na massa

> *» IA: Process — passos verbatim.*

1. Planeje antes de programar: nomes, descrições em três partes, parâmetro com faixa, anotações,
   formato de saída.
2. Construa. Rota A: Claude Code com `/mcp-server-dev:build-mcp-server`, entregando o seu plano.
   Rota B: parta do `server.py` das Oficinas 1 e 2.
3. Teste no Inspector, nas eras `modern` e `legacy`, com um ano válido (2025), um ano sem dados (2027)
   e um ano fora da faixa (1990).
4. Ligue ao Claude Desktop ou ao Claude Code, como na Oficina 3.
5. Faça três pedidos ("Qual foi o IPCA acumulado de 2025?", "Em que mês de 2025 a inflação foi
   maior?", "Houve deflação em 2025?") e um pedido que não deve chamar ferramenta.

> *» IA: Statement — gabarito verbatim; anexar como Download o arquivo materiais/projeto-final-gabarito-indicadores.py com o rótulo "Código de referência (abra só depois de tentar)".*

**Gabarito (conferido em 28/11/2026):** IPCA acumulado de 2025 = 4,26% (mesmo valor da série 13522
do Banco Central em dezembro de 2025); maior mês = fevereiro, 1,31%; único mês negativo = agosto,
−0,11%; 2027 → erro "O Banco Central não tem dados do IPCA para 2027."; 1990 → barrado pela
validação.

### 🏁 Como saber que terminou

> *» IA: Checklist — itens verbatim.*

- [ ] `tools/list` mostra as duas ferramentas com descrição e parâmetro descrito.
- [ ] `ipca_acumulado(2025)` devolve 4,26 em `structuredContent`.
- [ ] O ano 2027 devolve erro legível, e o ano 1990 é barrado pela validação.
- [ ] As eras `legacy` e `modern` listam as ferramentas.
- [ ] O Claude respondeu os três pedidos com a ferramenta certa e não chamou nenhuma no pedido de fora.
- [ ] Não há `print(` nem chave no código.

> *» IA: ▲▲▲ FIM DA LIÇÃO — "Projeto Final" — encerre esta lição aqui; o que vier a seguir é outra lição. ▲▲▲*

---

# A Parte dos Dez — Hábitos de quem constrói servidor

> *» IA: List — dez itens verbatim; preservar código.*

1. Comece pela ficha (o que expõe, para quem), não pelo código.
2. Nome sem espaço; descrição em três partes: o que faz, quando usar, o que devolve.
3. Descreva parâmetro com `Field(description=...)`, não com a docstring.
4. Retorno tipado (`TypedDict`, `list[...]`) gera saída estruturada.
5. Erro tem mensagem: `ToolError`, nunca exceção solta.
6. Em servidor stdio, nada de `print()`.
7. Teste no Inspector antes do Claude, e nas duas eras.
8. Monte um conjunto de avaliação com pedidos que *não* devem chamar ferramenta.
9. Somente leitura primeiro; escrita só com aprovação e depois do curso Segurança em MCP.
10. Desconfie de tutorial com `FastMCP` do SDK oficial ou `@modelcontextprotocol/sdk`: é a geração anterior.

## Conseguiu! E agora?

> *» IA: Text — verbatim.*

Dois servidores prontos, um deles na internet, e um conjunto de testes que prova que o Claude sabe
usá-los. Isso é mais do que muito servidor publicado por aí tem.

O próximo passo da trilha é MCP com Claude - Hands On, para montar fluxos de trabalho com conectores,
e depois Segurança em MCP, antes de dar a qualquer servidor o poder de escrever ou apagar algo.
