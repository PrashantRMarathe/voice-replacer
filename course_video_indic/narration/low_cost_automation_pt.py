"""low_cost_automation in Portuguese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Portuguese neural female voice (pt-BR-FranciscaNeural).

  bash tools/build_hindi.sh low_cost_automation_pt --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "lc_pt"
NAME = "low_cost_automation_pt"
LANG = "pt"
VOICE = "pt-BR-FranciscaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Portuguese script for the voice. Longest first.
SPOKEN = {
    "Low Cost Automation": "lôu cóst ótomêichon",
    "Gemba": "Guêmba",
    "Muda": "Múda",
    "Mura": "Múra",
    "Muri": "Múri",
    "ECRS": "é cê érre ésse",
    "LCA": "éle cê á",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Na linha do Gaurav, cada grade de caixa de som ia no martelo de borracha. Quatrocentas "
    "batidas por hora, por operador. Pulsos doloridos e grades soltas chacoalhando no teste. "
    "Já viu isso? Nesta aula, você vai aprender Low Cost Automation. Veja como dispositivos "
    "simples e seguros tiram trabalho repetitivo e erros, sem uma linha de robôs. Vamos "
    "seguir Gaurav, engenheiro de processo numa linha de caixas de som Bluetooth."
)
OUTRO_SCRIPT = (
    "Então, três coisas para lembrar. Simplifique primeiro e nunca automatize desperdício. "
    "Escolha a solução segura mais simples que resolve, com a segurança como primeiro filtro. "
    "E prove o ganho real, depois mantenha como qualquer máquina. Sua ação desta semana: ache "
    "um movimento repetitivo na sua linha e pergunte se dá para eliminá-lo antes de "
    "automatizar. Ótimo trabalho nesta aula. A seguir, você vai aprender Muda, Mura e Muri."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Low Cost Automation Is",
        "points": [("Simple, reliable, economical devices", "simples, confiáveis"),
                   ("Remove repetitive work and errors", "para tirar trabalho repetitivo"),
                   ("No full automation needed", "sem pular direto")],
        "example": "Gaurav's target: grille seating, done by hand with a rubber mallet.",
        "example_cue": "O alvo do Gaurav",
        "script": "Low Cost Automation, ou LCA, é usar dispositivos simples, confiáveis e econômicos. Você "
                  "os usa para tirar trabalho repetitivo, evitar erros e melhorar a segurança. E faz isso "
                  "sem pular direto para uma linha toda automática. Pense em grampos, guias, sensores e "
                  "pequenos cilindros de ar. O alvo do Gaurav era o encaixe da grade, ainda feito à mão com "
                  "martelo. Que ideias guiam a LCA?",
    },
    {
        "key": "p02", "num": 2, "title": "The Core Philosophy",
        "points": [("Automate the need, not the complexity", "Automatize a necessidade"),
                   ("Simplify before automating", "Simplifique antes"),
                   ("Keep people in the loop", "Mantenha as pessoas"),
                   ("Measure it, maintain it", "E meça o ganho")],
        "example": "A fancy robot was quoted at ₹18 lakh. Gaurav asked: what does the job really need?",
        "example_cue": "Um robô foi orçado",
        "script": "Algumas ideias guiam toda boa LCA. Automatize a necessidade, não a complexidade. Comece "
                  "pelo problema e pela função que você precisa. Simplifique antes de automatizar. Mantenha "
                  "as pessoas no processo, para as anomalias ficarem visíveis. E meça o ganho, depois "
                  "mantenha. Um robô foi orçado em dezoito lakh de rúpias. Gaurav fez uma pergunta. Do que "
                  "esse trabalho precisa de verdade?",
    },
    {
        "key": "p03", "num": 3, "title": "When LCA Makes Sense",
        "points": [("Frequent, repetitive motions", "se repete a cada ciclo"),
                   ("Ergonomic or safety risk", "machuca as pessoas"),
                   ("Steps missed or done the wrong way", "passos são esquecidos"),
                   ("Bottleneck, but no case for a robot", "há um gargalo")],
        "example": "Grille seating: every cycle, wrist strain, and uneven seating. All four boxes ticked.",
        "example_cue": "O encaixe da grade marcava",
        "script": "A LCA faz sentido quando um movimento se repete a cada ciclo, muitas vezes por turno. "
                  "Quando o trabalho machuca as pessoas ou cria risco. Quando passos são esquecidos, "
                  "invertidos ou trocados. E quando há um gargalo, mas automação total não compensa. Também "
                  "serve para produtos de volume incerto. O encaixe da grade marcava tudo. Mas o que baixo "
                  "custo nunca pode significar?",
    },
    {
        "key": "p04", "num": 4, "title": "Low Cost, Never Low Safety",
        "points": [("Safety is the first design gate", "Segurança é o primeiro"),
                   ("Guards, stops, risk assessment", "Proteções, paradas de emergência"),
                   ("A normal sensor isn't a safety device", "um sensor ou controlador comum")],
        "example": "Gaurav's rule: no device runs until the safety team signs the risk assessment.",
        "example_cue": "A regra do Gaurav",
        "script": "Baixo custo nunca pode significar pouca segurança ou engenharia ruim. Segurança é o "
                  "primeiro filtro, antes de custo ou velocidade. Proteções, paradas de emergência, análise "
                  "de risco e normas elétricas continuam valendo. E lembre: um sensor ou controlador comum "
                  "não é um dispositivo de segurança. A regra do Gaurav era simples. Nada funciona até a "
                  "segurança assinar a análise de risco. Que tipos de LCA existem?",
    },
    {
        "key": "p05", "num": 5, "title": "Levels of LCA",
        "points": [("Mechanical: gravity, springs, guides", "Auxílios mecânicos"),
                   ("Pneumatic: clamps, presses, grippers", "Auxílios pneumáticos"),
                   ("Sensors and simple controls", "Sensores detectam"),
                   ("Pick the lowest level that works", "Escolha o menor nível")],
        "example": "Manual → assisted → semi-automatic → automatic.",
        "example_cue": "Pense numa escada",
        "script": "Há vários níveis. Auxílios mecânicos usam gravidade, molas, alavancas e guias, sem "
                  "energia nenhuma. Auxílios pneumáticos usam pequenos cilindros de ar para prender ou "
                  "prensar. Sensores detectam presença, posição ou sequência, e controles simples rodam os "
                  "passos. Pense numa escada, do manual ao todo automático. Escolha o menor nível que "
                  "atenda com segurança. Por onde começar?",
    },
    {
        "key": "p06", "num": 6, "title": "The LCA Method",
        "points": [("Observe and measure", "Observe o trabalho real"),
                   ("Simplify, then define the function", "simplifique"),
                   ("Concept, risk review, prototype", "esboce um conceito"),
                   ("Validate, standardize, replicate", "valide")],
        "example": "Gaurav's baseline: 28 s cycle, 18 loose grilles per 1,000 speakers.",
        "example_cue": "A base do Gaurav",
        "script": "Siga um método claro. Observe o trabalho real e meça tempo, movimento, defeitos e risco. "
                  "Depois simplifique e defina exatamente que função o dispositivo deve cumprir. Em "
                  "seguida, esboce um conceito, revise os riscos e faça um protótipo. Por fim, valide, "
                  "padronize e copie onde servir. A base do Gaurav era um ciclo de vinte e oito segundos e "
                  "dezoito grades soltas por mil. O que vem primeiro?",
    },
    {
        "key": "p07", "num": 7, "title": "ECRS Before Automation",
        "points": [("Eliminate, combine, rearrange, simplify", "Eliminar, combinar"),
                   ("Only then automate", "Só então"),
                   ("Automated waste is still waste", "desperdício automatizado")],
        "example": "Gaurav eliminated a separate tap-test step: the new press would confirm seating itself.",
        "example_cue": "Gaurav achou",
        "script": "Simplifique primeiro, com ECRS. Eliminar, combinar, reorganizar e simplificar. Só então "
                  "automatize o que sobrou. Por quê? Porque desperdício automatizado continua sendo "
                  "desperdício. Só fica mais rápido, mais caro e mais difícil de mudar. Gaurav achou um "
                  "passo para eliminar antes de tudo. Os operadores batiam de novo em cada grade, só para "
                  "conferir. Uma boa prensa confirmaria o encaixe sozinha. O que ele viu no Gemba?",
    },
    {
        "key": "p08", "num": 8, "title": "Gaurav's Opportunity",
        "points": [("Repeated motion every cycle", "o mesmo movimento"),
                   ("Uneven force, uneven seating", "uma força diferente"),
                   ("Wrist strain, every shift", "dor no pulso")],
        "example": "Loose grilles: 18 per 1,000 speakers, all found at the rattle test.",
        "example_cue": "Eram dezoito grades soltas",
        "script": "No Gemba, ele viu o mesmo movimento a cada ciclo. Pegar o martelo, bater em volta da "
                  "grade, conferir, largar o martelo. Cada operador usava uma força diferente, então o "
                  "encaixe variava. Algumas grades ficavam soltas e chacoalhavam no teste. E os operadores "
                  "sentiam dor no pulso no meio do turno. Eram dezoito grades soltas por mil caixas. Que "
                  "tecnologia você escolheria?",
    },
    {
        "key": "p09", "num": 9, "title": "Choose Simple Technology",
        "points": [("Match technology to the function", "Escolha pela função"),
                   ("Fewest parts, standard parts", "Use o mínimo de peças"),
                   ("Easy to clean, adjust and fix", "Facilite limpar")],
        "example": "Gaurav's choice: a small air cylinder, a locating nest and one presence sensor.",
        "example_cue": "Gaurav escolheu",
        "script": "Escolha pela função, não porque algo parece avançado. Pense em precisão, tempo de ciclo, "
                  "ambiente e quem vai fazer a manutenção. Use o mínimo de peças, e peças padrão quando "
                  "puder. Facilite limpar, ajustar e consertar. E deixe o estado visível num relance. "
                  "Gaurav escolheu um pequeno cilindro de ar, um berço de posicionamento e um sensor de "
                  "presença. Como deixar isso seguro?",
    },
    {
        "key": "p10", "num": 10, "title": "Design It Safe",
        "points": [("Find pinch points and stored energy", "Procure pontos de prensamento"),
                   ("Guards and two-hand start", "Ponha proteções"),
                   ("Safe stop, safe restart", "Após uma parada")],
        "example": "A two-hand start keeps both hands out of the press zone. Air pressure releases on stop.",
        "example_cue": "A prensa do Gaurav",
        "script": "Procure pontos de prensamento, esmagamento, peças móveis e ar acumulado. Ponha proteções "
                  "e um acionamento que mantenha as mãos longe do perigo. Após uma parada ou falta de ar, "
                  "ele volta a um estado seguro, sem religar sozinho. A prensa do Gaurav usa acionamento "
                  "bimanual, com as duas mãos afastadas. O ar é liberado em qualquer parada. Seus "
                  "dispositivos passariam?",
    },
    {
        "key": "p11", "num": 11, "title": "Gaurav's Press",
        "points": [("Nest locates the speaker", "Um berço posiciona"),
                   ("Sensor confirms the grille is present", "Um sensor confirma"),
                   ("Controlled force, OK or not-OK lamp", "força controlada")],
        "example": "No grille, no press. Wrong position, no press. Seated: green lamp.",
        "example_cue": "Sem grade",
        "script": "Veja o que ele construiu. Um berço posiciona a caixa sempre do mesmo jeito. Um sensor "
                  "confirma que a grade está presente e no lugar. Aí o cilindro prensa com força "
                  "controlada, e uma lâmpada mostra ok ou não ok. Sem grade, sem prensa. Posição errada, "
                  "sem prensa. Bem encaixada, luz verde. O operador carrega e descarrega, e a prensa faz o "
                  "resto. Quanto ficou mais rápido?",
    },
    {
        "key": "p12", "num": 12, "title": "Count the Real Gain",
        "points": [("Cycle time: 28 s down to 22 s", "O tempo de ciclo caiu"),
                   ("Theoretical output: about 35 more an hour", "umas trinta e cinco"),
                   ("Include stops and recovery", "Inclua carga")],
        "example": "Real-world check: two short jams a shift, one minute each. The gain held.",
        "example_cue": "Gaurav mediu",
        "script": "O tempo de ciclo caiu de vinte e oito para vinte e dois segundos. Na teoria, umas trinta "
                  "e cinco caixas a mais por hora. Não confie só na teoria. Uma estação rápida que vive "
                  "parando pode atrasar a linha toda. Inclua carga, descarga, pequenas paradas, travamentos "
                  "e recuperação de falhas. Gaurav mediu a produção real por duas semanas. Houve dois "
                  "travamentos curtos por turno, de cerca de um minuto. O ganho se manteve. Mas valeu o "
                  "dinheiro?",
    },
    {
        "key": "p13", "num": 13, "title": "Cost and Payback",
        "points": [("Total cost of ownership", "Conte o custo total"),
                   ("Net benefit, validated", "Conte só ganhos"),
                   ("Payback = investment ÷ monthly benefit", "O retorno é")],
        "example": "₹1.2 lakh invested ÷ ₹30,000 net benefit a month = 4-month payback.",
        "example_cue": "A prensa do Gaurav custou",
        "script": "Conte o custo total de propriedade. Projeto, peças, instalação, treinamento, ar, peças "
                  "de reposição e manutenção. Conte só ganhos que você pode validar, como menos retrabalho "
                  "e mão de obra liberada. O retorno é o investimento dividido pelo ganho líquido mensal. A "
                  "prensa do Gaurav custou um vírgula dois lakh de rúpias. Economizou trinta mil por mês. "
                  "Retorno em quatro meses. Como mantê-la rodando?",
    },
    {
        "key": "p14", "num": 14, "title": "Validate and Maintain",
        "points": [("Trial all models and shifts", "Teste em vários modelos"),
                   ("Preventive maintenance and spares", "Dê a ela um plano de manutenção"),
                   ("Clear fault codes and recovery", "Escreva códigos de falha")],
        "example": "Loose grilles: 18 → 2 per 1,000. Wrist complaints: none in 60 days.",
        "example_cue": "Grades soltas caíram",
        "script": "Teste em vários modelos e turnos antes de concluir. Confira segurança, qualidade, "
                  "velocidade, confiabilidade e se o operador se recupera fácil. Dê a ela um plano de "
                  "manutenção, peças críticas e checagem de sensores. Escreva códigos de falha claros, para "
                  "o técnico consertar rápido. Grades soltas caíram de dezoito para duas por mil. E nenhuma "
                  "queixa de pulso em sessenta dias. Que erros evitar?",
    },
    {
        "key": "p15", "num": 15, "title": "Mistakes and Your Next Step",
        "points": [("Automating a process you don't understand", "Automatizar um processo"),
                   ("Choosing technology first", "Escolher a tecnologia"),
                   ("Forgetting maintenance and spares", "Esquecer")],
        "example": "Gaurav's press now runs on three lines, copied after checking each one fits.",
        "example_cue": "A prensa do Gaurav já",
        "script": "Cuidado com erros comuns. Automatizar um processo que você não entende. Escolher a "
                  "tecnologia antes de definir o problema. Esquecer manutenção, reposição e recuperação de "
                  "falhas. Prometer ganhos teóricos nunca validados. Ignorar o que os operadores dizem. E "
                  "não atualizar os padrões depois. A prensa do Gaurav já roda em três linhas, copiada só "
                  "após checar cada uma. Que trabalho repetitivo você vai olhar primeiro?",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Simple devices", "icon": "gear", "with": 0},
        {"label": "Less repetition, fewer errors", "icon": "check", "with": 1},
        {"label": "No full robot line", "icon": "scale", "tone": "good", "with": 2}],
        "then": {"type": "stat", "value": 400, "icon": "hand", "label": "mallet taps an hour",
                 "unit": "per operator", "with": "example"}},
    "p02": {"type": "icons", "items": [
        {"label": "Need, not complexity", "icon": "key", "with": 0},
        {"label": "Simplify first", "icon": "shape", "with": 1},
        {"label": "People in the loop", "icon": "person", "with": 2},
        {"label": "Measure, maintain", "icon": "wrench", "tone": "good", "with": 3}]},
    "p03": {"type": "icons", "items": [
        {"label": "Repetitive", "icon": "sequence", "with": 0},
        {"label": "Ergonomic risk", "icon": "warning", "with": 1},
        {"label": "Missed steps", "icon": "cross", "with": 2},
        {"label": "Bottleneck", "icon": "clock", "with": 3}]},
    "p04": {"type": "flow", "items": [
        {"label": "Safety gate first", "icon": "shield", "tone": "good", "with": 0},
        {"label": "Guards, e-stops, risk review", "icon": "lock", "with": 1},
        {"label": "Signed before it runs", "icon": "clipboard", "with": "example"}]},
    "p05": {"type": "ladder", "top": "AUTOMATIC", "bottom": "MANUAL", "items": [
        {"label": "Sensors and simple controls", "icon": "sensor", "with": 2},
        {"label": "Pneumatic assist", "icon": "gear", "with": 1},
        {"label": "Mechanical assist", "icon": "shape", "with": 0},
        {"label": "Manual", "icon": "hand", "with": 3}]},
    "p06": {"type": "steps", "items": [
        {"label": "Observe, measure", "with": 0}, {"label": "Simplify, define", "with": 1},
        {"label": "Concept, risk, prototype", "with": 2}, {"label": "Validate, standardize, copy", "with": 3}]},
    "p07": {"type": "steps", "items": [
        {"label": "Eliminate", "with": 0}, {"label": "Combine", "with": 0},
        {"label": "Rearrange", "with": 0}, {"label": "Simplify", "with": 0},
        {"label": "Then automate", "with": 1}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Re-tap every grille", "sub": "Eliminated", "icon": "cross", "tone": "bad", "with": "example"},
            {"label": "Press confirms seating", "sub": "Built in", "icon": "check", "tone": "good", "with": "example"}]}},
    "p08": {"type": "flow", "items": [
        {"label": "Same motion every cycle", "icon": "hand", "tone": "bad", "with": 0},
        {"label": "Uneven force", "icon": "scale", "tone": "bad", "with": 1},
        {"label": "Wrist strain", "icon": "warning", "tone": "bad", "with": 2}],
        "then": {"type": "stat", "value": 18, "icon": "wave", "label": "loose grilles per 1,000",
                 "unit": "found at the rattle test", "with": "example"}},
    "p09": {"type": "icons", "items": [
        {"label": "Air cylinder", "icon": "gear", "with": "example"},
        {"label": "Locating nest", "icon": "shape", "with": "example"},
        {"label": "Presence sensor", "icon": "sensor", "with": "example"}]},
    "p10": {"type": "icons", "items": [
        {"label": "Pinch points", "icon": "warning", "tone": "bad", "with": 0},
        {"label": "Two-hand start", "icon": "hand", "with": 1},
        {"label": "Air released on stop", "icon": "lock", "tone": "good", "with": 2}]},
    "p11": {"type": "flow", "items": [
        {"label": "Nest locates", "icon": "shape", "with": 0},
        {"label": "Sensor confirms", "icon": "sensor", "with": 1},
        {"label": "Controlled press", "icon": "gear", "with": 2},
        {"label": "Green: seated", "icon": "check", "tone": "good", "with": "example"}]},
    "p12": {"type": "compare", "before": {"label": "Mallet", "value": 28}, "after": {"label": "Press", "value": 22},
            "suffix": " s", "unit": "cycle time per speaker", "note": "About 35 more an hour, in theory", "with": 0},
    "p13": {"type": "bars", "label": "", "note": "Savings so far, ₹ thousand: paid back in month 4", "with": "example", "items": [
        {"label": "Month 1", "value": 30, "with": "example"},
        {"label": "Month 2", "value": 60, "with": "example"},
        {"label": "Month 3", "value": 90, "with": "example"},
        {"label": "Month 4", "value": 120, "tone": "good", "with": "example"}]},
    "p14": {"type": "compare", "before": {"label": "Mallet", "value": 18}, "after": {"label": "Press", "value": 2},
            "unit": "loose grilles per 1,000 speakers", "note": "No wrist complaints in 60 days", "with": "example"},
    "p15": {"type": "icons", "items": [
        {"label": "Automating the unknown", "icon": "cross", "tone": "bad", "with": 0},
        {"label": "Technology first", "icon": "gear", "tone": "bad", "with": 1},
        {"label": "No spares, no PM", "icon": "wrench", "tone": "bad", "with": 2},
        {"label": "Copied to 3 lines", "icon": "check", "tone": "good", "with": "example"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "Before adding any automation to a manual step, what should you do first?",
        "options": ["Buy the fastest machine available",
                    "Simplify it with ECRS, and eliminate waste",
                    "Ask operators to work faster"],
        "correct": 1,
        "explanation": "Simplify first: eliminate, combine, rearrange and simplify. Automated waste is still "
                       "waste, just faster and harder to change.",
        "q_script": "Teste rápido. Antes de automatizar um passo manual, o que fazer primeiro? Pense um "
                    "pouco.",
        "a_script": "Simplifique com ECRS e elimine o desperdício. Desperdício automatizado ainda é "
                    "desperdício, só mais rápido e rígido.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "A new LCA station saves 6 seconds on paper, but jams ten times a shift. What should the "
                    "team do?",
        "options": ["Roll it out: the cycle time is better",
                    "Measure real output with the stops, and fix reliability first",
                    "Remove the sensor so it jams less"],
        "correct": 1,
        "explanation": "Theoretical cycle time isn't real capacity. Include jams and recovery, fix reliability, "
                       "and only then roll it out. Removing a sensor would weaken quality control.",
        "q_script": "Mais uma, agora um cenário. Uma estação nova economiza seis segundos no papel. Mas trava "
                    "dez vezes por turno. O que a equipe deve fazer? Pense um pouco.",
        "a_script": "Meça a produção real, com as paradas, e corrija a confiabilidade primeiro. Teoria não é "
                    "capacidade, e tirar o sensor só pioraria a qualidade.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
