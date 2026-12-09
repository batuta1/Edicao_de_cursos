# deepl-essentials

Curso **DeepL: Tradução e Revisão de Documentos com IA** (catálogo `deepl-essentials`, Onda 3,
ranking 39; par Hands On produzido na mesma rodada), gerado em 09/12/2026 com a skill
`criar-ementa-curso` a partir do conteúdo bruto em
`Pesquisa Conteudo Onda 2/conteudo-bruto/deepl-essentials/` (prompt 14). Duas trilhas: Essentials
(128 min) e Hands-on (119 min). O Hands On é o último curso das trilhas T7, R3 e S3; o curso também
entra na J3.

## Produtos

| Arquivo | O que é |
|---|---|
| [ementa.md](ementa.md) | Ementa consolidada (247 min no total) |
| [roteiros/roteiro-essentials.md](roteiros/roteiro-essentials.md) | Roteiro final Essentials (Módulos 0–6), com sugestões de prints |
| [roteiros/roteiro-hands-on.md](roteiros/roteiro-hands-on.md) | Roteiro final Hands-on (preparação, 4 oficinas, Projeto Final, Parte dos Dez) |
| [roteiros/roteiro-articulate-essentials.md](roteiros/roteiro-articulate-essentials.md) | Versão Rise 360 do Essentials (breadcrumbs, cues `» IA:`, ▼▼▼/▲▲▲, "Mão na massa") |
| [roteiros/roteiro-articulate-hands-on.md](roteiros/roteiro-articulate-hands-on.md) | Versão Rise 360 do Hands-on, com os materiais embutidos e três desafios por oficina |
| [materiais/cp-07-2026-consulta-publica-en.docx](materiais/cp-07-2026-consulta-publica-en.docx) | Documento fictício de consulta pública (inglês, 2 páginas, 4,4 KB) para a tradução de arquivo |
| [materiais/cp-07-2026-consulta-publica-en.md](materiais/cp-07-2026-consulta-publica-en.md) | O mesmo texto para copiar, com a lista das armadilhas plantadas |
| [materiais/glossario-cp07-en-ptbr.csv](materiais/glossario-cp07-en-ptbr.csv) | Glossário de cinco entradas, CSV UTF-8 de duas colunas |
| [materiais/traducao-para-revisar.md](materiais/traducao-para-revisar.md) | Tradução simulada (escrita pela equipe) com seis erros e um desvio de glossário, e gabarito |
| [materiais/textos-para-classificar.md](materiais/textos-para-classificar.md) | Seis trechos fictícios para a decisão de envio, e gabarito |
| [carga-horaria/met-tabela.md](carga-horaria/met-tabela.md) | Tabela MET (cópia da skill) |
| [carga-horaria/carga-horaria-essentials.md](carga-horaria/carga-horaria-essentials.md) | 15 atividades, 128 min, 40% / 60% |
| [carga-horaria/carga-horaria-hands-on.md](carga-horaria/carga-horaria-hands-on.md) | 19 atividades, 119 min, 7% / 93% |

## Processo (não é entregável)

| Arquivo | O que é |
|---|---|
| [_processo/00-contornos.md](_processo/00-contornos.md) | Objeto base, quatro ações, públicos, planos, escopo, materiais |
| [_processo/01-v1-essentials.md](_processo/01-v1-essentials.md) | Versão 1.0 do Essentials |
| [_processo/01-v1-hands-on.md](_processo/01-v1-hands-on.md) | Versão 1.0 do Hands-on |
| [_processo/02-analise-essentials.md](_processo/02-analise-essentials.md) | Auditoria (nota 3/10), matriz E1–E11 |
| [_processo/02-analise-hands-on.md](_processo/02-analise-hands-on.md) | Auditoria (nota 2/10), matriz H1–H11 |

## Decisões de design

- **Quatro ações da tarefa observável** (traduzir o documento, manter a terminologia, manter o estilo,
  revisar com glossário), precedidas da **decisão de envio**: no gratuito, o DeepL usa os textos para
  treino, por isso privacidade vem antes do primeiro uso (Módulo 1; regra de ouro e Oficina 4).
