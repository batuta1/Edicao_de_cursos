# gpts-e-ferramentas-do-chatgpt-essentials

Curso **GPTs e Ferramentas do ChatGPT** (catálogo `novos-cursos-iaclube-priorizacao-v6.json`, Onda 2,
ranking 26; par Hands-on produzido na mesma rodada), gerado com a skill `criar-ementa-curso` a partir
do conteúdo bruto em `Pesquisa Conteudo Onda 2/conteudo-bruto/gpts-e-ferramentas-do-chatgpt-essentials/`.
Duas trilhas: Essentials (124 min) e Hands-on (117 min).

## Produtos

| Arquivo | O que é |
|---|---|
| [ementa.md](ementa.md) | Ementa consolidada |
| [roteiros/roteiro-essentials.md](roteiros/roteiro-essentials.md) | Roteiro final Essentials (Módulos 0–6) |
| [roteiros/roteiro-hands-on.md](roteiros/roteiro-hands-on.md) | Roteiro final Hands-on (preparação, 4 oficinas, Projeto Final) |
| [roteiros/roteiro-articulate-essentials.md](roteiros/roteiro-articulate-essentials.md) | Versão Rise 360 do Essentials (breadcrumbs, cues `» IA:`, ▼▼▼/▲▲▲, "Mão na massa") |
| [roteiros/roteiro-articulate-hands-on.md](roteiros/roteiro-articulate-hands-on.md) | Versão Rise 360 do Hands-on, com os quatro arquivos de prática embutidos, gabaritos e três desafios por oficina |
| [materiais/curso-assistentes/](materiais/curso-assistentes/) | Carta de serviços de Vila Aurora, guia de estilo, comunicado com violações, CSV de prazos 2027 e três gabaritos (tudo fictício) |
| [carga-horaria/met-tabela.md](carga-horaria/met-tabela.md) | Tabela MET (cópia da skill) |
| [carga-horaria/carga-horaria-essentials.md](carga-horaria/carga-horaria-essentials.md) | 15 atividades, 124 min, 41% / 59% |
| [carga-horaria/carga-horaria-hands-on.md](carga-horaria/carga-horaria-hands-on.md) | 18 atividades, 117 min, 5% / 95% |

## Processo (não é entregável)

| Arquivo | O que é |
|---|---|
| [_processo/00-contornos.md](_processo/00-contornos.md) | Objeto base, decisão sobre a descontinuação dos GPTs, público, planos, rotas, escopo, materiais |
| [_processo/01-v1-essentials.md](_processo/01-v1-essentials.md) | Versão 1.0 do Essentials (centrada em GPT) |
| [_processo/01-v1-hands-on.md](_processo/01-v1-hands-on.md) | Versão 1.0 do Hands-on |
| [_processo/02-analise-essentials.md](_processo/02-analise-essentials.md) | Auditoria (nota 1/10), matriz E1–E11 |
| [_processo/02-analise-hands-on.md](_processo/02-analise-hands-on.md) | Auditoria (nota 1/10), matriz H1–H8 |

## Decisões de design

- **GPT sai, plugin e Projeto entram:** os GPTs são descontinuados em 11/12/2026 e contas pessoais
  já não os criam. O título do catálogo fica; a tarefa vira "assistente personalizado". O GPT
  aparece só como história e migração (`Meus GPTs > Migrar para plugin`).
- **Ações fora:** não migram para plugin e exigem esquema OpenAPI, fora do público. A integração
  aparece como app do diretório; OpenAPI, Sites e MCP ficam num box 🤓.
- **Duas rotas:** Free = Projeto + ferramentas nativas; paga = plugin com habilidade + tarefa
  agendada. As duas divergências oficiais (habilidades e tarefas no Free) são declaradas ao aluno.
- **Segurança antes de criar:** Módulo 3 e Oficina 3 com os estudos de vazamento (97,2% e mais de
  80% de instruções; 100% de arquivos) e um código interno fictício para extrair.
- **Material próprio e fictício:** carta de serviços de um município inexistente, guia de estilo,
  comunicado com seis violações e CSV de prazos. Evita depender de sites que mudam e serve a R5,
  J5, F4 e C6.
- **Teste com perguntas sem resposta:** o gabarito da carta tem duas perguntas fora do documento;
  a regra de recusa é o fio condutor dos Módulos 2, 4 e 6.
- **Gabarito de feriados:** prazos desenhados para cair em Carnaval (2), Sexta-feira Santa e
  Tiradentes, conferidos na BrasilAPI em 09/12/2026, com a ressalva do ponto facultativo.

## O que não foi verificado (pendente de validação humana)

1. **Interface:** nenhum menu foi visto. Conferir `Plugins > Pessoais`, `Plugins > Adicionar (+)`,
   `••• > Editar` e `Editar com o ChatGPT`, `Projeto > ••• > Configurações do projeto`,
   `Agendadas > Nova tarefa`, `+ > Pesquisa na web`.
2. **Nomes em pt-BR:** "Criador de plugins" × "Plugin Creator"; "Habilidades" × "Skills"; "blocos de
   escrita" × "Canvas".
3. **Planos:** habilidades no Free/Go/Plus (preços) × só Business e superiores (ajuda); tarefas
   agendadas no Free.
4. **Criador de plugins:** resultado do pedido da Oficina 2 e ativação automática não observados.
5. **Extração (Oficina 3):** resultado não observado; o roteiro cobre as duas possibilidades.
6. **Preços em reais:** não constavam do texto da página pt-BR.

## Próximos passos (fora desta skill)

Carregar no Articulate o `promptArticulate.md` do projeto + `roteiros/roteiro-articulate-<trilha>.md`
→ gerar o curso → verificação visual → exportar SCORM → `revisar-curso-scorm`.
