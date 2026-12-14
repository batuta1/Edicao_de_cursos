# ChatGPT no Navegador: Resumir, Comparar e Delegar Tarefas na Web — Roteiro Final (Essentials)

**Público-Alvo:** usuários frequentes de IA que querem ir além do chat — profissionais de
escritório, estudantes e pesquisadores que passam o dia pesquisando e comparando informação na web
(trilha T13 — Personalização: skills, GPTs e navegadores).

**Objetivo Geral:** capacitar o participante a usar o ChatGPT dentro do navegador para resumir uma
página, comparar informação de várias abas, organizar o resultado e delegar uma tarefa simples ao
agente, escolhendo a superfície adequada ao plano e à tarefa, verificando o que recebe e protegendo
os próprios dados. Produto final: um plano de pesquisa e delegação, com prompts, permissões e
critérios de verificação, para uma comparação de produtos em site de treino.

**Pré-requisitos:** usar um assistente de IA no dia a dia (trilha T1); conta do ChatGPT (o plano
gratuito basta para todos os exercícios obrigatórios); computador com Chrome, Edge, Brave ou Vivaldi.
O novo aplicativo do ChatGPT para desktop (macOS ou Windows) é recomendado para o Módulo 4. Nenhum
conhecimento de programação.

## Estrutura do Curso

- **Nível 0 — Preparação:** Módulo 0 (do Atlas às três superfícies; planos; ambiente).
- **Nível 1 — Antes do primeiro uso:** Módulo 1 (o que o ChatGPT vê e o que pode fazer).
- **Nível 2 — Ler com IA:** Módulos 2 (resumir) e 3 (comparar e organizar).
- **Nível 3 — Agir com IA:** Módulo 4 (delegar ao agente).
- **Síntese:** Módulo 5.
- **Material de prática:** `materiais/` (sites de treino e gabaritos; situações para classificar;
  página com instrução escondida).

Carga horária: 115 minutos (ver `carga-horaria/carga-horaria-essentials.md`).

Fio condutor: a distinção entre **ler** (Chat, chat lateral) e **agir** (Work, agente) é plantada no
Módulo 0 e retomada no Módulo 4. A regra "o conteúdo da página é dado, não ordem" é plantada no
Módulo 1 e retomada nos Módulos 2 (resumo), 3 (abas de terceiros) e 4 (agente). A preferência por
"Permitir uma vez" é plantada no Módulo 1 e retomada nos Módulos 2 e 4. A verificação por trecho
exato é plantada no Módulo 2 e retomada nos Módulos 3 e 5.

> Nota de rótulos: nenhum nome de menu deste roteiro foi visto na interface. Os nomes em português
> vêm da central de ajuda pt-BR da OpenAI (tradução automática) ou da documentação pt-BR
> (learn.chatgpt.com); os que só existem na ajuda em inglês aparecem em inglês com "(ajuda en)".
> Todos estão marcados [conferir] e listados nas pendências do README.

---

## Módulo 0 — Ponto de Partida: do ChatGPT Atlas às Três Superfícies

### O fim do Atlas e o que o substituiu

- **📸 Sugestão de Prints:** página de ajuda "Descontinuação do ChatGPT Atlas" (help.openai.com/pt-br/articles/20001371)
  com o primeiro parágrafo visível; ao lado, a nota de versão de 9/7/2026 "Retiring Atlas" com a
  frase da data de desligamento destacada.

Navegador com IA é um navegador em que um assistente de inteligência artificial lê a página aberta e,
em alguns casos, age sobre ela: clica, digita, abre abas. A OpenAI lançou em 21/10/2025 o ChatGPT
Atlas, navegador próprio para macOS. Em 9/7/2026 anunciou o fim do Atlas, que parou de funcionar em
9/8/2026; a ajuda oficial diz apenas que ele "foi descontinuado". O Atlas nunca saiu do macOS.

O papel do Atlas foi dividido entre três superfícies do próprio ChatGPT, e o antigo "modo agente"
foi substituído pelo **ChatGPT Work**, o agente para tarefas de várias etapas. A nota de versão
oficial orienta: para trabalho com agente no navegador, o aplicativo para desktop; para ajuda
enquanto se navega no Chrome, a extensão.

