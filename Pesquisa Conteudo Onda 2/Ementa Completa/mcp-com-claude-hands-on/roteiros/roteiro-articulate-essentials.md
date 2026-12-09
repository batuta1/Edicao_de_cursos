# Plano de Aula — MCP com Claude (Essentials)

> *» IA: Cover — título verbatim; não traduzir "MCP", "Claude", "Claude Desktop", "Claude Code", "Cowork", "Plugins", "Filesystem" nem opções de interface.*

## Identificação

> *» IA: Table — verbatim.*

| Campo | Definição |
|---|---|
| Curso | MCP com Claude (Essentials) |
| Natureza | Autoinstrucional, introdutório e prático |
| Carga horária | 129 minutos |
| Público-alvo | Desenvolvedores e equipes de TI (trilhas Construindo com MCP e Integração, MCP e automação de TI) |
| Pré-requisitos | MCP - Essentials e MCP - Hands On; Claude Code no VSCode - Hands On; Construindo Servidores MCP - Hands On; leitura de arquivos de configuração JSON |
| Recursos necessários | Computador com internet; Claude Desktop (Windows, macOS ou Linux); Node.js 24 ou superior para o servidor Filesystem; conta Claude em qualquer plano (o plano gratuito permite conectores e um conector personalizado; Claude Code, Pesquisa e tarefas agendadas exigem Pro, Max, Ultra, Team ou Enterprise) |

### Objetivo Geral

> *» IA: Text — verbatim.*

O curso tem por finalidade capacitar o participante a combinar, no Claude, conectores de tipos
diferentes — arquivos locais, web e serviços — numa mesma tarefa de várias etapas, com permissões
adequadas ao risco, conferência do resultado na fonte e uma forma definida de repetir o fluxo. Como
produto final, o participante elabora a ficha de um fluxo com três conectores, pronta para ser
executada e repetida.

### Competências a Desenvolver

> *» IA: List — verbatim, sem acréscimos.*

Concluído o curso, o participante deverá demonstrar capacidade de:

1. Verificar o que o próprio plano permite e preparar um ambiente de teste.
2. Distinguir conector remoto, conector personalizado, extensão de desktop, servidor local, plugin e skill.
3. Definir permissões e modos de aprovação adequados ao risco de cada ferramenta.
4. Ligar ao Claude conectores do diretório, conectores personalizados e servidores locais, diagnosticando as falhas mais comuns.
5. Conduzir uma tarefa de várias etapas com plano prévio, aprovação das escritas e conferência das ferramentas usadas.
6. Tornar um fluxo repetível com Projeto, tarefa agendada, plugin ou `.mcp.json`.

### Estrutura e Sequência dos Módulos

> *» IA: Text — verbatim.*

Os módulos seguem a ordem de montagem de um fluxo: verificar o ambiente, conhecer as peças, proteger
antes de ligar, ligar cada peça, combiná-las numa tarefa e, por fim, repetir o fluxo. Cada módulo
pressupõe o anterior.

> *» IA: Table — verbatim.*

| Módulo | Título | Referência | Tempo |
|---|---|---|---|
| 0 | Preparação e Verificação Inicial | claude.com/pricing (08/12/2026); ajuda "Use conectores para estender os recursos do Claude" | 13 min |
| 1 | O Mapa das Peças | Ajuda "Quando usar conectores de desktop e web"; claude.com/docs "Connectors, skills, and plugins" e "Connector verification" | 21 min |
| 2 | Segurança antes de Combinar | Ajuda "Get started with Claude Cowork"; "Comece com conectores personalizados usando MCP remoto"; Simon Willison, "The lethal trifecta" | 21 min |
| 3 | Ligar as Peças | Ajuda "Comece com conectores personalizados" e "Primeiros passos com servidores MCP locais"; modelcontextprotocol.io "Connect to local MCP servers" | 22 min |
| 4 | Combinar Conectores numa Tarefa | Ajuda "Gerenciar o acesso às ferramentas do Claude" e "Como Claude sugere aplicativos conectados"; claude.com/docs "Build an MCP server for Claude" | 24 min |
| 5 | Tornar o Fluxo Repetível | Ajuda "Agendar tarefas recorrentes no Claude Cowork"; code.claude.com "Connect Claude Code to tools via MCP" | 16 min |
| 6 | Síntese e Aplicação Integrada | Módulos 0 a 5 | 12 min |

> *» IA: Statement — preservar o emoji; preservar os breadcrumbs.*

> 🧭 Em 30/11/2026, o item `Personalizar` da barra lateral passou a se chamar `Plugins` nos planos Free, Pro, Max e Ultra; em Team e Enterprise a mudança chega aos poucos. Cada caminho deste curso traz as duas formas. Recomenda-se conferir os nomes na própria interface, que muda com frequência.

---

# Módulo 0 — Preparação e Verificação Inicial

> *» IA: ▼▼▼ INÍCIO DA LIÇÃO — "Módulo 0" — todo o conteúdo até o ▲▲▲ FIM correspondente é UMA única lição no Rise; não dividir nem fundir, mesmo que haja títulos dentro de exemplos de código. ▼▼▼*

> *» IA: Statement — nota de encadeamento; verbatim.*

> Ponto de partida do curso: antes de combinar qualquer conector, verifica-se o que o plano permite, em quais superfícies cada recurso funciona e onde os exercícios serão feitos.

### Objetivos de Aprendizagem

> *» IA: List — verbatim, sem acréscimos.*

