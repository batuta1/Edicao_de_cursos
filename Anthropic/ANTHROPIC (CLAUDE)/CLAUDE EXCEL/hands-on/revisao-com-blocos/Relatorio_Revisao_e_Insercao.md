# Relatório — Claude Excel Hands-On: revisão de texto + inserção de blocos

**Pacote final:** `Cursos/Anthropic/claude-excel-hands-on/scorm/v2/ClaudeExcel_handsOn-FINAL-com-blocos-v2.zip`
(cópia em `saidas/`). Base: `scorm/v1/ClaudeExcel_handsOnRevisado` (título antigo "Claude Excel {Hands-On} v3", 3 lições).

**Título padronizado:** "Claude Excel {Hands-On} v3" → **"Claude Excel - Hands On"** (padrão `<Nome> - Hands On` dos nossos cursos e nome já usado na plataforma). Trocado com `retitular_legacy.py` nos 6 lugares em que aparece: `course.title`, `course.exportSettings.title`, `<title>` do `index.html`, os 2 `<title>` do `imsmanifest.xml` e `getCourseTitle()` do `scormdriver/preloadIntegrity.js`. O script confere que só esses 3 arquivos mudaram e que o título antigo não sobrou em nenhum. Comparando os JSONs, só os 2 campos de título mudaram (o `validar.py` acusa a mudança fora dos blocos, como esperado). No navegador, a capa e o menu mostram o título novo e o curso abre normalmente. A versão com o título antigo está em `_rodada1/`.
Data: 19/11/2026.

## 1. Material-fonte e mapeamento

Fonte: `Cursos/Anthropic/claude-excel-hands-on/base/roteiros/Roteiro_Articulate360_ClaudeParaExcel_Hands-on.md` (e o PDF).

| Lição do curso | Módulos do roteiro |
|---|---|
| 1. Diagnóstico e Limpeza | Módulo 1 (diagnóstico) + Módulo 4 (normalização de texto) |
| 2. Cruzamento e Classificação | Módulo 2 (busca) + Módulo 3 (SES) |
| 3. Mini-Dashboard | Módulo 5 (síntese) |

O curso inverte a ordem do roteiro (Módulo 4 vem antes do 2 e do 3). Isso quebrava referências de linha e coluna, corrigidas abaixo.

## 2. Revisão de texto (fase A)

**90 campos alterados** (lição 1: 35, lição 2: 46, lição 3: 9). `validar_estrutura.py`: estrutura preservada nas 3 lições, e a contagem bate com os mapas em `faseA/revisao_textos/`.

### Erros técnicos corrigidos (o exercício não funcionava como escrito)

- **Funções que não existem no Excel em português:** `TIRAR.ESPAÇOS` → `ARRUMAR`; `SUBS` → `SUBSTITUIR`; IFS/SWITCH/XLOOKUP apresentados como SES/PARÂMETRO/PROCX, com o nome em inglês entre parênteses. Nomes conferidos na documentação da Microsoft (pt-BR).
- **Fórmulas misturando nomes em PT com vírgula** (`PROCV(A2,…,FALSO)`, `CONT.SE(…,"Premium")`): agora usam ponto e vírgula, e a versão em inglês aparece separada.
- **A coluna H tinha dois usos** (problemas do diagnóstico e depois Nome_Limpo): o diagnóstico agora é registrado numa aba **Diagnóstico**.
- **ID 107 de Vendas:** com a ordem do curso, o cliente 107 (João Pedro) já existe em Clientes. O "Não encontrado" só aparecia porque o intervalo `$A$2:$A$7` estava curto demais. A venda passou a ser do **ID 109** e os intervalos foram para `$A$2:$A$10`.
- **Intervalos que não cobriam as linhas novas:** H3:H9 → H2:H10; G7 → G10; validação dos nomes por linha (H7 era o Eduardo, não a Fernanda).
- **Dashboard com "8 clientes, linhas 2 a 9"**, mas a base tinha 9 linhas (o 102 duplicado): a missão agora começa excluindo a linha duplicada, que era o último problema do diagnóstico. Isso deixa a base coerente, e os valores esperados entram no texto (8; R$ 298.000; R$ 37.250; 1 Premium; 1 Em risco; top 3 Carlos, Marcos e Ana).
- **O Excel converte sozinho "2021-07-22" e "R$ 33.000"**, e os erros propositais sumiam: o texto agora manda digitá-los com apóstrofo.
- **Afirmações falsas sobre o Excel:**
  - "Inativo ≠ inativo": a comparação não diferencia maiúsculas.
  - "Clientes com C maiúsculo": o nome de aba também não diferencia.
  - "TIRAR.ESPAÇOS por fora": a ordem das duas funções não muda o resultado.
  - "Receita em texto → tudo Em risco": é o contrário, porque texto conta como maior que qualquer número e vira "Premium".
  - `#N/A` → `#N/D`.
