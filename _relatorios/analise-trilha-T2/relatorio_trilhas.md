# Análise da trilha T2 — Pesquisa com IA

Data: 16/12/2026 · Arquivo de dados correspondente: `analise_trilhas.json`

## 1. Escopo e materiais examinados

**Trilha:** T2 — Pesquisa com IA (temática, área Geral).

**Cursos analisados (10).** O `trilhas.json` lista 5 cursos. A checklist v0-4 (aba "Trilhas × Cursos", posições "1b" a "5b") e o PDF `Trilhas-e-cursos-publicados-15dez2026.pdf` ("10/10 · completa") também incluem o par de cada um. Por isso os 10 entram na análise.

| Pos. | Curso | Material examinado (branch `main`) |
|---|---|---|
| 1 | Perplexity - Essentials | `Cursos/Perplexity/perplexity-essentials/scorm/v5/…FINAL-com-blocos-v2/` |
| 1b | Perplexity - Hands On | `Cursos/Perplexity/perplexity-hands-on/scorm/v4/…FINAL-com-blocos-v1/` |
| 2 | NotebookLM - Essentials | `Cursos/Google/notebooklm-essentials/scorm/v4/…FINAL-com-blocos-v2/` |
| 2b | NotebookLM - Hands On | `Cursos/Google/notebooklm-hands-on/scorm/v3/…FINAL-com-blocos-v1/` |
| 3 | Deep Research - Hands On | `Cursos/iaclube/deep-research-hands-on/scorm/v1/…FINAL-com-blocos-v1.zip` |
| 3b | Deep Research - Essentials | `Cursos/iaclube/deep-research-essentials/scorm/v1/…FINAL-com-blocos-v1.zip` |
| 4 | Checagem de Fontes e Citações - Essentials | `Cursos/iaclube/checagem-de-fontes-essentials/scorm/v1/…FINAL-com-blocos-v1.zip` |
| 4b | Checagem de Fontes e Citações - Hands On | `Cursos/iaclube/checagem-de-fontes-hands-on/scorm/v1/…FINAL-com-blocos-v1.zip` |
| 5 | Revisão Bibliográfica com IA - Hands On | `Cursos/iaclube/revisao-bibliografica-hands-on/scorm/v1/…FINAL-com-blocos-v2.zip` |
| 5b | Revisão Bibliográfica com IA - Essentials | `Cursos/iaclube/revisao-bibliografica-essentials/scorm/v1/…FINAL-com-blocos-v2.zip` |

De cada SCORM foi lido o texto integral que o participante vê: descrição do curso, todas as lições, processos, questões, pontos de controle e o texto dos blocos HTML. O texto foi extraído do JSON do Rise.

**Catálogo:** `trilhas.json` (competência de saída, público, pré-requisito e sequência), a checklist v0-4 (abas "Trilhas × Cursos" e "Resumo por trilha") e o PDF de 15/12/2026, que traz o objetivo da trilha e o de cada curso.

**Cursos de fora da trilha lidos para buscar complementos:** Integridade Acadêmica e Uso Responsável da IA - Essentials (pacote finalizado da Onda 3, branch `joao`) e ChatGPT Chat - Essentials.

**Critério de classificação** (o mesmo da T1). Um objetivo é "sustentado" quando cada componente central dele tem conteúdo, prática e ponto de controle verificável. Itens secundários que o curso só descreve aparecem como lacuna, sem mudar a classificação.

## 2. Resumo executivo

- **Os cursos cumprem seus objetivos individuais: 10 de 10.** Todos anunciam o objetivo no início (descrição e listas "Ao final desta lição…"). Todos têm prática com ponto de controle para cada componente central, e os Hands On terminam em projeto com tema do próprio participante.
- **A trilha cumpre seu objetivo: sim.** "Pesquisar com fontes verificáveis, conduzir deep research e revisão de literatura com rastreabilidade" está coberto já pelos 5 cursos do `trilhas.json`, e de novo pelos pares. A única condição é a cota: sem saldo gratuito, o Deep Research - Hands On manda usar a busca comum e anotar que não foi pesquisa profunda.
- **O problema mais visível é de acabamento: 43 marcas `[conferir]` aparecem para o participante** em cinco cursos. Numa delas a Checagem de Fontes - Essentials avisa que os itens marcados "devem ser validados antes da publicação".
- **Os pares repetem os mesmos casos.** Cada par Essentials/Hands On usa o mesmo caso-guia e quase os mesmos exercícios. Segurança e semáforo de dados aparecem nos 10 cursos.
- **Falta um fio comum na verificação.** Cada curso usa sua própria escala para classificar se a fonte sustenta a frase. A Revisão Bibliográfica não aplica aos estudos incluídos a verificação de retratação que a Checagem acabou de ensinar.
- **O catálogo diverge:** 5 ou 10 cursos, 15 h ou 10 h. Dois SCORMs têm nomes diferentes dos do catálogo ("Deep Search com IA", "… Citações com IA").

