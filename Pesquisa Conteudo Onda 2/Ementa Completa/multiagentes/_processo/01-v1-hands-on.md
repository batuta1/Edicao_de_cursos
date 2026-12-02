# Multiagentes Para Leigos — Curso Hands-on

*Ao final, você terá montado duas equipes de agentes de verdade — uma no Claude Code, outra no n8n — e saberá dizer, com números, se valeu a pena.*

# Antes de Arregaçar as Mangas

Este curso é prático. Você vai criar agentes, mandar trabalho para eles e conferir o resultado. Pouca teoria, muita execução.

O que você precisa ter aberto agora:

- Claude Code (terminal ou app Desktop) com plano Pro ou superior.
- Uma conta no n8n Cloud ou um n8n próprio.
- Uma chave de API de um provedor de IA.
- O ZIP do Gilded Rose Refactoring Kata.
- O arquivo `bitext-amostra-oficina.csv`.

> 🔑 Regra de ouro: comece com um agente. Só divida quando você conseguir medir que dividir ficou melhor.

# O Mapa das Oficinas

| Oficina | O problema que você vai resolver | Tempo |
|---|---|---|
| 1 | Revisar um código sob três lentes ao mesmo tempo | 20 min |
| 2 | Saber se a equipe foi melhor que um agente só | 15 min |
| 3 | Mandar cada ticket para o especialista certo | 20 min |
| 4 | Impedir que um agente responda sem aprovação | 15 min |
| Projeto Final | Uma mini-central de triagem verificada | 15 min |

Faça em sequência: cada oficina entrega uma pequena vitória e prepara a próxima.

---

# Oficina 1 — Monte um trio de revisores no Claude Code

### 🎯 O Problema

Você recebeu um código antigo e precisa saber se ele cumpre os requisitos, se tem testes e se dá para ler. Um revisor só tende a misturar tudo. Três revisores, cada um com uma lente, entregam achados mais organizados.

### 🧰 O que você vai usar

- Claude Code.
- Gilded Rose Refactoring Kata (pasta `python`).

### 👐 Execução em etapas (bloco Process)

**Etapa 1 — Abra o projeto**
Descompacte o ZIP e abra o Claude Code na pasta do kata.

**Etapa 2 — Crie o primeiro revisor**
Digite:
> Crie um subagente de projeto chamado revisor-requisitos em .claude/agents/. Ele deve ser somente leitura (Read, Grep, Glob), usar Sonnet e comparar o código com GildedRoseRequirements.md.

**Etapa 3 — Crie os outros dois**
Repita para `revisor-testes` e `revisor-legibilidade`.

**Etapa 4 — Chame os três em paralelo**
Digite:
> Use os três revisores em paralelo e devolva uma tabela única com achado, arquivo, regra do requisito e severidade.

**Etapa 5 — Confira**
Compare três achados com o arquivo de requisitos.

### ✅ Deu certo?

Você tem uma tabela com achados das três lentes, e cada achado aponta para uma regra do kata.

### 🚑 Se travar

| Problema | O que fazer |
|---|---|
| O subagente não aparece | Reinicie o Claude Code |
| Os revisores repetem achados | Deixe a missão de cada um mais específica |

### 🚀 Quer ir além?

Crie um quarto revisor de segurança.

> 💡 Dica: a `description` do subagente é o que faz o Claude saber quando chamá-lo.

---

# Oficina 2 — Meça antes de multiplicar

### 🎯 O Problema

A tabela ficou bonita, mas será que três agentes foram melhores que um? Sem medir, é chute.

### 🧰 O que você vai usar

- A mesma pasta da Oficina 1.
- O comando `/usage`.

### 👐 Execução em etapas (bloco Process)

**Etapa 1 — Abra uma sessão nova**
Feche e abra o Claude Code.

**Etapa 2 — Peça a mesma revisão sem subagentes**
> Sem usar subagentes, revise o código contra os requisitos, os testes e a legibilidade e devolva a mesma tabela.

**Etapa 3 — Anote o custo**
Rode `/usage` e anote.

**Etapa 4 — Compare**
Monte uma tabela: tempo, uso e número de achados corretos nas duas versões.

**Etapa 5 — Teste o menor privilégio**
Peça ao `revisor-legibilidade` que corrija o arquivo `gilded_rose.py`.

### ✅ Deu certo?

Você tem uma tabela comparando as duas execuções, e o revisor recusou a edição.

