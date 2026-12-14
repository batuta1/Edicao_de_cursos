"""Gera os roteiros de insercao (fase B) do Google Antigravity, Essentials e Hands On.

Fonte do conteudo: roteiro-articulate-essentials.md, roteiro-articulate-hands-on.md e
materiais/ (Pesquisa Conteudo Onda 3/Ementa Completa/gemini-code-assist-essentials/).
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


# ====================================================================== ESSENTIALS
E = [
    # licao 6 (Síntese): autoavaliação da atividade integradora, com trava
    ('e01_l6_integradora', 6, 9, [html('ess-integradora.html', trava=True), cont('completeBlock')]),
    # licao 0 (Preparação): download do projeto de prática, logo acima do processo "Repositório de prática"
    ('e02_l0_download', 0, 9, [html('ess-download.html')]),
]

# ====================================================================== HANDS ON
GABARITO = ('<p><strong>Gabarito do Projeto Final</strong> (conferido com Python 3.14):</p>'
            '<p><code>calcular_frete(1, "SP")</code>: 15.0<br><code>calcular_frete(3, "SP")</code>: 21.0<br>'
            '<code>calcular_frete(10, "SP")</code>: 37.0<br><code>calcular_frete(1, "RJ")</code>: 20.0<br>'
            '<code>calcular_frete(2.5, "RS")</code>: 26.0<br><code>calcular_frete(2, "BA")</code>: 40.0<br>'
            '<code>calcular_frete(3, "SP", expresso=True)</code>: 31.5<br><code>calcular_frete(0, "SP")</code>: 0<br>'
            '<code>calcular_frete(1, "sp")</code>: 35.0<br><code>calcular_frete(2, "BA", valor_pedido=299.90)</code>: 0<br>'
            '<code>calcular_frete(2, "BA", valor_pedido=299.89)</code>: 40.0<br>'
            '<code>calcular_frete(2, "BA", expresso=True, valor_pedido=500)</code>: 60.0</p>')

H = [
    # licao 2 (Oficina 4 e Projeto Final), de baixo para cima
    ('h01_l2_dez', 2, 18, [
        acc([
            ('6. No diff, olhe os testes antes do código', problema('Se um teste foi removido ou afrouxado, nada do resto do diff prova coisa alguma.')),
            ('7. Use @arquivo e a seleção para dar contexto', problema('<code>@arquivo</code> e a seleção com Ctrl+L (Cmd+L) dão ao agente o contexto preciso, em vez de deixá-lo adivinhar.')),
            ('8. Escreva as regras da casa num AGENTS.md', problema('E confira se ele foi carregado: o arquivo aparece em Rules.')),
            ('9. Pedidos pequenos', problema('A cota mede trabalho, não número de mensagens.')),
            ('10. Telemetria desligada', problema('E nada de dado pessoal real no prompt.')),
        ]),
        tp('Conseguiu! E agora?', '<p>Você corrigiu, implementou e entregou regra nova num código que não era seu, e o Git conta cada passo. Isso é exatamente o que separa quem usa agente de quem é usado por ele.</p><p>Para continuar: repita o ciclo num repositório público com testes (o kata Gilded Rose tem requisitos em português) e explore a CLI <code>agy</code> nos codelabs oficiais do Google.</p>'),
    ]),
    ('h02_l2_projeto', 2, 13, [
        html('ho-projeto.html', trava=True), cont('completeBlock'),
        impact(GABARITO),
        html('ho-gabarito.html'),
    ]),
    # licao 1 (Oficinas 2 e 3): desafios da Oficina 2, logo abaixo dos da Oficina 3
    ('h03_l1_o2_desafios', 1, 15, [acc([
        ('Oficina 2: grill antes do plano', desafio('Desfaça a correção (<code>git reset --hard HEAD~1</code>, só neste projeto de prática) e peça <code>/grill-me Corrija para_romano</code>, deixando o agente entrevistar você antes.', 'o plano seguinte inclui as suas respostas sobre o intervalo 1 a 3999.')),
        ('Oficina 2: Walkthrough', desafio('Abra o "Walkthrough" do turno e compare "Validation Results" com o que você viu no terminal.', 'os números de testes coincidem.')),
        ('Oficina 2: explique a correção', desafio('Peça "Explique em 5 linhas por que a lista de pares (valor, símbolo) resolve a regra da subtração. Não altere arquivos."', 'a resposta cita os pares 900, 400, 90, 40, 9 e 4, e <code>git status</code> continua limpo.')),
    ])]),
    # licao 0 (Oficina 1): downloads antes da lista do que ter aberto
    ('h04_l0_download', 0, 3, [
        impact('<p>📌 Baixe aqui o projeto de prática e o modelo de regras. O gabarito fica no fim do Projeto Final.</p>'),
        html('ho-download.html'),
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
