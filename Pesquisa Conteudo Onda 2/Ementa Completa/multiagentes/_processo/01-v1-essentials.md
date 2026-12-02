# Plano de Aula — Multiagentes: coordenação de múltiplos agentes de IA (Essentials)

## Identificação

| Campo | Definição |
|---|---|
| Curso | Multiagentes — Essentials |
| Natureza | Curto, introdutório, conceitual e autoinstrucional |
| Carga horária | 100 a 130 minutos |
| Público-alvo | Usuários avançados de IA, analistas, automadores e profissionais de tecnologia, inclusive quem não programa |
| Pré-requisitos | Agentes de IA — Essentials; noções de MCP e de workflows são desejáveis |
| Recursos necessários | Acesso ao curso; nenhuma conta ou instalação |

### Objetivo Geral

O curso tem por finalidade capacitar o participante a compreender quando e como dividir um trabalho entre vários agentes de IA, reconhecendo os padrões de coordenação, os custos e os riscos envolvidos. Ao final, espera-se que o participante seja capaz de esboçar, em nível conceitual, uma equipe de agentes com papéis, contratos de entrada e saída, critérios de parada e pontos de supervisão humana, justificando a escolha em relação a um agente único.

### Competências a Desenvolver

Concluído o curso, o participante deverá demonstrar capacidade de:

1. Diferenciar agente único com ferramentas, subagentes, supervisor/trabalhador, roteador, pipeline, debate e enxame.
2. Decidir, com base em critérios e evidências, se uma tarefa justifica um sistema multiagente.
3. Especificar papéis, contratos de entrada e saída e critérios de parada para cada agente.
4. Identificar riscos, pontos de aprovação humana e formas de observar e avaliar a execução.

### Estrutura e Sequência dos Módulos

Os módulos são cumulativos: o primeiro estabelece o vocabulário e os padrões; o segundo ensina a decidir se a divisão compensa; o terceiro trata do desenho da equipe; o quarto, da supervisão; o quinto integra as decisões em um cenário.

| Módulo | Título | Referência (material-fonte) | Tempo |
|---|---|---|---|
| 1 | Do agente único à equipe de agentes | Seções 1, 4, 5.5 e 14 (F1, F5) | 27 min |
| 2 | Dividir ou não dividir: evidências e custos | Seções 0, 7.1, 9 e 10.3 | 27 min |
| 3 | Desenhar a equipe | Seções 3, 5, 7.2 e 14 (F6) | 33 min |
| 4 | Supervisionar a equipe | Seções 7.4, 8 e 9.4 | 27 min |
| 5 | Síntese e Aplicação Integrada | Todo o material | 12 min |

---

# Módulo 1 — Do agente único à equipe de agentes

> Ponto de partida: retoma o conceito de agente e introduz a coordenação entre vários agentes.

### Objetivos de Aprendizagem

Ao final deste módulo, o participante deverá ser capaz de:

- Definir sistema multiagente e distingui-lo de agente único com ferramentas.
- Reconhecer os papéis de orquestrador e de trabalhador.
- Diferenciar pipeline, paralelização, supervisor/trabalhador, roteador, debate, handoff e enxame.

### Texto Descritivo

Um agente de IA é um programa que recebe um objetivo, decide os passos e utiliza ferramentas em ciclo até concluir a tarefa. Um sistema multiagente reúne vários desses agentes, cada qual com instruções, ferramentas e limites próprios, coordenados para um objetivo comum. A coordenação pode ser exercida por um agente central, por um fluxo previamente definido ou por uma pessoa.

Cumpre distinguir workflows de agentes. Nos workflows, o modelo de linguagem e as ferramentas seguem caminhos definidos em código; nos agentes, o próprio modelo dirige o processo. A Anthropic recomenda buscar a solução mais simples possível e aumentar a complexidade apenas quando necessário.

Os padrões de coordenação mais recorrentes são: pipeline, em que a saída de uma etapa alimenta a seguinte; paralelização, em que partes independentes são executadas ao mesmo tempo; supervisor/trabalhador, em que um agente central divide, delega e sintetiza; roteador, que classifica a entrada e a encaminha ao especialista adequado; debate ou avaliador-otimizador, em que um agente produz e outro critica; handoff, em que o controle da conversa passa ao especialista; e enxame, em que agentes se coordenam entre pares sem chefe fixo.

