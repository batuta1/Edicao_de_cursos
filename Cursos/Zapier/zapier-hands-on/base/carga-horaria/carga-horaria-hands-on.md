# Carga horária — Zapier Hands-on

Base: `roteiros/roteiro-hands-on.md` + `carga-horaria/met-tabela.md` (valores fixos para cálculo).

## 1. Resumo Executivo

| Duração Total do Curso | Oficinas / Projeto | Nº Total de Atividades | Teoria:Prática | Status | Distribuição sugerida |
|---:|---:|---:|---:|---|---|
| 103 min | 4 + 1 | 18 | 0% : 100% | Estouro de 13 min sobre o alvo de 60–90 min, aceito (opção D, decisão de 02/12/2026) | 2 blocos: construir (Oficinas 1–3, 65 min) e operar (Oficina 4 e Projeto Final, 38 min) |

Regra de contagem: cada atividade corresponde a um grupo de etapas do bloco Process ou a um Knowledge Check. "O Problema", "O que você vai usar" e "Deu certo?" são enquadramentos de leitura curta, computados na atividade seguinte. Pontos de controle 🏁 fazem parte da etapa em que aparecem. A ficha de leads da abertura é material de consulta. Desafios "Quer ir além?" são opcionais e não entram no total.

## 2. Breakdown por Aula

### Oficina 1 — Seu primeiro Zap: do formulário para a planilha

| Atividade | Tipo de Elemento | Duração |
|---|---|---:|
| Preparação: conta, conferência do plano, planilha, aba e cabeçalhos (Parte 1, Etapas 1–5) | Setup / Navegação | 7 min |
| Formulário com cinco campos, tabela ligada e primeiro envio (Parte 2, Etapas 1–10) | Pílula Hands-on | 6 min |
| Zap: nome, gatilho, teste do gatilho, ação, conexão, mapeamento, teste e limpeza (Parte 3, Etapas 1–11) | Pílula Hands-on | 6 min |
| Publicação, três envios e conferência no Zap history (Parte 3, Etapas 12–14) | Pílula Hands-on | 6 min |
| Verificação formativa (tarefa no teste) | Avaliação / Feedback | 4 min |
| **TOTAL OFICINA 1** | | **29 min** |

### Oficina 2 — Filtrar e formatar

| Atividade | Tipo de Elemento | Duração |
|---|---|---:|
| Edição do Zap publicado e filtro com duas regras (Etapas 1–5) | Pílula Hands-on | 6 min |
| Formatadores de nome e telefone, remapeamento, publicação e teste com três leads (Etapas 6–11) | Pílula Hands-on | 6 min |
| Verificação formativa (Zap só age em dados novos) | Avaliação / Feedback | 4 min |
| **TOTAL OFICINA 2** | | **16 min** |

### Oficina 3 — Avisar do jeito certo

| Atividade | Tipo de Elemento | Duração |
|---|---|---:|
| Caminhos com regra e Fallback, conexão do Gmail, dois avisos e espera (Etapas 1–10) | Automação/Workflow | 10 min |
| Teste dos dois caminhos e conferência do status Delayed (Etapas 11–12) | Pílula Hands-on | 6 min |
| Verificação formativa (Fallback) | Avaliação / Feedback | 4 min |
| **TOTAL OFICINA 3** | | **20 min** |

### Oficina 4 — Quebrar, monitorar e recuperar

| Atividade | Tipo de Elemento | Duração |
|---|---|---:|
| Erro plantado, envio, localização e diagnóstico em Troubleshoot e Logs (Parte 1, Etapas 1–7) | Pílula Hands-on | 6 min |
| Correção, nova versão e reprocessamento só do passo com erro (Parte 1, Etapas 8–10) | Pílula Hands-on | 6 min |
| Duplicidade provocada, troca para busca com criação, limpeza e reenvio (Parte 2, Etapas 1–8) | Pílula Hands-on | 6 min |
| Verificação formativa (tipo de reprocessamento) | Avaliação / Feedback | 4 min |
| **TOTAL OFICINA 4** | | **22 min** |

### Projeto Final — Automação pronta para outra pessoa operar

| Atividade | Tipo de Elemento | Duração |
|---|---|---:|
| Nome, nota e ficha de operação com LGPD (Etapas 1–3) | Pílula Hands-on | 6 min |
| Bateria de quatro casos e conferência com a tabela esperada (Etapas 4–8) | Pílula Hands-on | 6 min |
| Medição no Task usage, estimativa mensal, decisão de desligar, verificação formativa (plano) e checklist (Etapas 9–11) | Avaliação / Feedback | 4 min |
| **TOTAL PROJETO FINAL** | | **16 min** |

## 3. Resumo Matemático do Curso

$$T_{total} = \sum_{i=1}^{18} t_i = 29 + 16 + 20 + 22 + 16 = 103\text{ min}$$

Conferência por tipo: Setup / Navegação 1 × 7 = 7; Pílula Hands-on 11 × 6 = 66; Automação/Workflow 1 × 10 = 10; Avaliação / Feedback 5 × 4 = 20. Total: 7 + 66 + 10 + 20 = 103 min.

## 4. Análise de Densidade

- Teoria (Exposição, Exemplo, Discussão): 0 min — **0%**.
- Prática (Setup, Pílula, Automação/Workflow, Avaliação): 103 min — **100%**.

O Hands-on fica fora do alvo de 40/60 por desenho: a teoria mínima de cada oficina (problema, boxes 🤓, "Deu certo?") é leitura curta embutida nas atividades, e a base conceitual vem do Essentials, que é pré-requisito. Somadas as duas trilhas (231 min), a proporção é **39,8% teoria / 60,2% prática**, praticamente no alvo. Nenhuma oficina carece de prática.

## 5. Aderência à carga horária alvo

Alvo (`_processo/00-contornos.md`): 60–90 min. Total: **103 min — estouro de 13 min (14,4%)**.

A causa principal é a Oficina 1: ela concentra a preparação (conta, planilha e formulário) e a construção do primeiro Zap, com cinco atividades (29 min). Propostas de corte avaliadas. **Decisão (02/12/2026): opção D — manter 103 min**, declarando a duração na plataforma; as opções A–C ficam registradas para revisão futura:

| Opção | O que muda | Efeito | Novo total |
|---|---|---:|---:|
| A | Retirar o Delay da Oficina 3: o caminho de reserva passa a ter só o e-mail e a montagem deixa de ser Automação/Workflow para ser Pílula Hands-on | −4 min | 99 min |
| B | Fornecer o formulário pronto (cópia de modelo do Zapier Forms, se o recurso de compartilhar modelo existir — a confirmar) e incorporar a Parte 2 da Oficina 1 à preparação | −6 min | 97 min |
| C | Transformar a ficha de operação do Projeto Final (Etapa 3) em atividade pós-curso, mantendo nome, nota, bateria e cálculo | −6 min | 97 min |
| A + B + C | As três juntas | −16 min | 87 min |
| D | Manter como está e publicar com 103 min, declarando a duração na plataforma | — | 103 min |

Nenhum tempo unitário foi reduzido para fechar a conta.
