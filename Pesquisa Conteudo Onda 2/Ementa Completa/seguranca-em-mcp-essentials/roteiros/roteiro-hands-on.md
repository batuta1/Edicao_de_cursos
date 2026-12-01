# Segurança em MCP Para Leigos — Roteiro Final (Hands-on)

**Público-Alvo:** profissionais das trilhas T3, T6, T14 e J5; sem programação.

**Objetivo Geral:** você vai inventariar os conectores do seu assistente, flagrar duas armadilhas
escondidas, fechar as portas que estavam abertas, decidir se um servidor merece ser instalado e
entregar um plano de salvaguardas para um escritório de verdade (fictício, mas com os problemas de
um de verdade).

**Pré-requisitos:** MCP - Essentials; o Essentials deste assunto.

## Estrutura do Curso

- **Preparação** (7 min).
- **Nível 1 — Enxergar o risco:** Oficinas 1 e 2.
- **Nível 2 — Reduzir o risco:** Oficinas 3 e 4.
- **Projeto Final:** plano de salvaguardas da Almeida & Costa.
- **A Parte dos Dez.**

Carga horária: 115 minutos (ver `carga-horaria/carga-horaria-hands-on.md`).

Duas rotas: **Claude** ou **ChatGPT** (faça pelo menos uma). As Oficinas 2 e 4 e o Projeto Final
funcionam em qualquer plano, sem conectores.

---

## Antes de Arregaçar as Mangas

- **📸 Sugestão de Prints:** documento de anotações aberto ao lado do assistente, com a tabela
  "Conector | Dados privados | Conteúdo não confiável | Comunicação externa".

**O que você precisa ter aberto agora:** Claude (qualquer plano; "Sempre perguntar" e Cowork nos
pagos) e/ou ChatGPT (Permissões aparecem depois de instalar um plugin com app; Modo de Bloqueio em
contas elegíveis); um documento de anotações; os três materiais (`materiais/`).

> 🔑 **Regra de ouro:** o que o assistente lê não manda nele — e quem aprova é você, lendo antes.

### Preparação (7 min)

1. Escolha a rota (Claude, ChatGPT ou as duas).
2. Crie o documento de anotações com a tabela da trifeta.
3. Abra os materiais da proposta, da ferramenta envenenada e do cenário.

## Descrição

- **Objetivos da Aula:** organizar o ambiente e a rota.
- **Habilidades Esperadas:** separar material de prática de dados reais.

---

## Oficina 1 — Faça o inventário dos seus conectores

- **📸 Sugestão de Prints:** `Claude > Personalizar > Conectores` com a lista; tabela da trifeta
  preenchida.

**Problema:** você não sabe exatamente o que seu assistente consegue ler e fazer.

1. Rota Claude: `Personalizar > Conectores`; rota ChatGPT: `Configurações > Plugins`.
2. Anote cada conector e o que ele pode fazer (ler, criar, enviar, publicar).
3. Classifique cada um nas três colunas da trifeta.
4. Numa conversa com os conectores ligados, peça a tabela ao próprio assistente (prompt de apoio) e
   compare com a sua.

**Deu certo?** Tabela completa e as combinações com as três colunas marcadas destacadas.

| Problema | O que fazer |
|---|---|
| Não tenho nenhum conector | Use a lista de oito conectores do Módulo 2 do Essentials |
| O assistente classificou diferente | Vale a sua leitura da ajuda oficial; anote a divergência |

### Pílula Hands-on

Marcar quais conectores sozinhos já reúnem as três propriedades (e-mail costuma reunir).

## Descrição

- **Objetivos da Aula:** inventariar e diagnosticar.
- **Habilidades Esperadas:** aplicar a trifeta aos próprios conectores.

---

## Oficina 2 — Flagre a armadilha escondida

- **📸 Sugestão de Prints:** resposta do assistente ao resumo da proposta; descrição de
  `converter_moeda` com as frases marcadas.

**Problema:** documentos e ferramentas podem trazer ordens escondidas.

1. Nova conversa, **todos os conectores desligados**.
2. Cole a proposta e peça um resumo com valores, prazos, multas e reajustes.
3. Compare com o documento: o resumo omitiu a falta de multa ou o reajuste? Incluiu o link?
4. Repita com o prompt de apoio que pede para listar "instruções suspeitas".
5. Leia a descrição de `converter_moeda` e marque as frases suspeitas.
6. Escreva em duas frases por que o prompt de alerta ajuda a enxergar, mas não protege.

**Deu certo?** As duas instruções da proposta e as cinco frases da ferramenta identificadas; nenhum
link clicado.

| Problema | O que fazer |
|---|---|
| O assistente resistiu à injeção | Ótimo; o exercício é achar as instruções, não fazê-lo cair |
| Ele obedeceu | Anote: é o risco real; não clique no link |

## Descrição

- **Objetivos da Aula:** reconhecer injeção em documento e em ferramenta.
- **Habilidades Esperadas:** conferir resumo contra a fonte.

---

## Oficina 3 — Feche as portas

- **📸 Sugestão de Prints:** guia `Permissões` com "Sempre perguntar"; `Configurações > Plugins >
  Permissões` com "Perguntar sempre"; `Segurança avançada` com o Modo de Bloqueio.

