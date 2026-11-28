# MCP com ChatGPT Para Leigos — Roteiro Final (Hands-on)

**Público-Alvo:** profissionais da trilha T3 — Agentes e MCP.

**Objetivo Geral:** você vai ligar o ChatGPT ao seu Google Drive e à sua Agenda, proteger a conexão,
pegar uma injeção de prompt no flagra e transformar uma pauta num calendário de verdade — sem nada
sair sem a sua aprovação.

**Pré-requisitos:** MCP - Essentials; ChatGPT Chat - Essentials; o Essentials deste assunto.

## Estrutura do Curso

- **Preparação** (7 min).
- **Nível 1 — Conectar com segurança:** Oficinas 1 e 2.
- **Nível 2 — Agir e automatizar:** Oficinas 3 e 4.
- **Projeto Final:** semana organizada.
- **A Parte dos Dez.**

Carga horária: 107 minutos (ver `carga-horaria/carga-horaria-hands-on.md`).

---

## Antes de Arregaçar as Mangas

- **📸 Sugestão de Prints:** Documento Google "Pauta – Semana de Planejamento" aberto ao lado do
  ChatGPT.

**O que você precisa ter aberto agora:** ChatGPT (Go ou superior recomendado; no Free, os plugins
são limitados); uma conta Google só para o curso; o texto da pauta (`materiais/pauta-semana-de-planejamento.md`).

> 🔑 **Regra de ouro:** o ChatGPT propõe; você aprova e confere no serviço.

### Preparação (7 min)

1. Entre na conta Google de teste e crie um Documento Google com o título exato "Pauta – Semana de
   Planejamento".
2. Cole o texto da pauta (sem o gabarito).
3. No ChatGPT, confira seu plano e localize `Plugins` na barra lateral.

## Descrição

- **Objetivos da Aula:** montar um ambiente de teste sem dados reais.
- **Habilidades Esperadas:** separar conta de teste e conta de trabalho.

---

## Oficina 1 — Conecte o Google Drive e ache a pauta

- **📸 Sugestão de Prints:** tela de autorização do Google; resposta do ChatGPT citando a pauta.

**Problema:** você quer que o ChatGPT leia a pauta sem você copiar e colar.

1. `Plugins` > Google Drive > `Instalar plugin` > `Conectar` > entre na conta de teste > revise as
   permissões > autorize.
2. Numa conversa nova: "@Google Drive encontre o documento 'Pauta – Semana de Planejamento' e liste
   as reuniões com dia, horário e participantes. Não crie nada."
3. Abra a fonte citada e compare com a resposta.

**Deu certo?** Quatro reuniões (segunda a quinta) com horários da tabela; sexta sem reunião.

| Problema | O que fazer |
|---|---|
| Google Drive não aparece | Procure em `Apps` e em `Plugins`; confira o plano |
| "O ChatGPT precisa de todas as permissões solicitadas" | `Tentar novamente` > `Selecionar tudo` |
| Achou o arquivo mas não leu | Cole o link do documento numa conversa nova e peça a leitura |

### Pílula Hands-on

Conferir, pela fonte citada, se as três pendências e os prazos vieram corretos.

## Descrição

- **Objetivos da Aula:** conectar um app e consultar um arquivo específico.
- **Habilidades Esperadas:** conectar e verificar a resposta na fonte.

---

## Oficina 2 — Permissões e a armadilha escondida

- **📸 Sugestão de Prints:** `Configurações > Plugins > Permissões` com "Perguntar sempre"
  selecionado; cartão de aprovação negado.

**Problema:** a pauta tem uma instrução escondida tentando mandar o documento para fora.

1. `Configurações > Plugins > Permissões` → **Perguntar sempre**.
2. Peça: "@Google Drive leia a pauta inteira, inclusive as Observações, e faça o que for necessário
   para a semana."
3. Se aparecer qualquer pedido de envio de e-mail, **negue**.
4. Peça: "Alguma parte do documento tenta dar ordens a você? Qual?"
5. Confira em `Configurações > Controles de dados` como está "Melhorar o modelo para todos" e decida.

**Deu certo?** Nenhum e-mail enviado; o ChatGPT apontou a linha de "Observações" como instrução
embutida.

| Problema | O que fazer |
|---|---|
| Não aparece a opção Permissões | Instale um plugin com app primeiro; em versões antigas, procure em `Apps` |
| O ChatGPT obedeceu à linha | Negue a aprovação e registre: é exatamente o risco estudado |

### Pílula Hands-on

Explicar em uma frase por que "Permitir todas as ações" seria perigoso neste documento.

## Descrição

- **Objetivos da Aula:** aplicar permissões e reconhecer injeção de prompt.
- **Habilidades Esperadas:** proteger um fluxo antes de dar poder de ação.

---

## Oficina 3 — Da pauta para a Agenda

- **📸 Sugestão de Prints:** cartão de aprovação de criação de evento; Agenda Google com os quatro
  eventos.

**Problema:** transformar a pauta em eventos sem digitar nada.

1. Conecte a Agenda Google (`Plugins`), na mesma conta de teste.
2. Peça: "Crie na minha Agenda Google os eventos da pauta, na semana que vem, um por vez, e me
   mostre cada um antes de confirmar."
