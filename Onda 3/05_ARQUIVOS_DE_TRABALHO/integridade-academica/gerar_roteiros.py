"""Gera os roteiros de insercao (fase B) de Integridade Acadêmica, Essentials e Hands On.

Fonte do conteudo: roteiro-articulate-essentials.md, roteiro-articulate-hands-on.md e
materiais/ (Pesquisa Conteudo Onda 3/Ementa Completa/integridade-academica-e-uso-responsavel-essentials/).
licao = position (0 = primeira). Posicoes = indices do curso REVISADO (fase A); dentro de cada licao,
de baixo para cima (os roteiros sao aplicados em ordem alfabetica, cada um sobre o resultado do anterior).
"""
import json
import pathlib

AQUI = pathlib.Path(__file__).resolve().parent
HTML = '@arquivo:../../../../html/'


def tp(heading, paragraph):
    return {'modelo': 'text-text-heading-paragraph.json', 'itens': [{'heading': heading, 'paragraph': paragraph}]}


def impact(paragraph):
    return {'modelo': 'text-impact-b.json', 'itens': [{'paragraph': paragraph}]}


def lista(itens):
    return {'modelo': 'list-list-numbered.json', 'itens': [{'paragraph': f'<p>{x}</p>'} for x in itens]}


def acc(itens):
    return {'modelo': 'interactive-interactive-accordion.json', 'itens': [{'title': t, 'description': d} for t, d in itens]}


def cont(tipo=''):
    item = {'title': 'Continue'}
    if tipo:
        item['type'] = tipo
    return {'modelo': 'divider-continue-continue.json', 'itens': [item]}


def html(arquivo, trava=False, largura='1'):
    b = {'modelo': 'html-html-inline.json', 'itens': [{'srcdoc': HTML + arquivo}], 'settings': {'width': largura}}
    if trava:
        b['settings']['hasCustomCompletion'] = True
    return b


def q(titulo, alternativas):
    return {'modelo': 'knowledgecheck-knowledgecheck-multiple-choice.json',
            'itens': [{'title': titulo, 'answers': [{'title': t, 'correct': c, 'feedback': f} for t, c, f in alternativas]}]}


def desafio(acao, validacao):
    return f'<p>{acao}</p><p></p><p><strong>Validação:</strong> {validacao}</p>'


def problema(o_que):
    return f'<p>{o_que}</p>'


def tripla(*linhas):
    return '<p>"""<br>' + '<br>'.join(linhas) + '<br>"""</p>'


# ====================================================================== ESSENTIALS
E = [
    # licao 7 (Síntese), de baixo para cima
    ('e01_l7_sintese', 7, 11, [impact('<p>🔑 <strong>Síntese:</strong> a integridade na era da IA não se garante pela detecção, mas pela clareza do combinado, pela transparência do uso e por avaliações que tornam a aprendizagem visível.</p>')]),
    ('e02_l7_prompt', 7, 9, [impact('<p><strong>Mão na massa:</strong> envie ao assistente o prompt abaixo, sem nenhum dado de estudante.</p>' + tripla(
        'Aqui está o planejamento do meu kit de integridade: [colar, sem nomes de estudantes]. Avalie-o por sete critérios: etapa e faixa etária conferidas; nível por atividade; declaração com opção "não usei"; atividade com mudança estrutural; procedimento sem detector como prova; nenhum dado pessoal de estudante; nota de uso de IA. Para cada critério não atendido, proponha a correção. Não invente artigos de lei.'))]),
    ('e03_l7_kit', 7, 8, [html('ess-l7-kit.html', trava=True), cont('completeBlock')]),
    # licao 6 (Diante da suspeita): conferência do mito ou fato, logo depois da questão
    ('e04_l6_mitos', 6, 12, [html('ess-l6-mitos.html')]),
    # licao 4 (Declaração): modelo da UnB, depois da analogia da lista de ingredientes
    ('e05_l4_unb', 4, 8, [impact('<p>Modelo da UnB PGLA (maio de 2026): "Declaro que utilizei a ferramenta [nome da ferramenta], em [data/período], com a finalidade de [revisão linguística / organização de ideias / apoio à tradução / elaboração de quadro / planejamento de escrita / outro]. O conteúdo final, as análises, interpretações, decisões metodológicas e conclusões são de minha responsabilidade autoral."</p>')]),
    # licao 3 (Diretriz): classificação na AIAS antes da questão de gabarito
    ('e06_l3_niveis', 3, 13, [html('ess-l3-niveis.html', trava=True), cont('completeBlock')]),
    # licao 2 (Regras do jogo): o artigo de cada situação, depois da questão "qual é a única permitida?"
    ('e07_l2_permitido', 2, 13, [html('ess-l2-permitido.html')]),
    # licao 1 (Integridade na era da IA): classificação antes da questão de gabarito
    ('e08_l1_condutas', 1, 10, [html('ess-l1-condutas.html', trava=True), cont('completeBlock')]),
]