Ao final deste módulo, o participante deverá ser capaz de:

1. Identificar os recursos de conexão disponíveis em cada plano do Claude.
2. Distinguir as superfícies em que conectores remotos e servidores locais funcionam.
3. Localizar a página de conectores na interface antiga e na atual.
4. Justificar o uso de uma pasta de teste sem dados pessoais.

### Texto Descritivo

> *» IA: Text — pode dividir em blocos menores; não resumir; preservar os breadcrumbs.*

No Claude, a conexão com serviços externos depende do plano contratado, mas em grau menor do que em
outros assistentes. A página oficial de preços, consultada em 08/12/2026, indica que o plano
gratuito já permite conectores do diretório, extensões de desktop e busca na web, e a central de
ajuda acrescenta que conectores personalizados — servidores MCP remotos adicionados pela URL — estão
disponíveis em todos os planos, com o limite de um no plano gratuito. Recursos como Claude Code,
Pesquisa (Research) e tarefas agendadas, por outro lado, exigem um plano pago.

> *» IA: Table — verbatim.*

| Recurso (08/12/2026) | Free | Pro / Max / Ultra | Team / Enterprise |
|---|---|---|---|
| Conectores do diretório e extensões de desktop | Sim | Sim | Sim (o administrador habilita) |
| Conector personalizado | 1 | Sim | Proprietários (Team); função com "Gerenciar Bibliotecas" (Enterprise) |
| Busca na web | Sim | Sim | Sim |
| Pesquisa (Research) | Não | Sim | Sim |
| Claude Code | Não | Sim | Sim |
| Tarefas agendadas | Não | Sim | Sim |
| Projetos | Até 5 | Sim | Sim |

> *» IA: Text — verbatim; preservar os breadcrumbs.*

Convém distinguir também as superfícies. Conectores remotos funcionam na web, nos aplicativos de
celular, no Claude Desktop, no Cowork e no Claude Code. Extensões de desktop e servidores locais, por
rodarem no computador do usuário, funcionam apenas no Claude Desktop e no Claude Code. Para os
exercícios, a instalação mínima é o Claude Desktop (Windows, macOS ou Linux) e o Node.js na versão
24 ou superior, exigida pelo servidor Filesystem de referência.

> *» IA: Text — verbatim; preservar os breadcrumbs.*

A página de conectores fica em `Claude > Personalizar > Conectores` na interface anterior e em
`Claude > Plugins` na interface atual; numa conversa, o caminho é `Claude > "+" > Conectores`.
Recomenda-se, por fim, criar uma pasta de teste — `Documentos/curso-mcp` — e não usar dados
pessoais de clientes em nenhum exercício. Conectores agem com as permissões da conta do usuário, e o
ambiente de teste limita o alcance de qualquer erro.

> *» IA: Statement — preservar o emoji.*

> ⚠️ Preços de referência: Pro US$ 17 por mês no plano anual ou US$ 20 no mensal; Max US$ 100; Ultra US$ 200. Na App Store brasileira, o Pro mensal custa R$ 129,90. O site oficial não exibe preços em reais; os valores mudam e devem ser conferidos.

### Exercício Prático

> *» IA: Process — passos verbatim; critério em Statement.*

**Localização dos recursos (6 min)**

1. Abrir o Claude e localizar `Plugins` (ou `Personalizar`) na barra lateral.
2. Abrir uma conversa e seguir `"+" > Conectores > Gerenciar conectores`.
3. Anotar o plano da conta e, na tabela, quantos conectores personalizados ele permite.
4. Criar a pasta `Documentos/curso-mcp`.

🏁 Ponto de controle: `Claude > "+" > Conectores` exibe a lista de conectores da conta, ainda que vazia.

**Critério de êxito:** os dois caminhos encontrados, o plano e o limite anotados e a pasta criada.

### Mão na massa

> *» IA: Statement — prompt verbatim; manter as aspas triplas.*

"""
Meu plano do Claude é [Free / Pro / Max / Ultra / Team / Enterprise] e uso [Windows / macOS / Linux].
Com base na central de ajuda da Anthropic, liste o que posso fazer com conectores neste plano:
conectores do diretório, conectores personalizados (quantos), extensões de desktop, Claude Code e
tarefas agendadas. Indique a fonte de cada item.
"""

> *» IA: ▲▲▲ FIM DA LIÇÃO — "Módulo 0" — encerre esta lição aqui; o que vier a seguir é outra lição. ▲▲▲*

---

# Módulo 1 — O Mapa das Peças

> *» IA: ▼▼▼ INÍCIO DA LIÇÃO — "Módulo 1" — todo o conteúdo até o ▲▲▲ FIM correspondente é UMA única lição no Rise; não dividir nem fundir, mesmo que haja títulos dentro de exemplos de código. ▼▼▼*

> *» IA: Statement — nota de encadeamento; verbatim.*

> Pressupõe o ambiente verificado no Módulo 0; o foco passa aos tipos de peça que um fluxo pode combinar e ao lugar em que cada uma funciona.

### Objetivos de Aprendizagem

> *» IA: List — verbatim, sem acréscimos.*

Ao final deste módulo, o participante deverá ser capaz de:

1. Definir conector, conector personalizado, extensão de desktop, plugin e skill.
2. Escolher entre conector remoto e extensão de desktop para uma ferramenta dada.
3. Interpretar os rótulos Verificado, Comunidade e Personalizado.
4. Situar as principais mudanças de nome entre 2024 e 2026.

