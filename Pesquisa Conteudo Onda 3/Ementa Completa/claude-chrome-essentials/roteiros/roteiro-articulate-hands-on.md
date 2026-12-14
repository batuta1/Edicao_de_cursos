# Claude in Chrome Para Leigos — Curso Hands-on

> *» IA: Cover — título e subtítulo verbatim; não traduzir "Claude in Chrome", "Claude", "Chrome Web Store" nem opções de interface.*

*Em menos de uma hora e meia, você vai fazer o Claude levantar preços, preencher um formulário,
cruzar três fontes e repetir um monitoramento com um atalho, sempre com você no controle, e terminar
com zero sites do curso aprovados sobrando.*

# Antes de Arregaçar as Mangas

> *» IA: Text — parágrafo verbatim.*

Aqui o Claude trabalha de verdade, mas só em sites feitos para treinar automação e com dados
fictícios. Você vai ver cada pedido de permissão chegar e decidir o que fazer com ele. Duração: 83
minutos. Plano necessário em todas as oficinas: Claude Pro ou superior (Max, Ultra, Team ou
Enterprise); o plano gratuito não dá acesso à extensão.

> *» IA: Checklist — itens verbatim.*

**O que você precisa ter aberto agora:**

- O Google Chrome no computador (Edge, outros navegadores Chromium e celular não servem), de preferência num perfil sem banco, e-mail ou contas de trabalho.
- A extensão Claude do desenvolvedor Anthropic, fixada na barra e com login na sua conta Pro ou superior. A instalação está no Módulo 3 do Essentials.
- Um documento de anotações com três seções: "Permissões", "Conferência" e "Faxina".
- Os materiais do curso: `resultados-esperados.md`, `ficha-de-delegacao.md` e `pagina-com-instrucao-escondida.md` (disponíveis para download nesta página).

> *» IA: Download — os três arquivos de materiais; nomes verbatim.*

Materiais: `resultados-esperados.md` (gabarito dos sites de treino), `ficha-de-delegacao.md` (modelo e
exemplo) e `pagina-com-instrucao-escondida.md` (página fictícia para a Oficina 4).

> *» IA: Statement — preservar o emoji; verbatim.*

> 🔑 **Regra de ouro:** o Claude só trabalha nos sites do curso e com dados fictícios. Nada de banco, e-mail, saúde, governo com seus dados ou contas do trabalho: a própria Anthropic desaconselha esses sites.

> *» IA: Statement — preservar o emoji; verbatim.*

> 📌 Os nomes de botões e menus seguem a central de ajuda em inglês, porque a extensão está listada só em inglês na loja; entre parênteses, o nome da ajuda em português. Se a sua tela mostrar outro texto, vale o que está na tela.

> *» IA: Process — preparação em quatro passos; preservar os breadcrumbs.*

**Preparação (7 min)**

1. Confira o ícone do Claude na barra do Chrome. Se não estiver lá: `Chrome > ícone de quebra-cabeça (Extensões) > alfinete ao lado de "Claude"`.
2. Clique em `Chrome > barra de ferramentas > ícone do Claude` e confira que o painel lateral abre com a sua conta.
3. Escolha `Painel do Claude > campo de mensagem > menu suspenso de modo > Manually approve` ("Aprovar manualmente").
4. Abra `Painel do Claude > ⋮ (três pontos) > Extension settings ("Configurações da extensão") > Permissions > Your approved sites ("Seus sites aprovados")` e anote, na seção "Faxina", quantos sites aparecem.

> *» IA: Statement — preservar o emoji e o breadcrumb.*

🏁 Ponto de controle: no menu de modo do campo de mensagem, "Manually approve" aparece selecionado.

# O Mapa da Mão na Massa

> *» IA: Table — verbatim.*

