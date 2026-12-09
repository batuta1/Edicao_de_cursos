# GPTs e Ferramentas do ChatGPT — Roteiro Final (Essentials)

**Público-Alvo:** usuários frequentes do ChatGPT que querem ir além do chat. O curso integra cinco trilhas:

- T13 — Personalização: skills, GPTs e navegadores
- J5 — Agentes e assistentes jurídicos
- R5 — Fluxos, atendimento e transparência
- F4 — Automação, atendimento e agentes no negócio
- C6 — Automação e assistentes de conteúdo

O participante não programa.

**Objetivo Geral:** capacitar o participante a montar, no ChatGPT, um assistente personalizado com instruções, arquivos de referência e, quando o plano permite, integração. O assistente é um Projeto (plano Free) ou um plugin com habilidade (plano Go ou superior). O curso também ensina a testá-lo, protegê-lo e combiná-lo com as ferramentas nativas.

**Pré-requisitos:** ChatGPT Chat - Essentials e Hands On (conversar, anexar arquivos, usar projetos).

> Nota de atualização (09/12/2026): a OpenAI descontinua os GPTs personalizados em 11/12/2026. Contas pessoais já não criam nem publicam GPTs. O curso mantém o nome do catálogo, mas ensina o que substitui o GPT: Projeto, plugin e habilidade. Nenhum menu foi visto na tela durante a produção; os caminhos vêm da central de ajuda em português, que é traduzida automaticamente.

## Estrutura do Curso

- **Nível 0 — Preparação:** Módulo 0.
- **Nível 1 — Fundamentos:** Módulos 1 (do GPT ao plugin) e 2 (instruções e arquivos de referência).
- **Nível 2 — Uso seguro:** Módulos 3 (segurança e privacidade) e 4 (criar, testar e compartilhar).
- **Nível 3 — Ferramentas:** Módulo 5 (ferramentas nativas).
- **Síntese:** Módulo 6.

Carga horária: 124 minutos (ver `carga-horaria/carga-horaria-essentials.md`).

---

## Módulo 0 — Preparação e Verificação Inicial

### Plano, rota e ambiente

- **📸 Sugestão de Prints:**
  - barra lateral do ChatGPT na web com `Projetos` e `Plugins` destacados;
  - página de preços (chatgpt.com/pt-BR/pricing) rolada até "Compare os recursos dos planos", com as linhas "Crie e compartilhe plugins" e "Projetos" em destaque.

| Recurso (preços pt-BR, 09/12/2026) | Free | Go | Plus | Pro |
|---|---|---|---|---|
| Projetos | Sim | Sim | Sim | Sim |
| Descobrir e usar plugins | Sim | Sim | Sim | Sim |
| Criar e compartilhar plugins | Não | Sim | Sim | Sim |
| Tarefas agendadas | Não | Sim | Sim | Sim |
| Pesquisa aprofundada | Limitado | Limitado | Sim | Sim |
| Análise de dados, imagens | Limitado | Sim | Sim | Sim |

Duas divergências oficiais devem ser declaradas ao aluno:

1. **Habilidades.** A página de preços indica "Habilidades: Sim" no Free, no Go e no Plus. A ajuda limita as habilidades a Business, Enterprise, Healthcare e Edu.
2. **Tarefas agendadas no Free.** A página de preços indica "Não". A ajuda fala em "3 para Free e Go".

Daí as duas rotas:

- **Rota Free:** Projeto + ferramentas nativas.
- **Rota paga (Go ou superior):** plugin com habilidade + tarefa agendada.

Recomenda-se uma conversa de teste e apenas os documentos fictícios do curso. Nenhum dado de cliente ou cidadão deve ser usado.

### Pílula Hands-on (6 min)

Localizar `Projetos` e `Plugins` na barra lateral e anotar o próprio plano e a rota que se aplica.

**Critério:** os dois itens encontrados; plano e rota anotados.

## Descrição

- **Objetivos da Aula:** situar o que cada plano permite e as duas rotas do curso.
- **Habilidades Esperadas:** dizer sozinho, para o próprio plano, quais exercícios pode fazer e em qual rota.

