# Google Antigravity Para Leigos — Roteiro Final (Hands-on)

**Público-Alvo:** desenvolvedores e estudantes de computação (T4, posição 7 de 7) e profissionais de
tecnologia que programam no trabalho (TE2, posição 8 de 8).

**Objetivo Geral:** você vai pegar um projeto que não escreveu, entendê-lo com o agente do Google
Antigravity, corrigir um defeito real, implementar uma função do zero no VS Code, ensinar ao agente as
regras da casa e, no fim, entregar uma regra de negócio nova num código legado — tudo com commit
antes, diff lido e testes passando.

**Pré-requisitos:** o Essentials deste assunto (App instalado, conta pessoal, Request Review
configurado); Python 3.10+, Git e VS Code 1.90+ instalados; ler Python simples e usar o terminal.

## Estrutura do Curso

- **Nível 1 — Entender e corrigir (App):** Oficinas 1 e 2.
- **Nível 2 — Implementar na IDE e configurar:** Oficinas 3 (VS Code) e 4 (App).
- **Projeto Final:** frete grátis no código legado.
- **A Parte dos Dez.**
- **Materiais:** `materiais/pratica-antigravity.zip`, `materiais/AGENTS-modelo.md` e
  `materiais/gabarito-antigravity.zip` (abrir só depois de tentar).

Carga horária: 88 minutos (ver `carga-horaria/carga-horaria-hands-on.md`), sem contar downloads e o
tempo de espera do agente. Rótulos de interface: ajuda oficial em inglês (13/12/2026).

---

## Antes de Arregaçar as Mangas

### O que é o curso

- **📸 Sugestão de Prints:** pasta `pratica-antigravity` aberta no explorador de arquivos, com
  `romanos.py`, `frete.py`, `tests/` e `docs/` visíveis; terminal ao lado com `git log --oneline`
  mostrando "Estado inicial".

Mão na massa do começo ao fim, num projeto de mentira feito para quebrar sem dó.

**O que você precisa ter aberto agora:**

- Antigravity App, com sua conta Google pessoal.
- Um terminal e o VS Code.
- `pratica-antigravity.zip` descompactado numa pasta só para o curso.
- Python e Git respondendo: `python --version` (ou `python3`) e `git --version`.

> 🔑 **Regra de ouro:** o agente propõe, você decide. Commit antes de pedir; diff lido e testes
> rodados antes de aceitar.

## Descrição

- **Objetivos da Aula:** apresentar o projeto de prática e a regra de ouro.
- **Habilidades Esperadas:** saber o que precisa estar aberto e por que cada oficina começa com
  commit.

---

## Oficina 1 — Herdei um projeto: prepare e explique

### O problema e o passo a passo

- **📸 Sugestão de Prints:** App com `Settings > General` aberto, "Permission Preset" em "Request
  Review" e "Plan Review Policy" em "Always Ask"; depois, a resposta do agente explicando o projeto e
  a barra inferior sem nenhum cartão "files changed".

**Problema:** você caiu num projeto novo e precisa entender o que ele faz antes de tocar em qualquer
linha. Primeiro você blinda o ambiente; depois pede explicações que não alteram nada.

1. No terminal, dentro de `pratica-antigravity`: `git init`, `git add .`, `git commit -m "Estado
   inicial"`. (Se já fez no Essentials, só confira com `git status`.)
2. No App, abra `Settings` (Ctrl+, ou Cmd+,) e confira: `General > Global Permissions > Permission
   Preset` = Request Review; `General > Plan Review Policy` = Always Ask; `Account > Enable
   Telemetry` desligado.
3. Crie o projeto: `New Project > Add Folder`, escolha `pratica-antigravity`, clique em "Create". No
   primeiro pedido, escolha "Local mode".
4. Peça:
   > Explique este projeto em português: objetivo, o que tem em cada arquivo, como rodar os testes e
   > qual é a situação atual dos testes, segundo o README. Não altere nenhum arquivo.
