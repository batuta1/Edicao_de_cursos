class Feriado(TypedDict):
    data: str
    nome: str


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