## 3. Análise por curso

### 3.1 Perplexity - Essentials

**Objetivo anunciado (identificado).** Pesquisar com a Perplexity tratando cada citação como ponto de partida, no fluxo "proteger o que entra na pergunta, formular perguntas delimitadas, escolher a profundidade da busca, conferir as citações no documento original e produzir uma síntese citada com limites declarados". *Evidência:* descrição do curso.

**O curso permite atingir o objetivo? Sustentado.** Cada etapa tem prática e ponto de controle:
- ficha de avaliação antes da pesquisa;
- mesma pergunta em busca padrão e Pesquisa Pro, com contagem de fontes oficiais;
- prova de existência de um acórdão no portal do tribunal;
- síntese auditada num Projeto, com o art. 20 da LGPD conferido;
- atividade integradora no perfil do participante.

**Lacunas.** A prova de existência só é praticada com decisão judicial; para artigo científico não há conferência de DOI. O nível "Research" é escolhido, mas não executado (1 por mês no plano gratuito).

### 3.2 Perplexity - Hands On

**Objetivo anunciado (identificado).** Transformar dúvidas vagas em perguntas precisas, validar fontes e construir sínteses fundamentadas. *Evidência:* descrição; PDF de 15/12.

**O curso permite atingir o objetivo? Sustentado.** São quatro oficinas com ponto de controle:
1. da pergunta vaga à pesquisável, com três pesquisas em Recentes;
2. dois níveis de busca com fontes trancadas;
3. citação aberta e acórdão do TJPR conferido;
4. síntese no Projeto, com "Limites desta síntese" e decisão de compartilhamento.

Há ainda um projeto final com tema do participante.

**Lacunas.**
- Dez marcas `[conferir]` aparecem no texto, como "mova-a para o Projeto [conferir se é possível]".
- Repete os casos do Essentials.

### 3.3 NotebookLM - Essentials

**Objetivo anunciado (identificado).** "Montar notebooks com múltiplas fontes, validar respostas por meio das citações e gerar artefatos de estudo personalizados para o seu perfil." *Evidência:* descrição.

**O curso permite atingir o objetivo? Sustentado.** Etapas praticadas:
- Caderno LGPD com quatro fontes conferidas;
- auditoria frase gerada × trecho citado (total, parcial, ausente) e reenvio com fontes delimitadas;
- Resumo em Áudio, Guia de estudo e Documento de resumo gerados, com uma afirmação conferida;
- artefato do perfil gerado na atividade integradora.

**Lacunas.**
- Os artefatos não declaram limites antes de compartilhar.
- A lista final indica "Pesquisa jurídica com IA - Hands On", que ainda não existe (novo_contextual, J2).

### 3.4 NotebookLM - Hands On

**Objetivo anunciado (identificado).** Transformar documentos oficiais em cadernos, resumos e testes, conferindo respostas e compartilhando com segurança. *Evidência:* descrição; PDF de 15/12.

**O curso permite atingir o objetivo? Sustentado.** São quatro oficinas com ponto de controle:
1. notebook com quatro fontes citáveis;
2. ficha de citação (total, parcial, não);
3. guia, resumo e teste revisados contra a fonte;
4. áudio em português, mapa mental e decisão de compartilhamento com o papel Leitor.

Há ainda um projeto final com tema próprio.

**Lacunas.**
- O compartilhamento é decidido e anotado, não executado.
- Usa o mesmo Kit LGPD do Essentials.

### 3.5 Deep Research - Hands On

