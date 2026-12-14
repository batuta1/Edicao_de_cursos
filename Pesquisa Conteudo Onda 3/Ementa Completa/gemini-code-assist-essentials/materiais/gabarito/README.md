# Gabarito — curso Google Antigravity

Abra só depois de tentar. Uma solução possível para as Oficinas 2 e 3 e para o Projeto Final; a do
agente pode ser diferente e estar certa. Quem decide são os testes.

| Arquivo | Substitui / acrescenta |
|---|---|
| `romanos.py` | `para_romano` corrigida (1 a 3999, subtração, `ValueError` fora do intervalo) e `de_romano` implementada |
| `tests/test_para_romano.py` | os 6 testes originais, intactos, mais 4 testes novos (casos de subtração, 1994, 3999, fora do intervalo) |
| `frete.py` | regra de frete grátis com `valor_pedido` e docstring |
| `tests/test_frete.py` | 9 testes de caracterização (comportamento antigo) + 4 da regra nova |

Para conferir: copie estes arquivos sobre uma cópia limpa de `pratica-antigravity` e rode
`python -m unittest -v` (macOS e Linux: `python3 -m unittest -v`). Resultado esperado:
`Ran 33 tests` e `OK`. Conferido em 13/12/2026 com Python 3.14 no Windows.
