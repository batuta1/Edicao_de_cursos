# Análise Crítica 360 — Microsoft 365 Copilot (Hands-on), versão 1.0

- Objeto base: Microsoft 365 Copilot (licença Premium), com Copilot Chat (Basic) como alternativa
- Público-alvo: profissionais em geral, finanças/negócios, jurídico, setor público/regulação e
  saúde; já fizeram o Essentials
- Pré-requisitos declarados: "Word, Excel, PowerPoint e Outlook com o Copilot", conta de trabalho,
  "uns arquivos de exemplo"
- Trilha: Hands-on (2ª pessoa, leve, autoinstrucional, 60–90 min)

## 1. Sumário Executivo

**Nota: 3/10.** O mapa (contexto → Word → Excel → reunião/e-mail → apresentação) segue o
fluxo-espinha da pesquisa e o tom está certo, mas a v1.0 **não é executável sozinha** e **expõe
dado real**.

- **Bloqueio:** "uns arquivos de exemplo" e "planilha de entregas" não existem no documento. Sem
  material, nenhuma oficina começa — e o aluno tende a usar arquivos reais do trabalho.
- **Risco de dado real:** nenhuma etapa trata de licença, rótulo, permissão da organização ou de
  não usar dado pessoal antes do primeiro prompt.
- **Oficina 4 depende de reunião real gravada e transcrita no Teams**, com licença que muitos não
  têm — e com consentimento que pertence a outro curso.
- **Quem só tem Copilot Chat (Basic) trava na Oficina 2** (não há Copilot no Word) sem saber.
- **Nenhum "Deu certo?" é observável** ("O relatório está pronto"), e a revisão aparece como
  conselho, não como etapa.
- Projeto Final com quatro títulos e uma frase cada; "Envie" manda um e-mail real sem revisão.

## 2. Pontos Positivos (Fortalezas)

- Sequência das oficinas reproduz o fluxo-espinha da pesquisa e cada uma reaproveita a anterior
  (relatório → apresentação). Manter.
- Uso de "/" para citar arquivos na Oficina 1: é o hábito mais importante para respostas ancoradas.
- Pergunta oficial do Teams ("Quais decisões foram tomadas e quem é responsável?") é boa âncora
  para a Oficina 4.
- Tom em 2ª pessoa, curto; emojis só nos cabeçalhos e boxes.
- Parte dos Dez com itens reais do produto (modo Plan, notas do orador, perguntas da plateia).

## 3. Pontos Negativos e Gargalos (Debilidades)

### Clareza pedagógica
1. Material de prática inexistente (bloqueio total).
2. "Abra o Copilot no navegador" sem endereço (copilot.cloud.microsoft) nem conferência do rótulo.
3. Etapas agrupam várias ações ("Peça sugestões de melhoria e aceite"); "Confira" e "Revise" não
   dizem o quê nem como.
4. Prompts genéricos ("Resuma os principais pontos"), sem objetivo, fonte, formato nem pedido de
   citação — contradizem o Essentials.
5. Oficina 3 não diz como a planilha chega ao Excel, nem que ela precisa estar no OneDrive/salva.
6. Oficina 4 mistura Teams e Outlook sem material de reunião.
7. Projeto Final sem critério de êxito observável; "Dados incluídos" não diz quais.

### Rigor técnico
8. Nenhuma etapa de Módulo 0: rótulo do painel, escudo verde, conta "Work", autorização.
9. Excel abre por padrão em "Allow editing" (altera a pasta); a v1.0 não manda escolher "Plan" ou
   "Chat only" nem revisar as mudanças.
10. Word: o passo oficial é descrever tópico, público, tom, formato e tamanho e usar "/" para a
    fonte, depois "Generate" e "Keep"/descartar/refinar; a v1.0 pula a fonte e o "Keep".
11. Outlook: o caminho oficial de redação é "/" → "Draft with Copilot" ou botão do Copilot; o
    coaching é "Coaching by Copilot" — a v1.0 não dá caminho.
12. PowerPoint: criar a partir de arquivo funciona melhor com Word < 24 MB e estilos de título;
    a v1.0 não diz como referenciar o relatório.
13. "Não vejo o Copilot — fale com o TI": falta explicar que, com "Copilot Chat (Basic)", não há
    Copilot no Word/Excel/PowerPoint por desenho, e oferecer o caminho por anexo no chat.