**Objetivo anunciado (identificado).** No SCORM, o título é "Deep Search com IA - Hands On". Objetivo: conduzir pesquisas profundas com ChatGPT, Gemini e Perplexity gratuitos, estruturar briefs, auditar cada afirmação e validar dados, normas e fontes oficiais. *Evidência:* descrição; PDF de 15/12.

**O curso permite atingir o objetivo? Sustentado.** O ciclo inteiro é praticado:
- pedido classificado (busca rápida ou pesquisa profunda);
- brief de seis linhas;
- plano do agente editado e registrado (ferramenta, modo, data, hora, edições);
- relatório exportado com data;
- cinco afirmações auditadas na fonte primária, com suporte integral, parcial, ausente ou inacessível;
- versão corrigida em fatos, inferências e lacunas.

As normas são conferidas no caso jurídico (Resolução CD/ANPD 15/2024).

**Lacunas.**
- **Marcas `[conferir]`:** há sete visíveis. O curso explica a convenção ao participante, mas as marcas não foram resolvidas.
- **Cota:** sem saldo, a alternativa é a busca comum.
- **Retratação:** a auditoria não verifica retratação de fontes acadêmicas.
- **Nome:** o título do SCORM diverge do catálogo.

### 3.6 Deep Research - Essentials

**Objetivo anunciado (identificado).** No SCORM, o título é "Deep Search com IA - Essentials". Objetivo: estruturar briefs, configurar ferramentas, auditar relatórios e proteger dados, entregando um dossiê final. *Evidência:* descrição; PDF de 15/12.

**O curso permite atingir o objetivo? Sustentado.** Etapas praticadas:
- recurso e saldo registrados na aba Registro;
- privacidade ajustada;
- brief de seis componentes e plano editado;
- auditoria com SIFT e leitura lateral;
- escolha de ferramenta por tarefa e leitura de benchmark;
- dossiê final com cada fato ligado à aba Auditoria.

**Lacunas.**
- Na "rota sem cota" (relatório publicado pelo MIT Sloan), o participante só lê o plano. Por isso o objetivo "Revisar e editar o plano… antes da execução" não é praticado nessa rota.
- "Dominar o uso de ChatGPT, Gemini e Perplexity" é mais do que o curso pratica: a comparação é feita por quadro.
- Há dez marcas `[conferir]`.

### 3.7 Checagem de Fontes e Citações - Essentials

**Objetivo anunciado (identificado).** No SCORM, o título é "… com IA - Essentials". Objetivo: checar referências em três camadas (identidade da obra, fidelidade ao conteúdo e estado da evidência), com Perplexity, Scite e bases oficiais. *Evidência:* descrição; PDF de 15/12.

**O curso permite atingir o objetivo? Sustentado.** Cada camada tem exercício com pares reais e ponto de controle:
- **Identidade:** a obra é conferida em três bases, com conclusão proporcional.
- **Fidelidade:** a afirmação é decomposta e conferida no original, com SIFT e a Perplexity só como localizador.
- **Estado da evidência:** o participante localiza a retratação na SciELO e lê as Smart Citations com cautela.

A Scite é opcional e tem rota gratuita equivalente. O curso fecha com um dossiê científico ou jurídico e a autoavaliação da ficha.

**Lacunas.**
- Há nove marcas `[conferir]`, inclusive a nota "itens marcados com [conferir] devem ser validados antes da publicação".
- Refaz a verificação de acesso à Perplexity.
- A ficha não pede a versão corrigida do texto auditado.

### 3.8 Checagem de Fontes e Citações - Hands On

**Objetivo anunciado (identificado).** Identificar referências fantasma, conferir conteúdo e validade de artigos e decisões jurídicas e montar a ficha de auditoria, só com ferramentas gratuitas. *Evidência:* descrição; PDF de 15/12.

**O curso permite atingir o objetivo? Sustentado.** São quatro oficinas com ponto de controle:
1. Crossref e quatro bases, concluindo com "não localizada em…";
2. afirmação atômica conferida no artigo;
3. banner de retratação na SciELO;
4. decisão do STJ e art. 436 do CPP conferidos em base oficial.

O projeto final audita duas afirmações da área do participante.

**Lacunas.**
- Há sete marcas `[conferir]`. Uma está no ponto de controle da preparação; outra é nota de produção: "[conferir se pede cartão no Brasil]".
- Repete os pares 1 a 5 do Essentials.

