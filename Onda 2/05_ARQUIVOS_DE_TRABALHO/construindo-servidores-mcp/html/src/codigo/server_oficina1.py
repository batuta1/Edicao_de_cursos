import logging
from typing import Annotated, TypedDict

import httpx2
from pydantic import Field
from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError
from mcp.types import ToolAnnotations

logger = logging.getLogger(__name__)
mcp = MCPServer("servidor-brasil")
SO_LEITURA = ToolAnnotations(readOnlyHint=True, openWorldHint=True)


class Endereco(TypedDict):
    rua: str
    bairro: str
    cidade: str
    uf: str


@mcp.tool(annotations=SO_LEITURA)
async def consultar_cep(
    cep: Annotated[str, Field(description="CEP com 8 dígitos, só números (ex.: 01310100)", pattern=r"^\d{8}$")],
) -> Endereco:
    """Consulta um CEP brasileiro e devolve rua, bairro, cidade e UF. Use quando precisar completar um endereço."""
    logger.info("consultando CEP %s", cep)
    async with httpx2.AsyncClient() as cliente:
        resposta = await cliente.get(f"https://brasilapi.com.br/api/cep/v2/{cep}", timeout=20)
    if resposta.status_code != 200:
        raise ToolError(f"CEP {cep} não encontrado.")
    d = resposta.json()
    return {"rua": d["street"], "bairro": d["neighborhood"], "cidade": d["city"], "uf": d["state"]}


if __name__ == "__main__":
    mcp.run(transport="stdio")
