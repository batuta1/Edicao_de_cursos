# Carga horária — Multiagentes Essentials

Base: `roteiros/roteiro-essentials.md` + `carga-horaria/met-tabela.md` (valores fixos para cálculo).

## 1. Resumo Executivo

| Duração Total do Curso | Nº de Módulos | Nº Total de Atividades | Teoria:Prática | Status | Distribuição sugerida |
|---:|---:|---:|---:|---|---|
| 132 min | 5 | 17 | 78,8% : 21,2% | Estouro de 2 min sobre o alvo de 100–130 min | 2 sessões assíncronas: Módulos 1–2 (64 min) e Módulos 3–5 (68 min) |

Regra de contagem: textos de enquadramento que apenas introduzem a atividade seguinte, sem conceito novo, são computados nela. É o caso da recapitulação do ciclo no Módulo 5, computada na atividade integradora. Verificação formativa e aplicação conceitual são atividades distintas e aparecem em linhas separadas.

## 2. Breakdown por Aula

### Módulo 1 — Do agente único à equipe de agentes

| Atividade | Tipo de Elemento | Duração |
|---|---|---:|
| Verificação diagnóstica do pré-requisito | Avaliação / Feedback | 4 min |
| Sistema multiagente, padrões, agente como ferramenta × handoff, ferramentas-âncora | Exposição Teórica | 15 min |
| Verificação formativa (agente como ferramenta) | Avaliação / Feedback | 4 min |
| Aplicação conceitual: classificar seis situações por padrão | Discussão Orientada | 8 min |
| **TOTAL MÓDULO 1** | | **31 min** |

### Módulo 2 — Dividir ou não dividir: evidências, custos e falhas

| Atividade | Tipo de Elemento | Duração |
|---|---|---:|
| Evidências a favor e contra, MAST, custo e heurística de cinco perguntas | Exposição Teórica | 15 min |
| Tabela "Evidência / Resultado / O que ensina" | Exemplo Aplicado | 6 min |
| Verificação formativa (tarefa sequencial) | Avaliação / Feedback | 4 min |
| Aplicação conceitual: checklist no comparativo para a diretoria | Discussão Orientada | 8 min |
| **TOTAL MÓDULO 2** | | **33 min** |

### Módulo 3 — Desenhar a equipe: papéis, contratos e critérios de parada

| Atividade | Tipo de Elemento | Duração |
|---|---|---:|
| Decomposição, cartão de papel, contrato, contexto, parada e recursos das ferramentas | Exposição Teórica | 15 min |
| Exemplo resolvido da equipe do comparativo | Exemplo Aplicado | 6 min |
| Verificação formativa (contexto não herdado) | Avaliação / Feedback | 4 min |
| Aplicação conceitual: campo ausente no cartão | Avaliação / Feedback | 4 min |
| **TOTAL MÓDULO 3** | | **29 min** |

### Módulo 4 — Supervisionar a equipe

| Atividade | Tipo de Elemento | Duração |
|---|---|---:|
| Riscos OWASP, controles, dados pessoais, observabilidade e avaliação | Exposição Teórica | 15 min |
| Verificação formativa (bloqueio na ferramenta) | Avaliação / Feedback | 4 min |
| Aplicação conceitual: controles no fluxo de atendimento | Discussão Orientada | 8 min |
| **TOTAL MÓDULO 4** | | **27 min** |

### Módulo 5 — Síntese e Aplicação Integrada

| Atividade | Tipo de Elemento | Duração |
|---|---|---:|
| Recapitulação do ciclo e atividade integradora em cinco decisões | Discussão Orientada | 8 min |
| Feedback por decisão | Avaliação / Feedback | 4 min |
| **TOTAL MÓDULO 5** | | **12 min** |

## 3. Resumo Matemático do Curso

$$T_{total} = \sum_{i=1}^{17} t_i = 31 + 33 + 29 + 27 + 12 = 132\text{ min}$$

Conferência por tipo: Exposição Teórica 4 × 15 = 60; Exemplo Aplicado 2 × 6 = 12; Discussão Orientada 4 × 8 = 32; Avaliação / Feedback 7 × 4 = 28. Soma: 60 + 12 + 32 + 28 = 132 min.

## 4. Análise de Densidade

- Teoria (Exposição, Exemplo, Discussão): 104 min — **78,8%**.
- Prática (Avaliação / Feedback): 28 min — **21,2%**.

O curso está abaixo do alvo de 60% de prática para iniciantes. A causa é estrutural: a trilha Essentials não pode exigir operação da ferramenta, e a MET classifica cenários de decisão como Discussão Orientada (teoria). A prática efetiva fica concentrada no Hands-on (100% prática). Os módulos com menos atividade avaliativa proporcional são o 2 e o 4; nenhum deles comporta microprática real sem violar a trilha.

## 5. Aderência à carga horária alvo

Alvo (`_processo/00-contornos.md`): 100–130 min. Total: **132 min — estouro de 2 min (1,5%)**.

Proposta de corte, para decisão humana:

| Opção | Efeito | Novo total |
|---|---|---:|
| Remover a verificação diagnóstica do Módulo 1 (o pré-requisito já é declarado na Identificação) | −4 min | 128 min |
| Manter como está, aceitando 2 min acima do teto do catálogo | — | 132 min |

Nenhum tempo unitário foi reduzido para fechar a conta.