### Texto Descritivo

> *» IA: Text — pode dividir em blocos menores; não resumir.*

No Claude, "conector" é o nome que o usuário vê para uma conexão com um servidor MCP. Retoma-se aqui
o conceito do curso MCP - Essentials: o servidor MCP é um programa que oferece ferramentas a um
assistente, como uma tomada padronizada à qual diferentes aparelhos se ligam. O conector é o cabo
entre o Claude e essa tomada. Há dois tipos de cabo: o **conector remoto**, que liga a um servidor na
internet, e a **extensão de desktop**, que liga a um servidor instalado no próprio computador.

> *» IA: Table — verbatim.*

| Peça | O que é | Onde funciona |
|---|---|---|
| Conector remoto (diretório) | Servidor MCP na internet, listado no diretório da Anthropic | Todas as superfícies |
| Conector personalizado | Servidor MCP remoto adicionado pelo próprio usuário, pela URL | Todas as superfícies; o acesso parte da nuvem da Anthropic |
| Extensão de desktop (`.mcpb`, antes `.dxt`) | Servidor MCP local empacotado, instalado com um clique | Claude Desktop e Claude Code |
| Servidor local configurado à mão | Entrada no arquivo `claude_desktop_config.json` | Claude Desktop |
| Plugin | Pacote instalável com skills, conectores, comandos e agentes | Conforme o servidor que traz |
| Skill | Instruções, com scripts opcionais, que o Claude carrega quando a tarefa pede | Onde estiver instalada |

> *» IA: Text — verbatim.*

O guia rápido da Anthropic resume a escolha: se a ferramenta é um serviço em nuvem ao qual se faz
login (Slack, Notion, GitHub), usa-se um conector remoto; se ela roda no computador — arquivos
locais, um banco de dados em localhost, um aplicativo sem versão em nuvem —, usa-se uma extensão de
desktop. Cumpre distinguir ainda conector e skill: o conector dá o acesso, como a chave de uma sala;
a skill dá o método, como o procedimento escrito de como trabalhar nela. O plugin reúne os dois num
pacote.

> *» IA: Text — verbatim.*

O diretório marca cada conector com um rótulo. **Verificado** indica que a Anthropic testou as
ferramentas mais de perto; a própria documentação ressalva que a verificação "não é uma auditoria de
segurança". **Comunidade** indica um desenvolvedor terceiro com triagem automática, e
**Personalizado** indica um conector adicionado pelo próprio usuário, sem revisão. Os conectores do
diretório e os personalizados usam a mesma tecnologia; muda apenas o grau de revisão.

> *» IA: Text — verbatim.*

Os nomes mudaram depressa. O MCP foi lançado em novembro de 2024, com suporte apenas a servidores
locais no Claude Desktop. Em maio de 2025, as "Integrations" levaram servidores remotos à web; em
junho do mesmo ano surgiram as extensões de desktop no formato `.dxt`; em julho, o diretório de
conectores; em novembro de 2025, o formato, já renomeado `.mcpb`, passou a integrar o projeto MCP.
Em 30/11/2026, `Personalizar` tornou-se `Plugins`. Materiais antigos que falam em "Integrations" ou
`.dxt` descrevem, portanto, as mesmas peças com nomes anteriores.

### Exercício Prático

> *» IA: Process — enunciado verbatim; gabarito em Statement.*

**Classificação das peças (6 min)**

Classificar cada item como conector remoto ou extensão de desktop: (1) Notion; (2) pasta Documentos;
(3) banco de dados em localhost; (4) GitHub; (5) servidor próprio com URL pública; (6) servidor
próprio que roda no notebook; (7) Slack; (8) aplicativo de desktop sem nuvem.

> *» IA: Statement — gabarito verbatim.*

**Gabarito:** conector remoto — 1, 4, 5 e 7; extensão de desktop — 2, 3, 6 e 8. Fundamentação: guia
rápido "Quando usar conectores de desktop e web" (central de ajuda, 23/10/2026).

### Mão na massa

> *» IA: Statement — prompt verbatim; manter as aspas triplas.*

"""
Vou montar um fluxo com estas ferramentas: [liste as ferramentas]. Para cada uma, diga se o caminho
no Claude é conector do diretório, conector personalizado, extensão de desktop ou servidor local no
claude_desktop_config.json, e em quais superfícies (web, celular, Desktop, Cowork, Claude Code) ela
vai funcionar.
"""

> *» IA: ▲▲▲ FIM DA LIÇÃO — "Módulo 1" — encerre esta lição aqui; o que vier a seguir é outra lição. ▲▲▲*

---

# Módulo 2 — Segurança antes de Combinar

> *» IA: ▼▼▼ INÍCIO DA LIÇÃO — "Módulo 2" — todo o conteúdo até o ▲▲▲ FIM correspondente é UMA única lição no Rise; não dividir nem fundir, mesmo que haja títulos dentro de exemplos de código. ▼▼▼*

> *» IA: Statement — nota de encadeamento; verbatim.*

> Pressupõe o mapa das peças do Módulo 1; o foco passa ao que cada peça pode fazer e a quem decide, antes que qualquer uma seja ligada.

### Objetivos de Aprendizagem

> *» IA: List — verbatim, sem acréscimos.*

Ao final deste módulo, o participante deverá ser capaz de:

