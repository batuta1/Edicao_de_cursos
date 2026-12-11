# Roteiro Articulate Rise 360 — Zapier Para Leigos (Hands-on)

## Análise essencial do material-fonte

- Tema: construir, quebrar, recuperar e documentar uma única automação de leads no Zapier (Zapier Forms → Filter → Formatter → Google Sheets → Paths → Gmail).
- Sequência aprovada: 4 oficinas + Projeto Final, 103 minutos (13 minutos acima do alvo de 60–90, mantidos por decisão de 02/12/2026).
- Resultados observáveis: linhas na planilha "TESTE – Leads", status no Zap history (Successful, Filtered, Delayed, Errored), e-mails na caixa de entrada do próprio participante.
- Materiais: 11 leads fictícios com domínio example.com, com casos propositais (sem consentimento, e-mail de teste, envio repetido).
- Lacunas: vários rótulos da interface marcados "(conferir o nome na tela)"; quebra da Oficina 4 não executada de ponta a ponta; ver Pendências de validação.

> A análise orienta a produção e não aparece ao participante.

## Identificação

- Nome do curso: Zapier Para Leigos — Hands-on
- Quantidade de lições: 4 oficinas + 1 Projeto Final
- Formato: autoinstrucional e assíncrono
- Público-alvo: profissionais de comunicação e marketing, operações, atendimento, finanças e pequenos negócios que concluíram Zapier — Essentials
- Pré-requisitos técnicos: conta Zapier nova, que entra automaticamente no teste do plano Pro por 14 dias, sem cartão (o Free não tem Filter, Paths, Formatter nem Zap com mais de uma ação); conta Google de estudo com Google Sheets e Gmail; computador com navegador atualizado e internet
- Tempo estimado: 103 minutos
- Recursos necessários: leads fictícios listados em cada oficina

## Objetivo geral

Você vai construir no Zapier uma automação que leva cada lead do formulário para uma planilha, descarta quem não deu consentimento, arruma nome e telefone, avisa por e-mail conforme o interesse, se recupera de uma falha sem duplicar nada e fica documentada para outra pessoa operar.

## Objetivos de aprendizagem

1. Criar e publicar um Zap com gatilho de formulário e ação de planilha, testado com dado fictício.
2. Aplicar filtro e formatação a um Zap publicado e validar o resultado no histórico.
3. Configurar caminhos com regra e Fallback, com aviso por e-mail e espera.
4. Diagnosticar uma execução com erro, corrigir e reprocessar sem duplicar ações.
5. Produzir a documentação de operação da automação, com bateria de testes e estimativa de tarefas.

---

# Oficina 1 - Seu primeiro Zap: do formulário para a planilha

## Ficha de produção da lição

- Objetivo da lição: preparar conta e planilha de teste, criar o formulário e publicar um Zap de dois passos.
- Resultado observável: três linhas na planilha e três execuções Successful no Zap history.

| Etapa | Conteúdo | Bloco Rise 360 |
|---|---|---|
| Abertura | Título | Cover |
| Regra | Regra de ouro | Statement |
| Problema | Cópia manual | Text |
| Recursos | Ferramentas | List |
| Dados | Ficha de leads fictícios | Text |
| Preparação | Checklist do Módulo 0 | Checklist |
| Alerta | Teste adicional vira cobrança | Text |
| Execução | Preparação, Etapas 1–5 | Process |
| Execução | Formulário, Etapas 1–10 | Process |
| Teoria mínima | OAuth e teste real | Text |
| Execução | Zap, Etapas 1–14 | Process |
| Verificação | Tarefa no teste | Knowledge Check - Multiple Choice |
| Ponto de controle | Deu certo? | Checklist |
| Solução de problemas | Cinco problemas | Accordion |
| Desafio | Copilot | List |

A ficha orienta a produção e não deve aparecer no curso publicado.

> » IA: ▼▼▼ INÍCIO DA LIÇÃO - "Oficina 1 - Seu primeiro Zap: do formulário para a planilha" - todo o conteúdo até o marcador de fim corresponde a UMA única lição no Rise 360; não dividir, duplicar, fundir ou criar sublições. Não publicar este marcador. ▼▼▼

> » IA: BLOCO RISE 360 - COVER. Fundo sólido, sem imagem. Não publicar esta linha.

BLOCO RISE 360
COVER

- Título visível: Seu primeiro Zap: do formulário para a planilha
- Configuração: fundo sólido laranja-escuro; texto branco; sem imagem; botão "Começar".
- Conteúdo visível: Subtítulo: Nunca mais copie resposta de formulário à mão.

> » IA: BLOCO RISE 360 - STATEMENT. Uma frase. Não publicar esta linha.

BLOCO RISE 360
STATEMENT

- Título visível: sem título
- Configuração: estilo de destaque.
- Conteúdo visível: Regra de ouro: teste sempre com dado fictício e destino de teste.

> » IA: BLOCO RISE 360 - TEXT. Inserir verbatim, dois parágrafos. Não publicar esta linha.

BLOCO RISE 360
TEXT

- Título visível: O problema
- Configuração: parágrafo com título.
- Conteúdo visível:

Todo dia você copia à mão as respostas do formulário de contato para uma planilha. Demora, você erra uma letra do e-mail e, numa semana corrida, esquece metade.

Nesta oficina, o Zapier passa a fazer isso sozinho. Você vai usar a mesma automação até o fim do curso: ela cresce a cada oficina. Errar aqui custa uma linha errada numa planilha de teste — e é assim que se aprende.

> » IA: BLOCO RISE 360 - LIST. Recursos; preservar nomes verbatim. Não publicar esta linha.

BLOCO RISE 360
LIST

- Título visível: O que você vai usar
- Configuração: lista com marcadores.
- Conteúdo visível:
  - Zapier, com conta nova no teste do plano Pro.
  - Zapier Forms, para o formulário.
  - Google Sheets, para a planilha "TESTE – Leads".
  - A ficha de leads fictícios, logo abaixo.

> » IA: BLOCO RISE 360 - TEXT. Ficha de dados fictícios; preservar todos os valores verbatim, um lead por linha. Não publicar esta linha.

BLOCO RISE 360
TEXT

- Título visível: Ficha de leads fictícios
- Configuração: parágrafo introdutório seguido de lista numerada em fonte normal; os números dos leads são usados em todo o curso.
- Conteúdo visível:

Todos os e-mails usam o domínio example.com, que não entrega mensagem a ninguém. Formato: nome | e-mail | telefone | interesse | consentimento.

1. ana souza | ana.souza@example.com | (11) 91234-5678 | Curso | Sim
2. BRUNO LIMA | bruno.lima@example.com | (21) 99876-5432 | Consultoria | Sim
3. Carla Mendes | carla.mendes@example.com | (31) 98765-4321 | Curso | Não
4. Diego Ramos | teste@teste.com | (41) 90000-0000 | Curso | Sim
5. elisa prado | elisa.prado@example.com | (51) 93456-7890 | Newsletter | Sim
6. Fábio Teixeira | fabio.teixeira@example.com | (61) 94567-8901 | Consultoria | Sim
7. Gabriela Nunes | gabriela.nunes@example.com | (71) 95678-9012 | Curso | Sim
8. henrique costa | henrique.costa@example.com | (81) 96789-0123 | Newsletter | Não
9. Isabela Rocha | isabela.rocha@example.com | (85) 97890-1234 | Curso | Sim
10. Júlia Martins | julia.martins@example.com | (11) 92345-6789 | Curso | Sim
11. Lucas Ferreira | lucas.ferreira@example.com | (48) 98123-4567 | Newsletter | Sim

> » IA: BLOCO RISE 360 - CHECKLIST. Módulo 0 de verificação; itens marcáveis. Não publicar esta linha.

BLOCO RISE 360
CHECKLIST

