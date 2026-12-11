"""Mapas de texto (fase A) do DeepL - Hands On.
Fonte: Pesquisa Conteudo Onda 2/Ementa Completa/deepl-essentials/roteiros/roteiro-articulate-hands-on.md
Gera hands-on/revisao_textos/LNN.json. Uso: python -I mapas_handson.py
"""
import json, pathlib

AQUI = pathlib.Path(__file__).resolve().parent


def p(*partes):
    return ''.join(f'<p>{x}</p>' for x in partes)


def d(a, b):
    return f'<p>{a}</p><p></p><p>{b}</p>'


def kc(b, fbs):
    return {f'items.{b}.items.0.answers.{i}.feedback': f for i, f in enumerate(fbs)}


M = {}

# ---------------------------------------------------------------- L01 Preparação + Oficina 1 + decisão de envio
M[1] = {
    'items.0.items.0.heading': 'Antes de arregaçar as mangas',
    'items.0.items.0.paragraph': p('Em menos de duas horas, você vai traduzir um documento estrangeiro inteiro para o português do Brasil, obrigar o DeepL a usar os termos da casa, pegar os erros que a tradução automática esconde e entregar uma versão revisada com uma nota honesta sobre o que ela é.',
                                   'Aqui você trabalha com um documento de verdade no formato e nas armadilhas, mas fictício no conteúdo: a consulta pública CP-07/2026, de uma agência estrangeira que não existe. Tudo funciona no plano gratuito do DeepL, com conta. Duração: 119 minutos.'),
    'items.1.items.0.paragraph': '<p>Esta lição reúne a preparação, a Oficina 1 e a decisão de envio que abre a Oficina 4. Você vai:</p>',
    'items.2.items.0.paragraph': '<p>Preparar o ambiente: conta, arquivo da CP-07 e anotações.</p>',
    'items.2.items.1.paragraph': '<p>Traduzir as seções 1 e 2 da CP-07 em "Português (Brasil)" e conferir datas e números.</p>',
    'items.2.items.2.paragraph': '<p>Decidir o que pode ir ao DeepL gratuito, antes de enviar qualquer arquivo.</p>',
    'items.2.items.3.paragraph': '<p>Conhecer os dez hábitos que salvam uma tradução.</p>',
    'items.4.items.0.heading': 'O que você precisa ter aberto agora',
    'items.4.items.0.paragraph': '<p>Quatro coisas, antes da primeira oficina:</p>',
    'items.5.items.0.heading': 'A lista',
    'items.5.items.0.paragraph': '<ul><li>O DeepL no navegador (<a href="https://www.deepl.com/pt-BR/translator">deepl.com/pt-BR/translator</a>), com a sua conta gratuita aberta. Se ainda não tem conta, crie uma você mesmo: a tradução de arquivos e o glossário exigem login.</li><li>O arquivo <a href="assets/cp07/cp-07-2026-consulta-publica-en.docx" target="_blank" rel="noopener">cp-07-2026-consulta-publica-en.docx</a> (clique no nome para baixar).</li><li>Um documento de anotações (Word, Google Docs ou bloco de notas).</li><li>Word ou LibreOffice, para abrir o arquivo traduzido na Oficina 4.</li></ul>',
    'items.6.items.0.paragraph': '<p>🔑 <strong>Regra de ouro:</strong> neste curso, só entra no DeepL material do curso. No plano gratuito, o DeepL pode usar o que você cola para treinar os modelos; documento do trabalho, só depois de passar pela decisão de envio da Oficina 4.</p>',
    'items.8.items.0.title': 'Mão na massa: Oficina 1',
    'items.8.items.0.description': '<p>Sete passos em <strong>DeepL &gt; Tradutor &gt; Traduzir texto</strong>, com o título e as seções 1 e 2 da CP-07.</p>',
    'items.8.items.1.description': '<p>Ao final, a tradução em "Português (Brasil)" está nas anotações, com duas diferenças anotadas em relação a "Português" e com a data, o número de notificações e a porcentagem conferidos.</p>',
    'items.8.items.2.description': '<p>Abra <strong>DeepL &gt; Tradutor &gt; Traduzir texto</strong>.</p>',
    'items.9.items.0.paragraph': '<p>💡 <strong>Dica:</strong> "11/04/2026", num documento americano, é mês/dia/ano. A data certa é 4 de novembro de 2026.</p>',
    'items.10.items.0.heading': '🚑 Se travar na Oficina 1',
    'items.10.items.0.paragraph': '<p>Os tropeços mais comuns e o que fazer em cada um:</p>',
    'items.11.items.0.title': 'Apareceu "Verificando se a conexão é segura"',
    **kc(12, [
        'Correto. "Português (Brasil)" alinha o vocabulário ao uso brasileiro: "arquivo", "equipe", "usuário".',
        'Não. "Português" sozinho produz vocabulário de Portugal, como "ficheiro" e "utilizador".',
        'Não. "Detectar idioma" vale para a origem; o destino é você quem escolhe.',
        'Não. O destino em espanhol traduz para o espanhol.',
    ]),
    'items.14.items.0.heading': 'Decisão de envio: o que pode ir ao DeepL gratuito',
    'items.14.items.0.paragraph': '<p>A Oficina 4 traduz o arquivo inteiro da CP-07, mas começa antes do envio: decidir se um texto pode ir. Treine com seis trechos fictícios. A tradução do arquivo vem na próxima lição, logo depois do glossário, porque usa o glossário.</p>',
    'items.15.items.0.heading': 'Classifique os seis trechos',
    'items.15.items.0.paragraph': '<p>Arraste cada trecho para "Pode ir", "Pode ir depois de anonimizar" ou "Não pode ir", sempre pensando no DeepL gratuito.</p>',
    # sorting: o cartão T2 estava na pilha "anonimizar"; passa a ser um caso que é de anonimizar, e o prontuário vai para o gabarito
    'items.16.items.1.title': 'T2. Ofício com nome, CPF e telefone de um servidor, pedindo prazo de entrega.',
    'items.17.items.0.paragraph': '<p>Confira, trecho a trecho. Critério: pelo menos cinco acertos.</p>',
    'items.18.items.0.title': 'T1 e T5: pode ir',
    'items.18.items.0.description': '<p>São textos públicos, sem dados pessoais.</p>',
    'items.18.items.1.title': 'T2 e T4: pode ir depois de anonimizar',
    'items.18.items.1.description': '<p>Troque nome, endereço, CPF e telefone por [NOME], [ENDEREÇO], [CPF], [TELEFONE]. O conteúdo em si não é sigiloso.</p>',
    'items.18.items.2.title': 'T6: pode ir, se a política interna permitir',
    'items.18.items.2.description': '<p>Não há nomes nem dados pessoais; falta só a autorização da instituição para usar o DeepL.</p>',
    'items.18.items.3.title': 'T3: não pode ir',
    'items.18.items.3.description': '<p>Segredo de justiça e menor de idade. Para o Judiciário, a Res. CNJ 615/2025 veda IA externa nesses casos, salvo anonimização na origem.</p>',
    'items.18.items.4.title': 'E um prontuário?',
    'items.18.items.4.description': '<p>"Paciente M. A. S., 58 anos, prontuário 448.213, hipertensão estágio 2, em uso de losartana 50 mg." Não pode ir: é dado de saúde identificável pelo número do prontuário, que identifica a pessoa tanto quanto o nome.</p>',
    'items.18.items.5.title': 'E a CP-07? É fictícia e pública: pode ir',
    'items.18.items.5.description': '<p>É material do curso, sem dado pessoal.</p>',
    'items.19.items.0.paragraph': '<p>⚠️ <strong>Cuidado:</strong> no plano gratuito, o arquivo traduzido não é editável. Anote isso; no Projeto Final você vai montar a versão revisada pela tradução de texto.</p>',
    # KC: "Ambas A e B" não faz sentido sem letras nas alternativas
    'items.20.items.0.answers.1.title': 'Usar "Traduzir texto" seção por seção',
    'items.20.items.0.answers.3.title': 'Esperar o mês seguinte ou usar "Traduzir texto" seção por seção',
    **kc(20, [
        'Não. Esperar o mês seguinte resolve, mas não é a única saída: a tradução de texto continua disponível.',
        'Não. A tradução de texto resolve, mas não é a única saída: no mês seguinte há uma nova tradução de arquivo.',
        'Não. Não existe pedido de arquivo extra no plano gratuito: a cota é de um arquivo por mês.',
        'Correto. As duas saídas valem: a tradução de texto, seção por seção, ou a nova cota no mês seguinte.',
    ]),
    'items.22.items.0.paragraph': '<p>A Parte dos Dez: hábitos que salvam uma tradução. Eles resumem o curso inteiro; volte a eles ao terminar.</p>',
    'items.23.items.0.paragraph': '<p>Escolha sempre o destino "Português (Brasil)"; "Português" sozinho é de Portugal.</p>',
    'items.23.items.1.paragraph': '<p>No app de desktop, Ctrl+C+C (ou ⌘+C+C) traduz o que você copiou; Ctrl+C sozinho não envia nada.</p>',
    'items.23.items.2.paragraph': '<p>No glossário, cadastre o termo no singular: o DeepL flexiona.</p>',
    'items.23.items.3.paragraph': '<p>Termo que não se traduz também vai para o glossário, com origem igual ao destino.</p>',
    'items.23.items.4.paragraph': '<p>PDF digitalizado traduz pior: se existir o original em Word, envie o original.</p>',
    'items.23.items.5.paragraph': '<p>Arquivos em idiomas de origem diferentes, no mesmo lote: não fixe a origem.</p>',
    'items.23.items.6.paragraph': '<p>Data em documento americano é mês/dia/ano. Confira sempre.</p>',
    'items.23.items.7.paragraph': '<p>Em inglês, 1,250 é mil duzentos e cinquenta. Confira os separadores.</p>',
    'items.23.items.8.paragraph': '<p>No plano gratuito, o que você cola pode ser usado para treino: decida antes de colar.</p>',
    'items.23.items.9.paragraph': '<p>Tradução para processo, cartório ou órgão público precisa de tradutor público.</p>',
    'items.24.items.0.paragraph': '<p>Próxima lição: a Oficina 2, o glossário que manda, e logo depois a Oficina 4, a tradução do arquivo inteiro com esse glossário.</p>',
}

