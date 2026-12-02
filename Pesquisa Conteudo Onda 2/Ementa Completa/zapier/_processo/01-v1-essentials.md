# Plano de Aula — Zapier: automações no-code confiáveis (Essentials)

## Identificação

| Campo | Definição |
|---|---|
| Curso | Zapier: automações no-code confiáveis — Essentials |
| Natureza | Curto, introdutório, conceitual e autoinstrucional |
| Carga horária | 128 minutos |
| Público-alvo | Profissionais de comunicação/marketing, operações, atendimento, finanças e pequenos negócios |
| Pré-requisitos | Uso básico de aplicativos web; nenhum conhecimento de programação |
| Recursos necessários | Acesso ao curso; nenhuma conta ou instalação |

### Objetivo Geral

O curso tem por finalidade capacitar o participante a compreender como uma automação no-code é
concebida, construída e operada no Zapier, de modo que, ao final, seja capaz de descrever, para um
processo de sua área, o desenho de um Zap com gatilho, ações, regras de decisão, estimativa de custo
e plano de operação seguro.

### Competências a Desenvolver

Concluído o curso, o participante deverá demonstrar capacidade de:

1. Reconhecer processos adequados e inadequados à automação e mapeá-los em gatilho, decisões, ações e responsável.
2. Explicar a anatomia de um Zap e o papel de cada elemento no seu funcionamento.
3. Estimar o consumo de tarefas de um Zap e relacioná-lo aos planos disponíveis.
4. Avaliar riscos de operação (falhas, duplicidade, laços e dados pessoais) e indicar a resposta adequada.

### Estrutura e Sequência dos Módulos

Os módulos são cumulativos: o mapeamento de processo do Módulo 1 torna-se o Zap do Módulo 2, que
recebe lógica e custo no Módulo 3 e regras de operação no Módulo 4.

| Módulo | Título | Referência (material-fonte) | Tempo |
|---|---|---|---|
| 1 | Automação e o ecossistema Zapier | Seções 0, 1, 4 e 5.1 | 29 min |
| 2 | Anatomia de um Zap | Seções 3.2, 4 e 9.6 | 29 min |
| 3 | Lógica, tarefas e custo | Seções 2, 5.2 e 10 | 29 min |
| 4 | Operar, recuperar e proteger dados | Seções 7, 8 e 9 | 29 min |
| 5 | Síntese e Aplicação Integrada | Seções 6 e 13 | 12 min |

---

# Módulo 1 — Automação e o ecossistema Zapier

> Ponto de partida do curso: nenhum conhecimento prévio de automação é pressuposto.

### Objetivos de Aprendizagem

Ao final deste módulo, o participante deverá ser capaz de:

1. Definir automação como regra "quando acontecer X, faça Y".
2. Distinguir processos adequados e inadequados à automação.
3. Mapear um processo em gatilho, decisões, ações e responsável.
4. Identificar os principais produtos do Zapier e o núcleo do curso.

### Texto Descritivo

Automação, no sentido adotado neste curso, é uma regra do tipo "quando acontecer X, faça Y" que o
computador executa sempre da mesma maneira, sem que uma pessoa precise copiar e colar informações
entre sistemas. O Zapier é uma plataforma que executa essas regras conectando mais de 9.000
aplicativos, com uso a partir do navegador e interface exclusivamente em inglês.

Nem todo processo deve ser automatizado. Convém automatizar o que é repetitivo, frequente, baseado em
regras claras e com dados em formato previsível. Desaconselha-se automatizar o que exige julgamento a
cada caso, o que ocorre raramente ou o que envolve decisão financeira ou dado sensível sem análise
prévia.

Antes de qualquer ferramenta, recomenda-se mapear o processo: o evento que o inicia (gatilho), as
decisões intermediárias, as ações resultantes e a pessoa responsável. Esse mapa é o fio condutor do
curso.

