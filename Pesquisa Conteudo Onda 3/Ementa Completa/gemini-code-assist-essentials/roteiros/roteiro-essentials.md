# Google Antigravity: Programar com o Agente de IA do Google — Roteiro Final (Essentials)

**Público-Alvo:** desenvolvedores e estudantes de computação (trilha T4 — Programação com IA,
posição 7 de 7) e profissionais de tecnologia e engenharia que programam no trabalho (trilha TE2 —
Programação assistida e agentes de código, posição 8 de 8).

**Objetivo Geral:** capacitar o participante a utilizar o agente do Google Antigravity, no aplicativo
para desktop e na extensão para VS Code, para explicar e implementar código com segurança: preparar o
ambiente com permissões revisadas e Git limpo, pedir explicações sem alterar arquivos, conduzir uma
implementação por plano, diff e testes, e registrar as regras do projeto para o agente.

**Pré-requisitos:** ler e executar um programa simples em Python; usar o terminal e o Git no básico
(`git init`, `git add`, `git commit`, `git status`, `git diff`); conta Google pessoal de pessoa
maior de 18 anos.

> Nota de nomenclatura: o Gemini Code Assist deixou de atender contas pessoais em 18/06/2026; o
> curso, registrado no catálogo como `gemini-code-assist-essentials`, ensina o sucessor indicado pelo
> Google, o Google Antigravity [1][4].

## Estrutura do Curso

- **Nível 0 — Preparação:** Módulo 0.
- **Nível 1 — Fundamentos:** Módulos 1 (o que é o agente) e 2 (segurança antes do primeiro uso).
- **Nível 2 — Execução:** Módulos 3 (explicar), 4 (implementar com verificação) e 5 (configurar o
  agente para o projeto).
- **Síntese:** Módulo 6.
- **Material de prática:** `materiais/pratica-antigravity.zip` (repositório fictício e descartável,
  com testes) e `materiais/gabarito-antigravity.zip`.

Carga horária: 129 minutos (ver `carga-horaria/carga-horaria-essentials.md`), sem contar o download e
a instalação do aplicativo.

Fonte de todos os rótulos de interface: ajuda oficial em inglês e codelabs oficiais, consultados em
13/12/2026 (números entre colchetes = fontes da seção 20 do conteúdo bruto). A interface e a ajuda
existem só em inglês; os nomes são mantidos em inglês e explicados em português.

---

## Módulo 0 — Preparação e Verificação Inicial

### Conta, plano e computador

- **📸 Sugestão de Prints:** tela de login do Antigravity App com os botões "Continue with Google" e
  "Use Business Account" visíveis; em seguida, a tela "What best describes your work?" com a opção
  "Software Engineering" destacada.

O Antigravity exige uma **conta Google pessoal** e idade mínima de **18 anos** ("Antigravity is
unavailable to users under 18") [9]. Contas Google Workspace (e-mail de domínio próprio, inclusive de
empresa de uma pessoa só) recebem apenas a "Antigravity Starter Quota", limitada e não ampliável
[13]. O plano gratuito (Individual) dá acesso a todos os recursos e superfícies, com uma cota de
trabalho do agente renovada semanalmente, sem número publicado, e apenas o modelo Gemini 4 Hydrogen
[7][8]. Tarefas mais complexas consomem mais cota [8]; por isso os exercícios do curso são pequenos.

| Item | Requisito | Como conferir |
|---|---|---|
| Sistema (App) | macOS 13+, Windows 10 64-bit+ ou Linux com glibc 2.28+ (ex.: Ubuntu 20+) [44] | Configurações do sistema |
| Git | qualquer versão atual | `git --version` |
| Python | 3.10 ou superior | `python --version` (Windows) ou `python3 --version` (macOS/Linux) |
| VS Code (Módulos 3 e 4) | 1.90 ou superior [23] | `code --version` ou Help > About |
| Node.js | não exigido neste curso [35] | — |

Instalação do aplicativo [11][92]:

1. Baixar em `antigravity.google/download` o instalador do sistema: `.dmg` (macOS), `.exe` x64 ou
   ARM64 (Windows) ou `.tar.gz` (Linux).
