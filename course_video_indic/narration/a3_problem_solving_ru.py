"""a3_problem_solving in Russian, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Russian neural female voice (ru-RU-SvetlanaNeural).

  bash tools/build_hindi.sh a3_problem_solving_ru --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "a3_ru"
NAME = "a3_problem_solving_ru"
LANG = "ru"
VOICE = "ru-RU-SvetlanaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Russian script for the voice. Longest first.
SPOKEN = {
    "Burn Down Chart": "бёрн-даун чарт",
    "Five Whys": "пять почему",
    "Ishikawa": "Исикава",
    "Genbutsu": "гэмбуцу",
    "Genjitsu": "гэндзицу",
    "Pareto": "Парето",
    "Gemba": "гемба",
    "PDCA": "пи-ди-си-эй",
    "MES": "эм-и-эс",
    "SOP": "эс-о-пи",
    "A3": "эй-три",
    "3G": "три-джи",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Пятьсот семьдесят шесть серверов не прошли первый тест загрузки за четыре недели. Первое "
    "предложение? Добавить ещё двух контролёров. Знакомо? В этом уроке вы изучите решение "
    "проблем методом A3. Вы увидите, как рассказать всю историю проблемы на одном листе, от "
    "реального разрыва до проверенного решения. Наш пример — Картик, инженер-испытатель линии "
    "сборки серверов. Он пишет свой первый A3."
)
OUTRO_SCRIPT = (
    "Итак, три вещи. Начинайте с измеримого разрыва, а не с причины или решения. Пойдите и "
    "посмотрите, и докажите каждую причину фактами. И стандартизируйте только то, что пилот "
    "действительно доказал. Задание на неделю: выберите одну повторяющуюся проблему и "
    "запишите её формулировку на листе A3. Отличная работа! Дальше — диаграмма сгорания, "
    "контроль работы во времени."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What an A3 Is",
        "points": [("Named after the A3 paper size", "A3 назван по формату"),
                   ("The whole problem story on one page", "Он рассказывает всю историю"),
                   ("Define, find causes, test, sustain", "Вы определяете проблему"),
                   ("Visual, and built as a team", "Это наглядно")],
        "example": "Karthik's report said “operators are careless”. His manager handed back one blank A3 "
                   "sheet.",
        "example_cue": "В его отчёте было",
        "script": "A3 назван по формату бумаги. Он рассказывает всю историю проблемы на одном листе. Вы "
                  "определяете проблему, находите реальные причины, проверяете решения и закрепляете "
                  "результат. Это наглядно, и делается командой. Вот как начался первый A3 Картика. В его "
                  "отчёте было: операторы невнимательны. Руководитель вернул отчёт с чистым листом A3. Так "
                  "что же на самом деле считать проблемой?",
    },
    {
        "key": "p02", "num": 2, "title": "Problems Are Gaps",
        "points": [("A problem is a measurable gap", "Проблема — это разрыв"),
                   ("Don't jump from complaint to solution", "A3 не даёт перескочить"),
                   ("A gap can be measured and investigated", "Разрыв можно измерить")],
        "example": "“Operators are careless” is blame. “Boot failures rose to 4.8%” is a gap.",
        "example_cue": "Сравните два утверждения",
        "script": "Главная идея. Проблема — это разрыв между тем, что происходит, и нужным стандартом. A3 "
                  "не даёт перескочить от жалобы сразу к решению. Сравните два утверждения. «Операторы "
                  "невнимательны» — это обвинение. «Отказы загрузки выросли до четырёх целых восьми десятых "
                  "процента» — это разрыв. Разрыв можно измерить. И его можно расследовать. Какие "
                  "утверждения чаще звучат у вас в цехе?",
    },
    {
        "key": "p03", "num": 3, "title": "Where A3 Fits: PDCA",
        "points": [("Problems that keep coming back", "Для проблем, которые возвращаются"),
                   ("Problems teams must solve together", "Он особенно силён"),
                   ("Built on Plan · Do · Check · Act", "в основе лежит PDCA")],
        "example": "Karthik's boot failures: repeated, costly and cross-functional.",
        "example_cue": "Отказы загрузки у Картика",
        "script": "Где применять A3? Для проблем, которые возвращаются снова и снова. Повторный брак, "
                  "простои, дефицит и недовыпуск — хорошие кандидаты. Он особенно силён, когда "
                  "производство, качество и инженеры решают задачу вместе. А в основе лежит PDCA. Вы "
                  "планируете, затем проводите небольшой пилот. Проверяете результат по цели. Затем "
                  "действуете: стандартизируете или пересматриваете. Отказы загрузки у Картика подходят "
                  "идеально. Так что же пишется на листе?",
    },
    {
        "key": "p04", "num": 4, "title": "Anatomy of an A3",
        "points": [("Left: background, current condition, target", "Левая сторона"),
                   ("Root-cause analysis: why the gap exists", "Анализ коренных причин объясняет"),
                   ("Right: countermeasures, plan, follow-up", "Правая сторона"),
                   ("Each panel answers one question", "Каждый блок отвечает")],
        "example": "Karthik's sheet: seven panels, one page, read left to right.",
        "example_cue": "На листе Картика семь блоков",
        "script": "Представьте лист. Левая сторона рассказывает историю до сих пор. Предыстория: почему это "
                  "важно сейчас. Текущее состояние: что происходит на деле. Цель: какой результат и к "
                  "какому сроку. Анализ коренных причин объясняет, откуда разрыв. Правая сторона — это "
                  "действия: контрмеры, план и контроль. Каждый блок отвечает на один вопрос. На листе "
                  "Картика семь блоков, слева направо. Назовёте вопрос за каждым?",
    },
    {
        "key": "p05", "num": 5, "title": "The Problem Statement",
        "points": [("Name the gap, never a cause", "называет разрыв"),
                   ("Line · product · period · measure", "Назовите линию"),
                   ("Clear denominator, same definitions", "Один понятный знаменатель"),
                   ("No blame, no solution", "Нет обвинений")],
        "example": "Line 2, last month: 4.8% of 12,000 servers failed first boot test, vs a 1.5% reference.",
        "example_cue": "Вот версия Картика",
        "script": "Теперь самый трудный блок. Хорошая формулировка проблемы называет разрыв, но не "
                  "утверждает причину. Назовите линию, изделие, период и показатель. Один понятный "
                  "знаменатель и одинаковые определения. Вот версия Картика. За последний месяц доля "
                  "отказов первого теста загрузки на линии два — в среднем четыре целых восемь десятых "
                  "процента. Эталон — полтора процента, на двенадцать тысяч серверов. Заметили, чего нет? "
                  "Нет обвинений и нет решения.",
    },
    {
        "key": "p06", "num": 6, "title": "Go and See: the 3G",
        "points": [("Gemba: the real place", "Гемба — реальное место"),
                   ("Genbutsu: the real things", "Гэмбуцу — реальные вещи"),
                   ("Genjitsu: the real facts", "Гэндзицу — реальные факты")],
        "example": "7 of 10 failed servers at the bench: a memory module sitting slightly raised.",
        "example_cue": "Картик положил на стол десять",
        "script": "Прежде чем открывать таблицы, пойдите и посмотрите. В бережливом производстве это "
                  "называют 3G. Гемба — реальное место: вы стоите у испытательного стенда. Гэмбуцу — "
                  "реальные вещи: отказавшие серверы, оснастка, журналы тестов. Гэндзицу — реальные факты, "
                  "которые вы проверяете сами. Картик положил на стол десять отказавших серверов. В семи "
                  "модуль памяти сидел неплотно. Показал бы это хоть один отчёт?",
    },
    {
        "key": "p07", "num": 7, "title": "Data You Can Trust",
        "points": [("One clear definition", "начинаются с чёткого определения"),
                   ("Count unique units: retests can't hide failures", "Почему уникальные?"),
                   ("Check timestamps, serials, calibration", "Верны ли отметки времени"),
                   ("Line log matches the MES", "Совпадает ли журнал линии")],
        "example": "First-pass failure rate = unique servers failing their first valid test ÷ unique servers "
                   "tested.",
        "example_cue": "Доля отказов с первого раза",
        "script": "Хорошие данные начинаются с чёткого определения. Правило Картика было простым. Доля "
                  "отказов с первого раза — это уникальные серверы, не прошедшие первый корректный тест, "
                  "делённые на уникальные проверенные серверы. Почему уникальные? Потому что перепроверки "
                  "могут скрыть отказы или посчитать сервер дважды. Затем проверьте сами данные. Верны ли "
                  "отметки времени, уникален ли каждый серийный номер? Откалиброван ли тестер? Совпадает ли "
                  "журнал линии с MES? Только тогда графику можно верить.",
    },
    {
        "key": "p08", "num": 8, "title": "Seeing the Gap",
        "points": [("Weekly trend: rising every week", "Недельный тренд Картика рос"),
                   ("About 400 extra failures", "Это почти четыреста"),
                   ("Pareto: sort failures by mode", "Затем диаграмма Парето")],
        "example": "Memory not detected: 288 of 576 failures, half of the total.",
        "example_cue": "«Память не обнаружена»",
        "script": "Что же показал график? Недельный тренд Картика рос каждую неделю. К четвёртой неделе он "
                  "дошёл до пяти с половиной процентов. При эталонном уровне ожидалось бы около ста "
                  "восьмидесяти отказов. А их было пятьсот семьдесят шесть. Это почти четыреста лишних. "
                  "Затем диаграмма Парето разделила их по видам отказа. «Память не обнаружена» — половина. "
                  "Разрыв ясен, но причину он не доказывает. С чего бы вы начали?",
    },
    {
        "key": "p09", "num": 9, "title": "Target & Scope",
        "points": [("Target: 2% or less within 6 weeks", "У Картика она была чёткой"),
                   ("Guardrails: test time, retests, escapes", "Добавьте и ограничители"),
                   ("Scope: what's in, what's out", "Затем задайте рамки")],
        "example": "Out of scope: loosening the test limits to look better.",
        "example_cue": "Ослабление пределов теста",
        "script": "Дальше поставьте цель, которую реально проверить. У Картика она была чёткой. Снизить "
                  "отказы первого теста загрузки на линии два до двух процентов или ниже за шесть недель. "
                  "Добавьте и ограничители: время теста, долю перепроверок, пропущенный брак. Они не дадут "
                  "победить обманом. Затем задайте рамки. Отказы памяти на линии два — входят. Ослабление "
                  "пределов теста — нет. Понимаете, почему это важно?",
    },
    {
        "key": "p10", "num": 10, "title": "Exploring Causes: Ishikawa",
        "points": [("Think broadly first", "думайте широко"),
                   ("Six M's: people, machine, method…", "Она делит возможные причины"),
                   ("Every branch is a guess until checked", "Каждая ветка — лишь догадка")],
        "example": "Is insertion trained? Has the chassis changed? Does latching vary by lot?",
        "example_cue": "Команда Картика задала",
        "script": "Так почему возник разрыв? Сначала думайте широко, с диаграммой Исикавы. Она делит "
                  "возможные причины на шесть «М». Люди, машина, метод, материал, измерение и среда. "
                  "Команда Картика задала вопросы по каждой. Обучен ли метод установки? Менялся ли корпус? "
                  "Зависит ли фиксация модуля от партии? Но осторожно. Каждая ветка — лишь догадка, пока вы "
                  "её не проверите. Как же сузить поиск?",
    },
    {
        "key": "p11", "num": 11, "title": "Root Cause: Five Whys",
        "points": [("Ask why, step by step", "копайте вглубь методом пять почему"),
                   ("End at a process cause you can fix", "Это причина в процессе"),
                   ("A chain isn't proof: test it", "Но цепочка")],
        "example": "Root cause: work instructions weren't reviewed when the chassis changed.",
        "example_cue": "Рабочие инструкции не пересмотрели",
        "script": "Затем копайте вглубь методом пять почему. Почему серверы не прошли тест загрузки? Модуль "
                  "памяти был вставлен не до конца. Почему? Защёлка закрылась раньше, чем модуль сел. "
                  "Почему? В новом корпусе меньше места, чтобы давить ровно. Почему метод не изменили? "
                  "Рабочие инструкции не пересмотрели при смене корпуса. Это причина в процессе, её можно "
                  "устранить. Но цепочка — не доказательство. Картик вставлял модули под углом, и отказ "
                  "появлялся каждый раз.",
    },
    {
        "key": "p12", "num": 12, "title": "Countermeasures & Containment",
        "points": [("Break the verified cause", "разрывают причину"),
                   ("Judge: effect, risk, cost, sustain", "Оцените каждую"),
                   ("Contain now, fix for good", "А пока — локализуйте")],
        "example": "Insertion guide · latch check · work-instruction review on every chassis change",
        "example_cue": "Команда Картика выбрала три",
        "script": "Теперь выберите контрмеры, которые разрывают причину. Команда Картика выбрала три. "
                  "Направляющую, которая держит модуль ровно. Проверку защёлки до того, как сервер уйдёт со "
                  "станции. И пересмотр рабочей инструкции при каждой смене корпуса. Оцените каждую по "
                  "эффекту, риску, стоимости и лёгкости поддержания. А пока — локализуйте. Подозрительные "
                  "серверы задержали и перепроверили. Локализация защищает клиента, но это не решение.",
    },
    {
        "key": "p13", "num": 13, "title": "Plan & Owners",
        "points": [("One owner, a due date, evidence", "в плане у каждого действия один ответственный"),
                   ("Weeks 1–2: confirm cause, pilot", "Инженеры-испытатели подтверждают"),
                   ("Weeks 3–4: update SOP, train every shift", "Обслуживание и производство"),
                   ("Weeks 5–6: verify the results", "Качество проверяет")],
        "example": "Stuck? Escalate with the exact blocker and the decision you need.",
        "example_cue": "Застряли?",
        "script": "Действие без ответственного редко выполняется. Поэтому в плане у каждого действия один "
                  "ответственный, срок и доказательство. Инженеры-испытатели подтверждают причину на первой "
                  "неделе. Технологи испытывают направляющую на второй. Обслуживание и производство "
                  "обновляют SOP и обучают все смены к четвёртой неделе. Качество проверяет результат на "
                  "пятой и шестой. Застряли? Эскалируйте с конкретным препятствием. Как же понять, что "
                  "сработало?",
    },
    {
        "key": "p14", "num": 14, "title": "Pilot & Check",
        "points": [("Same product mix as the baseline", "с тем же составом продукции"),
                   ("4.8% down to 1.6%: target met", "Отказы упали"),
                   ("Guardrails checked too", "он проверил и ограничители"),
                   ("Missed? Revisit the cause, not the target", "Если нет — вернитесь")],
        "example": "Pilot: 48 failures in 3,000 servers = 1.6%.",
        "example_cue": "Картик провёл его",
        "script": "Пилот — это эксперимент, а не объявление. Картик провёл его на трёх тысячах серверов, с "
                  "тем же составом продукции, что и в базе. Отказы упали до одной целой шести десятых "
                  "процента. Цель достигнута. Но он проверил и ограничители. Время теста не изменилось, "
                  "другие виды отказов не выросли. Держалось ли на всех сменах? Да. Если нет — вернитесь к "
                  "причине, но никогда тихо не меняйте цель.",
    },
    {
        "key": "p15", "num": 15, "title": "Sustain & Your 30-Day A3",
        "points": [("Update SOP, checklist, training", "Обновите SOP"),
                   ("Shift-start check; review at 30/60/90 days", "Добавьте проверку защёлки"),
                   ("Copy only to lines that truly match", "Переносите на другие линии"),
                   ("Your own A3 in 30 days", "Теперь ваша очередь")],
        "example": "Days 1–5: one real problem, baseline at the gemba. Day 20: causes and pilot. Day 30: "
                   "present your A3.",
        "example_cue": "За первые пять дней",
        "script": "Наконец, сделайте новый способ нормой. Обновите SOP, чек-лист и обучение. Добавьте "
                  "проверку защёлки в начале каждой смены и смотрите тренд через тридцать, шестьдесят и "
                  "девяносто дней. Переносите на другие линии, только убедившись, что они совпадают. Теперь "
                  "ваша очередь. За первые пять дней выберите одну реальную проблему и проверьте базу на "
                  "гембе. К двадцатому дню подтвердите причины и проведите пилот. К тридцатому дню "
                  "представьте свой A3.",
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
        "q_script": "Быстрая проверка. Какая из этих формулировок проблемы для A3 лучшая? Подумайте несколько "
                    "секунд.",
        "a_script": "Вторая. Она называет линию, период и показатель и не утверждает причину. Остальные — "
                    "обвинение и решение.",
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
        "q_script": "Ещё один вопрос, на этот раз ситуация. Пилот Картика достигает цели, но доля "
                    "перепроверок удваивается. Что ему делать? Подумайте.",
        "a_script": "Расследуйте, прежде чем стандартизировать. Ограничитель сдвинулся, значит, решение может "
                    "скрывать отказы, а не устранять их.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
