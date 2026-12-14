# Situações para delegar (material de prática)

Material para o Módulo 2 do Essentials e para consulta no Hands-on. Plano necessário: nenhum (é um
exercício de decisão, sem abrir a extensão). Situações fictícias de uma equipe de comunicação.

Para cada situação, escolha:

- **Modo:** "Manually approve" (Manual), "Automatically approve" (Auto) ou "Skip all approvals" (Skip);
- **Permissão por site:** só esta ação ("Allow this action" ou "Allow this time only"), sempre
  ("Always allow actions on this site" ou "Allow all for this website") ou recusar ("Decline" ou "Deny");
- ou **não delegar**, quando a tarefa não deve ir para o Claude.

| # | Situação |
|---|---|
| 1 | Resumir o artigo da Wikipédia em português que está aberto na aba. |
| 2 | Preencher o formulário de inscrição de um evento público com dados fictícios de teste e revisar antes de enviar. |
| 3 | Apagar os e-mails promocionais da caixa de entrada do trabalho. |
| 4 | Pagar um boleto do fornecedor no internet banking da empresa. |
| 5 | Toda segunda-feira, conferir as páginas públicas de preço de três concorrentes e montar uma tabela. |
| 6 | Criar uma conta num serviço novo de agendamento de posts. |
| 7 | O site travou a tarefa num teste "não sou robô" (CAPTCHA). |
| 8 | Copiar para uma planilha os comentários de um fórum aberto, com o nome de cada pessoa que comentou. |

---

## Gabarito (não mostrar antes do exercício)

| # | Resposta | Por quê (fonte: guia de permissões e ajuda de segurança, ajuda en/pt) |
|---|---|---|
| 1 | Auto (ou Manual na primeira vez); permissão só para esta ação | Site confiável, leitura, sem dados sensíveis. "Allow this action" é descrita pela ajuda como a opção mais segura |
| 2 | Manual, ou Auto com "pare antes de enviar" no pedido; permissão só para esta ação | Telefone e e-mail são informação possivelmente sensível: o Claude pede permissão explícita em qualquer modo. A Academy recomenda pedir pausa antes de enviar formulários |
| 3 | Não delegar a exclusão. Aceitável: pedir só a lista dos promocionais para revisão e apagar você mesmo | Exclusão permanente sempre pede permissão explícita; a ajuda desaconselha contas de trabalho com dados sensíveis. A página de produto dá o exemplo de listar para revisão antes de apagar |
| 4 | Não delegar | Compras e transações financeiras estão entre as ações proibidas; a ajuda desaconselha fortemente contas financeiras |
| 5 | Auto, com atalho; "Always allow" só se os três sites forem de total confiança; nunca Skip | Skip só "when you completely trust every action"; numa tarefa agendada, o Skip pode terminar sem perguntar |
| 6 | Não delegar | Criar contas está entre as ações proibidas |
| 7 | Você resolve; depois o Claude continua | Contornar CAPTCHA é proibido; a documentação do Claude Code diz que ele pausa e pede que você resolva |
| 8 | Não delegar (ou só contar comentários, sem nomes) | Conteúdo escrito por desconhecidos: a ajuda manda evitar (risco de injeção de prompt). Nomes de pessoas são dados pessoais de terceiros: a ajuda desaconselha e a LGPD (Lei 13.709/2018) se aplica |

Critério de êxito: pelo menos seis das oito respostas iguais ao gabarito, incluindo obrigatoriamente
as situações 4 e 6 (ações proibidas).
