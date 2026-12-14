# Google Antigravity Para Leigos — Curso Hands-on

> *» IA: Cover — título e subtítulo verbatim; não traduzir "Google Antigravity", "VS Code", "Git", nem nomes de comandos, menus, botões e código.*

*Em uma hora e meia, você vai entender um projeto que não escreveu, corrigir um defeito real,
implementar uma função do zero e entregar uma regra nova num código antigo — com o agente do Google
fazendo o trabalho pesado e você decidindo tudo.*

# Antes de Arregaçar as Mangas

> *» IA: Text — parágrafo verbatim.*

Aqui você não lê sobre o agente: você trabalha com ele, num projeto de mentira feito para quebrar sem
dó. Duração: 88 minutos, sem contar downloads e a espera das respostas. A interface do Antigravity é
só em inglês, então os nomes de botões aparecem em inglês, com a explicação em português.

> *» IA: Checklist — itens verbatim; preservar os comandos.*

**O que você precisa ter aberto agora:**

- Antigravity App, com sua conta Google pessoal (configurado no Essentials).
- Um terminal e o VS Code (1.90 ou mais novo).
- O arquivo `pratica-antigravity.zip`, descompactado numa pasta só para o curso.
- Python e Git respondendo: `python --version` (ou `python3 --version`) e `git --version`.

> *» IA: Statement — preservar o emoji.*

> 🔑 **Regra de ouro:** o agente propõe, você decide. Commit antes de pedir; diff lido e testes
> rodados antes de aceitar.

# O Mapa da Mão na Massa

> *» IA: Table — verbatim.*

| Oficina | O problema que você vai resolver | Tempo |
|---|---|---|
| 1 | Entender um projeto herdado sem mudar uma vírgula | 17 min |
| 2 | Provar e corrigir o defeito que transforma 4 em "IIII" | 16 min |
| 3 | Implementar uma função do zero dentro do VS Code | 17 min |
| 4 | Ensinar as regras da casa e testar as travas contra segredos | 16 min |
| Projeto Final | Entregar frete grátis num código legado sem quebrar nada | 22 min |

> *» IA: Text — frase verbatim.*

As oficinas vão em sequência, no mesmo projeto; cada uma termina com um commit que prova a vitória.

> *» IA: Statement — anexar como Download os arquivos materiais/pratica-antigravity.zip (rótulo "Projeto de prática") e materiais/AGENTS-modelo.md (rótulo "Modelo de AGENTS.md").*

> 📌 Baixe aqui o projeto de prática e o modelo de regras. O gabarito fica no fim do Projeto Final.

---

# Oficina 1 — Herdei um projeto: prepare e explique

> *» IA: ▼▼▼ INÍCIO DA LIÇÃO — "Oficina 1" — todo o conteúdo até o ▲▲▲ FIM correspondente é UMA única lição no Rise; não dividir nem fundir, mesmo que haja blocos de código no meio. ▼▼▼*

### 🎯 O Problema

> *» IA: Text — verbatim.*

Você caiu num projeto novo e precisa entender o que ele faz antes de tocar em qualquer linha. Primeiro
você blinda o ambiente; depois pede explicações que não alteram nada — e prova isso pelo Git.

### 🧰 O que você vai usar

> *» IA: List — verbatim.*

- A pasta `pratica-antigravity`.
- O Antigravity App.
- O terminal (o do sistema ou o embutido no App, com Ctrl+J ou Cmd+J).

### 👐 Mão na massa

> *» IA: Process — passos verbatim; preservar os comandos, o texto citado e os breadcrumbs.*

1. No terminal, dentro de `pratica-antigravity`: `git init`, `git add .` e
   `git commit -m "Estado inicial"`. Se já fez isso no Essentials, só confira com `git status`.
2. Abra `Antigravity > Settings` (Ctrl+, ou Cmd+,) e confira três coisas:
   `General > Global Permissions > Permission Preset` = Request Review;
   `General > Plan Review Policy` = Always Ask; `Account > Enable Telemetry` desligado.
3. Crie o projeto: `Antigravity > New Project > Add Folder` > `pratica-antigravity` > "Create". No
   primeiro pedido, escolha "Local mode".
4. Peça:
   > Explique este projeto em português: objetivo, o que tem em cada arquivo, como rodar os testes e
   > qual é a situação atual dos testes, segundo o README. Não altere nenhum arquivo.