1. Aplicar as permissões Sempre permitir, Sempre perguntar e Bloqueado a ferramentas de um conector.
2. Prever o efeito dos modos Manual, Auto e Skip sobre cada permissão.
3. Reconhecer a combinação de conectores que forma a trifeta letal.
4. Identificar injeção de prompt em conteúdo lido por um conector.

### Texto Descritivo

> *» IA: Text — pode dividir em blocos menores; não resumir; preservar os breadcrumbs.*

Ao conectar um serviço, o usuário concede ao Claude permissão para acessar e, potencialmente,
modificar dados nesse serviço, com as permissões da própria conta: o Claude herda o que a conta pode
fazer. Por isso, cada ferramenta de um conector pode receber uma permissão própria, no caminho
`Claude > Personalizar > Conectores > [conector] > Permissões` (ou `Claude > Plugins > [conector] >
Permissões`): **Sempre permitir**, **Sempre perguntar** (nome que substituiu "Precisa de aprovação" e
que ainda está em implantação gradual) ou **Bloqueado**.

> *» IA: Text — verbatim.*

No Cowork e na nova experiência que reúne chat e Cowork, há ainda um modo de aprovação, escolhido na
caixa de mensagem: Manual, Auto ou Skip. A tabela oficial mostra como modo e permissão se combinam.

> *» IA: Table — verbatim; não traduzir "Manual", "Auto" nem "Skip".*

| Permissão da ferramenta | Manual | Auto | Skip |
|---|---|---|---|
| Sempre permitir | Aprovado | Roda sem perguntar (salvo ferramenta marcada como destrutiva) | Aprovado |
| Precisa de aprovação | Pede permissão | Roda, salvo se a checagem automática marcar risco | Aprovado |
| Sempre perguntar | Pede | Pede | Pede |
| Bloqueado | Negado | Negado | Negado |

> *» IA: Text — verbatim.*

Duas ressalvas oficiais delimitam essa proteção. A primeira: "Sempre perguntar" vale apenas para a
ferramenta escolhida, e o Claude pode obter a mesma informação por outra ferramenta, do mesmo
conector ou de outro, sem perguntar. A segunda: a checagem automática do modo Auto pode deixar passar
ações arriscadas; para trabalho com consequências reais — dinheiro, mensagens enviadas em nome do
usuário, arquivos importantes —, a Anthropic recomenda acompanhar de perto ou voltar ao modo Manual.

> *» IA: Text — verbatim.*

Combinar conectores aumenta o risco de um modo específico. O pesquisador Simon Willison chamou de
"trifeta letal" a reunião de três condições: acesso a dados privados, exposição a conteúdo não
confiável e capacidade de comunicação externa. Um conector de e-mail, sozinho, pode reunir as três.
O conteúdo não confiável é o veículo da **injeção de prompt**: instruções maliciosas embutidas em
conteúdo externo — um arquivo, um e-mail, uma página — que o Claude lê durante uma tarefa legítima.
A própria central de ajuda alerta que um arquivo vindo de um aplicativo pode conter texto escrito
para enganar o Claude.

> *» IA: Text — verbatim.*

Quanto aos dados, a Anthropic declara que não treina modelos com dados dos conectores de Gmail,
Drive e Agenda, e que o aplicativo conectado não vê as demais conversas. Servidores locais, porém,
rodam com as permissões da conta do usuário no computador e podem fazer qualquer operação de arquivo
que ele faria. Em termos de LGPD, adota-se no curso a regra do menor dado necessário: dados públicos
e pasta de teste. A análise aprofundada de ameaças fica para Segurança em MCP, o curso seguinte da
trilha.

### Exercício Prático

> *» IA: Process — enunciado verbatim; gabarito em Statement.*

**Permissão por risco (6 min)**

Escolher a permissão de cada ferramenta: (1) buscar na documentação pública; (2) gravar arquivo na
pasta de teste; (3) enviar e-mail; (4) excluir evento da agenda.

> *» IA: Statement — gabarito verbatim.*

**Gabarito:** (1) Sempre permitir; (2) Sempre perguntar; (3) Sempre perguntar; (4) Bloqueado ou
Sempre perguntar. Fundamentação: o risco cresce da leitura de conteúdo público para a escrita, o
envio e a exclusão; ação irreversível não deve rodar sem aprovação.

### Mão na massa

> *» IA: Statement — prompt verbatim; manter as aspas triplas.*

"""
Liste as ferramentas dos conectores ligados nesta conversa. Para cada uma, classifique: só lê, cria
ou altera, envia para fora, exclui. Depois indique quais combinações de conectores reúnem dados
privados, conteúdo de terceiros e comunicação externa ao mesmo tempo. Não execute nenhuma ferramenta.
"""

> *» IA: ▲▲▲ FIM DA LIÇÃO — "Módulo 2" — encerre esta lição aqui; o que vier a seguir é outra lição. ▲▲▲*

---

# Módulo 3 — Ligar as Peças

> *» IA: ▼▼▼ INÍCIO DA LIÇÃO — "Módulo 3" — todo o conteúdo até o ▲▲▲ FIM correspondente é UMA única lição no Rise; não dividir nem fundir, mesmo que haja títulos dentro de exemplos de código. ▼▼▼*

> *» IA: Statement — nota de encadeamento; verbatim.*

> Pressupõe as regras de permissão do Módulo 2; o foco passa às três formas de ligar uma peça ao Claude e às falhas mais comuns de cada uma.

### Objetivos de Aprendizagem

> *» IA: List — verbatim, sem acréscimos.*

Ao final deste módulo, o participante deverá ser capaz de:

