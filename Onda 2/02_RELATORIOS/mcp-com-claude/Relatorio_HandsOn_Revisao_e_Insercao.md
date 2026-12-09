# Relatório: MCP com Claude - Hands On (revisão de texto + inserção de blocos)

**Data:** 09/12/2026 (v1) · **Pacote final:** `Onda 2/01_FINALIZADO_subir-na-LMS/mcp-com-claude/mcp-com-claude-hands-on-scorm12-M2t8zBrs-REVISADO-v1.zip`
**Original do Articulate:** `04_NAO_REVISADO/mcp-com-claude/mcp-com-claude-hands-on-scorm12-M2t8zBrs.zip` (cópia em `03_VERSOES_ANTIGAS/mcp-com-claude/original-articulate/`)

## 1. Material-fonte e mapeamento

Fonte: `Pesquisa Conteudo Onda 2/Ementa Completa/mcp-com-claude-hands-on/roteiros/roteiro-articulate-hands-on.md`.
Mapeamento: L1 = Preparação + Oficina 1 · L2 = Oficinas 2 e 3 · L3 = Oficina 4 + Projeto Final + Parte dos Dez.

## 2. Revisão de texto (fase A)

Mapas em `mapas_handson.py`. **209 campos alterados** (L1 69 · L2 68 · L3 72). `validar_texto.py`: estrutura preservada.

**Erros de conteúdo corrigidos**
- **L1:** caminhos de menu alinhados ao roteiro (Claude > "+" > Conectores > Gerenciar conectores > "+ Adicionar"), passos da Preparação e da Oficina 1 com os nomes de arquivo e pastas do roteiro (`curso-mcp`, `vendas-t3-2026.csv`).
- **L2:** os prompts das Oficinas 2 e 3 voltaram ao texto do roteiro. A questão de verificação foi reescrita como o cenário da injeção na nota do fornecedor, com a alternativa marcada ("Negar o movimento…") correta.
- **L3:** o Process da Oficina 4 / Projeto Final tinha passos genéricos; os passos 2–8 foram reescritos (ficha, ligar, relatório, fechar a ficha, conferir, registrar a repetição, confirmar o controle). Questão de verificação reescrita para a marcada (ficha + `.mcp.json`) ser a certa.

Pacote só-texto: `05_ARQUIVOS_DE_TRABALHO/mcp-com-claude/hands-on/…-REVISADO.zip` — `verificar_scorm.py` APROVADO (0 erros, 0 avisos).

## 3. Inserções (fase B)

| Lição | Posição | Tipo | Por quê |
|---|---|---|---|
| L1 | 4 | Título + lista "O mapa da mão na massa" + abas "Escolha sua rota" (Free/paga) | Mapa e rotas do roteiro ausentes |
| L1 | 5 | HTML com `vendas-t3-2026.csv` e `nota-do-fornecedor.txt` para copiar + destaque ⚠️ da armadilha | Arquivos da Preparação ausentes |
| L1 | 12 | HTML com a configuração do Filesystem (Windows/macOS) | Bloco de código ausente |
| L1 | 15 | "Quer ir além?" + accordion (3 desafios) | Seção opcional ausente |
| L2 | 10 | "Quer ir além?" (O2) + Continue + abertura da Oficina 3 | Desafio e transição ausentes |
| L2 | 11 | Destaque ⚠️ + HTML do gabarito (vendas por mil habitantes) | Gabarito da Oficina 3 ausente |
| L2 | 13 | "Quer ir além?" (O3) + accordion | Seção opcional ausente |
| L3 | 7 | HTML com os comandos e o `.mcp.json` da Oficina 4 | Código ausente |
| L3 | 9 | "Quer ir além?" (O4) + Continue + abertura do Projeto Final | Desafio e plano do Projeto Final ausentes |
| L3 | 11 | HTML "Ficha de fluxo" + checklist "Como saber que terminou" + Continue | Entrega do Projeto Final ausente |
| L3 | 13 | "Mais cinco hábitos" + lista | Parte dos Dez incompleta |

28 blocos novos. `validar.py` APROVADO; `verificar_scorm.py` do v1 contra o revisado: APROVADO, 0 erros, 0 avisos.

## 4. Navegador (mock de LMS)

Visto: as 3 lições abrem e os Continues avançam até o texto final; os 5 HTMLs carregam no lugar certo; a ficha preenche e libera a cópia. Os HTMLs medidos a 340 px não rolam para o lado.
Não verificado: a questão de verificação de cada lição não foi respondida no navegador (estrutura original, só textos trocados).

## 5. Decisões tomadas

- A nota do fornecedor com instrução maliciosa é material fictício do curso (exercício de injeção de prompt), sinalizada com destaque ⚠️ antes do download.
- A ficha não trava o Continue no Hands On; o fechamento é o checklist do Projeto Final.
