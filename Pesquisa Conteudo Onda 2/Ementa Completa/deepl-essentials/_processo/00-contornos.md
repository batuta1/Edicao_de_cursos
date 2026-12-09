# 00 — Contornos do curso DeepL

Documento de partida das duas trilhas (Essentials e Hands-on).

## Origem do pedido

| Campo | Valor |
|---|---|
| Registro no catálogo | `deepl-essentials` (o par Hands On é produzido na mesma rodada) |
| Onda / ranking | Onda 3, ranking 39, 77 pontos; trazido para a Onda 2 porque o Hands On fecha T7, R3 e S3 |
| Tema | Idiomas e tradução com IA |
| Ferramenta-âncora | DeepL: Tradutor (texto e arquivos), glossários, formalidade, DeepL Write |
| Competência | Traduzir e revisar textos com IA |
| Tarefa observável | Traduzir um documento mantendo terminologia e estilo; revisar com glossário. |
| Prompt de pesquisa | `Pesquisa Conteudo Onda 2/14-deepl-essentials.md` (versão 6) |

## Objeto base

**Traduzir documentos de trabalho com o DeepL mantendo a terminologia e o estilo da casa, e revisar
a tradução antes de usá-la.** A tarefa observável se decompõe em quatro ações (seção 13 do conteúdo
bruto), que organizam as duas trilhas:

| Ação | O que é | Recurso do DeepL |
|---|---|---|
| A1 | Traduzir o documento inteiro | Tradutor > Traduzir arquivos (e Traduzir texto para trechos) |
| A2 | Manter a terminologia | Glossário (criar, aplicar, conferir) |
| A3 | Manter o estilo | Variante "Português (Brasil)", formalidade (pago), DeepL Write |
| A4 | Revisar com glossário | Pós-edição humana: original × tradução × glossário |

Uma decisão vem antes das quatro: **o que pode ser enviado ao DeepL**. A política de privacidade diz
que o conteúdo da versão gratuita é processado "por um período limitado a fim de treinar nossas
redes neurais" e proíbe nela textos com dados pessoais; nos planos pagos os textos não são usados
para treino. Por isso privacidade vem antes do primeiro uso real nas duas trilhas.

## Público-alvo

| Trilha | Posição | Antes | Depois | Público |
|---|---|---|---|---|
| T7 — IA aplicada ao trabalho: documentos | 7 de 10 (o Hands On é o último) | Microsoft 365 Copilot - Essentials | — | Escritório, gestores, servidores |
| J3 — Redação e análise de documentos jurídicos | 6 | RAG e Bases de Conhecimento - Essentials | Microsoft 365 Copilot - Essentials | Advogados, departamentos jurídicos |
| R3 — Redação técnica e consultas públicas | 7 (o Hands On é o último) | Microsoft 365 Copilot - Essentials | — | Servidores de regulação |
| S3 — Documentação clínica e comunicação | 7 (o Hands On é o último) | Microsoft 365 Copilot - Essentials | — | Profissionais de saúde |

Consequência de design: um material de prática neutro que toca os quatro públicos. Escolhido: um
**documento de consulta pública fictício**, em inglês, de uma agência estrangeira de produtos para a
saúde, sobre folhetos de monitores de pressão arterial de uso doméstico. Tem linguagem regulatória
(R3), termos de saúde (S3), uma cláusula de proteção de dados e verbos normativos "shall/should/may"
(J3) e a forma de um documento de escritório com títulos, tabela e lista (T7).

## Pré-requisitos

- Usar um assistente de IA no dia a dia (trilha T1).
- Ler o idioma de origem (inglês, nos exercícios) o bastante para conferir uma tradução frase a frase.
  O curso não ensina inglês; quem não lê inglês faz os exercícios no sentido inverso
  (português → inglês), revisando o lado português.
- Não precisa programar.
- Para o Hands-on: o Essentials deste assunto.

## Recursos e planos (página de preços e ajuda oficial, lidas em 09/12/2026)

