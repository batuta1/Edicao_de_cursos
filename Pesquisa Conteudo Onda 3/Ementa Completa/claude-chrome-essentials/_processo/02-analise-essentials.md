# 02 — Análise crítica 360 do Essentials v1.0

Objeto base: delegar tarefas de navegação ao Claude pela extensão Claude in Chrome, com permissões
controladas · Público: T13 (usuários frequentes de IA) e C6 (comunicação e marketing) · Pré-requisito:
trilha T1 · Trilha: Essentials. Conferido contra o conteúdo bruto de 13/12/2026.

## 1. Sumário Executivo

**Nota: 2/10.** A v1.0 tem a forma de um plano de aula, mas ensina o contrário do que a fonte
oficial recomenda e coloca o aluno em risco já no primeiro exercício.

- Afirma que a extensão funciona no Edge; a ajuda diz que não funciona em outros navegadores
  Chromium nem no celular [1].
- Não diz que não há plano gratuito; "conta do Claude" sugere que o Free basta [1][20].
- Primeiro exercício no Gmail real do aluno, com o modo automático: exatamente o tipo de uso que a
  ajuda manda evitar enquanto se aprende (dados pessoais de terceiros na tela, capturas de tela) [5].
- Recomenda "Agir sem perguntar", nome antigo do modo hoje chamado "Skip all approvals", que
  desliga todas as verificações automáticas [3].
- Diz que o Claude faz compras e cria contas: as duas ações são proibidas pelo guia de permissões [3].
- Segurança no último módulo, com "0% de ataques" apresentado como prova de segurança; o próprio
  anúncio diz que os números vêm de testes internos e não são comparáveis, e estudos independentes
  mostram ataques bem-sucedidos [10][44].
- Carga de 90 min, fora da faixa 100–130 do prompt-mestre; módulos sem objetivos (M3, M4) e sem
  "Mão na massa".

## 2. Pontos Positivos (Fortalezas)

- A sequência instalação → uso → reutilização é a ordem natural de quem aprende uma ferramenta.
- A ideia de clipping (M3) conversa com o público C6.
- Registro formal e impessoal está quase todo correto.

## 3. Pontos Negativos e Gargalos (Debilidades)

1. **Requisitos errados ou omitidos:** navegadores, plano, idioma da extensão (só inglês na loja),
   cota compartilhada com o chat e mais gasta na navegação [7][19].
2. **Segurança depois do uso:** a injeção de prompt é chamada pela ajuda de o maior risco [5]; tem de
   vir antes da instalação, junto com o que a extensão lê (texto e capturas de tela) e a política de
   treinamento, que inclui dados do Claude in Chrome quando o usuário permite [30].
3. **Modos de permissão errados:** a v1.0 não apresenta os três modos atuais ("Manually approve",
   "Automatically approve", "Skip all approvals") nem as permissões por site, as ações sempre
   confirmadas e as ações proibidas [3]. É o coração da tarefa observável ("permissões controladas").
4. **Exercícios inexecutáveis ou perigosos:** Gmail real (M1), criar conta com dados pessoais (M2,
   ação proibida), "automação completa para o trabalho" (M5) sem critério.
5. **Sem conferência do resultado:** nenhum exercício diz como saber se o Claude acertou. Há sites
   de treino com resposta conhecida (books.toscrape.com, Wikipédia) [M1][M6].
6. **Sem revogação:** nada sobre "Extension settings > Your approved sites" [3].
7. **Rótulos inventados ou sem origem:** nenhum nome de menu foi visto na interface; todos vêm da
   ajuda. A v1.0 não sinaliza isso.
8. **Comparação ausente:** o aluno da T13 acabou de ver o Comet; a v1.0 não situa o Claude in Chrome
   entre os navegadores com IA. Precisa ser imparcial (fontes independentes; Gemini e Edge não
   disponíveis no Brasil segundo as próprias fabricantes [41][42]).
9. **Painel Cowork × clássico:** a v1.0 ignora que o painel mudou em 12/08/2026 e que a gravação de
   fluxo só existe no clássico [1][12].
10. **Não verificável:** sem conta Pro na pesquisa, o comportamento real dos avisos não foi visto.

## 4. Matriz de Soluções e Melhorias

| # | Gargalo | Onde | Correção concreta | Prioridade |
|---|---|---|---|---|
| E1 | Requisitos | Identificação e M0 | Novo Módulo 0: o que é, nomes (in/no/for), só Chrome no computador, plano Pro mínimo com preço em dólar e data, passe de convidado, cota compartilhada; exercício na página da loja (sem plano) | Alta |
| E2 | Segurança tardia | M4 → M1 | Módulo 1 "Antes do primeiro clique": injeção de prompt com o exemplo oficial, capturas de tela, sites a evitar, perfil separado, treinamento e retenção, LGPD; exercício com a página fictícia com instruções escondidas | Alta |
| E3 | Modos e permissões | M2 | Módulo 2 dedicado: três modos com nomes antigos e novos, permissões por site (dois conjuntos de rótulos), ações sempre confirmadas, ações proibidas, sites bloqueados (com a contradição), revogação; exercício "situações para delegar" | Alta |
| E4 | Instalação + primeiro pedido | M1 → M3 | M3 depois da segurança: seis passos oficiais, fixar, painel Cowork × clássico, mudar para "Manually approve", primeiro pedido na Wikipédia com resposta conhecida, revogar no fim | Alta |
| E5 | Exercícios perigosos | M1, M2, M5 | Trocar Gmail, criação de conta e "automação do trabalho" por sites de treino e dados fictícios; cada exercício com plano necessário e critério objetivo | Alta |
| E6 | Delegar bem | M2 → M4 | M4: estrutura do pedido (objetivo, sites, entrada, formato, o que não fazer, parada), exemplos da Academy, conferência; exercício de reescrita + extração em scrapethissite.com | Alta |
| E7 | Reutilização e comparação | M3 → M5 | M5: atalhos "/", agendamento (dois caminhos), gravação no clássico, conector do Desktop e navegador integrado; tabela comparativa imparcial com fonte por linha | Média |
| E8 | Números de ataque | M4 | Mostrar números da fabricante e dos estudos independentes lado a lado, com aviso de que não são comparáveis; frase oficial "The risk is not zero" | Alta |
| E9 | Síntese | M5 → M6 | Ficha de delegação para um cenário de comunicação, com tabela de critérios | Média |
| E10 | Rótulos | Todo | Rótulos em inglês da ajuda en, equivalente da ajuda pt entre parênteses; parar/pausar não nomeado; tudo nas pendências | Alta |
| E11 | Carga | Todo | 100–130 min; "Mão na massa" com prompt-base em cada módulo | Média |

## 5. Roadmap de Expansão

| Tópico | Destino |
|---|---|
| Várias abas (grupo de abas do Claude) | Mencionado no M4; praticado no Hands-on (Oficina 3) |
| Atalhos e agendamento | M5 e Projeto Final do Hands-on |
| Gravação de fluxo | M5, só citação (painel clássico, rótulos divergentes) |
| 1Password para Claude | Menção como beta, só Mac |
| Claude Code com Chrome | Fronteira (curso Claude Code no VSCode) |
| Administração Team/Enterprise | Só o que o usuário vê (M2) |
| Estudos de mesma origem, iframes, JavaScript | Uma frase no M1; aprofundamento no curso Segurança em MCP |
| Caso brasileiro de comunicação | Não encontrado; declarar e usar cenários marcados como fictícios |
