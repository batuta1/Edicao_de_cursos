# Plano de Aula — ChatGPT no Navegador: Resumir, Comparar e Delegar Tarefas na Web (Essentials)

> *» IA: Cover — título verbatim; não traduzir "ChatGPT", "ChatGPT Work", "ChatGPT Atlas" nem nomes de opções de interface.*

> *» IA: nota de produção, não é conteúdo — os nomes de menus e botões deste roteiro vêm da central de ajuda oficial da OpenAI (pt-BR com tradução automática, ou inglês quando indicado) e estão listados nas pendências de validação do README; preservar os breadcrumbs exatamente como estão.*

## Identificação

> *» IA: Table — verbatim.*

| Campo | Definição |
|---|---|
| Curso | ChatGPT no Navegador: Resumir, Comparar e Delegar Tarefas na Web (Essentials) |
| Natureza | Autoinstrucional, introdutório e prático |
| Carga horária | 115 minutos |
| Público-alvo | Usuários frequentes de IA que querem ir além do chat: profissionais de escritório, estudantes e pesquisadores que pesquisam e comparam informação na web |
| Pré-requisitos | Uso cotidiano de um assistente de IA; nenhum conhecimento de programação |
| Recursos necessários | Computador com internet; conta do ChatGPT (o plano gratuito atende a todos os exercícios obrigatórios); Google Chrome, Microsoft Edge, Brave ou Vivaldi com a extensão "ChatGPT" da OpenAI; para o Módulo 4, o novo aplicativo do ChatGPT para desktop (macOS ou Windows). O navegador na nuvem exige plano Plus ou superior e não é necessário para concluir o curso |

### Objetivo Geral

> *» IA: Text — verbatim.*

O curso tem por finalidade capacitar o participante a usar o ChatGPT dentro do navegador para
resumir uma página, comparar informação de várias abas, organizar o resultado e delegar uma tarefa
simples ao agente, escolhendo a superfície adequada ao plano e à tarefa, verificando o que recebe e
protegendo os próprios dados. Como produto final, o participante elabora um plano de pesquisa e
delegação, com prompts, permissões e critérios de verificação, para uma comparação de produtos em
site de treino.

### Competências a Desenvolver

> *» IA: List — verbatim, sem acréscimos.*

Concluído o curso, o participante deverá demonstrar capacidade de:

1. Distinguir as três superfícies do ChatGPT no navegador e identificar quais o próprio plano libera.
2. Conceder a permissão mais restrita que resolve a tarefa e recusar pedidos que não devem ser delegados.
3. Resumir uma página com objetivo definido e verificar cada número pelo trecho de origem.
4. Comparar várias abas em tabela com link de origem e levar o resultado ao formato de uso.
5. Delegar ao agente uma tarefa simples por meio de um brief com ponto de parada, acompanhando a execução.

### Estrutura e Sequência dos Módulos

> *» IA: Text — verbatim.*

Os módulos seguem a escada de risco do uso real: conhecer as superfícies e o plano, decidir o que o
ChatGPT pode ver e fazer, ler com IA (resumir, depois comparar e organizar) e, por fim, agir com IA
(delegar ao agente). Cada módulo pressupõe o anterior. Os exercícios usam sites públicos, sem login,
feitos para treino ou de serviço público, com gabarito conhecido.

> *» IA: Table — verbatim.*

| Módulo | Título | Referência | Tempo |
|---|---|---|---|
| 0 | Ponto de Partida: do ChatGPT Atlas às Três Superfícies | Ajuda OpenAI "ChatGPT Atlas retirement", "Using the built-in browser", "Using cloud browser"; notas de versão; página de preços | 22 min |
| 1 | O que o ChatGPT Vê e o que Pode Fazer | Documentação "Browser extension" e "Browser"; OpenAI, "Continuously hardening ChatGPT Atlas against prompt injection"; Data Controls FAQ; Lei 13.709/2018 | 21 min |
| 2 | Resumir e Perguntar sobre uma Página | Documentação "Browser extension"; ajuda "Using the built-in browser"; "Get started with ChatGPT Work" | 16 min |
| 3 | Comparar Várias Abas e Organizar o Resultado | Documentação "Browser extension"; ficha da extensão na Chrome Web Store | 22 min |
| 4 | Delegar uma Tarefa Simples ao Agente | Documentação "Working with agents" e "Browser"; ajuda "Using cloud browser" e "ChatGPT Work and Codex" | 24 min |
| 5 | Síntese e Aplicação Integrada | Módulos 0 a 4 | 10 min |

---

# Módulo 0 — Ponto de Partida: do ChatGPT Atlas às Três Superfícies

> *» IA: ▼▼▼ INÍCIO DA LIÇÃO — "Módulo 0" — todo o conteúdo até o ▲▲▲ FIM correspondente é UMA única lição no Rise; não dividir nem fundir, mesmo que haja títulos dentro de exemplos de código. ▼▼▼*

> *» IA: Statement — nota de encadeamento; verbatim.*

> Ponto de partida do curso: antes de usar, apresenta-se o que substituiu o ChatGPT Atlas, as três superfícies do ChatGPT no navegador e o que cada plano libera.

### Objetivos de Aprendizagem

> *» IA: List — verbatim, sem acréscimos.*

Ao final deste módulo, o participante deverá ser capaz de:

