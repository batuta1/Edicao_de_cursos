# Zapier Para Leigos — Curso Hands-on

*Ao final, você terá uma automação de leads funcionando de verdade — e vai saber consertá-la quando ela quebrar.*

**Público-Alvo:** profissionais de comunicação e marketing, operações, atendimento, finanças e pequenos negócios que já fizeram Zapier — Essentials. Não é preciso programar.

**Objetivo Geral:** você vai construir no Zapier uma automação que leva cada lead do formulário para uma planilha, descarta quem não deu consentimento, arruma nome e telefone, avisa por e-mail conforme o interesse, se recupera de uma falha sem duplicar nada e fica documentada para outra pessoa operar.

**Pré-requisitos:**

- Ter feito Zapier — Essentials (gatilho, ação, tarefa, filtro, caminhos, histórico e replay).
- Uma conta Zapier **nova**, que entra sozinha no teste do plano Pro por 14 dias, sem cartão. O plano Free não serve: ele não tem Filter, Paths, Formatter nem Zap com mais de uma ação.
- Uma conta Google — de preferência criada só para estudo — com Google Sheets e Gmail.
- Computador com navegador atualizado e internet. Celular não serve para montar Zaps.

**Formato:** autoinstrucional, 103 minutos, 4 oficinas + Projeto Final.

> Nota de atualização: nomes de botões, menus e planos vêm da ajuda oficial do Zapier, em inglês, consultada em 18/11/2026. A interface do Zapier só existe em inglês. Quando um rótulo não bater, procure o equivalente mais próximo; os rótulos marcados com "(conferir o nome na tela)" não puderam ser confirmados na documentação.

## Estrutura do Curso

| Nível | Lição | O problema que você vai resolver | Tempo |
|---|---|---|---|
| Nível 1 — Construir | Oficina 1 | Parar de copiar respostas de formulário para a planilha | 29 min |
| Nível 1 — Construir | Oficina 2 | Deixar de fora quem não deu consentimento e arrumar os dados | 16 min |
| Nível 1 — Construir | Oficina 3 | Avisar do jeito certo conforme o interesse do lead | 20 min |
| Nível 2 — Operar | Oficina 4 | Descobrir por que o Zap falhou, recuperar e acabar com a duplicidade | 22 min |
| Integração | Projeto Final | Entregar a automação pronta para outra pessoa operar | 16 min |
| | | **Total** | **103 min** |

Faça em sequência: todas as oficinas usam o mesmo Zap, que cresce a cada etapa. Cada oficina entrega uma pequena vitória.

> Estouro declarado: o total de 103 minutos passa 13 minutos do alvo de 60–90. A duração foi mantida por decisão de 02/12/2026 (opção D de `carga-horaria/carga-horaria-hands-on.md`); nenhum tempo foi encolhido para fechar a conta.

**Anexos:** Ficha de leads fictícios (nesta abertura); A Parte dos Dez.

---

# Antes de Arregaçar as Mangas

Este curso é prático: você vai montar um Zap, testar, quebrar de propósito e consertar. Teoria, só a necessária para o próximo clique.

O que você precisa ter aberto agora:

- O navegador, com a conta Google de estudo conectada.
- Esta ficha de leads fictícios, que você vai digitar no formulário ao longo do curso.
- Uns 100 minutos, de preferência em dois blocos (Oficinas 1–3 e Oficina 4 + Projeto Final).

**Ficha de leads fictícios** (todos os e-mails usam o domínio example.com, que não entrega mensagem a ninguém):

| # | Nome | E-mail | Telefone | Interesse | Consentimento | Onde você usa |
|---|---|---|---|---|---|---|
| 1 | ana souza | ana.souza@example.com | (11) 91234-5678 | Curso | Sim | Oficinas 1 e 3 |
| 2 | BRUNO LIMA | bruno.lima@example.com | (21) 99876-5432 | Consultoria | Sim | Oficina 2 e Projeto |
| 3 | Carla Mendes | carla.mendes@example.com | (31) 98765-4321 | Curso | Não | Oficina 2 |
| 4 | Diego Ramos | teste@teste.com | (41) 90000-0000 | Curso | Sim | Oficina 2 e Projeto |
| 5 | elisa prado | elisa.prado@example.com | (51) 93456-7890 | Newsletter | Sim | Oficina 1 |
| 6 | Fábio Teixeira | fabio.teixeira@example.com | (61) 94567-8901 | Consultoria | Sim | Oficinas 3 e 4 |
| 7 | Gabriela Nunes | gabriela.nunes@example.com | (71) 95678-9012 | Curso | Sim | Oficina 1 |
| 8 | henrique costa | henrique.costa@example.com | (81) 96789-0123 | Newsletter | Não | Projeto |
| 9 | Isabela Rocha | isabela.rocha@example.com | (85) 97890-1234 | Curso | Sim | Oficina 1 |
| 10 | Júlia Martins | julia.martins@example.com | (11) 92345-6789 | Curso | Sim | Oficina 4 |
| 11 | Lucas Ferreira | lucas.ferreira@example.com | (48) 98123-4567 | Newsletter | Sim | Projeto |

> 🔑 Regra de ouro: teste sempre com dado fictício e destino de teste. Errar aqui custa uma linha errada numa planilha de teste — e é assim que se aprende.

> ⚠️ Cuidado: nada de clientes, colegas ou dados reais neste curso. Todo e-mail que o Zap mandar vai para você mesmo.

> Decisão de estrutura: a preparação (Módulo 0) está no começo da Oficina 1, logo antes do primeiro uso, para você criar conta e conectar apps só quando for usar — com os cuidados de segurança antes da primeira conexão.

---

# Oficina 1 — Seu primeiro Zap: do formulário para a planilha

## Descrição

- **Objetivos da Aula:** preparar a conta Zapier no teste Pro e a planilha de teste; criar um formulário no Zapier Forms ligado a uma tabela; mostrar como montar um Zap com gatilho e ação, testar cada passo, conectar uma conta com segurança e publicar.
- **Habilidades Esperadas:** você monta sozinho um Zap de dois passos entre um formulário e uma planilha, testa gatilho e ação com dado fictício, publica e confere no Zap history se as execuções deram certo.

