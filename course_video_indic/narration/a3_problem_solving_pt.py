"""a3_problem_solving in Portuguese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Portuguese neural female voice (pt-BR-FranciscaNeural).

  bash tools/build_hindi.sh a3_problem_solving_pt --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "a3_pt"
NAME = "a3_problem_solving_pt"
LANG = "pt"
VOICE = "pt-BR-FranciscaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Portuguese script for the voice. Longest first.
SPOKEN = {
    "Burn Down Chart": "bârn dáun tchárt",
    "Five Whys": "fáiv uáis",
    "Ishikawa": "Ishicáua",
    "Genbutsu": "Guenbútsu",
    "Genjitsu": "Guendjítsu",
    "Pareto": "Paréto",
    "Gemba": "Guêmba",
    "PDCA": "pê dê cê á",
    "MES": "ême é ésse",
    "SOP": "ésse ó pê",
    "A3": "á três",
    "3G": "três gê",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Quinhentos e setenta e seis servidores falharam no primeiro teste de boot em quatro "
    "semanas. Primeira solução proposta? Mais dois inspetores. Já viu isso? Nesta aula, você "
    "vai aprender a solução de problemas A3. Vai ver como contar a história toda de um "
    "problema numa página, da lacuna real a uma solução comprovada. Vamos seguir Karthik, "
    "engenheiro de testes numa linha de montagem de servidores, escrevendo seu primeiro A3."
)
OUTRO_SCRIPT = (
    "Então, três coisas para lembrar. Comece com uma lacuna mensurável, nunca uma causa ou "
    "solução. Vá e veja, e prove cada causa com evidência. E padronize só o que o piloto "
    "realmente provou. Sua ação desta semana: escolha um problema que se repete e escreva a "
    "declaração dele numa folha A3. Parabéns por concluir esta aula. Na próxima, você vai "
    "aprender o Burn Down Chart, acompanhando o trabalho ao longo do tempo."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What an A3 Is",
        "points": [("Named after the A3 paper size", "O A3 tem o nome"),
                   ("The whole problem story on one page", "Conta a história toda"),
                   ("Define, find causes, test, sustain", "Você define o problema"),
                   ("Visual, and built as a team", "É visual")],
        "example": "Karthik's report said “operators are careless”. His manager handed back one blank A3 "
                   "sheet.",
        "example_cue": "O relatório dele dizia",
        "script": "O A3 tem o nome de um tamanho de papel. Conta a história toda de um problema numa "
                  "página. Você define o problema, acha as causas reais, testa soluções e mantém os "
                  "resultados. É visual, e feito em equipe. Veja o primeiro A3 do Karthik. O relatório dele "
                  "dizia: operadores descuidados. O gestor devolveu, com uma folha A3 em branco. Então, o "
                  "que conta mesmo como problema?",
    },
    {
        "key": "p02", "num": 2, "title": "Problems Are Gaps",
        "points": [("A problem is a measurable gap", "Problema é uma lacuna"),
                   ("Don't jump from complaint to solution", "O A3 impede você de pular"),
                   ("A gap can be measured and investigated", "Você pode medir uma lacuna")],
        "example": "“Operators are careless” is blame. “Boot failures rose to 4.8%” is a gap.",
        "example_cue": "Compare duas frases",
        "script": "Esta é a ideia central. Problema é uma lacuna entre o que acontece e o padrão que você "
                  "precisa. O A3 impede você de pular da reclamação direto para a solução. Compare duas "
                  "frases. Operadores descuidados é culpa. Falhas de boot subiram para quatro vírgula oito "
                  "por cento. Isso é uma lacuna. Você pode medir uma lacuna. E investigá-la também. Qual "
                  "tipo de frase você mais ouve na sua área?",
    },
    {
        "key": "p03", "num": 3, "title": "Where A3 Fits: PDCA",
        "points": [("Problems that keep coming back", "Use em problemas"),
                   ("Problems teams must solve together", "Brilha quando"),
                   ("Built on Plan · Do · Check · Act", "segue o PDCA")],
        "example": "Karthik's boot failures: repeated, costly and cross-functional.",
        "example_cue": "As falhas de boot do Karthik",
        "script": "Onde entra o A3? Use em problemas que sempre voltam. Defeitos repetidos, paradas, faltas "
                  "e produção perdida são bons candidatos. Brilha quando Produção, Qualidade e Engenharia "
                  "precisam resolver algo juntas. E, por baixo, segue o PDCA. Você planeja, depois faz um "
                  "piloto pequeno. Verifica os resultados contra a meta. Então age, padronizando ou "
                  "repensando. As falhas de boot do Karthik se encaixam bem. E o que vai na sua folha?",
    },
    {
        "key": "p04", "num": 4, "title": "Anatomy of an A3",
        "points": [("Left: background, current condition, target", "O lado esquerdo"),
                   ("Root-cause analysis: why the gap exists", "Análise de causa raiz explica"),
                   ("Right: countermeasures, plan, follow-up", "O lado direito"),
                   ("Each panel answers one question", "Cada quadro responde")],
        "example": "Karthik's sheet: seven panels, one page, read left to right.",
        "example_cue": "A folha do Karthik tem",
        "script": "Imagine a folha. O lado esquerdo conta a história até agora. Contexto diz por que "
                  "importa agora. Condição atual mostra o que acontece de verdade. Meta diz qual resultado, "
                  "e até quando. Análise de causa raiz explica por que a lacuna existe. O lado direito vai "
                  "para a ação, com contramedidas, plano e acompanhamento. Cada quadro responde a uma "
                  "pergunta. A folha do Karthik tem sete quadros, lidos da esquerda para a direita. Você "
                  "saberia dizer a pergunta de cada um?",
    },
    {
        "key": "p05", "num": 5, "title": "The Problem Statement",
        "points": [("Name the gap, never a cause", "mostra a lacuna"),
                   ("Line · product · period · measure", "Diga a linha"),
                   ("Clear denominator, same definitions", "Use um denominador claro"),
                   ("No blame, no solution", "Não há culpa")],
        "example": "Line 2, last month: 4.8% of 12,000 servers failed first boot test, vs a 1.5% reference.",
        "example_cue": "Veja a versão do Karthik",
        "script": "Agora, o quadro mais difícil de acertar. Uma boa declaração do problema mostra a lacuna, "
                  "mas nunca afirma uma causa. Diga a linha, o produto, o período e a medida. Use um "
                  "denominador claro e as mesmas definições. Veja a versão do Karthik. No último mês, na "
                  "Linha Dois, as falhas no primeiro teste de boot ficaram em média em quatro vírgula oito "
                  "por cento. A referência era um vírgula cinco, em doze mil servidores. Notou o que falta? "
                  "Não há culpa, nem solução.",
    },
    {
        "key": "p06", "num": 6, "title": "Go and See: the 3G",
        "points": [("Gemba: the real place", "Gemba é o lugar real"),
                   ("Genbutsu: the real things", "Genbutsu são"),
                   ("Genjitsu: the real facts", "Genjitsu são")],
        "example": "7 of 10 failed servers at the bench: a memory module sitting slightly raised.",
        "example_cue": "O Karthik levou dez",
        "script": "Antes de abrir uma planilha, vá e veja. O Lean chama isso de 3G. Gemba é o lugar real, "
                  "então você vai ao posto de teste. Genbutsu são as coisas reais, como servidores com "
                  "falha, dispositivos e logs de teste. Genjitsu são os fatos reais, que você mesmo "
                  "confere. O Karthik levou dez servidores com falha para a bancada. Em sete, um módulo de "
                  "memória estava um pouco levantado. Um relatório teria mostrado isso?",
    },
    {
        "key": "p07", "num": 7, "title": "Data You Can Trust",
        "points": [("One clear definition", "começa com uma definição clara"),
                   ("Count unique units: retests can't hide failures", "Por que únicos?"),
                   ("Check timestamps, serials, calibration", "Os horários estão certos"),
                   ("Line log matches the MES", "O registro da linha")],
        "example": "First-pass failure rate = unique servers failing their first valid test ÷ unique servers "
                   "tested.",
        "example_cue": "A taxa de falha na primeira passagem é",
        "script": "Dado bom começa com uma definição clara. A regra do Karthik era simples. A taxa de falha "
                  "na primeira passagem é servidores únicos que falham no primeiro teste válido, divididos "
                  "pelos únicos testados. Por que únicos? Porque retestes podem esconder falhas, ou contar "
                  "um servidor duas vezes. Depois, confira os dados. Os horários estão certos, e cada "
                  "número de série é único? O testador está calibrado? O registro da linha bate com o MES? "
                  "Só então dá para confiar no gráfico.",
    },
    {
        "key": "p08", "num": 8, "title": "Seeing the Gap",
        "points": [("Weekly trend: rising every week", "tendência semanal do Karthik subiu"),
                   ("About 400 extra failures", "São quase quatrocentas"),
                   ("Pareto: sort failures by mode", "Depois, um gráfico de Pareto")],
        "example": "Memory not detected: 288 of 576 failures, half of the total.",
        "example_cue": "Memória não detectada",
        "script": "Então, o que o gráfico mostrou? A tendência semanal do Karthik subiu toda semana. Na "
                  "semana quatro, chegou a cinco e meio por cento. Na taxa de referência, seriam umas cento "
                  "e oitenta falhas. Ele teve quinhentas e setenta e seis. São quase quatrocentas a mais. "
                  "Depois, um gráfico de Pareto separou por modo de falha. Memória não detectada era "
                  "metade. A lacuna está clara, mas não prova uma causa. Por onde você começaria?",
    },
    {
        "key": "p09", "num": 9, "title": "Target & Scope",
        "points": [("Target: 2% or less within 6 weeks", "A do Karthik era clara"),
                   ("Guardrails: test time, retests, escapes", "Inclua limites de proteção"),
                   ("Scope: what's in, what's out", "Depois, feche o escopo")],
        "example": "Out of scope: loosening the test limits to look better.",
        "example_cue": "Afrouxar os limites de teste",
        "script": "Agora, defina uma meta testável. A do Karthik era clara. Reduzir as falhas no primeiro "
                  "teste de boot da Linha Dois para dois por cento ou menos, em seis semanas. Inclua "
                  "limites de proteção, como tempo de teste, taxa de reteste e defeitos que escapam. Eles "
                  "garantem que você não ganhe trapaceando. Depois, feche o escopo. Falhas de memória na "
                  "Linha Dois estão dentro. Afrouxar os limites de teste está fora. Percebe por quê?",
    },
    {
        "key": "p10", "num": 10, "title": "Exploring Causes: Ishikawa",
        "points": [("Think broadly first", "pense amplo"),
                   ("Six M's: people, machine, method…", "Ele separa as causas possíveis"),
                   ("Every branch is a guess until checked", "Cada ramo é só")],
        "example": "Is insertion trained? Has the chassis changed? Does latching vary by lot?",
        "example_cue": "A equipe do Karthik fez",
        "script": "Agora, por que a lacuna existe? Primeiro, pense amplo com um diagrama de Ishikawa. Ele "
                  "separa as causas possíveis em seis Ms. Pessoas, máquina, método, material, medição e "
                  "meio ambiente. A equipe do Karthik fez perguntas em cada um. O método de inserção é "
                  "treinado? O chassi mudou? A trava do módulo varia por lote? Mas cuidado. Cada ramo é só "
                  "um palpite até você conferir. Então, como afunilar?",
    },
    {
        "key": "p11", "num": 11, "title": "Root Cause: Five Whys",
        "points": [("Ask why, step by step", "aprofunde com os Five Whys"),
                   ("End at a process cause you can fix", "Essa é uma causa de processo"),
                   ("A chain isn't proof: test it", "Mas uma cadeia")],
        "example": "Root cause: work instructions weren't reviewed when the chassis changed.",
        "example_cue": "As instruções de trabalho não foram revisadas",
        "script": "Depois, aprofunde com os Five Whys. Por que os servidores falharam no boot? Um módulo de "
                  "memória não estava bem encaixado. Por quê? A trava fechou antes de o módulo descer todo. "
                  "Por quê? O chassi novo deixava menos espaço para pressionar reto. Por que o método não "
                  "mudou? As instruções de trabalho não foram revisadas quando o chassi mudou. Essa é uma "
                  "causa de processo que você pode corrigir. Mas uma cadeia não é prova. O Karthik "
                  "pressionou módulos inclinados, e a falha apareceu toda vez.",
    },
    {
        "key": "p12", "num": 12, "title": "Countermeasures & Containment",
        "points": [("Break the verified cause", "quebrem a causa"),
                   ("Judge: effect, risk, cost, sustain", "Avalie cada uma"),
                   ("Contain now, fix for good", "Enquanto isso, contenha")],
        "example": "Insertion guide · latch check · work-instruction review on every chassis change",
        "example_cue": "A equipe do Karthik escolheu três",
        "script": "Agora, escolha contramedidas que quebrem a causa. A equipe do Karthik escolheu três. Uma "
                  "guia de inserção que mantém o módulo reto. Uma checagem da trava antes de o servidor "
                  "sair do posto. E uma revisão das instruções de trabalho a cada mudança de chassi. Avalie "
                  "cada uma por efeito, risco, custo e facilidade de manter. Enquanto isso, contenha. "
                  "Servidores suspeitos foram retidos e reverificados. A contenção protege o cliente, mas "
                  "não é a solução.",
    },
    {
        "key": "p13", "num": 13, "title": "Plan & Owners",
        "points": [("One owner, a due date, evidence", "seu plano define um dono"),
                   ("Weeks 1–2: confirm cause, pilot", "A engenharia de testes confirma"),
                   ("Weeks 3–4: update SOP, train every shift", "Manutenção e produção"),
                   ("Weeks 5–6: verify the results", "A qualidade verifica")],
        "example": "Stuck? Escalate with the exact blocker and the decision you need.",
        "example_cue": "Travou?",
        "script": "Ação sem dono raramente acontece. Então seu plano define um dono, um prazo e a evidência "
                  "de cada ação. A engenharia de testes confirma a causa na semana um. A engenharia de "
                  "processos testa a guia de inserção na semana dois. Manutenção e produção atualizam o SOP "
                  "e treinam todos os turnos até a semana quatro. A qualidade verifica os resultados nas "
                  "semanas cinco e seis. Travou? Escale com o bloqueio exato. E como saber se funcionou?",
    },
    {
        "key": "p14", "num": 14, "title": "Pilot & Check",
        "points": [("Same product mix as the baseline", "com o mesmo mix de produtos"),
                   ("4.8% down to 1.6%: target met", "As falhas caíram"),
                   ("Guardrails checked too", "ele também conferiu os limites de proteção"),
                   ("Missed? Revisit the cause, not the target", "Se não tivesse")],
        "example": "Pilot: 48 failures in 3,000 servers = 1.6%.",
        "example_cue": "O Karthik rodou",
        "script": "Um piloto é um experimento, não um anúncio. O Karthik rodou em três mil servidores, com "
                  "o mesmo mix de produtos da base. As falhas caíram para um vírgula seis por cento. Meta "
                  "atingida. Mas ele também conferiu os limites de proteção. O tempo de teste se manteve, e "
                  "nenhum outro modo de falha cresceu. Funcionou em todos os turnos? Sim. Se não tivesse, "
                  "você revisaria a causa, nunca mudaria a meta em silêncio.",
    },
    {
        "key": "p15", "num": 15, "title": "Sustain & Your 30-Day A3",
        "points": [("Update SOP, checklist, training", "Atualize o SOP"),
                   ("Shift-start check; review at 30/60/90 days", "Inclua uma checagem da trava"),
                   ("Copy only to lines that truly match", "Replique em outras linhas"),
                   ("Your own A3 in 30 days", "Agora é sua vez")],
        "example": "Days 1–5: one real problem, baseline at the gemba. Day 20: causes and pilot. Day 30: "
                   "present your A3.",
        "example_cue": "Nos primeiros cinco dias",
        "script": "Por fim, faça do novo jeito o jeito normal. Atualize o SOP, o checklist e o treinamento. "
                  "Inclua uma checagem da trava no início de cada turno, e revise a tendência em trinta, "
                  "sessenta e noventa dias. Replique em outras linhas só depois de confirmar que são "
                  "iguais. Agora é sua vez. Nos primeiros cinco dias, escolha um problema real e confira a "
                  "base no Gemba. Até o dia vinte, verifique as causas e rode um piloto. Até o dia trinta, "
                  "apresente seu A3.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "A3 paper size", "icon": "label", "with": 0},
        {"label": "One-page story", "icon": "clipboard", "with": 1},
        {"label": "Causes, tests, results", "icon": "search", "with": 2},
        {"label": "Built as a team", "icon": "person", "with": 3}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "“Operators are careless”", "sub": "Karthik's first report", "icon": "cross", "tone": "bad", "with": "example"},
            {"label": "One blank A3 sheet", "sub": "His manager's answer", "icon": "clipboard", "tone": "good", "with": "example"}]}},
    "p02": {"type": "versus", "items": [
        {"label": "Blame", "sub": "“Operators are careless”", "icon": "person", "tone": "bad", "with": "example"},
        {"label": "Gap", "sub": "Boot failures up to 4.8%", "icon": "chartUp", "tone": "good", "with": "example"}]},
    "p03": {"type": "icons", "items": [
        {"label": "Repeated defects", "icon": "warning", "with": 0},
        {"label": "Downtime, shortages", "icon": "clock", "with": 0},
        {"label": "Cross-functional", "icon": "person", "with": 1}],
        "then": {"type": "flow", "with": 2, "items": [
            {"label": "Plan", "icon": "clipboard", "with": 2},
            {"label": "Do", "sub": "Small pilot", "icon": "wrench", "with": 2},
            {"label": "Check", "sub": "Against target", "icon": "search", "with": 2},
            {"label": "Act", "sub": "Standardize", "icon": "check", "tone": "good", "with": 2}]}},
    "p04": {"type": "doc", "items": [
        {"label": "Background · why now", "icon": "label", "with": 0},
        {"label": "Current condition · target", "icon": "chartUp", "with": 0},
        {"label": "Root cause · why the gap", "icon": "search", "with": 1},
        {"label": "Countermeasures · plan", "icon": "wrench", "with": 2},
        {"label": "Follow-up · did it work?", "icon": "check", "with": 2}]},
    "p05": {"type": "versus", "items": [
        {"label": "Weak", "sub": "“Quality is poor everywhere”", "icon": "cross", "tone": "bad", "with": 0},
        {"label": "Precise", "sub": "Line 2 · last month · 4.8% vs 1.5%", "icon": "check", "tone": "good", "with": "example"}]},
    "p06": {"type": "icons", "items": [
        {"label": "Gemba", "sub": "Real place", "icon": "walk", "with": 0},
        {"label": "Genbutsu", "sub": "Real things", "icon": "chip", "with": 1},
        {"label": "Genjitsu", "sub": "Real facts", "icon": "search", "with": 2}],
        "then": {"type": "stat", "value": 7, "suffix": " / 10", "icon": "chip", "label": "failed servers on the bench",
                 "unit": "a memory module sitting slightly raised", "with": "example"}},
    "p07": {"type": "flow", "items": [
        {"label": "Clear definition", "icon": "clipboard", "with": 0},
        {"label": "Unique servers", "icon": "count", "with": 1},
        {"label": "Timestamps, serials", "icon": "barcode", "with": 2},
        {"label": "Log matches MES", "icon": "check", "tone": "good", "with": 3}]},
    "p08": {"type": "bars", "label": "", "note": "First boot-test failures per 1,000 servers, by week", "items": [
        {"label": "W1", "value": 41, "with": 0},
        {"label": "W2", "value": 46, "with": 0},
        {"label": "W3", "value": 50, "with": 0},
        {"label": "W4", "value": 55, "tone": "bad", "with": 0}],
        "then": {"type": "bars", "label": "", "note": "Failure modes: 576 first-pass failures", "with": 2, "items": [
            {"label": "Memory", "value": 288, "tone": "bad", "with": 2},
            {"label": "Fan", "value": 144, "with": 2},
            {"label": "Network", "value": 86, "with": 2},
            {"label": "Other", "value": 58, "with": 2}]}},
    "p09": {"type": "icons", "items": [
        {"label": "Target", "sub": "≤ 2% in 6 weeks", "icon": "pin", "tone": "good", "with": 0},
        {"label": "Guardrails", "sub": "Test time, retests, escapes", "icon": "shield", "with": 1}],
        "then": {"type": "versus", "with": 2, "items": [
            {"label": "Out of scope", "sub": "Loosening test limits", "icon": "cross", "tone": "bad", "with": 2},
            {"label": "In scope", "sub": "Memory failures, Line 2", "icon": "check", "tone": "good", "with": 2}]}},
    "p10": {"type": "icons", "items": [
        {"label": "People", "icon": "person", "with": 1},
        {"label": "Machine", "icon": "gear", "with": 1},
        {"label": "Method", "icon": "clipboard", "with": 1},
        {"label": "Material", "icon": "box", "with": 1},
        {"label": "Measurement", "icon": "scale", "with": 1},
        {"label": "Environment", "icon": "wave", "with": 1}]},
    "p11": {"type": "steps", "items": [
        {"label": "Module not fully seated", "with": 0},
        {"label": "Latch closed too early", "with": 0},
        {"label": "Less room in new chassis", "with": 0},
        {"label": "Instructions not reviewed", "with": "example"}],
        "then": {"type": "stat", "value": 100, "suffix": "%", "icon": "test", "label": "fault reproduced",
                 "unit": "pressing modules at an angle", "with": 2}},
    "p12": {"type": "flow", "items": [
        {"label": "Insertion guide", "icon": "shape", "with": "example"},
        {"label": "Latch check", "icon": "sensor", "with": "example"},
        {"label": "Review on chassis change", "icon": "clipboard", "tone": "good", "with": "example"}],
        "then": {"type": "flow", "with": 2, "items": [
            {"label": "Containment", "sub": "Protects the customer now", "icon": "lock", "with": 2},
            {"label": "Countermeasure", "sub": "Removes the cause for good", "icon": "key", "tone": "good", "with": 2}]}},
    "p13": {"type": "timeline", "items": [
        {"label": "Confirm cause, pilot", "sub": "Weeks 1–2", "icon": "test", "with": 1},
        {"label": "Update SOP, train", "sub": "Weeks 3–4", "icon": "clipboard", "with": 2},
        {"label": "Verify results", "sub": "Weeks 5–6", "icon": "check", "tone": "good", "with": 3}]},
    "p14": {"type": "compare", "before": {"label": "Baseline", "value": 4.8}, "after": {"label": "Pilot", "value": 1.6},
            "decimals": 1, "suffix": "%", "unit": "servers failing first boot test",
            "note": "Target ≤ 2%: met", "with": 1},
    "p15": {"type": "timeline", "items": [
        {"label": "One real problem, baseline", "sub": "Days 1–5", "icon": "walk", "with": "example"},
        {"label": "Causes and pilot", "sub": "By day 20", "icon": "search", "with": "example"},
        {"label": "Present your A3", "sub": "Day 30", "icon": "clipboard", "tone": "good", "with": "example"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "Which is the best A3 problem statement?",
        "options": ["Operators are careless when fitting memory",
                    "Line 2 first boot-test failures averaged 4.8% vs 1.5% over 4 weeks",
                    "We need two more inspectors at test"],
        "correct": 1,
        "explanation": "It names the line, period and measure, with a reference, and claims no cause. The others "
                       "are a blame and a solution.",
        "q_script": "Teste rápido. Qual destas é a melhor declaração de problema A3? Pense uns segundos.",
        "a_script": "É a segunda. Diz a linha, o período e a medida, e não afirma uma causa. As outras são "
                    "uma culpa e uma solução.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "Karthik's pilot meets the target, but the retest rate doubles. What should he do?",
        "options": ["Standardize anyway: the target is met",
                    "Investigate the guardrail before standardizing",
                    "Raise the target to 3% to be safe"],
        "correct": 1,
        "explanation": "A guardrail moved, so the change may be hiding failures in retests instead of removing "
                       "them. Understand it before you standardize.",
        "q_script": "Mais uma, agora um cenário. O piloto do Karthik atinge a meta, mas a taxa de reteste "
                    "dobra. O que ele deve fazer? Pense um pouco.",
        "a_script": "Investigue antes de padronizar. Um limite de proteção mudou, então a solução pode estar "
                    "escondendo falhas, não eliminando.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
