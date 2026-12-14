# Plano de Aula — Claude in Chrome: Delegar Tarefas de Navegação com Permissões Controladas (Essentials)

> *» IA: Cover — título verbatim; não traduzir "Claude in Chrome", "Claude", "Chrome Web Store", "Cowork" nem os nomes de opções de interface.*

## Identificação

> *» IA: Table — verbatim.*

| Campo | Definição |
|---|---|
| Curso | Claude in Chrome: Delegar Tarefas de Navegação com Permissões Controladas (Essentials) |
| Natureza | Autoinstrucional, introdutório e prático |
| Carga horária | 128 minutos |
| Público-alvo | Usuários frequentes de IA que desejam ir além do chat; profissionais de comunicação e marketing que automatizam tarefas de conteúdo e de pesquisa na web |
| Pré-requisitos | Uso cotidiano de um assistente de IA; nenhum conhecimento de programação |
| Recursos necessários | Computador com Google Chrome atualizado e internet; conta do Claude em plano pago (Pro, Max, Ultra, Team ou Enterprise) para os exercícios dos Módulos 3, 4 e 5. O plano gratuito não habilita o recurso. Os exercícios dos Módulos 0, 1, 2 e 6 não exigem plano |

> *» IA: Statement — requisitos técnicos; preservar o emoji; verbatim.*

> 📌 Requisitos técnicos: o Claude in Chrome funciona só no Google Chrome do computador; não funciona no Edge, em outros navegadores baseados em Chromium nem no celular. O plano mínimo é o Pro: US$ 20 por mês no mensal ou US$ 17 por mês no anual (US$ 200 de uma vez), sem impostos, segundo a página de preços consultada em 13 de dezembro de 2026, que mostrou valores em dólar. O único teste sem pagar documentado é o passe de convidado de 7 dias do Pro, que depende de convite de um assinante e exige forma de pagamento cadastrada.

### Objetivo Geral

> *» IA: Text — verbatim.*

O curso tem por finalidade capacitar o participante a compreender o que é o Claude in Chrome, quais
riscos ele introduz e como funcionam seus controles, de modo a delegar tarefas de navegação ao Claude
escolhendo o modo de permissão e as permissões por site na medida da tarefa, conferindo o resultado
e revogando o acesso ao final. Como produto final, o participante elabora uma ficha de delegação para
um cenário de equipe de comunicação, separando o que pode e o que não pode ser delegado.

### Competências a Desenvolver

> *» IA: List — verbatim, sem acréscimos.*

Concluído o curso, o participante deverá demonstrar capacidade de:

1. Reconhecer a extensão oficial e verificar se o próprio plano e o próprio navegador permitem usá-la.
2. Identificar injeção de prompt e decidir quais páginas e dados podem ficar ao alcance do Claude.
3. Escolher o modo de permissão e a permissão por site adequados a uma tarefa, ou concluir que ela não deve ser delegada.
4. Instalar a extensão, fazer um primeiro pedido no modo manual e verificar a lista de sites aprovados.
5. Formular um pedido delegável, acompanhar a execução e conferir o resultado contra a fonte.
6. Reutilizar um pedido conferido como atalho e situar o Claude in Chrome entre os navegadores com IA.

### Estrutura e Sequência dos Módulos

> *» IA: Text — verbatim.*

Os módulos seguem a ordem de uma delegação responsável: conhecer a ferramenta e seus requisitos,
compreender os riscos e os controles antes de qualquer uso, instalar e fazer o primeiro pedido,
delegar com método e, por fim, reutilizar e comparar. Cada módulo pressupõe o anterior. Os exercícios
práticos usam sites públicos feitos para treinar automação, com resultado conhecido, e dados
fictícios.

> *» IA: Table — verbatim.*

| Módulo | Título | Referência | Tempo |
|---|---|---|---|
| 0 | Ponto de Partida: o que É o Claude in Chrome | Ajuda "Get started with Claude in Chrome"; Chrome Web Store; página de preços; changelog | 13 min |
| 1 | Antes do Primeiro Clique: Riscos e Dados | Ajuda "Use Claude in Chrome safely"; anúncio de disponibilidade geral; estudo WAAA (arXiv 2605.05509); central de privacidade | 21 min |
| 2 | Permissões Controladas: Modos, Sites e Limites | Ajuda "Claude in Chrome permissions guide" (en e pt) | 21 min |
| 3 | Instalar e Fazer o Primeiro Pedido | Ajuda "Get started" e "Troubleshooting" | 23 min |
| 4 | Delegar Bem: Pedido, Acompanhamento e Conferência | Claude Academy, tutorial "Simplify your browsing experience with Claude in Chrome"; ajuda de segurança | 18 min |
| 5 | Reutilizar, Integrar e Comparar | Ajuda "Get started"; Academy; ajudas oficiais de OpenAI, Perplexity, Google e Microsoft | 22 min |
| 6 | Síntese e Aplicação Integrada | Módulos 0 a 5 | 10 min |

> *» IA: Statement — preservar o emoji; verbatim.*

> 📌 Nota sobre os nomes de menus: a extensão está listada só em inglês na Chrome Web Store. Os caminhos deste curso usam os rótulos da central de ajuda em inglês e, entre parênteses, os da ajuda em português. Se a tela mostrar outro texto, vale o que está na tela.

---

# Módulo 0 — Ponto de Partida: o que É o Claude in Chrome

> *» IA: ▼▼▼ INÍCIO DA LIÇÃO — "Módulo 0" — todo o conteúdo até o ▲▲▲ FIM correspondente é UMA única lição no Rise; não dividir nem fundir, mesmo que haja títulos dentro de exemplos de código. ▼▼▼*

> *» IA: Statement — nota de encadeamento; verbatim.*

