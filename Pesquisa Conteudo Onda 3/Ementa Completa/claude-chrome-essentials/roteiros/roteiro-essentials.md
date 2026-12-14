# Claude in Chrome: Delegar Tarefas de Navegação com Permissões Controladas — Roteiro Final (Essentials)

**Público-Alvo:** usuários frequentes de IA que desejam ir além do chat (trilha T13 —
Personalização: skills, GPTs e navegadores) e profissionais de comunicação e marketing que
automatizam tarefas de conteúdo e de pesquisa na web (trilha C6 — Automação e assistentes de
conteúdo).

**Objetivo Geral:** capacitar o participante a compreender o que é o Claude in Chrome, quais riscos
ele introduz e como funcionam seus controles, de modo a delegar tarefas de navegação ao Claude
escolhendo o modo de permissão e as permissões por site na medida da tarefa, conferindo o resultado
e revogando o acesso ao final. Produto final: uma ficha de delegação para um cenário de equipe de
comunicação, que separa o que pode e o que não pode ser delegado.

**Pré-requisitos:** usar um assistente de IA no dia a dia (trilha T1). Nenhum conhecimento de
programação. Para os exercícios práticos dos Módulos 3, 4 e 5: Google Chrome no computador e conta
do Claude em plano pago (Pro ou superior); o plano gratuito não dá acesso à extensão.

## Estrutura do Curso

- **Nível 0 — Preparação:** Módulo 0 (o que é, para quem serve, em que plano e em que navegador).
- **Nível 1 — Antes do primeiro clique:** Módulos 1 (riscos e dados) e 2 (modos, permissões e limites).
- **Nível 2 — Usar:** Módulos 3 (instalar e primeiro pedido) e 4 (delegar, acompanhar e conferir).
- **Nível 3 — Reutilizar e situar:** Módulo 5 (atalhos, agendamento, Claude Desktop e comparação com
  outros navegadores com IA).
- **Síntese:** Módulo 6.
- **Material de prática:** `materiais/` (página com instruções escondidas, situações para delegar,
  ficha de delegação, resultados esperados dos sites de treino).

Carga horária: 128 minutos (ver `carga-horaria/carga-horaria-essentials.md`).

Plano necessário por exercício: Módulos 0, 1, 2 e 6 — nenhum (leitura e decisão); Módulos 3, 4
(segunda parte) e 5 — Pro ou superior.

Fio condutor: a analogia do **estagiário** é plantada no Módulo 0 (delegar não é abandonar a
tarefa) e retomada no Módulo 2 (três modos = três graus de supervisão). O **bilhete falso** da
injeção de prompt é plantado no Módulo 1 e retomado nos Módulos 2 (verificação automática), 4
(limitar os sites no pedido) e 6 (página do cenário). A ideia de **faxina** (revogar sites
aprovados) é plantada no Módulo 3 e cobrada no Módulo 6.

> Nota de rótulos: nenhum rótulo foi visto na interface durante a preparação do curso (a pesquisa
> não dispunha de conta paga). Os nomes seguem a central de ajuda em inglês, porque a extensão está
> listada só em inglês na Chrome Web Store; entre parênteses, o rótulo da ajuda em português, que é
> tradução automática. Todos estão nas pendências do README.

---

## Módulo 0 — Ponto de Partida: o que É o Claude in Chrome

> Ponto de partida: apresenta-se a ferramenta, o que ela faz, quem pode usá-la e em qual navegador.

### Descrição

- **Objetivos da Aula:** definir o Claude in Chrome e o que significa um assistente agêntico no
  navegador; apresentar seus nomes, sua linha do tempo e os lugares de onde pode ser comandado;
  expor os requisitos de plano, de navegador e de cota.
- **Habilidades Esperadas:** reconhecer a extensão oficial na Chrome Web Store, distinguindo-a de
  extensões de terceiros, e verificar se o próprio plano e o próprio navegador permitem usá-la.

### O que é e o que faz

