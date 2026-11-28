# Carga horária — Construindo Servidores MCP (Essentials)

Fonte: `roteiros/roteiro-essentials.md` · Método: `carga-horaria/met-tabela.md` (valores fixos).

## 1. Resumo Executivo

| Duração Total do Curso | Nº de Módulos | Nº Total de Atividades | Proporção Teoria:Prática | Status | Recomendação de distribuição |
|---|---|---|---|---|---|
| 126 min | 7 (Módulos 0–6) | 15 | 42% : 58% | Dentro da faixa (100–130 min) | 2 sessões de cerca de 1 h (Módulos 0–3 e 4–6) |

## 2. Breakdown por Módulo

**Módulo 0 — Preparação e Verificação Inicial**

| Atividade | Tipo de Elemento | Duração |
|---|---|---|
| Peças do ambiente, rotas A/B e conferência de versões | Setup / Navegação | 7 |
| Pílula: executar os três comandos e registrar versões | Pílula Hands-on | 6 |
| **TOTAL MÓDULO 0** | | **13** |

**Módulo 1 — Anatomia de um Servidor MCP**

| Atividade | Tipo de Elemento | Duração |
|---|---|---|
| Papéis, primitivas, transportes, revisão 2026-07-28 e quadro antigo × atual | Exposição Teórica | 15 |
| Pílula: classificar seis necessidades | Pílula Hands-on | 6 |
| **TOTAL MÓDULO 1** | | **21** |

**Módulo 2 — Desenho de Ferramentas**

| Atividade | Tipo de Elemento | Duração |
|---|---|---|
| Nome, descrição, esquema, saída estruturada, anotações, erros; evidência dos estudos | Exposição Teórica | 15 |
| Pílula: reescrever uma ferramenta mal descrita | Pílula Hands-on | 6 |
| **TOTAL MÓDULO 2** | | **21** |

**Módulo 3 — Construir com Segurança**

| Atividade | Tipo de Elemento | Duração |
|---|---|---|
| Código mínimo em Python e TypeScript; regra do stdout; Claude Code e plugin mcp-server-dev | Demonstração Técnica | 10 |
| Os cinco cuidados mínimos de segurança | Discussão Orientada | 8 |
| Pílula: achar quatro defeitos | Pílula Hands-on | 6 |
| **TOTAL MÓDULO 3** | | **24** |

**Módulo 4 — Testar e Conectar**

| Atividade | Tipo de Elemento | Duração |
|---|---|---|
| Inspector (abas, eras) e caminhos de conexão por host, com logs | Demonstração Técnica | 10 |
| Pílula: associar situações a caminhos de conexão | Pílula Hands-on | 6 |
| **TOTAL MÓDULO 4** | | **16** |

**Módulo 5 — Publicar**

| Atividade | Tipo de Elemento | Duração |
|---|---|---|
| Quatro sentidos de publicar; Workers Free; conector personalizado; Registry; OAuth | Exposição Teórica | 15 |
| Pílula: duas questões sobre publicação | Pílula Hands-on | 6 |
| **TOTAL MÓDULO 5** | | **21** |

**Módulo 6 — Síntese e Aplicação Integrada**

| Atividade | Tipo de Elemento | Duração |
|---|---|---|
| Ficha de projeto de servidor (atividade integradora) | Pílula Hands-on | 6 |
| Autoavaliação pela tabela de critérios | Avaliação / Feedback | 4 |
| **TOTAL MÓDULO 6** | | **10** |

## 3. Resumo Matemático do Curso

$$T_{total} = \sum_{i=1}^{n} t_i = 13 + 21 + 21 + 24 + 16 + 21 + 10 = 126 \text{ min}$$

com $n = 15$ atividades (2 + 2 + 2 + 3 + 2 + 2 + 2).

## 4. Análise de Densidade

| Grupo | Tipos | Minutos | % |
|---|---|---|---|
| Teoria | Exposição Teórica (3 × 15) + Discussão Orientada (8) | 53 | 42% |
| Prática | Setup (7) + Demonstração (2 × 10) + Pílulas (7 × 6) + Avaliação (4) | 73 | 58% |

Próximo do alvo 40/60. Os Módulos 1, 2 e 5 concentram a teoria; cada um tem pílula própria.

## 5. Aderência à carga horária alvo

126 min, dentro da faixa 100–130 min do prompt-mestre Essentials. O Anexo sobre a revisão
2026-07-28 fica fora da carga horária.
