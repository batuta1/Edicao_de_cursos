# 02 — Análise crítica 360 do Hands-on v1.0

Objeto base: apps e plugins do ChatGPT · Público: T3 · Pré-requisitos: MCP - Essentials, ChatGPT
Chat - Essentials, Essentials deste assunto · Trilha: Hands-on.

## 1. Sumário Executivo

**Nota: 1,5/10.** Duas das quatro oficinas são impossíveis para o público (Developer Mode obsoleto;
servidor personalizado restrito a administradores de empresa), e nenhuma tem problema real,
material de prática ou gabarito.

## 2. Pontos Positivos

- A sequência conectar → pedir → fluxo segue a tarefa observável.
- Tom em 2ª pessoa adequado.

## 3. Pontos Negativos e Gargalos

1. Oficina 1 (Developer Mode) descreve interface antiga e é desnecessária.
2. Oficina 4 (servidor MCP) inacessível a planos pessoais.
3. "Resuma meus arquivos" expõe todo o Drive pessoal: sem arquivo de teste, sem conta de teste.
4. Sem permissões, sem aprovação de ações, sem teste de injeção de prompt.
5. Sem ação de escrita: a tarefa observável pede "executar um fluxo".
6. Sem conferência no serviço de origem, sem desfazer, sem desconectar.
7. Sem gabaritos, "Se travar" e desafios.
8. Projeto Final vazio; Parte dos Dez com um item.
9. 80 min, fora da faixa.

## 4. Matriz de Soluções e Melhorias

| # | Gargalo | Onde | Correção concreta | Prioridade |
|---|---|---|---|---|
| H1 | Preparação | Antes da O1 | Conta Google só para o curso; criar o documento "Pauta – Semana de Planejamento" com o texto fornecido; conferir plano | Alta |
| H2 | Developer Mode | O1 | Substituir por instalar o plugin Google Drive e conectar a conta de teste | Alta |
| H3 | Pedido amplo | O1 | Pedir só a pauta, com `@`, e conferir a fonte | Alta |
| H4 | Segurança | Nova O2 | Permissões "Perguntar sempre"; teste com a injeção escondida na pauta; Memória e treinamento | Alta |
| H5 | Ação de escrita | Nova O3 | Criar os 4 eventos na Agenda Google aprovando um a um; conferir na Agenda; excluir um e recriar | Alta |
| H6 | Servidor MCP | O4 → desafio | Servidor personalizado vira desafio "se você tem Business/Enterprise" (OpenAI Docs MCP, sem login) | Alta |
| H7 | Nova O4 | O4 | Seu primeiro plugin com o Plugin Creator (Go+): habilidade "resumo da semana" | Média |
| H8 | Projeto Final | PF | Fluxo semana organizada com checklist, nenhum e-mail enviado, permissões revertidas | Alta |
| H9 | Gabaritos e Se travar | Todas | Gabarito da pauta; tabelas com problemas da ajuda oficial; três desafios | Média |
| H10 | Carga | Todas | 90–120 min | Média |

## 5. Roadmap de Expansão

| Tópico | Destino |
|---|---|
| Pesquisa aprofundada com o Drive | Desafio da O1 |
| Tarefa acionada por evento (Gmail) | Desafio da O4 |
| Servidor próprio publicado (curso Construindo Servidores MCP) | Desafio da O4, só Business/Enterprise |
