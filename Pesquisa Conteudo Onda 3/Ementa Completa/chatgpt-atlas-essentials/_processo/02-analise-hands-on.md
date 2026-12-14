# 02 — Análise crítica 360 do Hands-on v1.0

Objeto base: resumir, comparar, organizar e delegar com o ChatGPT no navegador · Público: usuários
frequentes de IA, sem programação · Pré-requisitos: T1 e o Essentials deste assunto · Trilha:
Hands-on.

## 1. Sumário Executivo

**Nota: 2/10.** O tom é o da trilha, mas a v1.0 é um risco para o aluno: manda criar conta com
e-mail e senha pelo agente, comprar um produto e "deixar o agente trabalhar". Nenhuma oficina tem
resultado verificável.

- Oficina 4 e Projeto Final pedem ações com consequência (criar conta, comprar), contra a orientação
  oficial de limitar o acesso logado e revisar cada confirmação [33] e de nunca colar senha no chat
  [8].
- A regra de ouro ("deixe o agente trabalhar") é o contrário do que o curso precisa ensinar.
- "Ative o modo agente": o modo agente não existe mais [18].
- Oficinas 2 a 4 não têm "O que você vai usar", "Se travar" nem "Quer ir além"; o Projeto Final não
  tem checklist verificável.
- Nenhum material de prática: "uma notícia", "três lojas", "um site".
- Plano ignorado: no Free, o Work é limitado e só no app desktop [22]; o navegador na nuvem é Plus ou
  superior [8].

## 2. Pontos Positivos

- Sequência das oficinas = sequência da tarefa observável (resumir, comparar, organizar, delegar).
- Tom leve em 2ª pessoa, adequado à trilha.
- Parte dos Dez reduzida em vez de inventada (embora com só dois itens fracos).

## 3. Pontos Negativos e Gargalos

1. **Ações perigosas:** conta com senha, compra, fechar abas sem confirmação.
2. **Produto errado:** "modo agente"; nada de Work, navegador integrado, chat lateral.
3. **Instalação ausente:** qual extensão (há a "ChatGPT search", que não serve [28]), em qual
   navegador (Opera não tem chat lateral [10]), como conferir a instalação.
4. **Sem verificação:** nenhum passo pede link, trecho exato ou "o que você não conseguiu acessar".
5. **Sem material com gabarito:** impossível saber se deu certo.
6. **Sem supervisão do agente:** confirmações, "Permitir uma vez", assumir o controle, parar antes de
   enviar.
7. **Organizar = fechar abas:** além de arriscado, o controle de abas pelo Work só tem fonte de
   imprensa [42][43]; falta organizar em tabela/planilha, que funciona no chat.
8. **Sites reais que bloqueiam agentes** (IBGE devolveu 403 nos testes da pesquisa) não são tratados.
9. **Tempo:** 80 min sem preparação; estrutura de "Quer ir além" com um desafio só (o prompt-mestre
   pede três).

## 4. Matriz de Soluções e Melhorias

| # | Gargalo | Onde | Correção concreta | Prioridade |
|---|---|---|---|---|
| H1 | Regra de ouro | Antes de Arregaçar | Trocar por "o ChatGPT lê e prepara; quem envia, compra e entra em conta é você" | Alta |
| H2 | Preparação | Antes da O1 | Preparação: instalar a extensão "ChatGPT" (OpenAI), fixá-la, conferir o plano, abrir o app desktop; mapa "qual superfície em cada oficina" por plano | Alta |
| H3 | Resumir | O1 | Página de passaporte da PF: resumo em 5 tópicos + o que a página não explica + pergunta sobre a taxa + trecho exato; alternativa quotes.toscrape | Alta |
| H4 | Comparar | O2 | webscraper.io notebooks: 3 mais baratos em tabela com link, mencionando abas; gabarito de 3 preços | Alta |
| H5 | Organizar | O3 | Tabela para planilha (colar em Sheets/Excel) e checklist; agrupamento de abas só como proposta, sem fechar nada | Alta |
| H6 | Delegar | O4 | Work + navegador integrado no app desktop: preencher httpbin.org/forms/post com dados fictícios e PARAR antes de "Submit order"; aprovar acesso, acompanhar, assumir/devolver o controle, limpar dados | Alta |
| H7 | Projeto Final | PF | Missão do clube de leitura: 3 livros de viagem mais baratos (books.toscrape), tabela verificada, pedido preparado no httpbin sem enviar, relatório de verificação; checklist | Alta |
| H8 | Se travar | Todas | 3 linhas por oficina com os erros documentados (extensão não conecta [10], Work sem navegador integrado [73], site bloqueado, número errado) | Alta |
| H9 | Quer ir além | Todas | Três desafios com validação (vídeo do YouTube, navegador na nuvem no Plus, página com instrução escondida) | Média |
| H10 | Parte dos Dez | Fim | Dez cuidados e atalhos reais com fonte (Cmd+Shift+., Ctrl+Shift+B, Permitir uma vez, chat temporário, Lockdown Mode...) | Média |
| H11 | Carga | Todas | 60–90 min (pedido do usuário): oficinas de 12–13 min, Projeto Final até 26 min | Média |

## 5. Roadmap de Expansão

| Tópico | Destino |
|---|---|
| Navegador na nuvem com o computador fechado | Desafio opcional (Plus) |
| Login seguro, 1Password | Fora das oficinas (envolve conta real) |
| Comparação com Comet e Claude no Chrome | Essentials e cursos próprios |
| Projeto "geladeira" com Inmetro/PBE e consumidor.gov.br | "Conseguiu! E agora?" (sites não testados com o ChatGPT) |

## Não verificado

Rótulos de interface (todos da ajuda); plano exigido pelo chat lateral; se o Work no Free consegue
usar o navegador integrado com a cota disponível; se o httpbin e o books.toscrape são lidos sem
bloqueio pelo navegador integrado (testados só com curl).
