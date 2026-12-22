"""fmea in Portuguese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Portuguese neural female voice (pt-BR-FranciscaNeural).

  bash tools/build_hindi.sh fmea_pt --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "fm_pt"
NAME = "fmea_pt"
LANG = "pt"
VOICE = "pt-BR-FranciscaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Portuguese script for the voice. Longest first.
SPOKEN = {
    "Gemba": "Guêmba",
    "FMEA": "éfe ême é á",
    "RPN": "érre pê êne",
    "SOP": "ésse ó pê",
    "5G": "cinco gê",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Seis rádios externos voltaram do campo, cheios de água. Em dois, faltava a vedação. Em "
    "quatro, estava torcida. Todos passaram na inspeção final. Já viu isso? Nesta aula, você "
    "vai aprender FMEA, análise de modos e efeitos de falha. Vai ver como achar riscos antes "
    "que cheguem ao cliente, e agir primeiro nos maiores. Vamos seguir Asha, engenheira da "
    "qualidade numa fábrica de telecom."
)
OUTRO_SCRIPT = (
    "Então, três coisas para lembrar. Monte uma cadeia clara, do efeito ao modo de falha até "
    "uma causa que você controla. Pontue com evidências, e nunca deixe o número substituir o "
    "julgamento. E prefira a prevenção, depois prove que funciona antes de reavaliar. Sua "
    "ação desta semana. Escolha uma etapa crítica e escreva a cadeia de falha com sua equipe. "
    "Ótimo trabalho nesta aula. A seguir, você vai aprender Gemba, o lugar real."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What FMEA Is",
        "points": [("How could it fail, and why?", "Ele pergunta como"),
                   ("What would the effect be?", "qual seria o efeito"),
                   ("Act before it reaches the customer", "Aí você age")],
        "example": "Asha's target: the housing gasket on an outdoor 5G small cell.",
        "example_cue": "O alvo da Asha",
        "script": "FMEA é um método de equipe para pensar antes da falha. Ele pergunta como um produto ou "
                  "processo pode falhar, e por quê. Pergunta qual seria o efeito, e que controles você tem "
                  "hoje. Aí você age, antes que a falha chegue ao cliente. Isso é qualidade embutida, não "
                  "inspeção. O alvo da Asha era a vedação da caixa de uma small cell 5G externa. Então, que "
                  "palavras você precisa?",
    },
    {
        "key": "p02", "num": 2, "title": "The Key Words",
        "points": [("Failure mode: how it fails", "Um modo de falha"),
                   ("Effect: what the customer suffers", "O efeito"),
                   ("Cause: why it could happen", "A causa"),
                   ("Control and action", "Um controle")],
        "example": "Mode: gasket twisted. Effect: water inside. Cause: no seating check.",
        "example_cue": "Para a Asha",
        "script": "Aprenda cinco palavras. Um modo de falha é como o requisito falha. O efeito é o que "
                  "acontece no próximo processo, ou no cliente. A causa é por que pode acontecer. Um "
                  "controle previne a causa, ou detecta a falha. E uma ação reduz o risco. Para a Asha, o "
                  "modo era uma vedação torcida. O efeito era água dentro. Consegue adivinhar a causa?",
    },
    {
        "key": "p03", "num": 3, "title": "Types of FMEA",
        "points": [("System and design FMEA", "FMEA de sistema e de projeto"),
                   ("Process FMEA: manufacturing steps", "Uma FMEA de Processo"),
                   ("Clear start and end boundaries", "Defina limites claros")],
        "example": "Asha's scope: from gasket pick-up to the sealed, tested housing.",
        "example_cue": "O escopo da Asha",
        "script": "Há alguns tipos. FMEA de sistema e de projeto olham o produto e como as peças funcionam "
                  "juntas. FMEA de máquinas olha equipamentos. Uma FMEA de Processo olha suas etapas de "
                  "fabricação, e é a que mais equipes Lean usam. Defina limites claros, para o trabalho "
                  "ficar viável. O escopo da Asha ia de pegar a vedação até a caixa vedada e testada. "
                  "Quando montar uma?",
    },
    {
        "key": "p04", "num": 4, "title": "When to Start or Update",
        "points": [("New product or process", "um novo produto"),
                   ("Any change: material, tool, layout", "qualquer mudança"),
                   ("After a complaint or escape", "após uma reclamação")],
        "example": "Asha updated hers the day the six wet radios came back.",
        "example_cue": "Asha atualizou",
        "script": "Comece uma para um novo produto ou processo. Atualize após qualquer mudança. Isso inclui "
                  "material, equipamento, software, ferramental, layout ou método. E atualize após uma "
                  "reclamação, ou quando souber que um controle não funciona. Uma FMEA de dois anos "
                  "descreve uma fábrica que já não existe. Asha atualizou a dela no dia em que os rádios "
                  "molhados voltaram. Quem monta?",
    },
    {
        "key": "p05", "num": 5, "title": "The Team and the Inputs",
        "points": [("A cross-functional team", "Chame produção"),
                   ("operadores experientes", "operadores experientes que conhecem"),
                   ("Flow chart, data, work instructions", "Traga também as entradas"),
                   ("Visit the gemba before scoring", "vá ao Gemba")],
        "example": "At the gemba, Asha saw two gasket sizes sharing one bin.",
        "example_cue": "No Gemba",
        "script": "Chame produção, engenharia, qualidade, manutenção e teste. Inclua operadores experientes "
                  "que conhecem o trabalho real. Traga também as entradas. Fluxo do processo, dados de "
                  "defeitos, instruções de trabalho e lições aprendidas. Depois vá ao Gemba antes de "
                  "pontuar nada. Compare o método escrito com o que acontece de fato. No Gemba, Asha viu "
                  "dois tamanhos de vedação no mesmo cesto. O que você anotaria?",
    },
    {
        "key": "p06", "num": 6, "title": "The Seven Steps",
        "points": [("Plan, structure, function", "Planeje o escopo"),
                   ("Failure analysis", "analise as falhas"),
                   ("Risk analysis", "avalie o risco"),
                   ("Optimize and document", "aja, e documente")],
        "example": "Asha's team: one requirement and one failure chain at a time.",
        "example_cue": "A equipe da Asha",
        "script": "O método tem sete etapas. Planeje o escopo, mapeie a estrutura e escreva o que cada "
                  "etapa deve alcançar. Depois analise as falhas e avalie o risco. Por fim, aja, e "
                  "documente o que mudou. Uma regra simples mantém as reuniões sãs. A equipe da Asha tratou "
                  "um requisito e uma cadeia de falha por vez. Então, como é um bom requisito?",
    },
    {
        "key": "p07", "num": 7, "title": "Write Clear Functions",
        "points": [("An action verb plus a requirement", "um verbo, mais"),
                   ("Measurable, not vague", "mensurável")],
        "example": "Weak: “Fit gasket.” Strong: “Place the correct gasket fully in the groove, with no twist "
                   "or damage.”",
        "example_cue": "Compare estas",
        "script": "Escreva cada função como um verbo, mais um requisito que dá para verificar. Torne-a "
                  "mensurável, não vaga. Montar corretamente não diz nada a ninguém. Compare estas. Colocar "
                  "vedação. Ou, colocar a vedação certa toda no canal, sem torção ou dano. A segunda diz "
                  "exatamente como pode falhar. Faltando, tamanho errado, mal assentada ou torcida. "
                  "Consegue reescrever uma etapa sua assim?",
    },
    {
        "key": "p08", "num": 8, "title": "The Failure Chain",
        "points": [("Effect: water ingress, field failure", "O efeito é"),
                   ("Mode: gasket missing or twisted", "O modo de falha é"),
                   ("Cause: something you can control", "A causa deve")],
        "example": "Cause: two gasket sizes in one bin, and no check that it's seated.",
        "example_cue": "As causas da Asha eram",
        "script": "Agora ligue a cadeia. O efeito é entrada de água, e um rádio falhando no poste. O modo "
                  "de falha é uma vedação faltando, ou torcida. A causa deve ser algo que você realmente "
                  "controla. Nunca escreva descuido ou erro humano. As causas da Asha eram específicas. "
                  "Dois tamanhos de vedação no mesmo cesto. E nada checava se a vedação estava assentada. "
                  "Agora dá para projetar a solução. Mas qual risco vem primeiro?",
    },
    {
        "key": "p09", "num": 9, "title": "Severity, Occurrence, Detection",
        "points": [("Severity: how bad the effect is", "A severidade avalia"),
                   ("Occurrence: how often the cause happens", "A ocorrência avalia"),
                   ("Detection: how likely we catch it", "A detecção avalia"),
                   ("Every score needs evidence", "Apoie cada nota")],
        "example": "Gasket risk: Severity 8, Occurrence 5, Detection 6.",
        "example_cue": "A equipe da Asha deu",
        "script": "Você avalia três coisas, geralmente de um a dez. A severidade avalia quão grave é o "
                  "efeito. A ocorrência avalia com que frequência a causa acontece, com a prevenção de "
                  "hoje. A detecção avalia a chance de pegar antes que escape. Aqui, dez significa que "
                  "provavelmente não vai. Apoie cada nota com dados, não sensações. A equipe da Asha deu "
                  "oito, cinco e seis à vedação. Quanto isso dá?",
    },
    {
        "key": "p10", "num": 10, "title": "Número de Prioridade de Risco",
        "points": [("RPN = Severity × Occurrence × Detection", "O Número de Prioridade de Risco"),
                   ("8 × 5 × 6 = 240", "Isso dá duzentos"),
                   ("A guide, not a verdict", "Mas trate-o")],
        "example": "Gasket RPN: 240, the highest on Asha's sheet.",
        "example_cue": "Era o maior",
        "script": "O Número de Prioridade de Risco multiplica as três notas. Para a vedação, oito vezes "
                  "cinco vezes seis. Isso dá duzentos e quarenta. Era o maior número na planilha da Asha. "
                  "Mas trate-o como guia, não veredito. Notas diferentes podem dar o mesmo RPN. E equipes "
                  "podem ser tentadas a ajustar notas para passar de um limite. Então, o que olhar também?",
    },
    {
        "key": "p11", "num": 11, "title": "Severity Comes First",
        "points": [("High severity needs action anyway", "Uma severidade alta"),
                   ("High, medium, low action priority", "Muitas equipes hoje usam"),
                   ("Ask: is prevention or detection weak?", "E sempre pergunte")],
        "example": "A safety risk with RPN 90 can matter more than a cosmetic one at 200.",
        "example_cue": "Um risco de segurança",
        "script": "Olhe a severidade primeiro. Uma severidade alta exige ação, mesmo com um RPN moderado. "
                  "Muitas equipes hoje usam prioridade de ação: alta, média ou baixa. Alta significa agir, "
                  "ou explicar formalmente por que não dá. E sempre pergunte qual controle é fraco, "
                  "prevenção ou detecção. Um risco de segurança com noventa pode importar mais que um "
                  "estético com duzentos. Concorda?",
    },
    {
        "key": "p12", "num": 12, "title": "Prevention vs Detection",
        "points": [("Prevention: stop the cause happening", "Controles de prevenção"),
                   ("Detection: catch it before release", "Controles de detecção"),
                   ("Automatic beats human judgment", "o automático vence")],
        "example": "Asha's only control: a final visual check. Detection, and a weak one.",
        "example_cue": "O único controle da Asha",
        "script": "Saiba que tipo de controle você tem. Controles de prevenção impedem a causa, como uma "
                  "peça com chave ou uma trava de receita. Controles de detecção pegam a falha antes da "
                  "liberação, como um sensor ou um teste. Pergunte se cada um checa toda unidade, e se pode "
                  "ser burlado. E o automático vence o julgamento humano, quase sempre. O único controle da "
                  "Asha era uma inspeção visual final. Detecção, e fraca. O que você acrescentaria?",
    },
    {
        "key": "p13", "num": 13, "title": "Choose Strong Actions",
        "points": [("Eliminate the cause", "Primeiro, elimine"),
                   ("Prevent it: lock, key, interlock", "Depois, previna"),
                   ("Improve detection", "Então melhore a detecção"),
                   ("Training and checklists last", "Treino e checklists")],
        "example": "Asha's actions: one gasket per keyed tray, a groove fixture, a presence sensor and a "
                   "leak test.",
        "example_cue": "Asha escolheu",
        "script": "Algumas ações são mais fortes que outras. Primeiro, elimine a causa no projeto, se "
                  "puder. Depois, previna com trava, chave ou intertravamento. Então reduza a variação. "
                  "Então melhore a detecção com checagem automática. Treino e checklists vêm por último, se "
                  "nada mais forte for possível. Asha escolheu bandeja com chave e tamanho único, gabarito "
                  "de canal, sensor de presença e teste de vazamento. Funcionou?",
    },
    {
        "key": "p14", "num": 14, "title": "Verify, Then Rescore",
        "points": [("Prove it under real conditions", "Prove primeiro que funciona"),
                   ("Severity stays 8: same effect", "A severidade ficou"),
                   ("Occurrence 5 → 2, Detection 6 → 2", "A ocorrência caiu"),
                   ("RPN 240 → 32", "O RPN caiu")],
        "example": "Proof first: the sensor caught every bad sample in a 500-unit trial.",
        "example_cue": "A prova da Asha",
        "script": "Nunca reavalie só porque comprou um sensor. Prove primeiro que funciona em condições "
                  "reais. A prova da Asha veio de um teste com quinhentas unidades. O sensor pegou toda "
                  "amostra ruim. A severidade ficou em oito, pois água dentro continua tão grave. A "
                  "ocorrência caiu para dois, e a detecção para dois. O RPN caiu de duzentos e quarenta "
                  "para trinta e dois. O trabalho acabou?",
    },
    {
        "key": "p15", "num": 15, "title": "Keep It Alive",
        "points": [("Update control plan, SOP, training", "Atualize o plano de controle, o SOP"),
                   ("Review high risks every week", "Revise os riscos altos abertos"),
                   ("Copy lessons to similar products", "Leve a lição")],
        "example": "Asha's team copied the keyed tray to two other outdoor units.",
        "example_cue": "A equipe da Asha levou",
        "script": "Ainda não. Uma FMEA é um documento vivo, não um formulário de gaveta. Atualize o plano "
                  "de controle, o SOP, o treinamento e as auditorias. Revise os riscos altos abertos toda "
                  "semana, e toda a planilha a cada reclamação. Leve a lição a produtos parecidos. A equipe "
                  "da Asha levou a bandeja com chave a mais dois rádios externos. Nenhum rádio molhado "
                  "voltou desde então. Por onde vai começar?",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "flow", "items": [
        {"label": "How could it fail?", "icon": "search", "with": 0},
        {"label": "What's the effect?", "icon": "warning", "with": 1},
        {"label": "Act first", "icon": "shield", "tone": "good", "with": 2}]},
    "p02": {"type": "icons", "items": [
        {"label": "Failure mode", "sub": "How it fails", "icon": "cross", "with": 0},
        {"label": "Effect", "sub": "What it causes", "icon": "warning", "with": 1},
        {"label": "Cause", "sub": "Why it happens", "icon": "search", "with": 2},
        {"label": "Control, action", "sub": "What stops it", "icon": "shield", "tone": "good", "with": 3}]},
    "p03": {"type": "icons", "items": [
        {"label": "System", "icon": "stack", "with": 0},
        {"label": "Design", "icon": "shape", "with": 0},
        {"label": "Process", "icon": "sequence", "tone": "good", "with": 1},
        {"label": "Boundaries", "icon": "pin", "with": 2}]},
    "p04": {"type": "icons", "items": [
        {"label": "New product or process", "icon": "box", "with": 0},
        {"label": "Any change", "icon": "gear", "with": 1},
        {"label": "Complaint or escape", "icon": "warning", "tone": "bad", "with": 2}]},
    "p05": {"type": "icons", "items": [
        {"label": "Cross-functional", "icon": "person", "with": 0},
        {"label": "Operators", "icon": "hand", "with": 1},
        {"label": "Data and flow", "icon": "clipboard", "with": 2},
        {"label": "Gemba first", "icon": "walk", "tone": "good", "with": 3}]},
    "p06": {"type": "steps", "items": [
        {"label": "Plan", "with": 0}, {"label": "Structure", "with": 0},
        {"label": "Function", "with": 0}, {"label": "Failure", "with": 1},
        {"label": "Risk", "with": 2}, {"label": "Optimize", "with": 3},
        {"label": "Document", "with": 3}]},
    "p07": {"type": "versus", "items": [
        {"label": "“Fit gasket”", "sub": "Vague", "icon": "cross", "tone": "bad", "with": "example"},
        {"label": "“Correct gasket, fully seated, no twist”", "sub": "Measurable", "icon": "check", "tone": "good", "with": "example"}]},
    "p08": {"type": "flow", "items": [
        {"label": "Effect", "sub": "Water ingress", "icon": "warning", "tone": "bad", "with": 0},
        {"label": "Failure mode", "sub": "Missing or twisted", "icon": "cross", "tone": "bad", "with": 1},
        {"label": "Cause", "sub": "Mixed bin, no seating check", "icon": "search", "with": "example"}]},
    "p09": {"type": "bars", "label": "", "note": "Severity · Occurrence · Detection, 1 to 10", "with": "example", "items": [
        {"label": "Sev.", "value": 8, "tone": "bad", "with": "example"},
        {"label": "Occ.", "value": 5, "with": "example"},
        {"label": "Det.", "value": 6, "with": "example"}]},
    "p10": {"type": "stat", "value": 240, "icon": "warning", "label": "RPN for the gasket",
            "unit": "8 × 5 × 6", "with": 1},
    "p11": {"type": "ladder", "top": "HIGH", "bottom": "LOW", "items": [
        {"label": "Act, or justify why not", "icon": "warning", "tone": "bad", "with": 1},
        {"label": "Review and improve", "icon": "search", "with": 1},
        {"label": "Maintain and monitor", "icon": "check", "tone": "good", "with": 1}]},
    "p12": {"type": "versus", "items": [
        {"label": "Detection", "sub": "Final visual check", "icon": "search", "with": 1},
        {"label": "Prevention", "sub": "Stop the cause", "icon": "key", "tone": "good", "with": 0}]},
    "p13": {"type": "ladder", "top": "STRONGEST", "bottom": "WEAKEST", "items": [
        {"label": "Eliminate by design", "icon": "shape", "with": 0},
        {"label": "Prevent: key, lock", "icon": "key", "with": 1},
        {"label": "Detect automatically", "icon": "sensor", "with": 2},
        {"label": "Train, checklist", "icon": "clipboard", "with": 3}]},
    "p14": {"type": "compare", "before": {"label": "Before", "value": 240}, "after": {"label": "After", "value": 32},
            "unit": "RPN for the gasket", "note": "Occurrence 5 → 2 · Detection 6 → 2", "with": 3},
    "p15": {"type": "flow", "items": [
        {"label": "Control plan, SOP", "icon": "clipboard", "with": 0},
        {"label": "Weekly risk review", "icon": "calendar", "with": 1},
        {"label": "Copy to similar units", "icon": "sequence", "tone": "good", "with": 2}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "Which is a useful FMEA cause?",
        "options": ["Operator carelessness",
                    "Two gasket sizes share one bin at the station",
                    "Water gets inside the radio"],
        "correct": 1,
        "explanation": "A useful cause is a specific condition you can control. Carelessness is blame, and water "
                       "inside is the effect.",
        "q_script": "Teste rápido. Qual destas é uma causa útil, para uma FMEA? Pense uns segundos.",
        "a_script": "É a segunda. É uma condição específica que você pode controlar. Descuido é só culpa, e "
                    "água dentro é o efeito.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "After adding a sensor and a leak test, the team wants to cut Severity from 8 to 4. Is "
                    "that right?",
        "options": ["Yes: the risk is lower now",
                    "No: Severity changes only if the effect changes",
                    "Yes, if the RPN stays under 100"],
        "correct": 1,
        "explanation": "Severity rates the effect. Water inside a radio is just as bad as before. The new "
                       "controls lower Occurrence and Detection, not Severity.",
        "q_script": "Mais uma, e esta é um cenário. Depois de um sensor e um teste de vazamento, a equipe "
                    "quer baixar a severidade de oito para quatro. Está certo? Pense um pouco.",
        "a_script": "Não. A severidade avalia o efeito, e água dentro é tão grave quanto antes. Os novos "
                    "controles baixam a ocorrência e a detecção.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
