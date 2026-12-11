# Pesquisa Conteudo Onda 2

Prompts de pesquisa para o **ChatGPT Work** levantar o conteúdo bruto dos cursos da Onda 2. O fluxo é o mesmo da `Pesquisa Conteudo Onda 1/README.md`. Cada prompt (versão 6) cobre o assunto inteiro: ementa completa, Essentials e Hands On.

A Onda 2 é feita **trilha por trilha**. Primeiro entram os cursos que faltam para fechar uma trilha (fonte: `trilhas.json` e a aba "Trilhas × Cursos" da checklist).

| # | Prompt | Curso (par) | Trilha que fecha | Situação |
|---|---|---|---|---|
| 1 | [01-checagem-de-fontes-e-citacoes-essentials.md](01-checagem-de-fontes-e-citacoes-essentials.md) | Checagem de Fontes e Citações | T2 — Pesquisa com IA | ✅ publicado |
| 2 | [02-revisao-bibliografica-com-ia-hands-on.md](02-revisao-bibliografica-com-ia-hands-on.md) | Revisão Bibliográfica com IA | T2 — Pesquisa com IA | ✅ publicado |
| 3 | [03-deep-research-hands-on.md](03-deep-research-hands-on.md) | Deep Research | T2 — Pesquisa com IA | ✅ publicado |
| 4 | [04-chatgpt-chat-essentials.md](04-chatgpt-chat-essentials.md) | ChatGPT Chat | T1 — Começando com assistentes de IA | ✅ publicado |
| 5 | [05-gemini-chat-essentials.md](05-gemini-chat-essentials.md) | Gemini Chat | T1 — Começando com assistentes de IA | ✅ publicado |
| 6 | [06-ia-para-analise-de-dados-essentials.md](06-ia-para-analise-de-dados-essentials.md) | IA para Análise de Dados | T8 — Planilhas e dados | ✅ publicado |
| 7 | [07-dados-com-python-e-ia-hands-on.md](07-dados-com-python-e-ia-hands-on.md) | Dados com Python e IA (Onda 3, trazido para fechar a T8) | T8 — Planilhas e dados | ✅ publicado |
| 8 | [08-construindo-servidores-mcp-hands-on.md](08-construindo-servidores-mcp-hands-on.md) | Construindo Servidores MCP | T6 — Construindo com MCP | ✅ publicado |
| 9 | [09-mcp-com-chatgpt-hands-on.md](09-mcp-com-chatgpt-hands-on.md) | MCP com ChatGPT | T3 — Agentes e MCP | ✅ publicado |
| 10 | [10-seguranca-em-mcp-essentials.md](10-seguranca-em-mcp-essentials.md) | Segurança em MCP | T3, T14 e J5 (último curso de cada) | ✅ publicado |
| 11 | [11-mcp-com-claude-hands-on.md](11-mcp-com-claude-hands-on.md) | MCP com Claude (Onda 3, trazido para fechar a T6) | T6 — Construindo com MCP | ✅ publicado |
| 12 | [12-claude-code-no-vscode-hands-on.md](12-claude-code-no-vscode-hands-on.md) | Claude Code no VSCode - Hands On (curso existente: oficina nova de MCP e subagentes) | T6 — Construindo com MCP (último pedaço) e T4 | ⏸ dispensado (09/12): a pesquisa não será rodada |
| 13 | [13-gpts-e-ferramentas-do-chatgpt-essentials.md](13-gpts-e-ferramentas-do-chatgpt-essentials.md) | GPTs e Ferramentas do ChatGPT | T13, J5, R5, F4 e C6 (entra em cinco trilhas) | ✅ ementa completa (09/12) em `Ementa Completa/gpts-e-ferramentas-do-chatgpt-essentials/` — refocada em Projeto, plugin e habilidade (GPTs descontinuados em 11/12/2026); Ess 124 min, HO 117 min; SCORMs revisados + blocos v1 (11/12) em `Onda 2/01_FINALIZADO_subir-na-LMS/ferramentas-do-chatgpt/` |
| 14 | [14-deepl-essentials.md](14-deepl-essentials.md) | DeepL (Onda 3) | T7, R3 e S3 (o Hands On é o último curso de cada); também J3 | ✅ conteúdo bruto (09/12), feito direto nas fontes — atenção: o gratuito permite 1 arquivo/mês não editável e 1 glossário de 5 entradas; os textos do gratuito são usados para treino. Ementa e roteiros (Essentials 128 min, Hands-on 119 min) em `Ementa Completa/deepl-essentials/` (09/12); SCORMs revisados + blocos v1 (11/12) em `Onda 2/01_FINALIZADO_subir-na-LMS/deepl/` |
| 15 | [15-educacao-com-ia-planejamento-e-avaliacao-essentials.md](15-educacao-com-ia-planejamento-e-avaliacao-essentials.md) | Educação com IA: Planejamento e Avaliação (Onda 3) | T12, E2 e S5 (em S5, o Hands On é o último curso) | ✅ ementa completa (09/12) em `Ementa Completa/educacao-com-ia-planejamento-e-avaliacao-essentials/` — organizada pela Resolução CNE/CP 1/2026; Ess 130 min, HO 113 min; SCORMs revisados + blocos v1 (10/12) em `Onda 2/01_FINALIZADO_subir-na-LMS/educacao-com-ia/` |

