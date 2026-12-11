# Multiagentes: coordenação de múltiplos agentes de IA — Essentials

**Público-Alvo:** usuários avançados de IA, analistas, automadores e profissionais de tecnologia, inclusive quem não programa.

**Objetivo Geral:** capacitar o participante a decidir, com base em critérios e evidências, quando um trabalho justifica vários agentes de IA e a esboçar, em nível conceitual, uma equipe de agentes com papéis, contratos de entrada e saída, critérios de parada, pontos de aprovação humana e forma de avaliação, comparando-a com um agente único.

**Pré-requisitos:** curso Agentes de IA — Essentials. Noções de MCP e de workflows são desejáveis, mas não obrigatórias. Nenhuma conta, instalação ou conhecimento de programação é exigido.

**Formato:** autoinstrucional e assíncrono, 132 minutos, resolvido integralmente dentro do curso.

> Nota de atualização: as informações sobre ferramentas, recursos e custos refletem a documentação consultada em 18/11/2026. Recursos identificados como experimentais ou em pré-visualização estão sujeitos a mudança.

## Estrutura do Curso

| Nível | Módulo | Título | Tempo |
|---|---|---|---|
| Nível 1 — Fundamentos | 1 | Do agente único à equipe de agentes | 31 min |
| Nível 1 — Fundamentos | 2 | Dividir ou não dividir: evidências, custos e falhas | 33 min |
| Nível 2 — Projeto e supervisão | 3 | Desenhar a equipe: papéis, contratos e critérios de parada | 29 min |
| Nível 2 — Projeto e supervisão | 4 | Supervisionar a equipe: segurança, aprovação humana, observabilidade e avaliação | 27 min |
| Integração | 5 | Síntese e Aplicação Integrada | 12 min |
| | | **Total** | **132 min** |

> Estouro declarado: o total de 132 minutos excede em 2 minutos o alvo de 100–130. A proposta de ajuste consta de `carga-horaria/carga-horaria-essentials.md`; nenhum tempo unitário foi reduzido.

Os módulos são cumulativos. O Módulo 1 estabelece o vocabulário; o Módulo 2 ensina a decidir se a divisão compensa; o Módulo 3 trata do desenho; o Módulo 4, do controle; o Módulo 5 integra as decisões em um único cenário.

**Fio condutor do curso:** começar com um agente e dividir o trabalho apenas quando houver partes independentes, um critério para verificar cada parte e um motivo mensurável que compense o custo adicional. O princípio é apresentado no Módulo 1 e retomado em todos os módulos.

**Anexos:** Glossário (ao final). Não há módulo opcional.

> Decisão de estrutura: a trilha Essentials não opera nenhuma ferramenta; por isso não há Módulo 0 de instalação. Os pré-requisitos constam da Identificação e o Módulo 1 abre com uma verificação diagnóstica dos conceitos do curso Agentes de IA — Essentials.

---

# Módulo 1 — Do agente único à equipe de agentes

> Ponto de partida: retoma o conceito de agente e introduz a coordenação entre vários agentes.

## Descrição

- **Objetivos da Aula:** apresentar a definição de sistema multiagente, os papéis de orquestrador e trabalhador, os sete padrões de coordenação mais recorrentes e a forma como o Claude Code e o n8n os implementam; estabelecer o princípio da solução mais simples.
- **Habilidades Esperadas:** ao concluir, o participante classifica sozinho uma situação descrita em texto no padrão de coordenação adequado e distingue quando a situação dispensa mais de um agente.

## Conteúdo

### Verificação diagnóstica

- **📸 Sugestão de Prints:** não se aplica; atividade conceitual resolvida em bloco de pergunta do curso.

Questão de múltipla escolha, resolvida antes do texto, para confirmar o pré-requisito.

Enunciado: o que caracteriza um agente de IA, em comparação com um assistente que apenas responde a perguntas?

- a) Utiliza um modelo de linguagem maior.
- b) Recebe um objetivo, decide os passos e usa ferramentas em ciclo até concluir, conferindo o resultado de cada ação. **(correta)**
- c) Executa sempre a mesma sequência de passos, definida previamente em código.
- d) Responde em vários idiomas e mantém memória da conversa.

Feedback de acerto: correto. O ciclo de decisão e uso de ferramentas é o que define o agente; um sistema multiagente reúne vários desses ciclos.
Feedback de erro: recomenda-se revisar o curso Agentes de IA — Essentials. O tamanho do modelo e a memória não definem um agente; uma sequência fixa de passos caracteriza um workflow, não um agente.

### O que é um sistema multiagente

- **📸 Sugestão de Prints:** não se aplica; recomenda-se diagrama com um retângulo "Objetivo" no topo, um retângulo "Coordenação (agente, fluxo fixo ou pessoa)" no centro e três retângulos "Agente A / Agente B / Agente C" abaixo, cada um com a legenda "instruções + ferramentas + limites".

Um sistema multiagente reúne vários agentes de IA com funções distintas, cada um com instruções, ferramentas e limites próprios, coordenados para um objetivo comum. Em comparação com um agente único, acrescentam-se três elementos: a comunicação entre os agentes, uma memória ou área de trabalho compartilhada e uma lógica de orquestração, isto é, a regra que decide quem trabalha, em que ordem e quando o trabalho termina.

A coordenação pode ser exercida de três modos: por um agente central, denominado orquestrador, líder ou supervisor; por um fluxo fixo, definido previamente; ou por uma pessoa. Os agentes que executam partes delimitadas recebem o nome de trabalhadores ou especialistas.

