"""hancho in Portuguese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Portuguese neural female voice (pt-BR-FranciscaNeural).

  bash tools/build_hindi.sh hancho_pt --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "hc_pt"
NAME = "hancho_pt"
LANG = "pt"
VOICE = "pt-BR-FranciscaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Portuguese script for the voice. Longest first.
SPOKEN = {
    "Ishikawa": "Ishicáua",
    "Hancho": "Rántcho",
    "Gemba": "Guêmba",
    "TAKT": "táct",
    "SOP": "ésse ó pê",
    "LED": "léd",
    "TV": "tê vê",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "No mês passado, a linha fez vinte TV a menos por hora, num turno inteiro. Ninguém notou "
    "até o relatório da manhã seguinte. Aí a perda já era passado. Já viu isso? Nesta aula, "
    "você vai aprender o Hancho, liderança direto no chão de fábrica. Vai ver como um líder "
    "acha uma lacuna na primeira hora e corrige antes do fim do turno. Vamos seguir Sunita, "
    "nova Hancho numa linha de TV LED."
)
OUTRO_SCRIPT = (
    "Então, três coisas para lembrar. Lidere do Gemba, comparando o padrão com o que acontece "
    "de fato. Torne toda lacuna visível, toda hora, e reaja no mesmo turno. E desenvolva as "
    "pessoas, para a linha não depender de você. Sua ação desta semana. Escreva seu próprio "
    "trabalho padrão de líder, para um turno. Ótimo trabalho nesta aula. A seguir, você vai "
    "aprender o diagrama de Ishikawa."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What a Hancho Is",
        "points": [("Japanese for team leader", "é japonês para"),
                   ("A leadership system, not a tool", "Não é uma ferramenta"),
                   ("Leads where the value is made", "que lidera onde")],
        "example": "Sunita: twelve operators, one LED TV line, every shift's results.",
        "example_cue": "Sunita lidera doze operadores numa linha de TV LED",
        "script": "Hancho é japonês para líder de equipe, ou líder de primeira linha. Não é uma ferramenta "
                  "para preencher. É um sistema de liderança, em torno de uma pessoa que lidera onde o "
                  "valor é feito. Perto dos operadores, do processo e dos problemas. Sunita lidera doze "
                  "operadores numa linha de TV LED. Ela responde pelos resultados de cada turno. Então, "
                  "como pensa um Hancho?",
    },
    {
        "key": "p02", "num": 2, "title": "The Hancho Mindset",
        "points": [("What's the standard? What's actual?", "Qual é o padrão"),
                   ("Where's the gap, and why?", "Onde está a lacuna"),
                   ("Act now, then stop it repeating", "O que fazemos agora")],
        "example": "Sunita keeps these questions on a card in her pocket.",
        "example_cue": "Sunita guarda",
        "script": "Um Hancho faz as mesmas perguntas, sempre. Qual é o padrão? O que está acontecendo de "
                  "fato? Onde está a lacuna, e o que a causou? O que fazemos agora, e o que muda para nunca "
                  "se repetir? Note que nenhuma busca culpados. Só padrão, real, lacuna e ação. Sunita "
                  "guarda essas perguntas num cartão no bolso. Por que uma linha precisa desse papel?",
    },
    {
        "key": "p03", "num": 3, "title": "Why Lines Need a Hancho",
        "points": [("Small gaps grow when leaders are far away", "Quando os líderes estão longe"),
                   ("Faster response, clear ownership", "Um Hancho traz"),
                   ("Daily kaizen, not just projects", "E a melhoria acontece")],
        "example": "Last month: a 20-TV-an-hour gap, found the next morning.",
        "example_cue": "Lembra da lacuna",
        "script": "Quando os líderes estão longe do processo, pequenas lacunas crescem. Um dispositivo "
                  "solto vira parada. Defeitos viram reclamação do cliente. Um Hancho traz resposta mais "
                  "rápida e responsabilidade clara em cada turno. Os padrões são seguidos, porque alguém "
                  "confere. E a melhoria acontece todo dia, não só em projetos especiais. Lembra da lacuna "
                  "do mês passado, vista na manhã seguinte? Pelo que o Hancho responde?",
    },
    {
        "key": "p04", "num": 4, "title": "What a Hancho Owns",
        "points": [("Safety and quality", "Segurança vem primeiro"),
                   ("Delivery and cost", "Entrega é acompanhar"),
                   ("People and the process", "E pessoas")],
        "example": "Sunita's rule: solve it, call support, or escalate. Know which.",
        "example_cue": "Sunita aprendeu",
        "script": "Um Hancho responde por seis áreas. Segurança vem primeiro, depois qualidade, protegendo "
                  "o padrão e contendo defeitos. Entrega é acompanhar plano contra real, toda hora. Custo é "
                  "cortar sucata, retrabalho e paradas. E pessoas, e o processo, com treinamento, trabalho "
                  "padrão e linha pronta. Sunita aprendeu mais uma coisa. Saber quando resolver, quando "
                  "chamar apoio e quando escalar. Como começa o dia dela?",
    },
    {
        "key": "p05", "num": 5, "title": "Before the Shift Starts",
        "points": [("Pre-shift readiness check", "Primeiro, a prontidão"),
                   ("A short team briefing", "Depois, uma reunião curta"),
                   ("Start-up and first-piece checks", "Depois, as verificações de partida")],
        "example": "Today's briefing: a model change to the 43-inch TV at 10 o'clock.",
        "example_cue": "A reunião de hoje",
        "script": "O dia da Sunita começa antes da linha. Primeiro, a prontidão. Pessoas, materiais, "
                  "máquinas, ferramentas e documentos prontos? Depois, uma reunião curta. A meta, alertas "
                  "de qualidade, pontos de segurança e o que o último turno aprendeu. Depois, as "
                  "verificações de partida, com a primeira peça. A reunião de hoje teve um ponto-chave. "
                  "Troca de modelo para a TV de quarenta e três polegadas às dez horas. E com a linha "
                  "rodando?",
    },
    {
        "key": "p06", "num": 6, "title": "During and After the Shift",
        "points": [("Hourly plan vs actual", "Toda hora"),
                   ("React to every abnormality", "Ela reage"),
                   ("Coach at the process", "Ela orienta"),
                   ("A factual handover", "No fim")],
        "example": "Handover note: open issues, WIP, quality status, actions and owners.",
        "example_cue": "A passagem cobre",
        "script": "Toda hora, ela compara plano com real. Produção, rendimento de primeira passagem, "
                  "paradas e estoque em processo. Ela reage a cada anormalidade e registra. Ela orienta os "
                  "operadores no processo, não numa sala de reunião. No fim, passa ao turno seguinte com "
                  "fatos, não lembranças. A passagem cobre pendências, situação da qualidade, ações e "
                  "responsáveis. Onde ela passa a maior parte do tempo?",
    },
    {
        "key": "p07", "num": 7, "title": "Leading at the Gemba",
        "points": [("Watch the real process and product", "Ela observa"),
                   ("Talk with the operator", "Ela conversa"),
                   ("Ask questions, don't just give answers", "ela faz perguntas")],
        "example": "“What should be happening? What's actually happening? What changed?”",
        "example_cue": "As três favoritas",
        "script": "No Gemba, não numa mesa. Ela observa o processo real e o produto real. Ela conversa com "
                  "o operador que faz o trabalho. Ela compara o método real com o padrão. E ela faz "
                  "perguntas que fazem pensar, em vez de dar todas as respostas. As três favoritas são "
                  "simples. O que deveria estar acontecendo? O que está acontecendo de fato? E o que mudou? "
                  "Qual você perguntaria primeiro?",
    },
    {
        "key": "p08", "num": 8, "title": "Leader Standard Work",
        "points": [("Checks by frequency", "lista as verificações dela"),
                   ("Sequence, cycle time, quality points", "Ela verifica"),
                   ("Latest SOP at every station", "E o SOP mais recente")],
        "example": "Sunita's list: start of shift, every hour, every model change, end of shift.",
        "example_cue": "A lista roda",
        "script": "Um Hancho também precisa de trabalho padrão. O trabalho padrão do líder lista as "
                  "verificações dela, por frequência. Ela verifica a sequência, o tempo de ciclo contra o "
                  "TAKT e os pontos de qualidade. Ela verifica se ferramentas e dispositivos estão certos. "
                  "E o SOP mais recente deve estar em cada posto, e entendido. A lista roda no início do "
                  "turno, toda hora, a cada troca de modelo e no fim. O que teria a sua?",
    },
    {
        "key": "p09", "num": 9, "title": "Visual Management",
        "points": [("Plan vs actual, every hour", "Plano contra real"),
                   ("Quality, downtime, open actions", "Rendimento de primeira passagem"),
                   ("See, react, record, follow up", "Todo número vermelho")],
        "example": "10 to 11 a.m.: plan 120 TVs, actual 98. Red.",
        "example_cue": "Às onze horas",
        "script": "Deixe a linha legível num olhar. Plano contra real, toda hora. Rendimento de primeira "
                  "passagem, principais defeitos, motivos de parada e ações abertas com responsáveis. Mas o "
                  "quadro não é decoração. Todo número vermelho exige resposta. Ver, reagir, registrar e "
                  "acompanhar. Às onze horas, o quadro da Sunita ficou vermelho. Plano, cento e vinte TV. "
                  "Real, noventa e oito. O que ela faz primeiro?",
    },
    {
        "key": "p10", "num": 10, "title": "Abnormality Response",
        "points": [("Detect, contain, call", "Detecte a lacuna"),
                   ("Correct and confirm", "Corrija o processo"),
                   ("Prevent and share", "Depois, previna")],
        "example": "Level 1: team fixes it. Level 2: call support. Level 3: escalate to management.",
        "example_cue": "São três níveis",
        "script": "Siga uma resposta clara. Detecte a lacuna, contenha para proteger o cliente e chame o "
                  "apoio certo. Corrija o processo e confirme que a produção está boa de novo. Depois, "
                  "previna e compartilhe o que aprendeu. São três níveis. Nível um, a equipe resolve. Nível "
                  "dois, chame qualidade, engenharia ou manutenção. Nível três, risco de segurança ou "
                  "cliente, escale já. Qual era o nível da Sunita?",
    },
    {
        "key": "p11", "num": 11, "title": "Sunita's Red Hour",
        "points": [("Output: 98 against 120 an hour", "A produção caiu"),
                   ("First pass yield: 98.5% to 95.8%", "O rendimento de primeira passagem"),
                   ("Work piling up before test", "E o trabalho se acumulava")],
        "example": "It started right after the 10 o'clock model change.",
        "example_cue": "Tudo começou",
        "script": "Veja o que ela viu. A produção caiu para noventa e oito TV por hora, contra um plano de "
                  "cento e vinte. O rendimento de primeira passagem caiu quase três pontos. E o trabalho se "
                  "acumulava antes do posto de teste. Três números, todos indo para o lado errado. Tudo "
                  "começou logo após a troca de modelo das dez horas. Você iria primeiro ao posto de teste?",
    },
    {
        "key": "p12", "num": 12, "title": "Contain, Then Go and See",
        "points": [("Hold the suspect TVs", "ela segurou"),
                   ("Find the bottleneck station", "achou o gargalo"),
                   ("Compare method with standard", "Comparou o método")],
        "example": "Station 6: on the new model, the panel cable took a new path, and operators bent it by "
                   "hand.",
        "example_cue": "No posto seis",
        "script": "Ainda não. Primeiro, ela segurou toda TV suspeita desde as dez horas. Cliente protegido. "
                  "Depois, percorreu a linha e achou o gargalo antes do teste. Comparou o método com o "
                  "padrão, em cada posto. No posto seis, o cabo do painel do novo modelo seguia outro "
                  "caminho. O dispositivo ainda guiava o caminho antigo. Então os operadores dobravam o "
                  "cabo à mão, e alguns não encaixavam. Era nível um?",
    },
    {
        "key": "p13", "num": 13, "title": "Call, Correct, Confirm",
        "points": [("Level 2: call engineering", "Ela chamou a engenharia"),
                   ("Correct the fixture, update the SOP", "ajustou a guia do cabo"),
                   ("Confirm over several cycles", "confirmou em vários ciclos")],
        "example": "By 1 p.m.: 120 TVs an hour, first pass yield 98.6%.",
        "example_cue": "À uma hora",
        "script": "Era nível dois. Ela chamou a engenharia, com fatos, fotos e as unidades com falha. A "
                  "engenharia ajustou a guia do cabo para o novo modelo, e o SOP foi atualizado. Sunita "
                  "confirmou em vários ciclos, não só numa TV boa. À uma hora, a linha voltou a cento e "
                  "vinte por hora. O rendimento de primeira passagem era noventa e oito vírgula seis. Quem "
                  "garantiu que todo turno soubesse?",
    },
    {
        "key": "p14", "num": 14, "title": "Building People",
        "points": [("Explain, show, practice, verify", "Explicar, demonstrar"),
                   ("Certify critical skills", "Certifique habilidades críticas"),
                   ("Cross-train for cover", "Faça treino cruzado")],
        "example": "Sunita trained two operators on the new cable routing before the night shift.",
        "example_cue": "Sunita treinou",
        "script": "Um Hancho cria capacidade, não dependência. Use um ritmo simples de treino. Explicar, "
                  "demonstrar, deixar praticar e verificar. Certifique habilidades críticas antes de alguém "
                  "trabalhar sozinho. Faça treino cruzado, para uma falta não parar a linha. E ensine a "
                  "resolver problemas, não só a tarefa. Sunita treinou dois operadores no novo caminho do "
                  "cabo, antes do turno da noite. Sua linha rodaria sem você?",
    },
    {
        "key": "p15", "num": 15, "title": "Measure It, Then Start",
        "points": [("KPIs hourly, daily, weekly", "Revise produção"),
                   ("Audit to coach, not to blame", "Audite para orientar"),
                   ("A 30-day plan", "Eis um plano de trinta dias")],
        "example": "Week 1 roles · week 2 hourly board · week 3 skills · week 4 audit and review.",
        "example_cue": "Eis um plano de trinta dias",
        "script": "Meça resultados e disciplina. Revise produção e paradas por hora, qualidade por dia, "
                  "habilidades e kaizen por semana. Número verde sem disciplina não dura. Audite para "
                  "orientar, não para pegar ninguém. Eis um plano de trinta dias. Semana um, defina papéis "
                  "e o trabalho padrão do líder. Semana dois, lance o quadro horário. Semana três, "
                  "habilidades e orientação. Semana quatro, auditoria e revisão. Por qual semana você "
                  "começa?",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Team leader", "sub": "班長", "icon": "person", "with": 0},
        {"label": "A system", "icon": "gear", "with": 1},
        {"label": "At the gemba", "icon": "walk", "tone": "good", "with": 2}]},
    "p02": {"type": "steps", "items": [
        {"label": "Standard?", "with": 0}, {"label": "Actual?", "with": 0},
        {"label": "Gap and cause?", "with": 1}, {"label": "Act and prevent", "with": 2}]},
    "p03": {"type": "versus", "items": [
        {"label": "Leader far away", "sub": "Gap found next morning", "icon": "clock", "tone": "bad", "with": 0},
        {"label": "Hancho on the line", "sub": "Gap found this hour", "icon": "person", "tone": "good", "with": 1}]},
    "p04": {"type": "icons", "items": [
        {"label": "Safety", "icon": "shield", "with": 0},
        {"label": "Quality", "icon": "check", "with": 0},
        {"label": "Delivery", "icon": "calendar", "with": 1},
        {"label": "Cost", "icon": "scale", "with": 1},
        {"label": "People", "icon": "person", "with": 2},
        {"label": "Process", "icon": "clipboard", "with": 2}]},
    "p05": {"type": "flow", "items": [
        {"label": "Readiness", "sub": "People, material, tools", "icon": "clipboard", "with": 0},
        {"label": "Briefing", "sub": "Target, alerts, learning", "icon": "person", "with": 1},
        {"label": "Start-up checks", "sub": "First piece", "icon": "check", "tone": "good", "with": 2}]},
    "p06": {"type": "timeline", "items": [
        {"label": "Plan vs actual", "sub": "Hourly", "icon": "clock", "with": 0},
        {"label": "React, coach", "sub": "All shift", "icon": "hand", "with": 1},
        {"label": "Handover", "sub": "End of shift", "icon": "clipboard", "tone": "good", "with": 3}]},
    "p07": {"type": "icons", "items": [
        {"label": "Watch", "icon": "search", "with": 0},
        {"label": "Talk", "icon": "person", "with": 1},
        {"label": "Ask, don't tell", "icon": "key", "tone": "good", "with": 2}]},
    "p08": {"type": "doc", "items": [
        {"label": "Start of shift: readiness", "icon": "calendar", "with": "example"},
        {"label": "Hourly: plan vs actual", "icon": "clock", "with": "example"},
        {"label": "Model change: first piece", "icon": "check", "with": "example"},
        {"label": "End of shift: handover", "icon": "clipboard", "with": "example"}]},
    "p09": {"type": "bars", "label": "", "note": "10–11 a.m.: plan vs actual", "with": "example", "items": [
        {"label": "Plan", "value": 120, "tone": "good", "with": "example"},
        {"label": "Actual", "value": 98, "tone": "bad", "with": "example"}]},
    "p10": {"type": "ladder", "top": "LEVEL 3", "bottom": "LEVEL 1", "items": [
        {"label": "Safety or customer risk: escalate now", "icon": "warning", "tone": "bad", "with": "example"},
        {"label": "Call support functions", "icon": "person", "with": "example"},
        {"label": "Team restores the standard", "icon": "hand", "tone": "good", "with": "example"}]},
    "p11": {"type": "icons", "items": [
        {"label": "98 vs 120 an hour", "icon": "chartDown", "tone": "bad", "with": 0},
        {"label": "FPY 98.5% → 95.8%", "icon": "test", "tone": "bad", "with": 1},
        {"label": "WIP before test", "icon": "stack", "tone": "bad", "with": 2}]},
    "p12": {"type": "flow", "items": [
        {"label": "Hold suspect TVs", "icon": "lock", "with": 0},
        {"label": "Find the bottleneck", "icon": "search", "with": 1},
        {"label": "Station 6: cable path changed", "icon": "wrench", "tone": "bad", "with": "example"}]},
    "p13": {"type": "compare", "before": {"label": "11 a.m.", "value": 98}, "after": {"label": "1 p.m.", "value": 120},
            "unit": "TVs an hour", "note": "First pass yield back to 98.6%", "with": "example"},
    "p14": {"type": "steps", "items": [
        {"label": "Explain", "with": 0}, {"label": "Demonstrate", "with": 0},
        {"label": "Practice", "with": 0}, {"label": "Verify", "with": 1}]},
    "p15": {"type": "timeline", "items": [
        {"label": "Roles, leader standard work", "sub": "Week 1", "icon": "clipboard", "with": 2},
        {"label": "Hourly board", "sub": "Week 2", "icon": "chartUp", "with": 2},
        {"label": "Skills, coaching", "sub": "Week 3", "icon": "person", "with": 2},
        {"label": "Audit, review", "sub": "Week 4", "icon": "check", "tone": "good", "with": 2}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "A Hancho's job is mainly to…",
        "options": ["Fill in the shift report at the end of the day",
                    "Lead at the gemba: keep the standard, react to gaps, develop people",
                    "Do the hardest station personally, every shift"],
        "correct": 1,
        "explanation": "A Hancho leads where the value is made: protecting the standard, responding to "
                       "abnormalities fast and building the team's capability. Reports and covering stations "
                       "aren't the core of the role.",
        "q_script": "Teste rápido. Qual a função principal do Hancho? Pense um pouco.",
        "a_script": "É a segunda. Liderar no Gemba. Manter o padrão, reagir às lacunas e desenvolver as "
                    "pessoas.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "The hourly board turns red and suspect units may have a safety risk. Which response "
                    "level?",
        "options": ["Level 1: the team fixes it quietly",
                    "Level 2: call maintenance when they're free",
                    "Level 3: contain and escalate to management immediately"],
        "correct": 2,
        "explanation": "Safety or customer risk is level 3: contain the units and escalate immediately. Don't "
                       "wait to see if the team can handle it.",
        "q_script": "Mais uma, e esta é um cenário. O quadro horário fica vermelho, e unidades suspeitas "
                    "podem ter risco de segurança. Qual é o nível de resposta? Pense um pouco.",
        "a_script": "É o nível três. Contenha as unidades e escale para a gerência na hora. Risco de "
                    "segurança nunca espera.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
