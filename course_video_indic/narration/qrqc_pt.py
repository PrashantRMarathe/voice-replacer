"""qrqc in Portuguese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Portuguese neural female voice (pt-BR-FranciscaNeural).

  bash tools/build_hindi.sh qrqc_pt --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "qr_pt"
NAME = "qrqc_pt"
LANG = "pt"
VOICE = "pt-BR-FranciscaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Portuguese script for the voice. Longest first.
SPOKEN = {
    "Root Cause Analysis": "rút cóz análisis",
    "QRQC": "quê érre quê cê",
    "FMEA": "éfe ême é á",
    "5W2H": "cinco dáblio dois agá",
    "MES": "ême é ésse",
    "SKU": "ésse cá u",
    "SOP": "ésse ó pê",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Dez horas. Câmeras começam a falhar no teste de foco. Alguém reinicia o testador, e a "
    "linha segue. Ao meio-dia, um turno inteiro de câmeras suspeitas vai para o estoque. Já "
    "viu isso? Nesta aula, você vai aprender QRQC, controle da qualidade com resposta rápida. "
    "Vai ver como reagir em minutos, proteger o cliente e ainda achar a causa real. Vamos "
    "seguir Farhan, líder de qualidade numa fábrica de câmeras."
)
OUTRO_SCRIPT = (
    "Então, três coisas para lembrar. Reaja rápido, mas com evidência. Contenha primeiro e "
    "concilie cada unidade suspeita. E feche um problema só quando a solução estiver provada "
    "na produção real. Sua ação desta semana. Escreva os primeiros trinta minutos do seu "
    "plano de reação para um defeito crítico. Ótimo trabalho nesta aula. A seguir, você vai "
    "aprofundar em Root Cause Analysis."
)

# Each page: title, 2-5 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What QRQC Is",
        "points": [("Detect it and make it visible", "Você o detecta"),
                   ("Contain it to protect the customer", "Você o contém"),
                   ("Find the cause with facts, prove the fix", "Depois acha a causa"),
                   ("Speed never replaces evidence", "Rapidez importa")],
        "example": "Line 4: QRQC starts by isolating the work order — not by resetting the tester.",
        "example_cue": "Na Linha quatro de Farhan",
        "script": "A ideia central é esta. QRQC significa controle da qualidade com resposta rápida. É um "
                  "jeito disciplinado de reagir a um problema. Você o detecta e o torna visível. Você o "
                  "contém, para proteger o cliente. Depois acha a causa com fatos e prova que a solução "
                  "funciona. Rapidez importa, mas nunca substitui evidência. Na Linha quatro de Farhan, o "
                  "QRQC começa isolando a ordem. Não reiniciando o testador. Então, o que há por trás "
                  "disso?",
    },
    {
        "key": "p02", "num": 2, "title": "Core Principles",
        "points": [("Real place, real parts", "Vá ao local real"),
                   ("Verified facts, never blame", "Use fatos verificados"),
                   ("React at once to customer or safety risk", "Reaja na hora"),
                   ("Containment ≠ permanent fix", "E separe a contenção temporária")],
        "example": "Farhan's huddle starts with the failed camera on the table, next to its records.",
        "example_cue": "A reunião de Farhan começa",
        "script": "O QRQC nasceu na qualidade de fornecedores automotivos. Ele se apoia em poucos "
                  "princípios. Vá ao local real e olhe as peças reais. Use fatos verificados, nunca "
                  "opiniões ou culpa. Reaja na hora a qualquer risco ao cliente ou à segurança. E separe a "
                  "contenção temporária da solução definitiva. A reunião de Farhan começa com a câmera "
                  "falha na mesa, junto dos registros. O que você poria na sua mesa?",
    },
    {
        "key": "p03", "num": 3, "title": "Three Escalation Levels",
        "points": [("Level 1: line or shift reacts", "No nível um"),
                   ("Level 2: cross-functional team", "No nível dois"),
                   ("Level 3: plant leaders, customer", "No nível três"),
                   ("Escalate at once: safety, repeat escape", "Escale na hora")],
        "example": "Your site sets the escalation timings, based on risk.",
        "example_cue": "Sua planta define os prazos",
        "script": "Um bom sistema QRQC tem três níveis. No nível um, a linha ou o turno detecta o problema, "
                  "para ou segrega e registra a evidência. No nível dois, uma equipe multifuncional "
                  "investiga e age. No nível três, a liderança da fábrica traz recursos ou fala com o "
                  "cliente. Escale na hora em caso de segurança ou escape repetido. Sua planta define os "
                  "prazos, conforme o risco. E o que acontece nos primeiros minutos?",
    },
    {
        "key": "p04", "num": 4, "title": "The First 30 Minutes",
        "points": [("0–5 min: detect, find station & lot, isolate", "Nos primeiros cinco minutos"),
                   ("Then: tell lead & Quality, keep samples", "Depois, avise o líder do turno"),
                   ("Then: find the last known good point", "Então ache o último ponto bom"),
                   ("By 30 min: quarantine, record, assign", "Até trinta minutos")],
        "example": "Never restart a critical process on a verbal okay.",
        "example_cue": "nunca reinicie um processo crítico",
        "script": "A primeira meia hora define o tom. Nos primeiros cinco minutos, detecte, ache o posto e "
                  "o lote e pare ou isole o fluxo. Depois, avise o líder do turno e a Qualidade, e guarde "
                  "amostras boas e falhas. Então ache o último ponto bom conhecido. Até trinta minutos, "
                  "segregue o estoque suspeito e registre quantidades e responsáveis. E nunca reinicie um "
                  "processo crítico com um ok verbal. Qual seria sua primeira ligação?",
    },
    {
        "key": "p05", "num": 5, "title": "5W2H: Define the Problem",
        "points": [("What, where, when, who", "O que falhou, onde"),
                   ("How detected, how many", "como foi detectado"),
                   ("Confirmed rejects vs suspect population", "Separe rejeitos confirmados")],
        "example": "Line 4: 24 of 800 cameras failed focus between 10:00 and noon, right after a lens "
                   "fixture changeover.",
        "example_cue": "Na Linha quatro, vinte e quatro",
        "script": "Um problema bem definido evita correr atrás da coisa errada. Use o 5W2H. O que falhou, "
                  "onde, quando, quem viu, como foi detectado e quantos. Separe rejeitos confirmados da "
                  "população suspeita. Veja a definição de Farhan. Na Linha quatro, vinte e quatro de "
                  "oitocentas câmeras falharam no foco naquela manhã. Começou logo após uma troca do "
                  "dispositivo da lente. Veja como isso já aponta um caminho. Mas antes, e as unidades "
                  "suspeitas?",
    },
    {
        "key": "p06", "num": 6, "title": "Containment & Reconciliation",
        "points": [("Find the suspect scope", "Ache o escopo suspeito"),
                   ("Hold it: physically and in the system", "Bloqueie esse estoque"),
                   ("Screen based on risk", "Faça a triagem conforme o risco"),
                   ("Reconcile every unit", "Depois concilie cada unidade")],
        "example": "2,000 suspect cameras: screened good + failed + waiting must add up exactly. No unit may "
                   "disappear.",
        "example_cue": "Farhan tinha duas mil",
        "script": "Contenção é uma barreira, não uma cura. Ache o escopo suspeito por número de série, "
                  "ordem e turno. Bloqueie esse estoque, fisicamente e no sistema. Faça a triagem conforme "
                  "o risco. Depois concilie cada unidade. Farhan tinha duas mil câmeras suspeitas. A "
                  "maioria passou, algumas falharam e o resto ainda aguardava. Os números devem fechar "
                  "exatamente. Nenhuma unidade pode sumir. Então, onde a equipe acompanha tudo isso?",
    },
    {
        "key": "p07", "num": 7, "title": "The QRQC Board & Huddle",
        "points": [("Risk, containment, cause, action, owner, date", "Cada problema mostra"),
                   ("Red open · amber verifying · green proven", "Use vermelho para aberto"),
                   ("Bring real samples and trend charts", "Traga amostras reais"),
                   ("Nothing 'done' without proof", "cuidado com reunião de fachada")],
        "example": "Farhan's 15-minute huddle: new problems, then containment, then actions and escalations.",
        "example_cue": "Farhan faz uma reunião de quinze minutos",
        "script": "O quadro QRQC é seu centro de controle. Cada problema mostra risco, contenção, causa, "
                  "ação, responsável e prazo. Use vermelho para aberto, amarelo para verificando e verde só "
                  "para fechamento provado. Farhan faz uma reunião de quinze minutos no quadro todo turno. "
                  "Problemas novos primeiro, depois contenção, depois ações e escalações. Traga amostras "
                  "reais e gráficos de tendência. E cuidado com reunião de fachada. Algo marcado como feito "
                  "sem prova?",
    },
    {
        "key": "p08", "num": 8, "title": "Root Cause with Evidence",
        "points": [("Five whys = a hypothesis, not proof", "Uma cadeia de cinco porquês"),
                   ("Reproduce the failure safely", "Reproduza a falha"),
                   ("Brainstorm across the 6M", "Levante causas em"),
                   ("Happened · escaped · system allowed", "Busque três causas")],
        "example": "A fishbone alone isn't enough: each competing idea has to be tested.",
        "example_cue": "Depois teste as ideias concorrentes",
        "script": "Agora ache a causa raiz, com evidência. Uma cadeia de cinco porquês é uma hipótese, não "
                  "prova. Reproduza a falha com segurança, se puder. Levante causas em pessoas, máquina, "
                  "método, material, medição e meio ambiente. Depois teste as ideias concorrentes. Busque "
                  "três causas. Por que aconteceu, por que escapou e o que no sistema permitiu ambos. Vê "
                  "por que só um diagrama de Ishikawa não basta?",
    },
    {
        "key": "p09", "num": 9, "title": "Corrective Action & Change Control",
        "points": [("Fix how it happened and how it escaped", "Ataque como aconteceu"),
                   ("Engineered controls over reminders", "Prefira controles de engenharia"),
                   ("Check cycle time, safety, false rejects", "Verifique o efeito"),
                   ("Update FMEA, SOP, training", "Depois atualize o FMEA")],
        "example": "A verbal 'check the fixture' became a scan: each fixture linked to its approved recipe.",
        "example_cue": "Na linha de Farhan",
        "script": "Agora corrija cada causa verificada. Ataque como aconteceu e como escapou. Prefira "
                  "controles de engenharia, como dispositivos com chave e travas por leitura, a lembretes. "
                  "Verifique o efeito no tempo de ciclo, segurança e falsos rejeitos. Depois atualize o "
                  "FMEA, o SOP e o treinamento. Na linha de Farhan, uma ordem verbal de checar o "
                  "dispositivo virou leitura. Cada dispositivo agora se liga à sua receita aprovada. Então, "
                  "quando fechar?",
    },
    {
        "key": "p10", "num": 10, "title": "Closure Criteria",
        "points": [("Installed ≠ proven", "Instalar uma solução"),
                   ("Challenge: good, bad, borderline parts", "desafie com peças boas"),
                   ("Across shifts, models, changeovers", "Verifique entre turnos"),
                   ("Every suspect unit decided, then sign-off", "Garanta que cada unidade suspeita")],
        "example": "Farhan's rule: ten production days with no repeat before the board turns green.",
        "example_cue": "Farhan espera dez",
        "script": "Aqui está a armadilha. Instalar uma solução não é o mesmo que prová-la. Para fechar, "
                  "desafie com peças boas, ruins e limítrofes conhecidas. Verifique entre turnos, modelos e "
                  "trocas. Acompanhe recorrência e rendimento por um período definido. Garanta que cada "
                  "unidade suspeita tenha uma decisão. Então Qualidade e responsável aprovam. Farhan espera "
                  "dez dias de produção sem repetição. Só então o quadro fica verde. Como medir tudo isso?",
    },
    {
        "key": "p11", "num": 11, "title": "QRQC KPIs",
        "points": [("Response time: detection → containment", "O tempo de resposta vai"),
                   ("Containment coverage %", "A cobertura da contenção é"),
                   ("First pass yield and defect rate", "Acompanhe o rendimento de primeira passagem"),
                   ("On-time action closure", "meça o fechamento das ações")],
        "example": "95% of suspect units found = not done: 5% are still out there.",
        "example_cue": "Se você achou",
        "script": "Use medidas equilibradas. O tempo de resposta vai da detecção à primeira contenção "
                  "eficaz. A cobertura da contenção é a parte das unidades suspeitas localizadas. Acompanhe "
                  "o rendimento de primeira passagem e a taxa de defeitos. E meça o fechamento das ações no "
                  "prazo. Um detalhe sutil. Se você achou noventa e cinco por cento das suspeitas, não "
                  "terminou. Cinco por cento ainda estão por aí. Pronto para o caso de Farhan?",
    },
    {
        "key": "p12", "num": 12, "title": "Case Study: Focus Failure",
        "points": [("24 of 800 fail focus vs < 0.5% normal", "Após a troca"),
                   ("Hold work order + output since last good setup", "Farhan bloqueou a ordem"),
                   ("Compare fixture, recipe, focus trend", "A equipe comparou"),
                   ("Test the recipe hypothesis", "A hipótese era")],
        "example": "The wrong focus recipe reproduced the failure on controlled samples. Only then was it "
                   "called the cause.",
        "example_cue": "Então testaram",
        "script": "A história completa. Após a troca, vinte e quatro de oitocentas câmeras falharam no "
                  "foco. A taxa normal era abaixo de meio por cento. Farhan bloqueou a ordem e tudo desde o "
                  "último setup bom. A equipe comparou registros de dispositivos, versões de receita e "
                  "tendências de foco. A hipótese era a receita de foco errada. Então testaram em amostras "
                  "controladas, e a falha se reproduziu. Só então chamaram de causa. Sua equipe teria "
                  "esperado?",
    },
    {
        "key": "p13", "num": 13, "title": "Case Study: Label Mismatch",
        "points": [("Carton label ≠ device inside", "Uma caixa de gravador de vídeo"),
                   ("Hold the pallet, match every serial", "A equipe bloqueou o palete"),
                   ("Trace scans and printer jobs", "Depois rastreou"),
                   ("Force serial-to-SKU match, log bypasses", "Então a solução exigiu")],
        "example": "Root cause: the MES match was switched off during a printer fault, and nobody logged it.",
        "example_cue": "A checagem do MES fora",
        "script": "Um segundo caso, da embalagem. Uma caixa de gravador de vídeo mostrava o SKU errado. O "
                  "produto dentro funcionava perfeitamente. Mas o cliente receberia o item errado. A equipe "
                  "bloqueou o palete e conferiu cada série com sua etiqueta. Depois rastreou as leituras e "
                  "as impressões. A checagem do MES fora desligada numa falha da impressora. Ninguém "
                  "registrou. Então a solução exigiu conferir série e SKU antes de imprimir, e registrar "
                  "cada desvio. Você teria olhado ali?",
    },
    {
        "key": "p14", "num": 14, "title": "90-Day Deployment",
        "points": [("Pilot one high-risk area first", "Comece numa área piloto de alto risco"),
                   ("Days 1–30: triggers, levels, board", "Nos primeiros trinta dias"),
                   ("Days 31–60: train leaders, run huddles", "Nos próximos trinta"),
                   ("Days 61–90: audit, link to FMEA, expand", "Nos últimos trinta")],
        "example": "Roll out QRQC like an operating system, not a standalone form.",
        "example_cue": "implante o QRQC como um sistema",
        "script": "Agora implante o QRQC como um sistema operacional, não um formulário isolado. Comece "
                  "numa área piloto de alto risco e estabilize o método ali. Nos primeiros trinta dias, "
                  "defina gatilhos, níveis e o quadro. Nos próximos trinta, treine os líderes de linha e "
                  "faça as reuniões. Nos últimos trinta, audite as ações, ligue-as ao FMEA e expanda para "
                  "outras linhas. Quem é dono do quê?",
    },
    {
        "key": "p15", "num": 15, "title": "The Issue Record & Roles",
        "points": [("Plant head sponsors", "O diretor da fábrica patrocina"),
                   ("Quality owns the method", "A Qualidade é dona do método"),
                   ("Production owns the reaction", "A Produção"),
                   ("Engineering owns the technical fixes", "E a Engenharia"),
                   ("One record for every issue", "Tenha um registro")],
        "example": "The test: could someone rebuild the whole event from your record alone?",
        "example_cue": "Alguém conseguiria reconstruir",
        "script": "O diretor da fábrica patrocina. A Qualidade é dona do método. A Produção, da reação "
                  "imediata. E a Engenharia, das soluções técnicas. Tenha um registro por problema. Ele "
                  "guarda o problema, fotos e a janela suspeita. Guarda a contenção e a conciliação, as "
                  "causas, as ações e a prova. Eis o teste. Alguém conseguiria reconstruir todo o evento só "
                  "com seu registro? Reaja rápido, mas sempre feche com evidência.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "flow", "items": [
        {"label": "Detect, make it visible", "icon": "sensor", "with": 0},
        {"label": "Contain: protect the customer", "icon": "lock", "with": 1},
        {"label": "Cause with facts, prove the fix", "icon": "search", "tone": "good", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Reset the tester", "sub": "and run on", "icon": "power"},
            {"label": "Isolate the work order", "sub": "QRQC starts here", "icon": "lock"}]}},
    "p02": {"type": "icons", "items": [
        {"label": "Real place, real parts", "icon": "walk"}, {"label": "Facts, never blame", "icon": "search"},
        {"label": "React at once", "icon": "warning"}, {"label": "Containment is not the fix", "icon": "lock"}]},
    "p03": {"type": "flow", "items": [
        {"label": "Level 1: line or shift", "sub": "Stop, segregate, log", "icon": "person", "with": 0},
        {"label": "Level 2: cross-functional team", "sub": "Investigate and act", "icon": "gear", "with": 1},
        {"label": "Level 3: plant leaders", "sub": "Resources, the customer", "icon": "shield", "with": 2}]},
    "p04": {"type": "timeline", "items": [
        {"label": "Detect, find station and lot, isolate", "sub": "0–5", "span": 5, "icon": "sensor"},
        {"label": "Tell the lead and Quality, keep samples", "sub": "Next", "span": 8, "icon": "person"},
        {"label": "Find the last known good point", "sub": "Then", "span": 7, "icon": "search"},
        {"label": "Quarantine, record, assign", "sub": "By 30", "span": 10, "icon": "lock"}]},
    "p05": {"type": "icons", "items": [
        {"label": "What, where, when, who", "icon": "search", "with": 0},
        {"label": "How detected, how many", "icon": "count", "with": 1},
        {"label": "Rejects vs suspects", "icon": "stack", "with": 2}],
        "then": {"type": "stat", "value": 24, "suffix": " / 800", "icon": "camera", "label": "cameras failed focus",
                 "unit": "10:00 to noon, right after a lens fixture changeover", "with": "example"}},
    "p06": {"type": "icons", "items": [
        {"label": "Find the scope", "icon": "search"}, {"label": "Hold it", "icon": "lock"},
        {"label": "Screen by risk", "icon": "test"}, {"label": "Reconcile", "icon": "count"}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "2,000 suspect cameras", "icon": "stack", "with": "example"},
            {"label": "Good + failed + waiting", "icon": "count", "with": "example"},
            {"label": "= 2,000: none missing", "icon": "check", "tone": "good", "with": "example"}]}},
    "p07": {"type": "icons", "items": [
        {"label": "Open", "icon": "warning", "tone": "bad", "with": 1},
        {"label": "Verifying", "icon": "clock", "with": 1},
        {"label": "Proven", "sub": "Only then: green", "icon": "check", "tone": "good", "with": 1}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "New problems", "icon": "warning", "with": "example"},
            {"label": "Containment", "icon": "lock", "with": "example"},
            {"label": "Actions, escalations", "icon": "sequence", "with": "example"}]}},
    "p08": {"type": "icons", "items": [
        {"label": "People", "icon": "person", "with": 2}, {"label": "Machine", "icon": "gear", "with": 2},
        {"label": "Method", "icon": "clipboard", "with": 2}, {"label": "Material", "icon": "box", "with": 2},
        {"label": "Measurement", "icon": "scale", "with": 2}, {"label": "Environment", "icon": "wave", "with": 2}]},
    "p09": {"type": "icons", "items": [
        {"label": "Happened + escaped", "icon": "search"}, {"label": "Engineered controls", "icon": "key"},
        {"label": "Cycle time, safety", "icon": "clock"}, {"label": "FMEA, SOP, training", "icon": "clipboard"}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "“Check the fixture”", "sub": "A verbal reminder", "icon": "person"},
            {"label": "Fixture scan", "sub": "Linked to its approved recipe", "icon": "barcode"}]}},
    "p10": {"type": "icons", "items": [
        {"label": "Installed is not proven", "icon": "cross", "tone": "bad"}, {"label": "Challenge it", "icon": "test"},
        {"label": "Across shifts, models", "icon": "sequence"}, {"label": "Every unit decided", "icon": "check"}],
        "then": {"type": "stat", "value": 10, "suffix": " days", "icon": "calendar", "label": "of production with no repeat",
                 "unit": "before the board turns green", "with": "example"}},
    "p11": {"type": "icons", "items": [
        {"label": "Response time", "icon": "clock"}, {"label": "Containment coverage", "icon": "count"},
        {"label": "Yield, defect rate", "icon": "chartUp"}, {"label": "On-time closure", "icon": "calendar"}],
        "then": {"type": "stat", "value": 5, "suffix": "%", "icon": "warning", "label": "of suspect units still out there",
                 "unit": "Finding 95% is not done", "with": "example"}},
    "p12": {"type": "flow", "items": [
        {"label": "24 of 800 fail focus", "sub": "Normal: under 0.5%", "icon": "camera", "tone": "bad", "with": 0},
        {"label": "Hold since the last good setup", "icon": "lock", "with": 1},
        {"label": "Compare fixture, recipe, trend", "icon": "search", "with": 2},
        {"label": "Wrong recipe reproduced it", "sub": "Only then: the cause", "icon": "test", "tone": "good", "with": "example"}]},
    "p13": {"type": "flow", "items": [
        {"label": "Carton label ≠ device", "icon": "label", "tone": "bad", "with": 0},
        {"label": "Hold the pallet, match serials", "icon": "lock", "with": 1},
        {"label": "MES match switched off", "sub": "During a printer fault, not logged", "icon": "warning", "tone": "bad", "with": "example"},
        {"label": "Forced serial-to-SKU match", "sub": "Every bypass logged", "icon": "barcode", "tone": "good", "with": 3}]},
    "p14": {"type": "timeline", "items": [
        {"label": "Triggers, levels, board", "sub": "Days 1–30", "icon": "clipboard", "with": 1},
        {"label": "Train leaders, run huddles", "sub": "31–60", "icon": "person", "with": 2},
        {"label": "Audit, link to FMEA, expand", "sub": "61–90", "icon": "chartUp", "with": 3}]},
    "p15": {"type": "icons", "items": [
        {"label": "Plant head", "sub": "Sponsors", "icon": "person"}, {"label": "Quality", "sub": "The method", "icon": "shield"},
        {"label": "Production", "sub": "The reaction", "icon": "wrench"}, {"label": "Engineering", "sub": "The fixes", "icon": "gear"},
        {"label": "One record", "sub": "Every issue", "icon": "clipboard"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p07",
        "question": "1,900 of 2,000 suspect units have been found and screened. Is containment complete?",
        "options": ["Yes — 95% is good enough", "No — 100 suspect units are still unaccounted for",
                    "Yes, if the fix is installed"],
        "correct": 1,
        "explanation": "Containment coverage of 95% means 5% of the suspect population is still out there. "
                       "Containment is complete only when every unit is accounted for.",
        "q_script": "Teste rápido. Mil e novecentas de duas mil unidades suspeitas foram achadas e triadas. A "
                    "contenção está completa? Pense alguns segundos.",
        "a_script": "Não. Cem unidades suspeitas ainda não foram localizadas. A contenção só está completa "
                    "quando cada unidade é achada.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "Focus failures jump at test right after a fixture changeover. The tester is reset and "
                    "passes. What should happen FIRST?",
        "options": ["Keep running — the tester passed", "Isolate units since the last good setup and record the evidence",
                    "Change the fixture back and say nothing", "Wait for the end-of-day meeting"],
        "correct": 1,
        "explanation": "Protect the customer first: hold everything since the last verified setup, keep samples "
                       "and records, then investigate. Resetting the tester hides the abnormality.",
        "q_script": "Mais uma, agora um cenário. Falhas de foco disparam logo após uma troca de dispositivo. "
                    "Alguém reinicia o testador, e ele passa. O que deve acontecer primeiro? Pense um pouco.",
        "a_script": "Isole cada unidade desde o último setup bom e registre a evidência. Depois investigue. "
                    "Reiniciar o testador só esconde o problema.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