Cumpre distinguir workflow de agente. No workflow, o modelo de linguagem e as ferramentas percorrem caminhos definidos em código; no agente, o próprio modelo dirige o processo. A Anthropic, desenvolvedora do Claude, recomenda buscar a solução mais simples possível e aumentar a complexidade apenas quando necessário. Esse é o fio condutor do curso.

Dois termos técnicos acompanham todo o curso. O token é a unidade de texto que o modelo lê e escreve, aproximadamente um fragmento de palavra; é a base de cálculo do custo. A janela de contexto é tudo o que o modelo considera em uma chamada; cada agente possui a sua, o que permite dividir um volume de informação que não caberia em um único agente, mas também impede que um agente conheça o que outro leu.

### Os padrões de coordenação

- **📸 Sugestão de Prints:** não se aplica; recomenda-se quadro comparativo diagramado com os oito padrões, um ícone neutro por linha e as colunas da tabela abaixo.

| Padrão | Como funciona | Quando tende a servir | Exemplo |
|---|---|---|---|
| Agente único com ferramentas | Um só agente escolhe entre várias ferramentas | Primeira opção a tentar | Assistente que consulta planilha e agenda |
| Pipeline (encadeamento) | Etapas em ordem fixa; a saída de uma é a entrada da seguinte | Sequência conhecida e estável | Extrair, traduzir e resumir um documento |
| Paralelização | Partes independentes executadas ao mesmo tempo | Partes que não dependem umas das outras | Pesquisar três fontes simultaneamente |
| Supervisor/trabalhador | Um agente central divide a tarefa, delega e sintetiza | Subtarefas que não podem ser previstas | Pesquisa ampla com subtópicos definidos durante a execução |
| Roteador | Classifica a entrada e a envia ao especialista adequado; pode ser regra fixa ou modelo de linguagem | Categorias distintas de demanda | Triagem de mensagens por assunto |
| Debate ou avaliador-otimizador | Um agente produz; outro critica até atingir o critério | Critério de qualidade claro | Redação revisada até cumprir uma rubrica |
| Enxame (swarm) | Agentes coordenam-se entre pares, sem chefe fixo | Exploração aberta; raramente recomendado a iniciantes | Agentes que trocam hipóteses diretamente |
| Escalonamento humano | O fluxo pausa para uma pessoa aprovar ou negar | Ações irreversíveis ou de alto impacto | Aprovação antes de responder a um cliente |

O padrão supervisor/trabalhador merece destaque porque é o mais utilizado nas ferramentas-âncora. Nele, o agente central não conhece de antemão todas as subtarefas: decide-as durante a execução, distribui-as e reúne os resultados.

### Agente como ferramenta e handoff

- **📸 Sugestão de Prints:** não se aplica; recomenda-se diagrama com duas colunas: à esquerda, "Agente como ferramenta" (usuário ↔ agente principal ↔ especialista, com a seta de resposta voltando ao principal); à direita, "Handoff" (usuário ↔ especialista, com o agente principal saindo da conversa).

Há duas formas de envolver um especialista. No agente como ferramenta, o agente principal chama o especialista como chamaria qualquer ferramenta, recebe a resposta e continua responsável pela conversa. No handoff, ou passagem de bastão, o controle da conversa é transferido ao especialista, que passa a responder diretamente ao usuário.

Convém registrar que, em 18/11/2026, nem o Claude Code nem o n8n oferecem handoff nativo de conversa; ambos trabalham com o modelo de agente como ferramenta. O handoff é oferecido por bibliotecas de programação, como o OpenAI Agents SDK, citado aqui apenas como referência conceitual.

### Como as ferramentas-âncora materializam os padrões

- **📸 Sugestão de Prints:** (1) Tela do n8n com o canvas de um workflow contendo, da esquerda para a direita, o gatilho "When chat message received", um nó "AI Agent" e, ligados ao conector "Tool" na parte inferior do AI Agent, dois nós "AI Agent Tool" rotulados "Pesquisador" e "Redator"; destacar com contorno o conector Tool. (2) Tela do Claude Code em terminal exibindo, abaixo do campo de mensagem, o painel com um subagente em execução e o nome do subagente visível.

No Claude Code, assistente de programação da Anthropic, o recurso estável é o subagente: um agente chamado pela conversa principal, que trabalha em janela de contexto própria e devolve apenas um resumo. No n8n, plataforma visual de automação, o padrão principal é o nó AI Agent Tool: um AI Agent raiz chama outros agentes como se fossem ferramentas. Os demais recursos de cada ferramenta são tratados no Módulo 3.

> Princípio do curso: começar com um agente; dividir apenas quando houver partes independentes, critério de verificação para cada parte e motivo mensurável.

### Verificação Formativa

- **📸 Sugestão de Prints:** não se aplica.

Tempo estimado: 4 min.

Enunciado: em uma central de atendimento, um agente recebe a mensagem, chama um especialista em cobrança como ferramenta, recebe a resposta e a apresenta ao cliente. Qual descrição é a correta?

- a) Trata-se de handoff, pois o especialista em cobrança produziu a resposta.
- b) Trata-se de agente como ferramenta, pois o agente principal permanece responsável pela conversa. **(correta)**
- c) Trata-se de enxame, pois dois agentes participaram.
- d) Trata-se de pipeline, pois houve duas etapas.

Feedback de acerto: correto. O especialista produziu conteúdo, mas não assumiu a conversa; esse é o modelo usado pelo Claude Code e pelo n8n.
Feedback de erro: no handoff o especialista passaria a falar diretamente com o cliente; no enxame não há agente principal; no pipeline as etapas seriam fixas, sem decisão de chamar o especialista.

### Aplicação Conceitual

- **📸 Sugestão de Prints:** não se aplica.