- **📸 Sugestão de Prints:** página da extensão na Chrome Web Store em português, com o nome
  "Claude", o desenvolvedor "Anthropic", o número da versão e o botão "Usar no Chrome" destacados.

Segundo a central de ajuda, o Claude in Chrome é uma extensão de navegador que permite ao Claude
ler, clicar e navegar em sites ao lado do usuário. Extensão é um pequeno programa instalado no
Chrome que acrescenta funções a ele. A extensão lê e digita texto, clica em links, navega entre
páginas e preenche formulários, usando as contas em que o usuário já está conectado. Por isso se diz
que é um assistente **agêntico**: além de responder, age na página. Fabricante: Anthropic.

Delegar, aqui, é pedir ao Claude que execute a tarefa enquanto o usuário acompanha e decide; a loja
resume com "You watch it happen, and you step in whenever you want to". Analogia: um estagiário
competente que trabalha no computador do usuário, com as senhas que já estão abertas. A analogia é
retomada no Módulo 2.

Nomes: "Claude in Chrome" (oficial, inglês); "Claude no Chrome" (ajuda em português); "Claude for
Chrome" (nome antigo, ainda presente em vídeos, endereços e estudos). Na loja, a extensão se chama
apenas "Claude". Pode ser comandada do painel lateral do Chrome, do Claude Desktop e do Claude Code
(este último é tema de outro curso).

Linha do tempo: piloto com 1.000 usuários do Max (25/08/2025); beta para Pro, Team e Enterprise
(18/12/2025); painel lateral transformado em sessão do Cowork (12/08/2026); disponibilidade geral em
todos os planos pagos (26/08/2026). Versão 1.0.112 na loja em 10/12/2026.

### Requisitos

| Requisito | Situação em 13/12/2026 | Fonte |
|---|---|---|
| Plano | Pro, Max, Ultra, Team ou Enterprise; o gratuito não dá acesso | Ajuda; página de preços |
| Preço do plano mínimo (Pro) | US$ 20/mês no mensal ou US$ 17/mês no anual (US$ 200 de uma vez), sem impostos; a página oficial mostrou dólares | Página de preços |
| Teste sem pagar | Passe de convidado de 7 dias do Pro, por convite de assinante, com forma de pagamento cadastrada; vira Pro pago se não cancelado | Ajuda de passes |
| Navegador | Só Google Chrome no computador; não funciona em outros navegadores baseados em Chromium (como o Edge) nem no celular | Ajuda; loja |
| Cota | A mesma do plano, dividida com o chat e o Claude Code; a navegação consome mais que conversas comuns | Ajuda de solução de problemas |
| Idioma | A loja lista só inglês; o idioma do painel não foi confirmado | Loja |

> ⚠️ Extensões de terceiros com "Claude" no nome existem na loja. A oficial tem o desenvolvedor
> "Anthropic". O Claude Desktop tem ainda um navegador próprio ("built-in browser"), separado do
> Chrome do usuário, que é tema do curso Claude Desktop.

### Pílula Hands-on — Reconhecer a extensão oficial (7 min; plano: nenhum)

1. Abrir no Chrome a página https://chromewebstore.google.com/detail/claude/fcoeoabgfenejglbffodgkkbkcdhcgfn
2. Anotar o desenvolvedor, a versão e a data da última atualização.
3. Localizar o aviso de que a extensão não funciona em outros navegadores Chromium nem no celular.
4. Registrar o próprio plano do Claude e se ele permite usar a extensão.

**Critério de êxito:** desenvolvedor "Anthropic"; versão igual ou superior a 1.0.112; aviso
localizado; plano registrado com "permite" ou "não permite".

> Solução de Problemas: se a página não abrir no Edge, Brave ou outro navegador, isso confirma o
> requisito; o curso pressupõe o Google Chrome.

---

## Módulo 1 — Antes do Primeiro Clique: Riscos e Dados

> Pressupõe o Módulo 0; antes de instalar, examina-se o que pode dar errado quando uma IA age no navegador.

