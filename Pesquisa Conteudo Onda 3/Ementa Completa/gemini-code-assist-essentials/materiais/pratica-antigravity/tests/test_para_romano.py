import unittest

from romanos import para_romano


class TestParaRomano(unittest.TestCase):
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


if __name__ == "__main__":
    unittest.main()