1. Descrever o caminho para ligar um conector do diretório.
2. Descrever o caminho e os requisitos de um conector personalizado.
3. Interpretar uma entrada do `claude_desktop_config.json`.
4. Diagnosticar as falhas documentadas de cada forma de ligação.

### Texto Descritivo

> *» IA: Text — pode dividir em blocos menores; não resumir; preservar os breadcrumbs.*

A primeira forma é o diretório. Numa conversa, segue-se `Claude > "+" > Conectores > Gerenciar
conectores` e o botão `"+"` ao lado de Conectores; pela página de configurações, `Claude >
Personalizar > Conectores` (ou `Claude > Plugins`). Escolhido o conector, revisam-se a descrição e os
recursos de leitura e escrita, clica-se em `Conectar` e conclui-se a autenticação no serviço.

> *» IA: Text — verbatim; preservar os breadcrumbs.*

A segunda forma é o conector personalizado: `Claude > Personalizar > Conectores > "+ Adicionar" >
Adicionar conector personalizado` (ou o mesmo caminho a partir de `Plugins`). Digita-se a URL do
servidor exatamente como o provedor a documenta, incluindo o caminho (por exemplo,
`https://example.com/mcp`), confere-se o nome sugerido e o método de login — OAuth, Chave de API ou
Sem login — e clica-se em `Adicionar`. Cumpre registrar que a central de ajuda descreve uma segunda
forma desse diálogo (`Adicionar > Personalizado > Web`), com rótulos diferentes; ambas levam ao
mesmo resultado. O ponto decisivo é a rede: o conector personalizado é acessado a partir da nuvem da
Anthropic, não do computador do usuário, e somente pela porta 443. Um servidor em localhost, atrás
de VPN ou em outra porta não funciona por esse caminho.

> *» IA: Text — verbatim; preservar os breadcrumbs; manter o bloco de código sem alteração.*

A terceira forma é o servidor local configurado à mão, que usa a rede local e é, por isso, o caminho
para o que roda no próprio computador. Abre-se `Claude > Settings… > Developer > Edit Config` pelo
menu do sistema (não pelas configurações dentro da janela; em algumas versões o caminho aparece como
`Configurações > Desenvolvedor`), edita-se o arquivo `claude_desktop_config.json`, fecha-se o
aplicativo por completo e abre-se de novo. A entrada abaixo, do guia oficial do MCP, dá ao servidor
Filesystem acesso a uma única pasta; o argumento final é a lista de pastas permitidas, e a versão
fica fixada, como recomenda a documentação.

> *» IA: Statement — bloco verbatim; manter as aspas triplas; não alterar barras nem aspas.*

"""
{
  "mcpServers": {
    "filesystem": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-filesystem@2.4.1", "C:\\Users\\SEU_USUARIO\\Documents\\curso-mcp"]
    }
  }
}
"""

> *» IA: Text — verbatim.*

O arquivo fica em `%APPDATA%\Claude\claude_desktop_config.json` no Windows e em
`~/Library/Application Support/Claude/claude_desktop_config.json` no macOS. Em lugar dele, a
extensão de desktop oferece instalação com um clique e já inclui um ambiente Node.js; o arquivo
manual, porém, é o que o profissional técnico precisa saber ler, porque também é a base do Claude
Code. Segredos de extensões marcados como sensíveis são guardados no cofre do sistema operacional.

> *» IA: Table — verbatim; título "Os erros que mais aparecem".*

**Os erros que mais aparecem**

| Sintoma | Causa | Saída |
|---|---|---|
| Conector personalizado com `http://localhost:8000` não conecta | O acesso parte da nuvem da Anthropic | Extensão de desktop ou `claude_desktop_config.json` |
| URL com `:8443` recusada | Só a porta 443 é aceita | Publicar na porta padrão |
| "Você já tem um conector com esta URL" | A URL já foi adicionada | Usar o conector existente |
| É preciso mudar a URL | Não há edição de conector personalizado | Remover e adicionar de novo |
| Servidor local não aparece | JSON inválido, caminho relativo ou aplicativo não encerrado | Validar o JSON, usar caminhos absolutos, sair do aplicativo e ler os logs |

> *» IA: Statement — preservar o emoji.*

> 💡 Logs do Claude Desktop: `mcp.log` registra as conexões e `mcp-server-NOME.log`, os erros de cada servidor. No macOS ficam em `~/Library/Logs/Claude`. No Windows, a ajuda da Anthropic indica `%LOCALAPPDATA%\Claude\logs` e o guia do MCP, `%APPDATA%\Claude\logs`; recomenda-se verificar as duas pastas.

### Exercício Prático

> *» IA: Knowledge Check — três afirmações de verdadeiro ou falso; feedback com o gabarito.*

**Verdadeiro ou falso (6 min)**

1. "Meu servidor em `http://localhost:8000` funciona como conector personalizado porque o Claude
   Desktop roda no meu computador."
2. "Para trocar a URL de um conector personalizado, removo o conector e o adiciono de novo."
3. "Depois de editar o `claude_desktop_config.json`, basta fechar a janela do Claude."

> *» IA: Statement — gabarito verbatim.*

**Gabarito:** 1 — Falso (o acesso parte da nuvem da Anthropic); 2 — Verdadeiro; 3 — Falso (é preciso
encerrar o aplicativo por completo).

### Mão na massa

> *» IA: Statement — prompt verbatim; manter as aspas triplas.*

