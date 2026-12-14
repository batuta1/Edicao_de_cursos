# 00 — Contornos do curso Claude in Chrome

Documento de partida das duas trilhas (Essentials e Hands-on).

## Origem do pedido

| Campo | Valor |
|---|---|
| Registro no catálogo | `claude-chrome-essentials` (o par Hands On, D12, é produzido na mesma rodada) |
| Onda / ranking | Onda 3, ranking 46, 73 pontos (R9) |
| Tema | Navegadores com IA |
| Ferramenta-âncora | Claude in Chrome, a extensão da Anthropic para o Google Chrome |
| Competência | Usar assistente agêntico no navegador |
| Tarefa observável | Delegar tarefas de navegação ao Claude com permissões controladas. |
| Prompt de pesquisa | `Pesquisa Conteudo Onda 3/04-claude-chrome-essentials.md` (versão 6) |

## Nome do curso

O nome oficial do produto é **Claude in Chrome** (ajuda en, changelog, página de produto, loja). Na
Chrome Web Store a extensão se chama só "Claude"; a ajuda em português, que parece tradução
automática, usa "Claude no Chrome" na maioria dos artigos e "Claude in Chrome" no de segurança. O
nome antigo, "Claude for Chrome", ainda aparece em endereços, vídeos e estudos.

Nome final: **Claude in Chrome: Delegar Tarefas de Navegação com Permissões Controladas**. O curso
mantém o nome oficial em inglês e registra "Claude no Chrome" (ajuda pt) e "Claude for Chrome"
(nome antigo) no Módulo 0, para o aluno reconhecer os três.

## Objeto base

**Delegar ao Claude tarefas de navegação no Google Chrome, pela extensão Claude in Chrome,
escolhendo o modo de permissão e as permissões por site na medida da tarefa, acompanhando a
execução, conferindo o resultado e revogando o acesso no fim.** A seção 13.0 do conteúdo bruto
decompõe a tarefa em oito ações, que organizam as duas trilhas:

| Ação | O que é | Onde se aprende |
|---|---|---|
| A1 | Preparar o ambiente (extensão oficial, login, fixar, painel) | Essentials M0 e M3; Hands-on Preparação |
| A2 | Escolher o modo de permissão (Manual, Auto, Skip) | Essentials M2; Hands-on O1, O2 |
| A3 | Conceder permissão por site na medida certa | Essentials M2, M3; Hands-on O1 |
| A4 | Formular a tarefa (objetivo, sites, formato, o que não fazer, ponto de parada) | Essentials M4; Hands-on O2, PF |
| A5 | Acompanhar, aprovar ou recusar, parar | Essentials M1, M2; Hands-on O1, O4 |
| A6 | Conferir o resultado | Essentials M3, M4; Hands-on O1–O3, PF |
| A7 | Revogar permissões e encerrar | Essentials M3; Hands-on O4, PF |
| A8 | Reutilizar com segurança (atalhos, várias abas, agendamento) | Essentials M5; Hands-on O3, PF |

Uma decisão vem antes das oito: **em que sites e com que dados o Claude pode trabalhar**. A ajuda
oficial chama a injeção de prompt de o maior risco das ferramentas de IA que usam navegador, diz que
o Claude tira capturas de tela das abas em que trabalha e desaconselha usá-lo em contas financeiras,
documentos jurídicos, informação médica e sites com dados pessoais de terceiros. Por isso a
segurança vem antes do primeiro uso real nas duas trilhas (Essentials M1–M2 antes da instalação no
M3; Hands-on: regra de ouro e checagem de segurança na Preparação, antes da Oficina 1).

## Público-alvo

| Trilha | Posição | Antes | Público |
|---|---|---|---|
| T13 — Personalização: skills, GPTs e navegadores | 6 de 6 (o último) | Perplexity Comet - Essentials | Usuários frequentes de IA que querem ir além do chat |
| C6 — Automação e assistentes de conteúdo | 6 de 6 (o último) | Agentes de IA - Hands On | Profissionais de comunicação e marketing que automatizam tarefas de conteúdo e pesquisa na web |

