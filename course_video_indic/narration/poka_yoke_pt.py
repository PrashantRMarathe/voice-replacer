"""poka_yoke in Portuguese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Portuguese neural female voice (pt-BR-FranciscaNeural).

  bash tools/build_hindi.sh poka_yoke_pt --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "pk_pt"
NAME = "poka_yoke_pt"
LANG = "pt"
VOICE = "pt-BR-FranciscaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Portuguese script for the voice. Longest first.
SPOKEN = {
    "Shigeo Shingo": "Shiguêo Shíngo",
    "Poka Yokes": "Pôca Iôque",
    "Poka Yoke": "Pôca Iôque",
    "Pareto": "Paréto",
    "QRQC": "quê érre quê cê",
    "FMEA": "éfe ême é á",
    "NVR": "êne vê érre",
    "MES": "ême é ésse",
    "SOP": "ésse ó pê",
    "PPM": "pê pê ême",
    "SMT": "ésse ême tê",
    "BOM": "bê ó ême",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Dezoito gravadores de vídeo saíram sem um parafuso. A operadora era habilidosa e "
    "cuidadosa. Mas era humana. Já viu isso? Nesta aula, você vai aprender Poka Yoke, ou à "
    "prova de erros. Vai ver como projetar um processo em que a ação errada é impossível, ou "
    "detectada na hora. Vamos seguir a Divya, engenheira de processos numa linha de montagem "
    "de NVR, tirando da qualidade a dependência da memória."
)
OUTRO_SCRIPT = (
    "Então, três pontos para lembrar. Erros são previsíveis, então elimine-os no projeto. "
    "Prefira prevenir a detectar, e detectar a só avisar. E desafie cada dispositivo com "
    "amostras ruins, para saber que ainda funciona. Sua ação desta semana: ache na sua linha "
    "uma verificação que depende de memória e esboce um Poka Yoke para ela. Parabéns por "
    "concluir esta aula. A seguir, você vai aprender QRQC, controle de qualidade de resposta "
    "rápida."
)

# Each page: title, 2-5 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Poka Yoke Is",
        "points": [("Japanese for mistake-proofing", "Poka Yoke, em japonês"),
                   ("Don't rely on memory", "Não dependa de alguém"),
                   ("Wrong action impossible, or seen instantly", "Projete o processo")],
        "example": "Divya replaced a 'check orientation' sticker with a keyed connector. A sticker warns. A "
                   "key prevents.",
        "example_cue": "A linha da Divya tinha um adesivo",
        "script": "Esta é a ideia central. Poka Yoke, em japonês, quer dizer à prova de erros. Não dependa "
                  "de alguém lembrar de fazer o certo. Projete o processo para que a ação errada não "
                  "aconteça, ou apareça na hora. A linha da Divya tinha um adesivo: confira a orientação do "
                  "conector. Ela trocou por um conector polarizado, que só encaixa de um jeito. O adesivo "
                  "avisa. O encaixe impede. Mas de onde veio essa ideia?",
    },
    {
        "key": "p02", "num": 2, "title": "Error vs Defect",
        "points": [("From the Toyota Production System", "O Poka Yoke nasceu"),
                   ("Error: the wrong action", "O erro é a ação errada"),
                   ("Defect: the bad product that follows", "O defeito é o produto ruim"),
                   ("Stop the error before it's a defect", "Você bloqueia o erro")],
        "example": "End-of-line inspection finds problems after the labor and parts are spent.",
        "example_cue": "A inspeção no fim da linha",
        "script": "O Poka Yoke nasceu no Sistema Toyota de Produção, com o engenheiro Shigeo Shingo. A "
                  "grande sacada dele foi simples. Erro e defeito são coisas diferentes. O erro é a ação "
                  "errada, como inverter um conector. O defeito é o produto ruim que vem depois. Você "
                  "bloqueia o erro antes que ele vire defeito. A inspeção no fim da linha acha problemas "
                  "depois que você já gastou mão de obra e peças. Por que esperar tanto?",
    },
    {
        "key": "p03", "num": 3, "title": "The Control Hierarchy",
        "points": [("1 Eliminate: asymmetric locating pins", "O melhor, eliminar"),
                   ("2 Prevent: barcode interlock", "Depois, impedir"),
                   ("3 Detect and stop: missing-screw sensor", "Em seguida, detectar e parar"),
                   ("4 Warn: an alarm", "Mais fraco, um alarme"),
                   ("5 Inspect later — weakest", "O mais fraco, inspecionar depois")],
        "example": "Choose controls by how reliably they stop errors — not by how easy they are to install.",
        "example_cue": "Escolha o controle que barra",
        "script": "Nem todo controle é igual. Veja a ordem de força. O melhor, eliminar a chance de erro, "
                  "com pinos guia assimétricos. Depois, impedir a ação errada, como um intertravamento por "
                  "código de barras. Em seguida, detectar e parar, como um sensor que pega parafuso "
                  "faltando. Mais fraco, um alarme de aviso. O mais fraco, inspecionar depois. Escolha o "
                  "controle que barra erros com confiança, não o mais fácil de instalar. Qual o nível das "
                  "suas verificações hoje?",
    },
    {
        "key": "p04", "num": 4, "title": "Engineering Rules",
        "points": [("A positive pass signal, not 'no alarm'", "Primeiro, busque"),
                   ("Fail safe on power or sensor loss", "Segundo, o controle deve falhar em modo seguro"),
                   ("Bypass: rare, logged, time-limited", "Terceiro, todo bypass"),
                   ("Test it with wrong conditions", "Quarto, nunca diga")],
        "example": "Divya pulled the sensor cable during a trial. The fixture stayed locked.",
        "example_cue": "a Divya puxou o cabo do sensor",
        "script": "Siga quatro regras de engenharia. Primeiro, busque um sinal positivo de aprovação, não "
                  "só a falta de alarme. Segundo, o controle deve falhar em modo seguro. Se faltar energia "
                  "ou sensor, ele para. Terceiro, todo bypass deve ser raro, registrado e com tempo "
                  "limitado. Quarto, nunca diga que funciona antes de testar com condições erradas. Num "
                  "teste, a Divya puxou o cabo do sensor. O gabarito continuou travado. E que tipos de Poka "
                  "Yoke existem?",
    },
    {
        "key": "p05", "num": 5, "title": "Three Methods",
        "points": [("Contact: shape, size, position", "O método de contato"),
                   ("Fixed value: the right count", "O método de valor fixo"),
                   ("Motion step: the right sequence", "O método de etapas")],
        "example": "Orientation problem → contact. Missing part → fixed value. Scan, program, test, label in "
                   "order → motion step.",
        "example_cue": "Problema de orientação",
        "script": "Há três métodos clássicos. O método de contato usa forma, tamanho ou posição para "
                  "separar certo de errado. Um berço assimétrico é um deles. O método de valor fixo confere "
                  "a quantidade, como um contador que exige todos os seis parafusos. O método de etapas "
                  "confere a sequência. Ler, gravar, testar e etiquetar, nessa ordem. Cada um pode prevenir "
                  "ou detectar. Problema de orientação? Use contato. Peça faltando? Use valor fixo.",
    },
    {
        "key": "p06", "num": 6, "title": "Human Error Is Predictable",
        "points": [("Human errors are predictable", "Erros humanos são previsíveis"),
                   ("Skip, wrong part, reversed, out of order", "As pessoas pulam etapas"),
                   ("Ask what made it possible, not who", "Então pergunte o que tornou")],
        "example": "Wrong firmware → similar recipe names → model chosen by hand → MES scan not linked to "
                   "the programmer.",
        "example_cue": "A Divya rastreou o firmware errado",
        "script": "Erros humanos são previsíveis, então trate-os como riscos do sistema. As pessoas pulam "
                  "etapas, pegam a peça errada, invertem coisas ou saem da sequência. Digitam ajuste errado "
                  "ou trocam etiquetas. Então pergunte o que tornou o erro possível, não quem errou. A "
                  "Divya rastreou o firmware errado até receitas com nomes parecidos. O modelo era "
                  "escolhido à mão. A leitura do MES não estava ligada ao gravador. Já vê a solução?",
    },
    {
        "key": "p07", "num": 7, "title": "An 8-Step Design Method",
        "points": [("Define, observe, measure, find the cause", "Defina o defeito"),
                   ("Choose the simplest robust idea", "Escolha a ideia mais simples"),
                   ("Prototype and challenge with bad parts", "Monte um protótipo"),
                   ("Update the SOP, train, monitor", "Depois, atualize o SOP")],
        "example": "Agree success before installing: wrong parts rejected, good parts pass, pace still "
                   "holds.",
        "example_cue": "Antes de instalar qualquer coisa",
        "script": "Use uma equipe multifuncional e trabalhe em oito passos. Defina o defeito. Observe a "
                  "operação real e ache onde o erro acontece. Meça a linha de base e ache a causa. Escolha "
                  "a ideia mais simples e robusta. Monte um protótipo e desafie-o com peças boas e ruins. "
                  "Depois, atualize o SOP, treine e siga monitorando. Antes de instalar qualquer coisa, "
                  "combine como é o sucesso. Peça errada rejeitada, peça boa aprovada e seu ritmo mantido.",
    },
    {
        "key": "p08", "num": 8, "title": "Assembly Applications",
        "points": [("Torque signal linked to the work order", "Ela ligou o sinal de torque da parafusadeira"),
                   ("Fixture releases only when every screw is good", "O gabarito só libera"),
                   ("Keyed connectors, gasket sensor", "Ela também instalou conectores polarizados")],
        "example": "Missing screws: 18 in 10,000 → 1 in 10,000, about 94% fewer.",
        "example_cue": "Parafusos faltando caíram",
        "script": "Agora, a linha de montagem da Divya. Os parafusos faltando eram o maior problema. Ela "
                  "ligou o sinal de torque da parafusadeira à ordem de produção. O gabarito só libera "
                  "quando todo parafuso tem resultado bom. Uma bandeja magnética não provava isso. "
                  "Parafusos faltando caíram de dezoito em dez mil para um. Cerca de noventa e quatro por "
                  "cento a menos. Ela também instalou conectores polarizados, e um sensor de junta antes de "
                  "fechar. E as placas lá dentro?",
    },
    {
        "key": "p09", "num": 9, "title": "SMT and Test Applications",
        "points": [("Every feeder reel scanned against the BOM", "Então leia cada rolo"),
                   ("Program version checked before start", "Confira a versão do programa"),
                   ("Serial bound to model, firmware, pass record", "No teste, vincule cada"),
                   ("Network drop must never 'pass'", "E garanta que uma queda de rede")],
        "example": "Divya's tester can't print a label without a pass record for that serial.",
        "example_cue": "O testador da Divya não imprime",
        "script": "Na linha de placas, um ajuste errado gera milhares de defeitos em pouco tempo. Então "
                  "leia cada rolo do alimentador contra a lista de materiais. Confira a versão do programa "
                  "antes de iniciar a máquina. No teste, vincule cada número de série ao modelo, firmware e "
                  "registro de aprovação. O testador da Divya não imprime etiqueta sem esse registro. E "
                  "garanta que uma queda de rede nunca gere uma falsa aprovação. Você já testou o seu "
                  "assim?",
    },
    {
        "key": "p10", "num": 10, "title": "Packing and Dispatch",
        "points": [("Serial scan + carton label match", "Então leia o número de série"),
                   ("Accessories counted before closing", "conte os acessórios"),
                   ("Weight checks have blind spots", "A pesagem ajuda"),
                   ("Barcodes can be defeated", "código de barras não é")],
        "example": "A wrong adapter weighed the same as the right one — a shaped kit tray caught it.",
        "example_cue": "A Divya achou um adaptador errado",
        "script": "Um produto perfeito ainda pode virar reclamação na embalagem. Então leia o número de "
                  "série, confira a etiqueta da caixa e conte os acessórios antes de fechar. A pesagem "
                  "ajuda, mas tem pontos cegos. A Divya achou um adaptador errado com o mesmo peso do "
                  "certo. Uma bandeja de kit no formato das peças pegou o erro. E lembre, código de barras "
                  "não é à prova de erros por si só. Etiquetas duplicadas e liberações manuais podem "
                  "burlá-lo. Então toda solução precisa ser cara?",
    },
    {
        "key": "p11", "num": 11, "title": "Low-Cost & Safe",
        "points": [("Simple: pins, guides, switches, trays", "Pinos, guias, chaves fim de curso"),
                   ("Never create a pinch point", "Um dispositivo nunca pode"),
                   ("Quality sensors aren't safety systems", "um sensor comum de qualidade"),
                   ("Plan cleaning and calibration", "Planeje também limpeza")],
        "example": "Divya's best device cost ₹1,200: two pins that stop the rear panel going on upside down.",
        "example_cue": "O melhor dispositivo da Divya custou",
        "script": "De jeito nenhum. Muitos dos melhores Poka Yokes são simples. Pinos, guias, chaves fim de "
                  "curso, bandejas de contagem e calibradores passa, não passa. O melhor dispositivo da "
                  "Divya custou mil e duzentas rúpias. Dois pinos que impedem o painel traseiro de entrar "
                  "invertido. Mas segurança em primeiro lugar. Um dispositivo nunca pode criar ponto de "
                  "esmagamento. E um sensor comum de qualidade não é sistema de segurança. Planeje também "
                  "limpeza e calibração. E como fazer isso durar?",
    },
    {
        "key": "p12", "num": 12, "title": "FMEA, Control Plan & Audits",
        "points": [("FMEA: link to the failure mode", "No FMEA"),
                   ("Control plan: method and reaction", "No plano de controle"),
                   ("Standard work: pass signal, who resets", "No trabalho padronizado"),
                   ("Audit with a known bad sample", "Dê a ele uma amostra ruim conhecida")],
        "example": "Divya feeds every device a known bad sample, every shift.",
        "example_cue": "A Divya faz isso todo turno",
        "script": "Integre cada dispositivo ao seu sistema da qualidade. No FMEA, ligue-o ao modo de falha "
                  "que ele controla. No plano de controle, escreva o método e a reação. No trabalho "
                  "padronizado, mostre como é uma aprovação e quem pode resetar o dispositivo. Depois, "
                  "audite. Não confira só se o dispositivo existe. Dê a ele uma amostra ruim conhecida e "
                  "confirme que ele a rejeita. A Divya faz isso todo turno. Como medir o ganho?",
    },
    {
        "key": "p13", "num": 13, "title": "KPIs & Savings",
        "points": [("Defect PPM and escapes down", "O PPM de defeitos"),
                   ("First pass yield up", "O rendimento de primeira passagem deve subir"),
                   ("Watch false rejects", "E atenção às falsas rejeições")],
        "example": "60,000 units/month, defects cut from 0.8% to 0.2% ≈ ₹65,000 saved a month, minus running "
                   "cost.",
        "example_cue": "A linha da Divya faz",
        "script": "Meça o resultado e a saúde do seu dispositivo. O PPM de defeitos e as falhas no cliente "
                  "devem cair. O rendimento de primeira passagem deve subir. E atenção às falsas rejeições. "
                  "Um sensor que vive rejeitando peças boas leva as pessoas a burlá-lo. A linha da Divya "
                  "faz sessenta mil unidades por mês. Reduzir defeitos de quase um por cento para um quarto "
                  "disso economiza cerca de sessenta e cinco mil rúpias por mês. Depois, desconte o custo "
                  "de operação.",
    },
    {
        "key": "p14", "num": 14, "title": "90-Day Roadmap",
        "points": [("Weeks 1–2: top failure modes + baseline", "Nas duas primeiras semanas"),
                   ("Weeks 3–4: design options, agree logic", "Nas duas semanas seguintes"),
                   ("Month 2: pilot one station", "No segundo mês"),
                   ("Month 3: document, train, copy", "No último mês")],
        "example": "Test every wrong condition you know during the pilot.",
        "example_cue": "teste toda condição errada",
        "script": "Veja um plano simples de noventa dias. Nas duas primeiras semanas, escolha seus "
                  "principais modos de falha pelo Pareto e pelo FMEA, e defina a linha de base. Nas duas "
                  "semanas seguintes, desenhe opções e combine a lógica. No segundo mês, faça um piloto em "
                  "um posto e teste toda condição errada que você conhece. No último mês, atualize os "
                  "documentos, treine as pessoas e depois replique em outras linhas. Quem é dono de cada "
                  "parte?",
    },
    {
        "key": "p15", "num": 15, "title": "Release Checklist",
        "points": [("Failure mode clear, with a baseline", "O modo de falha está claro"),
                   ("Safety and ergonomics reviewed", "Segurança e ergonomia foram"),
                   ("Bad samples tested on every model", "Foi testado"),
                   ("Power loss, offline, bypass handled", "Ele aguenta falta de energia")],
        "example": "Production owns the station. Engineering designs it. Quality challenge-tests it.",
        "example_cue": "A Produção é dona do posto",
        "script": "A Produção é dona do posto. A Engenharia projeta e a Qualidade faz o teste de desafio. "
                  "Antes de liberar qualquer dispositivo, use um checklist final. O modo de falha está "
                  "claro, com linha de base? Segurança e ergonomia foram revisadas? Foi testado com "
                  "amostras ruins em todos os modelos? Ele aguenta falta de energia, modo offline e bypass? "
                  "O melhor Poka Yoke torna a ação certa natural, e a errada impossível.",
    },
]

# The picture beside each page's boxes (same layouts and icons as English, Portuguese
# labels). Items appear with their box: `with` = box index or "example".
VISUALS = {
    "p01": {"type": "versus", "items": [
        {"label": "A sticker warns", "sub": "'Check orientation'", "icon": "sticker", "with": "example"},
        {"label": "A key prevents", "sub": "Fits only one way", "icon": "key", "with": "example"}]},
    "p02": {"type": "flow", "stop": {"after": 0, "label": "STOP HERE", "with": 3}, "items": [
        {"label": "Error", "sub": "The wrong action", "icon": "hand", "tone": "bad", "with": 1},
        {"label": "Defect", "sub": "The bad product", "icon": "cross", "tone": "bad", "with": 2},
        {"label": "Found at end of line", "sub": "Labor and parts already spent", "icon": "search", "tone": "bad", "with": "example"}]},
    "p03": {"type": "ladder", "items": [
        {"label": "Eliminate", "icon": "pin"}, {"label": "Prevent", "icon": "barcode"},
        {"label": "Detect and stop", "icon": "sensor"}, {"label": "Warn", "icon": "warning"},
        {"label": "Inspect later", "icon": "search"}]},
    "p04": {"type": "icons", "items": [
        {"label": "Positive pass", "icon": "check"}, {"label": "Fail safe", "icon": "power"},
        {"label": "Bypass logged", "icon": "lock"}, {"label": "Test wrong cases", "icon": "test"}]},
    "p05": {"type": "icons", "items": [
        {"label": "Contact", "sub": "Shape, size, position", "icon": "shape"},
        {"label": "Fixed value", "sub": "The right count", "icon": "count"},
        {"label": "Motion step", "sub": "The right order", "icon": "sequence"}]},
    "p06": {"type": "flow", "items": [
        {"label": "Similar recipe names", "icon": "sticker", "tone": "bad", "with": 2},
        {"label": "Model chosen by hand", "icon": "hand", "tone": "bad", "with": 2},
        {"label": "Wrong firmware", "icon": "chip", "tone": "bad", "with": 2},
        {"label": "Fix: link the MES scan", "sub": "to the programmer", "icon": "barcode", "tone": "good", "with": "example"}]},
    "p07": {"type": "steps", "items": [
        {"label": "Define", "with": 0}, {"label": "Observe", "with": 0},
        {"label": "Measure", "with": 0}, {"label": "Find the cause", "with": 0},
        {"label": "Choose an idea", "with": 1}, {"label": "Prototype", "with": 2},
        {"label": "Challenge it", "with": 2}, {"label": "Standardize", "with": 3}]},
    "p08": {"type": "assembly", "label": "Divya's NVR line: the fixture counts every screw",
            "then": {"type": "compare", "before": {"label": "Before", "value": 18}, "after": {"label": "After", "value": 1},
                     "unit": "missing screws per 10,000 units", "note": "about 94% fewer"}},
    "p09": {"type": "flow", "stop": {"after": 2, "label": "NO PASS, NO LABEL", "with": "example"}, "items": [
        {"label": "Reel scanned vs BOM", "icon": "barcode", "with": 0},
        {"label": "Program version checked", "icon": "chip", "with": 1},
        {"label": "Pass record per serial", "icon": "test", "with": 2},
        {"label": "Label prints", "icon": "label", "tone": "good", "with": "example"}]},
    "p10": {"type": "versus", "items": [
        {"label": "Weight check", "sub": "Wrong adapter, same weight", "icon": "scale", "with": "example"},
        {"label": "Shaped kit tray", "sub": "Wrong adapter can't fit", "icon": "tray", "with": "example"}]},
    "p11": {"type": "stat", "value": 1200, "prefix": "₹", "icon": "pin", "label": "Two locating pins",
            "unit": "No more rear panels fitted upside down"},
    "p12": {"type": "flow", "items": [
        {"label": "FMEA", "sub": "The failure mode", "icon": "clipboard"},
        {"label": "Control plan", "sub": "Method and reaction", "icon": "shield"},
        {"label": "Standard work", "sub": "Pass signal, who resets", "icon": "person"},
        {"label": "Audit", "sub": "A known bad sample", "icon": "test", "tone": "good"}]},
    "p13": {"type": "compare", "before": {"label": "Before", "value": 0.8}, "after": {"label": "After", "value": 0.2},
            "suffix": "%", "decimals": 1, "unit": "defect rate, 60,000 units a month", "note": "≈ ₹65,000 saved a month"},
    "p14": {"type": "timeline", "items": [
        {"label": "Failure modes + baseline", "sub": "W1–2", "span": 2, "icon": "search"},
        {"label": "Design options, agree logic", "sub": "W3–4", "span": 2, "icon": "gear"},
        {"label": "Pilot one station", "sub": "Month 2", "span": 4, "icon": "test"},
        {"label": "Document, train, copy", "sub": "Month 3", "span": 4, "icon": "clipboard"}]},
    "p15": {"type": "icons", "items": [
        {"label": "Production", "sub": "Owns the station", "icon": "person", "with": "example"},
        {"label": "Engineering", "sub": "Designs it", "icon": "gear", "with": "example"},
        {"label": "Quality", "sub": "Challenge-tests it", "icon": "shield", "with": "example"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "A fixture won't release until it counts all six screws. Which Poka Yoke method is this?",
        "options": ["Contact method", "Fixed-value method", "Motion-step method"],
        "correct": 1,
        "explanation": "It confirms the correct count, so it's the fixed-value method. Contact checks shape or "
                       "position; motion-step checks sequence.",
        "q_script": "Teste rápido. Um gabarito só libera depois de contar todos os seis parafusos. Que método "
                    "de Poka Yoke é esse? Pense uns segundos.",
        "a_script": "É o método de valor fixo. Ele confirma a quantidade certa. O de contato confere a forma; "
                    "o de etapas, a sequência.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "A new gasket sensor rejects so many good units that operators start bypassing it. What "
                    "should the team do FIRST?",
        "options": ["Remove the sensor", "Discipline the operators",
                    "Control the bypass and fix the false rejects with verified samples",
                    "Add a reminder sign"],
        "correct": 2,
        "explanation": "False rejects invite bypass. Lock down the bypass, then improve positioning, lighting or "
                       "thresholds using known good and bad samples, and track the false-reject rate.",
        "q_script": "Mais uma, agora um cenário. Um novo sensor de junta rejeita tantas peças boas que os "
                    "operadores começam a burlá-lo. O que a equipe deve fazer primeiro? Pense um pouco.",
        "a_script": "Controle o bypass e depois corrija as falsas rejeições. Melhore o ajuste do sensor com "
                    "amostras boas e ruins conhecidas. Falsas rejeições levam as pessoas a burlar o "
                    "dispositivo.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
