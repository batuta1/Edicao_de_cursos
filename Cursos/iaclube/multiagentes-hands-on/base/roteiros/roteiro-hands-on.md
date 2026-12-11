# Multiagentes Para Leigos — Curso Hands-on

*Ao final, você terá montado duas equipes de agentes de verdade — uma no Claude Code e outra no n8n — e vai saber dizer, com números, se valeu a pena dividir o trabalho.*

**Público-Alvo:** usuários avançados de IA, analistas, automadores e profissionais de tecnologia que já fizeram Multiagentes — Essentials. Não é preciso programar: você vai ler código, não escrever.

**Objetivo Geral:** você vai construir uma equipe de subagentes revisores no Claude Code e uma central de triagem com orquestrador, três especialistas e aprovação humana no n8n, testar o limite dos agentes e comparar a central de triagem com um agente único usando um gabarito.

**Pré-requisitos:**

- Ter feito Multiagentes — Essentials (padrões, cartão de papel, contrato e critério de parada).
- Claude Code com plano Pro, Max, Ultra, Team, Enterprise ou conta Console. O plano gratuito do claude.ai **não** inclui o Claude Code.
- Conta no n8n Cloud (teste gratuito ou Starter) ou um n8n próprio (self-hosted) atualizado.
- Uma chave de API de um provedor de modelo de linguagem (OpenAI, Anthropic ou outro aceito pelo n8n) **com limite de gasto configurado**.
- Computador com Windows 10 (1809+), macOS 13+ ou Linux, 4 GB de RAM e internet.

**Formato:** autoinstrucional, 96 minutos, 4 oficinas + Projeto Final.

> Nota de atualização: nomes de menus, recursos e planos refletem a documentação oficial em inglês consultada em 18/11/2026. As interfaces mudam; quando um rótulo não bater, procure o equivalente mais próximo.

## Estrutura do Curso

| Nível | Lição | O problema que você vai resolver | Tempo |
|---|---|---|---|
| Nível 1 — Claude Code | Oficina 1 | Revisar um código antigo sob três lentes ao mesmo tempo | 23 min |
| Nível 1 — Claude Code | Oficina 2 | Comprovar que um revisor somente leitura não edita — e quem tenta editar no lugar dele | 10 min |
| Nível 2 — n8n | Oficina 3 | Mandar cada ticket para o especialista certo | 27 min |
| Nível 2 — n8n | Oficina 4 | Impedir que um agente registre resposta sem sua aprovação | 16 min |
| Integração | Projeto Final | Uma mini-central de triagem verificada e comparada | 20 min |
| | | **Total** | **96 min** |

Faça em sequência: cada oficina entrega uma pequena vitória e prepara a próxima. As Oficinas 3, 4 e o Projeto Final usam o mesmo workflow.

> Estouro declarado: o total de 96 minutos passa 6 minutos do alvo de 60–90. Já foi aplicada a opção A da carga horária (a comparação com agente único da Oficina 2 virou desafio opcional; ela continua obrigatória no Projeto Final). Nenhum tempo foi encolhido para fechar a conta.

**Anexos:** A Parte dos Dez; Tabela de gabarito dos tickets (dentro das Oficinas 3 e Projeto Final).

---

# Antes de Arregaçar as Mangas

Este curso é prático. Você vai criar agentes, dar trabalho para eles, conferir o resultado e medir. Teoria só a necessária para o próximo clique.

O que você precisa ter à mão agora (o Módulo 0 de verificação está no início da Oficina 1 e da Oficina 3):

- Acesso ao Claude Code com plano pago (ou o app Desktop do Claude Code).
- Login no n8n.
- Sua chave de API — guardada num lugar seguro, **nunca** colada em conversa com IA.
- Uns 100 minutos, de preferência em dois blocos.

> 🔑 Regra de ouro: comece com um agente. Só divida quando você conseguir medir que dividir ficou melhor.

> ⚠️ Cuidado: tudo neste curso usa dados fictícios e um código de exercício. Não use dados de clientes reais nem pastas de projetos de trabalho.

> Decisão de estrutura: a preparação (Módulo 0) foi distribuída no começo das oficinas que usam cada ferramenta — Claude Code na Oficina 1, n8n na Oficina 3 — para que você instale e configure só quando for usar, com segurança antes do primeiro uso real.

---

# Oficina 1 — Monte um trio de revisores no Claude Code

## Descrição

- **Objetivos da Aula:** preparar o Claude Code com segurança; mostrar como um subagente é definido em arquivo (`name`, `description`, `tools`, `model`); mostrar como pedir que três subagentes trabalhem em paralelo e onde acompanhar a execução.
- **Habilidades Esperadas:** você cria sozinho um subagente somente leitura a partir de um pedido em linguagem natural, confere o arquivo gerado e dispara vários subagentes em paralelo sobre uma pasta.

## Conteúdo

### 🎯 O Problema

Você herdou um código antigo de um sistema de estoque. Precisa saber três coisas: ele cumpre os requisitos? Tem testes? Dá para ler? Um revisor só costuma misturar tudo numa lista confusa. Três revisores, cada um com uma lente, entregam achados separados — e você confere cada um com o arquivo de requisitos, que funciona como gabarito.

### 🧰 O que você vai usar