- **Tudo no plano gratuito com conta.** Formalidade, importação de CSV e suplemento do Word só como
  desafio opcional. A única tradução de arquivo do mês é usada uma vez (Oficina 4); o Projeto Final
  usa a tradução de texto porque o arquivo traduzido no gratuito não é editável.
- **Um material neutro para quatro públicos:** a CP-07/2026, consulta fictícia de uma agência de
  produtos para a saúde (regulação, saúde, cláusula de dados e verbos normativos para o jurídico,
  formato de documento de escritório). Agência, país e números inventados; nada identifica pessoa real.
- **Gabaritos sem prever a saída do DeepL:** nenhuma tradução real foi feita (verificação anti-robô).
  Os gabaritos dizem o que conferir; a tradução com erros é declaradamente escrita pela equipe.
- **Fé pública como limite explícito** (Lei 14.195/2021, art. 27, §1º; CPC, art. 192): nota de uso no
  Projeto Final.
- **"Mão na massa" do Essentials com modelos, não prompts:** o DeepL não usa prompts; os modelos
  editáveis (ficha do ambiente, checklist de envio, parâmetros, glossário, envio de arquivo, registro
  de pós-edição, ficha de tradução) cumprem o papel do prompt-base do prompt-mestre.
- **Carga horária:** prevalece o prompt-mestre (Hands-on 90–120), não os 60–90 do prompt de
  pesquisa, como nos cursos de MCP. Corte proposto para 101 min em `carga-horaria-hands-on.md`.
- **Materiais conferidos:** o DOCX foi gerado sem bibliotecas externas, abriu no LibreOffice e virou
  PDF de duas páginas com títulos, lista e tabela (09/12/2026). O CSV tem cinco linhas em UTF-8.

## O que não foi verificado (pendente de validação humana)

1. **Rótulos das telas com login**, todos extraídos da ajuda pt-BR (tradução automática com termos de
   Portugal): `Glossários`, `+ Novo glossário`, `Criar um glossário manualmente`, `Continuar`,
   `Origem`/`Destino`, `Adicionar par de termos`, `Criar glossário`, `Nenhum definido`, seletor de
   glossário da barra de ferramentas, botões de iniciar e de baixar a tradução de arquivo, botão de
   login, `Word > Arquivo > Obter suplementos`. Vistos na interface sem login: "Traduzir texto",
   "Traduzir arquivos", "Traduzir fala", "Detectar idioma", "Inverter idiomas de origem e de
   destino", "Escreva ou cole o texto aqui.", "Dicionário", "Português (Brasil)", "Português"; no
   Write, "Ferramentas de edição", "Somente correções", "Exibir alterações".
2. **Glossário no gratuito com conta:** a ajuda diz que fica no navegador; a página de preços dá 1
   glossário com 5 entradas. Conferir onde fica e se exige login.
3. **Arquivo traduzido no gratuito:** "não editável" — conferir se dá para copiar o texto.
4. **Estilos do Write em português:** a ajuda do Write e a do suplemento do Word divergem (desafio 3
   da Oficina 3 registra o que o aluno encontrar).
5. **Saída real do DeepL** para a CP-07 (datas, separadores, glossário aplicado): não observada.
   Fazer uma passada completa do Hands-on com conta gratuita antes de gravar.
6. **Preços em USD** (09/12/2026), sem preço em reais; conferir na véspera.
7. **Alternativas:** o clique numa palavra para ver alternativas vem da ajuda; o rótulo não foi visto.

## Próximos passos (fora desta skill)

Carregar no Articulate o `promptArticulate.md` do projeto + `roteiros/roteiro-articulate-<trilha>.md`
→ gerar o curso → verificação visual → exportar SCORM → `revisar-curso-scorm`. Subir o
`cp-07-2026-consulta-publica-en.docx` como download no Rise (Hands-on, "Antes de Arregaçar as
Mangas").