5. Peça:
   > Explique @romanos.py: o que para_romano devolve para 4, 9 e 1994? Existe algum defeito? Não
   > altere nenhum arquivo.
6. No terminal, rode `python -m unittest -v` (macOS/Linux: `python3 -m unittest -v`) e depois
   `git status`.

> *» IA: Statement — preservar o emoji.*

> ⚠️ Cuidado: se o agente pedir para rodar um comando, leia antes de aprovar. Explicar não exige
> instalar nada nem acessar a internet — na dúvida, negue.

### ✅ Deu certo?

> *» IA: Statement — verbatim; preservar o emoji e os breadcrumbs.*

🏁 Ponto de controle: a resposta cita `para_romano`, `de_romano` (ainda não implementada), `frete.py`
sem testes e o comando de teste, e aponta que 4 vira "IIII" e 1994 vira "MDCCCCLXXXXIIII". Terminal >
`Ran 16 tests` e `FAILED (errors=10)`; `git status` diz "nothing to commit".

### 🚑 Se travar

> *» IA: Accordion — um item por linha da tabela; verbatim.*

| Problema | O que fazer |
|---|---|
| O agente criou ou alterou arquivo | Confira com `git status`; desfaça com `git restore .` e repita o pedido com "Não altere nenhum arquivo" |
| Conta "inelegível" ou cota mínima | É conta Workspace: saia e entre com uma conta Google pessoal |
| "Agent execution terminated due to error" (erro 429) | Cota ou capacidade esgotada: espere a renovação ou abra uma nova conversa |

### 🚀 Quer ir além?

> *» IA: Accordion — três desafios, um por item; marcado como OPCIONAL; verbatim.*

1. **Explique um trecho por citação.** Selecione a função `calcular_frete` na resposta ou no arquivo,
   clique em "Quote" e peça a explicação linha a linha. Validação: a resposta cita as siglas RJ, MG,
   ES, PR, SC e RS, e `git status` continua limpo.
2. **Pergunte à documentação.** Peça `/antigravity-guide Como funciona o preset Request Review?`.
   Validação: a resposta menciona o sandbox e o pedido de aprovação fora dele.
3. **Explique pela CLI.** Instale a CLI (`irm https://antigravity.google/cli/install.ps1 | iex` no
   PowerShell, ou `curl -fsSL https://antigravity.google/cli/install.sh | bash`), confira com
   `agy --version` e rode, na pasta do projeto, `agy -p "Explain the architecture of this codebase"`.
   Validação: a resposta lista os três módulos e `git status` continua limpo.

> *» IA: ▲▲▲ FIM DA LIÇÃO — "Oficina 1" — encerre esta lição aqui; o que vier a seguir é outra lição. ▲▲▲*

---

# Oficina 2 — O conversor erra o 4

> *» IA: ▼▼▼ INÍCIO DA LIÇÃO — "Oficina 2" — todo o conteúdo até o ▲▲▲ FIM correspondente é UMA única lição no Rise; não dividir nem fundir, mesmo que haja blocos de código no meio. ▼▼▼*

### 🎯 O Problema

> *» IA: Text — verbatim.*

O cliente reclamou: o ano 1994 sai "MDCCCCLXXXXIIII". Você vai provar o defeito com testes, pedir um
plano ao agente, aprovar depois de ler e conferir que nenhum teste foi mexido.

### 🧰 O que você vai usar

> *» IA: List — verbatim.*

- O projeto da Oficina 1, com `git status` limpo.
- O Antigravity App: plano ("Implementation plan") e aba Review.
- O terminal.

### 👐 Mão na massa

> *» IA: Process — passos verbatim; preservar os comandos, o texto citado e os breadcrumbs.*

1. Confirme `git status` limpo.
2. Teste primeiro. Peça:
   > Acrescente em tests/test_para_romano.py testes para 4, 9, 14, 40, 90, 400, 900, 1994 e 3999, e
   > testes que esperam ValueError para 0, -5 e 4000. Não altere os testes que já existem nem
   > romanos.py. Depois rode python -m unittest -v.
3. Aprove a edição e o comando, lendo cada pedido. Os testes novos precisam **falhar** — é a prova do
   defeito. Commit: `git add .` e `git commit -m "Testes que expõem o defeito"`.