- Título visível: Antes de começar: confira
- Configuração: itens marcáveis; não bloqueia o avanço.
- Conteúdo visível:
  - Estou num computador, com navegador atualizado e internet.
  - Tenho uma conta Google de estudo, com Google Sheets e Gmail.
  - Vou criar uma conta Zapier nova, que entra no teste do Pro por 14 dias, sem cartão.
  - Vou usar só os leads fictícios desta ficha; nada de dados reais.
  - Todo e-mail do curso vai para mim mesmo.

> » IA: BLOCO RISE 360 - TEXT. Alerta de cobrança; inserir verbatim. Não publicar esta linha.

BLOCO RISE 360
TEXT

- Título visível: ⚠️ Cuidado com o teste adicional
- Configuração: parágrafo com título, estilo de destaque.
- Conteúdo visível:

Se você já tinha conta Zapier e ela está no plano Free, não inicie um teste novo por lá. Segundo a ajuda oficial, o teste adicional iniciado a partir do Free vira assinatura paga automaticamente no fim. Crie uma conta nova com outro e-mail ou use a conta paga da sua empresa, com autorização.

> » IA: BLOCO RISE 360 - PROCESS. Preparação; uma ação por etapa; preservar breadcrumbs, endereços e textos verbatim. Não publicar esta linha.

BLOCO RISE 360
PROCESS

- Título visível: Parte 1 — Prepare o terreno
- Configuração: cinco etapas; tela introdutória "Conta e planilha em cinco passos."; tela final "Terreno pronto."
- Conteúdo visível:
  - Etapa 1 — Crie a conta Zapier: abra zapier.com e clique no botão de cadastro (Sign up — conferir o nome na tela). Use o e-mail ou a conta Google de estudo.
  - Etapa 2 — Confira o plano: abra zapier.com/app/billing/plans. 🏁 Ponto de controle: aparece o plano Pro em período de teste (trial), com a data de término.
  - Etapa 3 — Crie a planilha: no Google Sheets, crie uma planilha em branco com o nome TESTE – Leads.
  - Etapa 4 — Renomeie a aba: clique duas vezes na aba "Página1" (ou "Sheet1") e digite Leads.
  - Etapa 5 — Escreva os cabeçalhos: na linha 1, digite um título por coluna, de A a E: Nome, E-mail, Telefone, Interesse, Consentimento. 🏁 Ponto de controle: a linha 1 tem exatamente esses cinco títulos e o resto está vazio.

> » IA: BLOCO RISE 360 - PROCESS. Formulário; uma ação por etapa; preservar breadcrumbs e rótulos verbatim. Não publicar esta linha.

BLOCO RISE 360
PROCESS

- Título visível: Parte 2 — Crie o formulário
- Configuração: dez etapas; tela introdutória "Um formulário com cinco campos."; tela final "O formulário já guarda respostas."
- Conteúdo visível:
  - Etapa 1 — Crie um formulário em branco: Zapier > Forms > + Create > Blank form.
  - Etapa 2 — Abra a configuração: clique no componente de formulário na página. Abre uma barra lateral.
  - Etapa 3 — Campo Nome: em Fields > + Add field, escolha um campo de texto curto com o rótulo Nome. Marque como obrigatório.
  - Etapa 4 — Campo E-mail: adicione um campo do tipo e-mail com o rótulo E-mail, obrigatório.
  - Etapa 5 — Campo Telefone: adicione um campo de texto curto com o rótulo Telefone.
  - Etapa 6 — Campo Interesse: adicione um campo de lista suspensa (dropdown — conferir o nome na tela) com o rótulo Interesse e as opções Curso, Consultoria e Newsletter.
  - Etapa 7 — Campo Consentimento: adicione um campo de lista suspensa com o rótulo Consentimento e as opções Sim e Não.
  - Etapa 8 — Ligue a uma tabela: na barra lateral, abra a aba Data e clique em Create Table. Formulário em branco precisa de uma tabela para guardar as respostas.
  - Etapa 9 — Abra o formulário: clique no link do formulário, no canto superior direito. Ele abre numa nova aba.
  - Etapa 10 — Envie a primeira resposta: preencha com o lead 1 (ana souza) e envie. 🏁 Ponto de controle: aparece a mensagem de confirmação.

> » IA: BLOCO RISE 360 - TEXT. Teoria mínima; inserir verbatim. Não publicar esta linha.

BLOCO RISE 360
TEXT

- Título visível: Em 30 segundos: conexão e teste
- Configuração: parágrafo com título.
- Conteúdo visível:

Quando o Zapier pede para "conectar" o Google, quem pergunta se você autoriza é o próprio Google, numa tela dele. Isso se chama OAuth: o Zapier recebe uma autorização, nunca a sua senha. Conecte a conta de estudo, não a do trabalho.

E atenção: testar uma ação faz a ação de verdade. O teste não gasta tarefa, mas tem efeito real.

> » IA: BLOCO RISE 360 - PROCESS. Montagem do Zap; uma ação por etapa; preservar breadcrumbs, nomes de botões em inglês e textos verbatim. Não publicar esta linha.

BLOCO RISE 360
PROCESS

- Título visível: Parte 3 — Monte o Zap
- Configuração: catorze etapas; tela introdutória "Gatilho, ação, teste, publicação."; tela final "Seu primeiro Zap está no ar."
- Conteúdo visível:
  - Etapa 1 — Crie um Zap em branco: passe o mouse na barra lateral esquerda do Zapier e clique em Create a Zap.
  - Etapa 2 — Dê nome ao Zap: clique em "Untitled Zap", no alto, e digite [MKT] Lead do formulário → planilha.
  - Etapa 3 — Escolha o gatilho: clique em Trigger, procure Zapier Forms e escolha o evento de novo envio de formulário (por exemplo, New Form Submission — conferir o nome na tela).
  - Etapa 4 — Escolha o formulário: selecione o formulário que você criou e clique em Continue.
  - Etapa 5 — Teste o gatilho: clique em Test trigger. 🏁 Ponto de controle: aparecem os dados da ana souza, seu dado de amostra.
  - Etapa 6 — Escolha a ação: clique em Action, procure Google Sheets e escolha o evento Create Spreadsheet Row (conferir o nome na tela).
  - Etapa 7 — Conecte a conta Google: clique em Sign in. Na janela do Google, escolha a conta de estudo, leia as permissões e autorize.
  - Etapa 8 — Escolha planilha e aba: em Spreadsheet, escolha TESTE – Leads; em Worksheet, escolha Leads.
  - Etapa 9 — Mapeie os campos: em cada coluna (Nome, E-mail, Telefone, Interesse, Consentimento), clique no campo e escolha o dado de mesmo nome do formulário. Depois, clique em Continue.
  - Etapa 10 — Teste a ação: clique em Test step. 🏁 Ponto de controle: a linha 2 da planilha tem os dados da ana souza.
  - Etapa 11 — Apague a linha de teste: na planilha, apague a linha 2, para ela não atrapalhar a contagem.
  - Etapa 12 — Publique: clique em Publish, no canto superior direito.
  - Etapa 13 — Envie três leads: no formulário, envie, um de cada vez, os leads 5 (elisa prado), 7 (Gabriela Nunes) e 9 (Isabela Rocha).
  - Etapa 14 — Confira o histórico: abra zapier.com/app/history (Zap history) e aguarde até 2 minutos. 🏁 Ponto de controle: três execuções Successful e três linhas novas na planilha.

> » IA: BLOCO RISE 360 - KNOWLEDGE CHECK - MULTIPLE CHOICE. Verificação formativa; preservar verbatim. Não publicar esta linha.

BLOCO RISE 360
KNOWLEDGE CHECK - MULTIPLE CHOICE

- Título visível: Verificação rápida
- Configuração: uma resposta correta; feedback distinto para acerto e erro; nova tentativa habilitada; não pontua.
- Conteúdo visível: Você testou a ação na Etapa 10 e a linha da Ana apareceu na planilha. Quantas tarefas esse teste gastou?
  - a) Uma, porque a linha foi criada.
  - b) Nenhuma: testes não gastam tarefa, mesmo quando fazem a ação de verdade.
  - c) Duas: uma do gatilho e uma da ação.
  - d) Cinco: uma por campo mapeado.
