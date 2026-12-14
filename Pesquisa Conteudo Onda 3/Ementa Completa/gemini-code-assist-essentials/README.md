# gemini-code-assist-essentials

Curso **Google Antigravity: Programar com o Agente de IA do Google** (registro no catálogo
`gemini-code-assist-essentials`, Onda 3, ranking #40, 76 pontos; par Hands On produzido na mesma
rodada), gerado em 13–14/12/2026 com a skill `criar-ementa-curso` a partir do conteúdo bruto em
`Pesquisa Conteudo Onda 3/conteudo-bruto/gemini-code-assist-essentials/` (prompt 02). Duas trilhas:
Essentials (129 min) e Hands-on (88 min). É o último curso das trilhas T4 (posição 7) e TE2
(posição 8).

**Por que o nome mudou:** o Gemini Code Assist e o Gemini CLI deixaram de atender contas pessoais em
18/06/2026, e as edições Standard e Enterprise não são vendidas desde 09/10/2026; o Google indica o
Antigravity como substituto. O curso foi refocado no substituto (como o dos GPTs na Onda 2); o
registro no catálogo não muda. "Antigravity" é o nome oficial; "agente" diz o que ele faz de
diferente; "do Google" mantém o elo com o nome antigo.

## Produtos

| Arquivo | O que é |
|---|---|
| [ementa.md](ementa.md) | Ementa consolidada (217 min no total) |
| [roteiros/roteiro-essentials.md](roteiros/roteiro-essentials.md) | Roteiro final Essentials (Módulos 0–6), com sugestões de print, objetivos e habilidades |
| [roteiros/roteiro-hands-on.md](roteiros/roteiro-hands-on.md) | Roteiro final Hands-on (4 oficinas, Projeto Final, Parte dos Dez) |
| [roteiros/roteiro-articulate-essentials.md](roteiros/roteiro-articulate-essentials.md) | Versão Rise 360 do Essentials (breadcrumbs, cues `» IA:`, ▼▼▼/▲▲▲, "Mão na massa" por módulo) |
| [roteiros/roteiro-articulate-hands-on.md](roteiros/roteiro-articulate-hands-on.md) | Versão Rise 360 do Hands-on, com três desafios por oficina e gabarito do Projeto Final |
| [materiais/pratica-antigravity.zip](materiais/pratica-antigravity.zip) | Repositório de prática fictício e descartável (vai ao Rise como Download) |
| [materiais/pratica-antigravity/](materiais/pratica-antigravity/) | O mesmo conteúdo, aberto: `romanos.py` com defeito real, `de_romano` vazia com 10 testes, `frete.py` legado, requisitos |
| [materiais/AGENTS-modelo.md](materiais/AGENTS-modelo.md) | Modelo de regras do projeto (Essentials M5, Oficina 4) |
| [materiais/gabarito-antigravity.zip](materiais/gabarito-antigravity.zip) | Gabarito das Oficinas 2–3 e do Projeto Final (Download "abra só depois de tentar") |
| [materiais/gabarito/](materiais/gabarito/) | O mesmo conteúdo, aberto |
| [carga-horaria/met-tabela.md](carga-horaria/met-tabela.md) | Tabela MET (cópia da skill) |
| [carga-horaria/carga-horaria-essentials.md](carga-horaria/carga-horaria-essentials.md) | 17 atividades, 129 min, 34% teoria / 66% prática |
| [carga-horaria/carga-horaria-hands-on.md](carga-horaria/carga-horaria-hands-on.md) | 11 atividades, 88 min, 9% / 91% |

## Processo (não é entregável)

| Arquivo | O que é |
|---|---|
| [_processo/00-contornos.md](_processo/00-contornos.md) | Objeto base, nome, ações, públicos, superfícies, segurança, materiais, fronteiras |
| [_processo/01-v1-essentials.md](_processo/01-v1-essentials.md) | Versão 1.0 do Essentials |
| [_processo/01-v1-hands-on.md](_processo/01-v1-hands-on.md) | Versão 1.0 do Hands-on |
| [_processo/02-analise-essentials.md](_processo/02-analise-essentials.md) | Auditoria (nota 3/10), matriz E1–E16 |
| [_processo/02-analise-hands-on.md](_processo/02-analise-hands-on.md) | Auditoria (nota 2/10), matriz H1–H13 |

Cada achado tem destino declarado na seção "Rastreabilidade da auditoria" ao fim de cada roteiro final.

## Decisões de design

- **Segurança antes do primeiro pedido:** Módulo 2 do Essentials e passos 1–3 da Oficina 1. Regras
  fixas: repositório descartável, commit antes de cada pedido, Request Review com sandbox, Plan
  Review Policy "Always Ask", `antigravity.autoAcceptOnChat = false`, telemetria desligada, nunca
  Turbo. Os incidentes reais (disco D: apagado em Turbo; injeção de prompt corrigida em 2026) são o
  argumento.
