"""cycle_time_study in Russian, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Russian neural female voice (ru-RU-SvetlanaNeural).

  bash tools/build_hindi.sh cycle_time_study_ru --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "ct_ru"
NAME = "cycle_time_study_ru"
LANG = "ru"
VOICE = "ru-RU-SvetlanaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Russian script for the voice. Longest first.
SPOKEN = {
    "Cycle Time Study": "сайкл тайм стади",
    "Design Thinking": "дизайн-мышление",
    "Gemba": "гемба",
    "TAKT": "такт",
    "ECRS": "и-си-ар-эс",
    "UPH": "ю-пи-эйч",
    "FPY": "эф-пи-уай",
    "SOP": "эс-о-пи",
    "ESD": "и-эс-ди",
    "A": "эй",
    "C": "си",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "В отчёте каждая станция была быстрее двадцати четырёх секунд. Но линия мониторов смену "
    "за сменой не выполняла часовой план. Чьи же цифры неверны? Знакомо? Тема урока — "
    "исследование времени цикла. Вы узнаете, как правильно хронометрировать станцию, найти "
    "настоящее узкое место и устранить его, не подгоняя людей. Наш пример — Имран, "
    "инженер-технолог на линии сборки мониторов."
)
OUTRO_SCRIPT = (
    "Итак, три вещи для запоминания. Сначала задайте границу, иначе цифры несравнимы. "
    "Смотрите на разброс, а не только на среднее. И исправляйте метод в узком месте, но "
    "никогда не пропуская проверки качества. Ваше задание на эту неделю. Засеките десять "
    "циклов на одной станции и сравните самый долгий с тактом. Отличная работа, урок пройден. "
    "Дальше вы изучите дизайн-мышление."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Cycle Time Is",
        "points": [("Time between completed units", "это время между"),
                   ("At a defined boundary", "на заданной вами границе"),
                   ("Under stated conditions", "в оговорённых вами условиях")],
        "example": "The report said station C took 21 seconds. Imran's stopwatch said 28.",
        "example_cue": "В отчёте станция",
        "script": "Начнём с чёткого определения. Время цикла — это время между одним готовым изделием и "
                  "следующим. Его измеряют на заданной вами границе, в оговорённых вами условиях. Звучит "
                  "просто? Вот в чём подвох. В отчёте станция теста дисплея занимала двадцать одну секунду. "
                  "Имран встал рядом с секундомером и намерил двадцать восемь. Обе цифры честные. Как же "
                  "обе могут быть верны?",
    },
    {
        "key": "p02", "num": 2, "title": "Boundaries Matter",
        "points": [("Manual time: hands-on work", "Ручное время"),
                   ("Machine time: test, dispense, cure", "Машинное время"),
                   ("Station cycle: the real repeat interval", "Цикл станции"),
                   ("Same boundary, or no comparison", "Если у двух команд")],
        "example": "21 seconds came from old standard times. 28 seconds was the real unit-to-unit interval.",
        "example_cue": "В отчёте были",
        "script": "Потому что измеряли разное. Ручное время — это работа руками, например, затяжка и "
                  "подключение. Машинное время — автоматическое, например, тест или отверждение. Цикл "
                  "станции — реальный интервал повтора, с учётом перекрытия. Просто сложить их нельзя. В "
                  "отчёте были старые нормативы, без повторов и ожидания. Имран засекал от одного готового "
                  "монитора до следующего. Если у двух команд разные границы, их цифры несравнимы. Какая "
                  "цифра важна вашему клиенту?",
    },
    {
        "key": "p03", "num": 3, "title": "Cycle Time vs TAKT, Lead Time, UPH",
        "points": [("Cycle time: how often you finish one", "Время цикла: как часто"),
                   ("TAKT: the pace demand needs", "Такт: какой темп"),
                   ("Lead time: order to finish, with waiting", "Время выполнения заказа"),
                   ("UPH: good units per hour", "UPH считает")],
        "example": "Imran's line: TAKT 24 seconds, so it needs 150 monitors an hour.",
        "example_cue": "На линии Имрана",
        "script": "Четыре показателя звучат похоже, но отвечают на разные вопросы. Время цикла: как часто "
                  "вы завершаете одно изделие? Такт: какой темп нужен спросу? Время выполнения заказа — "
                  "весь путь от заказа до готовности, включая ожидание. Это могут быть дни, даже если цикл "
                  "— секунды. UPH считает годные изделия в час. На линии Имрана такт — двадцать четыре "
                  "секунды. Это сто пятьдесят мониторов в час. Что из этого отслеживаете вы?",
    },
    {
        "key": "p04", "num": 4, "title": "Comparing With TAKT",
        "points": [("Above TAKT: a capacity shortfall", "Если время цикла больше"),
                   ("Equal to TAKT: no headroom", "Если равно"),
                   ("Below TAKT: headroom, don't overproduce", "Если меньше")],
        "example": "Station C at 28 seconds sits 4 seconds above a 24-second TAKT.",
        "example_cue": "Станция теста дисплея у Имрана",
        "script": "Теперь сравните цикл с тактом. Если время цикла больше такта, станция не успевает. Вам "
                  "не хватает мощности. Если равно, нет запаса ни на какой сбой или простой. Если меньше, у "
                  "вас есть запас. Но не тратьте его на перепроизводство. Станция теста дисплея у Имрана "
                  "давала двадцать восемь секунд. Это на четыре секунды выше такта, в каждом цикле. Как же "
                  "провести исследование, которому можно верить?",
    },
    {
        "key": "p05", "num": 5, "title": "Preparing the Study",
        "points": [("A clear purpose and station", "Выберите станцию"),
                   ("Record the conditions", "Запишите условия"),
                   ("Normal cycles only, delays logged", "Отделите запуск"),
                   ("Explain it to the operator", "И скажите оператору")],
        "example": "Imran's goal: measure station C's repeat interval to check capacity against TAKT.",
        "example_cue": "Цель Имрана",
        "script": "Хорошее исследование начинается с цели. Выберите станцию: возможное узкое место или ту, "
                  "где большой разброс. Запишите условия. Это модель, оператор, смена и инструменты. "
                  "Отделите запуск, переналадку и переделку от обычных циклов. И скажите оператору, зачем "
                  "вы пришли. Вы изучаете процесс, а не оцениваете его. Цель Имрана уместилась в одно "
                  "предложение. Проверить станцию C против такта. Готовы разбить работу на части?",
    },
    {
        "key": "p06", "num": 6, "title": "Breaking Down the Elements",
        "points": [("Split work into visible elements", "Разбейте работу"),
                   ("Clear start and finish for each", "У каждого элемента"),
                   ("Waiting recorded separately", "Ожидание записывайте отдельно"),
                   ("Never cut quality or safety checks", "Никогда не убирайте")],
        "example": "Station C: load 4 s, scan label 3 s, display test 13 s, serial label 4 s, unload 3 s, "
                   "waiting 1 s.",
        "example_cue": "Имран разбил станцию",
        "script": "Разбейте работу на мелкие элементы, которые видно. У каждого элемента чёткие начало и "
                  "конец, чтобы не считать дважды. Ожидание записывайте отдельно от работы. Затем разделите "
                  "шаги на добавляющие ценность, необходимые и чистые потери. Никогда не убирайте "
                  "обязательную проверку качества или безопасности. Имран разбил станцию C на шесть частей. "
                  "Загрузка, скан этикетки, тест дисплея, серийная этикетка, выгрузка и ожидание. Куда вы "
                  "посмотрите сначала?",
    },
    {
        "key": "p07", "num": 7, "title": "The Stopwatch Sheet",
        "points": [("Time repeated cycles, not one", "Засеките много циклов"),
                   ("Average: 28 s. Range: 26 to 32 s", "Среднее"),
                   ("Log every abnormal cycle", "Записывайте каждый ненормальный")],
        "example": "The longest cycle: 32 seconds, when the label scan failed twice.",
        "example_cue": "Самый долгий цикл",
        "script": "Не доверяйте одному красивому циклу. Засеките много циклов подряд. Имран засёк десять. "
                  "Среднее — двадцать восемь секунд. Но разброс был от двадцати шести до целых тридцати "
                  "двух. Записывайте каждый ненормальный цикл с причиной, а не только цифру. Самый долгий "
                  "цикл был, когда скан этикетки дважды не сработал. Одно среднее это бы скрыло. Что "
                  "скрывает ваш самый долгий цикл?",
    },
    {
        "key": "p08", "num": 8, "title": "Calculating Capacity",
        "points": [("Hourly output = 3,600 ÷ cycle time", "Выпуск в час"),
                   ("Station C: about 129 an hour", "При двадцати восьми секундах"),
                   ("Stations needed = work content ÷ TAKT", "Чтобы узнать, сколько")],
        "example": "Demand needs 150 an hour. Station C makes about 129. That's the gap.",
        "example_cue": "Спрос",
        "script": "Теперь переведите время в мощность. Выпуск в час — это секунды в часе, делённые на время "
                  "цикла. При двадцати восьми секундах станция C делает около ста двадцати девяти мониторов "
                  "в час. Спрос — сто пятьдесят. Вот разрыв, в простых цифрах. Чтобы узнать, сколько нужно "
                  "станций, разделите общую трудоёмкость на такт и округлите вверх. Назовите каждое "
                  "допущение. Ваш план учитывает чистое время, без перерывов?",
    },
    {
        "key": "p09", "num": 9, "title": "Variation Matters",
        "points": [("Averages hide long cycles", "Средние скрывают"),
                   ("Plot cycles in time order", "стройте циклы"),
                   ("Never delete long cycles to look good", "Никогда не удаляйте"),
                   ("Report spread and % over TAKT", "Сообщайте типичное время")],
        "example": "Station C: 3 of 10 cycles ran 30 seconds or more.",
        "example_cue": "На станции C",
        "script": "Вот ловушка. У двух станций может быть одно среднее, а поведение очень разное. Средние "
                  "скрывают долгие циклы, из которых растут очереди. Поэтому стройте циклы по порядку "
                  "времени. Разделите их по модели и смене, прежде чем объединять. Никогда не удаляйте "
                  "долгие циклы ради красивого среднего. Лучше разберитесь в них. Сообщайте типичное время, "
                  "разброс и как часто вы превышаете такт. На станции C три цикла из десяти шли тридцать "
                  "секунд и дольше. Знакомо?",
    },
    {
        "key": "p10", "num": 10, "title": "Finding the Bottleneck",
        "points": [("The slowest station sets the pace", "самая медленная станция"),
                   ("Look for queues before, idle after", "Ищите очередь"),
                   ("Fix the constraint first", "Сначала устраните ограничение")],
        "example": "Stations A 19 s, B 22 s, C 28 s, D 21 s. Station C caps the line.",
        "example_cue": "Имран засёк все четыре",
        "script": "Так какая станция на самом деле ограничивает линию? Темп обычно задаёт самая медленная "
                  "станция. Ищите очередь перед ней и людей, ждущих после неё. Имран засёк все четыре "
                  "станции. Подставка и крышка, установка платы, тест дисплея и упаковка. Только тест "
                  "дисплея был выше такта. Сначала устраните ограничение. Ускорение любой другой станции "
                  "лишь копит незавершённую работу. Так почему станция C была медленной?",
    },
    {
        "key": "p11", "num": 11, "title": "Why Is It Slow?",
        "points": [("Go and see: the real station", "Имран пошёл в гембу"),
                   ("Method, design, machine or waiting?", "Медленная станция"),
                   ("Check retries, alarms and timestamps", "Он проверил")],
        "example": "Label scan retries, and a serial label applied at the test station itself.",
        "example_cue": "Он нашёл две вещи",
        "script": "Имран пошёл в гембу и понаблюдал за реальной станцией. Медленная станция — это может "
                  "быть проблема метода, конструкции, медленная машина или просто ожидание. Для каждого "
                  "случая нужно своё решение. Он проверил повторы скана, коды тревог и отметки времени "
                  "теста. Он нашёл две вещи. Этикетки лежали под углом, и сканер часто промахивался. А ещё "
                  "оператор клеил серийную этикетку прямо там, внутри цикла. Что бы вы попробовали?",
    },
    {
        "key": "p12", "num": 12, "title": "Improve the Method",
        "points": [("Eliminate, Combine, Rearrange, Simplify", "Думайте по ECRS"),
                   ("Simple, low-cost fixes first", "Затем ищите"),
                   ("Never skip tests to save time", "Но никогда не сокращайте цикл")],
        "example": "A label guide straightens every label. The scanner reads first time.",
        "example_cue": "Имран добавил",
        "script": "Исправьте метод, прежде чем торопить людей. Думайте по ECRS. Исключить, объединить, "
                  "переставить и упростить. Затем ищите простые дешёвые решения: направляющие, питатели и "
                  "проверку штрихкода. Но никогда не сокращайте цикл, пропуская тест, контроль момента "
                  "затяжки или защиту ESD. Это не улучшение. Имран добавил маленькую направляющую для "
                  "этикетки. Теперь этикетка лежит ровно, и сканер читает её с первого раза. А серийная "
                  "этикетка?",
    },
    {
        "key": "p13", "num": 13, "title": "Rebalancing the Line",
        "points": [("Move work to stations with spare time", "Переносите работу"),
                   ("Keep sequence, skills and checks", "Проверьте порядок"),
                   ("No new walking or ergonomic risk", "И убедитесь")],
        "example": "Serial label moved to station A: A 23 s, C 23 s. Every station now sits below TAKT.",
        "example_cue": "Имран перенёс серийную этикетку",
        "script": "Дальше перебалансируйте линию. Переносите работу на станции со свободным временем, но "
                  "только если это безопасно. Проверьте порядок, инструменты, навыки и проверки на новой "
                  "станции. И убедитесь, что не добавили ходьбы, нагрузки или риска брака. Имран перенёс "
                  "серийную этикетку на станцию A. Станция A вышла на двадцать три секунды. Станция C "
                  "снизилась до двадцати трёх. Теперь каждая станция ниже такта. Это конец истории?",
    },
    {
        "key": "p14", "num": 14, "title": "Prove It, Then Standardize",
        "points": [("Trial across shifts and models", "Проведите испытание"),
                   ("Compare spread, FPY and output", "Сравните разброс"),
                   ("Update standard work and train", "обновите стандартную работу"),
                   ("Escalate drift fast", "Задайте сигнал")],
        "example": "Trigger: 3 cycles in a row over TAKT means the team leader checks the station.",
        "example_cue": "Сигнал у Имрана",
        "script": "Ещё нет. Быстрое утро ничего не доказывает. Проведите испытание на разных сменах и "
                  "моделях. Сравните разброс, выход годных с первого раза и выпуск, а не только среднее. "
                  "Если качество держится, обновите стандартную работу и обучите каждую смену. Задайте "
                  "сигнал, чтобы отклонение ловили быстро. Сигнал у Имрана простой. Три цикла подряд выше "
                  "такта, и бригадир проверяет станцию. Кто проверит вашу?",
    },
    {
        "key": "p15", "num": 15, "title": "Your 30-Day Plan",
        "points": [("Week 1: define and baseline", "На первой неделе"),
                   ("Week 2: find the bottleneck", "На второй неделе"),
                   ("Week 3: trial one countermeasure", "На третьей неделе"),
                   ("Week 4: verify, standardize, train", "На четвёртой неделе")],
        "example": "Imran's line now meets 150 monitors an hour, with first pass yield unchanged.",
        "example_cue": "Линия Имрана теперь",
        "script": "Теперь ваша очередь. Вот простой план на тридцать дней. На первой неделе задайте границу "
                  "одной станции и засеките минимум десять циклов. На второй неделе найдите узкое место и "
                  "его причины. На третьей неделе испытайте одну контрмеру. На четвёртой неделе проверьте "
                  "её, обновите SOP и обучите людей. Линия Имрана теперь даёт свои сто пятьдесят в час, а "
                  "выход годных не изменился. Какую станцию вы засечёте первой?",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Unit to unit", "icon": "sequence", "with": 0},
        {"label": "Defined boundary", "icon": "pin", "with": 1},
        {"label": "Stated conditions", "icon": "clipboard", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "21 s", "sub": "The report", "icon": "clipboard", "with": "example"},
            {"label": "28 s", "sub": "Imran's stopwatch", "icon": "clock", "with": "example"}]}},
    "p02": {"type": "icons", "items": [
        {"label": "Manual", "sub": "Hands-on work", "icon": "hand", "with": 0},
        {"label": "Machine", "sub": "Test, dispense, cure", "icon": "gear", "with": 1},
        {"label": "Station cycle", "sub": "Real repeat interval", "icon": "clock", "tone": "good", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Old standard times", "sub": "21 seconds", "icon": "clipboard", "with": "example"},
            {"label": "Unit to unit", "sub": "28 seconds", "icon": "sequence", "tone": "good", "with": "example"}]}},
    "p03": {"type": "icons", "items": [
        {"label": "Cycle time", "sub": "How often you finish", "icon": "clock", "with": 0},
        {"label": "TAKT", "sub": "Pace demand needs", "icon": "wave", "with": 1},
        {"label": "Lead time", "sub": "Order to finish", "icon": "calendar", "with": 2},
        {"label": "UPH", "sub": "Good units per hour", "icon": "count", "with": 3}],
        "then": {"type": "stat", "value": 150, "icon": "count", "label": "monitors an hour needed",
                 "unit": "TAKT 24 seconds", "with": "example"}},
    "p04": {"type": "ladder", "top": "SHORTFALL", "bottom": "HEADROOM", "items": [
        {"label": "Above TAKT", "icon": "warning", "tone": "bad", "with": 0},
        {"label": "Equal to TAKT", "icon": "scale", "with": 1},
        {"label": "Below TAKT", "icon": "check", "tone": "good", "with": 2}],
        "then": {"type": "bars", "label": "TAKT", "value": 24, "suffix": " s", "with": "example", "items": [
            {"label": "Station C", "value": 28, "tone": "bad", "with": "example"}]}},
    "p05": {"type": "flow", "items": [
        {"label": "Purpose and station", "icon": "pin", "with": 0},
        {"label": "Conditions", "icon": "clipboard", "with": 1},
        {"label": "Normal cycles only", "icon": "clock", "with": 2},
        {"label": "Explain to operator", "icon": "person", "tone": "good", "with": 3}]},
    "p06": {"type": "bars", "label": "", "note": "Station C elements: 28 s in total", "with": "example", "items": [
        {"label": "Load", "value": 4, "with": "example"},
        {"label": "Scan", "value": 3, "with": "example"},
        {"label": "Test", "value": 13, "with": "example"},
        {"label": "Serial label", "value": 4, "with": "example"},
        {"label": "Unload", "value": 3, "with": "example"},
        {"label": "Wait", "value": 1, "tone": "bad", "with": "example"}]},
    "p07": {"type": "bars", "label": "", "note": "Ten cycles timed at station C (seconds)", "items": [
        {"label": "Fastest", "value": 26, "tone": "good", "with": 1},
        {"label": "Average", "value": 28, "with": 1},
        {"label": "Slowest", "value": 32, "tone": "bad", "with": "example"}]},
    "p08": {"type": "compare", "before": {"label": "Station C", "value": 129}, "after": {"label": "Demand", "value": 150},
            "unit": "monitors an hour", "note": "3,600 ÷ 28 ≈ 129", "with": 1},
    "p09": {"type": "icons", "items": [
        {"label": "Averages hide", "icon": "search", "tone": "bad", "with": 0},
        {"label": "Time order", "icon": "chartUp", "with": 1},
        {"label": "Keep long cycles", "icon": "lock", "with": 2},
        {"label": "Spread, % over TAKT", "icon": "scale", "with": 3}],
        "then": {"type": "stat", "value": 3, "suffix": " / 10", "icon": "clock", "label": "cycles at 30 seconds or more",
                 "unit": "station C", "with": "example"}},
    "p10": {"type": "bars", "label": "TAKT", "value": 24, "suffix": " s", "with": "example", "items": [
        {"label": "A", "value": 19, "with": "example"},
        {"label": "B", "value": 22, "with": "example"},
        {"label": "C", "value": 28, "tone": "bad", "with": "example"},
        {"label": "D", "value": 21, "with": "example"}]},
    "p11": {"type": "icons", "items": [
        {"label": "Method", "icon": "clipboard", "with": 1},
        {"label": "Design", "icon": "shape", "with": 1},
        {"label": "Machine", "icon": "gear", "with": 1},
        {"label": "Waiting", "icon": "clock", "with": 1}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Labels at an angle", "icon": "label", "tone": "bad", "with": "example"},
            {"label": "Scan retries", "icon": "barcode", "tone": "bad", "with": "example"},
            {"label": "Serial label inside the cycle", "icon": "sticker", "tone": "bad", "with": "example"}]}},
    "p12": {"type": "steps", "items": [
        {"label": "Eliminate", "with": 0}, {"label": "Combine", "with": 0},
        {"label": "Rearrange", "with": 0}, {"label": "Simplify", "with": 0}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Before", "sub": "Labels at an angle, scan retries", "icon": "barcode", "tone": "bad", "with": "example"},
            {"label": "Label guide", "sub": "Reads first time", "icon": "check", "tone": "good", "with": "example"}]}},
    "p13": {"type": "bars", "label": "TAKT", "value": 24, "suffix": " s", "with": "example", "items": [
        {"label": "A", "value": 23, "with": "example"},
        {"label": "B", "value": 22, "with": "example"},
        {"label": "C", "value": 23, "tone": "good", "with": "example"},
        {"label": "D", "value": 21, "with": "example"}]},
    "p14": {"type": "flow", "items": [
        {"label": "Trial: shifts, models", "icon": "calendar", "with": 0},
        {"label": "Spread, FPY, output", "icon": "chartUp", "with": 1},
        {"label": "Standard work, training", "icon": "clipboard", "with": 2},
        {"label": "Trigger: 3 over TAKT", "icon": "warning", "tone": "good", "with": "example"}]},
    "p15": {"type": "timeline", "items": [
        {"label": "Define and baseline", "sub": "Week 1", "icon": "clock", "with": 0},
        {"label": "Bottleneck", "sub": "Week 2", "icon": "search", "with": 1},
        {"label": "Trial", "sub": "Week 3", "icon": "wrench", "with": 2},
        {"label": "Standardize", "sub": "Week 4", "icon": "check", "tone": "good", "with": 3}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "A station's cycle time is 30 seconds. What is its theoretical output per hour?",
        "options": ["90 units", "120 units", "180 units"],
        "correct": 1,
        "explanation": "Hourly output = 3,600 ÷ cycle time = 3,600 ÷ 30 = 120 units an hour, before any losses.",
        "q_script": "Быстрая проверка. Время цикла станции — тридцать секунд. Каков её теоретический выпуск в "
                    "час? Подумайте.",
        "a_script": "Сто двадцать. Разделите секунды в часе на время цикла, и помните: это ещё без потерь.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "After a change, a station's cycle time drops from 28 to 22 seconds, but first pass yield "
                    "falls. What now?",
        "options": ["Standardize it: the station is faster",
                    "Hold the change and find why quality dropped",
                    "Add a final inspector to catch the defects"],
        "correct": 1,
        "explanation": "A faster cycle that makes more defects isn't an improvement. Hold the change, find why "
                       "yield fell, and only standardize once quality holds.",
        "q_script": "Ещё один, и это ситуация. После изменения станция стала быстрее на шесть секунд. Но "
                    "выход годных с первого раза упал. Что должна сделать команда? Подумайте.",
        "a_script": "Остановите изменение и выясните, почему упало качество. Более быстрый цикл, дающий "
                    "больше брака, — вовсе не улучшение.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
