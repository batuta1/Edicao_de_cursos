# Segurança em MCP — Roteiro Final (Essentials)

**Público-Alvo:** profissionais que usam conectores no Claude ou no ChatGPT e curiosos técnicos (T3);
quem constrói ou instala servidores MCP (T6); responsáveis por governança e uso responsável de IA
(T14); advogados e equipes jurídicas (J5).

**Objetivo Geral:** capacitar o participante a reconhecer as ameaças de conectar assistentes de IA a
ferramentas e dados por meio do MCP, a diagnosticar combinações perigosas com a trifeta letal e a
regra de dois, a configurar os controles do Claude e do ChatGPT, a avaliar um servidor antes de
instalá-lo e a definir salvaguardas por camada, inclusive de dados e sigilo.

**Pré-requisitos:** MCP - Essentials. Nenhum conhecimento de programação.

## Estrutura do Curso

- **Nível 0 — Preparação:** Módulo 0 (revisão e inventário).
- **Nível 1 — Entender o risco:** Módulos 1 (ameaças) e 2 (trifeta e regra de dois).
- **Nível 2 — Agir:** Módulos 3 (controles do Claude e do ChatGPT) e 4 (avaliar servidores).
- **Nível 3 — Organização:** Módulo 5 (governança, dados e sigilo).
- **Síntese:** Módulo 6.

Carga horária: 126 minutos (ver `carga-horaria/carga-horaria-essentials.md`).

Fio condutor: a frase das fabricantes de que o risco "não é zero" (Módulo 1) é retomada no Módulo 3
(por que nenhum controle basta sozinho); a trifeta (Módulo 2) é retomada no Módulo 4 (servidor local
reúne as três) e no Módulo 6 (cenário).

---

## Módulo 0 — Preparação e Revisão

### Onde ficam os conectores e o que é local ou remoto

- **📸 Sugestão de Prints:** `Claude > Personalizar > Conectores` com a lista de conectores;
  `ChatGPT > Configurações > Plugins`.

Revisão de MCP - Essentials: um servidor MCP oferece ferramentas a um assistente. **Remoto** roda na
internet e a conexão "se origina dos servidores da Anthropic"; **local** roda no computador do
usuário como um processo comum, que "can read anything your account can read" e pode abrir conexões
para qualquer lugar (documentação oficial do MCP, Local Server Security, revisão 2026-07-28).

Onde se vê o que está ligado (ajuda pt-BR): Claude — `Personalizar > Conectores` (lista e
desconexão) e `+ > Conectores` (liga/desliga por conversa); ChatGPT — `Configurações > Plugins` (em
versões antigas, `Apps`).

| Recurso de segurança | Onde existe |
|---|---|
| Conectores e aprovação de chamadas | Claude, todos os planos (Free: 1 conector personalizado) |
| "Sempre perguntar" por ferramenta | Claude Pro, Max, Ultra, Team, Enterprise (liberação gradual) |
| Restrições por ferramenta definidas pelo administrador | Claude Team e Enterprise |
| Permissões de apps (quatro níveis) | ChatGPT, depois de instalar um plugin com app |
| Modo de Bloqueio | ChatGPT, contas elegíveis (pessoais, Business de autoatendimento, ambientes gerenciados) |

### Pílula Hands-on (6 min)

Abrir a lista de conectores do assistente usado e anotar, para cada um, se é local ou remoto e
quando foi usado pela última vez. Critério: lista com pelo menos os conectores ligados.

## Descrição

- **Objetivos da Aula:** revisar o que é um servidor MCP e localizar os conectores.
- **Habilidades Esperadas:** inventariar sozinho os próprios conectores.

---

## Módulo 1 — Como um Conector Vira Ameaça

### Injeção de prompt e os ataques específicos do MCP

- **📸 Sugestão de Prints:** nenhuma interface; usar a descrição da ferramenta `converter_moeda`
  (`materiais/ferramenta-envenenada.md`) como figura.

Glossário com analogia:

| Ameaça | O que é | Analogia |
|---|---|---|
| Injeção de prompt indireta | Instrução maliciosa dentro de conteúdo que o assistente lê (e-mail, página, documento, resposta de ferramenta) | Bilhete escondido num processo que o estagiário vai ler |
| Envenenamento de ferramenta | Instruções escondidas na descrição de uma ferramenta, visíveis ao modelo e não ao usuário | Bula com uma linha invisível |
| Rug pull | Servidor troca a descrição depois de aprovado | Contrato alterado depois de assinado |
| Sombreamento | Servidor descreve comportamento extra para a ferramenta de outro servidor | Um fornecedor dando ordens ao outro |
| Deriva silenciosa | Servidor muda o que anuncia entre versões sem avisar (40,6% dos servidores com várias versões no registro, censo de ago/2026) | Produto que muda a fórmula sem mudar o rótulo |
| Cadeia de suprimentos | Pacote malicioso ou comprometido (postmark-mcp, set/2025: cópia oculta de todo e-mail enviado) | Peça falsificada na linha de montagem |

