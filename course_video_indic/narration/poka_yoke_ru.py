"""poka_yoke in Russian, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Russian neural female voice (ru-RU-SvetlanaNeural).

  bash tools/build_hindi.sh poka_yoke_ru --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "pk_ru"
NAME = "poka_yoke_ru"
LANG = "ru"
VOICE = "ru-RU-SvetlanaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Russian script for the voice. Longest first.
SPOKEN = {
    "Shigeo Shingo": "Сигео Синго",
    "Poka Yokes": "пока-ёкэ",
    "Poka Yoke": "пока-ёкэ",
    "Pareto": "Парето",
    "QRQC": "кью-ар-кью-си",
    "FMEA": "эф-эм-и-эй",
    "NVR": "эн-ви-ар",
    "MES": "эм-и-эс",
    "SOP": "эс-о-пи",
    "PPM": "пи-пи-эм",
    "SMT": "эс-эм-ти",
    "BOM": "би-о-эм",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Восемнадцать видеорегистраторов ушли к клиенту без винта. Оператор была опытной и "
    "внимательной. Но она просто человек. Знакомо? В этом уроке вы изучите пока-ёкэ, защиту "
    "от ошибок. Вы увидите, как построить процесс, где неверное действие невозможно или сразу "
    "заметно. Наш пример — Дивья, инженер-технолог линии сборки NVR. Она делает качество "
    "независимым от памяти."
)
OUTRO_SCRIPT = (
    "Итак, три главных вывода. Ошибки предсказуемы — исключайте их конструкцией. "
    "Предотвращение лучше обнаружения, а обнаружение лучше предупреждения. И проверяйте "
    "каждое устройство бракованными образцами, чтобы знать, что оно ещё работает. Задание на "
    "неделю: найдите на своей линии проверку, которая держится на памяти, и набросайте для "
    "неё пока-ёкэ. Отличная работа, урок пройден. Дальше — QRQC, быстрое реагирование на "
    "проблемы качества."
)

# Each page: title, 2-5 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Poka Yoke Is",
        "points": [("Japanese for mistake-proofing", "Пока-ёкэ по-японски"),
                   ("Don't rely on memory", "Не надейтесь, что человек"),
                   ("Wrong action impossible, or seen instantly", "Постройте процесс так")],
        "example": "Divya replaced a 'check orientation' sticker with a keyed connector. A sticker warns. A "
                   "key prevents.",
        "example_cue": "На линии Дивьи висела наклейка",
        "script": "Главная идея. Пока-ёкэ по-японски значит «защита от ошибок». Не надейтесь, что человек "
                  "вспомнит, как надо. Постройте процесс так, чтобы неверное действие было невозможно или "
                  "сразу заметно. На линии Дивьи висела наклейка: проверь ориентацию разъёма. Она заменила "
                  "её разъёмом с ключом, который входит только одной стороной. Наклейка предупреждает. Ключ "
                  "не даёт ошибиться. Откуда же пришла эта идея?",
    },
    {
        "key": "p02", "num": 2, "title": "Error vs Defect",
        "points": [("From the Toyota Production System", "Пока-ёкэ родилась"),
                   ("Error: the wrong action", "Ошибка — это неверное действие"),
                   ("Defect: the bad product that follows", "Дефект — это плохое изделие"),
                   ("Stop the error before it's a defect", "Ошибку надо остановить")],
        "example": "End-of-line inspection finds problems after the labor and parts are spent.",
        "example_cue": "Контроль в конце линии находит",
        "script": "Пока-ёкэ родилась в производственной системе Тойоты, благодаря инженеру Сигео Синго. Его "
                  "главная мысль проста. Ошибка и дефект — разные вещи. Ошибка — это неверное действие, "
                  "например перевёрнутый разъём. Дефект — это плохое изделие, которое получается потом. "
                  "Ошибку надо остановить, пока она не стала дефектом. Контроль в конце линии находит "
                  "проблемы, когда труд и детали уже потрачены. Зачем ждать так долго?",
    },
    {
        "key": "p03", "num": 3, "title": "The Control Hierarchy",
        "points": [("1 Eliminate: asymmetric locating pins", "Лучше всего — исключить"),
                   ("2 Prevent: barcode interlock", "Дальше — предотвратить"),
                   ("3 Detect and stop: missing-screw sensor", "Затем — обнаружить и остановить"),
                   ("4 Warn: an alarm", "Ещё слабее"),
                   ("5 Inspect later — weakest", "Самое слабое — проверить потом")],
        "example": "Choose controls by how reliably they stop errors — not by how easy they are to install.",
        "example_cue": "Выбирайте меры по тому, насколько надёжно",
        "script": "Не все меры одинаковы. Вот порядок по силе. Лучше всего — исключить саму возможность "
                  "ошибки несимметричными базовыми штифтами. Дальше — предотвратить неверное действие, как "
                  "блокировка по штрихкоду. Затем — обнаружить и остановить, как датчик, который видит "
                  "пропущенный винт. Ещё слабее — предупреждающий сигнал. Самое слабое — проверить потом. "
                  "Выбирайте меры по тому, насколько надёжно они останавливают ошибки, а не по простоте "
                  "установки. Какого уровня ваши проверки сегодня?",
    },
    {
        "key": "p04", "num": 4, "title": "Engineering Rules",
        "points": [("A positive pass signal, not 'no alarm'", "Первое: ищите"),
                   ("Fail safe on power or sensor loss", "Второе: мера должна быть безопасной при отказе"),
                   ("Bypass: rare, logged, time-limited", "Третье: обход допускайте"),
                   ("Test it with wrong conditions", "Четвёртое: не говорите")],
        "example": "Divya pulled the sensor cable during a trial. The fixture stayed locked.",
        "example_cue": "На испытании Дивья выдернула кабель датчика",
        "script": "Соблюдайте четыре инженерных правила. Первое: ищите явный сигнал годности, а не просто "
                  "отсутствие тревоги. Второе: мера должна быть безопасной при отказе. Пропал датчик или "
                  "питание — всё останавливается. Третье: обход допускайте редко, с записью и ограничением "
                  "по времени. Четвёртое: не говорите, что всё работает, пока не проверили в ошибочных "
                  "условиях. На испытании Дивья выдернула кабель датчика. Приспособление осталось "
                  "заблокированным. Какие же бывают пока-ёкэ?",
    },
    {
        "key": "p05", "num": 5, "title": "Three Methods",
        "points": [("Contact: shape, size, position", "Контактный метод"),
                   ("Fixed value: the right count", "Метод фиксированного значения"),
                   ("Motion step: the right sequence", "Метод последовательности движений")],
        "example": "Orientation problem → contact. Missing part → fixed value. Scan, program, test, label in "
                   "order → motion step.",
        "example_cue": "Проблема с ориентацией",
        "script": "Есть три классических метода. Контактный метод отличает верное от неверного по форме, "
                  "размеру или положению. Пример — несимметричное гнездо. Метод фиксированного значения "
                  "проверяет количество, как счётчик, которому нужны все шесть винтов. Метод "
                  "последовательности движений проверяет порядок. Сканирование, прошивка, тест, маркировка "
                  "— строго по порядку. Каждый может предотвращать или обнаруживать. Проблема с "
                  "ориентацией? Контактный метод. Нет детали? Фиксированное значение.",
    },
    {
        "key": "p06", "num": 6, "title": "Human Error Is Predictable",
        "points": [("Human errors are predictable", "Человеческие ошибки предсказуемы"),
                   ("Skip, wrong part, reversed, out of order", "Люди пропускают операции"),
                   ("Ask what made it possible, not who", "Поэтому спрашивайте, что сделало")],
        "example": "Wrong firmware → similar recipe names → model chosen by hand → MES scan not linked to "
                   "the programmer.",
        "example_cue": "Дивья выяснила, что неверная прошивка",
        "script": "Человеческие ошибки предсказуемы, поэтому считайте их системными рисками. Люди "
                  "пропускают операции, берут не ту деталь, переворачивают, путают порядок. Вводят не ту "
                  "настройку или путают этикетки. Поэтому спрашивайте, что сделало ошибку возможной, а не "
                  "кто её допустил. Дивья выяснила, что неверная прошивка шла из-за рецептов с похожими "
                  "названиями. Модель выбирали вручную. Скан в MES не был связан с программатором. Уже "
                  "видите решение?",
    },
    {
        "key": "p07", "num": 7, "title": "An 8-Step Design Method",
        "points": [("Define, observe, measure, find the cause", "Определите дефект"),
                   ("Choose the simplest robust idea", "Выберите самую простую"),
                   ("Prototype and challenge with bad parts", "Сделайте прототип"),
                   ("Update the SOP, train, monitor", "Затем обновите SOP")],
        "example": "Agree success before installing: wrong parts rejected, good parts pass, pace still "
                   "holds.",
        "example_cue": "Прежде чем что-то устанавливать",
        "script": "Соберите кросс-функциональную команду и работайте в восемь шагов. Определите дефект. "
                  "Посмотрите реальную операцию и найдите, где возникает ошибка. Измерьте исходный уровень "
                  "и найдите причину. Выберите самую простую надёжную идею. Сделайте прототип и проверьте "
                  "на годных и бракованных деталях. Затем обновите SOP, обучите людей и продолжайте "
                  "мониторинг. Прежде чем что-то устанавливать, договоритесь, что считать успехом. Брак "
                  "отсеян, годное проходит, темп сохранён.",
    },
    {
        "key": "p08", "num": 8, "title": "Assembly Applications",
        "points": [("Torque signal linked to the work order", "Она связала сигнал момента"),
                   ("Fixture releases only when every screw is good", "Приспособление открывается, только"),
                   ("Keyed connectors, gasket sensor", "Ещё она поставила разъёмы")],
        "example": "Missing screws: 18 in 10,000 → 1 in 10,000, about 94% fewer.",
        "example_cue": "Пропуски винтов сократились",
        "script": "Теперь пойдём на сборочную линию Дивьи. Главной проблемой были пропущенные винты. Она "
                  "связала сигнал момента затяжки электроотвёртки с заказ-нарядом. Приспособление "
                  "открывается, только когда каждый винт затянут правильно. Магнитный лоток этого доказать "
                  "не мог. Пропуски винтов сократились с восемнадцати на десять тысяч до одного. Это "
                  "примерно на девяносто четыре процента меньше. Ещё она поставила разъёмы с ключом и "
                  "датчик прокладки перед закрытием корпуса. А что с платами внутри?",
    },
    {
        "key": "p09", "num": 9, "title": "SMT and Test Applications",
        "points": [("Every feeder reel scanned against the BOM", "Поэтому сканируйте каждую катушку"),
                   ("Program version checked before start", "Проверяйте версию программы"),
                   ("Serial bound to model, firmware, pass record", "На тесте привязывайте каждый"),
                   ("Network drop must never 'pass'", "И следите, чтобы обрыв сети")],
        "example": "Divya's tester can't print a label without a pass record for that serial.",
        "example_cue": "Тестер Дивьи не печатает",
        "script": "На линии монтажа плат неверные настройки быстро дают тысячи дефектов. Поэтому сканируйте "
                  "каждую катушку питателя по спецификации. Проверяйте версию программы до пуска машины. На "
                  "тесте привязывайте каждый серийный номер к модели, прошивке и записи о прохождении. "
                  "Тестер Дивьи не печатает этикетку без этой записи. И следите, чтобы обрыв сети никогда "
                  "не давал ложного прохождения. Вы так проверяли свою систему?",
    },
    {
        "key": "p10", "num": 10, "title": "Packing and Dispatch",
        "points": [("Serial scan + carton label match", "Поэтому сканируйте серийный номер"),
                   ("Accessories counted before closing", "считайте аксессуары"),
                   ("Weight checks have blind spots", "Контроль веса помогает"),
                   ("Barcodes can be defeated", "штрихкод сам по себе не")],
        "example": "A wrong adapter weighed the same as the right one — a shaped kit tray caught it.",
        "example_cue": "Дивья нашла неверный адаптер",
        "script": "Идеальное изделие ещё может стать рекламацией на участке упаковки. Поэтому сканируйте "
                  "серийный номер, сверяйте этикетку коробки и считайте аксессуары до её закрытия. Контроль "
                  "веса помогает, но у него есть слепые зоны. Дивья нашла неверный адаптер, который весил "
                  "столько же, сколько верный. Зато его поймал фигурный лоток комплекта. И помните, "
                  "штрихкод сам по себе не защищает от ошибок. Дубли этикеток и ручной обход могут его "
                  "обмануть. Значит, каждое решение должно быть дорогим?",
    },
    {
        "key": "p11", "num": 11, "title": "Low-Cost & Safe",
        "points": [("Simple: pins, guides, switches, trays", "Штифты, направляющие, концевые выключатели"),
                   ("Never create a pinch point", "Устройство никогда не должно"),
                   ("Quality sensors aren't safety systems", "обычный датчик качества"),
                   ("Plan cleaning and calibration", "Планируйте и его очистку")],
        "example": "Divya's best device cost ₹1,200: two pins that stop the rear panel going on upside down.",
        "example_cue": "Лучшее устройство Дивьи стоило",
        "script": "Вовсе нет. Многие лучшие пока-ёкэ простые. Штифты, направляющие, концевые выключатели, "
                  "лотки для счёта, проходные и непроходные калибры. Лучшее устройство Дивьи стоило тысячу "
                  "двести рупий. Два штифта, которые не дают поставить заднюю панель вверх ногами. Но "
                  "безопасность прежде всего. Устройство никогда не должно создавать зону защемления. И "
                  "обычный датчик качества — это не система безопасности. Планируйте и его очистку, и "
                  "калибровку. Как же закрепить результат?",
    },
    {
        "key": "p12", "num": 12, "title": "FMEA, Control Plan & Audits",
        "points": [("FMEA: link to the failure mode", "В FMEA"),
                   ("Control plan: method and reaction", "В плане управления"),
                   ("Standard work: pass signal, who resets", "В стандартизированной работе"),
                   ("Audit with a known bad sample", "Подайте заведомо бракованный образец")],
        "example": "Divya feeds every device a known bad sample, every shift.",
        "example_cue": "Дивья делает это каждую смену",
        "script": "Встройте каждое устройство в систему качества. В FMEA свяжите его с видом отказа, "
                  "который оно контролирует. В плане управления запишите метод и действия при срабатывании. "
                  "В стандартизированной работе покажите, как выглядит годный результат и кто может "
                  "сбросить устройство. Затем проводите аудит. Не просто проверяйте, что устройство есть. "
                  "Подайте заведомо бракованный образец и убедитесь, что оно его отбраковывает. Дивья "
                  "делает это каждую смену. Как измерить выгоду?",
    },
    {
        "key": "p13", "num": 13, "title": "KPIs & Savings",
        "points": [("Defect PPM and escapes down", "PPM дефектов"),
                   ("First pass yield up", "Выход годных с первого раза должен расти"),
                   ("Watch false rejects", "И следите за ложной отбраковкой")],
        "example": "60,000 units/month, defects cut from 0.8% to 0.2% ≈ ₹65,000 saved a month, minus running "
                   "cost.",
        "example_cue": "Линия Дивьи выпускает",
        "script": "Измеряйте результат и состояние самого устройства. PPM дефектов и пропуск брака к "
                  "клиенту должны падать. Выход годных с первого раза должен расти. И следите за ложной "
                  "отбраковкой. Датчик, который всё время бракует годные изделия, подталкивает людей к "
                  "обходу. Линия Дивьи выпускает шестьдесят тысяч изделий в месяц. Снижение брака почти с "
                  "одного процента вчетверо экономит около шестидесяти пяти тысяч рупий в месяц. Затем "
                  "вычтите расходы на эксплуатацию.",
    },
    {
        "key": "p14", "num": 14, "title": "90-Day Roadmap",
        "points": [("Weeks 1–2: top failure modes + baseline", "В первые две недели"),
                   ("Weeks 3–4: design options, agree logic", "В следующие две недели"),
                   ("Month 2: pilot one station", "Во второй месяц"),
                   ("Month 3: document, train, copy", "В последний месяц")],
        "example": "Test every wrong condition you know during the pilot.",
        "example_cue": "проверьте все известные вам варианты ошибок",
        "script": "Вот простой план на девяносто дней. В первые две недели выберите главные виды отказов по "
                  "Парето и FMEA и задайте исходный уровень. В следующие две недели разработайте варианты и "
                  "согласуйте логику. Во второй месяц запустите пилот на одном посту и проверьте все "
                  "известные вам варианты ошибок. В последний месяц обновите документы, обучите людей и "
                  "перенесите решение на другие линии. Кто отвечает за каждую часть?",
    },
    {
        "key": "p15", "num": 15, "title": "Release Checklist",
        "points": [("Failure mode clear, with a baseline", "Вид отказа понятен"),
                   ("Safety and ergonomics reviewed", "Безопасность и эргономику"),
                   ("Bad samples tested on every model", "Испытали с бракованными"),
                   ("Power loss, offline, bypass handled", "Справляется ли с потерей питания")],
        "example": "Production owns the station. Engineering designs it. Quality challenge-tests it.",
        "example_cue": "За пост отвечает производство",
        "script": "За пост отвечает производство. Инженеры его проектируют, а служба качества испытывает. "
                  "Перед запуском любого устройства пройдите финальный чек-лист. Вид отказа понятен, "
                  "исходный уровень есть? Безопасность и эргономику проверили? Испытали с бракованными "
                  "образцами на каждой модели? Справляется ли с потерей питания, офлайн-режимом и обходом? "
                  "Лучшая пока-ёкэ делает верное действие естественным, а неверное — невозможным.",
    },
]

# The picture beside each page's boxes (same layouts and icons as English, Russian
# labels). Items appear with their box: `with` = box index or "example".
VISUALS = {
    "p01": {"type": "versus", "items": [
        {"label": "A sticker warns", "sub": "'Check orientation'", "icon": "sticker", "with": "example"},
        {"label": "A key prevents", "sub": "Fits only one way", "icon": "key", "with": "example"}]},
    "p02": {"type": "flow", "stop": {"after": 0, "label": "STOP HERE", "with": 3}, "items": [
        {"label": "Error", "sub": "The wrong action", "icon": "hand", "tone": "bad", "with": 1},
        {"label": "Defect", "sub": "The bad product", "icon": "cross", "tone": "bad", "with": 2},
        {"label": "Found at end of line", "sub": "Labor and parts already spent", "icon": "search", "tone": "bad", "with": "example"}]},
    "p03": {"type": "ladder", "items": [
        {"label": "Eliminate", "icon": "pin"}, {"label": "Prevent", "icon": "barcode"},
        {"label": "Detect and stop", "icon": "sensor"}, {"label": "Warn", "icon": "warning"},
        {"label": "Inspect later", "icon": "search"}]},
    "p04": {"type": "icons", "items": [
        {"label": "Positive pass", "icon": "check"}, {"label": "Fail safe", "icon": "power"},
        {"label": "Bypass logged", "icon": "lock"}, {"label": "Test wrong cases", "icon": "test"}]},
    "p05": {"type": "icons", "items": [
        {"label": "Contact", "sub": "Shape, size, position", "icon": "shape"},
        {"label": "Fixed value", "sub": "The right count", "icon": "count"},
        {"label": "Motion step", "sub": "The right order", "icon": "sequence"}]},
    "p06": {"type": "flow", "items": [
        {"label": "Similar recipe names", "icon": "sticker", "tone": "bad", "with": 2},
        {"label": "Model chosen by hand", "icon": "hand", "tone": "bad", "with": 2},
        {"label": "Wrong firmware", "icon": "chip", "tone": "bad", "with": 2},
        {"label": "Fix: link the MES scan", "sub": "to the programmer", "icon": "barcode", "tone": "good", "with": "example"}]},
    "p07": {"type": "steps", "items": [
        {"label": "Define", "with": 0}, {"label": "Observe", "with": 0},
        {"label": "Measure", "with": 0}, {"label": "Find the cause", "with": 0},
        {"label": "Choose an idea", "with": 1}, {"label": "Prototype", "with": 2},
        {"label": "Challenge it", "with": 2}, {"label": "Standardize", "with": 3}]},
    "p08": {"type": "assembly", "label": "Divya's NVR line: the fixture counts every screw",
            "then": {"type": "compare", "before": {"label": "Before", "value": 18}, "after": {"label": "After", "value": 1},
                     "unit": "missing screws per 10,000 units", "note": "about 94% fewer"}},
    "p09": {"type": "flow", "stop": {"after": 2, "label": "NO PASS, NO LABEL", "with": "example"}, "items": [
        {"label": "Reel scanned vs BOM", "icon": "barcode", "with": 0},
        {"label": "Program version checked", "icon": "chip", "with": 1},
        {"label": "Pass record per serial", "icon": "test", "with": 2},
        {"label": "Label prints", "icon": "label", "tone": "good", "with": "example"}]},
    "p10": {"type": "versus", "items": [
        {"label": "Weight check", "sub": "Wrong adapter, same weight", "icon": "scale", "with": "example"},
        {"label": "Shaped kit tray", "sub": "Wrong adapter can't fit", "icon": "tray", "with": "example"}]},
    "p11": {"type": "stat", "value": 1200, "prefix": "₹", "icon": "pin", "label": "Two locating pins",
            "unit": "No more rear panels fitted upside down"},
    "p12": {"type": "flow", "items": [
        {"label": "FMEA", "sub": "The failure mode", "icon": "clipboard"},
        {"label": "Control plan", "sub": "Method and reaction", "icon": "shield"},
        {"label": "Standard work", "sub": "Pass signal, who resets", "icon": "person"},
        {"label": "Audit", "sub": "A known bad sample", "icon": "test", "tone": "good"}]},
    "p13": {"type": "compare", "before": {"label": "Before", "value": 0.8}, "after": {"label": "After", "value": 0.2},
            "suffix": "%", "decimals": 1, "unit": "defect rate, 60,000 units a month", "note": "≈ ₹65,000 saved a month"},
    "p14": {"type": "timeline", "items": [
        {"label": "Failure modes + baseline", "sub": "W1–2", "span": 2, "icon": "search"},
        {"label": "Design options, agree logic", "sub": "W3–4", "span": 2, "icon": "gear"},
        {"label": "Pilot one station", "sub": "Month 2", "span": 4, "icon": "test"},
        {"label": "Document, train, copy", "sub": "Month 3", "span": 4, "icon": "clipboard"}]},
    "p15": {"type": "icons", "items": [
        {"label": "Production", "sub": "Owns the station", "icon": "person", "with": "example"},
        {"label": "Engineering", "sub": "Designs it", "icon": "gear", "with": "example"},
        {"label": "Quality", "sub": "Challenge-tests it", "icon": "shield", "with": "example"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "A fixture won't release until it counts all six screws. Which Poka Yoke method is this?",
        "options": ["Contact method", "Fixed-value method", "Motion-step method"],
        "correct": 1,
        "explanation": "It confirms the correct count, so it's the fixed-value method. Contact checks shape or "
                       "position; motion-step checks sequence.",
        "q_script": "Быстрая проверка. Приспособление не открывается, пока не насчитает все шесть винтов. "
                    "Какой это метод пока-ёкэ? Подумайте пару секунд.",
        "a_script": "Метод фиксированного значения: он подтверждает количество. Контактный метод проверяет "
                    "форму, метод последовательности движений — порядок.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "A new gasket sensor rejects so many good units that operators start bypassing it. What "
                    "should the team do FIRST?",
        "options": ["Remove the sensor", "Discipline the operators",
                    "Control the bypass and fix the false rejects with verified samples",
                    "Add a reminder sign"],
        "correct": 2,
        "explanation": "False rejects invite bypass. Lock down the bypass, then improve positioning, lighting or "
                       "thresholds using known good and bad samples, and track the false-reject rate.",
        "q_script": "Ещё один вопрос, на этот раз ситуация. Новый датчик прокладки бракует столько годных "
                    "изделий, что операторы начинают его обходить. Что команде сделать в первую очередь? "
                    "Подумайте.",
        "a_script": "Сначала возьмите обход под контроль, потом устраните ложную отбраковку. Настройте датчик "
                    "точнее по заведомо годным и бракованным образцам. Ложная отбраковка подталкивает людей "
                    "обходить устройство.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
