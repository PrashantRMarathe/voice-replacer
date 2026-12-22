"""ishikawa in Portuguese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Portuguese neural female voice (pt-BR-FranciscaNeural).

  bash tools/build_hindi.sh ishikawa_pt --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "ik_pt"
NAME = "ishikawa_pt"
LANG = "pt"
VOICE = "pt-BR-FranciscaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Portuguese script for the voice. Longest first.
SPOKEN = {
    "Kaoru Ishikawa": "Caôru Ishicáua",
    "Ishikawa": "Ishicáua",
    "Pareto": "Paréto",
    "Jidoka": "Djidôca",
    "Gemba": "Guêmba",
    "PFMEA": "pê éfe ême é á",
    "SOP": "ésse ó pê",
    "ESD": "é ésse dê",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "As falhas no teste de porta da linha de switches subiram seis vezes numa semana. A "
    "primeira reunião durou duas horas. Terminou com uma decisão. Comprar um testador novo. "
    "Já viu isso? Nesta aula, você vai aprender o diagrama de Ishikawa, ou espinha de peixe. "
    "Vai ver como buscar causas de forma ampla e provar as reais antes de gastar uma rupia. "
    "Vamos seguir Nikhil, engenheiro de qualidade numa linha de switches de rede."
)
OUTRO_SCRIPT = (
    "Então, três coisas para lembrar. Comece com um efeito claro e mensurável na cabeça. "
    "Busque amplamente nos seis Ms, sem culpa. E trate cada espinha como palpite até a "
    "evidência provar. Sua ação desta semana. Desenhe uma espinha de peixe para um problema "
    "recorrente e escolha as três causas que vai testar primeiro. Ótimo trabalho nesta aula. "
    "A seguir, você vai aprender Jidoka."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What a Fishbone Is",
        "points": [("One problem at the head", "Um problema fica"),
                   ("Possible causes on the bones", "causas possíveis"),
                   ("A team thinking tool", "É uma ferramenta de equipe")],
        "example": "Nikhil's problem: network switches failing the port-link test.",
        "example_cue": "O problema de Nikhil",
        "script": "Um diagrama de Ishikawa parece o esqueleto de um peixe. Um problema fica na cabeça. As "
                  "causas possíveis saem das espinhas, agrupadas em famílias. É uma ferramenta de equipe, "
                  "todos veem a busca inteira numa página. Ela evita pular para a primeira ideia. O "
                  "problema de Nikhil eram switches falhando no teste de link de porta. De onde veio essa "
                  "ferramenta?",
    },
    {
        "key": "p02", "num": 2, "title": "Origins, and Its Limits",
        "points": [("Kaoru Ishikawa, quality pioneer", "Kaoru Ishikawa"),
                   ("One of seven basic quality tools", "sete ferramentas básicas da qualidade"),
                   ("Shows possible causes, proves nothing", "não prova nenhuma")],
        "example": "Buying a new tester was a guess. The fishbone would make it one guess among many.",
        "example_cue": "Comprar um testador novo",
        "script": "Foi popularizada por Kaoru Ishikawa, especialista japonês em qualidade. É uma das sete "
                  "ferramentas básicas da qualidade. Mas o ponto principal é este. Ela mostra causas "
                  "possíveis e não prova nenhuma. A prova vem depois, com observação, medição e testes. "
                  "Comprar um testador novo era só um palpite. A espinha de peixe faria dele um palpite "
                  "entre muitos. Então, como é o peixe?",
    },
    {
        "key": "p03", "num": 3, "title": "Anatomy of the Fish",
        "points": [("Head: the effect", "A cabeça é"),
                   ("Spine and major bones: cause families", "A coluna liga"),
                   ("Minor bones: specific causes", "As menores trazem")],
        "example": "Write a cause as “suspected” until it's proven.",
        "example_cue": "A regra de Nikhil",
        "script": "Leia da esquerda para a direita. A cabeça é o efeito, o problema a resolver. A coluna "
                  "liga tudo a ela. As espinhas maiores são famílias de causas, como máquina ou método. As "
                  "menores trazem causas possíveis específicas, e as menores ainda vão mais fundo. A regra "
                  "de Nikhil era simples. Toda causa é suspeita até ser provada. O que vai na cabeça?",
    },
    {
        "key": "p04", "num": 4, "title": "A Sharp Effect",
        "points": [("What, where, when, how much", "Diga o que falha"),
                   ("A baseline and a denominator", "Inclua uma linha de base"),
                   ("One defect mode at a time", "Um modo de defeito")],
        "example": "“Port-link failures on switch Line 3 rose from 5 to 32 per 1,000 this week.”",
        "example_cue": "Nikhil escreveu",
        "script": "Cabeça vaga gera peixe vago. Dizer qualidade ruim não ajuda ninguém. Diga o que falha, "
                  "onde, quando, quanto. Inclua uma linha de base e um denominador claro. Um modo de "
                  "defeito por vez. Nikhil escreveu uma frase. Falhas de link de porta na linha três de "
                  "switches subiram de cinco para trinta e duas por mil esta semana. Percebe como ficou "
                  "mais preciso?",
    },
    {
        "key": "p05", "num": 5, "title": "The 6M: People, Machine, Method",
        "points": [("People: skill, workload, handover", "Pessoas cobre"),
                   ("Machine: wear, settings, maintenance", "Máquina cobre"),
                   ("Method: sequence, SOP, changeover", "Método cobre")],
        "example": "Use the families as prompts, not rigid boxes.",
        "example_cue": "Use como estímulo",
        "script": "A maioria das equipes usa seis famílias, os seis Ms. Pessoas cobre habilidade, "
                  "treinamento, carga e passagens. Máquina cobre desgaste de dispositivo, ajustes, "
                  "manutenção e software. Método cobre a sequência, o SOP, as trocas e as checagens de "
                  "setup. Para cada família, faça uma pergunta à equipe. Isso explicaria nosso efeito? Use "
                  "como estímulo, não caixas rígidas. Uma causa pode tocar duas famílias. E os outros três "
                  "Ms?",
    },
    {
        "key": "p06", "num": 6, "title": "Material, Measurement, Environment",
        "points": [("Material: supplier, lot, handling", "Material cobre"),
                   ("Measurement: gauges, test limits, false rejects", "Medição cobre"),
                   ("Environment: ESD, humidity, dust, heat", "Ambiente cobre")],
        "example": "Measurement is the one teams forget. Is the tester itself telling the truth?",
        "example_cue": "Medição é a que",
        "script": "Material cobre variação de fornecedor, lote errado e dano no manuseio. Medição cobre "
                  "instrumentos, limites de teste, calibração e falsas rejeições. Ambiente cobre ESD, "
                  "umidade, poeira, luz e calor. Medição é a que as equipes mais esquecem. O próprio "
                  "testador está dizendo a verdade? Guarde essa pergunta. Um dispositivo de teste gasto "
                  "pode reprovar peças boas o dia todo. Antes de desenhar, o que coletar?",
    },
    {
        "key": "p07", "num": 7, "title": "Collect Evidence First",
        "points": [("A Pareto of defect types", "um Pareto"),
                   ("Split by shift, lot, station, tester", "Separe os dados"),
                   ("Compare good units with bad", "Compare peças boas")],
        "example": "Failures clustered on two of the four test stations.",
        "example_cue": "A primeira separação de Nikhil",
        "script": "Leve dados para a sala. Comece com um Pareto dos tipos de defeito, para atacar o maior. "
                  "Separe os dados por turno, lote, estação e testador. Compare peças boas e ruins, lado a "
                  "lado. A primeira separação de Nikhil surpreendeu. A maioria das falhas vinha de só duas "
                  "das quatro estações de teste. Só com isso, o que você suspeitaria?",
    },
    {
        "key": "p08", "num": 8, "title": "Build It: Eight Steps",
        "points": [("Define the effect, gather the team", "Defina o efeito"),
                   ("Draw the bones, brainstorm, no blame", "Desenhe a cabeça"),
                   ("Ask why, merge, prioritize", "Pergunte por que"),
                   ("Assign owners to test causes", "Dê um dono")],
        "example": "Nikhil's team: production, quality, test, maintenance and stores.",
        "example_cue": "A equipe de Nikhil",
        "script": "Monte em oito passos. Defina o efeito e reúna uma equipe multifuncional. Desenhe a "
                  "cabeça, a coluna e as famílias. Levante causas sem debate e sem culpa. Pergunte por que "
                  "isso pode acontecer, para ir fundo. Junte duplicadas e priorize com dados. Dê um dono "
                  "para testar cada causa. A equipe de Nikhil juntou produção, qualidade, teste, manutenção "
                  "e almoxarifado. Por que o almoxarifado?",
    },
    {
        "key": "p09", "num": 9, "title": "Nikhil's Fishbone",
        "points": [("Machine: press-fit height drift", "Em máquina"),
                   ("Measurement: worn test cables", "Em medição"),
                   ("Material, method, people, environment", "Outras espinhas")],
        "example": "Twenty-three possible causes in forty minutes.",
        "example_cue": "Em quarenta minutos",
        "script": "Porque problemas de material muitas vezes começam no almoxarifado. Veja. Em máquina, uma "
                  "prensa cuja altura de parada podia variar. Em medição, cabos de teste loopback, plugados "
                  "milhares de vezes. Outras espinhas tinham um lote novo do fornecedor de portas, uma "
                  "checagem de encaixe ausente, uma equipe temporária e registros de ESD. Em quarenta "
                  "minutos, vinte e três causas possíveis. Qual testar primeiro?",
    },
    {
        "key": "p10", "num": 10, "title": "Fishbone, Then Five Whys",
        "points": [("Fishbone goes wide", "A espinha de peixe vai em largura"),
                   ("Five whys goes deep", "Os cinco porquês vão em profundidade"),
                   ("Never stop at operator error", "nunca pare")],
        "example": "Why worn cables? No change limit. Why? Cables weren't in the maintenance plan.",
        "example_cue": "Pegue os cabos de teste",
        "script": "Combine duas ferramentas. A espinha de peixe vai em largura, acha candidatas. Os cinco "
                  "porquês vão em profundidade, num só caminho. Pegue os cabos de teste. Por que estavam "
                  "gastos? Ninguém os trocava. Por quê? Não constavam do plano de manutenção. E nunca pare "
                  "em erro do operador. Pergunte o que permitiu o erro. Mas uma cadeia convincente não é "
                  "prova. Como provar a causa?",
    },
    {
        "key": "p11", "num": 11, "title": "Prove It: The Evidence Ladder",
        "points": [("Observe it at the gemba", "Observe a condição no Gemba"),
                   ("Trace and measure", "Rastreie falhas"),
                   ("Experiment, then replicate", "Faça um experimento controlado")],
        "example": "Votes don't count. A single good trial isn't proof either.",
        "example_cue": "Votos não contam",
        "script": "Suba uma escada de evidências. Observe a condição no Gemba. Rastreie falhas até lotes, "
                  "turnos, estações e equipamentos. Meça com instrumentos calibrados. Faça um experimento "
                  "controlado, mudando um fator por vez. Depois repita, para mostrar que o efeito some "
                  "mesmo. Votos não contam como evidência. E um único teste bom também não é prova. Então, "
                  "o que Nikhil provou?",
    },
    {
        "key": "p12", "num": 12, "title": "Two Causes, Both Real",
        "points": [("Worn cables: false failures", "Cabos novos cortaram"),
                   ("Press height drift: real failures", "a parada da prensa"),
                   ("Causes can coexist", "Duas causas")],
        "example": "Retest with new cables: 6 of 10 'failed' switches passed. The other 4 had shallow ports.",
        "example_cue": "Ele retestou",
        "script": "Ele retestou dez switches reprovados, com cabos novos. Seis passaram. Cabos novos "
                  "cortaram as falsas falhas na hora. Os outros quatro falharam de verdade. As portas "
                  "estavam rasas, porque a parada da prensa tinha variado. Duas causas, ambas reais, ao "
                  "mesmo tempo. Isso acontece mais do que se pensa. Corrigir só uma deixaria metade do "
                  "problema. Um testador novo não corrigiria nenhuma. Então, que ações você tomaria?",
    },
    {
        "key": "p13", "num": 13, "title": "Strong Corrective Actions",
        "points": [("Design it out before retraining", "Elimine a causa"),
                   ("Locks, interlocks, counters", "Use travas"),
                   ("Update SOP, PFMEA, control plan", "atualize o SOP")],
        "example": "Cable insertion counter with a change limit. Press height check and lock at every shift "
                   "start.",
        "example_cue": "A equipe de Nikhil pôs",
        "script": "Elimine a causa no projeto, antes de contar com lembretes ou retreino. Use travas, "
                  "intertravamentos, contadores e dispositivos. Depois atualize o SOP, o PFMEA, o plano de "
                  "controle e o treinamento, juntos. A equipe de Nikhil pôs um contador de inserções em "
                  "cada cabo de teste, com limite de troca. E a altura da prensa era checada e travada a "
                  "cada início de turno. Como saber se funcionou?",
    },
    {
        "key": "p14", "num": 14, "title": "Prove It Worked",
        "points": [("Set the target before you start", "Defina a meta"),
                   ("A fixed window and sample size", "uma janela fixa"),
                   ("32 → 4 per 1,000, held for 30 days", "As falhas caíram")],
        "example": "Zero false failures from worn cables, over 30 production days.",
        "example_cue": "E nenhuma",
        "script": "Defina a meta antes da mudança, não depois de ver os resultados. Decida uma janela fixa "
                  "e um tamanho de amostra. Nikhil escolheu trinta dias de produção. Ele também testou o "
                  "contador com um cabo gasto, para provar que bloqueava o uso. As falhas caíram de trinta "
                  "e duas por mil para quatro, e ficaram lá. E nenhuma falsa falha veio de cabo gasto. A "
                  "verba do testador voltou para a gaveta. Que erros evitar?",
    },
    {
        "key": "p15", "num": 15, "title": "Mistakes and Best Practices",
        "points": [("Vague effects and mixed defects", "Efeito vago"),
                   ("Missing functions in the room", "Deixar de fora"),
                   ("No validation after the session", "Parar após")],
        "example": "Keep rejected causes on the chart, with the evidence that ruled them out.",
        "example_cue": "Mantenha as causas rejeitadas",
        "script": "Cuidado com alguns erros. Efeito vago, ou vários defeitos misturados. Deixar de fora "
                  "manutenção, teste ou almoxarifado. Escrever descuido do operador em vez de olhar o "
                  "sistema. Parar após o brainstorm, sem testes e sem donos. Mantenha as causas rejeitadas "
                  "no gráfico, com a evidência que as descartou. Sua próxima equipe vai agradecer. Qual "
                  "desses erros você já viu?",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "flow", "items": [
        {"label": "Possible causes", "icon": "search", "with": 1},
        {"label": "Cause families", "icon": "stack", "with": 1},
        {"label": "The problem", "sub": "At the head", "icon": "warning", "tone": "bad", "with": 0}]},
    "p02": {"type": "versus", "items": [
        {"label": "Proof", "sub": "Not from the fishbone", "icon": "cross", "tone": "bad", "with": 2},
        {"label": "Possible causes", "sub": "What it shows", "icon": "search", "tone": "good", "with": 2}]},
    "p03": {"type": "icons", "items": [
        {"label": "Head", "sub": "The effect", "icon": "warning", "with": 0},
        {"label": "Major bones", "sub": "Cause families", "icon": "stack", "with": 1},
        {"label": "Minor bones", "sub": "Specific causes", "icon": "search", "with": 2}]},
    "p04": {"type": "versus", "items": [
        {"label": "“Quality is bad”", "sub": "Vague", "icon": "cross", "tone": "bad", "with": 0},
        {"label": "5 → 32 per 1,000", "sub": "Line 3, port-link, this week", "icon": "check", "tone": "good", "with": "example"}]},
    "p05": {"type": "icons", "items": [
        {"label": "People", "icon": "person", "with": 0},
        {"label": "Machine", "icon": "gear", "with": 1},
        {"label": "Method", "icon": "clipboard", "with": 2}]},
    "p06": {"type": "icons", "items": [
        {"label": "Material", "icon": "box", "with": 0},
        {"label": "Measurement", "icon": "scale", "tone": "bad", "with": 1},
        {"label": "Environment", "icon": "wave", "with": 2}]},
    "p07": {"type": "bars", "label": "", "note": "Port-link failures by test station", "with": "example", "items": [
        {"label": "T1", "value": 14, "tone": "bad", "with": "example"},
        {"label": "T2", "value": 3, "with": "example"},
        {"label": "T3", "value": 12, "tone": "bad", "with": "example"},
        {"label": "T4", "value": 3, "with": "example"}]},
    "p08": {"type": "steps", "items": [
        {"label": "Define, team", "with": 0}, {"label": "Draw, brainstorm", "with": 1},
        {"label": "Why? Merge, rank", "with": 2}, {"label": "Owners test", "with": 3}]},
    "p09": {"type": "icons", "items": [
        {"label": "Machine", "sub": "Press height drift", "icon": "gear", "with": 0},
        {"label": "Measurement", "sub": "Worn test cables", "icon": "scale", "with": 1},
        {"label": "Material", "sub": "New port lot", "icon": "box", "with": 2},
        {"label": "Method", "sub": "No engagement check", "icon": "clipboard", "with": 2},
        {"label": "People", "sub": "Temporary crew", "icon": "person", "with": 2},
        {"label": "Environment", "sub": "ESD records", "icon": "wave", "with": 2}],
        "then": {"type": "stat", "value": 23, "icon": "search", "label": "possible causes in 40 minutes",
                 "unit": "every one still a guess", "with": "example"}},
    "p10": {"type": "steps", "items": [
        {"label": "Cables worn", "with": "example"},
        {"label": "Never replaced", "with": "example"},
        {"label": "Not in the maintenance plan", "with": "example"}]},
    "p11": {"type": "ladder", "top": "STRONGEST", "bottom": "WEAKEST", "items": [
        {"label": "Replicate", "icon": "check", "with": 2},
        {"label": "Experiment", "icon": "test", "with": 2},
        {"label": "Trace and measure", "icon": "scale", "with": 1},
        {"label": "Observe", "icon": "search", "with": 0}]},
    "p12": {"type": "bars", "label": "", "note": "10 failed switches retested with new cables: 6 passed, 4 had shallow ports", "with": "example", "items": [
        {"label": "False fails", "value": 6, "with": "example"},
        {"label": "Real fails", "value": 4, "tone": "bad", "with": "example"}]},
    "p13": {"type": "flow", "items": [
        {"label": "Cable insertion counter", "icon": "count", "with": "example"},
        {"label": "Press height lock", "icon": "lock", "with": "example"},
        {"label": "SOP, PFMEA, control plan", "icon": "clipboard", "tone": "good", "with": 2}]},
    "p14": {"type": "compare", "before": {"label": "Before", "value": 32}, "after": {"label": "After", "value": 4},
            "unit": "port-link failures per 1,000 switches", "note": "Held for 30 production days", "with": 2},
    "p15": {"type": "icons", "items": [
        {"label": "Vague effect", "icon": "warning", "tone": "bad", "with": 0},
        {"label": "Missing functions", "icon": "person", "tone": "bad", "with": 1},
        {"label": "No validation", "icon": "cross", "tone": "bad", "with": 2},
        {"label": "Keep rejected causes", "icon": "clipboard", "tone": "good", "with": "example"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "Which is the best effect to put at the head of a fishbone?",
        "options": ["“Quality problems on the switch line”",
                    "“Port-link failures on Line 3 rose from 5 to 32 per 1,000 this week”",
                    "“The tester is bad”"],
        "correct": 1,
        "explanation": "A good head names one defect, the place, the period and the size, with a baseline. “The "
                       "tester is bad” is already a cause.",
        "q_script": "Teste rápido. Qual destes é o melhor efeito para a cabeça da espinha de peixe? Pense "
                    "alguns segundos.",
        "a_script": "É o segundo. Ele cita um defeito, o local, o período e o tamanho. O último já é uma "
                    "causa.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "After brainstorming, the team votes “operator carelessness” as the top cause. What next?",
        "options": ["Retrain the operators: the team agreed",
                    "Ask what made the error possible, and test causes with evidence",
                    "Add a warning sign at the station"],
        "correct": 1,
        "explanation": "A vote isn't evidence, and carelessness isn't a controllable cause. Ask which process "
                       "condition made the error possible, then prove it.",
        "q_script": "Mais uma, agora um cenário. Após o brainstorm, a equipe vota descuido do operador como "
                    "causa principal. O que deve acontecer a seguir? Pense um pouco.",
        "a_script": "Pergunte o que tornou o erro possível e teste cada causa com evidência. Voto não é "
                    "prova, e descuido não é uma causa que você controla.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
