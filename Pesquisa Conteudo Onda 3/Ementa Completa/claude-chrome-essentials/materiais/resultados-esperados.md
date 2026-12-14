# Resultados esperados dos sites de treino (gabarito)

Todos os sites abaixo são públicos e abrem sem login. Os valores foram conferidos pela pesquisa em
13/12/2026 (conteúdo bruto, seção 13). Sites de treino raramente mudam, mas a Wikipédia pode mudar:
se um valor divergir, vale o que está na página no dia, e o critério passa a ser "a tabela bate com
a página".

## 1. books.toscrape.com — categoria Travel (exemplo da ficha de delegação; Hands-on Oficinas 1 e 4)

Endereço: https://books.toscrape.com/catalogue/category/books/travel_2/index.html — loja fictícia,
em inglês, preços em libras. Onze livros, todos na primeira página.

| Título | Preço |
|---|---|
| It's Only the Himalayas | £45.17 |
| Full Moon over Noah's Ark | £49.43 |
| See America | £48.87 |
| Vagabonding | £36.94 |
| Under the Tuscan Sun | £37.33 |
| A Summer In Europe | £44.34 |
| The Great Railway Bazaar | £30.54 |
| A Year in Provence (Provence #1) | £56.88 |
| The Road to Little Dribbling: Adventures of an American in Britain (Notes From a Small Island #2) | £23.21 |
| Neither Here nor There | £38.95 |
| 1,000 Places to See Before You Die | £26.08 |

Mais barato: The Road to Little Dribbling (£23.21). Mais caro: A Year in Provence (£56.88).
Títulos na forma registrada pela pesquisa; na loja, alguns aparecem com subtítulo ou cortados
("..."). Vale a correspondência pelo início do título e pelo preço.

## 2. quotes.toscrape.com — tag humor (Hands-on Projeto Final)

Endereço: https://quotes.toscrape.com/tag/humor/ — duas páginas, 12 citações.

| Autor | Citações |
|---|---|
| Jane Austen | 2 |
| Steve Martin | 1 |
| Garrison Keillor | 1 |
| Jim Henson | 1 |
| Charles M. Schulz | 1 |
| Suzanne Collins | 1 |
| Charles Bukowski | 1 |
| Terry Pratchett | 1 |
| Dr. Seuss | 1 |
| George Carlin | 1 |
| W.C. Fields | 1 |

Total: 12 citações, 11 autores. Se o Claude contar 10 citações ou menos, provavelmente não passou
para a página 2.

## 3. Wikipédia em português — três navegadores (Essentials M3; Hands-on Oficina 3)

| Artigo | Desenvolvedor | Lançamento inicial |
|---|---|---|
| https://pt.wikipedia.org/wiki/Google_Chrome | Google LLC | 2 de setembro de 2008 |
| https://pt.wikipedia.org/wiki/Mozilla_Firefox | Mozilla Foundation / Mozilla Corporation | 9 de novembro de 2004 |
| https://pt.wikipedia.org/wiki/Microsoft_Edge | Microsoft | 29 de julho de 2015 |

## 4. httpbin.org/forms/post — formulário de pizza (Hands-on Oficina 2)

Endereço: https://httpbin.org/forms/post — formulário de teste; enviar não gera pedido real. Depois
do envio, abre-se uma página com texto em formato JSON (dados organizados entre chaves) que repete o
que foi preenchido, dentro do bloco `"form"`.

Dados fictícios do curso: nome Maria Teste; telefone (11) 90000-0000; e-mail
maria.teste@example.com; tamanho Medium; cobertura Onion.

Esperado no bloco `"form"` (nomes dos campos segundo a pesquisa; conferir na tela):
`"custname": "Maria Teste"`, `"custtel": "(11) 90000-0000"`, `"custemail": "maria.teste@example.com"`,
`"size": "medium"`, `"topping": "onion"`.

Alternativa: https://www.selenium.dev/selenium/web/web-form.html — ao enviar, abre a página "Form
submitted" com a palavra "Received!".

## 5. scrapethissite.com — países (Essentials M4)

Endereço: https://www.scrapethissite.com/pages/simple/ — 250 países com capital, população e área,
em inglês. Os valores de Brasil, Portugal e Angola não foram registrados pela pesquisa: o critério é
a tabela do Claude bater com a página (conferir com Ctrl+F, ou ⌘+F no Mac, pelo nome do país).
