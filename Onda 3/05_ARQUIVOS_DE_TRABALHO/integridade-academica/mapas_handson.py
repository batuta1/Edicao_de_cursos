"""Mapas de texto (fase A) de Integridade Acadêmica e Uso Responsável de IA - Hands On.
Fonte: roteiro-articulate-hands-on.md e materiais/ (Ementa Completa/integridade-academica-e-uso-responsavel-essentials/).
Mapeamento: L1 = Preparação + Oficina 1; L2 = Oficinas 2 e 3; L3 = Oficina 4 (+ Projeto Final e Parte dos Dez na fase B).
Gera hands-on/revisao_textos/LNN.json. Uso: python -I mapas_handson.py
"""
import json, pathlib

AQUI = pathlib.Path(__file__).resolve().parent
OBJ = '<p>Ao final desta lição, você será capaz de:</p>'


def p(*partes):
    return ''.join(f'<p>{x}</p>' for x in partes)


def d(*partes):
    return '<p></p>'.join(f'<p>{x}</p>' for x in partes)


def objetivos(lista, bloco=2):
    return {f'items.{bloco}.items.{i}.paragraph': f'<p>{t}</p>' for i, t in enumerate(lista)}


def prompt_inline(texto):
    return '"""<br>' + texto + '<br>"""'


P_DIRETRIZ = ('Você é um assessor pedagógico. Escreva uma diretriz de uso de IA de no máximo uma página para [disciplina], [turma], [educação básica/superior]. '
              'Use os cinco níveis da AI Assessment Scale (1 sem IA; 2 IA para planejar, sem texto de IA na entrega; 3 IA para ajudar a executar, com avaliação crítica do aluno; 4 IA plena; 5 exploração com IA). '
              'Para estas atividades: [atividade 1 – nível], [atividade 2 – nível], [atividade 3 – nível], diga o que é permitido, o que é proibido e o que o aluno deve declarar. '
              'Inclua: como declarar; dados que nunca vão para a IA; o que acontece em caso de dúvida (conversa com o professor); aviso de que detectores de IA não serão usados como prova; canal para perguntas; data e versão. '
              'Linguagem simples, frases curtas, segunda pessoa. [Só no cenário A: deixe claro que em casa não se usa IA e que em sala ela só é usada com a professora.]')
P_REVISAO = 'Leia a diretriz abaixo como se você fosse um aluno de [idade] anos. Liste: (a) frases ambíguas; (b) situações em que você não saberia se pode usar IA; (c) termos que não entendeu. Depois reescreva só os trechos problemáticos.'
P_DIAGNOSTICO = 'Aqui está o enunciado de uma atividade avaliativa: [colar]. (1) Faça a tarefa como um estudante faria usando só você. (2) Indique quais partes você conseguiu fazer bem sem nenhum conhecimento local ou pessoal. (3) Sugira três mudanças no enunciado para que o processo de aprendizagem fique visível (versões, reflexão, apresentação oral, dados locais), sem prometer que a tarefa fica "à prova de IA".'
P_REDESENHO = 'Reescreva este enunciado para o nível [2 ou 3] da AI Assessment Scale. Inclua: objetivo de aprendizagem, o que o aluno pode fazer com IA, o que deve entregar (incluindo pelo menos duas evidências de processo e um momento em sala) e critérios de avaliação em quatro linhas. Retire a ameaça de nota zero.'
P_CONVERSA = 'Sou professor e tenho uma suspeita de uso não autorizado de IA num trabalho. Os indícios são: mudança de estilo, uma referência que não localizei e a declaração de uso ausente. Escreva um roteiro de conversa de 10 minutos, respeitoso e não acusatório, com perguntas sobre o processo de escrita, as fontes e as escolhas do texto, e indique o que eu devo registrar por escrito. Não use resultado de detector como prova.'

M = {}

