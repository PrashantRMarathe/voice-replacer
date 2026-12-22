"""ishikawa in Russian, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Russian neural female voice (ru-RU-SvetlanaNeural).

  bash tools/build_hindi.sh ishikawa_ru --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "ik_ru"
NAME = "ishikawa_ru"
LANG = "ru"
VOICE = "ru-RU-SvetlanaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Russian script for the voice. Longest first.
SPOKEN = {
    "Kaoru Ishikawa": "Каору Исикава",
    "Ishikawa": "Исикава",
    "Pareto": "Парето",
    "Jidoka": "дзидока",
    "Gemba": "гемба",
    "PFMEA": "пи-эф-эм-и-эй",
    "SOP": "эс-о-пи",
    "ESD": "и-эс-ди",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Отказы теста портов на линии коммутаторов выросли вшестеро за неделю. Первое совещание "
    "шло два часа. Итог — одно решение. Купить новый тестер. Знакомо? Тема урока — диаграмма "
    "Исикавы, или рыбья кость. Вы научитесь широко искать причины и доказывать настоящие, "
    "прежде чем потратить хоть рупию. Наш пример — Нихил, инженер по качеству на линии "
    "сетевых коммутаторов."
)
OUTRO_SCRIPT = (
    "Итак, три вещи. Начните с чёткого измеримого следствия в голове. Ищите широко по шести "
    "М, без поиска виноватых. Каждая кость — догадка, пока её не докажут. Задание на неделю. "
    "Нарисуйте рыбью кость для одной повторяющейся проблемы и выберите три причины для "
    "проверки. Отличная работа! Дальше — дзидока."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What a Fishbone Is",
        "points": [("One problem at the head", "В голове одна проблема"),
                   ("Possible causes on the bones", "возможные причины"),
                   ("A team thinking tool", "Это командный инструмент")],
        "example": "Nikhil's problem: network switches failing the port-link test.",
        "example_cue": "Проблема Нихила",
        "script": "Диаграмма Исикавы похожа на скелет рыбы. В голове одна проблема. Все возможные причины "
                  "отходят от костей, по группам. Это командный инструмент: весь поиск виден на одной "
                  "странице. Он не даёт хвататься за первую идею. Проблема Нихила: коммутаторы не проходили "
                  "тест связи портов. Откуда взялся этот инструмент?",
    },
    {
        "key": "p02", "num": 2, "title": "Origins, and Its Limits",
        "points": [("Kaoru Ishikawa, quality pioneer", "Каору Исикава"),
                   ("One of seven basic quality tools", "семи базовых инструментов качества"),
                   ("Shows possible causes, proves nothing", "не доказывает ни одной")],
        "example": "Buying a new tester was a guess. The fishbone would make it one guess among many.",
        "example_cue": "Покупка тестера",
        "script": "Его сделал популярным Каору Исикава, японский эксперт по качеству. Это один из семи "
                  "базовых инструментов качества. Но главное вот что. Он показывает возможные причины и не "
                  "доказывает ни одной. Доказательства дают наблюдения, измерения и испытания. Покупка "
                  "тестера была лишь догадкой. Рыбья кость сделала бы её одной из многих. Так как выглядит "
                  "рыба?",
    },
    {
        "key": "p03", "num": 3, "title": "Anatomy of the Fish",
        "points": [("Head: the effect", "Голова — это следствие"),
                   ("Spine and major bones: cause families", "Хребет связывает"),
                   ("Minor bones: specific causes", "Малые кости")],
        "example": "Write a cause as “suspected” until it's proven.",
        "example_cue": "Правило Нихила",
        "script": "Читайте слева направо. Голова — это следствие, проблема, которую надо решить. Хребет "
                  "связывает с ней всё. Большие кости — группы причин, например машина или метод. Малые "
                  "кости — конкретные причины, а мелкие идут ещё глубже. Правило Нихила простое. Каждая "
                  "причина — подозрение, пока не доказана. Что пишут в голову?",
    },
    {
        "key": "p04", "num": 4, "title": "A Sharp Effect",
        "points": [("What, where, when, how much", "Скажите, что отказывает"),
                   ("A baseline and a denominator", "Добавьте базу"),
                   ("One defect mode at a time", "Один вид дефекта")],
        "example": "“Port-link failures on switch Line 3 rose from 5 to 32 per 1,000 this week.”",
        "example_cue": "Нихил написал",
        "script": "Размытая голова — размытая рыба. «Качество плохое» не поможет никому. Скажите, что "
                  "отказывает, где, когда и сколько. Добавьте базу и ясный знаменатель. Один вид дефекта за "
                  "раз. Нихил написал одну фразу. Отказы связи портов на третьей линии выросли с пяти до "
                  "тридцати двух на тысячу за неделю. Видите, насколько это точнее?",
    },
    {
        "key": "p05", "num": 5, "title": "The 6M: People, Machine, Method",
        "points": [("People: skill, workload, handover", "Люди: навыки"),
                   ("Machine: wear, settings, maintenance", "Машина: износ"),
                   ("Method: sequence, SOP, changeover", "Метод: порядок")],
        "example": "Use the families as prompts, not rigid boxes.",
        "example_cue": "Это подсказки",
        "script": "Обычно берут шесть групп, шесть М. Люди: навыки, обучение, нагрузка, передача смен. "
                  "Машина: износ оснастки, настройки, обслуживание, софт. Метод: порядок, SOP, переналадки, "
                  "проверки наладки. По каждой группе спросите команду. Объясняет ли это наше следствие? "
                  "Это подсказки, а не жёсткие рамки. Причина может касаться двух групп. А другие три М?",
    },
    {
        "key": "p06", "num": 6, "title": "Material, Measurement, Environment",
        "points": [("Material: supplier, lot, handling", "Материал: разброс"),
                   ("Measurement: gauges, test limits, false rejects", "Измерение: калибры"),
                   ("Environment: ESD, humidity, dust, heat", "Среда:")],
        "example": "Measurement is the one teams forget. Is the tester itself telling the truth?",
        "example_cue": "Про измерение",
        "script": "Материал: разброс поставщиков, не та партия, повреждения при перемещении. Измерение: "
                  "калибры, пределы теста, поверка, ложный брак. Среда: ESD, влажность, пыль, свет и жара. "
                  "Про измерение команды забывают чаще всего. Говорит ли сам тестер правду? Помните этот "
                  "вопрос. Изношенная оснастка может браковать годные изделия весь день. Что собрать до "
                  "рисования?",
    },
    {
        "key": "p07", "num": 7, "title": "Collect Evidence First",
        "points": [("A Pareto of defect types", "Парето"),
                   ("Split by shift, lot, station, tester", "Разбейте данные"),
                   ("Compare good units with bad", "Сравните годные изделия")],
        "example": "Failures clustered on two of the four test stations.",
        "example_cue": "Первая разбивка Нихила",
        "script": "Принесите данные. Начните с Парето видов дефектов, чтобы взяться за самый крупный. "
                  "Разбейте данные по сменам, партиям, станциям и тестерам. Сравните годные изделия с "
                  "плохими, бок о бок. Первая разбивка Нихила удивила. Большинство отказов дали лишь две "
                  "станции из четырёх. Что бы вы заподозрили уже по этому?",
    },
    {
        "key": "p08", "num": 8, "title": "Build It: Eight Steps",
        "points": [("Define the effect, gather the team", "Определите следствие"),
                   ("Draw the bones, brainstorm, no blame", "Нарисуйте голову"),
                   ("Ask why, merge, prioritize", "Спрашивайте, почему это могло"),
                   ("Assign owners to test causes", "Назначьте ответственного")],
        "example": "Nikhil's team: production, quality, test, maintenance and stores.",
        "example_cue": "В команде Нихила",
        "script": "Стройте за восемь шагов. Определите следствие и соберите межфункциональную команду. "
                  "Нарисуйте голову, хребет и группы. Ищите причины без споров и обвинений. Спрашивайте, "
                  "почему это могло случиться, чтобы идти глубже. Объедините дубли, приоритеты — по данным. "
                  "Назначьте ответственного за проверку каждой причины. В команде Нихила были производство, "
                  "качество, тест, обслуживание и склад. Зачем склад?",
    },
    {
        "key": "p09", "num": 9, "title": "Nikhil's Fishbone",
        "points": [("Machine: press-fit height drift", "Машина: пресс"),
                   ("Measurement: worn test cables", "Измерение: петлевые"),
                   ("Material, method, people, environment", "На других костях")],
        "example": "Twenty-three possible causes in forty minutes.",
        "example_cue": "За сорок минут",
        "script": "Проблемы материала часто начинаются на складе. Вот что нашла команда. Машина: пресс для "
                  "запрессовки, у которого мог уходить упор по высоте. Измерение: петлевые тестовые кабели, "
                  "подключённые тысячи раз. На других костях — новая партия портов, нет проверки посадки, "
                  "временная бригада и записи ESD. За сорок минут — двадцать три возможные причины. Что "
                  "проверить первым?",
    },
    {
        "key": "p10", "num": 10, "title": "Fishbone, Then Five Whys",
        "points": [("Fishbone goes wide", "Рыбья кость идёт вширь"),
                   ("Five whys goes deep", "Пять почему идут вглубь"),
                   ("Never stop at operator error", "никогда не останавливайтесь")],
        "example": "Why worn cables? No change limit. Why? Cables weren't in the maintenance plan.",
        "example_cue": "Возьмём тестовые кабели",
        "script": "Сочетайте два инструмента. Рыбья кость идёт вширь и находит кандидатов. Пять почему идут "
                  "вглубь по одному пути. Возьмём тестовые кабели. Почему изношены? Их никто не менял. "
                  "Почему? Их не было в плане обслуживания. И никогда не останавливайтесь на ошибке "
                  "оператора. Спросите, что сделало её возможной. Но убедительная цепочка ещё не "
                  "доказательство. Как доказать причину?",
    },
    {
        "key": "p11", "num": 11, "title": "Prove It: The Evidence Ladder",
        "points": [("Observe it at the gemba", "Наблюдайте условия на гемба"),
                   ("Trace and measure", "Привяжите отказы"),
                   ("Experiment, then replicate", "Проведите контролируемый")],
        "example": "Votes don't count. A single good trial isn't proof either.",
        "example_cue": "Голоса — не доказательство",
        "script": "Поднимайтесь по лестнице доказательств. Наблюдайте условия на гемба. Привяжите отказы к "
                  "партиям, сменам, станциям и оборудованию. Измеряйте поверенными приборами. Проведите "
                  "контролируемый опыт, меняя один фактор за раз. Затем повторите, чтобы показать, что "
                  "эффект правда уходит. Голоса — не доказательство. И одно удачное испытание тоже. Так что "
                  "доказал Нихил?",
    },
    {
        "key": "p12", "num": 12, "title": "Two Causes, Both Real",
        "points": [("Worn cables: false failures", "Новые кабели сразу"),
                   ("Press height drift: real failures", "упор пресса"),
                   ("Causes can coexist", "Две причины")],
        "example": "Retest with new cables: 6 of 10 'failed' switches passed. The other 4 had shallow ports.",
        "example_cue": "Он перепроверил",
        "script": "Он перепроверил десять отказавших коммутаторов с новыми кабелями. Шесть прошли. Новые "
                  "кабели сразу убрали ложные отказы. Четыре отказали по-настоящему. Их порты сидели мелко: "
                  "упор пресса ушёл. Две причины, обе реальные, одновременно. Так бывает чаще, чем кажется. "
                  "Исправив одну, оставишь полпроблемы. Новый тестер не исправил бы ни одну. Какие меры вы "
                  "бы приняли?",
    },
    {
        "key": "p13", "num": 13, "title": "Strong Corrective Actions",
        "points": [("Design it out before retraining", "Исключите причину конструкцией"),
                   ("Locks, interlocks, counters", "Замки, блокировки"),
                   ("Update SOP, PFMEA, control plan", "обновите SOP")],
        "example": "Cable insertion counter with a change limit. Press height check and lock at every shift "
                   "start.",
        "example_cue": "Команда Нихила поставила",
        "script": "Исключите причину конструкцией, а не напоминаниями или переобучением. Замки, блокировки, "
                  "счётчики, оснастка. Затем вместе обновите SOP, PFMEA, план управления и обучение. "
                  "Команда Нихила поставила на каждый тестовый кабель счётчик подключений с пределом "
                  "замены. А высоту пресса проверяли и фиксировали в начале каждой смены. Как узнать, что "
                  "это сработало?",
    },
    {
        "key": "p14", "num": 14, "title": "Prove It Worked",
        "points": [("Set the target before you start", "Задайте цель"),
                   ("A fixed window and sample size", "фиксированное окно"),
                   ("32 → 4 per 1,000, held for 30 days", "Отказы упали")],
        "example": "Zero false failures from worn cables, over 30 production days.",
        "example_cue": "И ни одного",
        "script": "Задайте цель до изменения, а не после результатов. Определите фиксированное окно и объём "
                  "выборки. Нихил взял тридцать производственных дней. Он ещё проверил счётчик изношенным "
                  "кабелем, чтобы доказать блокировку. Отказы упали с тридцати двух на тысячу до четырёх и "
                  "держались. И ни одного ложного отказа из-за изношенного кабеля. Бюджет на тестер "
                  "вернулся в ящик. Каких ошибок избегать?",
    },
    {
        "key": "p15", "num": 15, "title": "Mistakes and Best Practices",
        "points": [("Vague effects and mixed defects", "Размытое следствие"),
                   ("Missing functions in the room", "Без обслуживания"),
                   ("No validation after the session", "Остановка после")],
        "example": "Keep rejected causes on the chart, with the evidence that ruled them out.",
        "example_cue": "Отвергнутые причины",
        "script": "Остерегайтесь нескольких ошибок. Размытое следствие или смесь дефектов. Без "
                  "обслуживания, теста или склада. «Небрежность оператора» вместо взгляда на систему. "
                  "Остановка после мозгового штурма, без проверок и ответственных. Отвергнутые причины "
                  "оставьте на схеме, с доказательствами против них. Следующая команда скажет спасибо. "
                  "Какую ошибку видели вы?",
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
        "q_script": "Быстрая проверка. Какое следствие лучше всего для головы рыбьей кости? Подумайте пару "
                    "секунд.",
        "a_script": "Второе. В нём один дефект, место, период и размер. Последнее — это уже причина.",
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
        "q_script": "Ещё один, это ситуация. После мозгового штурма команда голосует за небрежность оператора "
                    "как главную причину. Что дальше? Подумайте.",
        "a_script": "Спросите, что сделало ошибку возможной, и проверьте каждую причину фактами. Голос — не "
                    "доказательство, а небрежностью управлять нельзя.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
