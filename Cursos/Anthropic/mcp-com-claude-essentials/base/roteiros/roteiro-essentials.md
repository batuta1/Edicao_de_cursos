# MCP com Claude — Roteiro Final (Essentials)

**Público-Alvo:** desenvolvedores e equipes de TI (T6 — Construindo com MCP, posição 4 de 6; TE5 —
Integração, MCP e automação de TI, posição 3).

**Objetivo Geral:** capacitar o participante a combinar, no Claude, conectores de tipos diferentes —
arquivos locais, web e serviços — numa mesma tarefa de várias etapas, com permissões adequadas,
conferência do resultado e forma de repetir o fluxo.

**Pré-requisitos:** MCP - Essentials e MCP - Hands On; Claude Code no VSCode - Hands On; Construindo
Servidores MCP - Hands On. Leitura de arquivos de configuração JSON.

## Estrutura do Curso

- **Nível 0 — Preparação:** Módulo 0.
- **Nível 1 — Fundamentos:** Módulos 1 (o mapa das peças) e 2 (segurança antes de combinar).
- **Nível 2 — Montagem e uso:** Módulos 3 (ligar as peças) e 4 (combinar conectores numa tarefa).
- **Nível 3 — Repetição:** Módulo 5 (fluxos repetíveis, Claude Code e equipe).
- **Síntese:** Módulo 6.

Carga horária: 129 minutos (ver `carga-horaria/carga-horaria-essentials.md`).

> Nota sobre a interface: em 30/11/2026, `Personalizar` passou a se chamar `Plugins` na barra lateral
> (Free, Pro, Max e Ultra; Team e Enterprise em implantação gradual). Todo caminho do curso traz as
> duas formas. Nenhum menu foi visto na tela durante a produção: os rótulos vêm da central de ajuda.

---

## Módulo 0 — Preparação e Verificação Inicial

### Plano, superfícies e ambiente de teste

- **📸 Sugestão de Prints:** barra lateral do claude.ai com o item `Plugins` (ou `Personalizar`)
  destacado; menu `"+"` aberto numa conversa, com `Conectores` em destaque.

| Recurso (08/12/2026) | Free | Pro / Max / Ultra | Team / Enterprise |
|---|---|---|---|
| Conectores do diretório e extensões de desktop | Sim | Sim | Sim (o administrador habilita) |
| Conector personalizado | 1 | Sim | Proprietários (Team); função com "Gerenciar Bibliotecas" (Enterprise) |
| Busca na web | Sim | Sim | Sim |
| Pesquisa (Research), Claude Code, tarefas agendadas | Não | Sim | Sim |

Superfícies: conectores remotos funcionam na web, no celular, no Claude Desktop, no Cowork e no
Claude Code; extensões de desktop e servidores locais, só no Claude Desktop e no Claude Code.
Instalação mínima: Claude Desktop (Windows, macOS ou Linux) e Node.js 24 ou superior para o servidor
Filesystem de referência. Recomenda-se uma pasta de teste (`Documentos/curso-mcp`) e nenhum dado
pessoal de clientes nos exercícios.

### Pílula Hands-on (6 min)

Localizar `Plugins` (ou `Personalizar`) e `"+" > Conectores`; anotar o plano e quantos conectores
personalizados ele permite. Critério: os dois caminhos encontrados; plano e limite anotados.

## Descrição

- **Objetivos da Aula:** situar requisitos de plano, superfícies e o ambiente de teste.
- **Habilidades Esperadas:** dizer sozinho, para o próprio plano, quais partes do curso pode fazer e
  qual rota seguir.

---

## Módulo 1 — O Mapa das Peças

### Conector remoto, extensão de desktop, personalizado, plugin e skill

- **📸 Sugestão de Prints:** página `Plugins` com os filtros de skills e conectores e os rótulos
  Verificado e Comunidade visíveis.

