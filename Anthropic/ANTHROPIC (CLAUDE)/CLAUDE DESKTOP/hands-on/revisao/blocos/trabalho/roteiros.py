# Roteiros de insercao - Claude Desktop - Hands On
# Ordem: em cada licao, de baixo para cima, para que as posicoes sejam as do curso_base.json.
# Gera um JSON por etapa em roteiros/ (python roteiros.py)
import json, pathlib
R = []

# --- e01: Licao 3 (pos 2), antes do "Quer Ir Alem?" [11]: projeto final do Modulo 5 do roteiro
R.append({"licao": 2, "posicao": 11, "blocos": [
  {"modelo": "divider-continue-continue.json", "itens": [{"title": "Continue"}]},
  {"modelo": "text-text-heading-paragraph.json", "itens": [{
    "heading": "Projeto Final: uma sessão de trabalho real",
    "paragraph": "<p>Agora você junta tudo numa sessão só: o app instalado (Lição 1), a escolha da aba certa e a pasta-projeto segura (Lição 2), o prompt forte e a revisão da diff view (esta lição). A diferença é que, desta vez, a tarefa é sua: escolha algo do seu trabalho ou dos seus estudos que caiba em 15 minutos, como revisar um e-mail, organizar uma lista ou melhorar um trecho de relatório. Siga os passos:</p>"}]},
  {"modelo": "list-list-numbered.json", "itens": [
    {"paragraph": "<p>Confirme que o Claude Desktop está aberto e que você está logado.</p>"},
    {"paragraph": "<p>Crie a pasta projeto-final-claude em Documentos, com um README.md (nome do projeto, a tarefa desta sessão e o que você espera de qualidade), um .gitignore com as exclusões mínimas e um arquivo de conteúdo real, com nome descritivo.</p>"},
    {"paragraph": "<p>Abra a pasta projeto-final-claude na aba Code.</p>"},
    {"paragraph": "<p>Escreva um prompt forte, com Contexto, Tarefa, Limite e Formato, adaptado à tarefa do README, e envie.</p>"},
    {"paragraph": "<p>Revise a diff view linha por linha: aceite o que estiver certo, rejeite o que não estiver e anote o motivo de cada rejeição. Reformule o prompt se precisar.</p>"},
    {"paragraph": "<p>Depois de pelo menos um ciclo completo, vá à aba Chat e pergunte: \"Com base nesta sessão, que outros tipos de tarefa poderiam ser realizados neste projeto?\"</p>"},
    {"paragraph": "<p>Anote pelo menos uma sugestão que você vai testar numa próxima sessão.</p>"}]},
  {"modelo": "text-text-paragraph.json", "itens": [{"paragraph": "<p>Quando terminar, confira o resultado com a checklist abaixo. Ela usa os mesmos critérios de avaliação do curso:</p>"}]},
  {"modelo": "html-html-inline.json", "settings": {"hasCustomCompletion": True, "width": "0"}, "itens": [{"srcdoc": "@arquivo:../../html/d_l3_checklist.html"}]},
  {"modelo": "divider-continue-continue.json", "itens": [{"title": "Continue", "type": "completeBlock"}]},
]})

# --- e02: Licao 3, antes do process de revisao [9]: como ler a diff view (tela 4.8 do roteiro)
R.append({"licao": 2, "posicao": 9, "blocos": [
  {"modelo": "text-text-paragraph.json", "itens": [{"paragraph": "<p>Antes de pedir a alteração, veja como ler a tela que o Claude vai mostrar:</p>"}]},
  {"modelo": "html-html-inline.json", "settings": {"width": "0"}, "itens": [{"srcdoc": "@arquivo:../../html/d_l3_diff.html"}]},
]})

# --- e03: Licao 2 (pos 1), depois do destaque do projeto seguro [12]: questao sobre segredos
R.append({"licao": 1, "posicao": 13, "blocos": [
  {"modelo": "knowledgecheck-knowledgecheck-multiple-choice.json", "itens": [{
    "title": "Um colega sugere guardar a chave de API do projeto no README.md, porque é o arquivo que todo mundo lê primeiro. Qual é a melhor resposta?",
    "answers": [
      {"title": "Pode guardar, desde que o README.md esteja listado no .gitignore.", "correct": False,
       "feedback": "Não. O .gitignore só impede o Git de versionar o arquivo, e o README.md é justamente o arquivo feito para ser lido e compartilhado. Segredo nunca vai nele."},
      {"title": "Guarde no .env: como ele está no .gitignore, o Claude não consegue lê-lo.", "correct": False,
       "feedback": "Não. O .env é o lugar certo para segredos, mas o .gitignore não esconde nada do Claude. Se o arquivo está na pasta aberta, o Claude pode lê-lo."},
      {"title": "Segredos vão num .env listado no .gitignore e, se forem reais, de preferência fora da pasta que o Claude abre.", "correct": True,
       "feedback": "Correto. O .env separa os segredos e o .gitignore evita que eles vão para o Git. Como o Claude lê o que está na pasta aberta, chaves reais ficam melhor fora dela."},
      {"title": "Tanto faz: o Claude Desktop não lê arquivos que começam com ponto.", "correct": False,
       "feedback": "Não. Na prática da Lição 2 você pediu ao Claude para procurar o .env justamente para ver isso: arquivos com ponto na frente também ficam ao alcance dele."}]}]},
]})