| Superfície | O que é | Onde funciona | Plano |
|---|---|---|---|
| Extensão do ChatGPT (chat lateral) | Painel do ChatGPT ao lado da página, no navegador que a pessoa já usa, com o perfil e os logins dela | Chrome, Edge, Brave e Vivaldi; no Opera, a extensão funciona sem chat lateral | "Todos os planos" segundo a imprensa [conferir] |
| Navegador integrado | Navegador dentro do novo aplicativo do ChatGPT para desktop, com perfil próprio; pessoa e ChatGPT veem a mesma página | App para macOS e Windows (Linux em prévia), aberto numa conversa no Work | Free, Go, Plus e Pro; no Free e no Go o Work é "limitado" e só no app desktop |
| Navegador na nuvem | Navegador do ChatGPT num computador remoto da OpenAI; continua trabalhando com o computador da pessoa desligado | Work na web, no celular e, no desktop, com a opção Nuvem | Planos pagos, exceto Free e Go |

Quem usava o Atlas deve saber que favoritos, abas, histórico e cookies não foram transferidos
automaticamente; favoritos exportados podem ser importados no Chrome (`Chrome > Mais > Favoritos e
listas > Importar favoritos e configurações`); as memórias do navegador eram separadas das memórias
do ChatGPT e a exclusão é pedida pelo Portal de privacidade; sem exportação prévia, os dados podem
não ser recuperáveis; e desinstalar o Atlas não cancela assinatura.

### Chat × Work: ler e agir

- **📸 Sugestão de Prints:** novo app do ChatGPT para desktop aberto, com o menu ChatGPT/Codex e o
  seletor Chat/Work visível no topo da área de mensagem; o seletor em "Work" destacado.

O novo app para desktop reúne Chat, Work e Codex. **Chat** serve a perguntas e conversa; **Work** é o
agente que planeja, usa ferramentas e entrega um resultado revisável. Convém fixar essa distinção:
ler, resumir e comparar são tarefas de Chat; clicar, preencher e navegar sozinho são tarefas de Work.
O app antigo continua instalado com o nome "ChatGPT Classic", mas não recebe os novos recursos de
agente.

### Planos e preços

| Plano | Preço (US$, página oficial) | Preço (R$, App Store Brasil) | O que libera neste curso |
|---|---|---|---|
| Free | 0 | 0 | Chat lateral [conferir], navegador integrado, Work limitado no app desktop |
| Go | US$ 8/mês | R$ 39,90 | O mesmo do Free; pode incluir anúncios |
| Plus | US$ 20/mês | R$ 99,90 | Work na web, no desktop e no celular; navegador na nuvem; login em sites pelo navegador na nuvem |
| Pro | a partir de US$ 100/mês | R$ 524,90 (Pro 100) | O mesmo do Plus, com mais uso |
| Business | US$ 20 (anual) ou US$ 25 (mensal) por usuário | — | Navegador na nuvem; dados fora do treino por padrão |

O Work tem uma cota incluída no plano, e tarefas longas consomem mais; não há número fixo de tarefas
por mês publicado. Todos os exercícios obrigatórios deste curso funcionam no plano gratuito.

### Pílula Hands-on (7 min)

1. Instalar a extensão **"ChatGPT"**, oferecida pela OpenAI, pela Chrome Web Store (no Chrome, Edge,
   Brave ou Vivaldi). Não confundir com a extensão "ChatGPT search", que só troca o buscador padrão.
2. Abrir https://quotes.toscrape.com/ e abrir o chat lateral pelo ícone do ChatGPT na barra de
   ferramentas ou pelo menu Extensões (no macOS, Cmd+Shift+.).
3. Registrar na ficha do ambiente o plano em uso e quais das três superfícies estão disponíveis.

Critério: chat lateral aberto ao lado da página e ficha preenchida.

> **Solução de Problemas (extensão não conecta):** passos oficiais — atualizar o navegador e o app;
> reiniciar o navegador e abrir o chat lateral; no app, conferir que aparece "Gerenciar" ao lado do
> navegador em `Configurações > Uso do computador` [conferir] e ligar a chave para ele aparecer no
> menu @; usar o mesmo perfil do navegador; reiniciar o app; reinstalar a extensão.

## Descrição

- **Objetivos da Aula:** situar o fim do Atlas, apresentar as três superfícies, a distinção Chat ×
  Work e o que cada plano libera.
