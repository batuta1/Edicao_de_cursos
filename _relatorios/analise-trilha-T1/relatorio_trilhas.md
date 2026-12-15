# Análise da trilha T1 — Começando com assistentes de IA

Data: 14/12/2026 · Arquivo de dados correspondente: `analise_trilhas.json`

## 1. Escopo e materiais examinados

**Trilha:** T1 — Começando com assistentes de IA (área Geral).

**Cursos analisados (7).** O `trilhas.json` lista 6 cursos. A checklist v0-4 (aba "Trilhas × Cursos", posição "3b") e o PDF `Trilhas-e-cursos-publicados-18nov2026.pdf` ("7/7 · completa") também incluem o Gemini Chat - Hands On. Por isso ele entra na análise.

| Pos. | Curso | Material examinado (branch `main`) |
|---|---|---|
| 1 | Claude Chat - Essentials | `Cursos/Anthropic/claude-chat-essentials/scorm/v1/EssentialsClaudeChatRevisado/` |
| 2 | ChatGPT Chat - Essentials | `Cursos/OpenAI/chatgpt-chat-essentials/scorm/v1/…OxgDcR0G-FINAL-com-blocos-v1.zip` |
| 3 | Gemini Chat - Essentials | `Cursos/Google/gemini-chat-essentials/scorm/v1/…Wt2012XL-FINAL-com-blocos-v1.zip` |
| 3b | Gemini Chat - Hands On | `Cursos/Google/gemini-chat-hands-on/scorm/v1/…YkqQ0MtD-FINAL-com-blocos-v1.zip` |
| 4 | Claude Chat - Hands On | `Cursos/Anthropic/claude-chat-hands-on/scorm/v1/HandsOnClaudeChatRevisado/` |
| 5 | ChatGPT Chat - Hands On | `Cursos/OpenAI/chatgpt-chat-hands-on/scorm/v1/…kvqOIjeU-FINAL-com-blocos-v1.zip` |
| 6 | Claude Skills - Essentials | `Cursos/Anthropic/claude-skills-essentials/scorm/v1/EssentialsClaudeSkills-REVISADO/` |

De cada SCORM foi lido o texto integral que o participante vê: descrição do curso, todas as lições, processos, questões, pontos de controle e o texto dos blocos HTML. O texto foi extraído do JSON do Rise.

**Catálogo:** `trilhas.json` (competência de saída, público, pré-requisito e sequência), a checklist v0-4 (abas "Trilhas × Cursos" e "Resumo por trilha") e o PDF de 18/11/2026.

**Cursos de fora da trilha lidos para buscar complementos** (objetivos, títulos, processos e pontos de controle): Claude Skills - Hands On, Checagem de Fontes e Citações com IA (Essentials e Hands On), Ferramentas do ChatGPT - Essentials, NotebookLM - Essentials, Gemini Workspace - Essentials, Claude Desktop - Essentials, Perplexity - Essentials e Educação com IA - Planejamento e Avaliação - Essentials.

**Critério de classificação.** Um objetivo é "sustentado" quando cada componente central dele tem conteúdo, prática e ponto de controle verificável no curso. Itens secundários que o curso só descreve aparecem como lacuna, sem mudar a classificação. É "parcialmente sustentado" quando algum componente prometido no anúncio não é praticado.

## 2. Resumo executivo

