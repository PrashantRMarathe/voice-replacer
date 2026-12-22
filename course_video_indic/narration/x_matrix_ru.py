"""x_matrix in Russian, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Russian neural female voice (ru-RU-SvetlanaNeural).

  bash tools/build_hindi.sh x_matrix_ru --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "xm_ru"
NAME = "x_matrix_ru"
LANG = "ru"
VOICE = "ru-RU-SvetlanaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Russian script for the voice. Longest first.
SPOKEN = {
    "Hoshin Kanri": "хосин канри",
    "X-Matrix": "икс-матрица",
    "Yamazumi": "ямадзуми",
    "Kaizen": "кайдзен",
    "RACI": "раси",
    "KPI": "кей-пи-ай",
    "BOM": "би-о-эм",
    "SMED": "смед",
    "IT": "ай-ти",
    "Plan": "план",
    "Check": "чек",
    "Act": "акт",
    "Do": "ду",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Сорок проектов улучшений. Все команды заняты. А поставки срываются квартал за кварталом. "
    "Знакомо? В этом уроке вы изучите X-матрицу, одностраничное сердце хосин канри. Вы "
    "увидите, как связать несколько больших целей с проектами и цифрами, которые их "
    "доказывают. Наш пример — Арджун, директор по производству завода электроники. Он "
    "превращает перегруженный портфель в сфокусированный."
)
OUTRO_SCRIPT = (
    "Итак, три вещи. Выберите несколько настоящих приоритетов, а не список желаний. Свяжите "
    "каждую цель с проектом, KPI и одним ответственным. И пересматривайте честно: двигаться "
    "должны цифры, а не схема. Задание на неделю. Запишите одну цель для своего участка как "
    "результат, а не действие. Отличная работа! Дальше вы изучите ямадзуми: балансировку "
    "работы на линии."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "X-Matrix & Hoshin Kanri",
        "points": [("Your whole strategy on one page", "помещает всю вашу стратегию"),
                   ("Objectives → goals → projects → targets → owners", "Она связывает долгосрочные цели"),
                   ("A short list of real actions", "Её задача"),
                   ("Not a chart for the wall", "Это не яркая схема")],
        "example": "Arjun wants reliable delivery and fewer defects. Can he trace that goal to work on the "
                   "floor?",
        "example_cue": "Арджун хочет надёжных поставок",
        "script": "Главная идея. X-матрица помещает всю вашу стратегию на одну страницу. Она связывает "
                  "долгосрочные цели, цели года, проекты улучшений, измеримые показатели и ответственных. "
                  "Её задача — превратить стратегию в короткий список реальных действий. Это не яркая схема "
                  "для стены. Арджун хочет надёжных поставок и меньше дефектов. Сможет ли он проследить эту "
                  "цель до работы в цеху? Но сначала: откуда этот метод?",
    },
    {
        "key": "p02", "num": 2, "title": "Origins & Alignment",
        "points": [("Hoshin Kanri: direction management", "Примерно это значит"),
                   ("Aligns direction with daily work", "Он согласует курс"),
                   ("Limit priorities to what you can resource", "Поэтому ограничьте приоритеты"),
                   ("Two-way, not top-down", "И ведите диалог")],
        "example": "Arjun's site ran dozens of local Kaizens — only a few truly helped customer delivery.",
        "example_cue": "На заводе шли десятки",
        "script": "Хосин канри — японский подход. Примерно это значит «управление направлением». Он "
                  "согласует курс с тем, что вы реально делаете каждый день. X-матрица — просто картина "
                  "этого согласования. Вот ловушка, которую нашёл Арджун. На заводе шли десятки местных "
                  "кайдзен. Поставкам клиентам помогли лишь немногие. Поэтому ограничьте приоритеты тем, на "
                  "что хватит ресурсов. И ведите диалог в обе стороны, а не сверху вниз. Что же идёт на "
                  "страницу?",
    },
    {
        "key": "p03", "num": 3, "title": "Four Core Quadrants",
        "points": [("Breakthrough objectives: 3–5 years", "Первое — прорывные цели"),
                   ("Annual objectives: this year", "Второе — годовые цели"),
                   ("Improvement projects", "Третье — проекты улучшений"),
                   ("KPIs and targets: the proof", "Четвёртое — KPI и целевые значения")],
        "example": "Arjun's chain runs from world-class quality down to one yield target.",
        "example_cue": "Цепочка Арджуна идёт",
        "script": "Типичная X-матрица состоит из четырёх связанных частей. Первое — прорывные цели на "
                  "три–пять лет. Второе — годовые цели, прогресс, нужный в этом году. Третье — проекты "
                  "улучшений, работа, меняющая результаты. Четвёртое — KPI и целевые значения, "
                  "доказательство, что всё работает. Рядом — ответственные, в сетке ответственности. Макеты "
                  "разные, поэтому всегда добавляйте легенду. Цепочка Арджуна идёт от качества мирового "
                  "уровня до одной цели по выходу. Начнём сверху.",
    },
    {
        "key": "p04", "num": 4, "title": "Breakthrough Objectives",
        "points": [("A few big outcomes: 3 to 5", "Выберите от трёх до пяти"),
                   ("Result, horizon, today's baseline", "Укажите результат"),
                   ("Check for goals that fight", "И проверьте, не спорят ли цели")],
        "example": "Arjun's outcome: cut customer returns by two thirds, while output grows.",
        "example_cue": "Арджун записал один ясный результат",
        "script": "Прорывные цели называют несколько больших результатов, сверх обычных ежедневных "
                  "улучшений. Выберите от трёх до пяти, а не список желаний. Укажите результат, горизонт и "
                  "текущий уровень. И проверьте, не спорят ли цели между собой, как скорость и "
                  "безопасность. Арджун записал один ясный результат. Сократить возвраты клиентов на две "
                  "трети при росте выпуска. Это результат, а не действие. Его можно измерить. Как разбить "
                  "это на текущий год?",
    },
    {
        "key": "p05", "num": 5, "title": "Annual Objectives",
        "points": [("Measurable results for this year", "Годовые цели превращают"),
                   ("Baseline, target, period, data source", "Определите исходный уровень"),
                   ("Catchball: test feasibility together", "Затем используйте кэчбол")],
        "example": "Year one: part of the returns drop, agreed after studying field failures.",
        "example_cue": "В первый год",
        "script": "Годовые цели превращают это направление в результаты, измеримые в этом году. Не "
                  "раздавайте просто круглые проценты. Определите исходный уровень, цель, период и источник "
                  "данных. Список держите коротким. Затем используйте кэчбол. Это обмен, в котором команды "
                  "проверяют, реальна ли цель. В первый год Арджун хочет лишь часть снижения, а не всё. "
                  "Команды согласились, изучив отказы у клиентов. Какие проекты приведут вас к цели?",
    },
    {
        "key": "p06", "num": 6, "title": "Improvement Projects",
        "points": [("Problem, scope, owner, milestones, check", "В хорошем проекте есть"),
                   ("More inspection rarely = breakthrough", "больше контроля"),
                   ("Choose on evidence: impact vs effort", "Выбирайте проекты по фактам")],
        "example": "A barcode-to-BOM interlock blocks wrong components — success claimed only when tests and "
                   "defect data agree.",
        "example_cue": "На линии телефонов Арджуна",
        "script": "Проекты — это изменения, которые двигают годовые цели. В хорошем проекте есть описание "
                  "проблемы, рамки, ответственный, этапы и способ проверить результат. Частая ошибка: "
                  "больше контроля редко даёт прорыв. Выбирайте проекты по фактам, сравнивая эффект с "
                  "усилиями, затратами и риском. На линии телефонов Арджуна блокировка по штрихкоду и "
                  "спецификации отсекает неверные детали. Но успех он признаёт, лишь когда тесты и данные о "
                  "дефектах совпадают. Как понять, что это работает?",
    },
    {
        "key": "p07", "num": 7, "title": "Leading & Lagging KPIs",
        "points": [("Lagging: results already got", "Запаздывающие показатели измеряют"),
                   ("Leading: conditions that predict them", "Опережающие показатели измеряют"),
                   ("Define denominator and data source", "Задайте каждому знаменатель"),
                   ("Don't reward redefined numbers", "И не награждайте")],
        "example": "On Arjun's line, 98% of units pass first time.",
        "example_cue": "На линии Арджуна",
        "script": "Для этого есть KPI. Запаздывающие показатели измеряют уже полученные результаты: выход с "
                  "первого раза, возвраты, поставки в срок. Опережающие показатели измеряют условия, "
                  "которые их предсказывают: аудиты, проверки наладки, обучение. Нужны оба. Задайте каждому "
                  "знаменатель и источник данных. И не награждайте за цифру, которая выросла лишь от смены "
                  "её определения. На линии Арджуна девяносто восемь процентов изделий проходят с первого "
                  "раза. Но насколько сильно каждый проект влияет на каждую цифру?",
    },
    {
        "key": "p08", "num": 8, "title": "Correlation Strength",
        "points": [("Symbols show link strength", "Матрица показывает символами"),
                   ("Agree the legend first", "сначала согласуйте легенду"),
                   ("Score the link, not importance", "Оценивайте связь"),
                   ("Look for gaps and over-claims", "Затем ищите пробелы")],
        "example": "Arjun's fixture interlock strongly cuts wrong parts — and barely touches energy use.",
        "example_cue": "Блокировка оснастки Арджуна",
        "script": "Матрица показывает символами, насколько сильно связаны два пункта. Часто закрашенный "
                  "круг — сильная связь, пустой — средняя. Единого правила нет, поэтому сначала согласуйте "
                  "легенду. Оценивайте связь, а не важность пункта. Затем ищите пробелы. Есть ли годовая "
                  "цель без проекта? Есть ли проект, который якобы помогает во всём? Блокировка оснастки "
                  "Арджуна сильно сокращает ошибочные детали. На расход энергии почти не влияет. Кто же "
                  "обеспечит выполнение?",
    },
    {
        "key": "p09", "num": 9, "title": "Ownership & Catchball",
        "points": [("One accountable owner each", "Дайте каждой цели"),
                   ("Name supporting teams", "Назовите и команды поддержки"),
                   ("RACI: responsible, accountable, consulted, informed", "Кто исполняет"),
                   ("Owner needs budget and authority", "Убедитесь, что у ответственного")],
        "example": "Set-top box test automation: Engineering, Production, Quality and IT help — one project "
                   "leader stays accountable.",
        "example_cue": "Автоматизации тестов приставок",
        "script": "Цели проваливаются, когда ответственность размыта. Дайте каждой цели и проекту одного "
                  "ответственного. Назовите и команды поддержки. В этом суть RACI. Кто исполняет, кто "
                  "отвечает, с кем советуются и кого информируют? Убедитесь, что у ответственного есть "
                  "бюджет и полномочия убирать барьеры. Автоматизации тестов приставок у Арджуна помогают "
                  "инженеры, производство, качество и IT. Но отвечает один руководитель проекта. Если всё "
                  "встанет, вы знаете, кого спросить.",
    },
    {
        "key": "p10", "num": 10, "title": "Construction Workshop",
        "points": [("Gather evidence first", "До семинара"),
                   ("Scope, baseline, objectives, outcomes", "Согласуйте рамки"),
                   ("High-impact projects, each with a KPI", "Выберите проекты с большим эффектом"),
                   ("Score links, assign owners, set reviews", "Наконец, оцените связи")],
        "example": "In Arjun's workshop, three departments linked projects to one delivery target.",
        "example_cue": "На семинаре Арджуна",
        "script": "Стройте матрицу от стратегии к реальной работе. До семинара соберите факты о клиентах, "
                  "результатах, мощностях и затратах. Дальше шаг за шагом. Согласуйте рамки и исходный "
                  "уровень. Выберите несколько прорывных целей. Определите итоги этого года. Выберите "
                  "проекты с большим эффектом и дайте каждому KPI. Наконец, оцените связи, назначьте "
                  "ответственных и задайте ритм обзоров. На семинаре Арджуна три отдела связали проекты с "
                  "одной целью по поставкам. Как выглядит ваша готовая матрица?",
    },
    {
        "key": "p11", "num": 11, "title": "Worked Example",
        "points": [("Delivery 90% → 98%", "поставки в срок растут"),
                   ("First-pass yield → 99%", "Выход с первого раза"),
                   ("Changeover 50 → 20 minutes", "Время смены оснастки падает"),
                   ("Planning, Quality, Engineering own one each", "Поставки — за планированием")],
        "example": "Projects: a readiness dashboard, a barcode interlock and a SMED pilot.",
        "example_cue": "Проекты: панель готовности",
        "script": "Вот готовая матрица Арджуна. Цифры учебные. Его прорывы: надёжные поставки, "
                  "предотвращение дефектов и гибкие мощности. В этом году поставки в срок растут с "
                  "девяноста до девяноста восьми процентов. Выход с первого раза — до девяноста девяти. "
                  "Время смены оснастки падает с пятидесяти минут до двадцати. Проекты: панель готовности, "
                  "блокировка по штрихкоду и пилот быстрой переналадки. Поставки — за планированием, выход "
                  "— за качеством, оснастка — за инженерами. Видите каждую линию связи?",
    },
    {
        "key": "p12", "num": 12, "title": "Review Cadence — PDCA",
        "points": [("A living tool: Plan, Do, Check, Act", "Plan, Do, Check"),
                   ("Daily / weekly: exceptions, milestones", "Ежедневно и еженедельно"),
                   ("Monthly: KPI trends and risks", "Ежемесячно смотрите"),
                   ("Quarterly: still supports strategy?", "Раз в квартал")],
        "example": "Yield stalled even after training — so Arjun checked whether the process control really "
                   "changed.",
        "example_cue": "Выход застыл",
        "script": "X-матрица — живой инструмент, а не плакат. Обновляйте её по циклу: план, выполнение, "
                  "проверка, действие. Сравните итоги с целями, найдите причины отставания и адаптируйте. "
                  "Ежедневно и еженедельно следите за отклонениями и этапами. Ежемесячно смотрите тренды "
                  "KPI и риски. Раз в квартал спрашивайте, служит ли каждый проект стратегии. Вот урок "
                  "Арджуна. Выход застыл даже после обучения. Он выяснил, изменилось ли управление "
                  "процессом на деле. Каких ловушек избегать?",
    },
    {
        "key": "p13", "num": 13, "title": "Do's & Don'ts",
        "points": [("A few measurable outcomes, clear owners", "Поэтому держите несколько"),
                   ("Check causal links and resources", "Проверяйте причинные связи"),
                   ("Not everything 'strongly linked'", "не отмечайте каждый проект"),
                   ("Finished project ≠ delivered benefit", "Не считайте завершённый проект")],
        "example": "One project was marked complete, yet complaints held steady.",
        "example_cue": "Один проект Арджуна",
        "script": "Матрица быстро становится мёртвой бумагой. Слишком много целей, размытые слова и "
                  "непроверенные связи. Поэтому держите несколько измеримых результатов с ясными "
                  "ответственными. Проверяйте причинные связи и ресурсы за ними. Но не отмечайте каждый "
                  "проект как сильно связанный с каждым KPI. Не считайте завершённый проект полученной "
                  "выгодой. И никогда тихо не переписывайте исходный уровень. Один проект Арджуна закрыли, "
                  "а жалоб не стало меньше. Как доказать реальную пользу?",
    },
    {
        "key": "p14", "num": 14, "title": "Cost–Benefit Math",
        "points": [("On-time delivery = on time ÷ total due", "Поставки в срок — это"),
                   ("Relative drop = drop ÷ old rate", "Относительное снижение — это"),
                   ("Payback = investment ÷ monthly savings", "Окупаемость — это")],
        "example": "Defects 2% → 1.2% sounds small — it's a 40% relative drop. The interlock pays back in 6 "
                   "months.",
        "example_cue": "Падение дефектов с двух",
        "script": "Выгоде нужны единые формулы, иначе ей не поверят. Поставки в срок — это отгрузки в срок, "
                  "делённые на все плановые. Относительное снижение — это падение, делённое на старый "
                  "уровень. Окупаемость — это вложения, делённые на проверенную экономию в месяц. Вот "
                  "ловушка. Падение дефектов с двух процентов до одной целой двух десятых кажется малым. На "
                  "деле это снижение на сорок процентов. Блокировка Арджуна окупается за шесть месяцев. Как "
                  "начать завтра?",
    },
    {
        "key": "p15", "num": 15, "title": "90-Day Roadmap",
        "points": [("Days 1–30: baselines, draft matrix", "В первые тридцать дней"),
                   ("Days 31–60: catchball, projects, owners", "В следующие тридцать"),
                   ("Days 61–90: check links, review, audit", "В последние тридцать")],
        "example": "What outcome? Which target? Which project? Which KPI? Who owns the result?",
        "example_cue": "Какой результат важен",
        "script": "Начните с пилота и выработайте привычку обзоров до расширения. В первые тридцать дней "
                  "соберите исходные данные и набросайте матрицу. В следующие тридцать проведите кэчбол, "
                  "утвердите проекты и назначьте ответственных. В последние тридцать проверьте связи, "
                  "разберите пробелы и проведите аудит. Затем задайте пять вопросов. Какой результат важен? "
                  "Какая цель его поддерживает? Какой проект меняет процесс? Какой KPI это доказывает? И "
                  "кто отвечает за итог?",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "flow", "items": [
        {"label": "Long-term objectives", "icon": "chartUp", "with": 1},
        {"label": "This year's goals", "icon": "calendar", "with": 1},
        {"label": "Improvement projects", "icon": "wrench", "with": 1},
        {"label": "Targets and owners", "icon": "person", "tone": "good", "with": 2}]},
    "p02": {"type": "icons", "items": [
        {"label": "Direction management", "icon": "sequence", "with": 0},
        {"label": "Strategy meets daily work", "icon": "calendar", "with": 1}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Dozens of local Kaizens", "sub": "Few helped delivery", "icon": "stack", "with": "example"},
            {"label": "A few resourced priorities", "sub": "Two-way, not top-down", "icon": "key", "with": 2}]}},
    "p03": {"type": "icons", "items": [
        {"label": "Breakthrough", "sub": "3–5 years", "icon": "chartUp", "with": 0},
        {"label": "Annual", "sub": "This year", "icon": "calendar", "with": 1},
        {"label": "Projects", "sub": "The work", "icon": "wrench", "with": 2},
        {"label": "KPIs & targets", "sub": "The proof", "icon": "check", "tone": "good", "with": 3}]},
    "p04": {"type": "icons", "items": [
        {"label": "3 to 5 big outcomes", "icon": "key", "with": 0},
        {"label": "Result, horizon, baseline", "icon": "clipboard", "with": 1},
        {"label": "Goals that fight", "sub": "Speed vs safety", "icon": "scale", "tone": "bad", "with": 2}],
        "then": {"type": "stat", "value": 2, "suffix": "/3", "icon": "chartDown", "label": "fewer customer returns",
                 "unit": "While output grows: a result, not an activity", "with": "example"}},
    "p05": {"type": "doc", "items": [
        {"label": "Annual objective · Year 1", "icon": "label", "with": 0},
        {"label": "Baseline · target · period", "icon": "clipboard", "with": 1},
        {"label": "Data source named", "icon": "search", "with": 1},
        {"label": "Catchball: is it feasible?", "icon": "sequence", "with": 2},
        {"label": "Agreed from field failures", "icon": "check", "with": "example"}]},
    "p06": {"type": "icons", "items": [
        {"label": "Problem, scope, owner", "icon": "clipboard", "with": 0},
        {"label": "More inspection", "sub": "Rarely a breakthrough", "icon": "search", "tone": "bad", "with": 1},
        {"label": "Impact vs effort", "icon": "scale", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Scan the part barcode", "icon": "barcode", "with": "example"},
            {"label": "Check against the BOM", "icon": "clipboard", "with": "example"},
            {"label": "Wrong part? Blocked", "icon": "lock", "tone": "good", "with": "example"}]}},
    "p07": {"type": "versus", "items": [
        {"label": "Lagging", "sub": "Yield, returns, delivery", "icon": "chartUp", "with": 0},
        {"label": "Leading", "sub": "Audits, setups, training", "icon": "search", "with": 1}],
        "then": {"type": "stat", "value": 98, "suffix": "%", "icon": "check", "label": "pass first time",
                 "unit": "First-pass yield on Arjun's line", "with": "example"}},
    "p08": {"type": "matrix", "prefix": "check", "cols": ["Wrong parts", "Yield", "Energy"],
            "note": "Score the link, not the importance", "items": [
        {"label": "Interlock", "cells": [3, 3, None], "with": "example"},
        {"label": "SMED pilot", "cells": [None, None, 3], "with": "example"}]},
    "p09": {"type": "icons", "items": [
        {"label": "Responsible", "icon": "wrench", "with": 2},
        {"label": "Accountable", "sub": "One owner", "icon": "person", "tone": "good", "with": 0},
        {"label": "Consulted", "icon": "search", "with": 2},
        {"label": "Informed", "icon": "clipboard", "with": 2}]},
    "p10": {"type": "steps", "items": [
        {"label": "Evidence", "with": 0}, {"label": "Scope, baseline", "with": 1},
        {"label": "Objectives", "with": 1}, {"label": "Projects + KPI", "with": 2},
        {"label": "Links, owners", "with": 3}, {"label": "Review rhythm", "with": 3}]},
    "p11": {"type": "compare", "before": {"label": "Today", "value": 90}, "after": {"label": "This year", "value": 98},
            "suffix": "%", "unit": "on-time delivery", "note": "Planning owns it", "with": 0,
            "then": {"type": "icons", "with": "example", "items": [
                {"label": "Readiness dashboard", "sub": "Delivery", "icon": "chartUp", "with": "example"},
                {"label": "Barcode interlock", "sub": "Yield to 99%", "icon": "barcode", "with": "example"},
                {"label": "SMED pilot", "sub": "Changeover 50 → 20 min", "icon": "clock", "with": "example"}]}},
    "p12": {"type": "timeline", "items": [
        {"label": "Exceptions, milestones", "sub": "Daily / weekly", "icon": "calendar", "with": 1},
        {"label": "KPI trends, risks", "sub": "Monthly", "icon": "chartUp", "with": 2},
        {"label": "Still on strategy?", "sub": "Quarterly", "icon": "search", "with": 3}]},
    "p13": {"type": "icons", "items": [
        {"label": "Few outcomes, clear owners", "icon": "person", "tone": "good", "with": 0},
        {"label": "Check links + resources", "icon": "check", "tone": "good", "with": 1},
        {"label": "Everything 'strong'", "icon": "cross", "tone": "bad", "with": 2},
        {"label": "Finished ≠ delivered", "icon": "warning", "tone": "bad", "with": 3}]},
    "p14": {"type": "compare", "before": {"label": "Before", "value": 2}, "after": {"label": "After", "value": 1.2},
            "decimals": 1, "suffix": "%", "unit": "defect rate", "note": "A 40% relative drop · 6-month payback", "with": "example"},
    "p15": {"type": "timeline", "items": [
        {"label": "Baselines, draft matrix", "sub": "Days 1–30", "icon": "clipboard", "with": 0},
        {"label": "Catchball, projects, owners", "sub": "31–60", "icon": "person", "with": 1},
        {"label": "Check links, review, audit", "sub": "61–90", "icon": "search", "with": 2}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "Which of these belongs in the KPIs / targets dimension, not the breakthrough objectives?",
        "options": ["Become world-class in product quality", "Raise first-pass yield to 99% this year", "Delight every customer"],
        "correct": 1,
        "explanation": "A target is measurable, with a number and a date. The others are directional objectives, "
                       "not measures.",
        "q_script": "Быстрая проверка. Что из этого относится к KPI и целевым значениям, а не к прорывным "
                    "целям? Подумайте пару секунд.",
        "a_script": "Поднять выход с первого раза до девяноста девяти процентов в этом году. У цели есть "
                    "число и срок. Два других — направления, а не меры.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "A plant's annual on-time delivery goal has no project linked to it. What should the team "
                    "do FIRST?",
        "options": ["Mark a strong link to the nearest project", "Find or launch a project that can move delivery — or rethink the goal",
                    "Leave it; the KPI will improve on its own"],
        "correct": 1,
        "explanation": "A goal with no supporting project is a gap. Close it with real work, or revise the goal; "
                       "never fill the box with a link that has no mechanism.",
        "q_script": "Ещё один, и это ситуация. У годовой цели завода по поставкам нет связанного проекта. Что "
                    "команде сделать сначала? Подумайте.",
        "a_script": "Найти или начать проект, реально двигающий поставки, или пересмотреть цель. Связь без "
                    "реального механизма лишь скрывает пробел.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