---

## Módulo 1 — Do GPT ao Plugin: o Mapa dos Assistentes Personalizados

### O que mudou em 2026

- **📸 Sugestão de Prints:**
  - página `Plugins` com as abas Populares, Novidades e destaques e os filtros Públicos, Seu espaço de trabalho, Pessoais e Instalados;
  - página de um plugin com o botão `Instalar plugin` e a lista de habilidades e apps.

| Recipiente | O que é | Quem cria | Quando usar |
|---|---|---|---|
| GPT personalizado | Versão do ChatGPT com instruções, conhecimento e recursos | Ninguém em conta pessoal; descontinuado em 11/12/2026 (FedRAMP e adiamentos: 28/02/2027) | Só para migrar o que já existe |
| Projeto | Chats, arquivos e instruções num só lugar; as instruções têm prioridade sobre as globais | Todos os planos | Trabalho contínuo sobre o mesmo tema |
| Plugin | Pacote com habilidades, apps, modelos de app e extensões | Go, Plus, Pro (preços); Business/Enterprise conforme o administrador | Fluxo reutilizável que o ChatGPT chama quando é relevante, ou por `@` |
| Habilidade (skill) | Instruções, exemplos e scripts opcionais carregados quando o pedido combina com a descrição | Dentro do plugin; aba Habilidades em contas elegíveis | Um procedimento repetível ("revisar conforme o guia") |
| App | Conexão com um serviço externo (Google Drive, Slack…) | Instalado do diretório | Quando o assistente precisa de dados de fora |

Linha do tempo:

| Data | Evento |
|---|---|
| Nov/2023 | GPTs |
| Jan/2024 | GPT Store (datas a conferir) |
| 26/10/2026 | Fim da criação de GPTs no Enterprise |
| 11/12/2026 | Descontinuação padrão dos GPTs |
| 28/02/2027 | Descontinuação para FedRAMP e adiamentos aprovados |

**Migração:** `Meus GPTs > Migrar para plugin`.

- As instruções viram uma habilidade.
- Os arquivos de conhecimento viram arquivos de referência.
- Os apps viram apps do plugin.
- **Não** migram: ações personalizadas, o modelo selecionado e as configurações de compartilhamento.
- O plugin nasce privado, e o GPT original fica somente leitura.

Fio condutor plantado aqui: a **descrição** da habilidade é o gatilho. Ela será retomada no Módulo 2 (como escrever) e no Módulo 4 (como testar).

> 🤓 Para comparação: o Google anunciou que os Gems viram "habilidades" a partir de novembro de 2026. A Anthropic publicou o formato de skills como padrão aberto (agentskills.io). Os três fornecedores convergem para o mesmo conceito.

### Pílula Hands-on (6 min)

Classificar oito necessidades em Projeto, Plugin com habilidade ou App:

1. Acompanhar por três meses a redação de um parecer, com os arquivos do caso.
2. Aplicar sempre o mesmo checklist de revisão de comunicados.
3. Ler planilhas que estão no Google Drive.
4. Organizar a campanha de lançamento de um produto.
5. Responder dúvidas com base na Carta de Serviços, para qualquer conversa.
6. Buscar mensagens no Slack.
7. Padronizar a triagem de consultas jurídicas.
8. Planejar a mudança de escritório.

**Gabarito:**

- Projeto: 1, 4 e 8.
- Plugin com habilidade: 2, 5 e 7.
- App: 3 e 6.

## Descrição

- **Objetivos da Aula:** situar a descontinuação dos GPTs e distinguir Projeto, plugin, habilidade e app.
- **Habilidades Esperadas:** escolher sozinho o recipiente certo para uma necessidade nova e explicar o que acontece com um GPT existente.

---

## Módulo 2 — Instruções e Arquivos de Referência

### Como escrever o que o assistente deve fazer

- **📸 Sugestão de Prints:**
  - `Projeto > ••• > Configurações do projeto` com o campo Instruções aberto;
  - editor de um plugin com o campo de descrição da habilidade em destaque.

