# Roteiro Articulate Rise 360 — Multiagentes: coordenação de múltiplos agentes de IA (Essentials)

## Análise essencial do material-fonte

- Tema: decidir quando dividir um trabalho entre vários agentes de IA, desenhar a equipe e supervisioná-la; Claude Code e n8n aparecem apenas como exemplos conceituais.
- Sequência aprovada: cinco lições cumulativas (vocabulário → decisão → desenho → supervisão → síntese), 132 minutos.
- Conceitos indispensáveis: oito padrões de coordenação; agente como ferramenta × handoff; evidências a favor e contra; cartão de papel; contrato; critério de parada; menor privilégio; aprovação humana; observabilidade; avaliação contra agente único.
- Avaliação: cada lição tem verificação formativa e aplicação conceitual dentro do Rise; nenhuma tarefa exige operar ferramenta.
- Lacunas: rótulos de interface e status de recursos experimentais podem mudar; ver Pendências de validação.

> A análise orienta a produção e não aparece ao participante.

## Identificação

- Nome do curso: Multiagentes — Essentials
- Quantidade de lições: 5
- Formato: autoinstrucional e assíncrono
- Público-alvo: usuários avançados de IA, analistas, automadores e profissionais de tecnologia, inclusive quem não programa
- Pré-requisitos: curso Agentes de IA — Essentials; noções de MCP e de workflows são desejáveis
- Tempo estimado: 132 minutos
- Recursos necessários: acesso ao curso; nenhuma conta ou instalação

## Objetivo geral

Ao final do curso, o participante deverá ser capaz de decidir, com base em critérios e evidências, se uma tarefa justifica vários agentes de IA e de esboçar uma equipe com papéis, contratos de entrada e saída, critérios de parada, aprovação humana e forma de avaliação, comparando-a com um agente único.

## Objetivos de aprendizagem

1. Diferenciar os padrões de coordenação entre agentes e o modelo de agente como ferramenta do handoff.
2. Avaliar, com base em evidências e em cinco perguntas, se a divisão de uma tarefa compensa o custo adicional.
3. Especificar o cartão de papel, o contrato de entrada e saída e o critério de parada de um agente.
4. Identificar riscos, controles, pontos de aprovação humana e métricas de avaliação de uma equipe de agentes.
5. Justificar uma arquitetura completa perante a alternativa de um agente único.

---

# Módulo 1 - Do agente único à equipe de agentes

## Ficha de produção da lição

- Objetivo da lição: diferenciar sistema multiagente de agente único e classificar situações nos padrões de coordenação.

| Etapa | Conteúdo | Bloco Rise 360 |
|---|---|---|
| Abertura | Título e subtítulo | Cover |
| Diagnóstico | Pré-requisito sobre agente | Knowledge Check - Multiple Choice |
| Objetivos | Três objetivos | List |
| Conceitos | Definição, coordenação, workflow × agente | Text |
| Conceitos | Token e janela de contexto | Text |
| Aprofundamento | Oito padrões | Tabs |
| Comparação | Agente como ferramenta × handoff | Text |
| Exemplo | Ferramentas-âncora | Text |
| Ideia-chave | Princípio do curso | Statement |
| Verificação | Agente como ferramenta | Knowledge Check - Multiple Choice |
| Aplicação | Classificar seis situações | Sorting Activity |

A ficha orienta a produção e não deve aparecer no curso publicado.

> » IA: ▼▼▼ INÍCIO DA LIÇÃO - "Módulo 1 - Do agente único à equipe de agentes" - todo o conteúdo até o marcador de fim corresponde a UMA única lição no Rise 360; não dividir, duplicar, fundir ou criar sublições. Não publicar este marcador. ▼▼▼

> » IA: BLOCO RISE 360 - COVER. Abertura da lição com fundo sólido escuro e texto claro; não usar imagem. Não publicar esta linha.

BLOCO RISE 360
COVER

- Título visível: Do agente único à equipe de agentes
- Configuração: fundo sólido azul-escuro; título e subtítulo em branco; sem imagem; botão "Iniciar".
- Conteúdo visível: Subtítulo: O que é um sistema multiagente e quais são os padrões de coordenação.

> » IA: BLOCO RISE 360 - KNOWLEDGE CHECK - MULTIPLE CHOICE. Verificação diagnóstica formativa, sem nota; preservar alternativas verbatim. Não publicar esta linha.

BLOCO RISE 360
KNOWLEDGE CHECK - MULTIPLE CHOICE

- Título visível: Verificação inicial
- Configuração: uma resposta correta; feedback distinto para acerto e erro; nova tentativa habilitada; não pontua.
- Conteúdo visível: O que caracteriza um agente de IA, em comparação com um assistente que apenas responde a perguntas?
  - a) Utiliza um modelo de linguagem maior.
  - b) Recebe um objetivo, decide os passos e usa ferramentas em ciclo até concluir, conferindo o resultado de cada ação.
  - c) Executa sempre a mesma sequência de passos, definida previamente em código.
  - d) Responde em vários idiomas e mantém memória da conversa.
- Gabarito e feedback: correta: b. Acerto: "Correto. O ciclo de decisão e uso de ferramentas define o agente; um sistema multiagente reúne vários desses ciclos." Erro: "O tamanho do modelo e a memória não definem um agente, e uma sequência fixa caracteriza um workflow. Recomenda-se revisar o curso Agentes de IA — Essentials antes de prosseguir."

> » IA: BLOCO RISE 360 - LIST. Lista numerada com os objetivos; preservar verbatim. Não publicar esta linha.

BLOCO RISE 360
LIST

- Título visível: Objetivos desta lição
- Configuração: lista numerada.
- Conteúdo visível:
  1. Definir sistema multiagente e distingui-lo de agente único com ferramentas.
  2. Diferenciar os oito padrões de coordenação mais recorrentes.
  3. Distinguir agente como ferramenta de handoff.

> » IA: BLOCO RISE 360 - TEXT. Inserir verbatim, dois parágrafos. Não publicar esta linha.

BLOCO RISE 360
TEXT

- Título visível: O que é um sistema multiagente
- Configuração: parágrafo com título.
- Conteúdo visível:

Um sistema multiagente reúne vários agentes de IA com funções distintas, cada um com instruções, ferramentas e limites próprios, coordenados para um objetivo comum. Em relação a um agente único, acrescentam-se três elementos: a comunicação entre os agentes, uma área de trabalho compartilhada e uma lógica de orquestração, que decide quem trabalha, em que ordem e quando o trabalho termina.

A coordenação pode ser exercida por um agente central, chamado orquestrador, líder ou supervisor; por um fluxo fixo, definido previamente; ou por uma pessoa. Os agentes que executam partes delimitadas são os trabalhadores ou especialistas. No workflow, os caminhos são definidos em código; no agente, o próprio modelo dirige o processo.

> » IA: BLOCO RISE 360 - TEXT. Inserir verbatim, dois parágrafos. Não publicar esta linha.

BLOCO RISE 360
TEXT

- Título visível: Dois termos que acompanham o curso
- Configuração: parágrafo com título.
- Conteúdo visível:

O token é a unidade de texto que o modelo de linguagem lê e escreve, aproximadamente um fragmento de palavra. É a base de cálculo do custo: mais agentes e mais chamadas significam mais tokens.

A janela de contexto é tudo o que o modelo considera em uma chamada. Cada agente possui a sua. Isso permite dividir um volume de informação que não caberia em um único agente, mas também impede que um agente conheça o que outro leu.

