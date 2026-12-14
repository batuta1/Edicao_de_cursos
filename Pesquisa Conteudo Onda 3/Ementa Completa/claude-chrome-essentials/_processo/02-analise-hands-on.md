# 02 — Análise crítica 360 do Hands-on v1.0

Objeto base: delegar tarefas de navegação ao Claude pela extensão Claude in Chrome, com permissões
controladas · Público: T13 e C6 · Pré-requisitos: T1 e o Essentials deste assunto · Trilha: Hands-on.

## 1. Sumário Executivo

**Nota: 1/10.** Das cinco atividades, quatro usam contas reais do aluno com o modo que desliga todas
as verificações, uma pede uma ação proibida e nenhuma tem como ser conferida.

- Oficina 1 apaga e-mails em massa com "Agir sem perguntar" (hoje "Skip all approvals"): exclusão
  permanente sempre pede permissão explícita [3], e a ajuda desaconselha sites com dados de terceiros [5].
- Oficina 2 marca reuniões com clientes reais: envia convites em nome do aluno, sem gabarito.
- Oficina 3 pede uma compra: proibida pelo guia de permissões [3].
- Oficina 4 é vaga ("resumir concorrentes") e sem critério.
- Projeto Final agenda tudo sem supervisão: o modo Skip "pode terminar sem" perguntar numa tarefa
  agendada [3].
- "Chrome (ou o Edge)": errado [1].
- Regra de ouro "deixe o Claude trabalhar sozinho" é o oposto da tarefa observável.

## 2. Pontos Positivos

- Problemas reconhecíveis para comunicação e marketing (caixa de entrada, agenda, concorrentes).
- Tom em 2ª pessoa adequado.

## 3. Pontos Negativos e Gargalos

1. Nenhuma preparação: plano Pro, extensão oficial, perfil separado, modo inicial.
2. Contas reais como material: privacidade (capturas de tela, dados de terceiros) e falta de gabarito.
3. Modo errado como padrão; nada de permissão por site, nada de revogar.
4. Ações proibidas e irreversíveis (compra, exclusão em massa, convites).
5. Nenhum "Deu certo?" verificável; nenhum "Se travar"; nenhum "Quer ir além?".
6. Nada sobre injeção de prompt na prática (reconhecer, recusar, parar).
7. Parte dos Dez com dois itens, um deles perigoso; fechamento vazio.
8. Sem plano por exercício.

## 4. Matriz de Soluções e Melhorias

| # | Gargalo | Onde | Correção concreta | Prioridade |
|---|---|---|---|---|
| H1 | Preparação | Antes da O1 | Preparação: Pro ativo, extensão oficial (desenvolvedor Anthropic), perfil do Chrome sem contas pessoais, painel aberto, modo "Manually approve", regra de ouro de segurança | Alta |
| H2 | Material | Todas | Trocar contas reais por sites de treino com resposta conhecida: books.toscrape.com (O1), httpbin.org/forms/post (O2), Wikipédia pt (O3), quotes.toscrape.com (PF); dados fictícios | Alta |
| H3 | Modos | O1, O2 | O1 em "Manually approve" com "Allow this action" a cada passo e depois "Always allow" para comparar; O2 em "Automatically approve" com ponto de parada antes de enviar | Alta |
| H4 | Ações proibidas | O3 | Retirar compra; O3 vira "três abas, um quadro" (grupo de abas do Claude) | Alta |
| H5 | Segurança prática | O4 | O4 vira "Pare, recuse, revogue": ler a página fictícia com instruções escondidas, decidir o que fazer, conferir "Your approved sites" e revogar tudo | Alta |
| H6 | Conferência | Todas | "Deu certo?" com números conferidos (11 livros, £23.21 e £56.88; JSON com dados fictícios; três datas de lançamento) | Alta |
| H7 | Projeto Final | PF | "Monitor de citações reutilizável": ficha de delegação, execução com duas páginas, atalho "/", reexecução, conferência, revogação; agendamento só opcional | Alta |
| H8 | Se travar / desafios | Todas | Tropeços reais da ajuda (Claude não vê a página, ações falham, site inacessível, painel diferente) e três desafios por oficina | Média |
| H9 | Parte dos Dez | Fim | Dez itens com fonte (extensão oficial, só Chrome, cota compartilhada, Manual em site novo, "Allow this action" é a opção mais segura, revogar, perfil separado, três sinais, CAPTCHA é seu, sessões ficam no histórico) | Média |
| H10 | Plano | Todas | "Plano necessário: Pro ou superior" no Mapa e em cada oficina | Alta |
| H11 | Carga | Todas | 60–90 min (pedido do usuário) | Média |

## 5. Roadmap de Expansão

| Tópico | Destino |
|---|---|
| Agendamento | Desafio opcional do PF (dois caminhos documentados, com aviso de divergência) |
| Gravação de fluxo | Desafio opcional (painel clássico) |
| Conector do Claude Desktop | Desafio opcional da O3 |
| Clipping de portal real (Agência Brasil) | Desafio opcional; licença do conteúdo não verificada |
| Formulário com seleção e upload (the-internet.herokuapp.com) | Desafio opcional da O2 |
