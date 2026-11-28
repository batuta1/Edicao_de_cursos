# 02 — Análise crítica 360 do Essentials v1.0

Objeto base: apps e plugins do ChatGPT (MCP para o usuário) · Público: T3, não programa ·
Pré-requisitos: MCP - Essentials, ChatGPT Chat - Essentials · Trilha: Essentials.

## 1. Sumário Executivo

**Nota: 2/10.** A v1.0 descreve uma interface que não existe mais e deixa o aluno sem segurança.

- Usa "Configurações > Conectores" e "Developer Mode": a interface atual é **Plugins**; a ajuda
  oficial diz que não é preciso ligar o Developer Mode para servidor personalizado.
- Promete "conectar um servidor MCP" a qualquer usuário: o recurso é de Business, Enterprise e Edu,
  e só para administradores (ou quem recebe permissão por RBAC).
- Não distingue app, plugin, habilidade e servidor MCP — o vocabulário atual da OpenAI.
- Nenhuma palavra sobre permissões (quatro níveis), ações de escrita, treinamento com dados dos apps,
  Memória, injeção de prompt.
- Sem planos: Free tem plugins "Limitado"; criar plugins exige Go ou superior.
- Sem Módulo 0, sem exercícios executáveis, 80 min (fora da faixa 100–130).

## 2. Pontos Positivos

- Começa pelo conceito e termina no uso, ordem adequada ao público.
- Registro formal correto.

## 3. Pontos Negativos e Gargalos

1. Interface obsoleta (Conectores, Developer Mode).
2. Promessa de recurso indisponível ao público (servidor personalizado).
3. Vocabulário app/plugin/habilidade/servidor ausente.
4. Segurança ausente, e chegaria depois do primeiro uso.
5. Planos ausentes.
6. Pesquisa aprofundada com apps (só leitura) ausente.
7. Ações de escrita e aprovação ausentes; nada sobre conferir no serviço e desfazer.
8. Comparação com o Claude (pré-requisito) ausente.
9. Plugin Creator e tarefas acionadas por eventos ausentes.
10. Sem "Mão na massa".

## 4. Matriz de Soluções e Melhorias

| # | Gargalo | Onde | Correção concreta | Prioridade |
|---|---|---|---|---|
| E1 | Sem preparação | Antes do M1 | Módulo 0: plano (tabela Free/Go/Plus), conta Google de teste, onde fica `Plugins` (e `Apps` em versões antigas) | Alta |
| E2 | Interface obsoleta | M1–M3 | Trocar por `Plugins`, `Configurações > Plugins`, `@`/`+`; nota sobre Developer Mode antigo | Alta |
| E3 | Vocabulário | M1 | Módulo sobre app, plugin, habilidade, extensão, servidor MCP, com ligação a MCP - Essentials | Alta |
| E4 | Segurança | Novo M2, antes do uso | Permissões (4 níveis), ações de risco, treinamento/Memória, injeção de prompt (estudo arXiv:2606.00485; ZombieAgent), conta pessoal × trabalho, LGPD | Alta |
| E5 | Planos | M0 | Tabela oficial de 28/11/2026 | Alta |
| E6 | Uso | M3 | Instalar, conectar, `@`, conferir a fonte; pesquisa aprofundada só lê; solução de problemas | Alta |
| E7 | Ações | M4 | Fluxo leitura → ação com aprovação → conferir no serviço → desfazer; tarefas por evento; Plugin Creator | Alta |
| E8 | Servidor personalizado | M5 | Reposicionar como recurso de empresa: quem pode, passo a passo, aviso de risco, controles de admin; comparação com Claude | Alta |
| E9 | Síntese | M6 | Plano de fluxo seguro com tabela de critérios | Média |
| E10 | Mão na massa | Todos | Prompt-base por módulo | Média |
| E11 | Carga | Todos | 100–130 min | Média |

## 5. Roadmap de Expansão

| Tópico | Destino |
|---|---|
| Conhecimento da empresa, agentes do workspace | Menção no M5; curso Agentes Web/Multiagentes |
| Ações financeiras por plugins | Fora (só EUA) |
| Criação de plugins com apps MCP locais | Menção no M4; aprofundamento em Construindo Servidores MCP |