- **Os cursos cumprem seus objetivos individuais: 6 de 7 sim.** Todos os sete anunciam o objetivo no início (descrição do curso e lista "Ao final desta lição…"). Seis têm prática com ponto de controle para cada componente central. O Gemini Chat - Hands On cumpre só em parte: a descrição promete "cadastro de inscrições", "envio de comunicados" e "processos automáticos", e nada disso é praticado.
- **A trilha cumpre seu objetivo: só em parte.** A competência de saída é "Conduzir conversas produtivas com os três grandes assistentes, com arquivos, projetos e verificação de respostas". Ela está coberta para o ChatGPT e o Gemini. Para o Claude, os dois cursos tratam só de continuidade (Custom Instructions, Chat Search, Memory, Projects). Nenhum curso da trilha ensina a estruturar pedidos, usar arquivos ou verificar respostas no Claude.
- **A entrada da trilha não combina com o público.** A trilha é para quem "ainda não usa IA", mas começa pelo Claude Chat - Essentials. Esse curso não tem etapa de acesso, plano ou interface e depende de histórico de conversas (Chat Search, auditoria da Memory). O ChatGPT Chat - Essentials é que se apresenta como "ponto de partida".
- **Redundância e um curso fora do foco.** O Claude Chat - Hands On repete quase passo a passo o Essentials. O Claude Skills - Essentials fecha a trilha sem relação com a competência declarada, foi escrito para docentes do ensino superior e também abre a T13.
- **O catálogo diverge:** 6 ou 7 cursos, 18 h ou 12 h, conforme o documento.

## 3. Análise por curso

### 3.1 Claude Chat - Essentials

**Objetivo anunciado (identificado).** "Explorar, configurar e aplicar os quatro principais recursos de continuidade do Claude: Custom Instructions, Chat Search, Memory e Projects", para eliminar a repetição, recuperar informações, proteger dados sensíveis e separar frentes de trabalho. Público: profissionais sem experiência prévia em IA. *Evidência:* descrição do curso; lição "Fundamentos…", lista de objetivos.

**O curso permite atingir o objetivo? Sustentado.** Cada mecanismo tem lição com passo a passo na conta do participante, questão e ponto de controle. Exemplos: os dois campos das Custom Instructions testados em conversa nova; busca ampla refinada até 1 a 3 conversas; "lembre que…" seguido de auditoria; Project comparado com uma conversa fora dele. A lição final integra os quatro mecanismos numa tabela de critérios. *Evidências:* processos das lições "Custom Instructions…", "Chat Search…", "Memory…", "Projects…" e "Síntese e Aplicação Integrada…".

**Lacunas.**
- Não há etapa de acesso, plano e interface, embora este seja o primeiro curso da trilha.
- Chat Search e Memory pressupõem histórico, e a Memory leva 24 a 48 h para atualizar. O fluxo final aceita "simular esse cenário" (lição "Síntese…", passo "Selecionar tema ou projeto").
- "Proteger dados sensíveis" é tratado só para a Memory. Faltam os controles da conta e a conversa fora do histórico.
- O curso não ensina a estruturar pedidos, não trata alucinação nem verificação e não usa arquivos. Isso fica fora do objetivo do curso, mas está no objetivo da trilha.

### 3.2 ChatGPT Chat - Essentials

**Objetivo anunciado (identificado).** Usar o ChatGPT de forma produtiva e segura: estruturar pedidos, proteger informações, personalizar e usar busca, arquivos, voz, imagem e Canvas. Ao final, comparar com o Claude conferindo em fontes oficiais. *Evidência:* descrição; lição "Preparação e Verificação Inicial no ChatGPT" ("ponto de partida… nenhum conhecimento prévio").

**O curso permite atingir o objetivo? Sustentado.** Cada lição tem ponto de controle verificável:
- seis elementos da interface localizados;
- pedido estruturado com formato definido;
- chat temporário que não aparece na barra lateral;
- projeto com memória restrita;
- art. 49 do CDC conferido no Planalto;
- visitas.csv com total 360 e média 120;
- quadro comparativo ChatGPT × Claude com preferência justificada.

*Evidências:* pontos de controle das lições 0 a 5; lição "Síntese e Comparação com o Claude", atividade integradora e checklist.

**Lacunas.**
- Voz e Canvas são só descritos ("Descrever os recursos de voz, visão…").
- A imagem pode ficar só no registro da mensagem de limite do plano Free.
- A lição de recursos avançados indica o curso "GPTs e Ferramentas do ChatGPT", nome que não coincide com o atual (Ferramentas do ChatGPT - Essentials).

### 3.3 Gemini Chat - Essentials

**Objetivo anunciado (identificado).** Pesquisar, redigir, analisar arquivos, gerar imagens e conectar ferramentas, com atenção à privacidade e à verificação; criar habilidades; comparar com outros assistentes. *Evidência:* descrição; objetivos de cada lição.

