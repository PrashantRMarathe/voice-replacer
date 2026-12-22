"""zero_defects in Russian, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Russian neural female voice (ru-RU-SvetlanaNeural).

  bash tools/build_hindi.sh zero_defects_ru --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "zd_ru"
NAME = "zero_defects_ru"
LANG = "ru"
VOICE = "ru-RU-SvetlanaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Russian script for the voice. Longest first.
SPOKEN = {
    "Zero Defects": "ноль дефектов",
    "Poka Yoke": "пока-ёкэ",
    "Crosby": "Кросби",
    "Jidoka": "дзидока",
    "Andon": "андон",
    "PFMEA": "пи-эф-эм-и-эй",
    "DPMO": "ди-пи-эм-о",
    "Cpk": "си-пи-кей",
    "PPM": "пи-пи-эм",
    "FPY": "эф-пи-уай",
    "SOP": "эс-о-пи",
    "SKU": "эс-кей-ю",
    "Cp": "си-пи",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Один плохо посаженный разъём. Он прошёл все визуальные проверки. А потом четыреста "
    "телефонов вернулись на доработку. Знакомо? Тема урока — ноль дефектов. Вы увидите, как "
    "честно измерять качество и как сделать такие ошибки невозможными. Наш пример — Прия, "
    "инженер линии сборки мобильных телефонов. Именно это она и делает."
)
OUTRO_SCRIPT = (
    "Итак, запомните три вещи. Предотвращайте дефекты, а не только ловите их контролем. "
    "Измеряйте честно, с чёткими определениями. А при сбое исправляйте систему, а не "
    "человека. Задание на эту неделю. Выберите один дефект, который всё время возвращается на "
    "вашей линии, и подумайте, как сделать его невозможным. Отличная работа: вы прошли этот "
    "урок и весь курс, от А до Я. Теперь сделайте одно улучшение на своей линии."
)

# Each page: title, 2-5 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "Meaning & Philosophy",
        "points": [("Every defect is preventable", "каждый дефект считается предотвратимым"),
                   ("Right the first time", "Цель — сделать"),
                   ("Design and control the process", "Хорошо проектируя"),
                   ("A discipline, not a promise", "Это дисциплина")],
        "example": "Priya's line: a station now confirms the connector is seated before electrical test.",
        "example_cue": "На линии Прии",
        "script": "Вот главная идея. Ноль дефектов — это подход, где каждый дефект считается "
                  "предотвратимым, а не обычной издержкой бизнеса. Цель — сделать каждое изделие правильно "
                  "с первого раза. Как? Хорошо проектируя процесс и управляя им. Это дисциплина, а не "
                  "обещание, что ничего никогда не сломается. На линии Прии станция теперь подтверждает "
                  "посадку разъёма до электрического теста. Откуда же взялась эта идея?",
    },
    {
        "key": "p02", "num": 2, "title": "History & Business Value",
        "points": [("Crosby, 1960s: quality = meeting requirements", "Филип Кросби прославил"),
                   ("Lean adds built-in quality & mistake-proofing", "Современный Лин добавляет"),
                   ("Fix the system, not the person", "вы исправляете систему"),
                   ("Leaders remove barriers; operators stop & react", "Руководители убирают препятствия")],
        "example": "To win leaders' support, you need to show the money.",
        "example_cue": "Но для этой поддержки",
        "script": "Филип Кросби прославил принцип нулевых дефектов в шестидесятых. Определение простое. "
                  "Качество — это соответствие чётко заданным требованиям. Современный Лин добавляет "
                  "встроенное качество, стандартную работу и защиту от ошибок. Главный сдвиг такой. При "
                  "дефекте вы исправляете систему, а не вините человека. Руководители убирают препятствия, "
                  "а операторам доверяют остановиться и отреагировать. Но для этой поддержки нужно показать "
                  "деньги.",
    },
    {
        "key": "p03", "num": 3, "title": "Cost of Poor Quality",
        "points": [("Internal failure: scrap, rework, retest", "Внутренние сбои включают"),
                   ("External failure: warranty, returns", "Внешние сбои включают"),
                   ("Hidden: delays, handling, lost capacity", "Дальше идут скрытые затраты"),
                   ("Prevention costs far less", "Профилактика намного дешевле")],
        "example": "Priya's line: 400 reworked phones = ₹32,000 of direct rework — before a single late "
                   "shipment.",
        "example_cue": "В прошлом месяце линия Прии",
        "script": "Плохое качество стоит дороже, чем кажется. Внутренние сбои включают брак, доработку и "
                  "повторный тест. Внешние сбои включают гарантийные претензии и возвраты. Дальше идут "
                  "скрытые затраты: задержки, лишние перемещения и упущенная мощность. В прошлом месяце "
                  "линия Прии переделала четыреста телефонов. Это тридцать две тысячи рупий прямых затрат, "
                  "ещё до первой поздней отгрузки. Профилактика намного дешевле. Как измерить, где теряется "
                  "качество?",
    },
    {
        "key": "p04", "num": 4, "title": "FTR, FPY & RTY",
        "points": [("First Time Right: no correction at all", "Правильно с первого раза — это"),
                   ("First Pass Yield: pass a step first time", "Выход с первого прохода —"),
                   ("Rolled Throughput Yield: multiply every step", "Сквозной выход перемножает")],
        "example": "Three stages at 98% each give only about 94% together.",
        "example_cue": "Три этапа по девяносто восемь",
        "script": "Начните с трёх показателей выхода годных. Правильно с первого раза — это соответствие "
                  "требованиям вообще без исправлений. Выход с первого прохода — доля изделий, прошедших "
                  "этап с первого раза. Сквозной выход перемножает выходы всех этапов. Вот ловушка. Три "
                  "этапа по девяносто восемь процентов звучат отлично. Но вместе дают лишь около девяноста "
                  "четырёх процентов. Какой этап на вашей линии незаметно тянет итог вниз?",
    },
    {
        "key": "p05", "num": 5, "title": "PPM, DPMO & Targets",
        "points": [("PPM: defective units per million", "PPM считает"),
                   ("DPMO: defects per million opportunities", "DPMO считает"),
                   ("Report sample size and scope", "Всегда указывайте размер выборки"),
                   ("Never compare PPM with DPMO", "И никогда не сравнивайте")],
        "example": "Priya found 25 bad phones in 50,000 = 500 PPM.",
        "example_cue": "Прия нашла двадцать пять",
        "script": "Уровню дефектов нужен точный знаменатель. PPM считает дефектные изделия на миллион. DPMO "
                  "считает дефекты на миллион возможностей. Поэтому сначала определите возможности на "
                  "каждом изделии. Прия нашла двадцать пять плохих телефонов из пятидесяти тысяч. Это "
                  "пятьсот PPM. Всегда указывайте размер выборки и охват. И никогда не сравнивайте PPM с "
                  "DPMO. А как вообще не допустить появления дефектов?",
    },
    {
        "key": "p06", "num": 6, "title": "Quality at Source",
        "points": [("Every operation owns its output", "каждая операция отвечает"),
                   ("Next station = your customer", "Считайте следующую станцию"),
                   ("Check inputs and setup, follow the SOP", "Сначала проверьте входящее"),
                   ("Wrong? Stop, segregate, escalate", "Если что-то не так")],
        "example": "Set-top box line: operators check the thermal pad and screw torque before a unit moves "
                   "on.",
        "example_cue": "На соседней линии приставок",
        "script": "Качество в источнике: каждая операция отвечает за свой результат. Считайте следующую "
                  "станцию своим клиентом. Сначала проверьте входящее и наладку, затем работайте по текущей "
                  "SOP. Если что-то не так, остановите, отделите и эскалируйте. Не передавайте дальше. На "
                  "соседней линии приставок операторы проверяют термопрокладку и момент затяжки винтов до "
                  "передачи изделия. Поздний контроль не спасёт нестабильный процесс. А если люди всё же "
                  "ошибаются?",
    },
    {
        "key": "p07", "num": 7, "title": "Poka Yoke",
        "points": [("Poka Yoke = mistake-proofing", "Это защита от ошибок"),
                   ("Make errors impossible, or catch them", "Формы, блокировки и датчики"),
                   ("Prevention beats a warning label", "Предотвращение лучше"),
                   ("Challenge with good & bad samples", "Проверяйте каждое устройство")],
        "example": "Priya's battery-connector fixture only fits one way; the phone can't move on until the "
                   "check is recorded.",
        "example_cue": "Прия добавила приспособление",
        "script": "Здесь помогает пока-ёкэ. Это защита от ошибок. Формы, блокировки и датчики либо делают "
                  "ошибку невозможной, либо сразу её ловят. Предотвращение лучше предупреждающей таблички: "
                  "предупреждения держатся на памяти. Прия добавила приспособление для разъёма батареи, "
                  "входящее только одной стороной. Телефон не пойдёт дальше, пока проверка не записана. "
                  "Проверяйте каждое устройство хорошими и плохими образцами каждую смену. А если что-то "
                  "всё же пошло не так?",
    },
    {
        "key": "p08", "num": 8, "title": "Jidoka, Andon & Response",
        "points": [("Jidoka: the process stops itself", "Дзидока значит"),
                   ("Andon makes the problem visible", "Сигнал андон"),
                   ("Clear stop criteria, a named owner", "Нужны чёткие критерии остановки"),
                   ("Restart only when the cause is controlled", "перезапуск — только когда")],
        "example": "An audio tester flags repeated channel imbalance: the line stops and suspect units are "
                   "held.",
        "example_cue": "Представьте аудиотестер",
        "script": "Дзидока значит, что процесс сам замечает отклонение и останавливается. Сигнал андон "
                  "делает проблему видимой, и нужные люди быстро реагируют. Нужны чёткие критерии остановки "
                  "и ответственный за каждый вызов андон. Представьте аудиотестер, который раз за разом "
                  "видит дисбаланс каналов. Линия встаёт, подозрительные изделия задерживают. "
                  "Приспособление проверяют, и перезапуск — только когда причина под контролем. Остановка — "
                  "не провал. Провал — скрывать проблему.",
    },
    {
        "key": "p09", "num": 9, "title": "Standard Work & Audits",
        "points": [("Standard work: best, safest method", "Стандартной работой"),
                   ("Verify the first unit after changeover", "проверяйте первое изделие"),
                   ("Layered audits confirm controls", "Затем многоуровневые аудиты"),
                   ("Audit controls, not paperwork", "Проверяйте контроль")],
        "example": "Firmware release needs the approved image, a recipe match and a checksum.",
        "example_cue": "На станции прошивки",
        "script": "Как удержать хорошие результаты? Стандартной работой. Это текущий лучший и самый "
                  "безопасный метод, включая проверки, настройки и прослеживаемость. Держите его на виду и "
                  "проверяйте первое изделие после каждой перенастройки. Затем многоуровневые аудиты "
                  "процесса подтверждают, что ключевые проверки работают. Проверяйте контроль, а не бумаги. "
                  "На станции прошивки выпуск требует утверждённого образа, совпадения рецепта и "
                  "контрольной суммы. Но насколько стабилен сам процесс?",
    },
    {
        "key": "p10", "num": 10, "title": "SPC & Process Capability",
        "points": [("SPC: normal variation vs real signals", "Оно отделяет обычную вариацию"),
                   ("Cp: spread vs specification", "Cp сравнивает"),
                   ("Cpk: also checks centering", "Cpk ещё проверяет"),
                   ("Only with a stable process & calibrated gauge", "Оба имеют смысл")],
        "example": "Screw torque on Priya's line: tight, centered variation gives Cpk ≈ 1.33. That's "
                   "capable.",
        "example_cue": "Возьмём момент затяжки",
        "script": "Это решает статистическое управление процессами. Оно отделяет обычную вариацию от "
                  "реальных сигналов, требующих действий. Cp сравнивает разброс процесса с допуском. Cpk "
                  "ещё проверяет, отцентрирован ли процесс. Оба имеют смысл, только если процесс стабилен, "
                  "а измеритель откалиброван. Возьмём момент затяжки винтов на линии Прии. При узкой, "
                  "центрированной вариации Cpk выходит около одной целой тридцати трёх сотых. Это способный "
                  "процесс. Но как увидеть риски заранее?",
    },
    {
        "key": "p11", "num": 11, "title": "PFMEA & Control Plans",
        "points": [("PFMEA: how each step can fail, and why", "Он выясняет, как может отказать"),
                   ("Control Plan turns it into real checks", "Затем план управления"),
                   ("Method · frequency · owner · reaction", "У каждой проверки — метод"),
                   ("Update both after real failures", "Обновляйте оба")],
        "example": "Missing insulation pad can cause a short → presence interlock + stop-and-hold rule.",
        "example_cue": "В аудиоустройстве",
        "script": "Нужен процессный эф-эм-и-эй. Он выясняет, как может отказать каждый этап, почему и что "
                  "это предотвращает или выявляет. Затем план управления делает из этого реальные проверки. "
                  "У каждой проверки — метод, частота, ответственный и реакция. В аудиоустройстве без "
                  "изолирующей прокладки возможно замыкание. Так эф-эм-и-эй ведёт к датчику наличия и "
                  "чёткому правилу: стоп и задержать. Обновляйте оба, когда реальный отказ чему-то учит.",
    },
    {
        "key": "p12", "num": 12, "title": "Root Cause Analysis",
        "points": [("Define the problem precisely", "начинается с точного определения"),
                   ("Contain suspect stock first", "Сначала изолируйте"),
                   ("Facts, five whys, controlled tests", "Затем факты"),
                   ("Why did it happen? Why wasn't it stopped?", "Решение должно ответить")],
        "example": "Priya's team traced their charging failures to loose connector seating.",
        "example_cue": "Команда Прии связала",
        "script": "И отказы научат, если копать как следует. Анализ коренных причин начинается с точного "
                  "определения проблемы. Сначала изолируйте подозрительные запасы. Затем факты, пять почему "
                  "и контролируемые испытания, без допущений. Решение должно ответить на два вопроса. "
                  "Почему возник дефект? И почему наши проверки его не остановили? Команда Прии связала "
                  "отказы зарядки с неплотной посадкой разъёма. Посмотрим, что было дальше.",
    },
    {
        "key": "p13", "num": 13, "title": "Case Study: Mobile Phone",
        "points": [("1,200 of 40,000 failed: 3%", "Тысяча двести из сорока"),
                   ("Data split by lot, fixture, station, shift", "Команда разбила данные"),
                   ("Keyed fixture + automatic seating check", "Тогда испытали"),
                   ("FMEA and SOP updated", "Обновили эф-эм-и-эй")],
        "example": "Failures fell to 0.5% — an 83% reduction.",
        "example_cue": "Отказы упали до половины",
        "script": "Вот случай Прии. Тысяча двести из сорока тысяч телефонов не прошли первый тест зарядки. "
                  "Это три процента отказов. Команда разбила данные по партии разъёмов, приспособлению, "
                  "станции и смене. Картина указала на приспособление. Тогда испытали приспособление с "
                  "ключом и автоматической проверкой посадки. Отказы упали до половины процента. Это "
                  "снижение на восемьдесят три процента. А что закрепило результат? Обновили эф-эм-и-эй и "
                  "SOP.",
    },
    {
        "key": "p14", "num": 14, "title": "Set-Top Box & Audio",
        "points": [("Same thinking, tailored controls", "Нужно лишь подобрать проверки"),
                   ("Set-top box: firmware matched to SKU", "Поэтому сверяйте прошивку"),
                   ("Audio: keyed connectors, golden units", "Тут помогают разъёмы с ключом"),
                   ("Packing: serial matched to carton", "На упаковке")],
        "example": "Set-top box: firmware, power, labels. Audio: polarity, sealing, channel balance.",
        "example_cue": "Дефекты приставок часто",
        "script": "То же мышление подходит любому семейству продуктов. Нужно лишь подобрать проверки. "
                  "Дефекты приставок часто связаны с прошивкой, питанием и этикетками. Поэтому сверяйте "
                  "прошивку с SKU и блокируйте неверную. Аудиоустройства подводят полярность динамиков, "
                  "герметичность и баланс каналов. Тут помогают разъёмы с ключом и проверка по эталону. На "
                  "упаковке система сверяет каждый серийный номер с коробкой. Что вы защитите первым на "
                  "своей линии?",
    },
    {
        "key": "p15", "num": 15, "title": "KPIs & 90-Day Roadmap",
        "points": [("Lagging: FPY, PPM, cost of poor quality", "Следите за итоговыми результатами"),
                   ("Leading: challenge tests, audit scores", "Следите и за опережающими"),
                   ("Days 1–30: baseline and contain", "За первые тридцать дней"),
                   ("Days 31–60: root causes, pilot Poka Yoke", "В следующие тридцать"),
                   ("Days 61–90: verify gains, deploy everywhere", "В последние тридцать")],
        "example": "Last 30 days: verify the gains and deploy them on every line.",
        "example_cue": "В последние тридцать",
        "script": "Наконец, включите это в ежедневное управление. Следите за итоговыми результатами: FPY, "
                  "PPM и стоимость плохого качества. Следите и за опережающими: тесты блокировок и оценки "
                  "аудитов. Вот простой план на девяносто дней. За первые тридцать дней зафиксируйте базу и "
                  "изолируйте. В следующие тридцать найдите коренные причины и испытайте пока-ёкэ. В "
                  "последние тридцать подтвердите результат и внедрите на всех линиях.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Every defect preventable", "icon": "shield", "with": 0},
        {"label": "Right the first time", "icon": "check", "tone": "good", "with": 1},
        {"label": "Design the process", "icon": "gear", "with": 2},
        {"label": "A discipline", "icon": "clipboard", "with": 3}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Connector seated?", "icon": "sensor", "with": "example"},
            {"label": "Then electrical test", "icon": "test", "tone": "good", "with": "example"}]}},
    "p02": {"type": "timeline", "items": [
        {"label": "Quality = meeting requirements", "sub": "Crosby, 1960s", "icon": "clipboard", "with": 0},
        {"label": "Built-in quality, mistake-proofing", "sub": "Modern Lean", "icon": "key", "with": 1},
        {"label": "Fix the system, not the person", "sub": "Today", "icon": "gear", "with": 2}]},
    "p03": {"type": "icons", "items": [
        {"label": "Internal", "sub": "Scrap, rework, retest", "icon": "trash", "tone": "bad", "with": 0},
        {"label": "External", "sub": "Warranty, returns", "icon": "box", "tone": "bad", "with": 1},
        {"label": "Hidden", "sub": "Delays, handling, capacity", "icon": "clock", "tone": "bad", "with": 2}],
        "then": {"type": "stat", "value": 32000, "prefix": "₹", "icon": "wrench", "label": "of direct rework",
                 "unit": "400 phones reworked in one month", "with": "example"}},
    "p04": {"type": "icons", "items": [
        {"label": "First Time Right", "sub": "No correction at all", "icon": "check", "with": 0},
        {"label": "First Pass Yield", "sub": "Pass a step first time", "icon": "test", "with": 1},
        {"label": "Rolled Throughput Yield", "sub": "Multiply every step", "icon": "sequence", "with": 2}],
        "then": {"type": "bars", "label": "", "note": "98% × 98% × 98% ≈ 94%", "suffix": "%", "with": "example", "items": [
            {"label": "Stage 1", "value": 98, "with": "example"},
            {"label": "Stage 2", "value": 98, "with": "example"},
            {"label": "Stage 3", "value": 98, "with": "example"},
            {"label": "Together", "value": 94, "tone": "bad", "with": "example"}]}},
    "p05": {"type": "versus", "items": [
        {"label": "PPM", "sub": "Defective units per million", "icon": "count", "with": 0},
        {"label": "DPMO", "sub": "Defects per million opportunities", "icon": "search", "with": 1}],
        "then": {"type": "stat", "value": 500, "suffix": " PPM", "icon": "count", "label": "25 bad phones in 50,000",
                 "unit": "Always report sample size and scope", "with": "example"}},
    "p06": {"type": "flow", "items": [
        {"label": "Own your output", "icon": "hand", "with": 0},
        {"label": "Next station = customer", "icon": "person", "with": 1},
        {"label": "Inputs, setup, SOP", "icon": "clipboard", "with": 2},
        {"label": "Stop, segregate, escalate", "icon": "warning", "tone": "bad", "with": 3}]},
    "p07": {"type": "ladder", "top": "STRONGEST", "bottom": "WEAKEST", "items": [
        {"label": "Make it impossible", "icon": "key", "with": 1},
        {"label": "Catch it instantly", "icon": "sensor", "with": 1},
        {"label": "Warning label", "icon": "warning", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Fixture fits one way", "icon": "shape", "with": "example"},
            {"label": "Check recorded", "icon": "clipboard", "with": "example"},
            {"label": "Only then the phone moves on", "icon": "check", "tone": "good", "with": "example"}]}},
    "p08": {"type": "flow", "items": [
        {"label": "Abnormality detected", "sub": "Jidoka", "icon": "sensor", "with": 0},
        {"label": "Andon: make it visible", "icon": "warning", "with": 1},
        {"label": "Stop, hold suspects", "icon": "lock", "tone": "bad", "with": "example"},
        {"label": "Restart when controlled", "icon": "check", "tone": "good", "with": 3}]},
    "p09": {"type": "doc", "items": [
        {"label": "Standard work · Firmware station", "icon": "label", "with": 0},
        {"label": "First unit verified after changeover", "icon": "check", "with": 1},
        {"label": "Approved image + recipe match", "icon": "chip", "with": "example"},
        {"label": "Checksum before release", "icon": "lock", "with": "example"},
        {"label": "Layered audit: controls, not paperwork", "icon": "search", "with": 3}]},
    "p10": {"type": "icons", "items": [
        {"label": "Noise vs real signal", "icon": "wave", "with": 0},
        {"label": "Cp: spread vs spec", "icon": "scale", "with": 1},
        {"label": "Cpk: centered too", "icon": "pin", "with": 2},
        {"label": "Stable process, calibrated gauge", "icon": "gear", "with": 3}],
        "then": {"type": "stat", "value": 1.33, "decimals": 2, "icon": "screw", "label": "Cpk on screw torque",
                 "unit": "Tight, centered variation: capable", "with": "example"}},
    "p11": {"type": "flow", "items": [
        {"label": "PFMEA: how it can fail", "icon": "search", "with": 0},
        {"label": "Control Plan: real checks", "icon": "clipboard", "with": 1},
        {"label": "Method · frequency · owner · reaction", "icon": "person", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Missing insulation pad", "sub": "Can cause a short", "icon": "warning", "tone": "bad", "with": "example"},
            {"label": "Presence interlock", "icon": "sensor", "with": "example"},
            {"label": "Stop-and-hold rule", "icon": "lock", "tone": "good", "with": "example"}]}},
    "p12": {"type": "flow", "items": [
        {"label": "Define precisely", "icon": "clipboard", "with": 0},
        {"label": "Contain suspect stock", "icon": "lock", "with": 1},
        {"label": "Facts, five whys, tests", "icon": "test", "with": 2},
        {"label": "Why made? Why not stopped?", "icon": "search", "tone": "good", "with": 3}]},
    "p13": {"type": "stat", "value": 3, "suffix": "%", "icon": "power", "label": "failed the first charging test",
            "unit": "1,200 of 40,000 phones", "with": 0,
            "then": {"type": "compare", "before": {"label": "Before", "value": 3}, "after": {"label": "After", "value": 0.5},
                     "decimals": 1, "suffix": "%", "unit": "phones failing the first charging test",
                     "note": "An 83% reduction", "with": "example"}},
    "p14": {"type": "icons", "items": [
        {"label": "Set-top box", "sub": "Firmware matched to SKU", "icon": "chip", "with": 1},
        {"label": "Audio", "sub": "Keyed connectors, golden units", "icon": "wave", "with": 2},
        {"label": "Packing", "sub": "Serial matched to carton", "icon": "barcode", "with": 3}]},
    "p15": {"type": "timeline", "items": [
        {"label": "Baseline and contain", "sub": "Days 1–30", "icon": "lock", "with": 2},
        {"label": "Root causes, pilot Poka Yoke", "sub": "31–60", "icon": "search", "with": 3},
        {"label": "Verify gains, deploy everywhere", "sub": "61–90", "icon": "chartUp", "with": 4}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "970 of 1,000 units pass the first test with no rework. What is the First Pass Yield?",
        "options": ["3%", "97%", "9.7 per unit"],
        "correct": 1,
        "explanation": "FPY = first-pass accepted ÷ total = 970 ÷ 1,000 = 97%. It counts only the units that "
                       "passed the first time, with no rework.",
        "q_script": "Быстрая проверка. Девятьсот семьдесят из тысячи изделий проходят первый тест без "
                    "доработки. Каков выход с первого прохода? Подумайте несколько секунд.",
        "a_script": "Девяносто семь процентов. Выход с первого прохода — это изделия, прошедшие с первого "
                    "раза, делённые на общее число.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "An audio line finds reversed speaker polarity on 30 units this shift. What should the "
                    "team do FIRST?",
        "options": ["Retrain the operator and carry on", "Stop, contain suspect units, then find the root cause",
                    "Add a warning label to the speaker", "Increase final inspection"],
        "correct": 1,
        "explanation": "Contain first: stop and hold suspect units back to the last good point. Then find the "
                       "root cause and prevent it, e.g. with a keyed polarity connector. Blame, labels and extra "
                       "inspection don't stop it recurring.",
        "q_script": "Ещё один, и это ситуация. Аудиолиния обнаружила обратную полярность динамиков на "
                    "тридцати изделиях за эту смену. Что команде сделать первым делом? Подумайте.",
        "a_script": "Сначала остановите и изолируйте подозрительные изделия. Затем найдите и устраните "
                    "коренную причину, например разъёмом полярности с ключом. Обвинения, таблички и лишний "
                    "контроль не остановят повтор.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