# ---------------------------------------------------------------- L02 Oficina 2 + tradução do arquivo (Oficina 4)
M[2] = {
    'items.0.items.0.heading': '🎯 Oficina 2 — O glossário que manda',
    'items.0.items.0.paragraph': p('Na sua instituição, "marketing authorisation holder" se diz "detentor do registro", e o nome da agência estrangeira não se traduz. Se cada tradução escolher um termo, o documento final vira uma colcha de retalhos. Você vai criar um glossário e fazer o DeepL obedecer.'),
    'items.1.items.0.paragraph': '<p>Nesta lição você faz a Oficina 2 e, com o glossário pronto, a tradução do arquivo inteiro da Oficina 4. Você vai:</p>',
    'items.2.items.0.paragraph': '<p>Criar o glossário "CP-07 EN-PTBR" com cinco entradas.</p>',
    'items.2.items.1.paragraph': '<p>Aplicar o glossário na tradução das seções 3 e 4 da CP-07.</p>',
    'items.2.items.2.paragraph': '<p>Conferir se todas as ocorrências saíram como no glossário, inclusive no plural.</p>',
    'items.2.items.3.paragraph': '<p>Traduzir o arquivo inteiro da CP-07 com o glossário, sem perder a formatação.</p>',
    'items.4.items.0.heading': 'Três ideias antes de criar o glossário',
    'items.4.items.0.paragraph': '<p>Vire cada cartão:</p>',
    'items.5.items.0.back.description': 'A lista de termos com a tradução que a casa decidiu usar. O DeepL passa a obedecer a ela em toda tradução com o glossário selecionado.',
    'items.5.items.1.back.description': 'Nomes próprios, como o de um órgão estrangeiro, ficam no original. Eles também entram no glossário, com origem igual ao destino.',
    'items.5.items.2.back.description': 'Sim: basta cadastrar o termo no singular. O DeepL adapta a gramática, então "detentores do registro" está certo.',
    'items.6.items.0.heading': '🧰 O que você vai usar',
    'items.6.items.0.paragraph': '<ul><li>Sua conta DeepL (o glossário exige login).</li><li>As cinco entradas abaixo.</li><li>As seções 3 e 4 da CP-07.</li></ul>',
    'items.7.items.0.title': '👐 Mão na massa: criar o glossário',
    'items.7.items.0.description': '<p>Os passos 1 a 5 criam o glossário; os passos 6 e 7, mais adiante, aplicam e conferem.</p>',
    'items.7.items.1.description': '<p>O glossário "CP-07 EN-PTBR" está criado, com as cinco entradas.</p>',
    'items.7.items.2.description': '<p>Abra <strong>DeepL &gt; Tradutor &gt; Glossários &gt; + Novo glossário</strong>.</p>',
    'items.7.items.3.description': '<p>Escolha "Criar um glossário manualmente" e clique em "Continuar".</p>',
    'items.7.items.6.description': '<p>Clique em "Criar glossário".</p>',
    'items.8.items.0.heading': 'As cinco entradas',
    'items.8.items.0.paragraph': '<p>Origem em inglês (não traduza esta coluna) e destino em "Português (Brasil)". Abra cada uma:</p>',
    'items.9.items.0.description': '<p>Destino: <strong>Northbridge Health Products Authority</strong>. Nome próprio: não se traduz, e por isso a origem é igual ao destino.</p>',
    'items.9.items.1.description': '<p>Destino: <strong>detentor do registro</strong>.</p>',
    'items.9.items.2.description': '<p>Destino: <strong>folheto de informações ao paciente</strong>.</p>',
    'items.9.items.3.description': '<p>Destino: <strong>controlador</strong>.</p>',
    'items.9.items.4.description': '<p>Destino: <strong>documento de consulta pública</strong>.</p>',
    'items.10.items.0.paragraph': '<p>📌 <strong>Não esqueça:</strong> não precisa cadastrar plural. O DeepL adapta a gramática, então "detentores do registro" está certo.</p>',
    'items.12.items.0.title': 'Mão na massa: aplicar e conferir',
    'items.12.items.0.description': '<p>Os passos 6 e 7 da oficina.</p>',
    'items.12.items.1.description': '<p>Todas as ocorrências dos cinco termos saem como no glossário.</p>',
    'items.12.items.2.description': '<p>Volte a <strong>DeepL &gt; Tradutor &gt; Traduzir texto</strong>.</p>',
    'items.12.items.3.description': '<p>Selecione o glossário "CP-07 EN-PTBR" na barra de ferramentas.</p>',
    'items.12.items.4.description': '<p>Cole as seções 3 e 4 da CP-07.</p>',
    **kc(13, [
        'Correto. Basta cadastrar o termo no singular: o DeepL adapta a gramática.',
        'Não. Segundo a ajuda, "não há necessidade de inserir formas no plural".',
        'Não. A adaptação da gramática vale em todos os planos.',
        'Não. Cadastre no singular; o DeepL adapta a forma ao idioma de destino.',
    ]),
    'items.14.items.0.heading': '✅ Deu certo?',
    'items.14.items.0.paragraph': '<p>🏁 <strong>Ponto de controle:</strong> em <strong>DeepL &gt; Tradutor &gt; Traduzir texto</strong>, com o glossário "CP-07 EN-PTBR" selecionado, todas as ocorrências dos cinco termos nas seções 3 e 4 saem como no glossário, inclusive no plural.</p>',
    'items.15.items.0.heading': 'Conforme ou fora do glossário?',
    'items.15.items.0.paragraph': '<p>Quatro trechos de tradução. Arraste cada um para "Conforme o glossário" ou "Fora do glossário".</p>',
    # sorting: os dois nomes da agência estavam nas pilhas trocadas; os textos foram trocados entre os cartões
    'items.16.items.1.title': 'Northbridge Health Products Authority',
    'items.16.items.3.title': 'Autoridade de Produtos de Saúde de Northbridge',
    'items.17.items.0.heading': '🚑 Se travar na Oficina 2',
    'items.17.items.0.paragraph': '<p>Os tropeços mais comuns e o que fazer em cada um:</p>',
    'items.18.items.0.description': '<p>Confira se ele está selecionado e se a combinação é inglês → Português (Brasil).</p>',
    'items.18.items.1.description': '<p>No plano gratuito, a ajuda diz que as entradas ficam guardadas no navegador. Use sempre o mesmo.</p>',
    'items.18.items.2.description': '<p>É o limite do gratuito: 5 entradas por par de idiomas.</p>',
    'items.19.items.0.paragraph': '<p>Quatro regras do glossário para levar ao trabalho:</p>',
    'items.20.items.0.paragraph': '<p>Selecione o glossário antes de colar o texto, e confira que a combinação de idiomas é a mesma da tradução.</p>',
    'items.20.items.1.paragraph': '<p>Cadastre o termo no singular: o DeepL flexiona.</p>',
    'items.20.items.2.paragraph': '<p>Termo que não se traduz também vai para o glossário, com origem igual ao destino.</p>',
    'items.20.items.3.paragraph': '<p>Confira 100% das ocorrências na tradução: o glossário obedece, mas quem confere é você.</p>',
    'items.21.items.0.paragraph': '<p>Próxima lição: a Oficina 3, que pega os erros que a tradução esconde, e o Projeto Final, a versão revisada da CP-07 para a diretoria.</p>',
}

