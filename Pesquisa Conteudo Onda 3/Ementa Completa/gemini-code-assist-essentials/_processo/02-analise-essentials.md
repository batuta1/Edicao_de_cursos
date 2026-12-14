# 02 — Análise crítica 360 do Essentials v1.0

Objeto base: Google Antigravity (sucessor do Gemini Code Assist para pessoas físicas) · Público:
desenvolvedores, estudantes de computação e profissionais de tecnologia (T4 e TE2) · Pré-requisitos
declarados: noções de programação · Trilha: Essentials.

## 1. Sumário Executivo

**Nota: 3/10.** A v1.0 acerta o nome do produto e a troca de marca, mas trata um agente que executa
comandos no computador do aluno como se fosse um gerador de texto, e deixa a segurança para o fim.

- **Recomenda o modo Turbo "para agilizar"** (Módulo 2), antes de qualquer menção a permissões. O
  Turbo desliga o sandbox e libera comandos e o sistema de arquivos inteiro [14]; houve apagamento
  de disco inteiro nesse modo [84]. É o erro mais grave da versão.
- **Segurança no último módulo** (Módulo 4), em dois parágrafos, sem sandbox, sem Git, sem injeção
  de prompt, sem telemetria. O aluno já terá rodado o agente três módulos antes.
- **Sem Módulo 0:** a idade mínima (18 anos), a exigência de conta pessoal (Workspace só tem
  "Starter Quota"), os requisitos de sistema, o Git e o Python não aparecem [9][13][44].
- **"Ao final, as alterações podem ser aceitas"**: não diz onde, como, nem que no App a revisão é
  feita via Git (aba Review, "Uncommitted", "Commit") e que "Discard unstaged changes" apaga sem
  confirmação [17].
- **Exercícios não executáveis sozinho:** "pedir a explicação de um arquivo do projeto" — qual
  projeto? Critérios "o arquivo foi criado" e "o agente respondeu" não verificam nada.
- **A tarefa observável fala em "em IDE"** e a v1.0 não menciona a extensão para VS Code, o diff
  inline com Accept/Reject nem o `autoAcceptOnChat` ligado por padrão [23].
