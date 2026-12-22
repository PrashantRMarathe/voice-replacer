"""yamazumi in Russian, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Russian neural female voice (ru-RU-SvetlanaNeural).

  bash tools/build_hindi.sh yamazumi_ru --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "yz_ru"
NAME = "yamazumi_ru"
LANG = "ru"
VOICE = "ru-RU-SvetlanaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Russian script for the voice. Longest first.
SPOKEN = {
    "Zero Defects": "ноль дефектов",
    "Yamazumi": "ямадзуми",
    "Heijunka": "хэйдзунка",
    "Gemba": "гемба",
    "TAKT": "такт",
    "ECRS": "и-си-ар-эс",
    "SMED": "смед",
    "ESD": "и-эс-ди",
    "SOP": "эс-о-пи",
    "A": "эй",
    "B": "би",
    "C": "си",
    "D": "ди",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Каждый день после обеда ячейка приставок Миры отстаёт. Три оператора ждут, а одна тонет "
    "в винтах. Никто не ленится. Просто работа распределена неровно. В этом уроке вы узнаете "
    "ямадзуми, простую диаграмму, которая точно показывает, где копится работа. И увидите, "
    "как Мира выравнивает линию по реальным данным."
)
OUTRO_SCRIPT = (
    "Итак, три вещи на память. Измеряйте реальную работу, а не лучший случай. Сложите её "
    "против такта, чтобы увидеть, где она копится. И перебалансируйте бережно, никогда ценой "
    "безопасности или качества. Задание на неделю: засеките одну станцию на линии и нарисуйте "
    "её столбец против такта. Отличная работа! Дальше — урок «Ноль дефектов», последний в "
    "курсе."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Yamazumi Is",
        "points": [("A stacked bar chart of work per station", "Это столбчатая диаграмма"),
                   ("Japanese: 'piling up'", "По-японски слово значит"),
                   ("Each bar: one operator's tasks", "Каждый столбец"),
                   ("Above the TAKT line = can't keep up", "Столбец выше линии")],
        "example": "Meera's set-top box cell: four operators, four stacked bars, one TAKT line.",
        "example_cue": "Вот ячейка Миры",
        "script": "Что такое ямадзуми? Это столбчатая диаграмма работы на каждой станции. По-японски слово "
                  "значит «складывать горкой». Каждый столбец — задачи одного оператора, в секундах. "
                  "Горизонтальная линия — время такт, темп, нужный клиенту. Столбец выше линии не успевает. "
                  "Хронометраж становится разговором о балансе. Вот ячейка Миры, четыре оператора. Уже "
                  "видите проблему?",
    },
    {
        "key": "p02", "num": 2, "title": "Purpose & Benefits",
        "points": [("Imbalance, waiting, overload at a glance", "Вы видите дисбаланс"),
                   ("Objective basis for staffing", "Она даёт объективную"),
                   ("Shows where cross-training helps", "Она также показывает"),
                   ("Never replaces engineering checks", "Но ямадзуми не заменяет")],
        "example": "One operator waits while another fights a long screw-fastening job — moving one small "
                   "task could smooth the flow.",
        "example_cue": "В ячейке Миры",
        "script": "Зачем? Диаграмма делает проблемы видимыми. Вы видите дисбаланс, ожидание и перегрузку с "
                  "первого взгляда. Она даёт объективную основу для расстановки, а не чутьё. Она также "
                  "показывает, где поможет обучение смежным операциям. В ячейке Миры один оператор ждёт, а "
                  "другой бьётся с долгим завинчиванием. Перенос одной мелкой задачи выровняет поток. Но "
                  "ямадзуми не заменяет инженерных проверок. Сначала нужны три ключевых времени.",
    },
    {
        "key": "p03", "num": 3, "title": "TAKT, Cycle & Work Content",
        "points": [("TAKT: net time ÷ good units needed", "Это чистое доступное время"),
                   ("Cycle time: how often a unit leaves", "Время цикла"),
                   ("Work content: sum of manual tasks", "Трудоёмкость"),
                   ("Keep machine time separate", "Машинное время учитывайте отдельно")],
        "example": "420 net minutes ÷ 840 units = TAKT of 30 seconds. Station B needs 35.",
        "example_cue": "У Миры четыреста",
        "script": "Первое — время такт. Это чистое доступное время, делённое на число годных изделий, "
                  "нужных клиенту. Время цикла — как часто изделие реально уходит со станции. Трудоёмкость "
                  "— сумма ручных задач на одно изделие. Машинное время учитывайте отдельно. У Миры "
                  "четыреста двадцать чистых минут. Спрос — восемьсот сорок изделий. Это такт тридцать "
                  "секунд. Станции B нужно тридцать пять. Справится ли она одна?",
    },
    {
        "key": "p04", "num": 4, "title": "Chart Structure",
        "points": [("One bar per operator or station", "Рисуйте один вертикальный столбец"),
                   ("Seconds up the side, TAKT line across", "Вертикальная ось"),
                   ("Each block = a task, in order", "Каждый цветной блок"),
                   ("Colors show task types, not scores", "Цвет показывает тип задачи")],
        "example": "Station A stacks to 22 seconds; Station B reaches 35, well above the line.",
        "example_cue": "У Миры станция",
        "script": "Теперь построим диаграмму. Рисуйте один вертикальный столбец на оператора или станцию. "
                  "Вертикальная ось — секунды. Горизонтальная линия — такт. Каждый цветной блок — задача, в "
                  "порядке стандартной работы. Цвет показывает тип задачи, а не оценку работы. Подпишите на "
                  "столбце выборку и смену. У Миры станция A набирает двадцать две секунды. Станция B — "
                  "тридцать пять, сильно выше линии. Откуда эти цифры?",
    },
    {
        "key": "p05", "num": 5, "title": "Reliable Time Study",
        "points": [("Define where each task starts and ends", "Определите, где каждая задача"),
                   ("Many cycles, across shifts", "Наблюдайте много циклов"),
                   ("Capture walking, stops, changeovers", "Учитывайте ходьбу"),
                   ("Separate machine from manual time", "Отделяйте машинное время")],
        "example": "Firmware flashing runs while the operator fastens screws, so Meera times each element "
                   "separately.",
        "example_cue": "У Миры прошивка",
        "script": "Из реального наблюдения на гембе. Диаграмма не лучше своих данных. Определите, где "
                  "каждая задача начинается и кончается. Наблюдайте много циклов, в разные смены, а не "
                  "только самый быстрый. Учитывайте ходьбу, мелкие остановки и переналадки. Отделяйте "
                  "машинное время от ручных операций. У Миры прошивка идёт, пока оператор закручивает "
                  "винты. Поэтому каждый элемент она замеряет отдельно. Какие виды работы вы найдёте?",
    },
    {
        "key": "p06", "num": 6, "title": "Classifying the Work",
        "points": [("Value-added: what the customer wants", "Работа с добавленной ценностью"),
                   ("Necessary non-value-added: checks, traceability", "Необходимая работа без ценности"),
                   ("Waste: searching, walking, waiting", "Потери — это поиск"),
                   ("ECRS — but keep quality & safety checks", "Проверяйте каждый шаг")],
        "example": "Meera's operator walks 5 seconds to fetch screws. Point-of-use bins remove that waste.",
        "example_cue": "Оператор Миры ходит",
        "script": "Есть три вида работы. Работа с добавленной ценностью меняет продукт, как хочет клиент. "
                  "Необходимая работа без ценности — обязательные проверки и прослеживаемость. Потери — это "
                  "поиск, ходьба и ожидание. Проверяйте каждый шаг по ECRS: исключить, объединить, "
                  "переставить, упростить. Но не убирайте обязательную проверку качества или безопасности. "
                  "Оператор Миры ходит за винтами пять секунд. Лотки у места работы убирают эту потерю. "
                  "Теперь опишите текущее состояние.",
    },
    {
        "key": "p07", "num": 7, "title": "Building Current State",
        "points": [("Approved demand → TAKT", "Начните с утверждённого спроса"),
                   ("One bar per station, TAKT line drawn", "Постройте столбец на каждую станцию"),
                   ("Check the chart against reality", "Затем пройдите по цеху"),
                   ("A short bar ≠ spare capacity", "короткий столбец не доказывает")],
        "example": "TAKT 30 s: A = 22, B = 35, C = 27, D = 20. B is 5 seconds over — the first priority.",
        "example_cue": "Вот текущее состояние у Миры",
        "script": "Начните с утверждённого спроса и рассчитайте такт. Постройте столбец на каждую станцию, "
                  "сложите задачи и проведите линию такта. Затем пройдите по цеху и сверьте диаграмму с "
                  "реальностью. Вот текущее состояние у Миры. Станция A — двадцать две секунды, B — "
                  "тридцать пять. C — двадцать семь, D — двадцать. Станция B на пять секунд выше такта. Это "
                  "первый приоритет. И помните: короткий столбец не доказывает запас мощности.",
    },
    {
        "key": "p08", "num": 8, "title": "Line Balancing",
        "points": [("Move tasks or improve methods", "Балансировка — это перенос"),
                   ("Not perfectly equal bars", "Цель — не идеально равные"),
                   ("Respect layout, sequence, skills, checks", "Учитывайте планировку"),
                   ("Try ECRS before adding people", "Прежде чем добавлять людей")],
        "example": "A 5-second labeling task moves from B to D: B = 30, D = 25. Then pilot and re-measure.",
        "example_cue": "Мира находит пятисекундную",
        "script": "Балансировка — это перенос выполнимых задач или улучшение методов, чтобы каждая станция "
                  "держала темп. Цель — не идеально равные столбцы. Учитывайте планировку, порядок задач, "
                  "оснастку, навыки и проверки качества. Прежде чем добавлять людей, попробуйте ECRS. Мира "
                  "находит пятисекундную маркировку, не зависящую от работы B. Она переносит её на станцию "
                  "D. B падает до тридцати, D растёт до двадцати пяти. Затем пилот и новый замер.",
    },
    {
        "key": "p09", "num": 9, "title": "Manpower & Efficiency",
        "points": [("Manual work ÷ TAKT, round up", "Сложите ручную работу"),
                   ("Balance efficiency: work vs capacity", "Эффективность баланса сравнивает"),
                   ("A planning floor, not a promise", "Это нижняя граница для плана"),
                   ("Prove output before cutting people", "Не сокращайте операторов")],
        "example": "104 seconds of work at a 30-second TAKT = 4 operators; efficiency about 87%.",
        "example_cue": "В ячейке Миры сто",
        "script": "Сколько людей вам правда нужно? Сложите ручную работу, разделите на такт и округлите "
                  "вверх. В ячейке Миры сто четыре секунды работы. При такте тридцать секунд это четыре "
                  "оператора. Эффективность баланса сравнивает назначенную работу с мощностью персонала. У "
                  "неё около восьмидесяти семи процентов. Это нижняя граница для плана, а не обещание. Не "
                  "сокращайте операторов, пока годный выпуск не доказан, безопасно и стабильно.",
    },
    {
        "key": "p10", "num": 10, "title": "Bottlenecks & Machines",
        "points": [("Not every long bar is an operator bottleneck", "Не каждый длинный столбец"),
                   ("Shared machines need their own check", "Машины работают"),
                   ("Split manual, automatic, loading, waiting", "Разделите ручное время"),
                   ("Adjust for uptime, changeovers, yield", "Затем учтите время работы")],
        "example": "Two audio testers: 160 units/hour on paper — about 140 good ones in reality.",
        "example_cue": "Посмотрите на два тестера",
        "script": "Частая ошибка. Не каждый длинный столбец — узкое место оператора. Машины работают, пока "
                  "люди заняты, поэтому общему оборудованию нужна своя проверка мощности. Разделите ручное "
                  "время, автоцикл, загрузку и ожидание. Затем учтите время работы, переналадки и выход "
                  "годных с первого раза. Посмотрите на два тестера аудиолинии на экране. На бумаге это сто "
                  "шестьдесят изделий в час. В реальности около ста сорока годных. Вы бы это заложили?",
    },
    {
        "key": "p11", "num": 11, "title": "Mixed-Model Lines",
        "points": [("One chart can hide trouble", "Тогда одна диаграмма скроет"),
                   ("Model-specific bars, worst case", "Поэтому делайте столбцы по моделям"),
                   ("Flexible, qualified staff", "Планируйте гибкий обученный персонал"),
                   ("Heijunka and SMED smooth the mix", "И сглаживайте микс хэйдзунка")],
        "example": "Averages 27 s across the mix, but 42 s on the audio model — a long batch piles up work "
                   "fast.",
        "example_cue": "Станция может в среднем",
        "script": "А если линия собирает несколько моделей? Тогда одна диаграмма скроет проблему. Станция "
                  "может в среднем давать двадцать семь секунд. Но на аудиомодели ей нужно сорок две. "
                  "Длинная партия этой модели — и работа быстро копится. Поэтому делайте столбцы по моделям "
                  "и проверяйте худший случай. Планируйте гибкий обученный персонал. И сглаживайте микс "
                  "хэйдзунка и быстрой переналадкой. Как понять, что новый баланс сработал?",
    },
    {
        "key": "p12", "num": 12, "title": "KPIs & Verification",
        "points": [("A balanced chart is a hypothesis", "Сбалансированная диаграмма — лишь"),
                   ("Leading: standard-work adherence", "Следите за опережающими показателями"),
                   ("Lagging: good output, defects, UPPH", "И за запаздывающими"),
                   ("Check ergonomics with operators", "проверьте эргономику")],
        "example": "Plan attainment counts good units against the plan; first-pass yield counts units "
                   "passing first time.",
        "example_cue": "Выполнение плана считает",
        "script": "Сбалансированная диаграмма — лишь гипотеза. Докажите её результатом. Следите за "
                  "опережающими показателями, как соблюдение стандарта. И за запаздывающими: годный выпуск, "
                  "дефекты и изделия на человеко-час. Определения держите неизменными. На экране два "
                  "похожих показателя с разным смыслом. Выполнение плана считает годные изделия против "
                  "плана. Выход с первого раза — изделия, прошедшие сразу. А после любых изменений "
                  "проверьте эргономику с операторами.",
    },
    {
        "key": "p13", "num": 13, "title": "Case: Set-Top Box Cell",
        "points": [("Before: B capped output near 103/hour", "Раньше станция B ограничивала"),
                   ("After: B down to 30 seconds", "После пилота"),
                   ("About 116 good/hour vs 120 theoretical", "Выпуск вырос"),
                   ("Done only after two stable weeks", "Готовым она это назвала")],
        "example": "Short of 120 is normal: uptime and yield always cost something.",
        "example_cue": "И это нормально",
        "script": "Посмотрим, что дало изменение Миры. Раньше станция B ограничивала ячейку примерно ста "
                  "тремя изделиями в час. После пилота станция B упала до тридцати секунд. Выпуск вырос "
                  "примерно до ста шестнадцати годных в час. Это меньше теоретических ста двадцати. И это "
                  "нормально: время работы и выход годных всегда чего-то стоят. Готовым она это назвала "
                  "лишь после двух стабильных недель. Что бы вы проверили дальше?",
    },
    {
        "key": "p14", "num": 14, "title": "Do's & Don'ts",
        "points": [("Measure real work, keep data current", "Измеряйте реальную работу"),
                   ("Involve operators, Quality, Engineering", "Вовлекайте операторов"),
                   ("Protect safety, ESD, testing, traceability", "Защищайте безопасность, ESD"),
                   ("No best-case times, no headcount cutting", "Не берите лучшее")],
        "example": "Removing a barcode check looks like 6 seconds saved. It's not a balance — it's a "
                   "traceability risk.",
        "example_cue": "Убрать проверку штрихкода",
        "script": "Жёсткие правила. Измеряйте реальную работу, данные держите свежими. Вовлекайте "
                  "операторов, качество и инженеров. Защищайте безопасность, ESD, тестирование и "
                  "прослеживаемость. Не берите лучшее время цикла. И не делайте ямадзуми инструментом "
                  "сокращения штата, иначе люди скроют данные. Вот ловушка. Убрать проверку штрихкода — "
                  "вроде шесть секунд экономии. Это не баланс. Это риск прослеживаемости. Заметит ли ваша "
                  "команда?",
    },
    {
        "key": "p15", "num": 15, "title": "90-Day Roadmap",
        "points": [("Days 1–30: pilot line, time studies, baseline", "В первые тридцать дней"),
                   ("Days 31–60: ECRS, rebalance, qualify", "В следующие тридцать"),
                   ("Days 61–90: verify, update SOPs, expand", "В последние тридцать"),
                   ("Keep charts current", "Обновляйте диаграммы")],
        "example": "An out-of-date chart is worse than no chart at all.",
        "example_cue": "Устаревшая диаграмма",
        "script": "Готовы начать? Вот план на девяносто дней. В первые тридцать дней выберите пилотную "
                  "линию, соберите спрос и хронометраж, постройте базовые диаграммы. В следующие тридцать "
                  "проведите семинары по ECRS, перебалансируйте и обучите операторов. В последние тридцать "
                  "проверьте выход годных и выпуск, обновите SOP и расширьте на похожие линии. Обновляйте "
                  "диаграммы при любом изменении спроса, микса или штата. Устаревшая диаграмма хуже, чем "
                  "никакая.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson). Station bars use the
# current state from p07 (TAKT 30 s).
CURRENT = [("A", 22, None), ("B", 35, "bad"), ("C", 27, None), ("D", 20, None)]


def takt_bars(stations, note, unit, with_="example"):
    return {"type": "bars", "label": "TAKT", "value": 30, "suffix": " s", "note": note, "unit": unit,
            "with": with_, "items": [{"label": f"пост {s}", "value": v, "tone": t, "with": with_}
                                     for s, v, t in stations]}


VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "-", "icon": "stack", "with": 0},
        {"label": "-", "icon": "box", "with": 1},
        {"label": "-", "icon": "person", "with": 2},
        {"label": "TAKT", "icon": "warning", "tone": "bad", "with": 3}],
        "then": takt_bars(CURRENT, "B", "-")},
    "p02": {"type": "icons", "items": [
        {"label": "-", "icon": "search", "with": 0},
        {"label": "-", "icon": "person", "with": 1},
        {"label": "-", "icon": "sequence", "with": 2},
        {"label": "-", "icon": "wrench", "tone": "bad", "with": 3}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "-", "sub": "-", "icon": "screw", "with": "example"},
            {"label": "-", "sub": "-", "icon": "sequence", "with": "example"}]}},
    "p03": {"type": "icons", "items": [
        {"label": "TAKT", "sub": "-", "icon": "clock", "with": 0},
        {"label": "-", "sub": "-", "icon": "sequence", "with": 1},
        {"label": "-", "sub": "-", "icon": "hand", "with": 2},
        {"label": "-", "sub": "-", "icon": "gear", "with": 3}],
        "then": {"type": "stat", "value": 30, "suffix": " s", "icon": "clock", "label": "TAKT",
                 "unit": "420 840", "with": "example"}},
    "p04": takt_bars([("A", 22, None), ("B", 35, "bad")], "B",
                     "TAKT", with_=0),
    "p05": {"type": "flow", "items": [
        {"label": "-", "icon": "pin", "with": 0},
        {"label": "-", "icon": "clock", "with": 1},
        {"label": "-", "icon": "walk", "with": 2},
        {"label": "-", "icon": "gear", "tone": "good", "with": 3}]},
    "p06": {"type": "icons", "items": [
        {"label": "-", "icon": "check", "tone": "good", "with": 0},
        {"label": "-", "icon": "shield", "with": 1},
        {"label": "-", "icon": "cross", "tone": "bad", "with": 2},
        {"label": "ECRS", "icon": "wrench", "with": 3}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "s 5", "sub": "-", "icon": "walk", "with": "example"},
            {"label": "-", "sub": "-", "icon": "tray", "with": "example"}]}},
    "p07": takt_bars(CURRENT, "B s 5", "-"),
    "p08": {"type": "icons", "items": [
        {"label": "-", "icon": "sequence", "with": 0},
        {"label": "-", "icon": "scale", "with": 1},
        {"label": "-", "icon": "clipboard", "with": 2},
        {"label": "ECRS", "icon": "person", "with": 3}],
        "then": takt_bars([("A", 22, None), ("B", 30, "good"), ("C", 27, None), ("D", 25, None)],
                          "s B D 5", "-")},
    "p09": {"type": "stat", "value": 4, "suffix": "-", "icon": "person", "label": "s s TAKT 104 30",
            "unit": "87", "with": "example"},
    "p10": {"type": "icons", "items": [
        {"label": "-", "icon": "person", "with": 0},
        {"label": "-", "icon": "gear", "with": 1},
        {"label": "-", "icon": "clock", "with": 2},
        {"label": "-", "icon": "chartDown", "with": 3}],
        "then": {"type": "compare", "before": {"label": "-", "value": 160}, "after": {"label": "-", "value": 140},
                 "unit": "-", "note": "-", "with": "example"}},
    "p11": {"type": "bars", "label": "TAKT", "value": 30, "suffix": " s", "note": "-",
            "unit": "-", "with": "example", "items": [
        {"label": "-", "value": 27, "with": "example"},
        {"label": "-", "value": 42, "tone": "bad", "with": "example"}]},
    "p12": {"type": "icons", "items": [
        {"label": "-", "icon": "test", "with": 0},
        {"label": "-", "icon": "clipboard", "with": 1},
        {"label": "UPPH", "icon": "chartUp", "with": 2},
        {"label": "-", "icon": "person", "with": 3}]},
    "p13": {"type": "compare", "before": {"label": "-", "value": 103}, "after": {"label": "-", "value": 116},
            "unit": "120", "note": "-", "with": 2},
    "p14": {"type": "icons", "items": [
        {"label": "-", "icon": "clock", "tone": "good", "with": 0},
        {"label": "-", "icon": "person", "tone": "good", "with": 1},
        {"label": "ESD", "icon": "shield", "tone": "good", "with": 2},
        {"label": "-", "icon": "cross", "tone": "bad", "with": 3}]},
    "p15": {"type": "timeline", "items": [
        {"label": "-", "sub": "1 30", "icon": "clock", "with": 0},
        {"label": "ECRS", "sub": "31–60", "icon": "sequence", "with": 1},
        {"label": "SOP", "sub": "61–90", "icon": "chartUp", "with": 2}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "Station 4 runs 33 s against a 30-second TAKT; Station 1 runs 22 s. What should you try "
                    "first?",
        "options": ["Ask station 4's operator to work faster",
                    "Move a feasible task from station 4 to station 1, or improve its method, then pilot and "
                    "re-measure",
                    "Remove a quality check at station 4",
                    "Change the TAKT to 33 seconds"],
        "correct": 1,
        "explanation": "Balancing moves feasible work or improves the method. Pushing people, dropping checks or "
                       "redefining TAKT hides the problem instead of fixing it.",
        "q_script": "Быстрая проверка, ситуация. Станция четыре работает тридцать три секунды при такте "
                    "тридцать. Станция один — двадцать две. Что попробовать сначала? Подумайте несколько "
                    "секунд.",
        "a_script": "Перенесите выполнимую задачу со станции четыре на станцию один или улучшите метод. Затем "
                    "пилот и новый замер. Подгонять людей или убирать проверки — не балансировка.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "420 net minutes serve demand of 840 good units. What is the TAKT time?",
        "options": ["20 seconds per unit",
                    "30 seconds per unit",
                    "2 seconds per unit",
                    "60 seconds per unit"],
        "correct": 1,
        "explanation": "TAKT = net time ÷ demand = 420 × 60 ÷ 840 = 30 seconds per unit.",
        "q_script": "Ещё один. У линии четыреста двадцать чистых минут. Спрос — восемьсот сорок годных "
                    "изделий. Каково ваше время такт? Подумайте.",
        "a_script": "Тридцать секунд на изделие. Переведите минуты в секунды, затем разделите на спрос.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