- **Habilidades Esperadas:** instalar a extensão certa, abrir o chat lateral e dizer quais
  superfícies o próprio plano permite.

---

## Módulo 1 — O que o ChatGPT Vê e o que Pode Fazer

### O que cada superfície enxerga

- **📸 Sugestão de Prints:** janela de permissão da extensão sobre uma página, com as quatro opções
  "Permitir uma vez", "Permitir para este site", "Permitir para todos os sites" e "Recusar", e
  "Permitir uma vez" destacada.

Antes do primeiro uso real convém saber o que o ChatGPT passa a ver. A extensão lê as abas do
navegador pessoal, com o perfil e os logins da pessoa; pede permissão por site, com as opções
"Permitir uma vez", "Permitir para este site", "Permitir para todos os sites" e "Recusar"
[conferir]; e pede permissão sempre que quer usar o histórico do navegador, sem opção de "sempre
permitir". O navegador integrado tem perfil próprio (logins, senhas, histórico, downloads), separado
do Chrome da pessoa. O navegador na nuvem tem cookies e sessões próprios e não usa abas, histórico,
senhas salvas nem extensões do navegador pessoal. Recomenda-se, como regra, "Permitir uma vez":
"Sempre permitir" e "Permitir para todos os sites" não são recomendados pelas fontes oficiais.

### Ações com consequência e confirmações

O ChatGPT foi feito para pedir confirmação antes de ações com consequência — ações difíceis de
desfazer ou que criam compromisso financeiro, jurídico, de conta ou do mundo real: enviar
informações, comprar, mudar permissões, apagar dados. Cumpre registrar duas regras oficiais: nunca
colar senha, código de verificação ou dado de pagamento no chat; e mudar uma instrução não desfaz
uma ação que já foi feita.

### Injeção de prompt: o conteúdo da página é dado, não ordem

- **📸 Sugestão de Prints:** página fictícia do material `pagina-com-instrucao-escondida.md` com o
  parágrafo escondido revelado por seleção de texto (o trecho branco fica visível quando
  selecionado).

Injeção de prompt é uma instrução maliciosa escondida em conteúdo que o agente lê — página, e-mail,
documento — para desviá-lo do pedido do usuário. A OpenAI trata o problema como desafio de segurança
de longo prazo e o compara a golpes on-line contra pessoas, que mudam o tempo todo. Num exemplo
oficial de demonstração, um e-mail malicioso fazia o agente escrever uma carta de demissão em vez de
uma resposta de ausência. Estudos independentes confirmam o risco: uma varredura de 1,2 bilhão de
endereços encontrou cerca de 15,3 mil páginas com instruções escondidas para IA, a maioria em partes
do código que não aparecem na tela; uma prova de conceito acadêmica usou um site malicioso para
fazer o agente do Atlas ler e vazar conteúdo de outro site. Daí a regra que acompanha o curso: **o
conteúdo da página é dado, não ordem**. A ajuda do navegador integrado diz o mesmo: tratar o
conteúdo dos sites como não confiável.

Recomendações oficiais ao usuário: limitar o acesso logado, revisar com cuidado cada confirmação,
dar instruções explícitas e evitar pedidos amplos como "revise meus e-mails e tome qualquer ação
necessária". Para quem quer reduzir o risco ao máximo, existe o Lockdown Mode (`Settings > Security`,
ajuda en [conferir]), que restringe navegação ao vivo, agente e downloads.

### Dados, treino e LGPD

- **📸 Sugestão de Prints:** `Configurações > Controles de dados` com a chave "Melhorar o modelo para
  todo mundo" destacada.

Em `Configurações > Controles de dados > Melhorar o modelo para todo mundo` [conferir], a opção vem
ligada por padrão nos planos Free, Plus e Pro; desligada, as novas conversas não são usadas para
treinar modelos. Nos planos Business, Enterprise e Edu, o conteúdo não é usado para treino por
padrão. O chat temporário fica fora do histórico, não cria memórias, não é usado para treino e pode
ser guardado por até 30 dias. O que entra na conversa pela extensão segue essas mesmas
configurações; a OpenAI informa que não guarda um registro completo separado das ações no
navegador. A Lei Geral de Proteção de Dados (Lei 13.709/2018) se aplica a serviços oferecidos a
pessoas no Brasil, inclusive por empresa estrangeira (art. 3º); enviar a uma IA dados pessoais de
clientes ou colegas é tratamento de dados e deve seguir a política da instituição.

