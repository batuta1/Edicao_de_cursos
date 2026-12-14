# Requisitos — frete grátis (pedido da área comercial)

Loja fictícia. Pedido aberto em 13/12/2026.

## Como o frete funciona hoje (não pode mudar)

A função `calcular_frete(peso_kg, uf, expresso=False)` em `frete.py` já está em produção. Nenhum
resultado que ela devolve hoje pode mudar para os pedidos que não se encaixam na regra nova. Antes
de mexer, registre o comportamento atual em testes (testes de caracterização).

## Regra nova

1. A função passa a aceitar um quarto parâmetro, `valor_pedido`, em reais, com valor padrão `0`.
   Quem chama a função sem esse parâmetro continua recebendo exatamente o mesmo resultado de hoje.
2. Pedido **não expresso** com `valor_pedido` maior ou igual a **299,90** tem frete **0**, para
   qualquer UF.
3. Pedido **expresso** nunca tem frete grátis: o cálculo continua o de hoje, mesmo acima de 299,90.

## Fora do escopo

- Não corrija outros comportamentos estranhos que encontrar (anote-os em `NOTAS.md`). Por exemplo:
  hoje a UF precisa vir em maiúsculas.
- Não mude o arredondamento nem as faixas de peso.

## Exemplos para conferir

| Chamada | Resultado esperado |
|---|---|
| `calcular_frete(2, "BA")` | `40.0` (igual a hoje) |
| `calcular_frete(2, "BA", valor_pedido=299.90)` | `0` |
| `calcular_frete(2, "BA", valor_pedido=299.89)` | `40.0` |
| `calcular_frete(2, "BA", expresso=True, valor_pedido=500)` | `60.0` |