> » IA: BLOCO RISE 360 - TABS. Uma aba por padrão, na ordem abaixo; preservar nomes e textos verbatim. Não publicar esta linha.

BLOCO RISE 360
TABS

- Título visível: Os padrões de coordenação
- Configuração: oito abas horizontais; texto integral em cada aba.
- Conteúdo visível:
  - Aba "Agente único": Um só agente escolhe entre várias ferramentas. É a primeira opção a tentar. Exemplo: assistente que consulta uma planilha e uma agenda.
  - Aba "Pipeline": Etapas em ordem fixa; a saída de uma é a entrada da seguinte. Serve quando a sequência é conhecida e estável. Exemplo: extrair, traduzir e resumir um documento.
  - Aba "Paralelização": Partes independentes executadas ao mesmo tempo. Serve quando as partes não dependem umas das outras. Exemplo: pesquisar três fontes simultaneamente.
  - Aba "Supervisor": Um agente central divide a tarefa durante a execução, delega e sintetiza. Serve quando as subtarefas não podem ser previstas. Exemplo: pesquisa ampla cujos subtópicos surgem no caminho.
  - Aba "Roteador": Classifica a entrada e a envia ao especialista adequado, por regra fixa ou por modelo de linguagem. Serve para categorias distintas de demanda. Exemplo: triagem de mensagens por assunto.
  - Aba "Avaliador": Um agente produz e outro critica até atingir o critério. Serve quando há critério de qualidade claro. Exemplo: redação revisada até cumprir uma rubrica.
  - Aba "Enxame": Agentes coordenam-se entre pares, sem chefe fixo. Serve para exploração aberta e raramente é recomendado a iniciantes. Exemplo: agentes que trocam hipóteses diretamente.
  - Aba "Escalonamento humano": O fluxo pausa para uma pessoa aprovar ou negar uma ação. Serve para ações irreversíveis ou de alto impacto. Exemplo: aprovação antes de responder a um cliente.

> » IA: BLOCO RISE 360 - TEXT. Inserir verbatim, dois parágrafos. Não publicar esta linha.

BLOCO RISE 360
TEXT

- Título visível: Agente como ferramenta e handoff
- Configuração: parágrafo com título.
- Conteúdo visível:

No agente como ferramenta, o agente principal chama o especialista, recebe a resposta e continua responsável pela conversa. No handoff, ou passagem de bastão, o controle da conversa é transferido ao especialista, que passa a responder diretamente ao usuário.

Em novembro de 2026, nem o Claude Code nem o n8n oferecem handoff nativo de conversa; ambos trabalham com o modelo de agente como ferramenta. O handoff existe em bibliotecas de programação, como o OpenAI Agents SDK, citado apenas como referência conceitual.

> » IA: BLOCO RISE 360 - TEXT. Inserir verbatim, um parágrafo. Não publicar esta linha.

BLOCO RISE 360
TEXT

- Título visível: Como as ferramentas-âncora aplicam os padrões
- Configuração: parágrafo com título.
- Conteúdo visível:

No Claude Code, assistente de programação da Anthropic, o recurso estável é o subagente: um agente chamado pela conversa principal, que trabalha em janela de contexto própria e devolve apenas um resumo. No n8n, plataforma visual de automação, o padrão principal é o nó AI Agent Tool, pelo qual um AI Agent raiz chama outros agentes como se fossem ferramentas.

> » IA: BLOCO RISE 360 - STATEMENT. Uma frase; não acrescentar texto. Não publicar esta linha.

BLOCO RISE 360
STATEMENT

- Título visível: sem título
- Configuração: estilo de destaque centralizado.
- Conteúdo visível: Comece com um agente; divida apenas quando a divisão puder ser medida.

> » IA: BLOCO RISE 360 - KNOWLEDGE CHECK - MULTIPLE CHOICE. Verificação formativa; preservar verbatim. Não publicar esta linha.

BLOCO RISE 360
KNOWLEDGE CHECK - MULTIPLE CHOICE

- Título visível: Verificação formativa
- Configuração: uma resposta correta; feedback para acerto e erro; nova tentativa habilitada.
- Conteúdo visível: Em uma central de atendimento, um agente recebe a mensagem, chama um especialista em cobrança como ferramenta, recebe a resposta e a apresenta ao cliente. Qual descrição é a correta?
  - a) Trata-se de handoff, pois o especialista em cobrança produziu a resposta.
  - b) Trata-se de agente como ferramenta, pois o agente principal permanece responsável pela conversa.
  - c) Trata-se de enxame, pois dois agentes participaram.
  - d) Trata-se de pipeline, pois houve duas etapas.
- Gabarito e feedback: correta: b. Acerto: "Correto. O especialista produziu conteúdo, mas não assumiu a conversa; é o modelo usado pelo Claude Code e pelo n8n." Erro: "No handoff o especialista falaria diretamente com o cliente; no enxame não há agente principal; no pipeline as etapas seriam fixas, sem decisão de chamar o especialista."

> » IA: BLOCO RISE 360 - SORTING ACTIVITY. Aplicação conceitual; preservar categorias e itens verbatim. Não publicar esta linha.

BLOCO RISE 360
SORTING ACTIVITY

- Título visível: Aplicação conceitual: qual é o padrão?
- Configuração: seis categorias; seis itens; nova tentativa habilitada; feedback ao final.
- Conteúdo visível: Instrução: associe cada situação ao padrão de coordenação mais adequado.
  - Categoria "Roteador": "Mensagens de clientes chegam sobre cobrança, entrega ou conta e cada uma deve ir a quem entende do assunto."
  - Categoria "Avaliador": "Um texto é redigido e revisado repetidamente até cumprir uma lista de critérios."
  - Categoria "Paralelização": "Três relatórios públicos independentes precisam ser resumidos para o mesmo prazo."
  - Categoria "Pipeline": "Um documento é extraído, traduzido e resumido sempre nessa ordem."
  - Categoria "Supervisor": "Uma pesquisa ampla cujos subtópicos só se conhecem durante o trabalho."
  - Categoria "Agente único": "Um assistente consulta a agenda e uma planilha para marcar uma reunião."
- Gabarito e feedback: classificação correta conforme as categorias acima. Feedback final: "O critério é a relação entre as partes: ordem fixa indica pipeline; partes independentes, paralelização; partes desconhecidas no início, supervisor; categorias distintas, roteador; ciclo de crítica, avaliador. Quando uma sequência com poucas ferramentas resolve, a divisão é dispensável."

> » IA: ▲▲▲ FIM DA LIÇÃO - "Módulo 1 - Do agente único à equipe de agentes" - encerrar esta lição aqui. Não publicar este marcador. ▲▲▲

---

# Módulo 2 - Dividir ou não dividir: evidências, custos e falhas

## Ficha de produção da lição

- Objetivo da lição: decidir, com base em evidências e em cinco perguntas, se uma tarefa justifica vários agentes.

| Etapa | Conteúdo | Bloco Rise 360 |
|---|---|---|
| Abertura | Título e subtítulo | Cover |
| Objetivos | Três objetivos | List |
| Conceitos | Quando vários agentes ajudam | Text |
| Aprofundamento | Quando atrapalham; caso Cognition | Text |
| Aprofundamento | Três categorias de falha | Accordion |
| Exemplo | Tabela de evidências | Accordion |
| Síntese | Custo e cinco perguntas | Text + List |
| Ideia-chave | Regra de decisão | Statement |
| Verificação | Tarefa sequencial | Knowledge Check - Multiple Choice |
| Aplicação | Comparativo para a diretoria | Knowledge Check - Multiple Choice |

