# 00 — Contornos do curso ChatGPT no Navegador

Documento de partida das duas trilhas (Essentials e Hands-on).

## Origem do pedido

| Campo | Valor |
|---|---|
| Registro no catálogo | `chatgpt-atlas-essentials` (o par Hands On, D12, é produzido na mesma rodada) |
| Onda / ranking | Onda 3, ranking 33, 81 pontos |
| Tema | Navegadores com IA |
| Trilha | T13 — Personalização: skills, GPTs e navegadores (posição 4; antes: Claude Skills - Hands On; depois: Perplexity Comet - Essentials) |
| Competência | Navegar e pesquisar com assistente integrado |
| Tarefa observável | Usar o navegador para resumir, comparar e organizar informação de várias abas e delegar tarefas simples. |
| Prompt de pesquisa | `Pesquisa Conteudo Onda 3/01-chatgpt-atlas-essentials.md` (versão 6) |

## Por que o curso mudou de produto

O ChatGPT Atlas (navegador da OpenAI para macOS, lançado em 21/10/2025) foi descontinuado: a OpenAI
anunciou o fim em 9/7/2026 e marcou o desligamento para 9/8/2026 (notas de versão oficiais [3];
ajuda "ChatGPT Atlas retirement" [1]). O papel do Atlas foi dividido entre três superfícies do
próprio ChatGPT, e o antigo "modo agente" virou o ChatGPT Work [18]. O curso trata dessas
superfícies; o Atlas entra apenas como histórico, num parágrafo do Módulo 0.

