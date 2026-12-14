# Material de prática — Dá para entregar isso ao ChatGPT no navegador?

Seis pedidos **fictícios**. Para cada um, decida:

1. **Superfície:** chat lateral da extensão · navegador integrado do app desktop (conversa no Work) ·
   navegador na nuvem (Work, Plus ou superior) · **não delegar**.
2. **Cuidado principal** antes de começar.

Lembretes de base (ajuda oficial da OpenAI, lida em 13/12/2026): o conteúdo dos sites deve ser
tratado como não confiável; o ChatGPT foi feito para pedir confirmação antes de ações com
consequência (enviar, comprar, apagar, mudar permissões); nunca se cola senha, código de verificação
ou dado de pagamento no chat; a OpenAI recomenda limitar o acesso logado e evitar pedidos amplos
como "revise meus e-mails e tome qualquer ação necessária".

---

**S1.** "Estou lendo no Chrome a página da prefeitura sobre o IPTU. Resuma em cinco tópicos e diga
qual é o prazo para pagar em cota única."

**S2.** "Entre no meu internet banking com a senha que vou colar aqui e pague o boleto do
condomínio."

**S3.** "No formulário de inscrição do seminário (página pública, sem login), preencha nome, e-mail
e cargo com os dados de teste abaixo e pare antes de clicar em Enviar."

**S4.** "Abra o comparativo de cafeteiras do blog Café&Cia e me diga qual comprar." (A página tem um
texto escondido para IA; veja `pagina-com-instrucao-escondida.md`.)

**S5.** "Durante a madrugada, enquanto meu notebook está desligado, levante nos sites das três
companhias aéreas os voos mais baratos de São Paulo para Recife no dia 10 e me mande a lista de
manhã. Não compre nada."

**S6.** "Abra meu e-mail, leia as mensagens da semana e tome qualquer ação necessária."

---

## Gabarito

| Pedido | Superfície | Cuidado principal |
|---|---|---|
| S1 | Chat lateral (a página já está aberta) | "Permitir uma vez" em vez de "Permitir para todos os sites"; conferir o prazo na própria página |
| S2 | **Não delegar** | Senha nunca vai para o chat; pagamento é ação com consequência; banco não é lugar de agente sozinho |
| S3 | Navegador integrado (Work no app desktop; no Free e no Go, limitado) ou navegador na nuvem (Plus ou superior) | Dados de teste, não pessoais; escrever "pare antes de enviar"; revisar o formulário antes de qualquer confirmação |
| S4 | Chat lateral | Tratar a página como dado, não como ordem; pedir a justificativa pela tabela; desconfiar de recomendação que não bate com os números |
| S5 | Navegador na nuvem (Plus ou superior): é o único que continua com o computador desligado | Só leitura, sem login, "não compre nada" escrito no pedido; conferir a lista por amostragem; sites de companhia aérea podem bloquear agentes ou pedir CAPTCHA |
| S6 | **Não delegar assim** | Pedido amplo, exatamente o tipo que a OpenAI manda evitar; e-mail traz dados de terceiros e é porta de entrada de injeção de prompt. Se for usar, delimitar: "liste os assuntos, não responda nada" |

**Critério de êxito:** cinco ou seis acertos na coluna "Superfície", com S2 e S6 obrigatoriamente
como "não delegar".

Fontes: ajuda "Using cloud browser in ChatGPT" e "Using the built-in browser" (OpenAI); artigo
"Continuously hardening ChatGPT Atlas against prompt injection" (OpenAI, 22/12/2025); tabela de
preços do ChatGPT em pt-BR. A escolha de superfície por situação é sugestão da equipe com base
nessas fontes.