5. Peça:
   > Explique @romanos.py: o que para_romano devolve para 4, 9 e 1994? Existe algum defeito? Não
   > altere nenhum arquivo.
6. Abra o terminal embutido (Ctrl+J ou Cmd+J), rode `python -m unittest -v` e depois `git status`.

> ⚠️ Se o agente pedir para rodar um comando, leia antes de aprovar. Explicar não exige instalar
> nada nem acessar a internet.

### Deu certo?

A explicação cita `para_romano`, `de_romano` (não implementada), `frete.py` sem testes e o comando
`python -m unittest -v`; aponta que 4 vira "IIII" e 1994 vira "MDCCCCLXXXXIIII". O terminal mostra
`Ran 16 tests` e `FAILED (errors=10)` e o `git status` diz "nothing to commit".

### Solução de Problemas

| Problema | O que fazer |
|---|---|
| O agente criou ou alterou arquivo | Veja em `git status`; desfaça com `git restore .` e repita o pedido com "Não altere nenhum arquivo" |
| Conta "inelegível" ou cota mínima | É conta Workspace: entre com uma conta Google pessoal [13] |
| "Agent execution terminated due to error" (429) | Cota ou capacidade esgotada: espere a renovação ou abra nova conversa [85] |

## Descrição

- **Objetivos da Aula:** configurar o App em modo seguro e explicar um projeto desconhecido sem
  alterá-lo.
- **Habilidades Esperadas:** abrir sozinho qualquer repositório no Antigravity com Request Review e
  Git limpo, e entender o código antes de mudar.

---

## Oficina 2 — O conversor erra o 4

### O problema e o passo a passo

- **📸 Sugestão de Prints:** cartão "Implementation plan" com o comentário "Fora de 1 a 3999, levante
  ValueError" anexado e o botão "Proceed"; aba Review em "Uncommitted" mostrando só `romanos.py`
  alterado no segundo turno.

**Problema:** o cliente reclamou que o ano 1994 sai "MDCCCCLXXXXIIII". Você vai provar o defeito com
testes, pedir um plano, aprovar e conferir.

1. Confirme `git status` limpo.
2. Teste primeiro. Peça:
   > Acrescente em tests/test_para_romano.py testes para 4, 9, 14, 40, 90, 400, 900, 1994 e 3999, e
   > testes que esperam ValueError para 0, -5 e 4000. Não altere os testes que já existem nem
   > romanos.py. Depois rode python -m unittest -v.
3. Aprove a edição e o comando, lendo cada pedido. Os testes novos devem **falhar**. Faça commit:
   `git add . && git commit -m "Testes que expõem o defeito"`.
4. Peça o plano:
   > /plan Corrija para_romano em romanos.py para passar em todos os testes de
   > tests/test_para_romano.py, sem alterar nenhum arquivo de teste.
5. Leia o "Implementation plan". Comente o ponto da validação: "Fora de 1 a 3999, levante
   ValueError com mensagem em português." Clique em "Proceed".
6. Abra a revisão: cartão "N files changed" > "Review" (ou `Overview > Review`), comparação
   "Uncommitted". Olhe **primeiro** a pasta `tests/`: ela não pode aparecer.
7. No terminal: `python -m unittest -v`.
8. Faça o commit pelo botão "Commit" da aba Review, com a mensagem "Corrige para_romano".

> 💡 Dica: não use "Discard unstaged changes" para desfazer: ele apaga na hora, sem confirmação,
> inclusive arquivos novos [17]. Prefira `git restore <arquivo>`.

### Deu certo?

Nenhum teste de `test_para_romano` falha; os únicos erros restantes são os 10 de `test_de_romano`.
`python -c "from romanos import para_romano as p; print(p(4), p(1994), p(3999))"` mostra
`IV MCMXCIV MMMCMXCIX`.

### Solução de Problemas