A ficha orienta a produção e não deve aparecer no curso publicado.

> » IA: ▼▼▼ INÍCIO DA LIÇÃO - "Módulo 2 - Dividir ou não dividir: evidências, custos e falhas" - todo o conteúdo até o marcador de fim corresponde a UMA única lição no Rise 360; não dividir, duplicar, fundir ou criar sublições. Não publicar este marcador. ▼▼▼

> » IA: BLOCO RISE 360 - COVER. Fundo sólido, sem imagem. Não publicar esta linha.

BLOCO RISE 360
COVER

- Título visível: Dividir ou não dividir
- Configuração: fundo sólido azul-escuro; texto branco; sem imagem; botão "Iniciar".
- Conteúdo visível: Subtítulo: Evidências, custos e modos de falha dos sistemas multiagente.

> » IA: BLOCO RISE 360 - LIST. Lista numerada; preservar verbatim. Não publicar esta linha.

BLOCO RISE 360
LIST

- Título visível: Objetivos desta lição
- Configuração: lista numerada.
- Conteúdo visível:
  1. Identificar tarefas em que vários agentes tendem a ajudar.
  2. Identificar tarefas em que a divisão aumenta custo e erro.
  3. Aplicar cinco perguntas de decisão a um caso concreto.

> » IA: BLOCO RISE 360 - TEXT. Inserir verbatim, dois parágrafos. Não publicar esta linha.

BLOCO RISE 360
TEXT

- Título visível: Quando vários agentes ajudam
- Configuração: parágrafo com título.
- Conteúdo visível:

Vários agentes tendem a ajudar quando o trabalho se divide em partes independentes e amplas, que somadas excederiam a janela de contexto de um único agente. O caso mais documentado é o sistema de pesquisa da Anthropic, em produção: um agente líder planeja e cria subagentes que pesquisam em paralelo.

Na avaliação interna publicada em junho de 2025, o líder Claude Opus 4 com subagentes Claude Sonnet 4 superou em 90,2% um agente único Claude Opus 4, com até 90% menos tempo em consultas complexas. O custo foi de cerca de 15 vezes os tokens de uma conversa comum; um agente isolado consome cerca de 4 vezes.

> » IA: BLOCO RISE 360 - TEXT. Inserir verbatim, dois parágrafos. Não publicar esta linha.

BLOCO RISE 360
TEXT

- Título visível: Quando vários agentes atrapalham
- Configuração: parágrafo com título.
- Conteúdo visível:

Um estudo controlado do Google Research comparou 180 configurações de agentes. A coordenação central melhorou em 80,9% uma tarefa financeira paralelizável, mas todas as variantes multiagente pioraram de 39% a 70% em planejamento sequencial. Agentes sem comunicação amplificaram erros 17,2 vezes; com coordenador central, 4,4 vezes.

A empresa Cognition relatou que, ao dividir a construção de um jogo simples entre dois subagentes, um produziu o cenário em um estilo visual e o outro, um personagem incompatível. Cada um tomou decisões implícitas que o outro desconhecia. Partes que dependem dessas decisões não devem ser separadas.

> » IA: BLOCO RISE 360 - ACCORDION. Três itens; preservar verbatim. Não publicar esta linha.

BLOCO RISE 360
ACCORDION

- Título visível: Por que sistemas multiagente falham (taxonomia MAST, NeurIPS 2025)
- Configuração: três itens recolhidos; texto introdutório acima dos itens.
- Conteúdo visível: Texto introdutório: "A taxonomia MAST organiza 14 modos de falha, observados em mais de 1.600 execuções, em três categorias. Os autores registram que, em testes populares, o ganho sobre agentes únicos costuma ser mínimo."
  - Item "Especificação": Papéis e tarefas mal definidos. Exemplo: dois agentes recebem a mesma missão e duplicam o trabalho.
  - Item "Desalinhamento entre agentes": Informação retida, conversa que se desvia do objetivo ou agente que ignora o outro. Exemplo: o pesquisador não repassa a data da fonte ao verificador.
  - Item "Verificação e término": Encerrar cedo demais, não verificar o resultado ou verificá-lo de forma incorreta. Exemplo: a equipe entrega a tabela sem conferir nenhum número.

> » IA: BLOCO RISE 360 - ACCORDION. Exemplo aplicado com seis evidências; preservar verbatim. Não publicar esta linha.

BLOCO RISE 360
ACCORDION

- Título visível: Exemplo aplicado: o que cada evidência ensina
- Configuração: seis itens recolhidos; o essencial já foi apresentado nos textos anteriores.
- Conteúdo visível:
  - Item "Anthropic Research": +90,2% em pesquisa ampla, com cerca de 15 vezes os tokens. Ensina: paralelizar compensa em pesquisa ampla, a custo alto.
  - Item "Google — tarefa financeira": +80,9% com coordenação central. Ensina: tarefas paralelizáveis ganham com um coordenador.
  - Item "Google — planejamento": −39% a −70% em todas as variantes. Ensina: tarefas sequenciais pioram ao serem divididas.
  - Item "Google — propagação de erros": 17,2 vezes sem coordenação; 4,4 vezes com coordenação. Ensina: a coordenação central contém a propagação.
  - Item "Cognition — jogo simples": partes incompatíveis. Ensina: decisões implícitas não devem ser separadas.
  - Item "MAST": 14 modos de falha em 3 categorias. Ensina: especificar, alinhar e verificar são as defesas.

> » IA: BLOCO RISE 360 - TEXT. Inserir verbatim, dois parágrafos. Não publicar esta linha.

BLOCO RISE 360
TEXT

- Título visível: Custo e decisão
- Configuração: parágrafo com título.
- Conteúdo visível:

A documentação do n8n estima que sistemas multiagente consumam de 10 a 20 vezes os tokens de um agente único. Uma fórmula didática ajuda a raciocinar: custo aproximado = número de agentes × contexto por chamada × número de chamadas × preço do modelo. As reduções mais eficazes costumam ser menos agentes e modelos menores nos especialistas.

Este curso propõe, como heurística derivada das fontes, as cinco perguntas a seguir. Com menos de três respostas afirmativas, recomenda-se permanecer com um agente.

> » IA: BLOCO RISE 360 - LIST. Lista numerada; preservar verbatim. Não publicar esta linha.

BLOCO RISE 360
LIST

- Título visível: Cinco perguntas antes de dividir
- Configuração: lista numerada.
- Conteúdo visível:
  1. As partes podem avançar sem esperar umas pelas outras?
  2. Cada parte tem entrada e saída claras e verificáveis?
  3. O agente único excede a janela de contexto ou escolhe mal entre muitas ferramentas?
  4. O ganho esperado compensa um consumo de 4 a 15 vezes maior?
  5. Existe forma de medir se o resultado ficou melhor que o do agente único?

> » IA: BLOCO RISE 360 - STATEMENT. Uma frase. Não publicar esta linha.

BLOCO RISE 360
STATEMENT

- Título visível: sem título
- Configuração: estilo de destaque.
- Conteúdo visível: Partes independentes e verificáveis justificam a divisão; dependências em cadeia, não.

> » IA: BLOCO RISE 360 - KNOWLEDGE CHECK - MULTIPLE CHOICE. Verificação formativa; preservar verbatim. Não publicar esta linha.

