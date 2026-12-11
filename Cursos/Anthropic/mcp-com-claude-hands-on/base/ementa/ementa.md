# Ementa — MCP com Claude

## Identificação

| Campo | Definição |
|---|---|
| Curso | MCP com Claude (registro `mcp-com-claude-hands-on`, Onda 3, ranking 30, trazido para a Onda 2 para fechar a T6; par Essentials + Hands-on) |
| Natureza | Curto, introdutório, prático e autoinstrucional |
| Trilhas | Essentials (compreensão) e Hands-on (execução) |
| Carga horária total | 249 minutos (Essentials 129 min + Hands-on 120 min) |
| Público-alvo | Desenvolvedores e equipes de TI (T6 — Construindo com MCP, posição 4 de 6; TE5 — Integração, MCP e automação de TI, posição 3) |
| Pré-requisitos | MCP - Essentials e MCP - Hands On; Claude Code no VSCode - Hands On; Construindo Servidores MCP - Hands On; leitura de arquivos JSON. Para o Hands-on, também o Essentials deste assunto |
| Recursos necessários | Computador com internet; Claude Desktop (Windows, macOS ou Linux); Node.js 24 ou superior; conta Claude em qualquer plano (o Free permite conectores e um conector personalizado e tem rota própria em todas as atividades); Claude Code e tarefas agendadas apenas em Pro ou superior |
| Material-fonte | Pesquisa de conteúdo bruto de 08/12/2026: 52 artigos da central de ajuda da Anthropic (pt-BR e en), 22 páginas de claude.com/docs, documentação do Claude Code, guias de modelcontextprotocol.io, notícias oficiais, três casos brasileiros e teste de onze servidores MCP públicos; população do Censo 2022 conferida na API do IBGE |

## Objetivo Geral

O curso tem por finalidade capacitar o participante a combinar, no Claude, conectores de tipos
diferentes — arquivos locais, web e serviços — numa mesma tarefa de várias etapas, com permissões
adequadas ao risco, conferência do resultado na fonte e uma forma definida de repetir o fluxo. Como
produto final, o participante terá entregue um relatório gerado a partir de uma pasta local, de
dados públicos do IBGE e de uma fonte web, sem nenhuma gravação não aprovada e com uma instrução
maliciosa identificada, acompanhado da ficha que permite repetir e auditar o fluxo.

## Competências a Desenvolver

Concluído o curso, o participante deverá demonstrar capacidade de:

1. Escolher o tipo de conexão adequado a cada ferramenta — conector do diretório, conector
   personalizado, extensão de desktop ou servidor local — e ligá-lo ao Claude, diagnosticando as
   falhas mais comuns.
2. Definir permissões por ferramenta, modo de aprovação e Acesso às ferramentas conforme o risco e o
   número de conectores, reconhecendo injeção de prompt em conteúdo lido.
3. Conduzir uma tarefa de várias etapas com plano prévio, aprovação das escritas e conferência das
   ferramentas usadas e das fontes.
4. Tornar um fluxo repetível e compartilhável com Projeto, tarefa agendada, plugin ou `.mcp.json`
   no Claude Code.

## Estrutura das Trilhas

A trilha Essentials constrói o entendimento — plano, tipos de peça, segurança, ligação, combinação e
repetição — em registro formal e termina numa ficha de fluxo com três conectores. A trilha Hands-on
executa esse fluxo com uma pasta local, a documentação da Microsoft e o IBGE, a partir de dados
fictícios com uma armadilha de injeção de prompt, e o leva para o Claude Code. Recomenda-se a
sequência Essentials → Hands-on.

**Essentials**

| Módulo | Título | Tempo |
|---|---|---|
| 0 | Preparação e Verificação Inicial | 13 min |
| 1 | O Mapa das Peças | 21 min |
| 2 | Segurança antes de Combinar | 21 min |
| 3 | Ligar as Peças | 22 min |
| 4 | Combinar Conectores numa Tarefa | 24 min |
| 5 | Tornar o Fluxo Repetível | 16 min |
| 6 | Síntese e Aplicação Integrada | 12 min |

**Hands-on**

| Oficina | Título | Tempo |
|---|---|---|
| Preparação | A pasta do curso e a rota | 7 min |
| 1 | Monte a bancada | 17 min |
| 2 | Transforme pesquisa em arquivo | 22 min |
| 3 | Cruze a planilha com o IBGE (e pegue a armadilha) | 23 min |
| 4 | Leve o fluxo para o Claude Code | 23 min |
| Projeto Final | Relatório para a diretoria | 28 min |

## Distribuição da Carga Horária

| Trilha | Atividades | Tempo | Teoria / Prática |
|---|---|---|---|
| Essentials | 16 | 129 min | 40% / 60% |
| Hands-on | 16 | 120 min | 7% / 93% |
| **Total** | **32** | **249 min** | **24% / 76%** |

## Avaliação

- **Essentials:** gabarito em cada exercício (classificação de oito ferramentas, permissão por risco,
  verdadeiro ou falso sobre ligação, modo de Acesso às ferramentas, associação de recursos de
  repetição) e atividade integradora do Módulo 6, com seis critérios.
- **Hands-on:** pontos de controle objetivos (ferramentas visíveis em `"+" > Conectores`; arquivo com
  links de `learn.microsoft.com`; ranking por mil habitantes igual ao gabarito do Censo 2022; CSV
  intacto e nenhuma pasta `arquivo-morto`; `ibge` com `✔ Connected` em `claude mcp list`) e checklist
  de seis itens do Projeto Final.

## Pendências de validação

1. Nenhum menu foi visto na interface: caminhos e rótulos vêm da central de ajuda (`Personalizar` ×
   `Plugins`, `Acesso às ferramentas`, `Sempre perguntar`, seletor Manual/Auto/Skip, `Settings… >
   Developer > Edit Config` × `Configurações > Desenvolvedor`).
2. Há duas formas documentadas do diálogo de conector personalizado, com rótulos diferentes.
3. A pasta de logs no Windows diverge entre as fontes (`%LOCALAPPDATA%` × `%APPDATA%`).
4. Os servidores Microsoft Learn e IBGE foram testados com cliente próprio, não dentro do Claude; o
   servidor do IBGE é comunitário e pode sair do ar.
5. O comportamento do Claude diante da instrução escondida na nota do fornecedor não foi observado.
6. Preços em reais existem apenas na App Store (Pro R$ 129,90/mês).
