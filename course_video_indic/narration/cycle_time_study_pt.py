"""cycle_time_study in Portuguese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Portuguese neural female voice (pt-BR-FranciscaNeural).

  bash tools/build_hindi.sh cycle_time_study_pt --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "ct_pt"
NAME = "cycle_time_study_pt"
LANG = "pt"
VOICE = "pt-BR-FranciscaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Portuguese script for the voice. Longest first.
SPOKEN = {
    "Cycle Time Study": "sáicou táim stâdi",
    "Design Thinking": "dizáin tínkin",
    "Gemba": "Guêmba",
    "TAKT": "táct",
    "ECRS": "é cê érre ésse",
    "UPH": "u pê agá",
    "FPY": "éfe pê ípsilon",
    "SOP": "ésse ó pê",
    "ESD": "é ésse dê",
    "A": "á",
    "C": "cê",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "O relatório dizia que toda estação era mais rápida que vinte e quatro segundos. Mesmo "
    "assim, a linha de monitores perdia a meta por hora, turno após turno. Então, os números "
    "de quem estavam errados? Já viu isso? Nesta aula, você vai aprender o Cycle Time Study. "
    "Vai ver como cronometrar uma estação direito, achar o gargalo real e corrigi-lo sem "
    "apressar as pessoas. Vamos seguir Imran, engenheiro de processo numa linha de montagem "
    "de monitores."
)
OUTRO_SCRIPT = (
    "Então, três coisas para lembrar. Defina o limite primeiro, ou seus números não se "
    "comparam. Olhe a variação, não só a média. E corrija o método no gargalo, nunca pulando "
    "checagens de qualidade. Sua ação desta semana: cronometre dez ciclos numa estação e "
    "compare o mais longo com o TAKT. Ótimo trabalho nesta aula. A seguir, você vai aprender "
    "Design Thinking."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Cycle Time Is",
        "points": [("Time between completed units", "o tempo entre"),
                   ("At a defined boundary", "num limite que você define"),
                   ("Under stated conditions", "nas condições que você declara")],
        "example": "The report said station C took 21 seconds. Imran's stopwatch said 28.",
        "example_cue": "O relatório dizia",
        "script": "Vamos começar com uma definição clara. Tempo de ciclo é o tempo entre uma unidade pronta "
                  "e a próxima. É medido num limite que você define, nas condições que você declara. Parece "
                  "simples, né? Veja por que não é. O relatório dizia que a estação de teste de tela levava "
                  "vinte e um segundos. Imran ficou lá com um cronômetro e mediu vinte e oito. Os dois "
                  "números eram honestos. Como os dois podem ser verdade?",
    },
    {
        "key": "p02", "num": 2, "title": "Boundaries Matter",
        "points": [("Manual time: hands-on work", "Tempo manual é"),
                   ("Machine time: test, dispense, cure", "Tempo de máquina é"),
                   ("Station cycle: the real repeat interval", "O ciclo da estação"),
                   ("Same boundary, or no comparison", "Se duas equipes")],
        "example": "21 seconds came from old standard times. 28 seconds was the real unit-to-unit interval.",
        "example_cue": "O relatório usou",
        "script": "Porque mediram coisas diferentes. Tempo manual é o trabalho com as mãos, como fixar e "
                  "conectar. Tempo de máquina é automático, como um teste ou uma cura. O ciclo da estação é "
                  "o intervalo real de repetição, com qualquer sobreposição. Não dá para só somar. O "
                  "relatório usou tempos padrão antigos, sem retrabalho nem espera. Imran cronometrou de um "
                  "monitor pronto ao próximo. Se duas equipes usam limites diferentes, os números não se "
                  "comparam. Então, qual número importa ao seu cliente?",
    },
    {
        "key": "p03", "num": 3, "title": "Cycle Time vs TAKT, Lead Time, UPH",
        "points": [("Cycle time: how often you finish one", "O tempo de ciclo pergunta"),
                   ("TAKT: the pace demand needs", "O TAKT pergunta"),
                   ("Lead time: order to finish, with waiting", "Lead time é"),
                   ("UPH: good units per hour", "O UPH conta")],
        "example": "Imran's line: TAKT 24 seconds, so it needs 150 monitors an hour.",
        "example_cue": "Na linha do Imran",
        "script": "Quatro medidas parecem iguais, mas respondem a perguntas diferentes. O tempo de ciclo "
                  "pergunta: com que frequência você termina uma? O TAKT pergunta: que ritmo a demanda "
                  "exige? Lead time é a jornada toda, do pedido ao fim, com as esperas. Pode levar dias, "
                  "mesmo com ciclo de segundos. O UPH conta unidades boas por hora. Na linha do Imran, o "
                  "TAKT é vinte e quatro segundos. São cento e cinquenta monitores por hora. Qual destes "
                  "você acompanha?",
    },
    {
        "key": "p04", "num": 4, "title": "Comparing With TAKT",
        "points": [("Above TAKT: a capacity shortfall", "Se o tempo de ciclo está acima"),
                   ("Equal to TAKT: no headroom", "Se é igual"),
                   ("Below TAKT: headroom, don't overproduce", "Se está abaixo")],
        "example": "Station C at 28 seconds sits 4 seconds above a 24-second TAKT.",
        "example_cue": "A estação de teste de tela do Imran",
        "script": "Agora compare seu ciclo com o TAKT. Se o tempo de ciclo está acima do TAKT, a estação "
                  "não acompanha. Falta capacidade. Se é igual, não sobra espaço para nenhum imprevisto ou "
                  "parada. Se está abaixo, você tem folga. Mas não use para superproduzir. A estação de "
                  "teste de tela do Imran estava em vinte e oito segundos. Quatro segundos acima do TAKT, "
                  "em cada ciclo. Então, como fazer um estudo confiável?",
    },
    {
        "key": "p05", "num": 5, "title": "Preparing the Study",
        "points": [("A clear purpose and station", "Escolha a estação"),
                   ("Record the conditions", "Anote as condições"),
                   ("Normal cycles only, delays logged", "Separe partida"),
                   ("Explain it to the operator", "E diga ao operador")],
        "example": "Imran's goal: measure station C's repeat interval to check capacity against TAKT.",
        "example_cue": "A meta do Imran era",
        "script": "Um bom estudo começa com um propósito. Escolha a estação, talvez um possível gargalo, ou "
                  "uma que varia muito. Anote as condições. Ou seja, o modelo, o operador, o turno e as "
                  "ferramentas. Separe partida, setup e retrabalho dos ciclos normais. E diga ao operador "
                  "por que você está lá. Você estuda o processo, não julga a pessoa. A meta do Imran era "
                  "uma frase. Checar a estação C contra o TAKT. Pronto para dividir o trabalho?",
    },
    {
        "key": "p06", "num": 6, "title": "Breaking Down the Elements",
        "points": [("Split work into visible elements", "Divida o trabalho"),
                   ("Clear start and finish for each", "Cada elemento precisa"),
                   ("Waiting recorded separately", "Registre a espera separada"),
                   ("Never cut quality or safety checks", "Nunca remova")],
        "example": "Station C: load 4 s, scan label 3 s, display test 13 s, serial label 4 s, unload 3 s, "
                   "waiting 1 s.",
        "example_cue": "Imran dividiu a estação C",
        "script": "Divida o trabalho em pequenos elementos que dá para ver. Cada elemento precisa de início "
                  "e fim claros, para nada ser contado duas vezes. Registre a espera separada do tempo de "
                  "toque. Depois classifique cada passo: agrega valor, necessário ou puro desperdício. "
                  "Nunca remova uma checagem obrigatória de qualidade ou segurança. Imran dividiu a estação "
                  "C em seis partes. Carregar, ler a etiqueta, teste de tela, etiqueta de série, "
                  "descarregar e um pouco de espera. Onde você olharia primeiro?",
    },
    {
        "key": "p07", "num": 7, "title": "The Stopwatch Sheet",
        "points": [("Time repeated cycles, not one", "Cronometre muitos ciclos"),
                   ("Average: 28 s. Range: 26 to 32 s", "A média foi"),
                   ("Log every abnormal cycle", "Registre todo ciclo anormal")],
        "example": "The longest cycle: 32 seconds, when the label scan failed twice.",
        "example_cue": "O ciclo mais longo",
        "script": "Nunca confie num único ciclo bonito. Cronometre muitos ciclos seguidos. Imran "
                  "cronometrou dez. A média foi vinte e oito segundos. Mas a variação ia de vinte e seis "
                  "até trinta e dois. Registre todo ciclo anormal, com o motivo, não só o número. O ciclo "
                  "mais longo veio quando a leitura da etiqueta falhou duas vezes. Só a média teria "
                  "escondido isso. O que seu ciclo mais longo esconde?",
    },
    {
        "key": "p08", "num": 8, "title": "Calculating Capacity",
        "points": [("Hourly output = 3,600 ÷ cycle time", "A produção por hora é"),
                   ("Station C: about 129 an hour", "Com vinte e oito segundos"),
                   ("Stations needed = work content ÷ TAKT", "Para saber quantas")],
        "example": "Demand needs 150 an hour. Station C makes about 129. That's the gap.",
        "example_cue": "A demanda pede",
        "script": "Agora transforme tempo em capacidade. A produção por hora é os segundos de uma hora "
                  "divididos pelo tempo de ciclo. Com vinte e oito segundos, a estação C faz uns cento e "
                  "vinte e nove monitores por hora. A demanda pede cento e cinquenta. Essa é a lacuna, em "
                  "números claros. Para saber quantas estações precisa, divida o conteúdo total de trabalho "
                  "pelo TAKT e arredonde para cima. Declare cada premissa. Seu plano usa tempo líquido, "
                  "descontadas as pausas?",
    },
    {
        "key": "p09", "num": 9, "title": "Variation Matters",
        "points": [("Averages hide long cycles", "As médias escondem"),
                   ("Plot cycles in time order", "plote seus ciclos"),
                   ("Never delete long cycles to look good", "Nunca apague"),
                   ("Report spread and % over TAKT", "Informe o tempo típico")],
        "example": "Station C: 3 of 10 cycles ran 30 seconds or more.",
        "example_cue": "Na estação C",
        "script": "Cuidado com uma armadilha. Duas estações podem ter a mesma média e se comportar bem "
                  "diferente. As médias escondem os ciclos longos que formam filas. Então, plote seus "
                  "ciclos em ordem de tempo. Separe por modelo e turno antes de juntar. Nunca apague ciclos "
                  "longos só para melhorar a média. Investigue-os. Informe o tempo típico, a variação e "
                  "quantas vezes passa do TAKT. Na estação C, três ciclos em dez levaram trinta segundos ou "
                  "mais. Já viu isso?",
    },
    {
        "key": "p10", "num": 10, "title": "Finding the Bottleneck",
        "points": [("The slowest station sets the pace", "A estação mais lenta"),
                   ("Look for queues before, idle after", "Procure uma fila"),
                   ("Fix the constraint first", "Corrija a restrição primeiro")],
        "example": "Stations A 19 s, B 22 s, C 28 s, D 21 s. Station C caps the line.",
        "example_cue": "Imran cronometrou as quatro",
        "script": "Então, qual estação limita de fato sua linha? A estação mais lenta costuma ditar o "
                  "ritmo. Procure uma fila crescendo antes dela, e pessoas esperando depois. Imran "
                  "cronometrou as quatro estações. Suporte e tampa, encaixe da placa, teste de tela e "
                  "embalagem. Só o teste de tela ficou acima do TAKT. Corrija a restrição primeiro. "
                  "Acelerar outra estação só acumula mais estoque em processo. Então, por que a estação C "
                  "era lenta?",
    },
    {
        "key": "p11", "num": 11, "title": "Why Is It Slow?",
        "points": [("Go and see: the real station", "Imran foi ao Gemba"),
                   ("Method, design, machine or waiting?", "Uma estação lenta pode ser"),
                   ("Check retries, alarms and timestamps", "Ele checou")],
        "example": "Label scan retries, and a serial label applied at the test station itself.",
        "example_cue": "Achou duas coisas",
        "script": "Imran foi ao Gemba e observou a estação real. Uma estação lenta pode ser problema de "
                  "método, de projeto, uma máquina lenta, ou só espera. Cada um pede uma correção "
                  "diferente. Ele checou releituras, códigos de alarme e horários dos testes. Achou duas "
                  "coisas. As etiquetas ficavam tortas, então o leitor falhava muito. E o operador ainda "
                  "colava a etiqueta de série ali mesmo, dentro do ciclo. O que você tentaria?",
    },
    {
        "key": "p12", "num": 12, "title": "Improve the Method",
        "points": [("Eliminate, Combine, Rearrange, Simplify", "Pense em ECRS"),
                   ("Simple, low-cost fixes first", "Depois veja"),
                   ("Never skip tests to save time", "Mas nunca corte um ciclo")],
        "example": "A label guide straightens every label. The scanner reads first time.",
        "example_cue": "Imran colocou",
        "script": "Corrija o método antes de pedir que alguém vá mais rápido. Pense em ECRS. Eliminar, "
                  "combinar, reorganizar e simplificar. Depois veja soluções simples e baratas, como guias, "
                  "alimentadores e checagem de código de barras. Mas nunca corte um ciclo pulando um teste, "
                  "um torque ou o controle ESD. Isso não é melhoria. Imran colocou um pequeno guia de "
                  "etiqueta. Agora toda etiqueta fica reta, e o leitor lê de primeira. E a etiqueta de "
                  "série?",
    },
    {
        "key": "p13", "num": 13, "title": "Rebalancing the Line",
        "points": [("Move work to stations with spare time", "Passe trabalho para"),
                   ("Keep sequence, skills and checks", "Cheque a sequência"),
                   ("No new walking or ergonomic risk", "E garanta que")],
        "example": "Serial label moved to station A: A 23 s, C 23 s. Every station now sits below TAKT.",
        "example_cue": "Imran passou a etiqueta de série",
        "script": "Agora, rebalanceie a linha. Passe trabalho para estações com tempo sobrando, mas só se "
                  "for seguro. Cheque a sequência, as ferramentas, as habilidades e as checagens na nova "
                  "estação. E garanta que não aumenta caminhada, esforço ou risco de defeito. Imran passou "
                  "a etiqueta de série para a estação A. A estação A foi para vinte e três segundos. A "
                  "estação C caiu para vinte e três. Toda estação agora está abaixo do TAKT. É o fim da "
                  "história?",
    },
    {
        "key": "p14", "num": 14, "title": "Prove It, Then Standardize",
        "points": [("Trial across shifts and models", "Teste em vários turnos"),
                   ("Compare spread, FPY and output", "Compare a variação"),
                   ("Update standard work and train", "atualize o trabalho padrão"),
                   ("Escalate drift fast", "Defina um gatilho")],
        "example": "Trigger: 3 cycles in a row over TAKT means the team leader checks the station.",
        "example_cue": "O gatilho do Imran",
        "script": "Ainda não. Uma manhã rápida não prova nada. Teste em vários turnos e modelos. Compare a "
                  "variação, o rendimento de primeira passada e a produção, não só a média. Se a qualidade "
                  "se mantém, atualize o trabalho padrão e treine todos os turnos. Defina um gatilho, para "
                  "pegar desvios rápido. O gatilho do Imran era simples. Três ciclos seguidos acima do "
                  "TAKT, e o líder checa a estação. Quem checaria a sua?",
    },
    {
        "key": "p15", "num": 15, "title": "Your 30-Day Plan",
        "points": [("Week 1: define and baseline", "Na semana um"),
                   ("Week 2: find the bottleneck", "Na semana dois"),
                   ("Week 3: trial one countermeasure", "Na semana três"),
                   ("Week 4: verify, standardize, train", "Na semana quatro")],
        "example": "Imran's line now meets 150 monitors an hour, with first pass yield unchanged.",
        "example_cue": "A linha do Imran agora",
        "script": "Agora é a sua vez. Aqui vai um plano simples de trinta dias. Na semana um, defina o "
                  "limite de uma estação e cronometre pelo menos dez ciclos. Na semana dois, ache o gargalo "
                  "e suas causas. Na semana três, teste uma contramedida. Na semana quatro, verifique, "
                  "atualize o SOP e treine. A linha do Imran agora faz suas cento e cinquenta por hora, e o "
                  "rendimento de primeira passada não mudou. Qual estação você vai cronometrar primeiro?",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Unit to unit", "icon": "sequence", "with": 0},
        {"label": "Defined boundary", "icon": "pin", "with": 1},
        {"label": "Stated conditions", "icon": "clipboard", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "21 s", "sub": "The report", "icon": "clipboard", "with": "example"},
            {"label": "28 s", "sub": "Imran's stopwatch", "icon": "clock", "with": "example"}]}},
    "p02": {"type": "icons", "items": [
        {"label": "Manual", "sub": "Hands-on work", "icon": "hand", "with": 0},
        {"label": "Machine", "sub": "Test, dispense, cure", "icon": "gear", "with": 1},
        {"label": "Station cycle", "sub": "Real repeat interval", "icon": "clock", "tone": "good", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Old standard times", "sub": "21 seconds", "icon": "clipboard", "with": "example"},
            {"label": "Unit to unit", "sub": "28 seconds", "icon": "sequence", "tone": "good", "with": "example"}]}},
    "p03": {"type": "icons", "items": [
        {"label": "Cycle time", "sub": "How often you finish", "icon": "clock", "with": 0},
        {"label": "TAKT", "sub": "Pace demand needs", "icon": "wave", "with": 1},
        {"label": "Lead time", "sub": "Order to finish", "icon": "calendar", "with": 2},
        {"label": "UPH", "sub": "Good units per hour", "icon": "count", "with": 3}],
        "then": {"type": "stat", "value": 150, "icon": "count", "label": "monitors an hour needed",
                 "unit": "TAKT 24 seconds", "with": "example"}},
    "p04": {"type": "ladder", "top": "SHORTFALL", "bottom": "HEADROOM", "items": [
        {"label": "Above TAKT", "icon": "warning", "tone": "bad", "with": 0},
        {"label": "Equal to TAKT", "icon": "scale", "with": 1},
        {"label": "Below TAKT", "icon": "check", "tone": "good", "with": 2}],
        "then": {"type": "bars", "label": "TAKT", "value": 24, "suffix": " s", "with": "example", "items": [
            {"label": "Station C", "value": 28, "tone": "bad", "with": "example"}]}},
    "p05": {"type": "flow", "items": [
        {"label": "Purpose and station", "icon": "pin", "with": 0},
        {"label": "Conditions", "icon": "clipboard", "with": 1},
        {"label": "Normal cycles only", "icon": "clock", "with": 2},
        {"label": "Explain to operator", "icon": "person", "tone": "good", "with": 3}]},
    "p06": {"type": "bars", "label": "", "note": "Station C elements: 28 s in total", "with": "example", "items": [
        {"label": "Load", "value": 4, "with": "example"},
        {"label": "Scan", "value": 3, "with": "example"},
        {"label": "Test", "value": 13, "with": "example"},
        {"label": "Serial label", "value": 4, "with": "example"},
        {"label": "Unload", "value": 3, "with": "example"},
        {"label": "Wait", "value": 1, "tone": "bad", "with": "example"}]},
    "p07": {"type": "bars", "label": "", "note": "Ten cycles timed at station C (seconds)", "items": [
        {"label": "Fastest", "value": 26, "tone": "good", "with": 1},
        {"label": "Average", "value": 28, "with": 1},
        {"label": "Slowest", "value": 32, "tone": "bad", "with": "example"}]},
    "p08": {"type": "compare", "before": {"label": "Station C", "value": 129}, "after": {"label": "Demand", "value": 150},
            "unit": "monitors an hour", "note": "3,600 ÷ 28 ≈ 129", "with": 1},
    "p09": {"type": "icons", "items": [
        {"label": "Averages hide", "icon": "search", "tone": "bad", "with": 0},
        {"label": "Time order", "icon": "chartUp", "with": 1},
        {"label": "Keep long cycles", "icon": "lock", "with": 2},
        {"label": "Spread, % over TAKT", "icon": "scale", "with": 3}],
        "then": {"type": "stat", "value": 3, "suffix": " / 10", "icon": "clock", "label": "cycles at 30 seconds or more",
                 "unit": "station C", "with": "example"}},
    "p10": {"type": "bars", "label": "TAKT", "value": 24, "suffix": " s", "with": "example", "items": [
        {"label": "A", "value": 19, "with": "example"},
        {"label": "B", "value": 22, "with": "example"},
        {"label": "C", "value": 28, "tone": "bad", "with": "example"},
        {"label": "D", "value": 21, "with": "example"}]},
    "p11": {"type": "icons", "items": [
        {"label": "Method", "icon": "clipboard", "with": 1},
        {"label": "Design", "icon": "shape", "with": 1},
        {"label": "Machine", "icon": "gear", "with": 1},
        {"label": "Waiting", "icon": "clock", "with": 1}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Labels at an angle", "icon": "label", "tone": "bad", "with": "example"},
            {"label": "Scan retries", "icon": "barcode", "tone": "bad", "with": "example"},
            {"label": "Serial label inside the cycle", "icon": "sticker", "tone": "bad", "with": "example"}]}},
    "p12": {"type": "steps", "items": [
        {"label": "Eliminate", "with": 0}, {"label": "Combine", "with": 0},
        {"label": "Rearrange", "with": 0}, {"label": "Simplify", "with": 0}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Before", "sub": "Labels at an angle, scan retries", "icon": "barcode", "tone": "bad", "with": "example"},
            {"label": "Label guide", "sub": "Reads first time", "icon": "check", "tone": "good", "with": "example"}]}},
    "p13": {"type": "bars", "label": "TAKT", "value": 24, "suffix": " s", "with": "example", "items": [
        {"label": "A", "value": 23, "with": "example"},
        {"label": "B", "value": 22, "with": "example"},
        {"label": "C", "value": 23, "tone": "good", "with": "example"},
        {"label": "D", "value": 21, "with": "example"}]},
    "p14": {"type": "flow", "items": [
        {"label": "Trial: shifts, models", "icon": "calendar", "with": 0},
        {"label": "Spread, FPY, output", "icon": "chartUp", "with": 1},
        {"label": "Standard work, training", "icon": "clipboard", "with": 2},
        {"label": "Trigger: 3 over TAKT", "icon": "warning", "tone": "good", "with": "example"}]},
    "p15": {"type": "timeline", "items": [
        {"label": "Define and baseline", "sub": "Week 1", "icon": "clock", "with": 0},
        {"label": "Bottleneck", "sub": "Week 2", "icon": "search", "with": 1},
        {"label": "Trial", "sub": "Week 3", "icon": "wrench", "with": 2},
        {"label": "Standardize", "sub": "Week 4", "icon": "check", "tone": "good", "with": 3}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "A station's cycle time is 30 seconds. What is its theoretical output per hour?",
        "options": ["90 units", "120 units", "180 units"],
        "correct": 1,
        "explanation": "Hourly output = 3,600 ÷ cycle time = 3,600 ÷ 30 = 120 units an hour, before any losses.",
        "q_script": "Teste rápido. O tempo de ciclo de uma estação é trinta segundos. Qual é a produção "
                    "teórica por hora? Pense um pouco.",
        "a_script": "São cento e vinte. Divida os segundos de uma hora pelo tempo de ciclo, e lembre, isso é "
                    "antes de qualquer perda.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "After a change, a station's cycle time drops from 28 to 22 seconds, but first pass yield "
                    "falls. What now?",
        "options": ["Standardize it: the station is faster",
                    "Hold the change and find why quality dropped",
                    "Add a final inspector to catch the defects"],
        "correct": 1,
        "explanation": "A faster cycle that makes more defects isn't an improvement. Hold the change, find why "
                       "yield fell, and only standardize once quality holds.",
        "q_script": "Mais uma, agora um cenário. Depois de uma mudança, a estação fica seis segundos mais "
                    "rápida. Mas o rendimento de primeira passada cai. O que a equipe deve fazer? Pense um "
                    "pouco.",
        "a_script": "Segure a mudança e descubra por que a qualidade caiu. Um ciclo mais rápido que gera mais "
                    "defeitos não é melhoria nenhuma.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
