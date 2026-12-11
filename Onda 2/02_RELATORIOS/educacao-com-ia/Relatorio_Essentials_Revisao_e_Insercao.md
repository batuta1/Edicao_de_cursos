# Relatório: Planejamento e Avaliação com IA para Educadores - Essentials (revisão de texto + inserção de blocos)

**Data:** 10/12/2026 (v1) · **Pacote final:** `Onda 2/01_FINALIZADO_subir-na-LMS/educacao-com-ia/planejamento-e-avaliacao-com-ia-para-educadores-essentials-scorm12-p1ljkOcs-REVISADO-v1.zip`
**Original do Articulate:** `04_NAO_REVISADO/planejamento e avaliacao com IA/planejamento-e-avaliacao-com-ia-para-educadores-essentials-scorm12-p1ljkOcs.zip` (cópia em `03_VERSOES_ANTIGAS/educacao-com-ia/original-articulate/`)

## 1. Material-fonte e mapeamento

Fonte: `Pesquisa Conteudo Onda 2/Ementa Completa/educacao-com-ia-planejamento-e-avaliacao-essentials/roteiros/roteiro-articulate-essentials.md`.
Mapeamento 1:1: L1 = Módulo 0 · L2 = Módulo 1 · L3 = Módulo 2 · L4 = Módulo 3 · L5 = Módulo 4 · L6 = Módulo 5 · L7 = Módulo 6 · L8 = Síntese (Módulo 7) · L9 = Quiz.

## 2. Revisão de texto (fase A)

Trabalho em `05_ARQUIVOS_DE_TRABALHO/educacao-com-ia/` (mapas em `mapas_essentials.py`; tudo se refaz com `sh refazer.sh`). **461 campos alterados** (description 157 · paragraph 101 · title 98 · heading 49 · feedback 36 · feedbackCorrect 10 · feedbackIncorrect 10). `validar_texto.py`: estrutura preservada em todas as lições.

**Erros de conteúdo corrigidos**
- **L1:** fatos de Khanmigo e Teachy trocados (alinhamento à BNCC e idioma): Khanmigo com BNCC e português em piloto parcial; Teachy brasileira, BNCC e português nativos. A questão de verificação 8 tinha a resposta marcada (Gemini) sem sustentação; enunciado reescrito ("NÃO é uma ferramenta voltada a educadores, e sim um assistente geral?").
- **L2:** afirmação falsa "Khanmigo com BNCC em piloto" removida.
- **L3:** artigos da Resolução CNE/CP 1/2026 corrigidos (art. 15; art. 40, § 1º, V para dado sensível) e ECA Digital citado corretamente.
- **L4:** a questão 13 marcava "Nome de aluno" como resposta de uma pergunta sobre o que *deve* constar; enunciado virou "NÃO deve constar". Pilhas da classificação renomeadas para "Deve constar" / "Não deve constar". Destaque em que a IA "prometia" sempre usar códigos certos trocado por "⚠️ Não invente códigos". DUA = Desenho Universal para a Aprendizagem. Processo reescrito com os 5 passos do Khanmigo.
- **L5:** item de classificação encurtado (passava de 80 caracteres e era cortado pelo Rise).
- **L6:** a questão 22 tinha duas alternativas "não permitidas"; a terceira virou "Usar a IA para sugerir uma devolutiva e revisá-la antes de enviar". Teste de consistência da rubrica, referências a artigos e accordion permitido/vedado corrigidos.
- **L7:** caso do Common Sense Media ("nomes associados a pessoas negras"), erros de matemática do Khanmigo, checklist numerado de 1 a 9, item de classificação "Tempos de 10 + 30 + 10 + 10 min numa aula de 50 min".
- **L8:** texto final virou encerramento que aponta para o quiz.
- **Quiz:** lacunas reescritas para respostas inequívocas ("BNCC", "professor"); "True/False" → "Verdadeiro/Falso"; questão 15 reescrita para descrever a Teachy; questão 9 (múltipla resposta) reescrita; alternativa 3 da questão 1 → "pessoas negras".

Nenhum gabarito (`correct`) foi alterado: os quebrados foram consertados reescrevendo enunciado ou alternativas em volta da alternativa já marcada.

**Demais melhorias:** objetivos na fórmula padrão ("Ao final desta lição, você será capaz de:"), aberturas genéricas trocadas pelas notas do roteiro, feedbacks com o porquê, fechamentos motivacionais trocados por próximos passos.

Pacote só-texto (`essentials/…-REVISADO.zip`): `verificar_scorm.py` APROVADO, 0 erros, 0 avisos.

## 3. Inserções (fase B)

Roteiros em `gerar_roteiros.py`; HTMLs em `html/src/` (montados por `html/build.py`). Posições = índice no curso revisado.

| Lição | Posição | Tipo | Por quê |
|---|---|---|---|
| L1 | 17 | Destaque: prompt do Mão na massa (o que dizer da turma sem dado de aluno) | Prompt do roteiro ausente |
| L2 | 17 | Destaque: prompt (ler um código da BNCC e conferir no MEC) | Prompt ausente |
| L3 | 19 | HTML "Monte o seu registro de uso de IA" (5 campos, copiar) + destaque com prompt | Art. 14, § 2º sem prática |
| L4 | 14 | HTML "Entrada incompleta" + título/parágrafo + destaque com o prompt-modelo da rota B | Exercício e prompt do roteiro ausentes |
| L4 | 19 | Destaque: prompt do plano com a habilidade colada | Prompt ausente |
| L5 | 18 | HTML "Pedido sem dado pessoal" (3 critérios conferidos ao vivo) | Exercício do roteiro ausente |
| L6 | 22 | Título + parágrafo "Redação Paraná" | Exemplo brasileiro do roteiro ausente |
| L6 | 23 | Destaque: prompt da rubrica | Prompt ausente |
| L7 | 6 | HTML "Checklist de nove itens" para copiar | Ferramenta do roteiro ausente |
| L8 | 7 | HTML "Planeje o seu kit de aula" (6 passos, copiar) + Continue `completeBlock` | Atividade integradora; trava o Continue até os seis passos preenchidos |
| L8 | 19 | Destaque: síntese | Mensagem final do roteiro |

15 blocos novos. `validar.py` APROVADO; `verificar_scorm.py` do v1 contra o revisado: APROVADO, 0 erros, 0 avisos.

## 4. Navegador (mock de LMS)

Visto: o curso abre e a L8 mostra o planejador com o Continue travado ("Complete the content above"); depois de preencher os seis campos a mensagem de conclusão aparece e o Continue é liberado. Os HTMLs foram testados isolados: registro monta o texto; "Pedido sem dado pessoal" reprova o pedido original e aprova a versão exemplo; o planejador avisa quando aparece "TEA"/laudo. Console sem erros nos HTMLs.
**Não verificado no navegador:** as lições 1 a 7 uma a uma dentro do Rise e as respostas do quiz. A estrutura delas é a original do Rise, só com textos trocados, e passou nas validações.

## 5. Decisões tomadas

- O planejador da L8 trava o Continue (é a atividade integradora); os demais HTMLs não travam.
- Nenhum dado digitado nos HTMLs sai da página (sem rede, sem armazenamento).
