# Edicoes de texto (fase A) - Claude Desktop - Hands On
# (prefixo do arquivo, bloco, caminho no bloco, trecho antigo, trecho novo)
L1, L2, L3 = "licao_01", "licao_02", "licao_03"

EDICOES = [
    # ---------- Licao 1 ----------
    # Abertura: nomear o MCP (pedido da checklist: "Nomear MCP")
    (L1, 0, "items[0].paragraph",
     "algo que o navegador não faz. Essa capacidade",
     "algo que o navegador não faz. É também no app de desktop que o Claude se liga a programas e pastas do seu computador por meio de <strong>extensões</strong>, que usam o <strong>MCP (Model Context Protocol)</strong>, o padrão aberto de conexão que você conheceu em MCP - Essentials. Essa capacidade"),
    # Pre-requisito: o plano gratuito instala o app, mas nao libera Code e Cowork
    (L1, 5, "items[1].paragraph",
     "Conta Anthropic adequada",
     "Conta Anthropic em plano pago (Pro ou superior)"),
    # Passo: requisito de macOS (ajuda oficial: macOS 13 Ventura ou superior)
    (L1, 6, "items[2].description",
     "Confirme que a versão do macOS é 12 ou superior.",
     "Confirme que a versão do macOS é 13 (Ventura) ou superior."),
    # Passo: plano. O app instala no plano gratuito; Code e Cowork pedem plano pago.
    (L1, 6, "items[3].description",
     "<p><strong>Atenção:</strong> Se o seu plano for gratuito, o app desktop não estará disponível.</p>",
     "<p><strong>Atenção:</strong> no plano gratuito, o app instala e a aba Chat funciona, mas as abas Code e Cowork pedem um plano pago. Como este curso usa a aba Code a partir da Lição 2, confirme o plano antes de seguir.</p>"),
    # Passo: instalacao no macOS (o "repita o processo" nao orientava nada)
    (L1, 6, "items[5].description",
     "Arraste o aplicativo para a pasta Aplicativos. Se necessário, repita o processo.",
     "Abra o arquivo .dmg baixado e arraste o Claude para a pasta Aplicativos. Na primeira vez que abrir o app, o macOS pode avisar que ele foi baixado da internet: clique em \"Abrir\" para continuar."),
    # Solucao de problemas: caminho errado no macOS e risco de apagar configuracoes
    (L1, 8, "items[1].description",
     "<p>Feche o app, delete a pasta de cache (%APPDATA%\\Claude no Windows ou ~/.cache/Claude no macOS) e abra novamente.</p>",
     "<p>Feche o app por completo (também pelo ícone perto do relógio, no Windows, ou na barra de menus, no macOS) e abra de novo. Se o loop continuar, renomeie a pasta de dados do app (%APPDATA%\\Claude no Windows ou ~/Library/Application Support/Claude no macOS) em vez de apagá-la: é nela que ficam suas configurações e extensões, e assim você pode voltar atrás.</p>"),
    (L1, 8, "items[2].description",
     "<p>Seu plano atual não inclui o desktop; verifique o plano na sua conta em claude.ai.</p>",
     "<p>O app está instalado, mas o seu plano não inclui a aba Code, que pede um plano pago (Pro ou superior). Confira o plano na sua conta em claude.ai; a aba Chat continua funcionando no plano gratuito.</p>"),
    # Quer ir alem: as configuracoes viram o lugar das extensoes (MCP)
    (L1, 11, "items[2].title",
     "Explore as configurações do app",
     "Encontre as extensões (MCP) nas configurações"),
    (L1, 11, "items[2].description",
     "<p>Procure no menu do app a opção de configurações e explore o que pode ser ajustado.</p>",
     "<p>Abra as configurações do app e procure a área de extensões. Na versão atual, o caminho é Settings &gt; Desktop app e, ao lado de Extensions, \"Manage\" (em versões anteriores, Settings &gt; Extensions). Clique em \"Browse extensions\" só para conhecer o diretório: cada extensão é um servidor MCP empacotado, que você instala com um clique para o Claude usar um programa ou uma pasta do seu computador. Não instale nada agora; antes, vale fazer as práticas de segurança da Lição 2.</p>"),

    # ---------- Licao 2 ----------
    # Curiosidade tecnica: Code (le arquivos) x extensoes MCP (ligam o Chat a ferramentas locais)
    (L2, 3, "items[0].paragraph",
     "sem você precisar fazer nada manualmente.</p>",
     "sem você precisar fazer nada manualmente.</p><p>Há um segundo diferencial, que não depende da aba Code: as extensões de desktop. Elas usam o MCP (Model Context Protocol) para dar ao Claude, também na aba Chat, acesso a ferramentas do seu computador, como uma pasta escolhida por você. É por isso que as regras de proteção desta lição valem para qualquer pasta que você abrir ou compartilhar com o Claude, seja na aba Code ou por uma extensão.</p>"),
    # Accordion Chat: "nao acessa arquivos" so vale sem extensoes
    (L2, 4, "items[0].description",
     "Ela não acessa arquivos do seu computador, então é ideal para interações rápidas e seguras.",
     "Por padrão, ela não acessa arquivos do seu computador, então é ideal para interações rápidas e seguras. Isso muda se você instalar uma extensão de desktop (MCP) que dê acesso a pastas ou programas: aí o Chat também passa a usá-los, sempre pedindo sua permissão."),
    # Resumo da pratica Chat x Code
    (L2, 6, "items[1].description",
     "Perceba como a aba Chat responde perguntas gerais sem acessar arquivos,",
     "Perceba como a aba Chat responde perguntas gerais sem acessar arquivos (nenhuma extensão está instalada),"),
    # Passo 7 (.env): o texto nao dizia o que observar nem o que o .gitignore faz de fato
    (L2, 11, "items[7].description",
     "Observe a resposta e lembre-se: o importante é saber que arquivos sensíveis precisam de cuidado extra.",
     "Observe a resposta. O .gitignore avisa ao Git que o .env não deve ser versionado nem compartilhado, mas não esconde o arquivo do Claude: se ele estiver na pasta aberta, o Claude pode lê-lo. Por isso, a regra prática é não guardar segredos reais dentro da pasta do projeto (aqui o conteúdo é fictício de propósito). O mesmo vale para pastas que você liberar a uma extensão MCP."),
    # Resumo da estruturacao segura: alinhar ao que o .gitignore faz
    (L2, 11, "items[1].description",
     ".gitignore sinalizando que arquivos como o .env não devem ser compartilhados.",
     ".gitignore sinalizando que arquivos como o .env não devem ser compartilhados. Você também viu o limite dessa proteção: o que está na pasta aberta pode ser lido pelo Claude."),

    # ---------- Licao 3 ----------
    # Introducao do processo (dizia "Neste modulo, voce aprendera")
    (L3, 9, "items[0].description",
     "<p>Neste módulo, você aprenderá como revisar alterações utilizando a diff view, aceitar ou rejeitar sugestões, interromper tarefas em andamento e validar o ciclo completo de revisão no Claude Desktop.</p>",
     "<p>Agora você vai usar a aba Code para pedir uma alteração no README.md do projeto meu-projeto-claude, criado na Lição 2. Nos próximos passos, você revisa a alteração na diff view, aceita ou rejeita, interrompe uma tarefa no meio e fecha o ciclo completo de revisão.</p>"),
    # Passos do ciclo: o curso nao dava o prompt nem o pedido amplo do roteiro (Modulo 4, demonstracao guiada)
    (L3, 9, "items[2].description",
     "<p>Na aba Code, após pedir uma alteração, observe a tela de diferenças (diff view).",
     "<p>Com o projeto meu-projeto-claude aberto na aba Code, envie o prompt: CONTEXTO: Este projeto tem um arquivo README.md que descreve [seu contexto real]. TAREFA: Reescreva a seção \"O que é isso\" do README.md deixando o texto mais claro e direto, em no máximo três frases. LIMITE: Não remova nem adicione seções. Não altere o restante do arquivo. FORMATO: Entregue apenas o texto novo da seção, sem comentários adicionais.</p><p>Quando a resposta chegar, observe a tela de diferenças (diff view)."),
    (L3, 9, "items[3].description",
     "<p>Se gostar da sugestão, clique em \"Accept\". Se não gostar, clique em \"Reject\" e reformule o prompt com mais detalhes.</p>",
     "<p>Antes de decidir, confira se a alteração respeitou o que você pediu: só a seção \"O que é isso\" mudou? Ficou em até três frases? Se sim, clique em \"Accept\". Se não, clique em \"Reject\", anote o motivo e reformule o prompt deixando mais claro o limite que não foi respeitado.</p>"),
    (L3, 9, "items[4].description",
     "<p>Se o Claude começar a executar algo fora do esperado, clique no botão \"Stop\" (ou \"Cancel\") durante a resposta. Reformule o pedido para ajustar o escopo.</p>",
     "<p>Envie um pedido amplo de propósito: \"Reescreva todos os arquivos deste projeto melhorando o texto de cada um.\" Espere de 3 a 5 segundos e clique no botão \"Stop\" (ou \"Cancel\"), na parte inferior da janela. Depois, redirecione: \"Na verdade, só quero que você melhore o texto do README.md. Apenas esse arquivo.\" O Claude deve retomar o trabalho só nesse arquivo.</p>"),
    # Quer ir alem: proximo passo concreto da trilha (MCP com extensoes e conectores)
    (L3, 11, "items[0].paragraph",
     "<p>Pronto para aprofundar ainda mais? Explore as sugestões abaixo para elevar seu domínio sobre prompts e fluxos de trabalho com o Claude Desktop.</p>",
     "<p>As sugestões abaixo são opcionais e reforçam o que você praticou. Na trilha Agentes e MCP, o próximo passo é ligar o Claude a outros serviços por meio do MCP: em MCP com ChatGPT você compara como o mesmo protocolo funciona em outro assistente, e em Segurança em MCP aprende a avaliar uma extensão ou um conector antes de liberá-lo.</p>"),
]