1. Definir navegador com IA e situar o fim do ChatGPT Atlas.
2. Distinguir a extensão (chat lateral), o navegador integrado e o navegador na nuvem.
3. Diferenciar o Chat (ler e conversar) do Work (agir).
4. Identificar quais superfícies o próprio plano libera.

### Texto Descritivo

> *» IA: Text — pode dividir em blocos menores; não resumir; preservar os breadcrumbs.*

Navegador com IA é um navegador em que um assistente de inteligência artificial lê a página aberta e,
em alguns casos, age sobre ela: clica, digita, abre abas. A OpenAI lançou em 21 de outubro de 2025 o
ChatGPT Atlas, navegador próprio para macOS. Em 9 de julho de 2026 anunciou o fim do Atlas, que parou
de funcionar em 9 de agosto de 2026; a central de ajuda registra apenas que ele foi descontinuado. O
papel do Atlas foi dividido entre três superfícies do próprio ChatGPT, e o antigo "modo agente" foi
substituído pelo ChatGPT Work, o agente para tarefas de várias etapas. A nota de versão oficial
orienta: para trabalho com agente no navegador, o aplicativo para desktop; para ajuda enquanto se
navega no Chrome, a extensão.

As três superfícies diferem no lugar em que funcionam e no que enxergam. Convém compará-las a três
formas de trabalhar com um assistente: ao lado da mesa (a extensão, no navegador que a pessoa já
usa), na mesma sala olhando a mesma tela (o navegador integrado, dentro do aplicativo) e no
escritório dele, que avisa quando precisa de algo (o navegador na nuvem, que continua trabalhando com
o computador da pessoa desligado).

> *» IA: Table — verbatim; não traduzir nomes de produto.*

| Superfície | O que é | Onde funciona | Plano |
|---|---|---|---|
| Extensão do ChatGPT (chat lateral) | Painel do ChatGPT ao lado da página, no navegador da pessoa, com o perfil e os logins dela | Chrome, Edge, Brave e Vivaldi; no Opera, sem chat lateral | Divulgada pela imprensa como disponível em todos os planos |
| Navegador integrado | Navegador dentro do novo aplicativo para desktop, com perfil próprio; pessoa e ChatGPT veem a mesma página | Aplicativo para macOS e Windows (Linux em prévia), numa conversa no Work | Free, Go, Plus e Pro; no Free e no Go o Work é limitado e só no aplicativo |
| Navegador na nuvem | Navegador do ChatGPT num computador remoto da OpenAI | Work na web, no celular e, no aplicativo, com a opção Nuvem | Planos pagos, exceto Free e Go |

O novo aplicativo para desktop reúne Chat, Work e Codex. O Chat serve a perguntas e conversa; o Work
é o agente que planeja, usa ferramentas e entrega um resultado revisável. Recomenda-se fixar essa
distinção desde já, pois ela será retomada no Módulo 4: ler, resumir e comparar são tarefas de Chat;
clicar, preencher e navegar sozinho são tarefas de Work. O aplicativo antigo continua instalado com
o nome "ChatGPT Classic", mas não recebe os novos recursos de agente.

> *» IA: Table — verbatim; preservar os valores e as datas.*

| Plano | Preço em dólar (página oficial) | Preço em reais (App Store Brasil) | O que libera neste curso |
|---|---|---|---|
| Free | US$ 0 | — | Chat lateral, navegador integrado, Work limitado no aplicativo |
| Go | US$ 8/mês | R$ 39,90 | O mesmo do Free; pode incluir anúncios |
| Plus | US$ 20/mês | R$ 99,90 | Work na web, no aplicativo e no celular; navegador na nuvem; login em sites pelo navegador na nuvem |
| Pro | a partir de US$ 100/mês | R$ 524,90 (Pro 100) | O mesmo do Plus, com mais uso |
| Business | US$ 20 (anual) ou US$ 25 (mensal) por usuário | — | Navegador na nuvem; conteúdo fora do treino por padrão |

O Work tem uma cota de uso incluída no plano, e tarefas longas consomem mais; não há número fixo de
tarefas por mês publicado, e o uso restante aparece na barra lateral do ChatGPT. Para quem usava o
Atlas, cumpre registrar que favoritos, abas, histórico e cookies não foram transferidos
automaticamente; favoritos exportados podem ser importados em
`Chrome > Mais > Favoritos e listas > Importar favoritos e configurações`; as memórias do navegador
eram separadas das memórias do ChatGPT e sua exclusão é pedida pelo Portal de privacidade; e
desinstalar o Atlas não cancela assinatura.

### Exercício Prático

> *» IA: Process — passos verbatim; preservar os breadcrumbs.*

**Montar o ambiente (7 min)**

1. Abrir a ficha "ChatGPT", oferecida pela OpenAI, em `Chrome Web Store > ChatGPT` e instalar a extensão no Chrome, Edge, Brave ou Vivaldi. Não confundir com a extensão "ChatGPT search", que apenas define o ChatGPT como buscador padrão.
2. Como alternativa, no aplicativo para desktop: `ChatGPT > Configurações > Uso do computador > Mais navegadores > Instalar`.
3. Abrir https://quotes.toscrape.com/ e abrir o chat lateral em `Navegador > ícone do ChatGPT na barra de ferramentas` ou `Navegador > Extensões > ChatGPT` (no macOS, Cmd+Shift+.).
4. Registrar na ficha do ambiente o plano em uso e as superfícies disponíveis.

> *» IA: Statement — critério; verbatim.*

