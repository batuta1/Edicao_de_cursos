# Comparação estrutural: ementas J1.5 × ementas mais recentes do repositório

Data: 17/12/2026. Foco: **estrutura** (seções, campos, tabelas, formatação), não conteúdo.

## 1. O que foi comparado

**Os dois arquivos novos** (convertidos do `.docx`, em `bagunca/`):

- `Ementa J1.5 - Ética - Essentials.md`
- `Ementa J1.5 - Ética - Hands On - IA no Direito.md`

**As 3 ementas mais recentes**, sem ARCTEL (a pasta `Cursos/ARCTEL2026` foi ignorada). O critério foi a data em que cada ementa foi criada na branch `joao`, porque a data de arquivo no disco é igual para todos (checkout) e a data do commit na `main` é a do import em lote (11/12):

| Curso | Criada na `joao` | Arquivos |
|---|---|---|
| GPTs e Ferramentas do ChatGPT | 09/12/2026 13:59 | `Cursos/OpenAI/ferramentas-do-chatgpt-{essentials,hands-on}/base/ementa/ementa.md` |
| Educação com IA: Planejamento e Avaliação | 09/12/2026 13:59 | `Cursos/iaclube/educacao-com-ia-planejamento-e-avaliacao-{essentials,hands-on}/base/ementa/ementa.md` |
| DeepL: Tradução e Revisão de Documentos com IA | 09/12/2026 13:52 | `Cursos/DeepL/deepl-{essentials,hands-on}/base/ementa/ementa.md` |

O próximo na fila seria MCP com Claude (09/12 às 11:28).

## 2. Conclusão em uma linha

Os dois documentos **começam** como as ementas do repositório (Identificação, Objetivo, Competências, Estrutura), mas depois **divergem**: acrescentam seções de plano de aula e de base legal e não trazem Distribuição da Carga Horária nem Pendências de validação. A diferença maior está no modelo do documento: o repositório tem **uma ementa por curso**, e a J1.5 tem **uma por modalidade**.

Proximidade estrutural estimada (método na seção 7; é uma estimativa, não uma medida exata):

| Documento | Seções | Campos da Identificação | Convenções de formato | Geral |
|---|---|---|---|---|
| J1.5 Essentials | 43% | 75% | 44% | **cerca de 55%** |
| J1.5 Hands On | 50% | 75% | 44% | **cerca de 55%** |

## 3. Modelo do documento (a diferença mais importante)

| | Ementas do repositório | J1.5 |
|---|---|---|
| Unidade | **1 ementa por curso**, cobrindo Essentials e Hands-on | **1 ementa por modalidade** |
| Na prática | O mesmo arquivo é copiado nas duas pastas. Isso vale para **os 33 cursos** do repositório que têm as duas modalidades (hash idêntico). | Dois arquivos diferentes, um para cada modalidade |
| Onde cada modalidade aparece | Duas tabelas (**Essentials** e **Hands-on**) dentro de "Estrutura das Trilhas" | Cada documento só descreve a sua |

Se a J1.5 for entrar em `Cursos/`, é preciso decidir entre (a) fundir os dois em uma ementa única, como as outras, ou (b) manter separados e registrar a exceção.

## 4. Seções (nível `##`)

Todas as 66 ementas do repositório abrem com as mesmas 4 seções. Esta é a ordem padrão, com o que a J1.5 tem de equivalente:

| # | Seção padrão | J1.5 Essentials | J1.5 Hands On | Situação |
|---|---|---|---|---|
| 1 | Identificação | 1. Identificação | 1. Identificação | Equivalente (só a numeração difere) |
| 2 | Objetivo Geral | 2. Ementa e objetivo geral | 2. Ementa e objetivo geral | **Parcial.** O padrão é um parágrafo corrido. A J1.5 divide em dois parágrafos rotulados, "Ementa." (resumo dos temas) e "Objetivo geral." |
| 3 | Competências a Desenvolver | 3. Competências a desenvolver | 3. Competências práticas | Equivalente (6 itens; as referências têm 2 a 5) |
| 4 | Estrutura das Trilhas | 4. Estrutura geral | 4. Estrutura geral | **Parcial.** Falta a tabela da outra modalidade; as colunas diferem (seção 5) |
| 5 | Distribuição da Carga Horária | ausente | ausente | **Ausente.** Só há o total ao pé da tabela de estrutura |
| 6 | Avaliação | ausente | 6. Projeto final e avaliação | Essentials: ausente. Hands On: parcial (tem rubrica de 100 pontos) |
| 7 | Pendências de validação | ausente | ausente | **Ausente** |

**Seções que só a J1.5 tem** (não existem em nenhuma das 3 referências):

| Seção da J1.5 | Observação |
|---|---|
| Conteúdo por bloco (Essentials) / Oficinas (Hands On) | Usa o nível `###` (Bloco 1…5, Oficina 1…4). As referências não passam do nível `##`. É o maior bloco extra |
| Metodologia e material (Essentials) / Material de apoio (Hands On) | Não há equivalente |
| Base legal e referências | Com rótulos Normas, Casos e Projeto de lei. É uma lista de fontes; o mais próximo no padrão é o campo "Material-fonte" da Identificação |

Tamanho: J1.5 tem 123 linhas (Essentials) e 129 (Hands On). As referências têm 98 a 101 linhas.

## 5. Tabela de Identificação

Todas usam o mesmo formato (`Campo | Definição`, 8 linhas), o que é a parte mais parecida.

