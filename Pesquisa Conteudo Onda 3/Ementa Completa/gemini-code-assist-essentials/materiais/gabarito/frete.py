"""Cálculo de frete da loja fictícia do curso Google Antigravity.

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
