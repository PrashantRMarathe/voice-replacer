"""yamazumi in Portuguese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Portuguese neural female voice (pt-BR-FranciscaNeural).

  bash tools/build_hindi.sh yamazumi_pt --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "yz_pt"
NAME = "yamazumi_pt"
LANG = "pt"
VOICE = "pt-BR-FranciscaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Portuguese script for the voice. Longest first.
SPOKEN = {
    "Zero Defects": "zírou difécts",
    "Yamazumi": "Iamazúmi",
    "Heijunka": "Reidjúnca",
    "Gemba": "Guêmba",
    "TAKT": "táct",
    "ECRS": "é cê érre ésse",
    "SMED": "esméd",
    "ESD": "é ésse dê",
    "SOP": "ésse ó pê",
    "A": "á",
    "B": "bê",
    "C": "cê",
    "D": "dê",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Toda tarde, a célula de set-top box da Meera atrasa. Três operadores esperam, e um se "
    "afoga em parafusos. Ninguém é preguiçoso. O trabalho só está mal distribuído. Nesta "
    "aula, você vai aprender Yamazumi, um gráfico simples que mostra onde o trabalho acumula. "
    "E vai ver como Meera rebalanceia a linha com dados reais."
)
OUTRO_SCRIPT = (
    "Então, três coisas para lembrar. Meça o trabalho real, não o melhor caso. Empilhe contra "
    "o TAKT para ver onde acumula. E rebalanceie com cuidado, nunca à custa de segurança ou "
    "qualidade. Sua ação esta semana: cronometre um posto da sua linha e desenhe a barra dele "
    "contra o TAKT. Ótimo trabalho nesta aula. A seguir, você vai aprender Zero Defects, a "
    "última aula do curso."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Yamazumi Is",
        "points": [("A stacked bar chart of work per station", "É um gráfico de barras empilhadas"),
                   ("Japanese: 'piling up'", "A palavra japonesa significa"),
                   ("Each bar: one operator's tasks", "Cada barra empilha"),
                   ("Above the TAKT line = can't keep up", "Barra acima da linha")],
        "example": "Meera's set-top box cell: four operators, four stacked bars, one TAKT line.",
        "example_cue": "Esta é a célula da Meera",
        "script": "Então, o que é Yamazumi? É um gráfico de barras empilhadas do trabalho em cada posto. A "
                  "palavra japonesa significa empilhar. Cada barra empilha as tarefas de um operador, em "
                  "segundos. Uma linha horizontal marca o TAKT, o ritmo que o cliente precisa. Barra acima "
                  "da linha não acompanha. Ele transforma estudos de tempo numa conversa de balanceamento. "
                  "Esta é a célula da Meera, com quatro operadores. Já vê o problema?",
    },
    {
        "key": "p02", "num": 2, "title": "Purpose & Benefits",
        "points": [("Imbalance, waiting, overload at a glance", "Você vê desequilíbrio"),
                   ("Objective basis for staffing", "Ele dá uma base objetiva"),
                   ("Shows where cross-training helps", "Também mostra onde"),
                   ("Never replaces engineering checks", "Mas o Yamazumi nunca substitui")],
        "example": "One operator waits while another fights a long screw-fastening job — moving one small "
                   "task could smooth the flow.",
        "example_cue": "Na célula da Meera",
        "script": "Para quê? Porque o gráfico torna os problemas visíveis. Você vê desequilíbrio, espera e "
                  "sobrecarga num relance. Ele dá uma base objetiva para o efetivo, sem achismo. Também "
                  "mostra onde o treinamento cruzado ajudaria. Na célula da Meera, um operador espera e "
                  "outro luta com um longo aparafusamento. Mover uma tarefinha pode suavizar o fluxo. Mas o "
                  "Yamazumi nunca substitui as checagens de engenharia. Primeiro, você precisa de três "
                  "tempos-chave.",
    },
    {
        "key": "p03", "num": 3, "title": "TAKT, Cycle & Work Content",
        "points": [("TAKT: net time ÷ good units needed", "É o tempo líquido disponível"),
                   ("Cycle time: how often a unit leaves", "Tempo de ciclo é"),
                   ("Work content: sum of manual tasks", "Conteúdo de trabalho é"),
                   ("Keep machine time separate", "Separe o tempo de máquina")],
        "example": "420 net minutes ÷ 840 units = TAKT of 30 seconds. Station B needs 35.",
        "example_cue": "Meera tem quatrocentos",
        "script": "Primeiro, o TAKT. É o tempo líquido disponível dividido pelas unidades boas pedidas. "
                  "Tempo de ciclo é a frequência real de saída de um posto. Conteúdo de trabalho é a soma "
                  "das tarefas manuais numa unidade. Separe o tempo de máquina. Meera tem quatrocentos e "
                  "vinte minutos líquidos. A demanda é de oitocentas e quarenta unidades. Isso dá um TAKT "
                  "de trinta segundos. O posto B precisa de trinta e cinco. Dá conta sozinho?",
    },
    {
        "key": "p04", "num": 4, "title": "Chart Structure",
        "points": [("One bar per operator or station", "Desenhe uma barra vertical"),
                   ("Seconds up the side, TAKT line across", "O eixo vertical"),
                   ("Each block = a task, in order", "Cada bloco colorido"),
                   ("Colors show task types, not scores", "As cores mostram tipos de tarefa")],
        "example": "Station A stacks to 22 seconds; Station B reaches 35, well above the line.",
        "example_cue": "No gráfico da Meera",
        "script": "Agora, vamos montar o gráfico. Desenhe uma barra vertical por operador ou posto. O eixo "
                  "vertical mostra segundos. Uma linha horizontal marca o TAKT. Cada bloco colorido é uma "
                  "tarefa, empilhada na ordem do trabalho padrão. As cores mostram tipos de tarefa, nunca "
                  "notas de desempenho. Marque em cada barra amostra e turno. No gráfico da Meera, o posto "
                  "A soma vinte e dois segundos. O posto B chega a trinta e cinco, bem acima da linha. De "
                  "onde vêm esses números?",
    },
    {
        "key": "p05", "num": 5, "title": "Reliable Time Study",
        "points": [("Define where each task starts and ends", "Defina onde cada tarefa"),
                   ("Many cycles, across shifts", "Observe muitos ciclos"),
                   ("Capture walking, stops, changeovers", "Registre também deslocamentos"),
                   ("Separate machine from manual time", "Separe o tempo de máquina")],
        "example": "Firmware flashing runs while the operator fastens screws, so Meera times each element "
                   "separately.",
        "example_cue": "Na célula da Meera",
        "script": "Vêm da observação real no Gemba. O gráfico vale o que valem os dados. Defina onde cada "
                  "tarefa começa e termina. Observe muitos ciclos, em vários turnos, não só o mais rápido. "
                  "Registre também deslocamentos, pequenas paradas e trocas. Separe o tempo de máquina do "
                  "manuseio manual. Na célula da Meera, a gravação do firmware roda enquanto o operador "
                  "aperta parafusos. Então ela cronometra cada elemento à parte. Que tipos de trabalho você "
                  "vai achar?",
    },
    {
        "key": "p06", "num": 6, "title": "Classifying the Work",
        "points": [("Value-added: what the customer wants", "O que agrega valor muda"),
                   ("Necessary non-value-added: checks, traceability", "O necessário sem valor"),
                   ("Waste: searching, walking, waiting", "Desperdício é procurar"),
                   ("ECRS — but keep quality & safety checks", "Questione cada passo")],
        "example": "Meera's operator walks 5 seconds to fetch screws. Point-of-use bins remove that waste.",
        "example_cue": "O operador da Meera anda",
        "script": "Você vai achar três tipos de trabalho. O que agrega valor muda o produto como o cliente "
                  "quer. O necessário sem valor cobre checagens e rastreabilidade obrigatórias. Desperdício "
                  "é procurar, andar e esperar. Questione cada passo com ECRS: eliminar, combinar, "
                  "reorganizar, simplificar. Mas nunca tire checagens obrigatórias de qualidade ou "
                  "segurança. O operador da Meera anda cinco segundos para pegar parafusos. Caixas no ponto "
                  "de uso eliminam isso. Agora dá para mapear o estado atual.",
    },
    {
        "key": "p07", "num": 7, "title": "Building Current State",
        "points": [("Approved demand → TAKT", "Comece pela demanda aprovada"),
                   ("One bar per station, TAKT line drawn", "Monte uma barra por posto"),
                   ("Check the chart against reality", "Depois vá ao chão de fábrica"),
                   ("A short bar ≠ spare capacity", "barra curta não prova")],
        "example": "TAKT 30 s: A = 22, B = 35, C = 27, D = 20. B is 5 seconds over — the first priority.",
        "example_cue": "Este é o estado atual da Meera",
        "script": "Comece pela demanda aprovada e calcule o TAKT. Monte uma barra por posto, empilhe cada "
                  "tarefa e trace a linha do TAKT. Depois vá ao chão de fábrica e compare o gráfico com a "
                  "realidade. Este é o estado atual da Meera. O posto A leva vinte e dois segundos, e o B, "
                  "trinta e cinco. O C leva vinte e sete, e o D, vinte. O posto B está cinco segundos acima "
                  "do TAKT. É a primeira prioridade. E lembre: barra curta não prova que sobra capacidade.",
    },
    {
        "key": "p08", "num": 8, "title": "Line Balancing",
        "points": [("Move tasks or improve methods", "Balancear é mover"),
                   ("Not perfectly equal bars", "A meta não é barras perfeitamente iguais"),
                   ("Respect layout, sequence, skills, checks", "Respeite layout"),
                   ("Try ECRS before adding people", "Tente ECRS")],
        "example": "A 5-second labeling task moves from B to D: B = 30, D = 25. Then pilot and re-measure.",
        "example_cue": "Meera acha uma etiquetagem de cinco segundos",
        "script": "Balancear é mover tarefas viáveis, ou melhorar métodos, para que todo posto aguente o "
                  "ritmo. A meta não é barras perfeitamente iguais. Respeite layout, sequência, "
                  "dispositivos, habilidades e checagens de qualidade. Tente ECRS antes de pôr gente. Meera "
                  "acha uma etiquetagem de cinco segundos que não depende do resto do B. Ela a passa para o "
                  "posto D. O B cai para trinta, e o D sobe para vinte e cinco. Depois ela testa e mede de "
                  "novo.",
    },
    {
        "key": "p09", "num": 9, "title": "Manpower & Efficiency",
        "points": [("Manual work ÷ TAKT, round up", "Some o trabalho manual"),
                   ("Balance efficiency: work vs capacity", "A eficiência de balanceamento compara"),
                   ("A planning floor, not a promise", "Trate isso como piso de planejamento"),
                   ("Prove output before cutting people", "Nunca corte operadores")],
        "example": "104 seconds of work at a 30-second TAKT = 4 operators; efficiency about 87%.",
        "example_cue": "A célula da Meera tem cento",
        "script": "Quantas pessoas precisa mesmo? Some o trabalho manual, divida pelo TAKT e arredonde para "
                  "cima. A célula da Meera tem cento e quatro segundos de trabalho. Com TAKT de trinta "
                  "segundos, são quatro operadores. A eficiência de balanceamento compara trabalho "
                  "atribuído e capacidade. A dela é uns oitenta e sete por cento. Trate isso como piso de "
                  "planejamento, não promessa. Nunca corte operadores antes de provar produção boa, segura "
                  "e constante.",
    },
    {
        "key": "p10", "num": 10, "title": "Bottlenecks & Machines",
        "points": [("Not every long bar is an operator bottleneck", "Nem toda barra longa"),
                   ("Shared machines need their own check", "Máquinas rodam"),
                   ("Split manual, automatic, loading, waiting", "Separe tempo manual"),
                   ("Adjust for uptime, changeovers, yield", "Depois ajuste por disponibilidade")],
        "example": "Two audio testers: 160 units/hour on paper — about 140 good ones in reality.",
        "example_cue": "Veja na tela os dois testadores",
        "script": "Um erro comum. Nem toda barra longa é gargalo de operador. Máquinas rodam enquanto as "
                  "pessoas trabalham, então equipamento compartilhado precisa da própria checagem de "
                  "capacidade. Separe tempo manual, ciclo automático, carga e espera. Depois ajuste por "
                  "disponibilidade, trocas e rendimento de primeira. Veja na tela os dois testadores da "
                  "linha de áudio. No papel, fazem cento e sessenta unidades por hora. Na prática, umas "
                  "cento e quarenta boas. Você teria planejado isso?",
    },
    {
        "key": "p11", "num": 11, "title": "Mixed-Model Lines",
        "points": [("One chart can hide trouble", "Aí um só gráfico pode esconder"),
                   ("Model-specific bars, worst case", "Então use barras por modelo"),
                   ("Flexible, qualified staff", "Planeje equipe flexível e qualificada"),
                   ("Heijunka and SMED smooth the mix", "E use Heijunka")],
        "example": "Averages 27 s across the mix, but 42 s on the audio model — a long batch piles up work "
                   "fast.",
        "example_cue": "Um posto pode ter média",
        "script": "E se a sua linha faz vários modelos? Aí um só gráfico pode esconder problemas. Um posto "
                  "pode ter média de vinte e sete segundos no mix. Mas no modelo de áudio, precisa de "
                  "quarenta e dois. Rode um lote longo desse modelo, e o trabalho se acumula rápido. Então "
                  "use barras por modelo e cheque o pior caso. Planeje equipe flexível e qualificada. E use "
                  "Heijunka e SMED para suavizar o mix. Como saber se o novo balanceamento funcionou?",
    },
    {
        "key": "p12", "num": 12, "title": "KPIs & Verification",
        "points": [("A balanced chart is a hypothesis", "Um gráfico balanceado é só"),
                   ("Leading: standard-work adherence", "Acompanhe indicadores de tendência"),
                   ("Lagging: good output, defects, UPPH", "E os de resultado"),
                   ("Check ergonomics with operators", "cheque a ergonomia")],
        "example": "Plan attainment counts good units against the plan; first-pass yield counts units "
                   "passing first time.",
        "example_cue": "Atingimento do plano conta",
        "script": "Um gráfico balanceado é só uma hipótese. Você prova com resultados. Acompanhe "
                  "indicadores de tendência, como aderência ao trabalho padrão. E os de resultado, como "
                  "produção boa, defeitos e unidades por pessoa-hora. Mantenha as definições consistentes. "
                  "Na tela, duas medidas parecem iguais, mas não são. Atingimento do plano conta unidades "
                  "boas contra o plano. Rendimento de primeira conta as que passam de primeira. E após "
                  "qualquer mudança, cheque a ergonomia com os operadores.",
    },
    {
        "key": "p13", "num": 13, "title": "Case: Set-Top Box Cell",
        "points": [("Before: B capped output near 103/hour", "Antes, o posto B limitava"),
                   ("After: B down to 30 seconds", "Após o piloto"),
                   ("About 116 good/hour vs 120 theoretical", "A produção subiu"),
                   ("Done only after two stable weeks", "Ela só deu por concluído")],
        "example": "Short of 120 is normal: uptime and yield always cost something.",
        "example_cue": "E isso é normal",
        "script": "Vamos ver como foi a mudança da Meera. Antes, o posto B limitava a célula a cerca de "
                  "cento e três unidades por hora. Após o piloto, o posto B caiu para trinta segundos. A "
                  "produção subiu para umas cento e dezesseis unidades boas por hora. Abaixo das cento e "
                  "vinte teóricas. E isso é normal, porque disponibilidade e rendimento sempre custam algo. "
                  "Ela só deu por concluído após duas semanas estáveis. O que você checaria depois?",
    },
    {
        "key": "p14", "num": 14, "title": "Do's & Don'ts",
        "points": [("Measure real work, keep data current", "Meça o trabalho real"),
                   ("Involve operators, Quality, Engineering", "Envolva operadores"),
                   ("Protect safety, ESD, testing, traceability", "Proteja segurança, ESD"),
                   ("No best-case times, no headcount cutting", "Não use tempos de ciclo do melhor caso")],
        "example": "Removing a barcode check looks like 6 seconds saved. It's not a balance — it's a "
                   "traceability risk.",
        "example_cue": "Tirar a checagem de código de barras",
        "script": "Algumas regras firmes. Meça o trabalho real e mantenha os dados atualizados. Envolva "
                  "operadores, Qualidade e Engenharia. Proteja segurança, ESD, teste e rastreabilidade. Não "
                  "use tempos de ciclo do melhor caso. E não use o Yamazumi para cortar pessoal, ou ninguém "
                  "mais mostra dados reais. Uma armadilha. Tirar a checagem de código de barras parece "
                  "poupar seis segundos. Não é balanceamento. É risco de rastreabilidade. Sua equipe "
                  "perceberia?",
    },
    {
        "key": "p15", "num": 15, "title": "90-Day Roadmap",
        "points": [("Days 1–30: pilot line, time studies, baseline", "Nos primeiros trinta dias"),
                   ("Days 31–60: ECRS, rebalance, qualify", "Nos próximos trinta"),
                   ("Days 61–90: verify, update SOPs, expand", "Nos últimos trinta"),
                   ("Keep charts current", "Depois mantenha os gráficos em dia")],
        "example": "An out-of-date chart is worse than no chart at all.",
        "example_cue": "Gráfico velho",
        "script": "Pronto para começar? Um plano de noventa dias. Nos primeiros trinta dias, escolha uma "
                  "linha piloto, colete demanda e cronometragens, e monte os gráficos de base. Nos próximos "
                  "trinta, faça oficinas de ECRS, rebalanceie e qualifique operadores. Nos últimos trinta, "
                  "verifique rendimento e produção, atualize os SOP e expanda para linhas parecidas. Depois "
                  "mantenha os gráficos em dia quando demanda, mix ou equipe mudarem. Gráfico velho é pior "
                  "que nenhum.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson). Station bars use the
# current state from p07 (TAKT 30 s).
CURRENT = [("A", 22, None), ("B", 35, "bad"), ("C", 27, None), ("D", 20, None)]


def takt_bars(stations, note, unit, with_="example"):
    return {"type": "bars", "label": "TAKT", "value": 30, "suffix": " s", "note": note, "unit": unit,
            "with": with_, "items": [{"label": f"posto {s}", "value": v, "tone": t, "with": with_}
                                     for s, v, t in stations]}


VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "-", "icon": "stack", "with": 0},
        {"label": "-", "icon": "box", "with": 1},
        {"label": "-", "icon": "person", "with": 2},
        {"label": "TAKT", "icon": "warning", "tone": "bad", "with": 3}],
        "then": takt_bars(CURRENT, "B", "-")},
    "p02": {"type": "icons", "items": [
        {"label": "-", "icon": "search", "with": 0},
        {"label": "-", "icon": "person", "with": 1},
        {"label": "-", "icon": "sequence", "with": 2},
        {"label": "-", "icon": "wrench", "tone": "bad", "with": 3}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "-", "sub": "-", "icon": "screw", "with": "example"},
            {"label": "-", "sub": "-", "icon": "sequence", "with": "example"}]}},
    "p03": {"type": "icons", "items": [
        {"label": "TAKT", "sub": "-", "icon": "clock", "with": 0},
        {"label": "-", "sub": "-", "icon": "sequence", "with": 1},
        {"label": "-", "sub": "-", "icon": "hand", "with": 2},
        {"label": "-", "sub": "-", "icon": "gear", "with": 3}],
        "then": {"type": "stat", "value": 30, "suffix": " s", "icon": "clock", "label": "TAKT",
                 "unit": "420 840", "with": "example"}},
    "p04": takt_bars([("A", 22, None), ("B", 35, "bad")], "B",
                     "TAKT", with_=0),
    "p05": {"type": "flow", "items": [
        {"label": "-", "icon": "pin", "with": 0},
        {"label": "-", "icon": "clock", "with": 1},
        {"label": "-", "icon": "walk", "with": 2},
        {"label": "-", "icon": "gear", "tone": "good", "with": 3}]},
    "p06": {"type": "icons", "items": [
        {"label": "-", "icon": "check", "tone": "good", "with": 0},
        {"label": "-", "icon": "shield", "with": 1},
        {"label": "-", "icon": "cross", "tone": "bad", "with": 2},
        {"label": "ECRS", "icon": "wrench", "with": 3}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "s 5", "sub": "-", "icon": "walk", "with": "example"},
            {"label": "-", "sub": "-", "icon": "tray", "with": "example"}]}},
    "p07": takt_bars(CURRENT, "B s 5", "-"),
    "p08": {"type": "icons", "items": [
        {"label": "-", "icon": "sequence", "with": 0},
        {"label": "-", "icon": "scale", "with": 1},
        {"label": "-", "icon": "clipboard", "with": 2},
        {"label": "ECRS", "icon": "person", "with": 3}],
        "then": takt_bars([("A", 22, None), ("B", 30, "good"), ("C", 27, None), ("D", 25, None)],
                          "s B D 5", "-")},
    "p09": {"type": "stat", "value": 4, "suffix": "-", "icon": "person", "label": "s s TAKT 104 30",
            "unit": "87", "with": "example"},
    "p10": {"type": "icons", "items": [
        {"label": "-", "icon": "person", "with": 0},
        {"label": "-", "icon": "gear", "with": 1},
        {"label": "-", "icon": "clock", "with": 2},
        {"label": "-", "icon": "chartDown", "with": 3}],
        "then": {"type": "compare", "before": {"label": "-", "value": 160}, "after": {"label": "-", "value": 140},
                 "unit": "-", "note": "-", "with": "example"}},
    "p11": {"type": "bars", "label": "TAKT", "value": 30, "suffix": " s", "note": "-",
            "unit": "-", "with": "example", "items": [
        {"label": "-", "value": 27, "with": "example"},
        {"label": "-", "value": 42, "tone": "bad", "with": "example"}]},
    "p12": {"type": "icons", "items": [
        {"label": "-", "icon": "test", "with": 0},
        {"label": "-", "icon": "clipboard", "with": 1},
        {"label": "UPPH", "icon": "chartUp", "with": 2},
        {"label": "-", "icon": "person", "with": 3}]},
    "p13": {"type": "compare", "before": {"label": "-", "value": 103}, "after": {"label": "-", "value": 116},
            "unit": "120", "note": "-", "with": 2},
    "p14": {"type": "icons", "items": [
        {"label": "-", "icon": "clock", "tone": "good", "with": 0},
        {"label": "-", "icon": "person", "tone": "good", "with": 1},
        {"label": "ESD", "icon": "shield", "tone": "good", "with": 2},
        {"label": "-", "icon": "cross", "tone": "bad", "with": 3}]},
    "p15": {"type": "timeline", "items": [
        {"label": "-", "sub": "1 30", "icon": "clock", "with": 0},
        {"label": "ECRS", "sub": "31–60", "icon": "sequence", "with": 1},
        {"label": "SOP", "sub": "61–90", "icon": "chartUp", "with": 2}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "Station 4 runs 33 s against a 30-second TAKT; Station 1 runs 22 s. What should you try "
                    "first?",
        "options": ["Ask station 4's operator to work faster",
                    "Move a feasible task from station 4 to station 1, or improve its method, then pilot and "
                    "re-measure",
                    "Remove a quality check at station 4",
                    "Change the TAKT to 33 seconds"],
        "correct": 1,
        "explanation": "Balancing moves feasible work or improves the method. Pushing people, dropping checks or "
                       "redefining TAKT hides the problem instead of fixing it.",
        "q_script": "Teste rápido, com um cenário. O posto quatro leva trinta e três segundos com TAKT de "
                    "trinta. O posto um leva vinte e dois. O que tentar primeiro? Pense uns segundos.",
        "a_script": "Procure uma tarefa viável para passar do posto quatro ao posto um, ou melhore o método. "
                    "Depois teste e meça de novo. Pressionar pessoas ou tirar checagens não é balancear.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "420 net minutes serve demand of 840 good units. What is the TAKT time?",
        "options": ["20 seconds per unit",
                    "30 seconds per unit",
                    "2 seconds per unit",
                    "60 seconds per unit"],
        "correct": 1,
        "explanation": "TAKT = net time ÷ demand = 420 × 60 ÷ 840 = 30 seconds per unit.",
        "q_script": "Mais uma. Sua linha tem quatrocentos e vinte minutos líquidos. A demanda é de oitocentas "
                    "e quarenta unidades boas. Qual é o seu TAKT? Pense um pouco.",
        "a_script": "São trinta segundos por unidade. Converta os minutos em segundos e divida pela demanda.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
