# 02 — Análise crítica 360 do Essentials v1.0

Objeto base: construir servidores MCP · Público: desenvolvedores e equipes de TI (T6) ·
Pré-requisitos: MCP - Essentials, Claude Code no VSCode - Hands On · Trilha: Essentials.

## 1. Sumário Executivo

**Nota: 2/10.** A v1.0 segue o esqueleto do modelo, mas ensina código que não roda mais e omite o
que distingue um servidor bom de um servidor que só funciona.

- Ensina `from mcp.server.fastmcp import FastMCP`: no SDK Python 2.x o caminho foi **removido**
  (não descontinuado). O aluno copia e recebe erro de importação.
- Recomenda `print()` para depurar: num servidor stdio isso **corrompe as mensagens** e quebra a
  conexão. É o erro nº 1 do tutorial oficial.
- Fala em "HTTP com SSE" como transporte: o transporte remoto é Streamable HTTP desde 2025-03-26.
- Não existe Módulo 0: Python, uv, Node (com versão mínima para o Inspector) e Claude Desktop não
  aparecem.
- Nada sobre descrição de ferramenta, que é o diferencial medido por estudo independente.
- Nada sobre testar (Inspector) nem sobre segurança mínima antes de conectar.
- "Publicar" reduzido a uma frase; o aluno não sabe que o conector do Claude exige HTTPS público
  na porta 443.
- Carga horária de 90 min fora da faixa do prompt-mestre (100–130 min); exercícios sem passos
  executáveis.

## 2. Pontos Positivos

- A tríade tools/resources/prompts aparece cedo, como ponto de partida correto.
- A progressão construir → conectar → publicar segue a tarefa observável do catálogo.
- O registro formal e impessoal está correto para a trilha.

## 3. Pontos Negativos e Gargalos

1. **Código obsoleto** (Módulo 2): FastMCP e `pip install mcp` sem versão.
2. **Erro técnico grave** (Módulo 2): `print()` em servidor stdio.
3. **Transporte errado** (Módulo 1): SSE apresentado como atual; nada sobre a revisão 2026-07-28.
4. **Sem preparação** (falta Módulo 0): versões de Python, uv e Node; Claude Desktop.
5. **Sem "quem controla"** (Módulo 1): a diferença entre tools (modelo), resources (aplicação) e
   prompts (usuário) é o que orienta o desenho.
6. **Sem desenho de ferramentas**: nome, descrição, esquema, anotações, erros, quantidade.
7. **Sem teste**: o MCP Inspector, as eras `legacy`/`modern` e os logs não aparecem.
8. **Sem segurança mínima**: validação de entrada, segredos, SSRF, somente leitura primeiro.
9. **Conexão incompleta** (Módulo 3): sem caminho do arquivo por sistema, caminho absoluto, sair do
   app de verdade, Claude Code (`claude mcp add`), logs.
10. **Publicação vaga** (Módulo 4): os quatro sentidos de publicar, requisitos do conector
    personalizado, plano gratuito de hospedagem, MCP Registry em preview.
11. **Sem papel do agente**: o catálogo indica Claude Code; o plugin oficial `mcp-server-dev` não
    aparece.
12. **Síntese genérica**: uma linha de critério ("o servidor funciona").
13. **Sem "Mão na massa"** por módulo, exigida pelo prompt-mestre.

## 4. Matriz de Soluções e Melhorias

| # | Gargalo | Onde | Correção concreta | Prioridade |
|---|---|---|---|---|
| E1 | Sem preparação | Antes do Módulo 1 | Criar Módulo 0: conferir Python 3.11+, uv, Node LTS (22.23.4+/24.22.1+/26.12.1+), Claude Desktop; rota A (Claude Code, plano pago) × rota B (código pronto) | Alta |
| E2 | Código obsoleto | Módulo 2 → novo Módulo 3 | Trocar por `from mcp.server import MCPServer`; quadro "código antigo × novo"; `uv add "mcp[cli]"` | Alta |
| E3 | `print()` | Módulo 3 | Substituir pela regra do stdout e pelo `logging` (stderr); exercício de achar o defeito | Alta |
| E4 | Transporte e revisão | Módulo 1 | Streamable HTTP × stdio; revisão 2026-07-28 sem estado; SDK v2 | Alta |
| E5 | Quem controla | Módulo 1 | Tabela das três primitivas com "quem controla" e exemplos; exercício de classificação | Média |
| E6 | Desenho de ferramentas | Novo Módulo 2 | Módulo próprio: regras de nome, descrição, `Annotated`/`Field`, saída estruturada (`TypedDict`), anotações como dicas, erros (`ToolError`/`isError`), poucas ferramentas × search+execute, números dos estudos | Alta |
| E7 | Sem teste | Novo Módulo 4 | Inspector (web/CLI), abas, eras `legacy`/`modern`; logs do Claude Desktop por sistema | Alta |
| E8 | Segurança mínima | Módulo 3 (antes de conectar) | Validar entrada, segredos em variável de ambiente, sem URL arbitrária (SSRF), proibição de token passthrough, somente leitura primeiro | Alta |
| E9 | Conexão incompleta | Módulo 4 | Caminhos do `claude_desktop_config.json`, caminho absoluto, sair pela bandeja/Cmd+Q, menu Connectors; `claude mcp add`, escopos, aprovação do `.mcp.json` | Alta |
| E10 | Publicação vaga | Módulo 5 | Quatro sentidos; Workers Free; requisitos do conector (HTTPS 443, nuvem da Anthropic, Free = 1); MCPB; Registry (preview, namespace, 100 caracteres); OAuth em uma página | Alta |
| E11 | Papel do agente | Módulo 3 | Plugin `mcp-server-dev`; fases de descoberta da skill `build-mcp-server` | Média |
| E12 | Síntese genérica | Módulo 6 | Atividade integradora: ficha de projeto de servidor, com tabela de critérios | Média |
| E13 | Sem "Mão na massa" | Todos | Um prompt-base editável por módulo | Média |
| E14 | Carga horária | Todos | Replanejar para 100–130 min com 6 módulos + síntese | Média |

## 5. Roadmap de Expansão

| Tópico | Destino |
|---|---|
| Descrição de ferramenta como fator de escolha do modelo (estudos de 2026) | Este curso, Módulo 2 |
| Saída estruturada e anotações | Este curso, Módulo 2 |
| MCPB e MCP Registry | Este curso, Módulo 5 (visão); Hands-on como desafio |
| OAuth completo (Workers OAuth Provider, CIMD) | Segurança em MCP; aqui só o conceito |
| MCP Apps, Tasks, elicitation/MRTR | Apêndice ou curso futuro (recursos novos ou de host ainda irregular) |
| Ameaças (envenenamento, rug pull) | Segurança em MCP |