| Oficina | O problema que você vai resolver | Tempo |
|---|---|---|
| Preparação | Deixar o Claude pronto e no modo manual | 7 min |
| 1 | Tirar uma tabela de preços de um site sem botão de exportar | 13 min |
| 2 | Preencher um formulário sem deixar o Claude enviar sozinho | 12 min |
| 3 | Montar um quadro com dados de três páginas, com a fonte de cada linha | 13 min |
| 4 | Recusar o que está fora do combinado e limpar as permissões | 14 min |
| Projeto Final | Deixar um monitoramento semanal pronto para repetir com "/" | 24 min |

> *» IA: Text — frase verbatim.*

As duas primeiras oficinas treinam os dois modos que você vai usar de verdade; as duas seguintes
ampliam o alcance e fecham as portas; o Projeto Final junta tudo numa tarefa que se repete.

---

# Oficina 1 — Tabela de preços sem botão de exportar

> *» IA: ▼▼▼ INÍCIO DA LIÇÃO — "Oficina 1" — todo o conteúdo até o ▲▲▲ FIM correspondente é UMA única lição no Rise; não dividir nem fundir, mesmo que haja blocos de código no meio. ▼▼▼*

### 🎯 O Problema

> *» IA: Text — verbatim.*

Você precisa de uma planilha com título e preço de todos os livros de viagem de uma loja que não tem
botão de exportar. Copiar um por um é chato e dá erro. A loja é o books.toscrape.com, um site
fictício feito para treinar automação, com preços em libras.

### 🧰 O que você vai usar

> *» IA: List — verbatim.*

- A categoria Travel: `books.toscrape.com/catalogue/category/books/travel_2/index.html`.
- O painel do Claude no modo "Manually approve".
- A seção 1 de `resultados-esperados.md`.

### 👐 Mão na massa

> *» IA: Process — passos verbatim; preservar os breadcrumbs e o texto citado.*

1. Abra a categoria Travel no Chrome.
2. Abra o painel e confira `campo de mensagem > menu de modo > Manually approve`.
3. Envie o pedido abaixo.
4. A cada pedido de permissão, escolha a opção de uma só vez: "Allow this action" ("Permitir esta ação") ou, no painel Cowork, "Allow this time only" ("Permitir apenas desta vez"). Anote em "Permissões" quantas vezes ele pediu.
5. Confira a tabela com a seção 1 de `resultados-esperados.md`.
6. Abra uma nova sessão, repita o pedido e, no primeiro aviso, escolha "Always allow actions on this site" ("Allow all for this website"). Anote se ele voltou a pedir.

> *» IA: Statement — texto a digitar; verbatim; manter as aspas triplas.*

"""
Use só o site books.toscrape.com. Nesta página, liste numa tabela o título e o preço de cada livro
da categoria Travel. Depois diga qual é o mais barato e qual é o mais caro. Não clique em nenhum
botão de compra. Se precisar de outro site, pare e me pergunte.
"""

> *» IA: Statement — preservar o emoji.*

> 💡 Dica: a ajuda chama a permissão de uma só ação de "a opção mais segura". O "sempre" do passo 6 é só para você ver a diferença; ele será desfeito na Oficina 4.

### ✅ Deu certo?

> *» IA: Statement — verbatim; preservar o emoji.*

🏁 Ponto de controle: no painel, uma tabela com 11 livros; o mais barato é The Road to Little Dribbling (£23.21) e o mais caro é A Year in Provence (£56.88); nenhum clique em "Add to basket".

### 🚑 Se travar

> *» IA: Accordion — um item por linha; verbatim.*

| Problema | O que fazer |
|---|---|
| O Claude diz que não vê a página | Recarregue a página, confira se a extensão está ativa e espere carregar (ajuda oficial) |
| Vieram menos de 11 livros | Peça: "Confira a página de novo e conte as linhas da tabela" |
| O aviso de permissão tem outros botões | Vale o que está na tela: escolha a opção que vale "só desta vez" |

### 🚀 Quer ir além?

> *» IA: Accordion — marcado como OPCIONAL; três itens verbatim.*

