# Carga horária — MCP com Claude (Hands-on)

Fonte: `roteiros/roteiro-hands-on.md` · Método: `carga-horaria/met-tabela.md` (valores fixos).

## 1. Resumo Executivo

| Duração Total | Nº de Aulas | Nº de Atividades | Teoria:Prática | Status | Distribuição |
|---|---|---|---|---|---|
| 120 min | 6 (Preparação, 4 oficinas, Projeto Final) | 16 | 7% : 93% | No limite da faixa (90–120) | 2 sessões: Preparação + Oficinas 1–2 (46 min); Oficinas 3–4 + Projeto Final (74 min) |

## 2. Breakdown por Aula

**Preparação — A pasta do curso**

| Atividade | Tipo | Duração |
|---|---|---|
| Pasta `curso-mcp`, material, `node --version`, rota | Setup / Navegação | 7 |
| **TOTAL** | | **7** |

**Oficina 1 — Monte a bancada**

| Atividade | Tipo | Duração |
|---|---|---|
| Passos 1–3: Filesystem no `claude_desktop_config.json` e reinício | Demonstração Técnica | 10 |
| Passos 4–5 e ponto de controle: conector Microsoft Learn | Setup / Navegação | 7 |
| **TOTAL** | | **17** |

**Oficina 2 — Transforme pesquisa em arquivo**

| Atividade | Tipo | Duração |
|---|---|---|
| Passos 1–2: Acesso às ferramentas e modo | Pílula Hands-on | 6 |
| Passos 3–4: pedido com plano e gravação aprovada | Automação / Workflow | 10 |
| Passo 5 e ponto de controle: lista de ferramentas e conferência | Pílula Hands-on | 6 |
| **TOTAL** | | **22** |

**Oficina 3 — Cruze a planilha com o IBGE**

| Atividade | Tipo | Duração |
|---|---|---|
| Passo 1: conector IBGE (rota Free troca o conector) | Setup / Navegação | 7 |
| Passos 2 e 4: cruzamento, cálculo e relatório | Automação / Workflow | 10 |
| Passo 3 e gabarito: a armadilha da nota e a conferência | Pílula Hands-on | 6 |
| **TOTAL** | | **23** |

**Oficina 4 — Leve o fluxo para o Claude Code**

| Atividade | Tipo | Duração |
|---|---|---|
| Passos 1–4: `claude mcp add --scope project`, `.mcp.json`, aprovação, `/mcp` (ou Projeto) | Setup / Navegação | 7 |
| Passo 5: o mesmo relatório no Claude Code | Automação / Workflow | 10 |
| Ponto de controle: comparar com a Oficina 3 | Pílula Hands-on | 6 |
| **TOTAL** | | **23** |

**Projeto Final — Relatório para a diretoria**

| Atividade | Tipo | Duração |
|---|---|---|
| Ficha do fluxo (planejar antes de executar) | Discussão Orientada | 8 |
| Executar o fluxo com três conectores | Automação / Workflow | 10 |
| Conferir números, fontes e pasta | Pílula Hands-on | 6 |
| Checklist final | Avaliação / Feedback | 4 |
| **TOTAL** | | **28** |

## 3. Resumo Matemático

$$T_{total} = \sum_{i=1}^{16} t_i = 7 + 17 + 22 + 23 + 23 + 28 = 120 \text{ min}$$

## 4. Análise de Densidade

| Grupo | Composição | Min | % |
|---|---|---|---|
| Teoria | Discussão Orientada (8) | 8 | 7% |
| Prática | Setup (4 × 7) + Demonstração (10) + Automação (4 × 10) + Pílulas (5 × 6) + Avaliação (4) | 112 | 93% |

Abaixo do alvo de 40% de teoria por desenho: a teoria está no Essentials, pré-requisito do
Hands-on. Projeto Final (28 min) abaixo do dobro da maior oficina (2 × 23 = 46).

## 5. Aderência à carga horária alvo

120 min, exatamente no teto de 90–120 min. Não há folga: se a montagem acrescentar atividade, o corte
sugerido é a pílula de comparação da Oficina 4 (−6 min). Fora da MET: instalar Node.js 24, se o
aluno não tiver.
