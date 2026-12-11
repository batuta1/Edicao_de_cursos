# Análise Crítica 360 — Multiagentes (Essentials), versão 1.0

Entrada: `_processo/01-v1-essentials.md` + `_processo/00-contornos.md`.
Leitura feita como auditoria de terceiro: o objetivo é achar o que a v1.0 não entrega.

## 1. Sumário Executivo

**Nota: 6,0 / 10.** A v1.0 tem a espinha certa (vocabulário → decisão → desenho → supervisão →
síntese), o registro formal está quase todo correto e a soma de tempos cabe no alvo (126 min). Mas
ela é rasa onde o curso precisa ser profundo e densa onde precisava ser gradual.

Principais constatações:

- O Módulo 1 comprime definição, sete padrões e duas ferramentas em quatro parágrafos; handoff e
  "agente como ferramenta" não são diferenciados, e não se informa que nenhuma das duas ferramentas
  tem handoff nativo.
- Os números do Módulo 2 aparecem sem contexto (quem mediu, em que tarefa, contra o quê) e o termo
  "token" é usado sem definição — falha direta do princípio "Para Leigos".
- O checklist de cinco perguntas é uma elaboração da pesquisa ([SUGESTÃO]) apresentada como
  recomendação de mercado.
- O Módulo 4 (segurança, revisão humana, observabilidade e avaliação) tem três parágrafos para quatro
  assuntos; LGPD e minimização de dados entre agentes não aparecem.
- Verificações formativas têm distratores fracos ou absurdos e feedback só para a alternativa certa;
  várias aplicações conceituais não têm gabarito nem feedback.
- O Módulo 5 tem um único parágrafo de Texto Descritivo (o modelo exige de 3 a 5) e a atividade
  integradora não tem feedback por decisão.
- Nenhum ponto instável (agent teams experimental, preços, n8n Agents em Preview) está sinalizado.

## 2. Pontos Positivos (Fortalezas)

- **Fio condutor explícito** ("comece com um agente"): plantado no Módulo 1 e retomado no
  Encerramento. Dá ao aluno um critério para levar embora, não apenas vocabulário.
- **Decisão antes do desenho**: o Módulo 2 vem antes do Módulo 3. Ensinar a montar equipe antes de
  ensinar quando não montar reforçaria o viés de complexidade que as fontes criticam.
- **Evidência contra e a favor**: a v1.0 já traz dados de ganho (Anthropic, Google financeiro) e de
  perda (Google planejamento, MAST). É o diferencial do material-fonte.
- **Ferramentas como exemplo, não como operação**: Claude Code e n8n aparecem sem pedir que o aluno
  saia do Rise — correto para Essentials.
- **Carga horária dentro do alvo** sem comprimir tempos.

## 3. Pontos Negativos e Gargalos (Debilidades)

### Clareza pedagógica

1. Módulo 1 sobrecarregado: sete padrões em um único parágrafo, sem exemplo por padrão nem quadro
   comparativo. Quem nunca viu o tema confunde roteador com supervisor.
2. "Handoff" e "agente como ferramenta" não são contrastados; a v1.0 não diz que o handoff não é
   nativo no Claude Code nem no n8n (pesquisa: NÃO ENCONTRADO), o que pode gerar expectativa falsa.
3. "Token", "janela de contexto", "colega de equipe", "schema" e "JSON" aparecem sem explicação.
4. Módulo 3 fala em decompor o objetivo, mas não mostra uma decomposição com dependências; o cartão de
   papel é citado e não exibido; o contrato JSON não tem exemplo.
5. Estado, memória e artefatos (item F6 do foco da pesquisa) e prevenção de loops não aparecem.
6. Módulo 5 com texto insuficiente e atividade integradora sem feedback por decisão.

### Rigor técnico

7. Números sem contexto: "+90,2%" foi medido em avaliação interna da Anthropic, com líder Opus 4 e
   subagentes Sonnet 4, contra um agente único Opus 4; "15 vezes" é contra um chat, e um agente
   isolado já consome cerca de 4 vezes. Sem isso o aluno compara grandezas diferentes.
8. Contraponto da Cognition (subagentes com suposições conflitantes) ausente — é o exemplo mais
   didático de falha por contexto não compartilhado.
9. Checklist de decisão e regra "menos de três sim" são [SUGESTÃO] da pesquisa; precisam ser
   apresentados como heurística do curso.
10. Módulo 3 cita Require Specific Output Format e schemas, mas não diferencia subagentes, equipes
    de agentes e workflows dinâmicos no Claude Code, nem AI Agent Tool e sub-workflow no n8n — é o
    ponto em que o padrão vira escolha de recurso.
11. Módulo 4 não informa que colegas de equipe herdam o modo de permissão do líder (inclusive o que
    dispensa aprovação) nem que mensagens entre agentes são tratadas como não confiáveis.
12. Recursos instáveis (agent teams experimental e desligado por padrão; n8n Agents em Preview) e
    preços não estão sinalizados como sujeitos a mudança.

### Segurança, dados e permissões

13. Segurança concentrada no último módulo de conteúdo e sem LGPD: não se diz que cada agente extra é
    mais um ponto que lê dados pessoais, nem que se deve passar IDs em vez de conteúdo.
    Em Essentials não há uso real da ferramenta, então a posição no Módulo 4 é aceitável; a
    profundidade, não.

