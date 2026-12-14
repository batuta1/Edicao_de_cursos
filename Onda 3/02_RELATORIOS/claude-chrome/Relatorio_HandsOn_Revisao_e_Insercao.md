# Relatório: Claude Chrome - Hands On (revisão de texto + inserção de blocos)

Pacote original: `claude-chrome-hands-o-scorm12-MVNoXhNv.zip` (título do curso no Rise: "Claude Chrome - Hands O", cortado; não alterado porque fica fora das lições).
Pacote final: `01_FINALIZADO_subir-na-LMS/claude-chrome/claude-chrome-hands-o-scorm12-MVNoXhNv-REVISADO-v1.zip`.
Trabalho reproduzível: `05_ARQUIVOS_DE_TRABALHO/claude-chrome/refazer.sh`.

## 1. Material-fonte e mapeamento

Fonte: `Pesquisa Conteudo Onda 3/Ementa Completa/claude-chrome-essentials/roteiros/roteiro-articulate-hands-on.md` e materiais. L1 = Antes de arregaçar as mangas e Preparação; L2 = Oficinas 1 a 3; L3 = Oficina 4, Projeto Final, Parte dos Dez e "Conseguiu! E agora?".

## 2. Revisão de texto (fase A)

193 campos alterados, estrutura preservada. Principais correções:

- **O bloco do "prompt" da Oficina 1 mostrava a tabela de respostas** (os 11 livros e preços) antes do exercício: trocado pelo pedido do roteiro; o gabarito foi para depois da oficina.
- Pedido da Oficina 3 corrigido ("em cada célula" → "cite a aba de onde tirou cada dado").
- KC da preparação tinha modos inexistentes ("Allow all actions", "No approval needed") → "Skip all approvals" e "Always allow actions on this site".
- Flashcard de "Automatically approve" estava errado ("aprova ações em sites já autorizados") → descrição oficial (verificação automática, padrão do Cowork).
- KCs das Oficinas 1 a 3 reescritos para o que cada oficina treina (permissão "sempre", ponto de parada, divergência com a Wikipédia).
- Oficinas com passos, breadcrumbs, tempos, 💡/🤓 e "Se travar / Quer ir além" com validação, conforme o roteiro; Parte dos Dez e fechamento restaurados.

## 3. Inserções (fase B)

| Lição | Posição | Tipo |
|---|---|---|
| L1 | 7 | O mapa da mão na massa (lista de 6 etapas) + 💡 |
| L2 | 9, 15, 21 | 🏁 gabaritos das Oficinas 1, 2 e 3 (o da Oficina 3 com o ⚠️ da Wikipédia) |
| L3 | 6 | Oficina 4: HTML "Encontre o bilhete falso" (o mesmo do Essentials; trava) + Continue completeBlock + texto, passos e pedido da recusa |
| L3 | 8 | Se travar / Quer ir além da Oficina 4 |
| L3 | 10 | Projeto Final: Continue, texto, 6 passos, HTML "Como saber que terminou" (5 itens; trava) + Continue completeBlock, 🏁 gabarito das citações, desafios opcionais, Continue |

22 blocos em 7 roteiros. `validar.py`: APROVADO. `verificar_scorm.py --original`: APROVADO, 0 erros, 0 avisos.

## 4. Navegador

L1 (23 blocos) com mapa e KC novo; L2 (36) com os três gabaritos e os pedidos para copiar, sem a tabela antiga; L3: atividade da página fictícia 4 de 4 libera o Continue, checklist do Projeto Final libera gabarito, desafios, Parte dos Dez e fechamento (42 blocos). Retomada: ao recarregar sem `reset`, o curso volta à L3 com o progresso; largura de celular conferida por captura; console sem erros.

## 5. Decisões tomadas

- Os materiais `resultados-esperados.md`, `ficha-de-delegacao.md` e `pagina-com-instrucao-escondida.md` não estavam no pacote: os gabaritos entraram como destaques após cada oficina, a ficha como cartões e a página como atividade HTML.
- A frase "atividade tem o gabarito" do HTML compartilhado foi deixada neutra, porque no Hands On o gabarito não vem logo abaixo.

## 6. O que não foi verificado

- Nenhuma oficina foi executada na extensão real; os gabaritos vêm do material da pesquisa (conferidos em 13/12/2026).
