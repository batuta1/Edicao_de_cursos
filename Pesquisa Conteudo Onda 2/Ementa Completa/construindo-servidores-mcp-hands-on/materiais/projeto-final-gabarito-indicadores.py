from typing import Annotated, TypedDict

import httpx2
from pydantic import Field
from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError
from mcp.types import ToolAnnotations

mcp = MCPServer("indicadores-bcb")
SO_LEITURA = ToolAnnotations(readOnlyHint=True, openWorldHint=True)
Ano = Annotated[int, Field(description="Ano com quatro dígitos, de 1995 em diante (ex.: 2025)", ge=1995, le=2100)]


class Mes(TypedDict):
    mes: str
    ipca: float


class Acumulado(TypedDict):
    ano: int
    meses: int
    acumulado_pct: float


async def serie_ipca(ano: int) -> list[dict]:
    url = ("https://api.bcb.gov.br/dados/serie/bcdata.sgs.433/dados"
           f"?formato=json&dataInicial=01/01/{ano}&dataFinal=31/12/{ano}")
    async with httpx2.AsyncClient() as cliente:
        resposta = await cliente.get(url, timeout=30)
    if resposta.status_code != 200 or not resposta.json():
        raise ToolError(f"O Banco Central não tem dados do IPCA para {ano}.")
    return resposta.json()


@mcp.tool(annotations=SO_LEITURA)
async def ipca_mensal(ano: Ano) -> list[Mes]:
    """Devolve a variação do IPCA (%) em cada mês do ano, segundo o Banco Central (série SGS 433)."""
    return [{"mes": d["data"][3:], "ipca": float(d["valor"])} for d in await serie_ipca(ano)]


@mcp.tool(annotations=SO_LEITURA)
async def ipca_acumulado(ano: Ano) -> Acumulado:
    """Calcula o IPCA acumulado no ano (%), compondo os meses: produto de (1 + taxa/100), menos 1."""
    dados = await serie_ipca(ano)
    fator = 1.0
    for d in dados:
        fator *= 1 + float(d["valor"]) / 100
    return {"ano": ano, "meses": len(dados), "acumulado_pct": round((fator - 1) * 100, 2)}


if __name__ == "__main__":
    mcp.run(transport="stdio")
