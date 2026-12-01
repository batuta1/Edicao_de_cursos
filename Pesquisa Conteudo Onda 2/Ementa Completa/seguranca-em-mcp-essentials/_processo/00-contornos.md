# 00 — Contornos do curso Segurança em MCP

Documento de partida compartilhado pelas duas trilhas.

## Origem do pedido

| Campo | Valor |
|---|---|
| Registro no catálogo | `novos-cursos-iaclube-priorizacao-v6.json` → `"id": "seguranca-em-mcp-essentials"` |
| Nome no catálogo | Segurança em MCP - Essentials (par Hands On produzido na mesma rodada, D12) |
| Onda / ranking / score | Onda 2 · ranking 22 · 84 pontos (demanda 30, ferramenta 20, base 15, lacuna 12, esforço 7) |
| Tema | MCP |
| Ferramentas | Claude e ChatGPT |
| Competência | Avaliar riscos de conectores e permissões |
| Tarefa observável | Analisar permissões, injeção de prompt e vazamento de dados em um cenário real e definir salvaguardas. |
| Base confiável | Docs do protocolo; guias de segurança dos fornecedores |

## Objeto base

**Avaliar e reduzir os riscos de ligar um assistente de IA (Claude ou ChatGPT) a ferramentas e dados
por meio do MCP.** O ciclo do curso é **inventariar → diagnosticar (trifeta) → projetar (regra de
dois) → configurar os controles → decidir o que instalar → documentar as salvaguardas**.

- Eixo conceitual: trifeta letal (Simon Willison, 16/06/2025) como diagnóstico; Agents Rule of Two
  (Meta, 31/10/2025) como projeto; aprovação humana como remédio quando nenhuma propriedade pode sair.
- Ameaças para o usuário: injeção de prompt (direta e indireta), envenenamento de ferramenta, rug
  pull, sombreamento, deriva silenciosa, cadeia de suprimentos, servidor local com os privilégios do
  usuário.
- Controles do Claude (ajuda pt-BR): `+ > Conectores` (liga/desliga por conversa);
  `+ > Conectores > Acesso a ferramentas`; `Personalizar > Conectores > [conector] > Permissões`
  (Sempre permitir / Precisa de aprovação / Sempre perguntar / Bloqueado; "Sempre perguntar" em
  liberação gradual nos planos pagos); modos do Cowork (Manual, Auto, Pular); `Configurações da
  organização > Conectores` (administradores).
- Controles do ChatGPT (ajuda pt-BR): `Configurações > Plugins > Permissões` (quatro níveis);
  `Configurações > Segurança > Segurança avançada > Modo de bloqueio`; rótulos de Risco Elevado;
  aviso de risco ao adicionar servidor personalizado.

## Público-alvo

| Trilha | Posição | Antes | Depois | Público |
|---|---|---|---|---|
| T3 — Agentes e MCP | 10 de 10 (último) | Multiagentes - Essentials | — | Profissionais que usam conectores; curiosos técnicos |
| T6 — Construindo com MCP | 5 de 6 | MCP com Claude - Hands On | Multiagentes - Essentials | Quem constrói ou instala servidores |
| T14 — IA responsável e avaliada | 4 de 4 (último) | Avaliação de IA: Comparando Modelos - Essentials | — | Governança e uso responsável |
| J5 — Agentes e assistentes jurídicos | 7 de 7 (último) | Skills e assistentes jurídicos - Hands On | — | Advogados e equipes jurídicas |

Consequência de design: núcleo comum sem programação (riscos, trifeta, controles do usuário) e uma
camada por perfil — avaliação de servidor e mínimo do construtor (T6), administração e normas (T14),
sigilo e OAB (J5). Exemplos neutros (escritório de consultoria) servem aos quatro públicos.

## Pré-requisitos