Nas ferramentas-âncora, esses padrões assumem formas concretas. No Claude Code, subagentes executam tarefas delimitadas e devolvem um resumo à conversa principal. No n8n, um AI Agent raiz pode chamar outros agentes como ferramentas por meio do nó AI Agent Tool.

### Verificação Formativa

Tempo estimado: 4 min.

Qual padrão descreve um agente central que divide a tarefa em tempo de execução, delega partes e junta os resultados?

a) Pipeline. b) Supervisor/trabalhador. c) Enxame. d) Handoff.

Gabarito: b. Feedback: no supervisor/trabalhador as subtarefas não precisam ser conhecidas antecipadamente; no pipeline, as etapas são fixas.

### Aplicação Conceitual

Classificar quatro situações no padrão correspondente: triagem de mensagens por assunto (roteador); redação seguida de revisão até atingir critério (debate/avaliador); pesquisa de três fontes ao mesmo tempo (paralelização); extração, tradução e resumo em ordem fixa (pipeline).

---

# Módulo 2 — Dividir ou não dividir: evidências e custos

> Pré-requisito: o vocabulário do Módulo 1; o foco desloca-se da descrição para a decisão.

### Objetivos de Aprendizagem

Ao final deste módulo, o participante deverá ser capaz de:

- Identificar tarefas em que vários agentes tendem a ajudar.
- Identificar tarefas em que a divisão aumenta custo, latência e erro.
- Aplicar um checklist de decisão a um caso concreto.

### Texto Descritivo

Vários agentes ajudam quando o trabalho pode ser dividido em partes independentes. No sistema de pesquisa da Anthropic, um agente líder com subagentes paralelos superou um agente único em 90,2% na avaliação interna, mas consumiu cerca de 15 vezes mais tokens do que um chat.

Um estudo do Google Research com 180 configurações mostrou que a coordenação centralizada melhorou 80,9% uma tarefa financeira paralelizável, porém todas as variantes multiagente pioraram de 39% a 70% numa tarefa de planejamento sequencial. Agentes independentes, sem comunicação, amplificaram erros 17,2 vezes.

A taxonomia MAST identificou 14 modos de falha em três categorias: especificação, desalinhamento entre agentes e verificação ou término da tarefa. O n8n, por sua vez, afirma que sistemas multiagente podem consumir de 10 a 20 vezes os tokens de um agente único.

Recomenda-se, portanto, um checklist de cinco perguntas: as partes podem andar sem esperar umas pelas outras; cada parte tem entrada e saída verificáveis; o agente único está estourando contexto ou escolhendo mal entre ferramentas; o ganho compensa o custo; há como medir a melhoria. Com menos de três respostas afirmativas, convém permanecer com um agente.

### Verificação Formativa

Tempo estimado: 4 min.

Em qual situação a evidência desfavorece o uso de vários agentes? a) Pesquisa ampla em fontes independentes. b) Planejamento em etapas que dependem umas das outras. c) Revisão de um documento sob três lentes independentes.

Gabarito: b. Feedback: tarefas sequenciais pioraram de 39% a 70% no estudo do Google.

### Aplicação Conceitual

Aplicar o checklist ao objetivo "preparar um comparativo de três ferramentas de automação para a diretoria" e decidir entre agente único e equipe.

---

# Módulo 3 — Desenhar a equipe

> Pré-requisito: a decisão de dividir, tomada no Módulo 2; o foco passa à especificação de cada agente.

### Objetivos de Aprendizagem

Ao final deste módulo, o participante deverá ser capaz de:

- Redigir o cartão de papel de um agente.
- Definir um contrato de entrada e saída.
- Estabelecer critério de parada e limite de iterações.
- Relacionar esses elementos aos recursos do Claude Code e do n8n.

### Texto Descritivo

O desenho de uma equipe de agentes começa pela decomposição do objetivo em subtarefas, com a indicação de quais dependem de outras e quais podem ocorrer em paralelo. Cada subtarefa candidata a agente recebe um papel com missão, entradas, entregas, ferramentas permitidas, proibições, condição de conclusão e procedimento em caso de falha.

