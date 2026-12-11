# Zapier: automações no-code confiáveis — Essentials

**Público-Alvo:** profissionais de comunicação e marketing, operações, atendimento, finanças e pequenos negócios que utilizam aplicativos web no dia a dia, mas nunca construíram uma automação. Não se exige conhecimento de programação.

**Objetivo Geral:** capacitar o participante a compreender como uma automação no-code é concebida, construída e operada no Zapier, de modo que, ao final, seja capaz de descrever, para um processo da própria área, o desenho de um Zap com gatilho, ações, regras de decisão, estimativa de consumo de tarefas, cuidados de segurança e plano de resposta a falhas.

**Pré-requisitos:** uso básico de aplicativos web (correio eletrônico, planilha on-line, formulário). Nenhuma conta, instalação ou ferramenta é necessária: todas as atividades são resolvidas dentro do curso.

**Formato:** autoinstrucional, 128 minutos, 4 módulos de conteúdo e 1 módulo de síntese.

> Nota de atualização: nomes de recursos, planos, preços e limites refletem a documentação oficial do Zapier consultada em 18/11/2026, em dólar norte-americano. Em 01/12/2026 entraram em vigor mudanças de cobrança dos Next Gen Zaps, do Zapier MCP e do Zapier SDK; recomenda-se conferir a página de preços antes de qualquer decisão de contratação.

## Estrutura do Curso

| Nível | Módulo | Título | Tempo |
|---|---|---|---|
| Nível 1 — Fundamentos | Módulo 1 | Automação e o ecossistema Zapier | 29 min |
| Nível 1 — Fundamentos | Módulo 2 | Anatomia de um Zap e conexões seguras | 29 min |
| Nível 2 — Desenho e custo | Módulo 3 | Lógica, tarefas e custo | 29 min |
| Nível 3 — Operação | Módulo 4 | Operar, recuperar e proteger dados | 29 min |
| Integração | Módulo 5 | Síntese e Aplicação Integrada | 12 min |
| | | **Total** | **128 min** |

Os módulos são cumulativos. O mapa de processo construído no Módulo 1 transforma-se na estrutura de Zap do Módulo 2, recebe regras de decisão e estimativa de custo no Módulo 3 e regras de operação e proteção de dados no Módulo 4. O Módulo 5 articula todas essas decisões em um único cenário.

**Anexos:** Glossário inglês–português; Destino dos achados da auditoria.

---

# Módulo 1 — Automação e o ecossistema Zapier

> Ponto de partida do curso: nenhum conhecimento prévio de automação é pressuposto.

## Descrição

- **Objetivos da Aula:** definir automação; apresentar critérios para decidir o que automatizar e o que não automatizar; introduzir o mapeamento de processo em gatilho, decisões, ações e responsável; apresentar o mapa atual de produtos do Zapier e delimitar o núcleo do curso; preparar a leitura de uma interface disponível apenas em inglês.
- **Habilidades Esperadas:** ao concluir, o participante decompõe sozinho um processo descrito em texto em gatilho, decisões, ações e responsável, e indica se esse processo é bom candidato à automação.

## Conteúdo

### O que é automação

- **📸 Sugestão de Prints:** não se aplica; recomenda-se diagrama simples com a caixa "QUANDO acontecer X" ligada por uma seta à caixa "FAÇA Y", e abaixo o exemplo "Quando chegar uma resposta de formulário" → "Registre uma linha na planilha".

Automação, no sentido adotado neste curso, é uma regra do tipo "quando acontecer X, faça Y" que o computador executa sozinho, sempre da mesma maneira, sem que uma pessoa precise copiar e colar informações entre sistemas. Pode-se compará-la a uma instrução deixada a um assistente muito disciplinado: ele não interpreta nem improvisa, apenas cumpre a regra cada vez que a situação ocorre.

O Zapier é uma plataforma que executa essas regras conectando aplicativos. Segundo a própria empresa, são mais de 9.000 aplicativos compatíveis, entre eles Google Sheets, Gmail, Slack e sistemas de gestão de clientes. O uso ocorre pelo navegador, sem instalação. Cumpre registrar que a interface e a central de ajuda existem apenas em inglês; por esse motivo, o curso mantém os termos originais acompanhados de tradução.

### Quando automatizar e quando não automatizar

- **📸 Sugestão de Prints:** não se aplica; recomenda-se quadro de duas colunas, "Bom candidato" e "Mau candidato", com os critérios da tabela abaixo.

| Bom candidato à automação | Mau candidato à automação |
|---|---|
| Tarefa repetitiva e frequente | Tarefa rara ou que muda a cada vez |
| Regra clara, expressa em "se… então…" | Decisão que exige julgamento caso a caso |
| Dados em formato previsível | Dados desorganizados ou incompletos |
| Erro de baixo impacto e fácil de corrigir | Decisão financeira, jurídica ou sobre dado sensível |

Recomenda-se especial cautela com processos financeiros. Registrar uma despesa e avisar um responsável pode ser automatizado; aprovar um pagamento ou conceder crédito não deve ser decidido por uma automação. Observa-se ainda que automatizar um processo mal desenhado apenas acelera o erro: a automação reproduz fielmente o que foi definido, inclusive as falhas.

### Mapear o processo antes da ferramenta

- **📸 Sugestão de Prints:** não se aplica; recomenda-se fluxograma horizontal com quatro caixas rotuladas "Gatilho", "Decisões", "Ações" e "Responsável", preenchidas com o exemplo da captação de contatos descrito no texto.

Antes de abrir qualquer ferramenta, convém mapear o processo em quatro elementos: o gatilho, isto é, o evento que inicia o processo; as decisões intermediárias, como "o contato autorizou o uso dos dados?"; as ações que resultam do processo; e o responsável, a pessoa que responde pela automação e é avisada quando ela falha.