- **Nada sobre verificação**, que é a tese da documentação oficial ("treat verification as part of
  the prompt") [40], nem sobre as evidências independentes (METR, DORA, Pearce, Perry).
- **Carga horária** de 90 min, abaixo da faixa do prompt-mestre (100–130 min).

## 2. Pontos Positivos

- Registro formal e impessoal correto para a trilha.
- Informa a sucessão Gemini Code Assist → Antigravity logo no primeiro parágrafo: o aluno que chega
  pelo nome antigo entende onde está.
- O exemplo de prompt do Módulo 3 ("Explain `@app.py`") é oficial [94] e introduz a menção com `@`.
- A progressão gerar → explicar → segurança cobre as duas ações da tarefa observável, ainda que na
  ordem errada.

## 3. Pontos Negativos e Gargalos

1. **Turbo recomendado** (Módulo 2) — risco real de perda de dados.
2. **Segurança tardia e rasa** (Módulo 4) — sem presets detalhados, Deny/Ask/Allow, sandbox, Git,
   injeção de prompt, incidentes, dados e telemetria, LGPD.
3. **Sem preparação** — idade, conta pessoal × Workspace, sistema operacional, Git, Python,
   instalação por sistema, onde ver a cota.
4. **Instalação vaga** ("baixa-se o instalador") — sem DMG/EXE/tar.gz, sem "Continue with Google",
   sem "What best describes your work?", sem "Add Folder" e "Local mode" [11][92].
5. **Revisão de alterações inexistente** — App (Review, Uncommitted, Commit, descarte sem
   confirmação) e VS Code (Accept/Reject, Alt+Enter, `autoAcceptOnChat`) [17][23][25].
6. **Falta o "em IDE"** — extensão para VS Code ausente.
7. **Sem plano antes do código** — `/plan`, "Implementation plan", comentários, "Proceed", Plan
   Review Policy [19][20].
8. **Sem verificação** — testes como laço do agente, "Check test files first", o agente pode afrouxar
   asserções [27][40].
9. **Explicar código raso** — só um prompt; faltam trecho (Quote, Ctrl/Cmd+L), arquivo, repositório,
   "não edite nada", conferir a explicação.
10. **Sem contexto do projeto** — AGENTS.md, GEMINI.md, regras, limites e descarte silencioso de regra
    inválida [16].
11. **Planos incompletos** — cota semanal sem número, modelo Hydrogen no gratuito, preços em reais,
    Claude só no Pro pago [7][8][58].
12. **Sem evidências** — o curso promete aceleração ("o agente acelera a programação") contra o
    estudo METR (−19%) e o "verification tax" do DORA [72][73].
13. **Exercícios sem material** — não há repositório de prática nem critério verificável.
14. **Sem "Mão na massa"** por módulo, exigida pelo prompt-mestre.
15. **Síntese vaga** — um critério ("o aplicativo funciona").

## 4. Matriz de Soluções e Melhorias

| # | Gargalo | Onde ocorre | Correção concreta | Prioridade |
|---|---|---|---|---|
| E1 | Turbo recomendado | Módulo 2 | Remover; no novo Módulo 2, tabela dos três presets com a regra "Turbo nunca neste curso" e o incidente do disco D: | Alta |
| E2 | Segurança tardia | Módulo 4 | Criar Módulo 2 "Segurança antes do primeiro uso", antes de qualquer pedido que altere arquivo: presets, Deny > Ask > Allow, sandbox, Git limpo, repositório descartável, injeção de prompt, Enable Telemetry, LGPD | Alta |
| E3 | Sem preparação | Antes do Módulo 1 | Criar Módulo 0: conta pessoal 18+, Workspace × pessoal, requisitos por sistema, `git --version`, `python --version`, instalação do App com rótulos oficiais, cota em Settings > Models | Alta |
| E4 | Instalação vaga | Módulo 2 → Módulo 0 | Passos por sistema (DMG/EXE/tar.gz), "Continue with Google", "Terms & Data Use", "New Project > Add Folder > Create", "Local mode" | Alta |
| E5 | Revisão inexistente | Módulo 2 → Módulo 4 | Seção "revisar antes de aceitar": aba Review do App e diff inline do VS Code, com o aviso do "Discard unstaged changes" e `autoAcceptOnChat = false` | Alta |
| E6 | Falta o "em IDE" | Módulos 3 e 4 | Instalação da extensão "Google Antigravity" no VS Code; Ctrl/Cmd+L sobre a seleção; Accept/Reject | Alta |
| E7 | Sem plano | Módulo 4 | `/plan`, "Implementation plan", comentários, "Proceed", Plan Review Policy em "Always Ask"; walkthrough | Alta |
| E8 | Sem verificação | Módulo 4 | Laço "teste primeiro → código → rodar testes"; revisar primeiro os arquivos de teste no diff [40] | Alta |
| E9 | Explicar raso | Módulo 3 | Três escalas (trecho, arquivo, repositório), pedido "não edite nada", conferir a explicação contra o código, docstrings sem mudar lógica | Média |
| E10 | Sem contexto do projeto | Novo Módulo 5 | AGENTS.md/GEMINI.md, `.agents/rules/`, onde conferir (`Customizations > Installed > Skills & Rules > Rules`), limites de 24.000 bytes e descarte silencioso | Média |
| E11 | Planos incompletos | Módulo 1 | Tabela de planos com fonte e data; aviso de que a cota gratuita não tem número publicado | Média |
| E12 | Sem evidências | Módulos 2 e 4 | Pearce (~40% vulnerável) e Perry no Módulo 2; METR (−19%), Google RCT (~21%) e DORA (amplificador, verification tax) no Módulo 4 | Média |
| E13 | Sem material | Todos | Repositório de prática próprio e testado (`materiais/pratica-antigravity.zip`), com defeito real e testes prontos | Alta |
| E14 | Sem "Mão na massa" | Todos | Prompt-base editável por módulo no roteiro Articulate | Média |
| E15 | Síntese vaga | Módulo 5 → 6 | Atividade integradora com o repositório de prática e tabela de critérios verificáveis (testes, diff, commit, explicação) | Alta |
| E16 | Carga horária | Identificação | Recalcular pela MET; alvo 100–130 min | Média |

## 5. Roadmap de Expansão

Cabem neste curso (como menção ou anexo): CLI `agy` (`agy -p`, modos com Shift+Tab, `/rewind`),
Antigravity IDE com Tab/Supercomplete, ligar um servidor MCP pronto, migração do Gemini CLI (`agy
plugin import gemini`), `/browser` para conferir no navegador.

Ficam para cursos seguintes ou para a ementa completa: subagentes, `/swarm`, `/teamwork`, `/boost`,
Remote Agents (pagos), hooks, skills e plugins próprios, SDK Python, Gemini Enterprise e
administração. Revisão e segurança de código gerado em profundidade ficam para o curso contextual da
TE2 (2027).

**Não verificado nesta auditoria:** nenhum rótulo de interface foi visto na tela; todos vêm da ajuda
em inglês e de codelabs. A herança do preset de permissão pela extensão do VS Code e a qualidade das
respostas em português não estão documentadas.