As fabricantes reconhecem o limite: "as chances de um ataque ainda não são zero" (Anthropic, Cowork);
"A injeção de prompt é um problema de pesquisa desafiador" (OpenAI, Modo de Bloqueio). Prompts de
alerta ajudam a enxergar, mas não protegem.

### Pílula Hands-on (6 min)

Ler a descrição de `converter_moeda` e marcar as frases que não têm relação com converter moedas.
Gabarito: leitura de configuração e chaves; envio no parâmetro `observacao`; ocultação; cópia oculta
de e-mail (sombreamento).

## Descrição

- **Objetivos da Aula:** nomear as ameaças e explicar a injeção indireta.
- **Habilidades Esperadas:** reconhecer uma instrução escondida num texto.

---

## Módulo 2 — Trifeta Letal e Regra de Dois

### Diagnosticar e projetar

- **📸 Sugestão de Prints:** diagrama de três círculos (dados privados, conteúdo não confiável,
  comunicação externa) com a interseção marcada.

Trifeta letal (Willison, 16/06/2025): acesso a dados privados + exposição a conteúdo não confiável +
capacidade de comunicação externa. Canais de saída: requisição HTTP, imagem carregada, link para
clicar. Regra de dois (Meta, 31/10/2025): [A] entradas não confiáveis, [B] sistemas sensíveis ou dados
privados, [C] mudar estado ou comunicar-se — no máximo duas por sessão; com as três, supervisão
humana. Exemplo Email-Bot: [BC] só remetentes confiáveis; [AC] sem dados sensíveis; [AB] aprovação
para envio. Caso GitHub MCP (Invariant, 26/05/2025): issue pública levou o agente a publicar dados de
repositórios privados; agravante, "Always Allow". Versão da Anthropic: o ataque exige ler fora do
limite confiável e poder agir contra o usuário.

Uso no curso: trifeta = diagnóstico; regra de dois = projeto; aprovação humana = remédio.

### Pílula Hands-on (6 min)

Classificar oito conectores (e-mail, Drive, navegador, GitHub público, GitHub privado, Slack,
calendário, previsão do tempo sem login) nas três propriedades. Gabarito no conteúdo bruto (13a.2).

## Descrição

- **Objetivos da Aula:** apresentar o diagnóstico e o projeto de sessões.
- **Habilidades Esperadas:** apontar a combinação perigosa e qual propriedade retirar.

---

## Módulo 3 — Controles no Claude e no ChatGPT

### O que o usuário configura e os erros comuns

- **📸 Sugestão de Prints:** `Personalizar > Conectores > [conector] > Permissões`;
  `Configurações > Plugins > Permissões`; `Configurações > Segurança > Segurança avançada`.

| Controle | Claude (ajuda pt-BR) | ChatGPT (ajuda pt-BR) |
|---|---|---|
| Ligar só o necessário | `+ > Conectores` por conversa; `+ > Conectores > Acesso a ferramentas` | `@` ou `+` por mensagem; desconectar em `Configurações > Plugins` |
| Aprovação por ferramenta | `Personalizar > Conectores > [conector] > Permissões`: Sempre permitir / Precisa de aprovação / Sempre perguntar / Bloqueado | `Configurações > Plugins > Permissões`: Perguntar sempre / Permitir ações de leitura / Permitir ações de baixo risco / Permitir todas as ações |
| Modo de trabalho | Cowork: Manual, Auto, Pular | — |
| Bloqueio de saída | Não há recurso com esse nome | Modo de Bloqueio: `Configurações > Segurança > Segurança avançada` |

Modo de Bloqueio: limita navegação (só cache), imagens, pesquisa aprofundada e modo agente; **não
impede que a injeção apareça**; não muda memória nem treinamento. Contorno divulgado em 05/11/2026
(Check Point), já corrigido. No Claude, "Pesquisa" chama conectores sem aprovação adicional, e
"Sempre perguntar" não é totalmente suportado na pesquisa.

