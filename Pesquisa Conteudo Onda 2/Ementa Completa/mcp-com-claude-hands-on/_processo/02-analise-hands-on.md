# 02 — Análise crítica 360: Hands-on v1.0

Entrada: `01-v1-hands-on.md` + `00-contornos.md`. Lida como texto de outra pessoa.

## 1. Sumário Executivo

Nota: **1,5/10**. A sequência de oficinas é boa (bancada → pesquisa → dados → repetição), mas
nenhum passo é executável sozinho e a Oficina 4 é impossível no Free.

- "Instale o servidor Filesystem" sem dizer como, onde fica o arquivo, que Node.js precisa, nem como
  conferir.
- Sem material de prática: "planilha" não existe; sem gabarito numérico.
- Free tem um conector personalizado só: as Oficinas 1 e 3 juntas quebram no Free.
- Nenhum momento de segurança: o aluno dá a um assistente acesso de escrita a uma pasta e lê um
  arquivo de terceiros sem nenhuma armadilha de treino.
- Tarefa agendada roda na nuvem; com pasta local precisa de "Exigir este computador" — não dito.
- Sem "O Problema", "O que você vai usar", "Se travar" nem "Quer ir além?" (três desafios).
- 90 min; o prompt-mestre pede 90–120 com oficinas de tempo semelhante.

## 2. Pontos Positivos

- Servidores reais e sem login (Microsoft Learn, IBGE), testados.
- O fluxo da Oficina 3 é um problema real e verificável (vendas por mil habitantes).
- O Projeto Final já aponta para a tarefa observável.

## 3. Pontos Negativos e Gargalos

1. Instalação vaga do Filesystem (Windows × macOS; JSON com barras duplas; reinício completo).
2. Conector personalizado sem passo a passo e sem a regra da porta 443.
3. Sem rota Free.
4. Sem material e sem gabarito.
5. Sem segurança (escrita em pasta, injeção em arquivo).
6. Oficina 4 dependente de plano pago e de comportamento remoto não explicado.
7. Sem troubleshooting (servidor não aparece, ENOENT, logs, conector duplicado).
8. Parte dos Dez com cinco dicas soltas.
9. Projeto Final sem critério objetivo.

## 4. Matriz de Soluções

| # | Gargalo | Onde | Correção concreta | Prioridade |
|---|---|---|---|---|
| H1 | Filesystem vago | O1 | Passos por sistema: `Settings… > Developer > Edit Config`, JSON completo para Windows e macOS, versão fixada `@2.4.1`, Node.js 24+, fechar o app por completo, ponto de controle em `"+" > Conectores` | Alta |
| H2 | Personalizado sem passo a passo | O1 | `Personalizar > Conectores` (ou `Plugins`) `> "+" > Adicionar conector personalizado`, URL exata, "Sem login" | Alta |
| H3 | Sem rota Free | O1, O3, O4, PF | Free: remover Microsoft Learn antes de adicionar IBGE; Projeto no lugar de Claude Code; busca na web no Projeto Final | Alta |
| H4 | Sem material | Preparação | Pasta `curso-mcp` com `vendas-t3-2026.csv` e `nota-do-fornecedor.txt`; gabarito com Censo 2022 | Alta |
| H5 | Sem segurança | O2, O3 | O2: permissão de escrita e Acesso às ferramentas antes do pedido; O3: injeção na nota do fornecedor, negar o movimento | Alta |
| H6 | Agendamento frágil | O4 | Trocar a O4 por "Leve o fluxo para o Claude Code" (`.mcp.json`, escopo de projeto, `/mcp`); tarefa agendada vira desafio Pro+ com a ressalva "Exigir este computador" | Alta |
| H7 | Sem troubleshooting | Todas | "Se travar" com os erros oficiais: JSON, ENOENT/APPDATA, logs, "Você já tem um conector com esta URL", porta, Free com um conector | Alta |
| H8 | Parte dos Dez fraca | Final | Dez dicas com fonte | Média |
| H9 | Projeto Final vago | PF | Missão com três tipos de conector e checklist de seis itens verificáveis | Média |
| H10 | Estrutura do prompt-mestre | Todas | 🎯 🧰 👐 ✅ 🚑 🚀 em todas as oficinas; tempos 17–23 min | Média |

## 5. Roadmap de Expansão

- Cabe como desafio: tarefa agendada (Pro+); DeepWiki/Context7 no `.mcp.json`; servidor de feriados
  do aluno como conector; Gmail com "Sempre perguntar" para rascunho.
- Fica fora: construir servidor (Construindo Servidores MCP); auditoria de servidor (Segurança em
  MCP).

Não verificado: comportamento real do Claude diante da nota com injeção; rótulos do diálogo de
aprovação de ferramentas locais; Filesystem sem Node.js via extensão de desktop (nome da extensão não
encontrado).
