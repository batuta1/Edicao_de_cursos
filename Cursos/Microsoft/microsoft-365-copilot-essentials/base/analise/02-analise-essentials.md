# Análise Crítica 360 — Microsoft 365 Copilot (Essentials), versão 1.0

- Objeto base: Microsoft 365 Copilot (licença Premium), com Copilot Chat (Basic) como alternativa
- Público-alvo: profissionais em geral, finanças/negócios, jurídico, setor público/regulação e
  saúde; sem conhecimento técnico; sem administração de tenant
- Pré-requisitos declarados: uso básico de Word, Excel, Outlook e Teams
- Trilha: Essentials (formal, impessoal, conceitual, autoinstrucional, 100–130 min)

## 1. Sumário Executivo

**Nota: 4/10.** O tom formal está correto e os quatro temas centrais (o que é, aplicativos, prompts,
segurança) aparecem, mas a v1.0 é **rasa, mal sequenciada e com dado factual sem data**. Não
prepara o participante para a decisão mais importante do curso: saber qual Copilot tem e o que
pode fazer com o dado que tem nas mãos.

- **Sequência invertida:** segurança e permissões ficam no Módulo 4, depois dos aplicativos e dos
  prompts. O participante aprende a usar antes de aprender o que não pode colar.
- **O ponto mais confuso do tema foi reduzido a uma frase:** os três níveis de experiência (Copilot
  Chat Basic, M365 Copilot Basic, M365 Copilot Premium) e as renomeações de 2025–2026 não são
  explicados; o rótulo no rodapé do painel — a forma prática de descobrir a licença — não aparece.
- **Preço sem data nem condição:** "R$ 171,80" sem dizer que é anual, sem impostos, enterprise,
  consultado em 18/11/2026, e que exige licença-base; o Copilot Business (R$ 120,20) é omitido.
- **Verificações fracas:** três das cinco são perguntas de memorização com gabarito de uma
  palavra e sem feedback de erro; duas aplicações conceituais não têm gabarito.
- **Oversharing tratado como nota de rodapé**, quando é o maior risco prático documentado.
- **Público com quatro recortes (negócios, jurídico, setor público, saúde) sem nenhum exemplo
  por área** além de um caso de RH e um de advocacia.

## 2. Pontos Positivos (Fortalezas)

- Registro formal e impessoal mantido do começo ao fim; nenhuma tarefa de operação da ferramenta.
- Definição de LLM e de Microsoft Graph com analogia ("mapa dos dados de trabalho") acessível ao
  leigo. Manter e ampliar.
- A frase oficial "não são garantidamente 100% factuais" é a âncora certa para o módulo de revisão.
- Atividade integradora com advogada e contrato toca o conflito real (sigilo × produtividade).

## 3. Pontos Negativos e Gargalos (Debilidades)

### Clareza pedagógica
1. Módulo 1 não diferencia os três níveis nem ensina a ler o rótulo "Copilot Chat (Basic)" /
   "M365 Copilot (Basic)" / "M365 Copilot (Premium)" no rodapé do painel.
2. Renomeações ("Microsoft 365 Copilot app" → "Microsoft Copilot"; Notebooks → Workspaces;
   Copilot Pro → Microsoft 365 Premium) citadas como "diversas vezes", sem linha do tempo.
3. Módulo 2 lista funções sem requisito, limite nem modo de revisão por aplicativo (ex.: modos
   "Allow editing", "Plan" e "Chat only" do Excel; limite de 24 MB do PowerPoint; Outlook não lê
   caixas de grupo nem S/MIME; Teams exige transcrição salva).
4. Fluxo-espinha da pesquisa (contexto → produção → análise → comunicação → verificação → registro)
   não aparece; os aplicativos ficam como catálogo solto.
5. Módulo 3 cita "objetivo, contexto, fonte e expectativa" sem exemplo de prompt fraco × forte.
6. Não há método de verificação em passos; "abrir citações" é a única instrução.
7. Verificações: "Em qual aplicativo o Copilot cria tabelas dinâmicas?" mede memória, não decisão.

### Rigor técnico
8. Preço sem data, periodicidade, segmento nem exigência de licença-base.
9. Afirmação "presença do assistente em todos os aplicativos" com a licença paga está correta, mas
   a v1.0 sugere que o Copilot Chat não tem nada nos apps — ignora o nível M365 Copilot (Basic).
10. Teams: a v1.0 trata o Copilot do Teams como garantido; a pesquisa registra contradição entre a
    visão geral (Basic resume reuniões) e o guia do Teams (exige licença). Precisa ser declarada.
11. Faltam: histórico apagável pelo usuário (myaccount.microsoft.com); processamento fora do
    Brasil (EUA, UE ou outras regiões) e Brasil fora da lista de 15 países com processamento
    local; injeção de prompt (EchoLeak, CVE-2025-32711); limites de uso justo do Basic sem número
    publicado; Researcher com 25 consultas/mês.
12. LGPD reduzida a "exige base legal"; faltam finalidade/necessidade, dados sensíveis (art. 11),
    transferência internacional (arts. 33–36) e papéis de controlador/operador.
13. Conta pessoal (Microsoft 365 Personal/Premium) em documento de trabalho não é discutida — risco
    real de perda da proteção de dados corporativos (EDP).

