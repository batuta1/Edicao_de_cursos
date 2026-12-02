# Contornos — Zapier

Arquivo-base das duas trilhas. Outra pessoa deve conseguir escrever a v1.0 só com ele.

## Objeto base

**Zapier: automações no-code confiáveis**, com os Zaps "clássicos" (Classic Zaps, montados no editor
visual) como núcleo e Zapier Forms, Zapier Tables, Google Sheets e Gmail como apps de prática.

- Competência: projetar, construir, testar e operar automações no-code confiáveis.
- Tarefa observável: mapear um processo, criar um Zap com gatilho e ações, transformar/filtrar dados,
  testar, publicar, monitorar e corrigir falhas.
- Mensagem central (fio condutor das duas trilhas): **uma automação só está pronta quando alguém
  consegue operá-la — ela foi testada com dado fictício, sabe-se quanto custa, sabe-se o que fazer
  quando falha e ela não repete, não duplica e não espalha dado pessoal.**
- Ciclo observável que atravessa as trilhas: MAPEAR O PROCESSO (gatilho → decisões → ações → dono) →
  ESCOLHER APPS E EVENTOS → CONECTAR CONTAS DE TESTE → TESTAR O GATILHO → MAPEAR CAMPOS →
  FILTRAR/TRANSFORMAR → TESTAR CADA AÇÃO EM DESTINO DE TESTE → PUBLICAR → MONITORAR → CORRIGIR E
  REPROCESSAR → DOCUMENTAR.

## Público-alvo

Profissionais de comunicação/marketing, operações, atendimento, finanças e pequenos negócios. Sabem
usar aplicativos web (e-mail, planilha on-line, formulário), mas nunca construíram uma automação.
Não programam.

## Pré-requisitos

- Ambas as trilhas: uso básico de aplicativos web; leitura de interface em inglês com apoio do
  glossário do curso (a interface do Zapier existe só em inglês).
- Hands-on: ter feito **Zapier — Essentials**.

## Recursos necessários

- Essentials: apenas o curso no Rise 360. Nenhuma conta, instalação ou ferramenta.
- Hands-on:
  - conta Zapier **nova**, que entra automaticamente no teste do plano Pro por 14 dias, sem cartão
    (1.000 tarefas; necessário porque o Free não tem Filter, Paths, Formatter nem Zap com mais de uma
    ação);
  - conta Google — de preferência criada só para estudo — com Google Sheets e Gmail;
  - navegador atualizado em computador (não celular);
  - dados fictícios do arquivo `dados-ficticios-leads.csv` (10 leads, domínio reservado example.com,
    com casos propositais: sem consentimento, e-mail de teste e duplicado).

## Configuração

| Item | Essentials | Hands-on |
|---|---|---|
| Autoinstrucional | Sim | Sim (AUTOINSTRUCIONAL: nenhum passo depende de explicação ao vivo) |
| Carga horária alvo | 100–130 min | 60–90 min |
| Unidades | 4 módulos de conteúdo + 1 de síntese | 4 oficinas + 1 projeto final |
| Registro | Formal, impessoal | 2ª pessoa, leve |

A carga horária vem do prompt de pesquisa da Onda 2 (`12-zapier-essentials.md`) e prevalece sobre o
padrão de 90–120 min do prompt-mestre Articulate Hands-on.

## Fora do escopo

Série completa de n8n; APIs, webhooks e código avançado (só citados); agentes de IA em profundidade
(curso de agentes); RPA de desktop; automação de TI; decisões financeiras automáticas (pagamento,
aprovação de crédito). Next Gen Zaps, MCP, SDK, Chatbots, Canvas e Lead Router aparecem só como
mapa e novidade no Essentials.

## Encaixe nas trilhas do catálogo

T10 — Automação e agentes com n8n, posição 8; C6 — Automação e assistentes de conteúdo, posição 3;
F4 — Automação, atendimento e agentes no negócio, posição 8.

## Material-fonte

Há material-fonte: `Pesquisa Conteudo Onda 2/conteudo-bruto/zapier/ConteudoBruto_zapier.txt`
(pesquisa de 18/11/2026, baseada na Zapier Help, preços, segurança, privacidade, status e templates
oficiais), mais 53 páginas oficiais salvas em PDF e o CSV de leads fictícios na mesma pasta. Os
artigos de ajuda de Filter, Formatter, Forms, Replay, Zap history, rascunhos/versões, dados
duplicados e teste grátis foram relidos nos PDFs durante esta geração.

Dados factuais que **precisam de validação humana** antes da publicação:

1. **Tudo o que mudou em 01/12/2026** (data já passada na geração deste curso, em 02/12/2026):
   cobrança de Next Gen Zaps, SDK e MCP e eventuais mudanças de tela. Revalidar preços e planos.
2. Rótulos exatos da interface (barra lateral, eventos do Google Sheets e do Gmail, gatilho do
   Zapier Forms, transformações do Formatter, opção "criar se não existir" da busca). A pesquisa
   marca vários como [VERIFICAR] e a ajuda só existe em inglês.
3. Valor por tarefa excedente (a página de tarifas retornou 404) e preço efetivo em reais (IOF e
   câmbio) — o curso não converte dólar em real.
4. Plano exigido para Schedule e Storage; consumo de tarefas do Human in the Loop.
5. LGPD: mecanismo de transferência internacional para os EUA (DPA do Zapier usa cláusulas da UE, não
   as da ANPD) — consultar jurídico/DPO; o curso apenas sinaliza.
6. Preços de Make (fonte secundária) e gratuidade do n8n Community Edition.
7. Caso brasileiro: não encontrado; os casos citados são autodeclarados pelo Zapier.

## Decisões de contorno

- Essentials não opera ferramenta: o editor de Zaps aparece em descrição, comparação e cenário.
- Hands-on usa uma única automação que cresce oficina a oficina (lead no formulário → planilha →
  filtro/formatação → caminhos e aviso → recuperação de falha → documentação), para o aluno não
  recomeçar do zero e para o Projeto Final operar algo que já existe.
- Hands-on usa Gmail e Google Sheets em vez de Slack para não exigir a criação de um workspace; todo
  e-mail vai para o próprio aluno.
- Nenhuma oficina usa dado real, envia mensagem a terceiros ou automatiza decisão financeira.
- IA (AI by Zapier, Copilot) não é obrigatória em nenhuma oficina: o Free não publica Zap com AI by
  Zapier e o consumo de tarefas da IA é multiplicado; ela aparece em desafio opcional.