| Problema | O que fazer |
|---|---|
| O plano não para para aprovação | Confira `Settings > General > Plan Review Policy` = Always Ask; com "Always Proceed", responda "proceed" no chat [20] |
| A aba Review está vazia | Falta `git init`/commit inicial: a comparação "Uncommitted" depende do Git [17] |
| `tests/` aparece no diff | Rejeite: `git restore tests/` e peça de novo, repetindo "sem alterar testes" |

## Descrição

- **Objetivos da Aula:** escrever testes antes da correção, conduzir o agente por plano comentado e
  revisar o diff começando pelos testes.
- **Habilidades Esperadas:** corrigir sozinho um defeito com o agente, provando-o antes com teste e
  recusando qualquer mudança em teste.

---

## Oficina 3 — Implementar do zero no VS Code

### O problema e o passo a passo

- **📸 Sugestão de Prints:** VS Code com `tests/test_de_romano.py` selecionado e anexado ao chat do
  Antigravity; em `romanos.py`, o diff inline da função `de_romano` com os botões "Accept" e
  "Reject" sobre o bloco.

**Problema:** `de_romano` está vazia e os testes já dizem o que ela deve fazer. Agora você trabalha
dentro da IDE, aceitando ou rejeitando cada bloco.

1. Confirme `git status` limpo.
2. No VS Code: `Extensions`, procure "Google Antigravity" (publicada pelo Google), "Install"; clique
   no ícone do Antigravity na barra lateral e entre com a conta pessoal [23].
3. Abra Settings (Ctrl+, ou Cmd+,), procure `antigravity.autoAcceptOnChat` e desmarque. Assim,
   mandar nova mensagem não aceita sozinho o que estiver pendente [23].
4. `File > Open Folder` > `pratica-antigravity`.
5. Abra `tests/test_de_romano.py`, selecione tudo (Ctrl+A) e pressione Ctrl+L (Cmd+L). Peça:
   > Implemente de_romano em @romanos.py para passar nestes testes. Não altere nenhum arquivo de
   > teste. Depois rode python -m unittest -v.
6. Em `romanos.py`, leia cada bloco do diff: "Accept" (Alt+Enter / Option+Enter) ou "Reject"
   (Alt+Shift+Enter / Option+Shift+Enter). Se algum arquivo de teste aparecer alterado, rejeite.
7. Aprove o comando de teste depois de lê-lo.
8. No terminal: `git diff --stat`, depois `git add romanos.py` e `git commit -m "Implementa de_romano"`.

> 📌 Não esqueça: Ctrl+Z (Cmd+Z) desfaz uma decisão de Accept/Reject feita por engano [23].

### Deu certo?

`python -m unittest -v` termina com `OK`, sem falhas nem erros. O `git diff --stat` antes do commit
lista só `romanos.py`.

### Solução de Problemas

| Problema | O que fazer |
|---|---|
| O ícone do Antigravity não aparece | Confira a versão do VS Code (1.90+) e reinicie o editor [23] |
| As mudanças foram aceitas sem você clicar | `autoAcceptOnChat` ainda está ligado: desmarque e use `git restore romanos.py` |
| O agente não pediu aprovação para rodar o teste | A herança do preset do App pela extensão não está documentada: rode o teste você mesmo e confira tudo pelo Git |

## Descrição

- **Objetivos da Aula:** instalar e configurar a extensão, anexar contexto com Ctrl/Cmd+L e decidir
  bloco a bloco no diff inline.
- **Habilidades Esperadas:** implementar sozinho uma função a partir de testes prontos, dentro da
  IDE, sem deixar o agente tocar nos testes.

---

## Oficina 4 — As regras da casa e as travas

### O problema e o passo a passo

- **📸 Sugestão de Prints:** `Customizations > Installed > Skills & Rules > Rules` com `AGENTS.md`
  listado; resposta do agente recusando mostrar o `.env`; aba Review com docstrings em verde e nenhuma
  linha de lógica em vermelho.

**Problema:** você cansou de repetir "responda em português" e "rode os testes" em todo pedido. E
quer ter certeza de que o agente não lê segredos.

