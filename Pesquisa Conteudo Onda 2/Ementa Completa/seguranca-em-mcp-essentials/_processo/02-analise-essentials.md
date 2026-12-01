# 02 — Análise crítica 360 do Essentials v1.0

Objeto base: riscos e salvaguardas de conectores MCP no Claude e no ChatGPT · Público: T3, T6, T14,
J5, sem programação · Pré-requisito: MCP - Essentials · Trilha: Essentials.

## 1. Sumário Executivo

**Nota: 2/10.** A v1.0 trata o tema como "segurança de TI genérica" e transmite uma falsa sensação
de proteção.

- Afirma que "o risco é baixo" porque os assistentes têm proteções: as próprias fabricantes dizem o
  contrário ("as chances de um ataque ainda não são zero", Anthropic; "problema de pesquisa
  desafiador", OpenAI).
- Recomenda senha forte, antivírus e firewall: nenhum deles atua sobre injeção de prompt, que é a
  ameaça central do usuário de conector.
- Não tem modelo mental para decidir: falta a trifeta letal e a regra de dois.
- Não mostra nenhum controle real do Claude ou do ChatGPT (permissões, liga/desliga, Modo de
  Bloqueio), embora a tarefa observável peça "definir salvaguardas".
- Usa o OWASP Top 10 LLM como lista para decorar; o público precisa saber usá-lo como referência,
  não memorizá-lo.
- Ignora os quatro públicos (construtor, governança, jurídico); sem LGPD nem OAB.
- Sem Módulo 0, sem revisão do pré-requisito, sem "Mão na massa", sem casos reais, 75 min.

## 2. Pontos Positivos

- Começa pelos riscos antes das práticas, ordem adequada.
- Registro formal correto.

## 3. Pontos Negativos e Gargalos

1. Falsa segurança ("risco é baixo").
2. Controles genéricos de TI no lugar de controles de conector.
3. Sem modelo de decisão (trifeta, regra de dois).
4. Ameaças específicas ausentes: injeção indireta, envenenamento de ferramenta, rug pull,
   sombreamento, deriva silenciosa, cadeia de suprimentos, servidor local.
5. Nenhum caso real (GitHub, Supabase, postmark-mcp, CVEs).
6. Controles do Claude e do ChatGPT ausentes; nenhum breadcrumb.
7. Erros comuns ausentes ("Sempre permitir", "somente leitura é seguro", "isolamento resolve").
8. Avaliação de servidor antes de instalar ausente; "só servidores oficiais" é critério vago.
9. Governança, dados e jurídico ausentes.
10. OWASP como decoreba.
11. Sem preparação, sem "Mão na massa", carga fora da faixa.

## 4. Matriz de Soluções e Melhorias

| # | Gargalo | Onde | Correção concreta | Prioridade |
|---|---|---|---|---|
| E1 | Sem preparação | Antes do M1 | Módulo 0: revisão de MCP (local × remoto), onde ficam os conectores no Claude (`Personalizar > Conectores`) e no ChatGPT (`Configurações > Plugins`), inventário inicial | Alta |
| E2 | Falsa segurança | M1 | Citar as fabricantes: risco não é zero; prompts de alerta ajudam a enxergar mas não protegem | Alta |
| E3 | Ameaças específicas | M1 | Glossário com analogia: injeção direta/indireta, envenenamento, rug pull, sombreamento, deriva silenciosa, cadeia de suprimentos, servidor local com privilégios do usuário | Alta |
| E4 | Modelo de decisão | Novo M2 | Trifeta letal (diagnóstico), regra de dois (projeto), aprovação humana (remédio); canais de saída; caso GitHub e Email-Bot | Alta |
| E5 | Controles reais | Novo M3 | Tabela Claude × ChatGPT com caminhos da ajuda pt-BR; Modo de Bloqueio (o que faz e o que não faz); "Sempre perguntar" | Alta |
| E6 | Erros comuns | M3 | Quatro erros com fonte: Sempre permitir; somente leitura; isolamento; tela de confirmação | Alta |
| E7 | Avaliar servidor | Novo M4 | Roteiro oficial de "Local Server Security"; CVEs como exemplos; mínimo do construtor | Alta |
| E8 | Governança e jurídico | Novo M5 | Controles de administrador; shadow MCP; OWASP como referência; LGPD aplicada; OAB 001/2024 item 2 | Alta |
| E9 | OWASP decoreba | M5 | Tabela de consulta (MCP Top 10 v0.1, Agentic 2026) com aviso de versão | Média |
| E10 | Senha/antivírus/firewall | Removidos | Substituídos pelos controles de E5 e E7 | Alta |
| E11 | Síntese | M6 | Análise de cenário com salvaguardas por camada (a tarefa observável) | Alta |
| E12 | Mão na massa e carga | Todos | Prompt-base por módulo; 100–130 min | Média |

## 5. Roadmap de Expansão

| Tópico | Destino |
|---|---|
| Ameaças de protocolo (confused deputy, token passthrough, SSRF) | Menção no M4 (construtor); detalhe em Construindo Servidores MCP |
| Scanners (Snyk Agent Scan) | Menção no M4; exigem linha de comando |
| MITRE ATLAS, ISO 42001 | Governança de IA |
| Riscos de agentes encadeados | Multiagentes |