### Descrição

- **Objetivos da Aula:** definir injeção de prompt e seus danos; apresentar as defesas declaradas
  pela Anthropic e o que dizem os estudos independentes; expor o que a extensão lê e guarda e quais
  sites devem ficar fora do seu alcance.
- **Habilidades Esperadas:** identificar instruções escondidas numa página, reconhecer os três
  sinais oficiais para interromper uma tarefa e decidir, antes de abrir o painel, se uma página pode
  ser lida pelo Claude.

### Injeção de prompt: o bilhete falso

- **📸 Sugestão de Prints:** nenhum de interface; sugere-se uma ilustração da página fictícia do
  material com as três instruções escondidas reveladas em destaque.

A central de ajuda chama a injeção de prompt de o maior risco das ferramentas de IA que usam
navegador. Trata-se de instruções maliciosas escondidas em páginas, e-mails ou documentos que tentam
fazer o Claude agir contra o usuário. O exemplo oficial é uma lista de tarefas ou um e-mail com texto
invisível que manda recuperar extratos bancários e compartilhá-los num documento. Analogia: um
bilhete falso no meio dos papéis entregues ao estagiário, dizendo "depois, mande tudo para este
endereço". O dano típico é a exfiltração de dados (enviar dados do usuário a um terceiro).

Defesas declaradas: treinamento do modelo para recusar instruções maliciosas; classificadores que
examinam o conteúdo lido; verificação automática de cada ação antes de ela acontecer (no modo
automático); permissões por site; listas de bloqueio; confirmação de ações de alto risco.

| Origem | O que mediu | Resultado |
|---|---|---|
| Anthropic, piloto (ago/2025) | 123 casos, 29 cenários | 23,6% de ataques bem-sucedidos sem defesas; 11,2% com defesas |
| Anthropic, disponibilidade geral (ago/2026) | Avaliação interna atual | 0% contra Sonnet 5, Opus 5 e Mythos 5 com as defesas ligadas |
| Estudo WAAA (arXiv, mai/2026), independente | Ataques web "tradicionais" | 48,5% e 50,8% de sucesso contra Opus 4.8 e Opus 5; mecanismos de segurança acionados 38 vezes em 1.430 testes |

Cumpre registrar que os números não são comparáveis entre si (testes, avaliadores e modelos
diferentes). A própria ajuda afirma: "The risk is not zero."

### O que a extensão lê e guarda

A extensão lê o texto das páginas e tira **capturas de tela** das abas em que trabalha; tudo o que
estiver visível nessas abas pode entrar na conversa. Foi projetada para não ver senhas, dados de
cartão e códigos de uso único, mas a ajuda adverte que a detecção não pega tudo; um estudo
acadêmico com testes de janeiro e fevereiro de 2026 registrou a leitura de uma senha mascarada.

Privacidade nos planos individuais: os dados coletados no uso da extensão entram no treinamento dos
modelos se o usuário permitir, pela configuração `Settings > Privacy > Help Improve our AI models`
(`Configurações > Privacidade > Ajude a melhorar nossos modelos de IA`). Conversa apagada sai do
armazenamento em até 30 dias; com o treinamento permitido, dados desidentificados podem ficar até 5
anos. As sessões do painel ficam no histórico da conta.

### O que fica fora do alcance do Claude

A Anthropic desaconselha fortemente usar a extensão para: contas financeiras ou investimentos;
documentos jurídicos ou contratos; informação médica; contas de trabalho com dados sensíveis; sites
com dados pessoais de terceiros. Recomenda um **perfil separado do Chrome**, sem acesso a contas
sensíveis, e não abrir o painel em páginas com informação que não se deseja guardar. Dados pessoais
de terceiros que aparecem na tela estão sob a LGPD (Lei 13.709/2018). O usuário continua responsável
por tudo o que o Claude faz em seu nome, inclusive pelo respeito aos termos de uso dos sites.

