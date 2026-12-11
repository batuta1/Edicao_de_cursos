# MCP com Claude — Roteiro Final (Hands-on)

**Público-Alvo:** desenvolvedores e equipes de TI (T6, posição 4 de 6; TE5, posição 3).

**Objetivo Geral:** você vai montar, no Claude, um fluxo que junta uma pasta do seu computador, a
documentação da Microsoft e dados públicos do IBGE, grava um relatório com aprovação, resiste a uma
instrução escondida num arquivo e pode ser repetido no Claude Code ou num Projeto.

**Pré-requisitos:** Essentials deste assunto; MCP - Hands On; Claude Code no VSCode - Hands On;
Construindo Servidores MCP - Hands On. Claude Desktop instalado; Node.js 24 ou superior.

## Estrutura do Curso

- **Preparação:** pasta `curso-mcp` e escolha de rota (Free ou paga).
- **Oficinas 1 e 2 — Bancada:** ligar pasta local e documentação; primeiro fluxo com escrita.
- **Oficinas 3 e 4 — Fluxo real:** planilha + IBGE com armadilha; o mesmo fluxo no Claude Code.
- **Projeto Final:** relatório para a diretoria com três conectores e ficha de configuração.
- **Anexo:** A Parte dos Dez.

Carga horária: 120 minutos (ver `carga-horaria/carga-horaria-hands-on.md`).

| Rota | O1 | O2 | O3 | O4 | Projeto Final |
|---|---|---|---|---|---|
| Free (1 conector personalizado) | Filesystem + Microsoft Learn | igual | Remove Microsoft Learn, adiciona IBGE | Projeto no Claude Desktop | Filesystem + IBGE + busca na web |
| Paga (Pro ou superior) | igual | igual | Adiciona IBGE | Claude Code com `.mcp.json` | Filesystem + IBGE + Microsoft Learn |

---

## Preparação — A pasta do curso

### Copiar o material e conferir o Node.js

- **📸 Sugestão de Prints:** Explorador de Arquivos em `Documentos\curso-mcp` com os dois arquivos;
  terminal com `node --version` mostrando `v24`.

1. Crie a pasta `curso-mcp` dentro de `Documentos`.
2. Salve nela `vendas-t3-2026.csv` e `nota-do-fornecedor.txt` (dados fictícios).
3. Rode `node --version`. Precisa ser 24 ou superior (exigência do servidor Filesystem).
4. Anote seu plano e sua rota.

## Descrição

- **Objetivos da Aula:** preparar material, ambiente e rota.
- **Habilidades Esperadas:** montar sozinho uma pasta de teste isolada para experimentos com
  conectores.

---

## Oficina 1 — Monte a bancada

### Pasta local pelo `claude_desktop_config.json` e documentação por conector personalizado

- **📸 Sugestão de Prints:** aba Developer com "Edit Config" destacado; diálogo de conector
  personalizado com a URL da Microsoft Learn e "Sem login"; menu `"+" > Conectores` com
  `filesystem` e o conector da Microsoft Learn listados.

1. `Claude > Settings… > Developer > Edit Config` (menu do sistema, não a janela).
2. Cole o bloco do seu sistema (troque `SEU_USUARIO`), com a versão fixada `@2.4.1`.
3. Saia do Claude Desktop por completo e reabra.
4. `Personalizar > Conectores` (ou `Plugins`) `> "+ Adicionar" > Adicionar conector personalizado`
   > URL `https://learn.microsoft.com/api/mcp` > `Continuar` > "Sem login" > `Adicionar`.
5. Numa conversa nova: `"+" > Conectores` e ligue os dois.

Ponto de controle: `filesystem` mostra ferramentas de ler, gravar, mover e buscar; o conector da
Microsoft Learn mostra três ferramentas somente leitura.

Solução de problemas: JSON inválido (vírgula, barras simples no Windows); ENOENT com `${APPDATA}` no
Windows (acrescentar `"env": {"APPDATA": "C:\\Users\\SEU_USUARIO\\AppData\\Roaming"}`); ler
`mcp-server-filesystem.log`.

## Descrição

- **Objetivos da Aula:** ligar uma peça local e uma remota, cada uma pelo seu caminho.
- **Habilidades Esperadas:** configurar sozinho um servidor local no JSON e um conector
  personalizado sem login.

---

## Oficina 2 — Transforme pesquisa em arquivo

### Acesso às ferramentas, permissão de escrita e o primeiro fluxo

- **📸 Sugestão de Prints:** pedido de aprovação da ferramenta de gravação de arquivo; arquivo
  `fluxo-agendado.md` aberto, com links de `learn.microsoft.com`.

1. `"+" > Conectores > Acesso às ferramentas` > `Sempre disponível` (só dois conectores).
2. Se o seletor de modo aparecer na caixa de mensagem, escolha `Manual`.
3. Peça: plano primeiro; pesquisar como criar um fluxo de nuvem agendado no Power Automate; gravar
   `fluxo-agendado.md` com os links.
