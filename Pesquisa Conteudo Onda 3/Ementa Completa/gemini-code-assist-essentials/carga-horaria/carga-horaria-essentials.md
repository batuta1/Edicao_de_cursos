# Carga horária — Google Antigravity (Essentials)

Fonte: `roteiros/roteiro-essentials.md` · Método: `carga-horaria/met-tabela.md` (valores fixos).

## 1. Resumo Executivo

| Duração Total do Curso | Nº de Aulas/Módulos | Nº Total de Atividades | Proporção Teoria:Prática | Status | Recomendação de distribuição |
|---|---|---|---|---|---|
| 129 min | 7 (Módulos 0 a 6) | 17 | 34% : 66% | Dentro da faixa (100–130 min) | 2 sessões: Módulos 0–3 (73 min); Módulos 4–6 (56 min) |

Fora da MET (declarado): download e instalação do Antigravity App e da extensão do VS Code, e o tempo
de espera das respostas do agente.

## 2. Breakdown por Aula

**Módulo 0 — Preparação e Verificação Inicial**

| Atividade | Tipo de Elemento | Duração |
|---|---|---|
| Requisitos, instalação do App, login e repositório de prática com commit | Setup / Navegação | 7 |
| Pílula: rodar os testes e `git status` | Pílula Hands-on | 6 |
| **TOTAL MÓDULO 0** | | **13** |

**Módulo 1 — Do Gemini Code Assist ao Antigravity**

| Atividade | Tipo de Elemento | Duração |
|---|---|---|
| Autocompletar × agente, linha do tempo, superfícies e planos | Exposição Teórica | 15 |
| Knowledge Check: cinco situações de conta e plano | Avaliação / Feedback | 4 |
| **TOTAL MÓDULO 1** | | **19** |

**Módulo 2 — Segurança Antes do Primeiro Uso**

| Atividade | Tipo de Elemento | Duração |
|---|---|---|
| Presets, Deny/Ask/Allow, sandbox, incidentes, dados e evidências de segurança | Exposição Teórica | 15 |
| Pílula: conferir preset, Plan Review Policy e telemetria | Pílula Hands-on | 6 |
| Avaliação: `rm -rf build/` em cada preset | Avaliação / Feedback | 4 |
| **TOTAL MÓDULO 2** | | **25** |

**Módulo 3 — Explicar Código Sem Alterar Nada**

| Atividade | Tipo de Elemento | Duração |
|---|---|---|
| Três escalas, menção, citação, extensão do VS Code | Demonstração Técnica | 10 |
| Pílula: explicar `romanos.py` e provar pelo Git que nada mudou | Pílula Hands-on | 6 |
| **TOTAL MÓDULO 3** | | **16** |

**Módulo 4 — Implementar com Plano, Diff e Testes**

| Atividade | Tipo de Elemento | Duração |
|---|---|---|
| Ciclo seguro e revisão por superfície | Demonstração Técnica | 10 |
| O que dizem as pesquisas (Google RCT, METR, DORA) | Exemplo Aplicado | 6 |
| Pílula: analisar o diff com teste afrouxado | Pílula Hands-on | 6 |
| **TOTAL MÓDULO 4** | | **22** |

**Módulo 5 — Configurar o Agente para o Projeto**

| Atividade | Tipo de Elemento | Duração |
|---|---|---|
| Regras (AGENTS.md), CLI `agy`, modelos, cota e MCP pronto | Automação/Workflow | 10 |
| Pílula: criar o AGENTS.md e conferir em Rules | Pílula Hands-on | 6 |
| **TOTAL MÓDULO 5** | | **16** |

**Módulo 6 — Síntese e Aplicação Integrada**

| Atividade | Tipo de Elemento | Duração |
|---|---|---|
| Discussão orientada: três cenários | Discussão Orientada | 8 |
| Atividade integradora: documentar `frete.py` pelo ciclo completo | Pílula Hands-on | 6 |
| Tabela de critérios de avaliação | Avaliação / Feedback | 4 |
| **TOTAL MÓDULO 6** | | **18** |

## 3. Resumo Matemático do Curso

$$T_{total} = \sum_{i=1}^{n} t_i = 13 + 19 + 25 + 16 + 22 + 16 + 18 = 129 \text{ min}$$

com $n = 17$ atividades.

## 4. Análise de Densidade

| Grupo | Tipos | Minutos | % |
|---|---|---|---|
| Teoria | Exposição (2 × 15) + Exemplo (6) + Discussão (8) | 44 | 34% |
| Prática | Setup (7) + Demonstração (2 × 10) + Automação (10) + Pílulas (6 × 6) + Avaliação (3 × 4) | 85 | 66% |

Seis pontos abaixo do alvo de 40% de teoria, por desenho: o público é técnico e a tarefa observável é
de execução. Nenhum módulo está sem prática; os Módulos 1 e 2 concentram a teoria e já têm avaliação.

## 5. Aderência à carga horária alvo

129 min, dentro da faixa 100–130 min do prompt-mestre Essentials, a 1 min do teto. Se for preciso
folga, o corte sugerido é a Avaliação do Módulo 2 (4 min), cujo conteúdo já é exercitado na Pílula do
mesmo módulo.
