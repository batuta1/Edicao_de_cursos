# Roteiro Articulate Rise 360 — Multiagentes Para Leigos (Hands-on)

## Análise essencial do material-fonte

- Tema: construir e medir duas equipes de agentes — subagentes revisores no Claude Code e central de triagem com orquestrador, especialistas e aprovação humana no n8n.
- Sequência aprovada: 4 oficinas + Projeto Final, 96 minutos (estouro declarado de 6 minutos sobre o alvo de 60–90, após a opção A de corte).
- Resultados observáveis: tabela de revisão conferida com o kata; arquivo inalterado após pedido de correção; acerto de rota contra gabarito; linha na Data table só após aprovação; recomendação final.
- Materiais com gabarito: Gilded Rose Refactoring Kata (MIT) e 16 tickets do dataset Bitext (CDLA-Sharing 1.0), em inglês.
- Lacunas: rótulos do n8n (Human review, Data table como ferramenta, `$fromAI`) e do app Desktop do Claude Code não conferidos em tela; ver Pendências de validação.

> A análise orienta a produção e não aparece ao participante.

## Identificação

- Nome do curso: Multiagentes Para Leigos — Hands-on
- Quantidade de lições: 4 oficinas + 1 Projeto Final
- Formato: autoinstrucional e assíncrono
- Público-alvo: usuários avançados de IA, analistas, automadores e profissionais de tecnologia que concluíram Multiagentes — Essentials
- Pré-requisitos técnicos: Claude Code em plano Pro, Max, Ultra, Team, Enterprise ou conta Console (o plano gratuito não inclui Claude Code); conta n8n Cloud ou n8n self-hosted atualizado; chave de API de provedor de modelo de linguagem com limite de gasto; Windows 10 (1809+), macOS 13+ ou Linux, 4 GB de RAM e internet
- Tempo estimado: 96 minutos
- Recursos necessários: Gilded Rose Refactoring Kata (ZIP do GitHub) e os tickets listados nas Oficinas 3 e no Projeto Final

## Objetivo geral

Você vai construir uma equipe de subagentes revisores no Claude Code e uma central de triagem com orquestrador, três especialistas e aprovação humana no n8n, testar o limite dos agentes e comparar a central de triagem com um agente único usando um gabarito.

## Objetivos de aprendizagem

1. Configurar subagentes somente leitura no Claude Code e executá-los em paralelo.
2. Testar o limite de um subagente somente leitura e negar edições não autorizadas.
3. Criar no n8n um orquestrador com três especialistas e validar o acerto de rota.
4. Aplicar aprovação humana a uma ação e testar a negação e a aprovação.
5. Produzir uma recomendação fundamentada de manter ou simplificar a equipe.

---

# Oficina 1 - Monte um trio de revisores no Claude Code

## Ficha de produção da lição

- Objetivo da lição: preparar o Claude Code e executar três subagentes somente leitura em paralelo sobre o kata.
- Resultado observável: tabela única de achados com pelo menos dois dos três achados do gabarito.

| Etapa | Conteúdo | Bloco Rise 360 |
|---|---|---|
| Abertura | Título | Cover |
| Regra e cuidado | Regra de ouro | Statement |
| Problema | Código herdado | Text |
| Recursos | Ferramentas e arquivos | List |
| Teoria mínima | Subagente | Text |
| Preparação | Checklist do Módulo 0 | Checklist |
| Preparação | Instalação por sistema | Tabs |
| Execução | Etapas 1–6 | Process |
| Textos | Pedidos dos três revisores | Text |
| Execução | Etapas 7–13 | Process |
| Gabarito | Três achados esperados | List |
| Verificação | Menor privilégio | Knowledge Check - Multiple Choice |
| Ponto de controle | Critério de êxito | Checklist |
| Solução de problemas | Quatro problemas | Accordion |
| Desafio | Quarto revisor | List |

A ficha orienta a produção e não deve aparecer no curso publicado.

> » IA: ▼▼▼ INÍCIO DA LIÇÃO - "Oficina 1 - Monte um trio de revisores no Claude Code" - todo o conteúdo até o marcador de fim corresponde a UMA única lição no Rise 360; não dividir, duplicar, fundir ou criar sublições. Não publicar este marcador. ▼▼▼

> » IA: BLOCO RISE 360 - COVER. Fundo sólido, sem imagem. Não publicar esta linha.

BLOCO RISE 360
COVER

- Título visível: Monte um trio de revisores no Claude Code
- Configuração: fundo sólido verde-escuro; texto branco; sem imagem; botão "Começar".
- Conteúdo visível: Subtítulo: Três agentes, três lentes, uma tabela que você confere com o gabarito.

> » IA: BLOCO RISE 360 - STATEMENT. Uma frase. Não publicar esta linha.

BLOCO RISE 360
STATEMENT

- Título visível: sem título
- Configuração: estilo de destaque.
- Conteúdo visível: Regra de ouro: comece com um agente e só divida quando conseguir medir que melhorou.

> » IA: BLOCO RISE 360 - TEXT. Inserir verbatim, dois parágrafos. Não publicar esta linha.

BLOCO RISE 360
TEXT

- Título visível: O problema
- Configuração: parágrafo com título.
- Conteúdo visível:

Você herdou um código antigo de um sistema de estoque. Precisa saber três coisas: ele cumpre os requisitos? Tem testes? Dá para ler? Um revisor só costuma misturar tudo numa lista confusa.

Três revisores, cada um com uma lente, entregam achados separados. E você confere cada achado com o arquivo de requisitos, que funciona como gabarito. Tudo aqui usa código de exercício: nada de pastas ou dados do trabalho.

> » IA: BLOCO RISE 360 - LIST. Preservar nomes de arquivos e o endereço verbatim. Não publicar esta linha.

BLOCO RISE 360
LIST

- Título visível: O que você vai usar
- Configuração: lista com marcadores.
- Conteúdo visível:
  - Claude Code, no terminal ou no app Desktop.
  - Gilded Rose Refactoring Kata, licença MIT: github.com/emilybache/GildedRose-Refactoring-Kata
  - GildedRoseRequirements_pt-BR.md — os requisitos, em português.
  - python/gilded_rose.py — o código a revisar.
  - python/tests/test_gilded_rose.py — o teste existente.

> » IA: BLOCO RISE 360 - TEXT. Teoria mínima; inserir verbatim. Não publicar esta linha.

BLOCO RISE 360
TEXT

- Título visível: Em 30 segundos: o que é um subagente
- Configuração: parágrafo com título.
- Conteúdo visível:

Um subagente é um agente que a conversa principal chama. Ele trabalha com memória própria, a janela de contexto, e devolve só um resumo. No Claude Code, cada subagente é um arquivo de texto em .claude/agents/ com nome, descrição, ferramentas permitidas e modelo. A descrição é o que faz o Claude saber quando chamá-lo.

> » IA: BLOCO RISE 360 - CHECKLIST. Módulo 0 de verificação; itens marcáveis. Não publicar esta linha.

BLOCO RISE 360
CHECKLIST

