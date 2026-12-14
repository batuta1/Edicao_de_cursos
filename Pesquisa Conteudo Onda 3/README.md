# Pesquisa Conteudo Onda 3

Prompts de pesquisa para o **ChatGPT Work** levantar o conteúdo bruto dos cursos da Onda 3. O fluxo é o mesmo da `Pesquisa Conteudo Onda 1/README.md` e da `Pesquisa Conteudo Onda 2/README.md`. Cada prompt (versão 6, com a mesma parte comum da Onda 2) cobre o assunto inteiro: ementa completa, Essentials e Hands On.

## Como os cursos foram escolhidos

Em 13/12/2026 entraram os **quatro cursos do João de maior pontuação** entre os que a aba "Checklist 60 dias" marca como "não iniciado". A pontuação vem de `novos-cursos-iaclube-priorizacao-v6.json`, e as trilhas vêm de `trilhas.json` e da aba "Cursos × Trilhas". Os cursos da Marina e os da área jurídica ficaram de fora.

| # | Prompt | Curso (par) | Pontos | Rodada | Trilhas | Situação |
|---|---|---|---|---|---|---|
| 1 | [01-chatgpt-atlas-essentials.md](01-chatgpt-atlas-essentials.md) | ChatGPT no navegador (registro `chatgpt-atlas-essentials`; refocado: o Atlas foi descontinuado) | 81 | R8 | T13 | ✅ pesquisa (13/12) e ementa (14/12) feitas; SCORMs revisados com blocos novos (14/12) |
| 2 | [02-gemini-code-assist-essentials.md](02-gemini-code-assist-essentials.md) | Google Antigravity (registro `gemini-code-assist-essentials`; refocado: o Gemini Code Assist saiu das contas pessoais) | 76 | R8 | T4 e TE2 (último curso de cada) | ✅ pesquisa (13/12) e ementa (14/12) feitas; SCORMs revisados com blocos novos (14/12) |
| 3 | [03-integridade-academica-e-uso-responsavel-essentials.md](03-integridade-academica-e-uso-responsavel-essentials.md) | Integridade Acadêmica e Uso Responsável | 75 | R9 | T12 e E1 | ✅ pesquisa (13/12) e ementa (14/12) feitas; SCORMs revisados com blocos novos (14/12) |
| 4 | [04-claude-chrome-essentials.md](04-claude-chrome-essentials.md) | Claude Chrome | 73 | R9 | T13 e C6 (último curso de cada) | ✅ pesquisa (13/12) e ementa (14/12) feitas; SCORMs revisados com blocos novos (14/12) |

Os próximos cursos do João, pela pontuação, são Governança de IA (68), Avaliação de IA: Comparando Modelos (67) e Autoria de Cursos com IA (67). O JSON diz que Autoria de Cursos com IA só deve começar depois que CourseBox e Articulate 360 entrarem no catálogo.

## Dois produtos saíram do ar (conferido em 13/12)

O mesmo aconteceu com os GPTs no prompt 13 da Onda 2: o curso foi refocado no que substituiu o produto, e o registro no catálogo não mudou. O nome do curso se decide depois da pesquisa. O ponto 1 do foco de cada prompt confirma a mudança nas fontes oficiais.

- **ChatGPT Atlas.** O fim foi anunciado em 9/7/2026, e o navegador parou de funcionar em 9/8/2026 (9to5Mac, TechCrunch e Wikipédia; a página da OpenAI ainda precisa ser conferida). A navegação com agente foi para o app do ChatGPT para desktop, que tem navegador próprio e um navegador na nuvem. A extensão do ChatGPT para navegadores cuida da ajuda por página.
- **Gemini Code Assist.** Desde 18/6/2026, as extensões e o Gemini CLI não atendem mais as contas pessoais (página de descontinuação do Google). As edições Standard e Enterprise deixaram de ser vendidas a novos clientes em 9/10/2026 (fontes secundárias). O substituto é o Google Antigravity, que tem editor, gerenciador de agentes e CLI `agy`. O curso usa uma regra de profundidade adaptada ao público técnico: o código e os comandos fazem parte do curso, como nos prompts 07 e 11 da Onda 2.

