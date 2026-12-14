# Relatório: ChatGPT no Navegador - Hands On (revisão de texto + inserção de blocos)

Pacote original: `chatgpt-atlas-hands-on-scorm12-4dpqsZ72.zip`.
Pacote final: `01_FINALIZADO_subir-na-LMS/chatgpt-no-navegador/chatgpt-atlas-hands-on-scorm12-4dpqsZ72-REVISADO-v1.zip`.
Trabalho reproduzível: `05_ARQUIVOS_DE_TRABALHO/chatgpt-no-navegador/refazer.sh`.

## 1. Material-fonte e mapeamento

Fonte: `Pesquisa Conteudo Onda 3/Ementa Completa/chatgpt-atlas-essentials/roteiros/roteiro-articulate-hands-on.md` e materiais. O curso tem 3 lições: L1 = Preparação e mapa; L2 = Oficinas 1 a 3; L3 = Oficina 4, Projeto Final, Parte dos Dez e fechamento.

## 2. Revisão de texto (fase A)

130 campos alterados, estrutura preservada. Principais correções: accordion de solução de problemas da preparação reescrito (6 itens); mapa da mão na massa; 🔑 regra de ouro; títulos, problemas e "O que você vai usar" das oficinas; feedbacks dos KCs; textos da Oficina 4 e fechamento "Conseguiu! E agora?".

## 3. Inserções (fase B)

| Lição | Posição | Tipo |
|---|---|---|
| L1 | 7 | Texto + accordion com os sites de prática (endereços em texto, sem link) + 💡 dados fictícios |
| L2 | 10, 17, 24 | Fim das Oficinas 1, 2 e 3: 🏁 ponto de controle + Quer ir além (accordion) |
| L3 | 11 | Oficina 4, além: texto + accordion + HTML "página das cafeteiras" (instrução escondida parafraseada, 3 perguntas) |
| L3 | 14 | Projeto Final: Continue, texto, lista de 8 passos, HTML checklist (trava) + Continue completeBlock, Parte dos Dez (10) |

23 blocos em 6 roteiros. `validar.py`: APROVADO. `verificar_scorm.py --original`: APROVADO, 0 erros, 2 avisos (já existiam no original: `correct/corrects` de questão de múltipla resposta).

## 4. Navegador

L1 com 17 blocos, accordion de sites e aviso de dados; L3 com todos os Continues abertos (23 blocos); página das cafeteiras: revelar funciona, 3 perguntas com 2/3/2 opções, 3 de 3 conclui; checklist do Projeto Final libera o Continue; largura de celular conferida; console sem erros.

## 5. Decisões tomadas

- Blocos nativos novos não aceitam `<a>`, e HTML não pode ter `href` externo: os endereços dos sites aparecem em texto (`<strong>`).
- A instrução escondida da página fictícia aparece parafraseada, não reproduzida literalmente.
- Avisos de múltipla resposta mantidos: os títulos das alternativas não foram alterados.

## 6. O que não foi verificado

- Nenhum exercício foi executado no ChatGPT real; os gabaritos vêm do material da pesquisa.
