# Relatório: DeepL - Essentials (revisão de texto + inserção de blocos)

**Data:** 11/12/2026 (v1) · **Pacote final:** `Onda 2/01_FINALIZADO_subir-na-LMS/deepl/deepl-essentials-scorm12-8d1rKamx-REVISADO-v1.zip`
**Original do Articulate:** `04_NAO_REVISADO/deepL/deepl-essentials-scorm12-8d1rKamx.zip` (cópia em `03_VERSOES_ANTIGAS/deepl/original-articulate/`)

## 1. Material-fonte e mapeamento

Fonte: `Pesquisa Conteudo Onda 2/Ementa Completa/deepl-essentials/roteiros/roteiro-articulate-essentials.md`.
Mapeamento 1:1: L1 a L7 = Módulos 0 a 6 (a L7 inclui o Encerramento) · L8 = Quiz.

## 2. Revisão de texto (fase A)

Trabalho em `05_ARQUIVOS_DE_TRABALHO/deepl/` (`mapas_essentials.py`; refaz tudo com `sh refazer.sh`). **306 campos alterados** (description 148 · paragraph 68 · title 34 · feedback 32 · heading 12 · matchTitle 8 · feedbackCorrect 2 · feedbackIncorrect 2). Estrutura preservada.

**Erros de conteúdo corrigidos**
- **L2, classificação dos seis trechos (gabarito quebrado):** o Rise pôs T2 (prontuário) em "pode ir depois de anonimizar" e T4 (e-mail com CPF) em "não pode ir", o contrário do roteiro. Os textos dos dois cartões foram trocados entre si, sem mudar as pilhas, e agora o gabarito bate com o do roteiro. Os cartões cortados pelo Rise ("diagn3st", "menor de i") foram reescritos com até 80 caracteres.
- **L6, datas:** o accordion dizia o contrário do certo sobre 11/04/2026. Agora diz que, em documento americano, a data é 4 de novembro.
- **L5:** invenções removidas (os planos pagos "importam mais formatos" e "tradução em lote"). Agora há a tabela de formatos do roteiro, os requisitos do suplemento do Word e o cuidado com idiomas de origem diferentes.
- **L6:** flashcards de estudos corrigidos (2023: o ChatGPT ficou atrás do DeepL e do Google em textos biomédicos; não era "o DeepL supera"). Entraram o "Somente correções", o "Exibir alterações" e o endereço do Write.
- **L2:** a citação literal da política de privacidade, a Res. CNJ 615/2025 (art. 19, §3º, IV), a Lei 14.195/2021 (art. 27, §1º) e o CPC (art. 192) entraram conforme o roteiro.
- **L1:** a questão 11 era uma autoavaliação ("Você conseguiu...?"). Virou uma questão sobre o critério de êxito, com a mesma alternativa correta.
- **L3:** havia um parágrafo misturado com inglês ("Expand each section to entender"); foi corrigido.
- **Quiz:** a correspondência 4 tinha dois pares quase iguais ("alternativas" duas vezes) e foi reescrita com quatro recursos distintos do tradutor. A correspondência 7 trazia invenções ("armazenamento avançado"), retiradas. Nos itens 12, 20 e 21, "True/False" virou "Verdadeiro/Falso". A lacuna 19 tinha a resposta vaga "documentos adequados" e virou "anonimizar". O enunciado do item 22 foi encurtado.

Nenhum gabarito (`correct`/`pileId`) foi alterado.

**Demais melhorias:** objetivos na fórmula padrão, aberturas com as analogias do roteiro (rascunho, revisor de Lisboa, extrato bancário), modelos editáveis ("Mão na massa") com aspas triplas, pontos de controle com o caminho no menu e feedbacks iniciados por "Correto." ou "Não.".

## 3. Inserções (fase B)

| Lição | Posição | Tipo | Por quê |
|---|---|---|---|
| L2 | 8 | Questão: tradução no DeepL serve para juntar aos autos? | Fé pública sem prática |
| L4 | 8 | Questão: "detentores do registro" com glossário no singular | Regra da flexão sem prática |
| L6 | 7 | Questão: data americana 11/04/2026 | Erro típico sem prática |
| L6 | 14 | Destaque "anote antes do gabarito" + Continue | O gabarito aparecia colado ao exercício |
| L7 | 8 | HTML com a ficha de tradução do CP-07 (6 campos, dicas de critério) + Continue `completeBlock` | Atividade integradora: libera o exemplo resolvido só depois dos 6 campos preenchidos |

7 blocos novos. `validar.py` APROVADO. `verificar_scorm.py`: APROVADO, 0 erros e 0 avisos.

## 4. Navegador

As 8 lições e o quiz abrem. Na L7, o Continue fica travado e é liberado depois dos 6 campos da ficha; as dicas de critério aparecem quando o destino fica só "Português" e quando falta "fé pública" na frase de uso. A questão da data responde "Correto" na alternativa certa. A classificação da L2 mostra os cartões corrigidos. Console sem erros.
**Não verificado:** as 23 questões do quiz, respondidas uma a uma.

## 5. Decisões tomadas

- Gabarito da classificação: a correção foi trocar os textos dos cartões, não as pilhas.
- A lacuna 19 aceita "anonimizar" (o Rise compara o texto digitado com a resposta cadastrada).