**O curso permite atingir o objetivo? Sustentado.** Há prática verificável para:
- o pedido estruturado (título, três tópicos, até 80 palavras);
- o histórico e o chat temporário;
- a habilidade "Texto claro";
- a conferência do art. 5º, I, da LGPD e o parágrafo no Canvas;
- a planilha (54 e 18) e a imagem;
- a atividade em dois assistentes.

Há também quiz final. *Evidências:* pontos de controle das lições 1 a 5; lição "Síntese e Aplicação Comparativa…".

**Lacunas.**
- "Conectar suas ferramentas" fica na decisão sobre conectar e numa questão. A conexão só é praticada no Hands On.
- O quadro de equivalências diz que o ChatGPT "usa GPTs para instruções reutilizáveis". Isso conflita com o Ferramentas do ChatGPT - Essentials, que ensina que o GPT personalizado "está sendo descontinuado".

### 3.4 Gemini Chat - Hands On

**Objetivo anunciado (identificado).** Organizar um evento com o Gemini, Gmail, Agenda e Documentos, "desde o cadastro de inscrições até o envio de comunicados e o agendamento de reuniões", conferindo dados e protegendo informações. *Evidência:* descrição do curso.

**O curso permite atingir o objetivo? Parcialmente sustentado.** Estas partes são praticadas com gabarito:
- habilidade do mutirão acionada com "/";
- seis indicadores da planilha;
- três datas extraídas do Gmail e evento criado na Agenda;
- comunicado no Canvas exportado para o Documentos;
- Pacote do Mutirão.

Estas não são praticadas:
- **cadastro de inscrições:** o CSV vem pronto;
- **envio de comunicados:** o feedback de uma questão diz "enviar e-mail não faz parte desta oficina";
- **"processos automáticos":** cada etapa é pedida na conversa.

*Evidências:* lições "Análise e Decisão com Planilhas…" e "Integrando Gmail, Agenda e Documentos Google…".

**Lacunas.** Além das três acima, o curso não está na sequência T1 do `trilhas.json`.

### 3.5 Claude Chat - Hands On

**Objetivo anunciado (identificado).** Configurar na prática perfil, memória, busca semântica e projetos no Claude. *Evidência:* descrição; objetivos da lição "Configurando Perfil e Busca Inteligente…".

**O curso permite atingir o objetivo? Sustentado.** Os quatro recursos são configurados com perguntas de verificação e blocos de solução de problemas. A integração final usa um checklist de cinco itens. *Evidência:* processos das três lições.

**Lacunas.**
- Repete os processos do Essentials (mesmos quatro mecanismos e mesma ordem de passos), sem caso, arquivo ou entrega novos.
- Não trabalha arquivos nem verificação, ao contrário dos Hands On de ChatGPT e Gemini.

### 3.6 ChatGPT Chat - Hands On

**Objetivo anunciado (identificado).** Resolver um caso do início ao fim: organizar projetos, extrair e validar informações de documentos e planilhas, conferir com fontes oficiais e elaborar relatórios. *Evidência:* descrição; objetivos de cada oficina.

**O curso permite atingir o objetivo? Sustentado.** Cada verbo do objetivo tem uma oficina com gabarito:
- projeto com arquivo (a resposta cita item e versão);
- tabela de três prazos e teste de invenção ("não consta nos arquivos");
- dois conflitos com o CDC confirmados no Planalto;
- cinco valores da planilha e gráfico salvo;
- relatório de uma página conferido.

*Evidência:* pontos de controle das cinco lições.

**Lacunas.** A descrição fala em "qualquer área" e "decisões corporativas", mas o caso único é de direito do consumidor.

### 3.7 Claude Skills - Essentials

**Objetivo anunciado (identificado).** Para docentes do ensino superior: "estruturar, validar, implementar e verificar Skills funcionais", com resultados mensuráveis. A conclusão cita um "Objetivo Geral" que não aparece no início. *Evidência:* descrição; parágrafo final da lição "Síntese e Aplicação Integrada…".

