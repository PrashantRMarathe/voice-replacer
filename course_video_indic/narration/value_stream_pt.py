"""value_stream in Portuguese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Portuguese neural female voice (pt-BR-FranciscaNeural).

  bash tools/build_hindi.sh value_stream_pt --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "vs_pt"
NAME = "value_stream_pt"
LANG = "pt"
VOICE = "pt-BR-FranciscaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Portuguese script for the voice. Longest first.
SPOKEN = {
    "Value Stream Mapping": "véliu strím mépin",
    "Why-Why": "uái uái",
    "Pareto": "Paréto",
    "Kanban": "Cánban",
    "Kaizen": "Káizen",
    "Gemba": "Guêmba",
    "TAKT": "táct",
    "WIP": "dáblio i pê",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Um decodificador leva quinze minutos para ser montado e testado. Mas leva quase quatro "
    "dias para chegar ao cliente. Para onde vai esse tempo? Nesta aula, você vai aprender o "
    "Value Stream Mapping. Vai ver como desenhar o fluxo real de material e informação. "
    "Depois, achar as esperas e desenhar um estado futuro melhor. Vamos seguir Rahul, "
    "engenheiro de melhoria, mapeando a linha de decodificadores da fábrica."
)
OUTRO_SCRIPT = (
    "Então, três coisas para lembrar. Mapeie o fluxo real, de material e informação. A maior "
    "parte do lead time está na espera, não no trabalho. E desenhe um estado futuro que possa "
    "provar, antes de cortar estoque. Sua ação desta semana. Percorra uma família de produtos "
    "de trás para frente, desde a expedição, e conte cada pilha. Ótimo trabalho nesta aula. A "
    "seguir, você vai aprender a análise Why-Why, para achar as causas reais."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What a VSM Shows",
        "points": [("One product family, order to delivery", "mostra toda a jornada"),
                   ("Material and the information driving it", "Inclui o material"),
                   ("Value-added work, waiting, inventory", "Mostra o trabalho que agrega valor"),
                   ("A shared picture of reality", "É um retrato comum")],
        "example": "Rahul follows a set-top box from incoming boards to dispatch — including planning "
                   "signals and warehouse release.",
        "example_cue": "Rahul segue um decodificador",
        "script": "A ideia central é esta. Um mapa do fluxo de valor mostra toda a jornada de uma família "
                  "de produtos, do pedido à entrega. Inclui o material e a informação que o move. Mostra o "
                  "trabalho que agrega valor, as esperas, os estoques e os sinais lentos. É um retrato "
                  "comum da realidade, não um fluxograma decorativo. Rahul segue um decodificador das "
                  "placas recebidas até a expedição. Inclui sinais do planejamento e liberação do "
                  "almoxarifado, não só a linha. Então, o que é valor para você?",
    },
    {
        "key": "p02", "num": 2, "title": "Value, Flow & Waste",
        "points": [("Value: what the customer would pay for", "Valor é o que seu cliente"),
                   ("Needed today, but no value", "Algum trabalho não agrega valor"),
                   ("Pure waste: waiting, transport, rework", "E há o desperdício puro")],
        "example": "Rahul's box: 15 minutes built and tested vs 2 days waiting for material release.",
        "example_cue": "O decodificador do Rahul passa",
        "script": "Valor é o que seu cliente pagaria com prazer. Muda a forma, o encaixe ou a função do "
                  "produto, certo da primeira vez. Algum trabalho não agrega valor, mas ainda é necessário "
                  "hoje, como a inspeção obrigatória. E há o desperdício puro, como espera, transporte e "
                  "retrabalho. O decodificador do Rahul passa quinze minutos em montagem e teste. E passa "
                  "dois dias esperando a liberação de material. O que você atacaria primeiro? Segundos de "
                  "montagem ou dias de espera?",
    },
    {
        "key": "p03", "num": 3, "title": "Product Families & Scope",
        "points": [("Don't map everything at once", "Não mapeie tudo"),
                   ("Family: same steps and equipment", "Uma família de produtos é"),
                   ("Products × processes grid", "Monte uma grade simples"),
                   ("Group products that share a route", "Depois agrupe os produtos")],
        "example": "Phones and audio devices share packing but test very differently — so they get separate "
                   "maps.",
        "example_cue": "Rahul notou que celulares",
        "script": "Não mapeie tudo de uma vez. Uma família de produtos é um grupo de itens com quase as "
                  "mesmas etapas e equipamentos. Misturar produtos diferentes esconde a variação, e as "
                  "médias começam a mentir. Monte uma grade simples, com produtos na lateral e processos no "
                  "topo. Depois agrupe os produtos que têm a mesma rota. Rahul notou que celulares e áudio "
                  "dividem a embalagem, mas testam bem diferente. Então ganham mapas separados. Que família "
                  "você mapearia primeiro?",
    },
    {
        "key": "p04", "num": 4, "title": "Symbols & Conventions",
        "points": [("Factory icons: customer and supplier", "Ícones de fábrica mostram"),
                   ("Process boxes + data boxes", "Caixas de processo mostram"),
                   ("Triangles: inventory waiting", "Triângulos mostram"),
                   ("Material vs information arrows", "Setas cheias levam")],
        "example": "Kaizen bursts mark ideas; a timeline splits processing from waiting. Always add a "
                   "legend.",
        "example_cue": "Explosões Kaizen marcam",
        "script": "O mapa usa uma linguagem visual simples. Ícones de fábrica mostram cliente e fornecedor. "
                  "Caixas de processo mostram as operações, com caixas de dados embaixo: tempo de ciclo, "
                  "setup, disponibilidade e rendimento. Triângulos mostram estoque parado. Setas cheias "
                  "levam material, setas finas levam informação. Explosões Kaizen marcam ideias de "
                  "melhoria. Uma linha do tempo embaixo separa processo de espera. Os símbolos variam entre "
                  "empresas, então ponha uma legenda. Pronto para coletar dados reais?",
    },
    {
        "key": "p05", "num": 5, "title": "Gemba Walk & Data",
        "points": [("Start at the gemba", "O mapeamento começa no Gemba"),
                   ("Walk from dispatch back to supplier", "Caminhe da expedição"),
                   ("Time real cycles yourself", "Cronometre ciclos reais"),
                   ("Count WIP at every buffer", "Conte o WIP")],
        "example": "Rahul's system showed one number for test WIP, his physical count another. He reconciled "
                   "them before any math.",
        "example_cue": "O sistema do Rahul mostrava",
        "script": "O mapeamento começa no Gemba, onde o trabalho acontece de fato. Caminhe da expedição até "
                  "o fornecedor. Você verá as filas reais, e se o material é puxado ou empurrado. "
                  "Cronometre ciclos reais você mesmo, várias vezes, em vez de confiar em tempos padrão. "
                  "Conte o WIP em cada pulmão. O sistema do Rahul mostrava um número de WIP no teste. A "
                  "contagem física mostrava outro. Ele conciliou os dois antes de qualquer conta. Agora, em "
                  "que ritmo seu cliente precisa que você vá?",
    },
    {
        "key": "p06", "num": 6, "title": "Customer Demand & TAKT",
        "points": [("TAKT: the pace your customer needs", "O TAKT define o ritmo"),
                   ("Net time ÷ good units, same period", "Divida o tempo líquido disponível"),
                   ("Compare every station against it", "Agora compare cada posto")],
        "example": "1,200 good boxes in one shift → TAKT 21 seconds, about 170 an hour. A 24-second station "
                   "can't keep up alone.",
        "example_cue": "A linha do Rahul roda",
        "script": "O TAKT define o ritmo que seu cliente precisa. Divida o tempo líquido disponível pelas "
                  "unidades boas pedidas, no mesmo período. O tempo líquido exclui pausas e paradas "
                  "planejadas. A linha do Rahul roda um turno e precisa de mil e duzentas caixas boas por "
                  "dia. Isso dá um TAKT de vinte e um segundos por unidade, ou cerca de cento e setenta por "
                  "hora. Agora compare cada posto com ele. Um posto roda em vinte e quatro segundos. O que "
                  "isso significa? Ele não acompanha, a menos que um segundo posto rode em paralelo.",
    },
    {
        "key": "p07", "num": 7, "title": "The Current-State Map",
        "points": [("Demand on the right, work upstream", "Ponha a demanda do cliente"),
                   ("Data under each box", "Coloque os dados"),
                   ("Draw the information flow", "Depois desenhe o fluxo de informação"),
                   ("Check it with your operators", "Por fim, pergunte aos operadores")],
        "example": "Planning released weekly batches; test could only handle a daily rate — boxes piled up "
                   "in between.",
        "example_cue": "O mapa do Rahul revelou",
        "script": "Agora desenhe o estado atual. Ponha a demanda do cliente à direita e suba por cada "
                  "processo e pulmão. Coloque os dados sob cada caixa. Depois desenhe o fluxo de "
                  "informação. Previsões, programações diárias, ordens de produção e sinais Kanban. O mapa "
                  "do Rahul revelou um descompasso. O planejamento liberava lotes semanais à montagem, mas "
                  "o teste só aguentava um ritmo diário. Então caixas semiacabadas se acumulavam. Por fim, "
                  "pergunte aos operadores. As setas batem com um dia normal?",
    },
    {
        "key": "p08", "num": 8, "title": "Lead Time & Inventory",
        "points": [("Timeline: working vs waiting", "A linha do tempo separa"),
                   ("Waiting = buffer ÷ daily demand", "Para estimar a espera"),
                   ("Value-added ratio: a signal, not proof", "Essa fatia mínima")],
        "example": "Three buffers at 1,200 a day = 3.5 days of waiting vs 15 minutes of processing.",
        "example_cue": "Rahul tem três pulmões",
        "script": "A linha do tempo separa o tempo de trabalho do tempo de espera. Para estimar a espera, "
                  "divida o estoque de cada pulmão pela demanda diária. Rahul tem três pulmões e demanda de "
                  "mil e duzentas por dia. Juntos, somam três dias e meio de espera. O processamento real "
                  "soma só quinze minutos. Vê a diferença? Essa fatia mínima é o índice de valor agregado. "
                  "Trate isso como um sinal, não prova de que toda espera pode sumir. Então, por que esse "
                  "estoque está ali?",
    },
    {
        "key": "p09", "num": 9, "title": "Constraints & Causes",
        "points": [("A map shows where, not why", "O mapa diz onde olhar"),
                   ("Long queues, expediting, rework loops", "Procure filas longas"),
                   ("Dig deeper: Pareto, five whys, fishbone", "Depois aprofunde")],
        "example": "2,000 boxes waiting at test: too few testers, downtime, firmware or batch releases? "
                   "Check before buying.",
        "example_cue": "Rahul achou duas mil",
        "script": "O mapa diz onde olhar, não por que acontece. Procure filas longas, urgências frequentes "
                  "e ciclos de retrabalho. Depois aprofunde com Pareto, cinco porquês ou espinha de peixe. "
                  "Rahul achou duas mil caixas esperando no teste. Faltavam testadores? Paradas? Firmware "
                  "instável? Ou grandes lotes liberados? Cada um pede uma solução diferente. Então ele "
                  "checou os dados antes de comprarem outro testador. O que você checaria primeiro?",
    },
    {
        "key": "p10", "num": 10, "title": "Future State: Flow & Pull",
        "points": [("Continuous flow at or below TAKT", "Use fluxo contínuo"),
                   ("Capped first-in, first-out lanes", "use uma pista primeiro a entrar, primeiro a sair"),
                   ("Supermarket with pull signals", "use um supermercado"),
                   ("One pacemaker process", "Depois escolha um marcapasso")],
        "example": "Rahul's design: assembly and packing share a capped lane; boards are pulled from a "
                   "supermarket.",
        "example_cue": "No projeto do Rahul",
        "script": "Agora desenhe o estado futuro. Precisa ser melhor e realista. Use fluxo contínuo onde as "
                  "etapas rodam no TAKT ou abaixo. Onde não dá, use uma pista primeiro a entrar, primeiro a "
                  "sair, com limite fixo. Onde o fluxo não conecta, use um supermercado com sinais de "
                  "puxar. Depois escolha um marcapasso, o único processo que você programa. No projeto do "
                  "Rahul, montagem e embalagem dividem uma pista limitada. As placas são puxadas de um "
                  "supermercado. Onde sua linha pode fluir?",
    },
    {
        "key": "p11", "num": 11, "title": "Pitch, Kanban & Refill",
        "points": [("Pitch = TAKT × pack quantity", "O pitch é o ritmo"),
                   ("Kanban size: lead time and demand", "O tamanho do Kanban depende"),
                   ("Prove replenishment before cutting stock", "Prove que a reposição funciona")],
        "example": "Packs of 20 → a 7-minute pitch. A kit lasts 6 minutes but a refill takes 12: more kits, "
                   "or a faster refill.",
        "example_cue": "As embalagens do Rahul têm",
        "script": "O nivelamento deixa o puxar previsível. O pitch é o ritmo para mover uma embalagem "
                  "padrão. É o TAKT vezes a quantidade por embalagem. As embalagens do Rahul têm vinte "
                  "caixas, então o pitch é sete minutos. O tamanho do Kanban depende do lead time de "
                  "reposição e da demanda. Um kit dura seis minutos, mas a reposição leva doze. Precisa de "
                  "mais kits, ou repor mais rápido. A regra: prove que a reposição funciona antes de cortar "
                  "estoque. Pronto para o caso todo?",
    },
    {
        "key": "p12", "num": 12, "title": "Worked Case Study",
        "points": [("1,200 boxes a day; 4,200 waiting", "A demanda é de mil e duzentas"),
                   ("3.5 days of queue time", "São três dias e meio"),
                   ("Future state: buffers halved", "O estado futuro corta"),
                   ("Validate capacity, material, quality first", "A capacidade de teste")],
        "example": "Queue time falls to under two days — a 50% cut. But he doesn't flip the switch yet.",
        "example_cue": "A fila cai",
        "script": "Este é o caso do Rahul, com números de treino. A demanda é de mil e duzentas caixas por "
                  "dia. Hoje, quatro mil e duzentas unidades esperam em três pulmões. São três dias e meio "
                  "de fila. O estado futuro corta cada pulmão pela metade, para duas mil e cem unidades. A "
                  "fila cai para menos de dois dias. Um corte de cinquenta por cento. Mas ele ainda não "
                  "vira a chave. A capacidade de teste, a entrega de material e os controles de qualidade "
                  "aguentam menos pulmão? Como checar?",
    },
    {
        "key": "p13", "num": 13, "title": "KPIs & Real Benefits",
        "points": [("Measure the whole flow", "Meça o fluxo todo"),
                   ("Lead time, WIP, delivery, FPY", "Acompanhe lead time, WIP"),
                   ("Baseline, then verify for weeks", "Defina uma base"),
                   ("Watch for stock that just moved", "Cuidado com estoque")],
        "example": "Lower WIP frees about ₹31 lakh of inventory — cash released once, not profit every year.",
        "example_cue": "O WIP menor do Rahul",
        "script": "Meça o fluxo todo, não só a velocidade do posto. Acompanhe lead time, WIP, entrega no "
                  "prazo e rendimento de primeira. Defina uma base e confirme por várias semanas "
                  "representativas. Cuidado com estoque que só mudou de lugar. Aqui há uma armadilha de "
                  "dinheiro. O WIP menor do Rahul libera cerca de trinta e um lakh de rúpias em estoque. É "
                  "caixa liberado uma vez. Não são trinta e um lakh de lucro todo ano. Seu financeiro "
                  "notaria a diferença? Relate com honestidade.",
    },
    {
        "key": "p14", "num": 14, "title": "Governance & 90 Days",
        "points": [("Every function has a role", "Melhorar o fluxo de valor exige"),
                   ("Days 1–30: pick family, map current", "Nos primeiros trinta dias"),
                   ("Days 31–60: design future, pilot pull", "Nos trinta seguintes"),
                   ("Days 61–90: stabilize, audit, scale", "Nos últimos trinta")],
        "example": "Rahul fixed the test bottleneck before cutting its buffer — otherwise the line starves.",
        "example_cue": "Rahul resolveu o gargalo do teste",
        "script": "Melhorar o fluxo de valor exige todas as áreas. O planejamento cuida da programação. A "
                  "produção cuida do fluxo, a Qualidade dos controles, e Materiais da reposição. A gerência "
                  "remove barreiras. Nos primeiros trinta dias, escolha a família e mapeie o estado atual. "
                  "Nos trinta seguintes, desenhe o estado futuro e teste mudanças de puxar. Nos últimos "
                  "trinta, estabilize, audite e expanda. Rahul resolveu o gargalo do teste antes de cortar "
                  "o pulmão. Senão, falta material na linha. Qual seria seu primeiro piloto?",
    },
    {
        "key": "p15", "num": 15, "title": "Do's, Don'ts & Template",
        "points": [("Update when demand or routing changes", "Atualize quando"),
                   ("Map real flow, involve operators", "Então mapeie o fluxo real"),
                   ("Cycle time ≠ lead time", "não confunda tempo de ciclo"),
                   ("Check capacity before removing buffers", "não tire pulmões")],
        "example": "A map with only process boxes isn't a value stream map. It's just a flowchart.",
        "example_cue": "Um mapa só com caixas de processo",
        "script": "Um bom mapa é uma ferramenta viva de decisão. Atualize quando a demanda, o roteiro ou as "
                  "grandes restrições mudarem. Então mapeie o fluxo real, com unidades consistentes, e "
                  "envolva os operadores. Mostre retrabalho e sinais de planejamento. Mas não confunda "
                  "tempo de ciclo com lead time. Não chame uma liberação única de caixa de ganho anual. E "
                  "não tire pulmões antes de checar capacidade e reposição. Um mapa só com caixas de "
                  "processo não é um mapa do fluxo de valor. É só um fluxograma.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "One product family", "icon": "box"}, {"label": "Material + information", "icon": "sequence"},
        {"label": "Work vs waiting", "icon": "clock"}, {"label": "A shared picture", "icon": "person"}]},
    "p02": {"type": "versus", "items": [
        {"label": "2 days waiting", "sub": "for material release", "icon": "clock", "with": "example"},
        {"label": "15 minutes of real work", "sub": "built and tested", "icon": "wrench", "with": "example"}]},
    "p03": {"type": "matrix", "prefix": "check", "cols": ["Assembly", "Phone test", "Audio test", "Packing"],
            "note": "Same packing, different test: separate maps", "items": [
        {"label": "Phones", "cells": [3, 3, None, 3], "with": 2},
        {"label": "Audio", "cells": [3, None, 3, 3], "with": 3}]},
    "p04": {"type": "icons", "items": [
        {"label": "Customer, supplier", "icon": "box"}, {"label": "Process + data boxes", "icon": "clipboard"},
        {"label": "Triangles: inventory", "icon": "stack"}, {"label": "Material vs information", "icon": "sequence"}]},
    "p05": {"type": "flow", "items": [
        {"label": "Go to the gemba", "icon": "walk"},
        {"label": "Walk back from dispatch", "icon": "sequence"},
        {"label": "Time real cycles", "icon": "clock"},
        {"label": "Count every buffer", "sub": "Reconcile with the system", "icon": "count", "tone": "good"}]},
    "p06": {"type": "icons", "items": [
        {"label": "TAKT", "sub": "The customer's pace", "icon": "clock", "with": 0},
        {"label": "Net time ÷ good units", "icon": "count", "with": 1},
        {"label": "Compare every station", "icon": "scale", "with": 2}],
        "then": {"type": "bars", "label": "TAKT", "value": 21, "suffix": " s", "note": "can't keep up alone",
                 "unit": "1,200 good boxes a shift ≈ 170 an hour", "with": "example", "items": [
            {"label": "One station", "value": 24, "tone": "bad", "with": "example"}]}},
    "p07": {"type": "flow", "items": [
        {"label": "Planning: weekly batches", "icon": "calendar", "with": "example"},
        {"label": "Boxes pile up", "sub": "Semi-finished, waiting", "icon": "stack", "tone": "bad", "with": "example"},
        {"label": "Test: a daily rate", "icon": "test", "with": "example"}]},
    "p08": {"type": "icons", "items": [
        {"label": "Working vs waiting", "icon": "clock", "with": 0},
        {"label": "Buffer ÷ daily demand", "icon": "count", "with": 1},
        {"label": "Value-added ratio", "sub": "A signal, not proof", "icon": "search", "with": 2}],
        "then": {"type": "stat", "value": 3.5, "decimals": 1, "suffix": " days", "icon": "clock", "label": "of waiting",
                 "unit": "vs just 15 minutes of processing", "with": "example"}},
    "p09": {"type": "flow", "items": [
        {"label": "A map shows where, not why", "icon": "search", "with": 0},
        {"label": "Queues, expediting, rework", "icon": "stack", "with": 1},
        {"label": "Pareto, five whys, fishbone", "icon": "gear", "with": 2}],
        "then": {"type": "icons", "with": "example", "items": [
            {"label": "Too few testers?", "icon": "test", "with": "example"},
            {"label": "Downtime?", "icon": "clock", "with": "example"},
            {"label": "Firmware?", "icon": "chip", "with": "example"},
            {"label": "Batch releases?", "icon": "stack", "with": "example"}]}},
    "p10": {"type": "flow", "items": [
        {"label": "Boards pulled from a supermarket", "icon": "tray"},
        {"label": "Assembly", "icon": "wrench"},
        {"label": "A capped FIFO lane", "icon": "sequence"},
        {"label": "Packing: the pacemaker", "icon": "box", "tone": "good"}]},
    "p11": {"type": "icons", "items": [
        {"label": "Pitch = TAKT × pack", "icon": "count", "with": 0},
        {"label": "Kanban size", "icon": "label", "with": 1},
        {"label": "Prove the refill", "icon": "check", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Packs of 20: a 7-minute pitch", "icon": "box", "with": "example"},
            {"label": "A kit lasts 6 min; a refill takes 12", "icon": "clock", "tone": "bad", "with": "example"},
            {"label": "More kits, or a faster refill", "icon": "check", "tone": "good", "with": "example"}]}},
    "p12": {"type": "stat", "value": 3.5, "decimals": 1, "suffix": " days", "icon": "clock", "label": "of queue time today",
            "unit": "4,200 units waiting ÷ 1,200 a day", "with": 1,
            "then": {"type": "compare", "before": {"label": "Today", "value": 4200}, "after": {"label": "Future state", "value": 2100},
                     "unit": "units waiting across three buffers", "note": "Queue time cut by half (planned)", "with": 2}},
    "p13": {"type": "icons", "items": [
        {"label": "The whole flow", "icon": "sequence"}, {"label": "Lead time, WIP, delivery, FPY", "icon": "chartUp"},
        {"label": "Baseline, then weeks", "icon": "calendar"}, {"label": "Stock that just moved", "icon": "stack", "tone": "bad"}],
        "then": {"type": "stat", "value": 31, "prefix": "₹", "suffix": " lakh", "icon": "box", "label": "of inventory freed",
                 "unit": "Cash released once: not profit every year", "with": "example"}},
    "p14": {"type": "timeline", "items": [
        {"label": "Pick the family, map current", "sub": "Days 1–30", "icon": "search", "with": 1},
        {"label": "Design future, pilot pull", "sub": "31–60", "icon": "sequence", "with": 2},
        {"label": "Stabilize, audit, scale", "sub": "61–90", "icon": "chartUp", "with": 3}]},
    "p15": {"type": "icons", "items": [
        {"label": "Update when things change", "icon": "sequence", "tone": "good"},
        {"label": "Real flow, with operators", "icon": "person", "tone": "good"},
        {"label": "Cycle ≠ lead time", "icon": "cross", "tone": "bad"},
        {"label": "Capacity before cutting buffers", "icon": "warning", "tone": "bad"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "A buffer holds 2,400 units and demand is 1,200 a day. How many days of inventory is "
                    "that?",
        "options": ["Half a day", "2 days", "1,200 days"],
        "correct": 1,
        "explanation": "Inventory days = units waiting ÷ daily demand = 2,400 ÷ 1,200 = 2 days.",
        "q_script": "Teste rápido. Um pulmão tem duas mil e quatrocentas unidades, e a demanda é de mil e "
                    "duzentas por dia. Quantos dias de estoque são? Pense uns segundos.",
        "a_script": "Dois dias. Divida as unidades paradas pela demanda diária. O pulmão guarda exatos dois "
                    "dias de produção.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "Rahul finds 2,000 boxes waiting at test. What should the team do FIRST?",
        "options": ["Buy another tester right away", "Confirm the cause: capacity, downtime, firmware or batch release",
                    "Cut the buffer in half to force flow"],
        "correct": 1,
        "explanation": "A map shows where to look, not why. Confirm the mechanism first; buying a tester or "
                       "cutting the buffer blindly may fix nothing, or starve the line.",
        "q_script": "Mais uma, e esta é um cenário. Rahul acha duas mil caixas esperando no teste. O que a "
                    "equipe deve fazer primeiro? Pense um pouco.",
        "a_script": "Confirme a causa primeiro. Pode ser capacidade, paradas, firmware ou lotes grandes. "
                    "Comprar um testador ou cortar o pulmão às cegas pode não resolver nada, ou esvaziar a "
                    "linha.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