O núcleo do Zapier é o Zap: fluxo automatizado com um gatilho e uma ou mais ações. Em torno dele
existem Tables (banco de dados), Forms (formulários, antigo Interfaces), Copilot (assistente de
construção), AI by Zapier (passo de IA dentro do Zap) e, em acesso antecipado, os Next Gen Zaps,
descritos em linguagem natural.

### Verificação Formativa

Tempo estimado: 4 min. Qual processo é o candidato mais adequado à automação?
a) Negociar descontos com cada cliente. b) Registrar em planilha cada resposta de formulário de
contato. c) Aprovar pagamentos de fornecedores. d) Redigir a estratégia anual.
Gabarito: b. Feedback: é repetitivo, frequente e baseado em regra fixa.

### Aplicação Conceitual

Classificar quatro elementos do processo "lead preenche formulário, equipe é avisada" em gatilho,
decisão, ação ou responsável. Gabarito e feedback por item.

---

# Módulo 2 — Anatomia de um Zap

> Pré-requisito: o mapa de processo do Módulo 1; o foco passa do processo para a estrutura do Zap.

### Objetivos de Aprendizagem

Ao final deste módulo, o participante deverá ser capaz de:

1. Diferenciar gatilho, ação, passo, execução e tarefa.
2. Explicar o mapeamento de campos e o papel do dado de amostra.
3. Distinguir gatilho por consulta periódica e gatilho instantâneo.
4. Descrever o ciclo rascunho, teste e publicação.

### Texto Descritivo

O gatilho (trigger) é o evento que inicia o Zap; a ação (action) é o que o Zap faz em seguida. Cada
bloco é um passo (step); cada vez que o Zap roda tem-se uma execução (Zap run); cada ação concluída
com sucesso é uma tarefa (task), unidade de cobrança.

Para montar um Zap, o Zapier traz um registro existente como dado de amostra; com ele, liga-se cada
campo do gatilho ao campo correspondente da ação — o mapeamento de campos. Cumpre registrar que o
teste de uma ação a executa de verdade no aplicativo de destino.

Há gatilhos que consultam o aplicativo a intervalos (15 minutos no Free, 2 no Pro, 1 no Team) e
gatilhos instantâneos, em que o aplicativo avisa o Zapier no momento do evento. O Zap só reage a
dados novos posteriores à sua ativação.

Todo Zap novo nasce como rascunho salvo automaticamente; ao publicar, torna-se versão ativa.

### Verificação Formativa

Tempo estimado: 4 min. Classificar: "Nova resposta de formulário", "Enviar e-mail", "Nova linha na
planilha", "Criar evento na agenda" em gatilho ou ação. Gabarito: G, A, G, A.

### Aplicação Conceitual

Cenário: no plano Free, um lead preenchido às 10h02 chega ao destino até que horas, no pior caso?
Gabarito: cerca de 10h17, pelo intervalo de consulta de 15 minutos.

---

# Módulo 3 — Lógica, tarefas e custo

> Pré-requisito: a anatomia do Módulo 2; o foco passa da estrutura para as decisões e o custo.

### Objetivos de Aprendizagem

Ao final deste módulo, o participante deverá ser capaz de:

1. Identificar a função de Filter, Paths, Formatter, Delay, Schedule e Looping.
2. Calcular o consumo de tarefas de um Zap.
3. Relacionar o consumo aos planos Free, Pro e Team.
4. Comparar o Zapier a n8n, Make e Power Automate pela unidade de cobrança.

### Texto Descritivo

Filter só deixa o Zap seguir se uma condição for verdadeira; Paths cria caminhos alternativos;
Formatter transforma texto, número e data; Delay espera; Schedule dispara por horário; Looping
repete ações para cada item de uma lista.

Só ações bem-sucedidas consomem tarefa. Gatilhos, filtros, caminhos, formatação, esperas e testes
não consomem. Um Zap com gatilho, filtro, formatação e duas ações, executado 100 vezes com 60
aprovações no filtro, consome 120 tarefas.

O Free oferece 100 tarefas, apenas Zaps de dois passos e não inclui filtros, caminhos nem formatação.
O Pro parte de US$ 19,99 mensais no plano anual para 750 tarefas; o Team, de US$ 69 para 2.000.

