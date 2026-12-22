"""why_why in Russian, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Russian neural female voice (ru-RU-SvetlanaNeural).

  bash tools/build_hindi.sh why_why_ru --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "ww_ru"
NAME = "why_why_ru"
LANG = "ru"
VOICE = "ru-RU-SvetlanaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Russian script for the voice. Longest first.
SPOKEN = {
    "X-Matrix": "икс-матрица",
    "Why-Why": "почему-почему",
    "Pareto": "Парето",
    "Gemba": "гемба",
    "5W2H": "пять-дабл-ю-два-эйч",
    "FMEA": "эф-эм-и-эй",
    "HDMI": "эйч-ди-эм-ай",
    "SOP": "эс-о-пи",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Двадцать один телефон не прошёл тест зарядки. Ответ нашёлся быстро: ошибка оператора. "
    "Через два дня всё повторилось. Знакомо? В этом уроке — анализ почему-почему, его часто "
    "называют «пять почему». Вы научитесь копать глубже лёгкого ответа, до причины, которую "
    "можно доказать и контролировать. Наш пример — Неха, инженер по качеству на линии "
    "телефонов. Посмотрим, как она это делает."
)
OUTRO_SCRIPT = (
    "Итак, запомните три вещи. Начните с чёткой проблемы и сначала защитите клиента. "
    "Подкрепляйте каждое «почему» фактами и проверяйте, прежде чем назвать его коренной "
    "причиной. И устраняйте и то, как это случилось, и то, почему ушло дальше. Задание на "
    "неделю. Возьмите один повторный дефект и напишите для него формулировку 5W2H. Отличная "
    "работа! Дальше — X-матрица, связь стратегии с действиями."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Why-Why Is",
        "points": [("Ask why, again and again, with facts", "Анализ почему-почему значит"),
                   ("Five isn't a rule", "но пять не правило"),
                   ("Stop at a cause you can prove & control", "Вы останавливаетесь, когда")],
        "example": "Charging failure is the symptom: connector seating, board damage, fixture contact or "
                   "tester setup could cause it.",
        "example_cue": "На линии Нехи",
        "script": "Суть. Анализ почему-почему значит снова и снова спрашивать, почему возникла проблема, с "
                  "фактами в каждом ответе. Его называют «пять почему», но пять не правило. Вы "
                  "останавливаетесь, когда дошли до причины, которую можно доказать и контролировать. На "
                  "линии Нехи сбой зарядки — симптом. Это может быть посадка разъёма, повреждение платы, "
                  "контакт оснастки или настройка тестера. Ни одна не коренная, пока не проверена. А как "
                  "это связано с другими методами?",
    },
    {
        "key": "p02", "num": 2, "title": "Why-Why & Root Cause Analysis",
        "points": [("One tool inside root cause analysis", "Почему-почему — один из инструментов"),
                   ("Go to the real place, see the real product", "Идите на место"),
                   ("What evidence supports this why?", "спрашивайте, какие факты"),
                   ("Human action is a clue, not the answer", "А действие человека")],
        "example": "Missing screws on an audio line: 'operator forgot' wasn't enough — the team checked the "
                   "feeder and sequence.",
        "example_cue": "Когда на аудиолинии пропадали винты",
        "script": "Почему-почему — один из инструментов анализа коренных причин. Рядом — диаграмма Исикавы, "
                  "диаграмма Парето и эксперименты. Он хорош для ясной цепочки причин и следствий. Идите на "
                  "место и смотрите на реальное изделие. На каждом шаге спрашивайте, какие факты "
                  "подтверждают это «почему». А действие человека — подсказка, а не итог. Когда на "
                  "аудиолинии пропадали винты, «оператор забыл» было мало. Команда проверила питатель и "
                  "порядок сборки. С чего начать?",
    },
    {
        "key": "p03", "num": 3, "title": "Step 1: Define with 5W2H",
        "points": [("A sharp problem statement", "Начните с чёткой"),
                   ("5W2H: what, where, when, how found, how many", "Используйте 5W2H"),
                   ("Include the last known good", "Укажите последнее известное хорошее")],
        "example": "Line 2: 21 of 700 phones (3%) failed charging after the 11:00 fixture change; the shift "
                   "before ran under 0.5%.",
        "example_cue": "На линии два",
        "script": "Начните с чёткой формулировки проблемы. На размытую проблему — размытые ответы. "
                  "Используйте 5W2H. Что отказало, где, когда, как нашли и сколько. Укажите последнее "
                  "известное хорошее состояние. Вот формулировка Нехи. На линии два двадцать один из "
                  "семисот телефонов не прошёл тест зарядки. Это три процента, сразу после смены оснастки в "
                  "одиннадцать. Прошлая смена давала меньше половины процента. Заметьте, сколько это уже "
                  "говорит. А как же уже собранные телефоны?",
    },
    {
        "key": "p04", "num": 4, "title": "Step 2: Contain First",
        "points": [("Protect your customer first", "защитите клиента"),
                   ("Find the last known good point", "Найдите последнюю известную хорошую"),
                   ("Hold stock physically and in the system", "Задержите этот запас"),
                   ("Reconcile every unit", "Затем сверьте каждую единицу")],
        "example": "Sorting 100% protects the customer — it doesn't prove you've removed the cause.",
        "example_cue": "Сплошная сортировка",
        "script": "До анализа защитите клиента. Сдерживание ограничивает риск, пока идёт расследование. "
                  "Найдите последнюю известную хорошую точку и все серийные номера или партии после неё. "
                  "Задержите этот запас физически и в системе тоже. Затем сверьте каждую единицу. "
                  "Проверена, отказала, переделана, выпущена или ждёт. Неха задержала все телефоны, "
                  "собранные после смены оснастки. Но тут ловушка. Сплошная сортировка защищает клиента. Но "
                  "не доказывает, что причина устранена. Что дальше?",
    },
    {
        "key": "p05", "num": 5, "title": "Step 3: Facts at the Gemba",
        "points": [("Compare failed vs known-good units", "сравните отказавшие изделия"),
                   ("Check settings, fixtures, versions, lots", "Проверьте настройки"),
                   ("Preserve evidence before adjusting", "Сохраните улики"),
                   ("Saw · source · might mean", "Ведите три колонки")],
        "example": "Neha photographed and labeled each failed phone by serial, then pulled the tester and "
                   "maintenance logs.",
        "example_cue": "Неха сфотографировала",
        "script": "Анализ хорош настолько, насколько хороши факты. Идите на гемба и сравните отказавшие "
                  "изделия с хорошими. Проверьте настройки, оснастку, калибровку, версии ПО и партии "
                  "поставщиков. Сохраните улики, пока никто ничего не подкрутил. Неха сфотографировала и "
                  "пометила каждый отказавший телефон по серийному номеру. Затем взяла журналы тестера и "
                  "записи обслуживания. Ведите три колонки. Что вы увидели, откуда это и что это может "
                  "значить. Теперь можно спрашивать «почему».",
    },
    {
        "key": "p06", "num": 6, "title": "Step 4: Build the Chain",
        "points": [("Start from the observed event", "Запишите наблюдаемое событие"),
                   ("Each arrow is a claim you can check", "Каждая стрелка — утверждение"),
                   ("Facts, not 'carelessness'", "Используйте конкретные факты"),
                   ("Branch when causes combine", "Ветвите цепочку")],
        "example": "Wrong carton label → old print job → software allowed it → printer not linked to the "
                   "scanned product.",
        "example_cue": "Неверная этикетка на коробке",
        "script": "Вверху запишите наблюдаемое событие. Спросите, почему оно случилось. Затем — почему было "
                  "это условие. Каждая стрелка — утверждение, которое можно проверить. Спрашивайте, почему "
                  "возник дефект, а не кто виноват. Используйте конкретные факты, а не ярлыки вроде "
                  "«небрежности». Пример из упаковки. Неверная этикетка на коробке привела к старому "
                  "заданию печати. ПО это допустило: принтер не был связан со сканированным изделием. "
                  "Ветвите цепочку, если причин несколько.",
    },
    {
        "key": "p07", "num": 7, "title": "Occurrence, Escape & System",
        "points": [("Occurrence: how the defect was made", "Причина возникновения"),
                   ("Escape: why nobody caught it", "Причина пропуска"),
                   ("System: why controls missed the risk", "А системная причина"),
                   ("Each needs its own fix", "Каждой нужно")],
        "example": "Fixture allows partial battery seating (occurrence); final test missed intermittent "
                   "contact (escape).",
        "example_cue": "На линии Нехи",
        "script": "Полный анализ обычно содержит не одну цепочку. Причина возникновения объясняет, как "
                  "появился дефект. Причина пропуска — почему его никто не поймал. А системная причина — "
                  "почему ваш контроль вообще упустил этот риск. На линии Нехи оснастка позволяла батарее "
                  "сесть не до конца. Это возникновение. Финальный тест не проверял прерывистый контакт. "
                  "Это пропуск. Каждой нужно своё решение. А если возможных причин много?",
    },
    {
        "key": "p08", "num": 8, "title": "Fishbone & Pareto",
        "points": [("Fishbone: 6 cause groups", "Диаграмма Исикавы делит идеи"),
                   ("Pareto: rank by frequency", "Диаграмма Парето ранжирует"),
                   ("Rare safety risks still matter", "Но редкий риск для безопасности"),
                   ("A fishbone is guesses, not proof", "диаграмма Исикавы — список")],
        "example": "Neha's top two defect types made up 65% of the total — that's where she focused first.",
        "example_cue": "Два главных типа",
        "script": "Когда причин много, начните широко. Диаграмма Исикавы делит идеи на людей, машину, "
                  "метод, материал, измерения и среду. Диаграмма Парето ранжирует дефекты по частоте. Два "
                  "главных типа дефектов у Нехи дали шестьдесят пять процентов. С них она и начала. Но "
                  "редкий риск для безопасности важен, даже если случаев мало. И помните, диаграмма Исикавы "
                  "— список догадок, а не доказательство. Как же доказать причину?",
    },
    {
        "key": "p09", "num": 9, "title": "Prove the Cause",
        "points": [("Predict what should change", "До испытания"),
                   ("Keep other factors fixed", "Остальные факторы держите неизменными"),
                   ("Test good and bad, across shifts", "Проверьте и хорошие, и плохие")],
        "example": "Good vs worn fixture pins, with the same parts: the failures followed the worn pins.",
        "example_cue": "Неха подозревала",
        "script": "Логичной цепочки мало. Её нужно проверить. До испытания запишите, что должно измениться, "
                  "если ваша причина верна. Остальные факторы держите неизменными: партию материала, версию "
                  "программы. Проверьте и хорошие, и плохие условия, в разных сменах. Неха подозревала "
                  "изношенный штифт оснастки. Она проверила хорошие и изношенные штифты на тех же деталях. "
                  "Отказы шли за изношенными. Что опровергло бы её? Отказы, оставшиеся с хорошими штифтами.",
    },
    {
        "key": "p10", "num": 10, "title": "Corrective Action & Poka Yoke",
        "points": [("Fix the cause, not the symptom", "Теперь устраните причину"),
                   ("Engineered prevention beats reminders", "Инженерная защита"),
                   ("Fix occurrence + independent escape check", "Устраните возникновение"),
                   ("Update FMEA, SOP, training", "Затем обновите FMEA")],
        "example": "Wrong audio labels: the printer now needs a matching serial scan first. Retraining "
                   "relies on memory.",
        "example_cue": "Для аудиоустройств",
        "script": "Теперь устраните причину, а не только симптом. Инженерная защита лучше напоминаний. Это "
                  "ключевая оснастка, блокировка по штрихкоду и датчики наличия. Устраните возникновение и "
                  "добавьте независимую проверку от пропуска. Затем обновите FMEA, SOP и обучение. Для "
                  "аудиоустройств принтер теперь сначала требует скан совпадающего серийного номера. Почему "
                  "переобучение — слабое решение? Оно опирается на память, а память подводит. Как узнать, "
                  "что решение сработало?",
    },
    {
        "key": "p11", "num": 11, "title": "Verify & Close",
        "points": [("Finished ≠ proven", "Выполнить действие"),
                   ("Challenge: good, bad, boundary samples", "Проверьте новый контроль"),
                   ("Watch recurrence and yield", "Следите за повторами"),
                   ("No new downtime or false rejects", "Убедитесь, что нет")],
        "example": "Neha's closure rule: zero repeats over 10 production days, challenge tests passed, every "
                   "suspect unit accounted for.",
        "example_cue": "Неха согласовала",
        "script": "Выполнить действие ещё не значит доказать, что оно работает. Проверьте новый контроль на "
                  "хороших, плохих и граничных образцах. Следите за повторами и выходом с первого раза по "
                  "сменам, моделям и переналадкам. Убедитесь, что нет новых простоев и ложных отбраковок. "
                  "Неха согласовала с заводом правило закрытия. Ноль повторов за десять рабочих дней, тесты "
                  "пройдены, и каждая подозрительная единица учтена. Ваш завод задаёт своё правило. Затем "
                  "его утверждает качество.",
    },
    {
        "key": "p12", "num": 12, "title": "Why-Why KPIs",
        "points": [("Measure speed and results", "Измеряйте и скорость"),
                   ("Leading: fast containment, verified actions", "Опережающие показатели"),
                   ("Lagging: defect rate, recurrence", "Запаздывающие"),
                   ("Keep definitions stable", "Держите определения стабильными")],
        "example": "50 → 15 defects = a 70% drop. ₹1.2 lakh cost, ₹30,000 saved a month = 4-month payback.",
        "example_cue": "Дефекты у Нехи упали",
        "script": "Измеряйте и скорость, и результат. Опережающие показатели — быстрое сдерживание и "
                  "проверенные действия. Запаздывающие — уровень дефектов и повторы. Держите определения "
                  "стабильными, чтобы число не «улучшали» их сменой. Дефекты у Нехи упали с пятидесяти до "
                  "пятнадцати при том же объёме. Это минус семьдесят процентов. Решение стоило один и две "
                  "десятых лакха рупий и экономит тридцать тысяч в месяц. Окупаемость — четыре месяца. Что "
                  "из этого ваша команда отслеживает?",
    },
    {
        "key": "p13", "num": 13, "title": "Case Study: Charging Failure",
        "points": [("Phone or tester? Test that first", "Неисправен телефон"),
                   ("Retested on a second tester: still failed", "Она перепроверила отказавшие телефоны"),
                   ("Worn pin on the assembly fixture", "Разъём батареи сидел"),
                   ("Fix: new pins, life limits, setup check", "Решение: новые штифты")],
        "example": "The failed phones failed again on a second tester: the phones really were faulty.",
        "example_cue": "Они отказали и там",
        "script": "Вот как сложилось дело Нехи. Неисправен телефон или тестер? Она перепроверила отказавшие "
                  "телефоны на втором тестере. Они отказали и там, значит, дефект был в телефонах. Цепочка "
                  "такая. Разъём батареи сидел не до конца, потому что изношенный пружинный штифт новой "
                  "сборочной оснастки не дожимал его. Он износился, потому что интервала замены не было. "
                  "Решение: новые штифты, лимиты ресурса и проверка наладки. Вы бы сначала проверили "
                  "тестер?",
    },
    {
        "key": "p14", "num": 14, "title": "Set-Top Box & Audio",
        "points": [("Different products, different evidence", "Разным изделиям нужны"),
                   ("Set-top box: HDMI soldering, firmware, tester", "Если у приставки"),
                   ("Audio: trace kit, packing sequence, scans", "Если у аудиоустройства"),
                   ("Deploy proven fixes to similar lines", "Когда решение доказано")],
        "example": "Missing remote: the kit skipped it, then the carton closed without a remote scan.",
        "example_cue": "В комплект не положили пульт",
        "script": "Разным изделиям нужны разные факты. Если у приставки нет изображения, проверьте пайку "
                  "HDMI, прошивку и настройки тестера. И спросите, почему финальная проверка экрана это "
                  "пропустила. Если у аудиоустройства нет пульта, проследите комплект, порядок упаковки и "
                  "сканы. В комплект не положили пульт. Потом коробку закрыли без скана пульта. Когда "
                  "решение доказано, внедрите его и на похожих линиях. Готовы к плану внедрения?",
    },
    {
        "key": "p15", "num": 15, "title": "90-Day Deployment",
        "points": [("Pilot line + a few facilitators", "Начните с одной пилотной"),
                   ("Days 1–30: triggers, roles, templates", "В первые тридцать дней"),
                   ("Days 31–60: investigate, test hypotheses", "В следующие тридцать"),
                   ("Days 61–90: challenge, update, spread", "В последние тридцать")],
        "example": "Audit for real samples and verified links — not neat forms.",
        "example_cue": "Проверяйте реальные образцы",
        "script": "Сделайте почему-почему частью ежедневной работы. Начните с одной пилотной линии высокого "
                  "риска, обучите нескольких ведущих. В первые тридцать дней задайте триггеры, роли и "
                  "шаблоны. В следующие тридцать проведите реальные расследования, проверьте гипотезы. В "
                  "последние тридцать испытайте решения, обновите контроль, поделитесь уроками. Проверяйте "
                  "реальные образцы и доказанные связи, а не формы. Спрашивайте «почему», пока причина не "
                  "доказана. Затем исключите повтор.",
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
        "q_script": "Быстрая проверка. Финальный тест пропустил недосаженный разъём батареи. Что это за "
                    "причина? Подумайте пару секунд.",
        "a_script": "Это причина пропуска. Дефект возник раньше. Пропуск объясняет, почему наши проверки его "
                    "не поймали.",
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
        "q_script": "Ещё вопрос, теперь ситуация. Тридцать коробок получили неверные этикетки, и кто-то винит "
                    "оператора. Что команде сделать сначала? Подумайте.",
        "a_script": "Сначала отделите сомнительные короба. Потом спросите, как процесс допустил не ту "
                    "этикетку. Переобучение и таблички зависят от памяти, повтор редко остановят.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