Tome-se como exemplo a captação de contatos interessados, denominados leads. Gatilho: uma pessoa preenche o formulário do site. Decisões: ela autorizou o contato? O interesse é consultoria ou curso? Ações: registrar os dados numa planilha e avisar a equipe comercial. Responsável: a coordenação de marketing. Esse exemplo acompanha todo o curso.

### O mapa de produtos do Zapier

- **📸 Sugestão de Prints:** não se aplica; recomenda-se diagrama com "Zaps" no centro e, ao redor, os produtos da tabela, com os de acesso antecipado ou em migração em cor neutra e a legenda correspondente.

O núcleo do Zapier é o **Zap**, definido pela empresa como um fluxo automatizado que conecta aplicativos e serviços. Os Zaps montados no editor visual são chamados, desde setembro de 2026, de Zaps clássicos (Classic Zaps) e constituem o objeto deste curso. Em torno deles, a plataforma oferece outros produtos:

| Produto | Função | Situação em 18/11/2026 |
|---|---|---|
| Tables | Banco de dados próprio para automações | Disponível |
| Forms (antigo Interfaces) | Formulários e páginas que iniciam Zaps | Disponível; o nome mudou em 2026 |
| Copilot | Assistente que monta Zaps a partir de descrição em linguagem natural | Beta aberto |
| AI by Zapier | Passo de inteligência artificial dentro de um Zap | Disponível |
| Next Gen Zaps | Fluxos descritos em linguagem natural, gravados em código e executados pelo Zapier | Acesso antecipado, apenas planos pagos |
| Agents | Agentes de IA em ambiente próprio | Em migração para AI by Zapier, sem data de desligamento |
| Chatbots, Canvas, MCP, SDK | Chatbots, diagramas de sistemas, conexão com assistentes de IA e acesso por código | Fora do escopo deste curso |

Recomenda-se aprender primeiro os Zaps clássicos: são estáveis, funcionam em todos os planos e sustentam os demais produtos.

### Exemplo Aplicado — Ler uma interface em inglês

- **📸 Sugestão de Prints:** não se aplica; recomenda-se tabela ilustrada com os seis termos abaixo em fonte monoespaçada à esquerda e a tradução à direita.

Como a interface existe apenas em inglês, o participante encontrará termos recorrentes. Seis deles bastam para acompanhar este curso: **Trigger** (gatilho), **Action** (ação), **Step** (passo), **Task** (tarefa), **Publish** (publicar) e **Zap history** (histórico de execuções). O glossário completo encontra-se no anexo. Desaconselha-se depender da tradução automática do navegador, pois ela altera os nomes dos botões e dificulta a correspondência com a documentação oficial.

### Verificação Formativa

- **📸 Sugestão de Prints:** não se aplica; atividade em bloco de pergunta do curso.

Tempo estimado: 4 min. Múltipla escolha.

Enunciado: qual dos processos abaixo é o candidato mais adequado à automação?

- a) Negociar condições de desconto com cada cliente.
- b) Registrar em planilha cada resposta recebida no formulário de contato. **(correta)**
- c) Aprovar o pagamento de faturas de fornecedores.
- d) Redigir o planejamento estratégico anual.

Feedback de acerto: correto. O registro de respostas é repetitivo, frequente, segue regra fixa e tem erro de baixo impacto.
Feedback de erro: reveja os critérios. Negociação e planejamento exigem julgamento caso a caso; aprovação de pagamento é decisão financeira, que não deve ser delegada a uma automação.

### Aplicação Conceitual

- **📸 Sugestão de Prints:** não se aplica; atividade de classificação resolvida no curso.

Tempo estimado: 4 min. Classificação.

Cenário: uma clínica veterinária deseja que, quando um tutor preencher o formulário de agendamento, os dados sejam registrados na agenda da recepção e, se o atendimento for de emergência, a veterinária de plantão receba um aviso. A gerente da recepção responde pelo processo.

Classifique cada elemento em Gatilho, Decisão, Ação ou Responsável:

| Elemento | Classificação correta |
|---|---|
| Tutor preenche o formulário de agendamento | Gatilho |
| O atendimento é de emergência? | Decisão |
| Registrar o agendamento na agenda da recepção | Ação |
| Avisar a veterinária de plantão | Ação |
| Gerente da recepção | Responsável |

Feedback: o gatilho é sempre um evento que acontece; a decisão é uma pergunta com resposta verificável; a ação é algo que o sistema faz; o responsável é uma pessoa, não um sistema. Observa-se que o mesmo processo pode ter várias ações e apenas um gatilho.

---

# Módulo 2 — Anatomia de um Zap e conexões seguras

> Pré-requisito: o mapa de processo do Módulo 1; o foco passa do processo para a estrutura do Zap e para a forma segura de conectá-lo aos aplicativos.

## Descrição

- **Objetivos da Aula:** apresentar gatilho, ação, passo, execução e tarefa; explicar o mapeamento de campos e o dado de amostra; diferenciar gatilho por consulta periódica e gatilho instantâneo; explicar o que é uma conexão e como protegê-la; descrever o ciclo rascunho, teste, publicação e versão.
- **Habilidades Esperadas:** ao concluir, o participante converte sozinho um mapa de processo na estrutura de um Zap, identificando gatilho, ações e campos a mapear, e indica quais cuidados de conexão e de teste adotar antes de publicá-lo.

## Conteúdo

### Os cinco elementos de um Zap

- **📸 Sugestão de Prints:** não se aplica; recomenda-se diagrama vertical com um bloco "1. Trigger" seguido de dois blocos "2. Action" e "3. Action", e à direita a legenda "cada bloco = um passo (step)".

Um Zap é composto por passos (**steps**). O primeiro é sempre o gatilho (**trigger**), o evento que inicia o Zap, como a chegada de uma nova resposta de formulário. Os seguintes são ações (**actions**), aquilo que o Zap faz depois de iniciado, como criar uma linha numa planilha ou enviar um e-mail. Um Zap com um gatilho e uma ação chama-se Zap de dois passos; com mais ações, Zap de vários passos (**multi-step**).