Atividade de classificação. Instrução: associar cada situação ao padrão de coordenação mais adequado.

| Situação | Padrão correto |
|---|---|
| Mensagens de clientes chegam sobre cobrança, entrega ou conta e cada uma deve ir a quem entende do assunto | Roteador |
| Um texto é redigido e revisado repetidamente até cumprir uma lista de critérios | Debate ou avaliador-otimizador |
| Três relatórios públicos independentes precisam ser resumidos para o mesmo prazo | Paralelização |
| Um documento é extraído, traduzido e resumido sempre nessa ordem | Pipeline |
| Uma pesquisa ampla cujos subtópicos só se conhecem durante o trabalho | Supervisor/trabalhador |
| Um assistente consulta a agenda e uma planilha para marcar uma reunião | Agente único com ferramentas |

Feedback final: o critério de classificação é a relação entre as partes. Partes em ordem fixa indicam pipeline; partes independentes, paralelização; partes desconhecidas no início, supervisor; categorias distintas, roteador; ciclo de crítica, avaliador. Quando uma única sequência resolve com poucas ferramentas, a divisão é dispensável.

---

# Módulo 2 — Dividir ou não dividir: evidências, custos e falhas

> Pré-requisito: o vocabulário do Módulo 1; o foco desloca-se da descrição para a decisão.

## Descrição

- **Objetivos da Aula:** apresentar as evidências publicadas sobre ganhos e perdas de sistemas multiagente, a ordem de grandeza do custo adicional, os modos de falha catalogados e uma heurística de decisão.
- **Habilidades Esperadas:** ao concluir, o participante decide sozinho, diante de uma tarefa descrita, se a mantém com um agente único ou a divide, justificando a decisão com ao menos dois critérios.

## Conteúdo

### Quando vários agentes ajudam

- **📸 Sugestão de Prints:** não se aplica; recomenda-se gráfico de barras com duas barras ("agente único" e "líder + subagentes") e a anotação "+90,2% na avaliação interna; cerca de 15 vezes os tokens de um chat".

Vários agentes tendem a ajudar quando o trabalho pode ser dividido em partes independentes, amplas e que, somadas, excederiam a janela de contexto de um único agente. O caso mais documentado é o sistema de pesquisa da Anthropic, em produção: um agente líder planeja a investigação e cria subagentes que pesquisam em paralelo e devolvem os achados.

Na avaliação interna da Anthropic, publicada em junho de 2025, esse arranjo, com o modelo Claude Opus 4 como líder e o Claude Sonnet 4 nos subagentes, superou em 90,2% um agente único Claude Opus 4. A paralelização reduziu em até 90% o tempo de consultas complexas. O custo, porém, foi de cerca de 15 vezes os tokens de uma conversa comum, enquanto um agente isolado consome cerca de 4 vezes. A própria Anthropic adverte que tarefas de programação e tarefas com muitas dependências entre agentes são encaixes ruins.

### Quando vários agentes atrapalham

- **📸 Sugestão de Prints:** não se aplica; recomenda-se quadro com duas colunas, "Tarefa paralelizável (finanças): +80,9%" e "Tarefa sequencial (planejamento): −39% a −70%".

Um estudo controlado do Google Research, divulgado entre dezembro de 2025 e janeiro de 2026, comparou 180 configurações de agentes com três famílias de modelos. A coordenação centralizada melhorou em 80,9% uma tarefa financeira paralelizável, mas todas as variantes multiagente pioraram de 39% a 70% em uma tarefa de planejamento sequencial. Agentes independentes, sem comunicação entre si, amplificaram erros 17,2 vezes; com um coordenador central, a amplificação caiu para 4,4 vezes.

A empresa Cognition, desenvolvedora do agente Devin, relatou um exemplo didático: ao dividir a construção de um jogo simples entre dois subagentes, um produziu o cenário em um estilo visual e o outro, um personagem incompatível. Cada subagente tomou decisões implícitas que o outro desconhecia. A lição é que ações carregam decisões, e partes que dependem dessas decisões não devem ser separadas.

### Por que sistemas multiagente falham

- **📸 Sugestão de Prints:** não se aplica; recomenda-se diagrama com três colunas, uma por categoria MAST, e dois exemplos curtos sob cada uma.

A taxonomia MAST, apresentada na conferência NeurIPS 2025 a partir de mais de 1.600 execuções anotadas, organiza 14 modos de falha em três categorias. A primeira é a especificação: papéis e tarefas mal definidos. A segunda é o desalinhamento entre agentes: informação retida, conversa que se desvia do objetivo ou agente que ignora o outro. A terceira é a verificação e o término: encerrar cedo demais, não verificar o resultado ou verificá-lo de forma incorreta. Os autores observam que, em testes populares, o ganho dos sistemas multiagente sobre agentes únicos costuma ser mínimo.

### Custo e heurística de decisão

- **📸 Sugestão de Prints:** não se aplica; recomenda-se cartão com a fórmula didática e as cinco perguntas numeradas.

Quanto ao custo, a documentação do n8n estima que sistemas multiagente consumam de 10 a 20 vezes os tokens de um agente único. Uma fórmula didática ajuda a raciocinar: custo aproximado = número de agentes × contexto médio por chamada × número de chamadas × preço do modelo. Reduzir qualquer fator reduz o custo; as reduções mais eficazes costumam ser usar menos agentes e modelos menores nos especialistas.

Este curso propõe, como heurística derivada das fontes, cinco perguntas antes de dividir o trabalho:

1. As partes podem avançar sem esperar umas pelas outras?
2. Cada parte tem entrada e saída claras e verificáveis?
3. O agente único excede a janela de contexto ou escolhe mal entre muitas ferramentas?
4. O ganho esperado em qualidade ou tempo compensa um consumo de 4 a 15 vezes maior?
5. Existe forma de medir se o resultado ficou melhor que o do agente único?

Com menos de três respostas afirmativas, recomenda-se permanecer com um agente.

### Exemplo Aplicado

- **📸 Sugestão de Prints:** não se aplica.

| Evidência | Resultado | O que ensina |
|---|---|---|
| Anthropic Research (produção) | +90,2% em pesquisa ampla; ~15 vezes os tokens | Paralelizar compensa em pesquisa ampla, a custo alto |
| Google Research — finanças | +80,9% com coordenação central | Tarefas paralelizáveis ganham com um coordenador |
| Google Research — planejamento | −39% a −70% em todas as variantes | Tarefas sequenciais pioram ao serem divididas |
| Google Research — erros | 17,2 vezes sem coordenação; 4,4 vezes com coordenação | Coordenação central contém a propagação de erro |
| Cognition — jogo simples | Partes incompatíveis | Decisões implícitas não devem ser separadas |
| MAST — NeurIPS 2025 | 14 modos de falha em 3 categorias | Especificar, alinhar e verificar são as defesas |

### Verificação Formativa

- **📸 Sugestão de Prints:** não se aplica.

Tempo estimado: 4 min.

Enunciado: uma equipe deseja dividir entre três agentes a elaboração de um cronograma de obra em que cada etapa depende do término da anterior. O que as evidências indicam?

- a) A divisão deve melhorar o resultado, pois três agentes analisam mais informação.
- b) A divisão tende a piorar o resultado, pois tarefas sequenciais perderam de 39% a 70% no estudo do Google. **(correta)**
- c) A divisão é neutra; apenas o custo aumenta.
- d) A divisão é indicada desde que cada agente use um modelo diferente.

Feedback de acerto: correto. Dependência em cadeia é o caso em que a divisão mais prejudica; um agente único ou um pipeline simples é preferível.
Feedback de erro: mais informação não compensa dependências entre as partes. As evidências mostram perda de qualidade, não apenas de custo, e trocar o modelo não remove a dependência.

### Aplicação Conceitual

- **📸 Sugestão de Prints:** não se aplica.

Cenário: solicita-se "preparar um comparativo de preço, limites e recursos de três ferramentas de automação para a diretoria, com fonte e data de cada número". Aplicar as cinco perguntas e decidir.

Pergunta: qual decisão é mais bem justificada?

- a) Agente único, porque toda pesquisa deve ser feita por um só agente.
- b) Três pesquisadores em paralelo, um por ferramenta, e um verificador que confere cada número na fonte, porque as partes são independentes, a saída é verificável e a qualidade pode ser medida pela conferência das fontes. **(correta)**
- c) Enxame de cinco agentes, para que discutam livremente.
- d) Pipeline de três etapas, uma por ferramenta, em ordem fixa.

Feedback de acerto: correto. A tarefa recebe ao menos quatro respostas afirmativas: partes independentes, saída verificável (número, fonte, data), volume que pode exceder um contexto e forma de medir. Ainda assim, recomenda-se comparar com um agente único na primeira execução.
Feedback de erro: o agente único não está proibido, mas desconsidera a independência das partes; o enxame acrescenta custo sem coordenação; o pipeline impõe ordem onde não há dependência.

---

# Módulo 3 — Desenhar a equipe: papéis, contratos e critérios de parada

> Pré-requisito: a decisão de dividir, tomada no Módulo 2; o foco passa à especificação de cada agente.

## Descrição

- **Objetivos da Aula:** apresentar a decomposição de um objetivo, o cartão de papel, o contrato de entrada e saída, o tratamento de contexto, estado, memória e artefatos, os critérios de parada e os recursos correspondentes no Claude Code e no n8n.
- **Habilidades Esperadas:** ao concluir, o participante redige sozinho o cartão de papel de um agente com missão, entradas, entregas, ferramentas, proibições, critério de parada e procedimento de falha, e identifica um cartão incompleto.

## Conteúdo

### Decompor o objetivo

- **📸 Sugestão de Prints:** não se aplica; recomenda-se diagrama com cinco caixas: "Definir critérios" no topo; "Pesquisar ferramenta A", "Pesquisar ferramenta B" e "Pesquisar ferramenta C" lado a lado abaixo; "Verificar e consolidar" na base; setas do topo para as três do meio e das três do meio para a base.

O desenho começa pela decomposição do objetivo em subtarefas, com a indicação de quais dependem de outras e quais podem ocorrer em paralelo. No exemplo do comparativo para a diretoria, a decomposição produz cinco subtarefas: definir os critérios de comparação; pesquisar cada uma das três ferramentas; e verificar e consolidar. As três pesquisas são independentes entre si, mas todas dependem dos critérios, e a consolidação depende das três. Somente as pesquisas são candidatas a execução paralela.

Erro frequente nessa etapa é dividir em partes que dependem umas das outras, o que produz um pipeline disfarçado de paralelo e reproduz a falha relatada pela Cognition.

### O cartão de papel

- **📸 Sugestão de Prints:** não se aplica; recomenda-se ficha visual com os oito campos do cartão, preenchidos com o exemplo abaixo.

Cada subtarefa candidata a agente recebe um cartão de papel, modelo proposto por este curso a partir das boas práticas das fontes. O exemplo a seguir descreve o pesquisador da ferramenta A.

