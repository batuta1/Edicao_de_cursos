# Carga horária — Construindo Servidores MCP (Hands-on)

Fonte: `roteiros/roteiro-hands-on.md` · Método: `carga-horaria/met-tabela.md` (valores fixos).

## 1. Resumo Executivo

| Duração Total do Curso | Nº de Aulas | Nº Total de Atividades | Proporção Teoria:Prática | Status | Recomendação de distribuição |
|---|---|---|---|---|---|
| 116 min | 6 (Preparação, 4 oficinas, Projeto Final) | 16 | 7% : 93% | Dentro da faixa (90–120 min) | 2 sessões: Preparação + Oficinas 1–3 (66 min); Oficina 4 + Projeto Final (50 min) |

Fora da MET (declarado): instalação de uv, Node e Claude Desktop; criação da conta Cloudflare;
espera do `npm create` e do deploy.

## 2. Breakdown por Aula

**Preparação**

| Atividade | Tipo de Elemento | Duração |
|---|---|---|
| Criar projeto uv, instalar SDK 2.x, conferir versão, plugin (rota A) | Setup / Navegação | 7 |
| **TOTAL PREPARAÇÃO** | | **7** |

**Oficina 1 — Seu primeiro servidor: consultar CEP**

| Atividade | Tipo de Elemento | Duração |
|---|---|---|
| Passos 1–2: gerar (ou copiar) e ler o servidor | Demonstração Técnica | 10 |
| Passos 3–5: Inspector, três CEPs | Pílula Hands-on | 6 |
| Pílula: mensagem `tools/call` na aba Protocol | Pílula Hands-on | 6 |
| **TOTAL OFICINA 1** | | **22** |

**Oficina 2 — Mais ferramentas, um prompt e um recurso**

| Atividade | Tipo de Elemento | Duração |
|---|---|---|
| Passos 1–3: feriados, prompt, recurso e teste nas abas | Demonstração Técnica | 10 |
| Passo 4: Inspector CLI nas eras `modern` e `legacy` | Pílula Hands-on | 6 |
| **TOTAL OFICINA 2** | | **16** |

**Oficina 3 — Ligue ao Claude**

| Atividade | Tipo de Elemento | Duração |
|---|---|---|
| Passos 1–5 e 7: configurar Claude Desktop e Claude Code | Setup / Navegação | 7 |
| Passo 6: conjunto de avaliação com cinco pedidos | Pílula Hands-on | 6 |
| Pílula: achar a linha no log do servidor | Pílula Hands-on | 6 |
| **TOTAL OFICINA 3** | | **19** |

**Oficina 4 — Publique na internet**

| Atividade | Tipo de Elemento | Duração |
|---|---|---|
| Passo 1: criar o projeto pelo modelo | Setup / Navegação | 7 |
| Passos 2–4: portar `consultar_cep`, checar tipos, testar local | Demonstração Técnica | 10 |
| Passos 5–7: deploy, conector personalizado e teste | Setup / Navegação | 7 |
| **TOTAL OFICINA 4** | | **24** |

**Projeto Final — Servidor de indicadores do Banco Central**

| Atividade | Tipo de Elemento | Duração |
|---|---|---|
| Passo 1: planejar a ficha | Discussão Orientada | 8 |
| Passos 2 e 4: construir e conectar | Demonstração Técnica | 10 |
| Passos 3 e 5: testes nas duas eras e avaliação no Claude | Pílula Hands-on | 6 |
| Checklist "Como saber que terminou" | Avaliação / Feedback | 4 |
| **TOTAL PROJETO FINAL** | | **28** |

## 3. Resumo Matemático do Curso

$$T_{total} = \sum_{i=1}^{n} t_i = 7 + 22 + 16 + 19 + 24 + 28 = 116 \text{ min}$$

com $n = 16$ atividades.

## 4. Análise de Densidade

| Grupo | Tipos | Minutos | % |
|---|---|---|---|
| Teoria | Discussão Orientada (8) | 8 | 7% |
| Prática | Setup (4 × 7) + Demonstração (4 × 10) + Pílulas (6 × 6) + Avaliação (4) | 108 | 93% |

Abaixo do alvo de 40% de teoria, por desenho: a teoria está no Essentials, pré-requisito desta
trilha. O Projeto Final tem 28 min, abaixo do dobro da maior oficina (2 × 24 = 48).

## 5. Aderência à carga horária alvo

116 min, dentro da faixa 90–120 min do prompt-mestre Hands-on.
