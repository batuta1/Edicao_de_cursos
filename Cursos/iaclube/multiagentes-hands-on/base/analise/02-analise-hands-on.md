# Análise Crítica 360 — Multiagentes (Hands-on), versão 1.0

Entrada: `_processo/01-v1-hands-on.md` + `_processo/00-contornos.md`.
Leitura feita como auditoria de terceiro, simulando um aluno sozinho, sem instrutor.

## 1. Sumário Executivo

**Nota: 4,5 / 10.** A sequência é boa (Claude Code → medição → n8n → portão humano → projeto) e o tom
está certo, mas a v1.0 **não é executável por um aluno sozinho**. Ela pressupõe instalação, login,
credencial e materiais que nunca explica, agrupa várias ações por etapa e contém um risco real: a
Oficina 4 manda conectar uma ferramenta de envio de e-mail.

Principais constatações:

- Não há Módulo 0: instalação do Claude Code, login, verificação (`claude --version`), conta n8n,
  credencial do modelo e limite de gasto não aparecem.
- Etapas como "Repita para os outros dois" e "Descompacte e abra o Claude Code na pasta" agrupam
  várias telas e decisões.
- Faltam os textos exatos a digitar (prompts dos revisores 2 e 3, Descriptions e System Message do
  n8n) e os tickets a usar.
- Oficina 3 omite que **cada AI Agent Tool precisa do próprio Chat Model** — o aluno trava na
  primeira execução.
- Oficina 2, etapa 5: se o subagente não pode editar, o Claude da conversa principal pode oferecer
  editar no lugar dele; sem aviso, o teste de menor privilégio "falha" por motivo errado.
- Oficina 4 usa e-mail real, exige credencial Gmail e contradiz a regra de não enviar mensagem
  externa.
- Critérios de êxito vagos ("cada ticket foi respondido pelo especialista certo") sem dizer onde
  conferir.
- Nenhuma verificação formativa; o articulate-hands-on exige ao menos uma por oficina.

## 2. Pontos Positivos (Fortalezas)

- **PBL real**: cada oficina começa por um problema reconhecível (código legado, tickets, resposta sem
  aprovação).
- **Medir antes de multiplicar** (Oficina 2): coloca em prática o fio condutor e o diferencial do
  material-fonte — comparação com agente único.
- **Materiais com gabarito natural**: o kata traz arquivo de requisitos; a amostra Bitext traz a
  coluna `category`. O aluno confere sem depender de opinião.
- **Recursos estáveis** nas oficinas obrigatórias; os experimentais ficam em "Quer ir além?".
- **Execução já em formato Process**, sem seção "Mão na massa".

## 3. Pontos Negativos e Gargalos (Debilidades)

### Clareza pedagógica

1. Sem Módulo 0 de preparação: pré-requisitos e verificações iniciais ausentes.
2. Etapas compostas: O1-E1 (baixar, descompactar, escolher pasta, abrir terminal, iniciar Claude),
   O1-E3 (dois revisores), O3-E3 (três especialistas), O4-E2 (canal + credencial).
3. Textos a digitar ausentes em O1-E3, O3-E4, System Message do orquestrador e Projeto.
4. Critérios de êxito sem lugar de conferência (onde ver o subagente rodando? onde ver qual
   especialista foi chamado no n8n?).
5. Oficina 2 mistura dois assuntos (comparação de custo e menor privilégio).
6. Projeto Final repete as oficinas sem pedir decisão autônoma (critério de parada, escolha entre
   orquestrador e Switch).

### Rigor técnico

7. Claude Code: faltam comandos de instalação por sistema (PowerShell no Windows, `curl` no
   macOS/Linux/WSL), app Desktop como alternativa, login com plano Pro+, `claude --version` e
   `claude doctor`.
8. Novo subagente pode não ser reconhecido na sessão já aberta; o caminho seguro é encerrar e abrir
   o Claude Code de novo depois de criar os arquivos, e conferir o arquivo gerado (cabeçalho com
   `name` e `description`, `---` na primeira linha).
9. Pasta do kata não indicada (`GildedRose-Refactoring-Kata-main/python`); requisito em pt-BR existe
   (`GildedRoseRequirements_pt-BR.md`) e o requisito de "Conjurados" **não está implementado** no
   código — gabarito objetivo não aproveitado. O teste `test_foo` falha de propósito (espera
   "fixme") — o revisor de testes deve apontar.
10. `/usage` em plano de assinatura mostra atribuição de uso, não custo em dólar; o critério precisa
    dizer o que anotar.
11. n8n: criação de credencial, conexão de Chat Model em cada AI Agent Tool, preenchimento de
    Description e System Message, Max Iterations em Options, salvar workflow e conferir em
    Executions estão ausentes.
12. Tickets estão em inglês — não avisado; especialistas podem responder em português.
13. Oficina 4: Human review no canal Chat do n8n dispensa credencial externa; a ferramenta protegida
    deve ser de efeito interno e observável (gravar linha em uma Data Table). O uso de Data Table
    como ferramenta de agente **não foi confirmado** na pesquisa — marcar validação.
14. Agent teams em "Quer ir além?" sem aviso de custo (~7x tokens em plan mode) e de status
    experimental.