## Conteúdo

### 🎯 O Problema

Todo dia você copia à mão as respostas do formulário de contato para uma planilha. Demora, você erra uma letra do e-mail e, numa semana corrida, esquece metade. Nesta oficina, o Zapier passa a fazer isso sozinho.

### 🧰 O que você vai usar

- **📸 Sugestão de Prints:** página zapier.com/app/billing/plans com o quadro do plano atual destacado, mostrando "Pro" e o aviso de teste de 14 dias.

- Zapier (conta nova no teste Pro).
- Zapier Forms, para o formulário.
- Google Sheets, para a planilha "TESTE – Leads".
- A ficha de leads fictícios.

> 🤓 Curiosidade técnica: quando o Zapier pede para "conectar" o Google, quem pergunta se você autoriza é o próprio Google, numa tela dele. Isso se chama OAuth: o Zapier recebe uma autorização, nunca a sua senha.

### 👐 Execução em etapas (bloco Process) — Parte 1: preparação (Módulo 0)

- **📸 Sugestão de Prints:** (1) tela de cadastro do Zapier com o botão de criar conta destacado; (2) página de planos com "Pro trial" visível; (3) Google Sheets com a planilha "TESTE – Leads", a aba "Leads" renomeada e a linha 1 com os cinco cabeçalhos.

**Etapa 1 — Crie a conta Zapier**
Abra `zapier.com` e clique no botão de cadastro (Sign up — conferir o nome na tela). Use o e-mail ou a conta Google de estudo.

**Etapa 2 — Confira o plano**
Abra `zapier.com/app/billing/plans`.
🏁 Ponto de controle: aparece o plano Pro em período de teste (trial), com a data de término.

> ⚠️ Cuidado: se você já tinha conta Zapier e ela está no Free, **não** inicie um teste novo por lá — segundo a ajuda oficial, o teste adicional iniciado a partir do Free vira assinatura paga automaticamente no fim. Crie uma conta nova com outro e-mail ou use a conta paga da sua empresa, com autorização.

**Etapa 3 — Crie a planilha de teste**
No Google Sheets, crie uma planilha em branco e dê o nome `TESTE – Leads`.

**Etapa 4 — Renomeie a aba**
Clique duas vezes na aba "Página1" (ou "Sheet1") e digite `Leads`.

**Etapa 5 — Escreva os cabeçalhos**
Na linha 1, digite um título por coluna, de A a E:
> Nome | E-mail | Telefone | Interesse | Consentimento

🏁 Ponto de controle: a linha 1 tem exatamente esses cinco títulos e o resto da planilha está vazio.

### 👐 Execução em etapas (bloco Process) — Parte 2: o formulário

- **📸 Sugestão de Prints:** (1) Zapier Forms com o botão "+ Create" e a opção "Blank form" destacada; (2) barra lateral do componente de formulário com a seção "Fields" e o botão "+ Add field"; (3) aba "Data" do componente com o botão "Create Table"; (4) formulário aberto numa nova aba, preenchido com os dados da Ana.

**Etapa 1 — Crie um formulário em branco**
Vá em `Zapier > Forms > + Create > Blank form`.

**Etapa 2 — Abra a configuração do formulário**
Clique no componente de formulário na página. Abre uma barra lateral.

**Etapa 3 — Adicione o campo Nome**
Em `Fields > + Add field`, escolha um campo de texto curto e dê o rótulo `Nome`. Marque como obrigatório.

**Etapa 4 — Adicione o campo E-mail**
Adicione um campo do tipo e-mail com o rótulo `E-mail`, obrigatório.

**Etapa 5 — Adicione o campo Telefone**
Adicione um campo de texto curto com o rótulo `Telefone`.

**Etapa 6 — Adicione o campo Interesse**
Adicione um campo de lista suspensa (dropdown — conferir o nome na tela) com o rótulo `Interesse` e as opções `Curso`, `Consultoria` e `Newsletter`.

**Etapa 7 — Adicione o campo Consentimento**
Adicione um campo de lista suspensa com o rótulo `Consentimento` e as opções `Sim` e `Não`.

**Etapa 8 — Ligue o formulário a uma tabela**
Na barra lateral, abra a aba `Data` e clique em `Create Table`. Formulário em branco precisa de uma tabela para guardar as respostas.

**Etapa 9 — Abra o formulário**
Clique no link do formulário, no canto superior direito. Ele abre numa nova aba.

**Etapa 10 — Envie a primeira resposta**
Preencha com os dados da linha 1 da ficha (ana souza) e envie.
🏁 Ponto de controle: aparece a mensagem de confirmação do envio.

### 👐 Execução em etapas (bloco Process) — Parte 3: o Zap

- **📸 Sugestão de Prints:** (1) barra lateral do Zapier com "Create a Zap" destacado; (2) passo Trigger com o app Zapier Forms escolhido e o evento visível; (3) resultado do "Test trigger" mostrando os dados da Ana; (4) janela de autorização do Google com a lista de permissões; (5) passo Google Sheets com os cinco campos mapeados; (6) planilha com a linha da Ana criada pelo teste; (7) botão "Publish" no canto superior direito.

**Etapa 1 — Crie um Zap em branco**
Passe o mouse na barra lateral esquerda e clique em `Create a Zap`.

**Etapa 2 — Dê nome ao Zap**
Clique em "Untitled Zap", no alto, e digite:
> [MKT] Lead do formulário → planilha

**Etapa 3 — Escolha o gatilho**
Clique em `Trigger`, procure `Zapier Forms` e escolha o evento de novo envio de formulário (por exemplo, New Form Submission — conferir o nome na tela).

**Etapa 4 — Escolha o formulário**
Selecione o formulário que você criou e clique em `Continue`.