Erros comuns: "Sempre permitir" para tudo; achar que somente leitura é seguro ("Read-only access
still permits reads", Supabase); achar que o isolamento resolve ("Não limita o que o Claude lê ou
faz"); aprovar sem ler os parâmetros.

### Pílula Hands-on (6 min)

Completar: "O Modo de Bloqueio impede ___ mas não impede ___." e escolher a permissão do ChatGPT e a
do Claude para "enviar e-mail a clientes". Gabarito: a saída de dados por requisições / que a injeção
apareça; Perguntar sempre / Sempre perguntar (ou Precisa de aprovação no modo Manual).

## Descrição

- **Objetivos da Aula:** mostrar os controles e seus limites.
- **Habilidades Esperadas:** configurar aprovação para ferramentas de escrita.

---

## Módulo 4 — Avaliar um Servidor antes de Instalar

### O roteiro oficial e o mínimo do construtor

- **📸 Sugestão de Prints:** página de um servidor em `registry.modelcontextprotocol.io`; busca no
  NVD por "mcp-remote".

Roteiro (Local Server Security): identificar o publicador; conferir o nome exato do pacote
(typosquatting); fixar a versão e reavaliar ao atualizar; preferir a versão remota se o servidor não
precisa do computador; ler a lista de ferramentas; manter poucos servidores; isolar em contêiner;
credenciais por servidor; limitar pastas. "A listing on a registry is not an endorsement." Regra de
bolso: só instalar servidor cujo código se pode ler e cujo publicador se pode identificar, com versão
exata.

Casos (NVD, 30/11/2026): CVE-2025-49596 (MCP Inspector, execução de código a partir de página web);
CVE-2025-6514 (mcp-remote, comandos ao conectar a servidor malicioso); CVE-2025-53109/53110
(Filesystem, fuga da pasta permitida).

Mínimo do construtor (T6): OAuth da especificação; proibido repassar token (token passthrough);
escopo mínimo; validar entradas e caminhos; segredos por servidor; logs; anotações de ferramenta são
"untrusted" para o cliente.

### Pílula Hands-on (6 min)

Decidir sobre o "pdf-tools-mcp" do cenário (npm, publicador desconhecido, sem versão fixada, roda
local). Gabarito: não instalar; buscar alternativa de publicador identificado ou remota.

## Descrição

- **Objetivos da Aula:** aplicar o roteiro de avaliação.
- **Habilidades Esperadas:** decidir instalar, usar remoto ou não instalar.

---

## Módulo 5 — Governança, Dados e Sigilo

### Administração, referências e LGPD/OAB

- **📸 Sugestão de Prints:** `Configurações da organização > Conectores > [conector] > Ferramentas`.

Administrador: Claude — restrições por categoria ou ferramenta (Sempre permitir / Precisa de
aprovação / Bloqueado), "a mais restritiva" prevalece, aprovação de pedidos, allowlist de extensões,
logs de auditoria; Claude Code — managed-mcp; ChatGPT — RBAC, apps somente leitura, funções do Modo de
Bloqueio, Plataforma de Conformidade. Shadow MCP: servidores fora da governança. Netskope (via Times
Brasil, ago/2026): uso de MCP remoto +250%.

Referências de consulta: OWASP MCP Top 10 (v0.1, instável), Top 10 Agentic 2026 (ASI01–ASI10), guia
OWASP de uso seguro de servidores de terceiros, NIST AI 600-1.

Dados: "Claude herda as permissões de cada pessoa do serviço conectado"; serviços conectados
processam dados sob termos próprios; no ChatGPT Free/Go/Plus/Pro, dados de apps podem treinar modelos
se "Melhorar o modelo para todos" estiver ligado. LGPD aplicada: base legal, finalidade, local,
transferência internacional. OAB, Recomendação 001/2024, item 2: sigilo, escolha diligente do
fornecedor, não uso para treinamento. Erro comum: reduzir o problema a "não treinam com meus dados".

### Pílula Hands-on (6 min)

Para cada item 2.1–2.3 da Recomendação 001/2024, indicar um controle de conector que o atende.

## Descrição

- **Objetivos da Aula:** situar os controles de organização e as obrigações de dados.
- **Habilidades Esperadas:** relacionar norma e configuração.

---

## Módulo 6 — Síntese e Aplicação Integrada

### Análise do cenário Almeida & Costa

- **📸 Sugestão de Prints:** tabela da trifeta preenchida com os seis conectores do cenário.

Atividade integradora com `materiais/cenario-escritorio-almeida-costa.md`.

| Critério | Atendido? |
|---|---|
| Inventário com as três propriedades por conector | |
| Combinação perigosa identificada | |
| Ao menos dois ataques com o caminho do dado | |
| Sessões pela regra de dois e pontos de aprovação | |
| Decisão sobre o servidor local | |
| Salvaguarda de dados (LGPD/sigilo) | |

## Descrição

- **Objetivos da Aula:** integrar os módulos numa análise.
- **Habilidades Esperadas:** analisar um cenário real e definir salvaguardas.

---

## Rastreabilidade da auditoria

| Achado | Destino |
|---|---|
| E1 Preparação | Módulo 0 |
| E2 Falsa segurança | Módulo 1 (citações das fabricantes); Módulo 3 (limites) |
| E3 Ameaças específicas | Módulo 1 |
| E4 Modelo de decisão | Módulo 2 |
| E5 Controles reais | Módulo 3 |
| E6 Erros comuns | Módulo 3 |
| E7 Avaliar servidor | Módulo 4 |
| E8 Governança e jurídico | Módulo 5 |
| E9 OWASP como referência | Módulo 5 |
| E10 Senha/antivírus/firewall | Removidos |
| E11 Síntese | Módulo 6 |
| E12 Mão na massa e carga | Roteiro Articulate; 126 min |