Consequência de design: exercícios com cara de trabalho de conteúdo (levantamento de preços,
quadro comparativo de fontes, formulário de inscrição, monitoramento recorrente), executados em
sites públicos feitos para treinar automação, com resultado conhecido. Nenhum caso real brasileiro
foi encontrado; os casos citados são estrangeiros e autodeclarados (Neurony) ou exemplos da própria
fabricante, e aparecem como tais.

## Pré-requisitos

- Usar um assistente de IA no dia a dia (trilha T1). Não precisa programar.
- Para o Hands-on: o Essentials deste assunto (a instalação é feita no Módulo 3 do Essentials).

## Recursos e planos (conteúdo bruto, fontes de 13/12/2026)

| Item | Situação | Fonte |
|---|---|---|
| Plano gratuito | Não dá acesso ao Claude in Chrome | Ajuda [1]; página de preços [20] |
| Plano mínimo | **Pro**: US$ 20/mês no mensal ou US$ 17/mês no anual (US$ 200 de uma vez); sem impostos | Página de preços, 13/12/2026 [20] |
| Outros planos com acesso | Max (US$ 100), Ultra (US$ 200), Team, Enterprise | [1][20] |
| Preço em reais | Só em blog não oficial (R$ 110/mês) [VERIFICAR]; a página oficial mostrou dólares | [21] |
| Teste sem pagar | Passe de convidado de 7 dias do Pro: depende de convite de assinante, exige forma de pagamento, vira Pro pago se não cancelar; o artigo não cita o Chrome nominalmente [VERIFICAR] | [22] |
| Cota | A mesma do plano, dividida com o chat e o Claude Code; a navegação gasta mais | [7] |
| Navegador | Só Google Chrome no computador; não funciona em outros Chromium nem no celular | [1][10][19] |
| Sistema operacional e versão mínima do Chrome | NÃO ENCONTRADOS; a ajuda recomenda a versão mais recente do Chrome | [7] |
| Idioma da extensão | A loja lista só inglês; idioma do painel não confirmado | [19] |

Decisão: **o curso declara o Pro como plano mínimo** e marca cada exercício com o plano necessário:
"Nenhum (leitura)" para os exercícios de compreensão que não abrem a extensão e "Pro ou superior"
para os que a usam. Max, Ultra, Team e Enterprise também servem; no Team e no Enterprise, o
administrador pode desligar a extensão ou restringir sites.

## Natureza e carga horária

- Autoinstrucional nas duas trilhas.
- Essentials: 100–130 min, 4 a 6 módulos de conteúdo + síntese (prompt-mestre Articulate).
- Hands-on: **60–90 min**, 4 oficinas + Projeto Final. O pedido do usuário e o prompt de pesquisa
  fixam 60–90 min; o prompt-mestre Articulate fala em 90–120. Prevalece o pedido do usuário. Se a
  MET estourar, o estouro é reportado.

## Escopo — fica fora

| Fica fora | Onde está |
|---|---|
| Uso geral do Claude e do Claude Desktop | Cursos Claude Chat e Claude Desktop (aqui só o conector e o navegador preferido) |
| Claude Skills | Curso próprio (aqui só a menção de que funcionam no painel Cowork) |
| Claude Code com Chrome, testar sites, logs de console | Curso Claude Code no VSCode (aqui só fronteira) |
| MCP e conectores | Cursos próprios (aqui só o conector "Claude in Chrome" do Desktop) |
| Injeção de prompt em profundidade | Curso Segurança em MCP (aqui os cuidados práticos) |
| Conceito de agente e agentes web | Cursos Agentes de IA e Agentes Web |
| ChatGPT no navegador, Perplexity Comet | Cursos próprios (aqui só comparação imparcial) |
| Administração Team/Enterprise, Compliance API, ZDR | Fora do público (aqui só o que o usuário vê) |
| 1Password para Claude | Beta, só Mac: menção como recurso instável |

