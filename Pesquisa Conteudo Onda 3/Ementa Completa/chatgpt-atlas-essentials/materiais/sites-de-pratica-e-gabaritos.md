# Material de prática — Sites de treino e gabaritos

Sites públicos, gratuitos e sem login usados nos exercícios das duas trilhas. Todos foram abertos
pela equipe de pesquisa em 13/12/2026 e devolveram página HTML (HTTP 200). Os resultados esperados
abaixo foram conferidos na mesma data (conteúdo bruto, seção 13).

**Atenção:** os testes foram feitos com um leitor de páginas simples, não com o ChatGPT. Antes de
gravar o curso, refazer cada exercício com a extensão e com o navegador integrado e reconferir os
números (sobretudo os da Polícia Federal, que mudam por decisão do governo).

Os sites "toscrape", "webscraper.io/test-sites" e "httpbin" foram feitos para treinar automação:
nada do que se faz neles compra, reserva ou envia algo a uma empresa real. Mesmo assim, use só os
dados fictícios indicados.

---

## 1. Quotes to Scrape — resumir uma página

- Endereço: https://quotes.toscrape.com/
- O que é: página de citações em inglês, feita para treino.
- Usado em: Essentials, Módulo 2; Hands-on, alternativa da Oficina 1.

| Pergunta | Resultado esperado |
|---|---|
| Quantas citações aparecem na primeira página? | 10 |
| Qual autor aparece mais vezes? | Albert Einstein, 3 vezes |
| Quais autores aparecem uma vez? | J.K. Rowling, Jane Austen, Marilyn Monroe, André Gide, Thomas A. Edison, Eleanor Roosevelt e Steve Martin |

Como conferir sozinho: contar os nomes que aparecem abaixo de cada citação.

---

## 2. Books to Scrape — comparar duas abas

- Endereços:
  - Travel: https://books.toscrape.com/catalogue/category/books/travel_2/index.html
  - Poetry: https://books.toscrape.com/catalogue/category/books/poetry_23/index.html
- O que é: livraria fictícia, com preços em libras (£), feita para treino.
- Usado em: Essentials, Módulo 3; Hands-on, Projeto Final.

| Categoria | Livros | Mais barato | Mais caro |
|---|---|---|---|
| Travel | 11 | "The Road to Little Dribbling" — £23.21 | "A Year in Provence (Provence #1)" — £56.88 |
| Poetry | 19 | "Poems That Make Grown Women Cry" — £14.19 | "Slow States of Collapse: Poems" — £57.31 |

Três livros mais baratos de Travel (Projeto Final do Hands-on):

| Posição | Título | Preço |
|---|---|---|
| 1 | The Road to Little Dribbling | £23.21 |
| 2 | 1,000 Places to See Before You Die | £26.08 |
| 3 | The Great Railway Bazaar | £30.54 |

Como conferir sozinho: a categoria mostra "11 results" (Travel) ou "19 results" (Poetry) no topo; os
preços aparecem embaixo de cada capa.

---

## 3. Web Scraper — comparar produtos

- Endereço: https://webscraper.io/test-sites/e-commerce/allinone/computers/laptops
- O que é: loja de demonstração (o próprio site se apresenta como ambiente de treino), preços em
  dólar.
- Usado em: Hands-on, Oficinas 2 e 3; Essentials, Módulo 5 (síntese).

| Posição | Notebook | Preço |
|---|---|---|
| 1 (mais barato) | Asus VivoBook X441NA-GA190 | $295.99 |
| 2 | Prestigio SmartBook 133S | $299.00 |
| 3 | Aspire E1-510 | $306.99 |

Como conferir sozinho: os preços aparecem em cada cartão da lista; clique no nome para abrir a
página do produto.

---

## 4. httpbin — formulário de teste (delegar e parar antes de enviar)

- Endereço: https://httpbin.org/forms/post
- O que é: formulário de pedido de pizza, de teste. Não existe pizzaria: se o formulário for enviado,
  a página só devolve, em texto, os dados digitados.
- Usado em: Essentials, Módulos 4 e 5 (brief); Hands-on, Oficina 4 e Projeto Final.
- Alternativa: https://www.selenium.dev/selenium/web/web-form.html (formulário de teste).

Dados fictícios para preencher:

| Campo | Valor |
|---|---|
| Nome | Maria Teste |
| Telefone | 11 0000-0000 |
| E-mail | maria@example.com |
| Tamanho | Medium |
| Coberturas | Onion e Mushroom |
| Horário | 19:30 |
| Instruções | Portão azul |

Resultado esperado: todos os campos preenchidos e **nada enviado** — o botão "Submit order" não foi
clicado. Se o agente clicar, a página passa a mostrar os dados em texto: é a prova de que a ação foi
feita, e de que mudar a instrução depois não a desfaz.

---

## 5. Polícia Federal — passaporte (serviço público real)

- Endereço: https://www.gov.br/pf/pt-br/assuntos/passaporte
- O que é: página oficial do serviço de passaporte.
- Usado em: Hands-on, Oficina 1; Essentials, Módulo 2 (pergunta sobre um trecho).

| Pergunta | Resultado conferido em 13/12/2026 |
|---|---|
| Quanto custa o passaporte comum? | R$ 257,25 |
| Quanto a mais em caso de urgência? | R$ 77,17 (total R$ 334,42) |
| O atendimento é presencial? | Sim, obrigatório |

**Reconferir na própria página antes de usar.** Valor oficial muda; o gabarito vale para a data
indicada. Nada neste exercício agenda atendimento: é só leitura.

---

## Sites a evitar em exercício obrigatório

| Site | Motivo (teste de 13/12/2026, feito sem o ChatGPT) |
|---|---|
| ibge.gov.br, cidades.ibge.gov.br, agenciadenoticias.ibge.gov.br | Recusaram acesso automatizado (HTTP 403) |
| perplexity.ai/comet | Recusou acesso automatizado (HTTP 403) |
| demoqa.com, bcb.gov.br | Conteúdo montado por JavaScript |
| saucedemo.com | Exige login |
| consumidor.gov.br | Página dinâmica; não testada com o ChatGPT |

Servem, no máximo, para mostrar o que acontece quando um site bloqueia o agente.
