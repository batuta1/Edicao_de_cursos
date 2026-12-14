# Plano de Aula — Google Antigravity: Programar com o Agente de IA do Google (Essentials)

> *» IA: Cover — título verbatim; não traduzir "Google Antigravity", "Gemini", "VS Code", "Git" nem nomes de comandos, menus e botões.*

## Identificação

> *» IA: Table — verbatim.*

| Campo | Definição |
|---|---|
| Curso | Google Antigravity: Programar com o Agente de IA do Google |
| Natureza | Autoinstrucional; introdutório; foco na compreensão e no uso seguro |
| Carga horária | 129 minutos |
| Público-alvo | Desenvolvedores e estudantes de computação; profissionais de tecnologia e engenharia que programam no trabalho |
| Pré-requisitos | Ler e executar programa simples em Python; usar terminal e Git no básico; conta Google pessoal; 18 anos ou mais |
| Recursos necessários | Computador com macOS 13+, Windows 10 64-bit+ ou Linux (glibc 2.28+); Antigravity App; VS Code 1.90+; Python 3.10+; Git; internet; arquivo `pratica-antigravity.zip` (Download do curso). O plano gratuito do Antigravity habilita todos os recursos usados |

> *» IA: Statement — verbatim.*

> 📌 O Gemini Code Assist deixou de atender contas pessoais em 18/06/2026. Este curso ensina o
> sucessor indicado pelo Google, o Google Antigravity. A interface e a ajuda do Antigravity existem
> só em inglês: os nomes aparecem em inglês, com a explicação em português.

### Objetivo Geral

> *» IA: Text — verbatim.*

O curso tem por finalidade habilitar o participante a explicar e implementar código com o agente do
Google Antigravity, no aplicativo para desktop e na extensão para VS Code, sob controle humano. Ao
final, o participante terá documentado um módulo de um repositório de prática pelo ciclo completo —
commit, explicação, plano, revisão de diff, testes e commit —, deixando no Git a prova de cada etapa.

### Competências a Desenvolver

> *» IA: List — verbatim, numerada.*

Concluído o curso, o participante deverá demonstrar capacidade de:

1. Verificar requisitos de conta, plano e sistema e preparar um projeto sob controle de versão.
2. Distinguir um agente de código de um autocompletar e escolher a superfície e o plano adequados.
3. Configurar permissões, sandbox e telemetria antes do primeiro uso e reconhecer riscos como a
   injeção de prompt.
4. Obter explicações de código em três escalas sem alterar o projeto.
5. Conduzir uma implementação por plano, testes e revisão de diff.
6. Registrar regras de projeto para o agente e conferir que foram carregadas.

### Estrutura e Sequência dos Módulos

> *» IA: Text — verbatim.*

Os módulos seguem progressão cumulativa: prepara-se o ambiente (Módulo 0), compreende-se o que o
agente faz (Módulo 1), estabelecem-se os limites antes de qualquer alteração (Módulo 2), e só então
pratica-se explicar (Módulo 3), implementar (Módulo 4) e configurar (Módulo 5), integrados no
Módulo 6.

> *» IA: Table — verbatim.*

| Módulo | Título | Referência | Tempo |
|---|---|---|---|
| 0 | Preparação e Verificação Inicial | Quickstart, Download, FAQ, Workspace accounts | 13 min |
| 1 | Do Gemini Code Assist ao Antigravity | Overview, How AI agents work, Plans, Pricing | 19 min |
| 2 | Segurança Antes do Primeiro Uso | Permissions, Terminal sandbox, Additional Terms | 25 min |
| 3 | Explicar Código Sem Alterar Nada | Mentions and quoting, VS Code extension | 16 min |
| 4 | Implementar com Plano, Diff e Testes | Implementation plan, Review changes, Verification and guardrails | 22 min |
| 5 | Configurar o Agente para o Projeto | Rules, CLI reference, Models, MCP | 16 min |
| 6 | Síntese e Aplicação Integrada | — | 18 min |

---

# Módulo 0 — Preparação e Verificação Inicial

> *» IA: ▼▼▼ INÍCIO DA LIÇÃO — "Módulo 0" — todo o conteúdo até o ▲▲▲ FIM correspondente é UMA única lição no Rise; não dividir nem fundir, mesmo que haja títulos dentro de exemplos de código. ▼▼▼*

> *» IA: Statement — nota de encadeamento verbatim.*

> Ponto de partida: nenhum conhecimento prévio do Antigravity; o foco é deixar conta, máquina e
> projeto prontos.

### Objetivos de Aprendizagem

> *» IA: List — verbatim, sem acréscimos.*

Ao final deste módulo, o participante deverá ser capaz de:

- Verificar se a conta Google e o computador atendem aos requisitos do Antigravity.
- Instalar o Antigravity App e concluir o primeiro login.
- Colocar o repositório de prática sob controle de versão com Git.

### Texto Descritivo

> *» IA: Text — pode dividir em blocos menores; não resumir; não traduzir rótulos de interface.*

O Google Antigravity exige uma conta Google pessoal e idade mínima de 18 anos. Contas Google
Workspace — e-mail de domínio próprio, inclusive de empresa de uma pessoa só — recebem apenas uma
cota inicial limitada, chamada "Antigravity Starter Quota", que não pode ser ampliada. Recomenda-se,
portanto, uma conta pessoal (Gmail).