O Zapier cobra por ação; o n8n, por execução inteira; o Make, por crédito; o Power Automate, por
usuário. Fluxos longos e volumosos tendem a ficar mais caros no Zapier.

### Verificação Formativa

Tempo estimado: 4 min. Cálculo de tarefas do exemplo do texto com outros números. Gabarito e
feedback.

### Aplicação Conceitual

Cenário de escolha: 20 passos × 5.000 execuções mensais — Zapier ou n8n? Discussão orientada com
justificativa pela unidade de cobrança.

---

# Módulo 4 — Operar, recuperar e proteger dados

> Pré-requisito: lógica e custo do Módulo 3; o foco passa da construção para a operação.

### Objetivos de Aprendizagem

Ao final deste módulo, o participante deverá ser capaz de:

1. Interpretar os status de execução do histórico.
2. Escolher entre reprocessar só passos com erro ou o Zap inteiro.
3. Reconhecer causas de duplicidade e de laço.
4. Indicar cuidados de segurança e LGPD num Zap.

### Texto Descritivo

O histórico de Zaps (Zap history) registra cada execução com um status: Successful, Filtered,
Errored, On hold, Safely halted, entre outros. Execuções retidas guardam os dados do gatilho e podem
ser reprocessadas depois da correção.

O reprocessamento (replay) pode refazer só os passos com erro ou o Zap inteiro; esta segunda opção
repete ações já concluídas e pode duplicar registros. Dois Zaps com o mesmo gatilho disparam ambos;
um Zap que atualiza o mesmo registro que o dispara entra em laço.

O Zapier criptografa dados, oferece verificação em duas etapas e declara não treinar modelos com os
dados dos fluxos. Os dados ficam nos EUA, o que, à luz da LGPD, configura transferência
internacional. Recomenda-se usar dados fictícios em testes e minimizar dados pessoais.

A IA aparece como passo (AI by Zapier) e como assistente (Copilot), com revisão humana recomendada.

### Verificação Formativa

Tempo estimado: 4 min. Status "Safely halted" é erro? Gabarito: não, é parada intencional.

### Aplicação Conceitual

Cenário: três execuções falharam no passo 2 de 3; qual reprocessamento evita duplicar o passo 1?
Gabarito: Errored steps.

---

# Módulo 5 — Síntese e Aplicação Integrada

> Pré-requisito: os quatro módulos anteriores; o foco passa à integração das competências.

### Objetivos de Aprendizagem

Ao final deste módulo, o participante deverá ser capaz de:

1. Integrar mapeamento, estrutura, custo e operação num único desenho de Zap.
2. Justificar decisões de projeto com base em risco e custo.

### Texto Descritivo

Uma automação confiável resulta de um ciclo: mapear, construir, testar com dado fictício, publicar,
monitorar, corrigir e documentar. Os casos premiados pelo Zapier em 2026, como a triagem de tickets
da Mercari com encaminhamento a humanos nos casos de baixa confiança, ilustram que o ganho vem
acompanhado de regras de exceção.

### Verificação Formativa

Tempo estimado: 4 min. Ordenar as etapas do ciclo.

### Aplicação Conceitual — Atividade Integradora

Cenário: pequena escola deseja registrar inscrições de formulário, separar interessados em curso e
avisar a secretaria. O participante decide gatilho, filtro, caminhos, plano e cuidado de LGPD em
quatro decisões, com gabarito e feedback por decisão.

---

# Encerramento

Cumpriu-se a finalidade de apresentar o ciclo de uma automação no-code confiável no Zapier, do
mapeamento à operação. Recomenda-se exercitar o mapeamento de processos reais da própria área antes de
construir qualquer Zap.

Como aprofundamento, indica-se a trilha Hands-on deste curso e, para fluxos de maior volume ou com
exigência de hospedagem própria, o estudo do n8n.

> **Síntese:** automatizar é fácil; automatizar de forma confiável exige testar, medir e saber o que fazer quando falha.
