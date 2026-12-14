# Relatório: Integridade Acadêmica e Uso Responsável de IA - Hands On (revisão de texto + inserção de blocos)

Pacote original: `integridade-academica-e-uso-responsavel-de-ia-hands-on-scorm12-xaZgf1rW.zip` (guardado em `03_VERSOES_ANTIGAS/integridade-academica/original-articulate/`).
Pacote final: `01_FINALIZADO_subir-na-LMS/integridade-academica/integridade-academica-e-uso-responsavel-de-ia-hands-on-scorm12-xaZgf1rW-REVISADO-v1.zip`.
Trabalho reproduzível: `05_ARQUIVOS_DE_TRABALHO/integridade-academica/refazer.sh`.

## 1. Material-fonte e mapeamento

Fonte: `roteiro-articulate-hands-on.md`, na mesma pasta do Essentials. Os quatro textos de prática (cenários de turma, modelos de declaração, atividade vulnerável, caso de suspeita) estão embutidos no roteiro. Lição 1 = Antes de arregaçar as mangas, Preparação e Oficina 1; lição 2 = Oficinas 2 e 3; lição 3 = Oficina 4, Projeto Final e Parte dos Dez.

## 2. Revisão de texto (fase A)

165 campos alterados, estrutura preservada. Principais correções:

- Prompts das oficinas (diretriz, revisão pelo olhar do aluno, diagnóstico, redesenho, roteiro de conversa) restaurados literalmente do roteiro.
- Lição 1: classificação com as atividades dos cenários A e B; passos da Preparação e da Oficina 1; gabaritos dos cenários A e B e "Se travar".
- Lição 2: modelos de declaração com a fonte; passos da Oficina 2; pontos fracos da atividade vulnerável; passos da Oficina 3; abas do redesenho. Corrigido o erro "nível 3 = todas as etapas" (todas as etapas é o nível 4).
- Lição 3: três casos reais na abertura; cartões "Indício / Evidência de processo / Decisão"; as três condutas erradas do colega; os seis passos aplicados ao caso; prompt, perguntas e registro de apuração.

## 3. Inserções (fase B)

| Lição | Onde | Tipo |
|---|---|---|
| L1 | início (posição 3) | "Antes de arregaçar as mangas" + lista do que ter aberto + HTML com os quatro textos de prática (ver texto, botão de copiar) + "O mapa da mão na massa" |
| L1 | depois do gabarito | HTML "Checklist da diretriz" (10 itens; trava) + Continue completeBlock; depois do 💡, accordion "Quer ir além?" (3 desafios) |
| L2 | depois da questão APA | Gabarito da Oficina 2 (accordion com 6 partes) + "Se travar e desafios" da Oficina 2 |
| L2 | antes do Continue final | HTML "Critérios de êxito do redesenho" (7 itens; trava) + Continue completeBlock + "Se travar e desafios" da Oficina 3 |
| L3 | depois do ⚠️ | Oficina 4: indício não é prova, as três saídas da decisão, "Se travar" e desafios |
| L3 | em seguida | Projeto Final: missão, 9 passos (com o prompt do comunicado), HTML "Como saber que terminou" (8 itens; trava), Continue completeBlock e a Parte dos Dez |
| L3 | antes do parágrafo final | "Conseguiu! E agora?" |

`validar.py`: APROVADO. `verificar_scorm.py --original`: APROVADO, 0 erros, 0 avisos.

## 4. Navegador

Testado no `lms_mock.html` (porta 8774): os quatro textos de prática abrem e o botão de copiar funciona ("Texto copiado."); o checklist do Projeto Final trava o Continue e, com os oito itens, libera a Parte dos Dez. Console sem erros.

## 5. Decisões tomadas

- **Gabarito da classificação da lição 3 corrigido por títulos.** Os itens e a pilha "Prova" foram renomeados ("Percentual de 92% num detector gratuito" → "Não pode ser fundamento"; pilha "Prova" → "Evidência de processo"), para que a pilha gravada em cada item fique certa sem mexer na estrutura.
- Títulos de itens de classificação mantidos em até 80 caracteres (o Rise corta acima disso).
- Os textos de prática entraram copiáveis dentro do curso, porque o pacote não tinha os arquivos `.md`.
- Nos blocos nativos inseridos, nomes de arquivo e caminhos aparecem em negrito (o validador da skill não aceita `<code>`).

## 6. O que não foi verificado

- Nenhuma oficina foi executada num assistente de IA real.
- Os checklists das Oficinas 1 e 3 usam o mesmo código do Projeto Final, testado no navegador, mas não foram percorridos um a um.