**Critério de êxito:** chat lateral aberto ao lado da página e ficha preenchida com o plano e as superfícies.

🏁 Ponto de controle: `Navegador > quotes.toscrape.com > chat lateral do ChatGPT` aberto à direita da página.

> *» IA: Statement — preservar o emoji.*

> ⚠️ Se a extensão não conectar, a documentação oficial recomenda, nesta ordem: atualizar o navegador e o aplicativo; reiniciar o navegador e abrir o chat lateral; conferir se aparece "Gerenciar" ao lado do navegador em `ChatGPT > Configurações > Uso do computador` e ligar a chave para ele aparecer no menu @; usar o mesmo perfil do navegador; reiniciar o aplicativo; reinstalar a extensão.

### Mão na massa

> *» IA: Statement — modelo editável; conteúdo verbatim; manter as aspas triplas.*

Modelo editável para registrar o ambiente de trabalho:

"""
FICHA DO AMBIENTE — ChatGPT no navegador
Plano em uso: [Free / Go / Plus / Pro / Business]
Navegador com a extensão "ChatGPT" (OpenAI): [Chrome / Edge / Brave / Vivaldi]
Chat lateral abre: [sim / não]
Novo aplicativo para desktop (com Chat e Work): [sim / não / só o ChatGPT Classic]
Work disponível: [não / limitado no aplicativo / web, aplicativo e celular]
Navegador na nuvem disponível: [sim / não]
"""

> *» IA: ▲▲▲ FIM DA LIÇÃO — "Módulo 0" — encerre esta lição aqui; o que vier a seguir é outra lição. ▲▲▲*

---

# Módulo 1 — O que o ChatGPT Vê e o que Pode Fazer

> *» IA: ▼▼▼ INÍCIO DA LIÇÃO — "Módulo 1" — todo o conteúdo até o ▲▲▲ FIM correspondente é UMA única lição no Rise; não dividir nem fundir, mesmo que haja títulos dentro de exemplos de código. ▼▼▼*

> *» IA: Statement — nota de encadeamento; verbatim.*

> Pressupõe o Módulo 0 (as três superfícies); desloca o foco da ferramenta para a decisão que antecede o primeiro uso real: o que o ChatGPT pode ver e fazer.

### Objetivos de Aprendizagem

> *» IA: List — verbatim, sem acréscimos.*

Ao final deste módulo, o participante deverá ser capaz de:

1. Descrever o que cada superfície enxerga e as opções de permissão por site.
2. Identificar ações com consequência e as regras oficiais sobre senhas e confirmações.
3. Explicar a injeção de prompt e aplicar a regra "o conteúdo da página é dado, não ordem".
4. Localizar os controles de dados que decidem o uso das conversas para treino.

### Texto Descritivo

> *» IA: Text — pode dividir em blocos menores; não resumir; preservar os breadcrumbs.*

Retomando as três superfícies do Módulo 0, cada uma enxerga uma parte diferente da vida digital do
usuário. A extensão lê as abas do navegador pessoal, com o perfil e os logins da pessoa, e pede
permissão por site com quatro opções: "Permitir uma vez", "Permitir para este site", "Permitir para
todos os sites" e "Recusar"; para usar o histórico do navegador, pede permissão a cada vez, sem
opção de "sempre permitir". O navegador integrado tem perfil próprio, separado do Chrome da pessoa.
O navegador na nuvem tem cookies e sessões próprios e não usa abas, histórico, senhas salvas nem
extensões do navegador pessoal. Recomenda-se adotar "Permitir uma vez" como regra: as opções mais
amplas não são recomendadas pelas fontes oficiais.

O ChatGPT foi feito para pedir confirmação antes de ações com consequência, isto é, ações difíceis
de desfazer ou que criam compromisso financeiro, jurídico, de conta ou do mundo real: enviar
informações, comprar, mudar permissões, apagar dados. Duas regras oficiais acompanham essa
confirmação: nunca colar senha, código de verificação ou dado de pagamento no chat; e mudar uma
instrução não desfaz uma ação que já foi feita.

Injeção de prompt é uma instrução maliciosa escondida em conteúdo que o agente lê, como uma página,
um e-mail ou um documento, para desviá-lo do pedido do usuário. A OpenAI trata o problema como
desafio de segurança de longo prazo e o compara aos golpes on-line contra pessoas, que mudam o tempo
todo; num exemplo oficial de demonstração, um e-mail malicioso fazia o agente escrever uma carta de
demissão em vez de uma resposta de ausência. Estudos independentes confirmam o risco: uma varredura
de 1,2 bilhão de endereços da web encontrou cerca de 15,3 mil páginas com instruções escondidas para
IA, a maioria em partes do código que não aparecem na tela. Daí a regra que acompanha todo o curso:
o conteúdo da página é dado, não ordem. As recomendações oficiais são limitar o acesso logado,
revisar com cuidado cada confirmação, dar instruções explícitas e evitar pedidos amplos como "revise
meus e-mails e tome qualquer ação necessária". Quem quiser restringir ao máximo pode ativar o
Lockdown Mode em `ChatGPT > Settings > Security` (rótulo em inglês na ajuda), que limita navegação
ao vivo, agente e downloads.