# ---------------------------------------------------------------- L1 Preparação + Oficina 1
M[1] = {
    'items.0.items.0.heading': 'Oficina 1: "Pode usar IA, professora?"',
    'items.0.items.0.paragraph': p(
        'No Essentials você viu as regras; aqui você escreve os instrumentos. Tudo tem gabarito, e você só avança quando o resultado bate. Os materiais são fictícios: nenhum estudante real entra no curso.',
        '"Pode usar IA, professora?" Sem resposta escrita, cada aluno decide sozinho, e você só descobre na correção. Uma diretriz de uma página, com um nível de uso para cada atividade, resolve a dúvida antes que ela vire problema.'),
    'items.1.items.0.paragraph': OBJ,
    **objetivos([
        'Preparar o documento kit-integridade e escolher o cenário de turma.',
        'Atribuir um nível da AI Assessment Scale a cada atividade do cenário.',
        'Escrever, com apoio de IA, a diretriz de uso de uma página.',
        'Revisar a diretriz pelo olhar do aluno e conferi-la pelo checklist.',
    ]),
    'items.3.items.0.heading': 'Conceitos que você vai usar',
    'items.3.items.0.paragraph': '<p>Vire cada cartão:</p>',
    'items.4.items.4.back.description': '<p>Nome, matrícula, nota, foto, laudo ou trabalho de estudante: nunca entram em chatbot nem em detector.</p>',
    'items.5.items.0.paragraph': '<p>Os cinco níveis que você vai atribuir às atividades do seu cenário. Abra cada item:</p>',
    'items.6.items.1.description': '<p>A IA pode ser usada só para planejar e organizar ideias; nenhum texto de IA na entrega. O estudante declara o uso.</p>',
    'items.6.items.2.description': '<p>A IA ajuda a executar a tarefa, e o estudante avalia criticamente o que aceitou. O uso é declarado.</p>',
    'items.6.items.3.description': '<p>A IA é usada em todas as etapas; a avaliação recai sobre o julgamento do estudante a respeito do que a IA produziu.</p>',
    'items.6.items.4.description': '<p>A atividade cria um uso novo de IA, por exemplo para simular um fenômeno. O uso é declarado.</p>',
    'items.7.items.0.heading': 'Qual é o nível? Atividades dos dois cenários',
    'items.7.items.0.paragraph': '<p>Arraste cada atividade dos cenários fictícios para o nível da AI Assessment Scale. Os cenários completos estão nos textos de prática, no início da lição.</p>',
    'items.8.items.0.title': 'B1: prova individual em sala, sem consulta',
    'items.8.items.1.title': 'A3: preparação do debate, com IA projetada e conduzida pela professora',
    'items.8.items.2.title': 'Ensaio redigido com apoio de IA e comentário sobre o que foi aceito',
    'items.8.items.3.title': 'B3: onboarding feito com IA e apresentação do que foi aceito e descartado',
    'items.9.items.0.title': 'Preparação e Oficina 1',
    'items.9.items.0.description': '<p>🔑 <strong>Regra de ouro:</strong> só entra na IA o que poderia estar num mural da escola. Nome, nota, foto, laudo ou trabalho de estudante, nunca: nem em chatbot, nem em detector.</p>',
    'items.9.items.1.title': 'Deu certo?',
    'items.9.items.1.description': '<p>🏁 Os níveis batem com o gabarito (ou têm justificativa coerente) e o checklist fecha: dez itens no cenário A, nove no cenário B, tudo em uma página. O gabarito e o checklist estão logo abaixo.</p>',
    'items.9.items.2.title': 'Preparação (7 min)',
    'items.9.items.2.description': '<p>Crie no Documentos Google um documento em branco chamado kit-integridade: ele vai acumular um histórico de versões, usado na Oficina 4. Escolha o cenário A (9º ano, História) ou B (graduação, Gestão de Pessoas) e anote a letra no topo. No assistente, desligue o uso das conversas para treinamento, se a opção existir (ChatGPT na web: <strong>ChatGPT &gt; menu de perfil &gt; Settings &gt; Data controls &gt; Improve the model for everyone</strong>; no Claude e no Gemini, procure nas configurações de privacidade da conta). Abra o PDF da Resolução e busque "Art. 23" com Ctrl + F (ou Cmd + F).</p>',
    'items.9.items.3.title': 'Dê um nível a cada atividade',
    'items.9.items.3.description': '<p>Leia as três atividades do seu cenário, dê um nível da AIAS a cada uma e anote no kit-integridade. Cenário A: releia antes o art. 23. No 9º ano, IA generativa só em atividade mediada; tarefa de casa com IA não pode.</p>',
    'items.9.items.4.title': 'Gere a diretriz',
    'items.9.items.4.description': '<p>Envie ao assistente o prompt abaixo, preenchido com o seu cenário (sem nome de ninguém):</p><p>' + prompt_inline(P_DIRETRIZ) + '</p>',
    'items.9.items.5.title': 'Revise pelo olhar do aluno',
    'items.9.items.5.description': '<p>Peça a revisão:</p><p>' + prompt_inline(P_REVISAO) + '</p>',
    'items.9.items.6.title': 'Finalize no kit-integridade',
    'items.9.items.6.description': '<p>Cole a versão final no kit-integridade e acrescente no rodapé: "Diretriz rascunhada com apoio de [assistente] em [data] e revisada pelo(a) professor(a)." É o que pede o art. 14, § 2º.</p>',
    'items.10.items.0.paragraph': '<p>Exemplos do que cada nível permite e do que o estudante declara:</p>',
    'items.11.items.0.paragraph': '<strong>Sem IA:</strong> nenhuma ferramenta de IA; o estudante faz tudo sozinho e, se o modelo pedir, marca "não usei".',
    'items.11.items.1.paragraph': '<strong>Planejamento assistido por IA:</strong> IA para organizar ideias, nunca para gerar o texto final; o uso é declarado.',
    'items.11.items.2.paragraph': '<strong>Execução assistida por IA:</strong> a IA pode sugerir trechos ou revisar, e o estudante avalia criticamente o que aceitou; o uso é declarado.',
    'items.11.items.3.paragraph': '<strong>IA plena:</strong> IA em todas as etapas; o estudante mostra o que aproveitou e o que descartou, e declara o uso.',
    'items.13.items.0.heading': 'Confira a sua diretriz',
    'items.13.items.0.paragraph': '<p>O gabarito dos dois cenários e o que fazer se travar. Abra cada item:</p>',
    'items.14.items.0.title': 'Gabarito da Oficina 1: cenário A (9º ano)',
    'items.14.items.0.description': d(
        'Regra que vale antes de tudo: nos Anos Finais, IA generativa só em atividade pedagógica mediada por profissional da educação; é vedado o uso "direto, autônomo, individual ou não supervisionado" (art. 23 e parágrafo único). Termos de uso: ChatGPT a partir de 13 anos, com permissão dos responsáveis abaixo de 18; Gemini a partir de 13 em conta pessoal; Claude só a partir de 18.',
        '<strong>A1 Linha do tempo em sala: nível 1.</strong> O objetivo é organizar a cronologia com o livro. <strong>A2 Pesquisa da CLT em casa: nível 1.</strong> É tarefa de casa feita sozinho: o uso autônomo de IA generativa é vedado no 9º ano (art. 23, parágrafo único), e a entrevista com a família já é evidência de processo. <strong>A3 Preparação do debate: nível 2.</strong> A IA entra só na aula de preparação, projetada e conduzida pela professora; os argumentos são checados no livro e defendidos pelos estudantes.',
        'Na diretriz do cenário A aparecem obrigatoriamente: a regra do art. 23 em linguagem simples ("em casa, sem IA"; "em sala, só com a professora"); o comunicado às famílias (art. 13); nenhum pedido para o estudante criar conta.'),
    'items.14.items.1.title': 'Gabarito da Oficina 1: cenário B (graduação)',
    'items.14.items.1.description': d(
        '<strong>B1 Prova em sala: nível 1.</strong> Verifica, em ambiente seguro, os conceitos que a disciplina precisa garantir (a "pista 1" de Sydney). <strong>B2 Estudo de caso: nível 2 ou 3.</strong> Nível 2 se o objetivo é o diagnóstico próprio da dupla; nível 3 se a disciplina quer treinar o uso crítico da IA na redação, com declaração e avaliação do que foi aceito. <strong>B3 Roteiro de onboarding: nível 4.</strong> O uso de IA é parte do objetivo; a apresentação de 5 minutos mostra o julgamento da dupla.',
        'Na diretriz do cenário B aparecem obrigatoriamente: a modalidade exigida pela política da instituição (fictícia) e a declaração de uso quando houver uso. Os níveis seguem a AIAS revisada (Perkins, Roe e Furze, 2024), que é "ponto de partida": outro nível vale se a justificativa for coerente com o objetivo da atividade e com as regras.'),
    'items.14.items.2.title': 'Se travar',
    'items.14.items.2.description': d(
        '<strong>A diretriz saiu vaga ("use com moderação"):</strong> peça "para cada atividade, dê dois exemplos do que pode e dois do que não pode".',
        '<strong>O assistente pôs tarefa de casa com IA no 9º ano:</strong> corrija à mão (art. 23, parágrafo único).',
        '<strong>Ficou com mais de uma página:</strong> peça "reduza para uma página mantendo os oito itens".'),
    'items.15.items.0.paragraph': '<p>💡 A escala é ponto de partida, não lei: os próprios autores dizem que ela não é prescritiva. Se o seu nível diferir do gabarito, vale se a justificativa respeitar a idade e o objetivo da atividade.</p>',
    'items.17.items.0.paragraph': '<p>A seguir, as Oficinas 2 e 3: você vai criar o modelo de declaração da turma e redesenhar uma atividade que qualquer chatbot resolve, sempre no kit-integridade.</p>',
}