**Etapa 5 — Teste o gatilho**
Clique em `Test trigger`.
🏁 Ponto de controle: aparecem os dados da ana souza. É o seu dado de amostra.

**Etapa 6 — Escolha a ação**
Clique em `Action`, procure `Google Sheets` e escolha o evento `Create Spreadsheet Row` (conferir o nome na tela).

**Etapa 7 — Conecte a conta Google**
Clique em `Sign in`. Na janela do Google, escolha a conta de estudo, leia as permissões e autorize.

> 📌 Não esqueça: conecte a conta de estudo, não a do seu trabalho. Quem conecta uma conta dá ao Zap acesso a ela.

**Etapa 8 — Escolha planilha e aba**
Em `Spreadsheet`, escolha `TESTE – Leads`. Em `Worksheet`, escolha `Leads`.

**Etapa 9 — Mapeie os campos**
Em cada coluna (Nome, E-mail, Telefone, Interesse, Consentimento), clique no campo e escolha o dado de mesmo nome que veio do formulário. Depois, clique em `Continue`.

**Etapa 10 — Teste a ação**
Clique em `Test step`.
🏁 Ponto de controle: a linha 2 da planilha agora tem os dados da ana souza.

> ⚠️ Cuidado: o teste de uma ação faz a ação **de verdade** — por isso a linha apareceu. O teste não gasta tarefa, mas tem efeito real.

**Etapa 11 — Apague a linha de teste**
Na planilha, apague a linha 2 (a da Ana). Assim ela não atrapalha a contagem.

**Etapa 12 — Publique**
Clique em `Publish`, no canto superior direito.

**Etapa 13 — Envie três leads**
No formulário, envie, um de cada vez, os leads 5 (elisa prado), 7 (Gabriela Nunes) e 9 (Isabela Rocha).

**Etapa 14 — Confira o histórico**
Abra `zapier.com/app/history` (Zap history) e aguarde até 2 minutos.
🏁 Ponto de controle: três execuções com status `Successful`, e três linhas novas na planilha.

### ✅ Deu certo?

A planilha tem três linhas (Elisa, Gabriela e Isabela), escritas exatamente como você digitou, e o Zap history mostra três execuções `Successful`. Essas três execuções gastaram três tarefas — uma por ação concluída. O teste da Etapa 10 não gastou nenhuma.

### Verificação formativa

Enunciado: você testou a ação na Etapa 10 e a linha da Ana apareceu na planilha. Quantas tarefas esse teste gastou?

- a) Uma, porque a linha foi criada.
- b) Nenhuma: testes não gastam tarefa, mesmo quando fazem a ação de verdade. **(correta)**
- c) Duas: uma do gatilho e uma da ação.
- d) Cinco: uma por campo mapeado.

Feedback de acerto: isso. Teste não gasta tarefa — mas tem efeito real, por isso você testa em destino de teste.
Feedback de erro: lembre a regra: só ações bem-sucedidas em execuções de verdade gastam tarefa. Gatilho nunca gasta, e teste também não.

### 🚑 Se travar (Solução de Problemas)

| Problema | O que fazer |
|---|---|
| Em Billing, aparece "Free" e não "Pro trial" | A conta não é nova. Não inicie teste adicional (pode virar cobrança). Crie uma conta nova com outro e-mail. |
| A planilha não aparece em `Spreadsheet` | Você conectou outra conta Google. Em `Account`, troque para a conta de estudo ou conecte de novo. |
| Os campos Nome, E-mail etc. não aparecem para mapear | A linha 1 da planilha está sem cabeçalhos ou com outro nome. Corrija a linha 1 e clique em atualizar campos (refresh — conferir o nome na tela). |
| `Test trigger` não encontra nada | Envie uma resposta no formulário (Etapa 10 da Parte 2) e teste de novo. Se ainda assim não aparecer, troque o gatilho para o app `Zapier Tables`, evento de novo registro, na tabela ligada ao formulário. |
| O histórico ainda está vazio | Espere 2 minutos e recarregue: no teste Pro, o Zapier pode levar esse tempo para perceber o envio. |

### 🚀 Quer ir além?

Crie um segundo Zap igual usando o Copilot (descreva o fluxo em inglês, em uma frase) e compare o que ele montou com o seu. Valide: o Copilot escolheu o mesmo gatilho e a mesma ação? Depois, **apague esse segundo Zap** — dois Zaps com o mesmo gatilho disparam os dois e duplicam linhas.

---

# Oficina 2 — Filtrar e formatar

## Descrição

- **Objetivos da Aula:** mostrar como editar um Zap publicado sem desligá-lo (rascunho e versão); aplicar um Filter com duas condições; transformar nome e telefone com Formatter e usar a saída transformada na planilha.
- **Habilidades Esperadas:** você acrescenta sozinho um filtro e passos de formatação a um Zap já publicado, refaz o mapeamento para usar os dados formatados e confirma no histórico o que passou e o que foi filtrado.

## Conteúdo

### 🎯 O Problema

Gente que não deu consentimento está entrando na planilha — e isso é problema de LGPD. Os e-mails de teste da equipe também. E os nomes chegam de todo jeito: "BRUNO LIMA", "elisa prado". Nesta oficina, só entra quem deve, e entra arrumado.

### 🧰 O que você vai usar

- **📸 Sugestão de Prints:** Zap aberto em modo de leitura, com o botão "Edit Zap" no canto superior direito destacado.

- O Zap da Oficina 1.
- Filter by Zapier e Formatter by Zapier (ferramentas do próprio Zapier; não gastam tarefa).
- Leads 2 (BRUNO LIMA), 3 (Carla Mendes) e 4 (Diego Ramos).

### 👐 Execução em etapas (bloco Process)

- **📸 Sugestão de Prints:** (1) ícone "+" entre o gatilho e a ação, destacado; (2) passo Filter com as duas regras preenchidas e o botão "+ And"; (3) mensagem do teste do filtro dizendo que o Zap teria continuado; (4) passo Formatter com "Text" e a transformação de maiúsculas escolhida; (5) passo Formatter com "Numbers" e "Format Phone Number"; (6) passo Google Sheets com Nome e Telefone mapeados para as saídas dos Formatters; (7) Zap history com uma execução "Successful" e duas "Filtered".

