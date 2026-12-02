# Contornos — IA para Reuniões

Arquivo-base das duas trilhas. Outra pessoa deve conseguir escrever a v1.0 só com ele.

## Objeto base

**IA para Reuniões: preparar, registrar, resumir e transformar reuniões em ações com
consentimento, revisão e rastreabilidade**, com Otter.ai, Fireflies.ai e Microsoft 365 Copilot no
Teams como ferramentas-âncora.

- Competência: preparar, registrar, resumir e transformar reuniões em ações com consentimento,
  revisão e rastreabilidade.
- Tarefa observável: configurar captura/transcrição, obter notas e resumo, conferir o registro,
  extrair decisões e tarefas e compartilhar com segurança.
- Mensagem central (fio condutor das duas trilhas): **poder gravar não é o mesmo que poder entregar
  a conversa a um fornecedor de IA — avise, peça concordância, ofereça alternativa; e nenhum resumo
  sai da sua mão sem ser conferido no áudio.**
- Ciclo observável que atravessa as trilhas (fluxo-espinha da pesquisa): PAUTA → CONVITE COM AVISO
  DE IA → CONSENTIMENTO NO INÍCIO → CAPTURA (bot, desktop sem bot, celular ou upload) → TRANSCRIÇÃO
  → RESUMO → CONFERÊNCIA (timestamp; dito × inferido; falantes) → ATA COM DECISÕES E TAREFAS
  (responsável + prazo + trecho de origem) → COMPARTILHAMENTO MÍNIMO → ACOMPANHAMENTO →
  DESCARTE/RETENÇÃO.

## Público-alvo

Profissionais de conhecimento e de negócios, jornalistas e pesquisadores, e equipes de saúde.
Nenhum conhecimento técnico. Os três perfis aparecem nos exemplos e cenários (trilhas de catálogo
T9/F3 — negócios; C5 — jornalismo e pesquisa; S3 — documentação clínica).

## Pré-requisitos

- Ambas as trilhas: uso básico de videoconferência (Zoom, Meet ou Teams) e de um assistente de IA
  conversacional.
- Hands-on: ter feito **IA para Reuniões — Essentials**.

## Recursos necessários

