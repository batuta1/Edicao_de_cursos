# Roteiros de insercao - Claude Code no VSCode - Hands On
# Ordem: em cada licao, de baixo para cima, para que as posicoes sejam as do curso_base.json.
# Gera um JSON por etapa em roteiros/ (python roteiros.py)
import json, pathlib
R = []

# --- e01: Licao 3 (pos 2), depois de "Como saber que terminou" [18] e antes do Continue [19]:
# checklist do Modulo 5 (tela 5.10). Sem trava: o bloco seguinte ja e um Continue existente.
R.append({"licao": 2, "posicao": 19, "blocos": [
  {"modelo": "html-html-inline.json", "settings": {"width": "0"}, "itens": [{"srcdoc": "@arquivo:../../html/v_l3_checklist.html"}]},
]})

# --- e02: Licao 3, depois do "deu certo" da caca ao bug [9]: checkpoint do Modulo 4 do roteiro
R.append({"licao": 2, "posicao": 10, "blocos": [
  {"modelo": "knowledgecheck-knowledgecheck-multiple-choice.json", "itens": [{
    "title": "Você quer que o Claude diagnostique um bug lógico na função processar_notas(). Qual destes prompts dá a ele o que precisa para achar a causa?",
    "answers": [
      {"title": "Meu código está com erro. Pode ajudar?", "correct": False,
       "feedback": "Não. Falta tudo o que importa: o input usado, o resultado esperado e o resultado obtido. O Claude teria de adivinhar qual é o erro."},
      {"title": "A função processar_notas() retornou (6.5, 2) quando passei a lista [5, 6, 7, 8]. Esperava (6.5, 3). Analise o notas.py aberto e aponte a causa. Não corrija ainda.", "correct": True,
       "feedback": "Correto. Ele traz o input, o esperado e o obtido, e limita o pedido ao diagnóstico. Assim você confere o raciocínio do Claude antes de autorizar qualquer mudança."},
      {"title": "Tem um bug. Corrija tudo.", "correct": False,
       "feedback": "Não. Além de não descrever o bug, pede a correção sem diagnóstico. Você perderia a chance de entender o erro e de revisar a causa antes."},
      {"title": "O código não funciona. Reescreva a função do zero.", "correct": False,
       "feedback": "Não. Reescrever tudo esconde a causa do bug e troca um código que você conhece por outro que ainda precisa revisar inteiro."}]}]},
]})

# --- e03: Licao 2 (pos 1), depois do "deu certo" da refatoracao [23] e da curiosidade [24]: checkpoint do Modulo 3
R.append({"licao": 1, "posicao": 25, "blocos": [
  {"modelo": "knowledgecheck-knowledgecheck-multiple-choice.json", "itens": [{
    "title": "No modo Manual, o Claude mostrou o diff com nomes novos, type hints e uma docstring, e o painel pede sua aprovação. Qual afirmação está correta?",
    "answers": [
      {"title": "Nada foi aplicado ainda: você pode rejeitar e pedir uma nova proposta com outros parâmetros.", "correct": True,
       "feedback": "Correto. No modo Manual, a mudança só entra no arquivo depois da sua aprovação. Rejeitar e reformular o pedido faz parte do ciclo de refatoração."},
      {"title": "As mudanças já estão gravadas no arquivo desde que o diff apareceu.", "correct": False,
       "feedback": "Não. O diff é uma proposta. No modo Manual, nada muda no arquivo até você aprovar."},
      {"title": "Os type hints mudam o comportamento da função quando ela roda, então é preciso testar tudo de novo antes de aprovar.", "correct": False,
       "feedback": "Não. Type hints são anotações sobre o tipo de dado esperado e não mudam a execução. Testar depois de refatorar é bom hábito, mas não por causa deles."},
      {"title": "Se você rejeitar, precisa recomeçar a oficina com um arquivo novo.", "correct": False,
       "feedback": "Não. Rejeitar só descarta aquela proposta. O arquivo continua como estava, e você pode pedir outra versão em seguida."}]}]},
]})

# --- e04: Licao 2, depois do "deu certo" da leitura assistida [10]: checkpoint do Modulo 2 (associacao vago x contextualizado)
R.append({"licao": 1, "posicao": 11, "blocos": [
  {"modelo": "text-text-paragraph.json", "itens": [{"paragraph": "<p>Antes de seguir, treine o olhar: quais destes prompts dão contexto suficiente ao Claude?</p>"}]},
  {"modelo": "html-html-inline.json", "settings": {"width": "0"}, "itens": [{"srcdoc": "@arquivo:../../html/v_l2_vago_ou_contexto.html"}]},
]})

# --- e05: Licao 1 (pos 0), depois do "deu certo" da instalacao [16]: checkpoint do Modulo 1, atualizado
# (o roteiro pergunta sobre chave de API; o curso revisado entra com a conta Claude, sem chave)
R.append({"licao": 0, "posicao": 17, "blocos": [
  {"modelo": "knowledgecheck-knowledgecheck-multiple-choice.json", "itens": [{
    "title": "Um colega instalou a extensão Claude Code e, na hora de entrar, pergunta onde gera a chave de API para colar no VS Code. O que você responde?",
    "answers": [
      {"title": "Gere a chave no Claude Console e cole no painel do Claude Code.", "correct": False,
       "feedback": "Não. Com a conta Claude não é preciso criar nem colar chave: o login é concluído no navegador."},
      {"title": "Salve a chave num arquivo .env do projeto para o Claude ler quando precisar.", "correct": False,
       "feedback": "Não. Não é preciso chave para entrar e, se um dia você usar uma, ela é como senha: não vai para arquivo do projeto nem para o Git."},
      {"title": "Não precisa de chave: ele entra com uma conta Claude de plano pago (Pro, Max, Team ou Enterprise) ou com uma conta do Claude Console, e conclui o login no navegador.", "correct": True,
       "feedback": "Correto. Login não é chave de API. A extensão abre a página de autorização no navegador, e a conta precisa de plano pago ou ser uma conta do Console."},
      {"title": "Qualquer conta gratuita do claude.ai serve, basta confirmar o e-mail.", "correct": False,
       "feedback": "Não. O plano gratuito não inclui o Claude Code. É preciso um plano pago ou uma conta do Claude Console."}]}]},
]})

pasta = pathlib.Path(__file__).parent / "roteiros"
pasta.mkdir(exist_ok=True)
for i, r in enumerate(R, 1):
    (pasta / f"e{i:02d}.json").write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(R), "roteiros gravados em", pasta)
