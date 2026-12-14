# Onda 3 — organização da pasta

Mesma organização da `Onda 1/` e da `Onda 2/`: **primeiro por etapa, depois por tema**. Cada curso ganha uma subpasta com o nome do tema dentro da etapa em que está.

| Pasta | O que tem | Situação |
|---|---|---|
| `01_FINALIZADO_subir-na-LMS/<tema>/` | Os `.zip` finais. A pasta `extraido-…-para-visualizar/` é o mesmo pacote descompactado, só para conferência | ✅ São estes `.zip` que vão para a LMS |
| `02_RELATORIOS/<tema>/` | Relatório da revisão de cada curso | 📄 Relatórios |
| `03_VERSOES_ANTIGAS/<tema>/` | `original-articulate/`: exportação original do Rise, sem revisão | 🗄️ Não usar. Guardada como histórico |
| `04_NAO_REVISADO/<tema>/` | `.zip` recém-chegados do Articulate, aguardando revisão | ⏳ Fila de revisão |
| `05_ARQUIVOS_DE_TRABALHO/<tema>/` | Por curso (`hands-on/`): JSON extraído e editado, Base64 e lições separadas | 🔧 Necessário só para refazer ou ajustar o curso |

## Situação atual

| Tema | Curso | Etapa |
|---|---|---|
| `chatgpt-codex` | ChatGPT CODEX - Hands On (R8) | ✅ Publicado — `01_FINALIZADO_subir-na-LMS/chatgpt-codex/chatgpt-codex-hands-on-scorm12-wsKICsUG-REVISADO.zip` (revisão de texto, sem blocos novos) |
| `chatgpt-word` | ChatGPT Word - Hands On (R8) | ✅ Publicado — `01_FINALIZADO_subir-na-LMS/chatgpt-word/chatgpt-word-hands-on-scorm12-jqAulfnT-REVISADO.zip` (revisão de texto, sem blocos novos) |
| `chatgpt-no-navegador` | ChatGPT no navegador, Essentials e Hands On (R8; registro `chatgpt-atlas-essentials`, refocado porque o Atlas foi descontinuado) | ✅ Revisado e com blocos novos (14/12/2026) — `01_FINALIZADO_subir-na-LMS/chatgpt-no-navegador/chatgpt-atlas-essentials-scorm12-JkTlc1fX-REVISADO-v1.zip` e `chatgpt-atlas-hands-on-scorm12-4dpqsZ72-REVISADO-v1.zip`; relatórios em `02_RELATORIOS/chatgpt-no-navegador/` |
| `google-antigravity` | Google Antigravity, Essentials e Hands On (R8; registro `gemini-code-assist-essentials`, refocado porque o Gemini Code Assist saiu das contas pessoais) | ✅ Revisado e com blocos novos (14/12/2026) — `01_FINALIZADO_subir-na-LMS/google-antigravity/google-antigravity-essentials-scorm12-Y7VFBY0s-REVISADO-v1.zip` e `google-antigravity-hands-on-scorm12-uZ4vrJKT-REVISADO-v1.zip`; relatórios em `02_RELATORIOS/google-antigravity/` |
| `integridade-academica` | Integridade Acadêmica e Uso Responsável, Essentials e Hands On (R9) | ✅ Revisado e com blocos novos (14/12/2026) — `01_FINALIZADO_subir-na-LMS/integridade-academica/integridade-academica-e-uso-responsavel-da-ia-essentials-scorm12-See2v072-REVISADO-v1.zip` e `integridade-academica-e-uso-responsavel-de-ia-hands-on-scorm12-xaZgf1rW-REVISADO-v1.zip`; relatórios em `02_RELATORIOS/integridade-academica/` |
| `claude-chrome` | Claude Chrome, Essentials e Hands On (R9) | ✅ Revisado e com blocos novos (14/12/2026) — `01_FINALIZADO_subir-na-LMS/claude-chrome/claude-chrome-essentials-scorm12-wjJB6tJD-REVISADO-v1.zip` e `claude-chrome-hands-o-scorm12-MVNoXhNv-REVISADO-v1.zip`; relatórios em `02_RELATORIOS/claude-chrome/` |

Os quatro cursos novos (13/12/2026) seguem o fluxo da Onda 2. Primeiro passam por `Pesquisa Conteudo Onda 3/`: o conteúdo bruto vai para `conteudo-bruto/<id>/`, e a ementa e os roteiros para `Ementa Completa/<id>/`. Depois o `.zip` do Articulate entra aqui, em `04_NAO_REVISADO/<tema>/`. As subpastas de tema já existem em todas as etapas, com `.gitkeep`.

Os dois cursos foram feitos em outubro de 2026, antes de existir esta estrutura. Em 11/11/2026 eles foram reunidos aqui, vindos de `OpenAI/OPENAI (ChatGPT)/ChatGPT …/hands-on/` e de `Criacao de Cursos/GPT/…`.

Os roteiros continuam onde estavam:
- **ChatGPT CODEX:** `Criacao de Cursos/GPT/Codex/hands-on/Codex-Para-Leigos-Hands-on.md`
- **ChatGPT Word:** `Criacao de Cursos/GPT/chatgpt-no-word/roteiros/`

Os Essentials dos dois cursos já eram cursos existentes e continuam em `OpenAI/OPENAI (ChatGPT)/`.
