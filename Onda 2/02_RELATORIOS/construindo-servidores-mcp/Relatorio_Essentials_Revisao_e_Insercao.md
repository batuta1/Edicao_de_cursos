# Relatório: Servidores MCP - Essentials (revisão de texto + inserção de blocos)

**Data:** 28/11/2026 (v1) · **Pacote final:** `Onda 2/05_ARQUIVOS_DE_TRABALHO/construindo-servidores-mcp/essentials/mcp-essentials-blocos/saidas/servidores-mcp-essentials-scorm12-wiQRZHYI-REVISADO-v1.zip`
**Original do Articulate:** `04_NAO_REVISADO/construindo-servidores-mcp-hands-on/servidores-mcp-essentials-scorm12-wiQRZHYI.zip` (cópia em `03_VERSOES_ANTIGAS/construindo-servidores-mcp/original-articulate/`)

## 1. Material-fonte e mapeamento

Fonte: `Pesquisa Conteudo Onda 2/Ementa Completa/construindo-servidores-mcp-hands-on/roteiros/roteiro-articulate-essentials.md`.
Mapeamento 1:1: L1–L7 = Módulos 0–6; L8 = Quiz (21 questões geradas pelo Articulate). O Encerramento do roteiro entrou no fechamento da L7.

## 2. Revisão de texto (fase A)

Trabalho em `05_ARQUIVOS_DE_TRABALHO/construindo-servidores-mcp/essentials/` (mapas em `mapas_essentials.py` → `revisao_textos/`). **350 campos alterados** (L1 43 · L2 30 · L3 47 · L4 64 · L5 55 · L6 56 · L7 46 · Quiz 9). Validação com `validar_texto.py` (o `validar_estrutura.py` da skill + `feedbackCorrect`, `feedbackIncorrect` e `matchTitle` como texto): estrutura preservada, 350 = 350.

**Erros de conteúdo corrigidos**
- **Mão na massa trocado por respostas inventadas (L1, L2, L4, L6, L7):** o Articulate substituiu os prompts do roteiro por "respostas" que ele mesmo escreveu. As piores: na L6, MCPB descrito como "plataforma de publicação da MosaicML" e a recomendação de publicar "em seu próprio servidor"; na L7, "primitivas" lidas como tipos de dados (strings, números) e descrição em três partes como "introdução, detalhes e exemplos"; na L2, tool controlada pela "Aplicação" e resource pelo "Usuário" (o contrário da lição); na L1, comandos de instalação do Node para Ubuntu que não estão na fonte. Os cinco blocos voltaram a ser os prompts do roteiro, entre aspas triplas, e o da L3 (que tinha virado instruções sem o campo para colar) também.
- **L3 — regra de nome errada:** o curso dizia que "Buscar CEP" é inválido por ter maiúsculas. A especificação admite maiúsculas; o problema é o espaço. Corrigido no accordion e no feedback da questão 4 do Quiz.
- **L3 — exemplo de código que não funciona:** o parâmetro de CEP aparecia como `Annotated[int, Field(..., ge=10000000, le=99999999)]`; como inteiro, 01310100 perde o zero e fica abaixo do limite. O exemplo voltou a ser o do roteiro (ano, `ge=1995, le=2100`), com a observação de que CEP se valida como texto com `pattern`.
- **L3 e Quiz — descrição-modelo:** "Consulta um CEP, quando o usuário informa um endereço" invertia o uso (quem informa é o CEP). Passou a "Consulta um CEP brasileiro. Use quando precisar completar um endereço. Devolve rua, bairro, cidade e UF." (a docstring do código do Hands-on), também nas alternativas das questões que a usam; a correta continua a mesma.
- **L4 — "isolamento entre sessões":** o protocolo vigente é sem sessão; texto reescrito ("uma instância por chamada, porque o SDK atende as duas eras").
- **L5 — passo a passo do Claude Code:** o passo "Iniciar o servidor" mandava rodar `uv --directory … run server.py` no terminal; o certo é `claude mcp add --transport stdio <nome> -- uv --directory … run server.py`.
- **L6 — afirmações sem fonte:** "o Registry facilita a integração com Claude Desktop, Claude Code e ChatGPT", "use o Registry só para servidores somente leitura sem autenticação" (a fonte diz isso sobre publicar sem login), "limite de conectores" atribuído ao plano Free da Cloudflare e "editar exige remover por causa do plano gratuito". Reescritos conforme o roteiro.
- **L7 — fichas de exemplo incoerentes:** o "servidor interno" tinha uma ferramenta de escrita na primeira versão (contraria o próprio curso) e era "publicado em npm"; o "servidor com autenticação" ia para o MCP Registry "com acesso restrito". As três fichas foram refeitas coerentes com o curso (BrasilAPI no Cloudflare; dicionário de dados local com `.mcp.json`; API interna com OAuth 2.1, fora do Registry).
- **L1 — processo:** o comando `uv python find` estava sem o `">=3.11"` e sem a alternativa `uv python install 3.12`.

