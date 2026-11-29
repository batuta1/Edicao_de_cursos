# Relatório: MCP com ChatGPT - Essentials (revisão de texto + inserção de blocos)

**Data:** 29/11/2026 (v1) · **Pacote final:** `Onda 2/05_ARQUIVOS_DE_TRABALHO/mcp-com-chatgpt/essentials/mcp-essentials-blocos/saidas/mcp-com-chatgpt-essentials-scorm12-aWX00Pff-REVISADO-v1.zip`
**Original do Articulate:** `04_NAO_REVISADO/mcp-com-chatgpt-hands-on/mcp-com-chatgpt-essentials-scorm12-aWX00Pff.zip` (cópia em `03_VERSOES_ANTIGAS/mcp-com-chatgpt/original-articulate/`)

## 1. Material-fonte e mapeamento

Fonte: `Pesquisa Conteudo Onda 2/Ementa Completa/mcp-com-chatgpt-hands-on/roteiros/roteiro-articulate-essentials.md`.
Mapeamento 1:1: L1 = Módulo 0 · L2 = Módulo 1 · L3 = Módulo 2 · L4 = Módulo 3 · L5 = Módulo 4 · L6 = Módulo 5 · L7 = Módulo 6 + Encerramento · L8 = Quiz (20 questões).

## 2. Revisão de texto (fase A)

Trabalho em `05_ARQUIVOS_DE_TRABALHO/mcp-com-chatgpt/essentials/` (mapas em `mapas_essentials.py`). **310 campos alterados** (L1 52 · L2 47 · L3 47 · L4 35 · L5 42 · L6 58 · L7 26 · Quiz 3). `validar_texto.py`: estrutura preservada, 310 = 310.

**Erros de conteúdo corrigidos**
- **L1:** o destaque final, que deveria trazer o prompt do Mão na massa, trazia uma tabela de planos inventada e contraditória ("Free e Go não têm acesso a plugins", "pesquisa aprofundada (Advanced Data Analysis)", Pro com criação de plugins "para alguns usuários"). Trocado pelo prompt do roteiro; os planos ficaram corretos no accordion (dados da tabela do roteiro, preços de 28/11/2026).
- **L2 — questão de associação:** as alternativas usavam letras (1-A, 2-B…) que o enunciado não definia. Legenda A = plugin, B = habilidade, C = app, D = servidor MCP acrescentada; a correta continua a mesma e bate com o gabarito do roteiro.
- **L2 — linha do tempo:** sem nenhuma data; restauradas (março/2025, outubro/2025, dezembro/2025, 2026).
- **L3 — questão de permissões:** mesmo defeito das letras sem legenda; legenda acrescentada a partir dos feedbacks (A leitura, B todas, C baixo risco, D Perguntar sempre). Correta mantida (= gabarito do roteiro).
- **L3 — questão quebrada:** "O que significa a alternativa A na questão apresentada…" não tinha sentido. Reescrita como cenário de injeção de prompt num e-mail (alternativa correta na mesma posição).
- **L3:** faltavam o caminho `Configurações > Plugins > Permissões`, o "não concedem novos acessos", o estudo arXiv:2606.00485 e o caso ZombieAgent; restaurados.
- **L5 — questão do "Permitir todas as ações":** a correta falava em "ações irreversíveis"; voltou ao gabarito do roteiro ("dispensar a aprovação e a conferência").
- **L5:** "um evento criado por engano só pode ser excluído na agenda, não pelo ChatGPT" (exagero) → "exclui-se na própria agenda".
- **L6 — questão "Quem pode conectar":** as alternativas citavam "opção 1, 2, 3" que não estavam no enunciado; as três afirmações do roteiro entraram no enunciado.
- **L6:** flashcard dizia que só administradores conectam no Enterprise/Edu (ignora a permissão "Create plugins with MCPs"); corrigido. Restaurados o caminho `Plugins > + > Add custom MCP server`, "na web" e a nota de que o Developer Mode não é mais necessário.
- **L7:** o destaque do Mão na massa trazia uma "resposta" inventada; trocado pelo prompt do roteiro. Linha do tempo sugeria "cancelar envio, excluir e-mail" como forma de desfazer; corrigido (e-mail enviado não volta: o controle é a aprovação antes).
- **Quiz, questão 5:** pedia "o plano que atende" a dois requisitos que Plus e Pro atendem; virou "o plano de menor custo" (Plus, correta mantida).

