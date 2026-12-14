# 02 — Análise crítica 360 do Essentials v1.0

Objeto base: resumir, comparar, organizar e delegar com o ChatGPT no navegador · Público: usuários
frequentes de IA (escritório, estudantes, pesquisadores), sem programação · Pré-requisitos declarados
na v1.0: "conta no ChatGPT" (os contornos exigem T1, computador e um navegador compatível) · Trilha:
Essentials.

## 1. Sumário Executivo

**Nota: 3/10.** A v1.0 tem o esqueleto do modelo, mas descreve um produto que não existe mais e
manda o aluno fazer o que a própria OpenAI desaconselha.

- O "modo agente" é ensinado como recurso atual; a ajuda diz que ele "não está mais disponível" e
  foi substituído pelo ChatGPT Work [18].
- As três superfícies (extensão, navegador integrado, navegador na nuvem) aparecem misturadas; o
  aluno não sabe qual abrir nem em qual plano. O navegador na nuvem não existe no Free nem no Go [8].
- Segurança aparece numa frase do Módulo 4, depois do primeiro uso real; nada sobre permissões por
  site, dados para treino ou o que o ChatGPT vê.
- Os exercícios dos Módulos 4 e 5 mandam reservar restaurante e pôr produto no carrinho: ações com
  consequência no mundo real, com conta e dados do aluno.
- Critérios de êxito não verificáveis ("resumo obtido", "tabela gerada").
- "Organizar" (terceira ação da tarefa observável) é citado numa frase e não tem exercício.
- 90 min, abaixo da faixa de 100–130 do prompt-mestre.

## 2. Pontos Positivos

- A ordem resumir → comparar → delegar segue a tarefa observável e a escada de risco (ler antes de
  agir). Deve ser mantida.
- O registro é formal e impessoal, como exige a trilha.
- O Módulo 1 já tenta explicar por que o curso não é sobre o Atlas.

## 3. Pontos Negativos e Gargalos

1. **Produto desatualizado:** "modo agente" no lugar do Work; "ativar o modo agente" não tem caminho.
2. **Superfícies e planos confusos:** a v1.0 não diz que o chat lateral é da extensão, que o
   navegador integrado exige o novo app desktop e uma conversa no Work ou no Codex, nem que o
   navegador na nuvem é Plus ou superior. O aluno gratuito trava no Módulo 4.
3. **Instalação vaga:** "baixar e instalar o aplicativo" sem dizer qual (o novo app × "ChatGPT
   Classic" [19]), nem como instalar a extensão (há outra extensão oficial, "ChatGPT search", que só
   troca o buscador [28]).
4. **Segurança tardia e rasa:** injeção de prompt sem definição; nada sobre tratar o conteúdo da
   página como não confiável [6], permissões ("Permitir uma vez" × "Permitir para todos os sites"),
   nunca colar senha no chat [8], Controles de dados [26], LGPD.
5. **Exercícios perigosos ou inexecutáveis:** notícia "de um portal de sua escolha" (pode ter
   paywall ou bloquear agentes); reserva de restaurante e carrinho de compras (consequência real);
   nenhum material de prática com resultado conhecido.
6. **Verificação ausente:** nada sobre pedir fonte de cada número, trecho exato ou o que não pôde
   ser acessado [16]. O resumo fluente é tratado como prova.
7. **Delegação sem método:** falta o brief de quatro partes da OpenAI (tarefa, contexto, ações,
   resultado) [30], o "pare antes de…", assumir o controle, e que mudar a instrução não desfaz uma
   ação já feita [30].
8. **Organizar sem conteúdo:** tabela para planilha, checklist e agrupamento de abas (este último
   só com Work; anúncio de 15/10/2026 só na imprensa [42][43]).
9. **Limites ausentes:** sites que bloqueiam agentes, CAPTCHA, upload não automatizado no navegador
   integrado [12].
10. **Fio condutor ausente:** nenhum conceito plantado e retomado.
11. **Atlas romantizado e incompleto:** não diz o que aconteceu com os dados (favoritos, memórias)
    nem quem ainda o procura [1].