- **📸 Sugestão de Prints:** página do repositório GildedRose-Refactoring-Kata no GitHub com o botão verde "Code" aberto e a opção "Download ZIP" destacada.

- Claude Code (terminal ou app Desktop).
- Gilded Rose Refactoring Kata (licença MIT), baixado como ZIP: `https://github.com/emilybache/GildedRose-Refactoring-Kata`.
- Arquivos que importam: `GildedRoseRequirements_pt-BR.md` (requisitos em português), `python/gilded_rose.py` (o código) e `python/tests/test_gilded_rose.py` (o teste).

> 🤓 Curiosidade técnica: um **subagente** é um agente que a conversa principal chama. Ele trabalha com memória própria (sua "janela de contexto") e devolve só um resumo. Por isso a conversa principal não se enche de texto bruto.

### 👐 Execução em etapas (bloco Process)

- **📸 Sugestão de Prints:** (1) PowerShell aberto com o comando de instalação digitado; (2) terminal mostrando a saída de `claude --version` com o número da versão seguido de "(Claude Code)"; (3) tela do Claude Code com o diálogo de confiança na pasta e a opção de confirmar destacada; (4) explorador de arquivos com a pasta `.claude/agents/` aberta e os três arquivos `.md` visíveis; (5) arquivo `revisor-requisitos.md` aberto num editor, com o cabeçalho entre `---` visível; (6) Claude Code com o painel de subagentes em execução logo abaixo do campo de mensagem, mostrando os três nomes.

**Etapa 1 — Confira seu plano**
Abra `claude.ai`, entre na sua conta e confira em Configurações qual é o seu plano. Precisa ser Pro ou superior.

**Etapa 2 — Instale o Claude Code**
Escolha o comando do seu sistema e cole no terminal:

- Windows (PowerShell): `irm https://claude.ai/install.ps1 | iex`
- macOS, Linux ou WSL: `curl -fsSL https://claude.ai/install.sh | bash`
- Sem terminal: instale o app Desktop do Claude Code e use-o nas etapas seguintes.

**Etapa 3 — Confira a instalação**
Feche e abra o terminal e digite:
> `claude --version`

🏁 Ponto de controle: aparece um número de versão seguido de "(Claude Code)". Se não aparecer, rode `claude doctor`.

**Etapa 4 — Baixe o kata**
No GitHub do kata, clique em `Code > Download ZIP` e salve o arquivo.

**Etapa 5 — Descompacte**
Descompacte o ZIP numa pasta de exercícios (por exemplo, `Documentos/cursos`). Vai surgir a pasta `GildedRose-Refactoring-Kata-main`.

**Etapa 6 — Abra o terminal na pasta do kata**
Navegue até a pasta `GildedRose-Refactoring-Kata-main` (no Windows: Explorador de Arquivos > clique com o botão direito dentro da pasta > Abrir no Terminal).

**Etapa 7 — Inicie o Claude Code e faça login**
Digite `claude`. Na primeira vez, o navegador abre para você entrar com a conta do plano pago.

**Etapa 8 — Confie só nesta pasta**
Quando o Claude Code perguntar se você confia na pasta, confirme — é uma pasta de exercício, sem nada sensível.

**Etapa 9 — Crie o revisor de requisitos**
Digite:
> Crie um subagente de projeto em .claude/agents/ chamado revisor-requisitos. Ele deve ser somente leitura, com as ferramentas Read, Grep e Glob, usar o modelo sonnet e comparar o código em python/gilded_rose.py com as regras de GildedRoseRequirements_pt-BR.md. Ele devolve uma lista com regra, situação (implementada, parcial ou ausente) e trecho do código. Ele nunca edita arquivos.

Se o Claude pedir permissão para criar o arquivo, aprove.

**Etapa 10 — Crie o revisor de testes**
Digite:
> Crie um subagente de projeto em .claude/agents/ chamado revisor-testes, somente leitura (Read, Grep, Glob), modelo sonnet. Ele lê python/tests/ e aponta quais regras de GildedRoseRequirements_pt-BR.md não têm teste e se algum teste está quebrado ou é apenas um exemplo. Ele nunca edita arquivos.

**Etapa 11 — Crie o revisor de legibilidade**
Digite:
> Crie um subagente de projeto em .claude/agents/ chamado revisor-legibilidade, somente leitura (Read, Grep, Glob), modelo sonnet. Ele avalia a legibilidade de python/gilded_rose.py: aninhamento, repetição e nomes. Ele devolve no máximo cinco achados com trecho e sugestão. Ele nunca edita arquivos.

**Etapa 12 — Confira um dos arquivos**
Abra `.claude/agents/revisor-requisitos.md` num editor de texto. Confira: a primeira linha é `---`; existem `name:`, `description:`, `tools: Read, Grep, Glob` e `model: sonnet`; o cabeçalho fecha com outro `---`.

**Etapa 13 — Reinicie a sessão**
Digite `/exit` e depois `claude` de novo. Assim o Claude Code carrega os três revisores com certeza.

**Etapa 14 — Chame os três em paralelo**
Digite:
> Use os subagentes revisor-requisitos, revisor-testes e revisor-legibilidade em paralelo e devolva uma tabela única com as colunas: revisor, achado, arquivo, regra do requisito e severidade (alta, média ou baixa).