| Campo | Conteúdo do exemplo |
|---|---|
| PAPEL | Pesquisador da ferramenta A |
| MISSÃO | Levantar preço mensal, limites e recursos da ferramenta A em fontes oficiais |
| RECEBE | Lista de critérios definida na primeira subtarefa |
| ENTREGA | Registro estruturado com os seis campos do contrato |
| FERRAMENTAS PERMITIDAS | Busca na web e leitura de páginas |
| PROIBIDO | Usar fontes não oficiais; estimar valores ausentes; editar arquivos |
| PARA QUANDO | Todos os critérios preenchidos com fonte oficial, ou no máximo cinco ciclos |
| SE FALHAR | Devolver o campo vazio com a indicação "não encontrado" e a fonte consultada |

Recomenda-se que nenhum papel se sobreponha a outro e que todo cartão contenha os campos PROIBIDO e PARA QUANDO, pois são os que previnem duplicidade de trabalho e ciclos sem fim.

### O contrato de entrada e saída

- **📸 Sugestão de Prints:** não se aplica; recomenda-se tabela com os seis campos do contrato e uma linha de exemplo preenchida.

O contrato é o acordo explícito do que cada agente recebe e devolve. Quando a saída é estruturada em campos fixos, o agente seguinte trabalha sem interpretar texto livre. O formato mais usado é o JSON, uma forma padronizada de registrar pares "campo: valor" que programas e agentes leem sem ambiguidade. O contrato do pesquisador tem seis campos:

| Campo | Significado | Exemplo |
|---|---|---|
| ferramenta | Nome da ferramenta pesquisada | Ferramenta A |
| preco_mensal | Valor numérico encontrado | 20 |
| moeda | Moeda do valor | USD |
| fonte_url | Endereço da página oficial | endereço da página de preços |
| data_consulta | Data no formato ano-mês-dia | 2026-11-18 |
| confianca | Alta, média ou baixa | alta |

O teste do contrato é simples: o agente verificador deve conseguir trabalhar apenas com esses campos. No n8n, a exigência de saída estruturada corresponde à opção Require Specific Output Format do nó AI Agent Tool; nos workflows dinâmicos do Claude Code, a um esquema que valida a resposta do subagente.

### Contexto, estado, memória e artefatos

- **📸 Sugestão de Prints:** não se aplica.

Subagentes e colegas de equipe não herdam o histórico da conversa principal; recebem apenas a mensagem de delegação, as próprias instruções e, no Claude Code, os arquivos de orientação do projeto. Todo contexto necessário deve, portanto, constar da delegação. O estado corresponde ao que já foi feito e decidido, como uma lista de tarefas e seus resultados. A memória guarda informação entre turnos ou sessões. Os artefatos são arquivos ou documentos produzidos e repassados, como relatórios e planilhas. Recomenda-se passar identificadores ou endereços dos artefatos, em vez do conteúdo completo, o que reduz custo e exposição de dados.

### Critérios de parada

- **📸 Sugestão de Prints:** (1) Tela do n8n com o painel de parâmetros de um nó AI Agent Tool aberto e a seção Options expandida, destacando o campo "Max Iterations". (2) Arquivo de subagente do Claude Code aberto em editor de texto, com o cabeçalho entre as linhas "---" visível e a linha "maxTurns" destacada.

O critério de parada encerra o trabalho: meta atingida, número máximo de iterações, tempo ou custo. Sem ele, um agente pode repetir ciclos indefinidamente. No n8n, o parâmetro Max Iterations limita os ciclos de cada agente; no Claude Code, o campo maxTurns limita os turnos de um subagente. Em ciclos de autocorreção, as fontes recomendam teto de duas a três rodadas, ou a regra de encerrar quando duas rodadas consecutivas não apresentarem progresso.

### Recursos de cada ferramenta

- **📸 Sugestão de Prints:** não se aplica; recomenda-se quadro diagramado com a tabela abaixo.

| Ferramenta | Recurso | Quem decide o próximo passo | Quando usar | Situação em 18/11/2026 |
|---|---|---|---|---|
| Claude Code | Subagente | O Claude, turno a turno | Tarefa focada em que só o resultado importa | Estável |
| Claude Code | Equipe de agentes (agent teams) | Líder e colegas, por mensagens e lista de tarefas | Trabalho que exige discussão entre os agentes | Experimental, desligado por padrão |
| Claude Code | Workflow dinâmico | Um roteiro escrito em código | Dezenas de subagentes com plano previsível | Disponível em planos pagos |
| n8n | AI Agent Tool | O AI Agent raiz, em tempo de execução | Delegação dinâmica a especialistas | Estável |
| n8n | Sub-workflow (Call n8n Workflow Tool) | A sequência definida no fluxo | Etapas previsíveis, reutilizáveis e testáveis isoladamente | Estável |
| n8n | Switch e IF | Regra fixa | Categoria conhecida; portão de qualidade | Estável |

A orientação do n8n resume a escolha: usar roteamento determinístico, por regra fixa, quando possível, e roteamento por agente quando necessário. Nas equipes de agentes do Claude Code, a documentação recomenda começar com três a cinco colegas e registra consumo aproximado de sete vezes mais tokens do que uma sessão comum quando os colegas operam em modo de planejamento.

### Exemplo Aplicado

- **📸 Sugestão de Prints:** não se aplica.

Exemplo resolvido da equipe do comparativo: um agente define os critérios (agente único, pois a tarefa é curta); três pesquisadores, um por ferramenta, executam em paralelo, cada um com o cartão de papel e o contrato de seis campos; um verificador recebe os três registros, confere cada número na fonte e devolve a tabela final; o critério de parada geral é a tabela completa ou cinco ciclos por agente; um único agente executa a mesma tarefa como linha de base para comparação.

### Verificação Formativa

