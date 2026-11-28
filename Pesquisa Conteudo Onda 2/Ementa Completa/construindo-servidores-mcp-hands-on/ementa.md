# Ementa — Construindo Servidores MCP

## Identificação

| Campo | Definição |
|---|---|
| Curso | Construindo Servidores MCP (registro `construindo-servidores-mcp-hands-on`, Onda 2, ranking 14; par Essentials + Hands-on) |
| Natureza | Curto, introdutório, prático e autoinstrucional |
| Trilhas | Essentials (compreensão) e Hands-on (execução) |
| Carga horária total | 242 minutos (Essentials 126 min + Hands-on 116 min) |
| Público-alvo | Desenvolvedores e equipes de TI (T6 — Construindo com MCP, posição 3 de 6) |
| Pré-requisitos | MCP - Essentials; Claude Code no VSCode - Hands On; leitura de código Python simples; uso básico do terminal. Para o Hands-on, também o Essentials deste assunto |
| Recursos necessários | Computador com internet; uv (Python 3.11+); Node.js 22.23.4+, 24.22.1+ ou 26.12.1+; Claude Desktop (plano gratuito basta para o servidor local); Claude Code com plano Pro ou superior (opcional, rota A); conta gratuita na Cloudflare (publicação) |
| Material-fonte | Pesquisa de conteúdo bruto de 28/11/2026 (documentação oficial do MCP, revisão 2026-07-28; SDKs Python 2.3.0 e TypeScript v2; documentação do Claude Code, da ajuda do Claude, da OpenAI e da Cloudflare; skill oficial build-mcp-server; quatro estudos independentes); servidores do curso executados com o SDK 2.3.0 e gabaritos conferidos por script em 28/11/2026 |

## Objetivo Geral

O curso tem por finalidade capacitar o participante a planejar, construir, testar, conectar e
publicar um servidor MCP próprio, com ferramentas bem nomeadas, bem descritas e protegidas pelos
cuidados mínimos de segurança, a partir do SDK oficial e com apoio do Claude Code. Como produto final,
o participante terá construído dois servidores sobre dados públicos brasileiros — um de CEP e
feriados, publicado na internet e cadastrado como conector do Claude, e outro de indicadores de
inflação do Banco Central, conectado ao Claude e validado por um conjunto de pedidos de avaliação.

## Competências a Desenvolver

Concluído o curso, o participante deverá demonstrar capacidade de:

1. Redigir nome, descrição, esquema, anotações e mensagens de erro de ferramentas que o modelo
   escolhe corretamente, distinguindo ferramentas, recursos e prompts.
2. Construir um servidor com o SDK oficial 2.x, diretamente ou com o Claude Code, respeitando a regra
   do stdout e os cuidados mínimos de segurança.
3. Testar o servidor no MCP Inspector nas eras `legacy` e `modern` e conectá-lo ao Claude Desktop e
   ao Claude Code, diagnosticando falhas pelos logs e avaliando a escolha de ferramentas.
4. Publicar o servidor como serviço remoto gratuito e cadastrá-lo como conector personalizado,
   escolhendo entre as formas de publicação disponíveis.

## Estrutura das Trilhas

A trilha Essentials constrói o entendimento — anatomia do protocolo, desenho de ferramentas,
segurança mínima, teste, conexão e publicação —, em registro formal, e termina numa ficha de projeto
de servidor. A trilha Hands-on executa o ciclo completo com dois servidores reais. As trilhas podem
ser cursadas isoladamente, mas recomenda-se a sequência Essentials → Hands-on, pois o Hands-on
concentra 93% do tempo em prática e pressupõe os conceitos do Essentials.

**Essentials**

| Módulo | Título | Tempo |
|---|---|---|
| 0 | Preparação e Verificação Inicial | 13 min |
| 1 | Anatomia de um Servidor MCP | 21 min |
| 2 | Desenho de Ferramentas: Nome, Descrição e Esquema | 21 min |
| 3 | Construir com Segurança | 24 min |
| 4 | Testar e Conectar | 16 min |
| 5 | Publicar | 21 min |
| 6 | Síntese e Aplicação Integrada | 10 min |

**Hands-on**

| Oficina | Título | Tempo |
|---|---|---|
| Preparação | Projeto uv, SDK 2.x e rota | 7 min |
| 1 | Seu primeiro servidor: consultar CEP | 22 min |
| 2 | Mais ferramentas, um prompt e um recurso | 16 min |
| 3 | Ligue ao Claude | 19 min |
| 4 | Publique na internet | 24 min |
| Projeto Final | Servidor de indicadores do Banco Central | 28 min |

## Distribuição da Carga Horária

| Trilha | Atividades | Tempo | Teoria / Prática |
|---|---|---|---|
| Essentials | 15 | 126 min | 42% / 58% |
| Hands-on | 16 | 116 min | 7% / 93% |
| **Total** | **31** | **242 min** | **25% / 75%** |

Fora da carga horária: instalação de uv, Node e Claude Desktop; criação da conta Cloudflare; espera do
deploy; anexo do Essentials sobre a revisão 2026-07-28.

## Avaliação

- **Essentials:** critério de êxito ou gabarito em cada exercício (classificação de primitivas,
  reescrita de ferramenta, revisão de servidor defeituoso, caminhos de conexão, escolha de
  publicação) e atividade integradora do Módulo 6 (ficha de projeto), com tabela de cinco critérios.
- **Hands-on:** pontos de controle com gabarito em cada oficina (CEP 01310100 → Avenida Paulista;
  14 feriados em 2026, quatro em segundas-feiras; servidor publicado respondendo pelo conector) e
  checklist do Projeto Final (IPCA acumulado de 2025 = 4,26%, erros legíveis, duas eras, conjunto de
  avaliação com pedido negativo).

## Pendências de validação

1. O MCP Inspector não foi executado na produção do curso (a máquina tinha Node abaixo do mínimo e o
   `npx` foi bloqueado pela política de permissões da sessão). Os nomes de abas e botões (Tools,
   Execute Tool, Protocol, Console, Resources, Prompts) e o comando `uv run mcp dev` vêm da
   documentação oficial.
2. O código TypeScript da Oficina 4 segue o modelo oficial da Cloudflare (lido em 28/11/2026), mas
   não foi compilado nem publicado; o passo `npm run type-check` o confere antes do deploy.
3. Rótulos do Claude Desktop e do Claude.ai (`Settings > Developer > Edit Config`;
   `Customize > Connectors > + Add > Add custom connector`; "No sign in"; `+ > Connectors`) vêm da
   ajuda oficial em inglês, não da interface; o caminho do conector no plano Free não tem seção
   própria na ajuda.
4. O comportamento do Claude ao escolher ferramentas no conjunto de avaliação não foi observado; os
   gabaritos são os dados das APIs.
5. Criação de conta na Cloudflare sem cartão de crédito não consta das páginas lidas.