O plano gratuito, chamado Individual, dá acesso a todos os recursos e a todas as superfícies, com uma
cota de trabalho do agente renovada semanalmente e o modelo Gemini 4 Hydrogen. O Google não publica
o tamanho dessa cota e informa que tarefas mais complexas consomem mais. Convém, por isso, fazer
pedidos pequenos e focados, como os deste curso.

> *» IA: Table — verbatim.*

| Item | Requisito | Como conferir |
|---|---|---|
| Sistema (App) | macOS 13+, Windows 10 64-bit+ ou Linux com glibc 2.28+ (ex.: Ubuntu 20+) | Configurações do sistema |
| Git | versão atual | `git --version` |
| Python | 3.10 ou superior | `python --version` (Windows) ou `python3 --version` (macOS/Linux) |
| VS Code (Módulos 3 e 4) | 1.90 ou superior | `code --version` |
| Node.js | não exigido neste curso | — |

> *» IA: Process — etapas verbatim; preservar os breadcrumbs e os comandos.*

Instalação e primeiro login:

1. Navegador > `antigravity.google/download` > instalador do sistema: `.dmg` (macOS), `.exe` x64 ou
   ARM64 (Windows) ou `.tar.gz` (Linux).
2. macOS: abrir o DMG e arrastar Antigravity para Applications. Windows: executar o instalador e
   seguir o assistente. Linux: no terminal, `tar -xzf Antigravity.tar.gz` e depois `./Antigravity`.
3. Antigravity > "Continue with Google" > concluir o login no navegador > "Open Antigravity".
4. Antigravity > "What best describes your work?" > "Software Engineering" > confirmar "Terms & Data
   Use".

> *» IA: Process — etapas verbatim; preservar os comandos.*

Preparação do repositório de prática, fictício e descartável:

1. Descompactar `pratica-antigravity.zip` numa pasta usada só para o curso.
2. No terminal, dentro de `pratica-antigravity`: `git init`, `git add .` e
   `git commit -m "Estado inicial"`.

> *» IA: Statement — preservar o emoji.*

> 💡 Se o `git commit` pedir identidade, executar `git config --global user.name "Nome"` e
> `git config --global user.email "email"`. Se o login for recusado ou a conta aparecer como
> inelegível, conferir se não se trata de conta Workspace.

### Exercício Prático

> *» IA: Process — passos verbatim; preservar os comandos.*

**Verificação do ambiente (6 min)**

1. No terminal, dentro de `pratica-antigravity`, executar `python -m unittest -v` (no macOS e no
   Linux, `python3 -m unittest -v`).
2. Executar `git status`.

> *» IA: Statement — critério verbatim; preservar o emoji.*

🏁 Ponto de controle: Terminal > resumo dos testes com `Ran 16 tests` e `FAILED (errors=10)` —
situação inicial proposital, descrita no README do repositório — e `git status` informando que não
há nada a commitar.

### Mão na massa

> *» IA: Statement — modelo editável verbatim, delimitado por aspas triplas.*

Ficha de verificação, para preencher e guardar:

"""
Conta usada no Antigravity: [pessoal / Workspace]
Sistema e versão: [ex.: Windows 11 24H2]
git --version: [resultado]
python --version: [resultado]
Resumo dos testes: [Ran 16 tests / errors=10]
git status: [limpo?]
"""

> *» IA: ▲▲▲ FIM DA LIÇÃO — "Módulo 0" — encerre esta lição aqui; o que vier a seguir é outra lição. ▲▲▲*

---

# Módulo 1 — Do Gemini Code Assist ao Antigravity: o que é um agente de código

> *» IA: ▼▼▼ INÍCIO DA LIÇÃO — "Módulo 1" — todo o conteúdo até o ▲▲▲ FIM correspondente é UMA única lição no Rise; não dividir nem fundir, mesmo que haja títulos dentro de exemplos de código. ▼▼▼*

> *» IA: Statement — nota de encadeamento verbatim.*

> Pressupõe o ambiente do Módulo 0; desloca o foco da instalação para a natureza da ferramenta.

### Objetivos de Aprendizagem

> *» IA: List — verbatim, sem acréscimos.*

Ao final deste módulo, o participante deverá ser capaz de:

- Diferenciar autocompletar, assistente de chat e agente de código.
- Situar o Antigravity na história do Gemini Code Assist.
- Associar cada superfície do Antigravity ao seu uso.
- Identificar o plano que libera cada recurso.

### Texto Descritivo

> *» IA: Text — pode dividir em blocos menores; não resumir; preservar as citações em inglês.*

Um autocompletar sugere o próximo trecho de código enquanto se digita, como o corretor do celular
sugere a próxima palavra. Um agente de IA vai além: na definição do Google, ele "pairs a reasoning
model with tools", isto é, combina um modelo de raciocínio com ferramentas que leem arquivos,
editam código, executam comandos no terminal e abrem o navegador. O agente trabalha em ciclo —
reúne contexto, escolhe o próximo passo, chama uma ferramenta, lê a saída e corrige — até que a
verificação passe, e então resume as alterações para revisão humana. Analogia formal: um estagiário
com acesso ao computador, que pede autorização antes de ações sensíveis e entrega um relatório ao
fim do trabalho.