**Demais melhorias**
- Aberturas genéricas ("é fundamental garantir…") trocadas pela abordagem do roteiro (analogia do adaptador de tomada, os números dos estudos de Wang et al. e Mastouri et al., "servidor que está rodando não é servidor que funciona").
- Objetivos com a fórmula padrão "Ao final desta lição, você será capaz de:".
- Questões de verificação reescritas como cenário, com feedback "Correto./Não." Gabaritos: nenhum alterado (todos estavam certos). Na L1, a pergunta virou interpretação da saída `v24.16.0` (abaixo do mínimo), sem mudar a posição da correta.
- Quiz: feedback da questão 4, associação das rotas (questão 10, `matchTitle` e feedbacks) e alternativas da questão 13.
- Fechamentos "Na próxima lição…" concretos; o da L7 traz o Encerramento e a Síntese do roteiro.

## 3. Inserções (fase B): 7 blocos em 6 pontos

| # | Lição | Onde | Blocos | Por quê |
|---|---|---|---|---|
| e06 | L1 | após a conferência do ambiente | **HTML "Seu Node abre o MCP Inspector?"**: o aluno cola a saída de `node --version` e vê se atende ao mínimo da linha (22.23.4+, 24.22.1+, 26.12.1+); seis exemplos prontos | o erro mais comum da etapa (Node "suficiente para outros programas") |
| e05 | L2 | após os cartões de geração | **HTML "Geração anterior ou código atual?"**: classificar 6 trechos (FastMCP, MCPServer, `@modelcontextprotocol/sdk` × `/server`) | o objetivo 4 da lição não tinha prática |
| e04 | L3 | após o exercício de reescrita | **HTML "Esse nome de ferramenta passa?"**: validador pela regra da especificação, explica o erro (espaço, caractere fora do permitido, acento, tamanho) e avisa nome válido mas genérico | regra de nome só aparecia em texto |
| e03 | L4 | antes dos cartões de defeitos | **HTML "Revisão de um servidor defeituoso (6 min)"**: o exercício do roteiro, 4 trechos × 4 problemas | o roteiro pedia 4 questões; o curso tinha só a de SSRF |
| e02 | L5 | após a questão de conexão | **HTML "Caminhos de conexão (6 min)"**: as 4 situações do roteiro × 4 caminhos | o roteiro pedia 4 questões; o curso tinha 1 |
| e01 | L7 | após a atividade integradora | **HTML "Sua ficha atende aos critérios?"**: checklist dos 5 critérios do roteiro que **trava o Continue** + Continue `completeBlock` | o roteiro pede o checklist; antes os critérios eram um parágrafo |

HTMLs em `05_ARQUIVOS_DE_TRABALHO/construindo-servidores-mcp/html/` (fontes em `html/src/`, montagem com `build.py`), autocontidos, na cor do curso (#152f4d). Roteiros gerados por `gerar_roteiros.py`, aplicados por `aplicar_roteiros.sh essentials`.

## 4. Validações

- Fase A: `validar_texto.py` sem divergência (350 campos); `scorm_reempacotar.py` com round-trip e 0 arquivos alterados fora do payload; ponte `verificar_scorm.py`: **APROVADO**, 0 erros, 0 avisos (o original também 0/0).
- Fase B: `validar.py` **APROVADO** (7 blocos novos; 642 IDs, todos distintos); `verificar_scorm.py` do pacote final contra o revisado: **APROVADO**, 0 erros, 0 avisos.

## 5. Navegador (mock de LMS da skill)

Visto: texto revisado da L1; verificador do Node (v24.16.0 → "abaixo do mínimo da linha 24, que é 24.22.1"); classificador da L4 com acerto e erro; validador de nomes da L3 com 5 casos (Buscar CEP, consultar/cep, consultar_endereço, get, consultar_cep); blocos da L2 e da L5 carregando; checklist da L7 travando o Continue ("Complete the content above…") e liberando com os 5 itens; retomada do curso na lição em que parou; L5 em largura de celular (375 px), uma coluna, sem rolagem horizontal; console sem erros.
Durante o teste apareceu um defeito e foi corrigido: o primeiro cartão de "Quatro defeitos clássicos" (L4) cortava `print("iniciando servidor")` por ser palavra longa demais para a fonte do cartão; virou "print() num servidor stdio" e a cadeia inteira foi refeita (350 campos, todas as validações aprovadas de novo).
**Não testado:** clique em todas as questões nativas e no Quiz (texto e gabaritos conferidos no JSON); LMS real; abertura por `file://`.

## 6. Decisões tomadas

- Os feedbacks gerais (`feedbackCorrect/feedbackIncorrect`) das questões da L2, L3 e L5 foram reescritos; esses campos não estão na lista do `validar_estrutura.py`, por isso a validação usou o `validar_texto.py` (mesmo procedimento de Gemini Chat e ChatGPT Chat).
- ChatGPT na L5: a aba diz que servidor MCP personalizado depende do plano e da política do workspace e que, em geral, é liberado por administradores nos planos de organização (Business, Enterprise e Edu, conforme a pesquisa do curso MCP com ChatGPT de 28/11/2026).
- O exemplo "servidor local da equipe" (L7) registra "nenhuma publicação para fora" e o `.mcp.json` com escopo project, em vez de forçar uma das quatro formas de publicação: é o caso real de um servidor interno.
- O Quiz manteve as 21 questões; só as quatro com problema de texto mudaram.
