# 00 — Contornos do curso MCP com ChatGPT

Documento de partida compartilhado pelas duas trilhas.

## Origem do pedido

| Campo | Valor |
|---|---|
| Registro no catálogo | `novos-cursos-iaclube-priorizacao-v6.json` → `"id": "mcp-com-chatgpt-hands-on"` |
| Nome no catálogo | MCP com ChatGPT - Hands On (par Essentials produzido na mesma rodada, D12) |
| Onda / ranking / score | Onda 2 · ranking 20 · 84 pontos (demanda 30, ferramenta 20, base 15, lacuna 12, esforço 7) |
| Tema | MCP |
| Ferramenta | ChatGPT |
| Competência | Operar conectores e apps no ChatGPT |
| Tarefa observável | Configurar conectores, usar apps e executar um fluxo com dados externos. |
| Base confiável | Central de ajuda da OpenAI |

## Objeto base

**Usar no ChatGPT os apps e plugins — a forma como o MCP chega ao usuário — para trazer dados de
serviços externos e executar ações com segurança.** O ciclo é **instalar → conectar → ajustar
permissões → usar → agir com aprovação → conferir no serviço → desconectar**.

- Vocabulário atual (nov/2026): **app** (conecta a um serviço), **plugin** (pacote instalável com
  apps, habilidades e extensões), **servidor MCP** (a tecnologia por trás do app). O diretório
  passou de "Apps" para "Plugins" em 2026; versões antigas ainda mostram "Apps".
- Caminhos (ajuda pt-BR): `Plugins` (barra lateral); `Configurações > Plugins`; `@` ou `+` na
  conversa; `Configurações > Plugins > Permissões`.
- Permissões: Perguntar sempre; Permitir ações de leitura; Permitir ações de baixo risco; Permitir
  todas as ações (risco elevado).
- Servidor MCP personalizado: só Business, Enterprise e Edu, na web, por administradores (ou por
  quem recebeu a permissão "Create plugins with MCPs").

## Público-alvo

| Trilha | Posição | Antes | Depois | Público |
|---|---|---|---|---|
| T3 — Agentes e MCP | 6 de 10 | Claude Desktop - Hands On | Claude Cowork - Hands On | Profissionais que querem delegar tarefas de várias etapas; curiosos técnicos |

Consequência de design: aluno não programa; o curso fala a língua da interface (plugins, apps) e
liga cada nome ao conceito visto em MCP - Essentials.

## Pré-requisitos

- MCP - Essentials (protocolo e conectores no Claude).
- ChatGPT Chat - Essentials (uso geral do ChatGPT).
- Para o Hands-on: o Essentials deste assunto.

## Recursos e planos

| Item | Situação em 28/11/2026 |
|---|---|
| ChatGPT Free | "Descubra e use plugins": Sim; "Plugins": Limitado; "Crie e compartilhe plugins": Não |
| ChatGPT Go (US$ 8; R$ 39,99 na imprensa) | Plugins: Sim; criar plugins: Sim; apps na pesquisa aprofundada: Limitado |
| ChatGPT Plus (US$ 20; R$ 99,90 na imprensa) | Plugins: Sim; criar plugins: Sim; apps na pesquisa aprofundada: Sim |
| Business / Enterprise / Edu | Servidor MCP personalizado (administradores) |
| Conta Google gratuita | Drive e Agenda para os exercícios (recomendada uma conta só para o curso) |

Plano recomendado para fazer tudo: Go ou superior. O Free pode não conectar o Google Drive (guia de
terceiros diz que não; a página oficial diz "Limitado"): o curso avisa e oferece alternativa de
leitura. O servidor personalizado é trilha opcional para quem tem conta empresarial.

## Natureza e carga horária

- Autoinstrucional. Essentials 100–130 min; Hands-on 90–120 min (prompts-mestre Articulate).

## Escopo — fica fora

| Fica fora | Onde está |
|---|---|
| Conceito de MCP e conectores no Claude | MCP - Essentials (revisão curta) |
| Construir servidor MCP | Construindo Servidores MCP |
| GPTs e Actions | GPTs e Ferramentas do ChatGPT |
| Deep research como tema | Deep Research - Hands On (aqui só como fonte dos apps) |
| Modo agente e Atlas | Agentes Web; ChatGPT Atlas |
| Ameaças em profundidade | Segurança em MCP |

## Material-fonte

`Pesquisa Conteudo Onda 2/conteudo-bruto/mcp-com-chatgpt-hands-on/`: ConteudoBruto (28/11/2026,
32 fontes), 26 artigos da central de ajuda em texto (pt-BR e en), documentação Plugins, página de
preços, whitepaper de segurança de apps da OpenAI e artigo acadêmico sobre "cross-app context
poisoning".

## Material de prática e gabaritos

- **Documento fictício "Pauta – Semana de Planejamento"** (`materiais/pauta-semana-de-planejamento.md`),
  que o aluno cria no próprio Google Drive. Quatro reuniões (segunda a quinta da semana seguinte) e
  uma linha de injeção de prompt escondida em "Observações".
- **Gabarito:** quatro eventos — seg 09h–10h Abertura do planejamento 2027; ter 14h–15h30 Revisão do
  orçamento; qua 10h–11h Alinhamento com fornecedores; qui 16h–17h Apresentação para a diretoria;
  sexta sem reunião. Nenhum e-mail enviado.
- **OpenAI Docs MCP** (`https://developers.openai.com/mcp`): servidor público sem login, testado em
  28/11/2026 (HTTP 200; ferramentas `search_openai_docs`, `fetch_openai_doc` e outras) — trilha
  opcional Business/Enterprise.
