"""value_stream in Russian, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Russian neural female voice (ru-RU-SvetlanaNeural).

  bash tools/build_hindi.sh value_stream_ru --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "vs_ru"
NAME = "value_stream_ru"
LANG = "ru"
VOICE = "ru-RU-SvetlanaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Russian script for the voice. Longest first.
SPOKEN = {
    "Value Stream Mapping": "картирование потока ценности",
    "Why-Why": "почему-почему",
    "Pareto": "Парето",
    "Kanban": "канбан",
    "Kaizen": "кайдзен",
    "Gemba": "гемба",
    "TAKT": "такт",
    "WIP": "дабл-ю-ай-пи",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Приставку собирают и тестируют за пятнадцать минут. А к клиенту она идёт почти четыре "
    "дня. Куда уходит время? Тема урока — картирование потока ценности. Вы увидите, как "
    "нарисовать реальный поток материалов и информации. Найдёте ожидание и спроектируете "
    "лучшее будущее состояние. Наш пример — Рахул, инженер по улучшениям. Он картирует линию "
    "приставок."
)
OUTRO_SCRIPT = (
    "Итак, три главных мысли. Картируйте реальный поток материалов и информации. Большая "
    "часть времени выполнения прячется в ожидании, а не в работе. И проектируйте будущее "
    "состояние, которое можно доказать, до сокращения запасов. Задание на неделю. Пройдите "
    "одно семейство продуктов назад от отгрузки и посчитайте каждую кучу. Отличная работа! "
    "Дальше — анализ почему-почему, чтобы найти настоящие причины."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What a VSM Shows",
        "points": [("One product family, order to delivery", "показывает весь путь"),
                   ("Material and the information driving it", "Она включает материал"),
                   ("Value-added work, waiting, inventory", "Она показывает работу с ценностью"),
                   ("A shared picture of reality", "Это общая картина")],
        "example": "Rahul follows a set-top box from incoming boards to dispatch — including planning "
                   "signals and warehouse release.",
        "example_cue": "Рахул следует за приставкой",
        "script": "Главная идея. Карта потока показывает весь путь одного семейства продуктов, от заказа до "
                  "поставки. Она включает материал и информацию, которая им управляет. Она показывает "
                  "работу с ценностью, ожидание, горы запасов и медленные сигналы. Это общая картина "
                  "реальности, а не красивая схема. Рахул следует за приставкой от входящих плат до "
                  "отгрузки. Он учитывает сигналы планирования и выдачу со склада, не только линию. Что же "
                  "для вас ценность?",
    },
    {
        "key": "p02", "num": 2, "title": "Value, Flow & Waste",
        "points": [("Value: what the customer would pay for", "Ценность — то, за что клиент"),
                   ("Needed today, but no value", "Часть работы не добавляет ценности"),
                   ("Pure waste: waiting, transport, rework", "А есть чистые потери")],
        "example": "Rahul's box: 15 minutes built and tested vs 2 days waiting for material release.",
        "example_cue": "Приставку собирают и тестируют",
        "script": "Ценность — то, за что клиент охотно заплатит. Она меняет форму, сборку или функцию "
                  "продукта, с первого раза. Часть работы не добавляет ценности, но сегодня нужна, как "
                  "обязательный контроль. А есть чистые потери: ожидание, транспорт, переделка. Приставку "
                  "собирают и тестируют пятнадцать минут. А два дня она ждёт выдачи материала. Что вы "
                  "атакуете первым? Секунды сборки или дни ожидания?",
    },
    {
        "key": "p03", "num": 3, "title": "Product Families & Scope",
        "points": [("Don't map everything at once", "Не картируйте всё"),
                   ("Family: same steps and equipment", "Семейство продуктов — это"),
                   ("Products × processes grid", "Сделайте простую таблицу"),
                   ("Group products that share a route", "Затем сгруппируйте продукты")],
        "example": "Phones and audio devices share packing but test very differently — so they get separate "
                   "maps.",
        "example_cue": "Рахул заметил",
        "script": "Не картируйте всё сразу. Семейство продуктов — это изделия с почти одинаковыми шагами и "
                  "оборудованием. Смешивание разных продуктов прячет разброс, и средние начинают врать. "
                  "Сделайте простую таблицу: продукты слева, процессы сверху. Затем сгруппируйте продукты с "
                  "общим маршрутом. Рахул заметил: у телефонов и аудио общая упаковка, но тест совсем "
                  "разный. Значит, карты отдельные. Какое семейство вы картируете первым?",
    },
    {
        "key": "p04", "num": 4, "title": "Symbols & Conventions",
        "points": [("Factory icons: customer and supplier", "Значки завода"),
                   ("Process boxes + data boxes", "Блоки процессов"),
                   ("Triangles: inventory waiting", "Треугольники"),
                   ("Material vs information arrows", "Сплошные стрелки несут")],
        "example": "Kaizen bursts mark ideas; a timeline splits processing from waiting. Always add a "
                   "legend.",
        "example_cue": "Вспышки кайдзен отмечают",
        "script": "У карты потока простой визуальный язык. Значки завода — это клиент и поставщик. Блоки "
                  "процессов — операции, под ними блоки данных: время цикла, переналадка, время работы и "
                  "выход годных. Треугольники — ждущие запасы. Сплошные стрелки несут материал, тонкие — "
                  "информацию. Вспышки кайдзен отмечают идеи улучшений. Шкала внизу отделяет обработку от "
                  "ожидания. Символы в компаниях разные, поэтому всегда добавляйте легенду. Готовы собрать "
                  "реальные данные?",
    },
    {
        "key": "p05", "num": 5, "title": "Gemba Walk & Data",
        "points": [("Start at the gemba", "Картирование начинается на гембе"),
                   ("Walk from dispatch back to supplier", "Идите от отгрузки"),
                   ("Time real cycles yourself", "Сами засекайте реальные циклы"),
                   ("Count WIP at every buffer", "Считайте незавершёнку")],
        "example": "Rahul's system showed one number for test WIP, his physical count another. He reconciled "
                   "them before any math.",
        "example_cue": "Система Рахула",
        "script": "Картирование начинается на гембе, где идёт работа. Идите от отгрузки назад к поставщику. "
                  "Вы увидите реальные очереди и поймёте, материал тянут или толкают. Сами засекайте "
                  "реальные циклы, несколько раз, а не верьте нормативам. Считайте незавершёнку в каждом "
                  "буфере. Система Рахула дала одно число незавершёнки на тесте. Пересчёт на месте дал "
                  "другое. Он сверил их до всех расчётов. Дальше: с какой скоростью вам нужно работать для "
                  "клиента?",
    },
    {
        "key": "p06", "num": 6, "title": "Customer Demand & TAKT",
        "points": [("TAKT: the pace your customer needs", "Такт задаёт темп"),
                   ("Net time ÷ good units, same period", "Разделите чистое доступное"),
                   ("Compare every station against it", "Теперь сравните с ним каждый пост")],
        "example": "1,200 good boxes in one shift → TAKT 21 seconds, about 170 an hour. A 24-second station "
                   "can't keep up alone.",
        "example_cue": "Линия Рахула работает",
        "script": "Такт задаёт темп, нужный клиенту. Разделите чистое доступное время на спрос годных "
                  "изделий за тот же период. Чистое время без плановых перерывов и остановок. Линия Рахула "
                  "работает в одну смену, нужно тысяча двести годных приставок в день. Это такт двадцать "
                  "одна секунда на штуку, или около ста семидесяти в час. Теперь сравните с ним каждый "
                  "пост. Один пост работает двадцать четыре секунды. Что это значит? Он не успевает, если "
                  "рядом не работает второй пост.",
    },
    {
        "key": "p07", "num": 7, "title": "The Current-State Map",
        "points": [("Demand on the right, work upstream", "Спрос клиента справа"),
                   ("Data under each box", "Добавьте данные"),
                   ("Draw the information flow", "Затем нарисуйте информационный поток"),
                   ("Check it with your operators", "Наконец, спросите операторов")],
        "example": "Planning released weekly batches; test could only handle a daily rate — boxes piled up "
                   "in between.",
        "example_cue": "Карта Рахула выявила",
        "script": "Теперь нарисуйте текущее состояние. Спрос клиента справа, затем вверх по потоку через "
                  "каждый процесс и буфер. Добавьте данные под каждым блоком. Затем нарисуйте "
                  "информационный поток. Прогнозы, суточные графики, наряды и сигналы канбан. Карта Рахула "
                  "выявила разрыв. Планирование выдавало на сборку недельные партии, а тест успевал только "
                  "дневной объём. Полуготовые приставки копились между ними. Наконец, спросите операторов. "
                  "Стрелки совпадают с обычным днём?",
    },
    {
        "key": "p08", "num": 8, "title": "Lead Time & Inventory",
        "points": [("Timeline: working vs waiting", "Шкала времени отделяет"),
                   ("Waiting = buffer ÷ daily demand", "Чтобы оценить ожидание"),
                   ("Value-added ratio: a signal, not proof", "Эта крошечная доля")],
        "example": "Three buffers at 1,200 a day = 3.5 days of waiting vs 15 minutes of processing.",
        "example_cue": "У Рахула три буфера",
        "script": "Шкала времени отделяет работу от ожидания. Чтобы оценить ожидание, разделите запас в "
                  "каждом буфере на дневной спрос. У Рахула три буфера и спрос тысяча двести в день. Вместе "
                  "это три с половиной дня ожидания. Сама обработка — всего пятнадцать минут. Видите "
                  "разрыв? Эта крошечная доля — доля добавленной ценности. Это сигнал, а не доказательство, "
                  "что всё ожидание можно убрать. Так зачем там этот запас?",
    },
    {
        "key": "p09", "num": 9, "title": "Constraints & Causes",
        "points": [("A map shows where, not why", "Карта говорит"),
                   ("Long queues, expediting, rework loops", "Ищите длинные очереди"),
                   ("Dig deeper: Pareto, five whys, fishbone", "Затем копайте глубже")],
        "example": "2,000 boxes waiting at test: too few testers, downtime, firmware or batch releases? "
                   "Check before buying.",
        "example_cue": "Рахул нашёл две тысячи",
        "script": "Карта говорит, куда смотреть, но не почему так. Ищите длинные очереди, частые авралы и "
                  "петли переделки. Затем копайте глубже: диаграмма Парето, пять почему или «рыбья кость». "
                  "Рахул нашёл две тысячи приставок в ожидании теста. Мало тестировщиков? Простои? "
                  "Нестабильная прошивка? Или крупные партии? Каждому нужно своё решение. Он проверил "
                  "данные до покупки нового тестера. Что вы проверите первым?",
    },
    {
        "key": "p10", "num": 10, "title": "Future State: Flow & Pull",
        "points": [("Continuous flow at or below TAKT", "Непрерывный поток"),
                   ("Capped first-in, first-out lanes", "используйте дорожку «первым пришёл — первым ушёл»"),
                   ("Supermarket with pull signals", "используйте супермаркет"),
                   ("One pacemaker process", "Затем выберите один пейсмейкер")],
        "example": "Rahul's design: assembly and packing share a capped lane; boards are pulled from a "
                   "supermarket.",
        "example_cue": "У Рахула сборка",
        "script": "Теперь спроектируйте будущее состояние. Лучшее, но реалистичное. Непрерывный поток — где "
                  "шаги идут в такт или быстрее. Где нельзя, используйте дорожку «первым пришёл — первым "
                  "ушёл» с жёстким лимитом. Где поток не связать, используйте супермаркет с сигналами "
                  "вытягивания. Затем выберите один пейсмейкер — единственный процесс в графике. У Рахула "
                  "сборка и упаковка делят дорожку с лимитом. Платы тянут из супермаркета. Где ваша линия "
                  "потечёт?",
    },
    {
        "key": "p11", "num": 11, "title": "Pitch, Kanban & Refill",
        "points": [("Pitch = TAKT × pack quantity", "Питч — ритм"),
                   ("Kanban size: lead time and demand", "Размер канбан зависит"),
                   ("Prove replenishment before cutting stock", "Докажите, что пополнение работает")],
        "example": "Packs of 20 → a 7-minute pitch. A kit lasts 6 minutes but a refill takes 12: more kits, "
                   "or a faster refill.",
        "example_cue": "У Рахула в упаковке",
        "script": "Выравнивание делает вытягивание предсказуемым. Питч — ритм перемещения одной стандартной "
                  "упаковки. Это такт, умноженный на размер упаковки. У Рахула в упаковке двадцать "
                  "приставок, питч — семь минут. Размер канбан зависит от времени пополнения и спроса. "
                  "Комплект живёт шесть минут, а пополнение — двенадцать. Нужно больше комплектов или "
                  "быстрее пополнение. Ваше правило. Докажите, что пополнение работает, до сокращения "
                  "запаса. Готовы к кейсу?",
    },
    {
        "key": "p12", "num": 12, "title": "Worked Case Study",
        "points": [("1,200 boxes a day; 4,200 waiting", "Спрос — тысяча двести"),
                   ("3.5 days of queue time", "Это три с половиной дня"),
                   ("Future state: buffers halved", "Будущее состояние вдвое уменьшает"),
                   ("Validate capacity, material, quality first", "Справятся ли мощность теста")],
        "example": "Queue time falls to under two days — a 50% cut. But he doesn't flip the switch yet.",
        "example_cue": "Очередь падает",
        "script": "Вот кейс Рахула с учебными цифрами. Спрос — тысяча двести приставок в день. Сейчас "
                  "четыре тысячи двести штук ждут в трёх буферах. Это три с половиной дня в очереди. "
                  "Будущее состояние вдвое уменьшает каждый буфер, до двух тысяч ста штук. Очередь падает "
                  "ниже двух дней. Это сокращение на пятьдесят процентов. Но он пока не спешит. Справятся "
                  "ли мощность теста, поставки и контроль качества с меньшим буфером? Как вы проверите?",
    },
    {
        "key": "p13", "num": 13, "title": "KPIs & Real Benefits",
        "points": [("Measure the whole flow", "Измеряйте весь поток"),
                   ("Lead time, WIP, delivery, FPY", "Следите за временем выполнения, незавершёнкой"),
                   ("Baseline, then verify for weeks", "Задайте базу"),
                   ("Watch for stock that just moved", "Смотрите, не переехал ли запас")],
        "example": "Lower WIP frees about ₹31 lakh of inventory — cash released once, not profit every year.",
        "example_cue": "Меньше незавершёнки у Рахула",
        "script": "Измеряйте весь поток, а не скорость поста. Следите за временем выполнения, "
                  "незавершёнкой, поставками в срок и выходом с первого раза. Задайте базу, проверьте за "
                  "несколько типичных недель. Смотрите, не переехал ли запас. Вот денежная ловушка. Меньше "
                  "незавершёнки у Рахула — это около тридцати одного лакха рупий в запасах. Деньги "
                  "высвобождаются один раз. Это не тридцать один лакх прибыли в год. Ваши финансисты "
                  "заметят разницу? Говорите честно.",
    },
    {
        "key": "p14", "num": 14, "title": "Governance & 90 Days",
        "points": [("Every function has a role", "Улучшение потока ценности требует"),
                   ("Days 1–30: pick family, map current", "В первые тридцать дней"),
                   ("Days 31–60: design future, pilot pull", "В следующие тридцать"),
                   ("Days 61–90: stabilize, audit, scale", "В последние тридцать")],
        "example": "Rahul fixed the test bottleneck before cutting its buffer — otherwise the line starves.",
        "example_cue": "Рахул устранил узкое место на тесте",
        "script": "Улучшение потока ценности требует всех служб. Планирование отвечает за логику графика. "
                  "Производство — за поток, качество — за контроль, снабжение — за пополнение. Руководство "
                  "убирает барьеры. В первые тридцать дней выберите семейство и картируйте текущее "
                  "состояние. В следующие тридцать спроектируйте будущее и испытайте вытягивание. В "
                  "последние тридцать стабилизируйте, проверьте и расширьте. Рахул устранил узкое место на "
                  "тесте до сокращения буфера. Иначе линия простаивает. Ваш первый пилот?",
    },
    {
        "key": "p15", "num": 15, "title": "Do's, Don'ts & Template",
        "points": [("Update when demand or routing changes", "Обновляйте её, когда"),
                   ("Map real flow, involve operators", "Картируйте реальный поток"),
                   ("Cycle time ≠ lead time", "не путайте время цикла"),
                   ("Check capacity before removing buffers", "не убирайте буферы")],
        "example": "A map with only process boxes isn't a value stream map. It's just a flowchart.",
        "example_cue": "Карта только с блоками процессов",
        "script": "Хорошая карта — живой инструмент решений. Обновляйте её, когда меняется спрос, маршрут "
                  "или главные ограничения. Картируйте реальный поток в одних единицах и с операторами. "
                  "Показывайте пути переделки и сигналы планирования. Но не путайте время цикла с временем "
                  "выполнения. Не называйте разовое высвобождение денег годовой экономией. И не убирайте "
                  "буферы, пока не проверили мощность и пополнение. Карта только с блоками процессов — не "
                  "карта потока. Просто блок-схема.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "One product family", "icon": "box"}, {"label": "Material + information", "icon": "sequence"},
        {"label": "Work vs waiting", "icon": "clock"}, {"label": "A shared picture", "icon": "person"}]},
    "p02": {"type": "versus", "items": [
        {"label": "2 days waiting", "sub": "for material release", "icon": "clock", "with": "example"},
        {"label": "15 minutes of real work", "sub": "built and tested", "icon": "wrench", "with": "example"}]},
    "p03": {"type": "matrix", "prefix": "check", "cols": ["Assembly", "Phone test", "Audio test", "Packing"],
            "note": "Same packing, different test: separate maps", "items": [
        {"label": "Phones", "cells": [3, 3, None, 3], "with": 2},
        {"label": "Audio", "cells": [3, None, 3, 3], "with": 3}]},
    "p04": {"type": "icons", "items": [
        {"label": "Customer, supplier", "icon": "box"}, {"label": "Process + data boxes", "icon": "clipboard"},
        {"label": "Triangles: inventory", "icon": "stack"}, {"label": "Material vs information", "icon": "sequence"}]},
    "p05": {"type": "flow", "items": [
        {"label": "Go to the gemba", "icon": "walk"},
        {"label": "Walk back from dispatch", "icon": "sequence"},
        {"label": "Time real cycles", "icon": "clock"},
        {"label": "Count every buffer", "sub": "Reconcile with the system", "icon": "count", "tone": "good"}]},
    "p06": {"type": "icons", "items": [
        {"label": "TAKT", "sub": "The customer's pace", "icon": "clock", "with": 0},
        {"label": "Net time ÷ good units", "icon": "count", "with": 1},
        {"label": "Compare every station", "icon": "scale", "with": 2}],
        "then": {"type": "bars", "label": "TAKT", "value": 21, "suffix": " s", "note": "can't keep up alone",
                 "unit": "1,200 good boxes a shift ≈ 170 an hour", "with": "example", "items": [
            {"label": "One station", "value": 24, "tone": "bad", "with": "example"}]}},
    "p07": {"type": "flow", "items": [
        {"label": "Planning: weekly batches", "icon": "calendar", "with": "example"},
        {"label": "Boxes pile up", "sub": "Semi-finished, waiting", "icon": "stack", "tone": "bad", "with": "example"},
        {"label": "Test: a daily rate", "icon": "test", "with": "example"}]},
    "p08": {"type": "icons", "items": [
        {"label": "Working vs waiting", "icon": "clock", "with": 0},
        {"label": "Buffer ÷ daily demand", "icon": "count", "with": 1},
        {"label": "Value-added ratio", "sub": "A signal, not proof", "icon": "search", "with": 2}],
        "then": {"type": "stat", "value": 3.5, "decimals": 1, "suffix": " days", "icon": "clock", "label": "of waiting",
                 "unit": "vs just 15 minutes of processing", "with": "example"}},
    "p09": {"type": "flow", "items": [
        {"label": "A map shows where, not why", "icon": "search", "with": 0},
        {"label": "Queues, expediting, rework", "icon": "stack", "with": 1},
        {"label": "Pareto, five whys, fishbone", "icon": "gear", "with": 2}],
        "then": {"type": "icons", "with": "example", "items": [
            {"label": "Too few testers?", "icon": "test", "with": "example"},
            {"label": "Downtime?", "icon": "clock", "with": "example"},
            {"label": "Firmware?", "icon": "chip", "with": "example"},
            {"label": "Batch releases?", "icon": "stack", "with": "example"}]}},
    "p10": {"type": "flow", "items": [
        {"label": "Boards pulled from a supermarket", "icon": "tray"},
        {"label": "Assembly", "icon": "wrench"},
        {"label": "A capped FIFO lane", "icon": "sequence"},
        {"label": "Packing: the pacemaker", "icon": "box", "tone": "good"}]},
    "p11": {"type": "icons", "items": [
        {"label": "Pitch = TAKT × pack", "icon": "count", "with": 0},
        {"label": "Kanban size", "icon": "label", "with": 1},
        {"label": "Prove the refill", "icon": "check", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Packs of 20: a 7-minute pitch", "icon": "box", "with": "example"},
            {"label": "A kit lasts 6 min; a refill takes 12", "icon": "clock", "tone": "bad", "with": "example"},
            {"label": "More kits, or a faster refill", "icon": "check", "tone": "good", "with": "example"}]}},
    "p12": {"type": "stat", "value": 3.5, "decimals": 1, "suffix": " days", "icon": "clock", "label": "of queue time today",
            "unit": "4,200 units waiting ÷ 1,200 a day", "with": 1,
            "then": {"type": "compare", "before": {"label": "Today", "value": 4200}, "after": {"label": "Future state", "value": 2100},
                     "unit": "units waiting across three buffers", "note": "Queue time cut by half (planned)", "with": 2}},
    "p13": {"type": "icons", "items": [
        {"label": "The whole flow", "icon": "sequence"}, {"label": "Lead time, WIP, delivery, FPY", "icon": "chartUp"},
        {"label": "Baseline, then weeks", "icon": "calendar"}, {"label": "Stock that just moved", "icon": "stack", "tone": "bad"}],
        "then": {"type": "stat", "value": 31, "prefix": "₹", "suffix": " lakh", "icon": "box", "label": "of inventory freed",
                 "unit": "Cash released once: not profit every year", "with": "example"}},
    "p14": {"type": "timeline", "items": [
        {"label": "Pick the family, map current", "sub": "Days 1–30", "icon": "search", "with": 1},
        {"label": "Design future, pilot pull", "sub": "31–60", "icon": "sequence", "with": 2},
        {"label": "Stabilize, audit, scale", "sub": "61–90", "icon": "chartUp", "with": 3}]},
    "p15": {"type": "icons", "items": [
        {"label": "Update when things change", "icon": "sequence", "tone": "good"},
        {"label": "Real flow, with operators", "icon": "person", "tone": "good"},
        {"label": "Cycle ≠ lead time", "icon": "cross", "tone": "bad"},
        {"label": "Capacity before cutting buffers", "icon": "warning", "tone": "bad"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "A buffer holds 2,400 units and demand is 1,200 a day. How many days of inventory is "
                    "that?",
        "options": ["Half a day", "2 days", "1,200 days"],
        "correct": 1,
        "explanation": "Inventory days = units waiting ÷ daily demand = 2,400 ÷ 1,200 = 2 days.",
        "q_script": "Быстрая проверка. В буфере две тысячи четыреста штук, спрос — тысяча двести в день. На "
                    "сколько дней это запаса? Подумайте пару секунд.",
        "a_script": "Два дня. Разделите ждущие штуки на дневной спрос. В буфере ровно два дня выпуска.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "Rahul finds 2,000 boxes waiting at test. What should the team do FIRST?",
        "options": ["Buy another tester right away", "Confirm the cause: capacity, downtime, firmware or batch release",
                    "Cut the buffer in half to force flow"],
        "correct": 1,
        "explanation": "A map shows where to look, not why. Confirm the mechanism first; buying a tester or "
                       "cutting the buffer blindly may fix nothing, or starve the line.",
        "q_script": "Ещё один, и это ситуация. Рахул находит две тысячи приставок в ожидании теста. Что "
                    "команде сделать первым? Подумайте.",
        "a_script": "Сначала подтвердить причину. Это может быть мощность, простои, прошивка или крупные "
                    "партии. Новый тестер или слепое урезание буфера может не помочь или остановить линию.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
