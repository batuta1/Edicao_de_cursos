# Análise Crítica 360 — Zapier (Hands-on), versão 1.0

Entrada: `_processo/01-v1-hands-on.md` + `_processo/00-contornos.md`.
Leitura feita como auditoria de terceiro, simulando um aluno sozinho, sem instrutor, e confrontando
cada passo com as páginas da ajuda salvas em PDF.

## 1. Sumário Executivo

**Nota: 4 / 10.** A ideia é boa — um único Zap que cresce, é quebrado e consertado — e o tom está
certo. Mas a v1.0 **não é executável por um aluno sozinho**: não há Módulo 0, as etapas agrupam várias
telas, faltam valores exatos, e duas armadilhas reais do Zapier não são tratadas.

Principais constatações:

- **Sem Módulo 0**: criação da conta, teste Pro de 14 dias, conta Google, planilha com cabeçalhos e
  CSV não são explicados. Quem já tem conta antiga no Free não entra no teste automático — e o teste
  adicional iniciado a partir do Free **vira assinatura paga automaticamente** ao fim (ajuda oficial,
  "Get started with your free Zapier trial").
- **Formulário em branco precisa de tabela conectada** (ajuda de Zapier Forms): a Etapa 2 da Oficina
  1 omite isso e o envio não é gravado.
- **Etapas agrupadas**: "crie um formulário com os mesmos campos", "escolha Google Sheets, conecte e
  mapeie", "teste e publique" juntam de três a seis ações.
- **Teste de ação executa de verdade** (cria a linha) e isso não é dito; o aluno estranha a linha de
  teste e conta errado as "três linhas".
- **Editar Zap publicado**: depois de publicado, o Zap abre em modo somente leitura; é preciso "Edit
  Zap" para criar rascunho. A Oficina 2 não diz isso.
- **Paths tem de ser o último passo** e não admite passos comuns depois dos ramos; a Oficina 3 está
  certa em pôr no fim, mas não explica, e o "caminho B para o resto" precisa ser Fallback.
- **Replay**: no Free só se reprocessa execução com status de erro; e há dois tipos (passos com erro
  × Zap inteiro). A Oficina 4 não diz qual escolher nem onde clicar.
- **Duplicidade**: "troque a ação por uma busca que cria se não existir" é vago e o rótulo não foi
  confirmado.
- **Critérios de êxito vagos** e sem onde conferir; nenhuma verificação formativa; "Se travar" com um
  único item em várias oficinas.
- **Segurança ausente**: nada sobre qual conta Google conectar, permissões do OAuth e não colar senha.

## 2. Pontos Positivos (Fortalezas)

- **Um Zap que evolui**: o aluno não recomeça; cada oficina acrescenta uma camada.
- **Quebrar de propósito** (Oficina 4) ensina o que o curso promete: operar, não só montar.
- **CSV fictício com casos-armadilha** (sem consentimento, e-mail de teste, duplicado) dá gabarito
  natural aos testes.
- **Destino de teste e e-mail para si** evitam afetar pessoas reais.
- **Execução já em formato Process**, sem seção "Mão na massa".

## 3. Pontos Negativos e Gargalos (Debilidades)

1. Ausência de preparação verificável (conta, teste Pro, Google, planilha, CSV).
2. Risco de cobrança não declarado (teste adicional a partir do Free).
3. Formulário sem tabela conectada.
4. Etapas com várias ações; sem texto exato de nomes de campos, regras e assuntos de e-mail.
5. Sem breadcrumbs/caminhos de interface; rótulos não sinalizados como "conferir".
6. Teste de ação cria dado real — não avisado.
7. Edição de Zap publicado (Edit Zap → rascunho → Publish → versão) não explicada.
8. Filter: regra "(Text) Exactly matches" × "Contains" não especificada; caso "Não" com acento.
9. Formatter: não diz que é preciso remapear os campos da planilha para a saída do Formatter — sem
   isso, o dado chega sem formatação.
10. Paths: Fallback, nomes dos caminhos e o fato de cada ramo precisar de ao menos uma ação.
11. Delay: duração não definida (o aluno pode escolher um dia).
12. Replay: tipo e local não definidos; não diz que mudanças grandes no Zap impedem o replay.
13. Busca com criação: rótulo não confirmado; efeito sobre o e-mail do caminho A não explicado.
14. Projeto Final repete as oficinas sem missão nova (plano de falha, LGPD, custo, desligamento).
15. Sem verificações formativas; "Se travar" insuficiente; nenhuma menção a tarefas consumidas.
16. Fim do teste de 14 dias: Zaps multi-passo ficam retidos ao voltar ao Free — não avisado.