Boas práticas oficiais (ajuda "Criando e editando GPTs", válidas para habilidades e projetos):

- Estrutura explícita "Quando X acontecer → faça Y", com delimitadores entre seções.
- Instruções positivas e concretas ("Faça X") no lugar de longas listas de proibições.
- Exemplos breves de saída aceitável e inaceitável.
- Títulos e listas para separar prioridades.
- Antes de acrescentar ferramentas, refinar as instruções e acrescentar exemplos.

**Descrição da habilidade:** "Write descriptions around the user goal and the conditions that should trigger the workflow. Keep detailed steps and output requirements in the instruction body." A descrição diz **quando** usar; o corpo diz **como** fazer.

**Arquivos de referência** (o antigo "Conhecimento"):

- Usar para material de referência, não para regras.
- Preferir arquivos claros e centrados em texto.
- Pedir nas instruções que o assistente cite o arquivo.
- Imagens dentro de arquivos podem não ser interpretadas de forma confiável.
- Limite do GPT: até 20 arquivos, de até 512 MB cada.

**Regra de recusa:** toda instrução de atendimento precisa dizer o que fazer quando a resposta não está no documento ("diga que não encontrou e indique o canal").

### Pílula Hands-on (6 min)

Reescrever a instrução "Não seja longo, não invente, não use jargão" no formato positivo, com "Quando X → faça Y" e uma regra de recusa.

**Critério:**

- frases afirmativas;
- uma etapa por linha;
- limite de tamanho mensurável;
- recusa com canal indicado.

## Descrição

- **Objetivos da Aula:** aplicar as boas práticas de instrução e o papel do arquivo de referência.
- **Habilidades Esperadas:** escrever sozinho instruções testáveis e uma descrição de habilidade que acione no momento certo.

---

## Módulo 3 — Segurança e Privacidade antes de Criar

### O que vaza, o que treina, o que conecta

- **📸 Sugestão de Prints:**
  - `Configurações > Controles de dados` com "Melhorar o modelo para todo mundo" em destaque;
  - página de um app com o seletor de permissões aberto.

**Vazamento.** Dois estudos independentes:

- Yu et al., arXiv 2311.11538 (mais de 200 GPTs): extração do prompt de sistema em 97,2% dos casos e vazamento de arquivos em 100%.
- arXiv 2512.00136: mais de 80% de vazamento de prompt e 100% de vazamento de arquivos de conhecimento.

Consequência: **instruções e arquivos de referência de um assistente compartilhado devem ser tratados como públicos.** Não entram dado pessoal (LGPD), segredo de cliente nem senha.

**Treinamento.**

- Free, Go, Plus e Pro: "os dados podem ser usados para treinamento dependendo de você ter optado por não participar". Caminho: `Configurações > Controles de dados > Melhorar o modelo para todo mundo`. O modo voz tem controle separado.
- Business, Enterprise e Edu: não treinam por padrão.

**Apps e permissões.**

- Um plugin "não pode usar um app para acessar conteúdo além das permissões concedidas à conexão desse app".
- Níveis de permissão:
  - Perguntar sempre;
  - Permitir ações de leitura;
  - Permitir ações de baixo risco;
  - Permitir todas as ferramentas ("Essa opção envolve um risco elevado").
- Habilidades enviadas de fora podem conter código: revisar e confiar na fonte.

> ⚠️ Os criadores de GPTs não veem as conversas dos usuários. Isso não impede que o usuário extraia as instruções.

### Pílula Hands-on (6 min)

Verdadeiro ou falso:

1. O criador de um GPT vê minhas conversas com ele.
2. Instalar um plugin dá acesso a arquivos além do que a conexão do app permite.
3. No Free, os dados podem ser usados para treinamento se a opção não for desativada.
4. Pôr o código interno de um sistema nas instruções é seguro porque o usuário não vê a configuração.

**Gabarito:** F, F, V, F.

## Descrição

- **Objetivos da Aula:** expor os riscos de vazamento, treinamento e permissões antes do primeiro assistente.
- **Habilidades Esperadas:** decidir sozinho o que pode entrar nas instruções e nos arquivos, e configurar treinamento e permissões.