- Gabarito e feedback: correta: b. Acerto: "Isso. Teste não gasta tarefa, mas tem efeito real; por isso você testa em destino de teste." Erro: "Só ações bem-sucedidas em execuções de verdade gastam tarefa. Gatilho nunca gasta, e teste também não."

> » IA: BLOCO RISE 360 - CHECKLIST. Critério de êxito; itens observáveis. Não publicar esta linha.

BLOCO RISE 360
CHECKLIST

- Título visível: Deu certo?
- Configuração: itens marcáveis.
- Conteúdo visível:
  - A planilha tem três linhas: elisa prado, Gabriela Nunes e Isabela Rocha, escritas como foram digitadas.
  - O Zap history mostra três execuções Successful.
  - Essas três execuções gastaram três tarefas, uma por linha criada.

> » IA: BLOCO RISE 360 - ACCORDION. Se travar; um item por problema. Não publicar esta linha.

BLOCO RISE 360
ACCORDION

- Título visível: Se travar
- Configuração: cinco itens, todos fechados ao carregar.
- Conteúdo visível:
  - Item "Em Billing aparece Free, e não Pro trial": a conta não é nova. Não inicie teste adicional, porque ele pode virar cobrança. Crie uma conta nova com outro e-mail.
  - Item "A planilha não aparece em Spreadsheet": você conectou outra conta Google. Em Account, troque para a conta de estudo ou conecte de novo.
  - Item "Os campos não aparecem para mapear": a linha 1 da planilha está sem cabeçalhos ou com outro nome. Corrija a linha 1 e use o botão de atualizar campos (refresh — conferir o nome na tela).
  - Item "Test trigger não encontra nada": envie uma resposta no formulário e teste de novo. Se ainda assim nada aparecer, troque o gatilho para o app Zapier Tables, evento de novo registro, na tabela ligada ao formulário.
  - Item "O histórico ainda está vazio": espere 2 minutos e recarregue a página. No teste Pro, o Zapier pode levar esse tempo para perceber o envio.

> » IA: BLOCO RISE 360 - LIST. Desafio opcional com validação. Não publicar esta linha.

BLOCO RISE 360
LIST

- Título visível: Quer ir além? (opcional)
- Configuração: lista com marcadores.
- Conteúdo visível:
  - Desafio: crie um segundo Zap igual usando o Copilot, descrevendo o fluxo em inglês, em uma frase.
  - Como validar: o Copilot escolheu o mesmo gatilho e a mesma ação que você?
  - Importante: apague esse segundo Zap no fim. Dois Zaps com o mesmo gatilho disparam os dois e duplicam linhas.

> » IA: ▲▲▲ FIM DA LIÇÃO - "Oficina 1 - Seu primeiro Zap: do formulário para a planilha" - encerrar esta lição aqui. Não publicar este marcador. ▲▲▲

---

# Oficina 2 - Filtrar e formatar

## Ficha de produção da lição

- Objetivo da lição: acrescentar filtro e formatação a um Zap publicado.
- Resultado observável: Bruno entra formatado; Carla e Diego aparecem como Filtered.

| Etapa | Conteúdo | Bloco Rise 360 |
|---|---|---|
| Abertura | Título | Cover |
| Problema | Consentimento e bagunça | Text |
| Recursos | Ferramentas e leads | List |
| Teoria mínima | Rascunho e versão | Text |
| Execução | Etapas 1–11 | Process |
| Verificação | Dados novos | Knowledge Check - Multiple Choice |
| Ponto de controle | Deu certo? | Checklist |
| Solução de problemas | Quatro problemas | Accordion |
| Desafio | Data brasileira | List |

A ficha orienta a produção e não deve aparecer no curso publicado.

> » IA: ▼▼▼ INÍCIO DA LIÇÃO - "Oficina 2 - Filtrar e formatar" - todo o conteúdo até o marcador de fim corresponde a UMA única lição no Rise 360; não dividir, duplicar, fundir ou criar sublições. Não publicar este marcador. ▼▼▼

> » IA: BLOCO RISE 360 - COVER. Fundo sólido, sem imagem. Não publicar esta linha.

BLOCO RISE 360
COVER

- Título visível: Filtrar e formatar
- Configuração: fundo sólido laranja-escuro; texto branco; sem imagem; botão "Começar".
- Conteúdo visível: Subtítulo: Só entra quem deve — e entra arrumado.

> » IA: BLOCO RISE 360 - TEXT. Inserir verbatim, um parágrafo. Não publicar esta linha.

BLOCO RISE 360
TEXT

- Título visível: O problema
- Configuração: parágrafo com título.
- Conteúdo visível:

Gente que não deu consentimento está entrando na planilha — e isso é problema de LGPD. Os e-mails de teste da equipe também. E os nomes chegam de todo jeito: "BRUNO LIMA", "elisa prado". Nesta oficina, só entra quem deve, e entra arrumado.

> » IA: BLOCO RISE 360 - LIST. Recursos e leads; preservar valores verbatim. Não publicar esta linha.

BLOCO RISE 360
LIST

- Título visível: O que você vai usar
- Configuração: lista com marcadores.
- Conteúdo visível:
  - O Zap da Oficina 1.
  - Filter by Zapier e Formatter by Zapier, ferramentas do próprio Zapier que não gastam tarefa.
  - Lead 2: BRUNO LIMA | bruno.lima@example.com | (21) 99876-5432 | Consultoria | Sim.
  - Lead 3: Carla Mendes | carla.mendes@example.com | (31) 98765-4321 | Curso | Não.
  - Lead 4: Diego Ramos | teste@teste.com | (41) 90000-0000 | Curso | Sim.

> » IA: BLOCO RISE 360 - TEXT. Teoria mínima; inserir verbatim. Não publicar esta linha.

BLOCO RISE 360
TEXT

- Título visível: Em 30 segundos: editar sem desligar
- Configuração: parágrafo com título.
- Conteúdo visível:

Depois de publicado, o Zap abre em modo de leitura. Para mudar, você clica em Edit Zap: isso cria um rascunho, e a versão publicada continua rodando enquanto você trabalha. Ao publicar de novo, nasce uma versão nova, para a qual você pode voltar se algo der errado.

> » IA: BLOCO RISE 360 - PROCESS. Execução; uma ação por etapa; preservar regras, valores e nomes em inglês verbatim. Não publicar esta linha.

BLOCO RISE 360
PROCESS

- Título visível: Filtre e formate o Zap
- Configuração: onze etapas; tela introdutória "Um filtro, dois formatadores."; tela final "Agora o Zap escolhe e arruma."
- Conteúdo visível:
  - Etapa 1 — Abra para edição: abra o Zap e clique em Edit Zap, no canto superior direito.
  - Etapa 2 — Adicione o filtro: clique no + entre o gatilho e a ação e escolha Filter.
  - Etapa 3 — Primeira regra: em Configure & test, escolha o campo Consentimento, a regra (Text) Exactly matches e digite Sim.
  - Etapa 4 — Segunda regra: clique em + And. Escolha o campo E-mail, a regra (Text) Does not contain e digite teste.
  - Etapa 5 — Teste o filtro: clique em Continue. 🏁 Ponto de controle: o Zapier avisa que o dado de amostra (Ana, com Sim) teria continuado.
  - Etapa 6 — Formate o nome: clique no + entre o filtro e a ação e escolha Formatter > Text > transformação de iniciais maiúsculas (Titlecase — conferir o nome na tela). Em Input, escolha Nome. Clique em Continue e em Test step. 🏁 Ponto de controle: a saída mostra "Ana Souza".
  - Etapa 7 — Formate o telefone: clique no + logo abaixo e escolha Formatter > Numbers > Format Phone Number. Em Input, escolha Telefone; escolha o formato E.164 e o país Brasil (conferir os nomes na tela). Teste. 🏁 Ponto de controle: a saída mostra "+5511912345678".
  - Etapa 8 — Refaça o mapeamento: no passo do Google Sheets, troque Nome pela saída do formatador de nome e Telefone pela saída do formatador de telefone. Sem isso, a planilha continua recebendo o dado cru.
  - Etapa 9 — Publique: clique em Publish. Se houver campo para nomear a versão, digite v2 – filtro e formatação.
  - Etapa 10 — Envie três leads: no formulário, envie os leads 2 (BRUNO LIMA), 3 (Carla Mendes) e 4 (Diego Ramos).
  - Etapa 11 — Confira: abra o Zap history e aguarde até 2 minutos. 🏁 Ponto de controle: Bruno Successful; Carla e Diego Filtered. Na planilha, uma linha nova: "Bruno Lima", "+5521998765432".