O 12 é diferente dos outros: o curso já existe. A pesquisa serve a uma ou duas oficinas novas (MCP no Claude Code e subagentes) e à correção das oficinas atuais, e não a um curso do zero. Em 09/12 os textos do curso publicado foram revisados (login sem chave de API, ícone Spark, modos de permissão, `/mcp`) e ganharam 6 blocos novos: pacote para a LMS em `Anthropic/ANTHROPIC (CLAUDE)/CLAUDE VSCODE/hands-on/revisao/blocos/saidas/ClaudeCodeVSCode_handsOn-revisado-blocos-v2.zip`. No mesmo dia, o Claude Desktop - Hands On, que fecha a T3, teve a revisão de texto que nomeia o MCP e ganhou 14 blocos, entre eles o Projeto Final (`Anthropic/ANTHROPIC (CLAUDE)/CLAUDE DESKTOP/hands-on/revisao/blocos/saidas/`).

## Os cursos de MCP do João (R5): concluídos

Em 28/11 a checklist passou para o João os três pares de MCP da R5: Construindo Servidores MCP, MCP com ChatGPT e Segurança em MCP. O prompt 08 abriu a série, o 09 (MCP com ChatGPT) veio em seguida e o 10 (Segurança em MCP) fechou a R5. Em 07/12 entrou o 11 (MCP com Claude, da Onda 3), último curso da T6 que faltava começar; a regra de profundidade foi adaptada ao público técnico (o código do servidor faz parte do curso). A pesquisa do 08 foi feita direto nas fontes (sem o ChatGPT Work), com os servidores do curso executados no SDK Python 2.3.0.

Os quatro pares (08 a 11) já foram publicados. Os pacotes revisados, Essentials e Hands On de cada um, ficam em `Onda 2/01_FINALIZADO_subir-na-LMS/` (pastas `construindo-servidores-mcp`, `mcp-com-chatgpt`, `seguranca-em-mcp` e `mcp-com-claude`, arquivos `-REVISADO-v1.zip`). Os arquivos de trabalho ficam em `Onda 2/05_ARQUIVOS_DE_TRABALHO/`.

## Próximos: 13, 14 e 15 (09/12)

Com o MCP concluído e o 12 dispensado, os próximos são os cursos do João que ainda não começaram, em ordem de rodada e de trilhas atendidas (fonte: aba "Trilhas × Cursos" da checklist):

- **13 — GPTs e Ferramentas do ChatGPT (R7).** É o último par do João da Onda 2 e o curso pendente que entra em mais trilhas: T13, J5, R5, F4 e C6.
- **14 — DeepL (R8).** Entra em quatro trilhas (T7, J3, R3 e S3), e o Hands On fecha T7, R3 e S3.
- **15 — Educação com IA: Planejamento e Avaliação (R8).** Entra em T12, E2 e S5, logo depois do NotebookLM.

Os três usam a parte comum da versão 6, igual à do prompt 10. O que muda são as seções do curso: os cursos, a fronteira com outros cursos, o foco específico e os materiais a procurar. A seguir vêm Gemini Code Assist (R8; T4 e TE2) e ChatGPT Atlas (R8; T13). Depois, os cursos da R9.

## Por que a T8 foi a anterior

- **T1 e T2 já estão completas** (a T1 fechou em 17/11 com ChatGPT Chat e Gemini Chat).
- **A T8 é a trilha da área Geral mais perto do fim:** os quatro cursos de Excel (Claude e ChatGPT, Essentials e Hands On) já existem. Faltam só IA para Análise de Dados e Dados com Python e IA, cada um com seu par da D12.
- **IA para Análise de Dados é o curso que mais trilhas destrava entre os que faltam:** entra em 8 (T8, J4, F2, R4, S4, TE3, E6 e C2). Dados com Python e IA é o último curso de T8, F2 e R4.
- **J1 e J2 continuam paradas:** cada uma depende de um único curso contextual jurídico (IA no Direito e Pesquisa jurídica com IA). A Pesquisa jurídica não pode ser feita pelo João.

Os prompts 06 e 07 usam a versão 6 sem mudanças na parte comum. O 07 acrescenta uma linha à regra de profundidade: nesse assunto, o código Python que o aluno lê e confere faz parte do curso e não vai para o apêndice técnico.

## Restante da Onda 2, por trilha (cursos ainda não feitos)

- **T3 Agentes e MCP:**
  - Agentes Web
  - Multiagentes
  - Claude Desktop - Hands On: atualização já feita (revisão de texto e blocos em 09/12), falta subir na LMS
- **T6 Construindo com MCP:**
  - Multiagentes (também está na T3)
  - Claude Code no VSCode - Hands On: revisão e blocos feitos em 09/12; a oficina de MCP e subagentes (prompt 12) foi dispensada
- **T7 Documentos:**
  - Microsoft 365 Copilot
  - DeepL (Onda 3; prompt 14 em 09/12)
  - Gemini Workspace (Onda 1, da Marina)
- **T9 Apresentações e reuniões:**
  - IA para Reuniões
  - Canva Magic Studio
  - Gamma (Onda 3)
- **T10 Automação com N8N:**
  - Zapier
  - N8N Essentials 6 (Onda 1, da Marina)
  - N8N Hands On (Onda 3)
- **T11 Criação visual:**
  - Imagem com IA
  - Vídeo com IA
  - Canva Magic Studio
  - Midjourney, HeyGen e Voz e Áudio (Onda 3)
- **T13 Personalização:**
  - GPTs e Ferramentas do ChatGPT (prompt 13 em 09/12)
  - ChatGPT Atlas, Perplexity Comet e Claude Chrome (Onda 3)
- **T12 IA para educadores (Onda 3):**
  - Educação com IA: Planejamento e Avaliação (prompt 15 em 09/12)

A pesquisa do 10 (30/11) também foi feita direto nas fontes: documentação de segurança do MCP, centrais de ajuda da Anthropic e da OpenAI (inclusive o Modo de Bloqueio), guias do OWASP, NIST AI 600-1, Recomendação 001/2024 da OAB, relatos de incidentes com os CVEs conferidos no NVD e oito artigos do arXiv.
