# Relatório: Planejamento e Avaliação com IA para Educadores - Hands On (revisão de texto + inserção de blocos)

**Data:** 10/12/2026 (v1) · **Pacote final:** `Onda 2/01_FINALIZADO_subir-na-LMS/educacao-com-ia/planejamento-e-avaliacao-com-ia-para-educadores-hands-on-scorm12-jv8HaWZ7-REVISADO-v1.zip`
**Original do Articulate:** `04_NAO_REVISADO/planejamento e avaliacao com IA/planejamento-e-avaliacao-com-ia-para-educadores-hands-on-scorm12-jv8HaWZ7.zip` (cópia em `03_VERSOES_ANTIGAS/educacao-com-ia/original-articulate/`)

## 1. Material-fonte e mapeamento

Fonte: `Pesquisa Conteudo Onda 2/Ementa Completa/educacao-com-ia-planejamento-e-avaliacao-essentials/roteiros/roteiro-articulate-hands-on.md` e os materiais de `materiais/curso-educacao/` (arquivos de prática e gabaritos).
Mapeamento: L1 = Preparação + Oficina 1 + Oficina 2 · L2 = Oficina 3 · L3 = Oficina 4 + Projeto Final + Parte dos Dez.

## 2. Revisão de texto (fase A)

Mapas em `mapas_handson.py`. **240 campos alterados** (L1 83 · L2 75 · L3 82). `validar_texto.py`: estrutura preservada.

**Erros de conteúdo corrigidos**
- **L1:** textos de problema, objetivos e materiais com a pasta `curso-educacao`; processo com ponto de controle; flashcards dos fatos ("os primeiros cinco dos oito fatos"); destaque virou o aviso ⚠️ do que reprova o nivelamento; feedbacks das verificações; fechamento com próximos passos.
- **L2:** flashcards com as células da rubrica de referência; accordion de como ler as duas rodadas. Na questão 20 a alternativa marcada não batia com o gabarito; reescrita para "O aluno B… ficou em 'Em desenvolvimento' nas duas rodadas", com feedback explicando que é o resultado esperado.
- **L3:** flashcards do checklist; pilhas da classificação renomeadas ("Conteúdo e currículo" / "Linguagem e inclusão" / "Dados e registro"); abas do que cada camada da revisão pega; processo de registro; curiosidade 🤓; fechamento "Conseguiu! E agora?".

Nenhum gabarito (`correct`) foi alterado. Pacote só-texto: `verificar_scorm.py` APROVADO, 0 erros, 0 avisos.

## 3. Inserções (fase B)

| Lição | Posição | Conteúdo |
|---|---|---|
| L1 | 8 | HTML com os 4 arquivos da pasta (copiar), aviso ⚠️ dos nove erros, mapa da mão na massa (lista) e Continue |
| L1 | 12 | Prompt da rota B (plano 5E) + 💡 dica da Khan Academy |
| L1 | 13 | Se travar (accordion) + Quer ir além? (accordion) da Oficina 1 |
| L1 | 16 | Prompts da Oficina 2 (três níveis; nivelamento de Dom Casmurro) |
| L1 | 18 | HTML "Confira o texto nivelado" (medição de forma + 8 fatos) |
| L1 | 20 | Se travar + Quer ir além? da Oficina 2 |
| L2 | 14 | Prompt da rubrica |
| L2 | 18 | HTML "Teste de consistência da rubrica" (2 rodadas × 12 células; ≥10 iguais, diferença ≤1, aluno B nunca Adequado) |
| L2 | 22 | Se travar + Quer ir além? da Oficina 3 |
| L3 | 10 | Prompt da revisão em duas camadas |
| L3 | 14 | HTML "Os nove erros" (gabarito com contador; ponto de controle em 7) |
| L3 | 18 | Se travar + Quer ir além? da Oficina 4, Continue, Projeto Final (missão, abas Rota da aula / Rota S5 com o prompt do folheto, passos das duas rotas, modelo de registro), HTML "Como saber que terminou" (7 critérios) + Continue `completeBlock`, Parte dos Dez |

42 blocos novos. `validar.py` APROVADO (uma primeira versão reprovou por falta de `<p></p>` entre parágrafos numa aba; corrigido). `verificar_scorm.py` do v1 contra o revisado: APROVADO, 0 erros, 0 avisos.

## 4. Navegador (mock de LMS)

Visto: o curso abre; na L1 aparecem os quatro arquivos com botão de copiar, o aviso e o mapa, com a estética dos vizinhos. HTMLs testados isolados: a rubrica passa com o gabarito e reprova quando uma célula difere 2 níveis e o aluno B chega a Adequado; os nove erros dão o ponto de controle em 7; o checklist do Projeto Final conclui com os 7 itens; o gabarito do nivelamento lista os 8 fatos. Console sem erros.
**Não verificado no navegador:** L2 e L3 dentro do Rise e o destravamento do Continue do Projeto Final (é o mesmo mecanismo do Essentials, onde foi testado e funcionou).

## 5. Pontos de atenção

- `dom-casmurro-cap1.txt` cita o endereço do Projeto Gutenberg como texto (fonte do domínio público); não é carregado de fora.
- O plano com erros contém de propósito um nome fictício com diagnóstico: é o erro 8 da Oficina 4.
