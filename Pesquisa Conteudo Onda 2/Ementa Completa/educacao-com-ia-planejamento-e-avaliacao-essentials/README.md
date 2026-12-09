# educacao-com-ia-planejamento-e-avaliacao-essentials

Curso **Educação com IA: Planejamento e Avaliação** (catálogo `novos-cursos-iaclube-priorizacao-v6.json`,
Onda 3, ranking 38, produzido na Onda 2 por entrar em T12, E2 e S5; par Hands-on produzido na mesma
rodada), gerado com a skill `criar-ementa-curso` a partir do conteúdo bruto em
`Pesquisa Conteudo Onda 2/conteudo-bruto/educacao-com-ia-planejamento-e-avaliacao-essentials/`.
Duas trilhas: Essentials (130 min) e Hands-on (113 min).

## Produtos

| Arquivo | O que é |
|---|---|
| [ementa.md](ementa.md) | Ementa consolidada |
| [roteiros/roteiro-essentials.md](roteiros/roteiro-essentials.md) | Roteiro final Essentials (Módulos 0–7) |
| [roteiros/roteiro-hands-on.md](roteiros/roteiro-hands-on.md) | Roteiro final Hands-on (preparação, 4 oficinas, Projeto Final com rota de saúde) |
| [roteiros/roteiro-articulate-essentials.md](roteiros/roteiro-articulate-essentials.md) | Versão Rise 360 do Essentials (cues `» IA:`, ▼▼▼/▲▲▲, "Mão na massa") |
| [roteiros/roteiro-articulate-hands-on.md](roteiros/roteiro-articulate-hands-on.md) | Versão Rise 360 do Hands-on, com os quatro arquivos de prática embutidos, gabaritos e três desafios por oficina |
| [materiais/curso-educacao/](materiais/curso-educacao/) | Plano com 9 erros, capítulo I de Dom Casmurro (1899), respostas fictícias, folheto de saúde fictício e quatro gabaritos |
| [carga-horaria/met-tabela.md](carga-horaria/met-tabela.md) | Tabela MET (cópia da skill) |
| [carga-horaria/carga-horaria-essentials.md](carga-horaria/carga-horaria-essentials.md) | 16 atividades, 130 min, 39% / 61% |
| [carga-horaria/carga-horaria-hands-on.md](carga-horaria/carga-horaria-hands-on.md) | 19 atividades, 113 min, 11% / 89% |

## Processo (não é entregável)

| Arquivo | O que é |
|---|---|
| [_processo/00-contornos.md](_processo/00-contornos.md) | Objeto base, Resolução CNE/CP 1/2026, público, rotas, escopo, materiais |
| [_processo/01-v1-essentials.md](_processo/01-v1-essentials.md) | Versão 1.0 do Essentials (economia de tempo, correção em lote) |
| [_processo/01-v1-hands-on.md](_processo/01-v1-hands-on.md) | Versão 1.0 do Hands-on |
| [_processo/02-analise-essentials.md](_processo/02-analise-essentials.md) | Auditoria (nota 1/10), matriz E1–E10 |
| [_processo/02-analise-hands-on.md](_processo/02-analise-hands-on.md) | Auditoria (nota 1/10), matriz H1–H9 |

## Decisões de design

- **A Resolução organiza o curso:** a CNE/CP 1/2026 (11/11/2026) ganhou módulo próprio antes da
  produção (Módulo 2). Os arts. 14 § 2º, 15, 40 e 41 foram conferidos no texto. O registro de uso de
  IA é entrega obrigatória.
- **Revisão crítica como habilidade central:** Módulo 6 e Oficina 4, com checklist de nove itens e
  plano com nove erros plantados. A evidência do Peru (sem economia de tempo, com melhor detecção de
  erros) justifica a ênfase.
- **Evidência equilibrada:** EEF (−31%) ao lado do Banco Mundial (sem economia de tempo).
- **Rotas gratuitas:** A = Teachy ou Khanmigo; B = assistente geral com código colado. O MagicSchool
  aparece no mapa, mas não como rota, porque não declara alinhamento à BNCC.
- **Nenhum aluno real:** perfil funcional no lugar de diagnóstico; respostas fictícias; o nome com
  laudo do plano com erros é fictício e serve justamente para ser apontado.
- **Habilidade âncora EF05MA04:** conferida no PDF da BNCC; o código errado plantado (EF05MA30)
  fica fora da faixa EF05MA01–EF05MA25.
- **Rota de saúde (S5):** folheto fictício de higiene das mãos baseado nas recomendações da OMS, com
  gabarito de 8 informações e regra de nada clínico novo.
- **Carga do Essentials no limite (130 min):** oito módulos mantidos; corte sugerido declarado na
  carga horária.

## O que não foi verificado (pendente de validação humana)

1. **Interfaces:** nenhuma tela vista. Conferir `Teacher Tools > Plano de Aula` (Khanmigo), campos do
   gerador e `Acessibilidade > Legibilidade e Formato` (Teachy).
2. **Khanmigo em português para professores:** gratuidade "com oferta da Microsoft", e-mail exigido.
3. **Resolução:** texto lido na compilação da ABMES; trocar pela fonte oficial.
4. **Acerto de códigos da BNCC** pelas ferramentas: não testado.
5. **Comportamento das ferramentas** com o plano com erros e no teste da rubrica: não observado.
6. **Folheto de saúde:** fictício; tempos (40–60 s; 20–30 s com álcool 70%) seguem a OMS, mas pedem
   revisão de profissional de saúde antes da gravação.

## Próximos passos (fora desta skill)

Carregar no Articulate o `promptArticulate.md` do projeto + `roteiros/roteiro-articulate-<trilha>.md`
→ gerar o curso → verificação visual → exportar SCORM → `revisar-curso-scorm`.