BLOCO RISE 360
KNOWLEDGE CHECK - MULTIPLE CHOICE

- Título visível: Verificação formativa
- Configuração: uma resposta correta; feedback para acerto e erro; nova tentativa habilitada.
- Conteúdo visível: Uma equipe deseja dividir entre três agentes a elaboração de um cronograma de obra em que cada etapa depende do término da anterior. O que as evidências indicam?
  - a) A divisão deve melhorar o resultado, pois três agentes analisam mais informação.
  - b) A divisão tende a piorar o resultado, pois tarefas sequenciais perderam de 39% a 70% no estudo do Google.
  - c) A divisão é neutra; apenas o custo aumenta.
  - d) A divisão é indicada desde que cada agente use um modelo diferente.
- Gabarito e feedback: correta: b. Acerto: "Correto. Dependência em cadeia é o caso em que a divisão mais prejudica; um agente único ou um pipeline simples é preferível." Erro: "Mais informação não compensa dependências entre as partes. As evidências mostram perda de qualidade, não apenas de custo, e trocar o modelo não remove a dependência."

> » IA: BLOCO RISE 360 - KNOWLEDGE CHECK - MULTIPLE CHOICE. Aplicação conceitual por cenário; preservar verbatim. Não publicar esta linha.

BLOCO RISE 360
KNOWLEDGE CHECK - MULTIPLE CHOICE

- Título visível: Aplicação conceitual: o comparativo para a diretoria
- Configuração: uma resposta correta; feedback para acerto e erro; nova tentativa habilitada.
- Conteúdo visível: Solicita-se preparar um comparativo de preço, limites e recursos de três ferramentas de automação para a diretoria, com fonte e data de cada número. Aplicadas as cinco perguntas, qual decisão é mais bem justificada?
  - a) Agente único, porque toda pesquisa deve ser feita por um só agente.
  - b) Três pesquisadores em paralelo, um por ferramenta, e um verificador que confere cada número na fonte.
  - c) Enxame de cinco agentes, para que discutam livremente.
  - d) Pipeline de três etapas, uma por ferramenta, em ordem fixa.
- Gabarito e feedback: correta: b. Acerto: "Correto. Há ao menos quatro respostas afirmativas: partes independentes, saída verificável (número, fonte e data), volume que pode exceder um contexto e forma de medir. Na primeira execução, recomenda-se comparar com um agente único." Erro: "O agente único não está proibido, mas desconsidera a independência das partes; o enxame acrescenta custo sem coordenação; o pipeline impõe ordem onde não há dependência."

> » IA: ▲▲▲ FIM DA LIÇÃO - "Módulo 2 - Dividir ou não dividir: evidências, custos e falhas" - encerrar esta lição aqui. Não publicar este marcador. ▲▲▲

---

# Módulo 3 - Desenhar a equipe: papéis, contratos e critérios de parada

## Ficha de produção da lição

- Objetivo da lição: especificar papéis, contratos e critérios de parada e relacioná-los aos recursos do Claude Code e do n8n.

| Etapa | Conteúdo | Bloco Rise 360 |
|---|---|---|
| Abertura | Título e subtítulo | Cover |
| Objetivos | Quatro objetivos | List |
| Conceitos | Decomposição | Process |
| Aprofundamento | Cartão de papel | Text + List |
| Aprofundamento | Contrato de entrada e saída | Text + List |
| Aprofundamento | Contexto, estado, memória, artefatos | Text |
| Aprofundamento | Critério de parada | Text |
| Comparação | Recursos das ferramentas | Tabs |
| Exemplo | Equipe do comparativo | Text |
| Verificação | Contexto não herdado | Knowledge Check - Multiple Choice |
| Aplicação | Cartão incompleto | Knowledge Check - Multiple Choice |

A ficha orienta a produção e não deve aparecer no curso publicado.

> » IA: ▼▼▼ INÍCIO DA LIÇÃO - "Módulo 3 - Desenhar a equipe: papéis, contratos e critérios de parada" - todo o conteúdo até o marcador de fim corresponde a UMA única lição no Rise 360; não dividir, duplicar, fundir ou criar sublições. Não publicar este marcador. ▼▼▼

> » IA: BLOCO RISE 360 - COVER. Fundo sólido, sem imagem. Não publicar esta linha.

BLOCO RISE 360
COVER

- Título visível: Desenhar a equipe
- Configuração: fundo sólido azul-escuro; texto branco; sem imagem; botão "Iniciar".
- Conteúdo visível: Subtítulo: Papéis, contratos de entrada e saída e critérios de parada.

> » IA: BLOCO RISE 360 - LIST. Lista numerada; preservar verbatim. Não publicar esta linha.

BLOCO RISE 360
LIST

- Título visível: Objetivos desta lição
- Configuração: lista numerada.
- Conteúdo visível:
  1. Decompor um objetivo em subtarefas com dependências.
  2. Redigir o cartão de papel de um agente.
  3. Definir um contrato de entrada e saída e um critério de parada.
  4. Relacionar esses elementos aos recursos do Claude Code e do n8n.

> » IA: BLOCO RISE 360 - PROCESS. Ciclo conceitual de decomposição, sem prática de interface; preservar verbatim. Não publicar esta linha.

BLOCO RISE 360
PROCESS

- Título visível: Decompor o objetivo: o comparativo para a diretoria
- Configuração: quatro etapas; tela introdutória e tela final.
- Conteúdo visível:
  - Introdução: "A decomposição indica quais subtarefas dependem de outras e quais podem ocorrer em paralelo."
  - Etapa "Definir critérios": definir quais informações compõem o comparativo. Todas as demais subtarefas dependem desta.
  - Etapa "Pesquisar as ferramentas": pesquisar A, B e C. As três pesquisas são independentes entre si e podem ocorrer em paralelo.
  - Etapa "Verificar e consolidar": conferir cada número na fonte e montar a tabela final. Depende das três pesquisas.
  - Etapa "Evitar o erro frequente": separar partes que dependem umas das outras produz um pipeline disfarçado de paralelo.
  - Final: "Somente as três pesquisas são candidatas a execução paralela."

> » IA: BLOCO RISE 360 - TEXT. Inserir verbatim. Não publicar esta linha.

BLOCO RISE 360
TEXT

- Título visível: O cartão de papel
- Configuração: parágrafo com título.
- Conteúdo visível:

Cada subtarefa candidata a agente recebe um cartão de papel, modelo proposto por este curso a partir das boas práticas das fontes. Recomenda-se que nenhum papel se sobreponha a outro e que todo cartão contenha os campos PROIBIDO e PARA QUANDO, que previnem duplicidade e ciclos sem fim. O exemplo a seguir descreve o pesquisador da ferramenta A.

> » IA: BLOCO RISE 360 - LIST. Lista com marcadores; preservar rótulos em maiúsculas. Não publicar esta linha.

BLOCO RISE 360
LIST

- Título visível: Cartão de papel — Pesquisador da ferramenta A
- Configuração: lista com marcadores.
- Conteúdo visível:
  - PAPEL: pesquisador da ferramenta A.
  - MISSÃO: levantar preço mensal, limites e recursos da ferramenta A em fontes oficiais.
  - RECEBE: lista de critérios definida na primeira subtarefa.
  - ENTREGA: registro estruturado com os seis campos do contrato.
  - FERRAMENTAS PERMITIDAS: busca na web e leitura de páginas.
  - PROIBIDO: usar fontes não oficiais, estimar valores ausentes e editar arquivos.
  - PARA QUANDO: todos os critérios preenchidos com fonte oficial, ou no máximo cinco ciclos.
  - SE FALHAR: devolver o campo vazio com "não encontrado" e a fonte consultada.

