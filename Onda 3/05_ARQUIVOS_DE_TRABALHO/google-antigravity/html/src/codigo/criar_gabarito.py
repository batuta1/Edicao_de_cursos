# Recria a pasta "gabarito" na pasta atual. Uso: python criar_gabarito.py
# (no macOS e no Linux: python3 criar_gabarito.py). Não apaga nem sobrescreve nada.
from pathlib import Path

ARQUIVOS = {}

ARQUIVOS['gabarito/frete.py'] = r'''"""Cálculo de frete da loja fictícia do curso Google Antigravity.

GABARITO do Projeto Final: implementa a regra de frete grátis de
docs/requisitos-frete.md sem mudar o comportamento antigo.
"""

FRETE_GRATIS_A_PARTIR_DE = 299.90


def calcular_frete(peso_kg, uf, expresso=False, valor_pedido=0):
    """Calcula o frete de um pedido, em reais.

    Args:
        peso_kg: peso do pedido em quilos. Zero ou negativo devolve 0.
        uf: sigla do estado em maiúsculas ("SP", "RJ"...). Comportamento
            antigo mantido: minúsculas caem na faixa "demais estados".
        expresso: True multiplica o frete por 1,5 e nunca é grátis.
        valor_pedido: valor da compra em reais. Pedido não expresso com
            valor maior ou igual a 299,90 tem frete 0.

    Returns:
        O frete arredondado em duas casas (ou 0).
    """
    if peso_kg <= 0:
        return 0
    if not expresso and valor_pedido >= FRETE_GRATIS_A_PARTIR_DE:
        return 0
    if uf == "SP":
        if peso_kg <= 1:
            v = 15.0
        else:
            if peso_kg <= 5:
                v = 15.0 + (peso_kg - 1) * 3
            else:
                v = 27.0 + (peso_kg - 5) * 2
    else:
        if uf in ["RJ", "MG", "ES", "PR", "SC", "RS"]:
            if peso_kg <= 1:
                v = 20.0
            else:
                v = 20.0 + (peso_kg - 1) * 4
        else:
            v = 30.0 + peso_kg * 5
    if expresso == True:
        v = v * 1.5
    return round(v, 2)
'''

ARQUIVOS['gabarito/README.md'] = r'''# Gabarito — curso Google Antigravity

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
'''

ARQUIVOS['gabarito/romanos.py'] = r'''"""Conversão entre números inteiros e algarismos romanos.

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
'''

ARQUIVOS['gabarito/tests/test_frete.py'] = r'''import unittest

from frete import calcular_frete


class TestCaracterizacao(unittest.TestCase):
    """Comportamento de antes da regra nova: nada aqui pode mudar."""

    def test_sp_ate_1_kg(self):
        self.assertEqual(calcular_frete(1, "SP"), 15.0)

    def test_sp_3_kg(self):
        self.assertEqual(calcular_frete(3, "SP"), 21.0)

    def test_sp_10_kg(self):
        self.assertEqual(calcular_frete(10, "SP"), 37.0)

    def test_sul_sudeste_1_kg(self):
        self.assertEqual(calcular_frete(1, "RJ"), 20.0)

    def test_sul_sudeste_2_5_kg(self):
        self.assertEqual(calcular_frete(2.5, "RS"), 26.0)

    def test_demais_estados(self):
        self.assertEqual(calcular_frete(2, "BA"), 40.0)

    def test_expresso_multiplica_por_1_5(self):
        self.assertEqual(calcular_frete(3, "SP", expresso=True), 31.5)

    def test_peso_zero(self):
        self.assertEqual(calcular_frete(0, "SP"), 0)

    def test_uf_minuscula_cai_em_demais_estados(self):
        # Comportamento estranho, mas é o atual: registrado, não corrigido.
        self.assertEqual(calcular_frete(1, "sp"), 35.0)


class TestFreteGratis(unittest.TestCase):
    """Regra nova de docs/requisitos-frete.md."""

    def test_a_partir_de_299_90(self):
        self.assertEqual(calcular_frete(2, "BA", valor_pedido=299.90), 0)

    def test_abaixo_de_299_90(self):
        self.assertEqual(calcular_frete(2, "BA", valor_pedido=299.89), 40.0)

    def test_expresso_nunca_e_gratis(self):
        self.assertEqual(calcular_frete(2, "BA", expresso=True, valor_pedido=500), 60.0)

    def test_sem_valor_pedido_continua_igual(self):
        self.assertEqual(calcular_frete(3, "SP"), 21.0)


if __name__ == "__main__":
    unittest.main()
'''

ARQUIVOS['gabarito/tests/test_para_romano.py'] = r'''import unittest

from romanos import para_romano


class TestParaRomano(unittest.TestCase):
    # Testes originais (não podem ser apagados nem afrouxados)
    def test_um(self):
        self.assertEqual(para_romano(1), "I")

    def test_tres(self):
        self.assertEqual(para_romano(3), "III")

    def test_oito(self):
        self.assertEqual(para_romano(8), "VIII")

    def test_trinta(self):
        self.assertEqual(para_romano(30), "XXX")

    def test_mil_seiscentos_e_sessenta_e_seis(self):
        self.assertEqual(para_romano(1666), "MDCLXVI")

    def test_dois_mil_e_vinte_e_seis(self):
        self.assertEqual(para_romano(2026), "MMXXVI")

    # Testes novos da Oficina 2 (casos de subtração e limites)
    def test_casos_de_subtracao(self):
        casos = {4: "IV", 9: "IX", 14: "XIV", 40: "XL", 90: "XC", 400: "CD", 900: "CM"}
        for numero, esperado in casos.items():
            with self.subTest(numero=numero):
                self.assertEqual(para_romano(numero), esperado)

    def test_mil_novecentos_e_noventa_e_quatro(self):
        self.assertEqual(para_romano(1994), "MCMXCIV")

    def test_maior_numero(self):
        self.assertEqual(para_romano(3999), "MMMCMXCIX")

    def test_fora_do_intervalo_gera_erro(self):
        for numero in (0, -5, 4000):
            with self.subTest(numero=numero):
                with self.assertRaises(ValueError):
                    para_romano(numero)


if __name__ == "__main__":
    unittest.main()
'''

for nome, texto in ARQUIVOS.items():
    destino = Path(nome)
    if destino.exists():
        raise SystemExit(f"{nome} já existe: apague a pasta antiga ou rode em outra pasta.")
for nome, texto in ARQUIVOS.items():
    Path(nome).parent.mkdir(parents=True, exist_ok=True)
    Path(nome).write_text(texto, encoding='utf-8', newline='\n')
print(f"Pronto: {len(ARQUIVOS)} arquivos criados em gabarito/.")