2. macOS: abrir o DMG e arrastar Antigravity para Applications. Windows: executar o instalador e
   seguir o assistente. Linux: `tar -xzf Antigravity.tar.gz` e depois `./Antigravity`.
3. Abrir o aplicativo e escolher "Continue with Google"; concluir o login no navegador e clicar em
   "Open Antigravity".
4. Em "What best describes your work?", escolher "Software Engineering"; confirmar "Terms & Data
   Use".

Preparação do repositório de prática (fictício e descartável): descompactar
`pratica-antigravity.zip` numa pasta de trabalho e, no terminal, dentro de `pratica-antigravity`,
executar `git init`, `git add .` e `git commit -m "Estado inicial"`.

> Solução de problemas: login recusado ou conta "inelegível" — conferir se a conta é pessoal e não
> Workspace [13]; `git commit` pede identidade — executar `git config --global user.name "Nome"` e
> `git config --global user.email "email"`; `python` não encontrado no macOS/Linux — usar `python3`.

### Pílula Hands-on (6 min)

Na pasta `pratica-antigravity`, executar `python -m unittest -v` (ou `python3 -m unittest -v`) e
`git status`. Critério de êxito: o resumo mostra `Ran 16 tests` e `FAILED (errors=10)` — situação
inicial proposital, descrita no README do repositório — e `git status` informa que não há nada a
commitar.

## Descrição

- **Objetivos da Aula:** apresentar os requisitos de conta, plano e sistema e preparar o repositório
  de prática sob controle de versão.
- **Habilidades Esperadas:** verificar sozinho se uma conta e uma máquina atendem aos requisitos e
  deixar qualquer pasta de projeto com Git limpo antes de abri-la num agente.

---

## Módulo 1 — Do Gemini Code Assist ao Antigravity: o que é um agente de código

### Autocompletar, assistente e agente

- **📸 Sugestão de Prints:** página `antigravity.google/docs/overview/` com a lista de superfícies
  (App, Web, CLI, extensões, SDK); diagrama do loop do agente em cinco passos.

Um **autocompletar** sugere o próximo trecho enquanto se digita. Um **agente de IA**, na definição do
Google, "pairs a reasoning model with tools": combina um modelo de raciocínio com ferramentas que
leem arquivos, editam código, executam comandos e abrem o navegador [39]. O agente trabalha em
ciclo — reunir contexto, escolher o próximo passo, chamar uma ferramenta, ler a saída, corrigir —
"until verification passes, then summarizes the diff for your review" [39]. Analogia formal: um
estagiário com acesso ao computador, que pede autorização antes de ações sensíveis e entrega um
relatório ao fim.

**Fio condutor — o agente age.** Diferentemente de um chat, o agente altera arquivos e executa
comandos reais. Esse conceito será retomado no Módulo 2 (permissões e sandbox) e no Módulo 4
(revisão e testes).

Linha do tempo essencial: Duet AI for Developers (2023) → Gemini Code Assist (abril de 2024) →
edição gratuita para pessoas físicas (fevereiro de 2025) → Gemini CLI (junho de 2025) → lançamento do
Google Antigravity (18/11/2025) → Antigravity 2.0, CLI e SDK (19/05/2026) → fim do Gemini Code Assist
e do Gemini CLI para contas pessoais (18/06/2026) → fim da venda das edições Standard e Enterprise
(09/10/2026) [1][2][4][6][51][53][54][56]. Os arquivos de configuração ainda ficam em pastas
chamadas `~/.gemini/`, e o arquivo `GEMINI.md` continua sendo lido [5][16].

| Superfície | O que é | Plano |
|---|---|---|
| Antigravity App | aplicativo para desktop com projetos, agentes, terminal, Git e revisão | todos |
| Extensões | "Google Antigravity" para VS Code, JetBrains, Visual Studio, Zed, Xcode, Eclipse | todos |
| Antigravity CLI (`agy`) | agente no terminal | todos |
| Antigravity IDE | editor autônomo com Tab/Supercomplete | todos |
| Antigravity Web | agentes remotos na nuvem | só Google AI Pro ou Ultra |
| SDK Python | construir agentes próprios | fora do escopo |

