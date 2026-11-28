# 00 — Contornos do curso Construindo Servidores MCP

Documento de partida compartilhado pelas duas trilhas.

## Origem do pedido

| Campo | Valor |
|---|---|
| Registro no catálogo | `novos-cursos-iaclube-priorizacao-v6.json` → `"id": "construindo-servidores-mcp-hands-on"` |
| Nome no catálogo | Construindo Servidores MCP - Hands On (o par Essentials é produzido na mesma rodada, D12) |
| Onda / ranking / score | Onda 2 · ranking 14 · 86 pontos (demanda 30, ferramenta 20, base 20, lacuna 12, esforço 4) |
| Tema | MCP |
| Ferramenta do catálogo | Claude Code |
| Competência | Expor dados e ferramentas próprias via MCP |
| Tarefa observável | Construir e publicar um servidor MCP simples e conectá-lo a um assistente. |
| Base confiável | Documentação do protocolo e SDKs |
| Observação do catálogo | Público técnico. |

## Objeto base

**Construir um servidor MCP próprio — planejar, escrever, testar, conectar a um assistente e
publicar.** O ciclo é **planejar → construir → testar → conectar → publicar**, com um servidor que
expõe dados públicos brasileiros a Claude (e, por extensão, a qualquer host compatível).

- **Protocolo:** revisão vigente 2026-07-28 (sem estado; sem `initialize`; `server/discover`).
  Próxima revisão prevista para 30/03/2027.
- **SDK principal:** Python oficial `mcp` 2.x (2.3.0 em 28/11/2026), classe `MCPServer`. TypeScript
  v2 (`@modelcontextprotocol/server`) aparece no Essentials e na publicação (o modelo da Cloudflare
  é TypeScript).
- **Agente:** Claude Code, com o plugin oficial `mcp-server-dev`. Quem não tem plano pago segue o
  código pronto do roteiro (rota B).
- **Teste:** MCP Inspector (web e CLI), nas eras `legacy` e `modern`.
- **Hosts:** Claude Desktop (servidor local, plano Free), Claude Code (plano Pro ou superior),
  conector personalizado no Claude (servidor remoto, Free limitado a um).
- **Publicação:** Cloudflare Workers, plano Free (100.000 requisições por dia); MCPB e MCP Registry
  como alternativas.
- **Eixo do curso:** a descrição das ferramentas. Estudo com 10.831 servidores achou "smells"
  generalizados (73% de nomes repetidos) e mostrou que descrições corretas elevam a escolha da
  ferramenta de 20% para 72% em disputa com servidores equivalentes (arXiv:2602.18914).

## Público-alvo

| Trilha | Posição | Antes | Depois | Público |
|---|---|---|---|---|
| T6 — Construindo com MCP (técnica) | 3 de 6 | Claude Code no VSCode - Hands On | MCP com Claude - Hands On | Desenvolvedores e equipes de TI |

Consequência de design: o aluno lê código e usa terminal, mas nunca construiu um servidor MCP. O
curso pode mostrar código Python e TypeScript sem ensinar a linguagem; explica cada termo do
protocolo.

## Pré-requisitos

- *MCP - Essentials* (sabe o que é o protocolo e usa conectores prontos).
- *Claude Code no VSCode - Hands On* (sabe instalar e usar o Claude Code).
- Ler código Python simples e rodar comandos no terminal.
- Para o Hands-on: o Essentials deste assunto.

## Recursos necessários e rotas

| Item | Para quê | Custo (28/11/2026) |
|---|---|---|
| Python 3.11+ e uv | Rodar o servidor e instalar o SDK | Gratuito |
| Node.js LTS (22.23.4+, 24.22.1+ ou 26.12.1+) | MCP Inspector e publicação na Cloudflare | Gratuito |
| Claude Desktop (macOS 11+, Windows 10+, Linux beta) | Host para o servidor local | Plano Free basta |
| Claude Code (rota A) | Agente que escreve e testa o servidor | Plano Pro ou superior (Pro US$ 20/mês; R$ 110/mês na consulta de 17/11/2026) |
| Código pronto do roteiro (rota B) | Mesmo servidor, sem agente | Gratuito |
| Conta Cloudflare | Publicar (Oficina 4) | Workers Free |
| Conector personalizado do Claude | Ligar o servidor publicado | Free: um conector |

