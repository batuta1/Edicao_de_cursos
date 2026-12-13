# Pesquisa de conteúdo bruto — Claude Chrome

| Campo | Valor |
|---|---|
| Assunto | Claude no Chrome (delegar tarefas de navegação ao Claude, pela extensão para o Google Chrome, com permissões controladas) |
| Registro no catálogo | `claude-chrome-essentials` (nível Essentials) |
| Produtos que sairão desta pesquisa | Ementa completa, curso Essentials e curso Hands On |
| Onda | 3 (ranking #46, 73 pontos); o par Hands On (D12) é produzido na mesma rodada |
| Ferramenta-âncora | Claude in Chrome (extensão do Claude para o Google Chrome) |
| Tema | Navegadores com IA |
| Trilhas | T13 — Personalização: skills, GPTs e navegadores (posição 6, a última; antes vem Perplexity Comet - Essentials); C6 — Automação e assistentes de conteúdo (posição 6, a última; antes vem Agentes de IA - Hands On) |
| Por que agora | É o último curso de duas trilhas (T13 e C6) e o quarto curso do João de maior pontuação ainda não iniciado (73 pontos, R9). O JSON pedia para conferir a disponibilidade geral antes de abrir: fontes de agosto de 2026 dizem que a extensão saiu da fase beta. |
| Atenção | Fontes de agosto de 2026 (changelog da Anthropic e imprensa) dizem que o Claude in Chrome tem disponibilidade geral desde 26/8/2026, só nos planos pagos, e que um painel lateral ligado ao Cowork está sendo liberado aos poucos. Como não há plano gratuito, o curso precisa dizer qual é o plano mais barato que permite fazer cada exercício. |
| Pesquisa feita por | ChatGPT Work (ou direto nas fontes) |
| Versão do prompt | 6 (13 de dezembro de 2026): mesma parte comum dos prompts da Onda 2 |
| Arquivo que o ChatGPT deve entregar | `ConteudoBruto_claude-chrome-essentials.txt` |

## Como usar

1. Abra o ChatGPT Work e cole **todo** o bloco "Prompt" abaixo, sem alterar nada.
2. Quando a pesquisa terminar, baixe o arquivo `ConteudoBruto_claude-chrome-essentials.txt` e salve em `Pesquisa Conteudo Onda 3/conteudo-bruto/claude-chrome-essentials/`.
3. Abra a seção **MATERIAIS PARA BAIXAR** do arquivo e baixe cada item para a mesma pasta, com o nome sugerido. Esses materiais fazem parte do conteúdo bruto: o .txt sozinho não basta.
4. Abra a seção **PÁGINAS PARA SALVAR** e salve cada página como PDF na mesma pasta (no navegador: Imprimir > Salvar como PDF), com o nome sugerido. É onde fica o texto oficial completo que o ChatGPT só resume.
5. Leia a seção **LACUNAS E PONTOS A VERIFICAR** antes de começar a ementa. Tudo o que estiver lá precisa de conferência humana.

## Prompt

```text
# PAPEL
Você é um pesquisador de conteúdo a serviço de uma equipe brasileira de design
instrucional (IAClube.com). Sua tarefa é pesquisar na internet e reunir o CONTEÚDO
BRUTO de que a equipe precisa para, depois, escrever a ementa completa do assunto e os roteiros dos
cursos Essentials e Hands On. Você NÃO vai escrever o curso, a ementa nem o plano de aula: vai coletar,
transcrever, organizar e referenciar a matéria-prima. Prefira material demais a
material de menos: a equipe corta depois, mas não consegue usar o que você não
trouxe.

Data de hoje: 13 de dezembro de 2026. Tudo o que você encontrar precisa ser confrontado com esta
data: ferramentas de IA mudam de nome, de preço e de menu em poucas semanas.

# OS CURSOS QUE SERÃO CRIADOS COM ESTA PESQUISA
- Assunto: Claude no Chrome — delegar tarefas de navegação ao Claude, pela extensão para o Google Chrome, com permissões controladas (registro no catálogo: claude-chrome-essentials, nível Essentials)
- O que vai sair desta pesquisa: TRÊS produtos sobre o mesmo assunto, e esta
  pesquisa precisa sustentar todos eles sozinha:
  1. Ementa completa do assunto (visão integral: conceitos, ferramentas,
     métodos, riscos, casos, carga horária).
  2. Curso Essentials — introdutório e autoinstrucional (o aluno estuda sozinho,
     sem professor), de 100 a 130 minutos, com 4 a 6 módulos e exercícios
     curtos. Foco na compreensão: o que é, para que serve, como funciona e como
     usar com segurança.
  3. Curso Hands On — prático e autoinstrucional, de 60 a 90 minutos, com 4
     oficinas e 1 projeto final. Cada oficina parte de um problema real e o
     aluno aprende resolvendo-o. Foco na execução: passo a passo, materiais de
     prática e critérios para saber que deu certo.
  Por isso, NÃO pesquise para um nível só: traga TUDO o que existir de relevante
  sobre o assunto — do conceito básico ao uso avançado do público descrito
  abaixo. Na dúvida entre incluir ou não, inclua.
- Ferramenta(s)-âncora: Claude in Chrome, a extensão do Claude para o Google Chrome (confirme o nome oficial atual em português e em inglês); a integração com o Claude para desktop, o Cowork e o Claude Code entra só no que o aluno configura
- Tema: Navegadores com IA
- Competência que os cursos desenvolvem: Usar assistente agêntico no navegador
- Tarefa observável (o que o aluno precisa conseguir fazer ao final):
  Delegar tarefas de navegação ao Claude com permissões controladas.
- Público:
  - Usuários frequentes de IA que querem ir além do chat (trilha Personalização: skills, GPTs e navegadores).
  - Profissionais de comunicação e marketing que automatizam tarefas de conteúdo e de pesquisa na web (trilha Automação e assistentes de conteúdo).
- Pré-requisito do aluno: Usar um assistente de IA no dia a dia (trilha T1). Não precisa programar. Diga qual plano do Claude (Pro, Max, Team, Enterprise) libera cada recurso e se existe alguma forma de testar sem pagar.
  Para o curso Hands On, o aluno terá feito também o Essentials deste assunto.
- Idioma e país do público: português, Brasil.
- Onde o curso se encaixa:
  - T13 — Personalização: skills, GPTs e navegadores (posição 6, a última; antes vem Perplexity Comet - Essentials)
  - C6 — Automação e assistentes de conteúdo (posição 6, a última; antes vem Agentes de IA - Hands On)
- O que NÃO é deste assunto (é assunto de outros cursos, com pesquisa própria;
  pesquise só o suficiente para delimitar a fronteira):
  - Uso geral do Claude e do Claude para desktop — cursos Claude Chat e Claude Desktop, já publicados (aqui entram só na integração com o Chrome).
  - Claude Skills — curso próprio, já publicado (aqui entram só se puderem ser usadas no Chrome).
  - Claude Code testando sites — curso Claude Code no VSCode (aqui entra só como fronteira).
  - MCP e conectores — cursos próprios (aqui entram só no que a extensão usa).
  - Injeção de prompt em profundidade — curso Segurança em MCP (aqui entram os cuidados práticos de quem usa a extensão).
  - Conceito de agente de IA e agentes web em geral — cursos Agentes de IA e Agentes Web, já publicados.
  - ChatGPT no navegador e Perplexity Comet — cursos próprios (aqui entram só como comparação).

# POR QUE A EQUIPE PRECISA DE CADA COISA
- O curso é escrito no estilo "Para Leigos": o aluno é inteligente, mas nunca viu o
  assunto. Por isso a equipe precisa de definições simples e de analogias para
  cada termo técnico.
- O curso não usa capturas de tela: a navegação é descrita por caminhos de menu,
  como "Aplicativo > Menu > Submenu > Opção". Por isso os nomes de menus, botões e
  opções precisam vir EXATAMENTE como aparecem na interface, em português e em
  inglês, quando houver as duas versões.
- Cada exercício precisa poder ser feito pelo aluno sozinho. Por isso a equipe
  precisa do passo a passo real, do plano (gratuito ou pago) que libera cada
  recurso e dos erros mais comuns.
- O curso Hands On ensina fazendo. Por isso a equipe precisa de MATERIAIS DE
  PRÁTICA prontos (artigos, documentos, perguntas, conjuntos de dados públicos)
  que o aluno consiga abrir sem login e sem pagar, e do resultado esperado de
  cada prática, para que ele mesmo confira se acertou.
- A ementa completa precisa da visão integral do assunto. Por isso a equipe
  precisa também do contexto (história, estado da arte, debates, normas,
  pesquisas independentes), e não só do passo a passo.
- O curso não pode inventar funcionalidade. Por isso todo fato precisa de fonte e
  de data.

# REGRA DE PROFUNDIDADE (IMPORTANTE)
Pesquise na profundidade do público descrito acima, e não na de quem constrói a
ferramenta.
- Priorize o que o aluno VÊ e FAZ: onde clicar, o que aparece na tela, o que a
  ferramenta consegue fazer, em qual plano, que permissão pede, como desfazer e
  como saber que deu certo.
- Detalhes internos (arquitetura técnica, protocolos, APIs, SDKs, código,
  configuração de administrador, solução de problemas de quem desenvolve) entram
  só na medida necessária para explicar um conceito ao aluno. O que passar disso
  vai para a seção APÊNDICE TÉCNICO, no fim do arquivo, e não se mistura às
  demais seções.
- Não aprofunde o que está na lista "O que NÃO é deste assunto".
- Pelo menos dois terços do arquivo devem tratar do que o aluno vê e faz.
- Profundidade não é economia: dentro do assunto e do público, cubra do básico
  (para o Essentials) ao uso avançado (para o Hands On e a ementa completa). O
  limite é o público, não o tamanho do arquivo.

# O QUE PESQUISAR — PARTE GERAL (vale para qualquer curso)
1. Identidade: o que é a ferramenta (ou o conceito), quem a fabrica, quando foi
   lançada, versão ou geração atual, linha do tempo das mudanças mais
   importantes. Confirme o nome ATUAL do produto e se houve mudança de marca
   recente; se houve, registre o nome antigo, o novo, a data e onde cada um
   ainda aparece (interface, central de ajuda, endereços).
2. Acesso e requisitos: como criar conta, planos (gratuito e pagos) com preços em
   dólar e, se houver, em reais, o que cada plano libera, limites de uso,
   disponibilidade no Brasil e em português, plataformas (web, desktop, celular)
   e requisitos de sistema.
3. Primeiros passos: o passo a passo oficial do primeiro uso, com os nomes exatos
   dos menus e botões.
4. Conceitos e glossário: todos os termos técnicos que o aluno vai encontrar, cada
   um com uma definição simples e, se possível, uma analogia já usada por fonte
   confiável.
5. Funcionalidades: lista completa, cada uma com o que faz, onde fica na
   interface, em qual plano está disponível e suas limitações.
6. Casos de uso reais e publicados para o público do curso, de preferência
   brasileiros, cada um com quem usou, para quê, resultado relatado e se a fonte
   é independente ou da própria fabricante. Se não encontrar caso real para
   algum público, escreva NÃO ENCONTRADO para esse público. Cenários hipotéticos
   podem vir depois, separados e marcados [SUGESTÃO], mas não substituem os
   casos reais.
7. Boas práticas e exemplos de prompts publicados pela fabricante.
8. Segurança, privacidade e dados: uso dos dados para treinamento, retenção,
   permissões, riscos conhecidos, cuidados com dados pessoais (LGPD) e com
   informações sigilosas.
9. Limitações, erros comuns e solução de problemas: perguntas frequentes
   oficiais, fóruns da comunidade, problemas relatados com frequência.
10. Comparação com alternativas: onde a ferramenta se posiciona e o que a
    diferencia, de preferência em fontes independentes.
11. Novidades recentes (últimos 12 meses) e o que está em teste (beta) ou só
    anunciado. Marque o que é instável e pode mudar antes de o curso ir ao ar.
12. Material didático que já existe: cursos oficiais, academias, tutoriais,
    webinars e vídeos oficiais. Serve de referência de estrutura e de exemplo,
    não para copiar.
13. Ideias de exercício: comece decompondo a TAREFA OBSERVÁVEL nas ações que ela
    contém (cada verbo dela é uma ação) e garanta, para CADA ação, um passo a
    passo oficial e pelo menos uma atividade curta que o aluno consiga fazer
    sozinho (de preferência no plano gratuito), com o resultado que comprova que
    deu certo. Prefira materiais de exercício públicos, gratuitos e em português
    do Brasil. Traga atividades para os DOIS cursos: exercícios curtos de
    compreensão (Essentials) e práticas mais longas, com problema real, que
    possam virar oficinas (Hands On), além de ao menos duas ideias de projeto
    final que juntem todas as ações da tarefa observável, cada uma com o
    material de partida (links testados) e os critérios de "terminou".

# O QUE PESQUISAR — FOCO ESPECÍFICO DESTE CURSO
Responda a TODOS os pontos abaixo, na mesma numeração. O que não encontrar fica
como NÃO ENCONTRADO, dizendo onde procurou; nenhum ponto pode ser pulado.
1. Identidade e linha do tempo: prévia de pesquisa (agosto de 2025), expansão para os planos pagos, disponibilidade geral (agosto de 2026), painel lateral ligado ao Cowork, nome oficial atual em português e em inglês, versão atual e notas de versão.
2. Acesso e planos: quais planos dão acesso, se há teste ou acesso gratuito, preços em dólar e em reais, limites de uso compartilhados com o Claude e o Claude Code, disponibilidade no Brasil e em português (interface da extensão), navegadores suportados (só o Chrome? Edge e outros Chromium? celular?), instalação pela Chrome Web Store e login.
3. Primeiros passos: instalar, fixar o ícone, abrir o painel lateral, conceder as permissões iniciais e fazer o primeiro pedido, com os nomes exatos de menus e botões.
4. Permissões controladas: permissões por site (permitir, bloquear, perguntar), modos de ação (pedir aprovação antes de agir × agir sem perguntar, ou os nomes atuais), ações que sempre pedem confirmação (compras, publicação, envio de dados pessoais), categorias de sites bloqueadas por padrão, como revogar permissões, e o que muda quando o administrador de um plano Team ou Enterprise restringe domínios (só o que o usuário vê).
5. Delegar tarefas: tipos de tarefa documentados (pesquisar e comparar, preencher formulários, organizar e-mail e agenda, extrair dados de páginas, testar sites), atalhos ou fluxos salvos, tarefas agendadas, trabalho em várias abas, gravação de um fluxo para o Claude repetir (se existir), e como acompanhar, pausar, assumir o controle e parar.
6. Integrações que o aluno configura: Claude para desktop e Cowork, Claude Code e conectores. Só o necessário para o uso individual.
7. Segurança: injeção de prompt (taxas de sucesso de ataque publicadas pela Anthropic antes e depois das defesas, classificadores, avisos oficiais), cuidados com sites financeiros, de saúde e jurídicos, boas práticas oficiais e avaliações independentes.
8. Privacidade: o que a extensão lê (conteúdo da página, capturas de tela), retenção, uso para treinamento (configuração de privacidade dos planos individuais), cuidados com dados pessoais (LGPD) e com dados de terceiros que aparecem nas páginas.
9. Limitações e erros comuns: CAPTCHAs, sites que bloqueiam extensões ou agentes, logins, lentidão, consumo do limite de uso, problemas relatados com frequência.
10. Comparação, recurso a recurso e com fonte de cada linha: Claude no Chrome, ChatGPT no navegador (sucessor do ChatGPT Atlas), Perplexity Comet, Gemini no Chrome e Microsoft Edge (Copilot Mode).
11. Casos reais e publicados de uso (quem, para quê, resultado e fonte), de preferência brasileiros e de equipes de comunicação, marketing e conteúdo.
12. Materiais de prática sem custo: sites públicos, estáveis, sem login e em português para tarefas de navegação (formulários públicos de teste, sites de demonstração feitos para treinar automação, páginas do gov.br), e pelo menos dois fluxos de ponta a ponta com as permissões configuradas e o resultado esperado, no plano mais barato que permita fazê-los.

# FONTES
- Ordem de preferência: (1) documentação oficial, central de ajuda, blog oficial,
  academia ou cursos oficiais, página de preços e políticas da fabricante;
  (2) imprensa de tecnologia e publicações acadêmicas ou institucionais
  confiáveis; (3) comunidade (fóruns oficiais, Reddit, YouTube, blogs), sempre
  marcada como tal.
- Idioma das fontes, nesta ordem: páginas oficiais em português do Brasil;
  páginas oficiais em inglês. Só use páginas em outros idiomas (espanhol,
  francês, chinês etc.) quando forem a única fonte, e diga isso. Registre sempre
  o nome em pt-BR e em inglês dos menus e recursos.
- Use lojas e sites do Brasil: apps.apple.com/br, play.google.com com gl=BR,
  preços e ofertas para o Brasil.
- Nunca cite endereços de ambientes de teste (subdomínios como dev., hml.,
  staging., qa.); procure a página pública equivalente.
- Para cada fonte, registre: título, URL, tipo, data de publicação ou de
  atualização (se visível) e data de acesso.
- Seja imparcial: quando comparar ferramentas de empresas diferentes (inclusive da
  Anthropic e da OpenAI), use fontes independentes e não favoreça nenhuma fabricante.

# MATERIAIS QUE NÃO SÃO PÁGINAS DA WEB (IMPORTANTE)
Se encontrar PDF, whitepaper, guia, e-book, apostila, slides, planilha, modelo,
arquivo de exemplo (inclusive .json, .csv ou .zip), relatório técnico, system
card, documento oficial, vídeo ou podcast, NÃO substitua o material por um resumo.
Liste cada um na seção MATERIAIS PARA BAIXAR, marcado com [BAIXAR], com:
- título exato;
- link direto para o arquivo (ou para a página de download, se não houver link
  direto);
- tipo e tamanho (se visível) e idioma;
- por que é útil para o curso (uma ou duas linhas);
- licença ou condição de uso, se estiver informada;
- nome de arquivo sugerido, sem acento e sem espaço (ex.: guia-oficial-prompts.pdf).
Para vídeos, indique o link e se há transcrição ou legenda disponível para baixar.
Se algum material exigir login, cadastro ou pagamento, marque também com
[ACESSO RESTRITO] e diga o que é preciso para obtê-lo.
Se você conseguir baixar o material, entregue-o junto com o .txt, mas só o declare
como BAIXADO depois de conferir que o arquivo é do tipo anunciado e abre com o
conteúdo certo. Um PDF de verdade começa com "%PDF" e mostra o documento, e não a
página do site que o hospeda. Portais como gov.br, repositórios e Google Drive
costumam devolver uma página HTML no lugar do arquivo; nesses casos, use o link
de download direto (no gov.br, o endereço terminado em "/@@download/file" ou
"/@@display-file/file"). Se não conseguir o arquivo verdadeiro, marque NÃO BAIXADO
e explique o motivo.
Todo material que não é página da web e que aparece em QUALQUER seção, inclusive
na lista de fontes, precisa estar também em MATERIAIS PARA BAIXAR.
Neste curso, procure especialmente os materiais abaixo; cada um deve aparecer em MATERIAIS PARA BAIXAR ou como NÃO ENCONTRADO: central de ajuda do Claude in Chrome (primeiros passos, permissões, segurança, notas de versão), em português e em inglês; anúncio do lançamento e o da disponibilidade geral; página da extensão na Chrome Web Store; página de planos e preços do Claude; publicações da Anthropic sobre injeção de prompt em navegação e o system card ou relatório de segurança correspondente (PDF); política de privacidade e configurações de privacidade; cursos da Anthropic Academy sobre o Claude no Chrome, se houver; vídeos oficiais, indicando os que têm transcrição; avaliações independentes de segurança de agentes de navegação (PDF, arXiv).

# REGRAS
1. Não invente nada. Se não encontrar uma informação, escreva "NÃO ENCONTRADO" e
   diga onde procurou. Não marque um NÃO ENCONTRADO com [CONFIRMADO].
2. Use três marcações, e só estas:
   - [CONFIRMADO]: fato que a fonte citada diz LITERALMENTE (fonte oficial ou
     duas fontes independentes que concordam). Se é uma conclusão sua a partir
     das fontes, não é [CONFIRMADO]: use [VERIFICAR] ou [SUGESTÃO].
   - [VERIFICAR]: uma só fonte não oficial, fonte antiga, ou fontes que se
     contradizem (nesse caso, registre as versões divergentes).
   - [SUGESTÃO]: tudo o que for elaboração sua, como prompts de exemplo que você
     escreveu, ideias de exercício, recomendações, boas práticas que você
     deduziu, critérios de escolha, julgamentos comparativos (ex.: "melhor
     para"), afirmações sobre o que o aluno deve aprender e cenários de uso
     hipotéticos.
   Nunca marque uma elaboração sua como [CONFIRMADO], mesmo que ela se apoie em
   fontes: a equipe precisa saber o que é fato e o que é proposta sua.
3. Preços, limites, nomes de planos e nomes de menus mudam muito: registre sempre
   a data da fonte. Desconfie de informação com mais de 12 meses.
4. Atribua cada número só à fonte que de fato o contém; se um preço ou limite
   não aparece na página citada, cite a página onde ele aparece. Para valores
   relativos ("2x", "5x", "o dobro"), diga sempre em relação a quê.
5. Para cada nome de menu, botão ou opção, indique de onde ele veio: (interface),
   se você viu na tela; (ajuda pt-BR) ou (ajuda en), se veio da central de ajuda.
   Avise quando a página em português parecer tradução automática.
6. Transcrição e páginas para salvar: na seção 15, transcreva entre aspas, com a
   fonte, os trechos oficiais essenciais que couberem (passos, limites,
   requisitos, avisos). O que você não puder transcrever por inteiro, resuma
   fielmente e liste a página na seção PÁGINAS PARA SALVAR: a equipe vai salvá-la
   como PDF. Nessa seção entram, no mínimo, as páginas oficiais com: (a) o
   procedimento de cada tarefa que pode virar exercício; (b) planos e limites;
   (c) requisitos de conta e de sistema; (d) limitações, segurança e
   privacidade. Para cada página: título, URL, o trecho que importa, prioridade
   (alta ou média) e nome de arquivo sugerido, sem acento e sem espaço (ex.:
   ajuda-planos-e-limites.pdf).
7. Links que o aluno vai abrir ou importar nos exercícios precisam levar direto
   ao conteúdo, ser públicos e não exigir login. Teste cada um e diga o que ele
   devolve (página HTML, PDF, vídeo).
8. Diferencie sempre o que vale para o plano gratuito e o que exige plano pago.
9. Não escreva ementa, plano de aula, módulos, objetivos de aprendizagem nem
   divisão do curso em blocos de tempo: isso é trabalho da equipe.
10. Escreva em português do Brasil. Mantenha em inglês os nomes de recursos e
    menus que só existem em inglês, sem traduzir.
11. O curso é AUTOINSTRUCIONAL: não há instrutor, aula ao vivo nem gravação por
    turma. Não escreva para "o instrutor" e não proponha exercício que dependa
    de alguém além do aluno.

# FORMATO DE ENTREGA
Entregue UM arquivo de texto puro (.txt), em UTF-8, chamado
ConteudoBruto_claude-chrome-essentials.txt, para download. Não use Markdown nem tabelas complexas: use
os separadores e a estrutura abaixo. Use exatamente este cabeçalho e estes
títulos e numeração de seções; não renomeie, não junte nem crie seções.

================================================================
CONTEÚDO BRUTO — Claude Chrome
Pesquisa realizada em: [data]
Ferramenta(s): [nome e versão atual de cada uma]
================================================================

0. RESUMO EXECUTIVO
   Em até 15 linhas: o que é, para quem serve, o que mudou recentemente e os 3
   alertas mais importantes para quem vai criar o curso.

1. IDENTIDADE E HISTÓRICO
2. ACESSO, PLANOS E REQUISITOS
3. PRIMEIROS PASSOS (passo a passo oficial)
4. CONCEITOS E GLOSSÁRIO
5. FUNCIONALIDADES
6. CASOS DE USO PARA O PÚBLICO DO CURSO
7. BOAS PRÁTICAS E EXEMPLOS DE PROMPTS
   (separe os exemplos publicados pela fabricante, com fonte, dos que você
   escreveu, marcados [SUGESTÃO])
8. SEGURANÇA, PRIVACIDADE E DADOS
9. LIMITAÇÕES, ERROS COMUNS E SOLUÇÃO DE PROBLEMAS
10. COMPARAÇÃO COM ALTERNATIVAS
    (fatos com fonte; conclusões suas marcadas [SUGESTÃO])
11. NOVIDADES RECENTES E RECURSOS INSTÁVEIS
12. MATERIAL DIDÁTICO EXISTENTE
13. IDEIAS DE EXERCÍCIO
    (comece pela decomposição da tarefa observável em ações; depois, as
    atividades, todas marcadas [SUGESTÃO], cada uma com a ação que cobre, os
    links testados e o resultado que comprova que deu certo. Dentro desta
    seção, separe: 13a exercícios curtos de compreensão; 13b práticas longas
    com problema real; 13c ideias de projeto final)
14. RESPOSTAS AO FOCO ESPECÍFICO DESTE CURSO
    (um item para cada ponto da lista "FOCO ESPECÍFICO", na mesma numeração)
15. TRECHOS TRANSCRITOS DA DOCUMENTAÇÃO OFICIAL
    (cada trecho com: título da página, URL, data de atualização e o texto
    transcrito entre aspas)
16. MATERIAIS PARA BAIXAR
    (um item por material, no formato pedido acima, começando com [BAIXAR])
17. PÁGINAS PARA SALVAR
    (UM ITEM POR PÁGINA, cada um com título, URL, trecho que importa,
    prioridade e nome de arquivo sugerido; não agrupe várias páginas num item)
18. LACUNAS E PONTOS A VERIFICAR
    (tudo o que ficou [VERIFICAR] ou NÃO ENCONTRADO, e as contradições entre
    fontes)
19. APÊNDICE TÉCNICO
    (detalhes técnicos além da profundidade do público, conforme a REGRA DE
    PROFUNDIDADE; se não houver, escreva "sem conteúdo")
20. FONTES CONSULTADAS
    (lista numerada: título, URL, tipo, data da fonte, data de acesso)

Em todas as seções, cite a fonte de cada informação com o número dela na lista da
seção 20, entre colchetes (ex.: [12]).

# ANTES DE ENTREGAR, CONFIRA
Copie esta checklist no fim do arquivo, como está, e responda SIM ou NÃO a cada
item, sem usar as marcações [CONFIRMADO], [VERIFICAR] ou [SUGESTÃO], que valem só
para o conteúdo. Não troque por uma checklist sua.
[ ] O arquivo usa exatamente o cabeçalho, os títulos e a numeração pedidos.
[ ] O conteúdo cobre o assunto inteiro e serve aos três produtos: ementa
    completa, curso Essentials e curso Hands On.
[ ] A seção 13 tem exercícios curtos (13a), práticas longas (13b) e ideias de
    projeto final (13c).
[ ] Todos os pontos do FOCO ESPECÍFICO e todos os materiais de "procure
    especialmente" foram respondidos ou estão como NÃO ENCONTRADO.
[ ] Todo [CONFIRMADO] está dito literalmente na fonte citada.
[ ] Nenhum exercício depende de instrutor, e o curso não foi dividido em blocos
    de tempo.
[ ] A seção 17 tem um item por página, com URL, prioridade e nome de arquivo.
[ ] Cada ação da tarefa observável tem passo a passo e pelo menos um exercício.
[ ] Os casos de uso são reais, e cada público sem caso real está como NÃO
    ENCONTRADO.
[ ] As fontes estão em pt-BR ou inglês (outro idioma só quando era a única
    fonte), e as lojas e ofertas são as do Brasil.
[ ] Nenhum endereço é de ambiente de teste (dev., hml., staging., qa.).
[ ] Pelo menos dois terços do arquivo tratam do que o aluno vê e faz; o que é
    técnico demais está no APÊNDICE TÉCNICO.
[ ] Nenhuma elaboração sua (prompt, exercício, recomendação, comparação) está
    marcada [CONFIRMADO].
[ ] Todo material não-web citado nas seções 1 a 20 está na seção 16.
[ ] Cada arquivo declarado BAIXADO abre e é do tipo anunciado (nenhuma página
    HTML salva como .pdf).
[ ] Os links dos exercícios foram testados e levam direto ao conteúdo.
[ ] A seção 17 lista páginas dos quatro tipos pedidos na regra 6.
[ ] Cada número está atribuído à fonte que de fato o contém.
[ ] Nomes de menus e botões indicam a origem: (interface), (ajuda pt-BR) ou
    (ajuda en).
```