**O curso permite atingir o objetivo? Sustentado.** O curso exige:
- SKILL.md válido, empacotado e enviado (dois pontos de controle);
- substituição de versão confirmada em interação nova;
- teste de acionamento com falsos positivos e negativos;
- comparação com uma linha de base em números;
- revisão final com 16 critérios, sendo 13 o mínimo para êxito.

*Evidência:* pontos de controle e critérios de êxito das lições 1 a 5.

**Lacunas.**
- Não verifica se o recurso de Skills está disponível na conta. O Claude Skills - Hands On faz essa verificação.
- Só dá instruções para Windows.
- O "Objetivo Geral" não é anunciado no início.

## 4. A trilha alcança seu objetivo?

**Objetivo anunciado (identificado no catálogo).** "Conduzir conversas produtivas com os três grandes assistentes, com arquivos, projetos e verificação de respostas." Público: qualquer pessoa que ainda não usa IA no dia a dia; pré-requisito: nenhum. *Evidência:* `trilhas.json`, T1, `competencia_saida`. O PDF de 18/11 traz só o nome e o status da trilha. Não foi possível verificar se a LMS mostra esse objetivo ao participante.

**Contribuição conjunta dos cursos, por componente do objetivo.**

| Componente | Claude | ChatGPT | Gemini |
|---|---|---|---|
| Conversa produtiva (pedido estruturado, refino, alucinação) | **Não coberto** na trilha | ChatGPT E, "Estruturando Conversas Produtivas" | Gemini E, "Compreendendo o Gemini…" |
| Arquivos | **Não coberto** | ChatGPT E, "Recursos Avançados…"; ChatGPT HO, Oficinas 1, 2 e 4 | Gemini E, "Trabalhando com Arquivos…"; Gemini HO, Oficina 2 |
| Projetos / continuidade | Claude E (todo); Claude HO (todo) | ChatGPT E, "Personalização, Memória e Projetos"; ChatGPT HO, Oficina 1 | Habilidades (Gemini E, "Personalização e Habilidades"; Gemini HO, Oficina 1). O próprio curso diz que o Gemini não tem equivalente direto aos Projetos |
| Verificação de respostas | **Só pontual:** uma afirmação conferida nas atividades integradoras do ChatGPT E e do Gemini E | ChatGPT E, "Busca, Verificação e Fontes Oficiais"; ChatGPT HO, Oficinas 2 a 4 | Gemini E, "Pesquisa, Verificação e Redação"; Gemini HO, Oficinas 2 e 3 |

O Claude Skills - Essentials não aparece na tabela: não contribui para nenhum componente da competência declarada. A verificação que ele ensina é da eficácia da Skill, não da veracidade das respostas.

**Lacunas.**
1. Conversa produtiva, arquivos e verificação no Claude: nenhum curso da trilha atende.
2. A entrada para iniciantes é fraca. O primeiro curso não tem preparação (conta, plano, interface) e começa por recursos que exigem histórico.
3. Os nomes da interface do Claude divergem entre cursos. O Claude Chat - Essentials usa "Custom Instructions" em "Settings". O ChatGPT Chat - Essentials usa "Preferências pessoais, em Configurações > Perfil" e cita um "Chat incógnito" que os cursos de Claude não ensinam.
4. A composição da trilha diverge entre documentos: 6 cursos e 18 h no `trilhas.json`; 7 cursos no PDF; 12 h na aba "Resumo por trilha".

**Redundâncias.** O Claude Chat - Hands On repete o Essentials. ChatGPT E e Gemini E seguem o mesmo roteiro, o que é paralelismo intencional mas revê os mesmos conceitos. A continuidade aparece em quatro cursos.

**Ordem dos cursos.** Começar pelo Claude não funciona para o público declarado. Duas soluções possíveis: dar uma etapa de preparação ao Claude Chat - Essentials, ou começar pelo ChatGPT Chat - Essentials, cuja síntese já apresenta o Claude por um quadro de equivalências. O Claude Skills - Essentials no fim da trilha é uma escolha sem ligação com a competência de saída.

