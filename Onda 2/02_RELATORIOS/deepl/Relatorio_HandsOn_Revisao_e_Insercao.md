# Relatório: DeepL - Hands On (revisão de texto + inserção de blocos)

**Data:** 11/12/2026 (v1) · **Pacote final:** `Onda 2/01_FINALIZADO_subir-na-LMS/deepl/deepl-hands-on-scorm12-Hu700Lan-REVISADO-v1.zip`
**Original do Articulate:** `04_NAO_REVISADO/deepL/deepl-hands-on-scorm12-Hu700Lan.zip` (cópia em `03_VERSOES_ANTIGAS/deepl/original-articulate/`)

## 1. Material-fonte e mapeamento

Fonte: `.../deepl-essentials/roteiros/roteiro-articulate-hands-on.md` e os materiais em `.../deepl-essentials/materiais/` (CP-07 em DOCX e em texto, tradução para revisar, glossário).
O Rise condensou cinco etapas em três lições:
- L1 = Preparação + Oficina 1 + decisão de envio (início da Oficina 4) + Parte dos Dez;
- L2 = Oficina 2 + tradução do arquivo (resto da Oficina 4, que depende do glossário);
- L3 = Oficina 3 + Projeto Final.

## 2. Revisão de texto (fase A)

**185 campos alterados** (description 58 · paragraph 59 · title 34 · heading 18 · feedback 16). Estrutura preservada.

- **Dois gabaritos quebrados corrigidos:**
  - L2, "Conforme/Fora do glossário": os dois nomes da agência estavam nas pilhas trocadas; os textos dos cartões foram trocados.
  - L1, classificação dos seis trechos: o cartão T2 (prontuário) estava em "anonimizar" e havia duas pilhas "anonimizar" para uma só no roteiro. O cartão T2 passou a ser um ofício com nome, CPF e telefone (caso de anonimizar). O prontuário do roteiro foi para o gabarito, como item "E um prontuário?", com a mesma explicação.
- **L1, questão 20:** "Ambas A e B" não fazia sentido, porque as alternativas não têm letras. Virou "Esperar o mês seguinte ou usar 'Traduzir texto' seção por seção".
- **L3, questão 11:** "Todas as alternativas acima" virou uma pergunta sobre o que o Write não encontra, com a resposta "Os três".
- **L3, gabarito da Oficina 3:** vinha antes do exercício, com o texto a revisar ausente. Agora tem o título "abra só depois do passo 3" e a frase omitida literal.
- **L3, Projeto Final:** o processo listava os critérios em vez dos passos; agora traz os 6 passos do roteiro.
- Problemas das oficinas, "O que você vai usar", Parte dos Dez completa e "Conseguiu! E agora?" restaurados conforme o roteiro.

## 3. Inserções (fase B)

| Lição | Posição | Tipo |
|---|---|---|
| L1 | 3 | Mapa da mão na massa (5 etapas) |
| L1 | 7 | Preparação (4 passos) + HTML com o texto da CP-07 para copiar |
| L1 | 8 | Problema e materiais da Oficina 1 |
| L1 | 10 | 🤓 Curiosidade técnica |
| L1 | 12 | Quer ir além na Oficina 1 |
| L1 | 13 | 🏁 Ponto de controle da Oficina 1 |
| L2 | 19 | Quer ir além na Oficina 2 |
| L2 | 21 | Oficina 4: problema, materiais, passos 2 a 5, ponto de controle, Se travar e Quer ir além |
| L3 | 8 | HTML com a tradução para revisar e o glossário para copiar + Continue (esconde o gabarito) |
| L3 | 10 | Resto do gabarito (falso cognato, pegadinha, critério) |
| L3 | 12 | Ponto de controle, Se travar e Quer ir além da Oficina 3 |
| L3 | 15 | 💡 shall/should/may + HTML com os modelos de ficha, nota de uso e tabela |

32 blocos novos. **O arquivo `cp-07-2026-consulta-publica-en.docx` foi anexado ao pacote** (`scormcontent/assets/cp07/`, registrado no manifest), com link no item da lista "O que você precisa ter aberto agora". `validar.py` APROVADO. `verificar_scorm.py`: APROVADO, 0 erros e 0 avisos.

## 4. Navegador

As 3 lições abrem, com todos os blocos novos presentes. O link do DOCX devolve o arquivo (4.416 bytes, tipo Word). As três questões alteradas respondem "Correto" nas alternativas certas. A 375 px, nada transborda. A retomada sem reset volta à lição em que o aluno estava. Console sem erros.
**Não verificado:** o download do DOCX dentro de uma LMS real (o link aponta para um arquivo do próprio pacote e abre em nova aba).

## 5. Decisões tomadas

- O DOCX vai como link num bloco de texto nativo, não dentro de um bloco HTML: o iframe do Rise não permite downloads.
- A tradução do arquivo (Oficina 4) ficou na L2, depois do glossário, porque usa o glossário. A decisão de envio continua na L1, onde o Rise a pôs.
- Nenhum bloco do Hands On trava o Continue; o Projeto Final tem o checklist nativo de 6 itens.