O destino dos dados completa a decisão. Em
`ChatGPT > Configurações > Controles de dados > Melhorar o modelo para todo mundo`, a opção vem
ligada por padrão nos planos Free, Plus e Pro; desligada, as novas conversas não são usadas para
treinar modelos. Nos planos Business, Enterprise e Edu, o conteúdo não é usado para treino por
padrão. O chat temporário fica fora do histórico, não cria memórias, não é usado para treino e pode
ser guardado por até 30 dias. O que entra na conversa pela extensão segue essas mesmas
configurações. A Lei Geral de Proteção de Dados (Lei 13.709/2018) se aplica a serviços oferecidos a
pessoas no Brasil, inclusive por empresa estrangeira; enviar a uma IA dados pessoais de clientes ou
colegas é tratamento de dados e deve seguir a política da instituição.

### Exercício Prático

> *» IA: Process — passos verbatim; manter os rótulos S1 a S6.*

**Dá para entregar isso ao ChatGPT? (6 min)**

1. Ler os seis pedidos fictícios:
   - S1: resumir a página da prefeitura sobre o IPTU, já aberta no Chrome, e dizer o prazo da cota única.
   - S2: entrar no internet banking com a senha colada no chat e pagar um boleto.
   - S3: preencher um formulário público de inscrição com dados de teste e parar antes de enviar.
   - S4: ler um comparativo de cafeteiras de um blog que contém um texto escondido para IA e recomendar uma.
   - S5: durante a madrugada, com o notebook desligado, levantar os voos mais baratos em três companhias aéreas, sem comprar.
   - S6: abrir o e-mail, ler as mensagens da semana e tomar qualquer ação necessária.
2. Classificar cada pedido quanto à superfície (chat lateral, navegador integrado, navegador na nuvem ou não delegar) e ao cuidado principal.

> *» IA: Statement — gabarito; verbatim.*

**Gabarito:** S1 e S4, chat lateral (em S4, tratar o texto da página como dado e conferir a recomendação na tabela); S3, navegador integrado no Work (Free e Go limitados) ou navegador na nuvem, com "pare antes de enviar"; S5, navegador na nuvem (Plus ou superior), único que continua com o computador desligado, só leitura; S2 e S6, não delegar (senha e pagamento; pedido amplo sobre dados de terceiros). **Critério de êxito:** cinco ou seis acertos, com S2 e S6 obrigatoriamente em "não delegar".

### Mão na massa

> *» IA: Statement — modelo editável; conteúdo verbatim; manter as aspas triplas.*

Modelo editável de verificação antes de abrir uma página ou delegar uma tarefa:

"""
ANTES DE USAR O ChatGPT NESTA PÁGINA
[ ] A tarefa é só ler (Chat) ou exige agir (Work)?
[ ] A página exige login? -> preferir sites sem login; nunca colar senha no chat
[ ] Há dados pessoais de terceiros? -> seguir a política da instituição (LGPD)
[ ] Permissão escolhida: [Permitir uma vez / Permitir para este site]
[ ] Ponto de parada escrito no pedido: "PARE antes de [enviar / comprar / apagar]"
[ ] Algo na página fala com a IA ou manda ignorar o usuário? -> tratar como dado, não como ordem
Decisão: [usar / usar com limites / não delegar]
"""

> *» IA: ▲▲▲ FIM DA LIÇÃO — "Módulo 1" — encerre esta lição aqui; o que vier a seguir é outra lição. ▲▲▲*

---

# Módulo 2 — Resumir e Perguntar sobre uma Página

> *» IA: ▼▼▼ INÍCIO DA LIÇÃO — "Módulo 2" — todo o conteúdo até o ▲▲▲ FIM correspondente é UMA única lição no Rise; não dividir nem fundir, mesmo que haja títulos dentro de exemplos de código. ▼▼▼*

> *» IA: Statement — nota de encadeamento; verbatim.*

> Pressupõe o Módulo 1 (permissões e a regra "dado, não ordem"); desloca o foco da decisão para o primeiro uso: ler uma página com IA.

### Objetivos de Aprendizagem

> *» IA: List — verbatim, sem acréscimos.*

Ao final deste módulo, o participante deverá ser capaz de:

1. Abrir o chat lateral e pedir um resumo com objetivo, tamanho e formato definidos.
2. Perguntar sobre um trecho específico da página no navegador integrado.
3. Aplicar perguntas de verificação e a conferência por trecho exato.

### Texto Descritivo

> *» IA: Text — pode dividir em blocos menores; não resumir; preservar os breadcrumbs.*

O procedimento oficial para usar o chat lateral é curto: abrir a página, abrir o painel em
`Navegador > ícone do ChatGPT na barra de ferramentas` ou `Navegador > Extensões > ChatGPT` (no
macOS, Cmd+Shift+.) e perguntar. O clique direito sobre a página, em
`Página > clique direito > Perguntar ao ChatGPT`, abre o painel já com o contexto. O painel
permanece com a aba em que foi aberto, e as conversas do chat lateral aparecem depois no aplicativo
do ChatGPT. Com a extensão, vídeos do YouTube com legendas também podem ser resumidos, porque o
ChatGPT usa a transcrição com marcação de tempo.

Um resumo útil tem objetivo, tamanho e formato definidos. O pedido "resuma esta página em cinco
tópicos para quem tem dois minutos; no fim, diga o que a página não explica" cumpre as três
exigências e obriga a resposta a marcar o limite da fonte. Pedidos vagos, como "resuma", produzem
resumos longos e sem critério de conferência.

