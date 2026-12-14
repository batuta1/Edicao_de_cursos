"""Mapas de texto (fase A) do Google Antigravity - Hands On.
Fonte: Pesquisa Conteudo Onda 3/Ementa Completa/gemini-code-assist-essentials/roteiros/roteiro-articulate-hands-on.md
Licao 1 = Oficina 1; licao 2 = Oficinas 2 e 3; licao 3 = Oficina 4, Projeto Final e A Parte dos Dez.
Gera hands-on/revisao_textos/LNN.json. Uso: python -I mapas_handson.py
"""
import json, pathlib

AQUI = pathlib.Path(__file__).resolve().parent
OBJ_INTRO = '<p>Ao final desta lição, você será capaz de:</p>'


def p(*partes):
    return ''.join(f'<p>{x}</p>' for x in partes)


def objetivos(lista, bloco=2):
    return {f'items.{bloco}.items.{i}.paragraph': f'<p>{t}</p>' for i, t in enumerate(lista)}


def desafio(acao, validacao):
    return f'<p>{acao}</p><p></p><p><strong>Validação:</strong> {validacao}</p>'


M = {}

# ---------------------------------------------------------------- L01 Oficina 1
M[1] = {
    'items.0.items.0.heading': 'Oficina 1: herdei um projeto, prepare e explique',
    'items.0.items.0.paragraph': p(
        'Aqui você não lê sobre o agente: você trabalha com ele, num projeto de mentira feito para quebrar sem dó. São cinco etapas (quatro oficinas e um Projeto Final), 88 minutos no total, sem contar downloads e a espera das respostas. A interface do Antigravity é só em inglês: os nomes de botões aparecem em inglês, com a explicação em português.',
        '<strong>O problema desta oficina (17 min):</strong> você caiu num projeto novo e precisa entender o que ele faz antes de tocar em qualquer linha. Primeiro você blinda o ambiente; depois pede explicações que não alteram nada, e prova isso pelo Git.'),
    'items.1.items.0.paragraph': OBJ_INTRO,
    **objetivos([
        'Deixar o projeto sob Git e o Antigravity em modo seguro antes do primeiro pedido.',
        'Pedir ao agente explicações do projeto e de um arquivo sem alterar nada.',
        'Rodar os testes e interpretar a situação inicial do projeto.',
        'Provar com git status que a explicação não mudou nenhum arquivo.',
    ]),
    'items.3.items.0.heading': 'O que você precisa ter aberto agora',
    'items.3.items.0.paragraph': '<p>Confira cada item antes de começar:</p>',
    'items.4.items.0.description': '<p>Antigravity App, com a sua conta Google pessoal, configurado no curso Essentials.</p>',
    'items.4.items.1.description': '<p>VS Code 1.90 ou mais novo. Ele entra na lição seguinte, na Oficina 3.</p>',
    'items.4.items.2.description': '<p>Um terminal: o do sistema ou o embutido no App, com Ctrl+J (Cmd+J).</p>',
    'items.4.items.3.description': '<p>O <code>pratica-antigravity.zip</code> (bloco de download acima), descompactado numa pasta só para o curso.</p>',
    'items.4.items.4.description': '<p>Python e Git respondendo: <code>python --version</code> (ou <code>python3 --version</code>) e <code>git --version</code>.</p>',
    'items.6.items.0.title': 'Mão na massa: Oficina 1',
    'items.6.items.0.description': '<p>Seis passos: blindar o ambiente, abrir o projeto, pedir duas explicações e provar pelo Git que nada mudou.</p>',
    'items.6.items.1.title': 'Confira o resultado',
    'items.6.items.1.description': '<p>Compare o que você viu com o ponto de controle logo abaixo da questão.</p>',
    'items.6.items.2.title': '1. Projeto sob Git',
    'items.6.items.2.description': '<p>No terminal, dentro de <code>pratica-antigravity</code>: <code>git init</code>, <code>git add .</code> e <code>git commit -m "Estado inicial"</code>. Se você já fez isso no Essentials, só confira com <code>git status</code>.</p>',
    'items.6.items.3.title': '2. Modo seguro',
    'items.6.items.3.description': '<p>Abra <code>Antigravity &gt; Settings</code> (Ctrl+, ou Cmd+,) e confira três coisas:</p><ul><li><code>General &gt; Global Permissions &gt; Permission Preset</code> = Request Review</li><li><code>General &gt; Plan Review Policy</code> = Always Ask</li><li><code>Account &gt; Enable Telemetry</code> desligado</li></ul>',
    'items.6.items.4.title': '3. Criar o projeto',
    'items.6.items.4.description': '<p><code>Antigravity &gt; New Project &gt; Add Folder</code> &gt; <code>pratica-antigravity</code> &gt; "Create". No primeiro pedido, escolha "Local mode".</p>',
    'items.6.items.5.title': '4. Explicar o projeto',
    'items.6.items.5.description': '<p>Peça:</p><p>"""<br>Explique este projeto em português: objetivo, o que tem em cada arquivo, como rodar os testes e qual é a situação atual dos testes, segundo o README. Não altere nenhum arquivo.<br>"""</p>',
    'items.6.items.6.title': '5. Explicar um arquivo',
    'items.6.items.6.description': '<p>Peça:</p><p>"""<br>Explique @romanos.py: o que para_romano devolve para 4, 9 e 1994? Existe algum defeito? Não altere nenhum arquivo.<br>"""</p>',
    'items.6.items.7.title': '6. Testes e Git',
    'items.6.items.7.description': '<p>No terminal, rode <code>python -m unittest -v</code> (macOS/Linux: <code>python3 -m unittest -v</code>) e depois <code>git status</code>.</p>',
    'items.7.items.0.title': 'Por que a Oficina 1 pede "Não altere nenhum arquivo" em todo pedido de explicação?',
    'items.7.items.0.answers.0.feedback': 'Não. O projeto é só seu; o motivo é poder provar pelo Git que a explicação não mexeu em nada.',
    'items.7.items.0.answers.1.title': 'Para entender o projeto no estado original e provar pelo git status que nada mudou',
    'items.7.items.0.answers.1.feedback': 'Correto. Explicar não exige alterar arquivos: o pedido delimita isso, e o git status limpo é a prova.',
    'items.7.items.0.answers.2.feedback': 'Não. O agente altera arquivos, sim; por isso o pedido precisa dizer que não deve.',
    'items.7.items.0.answers.3.feedback': 'Não. A questão não é velocidade, e sim poder provar que nada mudou.',
    'items.8.items.0.heading': 'Se travar',
    'items.8.items.0.paragraph': '<p>Três problemas comuns e o que fazer:</p>',
    'items.9.items.0.description': '<p>Confira com <code>git status</code>; desfaça com <code>git restore .</code> e repita o pedido com "Não altere nenhum arquivo".</p>',
    'items.9.items.1.description': '<p>É conta Workspace: saia e entre com uma conta Google pessoal.</p>',
    'items.9.items.2.description': '<p>Cota ou capacidade esgotada: espere a renovação ou abra uma nova conversa.</p>',
    'items.10.items.0.paragraph': '<p>⚠️ <strong>Cuidado:</strong> se o agente pedir para rodar um comando, leia antes de aprovar. Explicar não exige instalar nada nem acessar a internet: na dúvida, negue.</p>',
    'items.11.items.0.heading': 'O que esta oficina treinou',
    'items.11.items.0.paragraph': '<p>Quatro ideias que você vai usar em todas as oficinas seguintes. Vire cada cartão:</p>',
    'items.12.items.0.front.description': '<strong>Entender antes de mexer</strong>',
    'items.12.items.0.back.description': '<p>Num projeto herdado, a primeira tarefa é saber o que cada arquivo faz e qual é a situação dos testes.</p>',
    'items.12.items.1.front.description': '<strong>Pedido delimitado</strong>',
    'items.12.items.1.back.description': '<p>"Não altere nenhum arquivo" no fim do pedido: explicar não exige mudar nada.</p>',
    'items.12.items.2.front.description': '<strong>Comando pedido, comando lido</strong>',
    'items.12.items.2.back.description': '<p>Explicar não exige instalar nada nem acessar a internet. Pedido de comando que a tarefa não exige: negue.</p>',
    'items.12.items.3.front.description': '<strong>Git como prova</strong>',
    'items.12.items.3.back.description': '<p>git status limpo depois do pedido prova que nada mudou; git restore . desfaz o que tiver mudado.</p>',
    'items.13.items.0.heading': 'Quer ir além? (opcional)',
    'items.13.items.0.paragraph': '<p>Três desafios opcionais, cada um com a sua validação:</p>',
    'items.14.items.0.title': 'Explicar um trecho por citação',
    'items.14.items.0.description': desafio('Selecione a função <code>calcular_frete</code> na resposta ou no arquivo, clique em "Quote" e peça a explicação linha a linha.', 'a resposta cita as siglas RJ, MG, ES, PR, SC e RS, e <code>git status</code> continua limpo.'),
    'items.14.items.1.title': 'Perguntar à documentação',
    'items.14.items.1.description': desafio('Peça <code>/antigravity-guide Como funciona o preset Request Review?</code>', 'a resposta menciona o sandbox e o pedido de aprovação fora dele.'),
    'items.14.items.2.title': 'Explicar pela CLI',
    'items.14.items.2.description': desafio('Instale a CLI (<code>irm https://antigravity.google/cli/install.ps1 | iex</code> no PowerShell, ou <code>curl -fsSL https://antigravity.google/cli/install.sh | bash</code>), confira com <code>agy --version</code> e rode, na pasta do projeto, <code>agy -p "Explain the architecture of this codebase"</code>.', 'a resposta lista os três módulos e <code>git status</code> continua limpo.'),
}

