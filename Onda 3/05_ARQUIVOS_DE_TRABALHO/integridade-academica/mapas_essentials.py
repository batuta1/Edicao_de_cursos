"""Mapas de texto (fase A) de Integridade Acadêmica e Uso Responsável da IA - Essentials.
Fonte: Pesquisa Conteudo Onda 3/Ementa Completa/integridade-academica-e-uso-responsavel-essentials/
roteiros/roteiro-articulate-essentials.md (Módulos 0 a 7 = lições 1 a 8; lição 9 = Quiz).
Gera essentials/revisao_textos/LNN.json. Uso: python -I mapas_essentials.py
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


def prompt(*linhas, antes='<p><strong>Mão na massa:</strong> envie ao assistente o prompt abaixo, sem nenhum dado de estudante.</p>'):
    return antes + '<p>"""<br>' + '<br>'.join(linhas) + '<br>"""</p>'


M = {}

# ---------------------------------------------------------------- L01 Módulo 0
M[1] = {
    'items.0.items.0.heading': 'Ponto de partida: três documentos e uma regra de dados',
    'items.0.items.0.paragraph': p(
        'Antes de qualquer conceito, reúnem-se os documentos de referência e fixa-se a regra de dados. Três documentos acompanham você durante todo o curso: a Resolução CNE/CP nº 1/2026, norma nacional que trata de integridade, faixas etárias, dados e detectores; a política da sua instituição ou rede de ensino, que complementa a norma nacional; e os termos de uso do assistente de IA, que definem a idade mínima e o uso dos dados.',
        'Todas as atividades do curso cabem no plano gratuito de um assistente geral (ChatGPT, Gemini ou Claude). Nenhum recurso pago é necessário.'),
    'items.1.items.0.paragraph': OBJ,
    **objetivos([
        'Localizar artigos e verbetes no PDF da Resolução CNE/CP nº 1/2026.',
        'Verificar se a própria instituição ou rede publicou política de uso de IA.',
        'Desativar, quando disponível, o uso das conversas para treinamento no assistente.',
        'Enunciar a regra de dados de estudantes adotada no curso.',
    ]),
    'items.3.items.0.heading': 'Os três documentos de referência',
    'items.3.items.0.paragraph': '<p>Vire cada cartão para ver onde encontrar cada documento e para que ele serve:</p>',
    'items.4.items.0.back.description': '<p>Onde: PDF da cópia do Diário Oficial da União. Para quê: integridade, faixas etárias, dados e detectores.</p>',
    'items.4.items.1.back.description': '<p>Onde: site da instituição. Para quê: a regra local, que complementa a norma nacional.</p>',
    'items.4.items.2.back.description': '<p>Onde: site do fabricante. Para quê: idade mínima e uso dos dados.</p>',
    'items.5.items.0.heading': 'Como usar cada documento',
    'items.5.items.0.paragraph': '<p>Abra cada item:</p>',
    'items.6.items.0.title': 'Resolução CNE/CP nº 1/2026',
    'items.6.items.0.description': d(
        'É a norma nacional que trata de integridade, faixas etárias, dados e detectores. No PDF, use a busca (Ctrl + F ou Cmd + F) para encontrar artigos e verbetes: o curso cita sempre o número do artigo ou do verbete.',
        'Em 11/11/2026, a Resolução instituiu as diretrizes para o uso de IA na educação brasileira. O prazo de adequação é de doze meses, mas as vedações do art. 41 valem de imediato.'),
    'items.6.items.1.title': 'Política da instituição ou rede',
    'items.6.items.1.description': d(
        'A política da instituição ou rede complementa a Resolução nacional. Procure-a no site da instituição e anote o nome e a data do documento.',
        'Se ela ainda não existir, registre o fato: a diretriz da turma terá de cobrir a lacuna.'),
    'items.6.items.2.title': 'Termos de uso do assistente e uso dos dados',
    'items.6.items.2.description': d(
        'Os termos de uso, no site do fabricante, definem a idade mínima e o uso dos dados. Nos planos pessoais, as conversas podem ser usadas para treinar os modelos, isto é, para aperfeiçoar o sistema com o que os usuários escrevem.',
        'No ChatGPT, esse uso vem ativado por padrão nos planos Free, Plus e Pro e pode ser desativado. No Claude, o treinamento ocorre salvo desativação nas configurações da conta. A política do Gemini para contas pessoais não foi consultada na preparação deste curso: verifique-a na própria conta.'),
    'items.7.items.0.paragraph': '<p>🔑 <strong>Regra de dados do curso:</strong> nenhum nome, matrícula, fotografia, nota, laudo ou trabalho de estudante é inserido em assistente ou detector externo.</p><p>🧭 Caminho no ChatGPT (web): <strong>ChatGPT &gt; menu de perfil &gt; Settings &gt; Data controls &gt; Improve the model for everyone</strong> (desativar). No aplicativo para iOS ou Android: <strong>ícone de perfil &gt; Settings &gt; Data controls</strong>. Os rótulos em português podem diferir.</p>',
    'items.8.items.0.title': 'Verificação do ambiente (6 min)',
    'items.8.items.0.description': '<p>Quatro passos, com o PDF da Resolução aberto. Anote o resultado de cada um.</p>',
    'items.8.items.1.title': 'Ponto de controle',
    'items.8.items.1.description': '<p>🏁 Os dois trechos copiados do PDF e a anotação sobre a política local. A regra de dados volta na lição Diante da Suspeita.</p>',
    'items.8.items.2.title': 'Buscar os dois trechos no PDF',
    'items.8.items.2.description': '<p>Com Ctrl + F (ou Cmd + F), busque "fundada exclusivamente" (art. 41, X) e "Uso individual de IA" (Anexo I, verbete 87). Copie os dois trechos.</p>',
    'items.8.items.3.title': 'Verificar a política institucional',
    'items.8.items.3.description': '<p>Procure no site da sua instituição a política de uso de IA. Anote o nome e a data do documento, ou "não há".</p>',
    'items.8.items.4.title': 'Desativar o treinamento',
    'items.8.items.4.description': '<p>Na conta do assistente, desative o uso das conversas para treinamento, quando a opção existir. O caminho do ChatGPT está no destaque acima.</p>',
    'items.8.items.5.title': 'Fixar a regra de dados',
    'items.8.items.5.description': '<p>O fundamento da regra é o Anexo I da Resolução, verbete 87: o uso individual de IA em contexto acadêmico veda "a inserção, em plataformas externas, de dados pessoais de estudantes, colegas ou terceiros, de produções alheias e de informações institucionais sigilosas".</p>',
    'items.9.items.0.answers.1.feedback': 'Correto. Os três se complementam: a norma nacional, a regra local e os termos de uso do assistente.',
    'items.10.items.0.paragraph': prompt(
        'Sou professor(a) de [etapa e componente ou disciplina]. Vou usar IA para orientar minha turma sobre integridade acadêmica. Sem pedir nenhum dado de estudante, liste: (1) que informações sobre a turma posso dar a você com segurança; (2) quais nunca devo dar; (3) como descrever um caso de suspeita sem identificar ninguém.'),
}

# ---------------------------------------------------------------- L02 Módulo 1
M[2] = {
    'items.0.items.0.heading': 'Jogo limpo: os seis valores e o uso declarado',
    'items.0.items.0.paragraph': p(
        'Com os documentos reunidos, o foco passa para os conceitos que dão nome às condutas.',
        'O International Center for Academic Integrity (ICAI) define integridade acadêmica como o compromisso com seis valores fundamentais: honestidade, confiança, justiça, respeito, responsabilidade e coragem. Uma analogia útil é a do jogo limpo no esporte: as regras valem para todos, e o resultado só tem valor quando obtido do modo combinado.'),
    'items.1.items.0.paragraph': OBJ,
    'items.3.items.0.heading': 'Os seis valores da integridade acadêmica',
    'items.3.items.0.paragraph': '<p>Os seis valores do ICAI (3ª edição). Vire cada cartão:</p>',
    'items.5.items.0.heading': 'Conceitos que dão nome às condutas',
    'items.5.items.0.paragraph': '<p>Cada conceito com a sua definição e a sua fonte. Abra cada item:</p>',
    'items.6.items.0.description': d(
        'Apresentar resultados, textos, ideias ou dados de terceiros como próprios, sem referência adequada. Exemplo: uma resenha com parágrafos de um blog, sem citação.',
        'Fonte: Portaria CNPq nº 2.664/2026, art. 5º, XVIII.'),
    'items.6.items.1.description': d(
        'Publicar textos já publicados pelo mesmo autor sem referência à publicação anterior. Exemplo: um artigo que repete trechos de artigo anterior do mesmo autor, sem referência.',
        'Fonte: Portaria CNPq nº 2.664/2026, art. 5º, II.'),
    'items.6.items.2.description': d(
        'Criar dados, resultados ou informações e apresentá-los como reais. Exemplo: um relatório com entrevistas que não ocorreram.',
        'É uma das formas de má conduta científica citadas na Portaria CNPq nº 2.664/2026, art. 5º, XV.'),
    'items.6.items.3.description': d(
        'Desvio intencional ou negligência grave dos padrões, como fabricação, falsificação ou plágio.',
        'Fonte: Portaria CNPq nº 2.664/2026, art. 5º, XV.'),
    'items.6.items.4.description': d(
        'Autoria intelectual é a responsabilidade intelectual de pessoa natural pela concepção, elaboração e apresentação do trabalho (Resolução CNE/CP nº 1/2026, Anexo I).',
        'Autor é "a pessoa física criadora de obra literária, artística ou científica" (Lei 9.610/1998, art. 11). Nenhuma das duas definições cabe a uma ferramenta.'),
    'items.7.items.0.paragraph': '<p>Usar IA não constitui, por si, falta de integridade. A falta está no <strong>uso não autorizado</strong>, contrário à regra da atividade, ou no <strong>uso oculto</strong>, não declarado. A interação com IA não transfere à tecnologia a responsabilidade pelo conteúdo, e a autoria deve ser "compatível com a contribuição humana efetiva" (Resolução, art. 10, § 1º).</p>',
    'items.8.items.0.heading': 'Quando a regra não é dita',
    'items.8.items.0.paragraph': '<p>A inteligência artificial generativa, sistema que produz texto, imagem ou som a partir de um pedido escrito, não tornou obsoletos esses conceitos, mas deslocou o centro do problema. Veja como duas universidades tratam o uso sem regra declarada e o que já aconteceu na prática:</p>',
    'items.9.items.0.title': 'Unicamp: uso sem declaração',
    'items.9.items.0.description': d(
        'Na Unicamp, sem declaração de uso aceitável, o uso de IA "pode ser considerado pelo docente como análogo à ajuda de qualquer outra pessoa".',
        'Ou seja: se o professor não disse o que vale, o mesmo uso pode virar falta.'),
    'items.9.items.1.title': 'UFC: auxílio externo',
    'items.9.items.1.description': d(
        'Na UFC, o uso de IA sem regra declarada é "interpretado como auxílio externo".',
        'Depreende-se que o silêncio do professor não é neutro: transforma em falta o que poderia ser uso combinado.'),
    'items.9.items.2.title': 'Casos reais de má conduta com IA',
    'items.9.items.2.description': d(
        'Em 2026, um artigo foi retratado no Journal of Academic Ethics com ao menos 19 de 29 referências problemáticas, geradas com o ChatGPT. Em 2025, uma lista do Retraction Watch reuniu cerca de cem artigos publicados com marcas de chatbot, como a expressão "regenerate response" copiada da interface.',
        'A distinção entre uso autorizado e declarado e uso não autorizado ou oculto é o fio condutor do curso: ela volta nas lições sobre diretriz, declaração e suspeita.'),
    'items.10.items.0.title': 'Confira o gabarito da atividade acima: cada situação já traz a sua classificação. Marque todas as classificações corretas.',
    'items.10.items.0.answers.0.title': '(a) Resenha com parágrafos de um blog, sem citação: plágio.',
    'items.10.items.0.answers.1.title': '(b) Revisão gramatical com IA numa atividade que a permite com citação, devidamente declarada: uso autorizado.',
    'items.10.items.0.answers.2.title': "(c) Texto redigido por IA numa atividade 'sem IA', sem informar: uso não autorizado e oculto.",
    'items.10.items.0.answers.3.title': '(d) Artigo que repete trechos de artigo anterior do mesmo autor, sem referência: autoplágio.',
    'items.10.items.0.answers.4.title': '(e) Relatório com entrevistas que não ocorreram: fabricação.',
    'items.10.items.0.feedbackCorrect': 'Correto: as cinco classificações estão certas. Plágio é usar o que é de terceiros sem referência; autoplágio, repetir o próprio texto publicado sem referência; fabricação, inventar dados; e o uso de IA só é falta quando não autorizado ou oculto.',
    'items.10.items.0.feedbackIncorrect': 'Ainda não: as cinco classificações estão corretas. (a) plágio; (b) uso autorizado; (c) uso não autorizado e oculto; (d) autoplágio; (e) fabricação.',
    'items.11.items.0.paragraph': prompt(
        'Explique a diferença entre "uso autorizado e declarado" e "uso não autorizado ou oculto" de IA num trabalho escolar ou acadêmico, para estudantes de [idade ou etapa]. Dê dois exemplos de cada, sem citar nomes de pessoas, e termine com uma frase que eu possa usar no início do semestre.'),
}

# ---------------------------------------------------------------- L03 Módulo 2
M[3] = {
    'items.0.items.0.heading': 'As regras do jogo: o que a norma permite, exige e proíbe',
    'items.0.items.0.paragraph': p(
        'Com os conceitos definidos, o foco passa para o que a norma permite, exige e proíbe.',
        'A Resolução CNE/CP nº 1, de 11 de novembro de 2026, aplica-se a todos os níveis, etapas e modalidades de ensino. Abaixo estão os artigos que incidem diretamente sobre a orientação do uso de IA por estudantes e professores.'),
    'items.1.items.0.paragraph': OBJ,
    **objetivos([
        'Identificar os artigos da Resolução CNE/CP nº 1/2026 que tratam de integridade, comunicação e dados.',
        'Aplicar as regras de faixa etária da educação básica.',
        'Relacionar a idade mínima dos termos de uso dos assistentes.',
        'Distinguir uso individual de uso institucional de IA.',
    ]),
    'items.3.items.0.heading': 'Os artigos que orientam o professor',
    'items.3.items.0.paragraph': '<p>Para cada artigo: o que ele diz e a consequência para o professor. Abra cada item:</p>',
    'items.4.items.0.description': '<p>Valores de autoria, honestidade e responsabilidade; a responsabilidade não passa à IA. Consequência: toda diretriz parte daqui.</p>',
    'items.4.items.1.description': '<p>A formação docente inclui integridade acadêmica. Consequência: é a base institucional deste curso.</p>',
    'items.4.items.2.description': '<p>O uso de IA é comunicado a estudantes, professores, gestores e, quando couber, às famílias. Consequência: a diretriz da turma é comunicada.</p>',
    'items.4.items.3.description': '<p>O uso de IA na elaboração de materiais didáticos deve ser informado. Consequência: a diretriz rascunhada com IA traz essa nota.</p>',
    'items.4.items.4.description': '<p>É vedado usar conteúdos de docentes e estudantes para treinar modelos de terceiros, salvo autorização; para crianças e adolescentes, é sempre vedado. Consequência: é a regra de dados.</p>',
    'items.4.items.5.description': d(
        'Art. 27, § 2º: as instituições de ensino superior têm política própria e podem prever formas de declaração; no ensino superior, segue-se a política da IES. Art. 28: na pesquisa, o uso relevante é declarado, e a IA não é autora.',
        'Na pesquisa científica, a Portaria CNPq nº 2.664/2026, art. 9º, I, determina declarar o uso de IA generativa "de qualquer espécie e em qualquer fase", com "a ferramenta utilizada e a finalidade" (alínea c); veda submeter conteúdo de IA como se fosse de autoria humana (alínea d); e veda inserir projetos de terceiros em ferramentas de IA para elaborar pareceres (alínea e).'),
    'items.4.items.6.description': '<p>Art. 40, § 1º, IX: detector usado em apuração é aplicação de alto risco, admitida só como elemento auxiliar. Art. 41, X: é vedada a sanção fundada exclusivamente em detector. Os dois voltam na lição Diante da Suspeita.</p>',
    'items.5.items.0.paragraph': '<p>A educação básica tem regras por faixa etária. Abra cada aba:</p>',
    'items.6.items.0.description': d(
        'Nenhum uso de IA pelas crianças, mesmo com mediação (art. 21, § 1º).',
        'Nenhuma atividade, recurso ou ferramenta baseada em IA é usada pelas crianças, em nenhum contexto escolar.'),
    'items.6.items.1.description': d(
        'Sem acesso autônomo e sem interação dos estudantes com IA generativa ou conversacional, mesmo sob supervisão (art. 22, §§ 1º e 2º).',
        'Uma turma do 3º ano usando chatbot com a professora ao lado continua vedada.'),
    'items.6.items.2.description': d(
        'IA generativa só em atividade pedagógica com mediação de profissionais da educação; é vedado o uso "direto, autônomo, individual ou não supervisionado" (art. 23 e parágrafo único).',
        'Consequência prática: no 6º ao 9º ano, não se pode pedir tarefa de casa feita com chatbot.'),
    'items.6.items.3.description': d(
        'Não há artigo de faixa etária próprio: valem as regras gerais da Resolução e os termos de uso dos assistentes.',
        'Confira a idade mínima do assistente antes de recomendá-lo à turma.'),
    'items.7.items.0.paragraph': '<p>Os termos de uso dos assistentes acrescentam a idade mínima. Vire cada cartão:</p>',
    'items.9.items.0.paragraph': '<p>💡 Quando a política da instituição ainda não existe, vale a Resolução, cujo art. 41 tem aplicação imediata; a diretriz da turma cobre a lacuna até que a política seja publicada (o art. 46 concede doze meses às redes e instituições).</p>',
    'items.10.items.0.paragraph': '<p>A Resolução distingue o uso individual, por iniciativa própria do estudante ou do docente, do uso institucional. Abra cada item:</p>',
    'items.11.items.0.description': '<p>O estudante ou o docente usa uma ferramenta de IA por iniciativa própria, sem recomendação ou exigência da escola ou do professor.</p>',
    'items.11.items.1.description': '<p>Quando o docente recomenda ou exige uma ferramenta externa, o uso "equipara-se ao uso institucional para fins de responsabilidade" (Anexo I, verbete 88).</p>',
    'items.11.items.2.description': '<p>Recomendar um chatbot à turma é, portanto, decisão que atrai deveres de transparência (art. 13), proteção de dados (art. 15) e respeito à idade (arts. 21 a 23 e termos de uso).</p>',
    'items.12.items.0.title': 'Permitido ou vedado? Quatro destas situações são vedadas. Qual é a única permitida?',
    'items.12.items.0.feedbackCorrect': 'Correto: (c) é permitida pelo art. 23, porque a atividade é conduzida pelo professor. As demais são vedadas: (a) art. 21, § 1º; (b) art. 22, § 2º; (d) art. 23, parágrafo único; (e) art. 41, X.',
    'items.12.items.0.feedbackIncorrect': 'Não. A única permitida é (c): IA generativa em atividade conduzida pelo professor, nos Anos Finais (art. 23). Vedadas: (a) art. 21, § 1º; (b) art. 22, § 2º; (d) art. 23, parágrafo único; (e) art. 41, X.',
    'items.13.items.0.paragraph': prompt(
        'Vou colar abaixo os arts. 21, 22 e 23 da Resolução CNE/CP nº 1/2026. Usando SOMENTE o texto colado, monte uma tabela com: etapa, o que é permitido, o que é vedado e o artigo. Se algo não estiver no texto, escreva "não consta". Não acrescente regras de outras fontes.',
        '[colar os artigos]'),
}

# ---------------------------------------------------------------- L04 Módulo 3
M[4] = {
    'items.0.items.0.heading': 'A diretriz da turma: o uso autorizado, atividade por atividade',
    'items.0.items.0.paragraph': p(
        'Com as regras da norma em mãos, o foco passa para o instrumento que define, atividade por atividade, o uso autorizado.',
        'A diretriz de uso é o documento curto que diz aos estudantes o que é permitido em cada atividade. Ela concretiza, para a turma, o uso autorizado. Há duas formas difundidas de expressar o que é permitido: as três modalidades institucionais e os cinco níveis da AI Assessment Scale.'),
    'items.1.items.0.paragraph': OBJ,
    **objetivos([
        'Comparar as três modalidades institucionais com os cinco níveis da AI Assessment Scale.',
        'Atribuir um nível de uso a uma atividade.',
        'Enumerar os oito itens mínimos de uma diretriz de turma.',
        'Identificar o que falta numa diretriz.',
    ]),
    'items.3.items.0.heading': 'Modalidades e níveis',
    'items.3.items.0.paragraph': '<p>Vire cada cartão para revisar as duas formas de dizer o que é permitido:</p>',
    'items.4.items.3.back.description': '<p>O uso de IA é decidido conforme a atividade.</p>',
    'items.4.items.4.back.description': '<p>Escala de cinco níveis de uso de IA proposta por Perkins, Roe e Furze (2024), versão 2, sob licença CC BY-NC-SA.</p>',
    'items.4.items.7.back.description': '<p>Planejamento assistido por IA: a IA é usada só para planejar; nenhum texto de IA na entrega.</p>',
    'items.4.items.8.back.description': '<p>Execução assistida por IA: a IA ajuda a executar a tarefa, com avaliação crítica do estudante.</p>',
    'items.4.items.9.back.description': '<p>IA plena: a IA é usada em todas as etapas, e a avaliação recai sobre as escolhas do estudante.</p>',
    'items.4.items.10.back.description': '<p>Exploração com IA: a atividade cria um uso novo de IA, por exemplo para simular um fenômeno.</p>',
    'items.5.items.0.heading': 'Modalidades institucionais e AI Assessment Scale',
    'items.5.items.0.paragraph': '<p>As duas formas, as fontes de cada uma e o alerta dos autores da escala. Abra cada item:</p>',
    'items.6.items.0.description': d(
        'Proibição; permissão com a devida citação; permissão caso a caso, conforme a atividade. Adotadas por Unicamp (Pró-Reitoria de Graduação, 2025), UFC (Portaria nº 39/2025, art. 6º) e Unesp (2026).',
        'São simples de comunicar, mas não dizem o que vale em cada tipo de atividade.'),
    'items.6.items.1.description': d(
        '1 Sem IA (No AI); 2 Planejamento assistido por IA (AI-Assisted Planning); 3 Execução assistida por IA (AI-Assisted Task Completion); 4 IA plena (Full AI); 5 Exploração com IA (AI Exploration).',
        'A versão revisada de 2024 trocou o semáforo da primeira versão por uma paleta neutra, para não sugerir que um nível é melhor que outro, e declara-se ponto de partida para a reforma das avaliações, e não ferramenta prescritiva. Há tradução da figura para o português do Brasil, feita por Elton Vinicius Silva.'),
    'items.6.items.2.description': d(
        'Os autores advertem que declarar que a IA vale "só para planejar" numa tarefa tradicional "is insufficient": o nível escolhido exige redesenhar a tarefa.',
        'O redesenho é o tema da lição Redesenho de Avaliações.'),
    'items.7.items.0.heading': 'Uma atividade para cada nível',
    'items.7.items.0.paragraph': '<p>Exemplos de atividades e o nível de cada uma na AI Assessment Scale. Abra cada aba:</p>',
    'items.9.items.0.paragraph': '<p>Uma diretriz de turma comunicável contém, no mínimo, oito itens:</p>',
    'items.10.items.0.paragraph': '<p><strong>Objetivo:</strong> por que a regra existe.</p>',
    'items.10.items.1.paragraph': '<p><strong>Nível de uso de cada atividade.</strong></p>',
    'items.10.items.2.paragraph': '<p><strong>Exemplos</strong> do que é permitido e do que é proibido.</p>',
    'items.10.items.3.paragraph': '<p><strong>Como declarar</strong> o uso.</p>',
    'items.10.items.4.paragraph': '<p><strong>Dados que nunca vão para a IA.</strong></p>',
    'items.10.items.5.paragraph': '<p><strong>O que acontece em caso de dúvida:</strong> conversa com o professor, e não punição automática.</p>',
    'items.10.items.6.paragraph': '<p><strong>Canal para perguntas.</strong></p>',
    'items.10.items.7.paragraph': '<p><strong>Data e versão.</strong></p>',
    'items.11.items.0.paragraph': '<p>A comunicação é exigência da Resolução, que inclui as famílias quando couber (art. 13). Os dados mostram a lacuna: apenas 22% dos gestores declaram que a escola tem guia de orientações sobre IA (TIC Educação 2025), e apenas 32% dos alunos do ensino médio dizem ter recebido orientação da escola sobre o uso de IA (TIC Educação 2024). Sem regras, um estudo setorial do Cetic.br observou um "pacto silencioso" entre professores e alunos. Se a diretriz for rascunhada com apoio de IA, o uso deve ser informado no próprio documento (art. 14, § 2º).</p>',
    'items.12.items.0.title': 'Como montar a diretriz',
    'items.12.items.0.description': '<p>Sete passos para escrever a diretriz de uma disciplina, na ordem em que os itens mínimos aparecem.</p>',
    'items.12.items.1.title': 'Antes de comunicar',
    'items.12.items.1.description': '<p>Confira os oito itens mínimos e, se usou IA para rascunhar, acrescente a nota do art. 14, § 2º.</p>',
    'items.12.items.7.description': '<p>Informe o canal para dúvidas e deixe claro que a dúvida leva a uma conversa com o professor, e não a punição automática.</p>',
    'items.13.items.0.title': 'Confira o gabarito da atividade acima: (a) prova de cálculo em sala, sem consulta; (b) mapa mental do projeto feito com IA, relatório final escrito pelo estudante; (c) ensaio redigido com apoio de IA, com comentário do estudante sobre o que aceitou; (d) campanha publicitária produzida com IA do começo ao fim, avaliada pelas escolhas; (e) projeto que cria um uso novo de IA para simular um fenômeno social. Marque todas as classificações corretas.',
    'items.13.items.0.answers.0.title': '(a) nível 1, Sem IA',
    'items.13.items.0.answers.1.title': '(b) nível 2, Planejamento assistido por IA',
    'items.13.items.0.answers.2.title': '(c) nível 3, Execução assistida por IA',
    'items.13.items.0.answers.3.title': '(d) nível 4, IA plena',
    'items.13.items.0.answers.4.title': '(e) nível 5, Exploração com IA',
    'items.13.items.0.feedbackCorrect': 'Correto: as cinco classificações estão certas. A escala é ponto de partida: outro nível pode valer se a justificativa respeitar a idade e o objetivo da atividade.',
    'items.13.items.0.feedbackIncorrect': 'Ainda não: as cinco classificações estão corretas. (a) 1; (b) 2; (c) 3; (d) 4; (e) 5.',
    'items.14.items.0.title': 'O que falta nesta diretriz? Diretriz fictícia: "Nesta disciplina, a IA pode ser usada com moderação. Quem abusar será punido. Dúvidas, falar comigo." Marque os itens da estrutura mínima que faltam nela.',
    'items.14.items.0.answers.4.title': 'Canal para perguntas',
    'items.14.items.0.answers.5.title': 'Menção ao uso de IA na disciplina',
    'items.14.items.0.feedbackCorrect': 'Correto: faltam nível por atividade, exemplos do permitido e do proibido, como declarar e dados que nunca vão para a IA. Também faltam o que acontece em caso de dúvida (a frase só ameaça) e data e versão. O canal ("falar comigo") e a menção ao uso de IA já estão lá.',
    'items.14.items.0.feedbackIncorrect': 'Ainda não. O canal para perguntas ("falar comigo") e a menção ao uso de IA já estão na diretriz. Faltam nível por atividade, exemplos do permitido e do proibido, como declarar e dados que nunca vão para a IA (e ainda o que acontece em caso de dúvida e data e versão).',
    'items.15.items.0.paragraph': prompt(
        'Você é um assessor pedagógico. Escreva uma diretriz de uso de IA de no máximo uma página para [disciplina], turma de [ano ou período], [educação básica ou superior]. Use os cinco níveis da AI Assessment Scale (1 sem IA; 2 IA para planejar, sem texto de IA na entrega; 3 IA para ajudar a executar, com avaliação crítica do estudante; 4 IA plena; 5 exploração com IA). Para cada atividade [listar atividade e nível], diga o que é permitido, o que é proibido e o que o estudante deve declarar. Inclua: como declarar; dados que nunca vão para a IA; o que acontece em caso de dúvida; aviso de que detectores de IA não serão usados como prova; canal para perguntas; data e versão. Linguagem simples e frases curtas.'),
}

# ---------------------------------------------------------------- L05 Módulo 4
M[5] = {
    'items.0.items.0.heading': 'A declaração: a lista de ingredientes do trabalho',
    'items.0.items.0.paragraph': p(
        'Com a diretriz pronta, o foco passa de dizer o que é permitido para tornar visível o uso efetivamente feito.',
        'A declaração de uso de IA é um texto curto, anexado ao trabalho, que informa qual ferramenta foi usada, quando, para quê, como o resultado foi conferido e quem responde pelo conteúdo. É o instrumento que torna o uso declarado.'),
    'items.1.items.0.paragraph': OBJ,
    **objetivos([
        'Identificar os campos comuns aos modelos publicados de declaração.',
        'Redigir uma declaração de uso de IA completa.',
        'Citar o uso de IA no formato APA de 2025 e conforme o modelo adotado pela instituição.',
        'Aplicar as orientações do SciELO e do ICMJE e reconhecer que a IA não é autora.',
    ]),
    'items.3.items.0.heading': 'Os sete campos da declaração',
    'items.3.items.0.paragraph': '<p>Sete campos aparecem nos modelos publicados de declaração. Vire cada cartão:</p>',
    'items.5.items.0.heading': 'Cada campo e onde ele aparece',
    'items.5.items.0.paragraph': '<p>Cada campo com um exemplo e o modelo que o exige. Abra cada item:</p>',
    'items.6.items.0.description': d(
        'Permite afirmar explicitamente que não houve uso de IA. Sem essa opção, quem não usou fica sem o que declarar.',
        'Aparece nos formulários da UFC (Anexo I da Portaria nº 39/2025) e da USP FFCLRP.'),
    'items.6.items.1.description': d(
        'Identifica a tecnologia empregada. Exemplo: "Gemini, versão gratuita".',
        'Aparece em todos os modelos.'),
    'items.6.items.2.description': d(
        'Situa o uso no desenvolvimento do trabalho. Exemplo: "10/03/2026" ou "março de 2026".',
        'Aparece no modelo da UnB PGLA.'),
    'items.6.items.3.description': d(
        'Diz para que a IA foi usada. Exemplos: revisão linguística, organização de ideias, apoio à tradução, elaboração de quadro, planejamento de escrita.',
        'Todos os modelos pedem; o CNPq exige (Portaria nº 2.664/2026, art. 9º, I, c).'),
    'items.6.items.4.description': d(
        'Os principais pedidos feitos à IA. Exemplo: "Pedi correções gramaticais do resumo, sem mudar o sentido".',
        'Aparece nos modelos da UFMG ("se possível") e da Unesp.'),
    'items.6.items.5.description': d(
        'O que foi revisado depois do uso da IA e como. Exemplo: "Conferi cada sugestão no dicionário e aceitei quatro".',
        'Corresponde ao "reviewed and edited" do modelo da Elsevier.'),
    'items.6.items.6.description': d(
        'A frase que deixa claro quem responde pelo conteúdo. Exemplo: "O conteúdo final, as análises, interpretações, decisões metodológicas e conclusões são de minha responsabilidade autoral."',
        'Aparece em todos os modelos.'),
    'items.8.items.0.paragraph': '<p>A citação do uso de IA segue o padrão adotado pela instituição. Abra cada aba:</p>',
    'items.9.items.0.description': d(
        'No formato APA atualizado em 2025, cita-se o chat específico, e não apenas a ferramenta: Nome da empresa. (ano, mês dia). <em>Título do chat</em> [Generative AI chat]. Nome da ferramenta. URL do chat compartilhado.',
        'No texto: (Nome da empresa, ano).'),
    'items.9.items.1.description': d(
        'A pesquisa que fundamenta este curso não encontrou norma ABNT específica para IA (informação obtida em fonte de imprensa, pendente de confirmação). Recomenda-se o modelo da instituição.',
        'A Unesp publicou um: "De acordo com a ferramenta [nome da ferramenta] (versão #, acesso em [data], [URL da ferramenta]), \'[conteúdo gerado pela IA]\' (prompt: \'[prompt utilizado]\')."'),
    'items.9.items.2.description': d(
        'O SciELO orienta citar conteúdo de IA como "fonte não recuperável e/ou semelhante a uma comunicação pessoal".',
        'O ICMJE afirma que referenciar material gerado por IA como fonte primária "is not acceptable": o fato deve ser conferido e citado na fonte original.'),
    'items.10.items.0.heading': 'Autoria e conferência',
    'items.10.items.0.paragraph': '<p>Duas regras complementares e um ponto em que todas as fontes convergem. Abra cada item:</p>',
    'items.11.items.0.description': d(
        'A Resolução (art. 28, parágrafo único), o CNPq (Portaria nº 2.664/2026, art. 9º, I, d) e o SciELO ("apenas humanos podem ser autores") convergem: a IA nunca é autora nem coautora.',
        'Quem assina responde integralmente pelo conteúdo.'),
    'items.11.items.1.description': d(
        'Para o SciELO, o conteúdo de IA é "fonte não recuperável e/ou semelhante a uma comunicação pessoal": a mesma pergunta pode gerar outra resposta amanhã.',
        'Por isso, a referência cita o chat específico, com data e link, quando o padrão da instituição pede.'),
    'items.11.items.2.description': d(
        'Confira toda informação gerada por IA antes de usá-la. O ICMJE não aceita a IA como fonte primária de um fato: ele deve ser conferido e citado na fonte original.'),
    'items.12.items.0.title': 'Redação da declaração (6 min)',
    'items.12.items.0.description': '<p>Dados fictícios: o Estudante D usou o Gemini (versão gratuita) em 10/03/2026 apenas para revisar a gramática do resumo; recebeu nove sugestões, conferiu cada uma no dicionário e aceitou quatro. Redija a declaração no modelo da UnB PGLA, seguindo os passos.</p>',
    'items.12.items.1.title': 'Ponto de controle',
    'items.12.items.1.description': '<p>🏁 A declaração contém ferramenta, data, finalidade ("revisão linguística"), o que foi conferido e a frase de responsabilidade autoral, sem campo em branco.</p>',
    'items.12.items.3.description': '<p>Registre o nome da ferramenta, a versão e a data ou período de uso. No caso: Gemini (versão gratuita), 10/03/2026.</p>',
    'items.12.items.4.description': '<p>Escolha a finalidade na lista do modelo. No caso: revisão linguística.</p>',
    'items.12.items.5.description': '<p>Descreva em uma frase como usou. No caso: colou só o resumo e pediu correções gramaticais.</p>',
    'items.12.items.6.description': '<p>Diga o que conferiu e como. No caso: nove sugestões conferidas no dicionário, quatro aceitas.</p>',
    'items.12.items.8.description': '<p>Anexe a declaração ao trabalho. Uso pontual pode ir em nota de rodapé; uso recorrente ou metodologicamente relevante, na introdução ou em seção própria (orientação da UnB PGLA).</p>',
    'items.13.items.0.answers.0.title': 'Declaro que utilizei a ferramenta Gemini (versão gratuita), em 10/03/2026, com a finalidade de revisão linguística do resumo. Recebi nove sugestões, conferi cada uma no dicionário e aceitei quatro. O conteúdo final, as análises, interpretações, decisões metodológicas e conclusões são de minha responsabilidade autoral.',
    'items.13.items.0.answers.0.feedback': 'Correto. Segue o modelo da UnB PGLA e traz ferramenta, data, finalidade, o que foi conferido e a frase de responsabilidade autoral, sem campo em branco.',
    'items.14.items.0.paragraph': prompt(
        'Crie um formulário de declaração de uso de IA para trabalhos de [etapa ou curso], com: opção "não usei"; ferramenta e versão; data ou período; finalidade (lista de opções e "outro"); exemplos de prompts usados; o que foi conferido e como; declaração de responsabilidade. Máximo de 12 linhas. Não coloque a IA como autora. Depois, preencha um exemplo fictício de quem usou um assistente só para revisar a gramática.'),
}

# ---------------------------------------------------------------- L06 Módulo 5
M[6] = {
    'items.0.items.0.heading': 'Nenhuma atividade é à prova de IA',
    'items.0.items.0.paragraph': p(
        'Com a diretriz e a declaração prontas, o foco passa das regras escritas para o desenho da própria avaliação.',
        'Os autores da AIAS afirmam que ambientes de avaliação totalmente controlados podem desaparecer e que soluções de rastreamento de documentos e controle de versões "can be circumvented by determined students". O objetivo do redesenho, portanto, não é impedir o uso, mas tornar a aprendizagem verificável.'),
    'items.1.items.0.paragraph': OBJ,
    **objetivos([
        'Explicar por que nenhuma atividade é à prova de IA.',
        'Distinguir mudança estrutural de mudança discursiva.',
        'Selecionar evidências de processo adequadas a uma atividade.',
        'Reconhecer os modos de estudo dos assistentes e seus limites.',
    ]),
    'items.4.items.0.heading': 'Três ideias para redesenhar',
    'items.4.items.0.paragraph': '<p>Três ideias, com a fonte de cada uma, e a mudança de paradigma que elas compõem. Abra cada item:</p>',
    'items.5.items.0.description': d(
        'Pista 1: verificar resultados de aprendizagem em ambiente seguro (prova, arguição oral). Pista 2: avaliação aberta, que assume o uso de IA e compõe a maior parte das avaliações (Universidade de Sydney, 2024).',
        'Analogia: a prova prática de direção é feita sem ajuda, enquanto as aulas usam todos os recursos disponíveis; ambas são necessárias, mas cumprem funções diferentes.'),
    'items.5.items.1.description': '<p>Mudança discursiva é apenas uma regra escrita, que depende da obediência; mudança estrutural altera o que se entrega e como se verifica (Corbin, Dawson e Liu, 2025).</p>',
    'items.5.items.2.description': '<p>Projetos aplicados, dados do contexto local, defesas orais curtas e reexecução de partes em situação controlada (Andifes, gestão 2025-2026).</p>',
    'items.5.items.3.description': '<p>A Andifes resume a mudança como a passagem de um paradigma "moral-policialesco (\'detectar e punir\')" para um paradigma "desenho-pedagógico (\'prevenir pelo design, responsabilizar com transparência e educar para a integridade\')".</p>',
    'items.6.items.0.heading': 'Estrutural ou discursiva? (6 min)',
    'items.6.items.0.paragraph': '<p>Arraste cada exemplo para o tipo de mudança. Pergunte-se: a ação muda o que se entrega e como se verifica, ou só acrescenta uma regra?</p>',
    'items.7.piles.0.title': 'Mudança estrutural',
    'items.7.piles.1.title': 'Mudança discursiva',
    'items.8.items.0.heading': 'Evidências de processo',
    'items.8.items.0.paragraph': '<p>Seis evidências de processo úteis. Abra cada aba:</p>',
    'items.9.items.0.description': d(
        'Registra as alterações do documento, com data, hora e autor. No Documentos Google: <strong>Documentos Google &gt; Última edição</strong> (canto superior direito) <strong>&gt; painel à direita &gt; versão</strong>. Para nomear: <strong>Mais &gt; Nomear esta versão</strong>. É necessária permissão de editor no arquivo.',
        'No Word, o histórico de versões só funciona para arquivos no OneDrive ou no SharePoint. Lembre o limite: rastreamento e controle de versões podem ser contornados por um estudante determinado.'),
    'items.10.items.0.paragraph': '<p>Três dicas rápidas sobre o histórico de versões:</p>',
    'items.11.items.0.back.description': '<p>Clique em "Última edição" (canto superior direito) e escolha a versão no painel à direita. Para nomear: Mais &gt; Nomear esta versão.</p>',
    'items.11.items.2.back.description': '<p>⚠️ Quando o histórico não aparece, o motivo mais comum é a falta de permissão de editor: o estudante precisa compartilhar o arquivo com o professor como editor.</p>',
    'items.12.items.0.title': 'Reescrita de enunciado: qual versão de "Faça em casa um resumo do capítulo 3 do livro-texto" inclui o nível de uso, duas evidências de processo e um momento em ambiente seguro, sem ameaça de punição?',
    'items.12.items.0.answers.0.title': 'Elabore em casa um resumo do capítulo 3 do livro-texto. Nível 2: você pode usar IA só para planejar o resumo; o texto é seu. Entregue também o esboço inicial e o registro das dúvidas surgidas na leitura. Na aula seguinte, você vai explicar oralmente, em 3 minutos e sem consulta, uma ideia central do capítulo.',
    'items.12.items.0.answers.0.feedback': 'Correto: nível declarado (2), duas evidências de processo (esboço e registro de dúvidas) e um momento em ambiente seguro (explicação oral em sala), sem ameaça de nota zero.',
    'items.12.items.0.answers.1.feedback': 'Não. Só proíbe, não pede evidências de processo, não tem momento em ambiente seguro e ameaça com nota zero.',
    'items.12.items.0.answers.2.feedback': 'Não. Libera a IA para tudo sem dizer o nível, não pede evidências de processo e não tem momento em ambiente seguro.',
    'items.12.items.0.answers.3.feedback': 'Não. Não diz o nível de uso, não pede evidências de processo e não tem momento em ambiente seguro.',
    'items.13.items.0.paragraph': prompt(
        'Aqui está o enunciado de uma atividade avaliativa: [colar, sem nomes de estudantes]. (1) Faça a tarefa como um estudante faria usando só você. (2) Indique quais partes você conseguiu fazer bem sem nenhum conhecimento local ou pessoal. (3) Sugira três mudanças no enunciado para que o processo de aprendizagem fique visível (versões, reflexão, apresentação oral, dados locais), sem prometer que a tarefa fica "à prova de IA".'),
    'items.14.items.0.paragraph': '<p>Os três principais assistentes oferecem modos que conduzem o estudante com perguntas, em vez de entregar a resposta pronta. Abra cada aba:</p>',
    'items.15.items.0.description': d(
        'Disponível em todos os planos; é ativado digitando "@study" no início da mensagem ou pelo botão "+". Não funciona em Projects nem em GPTs personalizados.',
        'A própria OpenAI adverte que o modo "can make mistakes" e que às vezes "gives a direct answer".'),
    'items.15.items.1.description': d(
        'O Gemini oferece o modo "Guided Learning", que conduz o estudante com perguntas.',
        'Os detalhes de disponibilidade não foram conferidos na preparação deste curso: verifique na própria conta.'),
    'items.15.items.2.description': d(
        'O Claude oferece o modo "Learning", que conduz o estudante com perguntas. Lembre que o Claude exige 18 anos.',
        'Os detalhes de disponibilidade não foram conferidos na preparação deste curso: verifique na própria conta.'),
    'items.15.items.3.description': d(
        'Todos esses modos podem errar e às vezes entregam a resposta pronta.',
        'O desenho da avaliação e as evidências de processo continuam sendo o que torna a aprendizagem verificável.'),
    'items.16.items.0.paragraph': '<p>Os modos de estudo são recurso de aprendizagem, e não garantia de integridade. O desenho da avaliação é o que torna a aprendizagem visível.</p>',
}

# ---------------------------------------------------------------- L07 Módulo 6
M[7] = {
    'items.0.items.0.heading': 'Diante da suspeita: o alarme que dispara com a torrada',
    'items.0.items.0.paragraph': p(
        'Com a diretriz, a declaração e as evidências de processo prontas, o foco passa da prevenção para a resposta justa quando surge a suspeita.',
        'Os detectores de texto gerado por IA estimam a probabilidade de um texto ter sido produzido por uma máquina, comparando-o com padrões estatísticos; não observam o processo de escrita. Disso decorrem dois tipos de erro: o falso positivo, quando o detector atribui à IA um texto humano, e o falso negativo, quando atribui a um humano um texto de IA. É como um alarme de incêndio que às vezes dispara com a fumaça da torrada e às vezes silencia diante do fogo.'),
    'items.1.items.0.paragraph': OBJ,
    'items.3.items.0.heading': 'Como funcionam os detectores',
    'items.3.items.0.paragraph': '<p>Cinco conceitos para ler qualquer resultado de detector. Vire cada cartão:</p>',
    'items.4.items.0.back.description': '<p>Ferramentas que estimam a probabilidade de um texto ter sido produzido por IA com base em padrões estatísticos; não observam o processo de escrita.</p>',
    'items.4.items.2.back.description': '<p>Quando o detector atribui a um humano um texto de IA, deixando de sinalizá-lo.</p>',
    'items.4.items.3.back.description': '<p>Liang et al. (2023) associaram os falsos positivos à baixa "perplexidade": texto previsível, característica comum em quem escreve numa segunda língua.</p>',
    'items.4.items.4.back.description': '<p>O Anexo I da Resolução registra que, por causa de falsos positivos e falsos negativos, o detector "não deve fundamentar sanções acadêmicas ou disciplinares" (verbete 34).</p>',
    'items.5.items.0.heading': 'O que dizem as pesquisas e as instituições',
    'items.5.items.0.paragraph': '<p>Cada achado com a sua fonte. Abra cada item:</p>',
    'items.6.items.0.description': '<p>Em 91 redações TOEFL de não nativos, o falso positivo médio foi de 61,22%, e 97,80% delas foram marcadas por ao menos um detector (Liang et al., 2023).</p>',
    'items.6.items.1.description': '<p>Weber-Wulff et al. (2023) testaram 14 ferramentas: nenhuma passou de 80% de acurácia, e a conclusão foi a de que não são confiáveis ("neither accurate nor reliable"). Paráfrase e tradução enganam os detectores.</p>',
    'items.6.items.2.description': d(
        'Vanderbilt (2023): 1% de falso positivo sobre 75.000 trabalhos daria cerca de 750 marcados indevidamente; o detector foi desativado.',
        'Universidade de Waterloo (2025): texto humano marcado como "100% generated by AI" em mais de uma ocasião; detector desativado. Australian Catholic University (RNZ/ABC, 2025): quase 6.000 casos de suposta má conduta em 2024, cerca de 90% ligados a IA; ferramenta abandonada.'),
    'items.6.items.3.title': 'Newby v. Adelphi University e o teste do Aos Fatos',
    'items.6.items.3.description': d(
        'Em Nova York (2026), a Justiça anulou uma punição baseada em detector no caso Newby v. Adelphi University.',
        'O chatbot também não serve de detector: no teste do Aos Fatos (2023), o ChatGPT afirmou ter escrito um trecho de "Era dos Extremos", de Hobsbawm.'),
    'items.6.items.4.title': 'SynthID e Turnitin: o alcance de cada ferramenta',
    'items.6.items.4.description': d(
        'O SynthID Detector, do Google, verifica imagem, vídeo e áudio com a marca SynthID; não verifica texto (imprensa especializada, 2026).',
        'A Turnitin declara taxa de falsos positivos inferior a 1% (declaração à imprensa, pendente de confirmação em fonte oficial) e afirma que o detector não deve ser a única base de ação adversa contra o estudante.'),
    'items.7.items.0.paragraph': 'A norma brasileira é mais estrita: detectores usados em apurações são aplicações de alto risco, "admitidas exclusivamente como elemento auxiliar de análise" (art. 40, § 1º, IX), e é vedada a "sanção acadêmica ou disciplinar fundada exclusivamente em resultado de ferramenta automatizada de detecção" (art. 41, X), com aplicação imediata.',
    'items.8.items.0.heading': 'As bases do procedimento justo',
    'items.8.items.0.paragraph': '<p>O procedimento se ancora na Resolução, na Andifes, na UnB PGLA e na regra de dados. Abra cada aba:</p>',
    'items.9.items.0.description': d(
        'Detectores só como elemento auxiliar de análise (art. 40, § 1º, IX); nenhuma sanção fundada exclusivamente em resultado de ferramenta automatizada (art. 41, X).',
        'O art. 41 tem aplicação imediata, mesmo antes de a instituição publicar a sua política.'),
    'items.9.items.1.description': '<p>As diretrizes da Andifes pedem "notificação, oportunidade de resposta, revisão colegiada e orientações formativas".</p>',
    'items.9.items.2.description': '<p>A UnB PGLA orienta respeitar o "devido processo legal, o contraditório e a ampla defesa".</p>',
    'items.9.items.3.title': 'Regra de dados: nada de "conferir" em detector ou chatbot',
    'items.9.items.3.description': d(
        'Colar o trabalho de um estudante num detector gratuito ou num chatbot para "conferir" a autoria é, ao mesmo tempo, prova fraca e inserção de produção alheia em plataforma externa, vedada pelo Anexo I, verbete 87.',
        'É a regra de dados da lição Preparação e Verificação Inicial, aplicada à suspeita.'),
    'items.10.items.0.title': 'Procedimento justo em seis passos',
    'items.10.items.0.description': '<p>Diante de uma suspeita de uso não autorizado ou oculto de IA, siga os seis passos na ordem.</p>',
    'items.10.items.1.title': 'O que está em jogo',
    'items.10.items.1.description': '<p>A suspeita diz respeito ao uso não autorizado ou oculto, e não ao uso de IA em si. Se a diretriz não era clara, a falha é da diretriz, e a resposta deve ser formativa.</p>',
    'items.10.items.2.description': '<p>Registre o que motivou a suspeita, apenas com fatos, sem interpretações nem percentuais.</p>',
    'items.10.items.4.description': '<p>Peça evidências de processo (versões, anotações, fontes) e ofereça a explicação oral, sem exigir "prova de inocência".</p>',
    'items.11.items.0.title': 'Mito ou fato? Marque as afirmações que são fatos. Depois, reescreva cada mito na forma correta, com a fonte.',
    'items.11.items.0.feedbackCorrect': 'Correto: são fatos (b) (Liang et al.), (e) (Weber-Wulff et al.) e (f), com o limite de que o histórico pode ser contornado (AIAS). São mitos: (a) o ChatGPT disse ter escrito um trecho de Hobsbawm (Aos Fatos); (c) o SynthID só verifica imagem, vídeo e áudio com a marca; (d) o art. 41, X, veda sanção fundada só em detector.',
    'items.11.items.0.feedbackIncorrect': 'Ainda não. Fatos: (b), (e) e (f). Mitos: (a) o ChatGPT disse ter escrito um trecho de Hobsbawm (Aos Fatos); (c) o SynthID só verifica imagem, vídeo e áudio com a marca; (d) o art. 41, X, veda sanção fundada só em detector.',
    'items.12.items.0.paragraph': prompt(
        'Sou professor(a) e tenho uma suspeita de uso não autorizado de IA num trabalho. Não tenho prova além de [descrever os indícios, sem nomes]. Escreva um roteiro de conversa de 10 minutos, respeitoso e não acusatório, com perguntas sobre o processo de escrita, as fontes e as escolhas do texto, e indique o que devo registrar por escrito. Não use resultado de detector como prova.'),
}

# ---------------------------------------------------------------- L08 Módulo 7
M[8] = {
    'items.0.items.0.heading': 'O kit de integridade de uma disciplina',
    'items.0.items.0.paragraph': p(
        'Com todos os instrumentos vistos, o foco passa dos instrumentos isolados para o kit de uma disciplina.',
        'O kit de integridade reúne, para uma disciplina real sua e sem nenhum dado de estudante, os instrumentos do curso: a regra que vale para a etapa, a diretriz com níveis, o modelo de declaração, uma atividade redesenhada e o procedimento diante de suspeita.'),
    'items.1.items.0.paragraph': OBJ,
    **objetivos([
        'Planejar o kit de integridade de uma disciplina.',
        'Verificar a coerência entre a regra da etapa, a diretriz, a declaração, a atividade e o procedimento.',
        'Avaliar o próprio planejamento por critérios objetivos.',
    ]),
    'items.3.items.0.heading': 'As cinco peças do kit',
    'items.3.items.0.paragraph': '<p>Cada peça vem de uma lição do curso. Abra cada item:</p>',
    'items.4.items.0.description': d(
        'A regra que vale para a etapa e a idade da turma: arts. 21 a 23 da Resolução e idade mínima nos termos de uso do assistente.',
        'Vem da lição As Regras do Jogo.'),
    'items.4.items.1.description': d(
        'O nível de uso de cada atividade, com exemplos do permitido e do proibido, como declarar, dados que nunca vão para a IA, o que acontece em caso de dúvida, canal para perguntas, data e versão.',
        'Vem da lição Diretriz de Uso da Turma.'),
    'items.4.items.2.description': d(
        'Opção "não usei"; ferramenta e versão; data; finalidade; como foi usada; o que foi conferido; responsabilidade autoral.',
        'Vem da lição Declaração de Uso e Citação de IA.'),
    'items.4.items.3.description': d(
        'Uma atividade com mudança estrutural: muda o que se entrega e como se verifica, com evidências de processo e um momento em ambiente seguro.',
        'Vem da lição Redesenho de Avaliações.'),
    'items.4.items.4.description': d(
        'Seis passos, do registro dos fatos ao direito de recurso, sem detector como prova.',
        'Vem da lição Diante da Suspeita.'),
    'items.5.items.0.paragraph': 'A coerência entre as peças é o que lhes dá força. Uma diretriz que permite o nível 3 sem pedir declaração deixa o uso invisível; uma atividade redesenhada sem nível declarado confunde o estudante; um procedimento que aceita o detector como prova anula a diretriz.',
    'items.6.items.0.title': 'Atividade integradora: kit de integridade',
    'items.6.items.0.description': '<p>6 minutos para planejar e 4 para a autoavaliação. Escreva o kit num documento seu, sem nenhum dado de estudante.</p>',
    'items.6.items.1.title': 'Antes de comunicar à turma',
    'items.6.items.1.description': '<p>Confira as peças em conjunto antes de comunicá-las à turma: a coerência entre elas é o que dá força ao kit.</p>',
    'items.6.items.2.title': 'Disciplina e turma',
    'items.6.items.2.description': '<p>Escolha uma disciplina e anote a etapa e a idade da turma.</p>',
    'items.6.items.3.title': 'Três atividades e seus níveis',
    'items.6.items.3.description': '<p>Liste três atividades e atribua um nível da AI Assessment Scale a cada uma.</p>',
    'items.6.items.4.title': 'Campos da declaração',
    'items.6.items.4.description': '<p>Indique os campos do modelo de declaração, incluindo a opção "não usei".</p>',
    'items.6.items.5.title': 'Uma atividade redesenhada',
    'items.6.items.5.description': '<p>Escolha uma atividade para redesenhar e descreva a mudança estrutural.</p>',
    'items.6.items.6.title': 'Procedimento diante de suspeita',
    'items.6.items.6.description': '<p>Escreva, em tópicos, o procedimento diante de suspeita, sem detector como prova.</p>',
    'items.6.items.7.title': 'Autoavaliação',
    'items.6.items.7.description': '<p>Avalie o kit pelos sete critérios logo abaixo e marque cada um na atividade de autoavaliação.</p>',
    'items.7.items.0.heading': 'Os sete critérios do kit',
    'items.7.items.0.paragraph': '<ul><li>Etapa e faixa etária conferidas (arts. 21 a 23; termos de uso).</li><li>Nível de uso por atividade.</li><li>Declaração com opção "não usei".</li><li>Uma atividade com mudança estrutural.</li><li>Procedimento sem detector como prova.</li><li>Nenhum dado pessoal de estudante.</li><li>Nota de uso de IA no próprio kit, se houver (art. 14, § 2º).</li></ul>',
    'items.8.items.0.title': 'Revisão: quais são os sete critérios de avaliação do kit de integridade? Marque todos.',
    'items.8.items.0.feedbackCorrect': 'Correto: os sete itens são os critérios. Para cada um não atendido, proponha a correção antes de comunicar o kit.',
    'items.8.items.0.feedbackIncorrect': 'Ainda não: os sete itens listados são os critérios do kit. Marque todos.',
    'items.9.items.0.paragraph': 'Recomenda-se revisar a diretriz a cada período letivo e sempre que a instituição ou a rede publicar sua política, o que deve ocorrer até novembro de 2027.',
    'items.10.items.0.paragraph': p(
        'O curso preparou você para orientar o uso de inteligência artificial em contexto acadêmico sem recorrer à lógica de "detectar e punir": dizendo com clareza o que é permitido em cada atividade, pedindo transparência por meio da declaração, redesenhando avaliações para que a aprendizagem continue verificável e respondendo à suspeita com um procedimento justo, nos termos da Resolução CNE/CP nº 1/2026.',
        'Como aprofundamento, o curso Hands-on deste assunto conduz a escrita dos quatro instrumentos com materiais fictícios e gabaritos, até o kit completo de uma disciplina. Na trilha de Fundamentos de IA para educadores, o curso seguinte trata dos dados de estudantes e da política de uso de IA da rede de ensino.'),
}

# ---------------------------------------------------------------- L09 Quiz (campos sem entidades HTML)
M[9] = {
    'items.11.feedbackCorrect': 'Correto. A diretriz precisa dizer o nível de uso por atividade e como declarar o uso. Cronograma, nota máxima e ferramenta preferida não estão entre os oito itens mínimos.',
    'items.11.feedbackIncorrect': 'Incorreto. Dos itens listados, só dois estão entre os oito mínimos: nível de uso por atividade e como declarar o uso. Cronograma, nota máxima e ferramenta preferida não fazem parte da lista.',
    'items.14.title': 'O documento nacional central para normas de integridade, proteção de dados e uso de IA na educação é a Resolução CNE/CP nº 1, de 11 de novembro de __________ (informe o ano, com quatro algarismos).',
    'items.14.answers.0.title': '2026',
    'items.14.feedbackCorrect': 'Correto. A Resolução CNE/CP nº 1/2026, de 11 de novembro de 2026, é o documento central do curso.',
    'items.14.feedbackIncorrect': 'Incorreto. A resposta é 2026: Resolução CNE/CP nº 1, de 11 de novembro de 2026.',
    'items.15.feedbackCorrect': 'Correto. Como a diretriz já informa data e versão, canal para perguntas e o que acontece em caso de dúvida, faltam o nível de uso por atividade e exemplos do permitido e do proibido.',
    'items.15.feedbackIncorrect': 'Incorreto. Data e versão, canal para perguntas e o procedimento em caso de dúvida já estão na diretriz descrita. Faltam o nível de uso por atividade e exemplos do permitido e do proibido.',
    'items.17.title': 'Verdadeiro ou falso: a Resolução permite usar o resultado de um detector de IA como fundamento único para aplicar sanção acadêmica.',
    'items.17.answers.0.title': 'Verdadeiro',
    'items.17.answers.0.feedback': 'Incorreto. A afirmação é falsa: o art. 41, X, veda a sanção fundada exclusivamente em resultado de detector. A decisão considera o conjunto das evidências.',
    'items.17.answers.1.title': 'Falso',
    'items.17.answers.1.feedback': 'Correto. A afirmação é falsa: detectores são só elemento auxiliar (art. 40, § 1º, IX), e a sanção fundada exclusivamente neles é vedada (art. 41, X).',
    'items.19.answers.0.matchTitle': 'Mudança estrutural: evidências produzidas em sala',
    'items.19.answers.1.matchTitle': 'Mudança estrutural: dados locais da turma',
    'items.19.answers.2.matchTitle': 'Mudança discursiva: proibição escrita',
    'items.19.answers.3.matchTitle': 'Mudança discursiva: apelo à honestidade',
    'items.21.title': 'Verdadeiro ou falso: o redesenho das avaliações busca tornar a aprendizagem verificável, em vez de impedir o uso de IA.',
    'items.21.answers.0.title': 'Verdadeiro',
    'items.21.answers.0.feedback': 'Correto. Nenhuma atividade é à prova de IA: o objetivo do redesenho é tornar a aprendizagem verificável.',
    'items.21.answers.1.title': 'Falso',
    'items.21.answers.1.feedback': 'Incorreto. A afirmação é verdadeira: o redesenho não pretende impedir o uso, mas tornar a aprendizagem verificável, com evidências de processo e momentos em ambiente seguro.',
    'items.23.title': 'Verdadeiro ou falso: autoplágio ocorre quando uma pessoa publica textos já publicados por ela mesma sem referência à publicação anterior.',
    'items.23.answers.0.title': 'Falso',
    'items.23.answers.0.feedback': 'Incorreto. A afirmação é verdadeira: é a definição da Portaria CNPq nº 2.664/2026, art. 5º, II.',
    'items.23.answers.1.title': 'Verdadeiro',
    'items.23.answers.1.feedback': 'Correto. É a definição da Portaria CNPq nº 2.664/2026, art. 5º, II.',
}


if __name__ == '__main__':
    pasta = AQUI / 'essentials' / 'revisao_textos'
    pasta.mkdir(parents=True, exist_ok=True)
    total = 0
    curso = json.loads((AQUI / 'essentials' / 'cursoIntegridadeEssentials.json').read_text(encoding='utf-8'))
    licoes = sorted(curso['course']['lessons'], key=lambda l: l['position'])
    for n, mapa in M.items():
        for k in list(mapa):
            no = licoes[n - 1]
            for parte in k.split('.'):
                no = no[int(parte)] if parte.isdigit() else no[parte]
            if no == mapa[k]:
                del mapa[k]
        (pasta / f'L{n:02d}.json').write_text(json.dumps(mapa, ensure_ascii=False, indent=1), encoding='utf-8')
        total += len(mapa)
    print('mapas essentials:', total, 'campos')
