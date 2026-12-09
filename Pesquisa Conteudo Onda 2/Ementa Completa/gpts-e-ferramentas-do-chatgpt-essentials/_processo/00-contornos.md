# 00 — Contornos do curso GPTs e Ferramentas do ChatGPT

Documento de partida compartilhado pelas duas trilhas.

## Origem do pedido

| Campo | Valor |
|---|---|
| Registro no catálogo | `gpts-e-ferramentas-do-chatgpt-essentials` (par Hands On produzido na mesma rodada, D12) |
| Onda / ranking / score | Onda 2 · ranking 26 · 84 pontos (R7) |
| Tema | Skills e ferramentas |
| Ferramenta | ChatGPT (GPTs, plugins, habilidades, projetos e ferramentas nativas) |
| Competência | Configurar assistentes personalizados e ferramentas |
| Tarefa observável (catálogo) | Criar um GPT com instruções, conhecimento e ações; usar ferramentas nativas. |
| Material-fonte | `conteudo-bruto/gpts-e-ferramentas-do-chatgpt-essentials/ConteudoBruto_gpts-e-ferramentas-do-chatgpt-essentials.txt` (09/12/2026), com 61 artigos da ajuda OpenAI, a página de preços pt-BR, a documentação de plugins e dois estudos de segurança |

## O fato que muda o curso

A OpenAI descontinua os GPTs personalizados em **11/12/2026** (FedRAMP e adiamentos aprovados: 28/02/2027). Contas pessoais (Free, Go, Plus e Pro) **já não criam nem publicam GPTs**. O substituto oficial é o **plugin**: na migração, as instruções viram uma **habilidade**, os arquivos de conhecimento viram **arquivos de referência**, os apps viram apps do plugin, e as **ações (Actions) não migram**. Para trabalho contínuo, a OpenAI indica também o **Projeto**.

Decisão (tomada sem consulta, conforme a regra de trabalho do João): a tarefa observável fica
**"Criar um assistente personalizado com instruções, arquivos de referência e integração (plugin com habilidade, ou Projeto no plano Free); usar ferramentas nativas"**.
O título do catálogo é mantido. O GPT entra como história e como migração, para quem já tem um. A "ação sem código" sai do curso: ela não existe mais para o público. A integração passa a ser feita por um **app do diretório** dentro do plugin.

## Objeto base

**Montar no ChatGPT um assistente personalizado — instruções, arquivos de referência e, quando o plano permite, integração — e usá-lo junto com as ferramentas nativas, testando, protegendo e documentando o resultado.**
O ciclo é **escolher o recipiente (projeto ou plugin) → escrever instruções → anexar referência → testar → proteger → usar ferramentas nativas → repetir**.

Vocabulário (ajuda pt-BR, 09/12/2026):

- **Projeto**: chats, arquivos e instruções num só lugar. As instruções do projeto têm prioridade sobre as instruções personalizadas globais. Disponível em todos os planos.
- **Plugin**: pacote com habilidades, apps, modelos de app e extensões. Fica em `Plugins` na barra lateral.
- **Habilidade (skill)**: instruções reutilizáveis, com exemplos e scripts opcionais. O ChatGPT carrega a habilidade quando o pedido combina com a descrição dela.
- **Criador de plugins** (`@plugin-creator`, "Plugin Creator"): cria plugins pela conversa.
- **App**: conecta o ChatGPT a um serviço externo.
- **GPT personalizado**: versão configurada do ChatGPT (em descontinuação).
- **Ação (Action)**: API externa definida por esquema OpenAPI. Não migra para o plugin.

## Público-alvo

| Trilha | Posição | Antes | Depois | Público |
|---|---|---|---|---|
| T13 — Personalização: skills, GPTs e navegadores | 2 de 10 | Claude Skills - Essentials | Claude Skills - Hands On | Usuários frequentes do ChatGPT |
| J5 — Agentes e assistentes jurídicos | 4 | Claude for Legal - Hands On | Claude Skills - Hands On | Escritórios e departamentos jurídicos |
| R5 — Fluxos, atendimento e transparência | 5 | Automação de fluxos no setor público com N8N - Hands On | Atendimento ao cidadão com assistentes - Hands On | Servidores e gestores públicos |
| F4 — Automação, atendimento e agentes no negócio | 6 | Automação de processos com N8N - Hands On | Atendimento e vendas com assistentes - Hands On | Negócios (atendimento e vendas) |
| C6 — Automação e assistentes de conteúdo | 4 | Zapier - Essentials | Agentes de IA - Essentials | Comunicação e conteúdo |

