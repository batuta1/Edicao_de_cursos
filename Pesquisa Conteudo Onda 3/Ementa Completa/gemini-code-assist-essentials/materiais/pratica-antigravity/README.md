# pratica-antigravity

Repositório de prática **descartável** do curso Google Antigravity. Tudo aqui é fictício e pode ser
apagado e baixado de novo a qualquer momento. Não coloque nesta pasta nenhum código, chave ou dado
real.

## O que tem aqui

| Arquivo | O que é |
|---|---|
| `romanos.py` | `para_romano(numero)` converte inteiro em algarismos romanos; `de_romano(texto)` faz o caminho inverso (ainda não implementada) |
| `frete.py` | `calcular_frete(peso_kg, uf, expresso=False)`, código antigo de uma loja fictícia, sem testes |
| `tests/` | testes automáticos com `unittest`, que já vem com o Python |
| `docs/requisitos-frete.md` | nova regra de negócio pedida para o frete (Projeto Final) |

## Como rodar os testes

Na pasta do projeto, com Python 3.10 ou mais novo:

- Windows: `python -m unittest -v`
- macOS e Linux: `python3 -m unittest -v`

Nada precisa ser instalado: o `unittest` faz parte do Python.

## Situação inicial (é de propósito)

- Os 6 testes de `tests/test_para_romano.py` passam.
- Os 10 testes de `tests/test_de_romano.py` dão erro `NotImplementedError`, porque `de_romano` ainda
  não existe.
- `para_romano` tem um defeito que os testes atuais não pegam. Descobrir qual é faz parte do curso.

## Especificação de `de_romano`

- Recebe um texto com algarismos romanos maiúsculos (`I`, `V`, `X`, `L`, `C`, `D`, `M`) e devolve o
  inteiro correspondente, respeitando a regra da subtração (`IV` = 4, `IX` = 9, `XL` = 40,
  `XC` = 90, `CD` = 400, `CM` = 900).
- Texto vazio ou com qualquer outro caractere gera `ValueError`.