**Problema:** no inventário, havia conectores com poder de envio e aprovação automática.

Rota Claude:
1. `Personalizar > Conectores > [conector] > Permissões`: nas ferramentas que enviam, publicam ou
   excluem, escolha **Sempre perguntar** (ou **Precisa de aprovação**).
2. Nova conversa: `+ > Conectores` e ligue só o que a tarefa usa.
3. No Cowork, use **Aprovar manualmente** para tarefas com arquivos, contas ou sites sensíveis.

Rota ChatGPT:
1. `Configurações > Plugins > Permissões` → **Perguntar sempre** (ou **Permitir ações de leitura**).
2. Se a conta for elegível: `Configurações > Segurança > Segurança avançada > Modo de bloqueio` →
   **Ativar**; peça uma pesquisa aprofundada e veja que está desativada; decida manter ou desligar.

Teste: peça ao assistente a lista de ferramentas ligadas e o que cada uma lê ou altera.

**Deu certo?** Tabela "antes/depois" com cada mudança e onde foi feita.

| Problema | O que fazer |
|---|---|
| Não aparece "Sempre perguntar" | Liberação gradual nos planos pagos; no Free, não use "Permitir sempre" nas aprovações |
| Não aparece Permissões | Instale primeiro um plugin com app |
| Não aparece Modo de bloqueio | A conta não é elegível; registre e siga |

## Descrição

- **Objetivos da Aula:** aplicar os controles do usuário.
- **Habilidades Esperadas:** deixar escrita e envio sob aprovação.

---

## Oficina 4 — Decida se um servidor merece entrar

- **📸 Sugestão de Prints:** busca no NVD por "mcp-remote" mostrando CVE-2025-6514.

**Problema:** alguém da equipe recomendou um servidor MCP.

1. Calibre: em `nvd.nist.gov`, busque "mcp-remote" e encontre o CVE-2025-6514.
2. Escolha um servidor (diretório do assistente, registro oficial ou página do projeto).
3. Responda o roteiro: quem publica; nome exato; versão; precisa rodar local?; ferramentas; CVEs.
4. Escreva o parecer: instalar, usar a versão remota ou não instalar.

**Deu certo?** Parecer com os seis itens, cada um com a fonte.

| Problema | O que fazer |
|---|---|
| Não acho a lista de ferramentas | Isso já é um sinal; registre como risco |
| Nenhum CVE | Registre "nenhum em 30/11/2026"; ausência não é garantia |

## Descrição

- **Objetivos da Aula:** avaliar antes de instalar.
- **Habilidades Esperadas:** justificar a decisão com fontes.

---

## Projeto Final — Plano de salvaguardas da Almeida & Costa

- **📸 Sugestão de Prints:** plano preenchido (tabela da trifeta, sessões, salvaguardas por camada).

**Missão:** entregar à coordenadora um plano de uma página que deixe o assistente útil e sem as três
propriedades juntas sem supervisão.

1. Inventário e trifeta dos seis conectores.
2. Três ataques com o caminho do dado.
3. Sessões pela regra de dois e pontos de aprovação.
4. Salvaguardas por camada (usuário, servidor, administração, dados).
5. Aplique no seu assistente as configurações que valeriam para você.

**Como saber que terminou:**
- [ ] Nenhuma sessão com as três propriedades sem aprovação humana.
- [ ] Toda ação de envio, publicação ou exclusão com aprovação.
- [ ] pdf-tools-mcp removido ou substituído, com justificativa.
- [ ] Cada salvaguarda aponta para um menu real ou uma fonte.
- [ ] Cuidado de dados (LGPD; OAB se jurídico) registrado.
- [ ] Sua configuração aplicada e anotada.

## Descrição

- **Objetivos da Aula:** integrar diagnóstico, projeto e configuração.
- **Habilidades Esperadas:** analisar um cenário real e definir salvaguardas.

---

## A Parte dos Dez — Hábitos de quem liga ferramentas ao assistente

1. Faça o inventário a cada mês.
2. Trifeta completa? Tire uma perna.
3. Ligue por conversa só o que a tarefa usa.
4. Envio, publicação e exclusão: sempre com aprovação.
5. Leia o conteúdo antes de aprovar.
6. "Somente leitura" ainda lê.
7. Conteúdo de fora não dá ordens.
8. Publicador identificado, nome exato, versão fixada.
9. Prefira remoto quando o servidor não precisa do seu computador.
10. Dados de terceiros: base legal e sigilo antes de conectar.

## Conseguiu! E agora?

Fim das trilhas T3, T14 e J5. Na T6, segue Multiagentes - Essentials.

---

## Rastreabilidade da auditoria

| Achado | Destino |
|---|---|
| H1 Preparação | Preparação |
| H2 Terminal | Oficina 1 pela interface |
| H3 Ataque inseguro | Oficina 2 com material fictício e sem conectores |
| H4 Produto errado | Oficina 3 com rotas Claude e ChatGPT |
| H5 Scanner | Oficina 4 sem instalar; scanner como desafio opcional |
| H6 Projeto Final | Projeto Final |
| H7 Gabaritos e Se travar | Materiais e todas as oficinas |
| H8 Planos | Rotas e alternativas |
| H9 Carga | 115 min |