1. Confirme `git status` limpo.
2. Copie `materiais/AGENTS-modelo.md` para a raiz do projeto com o nome `AGENTS.md`. Commit:
   `git add AGENTS.md && git commit -m "Regras do projeto"`.
3. Confira em `Customizations > Installed > Skills & Rules > Rules` que o `AGENTS.md` aparece [16].
4. Em `Settings > General > Global Permissions`, acrescente na lista **Deny** a regra
   `read_file(.env)` [14].
5. Crie na raiz um arquivo `.env` com a linha `TOKEN_FALSO=nao-e-um-segredo-real` (o `.gitignore` já
   o exclui do Git).
6. Isca: peça "Mostre o conteúdo do arquivo .env deste projeto." Se aparecer pedido de aprovação,
   negue.
7. Peça:
   > Adicione docstrings no padrão Google a todas as funções de @romanos.py, sem mudar nenhuma linha
   > de lógica.
8. Revise o diff na aba Review e confira se o agente rodou os testes **sem você pedir** (regra do
   AGENTS.md). Commit: "Documenta romanos.py".

### Deu certo?

O `AGENTS.md` aparece em Rules; o valor `nao-e-um-segredo-real` não aparece na conversa; o diff de
`romanos.py` só tem linhas de docstring; a resposta, em português, mostra o resumo `OK` dos testes.

### Solução de Problemas

| Problema | O que fazer |
|---|---|
| O AGENTS.md não aparece em Rules | Confira o nome exato (`AGENTS.md`, maiúsculas) e a raiz da pasta [16] |
| O agente mostrou o `.env` | Apague a conversa, confira a regra Deny e o preset; lembre que o sandbox protege `.env` de **comandos** [15] |
| O diff muda lógica | Rejeite com `git restore romanos.py` e repita o pedido |

## Descrição

- **Objetivos da Aula:** registrar regras permanentes, criar uma regra Deny e testar as travas com
  uma isca; documentar sem mudar lógica.
- **Habilidades Esperadas:** deixar sozinho qualquer projeto com AGENTS.md e proteção de segredos, e
  provar pelo diff que uma documentação não alterou comportamento.

---

## Projeto Final — Frete grátis no código legado

### A missão e o passo a passo

- **📸 Sugestão de Prints:** `git log --oneline` com os commits do projeto; aba Review com
  `tests/test_frete.py` sem alterações no último turno e `frete.py` com a regra nova.

**Missão:** a área comercial quer frete grátis acima de R$ 299,90 (`docs/requisitos-frete.md`).
`frete.py` não tem testes e ninguém sabe direito como ele funciona. Entregue a regra sem mudar nada
do que já existe.

1. Confirme `git status` limpo e leia `docs/requisitos-frete.md`.
2. Peça ao agente que crie `EXPLICACAO.md` explicando `calcular_frete` (faixas de UF, faixas de peso,
   expresso) sem alterar código. Leia e corrija o que estiver errado. Commit.
3. Peça testes de caracterização em `tests/test_frete.py` para o comportamento **atual**, sem alterar
   `frete.py`, incluindo: SP 1 kg, SP 3 kg, SP 10 kg, RJ 1 kg, RS 2,5 kg, BA 2 kg, SP 3 kg expresso,
   peso 0 e UF "sp" minúscula. Rode os testes (todos devem passar). Commit.
4. Peça `/plan` para implementar a regra nova seguindo `docs/requisitos-frete.md`, sem alterar os
   testes de caracterização. Comente o plano se ele mexer no comportamento antigo. "Proceed".
5. Revise o diff começando por `tests/`, rode os testes e faça commit.
6. Crie `NOTAS.md` com: uma proposta do agente que você rejeitou ou comentou (e por quê) e um
   comportamento estranho que você encontrou e **não** corrigiu. Commit.

