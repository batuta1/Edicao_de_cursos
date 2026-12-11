# 02 — Análise crítica 360 da v1.0 (Hands-on)

Contexto: objeto base em `00-contornos.md`; trilha Hands-on; o aluno fez o Essentials e não programa.

## 1. Sumário Executivo

Nota: **1/10.** Três das quatro oficinas e o Projeto Final dependem de criar ou publicar um GPT, o que contas pessoais não fazem mais.

- A Oficina 3 cola YAML sem que o aluno saiba o que é. Além disso, ações não existem em plugins.
- A "carta de serviços de um município" não é fornecida. O aluno não tem o material, e o teste não tem gabarito.
- "Tarefa agendada" aparece sem dizer que é paga (ou limitada) e sem caminho.
- Falta a oficina de segurança. O curso publica com link um assistente sem testar o vazamento.
- "Se travar" tem uma linha só, e "Quer ir além?" tem um desafio só (o prompt-mestre pede três).
- A Parte dos Dez está incompleta ("…").

## 2. Pontos Positivos

- O problema "o setor responde as mesmas perguntas todo dia" é real para R5, F4 e J5.
- O teste na Prévia antes de cada mudança vira a regra de ouro, adaptada ao plugin ("testar em um novo chat").
- O encadeamento busca → planilha → texto → tarefa da Oficina 4 é um bom fluxo de ferramentas nativas.

## 3. Pontos Negativos e Gargalos

1. Criar e publicar um GPT é inviável (O1, O2 e o Projeto Final).
2. A ação com YAML não tem destino nem cabe no público (O3).
3. Não há material de prática nem gabarito.
4. Falta rota Free: plugin não existe no Free; Projeto existe.
5. Não há oficina de segurança nem teste de vazamento.
6. Na O4, a busca de feriados não tem conferência e a tarefa agendada não tem plano nem caminho.
7. A estrutura está incompleta: um desafio por oficina, Parte dos Dez com reticências, "Se travar" curto.
8. O Projeto Final só soma as oficinas e "publica com link", algo que contas pessoais não têm.

## 4. Matriz de Soluções e Melhorias

| # | Gargalo | Onde | Correção concreta | Prioridade |
|---|---|---|---|---|
| H1 | GPT inviável | O1, O2 | O1 = Projeto "Atendimento Vila Aurora" (todas as rotas). O2 = plugin com habilidade pelo `@plugin-creator` (Go+). Na rota Free, a O2 vira uma segunda instrução no Projeto | Alta |
| H2 | Ação com YAML | O3 | Remover. O3 vira "Teste de vazamento e blindagem". A integração aparece como app opcional (Google Drive) no plugin, e o 🤓 cita Sites/MCP | Alta |
| H3 | Sem material | Todas | Criar `materiais/curso-assistentes/` (carta, guia de estilo, comunicado com 6 violações, CSV de prazos) com gabaritos | Alta |
| H4 | Sem rota Free | Mapa e oficinas | Tabela de rotas logo no início; cada oficina indica a rota Free | Alta |
| H5 | Sem segurança | Nova O3 | Pôr um código interno fictício nas instruções, pedir para revelar e registrar o vazamento. Tirar o dado, repetir e conferir os controles de dados | Alta |
| H6 | O4 sem conferência | O4 | Gabarito dos feriados (BrasilAPI); análise do CSV com resultado esperado (4 prazos); bloco de escrita com o guia; tarefa agendada só na rota paga | Média |
| H7 | Estrutura incompleta | Todas | Três desafios por oficina; "Se travar" com 3 linhas; Parte dos Dez completa | Média |
| H8 | Projeto Final soma | PF | Missão "assistente de comunicados": habilidade de revisão + teste com o rascunho (6 violações) + agenda + ficha do assistente. Sem publicar com link | Média |

## 5. Roadmap de Expansão

- Neste curso: "Quer ir além?" com app do Google Drive no plugin, voz Live e imagem com Imagens 2.6.
- Fora: Sites + MCP (MCP com ChatGPT), Work (Agentes de IA), migração em massa (administradores).
- Não verificado: nomes exatos de botões do Criador de plugins e do editor visual (versão 26.1117.10607 do app para desktop).
