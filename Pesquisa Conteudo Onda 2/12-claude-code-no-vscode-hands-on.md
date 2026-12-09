# Pesquisa de conteúdo bruto — Claude Code no VSCode (atualização: MCP e subagentes)

| Campo | Valor |
|---|---|
| Assunto | Claude Code no VS Code: estado atual da extensão, servidores MCP no Claude Code e subagentes |
| Registro no catálogo | `claude-code-no-vscode-hands-on` (nível Hands On, curso **já publicado**) |
| Produtos que sairão desta pesquisa | Oficina nova (ou duas) de MCP e subagentes para o Hands On, atualização das oficinas existentes e base para atualizar a ementa |
| Onda | Curso existente; atualização da R10 (Existentes), puxada para fechar a T6 |
| Ferramenta-âncora | Extensão Claude Code para VS Code (Anthropic), com o terminal integrado do VS Code |
| Tema | Programação com IA e MCP |
| Trilhas | T4 — Programação com IA (posição 5 de 7; antes vem ChatGPT CODEX - Essentials; depois vem ChatGPT CODEX - Hands On); T6 — Construindo com MCP (técnica) (posição 2 de 6; antes vem MCP - Essentials; depois vem Construindo Servidores MCP - Hands On) |
| Por que agora | Depois da série MCP da R5 e do MCP com Claude, a T6 só depende desta atualização: a checklist pede "Módulo MCP e subagentes: nova geração no Rise". |
| Atenção | O curso atual (v1, publicado em 30/06/2026, revisado em 09/12/2026) tem 4 oficinas e 1 projeto final em Python (notas.py e turma.py). A pesquisa serve a uma oficina NOVA e a correções nas existentes, não a um curso do zero. A fronteira com MCP com Claude (prompt 11) é importante: lá entra o fluxo com VÁRIOS conectores; aqui, o primeiro servidor MCP ligado ao Claude Code dentro do VS Code, a serviço do trabalho com código. |
| Pesquisa feita por | ChatGPT Work (ou direto nas fontes) |
| Versão do prompt | 6 (9 de dezembro de 2026): mesma parte comum dos prompts 01 a 11 da Onda 2; "OS CURSOS QUE SERÃO CRIADOS" foi adaptado a uma atualização de curso existente, e a regra de profundidade ao público técnico da T4 e da T6 |
| Arquivo que o ChatGPT deve entregar | `ConteudoBruto_claude-code-no-vscode-hands-on.txt` |

## Como usar

1. Abra o ChatGPT Work e cole **todo** o bloco "Prompt" abaixo, sem alterar nada.
2. Quando a pesquisa terminar, baixe o arquivo `ConteudoBruto_claude-code-no-vscode-hands-on.txt` e salve em `Pesquisa Conteudo Onda 2/conteudo-bruto/claude-code-no-vscode-hands-on/`.
3. Abra a seção **MATERIAIS PARA BAIXAR** do arquivo e baixe cada item para a mesma pasta, com o nome sugerido. Esses materiais fazem parte do conteúdo bruto: o .txt sozinho não basta.
4. Abra a seção **PÁGINAS PARA SALVAR** e salve cada página como PDF na mesma pasta (no navegador: Imprimir > Salvar como PDF), com o nome sugerido. É onde fica o texto oficial completo que o ChatGPT só resume.
5. Leia a seção **LACUNAS E PONTOS A VERIFICAR** antes de começar a ementa. Tudo o que estiver lá precisa de conferência humana.

## Prompt

