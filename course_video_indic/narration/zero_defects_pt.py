"""zero_defects in Portuguese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Portuguese neural female voice (pt-BR-FranciscaNeural).

  bash tools/build_hindi.sh zero_defects_pt --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "zd_pt"
NAME = "zero_defects_pt"
LANG = "pt"
VOICE = "pt-BR-FranciscaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Portuguese script for the voice. Longest first.
SPOKEN = {
    "Zero Defects": "zírou difécts",
    "Poka Yoke": "Pôca Iôque",
    "Crosby": "Crósbi",
    "Jidoka": "Djidôca",
    "Andon": "Ándon",
    "PFMEA": "pê éfe ême é á",
    "DPMO": "dê pê ême ó",
    "Cpk": "cê pê cá",
    "PPM": "pê pê ême",
    "FPY": "éfe pê ípsilon",
    "SOP": "ésse ó pê",
    "SKU": "ésse cá u",
    "Cp": "cê pê",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9À-ɏḀ-ỿ]){re.escape(en)}(?![A-Za-z0-9À-ɏḀ-ỿ])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Um conector mal encaixado. Passou em toda inspeção visual. Depois, quatrocentos "
    "celulares voltaram para retrabalho. Já passou por isso? Nesta aula, você vai aprender "
    "Zero Defects. Vai ver como medir a qualidade com honestidade e como tornar erros assim "
    "impossíveis. Vamos seguir Priya, engenheira de uma linha de montagem de celulares, "
    "fazendo exatamente isso."
)
OUTRO_SCRIPT = (
    "Então, três coisas para lembrar. Previna defeitos, não só inspecione. Meça com "
    "honestidade, com definições claras. E quando algo falhar, corrija o sistema, não a "
    "pessoa. Sua ação desta semana: escolha um defeito que sempre volta na sua linha e "
    "pergunte como torná-lo impossível. Ótimo trabalho ao concluir esta aula, e o curso todo, "
    "de A a Z. Agora vá e faça uma melhoria na sua linha."
)

# Each page: title, 2-5 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "Meaning & Philosophy",
        "points": [("Every defect is preventable", "trata todo defeito como evitável"),
                   ("Right the first time", "Você busca acertar"),
                   ("Design and control the process", "Projetando e controlando"),
                   ("A discipline, not a promise", "É uma disciplina")],
        "example": "Priya's line: a station now confirms the connector is seated before electrical test.",
        "example_cue": "Na linha de Priya",
        "script": "A ideia central é esta. Zero Defects trata todo defeito como evitável, não como um custo "
                  "normal do negócio. Você busca acertar cada unidade da primeira vez. Como se faz isso? "
                  "Projetando e controlando bem o processo. É uma disciplina, não a promessa de que nada "
                  "nunca dará errado. Na linha de Priya, um posto agora confirma o encaixe do conector "
                  "antes do teste elétrico. E de onde veio essa ideia?",
    },
    {
        "key": "p02", "num": 2, "title": "History & Business Value",
        "points": [("Crosby, 1960s: quality = meeting requirements", "Philip Crosby tornou"),
                   ("Lean adds built-in quality & mistake-proofing", "O Lean moderno soma"),
                   ("Fix the system, not the person", "você corrige o sistema"),
                   ("Leaders remove barriers; operators stop & react", "Líderes removem as barreiras")],
        "example": "To win leaders' support, you need to show the money.",
        "example_cue": "Mas para ganhar esse apoio",
        "script": "Philip Crosby tornou o Zero Defects famoso nos anos sessenta. A definição dele é "
                  "simples. Qualidade é atender requisitos claramente definidos. O Lean moderno soma "
                  "qualidade embutida, trabalho padrão e à prova de erros. A grande mudança é esta. Quando "
                  "surge um defeito, você corrige o sistema, não culpa a pessoa. Líderes removem as "
                  "barreiras, e os operadores têm aval para parar e reagir. Mas para ganhar esse apoio, "
                  "mostre o dinheiro.",
    },
    {
        "key": "p03", "num": 3, "title": "Cost of Poor Quality",
        "points": [("Internal failure: scrap, rework, retest", "Falhas internas incluem"),
                   ("External failure: warranty, returns", "Falhas externas incluem"),
                   ("Hidden: delays, handling, lost capacity", "Depois vêm os custos ocultos"),
                   ("Prevention costs far less", "Prevenir custa bem menos")],
        "example": "Priya's line: 400 reworked phones = ₹32,000 of direct rework — before a single late "
                   "shipment.",
        "example_cue": "No mês passado, a linha de Priya",
        "script": "A má qualidade custa mais do que você pensa. Falhas internas incluem refugo, retrabalho "
                  "e reteste. Falhas externas incluem garantias e devoluções. Depois vêm os custos ocultos, "
                  "como atrasos, manuseio extra e capacidade perdida. No mês passado, a linha de Priya "
                  "retrabalhou quatrocentos celulares. São trinta e duas mil rúpias de retrabalho direto, "
                  "antes de qualquer entrega atrasada. Prevenir custa bem menos. Como medir onde a "
                  "qualidade se perde?",
    },
    {
        "key": "p04", "num": 4, "title": "FTR, FPY & RTY",
        "points": [("First Time Right: no correction at all", "First Time Right é"),
                   ("First Pass Yield: pass a step first time", "First Pass Yield é"),
                   ("Rolled Throughput Yield: multiply every step", "Rolled Throughput Yield multiplica")],
        "example": "Three stages at 98% each give only about 94% together.",
        "example_cue": "Três etapas com noventa e oito",
        "script": "Comece com três medidas de rendimento. First Time Right é atender os requisitos sem "
                  "nenhuma correção. First Pass Yield é a parcela de unidades que passa numa etapa da "
                  "primeira vez. Rolled Throughput Yield multiplica os rendimentos de todas as etapas. Aqui "
                  "está a armadilha. Três etapas com noventa e oito por cento cada parece ótimo. Juntas, "
                  "dão só cerca de noventa e quatro por cento. Que etapa da sua linha puxa o total para "
                  "baixo?",
    },
    {
        "key": "p05", "num": 5, "title": "PPM, DPMO & Targets",
        "points": [("PPM: defective units per million", "PPM conta"),
                   ("DPMO: defects per million opportunities", "DPMO conta"),
                   ("Report sample size and scope", "Sempre informe o tamanho"),
                   ("Never compare PPM with DPMO", "E nunca compare")],
        "example": "Priya found 25 bad phones in 50,000 = 500 PPM.",
        "example_cue": "Priya achou vinte e cinco",
        "script": "Taxas de defeito precisam de um denominador preciso. PPM conta unidades defeituosas por "
                  "milhão. DPMO conta defeitos por milhão de oportunidades. Então defina antes as "
                  "oportunidades de cada unidade. Priya achou vinte e cinco celulares ruins em cinquenta "
                  "mil. São quinhentos PPM. Sempre informe o tamanho e o escopo da amostra. E nunca compare "
                  "um PPM com um DPMO. Agora, como evitar que defeitos sejam feitos?",
    },
    {
        "key": "p06", "num": 6, "title": "Quality at Source",
        "points": [("Every operation owns its output", "cada operação é dona"),
                   ("Next station = your customer", "Trate o próximo posto"),
                   ("Check inputs and setup, follow the SOP", "Verifique primeiro insumos"),
                   ("Wrong? Stop, segregate, escalate", "Se algo parecer errado")],
        "example": "Set-top box line: operators check the thermal pad and screw torque before a unit moves "
                   "on.",
        "example_cue": "Na linha de set-top box",
        "script": "Qualidade na fonte significa que cada operação é dona do que entrega. Trate o próximo "
                  "posto como seu cliente. Verifique primeiro insumos e preparação, depois siga o SOP "
                  "atual. Se algo parecer errado, pare, separe e escale. Não passe adiante. Na linha de "
                  "set-top box ao lado, operadores checam o pad térmico e o torque dos parafusos antes de a "
                  "unidade seguir. Inspeção depois não salva um processo instável. Mas e se as pessoas "
                  "ainda errarem?",
    },
    {
        "key": "p07", "num": 7, "title": "Poka Yoke",
        "points": [("Poka Yoke = mistake-proofing", "Significa à prova de erros"),
                   ("Make errors impossible, or catch them", "Formatos, travas e sensores"),
                   ("Prevention beats a warning label", "Prevenir é melhor que uma etiqueta"),
                   ("Challenge with good & bad samples", "Teste cada dispositivo")],
        "example": "Priya's battery-connector fixture only fits one way; the phone can't move on until the "
                   "check is recorded.",
        "example_cue": "Priya colocou um dispositivo",
        "script": "É aí que entra o Poka Yoke. Significa à prova de erros. Formatos, travas e sensores "
                  "tornam o erro impossível ou o pegam na hora. Prevenir é melhor que uma etiqueta de "
                  "aviso, porque avisos dependem da memória. Priya colocou um dispositivo para o conector "
                  "da bateria que só encaixa de um jeito. O celular não segue até a checagem ser "
                  "registrada. Teste cada dispositivo com amostras boas e ruins, todo turno. E quando algo "
                  "ainda dá errado?",
    },
    {
        "key": "p08", "num": 8, "title": "Jidoka, Andon & Response",
        "points": [("Jidoka: the process stops itself", "Jidoka significa"),
                   ("Andon makes the problem visible", "Um sinal Andon"),
                   ("Clear stop criteria, a named owner", "Você precisa de critérios claros"),
                   ("Restart only when the cause is controlled", "você só reinicia quando")],
        "example": "An audio tester flags repeated channel imbalance: the line stops and suspect units are "
                   "held.",
        "example_cue": "Imagine um testador de áudio",
        "script": "Jidoka significa que o processo detecta a anomalia e para sozinho. Um sinal Andon mostra "
                  "o problema, e as pessoas certas reagem rápido. Você precisa de critérios claros de "
                  "parada e um dono para cada chamado Andon. Imagine um testador de áudio acusando "
                  "desequilíbrio de canal repetidas vezes. A linha para, e as unidades suspeitas são "
                  "retidas. O dispositivo é checado, e você só reinicia quando a causa está controlada. "
                  "Parar não é falha. Esconder o problema é.",
    },
    {
        "key": "p09", "num": 9, "title": "Standard Work & Audits",
        "points": [("Standard work: best, safest method", "Com trabalho padrão"),
                   ("Verify the first unit after changeover", "verifique a primeira unidade"),
                   ("Layered audits confirm controls", "Depois, auditorias de processo"),
                   ("Audit controls, not paperwork", "Audite os controles")],
        "example": "Firmware release needs the approved image, a recipe match and a checksum.",
        "example_cue": "Num posto de firmware",
        "script": "Agora, como manter bons resultados estáveis? Com trabalho padrão. É o método atual "
                  "melhor e mais seguro, com checagens, ajustes e rastreabilidade. Deixe-o visível e "
                  "verifique a primeira unidade após cada troca. Depois, auditorias de processo em camadas "
                  "confirmam que seus controles críticos ainda funcionam. Audite os controles, não a "
                  "papelada. Num posto de firmware, a liberação exige a imagem aprovada, a receita certa e "
                  "um checksum. Mas quão estável é o próprio processo?",
    },
    {
        "key": "p10", "num": 10, "title": "SPC & Process Capability",
        "points": [("SPC: normal variation vs real signals", "Ele separa a variação normal"),
                   ("Cp: spread vs specification", "O Cp compara"),
                   ("Cpk: also checks centering", "O Cpk também verifica"),
                   ("Only with a stable process & calibrated gauge", "Os dois só valem algo")],
        "example": "Screw torque on Priya's line: tight, centered variation gives Cpk ≈ 1.33. That's "
                   "capable.",
        "example_cue": "Veja o torque dos parafusos",
        "script": "O Controle Estatístico de Processo responde isso. Ele separa a variação normal de sinais "
                  "reais que pedem ação. O Cp compara a dispersão do processo com a especificação. O Cpk "
                  "também verifica se o processo está centrado. Os dois só valem algo com o processo "
                  "estável e o instrumento calibrado. Veja o torque dos parafusos na linha de Priya. Com "
                  "variação estreita e centrada, o Cpk dá cerca de um vírgula três três. Isso é capaz. Mas "
                  "como enxergar os riscos chegando?",
    },
    {
        "key": "p11", "num": 11, "title": "PFMEA & Control Plans",
        "points": [("PFMEA: how each step can fail, and why", "Ela pergunta como cada etapa"),
                   ("Control Plan turns it into real checks", "Depois, o Plano de Controle"),
                   ("Method · frequency · owner · reaction", "Cada checagem tem método"),
                   ("Update both after real failures", "Atualize os dois quando")],
        "example": "Missing insulation pad can cause a short → presence interlock + stop-and-hold rule.",
        "example_cue": "Num aparelho de áudio",
        "script": "Você usa uma FMEA de Processo. Ela pergunta como cada etapa pode falhar, por quê, e o "
                  "que previne ou detecta. Depois, o Plano de Controle vira checagens reais. Cada checagem "
                  "tem método, frequência, responsável e reação. Num aparelho de áudio, a falta de um pad "
                  "isolante pode causar curto. Então a FMEA leva a uma trava de presença e a uma regra "
                  "clara de parar e reter. Atualize os dois quando uma falha real ensinar algo.",
    },
    {
        "key": "p12", "num": 12, "title": "Root Cause Analysis",
        "points": [("Define the problem precisely", "começa definindo"),
                   ("Contain suspect stock first", "Contenha primeiro o estoque"),
                   ("Facts, five whys, controlled tests", "Depois use fatos"),
                   ("Why did it happen? Why wasn't it stopped?", "Sua solução deve responder")],
        "example": "Priya's team traced their charging failures to loose connector seating.",
        "example_cue": "A equipe de Priya ligou",
        "script": "As falhas ensinam, se você investigar direito. A Análise de Causa Raiz começa definindo "
                  "bem o problema. Contenha primeiro o estoque suspeito. Depois use fatos, cinco porquês e "
                  "testes controlados, nunca suposições. Sua solução deve responder duas perguntas. Por que "
                  "o defeito aconteceu? E por que nossos controles não o barraram? A equipe de Priya ligou "
                  "as falhas de carga ao encaixe solto do conector. Veja o que fizeram depois.",
    },
    {
        "key": "p13", "num": 13, "title": "Case Study: Mobile Phone",
        "points": [("1,200 of 40,000 failed: 3%", "Mil e duzentos em quarenta"),
                   ("Data split by lot, fixture, station, shift", "A equipe separou os dados"),
                   ("Keyed fixture + automatic seating check", "Então testaram"),
                   ("FMEA and SOP updated", "Atualizaram a FMEA")],
        "example": "Failures fell to 0.5% — an 83% reduction.",
        "example_cue": "As falhas caíram para meio",
        "script": "Este é o caso de Priya. Mil e duzentos em quarenta mil celulares falharam no primeiro "
                  "teste de carga. É uma taxa de falha de três por cento. A equipe separou os dados por "
                  "lote de conector, dispositivo, posto e turno. O padrão apontou o dispositivo. Então "
                  "testaram um dispositivo com chave e checagem automática de encaixe. As falhas caíram "
                  "para meio por cento. É uma redução de oitenta e três por cento. E o que fez durar? "
                  "Atualizaram a FMEA e o SOP.",
    },
    {
        "key": "p14", "num": 14, "title": "Set-Top Box & Audio",
        "points": [("Same thinking, tailored controls", "Basta ajustar os controles"),
                   ("Set-top box: firmware matched to SKU", "Então combine o firmware"),
                   ("Audio: keyed connectors, golden units", "Conectores com chave e checagens"),
                   ("Packing: serial matched to carton", "Na embalagem")],
        "example": "Set-top box: firmware, power, labels. Audio: polarity, sealing, channel balance.",
        "example_cue": "Defeitos de set-top box costumam",
        "script": "O mesmo vale para toda família de produtos. Basta ajustar os controles. Defeitos de "
                  "set-top box costumam envolver firmware, energia e etiquetas. Então combine o firmware "
                  "com o SKU e bloqueie gravação errada. Aparelhos de áudio falham em polaridade, vedação e "
                  "equilíbrio de canais. Conectores com chave e checagens com unidade padrão resolvem. Na "
                  "embalagem, o sistema casa cada serial com sua caixa. O que você protegeria primeiro na "
                  "sua linha?",
    },
    {
        "key": "p15", "num": 15, "title": "KPIs & 90-Day Roadmap",
        "points": [("Lagging: FPY, PPM, cost of poor quality", "Acompanhe os resultados atrasados"),
                   ("Leading: challenge tests, audit scores", "Acompanhe também os controles"),
                   ("Days 1–30: baseline and contain", "Nos primeiros trinta dias"),
                   ("Days 31–60: root causes, pilot Poka Yoke", "Nos trinta seguintes"),
                   ("Days 61–90: verify gains, deploy everywhere", "Nos últimos trinta")],
        "example": "Last 30 days: verify the gains and deploy them on every line.",
        "example_cue": "Nos últimos trinta",
        "script": "Por fim, leve isso à gestão diária. Acompanhe os resultados atrasados, como FPY, PPM e o "
                  "custo da má qualidade. Acompanhe também os controles antecipados, como testes de travas "
                  "e notas de auditoria. Aqui vai um plano simples de noventa dias. Nos primeiros trinta "
                  "dias, meça a base e contenha. Nos trinta seguintes, ache as causas raiz e teste Poka "
                  "Yoke. Nos últimos trinta, confirme os ganhos e leve-os a todas as linhas.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Every defect preventable", "icon": "shield", "with": 0},
        {"label": "Right the first time", "icon": "check", "tone": "good", "with": 1},
        {"label": "Design the process", "icon": "gear", "with": 2},
        {"label": "A discipline", "icon": "clipboard", "with": 3}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Connector seated?", "icon": "sensor", "with": "example"},
            {"label": "Then electrical test", "icon": "test", "tone": "good", "with": "example"}]}},
    "p02": {"type": "timeline", "items": [
        {"label": "Quality = meeting requirements", "sub": "Crosby, 1960s", "icon": "clipboard", "with": 0},
        {"label": "Built-in quality, mistake-proofing", "sub": "Modern Lean", "icon": "key", "with": 1},
        {"label": "Fix the system, not the person", "sub": "Today", "icon": "gear", "with": 2}]},
    "p03": {"type": "icons", "items": [
        {"label": "Internal", "sub": "Scrap, rework, retest", "icon": "trash", "tone": "bad", "with": 0},
        {"label": "External", "sub": "Warranty, returns", "icon": "box", "tone": "bad", "with": 1},
        {"label": "Hidden", "sub": "Delays, handling, capacity", "icon": "clock", "tone": "bad", "with": 2}],
        "then": {"type": "stat", "value": 32000, "prefix": "₹", "icon": "wrench", "label": "of direct rework",
                 "unit": "400 phones reworked in one month", "with": "example"}},
    "p04": {"type": "icons", "items": [
        {"label": "First Time Right", "sub": "No correction at all", "icon": "check", "with": 0},
        {"label": "First Pass Yield", "sub": "Pass a step first time", "icon": "test", "with": 1},
        {"label": "Rolled Throughput Yield", "sub": "Multiply every step", "icon": "sequence", "with": 2}],
        "then": {"type": "bars", "label": "", "note": "98% × 98% × 98% ≈ 94%", "suffix": "%", "with": "example", "items": [
            {"label": "Stage 1", "value": 98, "with": "example"},
            {"label": "Stage 2", "value": 98, "with": "example"},
            {"label": "Stage 3", "value": 98, "with": "example"},
            {"label": "Together", "value": 94, "tone": "bad", "with": "example"}]}},
    "p05": {"type": "versus", "items": [
        {"label": "PPM", "sub": "Defective units per million", "icon": "count", "with": 0},
        {"label": "DPMO", "sub": "Defects per million opportunities", "icon": "search", "with": 1}],
        "then": {"type": "stat", "value": 500, "suffix": " PPM", "icon": "count", "label": "25 bad phones in 50,000",
                 "unit": "Always report sample size and scope", "with": "example"}},
    "p06": {"type": "flow", "items": [
        {"label": "Own your output", "icon": "hand", "with": 0},
        {"label": "Next station = customer", "icon": "person", "with": 1},
        {"label": "Inputs, setup, SOP", "icon": "clipboard", "with": 2},
        {"label": "Stop, segregate, escalate", "icon": "warning", "tone": "bad", "with": 3}]},
    "p07": {"type": "ladder", "top": "STRONGEST", "bottom": "WEAKEST", "items": [
        {"label": "Make it impossible", "icon": "key", "with": 1},
        {"label": "Catch it instantly", "icon": "sensor", "with": 1},
        {"label": "Warning label", "icon": "warning", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Fixture fits one way", "icon": "shape", "with": "example"},
            {"label": "Check recorded", "icon": "clipboard", "with": "example"},
            {"label": "Only then the phone moves on", "icon": "check", "tone": "good", "with": "example"}]}},
    "p08": {"type": "flow", "items": [
        {"label": "Abnormality detected", "sub": "Jidoka", "icon": "sensor", "with": 0},
        {"label": "Andon: make it visible", "icon": "warning", "with": 1},
        {"label": "Stop, hold suspects", "icon": "lock", "tone": "bad", "with": "example"},
        {"label": "Restart when controlled", "icon": "check", "tone": "good", "with": 3}]},
    "p09": {"type": "doc", "items": [
        {"label": "Standard work · Firmware station", "icon": "label", "with": 0},
        {"label": "First unit verified after changeover", "icon": "check", "with": 1},
        {"label": "Approved image + recipe match", "icon": "chip", "with": "example"},
        {"label": "Checksum before release", "icon": "lock", "with": "example"},
        {"label": "Layered audit: controls, not paperwork", "icon": "search", "with": 3}]},
    "p10": {"type": "icons", "items": [
        {"label": "Noise vs real signal", "icon": "wave", "with": 0},
        {"label": "Cp: spread vs spec", "icon": "scale", "with": 1},
        {"label": "Cpk: centered too", "icon": "pin", "with": 2},
        {"label": "Stable process, calibrated gauge", "icon": "gear", "with": 3}],
        "then": {"type": "stat", "value": 1.33, "decimals": 2, "icon": "screw", "label": "Cpk on screw torque",
                 "unit": "Tight, centered variation: capable", "with": "example"}},
    "p11": {"type": "flow", "items": [
        {"label": "PFMEA: how it can fail", "icon": "search", "with": 0},
        {"label": "Control Plan: real checks", "icon": "clipboard", "with": 1},
        {"label": "Method · frequency · owner · reaction", "icon": "person", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Missing insulation pad", "sub": "Can cause a short", "icon": "warning", "tone": "bad", "with": "example"},
            {"label": "Presence interlock", "icon": "sensor", "with": "example"},
            {"label": "Stop-and-hold rule", "icon": "lock", "tone": "good", "with": "example"}]}},
    "p12": {"type": "flow", "items": [
        {"label": "Define precisely", "icon": "clipboard", "with": 0},
        {"label": "Contain suspect stock", "icon": "lock", "with": 1},
        {"label": "Facts, five whys, tests", "icon": "test", "with": 2},
        {"label": "Why made? Why not stopped?", "icon": "search", "tone": "good", "with": 3}]},
    "p13": {"type": "stat", "value": 3, "suffix": "%", "icon": "power", "label": "failed the first charging test",
            "unit": "1,200 of 40,000 phones", "with": 0,
            "then": {"type": "compare", "before": {"label": "Before", "value": 3}, "after": {"label": "After", "value": 0.5},
                     "decimals": 1, "suffix": "%", "unit": "phones failing the first charging test",
                     "note": "An 83% reduction", "with": "example"}},
    "p14": {"type": "icons", "items": [
        {"label": "Set-top box", "sub": "Firmware matched to SKU", "icon": "chip", "with": 1},
        {"label": "Audio", "sub": "Keyed connectors, golden units", "icon": "wave", "with": 2},
        {"label": "Packing", "sub": "Serial matched to carton", "icon": "barcode", "with": 3}]},
    "p15": {"type": "timeline", "items": [
        {"label": "Baseline and contain", "sub": "Days 1–30", "icon": "lock", "with": 2},
        {"label": "Root causes, pilot Poka Yoke", "sub": "31–60", "icon": "search", "with": 3},
        {"label": "Verify gains, deploy everywhere", "sub": "61–90", "icon": "chartUp", "with": 4}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "970 of 1,000 units pass the first test with no rework. What is the First Pass Yield?",
        "options": ["3%", "97%", "9.7 per unit"],
        "correct": 1,
        "explanation": "FPY = first-pass accepted ÷ total = 970 ÷ 1,000 = 97%. It counts only the units that "
                       "passed the first time, with no rework.",
        "q_script": "Teste rápido. De cada mil unidades, novecentas e setenta passam no primeiro teste, sem "
                    "retrabalho. Qual é o First Pass Yield? Pense alguns segundos.",
        "a_script": "É noventa e sete por cento. O First Pass Yield conta só as unidades que passaram da "
                    "primeira vez, divididas pelo total.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "An audio line finds reversed speaker polarity on 30 units this shift. What should the "
                    "team do FIRST?",
        "options": ["Retrain the operator and carry on", "Stop, contain suspect units, then find the root cause",
                    "Add a warning label to the speaker", "Increase final inspection"],
        "correct": 1,
        "explanation": "Contain first: stop and hold suspect units back to the last good point. Then find the "
                       "root cause and prevent it, e.g. with a keyed polarity connector. Blame, labels and extra "
                       "inspection don't stop it recurring.",
        "q_script": "Mais uma, um cenário. Uma linha de áudio acha alto-falante com polaridade invertida em "
                    "trinta unidades neste turno. O que a equipe faz primeiro? Pense um pouco.",
        "a_script": "Primeiro pare e contenha as unidades suspeitas. Depois ache a causa raiz e previna, por "
                    "exemplo com um conector de polaridade com chave. Culpa, etiquetas e mais inspeção não "
                    "impedem que volte.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
