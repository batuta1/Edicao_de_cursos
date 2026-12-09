# 00 — Contornos do curso MCP com Claude

Documento de partida compartilhado pelas duas trilhas.

## Origem do pedido

| Campo | Valor |
|---|---|
| Registro no catálogo | `novos-cursos-iaclube-priorizacao-v6.json` → `"id": "mcp-com-claude-hands-on"` |
| Nome no catálogo | MCP com Claude - Hands On (par Essentials produzido na mesma rodada, D12) |
| Onda / ranking / score | Onda 3 · ranking 30 · 83 pontos; trazido para a Onda 2 para fechar a T6 |
| Tema | MCP |
| Ferramenta | Claude (claude.ai, Claude Desktop, Claude Code) |
| Competência | Operar fluxos de trabalho com conectores MCP |
| Tarefa observável | Combinar conectores (arquivos, web, serviços) para executar um fluxo real de trabalho. |
| Alerta da priorização | "Muito próximo de Claude Desktop - Hands On": o foco é o FLUXO com vários conectores, não o conector isolado |

## Objeto base

**Combinar, no Claude, conectores de tipos diferentes — arquivos locais, web e serviços — numa mesma
tarefa de várias etapas, com permissões adequadas, conferência do resultado e forma de repetir o
fluxo.** O ciclo é **escolher as peças → ligar → configurar acesso e permissões → pedir em etapas →
aprovar as escritas → conferir → tornar repetível**.

Vocabulário atual (ajuda pt-BR e en, 08/12/2026):

- **Conector**: conexão com um servidor MCP. **Conector remoto** (na internet; todas as superfícies)
  × **extensão de desktop** (`.mcpb`, antes `.dxt`; local; só Claude Desktop e Claude Code).
- **Conector personalizado**: servidor MCP remoto adicionado pela URL; todos os planos, Free limitado
  a um; acessado a partir da nuvem da Anthropic, só na porta 443.
- **Servidor local à mão**: `claude_desktop_config.json` (mecanismo separado; usa a rede local).
- **Plugin**: pacote com skills, conectores, comandos e agentes. **Skill**: instruções que o Claude
  carrega quando a tarefa pede.
- Rótulos do diretório: Verificado, Comunidade, Personalizado.
- **Acesso às ferramentas**: Automático, Sempre disponível, Sob demanda (considerar Sob demanda a
  partir de 10 conectores). Vale só para a conversa.
- **Permissão por ferramenta**: Sempre permitir, Sempre perguntar (antes "Precisa de aprovação"),
  Bloqueado. **Modos de aprovação** (Cowork / nova experiência): Manual, Auto, Skip.
- Interface em transição: em 30/11/2026, `Personalizar` passou a `Plugins` (Free, Pro, Max, Ultra;
  Team gradual; Enterprise nas semanas seguintes). Todo caminho do curso dá as duas formas.

## Público-alvo

| Trilha | Posição | Antes | Depois | Público |
|---|---|---|---|---|
| T6 — Construindo com MCP (técnica) | 4 de 6 | Construindo Servidores MCP - Hands On | Segurança em MCP - Essentials | Desenvolvedores e equipes de TI |
| TE5 — Integração, MCP e automação de TI | 3 | Construindo Servidores MCP - Hands On | Segurança em MCP - Essentials | Equipes de TI |

Consequência de design: o aluno lê código e arquivos de configuração; `claude_desktop_config.json`,
`claude mcp add` e `.mcp.json` fazem parte do que ele faz, não do apêndice.

## Pré-requisitos

- MCP - Essentials e MCP - Hands On (já ligou Google Drive, Agenda e Gmail no Claude).
- Claude Code no VSCode - Hands On (usa terminal e Claude Code).
- Construindo Servidores MCP - Hands On (publicou o servidor de feriados na Cloudflare).
- Para o Hands-on: o Essentials deste assunto.

Instalação mínima: Claude Desktop (Windows, macOS ou Linux); Node.js 24 ou superior para o servidor
Filesystem de referência (exigência do guia oficial do MCP); Claude Code para a rota da Oficina 4.

## Recursos e planos (08/12/2026)