Cada vez que o gatilho ocorre e o Zap roda, tem-se uma execução (**Zap run**). Cada ação concluída com sucesso numa execução corresponde a uma tarefa (**task**), que é a unidade de cobrança do Zapier. A distinção entre execução e tarefa é decisiva para o cálculo de custo do Módulo 3.

### Dado de amostra e mapeamento de campos

- **📸 Sugestão de Prints:** não se aplica; recomenda-se ilustração com duas colunas: à esquerda, os campos do gatilho ("Nome: Ana Souza", "E-mail: ana.souza@example.com"); à direita, as colunas da planilha ("Nome", "E-mail"); setas ligando cada campo à coluna correspondente.

Para montar um Zap, o Zapier busca no aplicativo de origem um registro já existente, denominado dado de amostra (**sample data**). Com ele à vista, liga-se cada informação do gatilho ao campo correspondente da ação; essa ligação chama-se mapeamento de campos (**field mapping**). Pode-se compará-la ao preenchimento de um formulário em que, em vez de digitar o nome, indica-se de onde o nome deve ser copiado a cada vez.

Cumpre registrar dois fatos com consequências práticas. Primeiro, o teste de uma ação executa a ação de verdade no aplicativo de destino: testar o envio de um e-mail envia o e-mail. Os testes não consomem tarefas, mas produzem efeitos reais. Segundo, um Zap reage apenas a dados novos, criados depois de sua ativação; registros antigos servem somente de amostra.

### Consulta periódica e gatilho instantâneo

- **📸 Sugestão de Prints:** não se aplica; recomenda-se linha do tempo com marcas a cada 15 minutos rotuladas "o Zapier pergunta: há novidade?" e, abaixo, um raio indicando "o aplicativo avisa na hora".

Há duas formas de o Zapier perceber um evento. No gatilho por consulta periódica (**polling trigger**), o Zapier pergunta ao aplicativo, a intervalos regulares, se há dados novos: a cada 15 minutos no plano Free, 2 minutos no Pro e 1 minuto no Team e no Enterprise. No gatilho instantâneo (**instant trigger**), indicado na interface por um raio, o próprio aplicativo avisa o Zapier no momento do evento, por meio de um webhook — uma notificação automática enviada de um sistema para outro.

Para evitar repetições, o Zapier aplica a deduplicação nos gatilhos por consulta: compara o identificador de cada registro com os já vistos e só inicia o Zap para identificadores novos. Essa verificação vale apenas dentro do mesmo Zap; dois Zaps com o mesmo gatilho disparam ambos.

### Conexões: como o Zapier age em nome de alguém

- **📸 Sugestão de Prints:** não se aplica; recomenda-se ilustração de uma tela genérica de autorização com a pergunta "Permitir que o Zapier acesse sua conta?" e a lista de permissões solicitadas destacada.

Para agir num aplicativo, o Zapier precisa de uma conexão (**app connection**), isto é, uma autorização salva para usar uma conta. Na maioria dos casos, a autorização ocorre por OAuth: o próprio aplicativo exibe uma tela perguntando se o Zapier pode acessar a conta e lista as permissões solicitadas. Assim, a senha nunca é entregue ao Zapier, que guarda as credenciais criptografadas.

Recomenda-se observar, desde o primeiro Zap, quatro cuidados:

- conectar uma conta de estudo ou de serviço, e não a conta pessoal de um gestor;
- conceder apenas as permissões necessárias à tarefa, princípio denominado menor privilégio;
- nunca colar senha ou chave de acesso em campos de texto, notas ou instruções de IA;
- revisar periodicamente as conexões e remover as que não estão em uso.

### Testar sem afetar pessoas reais

- **📸 Sugestão de Prints:** não se aplica; recomenda-se quadro com três destinos de teste: planilha "TESTE – Leads", caixa de entrada do próprio participante e endereços no domínio example.com.

Como o teste executa ações reais, todo Zap deve ser testado com dados fictícios e destinos de teste: uma planilha criada para o teste, o próprio e-mail do participante como destinatário e endereços no domínio reservado example.com, que não entrega mensagens a ninguém. Dessa forma, um erro de mapeamento produz apenas uma linha errada numa planilha de teste, e não uma mensagem indevida a um cliente.

### Rascunho, publicação e versão

- **📸 Sugestão de Prints:** não se aplica; recomenda-se sequência de três ícones: "Draft" (lápis), "Publish" (botão) e "Version v1, v2, v3" (pilha de cartões).

Todo Zap novo nasce como rascunho (**draft**), salvo automaticamente. Ao publicar (**Publish**), o rascunho torna-se a versão ativa e o Zap passa a reagir aos eventos. Depois de publicado, o Zap abre em modo de leitura; para alterá-lo, cria-se um novo rascunho, que pode ser editado enquanto a versão anterior continua funcionando. Cada nova publicação gera uma versão, o que permite voltar a uma configuração anterior. O histórico de versões não existe no plano Free e é mantido por um mês no Pro, seis meses no Team e um ano no Enterprise.

### Exemplo Aplicado — Do mapa ao Zap

- **📸 Sugestão de Prints:** não se aplica; recomenda-se tabela de duas colunas "Mapa do processo" e "Estrutura do Zap", com o conteúdo abaixo.

| Mapa do processo (Módulo 1) | Estrutura do Zap |
|---|---|
| Gatilho: pessoa preenche o formulário | Trigger: nova resposta no formulário (Zapier Forms) |
| Ação: registrar na planilha | Action 1: criar linha no Google Sheets, mapeando Nome, E-mail, Telefone, Interesse e Consentimento |
| Ação: avisar a equipe | Action 2: enviar e-mail pelo Gmail |
| Responsável: coordenação de marketing | Dono do Zap e destinatário dos alertas de erro |