> » IA: BLOCO RISE 360 - KNOWLEDGE CHECK - MULTIPLE CHOICE. Verificação formativa; preservar verbatim. Não publicar esta linha.

BLOCO RISE 360
KNOWLEDGE CHECK - MULTIPLE CHOICE

- Título visível: Verificação rápida
- Configuração: uma resposta correta; feedback distinto para acerto e erro; nova tentativa habilitada; não pontua.
- Conteúdo visível: Por que "elisa prado", que entrou na Oficina 1, continua em minúsculas na planilha?
  - a) O Formatter só funciona com nomes em maiúsculas.
  - b) O Zap só age em dados novos; a linha da Elisa foi criada antes da nova versão.
  - c) O filtro bloqueou a Elisa.
  - d) A Elisa deu "Não" no consentimento.
- Gabarito e feedback: correta: b. Acerto: "Exato. Publicar uma versão nova não reprocessa o que já passou." Erro: "A Elisa deu Sim e passou na Oficina 1, quando ainda não havia Formatter. Zaps não voltam no tempo: só tratam dados que chegam depois de publicados."

> » IA: BLOCO RISE 360 - CHECKLIST. Critério de êxito. Não publicar esta linha.

BLOCO RISE 360
CHECKLIST

- Título visível: Deu certo?
- Configuração: itens marcáveis.
- Conteúdo visível:
  - Só o Bruno entrou na planilha, como "Bruno Lima" e "+5521998765432".
  - Carla e Diego aparecem como Filtered no Zap history.
  - Carla e Diego não gastaram tarefa.

> » IA: BLOCO RISE 360 - ACCORDION. Se travar; um item por problema. Não publicar esta linha.

BLOCO RISE 360
ACCORDION

- Título visível: Se travar
- Configuração: quatro itens, todos fechados ao carregar.
- Conteúdo visível:
  - Item "Não acho Filter ou Formatter": confira em Billing se a conta está no teste Pro. No Free, essas ferramentas não aparecem.
  - Item "A Carla passou no filtro": a regra precisa ser (Text) Exactly matches com Sim. Se você usou outra regra, troque. Confira também se não sobrou espaço antes ou depois do "Sim".
  - Item "O botão Publish está cinza": algum passo precisa de atenção e mostra um ícone de alerta. Abra o passo marcado, complete o campo e teste de novo.
  - Item "A planilha recebeu BRUNO LIMA": faltou a Etapa 8. O passo da planilha ainda usa o dado do formulário. Edite, remapeie Nome e Telefone e publique.

> » IA: BLOCO RISE 360 - LIST. Desafio opcional com validação. Não publicar esta linha.

BLOCO RISE 360
LIST

- Título visível: Quer ir além? (opcional)
- Configuração: lista com marcadores.
- Conteúdo visível:
  - Desafio: acrescente um Formatter > Date / Time que grave a data do envio no formato DD/MM/AAAA, numa nova coluna "Recebido em".
  - Como validar: a próxima linha da planilha mostra a data no formato brasileiro.

> » IA: ▲▲▲ FIM DA LIÇÃO - "Oficina 2 - Filtrar e formatar" - encerrar esta lição aqui. Não publicar este marcador. ▲▲▲

---

# Oficina 3 - Avisar do jeito certo

## Ficha de produção da lição

- Objetivo da lição: criar dois caminhos (regra e Fallback), cada um com aviso por e-mail, e uma espera.
- Resultado observável: e-mail de consultoria do Fábio quase na hora; e-mail de acompanhamento da Ana cerca de 2 minutos depois; status Delayed no histórico.

| Etapa | Conteúdo | Bloco Rise 360 |
|---|---|---|
| Abertura | Título | Cover |
| Problema | Leads diferentes | Text |
| Recursos | Ferramentas e leads | List |
| Teoria mínima | Paths no fim | Statement |
| Execução | Etapas 1–5 | Process |
| Texto para digitar | Corpos dos e-mails | Text |
| Execução | Etapas 6–12 | Process |
| Verificação | Fallback | Knowledge Check - Multiple Choice |
| Ponto de controle | Deu certo? | Checklist |
| Solução de problemas | Quatro problemas | Accordion |
| Desafio | Schedule semanal | List |

A ficha orienta a produção e não deve aparecer no curso publicado.

> » IA: ▼▼▼ INÍCIO DA LIÇÃO - "Oficina 3 - Avisar do jeito certo" - todo o conteúdo até o marcador de fim corresponde a UMA única lição no Rise 360; não dividir, duplicar, fundir ou criar sublições. Não publicar este marcador. ▼▼▼

> » IA: BLOCO RISE 360 - COVER. Fundo sólido, sem imagem. Não publicar esta linha.

BLOCO RISE 360
COVER

- Título visível: Avisar do jeito certo
- Configuração: fundo sólido laranja-escuro; texto branco; sem imagem; botão "Começar".
- Conteúdo visível: Subtítulo: Cada lead no seu caminho, cada aviso na hora certa.

> » IA: BLOCO RISE 360 - TEXT. Inserir verbatim, um parágrafo. Não publicar esta linha.

BLOCO RISE 360
TEXT

- Título visível: O problema
- Configuração: parágrafo com título.
- Conteúdo visível:

Lead de consultoria vale ouro: alguém precisa ligar hoje. Lead de curso ou newsletter pode receber um acompanhamento mais calmo. Hoje, todo mundo é tratado igual. Nesta oficina, cada lead segue o caminho certo — e o aviso chega no seu e-mail.

> » IA: BLOCO RISE 360 - LIST. Recursos e leads; preservar valores verbatim. Não publicar esta linha.

BLOCO RISE 360
LIST

- Título visível: O que você vai usar
- Configuração: lista com marcadores.
- Conteúdo visível:
  - O Zap da Oficina 2.
  - Paths by Zapier, Delay by Zapier e Gmail, da conta Google de estudo.
  - Lead 6: Fábio Teixeira | fabio.teixeira@example.com | (61) 94567-8901 | Consultoria | Sim.
  - Lead 1: ana souza | ana.souza@example.com | (11) 91234-5678 | Curso | Sim.

> » IA: BLOCO RISE 360 - STATEMENT. Uma frase; dica técnica. Não publicar esta linha.

BLOCO RISE 360
STATEMENT

- Título visível: sem título
- Configuração: estilo de destaque.
- Conteúdo visível: Paths é sempre o último passo: cada caminho leva as próprias ações.

> » IA: BLOCO RISE 360 - PROCESS. Execução, primeira parte; uma ação por etapa; preservar nomes em inglês e valores verbatim. Não publicar esta linha.

BLOCO RISE 360
PROCESS