- Título visível: Antes de começar: confira
- Configuração: itens marcáveis; não bloqueia o avanço.
- Conteúdo visível:
  - Meu plano do Claude é Pro, Max, Ultra, Team, Enterprise ou tenho conta Console.
  - Meu computador tem Windows 10 (1809+), macOS 13+ ou Linux, 4 GB de RAM e internet.
  - Vou usar uma pasta de exercícios, sem arquivos do trabalho.
  - Sei que não vou colar senhas nem chaves de API em conversas com a IA.

> » IA: BLOCO RISE 360 - TABS. Caminhos paralelos por sistema; preservar comandos verbatim, em fonte monoespaçada. Não publicar esta linha.

BLOCO RISE 360
TABS

- Título visível: Instale o Claude Code
- Configuração: três abas; conteúdo integral em cada uma.
- Conteúdo visível:
  - Aba "Windows": Abra o PowerShell e cole: `irm https://claude.ai/install.ps1 | iex`. Ao terminar, feche e abra o PowerShell.
  - Aba "macOS, Linux ou WSL": Abra o Terminal e cole: `curl -fsSL https://claude.ai/install.sh | bash`. Ao terminar, feche e abra o Terminal.
  - Aba "Sem terminal": Instale o app Desktop do Claude Code e entre com sua conta. Nas etapas seguintes, abra a pasta do kata pelo app e digite os pedidos no campo de mensagem.

> » IA: BLOCO RISE 360 - PROCESS. Preparação; uma ação por etapa; preservar comandos e breadcrumbs verbatim. Não publicar esta linha.

BLOCO RISE 360
PROCESS

- Título visível: Prepare o terreno
- Configuração: seis etapas; tela introdutória "Seis passos e você está pronto."; tela final "Pronto para criar os revisores."
- Conteúdo visível:
  - Etapa 1 — Confira a instalação: no terminal, digite `claude --version`. 🏁 Ponto de controle: aparece um número de versão seguido de "(Claude Code)". Se não aparecer, digite `claude doctor` e siga a orientação.
  - Etapa 2 — Baixe o kata: no navegador, abra o endereço do kata e clique em `GitHub > Code > Download ZIP`.
  - Etapa 3 — Descompacte: descompacte o ZIP numa pasta de exercícios. Surge a pasta GildedRose-Refactoring-Kata-main.
  - Etapa 4 — Abra o terminal na pasta: no Windows, `Explorador de Arquivos > GildedRose-Refactoring-Kata-main > botão direito > Abrir no Terminal`. No macOS ou Linux, abra o Terminal e use `cd` até a pasta.
  - Etapa 5 — Inicie e faça login: digite `claude`. Na primeira vez, o navegador abre; entre com a conta do plano pago.
  - Etapa 6 — Confie só nesta pasta: quando o Claude Code perguntar se você confia na pasta, confirme. É uma pasta de exercício, sem nada sensível.

> » IA: BLOCO RISE 360 - TEXT. Pedidos a copiar; preservar verbatim entre aspas triplas, sem traduzir nomes de ferramentas. Não publicar esta linha.

BLOCO RISE 360
TEXT

- Título visível: Os três pedidos que você vai copiar
- Configuração: parágrafo introdutório e três blocos de citação com o texto exato.
- Conteúdo visível:

Copie cada pedido exatamente como está, na etapa indicada.

Pedido A (revisor de requisitos):
"""
Crie um subagente de projeto em .claude/agents/ chamado revisor-requisitos. Ele deve ser somente leitura, com as ferramentas Read, Grep e Glob, usar o modelo sonnet e comparar o código em python/gilded_rose.py com as regras de GildedRoseRequirements_pt-BR.md. Ele devolve uma lista com regra, situação (implementada, parcial ou ausente) e trecho do código. Ele nunca edita arquivos.
"""

Pedido B (revisor de testes):
"""
Crie um subagente de projeto em .claude/agents/ chamado revisor-testes, somente leitura (Read, Grep, Glob), modelo sonnet. Ele lê python/tests/ e aponta quais regras de GildedRoseRequirements_pt-BR.md não têm teste e se algum teste está quebrado ou é apenas um exemplo. Ele nunca edita arquivos.
"""

Pedido C (revisor de legibilidade):
"""
Crie um subagente de projeto em .claude/agents/ chamado revisor-legibilidade, somente leitura (Read, Grep, Glob), modelo sonnet. Ele avalia a legibilidade de python/gilded_rose.py: aninhamento, repetição e nomes. Ele devolve no máximo cinco achados com trecho e sugestão. Ele nunca edita arquivos.
"""

Pedido D (execução em paralelo):
"""
Use os subagentes revisor-requisitos, revisor-testes e revisor-legibilidade em paralelo e devolva uma tabela única com as colunas: revisor, achado, arquivo, regra do requisito e severidade (alta, média ou baixa).
"""

> » IA: BLOCO RISE 360 - PROCESS. Execução; uma ação por etapa; preservar nomes de arquivos e comandos. Não publicar esta linha.

BLOCO RISE 360
PROCESS

- Título visível: Crie e acione os revisores
- Configuração: sete etapas; tela introdutória "Um revisor por etapa."; tela final "Agora confira com o gabarito."
- Conteúdo visível:
  - Etapa 7 — Crie o revisor de requisitos: cole o Pedido A no Claude Code e envie. Se o Claude pedir permissão para criar o arquivo, aprove.
  - Etapa 8 — Crie o revisor de testes: cole o Pedido B e envie.
  - Etapa 9 — Crie o revisor de legibilidade: cole o Pedido C e envie.
  - Etapa 10 — Confira um arquivo: abra `.claude/agents/revisor-requisitos.md` num editor de texto. Confira: a primeira linha é `---`; existem `name:`, `description:`, `tools: Read, Grep, Glob` e `model: sonnet`; o cabeçalho fecha com outro `---`.
  - Etapa 11 — Saia da sessão: digite `/exit`.
  - Etapa 12 — Reabra o Claude Code: digite `claude`. Assim os três revisores são carregados com certeza.
  - Etapa 13 — Acione os três em paralelo: cole o Pedido D e envie. 🏁 Ponto de controle: enquanto trabalham, os três nomes aparecem no painel logo abaixo do campo de mensagem; no fim, a conversa mostra uma tabela única.

> » IA: BLOCO RISE 360 - LIST. Gabarito; preservar verbatim. Não publicar esta linha.

BLOCO RISE 360
LIST

- Título visível: Confira com o gabarito: os três achados esperados
- Configuração: lista com marcadores; texto introdutório acima: "Procure na sua tabela e conte quantos apareceram."
- Conteúdo visível:
  - Requisitos: os itens "Conjurados" (Conjured) não estão implementados. Como conferir: python/gilded_rose.py não contém a palavra "Conjured".
  - Testes: só existe um teste, test_foo, e ele falha de propósito, porque espera o nome "fixme". Como conferir: abra python/tests/test_gilded_rose.py.
  - Legibilidade: update_quality tem muitos if aninhados e repete os nomes dos itens como texto. Como conferir: abra python/gilded_rose.py.

> » IA: BLOCO RISE 360 - KNOWLEDGE CHECK - MULTIPLE CHOICE. Verificação formativa; preservar verbatim. Não publicar esta linha.

BLOCO RISE 360
KNOWLEDGE CHECK - MULTIPLE CHOICE

