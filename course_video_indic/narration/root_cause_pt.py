"""root_cause in Portuguese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Portuguese neural female voice (pt-BR-FranciscaNeural).

  bash tools/build_hindi.sh root_cause_pt --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "rc_pt"
NAME = "root_cause_pt"
LANG = "pt"
VOICE = "pt-BR-FranciscaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Portuguese script for the voice. Longest first.
SPOKEN = {
    "Root Cause Analysis": "rút cóz análisis",
    "Skill Training Matrix": "squíl trêinin mêitrix",
    "Poka Yoke": "Pôca Iôque",
    "Ishikawa": "Ishicáua",
    "Pareto": "Paréto",
    "5W2H": "cinco dáblio dois agá",
    "QRQC": "quê érre quê cê",
    "FMEA": "éfe ême é á",
    "RCA": "érre cê á",
    "DOE": "dê ó é",
    "MES": "ême é ésse",
    "SOP": "ésse ó pê",
    "SKU": "ésse cá u",
    "AOI": "á ó i",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Trinta e seis câmeras falharam no teste de foco numa manhã. Em uma hora, três pessoas "
    "tinham três respostas. O dispositivo. A lente. O testador. Quem tinha razão? Nesta aula, "
    "você vai aprender Root Cause Analysis. Vai ver como ir do sintoma a uma causa que você "
    "prova, e acabar com ela de vez. Vamos seguir Lakshmi, engenheira de qualidade numa "
    "fábrica de câmeras."
)
OUTRO_SCRIPT = (
    "Então, três coisas para lembrar. Defina o problema com clareza e proteja o cliente "
    "primeiro. Trate toda causa como hipótese até um teste provar. E corrija por que "
    "aconteceu e por que escapou. Sua ação desta semana. Pegue um problema fechado e veja se "
    "a causa raiz foi mesmo testada. Ótimo trabalho nesta aula. A seguir, você vai aprender o "
    "Skill Training Matrix."
)

# One story thread: Lakshmi's network-camera plant. Line 3: 36 of 1,200 units fail
# focus after the 10:00 changeover (3.0% vs 0.5% baseline); Line 2 has no failures.
# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What RCA Is",
        "points": [("Symptom: what you observe", "O sintoma é"),
                   ("Mechanism: how it happened", "O mecanismo é"),
                   ("Root cause: controllable, with evidence", "A causa raiz é")],
        "example": "Blurry image = the symptom. A wrong spacer might be the cause — not confirmed until it's "
                   "tested.",
        "example_cue": "Na linha de Lakshmi",
        "script": "A ideia central é esta. Root Cause Analysis é uma investigação baseada em evidências "
                  "sobre por que algo deu errado. Ela separa três coisas. O sintoma é o que você observa. O "
                  "mecanismo é como aconteceu. A causa raiz é uma condição que você controla, com "
                  "evidência. Na linha de Lakshmi, uma imagem borrada é o sintoma. Um espaçador errado pode "
                  "ser a causa. Mas nada está confirmado até ser testado. Onde isso se encaixa?",
    },
    {
        "key": "p02", "num": 2, "title": "RCA in the Quality System",
        "points": [("Detect a deviation", "Primeiro, você detecta"),
                   ("Contain to protect the customer", "Depois você o contém"),
                   ("Investigate with real data", "Em seguida, investiga"),
                   ("Correct, then verify over time", "Corrige as causas verificadas")],
        "example": "A successful sort protects the customer — it doesn't prove the cause is gone.",
        "example_cue": "Uma seleção bem-feita protege",
        "script": "A RCA é um elo de um ciclo fechado. Primeiro, você detecta um desvio. Depois você o "
                  "contém, para proteger o cliente. Em seguida, investiga com dados reais. Corrige as "
                  "causas verificadas e confirma o resultado ao longo do tempo. Ela anda junto com o QRQC, "
                  "o FMEA, os planos de controle e o Poka Yoke. E um ponto-chave. Uma seleção bem-feita "
                  "protege o cliente. Mas prova que a causa sumiu? De jeito nenhum.",
    },
    {
        "key": "p03", "num": 3, "title": "Define: 5W2H & Is / Is Not",
        "points": [("Sharp, measurable problem", "começa com um problema claro"),
                   ("5W2H captures the facts", "Use o 5W2H"),
                   ("Is / Is Not: where it occurs, and doesn't", "chamada É, Não É")],
        "example": "Line 3: 36 of 1,200 cameras failed focus after the 10:00 changeover. Line 2, another "
                   "fixture: none.",
        "example_cue": "A descrição de Lakshmi era clara",
        "script": "Toda boa RCA começa com um problema claro e mensurável. Use o 5W2H para registrar os "
                  "fatos. Depois faça uma comparação poderosa, chamada É, Não É. Onde o problema ocorre, e "
                  "onde não ocorre? A descrição de Lakshmi era clara. Na Linha três, trinta e seis de mil e "
                  "duzentas câmeras falharam no foco. Começou após a troca das dez horas. A Linha dois, com "
                  "outro dispositivo, não teve nenhuma. O que essa comparação diz?",
    },
    {
        "key": "p04", "num": 4, "title": "Evidence & Traceability",
        "points": [("Gather evidence before changing settings", "reúna as evidências"),
                   ("Keep failed and known-good samples", "Guarde as peças falhadas"),
                   ("Pull MES records, test logs, alarms", "Puxe os registros do MES"),
                   ("Record every recent change", "Registre toda mudança recente"),
                   ("Check gauge calibration", "E confirme a calibração")],
        "example": "Lakshmi bagged ten failed and ten good cameras before anyone touched the fixture.",
        "example_cue": "Lakshmi separou dez",
        "script": "Aponta para a troca. Mas antes, reúna as evidências, antes que alguém mexa num ajuste. "
                  "Guarde as peças falhadas e amostras boas. Puxe os registros do MES, os logs de teste e "
                  "os alarmes da máquina. Registre toda mudança recente, de ferramental, firmware, receita "
                  "e lote. E confirme a calibração dos instrumentos antes de confiar em diferenças "
                  "pequenas. Lakshmi separou dez câmeras falhadas e dez boas. Com suas evidências, outro "
                  "engenheiro repetiria o que você achou?",
    },
    {
        "key": "p05", "num": 5, "title": "Pareto: Pick Your Battle",
        "points": [("Rank by count, cost or risk", "Classifique os tipos de defeito"),
                   ("Sort and add the running %", "Ordene e some"),
                   ("Split the top one by shift, station, supplier", "Depois divida o maior"),
                   ("Severe risks jump the queue", "Um risco grave de segurança")],
        "example": "Wrong PCB 40 · missing screw 25 · focus 20 · label 10 · other 5 → top three = 85%.",
        "example_cue": "Na linha de Lakshmi, três",
        "script": "Com muitos problemas, o Pareto ajuda. Classifique os tipos de defeito por quantidade, "
                  "custo ou risco. Ordene e some o percentual acumulado. Muitas vezes, poucas causas geram "
                  "quase toda a perda. Na linha de Lakshmi, três tipos de defeito somavam oitenta e cinco "
                  "por cento. Depois divida o maior por turno, posto ou fornecedor. Mas um alerta. Um risco "
                  "grave de segurança ou cliente fura a fila, qualquer que seja a posição. Como aprofundar?",
    },
    {
        "key": "p06", "num": 6, "title": "5 Why: Test the Chain",
        "points": [("Five isn't a rule", "Cinco não é regra"),
                   ("Evidence for every link", "Cada elo precisa de evidência"),
                   ("Branch when there's more than one cause", "Abra ramos quando"),
                   ("Never stop at 'operator error'", "nunca pare em erro do operador")],
        "example": "Missing screw → cycle finished without confirming it → torque signal not linked to MES.",
        "example_cue": "Um parafuso faltando",
        "script": "Use os cinco porquês como uma cadeia de afirmações a conferir. Cinco não é regra. Cada "
                  "elo precisa de evidência. Abra ramos quando houver mais de uma causa. E nunca pare em "
                  "erro do operador ou falta de treino. Pergunte o que no projeto do trabalho permitiu. Um "
                  "parafuso faltando. O posto deixou o ciclo fechar sem confirmar o parafuso. Por quê? O "
                  "sinal de torque não estava ligado ao MES. Uma história plausível não é prova. Você "
                  "conferiu os logs?",
    },
    {
        "key": "p07", "num": 7, "title": "Fishbone & the 6M",
        "points": [("Fishbone = Ishikawa diagram", "A espinha de peixe, ou diagrama de Ishikawa"),
                   ("People · machine · method", "Pessoas, máquina, método"),
                   ("Material · measurement · environment", "material, medição e meio ambiente"),
                   ("It doesn't prove which cause is true", "A espinha de peixe não prova")],
        "example": "Lakshmi's fishbone: fixture wear, wrong recipe, lens tolerance, tester repeatability, "
                   "handling, heat.",
        "example_cue": "A equipe de Lakshmi preencheu",
        "script": "A espinha de peixe, ou diagrama de Ishikawa, organiza suas ideias. Tem seis ramos. "
                  "Pessoas, máquina, método, material, medição e meio ambiente. A equipe de Lakshmi "
                  "preencheu. Desgaste do dispositivo, receita errada, tolerância da lente, repetibilidade "
                  "do testador, manuseio e calor. Uma ótima lista de suspeitos. Mas o ponto-chave é este. A "
                  "espinha de peixe não prova qual causa é a real. Para cada ramo, você escreve o teste que "
                  "a confirma ou descarta. O que mudou?",
    },
    {
        "key": "p08", "num": 8, "title": "Change Analysis & Fault Trees",
        "points": [("Change analysis: failing vs last stable", "Isso é análise de mudanças"),
                   ("Fault tree: work back with AND / OR", "use uma árvore de falhas"),
                   ("Together ≠ cause", "Duas coisas acontecerem juntas")],
        "example": "No picture escapes only if the firmware is wrong AND the interlock is missing.",
        "example_cue": "Um gravador de vídeo escapa",
        "script": "Isso é análise de mudanças. Você compara a condição com falha com a última estável, e "
                  "lista cada mudança entre elas. Para problemas complexos, use uma árvore de falhas. Ela "
                  "parte da falha para trás, com lógica e, ou. Um gravador de vídeo escapa sem imagem só se "
                  "o firmware estiver errado e faltar o intertravamento. Mas cuidado. Duas coisas "
                  "acontecerem juntas não quer dizer que uma causou a outra. Então, como provar?",
    },
    {
        "key": "p09", "num": 9, "title": "Test Your Hypothesis",
        "points": [("Write a prediction", "Escreva uma previsão"),
                   ("One factor at a time, or a DOE", "Mude um fator"),
                   ("Enough samples, repeated", "Use amostras suficientes"),
                   ("Check the gauge first", "ela conferiu o instrumento primeiro")],
        "example": "Approved vs suspect spacers, with the same camera, recipe and room.",
        "example_cue": "Lakshmi comparou espaçadores aprovados",
        "script": "Escreva uma previsão. Se o espaçador está errado, as falhas de foco devem subir. Depois "
                  "teste. Mude um fator por vez, ou use um experimento planejado, chamado DOE, quando os "
                  "fatores interagem. Use amostras suficientes e repita o teste. Lakshmi comparou "
                  "espaçadores aprovados e suspeitos, com a mesma câmera, receita e sala. E ela conferiu o "
                  "instrumento primeiro. Se a medição varia muito, até uma diferença real se esconde. "
                  "Pronto para a solução?",
    },
    {
        "key": "p10", "num": 10, "title": "Contain vs Correct vs Prevent",
        "points": [("Contain: protect the customer now", "A contenção protege"),
                   ("Correct: remove the verified cause", "A ação corretiva elimina"),
                   ("Prevent: spread to similar lines", "E a ação preventiva"),
                   ("Fix the escape cause too", "Corrija também a causa do escape")],
        "example": "Wrong board: scan the held stock → add an MES match → copy it to other variants.",
        "example_cue": "Para uma placa errada",
        "script": "Separe três ações. A contenção protege o cliente agora. A ação corretiva elimina a causa "
                  "verificada. E a ação preventiva leva a lição a linhas parecidas. Corrija também a causa "
                  "do escape, com um intertravamento ou um teste de presença. Para uma placa errada, você "
                  "verifica o estoque retido. Depois cria uma checagem no MES e copia para outras "
                  "variantes. Uma regra. Nunca libere estoque retido só porque a solução foi pedida. Como "
                  "fazer isso durar?",
    },
    {
        "key": "p11", "num": 11, "title": "Link to FMEA & Poka Yoke",
        "points": [("Link each cause to a failure mode", "Ligue cada causa confirmada"),
                   ("Update the control plan", "Atualize o plano de controle"),
                   ("Validate Poka Yoke: good, bad, borderline", "Valide todo Poka Yoke"),
                   ("Update SOP, training, audits", "Depois atualize o SOP")],
        "example": "Ask: does the new control prevent the error, detect it, or only make it visible?",
        "example_cue": "O novo controle evita",
        "script": "Leve o que aprendeu de volta ao sistema. Ligue cada causa confirmada a um modo de falha "
                  "no FMEA, e reavalie o risco. Atualize o plano de controle, com o método, a reação e o "
                  "responsável. Valide todo Poka Yoke com peças boas, ruins e no limite. Depois atualize o "
                  "SOP, o treinamento e as perguntas de auditoria. Pergunte a si mesmo. O novo controle "
                  "evita o erro, detecta, ou só o torna visível?",
    },
    {
        "key": "p12", "num": 12, "title": "RCA Metrics",
        "points": [("Don't count closed forms as success", "Não declare sucesso"),
                   ("Defect rate ≠ first pass yield", "Acompanhe a taxa de defeitos"),
                   ("Track repeats after closure", "Acompanhe quantas vezes"),
                   ("Cost and payback", "Quanto custa")],
        "example": "60 → 12 defects per 20,000: an 80% cut. ₹90,000 control saving ₹15,000/month = 6-month "
                   "payback.",
        "example_cue": "Um controle que corta defeitos",
        "script": "Meça a qualidade das investigações e o impacto no negócio. Não declare sucesso só porque "
                  "um formulário foi fechado. Acompanhe a taxa de defeitos e o rendimento de primeira, sem "
                  "confundi-los. Acompanhe quantas vezes os problemas voltam após o fechamento. Um controle "
                  "que corta defeitos em oitenta por cento soa ótimo. Quanto custa, e em quanto tempo se "
                  "paga? O de Lakshmi se pagou em seis meses. Agora, o caso completo.",
    },
    {
        "key": "p13", "num": 13, "title": "Case Study: Focus Failure",
        "points": [("Held every camera since the last good first-off", "Lakshmi reteve toda câmera"),
                   ("Four suspects: spacer, recipe, seating, tester", "A equipe listou quatro"),
                   ("Measured, compared logs, cross-over test", "Mediram os espaçadores"),
                   ("Keyed spacer + fixture scan linked to recipe", "A solução foi um espaçador com chave")],
        "example": "Swapping spacers moved the failures. Swapping testers didn't. That was the proof.",
        "example_cue": "Trocar os espaçadores moveu",
        "script": "Lakshmi reteve toda câmera desde a última primeira peça validada. A equipe listou quatro "
                  "suspeitos. Espessura do espaçador, receita trocada, encaixe da lente e deriva do "
                  "testador. Mediram os espaçadores, compararam logs e fizeram um teste cruzado. Trocar os "
                  "espaçadores moveu as falhas. Trocar os testadores, não. Agora havia prova. A solução foi "
                  "um espaçador com chave, e uma leitura do dispositivo ligada à receita. Que evidência "
                  "você precisaria?",
    },
    {
        "key": "p14", "num": 14, "title": "Two More Cases: SMT & Label",
        "points": [("Board line: wrong component placed", "Na linha de placas"),
                   ("Fix: feeder interlock against the BOM", "A solução foi um intertravamento"),
                   ("Packing: carton label ≠ device", "Na embalagem"),
                   ("Fix: box can't close until all match", "A solução impediu")],
        "example": "Both fixes were challenge-tested before closure.",
        "example_cue": "As duas foram",
        "script": "Dois casos curtos têm o mesmo padrão. Na linha de placas, montaram um componente errado. "
                  "A equipe comparou a lista de materiais, o setup dos alimentadores, o código do rolo e as "
                  "imagens da AOI. A solução foi um intertravamento do alimentador com a lista. Na "
                  "embalagem, a etiqueta da caixa não batia com o produto. A solução impediu fechar a caixa "
                  "até série, SKU e etiqueta baterem. As duas foram testadas com desafio. Você provaria que "
                  "achou toda peça suspeita?",
    },
    {
        "key": "p15", "num": 15, "title": "90-Day Deployment",
        "points": [("Days 1–30: triggers, roles, forms, pilots", "Nos primeiros trinta dias"),
                   ("Days 31–60: train, investigate", "Nos trinta seguintes"),
                   ("Days 61–90: audit, update FMEA, expand", "Nos últimos trinta"),
                   ("Closure: reconciled, verified, tested", "Antes de fechar qualquer problema")],
        "example": "Make RCA a routine, not a one-time workshop.",
        "example_cue": "Faça da RCA uma rotina",
        "script": "Faça da RCA uma rotina, não um workshop isolado. Nos primeiros trinta dias, defina "
                  "gatilhos, papéis, formulários e áreas piloto. Nos trinta seguintes, treine as equipes e "
                  "faça investigações reais. Nos últimos trinta, audite resultados, atualize o FMEA e os "
                  "planos de controle, e expanda. Antes de fechar qualquer problema, confira. A contenção "
                  "foi conciliada? As causas foram verificadas e as ações testadas? Prove a causa, depois "
                  "previna.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "flow", "items": [
        {"label": "Symptom", "sub": "A blurry image", "icon": "camera", "tone": "bad"},
        {"label": "Mechanism", "sub": "How it happened", "icon": "gear"},
        {"label": "Root cause", "sub": "A wrong spacer? Test it first", "icon": "search"}]},
    "p02": {"type": "flow", "items": [
        {"label": "Detect", "icon": "sensor"}, {"label": "Contain", "icon": "lock"},
        {"label": "Investigate with data", "icon": "search"},
        {"label": "Correct, verify over time", "icon": "check", "tone": "good"}]},
    "p03": {"type": "compare", "before": {"label": "Line 3", "value": 36}, "after": {"label": "Line 2", "value": 0},
            "unit": "focus failures after the changeover (Line 2 has another fixture)",
            "note": "Is / Is Not points at the fixture", "with": "example"},
    "p04": {"type": "icons", "items": [
        {"label": "Evidence first", "icon": "search"}, {"label": "Failed + good samples", "icon": "box"},
        {"label": "Logs and alarms", "icon": "clipboard"}, {"label": "Recent changes", "icon": "sequence"},
        {"label": "Calibration", "icon": "scale"}]},
    "p05": {"type": "bars", "label": "", "note": "Top three = 85% of defects", "items": [
        {"label": "Wrong PCB", "value": 40, "tone": "bad", "with": "example"},
        {"label": "Missing screw", "value": 25, "tone": "bad", "with": "example"},
        {"label": "Focus", "value": 20, "tone": "bad", "with": "example"},
        {"label": "Label", "value": 10, "with": "example"},
        {"label": "Other", "value": 5, "with": "example"}]},
    "p06": {"type": "icons", "items": [
        {"label": "Five isn't a rule", "icon": "count"}, {"label": "Evidence per link", "icon": "search"},
        {"label": "Branch when needed", "icon": "sequence"}, {"label": "Never 'operator error'", "icon": "cross", "tone": "bad"}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "A missing screw", "icon": "screw", "tone": "bad", "with": "example"},
            {"label": "Why? The cycle finished anyway", "icon": "sequence", "with": "example"},
            {"label": "Why? Torque not linked to MES", "icon": "chip", "with": "example"}]}},
    "p07": {"type": "icons", "items": [
        {"label": "People", "sub": "Handling", "icon": "person", "with": 1},
        {"label": "Machine", "sub": "Fixture wear", "icon": "gear", "with": 1},
        {"label": "Method", "sub": "Wrong recipe", "icon": "clipboard", "with": 1},
        {"label": "Material", "sub": "Lens tolerance", "icon": "box", "with": 2},
        {"label": "Measurement", "sub": "Tester repeatability", "icon": "scale", "with": 2},
        {"label": "Environment", "sub": "Heat", "icon": "wave", "with": 2}]},
    "p08": {"type": "icons", "items": [
        {"label": "Change analysis", "sub": "Failing vs last stable", "icon": "sequence", "with": 0},
        {"label": "Fault tree", "sub": "AND / OR, worked backward", "icon": "gear", "with": 1}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Firmware is wrong", "icon": "chip", "tone": "bad", "with": "example"},
            {"label": "AND the interlock is missing", "icon": "lock", "tone": "bad", "with": "example"},
            {"label": "A no-picture unit escapes", "icon": "box", "tone": "bad", "with": "example"}]}},
    "p09": {"type": "icons", "items": [
        {"label": "Write a prediction", "icon": "clipboard"}, {"label": "One factor, or a DOE", "icon": "gear"},
        {"label": "Enough samples", "icon": "stack"}, {"label": "Check the gauge", "icon": "scale"}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Suspect spacer", "sub": "Same camera, recipe, room", "icon": "shape"},
            {"label": "Approved spacer", "sub": "Same camera, recipe, room", "icon": "shape"}]}},
    "p10": {"type": "flow", "items": [
        {"label": "Contain", "sub": "Scan the held stock", "icon": "lock"},
        {"label": "Correct", "sub": "Add an MES match", "icon": "barcode"},
        {"label": "Prevent", "sub": "Copy it to other variants", "icon": "sequence", "tone": "good"}]},
    "p11": {"type": "icons", "items": [
        {"label": "FMEA", "icon": "clipboard"}, {"label": "Control plan", "icon": "shield"},
        {"label": "Validate Poka Yoke", "icon": "test"}, {"label": "SOP, training, audits", "icon": "person"}],
        "then": {"type": "ladder", "top": "BEST", "bottom": "WEAKEST", "with": "example", "items": [
            {"label": "Prevents the error", "icon": "key", "with": "example"},
            {"label": "Detects it", "icon": "sensor", "with": "example"},
            {"label": "Only makes it visible", "icon": "search", "with": "example"}]}},
    "p12": {"type": "icons", "items": [
        {"label": "Closed form ≠ success", "icon": "cross", "tone": "bad"},
        {"label": "Defect rate vs FPY", "icon": "chartUp"},
        {"label": "Repeats after closure", "icon": "sequence"}, {"label": "Cost and payback", "icon": "calendar"}],
        "then": {"type": "compare", "before": {"label": "Before", "value": 60}, "after": {"label": "After", "value": 12},
                 "unit": "defects per 20,000 cameras", "note": "80% fewer, 6-month payback", "with": "example"}},
    "p13": {"type": "flow", "items": [
        {"label": "Hold since the last good first-off", "icon": "lock"},
        {"label": "Four suspects listed", "icon": "search"},
        {"label": "Cross-over test", "sub": "Spacers moved it; testers didn't", "icon": "test"},
        {"label": "Keyed spacer + fixture scan", "icon": "key", "tone": "good"}]},
    "p14": {"type": "icons", "items": [
        {"label": "Wrong component", "sub": "Board line", "icon": "chip", "tone": "bad"},
        {"label": "Feeder interlock", "sub": "Checked against the BOM", "icon": "lock", "tone": "good"},
        {"label": "Label ≠ device", "sub": "Packing", "icon": "label", "tone": "bad"},
        {"label": "Box can't close", "sub": "Until all three match", "icon": "box", "tone": "good"}]},
    "p15": {"type": "timeline", "items": [
        {"label": "Triggers, roles, forms, pilots", "sub": "Days 1–30", "icon": "clipboard", "with": 0},
        {"label": "Train, run real investigations", "sub": "31–60", "icon": "person", "with": 1},
        {"label": "Audit, update FMEA, expand", "sub": "61–90", "icon": "chartUp", "with": 2}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p07",
        "question": "A team's fishbone diagram lists six possible causes. What does it prove?",
        "options": ["The biggest branch is the root cause", "Nothing yet — each cause must be tested",
                    "All six causes are true"],
        "correct": 1,
        "explanation": "A fishbone organizes hypotheses. It proves nothing until each candidate is confirmed or "
                       "rejected by a test.",
        "q_script": "Teste rápido. A espinha de peixe de uma equipe lista seis causas possíveis. O que ela "
                    "prova? Pense um pouco.",
        "a_script": "Nada, ainda. A espinha de peixe é uma lista de hipóteses. Cada uma precisa de teste "
                    "antes de virar causa.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "A wrong-PCB defect is found. The new MES interlock has been ordered but isn't installed. "
                    "Can the held WIP be released?",
        "options": ["Yes — the fix is on its way", "No — release only after screening and authorized disposition",
                    "Yes, if the operator is retrained", "Yes, if the next shift is told"],
        "correct": 1,
        "explanation": "Ordering a fix doesn't protect the customer. Held stock is released only after it's "
                       "screened and dispositioned through the Quality process.",
        "q_script": "Mais uma, agora um cenário. Acharam um defeito de placa errada. O novo intertravamento "
                    "foi pedido, mas não instalado. O estoque retido pode ser liberado? Pense um pouco.",
        "a_script": "Não. Libere só após triagem e uma decisão autorizada. Pedir uma solução não protege o "
                    "cliente.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
