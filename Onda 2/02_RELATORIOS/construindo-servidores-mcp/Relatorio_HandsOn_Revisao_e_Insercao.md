# Relatório: Servidores MCP - Hands-On (revisão de texto + inserção de blocos)

**Data:** 28/11/2026 (v1) · **Pacote final:** `Onda 2/05_ARQUIVOS_DE_TRABALHO/construindo-servidores-mcp/hands-on/mcp-hands-on-blocos/saidas/servidores-mcp-hands-on-scorm12-FlyHVbWv-REVISADO-v1.zip`
**Original do Articulate:** `04_NAO_REVISADO/construindo-servidores-mcp-hands-on/servidores-mcp-hands-on-scorm12-FlyHVbWv.zip` (cópia em `03_VERSOES_ANTIGAS/construindo-servidores-mcp/original-articulate/`)

## 1. Material-fonte e mapeamento

Fonte: `Pesquisa Conteudo Onda 2/Ementa Completa/construindo-servidores-mcp-hands-on/roteiros/roteiro-articulate-hands-on.md` (+ `materiais/projeto-final-gabarito-indicadores.py`).
O Articulate condensou as 5 oficinas em **3 lições** (o roteiro pedia uma lição por oficina): L1 = Preparação + Oficina 1; L2 = Oficinas 2 e 3; L3 = Oficina 4 + Projeto Final + A Parte dos Dez. Criar lições novas não é coberto pelas skills, então a divisão ficou como está e cada oficina ganhou título e seções próprias dentro da lição.

Ficaram de fora no Articulate: **todo o código** (o `server.py` da Oficina 1, o bloco da Oficina 2, a configuração do Claude Desktop, o TypeScript da Oficina 4), os comandos e caminhos dos passos da Oficina 3, os quatro "Quer ir além?", o "Se travar" da Oficina 2, o mapa das oficinas, o endereço da série do Banco Central e seis dos dez hábitos. O "código de referência" do Projeto Final era um link para `materiais/projeto-final-gabarito-indicadores.py`, arquivo que não existe no pacote. Tudo recuperado (fase A ou B).

## 2. Revisão de texto (fase A)

Trabalho em `05_ARQUIVOS_DE_TRABALHO/construindo-servidores-mcp/hands-on/` (mapas em `mapas_handson.py`). **199 campos alterados** (L1 49 · L2 67 · L3 83). Validação com `validar_texto.py`: estrutura preservada, 199 = 199.

**Erros de conteúdo corrigidos**
- **L2, Oficina 3:** os oito passos estavam vazios ("Use o comando adequado para descobrir o caminho", "Abra e edite o arquivo de configuração"); voltaram os comandos, caminhos do arquivo no Windows e no macOS, o "feche pela bandeja ou Cmd+Q", o nome do log e o `claude mcp add` da rota A.
- **L3, Oficina 4:** passos sem os comandos (`npm create cloudflare@latest -- … --template=…remote-mcp-authless`, o teste com o Inspector CLI em `localhost:8788/mcp`, a URL `workers.dev`, a sequência de telas do conector); restaurados.
- **L3, Projeto Final:** faltava o endereço da série 433 do Banco Central; restaurado.
- **L3:** link quebrado para o código de referência; o destaque agora aponta para o bloco com o código (fase B).
- **L1 — questão:** a correta dizia "o Inspector bloqueia a consulta pela validação"; quem barra o 1234 é o `pattern` do parâmetro no servidor. Texto da alternativa e feedbacks corrigidos; a correta é a mesma.
- **L2 — questão do ano 26:** uma alternativa falava em "erro do Banco Central" numa ferramenta da BrasilAPI; reescrita.
- **L3 — questão do conector:** o feedback dizia que "normalmente portas padrão como 443 são recomendadas"; a porta 443 é exigida.
- **L3 — A Parte dos Dez:** a lista tinha 4 itens genéricos. Como não se pode acrescentar itens a uma lista existente, os dez hábitos do roteiro foram agrupados nos 4 itens (Planeje · Descreva e tipe · Teste · Proteja), todos os dez presentes.

