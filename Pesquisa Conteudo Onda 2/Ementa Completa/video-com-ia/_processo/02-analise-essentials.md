# Análise Crítica 360 — Vídeo com IA (Essentials), versão 1.0

- Objeto base: Vídeo com IA — planejar, gerar, editar e avaliar vídeos curtos com IA (Google Flow, app Gemini, Runway; Sora como caso).
- Público-alvo: comunicação e marketing, criadores, educadores e público geral, sem experiência em vídeo.
- Pré-requisitos declarados: uso básico de IA e noções de arquivo de mídia.
- Trilha: Essentials (formal, conceitual, 100–130 min).
- Material-fonte: `ConteudoBruto_video-com-ia.txt` (18/11/2026) + PDFs. Esta análise confere a v1.0 contra ele.

## 1. Sumário Executivo

**Nota: 5/10.** A v1.0 tem a espinha certa (ferramentas → linguagem → planejamento → avaliação → síntese) e o registro formal está correto, mas é rasa para 100–130 min e omite justamente o que a pesquisa traz de mais útil e mais arriscado.

- Os tempos declarados (120 min) não saem de nenhum cálculo; o texto existente cabe em menos da metade disso.
- O mapa de ferramentas está impreciso: diz que o Omni está "disponível no app Gemini" sem dizer que exige plano pago; não menciona idade mínima de 18 anos, créditos, nem a troca de modelos em 05/12/2026.
- Privacidade de uploads e consentimento aparecem só no Módulo 4, depois de o curso já ter recomendado imagens de referência no Módulo 3.
- Custos e créditos (foco 7 da pesquisa) estão ausentes, embora sejam a principal decisão prática de quem começa.
- Edição, extensão, quadros inicial/final e som não são explicados; a montagem cabe em uma frase.
- As verificações são triviais (três alternativas, uma delas absurda) e a atividade integradora não tem alternativas erradas — não há decisão.

## 2. Pontos Positivos (Fortalezas)

- **Sequência cumulativa correta.** Linguagem antes de prompt e prompt antes de avaliação é a ordem em que o leigo precisa dos conceitos.
- **Plano/tomada/cena bem definidos.** A analogia "cada variação gerada = uma tomada" é o elo entre cinema e IA e deve ser mantida como fio condutor.
- **Caso Sora presente.** Transforma a descontinuação em lição (dependência de fornecedor, guardar arquivos) em vez de omiti-la.
- **Registro formal mantido**, sem "você" e sem humor.
- **Nenhuma tarefa de operar ferramenta.** Respeita a fronteira com o Hands-on.

## 3. Pontos Negativos e Gargalos (Debilidades)

1. **Acesso às ferramentas impreciso.** Não diz que o Flow exige 18+ e navegador Chromium, que o app Gemini só gera vídeo a partir do Google AI Plus (R$ 24,99/mês), que a Runway Free tem marca d'água e não tem Gen-4.5, nem que a cobrança da Runway é em dólar. O participante não consegue decidir qual ferramenta lhe serve.
2. **Desatualização embutida.** A partir de 05/12/2026 saem Veo 3.1 Fast/Quality e Omni Flash 1.1 do Flow. O curso precisa nomear o que fica (Omni Flash 1.2 e Veo 3.1 Lite) e avisar que modelos mudam rápido.
3. **Privacidade tarde demais.** Uploads podem ser revisados por humanos e usados para melhorar modelos ("Help improve Google Flow"); fotos de pessoas, menores e clientes não devem ser enviadas. Isso precisa vir no Módulo 1, antes da recomendação de referências.
4. **Créditos e custo ausentes.** Não há tabela de custo (Omni 1.2: 1 crédito/s em 360p, 3 em 720p; Gen-4.5: 12/s), nem a estratégia "explorar em 360p, finalizar em 720p", nem o exemplo de cálculo da pesquisa (E3).
5. **Linguagem audiovisual incompleta.** Faltam regra dos 180°, plano-sequência, câmera parada, ritmo explicado, resolução, fps, upscale e o porquê de cada termo importar para o prompt.
6. **Modos de geração não explicados.** Texto→vídeo, imagem→vídeo, quadros inicial/final, ingredientes/referências, vídeo→vídeo, extensão — e qual ferramenta oferece cada um — estão ausentes, embora sejam o foco 3 da pesquisa.
7. **Anatomia do prompt sem exemplo resolvido.** Lista oito elementos, mas não mostra um brief virando shot list e virando prompt.
8. **Consistência superficial.** Ignora folha de personagem, referência de cenário/estilo, último quadro como início da próxima tomada e repetição do bloco de estilo.
9. **Montagem, som e legenda em uma frase.** Não distingue legenda fechada de aberta, não fala de .srt, audiodescrição, música licenciada, nem da limitação "texto na tela gerado pela IA sai ilegível".
10. **Direitos rasos.** Falta a distinção propriedade contratual × proteção autoral (Runway: o usuário detém os direitos entre as partes; Lei 9.610/98: autor é pessoa física), marcas e personagens de terceiros, estilo de diretor vivo, música.
11. **TSE citado sem regra concreta.** A regra útil é a janela de 72 h antes a 24 h depois do pleito e a rotulagem obrigatória. Também falta a Lei 15.123/2025 e a política de uso proibido do Google.
12. **Avaliação sem checklist.** A pesquisa traz checklist de 13 itens (13.7); a v1.0 só enumera.
13. **Acessibilidade ausente.** Legenda, descrição do que é só visual e ausência de flashes (> 3 por segundo) não aparecem.
14. **Verificações fracas.** Alternativas absurdas ("número de seguidores"), feedback de uma linha, sem retomada do módulo a revisar.
15. **Integradora sem decisão.** Só lista as respostas corretas; não há alternativas plausíveis nem feedback por decisão.
16. **Sem glossário**, num curso com mais de 25 termos técnicos novos.
17. **Tempos inventados.** Os 120 min não derivam da MET.

