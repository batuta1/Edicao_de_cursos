# Análise Crítica 360 — Vídeo com IA (Hands-on), versão 1.0

- Objeto base: Vídeo com IA — execução no Google Flow (conta gratuita), com app Gemini e Runway como opcionais.
- Público-alvo: comunicação e marketing, criadores, educadores e público geral; já cursaram o Essentials.
- Pré-requisitos declarados: Essentials; Conta Google 18+; computador com Chrome ou Edge.
- Trilha: Hands-on (2ª pessoa, 60–90 min, 4 oficinas + projeto, AUTOINSTRUCIONAL).

## 1. Sumário Executivo

**Nota: 4/10.** O tom e a escolha dos problemas (abertura de escola, produto fictício, montagem, microaula) são bons, mas a v1.0 não é executável sozinha: faltam a preparação da conta, o orçamento de créditos, os textos exatos dos prompts e os pontos de controle. Um aluno com conta gratuita esgotaria os 50 créditos do dia antes da Oficina 3 sem saber por quê.

- Nenhuma verificação de acesso (idade 18+, navegador Chromium, região) nem de privacidade antes do primeiro upload.
- Créditos ignorados: sem resolução, duração ou número de saídas definidos, cada geração pode custar de 3 a 30 créditos.
- Várias etapas sem texto a digitar ("digite um prompt com a garrafa sobre uma mesa") e com ações compostas.
- A Oficina 4 depende de "um editor de vídeo" que o curso não ensina e que está fora do escopo.
- Não há verificação formativa em nenhuma oficina, nem ficha de registro.

## 2. Pontos Positivos (Fortalezas)

- **Problemas reconhecíveis e progressivos**: um clipe → consistência → montagem → acabamento → projeto. Cada oficina prepara a seguinte.
- **Briefs fictícios** (Garrafa Rio, ciclo da água): eliminam risco de direitos de imagem.
- **Formato Process desde a v1.0**, sem "Mão na massa".
- **Regra de ouro** ligada ao custo ("crédito gasto sem plano...") é concreta e memorável.
- **A Parte dos Dez** traz dicas reais da pesquisa (explorar barato, último quadro, linguagem positiva).

## 3. Pontos Negativos e Gargalos (Debilidades)

1. **Sem preparação.** Não confere idade verificada (18+), navegador (Chrome/Edge), nem o saldo de créditos; não ensina a desligar "Help improve Google Flow".
2. **Orçamento de créditos inexistente.** 50 créditos/dia gratuitos; Omni Flash 1.2 custa 1/s em 360p e 3/s em 720p. Sem orientação, o aluno gera em 720p com 2 saídas e gasta 48 créditos num clipe.
3. **Horário de pico.** Sem assinatura, a geração pode ficar indisponível entre ~11h e 14h (Brasília). Não avisado.
4. **Modelo padrão é de imagem.** O Flow abre em Nano Banana Pro; a v1.0 manda escolher "Video", mas não manda conferir o modelo (Omni Flash 1.2), a proporção, a duração e o número de saídas.
5. **Prompts não fornecidos.** Oficina 2 (Etapas 1, 4, 5), Oficina 3 (Etapa 1) e Projeto (Etapa 2) não dão o texto exato.
6. **Etapas compostas.** "Ligue o Agent, arraste um clipe e peça..." são três ações; "Gere cada tomada" são cinco gerações.
7. **Download não documentado.** A ajuda não descreve o download de um clipe; a v1.0 diz só "Baixe o clipe" e a cena "Baixe a cena". Precisa de orientação genérica + pendência.
8. **Oficina 4 fora do escopo.** Exige editor de vídeo externo. Legenda pode ser ensinada como arquivo .srt escrito à mão; o rótulo, como texto da publicação.
9. **Sem registro.** A pesquisa define o critério de êxito como "sabe quanto custou e registra prompt, modelo, data e ferramenta". A v1.0 não tem ficha.
10. **Consistência sem método.** "Descreva a cor no prompt" não basta: falta descritor fixo repetido, "@" para chamar o ingrediente e quadro final como início da próxima tomada.
11. **Edição com Agent sem aviso de custo** e sem o painel "History" para comparar/salvar a versão anterior.
12. **Sem pontos de controle 🏁 nem "Deu certo?" mensurável** (duração, proporção, créditos gastos).
13. **Sem verificação formativa** em nenhuma oficina.
14. **Projeto Final raso.** Quatro etapas para 5 gerações + montagem + legenda; sem shot list fornecida, sem referência de estilo, sem rubrica.
15. **Parte dos Dez com erro de ênfase.** "Escreva prompts em inglês" é dica da ajuda, mas o aluno precisa conferir o sentido da tradução; "rotule vídeos realistas" está correto mas sem critério.
16. **Tempos inventados** (80 min), sem MET.