- **Duas superfícies:** o App (onde preset, sandbox, plano, walkthrough e aba Review estão
  documentados com nome exato) e a extensão do VS Code (o "em IDE" da tarefa observável: Ctrl/Cmd+L e
  Accept/Reject inline). CLI só no Essentials M5 e em desafios; Web (paga) e Antigravity IDE só
  citadas.
- **Material próprio em vez de repositórios externos:** o aluno não abre código de terceiros no
  primeiro contato com um agente que lê e executa, e os gabaritos foram testados aqui. Gilded Rose,
  calendar-app-lab e Exercism ficam como continuação.
- **Testes com `unittest`:** nada a instalar além de Python 3.10+.
- **Verificação como tese:** teste primeiro, revisar os arquivos de teste antes do código no diff
  (regra oficial "Check test files first"), e as pesquisas (Google RCT −21%, METR +19%, DORA
  "verification tax") apresentadas como divergentes.
- **Carga horária:** Hands-on em 60–90 min, como pedido nesta rodada (o prompt-mestre prevê 90–120);
  a Preparação foi incorporada à Oficina 1.

## Testes feitos (13/12/2026, Python 3.14, Windows)

- `pratica-antigravity`: `python -m unittest -v` → `Ran 16 tests`, `FAILED (errors=10)` (situação
  inicial proposital); `para_romano(4)` = "IIII", `(1994)` = "MDCCCCLXXXXIIII", negativos = "".
  Fluxo `git init`/`add`/`commit` e `git status` limpo depois dos testes (o `.gitignore` cobre
  `__pycache__/`, `.venv/` e `.env`).
- Gabarito sobre cópia limpa: `Ran 33 tests`, `OK`. Os 9 testes de caracterização do frete passam
  também no `frete.py` original; os 3 da regra nova falham nele, como esperado. Ida e volta
  `de_romano(para_romano(n)) == n` para 1..3999 confirmada (desafio 2 da Oficina 3).
- Os ZIPs foram extraídos e conferidos.

## O que não foi verificado (pendente de validação humana)

Nenhum fluxo foi executado no Antigravity (sem acesso à ferramenta nesta rodada). Todos os rótulos
vêm da ajuda oficial em inglês ou de codelabs, consultados em 13/12/2026.

1. **Extensão do VS Code e permissões:** se a extensão herda o preset Request Review do App (o README
   da CLI diz que App e CLI sincronizam permissões; a extensão não é citada). A Oficina 3 instrui o
   aluno a conferir pelo Git de qualquer forma.
2. **Regra Deny `read_file(.env)`:** o formato `ação(alvo)` e a lista Deny estão na ajuda, mas o
   botão para criar a regra em `Settings > General > Global Permissions` e se o alvo `.env` é aceito
   assim não foram vistos.
3. **Respostas em português** e cumprimento do AGENTS.md ("responda em português", rodar testes sem
   pedir): não documentado; testar antes de gravar.
4. **Cota gratuita** sem número publicado: medir quanto os exercícios consomem (pesquisa: "about 20
   agent requests/day", só fonte de terceiro).
5. **Cartão no plano gratuito:** nenhuma página pede, mas não há texto oficial dizendo "sem cartão".
6. **`/antigravity-guide` e `/grill-me`** no App (listados na referência da CLI e na folha de
   atalhos); usados no Essentials M1 e em desafios.
7. **Prompt de aprovação na CLI:** "press Y" (quickstart) × opções numeradas (página de modos).
8. **Nome atual do artefato "task list"**; o curso usa só "Implementation plan" e "Walkthrough".
9. **Atalhos:** Ctrl/Cmd+J (terminal do App), Ctrl/Cmd+/ (seletor de modelo), Ctrl/Cmd+L.
10. **Mensagem de erro do Gemini CLI após 18/06/2026** — não usada no curso (só fonte secundária).
11. **Preços:** Pro em dólar (US$ 19,99) só em fonte secundária — o curso usa os preços em reais da
    página oficial do Google (13/12/2026); reconferir perto da publicação.
12. **Se desligar "Enable Telemetry" tira os dados do treinamento:** os termos não dizem; o curso
    registra essa incerteza.
13. **Arquivo de exclusão (.aiexclude) e aviso de citação de código com licença:** não encontrados
    no Antigravity; o curso não os menciona como recurso.
14. **Instabilidade:** presets fundidos em 08/12/2026 (v2.39.0), modelos Gemini 4 e menus mudam
    semana a semana; reconferir todos os breadcrumbs perto da publicação.
15. **Diferença de requisito:** App macOS 13+ × IDE macOS 12+; o curso usa o do App.

## Próximos passos (fora desta skill)

Carregar no Articulate o `promptArticulate.md` do projeto + `roteiros/roteiro-articulate-<trilha>.md`
(anexando `materiais/pratica-antigravity.zip`, `materiais/AGENTS-modelo.md` e
`materiais/gabarito-antigravity.zip` como Download) → gerar o curso → verificação visual → exportar
SCORM → revisar com a skill `revisar-curso-scorm`. Avisar a equipe: o curso "Cursor" da trilha também
precisa de revisão (o app foi renomeado Grok Build em 30/11/2026, segundo a pesquisa).