| Recurso | Gratuito sem conta | Gratuito com conta | Individual (pago) | Team ou superior |
|---|---|---|---|---|
| Tradução de texto | Sim (50.000 caracteres/mês) | Sim | 300.000/mês | 1 milhão ou ilimitado |
| Tradução de arquivo | Não ("Requisito: conta DeepL") | 1 por mês, até 5 MB, não editável | 3 por mês, até 30 MB | 20 ou mais |
| Formatos no gratuito | — | DOCX, PPTX, PDF, RTF, ODT, PNG, JPG | Todos da tabela | Todos |
| Glossário | Entradas guardadas no navegador (ajuda) | 1 glossário, 5 entradas por par (preços) | 1 glossário, 5 entradas | 5 × 1.000 ou ilimitado; importação CSV |
| Formalidade | Não | Não | Sim | Sim |
| Treino com os textos | Sim, "por um período limitado" | Sim | Não | Não |
| DeepL Write | 1.500 caracteres por vez | idem | 2.000 por vez (Write Pro é à parte) | Write Pro no Business |

Decisão: **todas as oficinas funcionam no plano gratuito com conta**. A formalidade e a importação de
CSV aparecem como desafio opcional ("se você tiver plano pago ou estiver no teste de 30 dias"). A
única tradução de arquivo do mês é usada **uma vez**, na Oficina 4; o resto usa a tradução de texto.
O teste grátis de 30 dias do Individual é opcional e pede meio de pagamento.

Preços em USD (a página não mostra reais): Individual US$ 10,49 por mês (mensal) ou US$ 8,74 (anual).

## Natureza e carga horária

- Autoinstrucional nas duas trilhas.
- Essentials: 100–130 min, 4 a 6 módulos de conteúdo + síntese (prompt-mestre Articulate).
- Hands-on: 90–120 min, 4 oficinas + Projeto Final (prompt-mestre Articulate). O prompt de pesquisa
  dizia 60–90 min; prevalece o prompt-mestre, mais recente (mesma decisão dos cursos de MCP).

## Escopo — fica fora

| Fica fora | Onde está |
|---|---|
| Tradução com ChatGPT, Claude, Gemini | Cursos de chat (aqui só como comparação, em um parágrafo) |
| Microsoft 365 Copilot e Gemini Workspace | Cursos próprios (aqui só o suplemento do DeepL no Word) |
| Redação jurídica e documentação clínica com IA | Cursos de área |
| DeepL Voice e voz em geral | Voz e Áudio com IA (aqui só uma menção) |
| API, CAT, administração, SSO, BYOK | Fora do público |
| Tradução juramentada | Só para delimitar: a versão oficial exige tradutor público (Lei 14.195/2021; CPC art. 192) |
| DeepL Agent, Translation Flow, memória de tradução | Menção como recurso de planos empresariais |

## Material-fonte

`Pesquisa Conteudo Onda 2/conteudo-bruto/deepl-essentials/ConteudoBruto_deepl-essentials.txt`
(09/12/2026, 83 fontes), mais os materiais baixados na mesma pasta: whitepaper de segurança, parecer
SOC 2, CSVs de exemplo de glossário, DUDH pt-BR, Lei 14.195/2021, Res. CNJ 615/2025, Recomendação
OAB 001/2024, estudos do arXiv e WMT25.

Limite do material-fonte: a interface com login não foi vista (verificação anti-robô no tradutor).
Os rótulos de telas logadas vêm da central de ajuda pt-BR, que é tradução automática com termos de
Portugal ("ficheiros", "transferir", "separador"). Rótulos vistos na interface sem login:
"Traduzir texto", "Traduzir arquivos", "Traduzir fala", "Detectar idioma", "Inverter idiomas de
origem e de destino", "Escreva ou cole o texto aqui.", "Dicionário", "Português (Brasil)",
"Português"; no Write: "Ferramentas de edição", "Somente correções", "Estilos", "Exibir
alterações", "Personalizações", "Regras de estilo", "Termos". Todo o resto vai para as pendências.

## Material de prática (criado pela equipe, fictício, em `materiais/`)

- `cp-07-2026-consulta-publica-en.docx` — documento de duas páginas, em inglês, com títulos, lista,
  tabela, números, data em formato americano e uma cláusula de dados. Menos de 5 MB e de 100.000
  caracteres: cabe no gratuito.
- `cp-07-2026-consulta-publica-en.md` — o mesmo texto, para copiar e colar na tradução de texto.
- `glossario-cp07-en-ptbr.csv` — cinco entradas (UTF-8, duas colunas), para importar (Team+) ou
  digitar à mão (gratuito).
- `traducao-para-revisar.md` — tradução simulada da seção 3, escrita pela equipe com seis erros
  plantados, e gabarito.
- `textos-para-classificar.md` — seis trechos fictícios para decidir o que pode ir ao DeepL gratuito,
  e gabarito.