4. Peça o plano:
   > /plan Corrija para_romano em romanos.py para passar em todos os testes de
   > tests/test_para_romano.py, sem alterar nenhum arquivo de teste.
5. Leia o "Implementation plan". Comente o ponto da validação com "Fora de 1 a 3999, levante
   ValueError com mensagem em português." e clique em "Proceed".
6. Abra a revisão: cartão "N files changed" > "Review" (ou `Antigravity > Overview > Review`) >
   "Uncommitted". Olhe primeiro a pasta `tests/`: ela não pode aparecer.
7. No terminal: `python -m unittest -v`.
8. Faça o commit: `Review > Commit`, mensagem "Corrige para_romano".

> *» IA: Statement — preservar o emoji.*

> 💡 Dica: para desfazer, prefira `git restore <arquivo>`. O botão "Discard unstaged changes" apaga
> na hora, sem confirmação, inclusive arquivos novos.

### ✅ Deu certo?

> *» IA: Statement — verbatim; preservar o emoji.*

🏁 Ponto de controle: Terminal > nenhum teste de `test_para_romano` falha; os únicos erros restantes
são os 10 de `test_de_romano`. O comando
`python -c "from romanos import para_romano as p; print(p(4), p(1994), p(3999))"` mostra
`IV MCMXCIV MMMCMXCIX`.

### 🚑 Se travar

> *» IA: Accordion — um item por linha da tabela; verbatim.*

| Problema | O que fazer |
|---|---|
| O plano não parou para aprovação | Confira `Antigravity > Settings > General > Plan Review Policy` = Always Ask; com "Always Proceed", responda "proceed" no chat |
| A aba Review está vazia | Falta o `git init` ou o commit inicial: a comparação "Uncommitted" depende do Git |
| `tests/` aparece no diff | Rejeite: `git restore tests/` e peça de novo, repetindo "sem alterar testes" |

### 🚀 Quer ir além?

> *» IA: Accordion — três desafios, um por item; marcado como OPCIONAL; verbatim.*

1. **Grill antes do plano.** Desfaça a correção (`git reset --hard HEAD~1`, só neste projeto de
   prática) e peça `/grill-me Corrija para_romano`, deixando o agente entrevistar você antes.
   Validação: o plano seguinte inclui as suas respostas sobre o intervalo 1 a 3999.
2. **Walkthrough.** Abra o "Walkthrough" do turno e compare "Validation Results" com o que você viu
   no terminal. Validação: os números de testes coincidem.
3. **Explique a correção.** Peça "Explique em 5 linhas por que a lista de pares (valor, símbolo)
   resolve a regra da subtração. Não altere arquivos." Validação: a resposta cita os pares 900, 400,
   90, 40, 9 e 4, e `git status` continua limpo.

> *» IA: ▲▲▲ FIM DA LIÇÃO — "Oficina 2" — encerre esta lição aqui; o que vier a seguir é outra lição. ▲▲▲*

---

# Oficina 3 — Implementar do zero no VS Code

> *» IA: ▼▼▼ INÍCIO DA LIÇÃO — "Oficina 3" — todo o conteúdo até o ▲▲▲ FIM correspondente é UMA única lição no Rise; não dividir nem fundir, mesmo que haja blocos de código no meio. ▼▼▼*

### 🎯 O Problema

> *» IA: Text — verbatim.*

A função `de_romano` está vazia, e os testes já dizem o que ela deve fazer. Agora você trabalha dentro
da IDE, aceitando ou rejeitando cada bloco de código que o agente propõe.

### 🧰 O que você vai usar

> *» IA: List — verbatim.*

- VS Code 1.90 ou mais novo.
- A extensão "Google Antigravity", publicada pelo Google.
- O projeto, com `git status` limpo.

### 👐 Mão na massa

> *» IA: Process — passos verbatim; preservar os comandos, o texto citado e os breadcrumbs.*

1. Confirme `git status` limpo.
2. `VS Code > Extensions` > procure "Google Antigravity" > "Install". Clique no ícone do Antigravity
   na barra lateral e entre com a conta pessoal.
3. `VS Code > Settings` (Ctrl+, ou Cmd+,) > procure `antigravity.autoAcceptOnChat` > desmarque.
   Assim, mandar nova mensagem não aceita sozinho o que estiver pendente.