# ====================================================================== HANDS ON
P_COMUNICADO = ('Escreva um comunicado de meia página para [estudantes / famílias] da turma de [ano ou período], explicando em linguagem simples '
                'quando a IA pode ser usada nas tarefas, por que algumas atividades serão feitas em sala, que nenhum dado pessoal dos estudantes '
                'será inserido em ferramentas externas e como tirar dúvidas.')

H = [
    # licao 2 (Oficina 4 + Projeto Final), de baixo para cima
    ('h01_l2_fim', 2, 15, [tp('Conseguiu! E agora?', '<p>Você escreveu a diretriz, o modelo de declaração, um redesenho que torna a aprendizagem visível e um procedimento que não pune ninguém com base num percentual. É exatamente o que a Resolução pede: clareza, transparência e responsabilidade humana.</p>')]),
    ('h02_l2_projeto', 2, 14, [
        tp('Projeto Final: o kit de integridade da sua disciplina',
           '<p>Agora é a sua turma de verdade (ou o seu cenário, se preferir), sem nenhum dado de estudante. Monte o kit completo da disciplina e o comunicado que apresenta tudo aos estudantes e, na educação básica, às famílias. Não é só juntar as oficinas: as peças têm de conversar entre si.</p>'
           '<p>Você vai usar o kit-integridade, com o que fez nas Oficinas 1 a 4, a política da sua instituição ou rede (se existir) e o assistente gratuito. Siga os nove passos:</p>'),
        lista([
            'Confira a regra da sua etapa (arts. 21 a 23 da Resolução; idade mínima do assistente) e a política da sua instituição.',
            'Adapte a diretriz às suas atividades reais.',
            'Adapte o modelo de declaração.',
            'Redesenhe uma atividade sua.',
            'Escreva o procedimento diante de suspeita, em seis passos.',
            'Gere o comunicado com o prompt: """' + P_COMUNICADO + '"""',
            'Confira a coerência: cada atividade com nível tem declaração prevista? O procedimento cita a diretriz? O comunicado repete os mesmos níveis?',
            'Acrescente a nota de uso de IA no kit (art. 14, § 2º).',
            'Nomeie a versão: <strong>Documentos Google &gt; Última edição &gt; Mais &gt; Nomear esta versão</strong> e digite "Kit v1".',
        ]),
        html('ho-projeto.html', trava=True), cont('completeBlock'),
        tp('A Parte dos Dez: hábitos de quem orienta o uso de IA', '<p>Dez hábitos para levar para a sala:</p>'),
        lista([
            'Leia a regra da etapa antes de propor IA (arts. 21 a 23 da Resolução CNE/CP nº 1/2026).',
            'Dê um nível a cada atividade, não à disciplina inteira.',
            'Ofereça sempre a opção "não usei" na declaração.',
            'Escreva na diretriz o que nunca vai para a IA.',
            'Informe o seu próprio uso de IA nos materiais (art. 14, § 2º).',
            'Detector não é prova; chatbot não é detector.',
            'Peça processo, não confissão.',
            'Garanta um momento em ambiente seguro para o que é essencial.',
            'Revise a diretriz com o olhar do aluno antes de publicar.',
            'Date e versione a diretriz, e revise-a quando a política da sua instituição sair.',
        ]),
    ]),
    ('h03_l2_o4', 2, 14, [
        tp('Oficina 4: indícios, decisão, se travar e desafios', '<p>O que é indício, as três saídas possíveis da decisão e o que fazer se travar. Abra cada item:</p>'),
        acc([
            ('Indício não é prova', '<p><strong>Mudança de estilo (nota 1):</strong> motivo para conversar, não para concluir.</p><p></p><p><strong>Referência não localizada (nota 2):</strong> o indício mais concreto do caso. Referência inventada é um erro típico de IA (caso da retratação no Journal of Academic Ethics, 2026), mas também pode ser erro de digitação ou fonte mal anotada. Pede-se à dupla que mostre a fonte.</p><p></p><p><strong>Falta de declaração:</strong> é descumprimento da diretriz por si só, tratado como tal, e não prova de uso indevido.</p><p></p><p><strong>Uso correto dos dados da aula (nota 3):</strong> conta a favor da dupla.</p>'),
            ('As três saídas da decisão (passo 4)', '<p>(a) A dupla explica e mostra a fonte: caso encerrado, com orientação sobre a declaração.</p><p></p><p>(b) A dupla admite que usou IA para redigir, além do nível 2: aplica-se o que a política prevê, com caráter formativo se a regra não estava clara.</p><p></p><p>(c) Não há como esclarecer: o caso segue para a instância prevista na instituição.</p><p></p><p>Fundamentos: Resolução CNE/CP 1/2026, art. 40, § 1º, IX, e art. 41, X; Andifes ("notificação, oportunidade de resposta, revisão colegiada e orientações formativas"); UnB PGLA ("devido processo legal, o contraditório e a ampla defesa").</p>'),
            ('Se travar: o roteiro saiu acusatório ("confesse")', problema('Peça: "troque por perguntas sobre como vocês fizeram".')),
            ('Se travar: não sabe o que decidir', problema('Use as três saídas do item acima: esclarecido; uso além do nível; encaminhar à instância prevista.')),
            ('Se travar: vontade de pedir "prova de que não usou IA"', problema('Peça processo (versões, fontes, explicação oral), não prova de inocência.')),
            ('Opcional: abra o histórico do seu kit', desafio('Abra o histórico do seu próprio kit-integridade: <strong>Documentos Google &gt; Última edição</strong> (canto superior direito) <strong>&gt; painel à direita</strong>.', 'você vê ao menos duas versões com data e hora, a evidência que pediria a um estudante.')),
            ('Opcional: o convite para a conversa', desafio('Escreva a mensagem que convida a dupla para a conversa, em três frases, sem acusar.', 'nenhuma palavra como "fraude", "cola" ou "plágio".')),
            ('Opcional: o caso no cenário A', desafio('Reescreva o caso para o cenário A e ajuste o procedimento à educação básica.', 'a família é informada (art. 13) e nenhum chatbot foi usado pelos estudantes fora da mediação (art. 23).')),
        ]),
    ]),
    # licao 1 (Oficinas 2 e 3)
    ('h04_l1_o3', 1, 19, [
        html('ho-o3-checklist.html', trava=True), cont('completeBlock'),
        tp('Oficina 3: se travar e desafios', '<p>Abra o item do problema que apareceu ou de um desafio opcional:</p>'),
        acc([
            ('Se travar: a IA prometeu uma tarefa "à prova de IA"', problema('Apague a promessa e escreva o parágrafo de limite.')),
            ('Se travar: o redesenho só acrescentou regras', problema('É mudança discursiva; troque por algo que muda o que se entrega.')),
            ('Se travar: o assistente fez a resenha inteira no passo 1', problema('É o esperado: é assim que você mede a vulnerabilidade. Não use o texto para nada.')),
            ('Opcional: nível 1 e nível 3', desafio('Faça uma versão nível 1 (ambiente seguro) e uma nível 3 da mesma atividade.', 'os critérios de avaliação mudaram de uma para outra.')),
            ('Opcional: teste o modo de estudo', desafio('No ChatGPT, digite <strong>@study</strong> no início da mensagem e selecione <strong>Study</strong> (ou <strong>+ &gt; Study</strong>); faça a pergunta da resenha.', 'você anotou se ele deu a resposta pronta ou fez perguntas (a OpenAI avisa que às vezes "gives a direct answer").')),
            ('Opcional: uma atividade sua', desafio('Redesenhe uma atividade sua com o mesmo roteiro.', 'passa no teste estrutural.')),
        ]),
    ]),
    ('h05_l1_o2', 1, 11, [
        tp('Gabarito da Oficina 2', '<p>Compare o seu modelo e os dois casos com o gabarito. Abra cada item:</p>'),
        acc([
            ('1. Campos que o modelo da turma precisa ter', '<p>Comparando UFMG, UnB, Unesp e Elsevier (e a exigência do CNPq de informar "a ferramenta utilizada e a finalidade", Portaria 2.664/2026, art. 9º, I, c), todos são obrigatórios no modelo da turma:</p><p></p><p><strong>Opção "não usei IA"</strong> (formulários da UFC e da USP FFCLRP): sem ela, quem não usou fica sem o que declarar. <strong>Ferramenta</strong> (e versão, se souber): todos. <strong>Data ou período:</strong> UnB. <strong>Finalidade</strong> (lista de opções + "outro"): todos. <strong>Como foi usada / prompts principais</strong>, de forma curta: UFMG ("se possível"), Unesp. <strong>O que foi conferido e como:</strong> Elsevier ("reviewed and edited"). <strong>Responsabilidade autoral:</strong> todos.</p><p></p><p>Cenário A (9º ano): linguagem simples e opção "usamos IA só na aula, com a professora". O estudante não declara uso em casa porque, pela diretriz, ele não existe (art. 23).</p>'),
            ('2. Caso 1: Estudante C', '<p>Marca "Não usei ferramentas de IA neste trabalho" e assina. Nenhum outro campo é preenchido.</p><p></p><p><strong>Critério:</strong> a opção existe e basta sozinha.</p>'),
            ('3. Caso 2: Estudante D', '<p>Exemplo de resposta aceitável: "Declaro que utilizei a ferramenta Gemini (versão gratuita), em 10/03/2026, com a finalidade de revisão linguística do resumo. Colei apenas o resumo e pedi correções gramaticais. Conferi as nove sugestões no dicionário e aceitei quatro. O conteúdo, as análises e as conclusões são de minha responsabilidade autoral."</p><p></p><p><strong>Critério:</strong> ferramenta, data, finalidade, como usou, o que conferiu e responsabilidade, sem campo em branco.</p>'),
            ('4. Referência APA (formato 2025)', '<p>Google. (2026, March 10). <em>Revisão gramatical do resumo</em> [Generative AI chat]. Gemini. https://gemini.google.com/share/exemplo-ficticio</p><p></p><p>Citação no texto: (Google, 2026).</p><p></p><p>Aceita-se o mês em português ("2026, 10 de março") se a instituição adotar a APA traduzida; confira o padrão local. O ponto essencial é citar o chat específico, com o link, e não só a ferramenta.</p>'),
            ('5. Citação no texto adaptando a ABNT (modelo Unesp)', '<p>De acordo com a ferramenta Gemini (versão gratuita, acesso em 10 mar. 2026, https://gemini.google.com), "[trecho gerado]" (prompt: "Corrija a gramática deste resumo sem mudar o sentido").</p><p></p><p>Atenção: a pesquisa não encontrou norma ABNT específica para IA (informação de imprensa, a conferir). Use o modelo que a sua instituição adotar; o da Unesp é um exemplo publicado.</p>'),
            ('6. Erros comuns', '<p>Declarar só "usei IA", sem finalidade.</p><p></p><p>Pôr a IA como autora ou coautora: o CNPq veda apresentar conteúdo de IA como autoria humana e mantém o autor integralmente responsável (art. 9º, I, d e f); a Resolução diz que a IA não é autora nem responsável (art. 28, parágrafo único).</p><p></p><p>Citar o conteúdo da IA como fonte principal de um fato: o ICMJE diz que isso "is not acceptable"; o fato se confere e se cita na fonte original.</p>'),
        ]),
        tp('Oficina 2: se travar e desafios', '<p>Abra o item do problema que apareceu ou de um desafio opcional:</p>'),
        acc([
            ('Se travar: o modelo ficou longo demais para o 9º ano', problema('Deixe só "não usei", "usamos na aula" e uma linha de responsabilidade.')),
            ('Se travar: na APA, você citou só "ChatGPT (versão)"', problema('Esse é o formato antigo; o de 2025 cita o chat, com título, data e link.')),
            ('Se travar: a IA apareceu como coautora', problema('Retire: a IA não é autora (Resolução, art. 28, parágrafo único).')),
            ('Opcional: o modelo como formulário', desafio('Transforme o modelo num formulário no ambiente virtual da sua instituição ou no Formulários Google.', 'uma resposta fictícia de teste registrada.')),
            ('Opcional: compare com a UFC', desafio('Compare o seu modelo com o formulário da UFC (Anexo I da Portaria nº 39/2025).', 'lista do que você acrescentou ou decidiu não acrescentar.')),
            ('Opcional: a versão em inglês', desafio('Escreva a versão em inglês a partir do modelo da Elsevier.', 'ferramenta, finalidade, revisão e responsabilidade presentes.')),
        ]),
    ]),
    # licao 0 (Preparação + Oficina 1), de baixo para cima
    ('h06_l0_desafios', 0, 16, [
        tp('Quer ir além? (opcional)', '<p>Três desafios, cada um com a sua validação:</p>'),
        acc([
            ('Uma versão para o mural', desafio('Peça uma versão para o mural da sala, em cinco frases.', 'os níveis continuam iguais aos da diretriz.')),
            ('Cenário B com as modalidades', desafio('Cenário B: reescreva usando as três modalidades da instituição (proibição, permissão com citação, caso a caso) em vez da AIAS.', 'cada atividade tem exatamente uma modalidade.')),
            ('Revisão para outra idade', desafio('Rode o prompt de revisão para outra idade (ex.: 17 anos).', 'você anotou pelo menos uma frase que mudou.')),
        ]),
    ]),
    ('h07_l0_checklist', 0, 15, [html('ho-o1-checklist.html', trava=True), cont('completeBlock')]),
    ('h08_l0_materiais', 0, 3, [
        tp('Antes de arregaçar as mangas', '<p>No Essentials você viu as regras; aqui você escreve os instrumentos. Tudo tem gabarito, e você só avança quando o resultado bate. Os materiais são fictícios: nenhum estudante real entra no curso. Duração: 87 minutos.</p><p>O que você precisa ter aberto agora:</p>'),
        lista([
            'Um assistente de IA gratuito: ChatGPT, Gemini ou Claude (o Claude exige 18 anos).',
            'O Documentos Google, com a sua conta Google gratuita.',
            'O PDF da Resolução CNE/CP nº 1/2026.',
            'Os quatro textos de prática logo abaixo (copie cada um para um arquivo ou deixe esta página aberta).',
        ]),
        html('ho-materiais.html'),
        tp('O mapa da mão na massa', '<p><strong>Preparação</strong> (7 min): montar o documento de trabalho e escolher o cenário.<br><strong>Oficina 1</strong> (16 min): "Pode usar IA, professora?" sem resposta escrita.<br><strong>Oficina 2</strong> (16 min): ninguém declara nada, nem quem não usou.<br><strong>Oficina 3</strong> (16 min): uma tarefa que qualquer chatbot resolve em segundos.<br><strong>Oficina 4</strong> (16 min): um colega quer dar zero com base num detector.<br><strong>Projeto Final</strong> (16 min): o kit de integridade da sua disciplina, pronto para comunicar.</p><p>As duas primeiras oficinas dizem o que vale e pedem transparência; as duas seguintes cuidam da avaliação e da suspeita; o Projeto Final junta tudo na sua disciplina.</p>'),
    ]),
]


def gravar(roteiros, pasta):
    pasta.mkdir(parents=True, exist_ok=True)
    for f in pasta.glob('*.json'):
        f.unlink()
    for nome, licao, posicao, blocos in roteiros:
        texto = json.dumps({'licao': licao, 'posicao': posicao, 'blocos': blocos}, ensure_ascii=False, indent=1)
        texto = texto.replace('<code>', '<strong>').replace('</code>', '</strong>')  # o validar.py nao aceita <code>
        (pasta / f'{nome}.json').write_text(texto, encoding='utf-8')
    print(pasta.parent.parent.name, len(roteiros), 'roteiros,', sum(len(r[3]) for r in roteiros), 'blocos')


if __name__ == '__main__':
    P = (AQUI / 'prefixo.txt').read_text(encoding='utf-8').strip()
    gravar(E, AQUI / 'essentials' / f'{P}-essentials-blocos' / 'trabalho' / 'roteiros')
    gravar(H, AQUI / 'hands-on' / f'{P}-hands-on-blocos' / 'trabalho' / 'roteiros')
