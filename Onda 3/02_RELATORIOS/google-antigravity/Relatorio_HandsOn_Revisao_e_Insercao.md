# Relatório: Google Antigravity - Hands-On (revisão de texto + inserção de blocos)

Pacote original: `google-antigravity-hands-on-scorm12-uZ4vrJKT.zip` (guardado em `03_VERSOES_ANTIGAS/google-antigravity/original-articulate/`).
Pacote final: `01_FINALIZADO_subir-na-LMS/google-antigravity/google-antigravity-hands-on-scorm12-uZ4vrJKT-REVISADO-v1.zip`.
Trabalho reproduzível: `05_ARQUIVOS_DE_TRABALHO/google-antigravity/refazer.sh`.

## 1. Material-fonte e mapeamento

Fonte: `roteiro-articulate-hands-on.md` e `materiais/` da mesma pasta do Essentials. Lição 1 = Oficina 1; lição 2 = Oficinas 2 e 3; lição 3 = Oficina 4, Projeto Final e Parte dos Dez.

## 2. Revisão de texto (fase A)

222 campos alterados, estrutura preservada. Passos das oficinas, pedidos ao agente, comandos, pontos de controle, "Se travar" e "Quer ir além" alinhados ao roteiro. Os textos passaram a anunciar o que entra na fase B (download no início, desafios da Oficina 2, checklist e gabarito do Projeto Final, hábitos 6 a 10).

## 3. Inserções (fase B)

| Lição | Posição | Tipo |
|---|---|---|
| L1 | 3 | 📌 "Baixe aqui o projeto de prática e o modelo de regras" + HTML de download (`pratica-antigravity.zip` e `AGENTS-modelo.md`; reserva: script `criar_pratica.py` e o modelo para copiar) |
| L2 | 15 | Accordion com os três desafios opcionais da Oficina 2 (grill antes do plano, Walkthrough, explique a correção), com validação |
| L3 | 13 | HTML "Como saber que terminou" (7 itens do roteiro; trava) + Continue completeBlock + destaque com os 12 resultados do gabarito de `calcular_frete` + HTML de download do `gabarito-antigravity.zip` (reserva `criar_gabarito.py`) |
| L3 | 18 | Accordion com os hábitos 6 a 10 + "Conseguiu! E agora?" |

`validar.py`: APROVADO. `verificar_scorm.py --original`: APROVADO, 0 erros, 0 avisos.

## 4. Navegador

Testado no `lms_mock.html` (porta 8773): o botão "Baixar pratica-antigravity.zip" disparou o download (registrado pelo navegador) e mostrou a mensagem de confirmação; o checklist do Projeto Final trava o Continue e, com os sete itens, libera o gabarito, a Parte dos Dez e o fechamento. Retomada: recarregar sem `reset` volta à lição 3. Console sem erros.

## 5. Decisões tomadas

- Download pelo link na janela do curso, com script de reserva (ver relatório do Essentials). Os scripts `criar_pratica.py` e `criar_gabarito.py` foram rodados: recriam as pastas idênticas aos .zip, e os testes se comportam como esperado (prática: `errors=10`).
- O validador da skill não aceita `<code>` em blocos nativos novos: nos blocos inseridos, comandos e nomes de arquivo aparecem em negrito.
- Gabaritos e alternativas corretas não foram mexidos: só textos.

## 6. O que não foi verificado

- Nenhuma oficina foi executada no Antigravity real.
- O download não foi testado numa LMS real.