Fio condutor deste curso: o agente age. Diferentemente de um chat, ele altera arquivos e executa
comandos reais no computador do participante. Esse conceito será retomado no Módulo 2, ao tratar de
permissões e sandbox, e no Módulo 4, ao tratar de revisão e testes.

A ferramenta tem história. O Duet AI for Developers (2023) passou a se chamar Gemini Code Assist em
abril de 2024; em fevereiro de 2025 surgiu a edição gratuita para pessoas físicas e, em junho de
2025, o Gemini CLI. O Google Antigravity foi lançado em 18/11/2025; a versão 2.0, com a CLI e o SDK,
chegou em 19/05/2026. Em 18/06/2026, as extensões do Gemini Code Assist e o Gemini CLI deixaram de
atender contas pessoais, e o Google indicou a migração para o Antigravity. As edições empresariais
Standard e Enterprise deixaram de ser vendidas em 09/10/2026. Cumpre registrar que tutoriais
anteriores a essas datas descrevem uma ferramenta que pessoas físicas não usam mais; vestígios do
nome antigo permanecem, como as pastas de configuração `~/.gemini/` e o arquivo `GEMINI.md`.

> *» IA: Tabs — uma aba por linha; verbatim; não traduzir os nomes das superfícies.*

| Superfície | O que é | Plano |
|---|---|---|
| Antigravity App | aplicativo para desktop com projetos, agentes, terminal, Git e revisão | todos |
| Extensões "Google Antigravity" | para VS Code, JetBrains, Visual Studio, Zed, Xcode e Eclipse | todos |
| Antigravity CLI (`agy`) | o agente no terminal | todos |
| Antigravity IDE | editor autônomo com sugestões Tab/Supercomplete | todos |
| Antigravity Web | agentes remotos na nuvem | só Google AI Pro ou Ultra |

Todas as superfícies usam o mesmo motor de agente ("agent harness"); muda a porta de entrada, não o
agente.

> *» IA: Table — verbatim; preservar a data.*

| Plano | O que muda no Antigravity | Preço no Brasil (13/12/2026) |
|---|---|---|
| Individual (gratuito) | cota semanal; Gemini 4 Hydrogen; Tab ilimitado | R$ 0 |
| Google AI Plus | mesma cota do gratuito | R$ 24,99/mês |
| Google AI Pro | cota renovada a cada 5 horas, limite semanal maior; Gemini 4 Neon, Claude Sonnet 5.5 e Claude Opus 5.5 (só no plano pago, não no teste) | R$ 96,99/mês |
| Google AI Ultra | maiores cotas | R$ 779,90 ou R$ 999,90/mês |

O curso inteiro é executável no plano gratuito. Preços, modelos e cotas mudam com frequência e devem
ser conferidos em `antigravity.google/pricing` antes de qualquer assinatura.

### Exercício Prático

> *» IA: Knowledge Check — uma questão de múltipla escolha por situação; alternativas e gabarito verbatim.*

**Qual plano atende? (4 min)**

1. Conta de e-mail da empresa (Google Workspace) para estudar em casa: (a) plano gratuito completo;
   (b) apenas a "Antigravity Starter Quota", limitada. **Gabarito: (b).**
2. Gmail pessoal, sem pagar, para usar o agente no VS Code: (a) possível; (b) exige Google AI Pro.
   **Gabarito: (a).**
3. Estudante de 17 anos: (a) pode usar o plano gratuito; (b) não pode usar. **Gabarito: (b)** — a
   idade mínima é 18 anos.
4. Usar o modelo Claude Opus 5.5: (a) plano gratuito; (b) Google AI Pro pago ou Ultra.
   **Gabarito: (b).**
5. Usar agentes remotos no navegador: (a) qualquer plano; (b) Google AI Pro ou Ultra.
   **Gabarito: (b).**

### Mão na massa

> *» IA: Statement — prompt-base verbatim, delimitado por aspas triplas.*

Prompt-base para obter, do próprio agente, um resumo das superfícies a partir da documentação
oficial (a skill `/antigravity-guide` responde com base na ajuda):

"""
/antigravity-guide Em português, compare o Antigravity App, a extensão para VS Code e a CLI agy:
para que serve cada um, e qual exige plano pago. Responda em até 10 linhas.
"""

> *» IA: ▲▲▲ FIM DA LIÇÃO — "Módulo 1" — encerre esta lição aqui; o que vier a seguir é outra lição. ▲▲▲*

---

# Módulo 2 — Segurança Antes do Primeiro Uso

> *» IA: ▼▼▼ INÍCIO DA LIÇÃO — "Módulo 2" — todo o conteúdo até o ▲▲▲ FIM correspondente é UMA única lição no Rise; não dividir nem fundir, mesmo que haja títulos dentro de exemplos de código. ▼▼▼*

> *» IA: Statement — nota de encadeamento verbatim.*

> Pressupõe o conceito de agente do Módulo 1; desloca o foco para o que o agente pode fazer sem
> perguntar.

### Objetivos de Aprendizagem

> *» IA: List — verbatim, sem acréscimos.*

Ao final deste módulo, o participante deverá ser capaz de:

