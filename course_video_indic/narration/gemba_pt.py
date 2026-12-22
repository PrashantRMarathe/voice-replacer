"""gemba in Portuguese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Portuguese neural female voice (pt-BR-FranciscaNeural).

  bash tools/build_hindi.sh gemba_pt --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "gb_pt"
NAME = "gemba_pt"
LANG = "pt"
VOICE = "pt-BR-FranciscaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Portuguese script for the voice. Longest first.
SPOKEN = {
    "Genbutsu": "Guenbútsu",
    "Genjitsu": "Guendjítsu",
    "Hancho": "Rántcho",
    "Gemba": "Guêmba",
    "PPE": "pê pê é",
    "ESD": "é ésse dê",
    "3G": "três gê",
    "G": "gê",
    "A": "á",
    "B": "bê",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "O painel dizia que o turno B era descuidado. O dobro de fones falhava no teste de áudio "
    "que no turno A. O plano era simples. Retreinar o turno B. Ninguém tinha olhado um único "
    "fone com falha. Já viu isso? Nesta aula, você vai aprender Gemba e os 3G por trás dele. "
    "Vai ver como ir ao local real, examinar a coisa real e checar os fatos reais. Vamos "
    "seguir Manoj, supervisor de produção numa linha de fones sem fio."
)
OUTRO_SCRIPT = (
    "Então, três coisas para lembrar. Vá ao local real e observe ciclos reais antes de "
    "decidir. Segure a coisa real e compare com uma boa. E cheque os fatos reais, com "
    "contagens, tempos e denominador. Sua ação desta semana: pegue um problema recorrente e "
    "faça uma visita 3G de trinta minutos. Ótimo trabalho nesta aula. Em seguida, você vai "
    "aprender Hancho, liderança no chão de fábrica."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "Go and See",
        "points": [("Gemba: the real place", "Gemba significa"),
                   ("Genbutsu: the real thing", "Genbutsu significa"),
                   ("Genjitsu: the real facts", "Genjitsu significa")],
        "example": "Manoj's rule: no decision on shift B until he'd held a failed earbud.",
        "example_cue": "Manoj fez uma regra",
        "script": "O Lean tem um hábito simples. Vá e veja, antes de decidir. São três palavras japonesas, "
                  "os 3G. Gemba significa o local real, onde o trabalho acontece. Genbutsu significa a "
                  "coisa real, como a peça com falha. Genjitsu significa os fatos reais. Manoj fez uma "
                  "regra. Nenhuma decisão sobre o turno B antes de segurar um fone com falha na mão. Por "
                  "que isso importa?",
    },
    {
        "key": "p02", "num": 2, "title": "Why Reports Aren't Enough",
        "points": [("Dashboards show symptoms", "Painéis mostram"),
                   ("Reports hide the context", "Relatórios escondem"),
                   ("Facts stop the blame", "E fatos acabam")],
        "example": "The dashboard showed shift B's failures. It didn't show why.",
        "example_cue": "O painel de Manoj",
        "script": "Porque relatórios contam só parte da história. Painéis mostram sintomas, não causas. "
                  "Relatórios escondem a sequência, os improvisos e o contexto. Uma peça, um dispositivo ou "
                  "um posto mostra provas que nenhuma planilha mostra. E fatos acabam com a culpa e com o "
                  "dinheiro gasto na solução errada. O painel de Manoj mostrava que o turno B falhava mais. "
                  "Não mostrava por quê. Então, por onde começar?",
    },
    {
        "key": "p03", "num": 3, "title": "3G in One View",
        "points": [("Where did it happen?", "Gemba pergunta"),
                   ("What exactly was affected?", "Genbutsu pergunta"),
                   ("What actually occurred?", "Genjitsu pergunta")],
        "example": "Line 2 · audio test · left earbud · 22 of 1,100 on shift B",
        "example_cue": "Para Manoj",
        "script": "Pense em cada G como uma pergunta. Gemba pergunta: onde aconteceu? A linha, o posto, a "
                  "etapa. Genbutsu pergunta: o que exatamente foi afetado? A unidade, a peça, a ferramenta. "
                  "Genjitsu pergunta: o que de fato ocorreu? Tempos, contagens e medidas. Para Manoj, era a "
                  "linha dois, o teste de áudio e o fone esquerdo. Vinte e duas falhas em mil e cem, no "
                  "turno B. Então vamos ao local.",
    },
    {
        "key": "p04", "num": 4, "title": "Gemba: The Real Place",
        "points": [("Have a clear question", "Comece com uma pergunta clara"),
                   ("Tell the area owner, wear the PPE", "Avise o dono da área"),
                   ("Watch several full cycles", "Observe vários"),
                   ("Compare with the standard", "Compare o que vê")],
        "example": "Manoj's question: what's different at audio test on shift B?",
        "example_cue": "Manoj tinha uma pergunta",
        "script": "Comece com uma pergunta clara e um processo-alvo. Avise o dono da área que você vai, e "
                  "siga as regras de PPE e ESD. Observe vários ciclos completos, sem interferir. Compare o "
                  "que vê com o trabalho padrão aprovado. Depois faça perguntas neutras e anote cada lacuna "
                  "com hora e local. Manoj tinha uma pergunta curta. O que muda no teste de áudio no turno "
                  "B? Como agir lá?",
    },
    {
        "key": "p05", "num": 5, "title": "Gemba Manners",
        "points": [("não é uma inspeção surpresa", "uma inspeção surpresa"),
                   ("Listen before suggesting", "Escute antes"),
                   ("Never judge from one cycle", "nunca julgue")],
        "example": "Manoj stayed through a full shift B hour, and asked: “What makes this job hard?”",
        "example_cue": "Manoj ficou uma hora inteira no turno B",
        "script": "Uma visita ao Gemba não é uma inspeção surpresa, nem uma caça a culpados. Escute antes "
                  "de sugerir. Não interrompa trabalho crítico. E nunca julgue por um ciclo, porque um "
                  "ciclo pode enganar. Manoj ficou uma hora inteira no turno B. Fez uma pergunta. O que "
                  "torna este trabalho difícil para você? As respostas o surpreenderam. Mas o que você deve "
                  "segurar na mão?",
    },
    {
        "key": "p06", "num": 6, "title": "Genbutsu: The Real Thing",
        "points": [("The failed unit, the part, the tool", "Ou seja, a unidade com falha"),
                   ("Record model, lot, time, station", "Registre modelo"),
                   ("Compare bad with good", "Compare uma unidade ruim")],
        "example": "Failed left earbuds: dull, grainy solder on the speaker wire. Good ones: bright and "
                   "smooth.",
        "example_cue": "Manoj comparou",
        "script": "Segure a coisa real. Ou seja, a unidade com falha, o componente, o dispositivo ou a "
                  "ferramenta. Registre modelo, lote, hora e posto antes de tocar. Inspecione sem alterar "
                  "as provas. Compare uma unidade ruim com uma boa, lado a lado, sob a mesma luz. Manoj "
                  "comparou fones esquerdos com falha e bons. As soldas com falha pareciam foscas e "
                  "granuladas. O que causaria isso?",
    },
    {
        "key": "p07", "num": 7, "title": "Safety Comes First",
        "points": [("Never bypass an interlock", "Nunca anule"),
                   ("Lockout before opening equipment", "Bloqueie antes"),
                   ("ESD handling for electronics", "Manuseie eletrônicos")],
        "example": "Manoj asked the technician to cool and lock out the iron before checking it.",
        "example_cue": "Manoj pediu",
        "script": "Uma regra vale mais que a curiosidade. Nunca anule um intertravamento, nem abra "
                  "equipamento energizado, só para ver. Bloqueie antes, e deixe uma pessoa qualificada "
                  "fazer. Manuseie eletrônicos com proteção ESD, ou vai criar novos defeitos enquanto "
                  "investiga. Manoj pediu ao técnico para esfriar e bloquear a estação de solda antes de "
                  "checar. Prova segura é prova boa. E os fatos?",
    },
    {
        "key": "p08", "num": 8, "title": "Genjitsu: The Real Facts",
        "points": [("Facts, not opinions", "Troque opiniões"),
                   ("contagens com denominador", "Use contagens"),
                   ("A signal isn't proof", "é um sinal")],
        "example": "Shift B: 22 of 1,100 (2.0%). Shift A: 9 of 1,050 (0.9%).",
        "example_cue": "O turno B teve",
        "script": "Troque opiniões por fatos. \"O teste está lento\" é opinião. \"O tempo mediano subiu de "
                  "quarenta e seis para sessenta e um segundos\" é fato. Use contagens com denominador e "
                  "horários confiáveis. O turno B teve vinte e duas falhas em mil e cem. O turno A teve "
                  "nove em cerca de mil. Essa diferença é um sinal para investigar. Mas prova que o turno B "
                  "causou?",
    },
    {
        "key": "p09", "num": 9, "title": "One Connected Investigation",
        "points": [("Define and contain first", "Defina o problema"),
                   ("Place, thing, facts, together", "vá ao local"),
                   ("Test causes before fixing", "Depois teste")],
        "example": "Manoj held suspect earbuds from shift B before anything else.",
        "example_cue": "Manoj segurou",
        "script": "Não. Então use os 3G como uma investigação única, não três caixas para marcar. Defina o "
                  "problema em números e proteja o cliente primeiro. Depois vá ao local, inspecione a coisa "
                  "e reúna os fatos, juntos. Depois teste as causas, antes de mudar algo de vez. Manoj "
                  "segurou primeiro todos os fones suspeitos do turno B. Depois voltou ao posto. O que o "
                  "local mostrou?",
    },
    {
        "key": "p10", "num": 10, "title": "What the Place Showed",
        "points": [("Same people, same method", "seguia o mesmo método"),
                   ("A different soldering tip", "a ponta de solda"),
                   ("Changed on Monday night", "trocada na segunda")],
        "example": "Shift B's iron had a smaller tip from the spares crib. Not the standard one.",
        "example_cue": "Veio do estoque",
        "script": "No início, nada parecia errado. O turno B seguia o mesmo método do turno A, passo a "
                  "passo. Então Manoj olhou de perto a ponta de solda. Era menor que a do posto do turno A. "
                  "Tinha sido trocada na segunda à noite. Veio do estoque de peças, e não era a ponta "
                  "padrão. Uma ponta menor faria uma solda mais fraca? Como você descobriria?",
    },
    {
        "key": "p11", "num": 11, "title": "What the Facts Showed",
        "points": [("Failures by station and time", "Manoj mapeou"),
                   ("Started right after the tip change", "Começaram no turno"),
                   ("A controlled trial confirmed it", "Depois, um teste controlado")],
        "example": "Trial: standard tip 1 failure in 300. Smaller tip: 7 in 300.",
        "example_cue": "Com a ponta padrão",
        "script": "Manoj mapeou cada falha por posto, hora e lote. Começaram no turno após a troca da "
                  "ponta, e só naquele posto. Depois, um teste controlado, aprovado pela engenharia, testou "
                  "as duas pontas. Com a ponta padrão, um fone falhou em trezentos. Com a menor, sete "
                  "falharam. Essa ponta não passava calor suficiente à solda. Então o turno B era "
                  "descuidado?",
    },
    {
        "key": "p12", "num": 12, "title": "3G Feeds Root Cause",
        "points": [("Every why backed by evidence", "cada porquê"),
                   ("Never end at “operator error”", "Nunca pare"),
                   ("Ask what made the error possible", "Pergunte que condição")],
        "example": "Root cause: the spares crib stocked the wrong tip, and the standard didn't name it.",
        "example_cue": "O último porquê de Manoj",
        "script": "Não. Os 3G dão provas reais às suas ferramentas de causa raiz. Nos cinco porquês, cada "
                  "porquê deve se apoiar em algo visto ou medido. Nunca pare em erro do operador ou mais "
                  "treinamento. Pergunte que condição do processo permitiu o erro. O último porquê de Manoj "
                  "foi claro. O estoque tinha a ponta errada, e o padrão não citava o tipo. Então, o que "
                  "ele mudou?",
    },
    {
        "key": "p13", "num": 13, "title": "Fix and Verify",
        "points": [("Correct tip, named on the standard", "citar o tipo de ponta"),
                   ("Tip check at every shift start", "Uma checagem da ponta"),
                   ("Verified over five shifts", "verificou o resultado")],
        "example": "Shift B: 20 per 1,000 down to 8 per 1,000, level with shift A.",
        "example_cue": "As falhas do turno B caíram",
        "script": "A solução foi simples. O padrão passou a citar o tipo de ponta, e o estoque só tinha a "
                  "certa. Uma checagem da ponta entrou na rotina de início de turno. Depois ele verificou o "
                  "resultado em cinco turnos completos, não numa hora boa. As falhas do turno B caíram de "
                  "vinte por mil para oito, igual ao turno A. E o turno B nunca precisou de retreino. Como "
                  "tornar isso um hábito diário?",
    },
    {
        "key": "p14", "num": 14, "title": "The 30-Minute Gemba Walk",
        "points": [("Purpose and safety first", "revise segurança"),
                   ("Observe, then check the thing and data", "observe o processo"),
                   ("Agree containment and an owner", "combine a contenção")],
        "example": "Manoj's question at every stop: “What's the standard, and what's actually happening?”",
        "example_cue": "A pergunta favorita de Manoj",
        "script": "Torne isso trabalho padrão. Numa ronda de trinta minutos, primeiro revise segurança, a "
                  "lacuna e seu objetivo. Depois observe o processo no posto por dez minutos. Inspecione o "
                  "item afetado e cheque os dados principais. Peça causas à equipe, combine a contenção e "
                  "defina responsável e data. A pergunta favorita de Manoj é simples. Qual é o padrão, e o "
                  "que está acontecendo? O que você perguntaria?",
    },
    {
        "key": "p15", "num": 15, "title": "Mistakes to Avoid",
        "points": [("Managing from the dashboard", "Gerir só"),
                   ("Treating one sample as the truth", "Tratar uma amostra"),
                   ("Closing after training", "Fechar um problema")],
        "example": "Manoj now spends his first 30 minutes of every shift at the gemba.",
        "example_cue": "Hoje Manoj passa",
        "script": "Cuidado com alguns erros comuns. Gerir só pelo painel. Confiar em entrevistas, sem "
                  "segurar a peça. Tratar uma amostra como verdade. Mudar ajustes durante a investigação e "
                  "destruir as provas. Fechar um problema após treinar, sem checar se parou. Hoje Manoj "
                  "passa os primeiros trinta minutos de cada turno no Gemba. Você faria o mesmo?",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Gemba", "sub": "Real place", "icon": "walk", "with": 0},
        {"label": "Genbutsu", "sub": "Real thing", "icon": "wave", "with": 1},
        {"label": "Genjitsu", "sub": "Real facts", "icon": "search", "with": 2}]},
    "p02": {"type": "versus", "items": [
        {"label": "Dashboard", "sub": "Shows symptoms", "icon": "chartUp", "with": 0},
        {"label": "The real place", "sub": "Shows causes", "icon": "walk", "tone": "good", "with": 2}]},
    "p03": {"type": "flow", "items": [
        {"label": "Where?", "sub": "Line 2, audio test", "icon": "pin", "with": 0},
        {"label": "What?", "sub": "Left earbud", "icon": "wave", "with": 1},
        {"label": "What occurred?", "sub": "22 of 1,100", "icon": "count", "with": 2}]},
    "p04": {"type": "steps", "items": [
        {"label": "Clear question", "with": 0}, {"label": "Owner, PPE, ESD", "with": 1},
        {"label": "Watch full cycles", "with": 2}, {"label": "Compare with standard", "with": 3}]},
    "p05": {"type": "versus", "items": [
        {"label": "Surprise inspection", "sub": "Hunting for blame", "icon": "cross", "tone": "bad", "with": 0},
        {"label": "Respectful visit", "sub": "“What makes this hard?”", "icon": "person", "tone": "good", "with": "example"}]},
    "p06": {"type": "versus", "items": [
        {"label": "Failed earbud", "sub": "Dull, grainy joint", "icon": "cross", "tone": "bad", "with": "example"},
        {"label": "Good earbud", "sub": "Bright, smooth joint", "icon": "check", "tone": "good", "with": "example"}]},
    "p07": {"type": "icons", "items": [
        {"label": "No bypassed interlocks", "icon": "lock", "with": 0},
        {"label": "Lockout first", "icon": "key", "with": 1},
        {"label": "ESD protection", "icon": "shield", "tone": "good", "with": 2}]},
    "p08": {"type": "bars", "label": "", "note": "Failures per 1,000 earbuds: a signal, not proof", "with": "example", "items": [
        {"label": "Shift A", "value": 9, "with": "example"},
        {"label": "Shift B", "value": 20, "tone": "bad", "with": "example"}]},
    "p09": {"type": "steps", "items": [
        {"label": "Define and contain", "with": 0},
        {"label": "Place", "with": 1}, {"label": "Thing", "with": 1}, {"label": "Facts", "with": 1},
        {"label": "Test causes", "with": 2}]},
    "p10": {"type": "versus", "items": [
        {"label": "Shift B tip", "sub": "Smaller, from the spares crib", "icon": "wrench", "tone": "bad", "with": 1},
        {"label": "Standard tip", "sub": "Shift A", "icon": "check", "tone": "good", "with": 1}]},
    "p11": {"type": "bars", "label": "", "note": "Controlled trial: failures in 300 earbuds", "with": "example", "items": [
        {"label": "Standard tip", "value": 1, "tone": "good", "with": "example"},
        {"label": "Smaller tip", "value": 7, "tone": "bad", "with": "example"}]},
    "p12": {"type": "steps", "items": [
        {"label": "Weak solder joints", "with": 0},
        {"label": "Smaller tip, too little heat", "with": 0},
        {"label": "Wrong tip in the spares crib", "with": "example"},
        {"label": "Tip type not on the standard", "with": "example"}]},
    "p13": {"type": "compare", "before": {"label": "Before", "value": 20}, "after": {"label": "After", "value": 8},
            "unit": "failures per 1,000 earbuds, shift B", "note": "Level with shift A, verified over 5 shifts", "with": "example"},
    "p14": {"type": "timeline", "items": [
        {"label": "Safety, gap, purpose", "sub": "0–5", "icon": "shield", "with": 0, "span": 5},
        {"label": "Observe", "sub": "5–15", "icon": "walk", "with": 1, "span": 10},
        {"label": "Thing and data", "sub": "15–22", "icon": "search", "with": 1, "span": 7},
        {"label": "Causes, owner", "sub": "22–30", "icon": "person", "tone": "good", "with": 2, "span": 8}]},
    "p15": {"type": "icons", "items": [
        {"label": "Dashboard only", "icon": "chartUp", "tone": "bad", "with": 0},
        {"label": "One sample", "icon": "count", "tone": "bad", "with": 1},
        {"label": "Closed after training", "icon": "clipboard", "tone": "bad", "with": 2}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "Which statement is a real fact (Genjitsu)?",
        "options": ["“Shift B is always careless.”",
                    "“The supplier caused it.”",
                    "“18 of 24 failures came from lot B.”"],
        "correct": 2,
        "explanation": "A fact has counts, a denominator and a scope you can check. The others are opinions, and "
                       "the supplier claim is still unproven.",
        "q_script": "Teste rápido. Qual destas afirmações é um fato real? Pense uns segundos.",
        "a_script": "É a última. Tem uma contagem, um denominador e um escopo que dá para checar. As outras "
                    "duas são só opiniões.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "The dashboard shows one shift with twice the defects. The manager wants to retrain that "
                    "shift. What first?",
        "options": ["Retrain them today: the data is clear",
                    "Go to the station, hold the failed units, and check the facts",
                    "Swap the two shifts' operators"],
        "correct": 1,
        "explanation": "A difference between shifts is a signal, not proof. Go and see: the real place, the real "
                       "thing and the real facts, before you decide on any fix.",
        "q_script": "Mais uma, agora um cenário. O painel mostra um turno com o dobro de defeitos. O gerente "
                    "quer retreinar esse turno. O que deve acontecer primeiro? Pense um pouco.",
        "a_script": "Vá e veja. Visite o posto, segure as unidades com falha e cheque os fatos. Uma diferença "
                    "entre turnos é um sinal, não uma prova.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