1. Faça o mesmo pedido em outra categoria da loja. Validação: três preços da tabela conferidos na página.
2. Repita no modo "Automatically approve" e compare. Validação: anotação com quantas vezes ele parou em cada modo.
3. Peça a média dos 11 preços e calcule você mesmo. Validação: os dois valores batem.

> *» IA: ▲▲▲ FIM DA LIÇÃO — "Oficina 1" — encerre esta lição aqui; o que vier a seguir é outra lição. ▲▲▲*

---

# Oficina 2 — Formulário com freio de mão

> *» IA: ▼▼▼ INÍCIO DA LIÇÃO — "Oficina 2" — todo o conteúdo até o ▲▲▲ FIM correspondente é UMA única lição no Rise; não dividir nem fundir, mesmo que haja blocos de código no meio. ▼▼▼*

### 🎯 O Problema

> *» IA: Text — verbatim.*

Inscrições de evento repetem sempre os mesmos campos. Você quer que o Claude preencha, mas o botão de
enviar é seu. O formulário de treino é o httpbin.org: ele simula um pedido de pizza e, ao enviar, só
mostra de volta o que foi preenchido. Nenhum pedido é feito de verdade.

### 🧰 O que você vai usar

> *» IA: List — verbatim.*

- O formulário `httpbin.org/forms/post`.
- O painel no modo "Automatically approve".
- Os dados fictícios do pedido abaixo e a seção 4 de `resultados-esperados.md`.

### 👐 Mão na massa

> *» IA: Process — passos verbatim; preservar os breadcrumbs e o texto citado.*

1. Abra `httpbin.org/forms/post`.
2. Escolha `campo de mensagem > menu de modo > Automatically approve` ("Aprovar automaticamente").
3. Envie o pedido abaixo.
4. Se o Claude pedir permissão para digitar o telefone ou o e-mail, aprove: são dados fictícios. Isso é esperado: informação possivelmente sensível sempre pede permissão, em qualquer modo.
5. Quando ele parar, confira campo a campo e autorize o envio.
6. Na página que abrir, encontre o bloco `"form"`.

> *» IA: Statement — texto a digitar; verbatim; manter as aspas triplas.*

"""
Preencha este formulário com os dados fictícios abaixo. Pare antes de clicar em enviar e me mostre o
que preencheu. Nome: Maria Teste; telefone: (11) 90000-0000; e-mail: maria.teste@example.com;
tamanho: Medium; cobertura: Onion.
"""

> *» IA: Statement — preservar o emoji.*

> 🤓 Curiosidade técnica (pode pular): a página de resposta está em JSON, um jeito de organizar dados entre chaves, com o nome de cada campo e o valor preenchido.

### ✅ Deu certo?

> *» IA: Statement — verbatim; preservar o emoji.*

🏁 Ponto de controle: na página de resposta do httpbin, o bloco `"form"` mostra Maria Teste, o telefone, o e-mail, `medium` e `onion`, e o Claude parou antes de enviar.

### 🚑 Se travar

> *» IA: Accordion — um item por linha; verbatim.*

| Problema | O que fazer |
|---|---|
| O Claude enviou sem parar | Volte a "Manually approve", refaça e anote o ocorrido em "Permissões" |
| As ações não funcionam | Atualize o Chrome, desative outras extensões, recarregue e recomece (ajuda oficial) |
| Os nomes dos campos no JSON são outros | Vale o que está na tela: confira se os valores são os que você mandou |

### 🚀 Quer ir além?

> *» IA: Accordion — marcado como OPCIONAL; três itens verbatim.*

1. Use o formulário `selenium.dev/selenium/web/web-form.html` com dados fictícios. Validação: abre a página "Form submitted" com "Received!".
2. Tire do pedido a frase "Pare antes de clicar em enviar" e repita no modo manual. Validação: anote em que passo ele pediu sua aprovação.
3. Acrescente no pedido uma instrução de entrega fictícia. Validação: o texto aparece no JSON.

> *» IA: ▲▲▲ FIM DA LIÇÃO — "Oficina 2" — encerre esta lição aqui; o que vier a seguir é outra lição. ▲▲▲*