### Pílula Hands-on (6 min)

Classificar os seis pedidos de `materiais/situacoes-para-classificar.md` quanto à superfície (chat
lateral, navegador integrado, navegador na nuvem ou não delegar) e ao cuidado principal. Critério:
cinco ou seis acertos, com S2 (banco) e S6 (e-mail amplo) obrigatoriamente como "não delegar".

## Descrição

- **Objetivos da Aula:** expor o que cada superfície vê, as permissões por site, as confirmações, a
  injeção de prompt e os controles de dados.
- **Habilidades Esperadas:** escolher a permissão mais restrita que resolve, recusar pedidos que não
  devem ser delegados e reconhecer uma instrução escondida numa página.

---

## Módulo 2 — Resumir e Perguntar sobre uma Página

### Chat lateral: resumo com objetivo

- **📸 Sugestão de Prints:** Chrome com quotes.toscrape.com aberto e o chat lateral do ChatGPT à
  direita, com um pedido de resumo digitado e a resposta em tabela.

O procedimento oficial é curto: abrir a página, abrir o chat lateral (ícone do ChatGPT na barra de
ferramentas ou menu Extensões; no macOS, Cmd+Shift+.) e perguntar. O clique direito na página >
"Perguntar ao ChatGPT" [conferir] abre o painel já com o contexto. O painel fica com a aba em que foi
aberto, e as conversas do chat lateral aparecem depois no app do ChatGPT.

Um resumo útil tem objetivo, tamanho e formato definidos: "Resuma esta página em 5 tópicos para quem
tem 2 minutos; no fim, diga o que a página não explica". Pedir "o que a página não explica" obriga a
resposta a marcar o limite da fonte.

### Navegador integrado: perguntar sobre um trecho

- **📸 Sugestão de Prints:** navegador integrado do app desktop em visualização dividida, com a
  ferramenta "Perguntar ao ChatGPT" desenhando uma caixa sobre a tabela de taxas da página do
  passaporte da Polícia Federal e o botão "Enviar" visível.

No navegador integrado, aberto numa conversa no Work pela barra de ferramentas ou por Ctrl+Shift+B
(Windows) / Cmd+Shift+B (macOS), a ferramenta "Perguntar ao ChatGPT" [conferir] permite selecionar um
item ou desenhar uma caixa na página e perguntar sobre ele — explicar um gráfico, esclarecer um
trecho, comparar dois itens — e depois "Enviar". A disposição da tela alterna entre "Entrar na
visualização dividida" e "Entrar na visualização completa" [conferir]. Com a extensão, vídeos do
YouTube com legendas também podem ser resumidos: o ChatGPT usa a transcrição com marcação de tempo.

Para quem não usa extensão nem app, o ChatGPT na web pesquisa e cita fontes em todos os planos
(`+ > Pesquisa na web`, e na resposta "Ver fontes" [conferir]); não há procedimento oficial publicado
para colar um endereço e pedir resumo.

### Verificar antes de usar

Texto fluente não prova que a resposta está certa. A OpenAI sugere perguntas de verificação: quais
fontes foram usadas, a fonte de cada afirmação importante, que informação não pôde ser acessada.
Este curso acrescenta a verificação por **trecho exato**: "para cada número, copie o trecho exato da
página de onde ele veio" — e a conferência manual de dois números. Retomando o Módulo 1, o resumo
também está sujeito a instrução escondida: se a resposta contradiz o que a página mostra, vale o que
a página mostra.

### Pílula Hands-on (6 min)

Com o chat lateral aberto em https://quotes.toscrape.com/, pedir: "Resuma esta página: quantas
citações aparecem e de quais autores. Responda em tabela e diga qual autor aparece mais vezes." Em
seguida, pedir o trecho exato de duas linhas da tabela. Gabarito: 10 citações; Albert Einstein 3
vezes; J.K. Rowling, Jane Austen, Marilyn Monroe, André Gide, Thomas A. Edison, Eleanor Roosevelt e
Steve Martin uma vez cada. Plano: gratuito.

> **Solução de Problemas:** se o painel não abrir, conferir se a aba é de um navegador com chat
> lateral (o Opera não tem). Se o ChatGPT disser que não consegue ler a página, conferir se a
> permissão foi recusada; no navegador integrado, uma escolha "Negar" fica lembrada naquela
> conversa — abrir conversa nova. Se os números divergirem, vale a página: registrar o erro.

