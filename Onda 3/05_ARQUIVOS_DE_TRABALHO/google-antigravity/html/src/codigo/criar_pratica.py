# Recria a pasta "pratica-antigravity" na pasta atual. Uso: python criar_pratica.py
# (no macOS e no Linux: python3 criar_pratica.py). Não apaga nem sobrescreve nada.
from pathlib import Path

ARQUIVOS = {}

ARQUIVOS['pratica-antigravity/.gitignore'] = r'''__pycache__/
.venv/
.env
'''

ARQUIVOS['pratica-antigravity/frete.py'] = r'''def calcular_frete(peso_kg, uf, expresso=False):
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
'''

ARQUIVOS['pratica-antigravity/README.md'] = r'''# pratica-antigravity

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
'''

ARQUIVOS['pratica-antigravity/romanos.py'] = r'''"""Conversão entre números inteiros e algarismos romanos."""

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
'''

ARQUIVOS['pratica-antigravity/docs/requisitos-frete.md'] = r'''# Requisitos — frete grátis (pedido da área comercial)

Loja fictícia. Pedido aberto em 13/12/2026.

## Como o frete funciona hoje (não pode mudar)

A função `calcular_frete(peso_kg, uf, expresso=False)` em `frete.py` já está em produção. Nenhum
resultado que ela devolve hoje pode mudar para os pedidos que não se encaixam na regra nova. Antes
de mexer, registre o comportamento atual em testes (testes de caracterização).

## Regra nova

1. A função passa a aceitar um quarto parâmetro, `valor_pedido`, em reais, com valor padrão `0`.
   Quem chama a função sem esse parâmetro continua recebendo exatamente o mesmo resultado de hoje.
2. Pedido **não expresso** com `valor_pedido` maior ou igual a **299,90** tem frete **0**, para
   qualquer UF.
3. Pedido **expresso** nunca tem frete grátis: o cálculo continua o de hoje, mesmo acima de 299,90.

## Fora do escopo

- Não corrija outros comportamentos estranhos que encontrar (anote-os em `NOTAS.md`). Por exemplo:
  hoje a UF precisa vir em maiúsculas.
- Não mude o arredondamento nem as faixas de peso.

## Exemplos para conferir

| Chamada | Resultado esperado |
|---|---|
| `calcular_frete(2, "BA")` | `40.0` (igual a hoje) |
| `calcular_frete(2, "BA", valor_pedido=299.90)` | `0` |
| `calcular_frete(2, "BA", valor_pedido=299.89)` | `40.0` |
| `calcular_frete(2, "BA", expresso=True, valor_pedido=500)` | `60.0` |
'''

ARQUIVOS['pratica-antigravity/tests/test_de_romano.py'] = r'''import unittest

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
'''

ARQUIVOS['pratica-antigravity/tests/test_para_romano.py'] = r'''import unittest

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
'''

ARQUIVOS['pratica-antigravity/tests/__init__.py'] = r''''''

for nome, texto in ARQUIVOS.items():
    destino = Path(nome)
    if destino.exists():
        raise SystemExit(f"{nome} já existe: apague a pasta antiga ou rode em outra pasta.")
for nome, texto in ARQUIVOS.items():
    Path(nome).parent.mkdir(parents=True, exist_ok=True)
    Path(nome).write_text(texto, encoding='utf-8', newline='\n')
print(f"Pronto: {len(ARQUIVOS)} arquivos criados em pratica-antigravity/.")
