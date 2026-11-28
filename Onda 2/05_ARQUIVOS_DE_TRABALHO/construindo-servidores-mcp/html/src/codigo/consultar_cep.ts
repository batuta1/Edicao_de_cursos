server.registerTool(
  "consultar_cep",
  {
    description: "Consulta um CEP brasileiro e devolve rua, bairro, cidade e UF.",
    inputSchema: z.object({
      cep: z.string().regex(/^\d{8}$/).describe("CEP com 8 dígitos, só números (ex.: 01310100)"),
    }),
  },
  async ({ cep }) => {
    const r = await fetch(`https://brasilapi.com.br/api/cep/v2/${cep}`);
    if (!r.ok) {
      return { content: [{ type: "text", text: `CEP ${cep} não encontrado.` }], isError: true };
    }
    const d = (await r.json()) as { street: string; neighborhood: string; city: string; state: string };
    return { content: [{ type: "text", text: `${d.street}, ${d.neighborhood}, ${d.city}-${d.state}` }] };
  },
);
