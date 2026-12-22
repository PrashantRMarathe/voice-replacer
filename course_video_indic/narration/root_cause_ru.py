"""root_cause in Russian, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Russian neural female voice (ru-RU-SvetlanaNeural).

  bash tools/build_hindi.sh root_cause_ru --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "rc_ru"
NAME = "root_cause_ru"
LANG = "ru"
VOICE = "ru-RU-SvetlanaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Russian script for the voice. Longest first.
SPOKEN = {
    "Root Cause Analysis": "анализ коренных причин",
    "Skill Training Matrix": "матрица навыков",
    "Poka Yoke": "пока-ёкэ",
    "Ishikawa": "Исикава",
    "Pareto": "Парето",
    "5W2H": "пять-дабл-ю-два-эйч",
    "QRQC": "кью-ар-кью-си",
    "FMEA": "эф-эм-и-эй",
    "RCA": "ар-си-эй",
    "DOE": "ди-о-и",
    "MES": "эм-и-эс",
    "SOP": "эс-о-пи",
    "SKU": "эс-кей-ю",
    "AOI": "эй-о-ай",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Тридцать шесть камер за одно утро не прошли тест фокуса. Через час у трёх человек было "
    "три разных ответа. Оснастка. Объектив. Тестер. Кто прав? В этом уроке — анализ коренных "
    "причин. Вы научитесь идти от симптома к доказанной причине и устранять её навсегда. Наш "
    "пример — Лакшми, инженер по качеству на заводе камер. Посмотрим, как она это выяснит."
)
OUTRO_SCRIPT = (
    "Итак, запомните три вещи. Чётко определите проблему и сначала защитите клиента. Считайте "
    "каждую причину гипотезой, пока тест её не докажет. И устраняйте и то, почему это "
    "случилось, и то, почему ушло к клиенту. Задание на неделю. Возьмите одну закрытую "
    "проблему и проверьте, тестировали ли вообще её коренную причину. Отличная работа! Дальше "
    "— матрица навыков."
)

# One story thread: Lakshmi's network-camera plant. Line 3: 36 of 1,200 units fail
# focus after the 10:00 changeover (3.0% vs 0.5% baseline); Line 2 has no failures.
# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What RCA Is",
        "points": [("Symptom: what you observe", "Симптом"),
                   ("Mechanism: how it happened", "Механизм"),
                   ("Root cause: controllable, with evidence", "Коренная причина")],
        "example": "Blurry image = the symptom. A wrong spacer might be the cause — not confirmed until it's "
                   "tested.",
        "example_cue": "На линии Лакшми",
        "script": "Главная идея. Анализ коренных причин — расследование на фактах: почему что-то пошло не "
                  "так. Он разделяет три вещи. Симптом — то, что вы видите. Механизм — как это случилось. "
                  "Коренная причина — условие, которым вы управляете, подтверждённое фактами. На линии "
                  "Лакшми размытый снимок — симптом. Причиной может быть не та прокладка. Но без проверки "
                  "ничего не подтверждено. Где его место?",
    },
    {
        "key": "p02", "num": 2, "title": "RCA in the Quality System",
        "points": [("Detect a deviation", "Сначала вы выявляете"),
                   ("Contain to protect the customer", "Затем локализуете"),
                   ("Investigate with real data", "Далее расследуете"),
                   ("Correct, then verify over time", "Устраняете подтверждённые")],
        "example": "A successful sort protects the customer — it doesn't prove the cause is gone.",
        "example_cue": "Успешная сортировка защищает",
        "script": "RCA — звено замкнутого цикла. Сначала вы выявляете отклонение. Затем локализуете его, "
                  "чтобы защитить клиента. Далее расследуете на реальных данных. Устраняете подтверждённые "
                  "причины и проверяете результат во времени. Рядом стоят QRQC, FMEA, планы управления и "
                  "пока-ёкэ. И важный момент. Успешная сортировка защищает клиента. Но доказывает ли она, "
                  "что причины нет? Вовсе нет.",
    },
    {
        "key": "p03", "num": 3, "title": "Define: 5W2H & Is / Is Not",
        "points": [("Sharp, measurable problem", "начинается с чёткой"),
                   ("5W2H captures the facts", "Соберите факты по 5W2H"),
                   ("Is / Is Not: where it occurs, and doesn't", "сравнение «есть — нет»")],
        "example": "Line 3: 36 of 1,200 cameras failed focus after the 10:00 changeover. Line 2, another "
                   "fixture: none.",
        "example_cue": "Формулировка Лакшми была ясной",
        "script": "Хороший RCA начинается с чёткой, измеримой проблемы. Соберите факты по 5W2H. Затем "
                  "добавьте сильное сравнение «есть — нет». Где проблема есть, а где нет? Формулировка "
                  "Лакшми была ясной. На линии три тридцать шесть камер из тысячи двухсот не прошли фокус. "
                  "Началось после переналадки в десять часов. На линии два, с другой оснасткой, брака нет. "
                  "О чём говорит это сравнение?",
    },
    {
        "key": "p04", "num": 4, "title": "Evidence & Traceability",
        "points": [("Gather evidence before changing settings", "соберите доказательства"),
                   ("Keep failed and known-good samples", "Сохраните брак"),
                   ("Pull MES records, test logs, alarms", "Выгрузите записи MES"),
                   ("Record every recent change", "Запишите каждое недавнее изменение"),
                   ("Check gauge calibration", "И проверьте калибровку")],
        "example": "Lakshmi bagged ten failed and ten good cameras before anyone touched the fixture.",
        "example_cue": "Лакшми упаковала десять",
        "script": "Оно указывает на переналадку. Но сначала соберите доказательства, до любых изменений "
                  "настроек. Сохраните брак и годные образцы. Выгрузите записи MES, логи тестов и аварии "
                  "станков. Запишите каждое недавнее изменение: оснастка, прошивка, рецепт, партия "
                  "материала. И проверьте калибровку приборов, прежде чем верить малым разницам. Лакшми "
                  "упаковала десять плохих и десять годных камер. Повторит ли другой инженер ваши выводы по "
                  "вашим данным?",
    },
    {
        "key": "p05", "num": 5, "title": "Pareto: Pick Your Battle",
        "points": [("Rank by count, cost or risk", "Ранжируйте виды дефектов"),
                   ("Sort and add the running %", "Отсортируйте их"),
                   ("Split the top one by shift, station, supplier", "Затем разбейте главный"),
                   ("Severe risks jump the queue", "Серьёзный риск")],
        "example": "Wrong PCB 40 · missing screw 25 · focus 20 · label 10 · other 5 → top three = 85%.",
        "example_cue": "На линии Лакшми три",
        "script": "Когда проблем много, Парето помогает выбрать. Ранжируйте виды дефектов по числу, цене, "
                  "риску. Отсортируйте их, сложите накопленный процент. Часто немногие причины дают "
                  "основную часть потерь. На линии Лакшми три вида дефектов дали восемьдесят пять "
                  "процентов. Затем разбейте главный по сменам, постам, поставщикам. Учтите. Серьёзный риск "
                  "для безопасности или клиента — вне очереди, при любом ранге. Как копать глубже?",
    },
    {
        "key": "p06", "num": 6, "title": "5 Why: Test the Chain",
        "points": [("Five isn't a rule", "Пять — не правило"),
                   ("Evidence for every link", "Каждому звену нужны доказательства"),
                   ("Branch when there's more than one cause", "Ветвите, если"),
                   ("Never stop at 'operator error'", "никогда не останавливайтесь на ошибке оператора")],
        "example": "Missing screw → cycle finished without confirming it → torque signal not linked to MES.",
        "example_cue": "Возьмём пропущенный винт",
        "script": "Применяйте пять почему как цепочку проверяемых утверждений. Пять — не правило. Каждому "
                  "звену нужны доказательства. Ветвите, если причин несколько. И никогда не "
                  "останавливайтесь на ошибке оператора или нехватке обучения. Что в организации работы это "
                  "допустило? Возьмём пропущенный винт. Пост завершил цикл без подтверждения винта. Почему? "
                  "Сигнал затяжки не шёл в MES. Правдоподобная версия — не доказательство. Логи проверили?",
    },
    {
        "key": "p07", "num": 7, "title": "Fishbone & the 6M",
        "points": [("Fishbone = Ishikawa diagram", "Рыбья кость, или диаграмма Исикавы"),
                   ("People · machine · method", "Люди, машина, метод"),
                   ("Material · measurement · environment", "материал, измерение и среда"),
                   ("It doesn't prove which cause is true", "Рыбья кость не доказывает")],
        "example": "Lakshmi's fishbone: fixture wear, wrong recipe, lens tolerance, tester repeatability, "
                   "handling, heat.",
        "example_cue": "Команда Лакшми её заполнила",
        "script": "Рыбья кость, или диаграмма Исикавы, упорядочивает идеи. В ней шесть ветвей. Люди, "
                  "машина, метод, материал, измерение и среда. Команда Лакшми её заполнила. Износ оснастки, "
                  "неверный рецепт, допуск объектива, повторяемость тестера, обращение и нагрев. Отличный "
                  "список подозреваемых. Но главное. Рыбья кость не доказывает, какая причина верна. Для "
                  "каждой ветви вы пишете проверку, которая её подтвердит или отвергнет. Что изменилось?",
    },
    {
        "key": "p08", "num": 8, "title": "Change Analysis & Fault Trees",
        "points": [("Change analysis: failing vs last stable", "Это анализ изменений"),
                   ("Fault tree: work back with AND / OR", "используйте дерево отказов"),
                   ("Together ≠ cause", "Если две вещи")],
        "example": "No picture escapes only if the firmware is wrong AND the interlock is missing.",
        "example_cue": "Видеорегистратор уходит",
        "script": "Это анализ изменений. Вы сравниваете сбойное состояние с последним стабильным и "
                  "перечисляете все изменения между ними. Для сложных проблем используйте дерево отказов. "
                  "Оно идёт от отказа назад, с логикой «и», «или». Видеорегистратор уходит к клиенту без "
                  "картинки, только если прошивка неверна и блокировки нет. Но осторожно. Если две вещи "
                  "случились вместе, это не значит, что одна вызвала другую. Как же это доказать?",
    },
    {
        "key": "p09", "num": 9, "title": "Test Your Hypothesis",
        "points": [("Write a prediction", "Запишите прогноз"),
                   ("One factor at a time, or a DOE", "Меняйте один фактор"),
                   ("Enough samples, repeated", "Берите достаточно образцов"),
                   ("Check the gauge first", "сначала проверила прибор")],
        "example": "Approved vs suspect spacers, with the same camera, recipe and room.",
        "example_cue": "Лакшми сравнила одобренные",
        "script": "Запишите прогноз. Если прокладка неверная, отказов по фокусу станет больше. Затем "
                  "проверьте. Меняйте один фактор за раз или ставьте план эксперимента, DOE, если факторы "
                  "взаимосвязаны. Берите достаточно образцов, повторяйте опыт. Лакшми сравнила одобренные и "
                  "подозрительные прокладки при той же камере, рецепте и помещении. И сначала проверила "
                  "прибор. Если измерение гуляет, даже реальная разница скроется. Готовы к исправлению?",
    },
    {
        "key": "p10", "num": 10, "title": "Contain vs Correct vs Prevent",
        "points": [("Contain: protect the customer now", "Локализация защищает"),
                   ("Correct: remove the verified cause", "Корректирующая мера устраняет"),
                   ("Prevent: spread to similar lines", "А предупреждающая мера"),
                   ("Fix the escape cause too", "Устраните и причину пропуска")],
        "example": "Wrong board: scan the held stock → add an MES match → copy it to other variants.",
        "example_cue": "При неверной плате",
        "script": "Различайте три действия. Локализация защищает клиента сейчас. Корректирующая мера "
                  "устраняет подтверждённую причину. А предупреждающая мера переносит урок на похожие "
                  "линии. Устраните и причину пропуска блокировкой или проверкой наличия. При неверной "
                  "плате сканируете задержанный запас. Затем добавляете сверку в MES и переносите на "
                  "варианты. Одно правило. Не выпускайте задержанное, если исправление лишь заказано. Как "
                  "закрепить?",
    },
    {
        "key": "p11", "num": 11, "title": "Link to FMEA & Poka Yoke",
        "points": [("Link each cause to a failure mode", "Свяжите каждую подтверждённую причину"),
                   ("Update the control plan", "Обновите план управления"),
                   ("Validate Poka Yoke: good, bad, borderline", "Проверьте каждое Poka"),
                   ("Update SOP, training, audits", "Затем обновите SOP")],
        "example": "Ask: does the new control prevent the error, detect it, or only make it visible?",
        "example_cue": "Новый контроль предотвращает",
        "script": "Верните полученные знания в систему. Свяжите каждую подтверждённую причину с видом "
                  "отказа в FMEA и переоцените риск. Обновите план управления: метод, реакция, "
                  "ответственный. Проверьте каждое Poka Yoke на заведомо годных, заведомо плохих и "
                  "пограничных деталях. Затем обновите SOP, обучение и вопросы аудита. Спросите себя. Новый "
                  "контроль предотвращает ошибку, обнаруживает её или только делает видимой?",
    },
    {
        "key": "p12", "num": 12, "title": "RCA Metrics",
        "points": [("Don't count closed forms as success", "Не заявляйте успех"),
                   ("Defect rate ≠ first pass yield", "Отслеживайте уровень дефектов"),
                   ("Track repeats after closure", "Отслеживайте, как часто"),
                   ("Cost and payback", "Сколько он стоит")],
        "example": "60 → 12 defects per 20,000: an 80% cut. ₹90,000 control saving ₹15,000/month = 6-month "
                   "payback.",
        "example_cue": "Контроль, снижающий дефекты",
        "script": "Измеряйте и качество расследований, и их эффект. Не заявляйте успех лишь из-за закрытой "
                  "формы. Отслеживайте уровень дефектов и выход годных с первого раза, но не путайте их. "
                  "Отслеживайте, как часто проблемы возвращаются после закрытия. Контроль, снижающий "
                  "дефекты на восемьдесят процентов, звучит отлично. Сколько он стоит и как быстро "
                  "окупится? У Лакшми окупился за шесть месяцев. Теперь её полный случай.",
    },
    {
        "key": "p13", "num": 13, "title": "Case Study: Focus Failure",
        "points": [("Held every camera since the last good first-off", "Лакшми задержала все камеры"),
                   ("Four suspects: spacer, recipe, seating, tester", "Команда назвала четырёх"),
                   ("Measured, compared logs, cross-over test", "Они измерили прокладки"),
                   ("Keyed spacer + fixture scan linked to recipe", "Исправление — прокладка с ключом")],
        "example": "Swapping spacers moved the failures. Swapping testers didn't. That was the proof.",
        "example_cue": "Замена прокладок переносила",
        "script": "Лакшми задержала все камеры с последнего проверенного первого изделия. Команда назвала "
                  "четырёх подозреваемых. Толщина прокладки, несовпадение рецепта, посадка объектива и "
                  "дрейф тестера. Они измерили прокладки, сравнили логи, провели перекрёстный тест. Замена "
                  "прокладок переносила отказы. Замена тестеров — нет. Доказательство есть. Исправление — "
                  "прокладка с ключом и скан оснастки по рецепту. Какие доказательства нужны вам?",
    },
    {
        "key": "p14", "num": 14, "title": "Two More Cases: SMT & Label",
        "points": [("Board line: wrong component placed", "На линии плат"),
                   ("Fix: feeder interlock against the BOM", "Исправление — блокировка питателя"),
                   ("Packing: carton label ≠ device", "На упаковке"),
                   ("Fix: box can't close until all match", "Там коробку не давали")],
        "example": "Both fixes were challenge-tested before closure.",
        "example_cue": "Оба исправления",
        "script": "Два коротких случая о том же. На линии плат поставили не тот компонент. Команда сравнила "
                  "спецификацию, настройку питателей, штрихкод катушки и снимки AOI. Исправление — "
                  "блокировка питателя по спецификации. На упаковке этикетка коробки не совпала с "
                  "устройством. Там коробку не давали закрыть, пока серийный номер, SKU и этикетка не "
                  "совпадут. Оба исправления проверили на сбой. Докажете ли вы, что найдено каждое "
                  "подозрительное изделие?",
    },
    {
        "key": "p15", "num": 15, "title": "90-Day Deployment",
        "points": [("Days 1–30: triggers, roles, forms, pilots", "В первые тридцать дней"),
                   ("Days 31–60: train, investigate", "В следующие тридцать"),
                   ("Days 61–90: audit, update FMEA, expand", "В последние тридцать"),
                   ("Closure: reconciled, verified, tested", "Прежде чем закрыть проблему")],
        "example": "Make RCA a routine, not a one-time workshop.",
        "example_cue": "Сделайте RCA рутиной",
        "script": "Сделайте RCA рутиной, не разовым семинаром. В первые тридцать дней задайте триггеры, "
                  "роли, формы и пилотные зоны. В следующие тридцать обучите команды и проведите реальные "
                  "расследования. В последние тридцать проверьте результаты, обновите FMEA и планы "
                  "управления, расширяйте. Прежде чем закрыть проблему, проверьте. Локализация сверена? "
                  "Причины подтверждены, действия проверены? Докажите причину, затем предотвратите её.",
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
        "q_script": "Быстрая проверка. В рыбьей кости команды шесть причин. Что она доказывает? Подумайте "
                    "пару секунд.",
        "a_script": "Пока ничего. Рыбья кость — это список гипотез. Каждую нужно проверить, прежде чем "
                    "назвать причиной.",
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
        "q_script": "Ещё один, и это ситуация. Найден дефект «не та плата». Новую блокировку заказали, но не "
                    "установили. Можно ли выпустить задержанный запас? Подумайте.",
        "a_script": "Нет. Только после отбора и решения уполномоченного лица. Заказ исправления не защищает "
                    "клиента.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
