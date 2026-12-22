"""elimination_of_waste in Russian, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Russian neural female voice (ru-RU-SvetlanaNeural).

  bash tools/build_hindi.sh elimination_of_waste_ru --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "ew_ru"
NAME = "elimination_of_waste_ru"
LANG = "ru"
VOICE = "ru-RU-SvetlanaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Russian script for the voice. Longest first.
SPOKEN = {
    "Elimination of Waste": "устранение потерь",
    "TIMWOODS": "тим вудс",
    "Pareto": "Парето",
    "Gemba": "гемба",
    "Muda": "муда",
    "ECRS": "и-си-ар-эс",
    "FMEA": "эф-эм-и-эй",
    "SOP": "эс-о-пи",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Каждый месяц полторы тысячи саундбаров уходили на переделку. Ремонт каждого стоил сорок "
    "две рупии. Никто это не суммировал. Знакомо? Тема урока — устранение потерь. Вы "
    "научитесь видеть работу, за которую клиент не платит, устранять её причину и доказывать "
    "выгоду. Наш пример — Дипак, начальник линии саундбаров."
)
OUTRO_SCRIPT = (
    "Итак, три вещи. Потери — это всё, за что клиент не заплатил бы, но никогда не ваши "
    "проверки безопасности и качества. Ищите их фактами на гемба, а не мнениями. Устраняйте "
    "причину, затем докажите выгоду и удержите её. Задание на неделю. Пройдите по своей линии "
    "тридцать минут и запишите три потери как факты. Отличная работа! Дальше — FMEA, анализ "
    "видов и последствий отказов."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Waste Really Is",
        "points": [("Uses resources, adds no customer value", "Потери — это любое действие"),
                   ("Not one-time cost cutting", "Это не разовая"),
                   ("Remove the cause, prevent it returning", "устраняете их коренную причину")],
        "example": "Deepak's line: 1,500 soundbars reworked every month.",
        "example_cue": "На линии Дипака",
        "script": "Начнём с определения. Потери — это любое действие, которое тратит время, место, материал "
                  "или усилия, но не создаёт ценности для клиента. Это не разовая кампания по сокращению "
                  "затрат. Вы находите потери, устраняете их коренную причину и не даёте им вернуться. На "
                  "линии Дипака каждый месяц переделывали полторы тысячи саундбаров. Как же отличить "
                  "ценность от потерь?",
    },
    {
        "key": "p02", "num": 2, "title": "The Value Test",
        "points": [("Changes the product", "Оно меняет продукт"),
                   ("The customer would pay for it", "Клиент заплатил бы"),
                   ("Done right, the first time", "оно сделано правильно"),
                   ("Else: necessary, or pure waste", "Всё остальное")],
        "example": "Fitting the speaker: value. Re-fitting it after a rattle: pure waste.",
        "example_cue": "Установка динамика",
        "script": "Есть простой тест ценности. Действие создаёт ценность, только если верны три условия. "
                  "Оно меняет продукт. Клиент заплатил бы за это изменение. И оно сделано правильно с "
                  "первого раза. Всё остальное — либо необходимо, как юридическая проверка, либо чистые "
                  "потери. Установка динамика — ценность. Переустановка из-за дребезга — чистые потери. "
                  "Сколько вашего дня проходит этот тест?",
    },
    {
        "key": "p03", "num": 3, "title": "Why It Matters",
        "points": [("Faster flow, shorter lead time", "работа идёт быстрее"),
                   ("Fewer defects and less rework", "Меньше дефектов"),
                   ("Capacity released, no new spend", "Вы освобождаете людей"),
                   ("Ideas from the people doing the work", "ваши люди могут")],
        "example": "Deepak's target: free capacity for a new model, without adding a shift.",
        "example_cue": "Дипаку нужно было",
        "script": "Зачем это нужно? Потери скрывают вашу мощность. Уберите их, и работа идёт быстрее, а "
                  "время выполнения сокращается. Меньше дефектов — меньше переделок и возвратов. Вы "
                  "освобождаете людей, станки, место и деньги без новых вложений. А ваши люди могут "
                  "применять свои идеи. Дипаку нужно было место для новой модели саундбара без лишней "
                  "смены. Откуда возьмётся ваш запас мощности?",
    },
    {
        "key": "p04", "num": 4, "title": "Three Guardrails",
        "points": [("Safety and quality checks aren't waste", "Никогда не называйте проверку"),
                   ("Don't push waste onto someone else", "Не перекладывайте потери"),
                   ("People are never the waste", "люди никогда не потери")],
        "example": "The final audio test stays. It protects the customer.",
        "example_cue": "На линии Дипака",
        "script": "Прежде чем сокращать, три правила. Никогда не называйте проверку безопасности или "
                  "качества потерей без одобрения оценки рисков. Не перекладывайте потери на другую смену, "
                  "поставщика или клиента. Перенести — не значит устранить. И люди никогда не потери. "
                  "Потери — неиспользованные навыки. На линии Дипака финальный тест звука остаётся. Он "
                  "защищает каждого клиента. Какие же потери искать?",
    },
    {
        "key": "p05", "num": 5, "title": "The Eight Wastes",
        "points": [("Transport, inventory, motion, waiting", "Транспортировка, запасы"),
                   ("Overproduction, overprocessing", "перепроизводство"),
                   ("Defects, unused skills", "дефекты и неиспользованные навыки")],
        "example": "Remember them as TIMWOODS.",
        "example_cue": "Запомните их как TIMWOODS",
        "script": "Лин делит потери на восемь видов. Вы ещё встретите их в уроке о муда. Транспортировка, "
                  "запасы, движения и ожидание. Затем перепроизводство и излишняя обработка, то есть "
                  "больше, чем нужно клиенту. И наконец, дефекты и неиспользованные навыки. Запомните их "
                  "как TIMWOODS. Каждый вид прячется на любой линии, и на вашей тоже. Главное — не назвать "
                  "их, а увидеть на своей линии. Как же смотреть?",
    },
    {
        "key": "p06", "num": 6, "title": "The Waste Walk",
        "points": [("Go to the gemba during normal work", "Идите на гемба"),
                   ("Record facts, never blame", "Записывайте факты"),
                   ("Where, what, how long, how often", "Отмечайте, где это было")],
        "example": "Fact: “Four operators waited 12 minutes for missing grilles.” Opinion: “Stores is always "
                   "late.”",
        "example_cue": "Сравните две записи",
        "script": "Проведите обход потерь. Идите на гемба во время обычной работы, а не во время визита. "
                  "Записывайте факты и никогда не вините человека. Отмечайте, где это было, какой продукт, "
                  "как долго и как часто. Наблюдайте за людьми, деталями и документами. Сравните две "
                  "записи. Четыре оператора ждали решётки двенадцать минут. Или: склад всегда опаздывает. "
                  "Только первая говорит, где искать и насколько всё серьёзно. Что из этого вы реально "
                  "исправите?",
    },
    {
        "key": "p07", "num": 7, "title": "What Deepak Found",
        "points": [("Waiting for late kits", "Операторы ждали"),
                   ("Reaching and walking for tools", "тянулись и ходили"),
                   ("A duplicate barcode scan", "один и тот же штрихкод"),
                   ("Rework: buzzing soundbars", "больше всего")],
        "example": "Rework was the biggest: 1,500 buzzing soundbars a month.",
        "example_cue": "больше всего",
        "script": "За час команда Дипака заполнила страницу. Операторы ждали комплекты, которые приходили "
                  "поздно. На каждом цикле тянулись и ходили за отвёртками. Упаковка сканировала один и тот "
                  "же штрихкод дважды, в двух разных системах. Но больше всего — переделки. Полторы тысячи "
                  "саундбаров в месяц не проходили тест на гул и шли на ремонтный стол. Как измерить, "
                  "сколько времени реально создаёт ценность?",
    },
    {
        "key": "p08", "num": 8, "title": "Measure the Flow",
        "points": [("Flow efficiency = value time ÷ lead time", "Эффективность потока — это"),
                   ("18 min of value in 240 min", "восемнадцать минут"),
                   ("Only 7.5% of the time adds value", "семь с половиной")],
        "example": "A soundbar spends 4 hours in the plant. Only 18 minutes change it.",
        "example_cue": "Саундбар проводит",
        "script": "Выразите числом. Эффективность потока — это время, добавляющее ценность, делённое на "
                  "общее время выполнения. Саундбар проводит на заводе Дипака четыре часа. Лишь "
                  "восемнадцать минут из них его меняют. Это эффективность потока семь с половиной "
                  "процентов. Всё остальное — ожидание, перемещение, проверки или исправления. Без паники. "
                  "Для начала это нормально. Какую потерю атаковать первой?",
    },
    {
        "key": "p09", "num": 9, "title": "Find the Root Cause",
        "points": [("Pareto: pick the biggest loss", "Постройте Парето"),
                   ("Ask why, with evidence", "Затем спрашивайте"),
                   ("Fix the cause, not the symptom", "Устраняйте причину")],
        "example": "Root cause: no fixed route for the speaker wire, so it touched the cone.",
        "example_cue": "У провода не было",
        "script": "Постройте Парето и начните с самой большой потери. У Дипака это переделки. Затем "
                  "спрашивайте «почему» по фактам. Почему саундбары гудели? Провод динамика касался "
                  "диффузора. Почему? У провода не было постоянного пути, и каждый оператор клал его "
                  "по-своему. Это причина в процессе, а не небрежный человек. Устраняйте причину, а не "
                  "симптом. Какую контрмеру выбрали бы вы?",
    },
    {
        "key": "p10", "num": 10, "title": "Countermeasures: ECRS",
        "points": [("Eliminate the unnecessary", "Исключите ненужное"),
                   ("Combine tasks or checks", "Объедините задачи"),
                   ("Rearrange sequence or layout", "Переставьте"),
                   ("Simplify what's left", "Упростите")],
        "example": "A wire-routing clip, kit carts at the line, one scan instead of two.",
        "example_cue": "Команда Дипака выбрала",
        "script": "Думайте по ECRS. Исключите ненужное. Объедините задачи или проверки, которые связаны. "
                  "Переставьте порядок или планировку. Упростите оставшееся и сделайте наглядным. Команда "
                  "Дипака выбрала три изменения. Маленький зажим, который ведёт провод динамика только "
                  "одним путём. Тележки с комплектами на линию каждый час. И одно сканирование на упаковке "
                  "вместо двух. Какая буква ECRS подходит к каждому?",
    },
    {
        "key": "p11", "num": 11, "title": "The Cost of Defects",
        "points": [("Internal: scrap, rework, retest", "Внутренние отказы"),
                   ("External: returns, warranty, freight", "Внешние отказы"),
                   ("Every repair hides more waste", "каждый ремонт")],
        "example": "Rework: ₹42 per soundbar, 1,500 a month.",
        "example_cue": "Каждая переделка",
        "script": "Дефекты — самые дорогие потери. Внутренние отказы — это брак, переделка, повторный тест "
                  "и остановка линии. Внешние отказы — возвраты, гарантийные претензии и срочная доставка. "
                  "А каждый ремонт скрывает новые потери: перемещение, ожидание, бумаги. Гудящий саундбар "
                  "вскрывали, перекладывали провод, снова тестировали и записывали. Каждая переделка у "
                  "Дипака стоила сорок две рупии. При полутора тысячах в месяц это быстро набегало. Так "
                  "помог ли зажим?",
    },
    {
        "key": "p12", "num": 12, "title": "The Results",
        "points": [("Rework: 1,500 down to 300 a month", "Переделки упали"),
                   ("First pass yield up to 99%", "Выход с первого раза"),
                   ("Reaching for tools: 22 s down to 13 s", "поиск инструмента")],
        "example": "Same people, same shift. Room for the new model.",
        "example_cue": "Те же люди",
        "script": "Помог, после четырёх недель испытаний. Переделки упали с полутора тысяч до трёхсот "
                  "саундбаров в месяц. Выход с первого раза вырос до девяноста девяти процентов. С "
                  "тележками и инструментом под рукой поиск инструмента сократился с двадцати двух до "
                  "тринадцати секунд за цикл. Те же люди, та же смена, и есть место для новой модели. А "
                  "сколько это стоит в деньгах?",
    },
    {
        "key": "p13", "num": 13, "title": "Proving the Money",
        "points": [("Savings = avoided cost − cost of the fix", "Экономия — это"),
                   ("Separate hard savings from capacity", "Отделяйте прямую экономию"),
                   ("Finance confirms the numbers", "Пусть финансы подтвердят")],
        "example": "1,200 fewer reworks × ₹42 × 12 months ≈ ₹6 lakh. Minus ₹1.2 lakh for the fix: ≈ ₹4.8 "
                   "lakh net.",
        "example_cue": "На тысячу двести переделок",
        "script": "Экономия — это избежанные затраты минус цена решения. На тысячу двести переделок в месяц "
                  "меньше, по сорок две рупии, за год. Это около шести лакхов рупий. Зажимы, тележки и "
                  "правка системы стоили около одного целого двух десятых лакха. Чистая выгода за первый "
                  "год — около четырёх целых восьми десятых лакха. Отделяйте прямую экономию от "
                  "освобождённой мощности. Пусть финансы подтвердят цифры. Как закрепить результат?",
    },
    {
        "key": "p14", "num": 14, "title": "Make It Stick",
        "points": [("Update SOP, layout, training", "Обновите SOP"),
                   ("Daily board: target, actual, gap, action", "Ежедневная доска"),
                   ("Audit at 7, 30 and 90 days", "Аудит на седьмой")],
        "example": "Deepak's day-30 audit: one shift had stopped using the clip. Fixed the same day.",
        "example_cue": "На тридцатый день",
        "script": "Сделайте новый способ обычным. Обновите SOP, планировку и обучение. Ежедневная доска "
                  "показывает цель, факт, разрыв и действие с ответственным. Аудит на седьмой, тридцатый и "
                  "девяностый день, ведь откат происходит тихо. На тридцатый день одна смена перестала "
                  "ставить зажим. Команда Дипака это нашла и исправила в тот же день. Заметил бы это ваш "
                  "аудит?",
    },
    {
        "key": "p15", "num": 15, "title": "Your 30-Day Plan",
        "points": [("Days 1–7: pick a product, walk, map", "В первую неделю"),
                   ("Days 8–18: Pareto, root cause, pilot", "Следующие одиннадцать дней"),
                   ("Days 19–30: measure, standardize, audit", "В последние двенадцать дней")],
        "example": "Then share it: other lines copy what worked, after checking it fits.",
        "example_cue": "Затем поделитесь",
        "script": "План на тридцать дней, начните сейчас. В первую неделю выберите одно семейство "
                  "продуктов, пройдите по гемба и нарисуйте поток. Следующие одиннадцать дней постройте "
                  "Парето, найдите коренную причину и запустите пилот. В последние двенадцать дней измерьте "
                  "результат, обновите стандарт и проведите аудит. Затем поделитесь, чтобы другие линии "
                  "повторили удачное. С какого продукта вы начнёте?",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "No customer value", "icon": "trash", "tone": "bad", "with": 0},
        {"label": "Not one-off cuts", "icon": "calendar", "with": 1},
        {"label": "Remove the cause", "icon": "key", "tone": "good", "with": 2}],
        "then": {"type": "stat", "value": 1500, "icon": "wave", "label": "soundbars reworked every month",
                 "unit": "Deepak's line", "with": "example"}},
    "p02": {"type": "steps", "items": [
        {"label": "Changes the product", "with": 0},
        {"label": "Customer would pay", "with": 1},
        {"label": "Right first time", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Re-fit after a rattle", "sub": "Pure waste", "icon": "wrench", "tone": "bad", "with": "example"},
            {"label": "Fit the speaker", "sub": "Value", "icon": "wave", "tone": "good", "with": "example"}]}},
    "p03": {"type": "icons", "items": [
        {"label": "Faster flow", "icon": "chartDown", "with": 0},
        {"label": "Fewer defects", "icon": "check", "with": 1},
        {"label": "Capacity freed", "icon": "box", "with": 2},
        {"label": "People's ideas", "icon": "person", "tone": "good", "with": 3}]},
    "p04": {"type": "icons", "items": [
        {"label": "Keep safety & quality checks", "icon": "shield", "tone": "good", "with": 0},
        {"label": "Don't shift waste", "icon": "sequence", "with": 1},
        {"label": "People aren't waste", "icon": "person", "with": 2}]},
    "p05": {"type": "icons", "items": [
        {"label": "Transport", "icon": "sequence", "with": 0},
        {"label": "Inventory", "icon": "stack", "with": 0},
        {"label": "Motion", "icon": "walk", "with": 0},
        {"label": "Waiting", "icon": "clock", "with": 0},
        {"label": "Overproduction", "icon": "box", "with": 1},
        {"label": "Overprocessing", "icon": "gear", "with": 1},
        {"label": "Defects", "icon": "cross", "with": 2},
        {"label": "Unused skills", "icon": "person", "with": 2}]},
    "p06": {"type": "flow", "items": [
        {"label": "Normal production", "icon": "walk", "with": 0},
        {"label": "Facts, no blame", "icon": "clipboard", "with": 1},
        {"label": "Where · how long · how often", "icon": "clock", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "“Stores is always late”", "sub": "Opinion", "icon": "cross", "tone": "bad", "with": "example"},
            {"label": "“4 waited 12 min for grilles”", "sub": "Fact", "icon": "check", "tone": "good", "with": "example"}]}},
    "p07": {"type": "icons", "items": [
        {"label": "Late kits", "icon": "clock", "tone": "bad", "with": 0},
        {"label": "Reaching for tools", "icon": "walk", "tone": "bad", "with": 1},
        {"label": "Double scan", "icon": "barcode", "tone": "bad", "with": 2},
        {"label": "Buzzing soundbars", "icon": "wave", "tone": "bad", "with": 3}]},
    "p08": {"type": "compare", "before": {"label": "Lead time", "value": 240}, "after": {"label": "Value-added", "value": 18},
            "unit": "minutes per soundbar", "note": "Flow efficiency 7.5%", "with": 1},
    "p09": {"type": "steps", "items": [
        {"label": "Soundbars buzz", "with": 1},
        {"label": "Wire touches the cone", "with": 1},
        {"label": "No fixed wire route", "with": "example"}]},
    "p10": {"type": "steps", "items": [
        {"label": "Eliminate", "with": 0}, {"label": "Combine", "with": 1},
        {"label": "Rearrange", "with": 2}, {"label": "Simplify", "with": 3}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Wire-routing clip", "icon": "shape", "tone": "good", "with": "example"},
            {"label": "Hourly kit carts", "icon": "box", "with": "example"},
            {"label": "One scan, not two", "icon": "barcode", "with": "example"}]}},
    "p11": {"type": "icons", "items": [
        {"label": "Internal", "sub": "Scrap, rework, retest", "icon": "trash", "tone": "bad", "with": 0},
        {"label": "External", "sub": "Returns, warranty", "icon": "box", "tone": "bad", "with": 1},
        {"label": "Hidden", "sub": "Handling, waiting, paperwork", "icon": "clock", "tone": "bad", "with": 2}],
        "then": {"type": "stat", "value": 42, "prefix": "₹", "icon": "wrench", "label": "per rework",
                 "unit": "1,500 reworks a month", "with": "example"}},
    "p12": {"type": "compare", "before": {"label": "Before", "value": 1500}, "after": {"label": "After", "value": 300},
            "unit": "soundbars reworked a month", "note": "FPY 99% · tool reach 22 s → 13 s", "with": 0},
    "p13": {"type": "stat", "value": 4.8, "decimals": 1, "prefix": "₹", "suffix": " lakh", "icon": "chartUp",
            "label": "net benefit, first year", "unit": "₹6 lakh avoided − ₹1.2 lakh for the fix", "with": "example"},
    "p14": {"type": "timeline", "items": [
        {"label": "Standard updated", "sub": "Day 0", "icon": "clipboard", "with": 0},
        {"label": "Audit", "sub": "Day 7", "icon": "search", "with": 2},
        {"label": "Drift caught", "sub": "Day 30", "icon": "warning", "with": "example"},
        {"label": "Audit", "sub": "Day 90", "icon": "check", "tone": "good", "with": 2}]},
    "p15": {"type": "timeline", "items": [
        {"label": "Walk and map", "sub": "Days 1–7", "icon": "walk", "with": 0},
        {"label": "Cause and pilot", "sub": "Days 8–18", "icon": "search", "with": 1},
        {"label": "Prove and hold", "sub": "Days 19–30", "icon": "check", "tone": "good", "with": 2}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "A product spends 300 minutes in the plant, but only 30 minutes change it. What is the "
                    "flow efficiency?",
        "options": ["10%", "30%", "90%"],
        "correct": 0,
        "explanation": "Flow efficiency = value-added time ÷ total lead time = 30 ÷ 300 = 10%. The other 90% is "
                       "waiting, moving, checking or fixing.",
        "q_script": "Быстрая проверка. Продукт проводит на заводе триста минут. Лишь тридцать минут его "
                    "реально меняют. Какова эффективность потока? Подумайте несколько секунд.",
        "a_script": "Десять процентов. Делите время ценности на всё время выполнения. Остальное — ожидание, "
                    "перемещение, проверки, исправления.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "To cut cycle time, a team proposes removing the final audio test. What should happen?",
        "options": ["Remove it: tests don't change the product",
                    "Keep it unless a risk review approves, and cut the defects it catches",
                    "Move the test to the customer's site"],
        "correct": 1,
        "explanation": "Required quality checks aren't waste to cut on a whim. Keep the test unless a risk "
                       "review approves a change, and attack the defects behind it. Moving it to the customer "
                       "only shifts the waste.",
        "q_script": "Ещё один вопрос, теперь ситуация. Чтобы сократить время цикла, команда хочет убрать "
                    "финальный тест звука. Что должно произойти? Подумайте.",
        "a_script": "Оставьте тест, если оценка рисков не одобрит изменение. Затем боритесь с дефектами, "
                    "которые он ловит. Перенос к клиенту лишь сдвигает потери.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