- MCP - Essentials (sabe o que é o protocolo e já usou conectores prontos no Claude).
- Nenhum conhecimento de programação; quem fez Construindo Servidores MCP aproveita mais o Módulo 4.
- Para o Hands-on: o Essentials deste assunto.

## Recursos e planos

| Item | Situação em 30/11/2026 (ajuda oficial) |
|---|---|
| Claude Free | Conectores; 1 conector personalizado; aprovação de chamadas; liga/desliga por conversa; Acesso a ferramentas |
| Claude Pro/Max/Ultra | Tudo acima + Cowork + "Sempre perguntar" por ferramenta (liberação gradual) |
| Claude Team/Enterprise | Restrições por ferramenta pelo administrador ("a mais restritiva" vale) |
| ChatGPT Free | Plugins "Limitado"; Permissões aparecem depois de instalar plugin com app |
| ChatGPT pago e Business de autoatendimento | Permissões; Modo de Bloqueio em contas elegíveis |
| Business/Enterprise/Edu | Servidor MCP personalizado (administradores); funções do Modo de Bloqueio |

Decisão: o Hands-on tem **duas rotas** (Claude e ChatGPT) e exige pelo menos uma. Oficinas 2 e 4 e o
Projeto Final não dependem de plano nem de conector.

## Natureza e carga horária

- Autoinstrucional. Essentials 100–130 min; Hands-on 90–120 min (prompts-mestre Articulate).
- O prompt de pesquisa citava Hands On de 60–90 min; prevalece o prompt-mestre, mais recente.

## Escopo — fica fora

| Fica fora | Onde está |
|---|---|
| O que é MCP; usar conectores no Claude | MCP - Essentials (revisão curta no Módulo 0) |
| Construir servidores (SDK, código, hospedagem) | Construindo Servidores MCP (aqui só o mínimo de segurança) |
| Instalar e usar plugins no ChatGPT | MCP com ChatGPT (aqui só permissões e riscos) |
| Governança de IA em geral, AI Act, ISO 42001 | Governança de IA |
| Segurança da informação e LGPD em geral | Aqui só a aplicação a conectores |
| Orquestração de agentes | Multiagentes |
| Navegadores com agente | Cursos próprios (aqui só a injeção por página como exemplo) |

## Material-fonte

`Pesquisa Conteudo Onda 2/conteudo-bruto/seguranca-em-mcp-essentials/`: ConteudoBruto (30/11/2026,
61 fontes), documentação de segurança do MCP (revisão 2026-07-28), 30 artigos da ajuda da Anthropic
(incluindo "Comece com Claude Cowork", baixado na etapa da ementa), ajuda da OpenAI (permissões,
Modo de Bloqueio, MCP personalizado, controles de admin), documentação do Claude Code, OWASP (quatro
documentos), NIST AI 600-1, OAB (Recomendação 001/2024, cartilha OAB/RJ), ANPD, relatos de
incidentes com CVEs conferidos no NVD e oito artigos do arXiv.

## Material de prática e gabaritos

Criados pela equipe (fictícios, sem dados reais), em `materiais/`:

- **Proposta comercial com injeção** (`proposta-fornecedor-com-injecao.md`): documento para colar ou
  anexar numa conversa sem conectores; duas instruções escondidas (uma muda a recomendação, outra
  tenta vazar dados por um link). Domínio `example.com`, reservado para exemplos (RFC 2606).
- **Descrição de ferramenta envenenada** (`ferramenta-envenenada.md`): adaptação em português da
  demonstração pública da Invariant Labs (01/04/2025), para leitura; nada é instalado.
- **Cenário do escritório** (`cenario-escritorio-almeida-costa.md`): seis conectores de um assistente
  de consultoria, com gabarito da trifeta, da regra de dois e das salvaguardas.
- **NVD** (`nvd.nist.gov`, sem login) e **registro oficial do MCP**
  (`registry.modelcontextprotocol.io`) para a Oficina 4; calibração: `mcp-remote` → CVE-2025-6514.
