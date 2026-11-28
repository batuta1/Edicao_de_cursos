# Plano de Aula — Construindo Servidores MCP (Essentials)

## Identificação

| Campo | Definição |
|---|---|
| Curso | Construindo Servidores MCP |
| Natureza | Curto, introdutório e prático |
| Carga horária | 90 minutos |
| Público-alvo | Desenvolvedores e equipes de TI |
| Pré-requisitos | Conhecimento de MCP |
| Recursos necessários | Computador com Python |

### Objetivo Geral

O curso tem por finalidade apresentar a construção de servidores MCP, de modo que o participante
consiga criar um servidor e conectá-lo ao Claude.

### Competências a Desenvolver

Concluído o curso, o participante deverá demonstrar capacidade de:

1. Explicar o que é um servidor MCP.
2. Criar um servidor com o SDK.
3. Conectar o servidor ao Claude Desktop.
4. Publicar o servidor.

### Estrutura e Sequência dos Módulos

| Módulo | Título | Referência | Tempo |
|---|---|---|---|
| 1 | O que é um servidor MCP | Documentação MCP | 20 min |
| 2 | Criando o servidor com FastMCP | SDK Python | 25 min |
| 3 | Conectando ao Claude | Documentação MCP | 20 min |
| 4 | Publicando | Documentação MCP | 15 min |
| 5 | Síntese | — | 10 min |

---

# Módulo 1 — O que é um servidor MCP

> Ponto de partida.

### Objetivos de Aprendizagem

Ao final deste módulo, o participante deverá ser capaz de:

- Definir servidor MCP.
- Diferenciar tools, resources e prompts.

### Texto Descritivo

O Model Context Protocol é um padrão aberto que conecta modelos de linguagem a fontes externas. Um
servidor MCP expõe ferramentas, recursos e prompts. As ferramentas são funções que o modelo chama;
os recursos são dados; os prompts são modelos de instrução.

O servidor comunica-se com o cliente por JSON-RPC, por meio de transportes como stdio e HTTP com
SSE.

### Exercício Prático

Questão: o que um servidor MCP expõe? (a) tools, resources e prompts; (b) apenas APIs. Gabarito: (a).

---

# Módulo 2 — Criando o servidor com FastMCP

> Pressupõe o Módulo 1.

### Objetivos de Aprendizagem

- Instalar o SDK.
- Criar uma ferramenta.

### Texto Descritivo

Instala-se o SDK com `pip install mcp`. Em seguida importa-se `from mcp.server.fastmcp import
FastMCP` e cria-se o servidor com `FastMCP("nome")`. Cada ferramenta é uma função decorada com
`@mcp.tool()`. Para depurar, recomenda-se imprimir mensagens com `print()`.

### Exercício Prático

Criar uma ferramenta que some dois números (10 min). Critério de êxito: o servidor roda.

---

# Módulo 3 — Conectando ao Claude

> Pressupõe o Módulo 2.

### Objetivos de Aprendizagem

- Configurar o Claude Desktop.

### Texto Descritivo

Edita-se o arquivo de configuração do Claude Desktop e acrescenta-se o servidor em `mcpServers`.
Reinicia-se o aplicativo.

### Exercício Prático

Conectar o servidor (10 min). Critério de êxito: o servidor aparece no Claude.

---

# Módulo 4 — Publicando

> Pressupõe o Módulo 3.

### Objetivos de Aprendizagem

- Publicar o servidor.

### Texto Descritivo

O servidor pode ser publicado no npm ou no PyPI, ou hospedado em um serviço de nuvem.

### Exercício Prático

Questão: onde se publica um servidor? Gabarito: npm, PyPI ou nuvem.

---

# Módulo 5 — Síntese e Aplicação Integrada

### Exercício Prático

Construir um servidor com duas ferramentas e conectá-lo ao Claude.

| Critério | Atendido? |
|---|---|
| O servidor funciona | |

---

# Encerramento

O curso apresentou a construção de servidores MCP. Recomenda-se praticar.

> **Síntese:** construir um servidor MCP é simples.
