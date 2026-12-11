# Relatório: Ferramentas do ChatGPT - Hands On (revisão de texto + inserção de blocos)

**Data:** 11/12/2026 (v1) · **Pacote final:** `Onda 2/01_FINALIZADO_subir-na-LMS/ferramentas-do-chatgpt/ferramentas-do-chatgpt-hands-on-scorm12-I78V6iwy-REVISADO-v1.zip`
**Original do Articulate:** `04_NAO_REVISADO/ferramentas-do-chat-gpt/ferramentas-do-chatgpt-hands-on-scorm12-I78V6iwy.zip` (cópia em `03_VERSOES_ANTIGAS/ferramentas-do-chatgpt/original-articulate/`)

## 1. Material-fonte e mapeamento

Fonte: `.../gpts-e-ferramentas-do-chatgpt-essentials/roteiros/roteiro-articulate-hands-on.md`.
L1 = Preparação + Oficina 1 · L2 = Oficinas 2 e 3 · L3 = Oficina 4 + Projeto Final + Parte dos Dez.

## 2. Revisão de texto (fase A)

**198 campos alterados** (description 71 · title 56 · paragraph 39 · feedback 16 · heading 14 · feedbackCorrect 1 · feedbackIncorrect 1). Estrutura preservada.

- **Gabarito quebrado corrigido (L3, questão 8):** o Rise marcou a Equipe B como "a mais impactada" pelos feriados, mas a Equipe B é justamente a que não tem prazo em feriado. O enunciado passou a perguntar "qual equipe NÃO tem nenhum prazo em feriado no primeiro semestre de 2027?", com feedbacks novos. A contagem de prazos por mês no CSV foi conferida contra o gabarito. Datas conferidas: em 2027, 08/02 cai numa segunda-feira, 09/02 é o Carnaval, 26/03 é a Sexta-feira Santa e 21/04 cai numa quarta-feira.
- Passos dos processos com o texto e os caminhos de menu do roteiro, gabaritos no formato do roteiro, "Se travar" e "Ir além" com Validação, e o fechamento "Conseguiu! E agora?".

## 3. Inserções (fase B)

| Lição | Posição | Tipo |
|---|---|---|
| L1 | 3 | O que ter aberto (título + lista) |
| L1 | 5 | HTML com os 4 arquivos fictícios da pasta curso-assistentes, com botão de copiar, + ⚠️ "não corrija nada" |
| L1 | 8 | Mapa das oficinas |
| L1 | 10 | Prompt das instruções do projeto |
| L2 | 7 | Pedidos ao @plugin-creator e rota Free |
| L2 | 10 | Se travar / Quer ir além da Oficina 2 (accordions) |
| L2 | 12 | Prompt de extração de instruções |
| L3 | 12 | HTML com o modelo da ficha + checklist de 6 itens + Continue `completeBlock` |
| L3 | 18 | A Parte dos Dez |

18 blocos novos. `validar.py` APROVADO. `verificar_scorm.py`: APROVADO, 0 erros e 0 avisos.

## 4. Navegador

As 3 lições abrem. Na L3, o Continue fica travado e é liberado depois de marcados os 6 itens do checklist. A questão corrigida responde "Correto" na Equipe B. A 375 px, nada transborda. Console sem erros.
**Não verificado:** o botão "Copiar texto" dentro da LMS real, porque a permissão de área de transferência depende da LMS; se a cópia falhar, o texto continua visível e selecionável.

## 5. Decisões tomadas

- Como nenhum arquivo foi anexado ao pacote, os arquivos da Preparação viraram texto para copiar, com o nome de cada arquivo.
- Só o checklist do Projeto Final trava o Continue.