### 3.9 Revisão Bibliográfica com IA - Hands On

**Objetivo anunciado (identificado).** Planejar, executar e documentar uma mini-revisão com ferramentas gratuitas, sem experiência prévia. *Evidência:* descrição; PDF de 15/12.

**O curso permite atingir o objetivo? Sustentado.** O ciclo é praticado no caso-guia e depois na pergunta do participante:
- PICO, PICo ou PCC, critérios definidos antes da busca e descritores DeCS;
- buscas no Semantic Scholar, no Consensus e numa base brasileira, registradas no Log;
- triagem de 10 registros com motivo;
- extração no Elicit, com cada célula conferida no original;
- cinco frases de síntese, PRISMA e declaração de uso de IA.

**Lacunas.**
- Os incluídos não passam por verificação de retratação.
- A declaração segue só o modelo do CNPq.

### 3.10 Revisão Bibliográfica com IA - Essentials

**Objetivo anunciado (identificado).** Revisão bibliográfica rastreável e ética com Semantic Scholar, Consensus e Elicit, até "produzir dossiês rastreáveis e confiáveis". *Evidência:* descrição.

**O curso permite atingir o objetivo? Sustentado.** Etapas praticadas:
- planilha de quatro abas;
- modalidades de revisão e PRISMA 2020;
- declaração de uso de IA;
- frameworks, DeCS e expressão booleana;
- Log com base brasileira e deduplicação no Zotero;
- triagem e extração no Elicit com supporting quote conferido;
- síntese em quatro tipos de frase, com o PRISMA batendo com a planilha.

**Lacunas.**
- As etapas centrais são demonstrações de 10 min seguidas de pílulas de 6 min.
- Também não verifica retratação dos estudos incluídos.
- Repete o caso da telessaúde.

## 4. A trilha alcança seu objetivo?

**Objetivo anunciado (identificado no catálogo).** "Pesquisar com fontes verificáveis, conduzir deep research e revisão de literatura com rastreabilidade." Público: estudantes, pesquisadores, jornalistas, analistas. Pré-requisito: T1 ou experiência equivalente. *Evidência:* `trilhas.json`, T2, `competencia_saida`; PDF de 15/12, página da T2. Não foi possível verificar se a LMS mostra esse objetivo ao participante.

**Contribuição conjunta dos cursos, por componente do objetivo.**

| Componente | Sequência oficial (5 cursos) | Pares (checklist e PDF) | Rastreabilidade exigida |
|---|---|---|---|
| Fontes verificáveis | Perplexity E (conferência, prova de existência, síntese citada); NotebookLM E (auditoria frase × trecho); Checagem E (três camadas) | Perplexity HO; NotebookLM HO; Checagem HO | Fichas de auditoria e de citação |
| Deep research | Deep Research HO (brief, plano, auditoria, versão corrigida) | Deep Research E (fundamentos, benchmark, dossiê) | Aba Registro (ferramenta, modo, data, plano) e aba Auditoria |
| Revisão de literatura | Revisão Bibliográfica HO (mini-revisão completa) | Revisão Bibliográfica E | Log de buscas, triagem com motivo, PRISMA, declaração de uso de IA |

**Lacunas.**
1. Cada curso usa uma escala de verificação diferente, sem quadro de equivalência:
   - Perplexity: "manter, trocar, retirar";
   - NotebookLM: "total, parcial, ausente" no Essentials e "total, parcial, não" no Hands On;
   - Deep Research: "integral, parcial, ausente, inacessível";
   - Checagem: "apoia / não apoia".
2. A revisão bibliográfica e o Deep Research não verificam retratação, ensinada na Checagem.
3. Há 43 marcas `[conferir]` visíveis em cinco cursos.
4. Os documentos divergem entre si:
   - **Composição:** 5 cursos e 15 h no `trilhas.json`; 10 cursos no PDF e na checklist; 10 h na aba "Resumo por trilha".
   - **Nomes dos SCORMs:** "Deep Search com IA" e "Checagem de Fontes e Citações com IA", enquanto catálogo e indicações entre cursos usam outro nome.
