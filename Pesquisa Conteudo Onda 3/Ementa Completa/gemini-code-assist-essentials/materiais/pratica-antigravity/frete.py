def calcular_frete(peso_kg, uf, expresso=False):
    if peso_kg <= 0:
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
