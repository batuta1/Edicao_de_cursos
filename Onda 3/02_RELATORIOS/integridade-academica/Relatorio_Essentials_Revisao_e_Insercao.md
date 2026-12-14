# Relatório: Integridade Acadêmica e Uso Responsável da IA - Essentials (revisão de texto + inserção de blocos)

Pacote original: `integridade-academica-e-uso-responsavel-da-ia-essentials-scorm12-See2v072.zip` (guardado em `03_VERSOES_ANTIGAS/integridade-academica/original-articulate/`).
Pacote final: `01_FINALIZADO_subir-na-LMS/integridade-academica/integridade-academica-e-uso-responsavel-da-ia-essentials-scorm12-See2v072-REVISADO-v1.zip`.
Trabalho reproduzível: `05_ARQUIVOS_DE_TRABALHO/integridade-academica/refazer.sh`.

## 1. Material-fonte e mapeamento

Fonte: `Pesquisa Conteudo Onda 3/Ementa Completa/integridade-academica-e-uso-responsavel-essentials/roteiros/roteiro-articulate-essentials.md`. Mapeamento 1:1: lições 1 a 8 = Módulos 0 a 7; lição 9 = Quiz. O Encerramento do roteiro está no fim da lição 8.

## 2. Revisão de texto (fase A)

320 campos alterados, estrutura preservada (`validar_texto.py`). Principais correções:

- **"Mão na massa" inventados.** Os blocos finais das lições 1 a 7 traziam textos gerados sem base no roteiro: uma tabela de "regras de EAD" que não existe (lição 3) e um formulário datado de 2024 com "ChatGPT 4.0" (lição 5). Todos foram trocados pelos prompts do roteiro, entre aspas triplas, com o aviso "sem nenhum dado de estudante".
- Regra de dados do curso (🔑) e caminho do ChatGPT para desligar o treinamento; verbetes 87 e 88 do Anexo I; art. 46 (aplicação imediata); art. 14, § 2º; Portaria CNPq 2.664/2026.
- Casos e números do roteiro: Unicamp, UFC, retratação ("19 de 29"), Liang et al. (61,22% e 97,80%), Weber-Wulff et al., Vanderbilt, Waterloo, ACU, Newby v. Adelphi, teste do Aos Fatos, SynthID e Turnitin (com a ressalva "pendente de confirmação").
- Lição 5: fontes de cada campo da declaração; modelos UnB e Unesp; SciELO e ICMJE; nota da ABNT como "pendente de confirmação".
- Lição 6: caminhos do Documentos Google corrigidos ("Última edição > painel", "Mais > Nomear esta versão"); abas dos modos de estudo do Gemini e do Claude reescritas de forma neutra, porque o roteiro não os confere.
- Lição 8: fechamento do Encerramento, com o prazo "até novembro de 2027".
- Quiz: feedbacks das questões 11 e 15 reescritos; questão 14 virou lacuna do ano ("2026"); "True/False" → "Verdadeiro/Falso" (17, 21 e 23); títulos das colunas da questão 19 diferenciados.
- Referências a "Módulo N" trocadas pelo nome da lição.

## 3. Inserções (fase B)

| Lição | Posição | Tipo |
|---|---|---|
| L2 | 10 | HTML "Classificação de situações" (5 casos; plágio, autoplágio, fabricação, uso autorizado, uso não autorizado e oculto; trava) + Continue completeBlock, antes da questão de gabarito |
| L3 | 13 | HTML "Permitido ou vedado? Agora com o artigo" (5 situações, cada uma com o artigo da Resolução), depois da questão "qual é a única permitida?" |
| L4 | 13 | HTML "Qual é o nível?" (5 atividades na AI Assessment Scale; trava) + Continue completeBlock, antes da questão de gabarito |
| L5 | 8 | Destaque com o modelo de declaração da UnB PGLA |
| L7 | 12 | HTML "Mito ou fato? Confira com a fonte" (6 afirmações, cada uma com a fonte), depois da questão |
| L8 | 8 | HTML autoavaliação do kit (7 critérios; trava) + Continue completeBlock |
| L8 | 11 | Mão na massa com o prompt de avaliação do kit |
| L8 | 14 | 🔑 Síntese do curso |

(posições no curso final; as da tabela de roteiros, no curso revisado, estão em `gerar_roteiros.py`.)

`validar.py`: APROVADO. `verificar_scorm.py --original`: APROVADO, 0 erros, 24 avisos. Os 24 avisos são o caso conhecido "correct/corrects não é id de alternativa" das questões de múltipla resposta; o pacote original tem os mesmos 24.

## 4. Navegador

Testado no `lms_mock.html` (porta 8774): a classificação da lição 2 trava o Continue; com os cinco casos certos, cada um mostra a justificativa, o Continue libera e a questão de gabarito aparece. Console sem erros.

## 5. Decisões tomadas

- **Gabaritos por título, sem mexer na estrutura.** Questões de múltipla resposta com todas as alternativas corretas (lições 2, 4 e 8) viraram conferência do gabarito da atividade logo acima. Na lição 3, a questão passou a pedir "a única permitida", que é a alternativa gravada como correta. Na lição 4, as alternativas 4 e 5 da diretriz fictícia foram renomeadas ("Canal para perguntas", "Menção ao uso de IA na disciplina"), itens que de fato faltam na diretriz.
- As atividades de classificação do roteiro ("Knowledge Check — cinco itens") entraram como HTML, com a resposta comentada caso a caso.
- Nomes dos níveis da AIAS iguais aos dos cartões da lição 4 (Planejamento assistido por IA, Execução assistida por IA, IA plena, Exploração com IA).
- Textos sem fonte no roteiro foram removidos, não reescritos.

## 6. O que não foi verificado

- Os artigos e verbetes da Resolução CNE/CP nº 1/2026 foram conferidos contra o roteiro, não contra o PDF da Resolução.
- Só a atividade da lição 2 foi percorrida no navegador; as outras usam o mesmo código e passaram no `validar.py`.
- O quiz não foi respondido até o fim no navegador; as alterações nele foram só de texto.