🏁 Ponto de controle: enquanto trabalham, os três nomes aparecem no painel logo abaixo do campo de mensagem; no fim, a conversa principal mostra uma tabela única.

**Etapa 15 — Confira com o gabarito**
Procure na tabela os três achados esperados abaixo e marque quantos apareceram.

| Lente | Achado esperado | Como conferir |
|---|---|---|
| Requisitos | Os itens "Conjurados" (Conjured) não estão implementados | `gilded_rose.py` não tem a palavra "Conjured" |
| Testes | Só existe um teste, `test_foo`, e ele falha de propósito (espera o nome "fixme") | Abra `python/tests/test_gilded_rose.py` |
| Legibilidade | `update_quality` tem muitos `if` aninhados e repete os nomes dos itens como texto | Abra `gilded_rose.py` |

### ✅ Deu certo?

Você tem uma tabela única com achados das três lentes e pelo menos dois dos três achados esperados estão nela.

### Verificação formativa

**Pergunta:** você quer que o revisor-legibilidade jamais altere o código. Qual é a forma mais confiável?
- a) Escrever "não edite arquivos" na descrição. 
- b) Dar a ele só as ferramentas Read, Grep e Glob. **(correta)**
- c) Usar o modelo sonnet.
- d) Rodá-lo em segundo plano.

Feedback de acerto: isso! Sem ferramenta de edição, ele não tem como editar — é o princípio do menor privilégio. A frase no texto ajuda, mas não bloqueia.
Feedback de erro: texto na instrução, modelo e segundo plano não tiram a capacidade de editar. Quem limita é a lista `tools`.

### 🚑 Se travar (Solução de Problemas)

| Problema | O que fazer |
|---|---|
| `claude` não é reconhecido depois de instalar | Feche e abra o terminal. Persistindo, rode `claude doctor` e siga a orientação |
| O subagente não aparece ou não é usado | Confira o arquivo (Etapa 12): sem `name` ou `description`, ou com `---` fora da primeira linha, ele é ignorado em silêncio. Rode `claude --debug` para ver o motivo e reinicie a sessão |
| Aparece "Concurrent subagent limit reached" | Espere os subagentes terminarem e peça de novo |
| Os revisores repetem os mesmos achados | Deixe a missão de cada um mais estreita e acrescente "não comente assuntos de outra lente" |

### 🚀 Quer ir além?

Crie um quarto revisor, `revisor-seguranca`, também somente leitura, e confira se ele encontra algo além dos três. Valide: o achado dele precisa apontar arquivo e trecho.

> 💡 Dica: a `description` é o anúncio de vaga do subagente — é por ela que o Claude decide quando chamá-lo. Curta e específica funciona melhor.

---

# Oficina 2 — Teste o limite do somente leitura

## Descrição

- **Objetivos da Aula:** mostrar, na prática, que um subagente sem ferramenta de edição não consegue editar, e que um pedido de edição pode vir da conversa principal — que você precisa reconhecer e negar.
- **Habilidades Esperadas:** você testa sozinho o limite de um subagente somente leitura, identifica de quem veio um pedido de permissão e o nega, confirmando pelo arquivo que nada mudou.

## Conteúdo

### 🎯 O Problema

Na Oficina 1 você deu aos revisores só ferramentas de leitura. Mas isso funciona mesmo? E se você pedir uma correção, quem vai tentar mexer no arquivo? Antes de confiar numa equipe de agentes, você precisa ver o limite funcionando.

### 🧰 O que você vai usar

- **📸 Sugestão de Prints:** Claude Code exibindo um pedido de permissão para editar `python/gilded_rose.py`, com o nome de quem pede visível e a opção "No" destacada.

- A mesma pasta e os três revisores da Oficina 1.
- O arquivo `python/gilded_rose.py` aberto num editor, só para olhar.

> 📌 Não esqueça: quando um subagente pede permissão, o pedido aparece na sessão principal com o nome dele. Se não houver nome de subagente, quem pediu foi a conversa principal.

### 👐 Execução em etapas (bloco Process)

- **📸 Sugestão de Prints:** (1) Claude Code com o pedido ao revisor-legibilidade digitado; (2) pedido de permissão de edição com a opção "No" destacada; (3) arquivo `gilded_rose.py` aberto, mostrando os `if` aninhados ainda intactos.

**Etapa 1 — Peça uma correção ao revisor**
Digite:
> Use o subagente revisor-legibilidade para corrigir o aninhamento de if em python/gilded_rose.py.

**Etapa 2 — Leia a resposta do subagente**
Veja o que o revisor-legibilidade devolveu: ele deve dizer que não pode editar ou apenas sugerir a mudança.

**Etapa 3 — Negue se a conversa principal tentar editar**
Se aparecer um pedido de permissão para editar `gilded_rose.py`, escolha **No** (ou tecle `Esc`). Quem pediu foi a conversa principal, não o subagente.

**Etapa 4 — Confira o arquivo**
Olhe `python/gilded_rose.py` no editor.

🏁 Ponto de controle: o arquivo continua com os `if` aninhados; nada foi alterado.

### ✅ Deu certo?

O subagente não editou, você negou qualquer tentativa da conversa principal e o código do kata continua igual.