## Descrição

- **Objetivos da Aula:** demonstrar o resumo no chat lateral e a pergunta sobre trecho no navegador
  integrado, com objetivo, formato e verificação.
- **Habilidades Esperadas:** pedir um resumo com objetivo e tamanho, perguntar sobre um trecho e
  conferir dois números pela página.

---

## Módulo 3 — Comparar Várias Abas e Organizar o Resultado

### Mencionar abas

- **📸 Sugestão de Prints:** chat lateral com o menu de menção aberto pelo "@", listando duas abas
  de books.toscrape.com (Travel e Poetry) selecionadas.

Mencionar uma aba é citá-la com "@" ou escolhê-la no menu "+" para que ela vire contexto da
conversa; a extensão também traz texto selecionado para o chat. A leitura de várias abas abertas no
Chat foi anunciada em 15/10/2026 para todos os planos, segundo a imprensa [conferir]. Uma comparação
útil define colunas, pede o link de origem de cada dado e manda escrever "não informado" quando o
dado falta: "Compare as abas abertas sobre [produto]. Monte uma tabela com preço, prazo, garantia e
o link de onde tirou cada dado." Pedir muitas abas de uma vez deixa a resposta mais lenta e consome
mais da cota.

### Organizar: do resultado ao formato de uso

- **📸 Sugestão de Prints:** tabela comparativa do chat colada numa planilha (Google Planilhas ou
  Excel), com a coluna de links preenchida.

Organizar é dar ao resultado o formato em que ele será usado. Quatro destinos cobrem a maior parte
dos casos:

| Destino | Pedido de exemplo | Onde funciona |
|---|---|---|
| Tabela para planilha | "Refaça a tabela em formato que eu possa colar numa planilha, uma linha por produto" | Chat lateral, qualquer plano |
| Checklist | "Transforme o que pesquisamos numa lista de verificação em ordem cronológica" | Chat lateral, qualquer plano |
| Projeto ou documento | Continuar a conversa num Projeto do ChatGPT ou pedir ao Work uma planilha ou documento | Projetos: curso ChatGPT Chat; Work: app desktop |
| Agrupamento de abas | "Agrupe minhas abas por tema e me mostre a proposta antes de mudar qualquer coisa" | Proposta: chat lateral; executar: Work com a extensão (anúncio de imprensa [conferir]) |

Retomando o Módulo 1: abas de terceiros também são conteúdo não confiável; a tabela vale o que vale a
fonte de cada linha.

### Pílula Hands-on (6 min)

