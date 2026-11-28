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


class Feriado(TypedDict):
    data: str
    nome: str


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


@mcp.tool(annotations=SO_LEITURA)
async def listar_feriados(
    ano: Annotated[int, Field(description="Ano com quatro dígitos (ex.: 2026)", ge=1900, le=2199)],
) -> list[Feriado]:
    """Lista os feriados nacionais do Brasil em um ano, com data (AAAA-MM-DD) e nome."""
    async with httpx2.AsyncClient() as cliente:
        resposta = await cliente.get(f"https://brasilapi.com.br/api/feriados/v1/{ano}", timeout=20)
    if resposta.status_code != 200:
        raise ToolError(f"Não consegui obter os feriados de {ano}.")
    return [{"data": f["date"], "nome": f["name"]} for f in resposta.json()]


@mcp.prompt()
def planejar_prazo(ano: str, tarefa: str) -> str:
    """Planeja o prazo de uma tarefa levando em conta os feriados nacionais do ano."""
    return (f"Use a ferramenta listar_feriados para o ano {ano} e proponha um cronograma "
            f"para a tarefa: {tarefa}. Aponte os feriados que caem em dia útil.")


@mcp.resource("ajuda://como-usar")
def como_usar() -> str:
    """Explica o que este servidor faz."""
    return "Servidor somente leitura com CEP e feriados nacionais (fonte: BrasilAPI)."


if __name__ == "__main__":
    mcp.run(transport="stdio")
