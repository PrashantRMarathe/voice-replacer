"""muda_mura_muri in Portuguese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Portuguese neural female voice (pt-BR-FranciscaNeural).

  bash tools/build_hindi.sh muda_mura_muri_pt --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "mm_pt"
NAME = "muda_mura_muri_pt"
LANG = "pt"
VOICE = "pt-BR-FranciscaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Portuguese script for the voice. Longest first.
SPOKEN = {
    "Next Inspection": "nékst inspékchon",
    "Poka Yoke": "Pôca Iôque",
    "TIMWOODS": "tim uúds",
    "Heijunka": "Reidjúnca",
    "Gemba": "Guêmba",
    "CCTV": "cê cê tê vê",
    "SMED": "esméd",
    "TAKT": "táct",
    "Muda": "Múda",
    "Mura": "Múra",
    "Muri": "Múri",
    "TPM": "tê pê ême",
    "WIP": "dáblio i pê",
    "3M": "três ême",
    "5S": "cinco ésse",
    "M": "ême",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Seis horas. O turno acaba em uma hora, e a linha do Sanjay está quarenta câmeras "
    "atrasada. Todos correm. Os erros se acumulam no teste. Amanhã, tudo se repete. Já viu "
    "isso? Nesta aula, você vai aprender os 3M do Lean: Muda, Mura e Muri. Vai ver como "
    "desperdício, irregularidade e sobrecarga se alimentam. E vamos seguir Sanjay, supervisor "
    "numa linha de câmeras CCTV, enquanto ele quebra esse ciclo."
)
OUTRO_SCRIPT = (
    "Então, três coisas para lembrar. Muda é desperdício, Mura é irregularidade, e Muri é "
    "sobrecarga. Eles se alimentam, então melhore-os juntos. E a meta é um fluxo estável, não "
    "pessoas trabalhando mais rápido. Sua ação desta semana. Siga um produto pela sua linha, "
    "e marque um exemplo de cada M. Ótimo trabalho ao concluir esta aula. Em seguida, você "
    "vai aprender Next Inspection, proteger o processo depois do seu."
)

# One story thread: Sanjay's CCTV camera assembly line. Big work-order releases,
# WIP waves before test, walking for parts, end-of-shift rush and overtime.
# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "Meet the 3M",
        "points": [("Muda: waste — no value for the customer", "Muda é desperdício"),
                   ("Mura: unevenness — load swings up and down", "Mura é irregularidade"),
                   ("Muri: overburden — beyond safe capacity", "Muri é sobrecarga")],
        "example": "Sanjay's line, in one hour: operators wait for kits (Muda), output swings (Mura), then "
                   "everyone rushes (Muri).",
        "example_cue": "Na linha do Sanjay",
        "script": "A ideia central é esta. O Lean busca três inimigos do bom fluxo. Muda é desperdício, "
                  "trabalho que não agrega valor ao cliente. Mura é irregularidade, uma carga que sobe e "
                  "desce. Muri é sobrecarga, pedir a pessoas ou máquinas mais do que podem dar com "
                  "segurança. Na linha do Sanjay, você vê os três em uma hora. Operadores esperam kits, a "
                  "produção oscila, e todos correm. Então, qual atacar primeiro?",
    },
    {
        "key": "p02", "num": 2, "title": "How the 3M Connect",
        "points": [("You can't fix them one at a time", "Não dá para corrigi-los"),
                   ("Mura creates Muri, Muri creates Muda", "Mura costuma gerar Muri"),
                   ("Chase only the waste and it comes back", "Se você só caçar")],
        "example": "Monday's huge batch (Mura) → operators and tester rushed (Muri) → defects, rework, "
                   "overtime (Muda).",
        "example_cue": "O planejador do Sanjay liberou",
        "script": "Eis a surpresa. Não dá para corrigi-los um de cada vez. Mura costuma gerar Muri, e Muri "
                  "gera Muda. O planejador do Sanjay liberou um lote enorme na segunda de manhã. Isso é "
                  "Mura. Para recuperar, os operadores correram e o testador nunca parou. Isso é Muri. "
                  "Depois vieram defeitos, retrabalho e hora extra. Isso é Muda. Se você só caçar o "
                  "desperdício, ele volta na hora. Então vamos ver cada um, começando pelo desperdício.",
    },
    {
        "key": "p03", "num": 3, "title": "Muda: The Value Test",
        "points": [("Does it change the product the customer needs?", "Esta etapa muda o produto"),
                   ("Is it done right the first time?", "É feita certa"),
                   ("Would the customer pay for it?", "O cliente pagaria"),
                   ("If not — challenge it", "Se a resposta é não")],
        "example": "Fitting the lens adds value. Walking to fetch labels, waiting for a kit and testing "
                   "twice do not.",
        "example_cue": "Na linha do Sanjay, encaixar",
        "script": "Como achar o desperdício? Use um teste de valor simples. Esta etapa muda o produto de um "
                  "jeito que o cliente precisa? É feita certa da primeira vez? O cliente pagaria por ela "
                  "com gosto? Se a resposta é não, questione. Na linha do Sanjay, encaixar a lente agrega "
                  "valor. Andar para buscar etiquetas, não. Nem esperar um kit, ou testar uma câmera duas "
                  "vezes. Mas dá para eliminar toda etapa que falha no teste?",
    },
    {
        "key": "p04", "num": 4, "title": "Necessary vs Pure Waste",
        "points": [("Type 1: needed today — simplify it", "Algumas etapas não agregam valor"),
                   ("Type 2: pure waste — remove it", "O tipo dois é desperdício puro"),
                   ("Never call a person waste", "Nunca chame uma pessoa de desperdício")],
        "example": "Type 1: a required safety check. Type 2: typing the same serial into two systems.",
        "example_cue": "Uma checagem de segurança obrigatória",
        "script": "Nem sempre. Algumas etapas não agregam valor, mas hoje são necessárias. Uma checagem de "
                  "segurança obrigatória é uma. É desperdício tipo um. Simplifique, ou reprojete para "
                  "eliminá-la. O tipo dois é desperdício puro, como digitar a mesma série em dois sistemas. "
                  "Elimine. E uma regra fixa. Nunca chame uma pessoa de desperdício. O desperdício está no "
                  "processo. Seu papel é tornar o trabalho mais fácil e seguro. Então, como é o "
                  "desperdício?",
    },
    {
        "key": "p05", "num": 5, "title": "The 8 Wastes: TIMWOODS",
        "points": [("Transport · Inventory · Motion · Waiting", "Transporte, estoque"),
                   ("Overproduction · Over-processing", "Superprodução e superprocessamento"),
                   ("Defects · unused Skills", "Defeitos, e talentos não usados"),
                   ("Waste walk: follow one product", "Sanjay fez uma caminhada do desperdício")],
        "example": "Sanjay's waste walk: 3 kit waits in 2 hours, long walks for labels, a wall of WIP before "
                   "test.",
        "example_cue": "Três esperas por kits",
        "script": "Lembre os oito desperdícios com uma palavra, TIMWOODS. Transporte, estoque, movimento e "
                  "espera. Superprodução e superprocessamento. Defeitos, e talentos não usados. Sanjay fez "
                  "uma caminhada do desperdício. Seguiu uma câmera do kit à embalagem, e anotou o que viu. "
                  "Três esperas por kits em duas horas. Longas caminhadas por etiquetas. E uma parede de "
                  "WIP antes do teste. Qual dos oito você acharia primeiro na sua linha?",
    },
    {
        "key": "p06", "num": 6, "title": "Mura: Unevenness",
        "points": [("Big batches, then nothing", "Chegam lotes grandes"),
                   ("O material chega aos trancos", "O material chega"),
                   ("Same job, different methods", "Dois operadores fazem"),
                   ("Averages hide the peaks and valleys", "A média parece boa")],
        "example": "Sanjay's hourly board: 60, then 105, then 70. The average looks fine; the line doesn't.",
        "example_cue": "Veja o quadro horário do Sanjay",
        "script": "Agora, Mura. É a irregularidade na demanda, na carga ou no fluxo. Chegam lotes grandes, "
                  "depois nada. O material chega aos trancos. Dois operadores fazem o mesmo trabalho de "
                  "jeitos diferentes. Veja o quadro horário do Sanjay. Sessenta, depois cento e cinco, "
                  "depois setenta. A média parece boa. Mas sua linha não vive de médias. Vive desses picos "
                  "e vales. E os picos pressionam alguém. Quem você acha que paga?",
    },
    {
        "key": "p07", "num": 7, "title": "Muri: Overburden",
        "points": [("People: lifting, reaches, alarms, too little training", "Para pessoas, é levantar"),
                   ("Machines: past rated load, skipped maintenance", "Para máquinas, é rodar"),
                   ("Leads to fatigue, errors, breakdowns", "Muri leva a fadiga")],
        "example": "An operator reaches above shoulder height 120 times an hour; the tester runs through "
                   "every break.",
        "example_cue": "Uma operadora do Sanjay",
        "script": "Pessoas e máquinas pagam. Isso é Muri, sobrecarga. Para pessoas, é levantar peso, "
                  "alcances difíceis, alarmes demais ou treinamento de menos. Para máquinas, é rodar acima "
                  "da carga nominal, e pular a manutenção para bater a produção. Uma operadora do Sanjay "
                  "alcança acima do ombro cento e vinte vezes por hora. E o testador roda direto em todas "
                  "as pausas. Muri leva a fadiga, erros e quebras. Então, como os três se combinam?",
    },
    {
        "key": "p08", "num": 8, "title": "When All Three Collide",
        "points": [("4 hours of demand in one release", "Quatro horas de demanda"),
                   ("Stations built ahead — WIP piled up", "As primeiras estações adiantaram"),
                   ("Test became the bottleneck", "O teste virou o gargalo"),
                   ("Overtime, rushing, defects, rework", "Os supervisores puseram mais gente")],
        "example": "Looked like 'low test capacity'. Really: uneven release (Mura) + rushing (Muri) + rework "
                   "(Muda).",
        "example_cue": "Parecia um problema de capacidade",
        "script": "Eis o que aconteceu na segunda. Quatro horas de demanda chegaram de uma vez. As "
                  "primeiras estações adiantaram, e o WIP se acumulou. O teste virou o gargalo. Os "
                  "supervisores puseram mais gente e hora extra. Os operadores correram, os defeitos "
                  "subiram, e o retrabalho carregou mais o teste. Parecia um problema de capacidade de "
                  "teste. Mas você vê os três M nessa história. Então, como achá-los na sua linha?",
    },
    {
        "key": "p09", "num": 9, "title": "Finding 3M at the Gemba",
        "points": [("Watch before you change anything", "observe antes de mudar"),
                   ("Record times, waits, walks, WIP, rework", "Registre tempos de ciclo"),
                   ("Ask operators what's hard", "Depois pergunte aos operadores"),
                   ("Check the data before choosing a fix", "Depois confira os dados")],
        "example": "Sanjay tagged each finding Muda, Mura or Muri. A 20-minute kit wait got two tags: waste "
                   "and unevenness.",
        "example_cue": "Sanjay marcou cada achado",
        "script": "Vá ao Gemba e observe antes de mudar algo. Escolha uma família de produtos e siga. "
                  "Registre tempos de ciclo, espera, caminhada, WIP e retrabalho. Depois pergunte aos "
                  "operadores o que deixa o trabalho difícil, irregular ou inseguro. Eles costumam saber. "
                  "Sanjay marcou cada achado como Muda, Mura ou Muri. Alguns, duas. Esperar vinte minutos "
                  "por kit é desperdício e irregularidade. Depois confira os dados antes de decidir.",
    },
    {
        "key": "p10", "num": 10, "title": "Tools to Remove Muda",
        "points": [("5S: less searching and walking", "O 5S corta"),
                   ("Standard work: the best, safest method", "O trabalho padrão define"),
                   ("Poka Yoke: stop errors at the source", "Poka Yoke barra erros"),
                   ("SMED and TPM: changeovers, reliability", "SMED corta o tempo de setup"),
                   ("Root cause analysis: no repeat defects", "A análise de causa raiz evita"),
                   ("Don't automate a waste", "Não automatize um desperdício")],
        "example": "Labels and screws moved to racks at each station: walking dropped from 40 m to 8 m.",
        "example_cue": "Sanjay pôs etiquetas",
        "script": "Vamos eliminar o desperdício. O 5S corta busca e caminhada. O trabalho padrão define o "
                  "método melhor e mais seguro. Poka Yoke barra erros na origem. SMED corta o tempo de "
                  "setup, e TPM mantém as máquinas confiáveis. A análise de causa raiz evita defeitos "
                  "repetidos. Sanjay pôs etiquetas e parafusos em racks nas estações. A caminhada caiu de "
                  "quarenta metros para oito. Mas um alerta. Não automatize um desperdício. Só o deixa mais "
                  "rápido.",
    },
    {
        "key": "p11", "num": 11, "title": "Tools to Level Mura",
        "points": [("Heijunka: level volume and mix", "Heijunka nivela"),
                   ("TAKT links your pace to demand", "O TAKT time liga"),
                   ("Release every pitch, not in waves", "libera trabalho a cada pitch"),
                   ("Pull and first-in, first-out lanes", "Sinais puxados")],
        "example": "TAKT = 27,000 s ÷ 450 cameras = one camera every 60 seconds.",
        "example_cue": "O turno do Sanjay tem",
        "script": "Agora, suavize o fluxo. Heijunka nivela volume e mix. O TAKT time liga seu ritmo à "
                  "demanda do cliente. O turno do Sanjay tem vinte e sete mil segundos de trabalho. O "
                  "cliente precisa de quatrocentas e cinquenta câmeras. Isso é uma câmera a cada sessenta "
                  "segundos. Então ele agora libera trabalho a cada pitch, não em ondas. Sinais puxados e "
                  "filas por ordem de chegada mantêm tudo estável. TAKT é um ritmo, não um chicote. Então, "
                  "como proteger sua equipe?",
    },
    {
        "key": "p12", "num": 12, "title": "Tools to Relieve Muri",
        "points": [("Balance each station to TAKT", "Balanceie cada estação"),
                   ("Reaches and lifts in a safe zone", "Mantenha alcances"),
                   ("Fixtures where hands hold parts", "Ponha dispositivos"),
                   ("Respect machine limits and maintenance", "Respeite os limites das máquinas")],
        "example": "A fixture now holds the camera during screwing; the high bin moved down into easy reach.",
        "example_cue": "Sanjay pôs um dispositivo",
        "script": "Adapte o trabalho a pessoas e máquinas. Balanceie cada estação ao TAKT, com tempos de "
                  "ciclo reais. Mantenha alcances e levantamentos numa zona segura. Ponha dispositivos e "
                  "gabaritos onde as mãos seguram peças. Respeite os limites das máquinas, e nunca pule "
                  "manutenção para proteger a produção. Sanjay pôs um dispositivo que segura a câmera ao "
                  "parafusar. A caixa do alto desceu para o alcance fácil. Nunca planeje cem por cento de "
                  "utilização. Então, como juntar tudo?",
    },
    {
        "key": "p13", "num": 13, "title": "An 8-Step 3M Method",
        "points": [("Define, then observe at the gemba", "Defina o problema"),
                   ("Classify into the three Ms", "Classifique o que vê"),
                   ("Measure a baseline, find root causes", "Meça uma linha de base"),
                   ("Test small changes with PDCA", "Teste pequenas mudanças"),
                   ("Standardize, keep auditing", "Se a mudança funciona")],
        "example": "Sanjay's baseline: hourly output swinging widely, 2.5 hours of overtime a day.",
        "example_cue": "A linha de base do Sanjay era clara",
        "script": "Use um método de oito passos. Defina o problema, depois observe no Gemba. Classifique o "
                  "que vê nos três M. Meça uma linha de base, depois ache as causas raiz. Teste pequenas "
                  "mudanças com Planejar, Fazer, Checar, Agir. Se a mudança funciona, vira o novo padrão, e "
                  "siga auditando. A linha de base do Sanjay era clara. A produção horária oscilava muito, "
                  "e a hora extra era duas horas e meia por dia. Agora, vamos ver os resultados.",
    },
    {
        "key": "p14", "num": 14, "title": "Case Study: CCTV Line",
        "points": [("Smaller, steady releases + first-in, first-out lane", "Liberações menores e estáveis"),
                   ("Parts and labels at the point of use", "Peças e etiquetas"),
                   ("Release matched to test capacity", "Trabalho liberado conforme"),
                   ("Hourly board, problems raised early", "E um quadro horário")],
        "example": "After 6 weeks: hourly swing almost gone, overtime close to zero, first pass yield up to "
                   "98%.",
        "example_cue": "Após seis semanas",
        "script": "Eis o que Sanjay mudou. Liberações menores e estáveis, com fila por ordem de chegada "
                  "antes do teste. Peças e etiquetas no ponto de uso. Trabalho liberado conforme a "
                  "capacidade do teste. E um quadro horário, para expor problemas cedo, não às seis. Após "
                  "seis semanas, a oscilação horária quase sumiu. A hora extra quase zerou. O rendimento de "
                  "primeira passagem subiu para noventa e oito por cento. Ele não pediu a ninguém que "
                  "acelerasse. Então, como provar que dura?",
    },
    {
        "key": "p15", "num": 15, "title": "KPIs & Sustaining",
        "points": [("Flow: lead time, WIP", "Para o fluxo"),
                   ("Mura: hourly output range", "Para Mura"),
                   ("Quality: FPY, rework", "Para a qualidade"),
                   ("Muri: overtime, ergonomic risk", "Para Muri")],
        "example": "Units per hour up, but quality down and overtime up? You've only moved the loss.",
        "example_cue": "Se as unidades por hora",
        "script": "Meça os três M, não só a produção. Para o fluxo, acompanhe o lead time e o WIP. Para "
                  "Mura, a faixa da produção horária, não só a média. Para a qualidade, o rendimento de "
                  "primeira passagem e o retrabalho. Para Muri, observe hora extra e riscos ergonômicos. E "
                  "nunca persiga um número só. Se as unidades por hora sobem, mas a qualidade cai e a hora "
                  "extra cresce, você só moveu a perda. Revise no Gemba, toda semana.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Muda", "sub": "Waste: waiting for kits", "icon": "trash", "tone": "bad"},
        {"label": "Mura", "sub": "Unevenness: output swings", "icon": "wave", "tone": "bad"},
        {"label": "Muri", "sub": "Overburden: everyone rushes", "icon": "weight", "tone": "bad"}]},
    "p02": {"type": "flow", "items": [
        {"label": "Mura", "sub": "A huge Monday batch", "icon": "wave", "tone": "bad", "with": 1},
        {"label": "Muri", "sub": "Rushing; the tester never rests", "icon": "weight", "tone": "bad", "with": "example"},
        {"label": "Muda", "sub": "Defects, rework, overtime", "icon": "trash", "tone": "bad", "with": "example"}]},
    "p03": {"type": "versus", "items": [
        {"label": "Walking for labels", "sub": "No value (nor waiting, testing twice)", "icon": "walk", "with": "example"},
        {"label": "Fitting the lens", "sub": "Adds value", "icon": "camera", "with": "example"}]},
    "p04": {"type": "icons", "items": [
        {"label": "Type 1: simplify", "sub": "A required safety check", "icon": "shield"},
        {"label": "Type 2: remove", "sub": "One serial typed twice", "icon": "cross", "tone": "bad"},
        {"label": "People are never waste", "sub": "Waste lives in the process", "icon": "person", "tone": "good"}]},
    "p05": {"type": "steps", "items": [
        {"label": "Transport", "sub": "T", "with": 0}, {"label": "Inventory", "sub": "I", "with": 0},
        {"label": "Motion", "sub": "M", "with": 0}, {"label": "Waiting", "sub": "W", "with": 0},
        {"label": "Overproduction", "sub": "O", "with": 1}, {"label": "Over-processing", "sub": "O", "with": 1},
        {"label": "Defects", "sub": "D", "with": 2}, {"label": "Unused skills", "sub": "S", "with": 2}]},
    "p06": {"type": "bars", "label": "Average", "note": "looks fine, hides the swings", "unit": "Sanjay's hourly board: cameras per hour", "items": [
        {"label": "Hour 1", "value": 60, "with": "example"},
        {"label": "Hour 2", "value": 105, "tone": "bad", "with": "example"},
        {"label": "Hour 3", "value": 70, "with": "example"}]},
    "p07": {"type": "icons", "items": [
        {"label": "People", "sub": "Lifting, reaches, alarms", "icon": "person", "tone": "bad", "with": 0},
        {"label": "Machines", "sub": "Past rated load", "icon": "gear", "tone": "bad", "with": 1}],
        "then": {"type": "stat", "value": 120, "icon": "hand", "label": "reaches above shoulder height",
                 "unit": "every hour, for one operator", "with": "example"}},
    "p08": {"type": "flow", "items": [
        {"label": "4 hours of demand at once", "icon": "wave", "tone": "bad"},
        {"label": "WIP piles up", "icon": "stack", "tone": "bad"},
        {"label": "Test becomes the bottleneck", "icon": "test", "tone": "bad"},
        {"label": "Overtime, rushing, rework", "icon": "clock", "tone": "bad"}]},
    "p09": {"type": "icons", "items": [
        {"label": "Watch first", "icon": "search"}, {"label": "Record it", "icon": "clipboard"},
        {"label": "Ask operators", "icon": "person"}, {"label": "Check the data", "icon": "chartUp"}]},
    "p10": {"type": "icons", "items": [
        {"label": "5S", "icon": "tray", "with": 0}, {"label": "Standard work", "icon": "clipboard", "with": 1},
        {"label": "Poka Yoke", "icon": "key", "with": 2}, {"label": "SMED + TPM", "icon": "wrench", "with": 3},
        {"label": "Root cause", "icon": "search", "with": 4}],
        "then": {"type": "compare", "before": {"label": "Before", "value": 40}, "after": {"label": "After", "value": 8},
                 "suffix": " m", "unit": "walking per camera", "note": "80% less walking", "with": "example"}},
    "p11": {"type": "icons", "items": [
        {"label": "Heijunka", "sub": "Level volume and mix", "icon": "sequence", "with": 0},
        {"label": "TAKT", "sub": "Pace set by demand", "icon": "clock", "with": 1}],
        "then": {"type": "stat", "value": 60, "suffix": " s", "icon": "camera", "label": "one camera every 60 seconds",
                 "unit": "27,000 s of work time ÷ 450 cameras", "with": "example"}},
    "p12": {"type": "icons", "items": [
        {"label": "Balance to TAKT", "icon": "scale"}, {"label": "Safe reach zone", "icon": "person"},
        {"label": "Fixtures and jigs", "icon": "wrench"}, {"label": "Machine limits", "icon": "gear"}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Hands hold the camera", "sub": "High bin above the shoulder", "icon": "hand"},
            {"label": "A fixture holds it", "sub": "Bin moved into easy reach", "icon": "wrench"}]}},
    "p13": {"type": "steps", "items": [
        {"label": "Define", "with": 0}, {"label": "Observe", "with": 0}, {"label": "Classify 3M", "with": 1},
        {"label": "Measure", "with": 2}, {"label": "Find causes", "with": 2}, {"label": "Test (PDCA)", "with": 3},
        {"label": "Standardize", "with": 4}, {"label": "Audit", "with": 4}]},
    "p14": {"type": "flow", "items": [
        {"label": "Small, steady releases", "icon": "sequence", "tone": "good"},
        {"label": "Parts at point of use", "icon": "tray", "tone": "good"},
        {"label": "Release = test capacity", "icon": "test", "tone": "good"},
        {"label": "Hourly board", "icon": "chartUp", "tone": "good"}],
        "then": {"type": "stat", "value": 98, "suffix": "%", "icon": "check", "label": "first pass yield after 6 weeks",
                 "unit": "Overtime close to zero. Nobody worked faster.", "with": "example"}},
    "p15": {"type": "icons", "items": [
        {"label": "Flow", "sub": "Lead time, WIP", "icon": "clock"},
        {"label": "Mura", "sub": "Hourly range", "icon": "wave"},
        {"label": "Quality", "sub": "FPY, rework", "icon": "check"},
        {"label": "Muri", "sub": "Overtime, ergonomics", "icon": "weight"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p07",
        "question": "Hourly output on a line reads 60, 105, 70, 110. Which M does this show most clearly?",
        "options": ["Muda — waste", "Mura — unevenness", "Muri — overburden"],
        "correct": 1,
        "explanation": "Output swinging hour to hour is Mura: unevenness in load and flow. Left alone, it "
                       "usually creates Muri (rushing) and then Muda (defects, overtime).",
        "q_script": "Teste rápido. A produção horária de uma linha vive oscilando, entre sessenta e cento e "
                    "dez. Qual M isso mostra mais claramente? Pense uns segundos.",
        "a_script": "É Mura, irregularidade. A carga oscila de hora em hora. Sem tratamento, costuma gerar "
                    "correria, e depois desperdício.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "A supervisor hits the daily plan by adding two hours of overtime every day. What should "
                    "the team do FIRST?",
        "options": ["Ask operators to work faster", "Add more overtime to build a buffer",
                    "Observe the flow and find the Mura and Muri behind the shortfall",
                    "Buy another tester"],
        "correct": 2,
        "explanation": "Overtime hides the problem. Go to the gemba and find the unevenness and overburden "
                       "causing the loss, then level and rebalance. Speed-ups, buffers or new machines just move "
                       "the loss.",
        "q_script": "Mais uma, e esta é um cenário. Um supervisor bate o plano todo dia com duas horas de "
                    "hora extra. O que a equipe deve fazer primeiro? Pense um pouco.",
        "a_script": "Primeiro vá observar o fluxo. Ache a irregularidade e a sobrecarga por trás da falta, "
                    "depois nivele e rebalanceie. A hora extra só esconde o problema.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