O JSON pedia para conferir a disponibilidade geral do **Claude Chrome** antes de abrir o curso. Segundo o changelog da Anthropic, a extensão tem disponibilidade geral desde 26/8/2026, mas só nos planos pagos. Por isso, o prompt pede o plano mais barato que permita fazer cada exercício.

## Pesquisas executadas (13/12)

Os quatro prompts foram executados pelo Claude Code em 13/12, e não pelo ChatGPT Work. Cada `conteudo-bruto/<id>/` tem o `ConteudoBruto_<id>.txt` (seções 0 a 20 e checklist) e os PDFs baixados, todos conferidos com `%PDF`. As páginas da seção 17 ainda precisam ser salvas em PDF pela equipe.

| Curso | .txt | PDFs | Lacunas | Atenção |
|---|---|---|---|---|
| ChatGPT no navegador | 120 KB | 7 | 16 | Rótulos em pt-BR não vistos na tela; navegador na nuvem só a partir do Plus |
| Google Antigravity | 151 KB | 7 | 37 | Interface só em inglês, idade mínima 18 anos; CLI muda toda semana |
| Integridade Acadêmica | 155 KB | 25 | 24 | Resolução CNE/CP 1/2026 proíbe sanção baseada só em detector |
| Claude in Chrome | 136 KB | 6 | 42 | Sem plano gratuito; nenhum menu conferido com conta paga (item da checklist em NÃO) |

Achado fora da Onda 3: segundo a pesquisa do Antigravity, o Cursor foi renomeado Grok Build em 30/11/2026 [VERIFICAR], o que afeta o curso Cursor.

## Ementas geradas (14/12)

As quatro ementas foram geradas com a skill `criar-ementa-curso` (fases 0 a 7) em `Ementa Completa/<id>/`: README, ementa, roteiros finais e para o Articulate, carga horária com a MET, `materiais/` e `_processo/`. Os PDFs dos roteiros ainda não foram gerados. Nenhum fluxo foi executado nas ferramentas, e as pendências de validação humana estão no README de cada pasta.

| Registro | Nome do curso | Essentials | Hands-on | Auditoria v1 (E / H) | Pendências |
|---|---|---|---|---|---|
| `chatgpt-atlas-essentials` | ChatGPT no Navegador: Resumir, Comparar e Delegar Tarefas na Web | 115 min | 86 min | 3/10 / 2/10 | 12 |
| `gemini-code-assist-essentials` | Google Antigravity: Programar com o Agente de IA do Google | 129 min | 88 min | 3/10 / 2/10 | 15 |
| `integridade-academica-e-uso-responsavel-essentials` | Integridade Acadêmica e Uso Responsável de IA | 129 min | 87 min | 2/10 / 1/10 | 12 |
| `claude-chrome-essentials` | Claude in Chrome: Delegar Tarefas de Navegação com Permissões Controladas | 128 min | 83 min | 2/10 / 1/10 | ver README |

O ponto comum das pendências: nenhum nome de menu foi visto na tela, todos vêm da ajuda oficial. Uma passada pelos exercícios com a conta do plano indicado resolve a maior parte delas.

## Fluxo

1. Copie o bloco **Prompt** do arquivo do curso e cole no ChatGPT Work, um curso por conversa.
2. Salve o `.txt` entregue em `conteudo-bruto/<id-do-curso>/`. As quatro pastas já existem.
3. Baixe os itens de **MATERIAIS PARA BAIXAR** e salve como PDF as páginas de **PÁGINAS PARA SALVAR**, na mesma pasta.
4. Confira a seção **LACUNAS E PONTOS A VERIFICAR**.
5. Gere a ementa e os roteiros com a skill `criar-ementa-curso` em `Ementa Completa/<id-do-curso>/`.
6. O `.zip` exportado do Articulate entra em `Onda 3/04_NAO_REVISADO/<tema>/`. Os temas já criados são `chatgpt-no-navegador`, `google-antigravity`, `integridade-academica` e `claude-chrome`. Depois o pacote segue a organização descrita em `Onda 3/LEIA-ME.md`.

Os arquivos `.gitkeep` só existem para o Git guardar as pastas vazias. Podem ser apagados quando a pasta receber o primeiro arquivo.