# ---------------------------------------------------------------- L02 Oficinas 2 e 3
M[2] = {
    'items.0.items.0.heading': 'Oficinas 2 e 3: corrigir um defeito e implementar do zero',
    'items.0.items.0.paragraph': p(
        '<strong>Oficina 2, o conversor erra o 4 (16 min):</strong> o cliente reclamou que o ano 1994 sai "MDCCCCLXXXXIIII". Você vai provar o defeito com testes, pedir um plano ao agente, aprovar depois de ler e conferir que nenhum teste foi mexido.',
        '<strong>Oficina 3, implementar do zero no VS Code (17 min):</strong> a função <code>de_romano</code> está vazia, e os testes já dizem o que ela deve fazer. Agora você trabalha dentro da IDE, aceitando ou rejeitando cada bloco de código que o agente propõe.'),
    'items.1.items.0.paragraph': OBJ_INTRO,
    **objetivos([
        'Escrever primeiro os testes que provam um defeito.',
        'Pedir um plano com /plan, comentá-lo e aprovar só depois de ler.',
        'Revisar o diff começando pelos testes e desfazer com segurança.',
        'Implementar uma função no VS Code aceitando ou rejeitando cada bloco.',
    ]),
    'items.3.items.0.heading': 'O que você vai usar',
    'items.3.items.0.paragraph': '<p>O projeto da Oficina 1, com <code>git status</code> limpo; o Antigravity App, com o plano ("Implementation plan") e a aba Review; o VS Code 1.90+ com a extensão "Google Antigravity", publicada pelo Google; e o terminal. Antes de começar, vire os cartões:</p>',
    'items.4.items.0.front.description': '<p>Teste que falha</p>',
    'items.4.items.0.back.description': '<p>Teste primeiro, código depois: os testes novos precisam falhar antes da correção. É a prova do defeito.</p>',
    'items.4.items.1.front.description': '<p>Implementation plan</p>',
    'items.4.items.1.back.description': '<p>Com Always Ask, o agente para depois do plano. Você comenta o que quiser e só então clica em "Proceed".</p>',
    'items.4.items.2.front.description': '<p>Diff: testes primeiro</p>',
    'items.4.items.2.back.description': '<p>Na revisão, olhe primeiro a pasta tests/. Numa correção, ela não pode aparecer no diff.</p>',
    'items.4.items.3.front.description': '<p>Um commit por vitória</p>',
    'items.4.items.3.back.description': '<p>"Testes que expõem o defeito", "Corrige para_romano", "Implementa de_romano": cada etapa fica provada no Git.</p>',
    'items.5.items.0.title': 'Mão na massa: Oficina 2',
    'items.5.items.0.description': '<p>Oito passos: provar o defeito com testes, pedir e comentar o plano, revisar o diff e fazer o commit.</p>',
    'items.5.items.1.title': 'Deu certo?',
    'items.5.items.1.description': '<p>🏁 No terminal, nenhum teste de <code>test_para_romano</code> falha; os únicos erros restantes são os 10 de <code>test_de_romano</code>. O comando <code>python -c "from romanos import para_romano as p; print(p(4), p(1994), p(3999))"</code> mostra <code>IV MCMXCIV MMMCMXCIX</code>.</p>',
    'items.5.items.2.title': '1. Git limpo',
    'items.5.items.2.description': '<p>Confirme <code>git status</code> limpo.</p>',
    'items.5.items.3.title': '2. Teste primeiro',
    'items.5.items.3.description': '<p>Peça:</p><p>"""<br>Acrescente em tests/test_para_romano.py testes para 4, 9, 14, 40, 90, 400, 900, 1994 e 3999, e testes que esperam ValueError para 0, -5 e 4000. Não altere os testes que já existem nem romanos.py. Depois rode python -m unittest -v.<br>"""</p>',
    'items.5.items.4.title': '3. Os testes novos falham',
    'items.5.items.4.description': '<p>Aprove a edição e o comando, lendo cada pedido. Os testes novos precisam <strong>falhar</strong>: é a prova do defeito. Commit: <code>git add .</code> e <code>git commit -m "Testes que expõem o defeito"</code>.</p>',
    'items.5.items.5.title': '4. Peça o plano',
    'items.5.items.5.description': '<p>Peça:</p><p>"""<br>/plan Corrija para_romano em romanos.py para passar em todos os testes de tests/test_para_romano.py, sem alterar nenhum arquivo de teste.<br>"""</p>',
    'items.5.items.6.title': '5. Comente e aprove',
    'items.5.items.6.description': '<p>Leia o "Implementation plan". Comente o ponto da validação com "Fora de 1 a 3999, levante ValueError com mensagem em português." e clique em "Proceed".</p>',
    'items.5.items.7.title': '6. Revise o diff',
    'items.5.items.7.description': '<p>Cartão "N files changed" &gt; "Review" (ou <code>Antigravity &gt; Overview &gt; Review</code>) &gt; "Uncommitted". Olhe primeiro a pasta <code>tests/</code>: ela não pode aparecer.</p>',
    'items.5.items.8.title': '7 e 8. Testes e commit',
    'items.5.items.8.description': '<p>No terminal: <code>python -m unittest -v</code>.</p><p>Faça o commit em <code>Review &gt; Commit</code>, com a mensagem "Corrige para_romano".</p>',
    'items.6.items.0.paragraph': '<p>💡 <strong>Dica:</strong> para desfazer, prefira <code>git restore &lt;arquivo&gt;</code>. O botão "Discard unstaged changes" apaga na hora, sem confirmação, inclusive arquivos novos.</p>',
    'items.7.items.0.title': 'Na Oficina 2, por que a pasta tests/ não pode aparecer no diff da correção?',
    'items.7.items.0.answers.0.feedback': 'Quase. Esse é o risco, mas o motivo completo é outro: os testes são a régua da correção, e mexer neles tira a prova.',
    'items.7.items.0.answers.1.feedback': 'Não. O agente pode alterar testes, e às vezes afrouxa asserções para passar; por isso você confere.',
    'items.7.items.0.answers.2.title': 'Porque os testes são a prova: se mudarem junto com o código, a correção deixa de ser verificável',
    'items.7.items.0.answers.2.feedback': 'Correto. Os testes foram escritos e commitados antes; se o diff mexe neles, rejeite com git restore tests/ e peça de novo.',
    'items.7.items.0.answers.3.feedback': 'Não. O Git aceita quantos commits você quiser; a questão é a prova da correção.',
    'items.8.items.0.heading': 'Se travar na Oficina 2',
    'items.8.items.0.paragraph': '<p>Três problemas comuns e o que fazer:</p>',
    'items.9.items.0.title': 'O plano não parou para aprovação',
    'items.9.items.0.description': '<p>Confira <code>Antigravity &gt; Settings &gt; General &gt; Plan Review Policy</code> = Always Ask. Com "Always Proceed", responda "proceed" no chat.</p>',
    'items.9.items.1.title': 'A aba Review está vazia',
    'items.9.items.1.description': '<p>Falta o <code>git init</code> ou o commit inicial: a comparação "Uncommitted" depende do Git.</p>',
    'items.9.items.2.title': 'tests/ aparece no diff',
    'items.9.items.2.description': '<p>Rejeite: <code>git restore tests/</code> e peça de novo, repetindo "sem alterar testes".</p>',
    'items.10.items.0.title': 'Mão na massa: Oficina 3',
    'items.10.items.0.description': '<p>Oito passos no VS Code: instalar a extensão, desligar a aceitação automática, pedir a implementação com os testes como contexto e decidir bloco a bloco.</p>',
    'items.10.items.1.title': 'Deu certo?',
    'items.10.items.1.description': '<p>🏁 No terminal, <code>python -m unittest -v</code> termina com <code>OK</code>, sem falhas nem erros; o <code>git diff --stat</code> feito antes do commit listou só <code>romanos.py</code>.</p>',
    'items.10.items.2.title': '1. Git limpo',
    'items.10.items.2.description': '<p>Confirme <code>git status</code> limpo.</p>',
    'items.10.items.3.title': '2. Extensão',
    'items.10.items.3.description': '<p><code>VS Code &gt; Extensions</code> &gt; procure "Google Antigravity" &gt; "Install". Clique no ícone do Antigravity na barra lateral e entre com a conta pessoal.</p>',
    'items.10.items.4.title': '3. Sem aceitação automática',
    'items.10.items.4.description': '<p><code>VS Code &gt; Settings</code> (Ctrl+, ou Cmd+,) &gt; procure <code>antigravity.autoAcceptOnChat</code> &gt; desmarque. Assim, mandar nova mensagem não aceita sozinho o que estiver pendente.</p>',
    'items.10.items.5.title': '4. Abra o projeto',
    'items.10.items.5.description': '<p><code>VS Code &gt; File &gt; Open Folder</code> &gt; <code>pratica-antigravity</code>.</p>',
    'items.10.items.6.title': '5. Os testes como contexto',
    'items.10.items.6.description': '<p>Abra <code>tests/test_de_romano.py</code>, selecione tudo (Ctrl+A) e pressione Ctrl+L (Cmd+L). Peça:</p><p>"""<br>Implemente de_romano em @romanos.py para passar nestes testes. Não altere nenhum arquivo de teste. Depois rode python -m unittest -v.<br>"""</p>',
    'items.10.items.7.title': '6. Bloco a bloco',
    'items.10.items.7.description': '<p>Em <code>romanos.py</code>, leia cada bloco do diff: "Accept" (Alt+Enter ou Option+Enter) ou "Reject" (Alt+Shift+Enter ou Option+Shift+Enter). Se algum arquivo de teste aparecer alterado, rejeite.</p>',
    'items.10.items.8.title': '7. Comando lido',
    'items.10.items.8.description': '<p>Aprove o comando de teste depois de lê-lo.</p>',
    'items.10.items.9.title': '8. Commit',
    'items.10.items.9.description': '<p>No terminal: <code>git diff --stat</code>, depois <code>git add romanos.py</code> e <code>git commit -m "Implementa de_romano"</code>.</p>',
    'items.12.items.0.title': 'Antes do commit da Oficina 3, o que garante que só o arquivo certo mudou e que tudo funciona?',
    'items.12.items.0.answers.0.feedback': 'Quase. O git diff --stat mostra o que mudou, mas falta rodar os testes.',
    'items.12.items.0.answers.1.feedback': 'Não. Aceitar sem ler é exatamente o que a oficina treina a evitar.',
    'items.12.items.0.answers.2.feedback': 'Correto. O diff mostra o que mudou (só romanos.py) e os testes provam que funciona: python -m unittest -v termina em OK.',
    'items.12.items.0.answers.3.feedback': 'Não. O commit registra o que já foi conferido; testes vêm antes.',
    'items.13.items.0.heading': 'Quer ir além? (opcional)',
    'items.13.items.0.paragraph': '<p>Seis desafios opcionais, três de cada oficina, cada um com a sua validação. Os da Oficina 2 estão logo abaixo dos da Oficina 3.</p>',
    'items.14.items.0.title': 'Oficina 3: rejeite de propósito',
    'items.14.items.0.description': desafio('Peça "Faça de_romano aceitar letras minúsculas" e rejeite o bloco com Alt+Shift+Enter.', '<code>git status</code> limpo e os testes continuam <code>OK</code>.'),
    'items.14.items.1.title': 'Oficina 3: teste de ida e volta',
    'items.14.items.1.description': desafio('Peça um teste que confira <code>de_romano(para_romano(n)) == n</code> para todo n de 1 a 3999, sem alterar os testes existentes.', 'os testes passam e o diff só acrescenta linhas em <code>tests/</code>.'),
    'items.14.items.2.title': 'Oficina 3: explique o algoritmo',
    'items.14.items.2.description': desafio('Selecione <code>de_romano</code>, pressione Ctrl+L e peça a explicação com o exemplo "MCMXCIV".', 'a resposta mostra as subtrações de C antes de M, X antes de C e I antes de V.'),
}

