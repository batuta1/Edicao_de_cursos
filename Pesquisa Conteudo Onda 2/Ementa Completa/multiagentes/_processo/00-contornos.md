# Contornos — Multiagentes

Arquivo-base das duas trilhas. Outra pessoa deve conseguir escrever a v1.0 só com ele.

## Objeto base

**Multiagentes: coordenação de múltiplos agentes de IA**, com Claude Code (subagentes, equipes de
agentes, workflows dinâmicos) e n8n (AI Agent, AI Agent Tool, sub-workflows, revisão humana por
ferramenta, avaliações) como ferramentas-âncora.

- Competência: projetar e supervisionar uma equipe de agentes com papéis definidos.
- Tarefa observável: decompor um objetivo, atribuir papéis a agentes, definir entradas/saídas e
  critérios de parada, coordenar a execução e avaliar o resultado.
- Mensagem central (fio condutor das duas trilhas): **comece com um agente; só divida quando houver
  partes independentes, um critério para verificar cada parte e um motivo mensurável que compense o
  custo extra.**
- Ciclo observável que atravessa as trilhas: OBJETIVO → DECOMPOR → PAPÉIS → CONTRATOS → PERMISSÕES E
  LIMITES → CRITÉRIO DE PARADA → EXECUTAR E ACOMPANHAR → AVALIAR → COMPARAR COM AGENTE ÚNICO →
  REGISTRAR E AJUSTAR.

## Público-alvo

Usuários avançados de IA, analistas, automadores e profissionais de tecnologia. O Essentials deve
continuar acessível a quem não programa. O Hands-on pressupõe conforto mínimo com terminal ou com o
app Desktop do Claude Code e com editores visuais de automação.

## Pré-requisitos

- Ambas as trilhas: curso **Agentes de IA — Essentials** (fundamentos de um agente ficam fora do
  escopo); noções de MCP e de workflows ajudam.
- Hands-on: ter feito **Multiagentes — Essentials**.

## Recursos necessários

- Essentials: apenas o curso no Rise 360. Nenhuma conta, instalação ou ferramenta.
- Hands-on:
  - Claude Code em plano Pro ou superior (o plano Free do claude.ai não inclui Claude Code), pelo
    terminal ou pelo app Desktop;
  - conta n8n Cloud (teste gratuito ou Starter) ou n8n self-hosted;
  - credencial de um provedor de modelo de linguagem para o n8n (OpenAI, Anthropic, OpenRouter etc.),
    com limite de gasto configurado — ou Gateway credits, se a conta os tiver;
  - materiais de prática: Gilded Rose Refactoring Kata (ZIP do GitHub, licença MIT) e amostra de 33
    tickets do dataset Bitext (`bitext-amostra-oficina.csv`, CDLA-Sharing 1.0).

## Configuração

| Item | Essentials | Hands-on |
|---|---|---|
| Autoinstrucional | Sim | Sim (AUTOINSTRUCIONAL: nenhum passo depende de explicação ao vivo) |
| Carga horária alvo | 100–130 min | 60–90 min |
| Unidades | 4 módulos de conteúdo + 1 de síntese | 4 oficinas + 1 projeto final |
| Registro | Formal, impessoal | 2ª pessoa, leve |

A carga horária vem do prompt de pesquisa da Onda 2 (`05-multiagentes-essentials.md`) e prevalece
sobre o padrão de 90–120 min do prompt-mestre Articulate Hands-on.

## Fora do escopo

Fundamentos gerais de um agente; criação de servidor MCP; segurança de MCP em profundidade (curso
seguinte da trilha T3); automação simples de um fluxo linear; engenharia de sistemas distribuídos;
desenvolvimento de frameworks do zero.

## Encaixe nas trilhas do catálogo

T3 — Agentes e MCP, posição 9 (depois de Agentes Web, antes de Segurança em MCP); T6 — Construindo
com MCP, posição 6 (último); TE5 — Integração, MCP e automação de TI, posição 8 (último).

## Material-fonte

Há material-fonte: `Pesquisa Conteudo Onda 2/conteudo-bruto/multiagentes/ConteudoBruto_multiagentes.txt`
(pesquisa de 18/11/2026, com documentação oficial de Claude Code e n8n, estudos da Anthropic, do
Google Research e MAST/NeurIPS 2025, OWASP Agentic Top 10 2026), mais PDFs dos estudos, templates
n8n, kata e dataset na mesma pasta.

Dados factuais que **precisam de validação humana** antes da publicação (a pesquisa os marca como
[VERIFICAR] ou recurso instável):

1. Preços e planos (Claude e n8n mudam; não converter dólar/euro para real no curso).
2. Duração do teste gratuito do n8n Cloud e se ele inclui Gateway credits.
3. Interface do n8n e do Claude Code só tem documentação em inglês; rótulos citados são (ajuda en).
4. Agent teams do Claude Code são experimentais; agent view e projects estão em preview/beta; n8n
   Agents está em Preview.
5. Nomes ASI02–ASI06 do OWASP vieram de fontes secundárias.
6. Uso de nó Data Table como ferramenta de agente no n8n não foi confirmado pela pesquisa.
7. Custo real por exercício: não publicado; medir na gravação.

## Decisões de contorno

- Essentials não opera ferramenta: Claude Code e n8n aparecem como exemplos de como os padrões se
  materializam, em comparação e cenário.
- Hands-on usa apenas recursos estáveis nas oficinas obrigatórias (subagentes no Claude Code; AI
  Agent + AI Agent Tool + revisão humana no n8n). Agent teams e workflows dinâmicos ficam em desafios
  opcionais, com aviso.
- Nenhuma oficina usa dados reais, envia mensagem externa ou altera código de produção.