Observa-se que as decisões do mapa ("autorizou o contato?", "qual o interesse?") ainda não aparecem: elas dependem das ferramentas de lógica do Módulo 3. Observa-se também que este Zap tem três passos e, portanto, não pode ser publicado no plano Free, limitado a dois.

### Verificação Formativa

- **📸 Sugestão de Prints:** não se aplica; atividade em bloco de pergunta do curso.

Tempo estimado: 4 min. Múltipla escolha.

Enunciado: ao testar a ação "enviar e-mail" de um Zap, o que acontece?

- a) Nada é enviado; o teste apenas simula a ação.
- b) O e-mail é enviado de verdade, mas o teste não consome tarefa. **(correta)**
- c) O e-mail é enviado e consome uma tarefa.
- d) O e-mail fica em rascunho até a publicação do Zap.

Feedback de acerto: correto. O teste executa a ação real sem consumir tarefa; por isso testa-se sempre com destinatário de teste.
Feedback de erro: reveja "Dado de amostra e mapeamento de campos". O teste não é uma simulação: produz o efeito real no aplicativo de destino, embora não seja cobrado.

### Aplicação Conceitual

- **📸 Sugestão de Prints:** não se aplica; atividade de cenário resolvida no curso.

Tempo estimado: 4 min. Múltipla escolha com cenário.

Cenário: no plano Free, com gatilho por consulta periódica, um lead preenche o formulário às 10h02. Imediatamente antes, o Zapier havia consultado o formulário. No pior caso, até que horas o registro chega à planilha?

- a) 10h03.
- b) Por volta de 10h17. **(correta)**
- c) 11h02.
- d) Somente no dia seguinte.

Feedback de acerto: correto. No Free, a consulta ocorre a cada 15 minutos; no pior caso, o dado é percebido na consulta seguinte.
Feedback de erro: reveja "Consulta periódica e gatilho instantâneo". O intervalo do Free é de 15 minutos; no Pro seria de 2 minutos e, num gatilho instantâneo, quase imediato.

---

# Módulo 3 — Lógica, tarefas e custo

> Pré-requisito: a estrutura de Zap do Módulo 2; o foco passa da estrutura para as decisões do processo e para o custo de executá-lo.

## Descrição

- **Objetivos da Aula:** apresentar as ferramentas de lógica e transformação do Zapier (Filter, Paths, Formatter, Delay, Schedule e Looping) e o plano que cada uma exige; explicar a regra de contagem de tarefas, inclusive as taxas especiais da IA; apresentar os planos; comparar o Zapier com n8n, Make e Power Automate pela unidade de cobrança.
- **Habilidades Esperadas:** ao concluir, o participante escolhe sozinho a ferramenta de lógica adequada a uma decisão do processo, calcula o consumo mensal de tarefas de um Zap e indica o plano mínimo que o comporta.

## Conteúdo

### As ferramentas de lógica e transformação

- **📸 Sugestão de Prints:** não se aplica; recomenda-se quadro com seis ícones (funil, bifurcação, chave inglesa, ampulheta, calendário, setas circulares) e o nome de cada ferramenta.

As decisões do mapa de processo são implementadas por passos especiais, oferecidos pelo próprio Zapier:

| Ferramenta | Função | Exemplo |
|---|---|---|
| Filter (filtro) | Só deixa o Zap continuar se a condição for verdadeira | Seguir apenas se "Consentimento" for "Sim" |
| Paths (caminhos) | Cria ramificações: "se A, faça isto; se B, faça aquilo" | Consultoria avisa o comercial; curso vai para nutrição |
| Formatter | Transforma texto, número e data | "ana souza" → "Ana Souza"; 11/05/2025 → 2025-05-11 |
| Delay (espera) | Aguarda antes da próxima ação | Enviar acompanhamento uma semana depois |
| Schedule (agenda) | Gatilho por horário | Relatório toda segunda-feira às 9h |
| Looping | Repete ações para cada item de uma lista | Uma linha por produto de um pedido |

Filter, Paths e Formatter exigem plano pago ou período de teste. Paths deve ser o último passo do Zap, admite até dez ramos por grupo e um ramo de reserva (**Fallback**), executado quando nenhum outro se aplica. Para dados brasileiros, o Formatter é útil para converter datas DD/MM/AAAA, números com vírgula decimal e telefones para o formato internacional +55.

### O que consome tarefa

- **📸 Sugestão de Prints:** não se aplica; recomenda-se diagrama de um Zap com cinco passos, em que apenas as duas ações aparecem com a etiqueta "1 tarefa" e os demais com "0".

A regra oficial é direta: somente ações concluídas com sucesso consomem tarefa. Não consomem tarefa o gatilho, as consultas periódicas, Filter, Paths, Formatter, Delay, Looping, os passos de Tables e Forms, os testes no editor e os passos que falharam ou foram interrompidos.

Há taxas especiais. Um passo AI by Zapier consome uma, três ou cinco tarefas por execução, conforme o nível do modelo escolhido (Standard, Advanced ou Premium, sendo Premium o padrão em passos novos), e cada chamada de ferramenta feita pela IA é multiplicada pela mesma taxa. Uma busca configurada para seguir mesmo sem encontrar resultado conta uma tarefa.

Exemplo: Zap com gatilho de formulário, Filter, Formatter, criação de linha no Google Sheets e envio de e-mail. Em um mês há 40 envios, dos quais 30 passam no filtro. Consumo: 30 execuções × 2 ações = 60 tarefas. Os 10 envios filtrados não consomem nada.

### Os planos

- **📸 Sugestão de Prints:** não se aplica; recomenda-se tabela comparativa diagramada com as colunas Free, Pro, Team e Enterprise, como abaixo.

