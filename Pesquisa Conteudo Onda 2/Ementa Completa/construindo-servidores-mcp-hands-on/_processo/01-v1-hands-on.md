# Construindo Servidores MCP Para Leigos — Curso Hands-on

*No fim, você terá seu próprio servidor MCP.*

## Antes de Arregaçar as Mangas

Você vai construir um servidor MCP.

O que você precisa ter aberto agora:

- Terminal.
- Claude Desktop.

> 🔑 Regra de ouro: teste tudo.

## O Mapa da Mão na Massa

| Oficina | O problema que você vai resolver | Tempo |
|---|---|---|
| 1 | Instalar o SDK | 15 min |
| 2 | Criar uma ferramenta | 15 min |
| 3 | Conectar ao Claude | 15 min |
| 4 | Publicar | 15 min |
| Projeto Final | Servidor completo | 20 min |

---

# Oficina 1 — Instale o SDK

### 🎯 O Problema

Você precisa do SDK do MCP.

### 🧰 O que você vai usar

- Terminal.

### 👐 Mão na massa

1. Rode `pip install mcp`.
2. Crie `server.py` com `from mcp.server.fastmcp import FastMCP`.

### ✅ Deu certo?

O comando terminou sem erro.

### 🚑 Se travar

| Problema | O que fazer |
|---|---|
| Erro no pip | Atualize o pip |

### 🚀 Quer ir além?

Experimente o SDK TypeScript.

---

# Oficina 2 — Crie uma ferramenta

### 🎯 O Problema

Seu servidor precisa fazer algo.

### 👐 Mão na massa

1. Escreva uma função `add(a, b)` com `@mcp.tool()`.
2. Rode `python server.py`.

### ✅ Deu certo?

O servidor ficou rodando.

---

# Oficina 3 — Conecte ao Claude

### 👐 Mão na massa

1. Abra o arquivo de configuração do Claude Desktop.
2. Adicione o servidor.
3. Reinicie o Claude.

### ✅ Deu certo?

Aparece um ícone de ferramenta.

---

# Oficina 4 — Publique

### 👐 Mão na massa

1. Publique no PyPI.

### ✅ Deu certo?

O pacote está no PyPI.

---

# Projeto Final — Servidor completo

### 🎯 A missão

Crie um servidor com três ferramentas.

### 🏁 Como saber que terminou

- [ ] Funciona no Claude.

# A Parte dos Dez — Dicas de MCP

1. Use nomes claros.
2. Teste sempre.

## Conseguiu! E agora?

Parabéns! Continue praticando.