12. **Síntese "transforma a forma de pesquisar"** é slogan, não síntese.

## 4. Matriz de Soluções e Melhorias

| # | Gargalo | Onde | Correção concreta | Prioridade |
|---|---|---|---|---|
| E1 | Produto e superfícies | M1 → Módulo 0 | Reescrever como Módulo 0: Atlas em um parágrafo (21/10/2025 a 9/8/2026, dados, o que o substituiu); as três superfícies em tabela (o que é, onde, plano); Chat × Work; "modo agente" não existe mais [18] | Alta |
| E2 | Planos | Módulo 0 | Tabela de planos com preço em US$ [17] e R$ (App Store [23]) e o que cada um libera; regra "todos os exercícios obrigatórios no Free" | Alta |
| E3 | Instalação | Módulo 0 | Exercício de ambiente: instalar a extensão "ChatGPT" (não "ChatGPT search") pela loja ou pelo app (`Configurações > Uso do computador > Mais navegadores > Instalar`); ficha do ambiente | Alta |
| E4 | Segurança tardia | Antes do primeiro uso | Criar Módulo 1 "O que o ChatGPT vê e o que pode fazer": o que cada superfície vê, permissões por site, confirmação, injeção de prompt com exemplo oficial [33], dados para treino e chat temporário [26], LGPD [62]; exercício com `materiais/situacoes-para-classificar.md` | Alta |
| E5 | Resumir | M2 | Resumo com objetivo e tamanho; Perguntar ao ChatGPT; prompt de verificação; trocar "notícia de sua escolha" por quotes.toscrape.com com gabarito (10 citações; Einstein 3) | Alta |
| E6 | Comparar e organizar | M3 | Mencionar abas (@ ou +); tabela com link; "não informado"; verificação por trecho exato; organizar em planilha/checklist/Projeto; agrupar abas só como proposta; exercício books.toscrape Travel × Poetry com gabarito | Alta |
| E7 | Delegar | M4 | Work no app desktop; brief de quatro partes [30]; confirmações; assumir/devolver o controle; parar antes de enviar; nuvem × integrado; limites (bloqueios, CAPTCHA, upload); exercício de reescrever brief para httpbin, sem conta e sem compra | Alta |
| E8 | Critérios | Todos | Gabarito numérico ou critério verificável em cada exercício (`materiais/sites-de-pratica-e-gabaritos.md`) | Alta |
| E9 | Fio condutor | Todos | Plantar "conteúdo da página é dado, não ordem" no M1 e retomar em M2 (resumo), M3 (abas de terceiros) e M4 (agente); plantar "Chat × Work" no M0 e retomar no M4 | Média |
| E10 | Comparação | M0 ou M4 | Tabela curta com Comet, Claude no Chrome, Gemini no Chrome, Edge, com fonte e disponibilidade no Brasil | Baixa |
| E11 | Síntese | M5 | Atividade integradora: plano de pesquisa e delegação para comparar notebooks do webscraper.io e deixar pronto (sem enviar) um pedido no httpbin; tabela de critérios | Alta |
| E12 | Carga | Todos | Ajustar para 100–130 min | Média |

## 5. Roadmap de Expansão

| Tópico | Destino |
|---|---|
| Vídeo do YouTube com legendas (transcrição com tempo) [10] | Menção no M2; desafio no Hands-on |
| Lockdown Mode [3] | Menção no M1 |
| Login seguro no navegador na nuvem, 1Password | Menção no M4 (Plus ou superior) |
| Uso do computador, Computer History, dots, Sites, tarefas agendadas | Fora (outro recorte) |
| WebMCP, Developer mode, anotações | Curso de Codex |
| Comparação detalhada com Comet e Claude no Chrome | Cursos próprios da T13 |

## Não verificado

Nenhum rótulo de menu foi visto na interface; todos vêm da ajuda en ou da ajuda pt-BR (tradução
automática). O plano que libera o chat lateral da extensão e a leitura de várias abas só tem fonte de
imprensa [42][43]. O comportamento do ChatGPT nos sites de treino (com o modelo, não com curl) não
foi testado.
