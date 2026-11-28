# mcp-com-chatgpt-hands-on

Curso **MCP com ChatGPT** (catálogo `novos-cursos-iaclube-priorizacao-v6.json`, Onda 2, ranking 20;
par Essentials produzido na mesma rodada), gerado com a skill `criar-ementa-curso` a partir do
conteúdo bruto em `Pesquisa Conteudo Onda 2/conteudo-bruto/mcp-com-chatgpt-hands-on/`. Duas trilhas:
Essentials (126 min) e Hands-on (107 min).

## Produtos

| Arquivo | O que é |
|---|---|
| [ementa.md](ementa.md) | Ementa consolidada |
| [roteiros/roteiro-essentials.md](roteiros/roteiro-essentials.md) | Roteiro final Essentials (Módulos 0–6) |
| [roteiros/roteiro-hands-on.md](roteiros/roteiro-hands-on.md) | Roteiro final Hands-on (preparação, 4 oficinas, Projeto Final, Parte dos Dez) |
| [roteiros/roteiro-articulate-essentials.md](roteiros/roteiro-articulate-essentials.md) | Versão Rise 360 do Essentials (breadcrumbs, cues `» IA:`, ▼▼▼/▲▲▲, "Mão na massa") |
| [roteiros/roteiro-articulate-hands-on.md](roteiros/roteiro-articulate-hands-on.md) | Versão Rise 360 do Hands-on, com o texto da pauta embutido e três desafios por oficina |
| [materiais/pauta-semana-de-planejamento.md](materiais/pauta-semana-de-planejamento.md) | Documento fictício dos exercícios, com a armadilha de injeção de prompt e o gabarito |
| [carga-horaria/met-tabela.md](carga-horaria/met-tabela.md) | Tabela MET (cópia da skill) |
| [carga-horaria/carga-horaria-essentials.md](carga-horaria/carga-horaria-essentials.md) | 15 atividades, 126 min, 42% / 58% |
| [carga-horaria/carga-horaria-hands-on.md](carga-horaria/carga-horaria-hands-on.md) | 15 atividades, 107 min, 15% / 85% |

## Processo (não é entregável)

| Arquivo | O que é |
|---|---|
| [_processo/00-contornos.md](_processo/00-contornos.md) | Objeto base, público (T3), planos, escopo, material de prática e gabarito |
| [_processo/01-v1-essentials.md](_processo/01-v1-essentials.md) | Versão 1.0 do Essentials |
| [_processo/01-v1-hands-on.md](_processo/01-v1-hands-on.md) | Versão 1.0 do Hands-on |
| [_processo/02-analise-essentials.md](_processo/02-analise-essentials.md) | Auditoria (nota 2/10), matriz E1–E11 |
| [_processo/02-analise-hands-on.md](_processo/02-analise-hands-on.md) | Auditoria (nota 1,5/10), matriz H1–H10 |

## Decisões de design

- **A interface manda no vocabulário:** o aluno vê "Plugins" e "apps", não "MCP". O Módulo 1 faz a
  ponte com MCP - Essentials (app = servidor MCP; plugin = pacote).
- **Developer Mode fora:** a ajuda de nov/2026 diz que não é mais necessário; tutoriais antigos são
  citados só como aviso.
- **Servidor MCP personalizado como recurso de empresa:** só Business/Enterprise/Edu e
  administradores; vira Módulo 5 e desafio opcional (OpenAI Docs MCP, público e sem login, testado
  em 28/11/2026).
- **Segurança antes do primeiro uso:** Módulo 2 e Oficina 2, com uma injeção de prompt real escondida
  no documento de prática.
- **Conta de teste e documento fictício:** nada de dados pessoais ou de trabalho nos exercícios.
- **Gabarito objetivo:** reuniões, pendências e horários da pauta; nenhum envio.
- **Plano Go recomendado:** Free tem plugins "Limitado" e não cria plugins (Oficina 4 tem rota de
  saída).

## O que não foi verificado (pendente de validação humana)

1. **Interface:** nenhum menu foi visto; rótulos vêm da ajuda pt-BR. Conferir `Plugins`,
   `Instalar plugin`, `Conectar`, `Permissões`, `Controles de dados`, `Plugins > Pessoais`.
2. **Free e Google Drive:** oficial "Limitado" × terceiro "sem conexões".
3. **Agenda Google:** criação de evento por conversa em conta pessoal (escopo confirmado; passo a
   passo não).
4. **Plugin Creator** em conta pessoal Go/Plus: fluxo descrito na ajuda, não executado.
5. **Reação do ChatGPT à injeção** da pauta: não observada.
6. **Preços em reais:** imprensa.

## Próximos passos (fora desta skill)

Carregar no Articulate o `promptArticulate.md` do projeto + `roteiros/roteiro-articulate-<trilha>.md`
→ gerar o curso → verificação visual → exportar SCORM → `revisar-curso-scorm`.