Não verificado: rótulos exatos de eventos (Google Sheets, Gmail, Zapier Forms), nome da
transformação de maiúsculas/minúsculas do Formatter e da opção de criação na busca. A interface não
foi operada nesta geração.

## 4. Matriz de Soluções e Melhorias

| Gargalo | Onde ocorre | Correção concreta | Prioridade |
|---|---|---|---|
| Sem preparação | Antes da Oficina 1 | Criar Módulo 0 dentro da Oficina 1: conta nova (teste Pro automático), conferência do plano em Billing, conta Google de estudo, planilha "TESTE – Leads" com cabeçalhos exatos, CSV aberto | Alta |
| Risco de cobrança | Módulo 0 | Aviso ⚠️: conta antiga no Free não deve iniciar teste adicional (vira pago); usar conta nova ou conta paga da empresa com autorização | Alta |
| Formulário sem tabela | Oficina 1 | Etapa própria: Form component → aba Data → Create Table | Alta |
| Etapas agrupadas | Todas | Dividir em uma ação por etapa e dar os textos exatos (nomes de campo, opções, regras, assuntos) | Alta |
| Rótulos sem origem | Todas | Breadcrumbs `Zapier > …` com os nomes da ajuda em inglês; marcar os não confirmados com "(conferir o nome na tela)" e listar em pendências | Alta |
| Teste cria dado real | Oficina 1 | Box ⚠️ e ajuste do critério: linha de teste + três linhas | Alta |
| Editar Zap publicado | Oficina 2 | Etapa "Edit Zap" e explicação de rascunho/versão; publicar com nome de versão | Alta |
| Filter impreciso | Oficina 2 | Regras exatas: Consentimento (Text) Exactly matches `Sim`; E-mail (Text) Does not contain `teste` | Alta |
| Formatter sem remapeamento | Oficina 2 | Etapa de remapear Nome e Telefone na ação da planilha para a saída dos Formatters; teste com Bruno | Alta |
| Paths impreciso | Oficina 3 | Path A "Consultoria" com regra; Path B "Demais interesses" como Fallback; uma ação por ramo; 🤓 sobre Paths ser o último passo | Alta |
| Delay indefinido | Oficina 3 | Delay For 2 minutos; status Delayed no histórico | Média |
| Replay vago | Oficina 4 | `Zap history > marcar a execução > Play 1 > Replay`; explicar "Errored steps" × "Entire Zap"; não alterar ordem/apps antes do replay | Alta |
| Busca com criação vaga | Oficina 4 | Trocar o evento do passo da planilha por busca de linha pela coluna E-mail com a opção de criar se não encontrar (conferir nomes); explicar que a busca conta tarefa | Alta |
| Critérios vagos | Todas | "Deu certo?" com o que conferir e onde (planilha, Zap history, caixa de entrada) | Alta |
| Sem verificação formativa | Todas | Um Knowledge Check por oficina (tarefas, filtro, Fallback, tipo de replay) | Alta |
| "Se travar" curto | Todas | 3 a 4 problemas reais por oficina (conta errada, cabeçalho ausente, Publish cinza, e-mail no spam, Filter "Não" com acento) | Média |
| Segurança ausente | Módulo 0 e Oficina 1 | Box sobre conta Google de estudo, permissões do OAuth, nunca colar senha/chave; dados só do CSV | Alta |
| Projeto Final repetitivo | Projeto Final | Missão nova: nome padronizado, nota, bateria de quatro testes com resultado esperado, cálculo de tarefas/mês, ficha de operação (dono, plano de falha, LGPD) e decisão de desligar | Alta |
| Fim do teste | Projeto Final / Parte dos Dez | Aviso: ao voltar ao Free, execuções de Zaps multi-passo ficam retidas; desligar o Zap ao terminar | Média |

## 5. Roadmap de Expansão

Cabe neste curso como desafio opcional: criar o mesmo Zap com Copilot; Schedule semanal; formatar
data; regra "Zap Data Was Found" no Path A para não avisar duplicado; passo AI by Zapier (Standard)
para classificar o interesse, com aviso de custo em tarefas e de revisão humana.

Fica para cursos seguintes: Human in the Loop; webhooks (Catch Hook) e Code by Zapier; Zapier Tables
como base principal; Next Gen Zaps; MCP; governança em equipe (conexões compartilhadas, pastas,
Autoreplay de conta).