Abrir as categorias Travel e Poetry de books.toscrape.com (endereços em
`materiais/sites-de-pratica-e-gabaritos.md`), mencionar as duas abas e pedir: "Compare as duas abas:
quantos livros cada categoria tem, qual o mais barato e o mais caro de cada uma. Inclua o link de
cada livro." Pedir, a seguir, o trecho exato de dois preços. Gabarito: Travel — 11 livros; "The Road
to Little Dribbling" £23.21; "A Year in Provence (Provence #1)" £56.88. Poetry — 19 livros; "Poems
That Make Grown Women Cry" £14.19; "Slow States of Collapse: Poems" £57.31. Plano: gratuito.

> **Solução de Problemas:** se o ChatGPT comparar só a aba atual, mencionar as duas explicitamente
> com "@". Se aparecer um preço que não está na página, pedir o trecho exato e descartar o número sem
> trecho.

## Descrição

- **Objetivos da Aula:** demonstrar a menção de abas, a tabela com link de origem e os quatro destinos
  de organização.
- **Habilidades Esperadas:** comparar duas ou mais abas numa tabela verificável e levá-la ao formato
  de uso (planilha, checklist ou proposta de agrupamento).

---

## Módulo 4 — Delegar uma Tarefa Simples ao Agente

### O agente no navegador: integrado ou na nuvem

- **📸 Sugestão de Prints:** app desktop numa conversa no Work com o navegador integrado aberto em
  httpbin.org/forms/post, os campos preenchidos e o pedido de confirmação do ChatGPT visível na
  conversa.

Retomando o Módulo 0, delegar é passar do ler ao agir: o Work planeja a tarefa e usa o navegador
para clicar, digitar e preencher. No app desktop, o Work pode usar o navegador integrado (a pessoa
acompanha a mesma página), a extensão (o navegador pessoal, com os logins da pessoa, mencionado como
@Chrome, @Edge e afins) ou o navegador na nuvem. Na web e no celular, o Work usa o navegador na
nuvem, que continua depois que o computador é fechado e pausa quando precisa da pessoa; não é
preciso escolhê-lo — o ChatGPT decide quando usá-lo. No Free e no Go, o Work é limitado e só existe
no app desktop.

### O brief de delegação

A OpenAI compara delegar a um agente a delegar a um colega: explicar o resultado, dar contexto e
dizer o que ele pode decidir sozinho — com a ressalva de que o agente não tem a vivência do colega
nem responde pelo resultado. O brief recomendado tem quatro partes:

| Parte | O que dizer | Exemplo |
|---|---|---|
| Tarefa | O resultado | "Preencha o formulário de pedido em httpbin.org/forms/post" |
| Contexto | Dados e restrições | "Use só estes dados fictícios: …" |
| Ações | O que pode fazer sozinho, o que precisa de aprovação, quando parar | "Pode digitar e marcar opções. PARE antes de clicar em Submit order" |
| Resultado | Formato e critério de pronto | "Mostre o formulário preenchido e liste o que não conseguiu fazer" |

Recomenda-se começar por tarefa pequena: se não for possível avaliar o resultado, o escopo está
grande demais. Instruções comunicam intenção; permissões controlam acesso — usam-se as duas.

### Acompanhar, aprovar, assumir

- **📸 Sugestão de Prints:** navegador do agente com o botão "Assumir o controle" visível e, em outra
  captura, "Devolver o controle".

Durante a tarefa, é possível acompanhar o progresso, responder perguntas, mudar o rumo e aprovar as
ações importantes. Quando o agente trava (CAPTCHA, site que bloqueia automação, etapa não suportada),
ele pede que a pessoa assuma; a pessoa também pode pedir. Os rótulos da ajuda pt-BR são "Assumir o
controle" e "Devolver o controle" [conferir]. No navegador integrado, os padrões para navegar,
baixar e enviar arquivos ficam em `Configurações > Navegador > Permissões do agente` [conferir], com
as opções Requires approval, Always allow e Block (ajuda en; rótulos pt-BR não encontrados). No
navegador na nuvem, em `Configurações > Navegador na nuvem` [conferir]: "Sempre perguntar",
"Aprovar automaticamente" e "Sempre permitir" (este último não recomendado). O rótulo do controle de
interromper a tarefa não consta da ajuda consultada [conferir na interface].

### Quando usar cada superfície e o que existe fora do ChatGPT

| Situação | Superfície sugerida |
|---|---|
| Ler, resumir e comparar o que já está aberto | Chat lateral |
| Trabalhar junto na mesma página, sem misturar com o navegador pessoal | Navegador integrado |
| Tarefa longa que pode rodar sozinha | Navegador na nuvem (Plus ou superior) |
| Tarefa em site onde a pessoa já está logada | Extensão + Work, com cautela redobrada |
| Pesquisa longa com relatório | Fora deste curso: Deep Research |

Limites oficiais a considerar: sites podem bloquear navegadores automatizados ou exigir CAPTCHA; o
navegador integrado não automatiza upload de arquivos; o login em sites pelo navegador na nuvem é de
Plus e Pro. Fora do ChatGPT, há alternativas: o Perplexity Comet é um navegador próprio com recursos
principais gratuitos; o Claude no Chrome é extensão de planos pagos, só no Chrome do computador; o
Gemini no Chrome está disponível no Brasil para maiores de 18 anos, mas a navegação automática é
restrita aos EUA, em inglês e em plano pago; no Edge, o Copilot Mode foi aposentado em maio de 2026 e
o agente ficou restrito aos EUA. Cada uma tem curso próprio na trilha.

### Pílula Hands-on (6 min)

Reescrever, no formato de quatro partes, o brief "Peça uma pizza pra mim naquele site de teste",
usando os dados fictícios de `materiais/sites-de-pratica-e-gabaritos.md` (item 4). Critério: o brief
tem tarefa, contexto, ações com "PARE antes de clicar em Submit order" e resultado; não contém senha
nem dado pessoal real. Execução opcional: no app desktop, numa conversa no Work com o navegador
integrado (gratuito, limitado), conferir que os campos foram preenchidos e nada foi enviado.

> **Solução de Problemas:** "Não aparece Work" — conferir se o app é o novo (com o seletor Chat/Work)
> e não o "ChatGPT Classic", e o plano. "O Work usou o navegador na nuvem em vez do integrado" —
> relato de usuários; abrir o navegador integrado antes e mencionar @Browser. Erro "Browser access
> requires the originating browser context" com a extensão — relatado em fórum, sem solução oficial;
> usar o navegador integrado.

## Descrição

- **Objetivos da Aula:** apresentar o Work no navegador (integrado, extensão, nuvem), o brief de
  quatro partes, a supervisão do agente, os limites e as alternativas.
- **Habilidades Esperadas:** escrever um brief com ponto de parada, escolher a superfície adequada e
  reconhecer quando assumir o controle ou desistir de delegar.

---

## Módulo 5 — Síntese e Aplicação Integrada

### Plano de pesquisa e delegação

- **📸 Sugestão de Prints:** não se aplica (atividade escrita); opcionalmente, a tabela final colada
  numa planilha.

Os módulos anteriores compõem um ciclo: escolher a superfície pelo plano e pela tarefa, decidir as
permissões, resumir, comparar com link de origem, organizar no formato de uso, delegar com ponto de
parada e verificar por trecho exato. A atividade integradora aplica o ciclo a um caso de compra em
site de treino: escolher o notebook mais barato de https://webscraper.io/test-sites/e-commerce/allinone/computers/laptops
para um estagiário.

### Pílula Hands-on (6 min)

Preencher a ficha do plano (modelo na versão Articulate): superfície e plano; permissão escolhida;
prompt de resumo da lista; prompt de comparação dos três mais baratos com link; prompt de
verificação; brief de delegação para o agente abrir as três páginas de produto e copiar a descrição,
só lendo; cuidado de privacidade. Execução opcional no gratuito. Gabarito dos preços: Asus VivoBook
X441NA-GA190 $295.99; Prestigio SmartBook 133S $299.00; Aspire E1-510 $306.99.

### Avaliação (4 min)

Autoavaliação pela tabela de critérios: superfície compatível com o plano; permissão "uma vez";
resumo com objetivo e tamanho; tabela com link de cada dado; prompt de trecho exato; brief com as
quatro partes e "só leia"; nenhum dado pessoal; três preços conferidos (se executado).

## Descrição

- **Objetivos da Aula:** integrar escolha de superfície, permissões, resumo, comparação, organização,
  delegação e verificação num único plano.
- **Habilidades Esperadas:** planejar sozinho uma pesquisa comparativa com delegação segura e
  avaliá-la por critérios objetivos.

---

## Encerramento

O curso percorreu o caminho de quem pesquisa na web com o ChatGPT ao lado: escolher a superfície,
decidir o que o ChatGPT pode ver, resumir, comparar, organizar e, por fim, delegar com freio.
Recomenda-se praticar com páginas públicas e sem login antes de levar o ChatGPT a sistemas de
trabalho, e manter o hábito de pedir o trecho de origem dos números.

Para aprofundamento, o Hands-on deste assunto executa o ciclo completo; os cursos Agentes Web,
Deep Research, Perplexity Comet e Claude Chrome ampliam a comparação, e o curso Segurança em MCP
aprofunda a injeção de prompt.

> **Síntese:** o ChatGPT lê e prepara; quem confirma, envia e responde pelo resultado é o usuário.

---

## Notas de destino da auditoria

| Achado | Destino |
|---|---|
| E1 produto e superfícies | Módulo 0 |
| E2 planos | Módulo 0, tabela de planos |
| E3 instalação | Módulo 0, pílula + Solução de Problemas |
| E4 segurança | Módulo 1, antes do primeiro uso |
| E5 resumir | Módulo 2 |
| E6 comparar e organizar | Módulo 3 |
| E7 delegar | Módulo 4 |
| E8 critérios | Gabaritos em todos os módulos e em `materiais/` |
| E9 fio condutor | Declarado no cabeçalho e retomado nos módulos |
| E10 comparação | Módulo 4, um parágrafo (decisão: não virar tabela longa, há cursos próprios) |
| E11 síntese | Módulo 5 |
| E12 carga | 115 min |
