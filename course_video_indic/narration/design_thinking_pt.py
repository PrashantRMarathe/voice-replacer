"""design_thinking in Portuguese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Portuguese neural female voice (pt-BR-FranciscaNeural).

  bash tools/build_hindi.sh design_thinking_pt --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "dt_pt"
NAME = "design_thinking_pt"
LANG = "pt"
VOICE = "pt-BR-FranciscaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Portuguese script for the voice. Longest first.
SPOKEN = {
    "Elimination of Waste": "eliminêichon óv uêist",
    "Design Thinking": "dizáin tínkin",
    "Poka Yoke": "Pôca Iôque",
    "SCAMPER": "scâmper",
    "Kaizen": "Káizen",
    "Gemba": "Guêmba",
    "TAKT": "táct",
    "A3": "á três",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "A linha de embalagem vivia errando a meta. Etiquetas erradas passavam direto. A primeira "
    "ideia foi uma impressora mais rápida, cara. Ninguém tinha perguntado aos embaladores. Já "
    "viu isso? Nesta aula, você vai aprender Design Thinking. Vai ver como entender quem faz "
    "o trabalho, resolver o problema certo e testar ideias barato. Vamos seguir Pooja, "
    "engenheira de melhoria numa fábrica de dispositivos médicos."
)
OUTRO_SCRIPT = (
    "Então, três pontos para lembrar. Comece pelas pessoas que fazem o trabalho, e observe "
    "antes de decidir. Defina a necessidade sem esconder uma solução nela. E teste pequeno, "
    "medindo resultados e se as pessoas usam de verdade. Sua ação desta semana. Observe dez "
    "ciclos de um trabalho difícil e fale com três pessoas que o fazem. Ótimo trabalho nesta "
    "aula. A seguir, você vai aprender Elimination of Waste."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Design Thinking Is",
        "points": [("Start with the people in the process", "começa pelas pessoas"),
                   ("Empathize, define, ideate", "Você tem empatia"),
                   ("Prototype and test, then repeat", "Depois prototipa")],
        "example": "Pooja's packing station: infusion pumps, labels, and packers nobody had asked.",
        "example_cue": "O desafio de Pooja",
        "script": "Design Thinking é um jeito de resolver problemas que começa pelas pessoas do processo. "
                  "Quem faz o trabalho, apoia ou recebe. Você tem empatia, observando o trabalho real. "
                  "Define a necessidade real e gera muitas opções. Depois prototipa algo pequeno, testa e "
                  "aprende. E repete. O desafio de Pooja era o posto de embalagem da bomba de infusão. "
                  "Então, como isso combina com o Lean?",
    },
    {
        "key": "p02", "num": 2, "title": "Design Thinking and Lean",
        "points": [("It doesn't replace Lean tools", "Não substitui A3"),
                   ("It finds the right problem first", "Ajuda você a achar"),
                   ("People adopt what they help design", "As pessoas adotam")],
        "example": "Last year's new packing method lasted two weeks. The packers went back to the old way.",
        "example_cue": "Ano passado",
        "script": "Não substitui A3, Kaizen ou Poka Yoke. Ajuda você a achar o problema certo antes de "
                  "escolher um deles. O Lean elimina desperdício. Design Thinking garante que a mudança "
                  "sirva a pessoas e trabalho reais. E um bônus. As pessoas adotam o que ajudaram a criar. "
                  "Ano passado, um novo método de embalagem durou duas semanas. Depois os embaladores "
                  "voltaram em silêncio ao jeito antigo. Por que isso aconteceu?",
    },
    {
        "key": "p03", "num": 3, "title": "Working Principles",
        "points": [("Observe without assuming", "Observe sem supor"),
                   ("Separate facts from opinions", "Separe fatos"),
                   ("Prototype small before big changes", "Teste ideias pequenas"),
                   ("Measure results and acceptance", "Meça os resultados")],
        "example": "Pooja's rule: “Show me” before “tell me”.",
        "example_cue": "A regra de Pooja",
        "script": "Alguns princípios mantêm você honesto. Observe sem supor que já sabe a resposta. Separe "
                  "fatos de opiniões e de soluções propostas. Trate operadores e equipes de apoio como seus "
                  "usuários. Teste ideias pequenas antes de mudar o processo todo. Meça os resultados e se "
                  "as pessoas aceitam a mudança. A regra de Pooja era simples. Me mostre, antes de me "
                  "contar. Qual destes você mais pula?",
    },
    {
        "key": "p04", "num": 4, "title": "What It Prevents",
        "points": [("Automating a broken process", "Automatizar um processo"),
                   ("Fixing only the visible symptom", "Corrigir só"),
                   ("Solutions people can't follow", "Impor uma solução"),
                   ("Big spending before testing", "gastar muito")],
        "example": "The faster printer: a big spend, on a problem nobody had checked.",
        "example_cue": "A impressora mais rápida",
        "script": "Para quê? Porque evita erros caros. Automatizar um processo quebrado que você não "
                  "entende. Corrigir só o sintoma visível. Impor uma solução que ninguém consegue seguir "
                  "num turno corrido. E gastar muito antes de testar uma única hipótese. A impressora mais "
                  "rápida foi um exemplo perfeito. Gasto alto, num problema que ninguém verificou. Então, "
                  "quais passos você vai seguir?",
    },
    {
        "key": "p05", "num": 5, "title": "Five Stages, One Loop",
        "points": [("Empathize · Define · Ideate", "Empatia pergunta"),
                   ("Prototype · Test", "Prototipar pergunta"),
                   ("Desirable, feasible, viable", "Uma boa resposta é"),
                   ("Move on with evidence, not meetings", "Avance com evidência")],
        "example": "Pooja's gate: no ideas until she had real observations and a baseline.",
        "example_cue": "Pooja criou um filtro",
        "script": "São cinco etapas, e você pode voltar. Empatia pergunta o que o usuário vive. Definir "
                  "pergunta qual problema importa mais. Idear pergunta o que pode resolver. Prototipar "
                  "pergunta como funcionaria. Testar pergunta se gera valor. Uma boa resposta é desejável, "
                  "factível e viável. Avance com evidência, não porque a reunião acabou. Pooja criou um "
                  "filtro. Nada de ideias sem observações. Pronto para observar?",
    },
    {
        "key": "p06", "num": 6, "title": "Empathize at the Gemba",
        "points": [("Observe across shifts", "Observe vários ciclos"),
                   ("Interview after you observe", "Depois faça perguntas abertas"),
                   ("Shadow one role end to end", "Acompanhe uma pessoa"),
                   ("Empathy map: say, think, do, feel", "Um mapa de empatia")],
        "example": "Pooja watched ten cycles on each shift, then spoke with five packers.",
        "example_cue": "Pooja observou",
        "script": "A empatia começa no Gemba. Observe vários ciclos, em turnos normais e corridos. Depois "
                  "faça perguntas abertas, já tendo visto o trabalho. Acompanhe uma pessoa no trabalho "
                  "inteiro, para ver as passagens. Um mapa de empatia ajuda a organizar tudo. O que dizem, "
                  "pensam, fazem e sentem? Pooja observou dez ciclos em cada turno. Depois falou com cinco "
                  "embaladores. O que você acha que ela viu?",
    },
    {
        "key": "p07", "num": 7, "title": "What Pooja Saw",
        "points": [("Walking to fetch labels", "Eles andavam"),
                   ("Two look-alike labels side by side", "Duas etiquetas quase iguais"),
                   ("Waiting for the printer", "a impressora às vezes")],
        "example": "“I'm not slow. I'm searching.” A packer, on the night shift.",
        "example_cue": "Um embalador disse",
        "script": "Não eram embaladores lentos. Eles andavam até uma estante comum para pegar cada "
                  "etiqueta. Duas etiquetas quase iguais ficavam lado a lado. E a impressora às vezes "
                  "parava, então esperavam. Um embalador disse tudo. Não sou lento. Estou procurando. "
                  "Percebe o que falta? Ninguém culpou ninguém. São fatos sobre o trabalho, não sobre as "
                  "pessoas. Como transformar isso num problema que vale resolver?",
    },
    {
        "key": "p08", "num": 8, "title": "Define the Need",
        "points": [("User · need · insight", "usuário, uma necessidade"),
                   ("No solution inside the statement", "Não cita"),
                   ("A baseline you can measure", "Inclua uma base")],
        "example": "Packers need the right label at hand, because look-alike labels and walking cause "
                   "errors. Now: 52 s vs 45 s TAKT, 12 errors per 1,000.",
        "example_cue": "Pooja escreveu",
        "script": "Agora defina a necessidade. Uma boa frase cita um usuário, uma necessidade e um insight. "
                  "Não cita a solução. Pooja escreveu uma frase. Embaladores precisam da etiqueta certa à "
                  "mão, porque etiquetas parecidas e deslocamentos causam erros. Inclua uma base. O posto "
                  "levava cinquenta e dois segundos, contra um TAKT de quarenta e cinco. E doze bombas em "
                  "cada mil tinham erro de etiqueta. Você vê a impressora nessa frase?",
    },
    {
        "key": "p09", "num": 9, "title": "Ideate: Go Wide First",
        "points": [("Brainwrite before you discuss", "brainwriting"),
                   ("Ask “How might we…?”", "como poderíamos"),
                   ("SCAMPER and the waste lens", "Use o SCAMPER")],
        "example": "Pooja's team: 23 ideas in 30 minutes, from packers, quality and stores.",
        "example_cue": "A equipe de Pooja",
        "script": "Agora abra o leque antes de escolher. No brainwriting, cada um escreve sozinho, antes de "
                  "o grupo falar. Assim, a voz mais alta não vence. Pergunte como poderíamos, para virar "
                  "limites em chances. Use o SCAMPER, ou passe pelos oito desperdícios. A equipe de Pooja "
                  "escreveu vinte e três ideias em trinta minutos. Embaladores, qualidade e almoxarifado "
                  "participaram. Como escolher só uma?",
    },
    {
        "key": "p10", "num": 10, "title": "Select With a Scorecard",
        "points": [("Weight each criterion", "Dê peso a cada critério"),
                   ("Rate each concept, add the scores", "Dê nota a cada conceito"),
                   ("Safety and quality are gates", "segurança e qualidade")],
        "example": "Label slots + scan check: 4.15. New printer at the station: 4.10.",
        "example_cue": "As duas melhores",
        "script": "Use uma matriz simples. Dê peso a cada critério, como qualidade, aceitação, impacto, "
                  "viabilidade e custo. Dê nota a cada conceito, de um a cinco. Multiplique e some. Mas "
                  "segurança e qualidade não são só notas. São filtros. Falhou em um, a ideia sai. As duas "
                  "melhores ficaram perto. Encaixes de etiqueta por modelo com leitura, e uma impressora "
                  "nova no posto. Os encaixes venceram, por pouco. O que você testaria primeiro?",
    },
    {
        "key": "p11", "num": 11, "title": "Prototype Small and Cheap",
        "points": [("Paper, cardboard or tape first", "Comece com papel"),
                   ("One station before the line", "Teste um posto"),
                   ("Hours, not months", "se mede em horas")],
        "example": "Cardboard label slots, one per model, taped beside the packer.",
        "example_cue": "O primeiro protótipo de Pooja",
        "script": "Torne a ideia real, o mais barato possível. Comece com papel, papelão ou fita no chão. "
                  "Teste um posto antes da linha toda. Um bom protótipo se mede em horas, não em meses. O "
                  "primeiro protótipo de Pooja foi de papelão. Um encaixe de etiqueta por modelo, colado ao "
                  "lado do embalador, com o leitor à mão. Quase não custou nada. Mas como ela saberia se "
                  "funcionou?",
    },
    {
        "key": "p12", "num": 12, "title": "Plan the Test",
        "points": [("A clear hypothesis", "Escreva uma hipótese"),
                   ("Scope, metrics and comparison", "Defina o escopo"),
                   ("A decision rule agreed up front", "Combine antes uma regra")],
        "example": "Hypothesis: label slots + scan check bring cycle time inside TAKT and cut label errors "
                   "by at least 75%.",
        "example_cue": "A hipótese de Pooja",
        "script": "Planeje o teste antes de começar. Escreva uma hipótese. Se mudarmos isto, esperamos "
                  "aquilo. Defina o escopo, as medidas e com o que vai comparar. Combine antes uma regra de "
                  "decisão. Adotar, adaptar ou parar. A hipótese de Pooja era clara. Os encaixes e a "
                  "leitura levariam o tempo de ciclo para dentro do TAKT. E os erros de etiqueta cairiam "
                  "pelo menos três quartos. O que você acha que aconteceu?",
    },
    {
        "key": "p13", "num": 13, "title": "The Results",
        "points": [("Cycle time: 52 s down to 44 s", "O tempo de ciclo caiu"),
                   ("Good pumps per shift: 500 up to 610", "Bombas boas por turno"),
                   ("Label errors: 12 down to 2 per 1,000", "Erros de etiqueta caíram"),
                   ("Walking: 4 m down to 1.2 m", "O deslocamento caiu")],
        "example": "18 of 20 packers used the new method: 90% adoption.",
        "example_cue": "dezoito de vinte",
        "script": "O teste funcionou, quase todo. O tempo de ciclo caiu de cinquenta e dois para quarenta e "
                  "quatro segundos. Agora dentro do TAKT. Bombas boas por turno subiram de quinhentas para "
                  "seiscentas e dez. Erros de etiqueta caíram de doze para dois por mil. O deslocamento "
                  "caiu mais da metade. E dezoito de vinte embaladores usaram o método. São noventa por "
                  "cento. Pooja deve expandir amanhã?",
    },
    {
        "key": "p14", "num": 14, "title": "Adapt Before You Roll Out",
        "points": [("Not 100% adoption? Find out why", "Dois embaladores"),
                   ("Simplify the hard step, test again", "simplificou essa etapa"),
                   ("Check other factors didn't cause it", "E confira se")],
        "example": "The two packers were left-handed. The slots were on the right. Mirror the layout.",
        "example_cue": "Eles eram canhotos",
        "script": "Ainda não. Dois embaladores não seguiram o método. Então ela perguntou por quê. Eles "
                  "eram canhotos, e os encaixes ficavam à direita. Ela simplificou essa etapa, com um "
                  "layout espelhado, e testou de novo. E confira se outros fatores não causaram o ganho, "
                  "como modelos mais fáceis ou gente extra. Só então padronize. Como você mediria o "
                  "sucesso?",
    },
    {
        "key": "p15", "num": 15, "title": "Measure, Standardize, Start",
        "points": [("Outcome, process, adoption, balance", "Meça o resultado"),
                   ("Standardize, train, review at 30/60/90", "Depois padronize"),
                   ("Start tomorrow: 10 cycles, 3 people", "Comece amanhã")],
        "example": "Pooja's 90-day review: errors held at 2 per 1,000, adoption at 100%.",
        "example_cue": "Aos noventa dias",
        "script": "Meça o resultado, o processo, a adoção e o equilíbrio. Algo piorou, como segurança ou "
                  "custo? Depois padronize, treine todo turno e revise em trinta, sessenta e noventa dias. "
                  "Aos noventa dias, os erros de Pooja seguiam em dois por mil, e todo embalador usava o "
                  "método. Comece amanhã. Observe dez ciclos de um trabalho difícil, fale com três pessoas "
                  "e escreva uma necessidade.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "steps", "items": [
        {"label": "Empathize", "with": 1}, {"label": "Define", "with": 1},
        {"label": "Ideate", "with": 1}, {"label": "Prototype", "with": 2},
        {"label": "Test", "with": 2}]},
    "p02": {"type": "icons", "items": [
        {"label": "Lean tools stay", "icon": "wrench", "with": 0},
        {"label": "Right problem first", "icon": "search", "with": 1},
        {"label": "Owned by the users", "icon": "hand", "tone": "good", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Imposed method", "sub": "Gone in two weeks", "icon": "cross", "tone": "bad", "with": "example"},
            {"label": "Co-designed method", "sub": "People keep it", "icon": "check", "tone": "good", "with": "example"}]}},
    "p03": {"type": "icons", "items": [
        {"label": "Observe", "icon": "search", "with": 0},
        {"label": "Facts first", "icon": "clipboard", "with": 1},
        {"label": "Small trials", "icon": "shape", "with": 2},
        {"label": "Acceptance", "icon": "person", "tone": "good", "with": 3}]},
    "p04": {"type": "icons", "items": [
        {"label": "Automating a mess", "icon": "gear", "tone": "bad", "with": 0},
        {"label": "Symptom only", "icon": "warning", "tone": "bad", "with": 1},
        {"label": "Can't be followed", "icon": "cross", "tone": "bad", "with": 2},
        {"label": "Big spend, no test", "icon": "trash", "tone": "bad", "with": 3}]},
    "p05": {"type": "steps", "items": [
        {"label": "Empathize", "with": 0}, {"label": "Define", "with": 0},
        {"label": "Ideate", "with": 0}, {"label": "Prototype", "with": 1},
        {"label": "Test", "with": 1}],
        "then": {"type": "icons", "with": 2, "items": [
            {"label": "Desirable", "sub": "Users need it", "icon": "person", "with": 2},
            {"label": "Feasible", "sub": "We can do it", "icon": "wrench", "with": 2},
            {"label": "Viable", "sub": "Worth the cost", "icon": "scale", "tone": "good", "with": 2}]}},
    "p06": {"type": "icons", "items": [
        {"label": "Observe", "icon": "search", "with": 0},
        {"label": "Interview", "icon": "person", "with": 1},
        {"label": "Shadow", "icon": "walk", "with": 2},
        {"label": "Say · think · do · feel", "icon": "clipboard", "with": 3}]},
    "p07": {"type": "flow", "items": [
        {"label": "Walk to the rack", "icon": "walk", "tone": "bad", "with": 0},
        {"label": "Look-alike labels", "icon": "label", "tone": "bad", "with": 1},
        {"label": "Wait for the printer", "icon": "clock", "tone": "bad", "with": 2}]},
    "p08": {"type": "doc", "items": [
        {"label": "User: the packers", "icon": "person", "with": 0},
        {"label": "Need: the right label at hand", "icon": "label", "with": "example"},
        {"label": "Insight: look-alikes and walking", "icon": "search", "with": "example"},
        {"label": "Baseline: 52 s vs 45 s, 12 per 1,000", "icon": "chartUp", "with": 2}]},
    "p09": {"type": "icons", "items": [
        {"label": "Brainwriting", "icon": "clipboard", "with": 0},
        {"label": "How might we…?", "icon": "key", "with": 1},
        {"label": "SCAMPER, 8 wastes", "icon": "search", "with": 2}],
        "then": {"type": "stat", "value": 23, "icon": "key", "label": "ideas in 30 minutes",
                 "unit": "packers, quality and stores", "with": "example"}},
    "p10": {"type": "versus", "items": [
        {"label": "New printer", "sub": "Score 4.10 of 5", "icon": "cross", "tone": "bad", "with": "example"},
        {"label": "Label slots + scan check", "sub": "Score 4.15 of 5", "icon": "check", "tone": "good", "with": "example"}]},
    "p11": {"type": "ladder", "top": "CHEAPEST", "bottom": "BIGGEST", "items": [
        {"label": "Paper, cardboard, tape", "icon": "shape", "with": 0},
        {"label": "One-station pilot", "icon": "pin", "with": 1},
        {"label": "Line trial", "icon": "sequence", "with": 1}],
        "then": {"type": "stat", "value": 1, "suffix": " slot per model", "icon": "label", "label": "cardboard, taped by the packer",
                 "unit": "scanner within reach", "with": "example"}},
    "p12": {"type": "flow", "items": [
        {"label": "Hypothesis", "icon": "key", "with": 0},
        {"label": "Scope and metrics", "icon": "clipboard", "with": 1},
        {"label": "Adopt · adapt · stop", "icon": "scale", "tone": "good", "with": 2}]},
    "p13": {"type": "compare", "before": {"label": "Before", "value": 12}, "after": {"label": "Trial", "value": 2},
            "unit": "label errors per 1,000 pumps", "note": "Cycle 52 s → 44 s · 500 → 610 good pumps", "with": 2,
            "then": {"type": "stat", "value": 90, "suffix": "%", "icon": "person", "label": "adoption",
                     "unit": "18 of 20 packers", "with": "example"}},
    "p14": {"type": "flow", "items": [
        {"label": "Ask why", "icon": "person", "with": 0},
        {"label": "Mirror the layout", "icon": "shape", "with": 1},
        {"label": "Check the model mix", "icon": "search", "with": 2},
        {"label": "Then standardize", "icon": "check", "tone": "good", "with": 2}]},
    "p15": {"type": "timeline", "items": [
        {"label": "Standardize, train", "sub": "Day 0", "icon": "clipboard", "with": 1},
        {"label": "Review", "sub": "30 · 60", "icon": "search", "with": 1},
        {"label": "Errors held at 2", "sub": "90 days", "icon": "check", "tone": "good", "with": "example"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "Which is the best Design Thinking challenge statement?",
        "options": ["We need a faster label printer at packing",
                    "Packers need the right label at hand, because look-alike labels and walking cause errors",
                    "Packers must be more careful with labels"],
        "correct": 1,
        "explanation": "It names the user, the need and the insight, without choosing a solution or blaming "
                       "anyone. The others are a solution and a blame.",
        "q_script": "Teste rápido. Qual destas é a melhor frase de desafio? Pense uns segundos.",
        "a_script": "É a segunda. Cita o usuário, a necessidade e o insight. A primeira já é uma solução, e a "
                    "última é só culpa.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "A pilot cuts cycle time, but only 6 of 10 operators use the new method. What next?",
        "options": ["Roll it out: the numbers improved",
                    "Ask the other four why, simplify, and test again",
                    "Make it mandatory and audit daily"],
        "correct": 1,
        "explanation": "Low adoption is evidence too. Find out what makes the method hard for those users, "
                       "improve it, and re-test before you standardize.",
        "q_script": "Mais uma, agora um cenário. Um piloto reduz o tempo de ciclo. Mas só seis de dez "
                    "operadores usam o novo método. O que a equipe deve fazer? Pense um pouco.",
        "a_script": "Pergunte aos quatro por quê, simplifique a parte difícil e teste de novo. Baixa adoção "
                    "também é dado, trate como outro resultado.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
