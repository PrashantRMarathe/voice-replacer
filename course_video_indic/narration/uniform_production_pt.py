"""uniform_production in Portuguese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Portuguese neural female voice (pt-BR-FranciscaNeural).

  bash tools/build_hindi.sh uniform_production_pt --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "up_pt"
NAME = "uniform_production_pt"
LANG = "pt"
VOICE = "pt-BR-FranciscaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Portuguese script for the voice. Longest first.
SPOKEN = {
    "Heijunka": "Reidjúnca",
    "Kanban": "Cánban",
    "Mura": "Múra",
    "Muri": "Múri",
    "Muda": "Múda",
    "TAKT": "táct",
    "EPEI": "é pê é i",
    "SMED": "esméd",
    "WIP": "dáblio i pê",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Segunda, três mil celulares. Terça, quase nada. Na quarta, a bancada de teste está "
    "afogada e a conta de hora extra só sobe. Já viu isso? Nesta aula, você vai aprender a "
    "produção uniforme. Vai ver como nivelar volume e mix, para a linha rodar num ritmo "
    "estável que ela consegue manter. Vamos seguir Kavya, planejadora de produção numa "
    "fábrica de eletrônicos, acalmando uma programação muito irregular."
)
OUTRO_SCRIPT = (
    "Então, três coisas para lembrar. Nivele volume e mix, conforme a demanda real. Verifique "
    "gargalos e trocas antes de confiar num padrão. E deixe o plano visível, com regras "
    "claras para quando algo mudar. Sua ação desta semana. Escolha um produto que você faz em "
    "lote grande, e desenhe um padrão menor e repetido. Ótimo trabalho ao concluir esta aula. "
    "A seguir, você vai mapear todo o seu fluxo de valor."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "Produção uniforme significa nivelar",
        "points": [("Leveling — Heijunka", "Produção uniforme significa nivelar"),
                   ("Smooth volume and mix", "Você suaviza o volume"),
                   ("A steady release pattern", "Pedidos irregulares viram"),
                   ("Match real demand, not equal amounts", "Mas nivelar não significa")],
        "example": "Kavya's plant builds phones, boxes and audio devices — in small, repeating sequences, "
                   "not all phones first.",
        "example_cue": "A fábrica da Kavya faz",
        "script": "A ideia central. Produção uniforme significa nivelar. O Lean chama isso de Heijunka. "
                  "Você suaviza o volume e o mix do que produz, num período definido. Pedidos irregulares "
                  "viram um padrão de liberação estável que a linha consegue cumprir. Mas nivelar não "
                  "significa fazer quantidades iguais de tudo. Significa ajustar mix e ritmo à demanda "
                  "real. A fábrica da Kavya faz celulares, decodificadores e aparelhos de áudio. Em vez de "
                  "só celulares primeiro, planeja sequências curtas e repetidas. Por que isso importa?",
    },
    {
        "key": "p02", "num": 2, "title": "Why Leveling Matters",
        "points": [("Demand never arrives evenly", "A demanda quase nunca chega"),
                   ("Chasing spikes: overtime, stock, shaky quality", "Correr atrás de cada pico"),
                   ("Leveling smooths within a planning window", "Nivelar suaviza as liberações"),
                   ("You still need some buffer", "você ainda vai precisar de algum estoque de segurança")],
        "example": "A big phone order landed on Monday. Kavya spread it across the week, as the delivery "
                   "date allowed.",
        "example_cue": "Semana passada, um grande pedido",
        "script": "A demanda quase nunca chega por igual. Correr atrás de cada pico traz hora extra, pilhas "
                  "de estoque acabado, fornecedores apressados e qualidade instável. Nivelar suaviza as "
                  "liberações numa janela de planejamento combinada. Não acaba com as oscilações, e você "
                  "ainda vai precisar de algum estoque de segurança. Semana passada, um grande pedido de "
                  "celulares chegou na segunda. Kavya não fez tudo no dia. Distribuiu na semana, pois o "
                  "prazo permitia. O que dá errado com trabalho irregular?",
    },
    {
        "key": "p03", "num": 3, "title": "Mura, Muri & Muda",
        "points": [("Mura: unevenness", "Mura é irregularidade"),
                   ("Muri: overburden", "Muri é sobrecarga"),
                   ("Muda: waste", "Muda é desperdício")],
        "example": "Tester handles ~2,000 units a day; assembly released over 3,000 for test in one day — a "
                   "queue piled up.",
        "example_cue": "O testador funcional da Kavya",
        "script": "O Lean nomeia três problemas ligados. Mura é irregularidade. Muri é sobrecarga. Muda é "
                  "desperdício. Veja como se ligam. Liberações irregulares criam picos. Picos sobrecarregam "
                  "pessoas e máquinas. E a sobrecarga gera defeitos, espera e estoque extra. O testador "
                  "funcional da Kavya processa cerca de dois mil por dia. Mês passado, a montagem liberou "
                  "mais de três mil para teste num só dia. A montagem cumpriu o plano, mas formou-se uma "
                  "fila no teste. Você vê essa cadeia na sua linha?",
    },
    {
        "key": "p04", "num": 4, "title": "Volume Leveling",
        "points": [("Spread output across a horizon", "O nivelamento de volume distribui"),
                   ("Net demand = demand + end stock − stock", "Primeiro, calcule a demanda líquida"),
                   ("Divide by production days", "Depois, divida pelos dias de produção"),
                   ("Check materials, yield, uptime, staff", "Verifique antes materiais")],
        "example": "30,000 units of net need over 5 days = a steady 6,000 good units a day.",
        "example_cue": "A necessidade líquida da Kavya",
        "script": "Comece pelo volume. O nivelamento de volume distribui a produção num horizonte sensato. "
                  "Primeiro, calcule a demanda líquida. É a demanda do cliente, mais o estoque final "
                  "desejado, menos o estoque utilizável. Depois, divida pelos dias de produção disponíveis. "
                  "A necessidade líquida da Kavya nesta semana é de trinta mil unidades, em cinco dias. São "
                  "seis mil unidades boas por dia. Sua linha aguenta? Verifique antes materiais, "
                  "rendimento, disponibilidade e equipe.",
    },
    {
        "key": "p05", "num": 5, "title": "Mix Leveling",
        "points": [("Small repeating patterns that follow demand", "O nivelamento de mix repete"),
                   ("Ratio from demand", "É uma proporção de três, dois, um"),
                   ("Check changeovers, fixtures, parts", "Verifique antes trocas")],
        "example": "3,000 phones, 2,000 boxes, 1,000 audio → 3 : 2 : 1 → Phone–Box–Phone–Audio–Box–Phone.",
        "example_cue": "Kavya precisa de três mil",
        "script": "Agora o mix. O nivelamento de mix repete os produtos em padrões curtos conforme a "
                  "demanda, em vez de um lote grande de cada. Kavya precisa de três mil celulares, dois mil "
                  "decodificadores e mil aparelhos de áudio. É uma proporção de três, dois, um. Um padrão "
                  "de seis unidades pode ser: celular, decodificador, celular, áudio, decodificador, "
                  "celular. Mas atenção. Um padrão bonito no papel nem sempre é viável. Verifique antes "
                  "trocas, dispositivos e peças. Em que ritmo o padrão deve rodar?",
    },
    {
        "key": "p06", "num": 6, "title": "TAKT Time & Pitch",
        "points": [("TAKT: the pace the customer demands", "TAKT é o ritmo"),
                   ("Net time ÷ good units required", "Divida o tempo líquido disponível"),
                   ("Pitch: time to release one batch", "Pitch é o tempo"),
                   ("Average TAKT ≠ every model keeps up", "Um TAKT médio não prova")],
        "example": "A unit every 4.2 seconds → a 100-unit pitch of 7 minutes.",
        "example_cue": "O turno da Kavya precisa",
        "script": "É aí que entra o TAKT. TAKT é o ritmo que o cliente exige. Divida o tempo líquido "
                  "disponível pelas unidades boas necessárias. O nivelamento define a ordem prática das "
                  "liberações nesse ritmo. Pitch é o tempo para liberar um lote, em geral cem unidades. O "
                  "turno da Kavya precisa de uma unidade a cada quatro vírgula dois segundos. Um pitch de "
                  "cem unidades dá sete minutos. Mas cuidado. Um TAKT médio não prova que todo modelo "
                  "acompanha. Como mostrar o plano na fábrica?",
    },
    {
        "key": "p07", "num": 7, "title": "The Leveling Box",
        "points": [("A visual schedule", "É uma programação visual"),
                   ("Time slots across, products down", "Os horários ficam nas colunas"),
                   ("Cards: what to release, how many", "Cartões em cada horário"),
                   ("Misses and shortages visible", "Horários perdidos")],
        "example": "Every 30 minutes Kavya's board releases the next lot; kits are prepared in that order.",
        "example_cue": "A cada trinta minutos",
        "script": "Com um quadro de nivelamento. É uma programação visual. Os horários ficam nas colunas, e "
                  "os produtos nas linhas. Cartões em cada horário mostram o que liberar, e quanto. A cada "
                  "trinta minutos, o quadro da Kavya libera o próximo lote. Os kits são preparados nessa "
                  "ordem, não por conveniência. Horários perdidos e faltas ficam óbvios num relance. Um "
                  "teste rápido para a sua linha. O operador vê a próxima liberação, e quem chamar, sem "
                  "perguntar a ninguém?",
    },
    {
        "key": "p08", "num": 8, "title": "EPEI & Changeover",
        "points": [("Small patterns = more changeovers", "Padrões curtos significam"),
                   ("EPEI: every part every interval", "O EPEI mede"),
                   ("SMED: setup outside stopped time", "Por isso o SMED importa")],
        "example": "6 daily changeovers: 20 → 8 minutes = 72 minutes back every day.",
        "example_cue": "As seis trocas diárias da Kavya",
        "script": "Padrões curtos significam mais trocas. O EPEI mede com que frequência você faz cada "
                  "peça. Significa toda peça a cada intervalo. Kavya faz cada família uma vez por dia, "
                  "então o EPEI dela é um dia. Fazer cada uma duas vezes por turno é mais ágil, mas dobra "
                  "as trocas. Por isso o SMED importa. Você leva o trabalho de setup para fora do tempo "
                  "parado. As seis trocas diárias da Kavya caíram de vinte para oito minutos. São setenta e "
                  "dois minutos de volta por dia. Onde sua linha perde tempo?",
    },
    {
        "key": "p09", "num": 9, "title": "Bottlenecks & Mixed Models",
        "points": [("Leveling can't beat a capacity limit", "Nivelar não supera"),
                   ("Load stations from the actual mix", "Você precisa carregar cada posto"),
                   ("Don't block the slowest model", "E se programar")],
        "example": "40% of units need a 12-second test = about 340 tests/hour vs one tester's ~300. Add a "
                   "second tester.",
        "example_cue": "Quarenta por cento das unidades",
        "script": "Uma verdade dura. Nivelar não supera um limite real de capacidade. Você precisa carregar "
                  "cada posto pelo mix real, não pela média. Kavya verificou a área de teste. Quarenta por "
                  "cento das unidades precisam de um teste de doze segundos. São cerca de trezentos e "
                  "quarenta testes por hora. Um testador faz uns trezentos, antes das perdas. Então ela "
                  "precisa de um segundo testador, seja qual for a sequência. E se programar o modelo mais "
                  "lento num bloco longo, o testador afoga. Você conhece seu modelo mais lento?",
    },
    {
        "key": "p10", "num": 10, "title": "Kanban & WIP Control",
        "points": [("Kanban: what to replenish, when", "Os sinais Kanban dizem"),
                   ("Standard containers, first-in, first-out lanes", "Contêineres padrão"),
                   ("WIP limits stop overproduction", "Limites de WIP impedem"),
                   ("Kitting matched to pitch and mix", "Ajuste o ritmo de kits")],
        "example": "A set-top box kit was short — the team logged it and followed the approved reschedule "
                   "rule.",
        "example_cue": "Terça passada",
        "script": "Programa nivelado pede materiais estáveis. Os sinais Kanban dizem ao almoxarifado o que "
                  "repor, e quando. Contêineres padrão e pistas de primeiro a entrar, primeiro a sair "
                  "evitam falta de material. Limites de WIP impedem a etapa anterior de superproduzir. "
                  "Ajuste o ritmo de kits ao pitch e ao mix. Terça passada, faltou um kit de decodificador. "
                  "A equipe da Kavya não trocou a peça escondido. Registrou e seguiu a regra aprovada de "
                  "reprogramação. O que sua equipe faria?",
    },
    {
        "key": "p11", "num": 11, "title": "Handling Demand Changes",
        "points": [("A frozen near-term window", "Então você precisa de um horizonte de planejamento"),
                   ("Floor rescheduling causes chaos", "Reprogramar o tempo todo"),
                   ("Decide who approves changes", "Defina quem pode aprovar")],
        "example": "500 audio devices wanted early: Kavya checked due dates, stock, parts and test capacity "
                   "first.",
        "example_cue": "Certa manhã, um cliente",
        "script": "A demanda ainda vai mudar. Então você precisa de um horizonte de planejamento, e de uma "
                  "janela próxima congelada ou bem controlada. Reprogramar o tempo todo na fábrica gera "
                  "caos. Defina quem pode aprovar uma mudança de sequência, e por quê. Certa manhã, um "
                  "cliente pediu quinhentos aparelhos de áudio antes. Kavya não furou a fila. Verificou "
                  "datas, estoque acabado, componentes e capacidade de teste. Depois mudou os próximos "
                  "horários de liberação. Quem aprova mudanças na sua linha?",
    },
    {
        "key": "p12", "num": 12, "title": "Leveling KPIs",
        "points": [("Track output and stability together", "Acompanhe produção e estabilidade"),
                   ("A aderência ao programa", "A aderência ao programa compara"),
                   ("WIP days", "Os dias de WIP mostram"),
                   ("Plus FPY, downtime, overtime", "Some também rendimento de primeira")],
        "example": "95% of scheduled units done. 12,000 units of WIP = 2 days of output.",
        "example_cue": "A linha da Kavya concluiu",
        "script": "Como saber se o nivelamento funciona? Acompanhe produção e estabilidade juntas. A "
                  "aderência ao programa compara o feito com o planejado. A linha da Kavya concluiu noventa "
                  "e cinco por cento do programado. Os dias de WIP mostram quanto tempo o trabalho espera. "
                  "Os doze mil em WIP dela são dois dias de produção. Some também rendimento de primeira, "
                  "paradas e hora extra. Senão, você melhora a aderência e prejudica a qualidade em "
                  "silêncio. Que números sua equipe revisa todo dia?",
    },
    {
        "key": "p13", "num": 13, "title": "Case Study: Shared Line",
        "points": [("Mix 3 : 2 : 1, TAKT 4.2 s", "O mix é três"),
                   ("60-unit pattern: 30 · 20 · 10", "Ela testa um padrão de sessenta"),
                   ("Check routing, tooling, test limits", "Mas antes ela verifica"),
                   ("Faster changeovers, no shortcuts", "Acelerou as trocas")],
        "example": "One pattern about every four minutes in theory — but her setups were too slow for that "
                   "pace.",
        "example_cue": "Na teoria, é um padrão",
        "script": "Vamos juntar tudo na linha compartilhada da Kavya. O mix é três para dois para um. O "
                  "TAKT médio é quatro vírgula dois segundos. Ela testa um padrão de sessenta unidades. "
                  "Trinta celulares, vinte decodificadores e dez aparelhos de áudio. Na teoria, é um padrão "
                  "a cada quatro minutos. Mas antes ela verifica roteiro, ferramental comum e limites de "
                  "teste de cada produto. Os setups eram lentos demais para esse ritmo. E o que ela fez? "
                  "Acelerou as trocas, em vez de forçar atalhos inseguros. E você?",
    },
    {
        "key": "p14", "num": 14, "title": "Common Mistakes",
        "points": [("Nivelar pelo tempo bruto", "Nivelar pelo tempo bruto"),
                   ("Equal quantities for an unequal mix", "Forçar quantidades iguais"),
                   ("More output than the line can make", "Programar mais produção boa"),
                   ("Skipping first-off checks to catch up", "nunca pule a inspeção da primeira peça")],
        "example": "Firmware testers down while the board called for boxes: more WIP only moves the "
                   "bottleneck. Escalate.",
        "example_cue": "Um dia, o quadro da Kavya",
        "script": "Um plano pode parecer nivelado no papel e o chão de fábrica seguir caótico. Cuidado com "
                  "estes erros. Nivelar pelo tempo bruto, ignorando pausas e perdas. Forçar quantidades "
                  "iguais quando o mix do cliente não é igual. Programar mais produção boa do que a linha "
                  "realmente faz. Um dia, o quadro da Kavya pedia decodificadores, mas os testadores de "
                  "firmware estavam parados. Liberar mais trabalho só moveria o gargalo. Então ela escalou "
                  "e atualizou o plano. E nunca pule a inspeção da primeira peça para recuperar.",
    },
    {
        "key": "p15", "num": 15, "title": "90-Day Roadmap",
        "points": [("One family, one horizon", "Comece pequeno"),
                   ("Days 1–30: demand, mix, TAKT, setups", "Nos primeiros trinta dias"),
                   ("Days 31–60: pilot board, kitting, changeovers", "Nos trinta seguintes"),
                   ("Days 61–90: verify, standardize, expand", "Nos últimos trinta")],
        "example": "Planning sets releases, Production builds, Engineering checks capacity, Quality protects "
                   "controls, Materials keeps kits ready.",
        "example_cue": "O Planejamento define liberações",
        "script": "Comece pequeno: uma família de produtos e um horizonte de planejamento. Nos primeiros "
                  "trinta dias, mapeie demanda, mix, TAKT, gargalos e setups. Nos trinta seguintes, teste o "
                  "quadro, o ritmo de kits e trocas mais rápidas. Nos últimos trinta, confirme rendimento, "
                  "aderência e entrega. Então padronize e expanda. Dê a todos um papel claro. O "
                  "Planejamento define liberações, a Produção fabrica, a Engenharia verifica capacidade. A "
                  "Qualidade protege controles, e Materiais mantém os kits prontos. Quem seria o dono do "
                  "seu piloto?",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "versus", "items": [
        {"label": "All phones first", "sub": "Then boxes, then audio", "icon": "stack", "with": 1},
        {"label": "Small repeating sequences", "sub": "Matched to real demand", "icon": "sequence", "with": "example"}]},
    "p02": {"type": "icons", "items": [
        {"label": "Demand is uneven", "icon": "wave"}, {"label": "Chasing spikes", "sub": "Overtime, stock", "icon": "clock", "tone": "bad"},
        {"label": "Level the releases", "icon": "sequence"}, {"label": "Some buffer", "icon": "box"}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Build it all Monday", "sub": "Overtime, rushed test", "icon": "stack"},
            {"label": "Spread across the week", "sub": "Due date allowed it", "icon": "calendar"}]}},
    "p03": {"type": "flow", "items": [
        {"label": "Mura", "sub": "Uneven releases make peaks", "icon": "wave", "tone": "bad", "with": 0},
        {"label": "Muri", "sub": "Peaks overload people, machines", "icon": "weight", "tone": "bad", "with": 1},
        {"label": "Muda", "sub": "Defects, waiting, inventory", "icon": "trash", "tone": "bad", "with": 2}],
        "then": {"type": "bars", "label": "", "note": "A queue piles up at test", "unit": "units in one day", "with": "example", "items": [
            {"label": "Tester can do", "value": 2000, "tone": "good", "with": "example"},
            {"label": "Released", "value": 3200, "tone": "bad", "with": "example"}]}},
    "p04": {"type": "icons", "items": [
        {"label": "A sensible horizon", "icon": "calendar"}, {"label": "Net demand", "icon": "count"},
        {"label": "÷ production days", "icon": "sequence"}, {"label": "Check it can hold", "icon": "search"}],
        "then": {"type": "stat", "value": 6000, "icon": "chartUp", "label": "good units a day, every day",
                 "unit": "30,000 units of net need ÷ 5 days", "with": "example"}},
    "p05": {"type": "steps", "items": [
        {"label": "Phone", "sub": "P", "with": "example"}, {"label": "Box", "sub": "B", "with": "example"},
        {"label": "Phone", "sub": "P", "with": "example"}, {"label": "Audio", "sub": "A", "with": "example"},
        {"label": "Box", "sub": "B", "with": "example"}, {"label": "Phone", "sub": "P", "with": "example"}]},
    "p06": {"type": "icons", "items": [
        {"label": "TAKT", "sub": "The customer's pace", "icon": "clock", "with": 0},
        {"label": "Net time ÷ good units", "icon": "count", "with": 1},
        {"label": "Pitch", "sub": "Time to release one batch", "icon": "box", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "One unit every 4.2 s", "icon": "clock", "with": "example"},
            {"label": "× a 100-unit batch", "icon": "box", "with": "example"},
            {"label": "= a 7-minute pitch", "icon": "check", "tone": "good", "with": "example"}]}},
    "p07": {"type": "doc", "items": [
        {"label": "Leveling box · shared line", "icon": "calendar", "with": 0},
        {"label": "08:00  Phone · Box · Phone", "icon": "sequence", "with": 1},
        {"label": "08:30  Audio · Box · Phone", "icon": "sequence", "with": 1},
        {"label": "09:00  Next lot: kits ready", "icon": "box", "with": 2},
        {"label": "Missed slot? Visible at once", "icon": "warning", "with": 3}]},
    "p08": {"type": "icons", "items": [
        {"label": "More changeovers", "icon": "sequence", "with": 0},
        {"label": "EPEI", "sub": "Every part every interval", "icon": "calendar", "with": 1},
        {"label": "SMED", "sub": "Setup outside stopped time", "icon": "wrench", "with": 2}],
        "then": {"type": "compare", "before": {"label": "Before", "value": 20}, "after": {"label": "After SMED", "value": 8},
                 "suffix": " min", "unit": "per changeover, six a day", "note": "72 minutes back every day", "with": "example"}},
    "p09": {"type": "bars", "label": "One tester", "value": 300, "note": "short even before losses: add a second tester", "unit": "tests an hour (40% of units need a 12 s test)", "items": [
        {"label": "Tests needed", "value": 343, "tone": "bad", "with": "example"}]},
    "p10": {"type": "icons", "items": [
        {"label": "Kanban signals", "icon": "label"}, {"label": "FIFO lanes", "icon": "sequence"},
        {"label": "WIP limits", "icon": "stack"}, {"label": "Kitting to the pitch", "icon": "tray"}]},
    "p11": {"type": "icons", "items": [
        {"label": "A frozen window", "icon": "lock", "with": 0},
        {"label": "Floor rescheduling", "sub": "Causes chaos", "icon": "warning", "tone": "bad", "with": 1},
        {"label": "Who approves", "icon": "person", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "500 audio wanted early", "icon": "box", "with": "example"},
            {"label": "Check dates, stock, parts, test", "icon": "search", "with": "example"},
            {"label": "Then change the next slots", "icon": "sequence", "tone": "good", "with": "example"}]}},
    "p12": {"type": "icons", "items": [
        {"label": "Output + stability", "icon": "chartUp"}, {"label": "Schedule adherence", "icon": "check"},
        {"label": "WIP days", "icon": "clock"}, {"label": "FPY, downtime, overtime", "icon": "shield"}],
        "then": {"type": "stat", "value": 95, "suffix": "%", "icon": "check", "label": "of scheduled units completed",
                 "unit": "12,000 units of WIP = 2 days of output", "with": "example"}},
    "p13": {"type": "stat", "value": 4.2, "decimals": 1, "suffix": " s", "icon": "clock", "label": "average TAKT, mix 3 : 2 : 1",
            "unit": "phones : set-top boxes : audio", "with": 0,
            "then": {"type": "bars", "label": "", "note": "One pattern about every 4 minutes", "unit": "units in a 60-unit pattern", "with": 1, "items": [
                {"label": "Phones", "value": 30, "with": 1}, {"label": "Boxes", "value": 20, "with": 1},
                {"label": "Audio", "value": 10, "with": 1}]}},
    "p14": {"type": "icons", "items": [
        {"label": "Gross time", "icon": "clock", "tone": "bad"}, {"label": "Equal quantities", "icon": "scale", "tone": "bad"},
        {"label": "Over-planning", "icon": "stack", "tone": "bad"}, {"label": "Skipping first-off", "icon": "warning", "tone": "bad"}]},
    "p15": {"type": "timeline", "items": [
        {"label": "Demand, mix, TAKT, setups", "sub": "Days 1–30", "icon": "clipboard", "with": 1},
        {"label": "Pilot board, kitting, changeovers", "sub": "31–60", "icon": "calendar", "with": 2},
        {"label": "Verify, standardize, expand", "sub": "61–90", "icon": "chartUp", "with": 3}],
        "then": {"type": "icons", "with": "example", "items": [
            {"label": "Planning", "icon": "calendar", "with": "example"}, {"label": "Production", "icon": "wrench", "with": "example"},
            {"label": "Engineering", "icon": "gear", "with": "example"}, {"label": "Quality", "icon": "shield", "with": "example"},
            {"label": "Materials", "icon": "box", "with": "example"}]}},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p06",
        "question": "Kavya needs 3,000 phones, 2,000 boxes and 1,000 audio devices. Which sequence is "
                    "mix-leveled?",
        "options": ["All phones, then all boxes, then all audio", "Phone–Box–Phone–Audio–Box–Phone, repeated",
                    "One of each product, in turn"],
        "correct": 1,
        "explanation": "The repeating pattern follows the 3 : 2 : 1 demand ratio. Big batches create peaks; "
                       "equal quantities ignore the real mix.",
        "q_script": "Teste rápido. Kavya precisa de três mil celulares, dois mil decodificadores e mil "
                    "aparelhos de áudio. Qual sequência tem mix nivelado? Pense um pouco.",
        "a_script": "O padrão repetido. Celular, decodificador, celular, áudio, decodificador, celular. Segue "
                    "a demanda. Quantidades iguais ignoram o mix real.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "A customer suddenly wants 500 audio devices early. What should Kavya do FIRST?",
        "options": ["Insert them in the very next slot", "Check due dates, stock, parts and test capacity, then change the slots",
                    "Refuse — the schedule is frozen", "Add overtime and build them all today"],
        "correct": 1,
        "explanation": "Check the impact first, then change the next release slots using the agreed rules. "
                       "Jumping the queue blindly, or refusing outright, both cause trouble.",
        "q_script": "Mais uma, e esta é um cenário. Um cliente de repente quer quinhentos aparelhos de áudio "
                    "antes. O que Kavya deve fazer primeiro? Pense um pouco.",
        "a_script": "Avaliar o impacto primeiro. Datas, estoque acabado, componentes e capacidade de teste. "
                    "Depois mudar os próximos horários de liberação, pelas regras combinadas. Furar a fila às "
                    "cegas, ou recusar de cara, dá problema.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