---

## Módulo 4 — Criar, Testar e Compartilhar

### Projeto (todas as rotas) e plugin (Go ou superior)

- **📸 Sugestão de Prints:**
  - barra lateral com `Projetos > +` (Novo projeto);
  - conversa iniciada com `@plugin-creator` e o pedido digitado;
  - `Plugins > Pessoais` mostrando o plugin criado;
  - menu `•••` do plugin com `Editar` e `Editar com o ChatGPT`.

**Projeto:**

1. Passar o cursor sobre `Projetos` e selecionar `+`.
2. Dar nome, ícone e cor e selecionar `Criar projeto`.
3. Abrir `••• > Configurações do projeto > Instruções` e escrever as instruções.
4. Anexar os arquivos na área de fontes do projeto.

**Plugin:**

1. Instalar o Plugin Creator pelo diretório. Atalho: `Plugins > Adicionar (+)`.
2. Iniciar uma conversa com `@plugin-creator` e descrever o que se deseja.
3. Conectar os apps solicitados.
4. Testar num chat novo. O ChatGPT usa o plugin sozinho quando é relevante, ou por `@nome`.

**Editar:**

- Editor visual: `Plugins > plugin > ••• > Editar > Salvar e publicar`. Exige o app para desktop na versão 26.1117.10607 ou posterior.
- Pela conversa: `••• > Editar com o ChatGPT`.

**Teste de comportamento** (ajuda de migração): prompts conhecidos e pelo menos um caso difícil. Verificar se o assistente:

- escolhe a habilidade certa;
- usa o material de referência;
- produz o formato pedido;
- tem as integrações necessárias.

No curso, o teste padrão tem cinco perguntas: três com resposta no documento e duas sem.

**Compartilhar:**

- O plugin nasce privado.
- O compartilhamento com o espaço de trabalho (`••• > Compartilhar plugin`) é do Business/Enterprise e do Pro, conforme o administrador.
- Contas pessoais e Pro não compartilham por convite ou link um plugin hospedado no Sites.
- O GPT Store não recebe novos GPTs.

### Solução de Problemas

| Sintoma | Causa provável | O que fazer |
|---|---|---|
| Não aparece a opção de criar plugin | Plano Free ou espaço de trabalho errado | Seguir a rota Projeto; conferir o espaço de trabalho |
| O plugin não é usado sozinho | Descrição genérica | Reescrever a descrição pelo objetivo e pelo gatilho |
| Responde o que não está no arquivo | Falta regra de recusa | Acrescentar "se não estiver no arquivo, diga que não encontrou" |
| `Editar` não aparece | Versão do app ou espaço de trabalho | Atualizar o app para desktop; conferir o espaço |

### Pílula Hands-on (6 min)

Para cada resultado de teste, apontar a correção:

- (a) o assistente inventou o valor da taxa do lixo;
- (b) o plugin não foi acionado em "revise este comunicado";
- (c) a resposta veio sem citar o documento.

**Gabarito:**

- (a) regra de recusa;
- (b) descrição com o gatilho "quando o usuário pedir revisão de comunicado";
- (c) instrução "cite o serviço e a seção".

## Descrição

- **Objetivos da Aula:** demonstrar criação, edição, teste e compartilhamento de Projeto e plugin.
- **Habilidades Esperadas:** montar e testar sozinho um assistente na própria rota e diagnosticar as três falhas mais comuns.

---

## Módulo 5 — Ferramentas Nativas do ChatGPT

### O que o assistente pode usar além do texto

- **📸 Sugestão de Prints:**
  - menu `+` do campo de mensagem aberto, com Pesquisa na web, Pesquisa aprofundada e Adicionar fotos e arquivos;
  - item `Agendadas` na barra lateral.

