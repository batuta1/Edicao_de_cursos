# Pesquisa de conteúdo bruto — GitHub Copilot

| Campo | Valor |
|---|---|
| Assunto | GitHub Copilot |
| Registros | `github-copilot-essentials` e `github-copilot-hands-on` |
| Produtos | Ementa completa, curso Essentials e curso Hands On |
| Onda | 3 (rankings #62 e #63; 81 pontos no curso priorizado) |
| Ferramenta-âncora | GitHub Copilot |
| Trilhas | T4 — Programação com IA, pos. 3; TE2 — Programação assistida e agentes de código, pos. 3 |
| Versão | 8 (16 de dezembro de 2026), alinhada à planilha v0.4 |
| Arquivo de saída | `ConteudoBruto_github-copilot.txt` |

## Como usar

Cole o bloco **Prompt** no ChatGPT Work. Salve TXT e materiais em
`Pesquisa Conteudo Onda 3/conteudo-bruto/github-copilot/`.

## Prompt

```text
# PAPEL
Reúna CONTEÚDO BRUTO verificável para a ementa e os cursos Essentials e Hands On
da IAClube.com. Não escreva o curso. Data de referência: 16 de dezembro de 2026.
Confirme recursos, IDEs, agentes, modelos, planos, limites, políticas e menus na
data da pesquisa.

# OS CURSOS
- Assunto: GitHub Copilot para escrever, entender, testar, revisar e entregar software.
- Produtos: ementa integral; Essentials 100–130 min; Hands On 60–90 min com 4
  oficinas e projeto final; cursos autoinstrucionais.
- Competência: usar o Copilot dentro de um fluxo de desenvolvimento verificável,
  preservando requisitos, testes, segurança, autoria e revisão humana.
- Tarefa observável: abrir um repositório pequeno, dar contexto e instruções,
  planejar uma mudança, gerar/editar código, executar testes, revisar o diff e
  registrar a alteração sem expor segredos.
- Público: iniciantes com fundamentos de programação e profissionais de tecnologia.
- Pré-requisito: editor, Git/GitHub e leitura básica de código; Hands On após Essentials.
- Encaixe: T4 pos. 3; TE2 pos. 3.
- Fora do escopo: ensinar programação do zero; administração corporativa profunda;
  arquitetura de sistemas grandes; curso completo de Git/GitHub; comparação de
  todos os agentes de código.

# NECESSIDADES E PROFUNDIDADE
Traga nomes exatos de menus e comandos, IDE/plataforma, plano, limites, passos,
resultado, testes e recuperação. Separe sugestão inline, chat, edição, agentes e
recursos na GitHub.com. Dois terços do conteúdo devem ser uso prático; APIs e
administração vão ao apêndice. Use repositório público pequeno, licença clara,
dependências seguras e testes executáveis localmente.

# PARTE GERAL
Identidade/histórico; acesso, IDEs, conta, planos e limites; primeiros passos;
glossário; funcionalidades; casos reais; prompting/instruções; segurança,
privacidade e propriedade intelectual; erros e recuperação; comparação; novidades;
material oficial; exercícios e projetos.

# FOCO ESPECÍFICO
1. Mapa atual: completions, Chat, Edits, agent mode/coding agent, plan mode,
   code review, CLI, GitHub.com, mobile e integrações; confirme nomes e planos.
2. Instalação e autenticação em VS Code e outros IDEs oficialmente suportados;
   habilitar/desabilitar, status, atualização e diagnóstico.
3. Contexto: arquivo/seleção/workspace/repositório, anexos, referências, indexação,
   instruções do repositório, prompt files, skills, custom agents e MCP; separe
   usuário final de configuração avançada.
4. Fluxo de tarefa: entender issue, explorar código, formular plano, implementar
   em mudanças pequenas, testar, revisar diff, documentar e abrir PR.
5. Sugestões inline: aceitar parcial, rejeitar, navegar alternativas, comentar e
   gerar testes sem perder entendimento do código.
6. Chat e edição: explicar, localizar, refatorar, corrigir erro, gerar teste e
   documentação; como limitar arquivos e verificar cada resposta.
7. Agentes locais e na nuvem: autonomia, ambiente, branch/PR, logs, supervisão,
   permissões, interrupção, custo e fronteiras entre recursos.
8. Modelos e premium requests: seleção, fallback, multiplicadores, limites,
   medição e efeito dos planos; confirme a terminologia atual.
9. Segurança: segredos, código malicioso, dependências, prompt injection em repo,
   comandos de terminal, vulnerabilidades, licenças e revisão de código gerado.
10. Privacidade e propriedade intelectual: retenção, treinamento, filtros de código
    público, políticas individuais/Business/Enterprise e responsabilidade do autor.
11. Avaliação: testes, linters, type checking, cobertura, análise de segurança,
    revisão humana, critérios de aceitação e comparação antes/depois.
12. Práticas com um repositório pequeno: explicar, corrigir bug, adicionar função,
    criar testes e preparar PR, incluindo falhas deliberadas e gabarito verificável.

# FONTES E MATERIAIS
Priorize GitHub Docs, features, planos, políticas, Trust Center, changelog, Skills
e repositórios oficiais; depois estudos e avaliações independentes. Liste guias,
vídeos/transcrições, repositórios, issues e arquivos de exercício em MATERIAIS
PARA BAIXAR com licença e commit/tag. Teste comandos e links. Registre título,
URL, tipo, data da fonte e acesso.

# REGRAS
Use NÃO ENCONTRADO; [CONFIRMADO], [VERIFICAR] e [SUGESTÃO] corretamente. Dê data
a planos, modelos, limites e menus. Não invente resultados de testes. Diferencie
IDE, GitHub.com, local e nuvem. Não escreva módulos nem objetivos. Escreva em
pt-BR e preserve nomes oficiais. Toda prática precisa funcionar sem instrutor.

# ENTREGA
Entregue `ConteudoBruto_github-copilot.txt` UTF-8 nas seções 0–20: Resumo;
Identidade; Acesso; Primeiros passos; Glossário; Funcionalidades; Casos; Boas
práticas/prompts; Segurança/privacidade; Limitações/erros; Comparação; Novidades;
Material didático; Exercícios 13a/13b/13c; Foco; Trechos; Materiais; Páginas;
Lacunas; Apêndice; Fontes numeradas. Cite cada afirmação pelo número da fonte.

# CHECKLIST
[ ] Sustenta ementa, Essentials e Hands On para T4 e TE2.
[ ] Recursos, IDEs, agentes, modelos, planos e limites foram confirmados.
[ ] A tarefa cobre contexto, plano, código, testes, diff e registro da mudança.
[ ] Exercícios têm repositório/licença, preparação, comando e resultado esperado.
[ ] Segurança, segredos, licenças, privacidade e prompt injection foram cobertos.
[ ] Todos os focos têm resposta ou NÃO ENCONTRADO.
[ ] Materiais/páginas e links foram verificados.
[ ] Pelo menos dois terços tratam do que o aluno vê e faz.
```