**Demais melhorias:** aberturas genéricas trocadas pela nota de encadeamento do roteiro; objetivos na fórmula "Ao final desta lição, você será capaz de:" e verbatim; breadcrumbs em negrito; prompts de Mão na massa no formato `"""` das outras revisões; fechamentos "No próximo módulo, prepare-se…" trocados por ponte concreta; Encerramento e Síntese do roteiro restaurados na L7.

Pacote só-texto: `03_VERSOES_ANTIGAS/mcp-com-chatgpt/fase-A-so-texto/…-REVISADO.zip` — `verificar_scorm.py` APROVADO (0 erros, 4 avisos pré-existentes).

## 3. Inserções (fase B)

Roteiros gerados por `gerar_roteiros.py`; HTMLs em `html/src/` (montados por `html/build.py`, CSS/JS comuns). Posições = índice no curso revisado.

| Lição | Posição | Tipo | Por quê |
|---|---|---|---|
| L1 | 6 | HTML "O que o seu plano permite?" (escolhe o plano, vê a tabela) | A tabela do roteiro não existia no curso |
| L2 | 9 | HTML "O que vem dentro de um plugin" (esquema clicável) | A analogia da embalagem era só texto |
| L2 | 17 | Destaque: prompt do Mão na massa | Prompt do roteiro ausente |
| L3 | 10 | HTML "Flagre a injeção de prompt" (classificar linhas de um e-mail) | Objetivo 4 sem prática |
| L3 | 16 | Destaque: prompt do Mão na massa | Prompt do roteiro ausente |
| L4 | 10 | HTML "Leu ou só encontrou?" (5 respostas) | Distinção central da lição só em texto |
| L5 | 14 | Título + HTML simulação dos quatro tempos (aprovar/negar, conferir na agenda) | Fluxo com ações sem prática; usa a pauta do Hands-on |
| L6 | 15 | Destaque: prompt do Mão na massa | Prompt do roteiro ausente |
| L7 | 15 | HTML "Monte o seu plano de fluxo seguro" (6 campos, copia o plano) + Continue `completeBlock` | Atividade integradora do roteiro; trava o Continue até preencher |

11 blocos novos. `validar.py` APROVADO (682 IDs distintos); `verificar_scorm.py` do v1 contra o revisado: APROVADO, 0 erros, 4 avisos.

## 4. Validações

- Fase A: `validar_texto.py` sem divergência estrutural.
- Ponte e final: `verificar_scorm.py` APROVADO. Os 4 avisos são da questão de múltipla resposta da L7 (`correct/corrects` com texto), já presentes no original do Articulate; a correção usa `answers[].correct` (todas corretas, como no original).

## 5. Navegador (mock de LMS)

Visto: todas as 7 lições abertas com os Continue; cada HTML na posição certa e funcionando (tabela de planos, esquema, as duas atividades de classificação até 100%, simulação completa até a conferência, plano preenchido liberando o Continue travado e o restante da L7); auto-ajuste de altura; console sem erros; os 9 HTMLs sem rolagem lateral a 360 px.
Não verificado: o Quiz não foi respondido no navegador (só texto e feedback de uma questão mudaram); o mock de LMS não emula celular de verdade (a largura foi conferida nos HTMLs isolados).

## 6. Decisões tomadas

- O roteiro pedia "Process" para o exercício do Módulo 3 (ordenar a conexão); o curso já trazia a questão de ordem, então o HTML da L4 trabalha a outra distinção da lição (ler × encontrar).
- Descrições das abas do diretório (Públicos, Seu espaço de trabalho, Pessoais, Instalados) não estão no roteiro: reescritas de forma conservadora, sem afirmar recursos não documentados.
- Datas e planos seguem o roteiro (página de preços de 28/11/2026).
