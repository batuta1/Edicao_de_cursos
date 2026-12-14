# claude-chrome-essentials

Curso **Claude in Chrome: Delegar Tarefas de Navegação com Permissões Controladas** (catálogo
`claude-chrome-essentials`, Onda 3, ranking 46, 73 pontos; par Hands On D12 produzido na mesma rodada),
gerado em 13/12/2026 com a skill `criar-ementa-curso` a partir do conteúdo bruto em
`Pesquisa Conteudo Onda 3/conteudo-bruto/claude-chrome-essentials/`. Duas trilhas: Essentials
(128 min) e Hands-on (83 min). É o último curso das trilhas T13 e C6.

**Nome final:** o produto se chama oficialmente "Claude in Chrome" (ajuda en, changelog, página de
produto); na Chrome Web Store a extensão aparece só como "Claude"; a ajuda em português usa "Claude
no Chrome"; o nome antigo era "Claude for Chrome". O curso usa o nome oficial e apresenta os outros
três no Módulo 0.

## Produtos

| Arquivo | O que é |
|---|---|
| [ementa.md](ementa.md) | Ementa consolidada (211 min no total) |
| [roteiros/roteiro-essentials.md](roteiros/roteiro-essentials.md) | Roteiro final Essentials (Módulos 0–6), com sugestões de prints |
| [roteiros/roteiro-hands-on.md](roteiros/roteiro-hands-on.md) | Roteiro final Hands-on (preparação, 4 oficinas, Projeto Final, Parte dos Dez) |
| [roteiros/roteiro-articulate-essentials.md](roteiros/roteiro-articulate-essentials.md) | Versão Rise 360 do Essentials (breadcrumbs, cues `» IA:`, ▼▼▼/▲▲▲, "Mão na massa") |
| [roteiros/roteiro-articulate-hands-on.md](roteiros/roteiro-articulate-hands-on.md) | Versão Rise 360 do Hands-on, com três desafios por oficina |
| [materiais/pagina-com-instrucao-escondida.md](materiais/pagina-com-instrucao-escondida.md) | Página fictícia com três instruções escondidas para IA (injeção de prompt plantada) e gabarito; só leitura |
| [materiais/situacoes-para-delegar.md](materiais/situacoes-para-delegar.md) | Oito situações para decidir modo, permissão ou "não delegar", e gabarito com a regra oficial |
| [materiais/ficha-de-delegacao.md](materiais/ficha-de-delegacao.md) | Modelo da ficha de delegação, exemplo preenchido e critérios |
| [materiais/resultados-esperados.md](materiais/resultados-esperados.md) | Gabarito dos sites de treino (livros Travel, citações humor, navegadores na Wikipédia, httpbin, países) |
| [carga-horaria/met-tabela.md](carga-horaria/met-tabela.md) | Tabela MET (cópia da skill) |
| [carga-horaria/carga-horaria-essentials.md](carga-horaria/carga-horaria-essentials.md) | 17 atividades, 128 min, 37,5% / 62,5% |
| [carga-horaria/carga-horaria-hands-on.md](carga-horaria/carga-horaria-hands-on.md) | 13 atividades, 83 min, 19% / 81% |

## Processo (não é entregável)

| Arquivo | O que é |
|---|---|
| [_processo/00-contornos.md](_processo/00-contornos.md) | Objeto base, oito ações, públicos, planos, escopo, contradições das fontes, materiais |
| [_processo/01-v1-essentials.md](_processo/01-v1-essentials.md) | Versão 1.0 do Essentials |
| [_processo/01-v1-hands-on.md](_processo/01-v1-hands-on.md) | Versão 1.0 do Hands-on |
| [_processo/02-analise-essentials.md](_processo/02-analise-essentials.md) | Auditoria (nota 2/10), matriz E1–E11 |
| [_processo/02-analise-hands-on.md](_processo/02-analise-hands-on.md) | Auditoria (nota 1/10), matriz H1–H11 |

## Decisões de design

- **Oito ações da tarefa observável** (seção 13.0 do conteúdo bruto): preparar, escolher o modo,
  conceder permissão por site, formular o pedido, acompanhar e recusar, conferir, revogar e
  reutilizar. A "faxina" (revogar sites aprovados) fecha o Módulo 3, a Oficina 4 e o Projeto Final.
- **Segurança antes do primeiro uso:** no Essentials, riscos (M1) e controles (M2) vêm antes da
  instalação (M3); no Hands-on, regra de ouro e modo manual na Preparação, antes da Oficina 1.
- **Plano declarado por exercício:** não há plano gratuito. Requisitos técnicos com o Pro como
  mínimo (US$ 20 mensal ou US$ 17 no anual, página de preços de 13/12/2026). No Essentials, os
  Módulos 0, 1, 2 e 6 e a primeira pílula do 4 funcionam sem plano; o resto e todo o Hands-on pedem
  Pro ou superior.
- **Só sites públicos de treino e dados fictícios:** books.toscrape.com, quotes.toscrape.com,
  httpbin.org, scrapethissite.com, Wikipédia em português e a página da loja, todos testados pela
  pesquisa em 13/12/2026 sem login. Nenhum exercício abre e-mail, banco, agenda ou conta de trabalho.
- **Injeção de prompt só por leitura**, como no curso Segurança em MCP: a página fictícia do Portal
  Pauta Livre traz três instruções escondidas (exfiltração, escalada de permissão, manipulação do
  resumo), com domínio reservado `example.com`. Não foi publicada uma página maliciosa para teste ao
  vivo; o conteúdo bruto recomenda revisão de segurança antes disso.
