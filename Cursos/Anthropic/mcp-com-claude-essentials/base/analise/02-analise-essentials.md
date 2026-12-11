# 02 — Análise crítica 360: Essentials v1.0

Entrada: `01-v1-essentials.md` + `00-contornos.md`. Lida como texto de outra pessoa.

## 1. Sumário Executivo

Nota: **2/10**. A v1.0 tem o esqueleto certo (tipos → ligar → combinar → repetir), mas erra um fato
central e não entrega a competência da trilha.

- **Erro técnico grave:** afirma que o conector personalizado aceita servidor em localhost. A ajuda
  oficial diz o contrário: o acesso vem da nuvem da Anthropic, só na porta 443.
- **Sem Módulo 0 e sem planos:** o Free tem um conector personalizado só; Claude Code e tarefas
  agendadas são pagos. O exercício do Módulo 4 é impossível no Free.
- **Segurança ausente:** nada sobre permissões por ferramenta, modos de aprovação, injeção de prompt
  ou herança de permissões — antes de um módulo que manda "aprovar as ações".
- **Má prática ensinada:** "pedir a tarefa inteira de uma vez" sem plano nem conferência.
- **Ignora a interface atual:** `Configurações > Conectores` não existe; o caminho é
  `Personalizar > Conectores`, e desde 30/11/2026 `Plugins`.
- **O diferencial do curso não aparece:** Acesso às ferramentas, escolha entre conectores, limites,
  conferência por citações, `.mcp.json` com escopos.
- 90 min, abaixo da faixa 100–130 do prompt-mestre; sem "Mão na massa".

## 2. Pontos Positivos

- Progressão correta do mapa das peças para o fluxo repetível.
- Exercício de classificação remoto × local: barato e diretamente ligado à decisão mais comum.
- Fecha com atividade integradora de três conectores, que é a tarefa observável.

## 3. Pontos Negativos e Gargalos

1. Localhost como conector personalizado (falso).
2. Nenhum caminho de menu correto; nenhuma alternativa `Plugins`.
3. Sem plano/rota Free; tarefa agendada exigida.
4. Sem segurança antes do uso; "aprovar as ações" sem explicar o que aparece.
5. Combinar sem método: sem plano, sem nomear conector, sem conferência.
6. Sem Acesso às ferramentas e sem efeito do número de conectores no contexto.
7. Claude Code citado sem escopos, `.mcp.json` e aprovação de servidores do projeto.
8. Critérios de êxito vagos ("relatório gerado", "tarefa criada").
9. Encerramento genérico; síntese sem conteúdo.
10. Faltam Identificação completa (pré-requisitos de Claude Code e Construindo Servidores;
    instalação mínima).

## 4. Matriz de Soluções

| # | Gargalo | Onde | Correção concreta | Prioridade |
|---|---|---|---|---|
| E1 | Localhost como personalizado | M1 | Substituir pela regra oficial (nuvem da Anthropic, porta 443) e transformar em verdadeiro/falso no M3 | Alta |
| E2 | Sem Módulo 0 | Início | Criar Módulo 0: plano × recurso, superfícies, interface em transição, pasta de teste | Alta |
| E3 | Segurança tardia | M3 | Criar Módulo 2 antes de ligar: permissões por ferramenta, Manual/Auto/Skip, herança, trifeta letal, injeção, "Sempre perguntar" não cobre outra ferramenta | Alta |
| E4 | Caminhos errados | M2 | Usar `Personalizar > Conectores` (ou `Plugins`) e `"+" > Conectores > Gerenciar conectores`; Desktop `Settings… > Developer > Edit Config` | Alta |
| E5 | Combinar sem método | M3 | Método em cinco passos: plano antes de agir, nomear conector, aprovar escrita, pedir lista de ferramentas usadas, conferir na fonte | Alta |
| E6 | Acesso às ferramentas ausente | M3 | Tabela oficial dos três modos e exercício de escolha | Alta |
| E7 | Tarefa agendada exigida | M4 | Exercício de associação (Projeto / tarefa agendada / `.mcp.json` / plugin); tarefa agendada só como opção Pro+ | Média |
| E8 | Claude Code raso | M4 | `claude mcp add --transport http`, escopos local/projeto/usuário, `/mcp`, aprovação do `.mcp.json` | Média |
| E9 | Critérios vagos | Todos | Gabarito objetivo em cada exercício | Média |
| E10 | Sem erros comuns | M2 | Exemplo aplicado: localhost, porta, "Você já tem um conector com esta URL", editar = remover e adicionar, JSON inválido, logs | Média |
| E11 | Fora da faixa 100–130 | Geral | Seis módulos + síntese; recalcular na MET | Média |

## 5. Roadmap de Expansão

- Cabe aqui: limites técnicos (~150.000 caracteres, 240 s); Research chama conectores sem aprovação
  adicional; transferência de arquivos (beta); conectores interativos; comparação com ChatGPT;
  critério Claude × n8n/Zapier; administração Team/Enterprise em um parágrafo.
- Fica para Segurança em MCP: envenenamento de ferramenta, rug pull, cadeia de suprimentos.
- Fica para Multiagentes: subagentes e orquestração.

Não verificado (sem conta): rótulos exatos da interface pt-BR; seletor Manual/Auto/Skip no chat
clássico.