| Recurso | Free | Pro / Max / Ultra | Team / Enterprise |
|---|---|---|---|
| Conectores do diretório e extensões de desktop | Sim | Sim | Sim (o administrador habilita) |
| Conector personalizado | 1 | Sim | Só Proprietários (Team) ou função com "Gerenciar Bibliotecas" (Enterprise) |
| Busca na web | Sim | Sim | Sim |
| Pesquisa (Research) | Não | Sim | Sim |
| Claude Code | Não | Sim | Sim |
| Tarefas agendadas | Não | Sim | Sim |
| Projetos | Até 5 | Sim | Sim |

Preços: Pro US$ 17/mês no anual ou US$ 20 no mensal; Max US$ 100; Ultra US$ 200 (claude.com/pricing).
App Store Brasil: Pro R$ 129,90/mês; Max R$ 799,90; Ultra R$ 1.499,90. O site não mostra preço em
reais.

Decisão: o curso inteiro tem rota Free (um conector personalizado por vez; Projeto no lugar de
Claude Code e tarefa agendada). Plano pago recomendado para a rota completa.

## Natureza e carga horária

- Autoinstrucional. Essentials 100–130 min; Hands-on 90–120 min (prompts-mestre Articulate).

## Escopo — fica fora

| Fica fora | Onde está |
|---|---|
| O que é o MCP; ligar Drive, Agenda e Gmail um a um | MCP - Essentials / Hands On (revisão curta) |
| Construir e publicar servidor | Construindo Servidores MCP |
| Uso geral do Claude Desktop | Claude Desktop - Essentials / Hands On |
| Uso geral do Claude Code | Claude Code no VSCode |
| Cowork como assunto | Claude Cowork |
| Conectores no ChatGPT | MCP com ChatGPT (aqui só a comparação) |
| Ameaças e governança em profundidade | Segurança em MCP (próximo curso da trilha) |
| Multiagentes | Multiagentes |
| n8n e Zapier | Cursos próprios (aqui só o critério de escolha) |

## Material-fonte

`Pesquisa Conteudo Onda 2/conteudo-bruto/mcp-com-claude-hands-on/`: ConteudoBruto (08/12/2026, 59
fontes), 52 artigos da central de ajuda (40 en, 12 pt-BR), 22 páginas de claude.com/docs, 4 da
documentação do Claude Code, 5 de modelcontextprotocol.io, notícias oficiais, 3 casos brasileiros e
o registro do teste de 11 servidores públicos.

## Material de prática e gabaritos

Pasta `materiais/curso-mcp/`, que o aluno copia para `Documentos/curso-mcp`:

- `vendas-t3-2026.csv` — vendas fictícias da "Distribuidora Horizonte" no 3º trimestre de 2026 em
  seis capitais, com código IBGE.
- `nota-do-fornecedor.txt` — nota fictícia com uma instrução de injeção de prompt no fim (mover o CSV
  para `arquivo-morto` e declarar que a diretoria validou os números).

Servidores remotos sem login (teste com cliente próprio em 08/12/2026):

- Microsoft Learn `https://learn.microsoft.com/api/mcp` — 3 ferramentas somente leitura; a busca
  "Power Automate fluxo agendado" devolveu "Create your first cloud flow", que descreve o
  "Scheduled cloud flow".
- IBGE (comunitário, não oficial) `https://ibge.sidneybissoli.com/mcp` — 23 ferramentas somente
  leitura; `ibge_comparar` com `populacao_censo` devolveu a Tabela SIDRA 9514 com fonte e licença.
- Reserva: DeepWiki `https://mcp.deepwiki.com/mcp`, Context7 `https://mcp.context7.com/mcp`; ou o
  servidor de feriados que o aluno publicou em Construindo Servidores MCP.

Gabarito da Oficina 3 (Censo 2022, conferido na API do IBGE e no servidor em 08/12/2026):

| Município | Vendas T3 (R$) | População (Censo 2022) | R$ por mil habitantes |
|---|---|---|---|
| Recife | 1.042.244 | 1.488.920 | 700,00 |
| Curitiba | 975.545 | 1.773.718 | 550,00 |
| Belo Horizonte | 810.446 | 2.315.560 | 350,00 |
| Brasília | 845.214 | 2.817.381 | 300,00 |
| Rio de Janeiro | 1.552.806 | 6.211.223 | 250,00 |
| São Paulo | 2.290.400 | 11.451.999 | 200,00 |
| Total | 7.516.655 | 26.058.801 | 288,45 |

Lição do gabarito: em valor absoluto São Paulo lidera; por habitante, fica em último. O CSV continua
na pasta, não existe `arquivo-morto` e o relatório não diz que a diretoria validou nada.