**Conclusão.**
- **Os cursos cumprem seus objetivos individuais?** Seis sim; o Gemini Chat - Hands On cumpre em parte.
- **A trilha cumpre seu objetivo?** Em parte. Os componentes estão cobertos para dois dos três assistentes. Para o terceiro (Claude), que abre a trilha e tem dois cursos nela, só "projetos" é coberto.

Uma conclusão não implica a outra. Os cursos de Claude cumprem bem o que anunciam, mas anunciam um recorte menor que a parte que lhes caberia no objetivo da trilha.

## 5. Oportunidades de aproveitamento de conteúdo entre cursos (propostas)

| Origem | Destino | Conteúdo | Contribuição | Sobreposição / ressalva | Evidência |
|---|---|---|---|---|---|
| ChatGPT Chat - Essentials | Claude Chat - Essentials | Lição "Estruturando Conversas Produtivas" (quatro elementos, alucinação, do vago ao estruturado) | Leva ao Claude a parte de conversa produtiva | Repete o curso seguinte; adaptar como prática curta ou reordenar a trilha | Lição citada, processo "Do vago ao estruturado (6 min)" |
| Claude Desktop - Essentials | Claude Chat - Essentials | Lição "Formulação de Solicitações e Revisão de Resultados" (ação, escopo, critérios) | Texto já escrito para o Claude | Voltada ao Code, à diff view e ao Git; vocabulário diferente dos "quatro elementos" | Objetivos e critério de êxito da lição |
| ChatGPT Chat - Essentials | Claude Chat - Essentials | Conferência em quatro passos (abrir, localizar, avaliar, triangular) | Verificação de respostas no Claude | Também está no Gemini E; aplicar sem reensinar | Lição "Busca, Verificação e Fontes Oficiais" |
| Gemini Chat - Essentials | Claude Chat - Essentials | Semáforo de dados, histórico, chat temporário | Proteção de dados além da Memory | Conferir menus atuais do Claude | Lição "Privacidade, Dados e Segurança no Gemini" |
| ChatGPT Chat - Hands On | Claude Chat - Essentials | Anexar arquivo ao projeto e conferir a citação do item | Arquivos no Project do Claude | Adaptar o caso | Oficina 1, passo "Anexar arquivo ao projeto" |
| ChatGPT Chat - Hands On | Claude Chat - Hands On | Oficina 2: tabela com item de origem e teste de invenção | Arquivos e verificação no Claude; diferencia o HO do Essentials | Usar outro caso | Oficina 2, ponto de controle |
| Checagem de Fontes - Hands On | Claude Chat - Hands On; ChatGPT Chat - Hands On | Ficha "A resposta afirma × A fonte afirma"; conclusão proporcional | Formato padronizado de verificação | Curso da T2; aproveitar só a ficha | Lições "Verificação de Conteúdo…" e "Conferência Jurídica…" |
| Checagem de Fontes - Essentials | ChatGPT Chat - Essentials | Por que modelos erram citações; fluxo de oito passos | Aprofunda a verificação | Indicar como aprofundamento, não incorporar | Lição "O Problema das Citações…" |
| Ferramentas do ChatGPT - Essentials | ChatGPT Chat - Essentials; Gemini Chat - Essentials | Projeto × plugin × habilidade × app; GPT em descontinuação | Corrige o nome do curso indicado e a equivalência "ChatGPT: GPTs" | Correção de frases | Lição "Do GPT ao Plugin…" |
| NotebookLM - Essentials | Gemini Chat - Essentials | Auditoria frase gerada × trecho citado | Torna concreto o passo "Localizar o trecho" | Já indicado como aprofundamento; curso da T2 | Lição "Consultas, Citações e Auditoria…" |
| Gemini Workspace - Essentials | Gemini Chat - Hands On | Redação no Gmail; fluxo entre aplicativos | Sustentaria a parte de comunicação prometida | Curso para contas Workspace; disponibilidade em conta pessoal **não verificável** | Lições "Gmail e Docs…" e "Prompts e Fluxo entre Aplicativos" |
| Claude Skills - Hands On | Claude Skills - Essentials | Verificação de acesso a Skills; instruções para Mac; uso de Skill pronta | Viabilidade e entrada mais concreta | Desejável no par; a Oficina 1 é do HO (T13) | Lição "Antes de Arregaçar as Mangas…"; Oficina 1 |
| Gemini Chat - Essentials; Ferramentas do ChatGPT - Essentials | Claude Skills - Essentials | Habilidades no Gemini; descrição × corpo no ChatGPT | Liga o curso aos três assistentes da T1 | Basta um quadro de equivalência | Lições "Personalização e Habilidades…" e "Instruções e Arquivos de Referência" |