- **"Apague a coluna B se quiser":** isso quebraria as lições seguintes, que usam as colunas nas posições atuais. Agora o texto manda manter a coluna B.
- **"Não existe resposta errada no Claude":** trocado por "revise o pedido e confira sempre o resultado".
- **"Ele não lê arquivos":** o claude.ai aceita anexos. O texto agora explica por que colar a amostra é melhor neste exercício.

### Texto

- Aberturas genéricas trocadas pelo conteúdo do roteiro: por que diagnosticar antes, join, ordem de prioridade no SES.
- Objetivos com a fórmula padrão "Ao final desta lição, você será capaz de:".
- Fechamento com o ciclo do roteiro e os próximos passos concretos (FILTRO, CLASSIFICAR, ÚNICO, Power Query, VBA).

## 3. Inserções (fase B) — 16 blocos

| Lição | Onde | Bloco | Por quê |
|---|---|---|---|
| 1 | antes do 1º Continue | Destaque ⚠️ idioma do Excel | É a causa nº 1 de #NOME? no curso |
| 1 | fim da seção de diagnóstico | Questão: "R$ 33.000" como texto | Checkpoint do Módulo 1 do roteiro |
| 1 | depois da curiosidade técnica | HTML "A fórmula, de dentro para fora" | Diagrama 4.2 do roteiro, interativo |
| 1 | fim da lição | Continue + título + questão sobre o #REF! | Checkpoint do Módulo 4 |
| 2 | depois da introdução ao cruzamento | Parágrafo + abas PROCV / PROCX / ÍNDICE+CORRESP | Tela 2.3 do roteiro |
| 2 | fim da seção de busca | Questão sobre a posição da coluna no PROCX | Checkpoint do Módulo 2 |
| 2 | depois da dica do SES | HTML: simulador da ordem das condições no SES | Mostra o Marcos saindo "Premium" quando a regra de Inativo fica no fim |
| 2 | fim da lição | Continue + título + questão SE / SES / PARÂMETRO | Checkpoint do Módulo 3 |
| 3 | antes do passo a passo | HTML: mapa do treino_claude.xlsx | Diagrama 5.2 do roteiro (quais abas e colunas o Dashboard lê) |
| 3 | depois do ponto de controle | HTML checklist com os 8 critérios + Continue travado | Checklist final 5.8 do roteiro |

Os HTMLs ficam em `html/` e os roteiros de inserção em `trabalho/roteiros/`. Todos são autocontidos, nas cores do curso (`#152f4d`).

## 4. Validações

- `validar_estrutura.py` (fase A): estrutura OK, 90 campos alterados.
- `validar.py` (fase B): **APROVADO**. Só houve inserção, os 16 blocos seguem os modelos e há 379 IDs, todos únicos.
- Empacotamento: o pacote está no **formato antigo do Rise** (curso dentro do `index.html`, sem `runtime-data.js`), que o `empacotar.py` da skill não suporta. Usei `empacotar_legacy.py`, que troca só o Base64 do `index.html`, confere o round-trip e garante que as outras 74 entradas saem idênticas.
- `verificar_scorm.py`, rodado numa cópia-sombra com `runtime-data.js`: os 2 ERROs e 3 AVISOs são todos do formato antigo e aparecem **igualmente no pacote original da Articulate**:
  - `coursePackageVersion` ausente no driver;
  - `index.html` alterado (é onde o curso mora);
  - tabela de tipos não encontrada no player antigo;
  - `stock-image.jpg` não está no pacote.
  
  Nenhum problema novo. Estrutura, IDs, gabaritos e Continues estão OK.

## 5. Navegador (mock de LMS da skill)

Testado: abertura, as três lições, todos os blocos novos na posição certa, abas alternando, questões corrigindo com o gabarito certo, os 3 HTMLs interativos respondendo, o checklist travando e liberando o Continue, console sem erros e retomada na lição 3 após recarregar. Os HTMLs foram conferidos a 375 px. Também conferi trechos revisados nas lições 1 e 2. Depois da última correção (#N/D), reabri o pacote final e conferi o trecho.

**Não verificado:** o curso dentro do mock a 375 px (o mock corta a largura, o que é limitação dele); a LMS real; o duplo clique por `file://`.

## 6. Decisões tomadas

- O curso v1 já está na plataforma (`curso_ClaudeExcelHO`). Os blocos foram inseridos no meio das lições, e o progresso SCORM é gravado pela posição dos blocos. Por isso **suba a v2 como versão nova da atividade** (não por cima da v1 com alunos em andamento).
- Questões do tipo verdadeiro/falso e associação do roteiro viraram múltipla escolha, o único tipo testado.
- A descrição da capa do curso (campo do curso, não de lição) ficou como estava.
