# Microsoft 365 Copilot — pasta de trabalho do curso

Curso "Microsoft 365 Copilot: produzir, analisar e comunicar com fontes e revisão humana", trilhas Essentials (126 min) e Hands-on (87 min), gerado com a skill `criar-ementa-curso` a partir de `Pesquisa Conteudo Onda 2/conteudo-bruto/microsoft-365-copilot/` (pesquisa de 18/11/2026).

Markdown é a fonte editável; PDF é a entrega para leitura humana. Nenhum `.docx` foi gerado.

## Arquivos

| Arquivo | O que é |
|---|---|
| `ementa.md` | Ementa consolidada das duas trilhas (produto) |
| `roteiros/roteiro-essentials.md` | Roteiro final Essentials, formal e conceitual, 5 módulos (fonte editável) |
| `roteiros/roteiro-hands-on.md` | Roteiro final Hands-on, 4 oficinas + Projeto Final, com o kit fictício "Distribuidora Aurora" e o gabarito da reunião (fonte editável) |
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

Os produtos foram copiados, conforme a skill `organizar-pasta-de-cursos`, para (empresa nova: `Microsoft`, dona da ferramenta; nomes dos cursos vêm do catálogo citado no conteúdo bruto):

- `Cursos/Microsoft/microsoft-365-copilot-essentials/base/` (ementa, roteiros Essentials, carga horária, análise e conteúdo bruto)
- `Cursos/Microsoft/microsoft-365-copilot-hands-on/base/` (ementa, roteiros Hands-on, carga horária, análise e conteúdo bruto)

Do conteúdo bruto, foram copiados o TXT e os 48 PDFs (68 MB por curso). Os guias PPTX e o ZIP da Microsoft (cerca de 290 MB) ficaram só em `Pesquisa Conteudo Onda 2/conteudo-bruto/microsoft-365-copilot/`, pelo tamanho.

## Decisões que dependem de validação humana

1. **Ambiente de prática do Hands-on:** exige conta de trabalho com algum nível do Copilot. Caminho principal com Copilot nos apps (Premium ou M365 Basic); caminho alternativo por anexo no Copilot Chat (Basic). Sem conta Microsoft 365, o Hands-on não é executável.
2. **Rótulos de interface:** todos vêm das páginas oficiais em inglês ("Allow editing", "Plan", "Chat only", "Generate", "Keep", "Draft with Copilot", "Coaching by Copilot", "Sources", "Add content"). Não foram vistos em tela em português.
3. **Excel:** botão de aprovação do plano no modo Plan; "Texto para Colunas" e "Mostrar Alterações" (Show Changes) no Excel na web.
4. **Níveis de experiência:** planos que dão M365 Copilot (Basic); Copilot no Teams no nível Basic (contradição entre a visão geral e o guia do Teams).
5. **Preços e licenças** em R$ (18/11/2026); compra sem licença-base a partir de 01/12/2026 (fonte secundária); data de fim do Copilot Pro.
6. **Evidência:** frase do DBT sobre produtividade e números do Tesouro australiano, a conferir nos PDFs.
7. **Jurídico:** artigos exatos da OAB Rec. 001/2024 e da CNJ Res. 615/2025; o curso não é aconselhamento jurídico.
8. **Kit Aurora:** pessoas e empresas fictícias (Helena Prado, Marcos Lima, Júlia Rocha, Rafael Souza, ViaCarga, TransRápido); conferir que nenhum nome coincide com cliente ou fornecedor real da IAClube.

## Não verificado

- Nenhum passo do Hands-on foi executado em tenant real. Os passos de Word, Excel, PowerPoint e Outlook seguem as páginas de suporte oficiais salvas em PDF e lidas diretamente; os do Copilot Chat seguem a visão geral e os guias "Get started" resumidos no conteúdo bruto.
- O comportamento real do Copilot com o kit Aurora (se ele cai nas armadilhas previstas) não foi testado.
- Os números esperados do kit (atrasos, médias, contagens, frete) foram recalculados por script a partir das 18 linhas de dados e conferem com o roteiro; não foram testados dentro do Excel com o Copilot.
- PDFs gerados com ambiente Python temporário (reportlab 5.1.3) e conferidos por extração de texto e inspeção visual de páginas. O renderizador da skill (`Skills/criar-ementa-curso/scripts/render_roteiros_pdf.py`) foi ajustado para preservar as quebras de linha dos blocos entre aspas triplas — sem isso, o kit Aurora e os dados da planilha saíam fundidos num parágrafo.
- A auditoria (Fase 2) foi feita pelo mesmo modelo que escreveu a v1.0. Para preservar a separação original, os arquivos `_processo/01-v1-*.md` podem ser auditados por outro modelo.
