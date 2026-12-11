"""Gera os roteiros de insercao (fase B) do Educação com IA: Planejamento e Avaliação (Essentials e Hands On).

Fonte do conteudo: roteiro-articulate-essentials.md e roteiro-articulate-hands-on.md
(Pesquisa Conteudo Onda 2/Ementa Completa/educacao-com-ia-planejamento-e-avaliacao-essentials/roteiros/).
Posicoes = indices do curso REVISADO (fase A); dentro de cada licao, de baixo para cima
(os roteiros sao aplicados em ordem alfabetica, cada um sobre o resultado do anterior).
"""
import json
import pathlib

AQUI = pathlib.Path(__file__).resolve().parent
HTML = '@arquivo:../../../../html/'


def tp(heading, paragraph):
    return {'modelo': 'text-text-heading-paragraph.json', 'itens': [{'heading': heading, 'paragraph': paragraph}]}


def par(paragraph):
    return {'modelo': 'text-text-paragraph.json', 'itens': [{'paragraph': paragraph}]}


def impact(paragraph):
    return {'modelo': 'text-impact-b.json', 'itens': [{'paragraph': paragraph}]}


def lista(itens):
    return {'modelo': 'list-list-numbered.json', 'itens': [{'paragraph': x} for x in itens]}


def acc(itens):
    return {'modelo': 'interactive-interactive-accordion.json', 'itens': [{'title': t, 'description': d} for t, d in itens]}


def abas(itens):
    return {'modelo': 'interactive-interactive-tabs.json', 'itens': [{'title': t, 'description': d} for t, d in itens]}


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


def prompt(intro, texto):
    return impact(f'<p><strong>Mão na massa:</strong> {intro}</p><p>"""<br>{texto}<br>"""</p>')


def desafio(acao, validacao):
    return f'<p>{acao}</p><p></p><p><strong>Validação:</strong> {validacao}</p>'


def travou(o_que_fazer):
    return f'<p>{o_que_fazer}</p>'


IR_ALEM = '<p>🚀 Três desafios para quem terminou antes. Nenhum é necessário para seguir; cada um tem a sua validação:</p>'
SE_TRAVAR = '<p>🚑 Os tropeços mais comuns desta oficina e o que fazer em cada um:</p>'