# ---------------------------------------------------------------- L2 Oficinas 2 e 3
M[2] = {
    'items.0.items.0.heading': 'Oficinas 2 e 3: declarar e redesenhar',
    'items.0.items.0.paragraph': p(
        '<strong>Oficina 2.</strong> A diretriz diz "declare", mas ninguém declara nada se não houver um modelo. E quem não usou IA também precisa de uma linha para dizer isso. Você vai montar o modelo da turma e testá-lo com dois casos.',
        '<strong>Oficina 3.</strong> "Capitu traiu Bentinho?" em duas páginas, feita em casa, entregue por e-mail: qualquer assistente resolve em segundos. Escrever "é proibido usar IA" no enunciado não muda nada. Você vai redesenhar a tarefa para que a aprendizagem fique visível.'),
    **objetivos([
        'Montar o modelo de declaração da turma com sete campos.',
        'Preencher dois casos e citar um chat no formato APA de 2025 e no modelo da Unesp.',
        'Diagnosticar os pontos fracos de uma atividade vulnerável.',
        'Redesenhar a atividade com evidências de processo e um momento em sala.',
    ]),
    'items.3.items.0.heading': 'Os campos da declaração',
    'items.3.items.0.paragraph': '<p>Os campos que se repetem nos modelos publicados. Vire cada cartão:</p>',
    'items.5.items.0.heading': 'Os quatro modelos publicados',
    'items.5.items.0.paragraph': '<p>Transcrições da Parte 1 de modelos-declaracao.md, com a fonte. Abra cada item e anote os campos que se repetem:</p>',
    'items.6.items.0.title': 'UFMG: Guia de Inteligência Artificial (agosto de 2026)',
    'items.6.items.1.title': 'UnB PGLA: Orientações objetivas (maio de 2026)',
    'items.6.items.1.description': '<p>"Declaro que utilizei a ferramenta [nome da ferramenta], em [data/período], com a finalidade de [revisão linguística / organização de ideias / apoio à tradução / elaboração de quadro / planejamento de escrita / outro]. O conteúdo final, as análises, interpretações, decisões metodológicas e conclusões são de minha responsabilidade autoral."</p><p></p><p>O mesmo documento orienta: uso pontual pode ir em nota de rodapé; uso recorrente ou metodologicamente relevante, na introdução ou em seção própria.</p>',
    'items.6.items.2.title': 'Unesp: Guia para utilização de IA na Graduação (2026)',
    'items.6.items.3.title': 'Elsevier: Generative AI policies for journals (dezembro de 2026)',
    'items.7.items.0.title': 'Oficina 2: o modelo de declaração (16 min)',
    'items.7.items.0.description': '<p>Use modelos-declaracao.md (nos textos de prática da lição anterior) e o kit-integridade.</p>',
    'items.7.items.1.title': 'Deu certo?',
    'items.7.items.1.description': '<p>🏁 O modelo tem os sete campos; o Caso 1 se resolve com uma marcação; o Caso 2 não tem campo em branco; a referência cita o chat específico, com "[Generative AI chat]" e o link. O gabarito está logo depois da questão sobre a APA.</p>',
    'items.7.items.2.description': '<p>Leia os quatro modelos da Parte 1 e liste os campos que se repetem.</p>',
    'items.7.items.3.description': '<p>Monte no kit-integridade o modelo da sua turma com sete campos: "não usei"; ferramenta; data; finalidade (lista + "outro"); como usou; o que conferiu; responsabilidade. Cenário A: linguagem simples e a opção "usamos IA só na aula, com a professora".</p>',
    'items.7.items.4.description': '<p>Preencha o Caso 1 (Estudante C, que não usou IA) e o Caso 2 (Estudante D, que usou o Gemini só para revisar a gramática) da Parte 3.</p>',
    'items.7.items.5.description': '<p>Com os dados da Parte 2, escreva a referência no formato APA de 2025 e a citação adaptada da ABNT no modelo da Unesp. ⚠️ Não há norma ABNT específica para citar IA (informação de imprensa, ainda a conferir): use o modelo da sua instituição; o da Unesp é um exemplo publicado.</p>',
    'items.8.items.0.heading': 'Correta ou incompleta?',
    'items.8.items.0.paragraph': '<p>Arraste cada declaração para a categoria. Uma declaração correta não deixa campo em branco; o "não usei" basta sozinho.</p>',
    'items.9.items.1.title': 'Usei o Gemini em 10/03/2026 para revisão linguística; conferi; o texto é meu.',
    'items.9.items.3.title': 'Declaro que usei o ChatGPT, mas não lembro a data nem a finalidade.',
    'items.9.piles.1.title': 'Incompleta',
    'items.11.items.0.heading': 'Oficina 3: uma tarefa que qualquer chatbot resolve',
    'items.11.items.0.paragraph': '<p>Abra atividade-vulneravel.md nos textos de prática. O enunciado foi escrito de propósito com os pontos fracos mais comuns: não o corrija ainda. Primeiro vem o diagnóstico.</p>',
    'items.12.items.0.heading': 'Gabarito do diagnóstico: seis pontos fracos',
    'items.12.items.0.paragraph': '<p>Depois do passo 1 da oficina, logo abaixo, compare o que a IA fez sozinha com os seis pontos fracos. Abra cada item:</p>',
    'items.13.items.0.description': '<p>A pergunta "Capitu traiu?" tem respostas prontas em toda parte; um assistente escreve a resenha sem ler o livro.</p>',
    'items.13.items.1.description': '<p>Nada do percurso (leitura, notas, rascunhos) é pedido.</p>',
    'items.13.items.2.description': '<p>Nada é verificado em ambiente seguro.</p>',
    'items.13.items.3.description': '<p>A tarefa não usa a discussão da turma nem a experiência do estudante.</p>',
    'items.13.items.4.description': '<p>"É proibido usar IA" é mudança discursiva (depende da obediência), não estrutural.</p>',
    'items.13.items.5.description': '<p>"Nota zero para trabalho feito com IA" pressupõe uma prova que não existe: detector não basta para sancionar (Resolução CNE/CP 1/2026, art. 41, X).</p>',
    'items.14.items.0.title': 'Oficina 3: redesenhe a atividade (16 min)',
    'items.14.items.0.description': '<p>Use atividade-vulneravel.md, o assistente gratuito (cole só o enunciado, nada de trabalho de aluno) e o kit-integridade.</p>',
    'items.14.items.1.title': 'Deu certo?',
    'items.14.items.1.description': '<p>🏁 O novo enunciado tem nível, duas evidências de processo, um momento em sala, nenhuma ameaça de zero e passa no teste estrutural. 📌 Se o redesenho pede o histórico de versões, diga no enunciado que o arquivo deve ser compartilhado com você como editor: sem essa permissão, o histórico não aparece.</p>',
    'items.14.items.2.title': 'Diagnóstico com IA',
    'items.14.items.2.description': '<p>Envie ao assistente o diagnóstico, colando só o enunciado:</p><p>' + prompt_inline(P_DIAGNOSTICO) + '</p>',
    'items.14.items.3.title': 'Anote a vulnerabilidade',
    'items.14.items.3.description': '<p>Anote no kit-integridade o que a IA fez bem sozinha: essa é a vulnerabilidade. Se ela fez a resenha inteira, é o esperado: não use o texto para nada.</p>',
    'items.14.items.4.title': 'Peça o redesenho',
    'items.14.items.4.description': '<p>' + prompt_inline(P_REDESENHO) + '</p>',
    'items.14.items.5.title': 'Ajuste e faça o teste estrutural',
    'items.14.items.5.description': '<p>Ajuste o resultado à mão e responda: mudou o que o estudante entrega? Mudou como a aprendizagem é verificada? A regra depende só de o estudante obedecer? Se a terceira resposta for "sim", o redesenho ainda é só discursivo.</p>',
    'items.14.items.6.description': '<p>Escreva o parágrafo de limite: por que a tarefa não é à prova de IA, mas ficou verificável. Há um exemplo no destaque mais abaixo.</p>',
    'items.15.items.0.heading': 'Gabarito do redesenho',
    'items.15.items.0.paragraph': '<p>A atividade original, um redesenho de exemplo e as alternativas de nível. Abra cada aba:</p>',
    'items.16.items.0.description': d(
        '"Leia Dom Casmurro, de Machado de Assis, e escreva em casa uma resenha crítica de duas páginas respondendo à pergunta: Capitu traiu Bentinho? Use argumentos do livro. Entregue o arquivo por e-mail até o dia 20. [...] Atenção: é proibido usar inteligência artificial. Trabalhos feitos com IA receberão nota zero."',
        'Só o produto é avaliado, a tarefa é feita inteira em casa e nada é verificado em sala: qualquer assistente produz o trabalho sem que se possa verificar a leitura.'),
    'items.16.items.1.title': 'Redesenho de exemplo (nível 2)',
    'items.16.items.1.description': d(
        '<strong>Etapa 1, em sala (aula 1):</strong> cada estudante anota à mão três passagens do livro que sustentam ou derrubam a versão de Bento, com o número do capítulo.',
        '<strong>Etapa 2, em casa:</strong> a resenha é escrita no Documentos Google, num arquivo compartilhado com a professora como editora. IA só para planejar: organizar o roteiro e buscar contra-argumentos. O texto é do estudante, com a declaração de uso (ou "não usei") e um parágrafo sobre o que aceitou e o que descartou da IA.',
        '<strong>Etapa 3, em sala (aula 3):</strong> apresentação oral de 3 minutos, defendendo uma das passagens da etapa 1 e respondendo a uma pergunta da turma. Critérios: uso das passagens anotadas; argumentação; coerência entre resenha e apresentação; declaração e reflexão sobre o uso de IA; norma culta.'),
    'items.16.items.2.title': 'Alternativas: nível 1 e nível 3',
    'items.16.items.2.description': d(
        'No nível 1, a resenha é escrita inteira em sala, em ambiente seguro, sem acesso a IA. No nível 3, a IA pode ajudar a redigir, e o estudante avalia criticamente o que aceitou, com declaração e evidências de processo.',
        'Os critérios de avaliação mudam de uma versão para outra. Outros redesenhos também valem, desde que mudem o que se entrega e como se verifica.'),
    'items.18.items.0.paragraph': '<p><strong>Parágrafo de limite (exemplo):</strong> "Esta atividade não é à prova de IA: um estudante determinado ainda pode usar IA além do combinado. O redesenho torna a aprendizagem verificável em sala e dá motivos para usar a IA do jeito combinado. Nenhum histórico de versões ou detector prova sozinho o uso indevido."</p>',
    'items.20.items.0.paragraph': '<p>A seguir, a Oficina 4, em que um colega quer dar zero com base num detector, e o Projeto Final, que junta tudo no kit da sua disciplina.</p>',
}