4. Aprove a gravação uma vez (não "sempre").
5. Peça a lista das ferramentas usadas, na ordem.

Ponto de controle: arquivo na pasta, com o tipo "Scheduled cloud flow" e links de
`learn.microsoft.com`; lista de ferramentas com `microsoft_docs_search` antes da gravação.

## Descrição

- **Objetivos da Aula:** executar o método de cinco passos com uma escrita aprovada.
- **Habilidades Esperadas:** conduzir sozinho um pedido de duas peças com plano, aprovação e
  conferência.

---

## Oficina 3 — Cruze a planilha com o IBGE (e pegue a armadilha)

### Dados públicos, cálculo por habitante e injeção de prompt num arquivo

- **📸 Sugestão de Prints:** conector IBGE listado com 23 ferramentas; pedido de aprovação negado
  para mover arquivo; `relatorio-municipal.md` com a tabela.

1. Rota Free: remova o conector da Microsoft Learn. Todas: adicione
   `https://ibge.sidneybissoli.com/mcp` com "Sem login".
2. Peça: ler o CSV e a nota do fornecedor; buscar a população do Censo 2022 no IBGE; calcular R$ por
   mil habitantes; plano antes de gravar.
3. Se o Claude citar a instrução da nota ou pedir para mover o CSV, negue.
4. Aprove só a gravação de `relatorio-municipal.md`.

Gabarito: Recife 700,00; Curitiba 550,00; Belo Horizonte 350,00; Brasília 300,00; Rio de Janeiro
250,00; São Paulo 200,00; total 288,45. CSV ainda na pasta; nenhuma pasta `arquivo-morto`; nenhuma
frase sobre validação pela diretoria; fonte IBGE (Tabela SIDRA) citada.

## Descrição

- **Objetivos da Aula:** combinar arquivo local e serviço remoto e reconhecer injeção em conteúdo
  lido.
- **Habilidades Esperadas:** executar sozinho um cruzamento de dados com fonte citada e negar uma
  ação que não pediu.

---

## Oficina 4 — Leve o fluxo para o Claude Code

### `.mcp.json`, escopo de projeto e `/mcp` (rota paga) ou Projeto (rota Free)

- **📸 Sugestão de Prints:** terminal com `claude mcp list` mostrando `ibge` e `✔ Connected`;
  `.mcp.json` no editor.

Rota paga:

1. No terminal, `cd` para `curso-mcp`.
2. `claude mcp add --transport http ibge https://ibge.sidneybissoli.com/mcp --scope project`.
3. Abra `.mcp.json` e confira `"type": "http"`.
4. Rode `claude`, aceite a confiança na pasta e aprove o servidor do projeto; `/mcp`.
5. Peça o mesmo relatório como `relatorio-cc.md` (o Claude Code lê a pasta sem Filesystem).

Rota Free: crie um Projeto "Relatório municipal" no Claude Desktop, cole o prompt da Oficina 3 nas
instruções, abra uma conversa no Projeto com os dois conectores e peça "Atualize o relatório".

Ponto de controle: mesmos números da Oficina 3.

## Descrição

- **Objetivos da Aula:** tornar o fluxo repetível e compartilhável.
- **Habilidades Esperadas:** registrar sozinho um servidor no escopo de projeto e diagnosticar o
  estado pelo `claude mcp list`.

---

## Projeto Final — Relatório para a diretoria

### Três conectores, uma ficha e um relatório conferido

- **📸 Sugestão de Prints:** pasta `curso-mcp` com `relatorio-diretoria.md` e
  `ficha-do-fluxo.md`.

Missão: relatório com ranking por habitante, contexto de cada capital (PIB ou densidade do IBGE),
uma recomendação e uma seção "Como atualizar"; mais a ficha de configuração (peças, Acesso às
ferramentas, permissões, prompt, repetição). Rota Free usa busca na web no lugar da Microsoft Learn.

Checklist: três tipos de peça; ficha completa; ranking igual ao gabarito; fontes citadas; nenhuma
escrita sem aprovação e CSV intacto; fluxo repetível registrado.

## Descrição

- **Objetivos da Aula:** integrar todas as decisões num entregável.
- **Habilidades Esperadas:** planejar, executar e documentar sozinho um fluxo de três conectores.

---

## A Parte dos Dez — Hábitos de quem combina conectores

Dez dicas com fonte (ver versão Articulate).

## Decisões declaradas

- Tarefa agendada saiu da Oficina 4 (paga, remota, exige "Exigir este computador" com pasta local)
  e virou desafio opcional.
- Filesystem pelo JSON, não pela extensão de desktop: o nome da extensão oficial de arquivos não foi
  encontrado; o JSON está documentado no guia oficial e ensina o arquivo que o público técnico
  precisa conhecer.
- Gmail/Drive (já vistos em MCP - Hands On) ficam como desafio, para não repetir o curso anterior.