"""
Este é o meu claude_desktop_config.json: [cole o conteúdo, sem chaves ou senhas]. Verifique se o
JSON é válido, se os caminhos são absolutos e se cada servidor tem versão fixada. Aponte cada problema
e a linha em que ele está, sem reescrever o arquivo inteiro.
"""

> *» IA: ▲▲▲ FIM DA LIÇÃO — "Módulo 3" — encerre esta lição aqui; o que vier a seguir é outra lição. ▲▲▲*

---

# Módulo 4 — Combinar Conectores numa Tarefa

> *» IA: ▼▼▼ INÍCIO DA LIÇÃO — "Módulo 4" — todo o conteúdo até o ▲▲▲ FIM correspondente é UMA única lição no Rise; não dividir nem fundir, mesmo que haja títulos dentro de exemplos de código. ▼▼▼*

> *» IA: Statement — nota de encadeamento; verbatim.*

> Pressupõe as peças ligadas no Módulo 3; o foco passa a usá-las juntas numa única tarefa, com controle de carga e conferência.

### Objetivos de Aprendizagem

> *» IA: List — verbatim, sem acréscimos.*

Ao final deste módulo, o participante deverá ser capaz de:

1. Explicar como o Claude escolhe entre ferramentas de vários conectores.
2. Escolher o modo de Acesso às ferramentas adequado ao número de conectores.
3. Redigir um pedido de várias etapas segundo o método de cinco passos.
4. Conferir quais ferramentas foram usadas e se o resultado corresponde à fonte.

### Texto Descritivo

> *» IA: Text — pode dividir em blocos menores; não resumir; preservar os breadcrumbs.*

Com vários conectores ativos, o Claude decide sozinho quais ferramentas usar, "quando relevante"
para o pedido. Se mais de um aplicativo puder atender, a central de ajuda informa que o Claude
mostra as opções e deixa o usuário escolher, sem usar um em detrimento do outro e sem posicionamento
pago. Nomear o conector no pedido ("use a documentação da Microsoft, não a busca na web") elimina a
ambiguidade.

> *» IA: Text — verbatim; preservar os breadcrumbs.*

Cada conector ocupa espaço na conversa: as descrições das ferramentas consomem parte da janela de
contexto, a memória de trabalho do modelo. Para controlar essa carga, o caminho `Claude > "+" >
Conectores > Acesso às ferramentas` oferece três modos, válidos apenas para a conversa em curso:
**Automático** (padrão; o Claude decide o que carregar), **Sempre disponível** (tudo carregado no
início; mais espaço ocupado) e **Sob demanda** (o Claude primeiro procura o conector certo; uma
etapa a mais). Equivale, no Claude Code, à busca de ferramentas, que carrega só nomes no início e
as definições quando necessárias.

> *» IA: Table — verbatim.*

| Situação (tabela oficial) | Modo recomendado |
|---|---|
| Menos de 10 conectores usados sempre | Sempre disponível |
| 10 a 30 ferramentas | Automático |
| Mais de 30 ferramentas | Sob demanda ou Automático |
| Um conector que precisa funcionar sempre | Sempre disponível |
| Conversas atingindo o limite | Sob demanda |

> *» IA: Process — cinco passos verbatim; título "Método de cinco passos".*

**Método de cinco passos para uma tarefa com vários conectores**

1. Pedir o plano e a lista de ferramentas antes de qualquer ação.
2. Nomear o conector quando houver mais de um que sirva.
3. Aprovar cada escrita, envio ou exclusão, uma a uma.
4. Pedir, ao final, a lista das ferramentas usadas, na ordem.
5. Conferir na fonte: citações, links e o arquivo ou registro gerado.

> *» IA: Text — verbatim.*

Há limites técnicos que o usuário percebe. No claude.ai e no Claude Desktop, o resultado de uma
ferramenta pode ter até cerca de 150.000 caracteres e cada chamada tem 240 segundos; no Claude Code,
o limite padrão é de 25.000 tokens por resultado. Cumpre registrar também que a Pesquisa (Research)
pode invocar ferramentas dos conectores automaticamente, sem aprovação adicional, e não usa
servidores MCP locais; por isso, a central de ajuda recomenda desativar ferramentas de escrita antes
de uma Pesquisa com conectores personalizados.

### Discussão Orientada

> *» IA: Statement — cenário e resposta esperada verbatim.*

Um analista pede, numa única mensagem: "Leia minha caixa de entrada, pesquise na web o que os
fornecedores publicaram e responda a cada um." Quais condições da trifeta letal estão presentes? Que
passos do método faltam? **Resposta esperada:** as três condições (e-mails privados, páginas de
terceiros, envio de respostas); faltam o plano prévio (passo 1) e a aprovação de cada envio (passo
3).

### Exercício Prático

> *» IA: Knowledge Check — quatro situações; feedback com o gabarito.*

**Escolha do modo de Acesso às ferramentas (6 min)**

Indicar o modo para: (1) quatro conectores usados em toda conversa; (2) 35 ferramentas ativas; (3)
conversas que atingem o limite; (4) um conector que não pode deixar de carregar.

> *» IA: Statement — gabarito verbatim.*

**Gabarito:** (1) Sempre disponível; (2) Sob demanda ou Automático; (3) Sob demanda; (4) Sempre
disponível.

### Mão na massa

> *» IA: Statement — prompt verbatim; manter as aspas triplas.*