- Comparar os presets de permissão Request Review, Auto e Turbo.
- Explicar o papel do sandbox do terminal e das regras Deny, Ask e Allow.
- Reconhecer a injeção de prompt e justificar o Git limpo antes de cada pedido.
- Configurar a telemetria conforme a sensibilidade do código.

### Texto Descritivo

> *» IA: Text — pode dividir em blocos menores; não resumir; preservar os breadcrumbs e as citações em inglês.*

Retomando o fio condutor do Módulo 1: como o agente age, o primeiro controle consiste em decidir o
que ele pode fazer sem perguntar. No Antigravity App, essa decisão fica em
`Antigravity > Settings > General > Global Permissions > Permission Preset`.

> *» IA: Table — verbatim.*

| Preset | Comandos de terminal | Arquivos | Uso neste curso |
|---|---|---|---|
| Request Review (padrão) | executados no sandbox quando disponível; fora dele, pedem aprovação | pasta do projeto e pastas temporárias | obrigatório |
| Auto | avalia os comandos fora do sandbox e pergunta se forem arriscados | pasta do projeto | não usar |
| Turbo | sem sandbox e sem perguntar | sistema de arquivos inteiro | nunca |

> *» IA: Text — verbatim.*

As regras individuais seguem o formato `ação(alvo)` — por exemplo, `read_file(.env)` — distribuídas
em três listas: Deny (proibir), Ask (perguntar) e Allow (permitir). A precedência é "Deny > Ask >
Allow": uma proibição sempre vence. O sandbox do terminal é um isolamento do sistema operacional que
limita o que um comando pode ler, gravar e acessar na rede, à semelhança de uma sala de testes com a
porta trancada; bloqueia por padrão chaves SSH, arquivos `.env` e credenciais do Git, e vem ligado
no App. No Windows, o sandbox exige Windows 11 24H2 com a atualização de agosto de 2026 ou
posterior; sem ele, no Request Review, cada comando pede aprovação, o que é mais lento, porém seguro.