# ====================================================================== ESSENTIALS
E = [
    # licao 7 (Módulo 7)
    ('e01_l7_sintese', 7, 19, [impact('<p><strong>Síntese:</strong> a IA acelera o rascunho; a qualidade e a responsabilidade do material continuam sendo do professor, que confere, corrige e informa.</p>')]),
    ('e02_l7_kit', 7, 7, [html('e7-kit.html', trava=True), cont('completeBlock')]),
    # licao 6 (Módulo 6)
    ('e03_l6_checklist', 6, 6, [html('e6-checklist.html')]),
    # licao 5 (Módulo 5)
    ('e04_l5_prompt', 5, 23, [prompt('peça a rubrica da sua atividade, sem notas:', 'Crie uma rubrica analítica para a atividade abaixo com 3 critérios (compreensão do problema, estratégia, comunicação do raciocínio) e 4 níveis (Ainda não, Em desenvolvimento, Adequado, Avançado). Cada célula descreve um comportamento observável, sem adjetivos vagos como "bom" ou "excelente". Formato tabela. Não atribua notas.<br><br>Atividade: [cole a atividade]')]),
    ('e05_l5_parana', 5, 22, [tp('Um exemplo brasileiro: o Redação Paraná', '<p>O programa Redação Paraná, da rede estadual, usa o Gemini para uma pré-análise de quatro gêneros textuais. Nele, o professor "examina os apontamentos da devolutiva automatizada e conduz as intervenções pedagógicas". É a pré-correção funcionando como a Resolução prevê: a IA aponta, o professor lê e decide.</p>')]),
    # licao 4 (Módulo 4)
    ('e06_l4_pedido', 4, 18, [html('e4-pedido.html')]),
    # licao 3 (Módulo 3)
    ('e07_l3_prompt', 3, 19, [prompt('monte o pedido do seu plano, com a habilidade copiada do PDF:', 'Monte um plano de aula de [duração] para o [ano], [componente], habilidade da BNCC [cole o código e o texto copiados do PDF]. Use o formato [5E ou DUA]. Recursos disponíveis: [liste]. Não invente códigos: use só o que eu colei. No fim, liste em tópicos o que eu preciso conferir antes de usar o plano.')]),
    ('e08_l3_entrada', 3, 14, [
        html('e3-entrada.html'),
        tp('A entrada completa, na rota B', '<p>Este é o prompt-modelo da rota B, com os sete elementos da entrada completa. O plano dos cartões logo abaixo foi gerado a partir dele.</p>'),
        impact('<p>"""<br>Você é coordenador pedagógico do Ensino Fundamental. Monte um plano de aula de 50 minutos para o 5º ano, Matemática, habilidade da BNCC (EF05MA04) Identificar frações equivalentes. Estrutura: objetivo em uma frase, aquecimento (5 min), atividade principal em duplas (25 min), sistematização (10 min), bilhete de saída com 3 questões (10 min). Use materiais simples de sala. Não invente códigos BNCC: use só o que eu colei. No fim, liste o que eu preciso conferir.<br>"""</p>'),
    ]),
    # licao 2 (Módulo 2)
    ('e09_l2_registro', 2, 19, [
        html('e2-registro.html'),
        prompt('se preferir, peça à IA que redija o registro com os seus dados:', 'Escreva um parágrafo curto de "registro de uso de IA" para colocar no fim de um plano de aula, com estes dados: ferramenta [nome], data [data], o que a IA gerou [descreva], o que eu alterei na revisão [descreva], revisado por [cargo]. Use linguagem simples e formal, adequada para a coordenação pedagógica.'),
    ]),
    # licao 1 (Módulo 1)
    ('e10_l1_prompt', 1, 17, [prompt('peça a leitura de um código, com honestidade sobre a incerteza:', 'Explique, para um professor que nunca usou a BNCC, como se lê o código [cole um código] e qual habilidade ele representa. Depois diga: como eu confiro no documento oficial do MEC se esse código existe? Se você não tiver certeza do texto da habilidade, diga isso claramente.')]),
    # licao 0 (Módulo 0)
    ('e11_l0_prompt', 0, 17, [prompt('pergunte à IA o que você pode dizer sobre a turma, sem dar nenhum dado de aluno:', 'Sou professor(a) de [etapa e componente]. Vou usar IA para planejar aulas. Sem pedir nenhum dado de aluno, me diga: (1) quais informações sobre a turma eu posso dar a você com segurança; (2) quais eu nunca devo dar; (3) como descrever uma necessidade de aprendizagem sem citar diagnóstico.')]),
]

