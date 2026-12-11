# Ementa — MCP com ChatGPT

## Identificação

| Campo | Definição |
|---|---|
| Curso | MCP com ChatGPT (registro `mcp-com-chatgpt-hands-on`, Onda 2, ranking 20; par Essentials + Hands-on) |
| Natureza | Curto, introdutório, prático e autoinstrucional |
| Trilhas | Essentials (compreensão) e Hands-on (execução) |
| Carga horária total | 233 minutos (Essentials 126 min + Hands-on 107 min) |
| Público-alvo | Profissionais que querem delegar tarefas de várias etapas e curiosos técnicos (T3 — Agentes e MCP, posição 6 de 10) |
| Pré-requisitos | MCP - Essentials; ChatGPT Chat - Essentials; nenhum conhecimento de programação. Para o Hands-on, também o Essentials deste assunto |
| Recursos necessários | Conta ChatGPT (plano Go ou superior recomendado; no Free os plugins são limitados e não é possível criá-los); conta Google criada para o curso; servidor MCP personalizado apenas em ChatGPT Business, Enterprise ou Edu (atividade opcional) |
| Material-fonte | Pesquisa de conteúdo bruto de 28/11/2026: 26 artigos da central de ajuda da OpenAI (pt-BR e en), página de preços, documentação Plugins, whitepaper de segurança de apps da OpenAI, estudo acadêmico sobre contaminação de contexto entre apps; servidor público OpenAI Docs MCP testado na mesma data |

## Objetivo Geral

O curso tem por finalidade capacitar o participante a compreender como o Model Context Protocol chega
ao ChatGPT na forma de apps e plugins, a configurar conexões com permissões adequadas ao risco, a
consultar serviços externos conferindo as respostas na fonte e a executar fluxos com ações aprovadas
e verificadas no serviço de origem. Como produto final, o participante terá transformado um documento
do próprio Google Drive em eventos na Agenda Google, com aprovação de cada ação, identificação de uma
injeção de prompt e nenhuma mensagem enviada sem autorização, além de um plano de fluxo seguro para o
próprio contexto profissional.

## Competências a Desenvolver

Concluído o curso, o participante deverá demonstrar capacidade de:

1. Relacionar apps, plugins, habilidades e servidores MCP e verificar o que o próprio plano permite.
2. Configurar permissões de apps adequadas ao risco e reconhecer injeção de prompt em conteúdo
   externo.
3. Conectar, consultar e desconectar apps, conferindo as respostas na fonte.
4. Executar fluxos com ações aprovadas uma a uma, conferidas e reversíveis, inclusive por meio de um
   plugin próprio.

## Estrutura das Trilhas

A trilha Essentials constrói o entendimento — vocabulário, segurança, conexão, fluxos e uso em
empresa — em registro formal e termina num plano de fluxo seguro. A trilha Hands-on executa um fluxo
completo com Google Drive e Agenda Google, a partir de um documento fictício com uma armadilha de
injeção de prompt. Recomenda-se a sequência Essentials → Hands-on.

**Essentials**

| Módulo | Título | Tempo |
|---|---|---|
| 0 | Preparação e Verificação Inicial | 13 min |
| 1 | De MCP a Plugins: o Vocabulário do ChatGPT | 21 min |
| 2 | Segurança e Permissões antes do Primeiro Uso | 29 min |
| 3 | Conectar e Consultar | 16 min |
| 4 | Fluxos com Ações | 16 min |
| 5 | Servidores MCP Personalizados e Uso em Empresa | 21 min |
| 6 | Síntese e Aplicação Integrada | 10 min |

**Hands-on**

| Oficina | Título | Tempo |
|---|---|---|
| Preparação | Conta de teste e documento da pauta | 7 min |
| 1 | Conecte o Google Drive e ache a pauta | 19 min |
| 2 | Permissões e a armadilha escondida | 21 min |
| 3 | Da pauta para a Agenda | 16 min |
| 4 | Seu primeiro plugin | 16 min |
| Projeto Final | Semana organizada | 28 min |

## Distribuição da Carga Horária

| Trilha | Atividades | Tempo | Teoria / Prática |
|---|---|---|---|
| Essentials | 15 | 126 min | 42% / 58% |
| Hands-on | 15 | 107 min | 15% / 85% |
| **Total** | **30** | **233 min** | **30% / 70%** |

## Avaliação

- **Essentials:** gabarito em cada exercício (associação de termos, permissão por situação, ordem da
  conexão, fluxo seguro, quem pode conectar servidor personalizado) e atividade integradora do
  Módulo 6, com cinco critérios.
- **Hands-on:** pontos de controle com gabarito (quatro reuniões e três pendências; nenhum e-mail
  enviado; quatro eventos na Agenda nos horários da pauta; plugin em `Plugins > Pessoais`) e
  checklist do Projeto Final.

## Pendências de validação

1. Nenhum menu foi visto na interface: caminhos e rótulos vêm da central de ajuda em português
   (`Plugins`, `Configurações > Plugins > Permissões`, `Instalar plugin`, `Conectar`,
   `Configurações > Controles de dados`).
2. Plano Free e Google Drive: a página oficial diz "Plugins: Limitado"; um guia de terceiros diz que
   o Free não conecta apps.
3. Criação de evento pela Agenda Google em conta pessoal: a ajuda confirma o escopo
   `calendar.events`, mas não há passo a passo oficial de criação de evento numa conversa.
4. Preços em reais vêm da imprensa (Go R$ 39,99; Plus R$ 99,90) e podem estar desatualizados.
5. O comportamento do ChatGPT diante da instrução embutida na pauta não foi observado; o exercício
   orienta a negar qualquer envio.