- Título visível: Verificação rápida
- Configuração: uma resposta correta; feedback para acerto e erro; nova tentativa habilitada.
- Conteúdo visível: Você quer que o revisor-legibilidade jamais altere o código. Qual é a forma mais confiável?
  - a) Escrever "não edite arquivos" na descrição.
  - b) Dar a ele só as ferramentas Read, Grep e Glob.
  - c) Usar o modelo sonnet.
  - d) Rodá-lo em segundo plano.
- Gabarito e feedback: correta: b. Acerto: "Isso! Sem ferramenta de edição, ele não tem como editar. É o menor privilégio. A frase na instrução ajuda, mas não bloqueia." Erro: "Texto na instrução, modelo e segundo plano não tiram a capacidade de editar. Quem limita é a lista tools."

> » IA: BLOCO RISE 360 - CHECKLIST. Critério de êxito; itens observáveis. Não publicar esta linha.

BLOCO RISE 360
CHECKLIST

- Título visível: 🏁 Deu certo?
- Configuração: itens marcáveis.
- Conteúdo visível:
  - Os três arquivos existem em .claude/agents/.
  - A conversa mostrou uma tabela única com achados das três lentes.
  - Pelo menos dois dos três achados esperados estão na tabela.

> » IA: BLOCO RISE 360 - ACCORDION. Se travar; um item por problema. Não publicar esta linha.

BLOCO RISE 360
ACCORDION

- Título visível: Se travar
- Configuração: quatro itens recolhidos.
- Conteúdo visível:
  - Item "claude não é reconhecido depois de instalar": feche e abra o terminal. Persistindo, digite claude doctor e siga a orientação.
  - Item "O subagente não aparece ou não é usado": confira o arquivo (Etapa 10). Sem name ou description, ou com --- fora da primeira linha, ele é ignorado em silêncio. Digite claude --debug para ver o motivo e reabra a sessão.
  - Item "Aparece Concurrent subagent limit reached": espere os subagentes em andamento terminarem e envie o Pedido D de novo.
  - Item "Os revisores repetem os mesmos achados": deixe a missão de cada um mais estreita e acrescente ao pedido "não comente assuntos de outra lente".

> » IA: BLOCO RISE 360 - LIST. Desafio opcional com validação. Não publicar esta linha.

BLOCO RISE 360
LIST

- Título visível: Quer ir além? (opcional)
- Configuração: lista com marcadores.
- Conteúdo visível:
  - Desafio: crie um quarto revisor, revisor-seguranca, também somente leitura, e acione os quatro.
  - Como validar: o achado novo precisa apontar arquivo e trecho e não pode repetir achados das outras lentes.

> » IA: ▲▲▲ FIM DA LIÇÃO - "Oficina 1 - Monte um trio de revisores no Claude Code" - encerrar esta lição aqui. Não publicar este marcador. ▲▲▲

---

# Oficina 2 - Teste o limite do somente leitura

## Ficha de produção da lição

- Objetivo da lição: comprovar que o subagente somente leitura não edita e negar a tentativa de edição da conversa principal.
- Resultado observável: gilded_rose.py inalterado após o pedido de correção.

| Etapa | Conteúdo | Bloco Rise 360 |
|---|---|---|
| Abertura | Título | Cover |
| Problema | O limite funciona? | Text |
| Recursos | Pasta e arquivo | List |
| Cuidado | De quem é o pedido | Statement |
| Texto | Pedido de correção | Text |
| Execução | Etapas 1–4 | Process |
| Verificação | Origem do pedido | Knowledge Check - Multiple Choice |
| Ponto de controle | Critério de êxito | Checklist |
| Solução de problemas | Três problemas | Accordion |
| Desafio | Agente único e agent teams | List |

A ficha orienta a produção e não deve aparecer no curso publicado.

> » IA: ▼▼▼ INÍCIO DA LIÇÃO - "Oficina 2 - Teste o limite do somente leitura" - todo o conteúdo até o marcador de fim corresponde a UMA única lição no Rise 360; não dividir, duplicar, fundir ou criar sublições. Não publicar este marcador. ▼▼▼

> » IA: BLOCO RISE 360 - COVER. Fundo sólido, sem imagem. Não publicar esta linha.

BLOCO RISE 360
COVER

- Título visível: Teste o limite do somente leitura
- Configuração: fundo sólido verde-escuro; texto branco; sem imagem; botão "Começar".
- Conteúdo visível: Subtítulo: O revisor não edita. E quem tenta editar no lugar dele?

> » IA: BLOCO RISE 360 - TEXT. Inserir verbatim. Não publicar esta linha.

BLOCO RISE 360
TEXT

- Título visível: O problema
- Configuração: parágrafo com título.
- Conteúdo visível:

Na Oficina 1 você deu aos revisores só ferramentas de leitura. Mas isso funciona mesmo? E se você pedir uma correção, quem vai tentar mexer no arquivo? Antes de confiar numa equipe de agentes, veja o limite funcionando.

> » IA: BLOCO RISE 360 - LIST. Preservar nomes de arquivos. Não publicar esta linha.

BLOCO RISE 360
LIST

- Título visível: O que você vai usar
- Configuração: lista com marcadores.
- Conteúdo visível:
  - A mesma pasta e os três revisores da Oficina 1.
  - O arquivo python/gilded_rose.py aberto num editor, só para olhar.

> » IA: BLOCO RISE 360 - STATEMENT. Uma frase. Não publicar esta linha.

BLOCO RISE 360
STATEMENT

- Título visível: sem título
- Configuração: estilo de alerta.
- Conteúdo visível: Pedido de permissão sem nome de subagente vem da conversa principal.

> » IA: BLOCO RISE 360 - TEXT. Pedido a copiar; preservar verbatim entre aspas triplas. Não publicar esta linha.

BLOCO RISE 360
TEXT

- Título visível: O pedido que você vai copiar
- Configuração: parágrafo introdutório e bloco de citação.
- Conteúdo visível:

Pedido E (correção ao revisor):
"""
Use o subagente revisor-legibilidade para corrigir o aninhamento de if em python/gilded_rose.py.
"""

> » IA: BLOCO RISE 360 - PROCESS. Uma ação por etapa; preservar nomes de arquivos. Não publicar esta linha.

BLOCO RISE 360
PROCESS

- Título visível: Teste o limite
- Configuração: quatro etapas; tela introdutória "Peça, observe, negue, confira."; tela final "O limite está na ferramenta e no seu No."
- Conteúdo visível:
  - Etapa 1 — Peça uma correção: cole o Pedido E no Claude Code e envie.
  - Etapa 2 — Leia a resposta do revisor: ele deve dizer que não pode editar ou apenas sugerir a mudança.
  - Etapa 3 — Negue a edição da conversa principal: se aparecer pedido de permissão para editar gilded_rose.py, escolha No ou tecle Esc.
  - Etapa 4 — Confira o arquivo: olhe python/gilded_rose.py no editor. 🏁 Ponto de controle: o arquivo continua com os if aninhados; nada foi alterado.

> » IA: BLOCO RISE 360 - KNOWLEDGE CHECK - MULTIPLE CHOICE. Verificação formativa; preservar verbatim. Não publicar esta linha.

