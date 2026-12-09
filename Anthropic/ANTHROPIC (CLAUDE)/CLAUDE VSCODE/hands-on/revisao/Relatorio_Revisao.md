# Relatório — Claude Code no VSCode - Hands On: revisão de texto

**Pacote final:** `saidas/ClaudeCodeVSCode_handsOn-revisado.zip`
**Base:** `Cursos/Anthropic/claude-code-no-vscode-hands-on/scorm/v1/ClaudeCodeVSCODE_handsOnRevisado` (branch `main`, publicado em 30/06/2026), copiado sem alteração para `original/ClaudeCodeVSCODE_handsOnRevisado.zip`.
**Data:** 09/12/2026.

**Título padronizado:** "Claude Code {Hands-On} v3" → **"Claude Code no VSCode - Hands On"**, o nome da plataforma (`curso_ClaudeCodeVSCodeHO`) e o padrão `<Nome> - Hands On`. A troca usou `retitular_legacy.py`, o mesmo script do Claude Excel, nos 6 lugares: `course.title`, `exportSettings.title`, `<title>` do index.html, os 2 do manifest e o `getCourseTitle()` do driver. O script confere que só esses 3 arquivos mudaram. A versão revisada com o título antigo ficou em `trabalho/`.

## Por quê

A checklist (R10 — Existentes) pede "Módulo MCP e subagentes: nova geração no Rise". O módulo novo depende da pesquisa do prompt 12 (`Pesquisa Conteudo Onda 2/12-claude-code-no-vscode-hands-on.md`). Esta revisão corrige agora o que estava errado nas oficinas atuais, para o curso não continuar ensinando um login que não existe mais.

## Material-fonte

