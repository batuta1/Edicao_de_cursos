# Pesquisa de conteúdo bruto — Segurança em MCP

| Campo | Valor |
|---|---|
| Assunto | Segurança em MCP (riscos de conectores, permissões, injeção de prompt e vazamento de dados) |
| Registro no catálogo | `seguranca-em-mcp-essentials` (nível Essentials) |
| Produtos que sairão desta pesquisa | Ementa completa, curso Essentials e curso Hands On |
| Onda | 2 (ranking #22, 84 pontos); o par Hands On (D12) é produzido na mesma rodada |
| Ferramenta-âncora | Claude e ChatGPT (conectores, plugins e servidores MCP) |
| Tema | MCP |
| Trilhas | T3 — Agentes e MCP (posição 10 de 10, último curso; antes vem Multiagentes - Essentials); T6 — Construindo com MCP (técnica) (posição 5 de 6; antes vem MCP com Claude - Hands On; depois vem Multiagentes - Essentials); T14 — IA responsável e avaliada (posição 4 de 4, último curso); J5 — Agentes e assistentes jurídicos (posição 7 de 7, último curso) |
| Por que agora | Terceiro e último par de MCP da R5 do João; vem depois de Construindo Servidores MCP e MCP com ChatGPT. É o último curso de T3, T14 e J5. |
| Pesquisa feita por | ChatGPT Work (ou direto nas fontes) |
| Versão do prompt | 6 (30 de novembro de 2026): mesma parte comum dos prompts 01 a 07 da Onda 2 |
| Arquivo que o ChatGPT deve entregar | `ConteudoBruto_seguranca-em-mcp-essentials.txt` |

## Como usar

1. Abra o ChatGPT Work e cole **todo** o bloco "Prompt" abaixo, sem alterar nada.
2. Quando a pesquisa terminar, baixe o arquivo `ConteudoBruto_seguranca-em-mcp-essentials.txt` e salve em `Pesquisa Conteudo Onda 2/conteudo-bruto/seguranca-em-mcp-essentials/`.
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

Data de hoje: 30 de novembro de 2026. Tudo o que você encontrar precisa ser confrontado com esta
data: ferramentas de IA mudam de nome, de preço e de menu em poucas semanas.

# OS CURSOS QUE SERÃO CRIADOS COM ESTA PESQUISA
- Assunto: Segurança em MCP — riscos de conectores, permissões, injeção de prompt e vazamento de dados (registro no catálogo: seguranca-em-mcp-essentials, nível Essentials)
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
- Ferramenta(s)-âncora: Claude (Claude.ai, Claude Desktop, Claude Code) e ChatGPT, com seus conectores, plugins e servidores MCP
- Tema: MCP
- Competência que os cursos desenvolvem: Avaliar riscos de conectores e permissões
- Tarefa observável (o que o aluno precisa conseguir fazer ao final):
  Analisar permissões, injeção de prompt e vazamento de dados em um cenário real e definir salvaguardas.
- Público:
  - Profissionais que usam conectores no Claude ou no ChatGPT e curiosos técnicos (trilha Agentes e MCP).
  - Quem constrói ou instala servidores MCP (trilha Construindo com MCP, técnica).
  - Responsáveis por governança e uso responsável de IA nas organizações (trilha IA responsável e avaliada).
  - Advogados e equipes jurídicas que usam agentes e assistentes com dados sigilosos (trilha Agentes e assistentes jurídicos).
- Pré-requisito do aluno: Ter feito MCP - Essentials (sabe o que é o protocolo e já usou conectores prontos no Claude). Não precisa programar; quem fez Construindo Servidores MCP aproveita mais as partes técnicas.
  Para o curso Hands On, o aluno terá feito também o Essentials deste assunto.
- Idioma e país do público: português, Brasil.
- Onde o curso se encaixa:
  - T3 — Agentes e MCP (posição 10 de 10, último curso; antes vem Multiagentes - Essentials)
  - T6 — Construindo com MCP (técnica) (posição 5 de 6; antes vem MCP com Claude - Hands On; depois vem Multiagentes - Essentials)
  - T14 — IA responsável e avaliada (posição 4 de 4, último curso; antes vem Avaliação de IA: Comparando Modelos - Essentials)
  - J5 — Agentes e assistentes jurídicos (posição 7 de 7, último curso; antes vem Skills e assistentes jurídicos - Hands On)
- O que NÃO é deste assunto (é assunto de outros cursos, com pesquisa própria;
  pesquise só o suficiente para delimitar a fronteira):
  - O que é o MCP e como usar conectores no Claude — curso MCP - Essentials, já publicado (aqui entra só uma revisão curta).
  - Construir servidores MCP (SDKs, código, hospedagem) — curso Construindo Servidores MCP (aqui entra só o que o construtor precisa fazer para o servidor ser seguro: autorização, validação, segredos, escopo mínimo).
  - Instalar e usar plugins e apps no ChatGPT — curso MCP com ChatGPT (aqui entram as permissões e os riscos, não o passo a passo de uso).
  - Governança de IA em geral (políticas, comitês, AI Act, normas ISO) — curso Governança de IA (aqui entra só o que é específico de conectores e agentes).
  - Segurança da informação em geral e LGPD em geral — aqui entra só a aplicação a conectores, agentes e servidores MCP.
  - Orquestração de vários agentes — curso Multiagentes (aqui entram só os riscos de agentes encadeados).
  - Navegadores com agente (ChatGPT Atlas, Comet, Claude no Chrome) — cursos próprios (aqui entra só a injeção de prompt por página web como exemplo).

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
1. Panorama de ameaças: a lista de riscos de segurança do MCP como aparece na documentação oficial do protocolo (Security Best Practices), no OWASP (Top 10 para aplicações de LLM, Top 10 agêntico e guias específicos de MCP, se houver), na documentação da Anthropic e da OpenAI e em pesquisas independentes: injeção de prompt direta e indireta, envenenamento de ferramentas (tool poisoning), troca maliciosa de ferramenta depois de aprovada (rug pull), sombreamento de ferramentas (tool shadowing) e confusão de nomes, "confused deputy", passagem de token (token passthrough), sequestro de sessão, SSRF, servidores locais com acesso ao computador, excesso de permissões, vazamento de dados por resposta, link ou imagem, cadeia de suprimentos (pacotes e servidores falsos). Para cada uma: definição simples, analogia, exemplo real ou demonstrado, quem é afetado (usuário, administrador, quem constrói o servidor) e salvaguarda.
2. Incidentes e vulnerabilidades reais: casos publicados de 2025 e 2026 (ex.: vazamentos e falhas em servidores MCP de GitHub, Supabase, Asana, Atlassian, WhatsApp, pacotes npm maliciosos, CVEs do MCP Inspector e do mcp-remote, falhas em conectores do ChatGPT e do Claude), cada um com data, o que aconteceu, impacto, correção e fonte. Prefira relatórios das empresas de segurança que descobriram a falha e avisos oficiais (CVE, GitHub Security Advisories).
3. "Trifeta letal" e similares: o modelo de Simon Willison (dados privados + conteúdo não confiável + canal de saída) e outros modelos mentais publicados para decidir quando uma combinação de conectores é perigosa (ex.: a "regra de dois" da Meta), e as recomendações da OpenAI e da Anthropic sobre isso.
4. Controles do usuário no Claude: permissões de conectores e de ferramentas (sempre perguntar, permitir, bloquear), aprovação de ações, conectores personalizados (aviso de risco), extensões de desktop (MCPB), Claude Code (permissões, modos de aprovação, sandbox), o que a central de ajuda diz sobre injeção de prompt e sobre servidores de terceiros, com os caminhos de menu exatos em português e em inglês e o plano que libera cada controle.
5. Controles do usuário no ChatGPT: níveis de permissão de apps/plugins, confirmação de ações de escrita, servidor MCP personalizado e o aviso de risco, modo agente, o que a OpenAI documenta sobre injeção de prompt, com os caminhos de menu exatos e o plano que libera cada controle.
6. Controles do administrador: no Claude (Team/Enterprise: quem habilita conectores, lista de permitidos, conectores personalizados, logs de auditoria, retenção) e no ChatGPT (Business/Enterprise/Edu: controle por função, plugins somente leitura, ações bloqueadas, logs, Compliance API, retenção); no Claude Code e no Codex (configurações gerenciadas, listas de servidores permitidos). O que o usuário comum vê quando algo é bloqueado.
7. Avaliar um servidor ou conector antes de instalar: critérios publicados (quem publica, verificado ou não, registro oficial do MCP, diretórios da Anthropic e da OpenAI, código aberto, permissões pedidas, autenticação OAuth, local ou remoto, onde roda), checklists de fontes confiáveis e ferramentas gratuitas de análise (scanners de servidores MCP), com o que cada uma faz e se o aluno consegue usar sem programar.
8. Segurança para quem constrói o servidor (o mínimo): autorização OAuth e validação do público do token na revisão vigente da especificação, escopo mínimo, validação de entrada, segredos fora do código, servidores locais (não escutar em 0.0.0.0, validar Origin, DNS rebinding), registro de ações (log), anotações de ferramenta (readOnlyHint, destructiveHint) e o que elas garantem ou não garantem.
9. Dados e privacidade: o que acontece com os dados que passam por conectores no Claude e no ChatGPT (uso para treinamento por plano, retenção), aplicação da LGPD (bases legais, dados sensíveis, controlador e operador, compartilhamento com terceiros, transferência internacional), orientações da ANPD sobre IA e segurança da informação, sigilo profissional (inclusive orientações da OAB sobre uso de IA por advogados) e segredo de negócio.
10. Normas e referências de governança aplicáveis a agentes e conectores: OWASP Top 10 para LLM (2025) e para aplicações agênticas, NIST AI RMF e perfil de IA generativa (AI 600-1), MITRE ATLAS, guias de agências de segurança sobre IA, ISO/IEC 42001, guias brasileiros (ANPD, governo federal) — só o que se aplica diretamente a conectores e agentes.
11. Casos reais e publicados de organizações, de preferência brasileiras, que definiram política de uso de conectores ou agentes (ou que sofreram incidente), cada um com quem, o quê, resultado e fonte.
12. Materiais de prática sem custo para os exercícios: relatórios públicos de incidentes para analisar, exemplos públicos (feitos para estudo) de descrição de ferramenta envenenada e de página com injeção de prompt escondida, servidores MCP públicos sem login, desafios gratuitos de injeção de prompt que funcionem no navegador sem instalar nada (ex.: Gandalf, da Lakera), modelos de checklist e de matriz de risco; e um exercício de ponta a ponta (ex.: analisar as permissões de um conjunto de conectores, identificar a trifeta letal, propor salvaguardas e configurar as permissões no Claude ou no ChatGPT) com o resultado esperado.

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
Neste curso, procure especialmente os materiais abaixo; cada um deve aparecer em MATERIAIS PARA BAIXAR ou como NÃO ENCONTRADO: páginas de segurança da especificação do MCP (Security Best Practices, autorização, segurança de servidores locais); artigos da central de ajuda da Anthropic e da OpenAI sobre segurança de conectores, permissões e injeção de prompt (em português e em inglês); OWASP Top 10 para LLM 2025 e guias do OWASP para aplicações agênticas e MCP (PDF); NIST AI 600-1 (PDF); relatórios de empresas de segurança sobre vulnerabilidades em MCP; artigos acadêmicos sobre segurança de MCP (arXiv, PDF); guias da ANPD sobre segurança da informação e IA (PDF); orientações da OAB sobre IA; vídeos de conferências e demonstrações, indicando os que têm transcrição.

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
ConteudoBruto_seguranca-em-mcp-essentials.txt, para download. Não use Markdown nem tabelas complexas: use
os separadores e a estrutura abaixo. Use exatamente este cabeçalho e estes
títulos e numeração de seções; não renomeie, não junte nem crie seções.

================================================================
CONTEÚDO BRUTO — Segurança em MCP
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