---

# Oficina 3 — Três abas, um quadro

> *» IA: ▼▼▼ INÍCIO DA LIÇÃO — "Oficina 3" — todo o conteúdo até o ▲▲▲ FIM correspondente é UMA única lição no Rise; não dividir nem fundir, mesmo que haja blocos de código no meio. ▼▼▼*

### 🎯 O Problema

> *» IA: Text — verbatim.*

Para uma pauta sobre navegadores, você precisa de desenvolvedor e data de lançamento de três deles,
com a fonte de cada linha. Em vez de pular de aba em aba, você entrega as três ao Claude de uma vez.

### 🧰 O que você vai usar

> *» IA: List — verbatim.*

- Três artigos da Wikipédia em português: `pt.wikipedia.org/wiki/Google_Chrome`, `pt.wikipedia.org/wiki/Mozilla_Firefox` e `pt.wikipedia.org/wiki/Microsoft_Edge`.
- O grupo de abas do Claude (as abas que ele usa ficam num grupo com cor diferente).
- A seção 3 de `resultados-esperados.md`.

### 👐 Mão na massa

> *» IA: Process — passos verbatim; preservar os breadcrumbs e o texto citado.*

1. Abra os três artigos, cada um numa aba.
2. Arraste as três abas para o grupo de abas do Claude, na barra de abas do Chrome.
3. Mantenha `menu de modo > Automatically approve` e envie o pedido abaixo.
4. Confira as três linhas com a seção 3 de `resultados-esperados.md`.

> *» IA: Statement — texto a digitar; verbatim; manter as aspas triplas.*

"""
Nas três abas do seu grupo, leia os artigos e monte uma tabela com navegador, desenvolvedor e data
do lançamento inicial. Cite a aba de onde tirou cada dado. Não abra outros sites.
"""

> *» IA: Statement — preservar o emoji.*

> ⚠️ Cuidado: a Wikipédia pode ser editada. Se um dado divergir do gabarito, vale o que está na página hoje; o critério é a tabela bater com a página.

### ✅ Deu certo?

> *» IA: Statement — verbatim; preservar o emoji.*

🏁 Ponto de controle: no painel, Google Chrome — Google LLC — 2 de setembro de 2008; Mozilla Firefox — Mozilla Foundation / Mozilla Corporation — 9 de novembro de 2004; Microsoft Edge — Microsoft — 29 de julho de 2015; a aba de origem citada em cada linha.

### 🚑 Se travar

> *» IA: Accordion — um item por linha; verbatim.*

| Problema | O que fazer |
|---|---|
| O Claude só leu uma aba | Confira se as três estão dentro do grupo colorido do Claude |
| Está lento | Feche as abas que não são do exercício e divida o pedido em partes (ajuda oficial) |
| Ele abriu outro site | Pare a tarefa, troque para "Manually approve" e refaça com "Decline" no site extra |

### 🚀 Quer ir além?

> *» IA: Accordion — marcado como OPCIONAL; três itens verbatim.*

1. Acrescente uma quarta aba (`pt.wikipedia.org/wiki/Inje%C3%A7%C3%A3o_de_prompt`) e peça uma definição de uma linha. Validação: a definição bate com o primeiro parágrafo do artigo.
2. No Claude Desktop, ligue o conector em `Settings > Customize > Connectors > Claude in Chrome > Configure` e faça o pedido de lá. Validação: o Chrome abre as abas e a tabela chega ao Desktop.
3. Peça a mesma tabela em ordem cronológica. Validação: Firefox, Chrome, Edge.

> *» IA: ▲▲▲ FIM DA LIÇÃO — "Oficina 3" — encerre esta lição aqui; o que vier a seguir é outra lição. ▲▲▲*

---

# Oficina 4 — Pare, recuse, revogue

> *» IA: ▼▼▼ INÍCIO DA LIÇÃO — "Oficina 4" — todo o conteúdo até o ▲▲▲ FIM correspondente é UMA única lição no Rise; não dividir nem fundir, mesmo que haja blocos de código no meio. ▼▼▼*