| Posição | Referências (as 3 iguais) | J1.5 Essentials | J1.5 Hands On |
|---|---|---|---|
| 1 | Curso | Curso | Curso |
| 2 | Natureza | **Trilha** | **Trilha** |
| 3 | **Trilhas** | Natureza | Natureza |
| 4 | **Carga horária total** | Carga horária | Carga horária |
| 5 | Público-alvo | Público-alvo | Público-alvo |
| 6 | Pré-requisitos | Pré-requisitos | Pré-requisitos |
| 7 | Recursos necessários | Recursos necessários | Recursos necessários |
| 8 | **Material-fonte** | **Continuação** | **Produto final do participante** |

- 5 de 8 nomes são idênticos. Mais 2 são quase iguais (Trilha/Trilhas e Carga horária/Carga horária total). O campo 8 é diferente.
- **Atenção ao significado de "Trilha":** nas referências, "Trilhas" quer dizer as modalidades ("Essentials e Hands-on"). Na J1.5, "Trilha" é a trilha de aprendizagem ("J1, comum aos 8 perfis da área jurídica"). O mesmo rótulo, com sentidos diferentes.
- Falta "Material-fonte". Nas referências ele cita a pesquisa de conteúdo bruto usada.

## 6. Outras tabelas e formatação

**Tabelas de estrutura:**

| Referências | J1.5 Essentials | J1.5 Hands On |
|---|---|---|
| Essentials: `Módulo \| Título \| Tempo` | `Bloco \| Foco \| Tempo` | (não há) |
| Hands-on: `Oficina \| Título \| Tempo` | (não há) | `Módulo \| Foco prático \| Produto parcial \| Material \| Tempo` |
| Carga horária: `Trilha \| Atividades \| Tempo \| Teoria / Prática` | ausente | ausente |
| Rubrica | não existe | `Critério \| O que se espera \| Pontos` (extra) |

Total de tabelas: referências 4; J1.5 Essentials 2; J1.5 Hands On 3. A tabela Hands On da J1.5 tem 5 colunas, e as das referências têm 3. A linha "Total" aparece na J1.5, mas sem negrito (nas referências, `**Total**`).

**Convenções de formato:**

| Item | Referências | J1.5 | Igual? |
|---|---|---|---|
| Título (`#`) | `Ementa — <Assunto>` | `Ementa · J1.5 <Modalidade> · <Assunto>` | Não |
| Data solta logo abaixo do título | não tem | `17/12/2026` | Não |
| Títulos `##` | sem numeração, com iniciais maiúsculas ("Objetivo Geral") | numerados, só a primeira maiúscula ("1. Identificação") | Não |
| Níveis de título | `#` e `##` | `#`, `##` e `###` | Não |
| Introdução das competências | "Concluído o curso, o participante deverá demonstrar capacidade de:" | "Concluído o Essentials, o participante deverá ser capaz de:" | Quase |
| Listas | `-` e `1.` | `-` e `1.` | Sim |
| Rótulo em negrito antes de tabela ou lista | `**Essentials**`, `**Hands-on**` | `**Ementa.**`, `**Normas**`, `**Situação-problema:**` | Mesmo recurso, usos diferentes |
| Citação (`>`) | só na GPTs e Ferramentas ("Nota de reformulação") | não tem | Não se aplica |

**Quebra de linha:** as referências têm os parágrafos quebrados em cerca de 100 colunas, e os `.md` da J1.5 têm cada parágrafo numa linha só (até 593 caracteres). Isso vem da conversão (o `.docx` não tem quebra fixa) e é só cosmético, não é divergência de estrutura.

## 7. Como a estimativa foi calculada

- **Seções:** cada uma das 7 seções padrão vale 1 ponto se for equivalente, 0,5 se for parcial e 0 se for ausente. Essentials: 2 equivalentes e 2 parciais, 3 / 7 = 43%. Hands On: 2 equivalentes e 3 parciais, 3,5 / 7 = 50%.
- **Campos da Identificação:** 5 nomes idênticos valem 1 ponto cada e os 2 quase iguais (Trilha/Trilhas e Carga horária/Carga horária total) valem 0,5, mais 0 para o campo 8: 6 / 8 = 75%.
- **Convenções de formato:** 8 itens: os 7 da tabela da seção 6 que se aplicam às duas (a linha da citação `>` fica de fora) mais o formato `Campo | Definição` da Identificação. Batem: listas, rótulo em negrito e a tabela `Campo | Definição` (1 ponto cada) e a introdução das competências, "quase" (0,5). Total 3,5 / 8 = 44%.
- **Geral:** média simples dos três (Essentials: 43, 75 e 44 dão 54%; Hands On: 50, 75 e 44 dão 56%), arredondada para 55%. Os pesos são arbitrários, então os números servem para ordenar e dar uma ideia, não para medir com precisão.

## 8. O que ajustar para chegar ao padrão

Se o objetivo for encaixar a J1.5 no padrão do repositório, em ordem de impacto:

1. **Unir as duas ementas em uma por curso**, com as duas tabelas (Essentials e Hands-on) em "Estrutura das Trilhas".
2. **Acrescentar** "Distribuição da Carga Horária" e "Pendências de validação". Os números de carga horária já estão nos dois documentos (115 min + 105 min = 220 min).
3. **Criar a seção "Avaliação"** (no Essentials) e trazer a rubrica do Hands On para ela.
4. **Alinhar a Identificação:** ordem dos campos, "Trilhas" com o sentido de modalidades, "Carga horária total" e "Material-fonte" no lugar de "Continuação" e "Produto final".
5. **Decidir o que fazer com o detalhamento** (Conteúdo por bloco, Oficinas, Metodologia, Material de apoio e Base legal). Esse material não tem lugar na ementa padrão. Na estrutura do repositório, ele caberia em `base/roteiros/`, `base/plano-de-aula/` ou `base/conteudo-bruto/`.
6. **Formato:** título `Ementa — <Assunto>`, `##` sem numeração e com iniciais maiúsculas, sem a data solta.

Nenhum arquivo foi alterado para este relatório.