- Título visível: Crie o caminho Consultoria
- Configuração: cinco etapas; tela introdutória "Primeiro, o caminho que vale ouro."; tela final "Agora, o texto do aviso."
- Conteúdo visível:
  - Etapa 1 — Abra para edição: abra o Zap e clique em Edit Zap.
  - Etapa 2 — Adicione os caminhos: clique no + abaixo do passo do Google Sheets e escolha Paths. O Zapier cria Path A e Path B.
  - Etapa 3 — Configure o Path A: abra Path A, renomeie para Consultoria e, em Path rules, crie a regra: campo Interesse, (Text) Exactly matches, valor Consultoria.
  - Etapa 4 — Adicione o Gmail: dentro do caminho Consultoria, adicione uma ação Gmail com o evento de enviar e-mail (Send Email — conferir o nome na tela).
  - Etapa 5 — Conecte o Gmail: clique em Sign in, escolha a conta Google de estudo e autorize o envio de e-mails.

> » IA: BLOCO RISE 360 - TEXT. Textos a digitar; preservar verbatim; colchetes indicam campos a mapear. Não publicar esta linha.

BLOCO RISE 360
TEXT

- Título visível: Textos dos dois avisos
- Configuração: parágrafo introdutório e dois blocos de texto; colchetes indicam o dado a mapear.
- Conteúdo visível:

Nos dois avisos, To é o seu e-mail de estudo. Onde houver colchetes, clique no campo e escolha o dado indicado em vez de digitar.

Aviso do caminho Consultoria — Subject: Lead de consultoria: [saída do formatador de nome]. Body: Ligar hoje. E-mail: [E-mail] | Telefone: [saída do formatador de telefone] | Interesse: [Interesse]

Aviso do caminho Demais interesses — Subject: Novo lead para acompanhamento: [saída do formatador de nome]. Body: Acompanhar esta semana. E-mail: [E-mail] | Telefone: [saída do formatador de telefone] | Interesse: [Interesse]

> » IA: BLOCO RISE 360 - PROCESS. Execução, segunda parte; uma ação por etapa; preservar nomes em inglês e valores verbatim. Não publicar esta linha.

BLOCO RISE 360
PROCESS

- Título visível: Complete os avisos e teste
- Configuração: sete etapas; tela introdutória "Avisos, reserva e espera."; tela final "Dois caminhos funcionando."
- Conteúdo visível:
  - Etapa 1 — Escreva o aviso de consultoria: preencha To, Subject e Body com o texto "Aviso do caminho Consultoria" e clique em Test step. 🏁 Ponto de controle: chega na sua caixa de entrada "Lead de consultoria: Ana Souza" (é o dado de amostra).
  - Etapa 2 — Configure a reserva: abra Path B, renomeie para Demais interesses e, em Path rules, escolha Fallback. Ele roda quando nenhum outro caminho serve.
  - Etapa 3 — Adicione a espera: dentro de Demais interesses, adicione Delay, escolha Delay For e defina 2 minutos.
  - Etapa 4 — Adicione o segundo aviso: abaixo da espera, adicione Gmail com envio de e-mail, preencha com o texto "Aviso do caminho Demais interesses" e teste.
  - Etapa 5 — Publique: clique em Publish (versão v3 – caminhos e aviso, se houver campo).
  - Etapa 6 — Teste o caminho Consultoria: no formulário, envie o lead 6 (Fábio Teixeira).
  - Etapa 7 — Teste o caminho de reserva: envie o lead 1 (ana souza) e abra o Zap history logo em seguida. 🏁 Ponto de controle: a execução da Ana aparece como Delayed por cerca de 2 minutos e depois vira Successful.

> » IA: BLOCO RISE 360 - KNOWLEDGE CHECK - MULTIPLE CHOICE. Verificação formativa; preservar verbatim. Não publicar esta linha.

BLOCO RISE 360
KNOWLEDGE CHECK - MULTIPLE CHOICE

- Título visível: Verificação rápida
- Configuração: uma resposta correta; feedback distinto para acerto e erro; nova tentativa habilitada; não pontua.
- Conteúdo visível: Um lead chega com Interesse "Newsletter". Qual caminho ele segue?
  - a) Nenhum: a regra do Path A não serve, então o Zap para.
  - b) Demais interesses, porque é o caminho Fallback.
  - c) Os dois caminhos ao mesmo tempo.
  - d) Consultoria, porque é o primeiro.
- Gabarito e feedback: correta: b. Acerto: "Certo. O Fallback existe para pegar tudo o que não se encaixa nas outras regras." Erro: "O Path A só aceita Consultoria. Quando nenhuma regra serve, o Fallback roda; sem ele, o lead pararia nos caminhos."

> » IA: BLOCO RISE 360 - CHECKLIST. Critério de êxito. Não publicar esta linha.

BLOCO RISE 360
CHECKLIST

- Título visível: Deu certo?
- Configuração: itens marcáveis.
- Conteúdo visível:
  - A planilha ganhou duas linhas: Fábio Teixeira e Ana Souza.
  - Chegou "Lead de consultoria: Fábio Teixeira" quase na hora.
  - Chegou "Novo lead para acompanhamento: Ana Souza" cerca de 2 minutos depois.
  - Cada execução gastou duas tarefas: a linha e o e-mail. Paths e Delay não gastam.

> » IA: BLOCO RISE 360 - ACCORDION. Se travar; um item por problema. Não publicar esta linha.

BLOCO RISE 360
ACCORDION

- Título visível: Se travar
- Configuração: quatro itens, todos fechados ao carregar.
- Conteúdo visível:
  - Item "O e-mail não chega": olhe o spam e a aba Promoções. Confira se o To é o seu e-mail de estudo, sem espaço.
  - Item "Não acho Fallback": confira se você está no Path B. O Fallback precisa ser o caminho mais à direita, e só pode haver um.
  - Item "O assunto chegou sem nome": o nome não foi mapeado. Edite o passo Gmail, clique no Subject e escolha a saída do formatador de nome.
  - Item "A Ana não ficou em Delayed": você abriu o histórico depois de 2 minutos. Tudo bem: abra a execução e confira que o passo Delay aparece antes do Gmail.

> » IA: BLOCO RISE 360 - LIST. Desafio opcional com validação. Não publicar esta linha.

BLOCO RISE 360
LIST

- Título visível: Quer ir além? (opcional)
- Configuração: lista com marcadores.
- Conteúdo visível:
  - Desafio: crie um Zap separado com gatilho Schedule (Every Week, segunda-feira às 9h) que mande para você o e-mail "Revisar planilha de leads".
  - Como validar: o Zap aparece publicado com a próxima data de execução. Depois, desligue-o.

> » IA: ▲▲▲ FIM DA LIÇÃO - "Oficina 3 - Avisar do jeito certo" - encerrar esta lição aqui. Não publicar este marcador. ▲▲▲

---

# Oficina 4 - Quebrar, monitorar e recuperar

## Ficha de produção da lição

- Objetivo da lição: diagnosticar e reprocessar uma falha sem duplicar ações e eliminar linhas duplicadas.
- Resultado observável: uma única linha da Júlia com e-mail recebido após o reprocessamento; uma única linha do Fábio após três envios.

| Etapa | Conteúdo | Bloco Rise 360 |
|---|---|---|
| Abertura | Título | Cover |
| Problema | Erro do colega e envio duplo | Text |
| Recursos | Ferramentas e leads | List |
| Execução | Quebrar e diagnosticar, Etapas 1–7 | Process |
| Execução | Corrigir e reprocessar, Etapas 8–10 | Process |
| Alerta | Entire Zap duplica | Statement |
| Execução | Acabar com a duplicidade, Etapas 1–8 | Process |
| Dica | Busca gasta tarefa | Text |
| Verificação | Tipo de reprocessamento | Knowledge Check - Multiple Choice |
| Ponto de controle | Deu certo? | Checklist |
| Solução de problemas | Cinco problemas | Accordion |
| Desafio | Zap Data Was Found | List |

A ficha orienta a produção e não deve aparecer no curso publicado.

> » IA: ▼▼▼ INÍCIO DA LIÇÃO - "Oficina 4 - Quebrar, monitorar e recuperar" - todo o conteúdo até o marcador de fim corresponde a UMA única lição no Rise 360; não dividir, duplicar, fundir ou criar sublições. Não publicar este marcador. ▼▼▼

