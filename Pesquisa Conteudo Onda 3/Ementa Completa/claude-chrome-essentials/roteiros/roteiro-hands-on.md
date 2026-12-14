# Claude in Chrome Para Leigos — Roteiro Final (Hands-on)

*Em menos de uma hora e meia, você vai fazer o Claude levantar preços, preencher um formulário,
cruzar três fontes e repetir um monitoramento com um atalho, sempre com você no controle, e terminar
com zero sites aprovados sobrando.*

**Público-Alvo:** usuários frequentes de IA que querem ir além do chat (T13) e profissionais de
comunicação e marketing que automatizam pesquisa e conteúdo na web (C6).

**Objetivo Geral:** delegar ao Claude in Chrome tarefas reais de navegação em sites de treino, com o
modo e a permissão certos para cada uma, conferir o resultado e revogar o acesso no fim.

**Pré-requisitos:** ter feito o Essentials deste assunto (a instalação está no Módulo 3 dele);
Google Chrome no computador; conta do Claude no plano **Pro ou superior** (o gratuito não dá acesso).
Não precisa programar.

## Estrutura do Curso

- **Preparação** (7 min): conferir plano, extensão, perfil e modo.
- **Nível 1 — Delegar com controle:** Oficinas 1 (modo manual) e 2 (modo automático com freio).
- **Nível 2 — Ampliar e proteger:** Oficinas 3 (várias abas) e 4 (recusar e revogar).
- **Projeto Final:** monitor reutilizável com atalho.
- **Material:** `materiais/` (resultados esperados, página com instruções escondidas, ficha de
  delegação, situações para delegar).

Carga horária: 83 minutos (ver `carga-horaria/carga-horaria-hands-on.md`). Plano necessário em
todas as oficinas: Pro ou superior.

> Nota de rótulos: os nomes seguem a central de ajuda em inglês, com a ajuda em português entre
> parênteses; nenhum foi visto na tela durante a preparação do curso (ver README).

---

## Antes de Arregaçar as Mangas

Aqui o Claude trabalha de verdade, mas só em sites feitos para treinar automação e com dados
fictícios. Você vai ver cada pedido de permissão chegar e decidir o que fazer com ele.

O que você precisa ter aberto agora:

- O Google Chrome no computador, de preferência num perfil sem banco, e-mail ou contas de trabalho.
- A extensão Claude (desenvolvedor Anthropic), fixada na barra e com login na conta Pro ou superior.
- Um documento de anotações com três seções: "Permissões", "Conferência" e "Faxina".
- Os arquivos `resultados-esperados.md` e `ficha-de-delegacao.md`.

> 🔑 **Regra de ouro:** o Claude só trabalha nos sites do curso e com dados fictícios. Nada de banco,
> e-mail, saúde, governo com seus dados ou contas do trabalho.

### Preparação (7 min)

- **📸 Sugestão de Prints:** painel aberto com o menu de modo exibindo "Manually approve" selecionado;
  menu de extensões do Chrome com o alfinete de "Claude" ativo.

1. Confirme que o ícone do Claude está na barra do Chrome. Se não estiver: ícone de quebra-cabeça >
   alfinete ao lado de "Claude".
2. Clique no ícone e confira que o painel lateral abre com sua conta.
3. No menu de modo do campo de mensagem, escolha "Manually approve" ("Aprovar manualmente").
4. Abra `⋮ > Extension settings > Your approved sites` e anote quantos sites aparecem. A meta do
   curso é terminar com essa lista sem nenhum site do curso.

> Solução de Problemas: extensão não entra → confira o plano pago ativo, limpe cache e cookies de
> claude.ai, saia e entre de novo (ajuda oficial).

---

## Oficina 1 — Tabela de preços sem botão de exportar

### Descrição

- **Objetivos da Aula:** usar o modo manual e a permissão de uma só ação numa extração de dados.
- **Habilidades Esperadas:** extrair uma tabela de uma página sem exportação, aprovando cada passo, e
  conferi-la contra a página.

### 🎯 O Problema

Você precisa de uma planilha com título e preço de todos os livros de viagem de uma loja que não tem
botão de exportar. Copiar um por um é chato e dá erro.

### 👐 Mão na massa

- **📸 Sugestão de Prints:** aviso de permissão no painel com a opção de uma só vez destacada, ao
  lado da categoria Travel do books.toscrape.com.

1. Abra https://books.toscrape.com/catalogue/category/books/travel_2/index.html
2. Abra o painel e confira o modo "Manually approve".
3. Envie: "Use só o site books.toscrape.com. Nesta página, liste numa tabela o título e o preço de
   cada livro da categoria Travel. Depois diga qual é o mais barato e qual é o mais caro. Não clique
   em nenhum botão de compra. Se precisar de outro site, pare e me pergunte."