> » IA: BLOCO RISE 360 - TEXT. Inserir verbatim. Não publicar esta linha.

BLOCO RISE 360
TEXT

- Título visível: O contrato de entrada e saída
- Configuração: parágrafo com título.
- Conteúdo visível:

O contrato é o acordo explícito do que cada agente recebe e devolve. Com saída em campos fixos, o agente seguinte trabalha sem interpretar texto livre. O formato mais usado é o JSON, uma forma padronizada de registrar pares "campo: valor" que programas e agentes leem sem ambiguidade. O teste do contrato: o verificador deve conseguir trabalhar apenas com esses campos.

> » IA: BLOCO RISE 360 - LIST. Lista com marcadores; preservar nomes dos campos sem acento, como estão. Não publicar esta linha.

BLOCO RISE 360
LIST

- Título visível: Os seis campos do contrato do pesquisador
- Configuração: lista com marcadores.
- Conteúdo visível:
  - ferramenta: nome da ferramenta pesquisada (exemplo: Ferramenta A).
  - preco_mensal: valor numérico encontrado (exemplo: 20).
  - moeda: moeda do valor (exemplo: USD).
  - fonte_url: endereço da página oficial de preços.
  - data_consulta: data no formato ano-mês-dia (exemplo: 2026-11-18).
  - confianca: alta, média ou baixa.

> » IA: BLOCO RISE 360 - TEXT. Inserir verbatim, dois parágrafos. Não publicar esta linha.

BLOCO RISE 360
TEXT

- Título visível: Contexto, estado, memória e artefatos
- Configuração: parágrafo com título.
- Conteúdo visível:

Subagentes e colegas de equipe não herdam o histórico da conversa principal: recebem a mensagem de delegação e as próprias instruções. Todo contexto necessário deve constar da delegação. O estado é o que já foi feito e decidido; a memória guarda informação entre turnos ou sessões.

Os artefatos são arquivos ou documentos produzidos e repassados, como relatórios e planilhas. Recomenda-se passar identificadores ou endereços dos artefatos, em vez do conteúdo completo, o que reduz custo e exposição de dados.

> » IA: BLOCO RISE 360 - TEXT. Inserir verbatim. Não publicar esta linha.

BLOCO RISE 360
TEXT

- Título visível: Critério de parada
- Configuração: parágrafo com título.
- Conteúdo visível:

O critério de parada encerra o trabalho: meta atingida, número máximo de iterações, tempo ou custo. Sem ele, um agente pode repetir ciclos indefinidamente. No n8n, o parâmetro Max Iterations limita os ciclos; no Claude Code, o campo maxTurns limita os turnos de um subagente. Em ciclos de autocorreção, recomenda-se teto de duas a três rodadas.

> » IA: BLOCO RISE 360 - TABS. Seis abas; preservar nomes de recursos em inglês, sem traduzir. Não publicar esta linha.

BLOCO RISE 360
TABS

- Título visível: Recursos de cada ferramenta
- Configuração: seis abas; texto integral em cada aba; texto introdutório acima: "Situação conforme documentação de 18/11/2026; recursos experimentais podem mudar."
- Conteúdo visível:
  - Aba "Subagente (Claude Code)": O Claude decide o próximo passo, turno a turno. Uso: tarefa focada em que só o resultado importa. Situação: estável.
  - Aba "Agent teams (Claude Code)": Líder e colegas coordenam-se por mensagens e lista de tarefas. Uso: trabalho que exige discussão entre agentes. Situação: experimental e desligado por padrão; consumo aproximado de sete vezes mais tokens quando os colegas planejam antes. Recomenda-se começar com três a cinco colegas.
  - Aba "Workflow dinâmico (Claude Code)": Um roteiro escrito em código decide os passos. Uso: dezenas de subagentes com plano previsível. Situação: disponível em planos pagos.
  - Aba "AI Agent Tool (n8n)": O AI Agent raiz decide, em tempo de execução, qual especialista chamar. Uso: delegação dinâmica. Situação: estável.
  - Aba "Sub-workflow (n8n)": A sequência definida no fluxo decide. Uso: etapas previsíveis, reutilizáveis e testáveis isoladamente. Situação: estável.
  - Aba "Switch e IF (n8n)": Uma regra fixa decide. Uso: categoria conhecida e portões de qualidade. Orientação do n8n: usar roteamento determinístico quando possível e roteamento por agente quando necessário.

> » IA: BLOCO RISE 360 - TEXT. Exemplo aplicado; inserir verbatim. Não publicar esta linha.

BLOCO RISE 360
TEXT

- Título visível: Exemplo resolvido: a equipe do comparativo
- Configuração: parágrafo com título.
- Conteúdo visível:

Um agente define os critérios. Três pesquisadores, um por ferramenta, trabalham em paralelo, cada um com o cartão de papel e o contrato de seis campos. Um verificador recebe os três registros, confere cada número na fonte e devolve a tabela final. O critério de parada geral é a tabela completa ou cinco ciclos por agente. Um agente único executa a mesma tarefa como linha de base.

> » IA: BLOCO RISE 360 - KNOWLEDGE CHECK - MULTIPLE CHOICE. Verificação formativa; preservar verbatim. Não publicar esta linha.

BLOCO RISE 360
KNOWLEDGE CHECK - MULTIPLE CHOICE

- Título visível: Verificação formativa
- Configuração: uma resposta correta; feedback para acerto e erro; nova tentativa habilitada.
- Conteúdo visível: Um subagente entregou um relatório que contradiz uma decisão tomada mais cedo na conversa principal. Qual é a causa mais provável?
  - a) O subagente usou um modelo de linguagem inferior.
  - b) O subagente não herda o histórico da conversa principal e a decisão não constava da delegação.
  - c) O limite de iterações foi atingido.
  - d) Houve falha de permissão.
- Gabarito e feedback: correta: b. Acerto: "Correto. O contexto de cada agente é próprio; decisões relevantes devem ser repetidas na mensagem de delegação." Erro: "Modelo e limite de iterações afetam qualidade e duração, mas não explicam a contradição; falha de permissão impediria a ação, sem alterar seu conteúdo."

> » IA: BLOCO RISE 360 - KNOWLEDGE CHECK - MULTIPLE CHOICE. Aplicação conceitual; preservar o cartão verbatim no enunciado. Não publicar esta linha.

BLOCO RISE 360
KNOWLEDGE CHECK - MULTIPLE CHOICE

- Título visível: Aplicação conceitual: o cartão incompleto
- Configuração: uma resposta correta; feedback para acerto e erro; nova tentativa habilitada.
- Conteúdo visível: Cartão apresentado — PAPEL: revisor de texto. MISSÃO: apontar problemas de clareza. RECEBE: rascunho em texto. ENTREGA: lista numerada de problemas. FERRAMENTAS PERMITIDAS: leitura de arquivos. PROIBIDO: editar arquivos. SE FALHAR: informar o trecho que não pôde ser analisado. Qual campo ausente permite que o revisor e o redator repitam ciclos indefinidamente?
  - a) MISSÃO.
  - b) ENTREGA.
  - c) PARA QUANDO.
  - d) FERRAMENTAS PERMITIDAS.
