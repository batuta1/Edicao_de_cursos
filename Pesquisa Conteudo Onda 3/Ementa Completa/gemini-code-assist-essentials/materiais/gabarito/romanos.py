"""Conversão entre números inteiros e algarismos romanos.

GABARITO do curso Google Antigravity: uma solução possível, para comparar
depois de tentar. A do agente pode ser diferente e estar igualmente certa;
o que decide são os testes.
"""

_VALORES = [
    (1000, "M"),
    (900, "CM"),
    (500, "D"),
    (400, "CD"),
    (100, "C"),
    (90, "XC"),
    (50, "L"),
    (40, "XL"),
    (10, "X"),
    (9, "IX"),
    (5, "V"),
    (4, "IV"),
    (1, "I"),
]

_SIMBOLOS = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}


def para_romano(numero):
    """Converte um inteiro de 1 a 3999 em algarismos romanos.

    Usa os pares (valor, símbolo) em ordem decrescente, incluindo os casos
    de subtração (900 = CM, 4 = IV etc.).

    Raises:
        ValueError: se o número estiver fora do intervalo 1 a 3999.
    """
    if not 1 <= numero <= 3999:
        raise ValueError("O número precisa estar entre 1 e 3999.")
    resultado = ""
    for valor, simbolo in _VALORES:
        while numero >= valor:
            resultado += simbolo
            numero -= valor
    return resultado


def de_romano(texto):
    """Converte algarismos romanos (ex.: "XIV") em número inteiro (ex.: 14).

    Percorre o texto da esquerda para a direita: se um símbolo vale menos
    que o seguinte, ele é subtraído (IV = 5 - 1); senão, é somado.

    Raises:
        ValueError: se o texto estiver vazio ou tiver caractere inválido.
    """
    if not texto:
        raise ValueError("Texto vazio.")
    total = 0
    for i, letra in enumerate(texto):
        if letra not in _SIMBOLOS:
            raise ValueError(f"Caractere inválido: {letra!r}")
        valor = _SIMBOLOS[letra]
        proximo = _SIMBOLOS.get(texto[i + 1], 0) if i + 1 < len(texto) else 0
        if valor < proximo:
            total -= valor
        else:
            total += valor
    return total
