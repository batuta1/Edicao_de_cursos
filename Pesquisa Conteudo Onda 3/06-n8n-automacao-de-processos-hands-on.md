# Pesquisa de conteúdo bruto — N8N: Automação de Processos — Hands On

| Campo | Valor |
|---|---|
| Assunto | N8N: Automação de Processos |
| Registro | `n8n-automacao-de-processos-hands-on` (variante única) |
| Produtos | Ementa completa e curso Hands On |
| Onda | 3 (ranking #76; 75 pontos) |
| Ferramenta-âncora | n8n |
| Trilhas | T10 — Automação e agentes com N8N, pos. 7 |
| Continuidade | Depois de “N8N: Automação de processos na prática — Essentials 5”; não repetir “N8N: Agentes de IA — Essentials 6” |
| Versão | 8 (16 de dezembro de 2026), alinhada à planilha v0.4 |
| Arquivo de saída | `ConteudoBruto_n8n-automacao-de-processos-hands-on.txt` |

## Como usar

Cole o bloco **Prompt** no ChatGPT Work. Salve a entrega, workflows, dados
fictícios e materiais em
`Pesquisa Conteudo Onda 3/conteudo-bruto/n8n-automacao-de-processos-hands-on/`.

## Prompt

```text
# PAPEL
Pesquise na internet e reúna CONTEÚDO BRUTO verificável para a ementa e o curso
Hands On da IAClube.com. Não escreva o curso. Data: 16 de dezembro de 2026.
Confirme versão, interface, nodes, planos, limites, credenciais, execução e
disponibilidade na data da pesquisa.

# O CURSO
- Assunto: automação de processos na prática com n8n.
- Produto: ementa integral e Hands On autoinstrucional de 60–90 min, com 4
  oficinas e 1 projeto final.
- Competência: transformar um processo repetitivo em workflow confiável,
  testável, observável e recuperável.
- Tarefa observável: mapear entradas/regras/saídas, montar workflow com dados
  fictícios, configurar credenciais mínimas, testar por etapas, tratar erro e
  duplicidade, ativar, observar uma execução e desligar ou recuperar com segurança.
- Público: usuários que já concluíram o Essentials 5 e conhecem o editor do n8n.
- Encaixe: T10 pos. 7.
- Fora do escopo: fundamentos do editor já cobertos; agentes de IA/RAG em
  profundidade; desenvolvimento de custom nodes; infraestrutura/self-hosting
  avançada; automações com dados ou pessoas reais nos exercícios.

# NECESSIDADES E PROFUNDIDADE
Este é Hands On: pelo menos 80% deve sustentar prática. Traga versão, node,
operação, tela, credencial, entrada/saída, expressão, teste, erro, log e critério
de êxito. Forneça workflows oficiais ou licenciados em JSON e dados fictícios,
mas nunca segredos. Administração e código avançado vão ao apêndice.

# PARTE GERAL
Atualização do produto; planos e ambiente; glossário necessário; funcionalidades
usadas; casos reais; boas práticas; segurança/LGPD; erros e recuperação;
comparação pontual; novidades; materiais oficiais; oficinas e projetos.

# FOCO ESPECÍFICO
1. Método de mapeamento: evento, entrada, regra, decisão, ação, exceção, dono,
   SLA, dado pessoal, critério de conclusão e possibilidade de reversão.
2. Gatilhos manuais, schedule, webhook e app trigger; polling versus evento,
   dados de teste e escolha segura para cada oficina.
3. Manipulação de dados: items, JSON, schema, mapping, expressions, Edit Fields,
   filtros, merge, split/loop e datas; confirme nomes atuais dos nodes.
4. Fluxo condicional: If, Switch, sub-workflow, espera e aprovação humana; como
   evitar ramos mortos, loops e execução inesperada.
5. Integrações por node e HTTP Request: autenticação, OAuth, paginação, rate limit,
   timeout e princípio de menor privilégio, sem expor token.
6. Teste: fixar/pin data quando apropriado, executar node/trecho/workflow, dados
   de borda, gabarito e diferença entre teste e produção.
7. Confiabilidade: validação, idempotência, deduplicação, retry, backoff,
   tratamento de erro, Error Trigger, compensação e fila manual.
8. Observabilidade: executions, logs, status, duração, entrada/saída, busca,
   alerta, replay/retry e o que registrar sem vazar dado pessoal.
9. Versionamento, templates, export/import JSON, ambientes, variáveis, credenciais,
   ativação/desativação e restauração; confirme recursos por plano.
10. Segurança: credenciais, webhooks, SSRF, community nodes, código, arquivos,
    prompt injection quando houver conteúdo externo e políticas de retenção.
11. Custos e limites: executions, tempo, concorrência, armazenamento, usuários,
    planos Cloud e diferenças relevantes do self-hosted.
12. Oficinas: formulário/planilha para registro e notificação; triagem com regras;
    consolidação agendada; aprovação humana; projeto final com erro e duplicata
    deliberados, métricas e procedimento de desligamento.

# FONTES E MATERIAIS
Priorize docs.n8n.io, node docs, cursos/templates oficiais, preços, segurança,
release notes e GitHub oficial; depois fontes independentes. Liste workflows JSON,
CSV fictício, guias, vídeos/transcrições e páginas de nodes em MATERIAIS PARA
BAIXAR, com versão, licença, risco e nome sugerido. Abra cada JSON, confirme que
não contém credenciais e registre dependências. Teste links e imports quando possível.

# REGRAS
Não invente: NÃO ENCONTRADO. Use [CONFIRMADO], [VERIFICAR] e [SUGESTÃO]. Dê data
a versão, planos e nomes de nodes. Nunca inclua segredo ou dado real. Não escreva
módulos/tempo. Não repita conteúdo introdutório além do necessário à prática.
Escreva em pt-BR, preserve rótulos oficiais e mantenha tudo autoinstrucional.

# ENTREGA
Entregue `ConteudoBruto_n8n-automacao-de-processos-hands-on.txt` UTF-8 com seções
0–20: Resumo; Identidade/versão; Acesso; Preparação; Glossário; Funcionalidades;
Casos; Boas práticas; Segurança; Limitações/erros; Comparação; Novidades;
Material didático; Exercícios 13a/13b oficinas/13c projeto; Foco; Trechos;
Materiais; Páginas; Lacunas; Apêndice; Fontes numeradas. Cite cada afirmação.

# CHECKLIST
[ ] Sustenta um Hands On e encadeia com Essentials 5 sem duplicar Agentes 6.
[ ] Cada oficina tem arquivo inicial, credenciais fictícias, passos e gabarito.
[ ] Testes incluem vazio, inválido, duplicado, falha temporária e reexecução.
[ ] Ativação, observabilidade, recuperação e desligamento foram cobertos.
[ ] Nenhum workflow contém credencial ou dado real.
[ ] Todos os focos têm resposta ou NÃO ENCONTRADO.
[ ] JSONs abrem, dependências/licenças estão registradas e links foram testados.
[ ] Pelo menos 80% sustenta o que o aluno fará.
```

