# Zapier Para Leigos — Curso Hands-on

*Ao final, você terá uma automação de leads funcionando de verdade — e vai saber consertá-la quando ela quebrar.*

# Antes de Arregaçar as Mangas

Este curso é prático: você vai montar um Zap, testar, quebrar de propósito e consertar. Teoria, só a
necessária para o próximo clique.

O que você precisa ter aberto agora:

- Uma conta no Zapier.
- Uma conta Google com Google Sheets e Gmail.
- O arquivo de leads fictícios do curso.

> 🔑 Regra de ouro: teste sempre com dado fictício e destino de teste. Nada de clientes reais aqui.

# O Mapa das Oficinas

| Oficina | O problema que você vai resolver | Tempo |
|---|---|---|
| 1 | Parar de copiar respostas de formulário para a planilha | 20 min |
| 2 | Deixar fora quem não deu consentimento e arrumar os dados | 15 min |
| 3 | Avisar a pessoa certa quando chega um lead de consultoria | 15 min |
| 4 | Descobrir por que o Zap parou e recuperar sem duplicar | 20 min |
| Projeto Final | Entregar a automação pronta para outra pessoa operar | 15 min |

Cada oficina entrega uma pequena vitória e usa o mesmo Zap da anterior.

---

# Oficina 1 — Seu primeiro Zap: do formulário para a planilha

### 🎯 O Problema

Todo dia você copia à mão as respostas do formulário de contato para uma planilha. Demora e você
erra. Vamos deixar o Zapier fazer isso.

### 🧰 O que você vai usar

- Zapier Forms, Google Sheets e o editor de Zaps.

### 👐 Execução em etapas (bloco Process)

**Etapa 1 — Crie a planilha**
No Google Sheets, crie a planilha "TESTE – Leads" com as colunas Nome, E-mail, Telefone, Interesse e
Consentimento.

**Etapa 2 — Crie o formulário**
No Zapier Forms, crie um formulário com os mesmos campos.

**Etapa 3 — Crie o Zap**
Clique em Create a Zap e escolha o gatilho do formulário.

**Etapa 4 — Teste o gatilho**
Envie uma resposta de teste e clique em Test trigger.

**Etapa 5 — Configure a ação**
Escolha Google Sheets, evento Create Spreadsheet Row, conecte a conta e mapeie os campos.

**Etapa 6 — Teste e publique**
Clique em Test step e depois em Publish.

### ✅ Deu certo?

Três envios novos viram três linhas na planilha.

### 🚑 Se travar

| Problema | O que fazer |
|---|---|
| A planilha não aparece | Confira se conectou a conta Google certa |
| O teste não traz dados | Envie uma resposta no formulário antes |

### 🚀 Quer ir além?

Experimente criar o mesmo Zap com o Copilot.

---

# Oficina 2 — Filtrar e formatar

### 🎯 O Problema

Gente sem consentimento e e-mails de teste estão entrando na planilha, e os nomes chegam em
maiúsculas.

### 🧰 O que você vai usar

- Filter e Formatter.

### 👐 Execução em etapas (bloco Process)

**Etapa 1 — Adicione um filtro**
Depois do gatilho, adicione um Filter: Consentimento igual a Sim e E-mail não contém teste.

**Etapa 2 — Formate os dados**
Adicione um Formatter para deixar o nome com iniciais maiúsculas e o telefone no formato +55.

**Etapa 3 — Publique e teste**
Publique e envie os leads da Carla e do Diego.

### ✅ Deu certo?

Carla e Diego aparecem como Filtered no histórico.

### 🚑 Se travar

| Problema | O que fazer |
|---|---|
| Não acho o Filter | Confira se está no teste Pro |
| Todo mundo passa no filtro | Confira a regra |

### 🚀 Quer ir além?

Formate a data para AAAA-MM-DD.

> 💡 Dica: Filter e Formatter não gastam tarefa.

---

# Oficina 3 — Avisar quem precisa saber

### 🎯 O Problema

Leads de consultoria precisam de contato no mesmo dia; os outros podem esperar.

### 🧰 O que você vai usar

- Paths, Gmail e Delay.

### 👐 Execução em etapas (bloco Process)

**Etapa 1 — Crie os caminhos**
Adicione Paths no fim do Zap: caminho A para Consultoria e caminho B para o resto.

**Etapa 2 — Configure o aviso**
No caminho A, envie um e-mail pelo Gmail para você mesmo.

**Etapa 3 — Configure a espera**
No caminho B, adicione um Delay e um e-mail de resumo.

**Etapa 4 — Teste**
Envie o lead do Bruno e o da Elisa.

### ✅ Deu certo?

Chega um e-mail de consultoria para o Bruno e, depois da espera, um resumo para a Elisa.

### 🚑 Se travar

| Problema | O que fazer |
|---|---|
| O e-mail não chega | Veja o spam |

### 🚀 Quer ir além?

Troque o Delay por um Schedule semanal.

---

# Oficina 4 — Quebrar, monitorar e recuperar

### 🎯 O Problema

Um dia alguém renomeia a aba da planilha e o Zap para de funcionar. Você precisa descobrir o que houve
e recuperar os leads.

### 🧰 O que você vai usar

- Zap history e Replay.

### 👐 Execução em etapas (bloco Process)

**Etapa 1 — Quebre o Zap**
Renomeie a aba da planilha e envie um lead.

**Etapa 2 — Diagnostique**
Abra o Zap history e veja o erro.

**Etapa 3 — Corrija e reprocesse**
Volte o nome da aba e faça Replay.

**Etapa 4 — Evite duplicidade**
Envie o lead do Fábio duas vezes e troque a ação por uma busca que cria se não existir.

### ✅ Deu certo?

O lead recuperado aparece uma vez só, e o Fábio também.

### 🚑 Se travar

| Problema | O que fazer |
|---|---|
| Não aparece erro | Espere alguns minutos |

### 🚀 Quer ir além?

Ative o Autoreplay.

> ⚠️ Cuidado: o replay do Zap inteiro pode duplicar ações.

---

# Projeto Final — Automação documentada

### 🎯 A missão

Deixe a automação pronta para outra pessoa operar: nome claro, notas, testes e plano de falha.

### 👐 Execução em etapas (bloco Process)

**Etapa 1 — Renomeie o Zap**
Use o padrão [Área] Gatilho → Resultado.

**Etapa 2 — Documente**
Escreva uma nota no Zap explicando o fluxo.

**Etapa 3 — Teste**
Rode três testes e confira o histórico.

**Etapa 4 — Calcule o custo**
Estime as tarefas por mês.

### 🏁 Como saber que terminou

- [ ] O Zap tem nome claro e nota.
- [ ] Três testes deram o resultado esperado.
- [ ] Você sabe quantas tarefas o Zap gasta por mês.

---

# A Parte dos Dez — Hábitos de Quem Automatiza sem Sustos

1. Teste com dado fictício.
2. Use destino de teste.
3. Dê nome claro ao Zap.
4. Escreva notas.
5. Nomeie as versões.
6. Prefira buscar antes de criar.
7. Cuidado com Zap que escreve onde lê.
8. Confira o histórico toda semana.
9. Não cole senha em campo de texto.
10. Desligue o que não usa.

# Conseguiu! E agora?

Você montou, quebrou e consertou uma automação de verdade. Agora escolha um processo repetitivo do
seu trabalho, mapeie e repita o ciclo com dado fictício antes de ligar para valer.