> » IA: BLOCO RISE 360 - COVER. Fundo sólido, sem imagem. Não publicar esta linha.

BLOCO RISE 360
COVER

- Título visível: Quebrar, monitorar e recuperar
- Configuração: fundo sólido laranja-escuro; texto branco; sem imagem; botão "Começar".
- Conteúdo visível: Subtítulo: Quebre de propósito, conserte sem duplicar.

> » IA: BLOCO RISE 360 - TEXT. Inserir verbatim, um parágrafo. Não publicar esta linha.

BLOCO RISE 360
TEXT

- Título visível: O problema
- Configuração: parágrafo com título.
- Conteúdo visível:

Um colega editou o Zap e digitou o destinatário do e-mail errado. Os avisos param de chegar e ninguém percebe. Ao mesmo tempo, o Fábio, empolgado, envia o formulário duas vezes, e a planilha fica com ele em dobro. Você vai provocar os dois problemas de propósito e resolvê-los do jeito certo.

> » IA: BLOCO RISE 360 - LIST. Recursos e leads; preservar valores verbatim. Não publicar esta linha.

BLOCO RISE 360
LIST

- Título visível: O que você vai usar
- Configuração: lista com marcadores.
- Conteúdo visível:
  - O Zap da Oficina 3.
  - Zap history: zapier.com/app/history.
  - Lead 10: Júlia Martins | julia.martins@example.com | (11) 92345-6789 | Curso | Sim.
  - Lead 6: Fábio Teixeira | fabio.teixeira@example.com | (61) 94567-8901 | Consultoria | Sim.

> » IA: BLOCO RISE 360 - PROCESS. Quebra e diagnóstico; uma ação por etapa; preservar valores e nomes de abas verbatim. Não publicar esta linha.

BLOCO RISE 360
PROCESS

- Título visível: Parte 1 — Quebre e encontre a falha
- Configuração: sete etapas; tela introdutória "Um erro plantado de propósito."; tela final "Agora você sabe onde e por quê."
- Conteúdo visível:
  - Etapa 1 — Abra para edição: abra o Zap e clique em Edit Zap.
  - Etapa 2 — Plante o erro: no passo Gmail do caminho Demais interesses, apague o conteúdo de To e digite secretaria, sem arroba. É o erro do colega.
  - Etapa 3 — Publique o erro: clique em Publish (versão v4 – erro proposital, se houver campo).
  - Etapa 4 — Envie a Júlia: no formulário, envie o lead 10 (Júlia Martins, Curso).
  - Etapa 5 — Encontre a falha: espere uns 3 minutos, porque a espera de 2 minutos vem antes do e-mail, e abra o Zap history. 🏁 Ponto de controle: a execução da Júlia aparece com status Errored.
  - Etapa 6 — Leia o diagnóstico: clique na execução e no passo Gmail com erro. Leia a aba Troubleshoot e depois a aba Logs. 🏁 Ponto de controle: você identifica que o endereço de destino é inválido.
  - Etapa 7 — Confira a planilha: a linha da Júlia já está lá. O passo da planilha deu certo; só o e-mail falhou.

> » IA: BLOCO RISE 360 - PROCESS. Correção e reprocessamento; uma ação por etapa; preservar botões em inglês verbatim. Não publicar esta linha.

BLOCO RISE 360
PROCESS

- Título visível: Parte 1 — Corrija e reprocesse só o que falhou
- Configuração: três etapas; tela introdutória "Conserto sem efeito colateral."; tela final "Recuperado, sem duplicar."
- Conteúdo visível:
  - Etapa 8 — Corrija o destinatário: clique em Edit Zap, troque secretaria pelo seu e-mail de estudo no passo Gmail e publique (versão v5 – destinatário corrigido).
  - Etapa 9 — Marque a execução: no Zap history, marque a caixa de seleção ao lado da execução da Júlia.
  - Etapa 10 — Reprocesse: no canto superior esquerdo, clique em Play 1 e, na janela, em Replay. 🏁 Ponto de controle: chega "Novo lead para acompanhamento: Júlia Martins" e a planilha continua com uma única linha da Júlia.

> » IA: BLOCO RISE 360 - STATEMENT. Uma frase; alerta. Não publicar esta linha.

BLOCO RISE 360
STATEMENT

- Título visível: sem título
- Configuração: estilo de destaque.
- Conteúdo visível: Reprocessar o Zap inteiro refaria a planilha e criaria uma segunda Júlia.

> » IA: BLOCO RISE 360 - PROCESS. Duplicidade; uma ação por etapa; preservar nomes em inglês verbatim. Não publicar esta linha.

BLOCO RISE 360
PROCESS

- Título visível: Parte 2 — Acabe com a duplicidade
- Configuração: oito etapas; tela introdutória "O Fábio clicou duas vezes."; tela final "Agora o Zap busca antes de criar."
- Conteúdo visível:
  - Etapa 1 — Provoque a duplicidade: no formulário, envie de novo o lead 6 (Fábio Teixeira), exatamente igual. 🏁 Ponto de controle: em até 2 minutos, a planilha tem duas linhas do Fábio.
  - Etapa 2 — Abra para edição: abra o Zap e clique em Edit Zap.
  - Etapa 3 — Troque criar por buscar: no passo do Google Sheets, troque o evento Create Spreadsheet Row pelo evento de busca de linha (Lookup Spreadsheet Row — conferir o nome na tela).
  - Etapa 4 — Diga como buscar: em Lookup Column, escolha E-mail; em Lookup Value, mapeie o campo E-mail do formulário.
  - Etapa 5 — Ligue criar se não existir: marque a opção de criar a linha quando a busca não encontrar nada (conferir o nome na tela) e mapeie de novo as cinco colunas, com nome e telefone vindos dos formatadores.
  - Etapa 6 — Teste e publique: clique em Test step e depois em Publish (versão v6 – anti-duplicidade).
  - Etapa 7 — Apague a duplicata: na planilha, apague a segunda linha do Fábio.
  - Etapa 8 — Reenvie o Fábio: envie o lead 6 pela terceira vez. 🏁 Ponto de controle: o Zap history mostra Successful, chega o e-mail de consultoria e a planilha continua com uma única linha do Fábio.

> » IA: BLOCO RISE 360 - TEXT. Dica; inserir verbatim. Não publicar esta linha.

BLOCO RISE 360
TEXT

- Título visível: 💡 Dica: a busca também gasta tarefa
- Configuração: parágrafo com título.
- Conteúdo visível:

Confira quanto o Zap gastou em Zap history > Task usage. Você vai usar esse número no Projeto Final.

> » IA: BLOCO RISE 360 - KNOWLEDGE CHECK - MULTIPLE CHOICE. Verificação formativa; preservar verbatim. Não publicar esta linha.

BLOCO RISE 360
KNOWLEDGE CHECK - MULTIPLE CHOICE

- Título visível: Verificação rápida
- Configuração: uma resposta correta; feedback distinto para acerto e erro; nova tentativa habilitada; não pontua.
- Conteúdo visível: No Zap history há uma execução em que a planilha deu certo e o e-mail falhou. Qual reprocessamento evita uma linha duplicada?
  - a) Reprocessar o Zap inteiro.
  - b) Reprocessar só os passos com erro.
  - c) Enviar o formulário de novo.
  - d) Desligar e ligar o Zap.
- Gabarito e feedback: correta: b. Acerto: "Isso. Só o e-mail é refeito; a linha da planilha fica como estava." Erro: "Reprocessar o Zap inteiro e reenviar o formulário refazem a planilha. Desligar e ligar não reprocessa nada que já passou."

> » IA: BLOCO RISE 360 - CHECKLIST. Critério de êxito. Não publicar esta linha.

BLOCO RISE 360
CHECKLIST

- Título visível: Deu certo?
- Configuração: itens marcáveis.
- Conteúdo visível:
  - A Júlia aparece uma única vez na planilha.
  - O e-mail da Júlia chegou depois do reprocessamento.
  - O Fábio, enviado três vezes, aparece uma vez só na planilha.
  - O Zap history mostra a sequência: Errored, o reprocessamento e as execuções Successful.