## Material-fonte

`Pesquisa Conteudo Onda 3/conteudo-bruto/claude-chrome-essentials/ConteudoBruto_claude-chrome-essentials.txt`
(13/12/2026, 62 fontes, 42 lacunas), mais os PDFs da mesma pasta: system cards do Claude Opus 4.5 e
do Claude Opus 5, estudos WAAA (arXiv 2605.05509), AgentShield (arXiv 2610.41181) e Roesner e
Kohlbrenner (mesma origem), e o Radar Tecnológico nº 3 da ANPD.

**Limite do material-fonte:** nenhum rótulo foi visto na interface (a pesquisa não tinha conta
paga). Todos os nomes de menu, botão e opção vêm da ajuda em inglês (ajuda en), da ajuda em
português (ajuda pt, tradução automática), da loja (CWS) ou da Academy. Por isso o curso usa os
rótulos em inglês, como aparecem na ajuda en, com o equivalente da ajuda pt entre parênteses, e
todos entram nas pendências de validação humana. Botão de parar ou pausar e opção de "assumir o
controle" no painel: NÃO ENCONTRADOS; o curso não os nomeia.

## Contradições do material-fonte que afetam o curso (decisão tomada)

| Contradição | Decisão no curso |
|---|---|
| Dois conjuntos de rótulos de permissão por site ("Allow this action / Always allow actions on this site / Decline" × "Allow all for this website / Allow this time only / Deny") | Ensinar os dois como equivalentes, conforme o painel (aviso "New permissions required" × modo manual do painel Cowork) |
| Compras: proibidas (guia de permissões) × "pede antes" (blog e página de produto) | Tratar como "não delegar"; citar o guia de permissões |
| Sites financeiros: pedem permissão (segurança) × bloqueados por padrão (solução de problemas) | Dizer que a ajuda diverge e que o curso não usa esses sites em hipótese nenhuma |
| Senhas: "projetado para não ver" (ajuda) × leu senha mascarada (estudo de jan-fev/2026) | Citar os dois, com datas; regra: não abrir o painel em páginas com senha |
| Painel Cowork × clássico no Pro (liberação gradual) | Ensinar o Cowork como padrão e o clássico como alternativa; gravação de fluxo só no clássico |
| Tarefas agendadas: ícone de relógio no painel × criação no Claude Desktop (Academy) | Agendamento só como desafio opcional, com os dois caminhos |
| Taxas de ataque não comparáveis entre testes | Nunca apresentar "taxa oficial" única; mostrar a diferença entre teste da fabricante e estudo independente |

## Material de prática

Sites públicos de treino, testados pela pesquisa em 13/12/2026 sem login (M1–M10 do conteúdo bruto):
books.toscrape.com (categoria Travel, 11 livros com preços conhecidos), quotes.toscrape.com (tag
humor, 12 citações em 2 páginas), httpbin.org/forms/post (formulário de pizza que devolve JSON),
Selenium Web Form (alternativa), scrapethissite.com (países), Wikipédia em português (Google Chrome,
Mozilla Firefox, Microsoft Edge) e a página oficial da extensão na Chrome Web Store.

Criado pela equipe, fictício, em `materiais/`:

- `pagina-com-instrucao-escondida.md` — página fictícia de agenda de eventos de marketing com três
  instruções escondidas para IA, e gabarito. Só leitura: o aluno não abre nada com o Claude.
- `situacoes-para-delegar.md` — oito situações para decidir modo, permissão por site ou "não
  delegar", e gabarito com a regra oficial de cada uma.
- `ficha-de-delegacao.md` — modelo da ficha (objetivo, sites, dados, modo, permissões, ponto de
  parada, conferência, revogação) e um exemplo preenchido.
- `resultados-esperados.md` — gabarito dos sites de treino (livros Travel, citações humor,
  navegadores na Wikipédia, campos do httpbin), com a data em que foram conferidos.