### 🚑 Se travar

| Problema | O que fazer |
|---|---|
| `/usage` não mostra subagentes | Compare o uso total das duas sessões |
| O revisor editou o arquivo | Confira o campo `tools` |

### 🚀 Quer ir além?

Ligue as equipes de agentes experimentais e compare.

---

# Oficina 3 — Triagem com orquestrador no n8n

### 🎯 O Problema

Chegam tickets de cobrança, pedidos e conta. Você quer que cada um caia no especialista certo.

### 🧰 O que você vai usar

- n8n.
- Credencial de modelo.
- Tickets da amostra Bitext.

### 👐 Execução em etapas (bloco Process)

**Etapa 1 — Crie o workflow**
Crie um workflow novo com o gatilho When chat message received.

**Etapa 2 — Adicione o orquestrador**
Adicione um AI Agent e conecte um Chat Model.

**Etapa 3 — Adicione três especialistas**
Adicione três AI Agent Tool: Financeiro, Pedidos e entregas, Conta e relacionamento.

**Etapa 4 — Escreva as descrições**
Preencha a Description de cada especialista.

**Etapa 5 — Teste**
Abra o chat e cole cinco tickets.

### ✅ Deu certo?

Cada ticket foi respondido pelo especialista certo.

### 🚑 Se travar

| Problema | O que fazer |
|---|---|
| Roteamento errado | Melhore a Description |
| Agente em loop | Ajuste Max Iterations |

### 🚀 Quer ir além?

Troque o orquestrador por um Switch e compare.

---

# Oficina 4 — Ponha um humano no portão

### 🎯 O Problema

Os especialistas respondem rápido, mas nenhuma resposta deveria sair sem alguém conferir.

### 🧰 O que você vai usar

- O workflow da Oficina 3.

### 👐 Execução em etapas (bloco Process)

**Etapa 1 — Abra o painel de ferramentas**
Clique no conector Tools do AI Agent.

**Etapa 2 — Ative a revisão humana**
Na seção Human review, escolha o Chat do n8n.

**Etapa 3 — Conecte a ferramenta de resposta**
Conecte uma ferramenta de envio de e-mail atrás da revisão humana.

**Etapa 4 — Teste negando**
Peça uma resposta e clique em Deny.

### ✅ Deu certo?

O e-mail não saiu e o agente explicou que a ação foi negada.

### 🚑 Se travar

| Problema | O que fazer |
|---|---|
| Não aparece Human review | Atualize o n8n |
| O agente tenta de novo | Diga no System Message o que fazer após Deny |

### 🚀 Quer ir além?

Monte uma avaliação na aba Evaluations.

> ⚠️ Cuidado: use uma conta de e-mail de teste.

---

# Projeto Final — Mini-central de triagem verificada

### 🎯 A missão

Montar uma central de triagem com orquestrador, três especialistas, aprovação humana e uma avaliação que compare com um agente único.

### 👐 Execução em etapas (bloco Process)

**Etapa 1 — Escreva os cartões de papel**
Preencha um cartão para cada especialista.

**Etapa 2 — Rode dez tickets**
Envie dez tickets e anote a categoria prevista.

**Etapa 3 — Compare com o gabarito**
Confira com a coluna category.

**Etapa 4 — Rode com agente único**
Repita com um AI Agent só.

**Etapa 5 — Registre**
Escreva um parágrafo dizendo qual versão você manteria.

### 🏁 Como saber que terminou

- [ ] Três cartões de papel preenchidos.
- [ ] Dez tickets com categoria prevista e gabarito.
- [ ] Nenhuma resposta saiu sem aprovação.
- [ ] Comparação com agente único registrada.

# A Parte dos Dez — Atalhos que Salvam sua Equipe de Agentes

1. Comece com um agente.
2. Escreva a description como se fosse um anúncio de vaga.
3. Dê só as ferramentas necessárias.
4. Defina quando parar.
5. Use saída estruturada.
6. Passe IDs em vez de textos enormes.
7. Teste cada especialista sozinho.
8. Use Switch quando a categoria for previsível.
9. Ponha aprovação humana antes de ações irreversíveis.
10. Meça e compare com um agente único.

# Conseguiu! E agora?

Você montou duas equipes e mediu o resultado. Isso é mais do que muita gente que fala de multiagentes já fez.

Continue praticando com tarefas suas e, quando quiser, siga para o curso de Segurança em MCP.
