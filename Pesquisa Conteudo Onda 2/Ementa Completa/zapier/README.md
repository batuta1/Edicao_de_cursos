# Zapier — pasta de trabalho do curso

Curso "Zapier: automações no-code confiáveis", trilhas Essentials (128 min) e Hands-on (103 min), gerado com a skill `criar-ementa-curso` a partir de `Pesquisa Conteudo Onda 2/conteudo-bruto/zapier/` (pesquisa de 18/11/2026).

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
| `carga-horaria/carga-horaria-hands-on.md` | Breakdown por oficina, total, densidade e opções de corte do Hands-on |
| `_processo/00-contornos.md` | Objeto base, público, recursos, carga-alvo e decisões de contorno |
| `_processo/01-v1-essentials.md` | Versão 1.0 do Essentials |
| `_processo/01-v1-hands-on.md` | Versão 1.0 do Hands-on |
| `_processo/02-analise-essentials.md` | Auditoria crítica do Essentials, com matriz de soluções |
| `_processo/02-analise-hands-on.md` | Auditoria crítica do Hands-on, com matriz de soluções |

`_processo/` explica por que os roteiros ficaram como ficaram; não é entregável.

## Cópias no repositório

Os produtos foram copiados, conforme a skill `organizar-pasta-de-cursos`, para:

- `Cursos/Zapier/zapier-essentials/base/` (ementa, roteiros Essentials, carga horária, análise e conteúdo bruto)
- `Cursos/Zapier/zapier-hands-on/base/` (ementa, roteiros Hands-on, carga horária, análise e conteúdo bruto)

## Decisões que dependem de validação humana

1. **Carga horária do Hands-on (decidido):** 103 min para alvo de 60–90 (+13 min). Opções de corte A, B e C (até 87 min) registradas em `carga-horaria/carga-horaria-hands-on.md`; **decisão de 02/12/2026: manter 103 min** (opção D). Essentials: 128 min, dentro do alvo.
2. **Mudanças de 01/12/2026:** preços, planos e telas foram consultados em 18/11/2026, antes da mudança de cobrança de Next Gen Zaps, MCP e SDK. Revalidar.
3. **Rótulos de interface não confirmados** (marcados "(conferir o nome na tela)" no Hands-on): botão de cadastro, gatilho do Zapier Forms, tipos de campo, Create Spreadsheet Row, Send Email, Titlecase, opções de Format Phone Number, Lookup Spreadsheet Row com criação, Zap Data Was Found, notas do Zap e nome de versão.
4. **Quebra da Oficina 4:** o destinatário "secretaria" (sem arroba) deve gerar Errored no passo Gmail; não executado. A quebra por aba renomeada, sugerida na pesquisa, foi descartada porque o Google Sheets pode localizar a aba pelo identificador interno.
5. **LGPD:** mecanismo de transferência internacional para os EUA no contrato do Zapier (cláusulas da UE, não da ANPD) — consultar jurídico ou encarregado de dados.
6. **Comparação:** preços do Make vêm de fonte secundária (omitidos); gratuidade do n8n Community Edition e interface em português de n8n, Make e Power Automate não confirmadas.
7. **Dados fictícios:** a ficha do curso acrescenta dois leads (Júlia Martins e Lucas Ferreira) aos dez do CSV da pesquisa.

## Não verificado

- Nenhum passo do Hands-on foi executado de ponta a ponta nesta geração; os passos seguem os artigos da ajuda oficial salvos em PDF (Filter, Formatter, Forms, Replay, Zap history, rascunhos e versões, dados duplicados, teste grátis), relidos durante a geração.
- A auditoria (Fase 2) foi feita pelo mesmo modelo que escreveu a v1.0. Para preservar a separação original, os arquivos `_processo/01-v1-*.md` podem ser auditados por outro modelo.
- Os PDFs foram validados por contagem de páginas, extração de texto (início, fim e marcadores) e inspeção visual de todas as páginas em miniatura, com duas páginas conferidas em resolução maior.
