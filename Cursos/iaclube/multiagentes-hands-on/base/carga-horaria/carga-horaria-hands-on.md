# Carga horária — Multiagentes Hands-on

Base: `roteiros/roteiro-hands-on.md` + `carga-horaria/met-tabela.md` (valores fixos para cálculo).

## 1. Resumo Executivo

| Duração Total do Curso | Oficinas / Projeto | Nº Total de Atividades | Teoria:Prática | Status | Distribuição sugerida |
|---:|---:|---:|---:|---|---|
| 96 min | 4 + 1 | 16 | 0% : 100% | Estouro de 6 min sobre o alvo de 60–90 min, após a opção A de corte | 2 blocos: Claude Code (Oficinas 1–2, 33 min) e n8n (Oficinas 3–4 e Projeto, 63 min) |

Regra de contagem: cada atividade corresponde a um grupo de etapas do bloco Process ou a um Knowledge Check. "O Problema", "O que você vai usar" e "Deu certo?" são enquadramentos de leitura curta, computados na atividade seguinte. Pontos de controle 🏁 fazem parte da etapa em que aparecem. Desafios "Quer ir além?" são opcionais e não entram no total.

## 2. Breakdown por Aula

### Oficina 1 — Monte um trio de revisores no Claude Code

| Atividade | Tipo de Elemento | Duração |
|---|---|---:|
| Preparação: plano, instalação, verificação, kata, login e confiança na pasta (Etapas 1–8) | Setup / Navegação | 7 min |
| Criação e conferência dos três revisores e reinício da sessão (Etapas 9–13) | Pílula Hands-on | 6 min |
| Execução em paralelo e conferência com gabarito (Etapas 14–15) | Pílula Hands-on | 6 min |
| Verificação formativa (menor privilégio) | Avaliação / Feedback | 4 min |
| **TOTAL OFICINA 1** | | **23 min** |

### Oficina 2 — Teste o limite do somente leitura

| Atividade | Tipo de Elemento | Duração |
|---|---|---:|
| Pedido de correção, negação da edição pela conversa principal e conferência do arquivo (Etapas 1–4) | Pílula Hands-on | 6 min |
| Verificação formativa (origem do pedido de permissão) | Avaliação / Feedback | 4 min |
| **TOTAL OFICINA 2** | | **10 min** |

### Oficina 3 — Triagem com orquestrador e especialistas no n8n

| Atividade | Tipo de Elemento | Duração |
|---|---|---:|
| Preparação: limite de gasto, workflow, gatilho, orquestrador e credencial (Etapas 1–5) | Setup / Navegação | 7 min |
| Montagem do orquestrador e dos três especialistas (Etapas 6–14) | Automação/Workflow | 10 min |
| Teste dos seis tickets e conferência em Executions e no gabarito (Etapas 15–18) | Pílula Hands-on | 6 min |
| Verificação formativa (Description) | Avaliação / Feedback | 4 min |
| **TOTAL OFICINA 3** | | **27 min** |

### Oficina 4 — Ponha um humano no portão

| Atividade | Tipo de Elemento | Duração |
|---|---|---:|
| Data table, ferramenta de registro e revisão humana (Etapas 1–5) | Pílula Hands-on | 6 min |
| Teste com Deny e com Approve e conferência na tabela (Etapas 6–10) | Pílula Hands-on | 6 min |
| Verificação formativa (onde pôr o portão) | Avaliação / Feedback | 4 min |
| **TOTAL OFICINA 4** | | **16 min** |

### Projeto Final — Mini-central de triagem verificada

| Atividade | Tipo de Elemento | Duração |
|---|---|---:|
| Cartões de papel e justificativa do roteamento (Etapas 1–2) | Pílula Hands-on | 6 min |
| Dez tickets na equipe, montagem do agente único, dez tickets nele e comparação de uso (Etapas 3–9) | Automação/Workflow | 10 min |
| Recomendação e checklist de conclusão (Etapa 10) | Avaliação / Feedback | 4 min |
| **TOTAL PROJETO FINAL** | | **20 min** |

## 3. Resumo Matemático do Curso

$$T_{total} = \sum_{i=1}^{16} t_i = 23 + 10 + 27 + 16 + 20 = 96\text{ min}$$

Conferência por tipo: Setup / Navegação 2 × 7 = 14; Pílula Hands-on 7 × 6 = 42; Automação/Workflow 2 × 10 = 20; Avaliação / Feedback 5 × 4 = 20. Soma: 14 + 42 + 20 + 20 = 96 min.

## 4. Análise de Densidade

- Teoria (Exposição, Exemplo, Discussão): 0 min — **0%**.
- Prática (Setup, Pílula, Automação/Workflow, Avaliação): 96 min — **100%**.

A trilha está acima do alvo de 60% de prática, por desenho: a teoria (padrões, evidências, cartão de papel, riscos) foi cursada no Essentials, pré-requisito declarado. A teoria mínima de cada oficina está embutida nas etapas e nos boxes, sem atividade expositiva própria.

## 5. Aderência à carga horária alvo

Alvo (`_processo/00-contornos.md`): 60–90 min.

| Versão | Total | Situação |
|---|---:|---|
| Original (roteiro auditado) | 102 min | Estouro de 12 min |
| **Atual — opção A aplicada** | **96 min** | **Estouro residual de 6 min (6,7%)** |

Decisão registrada: aplicada a **opção A**, por escolha do usuário. A comparação com agente único da Oficina 2 (Claude Code) passou a desafio opcional ("Quer ir além?"); a comparação continua obrigatória no Projeto Final (n8n), e o teste prático de menor privilégio foi mantido.

Para eliminar o estouro residual, a alternativa ainda disponível é transformar a Oficina 2 inteira em desafio opcional (−10 min → 86 min), perdendo a demonstração prática de menor privilégio. Nenhum tempo unitário foi reduzido para fechar a conta.
