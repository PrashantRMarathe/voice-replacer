"""x_matrix in Portuguese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Portuguese neural female voice (pt-BR-FranciscaNeural).

  bash tools/build_hindi.sh x_matrix_pt --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "xm_pt"
NAME = "x_matrix_pt"
LANG = "pt"
VOICE = "pt-BR-FranciscaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Portuguese script for the voice. Longest first.
SPOKEN = {
    "Hoshin Kanri": "Rôshin Cánri",
    "X-Matrix": "écs mêitrix",
    "Yamazumi": "Iamazúmi",
    "Kaizen": "Káizen",
    "RACI": "rássi",
    "KPI": "cá pê i",
    "BOM": "bê ó ême",
    "SMED": "esméd",
    "IT": "i tê",
    "Plan": "plén",
    "Check": "tchéc",
    "Act": "éct",
    "Do": "dú",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Quarenta projetos de melhoria. Toda equipe ocupada. Mesmo assim, a entrega atrasava, "
    "trimestre após trimestre. Já viu isso? Nesta aula, você vai aprender a X-Matrix, o "
    "coração do Hoshin Kanri numa página. Vai ver como ligar poucas grandes metas aos "
    "projetos e números que as comprovam. Vamos seguir Arjun, chefe de operações numa fábrica "
    "de eletrônicos, transformando um portfólio cheio em foco."
)
OUTRO_SCRIPT = (
    "Então, três coisas para lembrar. Escolha poucas prioridades reais, não uma lista de "
    "desejos. Ligue cada meta a um projeto, um KPI e um responsável. E revise com "
    "honestidade, pois os números precisam mudar, não só o gráfico. Sua ação para esta "
    "semana: escreva um objetivo da sua área como resultado, não atividade. Ótimo trabalho. A "
    "seguir, você vai aprender Yamazumi, o balanceamento do trabalho na sua linha."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "X-Matrix & Hoshin Kanri",
        "points": [("Your whole strategy on one page", "coloca toda a sua estratégia"),
                   ("Objectives → goals → projects → targets → owners", "Ela liga objetivos de longo prazo"),
                   ("A short list of real actions", "Sua função é transformar"),
                   ("Not a chart for the wall", "Não é um gráfico colorido")],
        "example": "Arjun wants reliable delivery and fewer defects. Can he trace that goal to work on the "
                   "floor?",
        "example_cue": "Arjun quer entrega confiável",
        "script": "A ideia central é esta. A X-Matrix coloca toda a sua estratégia numa página. Ela liga "
                  "objetivos de longo prazo, metas do ano, projetos de melhoria, alvos mensuráveis e os "
                  "responsáveis. Sua função é transformar estratégia numa lista curta de ações reais. Não é "
                  "um gráfico colorido para pendurar na parede. Arjun quer entrega confiável e menos "
                  "defeitos. Ele consegue seguir essa meta até o chão de fábrica? Primeiro, de onde vem o "
                  "método?",
    },
    {
        "key": "p02", "num": 2, "title": "Origins & Alignment",
        "points": [("Hoshin Kanri: direction management", "Quer dizer, mais ou menos"),
                   ("Aligns direction with daily work", "Alinha para onde"),
                   ("Limit priorities to what you can resource", "Então limite suas prioridades"),
                   ("Two-way, not top-down", "E mantenha a conversa")],
        "example": "Arjun's site ran dozens of local Kaizens — only a few truly helped customer delivery.",
        "example_cue": "A fábrica tinha dezenas",
        "script": "Hoshin Kanri é uma abordagem japonesa. Quer dizer, mais ou menos, gestão da direção. "
                  "Alinha para onde você vai com o que faz todo dia. A X-Matrix é só o retrato desse "
                  "alinhamento. Eis a armadilha que Arjun achou. A fábrica tinha dezenas de projetos Kaizen "
                  "locais. Poucos ajudavam de fato a entrega ao cliente. Então limite suas prioridades ao "
                  "que seus recursos permitem. E mantenha a conversa nos dois sentidos, não só de cima. E o "
                  "que vai na página?",
    },
    {
        "key": "p03", "num": 3, "title": "Four Core Quadrants",
        "points": [("Breakthrough objectives: 3–5 years", "Primeiro, objetivos de ruptura"),
                   ("Annual objectives: this year", "Segundo, objetivos anuais"),
                   ("Improvement projects", "Terceiro, projetos de melhoria"),
                   ("KPIs and targets: the proof", "Quarto, KPI e metas")],
        "example": "Arjun's chain runs from world-class quality down to one yield target.",
        "example_cue": "A cadeia de Arjun vai",
        "script": "Uma X-Matrix típica tem quatro partes ligadas. Primeiro, objetivos de ruptura, para três "
                  "a cinco anos. Segundo, objetivos anuais, o avanço preciso neste ano. Terceiro, projetos "
                  "de melhoria, o trabalho que muda o desempenho. Quarto, KPI e metas, a prova de que "
                  "funciona. Os responsáveis ficam ao lado, numa grade. O layout varia por modelo, então "
                  "sempre ponha uma legenda. A cadeia de Arjun vai da qualidade de classe mundial até uma "
                  "meta de rendimento. Vamos começar pelo topo.",
    },
    {
        "key": "p04", "num": 4, "title": "Breakthrough Objectives",
        "points": [("A few big outcomes: 3 to 5", "Escolha de três a cinco"),
                   ("Result, horizon, today's baseline", "Diga o resultado"),
                   ("Check for goals that fight", "E veja se há metas")],
        "example": "Arjun's outcome: cut customer returns by two thirds, while output grows.",
        "example_cue": "Arjun escreveu um resultado claro",
        "script": "Objetivos de ruptura nomeiam poucos resultados grandes, além da melhoria do dia a dia. "
                  "Escolha de três a cinco, não uma lista de desejos. Diga o resultado, o prazo e a base de "
                  "hoje. E veja se há metas em conflito, como velocidade contra segurança. Arjun escreveu "
                  "um resultado claro. Cortar as devoluções em dois terços, enquanto a produção cresce. "
                  "Note: é um resultado, não uma atividade. Dá para medir. E como dividir isso para este "
                  "ano?",
    },
    {
        "key": "p05", "num": 5, "title": "Annual Objectives",
        "points": [("Measurable results for this year", "Objetivos anuais transformam"),
                   ("Baseline, target, period, data source", "Defina a base"),
                   ("Catchball: test feasibility together", "Depois use o catchball")],
        "example": "Year one: part of the returns drop, agreed after studying field failures.",
        "example_cue": "No primeiro ano",
        "script": "Objetivos anuais transformam essa direção em resultados mensuráveis neste ano. Não "
                  "distribua só percentuais redondos. Defina a base, a meta, o período e a fonte dos dados. "
                  "Mantenha a lista curta. Depois use o catchball. É o vai e vem em que as equipes testam "
                  "se a meta é viável. No primeiro ano, Arjun mira parte da queda, não toda. As equipes "
                  "concordaram após estudar as falhas em campo. Então, quais projetos levam você lá?",
    },
    {
        "key": "p06", "num": 6, "title": "Improvement Projects",
        "points": [("Problem, scope, owner, milestones, check", "Um bom projeto tem"),
                   ("More inspection rarely = breakthrough", "Mais inspeção"),
                   ("Choose on evidence: impact vs effort", "Escolha projetos com base em evidências")],
        "example": "A barcode-to-BOM interlock blocks wrong components — success claimed only when tests and "
                   "defect data agree.",
        "example_cue": "Na linha de celulares de Arjun",
        "script": "Projetos são as mudanças que movem as metas anuais. Um bom projeto tem problema "
                  "definido, escopo, responsável, marcos e um jeito de verificar o resultado. Eis um erro "
                  "comum. Mais inspeção raramente traz uma ruptura. Escolha projetos com base em "
                  "evidências, e pese impacto contra esforço, custo e risco. Na linha de celulares de "
                  "Arjun, uma trava entre código de barras e BOM bloqueia peças erradas. Mas só declara "
                  "sucesso quando testes e dados de defeito concordam. Como você vai saber que funciona?",
    },
    {
        "key": "p07", "num": 7, "title": "Leading & Lagging KPIs",
        "points": [("Lagging: results already got", "Indicadores de resultado medem"),
                   ("Leading: conditions that predict them", "Indicadores de tendência medem"),
                   ("Define denominator and data source", "Defina o denominador"),
                   ("Don't reward redefined numbers", "E nunca premie")],
        "example": "On Arjun's line, 98% of units pass first time.",
        "example_cue": "Na linha de Arjun",
        "script": "Esse é o papel dos KPI. Indicadores de resultado medem o que já aconteceu, como "
                  "rendimento de primeira, devoluções e entrega no prazo. Indicadores de tendência medem as "
                  "condições que os preveem, como auditorias, checagem de setup e treinamento. Você precisa "
                  "dos dois. Defina o denominador e a fonte de cada um. E nunca premie um número que só "
                  "melhorou porque mudaram a definição. Na linha de Arjun, noventa e oito por cento passam "
                  "de primeira. Mas quanto cada projeto move cada número?",
    },
    {
        "key": "p08", "num": 8, "title": "Correlation Strength",
        "points": [("Symbols show link strength", "A matriz usa símbolos"),
                   ("Agree the legend first", "combinem a legenda antes"),
                   ("Score the link, not importance", "Pontue a ligação"),
                   ("Look for gaps and over-claims", "Depois procure lacunas")],
        "example": "Arjun's fixture interlock strongly cuts wrong parts — and barely touches energy use.",
        "example_cue": "A trava do dispositivo de Arjun",
        "script": "A matriz usa símbolos para mostrar quão forte é a ligação entre dois itens. Muitas "
                  "vezes, círculo cheio é forte e círculo vazio é moderado. Não há convenção universal, "
                  "então combinem a legenda antes. Pontue a ligação, não a importância do item. Depois "
                  "procure lacunas. Há uma meta anual sem projeto por trás? Um projeto que diz ajudar em "
                  "tudo? A trava do dispositivo de Arjun corta muito as peças erradas. Quase não afeta o "
                  "uso de energia. Então, quem garante que aconteça?",
    },
    {
        "key": "p09", "num": 9, "title": "Ownership & Catchball",
        "points": [("One accountable owner each", "Dê a cada objetivo"),
                   ("Name supporting teams", "Nomeie também as equipes"),
                   ("RACI: responsible, accountable, consulted, informed", "Quem executa"),
                   ("Owner needs budget and authority", "Garanta que o responsável")],
        "example": "Set-top box test automation: Engineering, Production, Quality and IT help — one project "
                   "leader stays accountable.",
        "example_cue": "Na automação de testes",
        "script": "Metas falham quando a responsabilidade é vaga. Dê a cada objetivo e projeto um único "
                  "responsável. Nomeie também as equipes de apoio. Essa é a ideia do RACI. Quem executa, "
                  "quem responde, quem é consultado e quem é informado? Garanta que o responsável tenha "
                  "orçamento e autoridade para remover barreiras. Na automação de testes de set-top box de "
                  "Arjun, Engenharia, Produção, Qualidade e IT ajudam. Mas um só líder responde pelo "
                  "projeto. Se travar, você sabe a quem perguntar.",
    },
    {
        "key": "p10", "num": 10, "title": "Construction Workshop",
        "points": [("Gather evidence first", "Antes do workshop"),
                   ("Scope, baseline, objectives, outcomes", "Combine o escopo"),
                   ("High-impact projects, each with a KPI", "Escolha projetos de alto impacto"),
                   ("Score links, assign owners, set reviews", "Por fim, pontue as ligações")],
        "example": "In Arjun's workshop, three departments linked projects to one delivery target.",
        "example_cue": "No workshop de Arjun",
        "script": "Monte a matriz da estratégia até o trabalho real. Antes do workshop, junte dados de "
                  "clientes, desempenho, capacidade e custo. Depois vá passo a passo. Combine o escopo e a "
                  "base. Escolha poucos objetivos de ruptura. Defina os resultados do ano. Escolha projetos "
                  "de alto impacto, e dê a cada um um KPI. Por fim, pontue as ligações, defina responsáveis "
                  "e um ritmo de revisão. No workshop de Arjun, três áreas ligaram projetos a uma meta de "
                  "entrega. Como fica sua matriz pronta?",
    },
    {
        "key": "p11", "num": 11, "title": "Worked Example",
        "points": [("Delivery 90% → 98%", "a entrega no prazo vai"),
                   ("First-pass yield → 99%", "O rendimento de primeira sobe"),
                   ("Changeover 50 → 20 minutes", "O setup cai"),
                   ("Planning, Quality, Engineering own one each", "Planejamento cuida da entrega")],
        "example": "Projects: a readiness dashboard, a barcode interlock and a SMED pilot.",
        "example_cue": "Os projetos são",
        "script": "Esta é a matriz pronta de Arjun. Os números são suposições de treino. As rupturas são "
                  "entrega confiável, prevenção de defeitos e capacidade flexível. Neste ano, a entrega no "
                  "prazo vai de noventa a noventa e oito por cento. O rendimento de primeira sobe para "
                  "noventa e nove. O setup cai de cinquenta minutos para vinte. Os projetos são um painel "
                  "de prontidão, uma trava de código de barras e um piloto de SMED. Planejamento cuida da "
                  "entrega, Qualidade do rendimento e Engenharia do setup. Vê cada linha de visão?",
    },
    {
        "key": "p12", "num": 12, "title": "Review Cadence — PDCA",
        "points": [("A living tool: Plan, Do, Check, Act", "Plan, Do, Check"),
                   ("Daily / weekly: exceptions, milestones", "Todo dia e toda semana"),
                   ("Monthly: KPI trends and risks", "Todo mês, revise"),
                   ("Quarterly: still supports strategy?", "Todo trimestre, pergunte")],
        "example": "Yield stalled even after training — so Arjun checked whether the process control really "
                   "changed.",
        "example_cue": "O rendimento parou",
        "script": "A X-Matrix é uma ferramenta viva, não um pôster. Revise com Plan, Do, Check, Act. "
                  "Compare resultados com metas, ache as causas das lacunas e ajuste. Todo dia e toda "
                  "semana, acompanhe exceções e marcos. Todo mês, revise tendências de KPI e riscos. Todo "
                  "trimestre, pergunte se cada projeto ainda apoia a estratégia. Eis o que Arjun aprendeu. "
                  "O rendimento parou mesmo após o treinamento. Então ele verificou se o controle do "
                  "processo mudou mesmo. Que armadilhas evitar?",
    },
    {
        "key": "p13", "num": 13, "title": "Do's & Don'ts",
        "points": [("A few measurable outcomes, clear owners", "Então mantenha poucos"),
                   ("Check causal links and resources", "Verifique as ligações de causa"),
                   ("Not everything 'strongly linked'", "não marque todo projeto"),
                   ("Finished project ≠ delivered benefit", "Não trate projeto concluído")],
        "example": "One project was marked complete, yet complaints held steady.",
        "example_cue": "Um projeto de Arjun",
        "script": "Uma matriz vira papelada morta rápido. Metas demais, palavras vagas e ligações não "
                  "checadas fazem isso. Então mantenha poucos resultados mensuráveis com responsáveis "
                  "claros. Verifique as ligações de causa e os recursos por trás. Mas não marque todo "
                  "projeto como fortemente ligado a todo KPI. Não trate projeto concluído como benefício "
                  "entregue. E nunca reescreva uma base em silêncio. Um projeto de Arjun foi dado como "
                  "concluído, mas as reclamações não caíram. Como provar valor real?",
    },
    {
        "key": "p14", "num": 14, "title": "Cost–Benefit Math",
        "points": [("On-time delivery = on time ÷ total due", "Entrega no prazo é"),
                   ("Relative drop = drop ÷ old rate", "Redução relativa é"),
                   ("Payback = investment ÷ monthly savings", "Payback é")],
        "example": "Defects 2% → 1.2% sounds small — it's a 40% relative drop. The interlock pays back in 6 "
                   "months.",
        "example_cue": "Defeitos caindo de dois",
        "script": "Benefícios precisam de fórmulas consistentes, ou ninguém confia. Entrega no prazo é "
                  "envios no prazo sobre o total devido. Redução relativa é a queda dividida pela taxa "
                  "antiga. Payback é o investimento dividido pela economia mensal verificada. Eis uma "
                  "armadilha comum. Defeitos caindo de dois por cento para um vírgula dois parece pouco. Na "
                  "verdade, é uma queda relativa de quarenta por cento. E a trava de Arjun se paga em seis "
                  "meses. Então, como começar amanhã?",
    },
    {
        "key": "p15", "num": 15, "title": "90-Day Roadmap",
        "points": [("Days 1–30: baselines, draft matrix", "Nos primeiros trinta dias"),
                   ("Days 31–60: catchball, projects, owners", "Nos trinta seguintes"),
                   ("Days 61–90: check links, review, audit", "Nos últimos trinta")],
        "example": "What outcome? Which target? Which project? Which KPI? Who owns the result?",
        "example_cue": "Que resultado importa",
        "script": "Comece com um piloto, e crie o hábito de revisão antes de espalhar. Nos primeiros trinta "
                  "dias, colete as bases e faça o rascunho da matriz. Nos trinta seguintes, faça o "
                  "catchball, aprove projetos e defina responsáveis. Nos últimos trinta, cheque as "
                  "ligações, revise as lacunas e audite o resultado. Depois faça suas cinco perguntas. Que "
                  "resultado importa? Que meta o apoia? Que projeto muda o processo? Que KPI comprova? E "
                  "quem é dono do resultado?",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "flow", "items": [
        {"label": "Long-term objectives", "icon": "chartUp", "with": 1},
        {"label": "This year's goals", "icon": "calendar", "with": 1},
        {"label": "Improvement projects", "icon": "wrench", "with": 1},
        {"label": "Targets and owners", "icon": "person", "tone": "good", "with": 2}]},
    "p02": {"type": "icons", "items": [
        {"label": "Direction management", "icon": "sequence", "with": 0},
        {"label": "Strategy meets daily work", "icon": "calendar", "with": 1}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Dozens of local Kaizens", "sub": "Few helped delivery", "icon": "stack", "with": "example"},
            {"label": "A few resourced priorities", "sub": "Two-way, not top-down", "icon": "key", "with": 2}]}},
    "p03": {"type": "icons", "items": [
        {"label": "Breakthrough", "sub": "3–5 years", "icon": "chartUp", "with": 0},
        {"label": "Annual", "sub": "This year", "icon": "calendar", "with": 1},
        {"label": "Projects", "sub": "The work", "icon": "wrench", "with": 2},
        {"label": "KPIs & targets", "sub": "The proof", "icon": "check", "tone": "good", "with": 3}]},
    "p04": {"type": "icons", "items": [
        {"label": "3 to 5 big outcomes", "icon": "key", "with": 0},
        {"label": "Result, horizon, baseline", "icon": "clipboard", "with": 1},
        {"label": "Goals that fight", "sub": "Speed vs safety", "icon": "scale", "tone": "bad", "with": 2}],
        "then": {"type": "stat", "value": 2, "suffix": "/3", "icon": "chartDown", "label": "fewer customer returns",
                 "unit": "While output grows: a result, not an activity", "with": "example"}},
    "p05": {"type": "doc", "items": [
        {"label": "Annual objective · Year 1", "icon": "label", "with": 0},
        {"label": "Baseline · target · period", "icon": "clipboard", "with": 1},
        {"label": "Data source named", "icon": "search", "with": 1},
        {"label": "Catchball: is it feasible?", "icon": "sequence", "with": 2},
        {"label": "Agreed from field failures", "icon": "check", "with": "example"}]},
    "p06": {"type": "icons", "items": [
        {"label": "Problem, scope, owner", "icon": "clipboard", "with": 0},
        {"label": "More inspection", "sub": "Rarely a breakthrough", "icon": "search", "tone": "bad", "with": 1},
        {"label": "Impact vs effort", "icon": "scale", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Scan the part barcode", "icon": "barcode", "with": "example"},
            {"label": "Check against the BOM", "icon": "clipboard", "with": "example"},
            {"label": "Wrong part? Blocked", "icon": "lock", "tone": "good", "with": "example"}]}},
    "p07": {"type": "versus", "items": [
        {"label": "Lagging", "sub": "Yield, returns, delivery", "icon": "chartUp", "with": 0},
        {"label": "Leading", "sub": "Audits, setups, training", "icon": "search", "with": 1}],
        "then": {"type": "stat", "value": 98, "suffix": "%", "icon": "check", "label": "pass first time",
                 "unit": "First-pass yield on Arjun's line", "with": "example"}},
    "p08": {"type": "matrix", "prefix": "check", "cols": ["Wrong parts", "Yield", "Energy"],
            "note": "Score the link, not the importance", "items": [
        {"label": "Interlock", "cells": [3, 3, None], "with": "example"},
        {"label": "SMED pilot", "cells": [None, None, 3], "with": "example"}]},
    "p09": {"type": "icons", "items": [
        {"label": "Responsible", "icon": "wrench", "with": 2},
        {"label": "Accountable", "sub": "One owner", "icon": "person", "tone": "good", "with": 0},
        {"label": "Consulted", "icon": "search", "with": 2},
        {"label": "Informed", "icon": "clipboard", "with": 2}]},
    "p10": {"type": "steps", "items": [
        {"label": "Evidence", "with": 0}, {"label": "Scope, baseline", "with": 1},
        {"label": "Objectives", "with": 1}, {"label": "Projects + KPI", "with": 2},
        {"label": "Links, owners", "with": 3}, {"label": "Review rhythm", "with": 3}]},
    "p11": {"type": "compare", "before": {"label": "Today", "value": 90}, "after": {"label": "This year", "value": 98},
            "suffix": "%", "unit": "on-time delivery", "note": "Planning owns it", "with": 0,
            "then": {"type": "icons", "with": "example", "items": [
                {"label": "Readiness dashboard", "sub": "Delivery", "icon": "chartUp", "with": "example"},
                {"label": "Barcode interlock", "sub": "Yield to 99%", "icon": "barcode", "with": "example"},
                {"label": "SMED pilot", "sub": "Changeover 50 → 20 min", "icon": "clock", "with": "example"}]}},
    "p12": {"type": "timeline", "items": [
        {"label": "Exceptions, milestones", "sub": "Daily / weekly", "icon": "calendar", "with": 1},
        {"label": "KPI trends, risks", "sub": "Monthly", "icon": "chartUp", "with": 2},
        {"label": "Still on strategy?", "sub": "Quarterly", "icon": "search", "with": 3}]},
    "p13": {"type": "icons", "items": [
        {"label": "Few outcomes, clear owners", "icon": "person", "tone": "good", "with": 0},
        {"label": "Check links + resources", "icon": "check", "tone": "good", "with": 1},
        {"label": "Everything 'strong'", "icon": "cross", "tone": "bad", "with": 2},
        {"label": "Finished ≠ delivered", "icon": "warning", "tone": "bad", "with": 3}]},
    "p14": {"type": "compare", "before": {"label": "Before", "value": 2}, "after": {"label": "After", "value": 1.2},
            "decimals": 1, "suffix": "%", "unit": "defect rate", "note": "A 40% relative drop · 6-month payback", "with": "example"},
    "p15": {"type": "timeline", "items": [
        {"label": "Baselines, draft matrix", "sub": "Days 1–30", "icon": "clipboard", "with": 0},
        {"label": "Catchball, projects, owners", "sub": "31–60", "icon": "person", "with": 1},
        {"label": "Check links, review, audit", "sub": "61–90", "icon": "search", "with": 2}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "Which of these belongs in the KPIs / targets dimension, not the breakthrough objectives?",
        "options": ["Become world-class in product quality", "Raise first-pass yield to 99% this year", "Delight every customer"],
        "correct": 1,
        "explanation": "A target is measurable, with a number and a date. The others are directional objectives, "
                       "not measures.",
        "q_script": "Teste rápido. Qual destes pertence aos KPI e metas, e não aos objetivos de ruptura? "
                    "Pense alguns segundos.",
        "a_script": "Elevar o rendimento de primeira para noventa e nove por cento neste ano. Uma meta tem "
                    "número e data. Os outros dois são direções, não medidas.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "A plant's annual on-time delivery goal has no project linked to it. What should the team "
                    "do FIRST?",
        "options": ["Mark a strong link to the nearest project", "Find or launch a project that can move delivery — or rethink the goal",
                    "Leave it; the KPI will improve on its own"],
        "correct": 1,
        "explanation": "A goal with no supporting project is a gap. Close it with real work, or revise the goal; "
                       "never fill the box with a link that has no mechanism.",
        "q_script": "Mais uma, e esta é um cenário. A meta anual de entrega de uma fábrica não tem projeto "
                    "ligado. O que a equipe deve fazer primeiro? Pense um pouco.",
        "a_script": "Ache ou lance um projeto que mova de fato a entrega, ou repense a meta. Desenhar uma "
                    "ligação sem mecanismo real só esconde a lacuna.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
