# Ementa — Multiagentes: coordenação de múltiplos agentes de IA

## Identificação

| Campo | Definição |
|---|---|
| Curso | Multiagentes: coordenação de múltiplos agentes de IA |
| Natureza | Curto, autoinstrucional; Essentials conceitual e Hands-on prático |
| Trilhas | Essentials e Hands-on |
| Carga horária total | 228 minutos (3 h 48 min): Essentials 132 min + Hands-on 96 min |
| Público-alvo | Usuários avançados de IA, analistas, automadores e profissionais de tecnologia; o Essentials é acessível a quem não programa |
| Pré-requisitos | Agentes de IA — Essentials; noções de MCP e de workflows são desejáveis. Para o Hands-on, Multiagentes — Essentials |
| Recursos necessários | Essentials: apenas o curso. Hands-on: Claude Code em plano Pro ou superior (terminal ou app Desktop), conta n8n (Cloud ou self-hosted), chave de API de provedor de modelo de linguagem com limite de gasto, Gilded Rose Refactoring Kata e amostra de tickets do dataset Bitext |
| Material-fonte | Pesquisa de conteúdo bruto de 18/11/2026: documentação oficial do Claude Code e do n8n, estudos da Anthropic, do Google Research e MAST (NeurIPS 2025), OWASP Top 10 for Agentic Applications 2026 |
| Encaixe no catálogo | T3 — Agentes e MCP (posição 9); T6 — Construindo com MCP (posição 6); TE5 — Integração, MCP e automação de TI (posição 8) |

## Objetivo Geral

Capacitar o participante a projetar e supervisionar uma equipe de agentes de IA com papéis definidos: decidir, com base em critérios e evidências, quando a divisão do trabalho compensa; decompor o objetivo; atribuir papéis com contratos de entrada e saída e critérios de parada; coordenar a execução com aprovação humana nas ações consequentes; e avaliar o resultado contra um gabarito e contra um agente único. O produto final é uma central de triagem multiagente no n8n, documentada, medida e acompanhada de recomendação fundamentada.

## Competências a Desenvolver

Concluído o curso, o participante deverá demonstrar capacidade de:

1. Diferenciar os padrões de coordenação (agente único, pipeline, paralelização, supervisor/trabalhador, roteador, avaliador, enxame e escalonamento humano) e decidir, por critérios e evidências, se uma tarefa justifica vários agentes.
2. Especificar papéis por meio de cartão de papel, contrato de entrada e saída e critério de parada, e implementá-los como subagentes no Claude Code e como especialistas (AI Agent Tool) no n8n.
3. Aplicar menor privilégio e aprovação humana por ferramenta às ações com efeito, verificando pelo resultado observável que nada ocorre sem aprovação.
4. Avaliar uma equipe de agentes contra gabarito e contra um agente único, registrando acerto, uso e decisão de manter ou simplificar.

## Estrutura das Trilhas

O Essentials constrói o entendimento: padrões, evidências, desenho e supervisão, sem operar ferramenta. O Hands-on exercita a execução no Claude Code e no n8n, com materiais que trazem gabarito próprio. Recomenda-se cursá-las em sequência; o Hands-on pressupõe os conceitos do Essentials.

### Essentials

| Módulo | Título | Tempo |
|---|---|---:|
| 1 | Do agente único à equipe de agentes | 31 min |
| 2 | Dividir ou não dividir: evidências, custos e falhas | 33 min |
| 3 | Desenhar a equipe: papéis, contratos e critérios de parada | 29 min |
| 4 | Supervisionar a equipe: segurança, aprovação humana, observabilidade e avaliação | 27 min |
| 5 | Síntese e Aplicação Integrada | 12 min |
| **Total** | | **132 min** |

### Hands-on

| Oficina | Título | Tempo |
|---|---|---:|
| 1 | Monte um trio de revisores no Claude Code | 23 min |
| 2 | Teste o limite do somente leitura | 10 min |
| 3 | Triagem com orquestrador e especialistas no n8n | 27 min |
| 4 | Ponha um humano no portão | 16 min |
| Projeto Final | Mini-central de triagem verificada | 20 min |
| **Total** | | **96 min** |

## Distribuição da Carga Horária

| Trilha | Atividades | Tempo | Teoria | Prática | Alvo do catálogo |
|---|---:|---:|---:|---:|---|
| Essentials | 17 | 132 min | 78,8% | 21,2% | 100–130 min (estouro de 2 min) |
| Hands-on | 16 | 96 min | 0% | 100% | 60–90 min (estouro de 6 min) |
| **Total geral** | **33** | **228 min** | **45,6%** | **54,4%** | |

Os estouros estão declarados nos arquivos de carga horária. No Hands-on já foi aplicada a opção A de corte (102 → 96 min): a comparação com agente único no Claude Code passou a desafio opcional e permanece obrigatória no Projeto Final. Nenhum tempo unitário da MET foi reduzido.

## Avaliação

No Essentials, cada módulo contém verificação formativa e aplicação conceitual resolvidas no curso, com gabarito e feedback; o Módulo 5 integra as competências em um cenário de cinco decisões. No Hands-on, cada oficina termina com ponto de controle observável e verificação formativa: tabela de revisão conferida contra o arquivo de requisitos do kata, arquivo inalterado após pedido de correção ao revisor somente leitura, acerto de rota contra a coluna de gabarito dos tickets e presença ou ausência de registro após aprovação ou negação. O Projeto Final é concluído por checklist com meta de 8 acertos em 10 tickets, nenhum registro sem aprovação e recomendação escrita.

## Pendências de validação

Antes da publicação, devem ser conferidos:

1. Preços e planos do Claude e do n8n, duração do teste gratuito do n8n Cloud e existência de Gateway credits no teste.
2. Rótulos da interface do n8n (seção Human review, canal Chat, Data tables e uso de Data table como ferramenta de agente, campo Prompt (User Message) e expressão `$fromAI`) na versão vigente; a pesquisa dispõe apenas de documentação em inglês.
3. Comportamento do Claude Code ao criar subagentes de projeto na sessão aberta (necessidade de reinício) e conteúdo exibido por `/usage` em planos por assinatura.
4. Status de recursos instáveis: agent teams (experimental), workflows dinâmicos, n8n Agents (Preview).
5. Nomes dos itens ASI02–ASI06 do OWASP, obtidos de fontes secundárias (não citados nos roteiros).
6. Custo real de cada oficina, a medir na gravação com contas de teste.
7. Estouros residuais de carga horária: Essentials +2 min (sem decisão) e Hands-on +6 min (após a opção A).
