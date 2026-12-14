# 00 — Contornos do curso

## Objeto base

**Google Antigravity: Programar com o Agente de IA do Google** — implementar e explicar código com o
agente do Google Antigravity, no aplicativo para desktop (Antigravity App) e na extensão "Google
Antigravity" para VS Code, com revisão humana de cada alteração.

- Registro no catálogo: `gemini-code-assist-essentials` (nível Essentials; par Hands On na mesma
  rodada). Onda 3, ranking #40, 76 pontos.
- **Por que o nome mudou.** Desde 18/06/2026 as extensões do Gemini Code Assist e o Gemini CLI
  deixaram de atender contas pessoais (edição gratuita, Google AI Pro e Ultra); o Google indica a
  migração para o Antigravity [1][3][4]. As edições Standard e Enterprise não são vendidas a novos
  clientes desde 09/10/2026 [2]. Um curso com "Gemini Code Assist" no título ensinaria uma ferramenta
  que o público-alvo (pessoa física) não consegue mais usar. O Gemini Code Assist entra só como
  histórico e como referência para quem ainda o tem pela empresa.
- **Nome escolhido:** "Google Antigravity: Programar com o Agente de IA do Google". "Antigravity"
  é o nome oficial atual [10][11]; "agente" descreve o que a ferramenta faz de diferente de um
  autocompletar [39]; "do Google" mantém o vínculo com o registro do catálogo. Títulos das trilhas:
  Essentials — "Plano de Aula — Google Antigravity: Programar com o Agente de IA do Google
  (Essentials)"; Hands-on — "Google Antigravity Para Leigos — Curso Hands-on".

## Tarefa observável e ações

"Implementar e explicar código com o assistente em IDE." Decomposição (seção 13.0 do conteúdo
bruto):

| Ação | O que inclui | Onde é ensinada |
|---|---|---|
| A1 Preparar | instalar, entrar com conta pessoal, abrir o projeto, configurar permissões e dados | Essentials M0, M2; Hands-on Preparação, Oficinas 1 e 3 |
| A2 Implementar | pedir função/arquivo, pedir plano e aprovar, revisar diff, aceitar ou rejeitar, rodar testes, desfazer | Essentials M4; Hands-on Oficinas 2 e 3 |
| A3 Explicar | explicar trecho, arquivo e repositório; documentar; explicar bug | Essentials M3; Hands-on Oficinas 1 e 4 |

## Público

- T4 — Programação com IA (posição 7, a última; antes: ChatGPT CODEX - Hands On): desenvolvedores e
  estudantes de computação.
- TE2 — Programação assistida e agentes de código (posição 8, a última; antes: ChatGPT CODEX - Hands
  On): profissionais de tecnologia e engenharia que programam no trabalho.
- Público técnico: código, comandos de terminal, arquivos de regras e diffs fazem parte do corpo do
  curso (regra de profundidade do briefing). Arquitetura interna, SDK, administração e faturamento
  em nuvem ficam fora.

## Pré-requisitos e recursos

- Noções de programação: ler e rodar um programa simples em Python, usar o terminal e o Git no
  básico (`git init`, `git add`, `git commit`, `git status`, `git diff`).
- Conta Google **pessoal** e idade mínima de **18 anos** [9]. Contas Google Workspace recebem só a
  "Antigravity Starter Quota", limitada e não ampliável [13].
- Plano gratuito (Individual): todos os recursos, cota semanal sem número publicado, só o modelo
  Gemini 4 Hydrogen, Tab ilimitado [7][8]. Nenhuma página oficial pede cartão no gratuito, mas não há
  texto oficial dizendo "sem cartão" [VERIFICAR] [7][8][9].
- Sistema: macOS 13+, Windows 10 64-bit+ ou Linux glibc 2.28+ para o App [44]; VS Code 1.90+ para a
  extensão [23]. Sandbox do terminal no Windows só no Windows 11 24H2 com a atualização de agosto de
  2026 ou posterior [15].
- Git e Python 3.10+ instalados (Python para os exercícios; Node.js não é exigido) [35].
- Interface e documentação **só em inglês** [2.3 do bruto]; o curso dá os nomes em inglês e explica
  em português.
- Hands-on: o aluno terá feito o Essentials deste assunto.

## Configuração