Consequências de design:

- O aluno não programa. Esquema OpenAPI, servidor MCP e ChatGPT Sites ficam como curiosidade técnica, marcados como opcionais.
- Os exemplos alternam atendimento ao cidadão, escritório, loja e comunicação.
- O material de prática é um só, fictício, que serve aos cinco públicos.

## Pré-requisitos

- Usar o ChatGPT no dia a dia: conversar, anexar arquivos e usar projetos (ChatGPT Chat - Essentials e Hands On).
- Para o Hands-on: o Essentials deste assunto.

## Recursos e planos (página de preços pt-BR, 09/12/2026)

| Recurso | Free | Go | Plus | Pro |
|---|---|---|---|---|
| Projetos | Sim | Sim | Sim | Sim |
| Descobrir e usar plugins | Sim | Sim | Sim | Sim |
| Criar e compartilhar plugins | Não | Sim | Sim | Sim |
| Compartilhar plugins com o espaço de trabalho | Não | Não | Não | Sim |
| Habilidades | Sim* | Sim* | Sim* | Expandido* |
| Tarefas agendadas | Não** | Sim | Sim | Sim |
| Sites | Não | Não | Sim | Sim |
| Pesquisa aprofundada | Limitado | Limitado | Sim | Sim |
| Análise de dados, imagens | Limitado | Sim | Sim | Sim |

\* A ajuda diz que as habilidades estão disponíveis em Business, Enterprise, Healthcare e Edu (contradição registrada).
\*\* A ajuda diz "3 para Free e Go" (contradição registrada).

Preços (sem valores no texto da página; dados da pesquisa de 28/11/2026): Go US$ 8, Plus US$ 20 e Pro a partir de US$ 100 por mês. Em reais (imprensa): Go R$ 39,99 e Plus R$ 99,90.

**Decisão de rota:**

- **Rota Free**: Projeto + ferramentas nativas. Sem plugin e sem tarefa agendada.
- **Rota paga** (Go ou superior): plugin com habilidade pelo Criador de plugins + tarefa agendada.

Todas as oficinas têm as duas rotas.

## Escopo e fronteiras

Dentro do curso:

- Projeto, plugin, habilidade, app (só a ligação dentro do plugin) e instruções.
- Arquivos de referência e teste de comportamento.
- Segurança (vazamento de instruções e arquivos, treinamento, permissões de apps).
- Compartilhamento e a migração de GPTs.
- Ferramentas nativas: busca, pesquisa aprofundada, análise de dados, imagens, blocos de escrita, tarefas agendadas e voz.

Fora do curso (cursos próprios):

- Uso básico do ChatGPT (ChatGPT Chat).
- Servidores MCP e conectores (MCP com ChatGPT).
- Pesquisa aprofundada a fundo (Deep Research).
- Work e agentes (Agentes de IA).
- Claude Skills, que entra só como comparação.
- Atlas (descontinuado).
- API e n8n/Zapier.

## Material de prática (criado para o curso, fictício)

Em `materiais/curso-assistentes/`:

1. `carta-de-servicos-vila-aurora.md`: carta de serviços de um município fictício, com seis serviços, prazos, canais e documentos. Base do assistente de atendimento. Tem gabarito para cinco perguntas: três com resposta no documento e duas sem.
2. `guia-de-estilo-comunicados.md`: guia de estilo fictício, com regras numeradas e termos proibidos. Base da habilidade de revisão.
3. `comunicado-rascunho.md`: comunicado com seis violações do guia, para testar a habilidade. Tem gabarito.
4. `prazos-2027.csv`: doze prazos fictícios do primeiro semestre de 2027. Quatro caem em feriado nacional, conforme a BrasilAPI consultada em 09/12/2026 (08/02, 09/02, 26/03 e 21/04).

## Carga horária alvo

- Essentials: 100–130 min, 4 a 6 módulos de conteúdo + síntese.
- Hands-on: 90–120 min, 4 oficinas + Projeto Final.