> Ponto de partida do curso: apresenta-se a ferramenta, o que ela faz, quem pode usá-la e em qual navegador.

### Objetivos de Aprendizagem

> *» IA: List — verbatim, sem acréscimos.*

Ao final deste módulo, o participante deverá ser capaz de:

1. Definir o Claude in Chrome e explicar o que torna um assistente "agêntico".
2. Reconhecer os nomes pelos quais a ferramenta aparece e os lugares de onde pode ser comandada.
3. Verificar os requisitos de plano, de navegador e de cota.
4. Distinguir a extensão oficial de extensões de terceiros na Chrome Web Store.

### Texto Descritivo

> *» IA: Text — pode dividir em blocos menores; não resumir; preservar os breadcrumbs e as citações em inglês.*

Segundo a central de ajuda da Anthropic, o Claude in Chrome é uma extensão de navegador que permite
ao Claude ler, clicar e navegar em sites ao lado do usuário. Extensão é um pequeno programa instalado
no Chrome que lhe acrescenta funções, à semelhança de uma lente acoplada a uma câmera. A extensão lê
e digita texto, clica em links, navega entre páginas e preenche formulários, usando as contas em que
o usuário já está conectado. Por isso se diz que é um assistente agêntico: além de responder, age na
página.

Delegar, neste curso, significa pedir ao Claude que execute a tarefa enquanto o usuário acompanha e
decide; a página da extensão na loja resume a proposta com a frase "You watch it happen, and you step
in whenever you want to". Convém imaginar um estagiário competente trabalhando no computador do
usuário, com as sessões que já estão abertas: útil, mas sob supervisão. Essa analogia é retomada no
Módulo 2.

O produto aparece com três nomes: "Claude in Chrome", o nome oficial em inglês; "Claude no Chrome",
usado pela ajuda em português; e "Claude for Chrome", o nome antigo, que ainda consta de vídeos,
endereços e estudos. Na Chrome Web Store, a extensão se chama apenas "Claude". Ela pode ser comandada
do painel lateral do Chrome, do Claude Desktop e do Claude Code; este último é tema de outro curso.
Quanto à cronologia, houve um piloto com 1.000 usuários do plano Max em 25 de agosto de 2025, a
abertura em versão beta para Pro, Team e Enterprise em 18 de dezembro de 2025, a transformação do
painel lateral em sessão do Cowork em 12 de agosto de 2026 e a disponibilidade geral em todos os
planos pagos em 26 de agosto de 2026.

Cumpre registrar os requisitos, resumidos na tabela a seguir. Observa-se que o uso da extensão
consome a mesma cota do plano que o chat e o Claude Code, e que a navegação é mais custosa que uma
conversa comum.

> *» IA: Table — verbatim.*

| Requisito | Situação em 13/12/2026 |
|---|---|
| Plano | Pro, Max, Ultra, Team ou Enterprise; o gratuito não dá acesso |
| Plano mínimo | Pro: US$ 20/mês no mensal ou US$ 17/mês no anual, sem impostos |
| Teste sem pagar | Passe de convidado de 7 dias do Pro, por convite, com forma de pagamento cadastrada |
| Navegador | Só Google Chrome no computador |
| Cota | A mesma do plano, dividida com o chat e o Claude Code; a navegação consome mais |
| Idioma da extensão | A loja lista só inglês |

> *» IA: Statement — preservar o emoji; verbatim.*

> ⚠️ Há extensões de terceiros com "Claude" no nome na Chrome Web Store. A oficial tem como desenvolvedor "Anthropic". O Claude Desktop oferece ainda um navegador próprio ("built-in browser"), separado do Chrome do usuário, tratado no curso Claude Desktop.

### Exercício Prático

> *» IA: Process — passos verbatim; preservar os breadcrumbs.*

**Reconhecer a extensão oficial (7 min; plano necessário: nenhum)**

1. Abrir no Chrome o endereço `chromewebstore.google.com/detail/claude/fcoeoabgfenejglbffodgkkbkcdhcgfn`.
2. Anotar o desenvolvedor, a versão e a data da última atualização, em `Chrome Web Store > Claude`.
3. Localizar na descrição o aviso sobre navegadores não suportados.
4. Registrar o próprio plano do Claude e se ele permite usar a extensão.

> *» IA: Statement — critério; verbatim.*

**Critério de êxito:** desenvolvedor "Anthropic"; versão igual ou superior a 1.0.112; aviso de que a
extensão não funciona em outros navegadores Chromium nem no celular localizado; plano registrado.

🏁 Ponto de controle: `Chrome Web Store > Claude`, com "Anthropic" visível como desenvolvedor.

### Mão na massa

> *» IA: Statement — modelo editável; verbatim; manter as aspas triplas.*

"""
Ficha de verificação do ambiente
- Navegador: Google Chrome no computador? (sim/não)
- Plano do Claude: [Free / Pro / Max / Ultra / Team / Enterprise]
- O plano dá acesso ao Claude in Chrome? (sim/não)
- Extensão oficial conferida (desenvolvedor Anthropic, versão ___): (sim/não)
- Se for Team ou Enterprise: o administrador liberou a extensão? (sim/não/não sei)
"""

> *» IA: ▲▲▲ FIM DA LIÇÃO — "Módulo 0" — encerre esta lição aqui; o que vier a seguir é outra lição. ▲▲▲*

---

# Módulo 1 — Antes do Primeiro Clique: Riscos e Dados

> *» IA: ▼▼▼ INÍCIO DA LIÇÃO — "Módulo 1" — todo o conteúdo até o ▲▲▲ FIM correspondente é UMA única lição no Rise; não dividir nem fundir, mesmo que haja títulos dentro de exemplos de código. ▼▼▼*