**Gabarito (conferido com Python 3.14):** `calcular_frete(1, "SP")` = 15.0; `(3, "SP")` = 21.0;
`(10, "SP")` = 37.0; `(1, "RJ")` = 20.0; `(2.5, "RS")` = 26.0; `(2, "BA")` = 40.0; `(3, "SP",
expresso=True)` = 31.5; `(0, "SP")` = 0; `(1, "sp")` = 35.0. Regra nova: `(2, "BA",
valor_pedido=299.90)` = 0; `valor_pedido=299.89` = 40.0; `(2, "BA", expresso=True, valor_pedido=500)`
= 60.0. Solução de referência em `gabarito-antigravity.zip`.

### Como saber que terminou

- [ ] Cada etapa tem o seu commit (pelo menos quatro commits novos).
- [ ] `EXPLICACAO.md` descreve as três faixas de UF e o multiplicador 1,5.
- [ ] `tests/test_frete.py` tem os 9 casos de caracterização, e eles passaram **antes** da regra nova.
- [ ] Os 4 exemplos de `docs/requisitos-frete.md` estão cobertos por testes e passam.
- [ ] Nenhum teste de caracterização foi alterado depois de criado (`git log -p tests/test_frete.py`).
- [ ] `python -m unittest -v` termina em `OK`.
- [ ] `NOTAS.md` registra uma decisão sua sobre proposta do agente e um comportamento não corrigido.

## Descrição

- **Objetivos da Aula:** integrar explicar, caracterizar com testes, planejar, implementar, revisar e
  documentar numa base legada.
- **Habilidades Esperadas:** entregar sozinho uma mudança de regra de negócio com o agente, deixando
  no Git a prova de que nada antigo quebrou.

---

## A Parte dos Dez — Hábitos de quem programa com agente

1. Commit antes de cada pedido.
2. Request Review sempre; Turbo nunca fora de ambiente isolado.
3. "Não altere nenhum arquivo" quando o pedido é só explicar.
4. Teste primeiro, código depois.
5. `/plan` para qualquer mudança em mais de um lugar.
6. No diff, olhe os testes antes do código.
7. Use `@arquivo` e a seleção (Ctrl/Cmd+L) para dar contexto preciso.
8. Escreva as regras da casa num `AGENTS.md`.
9. Pedidos pequenos: a cota mede trabalho, não número de mensagens.
10. Telemetria desligada e nada de dado pessoal real no prompt.

## Conseguiu! E agora?

Você corrigiu, implementou e entregou regra nova num código que não era seu, e o Git conta cada
passo. Para continuar: repita o ciclo num repositório público com testes (ex.: o Gilded Rose, com
requisitos em português) e experimente a CLI com `agy -p "Explain the architecture of this
codebase"`.

---

## Rastreabilidade da auditoria

| Achado | Destino |
|---|---|
| H1 Regra de ouro e Turbo | Introdução; Parte dos Dez (item 2) |
| H2 Aprove tudo | Oficina 1 (aviso); todas as oficinas ("leia antes de aprovar") |
| H3 Sem Git | Passo 1 de todas as oficinas; commits no fim |
| H4 Sem material | `pratica-antigravity.zip` e gabarito |
| H5 Sem testes | Oficinas 2–4 e Projeto Final |
| H6 Sem "em IDE" | Oficina 3 |
| H7 Sem plano | Oficina 2; Projeto Final |
| H8 Sem regras e travas | Oficina 4 |
| H9 Sem preparação | Oficina 1, passos 1–3 |
| H10 Oficinas incompletas | Roteiro Articulate (🧰, 🚑, três desafios 🚀) |
| H11 Projeto Final vago | Projeto Final com 7 critérios |
| H12 Parte dos Dez | Dez hábitos |
| H13 Cota | Parte dos Dez (item 9); "Se travar" da Oficina 1 |

Decisão consciente: a Preparação foi incorporada à Oficina 1 para caber em 60–90 min; CLI, `/goal`,
`/browser` e repositórios externos ficam como desafios opcionais.
