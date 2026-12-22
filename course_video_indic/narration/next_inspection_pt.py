"""next_inspection in Portuguese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Portuguese neural female voice (pt-BR-FranciscaNeural).

  bash tools/build_hindi.sh next_inspection_pt --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "ni_pt"
NAME = "next_inspection_pt"
LANG = "pt"
VOICE = "pt-BR-FranciscaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Portuguese script for the voice. Longest first.
SPOKEN = {
    "One Point Lesson": "uân póint léssom",
    "Next Inspection": "nékst inspékchon",
    "Poka Yoke": "Pôca Iôque",
    "Pareto": "Paréto",
    "Jidoka": "Djidôca",
    "Andon": "Ándon",
    "FMEA": "éfe ême é á",
    "CTQ": "cê tê quê",
    "SOP": "ésse ó pê",
    "SMT": "ésse ême tê",
    "PCB": "pê cê bê",
    "MSA": "ême ésse á",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Um conector solto, na estação três. Ninguém notou. Passou por mais quatro estações, "
    "teste final e embalagem. Aí um cliente abriu a caixa. Já viu isso? Nesta aula, você vai "
    "aprender Next Inspection. Vai ver como cada processo protege o próximo e pega defeitos "
    "onde nascem. Vamos seguir Anita, engenheira de qualidade numa linha de câmeras de "
    "segurança, fazendo exatamente isso."
)
OUTRO_SCRIPT = (
    "Então, três coisas para lembrar. Não faça, não passe e não aceite defeito. Verifique os "
    "pontos críticos no lugar mais cedo possível e reaja rápido. E siga levando seus "
    "controles para antes, rumo à prevenção. Sua ação para esta semana: escolha uma entrega "
    "na sua linha e anote o que o processo seguinte precisa dela. Ótimo trabalho ao concluir "
    "esta aula. A seguir, você vai aprender a One Point Lesson."
)

# One story thread: Anita's security-camera line. Assembly -> firmware -> test ->
# packing. Loose connectors and wrong labels were escaping downstream.
# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Next Inspection Is",
        "points": [("Each process protects the next one", "cada processo protege"),
                   ("Confirm critical points before hand-off", "Antes de passar o trabalho"),
                   ("Não faça defeito", "Não faça defeito"),
                   ("Don't pass a defect", "Não passe defeito"),
                   ("Don't accept a defect", "Não aceite defeito")],
        "example": "Anita's housing station now checks the connector lock first.",
        "example_cue": "Na linha da Anita",
        "script": "A ideia central é esta. Next Inspection significa que cada processo protege o próximo. "
                  "Antes de passar o trabalho, você confirma os pontos críticos. E a estação que recebe não "
                  "aceita um defeito calada. Devolve na hora. Três regras resumem tudo. Não faça defeito. "
                  "Não passe defeito. Não aceite defeito. Na linha da Anita, a estação de carcaça agora "
                  "confere primeiro a trava do conector. Então, por que isso importa tanto?",
    },
    {
        "key": "p02", "num": 2, "title": "Why Catch It Early",
        "points": [("Defects cost more at every step", "Um defeito fica mais caro"),
                   ("Early detection = fast feedback", "Detectar cedo também"),
                   ("More inspection ≠ quality", "Mais inspeção não cria")],
        "example": "Loose connector: seconds to fix at assembly → open, repair, retest after test → a return "
                   "at the customer.",
        "example_cue": "Na montagem, um conector solto",
        "script": "Um defeito fica mais caro a cada etapa que avança. Na montagem, um conector solto se "
                  "corrige em segundos. Depois do teste, você abre a carcaça, conserta e testa de novo. No "
                  "cliente, é devolução e um golpe no seu nome. Detectar cedo também dá retorno rápido. A "
                  "causa ainda está fresca, então é fácil achar. Mas atenção. Mais inspeção não cria "
                  "qualidade. Então, onde devem ficar as verificações?",
    },
    {
        "key": "p03", "num": 3, "title": "Three Levels of Inspection",
        "points": [("Source: check the condition first", "A inspeção na fonte verifica"),
                   ("Self: check your own output", "A autoinspeção é"),
                   ("Next process: check before accepting", "A inspeção no processo seguinte")],
        "example": "Anita's line: a sensor checks orientation, the assembler confirms the lock, the tester "
                   "confirms the model.",
        "example_cue": "Na linha da Anita",
        "script": "Há três níveis. A inspeção na fonte verifica a condição que poderia gerar o defeito, "
                  "antes que ele aconteça. A autoinspeção é você conferir o que produziu, ali onde fez. A "
                  "inspeção no processo seguinte é a estação que recebe conferir antes de aceitar. Na linha "
                  "da Anita, um sensor verifica a orientação. O montador confirma a trava. E o testador "
                  "confirma o modelo. Qual nível é mais forte? O mais perto da fonte.",
    },
    {
        "key": "p04", "num": 4, "title": "The Next Process Is My Customer",
        "points": [("The next process is your customer", "O processo seguinte é seu cliente"),
                   ("Right product, quantity, quality, label, timing", "Ele precisa do produto certo"),
                   ("Never knowingly pass an abnormal unit", "Nunca passe de propósito"),
                   ("Raise it through Andon", "acione o Andon")],
        "example": "Anita's assemblers asked the firmware team: what do you need from us?",
        "example_cue": "Os montadores da Anita",
        "script": "Pense em cada entrega como uma venda. O processo seguinte é seu cliente. Ele precisa do "
                  "produto certo, na quantidade e qualidade certas, com a etiqueta e o prazo certos. Então "
                  "siga o SOP e confirme seus pontos críticos. Nunca passe de propósito uma unidade "
                  "anormal. Em vez disso, acione o Andon. Os montadores da Anita só perguntaram à equipe de "
                  "firmware: do que vocês precisam de nós? Já fez essa pergunta ao seu processo seguinte?",
    },
    {
        "key": "p05", "num": 5, "title": "Leaders Make It Real",
        "points": [("Leaders back anyone who stops for quality", "Os líderes devem apoiar"),
                   ("Respond quickly when called", "Devem responder"),
                   ("Record defects to learn, never to blame", "E os defeitos devem ser registrados")],
        "example": "An operator stopped Anita's line for a cracked lens — her manager thanked her in front "
                   "of the team.",
        "example_cue": "Quando uma operadora parou",
        "script": "Eis o que faz ou desfaz a Next Inspection. Seus líderes. Se forçam a seguir rodando com "
                  "problema, as verificações viram formalidade. Os líderes devem apoiar quem para pela "
                  "qualidade. Devem responder rápido ao chamado. E os defeitos devem ser registrados para "
                  "aprender, nunca para culpar. Quando uma operadora parou a linha da Anita por uma lente "
                  "trincada, o gerente agradeceu a ela diante da equipe. O que aconteceria na sua linha?",
    },
    {
        "key": "p06", "num": 6, "title": "Choosing What to Inspect",
        "points": [("Choose checks by risk", "Então escolha pelo risco"),
                   ("Customer CTQ: function, safety, fit", "Comece pelo que seu cliente"),
                   ("FMEA and repeat escapes", "Depois olhe seu FMEA"),
                   ("Where can a wrong part or label slip in?", "Pergunte onde peça")],
        "example": "Anita chose four: connector lock, firmware version, housing seal and label.",
        "example_cue": "Anita escolheu quatro",
        "script": "Não dá para verificar tudo com o mesmo cuidado. Então escolha pelo risco. Comece pelo "
                  "que seu cliente sente, como função, segurança e encaixe. São seus pontos CTQ. Depois "
                  "olhe seu FMEA e os defeitos que seguem escapando. Pergunte onde peça, ajuste ou etiqueta "
                  "errada poderia entrar. Anita escolheu quatro: trava do conector, versão do firmware, "
                  "vedação da carcaça e etiqueta. Em risco alto, prefira a prevenção à inspeção visual. "
                  "Então, como montar uma boa barreira?",
    },
    {
        "key": "p07", "num": 7, "title": "Designing an Inspection Gate",
        "points": [("Define good and bad, with samples", "Primeiro, defina o que é bom"),
                   ("Choose the method", "Depois escolha o método"),
                   ("Set how often you check", "Defina a frequência"),
                   ("Decide the reaction in advance", "E decida a reação")],
        "example": "Anita's seal gate: boundary samples on the bench and a red bin for rejects.",
        "example_cue": "A barreira de vedação da Anita",
        "script": "Uma boa barreira é rápida, clara e difícil de pular. Primeiro, defina o que é bom e "
                  "ruim, com amostras-limite se der. Depois escolha o método: calibrador, sensor, leitura "
                  "ou inspeção visual. Defina a frequência. E decida a reação antes de surgir qualquer "
                  "defeito. A barreira de vedação da Anita tem amostras na bancada e uma caixa vermelha "
                  "para rejeitos. E quando a barreira acha algo, o que acontece?",
    },
    {
        "key": "p08", "num": 8, "title": "The Reaction Plan",
        "points": [("Stop or signal with Andon", "Pare ou sinalize com o Andon"),
                   ("Identify defect, model, serial", "Identifique o defeito"),
                   ("Contain back to the last good unit", "Contenha cada unidade"),
                   ("Correct, verify, prevent", "Corrija o processo")],
        "example": "Wrong firmware at test: every unit since the last good check was held.",
        "example_cue": "Quando o testador da Anita",
        "script": "Você reage, rápido e em ordem. Pare ou sinalize com o Andon. Identifique o defeito, o "
                  "modelo e o número de série. Contenha cada unidade até a última boa conhecida. Corrija o "
                  "processo e verifique a primeira unidade boa antes de reiniciar. Depois ache a causa raiz "
                  "e evite que volte. Quando o testador da Anita achou firmware errado, tudo desde a última "
                  "verificação boa foi retido. Plano vago significa atraso e estoque misturado.",
    },
    {
        "key": "p09", "num": 9, "title": "Lean Tools That Help",
        "points": [("Poka Yoke stops the wrong part or step", "Poka Yoke impede"),
                   ("Jidoka and Andon stop and call help", "Jidoka e Andon"),
                   ("Standard work makes good and bad obvious", "Trabalho padrão e padrões visuais"),
                   ("FMEA defines risks, audits check controls", "Seu FMEA define")],
        "example": "Anita swapped a visual label check for a scan match — now the wrong label can't print.",
        "example_cue": "Anita trocou a checagem visual",
        "script": "Next Inspection funciona melhor com outras ferramentas Lean. Poka Yoke impede que a peça "
                  "ou etapa errada sequer aconteça. Jidoka e Andon param a linha e pedem ajuda. Trabalho "
                  "padrão e padrões visuais deixam bom e ruim óbvios. Seu FMEA define os riscos, e "
                  "auditorias checam se os controles são usados. Anita trocou a checagem visual da etiqueta "
                  "por leitura de código. Agora a etiqueta errada não imprime. Onde mais isso funcionaria?",
    },
    {
        "key": "p10", "num": 10, "title": "Electronics Examples",
        "points": [("SMT: optical inspection, verified feeders", "No SMT"),
                   ("Assembly: barcode for the PCB, screw counter", "Na montagem"),
                   ("Firmware: version interlock", "No firmware"),
                   ("Packing: weight check and scans", "Na embalagem")],
        "example": "Each check sits right after the step it protects. Final inspection is the last safety "
                   "net.",
        "example_cue": "Cada verificação fica logo depois",
        "script": "Vamos à linha. No SMT, a inspeção óptica automática verifica as placas, e os "
                  "alimentadores são conferidos. Na montagem, um código de barras confirma a PCB certa, e "
                  "um contador confirma cada parafuso. No firmware, um intertravamento checa a versão antes "
                  "de liberar. Na embalagem, pesagem e leituras pegam acessório faltando. Note o padrão. "
                  "Cada verificação fica logo depois da etapa que protege. E a inspeção final? É sua última "
                  "rede de segurança, não seu sistema de qualidade.",
    },
    {
        "key": "p11", "num": 11, "title": "Quality at the Source",
        "points": [("Upstream builds to standard", "Quem está antes produz no padrão"),
                   ("Downstream accepts only good output", "Quem está depois"),
                   ("Problems go back to the station that made them", "Qualquer problema volta direto"),
                   ("Beware the inspection trap", "cuidado com a armadilha da inspeção")],
        "example": "Anita's line once had an inspector after every station. She moved three into prevention "
                   "projects.",
        "example_cue": "A linha da Anita já funcionou",
        "script": "Next Inspection apoia a qualidade na fonte. Quem está antes produz no padrão. Quem está "
                  "depois só aceita o que é bom. Qualquer problema volta direto à estação que o gerou, e a "
                  "causa é corrigida. Agora, cuidado com a armadilha da inspeção. Pôr um inspetor depois de "
                  "cada estação custa caro e esconde processos fracos. A linha da Anita já funcionou assim. "
                  "Ela levou três inspetores para projetos de prevenção. Dá para confiar nas verificações "
                  "que ficaram?",
    },
    {
        "key": "p12", "num": 12, "title": "Can You Trust the Check?",
        "points": [("False accepts let defects escape", "Um falso aceite"),
                   ("False rejects invite bypassing", "Uma falsa rejeição"),
                   ("Clear definitions, photos, boundary samples", "Então defina os defeitos"),
                   ("Train the checkers", "Treine quem verifica"),
                   ("Calibrate gauges, run MSA", "Calibre os instrumentos"),
                   ("Control lighting and viewing distance", "Controle a luz")],
        "example": "Anita's two inspectors disagreed on one seal in five. Better samples fixed it.",
        "example_cue": "Os dois inspetores da Anita",
        "script": "Uma verificação só serve se você confia nela. Um falso aceite deixa um defeito escapar. "
                  "Uma falsa rejeição gera retrabalho inútil, e o pessoal passa a burlar a checagem. Então "
                  "defina os defeitos com clareza, com fotos e amostras-limite. Treine quem verifica. "
                  "Calibre os instrumentos e faça um estudo de medição, o MSA. Controle a luz e a distância "
                  "de visão. Os dois inspetores da Anita discordavam em uma vedação a cada cinco. Amostras "
                  "melhores resolveram. Como medir o sucesso?",
    },
    {
        "key": "p13", "num": 13, "title": "KPIs for Next Inspection",
        "points": [("First pass yield up", "O rendimento de primeira passagem deve subir"),
                   ("Escape rate down", "A taxa de escape deve cair"),
                   ("Rework, repeat defects, response time", "Veja a taxa de retrabalho"),
                   ("False calls tracked", "E acompanhe os falsos alarmes")],
        "example": "Yield rising while inspection effort falls = you're winning.",
        "example_cue": "Se o rendimento sobe",
        "script": "Use um conjunto equilibrado de números. O rendimento de primeira passagem deve subir. A "
                  "taxa de escape deve cair. São defeitos achados adiante que deviam ser pegos antes. Veja "
                  "a taxa de retrabalho e os defeitos repetidos. Meça o tempo de resposta, do sinal à "
                  "contenção. E acompanhe os falsos alarmes, para saber se as verificações são confiáveis. "
                  "Se o rendimento sobe e o esforço de inspeção cai, você ganha. Vamos aos resultados da "
                  "Anita?",
    },
    {
        "key": "p14", "num": 14, "title": "Case Study: Camera Line",
        "points": [("Hand-off checks at 4 risk points", "Pôs checagens de entrega"),
                   ("Reaction plan posted at each gate", "Cada barreira ganhou"),
                   ("Seal and label checks became interlocks", "As checagens de vedação e etiqueta"),
                   ("Weekly escape review with the source", "Toda semana")],
        "example": "After 8 weeks: escapes 18 → 3 a week, rework more than halved, first pass yield 98.5%.",
        "example_cue": "Em oito semanas",
        "script": "Anita fez assim. Pôs checagens de entrega em quatro pontos de risco. Cada barreira "
                  "ganhou plano de reação afixado. As checagens de vedação e etiqueta viraram "
                  "intertravamentos. Toda semana, revisou cada escape com a estação de origem. Em oito "
                  "semanas, os escapes caíram de dezoito a três por semana. O retrabalho caiu mais da "
                  "metade. O rendimento de primeira passagem foi a noventa e oito e meio por cento. Como "
                  "você implantaria?",
    },
    {
        "key": "p15", "num": 15, "title": "Roadmap & Daily Checklist",
        "points": [("Select by risk and Pareto, map the flow", "Escolha um produto usando risco e Pareto"),
                   ("Design checks with reaction plans", "Projete as verificações"),
                   ("Pilot one line, compare before / after", "Faça um piloto numa linha"),
                   ("Standardize SOP, FMEA, training", "Depois padronize o SOP")],
        "example": "Daily questions: Are the criteria visible? Can your operators explain the reaction plan?",
        "example_cue": "Todo dia, faça perguntas simples",
        "script": "Implante passo a passo. Escolha um produto usando risco e Pareto. Mapeie o fluxo e liste "
                  "os pontos críticos. Projete as verificações na fonte, própria e no processo seguinte, "
                  "com planos de reação. Faça um piloto numa linha e compare antes e depois. Depois "
                  "padronize o SOP, o FMEA e o treinamento. Todo dia, faça perguntas simples. Os critérios "
                  "estão visíveis? Seus operadores explicam o plano de reação? Proteja o processo seguinte, "
                  "sempre.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Don't make", "sub": "a defect", "icon": "wrench", "with": 2},
        {"label": "Don't pass", "sub": "a defect", "icon": "lock", "with": 3},
        {"label": "Don't accept", "sub": "a defect", "icon": "shield", "with": 4}]},
    "p02": {"type": "flow", "items": [
        {"label": "At assembly", "sub": "Seconds to fix", "icon": "wrench", "tone": "good", "with": "example"},
        {"label": "After test", "sub": "Open, repair, retest", "icon": "test", "with": "example"},
        {"label": "At the customer", "sub": "A return, and a hit to your name", "icon": "box", "tone": "bad", "with": "example"}]},
    "p03": {"type": "ladder", "top": "STRONGEST: CLOSEST TO THE SOURCE", "bottom": "LAST LINE OF DEFENSE", "items": [
        {"label": "Source", "icon": "sensor"}, {"label": "Self", "icon": "hand"},
        {"label": "Next process", "icon": "search"}]},
    "p04": {"type": "flow", "items": [
        {"label": "Your station", "sub": "Follow the SOP", "icon": "wrench", "with": 0},
        {"label": "Check the critical points", "sub": "Product, quantity, label, timing", "icon": "check", "with": 1},
        {"label": "Next process", "sub": "Your customer", "icon": "person", "tone": "good", "with": 2}]},
    "p05": {"type": "icons", "items": [
        {"label": "Back the stop", "icon": "shield"}, {"label": "Respond fast", "icon": "clock"},
        {"label": "Learn, never blame", "icon": "person", "tone": "good"}]},
    "p06": {"type": "icons", "items": [
        {"label": "Customer CTQ", "sub": "Function, safety, fit", "icon": "person", "with": 1},
        {"label": "FMEA + escapes", "sub": "What keeps getting out", "icon": "clipboard", "with": 2},
        {"label": "Slip-in points", "sub": "Wrong part, setting, label", "icon": "label", "with": 3}],
        "then": {"type": "icons", "with": "example", "items": [
            {"label": "Connector lock", "icon": "lock", "with": "example"},
            {"label": "Firmware version", "icon": "chip", "with": "example"},
            {"label": "Housing seal", "icon": "shield", "with": "example"},
            {"label": "Label", "icon": "label", "with": "example"}]}},
    "p07": {"type": "icons", "items": [
        {"label": "Good vs bad samples", "icon": "shape"}, {"label": "The method", "icon": "sensor"},
        {"label": "How often", "icon": "clock"}, {"label": "The reaction", "icon": "warning"}]},
    "p08": {"type": "flow", "items": [
        {"label": "Stop: Andon", "icon": "warning", "tone": "bad"},
        {"label": "Identify", "sub": "Defect, model, serial", "icon": "search"},
        {"label": "Contain", "sub": "Back to the last good unit", "icon": "lock"},
        {"label": "Correct, verify, prevent", "icon": "check", "tone": "good"}]},
    "p09": {"type": "icons", "items": [
        {"label": "Poka Yoke", "icon": "key"}, {"label": "Jidoka + Andon", "icon": "warning"},
        {"label": "Standard work", "icon": "clipboard"}, {"label": "FMEA + audits", "icon": "shield"}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Visual label check", "sub": "Easy to miss", "icon": "search"},
            {"label": "Scan match", "sub": "The wrong label can't print", "icon": "barcode"}]}},
    "p10": {"type": "flow", "items": [
        {"label": "SMT", "sub": "Optical inspection, verified feeders", "icon": "chip"},
        {"label": "Assembly", "sub": "PCB barcode, screw counter", "icon": "barcode"},
        {"label": "Firmware", "sub": "Version interlock", "icon": "lock"},
        {"label": "Packing", "sub": "Weight check and scans", "icon": "scale"}]},
    "p11": {"type": "flow", "items": [
        {"label": "Upstream builds to standard", "icon": "wrench", "with": 0},
        {"label": "Downstream accepts only good", "icon": "check", "with": 1},
        {"label": "Problems go back to the source", "icon": "sequence", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "An inspector after every station", "sub": "Costly; hides weak processes", "icon": "person"},
            {"label": "3 moved to prevention", "sub": "Quality at the source", "icon": "shield"}]}},
    "p12": {"type": "icons", "items": [
        {"label": "False accept", "icon": "cross", "tone": "bad"}, {"label": "False reject", "icon": "warning", "tone": "bad"},
        {"label": "Clear definitions", "icon": "clipboard"}, {"label": "Trained checkers", "icon": "person"},
        {"label": "Calibrate, MSA", "icon": "gear"}, {"label": "Lighting", "icon": "sensor"}],
        "then": {"type": "stat", "value": 5, "prefix": "1 / ", "icon": "search", "label": "seals the two inspectors disagreed on",
                 "unit": "Better boundary samples fixed it", "with": "example"}},
    "p13": {"type": "icons", "items": [
        {"label": "First pass yield", "sub": "Up", "icon": "chartUp", "tone": "good"},
        {"label": "Escape rate", "sub": "Down", "icon": "chartDown", "tone": "good"},
        {"label": "Rework, response time", "icon": "clock"},
        {"label": "False calls", "icon": "warning"}]},
    "p14": {"type": "flow", "items": [
        {"label": "Checks at 4 risk points", "icon": "search", "tone": "good"},
        {"label": "Reaction plan at each gate", "icon": "clipboard", "tone": "good"},
        {"label": "Seal + label interlocks", "icon": "lock", "tone": "good"},
        {"label": "Weekly escape review", "icon": "calendar", "tone": "good"}],
        "then": {"type": "compare", "before": {"label": "Before", "value": 18}, "after": {"label": "After 8 weeks", "value": 3},
                 "unit": "escapes a week", "note": "First pass yield 98.5%", "with": "example"}},
    "p15": {"type": "steps", "items": [
        {"label": "Select by risk", "with": 0}, {"label": "Map the flow", "with": 0},
        {"label": "Design checks", "with": 1}, {"label": "Pilot one line", "with": 2},
        {"label": "Standardize", "with": 3}, {"label": "Ask daily", "with": "example"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "A sensor stops the wrong connector orientation before the part is fitted. Which level of "
                    "inspection is this?",
        "options": ["Source inspection", "Self inspection", "Next-process inspection"],
        "correct": 0,
        "explanation": "It checks the condition that would create the defect, before it happens. That is source "
                       "inspection — the strongest level.",
        "q_script": "Verificação rápida. Um sensor barra a orientação errada do conector antes de a peça ser "
                    "montada. Que nível de inspeção é esse? Pense alguns segundos.",
        "a_script": "É inspeção na fonte. Verifica a condição antes que o defeito possa acontecer. É o nível "
                    "mais forte.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "Test keeps finding the same loose connector from assembly, so a manager adds an "
                    "inspector after assembly. What's the better move?",
        "options": ["Add a second inspector to be safe", "Keep the inspector and also fix the cause at assembly",
                    "Remove all checks to save cost", "Ask test to stop reporting it"],
        "correct": 1,
        "explanation": "An extra inspector can contain the risk for now, but a repeat defect means the process "
                       "must be fixed at the source — then the temporary check can be removed.",
        "q_script": "Mais uma, agora um cenário. O teste sempre acha o mesmo conector solto vindo da "
                    "montagem. Um gerente põe um inspetor depois da montagem. Qual é a melhor saída? Pense um "
                    "pouco.",
        "a_script": "Mantenha a verificação por ora, mas corrija a causa na montagem. Defeito repetido pede "
                    "melhorar o processo na fonte. Aí a verificação extra pode sair.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