# ---------------------------------------------------------------- L3 Oficina 4
M[3] = {
    'items.0.items.0.heading': 'Oficina 4: um colega quer dar zero com base num detector',
    'items.0.items.0.paragraph': p(
        'Um colega já colou o trabalho num detector, já perguntou ao ChatGPT se foi ele que escreveu e já propôs nota zero. Agora o caso está com você. Abra caso-suspeita-ficticio.md nos textos de prática: as condutas erradas são propositais.',
        'Antes, três casos reais mostram como isso costuma terminar. No caso Newby v. Adelphi (Nova York, 2026), a Justiça anulou a punição baseada em detector e mandou apagar o registro. Na Australian Catholic University, quase 6.000 casos de suposta má conduta em 2024, cerca de 90% ligados a IA, levaram ao abandono da ferramenta. E no teste do Aos Fatos (Brasil, 2023), o ChatGPT disse ter escrito um trecho de Hobsbawm: chatbot não é detector.'),
    'items.1.items.0.paragraph': OBJ,
    **objetivos([
        'Apontar as condutas erradas do caso, com o fundamento de cada uma.',
        'Separar os indícios do que conta a favor da dupla.',
        'Gerar um roteiro de conversa respeitoso e não acusatório.',
        'Preencher o registro de apuração sem detector como fundamento.',
        'Montar e conferir o kit de integridade da sua disciplina.',
    ]),
    'items.3.items.0.heading': 'Indício, evidência de processo e decisão',
    'items.3.items.0.paragraph': '<p>Vire cada cartão:</p>',
    'items.4.items.0.back.description': '<span>Um sinal que motiva uma conversa, mas não comprova nada sozinho.</span>',
    'items.4.items.1.front.description': '<strong>Evidência de processo</strong>',
    'items.4.items.1.back.description': '<span>Histórico de versões, anotações, a fonte da referência, a explicação oral de um trecho: mostram como o trabalho foi feito. Pede-se processo, não prova de inocência.</span>',
    'items.4.items.2.front.description': '<strong>Como se decide</strong>',
    'items.4.items.2.back.description': '<span>Pelo conjunto das evidências, nunca por um percentual de detector (Resolução, art. 41, X).</span>',
    'items.4.items.3.back.description': '<span>Evita decisões precipitadas e respeita o devido processo, o contraditório e a ampla defesa.</span>',
    'items.4.items.4.back.description': '<span>Mudança de estilo, referência não localizada, declaração ausente. Já o uso correto dos dados da aula conta a favor da dupla.</span>',
    'items.5.items.0.heading': 'As três condutas erradas do colega',
    'items.5.items.0.paragraph': '<p>Cada conduta e o seu fundamento. Abra cada item:</p>',
    'items.6.items.0.title': 'Colar o trabalho num detector gratuito',
    'items.6.items.0.description': d(
        'Inserir produção alheia em plataforma externa é vedado (Resolução CNE/CP 1/2026, Anexo I, verbete 87).',
        'E o detector é aplicação de alto risco, só admitida como elemento auxiliar (art. 40, § 1º, IX).'),
    'items.6.items.1.title': 'Perguntar ao ChatGPT se ele escreveu',
    'items.6.items.1.description': d(
        'Não tem validade: no teste do Aos Fatos (2023), o ChatGPT disse ter escrito um trecho de "Era dos Extremos", de Hobsbawm.',
        'E é, de novo, produção alheia em plataforma externa (verbete 87).'),
    'items.6.items.2.title': 'Propor nota zero com base nos 92%',
    'items.6.items.2.description': d(
        'É sanção fundada exclusivamente em detector, vedada pelo art. 41, X, com aplicação imediata (art. 46).',
        'Nenhum percentual entra no registro como fundamento.'),
    'items.7.items.0.title': 'Oficina 4: os seis passos no caso da dupla E e F',
    'items.7.items.0.description': '<p>Siga os seis passos com os fatos de caso-suspeita-ficticio.md. ⚠️ Nada de "só conferir" num detector: colar o trabalho de alguém numa ferramenta externa é inserir produção alheia em plataforma externa, vedado pelo verbete 87 do Anexo I da Resolução.</p>',
    'items.7.items.1.title': 'Deu certo?',
    'items.7.items.1.description': '<p>🏁 As três condutas apontadas com fundamento (verbete 87; teste do Aos Fatos; art. 41, X), os seis passos na ordem e nenhum percentual de detector como fundamento. Fundamentos: Resolução, art. 40, § 1º, IX, e art. 41, X; Andifes ("notificação, oportunidade de resposta, revisão colegiada e orientações formativas"); UnB PGLA ("devido processo legal, o contraditório e a ampla defesa").</p>',
    'items.7.items.2.title': '1. Registrar o que motivou a suspeita',
    'items.7.items.2.description': '<p>Só fatos: estilo diferente das atividades anteriores (nota 1), referência "SILVA, 2021" não localizada (nota 2) e declaração ausente. Sem percentual.</p>',
    'items.7.items.3.title': '2. Conversar sobre o processo',
    'items.7.items.3.description': '<p>Chame a dupla para uma conversa sobre o processo, não para uma acusação: como dividiram o trabalho, de onde veio a referência, como chegaram ao plano de ação.</p>',
    'items.7.items.4.title': '3. Pedir evidências de processo',
    'items.7.items.4.description': '<p>Sem exigir "prova de inocência": peça o histórico de versões do arquivo, as anotações e a fonte da referência, e ofereça explicar oralmente um trecho do diagnóstico.</p>',
    'items.7.items.5.title': '4. Decidir pelo conjunto',
    'items.7.items.5.description': '<p>(a) A dupla explica e mostra a fonte: caso encerrado, com orientação sobre a declaração. (b) A dupla admite que usou IA para redigir, além do nível 2: aplica-se o que a política prevê, com caráter formativo se a regra não estava clara. (c) Não há como esclarecer: o caso segue para a instância prevista na instituição.</p>',
    'items.7.items.6.title': '5 e 6. Registrar a decisão e informar o recurso',
    'items.7.items.6.description': '<p>Registre a decisão e os fundamentos, sem citar o detector como fundamento. Informe o direito de recurso e o canal.</p>',
    'items.8.items.0.heading': 'O roteiro de conversa e o registro',
    'items.8.items.0.paragraph': '<p>O prompt do roteiro, as perguntas-chave e o registro de apuração preenchido. Abra cada aba:</p>',
    'items.9.items.0.title': 'Prompt do roteiro de conversa',
    'items.9.items.0.description': '<p>Use o assistente só para o roteiro, sem colar o trabalho:</p><p>' + prompt_inline(P_CONVERSA) + '</p>',
    'items.9.items.1.description': d(
        'Como vocês dividiram o trabalho? De onde veio a referência "SILVA, 2021"? Como chegaram ao plano de ação a partir dos números da padaria?',
        'Se o roteiro sair acusatório ("confesse"), peça: "troque por perguntas sobre como vocês fizeram".'),
    'items.9.items.2.title': 'Registro de apuração (gabarito)',
    'items.9.items.2.description': d(
        '<strong>Atividade e nível:</strong> B2, estudo de caso; nível 2. <strong>O que motivou a suspeita:</strong> estilo diferente das atividades anteriores; referência "SILVA, 2021" não localizada; declaração ausente. <strong>Evidências pedidas:</strong> histórico de versões; fonte da referência; explicação oral de um trecho.',
        '<strong>Resposta da dupla:</strong> [registrar o que disseram e mostraram]. <strong>Decisão:</strong> (a), (b) ou (c) do passo 4, com o fundamento. <strong>O que não foi usado como fundamento:</strong> resultado de detector; resposta do ChatGPT. <strong>Direito de recurso:</strong> informado em [data], canal [qual].'),
    'items.10.items.0.heading': 'Indício, evidência ou nada?',
    'items.10.items.0.paragraph': '<p>Arraste cada elemento do caso para a categoria.</p><p>Lembre: a falta de declaração é descumprimento da diretriz por si só, e a explicação oral de um trecho é evidência de processo, como o histórico de versões.</p>',
    'items.11.items.1.title': 'Percentual de 92% num detector gratuito',
    'items.11.items.2.title': 'Referência "SILVA, 2021" não localizada em nenhuma base',
    'items.11.items.3.title': 'Resultado de um segundo detector que confirma os 92%',
    'items.11.items.4.title': 'Resposta do ChatGPT: "este texto parece ter sido gerado por mim"',
    'items.11.piles.1.title': 'Evidência de processo',
    'items.12.items.0.title': 'Um detector de IA marca 90% num trabalho, e não há outros indícios. O que fazer?',
    'items.13.items.0.paragraph': '<p>⚠️ Comunique sem acusar: nenhuma palavra como "fraude", "cola" ou "plágio" antes da apuração. Garanta o direito de resposta e informe o canal de recurso.</p>',
    'items.15.items.0.paragraph': '<p>Comunique o kit no início do próximo bimestre ou semestre e anote as dúvidas da turma: elas mostram o que a diretriz ainda não diz. Para continuar, monte um banco com uma atividade em cada nível da AIAS. Na trilha de Fundamentos de IA para educadores, o próximo curso trata dos dados de estudantes e da política de uso de IA da rede.</p>',
}


if __name__ == '__main__':
    pasta = AQUI / 'hands-on' / 'revisao_textos'
    pasta.mkdir(parents=True, exist_ok=True)
    total = 0
    curso = json.loads((AQUI / 'hands-on' / 'cursoIntegridadeHandsOn.json').read_text(encoding='utf-8'))
    licoes = sorted(curso['course']['lessons'], key=lambda l: l['position'])
    for n, mapa in M.items():
        for k in list(mapa):
            if '.items.' in k and k.endswith('.title') and k.count('.') == 4 and k.split('.')[0] == 'items':
                no_bloco = licoes[n - 1]['items'][int(k.split('.')[1])]
                if no_bloco.get('type') == 'interactive' and 'piles' in no_bloco:
                    assert len(mapa[k]) <= 80, (n, k, len(mapa[k]))
            no = licoes[n - 1]
            for parte in k.split('.'):
                no = no[int(parte)] if parte.isdigit() else no[parte]
            if no == mapa[k]:
                del mapa[k]
        (pasta / f'L{n:02d}.json').write_text(json.dumps(mapa, ensure_ascii=False, indent=1), encoding='utf-8')
        total += len(mapa)
    print('mapas hands-on:', total, 'campos')
