"""uniform_production in Russian, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Russian neural female voice (ru-RU-SvetlanaNeural).

  bash tools/build_hindi.sh uniform_production_ru --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "up_ru"
NAME = "uniform_production_ru"
LANG = "ru"
VOICE = "ru-RU-SvetlanaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Russian script for the voice. Longest first.
SPOKEN = {
    "Heijunka": "хэйдзунка",
    "Kanban": "канбан",
    "Mura": "мура",
    "Muri": "мури",
    "Muda": "муда",
    "TAKT": "такт",
    "EPEI": "и-пи-и-ай",
    "SMED": "смед",
    "WIP": "дабл-ю-ай-пи",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Понедельник — три тысячи телефонов. Вторник — почти ничего. К среде испытательный стенд "
    "завален, а счёт за переработку растёт. Знакомо? В этом уроке — равномерное производство. "
    "Вы увидите, как выровнять объём и ассортимент, чтобы линия шла в ровном темпе, который "
    "реально выдержит. Наш пример — Кавья, планировщик на заводе электроники. Она успокаивает "
    "очень неровный график."
)
OUTRO_SCRIPT = (
    "Итак, запомните три вещи. Выравнивайте объём и ассортимент под реальный спрос. "
    "Проверяйте узкие места и переналадки, прежде чем доверять серии. И сделайте план "
    "видимым, с ясными правилами на случай изменений. Ваше задание на неделю. Найдите "
    "изделие, которое делаете большой партией, и набросайте короткую повторяющуюся серию. "
    "Урок пройден, отлично. Дальше вы опишете весь свой поток создания ценности."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "Главная идея",
        "points": [("Leveling — Heijunka", "Равномерное производство — это выравнивание"),
                   ("Smooth volume and mix", "Вы сглаживаете и объём"),
                   ("A steady release pattern", "Нерегулярные заказы становятся"),
                   ("Match real demand, not equal amounts", "Но выравнивание не значит")],
        "example": "Kavya's plant builds phones, boxes and audio devices — in small, repeating sequences, "
                   "not all phones first.",
        "example_cue": "Завод Кавьи делает",
        "script": "Главная идея. Равномерное производство — это выравнивание. В Лин его называют хэйдзунка. "
                  "Вы сглаживаете и объём, и ассортимент за заданный период. Нерегулярные заказы становятся "
                  "ровным графиком запуска, который линия реально выдержит. Но выравнивание не значит "
                  "делать всего поровну. Это значит подстроить ассортимент и темп под реальный спрос. Завод "
                  "Кавьи делает телефоны, приставки и аудиоустройства. Вместо всех телефонов сразу она "
                  "планирует короткие повторяющиеся серии. Почему это важно?",
    },
    {
        "key": "p02", "num": 2, "title": "Why Leveling Matters",
        "points": [("Demand never arrives evenly", "Спрос почти никогда не приходит"),
                   ("Chasing spikes: overtime, stock, shaky quality", "Если гнаться за каждым всплеском"),
                   ("Leveling smooths within a planning window", "Выравнивание сглаживает запуски"),
                   ("You still need some buffer", "буфер всё равно нужен")],
        "example": "A big phone order landed on Monday. Kavya spread it across the week, as the delivery "
                   "date allowed.",
        "example_cue": "На прошлой неделе крупный заказ",
        "script": "Спрос почти никогда не приходит ровно. Если гнаться за каждым всплеском, будут "
                  "переработки, горы готовой продукции, загнанные поставщики и шаткое качество. "
                  "Выравнивание сглаживает запуски в согласованном окне планирования. Колебания спроса оно "
                  "не убирает, и буфер всё равно нужен. На прошлой неделе крупный заказ телефонов пришёл в "
                  "понедельник. Кавья не сделала его за день. Она растянула его на неделю: срок поставки "
                  "позволял. Что же идёт не так при неровной работе?",
    },
    {
        "key": "p03", "num": 3, "title": "Mura, Muri & Muda",
        "points": [("Mura: unevenness", "Мура — это неравномерность"),
                   ("Muri: overburden", "Мури — перегрузка"),
                   ("Muda: waste", "Муда — потери")],
        "example": "Tester handles ~2,000 units a day; assembly released over 3,000 for test in one day — a "
                   "queue piled up.",
        "example_cue": "Функциональный тестер Кавьи",
        "script": "Лин называет три связанные проблемы. Мура — это неравномерность. Мури — перегрузка. Муда "
                  "— потери. Вот как они связаны. Неровные запуски создают пики. Пики перегружают людей и "
                  "машины. А перегрузка порождает дефекты, ожидание и лишние запасы. Функциональный тестер "
                  "Кавьи проверяет около двух тысяч изделий в день. В прошлом месяце сборка за один день "
                  "отдала на тест больше трёх тысяч. Сборка план выполнила, но у теста выросла очередь. "
                  "Видите такую цепочку на своей линии?",
    },
    {
        "key": "p04", "num": 4, "title": "Volume Leveling",
        "points": [("Spread output across a horizon", "Выравнивание объёма распределяет"),
                   ("Net demand = demand + end stock − stock", "Сначала найдите чистую потребность"),
                   ("Divide by production days", "Затем разделите на доступные"),
                   ("Check materials, yield, uptime, staff", "проверьте материалы")],
        "example": "30,000 units of net need over 5 days = a steady 6,000 good units a day.",
        "example_cue": "Чистая потребность Кавьи",
        "script": "Начнём с объёма. Выравнивание объёма распределяет плановый выпуск на разумный горизонт. "
                  "Сначала найдите чистую потребность. Это спрос клиента плюс желаемый конечный запас минус "
                  "годный запас в наличии. Затем разделите на доступные рабочие дни. Чистая потребность "
                  "Кавьи на неделю — тридцать тысяч изделий за пять дней. Это ровно шесть тысяч годных в "
                  "день. Но выдержит ли линия? Сначала проверьте материалы, выход годных, время работы и "
                  "персонал.",
    },
    {
        "key": "p05", "num": 5, "title": "Mix Leveling",
        "points": [("Small repeating patterns that follow demand", "Выравнивание ассортимента повторяет"),
                   ("Ratio from demand", "Это соотношение три, два, один"),
                   ("Check changeovers, fixtures, parts", "проверьте переналадки")],
        "example": "3,000 phones, 2,000 boxes, 1,000 audio → 3 : 2 : 1 → Phone–Box–Phone–Audio–Box–Phone.",
        "example_cue": "Кавье нужно три тысячи",
        "script": "Теперь ассортимент. Выравнивание ассортимента повторяет изделия короткими сериями по "
                  "спросу, а не одной большой партией каждого. Кавье нужно три тысячи телефонов, две тысячи "
                  "приставок и тысяча аудиоустройств. Это соотношение три, два, один. Серия из шести может "
                  "быть: телефон, приставка, телефон, аудио, приставка, телефон. Но есть подвох. Красивая "
                  "серия на бумаге не всегда выполнима. Сначала проверьте переналадки, оснастку и детали. С "
                  "какой скоростью её запускать?",
    },
    {
        "key": "p06", "num": 6, "title": "TAKT Time & Pitch",
        "points": [("TAKT: the pace the customer demands", "Такт — это темп"),
                   ("Net time ÷ good units required", "Разделите чистое доступное"),
                   ("Pitch: time to release one batch", "Питч — время"),
                   ("Average TAKT ≠ every model keeps up", "Средний такт не доказывает")],
        "example": "A unit every 4.2 seconds → a 100-unit pitch of 7 minutes.",
        "example_cue": "Смене Кавьи нужно",
        "script": "Тут вступает такт. Такт — это темп, которого требует клиент. Разделите чистое доступное "
                  "время на нужное число годных изделий. Затем выравнивание задаёт порядок запусков в этом "
                  "темпе. Питч — время на запуск одной партии, часто сто изделий. Смене Кавьи нужно изделие "
                  "каждые четыре и две десятых секунды. Значит, питч на сто изделий — семь минут. Но "
                  "осторожно. Средний такт не доказывает, что каждая модель успеет. Как показать план цеху?",
    },
    {
        "key": "p07", "num": 7, "title": "The Leveling Box",
        "points": [("A visual schedule", "Это визуальный график"),
                   ("Time slots across, products down", "Временные слоты идут"),
                   ("Cards: what to release, how many", "Карточки в каждом слоте"),
                   ("Misses and shortages visible", "Пропущенные слоты")],
        "example": "Every 30 minutes Kavya's board releases the next lot; kits are prepared in that order.",
        "example_cue": "Каждые тридцать минут",
        "script": "С помощью ящика выравнивания. Это визуальный график. Временные слоты идут по столбцам, "
                  "изделия — по строкам. Карточки в каждом слоте показывают, что запускать и сколько. "
                  "Каждые тридцать минут доска Кавьи запускает следующую партию. Комплекты готовят в этом "
                  "порядке, а не как удобно. Пропущенные слоты и нехватки видны сразу. Вот быстрый тест для "
                  "линии. Видит ли оператор следующий запуск и кому звонить, ни у кого не спрашивая?",
    },
    {
        "key": "p08", "num": 8, "title": "EPEI & Changeover",
        "points": [("Small patterns = more changeovers", "Короткие серии — это больше переналадок"),
                   ("EPEI: every part every interval", "EPEI показывает"),
                   ("SMED: setup outside stopped time", "Вот почему важен SMED")],
        "example": "6 daily changeovers: 20 → 8 minutes = 72 minutes back every day.",
        "example_cue": "Шесть ежедневных переналадок",
        "script": "Короткие серии — это больше переналадок. EPEI показывает, как часто вы делаете каждую "
                  "деталь. То есть «каждая деталь каждый интервал». Кавья делает каждое семейство раз в "
                  "день, так что её EPEI — один день. Дважды за смену — реакция быстрее, но переналадок "
                  "вдвое больше. Вот почему важен SMED. Наладку выносят из времени остановки. Шесть "
                  "ежедневных переналадок Кавьи сократились с двадцати минут до восьми. Это семьдесят две "
                  "минуты в день. Где теряет время ваша линия?",
    },
    {
        "key": "p09", "num": 9, "title": "Bottlenecks & Mixed Models",
        "points": [("Leveling can't beat a capacity limit", "Выравнивание не преодолеет"),
                   ("Load stations from the actual mix", "Каждую станцию грузите"),
                   ("Don't block the slowest model", "А если поставить")],
        "example": "40% of units need a 12-second test = about 340 tests/hour vs one tester's ~300. Add a "
                   "second tester.",
        "example_cue": "Сорок процентов изделий",
        "script": "Горькая правда. Выравнивание не преодолеет реальный предел мощности. Каждую станцию "
                  "грузите по реальному ассортименту, а не по среднему. Кавья проверила зону теста. Сорок "
                  "процентов изделий требуют теста в двенадцать секунд. Это около трёхсот сорока тестов в "
                  "час. Один тестер даёт около трёхсот, ещё до потерь. Значит, нужен второй тестер при "
                  "любой последовательности. А если поставить самую медленную модель одним длинным блоком, "
                  "тестер захлебнётся. Знаете свою самую медленную модель?",
    },
    {
        "key": "p10", "num": 10, "title": "Kanban & WIP Control",
        "points": [("Kanban: what to replenish, when", "Сигналы канбан говорят"),
                   ("Standard containers, first-in, first-out lanes", "Стандартная тара"),
                   ("WIP limits stop overproduction", "Лимиты WIP не дают"),
                   ("Kitting matched to pitch and mix", "Ритм комплектации")],
        "example": "A set-top box kit was short — the team logged it and followed the approved reschedule "
                   "rule.",
        "example_cue": "В прошлый вторник",
        "script": "Ровному графику нужны ровные поставки. Сигналы канбан говорят складу, что пополнять и "
                  "когда. Стандартная тара и дорожки «первым пришёл — первым ушёл» не дают линии встать. "
                  "Лимиты WIP не дают предыдущим участкам перепроизводить. Ритм комплектации — под питч и "
                  "ассортимент. В прошлый вторник не хватило комплекта приставки. Команда Кавьи не стала "
                  "тихо менять деталь. Записали случай и перепланировали по утверждённому правилу. А что "
                  "сделает ваша команда?",
    },
    {
        "key": "p11", "num": 11, "title": "Handling Demand Changes",
        "points": [("A frozen near-term window", "Поэтому нужен горизонт планирования"),
                   ("Floor rescheduling causes chaos", "Частые перепланировки"),
                   ("Decide who approves changes", "Решите, кто может утвердить")],
        "example": "500 audio devices wanted early: Kavya checked due dates, stock, parts and test capacity "
                   "first.",
        "example_cue": "Однажды утром клиент",
        "script": "Спрос всё равно меняется. Поэтому нужен горизонт планирования и ближнее окно, "
                  "замороженное или под жёстким контролем. Частые перепланировки в цеху — это хаос. Решите, "
                  "кто может утвердить смену последовательности и почему. Однажды утром клиент попросил "
                  "пятьсот аудиоустройств пораньше. Кавья не пустила их сразу без очереди. Сперва проверила "
                  "сроки, готовую продукцию, компоненты и мощность теста. Потом изменила ближайшие слоты "
                  "запуска. Кто утверждает изменения у вас?",
    },
    {
        "key": "p12", "num": 12, "title": "Leveling KPIs",
        "points": [("Track output and stability together", "Следите за выпуском и стабильностью"),
                   ("Соблюдение графика", "Соблюдение графика сравнивает"),
                   ("WIP days", "Дни WIP показывают"),
                   ("Plus FPY, downtime, overtime", "Добавьте выход с первого раза")],
        "example": "95% of scheduled units done. 12,000 units of WIP = 2 days of output.",
        "example_cue": "Линия Кавьи выполнила",
        "script": "Как понять, что выравнивание работает? Следите за выпуском и стабильностью вместе. "
                  "Соблюдение графика сравнивает сделанное с запланированным. Линия Кавьи выполнила "
                  "девяносто пять процентов плана. Дни WIP показывают, сколько ждёт работа. Её двенадцать "
                  "тысяч изделий WIP — это два дня выпуска. Добавьте выход с первого раза, простои и "
                  "сверхурочные. Иначе можно улучшить соблюдение и тихо навредить качеству. Какие цифры "
                  "ваша команда смотрит ежедневно?",
    },
    {
        "key": "p13", "num": 13, "title": "Case Study: Shared Line",
        "points": [("Mix 3 : 2 : 1, TAKT 4.2 s", "Ассортимент — три"),
                   ("60-unit pattern: 30 · 20 · 10", "Она пробует серию из шестидесяти"),
                   ("Check routing, tooling, test limits", "Но сначала она проверяет"),
                   ("Faster changeovers, no shortcuts", "Ускорила переналадки")],
        "example": "One pattern about every four minutes in theory — but her setups were too slow for that "
                   "pace.",
        "example_cue": "В теории это серия",
        "script": "Соберём всё на общей линии Кавьи. Ассортимент — три к двум к одному. Средний такт — "
                  "четыре и две десятых секунды. Она пробует серию из шестидесяти. Тридцать телефонов, "
                  "двадцать приставок и десять аудиоустройств. В теории это серия примерно каждые четыре "
                  "минуты. Но сначала она проверяет маршруты, общую оснастку и пределы теста по изделиям. "
                  "Наладки оказались слишком медленными для этого темпа. И что она сделала? Ускорила "
                  "переналадки, а не пошла на опасные упрощения. А вы?",
    },
    {
        "key": "p14", "num": 14, "title": "Common Mistakes",
        "points": [("Выравнивание по общему времени", "Выравнивание по общему времени"),
                   ("Equal quantities for an unequal mix", "Равные количества"),
                   ("More output than the line can make", "План годного выпуска"),
                   ("Skipping first-off checks to catch up", "никогда не пропускайте проверку первого изделия")],
        "example": "Firmware testers down while the board called for boxes: more WIP only moves the "
                   "bottleneck. Escalate.",
        "example_cue": "Однажды доска Кавьи",
        "script": "План может выглядеть ровным на бумаге, а в цеху — хаос. Остерегайтесь таких ошибок. "
                  "Выравнивание по общему времени без учёта перерывов и потерь. Равные количества, когда "
                  "спрос клиента неравный. План годного выпуска больше, чем линия реально может. Однажды "
                  "доска Кавьи требовала приставки, но тестеры прошивки стояли. Больший запуск лишь сдвинул "
                  "бы узкое место. Поэтому она эскалировала вопрос и обновила план. И никогда не "
                  "пропускайте проверку первого изделия, чтобы догнать.",
    },
    {
        "key": "p15", "num": 15, "title": "90-Day Roadmap",
        "points": [("One family, one horizon", "Начните с малого"),
                   ("Days 1–30: demand, mix, TAKT, setups", "Первые тридцать дней"),
                   ("Days 31–60: pilot board, kitting, changeovers", "Следующие тридцать"),
                   ("Days 61–90: verify, standardize, expand", "Последние тридцать")],
        "example": "Planning sets releases, Production builds, Engineering checks capacity, Quality protects "
                   "controls, Materials keeps kits ready.",
        "example_cue": "Планирование задаёт запуски",
        "script": "Начните с малого: одно семейство, один горизонт планирования. Первые тридцать дней: "
                  "опишите спрос, ассортимент, такт, узкие места и наладки. Следующие тридцать: пилот доски "
                  "выравнивания, ритма комплектации и быстрой переналадки. Последние тридцать: проверьте "
                  "выход годных, соблюдение плана и поставки. Затем — стандарт и расширение. Каждому — "
                  "ясная роль. Планирование задаёт запуски, производство собирает, инженеры — мощность. "
                  "Качество бережёт контроль, склад готовит комплекты. Кто ведёт ваш пилот?",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "versus", "items": [
        {"label": "All phones first", "sub": "Then boxes, then audio", "icon": "stack", "with": 1},
        {"label": "Small repeating sequences", "sub": "Matched to real demand", "icon": "sequence", "with": "example"}]},
    "p02": {"type": "icons", "items": [
        {"label": "Demand is uneven", "icon": "wave"}, {"label": "Chasing spikes", "sub": "Overtime, stock", "icon": "clock", "tone": "bad"},
        {"label": "Level the releases", "icon": "sequence"}, {"label": "Some buffer", "icon": "box"}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Build it all Monday", "sub": "Overtime, rushed test", "icon": "stack"},
            {"label": "Spread across the week", "sub": "Due date allowed it", "icon": "calendar"}]}},
    "p03": {"type": "flow", "items": [
        {"label": "Mura", "sub": "Uneven releases make peaks", "icon": "wave", "tone": "bad", "with": 0},
        {"label": "Muri", "sub": "Peaks overload people, machines", "icon": "weight", "tone": "bad", "with": 1},
        {"label": "Muda", "sub": "Defects, waiting, inventory", "icon": "trash", "tone": "bad", "with": 2}],
        "then": {"type": "bars", "label": "", "note": "A queue piles up at test", "unit": "units in one day", "with": "example", "items": [
            {"label": "Tester can do", "value": 2000, "tone": "good", "with": "example"},
            {"label": "Released", "value": 3200, "tone": "bad", "with": "example"}]}},
    "p04": {"type": "icons", "items": [
        {"label": "A sensible horizon", "icon": "calendar"}, {"label": "Net demand", "icon": "count"},
        {"label": "÷ production days", "icon": "sequence"}, {"label": "Check it can hold", "icon": "search"}],
        "then": {"type": "stat", "value": 6000, "icon": "chartUp", "label": "good units a day, every day",
                 "unit": "30,000 units of net need ÷ 5 days", "with": "example"}},
    "p05": {"type": "steps", "items": [
        {"label": "Phone", "sub": "P", "with": "example"}, {"label": "Box", "sub": "B", "with": "example"},
        {"label": "Phone", "sub": "P", "with": "example"}, {"label": "Audio", "sub": "A", "with": "example"},
        {"label": "Box", "sub": "B", "with": "example"}, {"label": "Phone", "sub": "P", "with": "example"}]},
    "p06": {"type": "icons", "items": [
        {"label": "TAKT", "sub": "The customer's pace", "icon": "clock", "with": 0},
        {"label": "Net time ÷ good units", "icon": "count", "with": 1},
        {"label": "Pitch", "sub": "Time to release one batch", "icon": "box", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "One unit every 4.2 s", "icon": "clock", "with": "example"},
            {"label": "× a 100-unit batch", "icon": "box", "with": "example"},
            {"label": "= a 7-minute pitch", "icon": "check", "tone": "good", "with": "example"}]}},
    "p07": {"type": "doc", "items": [
        {"label": "Leveling box · shared line", "icon": "calendar", "with": 0},
        {"label": "08:00  Phone · Box · Phone", "icon": "sequence", "with": 1},
        {"label": "08:30  Audio · Box · Phone", "icon": "sequence", "with": 1},
        {"label": "09:00  Next lot: kits ready", "icon": "box", "with": 2},
        {"label": "Missed slot? Visible at once", "icon": "warning", "with": 3}]},
    "p08": {"type": "icons", "items": [
        {"label": "More changeovers", "icon": "sequence", "with": 0},
        {"label": "EPEI", "sub": "Every part every interval", "icon": "calendar", "with": 1},
        {"label": "SMED", "sub": "Setup outside stopped time", "icon": "wrench", "with": 2}],
        "then": {"type": "compare", "before": {"label": "Before", "value": 20}, "after": {"label": "After SMED", "value": 8},
                 "suffix": " min", "unit": "per changeover, six a day", "note": "72 minutes back every day", "with": "example"}},
    "p09": {"type": "bars", "label": "One tester", "value": 300, "note": "short even before losses: add a second tester", "unit": "tests an hour (40% of units need a 12 s test)", "items": [
        {"label": "Tests needed", "value": 343, "tone": "bad", "with": "example"}]},
    "p10": {"type": "icons", "items": [
        {"label": "Kanban signals", "icon": "label"}, {"label": "FIFO lanes", "icon": "sequence"},
        {"label": "WIP limits", "icon": "stack"}, {"label": "Kitting to the pitch", "icon": "tray"}]},
    "p11": {"type": "icons", "items": [
        {"label": "A frozen window", "icon": "lock", "with": 0},
        {"label": "Floor rescheduling", "sub": "Causes chaos", "icon": "warning", "tone": "bad", "with": 1},
        {"label": "Who approves", "icon": "person", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "500 audio wanted early", "icon": "box", "with": "example"},
            {"label": "Check dates, stock, parts, test", "icon": "search", "with": "example"},
            {"label": "Then change the next slots", "icon": "sequence", "tone": "good", "with": "example"}]}},
    "p12": {"type": "icons", "items": [
        {"label": "Output + stability", "icon": "chartUp"}, {"label": "Schedule adherence", "icon": "check"},
        {"label": "WIP days", "icon": "clock"}, {"label": "FPY, downtime, overtime", "icon": "shield"}],
        "then": {"type": "stat", "value": 95, "suffix": "%", "icon": "check", "label": "of scheduled units completed",
                 "unit": "12,000 units of WIP = 2 days of output", "with": "example"}},
    "p13": {"type": "stat", "value": 4.2, "decimals": 1, "suffix": " s", "icon": "clock", "label": "average TAKT, mix 3 : 2 : 1",
            "unit": "phones : set-top boxes : audio", "with": 0,
            "then": {"type": "bars", "label": "", "note": "One pattern about every 4 minutes", "unit": "units in a 60-unit pattern", "with": 1, "items": [
                {"label": "Phones", "value": 30, "with": 1}, {"label": "Boxes", "value": 20, "with": 1},
                {"label": "Audio", "value": 10, "with": 1}]}},
    "p14": {"type": "icons", "items": [
        {"label": "Gross time", "icon": "clock", "tone": "bad"}, {"label": "Equal quantities", "icon": "scale", "tone": "bad"},
        {"label": "Over-planning", "icon": "stack", "tone": "bad"}, {"label": "Skipping first-off", "icon": "warning", "tone": "bad"}]},
    "p15": {"type": "timeline", "items": [
        {"label": "Demand, mix, TAKT, setups", "sub": "Days 1–30", "icon": "clipboard", "with": 1},
        {"label": "Pilot board, kitting, changeovers", "sub": "31–60", "icon": "calendar", "with": 2},
        {"label": "Verify, standardize, expand", "sub": "61–90", "icon": "chartUp", "with": 3}],
        "then": {"type": "icons", "with": "example", "items": [
            {"label": "Planning", "icon": "calendar", "with": "example"}, {"label": "Production", "icon": "wrench", "with": "example"},
            {"label": "Engineering", "icon": "gear", "with": "example"}, {"label": "Quality", "icon": "shield", "with": "example"},
            {"label": "Materials", "icon": "box", "with": "example"}]}},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p06",
        "question": "Kavya needs 3,000 phones, 2,000 boxes and 1,000 audio devices. Which sequence is "
                    "mix-leveled?",
        "options": ["All phones, then all boxes, then all audio", "Phone–Box–Phone–Audio–Box–Phone, repeated",
                    "One of each product, in turn"],
        "correct": 1,
        "explanation": "The repeating pattern follows the 3 : 2 : 1 demand ratio. Big batches create peaks; "
                       "equal quantities ignore the real mix.",
        "q_script": "Проверка. Кавье нужно три тысячи телефонов, две тысячи приставок и тысяча "
                    "аудиоустройств. Какой порядок выровнен по ассортименту? Секунду подумайте.",
        "a_script": "Серия с повтором. Телефон, приставка, телефон, аудио, приставка, телефон. По соотношению "
                    "спроса. Поровну — мимо реального спроса.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "A customer suddenly wants 500 audio devices early. What should Kavya do FIRST?",
        "options": ["Insert them in the very next slot", "Check due dates, stock, parts and test capacity, then change the slots",
                    "Refuse — the schedule is frozen", "Add overtime and build them all today"],
        "correct": 1,
        "explanation": "Check the impact first, then change the next release slots using the agreed rules. "
                       "Jumping the queue blindly, or refusing outright, both cause trouble.",
        "q_script": "Ещё один, и это ситуация. Клиент вдруг хочет пятьсот аудиоустройств пораньше. Что Кавье "
                    "сделать сначала? Подумайте.",
        "a_script": "Сначала оцените влияние. Сроки, готовая продукция, компоненты, мощность теста. Затем по "
                    "согласованным правилам измените ближайшие слоты запуска. Слепо пустить без очереди или "
                    "сразу отказать — оба пути вредят.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