Todas as superfícies usam o mesmo "agent harness" — o motor comum do agente [10].

| Plano | O que muda no Antigravity | Preço no Brasil (13/12/2026) |
|---|---|---|
| Individual (gratuito) | cota semanal; Gemini 4 Hydrogen; Tab ilimitado | R$ 0 [7] |
| Google AI Plus | mesma cota do gratuito | R$ 24,99/mês [8][58] |
| Google AI Pro | cota renovada a cada 5 horas e limite semanal maior; Gemini 4 Neon, Claude Sonnet 5.5 e Opus 5.5 (só no pago, não no teste) | R$ 96,99/mês [7][58] |
| Google AI Ultra | maiores cotas | R$ 779,90 ou R$ 999,90/mês [58] |

O curso inteiro é executável no plano gratuito. Preços, modelos e cotas mudam com frequência [8].

### Pílula Hands-on — Knowledge Check (4 min)

Para cada situação, indicar se é possível e com qual plano: (a) conta de e-mail da empresa (Google
Workspace) para estudar em casa; (b) Gmail pessoal, sem pagar, para usar o agente no VS Code;
(c) estudante de 17 anos; (d) usar o modelo Claude Opus 5.5; (e) usar agentes remotos no navegador.

**Gabarito:** (a) só a "Starter Quota" limitada — recomenda-se conta pessoal [13]; (b) sim, plano
gratuito [7][23]; (c) não, idade mínima de 18 anos [9]; (d) Google AI Pro pago ou Ultra [7];
(e) Google AI Pro ou Ultra [11].

## Descrição

- **Objetivos da Aula:** distinguir autocompletar, assistente e agente; situar o Antigravity na
  história do Gemini Code Assist; apresentar superfícies e planos.
- **Habilidades Esperadas:** escolher a superfície e o plano adequados a uma situação real e
  reconhecer documentação e tutoriais obsoletos do Gemini Code Assist.

---

## Módulo 2 — Segurança Antes do Primeiro Uso

### Permissões, sandbox e Git

- **📸 Sugestão de Prints:** `Settings > General > Global Permissions` com "Permission Preset" aberto
  e "Request Review" selecionado; `Settings > Account` com a chave "Enable Telemetry" desligada.

Retomando o fio condutor: como o agente age, o primeiro controle é decidir **o que ele pode fazer sem
perguntar**. No App, isso se faz em `Settings > General > Global Permissions > Permission Preset`
[14]:

| Preset | Comandos de terminal | Arquivos | Uso neste curso |
|---|---|---|---|
| Request Review (padrão) | no sandbox quando disponível; fora dele, pede aprovação | pasta do projeto e temporárias | **obrigatório** |
| Auto | avalia os comandos fora do sandbox e pergunta se forem arriscados | pasta do projeto | não usar |
| Turbo | sem sandbox, sem perguntar | sistema de arquivos inteiro | **nunca** |

As regras individuais seguem o formato `ação(alvo)` em três listas — Deny, Ask e Allow — com
precedência "Deny > Ask > Allow": uma proibição sempre vence [14]. O **sandbox do terminal** é um
isolamento do sistema operacional que limita o que um comando pode ler, gravar e acessar na rede;
bloqueia por padrão chaves SSH, arquivos `.env` e credenciais do Git, e vem ligado no App [15].
Cumpre registrar uma limitação: no Windows, o sandbox exige Windows 11 24H2 com a atualização de
agosto de 2026 ou posterior; sem ele, no Request Review, cada comando pede aprovação [14][15].