## 4. Matriz de Soluções e Melhorias

| # | Gargalo | Onde ocorre | Correção concreta | Prioridade |
|---|---|---|---|---|
| 1 | Sem preparação | Antes da O1 | Mover para o início da O1 as etapas: abrir no Chrome/Edge, entrar com conta 18+, desligar "Help improve Google Flow", conferir créditos, criar ficha de registro | Alta |
| 2 | Créditos | Antes das oficinas | Tabela "Orçamento de créditos" por oficina e plano de três dias (D1: O1+O2; D2: O3+O4; D3: Projeto); todas as gerações em 360p, 1 saída, duração fixa | Alta |
| 3 | Pico | Antes das oficinas | Box ⚠️ "evite 11h–14h de Brasília" + linha no "Se travar" | Alta |
| 4 | Modelo errado | O1 | Etapas separadas para "Video", "Omni Flash 1.2", "16:9", "1 saída", "8 s", "360p", com 🏁 do custo exibido | Alta |
| 5 | Prompts faltando | O2, O3, Projeto | Fornecer todos os prompts verbatim em bloco de citação | Alta |
| 6 | Etapas compostas | O3, Projeto | Uma ação por etapa; no Projeto, uma etapa por tomada | Alta |
| 7 | Download | O1, O3 | Etapa genérica ("abra o clipe e use o botão de download") + pendência de validação; renomear arquivo | Média |
| 8 | Editor externo | O4 | Reescrever O4: conferir áudio, escrever `.srt` no Bloco de Notas, rótulo na legenda do post, checklist, nome do arquivo | Alta |
| 9 | Sem registro | O1 em diante | Ficha `registro-video` com data, ferramenta, modelo, resolução, duração, créditos, prompt, variação escolhida e motivo | Alta |
| 10 | Consistência sem método | O2 | Descritor fixo copiado em todo prompt, "@" para o ingrediente, checklist de continuidade, correção de uma coisa por vez | Alta |
| 11 | Edição sem custo/histórico | O3 | Avisar custo igual ao de gerar; comparar no "History"; "Save frame" + "Frames" para a tomada 3 | Média |
| 12 | Sem 🏁 | Todas | Pontos de controle após etapas críticas e "Deu certo?" com duração, proporção e créditos | Alta |
| 13 | Sem verificação | Todas | Uma questão de múltipla escolha por oficina, com feedback | Média |
| 14 | Projeto raso | Projeto | Shot list fornecida, referência de estilo gerada no Flow, uma etapa por tomada, montagem, .srt, checklist de 10 itens e rubrica | Alta |
| 15 | Parte dos Dez | Fim | Reescrever: "escreva em PT e confira a versão em inglês"; "rotule o que pode ser tomado por real" | Baixa |
| 16 | Tempos | Todas | Recalcular pela MET em `carga-horaria-hands-on.md` | Alta |

## 5. Roadmap de Expansão

- **Cabe neste curso (como desafio opcional):** mesmo prompt no app Gemini para quem tem Google AI Plus; Edit Studio ou Gen-4.5 na Runway para quem tem plano; voz preset do Flow ("@Voice") para narração; upscale para quem assina.
- **Fica para outro curso:** avatar (@me), clonagem de voz, Flow Tools, Runway Workflows e Agent em profundidade, edição em editor de vídeo externo (CapCut, Clipchamp) com legenda aberta.

> Não verificado: nenhum passo foi executado em tela; rótulos em português do Flow, caminho de download e custo de imagem no Flow dependem de validação humana.