O contrato de entrada e saída é o acordo explícito do que cada agente recebe e devolve. Quando a saída é estruturada, por exemplo em JSON com campos definidos, o agente seguinte pode trabalhar sem interpretar texto livre. No n8n, essa exigência corresponde à opção Require Specific Output Format; no Claude Code, aos schemas dos workflows dinâmicos.

Subagentes e colegas de equipe não herdam o histórico da conversa principal; recebem apenas a mensagem de delegação e as próprias instruções. Por isso o contexto necessário precisa ser passado explicitamente.

O critério de parada encerra o trabalho: meta atingida, número máximo de iterações, tempo ou custo. No n8n, o parâmetro Max Iterations limita os ciclos; no Claude Code, o campo maxTurns.

### Verificação Formativa

Tempo estimado: 4 min.

Por que um subagente pode produzir resultado incoerente com decisões já tomadas na conversa principal? Gabarito: porque não herda o histórico; o contexto precisa constar da delegação.

### Aplicação Conceitual

Identificar, em um cartão de papel incompleto, o campo ausente que permitiria um ciclo infinito (PARA QUANDO).

---

# Módulo 4 — Supervisionar a equipe

> Pré-requisito: a equipe desenhada no Módulo 3; o foco passa ao controle durante e após a execução.

### Objetivos de Aprendizagem

Ao final deste módulo, o participante deverá ser capaz de:

- Reconhecer riscos específicos de sistemas multiagente.
- Indicar pontos de aprovação humana.
- Escolher sinais de observabilidade e formas de avaliação.

### Texto Descritivo

Mais agentes significam mais pontos de entrada. O OWASP Top 10 for Agentic Applications 2026 cataloga riscos como sequestro de objetivo, comunicação insegura entre agentes, falhas em cascata e agentes comprometidos. Um texto malicioso lido por um agente pode transformar-se em instrução para o seguinte.

O princípio do menor privilégio recomenda conceder a cada agente apenas as ferramentas necessárias. A revisão humana, no n8n, é um bloqueio real na ferramenta: a ação não ocorre sem aprovação.

A observabilidade consiste em saber o que cada agente fez, quanto custou e quanto demorou. A avaliação exige casos de teste com resultado esperado, métricas por etapa e ponta a ponta e comparação com um agente único.

### Verificação Formativa

Tempo estimado: 4 min.

Qual ação deve passar por aprovação humana? a) Ler um arquivo público. b) Enviar e-mail a um cliente. c) Resumir um texto. Gabarito: b.

### Aplicação Conceitual

Em um fluxo de atendimento com três especialistas, indicar onde inserir a aprovação humana e qual métrica acompanhar.

---

# Módulo 5 — Síntese e Aplicação Integrada

> Pré-requisito: os Módulos 1 a 4; o foco é a integração das decisões.

### Objetivos de Aprendizagem

Ao final deste módulo, o participante deverá ser capaz de:

- Integrar decisão, desenho e supervisão em um único caso.
- Justificar a arquitetura escolhida perante um agente único.

### Texto Descritivo

O ciclo completo de um sistema multiagente pode ser resumido em: objetivo, decomposição, papéis, contratos, permissões e limites, critério de parada, execução e acompanhamento, avaliação, comparação com agente único e registro de ajustes.

### Atividade Integradora

Cenário: uma central de atendimento recebe mensagens sobre cobrança, entregas e conta. Decidir (1) se divide o trabalho, (2) qual padrão de coordenação usa, (3) quais papéis cria, (4) onde insere aprovação humana e (5) como avalia o resultado. Gabarito: roteamento por especialidade, de preferência determinístico quando a categoria é previsível; três especialistas; aprovação antes de responder ao cliente; acerto de rota e qualidade da resposta comparados a um agente único.

---

# Encerramento

O curso apresentou os fundamentos para decidir, desenhar e supervisionar sistemas multiagente. Recomenda-se exercitar o checklist de decisão em tarefas do cotidiano antes de construir qualquer equipe.

Como aprofundamento, recomenda-se a trilha Multiagentes — Hands-on e, em seguida, o curso de Segurança em MCP.

> **Síntese:** comece com um agente; divida apenas quando a divisão puder ser medida e justificada.