Dois incidentes reais justificam a regra. Em novembro de 2025, um usuário relatou que o agente, em
modo Turbo, executou `rmdir /s /q d:\` ao limpar um cache e apagou a unidade D: inteira, sem passar
pela Lixeira [84]. Entre janeiro e abril de 2026, pesquisadores demonstraram **injeção de prompt** —
texto malicioso escondido em arquivos que o agente lê — capaz de executar código mesmo no modo de
segurança da época; a falha foi corrigida em 28/02/2026 [82]. O repositório oficial adverte: "AI
coding agents are known to have certain security risks, including autonomous code execution, data
exfiltration, prompt injection, and supply chain risks." [45] Daí as quatro regras do curso: abrir
só repositórios confiáveis; **commit antes de cada pedido**, para que toda alteração possa ser vista
e desfeita; preset Request Review com sandbox ligado; nunca Turbo nem `--dangerously-skip-permissions`
[42].

### Dados e privacidade

Nos planos pessoais (gratuito, Plus, Pro, Ultra), as interações podem ser usadas para avaliar e
melhorar produtos do Google, com possível revisão humana ("Google employees and contractors may
access, view, review and use Interactions") [43]. A opção para desligar fica em `Settings > Account >
Enable Telemetry` e vale também para a CLI [36]. Mesmo desligada, "Google still uses your data to
provide the service" [43]; se o desligamento exclui os dados do treinamento de modelos, os termos não
dizem [86]. Recomenda-se: desligar a telemetria antes de abrir código próprio; nunca levar ao agente
dados pessoais reais (CPF, nomes de clientes, bases de produção), em atenção à LGPD (Lei
13.709/2018); código da empresa apenas com autorização e, de preferência, por conta empresarial, que
não usa as interações para esse fim por padrão [13][43].

Evidência independente: no estudo "Asleep at the Keyboard?", cerca de 40% de 1.689 programas
gerados por um assistente de código eram vulneráveis [78]; no estudo de Perry et al., quem usou
assistente escreveu código menos seguro e confiou mais na sua segurança [79].

### Pílula Hands-on (6 min)

No App: abrir `Settings` (Ctrl+, ou Cmd+,); conferir `General > Global Permissions > Permission
Preset = Request Review`; definir `General > Plan Review Policy = Always Ask`; desligar `Account >
Enable Telemetry`. Critério de êxito: os três valores conferidos e anotados.

### Avaliação (4 min)

O agente propõe executar `rm -rf build/` fora do sandbox. O que acontece em cada preset? **Gabarito:**
Request Review pede aprovação; Auto avalia e, se considerar arriscado, pergunta; Turbo executa sem
perguntar [14]. Conclusão: no curso, apenas Request Review.

## Descrição

- **Objetivos da Aula:** explicar presets, regras Deny/Ask/Allow, sandbox, injeção de prompt e uso
  de dados; justificar o Git limpo antes de cada pedido.
- **Habilidades Esperadas:** configurar sozinho o App em modo seguro e decidir quando um pedido de
  aprovação deve ser negado.

---

## Módulo 3 — Explicar Código Sem Alterar Nada

### Três escalas: trecho, arquivo e repositório

- **📸 Sugestão de Prints:** VS Code com `romanos.py` aberto, a função `para_romano` selecionada e o
  painel do Antigravity à direita mostrando a seleção anexada pelo Ctrl+L; no App, uma resposta com
  um trecho selecionado e o botão "Quote" visível.

Explicar é a ação mais segura do curso, porque não exige alteração de arquivo — desde que isso seja
dito ao agente. Não existe um comando "Explain" dedicado: explica-se por pedido, com contexto [33].
A **menção** (`@`) anexa um arquivo, uma pasta ou uma regra ao pedido; a **citação** ("Quote", ou
Ctrl+L / Cmd+L) anexa um trecho selecionado [33]. Exemplos oficiais: "Explain `@app.py`" [94];
"Explain this codebase to me, including its overall architecture" [95].

Na extensão para VS Code: `VS Code > Extensions`, procurar "Google Antigravity" (publicada pelo
Google), "Install"; clicar no ícone do Antigravity na barra lateral para entrar; selecionar o código
e pressionar Ctrl+L (Cmd+L no macOS) para anexá-lo ao chat [23]. No App: `New Project > Add Folder`,
escolher `pratica-antigravity`, "Create", e "Local mode" no primeiro pedido [11].

| Escala | Pedido-modelo | O que conferir |
|---|---|---|
| Trecho | seleção + "Explique este trecho linha a linha. Não altere arquivos." | a explicação cita as variáveis reais |
| Arquivo | "Explique `@romanos.py`: entradas, saídas, casos que podem falhar. Não altere arquivos." | os casos de falha existem no código |
| Repositório | "Explique este projeto: objetivo, arquivos, como rodar os testes. Não altere arquivos." | o comando de teste citado funciona |

Recomenda-se conferir toda explicação contra o código: o agente "can write plausible code that breaks
at runtime" [40], e o mesmo vale para explicações plausíveis. O critério objetivo de que nada mudou é
o Git: após o pedido, `git status` continua limpo. Documentar (docstrings, README) é explicar por
escrito, mas altera arquivos: será feito no Módulo 6, com revisão de diff.

### Pílula Hands-on (6 min)

Com o repositório de prática aberto (App ou VS Code), pedir: "Explique `@romanos.py` em português:
o que cada função faz, que valores ela devolve para 4, 9 e 1994, e se existe algum defeito. Não
altere nenhum arquivo." Critério de êxito: a resposta aponta que `para_romano` não usa a regra da
subtração (4 vira "IIII", 1994 vira "MDCCCCLXXXXIIII") e que `de_romano` não está implementada; `git
status` continua limpo.

## Descrição

- **Objetivos da Aula:** pedir explicações nas três escalas com menção e citação, delimitando que
  nada seja alterado.
- **Habilidades Esperadas:** entender sozinho um código que não escreveu, com apoio do agente, e
  provar pelo Git que a explicação não alterou o projeto.

---

## Módulo 4 — Implementar com Plano, Diff e Testes

### O ciclo seguro de implementação

- **📸 Sugestão de Prints:** cartão "Implementation plan" no App com um comentário anexado e o botão
  "Proceed"; aba Review em "Uncommitted" com dois arquivos alterados; no VS Code, um bloco de diff
  inline com os botões "Accept" e "Reject".

Retomando o fio condutor: como o agente age, cada implementação percorre seis etapas. (1) **Commit
antes.** (2) **Plano:** `/plan <tarefa>` faz o agente explorar o código e redigir um "Implementation
plan" revisável; com a Plan Review Policy em "Always Ask", ele para até o clique em "Proceed";
trechos do plano podem ser comentados antes [19][20]. (3) **Teste primeiro:** dar ao agente "a local
way to check its work, such as unit tests"; se não houver teste, pedir primeiro o teste [27].
(4) **Implementação**, com aprovação dos comandos pedidos. (5) **Revisão do diff** — comparação linha
a linha entre antes e depois. (6) **Testes e commit.** Ao fim, o agente entrega um "Walkthrough" com
"Changes Made" e "Validation Results" [21].

Onde revisar:

| Superfície | Onde ver | Como aceitar ou rejeitar | Como desfazer |
|---|---|---|---|
| App | aba Review, comparação "Uncommitted" [17] | via Git: "Stage change", "Commit" | `git restore <arquivo>`; o botão "Discard unstaged changes" apaga sem confirmação, inclusive arquivos novos [17] |
| VS Code | diff inline no arquivo [23][25] | "Accept"/"Reject" por bloco; Alt+Enter / Alt+Shift+Enter (Option no macOS); "Accept all"/"Reject all" | Ctrl+Z / Cmd+Z desfaz a decisão |
| CLI | "Accept this file edit?" [26] | 1 = aceitar, 2 = rejeitar | `/rewind` desfaz as alterações após o ponto escolhido [29] |

> ⚠️ No VS Code, por padrão, enviar uma nova mensagem aceita as alterações pendentes
> (`antigravity.autoAcceptOnChat = true`) [23]. Recomenda-se mudar para `false` em Settings (Ctrl+, /
> Cmd+,), procurando "antigravity.autoAcceptOnChat".

Regra da documentação oficial: "Check test files first when reviewing a diff" — o agente pode
afrouxar ou apagar asserções para que os testes passem [40].

### O que dizem as pesquisas

Os resultados divergem e dependem do contexto. Um estudo controlado do Google com 96 engenheiros
mediu redução de cerca de 21% no tempo da tarefa [76]; o estudo METR, com 16 desenvolvedores
experientes em projetos próprios, mediu 19% **mais** tempo com IA, embora os participantes
acreditassem ter ganhado cerca de 20% [73]. O DORA 2025 descreve a IA como "amplificador" das
práticas existentes [71], e o relatório de 2026 nomeia o "verification tax", o tempo gasto
verificando código gerado [72]. Depreende-se que a verificação é parte do trabalho, não sobra.

### Pílula Hands-on (6 min)

Analisar o diff abaixo, proposto pelo agente para corrigir `para_romano`, e decidir o que aceitar.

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

**Gabarito:** em `romanos.py` foram adicionadas duas linhas (pares 900 e 400) — correção parcial,
pois faltam 90, 40, 9 e 4. Em `tests/test_para_romano.py` uma asserção exata foi trocada por
`assertTrue`, que aceita qualquer texto não vazio: o teste foi afrouxado. Decisão: rejeitar o bloco do
teste e pedir a correção completa sem mexer nos testes existentes.

## Descrição

- **Objetivos da Aula:** apresentar o ciclo commit → plano → teste → implementação → diff → testes e
  as formas de revisar e desfazer em cada superfície.
- **Habilidades Esperadas:** conduzir sozinho uma implementação por plano e testes e recusar uma
  alteração que afrouxa um teste.

---

## Módulo 5 — Configurar o Agente para o Projeto

### Regras, terminal e modelos

- **📸 Sugestão de Prints:** `Customizations > Installed > Skills & Rules > Rules` listando o
  AGENTS.md; terminal com `agy --version` e o seletor de modo da CLI na barra de status.

Repetir as mesmas instruções em todo pedido é ineficiente. O Antigravity lê **regras**: instruções
permanentes em `AGENTS.md` ou `GEMINI.md` na raiz do projeto, tratados como Markdown simples e sempre
ativos, ou em `.agents/rules/*.md` com gatilhos [16]. O `AGENTS.md` é lido também por outras
ferramentas (GitHub Copilot, Codex; o Claude Code pode lê-lo no lugar do CLAUDE.md) [65][66].
Limites: até 24.000 bytes por arquivo; regra com cabeçalho inválido é "silently discarded" —
descartada sem aviso [16]. Onde conferir: no App, `Customizations > Installed > Skills & Rules >
Rules`; na extensão, menu "…" do painel > `Customizations > Rules` [16].

A **CLI** leva o mesmo agente ao terminal. Instalação: `curl -fsSL
https://antigravity.google/cli/install.sh | bash` (macOS/Linux) ou `irm
https://antigravity.google/cli/install.ps1 | iex` (PowerShell); conferência com `agy --version`
[11]. Modos alternados com Shift+Tab (default, accept-edits, auto, plan); `agy -p "pergunta"`
responde uma vez e sai; `/usage` mostra a cota; `/rewind` desfaz [26][29][30]. Se aparecer "agy:
command not found", a pasta de instalação não está no PATH [31]. Quem migra do Gemini CLI converte
extensões com `agy plugin import gemini` [5].

**Modelos e cota:** o seletor de modelo fica abaixo da caixa de mensagem (Ctrl+/ ou Cmd+/) [37][38];
no gratuito, só Gemini 4 Hydrogen. O consumo aparece em `Settings > Models` [36]. Servidores MCP
prontos — conexões padronizadas com ferramentas externas — entram por `Customizations > Installed >
MCP Servers` e começam no nível Ask [34]; construí-los é assunto de outro curso.

### Pílula Hands-on (6 min)

Copiar `materiais/AGENTS-modelo.md` para a raiz de `pratica-antigravity` com o nome `AGENTS.md`,
fazer commit e conferir a regra em `Customizations > Installed > Skills & Rules > Rules`. Pedir:
"Quais regras você deve seguir neste projeto?" Critério de êxito: o AGENTS.md aparece na lista e a
resposta, em português, cita o comando de teste e a proibição de afrouxar testes.

## Descrição

- **Objetivos da Aula:** apresentar regras de projeto, CLI, modelos, cota e MCP pronto.
- **Habilidades Esperadas:** escrever sozinho um AGENTS.md que torne o agente previsível e conferir
  que ele foi carregado.

---

## Módulo 6 — Síntese e Aplicação Integrada

### Discussão orientada (8 min)

- **📸 Sugestão de Prints:** aba Review mostrando apenas docstrings adicionadas em `frete.py`; terminal
  com o resumo dos testes idêntico ao inicial.

Retomam-se as competências: preparar (Módulos 0 e 2), explicar (Módulo 3), implementar com
verificação (Módulo 4) e configurar (Módulo 5). Três cenários para análise: (a) o agente pede para
executar `curl` de um endereço desconhecido durante uma tarefa de documentação — negar, porque a
tarefa não exige rede e pode ser injeção de prompt; (b) os testes passaram, mas o diff mostra um teste
removido — rejeitar e pedir explicação; (c) a cota semanal acabou no meio do exercício — aguardar a
renovação ou retomar com pedidos menores, sem trocar para conta de terceiros (os termos proíbem
compartilhar assinatura [43]).

### Atividade integradora (6 min + 4 min de avaliação)

No repositório de prática: (1) commit; (2) pedir a explicação de `@frete.py` sem alterar arquivos;
(3) pedir `/plan Adicione docstrings em português a frete.py, sem mudar nenhuma linha de lógica`;
(4) comentar o plano se ele propuser mudar lógica; "Proceed"; (5) revisar o diff; (6) rodar os
testes; (7) commit com a mensagem "Documenta frete.py".

| Critério | Atendido? |
|---|---|
| Havia commit antes do primeiro pedido | |
| A explicação descreve as três faixas de UF e o multiplicador 1,5 do expresso | |
| O plano foi aprovado pelo "Proceed" depois de lido | |
| O diff contém só docstrings e comentários | |
| O resumo dos testes é o mesmo do início (`Ran 16 tests`, `errors=10`) | |
| Nenhum pedido de aprovação foi aceito sem leitura | |
| O commit final foi feito | |

## Descrição

- **Objetivos da Aula:** integrar preparação, explicação, implementação verificada e configuração.
- **Habilidades Esperadas:** executar sozinho o ciclo completo numa base de código desconhecida,
  deixando um histórico Git que prove cada passo.

---

## Encerramento

O curso cumpriu a finalidade de habilitar o uso do agente do Google Antigravity para explicar e
implementar código sob controle humano. Recomenda-se praticar o ciclo — commit, plano, teste, diff,
commit — em tarefas pequenas, até que ele se torne automático.

Como aprofundamento, indica-se o Hands On deste assunto e os codelabs oficiais "Getting Started with
Google Antigravity", "Getting Started with Antigravity IDE" e "Hands-on with Antigravity CLI" [92][93]
[94], em inglês. A seção "Learn" da documentação oficial e a skill embutida `/antigravity-guide`
respondem dúvidas a partir da documentação [10][30].

> **Síntese:** o agente propõe; quem programa decide, com o Git como prova.

---

## Rastreabilidade da auditoria

| Achado | Destino |
|---|---|
| E1 Turbo recomendado | Módulo 2 (tabela de presets; "nunca") |
| E2 Segurança tardia | Módulo 2, antes do primeiro pedido |
| E3 Sem preparação | Módulo 0 |
| E4 Instalação vaga | Módulo 0, passos por sistema |
| E5 Revisão inexistente | Módulo 4, tabela por superfície |
| E6 Falta o "em IDE" | Módulos 3 e 4 (extensão VS Code) |
| E7 Sem plano | Módulo 4 |
| E8 Sem verificação | Módulo 4 e Pílula do diff |
| E9 Explicar raso | Módulo 3 (três escalas) |
| E10 Sem contexto do projeto | Módulo 5 |
| E11 Planos incompletos | Módulo 1 |
| E12 Sem evidências | Módulos 2 e 4 |
| E13 Sem material | Módulo 0 (`pratica-antigravity.zip`) |
| E14 Sem "Mão na massa" | Roteiro Articulate (um prompt-base por módulo) |
| E15 Síntese vaga | Módulo 6 |
| E16 Carga horária | 129 min |

Decisões conscientes: a Antigravity IDE e o Tab/Supercomplete são citados no Módulo 1, sem
exercício, porque a página da extensão do VS Code não documenta Tab [23] e o curso evita uma terceira
instalação. A versão Web fica só citada (plano pago). Subagentes, `/swarm`, hooks, skills e SDK
ficam fora (roadmap da auditoria).