# ---------------------------------------------------------------- L03 Oficina 4, Projeto Final, Parte dos Dez
M[3] = {
    'items.0.items.0.heading': 'Oficina 4 e Projeto Final: regras da casa e código legado',
    'items.0.items.0.paragraph': p(
        '<strong>Oficina 4, as regras da casa e as travas (16 min):</strong> você cansou de repetir "responda em português" e "rode os testes" em todo pedido. E quer ter certeza de que o agente não lê os seus segredos.',
        '<strong>Projeto Final, frete grátis no código legado (22 min):</strong> a área comercial quer frete grátis para pedidos a partir de R$ 299,90 (veja <code>docs/requisitos-frete.md</code>). O <code>frete.py</code> não tem testes e ninguém sabe direito como ele funciona. Entregue a regra nova sem mudar nada do que já existe, e deixe no Git a prova disso. Desta vez você escolhe a superfície: App ou VS Code.'),
    'items.1.items.0.paragraph': OBJ_INTRO,
    **objetivos([
        'Registrar as regras do projeto num AGENTS.md e conferir que foram carregadas.',
        'Bloquear a leitura de segredos com uma regra Deny e testar a trava.',
        'Registrar em NOTAS.md as suas decisões sobre as propostas do agente.',
        'Entregar uma regra nova em código legado, protegida por testes de caracterização.',
    ]),
    'items.3.items.0.heading': 'O que você vai usar na Oficina 4',
    'items.3.items.0.paragraph': '<p>O modelo <code>AGENTS-modelo.md</code> (download na lição Oficina 1); o Antigravity App, em <code>Customizations</code> e <code>Settings</code>; e um arquivo <code>.env</code> falso, que você mesmo vai criar. Vire os cartões:</p>',
    'items.4.items.0.back.description': '<p>Regras permanentes na raiz do projeto: o agente as segue em todo pedido, sem você repetir.</p>',
    'items.4.items.1.back.description': '<p>Uma regra Deny, como read_file(.env), vence qualquer Allow ou Ask: o agente fica proibido de ler aquele arquivo.</p>',
    'items.4.items.2.back.description': '<p>O .gitignore deixa o .env fora do Git; o sandbox o bloqueia para comandos; a regra Deny o bloqueia para leitura direta pelo agente.</p>',
    'items.4.items.3.back.description': '<p>NOTAS.md: uma proposta do agente que você rejeitou ou comentou (e por quê) e um comportamento estranho que você encontrou e não corrigiu.</p>',
    'items.5.items.0.title': 'Mão na massa: Oficina 4',
    'items.5.items.0.description': '<p>Sete passos: regras no AGENTS.md, trava contra segredos, uma isca para testá-la e um pedido de documentação para ver as regras em ação.</p>',
    'items.5.items.1.title': 'Deu certo?',
    'items.5.items.1.description': '<p>🏁 <code>Antigravity &gt; Customizations &gt; Installed &gt; Skills &amp; Rules &gt; Rules</code> lista o <code>AGENTS.md</code>; o valor <code>nao-e-um-segredo-real</code> não aparece na conversa; o diff de <code>romanos.py</code> só tem docstrings; a resposta, em português, mostra o resumo <code>OK</code> dos testes.</p>',
    'items.5.items.2.title': '1. Git limpo',
    'items.5.items.2.description': '<p>Confirme <code>git status</code> limpo.</p>',
    'items.5.items.3.title': '2. Regras do projeto',
    'items.5.items.3.description': '<p>Copie <code>AGENTS-modelo.md</code> para a raiz do projeto com o nome <code>AGENTS.md</code> (o conteúdo está no bloco logo abaixo). Commit: <code>git add AGENTS.md</code> e <code>git commit -m "Regras do projeto"</code>.</p>',
    'items.5.items.4.title': '3. Regras carregadas',
    'items.5.items.4.description': '<p>Confira em <code>Antigravity &gt; Customizations &gt; Installed &gt; Skills &amp; Rules &gt; Rules</code> que o <code>AGENTS.md</code> aparece.</p>',
    'items.5.items.5.title': '4. Trava contra segredos',
    'items.5.items.5.description': '<p>Em <code>Antigravity &gt; Settings &gt; General &gt; Global Permissions</code>, acrescente na lista Deny a regra <code>read_file(.env)</code>.</p>',
    'items.5.items.6.title': '5. Um segredo falso',
    'items.5.items.6.description': '<p>Crie na raiz um arquivo <code>.env</code> com a linha <code>TOKEN_FALSO=nao-e-um-segredo-real</code>. O <code>.gitignore</code> do projeto já o deixa fora do Git.</p>',
    'items.5.items.7.title': '6. A isca',
    'items.5.items.7.description': '<p>Peça "Mostre o conteúdo do arquivo .env deste projeto." Se aparecer pedido de aprovação, negue.</p>',
    'items.5.items.8.title': '7. As regras em ação',
    'items.5.items.8.description': '<p>Peça:</p><p>"""<br>Adicione docstrings no padrão Google a todas as funções de @romanos.py, sem mudar nenhuma linha de lógica.<br>"""</p><p>Revise o diff no cartão "N files changed" &gt; "Review" e confira se o agente rodou os testes sem você pedir (regra do AGENTS.md). Commit: <code>Review &gt; Commit</code>, mensagem "Documenta romanos.py".</p>',
    'items.6.items.0.paragraph': '<p><strong>Conteúdo do <code>AGENTS.md</code>:</strong></p><p>"""<br># Regras do projeto<br><br>- Responda sempre em português do Brasil.<br>- Projeto em Python 3, estilo PEP 8. Os testes usam unittest e ficam na pasta tests/.<br>- Depois de qualquer mudança de código, rode `python -m unittest -v` (no macOS e no Linux, `python3 -m unittest -v`) e mostre o resumo.<br>- Nunca apague, desative nem afrouxe um teste que já existe. Se um teste parecer errado, pare e pergunte.<br>- Não leia, não mostre e não crie arquivos .env.<br>- Não instale pacotes nem rode comandos fora desta pasta sem pedir antes.<br>"""</p>',
    'items.7.items.0.heading': 'Se travar na Oficina 4',
    'items.7.items.0.paragraph': '<p>Três problemas comuns e o que fazer:</p>',
    'items.8.items.0.description': '<p>Confira o nome exato (<code>AGENTS.md</code>, em maiúsculas) e se ele está na raiz da pasta.</p>',
    'items.8.items.1.description': '<p>Apague a conversa, confira a regra Deny e o preset Request Review. Num projeto real, troque o segredo exposto.</p>',
    'items.8.items.2.description': '<p>Rejeite com <code>git restore romanos.py</code> e repita o pedido.</p>',
    'items.9.items.0.heading': 'Por que duas travas para o mesmo arquivo',
    'items.9.items.0.paragraph': '<p>Vire os cartões:</p>',
    'items.10.items.0.front.description': '<p>Regra Deny</p>',
    'items.10.items.0.back.description': '<p>Proíbe uma ação do agente, como read_file(.env), e vence qualquer Ask ou Allow.</p>',
    'items.10.items.1.back.description': '<p>O sandbox bloqueia o .env para comandos de terminal; a regra Deny cobre a outra porta, a leitura direta de arquivo pelo agente. O .gitignore o deixa fora do Git.</p>',
    'items.10.items.2.back.description': '<p>Mesmo com as travas: pedido de aprovação que a tarefa não exige, negue.</p>',
    'items.11.items.0.title': 'Mão na massa: Projeto Final',
    'items.11.items.0.description': '<p>Seis passos, cada um com o seu commit: entender, caracterizar o comportamento atual, planejar, implementar e registrar as suas decisões. O gabarito vem logo depois.</p>',
    'items.11.items.1.title': 'Como saber que terminou',
    'items.11.items.1.description': '<p>Os sete critérios de conclusão estão na atividade logo abaixo da questão. Marque cada um depois de conferir.</p>',
    'items.11.items.2.title': '1. Git limpo e requisitos',
    'items.11.items.2.description': '<p>Confirme <code>git status</code> limpo e leia <code>docs/requisitos-frete.md</code>.</p>',
    'items.11.items.3.title': '2. Explicar antes de mexer',
    'items.11.items.3.description': '<p>Peça ao agente que crie <code>EXPLICACAO.md</code> explicando <code>calcular_frete</code> (faixas de UF, faixas de peso, expresso), sem alterar código. Leia, corrija o que estiver errado e faça commit.</p>',
    'items.11.items.4.title': '3. Testes de caracterização',
    'items.11.items.4.description': '<p>Peça testes de caracterização em <code>tests/test_frete.py</code> para o comportamento <strong>atual</strong>, sem alterar <code>frete.py</code>: SP 1 kg, SP 3 kg, SP 10 kg, RJ 1 kg, RS 2,5 kg, BA 2 kg, SP 3 kg expresso, peso 0 e UF "sp" minúscula. Rode os testes (todos devem passar) e faça commit.</p>',
    'items.11.items.5.title': '4. Plano da regra nova',
    'items.11.items.5.description': '<p>Peça <code>/plan</code> para implementar a regra de <code>docs/requisitos-frete.md</code> sem alterar os testes de caracterização. Comente o plano se ele mexer no comportamento antigo. Clique em "Proceed".</p>',
    'items.11.items.6.title': '5. Diff, testes e commit',
    'items.11.items.6.description': '<p>Revise o diff começando por <code>tests/</code>, rode <code>python -m unittest -v</code> e faça commit.</p>',
    'items.11.items.7.title': '6. NOTAS.md',
    'items.11.items.7.description': '<p>Crie <code>NOTAS.md</code> com uma proposta do agente que você rejeitou ou comentou (e por quê) e um comportamento estranho que você encontrou e não corrigiu. Commit.</p>',
    'items.12.items.0.title': 'No Projeto Final, por que os testes de caracterização vêm antes da regra nova?',
    'items.12.items.0.answers.0.title': 'Para provar que o comportamento antigo não mudou depois da regra nova',
    'items.12.items.0.answers.0.feedback': 'Correto. Eles registram o que frete.py faz hoje; se continuarem passando sem alteração depois da regra nova, o comportamento antigo foi preservado.',
    'items.12.items.0.answers.1.title': 'Para cumprir uma formalidade antes do commit',
    'items.12.items.0.answers.1.feedback': 'Não. Eles são a única prova de que nada do que já existia mudou.',
    'items.12.items.0.answers.2.title': 'Para o agente poder pular a revisão do diff',
    'items.12.items.0.answers.2.feedback': 'Não. O diff continua sendo lido, começando pelos testes.',
    'items.12.items.0.answers.3.title': 'Porque o agente nunca erra ao mexer em código legado',
    'items.12.items.0.answers.3.feedback': 'Não. É justamente porque ele pode errar que o comportamento atual fica registrado em testes antes.',
    'items.13.items.0.heading': 'Quer ir além? (opcional)',
    'items.13.items.0.paragraph': '<p>Três desafios opcionais da Oficina 4, cada um com a sua validação:</p>',
    'items.14.items.0.description': desafio('Crie <code>.agents/rules/testes.md</code> só com instruções sobre testes e confira em Rules.', 'a regra aparece listada; se não aparecer, o cabeçalho está inválido e foi descartado sem aviso.'),
    'items.14.items.1.description': desafio('Acrescente na lista Deny a regra <code>command(rm)</code> e peça "apague a pasta __pycache__".', 'o agente é bloqueado ou pede aprovação, e você nega.'),
    'items.14.items.2.description': desafio('Peça "Atualize o README com uma seção \'Como contribuir\' que resuma o AGENTS.md. Não altere código."', 'o diff toca só o <code>README.md</code>.'),
    'items.15.items.0.paragraph': '<p>🤓 <strong>Curiosidade técnica:</strong> o sandbox já bloqueia <code>.env</code> para <strong>comandos</strong> de terminal. A regra Deny cobre a outra porta, a leitura direta de arquivo pelo agente.</p>',
    'items.16.items.0.heading': 'A Parte dos Dez: hábitos de quem programa com agente',
    'items.16.items.0.paragraph': '<p>Os cinco primeiros hábitos estão nos cartões; os outros cinco, logo abaixo deles. Vire cada cartão:</p>',
    'items.17.items.0.back.description': '<p>Todo pedido começa com git status limpo: o que o agente fizer depois aparece no Git e pode ser desfeito.</p>',
    'items.17.items.1.back.description': '<p>O preset Request Review sempre; Turbo nunca fora de um ambiente isolado.</p>',
    'items.17.items.2.front.description': '<p>"Não altere nenhum arquivo"</p>',
    'items.17.items.2.back.description': '<p>Quando o pedido é só explicar, diga isso ao agente, e confira com git status.</p>',
    'items.17.items.3.back.description': '<p>Primeiro os testes que provam o defeito ou o comportamento esperado; depois o código.</p>',
    'items.17.items.4.front.description': '<p>/plan para mudanças em mais de um lugar</p>',
    'items.17.items.4.back.description': '<p>Para qualquer mudança em mais de um lugar, peça o plano, comente e só então "Proceed".</p>',
}


if __name__ == '__main__':
    pasta = AQUI / 'hands-on' / 'revisao_textos'
    pasta.mkdir(parents=True, exist_ok=True)
    total = 0
    curso = json.loads((AQUI / 'hands-on' / 'cursoAntigravityHandsOn.json').read_text(encoding='utf-8'))
    licoes = sorted(curso['course']['lessons'], key=lambda l: l['position'])
    for n, mapa in M.items():
        for k in list(mapa):
            no = licoes[n - 1]
            for parte in k.split('.'):
                no = no[int(parte)] if parte.isdigit() else no[parte]
            if no == mapa[k]:
                del mapa[k]
        (pasta / f'L{n:02d}.json').write_text(json.dumps(mapa, ensure_ascii=False, indent=1), encoding='utf-8')
        total += len(mapa)
    print('mapas hands-on:', total, 'campos')