14. Rótulos estão em inglês na fonte; a v1.0 não avisa que a interface pode estar em português.

### Engajamento
15. Problemas abstratos ("informações espalhadas"); nenhum personagem ou empresa fictícia que dê
    continuidade entre oficinas.
16. Sem verificação formativa nativa (Knowledge Check) em nenhuma oficina.

### Potencial oculto
17. Não usa citações numeradas nem "Sources" como ferramenta de conferência.
18. Não usa o modo Plan, o "Chat only" nem o histórico de mudanças do Excel.
19. Não registra transparência (rodapé "gerado com Copilot e revisado por...").

### Aderência ao público
20. Nenhuma variação por área (jurídico, regulação, saúde), embora o curso esteja em cinco trilhas.
21. Pressupõe licença Premium sem dizer; quem tem só o Basic descobre no meio do curso.

## 4. Matriz de Soluções e Melhorias

| Gargalo | Onde ocorre | Correção concreta | Prioridade |
|---|---|---|---|
| Material inexistente | Todas | Criar o kit fictício "Distribuidora Aurora Ltda.": e-mail da diretoria, relatório T3, transcrição de reunião (texto) e 18 linhas de entregas em texto com ";" — tudo escrito no roteiro | Alta |
| Sem Módulo 0 | Oficina 1 | Checklist de segurança + etapas para ler rótulo, escudo e "Work" antes do primeiro prompt | Alta |
| Nível Basic trava | Antes da Oficina 1 e em cada oficina | Tabela "qual caminho seguir" por rótulo + bloco "Caminho alternativo: Copilot Chat (Basic)" por oficina | Alta |
| Prompts genéricos | Oficinas 1–4 | Reescrever com objetivo, contexto, fonte ("/" ou anexo), formato e "se não estiver na fonte, diga que não encontrou" | Alta |
| Etapas agrupadas | Todas | Uma ação por etapa; separar pedir, revisar, aceitar | Alta |
| Excel em "Allow editing" | Oficina 3 | Etapa explícita para escolher "Plan"; revisar plano antes; conferir 3 linhas à mão | Alta |
| Planilha sem origem | Oficina 3 | Etapas: criar pasta de trabalho no OneDrive, colar texto, `Dados > Texto para Colunas` com ";", formatar como tabela | Alta |
| Reunião real no Teams | Oficina 4 | Trocar por transcrição fictícia em texto anexada/citada; Teams vira desafio opcional para quem tem licença e reunião própria com consentimento | Alta |
| Coaching/redação sem caminho | Oficina 4 | "/" → "Draft with Copilot"; "Coaching by Copilot"; salvar como rascunho, sem enviar | Média |
| "Deu certo?" vago | Todas | Critérios observáveis (número de citações, valores esperados, colunas presentes) | Alta |
| Projeto sem ação | Projeto Final | Etapas completas: PowerPoint a partir do Word da Oficina 2, slide com números da Oficina 3, notas do orador, conferência, e-mail de envio em rascunho com rodapé | Alta |
| Sem verificação formativa | Todas | Um Knowledge Check de decisão por oficina | Média |
| Interface em PT/EN | Antes da Oficina 1 | Nota de atualização: rótulos oficiais em inglês, procurar o equivalente | Média |
| Sem variação por área | Projeto Final | Accordion opcional com adaptações para jurídico, setor público e saúde (sem dado real) | Baixa |
| Transparência ausente | Oficina 2 e Projeto | Etapa para inserir rodapé de transparência | Média |
| Carga horária | Mapa | Recalcular com MET após reformulação (provável 85–90 min) | Média |

## 5. Roadmap de Expansão

Cabe neste curso:

- Kit Aurora com armadilhas de conferência (trimestre trocado, negação, tarefa sem responsável).
- Modo Plan do Excel e conferência manual.
- Rodapé de transparência e registro de revisão.

Fica para cursos seguintes:

- Pages, Workspaces e agentes Researcher/Analyst em projeto real (exigem Premium e mais tempo).
- Copilot no Teams ao vivo — curso "IA para Reuniões".
- Agentes próprios (Copilot Studio).

Não verificado: nenhum passo foi executado em tenant real nesta auditoria; os rótulos vêm das
páginas oficiais em inglês (Word, Excel, PowerPoint, Outlook) lidas em PDF. O nome em pt-BR de cada
botão e o local do histórico de mudanças do Excel ficam como pendência.
