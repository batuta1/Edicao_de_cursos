# Relatório: Ferramentas do ChatGPT - Essentials (revisão de texto + inserção de blocos)

**Data:** 11/12/2026 (v1) · **Pacote final:** `Onda 2/01_FINALIZADO_subir-na-LMS/ferramentas-do-chatgpt/ferramentas-do-chatgpt-essentials-scorm12-GPxvBe7u-REVISADO-v1.zip`
**Original do Articulate:** `04_NAO_REVISADO/ferramentas-do-chat-gpt/ferramentas-do-chatgpt-essentials-scorm12-GPxvBe7u.zip` (cópia em `03_VERSOES_ANTIGAS/ferramentas-do-chatgpt/original-articulate/`)

## 1. Material-fonte e mapeamento

Fonte: `Pesquisa Conteudo Onda 2/Ementa Completa/gpts-e-ferramentas-do-chatgpt-essentials/roteiros/roteiro-articulate-essentials.md`.
Mapeamento 1:1: L1 a L7 = Módulos 0 a 6 · L8 = Quiz.

## 2. Revisão de texto (fase A)

Trabalho em `05_ARQUIVOS_DE_TRABALHO/ferramentas-do-chatgpt/` (mapas em `mapas_essentials.py`; tudo se refaz com `sh refazer.sh`). **321 campos alterados** (description 142 · paragraph 65 · title 60 · feedback 31 · heading 23). `validar_texto.py`: estrutura preservada em todas as lições.

**Erros de conteúdo corrigidos**
- Fatos inventados pelo Articulate: Projetos "não compartilháveis", limite de "até vinte fontes", plano Go com pesquisa completa e voz descontinuada "em dezembro". Agora o texto traz o que diz o roteiro, incluindo a descontinuação dos GPTs personalizados em 11/12/2026.
- Os blocos "Mão na massa" traziam uma resposta inventada da IA no lugar do prompt. Agora trazem o prompt do roteiro, entre aspas triplas.
- Flashcards de compartilhamento corrigidos.
- L5, questão 9: a alternativa marcada como correta foi reescrita como "regra de recusa", que é o que o roteiro ensina.
- L6, questão 11 (múltipla resposta com todas as alternativas corretas): o enunciado passou a pedir "marque todas as associações corretas".
- Quiz: nos itens 4, 13 e 21, "True/False" virou "Verdadeiro/Falso". O item 21 foi reescrito para o fato do roteiro (uma tarefa agendada num projeto não acessa os arquivos do projeto). Os itens 8, 9, 18 e 22 foram ajustados.

Nenhum gabarito (`correct`) foi alterado. Onde a resposta marcada não se sustentava, foram reescritos o enunciado ou as alternativas em volta da alternativa já marcada.

**Demais melhorias:** objetivos na fórmula padrão e literais do roteiro, aberturas genéricas trocadas pelas do roteiro e feedbacks iniciados por "Correto." ou "Não." com o porquê.

## 3. Inserções (fase B)

| Lição | Posição | Tipo | Por quê |
|---|---|---|---|
| L1 | 8 | Título, abas das duas rotas (gratuita: Projeto; paga: plugin) e 🧭 | Escolha de rota do roteiro ausente |
| L2 | 12 | Destaque com o gabarito comentado da classificação | Gabarito ausente |
| L3 | 7 | Destaque "descrição × corpo" | Causa mais comum de habilidade não acionada |
| L4 | 12 | Três questões (permissões de app, Controles de dados, extração de instruções) + Continue | Afirmações do verdadeiro ou falso do roteiro |
| L5 | 10 | Diagnóstico de teste (a)(b)(c), accordion de sintomas, 🤓 MCP e Continue | Exercício e tabela do roteiro ausentes |
| L6 | 9 | Destaque com Imagens 2.6 | Ferramenta nativa ausente |
| L7 | 7 | HTML com a ficha do assistente (7 campos, alerta de CPF/senha) + Continue `completeBlock` | Atividade integradora: só libera com os 7 campos preenchidos |

18 blocos novos. `validar.py` APROVADO. `verificar_scorm.py` do v1: APROVADO, 0 erros e 5 avisos. Os 5 avisos são o conhecido `correct/corrects` com texto na questão de múltipla resposta da L6, que já vem do original do Rise.

## 4. Navegador (mock de LMS)

Visto em 11/12/2026: as 8 lições abrem e o quiz carrega. Os textos novos de cada lição estão presentes. Uma das questões novas da L4 respondeu "Correto" com o feedback certo. Na L7, o Continue fica travado e é liberado depois de preenchidos os 7 campos da ficha. A 375 px, nenhuma lição nem bloco HTML transborda na horizontal. Console sem erros.
**Não verificado:** as 23 questões do quiz, respondidas uma a uma.

## 5. Decisões tomadas

- A ficha da L7 trava o Continue; os demais blocos não travam.
- O que o aluno digita na ficha não sai da página (sem rede, sem armazenamento).
- O validador de blocos não aceita `<code>`: caminhos de menu aparecem em negrito.