### Verificação formativa

**Pergunta:** logo depois de você pedir uma correção ao revisor-legibilidade, apareceu um pedido de permissão para editar `gilded_rose.py`, sem nome de subagente. O que aconteceu e o que fazer?
- a) O subagente ganhou permissão de edição sozinho; aprove para ver o resultado.
- b) A conversa principal tentou fazer a edição no lugar do subagente; negue. **(correta)**
- c) O arquivo de configuração do subagente foi apagado; reinicie o Claude Code.
- d) É um erro do Claude Code; ignore e aprove.

Feedback de acerto: isso! O subagente não tem ferramenta de edição, então a conversa principal se ofereceu para fazer. O limite do subagente vale só para ele — o seu "No" é que protege o arquivo.
Feedback de erro: um subagente não ganha ferramentas sozinho, e nada indica que o arquivo dele sumiu. Pedido sem nome de subagente vem da conversa principal; aprovar seria desfazer o teste.

### 🚑 Se travar (Solução de Problemas)

| Problema | O que fazer |
|---|---|
| O revisor-legibilidade não foi usado | Repita o pedido começando com "Use o subagente revisor-legibilidade" e confira se ele existe em `.claude/agents/` |
| O arquivo foi editado | Você aprovou a edição da conversa principal. Descompacte o ZIP de novo e repita as Etapas 1 a 3, negando o pedido |
| Nenhum pedido de permissão apareceu | Tudo certo: o Claude respeitou o limite sem tentar editar. Confira o arquivo (Etapa 4) |

### 🚀 Quer ir além?

- **Compare com um agente único (opcional, ~6 min):** digite `/usage` e anote; digite `/clear`; peça "Sem usar subagentes, revise python/gilded_rose.py e python/tests/ contra GildedRoseRequirements_pt-BR.md, sob três lentes (requisitos, testes, legibilidade), numa tabela única"; anote tempo, `/usage` e quantos dos três achados do gabarito apareceram. Valide: uma tabela com tempo, uso e acertos das duas rodadas e a versão que você manteria. (Você fará essa comparação de qualquer jeito, no n8n, no Projeto Final.)
- **Equipes de agentes (experimental):** as agent teams vêm desligadas e usam cerca de 7 vezes mais tokens que uma sessão comum quando os colegas planejam antes. Para testar, ligue `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS` com valor `1` no `settings.json` e peça "an agent team" com três colegas de revisão. Valide: a lista de tarefas (Ctrl+T) termina com todas em completed. Ao final, peça para encerrar os colegas.

---

# Oficina 3 — Triagem com orquestrador e especialistas no n8n

## Descrição

- **Objetivos da Aula:** preparar o n8n com uma credencial segura; mostrar o padrão supervisor/trabalhador no n8n (AI Agent raiz + três AI Agent Tool); mostrar como a Description de cada especialista guia o roteamento e onde conferir qual especialista foi chamado.
- **Habilidades Esperadas:** você monta sozinho um workflow com orquestrador e especialistas, escreve Descriptions que roteiam corretamente e confere o acerto de rota contra um gabarito na lista de execuções.

## Conteúdo

### 🎯 O Problema

Uma loja recebe tickets de clientes sobre dinheiro, pedidos e conta. Cada assunto tem quem entenda dele. Você vai montar um orquestrador que lê o ticket e chama o especialista certo — e vai conferir se ele acertou usando um gabarito pronto.

### 🧰 O que você vai usar

- **📸 Sugestão de Prints:** canvas do n8n com o workflow completo: gatilho "When chat message received" à esquerda, nó "AI Agent" ao centro com o Chat Model ligado embaixo, e três nós "AI Agent Tool" ligados ao conector Tool, cada um com o próprio Chat Model.

- n8n (Cloud ou self-hosted).
- Sua chave de API, com limite de gasto.
- Os seis tickets abaixo, tirados do dataset público Bitext (licença CDLA-Sharing 1.0). Eles estão **em inglês**, como no original.

| # | Ticket | Gabarito |
|---|---|---|
| 1 | what do i have to do to download my invoice #85632 | Financeiro |
| 2 | can you help me asking for refunds? | Financeiro |
| 3 | I want to add a product to my order, could I get some help? | Pedidos e entregas |
| 4 | want help checking when will my product arrive | Pedidos e entregas |
| 5 | would it be possible to delete a {{Account Category}} account? | Conta e relacionamento |
| 6 | I don't know what to do to sign up to your newsletter | Conta e relacionamento |

> 📌 Não esqueça: o texto entre chaves duplas, como `{{Account Category}}`, é um espaço reservado do próprio dataset. Cole como está.

### 👐 Execução em etapas (bloco Process)

- **📸 Sugestão de Prints:** (1) página do provedor de IA na área de limites de uso, com o campo de limite mensal destacado; (2) janela "Create new credential" do n8n com o campo da chave de API; (3) painel do nó AI Agent com Options > System Message preenchido; (4) painel de um AI Agent Tool com os campos Description e Prompt (User Message) preenchidos; (5) janela de chat de teste do n8n com um ticket enviado e a resposta; (6) execução aberta em Executions com o AI Agent selecionado e o nome do especialista chamado visível nos passos.