| Item (consulta em 18/11/2026) | Free | Pro | Team | Enterprise |
|---|---|---|---|---|
| Preço de entrada (US$/mês, plano anual) | 0 | 19,99 (750 tarefas) | 69 (2.000 tarefas) | Sob consulta |
| Tarefas por mês | 100 | 750 a 2 milhões | 2.000 a 2 milhões | Cota anual |
| Passos por Zap | 2 | Vários | Vários | Vários |
| Filter, Paths, Formatter | Não | Sim | Sim | Sim |
| Intervalo de consulta | 15 min | 2 min | 1 min | 1 min |
| Usuários | 1 | 1 | Até 25 | Ilimitados |

Contas novas começam automaticamente num teste do Pro de 14 dias, sem cartão, com 1.000 tarefas; ao final, voltam ao Free. Ao atingir o limite de tarefas, o Free interrompe as execuções; nos planos pagos, pode-se habilitar a cobrança por tarefa excedente, com alertas por e-mail em 80% e 100% da cota. O Zapier não publica preços em reais; a cobrança é feita em dólar, sujeita a câmbio e impostos sobre compras internacionais.

### Comparação com outras plataformas

- **📸 Sugestão de Prints:** não se aplica; recomenda-se tabela comparativa diagramada, sem logotipos.

| Critério | Zapier | n8n | Make | Power Automate |
|---|---|---|---|---|
| Unidade de cobrança | Tarefa (cada ação bem-sucedida) | Execução (o fluxo inteiro) | Crédito (a maioria das ações) | Usuário ou robô |
| Hospedagem própria | Não | Sim (Community Edition) | Não | Não |
| Interface em português | Não | A conferir | A conferir | Sim, no Microsoft 365 (a conferir) |
| Ponto forte | Catálogo amplo, curva curta | Fluxos longos e volumosos; controle dos dados | Editor visual com roteadores | Ambiente Microsoft 365 e automação de desktop |

Depreende-se que a escolha depende de volume, número de passos e requisitos de hospedagem. Como o Zapier cobra por ação, fluxos com muitos passos e alto volume tendem a ficar mais caros nele do que numa plataforma que cobra por execução. Os preços do Make foram obtidos de fonte secundária e não são apresentados.

### Exemplo Aplicado — Estimar o plano de um Zap

- **📸 Sugestão de Prints:** não se aplica; recomenda-se quadro de cálculo com as três linhas abaixo.

Uma pequena escola recebe 200 inscrições por mês num formulário; 150 autorizam contato. O Zap tem gatilho, Filter de consentimento, Formatter e duas ações (planilha e e-mail). Consumo: 150 × 2 = 300 tarefas por mês. O Free não serve, por dois motivos: limita-se a 100 tarefas e não oferece Filter nem Formatter. O plano Pro de 750 tarefas comporta o volume, com folga para crescimento.

### Verificação Formativa

- **📸 Sugestão de Prints:** não se aplica; atividade em bloco de pergunta do curso.

Tempo estimado: 4 min. Múltipla escolha.

Enunciado: um Zap tem gatilho, Filter, Formatter e duas ações. Em um mês, roda 100 vezes e 60 execuções passam no filtro. Quantas tarefas consome?

- a) 100.
- b) 120. **(correta)**
- c) 200.
- d) 500.

Feedback de acerto: correto. Apenas as duas ações das 60 execuções aprovadas consomem tarefa: 60 × 2 = 120.
Feedback de erro: reveja "O que consome tarefa". Gatilho, Filter e Formatter não consomem; as 40 execuções filtradas também não.

### Aplicação Conceitual

- **📸 Sugestão de Prints:** não se aplica; atividade de cenário resolvida no curso.

Tempo estimado: 4 min. Múltipla escolha com cenário.

Cenário: uma equipe de operações precisa de um fluxo de 20 ações executado 5.000 vezes por mês e deseja manter os dados em servidor próprio. Qual escolha é mais coerente?

- a) Zapier, porque tem o maior catálogo de aplicativos.
- b) n8n, porque cobra por execução e permite hospedagem própria. **(correta)**
- c) Zapier no plano Free, porque não há custo.
- d) Qualquer uma, porque o custo é o mesmo.

Feedback de acerto: correto. No Zapier, seriam até 100.000 tarefas por mês; no n8n, 5.000 execuções, além da hospedagem própria.
Feedback de erro: reveja a comparação. O Free do Zapier admite apenas dois passos e 100 tarefas; a unidade de cobrança muda o custo conforme o número de passos.

---

# Módulo 4 — Operar, recuperar e proteger dados

> Pré-requisito: lógica e custo do Módulo 3; o foco passa da construção para a operação contínua e para a proteção dos dados que trafegam no Zap.

## Descrição

- **Objetivos da Aula:** apresentar o histórico de execuções e seus status; explicar execuções retidas, reprocessamento e desligamento automático; explicar as causas de duplicidade e de laço e suas prevenções; apresentar retenção de dados, papéis na LGPD e transferência internacional; situar a IA no Zapier com supervisão humana.
- **Habilidades Esperadas:** ao concluir, o participante interpreta sozinho o status de uma execução, escolhe o tipo de reprocessamento que não duplica ações, identifica o risco de laço num desenho de Zap e aponta as perguntas de LGPD a responder antes de publicar.

## Conteúdo

### O histórico e os status de execução

- **📸 Sugestão de Prints:** não se aplica; recomenda-se tabela ilustrada com etiquetas coloridas e o nome do status escrito ao lado de cada cor, para que a informação não dependa apenas da cor.

O histórico (**Zap history**) registra cada execução, com os dados que entraram e saíram de cada passo. Garante-se a guarda de até 60 dias e a exibição de até 10.000 execuções. Cada execução recebe um status:

| Status | Significado | Ação recomendada |
|---|---|---|
| Successful | Todos os passos concluídos | Nenhuma |
| Filtered | Um filtro ou caminho interrompeu a execução | Conferir se a regra está correta |
| Errored | Um passo falhou | Abrir o passo, ler o erro, corrigir e reprocessar |
| On hold | Execução retida (conta desconectada, limite de tarefas, fim do teste) | Resolver a causa e reprocessar |
| Safely halted | Parada intencional, como busca sem resultado | Nenhuma; não é erro |
| Delayed | Aguardando o fim de um Delay | Aguardar |

Ao abrir uma execução com erro, a aba **Troubleshoot** oferece instruções geradas por IA e a aba **Logs** mostra o código técnico. Alguns códigos frequentes: 401, conta a reconectar; 404, registro inexistente; 429, excesso de chamadas ao aplicativo. Um Zap com 95% de execuções com erro em sete dias é desligado automaticamente.

### Reprocessar sem duplicar

- **📸 Sugestão de Prints:** não se aplica; recomenda-se diagrama de um Zap de três passos em que o passo 2 está em vermelho, com duas setas de reprocessamento: "Errored steps" refazendo só o passo 2 e "Entire Zap" refazendo os passos 1, 2 e 3.

Enquanto uma execução está retida, o Zapier continua guardando os dados do gatilho; corrigida a causa, ela pode ser reprocessada (**replay**) sem perda. Há duas modalidades: reprocessar apenas os passos com erro (**Errored steps**), única disponível no Free, ou reprocessar o Zap inteiro (**Entire Zap**), em planos pagos. A segunda refaz ações que já haviam dado certo, consome tarefas novamente e pode duplicar registros. Os planos pagos oferecem ainda o reprocessamento automático (**Autoreplay**). Cumpre registrar que execuções de um Zap cuja ordem de passos ou aplicativos foram alterados não podem ser reprocessadas.

### Duplicidade e laço

- **📸 Sugestão de Prints:** não se aplica; recomenda-se diagrama circular com "linha atualizada na planilha" → "Zap atualiza a mesma linha" → de volta ao início, com a legenda "laço".

Duplicidade ocorre quando a mesma informação é registrada mais de uma vez: dois Zaps com o mesmo gatilho, reprocessamento do Zap inteiro ou o mesmo contato enviado duas vezes. O comportamento depende do aplicativo de destino, que pode criar outro registro, recusar, atualizar ou ignorar. A defesa recomendada é tornar a ação idempotente, isto é, fazer com que repeti-la produza o mesmo efeito de executá-la uma vez — por exemplo, buscar o registro antes e criá-lo apenas se não existir ("encontrar ou criar").

Laço (**Zap loop**) ocorre quando um Zap dispara a si mesmo, como "linha atualizada → atualizar a mesma linha", consumindo tarefas sem parar. As defesas oficiais são: marcar o registro com uma coluna "processado" e filtrar os já marcados; usar um valor único com Filter; e, em sincronizações de mão dupla, usar "encontrar ou criar".

### Proteger os dados

- **📸 Sugestão de Prints:** não se aplica; recomenda-se quadro de duas colunas, "O que o Zapier garante" e "O que cabe à organização", com o conteúdo do texto.

O Zapier criptografa os dados em trânsito e em repouso, possui certificações SOC 2 Type II e SOC 3, oferece verificação em duas etapas em todos os planos e declara não treinar modelos de IA com os dados que passam pelos fluxos. Os dados ficam hospedados nos Estados Unidos, sem opção de residência no Brasil ou na União Europeia. O histórico de execuções permanece de 29 a 69 dias na conta, com cópias de segurança por até quatro meses; os dados de teste permanecem até a exclusão do Zap.

Perante a LGPD (Lei nº 13.709/2018), a organização que usa o Zapier é a controladora, que decide sobre o tratamento, e o Zapier é o operador. Como os dados vão aos Estados Unidos, há transferência internacional, que o art. 33 da lei só admite nas hipóteses previstas. A página de privacidade do Zapier não menciona a LGPD e seu contrato de tratamento de dados usa cláusulas-padrão da União Europeia; recomenda-se consultar o encarregado de dados (DPO) antes de automatizar dados pessoais reais. O Zapier também não aceita dados de saúde regulados.

Seis perguntas devem ser respondidas para cada Zap: quais dados pessoais passam por ele; qual a finalidade e a base legal; se é possível minimizar, por exemplo levando apenas o e-mail; quem acessa o histórico; se os aplicativos de destino constam no registro de operações; e como atender a um pedido de exclusão do titular, apagando execuções e dados nos aplicativos.

### A IA no Zap, com supervisão humana

- **📸 Sugestão de Prints:** não se aplica; recomenda-se diagrama de um Zap com o passo "AI by Zapier: classificar mensagem" seguido de um passo "Human in the Loop: aprovar" antes da ação final.

Neste curso, a IA é tratada como um passo dentro de um processo definido por regras: classificar, resumir ou extrair dados. O passo AI by Zapier tem custo multiplicado em tarefas e não pode ser publicado no plano Free. O Copilot ajuda a montar Zaps a partir de descrição, sem consumir tarefas durante a construção. O recurso Human in the Loop pausa o Zap para que uma pessoa aprove ou complete dados antes da ação seguinte, prática recomendada sempre que um texto gerado por IA for enviado a terceiros. A detecção automática de dados pessoais do AI Guardrails funciona apenas em inglês e espanhol, e não em português. O agente que decide sozinho quais ferramentas usar é tema do curso de Agentes de IA.

### Exemplo Aplicado — Um incidente analisado

- **📸 Sugestão de Prints:** não se aplica; recomenda-se linha do tempo com quatro marcos: "aba renomeada", "execuções com Errored", "aba corrigida", "Errored steps reprocessados".

