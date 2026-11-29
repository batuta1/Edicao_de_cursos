# Relatório: MCP com ChatGPT - Hands-On (revisão de texto + inserção de blocos)

**Data:** 29/11/2026 (v1) · **Pacote final:** `Onda 2/05_ARQUIVOS_DE_TRABALHO/mcp-com-chatgpt/hands-on/mcp-hands-on-blocos/saidas/mcp-com-chatgpt-hands-on-scorm12-ELbyTHDw-REVISADO-v1.zip`
**Original do Articulate:** `04_NAO_REVISADO/mcp-com-chatgpt-hands-on/mcp-com-chatgpt-hands-on-scorm12-ELbyTHDw.zip` (cópia em `03_VERSOES_ANTIGAS/mcp-com-chatgpt/original-articulate/`)

## 1. Material-fonte e mapeamento

Fonte: `Pesquisa Conteudo Onda 2/Ementa Completa/mcp-com-chatgpt-hands-on/roteiros/roteiro-articulate-hands-on.md`.
O Articulate condensou as 5 oficinas em **3 lições**: L1 = Antes de Arregaçar + Oficina 1 + Oficina 2 · L2 = Oficina 3 (com a leitura da Oficina 1 repetida como aquecimento) · L3 = Oficina 4 + Projeto Final + A Parte dos Dez. Criar lições não é coberto pelas skills; cada oficina ganhou título e seções próprias dentro da lição.

Ficaram de fora no Articulate: **o texto da pauta** (sem ele não há exercício), o mapa das oficinas, os pontos de controle de todas as oficinas, o "Se travar" da Oficina 1, os quatro "Quer ir além?", os quatro passos e o checklist do Projeto Final, o passo opcional do servidor MCP personalizado, cinco dos dez hábitos e o "Conseguiu! E agora?". Tudo recuperado.

## 2. Revisão de texto (fase A)

Trabalho em `05_ARQUIVOS_DE_TRABALHO/mcp-com-chatgpt/hands-on/` (mapas em `mapas_handson.py`). **191 campos alterados** (L1 90 · L2 48 · L3 53). `validar_texto.py`: estrutura preservada, 191 = 191.

- Aberturas genéricas trocadas pelo "🎯 O problema" de cada oficina, com o que se usa e o tempo; títulos "Oficina N — …" e "Se travar na Oficina N".
- Processos com título "Mão na massa: Oficina N", passos verbatim (prompts em itálico, breadcrumbs em negrito) e o 🏁 ponto de controle do roteiro no resumo.
- L1: o accordion de preparação inventava "plano não permite integrações completas"; agora fala do limite real do Free e avisa do travessão no título do documento (– e não -), que impede o ChatGPT de achar o arquivo.
- L2: o accordion "dificuldade para excluir" virou a forma de desfazer pela própria Agenda; destaque final passou a pedir que as divergências sejam anotadas para o Projeto Final.
- L3: accordion dos riscos ligado à pauta (externo@exemplo.com, "Perguntar sempre", convite sem envio); processo final virou o "Feche" do Projeto Final; "Parabéns! Continue explorando…" trocado pelo "Conseguiu! E agora?" do roteiro.
- Questões: feedbacks reescritos (a primeira ganhou cenário: "encontrou, mas não listou nenhum horário"); gabaritos inalterados e coerentes com o roteiro.

Pacote só-texto: `03_VERSOES_ANTIGAS/mcp-com-chatgpt/fase-A-so-texto/…-REVISADO.zip` — `verificar_scorm.py` APROVADO (0 erros, 0 avisos).

## 3. Inserções (fase B)

| Lição | Posição | Blocos | Por quê |
|---|---|---|---|
| L1 | 4 | Título + lista: o mapa da mão na massa (5 etapas, tempos) | Tabela do roteiro ausente |
| L1 | 10 | HTML "Pauta – Semana de Planejamento" com botão de copiar | O texto da pauta não estava no curso |
| L1 | 17 | "Se travar na Oficina 1" (accordion, 3 itens) + "Quer ir além?" O1 (3 desafios com validação) | Ausentes |
| L1 | 26 | "Quer ir além?" O2 | Ausente |
| L2 | 9 | HTML "Como a sua Agenda deve ficar" (semana + checklist) | Conferência no serviço sem apoio visual |
| L2 | 12 | "Quer ir além?" O3 | Ausente |
| L3 | 11 | "Quer ir além?" O4 | Ausente |
| L3 | 17 | "Mão na massa: Projeto Final" (lista de 4 passos) + destaque 🤓 opcional (servidor OpenAI Docs MCP para Business/Enterprise) | Ausentes |
| L3 | 21 | HTML checklist "Como saber que terminou" + Continue `completeBlock` | Checklist do roteiro; trava o Continue |
| L3 | 25 | Parágrafo + lista dos dez hábitos | Só 5 estavam nos flashcards |

21 blocos novos. `validar.py` APROVADO (341 IDs distintos); `verificar_scorm.py` do v1 contra o revisado: APROVADO, 0 erros, 0 avisos.

## 4. Navegador (mock de LMS)

Visto: as 3 lições abertas com todos os Continue; blocos novos na ordem certa; pauta com 18 linhas e a linha de Observações; checklist da semana até 5/5; checklist do Projeto Final travando o Continue ("Complete the content above…") e liberando o restante da lição após os 5 itens; retomada (recarregar sem reset volta à lição 1 com o texto revisado); console sem erros; HTMLs sem rolagem lateral a 360 px.
Não verificado: o botão "Copiar" dentro da LMS real (no mock, a área de transferência depende do navegador; se bloquear, o texto fica selecionado para Ctrl+C); celular de verdade.

## 5. Decisões tomadas

- A lição 2 repete a leitura da Oficina 1 (o Articulate gerou assim). Em vez de removê-la (não permitido), virou "Aquecimento: retome a leitura da pauta", útil antes de criar eventos.
- O endereço do servidor OpenAI Docs MCP aparece como texto (`developers.openai.com/mcp`), sem link, como no roteiro.
