# Análise crítica 360 — Imagem com IA (Hands-on), versão 1.0

Entrada: `_processo/01-v1-hands-on.md` + `_processo/00-contornos.md`.
Público: o mesmo do Essentials, que é pré-requisito. Trilha: Hands-on, autoinstrucional, 60–90 min, 4 oficinas + Projeto Final.

## 1. Sumário Executivo

**Nota: 5/10.** O tom "Para Leigos" está certo, os problemas são reconhecíveis e o formato Process já é usado. Mas o curso trava para boa parte do público antes da Oficina 2, e várias etapas não são executáveis do jeito que estão escritas.

- **Bloqueio de acesso:** a Oficina 2 depende do Google Pics, que exige plano qualificado e computador. Quem tem conta Google gratuita para ali. A rota gratuita (app Gemini) não existe no roteiro.
- **Nenhuma preparação:** não há Módulo 0 com conferência de contas, nem ajuste de privacidade antes do primeiro upload.
- **Limite de geração ignorado:** o curso pede cerca de 20 gerações. No plano gratuito o limite não é publicado e é baixo, e não há estratégia nem troubleshooting para "limite atingido".
- **Etapas com várias ações** (Oficina 1, Etapa 5: abrir, selecionar, marcar, pedir) e etapas sem ação concreta (Projeto, Etapa 5).
- **Recurso não confirmado tratado como certo:** salvar como referência uma imagem **gerada** (Oficina 3). A ajuda descreve foto enviada pelo usuário.
- **Saúde sem salvaguarda:** a Oficina 4 não tem checklist de segurança (sem anatomia, sem diagnóstico, revisão por profissional, rotulagem).
- **Sem verificação formativa** em nenhuma oficina; critérios de êxito vagos ("lê-se bem a dois metros" numa tela).

## 2. Pontos Positivos (Fortalezas)

- **Problemas reais dos quatro públicos:** artigo (comunicação), slide de ciências (educação), mascote (marketing), sala de espera (saúde).
- **Briefs prontos** tirados da pesquisa (B2, B3, B4), sem material protegido, e mascote fictício.
- **Regra de ouro útil e verificável** ("uma mudança por vez"), que vem da orientação oficial da OpenAI [9].
- **Correção de rótulo clicando no texto** (Oficina 2) usa um diferencial real e documentado do Pics [13].
- **Parte dos Dez** honesta, com dicas independentes e alinhadas às fontes.

## 3. Pontos Negativos e Gargalos (Debilidades)

### Clareza pedagógica e executabilidade
- Oficina 1 pula o brief e começa no prompt: contradiz o fio condutor do curso.
- Oficina 1 não gera variações de verdade (pede "outra versão" e "escolha a melhor" de uma só).
- Etapas com várias ações: O1-E5, O1-E4 (escolher + pedir), Projeto E2–E4.
- "Save" na O1-E7 sem dizer onde fica (é preciso abrir a imagem).
- Projeto Final sem rubrica e sem modelo de registro; "Etapa 5 — Escreva o alt text" sem instrução.
- Nenhum Knowledge Check, nenhum ponto de controle 🏁 nas oficinas.

### Rigor técnico
- Rótulos do ChatGPT citados em inglês ("Select", "Aspect ratio", "Save") sem aviso de que a interface em português pode diferir. A ajuda consultada é em inglês.
- Download "JPEG 2K" no Pics não está disponível para Workspace Experiments (só "Original").
- O GIF (desafio da O3) está em lançamento gradual: pode não aparecer.
- A4 não é opção garantida do seletor de proporção. Pedir A4 sem alternativa gera frustração.
- Infográfico conferido só pela ortografia; a OpenAI recomenda conferir rótulos e relações factuais [9].

### Segurança, privacidade e permissões
- Nenhuma orientação sobre "Improve the model for everyone" (ChatGPT) ou atividade do Gemini antes do primeiro uso.
- Nenhum aviso para não enviar foto de pessoa, paciente ou menor; a O3 propõe salvar referência, recurso pensado para rostos.
- Oficina 4 sem regras de saúde e sem decisão de rotulagem. "Bem-vindo" não usa linguagem neutra.
- Nenhuma checagem de direitos, viés ou procedência no Projeto Final.

### Engajamento
- Tom correto. Faltam boxes 💡 ⚠️ 📌 🤓 nos pontos onde ajudariam (só há a 🔑).
- "Quer ir além?" sem forma de validação.

### Potencial oculto
- A comparação entre âncoras (mesmo prompt em duas ferramentas) está só como desafio.
- Templates do ChatGPT, edição por elemento do Pics e texto-primeiro (definir o texto na conversa antes da imagem) não são usados.

### Carga horária
- Tempos atribuídos sem MET. A preparação (Módulo 0) não tem tempo. O Projeto Final com 4 peças estoura tempo e limite de geração.