"""
Antes de fazer qualquer coisa, me mostre o plano: quais conectores e ferramentas vai usar, em que
ordem e qual passo grava ou envia algo. Tarefa: [descreva a tarefa]. Use [nome do conector] para
[parte da tarefa]. Peça minha aprovação antes de cada gravação. No final, liste as ferramentas usadas,
na ordem, com as fontes consultadas.
"""

> *» IA: ▲▲▲ FIM DA LIÇÃO — "Módulo 4" — encerre esta lição aqui; o que vier a seguir é outra lição. ▲▲▲*

---

# Módulo 5 — Tornar o Fluxo Repetível

> *» IA: ▼▼▼ INÍCIO DA LIÇÃO — "Módulo 5" — todo o conteúdo até o ▲▲▲ FIM correspondente é UMA única lição no Rise; não dividir nem fundir, mesmo que haja títulos dentro de exemplos de código. ▼▼▼*

> *» IA: Statement — nota de encadeamento; verbatim.*

> Pressupõe um fluxo executado com o método do Módulo 4; o foco passa a repeti-lo sem refazer a configuração, sozinho ou em equipe.

### Objetivos de Aprendizagem

> *» IA: List — verbatim, sem acréscimos.*

Ao final deste módulo, o participante deverá ser capaz de:

1. Associar Projeto, tarefa agendada, plugin e `.mcp.json` à necessidade que cada um atende.
2. Descrever os escopos de servidor do Claude Code e o papel do `.mcp.json`.
3. Interpretar os estados exibidos por `claude mcp list`.
4. Decidir entre Claude com conectores e uma plataforma de automação como n8n ou Zapier.

### Texto Descritivo

> *» IA: Text — pode dividir em blocos menores; não resumir; preservar os breadcrumbs.*

Um fluxo útil costuma ser repetido. O Claude oferece quatro formas de repetição, cada uma para uma
necessidade. O **Projeto** guarda instruções e conhecimento usados em várias conversas e existe em
todos os planos (até cinco no Free). A **tarefa agendada**, nos planos pagos, executa um prompt numa
frequência — por hora, diariamente, semanalmente, em dias úteis ou manualmente — e é criada em
`Claude > Agendado > Nova tarefa` ou descrevendo a tarefa e a frequência na nova experiência. O
**plugin** instala de uma vez conectores e skills. O **`.mcp.json`** compartilha servidores com uma
equipe de desenvolvimento pelo Claude Code.

> *» IA: Table — verbatim.*

| Necessidade | Recurso |
|---|---|
| Mesmo contexto em várias conversas | Projeto |
| Repetir toda segunda-feira às 9h | Tarefa agendada (planos pagos) |
| Instalar conectores e skills de uma vez | Plugin |
| Mesmos servidores para toda a equipe de desenvolvimento | `.mcp.json` no escopo de projeto do Claude Code |

> *» IA: Statement — preservar o emoji.*

> ⚠️ Tarefas agendadas rodam remotamente, mesmo com o computador em repouso. Se a tarefa usar uma pasta local, a opção "Exigir este computador" é ativada e a execução depende do Claude Desktop aberto nessa máquina.

> *» IA: Text — verbatim; manter os comandos sem alteração.*

No Claude Code, um servidor remoto é registrado com `claude mcp add --transport http <nome> <url>`.
O escopo define quem o vê: **local** (padrão; só o usuário, naquele projeto), **projeto** (arquivo
`.mcp.json` na raiz, versionado no Git e compartilhado com a equipe) e **usuário** (todos os projetos
do usuário). Por segurança, o Claude Code pede aprovação antes de usar servidores do `.mcp.json` de
um projeto. O estado aparece em `claude mcp list` e no comando `/mcp` dentro da sessão: `✔
Connected`, `! Needs authentication`, `✘ Failed to connect` ou `⏸ Pending approval`. Conectores do
claude.ai aparecem sozinhos no Claude Code quando o login é feito com a conta claude.ai; a importação
de servidores do Claude Desktop (`claude mcp add-from-claude-desktop`) funciona apenas no macOS e no
WSL.

> *» IA: Text — verbatim.*

Nem todo fluxo repetível deve ficar no Claude. Como critério, recomenda-se: tarefa com conversa e
julgamento no meio → Claude com conectores; fluxo fixo, de alto volume e sem julgamento → n8n ou
Zapier; tarefa recorrente que ainda exige julgamento → tarefa agendada no Claude. Em planos Team e
Enterprise, cumpre lembrar, o administrador habilita conectores para a organização, pode restringir
ferramentas — restrição que o usuário não sobrepõe — e mantém listas de extensões de desktop
permitidas.

### Exercício Prático

> *» IA: Knowledge Check — associação de quatro pares; feedback com o gabarito.*

**Associação (6 min)**

Associar Projeto, tarefa agendada, plugin e `.mcp.json` a: (a) "quero que a equipe de dev tenha os
mesmos servidores"; (b) "quero repetir toda segunda"; (c) "quero o mesmo contexto em várias
conversas"; (d) "quero instalar conectores e skills de uma vez".

> *» IA: Statement — gabarito verbatim.*

**Gabarito:** (a) `.mcp.json`; (b) tarefa agendada; (c) Projeto; (d) plugin.

### Mão na massa

> *» IA: Statement — prompt verbatim; manter as aspas triplas.*

"""
Quero repetir este fluxo: [descreva o fluxo e os conectores]. Meu plano é [plano] e trabalho [sozinho
/ em equipe de desenvolvimento]. Recomende a forma de repetição (Projeto, tarefa agendada, plugin ou
.mcp.json no Claude Code), explique por que e liste o que preciso configurar, sem executar nada.
"""

