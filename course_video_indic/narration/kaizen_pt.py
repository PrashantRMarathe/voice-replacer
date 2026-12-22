"""kaizen in Portuguese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Portuguese neural female voice (pt-BR-FranciscaNeural).

  bash tools/build_hindi.sh kaizen_pt --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "kz_pt"
NAME = "kaizen_pt"
LANG = "pt"
VOICE = "pt-BR-FranciscaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Portuguese script for the voice. Longest first.
SPOKEN = {
    "Low Cost Automation": "lôu cóst ótomêichon",
    "Kaizen": "Káizen",
    "Gemba": "Guêmba",
    "Check": "tchéc",
    "Plan": "plén",
    "PDCA": "pê dê cê á",
    "SDCA": "ésse dê cê á",
    "ECRS": "é cê érre ésse",
    "TAKT": "táct",
    "SOP": "ésse ó pê",
    "Act": "éct",
    "Do": "dú",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Cada monitor na linha do Suresh era virado duas vezes. Para baixo, depois para cima. "
    "Ninguém perguntava por quê. Sempre foi assim. Já viu isso? Nesta aula, você vai aprender "
    "Kaizen, melhoria contínua. Vai ver como mudanças pequenas e testadas, feitas por quem "
    "faz o trabalho, geram grandes resultados. Vamos seguir Suresh, líder de linha na "
    "montagem de monitores."
)
OUTRO_SCRIPT = (
    "Então, três coisas para lembrar. Kaizen é um hábito diário, não um evento isolado. Teste "
    "pequeno, meça com honestidade, e confira que nada mais piorou. E padronize cada ganho, "
    "para ser o ponto de partida do próximo. Sua ação desta semana: pergunte a um operador o "
    "que dificulta o trabalho, e teste uma pequena correção. Ótimo trabalho nesta aula. A "
    "seguir, você vai aprender Low Cost Automation."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Kaizen Means",
        "points": [("Change for the better", "mudar para melhor"),
                   ("Many small, disciplined changes", "muitas mudanças pequenas"),
                   ("Made by the people closest to the work", "feitas pelas pessoas")],
        "example": "Suresh's line: two flips of every monitor, every unit, every shift.",
        "example_cue": "Na linha do Suresh",
        "script": "Kaizen é uma palavra japonesa que significa mudar para melhor. Na fábrica, é melhoria "
                  "contínua com muitas mudanças pequenas. Elas são feitas pelas pessoas mais perto do "
                  "trabalho, todo dia. Não um grande projeto por ano. Na linha do Suresh, cada monitor era "
                  "virado duas vezes, em todo turno. São milhares de levantamentos pesados por semana. "
                  "Então, o que faz de uma melhoria um Kaizen?",
    },
    {
        "key": "p02", "num": 2, "title": "What Makes It Kaizen",
        "points": [("Continuous and people-driven", "É contínuo"),
                   ("Starts at the gemba", "Começa no Gemba"),
                   ("Low cost first, backed by data", "Testa primeiro"),
                   ("Ends in a new standard", "E termina")],
        "example": "Each improved standard is the baseline for the next Kaizen.",
        "example_cue": "Aí o ciclo",
        "script": "Algumas coisas o diferenciam. É contínuo, e movido pelas pessoas, não só pelos "
                  "engenheiros. Começa no Gemba, com o que você realmente vê. Testa primeiro ideias de "
                  "baixo custo, e confere os resultados com dados. E termina num novo padrão, o melhor "
                  "método que você conhece hoje. Aí o ciclo recomeça, a partir dessa nova base. Que "
                  "mentalidade isso exige?",
    },
    {
        "key": "p03", "num": 3, "title": "The Kaizen Mindset",
        "points": [("Every process can improve", "Todo processo pode"),
                   ("Problems are for learning, not blame", "Problemas são"),
                   ("Creativity before capital", "criatividade antes de capital")],
        "example": "“We've always flipped it” is exactly the sentence Kaizen questions.",
        "example_cue": "Sempre fizemos",
        "script": "Começa com uma crença. Todo processo pode melhorar, até um bom. Problemas são chances de "
                  "aprender, não motivo para culpar alguém. Vá e veja antes de decidir. E use criatividade "
                  "antes de capital. Uma marca de fita muitas vezes vence uma máquina nova. Sempre fizemos "
                  "assim é exatamente a frase que o Kaizen questiona. Quando você ouviu isso na sua linha?",
    },
    {
        "key": "p04", "num": 4, "title": "Types of Kaizen",
        "points": [("Daily Kaizen: minutes to days", "O Kaizen diário"),
                   ("Point Kaizen: one specific loss", "O Kaizen pontual"),
                   ("Kaizen event: three to five days", "Um evento Kaizen"),
                   ("System Kaizen: end-to-end flow", "O Kaizen de sistema")],
        "example": "The double flip: a point Kaizen, owned by Suresh's own team.",
        "example_cue": "A virada dupla",
        "script": "O Kaizen tem tamanhos diferentes. O Kaizen diário é pequeno e local, como aproximar uma "
                  "ferramenta. O Kaizen pontual ataca uma perda específica, em horas ou dias. Um evento "
                  "Kaizen reúne uma equipe multifuncional por três a cinco dias. O Kaizen de sistema "
                  "corrige o fluxo entre áreas, em semanas. A virada dupla foi um Kaizen pontual, da "
                  "própria equipe do Suresh. Qual tamanho resolve sua maior dor?",
    },
    {
        "key": "p05", "num": 5, "title": "Kaizen Runs on PDCA",
        "points": [("Plan: observe, define, find the cause", "Plan é"),
                   ("Do: a small, safe trial", "Do é"),
                   ("Check: compare with the baseline", "Check é"),
                   ("Act: standardize, or learn and repeat", "Act é")],
        "example": "SDCA holds the standard. PDCA improves it.",
        "example_cue": "Seu gêmeo",
        "script": "Todo Kaizen segue o PDCA. Plan é observar, definir a lacuna e achar a causa. Do é um "
                  "teste pequeno e seguro. Check é comparar o resultado com a base e a meta. Act é "
                  "padronizar, ou aprender e tentar de novo. Seu gêmeo é o SDCA, que mantém o padrão "
                  "estável. Equipes fortes alternam entre os dois. Sem PDCA, uma ideia é só uma mudança não "
                  "testada. Por onde começar?",
    },
    {
        "key": "p06", "num": 6, "title": "See It at the Gemba",
        "points": [("Watch the work as it really is", "Observe o trabalho"),
                   ("Count walking, reaching, flipping", "Conte as caminhadas"),
                   ("Ask what makes the job hard", "Pergunte aos operadores")],
        "example": "Flip face down to fit the stand, flip face up to test. Two lifts of a 6 kg monitor.",
        "example_cue": "A equipe do Suresh viu",
        "script": "No Gemba, claro. Observe o trabalho como ele é, não como o SOP diz. Conte as caminhadas, "
                  "os alcances, as buscas e os levantamentos. Pergunte aos operadores o que dificulta o "
                  "trabalho. A equipe do Suresh viu na hora. Cada monitor ia de face para baixo para "
                  "encaixar a base, depois para cima para o teste. Dois levantamentos de um monitor de seis "
                  "quilos, toda vez. O que você anotaria?",
    },
    {
        "key": "p07", "num": 7, "title": "Define the Problem",
        "points": [("Symptom, then the facts", "Comece pelo sintoma"),
                   ("Measure the loss", "Meça a perda"),
                   ("A target with a deadline", "Defina uma meta")],
        "example": "Cycle 38 s vs 35 s TAKT. 2 flips per unit. 15 panel scratches per 1,000.",
        "example_cue": "Os fatos do Suresh",
        "script": "Comece pelo sintoma. A linha não bateu a meta por hora. Depois, levante os fatos. Meça a "
                  "perda, e separe fatos de opiniões. Os fatos do Suresh eram claros. O tempo de ciclo era "
                  "trinta e oito segundos, contra um TAKT de trinta e cinco. Cada virada podia riscar a "
                  "tela, e quinze painéis em mil saíam riscados. Defina uma meta com prazo, sem a solução. "
                  "Qual seria sua meta?",
    },
    {
        "key": "p08", "num": 8, "title": "Generate Ideas",
        "points": [("Ask the operators first", "Pergunte primeiro aos operadores"),
                   ("Use ECRS", "Use ECRS"),
                   ("Look at other lines", "Olhe outras linhas")],
        "example": "Leela, an operator: “Why not fit the stand while the monitor's still in its tray?”",
        "example_cue": "Leela, operadora",
        "script": "Agora gere ideias, e muitas. Pergunte primeiro aos operadores. O que dificulta este "
                  "trabalho? O que eliminaria um passo? Use ECRS, eliminar, combinar, reorganizar e "
                  "simplificar. Olhe outras linhas, e outras indústrias também. Leela, operadora do turno "
                  "da noite, teve a melhor ideia. Por que não encaixar a base com o monitor ainda virado, "
                  "na bandeja? Por que ninguém perguntou a ela antes?",
    },
    {
        "key": "p09", "num": 9, "title": "Choose the Idea",
        "points": [("Safety and quality are gates", "Segurança e qualidade"),
                   ("Score impact, ease, cost, speed", "Depois pontue"),
                   ("It must fix a verified cause", "E a ideia deve")],
        "example": "Leela's idea: high on impact, ease and cost. It won.",
        "example_cue": "A ideia da Leela",
        "script": "Escolha com uma pontuação simples. Segurança e qualidade são filtros. Se falhar, a ideia "
                  "sai, seja qual for a nota. Depois pontue impacto, facilidade, custo e rapidez, com pesos "
                  "combinados. E a ideia deve atacar uma causa verificada. Deve ser simples para todos "
                  "seguirem. A ideia da Leela pontuou alto em impacto, facilidade e custo. Venceu fácil. "
                  "Como testar?",
    },
    {
        "key": "p10", "num": 10, "title": "Trial It Small",
        "points": [("A hypothesis and a scope", "Escreva uma hipótese"),
                   ("Same measures as the baseline", "Meça do mesmo jeito"),
                   ("Watch the people, not just the numbers", "Observe os operadores")],
        "example": "One station, one shift: re-sequenced steps and a foam pad in the tray. Cost: almost "
                   "nothing.",
        "example_cue": "O teste do Suresh",
        "script": "Primeiro, pequeno e seguro. Escreva uma hipótese. Se encaixarmos a base na bandeja, as "
                  "duas viradas somem. Defina o escopo, um posto e um turno. Meça do mesmo jeito que mediu "
                  "a base. Observe os operadores, não só os números. O teste do Suresh rodou num posto, por "
                  "um turno. Usou uma sequência nova e uma espuma na bandeja. Quase não custou nada. O que "
                  "aconteceu?",
    },
    {
        "key": "p11", "num": 11, "title": "Check the Results",
        "points": [("Cycle time: 38 s down to 33 s", "O tempo de ciclo caiu"),
                   ("Flips per unit: 2 down to 0", "As duas viradas"),
                   ("Scratches: 15 down to 3 per 1,000", "Os riscos caíram"),
                   ("Nothing else got worse", "nada mais piorou")],
        "example": "Balanced rule: the target improves, and safety, quality and delivery don't suffer.",
        "example_cue": "Essa é a regra do equilíbrio",
        "script": "O tempo de ciclo caiu para trinta e três segundos, dentro do TAKT. As duas viradas "
                  "sumiram. Os riscos caíram de quinze para três por mil. E a equipe conferiu que nada mais "
                  "piorou. Testes, segurança e o próximo posto se mantiveram. Os operadores sentiram a "
                  "diferença nas costas até o almoço. Essa é a regra do equilíbrio. Melhorar um número "
                  "piorando outro não é Kaizen. Mas como saber se vai durar?",
    },
    {
        "key": "p12", "num": 12, "title": "Measure Honestly",
        "points": [("Same definitions, before and after", "Use as mesmas definições"),
                   ("Count good output, not gross", "Conte a produção boa"),
                   ("Check again at 30, 60, 90 days", "confira de novo")],
        "example": "Day 30: still 33 s. Day 90: still 33 s, and 3 scratches per 1,000.",
        "example_cue": "Suresh conferiu",
        "script": "Meça com honestidade. Use as mesmas definições antes e depois. Conte a produção boa, não "
                  "a bruta. Mostre a mudança real, não só um percentual. E confira se outra coisa, como um "
                  "mix de modelos mais fácil, não causou isso. Depois confira de novo aos trinta, sessenta "
                  "e noventa dias. Suresh conferiu no dia trinta, e de novo aos noventa. Ainda trinta e "
                  "três segundos. O que fixa isso?",
    },
    {
        "key": "p13", "num": 13, "title": "Standardize the Gain",
        "points": [("Update the SOP and standard work", "Atualize o SOP"),
                   ("Train everyone, remove the old way", "Treine cada operador"),
                   ("Name an owner and audit it", "Nomeie um dono")],
        "example": "The old flip instructions were removed from every station the same week.",
        "example_cue": "Suresh tirou",
        "script": "Um Kaizen só termina quando vira o padrão. Atualize o SOP e o trabalho padronizado. "
                  "Treine cada operador, e confirme que entendeu. Retire o método antigo, para ninguém "
                  "voltar a ele. Nomeie um dono, e audite. Suresh tirou as instruções da virada de todos os "
                  "postos, na mesma semana. O novo método virou a base. E a base é onde começa o próximo "
                  "Kaizen. Como manter as ideias chegando?",
    },
    {
        "key": "p14", "num": 14, "title": "Make It a Habit",
        "points": [("A visible idea board", "Um quadro de ideias visível"),
                   ("Quick replies to every idea", "Responda cada ideia"),
                   ("Recognize the people", "Reconheça")],
        "example": "Suresh's team: 40 ideas in 3 months, 27 tested, 19 standardized.",
        "example_cue": "Em três meses",
        "script": "Faça do Kaizen um hábito diário. Um quadro de ideias visível mostra que as ideias "
                  "importam. Responda cada ideia em uma semana, mesmo quando a resposta é não. Reconheça as "
                  "pessoas, não só a economia. E revise o fluxo de ideias toda semana. Em três meses, a "
                  "equipe do Suresh registrou quarenta ideias. Testou vinte e sete, e padronizou dezenove. "
                  "O que aconteceria na sua linha?",
    },
    {
        "key": "p15", "num": 15, "title": "Start Tomorrow",
        "points": [("Pick one recurring pain", "Escolha uma dor recorrente"),
                   ("Watch ten cycles, talk to the team", "Observe dez ciclos"),
                   ("Test the smallest safe fix", "teste a menor")],
        "example": "Kaizen = small improvements × disciplined repetition × ownership.",
        "example_cue": "Pequenas melhorias",
        "script": "Veja como começar amanhã. Escolha uma dor recorrente na sua linha. Observe dez ciclos, e "
                  "meça a perda. Converse com quem faz o trabalho, e defina uma meta mensurável. Depois "
                  "teste a menor correção segura possível. Se funcionar, padronize. Pequenas melhorias, "
                  "repetidas com disciplina, por quem é dono delas. É assim que linhas comuns viram ótimas. "
                  "Quem você vai perguntar primeiro?",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Change for the better", "icon": "chartUp", "with": 0},
        {"label": "Small steps", "icon": "sequence", "with": 1},
        {"label": "By the team", "icon": "person", "tone": "good", "with": 2}],
        "then": {"type": "stat", "value": 2, "icon": "weight", "label": "flips of every monitor",
                 "unit": "every unit, every shift", "with": "example"}},
    "p02": {"type": "icons", "items": [
        {"label": "Continuous", "icon": "sequence", "with": 0},
        {"label": "Gemba-based", "icon": "walk", "with": 1},
        {"label": "Low cost, data", "icon": "scale", "with": 2},
        {"label": "New standard", "icon": "clipboard", "tone": "good", "with": 3}]},
    "p03": {"type": "versus", "items": [
        {"label": "“We've always done it”", "sub": "Accept the loss", "icon": "cross", "tone": "bad", "with": "example"},
        {"label": "“Every process can improve”", "sub": "Kaizen", "icon": "check", "tone": "good", "with": 0}]},
    "p04": {"type": "ladder", "top": "BIGGEST", "bottom": "SMALLEST", "items": [
        {"label": "System Kaizen", "sub": "Weeks", "icon": "stack", "with": 3},
        {"label": "Kaizen event", "sub": "3–5 days", "icon": "calendar", "with": 2},
        {"label": "Point Kaizen", "sub": "Hours to days", "icon": "pin", "with": 1},
        {"label": "Daily Kaizen", "sub": "Minutes", "icon": "hand", "with": 0}]},
    "p05": {"type": "flow", "items": [
        {"label": "Plan", "icon": "clipboard", "with": 0},
        {"label": "Do", "icon": "wrench", "with": 1},
        {"label": "Check", "icon": "search", "with": 2},
        {"label": "Act", "icon": "check", "tone": "good", "with": 3}]},
    "p06": {"type": "flow", "items": [
        {"label": "Face down: fit stand", "icon": "weight", "tone": "bad", "with": "example"},
        {"label": "Face up: test", "icon": "weight", "tone": "bad", "with": "example"},
        {"label": "Two 6 kg lifts", "icon": "warning", "tone": "bad", "with": "example"}]},
    "p07": {"type": "bars", "label": "TAKT", "value": 35, "suffix": " s", "with": "example", "items": [
        {"label": "Cycle time", "value": 38, "tone": "bad", "with": "example"}]},
    "p08": {"type": "icons", "items": [
        {"label": "Ask operators", "icon": "person", "with": 0},
        {"label": "ECRS", "icon": "key", "with": 1},
        {"label": "Other lines", "icon": "search", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Flip twice", "sub": "Today", "icon": "weight", "tone": "bad", "with": "example"},
            {"label": "Fit stand in the tray", "sub": "Leela's idea", "icon": "check", "tone": "good", "with": "example"}]}},
    "p09": {"type": "icons", "with": "example", "items": [
        {"label": "Robot arm", "sub": "Score 2.4", "icon": "gear", "with": "example"},
        {"label": "Lifting aid", "sub": "Score 3.6", "icon": "weight", "with": "example"},
        {"label": "Leela's idea", "sub": "Score 4.7 of 5", "icon": "check", "tone": "good", "with": "example"}]},
    "p10": {"type": "doc", "items": [
        {"label": "Hypothesis: both flips disappear", "icon": "key", "with": 0},
        {"label": "Scope: one station, one shift", "icon": "pin", "with": 0},
        {"label": "Same measures as baseline", "icon": "scale", "with": 1},
        {"label": "Foam pad + new sequence", "icon": "shape", "with": "example"}]},
    "p11": {"type": "compare", "before": {"label": "Before", "value": 15}, "after": {"label": "Trial", "value": 3},
            "unit": "panel scratches per 1,000 monitors", "note": "Cycle 38 s → 33 s · flips 2 → 0", "with": 2},
    "p12": {"type": "timeline", "items": [
        {"label": "Baseline", "sub": "Before", "icon": "clipboard", "with": 0},
        {"label": "Still 33 s", "sub": "Day 30", "icon": "check", "with": "example"},
        {"label": "Still 33 s", "sub": "Day 90", "icon": "check", "tone": "good", "with": "example"}]},
    "p13": {"type": "flow", "items": [
        {"label": "Update SOP", "icon": "clipboard", "with": 0},
        {"label": "Train, remove old way", "icon": "person", "with": 1},
        {"label": "Owner and audit", "icon": "search", "tone": "good", "with": 2}]},
    "p14": {"type": "bars", "label": "", "note": "Suresh's team, first three months", "with": "example", "items": [
        {"label": "Ideas", "value": 40, "with": "example"},
        {"label": "Tested", "value": 27, "with": "example"},
        {"label": "Standardized", "value": 19, "tone": "good", "with": "example"}]},
    "p15": {"type": "steps", "items": [
        {"label": "One recurring pain", "with": 0},
        {"label": "Ten cycles, talk to the team", "with": 1},
        {"label": "Smallest safe fix", "with": 2},
        {"label": "Standardize", "with": "example"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "Which is the best Kaizen problem statement?",
        "options": ["“We need a robot arm on the monitor line”",
                    "“Cycle time is 38 s vs a 35 s TAKT, with 2 flips per unit; reach 35 s in 4 weeks”",
                    "“Operators are too slow”"],
        "correct": 1,
        "explanation": "A good statement has the measured gap, the observed loss and a target with a deadline, "
                       "without naming a solution or blaming people.",
        "q_script": "Teste rápido. Qual é a melhor definição de problema para um Kaizen? Pense uns segundos.",
        "a_script": "É a segunda. Ela tem a lacuna medida, a perda observada e uma meta com prazo. As outras "
                    "são uma solução e uma culpa.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "A trial cuts cycle time by 4 seconds, but operators report shoulder strain. What now?",
        "options": ["Standardize it: the target improved",
                    "Treat it as not yet successful: adapt the method and re-test",
                    "Rotate operators every hour and keep it"],
        "correct": 1,
        "explanation": "The balanced rule: a Kaizen succeeds only if safety, quality and people don't suffer. "
                       "Strain means the method needs changing before it becomes the standard.",
        "q_script": "Mais uma, um cenário. Um teste corta o tempo de ciclo em quatro segundos. Mas os "
                    "operadores relatam dor no ombro. O que a equipe deve fazer? Pense um pouco.",
        "a_script": "Ainda não é um sucesso. Adapte o método e teste de novo. Um Kaizen só vale quando a "
                    "segurança e as pessoas não pagam pelo ganho.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