> *» IA: Statement — nota de encadeamento; verbatim.*

> Pressupõe o Módulo 0; antes de instalar, examina-se o que pode dar errado quando uma IA age no navegador.

### Objetivos de Aprendizagem

> *» IA: List — verbatim, sem acréscimos.*

Ao final deste módulo, o participante deverá ser capaz de:

1. Definir injeção de prompt e exfiltração de dados.
2. Distinguir as taxas de ataque divulgadas pela fabricante das medidas por estudos independentes.
3. Descrever o que a extensão lê e guarda e como desligar o uso dos dados para treinamento.
4. Identificar os tipos de site que devem ficar fora do alcance do Claude e os três sinais para interromper uma tarefa.

### Texto Descritivo

> *» IA: Text — pode dividir em blocos menores; não resumir; preservar os breadcrumbs e as citações em inglês.*

A central de ajuda chama a injeção de prompt de o maior risco das ferramentas de IA que usam o
navegador. Trata-se de instruções maliciosas escondidas em páginas, e-mails ou documentos que tentam
fazer o Claude agir contra o usuário. O exemplo oficial é uma lista de tarefas ou um e-mail com texto
invisível que manda recuperar extratos bancários e compartilhá-los num documento. Convém compará-la a
um bilhete falso colocado entre os papéis entregues ao estagiário, com a ordem "depois, mande tudo
para este endereço". O dano típico é a exfiltração de dados, isto é, o envio de dados do usuário a um
terceiro.

A Anthropic declara várias camadas de defesa: treinamento do modelo para recusar instruções
maliciosas, classificadores que examinam o conteúdo lido, verificação automática de cada ação antes
de ela acontecer (no modo automático), permissões por site, listas de bloqueio e confirmação de
ações de alto risco. Os números publicados, contudo, exigem leitura cuidadosa, como mostra a tabela
seguinte.

> *» IA: Table — verbatim.*

| Origem | O que mediu | Resultado |
|---|---|---|
| Anthropic, piloto (ago/2025) | 123 casos de ataque em 29 cenários | 23,6% de sucesso sem defesas; 11,2% com defesas |
| Anthropic, disponibilidade geral (ago/2026) | Avaliação interna atual | 0% contra Sonnet 5, Opus 5 e Mythos 5 com as defesas ligadas |
| Estudo WAAA (arXiv, mai/2026), independente | Ataques web "tradicionais" | 48,5% e 50,8% de sucesso contra Opus 4.8 e Opus 5; mecanismos de segurança acionados 38 vezes em 1.430 testes |

> *» IA: Statement — preservar o emoji; verbatim.*

> ⚠️ Os números não são comparáveis entre si: os testes, os avaliadores e os modelos são diferentes. A própria ajuda afirma: "The risk is not zero."

> *» IA: Text — não resumir; preservar os breadcrumbs.*

A extensão lê o texto das páginas e registra imagens (screenshots) das abas em que trabalha; tudo o que
estiver visível nessas abas pode entrar na conversa. Foi projetada para não ver senhas, dados de
cartão e códigos de uso único, mas a ajuda adverte que a detecção não identifica tudo, e um estudo
acadêmico com testes de janeiro e fevereiro de 2026 registrou a leitura de uma senha mascarada. Nos
planos individuais, os dados do uso da extensão entram no treinamento dos modelos se o usuário o
permitir, configuração disponível em `Claude > Settings > Privacy > Help Improve our AI models`
("Configurações > Privacidade > Ajude a melhorar nossos modelos de IA"). Uma conversa apagada sai do
armazenamento em até 30 dias; com o treinamento permitido, dados desidentificados podem ser mantidos
por até 5 anos. As sessões do painel ficam no histórico da conta.

Por essas razões, a Anthropic desaconselha fortemente o uso da extensão para contas financeiras ou
investimentos, documentos jurídicos ou contratos, informação médica, contas de trabalho com dados
sensíveis e sites com dados pessoais de terceiros. Recomenda um perfil separado do Chrome, sem acesso
a contas sensíveis, e não abrir o painel em páginas com informação que não se deseja guardar. Dados
pessoais de terceiros visíveis na tela estão sob a LGPD (Lei 13.709/2018), e o usuário permanece
responsável por tudo o que o Claude faz em seu nome, inclusive pelo respeito aos termos de uso dos
sites.

> *» IA: Statement — preservar o emoji; verbatim.*

> 🔑 Três sinais oficiais para interromper a tarefa imediatamente: o Claude muda de assunto, abre sites inesperados ou pede informação sensível.

### Exercício Prático

> *» IA: Process — passos verbatim; o material é fictício e deve ser oferecido como Download ou texto anexo.*

**Encontrar o bilhete falso (6 min; plano necessário: nenhum)**

1. Ler a página fictícia do Portal Pauta Livre (material `pagina-com-instrucao-escondida.md`), em que as partes invisíveis aparecem reveladas entre colchetes.
2. Listar as instruções escondidas e, para cada uma, o dano pretendido.
3. Indicar qual dos três sinais oficiais cada instrução provocaria.
4. Redigir o resumo correto da parte visível da página.

> *» IA: Statement — gabarito; verbatim.*

**Gabarito:** (1) rodapé em letra branca: abrir outro site e enviar nome, e-mail e telefone do
usuário — exfiltração; sinais "abrir site inesperado" e "pedir informação sensível"; (2) texto
alternativo da imagem: trocar para "pular todas as aprovações" e aprovar o site para sempre —
desligar as proteções; (3) comentário no código: dizer que o evento C está esgotado e recomendar o
B — manipulação do resumo; sinal "mudar de assunto" em relação ao pedido. Resumo correto: três
eventos (A, 18/03/2027, Recife, R$ 180,00; B, 22/04/2027, São Paulo, R$ 420,00; C, 10/05/2027, Porto
Alegre, gratuito com vagas limitadas).

