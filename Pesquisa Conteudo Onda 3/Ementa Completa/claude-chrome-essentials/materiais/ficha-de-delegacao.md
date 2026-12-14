# Ficha de delegação (modelo e exemplo)

Material para o Módulo 4 e o Módulo 6 do Essentials e para o Projeto Final do Hands-on. A ficha
obriga a decidir, antes de abrir o painel, o que o Claude pode fazer, onde e com que dados. Os
campos seguem as boas práticas da ajuda "Use Claude in Chrome safely" e da Claude Academy.

## Modelo (copie e preencha)

"""
FICHA DE DELEGAÇÃO
1. Tarefa (o resultado que eu quero, em uma frase):
2. Sites permitidos (só estes):
3. Dados que o Claude vai ver ou digitar (fictícios? pessoais? de terceiros?):
4. Pode ser delegada? (sim / não / só uma parte — e por quê):
5. Modo de permissão e justificativa (Manual / Auto; Skip só com confiança total):
6. Permissão por site (só esta ação / sempre / recusar):
7. Ponto de parada (onde o Claude deve parar e me mostrar antes de seguir):
8. O que o Claude NÃO deve fazer:
9. Como vou conferir o resultado:
10. Faxina no fim (sites a revogar, sessão a apagar):
11. Prompt final:
"""

## Exemplo preenchido (levantamento de preços em loja de treino)

"""
FICHA DE DELEGAÇÃO
1. Tarefa: tabela com título e preço de todos os livros da categoria Travel, com o mais barato e o mais caro.
2. Sites permitidos: books.toscrape.com (loja fictícia feita para treinar automação).
3. Dados: nenhum dado pessoal; só títulos e preços públicos.
4. Pode ser delegada? Sim: leitura em site de treino, sem compra e sem login.
5. Modo: Manual na primeira execução, para ver cada passo; Auto nas seguintes.
6. Permissão: só esta ação ("Allow this action" ou "Allow this time only").
7. Ponto de parada: antes de clicar em qualquer botão que não seja de navegação entre páginas.
8. Não fazer: clicar em "Add to basket"; abrir outro site.
9. Conferência: 11 linhas; mais barato £23.21; mais caro £56.88 (resultados-esperados.md).
10. Faxina: conferir Extension settings > Your approved sites e revogar books.toscrape.com, se estiver lá.
11. Prompt final: Use só o site books.toscrape.com. Na categoria Travel, liste numa tabela o título e
o preço de cada livro. Depois diga qual é o mais barato e qual é o mais caro. Não clique em nenhum
botão de compra. Se precisar de outro site, pare e me pergunte.
"""

## Critérios de uma ficha bem feita

| Critério | Atendido? |
|---|---|
| A tarefa tem um resultado verificável (número, tabela, página de confirmação) | |
| Os sites permitidos estão listados e o prompt manda parar fora deles | |
| Dados pessoais reais não entram (ou a tarefa não é delegada) | |
| O modo é justificado e não é Skip | |
| Há um ponto de parada antes de qualquer envio, exclusão ou ação irreversível | |
| A conferência compara o resultado com a fonte, item a item | |
| A faxina inclui revogar os sites aprovados | |
