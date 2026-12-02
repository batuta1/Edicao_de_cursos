# Análise Crítica 360 — IA para Reuniões (Hands-on), versão 1.0

- Objeto base: IA para Reuniões (caminho principal: Fireflies.ai Free; alternativas Otter.ai e Teams com Copilot)
- Público-alvo: profissionais de conhecimento e negócios, jornalistas/pesquisadores, equipes de saúde; sem conhecimento técnico; já fizeram o Essentials
- Pré-requisitos declarados: conta gratuita no Fireflies, celular ou microfone, editor de texto
- Trilha: Hands-on (2ª pessoa, leve, autoinstrucional, 60–90 min)

## 1. Sumário Executivo

**Nota: 3,5/10.** O esqueleto está certo (capturar → conferir → ata → compartilhar/descartar →
projeto) e o tom é o da trilha, mas a v1.0 **não é executável sozinha** e tem **um passo que causa
dano real**.

- **Bloqueio:** o "roteiro da reunião simulada" é citado em quatro oficinas e não existe no
  documento. Sem ele não há gravação, nem gabarito, nem Oficina 2.
- **Dano real:** a Oficina 1 manda conectar a agenda antes de qualquer ajuste. Com a agenda
  conectada e a entrada automática padrão, o bot pode entrar nas reuniões de trabalho do aluno —
  exatamente o risco que o Essentials ensina a evitar.
- Nenhuma etapa trata de consentimento, aviso de gravação ou permissão do empregador antes do
  primeiro uso.
- Faltam três fatos do plano Free que travam o aluno: upload gasta 1 de 3 créditos de transcrição;
  resumo só para gravações acima de 3 minutos; baixar a transcrição exige plano pago.
- O idioma da gravação (português) não é escolhido no upload — a etapa que mais afeta a qualidade.
- O Projeto Final tem só títulos de etapa, sem ação; a Oficina 2 manda comparar "a transcrição
  inteira", o que não cabe em 15 minutos.

## 2. Pontos Positivos (Fortalezas)

- **Upload em vez de bot** como caminho principal: funciona de graça, sem agenda, sem sala de
  espera, sem depender de a empresa liberar bots externos. Manter.
- **Gabarito embutido**: usar um roteiro lido como "transcrição humana" de referência é a forma
  mais barata e legalmente segura de ter gabarito. Manter (e escrever o roteiro).
- **Prompts da Oficina 3** pedem trecho literal, timestamp e "não definido" — exatamente o que
  torna a ata rastreável.
- **Oficina 4 separa ata de transcrição** e termina em exclusão: fecha o ciclo de retenção.
- Tom em 2ª pessoa, leve, com uma dica e um cuidado por oficina; emojis só nos cabeçalhos.
- Parte dos Dez honesta e útil.

## 3. Pontos Negativos e Gargalos (Debilidades)

### Clareza pedagógica
1. Roteiro da reunião simulada ausente (bloqueio total).
2. "Grave a reunião" sem dizer como: qual app, quanto tempo, quantas vozes, formato de arquivo,
   como levar o arquivo do celular para o computador.
3. Oficina 2: "anote cada palavra errada" sobre a transcrição inteira é inviável; falta definir o
   trecho (≈ 100 palavras), o que conta como erro (troca, omissão, acréscimo) e como achar o trecho
   pelo timestamp.
4. Oficina 3: não diz onde fica o AskFred; não manda conferir a resposta contra o roteiro; o
   problema "chefe quer a ata em 10 minutos" contradiz a regra de conferir.
5. Projeto Final: oito títulos sem ação; não há segundo roteiro, nem modelo de pauta, nem modelo de
   aviso.
6. Nenhum "Deu certo?" é observável de verdade ("Ata pronta").

### Rigor técnico
7. Conectar agenda sem antes restringir a entrada automática (`Settings > Recording & Privacy >
   Only joins when invited`).
8. Idioma do upload não escolhido (diálogo "Uploading Files" pede o idioma falado).
9. Créditos do Free não mencionados: o aluno pode gastar os 3 créditos testando e travar no
   Projeto Final.
10. Gravações com menos de 3 minutos não geram resumo — o "Se travar" manda "esperar mais".
11. Download de transcrição é pago; a v1.0 supõe exportar.
12. Privacidade padrão do workspace (`Team Settings > Privacy Settings`) é de administrador; o
    aluno em conta própria é o administrador, mas isso não é dito. Link protegido por senha só em
    Business/Enterprise.
13. Exclusão: o caminho correto no canal Uploads é passar o mouse sobre a gravação > `Delete`; é
    permanente. A v1.0 não pede conferir antes de excluir.
14. Rótulos do Fireflies vêm da ajuda em inglês; a v1.0 não avisa que a interface pode estar em
    inglês ou mudar.
15. AskFred foi rebatizado "Fred" em 11/11/2026, com liberação gradual — o aluno pode não achar o
    nome antigo.

### Segurança e permissões
16. Nenhum pré-filtro: dados reais, conta pessoal × política da empresa, gravar terceiros sem
    concordância. Para o público de saúde, falta a proibição explícita de usar áudio de paciente.
17. A gravação não inclui a fala de consentimento, que é o comportamento a treinar.

### Engajamento
18. Problemas genéricos ("anotações incompletas"); nenhum dos três perfis de público aparece.
19. "Quer ir além?" da Oficina 1 manda convidar o bot para uma reunião real — sem aviso de
    consentimento.

### Potencial oculto
20. Ficaram de fora: Meeting Compliance (aviso automático), Recording Rules, app desktop com
    janela de consentimento e marca d'água "AI Taking Notes", perguntar à reunião com citação de
    trecho, Soundbites, retenção automática por tipo (vídeo, áudio, transcrição, resumo), caminhos
    Otter e Teams para quem já os tem.