- **📸 Sugestão de Prints:** não se aplica.

Tempo estimado: 4 min.

Enunciado: um subagente entregou um relatório que contradiz uma decisão tomada mais cedo na conversa principal. Qual é a causa mais provável?

- a) O subagente usou um modelo de linguagem inferior.
- b) O subagente não herda o histórico da conversa principal e a decisão não constava da delegação. **(correta)**
- c) O limite de iterações foi atingido.
- d) Houve falha de permissão.

Feedback de acerto: correto. O contexto de cada agente é próprio; decisões relevantes devem ser repetidas na mensagem de delegação.
Feedback de erro: o modelo e o limite de iterações afetam qualidade e duração, mas não explicam uma contradição com decisão anterior; falha de permissão impediria a ação, sem alterar seu conteúdo.

### Aplicação Conceitual

- **📸 Sugestão de Prints:** não se aplica.

Cartão apresentado: PAPEL: Revisor de texto. MISSÃO: apontar problemas de clareza. RECEBE: rascunho em texto. ENTREGA: lista numerada de problemas. FERRAMENTAS: leitura de arquivos. PROIBIDO: editar arquivos. SE FALHAR: informar o trecho que não pôde ser analisado.

Pergunta: qual campo ausente permite que o revisor e o redator repitam ciclos indefinidamente?

- a) MISSÃO. b) ENTREGA. c) PARA QUANDO. **(correta)** d) FERRAMENTAS PERMITIDAS.

Feedback de acerto: correto. Sem critério de parada, o ciclo de revisão não termina; recomenda-se "nenhum problema grave restante ou no máximo três rodadas".
Feedback de erro: os campos indicados estão presentes no cartão. O campo ausente é o que define quando o trabalho termina.

---

# Módulo 4 — Supervisionar a equipe: segurança, aprovação humana, observabilidade e avaliação

> Pré-requisito: a equipe desenhada no Módulo 3; o foco passa ao controle durante e após a execução.

## Descrição

- **Objetivos da Aula:** apresentar os riscos específicos de sistemas multiagente, os controles disponíveis (menor privilégio, aprovação humana, tratamento de mensagens entre agentes), os cuidados com dados pessoais, os sinais de observabilidade e o roteiro de avaliação.
- **Habilidades Esperadas:** ao concluir, o participante indica sozinho, em um fluxo descrito, onde inserir aprovação humana, que permissões retirar de cada agente e que métricas acompanhar para comparar a equipe com um agente único.

## Conteúdo

### Riscos específicos

- **📸 Sugestão de Prints:** não se aplica; recomenda-se diagrama com três agentes em sequência e uma seta vermelha indicando "instrução maliciosa lida pelo Agente A é repassada ao Agente B", acompanhada de legenda textual que não dependa da cor.

Cada agente adicional lê conteúdo, dispõe de ferramentas e troca mensagens, o que amplia a superfície de ataque, isto é, o conjunto de pontos por onde um problema pode entrar. O OWASP Top 10 for Agentic Applications 2026, publicado em dezembro de 2025 pela fundação OWASP, cataloga dez riscos de aplicações com agentes. Quatro são centrais para equipes de agentes: ASI01, sequestro de objetivo, quando conteúdo malicioso altera o objetivo do agente; ASI07, comunicação insegura entre agentes, quando mensagens sem autenticação permitem falsificação ou injeção; ASI08, falhas em cascata, quando o erro de um agente é tratado como fato pelos seguintes; e ASI10, agentes comprometidos, que passam a agir fora do escopo.

O mecanismo mais comum é a injeção de instruções (prompt injection): um texto malicioso, lido por um agente em uma página ou documento, tenta alterar suas instruções e pode ser repassado ao agente seguinte como se fosse um resultado legítimo.

### Controles

- **📸 Sugestão de Prints:** (1) Tela do n8n com o painel de ferramentas do AI Agent aberto, a seção "Human review" visível e o canal de aprovação selecionado. (2) Janela de chat do n8n exibindo um pedido de aprovação com o nome da ferramenta, os parâmetros e os botões "Approve" e "Deny".

O princípio do menor privilégio recomenda conceder a cada agente apenas as ferramentas indispensáveis. No Claude Code, cada subagente pode ter uma lista de ferramentas permitidas e outra de ferramentas negadas; um revisor, por exemplo, pode receber apenas ferramentas de leitura. Convém registrar que, nas equipes de agentes do Claude Code, os colegas começam no mesmo modo de permissão do líder, inclusive em modos que dispensam aprovação; por isso, o modo do líder deve ser escolhido com cautela.

A aprovação humana, no n8n, é configurada por ferramenta e funciona como bloqueio real: a ação não é executada sem a aprovação de uma pessoa, diferentemente de uma instrução no texto do prompt, que o modelo pode desconsiderar. Recomenda-se aplicá-la a ações irreversíveis, como apagar dados, enviar comunicação externa ou realizar compras, e a exigências de conformidade. Desde a versão 2.30, o n8n registra a identidade de quem aprovou e o horário.

Mensagens vindas de outro agente devem ser tratadas como entrada não confiável. O Claude Code marca essas mensagens como provenientes de outra sessão, e um agente não pode conceder permissão ou consentimento em nome do usuário.

### Dados pessoais

- **📸 Sugestão de Prints:** não se aplica.

Cada agente adicional é mais um ponto que lê dados pessoais. Recomenda-se minimizar o que é repassado entre agentes, utilizando identificadores no lugar do conteúdo, empregar dados fictícios ou anonimizados em testes e nunca inserir chaves de acesso em textos de instrução. O envio de dados pessoais a provedores de modelos de linguagem exige verificação de base legal, contrato e transferência internacional, nos termos dos artigos 7º e 33 da Lei Geral de Proteção de Dados (LGPD), com a participação do encarregado de dados da organização.

