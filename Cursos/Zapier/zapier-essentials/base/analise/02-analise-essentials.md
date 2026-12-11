# Análise Crítica 360 — Zapier (Essentials), versão 1.0

Entrada: `_processo/01-v1-essentials.md` + `_processo/00-contornos.md`.
Leitura feita como auditoria de terceiro, confrontando cada afirmação com `ConteudoBruto_zapier.txt`.

## 1. Sumário Executivo

**Nota: 5,5 / 10.** A espinha está correta (processo → anatomia → lógica e custo → operação) e o
registro formal foi mantido, mas a v1.0 é um esqueleto: textos curtos demais para 29 minutos por
módulo, verificações sem alternativas nem feedback completos, e o Módulo 4 acumula operação,
segurança, LGPD e IA num único bloco de quatro parágrafos.

Principais constatações:

- **Segurança chega tarde**: conexões (OAuth), menor privilégio e dados fictícios só aparecem no
  Módulo 4, depois de o Módulo 2 já ter explicado que o teste de ação executa de verdade. O risco é
  explicado antes da proteção.
- **Inconsistência de plano**: o Módulo 2 descreve o ciclo de construção sem dizer que o Free só
  permite dois passos; o Módulo 3 diz isso, mas o cenário integrador do Módulo 5 não pergunta pelo
  plano com base nesse limite de forma explícita.
- **Verificações incompletas**: várias não trazem alternativas, feedback de erro nem tempo; o Módulo 3
  promete "outros números" sem dá-los; a síntese pede "ordenar etapas" sem as etapas.
- **Fatos sem data**: preços e limites aparecem sem a data de consulta (18/11/2026) nem aviso de que
  a cobrança de Next Gen Zaps/MCP/SDK mudou em 01/12/2026.
- **Termos não descomplicados**: OAuth, webhook, laço (loop), idempotência e deduplicação aparecem ou
  são necessários e não são explicados.
- **Glossário bilíngue ausente**, embora a interface seja só em inglês e o Hands-on dependa dele.
- **Potencial oculto pouco explorado**: Copilot, AI by Zapier (taxa de 1×/3×/5× em tarefas), Human in
  the Loop, migração de Agents, Next Gen Zaps e AI Guardrails (que não detecta PII em português)
  aparecem numa frase.

## 2. Pontos Positivos (Fortalezas)

- **Fio condutor explícito**: o mapa de processo do Módulo 1 reaparece até a síntese.
- **"Quando não automatizar"** cedo: evita que o curso vire propaganda e protege o público de
  finanças.
- **Exemplos numéricos verificáveis** (120 tarefas; 10h17 no Free), ambos sustentados pela pesquisa.
- **Comparação por critério** (unidade de cobrança), não por slogan.
- **Registro formal e impessoal**, sem "você" e sem tarefa de operar a ferramenta.

## 3. Pontos Negativos e Gargalos (Debilidades)

1. Módulo 4 sobrecarregado: operação, segurança, LGPD e IA em 15 minutos de exposição.
2. Segurança das conexões e uso de dados fictícios depois do primeiro contato com "teste executa de
   verdade".
3. Ausência de glossário inglês–português e de alerta sobre a tradução automática do navegador.
4. Verificações sem alternativas plausíveis, feedback para erro ou nova tentativa.
5. Preços sem data e sem aviso de revalidação; nenhuma menção ao alerta de 01/12/2026.
6. Status de execução citados em inglês sem tradução nem explicação de "On hold" e "Safely halted"
   antes da questão.
7. "Laço" e "duplicidade" citados sem a prevenção correspondente (coluna "processado" + filtro;
   "encontrar ou criar").
8. Comparação com Make usa preços de fonte secundária sem sinalização.
9. LGPD tratada em uma frase; faltam papéis (controlador × operador), minimização e o fato de que a
   página de privacidade do Zapier não menciona a LGPD.
10. IA: ausência da fronteira com o curso de agentes (aqui IA é um passo dentro de um processo
    determinístico) e do custo multiplicado em tarefas.
11. Síntese de 12 minutos com apenas um parágrafo; casos reais sem aviso de que os números são
    autodeclarados.

Não verificado nesta auditoria: rótulos atuais de tela (o Essentials não depende deles, mas cita
nomes de status e recursos em inglês) e preços após 01/12/2026.

## 4. Matriz de Soluções e Melhorias

| Gargalo | Onde ocorre | Correção concreta | Prioridade |
|---|---|---|---|
| Segurança tardia | Módulos 2 e 4 | Mover conexões, OAuth, menor privilégio, dados fictícios e destinos de teste para o Módulo 2, logo após "o teste executa de verdade"; manter LGPD e retenção no Módulo 4 | Alta |
| Módulo 4 sobrecarregado | Módulo 4 | Reorganizar o texto em dois blocos: "operar e recuperar" (status, held, replay, duplicidade, laço, versões, desligamento automático) e "proteger dados e usar IA com supervisão" (LGPD, retenção, IA); manter um único módulo para não estourar a carga | Alta |
| Glossário ausente | Módulo 1 | Acrescentar tabela inglês–português com 12 termos e alerta sobre tradutor do navegador | Alta |
| Verificações incompletas | Todos | Reescrever cada verificação com enunciado, quatro alternativas, gabarito, feedback de acerto e de erro; dar os números do Módulo 3; listar as etapas da síntese | Alta |
| Preços sem data | Módulo 3 | Acrescentar "valores consultados em 18/11/2026, em dólar"; nota de revalidação pós-01/12/2026; não converter para real | Alta |
| Termos não explicados | Módulos 2–4 | Definir OAuth, webhook, laço, idempotência e deduplicação na primeira ocorrência, com analogia formal | Média |
| Status sem tradução | Módulo 4 | Tabela de status (Successful, Filtered, Errored, On hold, Safely halted, Delayed) com significado e ação | Média |
| Prevenção de laço/duplicidade | Módulo 4 | Acrescentar as três defesas oficiais: valor único + Filter, coluna "processado", "encontrar ou criar" | Média |
| Make com fonte secundária | Módulo 3 | Sinalizar "fonte secundária, conferir"; usar o Make só como unidade de cobrança, sem preço | Média |
| LGPD superficial | Módulo 4 | Incluir controlador × operador, transferência internacional (art. 33), minimização, consulta ao encarregado e mini-checklist de seis perguntas | Alta |
| IA sem fronteira | Módulo 4 | Explicar IA como passo, taxa 1×/3×/5×, Free sem publicação de AI by Zapier, Human in the Loop, AI Guardrails sem PII em português, Next Gen Zaps em acesso antecipado | Média |
| Síntese rasa | Módulo 5 | Texto do ciclo completo com o checklist "antes de publicar"; casos com aviso de autodeclaração; atividade integradora com quatro decisões completas | Alta |

## 5. Roadmap de Expansão

Cabe neste curso (sem novo módulo): Copilot e AI by Zapier como recursos do Zap; Human in the Loop;
checklist "antes de publicar"; métricas de acompanhamento (tempo poupado, taxa de erro, tarefas por
execução útil).

Fica para cursos seguintes: Next Gen Zaps em profundidade (acesso antecipado e cobrança recém-alterada);
Zapier MCP e SDK; webhooks e Code by Zapier; Tables e Forms como produto; governança em plano Team
(pastas, conexões compartilhadas, auditoria); n8n como alternativa de alto volume (trilha T10).
