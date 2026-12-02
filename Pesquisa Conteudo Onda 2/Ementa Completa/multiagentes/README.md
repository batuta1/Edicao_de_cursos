# Multiagentes — pasta de trabalho do curso

Curso "Multiagentes: coordenação de múltiplos agentes de IA", trilhas Essentials (132 min) e Hands-on (96 min), gerado com a skill `criar-ementa-curso` a partir de `Pesquisa Conteudo Onda 2/conteudo-bruto/multiagentes/` (pesquisa de 18/11/2026).

Markdown é a fonte editável; PDF é a entrega para leitura humana. Nenhum `.docx` foi gerado.

## Arquivos

| Arquivo | O que é |
|---|---|
| `ementa.md` | Ementa consolidada das duas trilhas (produto) |
| `roteiros/roteiro-essentials.md` | Roteiro final Essentials, formal e conceitual (fonte editável) |
| `roteiros/roteiro-hands-on.md` | Roteiro final Hands-on, 4 oficinas + Projeto Final (fonte editável) |
| `roteiros/roteiro-articulate-essentials.md` | Roteiro de produção no Rise 360, Essentials (fonte editável) |
| `roteiros/roteiro-articulate-hands-on.md` | Roteiro de produção no Rise 360, Hands-on (fonte editável) |
| `roteiros/pdf/*.pdf` | Os quatro roteiros acima em PDF (entrega) |
| `carga-horaria/met-tabela.md` | Tabela MET usada no cálculo |
| `carga-horaria/carga-horaria-essentials.md` | Breakdown por módulo, total e densidade do Essentials |
| `carga-horaria/carga-horaria-hands-on.md` | Breakdown por oficina, total e densidade do Hands-on |
| `_processo/00-contornos.md` | Objeto base, público, recursos, carga-alvo e decisões de contorno |
| `_processo/01-v1-essentials.md` | Versão 1.0 do Essentials |
| `_processo/01-v1-hands-on.md` | Versão 1.0 do Hands-on |
| `_processo/02-analise-essentials.md` | Auditoria crítica do Essentials, com matriz de soluções |
| `_processo/02-analise-hands-on.md` | Auditoria crítica do Hands-on, com matriz de soluções |

`_processo/` explica por que os roteiros ficaram como ficaram; não é entregável.

## Cópias no repositório

Os produtos foram copiados, conforme a skill `organizar-pasta-de-cursos`, para:

- `Cursos/iaclube/multiagentes-essentials/base/` (ementa, roteiros Essentials, carga horária, análise e conteúdo bruto)
- `Cursos/iaclube/multiagentes-hands-on/base/` (ementa, roteiros Hands-on, carga horária, análise e conteúdo bruto)

## Decisões que dependem de validação humana

1. **Estouro de carga horária.** Essentials: 132 min (alvo 100–130; +2 min). Hands-on: 96 min (alvo 60–90; +6 min), já com a opção A de corte aplicada (comparação com agente único da Oficina 2 virou desafio opcional). As alternativas restantes estão nos arquivos de `carga-horaria/`; nenhum tempo MET foi reduzido.
2. **Interface do n8n não conferida em tela:** seção Human review e canal Chat; Data table como ferramenta de agente com inserção de linha; local do menu Data tables; preenchimento do Prompt (User Message) do AI Agent Tool (`$fromAI`). A pesquisa só tem documentação em inglês.
3. **Claude Code:** necessidade de reiniciar a sessão para carregar subagentes de projeto recém-criados; o que `/usage` mostra em plano por assinatura; fluxo equivalente no app Desktop.
4. **Recursos instáveis:** agent teams (experimental), workflows dinâmicos, n8n Agents (Preview).
5. **Preços e planos** do Claude e do n8n; duração do teste do n8n Cloud e Gateway credits.
6. **Custo real por oficina:** não publicado; medir na gravação com contas de teste.
7. **Fontes secundárias:** nomes ASI02–ASI06 do OWASP (não usados nos roteiros) e a redação exata do "15 vezes" da Anthropic.

## Não verificado

- Nenhum passo do Hands-on foi executado de ponta a ponta nesta geração; os passos seguem a documentação citada na pesquisa e o conteúdo real do kata (conferido: `Conjured` ausente, `test_foo` esperando "fixme", `if` aninhados).
- A auditoria (Fase 2) foi feita pelo mesmo modelo que escreveu a v1.0. Para preservar a separação original, os arquivos `_processo/01-v1-*.md` podem ser auditados por outro modelo.
