# Contornos — Microsoft 365 Copilot

Arquivo-base das duas trilhas. Outra pessoa deve conseguir escrever a v1.0 só com ele.

## Objeto base

**Microsoft 365 Copilot: produzir, resumir, analisar e acompanhar trabalho com fontes
organizacionais e revisão humana**, tendo o Microsoft 365 Copilot (licença "Premium") como
ferramenta-âncora e o Copilot Chat (Basic) como alternativa sem licença paga.

- Competência: usar o Copilot no Microsoft 365 para produzir, resumir, analisar e acompanhar
  trabalho com fontes organizacionais e revisão humana.
- Tarefa observável: localizar e organizar contexto, criar e revisar um documento, analisar
  informação e transformar reunião/comunicação em ações rastreáveis.
- Mensagem central (fio condutor das duas trilhas): **o Copilot enxerga tudo o que você pode
  ver — inclusive o que ficou aberto por engano; escolha a fonte, abra a citação e assine só o que
  conferiu.**
- Fluxo-espinha (da pesquisa, seção 0): CONTEXTO (ler o rótulo, escolher as fontes, checar
  permissão) → PRODUÇÃO (Word/PowerPoint com referência a arquivos) → ANÁLISE (Excel) →
  COMUNICAÇÃO E REUNIÃO (Outlook/Teams: resumo, decisões, tarefas) → VERIFICAÇÃO (citações,
  números, nomes, prazos) → REGISTRO (o que foi gerado por IA, quem revisou, onde está a fonte).

## Público-alvo

Profissionais em geral que já usam o Microsoft 365 no trabalho, com recortes de exemplo para
finanças/negócios, jurídico, administração pública/regulação e saúde (trilhas de catálogo T7, F3,
J3, R3, S3). Nenhum conhecimento técnico; não exige administração de tenant.

## Pré-requisitos

- Ambas as trilhas: uso básico de Word, Excel, Outlook e Teams; saber abrir e salvar arquivos no
  OneDrive.
- Hands-on: ter feito **Microsoft 365 Copilot — Essentials**.

## Recursos necessários

- Essentials: apenas o curso no Rise 360. Nenhuma conta, licença ou instalação.
- Hands-on:
  - conta de trabalho ou escola (Microsoft Entra ID) com Microsoft 365 e acesso ao Copilot.
    Caminho principal: **Microsoft 365 Copilot (Premium)** ou **M365 Copilot (Basic)** (Copilot
    dentro de Word, Excel, PowerPoint e Outlook). Caminho alternativo, documentado oficina por
    oficina: **Copilot Chat (Basic)**, anexando os arquivos ao chat;
  - Word, Excel, PowerPoint e Outlook para Microsoft 365 (área de trabalho ou web) e OneDrive;
  - o "kit Aurora" — material fictício da Distribuidora Aurora Ltda., escrito no próprio curso
    (e-mail da diretoria, relatório trimestral, transcrição de reunião em texto, dados de entregas
    em texto separado por ponto e vírgula). Nenhum dado pessoal real;
  - autorização da organização para usar o Copilot com material de treinamento.
- Quem não tem conta de trabalho: Microsoft 365 Personal ou Premium (conta pessoal) só com o kit
  fictício, ciente de que não há proteção de dados corporativos (EDP).

## Configuração

| Item | Essentials | Hands-on |
|---|---|---|
| Autoinstrucional | Sim | Sim (AUTOINSTRUCIONAL: nenhum passo depende de explicação ao vivo) |
| Carga horária alvo | 100–130 min | 60–90 min |
| Unidades | 4 módulos de conteúdo + 1 de síntese | 4 oficinas + 1 projeto final |
| Registro | Formal, impessoal | 2ª pessoa, leve |

A carga horária vem do prompt de pesquisa da Onda 2 (`09-microsoft-365-copilot-essentials.md`) e
prevalece sobre o padrão de 90–120 min do prompt-mestre Articulate Hands-on.

