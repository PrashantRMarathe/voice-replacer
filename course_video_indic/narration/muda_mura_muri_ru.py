"""muda_mura_muri in Russian, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Russian neural female voice (ru-RU-SvetlanaNeural).

  bash tools/build_hindi.sh muda_mura_muri_ru --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "mm_ru"
NAME = "muda_mura_muri_ru"
LANG = "ru"
VOICE = "ru-RU-SvetlanaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Russian script for the voice. Longest first.
SPOKEN = {
    "Next Inspection": "некст инспекшн",
    "Poka Yoke": "пока-ёкэ",
    "TIMWOODS": "тим вудс",
    "Heijunka": "хэйдзунка",
    "Gemba": "гемба",
    "CCTV": "си-си-ти-ви",
    "SMED": "смед",
    "TAKT": "такт",
    "Muda": "муда",
    "Mura": "мура",
    "Muri": "мури",
    "TPM": "ти-пи-эм",
    "WIP": "дабл-ю-ай-пи",
    "3M": "три-эм",
    "5S": "пять-эс",
    "M": "эм",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Шесть часов. Смена кончается через час, а линия Санджая отстаёт на сорок камер. Все "
    "спешат. На тесте копятся ошибки. Завтра всё повторится. Знакомо? В этом уроке — 3M Лина: "
    "муда, мура и мури. Вы увидите, как потери, неравномерность и перегрузка питают друг "
    "друга. Наш пример — Санджай, мастер линии камер видеонаблюдения. Он разрывает этот круг."
)
OUTRO_SCRIPT = (
    "Итак, три главных вывода. Муда — это потери, мура — неравномерность, мури — перегрузка. "
    "Они питают друг друга, поэтому улучшайте их вместе. А цель — стабильный поток, а не "
    "быстрее работающие люди. Задание на неделю. Проведите один продукт по своей линии и "
    "отметьте по одному примеру каждого M. Отличная работа! Дальше — контроль следующим "
    "процессом, защита процесса после вашего."
)

# One story thread: Sanjay's CCTV camera assembly line. Big work-order releases,
# WIP waves before test, walking for parts, end-of-shift rush and overtime.
# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "Meet the 3M",
        "points": [("Muda: waste — no value for the customer", "Муда — это потери"),
                   ("Mura: unevenness — load swings up and down", "Мура — это неравномерность"),
                   ("Muri: overburden — beyond safe capacity", "Мури — это перегрузка")],
        "example": "Sanjay's line, in one hour: operators wait for kits (Muda), output swings (Mura), then "
                   "everyone rushes (Muri).",
        "example_cue": "На линии Санджая",
        "script": "Главная идея. Лин ищет трёх врагов хорошего потока. Муда — это потери, работа без "
                  "ценности для клиента. Мура — это неравномерность, нагрузка скачет вверх и вниз. Мури — "
                  "это перегрузка, когда от людей или машин требуют больше, чем они безопасно могут дать. "
                  "На линии Санджая все три видны за один час. Операторы ждут комплекты, выпуск скачет, "
                  "потом все спешат. С какой же начать?",
    },
    {
        "key": "p02", "num": 2, "title": "How the 3M Connect",
        "points": [("You can't fix them one at a time", "Их нельзя исправлять"),
                   ("Mura creates Muri, Muri creates Muda", "Мура часто порождает мури"),
                   ("Chase only the waste and it comes back", "Если гнаться только")],
        "example": "Monday's huge batch (Mura) → operators and tester rushed (Muri) → defects, rework, "
                   "overtime (Muda).",
        "example_cue": "плановик Санджая запустил",
        "script": "А вот сюрприз. Их нельзя исправлять по одной. Мура часто порождает мури, а мури "
                  "порождает муду. В понедельник утром плановик Санджая запустил огромную партию. Это мура. "
                  "Чтобы догнать, операторы спешили, а тестер не отдыхал. Это мури. Потом пошли дефекты, "
                  "переделки и сверхурочные. Это муда. Если гнаться только за потерями, они тут же "
                  "вернутся. Разберём каждую, начиная с потерь.",
    },
    {
        "key": "p03", "num": 3, "title": "Muda: The Value Test",
        "points": [("Does it change the product the customer needs?", "Меняет ли этот шаг"),
                   ("Is it done right the first time?", "Сделан ли он правильно"),
                   ("Would the customer pay for it?", "Заплатит ли за него клиент"),
                   ("If not — challenge it", "Если ответ «нет»")],
        "example": "Fitting the lens adds value. Walking to fetch labels, waiting for a kit and testing "
                   "twice do not.",
        "example_cue": "На линии Санджая установка",
        "script": "Как заметить потери? Простой тест на ценность. Меняет ли этот шаг продукт так, как нужно "
                  "клиенту? Сделан ли он правильно с первого раза? Заплатит ли за него клиент с радостью? "
                  "Если ответ «нет», оспорьте шаг. На линии Санджая установка объектива добавляет ценность. "
                  "Ходьба за этикетками — нет. Как и ожидание комплекта или повторный тест камеры. Но можно "
                  "ли убрать каждый шаг, не прошедший тест?",
    },
    {
        "key": "p04", "num": 4, "title": "Necessary vs Pure Waste",
        "points": [("Type 1: needed today — simplify it", "Некоторые шаги не добавляют ценности"),
                   ("Type 2: pure waste — remove it", "Второй тип — чистые потери"),
                   ("Never call a person waste", "Никогда не называйте человека потерей")],
        "example": "Type 1: a required safety check. Type 2: typing the same serial into two systems.",
        "example_cue": "обязательная проверка безопасности",
        "script": "Не всегда. Некоторые шаги не добавляют ценности, но сегодня они нужны. Например, "
                  "обязательная проверка безопасности. Это потери первого типа. Упростите их или измените "
                  "процесс, чтобы обойтись без них. Второй тип — чистые потери, как ввод одного серийного "
                  "номера в две системы. Уберите их. И главное правило. Никогда не называйте человека "
                  "потерей. Потери живут в процессе. Задача — сделать работу легче и безопаснее. Как же "
                  "выглядят потери?",
    },
    {
        "key": "p05", "num": 5, "title": "The 8 Wastes: TIMWOODS",
        "points": [("Transport · Inventory · Motion · Waiting", "Транспортировка, запасы"),
                   ("Overproduction · Over-processing", "Перепроизводство и излишняя обработка"),
                   ("Defects · unused Skills", "Дефекты и неиспользованные навыки"),
                   ("Waste walk: follow one product", "Санджай прошёл по линии")],
        "example": "Sanjay's waste walk: 3 kit waits in 2 hours, long walks for labels, a wall of WIP before "
                   "test.",
        "example_cue": "Три ожидания комплектов",
        "script": "Запомните восемь потерь одним словом: TIMWOODS. Транспортировка, запасы, движения и "
                  "ожидание. Перепроизводство и излишняя обработка. Дефекты и неиспользованные навыки. "
                  "Санджай прошёл по линии в поисках потерь. Он проследил одну камеру от комплектации до "
                  "упаковки и записал увиденное. Три ожидания комплектов за два часа. Долгие походы за "
                  "этикетками. И стена незавершёнки перед тестом. Какую из восьми вы найдёте первой у себя?",
    },
    {
        "key": "p06", "num": 6, "title": "Mura: Unevenness",
        "points": [("Big batches, then nothing", "Приходят большие партии"),
                   ("Материал поступает рывками", "Материал поступает"),
                   ("Same job, different methods", "Два оператора делают"),
                   ("Averages hide the peaks and valleys", "В среднем всё неплохо")],
        "example": "Sanjay's hourly board: 60, then 105, then 70. The average looks fine; the line doesn't.",
        "example_cue": "Посмотрите на почасовую доску Санджая",
        "script": "Теперь мура. Это неравномерность спроса, загрузки или потока. Приходят большие партии, "
                  "потом ничего. Материал поступает рывками. Два оператора делают одну работу по-разному. "
                  "Посмотрите на почасовую доску Санджая. Шестьдесят, потом сто пять, потом семьдесят. В "
                  "среднем всё неплохо. Но ваша линия живёт не средними. Она живёт этими пиками и спадами. "
                  "А пики давят на кого-то. Кто, по-вашему, платит?",
    },
    {
        "key": "p07", "num": 7, "title": "Muri: Overburden",
        "points": [("People: lifting, reaches, alarms, too little training", "Для людей это тяжёлые"),
                   ("Machines: past rated load, skipped maintenance", "Для машин — работа"),
                   ("Leads to fatigue, errors, breakdowns", "Мури ведёт к усталости")],
        "example": "An operator reaches above shoulder height 120 times an hour; the tester runs through "
                   "every break.",
        "example_cue": "Одна из операторов Санджая",
        "script": "Платят люди и машины. Это мури, перегрузка. Для людей это тяжёлые подъёмы, неудобные "
                  "тянущие движения, слишком много сигналов или мало обучения. Для машин — работа сверх "
                  "номинальной нагрузки и пропуск обслуживания ради выпуска. Одна из операторов Санджая "
                  "тянется выше плеча сто двадцать раз в час. А тестер работает без всяких перерывов. Мури "
                  "ведёт к усталости, ошибкам и поломкам. Как же сочетаются все три?",
    },
    {
        "key": "p08", "num": 8, "title": "When All Three Collide",
        "points": [("4 hours of demand in one release", "Спрос на четыре часа"),
                   ("Stations built ahead — WIP piled up", "Первые участки работали на опережение"),
                   ("Test became the bottleneck", "Тест стал узким местом"),
                   ("Overtime, rushing, defects, rework", "Мастера добавили людей")],
        "example": "Looked like 'low test capacity'. Really: uneven release (Mura) + rushing (Muri) + rework "
                   "(Muda).",
        "example_cue": "Похоже на нехватку мощности",
        "script": "Вот что случилось в понедельник. Спрос на четыре часа пришёл одним запуском. Первые "
                  "участки работали на опережение, и выросла незавершёнка. Тест стал узким местом. Мастера "
                  "добавили людей и сверхурочные. Операторы спешили, дефекты росли, а переделки ещё больше "
                  "грузили тест. Похоже на нехватку мощности теста. Но в этой истории видны все три M. Как "
                  "найти их на своей линии?",
    },
    {
        "key": "p09", "num": 9, "title": "Finding 3M at the Gemba",
        "points": [("Watch before you change anything", "наблюдайте, прежде чем что-то менять"),
                   ("Record times, waits, walks, WIP, rework", "Запишите время циклов"),
                   ("Ask operators what's hard", "Потом спросите операторов"),
                   ("Check the data before choosing a fix", "Проверьте данные")],
        "example": "Sanjay tagged each finding Muda, Mura or Muri. A 20-minute kit wait got two tags: waste "
                   "and unevenness.",
        "example_cue": "Санджай пометил каждую находку",
        "script": "Идите на гембу и наблюдайте, прежде чем что-то менять. Проследите одно семейство "
                  "продуктов. Запишите время циклов, ожидание, ходьбу, незавершёнку и переделки. Потом "
                  "спросите операторов, что делает работу тяжёлой, неровной или опасной. Обычно знают. "
                  "Санджай пометил каждую находку: муда, мура или мури. Иные — двумя. Ожидание комплекта "
                  "двадцать минут — и потери, и неравномерность. Проверьте данные, потом ищите решение.",
    },
    {
        "key": "p10", "num": 10, "title": "Tools to Remove Muda",
        "points": [("5S: less searching and walking", "5S сокращает"),
                   ("Standard work: the best, safest method", "Стандартная работа задаёт"),
                   ("Poka Yoke: stop errors at the source", "Пока-ёкэ останавливает ошибки"),
                   ("SMED and TPM: changeovers, reliability", "Быстрая переналадка сокращает"),
                   ("Root cause analysis: no repeat defects", "Анализ коренных причин останавливает"),
                   ("Don't automate a waste", "Не автоматизируйте потери")],
        "example": "Labels and screws moved to racks at each station: walking dropped from 40 m to 8 m.",
        "example_cue": "Санджай перенёс этикетки",
        "script": "Начнём убирать потери. 5S сокращает поиски и ходьбу. Стандартная работа задаёт лучший, "
                  "самый безопасный метод. Пока-ёкэ останавливает ошибки у источника. Быстрая переналадка "
                  "сокращает простой, а TPM делает машины надёжными. Анализ коренных причин останавливает "
                  "повторные дефекты. Санджай перенёс этикетки и винты на стеллажи у мест. Ходьба "
                  "сократилась с сорока метров до восьми. Но осторожно. Не автоматизируйте потери. Вы лишь "
                  "ускорите их.",
    },
    {
        "key": "p11", "num": 11, "title": "Tools to Level Mura",
        "points": [("Heijunka: level volume and mix", "Хэйдзунка выравнивает"),
                   ("TAKT links your pace to demand", "Время такта связывает"),
                   ("Release every pitch, not in waves", "выдаёт работу каждый питч"),
                   ("Pull and first-in, first-out lanes", "Сигналы вытягивания")],
        "example": "TAKT = 27,000 s ÷ 450 cameras = one camera every 60 seconds.",
        "example_cue": "У смены Санджая",
        "script": "Дальше сгладьте поток. Хэйдзунка выравнивает и объём, и ассортимент. Время такта "
                  "связывает ваш темп со спросом клиента. У смены Санджая двадцать семь тысяч секунд "
                  "рабочего времени. Клиенту нужно четыреста пятьдесят камер. Это одна камера каждые "
                  "шестьдесят секунд. Теперь он выдаёт работу каждый питч, а не волнами. Сигналы "
                  "вытягивания и буферы ФИФО держат ритм. Такт — это ритм, а не кнут. Как же защитить "
                  "людей?",
    },
    {
        "key": "p12", "num": 12, "title": "Tools to Relieve Muri",
        "points": [("Balance each station to TAKT", "Балансируйте каждое место"),
                   ("Reaches and lifts in a safe zone", "Держите подъёмы"),
                   ("Fixtures where hands hold parts", "Добавьте оснастку"),
                   ("Respect machine limits and maintenance", "Уважайте пределы машин")],
        "example": "A fixture now holds the camera during screwing; the high bin moved down into easy reach.",
        "example_cue": "Санджай добавил приспособление",
        "script": "Проектируйте работу под людей и машины. Балансируйте каждое место по такту и реальному "
                  "времени цикла. Держите подъёмы и тянущие движения в безопасной зоне. Добавьте оснастку и "
                  "кондукторы там, где руки держат детали. Уважайте пределы машин и не пропускайте "
                  "обслуживание ради выпуска. Санджай добавил приспособление, держащее камеру при закрутке. "
                  "Верхний ящик опустили в зону лёгкой досягаемости. Никогда не планируйте стопроцентную "
                  "загрузку. Как же собрать всё вместе?",
    },
    {
        "key": "p13", "num": 13, "title": "An 8-Step 3M Method",
        "points": [("Define, then observe at the gemba", "Определите проблему"),
                   ("Classify into the three Ms", "Разложите увиденное"),
                   ("Measure a baseline, find root causes", "Измерьте исходный уровень"),
                   ("Test small changes with PDCA", "Проверяйте малые изменения"),
                   ("Standardize, keep auditing", "Если изменение работает")],
        "example": "Sanjay's baseline: hourly output swinging widely, 2.5 hours of overtime a day.",
        "example_cue": "Исходный уровень у Санджая был ясен",
        "script": "Метод — восемь простых шагов. Определите проблему, потом наблюдайте на гембе. Разложите "
                  "увиденное по трём M. Измерьте исходный уровень и найдите коренные причины. Проверяйте "
                  "малые изменения по «планируй, делай, проверяй, действуй». Если изменение работает, "
                  "сделайте его стандартом и ведите аудит. Исходный уровень у Санджая был ясен. Выпуск "
                  "сильно скакал по часам, сверхурочные — два с половиной часа в день. Теперь — результаты.",
    },
    {
        "key": "p14", "num": 14, "title": "Case Study: CCTV Line",
        "points": [("Smaller, steady releases + first-in, first-out lane", "Меньшие, ровные запуски"),
                   ("Parts and labels at the point of use", "Детали и этикетки"),
                   ("Release matched to test capacity", "Запуск работы по мощности"),
                   ("Hourly board, problems raised early", "И почасовая доска")],
        "example": "After 6 weeks: hourly swing almost gone, overtime close to zero, first pass yield up to "
                   "98%.",
        "example_cue": "Через шесть недель",
        "script": "Вот что изменил Санджай. Меньшие, ровные запуски с буфером ФИФО перед тестом. Детали и "
                  "этикетки на месте использования. Запуск работы по мощности теста. И почасовая доска, "
                  "чтобы проблемы поднимались рано, а не в шесть часов. Через шесть недель почасовые скачки "
                  "почти исчезли. Сверхурочные упали почти до нуля. Выход годных с первого раза вырос до "
                  "девяноста восьми процентов. Заметьте: он никого не просил работать быстрее. Как "
                  "доказать, что это надолго?",
    },
    {
        "key": "p15", "num": 15, "title": "KPIs & Sustaining",
        "points": [("Flow: lead time, WIP", "Для потока"),
                   ("Mura: hourly output range", "Для муры"),
                   ("Quality: FPY, rework", "Для качества"),
                   ("Muri: overtime, ergonomic risk", "Для мури")],
        "example": "Units per hour up, but quality down and overtime up? You've only moved the loss.",
        "example_cue": "Если штук в час больше",
        "script": "Измеряйте все три M, а не только выпуск. Для потока — время выполнения и незавершёнка. "
                  "Для муры — разброс почасового выпуска, а не только среднее. Для качества — выход с "
                  "первого раза и переделки. Для мури — сверхурочные и эргономические риски. И не гонитесь "
                  "за одной цифрой. Если штук в час больше, но качество падает, а сверхурочные растут, вы "
                  "лишь переместили потери. Проверяйте это на гембе каждую неделю.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Muda", "sub": "Waste: waiting for kits", "icon": "trash", "tone": "bad"},
        {"label": "Mura", "sub": "Unevenness: output swings", "icon": "wave", "tone": "bad"},
        {"label": "Muri", "sub": "Overburden: everyone rushes", "icon": "weight", "tone": "bad"}]},
    "p02": {"type": "flow", "items": [
        {"label": "Mura", "sub": "A huge Monday batch", "icon": "wave", "tone": "bad", "with": 1},
        {"label": "Muri", "sub": "Rushing; the tester never rests", "icon": "weight", "tone": "bad", "with": "example"},
        {"label": "Muda", "sub": "Defects, rework, overtime", "icon": "trash", "tone": "bad", "with": "example"}]},
    "p03": {"type": "versus", "items": [
        {"label": "Walking for labels", "sub": "No value (nor waiting, testing twice)", "icon": "walk", "with": "example"},
        {"label": "Fitting the lens", "sub": "Adds value", "icon": "camera", "with": "example"}]},
    "p04": {"type": "icons", "items": [
        {"label": "Type 1: simplify", "sub": "A required safety check", "icon": "shield"},
        {"label": "Type 2: remove", "sub": "One serial typed twice", "icon": "cross", "tone": "bad"},
        {"label": "People are never waste", "sub": "Waste lives in the process", "icon": "person", "tone": "good"}]},
    "p05": {"type": "steps", "items": [
        {"label": "Transport", "sub": "T", "with": 0}, {"label": "Inventory", "sub": "I", "with": 0},
        {"label": "Motion", "sub": "M", "with": 0}, {"label": "Waiting", "sub": "W", "with": 0},
        {"label": "Overproduction", "sub": "O", "with": 1}, {"label": "Over-processing", "sub": "O", "with": 1},
        {"label": "Defects", "sub": "D", "with": 2}, {"label": "Unused skills", "sub": "S", "with": 2}]},
    "p06": {"type": "bars", "label": "Average", "note": "looks fine, hides the swings", "unit": "Sanjay's hourly board: cameras per hour", "items": [
        {"label": "Hour 1", "value": 60, "with": "example"},
        {"label": "Hour 2", "value": 105, "tone": "bad", "with": "example"},
        {"label": "Hour 3", "value": 70, "with": "example"}]},
    "p07": {"type": "icons", "items": [
        {"label": "People", "sub": "Lifting, reaches, alarms", "icon": "person", "tone": "bad", "with": 0},
        {"label": "Machines", "sub": "Past rated load", "icon": "gear", "tone": "bad", "with": 1}],
        "then": {"type": "stat", "value": 120, "icon": "hand", "label": "reaches above shoulder height",
                 "unit": "every hour, for one operator", "with": "example"}},
    "p08": {"type": "flow", "items": [
        {"label": "4 hours of demand at once", "icon": "wave", "tone": "bad"},
        {"label": "WIP piles up", "icon": "stack", "tone": "bad"},
        {"label": "Test becomes the bottleneck", "icon": "test", "tone": "bad"},
        {"label": "Overtime, rushing, rework", "icon": "clock", "tone": "bad"}]},
    "p09": {"type": "icons", "items": [
        {"label": "Watch first", "icon": "search"}, {"label": "Record it", "icon": "clipboard"},
        {"label": "Ask operators", "icon": "person"}, {"label": "Check the data", "icon": "chartUp"}]},
    "p10": {"type": "icons", "items": [
        {"label": "5S", "icon": "tray", "with": 0}, {"label": "Standard work", "icon": "clipboard", "with": 1},
        {"label": "Poka Yoke", "icon": "key", "with": 2}, {"label": "SMED + TPM", "icon": "wrench", "with": 3},
        {"label": "Root cause", "icon": "search", "with": 4}],
        "then": {"type": "compare", "before": {"label": "Before", "value": 40}, "after": {"label": "After", "value": 8},
                 "suffix": " m", "unit": "walking per camera", "note": "80% less walking", "with": "example"}},
    "p11": {"type": "icons", "items": [
        {"label": "Heijunka", "sub": "Level volume and mix", "icon": "sequence", "with": 0},
        {"label": "TAKT", "sub": "Pace set by demand", "icon": "clock", "with": 1}],
        "then": {"type": "stat", "value": 60, "suffix": " s", "icon": "camera", "label": "one camera every 60 seconds",
                 "unit": "27,000 s of work time ÷ 450 cameras", "with": "example"}},
    "p12": {"type": "icons", "items": [
        {"label": "Balance to TAKT", "icon": "scale"}, {"label": "Safe reach zone", "icon": "person"},
        {"label": "Fixtures and jigs", "icon": "wrench"}, {"label": "Machine limits", "icon": "gear"}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Hands hold the camera", "sub": "High bin above the shoulder", "icon": "hand"},
            {"label": "A fixture holds it", "sub": "Bin moved into easy reach", "icon": "wrench"}]}},
    "p13": {"type": "steps", "items": [
        {"label": "Define", "with": 0}, {"label": "Observe", "with": 0}, {"label": "Classify 3M", "with": 1},
        {"label": "Measure", "with": 2}, {"label": "Find causes", "with": 2}, {"label": "Test (PDCA)", "with": 3},
        {"label": "Standardize", "with": 4}, {"label": "Audit", "with": 4}]},
    "p14": {"type": "flow", "items": [
        {"label": "Small, steady releases", "icon": "sequence", "tone": "good"},
        {"label": "Parts at point of use", "icon": "tray", "tone": "good"},
        {"label": "Release = test capacity", "icon": "test", "tone": "good"},
        {"label": "Hourly board", "icon": "chartUp", "tone": "good"}],
        "then": {"type": "stat", "value": 98, "suffix": "%", "icon": "check", "label": "first pass yield after 6 weeks",
                 "unit": "Overtime close to zero. Nobody worked faster.", "with": "example"}},
    "p15": {"type": "icons", "items": [
        {"label": "Flow", "sub": "Lead time, WIP", "icon": "clock"},
        {"label": "Mura", "sub": "Hourly range", "icon": "wave"},
        {"label": "Quality", "sub": "FPY, rework", "icon": "check"},
        {"label": "Muri", "sub": "Overtime, ergonomics", "icon": "weight"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p07",
        "question": "Hourly output on a line reads 60, 105, 70, 110. Which M does this show most clearly?",
        "options": ["Muda — waste", "Mura — unevenness", "Muri — overburden"],
        "correct": 1,
        "explanation": "Output swinging hour to hour is Mura: unevenness in load and flow. Left alone, it "
                       "usually creates Muri (rushing) and then Muda (defects, overtime).",
        "q_script": "Быстрая проверка. Почасовой выпуск линии скачет от шестидесяти до ста десяти. Какое из "
                    "трёх M это показывает яснее всего? Подумайте несколько секунд.",
        "a_script": "Это мура, неравномерность. Нагрузка скачет от часа к часу. Без мер она обычно вызывает "
                    "спешку, а затем потери.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "A supervisor hits the daily plan by adding two hours of overtime every day. What should "
                    "the team do FIRST?",
        "options": ["Ask operators to work faster", "Add more overtime to build a buffer",
                    "Observe the flow and find the Mura and Muri behind the shortfall",
                    "Buy another tester"],
        "correct": 2,
        "explanation": "Overtime hides the problem. Go to the gemba and find the unevenness and overburden "
                       "causing the loss, then level and rebalance. Speed-ups, buffers or new machines just move "
                       "the loss.",
        "q_script": "Ещё один вопрос, теперь ситуация. Мастер выполняет план каждый день, добавляя два часа "
                    "сверхурочных. Что команде сделать сначала? Подумайте.",
        "a_script": "Сначала изучите поток. Найдите неравномерность и перегрузку за отставанием, затем "
                    "выровняйте и сбалансируйте. Сверхурочные лишь прячут проблему.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