### Engajamento
14. Exemplos genéricos ("um analista financeiro"); nenhum caso real. A pesquisa traz três
    avaliações governamentais (GDS: 26 min/dia autodeclarados; DBT: sem ganho em PowerPoint e
    agendamento; Tesouro australiano: resultados mistos) e casos do Judiciário brasileiro (TJSC).
15. Nenhum caso por área (finanças, jurídico, regulação, saúde) apesar de o curso integrar cinco
    trilhas do catálogo.

### Potencial oculto
16. Pages, Workspaces/Projects e agentes aparecem em uma frase; não se explica quando usá-los.
17. Não se discute como medir o ganho (autodeclarado × medido; tarefas que ganham × que perdem).
18. Registro de transparência ("Rascunho gerado com Microsoft 365 Copilot e revisado por...") não
    aparece.

### Aderência ao público
19. Nada é avançado demais; o problema é o inverso — falta o que interessa a jurídico, regulação e
    saúde (limites profissionais: OAB Rec. 001/2024, CNJ Res. 615/2025, CFM Res. 2.454/2026).

## 4. Matriz de Soluções e Melhorias

| Gargalo | Onde ocorre | Correção concreta | Prioridade |
|---|---|---|---|
| Segurança depois do uso | Ordem dos módulos | Mover "dados, permissões e responsabilidade" para Módulo 2, antes dos aplicativos; aplicativos passam a Módulo 3 e prompts/revisão a Módulo 4 | Alta |
| Níveis de experiência e rótulo ausentes | Módulo 1 | Tabela dos três níveis + recursos por uso; texto sobre o rótulo no rodapé do painel, escudo verde e marca "Work"; verificação por cenário de rótulo | Alta |
| Renomeações sem linha do tempo | Módulo 1 | Quadro "nome antigo → nome atual" (app, Chat, Notebooks, Copilot Pro, "(add-on)") | Média |
| Preço sem data e condição | Módulo 1 | Tabela de preços BR com data (18/11/2026), "sem impostos", "cobrança anual", exigência de licença-base e nota de mudança anunciada para 01/12/2026 [verificar] | Alta |
| Aplicativos sem requisito/limite | Módulo 3 | Tabela por aplicativo: o que faz, requisito, limite, como revisar | Alta |
| Excel sem modos | Módulo 3 | Explicar "Allow editing", "Plan" e "Chat only" e recomendar Plan/Chat only para dados reais | Alta |
| Contradição do Teams | Módulo 3 e Pendências | Declarar a contradição e mandar confirmar com o TI | Média |
| Oversharing raso | Módulo 2 | Analogia do crachá; exemplo da planilha de salários; o que o participante faz (não usar, reportar ao TI, rotular, revisar links) | Alta |
| LGPD reduzida | Módulo 2 | Subseção com tratamento, base legal, necessidade, dados sensíveis, transferência internacional e papéis; aviso "não é aconselhamento jurídico" | Alta |
| Limites profissionais ausentes | Módulo 2 | Accordion por área: jurídico (OAB, CNJ, TJSC), regulação, saúde (CFM), finanças, RH | Alta |
| Injeção de prompt e histórico | Módulo 2 | Parágrafo sobre EchoLeak e conduta com e-mails/documentos de terceiros; histórico apagável em myaccount.microsoft.com | Média |
| Conta pessoal em dado de trabalho | Módulo 2 | Incluir na classificação de situações (não usar sem autorização) | Média |
| Prompt sem exemplo | Módulo 4 | Prompt fraco × prompt forte com as quatro partes e o uso de "/" | Alta |
| Verificação sem método | Módulo 4 | Método em sete passos da pesquisa (seção 7.3) e rodapé de transparência | Alta |
| Sem evidência real | Módulo 4 | Exemplo Aplicado com GDS, DBT e Tesouro AU; mensagem "o ganho depende de treino, permissões e revisão" | Média |
| Verificações de memorização | Todos | Substituir por cenários de decisão com quatro alternativas plausíveis, gabarito e feedback de acerto e de erro | Alta |
| Aplicações sem gabarito | Módulos 1, 2, 4 | Escrever gabarito e feedback; usar classificação de 8 situações no Módulo 2 | Alta |
| Pages/Workspaces/agentes vagos | Módulo 3 | Quadro "quando usar" com limite de cada um (Researcher 25/mês, até 45 min) | Baixa |
| Fluxo-espinha ausente | Módulo 3 | Exemplo Aplicado "um dia de trabalho" percorrendo contexto → registro | Média |
| Síntese fraca | Módulo 5 | Cenário integrador com quatro decisões (nível, dado, aplicativo/modo, revisão/registro), cada uma com gabarito | Alta |

## 5. Roadmap de Expansão

Cabe neste curso:

- Linha do tempo de nomes e leitura do rótulo (Módulo 1).
- Método de verificação, rodapé de transparência e como medir ganho (Módulo 4).
- Limites profissionais por área (Módulo 2).

Fica para cursos seguintes:

- Criação de agentes (Copilot Studio) — curso próprio.
- Governança para administradores (Purview, DLP, SharePoint Advanced Management, Restricted
  Content Discovery) — curso para TI; aqui só o que afeta o usuário.
- Análise de dados avançada — curso "IA para Análise de Dados".
- Copilot em reuniões com consentimento e transcrição — curso "IA para Reuniões".

Não verificado nesta auditoria: rótulos de interface em português, planos que dão o nível M365
Copilot (Basic) e comportamento do Teams no nível Basic — a pesquisa não os confirma; o roteiro
final deve tratá-los como pendência, não como fato.