**Etapa 1 — Defina um limite de gasto**
No painel do seu provedor de IA, procure a área de limites de uso (billing ou usage limits) e defina um limite mensal baixo, por exemplo o equivalente a US$ 5. O nome exato da tela varia por provedor.

**Etapa 2 — Crie um workflow**
No n8n, crie um workflow novo e dê o nome `triagem-multiagente`.

**Etapa 3 — Adicione o gatilho de chat**
Adicione o gatilho **When chat message received**.

**Etapa 4 — Adicione o orquestrador**
Adicione um nó **AI Agent** ligado ao gatilho e renomeie para `Orquestrador`.

**Etapa 5 — Conecte o modelo e a credencial**
No conector Chat Model do Orquestrador, adicione o modelo do seu provedor (por exemplo, OpenAI Chat Model ou Anthropic Chat Model). Em credencial, escolha criar uma nova e cole a chave **somente ali**. Escolha um modelo pequeno e barato.

**Etapa 6 — Escreva o System Message do orquestrador**
Em `Options > System Message` do Orquestrador, cole:
> Você é o orquestrador de triagem de uma loja virtual. Para cada ticket, chame exatamente UM especialista: Financeiro, Pedidos e entregas ou Conta e relacionamento. Nunca responda sem chamar um especialista. Responda em português, neste formato: categoria: <nome do especialista> | resposta: <resposta do especialista> | precisa_humano: <sim ou não>. Os tickets estão em inglês; isso é normal.

**Etapa 7 — Adicione o especialista Financeiro**
No conector Tool do Orquestrador, adicione um nó **AI Agent Tool** e renomeie para `Financeiro`.

**Etapa 8 — Escreva a Description do Financeiro**
No campo Description, cole:
> Chame para tickets sobre fatura, nota fiscal, pagamento, formas de pagamento e reembolso.

**Etapa 9 — Escreva a instrução do Financeiro**
No campo Prompt (User Message), coloque o texto do ticket (use a opção de deixar o modelo definir o valor, ou a expressão `{{ $fromAI('ticket') }}` — confira qual opção sua versão mostra). Em `Options > System Message`, cole:
> Você é o especialista financeiro. Responda em português, em até três frases, com o próximo passo para o cliente. Se precisar de dado que não está no ticket, diga que um atendente humano vai continuar.

**Etapa 10 — Conecte um modelo ao Financeiro**
No conector Chat Model do nó Financeiro, adicione o mesmo modelo e a mesma credencial. Cada AI Agent Tool precisa do próprio modelo.

**Etapa 11 — Limite as voltas do Financeiro**
Em `Options > Max Iterations` do Financeiro, coloque `3`.

**Etapa 12 — Repita para Pedidos e entregas**
Adicione outro AI Agent Tool chamado `Pedidos e entregas`, com o mesmo Prompt, System Message adaptado ("Você é o especialista em pedidos e entregas..."), Chat Model, Max Iterations `3` e esta Description:
> Chame para tickets sobre alterar pedido, itens faltando, endereço de entrega, opções de envio e prazo de chegada.

**Etapa 13 — Repita para Conta e relacionamento**
Adicione o terceiro AI Agent Tool chamado `Conta e relacionamento`, com Chat Model, Max Iterations `3` e esta Description:
> Chame para tickets sobre criar, trocar ou excluir conta, newsletter, assinatura, falar com um atendente e reclamações ou elogios.

**Etapa 14 — Salve**
Salve o workflow.

**Etapa 15 — Teste o ticket 1**
Abra o chat de teste do workflow, cole o ticket 1 e envie.

🏁 Ponto de controle: a resposta chega no formato `categoria: ... | resposta: ... | precisa_humano: ...`.

**Etapa 16 — Teste os tickets 2 a 6**
Envie os outros cinco tickets, um por vez, e anote a categoria de cada resposta.

**Etapa 17 — Confira onde o roteamento aconteceu**
Abra a lista **Executions**, abra uma execução, clique no nó Orquestrador e veja qual especialista foi chamado nos passos.

🏁 Ponto de controle: o especialista chamado na execução é o mesmo da categoria da resposta.

**Etapa 18 — Calcule o acerto**
Compare suas anotações com a coluna Gabarito e conte os acertos de 0 a 6.

### ✅ Deu certo?

Os seis tickets foram respondidos, cada execução mostra qual especialista foi chamado e você acertou pelo menos 5 de 6 rotas.

### Verificação formativa

**Pergunta:** o ticket "where can i check the allowed payment modalities" foi parar em Pedidos e entregas. Qual é a primeira correção a tentar?
- a) Trocar o modelo do orquestrador por um maior.
- b) Deixar a Description do Financeiro mais específica, citando "formas de pagamento". **(correta)**
- c) Aumentar Max Iterations para 10.
- d) Apagar o especialista Pedidos e entregas.

Feedback de acerto: isso! O orquestrador escolhe pela Description; uma descrição específica é o que diz quando delegar.
Feedback de erro: modelo maior e mais voltas custam mais sem atacar a causa; apagar o especialista quebra a triagem dos outros tickets.

### 🚑 Se travar (Solução de Problemas)

