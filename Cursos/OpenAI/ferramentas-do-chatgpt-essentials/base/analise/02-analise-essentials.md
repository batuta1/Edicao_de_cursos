# 02 — Análise crítica 360 da v1.0 (Essentials)

Contexto: objeto base em `00-contornos.md`; trilha Essentials; público T13, J5, R5, F4 e C6 (não programa).

## 1. Sumário Executivo

Nota: **1/10.** A v1.0 descreve um curso que, para o público, deixa de ser executável em 11/12/2026.

- Contas pessoais (Free, Go, Plus, Pro) já não criam nem publicam GPTs. O Módulo 2 e a síntese pedem exatamente isso.
- Ações não migram para plugins, e o público não programa. O Módulo 3 inteiro ensina um recurso em extinção, com esquema YAML.
- A palavra "plugin" não aparece. É o substituto oficial e o que a interface mostra na barra lateral.
- Não há módulo de segurança. Estudos independentes mostram vazamento de instruções em 97,2% dos GPTs e de arquivos em 100%.
- Nenhum requisito de plano é dito. Projeto (Free), plugin (Go+) e tarefa agendada (Go+) mudam quem consegue fazer o quê.
- "Canvas" virou "blocos de escrita" na ajuda. O curso usa o nome antigo sem aviso.

## 2. Pontos Positivos

- A tríade instruções + conhecimento + integração continua sendo o esqueleto certo. Ela sobrevive no plugin como habilidade + arquivos de referência + apps.
- O padrão "Quando X → faça Y" e as instruções positivas são boas práticas oficiais. Valem igual para habilidades.
- Usar uma carta de serviços como documento de base é bom para R5 e se adapta a J5, F4 e C6.
- O exercício de associar necessidade a ferramenta nativa é simples e tem gabarito.

## 3. Pontos Negativos e Gargalos

1. **Premissa obsoleta.** "Criar um GPT" não é possível para o público a partir de 11/12/2026.
2. **Ação com YAML.** Fora do público e sem destino após a migração.
3. **Falta o mapa de recipientes.** Projeto × plugin × habilidade × app × GPT: o aluno não sabe qual escolher.
4. **Sem segurança e privacidade.** Faltam vazamento, treinamento no Free e permissões de apps.
5. **Sem requisitos de plano nem rota Free.**
6. **Exercícios sem gabarito verificável.** "Escolher três GPTs da loja" não tem critério objetivo.
7. **Teste de comportamento ausente.** Faltam perguntas que o documento não responde, para pegar invenção.
8. **Ferramentas nativas superficiais.** Não diz o que é limitado no Free. Ignora tarefas agendadas e voz (Live) e a descontinuação dos modos antigos em 11/12/2026.
9. **Compartilhar "com link na GPT Store".** Isso não existe para contas pessoais. Plugins pessoais têm outras regras.
10. **Faltam a migração e a data.** Quem já usa GPTs precisa saber o caminho `Meus GPTs > Migrar para plugin`.

## 4. Matriz de Soluções e Melhorias

| # | Gargalo | Onde | Correção concreta | Prioridade |
|---|---|---|---|---|
| E1 | Premissa obsoleta | Todo o curso | Trocar a tarefa por "assistente personalizado: Projeto (Free) ou plugin com habilidade (Go+)". Módulo 1 vira "Do GPT ao plugin", com a data de 11/12/2026 e a migração | Alta |
| E2 | Ação com YAML | Módulo 3 | Remover. A integração passa a "app do diretório dentro do plugin". Esquema OpenAPI, Sites e MCP vão para um box 🤓 opcional | Alta |
| E3 | Sem mapa de recipientes | Novo Módulo 1 | Tabela GPT × Projeto × Plugin × Habilidade × App, com plano e "quando usar" | Alta |
| E4 | Sem segurança | Novo Módulo 3, antes de criar | Vazamento (estudos 2311.11538 e 2512.00136), treinamento e caminho de desativação, permissões de apps, "um plugin não amplia permissões" | Alta |
| E5 | Sem requisitos de plano | Novo Módulo 0 | Tabela por plano (preços pt-BR 09/12/2026), contradições declaradas, rota Free × paga | Alta |
| E6 | Exercícios sem gabarito | Todos | Classificação com gabarito; reescrita de instrução com critério; V/F com fonte | Média |
| E7 | Sem teste de comportamento | Módulo 2 | Teste com 3 perguntas respondíveis + 2 não respondíveis (gabarito Vila Aurora) | Alta |
| E8 | Ferramentas nativas rasas | Módulo 5 | Tabela ferramenta × onde fica × Free; blocos de escrita (antigo Canvas); tarefas agendadas (limites por plano); voz Live (modos antigos saem em 11/12/2026) | Média |
| E9 | Compartilhamento errado | Módulo 4 | Plugin nasce privado. Compartilhar no espaço de trabalho: Business/Enterprise e Pro. Projeto compartilhado conforme o plano | Média |
| E10 | Migração ausente | Módulo 1 | `Meus GPTs > Migrar para plugin`: o que migra e o que não migra (ações, modelo, compartilhamento) | Média |
| E11 | Nome "Canvas" sem aviso | Módulo 5 | "Blocos de escrita (o antigo Canvas)", com o aviso de que os nomes convivem | Baixa |

## 5. Roadmap de Expansão

- **Neste curso:** a comparação com Claude Skills e Gems (convergência para "habilidade"), porque T13 e J5 seguem para Claude Skills. Também cabe `skill-creator` e "descrição da habilidade como gatilho".
- **Curso seguinte:** Sites + servidor MCP no plugin (MCP com ChatGPT); Work e eventos (Agentes de IA); administração de plugins em Enterprise (fora do público).
- **Não verificável sem conta:** nomes exatos dos menus em pt-BR ("Criador de plugins" × "Plugin Creator"; "Habilidades" × "Skills"). Declarado como pendência.