Na segunda-feira, alguém renomeou a aba da planilha de leads. A partir daí, as execuções do Zap passaram a falhar na ação de criar linha, com status Errored. O responsável, avisado por e-mail, abriu uma execução, leu em Troubleshoot que a aba não fora encontrada, restaurou o nome e reprocessou apenas os passos com erro. Nenhum lead se perdeu, porque os dados do gatilho estavam guardados, e nenhum registro foi duplicado, porque os passos já concluídos não foram refeitos. Observa-se que, sem um responsável definido e sem o histórico consultado, o Zap poderia ter sido desligado automaticamente.

### Verificação Formativa

- **📸 Sugestão de Prints:** não se aplica; atividade em bloco de pergunta do curso.

Tempo estimado: 4 min. Múltipla escolha.

Enunciado: uma execução aparece com o status Safely halted. O que isso indica?

- a) Um erro grave, que exige reprocessar o Zap inteiro.
- b) Uma parada intencional, como uma busca sem resultado; não é erro. **(correta)**
- c) Que o limite de tarefas foi atingido.
- d) Que a conta conectada perdeu a autorização.

Feedback de acerto: correto. Safely halted indica interrupção prevista na configuração do Zap; nenhuma correção é necessária.
Feedback de erro: reveja a tabela de status. Limite de tarefas e conta desconectada produzem On hold; falha de passo produz Errored.

### Aplicação Conceitual

- **📸 Sugestão de Prints:** não se aplica; atividade de cenário resolvida no curso.

Tempo estimado: 4 min. Múltipla escolha com cenário.

Cenário: três execuções de um Zap de três ações falharam na ação 2. A ação 1 cria um registro no sistema de clientes. Qual reprocessamento evita registros duplicados?

- a) Entire Zap, para garantir que tudo seja refeito.
- b) Errored steps, que refaz apenas a ação que falhou. **(correta)**
- c) Desligar e religar o Zap.
- d) Criar um novo Zap com o mesmo gatilho.

Feedback de acerto: correto. Errored steps preserva a ação 1, já concluída, e evita duplicá-la.
Feedback de erro: Entire Zap refaria a ação 1 e criaria registros duplicados; religar o Zap não reprocessa execuções antigas; um segundo Zap com o mesmo gatilho dispararia em dobro.

---

# Módulo 5 — Síntese e Aplicação Integrada

> Pré-requisito: os quatro módulos anteriores; o foco passa à integração de mapeamento, estrutura, custo, operação e proteção de dados num único desenho.

## Descrição

- **Objetivos da Aula:** retomar o ciclo completo de uma automação confiável e o checklist anterior à publicação; aplicar as competências do curso a um cenário integrador.
- **Habilidades Esperadas:** ao concluir, o participante toma e justifica sozinho as decisões de desenho de um Zap para um processo novo: gatilho, regras de decisão, plano, prevenção de duplicidade e cuidados de LGPD.

## Conteúdo

### O ciclo completo e o checklist antes de publicar

- **📸 Sugestão de Prints:** não se aplica; recomenda-se diagrama circular com as onze etapas do ciclo.

Uma automação confiável resulta de um ciclo: mapear o processo; escolher aplicativos e eventos; conectar contas de teste; testar o gatilho; mapear campos; filtrar e transformar; testar cada ação em destino de teste; publicar; monitorar; corrigir e reprocessar; documentar. Antes de cada publicação, recomenda-se conferir: nome claro no padrão "[Área] Gatilho → Resultado"; evento de gatilho correto (novo ou atualizado); campos obrigatórios mapeados, sem texto fixo de teste; filtro que descarte testes; dados formatados para o destino; ação idempotente ou marcação de "processado"; ausência de laço; responsável definido; dados pessoais minimizados; versão nomeada e nota explicativa.

Os casos premiados pelo Zapier em 2026 confirmam o princípio. A Mercari, de comércio eletrônico, classifica e encaminha tickets automaticamente e envia a pessoas os casos de baixa confiança; o pequeno negócio Vetano testa cada automação nova com um e-mail ao fundador e desliga, em vez de apagar, os Zaps antigos. Cumpre registrar que os números desses casos são declarados pelas próprias empresas e pelo Zapier, e que não foi localizado caso oficial brasileiro.

### Verificação Formativa

- **📸 Sugestão de Prints:** não se aplica; atividade em bloco de pergunta do curso.

Tempo estimado: 4 min. Múltipla escolha.

Enunciado: em que momento do ciclo deve ocorrer o teste de cada ação em destino de teste?

- a) Depois da publicação, observando o histórico.
- b) Antes da publicação, depois de mapear e transformar os campos. **(correta)**
- c) Antes de mapear o processo.
- d) Apenas quando surgir um erro.

Feedback de acerto: correto. Testar antes de publicar, com dado fictício, evita que um erro de mapeamento atinja pessoas reais.
Feedback de erro: reveja o ciclo. O monitoramento após a publicação complementa, mas não substitui, o teste prévio.

### Atividade Integradora

- **📸 Sugestão de Prints:** não se aplica; cenário com quatro decisões em blocos de pergunta do curso.

Tempo estimado: 8 min. Cenário com quatro decisões.

Cenário: uma escola de idiomas recebe inscrições por formulário. Deseja registrar em planilha apenas quem autorizou contato, avisar imediatamente a secretaria quando o interesse for "aula experimental" e enviar os demais para uma lista de acompanhamento. Espera 200 inscrições por mês, das quais 150 com autorização. A secretária responsável já recebeu a mesma inscrição duas vezes de pessoas que clicaram duas vezes no botão de envio.

**Decisão 1 — Como tratar a autorização de contato?**

- a) Registrar todos e apagar depois os sem autorização.
- b) Usar Filter logo após o gatilho, seguindo só se a autorização for "Sim". **(correta)**
- c) Usar Delay para aguardar a autorização.

Feedback: o filtro impede que dados sem base para tratamento entrem na planilha e não consome tarefa. Registrar para apagar depois trata dado pessoal sem necessidade.

**Decisão 2 — Como separar "aula experimental" dos demais?**

