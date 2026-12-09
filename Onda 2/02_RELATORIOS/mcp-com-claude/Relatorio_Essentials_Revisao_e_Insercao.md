# Relatório: MCP com Claude - Essentials (revisão de texto + inserção de blocos)

**Data:** 09/12/2026 (v1) · **Pacote final:** `Onda 2/01_FINALIZADO_subir-na-LMS/mcp-com-claude/mcp-com-claude-essentials-scorm12-lWYlZzOl-REVISADO-v1.zip`
**Original do Articulate:** `04_NAO_REVISADO/mcp-com-claude/mcp-com-claude-essentials-scorm12-lWYlZzOl.zip` (cópia em `03_VERSOES_ANTIGAS/mcp-com-claude/original-articulate/`)

## 1. Material-fonte e mapeamento

Fonte: `Pesquisa Conteudo Onda 2/Ementa Completa/mcp-com-claude-hands-on/roteiros/roteiro-articulate-essentials.md`.
Mapeamento 1:1: L1 = Módulo 0 · L2 = Módulo 1 · L3 = Módulo 2 · L4 = Módulo 3 · L5 = Módulo 4 · L6 = Módulo 5 · L7 = Módulo 6 + Encerramento · L8 = Quiz (17 questões).

## 2. Revisão de texto (fase A)

Trabalho em `05_ARQUIVOS_DE_TRABALHO/mcp-com-claude/` (mapas em `mapas_essentials.py`; tudo se refaz com `sh refazer.sh`). **519 campos alterados** (L1 65 · L2 76 · L3 77 · L4 55 · L5 70 · L6 69 · L7 52 · Quiz 55). `validar_texto.py`: estrutura preservada em todas as lições.

**Erros de conteúdo corrigidos**
- **L1:** o accordion de planos inventava recursos de Max/Ultra; reescrito pela tabela do roteiro (Free: um conector personalizado; Pro em diante: vários). Abas de superfícies com o Cowork descrito com cautela. A questão de verificação marcava "Claude Code" como correta para uma pergunta que não a sustentava; enunciado reescrito ("o que você NÃO terá no Free") para a alternativa marcada ficar certa.
- **L2:** a questão sobre o selo do diretório tinha a alternativa certa trocada com uma falsa ("Auditado"); reescrita para a marcada dizer "Verificado: não garante uma auditoria de segurança". Linha do tempo com datas e descrições conferidas no roteiro.
- **L3:** abas e flashcards de Manual/Auto/Skip divergiam da tabela oficial da central de ajuda; corrigidos. A questão de múltipla resposta (12 afirmações) tinha gabarito incoerente; afirmações reescritas para as três marcadas (trifeta, permissão para excluir eventos, conduta diante de injeção) serem as verdadeiras, com feedback de acerto e de erro.
- **L4:** accordion de erros de conexão alinhado à tabela do roteiro (ENOENT, ${APPDATA}, porta 443, URL duplicada).
- **L5:** na atividade de classificação, o item "Entre 10 e 30 ferramentas ativas" estava na pilha errada; texto ajustado para a pilha Automático. Feedbacks da questão das 35 ferramentas reescritos.
- **L6:** itens da classificação reescritos para casarem com as pilhas (três do Claude, dois de ferramenta externa); questão de associação com as quatro formas de repetir (Projeto, tarefa agendada, plugin, `.mcp.json`) e o status "Pending approval" corrigido.
- **L7:** questão de múltipla resposta reconstruída sobre uma ficha concreta, em que só B e F estão certas.
- **Quiz:** feedbacks reescritos; lacunas trocadas para "aprovação" e "plano" (as respostas anteriores não batiam com o enunciado); "True/False" → "Verdadeiro/Falso"; a questão 16 passou a afirmar algo verificável (servidor em `localhost` entra no Claude Desktop pelo `claude_desktop_config.json`).

**Demais melhorias:** aberturas genéricas trocadas pelas notas de encadeamento do roteiro, objetivos na fórmula padrão, feedbacks "Esta opção está incorreta" → "Não." + porquê, fechamentos motivacionais trocados pelos próximos passos.

Pacote só-texto: `05_ARQUIVOS_DE_TRABALHO/mcp-com-claude/essentials/…-REVISADO.zip` — `verificar_scorm.py` APROVADO (0 erros; 11 avisos, todos do tipo "correct/corrects não é id" em múltipla resposta, já presentes no original, que tinha 13).

## 3. Inserções (fase B)

Roteiros em `gerar_roteiros.py`; HTMLs em `html/src/` (montados por `html/build.py`). Posições = índice no curso revisado.

| Lição | Posição | Tipo | Por quê |
|---|---|---|---|
| L1 | 14 | Parágrafo "🏁 Ponto de controle" com o caminho Claude > "+" > Conectores | Ponto de controle do roteiro ausente |
| L1 | 18 | Destaque: prompt do Mão na massa | Prompt do roteiro ausente |
| L2 | 20 | Destaque: prompt do Mão na massa | Prompt ausente |
| L3 | 10 | HTML "Permissão + modo: o que acontece?" (7 combinações + tabela oficial) | Objetivo de prever o comportamento por permissão e modo sem prática |
| L3 | 22 | Destaque: prompt do Mão na massa | Prompt ausente |
| L4 | 9 | HTML com o `claude_desktop_config.json` (Windows) para copiar | Bloco de código do roteiro ausente |
| L4 | 16 | HTML "Verdadeiro ou falso" (3 afirmações sobre configuração) | Verificação do roteiro ausente |
| L4 | 18 | Destaque: prompt do Mão na massa | Prompt ausente |
| L5 | 14 | Título + parágrafo "Limites que você percebe" | Limites do roteiro ausentes |
| L5 | 22 | Destaque: prompt do Mão na massa | Prompt ausente |
| L6 | 15 | Título + parágrafo "Claude Code e Claude Desktop" | Diferença do `.mcp.json` ausente |
| L6 | 22 | Destaque: prompt do Mão na massa | Prompt ausente |
| L7 | 7 | HTML "Ficha de fluxo" (6 campos, copiar) + Continue `completeBlock` | Atividade integradora; trava o Continue até os seis itens preenchidos |
| L7 | 14 | Destaque: prompt do Mão na massa | Prompt ausente |

15 blocos novos. `validar.py` APROVADO; `verificar_scorm.py` do v1 contra o revisado: APROVADO, 0 erros, 11 avisos (os mesmos da fase A).

## 4. Navegador (mock de LMS)

Visto: as 7 lições abrem e os Continues avançam até o fim; o HTML da L3 responde (feedback por combinação, contador); a questão de múltipla resposta da L3 corrige como "Correct" com as três marcadas, confirmando que os avisos de `corrects` não afetam a correção; na L7 o Continue fica oculto até a ficha ter os seis campos e aparece depois; retomada do progresso funcionou ao recarregar. Quiz: questões 1–6 respondidas no navegador, todas "Correct". Os 8 HTMLs medidos a 340 px: nenhum rola para o lado (a tabela da L3 foi ajustada para isso).
Não verificado no navegador: as questões de associação do quiz (7 e 10) e as seguintes (8–17), porque o arrastar não funciona na automação; a estrutura delas é a original do Rise, só com textos trocados.

## 5. Decisões tomadas

- Gabaritos quebrados foram consertados reescrevendo os textos em volta da alternativa já marcada, sem mexer em `correct`, para não alterar a estrutura do Rise.
- Na L7 o Continue fica travado pela ficha; no Hands On a mesma ficha não trava (lá o fechamento é o checklist do Projeto Final).
- A descrição do curso (capa) não foi alterada.