- Gabarito e feedback: correta: c. Acerto: "Correto. Sem critério de parada, o ciclo de revisão não termina; recomenda-se 'nenhum problema grave restante ou no máximo três rodadas'." Erro: "Os campos indicados estão presentes no cartão. O campo ausente é o que define quando o trabalho termina."

> » IA: ▲▲▲ FIM DA LIÇÃO - "Módulo 3 - Desenhar a equipe: papéis, contratos e critérios de parada" - encerrar esta lição aqui. Não publicar este marcador. ▲▲▲

---

# Módulo 4 - Supervisionar a equipe: segurança, aprovação humana, observabilidade e avaliação

## Ficha de produção da lição

- Objetivo da lição: indicar riscos, controles, pontos de aprovação humana e métricas de avaliação de uma equipe de agentes.

| Etapa | Conteúdo | Bloco Rise 360 |
|---|---|---|
| Abertura | Título e subtítulo | Cover |
| Objetivos | Três objetivos | List |
| Conceitos | Superfície de ataque e injeção | Text |
| Aprofundamento | Quatro riscos OWASP | Accordion |
| Aprofundamento | Controles | Text |
| Aprofundamento | Dados pessoais | Text |
| Aprofundamento | Observabilidade | Text |
| Aprofundamento | Avaliação | Process |
| Ideia-chave | Bloqueio na ferramenta | Statement |
| Verificação | Bloqueio real | Knowledge Check - Multiple Choice |
| Aplicação | Controles no atendimento | Knowledge Check - Multiple Choice |

A ficha orienta a produção e não deve aparecer no curso publicado.

> » IA: ▼▼▼ INÍCIO DA LIÇÃO - "Módulo 4 - Supervisionar a equipe: segurança, aprovação humana, observabilidade e avaliação" - todo o conteúdo até o marcador de fim corresponde a UMA única lição no Rise 360; não dividir, duplicar, fundir ou criar sublições. Não publicar este marcador. ▼▼▼

> » IA: BLOCO RISE 360 - COVER. Fundo sólido, sem imagem. Não publicar esta linha.

BLOCO RISE 360
COVER

- Título visível: Supervisionar a equipe
- Configuração: fundo sólido azul-escuro; texto branco; sem imagem; botão "Iniciar".
- Conteúdo visível: Subtítulo: Segurança, aprovação humana, observabilidade e avaliação.

> » IA: BLOCO RISE 360 - LIST. Lista numerada; preservar verbatim. Não publicar esta linha.

BLOCO RISE 360
LIST

- Título visível: Objetivos desta lição
- Configuração: lista numerada.
- Conteúdo visível:
  1. Reconhecer riscos específicos de sistemas multiagente.
  2. Indicar controles e pontos de aprovação humana.
  3. Escolher sinais de observabilidade e um roteiro de avaliação.

> » IA: BLOCO RISE 360 - TEXT. Inserir verbatim, dois parágrafos. Não publicar esta linha.

BLOCO RISE 360
TEXT

- Título visível: Mais agentes, mais pontos de entrada
- Configuração: parágrafo com título.
- Conteúdo visível:

Cada agente adicional lê conteúdo, dispõe de ferramentas e troca mensagens, o que amplia a superfície de ataque, isto é, o conjunto de pontos por onde um problema pode entrar.

O mecanismo mais comum é a injeção de instruções (prompt injection): um texto malicioso, lido por um agente em uma página ou documento, tenta alterar suas instruções e pode ser repassado ao agente seguinte como se fosse um resultado legítimo.

> » IA: BLOCO RISE 360 - ACCORDION. Quatro itens; preservar códigos ASI verbatim. Não publicar esta linha.

BLOCO RISE 360
ACCORDION

- Título visível: Quatro riscos centrais (OWASP Top 10 for Agentic Applications 2026)
- Configuração: quatro itens recolhidos; texto introdutório acima: "O OWASP, fundação dedicada à segurança de software, publicou em dezembro de 2025 um catálogo de dez riscos de aplicações com agentes. Quatro são centrais para equipes de agentes."
- Conteúdo visível:
  - Item "ASI01 — Sequestro de objetivo": conteúdo malicioso altera o objetivo do agente.
  - Item "ASI07 — Comunicação insegura entre agentes": mensagens sem autenticação permitem falsificação ou injeção.
  - Item "ASI08 — Falhas em cascata": o erro de um agente é tratado como fato pelos seguintes.
  - Item "ASI10 — Agentes comprometidos": agentes passam a agir fora do escopo definido.

> » IA: BLOCO RISE 360 - TEXT. Inserir verbatim, três parágrafos. Não publicar esta linha.

BLOCO RISE 360
TEXT

- Título visível: Controles
- Configuração: parágrafo com título.
- Conteúdo visível:

O princípio do menor privilégio concede a cada agente apenas as ferramentas indispensáveis. No Claude Code, cada subagente pode ter listas de ferramentas permitidas e negadas. Nas equipes de agentes do Claude Code, os colegas começam no modo de permissão do líder, inclusive em modos que dispensam aprovação; o modo do líder deve ser escolhido com cautela.

No n8n, a aprovação humana é configurada por ferramenta e funciona como bloqueio real: a ação não ocorre sem aprovação, diferentemente de uma instrução no prompt, que o modelo pode desconsiderar. Aplica-se a ações irreversíveis, como apagar dados, enviar comunicação externa ou comprar.

Mensagens vindas de outro agente devem ser tratadas como entrada não confiável. Um agente não pode conceder permissão ou consentimento em nome do usuário.

> » IA: BLOCO RISE 360 - TEXT. Inserir verbatim. Não publicar esta linha.

BLOCO RISE 360
TEXT

- Título visível: Dados pessoais
- Configuração: parágrafo com título.
- Conteúdo visível:

Cada agente adicional é mais um ponto que lê dados pessoais. Recomenda-se repassar identificadores no lugar do conteúdo, usar dados fictícios em testes e nunca inserir chaves de acesso em textos de instrução. O envio de dados pessoais a provedores de IA exige verificar base legal, contrato e transferência internacional (LGPD, artigos 7º e 33), com o encarregado de dados.

> » IA: BLOCO RISE 360 - TEXT. Inserir verbatim, dois parágrafos. Não publicar esta linha.

BLOCO RISE 360
TEXT

- Título visível: Observabilidade
- Configuração: parágrafo com título.
- Conteúdo visível:

Observabilidade é a capacidade de saber o que cada agente fez, quanto consumiu e quanto demorou. No Claude Code, o comando /usage mostra o consumo e sua atribuição a subagentes, e o comando /tasks lista o que roda em segundo plano. No n8n, cada execução registra entrada e saída de cada nó.

O n8n recomenda acompanhar o consumo por execução e por agente, registrar cada decisão de roteamento com a entrada que a motivou e versionar prompts, modelos e ferramentas. Sem versionamento, não é possível saber qual mudança causou um problema.

> » IA: BLOCO RISE 360 - PROCESS. Ciclo conceitual de avaliação, sem prática de interface; preservar verbatim. Não publicar esta linha.

BLOCO RISE 360
PROCESS