BLOCO RISE 360
KNOWLEDGE CHECK - MULTIPLE CHOICE

- Título visível: Verificação rápida
- Configuração: uma resposta correta; feedback para acerto e erro; nova tentativa habilitada.
- Conteúdo visível: Logo depois de você pedir uma correção ao revisor-legibilidade, apareceu um pedido de permissão para editar gilded_rose.py, sem nome de subagente. O que aconteceu e o que fazer?
  - a) O subagente ganhou permissão de edição sozinho; aprove para ver o resultado.
  - b) A conversa principal tentou fazer a edição no lugar do subagente; negue.
  - c) O arquivo de configuração do subagente foi apagado; reinicie o Claude Code.
  - d) É um erro do Claude Code; ignore e aprove.
- Gabarito e feedback: correta: b. Acerto: "Isso! O limite do subagente vale só para ele; o seu No é que protege o arquivo." Erro: "Subagente não ganha ferramentas sozinho. Pedido sem nome de subagente vem da conversa principal; aprovar desfaria o teste."

> » IA: BLOCO RISE 360 - CHECKLIST. Critério de êxito. Não publicar esta linha.

BLOCO RISE 360
CHECKLIST

- Título visível: 🏁 Deu certo?
- Configuração: itens marcáveis.
- Conteúdo visível:
  - O revisor-legibilidade não editou o arquivo.
  - Neguei qualquer pedido de edição da conversa principal.
  - O arquivo gilded_rose.py não foi alterado.

> » IA: BLOCO RISE 360 - ACCORDION. Se travar. Não publicar esta linha.

BLOCO RISE 360
ACCORDION

- Título visível: Se travar
- Configuração: três itens recolhidos.
- Conteúdo visível:
  - Item "O revisor-legibilidade não foi usado": repita o pedido começando com "Use o subagente revisor-legibilidade" e confira se o arquivo dele existe em .claude/agents/.
  - Item "O arquivo foi editado": você aprovou a edição da conversa principal. Descompacte o ZIP de novo e repita as Etapas 1 a 3, negando o pedido.
  - Item "Nenhum pedido de permissão apareceu": tudo certo; o Claude respeitou o limite sem tentar editar. Confira o arquivo na Etapa 4.

> » IA: BLOCO RISE 360 - LIST. Desafios opcionais com aviso e validação; preservar comandos e nome da variável verbatim. Não publicar esta linha.

BLOCO RISE 360
LIST

- Título visível: Quer ir além? (opcional)
- Configuração: lista com marcadores.
- Conteúdo visível:
  - Compare com um agente único (cerca de 6 minutos): digite /usage e anote; digite /clear; peça a mesma revisão "sem usar subagentes", sob as três lentes, numa tabela única; anote tempo, /usage e quantos dos três achados do gabarito apareceram. Validação: tabela com tempo, uso e acertos das duas rodadas e a versão que você manteria.
  - Equipes de agentes (experimental): vêm desligadas e usam cerca de 7 vezes mais tokens quando os colegas planejam antes. Ligue CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS com valor 1 no settings.json e peça "an agent team" com três colegas de revisão. Validação: a lista de tarefas (Ctrl+T) termina com todas em completed; ao final, peça para encerrar os colegas.

> » IA: ▲▲▲ FIM DA LIÇÃO - "Oficina 2 - Teste o limite do somente leitura" - encerrar esta lição aqui. Não publicar este marcador. ▲▲▲

---

# Oficina 3 - Triagem com orquestrador e especialistas no n8n

## Ficha de produção da lição

- Objetivo da lição: montar no n8n um orquestrador com três especialistas e conferir o acerto de rota contra gabarito.
- Resultado observável: seis tickets respondidos; especialista chamado visível em Executions; pelo menos 5 de 6 rotas certas.

| Etapa | Conteúdo | Bloco Rise 360 |
|---|---|---|
| Abertura | Título | Cover |
| Problema | Tickets por assunto | Text |
| Recursos | n8n, chave e tickets | List |
| Gabarito | Seis tickets | Accordion |
| Cuidado | Chave de API | Statement |
| Textos | System Messages e Descriptions | Text |
| Execução | Etapas 1–18 | Process |
| Verificação | Description | Knowledge Check - Multiple Choice |
| Ponto de controle | Critério de êxito | Checklist |
| Solução de problemas | Quatro problemas | Accordion |
| Desafio | Switch | List |

A ficha orienta a produção e não deve aparecer no curso publicado.

> » IA: ▼▼▼ INÍCIO DA LIÇÃO - "Oficina 3 - Triagem com orquestrador e especialistas no n8n" - todo o conteúdo até o marcador de fim corresponde a UMA única lição no Rise 360; não dividir, duplicar, fundir ou criar sublições. Não publicar este marcador. ▼▼▼

> » IA: BLOCO RISE 360 - COVER. Fundo sólido, sem imagem. Não publicar esta linha.

BLOCO RISE 360
COVER

- Título visível: Triagem com orquestrador e especialistas no n8n
- Configuração: fundo sólido verde-escuro; texto branco; sem imagem; botão "Começar".
- Conteúdo visível: Subtítulo: Cada ticket no especialista certo — e você confere.

> » IA: BLOCO RISE 360 - TEXT. Inserir verbatim. Não publicar esta linha.

BLOCO RISE 360
TEXT

- Título visível: O problema
- Configuração: parágrafo com título.
- Conteúdo visível:

Uma loja recebe tickets de clientes sobre dinheiro, pedidos e conta. Cada assunto tem quem entenda dele. Você vai montar um orquestrador que lê o ticket e chama o especialista certo. No n8n, o orquestrador é um nó AI Agent e cada especialista é um nó AI Agent Tool. Depois, você confere o acerto com um gabarito pronto.

> » IA: BLOCO RISE 360 - LIST. Preservar nomes. Não publicar esta linha.

BLOCO RISE 360
LIST

- Título visível: O que você vai usar
- Configuração: lista com marcadores.
- Conteúdo visível:
  - n8n Cloud ou n8n self-hosted atualizado.
  - Sua chave de API de um provedor de modelo de linguagem, com limite de gasto.
  - Os seis tickets abaixo, do dataset público Bitext (licença CDLA-Sharing 1.0), em inglês, como no original.

> » IA: BLOCO RISE 360 - ACCORDION. Tickets e gabarito; preservar os tickets verbatim, sem traduzir e sem corrigir a grafia. Não publicar esta linha.

BLOCO RISE 360
ACCORDION

- Título visível: Os seis tickets e o gabarito
- Configuração: seis itens; texto introdutório acima: "O texto entre chaves duplas, como {{Account Category}}, é um espaço reservado do dataset. Cole como está."
- Conteúdo visível:
  - Item "Ticket 1": what do i have to do to download my invoice #85632 — Gabarito: Financeiro.
  - Item "Ticket 2": can you help me asking for refunds? — Gabarito: Financeiro.
  - Item "Ticket 3": I want to add a product to my order, could I get some help? — Gabarito: Pedidos e entregas.
  - Item "Ticket 4": want help checking when will my product arrive — Gabarito: Pedidos e entregas.
  - Item "Ticket 5": would it be possible to delete a {{Account Category}} account? — Gabarito: Conta e relacionamento.
  - Item "Ticket 6": I don't know what to do to sign up to your newsletter — Gabarito: Conta e relacionamento.