# --- e04: Licao 2, antes do process de estruturacao [11]: o papel de cada arquivo (tela 3.5 do roteiro)
R.append({"licao": 1, "posicao": 11, "blocos": [
  {"modelo": "text-text-heading-paragraph.json", "itens": [{
    "heading": "Antes de criar: o papel de cada arquivo",
    "paragraph": "<p>Na aba Code, escolher a pasta já é uma decisão de segurança: o Claude passa a poder ler os arquivos de texto que estão nela. Por isso, a regra é o escopo mínimo: uma pasta só para o projeto, com três arquivos. Abra cada item para ver o papel de cada um:</p>"}]},
  {"modelo": "interactive-interactive-accordion.json", "itens": [
    {"title": "README.md: o que é e o que escrever",
     "description": "<p>Um arquivo de texto simples que descreve o projeto: para que serve, o que tem na pasta e como usar.</p><p></p><p>Ele economiza explicação: em vez de contar o contexto a cada conversa, você pede ao Claude para ler o README.md primeiro.</p>"},
    {"title": ".gitignore: o que é e o que incluir",
     "description": "<p>A lista de arquivos e pastas que o Git deve ignorar, para que não sejam versionados nem enviados a um repositório por engano.</p><p></p><p>Inclua pelo menos .env, chaves (*.key, *.pem) e pastas com dados pessoais. Atenção: ele vale só para o Git e não esconde nada do Claude.</p>"},
    {"title": ".env: por que isolar e como proteger",
     "description": "<p>O lugar padrão para senhas, chaves de API e tokens, separado do resto do projeto e sempre listado no .gitignore.</p><p></p><p>Neste curso o conteúdo dele é fictício de propósito. Com segredos reais, prefira mantê-los fora da pasta que você abre no Claude.</p>"}]},
]})

# --- e05: Licao 2, antes da questao sobre a aba Code [5]: treino das tres situacoes do roteiro (checkpoint do Modulo 2)
R.append({"licao": 1, "posicao": 5, "blocos": [
  {"modelo": "text-text-paragraph.json", "itens": [{"paragraph": "<p>Antes da pergunta, treine a escolha com três situações reais:</p>"}]},
  {"modelo": "html-html-inline.json", "settings": {"width": "0"}, "itens": [{"srcdoc": "@arquivo:../../html/d_l2_qual_aba.html"}]},
]})

# --- e06: Licao 1 (pos 0), antes do "Quer Ir Alem?" [10]: questao sobre plano gratuito x abas
R.append({"licao": 0, "posicao": 10, "blocos": [
  {"modelo": "knowledgecheck-knowledgecheck-multiple-choice.json", "itens": [{
    "title": "Uma professora instalou o Claude Desktop com a conta gratuita. A aba Chat responde normalmente, mas, ao clicar na aba Code, aparece um pedido de upgrade. O que explica isso?",
    "answers": [
      {"title": "Ela baixou o instalador errado para o processador do computador.", "correct": False,
       "feedback": "Não. Com o instalador errado o app nem chegaria a funcionar, e a aba Chat está respondendo. O pedido de upgrade é sobre o plano, não sobre a instalação."},
      {"title": "O plano gratuito libera o app e a aba Chat, mas a aba Code pede um plano pago.", "correct": True,
       "feedback": "Correto. O app instala no plano gratuito, mas as abas Code e Cowork pedem um plano pago (Pro ou superior). Por isso o curso pede para confirmar o plano antes de seguir."},
      {"title": "Ela pulou a verificação de segurança que abre no navegador.", "correct": False,
       "feedback": "Não. Sem a verificação ela não teria entrado na conta, e a aba Chat não estaria respondendo."},
      {"title": "É preciso apagar a pasta de dados do app e abrir de novo.", "correct": False,
       "feedback": "Não. Mexer na pasta de dados é para o login em loop, e mesmo assim o curso manda renomear, não apagar. Aqui o app funciona: o limite é do plano."}]}]},
]})

pasta = pathlib.Path(__file__).parent / "roteiros"
pasta.mkdir(exist_ok=True)
for i, r in enumerate(R, 1):
    (pasta / f"e{i:02d}.json").write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(R), "roteiros gravados em", pasta)