### Observabilidade

- **📸 Sugestão de Prints:** (1) Tela do n8n na lista "Executions" com uma execução aberta e o nó AI Agent selecionado, exibindo os passos intermediários. (2) Tela do Claude Code com o resultado do comando /usage visível.

Observabilidade é a capacidade de saber o que cada agente fez, quanto consumiu e quanto demorou. No Claude Code, o comando /usage apresenta o consumo da sessão e sua atribuição a subagentes; o comando /tasks lista o que roda em segundo plano; cada subagente tem uma transcrição própria. No n8n, cada execução registra a entrada e a saída de cada nó, e a opção Return Intermediate Steps exibe os passos de um agente. O n8n recomenda acompanhar o consumo por execução, por agente e por chamada de ferramenta, registrar as decisões de roteamento com a entrada que as motivou e versionar prompts, modelos e ferramentas, pois sem versionamento não é possível saber qual mudança causou um problema.

### Avaliação

- **📸 Sugestão de Prints:** não se aplica; recomenda-se tabela-modelo com as colunas "Caso / Resultado esperado / Resultado obtido / Acertou?".

Avaliar é executar casos de teste com resultado esperado e medir. A Anthropic recomenda começar com uma amostra pequena, de cerca de 20 casos, e utilizar um modelo de linguagem como juiz, que atribui nota segundo uma rubrica (por exemplo: precisão factual, precisão de citação, completude e eficiência), sem dispensar testes humanos. A avaliação deve ocorrer por etapa, testando cada especialista isoladamente, e de ponta a ponta. Após qualquer mudança de prompt ou de modelo, repete-se o mesmo conjunto de casos, o que se denomina teste de regressão. Por fim, a equipe deve ser comparada com um agente único executando os mesmos casos: só essa comparação demonstra que a divisão compensou.

### Verificação Formativa

- **📸 Sugestão de Prints:** não se aplica.

Tempo estimado: 4 min.

Enunciado: em uma equipe de três agentes, qual medida impede de fato que uma resposta seja enviada a um cliente sem conferência?

- a) Escrever no prompt do agente: "nunca envie sem conferir".
- b) Configurar aprovação humana na ferramenta de envio. **(correta)**
- c) Usar um modelo de linguagem mais recente.
- d) Aumentar o limite de iterações.

Feedback de acerto: correto. A aprovação humana configurada na ferramenta bloqueia a execução; a instrução em texto pode ser desconsiderada pelo modelo.
Feedback de erro: instruções em prompt, modelos mais recentes e limites de iteração não impedem a execução da ação. Apenas o bloqueio na ferramenta garante a conferência.

### Aplicação Conceitual

- **📸 Sugestão de Prints:** não se aplica.

Cenário: um orquestrador recebe mensagens de clientes, chama um especialista financeiro, que consulta faturas, e um especialista de pedidos, que consulta entregas; o orquestrador então responde ao cliente.

Pergunta: qual conjunto de controles é o mais adequado?

- a) Todos os agentes com todas as ferramentas, para evitar falhas por falta de acesso.
- b) Cada especialista apenas com a ferramenta de consulta da própria área; aprovação humana na ferramenta de resposta ao cliente; registro da decisão de roteamento; acompanhamento do acerto de rota e do consumo por execução, comparados a um agente único. **(correta)**
- c) Aprovação humana em todas as consultas, inclusive as de leitura.
- d) Nenhum controle até que surja o primeiro erro.

Feedback de acerto: correto. Menor privilégio por especialista, bloqueio na ação externa e métricas comparáveis cobrem segurança, controle e avaliação.
Feedback de erro: acesso amplo contraria o menor privilégio; aprovação em todas as leituras torna o fluxo inviável sem ganho de segurança; esperar o erro transfere o risco ao cliente.

---

# Módulo 5 — Síntese e Aplicação Integrada

> Pré-requisito: os Módulos 1 a 4; o foco é a integração de decisão, desenho e supervisão.

## Descrição

- **Objetivos da Aula:** integrar, em um único cenário, as decisões de dividir ou não, escolher o padrão, desenhar os papéis, posicionar a aprovação humana e definir a avaliação.
- **Habilidades Esperadas:** ao concluir, o participante justifica sozinho uma arquitetura completa de agentes perante a alternativa de um agente único, percorrendo as dez etapas do ciclo.

## Conteúdo

### O ciclo completo

- **📸 Sugestão de Prints:** não se aplica; recomenda-se diagrama circular com as dez etapas numeradas.

O percurso do curso pode ser resumido em um ciclo de dez etapas: objetivo; decomposição; papéis; contratos de entrada e saída; permissões e limites; critério de parada; execução e acompanhamento; avaliação por etapa e de ponta a ponta; comparação com agente único; registro e ajuste.

As três primeiras etapas respondem à pergunta "dividir ou não dividir" e definem quem faz o quê. As três seguintes transformam cada papel em especificação verificável. As quatro últimas garantem que a execução seja observada, medida e comparada, de modo que a decisão inicial possa ser confirmada ou revista.

O fio condutor permanece: começar com um agente e dividir apenas quando a divisão puder ser medida e justificada. Uma equipe que não supera o agente único nos mesmos casos de teste deve ser simplificada.

### Atividade Integradora

- **📸 Sugestão de Prints:** não se aplica.

Tempo estimado: 8 min de análise e 4 min de feedback.

Cenário: uma loja virtual recebe cerca de 300 mensagens por dia sobre cobrança, pedidos e entregas, e conta. As categorias são conhecidas e estáveis. As respostas são enviadas por e-mail ao cliente. A direção pede automação com IA.