**Etapa 1 — Abra o Zap para edição**
Abra o Zap e clique em `Edit Zap`, no canto superior direito. Isso cria um rascunho; a versão publicada continua funcionando.

**Etapa 2 — Adicione o filtro**
Clique no `+` entre o gatilho e a ação e escolha `Filter`.

**Etapa 3 — Escreva a primeira regra**
Em `Configure & test`, escolha o campo `Consentimento`, a regra `(Text) Exactly matches` e digite:
> Sim

**Etapa 4 — Escreva a segunda regra**
Clique em `+ And`. Escolha o campo `E-mail`, a regra `(Text) Does not contain` e digite:
> teste

**Etapa 5 — Teste o filtro**
Clique em `Continue`.
🏁 Ponto de controle: o Zapier avisa que o dado de amostra (Ana, com Sim) teria continuado.

**Etapa 6 — Adicione o formatador de nome**
Clique no `+` entre o filtro e a ação, escolha `Formatter`, depois `Text` e a transformação de iniciais maiúsculas (Titlecase — conferir o nome na tela). Em `Input`, escolha o campo `Nome` do formulário. Clique em `Continue` e em `Test step`.
🏁 Ponto de controle: a saída mostra "Ana Souza".

**Etapa 7 — Adicione o formatador de telefone**
Clique no `+` logo abaixo, escolha `Formatter`, depois `Numbers` e `Format Phone Number`. Em `Input`, escolha `Telefone`. Escolha o formato internacional E.164 e o país Brasil (conferir os nomes na tela). Teste.
🏁 Ponto de controle: a saída mostra "+5511912345678".

**Etapa 8 — Refaça o mapeamento da planilha**
Abra o passo do Google Sheets. Em `Nome`, troque o dado do formulário pela saída do formatador de nome. Em `Telefone`, troque pela saída do formatador de telefone.

> 📌 Não esqueça: sem esta etapa, o Formatter trabalha, mas a planilha continua recebendo o dado cru do formulário.

**Etapa 9 — Publique a nova versão**
Clique em `Publish`. Se aparecer campo para nomear a versão, digite `v2 – filtro e formatação`.

**Etapa 10 — Envie os três leads**
No formulário, envie os leads 2 (BRUNO LIMA), 3 (Carla Mendes) e 4 (Diego Ramos).

**Etapa 11 — Confira o histórico e a planilha**
Abra o Zap history e aguarde até 2 minutos.
🏁 Ponto de controle: Bruno com `Successful`; Carla e Diego com `Filtered`. Na planilha, uma linha nova: "Bruno Lima", "+5521998765432".

### ✅ Deu certo?

Só o Bruno entrou na planilha, com nome e telefone arrumados. Carla (sem consentimento) e Diego (e-mail de teste) pararam no filtro e não gastaram tarefa. As linhas antigas da Oficina 1 continuam sem formatação — o Zap só age em dados novos.

### Verificação formativa

Enunciado: por que "elisa prado", que entrou na Oficina 1, continua em minúsculas na planilha?

- a) O Formatter só funciona com nomes em maiúsculas.
- b) O Zap só age em dados novos; a linha da Elisa foi criada antes da nova versão. **(correta)**
- c) O filtro bloqueou a Elisa.
- d) A Elisa deu "Não" no consentimento.

Feedback de acerto: exato. Publicar uma versão nova não reprocessa o que já passou.
Feedback de erro: a Elisa deu "Sim" e passou na Oficina 1, quando ainda não havia Formatter. Zaps não voltam no tempo: só tratam dados que chegam depois de publicados.

### 🚑 Se travar (Solução de Problemas)

| Problema | O que fazer |
|---|---|
| Não acho a opção `Filter` ou `Formatter` | Confira em Billing se a conta está no teste Pro. No Free, essas ferramentas não aparecem. |
| A Carla passou no filtro | Confira a regra: precisa ser `(Text) Exactly matches` com `Sim`. Se você usou outra regra, troque. Confira também se não sobrou espaço antes ou depois do "Sim". |
| O botão `Publish` está cinza | Algum passo precisa de atenção (ícone de alerta). Abra o passo marcado, complete o campo e teste de novo. |
| A planilha recebeu "BRUNO LIMA" | Faltou a Etapa 8: o passo da planilha ainda usa o dado do formulário. Edite, remapeie e publique. |

### 🚀 Quer ir além?

Acrescente um terceiro Formatter (`Date / Time`) que grave a data do envio no formato `DD/MM/AAAA`, numa nova coluna "Recebido em". Valide: a próxima linha mostra a data no formato brasileiro.

---

# Oficina 3 — Avisar do jeito certo

## Descrição

- **Objetivos da Aula:** mostrar como criar caminhos com Paths, incluindo um caminho de reserva (Fallback); conectar o Gmail e enviar um aviso com dados mapeados; usar Delay para esperar antes de uma ação e reconhecer o status Delayed.
- **Habilidades Esperadas:** você cria sozinho dois caminhos com regras diferentes, cada um com sua ação, testa os dois ramos com leads diferentes e confere no histórico e na caixa de entrada qual caminho cada execução seguiu.

## Conteúdo

### 🎯 O Problema

Lead de consultoria vale ouro: alguém precisa ligar hoje. Lead de curso ou newsletter pode receber um acompanhamento mais calmo. Hoje, todo mundo é tratado igual. Nesta oficina, cada lead segue o caminho certo — e você recebe o aviso no seu e-mail.

### 🧰 O que você vai usar

- **📸 Sugestão de Prints:** Zap no editor com o passo "Paths" no fim, mostrando "Path A" e "Path B" lado a lado.

- O Zap da Oficina 2.
- Paths by Zapier, Delay by Zapier e Gmail (da conta de estudo).
- Leads 6 (Fábio Teixeira, Consultoria) e 1 (ana souza, Curso).

