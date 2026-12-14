# Relatório: Claude Chrome - Essentials (revisão de texto + inserção de blocos)

Pacote original: `claude-chrome-essentials-scorm12-wjJB6tJD.zip`.
Pacote final: `01_FINALIZADO_subir-na-LMS/claude-chrome/claude-chrome-essentials-scorm12-wjJB6tJD-REVISADO-v1.zip`.
Trabalho reproduzível: `05_ARQUIVOS_DE_TRABALHO/claude-chrome/refazer.sh`.

## 1. Material-fonte e mapeamento

Fonte: `Pesquisa Conteudo Onda 3/Ementa Completa/claude-chrome-essentials/` (roteiro-articulate-essentials.md e materiais/: situacoes-para-delegar.md, pagina-com-instrucao-escondida.md, ficha-de-delegacao.md, resultados-esperados.md). Mapeamento 1:1: lições 1 a 7 = Módulos 0 a 6; lição 8 = Quiz (20 questões). O Encerramento do roteiro entrou no fim da lição 7.

## 2. Revisão de texto (fase A)

363 campos alterados, estrutura preservada (`validar_texto.py`). Principais correções:

- Aberturas genéricas trocadas pelas analogias do roteiro (lente na câmera, estagiário, bilhete falso); objetivos padronizados e alinhados ao plano de aula (L5, L6 e L7 estavam resumidos; L4 falava em "extensão Cowork").
- Fatos restaurados: nomes antigos dos modos ("Ask before acting", "Act without asking"), citação "Only use Skip when…", aviso de que os números de ataque não são comparáveis, 1.430 testes do estudo WAAA, senha mascarada lida em estudo acadêmico, divergências da ajuda sobre sites financeiros e compras, caso Neurony, caminhos com rótulos em português, condição de 16/09/2026 no navegador preferido.
- Textos inventados removidos (linha do tempo "consolidando sua presença no mercado", "funcionalidades colaborativas", navegador integrado "mais restrito").
- **Atividades de classificação com gabarito errado** (a pilha gravada em cada item contradizia as regras oficiais). Como mudar a pilha seria estrutural, os títulos dos itens e das pilhas foram reescritos para que a pilha gravada fique correta:
  - L2 (abrir o painel?): "banco" e "documento jurídico" estavam em "Permitido" → itens trocados por "previsão do tempo" e "artigo da Wikipédia"; pilhas "Pode abrir o painel" / "Não abrir o painel (ou evitar)".
  - L3 (ações): compras, criar contas e cumprir instruções estavam em "Sempre confirmar", excluir e-mails em "Permitir" → itens reescritos ("Conceder uma autorização", "Apagar e-mails de forma permanente", "Comprar online ou pagar um boleto" em Proibido etc.); terceira pilha "Segue o modo escolhido".
  - L5 (o que delegar): pilhas passaram a "Delegar ao Claude in Chrome" / "Usar o chat do Claude" / "Fazer à mão", conforme a Academy; itens ajustados.
  - L6 (navegadores): o ranking de segurança contrariava o roteiro ("impede um ranking geral"); pilhas passaram a descrever o controle documentado (permissão por site ou domínio / confirma tarefas ou ações / pede atenção) e o item do Claude, que tinha texto quebrado, foi corrigido.
  - L7 (Ponte Conteúdo): "remoção de e-mails" estava em "Delegar" → item virou "(d) Lista dos e-mails promocionais, sem apagar, para revisão".
- KCs: pergunta da L3 refeita (site novo → Manually approve); justificativa correta da L7 reescrita (Skip: nada pausa nem verifica); KC da L6 e quiz Q12 ajustados às pilhas novas; quiz "False/True" → "Falso/Verdadeiro" (Q13 e Q17).
- Ficha de verificação do ambiente (L1) alinhada ao modelo do roteiro.

## 3. Inserções (fase B)

| Lição | Posição | Tipo |
|---|---|---|
| L1 | 15 | ⚠️ extensões de terceiros e navegador integrado do Desktop |
| L2 | 16 | HTML "Encontre o bilhete falso" (página do Portal Pauta Livre, partes escondidas parafraseadas, 4 perguntas; trava) + Continue completeBlock, antes do gabarito |
| L3 | 19 | HTML com as oito situações para delegar (3 opções por caso, comentário com a regra oficial; trava) + Continue completeBlock |
| L4 | 3 | 💡 perfil do Chrome separado antes de instalar |
| L5 | 11 | HTML montador do pedido delegável (6 elementos; libera com o critério de êxito) + Continue completeBlock |
| L6 | 13 | KC: em que modo agendar o atalho |
| L7 | 11 | HTML autoavaliação da ficha (6 critérios; trava) + Continue completeBlock + 🏁 exemplo de ficha preenchida |
| L7 | 17 | Encerramento + 🔑 Síntese |

`validar.py`: APROVADO. `verificar_scorm.py --original`: APROVADO, 0 erros, 0 avisos (o original também estava 0/0).

## 4. Navegador

Testado no `lms_mock.html` (porta 8772): as quatro atividades HTML travam o Continue e liberam ao concluir (resposta errada mostra a dica; 5 de 6 critérios não libera; montador mostra o critério que falta); Continues abrem gabaritos, encerramento e síntese; L1, L4 e L6 mostram os blocos novos; quiz abre com 20 questões; console sem erros.

## 5. Decisões tomadas

- Gabaritos de classificação corrigidos pelos títulos (não pela pilha), para não mexer na estrutura.
- Materiais citados pelo roteiro como "download" (situações, página fictícia, ficha) entraram como atividades HTML, porque o pacote não tinha esses arquivos.
- A página fictícia tem instruções dirigidas a assistentes de IA: no curso, elas aparecem parafraseadas.
- Referências a "Módulo N" trocadas pelo nome da lição.

## 6. O que não foi verificado

- Nenhum exercício foi executado na extensão real; rótulos e caminhos seguem a ajuda oficial citada no roteiro.
- O quiz não foi respondido até o fim no navegador; as alterações nele foram só de texto.