## Fora do escopo

Copilot Studio e criação de agentes próprios; administração profunda (Purview, SharePoint Advanced
Management, Copilot controls — vão ao apêndice da pesquisa, não ao curso); Microsoft 365 como
suíte; cada aplicativo como curso isolado; estatística e limpeza avançada de dados (curso "IA para
Análise de Dados"); consentimento, transcrição e ferramentas de terceiros em reuniões (curso "IA
para Reuniões"); diagnóstico, parecer jurídico ou decisão regulatória automatizada; Security
Copilot, GitHub Copilot, Dragon Copilot.

## Encaixe nas trilhas do catálogo

T7 — Documentos, pos. 6; F3 — Negócios, pos. 7; J3 — Jurídica, pos. 7; R3 — Regulação, pos. 6;
S3 — Saúde, pos. 6.

## Material-fonte

Há material-fonte: `Pesquisa Conteudo Onda 2/conteudo-bruto/microsoft-365-copilot/ConteudoBruto_microsoft-365-copilot.txt`
(pesquisa de 18/11/2026), com páginas oficiais da Microsoft em PDF (visão geral, licenças, preços
BR, privacidade, limites, Word, Excel, PowerPoint, Outlook, Teams, Workspaces, Pages, DLP,
Researcher), avaliações governamentais (GDS e DBT do Reino Unido, Tesouro australiano), normas
brasileiras (LGPD, OAB Rec. 001/2024, CNJ Res. 615/2025, CFM Res. 2.454/2026) e guias PPTX da
Microsoft. As páginas de suporte de Word, Excel, PowerPoint e Outlook foram lidas diretamente para
confirmar os passos do Hands-on.

Dados factuais que **precisam de validação humana** antes da publicação:

1. Rótulos de interface em português: todos os passos oficiais estão em inglês ("Summary by
   Copilot", "Draft with Copilot", "Allow editing", "Plan", "Chat only", "Sources", "Keep"...).
2. Quais planos dão o nível "M365 Copilot (Basic)" (Copilot nos apps sem licença paga).
3. Copilot no Teams no nível Basic: a visão geral diz que resume reuniões; o guia de Teams diz que
   exige licença. Contradição não resolvida.
4. Preços em R$ (consulta de 18/11/2026) e a mudança de 01/12/2026 (compra sem licença-base),
   relatada só por fontes secundárias.
5. Nome "Objetivo + Contexto + Fonte + Expectativa" do modelo de prompt da Microsoft.
6. DBT: frase sobre ausência de evidência de produtividade; Tesouro australiano: ponto de
   equilíbrio de 13 min/semana.
7. Uso de "/" para citar arquivos no nível Copilot Chat (Basic); onde fica o "Show Changes" no
   Excel; nome em pt-BR de "Coaching by Copilot".
8. Artigos exatos da OAB Rec. 001/2024 e da CNJ Res. 615/2025.

## Decisões de contorno

- Essentials não opera ferramenta: aplicativos aparecem por descrição, comparação e cenário.
- Segurança, permissões e LGPD entram no Módulo 2 do Essentials e na Oficina 1 do Hands-on — antes
  do primeiro prompt com dado de trabalho.
- Hands-on tem um único conjunto de material (kit Aurora) que atravessa as quatro oficinas e o
  Projeto Final, para que cada oficina reaproveite o resultado da anterior.
- Caminho principal exige Copilot dentro dos apps; para quem só tem Copilot Chat (Basic), cada
  oficina traz um caminho alternativo por anexo no chat. Sem nenhuma conta Microsoft 365, o
  Hands-on não é executável — isso é declarado antes da Oficina 1.
- Teams com Copilot exige reunião real com transcrição: no Hands-on, a reunião chega como
  transcrição em texto; o Copilot no Teams fica como desafio opcional.
- Não é aconselhamento jurídico, médico ou financeiro: o curso cita as fontes e manda validar com
  o jurídico, o encarregado de dados ou o conselho profissional.
