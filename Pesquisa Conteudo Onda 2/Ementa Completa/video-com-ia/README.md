# Vídeo com IA — pasta de trabalho do curso

Curso "Vídeo com IA: planejar, gerar, editar e avaliar vídeos curtos com IA", trilhas Essentials (124 min) e Hands-on (87 min), gerado com a skill `criar-ementa-curso` a partir de `Pesquisa Conteudo Onda 2/conteudo-bruto/video-com-ia/` (pesquisa de 18/11/2026). Ferramentas-âncora: Google Flow, app Gemini e Runway; o Sora entra como estudo de caso.

Markdown é a fonte editável; PDF é a entrega para leitura humana. Nenhum `.docx` foi gerado.

## Arquivos

| Arquivo | O que é |
|---|---|
| `ementa.md` | Ementa consolidada das duas trilhas (produto) |
| `roteiros/roteiro-essentials.md` | Roteiro final Essentials, formal e conceitual (fonte editável) |
| `roteiros/roteiro-hands-on.md` | Roteiro final Hands-on, 4 oficinas + Projeto Final (fonte editável) |
| `roteiros/roteiro-articulate-essentials.md` | Roteiro de produção no Rise 360, Essentials (fonte editável) |
| `roteiros/roteiro-articulate-hands-on.md` | Roteiro de produção no Rise 360, Hands-on (fonte editável) |
| `roteiros/pdf/*.pdf` | Os quatro roteiros acima em PDF (entrega) |
| `carga-horaria/met-tabela.md` | Tabela MET usada no cálculo |
| `carga-horaria/carga-horaria-essentials.md` | Breakdown por módulo, total e densidade do Essentials |
| `carga-horaria/carga-horaria-hands-on.md` | Breakdown por oficina, total e densidade do Hands-on |
| `_processo/00-contornos.md` | Objeto base, público, recursos, carga-alvo e decisões de contorno |
| `_processo/01-v1-essentials.md` | Versão 1.0 do Essentials |
| `_processo/01-v1-hands-on.md` | Versão 1.0 do Hands-on |
| `_processo/02-analise-essentials.md` | Auditoria crítica do Essentials, com matriz de soluções |
| `_processo/02-analise-hands-on.md` | Auditoria crítica do Hands-on, com matriz de soluções |

`_processo/` explica por que os roteiros ficaram como ficaram; não é entregável.

## Decisões da equipe (02/12/2026)

1. **Sora substituído pelo app Gemini** como terceira âncora; o Sora virou estudo de caso (descontinuado: app/web em 26/04/2026, API em 24/09/2026).
2. **Hands-on inteiro na conta gratuita do Flow**; app Gemini (exige Google AI Plus ou superior) e Runway (Gen-4.5 exige Standard, em US$) só nos desafios "Quer ir além?".

## Verificação por marcos (Fase 6)

- Marcos 1–7: verdes. Cargas dentro do alvo (Essentials 124/100–130; Hands-on 87/60–90), sem estouro; somas conferidas por tipo MET. Essentials tem 77% de teoria por desenho (não opera ferramenta); somadas as trilhas, 45/55.
- Marco 8: cinco lições com marcadores pareados em cada roteiro Articulate; nenhum Statement com mais de uma frase ou 18 palavras; parágrafos de Text dentro do limite (70 Essentials / 60 Hands-on), conferidos por script; nenhuma ocorrência de "captura de tela", "Mão na massa", "Pílula Hands-on" ou crase tripla; exercícios Hands-on em Process.
- Marco 9: quatro PDFs abertos sem erro (Essentials 17, Hands-on 15, Articulate Essentials 24, Articulate Hands-on 22 páginas), texto inicial e final extraídos, nenhuma página vazia nem glifo ausente; todas as páginas renderizadas em folha de contato e inspecionadas, com duas páginas conferidas em resolução maior. `pdfinfo`/`pdftoppm` não estão instalados nesta máquina; a validação usou `pdfplumber`.

## Pendências de validação humana

1. **Modelos do Flow após 05/12/2026** (saem Veo 3.1 Fast/Quality e Omni Flash 1.1): o curso já descreve o cenário novo; revalidar telas e custos antes de gravar e a cada 60 dias.
2. **Rótulos do Flow em português**: a ajuda usada é em inglês ("Video", "Ingredients", "Frames", "Generate", "Save frame", "History", "Save to Project", "Add to Scene", "Help improve Google Flow", "Return silent videos").
3. **Download de clipe e de cena no Flow**: caminho, formato e resolução não constam na ajuda; o roteiro usa orientação genérica.
4. **Custo de imagem no Flow** (referência da garrafa e imagem de estilo) e se a resolução 360p é selecionável em todos os modos.
5. **Custo da edição com o Agent em clipe gerado** (a ajuda dá custo igual ao de gerar para vídeo enviado).
6. **App Gemini**: caminho, limites e duração de vídeo por plano — não encontrados.
7. **Runway**: política de uso, privacidade/treino, C2PA nos planos pagos, preço em reais, Edit Studio no Free.
8. **Pontos jurídicos**: número da resolução TSE 2026; rótulo do YouTube (fonte: blog); Guia CONAR 2026 e ECA Digital ficaram de fora por estarem marcados [VERIFICAR].
9. **Horário de pico** (~11h–14h de Brasília) e política de "Visible watermarking".
10. **Tempo real das oficinas**: o valor MET não inclui a espera das gerações de vídeo; cronometrar em gravação piloto.

## Não verificado

- Nenhum passo do Hands-on foi executado em tela; os passos seguem a ajuda oficial do Flow (PDFs em inglês na pasta de conteúdo bruto).
- A auditoria (Fase 2) foi feita pelo mesmo modelo que escreveu a v1.0. Para preservar a separação original, os arquivos `_processo/01-v1-*.md` podem ser auditados por outro modelo.

## Cópias no repositório

Os produtos foram copiados, conforme a skill `organizar-pasta-de-cursos`, para:

- `Cursos/iaclube/video-com-ia-essentials/base/` (ementa, roteiros Essentials, carga horária, análise e conteúdo bruto)
- `Cursos/iaclube/video-com-ia-hands-on/base/` (ementa, roteiros Hands-on, carga horária, análise e conteúdo bruto)