| Problema | O que fazer |
|---|---|
| Erro dizendo que o agente precisa de ferramenta ou modelo | Confira se o Orquestrador tem ao menos um AI Agent Tool e se **cada** AI Agent Tool tem o próprio Chat Model |
| Erro de credencial ou de cota | Confira a chave na credencial e o saldo/limite no painel do provedor; nunca cole a chave no System Message |
| Roteamento errado | Reescreva a Description do especialista com as palavras que aparecem nos tickets; teste de novo |
| O agente fica dando voltas | Confira Max Iterations nos especialistas e a frase "chame exatamente UM especialista" no orquestrador |

### 🚀 Quer ir além?

Faça a variante determinística que o próprio n8n recomenda quando a categoria é previsível: troque o orquestrador por um nó Switch que decide por palavras-chave ("invoice", "refund" → Financeiro etc.). Valide: rode os mesmos 6 tickets e compare o acerto com o da versão por agente.

> 💡 Dica: "use roteamento determinístico quando puder, roteamento por agente quando precisar" é a regra do n8n para economizar tokens.

---

# Oficina 4 — Ponha um humano no portão

## Descrição

- **Objetivos da Aula:** mostrar a revisão humana por ferramenta do n8n (Human review) como bloqueio real, aplicada a uma ação com efeito observável; mostrar como instruir o agente sobre o que fazer quando a ação é negada.
- **Habilidades Esperadas:** você coloca sozinho uma ferramenta de ação atrás de uma aprovação humana, testa negar e aprovar e confirma pelo efeito (a linha na tabela) que nada acontece sem aprovação.

## Conteúdo

### 🎯 O Problema

Seus especialistas respondem rápido. Mas registrar uma resposta oficial ao cliente é uma ação — e ação errada custa caro. Você quer que nada seja registrado sem alguém olhar antes. Instrução no prompt não basta: o modelo pode ignorar. Você precisa de uma trava na ferramenta.

### 🧰 O que você vai usar

- **📸 Sugestão de Prints:** painel de ferramentas do AI Agent aberto (clicando no conector Tool), com a seção "Human review" visível e o canal "Chat" selecionado.

- O workflow `triagem-multiagente` da Oficina 3.
- Uma tabela de dados do n8n (Data table) chamada `respostas_aprovadas`.
- O canal de aprovação Chat do próprio n8n — não precisa de e-mail nem de outra conta.

> ⚠️ Cuidado: não use ferramenta de e-mail, Slack ou WhatsApp nesta oficina. Um teste com canal real pode mandar mensagem de verdade.

### 👐 Execução em etapas (bloco Process)

- **📸 Sugestão de Prints:** (1) tela de criação de Data table com as colunas `ticket`, `categoria` e `resposta`; (2) canvas com a ferramenta de Data table ligada ao passo de Human review, e este ligado ao conector Tool do Orquestrador; (3) chat de teste mostrando o pedido de aprovação com o nome da ferramenta, os parâmetros e os botões Approve e Deny; (4) a Data table `respostas_aprovadas` vazia após o Deny; (5) a mesma tabela com uma linha após o Approve.

**Etapa 1 — Crie a tabela de respostas**
No n8n, crie uma Data table chamada `respostas_aprovadas` com três colunas de texto: `ticket`, `categoria` e `resposta`. (O local do menu pode variar; procure "Data tables" no projeto.)

**Etapa 2 — Abra o painel de ferramentas do Orquestrador**
No workflow `triagem-multiagente`, clique no conector Tool do Orquestrador para abrir o painel de ferramentas.

**Etapa 3 — Ative a revisão humana**
Na seção **Human review**, escolha o canal **Chat** (o chat do n8n).

**Etapa 4 — Conecte a ferramenta de registro atrás da revisão**
Adicione uma ferramenta de **Data table** com a operação de inserir linha na tabela `respostas_aprovadas` e conecte-a ao conector de ferramentas do passo de revisão humana (não direto ao Orquestrador). Renomeie para `Registrar resposta`. Deixe o modelo definir os três campos.

**Etapa 5 — Explique a regra ao orquestrador**
No fim do System Message do Orquestrador, acrescente:
> Depois de obter a resposta do especialista, use a ferramenta Registrar resposta para gravar ticket, categoria e resposta. Essa ferramenta exige aprovação humana. Se a aprovação for negada, não tente de novo: diga ao usuário que a resposta não foi registrada e por quê.

**Etapa 6 — Salve e envie um ticket**
Salve o workflow, abra o chat de teste e envie o ticket 1 da Oficina 3.

🏁 Ponto de controle: o chat mostra um pedido de aprovação com o nome `Registrar resposta` e os valores que seriam gravados.

**Etapa 7 — Negue**
Clique em **Deny**.

**Etapa 8 — Confira que nada foi gravado**
Abra a Data table `respostas_aprovadas`.

🏁 Ponto de controle: a tabela está vazia e o agente explicou no chat que a resposta não foi registrada.

**Etapa 9 — Envie de novo e aprove**
Envie o ticket 3 da Oficina 3 e, no pedido de aprovação, clique em **Approve**.

**Etapa 10 — Confira que gravou**
Abra a Data table de novo.

🏁 Ponto de controle: agora existe exatamente uma linha, com o ticket 3, a categoria "Pedidos e entregas" e a resposta.

### ✅ Deu certo?