```text
# PAPEL
Você é um pesquisador de conteúdo a serviço de uma equipe brasileira de design
instrucional (IAClube.com). Sua tarefa é pesquisar na internet e reunir o CONTEÚDO
BRUTO de que a equipe precisa para, depois, atualizar a ementa e o roteiro de um
curso Hands On que já existe e escrever oficinas novas para ele. Você NÃO vai escrever o curso, a ementa nem o plano de aula: vai coletar,
transcrever, organizar e referenciar a matéria-prima. Prefira material demais a
material de menos: a equipe corta depois, mas não consegue usar o que você não
trouxe.

Data de hoje: 9 de dezembro de 2026. Tudo o que você encontrar precisa ser confrontado com esta
data: ferramentas de IA mudam de nome, de preço e de menu em poucas semanas.

# O CURSO QUE SERÁ ATUALIZADO COM ESTA PESQUISA
- Assunto: Claude Code no VS Code — a extensão oficial, o uso de servidores MCP
  pelo Claude Code e os subagentes (registro no catálogo:
  claude-code-no-vscode-hands-on, nível Hands On)
- Situação: o curso JÁ EXISTE e está publicado. Hoje ele tem 4 oficinas e 1
  projeto final, todos em Python, no painel da extensão: (1) instalar e entrar
  com a conta; (2) fazer o Claude explicar um arquivo (notas.py) com prompts
  com contexto; (3) refatorar com o ciclo analisar, planejar, executar e
  revisar o diff; (4) plantar um bug, descrevê-lo e corrigir com revisão;
  projeto final: refatorar um módulo legado (turma.py). Ele não trata de MCP
  nem de subagentes.
- O que vai sair desta pesquisa: TRÊS produtos, e esta pesquisa precisa
  sustentar todos eles sozinha:
  1. Uma ou duas OFICINAS NOVAS para o Hands On (de 20 a 30 minutos cada,
     autoinstrucionais: o aluno estuda sozinho, sem professor), sobre ligar um
     servidor MCP ao Claude Code no VS Code e usá-lo no trabalho com código, e
     sobre delegar partes de uma tarefa a subagentes. Cada oficina parte de um
     problema real e o aluno aprende resolvendo-o. Foco na execução: passo a
     passo, materiais de prática e critérios para saber que deu certo.
  2. A atualização das oficinas existentes: tudo o que mudou na extensão desde
     junho de 2026 (instalação, login, ícones, painel, modos de permissão,
     revisão de diffs, referência a arquivos) e que deixaria um passo do curso
     errado ou desatualizado.
  3. A base para atualizar a ementa do curso (visão integral do assunto:
     conceitos, ferramentas, métodos, riscos, casos, carga horária).
  Por isso, traga TUDO o que existir de relevante sobre a extensão, o MCP no
  Claude Code e os subagentes — do básico ao uso avançado do público descrito
  abaixo. Na dúvida entre incluir ou não, inclua.
- Ferramenta(s)-âncora: extensão Claude Code para VS Code (Anthropic), usada no
  Windows, no macOS e no Linux, com o terminal integrado do VS Code e o Claude
  Code em linha de comando (CLI) quando a extensão não oferecer o recurso
- Tema: Programação com IA e MCP
- Competência que o curso desenvolve: Programar com assistência do Claude Code
  no VS Code, estendendo-o com servidores MCP e subagentes
- Tarefa observável (o que o aluno precisa conseguir fazer ao final):
  Ligar um servidor MCP ao Claude Code no VS Code, usar as ferramentas dele numa
  tarefa de código e delegar parte do trabalho a um subagente, revisando cada
  alteração antes de aceitar.
- Público:
  - Desenvolvedores e estudantes de computação (trilha Programação com IA).
  - Desenvolvedores e equipes de TI (trilha Construindo com MCP).
- Pré-requisito do aluno: Ter feito Claude Code no VSCode - Essentials (ou as
  oficinas 1 a 4 deste curso) e MCP - Essentials (sabe o que é o protocolo, o
  que é cliente e servidor e o que é uma ferramenta MCP). Programa em Python ou
  JavaScript no nível básico, usa o terminal e lê arquivos JSON e Markdown.
  Diga qual é o mínimo de instalação de que ele vai precisar (VS Code, Node.js,
  Python, Git, CLI do Claude Code) e o plano necessário.
- Idioma e país do público: português, Brasil.
- Onde o curso se encaixa:
  - T4 — Programação com IA (posição 5 de 7; antes vem ChatGPT CODEX - Essentials; depois vem ChatGPT CODEX - Hands On)
  - T6 — Construindo com MCP (técnica) (posição 2 de 6; antes vem MCP - Essentials; depois vem Construindo Servidores MCP - Hands On, e mais adiante MCP com Claude - Hands On)
- O que NÃO é deste assunto (é assunto de outros cursos, com pesquisa própria;
  pesquise só o suficiente para delimitar a fronteira):
  - O que é o MCP, arquitetura do protocolo e conectores prontos no claude.ai (Drive, Agenda, Gmail) — cursos MCP - Essentials e MCP - Hands On, já publicados (aqui entra só uma revisão de uma tela).
  - Construir e publicar o próprio servidor MCP (SDKs, código do servidor, hospedagem, MCP Inspector) — curso Construindo Servidores MCP, o próximo da T6 (aqui entra só ligar ao Claude Code um servidor que já existe).
  - Fluxos que combinam VÁRIOS conectores, conectores personalizados no claude.ai, extensões .mcpb do Claude Desktop e importação da configuração do Desktop — curso MCP com Claude (aqui entra um servidor, ou no máximo dois, a serviço de uma tarefa de código).
  - Ameaças e governança de MCP em profundidade (envenenamento de ferramenta, rug pull, cadeia de suprimentos, políticas corporativas) — curso Segurança em MCP (aqui entra o uso seguro: permissões, aprovação de ações, escolha de servidores confiáveis, segredos fora do repositório, riscos de injeção de prompt).
  - Orquestrar vários agentes em fluxos longos, equipes de agentes e agentes em segundo plano como assunto principal — curso Multiagentes (aqui entra o subagente como recurso do Claude Code: o que é, quando usar e como criar e chamar um).
  - Uso do Claude Code fora do VS Code (só no terminal, em JetBrains, no Claude Desktop, na web, no GitHub Actions) e o SDK de agentes — fora deste curso (aqui entram só as diferenças que o aluno do VS Code precisa saber, como o que só existe na CLI).
  - Cursor, GitHub Copilot, Codex e Gemini Code Assist — cursos próprios (aqui entram só na comparação).

# POR QUE A EQUIPE PRECISA DE CADA COISA
- O curso é escrito no estilo "Para Leigos": o aluno é inteligente e técnico, mas
  nunca ligou um servidor MCP ao Claude Code nem criou um subagente. Por isso a
  equipe precisa de definições simples e de analogias para cada termo técnico.
- O curso não usa capturas de tela: a navegação é descrita por caminhos de menu,
  como "Aplicativo > Menu > Submenu > Opção", e os comandos e arquivos de
  configuração são escritos por extenso. Por isso os nomes de menus, botões,
  opções e comandos precisam vir EXATAMENTE como aparecem na interface e na
  documentação, em português e em inglês, quando houver as duas versões.
- Cada exercício precisa poder ser feito pelo aluno sozinho. Por isso a equipe
  precisa do passo a passo real, do plano (gratuito ou pago) que libera cada
  recurso e dos erros mais comuns.
- O curso Hands On ensina fazendo. Por isso a equipe precisa de MATERIAIS DE
  PRÁTICA prontos (pequenos projetos de código de exemplo, repositórios públicos,
  arquivos de dados, APIs públicas sem chave, servidores MCP públicos sem login
  ou que rodam na máquina do aluno sem conta) que o aluno consiga usar sem pagar
  além do plano do Claude, e do resultado esperado de cada prática, para que ele
  mesmo confira se acertou.
- As oficinas novas entram num curso que já usa os arquivos notas.py e turma.py.
  Por isso, ideias de exercício que continuem esses arquivos (ou um projeto
  Python pequeno parecido) valem mais que um projeto novo do zero.
- A ementa completa precisa da visão integral do assunto. Por isso a equipe
  precisa também do contexto (história, estado da arte, debates, normas,
  pesquisas independentes), e não só do passo a passo.
- O curso não pode inventar funcionalidade. Por isso todo fato precisa de fonte e
  de data.

# REGRA DE PROFUNDIDADE (IMPORTANTE)
Pesquise na profundidade do público descrito acima (quem programa com o Claude
Code no VS Code e vai USAR servidores MCP e subagentes), e não na de quem
constrói servidores MCP ou mantém o Claude Code.
- Neste assunto, os comandos e arquivos que o aluno roda ou edita ("claude mcp
  add", "claude mcp list", /mcp, .mcp.json, os escopos local, projeto e usuário,
  arquivos de subagente em .claude/agents/ com o cabeçalho YAML, /agents,
  @agent-nome, CLAUDE.md quando ele afeta MCP ou subagentes, configurações da
  extensão) FAZEM PARTE do que o aluno vê e faz: não vão para o apêndice. O
  código Python ou JavaScript que o aluno lê e confere nos exercícios também faz
  parte do curso.
- Priorize o que o aluno VÊ e FAZ: onde clicar no VS Code, que comando rodar no
  terminal integrado, que arquivo editar, o que aparece no painel da extensão,
  que permissão o Claude pede, como saber que a ferramenta MCP certa (ou o
  subagente certo) foi chamada, como desfazer e como saber que deu certo.
- Vão para o APÊNDICE TÉCNICO: código de servidores MCP, mensagens JSON-RPC,
  detalhes do protocolo além do necessário para entender o uso, SDK de agentes,
  hooks e plugins além de uma menção, configuração de administrador além do que
  o usuário comum vê, e operação em produção.
- Não aprofunde o que está na lista "O que NÃO é deste assunto".
- Pelo menos dois terços do arquivo devem tratar do que o aluno vê e faz.
- Profundidade não é economia: dentro do assunto e do público, cubra do básico
  (para a atualização das oficinas) ao uso avançado (para as oficinas novas e a
  ementa). O limite é o público, não o tamanho do arquivo.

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
1. O que mudou na extensão desde junho de 2026, com a data de cada mudança: nome e publicador no marketplace, versão mínima do VS Code, como instalar (inclusive pelo Open VSX, para quem usa outro editor baseado no VS Code), ícones e pontos de entrada (ícone Spark na barra do editor, barra lateral, barra de status, paleta de comandos, com os nomes exatos dos comandos), login (assinatura Claude Pro, Max, Team ou Enterprise, ou conta do Claude Console; se ainda existe algum caminho com chave de API colada à mão), o que acontece no plano gratuito, pasta confiável (Restricted Mode) e o tour oficial (walkthrough). Para cada item, diga se o curso atual, que pede uma chave de API do Console e manda procurar um ícone de raio, está certo ou errado.
2. Trabalho do dia a dia no painel: modos de permissão (nomes exatos hoje, como Manual, Accept edits, Plan e Auto, e o que cada um faz), como o Claude pede permissão para editar e para rodar comandos (botões exatos, como Yes, No, Accept this change, Reject this change), como funciona o diff no VS Code, como desfazer (checkpoints, rewind, Ctrl+Z), o que entra de contexto automaticamente (arquivo aberto, seleção) e como referenciar arquivos e pastas com @, atalhos (como Alt+K ou Option+K), histórico de conversas e várias abas, e o CLAUDE.md.
3. Extensão x CLI: o que a extensão faz sozinha e o que exige o Claude Code em linha de comando no terminal integrado (instalação da CLI, comandos que só existem na CLI, como rodar "claude" no terminal do VS Code e se a extensão e a CLI compartilham configuração, histórico e servidores MCP).
4. MCP no Claude Code, do jeito que o aluno do VS Code faz: o comando /mcp no painel da extensão (o que mostra, como ligar, desligar, reconectar e autenticar um servidor), "claude mcp add" para servidores locais (stdio) e remotos (HTTP), "claude mcp list", "claude mcp get" e "claude mcp remove", os escopos local, projeto (.mcp.json) e usuário, quando usar cada um, a aprovação de servidores do .mcp.json de um projeto clonado, variáveis de ambiente e segredos (onde pôr a chave de um serviço sem colocá-la no repositório), autenticação OAuth de servidores remotos, e como o Claude mostra que chamou uma ferramenta MCP e pede permissão para usá-la.
5. Servidores MCP úteis para quem programa e que o aluno consiga usar num exercício sem custo, cada um com o comando exato de instalação testado, o que precisa (Node.js, Python, conta), o que lê e o que altera: documentação de bibliotecas (por exemplo, Context7 ou similar), GitHub (servidor oficial; o que exige token e como criar um token com permissão mínima), sistema de arquivos, banco de dados de exemplo (SQLite ou Postgres local), navegador (Playwright ou Chrome DevTools) e busca e leitura de páginas (fetch). Servidores remotos públicos e gratuitos, sem login, com URL testada e o que cada um devolve.
6. Uso de MCP numa tarefa de código: limites de quantidade de servidores e ferramentas, efeito de muitas ferramentas na janela de contexto (carregamento sob demanda, tool search, avisos de tamanho de saída), como pedir ao Claude que use uma ferramenta específica, recursos e prompts MCP (menção com @ e comandos de barra vindos de servidores), e boas práticas oficiais.
7. Subagentes: o que são (contexto próprio, ferramentas próprias, instruções próprias), por que existem (economizar contexto, especializar, paralelizar), os subagentes que já vêm no Claude Code (como Explore, Plan e general-purpose, com o nome atual de cada um), como o Claude decide delegar sozinho, e como o aluno vê no VS Code que um subagente está rodando (linhas de progresso, contagem de agentes, mapa de agentes, /tasks).
8. Criar e chamar um subagente: o arquivo Markdown com cabeçalho YAML (campos obrigatórios e opcionais, como name, description, tools, model e permissões), onde fica (.claude/agents/ no projeto ou ~/.claude/agents/ no usuário), se /agents ainda cria subagentes ou se mudou, como chamar pelo nome (@agent-nome ou pedido em linguagem natural), como limitar as ferramentas de um subagente (por exemplo, um revisor que só lê) e como dar a ele acesso a um servidor MCP. Exemplos oficiais de subagentes (revisor de código, depurador, quem roda testes) transcritos.
9. Fronteira entre subagentes, skills, comandos de barra personalizados, hooks, plugins e equipes de agentes (agent teams): o que é cada um, uma frase de quando usar, e o nome atual de cada um. Só o suficiente para o aluno não confundir: o aprofundamento é do curso Multiagentes.
10. Planos e custos: quais planos (Free, Pro, Max, Team, Enterprise) têm o Claude Code, limites de uso que afetam quem usa subagentes e muitos servidores MCP (subagentes consomem mais uso?), preços em dólar e em reais, e disponibilidade no Brasil e em português (a extensão tem interface em português?).
11. Administração em Team e Enterprise: configurações gerenciadas que bloqueiam ou liberam servidores MCP (lista de permitidos, managed-mcp.json ou equivalente) e o que o usuário vê quando um servidor é bloqueado.
12. Segurança e privacidade no uso: o que o Claude Code envia para a Anthropic, retenção e uso para treinamento por plano, injeção de prompt por conteúdo externo trazido por um servidor MCP (página web, issue do GitHub, README), escolha de servidores confiáveis, segredos fora do repositório (.env, variáveis de ambiente), permissões mínimas de token, e o que a Anthropic recomenda; cuidados com LGPD em código com dados pessoais.
13. Limitações, erros comuns e solução de problemas: servidor que não conecta (Failed to connect), comando "claude" não encontrado no terminal, Node ou npx ausentes no Windows, servidor que aparece na CLI e não na extensão (ou o contrário), OAuth que não volta para o VS Code, subagente que não é chamado, e onde ficam os logs (Claude Code: Show Logs ou equivalente).
14. Comparação com GitHub Copilot (modo agente e MCP no VS Code), Cursor, Codex e Gemini Code Assist em MCP e em subagentes, recurso a recurso, com fonte oficial de cada linha.
15. Casos reais e publicados de desenvolvedores e equipes, de preferência brasileiras, usando servidores MCP ou subagentes no Claude Code, cada um com quem, para quê, resultado e fonte.
16. Materiais de prática sem custo: um projeto Python pequeno que continue o notas.py e o turma.py do curso (ou um repositório público equivalente), um banco SQLite de exemplo, uma API pública sem chave, e pelo menos dois exercícios de ponta a ponta com o resultado esperado. Por exemplo: (a) ligar um servidor MCP de documentação ou de banco de dados e usá-lo para corrigir ou completar o código; (b) criar um subagente revisor que só lê o código e devolve uma lista de problemas, e comparar com a revisão feita na conversa principal.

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
Neste curso, procure especialmente os materiais abaixo; cada um deve aparecer em MATERIAIS PARA BAIXAR ou como NÃO ENCONTRADO: documentação do Claude Code sobre a extensão do VS Code, MCP, subagentes, configurações e permissões (em português e em inglês, se houver); notas de versão (changelog) do Claude Code e da extensão desde junho de 2026; página da extensão no Visual Studio Marketplace e no Open VSX; artigos da central de ajuda da Anthropic sobre o Claude Code nos planos Pro e Max; página de preços do Claude para o Brasil; política de privacidade e uso de dados do Claude Code; repositórios oficiais de exemplos de subagentes e de servidores MCP de referência; cursos oficiais da Anthropic Academy sobre Claude Code e MCP; vídeos oficiais de demonstração da extensão, de MCP e de subagentes no Claude Code, indicando os que têm transcrição.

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
ConteudoBruto_claude-code-no-vscode-hands-on.txt, para download. Não use Markdown nem tabelas complexas: use
os separadores e a estrutura abaixo. Use exatamente este cabeçalho e estes
títulos e numeração de seções; não renomeie, não junte nem crie seções.

================================================================
CONTEÚDO BRUTO — Claude Code no VSCode (MCP e subagentes)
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
[ ] O conteúdo cobre o assunto inteiro e serve aos três produtos: oficinas
    novas de MCP e subagentes, atualização das oficinas existentes e ementa.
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