- Título visível: Como avaliar uma equipe de agentes
- Configuração: cinco etapas; tela introdutória e tela final.
- Conteúdo visível:
  - Introdução: "Avaliar é executar casos de teste com resultado esperado e medir."
  - Etapa "Montar os casos": reunir cerca de 20 casos, cada um com resposta de referência.
  - Etapa "Definir a rubrica": por exemplo, precisão factual, precisão de citação, completude e eficiência. Um modelo de linguagem pode atuar como juiz, sem dispensar a revisão humana.
  - Etapa "Medir por etapa e de ponta a ponta": testar cada especialista isoladamente e depois o fluxo inteiro.
  - Etapa "Repetir após mudanças": rodar os mesmos casos após alterar prompt ou modelo; é o teste de regressão.
  - Etapa "Comparar com agente único": executar os mesmos casos com um agente único.
  - Final: "Só a comparação com o agente único demonstra que a divisão compensou."

> » IA: BLOCO RISE 360 - STATEMENT. Uma frase. Não publicar esta linha.

BLOCO RISE 360
STATEMENT

- Título visível: sem título
- Configuração: estilo de destaque.
- Conteúdo visível: Instrução no prompt orienta; bloqueio na ferramenta garante.

> » IA: BLOCO RISE 360 - KNOWLEDGE CHECK - MULTIPLE CHOICE. Verificação formativa; preservar verbatim. Não publicar esta linha.

BLOCO RISE 360
KNOWLEDGE CHECK - MULTIPLE CHOICE

- Título visível: Verificação formativa
- Configuração: uma resposta correta; feedback para acerto e erro; nova tentativa habilitada.
- Conteúdo visível: Em uma equipe de três agentes, qual medida impede de fato que uma resposta seja enviada a um cliente sem conferência?
  - a) Escrever no prompt do agente: "nunca envie sem conferir".
  - b) Configurar aprovação humana na ferramenta de envio.
  - c) Usar um modelo de linguagem mais recente.
  - d) Aumentar o limite de iterações.
- Gabarito e feedback: correta: b. Acerto: "Correto. A aprovação humana na ferramenta bloqueia a execução; a instrução em texto pode ser desconsiderada pelo modelo." Erro: "Instruções em prompt, modelos mais recentes e limites de iteração não impedem a execução. Apenas o bloqueio na ferramenta garante a conferência."

> » IA: BLOCO RISE 360 - KNOWLEDGE CHECK - MULTIPLE CHOICE. Aplicação conceitual por cenário; preservar verbatim. Não publicar esta linha.

BLOCO RISE 360
KNOWLEDGE CHECK - MULTIPLE CHOICE

- Título visível: Aplicação conceitual: controles no atendimento
- Configuração: uma resposta correta; feedback para acerto e erro; nova tentativa habilitada.
- Conteúdo visível: Um orquestrador recebe mensagens de clientes, chama um especialista financeiro, que consulta faturas, e um especialista de pedidos, que consulta entregas; depois responde ao cliente. Qual conjunto de controles é o mais adequado?
  - a) Todos os agentes com todas as ferramentas, para evitar falhas por falta de acesso.
  - b) Cada especialista só com a consulta da própria área; aprovação humana na ferramenta de resposta; registro da decisão de roteamento; acompanhamento do acerto de rota e do consumo, comparados a um agente único.
  - c) Aprovação humana em todas as consultas, inclusive as de leitura.
  - d) Nenhum controle até que surja o primeiro erro.
- Gabarito e feedback: correta: b. Acerto: "Correto. Menor privilégio por especialista, bloqueio na ação externa e métricas comparáveis cobrem segurança, controle e avaliação." Erro: "Acesso amplo contraria o menor privilégio; aprovar todas as leituras torna o fluxo inviável sem ganho de segurança; esperar o erro transfere o risco ao cliente."

> » IA: ▲▲▲ FIM DA LIÇÃO - "Módulo 4 - Supervisionar a equipe: segurança, aprovação humana, observabilidade e avaliação" - encerrar esta lição aqui. Não publicar este marcador. ▲▲▲

---

# Módulo 5 - Síntese e Aplicação Integrada

## Ficha de produção da lição

- Objetivo da lição: justificar uma arquitetura completa de agentes perante um agente único, percorrendo o ciclo de dez etapas.

| Etapa | Conteúdo | Bloco Rise 360 |
|---|---|---|
| Abertura | Título e subtítulo | Cover |
| Objetivos | Dois objetivos | List |
| Síntese | Ciclo de dez etapas | List + Text |
| Aplicação | Cenário integrador | Text |
| Aplicação | Cinco decisões | 5 × Knowledge Check - Multiple Choice |
| Encerramento | Finalidade e aprofundamento | Text |
| Ideia-chave | Síntese do curso | Statement |

A ficha orienta a produção e não deve aparecer no curso publicado.

> » IA: ▼▼▼ INÍCIO DA LIÇÃO - "Módulo 5 - Síntese e Aplicação Integrada" - todo o conteúdo até o marcador de fim corresponde a UMA única lição no Rise 360; não dividir, duplicar, fundir ou criar sublições. Não publicar este marcador. ▼▼▼

> » IA: BLOCO RISE 360 - COVER. Fundo sólido, sem imagem. Não publicar esta linha.

BLOCO RISE 360
COVER

- Título visível: Síntese e Aplicação Integrada
- Configuração: fundo sólido azul-escuro; texto branco; sem imagem; botão "Iniciar".
- Conteúdo visível: Subtítulo: Do objetivo à decisão de manter ou simplificar a equipe.

> » IA: BLOCO RISE 360 - LIST. Lista numerada; preservar verbatim. Não publicar esta linha.

BLOCO RISE 360
LIST

- Título visível: Objetivos desta lição
- Configuração: lista numerada.
- Conteúdo visível:
  1. Integrar decisão, desenho e supervisão em um único caso.
  2. Justificar a arquitetura escolhida perante um agente único.

> » IA: BLOCO RISE 360 - LIST. Lista numerada das dez etapas; preservar ordem. Não publicar esta linha.

BLOCO RISE 360
LIST

- Título visível: O ciclo completo
- Configuração: lista numerada.
- Conteúdo visível:
  1. Objetivo.
  2. Decomposição.
  3. Papéis.
  4. Contratos de entrada e saída.
  5. Permissões e limites.
  6. Critério de parada.
  7. Execução e acompanhamento.
  8. Avaliação por etapa e de ponta a ponta.
  9. Comparação com agente único.
  10. Registro e ajuste.

> » IA: BLOCO RISE 360 - TEXT. Inserir verbatim. Não publicar esta linha.

BLOCO RISE 360
TEXT

- Título visível: Como o ciclo se organiza
- Configuração: parágrafo com título.
- Conteúdo visível:

As três primeiras etapas respondem se convém dividir e definem quem faz o quê. As três seguintes transformam cada papel em especificação verificável. As quatro últimas garantem que a execução seja observada, medida e comparada. Uma equipe que não supera o agente único nos mesmos casos de teste deve ser simplificada.

> » IA: BLOCO RISE 360 - TEXT. Cenário integrador; inserir verbatim. Não publicar esta linha.

BLOCO RISE 360
TEXT

- Título visível: Cenário integrador
- Configuração: parágrafo com título.
- Conteúdo visível:

Uma loja virtual recebe cerca de 300 mensagens por dia sobre cobrança, pedidos e entregas, e conta. As categorias são conhecidas e estáveis. As respostas são enviadas por e-mail ao cliente. A direção pede automação com IA. As cinco questões a seguir percorrem o ciclo.

> » IA: BLOCO RISE 360 - KNOWLEDGE CHECK - MULTIPLE CHOICE. Decisão 1; preservar verbatim. Não publicar esta linha.

