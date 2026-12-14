import unittest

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
