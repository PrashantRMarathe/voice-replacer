"""elimination_of_waste in Portuguese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Portuguese neural female voice (pt-BR-FranciscaNeural).

  bash tools/build_hindi.sh elimination_of_waste_pt --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "ew_pt"
NAME = "elimination_of_waste_pt"
LANG = "pt"
VOICE = "pt-BR-FranciscaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Portuguese script for the voice. Longest first.
SPOKEN = {
    "Elimination of Waste": "eliminêichon óv uêist",
    "TIMWOODS": "tim uúds",
    "Pareto": "Paréto",
    "Gemba": "Guêmba",
    "Muda": "Múda",
    "ECRS": "é cê érre ésse",
    "FMEA": "éfe ême é á",
    "SOP": "ésse ó pê",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Todo mês, mil e quinhentas soundbars voltavam para retrabalho. Cada uma custava quarenta "
    "e duas rúpias. Ninguém nunca somou. Já viu isso? Nesta aula, você vai aprender "
    "Elimination of Waste. Vai ver como achar o trabalho que o cliente não paga, remover a "
    "causa e provar o ganho. Vamos seguir Deepak, gerente de produção numa linha de "
    "soundbars."
)
OUTRO_SCRIPT = (
    "Então, três coisas para lembrar. Desperdício é tudo que o cliente não pagaria, mas nunca "
    "suas checagens de segurança ou qualidade. Ache-o com fatos no Gemba, não opiniões. E "
    "remova a causa, depois prove o ganho e mantenha. Sua ação desta semana: caminhe pela "
    "linha por trinta minutos e anote três desperdícios como fatos. Ótimo trabalho nesta "
    "aula. A seguir, você vai aprender FMEA, análise de modo e efeito de falha."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Waste Really Is",
        "points": [("Uses resources, adds no customer value", "Desperdício é qualquer atividade"),
                   ("Not one-time cost cutting", "não é um corte de custos pontual"),
                   ("Remove the cause, prevent it returning", "remove a causa raiz")],
        "example": "Deepak's line: 1,500 soundbars reworked every month.",
        "example_cue": "Na linha de Deepak",
        "script": "Vamos começar pela definição. Desperdício é qualquer atividade que usa tempo, espaço, "
                  "material ou esforço, mas não agrega valor ao cliente. Eliminá-lo não é um corte de "
                  "custos pontual. Você acha o desperdício, remove a causa raiz e impede que volte. Na "
                  "linha de Deepak, mil e quinhentas soundbars eram retrabalhadas por mês. Então, como "
                  "decidir o que é valor e o que é desperdício?",
    },
    {
        "key": "p02", "num": 2, "title": "The Value Test",
        "points": [("Changes the product", "Ela muda o produto"),
                   ("The customer would pay for it", "O cliente pagaria"),
                   ("Done right, the first time", "é feita certo"),
                   ("Else: necessary, or pure waste", "Todo o resto")],
        "example": "Fitting the speaker: value. Re-fitting it after a rattle: pure waste.",
        "example_cue": "Montar o alto-falante",
        "script": "Use um teste simples de valor. Uma atividade agrega valor só quando três coisas são "
                  "verdade. Ela muda o produto. O cliente pagaria por essa mudança. E é feita certo, de "
                  "primeira. Todo o resto é necessário, como uma checagem legal, ou puro desperdício. "
                  "Montar o alto-falante é valor. Remontá-lo depois de um ruído é puro desperdício. Quanto "
                  "do seu dia passa nesse teste?",
    },
    {
        "key": "p03", "num": 3, "title": "Why It Matters",
        "points": [("Faster flow, shorter lead time", "o trabalho flui mais rápido"),
                   ("Fewer defects and less rework", "Menos defeitos"),
                   ("Capacity released, no new spend", "Você libera pessoas"),
                   ("Ideas from the people doing the work", "sua equipe pode")],
        "example": "Deepak's target: free capacity for a new model, without adding a shift.",
        "example_cue": "Deepak precisava",
        "script": "Por que se importar? Porque o desperdício esconde sua capacidade. Remova-o, e o trabalho "
                  "flui mais rápido, e o lead time cai. Menos defeitos, menos retrabalho e menos "
                  "devoluções. Você libera pessoas, máquinas, espaço e caixa, sem novo investimento. E sua "
                  "equipe pode usar suas ideias. Deepak precisava de espaço para um novo modelo, sem criar "
                  "um turno. De onde viria a sua capacidade extra?",
    },
    {
        "key": "p04", "num": 4, "title": "Three Guardrails",
        "points": [("Safety and quality checks aren't waste", "Nunca chame de desperdício"),
                   ("Don't push waste onto someone else", "Não empurre o desperdício"),
                   ("People are never the waste", "pessoas nunca são")],
        "example": "The final audio test stays. It protects the customer.",
        "example_cue": "Na linha de Deepak",
        "script": "Antes de cortar, três limites. Nunca chame de desperdício uma checagem de segurança ou "
                  "qualidade sem aval de uma análise de risco. Não empurre o desperdício para outro turno, "
                  "um fornecedor ou o cliente. Mudar de lugar não é remover. Pessoas nunca são o "
                  "desperdício. Habilidade não usada é. Na linha de Deepak, o teste final de áudio fica. "
                  "Ele protege todo cliente. Que desperdícios procurar?",
    },
    {
        "key": "p05", "num": 5, "title": "The Eight Wastes",
        "points": [("Transport, inventory, motion, waiting", "Transporte, estoque"),
                   ("Overproduction, overprocessing", "superprodução"),
                   ("Defects, unused skills", "defeitos e habilidades não usadas")],
        "example": "Remember them as TIMWOODS.",
        "example_cue": "Lembre deles como TIMWOODS",
        "script": "O Lean agrupa o desperdício em oito tipos. Você vai revê-los na aula de Muda. "
                  "Transporte, estoque, movimento e espera. Depois superprodução e superprocessamento, que "
                  "é fazer mais do que o cliente precisa. Por fim, defeitos e habilidades não usadas. "
                  "Lembre deles como TIMWOODS. Cada um se esconde em toda linha, inclusive na sua. A "
                  "habilidade real não é nomeá-los. É vê-los na sua linha. Então, como olhar?",
    },
    {
        "key": "p06", "num": 6, "title": "The Waste Walk",
        "points": [("Go to the gemba during normal work", "Vá ao Gemba"),
                   ("Record facts, never blame", "Anote fatos"),
                   ("Where, what, how long, how often", "Anote onde aconteceu")],
        "example": "Fact: “Four operators waited 12 minutes for missing grilles.” Opinion: “Stores is always "
                   "late.”",
        "example_cue": "Compare estas duas",
        "script": "Faça uma caminhada do desperdício. Vá ao Gemba na produção normal, não numa visita. "
                  "Anote fatos, e nunca culpe uma pessoa. Anote onde aconteceu, qual produto, quanto tempo "
                  "e com que frequência. Observe as pessoas, as peças e a papelada. Compare estas duas. "
                  "Quatro operadores esperaram doze minutos por grades faltando. Ou, o almoxarifado sempre "
                  "atrasa. Só a primeira diz onde olhar e o tamanho. Qual você consegue corrigir?",
    },
    {
        "key": "p07", "num": 7, "title": "What Deepak Found",
        "points": [("Waiting for late kits", "Operadores esperavam"),
                   ("Reaching and walking for tools", "Esticavam o braço e andavam"),
                   ("A duplicate barcode scan", "o mesmo código de barras"),
                   ("Rework: buzzing soundbars", "o maior era")],
        "example": "Rework was the biggest: 1,500 buzzing soundbars a month.",
        "example_cue": "o maior era",
        "script": "Em uma hora, a equipe de Deepak encheu uma página. Operadores esperavam kits que "
                  "chegavam atrasados. Esticavam o braço e andavam até as chaves de fenda a cada ciclo. A "
                  "embalagem lia o mesmo código de barras duas vezes, em dois sistemas. Mas o maior era o "
                  "retrabalho. Mil e quinhentas soundbars por mês falhavam no teste de zumbido e iam ao "
                  "reparo. Como medir quanto tempo é realmente valor?",
    },
    {
        "key": "p08", "num": 8, "title": "Measure the Flow",
        "points": [("Flow efficiency = value time ÷ lead time", "Eficiência de fluxo é"),
                   ("18 min of value in 240 min", "dezoito minutos"),
                   ("Only 7.5% of the time adds value", "sete e meio")],
        "example": "A soundbar spends 4 hours in the plant. Only 18 minutes change it.",
        "example_cue": "Uma soundbar passa",
        "script": "Coloque um número nisso. Eficiência de fluxo é o tempo que agrega valor, dividido pelo "
                  "lead time total. Uma soundbar passa quatro horas na fábrica de Deepak. Só dezoito "
                  "minutos disso a transformam. É uma eficiência de fluxo de sete e meio por cento. O resto "
                  "é espera, movimento, checagem ou conserto. Calma. Isso é normal no começo. Mas qual "
                  "desperdício atacar primeiro?",
    },
    {
        "key": "p09", "num": 9, "title": "Find the Root Cause",
        "points": [("Pareto: pick the biggest loss", "Use um Pareto"),
                   ("Ask why, with evidence", "Depois pergunte por quê"),
                   ("Fix the cause, not the symptom", "Corrija a causa")],
        "example": "Root cause: no fixed route for the speaker wire, so it touched the cone.",
        "example_cue": "O fio não tinha",
        "script": "Use um Pareto e ataque a maior perda primeiro. Para Deepak, foi o retrabalho. Depois "
                  "pergunte por quê, com provas. Por que as soundbars zumbiam? O fio do alto-falante tocava "
                  "o cone. Por quê? O fio não tinha rota fixa, e cada operador o punha de um jeito. É uma "
                  "causa de processo, não uma pessoa descuidada. Corrija a causa, não o sintoma. Que "
                  "contramedida você escolheria?",
    },
    {
        "key": "p10", "num": 10, "title": "Countermeasures: ECRS",
        "points": [("Eliminate the unnecessary", "Elimine o que"),
                   ("Combine tasks or checks", "Combine tarefas"),
                   ("Rearrange sequence or layout", "Reorganize"),
                   ("Simplify what's left", "Simplifique")],
        "example": "A wire-routing clip, kit carts at the line, one scan instead of two.",
        "example_cue": "A equipe de Deepak escolheu",
        "script": "Pense em ECRS. Elimine o que não é necessário. Combine tarefas ou checagens afins. "
                  "Reorganize a sequência ou o layout. Simplifique o que sobra, e torne visual. A equipe de "
                  "Deepak escolheu três mudanças. Um pequeno clipe que guia o fio do alto-falante por um só "
                  "caminho. Carrinhos de kit entregues na linha a cada hora. E um scan na embalagem em vez "
                  "de dois. Qual letra de ECRS é cada uma?",
    },
    {
        "key": "p11", "num": 11, "title": "The Cost of Defects",
        "points": [("Internal: scrap, rework, retest", "Falhas internas"),
                   ("External: returns, warranty, freight", "Falhas externas"),
                   ("Every repair hides more waste", "cada reparo")],
        "example": "Rework: ₹42 per soundbar, 1,500 a month.",
        "example_cue": "Cada retrabalho",
        "script": "Defeitos são o desperdício mais caro. Falhas internas são sucata, retrabalho, reteste e "
                  "linha parada. Falhas externas são devoluções, garantias e frete urgente. Cada reparo "
                  "esconde mais desperdício: manuseio, espera e papelada. Uma soundbar com zumbido era "
                  "aberta, tinha o fio refeito, retestada e registrada de novo. Cada retrabalho na linha de "
                  "Deepak custava quarenta e duas rúpias. Com mil e quinhentas por mês, somava rápido. "
                  "Então, o clipe funcionou?",
    },
    {
        "key": "p12", "num": 12, "title": "The Results",
        "points": [("Rework: 1,500 down to 300 a month", "O retrabalho caiu"),
                   ("First pass yield up to 99%", "O rendimento de primeira passada"),
                   ("Reaching for tools: 22 s down to 13 s", "pegar ferramentas")],
        "example": "Same people, same shift. Room for the new model.",
        "example_cue": "Mesmas pessoas",
        "script": "Sim, após um teste de quatro semanas. O retrabalho caiu de mil e quinhentas para "
                  "trezentas soundbars por mês. O rendimento de primeira passada subiu para noventa e nove "
                  "por cento. Com kits e ferramentas à mão, pegar ferramentas caiu de vinte e dois segundos "
                  "para treze por ciclo. Mesmas pessoas, mesmo turno, e agora cabe o novo modelo. Mas "
                  "quanto isso valeu em dinheiro?",
    },
    {
        "key": "p13", "num": 13, "title": "Proving the Money",
        "points": [("Savings = avoided cost − cost of the fix", "Economia é"),
                   ("Separate hard savings from capacity", "Separe economia real"),
                   ("Finance confirms the numbers", "o Financeiro deve confirmar")],
        "example": "1,200 fewer reworks × ₹42 × 12 months ≈ ₹6 lakh. Minus ₹1.2 lakh for the fix: ≈ ₹4.8 "
                   "lakh net.",
        "example_cue": "Mil e duzentos retrabalhos",
        "script": "Economia é o custo evitado, menos o custo da solução. Mil e duzentos retrabalhos a menos "
                  "por mês, a quarenta e duas rúpias, em um ano. Dá cerca de seis lakh de rúpias. Clipes, "
                  "carrinhos e o sistema custaram cerca de um vírgula dois lakh. Então o ganho líquido do "
                  "primeiro ano é cerca de quatro vírgula oito lakh. Separe economia real de capacidade "
                  "livre. O Financeiro deve confirmar os números. Como fazer isso durar?",
    },
    {
        "key": "p14", "num": 14, "title": "Make It Stick",
        "points": [("Update SOP, layout, training", "Atualize o SOP"),
                   ("Daily board: target, actual, gap, action", "Um quadro diário"),
                   ("Audit at 7, 30 and 90 days", "Audite aos sete")],
        "example": "Deepak's day-30 audit: one shift had stopped using the clip. Fixed the same day.",
        "example_cue": "No dia trinta",
        "script": "Faça do novo jeito o jeito normal. Atualize o SOP, o layout e o treinamento. Um quadro "
                  "diário mostra a meta, o real, a lacuna e a ação, com um responsável. Audite aos sete, "
                  "trinta e noventa dias, porque o desvio é silencioso. No dia trinta, um turno tinha "
                  "parado de usar o clipe. A equipe de Deepak achou e corrigiu no mesmo dia. Sua auditoria "
                  "teria pegado isso?",
    },
    {
        "key": "p15", "num": 15, "title": "Your 30-Day Plan",
        "points": [("Days 1–7: pick a product, walk, map", "Na primeira semana"),
                   ("Days 8–18: Pareto, root cause, pilot", "Nos onze dias seguintes"),
                   ("Days 19–30: measure, standardize, audit", "Nos últimos doze dias")],
        "example": "Then share it: other lines copy what worked, after checking it fits.",
        "example_cue": "Depois compartilhe",
        "script": "Aqui está um plano de trinta dias para começar agora. Na primeira semana, escolha uma "
                  "família de produtos, vá ao Gemba e mapeie o fluxo. Nos onze dias seguintes, use um "
                  "Pareto, ache a causa raiz e faça um piloto pequeno. Nos últimos doze dias, meça o "
                  "resultado, atualize o padrão e audite. Depois compartilhe, para outras linhas copiarem. "
                  "Qual produto você vai visitar primeiro?",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "No customer value", "icon": "trash", "tone": "bad", "with": 0},
        {"label": "Not one-off cuts", "icon": "calendar", "with": 1},
        {"label": "Remove the cause", "icon": "key", "tone": "good", "with": 2}],
        "then": {"type": "stat", "value": 1500, "icon": "wave", "label": "soundbars reworked every month",
                 "unit": "Deepak's line", "with": "example"}},
    "p02": {"type": "steps", "items": [
        {"label": "Changes the product", "with": 0},
        {"label": "Customer would pay", "with": 1},
        {"label": "Right first time", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Re-fit after a rattle", "sub": "Pure waste", "icon": "wrench", "tone": "bad", "with": "example"},
            {"label": "Fit the speaker", "sub": "Value", "icon": "wave", "tone": "good", "with": "example"}]}},
    "p03": {"type": "icons", "items": [
        {"label": "Faster flow", "icon": "chartDown", "with": 0},
        {"label": "Fewer defects", "icon": "check", "with": 1},
        {"label": "Capacity freed", "icon": "box", "with": 2},
        {"label": "People's ideas", "icon": "person", "tone": "good", "with": 3}]},
    "p04": {"type": "icons", "items": [
        {"label": "Keep safety & quality checks", "icon": "shield", "tone": "good", "with": 0},
        {"label": "Don't shift waste", "icon": "sequence", "with": 1},
        {"label": "People aren't waste", "icon": "person", "with": 2}]},
    "p05": {"type": "icons", "items": [
        {"label": "Transport", "icon": "sequence", "with": 0},
        {"label": "Inventory", "icon": "stack", "with": 0},
        {"label": "Motion", "icon": "walk", "with": 0},
        {"label": "Waiting", "icon": "clock", "with": 0},
        {"label": "Overproduction", "icon": "box", "with": 1},
        {"label": "Overprocessing", "icon": "gear", "with": 1},
        {"label": "Defects", "icon": "cross", "with": 2},
        {"label": "Unused skills", "icon": "person", "with": 2}]},
    "p06": {"type": "flow", "items": [
        {"label": "Normal production", "icon": "walk", "with": 0},
        {"label": "Facts, no blame", "icon": "clipboard", "with": 1},
        {"label": "Where · how long · how often", "icon": "clock", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "“Stores is always late”", "sub": "Opinion", "icon": "cross", "tone": "bad", "with": "example"},
            {"label": "“4 waited 12 min for grilles”", "sub": "Fact", "icon": "check", "tone": "good", "with": "example"}]}},
    "p07": {"type": "icons", "items": [
        {"label": "Late kits", "icon": "clock", "tone": "bad", "with": 0},
        {"label": "Reaching for tools", "icon": "walk", "tone": "bad", "with": 1},
        {"label": "Double scan", "icon": "barcode", "tone": "bad", "with": 2},
        {"label": "Buzzing soundbars", "icon": "wave", "tone": "bad", "with": 3}]},
    "p08": {"type": "compare", "before": {"label": "Lead time", "value": 240}, "after": {"label": "Value-added", "value": 18},
            "unit": "minutes per soundbar", "note": "Flow efficiency 7.5%", "with": 1},
    "p09": {"type": "steps", "items": [
        {"label": "Soundbars buzz", "with": 1},
        {"label": "Wire touches the cone", "with": 1},
        {"label": "No fixed wire route", "with": "example"}]},
    "p10": {"type": "steps", "items": [
        {"label": "Eliminate", "with": 0}, {"label": "Combine", "with": 1},
        {"label": "Rearrange", "with": 2}, {"label": "Simplify", "with": 3}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Wire-routing clip", "icon": "shape", "tone": "good", "with": "example"},
            {"label": "Hourly kit carts", "icon": "box", "with": "example"},
            {"label": "One scan, not two", "icon": "barcode", "with": "example"}]}},
    "p11": {"type": "icons", "items": [
        {"label": "Internal", "sub": "Scrap, rework, retest", "icon": "trash", "tone": "bad", "with": 0},
        {"label": "External", "sub": "Returns, warranty", "icon": "box", "tone": "bad", "with": 1},
        {"label": "Hidden", "sub": "Handling, waiting, paperwork", "icon": "clock", "tone": "bad", "with": 2}],
        "then": {"type": "stat", "value": 42, "prefix": "₹", "icon": "wrench", "label": "per rework",
                 "unit": "1,500 reworks a month", "with": "example"}},
    "p12": {"type": "compare", "before": {"label": "Before", "value": 1500}, "after": {"label": "After", "value": 300},
            "unit": "soundbars reworked a month", "note": "FPY 99% · tool reach 22 s → 13 s", "with": 0},
    "p13": {"type": "stat", "value": 4.8, "decimals": 1, "prefix": "₹", "suffix": " lakh", "icon": "chartUp",
            "label": "net benefit, first year", "unit": "₹6 lakh avoided − ₹1.2 lakh for the fix", "with": "example"},
    "p14": {"type": "timeline", "items": [
        {"label": "Standard updated", "sub": "Day 0", "icon": "clipboard", "with": 0},
        {"label": "Audit", "sub": "Day 7", "icon": "search", "with": 2},
        {"label": "Drift caught", "sub": "Day 30", "icon": "warning", "with": "example"},
        {"label": "Audit", "sub": "Day 90", "icon": "check", "tone": "good", "with": 2}]},
    "p15": {"type": "timeline", "items": [
        {"label": "Walk and map", "sub": "Days 1–7", "icon": "walk", "with": 0},
        {"label": "Cause and pilot", "sub": "Days 8–18", "icon": "search", "with": 1},
        {"label": "Prove and hold", "sub": "Days 19–30", "icon": "check", "tone": "good", "with": 2}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "A product spends 300 minutes in the plant, but only 30 minutes change it. What is the "
                    "flow efficiency?",
        "options": ["10%", "30%", "90%"],
        "correct": 0,
        "explanation": "Flow efficiency = value-added time ÷ total lead time = 30 ÷ 300 = 10%. The other 90% is "
                       "waiting, moving, checking or fixing.",
        "q_script": "Teste rápido. Um produto passa trezentos minutos na fábrica. Só trinta minutos o "
                    "transformam. Qual é a eficiência de fluxo? Pense alguns segundos.",
        "a_script": "É dez por cento. Divida o tempo que agrega valor pelo lead time total. O resto é espera, "
                    "movimento, checagem ou conserto.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "To cut cycle time, a team proposes removing the final audio test. What should happen?",
        "options": ["Remove it: tests don't change the product",
                    "Keep it unless a risk review approves, and cut the defects it catches",
                    "Move the test to the customer's site"],
        "correct": 1,
        "explanation": "Required quality checks aren't waste to cut on a whim. Keep the test unless a risk "
                       "review approves a change, and attack the defects behind it. Moving it to the customer "
                       "only shifts the waste.",
        "q_script": "Mais uma, um cenário. Para cortar o tempo de ciclo, uma equipe quer remover o teste "
                    "final de áudio. O que deve acontecer? Pense um pouco.",
        "a_script": "Mantenha o teste, salvo se uma análise de risco aprovar. Depois ataque os defeitos que "
                    "ele pega. Passar ao cliente só muda o desperdício de lugar.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