> » IA: BLOCO RISE 360 - ACCORDION. Se travar; um item por problema. Não publicar esta linha.

BLOCO RISE 360
ACCORDION

- Título visível: Se travar
- Configuração: cinco itens, todos fechados ao carregar.
- Conteúdo visível:
  - Item "A execução da Júlia não ficou Errored": o Zapier pode ter recusado o endereço já no editor, ou o Gmail aceitou o envio. Confira se o To publicado é mesmo secretaria. Se a execução ficou Successful, troque o To por secretaria@ e repita a Etapa 4 com um nome fictício inventado por você e e-mail no domínio example.com.
  - Item "Não aparece o botão Play 1": marque primeiro a caixa de seleção da execução. No plano Free, só execuções com erro podem ser reprocessadas; no teste Pro, todas.
  - Item "O replay fala de mudança no Zap": execuções não podem ser reprocessadas se a ordem dos passos ou os apps do Zap mudaram. Corrija só o campo To, sem mexer na estrutura.
  - Item "A busca não encontra o Fábio e cria outra linha": confira se Lookup Column é E-mail e se o valor buscado é o e-mail do formulário. Espaço sobrando na planilha também atrapalha.
  - Item "A execução ficou On hold": algo travou a conta, como a conexão do Google. Em Apps, reconecte a conta e reprocesse.

> » IA: BLOCO RISE 360 - LIST. Desafio opcional com validação. Não publicar esta linha.

BLOCO RISE 360
LIST

- Título visível: Quer ir além? (opcional)
- Configuração: lista com marcadores.
- Conteúdo visível:
  - Desafio: no caminho Consultoria, acrescente uma segunda regra para só mandar o aviso quando a busca não encontrou a linha (campo Zap Data Was Found igual a falso — conferir o nome na tela).
  - Como validar: reenviando o Fábio, a planilha não muda e nenhum e-mail novo chega.

> » IA: ▲▲▲ FIM DA LIÇÃO - "Oficina 4 - Quebrar, monitorar e recuperar" - encerrar esta lição aqui. Não publicar este marcador. ▲▲▲

---

# Projeto Final - Automação pronta para outra pessoa operar

## Ficha de produção da lição

- Objetivo da lição: documentar, testar e dimensionar a automação para que outra pessoa a opere.
- Resultado observável: Zap renomeado com nota; ficha de operação preenchida; quatro testes com o resultado esperado; estimativa mensal de tarefas.

| Etapa | Conteúdo | Bloco Rise 360 |
|---|---|---|
| Abertura | Título | Cover |
| Missão | Passagem de bastão | Text |
| Execução | Nome e nota, Etapas 1–2 | Process |
| Modelo para copiar | Ficha de operação | Text |
| Execução | Ficha e bateria, Etapas 3–8 | Process |
| Gabarito | Resultado esperado da bateria | Accordion |
| Execução | Medição e decisão, Etapas 9–11 | Process |
| Alerta | Fim do teste | Statement |
| Verificação | Custo mensal | Knowledge Check - Multiple Choice |
| Critérios | Como saber que terminou | Checklist |

A ficha orienta a produção e não deve aparecer no curso publicado.

> » IA: ▼▼▼ INÍCIO DA LIÇÃO - "Projeto Final - Automação pronta para outra pessoa operar" - todo o conteúdo até o marcador de fim corresponde a UMA única lição no Rise 360; não dividir, duplicar, fundir ou criar sublições. Não publicar este marcador. ▼▼▼

> » IA: BLOCO RISE 360 - COVER. Fundo sólido, sem imagem. Não publicar esta linha.

BLOCO RISE 360
COVER

- Título visível: Automação pronta para outra pessoa operar
- Configuração: fundo sólido laranja-escuro; texto branco; sem imagem; botão "Começar".
- Conteúdo visível: Subtítulo: Você sai de férias; a automação continua em boas mãos.

> » IA: BLOCO RISE 360 - TEXT. Missão; inserir verbatim. Não publicar esta linha.

BLOCO RISE 360
TEXT

- Título visível: A missão
- Configuração: parágrafo com título.
- Conteúdo visível:

Você vai sair de férias e outra pessoa da equipe vai cuidar dos leads. Ela nunca viu o seu Zap. Sua missão: deixar tudo pronto — o Zap com nome e nota, uma ficha que diz o que fazer quando algo falha, a prova de que os quatro casos mais comuns funcionam e a conta de quanto isso custa por mês.

> » IA: BLOCO RISE 360 - PROCESS. Nome e nota; uma ação por etapa; preservar o nome do Zap verbatim. Não publicar esta linha.

BLOCO RISE 360
PROCESS

- Título visível: Dê nome e nota ao Zap
- Configuração: duas etapas; tela introdutória "Um nome que se explica."; tela final "Agora, a ficha."
- Conteúdo visível:
  - Etapa 1 — Renomeie o Zap: clique no nome do Zap e digite [MKT] Novo lead no formulário → planilha + aviso.
  - Etapa 2 — Escreva a nota: abra as notas do Zap (Notes — conferir o nome na tela) e escreva, em três linhas, o que o Zap faz, quem é o dono e onde está a ficha de operação.

> » IA: BLOCO RISE 360 - TEXT. Modelo editável; preservar verbatim entre aspas triplas, com uma linha por campo. Não publicar esta linha.

BLOCO RISE 360
TEXT

- Título visível: Modelo da ficha de operação (copie)
- Configuração: parágrafo introdutório e bloco de texto em fonte monoespaçada, preservando as quebras de linha.
- Conteúdo visível:

Copie o modelo abaixo para um documento seu (Google Docs ou bloco de notas) e preencha cada linha.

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

> » IA: BLOCO RISE 360 - PROCESS. Ficha e bateria; uma ação por etapa; preservar os números dos leads. Não publicar esta linha.

BLOCO RISE 360
PROCESS

- Título visível: Preencha a ficha e rode a bateria
- Configuração: seis etapas; tela introdutória "Quatro casos, quatro resultados esperados."; tela final "Compare com o gabarito abaixo."
- Conteúdo visível:
  - Etapa 3 — Preencha a ficha: copie o modelo para um documento seu e preencha todas as linhas.
  - Etapa 4 — Caso novo: no formulário, envie o lead 11 (Lucas Ferreira | lucas.ferreira@example.com | (48) 98123-4567 | Newsletter | Sim).
  - Etapa 5 — Caso sem consentimento: envie o lead 8 (henrique costa | henrique.costa@example.com | (81) 96789-0123 | Newsletter | Não).
  - Etapa 6 — Caso repetido: envie de novo o lead 2 (BRUNO LIMA | bruno.lima@example.com | (21) 99876-5432 | Consultoria | Sim).
  - Etapa 7 — Caso de e-mail de teste: envie de novo o lead 4 (Diego Ramos | teste@teste.com | (41) 90000-0000 | Curso | Sim).
  - Etapa 8 — Confira a bateria: espere 3 minutos e compare o Zap history e a planilha com o gabarito a seguir. 🏁 Ponto de controle: os quatro resultados batem.

> » IA: BLOCO RISE 360 - ACCORDION. Gabarito da bateria; um item por lead. Não publicar esta linha.

BLOCO RISE 360
ACCORDION

- Título visível: Resultado esperado da bateria
- Configuração: quatro itens, todos fechados ao carregar.
- Conteúdo visível:
  - Item "Lucas Ferreira": status Successful; uma linha nova na planilha; e-mail de acompanhamento cerca de 2 minutos depois.
  - Item "henrique costa": status Filtered; nada na planilha; nenhum e-mail.
  - Item "Bruno Lima (repetido)": status Successful; nenhuma linha nova na planilha; e-mail "Lead de consultoria: Bruno Lima".
  - Item "Diego Ramos": status Filtered; nada na planilha; nenhum e-mail.