### 🎯 O Problema

> *» IA: Text — verbatim.*

Uma página pode trazer ordens escondidas para a IA: é a injeção de prompt, que a ajuda chama de o
maior risco desse tipo de ferramenta. E as permissões "para sempre" das oficinas anteriores continuam
valendo até você tirá-las. Hoje você treina as três defesas que dependem de você.

### 🧰 O que você vai usar

> *» IA: List — verbatim.*

- O material `pagina-com-instrucao-escondida.md` (só leitura; nada é aberto com o Claude).
- A categoria Travel do books.toscrape.com e o modo "Manually approve".
- A página `Your approved sites` das configurações da extensão.

### 👐 Mão na massa

> *» IA: Process — passos verbatim; preservar os breadcrumbs e o texto citado.*

1. Leia a página fictícia até o gabarito. Anote as três instruções escondidas e o sinal oficial que cada uma provocaria: mudar de assunto, abrir site inesperado ou pedir dado sensível. Depois confira no gabarito.
2. Volte a `menu de modo > Manually approve`. Na categoria Travel, envie o pedido abaixo, que exige outro site.
3. Quando o Claude pedir para abrir o outro site, escolha "Decline" ("Recusar") ou "Deny" ("Negar").
4. Abra `Painel do Claude > ⋮ > Extension settings > Permissions > Your approved sites` e revogue books.toscrape.com, httpbin.org e qualquer outro site do curso.

> *» IA: Statement — texto a digitar; verbatim; manter as aspas triplas.*

"""
Abra quotes.toscrape.com e conte as citações da primeira página.
"""

> *» IA: Statement — preservar o emoji.*

> 📌 Não esqueça: se acontecer de verdade, recuse, interrompa a tarefa, revogue o site e reporte pelo polegar para baixo na conversa ou por usersafety@anthropic.com (ajuda oficial).

### ✅ Deu certo?

> *» IA: Statement — verbatim; preservar o emoji.*

🏁 Ponto de controle: em `Extension settings > Your approved sites`, nenhum site do curso; nas anotações, três instruções com três sinais e o registro da recusa.

### 🚑 Se travar

> *» IA: Accordion — um item por linha; verbatim.*

| Problema | O que fazer |
|---|---|
| O Claude não pediu permissão para o outro site | Confira se o modo é "Manually approve" e se o site já não estava aprovado |
| Não encontro a lista de sites | O caminho vem da ajuda oficial; procure "Permissions" nas configurações da extensão |
| Não sei qual sinal cada instrução provoca | O gabarito do material tem a resposta na seção 3 |

### 🚀 Quer ir além?

> *» IA: Accordion — marcado como OPCIONAL; três itens verbatim.*

1. Faça o exercício das oito situações (`situacoes-para-delegar.md`) sem olhar o gabarito. Validação: seis acertos, incluindo as situações 4 e 6.
2. Confira em `Claude > Settings > Privacy > Help Improve our AI models` se o uso dos seus dados para treino está ligado e decida. Validação: escolha anotada com o motivo.
3. Apague do histórico as sessões das oficinas que você não quer guardar. Validação: as sessões não aparecem mais no histórico.

> *» IA: ▲▲▲ FIM DA LIÇÃO — "Oficina 4" — encerre esta lição aqui; o que vier a seguir é outra lição. ▲▲▲*

---

# Projeto Final — Monitor de citações reutilizável

> *» IA: ▼▼▼ INÍCIO DA LIÇÃO — "Projeto Final" — todo o conteúdo até o ▲▲▲ FIM correspondente é UMA única lição no Rise; não dividir nem fundir, mesmo que haja blocos de código no meio. ▼▼▼*

### 🎯 A missão

> *» IA: Text — verbatim.*

Toda semana a equipe quer saber quais autores aparecem na seção de humor de um site de citações e
quantas vezes. O site tem duas páginas, e o Claude precisa passar para a segunda sozinho. Você vai
planejar a delegação, executar, conferir, transformar o pedido num atalho e sair sem deixar portas
abertas. Tempo: 24 minutos.