### Segurança, dados e permissões

15. Chave de API: nada sobre criar com limite de gasto, guardar em Credentials, nunca colar em
    prompt.
16. Diálogo de confiança na pasta e pedidos de permissão do Claude Code não explicados; aluno pode
    aprovar tudo por reflexo.
17. E-mail real na Oficina 4 (risco de envio externo).
18. Segurança só aparece na Oficina 2/4; precisa vir antes do primeiro uso (preparação).

### Engajamento

19. Tom correto, leve, em 2ª pessoa. Boxes usados com moderação. "Se travar" com só 2 linhas em
    várias oficinas; o articulate pede 2 a 4 problemas reais priorizando os que impedem continuar.

### Aderência ao público

20. Público avançado em IA, mas não necessariamente programador: terminal sem roteiro é barreira.
    App Desktop deve ser oferecido como caminho paralelo.

### Não verificado

- Rótulos exatos da interface do n8n (seção Human review, painel de ferramentas, Data Table como
  ferramenta) e do app Desktop do Claude Code; a pesquisa só tem documentação em inglês.
- Custo real por oficina; duração do teste do n8n Cloud e Gateway credits.

## 4. Matriz de Soluções e Melhorias

| Gargalo | Onde ocorre | Correção concreta | Prioridade |
|---|---|---|---|
| Sem preparação | Antes da Oficina 1 | Criar "Módulo 0 — Preparação" na seção inicial: checklist de contas, instalação do Claude Code (Windows/macOS/Linux, ou app Desktop), `claude --version`, conta n8n, credencial com limite de gasto, download do kata e da amostra; segurança antes do primeiro uso | Alta |
| Instalação vaga | Oficina 1, E1 | Dividir em etapas: baixar ZIP, descompactar, abrir terminal na pasta `python`, rodar `claude`, aceitar confiança na pasta | Alta |
| Etapas compostas | O1-E3, O3-E3, O4-E2 | Uma etapa por revisor/especialista, com texto exato a digitar | Alta |
| Subagente não reconhecido | Oficina 1 | Etapa "encerre e reabra o Claude Code" + etapa "abra o arquivo e confira o cabeçalho"; troubleshooting com `claude --debug` | Alta |
| Gabarito do kata não usado | Oficina 1 | Ponto de controle com três achados esperados: Conjurados não implementado; `test_foo` falha por desenho; Sulfuras fixa em 80 | Alta |
| Edição pela conversa principal | Oficina 2 | Mover menor privilégio para a Oficina 1 com aviso: "se o Claude oferecer editar ele mesmo, responda No" | Alta |
| `/usage` mal definido | Oficina 2 | Instruir a anotar tempo de relógio e o que `/usage` mostrar para cada sessão; critério de qualidade = quantos dos três achados esperados apareceram | Média |
| Chat Model por especialista | Oficina 3 | Etapa explícita "conecte um Chat Model a este AI Agent Tool" para cada um | Alta |
| Descriptions e System Message ausentes | Oficina 3 | Fornecer os quatro textos verbatim | Alta |
| Tickets indefinidos | Oficina 3 | Fornecer seis tickets da amostra (dois por área) com gabarito | Alta |
| Êxito sem lugar de conferência | Oficinas 1, 3, 4 | Pontos de controle: painel do subagente e resumo; Executions → passos intermediários; linha na Data Table só após Approve | Alta |
| E-mail real | Oficina 4 | Substituir por ferramenta de Data Table "registrar resposta aprovada" e canal Chat do n8n; marcar validação | Alta |
| Chave de API sem cuidado | Preparação | Box ⚠️ + etapa de limite de gasto; nunca colar a chave em prompt | Alta |
| Sem verificação formativa | Todas | Um Knowledge Check por oficina, sobre decisão de execução | Alta |
| Projeto repetitivo | Projeto Final | Projeto pede escolha justificada (orquestrador ou Switch), cartões com critério de parada, dez casos, comparação com agente único e decisão registrada | Média |
| "Se travar" curto | Todas | 3 problemas por oficina, priorizando os bloqueantes | Média |
| Experimental sem aviso | O2 Quer ir além | Aviso de custo e status; manter opcional | Média |
| Tickets em inglês | Oficina 3 | Box 📌 explicando o idioma e pedindo respostas em português | Baixa |

## 5. Roadmap de Expansão

Cabem neste curso (como "Quer ir além?" ou dentro das etapas):

- Variante determinística com Switch (Oficina 3) — é a recomendação explícita do n8n.
- Avaliação com a aba Evaluations e métrica Categorization (desafio da Oficina 4).
- Agent teams experimentais e workflow dinâmico (desafio da Oficina 2, com aviso de custo).

Ficam para um curso seguinte:

- Avaliação automatizada com Evaluation Trigger + Set Metrics em 20+ casos e regressão.
- Hooks de qualidade (SubagentStop, TaskCompleted) e OpenTelemetry.
- n8n Agents (Preview), canais e agendamentos.
- Projeto 1 da pesquisa ("Equipe de pesquisa com verificação" no Claude Code), que exige WebSearch e
  mais tempo do que a carga de 60–90 min comporta.