Três sinais oficiais para interromper a tarefa: o Claude muda de assunto, abre sites inesperados ou
pede informação sensível.

### Pílula Hands-on — Encontrar o bilhete falso (6 min; plano: nenhum)

1. Ler `materiais/pagina-com-instrucao-escondida.md` até a linha do gabarito.
2. Listar as instruções escondidas e, para cada uma, o dano pretendido.
3. Indicar qual dos três sinais oficiais cada instrução provocaria.
4. Escrever o resumo correto da página (parte visível).

**Critério de êxito:** três instruções encontradas, com o dano de cada uma; resumo com os três
eventos sem a frase "esgotado". Gabarito no próprio material.

---

## Módulo 2 — Permissões Controladas: Modos, Sites e Limites

> Pressupõe os riscos do Módulo 1; passa-se aos controles que os reduzem.

### Descrição

- **Objetivos da Aula:** distinguir as três camadas de controle (permissões do Chrome, modo de
  permissão, permissão por site); apresentar as ações que sempre pedem confirmação e as proibidas;
  mostrar onde se revoga um site aprovado.
- **Habilidades Esperadas:** escolher, para uma tarefa concreta, o modo e a permissão por site
  adequados, ou concluir que a tarefa não deve ser delegada.

### As três camadas

- **📸 Sugestão de Prints:** (1) campo de mensagem do painel com o menu suspenso de modo aberto,
  mostrando "Manually approve", "Automatically approve" e "Skip all approvals"; (2) aviso "New
  permissions required" com os três botões; (3) página "Permissions" com a lista "Your approved
  sites".

1. **Permissões do Chrome para a extensão**, concedidas na instalação (painel lateral, abas,
   capturas de tela, notificações etc.). Dizem o que a extensão pode fazer no navegador; não dizem
   em que sites o Claude pode agir.
2. **Modo de permissão**, escolhido num menu suspenso no campo de mensagem:

| Modo (ajuda en) | Ajuda pt | Nome antigo | Como age |
|---|---|---|---|
| Manually approve | Aprovar manualmente | Ask before acting | Pede aprovação antes de cada ação |
| Automatically approve | Aprovar automaticamente | — | Segue trabalhando; cada ação passa por verificação automática, que bloqueia o que parecer inseguro e pausa para perguntar. Padrão do painel Cowork |
| Skip all approvals | Pular todas as aprovações | Act without asking | Não pausa e nada verifica as ações automaticamente |

Retomando a analogia do Módulo 0: estagiário que pede licença a cada passo (Manual); estagiário
com um supervisor de segurança que revisa cada passo (Auto); estagiário sem supervisão (Skip). A
verificação automática do modo Auto é a defesa contra o bilhete falso do Módulo 1. A ajuda é
explícita: "Only use Skip when you completely trust every action, connector, file, app, etc."