| Ferramenta | Onde fica | Free |
|---|---|---|
| Busca na web | `+ > Pesquisa na web` ou `@`; `••• > Ver fontes` | Sim (até sem login) |
| Pesquisa aprofundada | `/Deepresearch`, `+ > Pesquisa aprofundada`; plano editável; cota renovada a cada 30 dias | Limitado |
| Análise de dados e arquivos | `+ > Adicionar fotos e arquivos`; blocos de código Python executáveis | Limitado (áudio só em pago) |
| Imagens (ChatGPT Imagens 2.6) | Pedido na conversa; editor com Comentar e Redimensionar | Limitado |
| Blocos de escrita e de código (o antigo Canvas) | Surgem na resposta: Pedir alterações, Abrir editor, Copiar, Baixar | Sim |
| Tarefas agendadas | `Agendadas > Nova tarefa` ou pedido na conversa | Ver Módulo 0 (divergência) |
| Voz (Live) | `Configurações > Voz`; modos avançado e padrão saem em 11/12/2026 | Limitado |

Limites das tarefas agendadas:

- Tarefas ativas: 3 no Free e no Go, 5 no Plus e 15 no Pro.
- Não funcionam com voz nem com GPTs.
- A tarefa criada num projeto não lê os arquivos do projeto.
- O link compartilhado expõe as instruções completas da tarefa.

Fio condutor retomado do Módulo 3: o que se escreve numa tarefa compartilhada é tão público quanto as instruções do assistente.

Combinação típica: busca (fato do dia) → análise de dados (planilha) → bloco de escrita (texto final) → tarefa agendada (repetição).

### Pílula Hands-on (6 min)

Associar a necessidade à ferramenta:

- (a) feriados nacionais de 2027;
- (b) quantos prazos de uma planilha caem em feriado;
- (c) comunicado revisável na própria tela;
- (d) lembrete toda segunda às 9h;
- (e) relatório com 20 fontes citadas.

**Gabarito:** (a) Busca; (b) Análise de dados; (c) Bloco de escrita; (d) Tarefa agendada (rota paga); (e) Pesquisa aprofundada.

## Descrição

- **Objetivos da Aula:** demonstrar onde fica e o que faz cada ferramenta nativa, com os limites do Free.
- **Habilidades Esperadas:** escolher e encadear sozinho as ferramentas certas para uma tarefa.

---

## Módulo 6 — Síntese e Aplicação Integrada

### Ficha do assistente

Atividade integradora (6 min): preencher a ficha de um assistente de atendimento para o próprio contexto, com estes campos:

- recipiente e rota;
- descrição/gatilho;
- instruções (3 regras "Quando X → faça Y" + regra de recusa);
- arquivo de referência (sem dado pessoal);
- 5 perguntas de teste (3 com resposta e 2 sem);
- ferramenta nativa usada;
- configuração de dados e permissões.

Autoavaliação com gabarito comentado (4 min).

| Critério | Atendido? |
|---|---|
| Recipiente coerente com o plano e a necessidade | |
| Descrição diz quando acionar | |
| Instruções positivas, com recusa e canal | |
| Arquivo sem dado pessoal, senha ou segredo | |
| Teste com duas perguntas sem resposta no documento | |
| Pelo menos uma ferramenta nativa justificada | |

## Descrição

- **Objetivos da Aula:** integrar recipiente, instrução, referência, segurança, teste e ferramentas.
- **Habilidades Esperadas:** planejar sozinho um assistente completo antes de criá-lo.

---

## Anexo — Decisões de reformulação

| Achado | Destino |
|---|---|
| E1 premissa obsoleta | Módulos 1 e 4 (Projeto/plugin); nota de atualização |
| E2 ação com YAML | Removida; app no plugin (Módulo 1); esquema OpenAPI, Sites e MCP só no roteiro Articulate como 🤓 |
| E3 mapa de recipientes | Módulo 1 |
| E4 segurança | Módulo 3, antes de criar |
| E5 planos | Módulo 0 |
| E6 gabaritos | Todos os módulos |
| E7 teste de comportamento | Módulo 4 e síntese |
| E8 ferramentas nativas | Módulo 5 |
| E9 compartilhamento | Módulo 4 |
| E10 migração | Módulo 1 |
| E11 Canvas | Módulo 5 |
