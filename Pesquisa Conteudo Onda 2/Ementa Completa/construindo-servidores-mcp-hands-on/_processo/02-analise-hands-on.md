# 02 — Análise crítica 360 do Hands-on v1.0

Objeto base: construir servidores MCP · Público: desenvolvedores e equipes de TI (T6) ·
Pré-requisitos: MCP - Essentials, Claude Code no VSCode - Hands On, Essentials deste assunto ·
Trilha: Hands-on.

## 1. Sumário Executivo

**Nota: 2/10.** O mapa segue a tarefa observável, mas nenhuma oficina parte de um problema real e
quase nenhum passo é executável.

- Oficina 1 instala com `pip install mcp` e importa FastMCP: não roda no SDK 2.x.
- Oficina 2 cria `add(a, b)`, um brinquedo sem dado, sem descrição e sem erro.
- Rodar `python server.py` e "ver que ficou rodando" não prova nada: um servidor stdio fica parado
  esperando mensagens. Falta o Inspector.
- Oficina 3 não diz onde está o arquivo, nem que o caminho precisa ser absoluto, nem que o Claude
  Desktop precisa ser encerrado de verdade. "Aparece um ícone de ferramenta" descreve uma interface
  antiga (hoje: "Add files, connectors, and more /" > Connectors).
- Oficina 4 manda publicar no PyPI: exige conta, não conecta a nenhum assistente e não cumpre "conectá-lo
  a um assistente". O caminho gratuito com URL pública (Cloudflare Workers) não aparece.
- Projeto Final sem gabarito; Parte dos Dez com dois itens; "Se travar" com um item genérico.
- Sem papel do Claude Code, sem rota para quem não tem plano pago.

## 2. Pontos Positivos

- Sequência instalar → criar → conectar → publicar cobre as ações da tarefa observável.
- Tom em 2ª pessoa, curto, adequado à trilha.

## 3. Pontos Negativos e Gargalos

1. Preparação ausente: versões de Python, uv, Node (Inspector), Claude Desktop, conta Cloudflare.
2. Código obsoleto (FastMCP, `pip` global).
3. Oficinas sem problema real nem dado público.
4. Sem teste com Inspector; "rodando" confundido com "funcionando".
5. Sem descrição de parâmetros, saída estruturada, validação nem erro legível.
6. Conexão sem caminhos, sem `uv --directory`, sem encerrar o app, sem Claude Code.
7. Publicação errada para a tarefa (PyPI sem host).
8. Sem gabaritos verificáveis.
9. "Se travar" e "Quer ir além?" incompletos (um item; o prompt-mestre pede três desafios).
10. Sem segurança mínima (stdout, segredos, somente leitura, servidor público só com dado público).
11. Carga horária 80 min fora da faixa 90–120.

## 4. Matriz de Soluções e Melhorias

| # | Gargalo | Onde | Correção concreta | Prioridade |
|---|---|---|---|---|
| H1 | Preparação | Antes da Oficina 1 | Bloco "Preparação": conferir `uv --version`, `node --version` (mínimos do Inspector), Claude Desktop; escolher rota A (Claude Code) ou B (código pronto) | Alta |
| H2 | Código obsoleto | Oficina 1 | `uv init` + `uv add "mcp[cli]"`; `MCPServer`; aviso sobre FastMCP em tutoriais antigos | Alta |
| H3 | Sem problema real | Oficinas 1–2 | Oficina 1: `consultar_cep` (BrasilAPI); Oficina 2: `listar_feriados` + prompt + recurso | Alta |
| H4 | Sem teste | Oficinas 1–2 | Inspector web (`uv run mcp dev server.py`, aba Tools, Execute Tool) e CLI nas eras `modern` e `legacy` | Alta |
| H5 | Descrições e erros | Oficina 2 | `Annotated[..., Field(description, ge, le)]`; descoberta: `Args:` da docstring não vira descrição; `ToolError`; `TypedDict` para saída estruturada | Alta |
| H6 | Conexão | Oficina 3 | Caminho do arquivo por sistema, `uv --directory` com caminho absoluto, sair pela bandeja/Cmd+Q, menu Connectors; `claude mcp add ... --`, `claude mcp list`; mini conjunto de avaliação com gabarito | Alta |
| H7 | Publicação | Oficina 4 | Cloudflare Workers Free (modelo `remote-mcp-authless`), deploy, conector personalizado no Claude; MCPB e Registry como desafios | Alta |
| H8 | Gabaritos | Todas | Valores conferidos por script em 28/11/2026 (CEP, 14 feriados, 4 segundas, IPCA 2025 = 4,26%) | Alta |
| H9 | Segurança mínima | Oficinas 1, 3, 4 | Boxes ⚠️: stdout, somente leitura, chave nunca no código, servidor público sem login só com dado público | Alta |
| H10 | Projeto Final fraco | Projeto Final | Servidor de indicadores do BCB, do plano ao conector, com checklist e gabarito | Média |
| H11 | Se travar / Quer ir além | Todas | Tabelas com tropeços reais; três desafios por oficina | Média |
| H12 | Carga horária | Todas | Replanejar para 90–120 min | Média |

## 5. Roadmap de Expansão

| Tópico | Destino |
|---|---|
| Versão TypeScript do servidor | Oficina 4 (modelo da Cloudflare) e desafio da Oficina 1 |
| MCPB instalável com um clique | Desafio da Oficina 4 |
| MCP Registry | Desafio da Oficina 4 |
| Login com OAuth | Segurança em MCP |
| ChatGPT como host | Desafio da Oficina 4 (exige plano e política de workspace) |