# ====================================================================== HANDS ON
TRAVA_O1 = [
    ('A ferramenta citou outro código', travou('Corrija para EF05MA04 e peça de novo, colando o texto da habilidade.')),
    ('Os tempos somam mais de 50', travou('Peça "ajuste para 50 minutos, mantendo o bilhete de saída".')),
    ('Não achei o formato DUA', travou('Peça "reescreva no Desenho Universal para a Aprendizagem: várias formas de apresentar, de participar e de mostrar o que aprendeu".')),
]
O1 = [
    ('Gere na outra rota', desafio('Gere o mesmo plano na outra rota (A se você fez B, e vice-versa).', 'você anota uma diferença no código citado ou nos tempos.')),
    ('Formato Baseado em Investigação', desafio('Peça o formato "Baseado em Investigação".', 'a aula começa por uma pergunta que os alunos tentam responder antes da explicação.')),
    ('Troque a habilidade por EF05MA03', desafio('Troque a habilidade por EF05MA03 e compare os dois planos.', 'o novo plano usa a reta numérica, que está no texto da EF05MA03.')),
]
TRAVA_O2 = [
    ('A versão C virou outra habilidade (ordenar frações)', travou('Peça "desafio da mesma habilidade: equivalência em duas etapas".')),
    ('"Casmurro" virou "teimoso"', travou('Aponte o parágrafo em que o narrador explica o sentido ("homem calado e mettido comsigo") e peça de novo.')),
    ('A ferramenta pediu o nome do aluno', travou('Use "Aluno A" e o perfil, nunca o diagnóstico.')),
]
O2 = [
    ('Versão A em cartão', desafio('Peça a versão A também em formato de cartão com figura descrita.', 'cada instrução cabe numa linha.')),
    ('Nível 9º ano', desafio('Nivele o mesmo capítulo para o 9º ano.', 'o texto fica mais longo que o do 6º ano e mantém os 8 fatos.')),
    ('Perguntas de compreensão', desafio('Peça 3 perguntas de compreensão sobre o texto nivelado.', 'as três podem ser respondidas só com o texto.')),
]
TRAVA_O3 = [
    ('As rodadas discordam muito', travou('Os descritores estão vagos: reescreva as células com comportamentos observáveis e repita as duas rodadas.')),
    ('Um distrator é absurdo', travou('Peça "distrator que um aluno que multiplica só o numerador escolheria".')),
    ('A IA deu nota de 0 a 10', travou('Ignore: a nota é decisão sua (Resolução CNE/CP 1/2026, art. 41, IX).')),
]
O3 = [
    ('Uma quinta resposta', desafio('Escreva uma quinta resposta fictícia, entre B e D, e aplique a rubrica.', 'ela cai entre os níveis de B e D.')),
    ('Devolutiva para o aluno B', desafio('Peça uma devolutiva de duas frases para o aluno B, sem nota.', 'a devolutiva aponta o erro (comparar só os números) e sugere desenhar as pizzas.')),
    ('Bilhete de saída alinhado', desafio('Peça um bilhete de saída de 3 questões alinhado à rubrica.', 'cada questão se liga a um critério.')),
]
TRAVA_O4 = [
    ('A IA disse que EF05MA30 existe', travou('É o erro que você precisa pegar: quem manda é o PDF da BNCC.')),
    ('A IA não viu o estereótipo', travou('Releia a divisão de tarefas por gênero e registre como achado seu.')),
    ('A IA não sentiu falta do registro', travou('Acrescente você: é exigência do art. 14, § 2º da Resolução CNE/CP 1/2026.')),
]
O4 = [
    ('Compare ferramentas', desafio('Rode o mesmo pedido de revisão noutra ferramenta e compare quantos erros cada uma achou.', 'a tabela ganha uma coluna por ferramenta.')),
    ('Revise o seu plano', desafio('Aplique o checklist ao plano que você gerou na Oficina 1.', 'você registra pelo menos um ajuste, ou justifica por que não há.')),
    ('Erros para um colega', desafio('Peça à IA para escrever um plano com três erros escondidos para um colega revisar.', 'você tem o gabarito dos três.')),
]
DEZ = [
    '<p>Comece por um tema que você domina: fica mais fácil achar o erro.</p>',
    '<p>Cole o código e o texto da habilidade; não confie no código que a IA inventa.</p>',
    '<p>Confira os tempos: a soma tem que caber na aula.</p>',
    '<p>Nos três níveis, a habilidade é a mesma; muda o apoio.</p>',
    '<p>Perfil, nunca diagnóstico: "aluno que precisa de instruções curtas".</p>',
    '<p>Rubrica boa descreve o que se vê, não o que se acha.</p>',
    '<p>Teste a rubrica duas vezes antes de usar com a turma.</p>',
    '<p>Pré-correção é rascunho: você lê tudo e decide a nota.</p>',
    '<p>Revise numa conversa nova e depois com o seu checklist.</p>',
    '<p>Informe o uso de IA no material (art. 14, § 2º da Resolução CNE/CP 1/2026).</p>',
]
PASSOS_PF = [
    '<p>Escolha a habilidade no PDF da BNCC e copie o código e o texto.</p>',
    '<p>Gere o plano (Oficina 1) e os três níveis (Oficina 2).</p>',
    '<p>Gere a questão discursiva e a rubrica e teste-a em duas rodadas com três respostas fictícias suas (Oficina 3).</p>',
    '<p>Revise tudo em duas camadas, com a tabela de nove itens (Oficina 4).</p>',
    '<p>Escreva o registro de uso de IA no fim do material, com o modelo logo abaixo.</p>',
]
PASSOS_S5 = [
    '<p>Cole o folheto-maos-original.md numa conversa nova e envie o prompt da aba ao lado.</p>',
    '<p>Confira frase a frase as 8 informações do original: lavar é a medida mais eficaz; água e sabão quando sujas; os seis momentos; 40 a 60 segundos; os lugares a esfregar; enxaguar e secar com papel-toalha; álcool 70% por 20 a 30 segundos, sem sujeira visível; dúvidas com a enfermagem.</p>',
    '<p>Procure informação nova (percentuais como "mata 99,9%", doenças não citadas, marcas, outros tempos) e corte.</p>',
    '<p>Registre a revisão por um profissional de saúde da equipe (função e data).</p>',
]

