# IA para Reuniões — pasta de trabalho do curso

Curso "IA para Reuniões: registro com consentimento, revisão e rastreabilidade", trilhas Essentials (130 min) e Hands-on (87 min), gerado com a skill `criar-ementa-curso` a partir de `Pesquisa Conteudo Onda 2/conteudo-bruto/ia-para-reunioes/` (pesquisa de 18/11/2026).

Markdown é a fonte editável; PDF é a entrega para leitura humana. Nenhum `.docx` foi gerado.

## Arquivos

| Arquivo | O que é |
|---|---|
| `ementa.md` | Ementa consolidada das duas trilhas (produto) |
| `roteiros/roteiro-essentials.md` | Roteiro final Essentials, formal e conceitual, 5 módulos (fonte editável) |
| `roteiros/roteiro-hands-on.md` | Roteiro final Hands-on, 4 oficinas + Projeto Final, com os dois roteiros de reunião simulada e o gabarito (fonte editável) |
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

## Cópias no repositório

Os produtos foram copiados, conforme a skill `organizar-pasta-de-cursos`, para:

- `Cursos/iaclube/ia-para-reunioes-essentials/base/` (ementa, roteiros Essentials, carga horária, análise e conteúdo bruto)
- `Cursos/iaclube/ia-para-reunioes-hands-on/base/` (ementa, roteiros Hands-on, carga horária, análise e conteúdo bruto)

## Decisões que dependem de validação humana

1. **Caminho principal do Hands-on:** Fireflies.ai plano Free + gravação no celular + upload. Escolhido porque declara pt-BR, aceita upload no gratuito e não exige que o bot entre em reuniões reais. Custo para o aluno: 2 dos 3 créditos de transcrição da inscrição pelo site.
2. **Interface do Fireflies não conferida em tela:** opção de pular a agenda no cadastro; timestamp clicável e player; local e nome do assistente (AskFred → Fred, renomeação gradual desde 11/11/2026); privacidade em `Details`; exclusão automática no Free; nome exato da opção de português no diálogo `Uploading Files`.
3. **Divergência do Fireflies:** armazenamento do Free "400 min por equipe" (preços) × "por assento" (guia do plano gratuito).
4. **Otter:** se o português de 10/11/2026 é pt-BR; rótulos `Import` > `Browse` (ajuda lida por trechos indexados).
5. **Jurídico:** tese do STF (Tema 237) e Lei 9.296/1996, art. 10-A, não conferidas no texto oficial; processos contra Otter e Fireflies citados só como sinal de risco, sem datas; posição dos CRMs sobre transcrição de consultas.
6. **Microsoft:** compromisso de não treinamento do Copilot; pt-BR no recap inteligente; rótulos `More actions > Transcribe` em português.
7. **Preços e planos** de todas as ferramentas (consulta em 18/11/2026).
8. **Duração real** da leitura dos roteiros simulados (563 e 490 palavras; estimativa de 4 e 3,5 minutos) e do processamento do upload: medir na gravação.

## Não verificado

- Nenhum passo do Hands-on foi executado de ponta a ponta nesta geração. Os passos seguem a ajuda oficial do Fireflies salva em PDF (`pagina-fireflies-upload-arquivos.pdf`, `pagina-fireflies-plano-gratuito.pdf`, `pagina-fireflies-uso-responsavel-seguro.pdf`), lida diretamente.
- Os roteiros de reunião não foram gravados; não se sabe a taxa de erro real que o Fireflies terá neles.
- A auditoria (Fase 2) foi feita pelo mesmo modelo que escreveu a v1.0. Para preservar a separação original, os arquivos `_processo/01-v1-*.md` podem ser auditados por outro modelo.
- Os PDFs foram gerados com um ambiente Python temporário (reportlab 5.1.3), porque o Python do sistema não tem reportlab; foram conferidos por extração de texto e inspeção visual de páginas.