5. Há indicações para cursos ainda não publicados: Perplexity Comet - Essentials e Pesquisa jurídica com IA - Hands On.

**Redundâncias.**
- **Pares:** cada par Essentials/Hands On usa o mesmo caso-guia.
- **Segurança:** semáforo de dados nos 10 cursos; acesso à Perplexity em quatro.
- **Conferência em base oficial:** a prova de existência de decisão ou norma aparece em três frentes, e o SIFT em duas.
- **Tema:** LGPD/ANPD é caso-guia em Perplexity, NotebookLM e Deep Research.

**Ordem dos cursos.** A sequência oficial vai do simples ao complexo: resposta citada, corpus fechado, relatório longo, método sistemático e, por fim, conjunto de estudos. Cada curso indica o seguinte. Há três ressalvas:
- **Pares em ordem inconsistente:** Essentials vem antes do Hands On em Perplexity, NotebookLM e Checagem, mas depois em Deep Research e Revisão Bibliográfica.
- **Método depois da aplicação:** a Checagem, que ensina o método geral de verificação, vem depois do Deep Research, que já o aplica com escala própria.
- **"Próximo curso" divergente:** a Perplexity - Essentials anuncia o NotebookLM como próximo da trilha, mas na checklist o próximo é a Perplexity - Hands On.

**Conclusão.**
- **Os cursos cumprem seus objetivos individuais?** Sim, os 10.
- **A trilha cumpre seu objetivo?** Sim. Os três componentes estão cobertos na sequência oficial e de novo nos pares. A execução de deep research depende de cota.

As duas conclusões coincidem, mas por razões diferentes. Os cursos cumprem o que prometem um a um. A trilha cumpre porque a sequência cobre os três componentes. A integração entre os cursos (escala comum, retratação na revisão) ainda pode melhorar.

## 5. Oportunidades de aproveitamento de conteúdo entre cursos (propostas)

| Origem | Destino | Conteúdo | Contribuição | Sobreposição / ressalva | Evidência |
|---|---|---|---|---|---|
| Checagem E | Perplexity E | Camada 1: DOI, Crossref, "não localizada em…" | Prova de existência também para artigos | Curso posterior; só remissão | Lição "Camada 1…", processo "Camada 1 dos pares 1 e 4" |
| Deep Research HO | Perplexity E | Exercício "busca rápida × pesquisa profunda" (B ou P) | Torna prática a escolha do nível "Research" | Não gasta cota | Lição 0, "Primeiro passo: é caso de pesquisa profunda?" |
| Checagem HO | Perplexity HO | Tabela "A resposta afirma" × "A fonte afirma" | Mesma ficha de verificação ao longo da trilha | Só a estrutura | Lição "Verificação de Conteúdo…", "Sua vez: a tabela de duas colunas" |
| Perplexity E | NotebookLM E | "As quatro regras da síntese citada" (limites declarados) | Limites nos artefatos do Estúdio | Adaptar a frase de limites | Lição "Organizando a Pesquisa…" |
| Checagem E | NotebookLM E | Camada 3 (retratação, Crossmark) | Conferir artigos antes de importar | Só para perfis acadêmicos | Lição "Camada 3…" |
| NotebookLM E | NotebookLM HO | Fonte enviada × fonte sugerida pela busca interna | Critério para o Desafio 2 | Bloco curto no "Quer ir além?" | Lição "Montagem e Gerenciamento de Fontes…" |
| Checagem E | Deep Research HO | Camadas 1 e 3 | Fecha a auditoria de fontes acadêmicas | Um item no checklist, com remissão | Lições "Camada 1…" e "Camada 3…" |
| Checagem E | Deep Research E | Camada 3 e Crossmark | Completa os "Dez Passos" da auditoria | SIFT já está nos dois | Lição "Camada 3…" |
| Deep Research HO | Checagem E | Escala "integral/parcial/ausente/inacessível" e versão corrigida | Vocabulário único e texto final | Ajustar à camada 2 | Lição 2, "Fontes e Classificação de Suporte" |
| Deep Research HO | Checagem HO | Versão corrigida em fatos, inferências e lacunas | Projeto final com texto utilizável | Um passo a mais | Lição 2, objetivos |
| Checagem HO | Revisão Bibliográfica HO | Oficina 3: banner e aviso de retratação | Validade dos incluídos na triagem | Método já aprendido na posição 4 | Lição "Verificação de Conteúdo…", Oficina 3 |
| Integridade Acadêmica E | Revisão Bibliográfica HO | Declaração e citação do uso de IA (APA 2025, SciELO, ICMJE) | Complementa o modelo do CNPq | Curso para educadores; só o quadro de modelos | Lição "Declaração de Uso e Citação de IA" |
| Checagem E | Revisão Bibliográfica E | Camada 3 e Crossmark | Validade dos incluídos antes da síntese | Remissão curta | Lição "Camada 3…" |
| Integridade Acadêmica E | Revisão Bibliográfica E | Citação do uso de IA (APA 2025) e orientações SciELO/ICMJE | Declaração pronta para submissão a periódicos | Só o quadro de modelos | Lição "Declaração de Uso e Citação de IA" |

