# Ementa — Google Antigravity: Programar com o Agente de IA do Google

## Identificação

| Campo | Definição |
|---|---|
| Curso | Google Antigravity: Programar com o Agente de IA do Google (registro no catálogo: `gemini-code-assist-essentials`) |
| Natureza | Curto, introdutório e prático; autoinstrucional |
| Trilhas | Essentials e Hands-on |
| Carga horária total | 217 minutos (Essentials 129 min; Hands-on 88 min) |
| Público-alvo | Desenvolvedores e estudantes de computação (T4 — Programação com IA); profissionais de tecnologia e engenharia que programam no trabalho (TE2 — Programação assistida e agentes de código) |
| Pré-requisitos | Ler e executar programa simples em Python; terminal e Git no básico; conta Google pessoal; idade mínima de 18 anos. Hands-on: Essentials deste assunto |
| Recursos necessários | Computador com macOS 13+, Windows 10 64-bit+ ou Linux (glibc 2.28+); Antigravity App; VS Code 1.90+ com a extensão "Google Antigravity"; Python 3.10+; Git; internet. Plano gratuito suficiente |
| Material-fonte | Conteúdo bruto de 13/12/2026 (documentação oficial do Google Antigravity e do Gemini Code Assist, codelabs oficiais, DORA 2025 e 2026, METR, estudos de Paradis, Peng, Pearce e Perry); repositório de prática próprio, testado |

## Objetivo Geral

O curso tem por finalidade habilitar o participante a explicar e implementar código com o agente do
Google Antigravity — sucessor do Gemini Code Assist para pessoas físicas desde 18/06/2026 — no
aplicativo para desktop e na extensão para VS Code, sob controle humano: ambiente com permissões
revisadas, sandbox e Git limpo, pedidos de explicação que não alteram o projeto, implementação
conduzida por plano, testes e leitura de diff, e regras de projeto registradas para o agente. O
produto final é uma mudança de regra de negócio entregue num código legado, com testes de
caracterização e histórico Git que comprova cada etapa.

## Competências a Desenvolver

Concluído o curso, o participante deverá demonstrar capacidade de:

1. Preparar o Antigravity para uso seguro, escolhendo conta, plano e superfície e configurando preset
   de permissão, sandbox, política de revisão de plano e telemetria.
2. Explicar código desconhecido em três escalas — trecho, arquivo e repositório — sem alterar o
   projeto, e conferir a explicação contra o código.
3. Implementar código com o agente por meio de plano, testes e revisão de diff, recusando alterações
   que afrouxem testes e desfazendo o que for preciso.
4. Configurar o agente para o projeto com AGENTS.md e regras de proteção, documentando código sem
   alterar o seu comportamento.

## Estrutura das Trilhas

O Essentials constrói o entendimento — o que é o agente, por que a segurança vem antes, como explicar,
implementar e configurar —, com exercícios curtos no repositório de prática. O Hands-on exercita a
execução em oficinas de problema real e num projeto final. As trilhas podem ser cursadas em sequência
(recomendado) ou isoladamente; o Hands-on pressupõe o ambiente preparado no Essentials.

**Essentials**

| Módulo | Título | Tempo |
|---|---|---|
| 0 | Preparação e Verificação Inicial | 13 min |
| 1 | Do Gemini Code Assist ao Antigravity: o que é um agente de código | 19 min |
| 2 | Segurança Antes do Primeiro Uso | 25 min |
| 3 | Explicar Código Sem Alterar Nada | 16 min |
| 4 | Implementar com Plano, Diff e Testes | 22 min |
| 5 | Configurar o Agente para o Projeto | 16 min |
| 6 | Síntese e Aplicação Integrada | 18 min |

**Hands-on**

| Oficina | Título | Tempo |
|---|---|---|
| 1 | Herdei um projeto: prepare e explique | 17 min |
| 2 | O conversor erra o 4 | 16 min |
| 3 | Implementar do zero no VS Code | 17 min |
| 4 | As regras da casa e as travas | 16 min |
| Projeto Final | Frete grátis no código legado | 22 min |

## Distribuição da Carga Horária

| Trilha | Atividades | Tempo | Teoria : Prática |
|---|---|---|---|
| Essentials | 17 | 129 min | 34% : 66% |
| Hands-on | 11 | 88 min | 9% : 91% |
| **Total** | **28** | **217 min** | **24% : 76%** |

Cálculo pela Métrica de Estimativa de Tempo (`carga-horaria/met-tabela.md`), sem contar downloads,
instalações e a espera das respostas do agente.

## Avaliação

- Critérios de êxito objetivos em cada módulo do Essentials, verificáveis pelo resumo dos testes
  (`python -m unittest -v`) e pelo `git status`; Knowledge Check de planos e avaliação de presets.
- Atividade integradora do Módulo 6 (documentar `frete.py` pelo ciclo completo), com tabela de sete
  critérios.
- No Hands-on, "Deu certo?" com resultado conferível em cada oficina e a checklist de sete itens do
  Projeto Final, com gabarito testado (`materiais/gabarito-antigravity.zip`, 33 testes).

## Pendências de validação

Nenhum rótulo de interface foi visto na tela por esta equipe; todos vêm da ajuda oficial em inglês e
de codelabs (13/12/2026). Antes da publicação, conferir: a herança do preset de permissão pela
extensão do VS Code; o formato da regra Deny `read_file(.env)` e o botão para criá-la; a qualidade
das respostas em português; a cota gratuita (sem número publicado) diante dos exercícios; e os demais
itens listados no `README.md` desta pasta.