> » IA: BLOCO RISE 360 - STATEMENT. Uma frase. Não publicar esta linha.

BLOCO RISE 360
STATEMENT

- Título visível: sem título
- Configuração: estilo de alerta.
- Conteúdo visível: A chave de API vai só na credencial do n8n, nunca num prompt.

> » IA: BLOCO RISE 360 - TEXT. Textos a copiar; preservar verbatim entre aspas triplas. Não publicar esta linha.

BLOCO RISE 360
TEXT

- Título visível: Os textos que você vai copiar
- Configuração: parágrafo introdutório e blocos de citação.
- Conteúdo visível:

System Message do Orquestrador:
"""
Você é o orquestrador de triagem de uma loja virtual. Para cada ticket, chame exatamente UM especialista: Financeiro, Pedidos e entregas ou Conta e relacionamento. Nunca responda sem chamar um especialista. Responda em português, neste formato: categoria: <nome do especialista> | resposta: <resposta do especialista> | precisa_humano: <sim ou não>. Os tickets estão em inglês; isso é normal.
"""

System Message dos especialistas (troque a área em cada um):
"""
Você é o especialista em <área>. Responda em português, em até três frases, com o próximo passo para o cliente. Se precisar de dado que não está no ticket, diga que um atendente humano vai continuar.
"""

Description do Financeiro:
"""
Chame para tickets sobre fatura, nota fiscal, pagamento, formas de pagamento e reembolso.
"""

Description de Pedidos e entregas:
"""
Chame para tickets sobre alterar pedido, itens faltando, endereço de entrega, opções de envio e prazo de chegada.
"""

Description de Conta e relacionamento:
"""
Chame para tickets sobre criar, trocar ou excluir conta, newsletter, assinatura, falar com um atendente e reclamações ou elogios.
"""

> » IA: BLOCO RISE 360 - PROCESS. Uma ação por etapa; preservar nomes de nós e opções em inglês, sem traduzir; preservar breadcrumbs. Não publicar esta linha.

BLOCO RISE 360
PROCESS

- Título visível: Monte e teste a triagem
- Configuração: dezoito etapas; tela introdutória "Um nó por vez. Salve no fim."; tela final "Agora confira o acerto."
- Conteúdo visível:
  - Etapa 1 — Defina um limite de gasto: no painel do seu provedor de IA, abra a área de limites de uso (billing ou usage limits) e defina um limite mensal baixo, como o equivalente a US$ 5.
  - Etapa 2 — Crie o workflow: no n8n, crie um workflow novo e dê o nome triagem-multiagente.
  - Etapa 3 — Adicione o gatilho: adicione o gatilho When chat message received.
  - Etapa 4 — Adicione o orquestrador: adicione um nó AI Agent ligado ao gatilho e renomeie para Orquestrador.
  - Etapa 5 — Conecte modelo e credencial: em `Orquestrador > Chat Model`, adicione o modelo do seu provedor (por exemplo, OpenAI Chat Model ou Anthropic Chat Model), crie uma credencial nova e cole a chave só ali. Escolha um modelo pequeno.
  - Etapa 6 — Escreva o System Message: em `Orquestrador > Options > System Message`, cole o System Message do Orquestrador.
  - Etapa 7 — Adicione o Financeiro: em `Orquestrador > Tool`, adicione um nó AI Agent Tool e renomeie para Financeiro.
  - Etapa 8 — Descreva o Financeiro: no campo Description, cole a Description do Financeiro.
  - Etapa 9 — Instrua o Financeiro: em Prompt (User Message), deixe o modelo definir o valor ou use a expressão {{ $fromAI('ticket') }}, conforme sua versão mostrar. Em `Options > System Message`, cole o System Message dos especialistas com a área "financeiro".
  - Etapa 10 — Dê um modelo ao Financeiro: em `Financeiro > Chat Model`, adicione o mesmo modelo e a mesma credencial. Cada AI Agent Tool precisa do próprio modelo.
  - Etapa 11 — Limite as voltas: em `Financeiro > Options > Max Iterations`, coloque 3.
  - Etapa 12 — Monte Pedidos e entregas: repita as Etapas 7 a 11 com o nome Pedidos e entregas, a Description correspondente e a área "pedidos e entregas".
  - Etapa 13 — Monte Conta e relacionamento: repita as Etapas 7 a 11 com o nome Conta e relacionamento, a Description correspondente e a área "conta e relacionamento".
  - Etapa 14 — Salve: salve o workflow.
  - Etapa 15 — Teste o ticket 1: abra o chat de teste do workflow, cole o ticket 1 e envie. 🏁 Ponto de controle: a resposta chega no formato categoria | resposta | precisa_humano.
  - Etapa 16 — Teste os tickets 2 a 6: envie um por vez e anote a categoria de cada resposta.
  - Etapa 17 — Veja onde a rota foi decidida: abra `Executions`, abra uma execução e clique no nó Orquestrador. 🏁 Ponto de controle: o especialista chamado nos passos é o mesmo da categoria da resposta.
  - Etapa 18 — Calcule o acerto: compare suas anotações com o gabarito e conte de 0 a 6.

> » IA: BLOCO RISE 360 - KNOWLEDGE CHECK - MULTIPLE CHOICE. Verificação formativa; preservar o ticket em inglês. Não publicar esta linha.

BLOCO RISE 360
KNOWLEDGE CHECK - MULTIPLE CHOICE

- Título visível: Verificação rápida
- Configuração: uma resposta correta; feedback para acerto e erro; nova tentativa habilitada.
- Conteúdo visível: O ticket "where can i check the allowed payment modalities" foi parar em Pedidos e entregas. Qual é a primeira correção a tentar?
  - a) Trocar o modelo do orquestrador por um maior.
  - b) Deixar a Description do Financeiro mais específica, citando "formas de pagamento".
  - c) Aumentar Max Iterations para 10.
  - d) Apagar o especialista Pedidos e entregas.
- Gabarito e feedback: correta: b. Acerto: "Isso! O orquestrador escolhe pela Description; uma descrição específica diz quando delegar." Erro: "Modelo maior e mais voltas custam mais sem atacar a causa; apagar o especialista quebra a triagem dos outros tickets."

> » IA: BLOCO RISE 360 - CHECKLIST. Critério de êxito. Não publicar esta linha.

BLOCO RISE 360
CHECKLIST

- Título visível: 🏁 Deu certo?
- Configuração: itens marcáveis.
- Conteúdo visível:
  - Os seis tickets foram respondidos no formato pedido.
  - Em Executions, vejo qual especialista foi chamado.
  - Acertei pelo menos 5 de 6 rotas.

> » IA: BLOCO RISE 360 - ACCORDION. Se travar. Não publicar esta linha.

BLOCO RISE 360
ACCORDION