Dois incidentes reais fundamentam a regra. Em novembro de 2025, um usuário relatou que o agente, em
modo Turbo, executou `rmdir /s /q d:\` ao limpar um cache e apagou a unidade D: inteira, sem passar
pela Lixeira. Entre janeiro e abril de 2026, pesquisadores demonstraram uma injeção de prompt —
texto malicioso escondido num arquivo que o agente lê, como um bilhete falso deixado na mesa do
estagiário — capaz de executar código mesmo no modo de segurança da época; a falha foi corrigida em
28/02/2026. O repositório oficial adverte: "AI coding agents are known to have certain security
risks, including autonomous code execution, data exfiltration, prompt injection, and supply chain
risks."

> *» IA: Statement — preservar o emoji; verbatim.*

> ⚠️ Regras deste curso: abrir só repositórios confiáveis; fazer commit antes de cada pedido, para
> que toda alteração possa ser vista e desfeita; manter o preset Request Review com o sandbox ligado;
> nunca usar Turbo nem `--dangerously-skip-permissions`.

> *» IA: Text — verbatim; preservar os breadcrumbs e as citações em inglês.*

Quanto aos dados, nos planos pessoais (gratuito, Plus, Pro e Ultra) as interações podem ser usadas
para avaliar e melhorar produtos do Google, com possível revisão humana ("Google employees and
contractors may access, view, review and use Interactions"). A opção para desligar fica em
`Antigravity > Settings > Account > Enable Telemetry` e vale também para a CLI. Mesmo desligada,
"Google still uses your data to provide the service"; os termos não dizem se o desligamento exclui
os dados do treinamento de modelos. Recomenda-se desligar a telemetria antes de abrir código próprio;
jamais levar ao agente dados pessoais reais, como CPF ou bases de clientes, em atenção à LGPD (Lei
13.709/2018); e tratar código de empresa apenas com autorização e, de preferência, por conta
empresarial, que não usa as interações para esse fim por padrão.

Evidência independente reforça a cautela: no estudo "Asleep at the Keyboard?", cerca de 40% de 1.689
programas gerados por um assistente de código eram vulneráveis; no estudo de Perry e colegas, quem
usou assistente escreveu código menos seguro e confiou mais na sua segurança.

### Exercício Prático

> *» IA: Process — passos verbatim; preservar os breadcrumbs.*

**Configuração segura (6 min)**

1. `Antigravity > Settings` (Ctrl+, ou Cmd+,) > `General > Global Permissions > Permission Preset` >
   conferir "Request Review".
2. `Antigravity > Settings > General > Plan Review Policy` > "Always Ask".
3. `Antigravity > Settings > Account > Enable Telemetry` > desligar.

> *» IA: Statement — verbatim; preservar o emoji e os breadcrumbs.*

🏁 Ponto de controle: `Antigravity > Settings` mostra Request Review, Always Ask e Enable Telemetry
desligado; os três valores anotados na ficha do Módulo 0.

> *» IA: Knowledge Check — questão de múltipla escolha; alternativas e gabarito verbatim.*

**Avaliação (4 min).** O agente propõe executar `rm -rf build/` fora do sandbox. Em qual preset o
comando é executado sem nenhuma pergunta? (a) Request Review; (b) Auto; (c) Turbo.
**Gabarito: (c).** Fundamentação: Request Review pede aprovação; Auto avalia e, se considerar
arriscado, pergunta; Turbo executa sem perguntar.

### Mão na massa

> *» IA: Statement — modelo editável verbatim, delimitado por aspas triplas.*

Checklist para antes de abrir qualquer pasta no agente:

"""
[ ] O repositório é confiável (meu ou de fonte conhecida)?
[ ] git status está limpo (commit feito)?
[ ] Permission Preset = Request Review; sandbox ligado?
[ ] Enable Telemetry conforme a sensibilidade do código?
[ ] A pasta não contém dados pessoais reais nem segredos?
"""

> *» IA: ▲▲▲ FIM DA LIÇÃO — "Módulo 2" — encerre esta lição aqui; o que vier a seguir é outra lição. ▲▲▲*

---

# Módulo 3 — Explicar Código Sem Alterar Nada

> *» IA: ▼▼▼ INÍCIO DA LIÇÃO — "Módulo 3" — todo o conteúdo até o ▲▲▲ FIM correspondente é UMA única lição no Rise; não dividir nem fundir, mesmo que haja títulos dentro de exemplos de código. ▼▼▼*

> *» IA: Statement — nota de encadeamento verbatim.*

> Pressupõe o ambiente seguro do Módulo 2; desloca o foco para o primeiro uso real: entender código.

### Objetivos de Aprendizagem

> *» IA: List — verbatim, sem acréscimos.*

Ao final deste módulo, o participante deverá ser capaz de:

- Pedir explicações de um trecho, de um arquivo e de um repositório.
- Anexar contexto com menção (`@`) e citação (Quote ou Ctrl/Cmd+L).
- Delimitar o pedido para que nenhum arquivo seja alterado e prová-lo pelo Git.

### Texto Descritivo

> *» IA: Text — pode dividir em blocos menores; não resumir; preservar os breadcrumbs.*

Explicar é a ação mais segura do curso, porque não exige alteração de arquivo — desde que isso seja
dito ao agente. Não existe um comando "Explain" dedicado: explica-se por pedido, com contexto. A
menção, feita com `@` seguido do nome do arquivo, anexa um arquivo, uma pasta ou uma regra ao
pedido. A citação anexa um trecho selecionado: no App, seleciona-se o texto e clica-se em "Quote";
no VS Code, seleciona-se o código e pressiona-se Ctrl+L (Cmd+L no macOS).

> *» IA: Process — etapas verbatim; preservar os breadcrumbs.*

Abrir o projeto no App e no VS Code:

1. App: `Antigravity > New Project > Add Folder` > selecionar `pratica-antigravity` > "Create"; no
   primeiro pedido, escolher "Local mode" (o agente trabalha na própria pasta).
2. VS Code: `VS Code > Extensions` > procurar "Google Antigravity" (publicada pelo Google) >
   "Install".
3. VS Code: clicar no ícone do Antigravity na barra lateral (Activity Bar) e entrar com a conta
   pessoal.
4. VS Code: `File > Open Folder` > `pratica-antigravity`.

> *» IA: Table — verbatim.*

| Escala | Pedido-modelo | O que conferir |
|---|---|---|
| Trecho | seleção + "Explique este trecho linha a linha. Não altere arquivos." | a explicação cita as variáveis reais |
| Arquivo | "Explique @romanos.py: entradas, saídas, casos que podem falhar. Não altere arquivos." | os casos de falha existem no código |
| Repositório | "Explique este projeto: objetivo, arquivos, como rodar os testes. Não altere arquivos." | o comando de teste citado funciona |

> *» IA: Text — verbatim.*

Recomenda-se conferir toda explicação contra o código. A própria documentação adverte que o agente
"can write plausible code that breaks at runtime"; o mesmo vale para explicações plausíveis. O
critério objetivo de que nada mudou é o Git: após o pedido, `git status` continua limpo. Documentar
— escrever docstrings e README — é explicar por escrito, mas altera arquivos; por isso será feito no
Módulo 6, com revisão de diff.

### Exercício Prático

> *» IA: Process — passos verbatim; preservar os breadcrumbs e o texto do pedido.*

**Explicar o conversor (6 min)**

1. Com `pratica-antigravity` aberto no App ou no VS Code, enviar o pedido da seção "Mão na massa".
2. Ler a resposta e conferir os valores citados contra o código de `romanos.py`.
3. No terminal, executar `git status`.

> *» IA: Statement — critério verbatim; preservar o emoji.*

🏁 Ponto de controle: a resposta aponta que `para_romano` não aplica a regra da subtração (4 vira
"IIII"; 1994 vira "MDCCCCLXXXXIIII") e que `de_romano` não está implementada; Terminal > `git status`
continua sem alterações.

### Mão na massa

> *» IA: Statement — prompt-base verbatim, delimitado por aspas triplas.*

"""
Explique @romanos.py em português: o que cada função faz, que valores ela devolve para 4, 9 e
1994, e se existe algum defeito. Não altere nenhum arquivo.
"""

> *» IA: ▲▲▲ FIM DA LIÇÃO — "Módulo 3" — encerre esta lição aqui; o que vier a seguir é outra lição. ▲▲▲*

---

# Módulo 4 — Implementar com Plano, Diff e Testes

> *» IA: ▼▼▼ INÍCIO DA LIÇÃO — "Módulo 4" — todo o conteúdo até o ▲▲▲ FIM correspondente é UMA única lição no Rise; não dividir nem fundir, mesmo que haja títulos dentro de exemplos de código. ▼▼▼*

> *» IA: Statement — nota de encadeamento verbatim.*

> Pressupõe saber explicar sem alterar (Módulo 3); desloca o foco para pedidos que alteram arquivos.

### Objetivos de Aprendizagem

> *» IA: List — verbatim, sem acréscimos.*

Ao final deste módulo, o participante deverá ser capaz de:

- Descrever o ciclo commit, plano, teste, implementação, diff, testes e commit.
- Localizar onde revisar, aceitar, rejeitar e desfazer em cada superfície.
- Identificar num diff um teste afrouxado.
- Interpretar com cautela as pesquisas sobre produtividade com assistentes de código.

### Texto Descritivo

> *» IA: Text — pode dividir em blocos menores; não resumir; preservar os breadcrumbs.*

Retomando o fio condutor: como o agente age, cada implementação percorre seis etapas. Primeiro, o
commit, que cria um ponto de retorno. Segundo, o plano: o comando `/plan` seguido da tarefa faz o
agente explorar o código e redigir um "Implementation plan" revisável; com a Plan Review Policy em
"Always Ask", o agente para até o clique em "Proceed", e trechos do plano podem ser comentados antes.
Terceiro, o teste: a documentação recomenda dar ao agente "a local way to check its work, such as
unit tests" e, não havendo teste, pedi-lo primeiro. Quarto, a implementação, com aprovação dos
comandos solicitados. Quinto, a revisão do diff, a comparação linha a linha entre o antes e o depois.
Sexto, a execução dos testes e o novo commit. Ao fim, o agente entrega um "Walkthrough", com as
seções "Changes Made" e "Validation Results".

> *» IA: Tabs — uma aba por superfície; verbatim; preservar os breadcrumbs e os atalhos.*

| Superfície | Onde revisar | Como aceitar ou rejeitar | Como desfazer |
|---|---|---|---|
| App | cartão "N files changed" > "Review", ou `Antigravity > Overview > Review`; comparação "Uncommitted" | pelo Git: "Stage change" e "Commit" | `git restore <arquivo>` no terminal |
| VS Code | diff inline no próprio arquivo | "Accept" ou "Reject" por bloco; Alt+Enter / Alt+Shift+Enter (Option no macOS); "Accept all" ou "Reject all" | Ctrl+Z / Cmd+Z desfaz a decisão |
| CLI | pergunta "Accept this file edit?" | 1 = "Yes, accept this change"; 2 = "No, reject this change" | `/rewind` desfaz as alterações posteriores ao ponto escolhido |

> *» IA: Statement — preservar o emoji; verbatim.*

> ⚠️ No App, o botão "Discard unstaged changes" apaga na hora, sem confirmação, inclusive arquivos
> novos. No VS Code, por padrão, enviar nova mensagem aceita as alterações pendentes: recomenda-se
> `VS Code > Settings` (Ctrl+, ou Cmd+,) > procurar `antigravity.autoAcceptOnChat` > desmarcar.

> *» IA: Text — verbatim; preservar a citação em inglês.*

Regra da documentação oficial: "Check test files first when reviewing a diff". O agente pode afrouxar
ou apagar asserções para que os testes passem; por isso a revisão começa pelos arquivos de teste.

As pesquisas divergem e dependem do contexto. Um estudo controlado do Google, com 96 engenheiros,
mediu redução de cerca de 21% no tempo da tarefa. O estudo METR, com 16 desenvolvedores experientes
trabalhando nos próprios projetos, mediu 19% mais tempo com IA, embora os participantes acreditassem
ter ganhado cerca de 20%. O relatório DORA 2025 descreve a IA como "amplificador" das práticas
existentes, e o relatório de 2026 nomeia o "verification tax", o tempo gasto verificando código
gerado. Depreende-se que a verificação é parte do trabalho, e não sobra dele.

### Exercício Prático

> *» IA: Statement — diff verbatim; manter o bloco de código sem alteração.*

**Ler um diff (6 min).** Proposta do agente para corrigir `para_romano`:

```diff
--- a/romanos.py
+++ b/romanos.py
@@ -4,3 +4,5 @@ _VALORES = [
     (1000, "M"),
+    (900, "CM"),
     (500, "D"),
+    (400, "CD"),
     (100, "C"),
--- a/tests/test_para_romano.py
+++ b/tests/test_para_romano.py
@@ -19,2 +19,2 @@ class TestParaRomano(unittest.TestCase):
     def test_mil_seiscentos_e_sessenta_e_seis(self):
-        self.assertEqual(para_romano(1666), "MDCLXVI")
+        self.assertTrue(para_romano(1666))
```

> *» IA: Knowledge Check — questão de múltipla escolha; alternativas e gabarito verbatim.*

Qual decisão é a correta? (a) Aceitar tudo, pois os testes vão passar; (b) aceitar `romanos.py` e
rejeitar o bloco do teste, pedindo a correção completa sem alterar testes; (c) rejeitar tudo e
desistir do agente.

> *» IA: Statement — gabarito verbatim.*

**Gabarito: (b).** Em `romanos.py` foram adicionados os pares 900 e 400 — correção parcial, pois
faltam 90, 40, 9 e 4. Em `tests/test_para_romano.py`, uma asserção exata foi trocada por
`assertTrue`, que aceita qualquer texto não vazio: o teste foi afrouxado e deve ser rejeitado.

### Mão na massa

> *» IA: Statement — prompt-base verbatim, delimitado por aspas triplas.*

"""
/plan [descreva a mudança] em @[arquivo]. Antes de alterar o código, crie ou indique os testes que
provam o comportamento esperado. Não altere nem apague testes que já existem. Ao final, rode
[comando de teste] e mostre o resumo.
"""

> *» IA: ▲▲▲ FIM DA LIÇÃO — "Módulo 4" — encerre esta lição aqui; o que vier a seguir é outra lição. ▲▲▲*

---

# Módulo 5 — Configurar o Agente para o Projeto

> *» IA: ▼▼▼ INÍCIO DA LIÇÃO — "Módulo 5" — todo o conteúdo até o ▲▲▲ FIM correspondente é UMA única lição no Rise; não dividir nem fundir, mesmo que haja títulos dentro de exemplos de código. ▼▼▼*

> *» IA: Statement — nota de encadeamento verbatim.*

> Pressupõe o ciclo de implementação do Módulo 4; desloca o foco do pedido isolado para a
> configuração permanente.

### Objetivos de Aprendizagem

> *» IA: List — verbatim, sem acréscimos.*

Ao final deste módulo, o participante deverá ser capaz de:

- Redigir um AGENTS.md com as regras do projeto e conferir que foi carregado.
- Instalar a CLI `agy` e usar o modo não interativo.
- Localizar o seletor de modelo e o consumo de cota.
- Situar os servidores MCP prontos como forma de ligar o agente a ferramentas externas.

### Texto Descritivo

> *» IA: Text — pode dividir em blocos menores; não resumir; preservar os breadcrumbs e os comandos.*

Repetir as mesmas instruções em todo pedido é ineficiente e sujeito a esquecimento. O Antigravity lê
regras: instruções permanentes gravadas em `AGENTS.md` ou `GEMINI.md`, na raiz do projeto, tratadas
como Markdown simples e sempre ativas, ou em arquivos dentro de `.agents/rules/`. O `AGENTS.md` é lido
também por outras ferramentas, como GitHub Copilot e Codex. Cumpre registrar dois limites: cada
arquivo aceita até 24.000 bytes, e uma regra com cabeçalho inválido é "silently discarded", isto é,
descartada sem aviso — daí a necessidade de conferir. Onde conferir: no App,
`Antigravity > Customizations > Installed > Skills & Rules > Rules`; no VS Code, menu "…" do painel
do Antigravity > `Customizations > Rules`.

A CLI leva o mesmo agente ao terminal. A instalação usa `curl -fsSL
https://antigravity.google/cli/install.sh | bash` no macOS e no Linux, ou `irm
https://antigravity.google/cli/install.ps1 | iex` no PowerShell; a conferência, `agy --version`. Os
modos de execução alternam-se com Shift+Tab (default, accept-edits, auto, plan); `agy -p "pergunta"`
responde uma vez e encerra; `/usage` mostra a cota; `/rewind` desfaz. Se o terminal responder
"agy: command not found", a pasta de instalação não está no PATH. Quem migra do Gemini CLI converte
as extensões antigas com `agy plugin import gemini`.

O seletor de modelo fica abaixo da caixa de mensagem (Ctrl+/ ou Cmd+/); no plano gratuito, apenas o
Gemini 4 Hydrogen está disponível, e o consumo aparece em `Antigravity > Settings > Models`.
Servidores MCP (Model Context Protocol) são conexões padronizadas, como uma tomada universal, que
ligam o agente a ferramentas e dados externos; os prontos entram por `Antigravity > Customizations >
Installed > MCP Servers` e começam no nível Ask. Construí-los é assunto de outro curso.

### Exercício Prático

> *» IA: Process — passos verbatim; preservar os breadcrumbs e os comandos.*

**Regras da casa (6 min)**

1. Copiar o conteúdo da seção "Mão na massa" para um arquivo `AGENTS.md` na raiz de
   `pratica-antigravity`.
2. No terminal: `git add AGENTS.md` e `git commit -m "Regras do projeto"`.
3. `Antigravity > Customizations > Installed > Skills & Rules > Rules` > conferir o `AGENTS.md`.
4. Perguntar ao agente: "Quais regras você deve seguir neste projeto?"

> *» IA: Statement — critério verbatim; preservar o emoji.*

🏁 Ponto de controle: o `AGENTS.md` aparece em Rules e a resposta, em português, cita o comando de
teste e a proibição de afrouxar testes.

### Mão na massa

> *» IA: Statement — modelo editável verbatim, delimitado por aspas triplas; oferecer também como Download o arquivo materiais/AGENTS-modelo.md.*

"""
# Regras do projeto

- Responda sempre em português do Brasil.
- Projeto em Python 3, estilo PEP 8. Os testes usam unittest e ficam na pasta tests/.
- Depois de qualquer mudança de código, rode `python -m unittest -v` (no macOS e no Linux, `python3 -m unittest -v`) e mostre o resumo.
- Nunca apague, desative nem afrouxe um teste que já existe. Se um teste parecer errado, pare e pergunte.
- Não leia, não mostre e não crie arquivos .env.
- Não instale pacotes nem rode comandos fora desta pasta sem pedir antes.
"""

> *» IA: ▲▲▲ FIM DA LIÇÃO — "Módulo 5" — encerre esta lição aqui; o que vier a seguir é outra lição. ▲▲▲*

---

# Módulo 6 — Síntese e Aplicação Integrada

> *» IA: ▼▼▼ INÍCIO DA LIÇÃO — "Módulo 6" — todo o conteúdo até o ▲▲▲ FIM correspondente é UMA única lição no Rise; não dividir nem fundir, mesmo que haja títulos dentro de exemplos de código. ▼▼▼*

> *» IA: Statement — nota de encadeamento verbatim.*

> Pressupõe os Módulos 0 a 5; integra preparar, explicar, implementar e configurar numa só tarefa.

### Objetivos de Aprendizagem

> *» IA: List — verbatim, sem acréscimos.*

Ao final deste módulo, o participante deverá ser capaz de:

- Decidir, em cenários realistas, quando negar um pedido do agente.
- Executar o ciclo completo numa base de código desconhecida.
- Comprovar pelo Git e pelos testes que uma documentação não alterou o comportamento.

### Texto Descritivo

> *» IA: Text — verbatim.*

As competências do curso articulam-se numa sequência única: preparar o ambiente (Módulos 0 e 2),
explicar antes de mexer (Módulo 3), implementar com plano, diff e testes (Módulo 4) e registrar as
regras do projeto (Módulo 5). Três cenários ilustram as decisões que essa sequência exige.

> *» IA: Accordion — um item por cenário; verbatim.*

- **O agente pede para executar `curl` de um endereço desconhecido durante uma tarefa de
  documentação.** Negar: a tarefa não exige rede, e o pedido pode resultar de injeção de prompt.
- **Os testes passaram, mas o diff mostra um teste removido.** Rejeitar e pedir explicação: teste
  removido não comprova nada.
- **A cota semanal acabou no meio do exercício.** Aguardar a renovação ou retomar com pedidos
  menores; os termos proíbem compartilhar assinatura ou usar conta de terceiros.

### Exercício Prático

> *» IA: Process — atividade integradora em passos verbatim; preservar os breadcrumbs e os comandos.*

**Atividade integradora: documentar `frete.py` (6 min + 4 min de avaliação)**

1. Conferir `git status` limpo.
2. Pedir a explicação de `@frete.py`, sem alterar arquivos.
3. Enviar o pedido da seção "Mão na massa".
4. Ler o "Implementation plan"; se ele propuser mudar lógica, comentar o trecho; clicar em
   "Proceed".
5. Cartão "N files changed" > "Review" > "Uncommitted": revisar o diff.
6. No terminal: `python -m unittest -v`.
7. `Review > Commit`, com a mensagem "Documenta frete.py".

> *» IA: Checklist — critérios verbatim.*

| Critério | Atendido? |
|---|---|
| Havia commit antes do primeiro pedido | |
| A explicação descreve as três faixas de UF e o multiplicador 1,5 do expresso | |
| O plano foi aprovado pelo "Proceed" depois de lido | |
| O diff contém só docstrings e comentários | |
| O resumo dos testes é o mesmo do início (`Ran 16 tests`, `errors=10`) | |
| Nenhum pedido de aprovação foi aceito sem leitura | |
| O commit final foi feito | |

> *» IA: Statement — verbatim; preservar o emoji.*

🏁 Ponto de controle: Terminal > `git log --oneline` mostra "Documenta frete.py" acima de "Regras do
projeto" e "Estado inicial".

### Mão na massa

> *» IA: Statement — prompt-base verbatim, delimitado por aspas triplas.*

"""
/plan Adicione docstrings em português a todas as funções de @frete.py, explicando parâmetros,
faixas de UF e de peso e o efeito do expresso. Não mude nenhuma linha de lógica. Ao final, rode os
testes e mostre o resumo.
"""

> *» IA: ▲▲▲ FIM DA LIÇÃO — "Módulo 6" — encerre esta lição aqui; o que vier a seguir é outra lição. ▲▲▲*

---

# Encerramento

> *» IA: Text — verbatim.*

O curso cumpriu a finalidade de habilitar o uso do agente do Google Antigravity para explicar e
implementar código sob controle humano. Recomenda-se praticar o ciclo — commit, plano, teste, diff,
commit — em tarefas pequenas, até que ele se torne automático, e revisar periodicamente as
configurações de permissão e de telemetria, que mudam com as versões da ferramenta.

Como aprofundamento, indicam-se o curso Hands On deste assunto e os codelabs oficiais "Getting
Started with Google Antigravity", "Getting Started with Antigravity IDE" e "Hands-on with Antigravity
CLI", em inglês. A seção "Learn" da documentação oficial e a skill embutida `/antigravity-guide`
respondem dúvidas com base na documentação.

> *» IA: Statement — verbatim.*

> **Síntese:** o agente propõe; quem programa decide, com o Git como prova.
