"""why_why in Portuguese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Portuguese neural female voice (pt-BR-FranciscaNeural).

  bash tools/build_hindi.sh why_why_pt --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "ww_pt"
NAME = "why_why_pt"
LANG = "pt"
VOICE = "pt-BR-FranciscaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Portuguese script for the voice. Longest first.
SPOKEN = {
    "X-Matrix": "écs mêitrix",
    "Why-Why": "uái uái",
    "Pareto": "Paréto",
    "Gemba": "Guêmba",
    "5W2H": "cinco dáblio dois agá",
    "FMEA": "éfe ême é á",
    "HDMI": "agá dê ême i",
    "SOP": "ésse ó pê",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Vinte e um celulares falharam na carga no teste final. A primeira resposta veio rápido. "
    "Erro do operador. Dois dias depois, aconteceu de novo. Já viu isso? Nesta aula, você vai "
    "aprender a análise Why-Why, os famosos cinco porquês. Vai ver como ir além da resposta "
    "fácil, até uma causa que você prova e controla. Vamos seguir Neha, engenheira de "
    "qualidade numa linha de celulares, fazendo isso."
)
OUTRO_SCRIPT = (
    "Então, três coisas para lembrar. Comece com um problema preciso e proteja primeiro seu "
    "cliente. Apoie cada porquê com evidências e teste antes de chamar de causa raiz. E "
    "corrija como aconteceu e por que escapou. Sua ação desta semana. Pegue um defeito "
    "repetido e escreva a descrição 5W2H dele. Ótimo trabalho nesta aula. A seguir, você vai "
    "aprender o X-Matrix, ligando estratégia a ação."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Why-Why Is",
        "points": [("Ask why, again and again, with facts", "Análise Why-Why é perguntar"),
                   ("Five isn't a rule", "mas cinco não é regra"),
                   ("Stop at a cause you can prove & control", "Você para quando")],
        "example": "Charging failure is the symptom: connector seating, board damage, fixture contact or "
                   "tester setup could cause it.",
        "example_cue": "Na linha de Neha",
        "script": "A ideia central é esta. Análise Why-Why é perguntar por que um problema aconteceu, de "
                  "novo e de novo, com fatos em cada resposta. Chamam de cinco porquês, mas cinco não é "
                  "regra. Você para quando chega a uma causa que prova e controla. Na linha de Neha, a "
                  "falha de carga é o sintoma. Pode ser encaixe do conector, placa danificada, contato do "
                  "dispositivo ou ajuste do testador. Nada disso é causa raiz até ser testado. Então, como "
                  "isso se liga a outras ferramentas?",
    },
    {
        "key": "p02", "num": 2, "title": "Why-Why & Root Cause Analysis",
        "points": [("One tool inside root cause analysis", "O Why-Why é uma ferramenta"),
                   ("Go to the real place, see the real product", "Vá ao lugar real"),
                   ("What evidence supports this why?", "pergunte que evidência"),
                   ("Human action is a clue, not the answer", "E trate a ação humana")],
        "example": "Missing screws on an audio line: 'operator forgot' wasn't enough — the team checked the "
                   "feeder and sequence.",
        "example_cue": "Quando faltaram parafusos",
        "script": "O Why-Why é uma ferramenta dentro da análise de causa raiz. Espinha de peixe, gráficos "
                  "de Pareto e experimentos ficam ao lado. Funciona melhor numa cadeia clara de causa e "
                  "efeito. Vá ao lugar real e olhe o produto real. Em cada etapa, pergunte que evidência "
                  "apoia esse porquê. E trate a ação humana como pista, não como resposta final. Quando "
                  "faltaram parafusos numa linha de áudio, o operador esqueceu não bastou. A equipe checou "
                  "o alimentador e a sequência. Então, por onde começar?",
    },
    {
        "key": "p03", "num": 3, "title": "Step 1: Define with 5W2H",
        "points": [("A sharp problem statement", "Comece com uma descrição precisa"),
                   ("5W2H: what, where, when, how found, how many", "Use o 5W2H"),
                   ("Include the last known good", "Inclua a última condição boa")],
        "example": "Line 2: 21 of 700 phones (3%) failed charging after the 11:00 fixture change; the shift "
                   "before ran under 0.5%.",
        "example_cue": "Na Linha dois",
        "script": "Comece com uma descrição precisa do problema. Problema vago gera resposta vaga. Use o "
                  "5W2H. O que falhou, onde, quando, como foi achado e quantos. Inclua a última condição "
                  "boa conhecida. Eis a descrição de Neha. Na Linha dois, vinte e um de setecentos "
                  "celulares falharam na carga. São três por cento, logo após uma troca de dispositivo às "
                  "onze horas. O turno anterior ficou abaixo de meio por cento. Veja quanto isso já diz. "
                  "Mas e os celulares já montados?",
    },
    {
        "key": "p04", "num": 4, "title": "Step 2: Contain First",
        "points": [("Protect your customer first", "proteja seu cliente"),
                   ("Find the last known good point", "Ache o último ponto bom"),
                   ("Hold stock physically and in the system", "Segure esse estoque"),
                   ("Reconcile every unit", "Depois concilie cada unidade")],
        "example": "Sorting 100% protects the customer — it doesn't prove you've removed the cause.",
        "example_cue": "Inspecionar cem por cento",
        "script": "Antes de analisar, proteja seu cliente. A contenção limita o risco enquanto a "
                  "investigação corre. Ache o último ponto bom conhecido e cada série ou lote feito desde "
                  "então. Segure esse estoque fisicamente, e no sistema também. Depois concilie cada "
                  "unidade. Triada, reprovada, retrabalhada, liberada ou pendente. Neha segurou cada "
                  "celular feito desde a troca do dispositivo. Mas atenção a uma armadilha. Inspecionar cem "
                  "por cento protege o cliente. Não prova que você eliminou a causa. E agora?",
    },
    {
        "key": "p05", "num": 5, "title": "Step 3: Facts at the Gemba",
        "points": [("Compare failed vs known-good units", "compare unidades com falha"),
                   ("Check settings, fixtures, versions, lots", "Confira ajustes"),
                   ("Preserve evidence before adjusting", "Preserve as evidências"),
                   ("Saw · source · might mean", "Mantenha três colunas")],
        "example": "Neha photographed and labeled each failed phone by serial, then pulled the tester and "
                   "maintenance logs.",
        "example_cue": "Neha fotografou",
        "script": "Sua análise só é tão boa quanto suas evidências. Vá ao Gemba e compare unidades com "
                  "falha com unidades boas. Confira ajustes, dispositivos, calibração, versões de software "
                  "e lotes de fornecedor. Preserve as evidências antes que alguém ajuste algo. Neha "
                  "fotografou e etiquetou cada celular com falha pelo número de série. Depois puxou os logs "
                  "do testador e os registros de manutenção. Mantenha três colunas. O que viu, de onde veio "
                  "e o que pode significar. Agora você pode perguntar por quê.",
    },
    {
        "key": "p06", "num": 6, "title": "Step 4: Build the Chain",
        "points": [("Start from the observed event", "Escreva o evento observado"),
                   ("Each arrow is a claim you can check", "Cada seta é uma afirmação"),
                   ("Facts, not 'carelessness'", "Use fatos específicos"),
                   ("Branch when causes combine", "Abra ramos na cadeia")],
        "example": "Wrong carton label → old print job → software allowed it → printer not linked to the "
                   "scanned product.",
        "example_cue": "Uma etiqueta errada na caixa",
        "script": "Escreva o evento observado no topo. Pergunte por que aconteceu. Depois, por que essa "
                  "condição existia. Cada seta é uma afirmação que você deve poder checar. Pergunte por que "
                  "o defeito ocorreu, nunca quem culpar. Use fatos específicos, não rótulos como descuido. "
                  "Um exemplo da embalagem. Uma etiqueta errada na caixa vinha de uma impressão antiga. O "
                  "software permitiu, porque a impressora não estava ligada ao produto escaneado. Abra "
                  "ramos na cadeia se mais de uma causa contribuiu.",
    },
    {
        "key": "p07", "num": 7, "title": "Occurrence, Escape & System",
        "points": [("Occurrence: how the defect was made", "A causa de ocorrência"),
                   ("Escape: why nobody caught it", "A causa de escape"),
                   ("System: why controls missed the risk", "E a causa de sistema"),
                   ("Each needs its own fix", "Cada uma precisa")],
        "example": "Fixture allows partial battery seating (occurrence); final test missed intermittent "
                   "contact (escape).",
        "example_cue": "Na linha de Neha",
        "script": "Uma análise completa costuma ter mais de uma cadeia. A causa de ocorrência explica como "
                  "o defeito foi feito. A causa de escape explica por que ninguém o pegou. E a causa de "
                  "sistema explica por que seus controles não viram o risco desde o início. Na linha de "
                  "Neha, um dispositivo permitia encaixe parcial da bateria. Isso é ocorrência. O teste "
                  "final não checava contato intermitente. Isso é escape. Cada uma precisa da sua correção. "
                  "Mas e se houver muitas causas possíveis?",
    },
    {
        "key": "p08", "num": 8, "title": "Fishbone & Pareto",
        "points": [("Fishbone: 6 cause groups", "A espinha de peixe agrupa"),
                   ("Pareto: rank by frequency", "O gráfico de Pareto ordena"),
                   ("Rare safety risks still matter", "Mas um risco raro de segurança"),
                   ("A fishbone is guesses, not proof", "a espinha de peixe é uma lista")],
        "example": "Neha's top two defect types made up 65% of the total — that's where she focused first.",
        "example_cue": "Os dois principais tipos",
        "script": "Quando há muitas causas possíveis, comece amplo. A espinha de peixe agrupa ideias em "
                  "pessoas, máquina, método, material, medição e ambiente. O gráfico de Pareto ordena "
                  "defeitos pela frequência. Os dois principais tipos de defeito de Neha davam sessenta e "
                  "cinco por cento do total. Ela focou ali primeiro. Mas um risco raro de segurança ainda "
                  "importa, mesmo com contagem baixa. E lembre, a espinha de peixe é uma lista de palpites, "
                  "não prova. Então, como provar uma causa?",
    },
    {
        "key": "p09", "num": 9, "title": "Prove the Cause",
        "points": [("Predict what should change", "Antes do teste"),
                   ("Keep other factors fixed", "Mantenha outros fatores fixos"),
                   ("Test good and bad, across shifts", "Teste condições boas e ruins")],
        "example": "Good vs worn fixture pins, with the same parts: the failures followed the worn pins.",
        "example_cue": "Neha suspeitou",
        "script": "Uma cadeia lógica não basta. Você precisa testá-la. Antes do teste, anote o que deve "
                  "mudar se sua causa for verdadeira. Mantenha outros fatores fixos, como lote de material "
                  "e versão do programa. Teste condições boas e ruins, em vários turnos. Neha suspeitou de "
                  "um pino gasto no dispositivo. Testou pinos bons e gastos, com as mesmas peças. As falhas "
                  "seguiram os pinos gastos. O que provaria que ela errou? Falhas que ficassem com os pinos "
                  "bons.",
    },
    {
        "key": "p10", "num": 10, "title": "Corrective Action & Poka Yoke",
        "points": [("Fix the cause, not the symptom", "Agora corrija a causa"),
                   ("Engineered prevention beats reminders", "Prevenção projetada"),
                   ("Fix occurrence + independent escape check", "Corrija a ocorrência"),
                   ("Update FMEA, SOP, training", "Depois atualize FMEA")],
        "example": "Wrong audio labels: the printer now needs a matching serial scan first. Retraining "
                   "relies on memory.",
        "example_cue": "Para etiquetas erradas",
        "script": "Agora corrija a causa, não só o sintoma. Prevenção projetada vence lembretes. Pense em "
                  "dispositivos com chave, travas de código de barras e sensores de presença. Corrija a "
                  "ocorrência e some uma checagem independente para o escape. Depois atualize FMEA, SOP e "
                  "treinamento. Para etiquetas erradas em aparelhos de áudio, a impressora agora exige "
                  "antes escanear a série certa. Por que retreinar costuma ser fraco? Porque depende da "
                  "memória, e a memória falha. Como saber se funcionou?",
    },
    {
        "key": "p11", "num": 11, "title": "Verify & Close",
        "points": [("Finished ≠ proven", "Concluir uma ação"),
                   ("Challenge: good, bad, boundary samples", "Desafie o novo controle"),
                   ("Watch recurrence and yield", "Acompanhe recorrência"),
                   ("No new downtime or false rejects", "Confira se não criou")],
        "example": "Neha's closure rule: zero repeats over 10 production days, challenge tests passed, every "
                   "suspect unit accounted for.",
        "example_cue": "Neha definiu uma regra de fechamento",
        "script": "Concluir uma ação não é provar que ela funciona. Desafie o novo controle com amostras "
                  "boas, ruins e de limite. Acompanhe recorrência e rendimento de primeira passagem em "
                  "turnos, modelos e trocas. Confira se não criou nova parada ou falsas rejeições. Neha "
                  "definiu uma regra de fechamento com a fábrica. Zero repetições em dez dias de produção, "
                  "testes de desafio aprovados e cada unidade suspeita contabilizada. Sua fábrica deve "
                  "definir a própria regra. Depois a Qualidade aprova.",
    },
    {
        "key": "p12", "num": 12, "title": "Why-Why KPIs",
        "points": [("Measure speed and results", "Meça velocidade e resultados"),
                   ("Leading: fast containment, verified actions", "Indicadores de tendência"),
                   ("Lagging: defect rate, recurrence", "Indicadores de resultado"),
                   ("Keep definitions stable", "Mantenha as definições estáveis")],
        "example": "50 → 15 defects = a 70% drop. ₹1.2 lakh cost, ₹30,000 saved a month = 4-month payback.",
        "example_cue": "Os defeitos de Neha caíram",
        "script": "Meça velocidade e resultados. Indicadores de tendência incluem contenção rápida e ações "
                  "verificadas. Indicadores de resultado incluem taxa de defeitos e recorrência. Mantenha "
                  "as definições estáveis, para ninguém melhorar um número mudando-o. Os defeitos de Neha "
                  "caíram de cinquenta para quinze, no mesmo volume. Queda de setenta por cento. A correção "
                  "custou um vírgula dois lakh de rúpias e economiza trinta mil por mês. Se paga em quatro "
                  "meses. Qual desses sua equipe acompanha hoje?",
    },
    {
        "key": "p13", "num": 13, "title": "Case Study: Charging Failure",
        "points": [("Phone or tester? Test that first", "A falha estava no celular"),
                   ("Retested on a second tester: still failed", "Ela retestou os celulares com falha"),
                   ("Worn pin on the assembly fixture", "O conector da bateria ficou"),
                   ("Fix: new pins, life limits, setup check", "A correção foi")],
        "example": "The failed phones failed again on a second tester: the phones really were faulty.",
        "example_cue": "Falharam lá também",
        "script": "Veja como o caso de Neha fechou. A falha estava no celular ou no testador? Ela retestou "
                  "os celulares com falha num segundo testador. Falharam lá também, então os celulares eram "
                  "mesmo defeituosos. A cadeia foi assim. O conector da bateria ficou meio encaixado, "
                  "porque um pino de mola gasto no novo dispositivo de montagem não o empurrava até o fim. "
                  "Estava gasto porque não havia intervalo de troca. A correção foi pinos novos, limites de "
                  "vida e uma checagem de setup. Você teria checado o testador primeiro?",
    },
    {
        "key": "p14", "num": 14, "title": "Set-Top Box & Audio",
        "points": [("Different products, different evidence", "Produtos diferentes pedem"),
                   ("Set-top box: HDMI soldering, firmware, tester", "Num decodificador sem imagem"),
                   ("Audio: trace kit, packing sequence, scans", "Num aparelho de áudio"),
                   ("Deploy proven fixes to similar lines", "Provada a correção")],
        "example": "Missing remote: the kit skipped it, then the carton closed without a remote scan.",
        "example_cue": "O kit pulou o controle",
        "script": "Produtos diferentes pedem evidências diferentes. Num decodificador sem imagem, cheque a "
                  "solda do HDMI, o firmware e os ajustes do testador. E pergunte por que a checagem de "
                  "imagem no fim da linha falhou. Num aparelho de áudio sem o controle remoto, rastreie o "
                  "kit, a sequência de embalagem e os escaneamentos. O kit pulou o controle. Depois a caixa "
                  "fechou sem escanear o controle. Provada a correção, leve-a também a linhas parecidas. "
                  "Pronto para o plano de implantação?",
    },
    {
        "key": "p15", "num": 15, "title": "90-Day Deployment",
        "points": [("Pilot line + a few facilitators", "Comece com uma linha piloto"),
                   ("Days 1–30: triggers, roles, templates", "Nos primeiros trinta dias"),
                   ("Days 31–60: investigate, test hypotheses", "Nos trinta seguintes"),
                   ("Days 61–90: challenge, update, spread", "Nos últimos trinta")],
        "example": "Audit for real samples and verified links — not neat forms.",
        "example_cue": "Audite por amostras reais",
        "script": "Faça do Why-Why parte da gestão diária. Comece com uma linha piloto de alto risco e "
                  "treine alguns facilitadores. Nos primeiros trinta dias, defina gatilhos, papéis e "
                  "modelos. Nos trinta seguintes, faça investigações reais e teste suas hipóteses. Nos "
                  "últimos trinta, desafie as correções, atualize os controles e espalhe as lições. Audite "
                  "por amostras reais e ligações verificadas, não formulários bonitos. Lembre, pergunte por "
                  "quê até provar a causa. Depois torne a repetição impossível.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "flow", "items": [
        {"label": "Why?", "sub": "Backed by a fact", "icon": "search", "with": 0},
        {"label": "Why again?", "sub": "Five isn't a rule", "icon": "count", "with": 1},
        {"label": "A cause you can prove & control", "icon": "key", "tone": "good", "with": 2}],
        "then": {"type": "icons", "with": "example", "items": [
            {"label": "Connector seating", "icon": "pin", "with": "example"},
            {"label": "Board damage", "icon": "chip", "with": "example"},
            {"label": "Fixture contact", "icon": "wrench", "with": "example"},
            {"label": "Tester setup", "icon": "test", "with": "example"}]}},
    "p02": {"type": "icons", "items": [
        {"label": "Why-Why", "sub": "One tool of many", "icon": "search", "tone": "good", "with": 0},
        {"label": "Real place, real product", "icon": "walk", "with": 1},
        {"label": "Evidence for every why", "icon": "clipboard", "with": 2},
        {"label": "People are a clue", "icon": "person", "with": 3}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Operator forgot", "sub": "Not enough", "icon": "person", "with": "example"},
            {"label": "Check the feeder and sequence", "sub": "Facts", "icon": "search", "with": "example"}]}},
    "p03": {"type": "doc", "items": [
        {"label": "Problem statement · Line 2", "icon": "label", "with": 0},
        {"label": "What: charging failure at final test", "icon": "power", "with": 1},
        {"label": "When: after the 11:00 fixture change", "icon": "clock", "with": 1},
        {"label": "How many: 21 of 700 phones (3%)", "icon": "count", "with": 1},
        {"label": "Last known good: under 0.5%", "icon": "check", "with": 2}]},
    "p04": {"type": "flow", "items": [
        {"label": "Protect the customer", "icon": "shield", "with": 0},
        {"label": "Find the last known good", "icon": "search", "with": 1},
        {"label": "Hold stock: floor and system", "icon": "lock", "with": 2},
        {"label": "Reconcile every unit", "icon": "count", "tone": "good", "with": 3}]},
    "p05": {"type": "icons", "items": [
        {"label": "Failed vs known-good", "icon": "scale", "with": 0},
        {"label": "Settings, versions, lots", "icon": "gear", "with": 1},
        {"label": "Preserve the evidence", "icon": "camera", "with": 2},
        {"label": "Saw · source · meaning", "icon": "clipboard", "with": 3}]},
    "p06": {"type": "icons", "items": [
        {"label": "Start from the event", "icon": "search", "with": 0},
        {"label": "Each arrow: a claim to check", "icon": "check", "with": 1},
        {"label": "Facts, not labels", "icon": "cross", "tone": "bad", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Wrong carton label", "icon": "label", "tone": "bad", "with": "example"},
            {"label": "Old print job", "icon": "sequence", "with": "example"},
            {"label": "Software allowed it", "icon": "chip", "with": "example"},
            {"label": "Printer not linked to the scan", "icon": "barcode", "tone": "good", "with": "example"}]}},
    "p07": {"type": "icons", "items": [
        {"label": "Occurrence", "sub": "How it was made", "icon": "wrench", "with": 0},
        {"label": "Escape", "sub": "Why nobody caught it", "icon": "search", "with": 1},
        {"label": "System", "sub": "Why controls missed it", "icon": "gear", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Fixture allows partial seating", "sub": "Occurrence", "icon": "pin", "tone": "bad", "with": "example"},
            {"label": "Final test misses intermittent contact", "sub": "Escape", "icon": "test", "tone": "bad", "with": "example"},
            {"label": "A fix for each", "icon": "check", "tone": "good", "with": 3}]}},
    "p08": {"type": "icons", "items": [
        {"label": "Fishbone: 6 groups", "icon": "gear", "with": 0},
        {"label": "Pareto: rank by count", "icon": "chartUp", "with": 1},
        {"label": "Rare safety risks", "icon": "warning", "tone": "bad", "with": 2},
        {"label": "Guesses, not proof", "icon": "search", "with": 3}],
        "then": {"type": "bars", "label": "", "note": "Top two = 65% of defects", "with": "example", "items": [
            {"label": "Type 1", "value": 40, "tone": "bad", "with": "example"},
            {"label": "Type 2", "value": 25, "tone": "bad", "with": "example"},
            {"label": "Type 3", "value": 15, "with": "example"},
            {"label": "Type 4", "value": 12, "with": "example"},
            {"label": "Other", "value": 8, "with": "example"}]}},
    "p09": {"type": "steps", "items": [
        {"label": "Predict the change", "with": 0}, {"label": "Fix other factors", "with": 1},
        {"label": "Test good and bad", "with": 2}, {"label": "Across shifts", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Worn pins", "sub": "Failures followed", "icon": "pin", "with": "example"},
            {"label": "Good pins", "sub": "Same parts passed", "icon": "check", "with": "example"}]}},
    "p10": {"type": "ladder", "top": "STRONGEST", "bottom": "WEAKEST", "items": [
        {"label": "Keyed fixture, interlock", "icon": "key", "with": 1},
        {"label": "Presence sensor", "icon": "sensor", "with": 1},
        {"label": "Independent escape check", "icon": "search", "with": 2},
        {"label": "Retraining, reminders", "icon": "warning", "tone": "bad", "with": "example"}]},
    "p11": {"type": "icons", "items": [
        {"label": "Known-good", "icon": "check", "tone": "good", "with": 1},
        {"label": "Known-bad", "icon": "cross", "tone": "bad", "with": 1},
        {"label": "Boundary samples", "icon": "scale", "with": 1},
        {"label": "Recurrence and yield", "icon": "chartUp", "with": 2}],
        "then": {"type": "doc", "with": "example", "items": [
            {"label": "Closure rule · Line 2", "icon": "label", "with": "example"},
            {"label": "Zero repeats in 10 production days", "icon": "calendar", "with": "example"},
            {"label": "Challenge tests passed", "icon": "test", "with": "example"},
            {"label": "Every suspect unit accounted for", "icon": "count", "with": "example"},
            {"label": "Quality signs it off", "icon": "person", "with": "example"}]}},
    "p12": {"type": "icons", "items": [
        {"label": "Speed and results", "icon": "clock", "with": 0},
        {"label": "Leading: fast containment", "icon": "shield", "with": 1},
        {"label": "Lagging: defects, repeats", "icon": "chartDown", "with": 2},
        {"label": "Stable definitions", "icon": "scale", "with": 3}],
        "then": {"type": "compare", "before": {"label": "Before", "value": 50}, "after": {"label": "After", "value": 15},
                 "unit": "charging defects, same volume", "note": "A 70% drop · 4-month payback", "with": "example"}},
    "p13": {"type": "flow", "items": [
        {"label": "Phone or tester?", "icon": "search", "with": 0},
        {"label": "Second tester: still failed", "icon": "test", "with": 1},
        {"label": "Worn assembly-fixture pin, no replacement interval", "icon": "pin", "tone": "bad", "with": 2},
        {"label": "New pins, life limits, setup check", "icon": "check", "tone": "good", "with": 3}]},
    "p14": {"type": "icons", "items": [
        {"label": "Set-top box", "sub": "HDMI, firmware, tester", "icon": "chip", "with": 1},
        {"label": "Audio device", "sub": "Kit, sequence, scans", "icon": "wave", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Kit skipped the remote", "icon": "tray", "tone": "bad", "with": "example"},
            {"label": "Carton closed, no remote scan", "icon": "box", "tone": "bad", "with": "example"},
            {"label": "Spread the proven fix", "icon": "sequence", "tone": "good", "with": 3}]}},
    "p15": {"type": "timeline", "items": [
        {"label": "Triggers, roles, templates", "sub": "Days 1–30", "icon": "clipboard", "with": 1},
        {"label": "Investigate, test hypotheses", "sub": "31–60", "icon": "search", "with": 2},
        {"label": "Challenge, update, spread", "sub": "61–90", "icon": "chartUp", "with": 3}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p07",
        "question": "Final test didn't detect a half-seated battery connector. What kind of cause is that?",
        "options": ["Occurrence cause", "Escape cause", "System cause"],
        "correct": 1,
        "explanation": "The defect was made earlier (occurrence). The escape cause explains why the detection "
                       "barrier — here, final test — didn't catch it.",
        "q_script": "Teste rápido. O teste final não detectou um conector de bateria meio encaixado. Que tipo "
                    "de causa é essa? Pense uns segundos.",
        "a_script": "É uma causa de escape. O defeito foi feito antes. O escape explica por que nossas "
                    "checagens não o pegaram.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "30 cartons got wrong labels and someone says “operator error”. What should the team do "
                    "FIRST?",
        "options": ["Retrain the operator and close it", "Contain suspect cartons, then ask why the process allowed it",
                    "Put a reminder sign at packing"],
        "correct": 1,
        "explanation": "Contain first, then find why the process allowed a wrong label at all. Retraining or a "
                       "sign relies on memory, so it rarely stops a repeat.",
        "q_script": "Mais uma, agora um cenário. Trinta caixas receberam etiquetas erradas, e alguém diz erro "
                    "do operador. O que a equipe deve fazer primeiro? Pense um pouco.",
        "a_script": "Contenha primeiro as caixas suspeitas. Depois pergunte por que o processo permitiu a "
                    "etiqueta errada. Treino ou aviso dependem da memória, e o erro costuma voltar.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
