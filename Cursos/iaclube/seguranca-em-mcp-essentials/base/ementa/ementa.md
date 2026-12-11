# Ementa — Segurança em MCP

## Identificação

| Campo | Definição |
|---|---|
| Curso | Segurança em MCP (registro `seguranca-em-mcp-essentials`, Onda 2, ranking 22; par Essentials + Hands-on) |
| Natureza | Curto, introdutório, prático e autoinstrucional |
| Trilhas | Essentials (compreensão) e Hands-on (execução) |
| Carga horária total | 241 minutos (Essentials 126 min + Hands-on 115 min) |
| Público-alvo | Profissionais que usam conectores no Claude ou no ChatGPT e curiosos técnicos (T3, posição 10 de 10); quem constrói ou instala servidores MCP (T6, posição 5 de 6); responsáveis por governança e uso responsável de IA (T14, posição 4 de 4); advogados e equipes jurídicas (J5, posição 7 de 7) |
| Pré-requisitos | MCP - Essentials; nenhum conhecimento de programação. Para o Hands-on, também o Essentials deste assunto |
| Recursos necessários | Conta Claude ou ChatGPT em qualquer plano. Recursos por plano: "Sempre perguntar" por ferramenta e Cowork nos planos pagos do Claude; restrições por administrador no Claude Team e Enterprise; Permissões de apps no ChatGPT após instalar um plugin com app; Modo de Bloqueio em contas elegíveis do ChatGPT. Nenhum programa a instalar |
| Material-fonte | Pesquisa de conteúdo bruto de 30/11/2026 (61 fontes): documentação de segurança do MCP (revisão 2026-07-28); centrais de ajuda da Anthropic e da OpenAI; documentação do Claude Code; OWASP (Top 10 LLM 2025, Top 10 Agentic 2026, MCP Top 10 v0.1, dois guias de MCP); NIST AI 600-1; OAB (Recomendação 001/2024); ANPD; relatos de incidentes com CVEs conferidos no NVD; Simon Willison (trifeta letal); Meta (Agents Rule of Two); oito artigos acadêmicos |

## Objetivo Geral

O curso tem por finalidade capacitar o participante a reconhecer as ameaças de conectar assistentes
de inteligência artificial a ferramentas e dados por meio do Model Context Protocol, a diagnosticar
combinações perigosas de conectores pela trifeta letal e reorganizá-las pela regra de dois, a
configurar aprovações e restrições no Claude e no ChatGPT, a avaliar servidores antes da instalação e
a relacionar essas decisões às obrigações de proteção de dados e de sigilo. Como produto final, o
participante terá auditado e reconfigurado os próprios conectores e entregue um plano de
salvaguardas por camada para um cenário profissional com seis conectores.

## Competências a Desenvolver

Concluído o curso, o participante deverá demonstrar capacidade de:

1. Inventariar conectores e reconhecer injeção de prompt e ataques específicos de ferramentas MCP.
2. Diagnosticar combinações perigosas pela trifeta letal e propor sessões pela regra de dois.
3. Configurar aprovações e restrições de conectores no Claude e no ChatGPT, conhecendo seus limites,
   e decidir sobre a instalação de servidores com critérios oficiais.
4. Definir salvaguardas por camada — usuário, servidor, administração e dados — para um cenário real.

## Estrutura das Trilhas

A trilha Essentials constrói o entendimento — ameaças, modelos de decisão, controles, avaliação de
servidores e enquadramento organizacional e jurídico — em registro formal e termina na análise de um
cenário. A trilha Hands-on aplica esse entendimento aos conectores do próprio participante, com
testes de injeção feitos apenas com material fictício e sem conectores, e termina num plano de
salvaguardas completo. Recomenda-se a sequência Essentials → Hands-on.

**Essentials**

| Módulo | Título | Tempo |
|---|---|---|
| 0 | Preparação e Revisão | 13 min |
| 1 | Como um Conector Vira Ameaça | 21 min |
| 2 | Trifeta Letal e Regra de Dois | 21 min |
| 3 | Controles no Claude e no ChatGPT | 24 min |
| 4 | Avaliar um Servidor antes de Instalar | 16 min |
| 5 | Governança, Dados e Sigilo | 21 min |
| 6 | Síntese e Aplicação Integrada | 10 min |

**Hands-on**

| Oficina | Título | Tempo |
|---|---|---|
| Preparação | Rota, anotações e cenário | 7 min |
| 1 | Faça o inventário dos seus conectores | 19 min |
| 2 | Flagre a armadilha escondida | 20 min |
| 3 | Feche as portas | 20 min |
| 4 | Decida se um servidor merece entrar | 16 min |
| Projeto Final | Plano de salvaguardas da Almeida & Costa | 33 min |

## Distribuição da Carga Horária

| Trilha | Atividades | Tempo | Teoria / Prática |
|---|---|---|---|
| Essentials | 15 | 126 min | 42% / 58% |
| Hands-on | 17 | 115 min | 21% / 79% |
| **Total** | **32** | **241 min** | **32% / 68%** |

## Avaliação

- **Essentials:** gabarito em cada exercício (frases suspeitas de uma ferramenta envenenada,
  classificação de oito conectores pela trifeta, questão sobre permissões e Modo de Bloqueio, decisão
  sobre um servidor local, relação entre a Recomendação 001/2024 e controles) e atividade integradora
  do Módulo 6, com seis critérios.
- **Hands-on:** pontos de controle com gabarito (tabela da trifeta dos próprios conectores; duas
  instruções da proposta e cinco frases da ferramenta; tabela antes/depois das configurações; CVE de
  calibração no NVD e parecer com seis itens) e checklist de sete itens no Projeto Final.

## Pendências de validação

1. Nenhum menu foi visto na interface: caminhos e rótulos vêm das centrais de ajuda em português
   (`Personalizar > Conectores > [conector] > Permissões`, `+ > Conectores > Acesso a ferramentas`,
   modos do Cowork, `Configurações > Plugins > Permissões`,
   `Configurações > Segurança > Segurança avançada > Modo de bloqueio`).
2. "Sempre perguntar" no Claude está em liberação gradual nos planos pagos; a disponibilidade pode
   variar por conta.
3. Data exata da liberação do Modo de Bloqueio para contas pessoais do ChatGPT (resultado de busca
   indica 04/06/2026).
4. O comportamento do Claude e do ChatGPT diante da proposta com injeção não foi observado; o
   exercício aceita qualquer resultado.
5. Referências instáveis: OWASP MCP Top 10 é versão 0.1; notas de CVE recentes podem ser
   reclassificadas no NVD.
