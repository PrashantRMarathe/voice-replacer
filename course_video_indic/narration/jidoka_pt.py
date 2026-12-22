"""jidoka in Portuguese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Portuguese neural female voice (pt-BR-FranciscaNeural).

  bash tools/build_hindi.sh jidoka_pt --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "jd_pt"
NAME = "jidoka_pt"
LANG = "pt"
VOICE = "pt-BR-FranciscaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Portuguese script for the voice. Longest first.
SPOKEN = {
    "Sakichi Toyoda": "Sakítchi Toiôda",
    "Poka Yoke": "Pôca Iôque",
    "Jidoka": "Djidôca",
    "Kaizen": "Káizen",
    "Andon": "Ándon",
    "PFMEA": "pê éfe ême é á",
    "SOP": "ésse ó pê",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "A dosadora rodou perfeita a noite toda. Só que o bico estava meio entupido. De manhã, "
    "cento e quarenta monitores de pacientes tinham vedação fina. Já viu isso? Nesta aula, "
    "você vai aprender Jidoka, automação com toque humano. Vai ver como fazer o processo "
    "detectar um problema, parar sozinho e pedir ajuda, antes de os defeitos se acumularem. "
    "Vamos seguir Anjali, engenheira de processo numa linha de monitores."
)
OUTRO_SCRIPT = (
    "Então, três coisas para lembrar. Defina o normal primeiro, para o processo saber como é "
    "o anormal. Detecte, pare e contenha na origem, e nunca passe um defeito adiante. E trate "
    "cada parada como lição, corrigindo a causa raiz para não se repetir. Sua ação desta "
    "semana. Escolha um processo automático e anote o que deveria fazê-lo parar. Ótimo "
    "trabalho nesta aula. A seguir, você vai aprender Kaizen."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Jidoka Is",
        "points": [("Detect an abnormality", "detecta uma anormalidade"),
                   ("Stop or contain", "para ou contém"),
                   ("Correct, then prevent", "Aí as pessoas corrigem")],
        "example": "Anjali's dispenser seals the front bezel of every patient monitor.",
        "example_cue": "O desafio de Anjali",
        "script": "Jidoka é chamada de automação com toque humano. É um processo que detecta uma "
                  "anormalidade sozinho. Ele para ou contém o trabalho, e nenhum defeito avança. Aí as "
                  "pessoas corrigem e evitam que se repita. O desafio de Anjali era uma dosadora de "
                  "adesivo. Ela veda a moldura frontal de cada monitor. Então, o que muda com Jidoka?",
    },
    {
        "key": "p02", "num": 2, "title": "Without and With Jidoka",
        "points": [("Defects travel vs caught at source", "Sem Jidoka, um defeito"),
                   ("Hesitation vs clear stop rules", "As pessoas hesitam"),
                   ("Inspection vs built-in quality", "a qualidade depende")],
        "example": "Without it: 140 thin seals, found at leak test the next morning.",
        "example_cue": "Sem isso",
        "script": "Sem Jidoka, um defeito passa por muitas estações antes de alguém ver. As pessoas hesitam "
                  "em parar, porque ninguém autorizou. Separar vira rotina, e a qualidade depende da "
                  "inspeção final. Com Jidoka, ele é pego perto da origem. As regras de parada são claras, "
                  "e a qualidade está no processo. Sem isso, Anjali achou cento e quarenta vedações finas "
                  "na manhã seguinte. Onde essa ideia começou?",
    },
    {
        "key": "p03", "num": 3, "title": "Where It Came From",
        "points": [("Sakichi Toyoda's automatic loom", "de Sakichi Toyoda"),
                   ("It stopped when a thread broke", "parava sozinho"),
                   ("One of the two pillars of TPS", "dois pilares")],
        "example": "Just-in-Time moves material well. Jidoka makes sure it doesn't move defects well.",
        "example_cue": "Veja a ligação",
        "script": "Vem do tear automático de Sakichi Toyoda. O truque não era a velocidade. O tear parava "
                  "sozinho quando um fio quebrava, em vez de tecer pano ruim. Essa ideia virou um dos dois "
                  "pilares do Sistema Toyota de Produção. Veja a ligação. O Just-in-time move material com "
                  "eficiência. Jidoka garante que você não mova defeitos com eficiência. Isso significa "
                  "menos pessoas?",
    },
    {
        "key": "p04", "num": 4, "title": "People Still Matter",
        "points": [("Machines watch, people think", "A máquina vigia"),
                   ("One person can run several machines", "uma pessoa cuida"),
                   ("Judgment, repair, improvement", "para julgamento")],
        "example": "Anjali's operator used to stare at the bead all shift. Now she runs two stations.",
        "example_cue": "A operadora de Anjali",
        "script": "Não. Jidoka não tira pessoas. A máquina vigia, e as pessoas pensam. Como a máquina avisa "
                  "quando precisa de ajuda, uma pessoa cuida de várias máquinas. O tempo vai para "
                  "julgamento, reparo, padrões e melhoria. A operadora de Anjali olhava o cordão de adesivo "
                  "o turno todo. Agora ela cuida de duas estações e resolve problemas. Como funciona o "
                  "ciclo?",
    },
    {
        "key": "p05", "num": 5, "title": "Step 1: Detect",
        "points": [("Define normal first", "definir o normal"),
                   ("Then sense the deviation", "você percebe quando"),
                   ("Sensors, checks, tests, monitors", "Sensores, visão")],
        "example": "Normal bead: 2.0 to 2.4 mm wide, no gaps.",
        "example_cue": "Para Anjali",
        "script": "O ciclo tem quatro passos. Detectar, parar, corrigir e prevenir. Detectar exige uma "
                  "coisa antes. Você deve definir o normal. Não dá para notar o anormal sem saber como é o "
                  "bom. Depois, você percebe quando o processo se desvia. Sensores, visão, testes, "
                  "monitores de torque e checagens do operador fazem isso. Para Anjali, normal era um "
                  "cordão de dois a dois vírgula quatro milímetros, sem falhas. E depois?",
    },
    {
        "key": "p06", "num": 6, "title": "Steps 2 to 4: Stop, Correct, Prevent",
        "points": [("Stop or contain to match the risk", "Parar ou conter"),
                   ("Correct: restore the standard", "Corrigir é restaurar"),
                   ("Prevent: remove the root cause", "Prevenir é eliminar")],
        "example": "Correcting isn't the same as preventing. A cleaned nozzle can block again.",
        "example_cue": "Lembre-se disto",
        "script": "Parar ou conter, conforme o risco. Pode ser parar a máquina, travar a estação, reter a "
                  "unidade ou bloquear uma transação. Corrigir é restaurar o padrão aprovado e achar o "
                  "produto afetado. Prevenir é eliminar a causa raiz e atualizar o padrão. Lembre-se disto. "
                  "Corrigir não é prevenir. Um bico limpo pode entupir de novo amanhã. Então, qual a "
                  "diferença para a automação?",
    },
    {
        "key": "p07", "num": 7, "title": "Jidoka vs Plain Automation",
        "points": [("Automation does the work", "A automação simples"),
                   ("Jidoka also judges the work", "Jidoka julga"),
                   ("Fast machines make fast defects", "Uma máquina rápida")],
        "example": "Anjali's dispenser: fully automatic, but blind. It kept dispensing all night.",
        "example_cue": "A dosadora de Anjali",
        "script": "A automação simples faz o trabalho. Jidoka julga o trabalho. Uma máquina comum segue "
                  "rodando, a menos que trave. Uma máquina com Jidoka para ao ver uma anormalidade "
                  "definida, e chama alguém. E aqui está o perigo. Uma máquina rápida faz defeitos rápido. "
                  "A dosadora de Anjali era automática, mas cega. Dosou cordões finos a noite toda. Que "
                  "princípios devem guiar você?",
    },
    {
        "key": "p08", "num": 8, "title": "Core Principles",
        "points": [("No defect forward", "Nenhum defeito adiante"),
                   ("No abnormality hidden", "Nenhuma anormalidade escondida"),
                   ("No repeat accepted without action", "Nenhum problema repetido")],
        "example": "Three questions: what's normal? How do we detect a deviation? What happens next?",
        "example_cue": "Faça três perguntas",
        "script": "Lembre três regras curtas. Nenhum defeito adiante. Nenhuma anormalidade escondida. "
                  "Nenhum problema repetido aceito sem ação. Use detecção da máquina e julgamento humano "
                  "juntos. E nunca reinicie sem aprender algo. Cada parada deve deixar o processo um pouco "
                  "mais forte. Faça três perguntas sobre qualquer processo. O que é normal? Como detectar "
                  "um desvio? E o que acontece após a detecção? Você sabe responder para sua linha?",
    },
    {
        "key": "p09", "num": 9, "title": "Andon",
        "points": [("Green: normal", "Verde é normal"),
                   ("Yellow: help needed", "Amarelo é pedido"),
                   ("Red: stop, contain, escalate", "Vermelho é")],
        "example": "Anjali's rule: the team leader answers a yellow within two minutes.",
        "example_cue": "Na linha de Anjali",
        "script": "O Andon torna os problemas visíveis, com luzes, sons ou telas. Verde é normal, siga o "
                  "padrão. Amarelo é pedido de ajuda, e um líder vem rápido. Vermelho é anormalidade "
                  "crítica. Pare com segurança, contenha e escale. Depois ache a última unidade boa. Na "
                  "linha de Anjali, o líder atende qualquer amarelo em dois minutos. Quão rápido a ajuda "
                  "chega na sua linha?",
    },
    {
        "key": "p10", "num": 10, "title": "An Andon Culture",
        "points": [("A call is useful information", "Uma chamada de Andon real"),
                   ("Never punish a stop", "Nunca puna"),
                   ("Calls may rise at first", "as chamadas costumam subir")],
        "example": "Andon calls doubled in month one, then halved by month three.",
        "example_cue": "Na linha de Anjali",
        "script": "O Andon só funciona com confiança. Uma chamada de Andon real é informação útil, não "
                  "incômodo. Nunca puna uma parada, ou escondem problemas para proteger a produção. E "
                  "espere uma surpresa. Com os problemas visíveis, as chamadas costumam subir no início. Na "
                  "linha de Anjali, as chamadas de Andon dobraram no primeiro mês. No terceiro, caíram à "
                  "metade, pois as causas foram corrigidas. Sua equipe chamaria?",
    },
    {
        "key": "p11", "num": 11, "title": "Strongest Controls First",
        "points": [("Eliminate, or prevent by design", "Primeiro, elimine"),
                   ("Detect and stop immediately", "Depois, detecte"),
                   ("Warnings and inspection last", "Alertas vêm")],
        "example": "Good poka yoke: simple, close to the source, hard to bypass, easy to challenge-test.",
        "example_cue": "Um bom Poka Yoke",
        "script": "Use o controle mais forte possível. Primeiro, elimine a chance de erro, ou evite-o pelo "
                  "projeto. Depois, detecte o erro e pare na hora. Alertas vêm em seguida, e inspeção "
                  "posterior só como defesa extra. Um bom Poka Yoke é simples, perto da origem e difícil de "
                  "burlar. E é fácil de testar a cada turno. Então, o que Anjali construiu?",
    },
    {
        "key": "p12", "num": 12, "title": "Anjali's Jidoka Station",
        "points": [("A sensor measures every bead", "mede cada cordão"),
                   ("Out of limits: dispenser stops", "a dosadora para"),
                   ("Andon, and hold to the last good unit", "O Andon chama")],
        "example": "First real stop: one monitor affected, not 140.",
        "example_cue": "A primeira parada real",
        "script": "Ela pôs um sensor de visão que mede cada cordão, logo após dosar. Se a largura sai dos "
                  "limites, a dosadora para, e a unidade é retida. O Andon chama o líder. Tudo desde a "
                  "última unidade boa é checado. A primeira parada real veio duas semanas depois. Um "
                  "monitor afetado, não cento e quarenta. Mas por que o bico entupiu?",
    },
    {
        "key": "p13", "num": 13, "title": "Root Cause After the Stop",
        "points": [("Stopping reveals; analysis improves", "Parar revela"),
                   ("Ask why, with evidence", "Por que o bico"),
                   ("Fix it, then standardize", "Então ela pôs")],
        "example": "Adhesive cured in the nozzle during breaks. No purge step in the standard.",
        "example_cue": "O adesivo curou",
        "script": "Parar revela um problema. A análise de causa raiz o transforma em melhoria. Por que o "
                  "bico entupiu? O adesivo curou dentro dele nas pausas. Por quê? Não havia purga após uma "
                  "pausa. Por quê? O padrão nunca previu pausas. Então ela pôs uma purga automática após "
                  "cada pausa, e um monitor de pressão. O PFMEA e o SOP também foram atualizados. Como "
                  "medir o sucesso?",
    },
    {
        "key": "p14", "num": 14, "title": "Measure the Right Things",
        "points": [("First pass yield and escapes", "Veja o rendimento de primeira"),
                   ("tempo de resposta do Andon", "tempo de resposta do Andon"),
                   ("Repeat abnormalities", "anormalidades repetidas")],
        "example": "First pass yield: 97.5% → 99.0%. Escapes: zero in 90 days.",
        "example_cue": "Os resultados de Anjali",
        "script": "Meça resposta e recorrência, não só as paradas. Veja o rendimento de primeira, e os "
                  "escapes ao cliente. Acompanhe o tempo de resposta do Andon, da chamada à chegada da "
                  "ajuda. E veja as anormalidades repetidas. Devem cair. Os resultados de Anjali foram "
                  "claros. O rendimento de primeira subiu um ponto e meio, para noventa e nove por cento. "
                  "Nenhuma vedação escapou em noventa dias. Quem faz tudo funcionar?",
    },
    {
        "key": "p15", "num": 15, "title": "Roles and Your Roadmap",
        "points": [("Operators detect, call and stop", "Operadores detectam"),
                   ("Leaders respond and restore", "Líderes respondem"),
                   ("A 30-60-90 day rollout", "Implante em noventa dias")],
        "example": "Days 0–30: define abnormal. 31–60: detect and train. 61–90: fix top repeats.",
        "example_cue": "Nos primeiros trinta dias",
        "script": "Cada um tem um papel. Operadores detectam, chamam, param e dão fatos. Líderes respondem "
                  "rápido e restauram o padrão. A manutenção mantém sensores e intertravamentos, e a gestão "
                  "protege o direito de parar. Implante em noventa dias. Nos primeiros trinta dias, defina "
                  "o anormal e escolha um piloto. Depois, crie a detecção e treine. Por fim, corrija as "
                  "maiores causas repetidas. Por onde você começa?",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "flow", "items": [
        {"label": "Detect", "icon": "sensor", "with": 0},
        {"label": "Stop", "icon": "lock", "with": 1},
        {"label": "Correct", "icon": "wrench", "with": 2},
        {"label": "Prevent", "icon": "shield", "tone": "good", "with": 2}]},
    "p02": {"type": "versus", "items": [
        {"label": "Without Jidoka", "sub": "Defects travel, found later", "icon": "cross", "tone": "bad", "with": 0},
        {"label": "With Jidoka", "sub": "Caught at the source", "icon": "check", "tone": "good", "with": 2}],
        "then": {"type": "stat", "value": 140, "icon": "warning", "label": "thin seals by morning",
                 "unit": "found at leak test", "with": "example"}},
    "p03": {"type": "timeline", "items": [
        {"label": "Loom stops on a broken thread", "sub": "Early 1900s", "icon": "gear", "with": 0},
        {"label": "Pillar of TPS", "sub": "TPS", "icon": "stack", "with": 2},
        {"label": "No defects moved on", "sub": "Today", "icon": "shield", "tone": "good", "with": "example"}]},
    "p04": {"type": "versus", "items": [
        {"label": "Watching one machine", "sub": "All shift", "icon": "search", "tone": "bad", "with": 0},
        {"label": "Running two stations", "sub": "And solving problems", "icon": "person", "tone": "good", "with": "example"}]},
    "p05": {"type": "icons", "items": [
        {"label": "Define normal", "icon": "clipboard", "with": 0},
        {"label": "Sense the drift", "icon": "sensor", "with": 1},
        {"label": "Tests, monitors", "icon": "test", "with": 2}],
        "then": {"type": "stat", "value": 2.0, "decimals": 1, "suffix": "–2.4 mm", "icon": "pin", "label": "normal bead width",
                 "unit": "no gaps", "with": "example"}},
    "p06": {"type": "steps", "items": [
        {"label": "Stop or contain", "with": 0},
        {"label": "Correct", "with": 1},
        {"label": "Prevent", "with": 2}]},
    "p07": {"type": "versus", "items": [
        {"label": "Plain automation", "sub": "Kept dispensing all night", "icon": "gear", "tone": "bad", "with": 0},
        {"label": "Jidoka", "sub": "Stops and calls", "icon": "sensor", "tone": "good", "with": 1}]},
    "p08": {"type": "icons", "items": [
        {"label": "No defect forward", "icon": "lock", "with": 0},
        {"label": "No abnormality hidden", "icon": "search", "with": 1},
        {"label": "No repeat without action", "icon": "key", "tone": "good", "with": 2}]},
    "p09": {"type": "icons", "items": [
        {"label": "Green: normal", "sub": "Keep to standard", "icon": "check", "tone": "good", "with": 0},
        {"label": "Yellow: help", "sub": "Leader comes fast", "icon": "person", "with": 1},
        {"label": "Red: stop", "sub": "Contain, escalate", "icon": "warning", "tone": "bad", "with": 2}]},
    "p10": {"type": "bars", "label": "", "note": "Andon calls per week", "with": 2, "items": [
        {"label": "Before", "value": 10, "with": 2},
        {"label": "Month 1", "value": 20, "with": "example"},
        {"label": "Month 3", "value": 10, "tone": "good", "with": "example"}]},
    "p11": {"type": "ladder", "top": "STRONGEST", "bottom": "WEAKEST", "items": [
        {"label": "Eliminate or prevent", "icon": "shape", "with": 0},
        {"label": "Detect and stop", "icon": "sensor", "with": 1},
        {"label": "Warn", "icon": "warning", "with": 2},
        {"label": "Inspect later", "icon": "search", "with": 2}]},
    "p12": {"type": "flow", "items": [
        {"label": "Sensor checks every bead", "icon": "sensor", "with": 0},
        {"label": "Dispenser stops", "icon": "lock", "with": 1},
        {"label": "Andon, hold to last good", "icon": "warning", "with": 2}],
        "then": {"type": "compare", "before": {"label": "Before", "value": 140}, "after": {"label": "With Jidoka", "value": 1},
                 "unit": "monitors affected per nozzle problem", "with": "example"}},
    "p13": {"type": "steps", "items": [
        {"label": "Nozzle blocked", "with": 1},
        {"label": "Adhesive cured in breaks", "with": "example"},
        {"label": "No purge step", "with": "example"},
        {"label": "Auto-purge + pressure monitor", "with": 2}]},
    "p14": {"type": "compare", "before": {"label": "Before", "value": 97.5}, "after": {"label": "After", "value": 99.0},
            "decimals": 1, "suffix": "%", "unit": "first pass yield", "note": "Zero escapes in 90 days", "with": "example"},
    "p15": {"type": "timeline", "items": [
        {"label": "Define abnormal, pilot", "sub": "Days 0–30", "icon": "clipboard", "with": 2},
        {"label": "Detect, train", "sub": "31–60", "icon": "sensor", "with": 2},
        {"label": "Fix top repeats", "sub": "61–90", "icon": "check", "tone": "good", "with": 2}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "What makes Jidoka different from ordinary automation?",
        "options": ["It runs faster",
                    "It detects a defined abnormality, stops, and calls a person",
                    "It needs no people at all"],
        "correct": 1,
        "explanation": "Automation does the work; Jidoka also judges it. It stops on a defined abnormality and "
                       "signals for human help, so defects don't multiply.",
        "q_script": "Teste rápido. O que diferencia Jidoka da automação comum? Pense uns segundos.",
        "a_script": "É a segunda. Ela detecta uma anormalidade definida, para sozinha e chama alguém. Assim "
                    "os defeitos não se multiplicam.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "An operator sees an abnormal seal, but the line is behind target. What should she do?",
        "options": ["Keep going and report it at the end of the shift",
                    "Call Andon and hold the unit, as the stop rules say",
                    "Fix it quietly herself and carry on"],
        "correct": 1,
        "explanation": "No defect forward, no abnormality hidden. Calling Andon and holding the unit protects "
                       "the customer, even when output is behind.",
        "q_script": "Mais uma, agora um cenário. Uma operadora vê uma vedação anormal, mas a linha está atrás "
                    "da meta. O que ela deve fazer? Pense.",
        "a_script": "Acione o Andon e retenha a unidade, como mandam as regras. Nenhum defeito adiante, "
                    "nenhuma anormalidade escondida, mesmo atrasada.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