H = [
    # licao 2 (Oficina 4 + Projeto Final + Parte dos Dez), de baixo para cima
    ('h01_l2_projeto', 2, 18, [
        tp('Se travar', SE_TRAVAR), acc(TRAVA_O4),
        tp('Quer ir além? (opcional)', IR_ALEM), acc(O4), cont(),
        tp('Projeto Final: kit de aula pronto e revisado', '<p>🎯 <strong>A missão:</strong> escolha uma habilidade da BNCC que você vai ensinar de verdade e entregue o kit: plano, três níveis de atividade, questão discursiva com rubrica testada, bilhete de saída, tabela de revisão com os nove itens e registro de uso de IA. Se você trabalha com educação em saúde, siga a rota S5: o folheto em linguagem simples. 22 minutos.</p>'),
        abas([
            ('Rota da aula', '<p>Use a ferramenta da sua rota, o PDF da BNCC e os prompts das Oficinas 1 a 4, nesta ordem: habilidade copiada do PDF; plano e três níveis; questão discursiva e rubrica testada em duas rodadas com três respostas fictícias suas; revisão em duas camadas.</p><p></p><p>Termine com o registro de uso de IA, no modelo logo abaixo.</p>'),
            ('Rota S5 (saúde)', '<p>Cole o folheto-maos-original.md numa conversa nova e envie:</p><p></p><p>"""<br>Reescreva este folheto para pacientes adultos com baixa escolaridade: frases curtas, voz ativa, sem termos técnicos (ou explicados entre parênteses), no máximo 200 palavras, com 3 perguntas de "teste rápido" no final. Não acrescente nenhuma informação clínica que não esteja no texto original.<br>"""</p>'),
        ]),
        tp('Passo a passo da rota da aula', '<p>Cinco passos, um para cada oficina, e o registro no fim:</p>'),
        lista(PASSOS_PF),
        impact('<p><strong>Mão na massa:</strong> cole este modelo no fim do material e preencha:</p><p>"""<br>Registro de uso de IA<br>- Ferramenta:<br>- Data:<br>- O que foi gerado:<br>- O que foi alterado na revisão:<br>- Revisado por (cargo):<br>"""</p>'),
        tp('Passo a passo da rota S5 (saúde)', '<p>Depois de enviar o prompt da aba "Rota S5", confira a versão simplificada:</p>'),
        lista(PASSOS_S5),
        html('h5-projeto.html', trava=True), cont('completeBlock'),
        tp('A Parte dos Dez: hábitos de quem planeja com IA', '<p>Dez hábitos para levar para a sua rotina:</p>'),
        lista(DEZ),
    ]),
    ('h02_l2_gabarito', 2, 14, [html('h4-erros.html')]),
    ('h03_l2_prompt', 2, 10, [prompt('numa conversa nova, cole o plano-com-erros.md e envie:', 'Revise este plano como um avaliador rigoroso. Aponte: (1) fatos ou contas errados; (2) se as atividades realmente trabalham a habilidade indicada; (3) se o vocabulário serve para 10 anos; (4) estereótipos ou exemplos que excluem alunos; (5) tempo irrealista; (6) se o código da BNCC existe; (7) se a rubrica tem descritores observáveis; (8) dados pessoais; (9) se o uso de IA está informado. Para cada problema, cite o trecho.')]),
    # licao 1 (Oficina 3)
    ('h04_l1_trava', 1, 22, [tp('Se travar', SE_TRAVAR), acc(TRAVA_O3), tp('Quer ir além? (opcional)', IR_ALEM), acc(O3)]),
    ('h05_l1_gabarito', 1, 18, [html('h3-rubrica.html')]),
    ('h06_l1_prompt', 1, 14, [prompt('peça a rubrica da questão da pizza:', 'Crie uma rubrica analítica para a questão discursiva abaixo com 3 critérios (compreensão do problema, estratégia, comunicação do raciocínio) e 4 níveis (Ainda não, Em desenvolvimento, Adequado, Avançado). Cada célula descreve um comportamento observável, sem adjetivos vagos como "bom" ou "excelente". Formato tabela. Não atribua notas.')]),
    # licao 0 (Preparação + Oficinas 1 e 2)
    ('h07_l0_trava_o2', 0, 20, [tp('Se travar', SE_TRAVAR), acc(TRAVA_O2), tp('Quer ir além? (opcional)', IR_ALEM), acc(O2)]),
    ('h08_l0_fatos', 0, 18, [html('h2-fatos.html')]),
    ('h09_l0_prompts_o2', 0, 16, [
        prompt('cole o plano da Oficina 1 numa conversa e envie:', 'Com base no plano acima, crie 3 versões da atividade principal: (A) com apoio — enunciados curtos, exemplo resolvido, números menores; (B) padrão; (C) desafio — problema com duas etapas. Mesma habilidade nas três. Para a versão A, use frases de até 12 palavras e uma instrução por linha.'),
        prompt('abra dom-casmurro-cap1.txt, cole o texto numa conversa nova e envie:', 'Reescreva este capítulo para alunos do 6º ano: ortografia atual, frases de até 20 palavras, entre 150 e 250 palavras, mantendo o humor do narrador. Não acrescente fatos. Explique "casmurro" no sentido que o próprio narrador dá.'),
    ]),
    ('h10_l0_trava_o1', 0, 13, [tp('Se travar', SE_TRAVAR), acc(TRAVA_O1), tp('Quer ir além? (opcional)', IR_ALEM), acc(O1)]),
    ('h11_l0_prompt_o1', 0, 12, [
        prompt('rota B: envie este pedido, com a habilidade já colada:', 'Você é coordenador pedagógico do Ensino Fundamental. Monte um plano de aula de 50 minutos para o 5º ano, Matemática, habilidade da BNCC (EF05MA04) Identificar frações equivalentes, no formato 5E (engajar, explorar, explicar, elaborar, avaliar). Use materiais simples de sala e termine com um bilhete de saída de 3 questões. Não invente códigos BNCC: use só o que eu colei. No fim, liste o que eu preciso conferir.'),
        impact('<p>💡 <strong>Dica oficial da Khan Academy:</strong> use um tema que você domina. Frações equivalentes foi escolhido por isso: você vai perceber o erro de conta na hora.</p>'),
    ]),
    ('h12_l0_prep', 0, 8, [
        html('h1-arquivos.html'),
        impact('<p>⚠️ O plano de aula tem nove erros de propósito, inclusive um nome de aluno com diagnóstico, que é fictício. Não corrija agora: ele é a prova da Oficina 4.</p>'),
        tp('O mapa da mão na massa', '<p>As duas primeiras oficinas produzem; as duas seguintes avaliam e revisam; o Projeto Final junta tudo numa aula sua:</p>'),
        lista([
            '<p><strong>Preparação (7 min):</strong> montar a pasta, a conta e a fonte oficial (acima).</p>',
            '<p><strong>Oficina 1 (20 min):</strong> um plano que cita a habilidade certa e cabe na aula (nesta lição).</p>',
            '<p><strong>Oficina 2 (20 min):</strong> a mesma habilidade para a turma inteira, e um texto que o 6º ano consegue ler (nesta lição).</p>',
            '<p><strong>Oficina 3 (22 min):</strong> uma rubrica que dá o mesmo resultado duas vezes (próxima lição).</p>',
            '<p><strong>Oficina 4 (22 min):</strong> nove erros escondidos num plano feito por IA (última lição).</p>',
            '<p><strong>Projeto Final (22 min):</strong> um kit de aula pronto, revisado e registrado (última lição).</p>',
        ]),
        cont(),
    ]),
]


def gravar(roteiros, pasta):
    pasta.mkdir(parents=True, exist_ok=True)
    for nome, licao, posicao, blocos in roteiros:
        (pasta / f'{nome}.json').write_text(json.dumps({'licao': licao, 'posicao': posicao, 'blocos': blocos}, ensure_ascii=False, indent=1), encoding='utf-8')
        print(pasta.parent.parent.name, nome, 'licao', licao, 'pos', posicao, len(blocos), 'blocos')


if __name__ == '__main__':
    gravar(E, AQUI / 'essentials' / 'edu-essentials-blocos' / 'trabalho' / 'roteiros')
    gravar(H, AQUI / 'hands-on' / 'edu-hands-on-blocos' / 'trabalho' / 'roteiros')