> 🤓 Curiosidade técnica: Paths precisa ser o **último** passo do Zap. Depois dos caminhos não dá para pôr um passo comum aos dois — cada caminho leva as próprias ações.

### 👐 Execução em etapas (bloco Process)

- **📸 Sugestão de Prints:** (1) botão "+" abaixo do passo do Google Sheets com "Paths" destacado; (2) "Path rules" do Path A com a regra de Interesse; (3) "Path rules" do Path B com "Fallback" escolhido; (4) passo Gmail com Para, Assunto e Corpo preenchidos; (5) passo Delay com "Delay For" e 2 minutos; (6) caixa de entrada com os dois e-mails; (7) Zap history com uma execução em "Delayed".

**Etapa 1 — Abra o Zap para edição**
Abra o Zap e clique em `Edit Zap`.

**Etapa 2 — Adicione os caminhos**
Clique no `+` abaixo do passo do Google Sheets e escolha `Paths`. O Zapier cria `Path A` e `Path B`.

**Etapa 3 — Configure o Path A**
Abra `Path A`, renomeie para `Consultoria` e, em `Path rules`, crie a regra: campo `Interesse`, `(Text) Exactly matches`, valor:
> Consultoria

**Etapa 4 — Adicione o aviso do Path A**
Dentro do caminho Consultoria, adicione uma ação `Gmail` com o evento de enviar e-mail (Send Email — conferir o nome na tela).

**Etapa 5 — Conecte o Gmail**
Clique em `Sign in`, escolha a conta Google de estudo e autorize o envio de e-mails.

**Etapa 6 — Escreva o aviso de consultoria**
Preencha:
- `To`: o seu e-mail de estudo.
- `Subject`: digite `Lead de consultoria: ` e mapeie a saída do formatador de nome.
- `Body`: digite o texto abaixo, mapeando cada dado no lugar dos colchetes:
> Ligar hoje. E-mail: [E-mail] | Telefone: [saída do formatador de telefone] | Interesse: [Interesse]

Teste o passo.
🏁 Ponto de controle: o e-mail "Lead de consultoria: Ana Souza" chega na sua caixa de entrada (é o dado de amostra).

**Etapa 7 — Configure o Path B como reserva**
Abra `Path B`, renomeie para `Demais interesses` e, em `Path rules`, escolha `Fallback`. Ele roda quando nenhum outro caminho serve.

**Etapa 8 — Adicione a espera**
Dentro de Demais interesses, adicione `Delay`, escolha `Delay For` e defina 2 minutos.

**Etapa 9 — Adicione o aviso do Path B**
Abaixo da espera, adicione `Gmail`, envio de e-mail, com:
- `To`: o seu e-mail de estudo.
- `Subject`: `Novo lead para acompanhamento: ` + saída do formatador de nome.
- `Body`: o mesmo texto da Etapa 6, trocando "Ligar hoje." por "Acompanhar esta semana."

Teste o passo.

**Etapa 10 — Publique**
Clique em `Publish` (versão `v3 – caminhos e aviso`, se houver campo).

**Etapa 11 — Teste o caminho Consultoria**
No formulário, envie o lead 6 (Fábio Teixeira).

**Etapa 12 — Teste o caminho de reserva**
Envie o lead 1 (ana souza). Abra o Zap history logo em seguida.
🏁 Ponto de controle: a execução da Ana aparece como `Delayed` por cerca de 2 minutos e depois vira `Successful`.

### ✅ Deu certo?

A planilha ganhou duas linhas (Fábio Teixeira e Ana Souza). Na sua caixa de entrada chegaram "Lead de consultoria: Fábio Teixeira" quase na hora e, uns 2 minutos depois, "Novo lead para acompanhamento: Ana Souza". Cada uma dessas execuções gastou duas tarefas: a linha da planilha e o e-mail. Paths e Delay não gastam.

### Verificação formativa

Enunciado: um lead chega com Interesse "Newsletter". Qual caminho ele segue?

- a) Nenhum: a regra do Path A não serve, então o Zap para.
- b) Demais interesses, porque é o caminho Fallback. **(correta)**
- c) Os dois caminhos ao mesmo tempo.
- d) Consultoria, porque é o primeiro.

Feedback de acerto: certo. O Fallback existe para pegar tudo o que não se encaixa nas outras regras.
Feedback de erro: o Path A só aceita "Consultoria". Quando nenhuma regra serve, o Fallback roda; sem ele, o lead pararia nos caminhos.

### 🚑 Se travar (Solução de Problemas)

| Problema | O que fazer |
|---|---|
| O e-mail não chega | Olhe o spam e a aba Promoções. Confira se o `To` é o seu e-mail de estudo, sem espaço. |
| Não acho `Fallback` | Confira se você está no Path B: o Fallback precisa ser o caminho mais à direita, e só pode haver um. |
| O assunto chegou "Lead de consultoria: " sem nome | O nome não foi mapeado. Edite o passo Gmail, clique no Assunto e escolha a saída do formatador de nome. |
| A Ana não ficou em `Delayed` | Você abriu o histórico depois de 2 minutos. Tudo bem: abra a execução e confira que o passo Delay aparece antes do Gmail. |

### 🚀 Quer ir além?

Crie um Zap separado com gatilho `Schedule` (`Every Week`, segunda-feira às 9h) que mande para você um e-mail "Revisar planilha de leads". Valide: o Zap aparece publicado com a próxima data de execução. Depois, desligue-o.

---

# Oficina 4 — Quebrar, monitorar e recuperar

## Descrição

- **Objetivos da Aula:** mostrar como ler uma execução com erro no Zap history (Troubleshoot e Logs); corrigir a causa e reprocessar só os passos com erro; mostrar por que reprocessar o Zap inteiro duplicaria ações; acabar com linhas duplicadas trocando "criar" por "buscar e criar se não existir".
- **Habilidades Esperadas:** você encontra sozinho a execução que falhou, identifica o passo e a causa, corrige, reprocessa sem duplicar o que já tinha dado certo e torna a gravação na planilha resistente a envios repetidos.

