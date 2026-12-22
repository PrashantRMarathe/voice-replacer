"""burn_down_chart in Portuguese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Portuguese neural female voice (pt-BR-FranciscaNeural).

  bash tools/build_hindi.sh burn_down_chart_pt --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "bd_pt"
NAME = "burn_down_chart_pt"
LANG = "pt"
VOICE = "pt-BR-FranciscaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Portuguese script for the voice. Longest first.
SPOKEN = {
    "Cycle Time Study": "sáicou táim stâdi",
    "Burn Down Chart": "bârn dáun tchárt",
    "Kaizen": "Káizen",
    "RF": "érre éfe",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "No mês passado, o caminhão saiu faltando oitenta roteadores. Ninguém previu, até sexta à "
    "tarde. Já viu isso? Nesta aula, você vai aprender o Burn Down Chart. Vai ver como "
    "acompanhar o trabalho que falta. Vai ver um atraso no dia dois, não no dia cinco, e "
    "recuperar a tempo. Vamos seguir Sneha, supervisora numa linha de roteadores Wi-Fi, "
    "garantindo que isso nunca mais aconteça."
)
OUTRO_SCRIPT = (
    "Então, três coisas para lembrar. Trace a linha ideal primeiro, e nunca a redesenhe para "
    "parecer melhor. Conte só o trabalho realmente concluído e bom. E quando a linha subir "
    "acima da ideal, aja no mesmo dia, com um responsável. Sua ação desta semana: escolha um "
    "trabalho com prazo e trace o burn-down dele antes do turno de amanhã. Ótimo trabalho "
    "nesta aula. A seguir, você vai aprender o Cycle Time Study."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What a Burn-Down Shows",
        "points": [("Work left vs time available", "quanto trabalho falta"),
                   ("Up: work remaining. Across: time", "O eixo vertical"),
                   ("The line falls toward zero", "a linha deve cair")],
        "example": "Sneha's chart: a whiteboard beside the line, visible to every shift.",
        "example_cue": "Sneha desenha o dela",
        "script": "A ideia é esta. Um burn-down mostra quanto trabalho falta, contra o tempo que você tem. "
                  "O eixo vertical é o trabalho restante. O eixo horizontal é o tempo. Conforme a equipe "
                  "termina, a linha deve cair até zero. Só isso. Simples, mas poderoso. Sneha desenha o "
                  "dela num quadro ao lado da linha, para todo turno ver. Então, por que o Lean gosta tanto "
                  "de um gráfico tão simples?",
    },
    {
        "key": "p02", "num": 2, "title": "Why Lean Uses It",
        "points": [("A target becomes a visible path", "transforma uma meta num caminho"),
                   ("See a gap while it's small", "Você vê a lacuna"),
                   ("Focus on the constraint", "focar sua equipe")],
        "example": "Last month: only a due date. The gap showed up on Friday afternoon.",
        "example_cue": "No mês passado, Sneha",
        "script": "Porque transforma uma meta num caminho visível. Só a data de entrega não diz nada, até "
                  "ser perdida. O burn-down mostra todo dia se você está no ritmo. Você vê a lacuna "
                  "enquanto ainda é pequena. E pode focar sua equipe na única restrição que impede o "
                  "fechamento. No mês passado, Sneha só tinha uma data. Achou a lacuna na sexta. Quanto "
                  "valeriam dois dias a mais para você?",
    },
    {
        "key": "p03", "num": 3, "title": "What It's For",
        "points": [("Remaining work visible to everyone", "Torna o trabalho restante visível"),
                   ("Actual progress vs required pace", "Compara o progresso real"),
                   ("Catch delays early", "Pega atrasos cedo"),
                   ("Recovery backed by facts", "apoia suas ações de recuperação")],
        "example": "The goal: every planned unit reaches zero by the due date.",
        "example_cue": "A meta é simples",
        "script": "Então, o que um burn-down faz por você? Torna o trabalho restante visível para toda a "
                  "equipe, não só para o planejador. Compara o progresso real com o ritmo necessário. Pega "
                  "atrasos cedo, quando recuperar ainda é barato. E apoia suas ações de recuperação com "
                  "fatos, não sensações. A meta é simples. Toda unidade planejada chega a zero até a data. "
                  "Vamos ver o que tem no gráfico.",
    },
    {
        "key": "p04", "num": 4, "title": "The Five Elements",
        "points": [("Axes: work remaining, time", "O eixo vertical"),
                   ("Ideal line: the pace you need", "A linha ideal"),
                   ("Actual line: what really happened", "A linha real"),
                   ("Gap: actual minus ideal", "a lacuna é")],
        "example": "Sneha tracks routers still waiting to finish, day by day.",
        "example_cue": "Sneha acompanha os roteadores",
        "script": "Um burn-down tem cinco partes. O eixo vertical é o trabalho restante, em unidades, "
                  "defeitos, ações ou horas. O eixo horizontal é o tempo, em turnos, dias ou semanas. A "
                  "linha ideal é o ritmo necessário. A linha real é o que aconteceu de fato. E a lacuna é a "
                  "distância entre elas. Sneha acompanha os roteadores ainda por terminar, dia a dia. Que "
                  "unidade você contaria na sua linha?",
    },
    {
        "key": "p05", "num": 5, "title": "Sneha's Challenge",
        "points": [("1,000 routers in work in progress", "Mil roteadores"),
                   ("5 working days to the truck", "O caminhão sai"),
                   ("Remaining = planned − completed", "Trabalho restante é igual")],
        "example": "Day 0: nothing completed, 1,000 routers remaining.",
        "example_cue": "No dia zero",
        "script": "Este é o desafio da Sneha no mês. Mil roteadores estão parados em processo. Ainda "
                  "precisam de teste final e embalagem, e só contam as unidades boas. O caminhão sai em "
                  "cinco dias úteis. A conta começa simples. Trabalho restante é igual ao total planejado, "
                  "menos o que já foi concluído. No dia zero, nada está pronto, então restam os mil. "
                  "Consegue adivinhar o ritmo diário que ela precisa?",
    },
    {
        "key": "p06", "num": 6, "title": "The Ideal Burn Rate",
        "points": [("Rate = total work ÷ periods", "trabalho total dividido"),
                   ("1,000 ÷ 5 = 200 a day", "Duzentos por dia"),
                   ("Draw it first, never redraw it", "Trace antes")],
        "example": "Ideal line: 1,000 → 800 → 600 → 400 → 200 → 0",
        "example_cue": "Então a linha ideal dela",
        "script": "A taxa ideal é o trabalho total dividido pelos períodos que você tem. Para Sneha, são "
                  "mil roteadores em cinco dias. Duzentos por dia. Então a linha ideal dela cai a zero em "
                  "cinco degraus iguais. Essa reta é o plano dela. Trace antes do trabalho começar, e nunca "
                  "redesenhe para parecer melhor. Se mudar o plano, você esconde a lacuna. E o que "
                  "aconteceu depois de dois dias?",
    },
    {
        "key": "p07", "num": 7, "title": "Day Two: Finding the Gap",
        "points": [("Completed: 320", "A equipe dela concluiu"),
                   ("Remaining: 680. Ideal: 600", "Então restam seiscentos e oitenta"),
                   ("Gap: 80 behind plan", "A lacuna é"),
                   ("Three days to recover, quality intact", "Ela tem três dias")],
        "example": "Spotted on Tuesday, not Friday.",
        "example_cue": "ela sabe na terça",
        "script": "No fim do dia dois, Sneha atualiza o gráfico. A equipe dela concluiu trezentos e vinte "
                  "roteadores. Então restam seiscentos e oitenta. Mas a linha ideal diz que deveriam restar "
                  "seiscentos. A lacuna é de oitenta roteadores atrás do plano. É um desastre? Não, mas é "
                  "um sinal. Ela tem três dias para recuperar, sem economizar na qualidade. E ela sabe na "
                  "terça, não na sexta.",
    },
    {
        "key": "p08", "num": 8, "title": "Reading the Lines",
        "points": [("Above ideal: behind. Find the constraint", "linha real fica acima"),
                   ("Below ideal: ahead. Confirm quality", "Se fica abaixo"),
                   ("Ahead with bad units isn't ahead", "Estar adiantado com unidades ruins")],
        "example": "Sneha's line sits above the ideal. What's stopping routers from finishing?",
        "example_cue": "A linha da Sneha estava acima",
        "script": "Então, como ler as linhas? Se a linha real fica acima da ideal, resta mais trabalho que "
                  "o planejado. Ache a restrição e defina uma ação de recuperação. Se fica abaixo, você "
                  "está adiantado. Ótimo, mas confirme a qualidade e mantenha o ritmo. Estar adiantado com "
                  "unidades ruins não é estar adiantado. A linha da Sneha estava acima. Então a pergunta "
                  "foi simples. O que impede os roteadores de terminar? O que você checaria primeiro?",
    },
    {
        "key": "p09", "num": 9, "title": "Flat Lines & Reaching Zero",
        "points": [("Flat line: nothing closed", "Uma linha plana significa"),
                   ("Check stoppage, owner, data", "Então verifique se houve parada"),
                   ("At zero: verify, then close", "quando a linha chega a zero")],
        "example": "Wednesday: Sneha's line went flat for a whole shift.",
        "example_cue": "Na quarta",
        "script": "Mais dois padrões importam. Uma linha plana significa que nada fechou. Ou o trabalho "
                  "parou, ou ninguém atualizou o gráfico. Às vezes, os dois. Então verifique se houve "
                  "parada, o responsável e os dados. E quando a linha chega a zero? Não só comemore. "
                  "Confirme que toda unidade atende ao critério de aceite e feche formalmente. Na quarta, a "
                  "linha da Sneha ficou plana um turno inteiro. Consegue adivinhar por quê?",
    },
    {
        "key": "p10", "num": 10, "title": "The Daily Review",
        "points": [("Update and compare", "Atualize, registrando"),
                   ("Explain the main cause", "Explique a causa principal"),
                   ("Act: an owner and a due time", "Aja, com um responsável"),
                   ("Confirm at the next update", "Depois confirme")],
        "example": "Sneha runs the review in 10 minutes, at the start of every shift.",
        "example_cue": "Sneha faz isso",
        "script": "Antes de descobrir, eis o hábito que pega isso. Um gráfico só ajuda se você o revisa do "
                  "mesmo jeito todo dia. Atualize, registrando o que foi concluído e recalculando o que "
                  "falta. Compare o real com o ideal. Explique a causa principal de qualquer lacuna ruim. "
                  "Aja, com um responsável e um prazo. Depois confirme, na próxima atualização, que a linha "
                  "está voltando. Sneha faz isso em dez minutos, no início de cada turno. E você?",
    },
    {
        "key": "p11", "num": 11, "title": "Sneha's Recovery",
        "points": [("Constraint: one RF tester down", "Uma estação de teste RF"),
                   ("Second tester, priority staffing", "Um técnico ativou"),
                   ("One named owner updates the chart", "Ela nomeou um responsável")],
        "example": "Friday: zero routers remaining, a few hours before the truck.",
        "example_cue": "Na sexta",
        "script": "Eis o que a linha plana de quarta significava. Uma estação de teste RF estava parada "
                  "para calibração. Os roteadores se acumularam na frente dela. E ninguém atualizou o "
                  "gráfico, porque ninguém foi designado. Sneha resolveu os dois. Um técnico ativou outro "
                  "testador, e o teste ganhou prioridade de pessoal. Ela nomeou um responsável para "
                  "atualizar o gráfico num horário fixo. Na sexta, a linha zerou, poucas horas antes do "
                  "caminhão. Onde mais você usaria isso?",
    },
    {
        "key": "p12", "num": 12, "title": "Where to Use It",
        "points": [("A clear start, a clear finish, a deadline", "sempre que o trabalho tiver"),
                   ("Production: work in progress, recovery", "Zerar o trabalho em processo"),
                   ("Quality: critical defects to zero", "Fechar todo defeito crítico"),
                   ("Maintenance and kaizen actions", "Concluir ações de manutenção")],
        "example": "Sneha's quality team now burns down open defects to zero before shipment.",
        "example_cue": "A equipe de qualidade da Sneha",
        "script": "O burn-down não é só para produção. Use sempre que o trabalho tiver uma quantidade "
                  "inicial clara, um fim claro e um prazo. Zerar o trabalho em processo antes de um setup. "
                  "Recuperar um déficit antes do corte de expedição. Fechar todo defeito crítico antes do "
                  "embarque. Concluir ações de manutenção, ou tarefas de Kaizen, antes de uma revisão. A "
                  "equipe de qualidade da Sneha agora faz burn-down de defeitos também. O que tem prazo na "
                  "sua área esta semana?",
    },
    {
        "key": "p13", "num": 13, "title": "Honest Data",
        "points": [("One unit, a frozen starting quantity", "Use uma única unidade"),
                   ("Define “complete” before you start", "Defina exatamente quando"),
                   ("Count only good output", "conte só o que atende")],
        "example": "Routers waiting for retest: not counted as complete.",
        "example_cue": "Na quinta",
        "script": "Um gráfico só é tão honesto quanto seus dados. Use uma única unidade de medida do início "
                  "ao fim. Congele a quantidade inicial, a não ser que uma mudança de escopo seja aprovada. "
                  "Defina exatamente quando algo conta como concluído. E conte só o que atende à qualidade. "
                  "Na quinta, a equipe da Sneha quis contar roteadores esperando reteste. Ela disse não. "
                  "Meio feito não é feito, e unidade reprovada também não. Você teria contado?",
    },
    {
        "key": "p14", "num": 14, "title": "Common Mistakes",
        "points": [("Changing the starting quantity", "Mudar a quantidade inicial"),
                   ("Late or irregular updates", "Atualizar tarde"),
                   ("Counting partial or rejected units", "Contar trabalho parcial"),
                   ("A chart with no actions", "E um gráfico sem ações")],
        "example": "Sneha logs approved scope changes in a separate box beside her chart.",
        "example_cue": "Sneha registra as mudanças",
        "script": "Cuidado com alguns erros comuns. Mudar a quantidade inicial esconde a lacuna original. "
                  "Atualizar tarde faz você reagir depois que o atraso cresceu. Contar trabalho parcial, ou "
                  "unidades rejeitadas, faz o progresso parecer melhor do que é. E um gráfico sem ações é "
                  "só um relatório. Sneha registra as mudanças de escopo aprovadas num quadro separado ao "
                  "lado. A lacuna original continua visível. Que erro você já viu?",
    },
    {
        "key": "p15", "num": 15, "title": "Strengths, Limits & Checklist",
        "points": [("Simple, fast, an early warning", "O burn-down é simples"),
                   ("Won't find the root cause by itself", "não explica a causa raiz"),
                   ("Define, confirm, calculate, name an owner", "eis seu checklist"),
                   ("Update, act, close only at zero", "Depois atualize")],
        "example": "Sneha pins this checklist beside every new chart.",
        "example_cue": "Sneha fixa esse checklist",
        "script": "Então, qual o veredito? O burn-down é simples, rápido de ler, e avisa antes da data de "
                  "entrega. Mas não explica a causa raiz sozinho. E depende de atualizações honestas e em "
                  "dia. Então, eis seu checklist. Defina o trabalho, e o que é concluído. Confirme a "
                  "quantidade inicial e a data. Calcule a taxa ideal e nomeie um responsável. Depois "
                  "atualize, aja, e feche só no zero. Sneha fixa esse checklist ao lado de cada novo "
                  "gráfico.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Work left", "icon": "stack", "with": 0},
        {"label": "Time available", "icon": "clock", "with": 1},
        {"label": "Falls to zero", "icon": "chartDown", "tone": "good", "with": 2}]},
    "p02": {"type": "versus", "items": [
        {"label": "Only a due date", "sub": "Gap found on Friday", "icon": "calendar", "tone": "bad", "with": "example"},
        {"label": "A burn-down", "sub": "Gap seen while it's small", "icon": "chartDown", "tone": "good", "with": 1}]},
    "p03": {"type": "icons", "items": [
        {"label": "Visible to all", "icon": "search", "with": 0},
        {"label": "Actual vs pace", "icon": "scale", "with": 1},
        {"label": "Early warning", "icon": "warning", "with": 2},
        {"label": "Facts, not feelings", "icon": "clipboard", "with": 3}]},
    "p04": {"type": "icons", "items": [
        {"label": "Work remaining", "sub": "Vertical axis", "icon": "stack", "with": 0},
        {"label": "Time", "sub": "Horizontal axis", "icon": "calendar", "with": 0},
        {"label": "Ideal line", "icon": "chartDown", "with": 1},
        {"label": "Actual line", "icon": "pin", "with": 2},
        {"label": "Gap", "icon": "scale", "tone": "bad", "with": 3}]},
    "p05": {"type": "stat", "value": 1000, "icon": "box", "label": "routers in work in progress",
            "unit": "5 working days to the truck", "with": 0},
    "p06": {"type": "bars", "label": "", "note": "Ideal line: 200 fewer routers each day", "with": "example", "items": [
        {"label": "Day 0", "value": 1000, "with": "example"},
        {"label": "Day 1", "value": 800, "with": "example"},
        {"label": "Day 2", "value": 600, "with": "example"},
        {"label": "Day 3", "value": 400, "with": "example"},
        {"label": "Day 4", "value": 200, "with": "example"},
        {"label": "Day 5", "value": 0, "tone": "good", "with": "example"}]},
    "p07": {"type": "bars", "label": "", "note": "Routers remaining, end of day 2: 80 behind plan", "items": [
        {"label": "Ideal", "value": 600, "tone": "good", "with": 1},
        {"label": "Actual", "value": 680, "tone": "bad", "with": 1}]},
    "p08": {"type": "versus", "items": [
        {"label": "Above ideal", "sub": "Behind: find the constraint", "icon": "chartUp", "tone": "bad", "with": 0},
        {"label": "Below ideal", "sub": "Ahead: confirm quality", "icon": "chartDown", "tone": "good", "with": 1}]},
    "p09": {"type": "flow", "items": [
        {"label": "Flat line", "sub": "Nothing closed", "icon": "warning", "tone": "bad", "with": 0},
        {"label": "Stoppage? Owner? Data?", "icon": "search", "with": 1},
        {"label": "At zero: verify, close", "icon": "check", "tone": "good", "with": 2}]},
    "p10": {"type": "steps", "items": [
        {"label": "Update", "with": 0}, {"label": "Compare", "with": 0},
        {"label": "Explain", "with": 1}, {"label": "Act", "with": 2},
        {"label": "Confirm", "with": 3}]},
    "p11": {"type": "flow", "items": [
        {"label": "RF tester down", "icon": "test", "tone": "bad", "with": 0},
        {"label": "Second tester online", "icon": "wrench", "with": 1},
        {"label": "One chart owner", "icon": "person", "with": 2}],
        "then": {"type": "stat", "value": 0, "icon": "check", "label": "routers remaining on Friday",
                 "unit": "a few hours before the truck", "with": "example"}},
    "p12": {"type": "icons", "items": [
        {"label": "Work in progress", "icon": "box", "with": 1},
        {"label": "Shortfall recovery", "icon": "chartUp", "with": 1},
        {"label": "Critical defects", "icon": "warning", "with": 2},
        {"label": "Maintenance, kaizen", "icon": "wrench", "with": 3}]},
    "p13": {"type": "icons", "items": [
        {"label": "One unit, frozen start", "icon": "lock", "with": 0},
        {"label": "“Complete” defined", "icon": "clipboard", "with": 1},
        {"label": "Good output only", "icon": "check", "tone": "good", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Waiting for retest", "sub": "Not complete", "icon": "cross", "tone": "bad", "with": "example"},
            {"label": "Passed and packed", "sub": "Counts", "icon": "check", "tone": "good", "with": "example"}]}},
    "p14": {"type": "icons", "items": [
        {"label": "Moved start quantity", "icon": "stack", "tone": "bad", "with": 0},
        {"label": "Late updates", "icon": "clock", "tone": "bad", "with": 1},
        {"label": "Partial or rejected", "icon": "trash", "tone": "bad", "with": 2},
        {"label": "No actions", "icon": "cross", "tone": "bad", "with": 3}]},
    "p15": {"type": "doc", "items": [
        {"label": "Define the work and “complete”", "icon": "clipboard", "with": 2},
        {"label": "Confirm start quantity and date", "icon": "calendar", "with": 2},
        {"label": "Ideal rate, one owner", "icon": "person", "with": 2},
        {"label": "Update, act, close only at zero", "icon": "check", "with": 3}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "800 units must be cleared in 4 days. After day 2, 340 are done. Where is the team?",
        "options": ["60 units ahead of plan", "60 units behind plan", "Exactly on plan"],
        "correct": 1,
        "explanation": "Ideal remaining at day 2 = 800 − 2 × 200 = 400. Actual remaining = 800 − 340 = 460. 460 "
                       "− 400 = 60 behind plan.",
        "q_script": "Teste rápido. Oitocentas unidades precisam sair em quatro dias. Depois do dia dois, "
                    "trezentas e quarenta estão prontas. Onde está a equipe? Pense alguns segundos.",
        "a_script": "Estão sessenta unidades atrasadas. Deveriam restar quatrocentas, mas ainda restam "
                    "quatrocentas e sessenta. A linha real está acima da ideal.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "A defect burn-down has been flat for two days. What should the team check first?",
        "options": ["Nothing: a flat line means things are stable",
                    "Whether work stopped, who owns it, and whether the data was updated",
                    "Redraw the ideal line to match reality"],
        "correct": 1,
        "explanation": "A flat line means nothing closed. Check for a stoppage, the owner and the data. "
                       "Redrawing the ideal line only hides the gap.",
        "q_script": "Mais uma, agora um cenário. Um burn-down de defeitos está plano há dois dias. O que a "
                    "equipe deve verificar primeiro? Pense um pouco.",
        "a_script": "Veja se o trabalho parou, quem é o responsável, e se alguém atualizou os dados. "
                    "Redesenhar a linha ideal só esconderia a lacuna.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