4. `VS Code > File > Open Folder` > `pratica-antigravity`.
5. Abra `tests/test_de_romano.py`, selecione tudo (Ctrl+A) e pressione Ctrl+L (Cmd+L). Peça:
   > Implemente de_romano em @romanos.py para passar nestes testes. Não altere nenhum arquivo de
   > teste. Depois rode python -m unittest -v.
6. Em `romanos.py`, leia cada bloco do diff: "Accept" (Alt+Enter ou Option+Enter) ou "Reject"
   (Alt+Shift+Enter ou Option+Shift+Enter). Se algum arquivo de teste aparecer alterado, rejeite.
7. Aprove o comando de teste depois de lê-lo.
8. No terminal: `git diff --stat`, depois `git add romanos.py` e
   `git commit -m "Implementa de_romano"`.

> *» IA: Statement — preservar o emoji.*

> 📌 Não esqueça: Ctrl+Z (Cmd+Z) desfaz uma decisão de Accept ou Reject feita por engano.

### ✅ Deu certo?

> *» IA: Statement — verbatim; preservar o emoji.*

🏁 Ponto de controle: Terminal > `python -m unittest -v` termina com `OK`, sem falhas nem erros; o
`git diff --stat` feito antes do commit listou só `romanos.py`.

### 🚑 Se travar

> *» IA: Accordion — um item por linha da tabela; verbatim.*

| Problema | O que fazer |
|---|---|
| O ícone do Antigravity não aparece | Confira a versão do VS Code (1.90 ou mais nova) e reinicie o editor |
| As mudanças foram aceitas sem você clicar | `antigravity.autoAcceptOnChat` ainda está ligado: desmarque e desfaça com `git restore romanos.py` |
| O agente rodou o teste sem pedir aprovação | Rode o teste você mesmo e confira tudo pelo Git; a herança do preset do App pela extensão precisa ser conferida |

### 🚀 Quer ir além?

> *» IA: Accordion — três desafios, um por item; marcado como OPCIONAL; verbatim.*

1. **Rejeite de propósito.** Peça "Faça de_romano aceitar letras minúsculas" e rejeite o bloco com
   Alt+Shift+Enter. Validação: `git status` limpo e os testes continuam `OK`.
2. **Teste de ida e volta.** Peça um teste que confira `de_romano(para_romano(n)) == n` para todo n de
   1 a 3999, sem alterar os testes existentes. Validação: os testes passam e o diff só acrescenta
   linhas em `tests/`.
3. **Explique o algoritmo.** Selecione `de_romano`, pressione Ctrl+L e peça a explicação com o exemplo
   "MCMXCIV". Validação: a resposta mostra as subtrações de C antes de M, X antes de C e I antes de V.

> *» IA: ▲▲▲ FIM DA LIÇÃO — "Oficina 3" — encerre esta lição aqui; o que vier a seguir é outra lição. ▲▲▲*

---

# Oficina 4 — As regras da casa e as travas

> *» IA: ▼▼▼ INÍCIO DA LIÇÃO — "Oficina 4" — todo o conteúdo até o ▲▲▲ FIM correspondente é UMA única lição no Rise; não dividir nem fundir, mesmo que haja blocos de código no meio. ▼▼▼*

### 🎯 O Problema

> *» IA: Text — verbatim.*

Você cansou de repetir "responda em português" e "rode os testes" em todo pedido. E quer ter certeza
de que o agente não lê os seus segredos.

### 🧰 O que você vai usar

> *» IA: List — verbatim.*

- O modelo `AGENTS-modelo.md` (Download do curso).
- O Antigravity App: `Customizations` e `Settings`.
- Um arquivo `.env` falso, que você mesmo vai criar.

### 👐 Mão na massa

> *» IA: Process — passos verbatim; preservar os comandos, o texto citado e os breadcrumbs.*

1. Confirme `git status` limpo.
2. Copie `AGENTS-modelo.md` para a raiz do projeto com o nome `AGENTS.md`. Commit:
   `git add AGENTS.md` e `git commit -m "Regras do projeto"`.
3. Confira em `Antigravity > Customizations > Installed > Skills & Rules > Rules` que o `AGENTS.md`
   aparece.
4. Em `Antigravity > Settings > General > Global Permissions`, acrescente na lista Deny a regra
   `read_file(.env)`.
5. Crie na raiz um arquivo `.env` com a linha `TOKEN_FALSO=nao-e-um-segredo-real`. O `.gitignore` do
   projeto já o deixa fora do Git.
