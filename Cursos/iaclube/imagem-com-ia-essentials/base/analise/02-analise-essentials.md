# Análise crítica 360 — Imagem com IA (Essentials), versão 1.0

Entrada: `_processo/01-v1-essentials.md` + `_processo/00-contornos.md`.
Público: comunicação/marketing, professores e designers instrucionais, profissionais de saúde, público geral. Pré-requisito: uso básico de assistente de IA. Trilha: Essentials (conceitual, sem operar ferramenta).

## 1. Sumário Executivo

**Nota: 5,5/10.** A v1.0 tem a espinha dorsal certa (ferramentas → brief → iteração → avaliação → síntese) e o registro formal está correto. Mas é rasa justamente onde o tema é arriscado e o público é diverso, e afirma como fato dados que a pesquisa marca como não verificados.

- Apresenta como fato limites de uso tirados de blogs ("poucas imagens por dia", "dezenas a cada três horas"), que a pesquisa marca [VERIFICAR] e manda não usar.
- Omite a restrição de acesso do Google Pics (plano qualificado e só computador). O público geral não consegue usá-lo, e a rota gratuita do Google (app Gemini) não aparece.
- Privacidade e dados sensíveis aparecem numa frase no fim do Módulo 4. O que se envia à ferramenta precisa ser discutido no Módulo 1.
- O Módulo 4 comprime em quatro parágrafos qualidade, acessibilidade, direitos, pessoas, viés e privacidade. Faltam procedência (C2PA, SynthID), rotulagem, consentimento e deepfakes, saúde (CFM 2.454/2026, anatomia inventada) e a distinção entre "ser proprietário da saída" e "ter proteção autoral".
- As aplicações conceituais dos Módulos 1–3 são perguntas de memorização ou exercícios abertos ("reescreva mentalmente") sem alternativas nem feedback por opção. Não são decisões.
- Os tempos dos módulos (25/30/25/25/15) não saem da MET, e as verificações dizem 3 min quando a MET usa 4.

## 2. Pontos Positivos (Fortalezas)

- **Sequência cumulativa correta.** Entender → planejar → iterar → avaliar acompanha o ciclo da tarefa observável. Manter.
- **Brief separado do prompt** (Módulo 2), com uma verificação que testa exatamente essa distinção. É o conceito-chave do curso.
- **Enquadramento positivo** ("rua vazia" em vez de "sem carros") e **uma mudança por vez com preservação declarada** estão presentes e saem das fontes oficiais [22][9].
- **Alt text vazio para imagem decorativa** usa a árvore do W3C, fonte oficial baixada.
- **Atividade integradora em cenário de saúde**, que retoma o risco de anatomia inventada: boa escolha para o público S5.
- **Nenhuma tarefa de operar a ferramenta.** A trilha não vazou para o Hands-on.

## 3. Pontos Negativos e Gargalos (Debilidades)

### Clareza pedagógica
- O Módulo 1 define quatro termos em uma frase cada. Faltam termos que voltam depois (proporção, resolução, artefato, alucinação visual, referência salva, procedência). Não há glossário.
- O Módulo 2 cita a fórmula do Google, mas não entrega um modelo de brief completo. O participante não sai com um instrumento reutilizável.
- Os fundamentos visuais param na proporção. Cor, contraste, tipografia em imagem e resolução, que decidem se a peça funciona, estão ausentes.
- O Módulo 3 não explica por que a edição localizada pode extrapolar a área. A ajuda oficial avisa ("Highlights are not always precise") e isso muda a forma de revisar.

### Rigor técnico
- **Dado não verificado afirmado como fato** (limites do ChatGPT, Módulo 1). Crítico.
- **Acesso ao Google Pics omitido** (planos qualificados, só computador, exceção da Alemanha). Crítico para o público geral.
- "Para fundo transparente, utiliza-se PNG" está incompleto: o Pics baixa só JPEG; a OpenAI alerta que "um xadrez desenhado não é transparência"; Pics/Gemini não têm transparência confirmada.
- Resolução para impressão e a diferença 1K/2K/4K não aparecem.
- Direitos: a frase sobre a OpenAI induz a crer que o usuário tem direito autoral pleno. A pesquisa mostra que propriedade contratual ≠ proteção autoral (Copyright Office 2025; Lei 9.610/98, autor pessoa física [VERIFICAR]).
- Não há menção a C2PA, SynthID, marca d'água visível, nem ao fato de que a ausência de marca não prova que a imagem é real.

### Segurança e riscos para iniciantes
- Privacidade aparece tarde e genérica. Faltam: treino com dados em contas pessoais, revisão humana de conversas no Gemini, nunca enviar foto de paciente, prontuário ou rosto de menor, e o cuidado com referências salvas e avatares com o próprio rosto.
- Imagem de pessoas e deepfakes: só a regra da OpenAI. Faltam a regra equivalente do Google e o contexto brasileiro (Lei 15.123/2025; demais normas marcadas [VERIFICAR]).
- Saúde: só um estudo citado de passagem; nada sobre CFM 2.454/2026, sobre "sem antes e depois" ou sobre revisão por profissional.

### Engajamento
- Registro formal adequado. Porém exemplos são poucos e quase todos genéricos; os quatro públicos (marketing, escola, saúde, geral) não se reconhecem nos módulos.
- Casos reais (reações negativas a campanhas com IA, estudos de anatomia) não são usados como exemplo aplicado.

### Potencial oculto
- Edição de texto na imagem e tradução no Pics, edição por elemento, upscale 4K e integração com Slides: o diferencial do Pics aparece só como lista.
- "Imagens com raciocínio" (thinking), templates e GIF do ChatGPT não aparecem; nem a verificação de SynthID no Gemini.
- Viés tem um parágrafo, sem a técnica de escrever restrições de diversidade nem a checagem de coerência cultural brasileira.