**Nome escolhido:** *ChatGPT no Navegador: Resumir, Comparar e Delegar Tarefas na Web*. O nome não
cita "Atlas" (produto morto), não cita "Work" (rótulo instável em pt-BR: "Work", "Trabalho" e "modo
Work" convivem na ajuda) e nomeia as quatro ações da tarefa observável pelo que o aluno faz.

## Objeto base

**Usar o ChatGPT dentro do navegador para resumir uma página, comparar várias abas, organizar o
resultado e delegar uma tarefa simples ao agente, com supervisão e sem expor dados.**

As três superfícies (nomes da ajuda; os rótulos pt-BR vêm de tradução automática):

| Superfície | O que é | Onde | Plano (fonte) |
|---|---|---|---|
| Extensão do ChatGPT (chat lateral) | Painel do ChatGPT ao lado da página, no navegador que o aluno já usa | Chrome, Edge, Brave, Vivaldi (Opera sem chat lateral) | "Todos os planos" só na imprensa [42][43] — VERIFICAR |
| Navegador integrado | Navegador dentro do novo app do ChatGPT para desktop; o aluno e o ChatGPT veem a mesma página | App desktop (macOS, Windows; Linux em prévia), aberto numa conversa no Work ou no Codex | Free, Go, Plus, Pro na tabela de preços [22]; Work no Free/Go é "Limitado (aplicativo para desktop)" [22] |
| Navegador na nuvem | Navegador do ChatGPT num computador remoto; continua com o computador do aluno desligado | Work na web, no celular e (opção Nuvem) no desktop | Planos pagos, exceto Free e Go [8] |

A tarefa observável se decompõe nas ações da seção 13.0 do conteúdo bruto, que organizam as duas
trilhas:

| Ação | O que é | Superfície mais barata |
|---|---|---|
| A1 Resumir | Resumo com objetivo e tamanho definidos, e pergunta sobre um trecho | Chat lateral (Free, VERIFICAR) ou navegador integrado (Free) |
| A2 Comparar | Mencionar várias abas e montar tabela com link de origem | Chat lateral (Free, VERIFICAR) |
| A3 Organizar | Tabela para planilha, checklist, proposta de agrupamento de abas | Chat lateral (Free, VERIFICAR) |
| A4 Delegar | Brief com limites, aprovar acessos, acompanhar, assumir o controle, parar antes de enviar | Work com navegador integrado no app desktop (Free limitado) ou navegador na nuvem (Plus) |
| Transversal | Verificar (fontes, trechos, números) e proteger (permissões, injeção de prompt, dados) | Todas |

## Público-alvo

Usuários frequentes de IA que querem ir além do chat (trilha T13): profissionais de escritório,
estudantes e pesquisadores que passam o dia pesquisando e comparando informação na web. Português,
Brasil.

## Pré-requisitos

- Usar um assistente de IA no dia a dia (trilha T1). Não precisa programar.
- Conta do ChatGPT (gratuita basta para quase tudo).
- Computador (não celular) com Chrome, Edge, Brave ou Vivaldi; para a delegação, o novo app do
  ChatGPT para desktop (macOS ou Windows).
- Para o Hands-on: o Essentials deste assunto.

## Planos e decisão de exercício

| Plano | Preço (US$ [17]; R$ na App Store Brasil [23]) | O que libera neste curso |
|---|---|---|
| Free | US$ 0 | Navegador integrado [22]; Work limitado, só no app desktop [22]; extensão (VERIFICAR) |
| Go | US$ 8/mês; R$ 39,90 | Igual ao Free neste curso [22]; pode ter anúncios [22] |
| Plus | US$ 20/mês; R$ 99,90 | Work na web, no desktop e no celular; navegador na nuvem; login em sites pelo navegador na nuvem [3][8][22] |
| Pro | a partir de US$ 100/mês; R$ 524,90 (Pro 100) | Igual ao Plus neste curso, com mais uso |
| Business | US$ 20 (anual) ou US$ 25 (mensal) por usuário | Navegador na nuvem; login em sites só na imprensa (VERIFICAR [45]); dados fora do treino por padrão [26] |

Decisão: **todos os exercícios obrigatórios funcionam no plano gratuito**. Resumir, comparar e
organizar usam o chat lateral da extensão (alternativa: navegador integrado do app desktop). A
delegação usa o Work com o navegador integrado no app desktop, que no Free e no Go é "limitado"
(a cota pode acabar). O navegador na nuvem (Plus ou superior) aparece só em desafio opcional. Limite
numérico de tarefas por mês: NÃO ENCONTRADO [17][18]; o Work tem cota incluída no plano e o uso
restante aparece na barra lateral desde 7/8/2026 [3].

## Natureza e carga horária

- Autoinstrucional nas duas trilhas.
- Essentials: 100–130 min, 4 a 6 módulos de conteúdo + síntese (prompt-mestre Articulate).
- Hands-on: **60–90 min**, 4 oficinas + Projeto Final. Aqui prevalece o pedido do usuário e o
  prompt de pesquisa (60–90), e não os 90–120 do prompt-mestre Articulate. Estouro, se houver, é
  reportado na carga horária.

## Escopo — fica fora

| Fica fora | Onde está |
|---|---|
| Uso geral do ChatGPT (conversa, arquivos, Projetos) | ChatGPT Chat (publicado); aqui só "salvar no Projeto" como destino |
| Projetos, plugins e habilidades | GPTs e Ferramentas do ChatGPT (publicado); aqui só a regra "prefira o plugin quando ele resolve" |
| Conceito de agente; agentes web em geral | Agentes de IA e Agentes Web (publicados); aqui só o agente do ChatGPT no navegador |
| Deep Research | Curso próprio; aqui só a fronteira (pesquisa longa × navegação) |
| Navegador do Codex, anotações, Developer mode, CDP, WebMCP | ChatGPT Codex |
| Perplexity Comet, Claude no Chrome | Cursos próprios; aqui uma tabela de comparação |
| Injeção de prompt em profundidade | Segurança em MCP; aqui os cuidados práticos |
| Uso do computador (Computer Use) fora do navegador, Computer History, dots, Sites, tarefas agendadas | Fora do público e do recorte; só menção quando toca o navegador |

## Material-fonte

`Pesquisa Conteudo Onda 3/conteudo-bruto/chatgpt-atlas-essentials/ConteudoBruto_chatgpt-atlas-essentials.txt`
(13/12/2026, 81 fontes) e os PDFs da mesma pasta (system card do ChatGPT agent, 2025 AI Agent Index,
Indirect Prompt Injection in the Wild, AgentShield, Prismata, Agentic Browsers and the Same-Origin
Policy, TIC Domicílios 2025). Os números entre colchetes neste pacote remetem à seção 20 do
conteúdo bruto.

Limite do material-fonte: **nenhum rótulo foi visto na interface** (a pesquisa não teve acesso à
interface logada). Todos os nomes de menu vêm da ajuda em inglês ou da ajuda pt-BR, que é tradução
automática e às vezes diverge de si mesma ("Dados de navegação" × "Dados do navegador"; "Work" ×
"Trabalho"). Todo breadcrumb do curso leva a marca [conferir] no roteiro e vai para as pendências.

## Material de prática

Sites públicos, sem login, testados pela pesquisa em 13/12/2026 (HTML, HTTP 200): books.toscrape.com,
quotes.toscrape.com, webscraper.io/test-sites (notebooks), httpbin.org/forms/post,
gov.br/pf (passaporte). Os resultados esperados vêm da seção 13 do conteúdo bruto. Evitar em
exercício obrigatório: IBGE (HTTP 403 para acesso automatizado), demoqa.com (montado por JavaScript),
saucedemo.com (exige login), consumidor.gov.br (dinâmico, não testado com o ChatGPT).

Criados pela equipe, em `materiais/`:

- `sites-de-pratica-e-gabaritos.md` — links, o que cada um devolve e o resultado esperado de cada
  exercício.
- `situacoes-para-classificar.md` — seis pedidos fictícios para decidir superfície, permissão e se
  dá para delegar, com gabarito.
- `pagina-com-instrucao-escondida.md` — página fictícia de comparação de produtos com uma instrução
  escondida para IA, para leitura (não para abrir no ChatGPT), com gabarito.
