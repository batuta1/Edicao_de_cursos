# construindo-servidores-mcp-hands-on

Curso **Construindo Servidores MCP** (catálogo `novos-cursos-iaclube-priorizacao-v6.json`, Onda 2,
ranking 14; par Essentials produzido na mesma rodada), gerado com a skill `criar-ementa-curso` a
partir do conteúdo bruto em `Pesquisa Conteudo Onda 2/conteudo-bruto/construindo-servidores-mcp-hands-on/`.
Duas trilhas: Essentials (126 min) e Hands-on (116 min).

## Produtos

| Arquivo | O que é |
|---|---|
| [ementa.md](ementa.md) | Ementa consolidada: identificação, objetivo, competências, trilhas, carga horária, avaliação, pendências |
| [roteiros/roteiro-essentials.md](roteiros/roteiro-essentials.md) | Roteiro final Essentials (Módulos 0–6), com sugestões de print, objetivos e habilidades por aula |
| [roteiros/roteiro-hands-on.md](roteiros/roteiro-hands-on.md) | Roteiro final Hands-on (preparação, 4 oficinas, Projeto Final, Parte dos Dez) |
| [roteiros/roteiro-articulate-essentials.md](roteiros/roteiro-articulate-essentials.md) | Versão Rise 360 do Essentials: breadcrumbs, cues `» IA:`, marcadores ▼▼▼/▲▲▲, "Mão na massa" por módulo |
| [roteiros/roteiro-articulate-hands-on.md](roteiros/roteiro-articulate-hands-on.md) | Versão Rise 360 do Hands-on: breadcrumbs, cues `» IA:`, marcadores ▼▼▼/▲▲▲, código completo da rota B, três desafios por oficina |
| [materiais/server.py](materiais/server.py) | Servidor das Oficinas 1–2 (CEP, feriados, prompt, recurso), testado por stdio com o SDK 2.3.0 |
| [materiais/projeto-final-gabarito-indicadores.py](materiais/projeto-final-gabarito-indicadores.py) | Código de referência do Projeto Final (IPCA), testado por stdio; vai ao Rise como Download |
| [carga-horaria/met-tabela.md](carga-horaria/met-tabela.md) | Tabela MET usada no cálculo (cópia da skill) |
| [carga-horaria/carga-horaria-essentials.md](carga-horaria/carga-horaria-essentials.md) | Breakdown por módulo: 15 atividades, 126 min, 42% teoria / 58% prática |
| [carga-horaria/carga-horaria-hands-on.md](carga-horaria/carga-horaria-hands-on.md) | Breakdown por oficina: 16 atividades, 116 min, 7% teoria / 93% prática |

## Processo (não é entregável)

| Arquivo | O que é |
|---|---|
| [_processo/00-contornos.md](_processo/00-contornos.md) | Objeto base, público (T6), rotas e custos, escopo, material-fonte, servidores e gabaritos |
| [_processo/01-v1-essentials.md](_processo/01-v1-essentials.md) | Versão 1.0 do Essentials (modelo base) |
| [_processo/01-v1-hands-on.md](_processo/01-v1-hands-on.md) | Versão 1.0 do Hands-on (modelo base) |
| [_processo/02-analise-essentials.md](_processo/02-analise-essentials.md) | Auditoria 360 do Essentials v1.0 (nota 2/10) e matriz E1–E14 |
| [_processo/02-analise-hands-on.md](_processo/02-analise-hands-on.md) | Auditoria 360 do Hands-on v1.0 (nota 2/10) e matriz H1–H12 |

Cada achado das matrizes tem destino declarado na seção de rastreabilidade ao fim de cada roteiro final.

## Decisões de design

- **SDK 2.x desde a primeira linha:** `MCPServer` (não `FastMCP`), `@modelcontextprotocol/server`
  (não `/sdk`). Quase todo tutorial público é da geração anterior; o curso avisa e ensina a
  reconhecer.
- **Descrição de ferramenta como eixo:** estudos de 2026 (10.831 servidores) medem o efeito da
  descrição na escolha do modelo; o Módulo 2 e as oficinas tratam nome, `Field(description=...)`,
  saída tipada, anotações e `ToolError`.
- **Achados do teste viraram conteúdo:** a seção `Args:` da docstring não descreve parâmetros; `dict`
  solto não gera saída estruturada; exceção solta devolve erro sem mensagem; o BCB responde 404 para
  ano sem dados.
- **Duas rotas:** A com Claude Code e o plugin `mcp-server-dev` (plano pago); B com o código pronto
  (gratuita). Claude Desktop Free basta até a Oficina 3; o conector personalizado do Free (um) basta
  para a Oficina 4.
- **Publicação gratuita real:** Cloudflare Workers Free com o modelo oficial `remote-mcp-authless`
  (TypeScript, `createMcpHandler`, sem estado). MCPB e MCP Registry ficam como desafios.
- **Segurança mínima antes de conectar:** somente leitura, validação, segredos fora do código, sem
  URL arbitrária, sem repasse de token; o resto fica para Segurança em MCP.
- **Duas eras do protocolo:** todo teste no Inspector roda em `legacy` e `modern` (revisão 2026-07-28).
- **ChatGPT fora das oficinas:** sem tabela pública de planos que permitem servidor personalizado;
  aparece só no Essentials como caminho de conexão.

## O que não foi verificado (pendente de validação humana)

1. **MCP Inspector:** não executado (Node 24.16 abaixo do mínimo nesta máquina; `npx` bloqueado pela
   política de permissões da sessão). Abas, botões, `uv run mcp dev` e as opções `--protocol-era`
   vêm da documentação oficial.
2. **Código TypeScript da Oficina 4:** segue o modelo oficial da Cloudflare, mas não foi compilado
   nem publicado. O passo `npm run type-check` confere antes do deploy.
3. **Rótulos de interface** do Claude Desktop e do Claude.ai, vindos da ajuda em inglês: `Settings >
   Developer > Edit Config`; `Customize > Connectors > + Add > Add custom connector`; "No sign in";
   `+ > Connectors`; uso de prompt pelo menu de conectores (desafio 2 da Oficina 3).
4. **Escolha de ferramentas pelo Claude:** o conjunto de avaliação da Oficina 3 e do Projeto Final
   não foi rodado num host real; os gabaritos são os dados das APIs.
5. **Conta Cloudflare sem cartão** e primeiro login do `wrangler`.
6. **Inspector CLI com `--tool-arg ano=2026`** (desafio 3 da Oficina 2): a conversão de texto para
   inteiro não foi testada.

Testado em 28/11/2026, com o SDK Python `mcp` 2.3.0 (Python 3.14, Windows), por stdio real
(processo separado, como o Claude Desktop faz): versão negociada 2026-07-28; `consultar_cep`
(01310100, 00000000, 1234), `listar_feriados` (2026, 26), `planejar_prazo`, `ajuda://como-usar`,
`ipca_acumulado` (2025, 2027) e `ipca_mensal` (2025), todos com o resultado do gabarito.

## Próximos passos (fora desta skill)

Carregar no Articulate o `promptArticulate.md` do projeto + `roteiros/roteiro-articulate-<trilha>.md`
(anexando `materiais/projeto-final-gabarito-indicadores.py` como Download) → gerar o curso →
verificação visual → exportar SCORM → revisar com a skill `revisar-curso-scorm`.