**Demais melhorias**
- Aberturas genéricas trocadas por "🎯 O problema" e "🧰 O que você vai usar" de cada oficina; títulos "Oficina N: …" e "Se travar" com 🚑.
- Objetivos reescritos a partir do que cada oficina comprova.
- Processos com título e tempo do roteiro, "Ponto de controle" 🏁 verbatim no resumo de cada um, comandos e breadcrumbs.
- Abas dos cinco pedidos (Oficina 3) e do gabarito do Projeto Final sem enchimento: pedido, ferramenta que deve chamar, gabarito.
- "Como saber que terminou" (accordion) com o modo de conferir cada critério; "Conseguiu! E agora?" verbatim no fechamento.

## 3. Inserções (fase B): 17 blocos em 10 pontos

| # | Lição | Onde | Blocos | Por quê |
|---|---|---|---|---|
| h03 | L1 | após os objetivos | Título + lista **"O mapa da mão na massa"** (5 etapas e tempos) | mapa do roteiro ausente |
| h02 | L1 | após o passo a passo da Oficina 1 | **HTML `server.py` da Oficina 1** com botão de copiar | sem o código, a rota B não existe |
| h01 | L1 | antes do Continue final | Título + accordion **"Quer ir além? (opcional)"** (3 desafios com validação) | seção do roteiro ausente |
| h07 | L2 | após o passo a passo da Oficina 2 | **HTML do bloco da Oficina 2** (feriados, prompt, recurso) | código ausente |
| h06 | L2 | fim da Oficina 2 | Título + accordion **"Se travar na Oficina 2"** + título + accordion **"Quer ir além?"** | duas seções do roteiro ausentes |
| h05 | L2 | após o passo a passo da Oficina 3 | **HTML da configuração**: `claude_desktop_config.json` + comando `claude mcp add`, cada um com botão de copiar | configuração ausente |
| h04 | L2 | antes do Continue final | Título + accordion **"Quer ir além?"** da Oficina 3 | seção ausente |
| h10 | L3 | após o passo a passo da Oficina 4 | **HTML `consultar_cep` em TypeScript** | código ausente |
| h09 | L3 | fim da Oficina 4 | Título + accordion **"Quer ir além?"** (listar_feriados remoto, MCPB, MCP Registry) | seção ausente |
| h08 | L3 | após o destaque do código de referência | **HTML "Código de referência"** fechado num "Mostrar", com o `indicadores-bcb` completo e botão de copiar | substitui o link quebrado para o arquivo |

Códigos copiados verbatim do roteiro e do arquivo de gabarito (`html/src/codigo/`), com escape de HTML na montagem.

## 4. Validações

- Fase A: `validar_texto.py` sem divergência (199 campos); `scorm_reempacotar.py` com round-trip e 0 arquivos alterados fora do payload; ponte `verificar_scorm.py`: **APROVADO**, 0 erros, 0 avisos (o original também 0/0).
- Fase B: `validar.py` **APROVADO** (17 blocos novos; 345 IDs, todos distintos); `verificar_scorm.py` do pacote final contra o revisado: **APROVADO**, 0 erros, 0 avisos.

## 5. Navegador (mock de LMS da skill)

Visto: os 5 blocos de código carregam nas três lições, com altura automática; o `server.py` tem 37 linhas e mantém `pattern=r"^\d{8}$"` intacto após o escape; o botão de copiar caiu no recurso previsto ("o texto está selecionado: use Ctrl+C"), porque o ambiente de teste bloqueia a área de transferência; o "Mostrar o código de referência" abre e o bloco cresce (221 → 1.321 px); a 375 px (celular), os blocos da L2 ocupam a largura da tela, sem rolagem horizontal da página, e as linhas longas de código rolam dentro do próprio bloco; console sem erros.
**Não testado:** cópia com área de transferência real (só numa LMS de verdade); as três questões clicadas no navegador (gabaritos conferidos no JSON); LMS real; os comandos e códigos executados de novo (vêm do roteiro, testado na produção da ementa em 28/11/2026).

## 6. Decisões tomadas

- Estrutura em 3 lições mantida (criar lições não é suportado pelas skills); cada oficina tem título, problema, passo a passo, ponto de controle, "Se travar" e "Quer ir além?" dentro da lição.
- A Parte dos Dez: dez hábitos em quatro itens agrupados, em vez de bloco novo duplicando a lista.
- O código de referência foi embutido num bloco fechado em vez de anexar o `.py` ao pacote: download de dentro do bloco HTML depende da LMS, e o bloco fechado garante o "abra só depois de tentar".
- Nenhum bloco do Hands-on trava o Continue: os passos dependem de terminal e de contas externas (Cloudflare, Claude), que o curso não consegue conferir.