### Engajamento

14. Registro majoritariamente correto; deslizes coloquiais ("estourando contexto", "mais portas").
15. Verificações com alternativa absurda ("ler um arquivo público" para aprovação humana) e sem
    feedback para os erros — o articulate-essentials exige alternativas plausíveis e feedback
    instrutivo nos dois casos.

### Aderência ao público

16. Público inclui quem não programa; "JSON", "schema", "maxTurns" precisam de explicação ou de
    exemplo legível. Nenhum módulo é avançado demais, desde que a camada técnica fique como exemplo.

### Não verificado

- Interface e rótulos das ferramentas não foram conferidos em tela; a pesquisa usa documentação em
  inglês (ajuda en). Como Essentials não opera a ferramenta, o risco é baixo, mas os nomes citados
  precisam constar como sujeitos a mudança.

## 4. Matriz de Soluções e Melhorias

| Gargalo | Onde ocorre | Correção concreta | Prioridade |
|---|---|---|---|
| Sete padrões em um parágrafo | Módulo 1, Texto | Separar em dois blocos: definição + quadro "Padrão / Como funciona / Quando usar / Exemplo" com os sete padrões e o escalonamento humano | Alta |
| Handoff confundido com agente como ferramenta | Módulo 1 | Acrescentar parágrafo contrastando os dois e nota "nem Claude Code nem n8n têm handoff nativo" | Alta |
| Termos sem definição | Módulos 1–3 | Glossário de entrada no Módulo 1 (agente, token, janela de contexto, orquestrador, trabalhador, subagente, colega de equipe, contrato, critério de parada) e explicação de JSON por exemplo no Módulo 3 | Alta |
| Números sem contexto | Módulo 2 | Reescrever cada número com quem mediu, tarefa, comparação e custo; acrescentar tabela "Evidência / Resultado / O que ensina" | Alta |
| Falta contraponto Cognition | Módulo 2 | Acrescentar o caso do clone de Flappy Bird como exemplo de suposições conflitantes | Média |
| Checklist apresentado como norma | Módulo 2 | Rotular como "heurística deste curso, derivada das fontes" | Média |
| Recursos de cada ferramenta não diferenciados | Módulo 3 | Quadro "Recurso / Quem decide o próximo passo / Quando usar" para subagentes, agent teams, workflows dinâmicos, AI Agent Tool e sub-workflow | Alta |
| Decomposição, cartão e contrato só citados | Módulo 3 | Exemplo resolvido: comparativo para diretoria decomposto em 5 subtarefas, com dependências; cartão de papel completo; contrato com seis campos explicados linha a linha | Alta |
| Estado, memória, artefatos e loops ausentes | Módulo 3 | Parágrafo próprio + limite de 2–3 rodadas em ciclos de autocorreção | Média |
| Segurança e LGPD rasas | Módulo 4 | Dividir em três textos: riscos OWASP (ASI01, ASI07, ASI08, ASI10) com exemplo; controles (menor privilégio, herança de permissão, revisão humana como bloqueio real, mensagens de agente não confiáveis); dados (minimização, IDs, base legal e encarregado) | Alta |
| Observabilidade e avaliação genéricas | Módulo 4 | Listar sinais por ferramenta (/usage, /tasks, transcrições; Executions, Return Intermediate Steps) e o roteiro de avaliação (cerca de 20 casos, resposta de referência, rubrica, LLM como juiz, por etapa e ponta a ponta, regressão, comparação com agente único) | Alta |
| Verificações fracas | Todos | Reescrever com 4 alternativas plausíveis e feedback para acerto e para erro | Alta |
| Aplicações sem gabarito | Módulos 1–4 | Acrescentar gabarito e feedback por item | Alta |
| Módulo 5 raso | Módulo 5 | 3 parágrafos de síntese (ciclo de dez etapas) + atividade integradora em cinco decisões, cada uma com alternativas, gabarito e feedback | Alta |
| Instabilidade não sinalizada | Módulos 1, 3 | Nota formal "recurso experimental/em pré-visualização em 18/11/2026; sujeito a mudança" | Média |
| Coloquialismos | Módulos 2 e 4 | Substituir por "excede a janela de contexto" e "amplia a superfície de ataque" | Baixa |
| Ausência de Módulo 0 | Estrutura | Decisão: Essentials não opera ferramenta; pré-requisitos ficam na Identificação e o Módulo 1 abre com verificação diagnóstica de conceitos de Agentes de IA — Essentials | Baixa |

## 5. Roadmap de Expansão

Cabem neste curso (sem estourar 130 min, substituindo texto genérico):

- Quadro dos recursos multiagente de cada ferramenta e "quem decide o próximo passo".
- Fórmula didática de custo (agentes × contexto × chamadas × preço do modelo).
- Roteamento determinístico antes do roteamento por agente.
- Modos de falha MAST como checklist de diagnóstico.

Ficam para outro curso ou para o Hands-on:

- Construção real de subagentes, equipes e avaliação (Multiagentes — Hands-on).
- Segurança de MCP em profundidade (Segurança em MCP).
- Workflows dinâmicos em escala, OpenTelemetry e LangSmith (curso avançado futuro).
- Frameworks fora das ferramentas-âncora (OpenAI Agents SDK, LangGraph, CrewAI): citados só como
  referência conceitual.