Decisão 1 — Dividir ou não? Alternativas: a) agente único com as três áreas; b) roteamento para especialistas **(correta)**; c) enxame.
Feedback: as categorias são distintas e as respostas de cada área são verificáveis; a divisão é candidata, desde que comparada a um agente único (opção a, que serve de linha de base).

Decisão 2 — Qual mecanismo de roteamento? Alternativas: a) regra fixa (Switch) pela categoria, quando ela puder ser identificada **(correta)**; b) agente orquestrador sempre; c) escolha aleatória.
Feedback: com categorias conhecidas e estáveis, o roteamento determinístico é mais barato e previsível; o orquestrador por agente fica reservado aos casos ambíguos.

Decisão 3 — Quais papéis? Alternativas: a) três especialistas, cada um com missão, contrato de saída (categoria, resposta, precisa de humano) e critério de parada **(correta)**; b) um especialista por cliente; c) dez especialistas, um por assunto possível.
Feedback: três papéis sem sobreposição cobrem as categorias; mais papéis multiplicam custo e falhas de coordenação.

Decisão 4 — Onde inserir aprovação humana? Alternativas: a) em todas as consultas; b) na ferramenta que envia o e-mail ao cliente **(correta)**; c) em nenhum ponto.
Feedback: o envio externo é a ação irreversível do fluxo; consultas de leitura não exigem bloqueio.

Decisão 5 — Como avaliar? Alternativas: a) impressão geral da equipe de atendimento; b) cerca de 20 mensagens com categoria e resposta de referência, medindo acerto de rota e qualidade da resposta, por especialista e de ponta a ponta, comparadas a um agente único **(correta)**; c) apenas o tempo de resposta.
Feedback: somente casos com resultado esperado e linha de base permitem afirmar que a divisão compensou.

---

# Encerramento

O curso apresentou os fundamentos para decidir quando dividir o trabalho entre agentes, desenhar equipes com papéis e contratos explícitos e supervisioná-las com segurança, aprovação humana, observabilidade e avaliação. Recomenda-se aplicar regularmente as cinco perguntas de decisão e o cartão de papel a tarefas reais, antes de construir qualquer equipe.

Como aprofundamento, recomenda-se a trilha Multiagentes — Hands-on, na qual as equipes são construídas no Claude Code e no n8n e comparadas com agentes únicos, e, em seguida, o curso Segurança em MCP.

> **Síntese:** comece com um agente; divida apenas quando a divisão puder ser medida e justificada.

---

# Glossário

| Termo | Definição |
|---|---|
| Agente | Programa que recebe um objetivo, decide passos e usa ferramentas em ciclo até concluir |
| Sistema multiagente | Vários agentes com papéis distintos, coordenados para um objetivo comum |
| Orquestrador | Agente que divide o trabalho, distribui e junta os resultados; também líder ou supervisor |
| Trabalhador ou especialista | Agente que executa uma parte delimitada |
| Subagente | Agente chamado por outro, com contexto próprio, que devolve um resumo |
| Colega de equipe | No Claude Code, sessão independente que conversa com as demais e com o líder |
| Handoff | Transferência do controle da conversa a um especialista |
| Token | Unidade de texto lida e escrita pelo modelo; base do custo |
| Janela de contexto | Tudo o que o modelo considera em uma chamada |
| Contrato de entrada e saída | Acordo explícito do que um agente recebe e devolve |
| Critério de parada | Condição que encerra o trabalho de um agente |
| Menor privilégio | Conceder a cada agente apenas as ferramentas necessárias |
| Aprovação humana | Pausa para uma pessoa aprovar ou negar uma ação |
| Injeção de instruções | Texto malicioso que tenta alterar as instruções de um agente |
| Observabilidade | Capacidade de ver o que cada agente fez, quanto custou e quanto demorou |
| Teste de regressão | Repetição do mesmo conjunto de casos após uma mudança |

---

# Destino dos achados da auditoria

| Achado (02-analise-essentials) | Destino nesta versão |
|---|---|
| Sete padrões em um parágrafo | Quadro de oito padrões no Módulo 1 |
| Handoff × agente como ferramenta | Subseção própria no Módulo 1, com nota sobre ausência de handoff nativo |
| Termos sem definição | Token e janela de contexto no Módulo 1; JSON no Módulo 3; Glossário |
| Números sem contexto | Módulo 2, com autor, tarefa, comparação e custo; tabela de evidências |
| Contraponto Cognition | Módulo 2, "Quando vários agentes atrapalham" |
| Checklist apresentado como norma | Rotulado como heurística do curso (Módulo 2) |
| Recursos das ferramentas não diferenciados | Quadro "Recursos de cada ferramenta" (Módulo 3) |
| Decomposição, cartão e contrato só citados | Exemplos completos no Módulo 3 |
| Estado, memória, artefatos e loops | Subseções do Módulo 3 |
| Segurança e LGPD rasas | Módulo 4 dividido em riscos, controles e dados pessoais |
| Observabilidade e avaliação genéricas | Subseções próprias no Módulo 4 |
| Verificações fracas e aplicações sem gabarito | Todas reescritas com quatro alternativas e feedbacks |
| Módulo 5 raso | Três parágrafos e atividade integradora com cinco decisões |
| Instabilidade não sinalizada | Nota de atualização no cabeçalho e coluna "Situação" no Módulo 3 |
| Coloquialismos | Substituídos ("excede a janela de contexto", "superfície de ataque") |
| Ausência de Módulo 0 | Decisão declarada na Estrutura do Curso |
