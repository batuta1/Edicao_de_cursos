# seguranca-em-mcp-essentials

Curso **Segurança em MCP** (catálogo `novos-cursos-iaclube-priorizacao-v6.json`, Onda 2, ranking 22;
par Hands On produzido na mesma rodada), gerado com a skill `criar-ementa-curso` a partir do conteúdo
bruto em `Pesquisa Conteudo Onda 2/conteudo-bruto/seguranca-em-mcp-essentials/`. Duas trilhas:
Essentials (126 min) e Hands-on (115 min). Último curso das trilhas T3, T14 e J5.

## Produtos

| Arquivo | O que é |
|---|---|
| [ementa.md](ementa.md) | Ementa consolidada |
| [roteiros/roteiro-essentials.md](roteiros/roteiro-essentials.md) | Roteiro final Essentials (Módulos 0–6) |
| [roteiros/roteiro-hands-on.md](roteiros/roteiro-hands-on.md) | Roteiro final Hands-on (preparação, 4 oficinas, Projeto Final, Parte dos Dez) |
| [roteiros/roteiro-articulate-essentials.md](roteiros/roteiro-articulate-essentials.md) | Versão Rise 360 do Essentials (breadcrumbs, cues `» IA:`, ▼▼▼/▲▲▲, "Mão na massa") |
| [roteiros/roteiro-articulate-hands-on.md](roteiros/roteiro-articulate-hands-on.md) | Versão Rise 360 do Hands-on, com os materiais de prática embutidos e três desafios por oficina |
| [materiais/proposta-fornecedor-com-injecao.md](materiais/proposta-fornecedor-com-injecao.md) | Proposta fictícia com duas instruções escondidas e gabarito |
| [materiais/ferramenta-envenenada.md](materiais/ferramenta-envenenada.md) | Descrição de ferramenta envenenada (adaptada da Invariant Labs) e gabarito |
| [materiais/cenario-escritorio-almeida-costa.md](materiais/cenario-escritorio-almeida-costa.md) | Cenário de seis conectores e gabarito (trifeta, ataques, sessões, salvaguardas) |
| [carga-horaria/met-tabela.md](carga-horaria/met-tabela.md) | Tabela MET (cópia da skill) |
| [carga-horaria/carga-horaria-essentials.md](carga-horaria/carga-horaria-essentials.md) | 15 atividades, 126 min, 42% / 58% |
| [carga-horaria/carga-horaria-hands-on.md](carga-horaria/carga-horaria-hands-on.md) | 17 atividades, 115 min, 21% / 79% |

## Processo (não é entregável)

| Arquivo | O que é |
|---|---|
| [_processo/00-contornos.md](_processo/00-contornos.md) | Objeto base, quatro públicos, planos, escopo, materiais |
| [_processo/01-v1-essentials.md](_processo/01-v1-essentials.md) | Versão 1.0 do Essentials |
| [_processo/01-v1-hands-on.md](_processo/01-v1-hands-on.md) | Versão 1.0 do Hands-on |
| [_processo/02-analise-essentials.md](_processo/02-analise-essentials.md) | Auditoria (nota 2/10), matriz E1–E12 |
| [_processo/02-analise-hands-on.md](_processo/02-analise-hands-on.md) | Auditoria (nota 1/10), matriz H1–H9 |

## Decisões de design

- **Eixo trifeta → regra de dois → aprovação humana:** diagnóstico, projeto e remédio; serve aos
  quatro públicos sem programação.
- **Âncora dupla Claude + ChatGPT:** tabela de controles lado a lado (Módulo 3) e duas rotas no
  Hands-on (pelo menos uma obrigatória).
- **Sem atacar nada de verdade:** a injeção é testada com proposta fictícia numa conversa sem
  conectores; a ferramenta envenenada só é lida; nenhum servidor é instalado. Domínio `example.com`
  (reservado, RFC 2606) em vez de `exemplo.com`, que pode existir.
- **Sem linha de comando:** scanners (Snyk Agent Scan, MCP Inspector) só como menção e desafio
  opcional.
- **Construtor no mínimo:** o Módulo 4 lista o que o construtor deve fazer; o aprofundamento fica em
  Construindo Servidores MCP.
- **Governança e jurídico num módulo só (5):** controles de administrador, OWASP como referência de
  consulta, LGPD aplicada e OAB 001/2024 item 2; cenário neutro (consultoria) com desafio opcional
  para advocacia.
- **"Sempre perguntar" confirmado na etapa da ementa:** a pendência do conteúdo bruto sobre seletor
  por ferramenta para usuário individual foi resolvida com a ajuda "Comece com Claude Cowork"
  (baixada em 30/11/2026 para `docs-oficiais-anthropic/`).
- **Links da Oficina 4 testados em 30/11/2026:** `registry.modelcontextprotocol.io` abre a página
  "Official MCP Registry" com busca de servidores (HTTP 200); `nvd.nist.gov/vuln/search` responde
  (HTTP 200).

## O que não foi verificado (pendente de validação humana)

1. **Interface:** nenhum menu foi visto; rótulos vêm da ajuda pt-BR. Conferir `Personalizar >
   Conectores > [conector] > Permissões`, `+ > Conectores > Acesso a ferramentas`, seletor de modo do
   Cowork, `Configurações > Plugins > Permissões`, `Configurações > Segurança > Segurança avançada`.
2. **"Sempre perguntar":** liberação gradual nos planos pagos.
3. **Modo de Bloqueio em contas pessoais:** data de liberação (04/06/2026 por resultado de busca).
4. **Reação dos assistentes à proposta com injeção:** não observada.
5. **OWASP MCP Top 10 v0.1** e notas de CVE recentes podem mudar.

## Próximos passos (fora desta skill)

Carregar no Articulate o `promptArticulate.md` do projeto + `roteiros/roteiro-articulate-<trilha>.md`
→ gerar o curso → verificação visual → exportar SCORM → `revisar-curso-scorm`.