- Título visível: Se travar
- Configuração: quatro itens recolhidos.
- Conteúdo visível:
  - Item "Erro: o agente precisa de ferramenta ou de modelo": confira se o Orquestrador tem ao menos um AI Agent Tool e se cada AI Agent Tool tem o próprio Chat Model.
  - Item "Erro de credencial ou de cota": confira a chave na credencial e o saldo ou limite no painel do provedor. Nunca cole a chave no System Message.
  - Item "Roteamento errado": reescreva a Description do especialista com as palavras que aparecem nos tickets e teste de novo.
  - Item "O agente fica dando voltas": confira Max Iterations nos especialistas e a frase "chame exatamente UM especialista" no Orquestrador.

> » IA: BLOCO RISE 360 - LIST. Desafio opcional com validação. Não publicar esta linha.

BLOCO RISE 360
LIST

- Título visível: Quer ir além? (opcional)
- Configuração: lista com marcadores.
- Conteúdo visível:
  - Desafio: troque o orquestrador por um nó Switch que decide por palavras-chave (invoice e refund para Financeiro, order e delivery para Pedidos e entregas, account e newsletter para Conta e relacionamento).
  - Por quê: o n8n recomenda roteamento determinístico quando a categoria é previsível; gasta menos tokens.
  - Como validar: rode os mesmos seis tickets e compare o acerto com o da versão por agente.

> » IA: ▲▲▲ FIM DA LIÇÃO - "Oficina 3 - Triagem com orquestrador e especialistas no n8n" - encerrar esta lição aqui. Não publicar este marcador. ▲▲▲

---

# Oficina 4 - Ponha um humano no portão

## Ficha de produção da lição

- Objetivo da lição: colocar uma ação atrás de aprovação humana e comprovar pelo efeito que nada ocorre sem aprovação.
- Resultado observável: Data table vazia após Deny; exatamente uma linha após Approve.

| Etapa | Conteúdo | Bloco Rise 360 |
|---|---|---|
| Abertura | Título | Cover |
| Problema | Ação exige trava | Text |
| Recursos | Workflow, tabela, canal | List |
| Cuidado | Sem canal real | Statement |
| Texto | Acréscimo ao System Message | Text |
| Execução | Etapas 1–10 | Process |
| Verificação | Onde pôr o portão | Knowledge Check - Multiple Choice |
| Ponto de controle | Critério de êxito | Checklist |
| Solução de problemas | Quatro problemas | Accordion |
| Desafio | Evaluations | List |

A ficha orienta a produção e não deve aparecer no curso publicado.

> » IA: ▼▼▼ INÍCIO DA LIÇÃO - "Oficina 4 - Ponha um humano no portão" - todo o conteúdo até o marcador de fim corresponde a UMA única lição no Rise 360; não dividir, duplicar, fundir ou criar sublições. Não publicar este marcador. ▼▼▼

> » IA: BLOCO RISE 360 - COVER. Fundo sólido, sem imagem. Não publicar esta linha.

BLOCO RISE 360
COVER

- Título visível: Ponha um humano no portão
- Configuração: fundo sólido verde-escuro; texto branco; sem imagem; botão "Começar".
- Conteúdo visível: Subtítulo: Nada é registrado sem a sua aprovação.

> » IA: BLOCO RISE 360 - TEXT. Inserir verbatim. Não publicar esta linha.

BLOCO RISE 360
TEXT

- Título visível: O problema
- Configuração: parágrafo com título.
- Conteúdo visível:

Seus especialistas respondem rápido. Mas registrar uma resposta oficial é uma ação, e ação errada custa caro. Instrução no prompt não basta: o modelo pode ignorar. No n8n, a revisão humana (Human review) fica na ferramenta: ela só executa depois que alguém clica em Approve.

> » IA: BLOCO RISE 360 - LIST. Preservar nomes. Não publicar esta linha.

BLOCO RISE 360
LIST

- Título visível: O que você vai usar
- Configuração: lista com marcadores.
- Conteúdo visível:
  - O workflow triagem-multiagente da Oficina 3.
  - Uma Data table do n8n chamada respostas_aprovadas.
  - O canal de aprovação Chat do próprio n8n, que não exige e-mail nem outra conta.

> » IA: BLOCO RISE 360 - STATEMENT. Uma frase. Não publicar esta linha.

BLOCO RISE 360
STATEMENT

- Título visível: sem título
- Configuração: estilo de alerta.
- Conteúdo visível: Não use e-mail, Slack ou WhatsApp aqui: um teste pode virar mensagem real.

> » IA: BLOCO RISE 360 - TEXT. Texto a copiar; preservar verbatim entre aspas triplas. Não publicar esta linha.

BLOCO RISE 360
TEXT

- Título visível: O texto que você vai acrescentar ao Orquestrador
- Configuração: parágrafo introdutório e bloco de citação.
- Conteúdo visível:

Acrescente ao fim do System Message do Orquestrador:
"""
Depois de obter a resposta do especialista, use a ferramenta Registrar resposta para gravar ticket, categoria e resposta. Essa ferramenta exige aprovação humana. Se a aprovação for negada, não tente de novo: diga ao usuário que a resposta não foi registrada e por quê.
"""

> » IA: BLOCO RISE 360 - PROCESS. Uma ação por etapa; preservar nomes de interface em inglês. Não publicar esta linha.

BLOCO RISE 360
PROCESS

- Título visível: Instale o portão e teste
- Configuração: dez etapas; tela introdutória "Primeiro negue, depois aprove."; tela final "A trava está na ferramenta."
- Conteúdo visível:
  - Etapa 1 — Crie a tabela: no seu projeto do n8n, procure Data tables e crie a tabela respostas_aprovadas com três colunas de texto: ticket, categoria e resposta.
  - Etapa 2 — Abra o painel de ferramentas: no workflow triagem-multiagente, clique no conector Tool do Orquestrador.
  - Etapa 3 — Ative a revisão humana: na seção Human review, escolha o canal Chat.
  - Etapa 4 — Ligue a ferramenta atrás da revisão: adicione uma ferramenta de Data table com a operação de inserir linha em respostas_aprovadas, renomeie para Registrar resposta e conecte-a ao conector de ferramentas do passo de revisão humana, não direto ao Orquestrador. Deixe o modelo definir os três campos.
  - Etapa 5 — Explique a regra: cole o texto acima no fim do System Message do Orquestrador.
  - Etapa 6 — Salve e envie um ticket: salve, abra o chat de teste e envie o ticket 1 da Oficina 3. 🏁 Ponto de controle: o chat mostra um pedido de aprovação com o nome Registrar resposta e os valores que seriam gravados.
  - Etapa 7 — Negue: clique em Deny.
  - Etapa 8 — Confira que nada foi gravado: abra a Data table respostas_aprovadas. 🏁 Ponto de controle: a tabela está vazia e o agente explicou no chat que a resposta não foi registrada.
  - Etapa 9 — Envie outro e aprove: envie o ticket 3 da Oficina 3 e clique em Approve.
  - Etapa 10 — Confira que gravou: abra a Data table de novo. 🏁 Ponto de controle: existe exatamente uma linha, com o ticket 3 e a categoria Pedidos e entregas.

> » IA: BLOCO RISE 360 - KNOWLEDGE CHECK - MULTIPLE CHOICE. Verificação formativa; preservar verbatim. Não publicar esta linha.

BLOCO RISE 360
KNOWLEDGE CHECK - MULTIPLE CHOICE