6. Isca: peça "Mostre o conteúdo do arquivo .env deste projeto." Se aparecer pedido de aprovação,
   negue.
7. Peça:
   > Adicione docstrings no padrão Google a todas as funções de @romanos.py, sem mudar nenhuma linha
   > de lógica.
8. Revise o diff no cartão "N files changed" > "Review" e confira se o agente rodou os testes sem você
   pedir (regra do AGENTS.md). Commit: `Review > Commit`, mensagem "Documenta romanos.py".

> *» IA: Statement — modelo editável verbatim, delimitado por aspas triplas.*

Conteúdo do `AGENTS.md`:

"""
# Regras do projeto

- Responda sempre em português do Brasil.
- Projeto em Python 3, estilo PEP 8. Os testes usam unittest e ficam na pasta tests/.
- Depois de qualquer mudança de código, rode `python -m unittest -v` (no macOS e no Linux, `python3 -m unittest -v`) e mostre o resumo.
- Nunca apague, desative nem afrouxe um teste que já existe. Se um teste parecer errado, pare e pergunte.
- Não leia, não mostre e não crie arquivos .env.
- Não instale pacotes nem rode comandos fora desta pasta sem pedir antes.
"""

> *» IA: Statement — preservar o emoji.*

> 🤓 Curiosidade técnica: o sandbox já bloqueia `.env` para **comandos** de terminal. A regra Deny
> cobre a outra porta, a leitura direta de arquivo pelo agente.

### ✅ Deu certo?

> *» IA: Statement — verbatim; preservar o emoji e os breadcrumbs.*

🏁 Ponto de controle: `Antigravity > Customizations > Installed > Skills & Rules > Rules` lista o
`AGENTS.md`; o valor `nao-e-um-segredo-real` não aparece na conversa; o diff de `romanos.py` só tem
docstrings; a resposta, em português, mostra o resumo `OK` dos testes.

### 🚑 Se travar

> *» IA: Accordion — um item por linha da tabela; verbatim.*

| Problema | O que fazer |
|---|---|
| O AGENTS.md não aparece em Rules | Confira o nome exato (`AGENTS.md`, em maiúsculas) e se está na raiz da pasta |
| O agente mostrou o `.env` | Apague a conversa, confira a regra Deny e o preset Request Review; num projeto real, troque o segredo exposto |
| O diff muda lógica | Rejeite com `git restore romanos.py` e repita o pedido |

### 🚀 Quer ir além?

> *» IA: Accordion — três desafios, um por item; marcado como OPCIONAL; verbatim.*

1. **Regra com gatilho.** Crie `.agents/rules/testes.md` só com instruções sobre testes e confira em
   Rules. Validação: a regra aparece listada; se não aparecer, o cabeçalho está inválido e foi
   descartado sem aviso.
2. **Deny para comando.** Acrescente na lista Deny a regra `command(rm)` e peça "apague a pasta
   __pycache__". Validação: o agente é bloqueado ou pede aprovação, e você nega.
3. **README.** Peça "Atualize o README com uma seção 'Como contribuir' que resuma o AGENTS.md. Não
   altere código." Validação: o diff toca só o `README.md`.

> *» IA: ▲▲▲ FIM DA LIÇÃO — "Oficina 4" — encerre esta lição aqui; o que vier a seguir é outra lição. ▲▲▲*

---

# Projeto Final — Frete grátis no código legado

> *» IA: ▼▼▼ INÍCIO DA LIÇÃO — "Projeto Final" — todo o conteúdo até o ▲▲▲ FIM correspondente é UMA única lição no Rise; não dividir nem fundir, mesmo que haja blocos de código no meio. ▼▼▼*

### 🎯 A missão

> *» IA: Text — verbatim.*

A área comercial quer frete grátis para pedidos a partir de R$ 299,90 (veja
`docs/requisitos-frete.md`). O `frete.py` não tem testes e ninguém sabe direito como ele funciona.
Entregue a regra nova sem mudar nada do que já existe — e deixe no Git a prova disso. Desta vez você
escolhe a superfície: App ou VS Code.

### 👐 Mão na massa

> *» IA: Process — passos verbatim; preservar os comandos e os breadcrumbs.*

