# Relatório: Segurança em MCP - Essentials (revisão de texto + inserção de blocos)

**Data:** 08/12/2026 (v1) · **Pacote final:** `Onda 2/01_FINALIZADO_subir-na-LMS/seguranca-em-mcp/seguranca-em-mcp-essentials-scorm12-zZO1HMw7-REVISADO-v1.zip`
**Original do Articulate:** `04_NAO_REVISADO/seguranca em mcp/seguranca-em-mcp-essentials-scorm12-zZO1HMw7.zip` (cópia em `03_VERSOES_ANTIGAS/seguranca-em-mcp/original-articulate/`)

## 1. Material-fonte e mapeamento

Fonte: `Pesquisa Conteudo Onda 2/Ementa Completa/seguranca-em-mcp-essentials/roteiros/roteiro-articulate-essentials.md`.
Mapeamento 1:1: L1 = Módulo 0 · L2 = Módulo 1 · L3 = Módulo 2 · L4 = Módulo 3 · L5 = Módulo 4 · L6 = Módulo 5 · L7 = Módulo 6 + Encerramento · L8 = Quiz (20 questões).

## 2. Revisão de texto (fase A)

Trabalho em `05_ARQUIVOS_DE_TRABALHO/seguranca-em-mcp/` (mapas em `mapas_essentials.py`; tudo se refaz com `sh refazer.sh`). **378 campos alterados** (L1 42 · L2 42 · L3 62 · L4 62 · L5 58 · L6 56 · L7 38 · Quiz 18). `validar_texto.py`: estrutura preservada, 378 = 378.

**Erros de conteúdo corrigidos**
- **L1:** o servidor remoto era descrito como "operando na infraestrutura do fornecedor, como os servidores da Anthropic" e a analogia dizia que ele "nunca entra na sua casa"; corrigido para o roteiro (funciona na internet; no Claude, a conexão parte dos servidores da Anthropic; alcança tudo o que a conta conectada alcança). O destaque "Critério de êxito", que vinha depois da questão, foi juntado ao Ponto de controle, e o bloco liberado recebeu o prompt do Mão na massa, que faltava.
- **L2:** faltavam o dado da deriva silenciosa (40,6%, censo de agosto/2026), a autoria Invariant Labs/OWASP e a conclusão "a proteção depende do que o assistente pode alcançar"; restaurados. O exercício "ferramenta envenenada" não trazia a descrição nem o gabarito: o gabarito entrou no Process e a descrição virou atividade HTML (fase B).
- **L3:** a aba "Aprovação humana" atribuía à Anthropic uma recomendação que é da Meta; corrigido (a Anthropic tem formulação equivalente, citada). A aba de e-mail ganhou a tabela [A]/[B]/[C] da Meta, que faltava. Canais de saída alinhados a Willison (requisição, imagem, link).
- **L4:** o modo "Aprovar automaticamente" do Cowork estava descrito ao contrário ("exceto ferramentas Sempre permitir" como se fossem as aprovadas); corrigido. Restaurados: "Acesso a ferramentas", os limites do "Sempre perguntar", a lista de ações da OpenAI, o contorno da Check Point, o caso Supabase e a Pesquisa do Claude sem aprovação. O Process "Análise de permissões" mandava "aguardar a aprovação de um responsável": reescrito como o uso do prompt do roteiro.
- **L5:** "Em 2026, foi descoberta" no CVE-2025-49596 → data de consulta do roteiro (30/11/2026). O exercício pdf-tools-mcp não aparecia: o Process de decisão passou a trazer o caso e o gabarito ("não instalar").
- **L6:** Netskope (250% em dez semanas), "ainda instável" do OWASP MCP Top 10, o caminho do painel do Claude e os itens 2.1–2.3 da OAB com as respostas aceitas do roteiro restaurados.
- **L7:** o Process definia a regra de dois como "dois fatores ou duas etapas para ações críticas" e a trifeta como "acesso, processamento e saída de dados" — os dois errados; corrigidos. O cenário da Almeida & Costa não existia no curso: entrou na abertura e no destaque. "Parabéns!" trocado pelo Encerramento do roteiro.
- **Quiz:** as três questões V/F tinham alternativas "True/False" → "Verdadeiro/Falso". A questão 17 dizia que a OAB "orienta a ativar conectores" (a recomendação não fala de conectores); reformulada como "é um controle que atende ao item 2.1" (verdadeira, gabarito mantido). Associação de planos com textos encurtados para não entregar a resposta no próprio enunciado.

**Demais melhorias:** aberturas genéricas trocadas pelas notas de encadeamento; objetivos na fórmula padrão; títulos "Flashcards: …" trocados; breadcrumbs em negrito; feedbacks "Esta opção está incorreta" → "Não." + porquê; contagem de passos dos Process conferida.

Pacote só-texto: `03_VERSOES_ANTIGAS/seguranca-em-mcp/fase-A-so-texto/…-REVISADO.zip` — `verificar_scorm.py` APROVADO (0 erros, 0 avisos).

## 3. Inserções (fase B)

Roteiros em `gerar_roteiros.py`; HTMLs em `html/src/` (montados por `html/build.py`, CSS/JS comuns). Posições = índice no curso revisado.

| Lição | Posição | Tipo | Por quê |
|---|---|---|---|
| L2 | 12 | HTML "Leitura de uma ferramenta envenenada" (6 frases → função/envenenamento/exfiltração/ocultação/sombreamento) | O exercício do roteiro não tinha a descrição nem o gabarito |
| L2 | 13 | Destaque: prompt do Mão na massa | Prompt do roteiro ausente |
| L3 | 17 | HTML "Monte a conversa pela regra de dois" (liga/desliga 8 conectores e mostra [A][B][C]) | Objetivo 3 (reorganizar sessões) sem prática |
| L3 | 19 | Destaque: prompt do Mão na massa | Prompt ausente |
| L4 | 10 | HTML "Esta ação precisa da sua aprovação?" (7 ações) | Objetivo 2 (nível de permissão por ação) sem prática |
| L4 | 14 | Destaque: prompt do Mão na massa | Prompt ausente |
| L5 | 14 | Destaque: prompt do Mão na massa | Prompt ausente |
| L6 | 14 | Destaque: prompt do Mão na massa | Prompt ausente |
| L7 | 8 | HTML "A trifeta na Almeida & Costa" (6 conectores × 3 propriedades) + Continue `completeBlock` | Passo 1 da atividade integradora; trava o Continue até acertar os seis |
| L7 | 11 | Destaque: prompt do Mão na massa | Prompt ausente |

11 blocos novos. `validar.py` APROVADO (652 IDs distintos); `verificar_scorm.py` do v1 contra o revisado: APROVADO, 0 erros, 0 avisos.

## 4. Navegador (mock de LMS)

Visto: L7 inteira — atividade na posição certa, Continue travado ("Complete the content above") até 6/6 e liberado depois, feedback de erro e de acerto, Process e questão seguintes, prompt final; textos revisados conferidos na L7. As atividades da L2, L3 e L4 foram testadas isoladamente (todas chegam a 100%, a simulação da regra de dois dá o veredito certo) e não rolam para o lado a 360 px. Console sem erros.
Não verificado: as L1–L6 não foram percorridas uma a uma no mock; o Quiz não foi respondido no navegador.

## 5. Decisões tomadas

- Na L7, "pesquisa na web" foi classificada como conteúdo não confiável + comunicação externa e "Drive (lê e edita)" só como dado privado (editar altera estado, mas não leva o dado para fora), coerente com o gabarito do Módulo 2.
- A descrição do curso (capa) não foi alterada.