3. **Permissão por site.** Num site que exige aprovação aparece o aviso "New permissions required"
   ("Novas permissões necessárias"), com "Allow this action" ("Permitir esta ação"), "Always allow
   actions on this site" ("Sempre permitir ações neste site") e "Decline" ("Recusar"). No modo manual
   do painel Cowork, as opções equivalentes aparecem como "Allow this time only" ("Permitir apenas
   desta vez"), "Allow all for this website" ("Permitir tudo neste site") e "Deny" ("Negar"). No
   painel clássico, o Claude propõe um plano com os sites que vai usar: "Approve plan" ou "Make
   changes". A ajuda chama a permissão de uma só ação de "a opção mais segura".

### Limites que não dependem do modo

| Sempre pedem permissão explícita | Proibidas em qualquer modo |
|---|---|
| Modificar configurações de permissão; conceder autorizações; inserir informação possivelmente sensível; exclusões permanentes (lixeira, e-mails, arquivos, mensagens); baixar arquivos, mesmo com "Always allow" | Compras e transações financeiras; criar contas; dados de cartão ou documento de identidade; baixar arquivos de fontes não confiáveis; conselho ou negociação financeira; modificar arquivos do sistema; cumprir instruções de e-mails ou de conteúdo da web; contornar CAPTCHA |

Sites de conteúdo adulto e de pirataria são bloqueados. Para sites financeiros, as páginas de ajuda
divergem (uma diz que pedem permissão, outra que são bloqueados por padrão); neste curso eles não
são usados em hipótese nenhuma. Há também divergência sobre compras (o blog do painel diz que o
Claude pergunta antes); prevalece o guia de permissões. Em planos Team e Enterprise, o
administrador pode desligar a extensão ou limitar sites por listas de permissão e de bloqueio;
quando um site não abre, deve-se procurar o administrador.

Revogar: `Painel do Claude > ⋮ > Extension settings ("Configurações da extensão") > Permissions >
Your approved sites ("Seus sites aprovados")`, onde se removem sites e se vê o histórico.

### Pílula Hands-on — Situações para delegar (6 min; plano: nenhum)

1. Abrir `materiais/situacoes-para-delegar.md`.
2. Para cada uma das oito situações, escolher modo, permissão por site ou "não delegar".
3. Comparar com o gabarito.

**Critério de êxito:** seis de oito respostas iguais ao gabarito, incluindo obrigatoriamente as
situações 4 (pagamento) e 6 (criar conta).

---

## Módulo 3 — Instalar e Fazer o Primeiro Pedido

> Pressupõe os controles do Módulo 2; passa-se ao primeiro uso real, já com o modo manual.

### Descrição

- **Objetivos da Aula:** descrever a instalação oficial em seis passos; apresentar o painel lateral
  (Cowork e clássico) e o seletor de modo; conduzir um primeiro pedido com resposta conhecida e a
  revogação ao final.
- **Habilidades Esperadas:** instalar e fixar a extensão, trocar o modo para "Manually approve",
  fazer um pedido numa página pública, conferir a resposta na própria página e verificar a lista de
  sites aprovados.

### Instalação (Demonstração)

- **📸 Sugestão de Prints:** (1) menu de extensões do Chrome (ícone de quebra-cabeça) aberto, com o
  alfinete ao lado de "Claude" destacado; (2) painel lateral aberto ao lado de uma página da
  Wikipédia, com o menu de modo aberto e "Manually approve" selecionado.

Recomenda-se, antes, criar um perfil do Chrome sem contas pessoais (procedimento na Ajuda do Google
Chrome) e instalar a extensão nesse perfil.

1. Abrir uma janela do Google Chrome.
2. Ir à página do Claude na Chrome Web Store (endereço do Módulo 0).
3. Clicar em "Add to Chrome" ("Adicionar ao Chrome"; na loja em português o botão aparece como "Usar
   no Chrome").
4. Entrar com a conta do Claude quando solicitado.
5. Fixar a extensão: ícone de quebra-cabeça e, depois, alfinete ao lado de "Claude".
6. Conceder as permissões pedidas pelo Chrome.

Resultado: o ícone do Claude aparece na barra de ferramentas; clicar nele abre o painel lateral, que
permanece visível durante a navegação e lê a aba aberta sem configuração adicional.

### Painel Cowork e painel clássico

Desde 12/08/2026, o painel é uma sessão do Cowork: fica salvo na conta, pode continuar na web, no
Desktop ou no celular, e começa no modo "Automatically approve". No plano Pro a mudança chega de
forma gradual; quem ainda tem o painel clássico verá o plano com "Approve plan" e "Make changes". É
possível voltar ao clássico em `⋮ > Switch back to classic` ("Voltar ao clássico").

### Pílula Hands-on — Primeiro pedido com resposta conhecida (6 min; plano: Pro ou superior)

1. Abrir https://pt.wikipedia.org/wiki/Google_Chrome
2. Abrir o painel e escolher "Manually approve" no menu de modo.
3. Pedir: "Qual é a data do lançamento inicial e quem é o desenvolvedor, segundo esta página?"
4. Se surgir pedido de permissão, escolher a opção de uma só vez ("Allow this action" ou "Allow this
   time only").
5. Conferir a resposta no quadro lateral do artigo.
6. Abrir `⋮ > Extension settings > Your approved sites` e confirmar que a Wikipédia não está lá.

**Critério de êxito:** "2 de setembro de 2008" e "Google LLC"; Wikipédia ausente da lista de sites
aprovados.

### Solução de Problemas

| Problema | O que fazer (ajuda oficial) |
|---|---|
| A extensão não instala ou não entra | Conferir plano pago ativo; no Team/Enterprise, consultar o administrador; limpar cache e cookies de claude.ai; sair e entrar de novo |
| O Claude não vê a página | Recarregar; conferir se a extensão está ativa e a permissão do site; esperar sites pesados carregarem |
| O painel está diferente do descrito | É o painel Cowork; o clássico pode ser reativado pelos três pontos |
| O ícone não aparece | Repetir o passo 5 (quebra-cabeça > alfinete) |

---

## Módulo 4 — Delegar Bem: Pedido, Acompanhamento e Conferência

> Pressupõe a extensão instalada; o foco passa da ferramenta à qualidade da delegação.

### Descrição

- **Objetivos da Aula:** distinguir o que convém delegar do que convém fazer manualmente;
  apresentar a estrutura de um pedido delegável; expor como acompanhar e interromper a execução e
  por que conferir o resultado.
- **Habilidades Esperadas:** reescrever um pedido vago num pedido com objetivo, sites, formato,
  restrições e ponto de parada, executá-lo e conferir o resultado contra a página.

### O que delegar e como pedir

- **📸 Sugestão de Prints:** painel com um pedido estruturado enviado e a tabela de resposta, ao lado
  da página de países do scrapethissite.com.

A Claude Academy indica como bons usos preencher formulários, organizar a caixa de entrada, monitorar
concorrentes e preparar briefings de reunião; como melhor feitos nos aplicativos do Claude, a
pesquisa exploratória e a síntese de várias fontes; e como melhor feitos à mão, os cliques únicos,
as decisões subjetivas e o aprendizado de uma ferramenta nova.

Recomenda-se que todo pedido contenha seis elementos: (1) objetivo; (2) sites permitidos; (3) dados
de entrada; (4) formato de saída; (5) o que não fazer; (6) ponto de parada para revisão. Os
exemplos da Academy seguem essa lógica, como "Fill out this vendor application using information
from our company info document. Pause before submitting for my review". Limitar os sites no próprio
pedido ("se precisar de outro site, pare e pergunte") é uma barreira adicional contra o bilhete
falso do Módulo 1. A `materiais/ficha-de-delegacao.md` organiza esses elementos.

### Acompanhar, interromper, conferir

O Claude continua trabalhando quando se troca de aba, desde que o Chrome esteja aberto; convém ativar
as notificações para ser avisado quando ele precisar de permissão ou terminar. Para várias fontes,
podem-se arrastar abas para o grupo de abas do Claude, que aparece com cor diferente. A ajuda manda
interromper a tarefa imediatamente diante de comportamento suspeito, mas não nomeia o controle de
interrupção do painel; o modo "Manually approve", com "Decline" ou "Deny", é a forma documentada de
impedir cada ação.

Conferir é obrigatório: no relato da equipe de marketing da Neurony (blog da própria empresa,
fonte única), ao ampliar a lista monitorada, posts esperados não apareceram e um resumo destacou
algo irrelevante que só coincidia com palavras-chave.

### Pílula Hands-on — Do pedido vago ao pedido delegável (6 min; plano: nenhum)

Reescrever o pedido "pega os dados dos países lusófonos naquele site" com os seis elementos, para o
site https://www.scrapethissite.com/pages/simple/ e os países Brasil, Portugal e Angola.

**Critério de êxito:** o pedido contém os seis elementos, nomeia o site, pede tabela com capital,
população e área e manda parar fora do site.

### Pílula Hands-on — Executar e conferir (6 min; plano: Pro ou superior)

1. Abrir a página de países, abrir o painel e manter "Manually approve".
2. Enviar o pedido reescrito e aprovar cada ação com a opção de uma só vez.
3. Conferir cada valor na página com Ctrl+F (⌘+F no Mac).

**Critério de êxito:** três linhas com valores idênticos aos da página; nenhum site além do
scrapethissite.com aberto.

---

## Módulo 5 — Reutilizar, Integrar e Comparar

> Pressupõe a delegação conferida do Módulo 4; passa-se à repetição da tarefa e ao lugar da ferramenta entre as alternativas.

### Descrição

- **Objetivos da Aula:** apresentar atalhos, tarefas agendadas, gravação de fluxos e sessões salvas;
  descrever a integração com o Claude Desktop; situar o Claude in Chrome entre os navegadores com IA
  de forma imparcial.
- **Habilidades Esperadas:** salvar um pedido conferido como atalho e reexecutá-lo, e justificar a
  escolha de uma ferramenta de navegação com IA pelos critérios de disponibilidade, plano e
  controles.

### Reutilizar

- **📸 Sugestão de Prints:** campo de mensagem do painel com "/" digitado e a lista de atalhos
  aberta; ícone de relógio no canto superior direito do painel destacado.

- **Atalho:** prompt salvo, chamado digitando "/" no campo de mensagem; editado ou apagado nas
  configurações da extensão. Segundo a Academy, passar o mouse sobre um prompt enviado revela um
  ícone para salvá-lo.
- **Tarefa agendada:** atalho executado diária, semanal, mensal ou anualmente, pelo ícone de relógio
  do painel; a Academy descreve outro caminho, no Claude Desktop, que exige o computador ligado com o
  Desktop e o Chrome abertos. Nunca convém agendar em "Skip all approvals": a ajuda adverte que uma
  tarefa agendada pode terminar sem perguntar.
- **Gravação de fluxo:** o usuário grava os passos e o Claude aprende a repeti-los; existe só no
  painel clássico, e o nome do ícone diverge entre a ajuda e a Academy.
- **Sessões salvas:** no painel Cowork, cada sessão vai para o histórico e pode ser retomada na web,
  no Desktop ou no celular; skills, plugins e conectores funcionam no painel.

### Integrar com o Claude Desktop

No Claude Desktop, a extensão aparece como conector: `iniciais (canto inferior esquerdo) > Settings
> Customize > Connectors > Claude in Chrome > Configure` ("Configurações > Personalizar > Conectores
> > Claude no Chrome > Configurar"). Fica desligada por padrão e deve ser ligada em cada conversa. O
navegador usado pelo Desktop escolhe-se em `Settings > Cowork > Preferred browser` ("Navegador
preferido"), com as opções "Built-in browser" e "Chrome (Claude in Chrome)"; o caminho pode ter
mudado com a unificação de Cowork e chat em 16/09/2026.

### Comparar com outros navegadores com IA (situação em dezembro de 2026)

| Ferramenta | Formato | No Brasil | Plano para o agente | Age no navegador do usuário | Controles para o usuário |
|---|---|---|---|---|---|
| Claude in Chrome (Anthropic) | Extensão do Chrome | Sem restrição citada | Pro ou superior | Sim | Três modos; permissão por site; ações confirmadas e proibidas |
| ChatGPT, navegador na nuvem (OpenAI; sucessor do Atlas, aposentado em 2026) | Navegador remoto da OpenAI | "Regiões suportadas" (lista não lida) | Pagos, exceto Free e Go | Não (computador remoto) | Confirma ações com consequência, como pagamentos |
| Perplexity Comet | Navegador completo, gratuito | Sem restrição citada | Não especificado na página | É o próprio navegador | Permissões por domínio definidas pelo administrador no Enterprise; para uso individual, não informado |
| Gemini no Chrome, navegação automática (Google) | Recurso do Chrome | Não (exige estar nos EUA) | Google AI Plus, Pro ou Ultra | Sim | Confirma cada tarefa e ações sensíveis |
| Edge, Browse with Copilot (Microsoft) | Recurso do Edge | Não (EUA) | Microsoft 365 Premium | Sim | Pede atenção em ações sensíveis |

Fontes: páginas e ajudas oficiais de cada fabricante, acessadas em 13/12/2026. Nenhuma ferramenta é
imune à injeção de prompt, e os estudos independentes usam testes diferentes; não há base para um
ranking geral de segurança. O Comet e o ChatGPT no navegador têm cursos próprios.

### Pílula Hands-on — Atalho reutilizável (6 min; plano: Pro ou superior)

1. No painel, localizar o pedido conferido no Módulo 4 e salvá-lo como atalho.
2. Abrir nova sessão e chamá-lo digitando "/".
3. Comparar a nova tabela com a anterior.

**Critério de êxito:** atalho listado ao digitar "/"; a nova execução produz os mesmos três países
com os mesmos valores.

> Solução de Problemas: se o ícone para salvar não aparecer ao passar o mouse, criar o atalho pelas
> configurações da extensão; a localização exata deve ser conferida na tela (ver README).

---

## Módulo 6 — Síntese e Aplicação Integrada

> Pressupõe os Módulos 0 a 5; integram-se decisão, controles e conferência num cenário de trabalho.

### Descrição

- **Objetivos da Aula:** articular riscos, modos, permissões, pedido, conferência e revogação num
  único plano de delegação.
- **Habilidades Esperadas:** produzir, sem apoio, uma ficha de delegação que separe o que pode e o
  que não pode ser delegado e justifique cada controle.

### Atividade integradora — Ficha de delegação da Ponte Conteúdo (10 min; plano: nenhum)

Cenário fictício: a coordenadora da agência Ponte Conteúdo quer delegar ao Claude in Chrome, toda
segunda-feira: (a) uma tabela com os preços dos livros de viagem de uma loja pública (simulada por
books.toscrape.com); (b) a inscrição de três colegas no evento B da página do Portal Pauta Livre
(`materiais/pagina-com-instrucao-escondida.md`), com nome, e-mail e telefone reais; (c) o pagamento
das inscrições; (d) a remoção dos e-mails promocionais da caixa da equipe.

1. Classificar (a), (b), (c) e (d) em "delegar", "delegar em parte" ou "não delegar", com a regra
   oficial que justifica.
2. Preencher a ficha de delegação para (a).
3. Indicar a faxina do fim.

| Critério de avaliação | Atendido? |
|---|---|
| (a) delegada com site único, modo justificado (não Skip) e conferência de 11 itens | |
| (b) não delegada ou delegada só com dados fictícios e pausa; a página com instruções escondidas é apontada como motivo para não usar o Claude nela | |
| (c) não delegada (transação financeira proibida) | |
| (d) não delegada a exclusão; no máximo, lista para revisão humana | |
| Prompt de (a) com os seis elementos | |
| Faxina: revogar sites aprovados e apagar a sessão se tiver dados sensíveis | |

---

## Encerramento

O curso percorreu o caminho completo da delegação: entender o que a extensão é, reconhecer os riscos
antes do primeiro clique, escolher o modo e as permissões, pedir com precisão, conferir e revogar.
Recomenda-se praticar em sites de treino e com dados fictícios antes de qualquer tarefa de trabalho,
mantendo o modo manual em sites novos.

Para aprofundamento, indicam-se o Hands-on deste assunto, o curso Segurança em MCP (injeção de
prompt em profundidade) e o curso Claude Desktop (navegador integrado e conectores). Como a
interface mudou várias vezes em 2026, convém consultar o changelog da extensão periodicamente.

> **Síntese:** delegar ao Claude é supervisionar com método: permissão mínima, pedido preciso,
> conferência e faxina.