- a) Paths como último passo, com um ramo para "aula experimental" e um ramo Fallback para os demais. **(correta)**
- b) Dois Zaps com o mesmo gatilho.
- c) Um Formatter.

Feedback: Paths implementa a decisão no mesmo Zap. Dois Zaps com o mesmo gatilho disparariam ambos e dobrariam o risco de duplicidade; Formatter transforma dados, mas não decide caminhos.

**Decisão 3 — Qual plano mínimo comporta o Zap, com planilha e aviso como ações?**

- a) Free.
- b) Pro de 750 tarefas. **(correta)**
- c) Enterprise.

Feedback: são cerca de 300 tarefas por mês (150 × 2) e o Zap usa Filter e Paths, que o Free não oferece. O Pro de 750 tarefas atende com folga.

**Decisão 4 — Como evitar a inscrição duplicada?**

- a) Usar reprocessamento do Zap inteiro.
- b) Substituir a criação de linha por "buscar pelo e-mail e criar só se não existir". **(correta)**
- c) Pedir aos alunos que não cliquem duas vezes.

Feedback: a busca torna a ação idempotente. O reprocessamento do Zap inteiro, ao contrário, é uma das causas de duplicidade; orientação ao usuário não garante o resultado.

Feedback final: a combinação de filtro de autorização, caminhos, plano dimensionado pelo consumo de tarefas e ação idempotente corresponde ao desenho de uma automação confiável. Para concluir o desenho, restaria definir a responsável pelos alertas de erro e responder às seis perguntas de LGPD do Módulo 4.

---

# Encerramento

Cumpriu-se a finalidade de apresentar o ciclo de uma automação no-code confiável no Zapier: do mapeamento do processo à estrutura do Zap, das regras de decisão ao custo, da publicação à operação e à proteção dos dados. Recomenda-se exercitar regularmente o mapeamento de processos reais da própria área e o cálculo de tarefas antes de construir qualquer Zap, aplicando o checklist anterior à publicação.

Como aprofundamento, indica-se a trilha Hands-on deste curso, na qual a automação de captação de contatos é construída, quebrada e recuperada de fato. Para fluxos de alto volume ou com exigência de hospedagem própria, recomenda-se o estudo do n8n; para o uso de agentes que decidem de forma autônoma, o curso de Agentes de IA.

> **Síntese:** automatizar é simples; automatizar de forma confiável exige testar com dado fictício, conhecer o custo e saber o que fazer quando a automação falha.

---

# Glossário

| Termo em inglês | Tradução | Definição |
|---|---|---|
| Zap | Zap | Fluxo automatizado com um gatilho e uma ou mais ações |
| Trigger | Gatilho | Evento que inicia o Zap |
| Action | Ação | O que o Zap faz depois de iniciado |
| Step | Passo | Cada bloco do Zap |
| Zap run | Execução | Cada vez que o Zap roda |
| Task | Tarefa | Ação concluída com sucesso; unidade de cobrança |
| Field mapping | Mapeamento de campos | Ligação entre um dado do gatilho e um campo da ação |
| Sample data | Dado de amostra | Registro existente usado para montar e testar o Zap |
| App connection | Conexão | Autorização salva para o Zapier usar uma conta |
| Polling trigger | Gatilho por consulta | O Zapier pergunta ao aplicativo a intervalos |
| Instant trigger | Gatilho instantâneo | O aplicativo avisa o Zapier na hora |
| Webhook | Webhook | Notificação automática enviada de um sistema a um endereço |
| Deduplication | Deduplicação | Verificação que impede o mesmo registro de disparar o Zap duas vezes |
| Filter / Paths / Formatter | Filtro / Caminhos / Formatador | Ferramentas de condição, ramificação e transformação |
| Delay / Schedule / Looping | Espera / Agenda / Repetição | Ferramentas de tempo e de repetição |
| Draft / Publish / Version | Rascunho / Publicar / Versão | Ciclo de edição de um Zap |
| Zap history | Histórico | Registro de todas as execuções |
| Replay / Autoreplay | Reprocessar / Reprocessamento automático | Executar de novo uma execução com falha |
| On hold / Safely halted | Retida / Parada intencional | Status de execução |
| Zap loop | Laço | Zap que dispara a si mesmo |
| Human in the Loop | Revisão humana | Passo que pausa o Zap para aprovação |

---

# Destino dos achados da auditoria

| Achado (`_processo/02-analise-essentials.md`) | Destino nesta versão |
|---|---|
| Segurança tardia | Conexões, OAuth, menor privilégio e destinos de teste movidos para o Módulo 2 |
| Módulo 4 sobrecarregado | Texto reorganizado em subseções de operação e de proteção; módulo único mantido para respeitar a carga horária |
| Glossário ausente | Exemplo Aplicado do Módulo 1 e anexo Glossário |
| Verificações incompletas | Todas reescritas com alternativas, gabarito e feedbacks de acerto e erro |
| Preços sem data | Nota de atualização no cabeçalho e "consulta em 18/11/2026" na tabela de planos |
| Termos não explicados | OAuth, webhook, deduplicação, laço e idempotência definidos na primeira ocorrência |
| Status sem tradução | Tabela de status no Módulo 4 |
| Prevenção de laço/duplicidade | Subseção "Duplicidade e laço" |
| Make com fonte secundária | Preço omitido; apenas unidade de cobrança; nota explícita |
| LGPD superficial | Subseção "Proteger os dados" com papéis, art. 33, DPO e seis perguntas |
| IA sem fronteira | Subseção "A IA no Zap, com supervisão humana" |
| Síntese rasa | Ciclo, checklist, casos com aviso e atividade integradora de quatro decisões |
| Roadmap: Next Gen Zaps, MCP, SDK, webhooks, governança | Decisão consciente: mantidos fora; citados apenas no mapa de produtos, para não estourar a carga horária nem ensinar recurso em acesso antecipado |