> » IA: BLOCO RISE 360 - PROCESS. Medição e decisão; uma ação por etapa; preservar números verbatim. Não publicar esta linha.

BLOCO RISE 360
PROCESS

- Título visível: Meça, calcule e decida
- Configuração: três etapas; tela introdutória "Quanto custa e o que fazer depois."; tela final "Entrega pronta."
- Conteúdo visível:
  - Etapa 9 — Meça as tarefas: abra Zap history > Task usage e anote quantas tarefas o Zap gastou nas execuções aprovadas da bateria. Divida pelo número de execuções aprovadas para ter as tarefas por lead.
  - Etapa 10 — Calcule o mês: para 200 leads por mês, 150 com consentimento, faça 150 × tarefas por lead. Anote na ficha e indique o plano que comporta o volume; o Free tem 100 tarefas e não tem Filter nem Paths.
  - Etapa 11 — Decida sobre o Zap: se não vai usar a automação depois do curso, desligue o Zap na chave liga/desliga. Se vai mantê-la, anote na ficha a data de fim do teste Pro.

> » IA: BLOCO RISE 360 - STATEMENT. Uma frase; alerta. Não publicar esta linha.

BLOCO RISE 360
STATEMENT

- Título visível: sem título
- Configuração: estilo de destaque.
- Conteúdo visível: Quando o teste acaba, a conta volta ao Free e Zaps de vários passos param.

> » IA: BLOCO RISE 360 - KNOWLEDGE CHECK - MULTIPLE CHOICE. Verificação formativa; preservar verbatim. Não publicar esta linha.

BLOCO RISE 360
KNOWLEDGE CHECK - MULTIPLE CHOICE

- Título visível: Verificação rápida
- Configuração: uma resposta correta; feedback distinto para acerto e erro; nova tentativa habilitada; não pontua.
- Conteúdo visível: Seu Task usage mostra 2 tarefas por lead aprovado. Com 150 leads aprovados por mês, qual plano comporta o Zap?
  - a) Free, porque 100 tarefas bastam.
  - b) Pro de 750 tarefas, porque são cerca de 300 tarefas e o Zap usa Filter e Paths.
  - c) Nenhum plano do Zapier comporta esse volume.
  - d) Free, porque Filter e Paths não gastam tarefa.
- Gabarito e feedback: correta: b. Acerto: "Isso. 150 × 2 = 300 tarefas, e Filter e Paths só existem em planos pagos." Erro: "Filter e Paths não gastam tarefa, mas não existem no Free, que também tem só 100 tarefas. Refaça a conta: leads aprovados × tarefas por lead."

> » IA: BLOCO RISE 360 - CHECKLIST. Critérios do Projeto Final; itens observáveis. Não publicar esta linha.

BLOCO RISE 360
CHECKLIST

- Título visível: Como saber que terminou
- Configuração: itens marcáveis.
- Conteúdo visível:
  - O Zap se chama "[MKT] Novo lead no formulário → planilha + aviso" e tem nota com função, dono e local da ficha.
  - A ficha de operação está preenchida em todas as linhas, incluindo as quatro de LGPD.
  - Os quatro testes da bateria deram exatamente o resultado esperado.
  - A planilha não tem lead duplicado nem lead sem consentimento.
  - Anotei as tarefas por lead, medidas no Task usage, e a estimativa mensal com o plano necessário.
  - O Zap está desligado, ou a data de fim do teste está anotada na ficha.

> » IA: ▲▲▲ FIM DA LIÇÃO - "Projeto Final - Automação pronta para outra pessoa operar" - encerrar esta lição aqui. Não publicar este marcador. ▲▲▲

---

# A Parte dos Dez - Hábitos de Quem Automatiza sem Sustos

> » IA: BLOCO RISE 360 - LIST. Publicar fora das lições marcadas, em seção final; preservar verbatim. Não publicar esta linha.

BLOCO RISE 360
LIST

- Título visível: A Parte dos Dez — Hábitos de quem automatiza sem sustos
- Configuração: lista numerada.
- Conteúdo visível:
  1. Teste com dado fictício: o domínio example.com não entrega e-mail a ninguém.
  2. Teste em destino de teste: o teste de ação faz a ação de verdade.
  3. Dê nome que se explica: "[Área] Gatilho → Resultado" economiza uma reunião.
  4. Escreva a nota do Zap: quem herdar agradece.
  5. Nomeie as versões ao publicar: fica fácil voltar a uma que funcionava.
  6. Busque antes de criar: "encontrar ou criar" acaba com a duplicidade.
  7. Desconfie de Zap que escreve onde lê: atualizar a linha que dispara o Zap cria um laço que gasta tarefas sem parar.
  8. Olhe o Zap history toda semana: Zap com quase só erros por sete dias é desligado sozinho.
  9. Nunca cole senha ou chave em campo de texto: use a conexão do app.
  10. Desligue em vez de apagar: Zap desligado guarda a configuração e as versões.

# Conseguiu! E agora?

> » IA: BLOCO RISE 360 - TEXT. Publicar fora das lições marcadas, como encerramento; preservar verbatim. Não publicar esta linha.

BLOCO RISE 360
TEXT

- Título visível: Conseguiu! E agora?
- Configuração: dois parágrafos.
- Conteúdo visível:

Você montou uma automação de verdade, ensinou o Zap a decidir, quebrou de propósito, recuperou sem duplicar nada e deixou tudo documentado. Isso é mais do que muita automação em produção tem por aí.

Para continuar, escolha um processo repetitivo do seu trabalho, mapeie gatilho, decisões, ações e dono, e repita o ciclo com dado fictício antes de ligar para valer. Se o volume crescer muito ou os dados precisarem ficar no seu próprio servidor, o próximo passo natural é o n8n.

---

# Orientações gerais de produção no Rise 360

- Manter exatamente cinco lições (Oficinas 1–4 e Projeto Final), na ordem deste roteiro; A Parte dos Dez e "Conseguiu! E agora?" ficam numa seção final, fora das lições marcadas.
- Usar os títulos internos como títulos de bloco, não como novas lições.
- Remover da publicação marcadores, fichas de produção, análise inicial e linhas iniciadas por "» IA:".
- Não adicionar conteúdo ou mídia não previstos: sem imagens, vídeos, áudio ou downloads.
- Preservar breadcrumbs, nomes de interface em inglês (Create a Zap, Trigger, Action, Test trigger, Test step, Publish, Edit Zap, Filter, Formatter, Paths, Fallback, Delay For, Zap history, Play 1, Replay, Task usage) e valores a digitar.
- Preservar a marcação "(conferir o nome na tela)" até a validação dos rótulos.
- Configurar Knowledge Checks como formativos e permitir novas tentativas.
- Manter contraste, hierarquia correta de títulos e nomes descritivos para controles.
- Não comunicar informação apenas por cor; os status aparecem sempre escritos.
- Testar todos os passos em computador; conferir a leitura em celular.
- Conferir ortografia, consistência, gabaritos, feedbacks e acessibilidade.

# Pendências de validação

1. Rótulos marcados "(conferir o nome na tela)": botão de cadastro, gatilho do Zapier Forms, tipos de campo do formulário, Create Spreadsheet Row, Send Email do Gmail, transformação Titlecase, opções de Format Phone Number, Lookup Spreadsheet Row e opção de criar quando não encontrar, campo Zap Data Was Found, área de notas e campo de nome de versão.
2. Executar a Oficina 4 de ponta a ponta para confirmar que "secretaria" no To gera status Errored no passo Gmail.
3. Confirmar se o gatilho do Zapier Forms é instantâneo ou por consulta, para ajustar os tempos de espera citados.
4. Preços, planos e condições do teste de 14 dias foram consultados em 18/11/2026; revalidar após as mudanças de cobrança de 01/12/2026.
5. Duração: 103 minutos, 13 acima do alvo de 60–90, mantidos por decisão de 02/12/2026; declarar essa duração na plataforma.
