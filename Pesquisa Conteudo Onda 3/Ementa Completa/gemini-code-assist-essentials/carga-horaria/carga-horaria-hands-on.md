# Carga horária — Google Antigravity (Hands-on)

Fonte: `roteiros/roteiro-hands-on.md` · Método: `carga-horaria/met-tabela.md` (valores fixos).

## 1. Resumo Executivo

| Duração Total do Curso | Nº de Aulas | Nº Total de Atividades | Proporção Teoria:Prática | Status | Recomendação de distribuição |
|---|---|---|---|---|---|
| 88 min | 5 (4 oficinas e Projeto Final) | 11 | 9% : 91% | Dentro da faixa pedida (60–90 min) | 2 sessões: Oficinas 1–3 (50 min); Oficina 4 + Projeto Final (38 min) |

Fora da MET (declarado): downloads, instalação da extensão (o clique de instalar está no Setup da
Oficina 3, a espera não), tempo de resposta do agente e eventual espera de renovação da cota.

## 2. Breakdown por Aula

A introdução "Antes de Arregaçar as Mangas" é leitura de orientação, sem atividade; não entra na
soma.

**Oficina 1 — Herdei um projeto: prepare e explique**

| Atividade | Tipo de Elemento | Duração |
|---|---|---|
| Passos 1–3: Git, Settings seguros, criar o projeto no App | Setup / Navegação | 7 |
| Passos 4–6: explicar projeto e arquivo; rodar testes e `git status` | Demonstração Técnica | 10 |
| **TOTAL OFICINA 1** | | **17** |

**Oficina 2 — O conversor erra o 4**

| Atividade | Tipo de Elemento | Duração |
|---|---|---|
| Passos 1–5: testes primeiro, commit, `/plan`, comentário e "Proceed" | Demonstração Técnica | 10 |
| Passos 6–8: revisar diff pelos testes, rodar, commit | Pílula Hands-on | 6 |
| **TOTAL OFICINA 2** | | **16** |

**Oficina 3 — Implementar do zero no VS Code**

| Atividade | Tipo de Elemento | Duração |
|---|---|---|
| Passos 2–4: instalar a extensão, `autoAcceptOnChat`, abrir a pasta | Setup / Navegação | 7 |
| Passos 1 e 5–8: Ctrl/Cmd+L, implementar, Accept/Reject, testes e commit | Demonstração Técnica | 10 |
| **TOTAL OFICINA 3** | | **17** |

**Oficina 4 — As regras da casa e as travas**

| Atividade | Tipo de Elemento | Duração |
|---|---|---|
| Passos 1–6: AGENTS.md, conferir em Rules, regra Deny, isca do `.env` | Automação/Workflow | 10 |
| Passos 7–8: docstrings sem mudar lógica, diff e commit | Pílula Hands-on | 6 |
| **TOTAL OFICINA 4** | | **16** |

**Projeto Final — Frete grátis no código legado**

| Atividade | Tipo de Elemento | Duração |
|---|---|---|
| Passos 1–3: requisitos, EXPLICACAO.md, testes de caracterização | Demonstração Técnica | 10 |
| Passos 4–6: plano comentado, revisão, decisões em NOTAS.md | Discussão Orientada | 8 |
| Checklist "Como saber que terminou" | Avaliação / Feedback | 4 |
| **TOTAL PROJETO FINAL** | | **22** |

## 3. Resumo Matemático do Curso

$$T_{total} = \sum_{i=1}^{n} t_i = 17 + 16 + 17 + 16 + 22 = 88 \text{ min}$$

com $n = 11$ atividades.

## 4. Análise de Densidade

| Grupo | Tipos | Minutos | % |
|---|---|---|---|
| Teoria | Discussão Orientada (8) | 8 | 9% |
| Prática | Setup (2 × 7) + Demonstração (4 × 10) + Automação (10) + Pílulas (2 × 6) + Avaliação (4) | 80 | 91% |

Abaixo do alvo de 40% de teoria, por desenho: a teoria está no Essentials, pré-requisito desta
trilha. As oficinas têm tempos parecidos (16–17 min) e o Projeto Final (22 min) fica abaixo do dobro
da maior oficina (34 min).

## 5. Aderência à carga horária alvo

88 min, dentro da faixa 60–90 min pedida para esta rodada (o prompt-mestre Hands-on prevê 90–120
min; prevaleceu o pedido). Ressalva: o Projeto Final tem seis etapas com o agente; na prática, com a
espera das respostas, ele tende a passar dos 22 min da MET. Não houve redução de tempos unitários.