- Essentials: apenas o curso no Rise 360. Nenhuma conta, instalação ou ferramenta.
- Hands-on:
  - conta gratuita no Fireflies.ai (plano Free) — ferramenta do caminho principal, porque declara
    pt-BR, aceita upload no plano gratuito e tem aviso de gravação e privacidade configuráveis;
  - celular com o gravador de voz do próprio aparelho (ou computador com microfone) para gravar a
    reunião simulada;
  - editor de texto ou planilha (Word, Google Docs, Planilhas, Excel ou equivalente) para a folha
    de conferência e a ata;
  - roteiro da reunião simulada, fornecido no próprio curso (serve de gabarito: é a "transcrição
    humana" de referência);
  - de preferência, duas pessoas que aceitem ler as falas com você; sozinho também funciona.
- Caminhos alternativos citados, sem passo a passo completo: Otter.ai Basic (gratuito) e Teams com
  Microsoft 365 Copilot ou Teams Premium (só para quem já tem licença corporativa).

## Configuração

| Item | Essentials | Hands-on |
|---|---|---|
| Autoinstrucional | Sim | Sim (AUTOINSTRUCIONAL: nenhum passo depende de explicação ao vivo) |
| Carga horária alvo | 100–130 min | 60–90 min |
| Unidades | 4 módulos de conteúdo + 1 de síntese | 4 oficinas + 1 projeto final |
| Registro | Formal, impessoal | 2ª pessoa, leve |

A carga horária vem do prompt de pesquisa da Onda 2 (`07-ia-para-reunioes-essentials.md`) e
prevalece sobre o padrão de 90–120 min do prompt-mestre Articulate Hands-on.

## Fora do escopo

Apresentações; edição geral de áudio ou podcast; documentação clínica automatizada sem validação;
vigilância ou monitoramento de empregados; Microsoft 365 Copilot completo (só o Copilot em reuniões
do Teams); gravação sem consentimento; administração de tenant e APIs (apêndice técnico, não aula).

## Encaixe nas trilhas do catálogo

T9 — Apresentações e reuniões, posição 4; C5 — Apuração, checagem e pesquisa de audiência,
posição 5; F3 — Documentos, propostas e apresentações de negócio, posição 6; S3 — Documentação
clínica e comunicação, posição 5.

## Material-fonte

Há material-fonte: `Pesquisa Conteudo Onda 2/conteudo-bruto/ia-para-reunioes/ConteudoBruto_ia-para-reunioes.txt`
(pesquisa de 18/11/2026), com 28 PDFs de páginas oficiais (preços, políticas e ajuda de Otter,
Fireflies e Microsoft; LGPD; Resolução CFM 2.454/2026; Código de Ética FENAJ; estudos de ASR em
pt-BR e CORAA). Os PDFs do Fireflies (plano gratuito, upload, uso responsável) foram lidos
diretamente para confirmar os passos do Hands-on.

Dados factuais que **precisam de validação humana** antes da publicação:

1. Preços e planos (USD; o curso não converte para real, exceto o preço oficial em R$ do
   Microsoft 365 Copilot). Divergência Fireflies: armazenamento do Free "400 min por equipe"
   (preços) × "400 min por assento" (guia do plano gratuito).
2. Rótulos de interface: todas as fontes de menu estão em inglês; a ajuda da Otter foi lida só por
   trechos indexados. Rótulos em português não foram conferidos.
3. Fireflies: rótulos da tela de transcrição (timestamp clicável, edição de falante), nome atual do
   assistente (AskFred → Fred, liberação gradual a partir de 11/11/2026), ícone de compartilhar.
4. Otter: se o português lançado em 10/11/2026 é pt-BR.
5. Processos judiciais nos EUA (Otter, Fireflies): só fontes secundárias; o curso os cita como
   sinal de risco, sem datas.
6. STF Tema 237 e Lei 9.296/1996, art. 10-A: texto oficial não conferido.
7. Microsoft: compromisso de não treinamento do Copilot; pt-BR no intelligent recap ("Portuguese").
8. Estudos de escribas clínicos com números (JMIR, npj): não usados; só o ensaio randomizado
   (PMC12768499) é citado, qualitativamente.

## Decisões de contorno

- Essentials não opera ferramenta: Otter, Fireflies e Teams aparecem como exemplos de como cada
  etapa do ciclo se materializa, em comparação e cenário.
- Segurança, consentimento e legislação entram no Módulo 2 do Essentials e na Oficina 1 do
  Hands-on — antes de qualquer captura real.
- Hands-on usa um único caminho principal (Fireflies Free + gravação no celular + upload) para que
  o aluno sem empresa consiga fazer tudo de graça. Upload em vez de bot: não depende de agenda, de
  admissão na sala de espera nem de permissão do empregador para bots externos.
- Material de prática: reunião simulada escrita pela equipe, com erros-armadilha previsíveis
  (número, data, negação, nome próprio, tarefa sem prazo, ironia). O roteiro é o gabarito. Nenhum
  áudio de terceiros, paciente ou cliente real; CORAA e AMI não são usados (licença não validada
  para curso pago).
- O plano Free do Fireflies dá 3 créditos de transcrição na inscrição pelo site; o curso usa 2
  (Oficina 2 e Projeto Final). Baixar transcrição exige plano pago, por isso a conferência e a ata
  são feitas num documento do próprio aluno, copiando trechos.
- Teams com Copilot: conceitual no Essentials; no Hands-on, só desafio opcional para quem já tem
  licença.
- Não é aconselhamento jurídico: o curso cita fontes oficiais e manda validar com o jurídico ou o
  conselho profissional.
