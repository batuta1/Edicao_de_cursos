# Relatório — Claude Desktop - Hands On: revisão de texto (nomear o MCP)

**Pacote final:** `saidas/ClaudeDesktop_handsOn-revisado-MCP.zip`
**Base:** `Cursos/Anthropic/claude-desktop-hands-on/scorm/v3/HandsOnClaudeDesktopRevisado` (branch `main`, publicado em 05/08/2026), copiado sem alteração para `original/HandsOnClaudeDesktopRevisado.zip`.
**Título:** "Claude Desktop - Hands On" (já estava no padrão; não mudou).
**Data:** 09/12/2026.

## Por quê

A checklist (R10 — Existentes) pede para este curso "Nomear MCP; skill de revisão". Na T3 (Agentes e MCP), ele vem logo depois de MCP - Essentials, mas não citava o MCP nenhuma vez. Com essa revisão, só falta à T3 publicar MCP com ChatGPT e Segurança em MCP.

## Material-fonte

`fonte/Roteiro_Articulate360_ClaudeDesktop_Hands-on.md` (da `main`). Ele não fala de MCP. Os fatos novos vieram da documentação da Anthropic, consultada em 09/12/2026:

- [Install Claude Desktop](https://support.claude.com/en/articles/10065433-install-claude-desktop): requisitos de sistema (macOS 13 ou superior; Windows 10 ou superior).
- [Get started with the desktop app — Claude Code Docs](https://code.claude.com/docs/en/desktop-quickstart): no plano gratuito, a aba Code pede upgrade.
- [Getting Started with Local MCP Servers on Claude Desktop](https://support.claude.com/en/articles/10949351-getting-started-with-local-mcp-servers-on-claude-desktop): caminho das extensões (Settings > Desktop app > Extensions "Manage"; antes, Settings > Extensions) e "Browse extensions".

| Lição do curso | Módulos do roteiro |
|---|---|
| 1. Instalando e Configurando | Módulo 1 |
| 2. Abas, Projetos e Proteção de Dados | Módulos 2 e 3 |
| 3. Prompts, Revisão e Fluxo Completo | Módulo 4 (o 5, projeto final, não está no curso) |

## Alterações (19 campos)

### MCP nomeado (pedido da checklist)
- L1, abertura: o app de desktop liga o Claude a programas e pastas por meio de **extensões**, que usam o **MCP (Model Context Protocol)**, com ligação explícita a MCP - Essentials.
- L1, "Quer ir além?": o item "Explore as configurações do app" virou "Encontre as extensões (MCP) nas configurações". Ele traz o caminho atual, explica que cada extensão é um servidor MCP empacotado e pede para não instalar nada antes das práticas de segurança.
- L2, "Curiosidade técnica": novo parágrafo no mesmo campo, sobre o segundo diferencial (as extensões MCP dão acesso a ferramentas locais também na aba Chat) e sobre por que as regras de proteção valem para qualquer pasta liberada.
- L2, aba Chat: "não acessa arquivos" passou a "por padrão, não acessa... muda se você instalar uma extensão de desktop (MCP)".
- L3, "Quer ir além?": próximo passo da trilha (MCP com ChatGPT e Segurança em MCP).

### Erros de fato corrigidos
- **Plano:** "Se o seu plano for gratuito, o app desktop não estará disponível" estava errado. O app instala e a aba Chat funciona no plano gratuito; Code e Cowork pedem plano pago. Mudou no passo "Confirmar plano", no pré-requisito ("Conta Anthropic em plano pago (Pro ou superior)") e na solução de problemas "Upgrade Required".
- **macOS:** 12 → 13 (Ventura), conforme a ajuda oficial.
- **Pasta de cache no macOS:** `~/.cache/Claude` não é o caminho do macOS, e apagar a pasta de dados apaga configurações e extensões. Agora o texto manda fechar o app por completo e, se o problema continuar, **renomear** `%APPDATA%\Claude` ou `~/Library/Application Support/Claude`.
- **.gitignore:** o passo do `.env` sugeria que ele protegia o arquivo do Claude. Agora explica que o `.gitignore` só vale para o Git, que o Claude lê o que estiver na pasta aberta e que segredos reais não devem ficar na pasta.

### Texto
- macOS: "Se necessário, repita o processo" foi trocado pelo passo real (.dmg, arrastar e confirmar "Abrir").
- L3, ciclo de revisão: a introdução genérica ("Neste módulo, você aprenderá...") e os passos agora usam o prompt e o pedido amplo da demonstração guiada do roteiro (Módulo 4): o prompt CONTEXTO/TAREFA/LIMITE/FORMATO sobre o README.md, os critérios para aceitar e o "Reescreva todos os arquivos..." seguido de Stop e redirecionamento.

## Validações

- `validar_estrutura.py`: estrutura preservada nas 3 lições; 19 campos de texto alterados (description 14, paragraph 4, title 1), o mesmo número de edições em `trabalho/edicoes_faseA.py`.
- `scorm_reempacotar.py`: round-trip do Base64 OK; 82 arquivos; só `scormcontent/index.html` mudou.
- Navegador (LMS simulada da skill `inserir-blocos-scorm`): o curso abre, a Lição 1 mostra os trechos novos (MCP, plano, macOS 13) e a Lição 3 mostra o prompt do README e o próximo passo da trilha. A L2 mostra o parágrafo novo da curiosidade técnica.

**Não verificado:** os textos dentro de accordions fechados e depois do Continue da L2 não foram conferidos na tela. O validador confirma que estão no JSON. A LMS real também não foi testada. Os nomes de menu das extensões vêm da ajuda em inglês. A interface em português não foi conferida.

## Pontos de atenção

- **Suba como versão nova da atividade** (`curso_ClaudeDesktopHO`), não por cima da v3, se houver alunos em andamento. Não houve mudança de blocos, mas é o padrão da equipe.
- O curso continua sem o Módulo 5 do roteiro (projeto final `projeto-final-claude`). Isso é anterior a esta revisão.
- O caminho Settings > Desktop app > Extensions muda com frequência. Vale reconferir antes de publicar.

---

# Fase B — inserção de blocos (9 dez 2026)

**Pacote final:** `blocos/saidas/ClaudeDesktop_handsOn-revisado-blocos.zip`. A base foi o pacote da fase A, `saidas/ClaudeDesktop_handsOn-revisado-MCP.zip`. O curso foi de 42 para 56 blocos.

Os textos novos são rascunho escrito a partir do roteiro (`fonte/`) e do próprio curso, para revisão da equipe. Nenhum fato técnico novo foi introduzido.

## O que entrou (14 blocos, em 6 pontos)

| Lição | Posição final | Blocos | Origem no roteiro |
|---|---|---|---|
| L1 Instalação | [10], antes de "Quer Ir Além?" | Questão: plano gratuito libera o Chat, mas a aba Code pede plano pago | Fato da fase A (plano) |
| L2 Abas e projetos | [5]–[6], antes da questão sobre a aba Code | Parágrafo + HTML "Qual aba resolve cada situação?" (3 casos, Chat/Code/Cowork) | Checkpoint do Módulo 2 |
| L2 | [13]–[14], antes do passo a passo de estruturação | Título + accordion README.md / .gitignore / .env | Tela 3.5 e conteúdo do Módulo 3 |
| L2 | [17], depois do destaque do projeto seguro | Questão: onde guardar uma chave de API | Módulo 3 (V/F "senhas no README") |
| L3 Prompts e revisão | [9]–[10], antes do passo a passo da revisão | Parágrafo + HTML "Como ler a diff view" (verde, vermelho, cinza, clicável) | Tela 4.8 |
| L3 | [13]–[18], antes de "Quer Ir Além?" | Continue + seção "Projeto Final" (título, lista de 7 passos, parágrafo, HTML checklist de 10 critérios, Continue travado) | Módulo 5 inteiro, que faltava no curso |

Os HTML ficam em `blocos/html/` e os roteiros em `blocos/trabalho/roteiros.py`. Gere-os com `python roteiros.py`. Todos são autocontidos, usam a cor do curso (`#152f4d`) e não carregam nada da internet. A checklist só libera o Continue quando os 10 itens são marcados.

## Validações

- `validar.py`: **APROVADO**. Houve só inserção, os blocos novos seguem os modelos e os 261 IDs são distintos.
- `empacotar_legacy.py` (o mesmo do Claude Excel): 82 arquivos e só `scormcontent/index.html` mudou.
- `verificar_scorm.py` na cópia-sombra deu 1 erro e 3 avisos, **idênticos aos do pacote da fase A sem blocos**. São todos do formato legacy ou anteriores: `coursePackageVersion` ausente no indexAPI, tabela de tipos não encontrada, `stock-image.jpg` citada no curso e o próprio runtime-data.js da sombra fora do manifest.
- Navegador (LMS simulada):
  - os 14 blocos aparecem na posição certa;
  - o treino de abas e a diff view respondem ao clique e o accordion abre;
  - as duas questões corrigem com o feedback certo;
  - a checklist mantém o Continue com cadeado e esconde o "Quer Ir Além?" até os 10 itens serem marcados, e depois libera;
  - a retomada sem reset volta à última lição;
  - o console ficou sem erros.

**Não verificado:**
- a LMS real;
- o layout em celular (~400px);
- o duplo clique por `file://`;
- se o progresso fica certo depois de uma retomada no meio da lição 3.

## Pontos de atenção da fase B

- **Suba como versão nova da atividade.** As inserções deslocam as posições dos blocos, e é pela posição que a LMS guarda o progresso.
- Com a seção Projeto Final, a L3 ficou mais longa (cerca de 15 min a mais). A carga horária do curso precisa ser revista.
- As questões novas usam só múltipla escolha, o único tipo de questão já testado.
