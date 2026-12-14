# Relatório: Google Antigravity - Essentials (revisão de texto + inserção de blocos)

Pacote original: `google-antigravity-essentials-scorm12-Y7VFBY0s.zip` (guardado em `03_VERSOES_ANTIGAS/google-antigravity/original-articulate/`).
Pacote final: `01_FINALIZADO_subir-na-LMS/google-antigravity/google-antigravity-essentials-scorm12-Y7VFBY0s-REVISADO-v1.zip`.
Trabalho reproduzível: `05_ARQUIVOS_DE_TRABALHO/google-antigravity/refazer.sh`.

## 1. Material-fonte e mapeamento

Fonte: `Pesquisa Conteudo Onda 3/Ementa Completa/gemini-code-assist-essentials/` (roteiro-articulate-essentials.md e materiais/: pratica-antigravity.zip, AGENTS-modelo.md, gabarito-antigravity.zip). O registro se chama `gemini-code-assist-essentials`, mas o curso foi refocado no Google Antigravity porque o Gemini Code Assist deixou de atender contas pessoais. Mapeamento 1:1: lições 1 a 7 = Módulos 0 a 6; lição 8 = Quiz (19 questões). O Encerramento do roteiro está no fim da lição 7.

## 2. Revisão de texto (fase A)

363 campos alterados, estrutura preservada (`validar_texto.py`). Principais correções:

- Aberturas, objetivos e fechamentos alinhados ao roteiro, com fórmula única ("Ao final desta lição, você será capaz de:").
- Contas e planos: conta pessoal com 18 anos ou mais; conta Workspace só com a "Antigravity Starter Quota"; preços datados (13/12/2026). A questão "Qual plano atende?" e o feedback do quiz foram ajustados a isso.
- Segurança: presets Request Review / Auto / Turbo, sandbox do terminal, regras Deny > Ask > Allow e os dois incidentes reais que fundamentam as regras do curso.
- Exercícios com os comandos e caminhos de tela do roteiro (git init/add/commit, `python -m unittest -v` e `python3` no macOS/Linux, Review > Uncommitted > Commit) e pontos de controle verificáveis ("Ran 16 tests", "errors=10", `git log --oneline`).
- "Mão na massa" com os prompts do roteiro entre aspas triplas; ficha de verificação do ambiente alinhada ao modelo.
- AGENTS.md: limite de 24.000 bytes e regra com cabeçalho inválido descartada sem aviso.
- Quiz: feedbacks reescritos; "True/False" → "Verdadeiro/Falso" (questões 9 e 19); referências a "Módulo N" trocadas pelo nome da lição.

## 3. Inserções (fase B)

| Lição | Posição | Tipo |
|---|---|---|
| L1 (Preparação) | 9 | HTML "Projeto de prática": botão de download do `pratica-antigravity.zip` (embutido) e, recolhido, o script de reserva `criar_pratica.py` com botão de copiar |
| L7 (Síntese) | 9 | HTML autoavaliação da atividade integradora (7 critérios do roteiro; trava) + Continue completeBlock |

`validar.py`: APROVADO. `verificar_scorm.py --original`: APROVADO, 0 erros, 0 avisos.

## 4. Navegador

Testado no `lms_mock.html` (porta 8773): o checklist da L7 trava o Continue ("Complete the content above…") e libera com os sete critérios; o resto da lição (ponto de controle, Mão na massa, encerramento e síntese) aparece depois. O download no pacote Hands On, que usa o mesmo código, foi disparado no navegador embutido. Console sem erros.

## 5. Decisões tomadas

- **Download dentro do Rise.** O iframe do bloco HTML não tem `allow-downloads`. O botão cria o link na janela mais externa do mesmo domínio (a do curso), que pode baixar. Como uma LMS pode bloquear mesmo assim, o bloco traz o script de reserva `criar_pratica.py`: ele recria a pasta `pratica-antigravity` idêntica ao .zip (conferido byte a byte) e não sobrescreve nada. Os bytes embutidos no HTML foram conferidos contra os arquivos de `materiais/`.
- Gabaritos e alternativas corretas não foram mexidos: só textos.
- Referências a "Módulo N" trocadas pelo nome da lição.

## 6. O que não foi verificado

- Nenhum exercício foi executado no Antigravity real; rótulos e caminhos seguem o roteiro e a documentação citada nele.
- O download não foi testado numa LMS real (só no navegador embutido, onde o próprio navegador registrou o download). O script de reserva existe para o caso de bloqueio.
- O quiz não foi respondido até o fim no navegador; as alterações nele foram só de texto.
