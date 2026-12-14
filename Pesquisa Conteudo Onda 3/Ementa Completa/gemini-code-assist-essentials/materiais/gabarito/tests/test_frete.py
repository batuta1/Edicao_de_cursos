import unittest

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