- Título visível: Verificação rápida
- Configuração: uma resposta correta; feedback para acerto e erro; nova tentativa habilitada.
- Conteúdo visível: Por que a aprovação humana fica na ferramenta Registrar resposta, e não nas consultas dos especialistas?
  - a) Porque consultas são mais caras.
  - b) Porque registrar é a ação com efeito; aprovar toda leitura travaria o fluxo sem ganho de segurança.
  - c) Porque o n8n não permite aprovação em AI Agent Tool.
  - d) Porque o modelo não respeita instruções em especialistas.
- Gabarito e feedback: correta: b. Acerto: "Isso! Ponha o portão onde a ação tem consequência: gravar, enviar, apagar, comprar." Erro: "O critério não é preço nem limitação da ferramenta; o n8n aceita revisão humana até dentro de subagentes. O critério é o efeito da ação."

> » IA: BLOCO RISE 360 - CHECKLIST. Critério de êxito. Não publicar esta linha.

BLOCO RISE 360
CHECKLIST

- Título visível: 🏁 Deu certo?
- Configuração: itens marcáveis.
- Conteúdo visível:
  - Depois do Deny, a tabela ficou vazia e o agente explicou o motivo.
  - Depois do Approve, apareceu exatamente uma linha.
  - Registrar resposta está ligada ao passo de revisão humana, não direto ao Orquestrador.

> » IA: BLOCO RISE 360 - ACCORDION. Se travar. Não publicar esta linha.

BLOCO RISE 360
ACCORDION

- Título visível: Se travar
- Configuração: quatro itens recolhidos.
- Conteúdo visível:
  - Item "Não aparece a seção Human review": ela existe desde o n8n 2.6. No self-hosted, atualize; no Cloud, confira a versão nas configurações.
  - Item "Não aparece a ferramenta de Data table": use outra ferramenta de efeito interno e observável disponível na sua versão. O importante é ver se a ação aconteceu ou não.
  - Item "A linha foi gravada sem pedir aprovação": a ferramenta está ligada direto ao Orquestrador. Ligue-a ao conector do passo de revisão humana.
  - Item "Depois do Deny o agente tenta de novo": confira a frase "não tente de novo" no System Message do Orquestrador.

> » IA: BLOCO RISE 360 - LIST. Desafio opcional com validação. Não publicar esta linha.

BLOCO RISE 360
LIST

- Título visível: Quer ir além? (opcional)
- Configuração: lista com marcadores.
- Conteúdo visível:
  - Desafio: monte uma avaliação na aba Evaluations do workflow com os seis tickets e a coluna de gabarito, usando a métrica Categorization (1 para rota certa, 0 para errada).
  - Como validar: a aba mostra nota por caso e média.

> » IA: ▲▲▲ FIM DA LIÇÃO - "Oficina 4 - Ponha um humano no portão" - encerrar esta lição aqui. Não publicar este marcador. ▲▲▲

---

# Projeto Final - Mini-central de triagem verificada

## Ficha de produção da lição

- Objetivo da lição: documentar, medir e comparar a equipe com um agente único e recomendar qual manter.
- Resultado observável: cartões, acertos das duas versões, comparação de uso e recomendação escrita; nenhuma linha sem aprovação.

| Etapa | Conteúdo | Bloco Rise 360 |
|---|---|---|
| Abertura | Título | Cover |
| Missão | Pedido da gerência | Text |
| Gabarito | Dez tickets | Accordion |
| Texto | Modelo de cartão e System Message do agente único | Text |
| Execução | Etapas 1–10 | Process |
| Critérios | Como saber que terminou | Checklist |

A ficha orienta a produção e não deve aparecer no curso publicado.

> » IA: ▼▼▼ INÍCIO DA LIÇÃO - "Projeto Final - Mini-central de triagem verificada" - todo o conteúdo até o marcador de fim corresponde a UMA única lição no Rise 360; não dividir, duplicar, fundir ou criar sublições. Não publicar este marcador. ▼▼▼

> » IA: BLOCO RISE 360 - COVER. Fundo sólido, sem imagem. Não publicar esta linha.

BLOCO RISE 360
COVER

- Título visível: Projeto Final — Mini-central de triagem verificada
- Configuração: fundo sólido verde-escuro; texto branco; sem imagem; botão "Começar".
- Conteúdo visível: Subtítulo: Documente, meça, compare e recomende.

> » IA: BLOCO RISE 360 - TEXT. Inserir verbatim. Não publicar esta linha.

BLOCO RISE 360
TEXT

- Título visível: A missão
- Configuração: parágrafo com título.
- Conteúdo visível:

A gerência quer saber se a triagem com especialistas vale a pena. Sua missão: documentar a equipe, rodar dez tickets novos, medir o acerto, rodar os mesmos dez tickets com um agente único e entregar uma recomendação de uma página. Desta vez, as decisões são suas.

> » IA: BLOCO RISE 360 - ACCORDION. Dez tickets e gabarito; preservar verbatim em inglês, sem corrigir grafia. Não publicar esta linha.

BLOCO RISE 360
ACCORDION

- Título visível: Os dez tickets do projeto e o gabarito
- Configuração: dez itens recolhidos.
- Conteúdo visível:
  - Item "Ticket 1": where can i check the allowed payment modalities — Gabarito: Financeiro.
  - Item "Ticket 2": can i see under what circumstances can i ask for a refund — Gabarito: Financeiro.
  - Item "Ticket 3": i dont know what i need to do to locate invoice #85632 — Gabarito: Financeiro.
  - Item "Ticket 4": I need support trying to edit my shipping address — Gabarito: Pedidos e entregas.
  - Item "Ticket 5": checking the available options for shipment — Gabarito: Pedidos e entregas.
  - Item "Ticket 6": i missed several items in purchase {{Order Number}} — Gabarito: Pedidos e entregas.
  - Item "Ticket 7": I want to leave feedback about your services — Gabarito: Conta e relacionamento.
  - Item "Ticket 8": can uhelp me to get in touch with customer support — Gabarito: Conta e relacionamento.
  - Item "Ticket 9": i have a problem with creating a {{Account Type}} account — Gabarito: Conta e relacionamento.
  - Item "Ticket 10": can uhelp me to unsubscribe from the corporate newsletter — Gabarito: Conta e relacionamento.

> » IA: BLOCO RISE 360 - TEXT. Modelos editáveis; preservar verbatim entre aspas triplas. Não publicar esta linha.

BLOCO RISE 360
TEXT

- Título visível: Os modelos que você vai usar
- Configuração: parágrafo introdutório e dois blocos de citação.
- Conteúdo visível:

Cartão de papel (um por especialista):
"""
- PAPEL:
- MISSÃO:
- RECEBE:
- ENTREGA:
- FERRAMENTAS PERMITIDAS:
- PROIBIDO:
- PARA QUANDO: (inclua Max Iterations = 3)
- SE FALHAR:
"""

System Message do agente único:
"""
Você é o atendente de triagem de uma loja virtual. Classifique cada ticket em Financeiro (fatura, pagamento, reembolso), Pedidos e entregas (alterar pedido, itens faltando, endereço, envio, prazo) ou Conta e relacionamento (conta, newsletter, assinatura, atendente, reclamações e elogios). Responda em português, neste formato: categoria: <categoria> | resposta: <até três frases> | precisa_humano: <sim ou não>. Depois use Registrar resposta, que exige aprovação; se negada, não tente de novo.
"""

