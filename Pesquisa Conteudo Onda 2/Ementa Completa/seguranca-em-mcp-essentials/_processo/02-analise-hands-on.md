# 02 — Análise crítica 360 do Hands-on v1.0

Objeto base: riscos e salvaguardas de conectores MCP · Público: T3, T6, T14, J5, sem programação ·
Pré-requisitos: MCP - Essentials e o Essentials deste assunto · Trilha: Hands-on.

## 1. Sumário Executivo

**Nota: 1/10.** Três das quatro oficinas são inviáveis ou perigosas para o público, e uma descreve um
recurso que não existe no produto indicado.

- Oficinas 1 e 2 exigem terminal e `uvx` (o público não programa; o MCP-Scan hoje é Snyk Agent Scan).
- Oficina 3 manda instalar um servidor vulnerável e "atacar": risco real à máquina do aluno, sem
  ambiente isolado e sem gabarito.
- Oficina 4 atribui o Modo de Bloqueio ao Claude: o recurso é do ChatGPT
  (`Configurações > Segurança > Segurança avançada`); no Claude não há equivalente com esse nome.
- Nenhum problema real, material de prática, critério de êxito ou rota por plano.

## 2. Pontos Positivos

- Intenção de prática concreta.
- Tom em 2ª pessoa adequado.

## 3. Pontos Negativos e Gargalos

1. Linha de comando (O1, O2) fora do público.
2. Ataque com servidor vulnerável (O3) sem isolamento.
3. Recurso atribuído ao produto errado (O4).
4. Nada sobre o inventário dos conectores que o aluno já tem.
5. Nada sobre a trifeta nem a regra de dois.
6. Sem material de prática com injeção controlada.
7. Sem avaliação de servidor antes de instalar.
8. Projeto Final vazio; Parte dos Dez com um item.
9. Sem rota para quem só tem Claude ou só ChatGPT, nem para plano gratuito.
10. 80 min, fora da faixa.

## 4. Matriz de Soluções e Melhorias

| # | Gargalo | Onde | Correção concreta | Prioridade |
|---|---|---|---|---|
| H1 | Preparação | Antes da O1 | Escolher rota (Claude, ChatGPT ou as duas); abrir a planilha/documento de anotações; baixar os três materiais | Alta |
| H2 | Terminal | O1 | Substituir por inventário dos conectores pela interface (`Personalizar > Conectores`; `Configurações > Plugins`) e classificação na trifeta | Alta |
| H3 | Ataque inseguro | O2 | Substituir por injeção controlada: documento fictício colado numa conversa **sem conectores**; leitura de descrição de ferramenta envenenada (sem instalar) | Alta |
| H4 | Produto errado | O3 | Rota Claude: liga/desliga por conversa, "Sempre perguntar", modo Manual; rota ChatGPT: Permissões e Modo de Bloqueio (contas elegíveis) | Alta |
| H5 | Scanner | O4 | Substituir por avaliação de servidor sem instalar: registro oficial + NVD + roteiro oficial; parecer curto | Alta |
| H6 | Projeto Final | PF | Plano de salvaguardas para o cenário do escritório (inventário, trifeta, regra de dois, três ataques, salvaguardas por camada, configuração aplicada) | Alta |
| H7 | Gabaritos e Se travar | Todas | Gabaritos nos materiais; tabelas de tropeços; três desafios por oficina | Média |
| H8 | Planos | Todas | O2, O4 e PF sem plano; O1 e O3 com rota gratuita | Alta |
| H9 | Carga | Todas | 90–120 min | Média |

## 5. Roadmap de Expansão

| Tópico | Destino |
|---|---|
| Snyk Agent Scan e MCP Inspector | Desafio opcional da O4, só para quem usa terminal (T6) |
| Desafio de injeção no navegador (Lakera) | Fora: acesso sem login não confirmado |
| Configuração gerenciada do Claude Code (managed-mcp) | Menção na Parte dos Dez; curso de Claude Code |