| Peça | O que é | Onde funciona |
|---|---|---|
| Conector remoto (diretório) | Servidor MCP na internet, revisado e listado pela Anthropic | Todas as superfícies |
| Conector personalizado | Servidor MCP remoto adicionado pela URL; sem revisão da Anthropic | Todas as superfícies; acesso a partir da nuvem da Anthropic |
| Extensão de desktop (`.mcpb`, antes `.dxt`) | Servidor MCP local empacotado, instalado com um clique | Claude Desktop e Claude Code |
| Servidor local à mão | Entrada no `claude_desktop_config.json` | Claude Desktop (e Claude Code, por importação ou `claude mcp add`) |
| Plugin | Pacote com skills, conectores, comandos e agentes | Conforme o servidor que traz |
| Skill | Instruções que o Claude carrega quando a tarefa pede | Onde o plugin estiver |

Guia rápido oficial: serviço na nuvem → conector remoto; arquivos locais, banco em localhost, app sem
nuvem → extensão de desktop. Rótulos: Verificado (testado pela Anthropic; "não é uma auditoria de
segurança"), Comunidade (triagem automática), Personalizado (sem revisão). Linha do tempo: MCP em
novembro de 2024; Integrations em maio de 2025; extensões de desktop em junho de 2025; diretório em
julho de 2025; `.mcpb` no projeto MCP em novembro de 2025; página `Plugins` em 30/11/2026.

### Pílula Hands-on (6 min)

Classificar oito itens em conector remoto ou extensão de desktop: Notion; pasta Documentos; banco em
localhost; GitHub; servidor próprio com URL pública; servidor próprio que roda no notebook; Slack;
app de desktop sem nuvem. Gabarito: remotos — Notion, GitHub, servidor com URL pública, Slack;
extensão — pasta Documentos, banco em localhost, servidor no notebook, app sem nuvem.

## Descrição

- **Objetivos da Aula:** nomear cada peça e onde ela funciona.
- **Habilidades Esperadas:** escolher sozinho o tipo de conexão para uma ferramenta nova.

---

## Módulo 2 — Segurança antes de Combinar

### Permissões, modos de aprovação e injeção de prompt

- **📸 Sugestão de Prints:** página de um conector, aba Permissões, com as opções Sempre permitir,
  Sempre perguntar e Bloqueado numa ferramenta de envio.

O Claude herda as permissões da conta no serviço conectado. Cada ferramenta de um conector pode
ficar em **Sempre permitir**, **Sempre perguntar** (antes "Precisa de aprovação"; em implantação
gradual) ou **Bloqueado**. No Cowork e na nova experiência, o modo de aprovação muda o que roda sem
perguntar:

| Permissão da ferramenta | Manual | Auto | Skip |
|---|---|---|---|
| Sempre permitir | Aprovado | Roda (salvo ferramenta marcada como destrutiva) | Aprovado |
| Precisa de aprovação | Pede permissão | Roda, salvo se a checagem automática marcar risco | Aprovado |
| Sempre perguntar | Pede | Pede | Pede |
| Bloqueado | Negado | Negado | Negado |

Três ideias sustentam o módulo: (1) "Sempre perguntar" vale só para aquela ferramenta — outra
ferramenta pode obter a mesma informação; (2) combinar conectores pode reunir a trifeta letal —
dados privados, conteúdo não confiável e comunicação externa; (3) um arquivo, e-mail ou página pode
trazer instruções escritas para enganar o Claude (injeção de prompt). Servidor local roda com as
permissões da conta do usuário. Dados de conectores do Google Workspace não treinam modelos. LGPD:
menor dado necessário — dados públicos e pastas de teste.

### Pílula Hands-on (6 min)

Para quatro ferramentas, escolher a permissão: ler documentação pública; gravar arquivo na pasta de
teste; enviar e-mail; excluir evento. Gabarito: Sempre permitir; Sempre perguntar (ou aprovação a
cada uso); Sempre perguntar; Bloqueado ou Sempre perguntar. Fundamentação: risco cresce com escrita,
envio e exclusão.

## Descrição

- **Objetivos da Aula:** apresentar permissões, modos e riscos antes de ligar qualquer peça.
- **Habilidades Esperadas:** definir sozinho a permissão de cada ferramenta pelo risco da ação.

---

## Módulo 3 — Ligar as Peças

### Diretório, conector personalizado e servidor local

- **📸 Sugestão de Prints:** diálogo "Adicionar conector personalizado" com o campo de URL
  preenchido e a opção "Sem login"; aba Developer do Claude Desktop com o botão "Edit Config".

1. **Diretório:** `"+" > Conectores > Gerenciar conectores > "+"`, ou `Personalizar > Conectores`
   (`Plugins`) > conector > `Conectar` > autenticação > permissões.
2. **Personalizado:** `Personalizar > Conectores` (`Plugins`) `> "+ Adicionar" > Adicionar conector
   personalizado` > URL exatamente como o provedor documenta > `Continuar` > método de login (OAuth,
   Chave de API ou Sem login) > `Adicionar`. Há uma segunda forma do diálogo (`Adicionar >
   Personalizado > Web`), com rótulos diferentes.
3. **Servidor local:** menu do sistema `Claude > Settings… > Developer > Edit Config` (ou
   `Configurações > Desenvolvedor`, conforme a versão) > editar `claude_desktop_config.json` >
   fechar o app por completo > reabrir > conferir em `"+" > Conectores`.

### Exemplo aplicado: os erros que mais aparecem

| Sintoma | Causa | Saída |
|---|---|---|
| Personalizado com `http://localhost:8000` não conecta | O acesso vem da nuvem da Anthropic | Extensão de desktop ou `claude_desktop_config.json` |
| URL com `:8443` recusada | Só porta 443 | Publicar na porta padrão |
| "Você já tem um conector com esta URL" | Já adicionado | Usar o existente |
| Precisa mudar a URL | Não há edição | Remover e adicionar de novo |
| Servidor local não aparece | JSON inválido, caminho relativo, app não fechado | Validar o JSON, caminhos absolutos, sair do app; ler `mcp.log` e `mcp-server-NOME.log` |

> Solução de problemas: a pasta de logs no Windows aparece como `%LOCALAPPDATA%\Claude\logs` na ajuda
> da Anthropic e `%APPDATA%\Claude\logs` no guia do MCP; conferir as duas. macOS:
> `~/Library/Logs/Claude`.

### Pílula Hands-on (6 min)

Verdadeiro ou falso: (a) "Meu servidor em localhost funciona como conector personalizado porque o
Desktop roda no meu computador." (b) "Para trocar a URL de um conector personalizado, removo e
adiciono de novo." (c) "Depois de editar o JSON, basta fechar a janela." Gabarito: F, V, F.

## Descrição

- **Objetivos da Aula:** mostrar as três formas de ligar uma peça e os erros oficiais.
- **Habilidades Esperadas:** ligar sozinho um conector de cada tipo e diagnosticar a falha mais
  comum de cada um.

---

## Módulo 4 — Combinar Conectores numa Tarefa

### Como o Claude escolhe e como pedir

- **📸 Sugestão de Prints:** menu `"+" > Conectores > Acesso às ferramentas` aberto, com Automático,
  Sempre disponível e Sob demanda.

O Claude usa os conectores ativos "quando relevante"; se dois servem, mostra as opções e deixa
escolher. Cada conector ocupa espaço na conversa; por isso existe o **Acesso às ferramentas**:

| Situação (tabela oficial) | Modo |
|---|---|
| Menos de 10 conectores usados sempre | Sempre disponível |
| 10 a 30 ferramentas | Automático |
| Mais de 30 ferramentas | Sob demanda ou Automático |
| Um conector que precisa funcionar sempre | Sempre disponível |
| Conversas atingindo o limite | Sob demanda |

Método de cinco passos para um pedido com várias etapas: (1) pedir o plano e as ferramentas antes de
agir; (2) nomear o conector quando houver dois que servem; (3) aprovar cada escrita; (4) pedir a
lista das ferramentas usadas, na ordem; (5) conferir na fonte (citações, arquivo gravado). Limites:
resultado de ferramenta até cerca de 150.000 caracteres e 240 segundos por chamada no claude.ai e no
Desktop. A Pesquisa (Research) chama conectores sem aprovação adicional e não usa servidores locais.

### Discussão orientada

Um analista pede, de uma vez: "leia minha caixa de entrada, pesquise na web e responda aos
fornecedores". Quais das três condições da trifeta estão presentes? Que passo do método falta?
Resposta esperada: as três; faltam plano prévio e aprovação do envio.

### Pílula Hands-on (6 min)

Escolher o modo de Acesso às ferramentas: 4 conectores usados sempre; 35 ferramentas; conversa
batendo no limite; um conector que não pode falhar. Gabarito: Sempre disponível; Sob demanda ou
Automático; Sob demanda; Sempre disponível.

## Descrição

- **Objetivos da Aula:** ensinar a escolha entre conectores, o controle de carga e o método de
  pedido.
- **Habilidades Esperadas:** escrever sozinho um pedido de várias etapas com plano, aprovação e
  conferência.

---

## Módulo 5 — Tornar o Fluxo Repetível

### Projeto, tarefa agendada, plugin e `.mcp.json`

- **📸 Sugestão de Prints:** terminal com `claude mcp list` mostrando `✔ Connected`; arquivo
  `.mcp.json` aberto no editor.

| Necessidade | Recurso |
|---|---|
| Mesmo contexto em várias conversas | Projeto (Free: até 5) |
| Repetir toda segunda às 9h | Tarefa agendada (Pro+; roda remotamente; pasta local exige "Exigir este computador") |
| Instalar conectores e skills de uma vez | Plugin |
| Mesmos servidores para toda a equipe de dev | `.mcp.json` no escopo de projeto do Claude Code |

Claude Code: `claude mcp add --transport http <nome> <url>`; escopos local (padrão), projeto
(`.mcp.json`, versionado; pede aprovação antes do primeiro uso) e usuário; `claude mcp list` e `/mcp`
mostram o estado (`✔ Connected`, `! Needs authentication`, `✘ Failed to connect`, `⏸ Pending
approval`); conectores do claude.ai aparecem sozinhos quando o login é pela conta claude.ai;
`add-from-claude-desktop` só no macOS e no WSL. Critério de escolha: conversa e julgamento → Claude
com conectores; fluxo fixo e de alto volume → n8n ou Zapier; recorrente com julgamento → tarefa
agendada. Em Team e Enterprise, o administrador habilita conectores, restringe ferramentas e mantém
listas de extensões permitidas.

### Pílula Hands-on (6 min)

Associar Projeto, tarefa agendada, plugin e `.mcp.json` às quatro necessidades da tabela (texto
embaralhado). Gabarito: a própria tabela.

## Descrição

- **Objetivos da Aula:** apresentar as formas de repetir e compartilhar um fluxo.
- **Habilidades Esperadas:** escolher sozinho o recurso de repetição e registrar um servidor no
  escopo certo do Claude Code.

---

## Módulo 6 — Síntese e Aplicação Integrada

### Ficha de fluxo com três conectores

- **📸 Sugestão de Prints:** não se aplica.

Atividade integradora: preencher uma ficha para um fluxo do próprio trabalho (ou o exemplo do curso:
CSV local + IBGE + documentação Microsoft Learn) com: peças e tipo de cada uma; como ligar; Acesso às
ferramentas; permissão de cada ferramenta de escrita; prompt com plano e conferência; forma de
repetir.

| Critério | Atendido? |
|---|---|
| Três conectores de tipos diferentes (arquivo, web, serviço) | |
| Forma de ligar correta para cada um (nenhum localhost como personalizado) | |
| Modo de Acesso às ferramentas justificado | |
| Toda ferramenta de escrita ou envio com aprovação | |
| Prompt pede plano antes e lista de ferramentas depois | |
| Recurso de repetição compatível com o plano | |

## Descrição

- **Objetivos da Aula:** articular todas as decisões num fluxo completo.
- **Habilidades Esperadas:** planejar sozinho um fluxo seguro e repetível com três conectores.

---

## Decisões declaradas

- Requisito de plano: o prompt-mestre pede citar plano pago; aqui o fato oficial é outro (Free tem
  conectores e um personalizado). O roteiro mostra a tabela por plano em vez da frase padrão.
- Ameaças avançadas (envenenamento de ferramenta, rug pull) ficam para Segurança em MCP, próximo
  curso da trilha.
- Transferência de arquivos (beta) e conectores interativos: só menção, por estarem em implantação.