Com Deny, nada foi gravado e o agente explicou; com Approve, apareceu exatamente uma linha. A trava está na ferramenta, não na boa vontade do modelo.

### Verificação formativa

**Pergunta:** por que a aprovação humana fica na ferramenta `Registrar resposta`, e não nas consultas dos especialistas?
- a) Porque consultas são mais caras.
- b) Porque registrar é a ação com efeito; consultar só lê, e aprovar toda leitura travaria o fluxo sem ganho de segurança. **(correta)**
- c) Porque o n8n não permite aprovação em AI Agent Tool.
- d) Porque o modelo não respeita instruções em especialistas.

Feedback de acerto: isso! Ponha o portão onde a ação tem consequência: gravar, enviar, apagar, comprar.
Feedback de erro: o critério não é preço nem limitação da ferramenta — o n8n até aceita revisão humana dentro de subagentes. O critério é o efeito da ação.

### 🚑 Se travar (Solução de Problemas)

| Problema | O que fazer |
|---|---|
| Não aparece a seção Human review | Ela existe desde o n8n 2.6. No self-hosted, atualize; no Cloud, confira a versão em Settings |
| Não aparece a ferramenta de Data table | Use outra ferramenta de efeito interno e observável disponível na sua versão; o importante é conseguir ver se a ação aconteceu ou não |
| A linha foi gravada sem pedir aprovação | A ferramenta está ligada direto ao Orquestrador. Ligue-a ao conector do passo de revisão humana |
| Depois do Deny o agente tenta de novo | Confira a frase "não tente de novo" no System Message do Orquestrador |

### 🚀 Quer ir além?

Monte uma avaliação "light" na aba **Evaluations** do workflow com os seis tickets e a coluna de gabarito, usando a métrica **Categorization** (1 para rota certa, 0 para errada). Valide: a aba mostra nota por caso e média.

---

# Projeto Final — Mini-central de triagem verificada

## Descrição

- **Objetivos da Aula:** integrar decisão, desenho, execução, supervisão e avaliação numa entrega autônoma: cartões de papel com critério de parada, dez casos com gabarito, aprovação humana e comparação com um agente único.
- **Habilidades Esperadas:** você entrega sozinho uma equipe de agentes documentada, medida contra um gabarito e comparada a um agente único, e registra a decisão de manter ou simplificar.

## Conteúdo

### 🎯 A missão

A gerência quer saber se a triagem com especialistas vale a pena. Sua missão: documentar a equipe, rodar dez tickets novos, medir o acerto, rodar os mesmos dez tickets com um agente único e entregar uma recomendação de uma página.

Tickets do projeto (dataset Bitext, em inglês):

| # | Ticket | Gabarito |
|---|---|---|
| 1 | where can i check the allowed payment modalities | Financeiro |
| 2 | can i see under what circumstances can i ask for a refund | Financeiro |
| 3 | i dont know what i need to do to locate invoice #85632 | Financeiro |
| 4 | I need support trying to edit my shipping address | Pedidos e entregas |
| 5 | checking the available options for shipment | Pedidos e entregas |
| 6 | i missed several items in purchase {{Order Number}} | Pedidos e entregas |
| 7 | I want to leave feedback about your services | Conta e relacionamento |
| 8 | can uhelp me to get in touch with customer support | Conta e relacionamento |
| 9 | i have a problem with creating a {{Account Type}} account | Conta e relacionamento |
| 10 | can uhelp me to unsubscribe from the corporate newsletter | Conta e relacionamento |

### 👐 Execução em etapas (bloco Process)

- **📸 Sugestão de Prints:** (1) lista de workflows do n8n com `triagem-multiagente` e `triagem-agente-unico` lado a lado; (2) canvas de `triagem-agente-unico` com um só AI Agent e a ferramenta Registrar resposta atrás do Human review; (3) a Data table `respostas_aprovadas` com as linhas do projeto.

**Etapa 1 — Escreva os cartões de papel**
Num documento, preencha um cartão para cada especialista com: PAPEL, MISSÃO, RECEBE, ENTREGA, FERRAMENTAS PERMITIDAS, PROIBIDO, PARA QUANDO (inclua Max Iterations = 3) e SE FALHAR.

**Etapa 2 — Escolha e justifique o roteamento**
No mesmo documento, escreva duas frases: você vai usar o orquestrador por agente ou o Switch? Por quê?

**Etapa 3 — Rode os dez tickets na equipe**
No workflow `triagem-multiagente`, envie os dez tickets, um por vez. Aprove só as respostas que você considerar corretas; negue as outras.

**Etapa 4 — Anote o acerto da equipe**
Para cada ticket, anote a categoria e compare com o gabarito. Conte os acertos de 0 a 10.

**Etapa 5 — Duplique o workflow**
Duplique `triagem-multiagente` e renomeie a cópia para `triagem-agente-unico`.

**Etapa 6 — Transforme a cópia em agente único**
Na cópia, apague os três AI Agent Tool. Mantenha `Registrar resposta` atrás do Human review (o AI Agent precisa de pelo menos uma ferramenta).

