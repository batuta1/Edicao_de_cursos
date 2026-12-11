# DeepL — Roteiro Final (Essentials)

**Público-Alvo:** profissionais de escritório, gestores e servidores públicos que lidam com
documentos em outro idioma (T7); advogados e departamentos jurídicos (J3); servidores de órgãos de
regulação que leem normas e consultas estrangeiras (R3); profissionais de saúde que se comunicam com
pacientes e equipes (S3).

**Objetivo Geral:** capacitar o participante a decidir o que pode ser enviado ao DeepL, a traduzir
textos e documentos na variante brasileira do português, a manter a terminologia com glossários e a
revisar a tradução antes de usá-la, reconhecendo o que a ferramenta não substitui. Produto final:
uma ficha de tradução para um documento real de consulta pública (fictício).

**Pré-requisitos:** usar um assistente de IA no dia a dia (trilha T1); ler o idioma de origem dos
exercícios (inglês) o bastante para conferir uma tradução frase a frase. Nenhum conhecimento de
programação.

## Estrutura do Curso

- **Nível 0 — Preparação:** Módulo 0 (o que é o DeepL, planos e primeiro acesso).
- **Nível 1 — Antes do primeiro uso:** Módulo 1 (o que pode ser enviado).
- **Nível 2 — Traduzir com controle:** Módulos 2 (texto e variante), 3 (glossários e estilo) e 4
  (documentos).
- **Nível 3 — Revisar:** Módulo 5 (pós-edição e DeepL Write).
- **Síntese:** Módulo 6.
- **Material de prática:** `materiais/` (CP-07/2026 fictício, glossário, tradução para revisar,
  textos para classificar).

Carga horária: 128 minutos (ver `carga-horaria/carga-horaria-essentials.md`).

Fio condutor: a distinção entre versão gratuita (os textos são usados para treino) e planos pagos é
plantada no Módulo 0 e retomada nos Módulos 1 (decisão de envio), 4 (envio de arquivos) e 6. A
variante "Português (Brasil)" é plantada no Módulo 2 e retomada no Módulo 5 (termos de Portugal como
erro de revisão). A ideia de que o glossário não é "localizar e substituir" é plantada no Módulo 3 e
retomada no Módulo 5 (conferir termos flexionados).

> Nota de rótulos: os nomes marcados com [conferir] vêm da central de ajuda pt-BR, que é tradução
> automática com termos de Portugal; não foram vistos na interface brasileira (ver README).

---

## Módulo 0 — Ponto de Partida: Tradução Automática e o DeepL

### O que é o DeepL e onde ele funciona

- **📸 Sugestão de Prints:** página `deepl.com/pt-BR/translator` sem login, com as abas "Traduzir
  texto", "Traduzir arquivos" e "Traduzir fala" destacadas no topo e o seletor de idioma de destino
  aberto, mostrando "Português (Brasil)" e "Português".

Tradução automática é a tradução feita por software, sem tradutor humano no momento da tradução. O
DeepL é um serviço desse tipo, da empresa alemã DeepL SE (Colônia), lançado em 28/08/2017. Segundo
a ajuda oficial, o modelo atual é um modelo de linguagem de grande dimensão (LLM) próprio,
"especializado em traduções". Analogia: um primeiro rascunho produzido por um assistente muito
rápido, que ainda precisa de revisão.

Produtos que interessam ao curso: o **Tradutor** (texto, arquivos e imagens), os **glossários**, o
**grau de formalidade** e o **DeepL Write** (revisão na mesma língua). Plataformas: site, apps para
Windows e Mac, apps para Android e iOS, extensões para Chrome, Edge e Firefox, suplementos para Word,
Outlook e PowerPoint. Outros produtos (DeepL Voice, DeepL Agent, API) ficam fora do curso.

| Recurso | Gratuito | Individual (pago) | Team ou superior |
|---|---|---|---|
| Texto por mês | 50.000 caracteres | 300.000 | 1 milhão por usuário ou ilimitado |
| Arquivos por mês | 1, até 5 MB, com conta, não editável | 3, até 30 MB | 20 ou mais |
| Glossários | 1, com 5 entradas por par | 1, com 5 entradas | 5 × 1.000 entradas ou ilimitado |
| Formalidade | Não | Sim | Sim |
| Textos usados para treino | Sim, "por um período limitado" | Não | Não |