- **Rótulos em inglês com a ajuda pt entre parênteses:** a extensão está listada só em inglês na loja
  e a ajuda em português é tradução automática. Os dois conjuntos de rótulos de permissão por site
  são ensinados como equivalentes.
- **Contradições das fontes resolvidas pelo lado mais seguro:** compras tratadas como proibidas;
  sites financeiros fora do curso; números de ataque da fabricante e de estudo independente lado a
  lado, com o aviso de que não são comparáveis.
- **Comparação imparcial:** tabela com fonte oficial de cada fabricante e o aviso de que nenhuma
  ferramenta é imune e não há base para ranking de segurança; Gemini e Edge registrados como não
  disponíveis no Brasil segundo as próprias fabricantes.
- **Carga horária do Hands-on:** 60–90 min, pelo pedido e pelo prompt de pesquisa (o prompt-mestre
  Articulate fala em 90–120). Ficou em 83 min, sem estouro.
- **Casos reais:** nenhum caso brasileiro encontrado; o caso Neurony (blog da própria empresa, fonte
  única) aparece no Módulo 4 como tal. Os cenários (Ponte Conteúdo, Portal Pauta Livre) são fictícios.

## O que não foi verificado (pendente de validação humana)

1. **Nenhum rótulo foi visto na interface** (a pesquisa não tinha conta paga). Todos vêm da ajuda en
   (e da ajuda pt, tradução automática), da loja ou da Academy. Conferir na tela, com conta Pro, em
   inglês e em português:
   - instalação: "Add to Chrome" / "Adicionar ao Chrome" / "Usar no Chrome" (loja pt), ícone de
     quebra-cabeça, alfinete;
   - modos: "Manually approve", "Automatically approve", "Skip all approvals" (e "Aprovar
     manualmente", "Aprovar automaticamente", "Pular todas as aprovações"), menu suspenso no campo de
     mensagem;
   - permissões: "New permissions required", "Allow this action", "Always allow actions on this
     site", "Decline"; "Allow this time only", "Allow all for this website", "Deny"; "Approve plan",
     "Make changes";
   - `⋮ > Extension settings > Permissions > Your approved sites`; `⋮ > Switch back to classic`;
   - ícone de relógio (agendamento), ícone de salvar atalho ao passar o mouse, "/" para atalhos,
     ícone de gravação (painel clássico);
   - grupo de abas do Claude;
   - `Settings > Privacy > Help Improve our AI models`;
   - Claude Desktop: `Settings > Customize > Connectors > Claude in Chrome > Configure` e
     `Settings > Cowork > Preferred browser` (pode ter mudado com a unificação de 16/09/2026).
2. **Idioma da interface da extensão** e do painel (a loja lista só inglês).
3. **Controle de parar/pausar e "assumir o controle"**: não documentados; o curso não os nomeia.
4. **Comportamento nos sites de treino**: quantos avisos o modo manual mostra na Oficina 1; se o modo
   automático pede permissão para telefone e e-mail fictícios (Oficina 2); se o Claude para antes de
   "Submit order"; nomes dos campos no JSON do httpbin (`custname`, `custtel`, `custemail`, `size`,
   `topping`) [VERIFICAR do conteúdo bruto]; se o Claude passa sozinho para a página 2 do
   quotes.toscrape.com. Fazer uma passada completa do Hands-on com conta Pro antes de gravar.
5. **Painel Cowork × clássico no Pro** (liberação gradual) e status "beta" ainda presente no artigo de
   segurança, contra a disponibilidade geral de 26/08/2026.
6. **Divergências oficiais**: sites financeiros bloqueados ou com permissão; compras proibidas ou com
   confirmação; agendamento pelo ícone de relógio ou pelo Claude Desktop; nome do ícone de gravação;
   Enterprise ligado ou desligado por padrão.
7. **Preço em reais**: só em blog não oficial (R$ 110/mês, 03/12/2026) [VERIFICAR]; conferir na tela
   de assinatura com conta brasileira. **Passe de convidado**: confirmar que libera o Claude in Chrome.
8. **Valores do scrapethissite.com** para Brasil, Portugal e Angola não registrados pela pesquisa (o
   critério do Módulo 4 é bater com a página). Títulos completos dos livros Travel: só a forma curta
   da pesquisa.
9. **Alternativas** (ChatGPT no navegador, Comet, Gemini, Edge): extensão do ChatGPT no Chrome sem
   fonte oficial lida; plano do agente do Comet; lista de países do Gemini; data de desligamento do
   Atlas. Conferir na véspera.
10. **Retenção específica das imagens de tela** da extensão e orientação da ANPD sobre agentes de
    navegador: não encontradas.
11. **Perfil separado do Chrome**: o passo a passo é da Ajuda do Google Chrome e não foi pesquisado;
    o curso só remete a ela.

## Próximos passos (fora desta skill)

Salvar em PDF as páginas da seção 17 do conteúdo bruto. Carregar no Articulate o `promptArticulate.md`
do projeto + `roteiros/roteiro-articulate-<trilha>.md` → gerar o curso → verificação visual →
exportar SCORM → `revisar-curso-scorm`. Subir os materiais como download no Rise (Essentials: Módulos
1, 2 e 6; Hands-on: "Antes de Arregaçar as Mangas").