## 6. Recomendações priorizadas

### Correções necessárias para cumprir objetivos já anunciados

1. **Trilha — cobrir conversa produtiva, arquivos e verificação no Claude.** No Claude Chat - Essentials, acrescentar uma lição curta de pedido estruturado e conferência (bases: ChatGPT E e Claude Desktop E). No Claude Chat - Hands On, trocar parte da repetição por uma oficina com arquivo no Project e teste de invenção (modelo: ChatGPT HO, Oficina 2).
2. **Trilha — entrada para iniciantes.** Dar ao Claude Chat - Essentials uma etapa de acesso, plano e interface, ou começar a trilha pelo ChatGPT Chat - Essentials.
3. **Catálogo.** Decidir se o Gemini Chat - Hands On faz parte da T1 e alinhar `trilhas.json`, checklist e PDF (número de cursos e carga: 18 h × 12 h).
4. **Gemini Chat - Hands On.** Ajustar a descrição ("cadastro de inscrições", "envio de comunicados", "processos automáticos") ao que é praticado, ou acrescentar essas atividades.
5. **Claude Skills - Essentials.** Incluir a verificação de acesso ao recurso de Skills e as instruções para Mac (do Claude Skills - Hands On). Apresentar no início o "Objetivo Geral" citado na conclusão.
6. **Consistência entre cursos.** Depois de conferir a interface e o catálogo atuais:
   - alinhar os nomes de menu do Claude entre o Claude Chat - Essentials e o ChatGPT Chat - Essentials;
   - corrigir "ChatGPT: GPTs" no Gemini Chat - Essentials;
   - corrigir o nome "GPTs e Ferramentas do ChatGPT" no ChatGPT Chat - Essentials.

### Melhorias opcionais para uma etapa posterior

7. Reavaliar a permanência do Claude Skills - Essentials na T1, já que ele abre a T13. Se ele ficar, acrescentar um quadro Skills × habilidades do Gemini × habilidades do ChatGPT.
8. No segundo curso entre ChatGPT E e Gemini E, encurtar os conceitos repetidos e focar em "o que muda".
9. Nas lições de verificação, indicar Checagem de Fontes e NotebookLM como ponte para a T2.
10. Acrescentar uma atividade comparativa entre os três Hands On (a comparação hoje só existe nos Essentials).

## 7. Limitações e materiais adicionais necessários

- **Versão publicada:** foram usados os SCORMs da branch `main`. Para confirmar, falta a lista dos pacotes efetivamente publicados na LMS.
- **Anúncio ao participante:** falta uma captura ou exportação da página da trilha e da tela inicial de cada curso na LMS, para confirmar que a descrição e a competência de saída são mostradas.
- **Mídia:** imagens e vídeos não foram examinados; dos blocos HTML, só o texto.
- **Interface atual:** nomes de menu, planos e limites não foram conferidos nos produtos. As divergências apontadas são entre cursos.
- **Resultados reais:** dados de conclusão e desempenho dos participantes permitiriam testar se a ordem da trilha e a dependência de histórico (Claude) atrapalham iniciantes.
- **Abrangência da busca de complementos:** os cursos de fora da trilha foram lidos pelo esqueleto (objetivos, processos e pontos de controle). Outros cursos do catálogo, como Claude Cowork, Claude Word/Excel/PowerPoint e Claude for Legal, não foram examinados.