# ---------------------------------------------------------------- L03 Oficina 3 + Projeto Final
M[3] = {
    'items.0.items.0.heading': '🎯 Oficina 3 — Pegue os erros antes do chefe',
    'items.0.items.0.paragraph': p('A tradução parece ótima: fluente, bem pontuada, profissional. É aí que mora o perigo. Uma negação perdida inverte uma obrigação; um número trocado vira manchete. Você vai revisar uma tradução plantada com erros e provar que conferiu.'),
    'items.1.items.0.paragraph': '<p>Nesta lição você faz a Oficina 3 e o Projeto Final. Você vai:</p>',
    'items.2.items.0.paragraph': '<p>Revisar uma tradução plantada com erros, frase a frase, contra o original e o glossário.</p>',
    'items.2.items.1.paragraph': '<p>Passar o texto corrigido no DeepL Write com "Somente correções" e decidir cada alteração.</p>',
    'items.2.items.2.paragraph': '<p>Montar a tabela de pós-edição "Trecho | Problema | Correção".</p>',
    'items.2.items.3.paragraph': '<p>Entregar as seções 4 e 5 da CP-07 revisadas, com a nota de uso.</p>',
    'items.4.items.0.heading': 'Três erros que a fluência esconde',
    'items.4.items.0.paragraph': '<p>Vire cada cartão antes de começar:</p>',
    'items.5.items.0.back.description': '<p>Em inglês, 1,250 é mil duzentos e cinquenta (em português, 1.250). Um número trocado vira manchete.</p>',
    'items.5.items.1.back.description': '<p>Uma negação perdida inverte uma obrigação: "deve exceder" no lugar de "não deve exceder".</p>',
    'items.5.items.2.back.description': '<p>Se um termo do glossário não foi respeitado, corrija e registre na tabela de pós-edição.</p>',
    'items.6.items.0.heading': '🧰 O que você vai usar',
    'items.6.items.0.paragraph': '<ul><li>A tradução para revisar, logo abaixo dos passos. Ela foi escrita pela equipe do curso, imitando uma tradução automática, com seis erros de sentido e um desvio do glossário plantados de propósito.</li><li>O original da CP-07 (preparação) e o glossário da Oficina 2.</li><li><strong>DeepL &gt; Write</strong> (<a href="https://www.deepl.com/pt-BR/write">deepl.com/pt-BR/write</a>).</li></ul>',
    'items.7.items.0.title': '👐 Mão na massa: Oficina 3',
    'items.7.items.0.description': '<p>Seis passos. O gabarito só se abre depois do passo 3.</p>',
    'items.7.items.1.description': '<p>Ao final, sua tabela de pós-edição tem os erros encontrados, e a seção 3 corrigida passou pelo Write.</p>',
    'items.7.items.2.description': '<p>Ponha o original e a tradução lado a lado.</p>',
    'items.7.items.3.description': '<p>Leia frase a frase e procure, nesta ordem: números e datas, negações, frases faltando, nomes próprios, falsos cognatos, termos fora do glossário.</p>',
    'items.7.items.4.description': '<p>Na seção "Pós-edição" das anotações, monte a tabela "Trecho | Problema | Correção".</p>',
    'items.7.items.5.description': '<p>Só agora abra o gabarito e confira.</p>',
    'items.7.items.6.description': '<p>Corrija a seção 3 e cole-a em <strong>DeepL &gt; Write</strong>. Em "Ferramentas de edição", escolha "Somente correções" e ligue "Exibir alterações".</p>',
    'items.7.items.7.description': '<p>Aceite ou recuse cada alteração. Anote uma que você recusou e por quê.</p>',
    'items.8.items.0.heading': 'Gabarito (abra só depois do passo 3)',
    'items.8.items.0.paragraph': '<p>Seis erros de sentido e um desvio do glossário. Cada item traz o que está na tradução e o que é o correto:</p>',
    'items.9.items.0.title': 'Nome próprio traduzido: "Autoridade de Produtos de Saúde de Northbridge"',
    'items.9.items.0.description': '<p>Correto: <strong>Northbridge Health Products Authority</strong>. O glossário manda não traduzir.</p>',
    'items.9.items.1.title': 'Data americana lida como brasileira: "11 de abril de 2026"',
    'items.9.items.1.description': '<p>Correto: <strong>4 de novembro de 2026</strong>. Em documento americano, 11/04/2026 é mês/dia/ano.</p>',
    'items.9.items.2.title': 'Negação perdida: "O folheto deve exceder quatro páginas."',
    'items.9.items.2.description': '<p>Correto: <strong>"O folheto não deve exceder quatro páginas."</strong></p>',
    'items.9.items.3.title': 'Número trocado: "1.520 notificações"',
    'items.9.items.3.description': '<p>Correto: <strong>1.250 notificações</strong>.</p>',
    'items.9.items.4.title': 'Desvio do glossário: "titulares da autorização de comercialização"',
    'items.9.items.4.description': '<p>Correto: <strong>"detentores do registro"</strong> (entrada: marketing authorisation holder → detentor do registro).</p>',
    'items.9.items.5.title': 'Frase omitida: o código QR',
    'items.9.items.5.description': '<p>Falta, no fim da seção 3: <strong>"Os fabricantes podem incluir um código QR com link para um vídeo, mas o folheto impresso deve continuar sendo a principal fonte de informação."</strong></p>',
    'items.10.items.0.paragraph': '<p>⚠️ <strong>Cuidado:</strong> o Write melhora a forma, mas não compara com o original nem conhece o seu glossário. Ele não acharia nenhum dos erros da tabela.</p>',
    'items.11.items.0.title': 'Quais destes erros a sua revisão precisa pegar, porque o DeepL Write não os encontra?',
    'items.11.items.0.answers.0.title': 'Só o número trocado',
    'items.11.items.0.answers.1.title': 'Só o termo fora do glossário',
    'items.11.items.0.answers.2.title': 'Só a negação perdida',
    'items.11.items.0.answers.3.title': 'Os três: número trocado, termo fora do glossário e negação perdida',
    **kc(11, [
        'Não. O número trocado é um deles, mas o Write também não pega o termo fora do glossário nem a negação perdida.',
        'Não. O Write não conhece o glossário, mas também não compara números nem negações com o original.',
        'Não. A negação perdida é um deles, mas o Write também deixa passar o número trocado e o termo fora do glossário.',
        'Correto. O Write não compara com o original nem conhece o glossário: os três erros só aparecem na pós-edição.',
    ]),
    'items.13.items.0.heading': '🎯 Projeto Final — Versão revisada da CP-07/2026 para a diretoria',
    'items.13.items.0.paragraph': '<p>A diretoria quer as seções 4 (dados pessoais) e 5 (como responder) da CP-07 em português do Brasil, revisadas, para decidir se a instituição envia contribuição. Você entrega um documento curto com as duas seções, a tabela do que corrigiu e uma nota dizendo o que aquela tradução é, e o que ela não é.</p>',
    'items.14.items.0.title': '👐 Mão na massa: Projeto Final',
    'items.14.items.0.description': '<p>Seis passos, do envio à nota de uso, sobre as seções 4 e 5 da CP-07.</p>',
    'items.14.items.1.description': '<p>Ao final, o documento tem a nota de uso no topo, as seções 4 e 5 revisadas e a tabela de pós-edição no fim. Confira pelos seis critérios logo abaixo.</p>',
    'items.14.items.2.title': 'Preencha a ficha',
    'items.14.items.2.description': '<p>O documento pode ir? Por qual caminho (texto ou arquivo)? Em qual plano? Destino? Glossário? A tradução vai para algum processo, cartório ou órgão público?</p>',
    'items.14.items.3.title': 'Traduza as seções 4 e 5',
    'items.14.items.3.description': '<p>Em <strong>DeepL &gt; Tradutor &gt; Traduzir texto</strong>, com destino "Português (Brasil)" e o glossário "CP-07 EN-PTBR", traduza as seções 4 e 5.</p>',
    'items.14.items.4.title': 'Pós-edite frase a frase',
    'items.14.items.4.description': '<p>Compare com o original, como na Oficina 3. Atenção especial a "shall", "should" e "may", à data "March 4, 2027" e a "data subject".</p>',
    'items.14.items.5.title': 'Passe no DeepL Write',
    'items.14.items.5.description': '<p>Cole cada seção revisada em <strong>DeepL &gt; Write</strong> com "Somente correções" e decida cada alteração.</p>',
    'items.14.items.6.title': 'Monte o documento final',
    'items.14.items.6.description': '<p>Nota de uso no topo, seções 4 e 5 revisadas e a tabela de pós-edição no fim.</p>',
    'items.14.items.7.title': 'Escreva a nota de uso',
    'items.14.items.7.description': '<p>"Tradução de trabalho feita com DeepL e revisada por [seu nome] em [data]. Não é tradução juramentada e não tem fé pública."</p>',
    'items.15.items.0.description': d('Sim. Ela diz ao leitor o que a tradução é: um trabalho revisado, sem fé pública.', 'Fica no topo do documento, antes das seções.'),
    'items.15.items.1.description': d('Sim. Ela mostra o que foi conferido e corrigido.', 'No Projeto Final, ela vai no fim do documento, com pelo menos três linhas.'),
    'items.15.items.2.description': d('Tradução para processo, cartório ou órgão público precisa de tradutor público: só ela tem fé pública.', 'A versão revisada no DeepL serve para a diretoria decidir, não para juntar aos autos.'),
    'items.16.items.0.paragraph': '<p>🏁 <strong>Como saber que terminou:</strong></p>',
    'items.18.items.0.paragraph': '<p><strong>Conseguiu! E agora?</strong> Você fez o ciclo inteiro: decidiu o que podia ir, traduziu na variante certa, impôs a terminologia, achou os erros que a fluência escondia e entregou uma tradução com nome, data e limites declarados. Nas trilhas de documentos (T7), regulação (R3) e saúde (S3), este é o último curso.</p><p>O próximo passo é repetir o ciclo no primeiro documento estrangeiro de verdade que chegar à sua mesa, começando pela decisão de envio. Guarde o glossário "CP-07 EN-PTBR" como modelo e vá trocando as entradas pelos termos da sua área.</p>',
}

if __name__ == '__main__':
    pasta = AQUI / 'hands-on' / 'revisao_textos'
    pasta.mkdir(parents=True, exist_ok=True)
    total = 0
    for n, mapa in M.items():
        (pasta / f'L{n:02d}.json').write_text(json.dumps(mapa, ensure_ascii=False, indent=1), encoding='utf-8')
        total += len(mapa)
    print('mapas hands-on:', total, 'campos')