## Conteúdo

### 🎯 O Problema

Um colega editou o Zap e digitou o destinatário do e-mail errado. Os avisos param de chegar e ninguém percebe. Ao mesmo tempo, o Fábio — empolgado — envia o formulário duas vezes, e a planilha fica com ele em dobro. Nesta oficina, você vai provocar os dois problemas de propósito e resolvê-los do jeito certo.

### 🧰 O que você vai usar

- **📸 Sugestão de Prints:** Zap history com uma execução "Errored" destacada em vermelho e o nome do status escrito ao lado.

- O Zap da Oficina 3.
- Zap history: `zapier.com/app/history`.
- Leads 10 (Júlia Martins) e 6 (Fábio Teixeira).

### 👐 Execução em etapas (bloco Process) — Parte 1: quebrar e recuperar

- **📸 Sugestão de Prints:** (1) passo Gmail do Path B com o campo To contendo "secretaria"; (2) execução da Júlia aberta no Zap history com o passo Gmail em erro; (3) aba "Troubleshoot" com a explicação do erro; (4) aba "Logs" com o código do erro; (5) execução marcada com caixa de seleção e o botão "Play 1" no canto superior esquerdo; (6) janela de confirmação com o botão "Replay"; (7) planilha mostrando uma única linha da Júlia.

**Etapa 1 — Abra o Zap para edição**
Abra o Zap e clique em `Edit Zap`.

**Etapa 2 — Plante o erro**
No passo Gmail do caminho Demais interesses, apague o conteúdo de `To` e digite:
> secretaria

(Sem arroba de propósito: é o erro do colega.)

**Etapa 3 — Publique o erro**
Clique em `Publish` (versão `v4 – erro proposital`, se houver campo).

**Etapa 4 — Envie a Júlia**
No formulário, envie o lead 10 (Júlia Martins, Curso).

**Etapa 5 — Encontre a falha**
Espere uns 3 minutos (a espera de 2 minutos vem antes do e-mail) e abra o Zap history.
🏁 Ponto de controle: a execução da Júlia aparece com status `Errored`.

**Etapa 6 — Leia o diagnóstico**
Clique na execução, depois no passo Gmail com erro. Leia a aba `Troubleshoot` e, em seguida, a aba `Logs`.
🏁 Ponto de controle: você identifica que o problema é o endereço de destino inválido.

**Etapa 7 — Confira a planilha**
Abra a planilha. A linha da Júlia já está lá: o passo da planilha deu certo; só o e-mail falhou.

**Etapa 8 — Corrija o destinatário**
Volte ao Zap, clique em `Edit Zap`, troque `secretaria` pelo seu e-mail de estudo no passo Gmail e publique (versão `v5 – destinatário corrigido`).

**Etapa 9 — Marque a execução**
No Zap history, marque a caixa de seleção ao lado da execução da Júlia.

**Etapa 10 — Reprocesse só o que falhou**
No canto superior esquerdo, clique em `Play 1` e, na janela, em `Replay`.
🏁 Ponto de controle: o e-mail "Novo lead para acompanhamento: Júlia Martins" chega e a planilha continua com **uma** linha da Júlia.

> ⚠️ Cuidado: reprocessar com erro refaz só o passo que falhou. Existe também o reprocessamento do Zap inteiro (planos pagos), que refaz tudo — e criaria uma segunda linha da Júlia.

### 👐 Execução em etapas (bloco Process) — Parte 2: acabar com a duplicidade

- **📸 Sugestão de Prints:** (1) planilha com duas linhas do Fábio; (2) passo Google Sheets com o novo evento de busca escolhido; (3) campos "Lookup Column" = E-mail e "Lookup Value" mapeado; (4) opção de criar a linha quando não encontrar, marcada; (5) planilha com uma única linha do Fábio após o terceiro envio.

**Etapa 1 — Provoque a duplicidade**
No formulário, envie de novo o lead 6 (Fábio Teixeira), exatamente igual.
🏁 Ponto de controle: depois de até 2 minutos, a planilha tem **duas** linhas do Fábio.

**Etapa 2 — Abra o Zap para edição**
Abra o Zap e clique em `Edit Zap`.

**Etapa 3 — Troque "criar" por "buscar"**
No passo do Google Sheets, troque o evento `Create Spreadsheet Row` pelo evento de busca de linha (Lookup Spreadsheet Row — conferir o nome na tela).

**Etapa 4 — Diga como buscar**
Em `Lookup Column`, escolha `E-mail`. Em `Lookup Value`, mapeie o campo `E-mail` do formulário.

**Etapa 5 — Ligue "criar se não existir"**
Marque a opção de criar a linha quando a busca não encontrar nada (conferir o nome na tela). Mapeie de novo as cinco colunas como na Oficina 2 (nome e telefone vindos dos formatadores).

**Etapa 6 — Teste e publique**
Clique em `Test step` e depois em `Publish` (versão `v6 – anti-duplicidade`).

**Etapa 7 — Apague a duplicata**
Na planilha, apague a segunda linha do Fábio.

**Etapa 8 — Reenvie o Fábio**
No formulário, envie o lead 6 (Fábio Teixeira) pela terceira vez.
🏁 Ponto de controle: o Zap history mostra `Successful`, chega o e-mail de consultoria e a planilha continua com **uma** linha do Fábio.

### ✅ Deu certo?

A Júlia aparece uma única vez na planilha e o e-mail dela chegou depois do reprocessamento. O Fábio, enviado três vezes, aparece uma vez só. No Zap history você vê a sequência inteira: `Errored`, o reprocessamento e as execuções `Successful`.

> 💡 Dica: a busca também gasta tarefa. Confira quanto o Zap gastou em `Zap history > Task usage` — você vai usar esse número no Projeto Final.

### Verificação formativa

Enunciado: no Zap history há uma execução em que a planilha deu certo e o e-mail falhou. Qual reprocessamento evita uma linha duplicada?