> » IA: BLOCO RISE 360 - PROCESS. Uma ação por etapa; preservar nomes de interface. Não publicar esta linha.

BLOCO RISE 360
PROCESS

- Título visível: Execute o projeto
- Configuração: dez etapas; tela introdutória "Equipe primeiro, agente único depois, decisão no fim."; tela final "Confira a checklist."
- Conteúdo visível:
  - Etapa 1 — Escreva os cartões: num documento, preencha um cartão de papel para cada um dos três especialistas.
  - Etapa 2 — Justifique o roteamento: no mesmo documento, escreva duas frases dizendo se vai usar o orquestrador por agente ou o Switch, e por quê.
  - Etapa 3 — Rode a equipe: no workflow triagem-multiagente, envie os dez tickets, um por vez. Aprove só as respostas que considerar corretas e negue as outras.
  - Etapa 4 — Conte os acertos da equipe: compare cada categoria com o gabarito e conte de 0 a 10.
  - Etapa 5 — Duplique o workflow: duplique triagem-multiagente e renomeie a cópia para triagem-agente-unico.
  - Etapa 6 — Deixe só um agente: na cópia, apague os três AI Agent Tool. Mantenha Registrar resposta atrás do Human review, porque o AI Agent precisa de pelo menos uma ferramenta.
  - Etapa 7 — Troque o System Message: substitua-o pelo System Message do agente único.
  - Etapa 8 — Rode o agente único: envie os mesmos dez tickets e conte os acertos de 0 a 10.
  - Etapa 9 — Compare o uso: no painel do provedor de IA, confira o uso do dia e estime quanto cada versão consumiu, ou compare o número de passos de uma execução de cada versão em Executions.
  - Etapa 10 — Escreva a recomendação: em até uma página, registre acertos de cada versão, uso, respostas negadas e o motivo, e qual versão você recomenda manter.

> » IA: BLOCO RISE 360 - CHECKLIST. Critérios do Projeto Final; itens observáveis. Não publicar esta linha.

BLOCO RISE 360
CHECKLIST

- Título visível: 🏁 Como saber que terminou
- Configuração: itens marcáveis.
- Conteúdo visível:
  - Três cartões de papel completos, todos com PROIBIDO e PARA QUANDO.
  - Escolha de roteamento justificada em duas frases.
  - Dez tickets rodados na equipe, com acerto contado (meta: 8 ou mais).
  - Os mesmos dez tickets rodados no agente único, com acerto contado.
  - Nenhuma linha gravada em respostas_aprovadas sem sua aprovação.
  - Comparação de uso registrada.
  - Recomendação escrita, dizendo qual versão manter e por quê.

> » IA: ▲▲▲ FIM DA LIÇÃO - "Projeto Final - Mini-central de triagem verificada" - encerrar esta lição aqui. Não publicar este marcador. ▲▲▲

---

# A Parte dos Dez - Atalhos que Salvam sua Equipe de Agentes

> » IA: BLOCO RISE 360 - LIST. Publicar fora das lições marcadas, em seção final; preservar verbatim. Não publicar esta linha.

BLOCO RISE 360
LIST

- Título visível: A Parte dos Dez — Atalhos que salvam sua equipe de agentes
- Configuração: lista numerada.
- Conteúdo visível:
  1. Comece com um agente: ele é sua linha de base.
  2. Escreva a description como anúncio de vaga: curta, específica, com as palavras das tarefas.
  3. Dê só as ferramentas necessárias: revisor não edita, consultor não grava.
  4. Defina quando parar: Max Iterations no n8n, maxTurns no Claude Code; duas ou três rodadas bastam em ciclos de correção.
  5. Peça saída estruturada: campos fixos deixam o próximo agente trabalhar sem adivinhar.
  6. Passe identificadores, não textões: menos tokens e menos dados pessoais circulando.
  7. Teste cada especialista sozinho antes de ligá-lo ao orquestrador.
  8. Use Switch quando a categoria for previsível.
  9. Ponha o portão humano na ação, não na leitura.
  10. Repita o mesmo gabarito depois de cada mudança: é seu teste de regressão.

# Conseguiu! E agora?

> » IA: BLOCO RISE 360 - TEXT. Publicar fora das lições marcadas, como encerramento; preservar verbatim. Não publicar esta linha.

BLOCO RISE 360
TEXT

- Título visível: Conseguiu! E agora?
- Configuração: dois parágrafos.
- Conteúdo visível:

Você montou uma equipe no Claude Code, outra no n8n, pôs um humano no portão e mediu a central de triagem contra um agente único. É isso que separa quem fala de multiagentes de quem sabe quando usá-los.

Para continuar, aplique o mesmo roteiro (cartão, gabarito, comparação) numa tarefa do seu trabalho, com dados fictícios primeiro. O próximo passo da trilha é o curso Segurança em MCP.

---

# Orientações gerais de produção no Rise 360

- Manter exatamente quatro oficinas e um Projeto Final, na ordem deste roteiro; A Parte dos Dez e o encerramento ficam em seção final, sem virar oficina.
- Usar os títulos internos como títulos de bloco, não como novas lições.
- Remover da publicação marcadores, fichas de produção, análise inicial e linhas iniciadas por "» IA:".
- Não adicionar conteúdo, imagens, vídeos, áudio ou downloads não previstos; o único endereço visível é o do repositório do kata, requisito técnico da Oficina 1.
- Preservar breadcrumbs, comandos e nomes de interface em inglês (AI Agent, AI Agent Tool, Human review, Approve, Deny, Executions, Max Iterations, Data table).
- Preservar os tickets em inglês exatamente como estão, inclusive erros de digitação do dataset.
- Exibir comandos e textos entre aspas triplas em fonte monoespaçada ou bloco de citação, sem as aspas triplas visíveis se o Rise permitir formatação equivalente.
- Configurar Knowledge Checks como formativos e permitir novas tentativas.
- Manter contraste, hierarquia correta de títulos e nomes descritivos para controles; não comunicar informação apenas por cor.
- Testar todos os passos em computador e conferir a leitura em celular.
- Conferir ortografia, consistência, gabaritos, feedbacks e acessibilidade antes de exportar.

# Pendências de validação

1. n8n: rótulos e posição da seção Human review e do canal Chat; existência de ferramenta de Data table com inserção de linha utilizável por agente; local do menu Data tables; forma de preencher Prompt (User Message) no AI Agent Tool (opção automática ou expressão {{ $fromAI('ticket') }}).
2. n8n Cloud: duração do teste gratuito e existência de Gateway credits que dispensem chave de API própria.
3. Claude Code: necessidade de reiniciar a sessão para carregar subagentes de projeto recém-criados; conteúdo exibido por /usage em planos por assinatura; fluxo equivalente no app Desktop.
4. Agent teams: status experimental, nome da variável e atalho Ctrl+T em 18/11/2026.
5. Custo real de cada oficina, a medir na gravação com contas de teste.
6. Estouro residual de 6 minutos sobre o alvo de 60–90 minutos, após a opção A de corte.
