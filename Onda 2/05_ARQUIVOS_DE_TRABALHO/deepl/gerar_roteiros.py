"""Gera os roteiros de insercao (fase B) do DeepL (Essentials e Hands On).

Fonte do conteudo: roteiro-articulate-essentials.md e roteiro-articulate-hands-on.md
(Pesquisa Conteudo Onda 2/Ementa Completa/deepl-essentials/roteiros/).
Posicoes = indices do curso REVISADO (fase A); dentro de cada licao, de baixo para cima
(os roteiros sao aplicados em ordem alfabetica, cada um sobre o resultado do anterior).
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
    return {'modelo': 'list-list-numbered.json', 'itens': [{'paragraph': x} for x in itens]}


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


SE_TRAVAR = '<p>Os tropeços mais comuns desta oficina e o que fazer em cada um:</p>'
IR_ALEM = '<p>Três desafios para quem terminou antes. Nenhum é necessário para seguir; cada um tem a sua validação:</p>'

# ====================================================================== ESSENTIALS
E = [
    # licao 6 (Módulo 6): ficha que trava o Continue, antes do exemplo resolvido
    ('e01_l6_ficha', 6, 8, [html('e7-ficha.html', trava=True), cont('completeBlock')]),
    # licao 5 (Módulo 5): segurar o gabarito do exercício; questão sobre a data americana
    ('e02_l5_gabarito', 5, 14, [impact('<p>✍️ Antes de abrir o gabarito, anote nas suas notas os erros que encontrou e a correção de cada um.</p>'), cont()]),
    ('e03_l5_data', 5, 7, [
        q('Um documento americano traz a data de publicação "11/04/2026". O que deve aparecer na tradução para o público brasileiro?', [
            ('11 de abril de 2026', False, 'Não. Em documento americano, a data é mês/dia/ano: 11/04/2026 é 4 de novembro de 2026. Lida como brasileira, a data fica errada.'),
            ('4 de novembro de 2026', True, 'Correto. Mês/dia/ano: 11 é o mês e 4 é o dia. É um dos erros típicos que a revisão precisa conferir.'),
            ('11/04/2026, sem mudança, porque números não se traduzem', False, 'Não. Mantida assim, a data será lida pelo leitor brasileiro como 11 de abril.'),
            ('Depende do grau de formalidade escolhido', False, 'Não. A formalidade altera o tratamento ("o senhor" ou "você"); a data é conferida na revisão.'),
        ]),
    ]),
    # licao 3 (Módulo 3): o glossário flexiona
    ('e04_l3_plural', 3, 8, [
        q('Com a entrada "marketing authorisation holder → detentor do registro", a tradução trouxe "detentores do registro". O que fazer?', [
            ('Nada: o glossário adapta a gramática, e o plural está correto', True, 'Correto. Segundo a ajuda, as entradas são adaptadas às regras gramaticais do idioma de destino, e não há necessidade de inserir formas no plural.'),
            ('Criar uma segunda entrada, no plural', False, 'Não. Cada entrada deve ser única, e o plural não precisa ser cadastrado.'),
            ('Corrigir para "detentor do registro", no singular', False, 'Não. O original está no plural; o glossário flexionou o termo corretamente.'),
            ('Desligar o glossário e traduzir de novo', False, 'Não. O glossário funcionou: adaptar a gramática é o que o diferencia do "localizar e substituir".'),
        ]),
    ]),
    # licao 1 (Módulo 1): fé pública
    ('e05_l1_fe_publica', 1, 8, [
        q('Um escritório precisa juntar aos autos de um processo a tradução de um contrato em inglês. A tradução feita no DeepL e revisada por um advogado serve?', [
            ('Sim, porque foi revisada por um profissional', False, 'Não. Revisão não dá fé pública: pela Lei 14.195/2021, só a tradução feita por tradutor e intérprete público tem fé pública.'),
            ('Sim, desde que o DeepL usado seja de um plano pago', False, 'Não. O plano muda o tratamento dos dados, não o valor legal da tradução.'),
            ('Não: o documento estrangeiro juntado aos autos exige versão firmada por tradutor juramentado', True, 'Correto. É o que exige o CPC, art. 192, parágrafo único. O DeepL serve para compreender e para rascunhos de trabalho.'),
            ('Não, porque contratos nunca podem ser enviados ao DeepL', False, 'Não. A decisão de envio depende do conteúdo (dados pessoais, sigilo); o problema aqui é a fé pública.'),
        ]),
    ]),
]

# ====================================================================== HANDS ON
O1 = [
    ('Traduza a seção 5', desafio('Traduza a seção 5 e confira "March 4, 2027".', 'a tradução diz 4 de março de 2027.')),
    ('Formal e informal (plano pago ou teste)', desafio('Se você tem plano pago ou está no teste, traduza "Before you start" com tom formal e depois informal.', 'duas versões com tratamentos diferentes anotadas.')),
    ('O app de desktop', desafio('Instale o app de desktop, copie uma frase da CP-07 e aperte Ctrl+C+C (Windows) ou ⌘+C+C (Mac).', 'a janela do DeepL abre com a frase traduzida.')),
]
O2 = [
    ('Com e sem glossário', desafio('Traduza a seção 3 com o glossário em "Nenhum definido" e depois com o glossário.', 'lista das palavras que mudaram.')),
    ('Importe o glossário (Team ou teste)', desafio('Com plano Team ou superior (ou teste), importe as cinco entradas como arquivo "CSV UTF-8 (delimitado por vírgulas)", duas colunas, sem cabeçalho.', 'o glossário importado tem as cinco entradas.')),
    ('Duas entradas a mais', desafio('Escreva duas entradas a mais que a casa precisaria (por exemplo, "data subject" → "titular") e diga qual tiraria para caber no limite de 5.', 'justificativa de uma linha.')),
]
TRAVA_O3 = [
    ('O Write cortou meu texto', '<p>Sem conta, o limite é 1.500 caracteres por vez. Cole uma seção de cada vez.</p>'),
    ('O Write trocou um termo do glossário', '<p>Recuse a alteração: o Write não conhece o glossário.</p>'),
    ('Achei só três erros', '<p>Recomece pelos números e pelas negações, frase a frase, com o dedo na tela se precisar.</p>'),
]
O3 = [
    ('Compare com um assistente de IA', desafio('Peça a um assistente de IA que compare original e tradução e liste os erros.', 'anote quais dos sete ele achou e quais deixou passar.')),
    ('Classifique por gravidade', desafio('Classifique os sete erros por gravidade (muda o sentido / muda a forma).', 'tabela com duas colunas.')),
    ('Um estilo do Write', desafio('Teste um estilo do Write (por exemplo, "simples") na seção 3.', 'anote se o estilo ficou disponível para português (as fontes oficiais divergem).')),
]
TRAVA_O4 = [
    ('Já usei minha tradução de arquivo deste mês', '<p>Traduza pela <strong>Traduzir texto</strong>, seção por seção, ou espere o mês seguinte.</p>'),
    ('A opção de glossário não aparece', '<p>Confira se o glossário é inglês → Português (Brasil), igual à tradução.</p>'),
    ('O site pede login', '<p>A tradução de arquivos exige conta, mesmo no plano gratuito.</p>'),
]
O4 = [
    ('Anonimize o T4', desafio('Anonimize o trecho T4 e escreva a versão que poderia ir ao DeepL.', 'nenhum nome, endereço, CPF ou telefone sobrou.')),
    ('O suplemento do Word', desafio('Com Word 2019 ou posterior (ou Microsoft 365), instale o suplemento em <strong>Word &gt; Arquivo &gt; Obter suplementos</strong>, procure "DeepL" e traduza um parágrafo da CP-07.', 'o painel do DeepL abre e traduz o trecho.')),
    ('Layout depois da tradução', desafio('Compare o tamanho dos títulos e da tabela no original e na tradução.', 'anote uma mudança de layout causada pelo tamanho das palavras, se houver.')),
]
MAPA = [
    '<p><strong>Oficina 1</strong> — Entender a consulta em português do Brasil, não de Portugal (19 min).</p>',
    '<p><strong>Oficina 2</strong> — Obrigar a tradução a usar os termos da casa (19 min).</p>',
    '<p><strong>Oficina 3</strong> — Pegar os erros que a tradução esconde (19 min).</p>',
    '<p><strong>Oficina 4</strong> — Traduzir o documento inteiro sem perder a formatação (19 min).</p>',
    '<p><strong>Projeto Final</strong> — Entregar a versão revisada à diretoria (36 min).</p>',
]
PREP = [
    '<p>Entre na sua conta DeepL pelo botão de login no canto superior direito de <strong>deepl.com</strong>.</p>',
    '<p>Confira seu plano: gratuito, Individual, teste de 30 dias ou outro. Anote.</p>',
    '<p>Baixe o <strong>cp-07-2026-consulta-publica-en.docx</strong> (link na lista acima) e deixe o texto da CP-07 (logo abaixo) à mão para copiar.</p>',
    '<p>No documento de anotações, crie três seções: "pt-BR × pt-PT", "Glossário" e "Pós-edição".</p>',
]
PASSOS_O4 = [
    '<p>Abra <strong>DeepL &gt; Tradutor &gt; Traduzir arquivos</strong>.</p>',
    '<p>Arraste o <strong>cp-07-2026-consulta-publica-en.docx</strong> para a área de envio. Escolha o destino "Português (Brasil)" e selecione o glossário "CP-07 EN-PTBR" na barra de ferramentas.</p>',
    '<p>Inicie a tradução e, quando terminar, baixe o arquivo traduzido.</p>',
    '<p>Abra o arquivo e confira: título, cinco títulos de seção, lista de quatro itens, tabela de quatro linhas e os cinco termos do glossário.</p>',
]

H = [
    # licao 2 (Oficina 3 + Projeto Final), de baixo para cima
    ('h01_l2_entrega', 2, 15, [
        impact('<p>💡 <strong>Dica:</strong> "should not include personal health information" é recomendação forte; "não devem incluir" funciona. "May publish" é faculdade: "poderá publicar".</p>'),
        html('h5-entrega.html'),
    ]),
    ('h02_l2_o3_fim', 2, 12, [
        impact('<p>🏁 <strong>Ponto de controle:</strong> na sua tabela de pós-edição há pelo menos 5 dos 6 erros e o desvio do glossário, e em <strong>DeepL &gt; Write</strong>, com "Exibir alterações" ligado, a seção 3 corrigida não tem mais marcações que você precise aceitar.</p>'),
        tp('🚑 Se travar na Oficina 3', SE_TRAVAR), acc(TRAVA_O3),
        tp('🚀 Quer ir além na Oficina 3? (opcional)', IR_ALEM), acc(O3),
    ]),
    ('h03_l2_gabarito_resto', 2, 10, [
        impact('<p><strong>Também no gabarito:</strong> "Eventualmente" deve ser "Por fim" (falso cognato). <strong>Pegadinha:</strong> "Documento de consulta pública", no título, está certo: confere com o glossário.</p><p>Com 5 dos 6 erros e o desvio, a revisão está boa; com menos de 4, refaça a leitura frase a frase, começando pelos números e pelas negações.</p>'),
    ]),
    ('h04_l2_revisar', 2, 8, [html('h3-revisar.html'), cont()]),
    # licao 1 (Oficina 2 + Oficina 4)
    ('h05_l1_o4', 1, 21, [
        tp('🎯 Oficina 4 — O documento inteiro, com formatação', '<p>Colar seção por seção dá trabalho e joga fora títulos, listas e tabelas. Agora vai o arquivo inteiro. Mas antes de enviar qualquer arquivo, você decide se ele pode ir. No plano gratuito, você tem uma tradução de arquivo por mês: use-a bem.</p>'),
        tp('🧰 O que você vai usar', '<ul><li><strong>cp-07-2026-consulta-publica-en.docx</strong>.</li><li><strong>DeepL &gt; Tradutor &gt; Traduzir arquivos</strong>.</li><li>O glossário "CP-07 EN-PTBR".</li><li>Word ou LibreOffice para abrir o resultado.</li></ul>'),
        tp('👐 Mão na massa', '<p>O passo 1, a decisão de envio, você já fez na lição anterior: a CP-07 é fictícia e pública, e pode ir. Agora, os passos 2 a 5:</p>'),
        lista(PASSOS_O4),
        impact('<p>🏁 <strong>Ponto de controle:</strong> o arquivo traduzido, aberto no Word ou no LibreOffice, mostra os títulos, a lista e a tabela da CP-07 em português do Brasil, com os cinco termos do glossário; você classificou os seis trechos com pelo menos cinco acertos.</p>'),
        tp('🚑 Se travar na Oficina 4', SE_TRAVAR), acc(TRAVA_O4),
        tp('🚀 Quer ir além na Oficina 4? (opcional)', IR_ALEM), acc(O4),
    ]),
    ('h06_l1_o2_alem', 1, 19, [tp('🚀 Quer ir além na Oficina 2? (opcional)', IR_ALEM), acc(O2)]),
    # licao 0 (Preparação + Oficina 1 + decisão de envio)
    ('h07_l0_o1_ponto', 0, 13, [impact('<p>🏁 <strong>Ponto de controle:</strong> em <strong>DeepL &gt; Tradutor &gt; Traduzir texto</strong>, com destino "Português (Brasil)", a tradução traz 1.250 notificações e 38,5%, e nas suas anotações há duas diferenças entre "Português (Brasil)" e "Português".</p>')]),
    ('h08_l0_o1_alem', 0, 12, [tp('🚀 Quer ir além na Oficina 1? (opcional)', IR_ALEM), acc(O1)]),
    ('h09_l0_curiosidade', 0, 10, [impact('<p>🤓 <strong>Curiosidade técnica (pode pular):</strong> como idioma de origem, o DeepL não diferencia português do Brasil e de Portugal; a diferença só existe no destino.</p>')]),
    ('h10_l0_o1', 0, 8, [
        tp('🎯 Oficina 1 — Primeira tradução sem tropeçar', '<p>A diretoria quer saber, em dez minutos, do que trata uma consulta pública estrangeira. Você precisa de uma tradução que um leitor brasileiro entenda de primeira, sem "ficheiros" nem "utilizadores", e com os números certos.</p>'),
        tp('🧰 O que você vai usar', '<ul><li><strong>DeepL &gt; Tradutor &gt; Traduzir texto</strong>.</li><li>As seções 1 e 2 da CP-07 (texto da preparação).</li><li>A seção "pt-BR × pt-PT" das suas anotações.</li></ul>'),
    ]),
    ('h11_l0_preparacao', 0, 7, [tp('Preparação (7 min)', '<p>Quatro passos antes da Oficina 1:</p>'), lista(PREP), html('h1-cp07.html')]),
    ('h12_l0_mapa', 0, 3, [tp('O mapa da mão na massa', '<p>As duas primeiras oficinas ensinam a traduzir com controle; as duas seguintes, a revisar e a traduzir o arquivo inteiro; o Projeto Final junta tudo numa entrega com nome e sobrenome.</p>'), lista(MAPA)]),
]


def gravar(roteiros, pasta):
    pasta.mkdir(parents=True, exist_ok=True)
    for f in pasta.glob('*.json'):
        f.unlink()
    for nome, licao, posicao, blocos in roteiros:
        (pasta / f'{nome}.json').write_text(json.dumps({'licao': licao, 'posicao': posicao, 'blocos': blocos}, ensure_ascii=False, indent=1), encoding='utf-8')
    print(pasta.parent.parent.name, len(roteiros), 'roteiros,', sum(len(r[3]) for r in roteiros), 'blocos')


if __name__ == '__main__':
    gravar(E, AQUI / 'essentials' / 'deepl-essentials-blocos' / 'trabalho' / 'roteiros')
    gravar(H, AQUI / 'hands-on' / 'deepl-hands-on-blocos' / 'trabalho' / 'roteiros')
