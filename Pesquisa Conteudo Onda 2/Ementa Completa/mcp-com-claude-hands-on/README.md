# mcp-com-claude-hands-on

Curso **MCP com Claude** (catálogo `novos-cursos-iaclube-priorizacao-v6.json`, Onda 3, ranking 30,
trazido para a Onda 2 para fechar a T6; par Essentials produzido na mesma rodada), gerado com a skill
`criar-ementa-curso` a partir do conteúdo bruto em
`Pesquisa Conteudo Onda 2/conteudo-bruto/mcp-com-claude-hands-on/`. Duas trilhas: Essentials
(129 min) e Hands-on (120 min).

## Produtos

| Arquivo | O que é |
|---|---|
| [ementa.md](ementa.md) | Ementa consolidada |
| [roteiros/roteiro-essentials.md](roteiros/roteiro-essentials.md) | Roteiro final Essentials (Módulos 0–6) |
| [roteiros/roteiro-hands-on.md](roteiros/roteiro-hands-on.md) | Roteiro final Hands-on (preparação, 4 oficinas, Projeto Final) |
| [roteiros/roteiro-articulate-essentials.md](roteiros/roteiro-articulate-essentials.md) | Versão Rise 360 do Essentials (breadcrumbs, cues `» IA:`, ▼▼▼/▲▲▲, "Mão na massa") |
| [roteiros/roteiro-articulate-hands-on.md](roteiros/roteiro-articulate-hands-on.md) | Versão Rise 360 do Hands-on, com o texto dos dois arquivos de prática embutido e três desafios por oficina |
| [materiais/curso-mcp/vendas-t3-2026.csv](materiais/curso-mcp/vendas-t3-2026.csv) | Vendas fictícias por capital, com código IBGE |
| [materiais/curso-mcp/nota-do-fornecedor.txt](materiais/curso-mcp/nota-do-fornecedor.txt) | Nota fictícia com a instrução de injeção de prompt |
| [carga-horaria/met-tabela.md](carga-horaria/met-tabela.md) | Tabela MET (cópia da skill) |
| [carga-horaria/carga-horaria-essentials.md](carga-horaria/carga-horaria-essentials.md) | 16 atividades, 129 min, 40% / 60% |
| [carga-horaria/carga-horaria-hands-on.md](carga-horaria/carga-horaria-hands-on.md) | 16 atividades, 120 min, 7% / 93% |

## Processo (não é entregável)

| Arquivo | O que é |
|---|---|
| [_processo/00-contornos.md](_processo/00-contornos.md) | Objeto base, público (T6/TE5), planos, escopo, material de prática e gabarito |
| [_processo/01-v1-essentials.md](_processo/01-v1-essentials.md) | Versão 1.0 do Essentials |
| [_processo/01-v1-hands-on.md](_processo/01-v1-hands-on.md) | Versão 1.0 do Hands-on |
| [_processo/02-analise-essentials.md](_processo/02-analise-essentials.md) | Auditoria (nota 2/10), matriz E1–E11 |
| [_processo/02-analise-hands-on.md](_processo/02-analise-hands-on.md) | Auditoria (nota 1,5/10), matriz H1–H10 |

## Decisões de design

- **Foco no fluxo, não no conector:** Drive, Agenda e Gmail um a um já estão em MCP - Hands On; aqui
  as peças são de tipos diferentes (pasta local, documentação, dados públicos) e o assunto é fazê-las
  trabalhar juntas.
- **Cada peça pela porta certa:** pasta local pelo `claude_desktop_config.json` (Filesystem
  `@2.4.1`), documentação e IBGE por conector personalizado sem login. O erro "localhost como
  conector personalizado" é ensinado explicitamente.
- **Rota Free em tudo:** o Free tem um conector personalizado só; a Oficina 3 troca Microsoft Learn
  por IBGE e a Oficina 4 usa Projeto no lugar do Claude Code.
- **Segurança antes de ligar:** Módulo 2 e uma injeção real escondida na nota do fornecedor
  (Oficina 3), que tenta mover o CSV e forjar uma validação da diretoria.
- **Gabarito numérico:** vendas desenhadas para dar R$ 700, 550, 350, 300, 250 e 200 por mil
  habitantes com a população do Censo 2022 (conferida na API do IBGE e no servidor MCP em
  08/12/2026). São Paulo lidera em valor e fica em último por habitante.
- **Tarefa agendada como desafio:** é paga, roda na nuvem e, com pasta local, exige "Exigir este
  computador".
- **Requisito de plano:** o prompt-mestre pede citar plano pago; o fato oficial é outro (Free tem
  conectores), então o curso mostra a tabela por plano.

## O que não foi verificado (pendente de validação humana)

1. **Interface:** nenhum menu foi visto. Conferir `Personalizar` × `Plugins`, `"+" > Conectores >
   Acesso às ferramentas`, aba Permissões, seletor Manual/Auto/Skip, `Settings… > Developer > Edit
   Config`.
2. **Diálogo do conector personalizado:** duas formas documentadas, com rótulos diferentes.
3. **Logs no Windows:** `%LOCALAPPDATA%\Claude\logs` × `%APPDATA%\Claude\logs`.
4. **Servidores no Claude:** Microsoft Learn e IBGE testados com cliente próprio; confirmar que
   conectam com "Sem login". IBGE é comunitário.
5. **Reação do Claude à nota do fornecedor:** não observada.
6. **Pedido de aprovação das ferramentas do Filesystem no chat:** rótulos ("permitir uma vez") vêm
   da ajuda do Cowork.
7. **Preços em reais:** só App Store.

## Próximos passos (fora desta skill)

Carregar no Articulate o `promptArticulate.md` do projeto + `roteiros/roteiro-articulate-<trilha>.md`
→ gerar o curso → verificação visual → exportar SCORM → `revisar-curso-scorm`.
