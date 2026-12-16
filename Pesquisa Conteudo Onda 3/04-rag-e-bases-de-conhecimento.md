# Pesquisa de conteúdo bruto — RAG e Bases de Conhecimento

| Campo | Valor |
|---|---|
| Assunto | RAG e Bases de Conhecimento |
| Registros | `rag-e-bases-de-conhecimento-essentials` e `rag-e-bases-de-conhecimento-hands-on` |
| Produtos | Ementa completa, curso Essentials e curso Hands On |
| Onda | 3 (rankings #64 e #65; 81 pontos no curso priorizado) |
| Ferramentas-âncora | NotebookLM, Claude Projects e ChatGPT Projects |
| Trilhas | T14 — IA responsável e avaliada, pos. 2; J3 — Redação e análise de documentos jurídicos, pos. 5; R3 — Redação técnica e consultas públicas, pos. 4; TE6 — Adoção, governança e avaliação de IA em TI, pos. 2 |
| Versão | 8 (16 de dezembro de 2026), alinhada à planilha v0.4 |
| Arquivo de saída | `ConteudoBruto_rag-e-bases-de-conhecimento.txt` |

## Como usar

Cole o bloco **Prompt** no ChatGPT Work. Salve a entrega e os materiais em
`Pesquisa Conteudo Onda 3/conteudo-bruto/rag-e-bases-de-conhecimento/`.

## Prompt

```text
# PAPEL
Pesquise na internet e reúna CONTEÚDO BRUTO verificável para ementa, Essentials e
Hands On da IAClube.com. Não escreva o curso. Data: 16 de dezembro de 2026.
Confirme nomes, limites de fontes/arquivos/contexto, planos, idiomas, privacidade,
citações e disponibilidade no Brasil na data da pesquisa.

# OS CURSOS
- Assunto: RAG e bases de conhecimento para usuários finais e equipes, usando
  NotebookLM, Claude Projects e ChatGPT Projects como âncoras.
- Produtos: ementa integral; Essentials 100–130 min; Hands On 60–90 min com 4
  oficinas e projeto final; cursos autoinstrucionais.
- Competência: criar, consultar, avaliar e manter uma base de conhecimento que
  fundamente respostas em fontes autorizadas e exponha lacunas e incertezas.
- Tarefa observável: definir pergunta e escopo, selecionar e preparar fontes,
  criar a base/projeto, consultar com instruções, abrir as evidências, verificar
  resposta e citação, testar lacunas e atualizar ou excluir a base.
- Público: profissionais de conhecimento; jurídico; redação técnica e setor
  público; equipes de TI, governança e avaliação de IA.
- Pré-requisito: arquivos, pesquisa e assistente de IA; Hands On após Essentials.
- Encaixe: T14 pos. 2; J3 pos. 5; R3 pos. 4; TE6 pos. 2.
- Fora do escopo: construir pipeline vetorial por código; banco vetorial em
  produção; parecer jurídico; decisão administrativa; governança de IA completa;
  curso profundo de cada ferramenta-âncora.

# NECESSIDADES E PROFUNDIDADE
Explique RAG para leigos, mas não confunda “anexar arquivo”, busca, memória,
instruções e recuperação com a mesma coisa. Traga menus, planos, limites, formatos,
passos e sinais observáveis. Dois terços devem ser uso prático; embeddings,
arquitetura e APIs ficam no apêndice. Materiais jurídicos e públicos devem ser
oficiais e exercícios não podem pedir aconselhamento ou decisão profissional.

# PARTE GERAL
Identidade e história do conceito; acesso e requisitos; primeiro uso; glossário;
funcionalidades; casos reais; boas práticas/prompts; segurança/privacidade/LGPD;
limitações e erros; comparação; novidades; material oficial; exercícios e projetos.

# FOCO ESPECÍFICO
1. Defina recuperação, geração fundamentada, base de conhecimento, corpus,
   grounding, chunk, embedding, índice, citação, contexto, memória e fine-tuning;
   mostre diferenças e analogias com limites.
2. Fluxo documental: pergunta, critérios de inclusão, coleta, versão, limpeza,
   OCR, metadados, duplicatas, organização, ingestão, consulta, verificação e manutenção.
3. NotebookLM: notebooks, tipos de fonte, descoberta/importação, chat, citações,
   Studio/artefatos, compartilhamento, limites e planos; confirme nomes atuais.
4. Claude Projects: knowledge, instruções, arquivos, contexto, chats, artifacts,
   compartilhamento, limites e planos; confirme o comportamento de recuperação.
5. ChatGPT Projects: arquivos, project instructions, chats, memória/contexto,
   conectores/apps, deep research e compartilhamento; confirme nomes e fronteiras.
6. Para cada âncora: formatos, tamanho/quantidade, OCR, páginas web, atualização,
   sincronização, citações, exportação, exclusão e comportamento quando a fonte falta.
7. Avaliação: conjunto de perguntas com gabarito, precisão da citação, fidelidade,
   cobertura, resposta a lacuna, conflito entre fontes e teste de regressão.
8. Segurança: prompt injection em documentos, fonte maliciosa, dado pessoal,
   sigilo, permissões, compartilhamento, retenção, treinamento e exclusão verificável.
9. Governança: dono da fonte, autoridade, validade, versão, data de revisão,
   proveniência, acesso, atualização e registro de mudanças.
10. Casos de uso em redação/análise jurídica, nota técnica/consulta pública e base
    interna de TI; limites profissionais e revisão por especialista.
11. Comparação entre as três âncoras e fronteira com busca web, SharePoint/Copilot,
    ferramentas de pesquisa e RAG de desenvolvedor, usando critérios verificáveis.
12. Práticas com corpus pequeno e público: norma/política, consulta pública e
    documentação técnica, com perguntas conhecidas, conflito e ausência deliberada.

# FONTES E MATERIAIS
Priorize documentação, ajuda, planos, privacidade e segurança de Google, Anthropic
e OpenAI; NIST/ISO/órgãos públicos quando pertinentes; depois estudos acadêmicos e
fontes independentes. Liste PDFs, conjuntos de documentos, guias e vídeos em
MATERIAIS PARA BAIXAR, com licença, versão, data e hash/identificador quando houver.
Procure especialmente limites, comportamento de citações, dados/treinamento,
prompt injection em RAG e conjuntos de avaliação. Teste links.

# REGRAS
Não invente. Use NÃO ENCONTRADO. Marque [CONFIRMADO] apenas para literal,
[VERIFICAR] para incerteza e [SUGESTÃO] para elaboração. Dê data a limites e
recursos. Cite a fonte original de normas. Não trate resposta fundamentada como
correta sem abrir a evidência. Não escreva ementa/módulos. Escreva em pt-BR e
preserve nomes oficiais. Tudo precisa funcionar sem instrutor.

# ENTREGA
Entregue `ConteudoBruto_rag-e-bases-de-conhecimento.txt` UTF-8 com seções 0–20:
Resumo; Identidade; Acesso; Primeiros passos; Glossário; Funcionalidades; Casos;
Boas práticas/prompts; Segurança/privacidade; Limitações/erros; Comparação;
Novidades; Material didático; Exercícios 13a/13b/13c; Foco; Trechos; Materiais;
Páginas; Lacunas; Apêndice; Fontes numeradas. Cite cada afirmação pelo número da fonte.

# CHECKLIST
[ ] Sustenta os dois cursos e os públicos de T14, J3, R3 e TE6.
[ ] Diferencia RAG, anexo, busca, memória, contexto e fine-tuning.
[ ] Cada âncora tem formatos, limites, passos, citações, privacidade e exclusão.
[ ] Práticas testam resposta correta, conflito e ausência de fonte.
[ ] Segurança documental, sigilo, LGPD, proveniência e manutenção foram cobertos.
[ ] Todos os focos têm resposta ou NÃO ENCONTRADO.
[ ] Materiais/páginas e links foram verificados.
[ ] Pelo menos dois terços tratam do que o aluno vê e faz.
```