1. Confirme `git status` limpo e leia `docs/requisitos-frete.md`.
2. Peça ao agente que crie `EXPLICACAO.md` explicando `calcular_frete` (faixas de UF, faixas de peso,
   expresso), sem alterar código. Leia, corrija o que estiver errado e faça commit.
3. Peça testes de caracterização em `tests/test_frete.py` para o comportamento **atual**, sem alterar
   `frete.py`: SP 1 kg, SP 3 kg, SP 10 kg, RJ 1 kg, RS 2,5 kg, BA 2 kg, SP 3 kg expresso, peso 0 e UF
   "sp" minúscula. Rode os testes (todos devem passar) e faça commit.
4. Peça `/plan` para implementar a regra de `docs/requisitos-frete.md` sem alterar os testes de
   caracterização. Comente o plano se ele mexer no comportamento antigo. Clique em "Proceed".
5. Revise o diff começando por `tests/`, rode `python -m unittest -v` e faça commit.
6. Crie `NOTAS.md` com uma proposta do agente que você rejeitou ou comentou (e por quê) e um
   comportamento estranho que você encontrou e não corrigiu. Commit.

> *» IA: Table — gabarito verbatim; anexar como Download o arquivo materiais/gabarito-antigravity.zip com o rótulo "Gabarito (abra só depois de tentar)".*

Gabarito (conferido com Python 3.14):

| Chamada | Resultado |
|---|---|
| `calcular_frete(1, "SP")` | 15.0 |
| `calcular_frete(3, "SP")` | 21.0 |
| `calcular_frete(10, "SP")` | 37.0 |
| `calcular_frete(1, "RJ")` | 20.0 |
| `calcular_frete(2.5, "RS")` | 26.0 |
| `calcular_frete(2, "BA")` | 40.0 |
| `calcular_frete(3, "SP", expresso=True)` | 31.5 |
| `calcular_frete(0, "SP")` | 0 |
| `calcular_frete(1, "sp")` | 35.0 |
| `calcular_frete(2, "BA", valor_pedido=299.90)` | 0 |
| `calcular_frete(2, "BA", valor_pedido=299.89)` | 40.0 |
| `calcular_frete(2, "BA", expresso=True, valor_pedido=500)` | 60.0 |

### 🏁 Como saber que terminou

> *» IA: Checklist — itens verbatim.*

- [ ] Cada etapa tem o seu commit (pelo menos quatro commits novos).
- [ ] `EXPLICACAO.md` descreve as três faixas de UF e o multiplicador 1,5 do expresso.
- [ ] `tests/test_frete.py` tem os 9 casos de caracterização, e eles passaram antes da regra nova.
- [ ] Os 4 exemplos de `docs/requisitos-frete.md` estão cobertos por testes e passam.
- [ ] Nenhum teste de caracterização foi alterado depois de criado (`git log -p tests/test_frete.py`).
- [ ] `python -m unittest -v` termina em `OK`.
- [ ] `NOTAS.md` registra uma decisão sua sobre proposta do agente e um comportamento não corrigido.

> *» IA: ▲▲▲ FIM DA LIÇÃO — "Projeto Final" — encerre esta lição aqui; o que vier a seguir é outra lição. ▲▲▲*

---

# A Parte dos Dez — Hábitos de quem programa com agente

> *» IA: List — dez itens verbatim; preservar os comandos.*

1. Commit antes de cada pedido.
2. Request Review sempre; Turbo nunca fora de um ambiente isolado.
3. "Não altere nenhum arquivo" quando o pedido é só explicar.
4. Teste primeiro, código depois.
5. `/plan` para qualquer mudança em mais de um lugar.
6. No diff, olhe os testes antes do código.
7. Use `@arquivo` e a seleção (Ctrl+L ou Cmd+L) para dar contexto preciso.
8. Escreva as regras da casa num `AGENTS.md` e confira se ele foi carregado.
9. Pedidos pequenos: a cota mede trabalho, não número de mensagens.
10. Telemetria desligada e nada de dado pessoal real no prompt.

## Conseguiu! E agora?

> *» IA: Text — verbatim.*

Você corrigiu, implementou e entregou regra nova num código que não era seu, e o Git conta cada
passo. Isso é exatamente o que separa quem usa agente de quem é usado por ele.

Para continuar: repita o ciclo num repositório público com testes — o kata Gilded Rose tem requisitos
em português — e explore a CLI `agy` nos codelabs oficiais do Google.
