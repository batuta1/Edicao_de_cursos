# 02 — Análise crítica 360 do Hands-on v1.0

Objeto base: Google Antigravity · Público: desenvolvedores, estudantes e profissionais de tecnologia
(T4 e TE2), já com o Essentials · Pré-requisitos declarados: Antigravity instalado, conta Google ·
Trilha: Hands-on.

## 1. Sumário Executivo

**Nota: 2/10.** O tom leve está certo, mas o curso ensina exatamente os hábitos que a documentação
oficial e os incidentes conhecidos mandam evitar.

- **A regra de ouro é o oposto do correto** ("deixe o agente trabalhar; ele sabe o que faz"). A
  documentação diz o contrário: "monitor and verify all actions taken by the agent" [45].
- **Oficina 2 manda ligar o Turbo** e a Parte dos Dez repete ("use o Turbo", "confie no agente").
- **"Aprove tudo"** na Oficina 1: aprovação às cegas é o que o preset Request Review existe para
  impedir.
- **Nenhuma oficina tem Git**: sem commit antes, não há como desfazer nem como usar a aba Review
  ("Uncommitted") [17].
- **Critérios de êxito inverificáveis**: "o agente explicou", "o README existe", "o app funciona".
- **Não há material de prática**: o aluno gera um app novo do zero, então não pratica explicar código
  que não escreveu nem corrigir bug real; e "Build a TODO list app" consome cota sem ensinar revisão.
- **Sem testes** em nenhum momento, embora "rodar os testes" seja a verificação básica pedida no
  briefing.
- **"Em IDE" ausente**: tudo no App; a extensão do VS Code não aparece.
- **Oficinas sem "O que você vai usar"**, sem "Se travar" e sem "Quer ir além?" (três desafios,
  pelo prompt-mestre).
- **Projeto Final** sem missão concreta ("um app à sua escolha") e com um só item na checklist.

## 2. Pontos Positivos

- Tom em 2ª pessoa, frases curtas, coerente com a trilha.
- Usa prompts oficiais dos codelabs ("Write a simple python script to fetch web page text", "Explain
  `@app.py`", "Generate a README file for this project.") [11][94].
- A sequência criar → explicar → documentar cobre as duas ações do verbo da tarefa observável.

## 3. Pontos Negativos e Gargalos

1. Regra de ouro perigosa e Turbo recomendado (introdução, Oficina 2, Parte dos Dez).
2. "Aprove tudo" (Oficina 1).
3. Sem Git antes de cada pedido e sem caminho de desfazer.
4. Sem material de prática com defeito real e testes prontos.
5. Sem testes como critério de êxito.
6. Sem a extensão do VS Code; sem diff inline; `autoAcceptOnChat` ligado por padrão ignorado [23].
7. Sem plano antes de implementar (`/plan`, comentários, "Proceed") [19].
8. Sem arquivo de regras (AGENTS.md) e sem teste das travas (Deny, sandbox) [14][16].
9. Sem preparação: telemetria, preset, Plan Review Policy, pasta descartável.
10. Oficinas incompletas (sem 🧰, 🚑, 🚀 com três desafios).
11. Projeto Final vago; checklist de um item.
12. Parte dos Dez com três itens, dois deles perigosos.
13. Pedidos que gastam muita cota (app inteiro com banco de dados) num plano cuja cota gratuita não
    tem número publicado [8].

## 4. Matriz de Soluções e Melhorias

| # | Gargalo | Onde | Correção concreta | Prioridade |
|---|---|---|---|---|
| H1 | Regra de ouro e Turbo | Introdução, Oficina 2, Parte dos Dez | Nova regra de ouro: "o agente propõe, você decide: commit antes, diff e testes depois"; Turbo citado só como proibido no curso | Alta |
| H2 | Aprove tudo | Oficina 1 | Ler cada pedido de aprovação; aprovar só comandos que o aluno entende; a primeira oficina não altera arquivo | Alta |
| H3 | Sem Git | Todas | Passo fixo "commit antes" no começo de cada oficina; `git status`/`git diff` no fim; desfazer com `git restore` | Alta |
| H4 | Sem material | Todas | `materiais/pratica-antigravity.zip` (romanos e frete, 16 testes, 6 passam e 10 falham de propósito) e gabarito testado (33 testes) | Alta |
| H5 | Sem testes | Oficinas 2–4, Projeto Final | "Deu certo?" medido por `python -m unittest -v` e pelo diff dos arquivos de teste | Alta |
| H6 | Sem "em IDE" | Oficina 3 | Oficina no VS Code com a extensão, `autoAcceptOnChat = false`, Ctrl/Cmd+L, Accept/Reject por bloco | Alta |
| H7 | Sem plano | Oficina 2 | `/plan` + comentário no plano + "Proceed" | Alta |
| H8 | Sem regras e travas | Oficina 4 | AGENTS.md do modelo + regra Deny para `.env` + pedido-isca | Média |
| H9 | Sem preparação | Oficina 1 | Passos de preparação: Request Review, Plan Review Policy "Always Ask", Enable Telemetry desligado, pasta descartável com commit | Alta |
| H10 | Oficinas incompletas | Todas | Estrutura completa com 🧰, 🚑 (2–3 linhas) e 🚀 (três desafios com validação) | Média |
| H11 | Projeto Final vago | Projeto Final | Missão "frete grátis no código legado": explicar, caracterizar com testes, implementar, documentar, revisar e commitar; checklist de 7 itens | Alta |
| H12 | Parte dos Dez | Parte dos Dez | Dez hábitos reais (commit antes, Request Review, testes primeiro no diff, `/plan`, "não edite nada", `@`, AGENTS.md, `/rewind`, cota, telemetria) | Média |
| H13 | Cota | Todas | Pedidos pequenos e focados; aviso de cota; Settings > Models para ver o consumo | Média |

## 5. Roadmap de Expansão

No curso, como desafio opcional: CLI `agy` (`agy -p "Explain the architecture of this codebase"`),
`/goal` para gerar testes, `/browser`, repositórios públicos sugeridos pela pesquisa (calendar-app-lab,
Gilded Rose em pt-BR, Exercism roman-numerals).

Fora: subagentes, `/swarm`, Remote Agents, hooks, skills e plugins próprios, MCP (só citado), SDK.

**Não verificado:** os rótulos vêm da ajuda em inglês; nenhum fluxo foi executado no Antigravity por
esta equipe (sem acesso à ferramenta nesta rodada). A extensão do VS Code herdar o preset do App e o
formato exato da regra Deny para `.env` precisam de conferência.