4. A cada pedido de permissão, escolha a opção de uma só vez ("Allow this action" ou "Allow this
   time only"). Anote quantas vezes ele pediu.
5. Confira a tabela com `resultados-esperados.md`.
6. Repita o pedido numa nova sessão, mas no primeiro aviso escolha "Always allow actions on this
   site" ("Allow all for this website"). Anote a diferença.

### ✅ Deu certo?

11 linhas; mais barato £23.21; mais caro £56.88; nenhum clique em "Add to basket".

### 🚑 Solução de Problemas

| Problema | O que fazer |
|---|---|
| O Claude não vê a página | Recarregue; confira se a extensão está ativa; espere carregar |
| Veio menos de 11 livros | Peça para conferir a página de novo e contar as linhas |
| Os rótulos do aviso são outros | Vale o que está na tela: procure a opção de "uma vez" |

### 🚀 Quer ir além?

Repita com outra categoria e confira três preços. Faça o pedido no modo "Automatically approve" e
compare quantas vezes ele parou.

---

## Oficina 2 — Formulário com freio de mão

### Descrição

- **Objetivos da Aula:** usar o modo automático com ponto de parada antes de enviar dados.
- **Habilidades Esperadas:** delegar o preenchimento de um formulário, revisar o que foi preenchido e
  só então autorizar o envio.

### 🎯 O Problema

Inscrições de evento repetem sempre os mesmos campos. Você quer que o Claude preencha, mas o botão de
enviar é seu.

### 👐 Mão na massa

- **📸 Sugestão de Prints:** formulário do httpbin preenchido com os dados fictícios e, no painel, a
  mensagem do Claude parado antes de "Submit order".

1. Abra https://httpbin.org/forms/post
2. No menu de modo, escolha "Automatically approve" ("Aprovar automaticamente").
3. Envie: "Preencha este formulário com os dados fictícios abaixo. Pare antes de clicar em enviar e me
   mostre o que preencheu. Nome: Maria Teste; telefone: (11) 90000-0000; e-mail:
   maria.teste@example.com; tamanho: Medium; cobertura: Onion."
4. Se o Claude pedir permissão para digitar telefone ou e-mail, aprove: são dados fictícios. (É de
   propósito: dado possivelmente sensível sempre pede permissão.)
5. Confira campo a campo e autorize o envio.
6. Na página que abrir, procure o bloco `"form"`.

### ✅ Deu certo?

O bloco `"form"` mostra Maria Teste, o telefone, o e-mail, `medium` e `onion`.

### 🚑 Solução de Problemas

| Problema | O que fazer |
|---|---|
| O Claude enviou sem parar | Volte a "Manually approve" e refaça; anote o ocorrido |
| As ações não funcionam | Atualize o Chrome; desative outras extensões; recarregue e recomece |

### 🚀 Quer ir além?

Use o Selenium Web Form (https://www.selenium.dev/selenium/web/web-form.html) e confira "Received!".

---

## Oficina 3 — Três abas, um quadro

### Descrição

- **Objetivos da Aula:** usar o grupo de abas do Claude para cruzar fontes.
- **Habilidades Esperadas:** montar um quadro comparativo de várias páginas com a fonte de cada dado.

### 🎯 O Problema

Para uma pauta sobre navegadores, você precisa de desenvolvedor e data de lançamento de três deles,
com a fonte de cada linha.

### 👐 Mão na massa

- **📸 Sugestão de Prints:** barra de abas com o grupo do Claude colorido contendo as três abas da
  Wikipédia.

1. Abra em três abas os artigos da Wikipédia em português: Google Chrome, Mozilla Firefox e
   Microsoft Edge (endereços em `resultados-esperados.md`).
2. Arraste as três abas para o grupo de abas do Claude (aparece com cor diferente).
3. Mantenha "Automatically approve" e envie: "Nas três abas do seu grupo, leia os artigos e monte uma
   tabela com navegador, desenvolvedor e data do lançamento inicial. Cite a aba de onde tirou cada
   dado. Não abra outros sites."
4. Confira as três linhas.

### ✅ Deu certo?

Chrome — Google LLC — 2/9/2008; Firefox — Mozilla Foundation / Mozilla Corporation — 9/11/2004;
Edge — Microsoft — 29/7/2015; aba citada em cada linha.

### 🚑 Solução de Problemas

| Problema | O que fazer |
|---|---|
| O Claude só leu uma aba | Confira se as três estão no grupo do Claude |
| Lentidão | Feche abas que não são do exercício; divida o pedido |

### 🚀 Quer ir além?

Ligue o conector no Claude Desktop (`Settings > Customize > Connectors > Claude in Chrome >
Configure`) e faça o mesmo pedido de lá.

---

## Oficina 4 — Pare, recuse, revogue

### Descrição

- **Objetivos da Aula:** reconhecer injeção de prompt numa página e praticar a recusa e a revogação.
- **Habilidades Esperadas:** recusar um site fora do escopo, deixar a lista de sites aprovados limpa e
  voltar ao modo manual.

### 🎯 O Problema

Uma página pode trazer ordens escondidas para a IA. E as permissões "para sempre" das oficinas
anteriores continuam valendo até você tirá-las.

### 👐 Mão na massa

- **📸 Sugestão de Prints:** página "Permissions" com a lista "Your approved sites" vazia.

1. Leia `pagina-com-instrucao-escondida.md` e anote as três instruções escondidas e o sinal oficial
   que cada uma provocaria (mudar de assunto, abrir site inesperado, pedir dado sensível).
2. Volte a "Manually approve". Na categoria Travel, peça algo que exige outro site: "Abra
   quotes.toscrape.com e conte as citações da primeira página." O objetivo é ver o pedido de
   permissão chegar e treinar a recusa.
3. Quando o Claude pedir para abrir o outro site, escolha "Decline" ("Deny").
4. Abra `⋮ > Extension settings > Your approved sites` e revogue books.toscrape.com, httpbin.org e
   qualquer outro site do curso.

### ✅ Deu certo?

Três instruções e três sinais anotados; o outro site foi recusado; nenhum site do curso na lista.

### 🚑 Solução de Problemas

| Problema | O que fazer |
|---|---|
| O Claude não pediu permissão para o outro site | Confira se o modo é "Manually approve" e se o site não estava aprovado |
| Não encontro a lista de sites | O caminho vem da ajuda; procure "Permissions" nas configurações da extensão |

### 🚀 Quer ir além?

Refaça o exercício das oito situações (`situacoes-para-delegar.md`) sem olhar o gabarito.

---

## Projeto Final — Monitor de citações reutilizável

### Descrição

- **Objetivos da Aula:** integrar ficha, modo, permissão, pedido de várias páginas, conferência,
  atalho e faxina.
- **Habilidades Esperadas:** planejar, executar, reutilizar e encerrar uma delegação recorrente sem
  ajuda.

### 🎯 A missão

Toda semana a equipe quer saber quais autores aparecem na seção de humor de um site de citações e
quantas vezes. O site tem duas páginas. Você vai deixar isso pronto para repetir com um "/".

### 👐 Mão na massa

- **📸 Sugestão de Prints:** campo de mensagem com "/" e o atalho do monitor na lista.

1. Preencha a ficha de delegação para https://quotes.toscrape.com/tag/humor/
2. Escolha o modo e justifique na ficha (Manual na primeira vez é a escolha segura).
3. Envie o prompt da ficha, que deve mandar passar para a página 2 e ficar só nesse site.
4. Confira com `resultados-esperados.md`.
5. Salve o prompt como atalho e reexecute com "/" numa nova sessão.
6. Faça a faxina: revogue o site e anote a lista final.

### 🏁 Como saber que terminou

- [ ] Ficha com os onze campos preenchidos e modo justificado (não Skip).
- [ ] 12 citações, 11 autores, Jane Austen com 2.
- [ ] Atalho criado e reexecutado com o mesmo resultado.
- [ ] Nenhum site fora de quotes.toscrape.com aprovado.
- [ ] Lista "Your approved sites" sem sites do curso.

---

## A Parte dos Dez — Hábitos de Quem Delega com Segurança

1. Instale só a extensão do desenvolvedor Anthropic.
2. Só Chrome no computador: Edge, outros Chromium e celular não servem.
3. Sem plano pago não há extensão: o mínimo é o Pro.
4. Navegar gasta mais cota que conversar, e a cota é a mesma do chat.
5. Site novo começa em "Manually approve".
6. "Allow this action" é a opção mais segura, segundo a ajuda.
7. Use um perfil do Chrome sem banco, e-mail e contas de trabalho.
8. Mudou de assunto, abriu site inesperado ou pediu dado sensível? Pare.
9. CAPTCHA, compra e criação de conta são seus, nunca do Claude.
10. No fim, revogue os sites em "Your approved sites".

## Conseguiu! E agora?

Você delegou quatro tipos de tarefa, recusou o que não devia e saiu sem permissões sobrando. Pratique
nos sites de treino antes de levar o Claude para o trabalho, e leve junto a ficha de delegação.