BLOCO RISE 360
KNOWLEDGE CHECK - MULTIPLE CHOICE

- Título visível: Decisão 1 — Dividir ou não?
- Configuração: uma resposta correta; feedback para acerto e erro; nova tentativa habilitada.
- Conteúdo visível: Considerando o cenário da loja virtual, qual é a decisão inicial mais bem justificada?
  - a) Agente único com as três áreas, sem comparação.
  - b) Especialistas por categoria, comparados a um agente único como linha de base.
  - c) Enxame de agentes que discutem cada mensagem.
- Gabarito e feedback: correta: b. Acerto: "Correto. As categorias são distintas e as respostas verificáveis; a divisão é candidata, desde que comparada a um agente único." Erro: "Dispensar a comparação impede saber se a divisão compensa; o enxame acrescenta custo sem coordenação."

> » IA: BLOCO RISE 360 - KNOWLEDGE CHECK - MULTIPLE CHOICE. Decisão 2; preservar verbatim. Não publicar esta linha.

BLOCO RISE 360
KNOWLEDGE CHECK - MULTIPLE CHOICE

- Título visível: Decisão 2 — Qual roteamento?
- Configuração: uma resposta correta; feedback para acerto e erro; nova tentativa habilitada.
- Conteúdo visível: Qual mecanismo de roteamento é mais adequado ao cenário?
  - a) Regra fixa pela categoria, quando ela puder ser identificada, reservando o orquestrador por agente aos casos ambíguos.
  - b) Agente orquestrador para todas as mensagens.
  - c) Distribuição aleatória entre os especialistas.
- Gabarito e feedback: correta: a. Acerto: "Correto. Com categorias conhecidas e estáveis, o roteamento determinístico é mais barato e previsível." Erro: "O orquestrador por agente consome mais tokens sem necessidade quando a categoria é previsível; a distribuição aleatória ignora a especialidade."

> » IA: BLOCO RISE 360 - KNOWLEDGE CHECK - MULTIPLE CHOICE. Decisão 3; preservar verbatim. Não publicar esta linha.

BLOCO RISE 360
KNOWLEDGE CHECK - MULTIPLE CHOICE

- Título visível: Decisão 3 — Quais papéis?
- Configuração: uma resposta correta; feedback para acerto e erro; nova tentativa habilitada.
- Conteúdo visível: Que conjunto de papéis atende ao cenário?
  - a) Três especialistas, cada um com missão, contrato de saída (categoria, resposta, precisa de humano) e critério de parada.
  - b) Um especialista por cliente.
  - c) Dez especialistas, um por assunto possível.
- Gabarito e feedback: correta: a. Acerto: "Correto. Três papéis sem sobreposição cobrem as categorias." Erro: "Mais papéis multiplicam custo e falhas de coordenação, e um papel por cliente não corresponde a nenhuma especialidade."

> » IA: BLOCO RISE 360 - KNOWLEDGE CHECK - MULTIPLE CHOICE. Decisão 4; preservar verbatim. Não publicar esta linha.

BLOCO RISE 360
KNOWLEDGE CHECK - MULTIPLE CHOICE

- Título visível: Decisão 4 — Onde aprovar?
- Configuração: uma resposta correta; feedback para acerto e erro; nova tentativa habilitada.
- Conteúdo visível: Onde inserir a aprovação humana?
  - a) Em todas as consultas.
  - b) Na ferramenta que envia o e-mail ao cliente.
  - c) Em nenhum ponto.
- Gabarito e feedback: correta: b. Acerto: "Correto. O envio externo é a ação irreversível do fluxo." Erro: "Consultas de leitura não exigem bloqueio, e a ausência de aprovação deixa a ação irreversível sem conferência."

> » IA: BLOCO RISE 360 - KNOWLEDGE CHECK - MULTIPLE CHOICE. Decisão 5; preservar verbatim. Não publicar esta linha.

BLOCO RISE 360
KNOWLEDGE CHECK - MULTIPLE CHOICE

- Título visível: Decisão 5 — Como avaliar?
- Configuração: uma resposta correta; feedback para acerto e erro; nova tentativa habilitada.
- Conteúdo visível: Como avaliar a solução antes de colocá-la em uso?
  - a) Pela impressão geral da equipe de atendimento.
  - b) Com cerca de 20 mensagens com categoria e resposta de referência, medindo acerto de rota e qualidade, por especialista e de ponta a ponta, comparadas a um agente único.
  - c) Apenas pelo tempo de resposta.
- Gabarito e feedback: correta: b. Acerto: "Correto. Casos com resultado esperado e linha de base permitem afirmar que a divisão compensou." Erro: "Impressão e tempo isolados não medem acerto nem qualidade e não permitem comparar com o agente único."

> » IA: BLOCO RISE 360 - TEXT. Encerramento do curso; inserir verbatim. Não publicar esta linha.

BLOCO RISE 360
TEXT

- Título visível: Encerramento
- Configuração: parágrafo com título.
- Conteúdo visível:

O curso apresentou os fundamentos para decidir quando dividir o trabalho entre agentes, desenhar equipes com papéis e contratos explícitos e supervisioná-las com segurança, aprovação humana, observabilidade e avaliação. Recomenda-se aplicar regularmente as cinco perguntas e o cartão de papel a tarefas reais.

Como aprofundamento, recomenda-se a trilha Multiagentes — Hands-on, em que as equipes são construídas e medidas, e, em seguida, o curso Segurança em MCP.

> » IA: BLOCO RISE 360 - STATEMENT. Uma frase; síntese do curso. Não publicar esta linha.

BLOCO RISE 360
STATEMENT

- Título visível: sem título
- Configuração: estilo de destaque.
- Conteúdo visível: Comece com um agente; divida apenas quando a divisão puder ser medida e justificada.

> » IA: ▲▲▲ FIM DA LIÇÃO - "Módulo 5 - Síntese e Aplicação Integrada" - encerrar esta lição aqui. Não publicar este marcador. ▲▲▲

---

# Orientações gerais de produção no Rise 360

- Manter exatamente cinco lições, na ordem deste roteiro.
- Usar os títulos internos como títulos de bloco, não como novas lições.
- Remover da publicação marcadores, fichas de produção, análise inicial e linhas iniciadas por "» IA:".
- Não adicionar conteúdo externo, imagens, vídeos, áudio, links ou downloads.
- Configurar todos os Knowledge Checks e a Sorting Activity como formativos, com nova tentativa habilitada.
- Preservar em inglês os nomes de recursos (AI Agent Tool, Max Iterations, maxTurns, agent teams, Switch, IF).
- Manter contraste alto, hierarquia correta de títulos e nomes descritivos para controles.
- Não comunicar informação apenas por cor.
- Revisar o curso em computador e em celular.
- Conferir ortografia, consistência, gabaritos, feedbacks e acessibilidade antes de exportar.

# Pendências de validação

1. Status de recursos em 18/11/2026: agent teams (experimental, desligado por padrão), workflows dinâmicos (planos pagos) e handoff não nativo no Claude Code e no n8n. Reconferir antes de publicar.
2. Números de custo (15 vezes, 4 vezes, 10 a 20 vezes, 7 vezes) vêm de documentação oficial e de publicações datadas; a redação exata do "15 vezes" está marcada como a verificar na pesquisa.
3. Estouro de 2 minutos sobre o alvo de 130 minutos; decisão sobre remover a verificação diagnóstica do Módulo 1 pendente.
