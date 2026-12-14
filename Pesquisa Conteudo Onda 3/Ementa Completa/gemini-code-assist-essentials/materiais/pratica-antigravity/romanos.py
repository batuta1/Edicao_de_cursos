"""Conversão entre números inteiros e algarismos romanos."""

_VALORES = [
    (1000, "M"),
    (500, "D"),
    (100, "C"),
    (50, "L"),
    (10, "X"),
    (5, "V"),
    (1, "I"),
]


def para_romano(numero):
    resultado = ""
    for valor, simbolo in _VALORES:
        while numero >= valor:
            resultado += simbolo
            numero -= valor
    return resultado


def de_romano(texto):
    """Converte algarismos romanos (ex.: "XIV") em número inteiro (ex.: 14).

    Ainda não implementada: a especificação está no README e nos testes
    de tests/test_de_romano.py.
    """
    raise NotImplementedError("de_romano ainda não foi implementada")