> *» IA: ▲▲▲ FIM DA LIÇÃO — "Módulo 5" — encerre esta lição aqui; o que vier a seguir é outra lição. ▲▲▲*

---

# Módulo 6 — Síntese e Aplicação Integrada

> *» IA: ▼▼▼ INÍCIO DA LIÇÃO — "Módulo 6" — todo o conteúdo até o ▲▲▲ FIM correspondente é UMA única lição no Rise; não dividir nem fundir, mesmo que haja títulos dentro de exemplos de código. ▼▼▼*

> *» IA: Statement — nota de encadeamento; verbatim.*

> Pressupõe os Módulos 0 a 5; o foco passa a reunir todas as decisões na ficha de um fluxo completo.

### Objetivos de Aprendizagem

> *» IA: List — verbatim, sem acréscimos.*

Ao final deste módulo, o participante deverá ser capaz de:

1. Selecionar três conectores de tipos diferentes para um fluxo real.
2. Justificar a forma de ligar, o Acesso às ferramentas e as permissões de cada peça.
3. Redigir o prompt do fluxo com plano prévio e conferência.
4. Escolher a forma de repetição compatível com o plano.

### Texto Descritivo

> *» IA: Text — pode dividir em blocos menores; não resumir.*

O curso percorreu as decisões que um fluxo com vários conectores exige, na ordem em que aparecem:
o que o plano permite (Módulo 0), que tipo de peça usar (Módulo 1), que permissão dar a cada
ferramenta (Módulo 2), como ligar cada peça e o que fazer quando falha (Módulo 3), como pedir e
conferir a tarefa (Módulo 4) e como repeti-la (Módulo 5). Cada decisão depende da anterior: a
permissão de uma ferramenta, por exemplo, só pode ser definida depois de se saber se ela lê, grava
ou envia.

> *» IA: Text — verbatim.*

Retoma-se aqui o princípio plantado no Módulo 2: combinar conectores soma capacidades e também soma
riscos. Um fluxo bem desenhado usa o menor número de peças necessárias, dá a cada ferramenta de
escrita uma aprovação explícita e termina com uma conferência na fonte. A ficha a seguir torna essas
decisões visíveis antes da execução, o que permite revisá-las, compartilhá-las e repeti-las.

### Exercício Prático

> *» IA: Process — atividade integradora verbatim; critérios em Checklist.*

**Atividade integradora — ficha de fluxo (8 min + 4 min de autoavaliação)**

Preencher uma ficha para um fluxo do próprio trabalho ou, na falta dele, para o exemplo do curso:
planilha CSV de vendas numa pasta local + população do IBGE por um conector personalizado +
documentação da Microsoft Learn. A ficha contém: (1) peças e tipo de cada uma; (2) forma de ligar;
(3) modo de Acesso às ferramentas; (4) permissão de cada ferramenta de escrita ou envio; (5) prompt
com plano prévio e lista final de ferramentas; (6) forma de repetição.

> *» IA: Checklist — critérios verbatim.*

| Critério de avaliação | Atendido? |
|---|---|
| Três conectores de tipos diferentes (arquivo local, web, serviço) | |
| Forma de ligar correta para cada um (nenhum servidor em localhost como conector personalizado) | |
| Modo de Acesso às ferramentas justificado pela tabela oficial | |
| Toda ferramenta de escrita, envio ou exclusão com aprovação | |
| Prompt pede o plano antes e a lista de ferramentas depois | |
| Forma de repetição compatível com o plano da conta | |

### Mão na massa

> *» IA: Statement — prompt verbatim; manter as aspas triplas.*

"""
Revise esta ficha de fluxo: [cole a ficha]. Para cada um dos seis itens, diga se está completo e
coerente com as regras do Claude (tipo de conector, rede do conector personalizado, Acesso às
ferramentas, permissões, método de pedido e forma de repetição). Aponte o que falta, sem reescrever a
ficha.
"""

> *» IA: ▲▲▲ FIM DA LIÇÃO — "Módulo 6" — encerre esta lição aqui; o que vier a seguir é outra lição. ▲▲▲*

---

# Encerramento

> *» IA: Text — verbatim.*

Cumpriu-se a finalidade de capacitar o participante a combinar, no Claude, conectores de arquivos,
web e serviços numa mesma tarefa, com permissões adequadas, conferência na fonte e uma forma definida
de repetição. Recomenda-se praticar com regularidade em ambiente de teste e revisar periodicamente os
conectores ligados, desconectando os que deixaram de ser usados, uma vez que a interface e os
recursos mudam em intervalos de semanas.

> *» IA: Text — verbatim.*

Como aprofundamento, recomenda-se o curso MCP com Claude - Hands On, que executa o fluxo do exemplo
com uma pasta local, a documentação da Microsoft e o IBGE; em seguida, Segurança em MCP - Essentials,
próximo da trilha, que trata das ameaças em profundidade; e, para fluxos com vários agentes,
Multiagentes - Essentials. A documentação oficial do Claude Code e o guia "Connect to local MCP
servers", de modelcontextprotocol.io, são as referências técnicas para consulta.

> *» IA: Statement — verbatim.*

> **Síntese:** combinar conectores é decidir, peça por peça, o que o assistente pode ler, o que pode gravar e quem aprova — e conferir na fonte antes de confiar no resultado.