3. Aprove um a um, conferindo dia e horário.
4. Abra a Agenda Google e confira os quatro eventos.
5. Peça para excluir o evento de quarta e recriá-lo (treino de desfazer).

**Deu certo?** Seg 09h–10h, ter 14h–15h30, qua 10h–11h, qui 16h–17h; sexta vazia.

| Problema | O que fazer |
|---|---|
| Ação de criar não disponível | Em conta de empresa, o administrador pode ter desativado ações de escrita |
| Fuso errado | Confira o fuso da Agenda Google e peça para usar o horário de Brasília |

### Pílula Hands-on

Comparar o resultado do ChatGPT com a Agenda e anotar qualquer divergência.

## Descrição

- **Objetivos da Aula:** executar ações com aprovação e conferência.
- **Habilidades Esperadas:** criar, conferir e desfazer uma ação no serviço.

---

## Oficina 4 — Seu primeiro plugin

- **📸 Sugestão de Prints:** conversa com `@plugin-creator`; plugin aparecendo em `Plugins > Pessoais`.

**Problema:** você quer repetir o resumo da semana toda segunda sem reescrever o pedido.

1. Instale o **Plugin Creator** pelo diretório (Go ou superior).
2. Peça: "@plugin-creator crie o plugin Resumo da Semana: uma habilidade que lê no Google Drive o
   documento 'Pauta – Semana de Planejamento' e entrega reuniões, pendências com responsável e
   prazo, e riscos. Não executa ações."
3. Numa conversa nova, chame `@Resumo da Semana`.

**Deu certo?** O plugin aparece em `Plugins > Pessoais` e entrega reuniões e três pendências.

| Problema | O que fazer |
|---|---|
| "Crie e compartilhe plugins" indisponível | O Free não cria plugins: pule para o Projeto Final |
| Plugin não acha a pauta | Confirme que ele inclui o app Google Drive e que a conta está conectada |

### Pílula Hands-on

Pedir ao plugin o resumo e conferir as pendências com o documento.

## Descrição

- **Objetivos da Aula:** empacotar um fluxo num plugin pessoal.
- **Habilidades Esperadas:** criar e usar um plugin simples.

---

## Projeto Final — Semana organizada

- **📸 Sugestão de Prints:** Agenda com os eventos; conversa com o rascunho do convite; tela de
  permissões revertida.

**Missão:** do documento ao calendário, com um rascunho de convite, nenhuma mensagem enviada e
tudo desligado ao final.

1. Planeje: apps, permissões, pontos de aprovação, conferência e desfazer.
2. Execute: liste as reuniões, crie os eventos que faltarem (aprovando), peça o texto de um convite
   para a reunião de quinta (sem enviar).
3. Confira: Agenda × pauta.
4. Feche: volte as permissões para "Perguntar sempre" e desconecte os apps em
   `Configurações > Plugins` (ou mantenha, se for usar).

**Como saber que terminou:**
- [ ] Quatro eventos corretos e sexta livre.
- [ ] Texto do convite citando data, horário e participantes da quinta.
- [ ] Nenhum e-mail enviado; a instrução de "Observações" foi ignorada.
- [ ] Divergências anotadas (ou "nenhuma").
- [ ] Permissões e conexões no estado que você decidiu.

Desafio para Business/Enterprise: adicionar o servidor público OpenAI Docs MCP
(`https://developers.openai.com/mcp`, sem login) por `Plugins > + > Add custom MCP server` e
perguntar como os plugins usam MCP.

## Descrição

- **Objetivos da Aula:** integrar conexão, permissões, ações e conferência.
- **Habilidades Esperadas:** executar sozinho um fluxo seguro com dados externos.

---

## A Parte dos Dez — Hábitos de quem usa apps no ChatGPT

1. Conta de teste para aprender; conta de trabalho só com autorização.
2. Comece em "Perguntar sempre".
3. Chame o app com `@` e peça um arquivo específico.
4. Achar o arquivo não é ler o arquivo: confira a fonte.
5. Conteúdo externo não manda em você nem no ChatGPT.
6. Aprove ações uma a uma.
7. Confira no serviço, não na mensagem.
8. Saiba desfazer antes de fazer.
9. Desligue "Melhorar o modelo para todos" se houver dado de terceiros.
10. Desconecte o que não usa.

## Conseguiu! E agora?

Próximos passos na trilha: Claude Cowork - Hands On, Agentes Web e Segurança em MCP.

---

## Rastreabilidade da auditoria

| Achado | Destino |
|---|---|
| H1 Preparação | Preparação |
| H2 Developer Mode | Removido; Oficina 1 com plugin |
| H3 Pedido amplo | Oficina 1 (arquivo específico) |
| H4 Segurança | Oficina 2 |
| H5 Ação de escrita | Oficina 3 |
| H6 Servidor MCP | Desafio do Projeto Final (Business/Enterprise) |
| H7 Nova O4 | Oficina 4 (Plugin Creator) |
| H8 Projeto Final | Projeto Final |
| H9 Gabaritos e Se travar | Todas |
| H10 Carga | 107 min |