## 4. Matriz de Soluções e Melhorias

| # | Gargalo | Onde ocorre | Correção concreta | Prioridade |
|---|---|---|---|---|
| 1 | Acesso impreciso | M1 | Substituir o parágrafo de ferramentas por tabela Ferramenta × Quem acessa × Custo de entrada × Destaques (Flow 50 créditos/dia, 18+, Chromium; app Gemini a partir do Plus; Runway Free 125 créditos com marca d'água, Gen-4.5 no Standard, US$) e Aplicação Conceitual por perfis | Alta |
| 2 | Desatualização | M1 | Acrescentar nota de atualização no cabeçalho e parágrafo "modelos mudam rápido", nomeando Omni Flash 1.2 e Veo 3.1 Lite após 05/12/2026 | Alta |
| 3 | Privacidade tarde | M1 | Criar subseção "Antes de enviar qualquer arquivo" no M1: revisão humana, "Help improve Google Flow", 18+, nada de foto de menor/cliente/colega sem autorização, avatar fora do escopo | Alta |
| 4 | Créditos ausentes | M3 | Acrescentar subseção "Orçamento de créditos" com tabela de custos e exemplo resolvido (6 tomadas × 8 s: 48 em 360p, 144 em 720p, 576 no Gen-4.5) | Alta |
| 5 | Linguagem incompleta | M2 | Reescrever M2 em quatro subseções (plano/tomada/cena; tamanho e ângulo; movimento; continuidade, 180°, ritmo; formato técnico: proporção, resolução, fps, upscale) e trocar a aplicação por classificação de seis descrições | Alta |
| 6 | Modos de geração | M3 | Acrescentar tabela Modo × O que faz × Flow × Runway × app Gemini | Média |
| 7 | Prompt sem exemplo | M3 | Exemplo Aplicado: Brief A (ciclo da água) → shot list de 5 linhas → prompt da tomada 1 | Alta |
| 8 | Consistência rasa | M3 | Subseção própria: folha de referência, descritor fixo, bloco de estilo copiado, último quadro → início, 180° | Média |
| 9 | Montagem/som/legenda | M4 | Subseção "Da tomada ao arquivo final": seleção com motivo, edição/extensão, Scenebuilder/timeline, som, legenda .srt, exportação MP4 H.264 | Alta |
| 10 | Direitos rasos | M4 | Subseção de direitos com propriedade × proteção autoral, marcas/personagens, estilo, música; caso Disney/Sora | Média |
| 11 | TSE e leis vagos | M4 | Subseção "Pessoas, consentimento e deepfake": CF art. 5º X, CC art. 20, LGPD art. 11, Lei 15.123/2025, TSE 72 h/24 h, política do Google | Alta |
| 12 | Sem checklist | M4 | Inserir checklist de revisão de 13 itens (pesquisa 13.7) | Alta |
| 13 | Acessibilidade | M4 | Incluir legenda, LSE, audiodescrição, flashes > 3/s na checklist e no texto | Média |
| 14 | Verificações fracas | Todos | Quatro alternativas plausíveis, feedback de acerto e de erro com o módulo a revisar | Média |
| 15 | Integradora sem decisão | M5 | Cinco decisões com três alternativas e feedback por decisão | Alta |
| 16 | Sem glossário | Fim | Anexar glossário | Média |
| 17 | Tempos inventados | Todos | Recalcular pela MET em `carga-horaria-essentials.md` e ajustar a tabela de estrutura | Alta |

## 5. Roadmap de Expansão

- **Cabe neste curso:** caso ANCESTRA (produção real que combina IA e live action) como contraponto ao "um clique"; alegação de custo da Runway tratada como alegação de fornecedor; edição por conversa do Omni como diferencial; vieses de representação (profissões).
- **Fica para outro curso:** avatar e apresentador; clonagem de voz; Workflows e Apps da Runway; APIs; color grading e VFX; agentes de produção em profundidade (Flow Agent, Runway Agent aparecem só como menção).

> Não verificado nesta auditoria: rótulos da interface em português, limites do app Gemini e regras finas do CONAR e do ECA Digital — dependem de validação humana (ver contornos).
