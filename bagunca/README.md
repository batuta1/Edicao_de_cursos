# bagunca

Área de triagem. O que é de curso e já tem lugar fica em `Cursos/`; aqui só entra o que ainda não foi possível classificar.

## sem-destino-definido/

Pastas que não deu para encaixar em `Cursos/` e precisam de uma pessoa olhar. Para cada uma, decidir:

1. **Já existe em `Cursos/`?** Compare com o curso correspondente. Se for idêntico ou mais antigo, apague.
2. **Não existe e faz parte de um curso?** Dê o destino conforme a skill `Skills/organizar-pasta-de-cursos`.
3. **Não serve mais?** Apague.

| Pasta | Do que se trata | Por que está aqui |
|---|---|---|
| `chatgpt-no-vscode/` | Planejamento do curso ChatGPT no VS Code (ementa, carga horária e roteiros, de `Criacao de Cursos/GPT/chatgpt-no-vscode/`) | Não há SCORM. A skill manda curso sem SCORM ficar fora da principal (branch `joao`). Decidir: criar `Cursos/OpenAI/chatgpt-no-vscode-*` só com `base/`, ou apagar. |

Quando uma pasta for resolvida, tire-a daqui e atualize a tabela.

## Cursos finalizados da Onda 2 (cópia de 11 dez 2026)

Cópia dos pacotes SCORM finais de `Onda 2/01_FINALIZADO_subir-na-LMS/` da branch `joao` (commit `2cc7fc0`), um tema por pasta, em `<tema>/scorm/`. Os originais continuam na `joao`; isto é só uma cópia, com o conteúdo idêntico ao de lá.

| Tema | Pacotes | Já está em `Cursos/`? |
|---|---|---|
| `analise-de-dados-em-python-com-ia/` | Essentials e Hands-on, FINAL com blocos v1 | Sim, `Cursos/iaclube/analise-de-dados-em-python-com-ia-*` |
| `chatgpt-chat/` | Essentials e Hands-on, FINAL com blocos v1 | Sim, `Cursos/OpenAI/chatgpt-chat-*` |
| `checagem-de-fontes/` | Essentials e Hands-on, FINAL com blocos v1 | Sim, `Cursos/iaclube/checagem-de-fontes-*` |
| `construindo-servidores-mcp/` | Essentials e Hands-on, REVISADO v1 | Sim, `Cursos/iaclube/servidores-mcp-*` (`scorm/v3`) |
| `deep-research/` | Essentials e Hands-on, FINAL com blocos v1 | Sim, `Cursos/iaclube/deep-research-*` |
| `gemini-chat/` | Essentials e Hands-on, FINAL com blocos v1 | Sim, `Cursos/Google/gemini-chat-*` |
| `ia-para-analise-de-dados/` | Essentials e Hands-on, FINAL com blocos v1 | Sim, `Cursos/iaclube/ia-para-analise-de-dados-*` |
| `revisao-bibliografica/` | Essentials e Hands-on, FINAL com blocos v2 | Sim, `Cursos/iaclube/revisao-bibliografica-*` |
| `deepl/` | Essentials e Hands-on, REVISADO v1 | Sim, `Cursos/DeepL/deepl-*` (`scorm/v4`) |
| `educacao-com-ia/` | Planejamento e Avaliação com IA para Educadores, Essentials e Hands-on, REVISADO v1 | Sim, `Cursos/iaclube/educacao-com-ia-planejamento-e-avaliacao-*` (`scorm/v3`) |
| `ferramentas-do-chatgpt/` | Essentials e Hands-on, REVISADO v1 | Sim, `Cursos/OpenAI/ferramentas-do-chatgpt-*` (`scorm/v3`) |
| `mcp-com-chatgpt/` | Essentials e Hands-on, REVISADO v1 | Sim, `Cursos/OpenAI/mcp-com-chatgpt-*` (`scorm/v3`) |
| `mcp-com-claude/` | Essentials e Hands-on, REVISADO v1 | Sim, `Cursos/Anthropic/mcp-com-claude-*` (`scorm/v3`) |
| `seguranca-em-mcp/` | Essentials e Hands-on, REVISADO v1 | Sim, `Cursos/iaclube/seguranca-em-mcp-*` (`scorm/v3`) |

Os seis últimos temas da tabela ganharam pasta em `Cursos/` no mesmo dia, com todas as versões e o material de apoio. Com isso, todos os temas desta seção também estão em `Cursos/`.

## Cursos do Claude revisados em dez 2026 (cópia de 11 dez 2026)

Cópia do pacote final de três cursos Hands-on do Claude revisados na branch `joao` (pastas `Anthropic/ANTHROPIC (CLAUDE)/…/hands-on/revisao/` e `Cursos/Anthropic/claude-excel-hands-on/`, commit `2cc7fc0`). Os originais continuam na `joao`; o conteúdo é idêntico ao de lá.

| Tema | Pacote | Em `Cursos/` |
|---|---|---|
| `claude-code-no-vscode/` | Hands-on, revisão de texto + blocos (`-blocos-v2`) | `Cursos/Anthropic/claude-code-no-vscode-hands-on/scorm/v3` |
| `claude-desktop/` | Hands-on, revisão de texto + blocos: use o `-blocos-v2.zip`, com versão de pacote nova; o `-blocos.zip` tem a versão do curso já publicado | `Cursos/Anthropic/claude-desktop-hands-on/scorm/v5` |
| `claude-excel/` | Hands-on, FINAL com blocos v2: use o `-pacote-v2.zip`, com versão de pacote nova; o `FINAL-com-blocos-v2.zip` tem a versão do curso já publicado | `Cursos/Anthropic/claude-excel-hands-on/scorm/v2` |
