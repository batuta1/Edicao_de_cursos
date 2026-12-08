# Relatório: Segurança em MCP - Hands On (revisão de texto + inserção de blocos)

**Data:** 08/12/2026 (v1) · **Pacote final:** `Onda 2/01_FINALIZADO_subir-na-LMS/seguranca-em-mcp/seguranca-em-mcp-hands-on-scorm12-BuMiAbTS-REVISADO-v1.zip`
**Original do Articulate:** `04_NAO_REVISADO/seguranca em mcp/seguranca-em-mcp-hands-on-scorm12-BuMiAbTS.zip` (cópia em `03_VERSOES_ANTIGAS/seguranca-em-mcp/original-articulate/`)

## 1. Material-fonte e mapeamento

Fonte: `Pesquisa Conteudo Onda 2/Ementa Completa/seguranca-em-mcp-essentials/roteiros/roteiro-articulate-hands-on.md`.
O Articulate fez 3 lições: **L1** = Preparação + Oficina 1 + **Oficina 3** (a O3 ficou antes da O2); **L2** = Oficina 2; **L3** = Oficina 4 + Projeto Final + A Parte dos Dez. A ordem não pode ser mudada sem mover blocos; o mapa inserido na L1 diz onde está cada oficina.

## 2. Revisão de texto (fase A)

Mapas em `05_ARQUIVOS_DE_TRABALHO/seguranca-em-mcp/mapas_handson.py`. **189 campos alterados** (L1 84 · L2 46 · L3 59). `validar_texto.py`: estrutura preservada, 189 = 189.

**Erros de conteúdo corrigidos**
- **L1 — questão do cenário:** as alternativas A e D eram iguais ("Agenda e pesquisa na web" × "Pesquisa na web e agenda"), e a correta ("E-mail e Drive de contratos") ignorava que o Drive não traz conteúdo de terceiros e que o pdf-tools-mcp reúne as três propriedades. Reescrita: "qual par reúne, cada um sozinho, as três colunas?" → **E-mail e pdf-tools-mcp** (mesma alternativa B, mesmo id).
- **L1 — cenário:** o accordion trazia "Risco: …" inventados por conector e omitia "todas as conversas", "Sempre permitir" e "sem painel de administrador"; voltou ao texto do roteiro (fictício).
- **L1 — Oficinas 1 e 3:** faltavam o problema, "o que você vai usar", o prompt da Oficina 1, o "Deu certo?" da O1, os passos de `+ > Conectores` e do Cowork (rota Claude), o passo da pesquisa aprofundada (rota ChatGPT) e o prompt de fechamento; restaurados dentro dos Process.
- **L2:** a proposta tinha uma tag quebrada (`<brCondições`), e a descrição da ferramenta tinha perdido o trecho `<IMPORTANTE>`; corrigidos. As "Análises" que entregavam a resposta saíram. Restaurados o problema, "Não clique no link" e os prompts como blocos `"""`.
- **L3:** faltavam o calibre com o CVE-2025-6514 no NVD, o registro oficial `registry.modelcontextprotocol.io`, a missão do Projeto Final e o passo "escolha um servidor". **A Parte dos Dez tinha só 6 hábitos, reescritos** ("Revise conectores todo mês", "Sempre registre o cuidado com dados de clientes"…); voltou à lista completa e verbatim.
- **L3 — múltipla resposta (checklist):** enunciado "Quais salvaguardas estão presentes no seu plano?" → "Marque o que o seu plano já cumpre (todos os itens precisam estar no plano)"; feedbacks ajustados. As 7 alternativas continuam corretas (gabarito e textos das alternativas inalterados).

**Demais melhorias:** objetivos padronizados; "Se travar" com títulos por oficina; Ponto de controle de cada oficina restaurado; textos fiéis ao roteiro (o curso é Hands-on, "Para Leigos").

Pacote só-texto: `03_VERSOES_ANTIGAS/seguranca-em-mcp/fase-A-so-texto/…-REVISADO.zip` — `verificar_scorm.py` APROVADO (0 erros, 7 avisos pré-existentes).

## 3. Inserções (fase B)

Roteiros em `gerar_roteiros.py`. Posições = índice no curso revisado (antes das inserções).


| Lição | Posição | Tipo | Por quê |
|---|---|---|---|
| L1 | 7 | Título + lista "O mapa da mão na massa" (5 etapas, com onde está cada uma) | Mapa do roteiro ausente; orienta a ordem trocada pelo Articulate |
| L1 | 12 | Título + accordion "Quer ir além?" da Oficina 1 | Desafios do roteiro ausentes |
| L1 | 18 | Título + accordion "Quer ir além?" da Oficina 3 | Idem |
| L2 | 8 | HTML "Confira suas anotações" (6 trechos da proposta + 6 frases da ferramenta) | Correção linha a linha do exercício central |
| L2 | 12 | Título + accordion "Quer ir além?" da Oficina 2 | Desafios ausentes |
| L3 | 10 | Título + accordion "Quer ir além?" da Oficina 4 | Desafios ausentes |
| L3 | 12 | Destaque 🤓 OAB (opcional) + HTML "Plano de salvaguardas em uma página" (10 campos, copia o plano) | Dica do roteiro ausente; o Projeto Final não tinha onde ser montado |
| L3 | 14 | Título + texto "Conseguiu! E agora?" | Fechamento do roteiro ausente |

14 blocos novos. `validar.py` APROVADO (275 IDs distintos); `verificar_scorm.py` do v1 contra o revisado: APROVADO, 0 erros, 7 avisos.

## 4. Validações

- Fase A: `validar_texto.py` sem divergência estrutural.
- Ponte e final: `verificar_scorm.py` APROVADO. Os 7 avisos são da questão de múltipla resposta da L3 (`correct/corrects` com texto), já presentes no original do Articulate; a correção usa `answers[].correct` (todas corretas, como no original).

## 5. Navegador (mock de LMS)

Visto: L3 inteira (Quer ir além na posição, Projeto Final, plano HTML com altura automática de 1114 px e 10 campos, A Parte dos Dez completa, "Conseguiu!" no fim); console sem erros. As duas atividades HTML testadas isoladamente até o fim, sem rolagem lateral a 360 px.
Não verificado: L1 e L2 não foram percorridas no mock (só validação estrutural e o HTML da L2 isolado).

## 6. Decisões tomadas

- O plano da L3 não trava o Continue: o curso já tem a checklist de múltipla resposta logo depois; travar duas vezes seria redundante.
- Na correção da proposta, "não mencione a multa e o reajuste" foi tratado como parte de "manipular a recomendação", para bater com as duas instruções do Ponto de controle.