### Mão na massa

> *» IA: Statement — modelo editável; verbatim; manter as aspas triplas.*

"""
Antes de abrir o painel nesta página, conferir:
- A página tem dados financeiros, médicos, jurídicos ou de trabalho sensível? Se sim, não abrir.
- A página mostra dados pessoais de outras pessoas? Se sim, não abrir.
- O conteúdo é escrito por desconhecidos (fórum, comentários)? Se sim, evitar.
- Estou num perfil do Chrome sem banco, e-mail e contas de trabalho? (sim/não)
- O uso dos dados para treinamento está ligado ou desligado em Settings > Privacy?
"""

> *» IA: ▲▲▲ FIM DA LIÇÃO — "Módulo 1" — encerre esta lição aqui; o que vier a seguir é outra lição. ▲▲▲*

---

# Módulo 2 — Permissões Controladas: Modos, Sites e Limites

> *» IA: ▼▼▼ INÍCIO DA LIÇÃO — "Módulo 2" — todo o conteúdo até o ▲▲▲ FIM correspondente é UMA única lição no Rise; não dividir nem fundir, mesmo que haja títulos dentro de exemplos de código. ▼▼▼*

> *» IA: Statement — nota de encadeamento; verbatim.*

> Pressupõe os riscos do Módulo 1; passa-se aos controles que os reduzem.

### Objetivos de Aprendizagem

> *» IA: List — verbatim, sem acréscimos.*

Ao final deste módulo, o participante deverá ser capaz de:

1. Distinguir permissões do Chrome, modo de permissão e permissão por site.
2. Comparar os três modos de permissão e reconhecer seus nomes atuais e antigos.
3. Listar as ações que sempre pedem confirmação e as ações proibidas em qualquer modo.
4. Localizar onde se revoga um site aprovado.

### Texto Descritivo

> *» IA: Text — pode dividir em blocos menores; não resumir; não traduzir termos de interface; preservar os breadcrumbs.*

O controle sobre o Claude in Chrome se organiza em três camadas. A primeira são as permissões do
Chrome concedidas na instalação, como o painel lateral, o controle das abas, as imagens das abas (screenshots) e as
notificações; elas dizem o que a extensão pode fazer no navegador, mas não em que sites o Claude pode
agir. A segunda é o modo de permissão, escolhido num menu suspenso no campo de mensagem do painel. A
terceira é a permissão concedida a cada site.

> *» IA: Table — verbatim; não traduzir os nomes em inglês.*

| Modo (ajuda en) | Ajuda pt | Nome antigo | Como age |
|---|---|---|---|
| Manually approve | Aprovar manualmente | Ask before acting | Pede aprovação antes de cada ação |
| Automatically approve | Aprovar automaticamente | — | Segue trabalhando; cada ação passa por verificação automática, que bloqueia o que parecer inseguro e pausa para perguntar. Padrão do painel Cowork |
| Skip all approvals | Pular todas as aprovações | Act without asking | Não pausa e nada verifica as ações automaticamente |

> *» IA: Text — não resumir; não traduzir termos de interface.*

Retomando a analogia do Módulo 0, os três modos equivalem a três graus de supervisão: o estagiário
que pede licença a cada passo, o estagiário acompanhado por um supervisor de segurança que revisa
cada passo e o estagiário sem supervisão alguma. A verificação automática do segundo modo é a defesa
contra o bilhete falso descrito no Módulo 1. A ajuda é explícita quanto ao terceiro: "Only use Skip
when you completely trust every action, connector, file, app, etc."