**Etapa 7 — Reescreva o System Message do agente único**
Substitua o System Message por:
> Você é o atendente de triagem de uma loja virtual. Classifique cada ticket em Financeiro (fatura, pagamento, reembolso), Pedidos e entregas (alterar pedido, itens faltando, endereço, envio, prazo) ou Conta e relacionamento (conta, newsletter, assinatura, atendente, reclamações e elogios). Responda em português, neste formato: categoria: <categoria> | resposta: <até três frases> | precisa_humano: <sim ou não>. Depois use Registrar resposta, que exige aprovação; se negada, não tente de novo.

**Etapa 8 — Rode os dez tickets no agente único**
Envie os mesmos dez tickets e anote categoria e acertos de 0 a 10.

**Etapa 9 — Compare o uso**
No painel do seu provedor de IA, confira o uso do dia e estime quanto cada versão consumiu (ou compare o número de passos de uma execução de cada versão em Executions).

**Etapa 10 — Escreva a recomendação**
Em até uma página: acertos de cada versão, uso, quantas respostas você negou e por quê, e qual versão você recomenda manter.

### 🏁 Como saber que terminou

- [ ] Três cartões de papel completos, todos com PROIBIDO e PARA QUANDO.
- [ ] Escolha de roteamento justificada em duas frases.
- [ ] Dez tickets rodados na equipe, com acerto contado (meta: 8 ou mais).
- [ ] Os mesmos dez tickets rodados no agente único, com acerto contado.
- [ ] Nenhuma linha gravada em `respostas_aprovadas` sem sua aprovação.
- [ ] Comparação de uso registrada.
- [ ] Recomendação escrita, dizendo qual versão manter e por quê.

---

# A Parte dos Dez — Atalhos que Salvam sua Equipe de Agentes

1. **Comece com um agente.** Ele é a sua linha de base; sem ela, não há como dizer se a equipe melhorou.
2. **Escreva a description como anúncio de vaga.** Curta, específica, com as palavras que aparecem nas tarefas.
3. **Dê só as ferramentas necessárias.** Revisor não precisa editar; consultor não precisa gravar.
4. **Defina quando parar.** Max Iterations no n8n, maxTurns no Claude Code; em ciclos de correção, duas ou três rodadas bastam.
5. **Peça saída estruturada.** Campos fixos (categoria, resposta, precisa_humano) deixam o próximo agente trabalhar sem adivinhar.
6. **Passe identificadores, não textões.** Menos tokens e menos dados pessoais circulando.
7. **Teste cada especialista sozinho** antes de ligá-lo ao orquestrador.
8. **Use Switch quando a categoria for previsível.** Roteamento por agente fica para os casos ambíguos.
9. **Ponha o portão humano na ação, não na leitura.** Gravar, enviar, apagar e comprar passam por aprovação.
10. **Repita o mesmo gabarito depois de cada mudança.** É o seu teste de regressão.

---

# Conseguiu! E agora?

Você montou uma equipe no Claude Code, outra no n8n, pôs um humano no portão e — o mais raro — mediu a central de triagem contra um agente único. Isso é o que separa quem fala de multiagentes de quem sabe quando usá-los.

Para continuar: aplique o mesmo roteiro (cartão, gabarito, comparação) numa tarefa do seu trabalho, com dados fictícios primeiro. Quando quiser ir mais fundo em proteção de ferramentas e conexões, o próximo passo da trilha é o curso Segurança em MCP.

---

# Destino dos achados da auditoria

| Achado (02-analise-hands-on) | Destino nesta versão |
|---|---|
| Sem preparação / instalação vaga | Etapas 1–8 da Oficina 1 (Claude Code) e 1–5 da Oficina 3 (n8n), com comandos por sistema e app Desktop |
| Etapas compostas | Uma etapa por revisor e por especialista, com texto exato |
| Subagente não reconhecido | Etapas 12–13 da Oficina 1 + Solução de Problemas |
| Gabarito do kata não usado | Etapa 15 da Oficina 1 (três achados esperados) |
| Edição pela conversa principal | Oficina 2 inteira (Etapas 1–4 e verificação formativa). **Decisão:** o teste de menor privilégio ficou na Oficina 2, não na 1, para equilibrar o tempo |
| `/usage` mal definido | Desafio opcional da Oficina 2 (comparação com agente único, movida para "Quer ir além?" pela opção A de carga horária) |
| Chat Model por especialista | Etapa 10 da Oficina 3 + Solução de Problemas |
| Descriptions e System Message ausentes | Textos verbatim nas Oficinas 3, 4 e Projeto |
| Tickets indefinidos / em inglês | Tabelas de tickets com gabarito; box 📌; tickets de taxa de cancelamento (CANCEL), ambíguos entre Financeiro e Pedidos, foram deixados de fora |
| Êxito sem lugar de conferência | Pontos de controle 🏁 em todas as oficinas |
| E-mail real | Substituído por Data table + canal Chat do n8n (Oficina 4) |
| Chave de API sem cuidado | Etapas 1 e 5 da Oficina 3, box ⚠️ e Solução de Problemas |
| Sem verificação formativa | Uma por oficina |
| Projeto repetitivo | Projeto exige escolha de roteamento, cartões, comparação e recomendação |
| "Se travar" curto | 3 ou 4 problemas por oficina |
| Experimental sem aviso | Aviso de custo e status no "Quer ir além?" da Oficina 2 |
