# Pesquisa de conteúdo bruto — Construindo Servidores MCP

| Campo | Valor |
|---|---|
| Assunto | Construindo Servidores MCP |
| Registro no catálogo | `construindo-servidores-mcp-hands-on` (nível Hands On) |
| Produtos que sairão desta pesquisa | Ementa completa, curso Essentials e curso Hands On |
| Onda | 2 (ranking #14, 86 pontos); o par Essentials (D12) é produzido na mesma rodada |
| Ferramenta-âncora | Claude Code (agente que escreve o servidor), SDKs oficiais do MCP e MCP Inspector |
| Tema | MCP |
| Trilhas | T6 — Construindo com MCP (técnica) (posição 3 de 6; antes vem Claude Code no VSCode - Hands On; depois vem MCP com Claude - Hands On) |
| Por que agora | Primeiro curso novo da T6; é a base técnica de MCP com ChatGPT e Segurança em MCP, que o João produz na mesma rodada (R5). |
| Pesquisa feita por | ChatGPT Work |
| Versão do prompt | 6 (28 de novembro de 2026): mesma parte comum dos prompts 01 a 07 da Onda 2; a regra de profundidade foi adaptada ao público técnico |
| Arquivo que o ChatGPT deve entregar | `ConteudoBruto_construindo-servidores-mcp-hands-on.txt` |

## Como usar

1. Abra o ChatGPT Work e cole **todo** o bloco "Prompt" abaixo, sem alterar nada.
2. Quando a pesquisa terminar, baixe o arquivo `ConteudoBruto_construindo-servidores-mcp-hands-on.txt` e salve em `Pesquisa Conteudo Onda 2/conteudo-bruto/construindo-servidores-mcp-hands-on/`.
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

Data de hoje: 28 de novembro de 2026. Tudo o que você encontrar precisa ser confrontado com esta
data: ferramentas de IA mudam de nome, de preço e de menu em poucas semanas.

# OS CURSOS QUE SERÃO CRIADOS COM ESTA PESQUISA
- Assunto: Construindo Servidores MCP (registro no catálogo: construindo-servidores-mcp-hands-on, nível Hands On)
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
- Ferramenta(s)-âncora: Claude Code (o agente que escreve e testa o servidor), SDKs oficiais do MCP (Python e TypeScript) e MCP Inspector
- Tema: MCP
- Competência que os cursos desenvolvem: Expor dados e ferramentas próprias via MCP
- Tarefa observável (o que o aluno precisa conseguir fazer ao final):
  Construir e publicar um servidor MCP simples e conectá-lo a um assistente.
- Público:
  - Desenvolvedores e equipes de TI (trilha Construindo com MCP).
- Pré-requisito do aluno: Ter feito MCP - Essentials (sabe o que é o protocolo e usa conectores prontos) e Claude Code no VSCode - Hands On (sabe instalar e usar o Claude Code). Lê código e usa o terminal, mas nunca construiu um servidor MCP. Diga qual é o mínimo de instalação de que ele vai precisar.
  Para o curso Hands On, o aluno terá feito também o Essentials deste assunto.
- Idioma e país do público: português, Brasil.
- Onde o curso se encaixa:
  - T6 — Construindo com MCP (técnica) (posição 3 de 6; antes vem Claude Code no VSCode - Hands On; depois vem MCP com Claude - Hands On; a trilha termina com Segurança em MCP - Essentials e Multiagentes - Essentials)
- O que NÃO é deste assunto (é assunto de outros cursos, com pesquisa própria;
  pesquise só o suficiente para delimitar a fronteira):
  - O que é o MCP e como usar conectores prontos no Claude e no ChatGPT — curso MCP - Essentials, já publicado (aqui entra só uma revisão curta).
  - Operar fluxos de trabalho com conectores no Claude — curso MCP com Claude - Hands On.
  - Usar conectores e o modo desenvolvedor no ChatGPT do ponto de vista de quem usa — curso MCP com ChatGPT (aqui entra só o que é preciso para conectar o servidor construído e testar).
  - Ameaças, auditoria e governança de servidores MCP (envenenamento de ferramenta, injeção de prompt, rug pull, cadeia de suprimentos, políticas corporativas) — curso Segurança em MCP (aqui entra o mínimo de segurança que todo servidor precisa ter: validar entradas, não expor segredos, autenticação, menor privilégio).
  - Uso geral do Claude Code (instalação, comandos, permissões, CLAUDE.md) — curso Claude Code no VSCode, já publicado.
  - Orquestrar vários agentes — curso Multiagentes.
  - Automação com n8n e Zapier — cursos próprios (o n8n como servidor ou cliente MCP entra só na comparação).

# POR QUE A EQUIPE PRECISA DE CADA COISA
- O curso é escrito no estilo "Para Leigos": o aluno é inteligente e técnico, mas
  nunca construiu um servidor MCP. Por isso a equipe precisa de definições
  simples e de analogias para cada termo do protocolo.
- O curso não usa capturas de tela: a navegação é descrita por caminhos de menu,
  como "Aplicativo > Menu > Submenu > Opção", e os comandos são escritos por
  extenso. Por isso os nomes de menus, botões, opções e comandos precisam vir
  EXATAMENTE como aparecem na interface e na documentação, em português e em
  inglês, quando houver as duas versões.
- Cada exercício precisa poder ser feito pelo aluno sozinho. Por isso a equipe
  precisa do passo a passo real, do plano (gratuito ou pago) que libera cada
  recurso e dos erros mais comuns.
- O curso Hands On ensina fazendo. Por isso a equipe precisa de MATERIAIS DE
  PRÁTICA prontos (APIs públicas sem chave, conjuntos de dados abertos,
  repositórios de exemplo oficiais) que o aluno consiga usar sem login e sem
  pagar, e do resultado esperado de cada prática, para que ele mesmo confira se
  acertou.
- A ementa completa precisa da visão integral do assunto. Por isso a equipe
  precisa também do contexto (história, estado da arte, debates, normas,
  pesquisas independentes), e não só do passo a passo.
- O curso não pode inventar funcionalidade. Por isso todo fato precisa de fonte e
  de data.

# REGRA DE PROFUNDIDADE (IMPORTANTE)
Pesquise na profundidade do público descrito acima (desenvolvedor que vai
construir o primeiro servidor), e não na de quem mantém o protocolo.
- Neste assunto, o código do servidor, os SDKs, os conceitos do protocolo que o
  servidor implementa (ferramentas, recursos, prompts, transportes stdio e
  Streamable HTTP, autorização OAuth em servidores remotos) e os comandos para
  testar, conectar e publicar FAZEM PARTE do que o aluno vê e faz: não vão para
  o apêndice.
- Priorize o que o aluno VÊ e FAZ: que comando rodar, que arquivo criar, o que
  aparece no MCP Inspector e no assistente, como saber que a ferramenta foi
  chamada, como corrigir o erro, como publicar e como desfazer.
- Vão para o APÊNDICE TÉCNICO os detalhes que o primeiro servidor não precisa:
  mensagens JSON-RPC completas, negociação de versão, recursos avançados do
  protocolo (sampling, elicitation, roots, tasks, notificações de progresso),
  SDKs de outras linguagens, escalabilidade e operação em produção.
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
1. Estado atual do protocolo: versão vigente da especificação (data), o que mudou nas últimas versões que afeta quem constrói servidor (Streamable HTTP no lugar de HTTP+SSE, autorização OAuth 2.1, saída estruturada, anotações de ferramentas, elicitation, tasks), quem governa o MCP hoje (doação à Agentic AI Foundation / Linux Foundation — confirmar data e nome) e o que está anunciado para as próximas versões.
2. Anatomia de um servidor: as três primitivas que o servidor oferece (tools, resources, prompts), quando usar cada uma, como o assistente decide chamar uma ferramenta (nome, descrição, esquema de entrada), anotações (readOnlyHint, destructiveHint etc.), saída estruturada e erros. Exemplos oficiais mínimos em Python e TypeScript.
3. SDKs oficiais: SDK Python (inclusive o FastMCP que vem nele e a diferença para o FastMCP independente), SDK TypeScript e os demais SDKs oficiais; versão atual de cada um, como instalar (uv, pip, npm), requisitos (versão de Python e Node) e o tutorial oficial "Build a server" passo a passo, com o código completo.
4. Construir com Claude Code: como pedir ao Claude Code para criar um servidor MCP (guias oficiais da Anthropic e do modelcontextprotocol.io para construir servidores com LLM, arquivo llms-full.txt), skills ou plugins oficiais para isso (por exemplo "mcp-builder" das Anthropic Skills — confirmar), boas práticas de prompt e erros comuns do agente nesse trabalho.
5. Testar e depurar: MCP Inspector (como abrir, o que cada aba mostra, como chamar uma ferramenta manualmente), logs (por que não escrever em stdout num servidor stdio), onde ficam os logs do Claude Desktop e do Claude Code, erros mais comuns de quem está começando e como resolvê-los.
6. Conectar a um assistente: servidor local (stdio) no Claude Code (claude mcp add, escopos local/projeto/usuário, .mcp.json) e no Claude Desktop (claude_desktop_config.json e extensões .mcpb); servidor remoto como conector personalizado no Claude (planos que permitem, caminho de menu) e no ChatGPT (modo desenvolvedor, Apps SDK, planos que permitem, caminho de menu); outros clientes (VS Code/GitHub Copilot, Cursor, Gemini CLI) só na comparação.
7. Publicar: o que significa "publicar" um servidor MCP — (a) pacote no npm ou PyPI rodado com npx/uvx; (b) extensão .mcpb para o Claude Desktop; (c) servidor remoto hospedado (Cloudflare Workers, Vercel, Google Cloud Run, AWS, Azure — guias oficiais, plano gratuito de cada um, custo); (d) cadastro no MCP Registry oficial (registry.modelcontextprotocol.io, CLI mcp-publisher, server.json, verificação de nome) e em diretórios (Anthropic Connectors Directory, diretório de apps do ChatGPT). Qual é o caminho mais simples, gratuito e sem cartão de crédito para o aluno publicar um servidor de exercício.
8. Autenticação e segredos no mínimo necessário: quando o servidor precisa de autenticação, OAuth 2.1 na especificação em linguagem simples, provedores que facilitam (por exemplo o OAuth da Cloudflare, Auth0, WorkOS — confirmar), como guardar chaves de API em variáveis de ambiente e não no código, e os cuidados mínimos da documentação oficial (security best practices) que todo servidor de iniciante deve seguir.
9. Comparação com alternativas: servidor MCP × API REST comum × function calling direto × plugins/GPT Actions × skills do Claude; frameworks de terceiros (FastMCP independente, mcp-framework, Cloudflare Agents SDK, Vercel MCP adapter, xmcp) e geradores de servidor a partir de OpenAPI. Fonte oficial de cada linha; avaliação de qualidade só em fontes independentes.
10. Casos reais e publicados de empresas e equipes que construíram servidores MCP próprios (de preferência brasileiras: bancos, governo, varejo, software), cada um com quem, para quê, resultado e fonte. Números de adoção (servidores no registro, downloads dos SDKs) com data e fonte.
11. Materiais de prática: 3 a 5 APIs públicas ou bases abertas sem chave e sem login que sirvam para o aluno construir um servidor útil (de preferência brasileiras: BrasilAPI, IBGE, Banco Central/SGS, Portal da Transparência — confirmar quais exigem chave), cada uma com link testado, o que devolve e um resultado conhecido que sirva de gabarito; repositórios de exemplo oficiais (modelcontextprotocol/servers, quickstart-resources) e servidores de referência (everything, filesystem, fetch, memory) com o que cada um demonstra.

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
Neste curso, procure especialmente os materiais abaixo; cada um deve aparecer em MATERIAIS PARA BAIXAR ou como NÃO ENCONTRADO: especificação MCP vigente e changelog (arquivos do repositório oficial); tutoriais oficiais "Build a server" e de conexão a servidores locais e remotos; documentação dos SDKs Python e TypeScript (README e exemplos); documentação do MCP Inspector; guia oficial de boas práticas de segurança do MCP; documentação do MCP Registry (server.json, mcp-publisher); documentação de MCP do Claude Code e de conectores personalizados do Claude; documentação do modo desenvolvedor e do Apps SDK do ChatGPT; guias oficiais de deploy de servidor MCP remoto (Cloudflare, Vercel, Google Cloud, AWS, Azure); especificação das extensões .mcpb; skill oficial mcp-builder (se existir); artigos e relatórios independentes sobre qualidade e segurança de servidores MCP (PDF); vídeos oficiais de construção de servidor (Anthropic, Linux Foundation/MCP Dev Summit), indicando os que têm transcrição para baixar.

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
ConteudoBruto_construindo-servidores-mcp-hands-on.txt, para download. Não use Markdown nem tabelas complexas: use
os separadores e a estrutura abaixo. Use exatamente este cabeçalho e estes
títulos e numeração de seções; não renomeie, não junte nem crie seções.

================================================================
CONTEÚDO BRUTO — Construindo Servidores MCP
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