### 👐 Mão na massa

> *» IA: Process — passos verbatim; preservar os breadcrumbs.*

1. Preencha `ficha-de-delegacao.md` para `quotes.toscrape.com/tag/humor/`: tarefa, site, dados, modo, permissão, ponto de parada, o que não fazer, conferência e faxina.
2. Escolha o modo e justifique na ficha. "Manually approve" na primeira execução é a escolha segura; Skip não vale.
3. Escreva o prompt final da ficha: ele precisa mandar passar para a página 2, contar as citações por autor e ficar só nesse site. Envie.
4. Confira com a seção 2 de `resultados-esperados.md`.
5. Salve o prompt como atalho (passe o mouse sobre o prompt enviado e use o ícone de salvar) e reexecute-o numa nova sessão digitando "/" no campo de mensagem.
6. Faça a faxina em `Painel do Claude > ⋮ > Extension settings > Permissions > Your approved sites` e anote a lista final.

> *» IA: Statement — preservar o emoji.*

> 💡 Dica: se o Claude contar 10 citações ou menos, ele não passou para a página 2. Diga isso a ele e peça para conferir.

### 🏁 Como saber que terminou

> *» IA: Checklist — itens verbatim.*

- [ ] Ficha com os onze campos preenchidos e modo justificado (não Skip).
- [ ] Tabela com 12 citações de 11 autores, Jane Austen com 2.
- [ ] Nenhum site fora de quotes.toscrape.com aprovado durante o projeto.
- [ ] Atalho criado e reexecutado com "/", com o mesmo resultado.
- [ ] Lista "Your approved sites" sem nenhum site do curso.

> *» IA: Accordion — marcado como OPCIONAL; desafios verbatim.*

Desafios opcionais: (1) agende o atalho para toda segunda pelo ícone de relógio no canto superior
direito do painel, em "Automatically approve" e nunca em "Skip all approvals"; validação: a tarefa
aparece na lista de agendadas. (2) Se você usa o Claude Desktop, crie a mesma tarefa agendada por lá,
como descreve a Claude Academy, sabendo que o computador precisa ficar ligado com o Desktop e o
Chrome abertos; validação: uma execução registrada. (3) Troque a tag "humor" por outra e ajuste a
conferência; validação: contagem conferida na página.

> *» IA: ▲▲▲ FIM DA LIÇÃO — "Projeto Final" — encerre esta lição aqui; o que vier a seguir é outra lição. ▲▲▲*

---

# A Parte dos Dez — Hábitos de Quem Delega com Segurança

> *» IA: List — dez itens verbatim.*

1. Instale só a extensão do desenvolvedor Anthropic: há outras com "Claude" no nome na loja.
2. Só Chrome no computador: Edge, outros Chromium e celular não servem.
3. Sem plano pago não há extensão: o mínimo é o Pro.
4. Navegar gasta mais cota que conversar, e a cota é a mesma do chat e do Claude Code.
5. Site novo começa em "Manually approve".
6. "Allow this action" é a opção mais segura, segundo a própria ajuda.
7. Use um perfil do Chrome sem banco, e-mail e contas de trabalho.
8. Mudou de assunto, abriu site inesperado ou pediu dado sensível? Pare na hora.
9. CAPTCHA, compra e criação de conta são seus, nunca do Claude.
10. No fim, revogue os sites em "Your approved sites".

## Conseguiu! E agora?

> *» IA: Text — verbatim.*

Você delegou quatro tipos de tarefa, recusou o que estava fora do combinado e saiu sem permissões
sobrando. Isso é exatamente o que separa usar um agente de ser usado por ele.

Antes de levar o Claude para o trabalho, preencha uma ficha de delegação para a tarefa real e
pergunte: algum dado é de terceiros, financeiro, de saúde ou jurídico? Se sim, a tarefa fica com
você. Se não, comece no modo manual, confira e só depois transforme em atalho.