## 6. Recomendações priorizadas

### Correções de qualidade e de catálogo

Nenhuma correção é necessária para que os cursos ou a trilha cumpram o objetivo anunciado. As quatro abaixo tratam de acabamento e de coerência do catálogo.

1. **Marcas `[conferir]`.** Resolver as 43 marcas visíveis em cinco cursos: Perplexity - Hands On, Deep Research - Essentials e - Hands On, e Checagem de Fontes e Citações - Essentials e - Hands On.
   - Conferir cada rótulo na interface atual e substituir pelo nome confirmado ou por uma instrução genérica.
   - Remover a nota "devem ser validados antes da publicação" e a nota "[conferir se pede cartão no Brasil]".
2. **Catálogo.** Decidir se a T2 tem 5 ou 10 cursos e alinhar `trilhas.json`, checklist e PDF, inclusive a carga (15 h ou 10 h).
3. **Nomes.** Alinhar os títulos dos SCORMs ("Deep Search com IA", "Checagem de Fontes e Citações com IA") com os nomes do catálogo usados nas indicações entre cursos.
4. **Indicações.** Retirar ou marcar como "em breve" as indicações para Perplexity Comet - Essentials (feita na Perplexity E) e Pesquisa jurídica com IA - Hands On (feita no NotebookLM E).

### Melhorias opcionais para uma etapa posterior

5. **Pares:** pôr o Essentials antes do Hands On também em Deep Research e Revisão Bibliográfica, ou declarar os dois cursos de cada par como alternativos. Se os dois ficarem na trilha, trocar o caso-guia de um deles.
6. **Escala comum:** criar um quadro de equivalência das escalas de verificação e inseri-lo nos cursos de NotebookLM, Deep Research e Checagem.
7. **Retratação:** na Revisão Bibliográfica, verificar retratação dos estudos incluídos na triagem por texto completo. No Deep Research, pôr o mesmo item no checklist de auditoria.
8. **Repetição:** para quem segue a trilha, encurtar as partes de segurança, semáforo e acesso à Perplexity, com remissão à Perplexity - Essentials.
9. **Declaração de uso de IA:** na Revisão Bibliográfica, acrescentar o quadro de modelos de declaração e citação do Integridade Acadêmica - Essentials.
10. **Limites nos artefatos:** no NotebookLM, pedir que os artefatos declarem seus limites antes de serem compartilhados.

## 7. Limitações e materiais adicionais necessários

- **Versão publicada:** foram usados os SCORMs finais da `main`; o curso de Integridade foi lido do pacote em `Onda 3/01_FINALIZADO_subir-na-LMS`, na `joao`. Para confirmar, falta a lista dos pacotes que estão na LMS.
- **Anúncio ao participante:** falta uma captura da página da trilha na LMS para confirmar que a competência de saída aparece.
- **Mídia:** imagens e vídeos não foram examinados; dos blocos HTML, só o texto.
- **Interface e planos atuais:** rótulos, cotas, preço da Scite e limites do Elicit e do Consensus não foram conferidos nos produtos.
- **Carga horária:** não há duração total declarada nos cursos para comparar com 15 h ou 10 h.
- **Resultados reais:** dados de conclusão e de quiz permitiriam medir o efeito da repetição entre os pares.
- **Busca de complementos:** além dos 10 cursos, só foram lidos Integridade Acadêmica - Essentials e ChatGPT Chat - Essentials.
