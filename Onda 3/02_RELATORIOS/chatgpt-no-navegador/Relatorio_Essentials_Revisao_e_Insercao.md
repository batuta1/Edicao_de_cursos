# Relatório: ChatGPT no Navegador - Essentials (revisão de texto + inserção de blocos)

Pacote original: `chatgpt-atlas-essentials-scorm12-JkTlc1fX.zip` (registro `chatgpt-atlas-essentials`).
Pacote final: `01_FINALIZADO_subir-na-LMS/chatgpt-no-navegador/chatgpt-atlas-essentials-scorm12-JkTlc1fX-REVISADO-v1.zip`.
Trabalho reproduzível: `05_ARQUIVOS_DE_TRABALHO/chatgpt-no-navegador/refazer.sh` (refaz as duas fases a partir do `.zip` original).

## 1. Material-fonte e mapeamento

Fonte: `Pesquisa Conteudo Onda 3/Ementa Completa/chatgpt-atlas-essentials/` (roteiro-articulate-essentials.md, materiais/sites-de-pratica-e-gabaritos.md e pagina-com-instrucao-escondida.md); datas conferidas no conteúdo bruto. Mapeamento 1:1: lições 1 a 6 = Módulos 0 a 5; lição 7 = Quiz (20 questões).

## 2. Revisão de texto (fase A)

356 campos alterados, nenhuma mudança estrutural (`validar_texto.py`: estrutura preservada). Principais correções:

- Aberturas genéricas trocadas pelo texto do roteiro; objetivos padronizados ("Ao final desta lição, você será capaz de:") e alinhados ao plano de aula.
- Linha do tempo: datas corrigidas pelo conteúdo bruto (Work e app novo em 9/7/2026; login na nuvem em 25/08/2026; extensão em mais navegadores em 31/08/2026; leitura de várias abas em 15/10/2026).
- Atividade de classificação: títulos das situações S1 a S6 completados (até 80 caracteres) e pilhas renomeadas para "Ler no chat lateral" e "Delegar com limites", de modo que a pilha gravada em cada item fique correta.
- Quiz: "False/True" → "Falso/Verdadeiro"; Q14 reescrita (desligar "Melhorar o modelo para todo mundo"; resposta certa: Verdadeiro).
- Deep Research corrigido como recurso do ChatGPT; distratores repetidos de KCs trocados; modelos editáveis restaurados nos flashcards.

## 3. Inserções (fase B)

| Lição | Posição | Tipo |
|---|---|---|
| L1 | 12 | Texto + accordion: cota e o que sobrou do Atlas (3 itens) |
| L2 | 10 | KC sobre injeção de prompt |
| L2 | 15 | Texto + accordion com o gabarito das situações S1 a S6 |
| L3 | 12 | ✍️ "Antes de abrir o gabarito" + Continue + 🏁 gabarito (citações) |
| L4 | 12 | ✍️ + Continue + 🏁 gabarito (Travel e Poetry) |
| L5 | 7 | 💡 Comece pequeno |
| L5 | 10 | Texto: alternativas fora do ChatGPT |
| L5 | 13 | HTML montador de brief (trava até as 4 partes e o "PARE antes de enviar") + Continue completeBlock |
| L6 | 8 | HTML autoavaliação do plano (8 critérios, libera com 7) + Continue completeBlock + 🏁 gabarito dos preços |
| L6 | 10 | Modelo editável do plano de pesquisa e delegação |

`validar.py`: APROVADO (só inserção, blocos conforme os modelos). `verificar_scorm.py --original`: APROVADO, 0 erros, 0 avisos.

## 4. Navegador

Testado no `lms_mock.html` (servidor local, porta 8771): as 7 lições abrem com o número de blocos esperado; o montador de brief trava o Continue sem o ponto de parada e libera com ele; a autoavaliação libera com 7 de 8; os Continues abrem os gabaritos; o quiz carrega; console sem erros. Largura de celular conferida por captura.

## 5. Decisões tomadas

- O curso foi refocado pela pesquisa (o Atlas foi descontinuado): os textos seguem o roteiro, que trata das três superfícies do ChatGPT no navegador.
- Pilhas da atividade de classificação renomeadas em vez de mudar a pilha de cada item (mudar `pileId` seria estrutural).
- Questões de múltipla resposta: títulos das alternativas mantidos (o Rise grava esses títulos em `correct/corrects`).

## 6. O que não foi verificado

- Os rótulos de menu em português não foram vistos na tela real do ChatGPT; seguem o roteiro.
- A retomada (recarregar sem `reset`) foi testada no Hands On do Claude Chrome, não neste pacote; o mecanismo é o mesmo do Rise.