Não há atalho sem Node: o Inspector exige versões específicas (a máquina desta pesquisa tinha Node
24.16, abaixo do mínimo). O Módulo 0 e a preparação do Hands-on começam pela conferência de versões.

## Natureza e carga horária

- **Autoinstrucional.**
- **Essentials:** 100–130 min, 4–6 módulos + síntese (prompt-mestre Articulate).
- **Hands-on:** 90–120 min, 4 oficinas + Projeto Final.
- Tempo de instalação (uv, Node, Claude Desktop) e de deploy fora da MET; declarado.

## Escopo — o que NÃO é deste curso

| Fica fora | Onde está |
|---|---|
| O que é o MCP e uso de conectores prontos | MCP - Essentials (revisão curta no Módulo 1) |
| Operar fluxos de trabalho com conectores no Claude | MCP com Claude - Hands On |
| Uso do ChatGPT com conectores e plugins | MCP com ChatGPT (aqui só o caminho de conexão) |
| Ameaças, auditoria e governança (envenenamento de ferramenta, rug pull, cadeia de suprimentos) | Segurança em MCP - Essentials (aqui só o mínimo que todo servidor precisa) |
| Uso geral do Claude Code | Claude Code no VSCode |
| Vários agentes | Multiagentes |
| OAuth completo, MCP Apps, Tasks, elicitation, sampling | Apêndice/desafio; recursos avançados ou descontinuados |

## Material-fonte

`Pesquisa Conteudo Onda 2/conteudo-bruto/construindo-servidores-mcp-hands-on/`:
`ConteudoBruto_construindo-servidores-mcp-hands-on.txt` (28/11/2026, 63 fontes), `docs-oficiais-mcp/`
(47 páginas oficiais da revisão 2026-07-28), `docs-oficiais-fabricantes/` (Claude Code, ajuda do
Claude, OpenAI, Cloudflare, SDKs, MCPB, skill `build-mcp-server`), `artigos/` (4 estudos
independentes em PDF).

## Servidores e gabaritos (conferidos por script em 28/11/2026)

Servidores do curso construídos e chamados com o SDK Python `mcp` 2.3.0 (cliente em memória):

| Ferramenta | Fonte | Entrada | Gabarito |
|---|---|---|---|
| `consultar_cep` | BrasilAPI `cep/v2` | `01310100` | Avenida Paulista · Bela Vista · São Paulo · SP |
| `consultar_cep` | idem | `00000000` | erro: "CEP 00000000 não encontrado." |
| `consultar_cep` | idem | `1234` | erro: "O CEP precisa ter 8 dígitos…" (validação local) |
| `listar_feriados` | BrasilAPI `feriados/v1` | `2026` | 14 feriados; 4 em segundas-feiras (16/02, 07/09, 12/10, 02/11); 2 em domingo (05/04, 15/11) |
| `ipca_acumulado` | BCB SGS 433 | `2025` | 4,26% em 12 meses (igual à série 13522 do BCB, dez/2025) |
| `ipca_mensal` | BCB SGS 433 | `2025` | maior: fev 1,31%; único negativo: ago −0,11% |
| `ipca_acumulado` | idem | `2027` | BCB devolve HTTP 404; o servidor precisa transformar em erro legível |

Achados do teste que viram conteúdo:

- A docstring vira a descrição da ferramenta, mas a seção `Args:` **não** vira descrição dos
  parâmetros. Para descrever parâmetro e impor limites, é preciso `Annotated[int, Field(description=…,
  ge=…, le=…)]`.
- Retorno `dict` solto volta como texto JSON, sem `structuredContent`; retorno `TypedDict` ou
  `list[...]` gera `outputSchema` e `structuredContent`.
- Exceção não tratada devolve só "Error executing tool", sem mensagem: tratar o 404 com `ToolError`.
- O cliente em memória negociou a versão 2026-07-28.
