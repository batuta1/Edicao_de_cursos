# 02 — Análise crítica 360 do Essentials v1.0

Objeto base: traduzir documentos com o DeepL mantendo terminologia e estilo, e revisar · Público:
T7, J3, R3, S3, sem programação · Pré-requisitos declarados na v1.0: "nenhum" (os contornos exigem
T1 e leitura do idioma de origem) · Trilha: Essentials.

## 1. Sumário Executivo

**Nota: 3/10.** A v1.0 tem a estrutura do modelo, mas ensina uma ferramenta genérica e deixa de fora
o que decide se o aluno pode usar o DeepL no trabalho.

- Afirmações sem fonte ou erradas: "qualidade superior", "mais de 30 idiomas" (a ajuda lista cerca de
  114; o release de 05/11/2025 fala em mais de 100), "basta arrastar o arquivo" (exige conta).
- Nenhuma palavra sobre privacidade: a versão gratuita usa os textos para treino e a política proíbe
  dados pessoais nela. O exercício do Módulo 3 manda traduzir "um contrato do próprio trabalho".
- O glossário, centro da tarefa observável ("manter terminologia; revisar com glossário"), aparece
  numa frase.
- Formalidade apresentada como recurso de todos: é só para planos pagos.
- Nenhum módulo sobre revisão (pós-edição); o Write é tratado como revisão da tradução, o que ele não
  é (não compara com o original).
- 75 min, abaixo da faixa de 100–130 do prompt-mestre.

## 2. Pontos Positivos

- Sequência texto → documento → revisão é a ordem natural da tarefa; deve ser mantida.
- Registro formal e impessoal correto.
- A síntese já tenta integrar tradução e revisão.

## 3. Pontos Negativos e Gargalos

1. **Privacidade ausente** e exercício que expõe documento real (M3, síntese).
2. **Plano ignorado:** formalidade, arquivos editáveis, importação CSV e limites (1 arquivo/mês,
   5 MB) não aparecem; o aluno gratuito trava no primeiro exercício de formalidade.
3. **Glossário sem módulo:** o que ele é (não é "localizar e substituir"), limites do gratuito
   (1 glossário, 5 entradas), como criar e aplicar.
4. **Variante pt-BR × pt-PT** ausente: é o erro mais provável do público e tem opção própria
   ("Português (Brasil)" × "Português").
5. **Revisão confundida com o Write:** falta a pós-edição (original × tradução × glossário) e os erros
   típicos (números, negação, falsos cognatos, omissões).
6. **Limite do que a IA substitui:** nada sobre tradução juramentada (Lei 14.195/2021, CPC art. 192),
   que importa a J3 e R3.
7. **Dados factuais sem fonte** ("melhor", "30 idiomas"). Alegações de superioridade são da
   fabricante.
8. **Exercícios sem critério objetivo** ("tradução obtida", "texto melhorado").
9. **Pré-requisitos falsos** ("nenhum"): exige T1 e leitura do idioma de origem.
10. **Write em português:** "estilo acadêmico" em pt-BR tem fontes conflitantes (a ajuda do Word diz
    que estilos e tons não existem para português).
11. **Encerramento vazio** e síntese "use-o sempre", que contradiz a necessidade de revisão.

## 4. Matriz de Soluções e Melhorias

| # | Gargalo | Onde | Correção concreta | Prioridade |
|---|---|---|---|---|
| E1 | Pré-requisitos e planos | Antes do M1 | Criar Módulo 0: o que é tradução automática, o DeepL, as plataformas, a tabela "gratuito × pago" e o pré-requisito de leitura | Alta |
| E2 | Privacidade | Antes do primeiro uso | Criar Módulo 1 "O que pode ser enviado": gratuito treina, pago não; dados pessoais; CNJ 615 art. 19; OAB 001/2024; tradução juramentada; exercício de classificação de seis textos fictícios | Alta |
| E3 | Variante e formalidade | M2 | Reescrever: "Português (Brasil)" × "Português"; formalidade só no pago; Alternativas e Dicionário; exercício com frase de variante | Alta |
| E4 | Glossário | Novo M3 | Módulo próprio: conceito, adaptação gramatical, limites por plano, regras de entrada, aplicação em texto e arquivo, regras de estilo como menção | Alta |
| E5 | Documento | M4 | Formatos e limites por plano; PDF escaneado; arquivo não editável no gratuito; até 5 glossários; Word; trocar o documento real pelo material fictício CP-07 | Alta |
| E6 | Revisão | Novo M5 | Pós-edição (ISO 18587), erros típicos, papel do Write e seus limites em português | Alta |
| E7 | Fatos | Todos | Trocar superlativos por fatos com fonte (lançamento 28/08/2017, cerca de 114 idiomas na ajuda, LLM próprio); marcar alegações de qualidade como da fabricante | Média |
| E8 | Critérios | Todos | Cada exercício com gabarito ou critério verificável | Alta |
| E9 | Síntese | M6 | Atividade integradora: ficha de tradução do CP-07 (decisão de envio, variante, glossário, plano, roteiro de revisão) com tabela de critérios | Alta |
| E10 | Carga | Todos | Ajustar para 100–130 min | Média |
| E11 | Comparação | M5 | Um parágrafo sobre assistentes gerais (fronteira), com os estudos independentes e a ressalva de que nenhum avalia pt-BR jurídico ou de saúde | Baixa |

## 5. Roadmap de Expansão

| Tópico | Destino |
|---|---|
| Regras de estilo, memória de tradução, Customization Hub | Menção no M3 (planos Team/Business) |
| Suplemento do Word e extensões | M4, parágrafo e tabela de plataformas |
| Gerador de glossários | Menção no M3 (Team+) |
| DeepL Voice, Agent, API | Fora (menção no M0 apenas como "outros produtos") |

## Não verificado

Os rótulos de tela com login (Glossários, + Novo glossário, botão de baixar arquivo) só foram vistos
na ajuda pt-BR traduzida automaticamente. O comportamento do glossário gratuito (navegador × conta) é
contraditório entre fontes.
