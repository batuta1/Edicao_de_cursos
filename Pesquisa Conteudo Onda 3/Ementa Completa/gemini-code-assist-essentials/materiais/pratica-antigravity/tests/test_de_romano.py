import unittest

from romanos import de_romano


class TestDeRomano(unittest.TestCase):
    def test_um(self):
        self.assertEqual(de_romano("I"), 1)

    def test_tres(self):
        self.assertEqual(de_romano("III"), 3)

    def test_quatro(self):
        self.assertEqual(de_romano("IV"), 4)

    def test_nove(self):
        self.assertEqual(de_romano("IX"), 9)

    def test_quatorze(self):
        self.assertEqual(de_romano("XIV"), 14)

    def test_quarenta(self):
        self.assertEqual(de_romano("XL"), 40)

    def test_mil_novecentos_e_noventa_e_quatro(self):
        self.assertEqual(de_romano("MCMXCIV"), 1994)

    def test_dois_mil_e_vinte_e_seis(self):
        self.assertEqual(de_romano("MMXXVI"), 2026)

    def test_texto_vazio_gera_erro(self):
        with self.assertRaises(ValueError):
            de_romano("")

    def test_letra_invalida_gera_erro(self):
        with self.assertRaises(ValueError):
            de_romano("XIZ")


if __name__ == "__main__":
    unittest.main()