Preço do Individual na página brasileira (09/12/2026): US$ 10,49 por mês, ou US$ 8,74 por mês com
cobrança anual; não há preço em reais. Teste grátis de 30 dias no Individual e no Team, com meio de
pagamento. Os planos antigos (Starter, Advanced, Ultimate) não são mais vendidos, mas ainda aparecem
na ajuda.

### Pílula Hands-on (7 min)

Abrir `deepl.com/pt-BR/translator`, localizar as abas "Traduzir texto" e "Traduzir arquivos", abrir o
seletor de idioma de destino e encontrar "Português (Brasil)". Criar conta é opcional no Essentials
(nenhum exercício a exige) e necessário no Hands-on (glossário e arquivo). Critério: as duas opções de português localizadas e anotadas.

> Solução de Problemas: se o site pedir uma verificação de segurança ("Verificando se a conexão é
> segura"), ela deve ser respondida pelo próprio participante; é um controle do site, não um erro.

## Descrição

- **Objetivos da Aula:** apresentar o que é tradução automática, os produtos e as plataformas do
  DeepL e a diferença entre o plano gratuito e os pagos.
- **Habilidades Esperadas:** localizar sozinho o tradutor, as abas e a opção "Português (Brasil)", e
  dizer o que o próprio plano permite.

---

## Módulo 1 — O que Pode Ser Enviado ao DeepL

### Gratuito × pago: o que acontece com o texto

- **📸 Sugestão de Prints:** tabela comparativa da página `deepl.com/pt-BR/pro` com a linha "Sem
  treinamento com os dados" destacada (X na coluna gratuita, ✓ nas pagas).

A política de privacidade é explícita quanto à versão gratuita: "Processamos os conteúdos que você
carrega e suas traduções ou versões melhoradas por um período limitado a fim de treinar nossas redes
neurais e melhorar nossos algoritmos." A mesma política orienta que textos com dados pessoais exigem
assinatura Pro. Nos planos pagos, os textos "não serão armazenados permanentemente" e não são usados
para treinar. Metadados de documentos são excluídos após 14 dias.

Há contradições entre páginas oficiais (o artigo de infraestrutura diz que o texto "não é
armazenado", sem distinguir planos). Para o curso, vale a regra mais restritiva: **no gratuito, o
texto pode ser usado para treino**. A política não menciona a LGPD.

### Regras brasileiras que pesam sobre a decisão

- **Judiciário:** a Res. CNJ 615/2025, art. 19, §3º, IV, veda IA generativa externa com documentos
  sigilosos ou sob segredo de justiça, "salvo quando devidamente anonimizados na origem" ou com
  mecanismos que garantam a proteção.
- **Advocacia:** a Recomendação OAB 001/2024 tem como pilares legislação aplicável, confidencialidade
  e privacidade, prática ética e comunicação sobre o uso de IA.
- **Fé pública:** pela Lei 14.195/2021, art. 27, §1º, "Nenhuma tradução terá fé pública se não for
  realizada por tradutor e intérprete público". O CPC, art. 192, exige versão por tradutor
  juramentado para juntar documento estrangeiro aos autos. O DeepL serve para compreender e para
  rascunho de trabalho; não produz tradução oficial.
- **Anonimizar:** trocar nomes, CPF, endereços, números de processo e de prontuário por marcadores
  ([NOME], [CPF]) antes de traduzir.

### Pílula Hands-on (6 min)

Classificar os seis trechos de `materiais/textos-para-classificar.md` em "pode ir", "pode ir depois
de anonimizar" ou "não pode ir". Critério: 5 ou 6 acertos pelo gabarito; T2 (prontuário) e T3
(segredo de justiça) obrigatoriamente como "não pode ir".

## Descrição

- **Objetivos da Aula:** expor o tratamento dos textos em cada plano, as regras do CNJ e da OAB e o
  limite da fé pública.
- **Habilidades Esperadas:** decidir, antes de colar, se um texto pode ir ao DeepL gratuito e
  anonimizá-lo quando necessário.

---

## Módulo 2 — Traduzir Texto na Variante Certa

### Tradutor de texto passo a passo

- **📸 Sugestão de Prints:** "Traduzir texto" com a caixa da esquerda preenchida, o seletor de origem
  em "Detectar idioma", o destino em "Português (Brasil)" e o painel "Dicionário" aberto à direita.

1. Abrir `DeepL > Traduzir texto`.
2. Colar o texto na caixa da esquerda ("Escreva ou cole o texto aqui.").
3. Deixar a origem em "Detectar idioma" ou escolher o idioma.
4. Escolher o destino "Português (Brasil)".
5. Clicar numa palavra da tradução para ver **alternativas** [conferir rótulo]; usar o
   "Dicionário" para termos isolados (nem toda combinação de idiomas tem dicionário).

Variante: como origem, o DeepL não distingue variantes do português; como destino, separa
"Português (Brasil)" de "Português" (todas as variedades exceto o brasileiro). Escolher só
"Português" produz vocabulário de Portugal ("ficheiro", "equipa", "utilizador").

Formalidade: o menu de grau de formalidade escolhe tratamento formal ou informal ("o senhor" ×
"você") em idiomas como português (variantes brasileira e portuguesa), espanhol, francês e alemão.
É recurso dos planos pagos; na versão gratuita não aparece.

### Pílula Hands-on (6 min)

Traduzir a frase "Download the file and share it with your team." para "Português (Brasil)" e depois
para "Português". Critério: duas diferenças de vocabulário anotadas (esperado: "arquivo" ×
"ficheiro", "equipe" × "equipa", "baixar" × "transferir").

## Descrição

- **Objetivos da Aula:** demonstrar a tradução de texto, a escolha da variante, alternativas,
  dicionário e formalidade.
- **Habilidades Esperadas:** traduzir um trecho para pt-BR e reconhecer, sozinho, termos de
  Portugal numa tradução.

---

## Módulo 3 — Glossários: a Terminologia da Casa

### O que é e o que não é um glossário

- **📸 Sugestão de Prints:** tela de criação de glossário com "Origem" e "Destino" preenchidos
  ("marketing authorisation holder" → "detentor do registro") e o botão "Adicionar par de termos".

Glossário é a lista de termos com a tradução obrigatória. Não é "localizar e substituir": "As
entradas do glossário são automaticamente adaptadas para se adequarem às regras gramaticais do idioma
de destino", e "não há necessidade de inserir formas no plural". Analogia: a lista de termos que
todos os revisores de uma equipe seguem.

Regras oficiais: cada entrada é única e sem traduções alternativas; incluir termos da marca, do
setor, do público e termos que não devem ser traduzidos; variantes (como o português brasileiro) só
no lado de destino.

| Plano | Glossários | Entradas por par | Importar CSV | Onde fica (ajuda) |
|---|---|---|---|---|
| Gratuito | 1 | 5 | Não | No navegador ("não podem ser utilizadas em outro browser") |
| Individual | 1 | 5 | Não | Na conta |
| Team | 5 | 1.000 | Sim | Na conta, compartilhável |
| Business/Enterprise | Ilimitados | Ilimitadas | Sim | Na conta |

### Criar manualmente (ajuda pt-BR)

`DeepL > Traduzir texto > Glossários [conferir] > + Novo glossário > Criar um glossário manualmente >
Continuar` → nome → combinação de idiomas (inglês → Português (Brasil)) → termo em "Origem",
tradução em "Destino" → "Adicionar par de termos" → "Criar glossário". Para aplicar, selecionar o
glossário na barra de ferramentas do tradutor; "Nenhum definido" desliga.

Estilo além dos termos: regras de estilo (Team: 5 listas), memória de tradução (Business) e perfis
de estilo fazem parte do Customization Hub dos planos de equipe; ficam como referência.

### Pílula Hands-on (6 min)

Escolher, no texto de `materiais/cp-07-2026-consulta-publica-en.md`, cinco termos para um glossário
EN → pt-BR, respeitando o limite do gratuito. Critério: cinco entradas únicas, sem plural, incluindo
ao menos um termo que não se traduz (Northbridge Health Products Authority). Referência:
`materiais/glossario-cp07-en-ptbr.csv`.

## Descrição

- **Objetivos da Aula:** explicar o funcionamento do glossário, seus limites por plano e o
  procedimento de criação e aplicação.
- **Habilidades Esperadas:** montar um glossário de cinco entradas válido e aplicá-lo a uma
  tradução.

---

## Módulo 4 — Traduzir Documentos Inteiros

### Tradução de arquivo

- **📸 Sugestão de Prints:** aba "Traduzir arquivos" com o DOCX carregado, o destino "Português
  (Brasil)" e o seletor de glossário aberto na barra de ferramentas.

Procedimento (ajuda pt-BR): `DeepL > Traduzir arquivos` → selecionar ou arrastar o arquivo →
escolher o(s) idioma(s) de destino → (opcional) glossário, formalidade → iniciar a tradução → baixar
[conferir os rótulos dos botões]. "O arquivo traduzido manterá a formatação, as imagens e as fontes
originais", mas "diferenças no comprimento das palavras podem causar alterações no layout".

| Formato | Gratuito (com conta) | Individual / Team |
|---|---|---|
| Word (.docx), PowerPoint (.pptx), PDF | 5 MB e 100.000 caracteres | 30 MB e 1 milhão |
| Excel (.xlsx), TXT, HTML | Indisponível | 20 MB (xlsx), 1 MB (txt), 5 MB (html) |
| RTF, ODT | 5 MB | 30 MB |
| PNG, JPG | 3 MB | 10 MB |

Cuidados: no gratuito, "seus arquivos traduzidos não serão editáveis"; cada idioma de destino conta
uma tradução da cota mensal; traduções não usadas não passam para o mês seguinte; PDF escaneado
perde qualidade ("tente carregar o documento original"); arquivos com idiomas de origem diferentes
devem ir sem idioma de origem fixado; até cinco glossários por tradução de arquivo. Retomando o
Módulo 1: enviar um arquivo no gratuito é enviar o conteúdo inteiro para processamento com treino.

Outras portas: app de desktop (Windows 10 64 bits ou macOS 15; atalho Ctrl+C+C ou ⌘+C+C traduz o
texto copiado; Ctrl+C sozinho não envia nada) e suplemento do Word (Word 2019 ou posterior no
Windows, exceto Office 2019 Volume/Professional Plus; Word 2016 ou posterior no Mac; Microsoft 365;
Word para a web). No Word, glossário e "Traduzir o documento inteiro" exigem plano pago, e o
documento traduzido é salvo como nova cópia.

### Pílula Hands-on (6 min)

Decidir quais destes arquivos traduzem no plano gratuito: PDF de 8,4 MB; XLSX de 1 MB; DOCX de 2 MB
com 50.000 caracteres; TXT de 20 KB. Critério: só o DOCX; justificativa pela tabela.

## Descrição

- **Objetivos da Aula:** demonstrar a tradução de arquivo, os formatos e limites, os cuidados com PDF
  e as portas de entrada (desktop e Word).
- **Habilidades Esperadas:** escolher o formato e o caminho certos para traduzir um documento dentro
  do próprio plano.

---

## Módulo 5 — Revisar: Pós-edição e DeepL Write

### Pós-edição

- **📸 Sugestão de Prints:** documento original e tradução lado a lado, com uma frase marcada em
  amarelo e a anotação "número trocado".

Pós-edição é a revisão humana de uma tradução automática para chegar à qualidade exigida; a ISO
18587:2017 trata da pós-edição completa ("full, human post-editing"). A revisão compara três coisas:
o original, a tradução e o glossário. Erros típicos a procurar: números e datas (11/04/2026 em
formato americano é 4 de novembro), separadores (1,250 = 1.250), negações perdidas, frases omitidas,
falsos cognatos ("eventually" = "por fim"), nomes próprios traduzidos, verbos normativos ("shall",
"should", "may") e termos de Portugal (retomando o Módulo 2). Retomando o Módulo 3: o glossário
adapta a gramática, então o termo pode aparecer no plural ou flexionado e continuar correto.

### DeepL Write

- **📸 Sugestão de Prints:** `deepl.com/pt-BR/write` com texto em português, "Ferramentas de edição"
  aberto em "Somente correções" e "Exibir alterações" ligado.

O Write corrige e reescreve **na mesma língua**; não compara com o original e, por isso, não
substitui a pós-edição. Aceita português e português (brasileiro). Limites: 1.500 caracteres por vez
sem conta; 2.000 para assinantes do Tradutor Pro (o Write Pro é contratado à parte). Os estilos
("simples", "Business", "Académico", "Coloquial") e tons têm informação conflitante para o português
entre artigos da ajuda; a formalidade no Write existe só para alemão.

Comparação: assistentes gerais (ChatGPT, Claude, Gemini) também traduzem; estudos independentes
(Jiao et al., 2023; estudo de 2025 com relatos de bugs) mostram resultados variáveis, e nenhum avalia
DeepL em português do Brasil jurídico ou de saúde. As páginas do DeepL que se dizem "mais precisas"
são da fabricante.

### Pílula Hands-on (6 min)

Ler a seção 2 de `materiais/traducao-para-revisar.md` contra o original e marcar os erros. Critério:
encontrar o número trocado (1.520) e o falso cognato ("Eventualmente").

## Descrição

- **Objetivos da Aula:** expor o processo de pós-edição, os erros típicos e o papel e os limites do
  DeepL Write.
- **Habilidades Esperadas:** revisar uma tradução frase a frase contra o original e o glossário e
  usar o Write só para a forma.

---

## Módulo 6 — Síntese e Aplicação Integrada

### Ficha de tradução do CP-07/2026

- **📸 Sugestão de Prints:** ficha preenchida, com as seis linhas da tabela de critérios marcadas.

Atividade integradora (6 min): preencher a ficha para o documento `materiais/cp-07-2026-consulta-
publica-en.docx`: (1) pode ir ao DeepL gratuito? por quê; (2) caminho (texto ou arquivo) e plano;
(3) idioma de destino; (4) cinco entradas do glossário; (5) três pontos de revisão prioritários;
(6) frase de uso ("tradução de trabalho, sem fé pública").

| Critério | Atendido? |
|---|---|
| Decisão de envio justificada pela política (gratuito treina) | |
| Caminho compatível com o plano (DOCX, menos de 5 MB, 1 por mês) | |
| Destino "Português (Brasil)" | |
| Glossário com cinco entradas válidas e um termo não traduzível | |
| Três pontos de revisão entre os erros típicos do Módulo 5 | |
| Frase de uso que exclui fé pública | |

Autoavaliação (4 min) pelos critérios.

## Descrição

- **Objetivos da Aula:** integrar decisão de envio, tradução, glossário e revisão num único plano.
- **Habilidades Esperadas:** planejar sozinho a tradução de um documento de trabalho, do envio à
  revisão.

---

## Encerramento

O curso preparou o participante para usar o DeepL como ferramenta de trabalho: decidir o que pode
ser enviado, traduzir na variante brasileira, fixar a terminologia com glossário e revisar antes de
usar. Recomenda-se aplicar a ficha a cada documento novo até que a decisão e a revisão se tornem
hábito.

Para aprofundar: DeepL - Hands On, que executa a ficha de ponta a ponta no CP-07/2026; DeepL Academy
(vídeos sobre glossários); a ISO 18587 para quem revisa com frequência.

> **Síntese:** o DeepL entrega o primeiro rascunho; a decisão de envio, a terminologia e a revisão
> continuam sendo do profissional.

## Achados da auditoria sem correção completa (decisões declaradas)

- **E11 (comparação com assistentes):** reduzida a um parágrafo no Módulo 5, por estar fora do
  escopo; os cursos de chat cobrem o tema.
- **Rótulos com login:** não vistos na interface (verificação anti-robô); mantidos da ajuda e marcados
  [conferir].