- a) Reprocessar o Zap inteiro.
- b) Reprocessar só os passos com erro. **(correta)**
- c) Enviar o formulário de novo.
- d) Desligar e ligar o Zap.

Feedback de acerto: isso. Só o e-mail é refeito; a linha da planilha fica como estava.
Feedback de erro: reprocessar o Zap inteiro e reenviar o formulário refazem a planilha. Desligar e ligar não reprocessa nada que já passou.

### 🚑 Se travar (Solução de Problemas)

| Problema | O que fazer |
|---|---|
| A execução da Júlia não aparece como `Errored` | O Zapier pode ter recusado o endereço já no editor, ou o Gmail aceitou o envio. Confira se o `To` publicado é mesmo `secretaria`. Se a execução ficou `Successful`, troque o `To` por `secretaria@` e repita a Etapa 4 com um nome fictício inventado por você e e-mail no domínio example.com. |
| Não aparece o botão `Play 1` | Marque a caixa de seleção da execução primeiro. No plano Free, só execuções com erro podem ser reprocessadas; no teste Pro, todas. |
| O replay não roda e fala de mudança no Zap | Execuções não podem ser reprocessadas se você mudou a ordem dos passos ou os apps do Zap. Corrija só o campo `To`, sem mexer na estrutura. |
| A busca não encontra o Fábio e cria outra linha | Confira se o `Lookup Column` é `E-mail` e se o valor buscado é o e-mail do formulário. Espaço sobrando na planilha também atrapalha. |
| A execução ficou `On hold` | Algo travou a conta (por exemplo, a conexão do Google). Em `Apps`, reconecte a conta e reprocesse. |

### 🚀 Quer ir além?

No caminho Consultoria, acrescente uma segunda regra para só mandar o aviso quando a busca **não** encontrou a linha (campo "Zap Data Was Found" igual a falso — conferir o nome na tela). Valide: reenviando o Fábio, a planilha não muda e nenhum e-mail novo chega.

---

# Projeto Final — Automação pronta para outra pessoa operar

## Descrição

- **Objetivos da Aula:** reunir nome, notas, ficha de operação, bateria de testes, medição de tarefas e decisão de desligamento numa entrega completa.
- **Habilidades Esperadas:** você documenta sozinho uma automação a ponto de outra pessoa conseguir operá-la, prova com testes que ela se comporta como esperado e calcula quanto ela custaria em tarefas por mês.

## Conteúdo

### 🎯 A missão

Você vai sair de férias e outra pessoa da equipe vai cuidar dos leads. Ela nunca viu o seu Zap. Sua missão: deixar tudo pronto para ela — o Zap com nome e nota, uma ficha que explica o que fazer quando algo falha, a prova de que os quatro casos mais comuns funcionam e a conta de quanto isso custa por mês.

### 👐 Execução em etapas (bloco Process)

- **📸 Sugestão de Prints:** (1) nome do Zap no alto do editor com o novo nome; (2) área de notas do Zap aberta com o texto preenchido; (3) Zap history com as quatro execuções da bateria e seus status; (4) aba "Task usage" com "Billable Zap tasks" destacado; (5) chave liga/desliga do Zap.

**Etapa 1 — Renomeie o Zap**
Clique no nome do Zap e digite:
> [MKT] Novo lead no formulário → planilha + aviso

**Etapa 2 — Escreva a nota do Zap**
Abra as notas do Zap (Notes — conferir o nome na tela) e escreva, em três linhas: o que o Zap faz, quem é o dono e onde está a ficha de operação.

**Etapa 3 — Preencha a ficha de operação**
Num documento seu (Google Docs ou bloco de notas), copie e preencha o modelo abaixo:

"""
FICHA DE OPERAÇÃO — [MKT] Novo lead no formulário → planilha + aviso
Dono: 
Gatilho: 
Decisões (filtro e caminhos): 
Ações: 
Dados pessoais que passam pelo Zap: 
Destinos (planilha, e-mail): 
Se aparecer Errored: 
Se aparecer On hold: 
Como evitar duplicidade: 
Risco de laço? Por quê: 
LGPD — finalidade e base legal: 
LGPD — o que dá para não levar (minimizar): 
LGPD — quem vê o histórico (guardado de 29 a 69 dias): 
LGPD — como atender a um pedido de exclusão: 
Tarefas por mês (estimativa): 
"""

**Etapa 4 — Teste o caso novo**
No formulário, envie o lead 11 (Lucas Ferreira, Newsletter).

**Etapa 5 — Teste o caso sem consentimento**
Envie o lead 8 (henrique costa, Não).

**Etapa 6 — Teste o caso repetido**
Envie de novo o lead 2 (BRUNO LIMA).

**Etapa 7 — Teste o caso de e-mail de teste**
Envie de novo o lead 4 (Diego Ramos, teste@teste.com).

**Etapa 8 — Confira a bateria**
Espere 3 minutos e compare o Zap history e a planilha com a tabela:

| Lead | Status esperado | Planilha | E-mail |
|---|---|---|---|
| Lucas Ferreira | Successful | 1 linha nova | Acompanhamento, ~2 min depois |
| henrique costa | Filtered | nada | nada |
| Bruno Lima (repetido) | Successful | nenhuma linha nova | Lead de consultoria |
| Diego Ramos | Filtered | nada | nada |

🏁 Ponto de controle: os quatro resultados batem com a tabela.

**Etapa 9 — Meça as tarefas**
Abra `Zap history > Task usage` e anote quantas tarefas o Zap gastou nas execuções aprovadas desta etapa. Divida pelo número de execuções aprovadas para ter as tarefas por lead.

**Etapa 10 — Calcule o mês**
Faça a conta para 200 leads por mês, dos quais 150 com consentimento: 150 × (tarefas por lead). Anote na ficha e indique o plano que comporta esse volume (o Free tem 100 tarefas e não tem Filter nem Paths).

**Etapa 11 — Decida sobre o Zap**
Se você não vai usar a automação depois do curso, desligue o Zap na chave liga/desliga. Se for mantê-la, anote na ficha a data de fim do teste Pro.

