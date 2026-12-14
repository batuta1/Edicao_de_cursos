# Plano de Aula — Google Antigravity (Essentials)

## Identificação

| Campo | Definição |
|---|---|
| Curso | Google Antigravity |
| Natureza | Curto, introdutório e prático |
| Carga horária | 90 minutos |
| Público-alvo | Desenvolvedores e estudantes de computação |
| Pré-requisitos | Noções de programação |
| Recursos necessários | Computador com internet; conta Google |

### Objetivo Geral

O curso tem por finalidade apresentar o Google Antigravity, sucessor do Gemini Code Assist, de modo
que o participante consiga gerar e explicar código com o agente de IA do Google.

### Competências a Desenvolver

Concluído o curso, o participante deverá demonstrar capacidade de:

1. Descrever o Google Antigravity e suas interfaces.
2. Gerar código com o agente.
3. Explicar código com o agente.
4. Utilizar a ferramenta com segurança.

### Estrutura e Sequência dos Módulos

| Módulo | Título | Referência | Tempo |
|---|---|---|---|
| 1 | O que é o Google Antigravity | Documentação oficial | 20 min |
| 2 | Gerando código com o agente | Quickstart | 25 min |
| 3 | Explicando código | Codelabs | 20 min |
| 4 | Segurança e boas práticas | Permissões | 15 min |
| 5 | Síntese | — | 10 min |

---

# Módulo 1 — O que é o Google Antigravity

> Ponto de partida.

### Objetivos de Aprendizagem

Ao final deste módulo, o participante deverá ser capaz de:

- Definir o Google Antigravity.
- Identificar as interfaces disponíveis.

### Texto Descritivo

O Google Antigravity é a plataforma de desenvolvimento com agentes do Google, lançada em novembro de
2025, que substituiu o Gemini Code Assist para pessoas físicas. Ela oferece um aplicativo para
desktop, uma CLI chamada `agy`, extensões para IDEs e uma versão web.

O agente utiliza modelos Gemini para gerar código, editar arquivos e executar comandos. Há um plano
gratuito e planos pagos (Google AI Pro e Ultra).

### Exercício Prático

Questão: qual comando abre a CLI do Antigravity? (a) `gemini`; (b) `agy`. Gabarito: (b).

---

# Módulo 2 — Gerando código com o agente

> Pressupõe o Módulo 1.

### Objetivos de Aprendizagem

- Instalar o Antigravity.
- Gerar uma função com o agente.

### Texto Descritivo

Baixa-se o instalador em antigravity.google e instala-se o aplicativo. Após o login com a conta
Google, cria-se um projeto e digita-se a instrução na caixa de prompt. O agente cria os arquivos e
executa os comandos necessários. Para agilizar, pode-se utilizar o modo Turbo, que dispensa
confirmações.

Ao final, o agente apresenta as alterações, que podem ser aceitas.

### Exercício Prático

Gerar um script em Python (15 min). Instrução: "Write a simple python script to fetch web page
text". Critério de êxito: o arquivo foi criado.

---

# Módulo 3 — Explicando código

> Pressupõe o Módulo 2.

### Objetivos de Aprendizagem

- Pedir a explicação de um arquivo.
- Gerar documentação.

### Texto Descritivo

O agente explica código a partir de um pedido em linguagem natural, como "Explain `@app.py`". Também
gera docstrings e README.

### Exercício Prático

Pedir a explicação de um arquivo do projeto (10 min). Critério de êxito: o agente respondeu.

---

# Módulo 4 — Segurança e boas práticas

> Pressupõe o Módulo 3.

### Objetivos de Aprendizagem

- Conhecer os modos de permissão.

### Texto Descritivo

O Antigravity oferece os presets Request Review, Auto e Turbo. Recomenda-se revisar o código gerado
antes de utilizá-lo e não compartilhar dados sigilosos.

### Exercício Prático

Questão: qual preset pede aprovação antes de ações sensíveis? Gabarito: Request Review.

---

# Módulo 5 — Síntese e Aplicação Integrada

### Exercício Prático

Criar um pequeno aplicativo com o agente e pedir a explicação do código.

| Critério | Atendido? |
|---|---|
| O aplicativo funciona | |

---

# Encerramento

O curso apresentou o Google Antigravity. Recomenda-se praticar regularmente.

> **Síntese:** o agente do Google acelera a programação.