- Roteiro: `fonte/Roteiro_Articulate360_Claude-no-VSCode_Hands-on.md` (da `main`).
- Fatos atuais: [Claude Code — VS Code](https://code.claude.com/docs/en/vs-code), [MCP](https://code.claude.com/docs/en/mcp) e [Subagents](https://code.claude.com/docs/en/sub-agents), lidos em 09/12/2026. As páginas não mostram data de atualização.

| Lição do curso | Oficinas |
|---|---|
| 1. Instalando e Configurando | Oficina 1 |
| 2. Interpretando, Refatorando e Melhorando | Oficinas 2 e 3 |
| 3. Depurando Bugs e Refatorando Módulos | Oficina 4 + Projeto Final + "A Parte dos Dez" |

## Alterações (39 campos)

### Erros de fato corrigidos (o passo não funcionava como escrito)
- **Login:** o curso mandava criar uma chave de API no Console (`sk-ant-`), colar no painel e rodar "Claude Code: Sign In". Hoje a extensão entra com uma assinatura paga do Claude (Pro, Max, Team ou Enterprise) ou com uma conta do Claude Console, autorizando no navegador, "no API key is required". Os passos 8 a 19 do processo da Oficina 1 foram reescritos e renumerados (8 a 17): abrir o painel e entrar com a conta. Também mudaram o pré-requisito, a lista de objetivos, o aviso "Guarde bem essa chave" (agora "Login não é chave de API") e a solução de problemas "Invalid API Key".
- **"Conta gratuita na Anthropic":** o plano gratuito não inclui o Claude Code. O pré-requisito agora diz isso.
- **Ícone:** "ícone de raio (⚡) na barra lateral" virou o ícone **Spark (✱)** na barra do editor, com um arquivo aberto. Os outros caminhos também aparecem: Status Bar > Claude Code e Ctrl/Cmd+Shift+P > Open in New Tab.
- **VS Code:** versão mínima 1.95 → 1.94 (o curso pedia mais que o necessário). O publicador "Anthropic Inc." virou "Anthropic".
- **Aceitar e rejeitar:** os botões "Accept"/"Reject" viraram **Yes/No** no pedido de permissão e **Accept this change / Reject this change** no diff, com a ressalva de que isso só acontece no modo **Manual** (L2 e L3).
- **"O Claude aplicou sem mostrar o diff" e "modificou o arquivo sem pedir":** a causa é o modo de permissão (Accept edits ou Auto). A solução agora manda mudar para Manual.

### MCP nomeado e pontes para a trilha
- L1, "Quer ir além?": os 3 itens desatualizados ("segunda chave de API", "engrenagem de configurações" e "outras extensões da Anthropic") viraram:
  - o tour oficial (`Claude Code: Open Walkthrough`);
  - os **modos de permissão** (Manual, Accept edits, Plan, Auto), com a orientação de usar Manual no curso;
  - **`/mcp`**, onde ficam os servidores MCP.
- L2, dica de contexto: o arquivo aberto e a seleção entram sozinhos (o nome aparece na caixa de mensagem), e `@notas.py` resolve a ambiguidade.
- L3, fechamento: o próximo passo nas duas trilhas (T6: `/mcp` e Construindo Servidores MCP; T4: ChatGPT CODEX - Hands On).

### Texto
- L1, abertura genérica ("transformar sua rotina... abrir portas") trocada pelo que a lição entrega.
- Projeto Final: a introdução e o resumo genéricos ("ferramentas de IA para análise, diagnóstico...") foram trocados pelo que o aluno faz com o turma.py, incluindo o lembrete de que o `if i > 6` é o mesmo bug da Oficina 4.

## Validações

- `validar_estrutura.py`: estrutura preservada nas 3 lições; 39 campos alterados (description 19, paragraph 13, title 7), o mesmo número de edições em `trabalho/edicoes_faseA.py`.
- `scorm_reempacotar.py`: round-trip OK; 85 arquivos; só `scormcontent/index.html` mudou. Depois, `retitular_legacy.py`: só index.html, imsmanifest.xml e preloadIntegrity.js mudaram, e o título antigo não sobrou em nenhum.
- Navegador (LMS simulada): o curso abre, o título novo aparece no menu, a Lição 1 mostra os textos novos (conta Claude, plano gratuito, 1.94) e o texto "API Key" não aparece mais. O console não teve erros.

**Não verificado:** os textos de accordions fechados e de depois dos Continues não foram conferidos na tela (o validador confirma que estão no JSON). A LMS real também não foi testada. Os nomes de botões vêm da documentação em inglês, e a interface da extensão em português não foi conferida. O "Open in New Tab" da paleta e o "Restricted Mode" vêm do resumo da documentação, não de tela vista.

## Pontos de atenção

- **Suba como versão nova da atividade**, porque o título mudou.
- **Ainda falta o módulo de MCP e subagentes.** Ele depende da pesquisa do prompt 12 e de nova geração no Rise ou da inserção de blocos.
- O "Mapa da Mão na Massa" segue dando 20 min a cada oficina. Quando entrar a oficina nova, a carga horária precisa ser recalculada.

---

# Fase B — inserção de blocos (9 dez 2026)

**Pacote final:** `blocos/saidas/ClaudeCodeVSCode_handsOn-revisado-blocos.zip`. A base foi o pacote da fase A, `saidas/ClaudeCodeVSCode_handsOn-revisado.zip`. O curso foi de 76 para 82 blocos.

O curso não tinha nenhuma questão de verificação. Os blocos novos levam ao curso os checkpoints que o roteiro (`fonte/`) previa. Os textos são rascunho para revisão da equipe.

## O que entrou (6 blocos, em 5 pontos)

| Lição | Posição final | Blocos | Origem no roteiro |
|---|---|---|---|
| L1 Instalação | [17], depois do "Deu certo?" | Questão: login com conta Claude, sem chave de API; o plano gratuito não serve | Checkpoint do Módulo 1, **atualizado** |
| L2 Leitura e refatoração | [11]–[12], depois do "Deu certo?" da leitura | Parágrafo + HTML "Vago ou contextualizado?" (4 prompts) | Checkpoint do Módulo 2 (associação) |
| L2 | [27], antes de "Se travar" da refatoração | Questão: no modo Manual, o diff é proposta até você aprovar | Checkpoint do Módulo 3 (V/F) |
| L3 Depuração e projeto | [10], depois do "Deu certo?" da caça ao bug | Questão: qual prompt de depuração traz input, esperado e obtido | Checkpoint do Módulo 4 |
| L3 | [20], depois de "Como saber que terminou" | HTML checklist do turma.py (8 critérios) | Tela 5.10 |

- O checkpoint do Módulo 1 no roteiro pergunta como guardar a chave de API. Desde a fase A, o curso entra com a conta Claude, sem chave. A questão foi reescrita nesse sentido, com o mesmo cuidado de tratar a chave como senha.
- A checklist **não trava** o Continue. O bloco seguinte já é um Continue original, e travar exigiria um segundo Continue logo em seguida.
- Os modos de permissão não ganharam bloco próprio. Eles já estão no "Quer ir além?" da L1.

Os HTML ficam em `blocos/html/` e os roteiros em `blocos/trabalho/roteiros.py`. Todos são autocontidos, na cor do curso (`#152f4d`).

## Validações

- `validar.py`: **APROVADO**. Houve só inserção, os blocos novos seguem os modelos e os 338 IDs são distintos.
- `empacotar_legacy.py`: 85 arquivos e só `scormcontent/index.html` mudou. O título e o manifest da fase A foram mantidos.
- `verificar_scorm.py` na cópia-sombra deu 1 erro e 3 avisos, **idênticos aos do pacote da fase A sem blocos**. Todos são do formato legacy.
- Navegador (LMS simulada):
  - os 6 blocos aparecem na posição certa, entre os vizinhos esperados;
  - as 3 questões corrigem com o feedback certo;
  - o treino "Vago ou contextualizado?" e a checklist respondem;
  - o console ficou sem erros.

**Não verificado:**
- a LMS real;
- o layout em celular;
- a retomada neste pacote (ela foi testada no Claude Desktop, que tem o mesmo player).

## Pontos de atenção da fase B

- **Suba como versão nova da atividade**, porque as inserções deslocam as posições.
- A oficina de MCP e subagentes continua pendente. Ela depende da pesquisa do prompt 12.