> ⚠️ Cuidado: quando o teste de 14 dias acaba, a conta volta ao Free. Zaps com mais de dois passos deixam de rodar e as execuções ficam retidas. Desligar evita surpresa.

### Verificação formativa

Enunciado: seu Task usage mostra 2 tarefas por lead aprovado. Com 150 leads aprovados por mês, qual plano comporta o Zap?

- a) Free, porque 100 tarefas bastam.
- b) Pro de 750 tarefas, porque são cerca de 300 tarefas e o Zap usa Filter e Paths. **(correta)**
- c) Nenhum plano do Zapier comporta esse volume.
- d) Free, porque Filter e Paths não gastam tarefa.

Feedback de acerto: isso. 150 × 2 = 300 tarefas, e Filter e Paths só existem em planos pagos.
Feedback de erro: Filter e Paths não gastam tarefa, mas não existem no Free, que também tem só 100 tarefas. Refaça a conta: leads aprovados × tarefas por lead.

### 🏁 Como saber que terminou

- [ ] O Zap se chama "[MKT] Novo lead no formulário → planilha + aviso" e tem nota com função, dono e local da ficha.
- [ ] A ficha de operação está preenchida em todos os campos, incluindo as quatro linhas de LGPD.
- [ ] Os quatro testes da bateria deram exatamente o resultado da tabela.
- [ ] A planilha não tem nenhum lead duplicado nem nenhum lead sem consentimento.
- [ ] Você anotou as tarefas por lead (medidas no Task usage) e a estimativa mensal, com o plano necessário.
- [ ] O Zap está desligado, ou a data de fim do teste está anotada na ficha.

---

# A Parte dos Dez — Hábitos de Quem Automatiza sem Sustos

1. **Teste com dado fictício.** Use o domínio example.com: ele não entrega e-mail a ninguém.
2. **Teste em destino de teste.** O teste de ação faz a ação de verdade.
3. **Dê nome que se explica.** "[Área] Gatilho → Resultado" economiza uma reunião.
4. **Escreva a nota do Zap.** Quem herdar o Zap agradece.
5. **Nomeie as versões ao publicar.** Fica fácil voltar a uma que funcionava.
6. **Busque antes de criar.** "Encontrar ou criar" acaba com a duplicidade.
7. **Desconfie de Zap que escreve onde lê.** Atualizar a mesma linha que dispara o Zap cria um laço que gasta tarefas sem parar.
8. **Olhe o Zap history toda semana.** Um Zap com quase só erros por sete dias é desligado sozinho.
9. **Nunca cole senha ou chave em campo de texto.** Use a conexão do app.
10. **Desligue em vez de apagar.** Zap desligado guarda a configuração e as versões; apagado, não.

---

# Conseguiu! E agora?

Você montou uma automação de verdade, ensinou o Zap a decidir, quebrou de propósito, recuperou sem duplicar nada e deixou tudo documentado. Isso é mais do que muita automação em produção tem por aí.

Para continuar: escolha um processo repetitivo do seu trabalho, mapeie gatilho, decisões, ações e dono, e repita o ciclo com dado fictício antes de ligar para valer. Se o volume crescer muito ou você precisar guardar os dados no seu próprio servidor, o próximo passo natural é o n8n.

---

# Destino dos achados da auditoria

| Achado (`_processo/02-analise-hands-on.md`) | Destino nesta versão |
|---|---|
| Sem preparação | Parte 1 da Oficina 1 (Módulo 0) e ficha de leads na abertura |
| Risco de cobrança no teste adicional | Box ⚠️ na Etapa 2 da preparação e primeiro item de "Se travar" |
| Formulário sem tabela | Etapa 8 da Parte 2 da Oficina 1 |
| Etapas agrupadas e sem texto exato | Uma ação por etapa; nomes de campo, regras, assuntos e textos dados por extenso |
| Rótulos sem origem | Breadcrumbs da ajuda oficial; "(conferir o nome na tela)" nos não confirmados; pendências no README |
| Teste cria dado real | Box ⚠️ e Etapa 11 (apagar linha de teste) da Oficina 1 |
| Editar Zap publicado | `Edit Zap` no início das Oficinas 2, 3 e 4; versões nomeadas |
| Filter impreciso | Etapas 3 e 4 da Oficina 2 com regras exatas |
| Formatter sem remapeamento | Etapa 8 da Oficina 2 e box 📌 |
| Paths impreciso | Oficina 3: nomes, Fallback e 🤓 sobre último passo |
| Delay indefinido | Delay For 2 minutos e ponto de controle `Delayed` |
| Replay vago | Oficina 4, Parte 1, Etapas 9–10, com breadcrumbs e aviso sobre o Zap inteiro |
| Quebra pouco confiável | Decisão: a quebra passou a ser o destinatário inválido no Gmail, que demonstra Errored steps sem duplicar a planilha; renomear aba foi descartado porque a planilha pode ser localizada pelo identificador interno |
| Busca com criação vaga | Oficina 4, Parte 2, Etapas 3–5, com rótulos a conferir |
| Critérios vagos | "Deu certo?" e pontos de controle 🏁 com o que conferir e onde |
| Sem verificação formativa | Uma por oficina |
| "Se travar" curto | Quatro a cinco problemas por oficina |
| Segurança ausente | 🤓 sobre OAuth, 📌 sobre conta de estudo, regra de dados fictícios e item 9 da Parte dos Dez |
| Projeto Final repetitivo | Missão de passagem de bastão: nota, ficha de operação com LGPD, bateria de quatro casos, medição no Task usage e decisão de desligar |
| Fim do teste | Etapa 11 do Projeto Final com aviso ⚠️ |
| Roadmap: AI by Zapier, Human in the Loop, webhooks, Next Gen Zaps | Decisão consciente: fora das oficinas (custo multiplicado em tarefas, Free não publica AI by Zapier, recursos em acesso antecipado). Copilot e Schedule ficaram como desafios opcionais |
