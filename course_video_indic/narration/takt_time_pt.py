"""takt_time in Portuguese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Portuguese neural female voice (pt-BR-FranciscaNeural).

  bash tools/build_hindi.sh takt_time_pt --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "tt_pt"
NAME = "takt_time_pt"
LANG = "pt"
VOICE = "pt-BR-FranciscaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Portuguese script for the voice. Longest first.
SPOKEN = {
    "Uniform Production": "iúniform prodâkchon",
    "Yamazumi": "Iamazúmi",
    "Heijunka": "Reidjúnca",
    "Kanban": "Cánban",
    "SMED": "esméd",
    "TAKT": "táct",
    "UPPH": "u pê pê agá",
    "UPH": "u pê agá",
    "WIP": "dáblio i pê",
    "SOP": "ésse ó pê",
    "A": "á",
    "B": "bê",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Toda máquina da linha de câmeras do Rohan parecia ocupada. As estações iniciais corriam. "
    "Mas a expedição perdia o caminhão. Como uma linha ocupada atrasa? Nesta aula, você vai "
    "aprender o TAKT time, o ritmo que o cliente define. Vai ver como calcular certo e usar "
    "para balancear, dimensionar e rodar sua linha. Vamos seguir Rohan, engenheiro de "
    "planejamento numa fábrica de câmeras."
)
OUTRO_SCRIPT = (
    "Então, três coisas para lembrar. TAKT é o tempo líquido disponível dividido pela demanda "
    "do cliente. É o ritmo que você precisa, não o tempo que uma estação leva. E planeje para "
    "perdas reais, como paradas e rendimento, não velocidade teórica. Sua ação nesta semana. "
    "Calcule o TAKT de uma das suas linhas e compare com a estação mais lenta. Ótimo trabalho "
    "ao concluir esta aula. A seguir, você vai aprender Uniform Production."
)

# One story thread: Rohan's network-camera plant. 7,200 good cameras/day, 1,200 net
# minutes/day over three shifts -> TAKT 10 s; final test 18 s per unit is the constraint.
# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What TAKT Time Is",
        "points": [("Takt: German for beat, or rhythm", "TAKT vem da"),
                   ("The pace that meets customer demand", "É o ritmo em que"),
                   ("TAKT = net available time ÷ demand", "Divida seu tempo líquido")],
        "example": "420 net minutes ÷ 840 cameras = one camera every 30 seconds.",
        "example_cue": "Digamos que um turno tem",
        "script": "A ideia central é esta. TAKT vem da palavra alemã para batida, ou ritmo. É o ritmo em "
                  "que você precisa terminar unidades para atender a demanda. A fórmula é simples. Divida "
                  "seu tempo líquido disponível pela demanda. Digamos que um turno tem quatrocentos e vinte "
                  "minutos. O cliente precisa de oitocentas e quarenta câmeras. É uma câmera a cada trinta "
                  "segundos. É o tempo que o operador leva de fato? Não.",
    },
    {
        "key": "p02", "num": 2, "title": "Why TAKT Matters",
        "points": [("Links your customer to the shop floor", "O TAKT liga o cliente"),
                   ("No shared pace → overproduction, WIP", "Sem um ritmo comum"),
                   ("Plan staffing, balance work, pace materials", "O TAKT ajuda a planejar")],
        "example": "Rohan's assembly built 1,000 cameras ahead of test. Utilization looked great; the trucks "
                   "still left late.",
        "example_cue": "A montagem dele fez",
        "script": "O TAKT liga o cliente ao chão de fábrica. Sem um ritmo comum, as primeiras estações "
                  "superproduzem e o WIP se acumula. As faltas se escondem, e a expedição vira correria. "
                  "Foi o que aconteceu com Rohan. A montagem dele fez mil câmeras à frente do teste. A "
                  "utilização parecia ótima. Mas os caminhões ainda saíam atrasados. O TAKT ajuda a "
                  "planejar a equipe, balancear o trabalho e ritmar materiais. Mas antes, você precisa dos "
                  "números certos. Por onde começar?",
    },
    {
        "key": "p03", "num": 3, "title": "Net Available Time",
        "points": [("Start with shift length", "Pegue a duração do turno"),
                   ("Subtract planned breaks, meetings, cleaning", "Depois subtraia pausas planejadas"),
                   ("Don't subtract random downtime here", "não subtraia paradas aleatórias"),
                   ("Write down your assumptions", "anote suas premissas")],
        "example": "480 min shift − breaks − a short meeting = 420 net minutes.",
        "example_cue": "Um turno de oito horas",
        "script": "Comece pelo tempo líquido disponível. Pegue a duração do turno. Depois subtraia pausas "
                  "planejadas, reuniões e limpeza planejada. Um turno de oito horas tem quatrocentos e "
                  "oitenta minutos. Tire as pausas e uma reunião curta, e você tem quatrocentos e vinte. "
                  "Mas não subtraia paradas aleatórias aqui. Essa perda você trata ao checar a capacidade. "
                  "Seja consistente e anote suas premissas. E a outra metade da fórmula?",
    },
    {
        "key": "p04", "num": 4, "title": "Customer Demand",
        "points": [("Demand and time: same period", "A demanda deve cobrir"),
                   ("Good units needed, not units started", "Use as unidades boas"),
                   ("Mixed models: check each one", "Numa linha de modelos mistos"),
                   ("Recalculate when demand or shifts change", "recalcule sempre que")],
        "example": "Daily demand with one shift's time = nonsense.",
        "example_cue": "Misturar demanda diária",
        "script": "A demanda deve cobrir o mesmo período do seu tempo. Com demanda diária, use o tempo "
                  "líquido diário. Misturar demanda diária com o tempo de um turno não faz sentido. Use as "
                  "unidades boas que o cliente precisa, não as que inicia. Numa linha de modelos mistos, o "
                  "TAKT total é um guia. Mas a capacidade de cada modelo deve ser checada. E recalcule "
                  "sempre que a demanda ou os turnos mudarem. Qual a diferença entre TAKT e tempo de ciclo?",
    },
    {
        "key": "p05", "num": 5, "title": "TAKT vs Cycle vs Lead Time",
        "points": [("TAKT: the pace you need", "TAKT é o ritmo que você precisa"),
                   ("Cycle time: what a station takes", "Tempo de ciclo é"),
                   ("Lead time: the whole journey", "Lead time é"),
                   ("Cycle > TAKT = can't keep up", "Se o tempo de ciclo")],
        "example": "One of Rohan's lines: final test 38 s vs TAKT 30 s. It needed improvement, or a second "
                   "tester.",
        "example_cue": "Numa das linhas do Rohan",
        "script": "Esta é a confusão mais comum. TAKT é o ritmo que você precisa. Tempo de ciclo é o que "
                  "uma estação leva de fato, medido no chão de fábrica. Lead time é a jornada toda, com "
                  "esperas e movimentações. Se o tempo de ciclo for maior que o TAKT, a estação não "
                  "acompanha. Numa das linhas do Rohan, o teste final levava trinta e oito segundos, contra "
                  "um TAKT de trinta. Precisava de melhoria, ou de um segundo testador. Sempre defina antes "
                  "o início e o fim.",
    },
    {
        "key": "p06", "num": 6, "title": "Pitch, UPH and UPPH",
        "points": [("UPH: the hourly rate you need", "Unidades por hora"),
                   ("Pitch: time to fill one pack", "Pitch é"),
                   ("UPPH: good output per person-hour", "UPPH mede"),
                   ("Theory isn't output", "teoria não é produção")],
        "example": "TAKT 24 s → 150 units an hour. Pack of 20 → a pitch of 8 minutes.",
        "example_cue": "Com um TAKT de",
        "script": "O TAKT se liga a outros números úteis. Unidades por hora, ou UPH, é a taxa horária "
                  "necessária. Pitch é o tempo para encher uma embalagem padrão. Com um TAKT de vinte e "
                  "quatro segundos, você precisa de cento e cinquenta unidades por hora. Uma embalagem de "
                  "vinte dá um pitch de oito minutos. UPPH mede a produção boa por hora-pessoa. Mas teoria "
                  "não é produção. A vazão real depende da disponibilidade e do rendimento. Como balancear "
                  "o trabalho?",
    },
    {
        "key": "p07", "num": 7, "title": "Balancing with Yamazumi",
        "points": [("Time each work element", "Divida cada tarefa"),
                   ("Stack each operator's work as a bar", "Empilhe o trabalho de cada operador"),
                   ("Draw the TAKT line across", "Depois trace a linha do TAKT"),
                   ("Move or redesign within safety & skill", "Então mova ou redesenhe")],
        "example": "TAKT 40 s: Operator A has 52 s of work, Operator B only 25 s.",
        "example_cue": "Numa célula do Rohan",
        "script": "Use um gráfico Yamazumi. Divida cada tarefa em elementos repetíveis e cronometre. "
                  "Empilhe o trabalho de cada operador numa barra. Depois trace a linha do TAKT. Barra "
                  "acima da linha está sobrecarregada. Numa célula do Rohan, o TAKT era quarenta segundos. "
                  "O operador A tinha cinquenta e dois segundos. O B, só vinte e cinco. Então mova ou "
                  "redesenhe tarefas, nos limites de segurança e habilidade. Quantas pessoas você precisa?",
    },
    {
        "key": "p08", "num": 8, "title": "Minimum Operators",
        "points": [("Work content ÷ TAKT, round up", "Divida o trabalho manual total"),
                   ("A starting point only", "trate isso como ponto de partida"),
                   ("Use a stable time study", "Use um estudo de tempos estável")],
        "example": "310 s of work ÷ 40 s TAKT = 7.75 → at least 8 operators.",
        "example_cue": "A célula do Rohan tinha",
        "script": "Eis uma estimativa rápida. Divida o trabalho manual total pelo TAKT e arredonde para "
                  "cima. A célula do Rohan tinha trezentos e dez segundos de trabalho por câmera. Com um "
                  "TAKT de quarenta, dá sete vírgula sete cinco. Então são no mínimo oito operadores. Mas "
                  "trate isso como ponto de partida. Deslocamento, abastecimento, qualidade e habilidade "
                  "contam. Use um estudo de tempos estável, não o melhor ciclo. O que limita sua produção?",
    },
    {
        "key": "p09", "num": 9, "title": "Bottlenecks & Parallel Stations",
        "points": [("The bottleneck limits good output", "É a etapa que limita"),
                   ("Capacity = 3,600 ÷ cycle time", "A capacidade horária de uma estação"),
                   ("Apply uptime and first pass yield", "Aplique disponibilidade"),
                   ("Evidence before buying a machine", "Confira as evidências")],
        "example": "Two testers at 50 s = 144 attempts an hour → about 127 good units after uptime and "
                   "yield.",
        "example_cue": "Dois testadores a cinquenta",
        "script": "O gargalo. É a etapa que limita sua produção boa. A capacidade horária de uma estação é "
                  "três mil e seiscentos segundos, divididos pelo ciclo. Dois testadores a cinquenta "
                  "segundos dão cento e quarenta e quatro tentativas por hora. Mas testadores param, e "
                  "algumas unidades falham. Aplique disponibilidade e rendimento de primeira, e você tem "
                  "umas cento e vinte e sete unidades boas. Confira as evidências antes de comprar outra "
                  "máquina. E modelos mistos?",
    },
    {
        "key": "p10", "num": 10, "title": "Mixed Models & Heijunka",
        "points": [("One TAKT doesn't fit every model", "Um único TAKT"),
                   ("Check each model's station times", "Então confira os tempos"),
                   ("Heijunka: level volume and mix", "Use Heijunka"),
                   ("SMED: cut changeover losses", "use SMED")],
        "example": "60% Model A, 40% Model B with a longer test: schedule all the Bs together and test "
                   "drowns.",
        "example_cue": "Digamos que sessenta por cento",
        "script": "Um único TAKT não garante que todo modelo caiba. Digamos que sessenta por cento da "
                  "demanda do Rohan é o Modelo A, e quarenta por cento é o Modelo B. O Modelo B precisa de "
                  "um teste mais longo. Se o plano juntar todos os B, o teste fica afogado, mesmo com a "
                  "média boa. Então confira os tempos de estação de cada modelo. Use Heijunka para nivelar "
                  "volume e mix. E use SMED para cortar perdas de troca. E os materiais?",
    },
    {
        "key": "p11", "num": 11, "title": "Material Flow & Kanban",
        "points": [("TAKT sets the material rhythm", "O TAKT também dita"),
                   ("Kanban: lead time, container size", "As quantidades de Kanban"),
                   ("WIP limits between processes", "Defina limites de WIP"),
                   ("Don't release work just to stay busy", "Não libere novas ordens")],
        "example": "TAKT 30 s, tote of 40 → lasts 20 minutes; replenishment must beat that.",
        "example_cue": "Com um TAKT de trinta segundos",
        "script": "O TAKT também dita o ritmo do material. Com um TAKT de trinta segundos, uma caixa de "
                  "quarenta peças dura vinte minutos. Então o abastecimento deve chegar antes de acabar, "
                  "com alguma proteção para variação. As quantidades de Kanban também dependem do lead time "
                  "e do tamanho da caixa. Defina limites de WIP entre processos. E eis uma regra firme. Não "
                  "libere novas ordens só para manter toda estação ocupada. E como rodar o dia?",
    },
    {
        "key": "p12", "num": 12, "title": "Hourly Plan vs Actual",
        "points": [("Planned = net seconds ÷ TAKT", "As unidades planejadas são"),
                   ("Compare actual with plan", "Digamos que você faz"),
                   ("Record why: downtime, rejects, material", "Agora registre o porquê"),
                   ("Don't blame operator speed", "Não culpe sempre")],
        "example": "TAKT 30 s → 120 planned an hour. Made 108 = 90%, a gap of 12.",
        "example_cue": "Com um TAKT de trinta segundos",
        "script": "Use um quadro horário de planejado versus real. As unidades planejadas são os segundos "
                  "líquidos da hora, divididos pelo TAKT. Com um TAKT de trinta segundos, planeje cento e "
                  "vinte câmeras boas. Digamos que você faz cento e oito. São noventa por cento, lacuna de "
                  "doze. Agora registre o porquê. Parada, refugo, material ou equipe. Não culpe sempre a "
                  "velocidade do operador. Pronto para o caso do Rohan?",
    },
    {
        "key": "p13", "num": 13, "title": "Case Study: Camera Plant",
        "points": [("7,200 good cameras a day, 1,200 net min", "A fábrica do Rohan precisa expedir"),
                   ("TAKT = 10 seconds", "Então o TAKT é de dez segundos"),
                   ("Test takes 18 s — the constraint", "Mas o teste leva"),
                   ("Two testers ≈ 353 good/hour vs 360", "Dois testadores dão")],
        "example": "2 testers = 400 attempts/hour on paper → ≈ 353 good with real uptime and yield. Target: "
                   "360.",
        "example_cue": "Com disponibilidade e rendimento reais",
        "script": "A fábrica do Rohan precisa expedir sete mil e duzentas câmeras boas por dia. Tem mil e "
                  "duzentos minutos líquidos, em três turnos. Então o TAKT é de dez segundos. Lente e "
                  "montagem são mais rápidas. Mas o teste leva dezoito segundos. Dois testadores dão "
                  "quatrocentas tentativas por hora, no papel. Com disponibilidade e rendimento reais, são "
                  "umas trezentas e cinquenta e três boas. A meta é trezentas e sessenta. O que você faria?",
    },
    {
        "key": "p14", "num": 14, "title": "Common Mistakes",
        "points": [("DO use approved demand & net time", "Use a demanda aprovada"),
                   ("DO update TAKT when things change", "Atualize o TAKT"),
                   ("DON'T confuse it with cycle time", "Não confunda com"),
                   ("DON'T skip tests, steps or breaks", "nunca busque velocidade pulando testes, passos do SOP")],
        "example": "Rohan improved tester uptime and trimmed the test cycle before buying a third tester.",
        "example_cue": "Rohan melhorou a disponibilidade",
        "script": "Rohan melhorou a disponibilidade dos testadores e encurtou o teste, antes de comprar um "
                  "terceiro. Agora, cuidado com erros comuns. Use a demanda aprovada e o tempo líquido "
                  "correto. Atualize o TAKT quando a demanda ou os turnos mudarem. Não confunda com tempo "
                  "de ciclo. Não use horas brutas do turno. E nunca busque velocidade pulando testes, "
                  "passos do SOP ou pausas. Seus líderes explicam os números do TAKT no quadro?",
    },
    {
        "key": "p15", "num": 15, "title": "90-Day Roadmap",
        "points": [("Days 1–30: demand, net time, cycle times", "Nos primeiros trinta dias"),
                   ("Days 31–60: Yamazumi, hourly boards", "Nos trinta seguintes"),
                   ("Days 61–90: verify output & yield, scale", "Nos últimos trinta"),
                   ("Aim: reliable good output", "Lembre a meta")],
        "example": "Reliable good output at the customer's pace — not keeping every station busy.",
        "example_cue": "É produção boa e confiável",
        "script": "Comece com uma linha representativa da sua fábrica. Nos primeiros trinta dias, colete "
                  "demanda, tempo líquido e tempos de ciclo reais, e mapeie o balanceamento atual. Nos "
                  "trinta seguintes, teste Yamazumi, trabalho padrão e quadros horários. Ataque o gargalo. "
                  "Nos últimos trinta, verifique produção e rendimento, treine reservas e expanda. Lembre a "
                  "meta. É produção boa e confiável no ritmo do cliente. Não manter toda estação ocupada.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Takt = beat", "icon": "wave", "with": 0}, {"label": "The pace demand sets", "icon": "clock", "with": 1},
        {"label": "Net time ÷ demand", "icon": "count", "with": 2}],
        "then": {"type": "stat", "value": 30, "suffix": " s", "icon": "camera", "label": "one camera every 30 seconds",
                 "unit": "420 net minutes ÷ 840 cameras", "with": "example"}},
    "p02": {"type": "versus", "items": [
        {"label": "1,000 built ahead of test", "sub": "Busy stations, late trucks", "icon": "stack", "with": "example"},
        {"label": "One shared pace", "sub": "Staffing, balance, materials", "icon": "clock", "with": 2}]},
    "p03": {"type": "flow", "items": [
        {"label": "480 min shift", "icon": "clock", "with": 0},
        {"label": "− breaks, meeting, cleaning", "icon": "calendar", "with": 1},
        {"label": "= 420 net minutes", "sub": "Random downtime is not taken off here", "icon": "check", "tone": "good", "with": "example"}]},
    "p04": {"type": "versus", "items": [
        {"label": "Daily demand ÷ one shift", "sub": "Gives nonsense", "icon": "cross", "with": "example"},
        {"label": "Same period for both", "sub": "Good units, not units started", "icon": "calendar", "with": 0}]},
    "p05": {"type": "icons", "items": [
        {"label": "TAKT", "sub": "The pace you need", "icon": "clock", "with": 0},
        {"label": "Cycle time", "sub": "What a station takes", "icon": "gear", "with": 1},
        {"label": "Lead time", "sub": "The whole journey", "icon": "sequence", "with": 2}],
        "then": {"type": "bars", "label": "", "note": "Test can't keep up: improve it, or add a tester", "unit": "seconds per camera", "with": "example", "items": [
            {"label": "TAKT", "value": 30, "tone": "good", "with": "example"},
            {"label": "Final test", "value": 38, "tone": "bad", "with": "example"}]}},
    "p06": {"type": "icons", "items": [
        {"label": "UPH", "sub": "Hourly rate needed", "icon": "chartUp", "with": 0},
        {"label": "Pitch", "sub": "Time to fill a pack", "icon": "box", "with": 1},
        {"label": "UPPH", "sub": "Good output per person-hour", "icon": "person", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "TAKT 24 s", "icon": "clock", "with": "example"},
            {"label": "= 150 units an hour", "icon": "chartUp", "with": "example"},
            {"label": "Pack of 20 = pitch of 8 min", "icon": "box", "tone": "good", "with": "example"}]}},
    "p07": {"type": "icons", "items": [
        {"label": "Time each element", "icon": "clock"}, {"label": "Stack each operator", "icon": "stack"},
        {"label": "Draw the TAKT line", "icon": "sequence"}, {"label": "Move work, safely", "icon": "person"}],
        "then": {"type": "bars", "label": "TAKT", "value": 40, "suffix": " s", "note": "A is overloaded", "unit": "seconds of work per operator", "with": "example", "items": [
            {"label": "Operator A", "value": 52, "tone": "bad", "with": "example"},
            {"label": "Operator B", "value": 25, "with": "example"}]}},
    "p08": {"type": "icons", "items": [
        {"label": "Work ÷ TAKT, round up", "icon": "count", "with": 0},
        {"label": "A starting point", "icon": "sequence", "with": 1},
        {"label": "Stable time study", "icon": "clock", "with": 2}],
        "then": {"type": "stat", "value": 8, "icon": "person", "label": "operators, at least",
                 "unit": "310 s of work ÷ 40 s TAKT = 7.75, rounded up", "with": "example"}},
    "p09": {"type": "icons", "items": [
        {"label": "The bottleneck", "icon": "warning", "tone": "bad"}, {"label": "3,600 ÷ cycle time", "icon": "count"},
        {"label": "Uptime × yield", "icon": "chartUp"}, {"label": "Evidence first", "icon": "search"}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "2 testers at 50 s", "icon": "test", "with": "example"},
            {"label": "144 attempts an hour", "icon": "count", "with": "example"},
            {"label": "≈ 127 good after uptime, yield", "icon": "check", "tone": "good", "with": "example"}]}},
    "p10": {"type": "versus", "items": [
        {"label": "All the Bs together", "sub": "Test drowns", "icon": "stack", "with": "example"},
        {"label": "Level the mix", "sub": "Heijunka + SMED", "icon": "sequence", "with": 2}]},
    "p11": {"type": "stat", "value": 20, "suffix": " min", "icon": "box", "label": "a tote of 40 parts lasts",
            "unit": "at a 30 s TAKT: replenishment must beat it", "with": "example"},
    "p12": {"type": "bars", "label": "", "note": "90%: a gap of 12. Record why.", "unit": "good cameras in one hour, TAKT 30 s", "items": [
        {"label": "Planned", "value": 120, "with": "example"},
        {"label": "Made", "value": 108, "tone": "bad", "with": "example"}]},
    "p13": {"type": "stat", "value": 10, "suffix": " s", "icon": "clock", "label": "TAKT for 7,200 good cameras a day",
            "unit": "1,200 net minutes ÷ 7,200 cameras", "with": 1,
            "then": {"type": "bars", "label": "Target", "value": 360, "unit": "good cameras an hour, two testers", "with": 3, "items": [
                {"label": "On paper", "value": 400, "with": 3},
                {"label": "Real", "value": 353, "tone": "bad", "with": 3}]}},
    "p14": {"type": "icons", "items": [
        {"label": "Approved demand + net time", "icon": "check", "tone": "good"},
        {"label": "Update when things change", "icon": "sequence", "tone": "good"},
        {"label": "Not cycle time", "icon": "cross", "tone": "bad"},
        {"label": "Never skip tests or breaks", "icon": "warning", "tone": "bad"}]},
    "p15": {"type": "timeline", "items": [
        {"label": "Demand, net time, cycle times", "sub": "Days 1–30", "icon": "clipboard", "with": 0},
        {"label": "Yamazumi, hourly boards", "sub": "31–60", "icon": "stack", "with": 1},
        {"label": "Verify output and yield, scale", "sub": "61–90", "icon": "chartUp", "with": 2}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "A shift has 25,200 net seconds and the customer needs 840 units. What is the TAKT time?",
        "options": ["20 seconds", "30 seconds", "40 seconds"],
        "correct": 1,
        "explanation": "TAKT = net available time ÷ demand = 25,200 ÷ 840 = 30 seconds per unit.",
        "q_script": "Teste rápido. Um turno tem vinte e cinco mil e duzentos segundos líquidos. O cliente "
                    "precisa de oitocentas e quarenta unidades. Qual é o TAKT time? Pense um pouco.",
        "a_script": "São trinta segundos. TAKT é tempo líquido disponível dividido pela demanda. Uma unidade "
                    "a cada trinta.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "Final test takes 38 s per unit, but TAKT is 30 s. A manager says: \"Tell the testers to "
                    "go faster.\" What should the team do FIRST?",
        "options": ["Skip part of the test to save time", "Analyze the test station's losses and capacity",
                    "Build extra stock upstream", "Recalculate TAKT using gross shift time"],
        "correct": 1,
        "explanation": "A cycle time above TAKT is a capacity problem. Study the station's losses, cycle and "
                       "uptime, then improve or add verified capacity. Skipping tests or hiding it with stock "
                       "creates new problems.",
        "q_script": "Mais uma, agora um cenário. O teste final leva trinta e oito segundos, mas o TAKT é "
                    "trinta. Um gerente diz: mande os testadores irem mais rápido. O que a equipe faz "
                    "primeiro? Pense um pouco.",
        "a_script": "Analise primeiro a estação de teste. Estude perdas, ciclo e disponibilidade, e melhore, "
                    "ou adicione capacidade comprovada. Pular testes ou formar estoque só cria problemas.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