## 4. Matriz de Soluções e Melhorias

| # | Gargalo | Onde ocorre | Correção concreta | Prioridade |
|---|---|---|---|---|
| 1 | Pics bloqueia conta gratuita | Oficina 2 | Usar Tabs "Google Pics" / "App Gemini" em todas as etapas Google, com os rótulos PT da ajuda; declarar no início quem usa qual | Alta |
| 2 | Sem Módulo 0 | Início | Inserir "Preparação" no começo da Oficina 1: conferir login no ChatGPT, abrir docs.google.com/images/create para saber se o Pics está liberado, senão gemini.google.com; checklist de acesso com 🏁 | Alta |
| 3 | Privacidade antes do primeiro uso | Oficina 1, preparação | Etapa para decidir sobre `Settings > Data controls > Improve the model for everyone`; regra "nenhuma foto de pessoa, paciente ou menor" em box ⚠️ | Alta |
| 4 | Limite de geração | Antes das oficinas + Se travar | Orçamento de gerações por oficina (tabela); orientação de dividir em dias; troubleshooting "limite atingido" com aviso de horário de renovação e continuação pela rota Google | Alta |
| 5 | Brief pulado | Oficina 1 | Etapa 1 = preencher brief curto (objetivo, público, canal, proporção, restrições); Etapa 2 = transformar em prompt estruturado | Alta |
| 6 | Etapas com várias ações | O1-E4/E5, Projeto | Quebrar: abrir imagem → Select → pintar área → digitar pedido → conferir; escolher e ajustar em etapas separadas | Alta |
| 7 | Referência salva não confirmada para imagem gerada | Oficina 3 | Baixar o mascote, enviá-lo de volta e pedir para salvar como "miolo"; se a opção não aparecer, Tabs/alternativa: mesma conversa + imagem anexada + descrição fixa repetida (orientação do Cookbook) | Alta |
| 8 | Saúde sem salvaguarda | Oficina 4 | Checklist de segurança (sem anatomia, sem diagnóstico, sem "antes e depois", sem pessoa real, linguagem simples, revisão por profissional) + decisão de rotulagem; trocar "Bem-vindo" por "Boas-vindas" | Alta |
| 9 | A4 não garantido | Oficina 4 | Pedir "vertical, proporção 2:3 (próxima do A4)" e explicar a margem de corte; registrar pendência | Média |
| 10 | Infográfico sem conferência factual | Oficina 2 | Abordagem texto-primeiro (gerar e conferir os quatro rótulos e a ordem na conversa antes da imagem) + tabela de conferência rótulo × fonte | Alta |
| 11 | Rótulos EN não avisados | Todas | Nota de atualização no cabeçalho e pendência de validação; manter rótulo oficial entre aspas | Média |
| 12 | JPEG 2K indisponível no Experiments | Oficina 2 | Tabs: "Original" para Experiments; Gemini "Baixar no tamanho original" | Média |
| 13 | Sem verificação formativa e ponto de controle | Todas | Um Knowledge Check por oficina + 🏁 após etapas críticas | Alta |
| 14 | Projeto Final grande demais | Projeto Final | Reduzir para 3 peças (principal, variação de proporção, peça com texto), com ficha de registro, alt text, checklist responsável e rubrica 0–2 | Alta |
| 15 | Comparação entre âncoras só opcional | Oficina 2 | Etapa de comparar o resultado Google com uma geração do mesmo pedido no ChatGPT (opcional se o limite estiver curto) — manter como desafio, mas com critérios de comparação | Baixa |
| 16 | GIF em lançamento | Oficina 3, desafio | Trocar por desafio estável (terceira cena com expressão diferente) e citar GIF como "se aparecer" | Baixa |
| 17 | Boxes ausentes | Todas | 1–2 boxes por oficina nos pontos de risco | Baixa |

## 5. Roadmap de Expansão

| Tópico | Cabe neste curso? | Destino |
|---|---|---|
| Edição por elemento no Pics (até 5 mudanças) | Sim | Oficina 2, aba Pics |
| Templates do ChatGPT | Sim, desafio | Oficina 1, "Quer ir além?" |
| Tradução do texto da imagem | Sim, desafio | Oficina 4, "Quer ir além?" |
| Pics dentro do Slides | Sim, desafio | Oficina 2, "Quer ir além?" |
| Verificação de SynthID no Gemini | Sim, Parte dos Dez | Dica |
| GIF, esboço no celular, avatar | Não (instável ou sensível) | Curso posterior |
| Canva para diagramação | Não | Curso Canva Magic Studio |

Não verificado: nenhum passo foi executado em tela nesta auditoria; rótulos do ChatGPT em português e a existência de "salvar referência" para imagem gerada continuam pendentes. A auditoria foi feita pelo mesmo modelo que escreveu a v1.0.
