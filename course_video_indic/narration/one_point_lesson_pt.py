"""one_point_lesson in Portuguese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Portuguese neural female voice (pt-BR-FranciscaNeural).

  bash tools/build_hindi.sh one_point_lesson_pt --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "op_pt"
NAME = "one_point_lesson_pt"
LANG = "pt"
VOICE = "pt-BR-FranciscaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Portuguese script for the voice. Longest first.
SPOKEN = {
    "One Point Lesson": "uân póint léssom",
    "Poka Yoke": "Pôca Iôque",
    "Kaizen": "Káizen",
    "Gemba": "Guêmba",
    "OPL": "ó pê éle",
    "SOP": "ésse ó pê",
    "PCB": "pê cê bê",
    "AOI": "á ó i",
    "ESD": "é ésse dê",
    "TPM": "tê pê ême",
    "5S": "cinco ésse",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Turno da noite. Um operador novo encaixa um conector ao contrário e o trinca. O turno do "
    "dia sabia o truque. Ninguém passou adiante. Já viu isso? Nesta aula, você vai aprender a "
    "One Point Lesson. É um jeito visual, de uma página, de ensinar bem uma coisa, no posto "
    "de trabalho. Vamos seguir Ravi, supervisor de turno numa linha de gravadores de vídeo, "
    "fazendo as primeiras dele."
)
OUTRO_SCRIPT = (
    "Então, três coisas para lembrar. Um tema, um ponto claro e um visual forte. Ensine no "
    "Gemba e confirme observando o trabalho. E controle, para sempre bater com o padrão "
    "atual. Sua ação desta semana. Escolha um erro que sempre se repete e faça o rascunho de "
    "uma One Point Lesson para ele. Ótimo trabalho ao concluir esta aula. A seguir, você vai "
    "aprender Poka Yoke, à prova de erros."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What a One Point Lesson Is",
        "points": [("One thing, on one page", "ensina uma coisa numa"),
                   ("Short: learned in minutes", "É curta"),
                   ("Visual: good and bad examples", "É visual"),
                   ("Taught at the workplace", "é ensinada no próprio local de trabalho")],
        "example": "Ravi's first OPL, connector insertion: the right grip, the wrong grip, and the click to "
                   "listen for.",
        "example_cue": "A primeira de Ravi",
        "script": "A ideia central é esta. Uma One Point Lesson, ou OPL, ensina uma coisa numa página. É "
                  "curta, então você aprende em poucos minutos. É visual, com fotos e exemplos claros de "
                  "certo e errado. E é ensinada no próprio local de trabalho. A primeira de Ravi tratou da "
                  "inserção do conector. Uma foto da pegada certa, uma da errada, e o clique que deve soar. "
                  "O que você acha que ela nunca deve substituir?",
    },
    {
        "key": "p02", "num": 2, "title": "What an OPL Is Not",
        "points": [("Never replaces your SOP", "Uma OPL nunca substitui seu SOP"),
                   ("No big topic squeezed onto one page", "Também não espreme"),
                   ("Reinforces one critical point", "Ela reforça um ponto crítico")],
        "example": "Ravi's connector lesson sits beside the SOP and points to the exact step it supports.",
        "example_cue": "A lição do conector de Ravi",
        "script": "Uma OPL nunca substitui seu SOP. Não é instrução de trabalho, especificação completa nem "
                  "certificação. Também não espreme um tema grande numa página lotada. Ela reforça um ponto "
                  "crítico, para as pessoas lembrarem. A lição do conector de Ravi fica ao lado do SOP. "
                  "Aponta o passo exato que apoia. Assim o padrão continua mandando, e a OPL o fixa. Por "
                  "que vale o esforço?",
    },
    {
        "key": "p03", "num": 3, "title": "Why OPLs Pay Off",
        "points": [("Closes skill gaps between shifts", "As OPL fecham lacunas de habilidade"),
                   ("New people learn faster", "Gente nova aprende mais rápido"),
                   ("Lessons from defects shared quickly", "Lições de defeitos"),
                   ("Skilled operators become trainers", "seus operadores experientes")],
        "example": "Night shift cracked 14 connectors a week; day shift cracked 2. Same SOP, different "
                   "know-how.",
        "example_cue": "O turno da noite de Ravi trincava",
        "script": "As OPL fecham lacunas de habilidade entre pessoas e turnos. O turno da noite de Ravi "
                  "trincava catorze conectores por semana. O do dia, dois. Mesmo SOP, mas outro saber "
                  "prático. Uma One Point Lesson espalha esse saber em minutos. Gente nova aprende mais "
                  "rápido. Lições de defeitos e quebras circulam logo. E seus operadores experientes viram "
                  "instrutores, o que gera dono de verdade. O retorno aparece em qualidade, segurança e "
                  "custo. Que tipos você pode fazer?",
    },
    {
        "key": "p04", "num": 4, "title": "Types of OPL",
        "points": [("Basic knowledge, e.g. ESD handling", "Uma lição de conhecimento básico"),
                   ("Problem: defect, cause and fix", "Uma lição de problema"),
                   ("Improvement: a better method from Kaizen", "Uma lição de melhoria"),
                   ("Safety · Quality · Maintenance", "Depois há lições de segurança")],
        "example": "Ravi's cracked-connector lesson is a problem type.",
        "example_cue": "A lição do conector trincado de Ravi",
        "script": "Há seis tipos comuns. Uma lição de conhecimento básico ensina o que todos devem saber, "
                  "como manuseio ESD. Uma lição de problema explica um defeito, a causa e a solução. Uma "
                  "lição de melhoria compartilha um método melhor vindo de um Kaizen. Depois há lições de "
                  "segurança, qualidade e manutenção. A lição do conector trincado de Ravi é do tipo "
                  "problema. Os nomes podem mudar na sua fábrica. A regra não. Um ponto claro. Então, "
                  "quando fazer uma?",
    },
    {
        "key": "p05", "num": 5, "title": "When to Create One",
        "points": [("A repeat defect just solved", "Um defeito repetido acaba"),
                   ("New product, machine or jig", "Chega um produto"),
                   ("A step keeps being misunderstood", "Um passo do SOP"),
                   ("A near miss or a skilled person's trick", "Um quase acidente")],
        "example": "Ravi's trigger: the cause of the cracked connectors was found — now the fix had to reach "
                   "every shift.",
        "example_cue": "Para Ravi, o gatilho",
        "script": "Faça uma quando um pequeno saber muda o comportamento. Um defeito repetido acaba de ser "
                  "resolvido. Chega um produto, máquina ou gabarito novo. Um passo do SOP vive sendo mal "
                  "entendido. Um quase acidente revela uma lacuna. Ou alguém experiente sabe um truque que "
                  "ninguém sabe. Para Ravi, o gatilho era claro. A causa dos conectores trincados foi "
                  "achada. Agora a solução devia chegar a todo turno. O que vai na página?",
    },
    {
        "key": "p06", "num": 6, "title": "Structure of a Good OPL",
        "points": [("Number, title, revision, date", "Comece com um número"),
                   ("Why it matters + the one key point", "Depois diga por que importa"),
                   ("Visuals, steps, caution", "Adicione os visuais"),
                   ("Owner, approval, training record", "Termine com o responsável")],
        "example": "The page should make sense at a glance — could your newest operator read it in a minute?",
        "example_cue": "A página deve ser entendida",
        "script": "Toda OPL segue o mesmo layout, para as pessoas saberem onde olhar. Comece com um número, "
                  "um título curto, a revisão e a data. Depois diga por que importa e declare o "
                  "ponto-chave. Adicione os visuais e passos simples. Inclua um alerta onde houver risco. "
                  "Termine com o responsável, a aprovação e o registro de treinamento. A página deve ser "
                  "entendida num olhar. Seu operador mais novo leria a sua em um minuto?",
    },
    {
        "key": "p07", "num": 7, "title": "How to Prepare It",
        "points": [("Define one learning objective", "definindo um objetivo de aprendizagem"),
                   ("Go to the gemba, verify the standard", "Depois vá ao Gemba"),
                   ("Simple words, real photos, good vs bad", "Em seguida, use"),
                   ("Check, then approve", "Depois peça para Qualidade")],
        "example": "Ravi photographed the real connector, at the real station.",
        "example_cue": "Ravi fotografou",
        "script": "Comece definindo um objetivo de aprendizagem. Depois vá ao Gemba e observe o trabalho "
                  "real. Confirme o padrão aprovado e a causa raiz. Em seguida, use palavras simples que "
                  "seus operadores usam. Coloque fotos reais, setas e exemplos de certo e errado. Faça o "
                  "rascunho no modelo padrão. Depois peça para Qualidade ou Engenharia revisar e aprovar. "
                  "Ravi fotografou o conector real, no posto real. Agora, como fazer os visuais "
                  "funcionarem?",
    },
    {
        "key": "p08", "num": 8, "title": "Visual Communication",
        "points": [("Real photos, arrows on the exact spot", "Use fotos reais"),
                   ("Good and bad side by side", "Ponha certo e errado"),
                   ("Large text, plenty of space", "Use letra grande"),
                   ("Never use color as the only signal", "nunca use a cor")],
        "example": "Ravi's OPL shows a tick, a cross, and the words good and not good.",
        "example_cue": "Ravi pôs um visto",
        "script": "Os visuais são o coração de uma OPL. Quem aprende deve pegar a ideia antes de ler uma "
                  "frase. Use fotos reais, com setas e círculos no ponto exato. Ponha certo e errado lado a "
                  "lado. Use letra grande e bastante espaço. Evite parágrafos longos e jargão. E nunca use "
                  "a cor como único sinal. Ravi pôs um visto, um xis e as palavras certo e não certo. "
                  "Então, como ensinar de fato?",
    },
    {
        "key": "p09", "num": 9, "title": "Delivering at the Gemba",
        "points": [("Explain why it matters", "Explique por que importa"),
                   ("Show, demonstrate, compare", "Mostre a peça real"),
                   ("Ask questions, let them try", "Faça perguntas curtas"),
                   ("A signature alone proves nothing", "Só a assinatura")],
        "example": "Ravi teaches each lesson in 5 minutes at shift start, then watches every operator do it.",
        "example_cue": "Ravi ensina cada lição",
        "script": "Ensine onde o trabalho acontece. Explique por que importa para a qualidade ou a "
                  "segurança. Mostre a peça real. Demonstre devagar, depois compare certo e errado. Faça "
                  "perguntas curtas para checar o entendimento. Deixe a pessoa tentar e corrija os erros na "
                  "hora. Ravi ensina cada lição em cinco minutos no início do turno. Depois vê cada "
                  "operador fazer. Só a assinatura não prova nada. Onde mais as OPL ajudam?",
    },
    {
        "key": "p10", "num": 10, "title": "OPLs for Box Build & Quality",
        "points": [("Boards: AOI false call vs real defect", "Nas placas"),
                   ("Assembly: screw sequence, connector locking", "Na montagem"),
                   ("Test: firmware version check", "No teste"),
                   ("Packing: label and accessory checks", "Na embalagem")],
        "example": "Wrong PCB prevention: where to read the board number, how to match the model, what to do "
                   "on a mismatch.",
        "example_cue": "A próxima lição de Ravi",
        "script": "Quase todo processo tem um bom tema de OPL. Nas placas, ensine a distinguir um falso "
                  "alarme da AOI de um defeito real. Na montagem, a sequência dos parafusos e a trava do "
                  "conector. No teste, a checagem da versão do firmware. Na embalagem, a checagem de "
                  "etiqueta e acessórios. A próxima lição de Ravi foi evitar PCB errada. Onde ler o número "
                  "da placa, como conferir o modelo, e o que fazer se não bater. Qual tema mais ajudaria "
                  "você?",
    },
    {
        "key": "p11", "num": 11, "title": "OPLs and Other Lean Tools",
        "points": [("After a Kaizen: the new method", "Depois de um Kaizen"),
                   ("After a Poka Yoke: what its alarm means", "Depois que um Poka Yoke"),
                   ("5S standards and machine care", "Ensina padrões de 5S"),
                   ("Lessons from root cause analysis", "Compartilha as lições")],
        "example": "New fixture → an OPL on how to load it, and what the red light means.",
        "example_cue": "A equipe de Ravi instalou",
        "script": "As OPL ajudam outras ferramentas Lean na fábrica. Depois de um Kaizen, uma OPL ensina o "
                  "novo método. Depois que um Poka Yoke entra, ela explica como ele funciona e o que o "
                  "alarme indica. Ensina padrões de 5S e cuidados básicos da máquina para TPM. Compartilha "
                  "as lições da análise de causa raiz. A equipe de Ravi instalou um novo dispositivo. A OPL "
                  "deles ensinou a carregá-lo e o que a luz vermelha diz. Mas como manter as OPL corretas?",
    },
    {
        "key": "p12", "num": 12, "title": "Control and Revisions",
        "points": [("Number, owner, approver", "Dê a ela um número único"),
                   ("Linked to the SOP it supports", "Ligue-a ao SOP"),
                   ("Reviewed whenever anything changes", "Revise sempre que"),
                   ("Old copies removed from the line", "E retire as cópias antigas")],
        "example": "When the connector supplier changed, Ravi revised the lesson and pulled every old copy.",
        "example_cue": "Quando o fornecedor de conectores de Ravi",
        "script": "Uma OPL é um documento controlado, mesmo sendo curta. Dê a ela um número único, um "
                  "responsável e um aprovador. Ligue-a ao SOP que ela apoia. Revise sempre que o produto, o "
                  "processo ou o padrão mudar. E retire as cópias antigas da linha. Quando o fornecedor de "
                  "conectores de Ravi mudou, ele revisou a lição e recolheu todas as cópias antigas. A "
                  "regra de ouro é esta. Uma OPL nunca pode contradizer seu padrão atual. Então, funcionou?",
    },
    {
        "key": "p13", "num": 13, "title": "Measuring Effectiveness",
        "points": [("Changed behavior is the result", "Mudar o comportamento é"),
                   ("Check knowledge with questions", "Então cheque o conhecimento"),
                   ("Watch the method days later", "Depois observe o método"),
                   ("Track the targeted defect", "E acompanhe o defeito")],
        "example": "Night shift: 14 cracked connectors a week → 1 a week, six weeks after the lesson.",
        "example_cue": "O turno da noite de Ravi trincava",
        "script": "Este é o teste real. Concluir o treinamento não é o resultado. Mudar o comportamento é. "
                  "Então cheque o conhecimento com algumas perguntas. Depois observe o método no Gemba, "
                  "dias depois. E acompanhe o defeito que era o alvo. O turno da noite de Ravi trincava "
                  "catorze conectores por semana. Seis semanas após a lição, trincou um. Se o problema "
                  "continuar, não só retreine. Olhe também o padrão e o processo. Que erros você deve "
                  "evitar?",
    },
    {
        "key": "p14", "num": 14, "title": "Common Mistakes",
        "points": [("Too much content → split it", "Conteúdo demais"),
                   ("Text only → add real photos", "Só texto"),
                   ("Signature only → demonstrate and observe", "Treinamento só por assinatura"),
                   ("Old version on the wall → revision control", "Versão antiga")],
        "example": "Ravi's first draft covered four topics. He split it into four lessons.",
        "example_cue": "O primeiro rascunho de Ravi",
        "script": "Cuidado com alguns erros clássicos. Conteúdo demais numa página? Divida. Só texto, sem "
                  "imagens? Use fotos reais. Treinamento só por assinatura? Demonstre, pergunte e observe. "
                  "Versão antiga ainda na parede? Use controle de revisão. Não checou se funcionou? "
                  "Acompanhe o defeito. E nunca use uma OPL para culpar alguém. O primeiro rascunho de Ravi "
                  "tinha quatro temas. Ele dividiu em quatro lições. Pronto para implantar as suas?",
    },
    {
        "key": "p15", "num": 15, "title": "Roadmap & Creator Checklist",
        "points": [("Plan template, numbering, approval", "Planeje o modelo"),
                   ("Pilot on the biggest defects or risks", "Teste algumas lições"),
                   ("Train the trainers, use at the gemba", "Treine supervisores"),
                   ("Measure the effect, build a library", "Meça o efeito")],
        "example": "Before release, ask: Is it correct? Is the point obvious?",
        "example_cue": "Antes de liberar qualquer lição",
        "script": "Implante em fases simples. Planeje o modelo, a numeração e o fluxo de aprovação. Teste "
                  "algumas lições nos maiores defeitos ou riscos de segurança. Treine supervisores e "
                  "operadores experientes para ensiná-las. Depois use-as nas reuniões de turno e no Gemba. "
                  "Meça o efeito e monte uma biblioteca controlada. Antes de liberar qualquer lição, "
                  "pergunte-se. Está correta? O ponto é óbvio? Ensine bem um ponto e mantenha-o atualizado.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "One thing", "icon": "check"}, {"label": "Minutes to learn", "icon": "clock"},
        {"label": "Visual", "icon": "camera"}, {"label": "At the workplace", "icon": "wrench"}]},
    "p02": {"type": "versus", "items": [
        {"label": "Replacing the SOP", "sub": "or cramming a big topic", "icon": "cross", "with": 0},
        {"label": "Beside the SOP", "sub": "Points to the exact step", "icon": "clipboard", "with": 2}]},
    "p03": {"type": "compare", "before": {"label": "Night shift", "value": 14}, "after": {"label": "Day shift", "value": 2},
            "unit": "cracked connectors a week", "note": "Same SOP, different know-how", "with": "example"},
    "p04": {"type": "icons", "items": [
        {"label": "Basic knowledge", "icon": "chip", "with": 0}, {"label": "Problem", "icon": "warning", "with": 1},
        {"label": "Improvement", "icon": "chartUp", "with": 2}, {"label": "Safety", "icon": "shield", "with": 3},
        {"label": "Quality", "icon": "check", "with": 3}, {"label": "Maintenance", "icon": "wrench", "with": 3}]},
    "p05": {"type": "icons", "items": [
        {"label": "Repeat defect solved", "icon": "check"}, {"label": "New product or jig", "icon": "box"},
        {"label": "Misunderstood step", "icon": "search"}, {"label": "Near miss, or a trick", "icon": "warning"}]},
    "p06": {"type": "doc", "items": [
        {"label": "OPL-012 · Connector insertion · Rev B", "icon": "label", "with": 0},
        {"label": "Key point: push until it clicks", "icon": "key", "with": 1},
        {"label": "", "icon": "goodbad", "with": 2},
        {"label": "Caution: never force it", "icon": "warning", "with": 2},
        {"label": "Owner · approved · trained", "icon": "person", "with": 3}]},
    "p07": {"type": "flow", "items": [
        {"label": "One learning objective", "icon": "search"},
        {"label": "Go to the gemba", "sub": "Verify the standard", "icon": "walk"},
        {"label": "Simple words, real photos", "icon": "camera"},
        {"label": "Check, then approve", "icon": "check", "tone": "good"}]},
    "p08": {"type": "icons", "items": [
        {"label": "Real photos, arrows", "icon": "camera", "with": 0},
        {"label": "Good and bad side by side", "icon": "shape", "with": 1},
        {"label": "Large text, space", "icon": "label", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Color only", "sub": "Not everyone sees it", "icon": "warning"},
            {"label": "Tick, cross + words", "sub": "Good / not good", "icon": "check"}]}},
    "p09": {"type": "flow", "items": [
        {"label": "Explain why it matters", "icon": "person"},
        {"label": "Show, demonstrate, compare", "icon": "camera"},
        {"label": "Ask, then let them try", "icon": "hand"},
        {"label": "A signature proves nothing", "icon": "cross", "tone": "bad"}]},
    "p10": {"type": "flow", "items": [
        {"label": "Boards", "sub": "AOI false call vs real defect", "icon": "chip"},
        {"label": "Assembly", "sub": "Screw sequence, connector locking", "icon": "screw"},
        {"label": "Test", "sub": "Firmware version check", "icon": "test"},
        {"label": "Packing", "sub": "Label and accessories", "icon": "label"}]},
    "p11": {"type": "icons", "items": [
        {"label": "Kaizen", "icon": "chartUp"}, {"label": "Poka Yoke", "icon": "key"},
        {"label": "5S + TPM", "icon": "tray"}, {"label": "Root cause", "icon": "search"}]},
    "p12": {"type": "flow", "items": [
        {"label": "Number, owner, approver", "icon": "label"},
        {"label": "Linked to its SOP", "icon": "clipboard"},
        {"label": "Reviewed on every change", "icon": "sequence"},
        {"label": "Old copies removed", "icon": "trash", "tone": "good"}]},
    "p13": {"type": "icons", "items": [
        {"label": "Changed behavior", "icon": "person", "with": 0},
        {"label": "A few questions", "icon": "search", "with": 1},
        {"label": "Watch, days later", "icon": "clock", "with": 2}],
        "then": {"type": "compare", "before": {"label": "Before", "value": 14}, "after": {"label": "6 weeks after", "value": 1},
                 "unit": "cracked connectors a week, night shift", "note": "The lesson changed behavior", "with": "example"}},
    "p14": {"type": "icons", "items": [
        {"label": "Too much?", "sub": "Split it", "icon": "stack"},
        {"label": "Text only?", "sub": "Add real photos", "icon": "camera"},
        {"label": "Signature only?", "sub": "Observe the work", "icon": "hand"},
        {"label": "Old version?", "sub": "Revision control", "icon": "sequence"}]},
    "p15": {"type": "steps", "items": [
        {"label": "Template + numbering", "with": 0}, {"label": "Pilot on big defects", "with": 1},
        {"label": "Train the trainers", "with": 2}, {"label": "Use at the gemba", "with": 2},
        {"label": "Measure the effect", "with": 3}, {"label": "Build a library", "with": 3}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "A draft OPL covers connector insertion, screw torque, label checks and ESD on one page. "
                    "What's the problem?",
        "options": ["It needs more text", "It has too many points — split it into separate OPLs",
                    "It should be in color only"],
        "correct": 1,
        "explanation": "An OPL teaches ONE point. Four topics on one page dilute the message — make four focused "
                       "OPLs instead.",
        "q_script": "Teste rápido. Um rascunho traz inserção do conector, torque do parafuso, checagem de "
                    "etiqueta e ESD, tudo numa página. Qual o problema? Pense um pouco.",
        "a_script": "Tem pontos demais. Uma One Point Lesson ensina uma coisa. Divida em quatro lições "
                    "focadas.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "Everyone signed the OPL two weeks ago, but the same defect is back. What should the "
                    "supervisor do FIRST?",
        "options": ["Make everyone sign it again", "Observe the work and check the standard, method and lesson",
                    "Blame the operators who signed", "Remove the OPL from the line"],
        "correct": 1,
        "explanation": "Signatures don't prove learning. Go and observe: is the method followed, is the standard "
                       "right, is the OPL clear? Then fix the cause.",
        "q_script": "Mais uma, agora um cenário. Todos assinaram a lição há duas semanas, mas o mesmo defeito "
                    "voltou. O que o supervisor deve fazer primeiro? Pense um pouco.",
        "a_script": "Vá observar o trabalho. Cheque o método, o padrão e a própria lição. Assinatura não "
                    "prova aprendizado, então ache a causa real.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