### Aderência ao público
21. Público sem conhecimento técnico: falta orientação de onde fica o arquivo gravado no celular e
    como enviá-lo (e-mail para si, cabo, nuvem, app do Fireflies).

### Não verificado
- Rótulos exatos da tela de transcrição do Fireflies (timestamp clicável, edição de falante), o
  ícone de compartilhar e a tela de retenção automática não foram vistos em tela; o roteiro final
  deve descrevê-los de forma genérica onde a fonte não traz o rótulo.
- Formato de arquivo do gravador de cada celular: varia por fabricante.

## 4. Matriz de Soluções e Melhorias

| # | Gargalo | Onde ocorre | Correção concreta | Prioridade |
|---|---|---|---|---|
| 1 | Roteiro ausente | O1–O4 | Escrever no curso a reunião simulada "Boletim da Cooperativa" (3 vozes, ~5 min, >3 min) com armadilhas planejadas (número, data, negação, nome próprio, tarefa sem prazo, ironia, fala sobreposta) e a fala de consentimento na abertura | Crítica |
| 2 | Agenda conectada antes de restringir | O1 | Não conectar agenda no caminho principal; se o cadastro pedir, pular. Se conectar, primeira etapa: `Settings > Recording & Privacy > Only joins when invited` | Crítica |
| 3 | Sem pré-filtro de segurança | O1 | Módulo 0 em Checklist no início da O1: só dados fictícios; conta pessoal fora da empresa ou autorização; ninguém grava sem concordar; nada de paciente/cliente/fonte real | Crítica |
| 4 | Idioma não escolhido | O1 | Etapa própria: no diálogo Uploading Files, escolher Portuguese (Brazil) ou a opção de português disponível | Alta |
| 5 | Créditos e limite de 3 min | Antes, O1, PF | Statement + Text: 3 créditos; o curso usa 2; gravar entre 4 e 6 minutos | Alta |
| 6 | "Grave" sem método | O1 | Etapas: escolher gravador do celular, ambiente, ler com 2 pessoas ou alternar vozes, salvar, conferir formato (M4A/MP3/WAV), levar ao computador ou usar app móvel | Alta |
| 7 | Comparação inviável | O2 | Trecho fixo de ~100 palavras (falas 4 a 7 do roteiro); regra de contagem; fórmula simples; tabela de conferência | Alta |
| 8 | Conferência sem timestamp e sem dito/inferido | O2 | Etapas para localizar cada decisão no texto/áudio e marcar [DITO]/[INFERIDO] no resumo | Alta |
| 9 | AskFred sem lugar e sem conferência | O3 | Descrever genericamente ("assistente de IA da reunião — AskFred ou Fred"), dar prompts verbatim e mandar conferir cada item contra o roteiro antes de ir para a ata | Alta |
| 10 | Ata sem modelo | O3 | Modelo de colunas Decisão/Tarefa, Trecho literal, Timestamp, Responsável, Prazo, Status, Revisado por; ponto de controle com 3 decisões e 3 tarefas do gabarito | Alta |
| 11 | Problema que estimula pular conferência | O3 | Trocar por "a ata vai ser lida por quem não estava — um erro vira compromisso" | Média |
| 12 | Privacidade vaga | O4 | Etapas: conferir acesso da reunião (Details/privacidade), escolher o nível mais restrito disponível; explicar que link com senha é de plano pago; compartilhar a ata por e-mail próprio | Alta |
| 13 | Exclusão sem conferência | O4 | Etapa de conferir que a ata está salva fora do Fireflies antes de `Delete`; ponto de controle "a gravação não aparece em Uploads" | Alta |
| 14 | Retenção ausente | O4 | Text curto sobre exclusão automática por tipo (vídeo, áudio, transcrição, resumo) e desafio opcional para configurá-la, marcado para conferir disponibilidade no plano | Média |
| 15 | Projeto Final vazio | PF | Segundo roteiro curto (reunião de projeto com prazo e responsável), modelos de pauta e aviso, etapas completas, e-mail de follow-up, checklist observável | Crítica |
| 16 | Perfis de público ausentes | Todos | Problemas e desafios citando negócios, jornalismo (conferir aspas) e saúde (passagem de plantão fictícia, sem paciente real) | Média |
| 17 | Desafio com reunião real sem aviso | O1 | Trocar por desafio com Meeting Compliance + "Only joins when invited" + aviso no convite | Alta |
| 18 | Alternativas ausentes | O1, O3 | Accordion "Se o Fireflies não for opção" (Otter Basic: 30 min por conversa, 3 importações na vida; Teams: só com licença e política liberada) | Média |
| 19 | Interface em inglês | Antes | Nota de atualização: rótulos da ajuda em inglês de 18/11/2026; procurar o equivalente | Média |
| 20 | Tempos sem base | Mapa | Recalcular pela MET na Fase 4 | Alta |

## 5. Roadmap de Expansão

**Cabe neste curso:** roteiro simulado com gabarito; Módulo 0 de segurança; configuração mínima do
bot (para quem conectar a agenda); folha de conferência e taxa de erro; ata rastreável; e-mail de
follow-up; exclusão conferida; caminhos alternativos em Accordion; desafios com app desktop sem bot
(janela de consentimento) e Teams com Copilot.

**Fica para outro curso:** bot em reuniões reais com convidados externos; integrações com CRM e
gestores de tarefas; Soundbites e playlists; AskFred em várias reuniões (canais); coaching ao vivo;
administração (privacidade padrão de equipe, SSO, retenção personalizada do Enterprise).