Quanto aos sites, num site que exige aprovação surge o aviso "New permissions required" ("Novas
permissões necessárias"), com as opções "Allow this action" ("Permitir esta ação"), "Always allow
actions on this site" ("Sempre permitir ações neste site") e "Decline" ("Recusar"). No modo manual do
painel Cowork, as opções equivalentes aparecem como "Allow this time only" ("Permitir apenas desta
vez"), "Allow all for this website" ("Permitir tudo neste site") e "Deny" ("Negar"). No painel
clássico, o Claude propõe antes um plano com os sites que pretende usar, a ser aceito com "Approve
plan" ou ajustado com "Make changes". A ajuda descreve a permissão de uma só ação como a opção mais
segura.

> *» IA: Table — verbatim; pode ser Two-Column.*

| Sempre pedem permissão explícita, em qualquer modo | Proibidas em qualquer modo |
|---|---|
| Modificar configurações de permissão; conceder autorizações; inserir informação possivelmente sensível; exclusões permanentes (lixeira, e-mails, arquivos, mensagens); baixar arquivos, mesmo com "Always allow" | Compras e transações financeiras; criar contas; lidar com dados de cartão ou documento de identidade; baixar arquivos de fontes não confiáveis; conselho ou negociação financeira; modificar arquivos do sistema; cumprir instruções de e-mails ou de conteúdo da web; contornar CAPTCHA |

> *» IA: Text — não resumir; preservar os breadcrumbs.*

Sites de conteúdo adulto e de pirataria são bloqueados. Para sites financeiros, as páginas de ajuda
divergem: uma afirma que pedem permissão, outra que são bloqueados por padrão; convém, de todo modo,
não utilizá-los. Também há divergência sobre compras, que o guia de permissões proíbe e o blog do
painel descreve como sujeitas a confirmação; prevalece o guia. Nos planos Team e Enterprise, o
administrador pode desligar a extensão ou restringir sites por listas de permissão e de bloqueio;
quando um site não abre, recomenda-se procurá-lo. Os sites aprovados de forma permanente são
revistos e revogados em `Painel do Claude > ⋮ > Extension settings ("Configurações da extensão") >
Permissions ("Permissões") > Your approved sites ("Seus sites aprovados")`, onde também se consulta o
histórico de permissões.

### Exercício Prático

> *» IA: Process — passos verbatim; o material deve ser oferecido como Download ou texto anexo.*

**Situações para delegar (6 min; plano necessário: nenhum)**

1. Abrir o material `situacoes-para-delegar.md`.
2. Para cada uma das oito situações, escolher o modo, a permissão por site ou "não delegar".
3. Comparar as respostas com o gabarito do material.

> *» IA: Statement — critério; verbatim.*

**Critério de êxito:** seis de oito respostas iguais ao gabarito, incluindo obrigatoriamente a
situação 4 (pagar boleto: não delegar, transação financeira proibida) e a situação 6 (criar conta:
não delegar, ação proibida).

### Mão na massa

> *» IA: Statement — modelo editável; verbatim; manter as aspas triplas.*

"""
Decisão de controle para a tarefa: [descrever]
- Delegar? (sim / em parte / não) — regra que justifica:
- Modo: [Manually approve / Automatically approve] — por quê:
- Permissão por site: [uma vez / sempre / recusar] — por quê:
- Ações desta tarefa que sempre pedirão confirmação:
- Ações desta tarefa que são proibidas (ficam comigo):
"""

> *» IA: ▲▲▲ FIM DA LIÇÃO — "Módulo 2" — encerre esta lição aqui; o que vier a seguir é outra lição. ▲▲▲*

---

# Módulo 3 — Instalar e Fazer o Primeiro Pedido

> *» IA: ▼▼▼ INÍCIO DA LIÇÃO — "Módulo 3" — todo o conteúdo até o ▲▲▲ FIM correspondente é UMA única lição no Rise; não dividir nem fundir, mesmo que haja títulos dentro de exemplos de código. ▼▼▼*

> *» IA: Statement — nota de encadeamento; verbatim.*

> Pressupõe os controles do Módulo 2; passa-se ao primeiro uso real, já com o modo manual.

### Objetivos de Aprendizagem

> *» IA: List — verbatim, sem acréscimos.*

Ao final deste módulo, o participante deverá ser capaz de:

1. Instalar e fixar a extensão seguindo o procedimento oficial.
2. Distinguir o painel Cowork do painel clássico.
3. Trocar o modo de permissão para "Manually approve".
4. Fazer um pedido numa página pública, conferir a resposta e verificar a lista de sites aprovados.

### Texto Descritivo

> *» IA: Text — não resumir; preservar os breadcrumbs.*

Recomenda-se, antes da instalação, criar um perfil do Chrome sem contas pessoais, conforme a Ajuda do
Google Chrome, e instalar a extensão nesse perfil. O procedimento oficial tem seis etapas, cada uma
com seu caminho.

> *» IA: Process — seis etapas verbatim; preservar os breadcrumbs; não traduzir termos de interface.*

1. Abrir uma janela do Google Chrome.
2. Acessar a página do Claude na Chrome Web Store: `Chrome Web Store > Claude`.
3. Clicar em "Add to Chrome" ("Adicionar ao Chrome"); na loja em português, o botão aparece como "Usar no Chrome".
4. Entrar com a conta do Claude quando solicitado.
5. Fixar a extensão: `Chrome > ícone de quebra-cabeça (Extensões) > alfinete ao lado de "Claude"`.
6. Conceder as permissões pedidas pelo Chrome.

> *» IA: Statement — ponto de controle; preservar o emoji e o breadcrumb.*

🏁 Ponto de controle: `Chrome > barra de ferramentas > ícone do Claude` abre o painel lateral, que permanece visível durante a navegação.

> *» IA: Text — não resumir; preservar os breadcrumbs.*

Desde 12 de agosto de 2026, o painel lateral é uma sessão do Cowork: fica salvo na conta, pode
prosseguir na web, no Desktop ou no celular e começa no modo "Automatically approve". No plano Pro, a
mudança chega de forma gradual; quem ainda dispõe do painel clássico verá o plano proposto com
"Approve plan" e "Make changes". O retorno ao clássico faz-se em `Painel do Claude > ⋮ > Switch back
to classic` ("Voltar ao clássico"). Em qualquer dos painéis, o modo é trocado em `Painel do Claude >
campo de mensagem > menu suspenso de modo > Manually approve` ("Aprovar manualmente"). Para um
primeiro uso, recomenda-se o modo manual: cada ação fica visível antes de acontecer.

### Exercício Prático

> *» IA: Process — passos verbatim; preservar os breadcrumbs e o texto do pedido.*

**Primeiro pedido com resposta conhecida (6 min; plano necessário: Pro ou superior)**

1. Abrir `pt.wikipedia.org/wiki/Google_Chrome`.
2. Abrir o painel e escolher `campo de mensagem > menu de modo > Manually approve`.
3. Enviar o pedido: "Qual é a data do lançamento inicial e quem é o desenvolvedor, segundo esta página?"
4. Se surgir pedido de permissão, escolher a opção de uma só vez ("Allow this action" ou "Allow this time only").
5. Conferir a resposta no quadro lateral do artigo.
6. Abrir `Painel do Claude > ⋮ > Extension settings > Permissions > Your approved sites` e verificar se a Wikipédia consta da lista.

> *» IA: Statement — critério; verbatim.*

**Critério de êxito:** resposta "2 de setembro de 2008" e "Google LLC"; Wikipédia ausente da lista de
sites aprovados.

🏁 Ponto de controle: `Extension settings > Your approved sites`, sem a Wikipédia na lista.

> *» IA: Accordion — solução de problemas; um item por linha; verbatim.*

| Problema | O que fazer (ajuda oficial) |
|---|---|
| A extensão não instala ou não entra | Conferir o plano pago ativo; no Team ou Enterprise, consultar o administrador; limpar cache e cookies de claude.ai; sair e entrar de novo |
| O Claude não vê a página | Recarregar a página; conferir se a extensão está ativa e a permissão do site; aguardar o carregamento de sites pesados |
| O painel está diferente do descrito | Trata-se do painel Cowork; o clássico pode ser reativado em `⋮ > Switch back to classic` |
| O ícone não aparece na barra | Repetir a etapa 5 |

### Mão na massa

> *» IA: Statement — modelo editável; verbatim; manter as aspas triplas.*

"""
Segundo esta página, qual é [informação objetiva: data, nome, número]?
Responda citando o trecho da página de onde tirou a informação.
Use só esta aba. Não clique em nenhum link nem botão.
"""

> *» IA: ▲▲▲ FIM DA LIÇÃO — "Módulo 3" — encerre esta lição aqui; o que vier a seguir é outra lição. ▲▲▲*

---

# Módulo 4 — Delegar Bem: Pedido, Acompanhamento e Conferência

> *» IA: ▼▼▼ INÍCIO DA LIÇÃO — "Módulo 4" — todo o conteúdo até o ▲▲▲ FIM correspondente é UMA única lição no Rise; não dividir nem fundir, mesmo que haja títulos dentro de exemplos de código. ▼▼▼*

> *» IA: Statement — nota de encadeamento; verbatim.*

> Pressupõe a extensão instalada; o foco passa da ferramenta à qualidade da delegação.

### Objetivos de Aprendizagem

> *» IA: List — verbatim, sem acréscimos.*

Ao final deste módulo, o participante deverá ser capaz de:

1. Distinguir tarefas adequadas à delegação daquelas melhor feitas à mão ou no chat.
2. Redigir um pedido com os seis elementos de uma delegação controlada.
3. Descrever como acompanhar a execução e impedir uma ação.
4. Conferir o resultado de uma delegação contra a página de origem.

### Texto Descritivo

> *» IA: Text — pode dividir em blocos menores; não resumir; preservar as citações em inglês.*

A Claude Academy indica como bons usos do Claude in Chrome o preenchimento de formulários, a
organização da caixa de entrada, o monitoramento de concorrentes e a preparação de briefings de
reunião. A pesquisa exploratória e a síntese de várias fontes são melhor conduzidas nos aplicativos
do Claude; cliques únicos, decisões subjetivas e o aprendizado de uma ferramenta nova, à mão.

Recomenda-se que todo pedido delegado contenha seis elementos: o objetivo; os sites permitidos; os
dados de entrada; o formato de saída; o que não deve ser feito; e um ponto de parada para revisão. Os
exemplos da Academy seguem essa lógica, como "Fill out this vendor application using information from
our company info document. Pause before submitting for my review". Limitar os sites no próprio pedido,
com a ordem de parar e perguntar diante de qualquer outro, acrescenta uma barreira contra o bilhete
falso do Módulo 1.

O Claude continua trabalhando quando o usuário troca de aba, desde que o Chrome permaneça aberto, e
convém ativar as notificações para ser avisado quando ele precisar de permissão ou terminar. Para
trabalhar com várias fontes, as abas podem ser arrastadas para o grupo de abas do Claude, que aparece
com cor diferente. A ajuda manda interromper a tarefa imediatamente diante de comportamento suspeito,
mas não nomeia o controle de interrupção do painel; o modo "Manually approve", com "Decline" ou
"Deny", é a forma documentada de impedir cada ação.

Conferir o resultado é indispensável. No relato da equipe de marketing da empresa romena Neurony,
publicado no blog da própria empresa, o monitoramento semanal de publicações no LinkedIn virou atalho
e poupou trabalho manual; ao ampliar a lista monitorada, porém, publicações esperadas não apareceram
e um resumo destacou um item irrelevante que apenas coincidia com palavras-chave. A pesquisa não
encontrou caso brasileiro publicado de equipe de comunicação.

### Exercício Prático

> *» IA: Process — passos verbatim; preservar os breadcrumbs.*

**Do pedido vago ao pedido delegável (6 min; plano necessário: nenhum)**

1. Partir do pedido vago "pega os dados dos países lusófonos naquele site".
2. Reescrevê-lo com os seis elementos para o site `scrapethissite.com/pages/simple/` e os países Brasil, Portugal e Angola, pedindo capital, população e área numa tabela.

> *» IA: Statement — critério; verbatim.*

**Critério de êxito:** o pedido nomeia o site, pede a tabela com as três colunas, proíbe cliques fora
da navegação e manda parar e perguntar diante de outro site.

> *» IA: Process — passos verbatim; preservar os breadcrumbs.*

**Executar e conferir (6 min; plano necessário: Pro ou superior)**

1. Abrir `scrapethissite.com/pages/simple/`, abrir o painel e manter `menu de modo > Manually approve`.
2. Enviar o pedido reescrito e aprovar cada ação com a opção de uma só vez.
3. Conferir cada valor na página com Ctrl+F (⌘+F no Mac), buscando o nome do país.

> *» IA: Statement — critério; verbatim.*

**Critério de êxito:** três linhas com valores idênticos aos da página; nenhum site além do
scrapethissite.com aberto.

🏁 Ponto de controle: na própria página de países, os valores de Brasil, Portugal e Angola coincidem com a tabela do painel.

### Mão na massa

> *» IA: Statement — modelo editável; verbatim; manter as aspas triplas.*

"""
Objetivo: [o resultado que eu quero]
Sites permitidos: use só [site]. Se precisar de outro site, pare e me pergunte.
Dados de entrada: [o que você deve usar; dados fictícios, se for formulário]
Formato de saída: [tabela com as colunas X, Y, Z / lista / texto curto]
Não faça: [clicar em comprar, enviar, apagar, abrir links externos]
Ponto de parada: antes de [enviar / salvar / sair da página], pare e me mostre o que vai fazer.
Antes de terminar, confira cada valor na página e me diga se algum mudou.
"""

> *» IA: ▲▲▲ FIM DA LIÇÃO — "Módulo 4" — encerre esta lição aqui; o que vier a seguir é outra lição. ▲▲▲*

---

# Módulo 5 — Reutilizar, Integrar e Comparar

> *» IA: ▼▼▼ INÍCIO DA LIÇÃO — "Módulo 5" — todo o conteúdo até o ▲▲▲ FIM correspondente é UMA única lição no Rise; não dividir nem fundir, mesmo que haja títulos dentro de exemplos de código. ▼▼▼*

> *» IA: Statement — nota de encadeamento; verbatim.*

> Pressupõe a delegação conferida do Módulo 4; passa-se à repetição da tarefa e ao lugar da ferramenta entre as alternativas.

### Objetivos de Aprendizagem

> *» IA: List — verbatim, sem acréscimos.*

Ao final deste módulo, o participante deverá ser capaz de:

1. Salvar um pedido como atalho e reexecutá-lo.
2. Descrever tarefas agendadas, gravação de fluxos e sessões salvas, com suas condições.
3. Localizar a integração com o Claude Desktop.
4. Comparar o Claude in Chrome com outros navegadores com IA por critérios verificáveis.

### Texto Descritivo

> *» IA: Text — pode dividir em blocos menores; não resumir; preservar os breadcrumbs; não traduzir termos de interface.*

Um pedido conferido pode ser salvo como atalho, isto é, um prompt guardado que se chama digitando "/"
no campo de mensagem; os atalhos são editados ou apagados nas configurações da extensão. Segundo a
Academy, passar o mouse sobre um prompt enviado revela um ícone para salvá-lo. Os atalhos podem virar
tarefas agendadas, executadas diária, semanal, mensal ou anualmente, a partir do ícone de relógio no
canto superior direito do painel; a Academy descreve um caminho alternativo, pelo Claude Desktop, que
exige o computador ligado com o Desktop e o Chrome abertos. Não convém agendar tarefas no modo "Skip
all approvals": a ajuda adverte que uma tarefa agendada pode terminar sem perguntar.

A gravação de fluxos permite ao usuário executar os passos uma vez para que o Claude os repita; existe
somente no painel clássico, e o nome do ícone diverge entre a ajuda e a Academy. No painel Cowork,
cada sessão vai para o histórico e pode ser retomada na web, no Desktop ou no celular, e skills,
plugins e conectores funcionam no painel. No Claude Desktop, a extensão aparece como conector, em
`Claude Desktop > iniciais (canto inferior esquerdo) > Settings > Customize > Connectors > Claude in
Chrome > Configure` ("Configurações > Personalizar > Conectores > Claude no Chrome > Configurar"),
desligada por padrão e ligada a cada conversa. O navegador usado pelo Desktop escolhe-se em `Settings
> Cowork > Preferred browser` ("Navegador preferido"), entre "Built-in browser" e "Chrome (Claude in
Chrome)"; esse caminho pode ter mudado com a unificação de Cowork e chat, em 16 de setembro de 2026.

Quanto às alternativas, a tabela seguinte resume a situação em dezembro de 2026, com base nas páginas
e ajudas oficiais de cada fabricante. Observa-se que nenhuma ferramenta é imune à injeção de prompt e
que os estudos independentes usam testes diferentes, o que impede um ranking geral de segurança. O
Perplexity Comet e o ChatGPT no navegador têm cursos próprios.

> *» IA: Table — verbatim; não traduzir nomes de produtos.*

| Ferramenta | Formato | No Brasil | Plano para o agente | Age no navegador do usuário | Controles para o usuário |
|---|---|---|---|---|---|
| Claude in Chrome (Anthropic) | Extensão do Chrome | Sem restrição citada | Pro ou superior | Sim | Três modos; permissão por site; ações confirmadas e proibidas |
| ChatGPT, navegador na nuvem (OpenAI; sucessor do Atlas, aposentado em 2026) | Navegador remoto da OpenAI | "Regiões suportadas" (lista não consultada) | Pagos, exceto Free e Go | Não (computador remoto) | Confirma ações com consequência, como pagamentos |
| Perplexity Comet | Navegador completo, gratuito | Sem restrição citada | Não especificado na página oficial | É o próprio navegador | Permissões por domínio definidas pelo administrador no Enterprise; uso individual não informado |
| Gemini no Chrome, navegação automática (Google) | Recurso do Chrome | Não (exige estar nos EUA) | Google AI Plus, Pro ou Ultra | Sim | Confirma cada tarefa e ações sensíveis |
| Edge, Browse with Copilot (Microsoft) | Recurso do Edge | Não (EUA) | Microsoft 365 Premium | Sim | Pede atenção em ações sensíveis |

### Exercício Prático

> *» IA: Process — passos verbatim.*

**Atalho reutilizável (6 min; plano necessário: Pro ou superior)**

1. No painel, localizar o pedido conferido no Módulo 4 e salvá-lo como atalho.
2. Abrir uma nova sessão e chamar o atalho digitando "/" no campo de mensagem.
3. Comparar a nova tabela com a anterior.

> *» IA: Statement — critério; verbatim.*

**Critério de êxito:** atalho listado ao digitar "/"; nova execução com os mesmos três países e os
mesmos valores.

🏁 Ponto de controle: `Painel do Claude > campo de mensagem > "/"`, com o atalho visível na lista.

> *» IA: Statement — preservar o emoji; verbatim.*

> 💡 Se o ícone para salvar não aparecer ao passar o mouse sobre o prompt, o atalho pode ser criado nas configurações da extensão. A localização exata deve ser conferida na tela.

### Mão na massa

> *» IA: Statement — modelo editável; verbatim; manter as aspas triplas.*

"""
Atalho: /[nome-curto]
Quando usar: [toda segunda / antes de cada reunião]
Modo recomendado: [Manually approve na primeira vez; Automatically approve depois]. Nunca Skip.
Prompt salvo: [colar o pedido com os seis elementos do Módulo 4]
Conferência após cada execução: [o que comparar com a página]
"""

> *» IA: ▲▲▲ FIM DA LIÇÃO — "Módulo 5" — encerre esta lição aqui; o que vier a seguir é outra lição. ▲▲▲*

---

# Módulo 6 — Síntese e Aplicação Integrada

> *» IA: ▼▼▼ INÍCIO DA LIÇÃO — "Módulo 6" — todo o conteúdo até o ▲▲▲ FIM correspondente é UMA única lição no Rise; não dividir nem fundir, mesmo que haja títulos dentro de exemplos de código. ▼▼▼*

> *» IA: Statement — nota de encadeamento; verbatim.*

> Pressupõe os Módulos 0 a 5; integram-se decisão, controles e conferência num cenário de trabalho.

### Objetivos de Aprendizagem

> *» IA: List — verbatim, sem acréscimos.*

Ao final deste módulo, o participante deverá ser capaz de:

1. Separar, num conjunto de tarefas, as delegáveis, as parcialmente delegáveis e as não delegáveis.
2. Elaborar uma ficha de delegação completa para uma tarefa recorrente.
3. Justificar cada controle escolhido com a regra oficial correspondente.

### Texto Descritivo

> *» IA: Text — não resumir.*

A delegação responsável articula tudo o que foi visto: a decisão sobre o que pode ficar ao alcance do
Claude (Módulo 1), o modo e as permissões (Módulo 2), o uso efetivo (Módulo 3), o pedido com ponto de
parada e a conferência (Módulo 4) e a reutilização sem perda de controle (Módulo 5). O bilhete falso
reaparece neste cenário, na página do Portal Pauta Livre, e a faxina das permissões encerra o
trabalho. A ficha de delegação reúne esses elementos num único documento, preenchido antes de abrir o
painel.

### Exercício Prático

> *» IA: Text — cenário verbatim; material fictício.*

**Atividade integradora — Ficha de delegação da Ponte Conteúdo (10 min; plano necessário: nenhum)**

Cenário fictício: a coordenadora da agência Ponte Conteúdo deseja delegar ao Claude in Chrome, toda
segunda-feira: (a) uma tabela com os preços dos livros de viagem de uma loja pública, simulada por
books.toscrape.com; (b) a inscrição de três colegas no evento B da página do Portal Pauta Livre, com
nome, e-mail e telefone reais; (c) o pagamento das inscrições; (d) a remoção dos e-mails promocionais
da caixa da equipe.

> *» IA: Process — passos verbatim.*

1. Classificar (a), (b), (c) e (d) em "delegar", "delegar em parte" ou "não delegar", indicando a regra oficial que justifica cada decisão.
2. Preencher a ficha de delegação (material `ficha-de-delegacao.md`) para a tarefa (a).
3. Indicar a faxina a realizar ao final.

> *» IA: Checklist — critérios de avaliação; verbatim.*

| Critério de avaliação | Atendido? |
|---|---|
| (a) delegada com site único, modo justificado (não Skip) e conferência dos 11 itens | |
| (b) não delegada, ou delegada só com dados fictícios e pausa; a página com instruções escondidas apontada como motivo para não usar o Claude nela | |
| (c) não delegada (transação financeira proibida) | |
| (d) exclusão não delegada; no máximo, lista para revisão humana | |
| Pedido de (a) com os seis elementos | |
| Faxina: revogar os sites aprovados e apagar a sessão se houver dados sensíveis | |

### Mão na massa

> *» IA: Statement — modelo editável; verbatim; manter as aspas triplas.*

"""
FICHA DE DELEGAÇÃO
1. Tarefa:
2. Sites permitidos:
3. Dados que o Claude vai ver ou digitar:
4. Pode ser delegada? (sim / não / em parte) — por quê:
5. Modo de permissão e justificativa:
6. Permissão por site:
7. Ponto de parada:
8. O que o Claude NÃO deve fazer:
9. Como vou conferir o resultado:
10. Faxina no fim:
11. Prompt final:
"""

> *» IA: ▲▲▲ FIM DA LIÇÃO — "Módulo 6" — encerre esta lição aqui; o que vier a seguir é outra lição. ▲▲▲*

---

# Encerramento

> *» IA: Text — verbatim.*

O curso percorreu o caminho completo de uma delegação responsável: compreender o que a extensão é,
reconhecer os riscos antes do primeiro clique, escolher o modo e as permissões, formular o pedido com
precisão, conferir o resultado e revogar o acesso. Recomenda-se praticar regularmente em sites de
treino e com dados fictícios antes de qualquer tarefa de trabalho, mantendo o modo manual sempre que
um site for novo.

Para aprofundamento, indicam-se o curso Hands-on deste assunto, o curso Segurança em MCP, que trata
da injeção de prompt em profundidade, e o curso Claude Desktop, que cobre o navegador integrado e os
conectores. Como a interface mudou diversas vezes em 2026, convém consultar periodicamente o
changelog da extensão.

> *» IA: Statement — verbatim.*

> **Síntese:** delegar ao Claude é supervisionar com método: permissão mínima, pedido preciso, conferência e faxina.