- Autoinstrucional: sim, nas duas trilhas. Nenhum passo depende de instrutor.
- Carga horária alvo: Essentials 100–130 min (4 a 6 módulos + Módulo 0 + Síntese); Hands-on
  60–90 min (Preparação dentro da Oficina 1, 4 oficinas + Projeto Final), conforme o pedido desta
  rodada. Estouro da MET é reportado, não escondido.
- Sem capturas de tela no roteiro Articulate (breadcrumbs `App > Menu > Opção`).

## Superfícies usadas e por quê (decisão)

- **Antigravity App** (desktop) é a superfície principal: é onde a documentação descreve com nome
  exato o preset de permissão (`Settings > General > Global Permissions > Permission Preset`), o
  sandbox ligado por padrão, o plano com "Proceed", o walkthrough, a aba Review baseada em Git e a
  opção "Enable Telemetry" [11][14][15][17][19][36].
- **Extensão "Google Antigravity" para VS Code** cumpre o "em IDE" da tarefa observável: chat com
  Ctrl/Cmd+L sobre a seleção e diff inline com "Accept"/"Reject" [23][25]. Usada no Essentials M3–M4
  e na Oficina 3. A extensão instala o backend local `agy`; App e CLI compartilham o motor e
  sincronizam preferências e permissões [45] — se a extensão herda o preset do App não está escrito
  [VERIFICAR].
- **CLI `agy`**: apresentada no Essentials M5 (instalação, `agy -p`, modos), como desafio no
  Hands-on. **Web** (Remote Agents) exige plano pago: só citada. **Antigravity IDE** autônoma: citada
  (Tab/Supercomplete), sem exercício.

## Segurança (eixo do curso)

O agente roda comandos de verdade. Houve apagamento de disco em modo Turbo (nov-dez/2025) [84] e
injeção de prompt corrigida em 2026 [82]. Regras fixas dos exercícios: repositório de prática
descartável e fictício; Git limpo (commit) antes de cada pedido; preset **Request Review**; sandbox
ligado; Plan Review Policy em "Always Ask"; `antigravity.autoAcceptOnChat` em `false` no VS Code
[23]; nunca Turbo nem `--dangerously-skip-permissions` [42]; desligar "Enable Telemetry" antes de
abrir código próprio [36][43]; nada de dado pessoal real (LGPD).

## Material-fonte

`Pesquisa Conteudo Onda 3/conteudo-bruto/gemini-code-assist-essentials/ConteudoBruto_gemini-code-assist-essentials.txt`
(pesquisa de 13/12/2026; numeração de fontes [n] da seção 20) e os PDFs da mesma pasta (DORA 2025,
DORA ROI 2026, METR, Google RCT, Peng, Pearce, Perry). Tudo o que lá está como [VERIFICAR] ou NÃO
ENCONTRADO vai para as pendências do README. Os rótulos de interface vêm da ajuda em inglês ou de
codelabs; nenhum foi visto na tela por esta equipe.

## Materiais de prática (criados e testados nesta rodada)

- `materiais/pratica-antigravity/` (+ `.zip`): repositório fictício em Python, sem dependências
  (`unittest`). `romanos.py` com defeito real em `para_romano` (4 → "IIII", 1994 →
  "MDCCCCLXXXXIIII", negativos → ""), `de_romano` não implementada com 10 testes prontos, `frete.py`
  legado sem testes e `docs/requisitos-frete.md`. Situação inicial conferida: 16 testes, 6 passam,
  10 erros.
- `materiais/gabarito/` (+ `.zip`): solução de referência; 33 testes passam (Python 3.14, Windows,
  13/12/2026). Os 9 testes de caracterização do frete passam também no código original.
- `materiais/AGENTS-modelo.md`: arquivo de regras para a Oficina 4.
- Escolha: material próprio em vez dos repositórios externos sugeridos (calendar-app-lab, Gilded
  Rose, Exercism), para o aluno não abrir código de terceiros no primeiro contato com um agente que
  lê e executa (risco de injeção de prompt) e para que os gabaritos fossem testados aqui. Os
  externos entram como desafio opcional.

## Fronteiras (o que NÃO é deste curso)

Claude Code, Cursor (renomeado Grok Build em 30/11/2026 [68]), GitHub Copilot e Codex — só
comparação; Vibe Coding/Replit/Bolt/v0; Gemini Chat e Workspace; construir servidores MCP (aqui só
ligar um pronto, citado); revisão, testes e segurança em profundidade (curso da TE2 em 2027 — aqui o
básico: ler o diff, rodar os testes, não aceitar às cegas); Gemini API, AI Studio e Firebase Studio.