### Aderência ao público
- Nenhum módulo é avançado demais. O risco é o oposto: o Módulo 4 é raso demais para profissionais de saúde e comunicação, que publicam e respondem pelo que publicam.

### Carga horária
- Soma declarada 120 min, mas sem cálculo MET. Verificações com 3 min (MET = 4). Recalcular depois da reformulação.

## 4. Matriz de Soluções e Melhorias

| # | Gargalo | Onde ocorre | Correção concreta | Prioridade |
|---|---|---|---|---|
| 1 | Limites do ChatGPT afirmados a partir de blogs | Módulo 1, último parágrafo | Substituir por: "os limites não são publicados em tabela oficial; a própria ferramenta informa quando o limite é atingido e quando ele é renovado". Mover o número para Pendências de validação | Alta |
| 2 | Acesso ao Pics omitido; sem rota gratuita | Módulo 1 | Acrescentar tabela "Ferramenta / Quem acessa / Onde funciona / Destaques" com ChatGPT Images, Google Pics e app Gemini, com a regra de 18 anos para editar no Gemini | Alta |
| 3 | Privacidade só no fim | Módulo 4 → Módulo 1 | Criar subseção "Antes de enviar qualquer imagem" no Módulo 1: treino em contas pessoais, revisão humana no Gemini, dados sensíveis (LGPD art. 11), referências salvas e avatares | Alta |
| 4 | Módulo 4 sobrecarregado e incompleto | Módulo 4 | Reorganizar em subseções: qualidade (artefatos, alucinação, conferência de infográfico); acessibilidade (alt text, contraste); direitos (propriedade × proteção autoral, marcas, personagens, estilo de artista vivo); pessoas e deepfakes; procedência e rotulagem (C2PA, SynthID); viés; saúde (CFM, anatomia, revisão profissional) | Alta |
| 5 | Aplicações conceituais sem decisão real | Módulos 1, 2 e 3 | Substituir por cenários com alternativas e feedback por opção: M1 escolha de ferramenta por perfil de acesso; M2 brief incompleto a completar por escolha; M3 classificação destino → proporção/formato (Sorting) | Alta |
| 6 | Sem modelo de brief reutilizável | Módulo 2 | Inserir o modelo de 14 campos (objetivo … critério de aceite) e um exemplo resolvido (padaria "Pão da Vila", formato 4:5) | Alta |
| 7 | Fundamentos visuais incompletos | Módulo 2 | Acrescentar cor (2–3 cores + neutro), contraste para texto, tipografia em imagem (poucas palavras, texto exato entre aspas), luz e câmera; marcar contraste 4,5:1 como referência WCAG a validar | Média |
| 8 | Transparência e formatos imprecisos | Módulo 3 | Substituir a frase por: transparência exige formato com canal alfa (PNG/WebP); ChatGPT gera fundo transparente; Pics baixa só JPEG; "xadrez desenhado não é transparência" | Média |
| 9 | Resolução e destino ausentes | Módulo 3 | Tabela "Destino / Proporção / Resolução de referência" (feed, stories, slide, impressão A4), com o 300 ppi marcado como prática gráfica a validar | Média |
| 10 | Edição imprecisa não explicada | Módulo 3 | Acrescentar o aviso oficial de que a seleção pode extrapolar a área e a consequência: comparar antes/depois | Média |
| 11 | Procedência e rotulagem ausentes | Módulo 4 | Acrescentar C2PA, SynthID, marca visível, metadados que se perdem em print e recompressão, e decisão de rotular | Alta |
| 12 | Direitos com leitura enganosa | Módulo 4 | Reescrever: "propriedade da saída nos termos do serviço não garante proteção por direito autoral"; recomendar descrever técnica/paleta em vez de nome de artista vivo | Alta |
| 13 | Exemplos genéricos, sem casos | Módulos 2 e 4 | Exemplo Aplicado no M4 com dois casos: campanhas de marketing criticadas por defeito/ocultação e estudos de anatomia fabricada | Média |
| 14 | Integradora sem alternativas | Módulo 5 | Reescrever com cinco decisões, três alternativas cada, gabarito e feedback por decisão, retomando M1–M4 | Alta |
| 15 | Sem glossário | Fim do documento | Acrescentar glossário com os termos do curso | Média |
| 16 | Tempos sem MET | Estrutura | Recalcular na Fase 4; verificações a 4 min | Média |

## 5. Roadmap de Expansão

| Tópico | Cabe neste curso? | Destino |
|---|---|---|
| Edição de texto e tradução na imagem (Pics), edição por elemento | Sim | Módulo 3, como diferencial |
| Templates, imagens com raciocínio, referências salvas, GIF (ChatGPT) | Sim, de forma breve | Módulo 1 (tabela) e Módulo 3 |
| Verificação de SynthID no Gemini | Sim | Módulo 4 (procedência) |
| Restrições de diversidade e coerência cultural brasileira | Sim | Módulo 4 (viés) |
| Pics dentro do Slides e do Docs | Sim, citação | Módulo 1 |
| API, SVG, sprite sheets, parâmetros de qualidade | Não | Curso técnico posterior |
| Canva para diagramar a peça completa | Não | Curso Canva Magic Studio |
| Midjourney e parâmetros | Não | Citação como alternativa no Módulo 1 |

Não verificado nesta auditoria: rótulos da interface em português e limites reais por plano. A auditoria foi feita pelo mesmo modelo que escreveu a v1.0, lendo-a como texto de terceiros.