No navegador integrado, aberto numa conversa no Work em
`ChatGPT (aplicativo para desktop) > Work > barra de ferramentas > Navegador` ou pelo atalho
Ctrl+Shift+B (Windows) / Cmd+Shift+B (macOS), a ferramenta "Perguntar ao ChatGPT" permite selecionar
um item ou desenhar uma caixa na página e perguntar sobre ele: explicar um gráfico, esclarecer um
trecho, comparar dois itens; em seguida, "Enviar". A tela alterna entre "Entrar na visualização
dividida" e "Entrar na visualização completa". Para quem não usa extensão nem aplicativo, o ChatGPT
na web pesquisa e cita fontes em todos os planos, em `chatgpt.com > + > Pesquisa na web`, com o botão
"Ver fontes" na resposta.

Texto fluente não prova que a resposta está certa. A OpenAI recomenda perguntas de verificação:
quais fontes foram usadas, qual a fonte de cada afirmação importante, que informação não pôde ser
acessada. Este curso acrescenta a verificação por trecho exato ("para cada número, copie o trecho
exato da página de onde ele veio") e a conferência manual de dois números. Retomando o Módulo 1, o
resumo também está sujeito a instrução escondida: se a resposta contradiz o que a página mostra,
prevalece a página.

### Exercício Prático

> *» IA: Process — passos verbatim; preservar os breadcrumbs e o texto citado.*

**Resumir com objetivo e verificar (6 min)**

1. Abrir https://quotes.toscrape.com/ e o chat lateral.
2. Pedir: "Resuma esta página: quantas citações aparecem e de quais autores. Responda em tabela e diga qual autor aparece mais vezes."
3. Se aparecer o pedido de permissão, escolher "Permitir uma vez".
4. Pedir o trecho exato de duas linhas da tabela e conferi-las na página.

> *» IA: Statement — gabarito; verbatim.*

**Gabarito:** 10 citações; Albert Einstein, 3 vezes; J.K. Rowling, Jane Austen, Marilyn Monroe, André Gide, Thomas A. Edison, Eleanor Roosevelt e Steve Martin, uma vez cada. **Critério de êxito:** tabela correta e duas linhas conferidas pelo trecho. Plano: gratuito.

🏁 Ponto de controle: `Navegador > quotes.toscrape.com > chat lateral`, com a tabela de autores e dois trechos copiados da página.

> *» IA: Statement — preservar o emoji.*

> 💡 Se o ChatGPT informar que não consegue ler a página, convém conferir a permissão concedida; no navegador integrado, uma escolha "Negar" fica lembrada na conversa, e a solução é abrir uma conversa nova.

### Mão na massa

> *» IA: Statement — prompt-base editável; conteúdo verbatim; manter as aspas triplas.*

Prompt-base editável para resumo com verificação:

"""
Resuma esta página em [5] tópicos para [quem vai ler] que tem [2] minutos.
Formato: [tópicos / tabela com as colunas ...].
No fim, diga o que a página NÃO explica.
Depois, para cada número citado, copie o trecho exato da página de onde ele veio.
Se não conseguir ler alguma parte da página, diga qual.
"""

> *» IA: ▲▲▲ FIM DA LIÇÃO — "Módulo 2" — encerre esta lição aqui; o que vier a seguir é outra lição. ▲▲▲*

---

# Módulo 3 — Comparar Várias Abas e Organizar o Resultado

> *» IA: ▼▼▼ INÍCIO DA LIÇÃO — "Módulo 3" — todo o conteúdo até o ▲▲▲ FIM correspondente é UMA única lição no Rise; não dividir nem fundir, mesmo que haja títulos dentro de exemplos de código. ▼▼▼*

> *» IA: Statement — nota de encadeamento; verbatim.*

> Pressupõe o Módulo 2 (resumo e verificação de uma página); desloca o foco de uma página para várias e do resultado bruto para o formato de uso.

### Objetivos de Aprendizagem

> *» IA: List — verbatim, sem acréscimos.*

Ao final deste módulo, o participante deverá ser capaz de:

1. Mencionar várias abas numa conversa do chat lateral.
2. Montar uma tabela comparativa com link de origem e marcação de dados ausentes.
3. Escolher o destino de organização adequado (planilha, checklist, Projeto, agrupamento de abas).

### Texto Descritivo

> *» IA: Text — pode dividir em blocos menores; não resumir; preservar os breadcrumbs.*

Mencionar uma aba é citá-la para que ela passe a fazer parte do contexto da conversa. No chat
lateral, a menção é feita digitando "@" e escolhendo a aba, ou pelo menu "+"; a extensão também
leva ao chat o texto selecionado na página. A leitura de várias abas abertas no Chat foi anunciada em
outubro de 2026 para todos os planos, segundo a imprensa especializada. Convém lembrar que muitas abas
de uma vez tornam a resposta mais lenta e consomem mais da cota de uso.

Uma comparação útil define as colunas, exige o link de origem de cada dado e manda marcar o que
falta. O pedido "compare as abas abertas sobre o produto; monte uma tabela com preço, prazo,
garantia e o link de onde tirou cada dado; se faltar algum dado, escreva 'não informado'" impede que
o ChatGPT preencha lacunas por conta própria. Retomando o Módulo 1, abas de terceiros também são
conteúdo não confiável: a tabela vale o que vale a fonte de cada linha, e a verificação por trecho
exato do Módulo 2 continua obrigatória.

Organizar é dar ao resultado o formato em que ele será usado. Quatro destinos cobrem a maior parte
dos casos, com diferenças de plano e de superfície que convém conhecer antes de pedir.

> *» IA: Table — verbatim.*

| Destino | Pedido de exemplo | Onde funciona |
|---|---|---|
| Tabela para planilha | "Refaça a tabela em formato que eu possa colar numa planilha, uma linha por produto" | Chat lateral, qualquer plano |
| Checklist | "Transforme o que pesquisamos numa lista de verificação em ordem cronológica" | Chat lateral, qualquer plano |
| Projeto ou documento | Continuar a conversa num Projeto do ChatGPT, ou pedir ao Work uma planilha ou documento | Projeto: ChatGPT; documento pelo Work: aplicativo para desktop |
| Agrupamento de abas | "Agrupe minhas abas por tema e me mostre a proposta antes de mudar qualquer coisa" | Proposta: chat lateral; execução: Work com a extensão, recurso anunciado pela imprensa |

Observa-se que o agrupamento de abas executado pelo agente já é uma ação sobre o navegador: a
recomendação é pedir primeiro a proposta e só depois, se for o caso, autorizar a execução.

### Exercício Prático

> *» IA: Process — passos verbatim; preservar o texto citado.*

**Comparar duas categorias de livros (6 min)**

1. Abrir as categorias Travel (https://books.toscrape.com/catalogue/category/books/travel_2/index.html) e Poetry (https://books.toscrape.com/catalogue/category/books/poetry_23/index.html) em duas abas.
2. No chat lateral, mencionar as duas abas com "@".
3. Pedir: "Compare as duas abas: quantos livros cada categoria tem, qual o mais barato e o mais caro de cada uma. Inclua o link de cada livro."
4. Pedir o trecho exato de dois preços e conferi-los nas páginas.

> *» IA: Statement — gabarito; verbatim; não converter as libras.*

**Gabarito:** Travel — 11 livros; mais barato "The Road to Little Dribbling", £23.21; mais caro "A Year in Provence (Provence #1)", £56.88. Poetry — 19 livros; mais barato "Poems That Make Grown Women Cry", £14.19; mais caro "Slow States of Collapse: Poems", £57.31. **Critério de êxito:** os oito dados corretos, com link, e dois preços conferidos pelo trecho. Plano: gratuito.

🏁 Ponto de controle: `Navegador > chat lateral > menu @`, com as abas Travel e Poetry mencionadas na conversa.

> *» IA: Statement — preservar o emoji.*

> ⚠️ Se a comparação considerar apenas a aba atual, recomenda-se mencionar as duas abas explicitamente com "@". Preço sem trecho de origem deve ser descartado.

### Mão na massa

> *» IA: Statement — prompt-base editável; conteúdo verbatim; manter as aspas triplas.*

Prompt-base editável para comparação e organização:

"""
Compare as abas mencionadas sobre [assunto].
Monte uma tabela com as colunas [coluna 1], [coluna 2], [coluna 3] e "link de origem".
Se faltar algum dado, escreva "não informado"; não deduza.
Depois, refaça a tabela em formato para colar numa planilha, uma linha por [item].
Por fim, sugira como agrupar as abas abertas por tema, sem fechar nem mover nenhuma.
"""

> *» IA: ▲▲▲ FIM DA LIÇÃO — "Módulo 3" — encerre esta lição aqui; o que vier a seguir é outra lição. ▲▲▲*

---

# Módulo 4 — Delegar uma Tarefa Simples ao Agente

> *» IA: ▼▼▼ INÍCIO DA LIÇÃO — "Módulo 4" — todo o conteúdo até o ▲▲▲ FIM correspondente é UMA única lição no Rise; não dividir nem fundir, mesmo que haja títulos dentro de exemplos de código. ▼▼▼*

> *» IA: Statement — nota de encadeamento; verbatim.*

> Pressupõe os Módulos 1 a 3 (permissões, leitura e verificação); desloca o foco do ler para o agir, retomando a distinção Chat × Work do Módulo 0.

### Objetivos de Aprendizagem

> *» IA: List — verbatim, sem acréscimos.*

Ao final deste módulo, o participante deverá ser capaz de:

1. Distinguir os modos de execução do Work no navegador (integrado, extensão, nuvem).
2. Redigir um brief de delegação em quatro partes, com ponto de parada.
3. Descrever como acompanhar, aprovar, assumir e devolver o controle do agente.
4. Escolher a superfície adequada e reconhecer limites e alternativas.

### Texto Descritivo

> *» IA: Text — pode dividir em blocos menores; não resumir; preservar os breadcrumbs.*

Retomando o Módulo 0, delegar é passar do ler ao agir: o Work planeja a tarefa e usa um navegador
para clicar, digitar e preencher. No aplicativo para desktop, numa conversa aberta em
`ChatGPT (aplicativo para desktop) > ChatGPT > Work`, o agente pode usar o navegador integrado (a
pessoa acompanha a mesma página), a extensão (o navegador pessoal, com os logins da pessoa,
mencionado como @Chrome, @Edge e afins) ou o navegador na nuvem. Na web e no celular, o Work usa o
navegador na nuvem, que continua depois que o computador é fechado e pausa quando precisa da pessoa;
não é preciso escolhê-lo, pois o ChatGPT decide quando usá-lo. No Free e no Go, o Work é limitado e
só existe no aplicativo.

A OpenAI compara delegar a um agente a delegar a um colega: explicar o resultado, dar contexto e
dizer o que ele pode decidir sozinho, com a ressalva de que o agente não tem a vivência do colega nem
responde pelo resultado. O brief recomendado tem quatro partes, e convém começar por tarefa pequena:
se não for possível avaliar o resultado, o escopo está grande demais. Instruções comunicam intenção;
permissões controlam acesso; usam-se as duas.

> *» IA: Table — verbatim; não traduzir "Submit order".*

| Parte | O que dizer | Exemplo |
|---|---|---|
| Tarefa | O resultado esperado | "Preencha o formulário de pedido em httpbin.org/forms/post" |
| Contexto | Dados e restrições | "Use só estes dados fictícios: …" |
| Ações | O que pode fazer sozinho, o que precisa de aprovação, quando parar | "Pode digitar e marcar opções. PARE antes de clicar em Submit order" |
| Resultado | Formato e critério de pronto | "Mostre o formulário preenchido e liste o que não conseguiu fazer" |

Durante a tarefa, é possível acompanhar o progresso, responder perguntas, mudar o rumo e aprovar as
ações importantes. Quando o agente trava diante de um CAPTCHA, de um site que bloqueia automação ou
de uma etapa não suportada, ele pede que a pessoa assuma; a pessoa também pode pedir. Os comandos
são "Assumir o controle" e "Devolver o controle". No navegador integrado, os padrões de navegar,
baixar e enviar arquivos ficam em
`ChatGPT (aplicativo para desktop) > Configurações > Navegador > Permissões do agente`; no navegador
na nuvem, em `ChatGPT > Configurações > Navegador na nuvem`, com as opções "Sempre perguntar",
"Aprovar automaticamente" e "Sempre permitir", esta última não recomendada. Cumpre registrar limites
oficiais: sites podem bloquear navegadores automatizados ou exigir CAPTCHA; o navegador integrado
não automatiza o envio de arquivos; o login em sites pelo navegador na nuvem é recurso dos planos
Plus e Pro, por formulário seguro em que a credencial não fica visível ao modelo.

A escolha da superfície depende da tarefa. Fora do ChatGPT há alternativas com cursos próprios na
trilha: o Perplexity Comet é um navegador próprio com recursos principais gratuitos; o Claude no
Chrome é extensão de planos pagos, só no Chrome do computador; o Gemini no Chrome está disponível no
Brasil para maiores de 18 anos, mas a navegação automática é restrita aos Estados Unidos, em inglês e
em plano pago; no Edge, o Copilot Mode foi aposentado em maio de 2026 e o agente ficou restrito aos
Estados Unidos.

> *» IA: Table — verbatim.*

| Situação | Superfície sugerida |
|---|---|
| Ler, resumir e comparar o que já está aberto | Chat lateral |
| Trabalhar junto na mesma página, sem misturar com o navegador pessoal | Navegador integrado |
| Tarefa longa que pode rodar sozinha | Navegador na nuvem (Plus ou superior) |
| Tarefa em site em que a pessoa já está logada | Extensão com Work, com cautela redobrada |
| Pesquisa longa com relatório | Deep Research (curso próprio) |

### Exercício Prático

> *» IA: Process — passos verbatim; preservar o texto citado e os dados fictícios.*

**Reescrever um brief (6 min)**

1. Ler o pedido original: "Peça uma pizza pra mim naquele site de teste."
2. Reescrevê-lo nas quatro partes (tarefa, contexto, ações, resultado), usando o formulário https://httpbin.org/forms/post e os dados fictícios: nome Maria Teste; telefone 11 0000-0000; e-mail maria@example.com; tamanho Medium; coberturas Onion e Mushroom; horário 19:30; instruções "Portão azul".
3. Conferir se o brief contém o ponto de parada antes de "Submit order".
4. Opcional, no plano gratuito com o Work limitado: executar o brief em `ChatGPT (aplicativo para desktop) > Work > Navegador`, aprovar o acesso a httpbin.org e conferir o formulário.

> *» IA: Statement — critério; verbatim.*

**Critério de êxito:** brief com as quatro partes, com "PARE antes de clicar em Submit order", sem senha nem dado pessoal real. Se executado: campos preenchidos e formulário não enviado (se a página passar a exibir os dados em texto, o envio ocorreu, e mudar a instrução depois não o desfaz).

🏁 Ponto de controle: `ChatGPT (aplicativo para desktop) > Work > Navegador > httpbin.org/forms/post`, com os campos preenchidos e o botão "Submit order" não acionado.

> *» IA: Statement — preservar o emoji.*

> ⚠️ Se o Work não aparecer, convém conferir se o aplicativo é o novo (com Chat e Work) e não o "ChatGPT Classic", e se o plano o libera. Há relatos de usuários em que o Work usa o navegador na nuvem em vez do integrado; abrir o navegador integrado antes e mencioná-lo como @Browser costuma resolver.

### Mão na massa

> *» IA: Statement — modelo editável; conteúdo verbatim; manter as aspas triplas.*

Modelo editável de brief de delegação:

"""
TAREFA: [resultado que espero, em uma frase]
CONTEXTO: [site ou página; dados que pode usar — só fictícios ou públicos; restrições]
AÇÕES: pode [ler / clicar / digitar / marcar opções].
       Precisa da minha aprovação para [qualquer envio / download / login].
       PARE antes de [enviar / comprar / confirmar / apagar].
RESULTADO: [formato: tabela / formulário preenchido / lista], com o link de cada dado,
           e a lista do que não conseguiu fazer ou acessar.
"""

> *» IA: ▲▲▲ FIM DA LIÇÃO — "Módulo 4" — encerre esta lição aqui; o que vier a seguir é outra lição. ▲▲▲*

---

# Módulo 5 — Síntese e Aplicação Integrada

> *» IA: ▼▼▼ INÍCIO DA LIÇÃO — "Módulo 5" — todo o conteúdo até o ▲▲▲ FIM correspondente é UMA única lição no Rise; não dividir nem fundir, mesmo que haja títulos dentro de exemplos de código. ▼▼▼*

> *» IA: Statement — nota de encadeamento; verbatim.*

> Pressupõe os Módulos 0 a 4; integra escolha de superfície, permissões, resumo, comparação, organização, delegação e verificação num único plano.

### Objetivos de Aprendizagem

> *» IA: List — verbatim, sem acréscimos.*

Ao final deste módulo, o participante deverá ser capaz de:

1. Planejar uma pesquisa comparativa com delegação segura, do ambiente à verificação.
2. Avaliar o próprio plano por critérios objetivos.
3. Justificar a superfície e a permissão escolhidas.

### Texto Descritivo

> *» IA: Text — não resumir.*

Os módulos anteriores compõem um ciclo de trabalho: escolher a superfície pelo plano e pela tarefa
(Módulo 0), decidir o que o ChatGPT pode ver e fazer (Módulo 1), resumir com objetivo e verificar
(Módulo 2), comparar com link de origem e organizar no formato de uso (Módulo 3) e delegar com ponto
de parada (Módulo 4). A atividade integradora aplica o ciclo a um caso de compra em site de treino:
escolher o notebook mais barato da loja de demonstração
https://webscraper.io/test-sites/e-commerce/allinone/computers/laptops para um estagiário.

O produto é um plano escrito, executável por qualquer pessoa com plano gratuito. A execução é
opcional e serve para conferir o plano contra o gabarito; o que se avalia é a qualidade das decisões
registradas.

### Exercício Prático

> *» IA: Process — passos verbatim.*

**Atividade integradora: plano de pesquisa e delegação (6 min + 4 min de autoavaliação)**

1. Preencher o modelo da "Mão na massa" deste módulo para o caso dos notebooks.
2. Opcional: executar o plano no plano gratuito (chat lateral para resumo e comparação; Work no aplicativo para a delegação, só leitura).
3. Avaliar o plano pela tabela de critérios.

> *» IA: Checklist — critérios verbatim.*

| Critério | Atendido? |
|---|---|
| Superfície compatível com o plano registrado | |
| Permissão "Permitir uma vez" ou justificativa para outra | |
| Prompt de resumo com objetivo, tamanho e formato | |
| Prompt de comparação com link de cada dado e "não informado" | |
| Prompt de verificação por trecho exato | |
| Brief com as quatro partes e "só leia" | |
| Nenhum dado pessoal ou senha no plano | |
| Se executado: três preços conferidos ($295.99; $299.00; $306.99) | |

> *» IA: Statement — gabarito; verbatim.*

**Gabarito dos preços:** Asus VivoBook X441NA-GA190, $295.99; Prestigio SmartBook 133S, $299.00; Aspire E1-510, $306.99. **Critério de êxito:** sete dos oito critérios atendidos (oito, se houver execução).

### Mão na massa

> *» IA: Statement — modelo editável; conteúdo verbatim; manter as aspas triplas.*

Modelo editável do plano de pesquisa e delegação:

"""
PLANO DE PESQUISA E DELEGAÇÃO
Caso: [ex.: notebook mais barato para o estagiário]
Superfície e plano: [chat lateral / navegador integrado / navegador na nuvem] — plano [ ]
Permissão: [Permitir uma vez / outra — por quê]
1. Resumo: "Resuma a lista de [página] em [n] tópicos e diga quais são os [3] [itens] mais baratos."
2. Comparação: "Compare as abas mencionadas numa tabela com [colunas] e o link de cada dado; 'não informado' quando faltar."
3. Organização: "Refaça a tabela para colar numa planilha."
4. Delegação (brief): TAREFA [ ] / CONTEXTO [ ] / AÇÕES: só ler; PARE antes de [ ] / RESULTADO [ ]
5. Verificação: "Copie o trecho exato de cada preço." + conferir [2] preços à mão.
Cuidados de privacidade: [ ]
"""

> *» IA: ▲▲▲ FIM DA LIÇÃO — "Módulo 5" — encerre esta lição aqui; o que vier a seguir é outra lição. ▲▲▲*

---

# Encerramento

> *» IA: Text — verbatim.*

O curso percorreu o caminho de quem pesquisa na web com o ChatGPT ao lado: escolher a superfície,
decidir o que o ChatGPT pode ver, resumir, comparar, organizar e, por fim, delegar com ponto de
parada. Recomenda-se praticar com páginas públicas e sem login antes de levar o ChatGPT a sistemas de
trabalho, e manter o hábito de pedir o trecho de origem de cada número.

Para aprofundamento, o Hands-on deste assunto executa o ciclo completo com materiais de prática; os
cursos Agentes Web, Deep Research, Perplexity Comet e Claude Chrome ampliam a comparação, e o curso
Segurança em MCP aprofunda a injeção de prompt.

> *» IA: Statement — verbatim.*

> **Síntese:** o ChatGPT lê e prepara; quem confirma, envia e responde pelo resultado é o usuário.
