"""takt_time in Russian, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Russian neural female voice (ru-RU-SvetlanaNeural).

  bash tools/build_hindi.sh takt_time_ru --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "tt_ru"
NAME = "takt_time_ru"
LANG = "ru"
VOICE = "ru-RU-SvetlanaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Russian script for the voice. Longest first.
SPOKEN = {
    "Uniform Production": "равномерное производство",
    "Yamazumi": "ямадзуми",
    "Heijunka": "хэйдзунка",
    "Kanban": "канбан",
    "SMED": "смед",
    "TAKT": "такт",
    "UPPH": "ю-пи-пи-эйч",
    "UPH": "ю-пи-эйч",
    "WIP": "дабл-ю-ай-пи",
    "SOP": "эс-о-пи",
    "A": "эй",
    "B": "би",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Все станки на линии камер у Рохана выглядели занятыми. Начало линии работало вовсю. А "
    "отгрузка всё равно опаздывала к грузовику. Как занятая линия может опаздывать? В этом "
    "уроке — время такта, ритм, который задаёт клиент. Вы научитесь верно его считать и по "
    "нему балансировать линию, расставлять людей и вести её. Наш пример — Рохан, "
    "инженер-планировщик на заводе камер."
)
OUTRO_SCRIPT = (
    "Итак, три вещи на память. Такт — это чистое доступное время, делённое на спрос клиента. "
    "Это нужный вам темп, а не время, которое реально тратит участок. И планируйте с учётом "
    "реальных потерь, таких как простои и выход годных, а не теоретической скорости. Задание "
    "на неделю. Рассчитайте такт для одной из своих линий и сравните его с самым медленным "
    "участком. Отличная работа! Далее — равномерное производство."
)

# One story thread: Rohan's network-camera plant. 7,200 good cameras/day, 1,200 net
# minutes/day over three shifts -> TAKT 10 s; final test 18 s per unit is the constraint.
# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What TAKT Time Is",
        "points": [("Takt: German for beat, or rhythm", "Такт пришёл из немецкого"),
                   ("The pace that meets customer demand", "Это темп"),
                   ("TAKT = net available time ÷ demand", "Разделите чистое")],
        "example": "420 net minutes ÷ 840 cameras = one camera every 30 seconds.",
        "example_cue": "Пусть в смене",
        "script": "Главная идея. Такт пришёл из немецкого: это удар, или ритм. Это темп, в котором нужно "
                  "выпускать изделия под спрос клиента. Формула простая. Разделите чистое доступное время "
                  "на спрос. Пусть в смене четыреста двадцать минут. Клиенту нужно восемьсот сорок камер. "
                  "Это одна камера каждые тридцать секунд. Столько ли реально тратит оператор? Нет.",
    },
    {
        "key": "p02", "num": 2, "title": "Why TAKT Matters",
        "points": [("Links your customer to the shop floor", "Такт связывает клиента"),
                   ("No shared pace → overproduction, WIP", "Без общего темпа"),
                   ("Plan staffing, balance work, pace materials", "Такт помогает планировать")],
        "example": "Rohan's assembly built 1,000 cameras ahead of test. Utilization looked great; the trucks "
                   "still left late.",
        "example_cue": "Его сборка обогнала",
        "script": "Такт связывает клиента с цехом. Без общего темпа первые участки делают лишнее, и растёт "
                  "незавершённое производство. Дефицит скрыт, а отгрузка превращается в аврал. Именно так "
                  "было у Рохана. Его сборка обогнала тест на тысячу камер. Загрузка выглядела отлично. Но "
                  "грузовики всё равно уходили поздно. Такт помогает планировать людей, балансировать "
                  "работу и задавать темп материалам. Но сначала нужны верные цифры. С чего начать?",
    },
    {
        "key": "p03", "num": 3, "title": "Net Available Time",
        "points": [("Start with shift length", "Возьмите длительность смены"),
                   ("Subtract planned breaks, meetings, cleaning", "Затем вычтите плановые"),
                   ("Don't subtract random downtime here", "случайные простои здесь не вычитайте"),
                   ("Write down your assumptions", "записывайте допущения")],
        "example": "480 min shift − breaks − a short meeting = 420 net minutes.",
        "example_cue": "Восьмичасовая смена",
        "script": "Начните с чистого доступного времени. Возьмите длительность смены. Затем вычтите "
                  "плановые перерывы, совещания и плановую уборку. Восьмичасовая смена — это четыреста "
                  "восемьдесят минут. Минус перерывы и короткое совещание — получится четыреста двадцать. "
                  "Но случайные простои здесь не вычитайте. Это потери, их учитывают при проверке мощности. "
                  "Будьте последовательны и записывайте допущения. А вторая половина формулы?",
    },
    {
        "key": "p04", "num": 4, "title": "Customer Demand",
        "points": [("Demand and time: same period", "Спрос должен охватывать"),
                   ("Good units needed, not units started", "Считайте годные изделия"),
                   ("Mixed models: check each one", "На линии с разными моделями"),
                   ("Recalculate when demand or shifts change", "пересчитывайте при любом")],
        "example": "Daily demand with one shift's time = nonsense.",
        "example_cue": "Дневной спрос со временем",
        "script": "Спрос должен охватывать тот же период, что и время. Берёте дневной спрос — берите и "
                  "дневное чистое время. Дневной спрос со временем одной смены даёт чепуху. Считайте годные "
                  "изделия, нужные клиенту, а не запущенные. На линии с разными моделями общий такт — "
                  "ориентир. Но каждой модели нужна своя проверка мощности. И пересчитывайте при любом "
                  "изменении спроса или смен. Так чем такт отличается от времени цикла?",
    },
    {
        "key": "p05", "num": 5, "title": "TAKT vs Cycle vs Lead Time",
        "points": [("TAKT: the pace you need", "Такт — это нужный вам темп"),
                   ("Cycle time: what a station takes", "Время цикла"),
                   ("Lead time: the whole journey", "Время выполнения заказа"),
                   ("Cycle > TAKT = can't keep up", "Если время цикла")],
        "example": "One of Rohan's lines: final test 38 s vs TAKT 30 s. It needed improvement, or a second "
                   "tester.",
        "example_cue": "На одной из линий Рохана",
        "script": "Вот самая частая путаница. Такт — это нужный вам темп. Время цикла — сколько реально "
                  "тратит участок, по замерам в цехе. Время выполнения заказа — весь путь, включая ожидание "
                  "и перемещение. Если время цикла дольше такта, участок не успевает. На одной из линий "
                  "Рохана финальный тест занимал тридцать восемь секунд при такте тридцать. Нужно было "
                  "улучшение или второй тестер. Всегда сначала задайте точки начала и конца.",
    },
    {
        "key": "p06", "num": 6, "title": "Pitch, UPH and UPPH",
        "points": [("UPH: the hourly rate you need", "Выпуск в час"),
                   ("Pitch: time to fill one pack", "Питч — время"),
                   ("UPPH: good output per person-hour", "UPPH — годный выпуск"),
                   ("Theory isn't output", "теория — не выпуск")],
        "example": "TAKT 24 s → 150 units an hour. Pack of 20 → a pitch of 8 minutes.",
        "example_cue": "При такте",
        "script": "Такт связан с другими полезными цифрами. Выпуск в час, или UPH, — нужная часовая норма. "
                  "Питч — время на заполнение одной стандартной упаковки. При такте двадцать четыре секунды "
                  "нужно сто пятьдесят изделий в час. Упаковка на двадцать штук даёт питч восемь минут. "
                  "UPPH — годный выпуск на человеко-час. Но помните: теория — не выпуск. Реальный выпуск "
                  "зависит от времени работы и выхода годных. Как же балансировать работу?",
    },
    {
        "key": "p07", "num": 7, "title": "Balancing with Yamazumi",
        "points": [("Time each work element", "Разбейте работу"),
                   ("Stack each operator's work as a bar", "Сложите работу каждого оператора"),
                   ("Draw the TAKT line across", "Затем проведите поперёк линию такта"),
                   ("Move or redesign within safety & skill", "Значит, переносите или меняйте")],
        "example": "TAKT 40 s: Operator A has 52 s of work, Operator B only 25 s.",
        "example_cue": "В одной из ячеек Рохана",
        "script": "Нужна диаграмма ямадзуми. Разбейте работу на повторяемые элементы и замерьте. Сложите "
                  "работу каждого оператора в столбик. Затем проведите поперёк линию такта. Столбик выше "
                  "линии — перегрузка. В одной из ячеек Рохана такт был сорок секунд. У оператора A — "
                  "пятьдесят две секунды. У оператора B — всего двадцать пять. Значит, переносите или "
                  "меняйте задачи с учётом безопасности и навыков. Сколько нужно людей?",
    },
    {
        "key": "p08", "num": 8, "title": "Minimum Operators",
        "points": [("Work content ÷ TAKT, round up", "Разделите общий объём ручной"),
                   ("A starting point only", "считайте это отправной точкой"),
                   ("Use a stable time study", "Берите устойчивый хронометраж")],
        "example": "310 s of work ÷ 40 s TAKT = 7.75 → at least 8 operators.",
        "example_cue": "В ячейке Рохана было",
        "script": "Вот быстрая оценка. Разделите общий объём ручной работы на такт и округлите вверх. В "
                  "ячейке Рохана было триста десять секунд работы на камеру. При такте сорок это семь целых "
                  "семьдесят пять сотых. Значит, нужно минимум восемь операторов. Но считайте это отправной "
                  "точкой. Важны ходьба, пополнение, проверки качества и уровень навыков. Берите устойчивый "
                  "хронометраж, а не один лучший цикл. Что ограничивает ваш выпуск?",
    },
    {
        "key": "p09", "num": 9, "title": "Bottlenecks & Parallel Stations",
        "points": [("The bottleneck limits good output", "Это шаг, который ограничивает"),
                   ("Capacity = 3,600 ÷ cycle time", "Часовая мощность участка"),
                   ("Apply uptime and first pass yield", "Учтите время работы"),
                   ("Evidence before buying a machine", "Проверьте факты")],
        "example": "Two testers at 50 s = 144 attempts an hour → about 127 good units after uptime and "
                   "yield.",
        "example_cue": "Два тестера по пятьдесят",
        "script": "Узкое место. Это шаг, который ограничивает годный выпуск. Часовая мощность участка — три "
                  "тысячи шестьсот секунд, делённые на его время цикла. Два тестера по пятьдесят секунд "
                  "дают сто сорок четыре попытки в час. Но тестеры останавливаются, а часть изделий "
                  "бракуется. Учтите время работы и выход с первого раза — получится около ста двадцати "
                  "семи годных. Проверьте факты, прежде чем покупать ещё машину. А как быть с разными "
                  "моделями?",
    },
    {
        "key": "p10", "num": 10, "title": "Mixed Models & Heijunka",
        "points": [("One TAKT doesn't fit every model", "Один такт"),
                   ("Check each model's station times", "Поэтому проверяйте время"),
                   ("Heijunka: level volume and mix", "Применяйте хэйдзунку"),
                   ("SMED: cut changeover losses", "применяйте SMED")],
        "example": "60% Model A, 40% Model B with a longer test: schedule all the Bs together and test "
                   "drowns.",
        "example_cue": "Пусть шестьдесят процентов",
        "script": "Один такт не гарантирует, что подойдут все модели. Пусть шестьдесят процентов спроса "
                  "Рохана — модель A, а сорок процентов — модель B. B нужен тест дольше. Если план ставит "
                  "все B подряд, тест тонет, хотя в среднем всё хорошо. Поэтому проверяйте время участков "
                  "по моделям. Применяйте хэйдзунку, чтобы выровнять объём и микс. И применяйте SMED, чтобы "
                  "сократить потери на переходах. А материалы?",
    },
    {
        "key": "p11", "num": 11, "title": "Material Flow & Kanban",
        "points": [("TAKT sets the material rhythm", "Такт задаёт ритм"),
                   ("Kanban: lead time, container size", "Количество канбан"),
                   ("WIP limits between processes", "Ставьте лимиты"),
                   ("Don't release work just to stay busy", "Не запускайте новые заказы")],
        "example": "TAKT 30 s, tote of 40 → lasts 20 minutes; replenishment must beat that.",
        "example_cue": "При такте тридцать секунд",
        "script": "Такт задаёт ритм и материалам. При такте тридцать секунд тара на сорок деталей уходит за "
                  "двадцать минут. Пополнение должно прийти раньше, чем она опустеет, с запасом на "
                  "колебания. Количество канбан зависит также от времени выполнения заказа и размера тары. "
                  "Ставьте лимиты незавершённого производства между процессами. И жёсткое правило. Не "
                  "запускайте новые заказы ради загрузки участков. Как же вести день?",
    },
    {
        "key": "p12", "num": 12, "title": "Hourly Plan vs Actual",
        "points": [("Planned = net seconds ÷ TAKT", "План в штуках"),
                   ("Compare actual with plan", "Пусть вы сделали"),
                   ("Record why: downtime, rejects, material", "Теперь запишите причину"),
                   ("Don't blame operator speed", "Не списывайте каждую нехватку")],
        "example": "TAKT 30 s → 120 planned an hour. Made 108 = 90%, a gap of 12.",
        "example_cue": "При такте тридцать секунд",
        "script": "Ведите почасовую доску «план — факт». План в штуках — чистые секунды часа, делённые на "
                  "такт. При такте тридцать секунд план — сто двадцать годных камер. Пусть вы сделали сто "
                  "восемь. Это девяносто процентов, отставание двенадцать. Теперь запишите причину. "
                  "Простой, брак, материал или люди. Не списывайте каждую нехватку на скорость оператора. "
                  "Готовы к полному случаю Рохана?",
    },
    {
        "key": "p13", "num": 13, "title": "Case Study: Camera Plant",
        "points": [("7,200 good cameras a day, 1,200 net min", "Завод Рохана должен отгружать"),
                   ("TAKT = 10 seconds", "Значит, такт — десять секунд"),
                   ("Test takes 18 s — the constraint", "Но тест занимает"),
                   ("Two testers ≈ 353 good/hour vs 360", "Два тестера на бумаге")],
        "example": "2 testers = 400 attempts/hour on paper → ≈ 353 good with real uptime and yield. Target: "
                   "360.",
        "example_cue": "С реальным временем работы",
        "script": "Завод Рохана должен отгружать семь тысяч двести годных камер в день. У него тысяча "
                  "двести чистых минут на три смены. Значит, такт — десять секунд. Участки линз и сборки "
                  "работают быстрее. Но тест занимает восемнадцать секунд. Два тестера на бумаге дают "
                  "четыреста попыток в час. С реальным временем работы и выходом годных это около трёхсот "
                  "пятидесяти трёх. Цель — триста шестьдесят. Что бы вы сделали?",
    },
    {
        "key": "p14", "num": 14, "title": "Common Mistakes",
        "points": [("DO use approved demand & net time", "Берите утверждённый спрос"),
                   ("DO update TAKT when things change", "Обновляйте такт"),
                   ("DON'T confuse it with cycle time", "Не путайте его"),
                   ("DON'T skip tests, steps or breaks", "никогда не гонитесь за скоростью, пропуская тесты, шаги SOP")],
        "example": "Rohan improved tester uptime and trimmed the test cycle before buying a third tester.",
        "example_cue": "Рохан поднял время работы",
        "script": "Рохан поднял время работы тестера и сократил цикл теста, прежде чем покупать третий. "
                  "Теперь о частых ошибках. Берите утверждённый спрос и верное чистое время. Обновляйте "
                  "такт при изменении спроса или смен. Не путайте его с временем цикла. Не берите полные "
                  "часы смены. И никогда не гонитесь за скоростью, пропуская тесты, шаги SOP или перерывы. "
                  "Объяснят ли ваши руководители цифры за тактом на доске?",
    },
    {
        "key": "p15", "num": 15, "title": "90-Day Roadmap",
        "points": [("Days 1–30: demand, net time, cycle times", "За первые тридцать дней"),
                   ("Days 31–60: Yamazumi, hourly boards", "За следующие тридцать"),
                   ("Days 61–90: verify output & yield, scale", "За последние тридцать"),
                   ("Aim: reliable good output", "Помните о цели")],
        "example": "Reliable good output at the customer's pace — not keeping every station busy.",
        "example_cue": "Это надёжный годный выпуск",
        "script": "Начните с одной типичной линии. За первые тридцать дней соберите спрос, чистое время и "
                  "реальное время цикла и опишите текущий баланс. За следующие тридцать опробуйте ямадзуми, "
                  "стандартную работу и почасовые доски. Займитесь узким местом. За последние тридцать "
                  "проверьте выпуск и выход годных, обучите дублёров и масштабируйте. Помните о цели. Это "
                  "надёжный годный выпуск в темпе клиента. А не загрузка каждого участка.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Takt = beat", "icon": "wave", "with": 0}, {"label": "The pace demand sets", "icon": "clock", "with": 1},
        {"label": "Net time ÷ demand", "icon": "count", "with": 2}],
        "then": {"type": "stat", "value": 30, "suffix": " s", "icon": "camera", "label": "one camera every 30 seconds",
                 "unit": "420 net minutes ÷ 840 cameras", "with": "example"}},
    "p02": {"type": "versus", "items": [
        {"label": "1,000 built ahead of test", "sub": "Busy stations, late trucks", "icon": "stack", "with": "example"},
        {"label": "One shared pace", "sub": "Staffing, balance, materials", "icon": "clock", "with": 2}]},
    "p03": {"type": "flow", "items": [
        {"label": "480 min shift", "icon": "clock", "with": 0},
        {"label": "− breaks, meeting, cleaning", "icon": "calendar", "with": 1},
        {"label": "= 420 net minutes", "sub": "Random downtime is not taken off here", "icon": "check", "tone": "good", "with": "example"}]},
    "p04": {"type": "versus", "items": [
        {"label": "Daily demand ÷ one shift", "sub": "Gives nonsense", "icon": "cross", "with": "example"},
        {"label": "Same period for both", "sub": "Good units, not units started", "icon": "calendar", "with": 0}]},
    "p05": {"type": "icons", "items": [
        {"label": "TAKT", "sub": "The pace you need", "icon": "clock", "with": 0},
        {"label": "Cycle time", "sub": "What a station takes", "icon": "gear", "with": 1},
        {"label": "Lead time", "sub": "The whole journey", "icon": "sequence", "with": 2}],
        "then": {"type": "bars", "label": "", "note": "Test can't keep up: improve it, or add a tester", "unit": "seconds per camera", "with": "example", "items": [
            {"label": "TAKT", "value": 30, "tone": "good", "with": "example"},
            {"label": "Final test", "value": 38, "tone": "bad", "with": "example"}]}},
    "p06": {"type": "icons", "items": [
        {"label": "UPH", "sub": "Hourly rate needed", "icon": "chartUp", "with": 0},
        {"label": "Pitch", "sub": "Time to fill a pack", "icon": "box", "with": 1},
        {"label": "UPPH", "sub": "Good output per person-hour", "icon": "person", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "TAKT 24 s", "icon": "clock", "with": "example"},
            {"label": "= 150 units an hour", "icon": "chartUp", "with": "example"},
            {"label": "Pack of 20 = pitch of 8 min", "icon": "box", "tone": "good", "with": "example"}]}},
    "p07": {"type": "icons", "items": [
        {"label": "Time each element", "icon": "clock"}, {"label": "Stack each operator", "icon": "stack"},
        {"label": "Draw the TAKT line", "icon": "sequence"}, {"label": "Move work, safely", "icon": "person"}],
        "then": {"type": "bars", "label": "TAKT", "value": 40, "suffix": " s", "note": "A is overloaded", "unit": "seconds of work per operator", "with": "example", "items": [
            {"label": "Operator A", "value": 52, "tone": "bad", "with": "example"},
            {"label": "Operator B", "value": 25, "with": "example"}]}},
    "p08": {"type": "icons", "items": [
        {"label": "Work ÷ TAKT, round up", "icon": "count", "with": 0},
        {"label": "A starting point", "icon": "sequence", "with": 1},
        {"label": "Stable time study", "icon": "clock", "with": 2}],
        "then": {"type": "stat", "value": 8, "icon": "person", "label": "operators, at least",
                 "unit": "310 s of work ÷ 40 s TAKT = 7.75, rounded up", "with": "example"}},
    "p09": {"type": "icons", "items": [
        {"label": "The bottleneck", "icon": "warning", "tone": "bad"}, {"label": "3,600 ÷ cycle time", "icon": "count"},
        {"label": "Uptime × yield", "icon": "chartUp"}, {"label": "Evidence first", "icon": "search"}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "2 testers at 50 s", "icon": "test", "with": "example"},
            {"label": "144 attempts an hour", "icon": "count", "with": "example"},
            {"label": "≈ 127 good after uptime, yield", "icon": "check", "tone": "good", "with": "example"}]}},
    "p10": {"type": "versus", "items": [
        {"label": "All the Bs together", "sub": "Test drowns", "icon": "stack", "with": "example"},
        {"label": "Level the mix", "sub": "Heijunka + SMED", "icon": "sequence", "with": 2}]},
    "p11": {"type": "stat", "value": 20, "suffix": " min", "icon": "box", "label": "a tote of 40 parts lasts",
            "unit": "at a 30 s TAKT: replenishment must beat it", "with": "example"},
    "p12": {"type": "bars", "label": "", "note": "90%: a gap of 12. Record why.", "unit": "good cameras in one hour, TAKT 30 s", "items": [
        {"label": "Planned", "value": 120, "with": "example"},
        {"label": "Made", "value": 108, "tone": "bad", "with": "example"}]},
    "p13": {"type": "stat", "value": 10, "suffix": " s", "icon": "clock", "label": "TAKT for 7,200 good cameras a day",
            "unit": "1,200 net minutes ÷ 7,200 cameras", "with": 1,
            "then": {"type": "bars", "label": "Target", "value": 360, "unit": "good cameras an hour, two testers", "with": 3, "items": [
                {"label": "On paper", "value": 400, "with": 3},
                {"label": "Real", "value": 353, "tone": "bad", "with": 3}]}},
    "p14": {"type": "icons", "items": [
        {"label": "Approved demand + net time", "icon": "check", "tone": "good"},
        {"label": "Update when things change", "icon": "sequence", "tone": "good"},
        {"label": "Not cycle time", "icon": "cross", "tone": "bad"},
        {"label": "Never skip tests or breaks", "icon": "warning", "tone": "bad"}]},
    "p15": {"type": "timeline", "items": [
        {"label": "Demand, net time, cycle times", "sub": "Days 1–30", "icon": "clipboard", "with": 0},
        {"label": "Yamazumi, hourly boards", "sub": "31–60", "icon": "stack", "with": 1},
        {"label": "Verify output and yield, scale", "sub": "61–90", "icon": "chartUp", "with": 2}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "A shift has 25,200 net seconds and the customer needs 840 units. What is the TAKT time?",
        "options": ["20 seconds", "30 seconds", "40 seconds"],
        "correct": 1,
        "explanation": "TAKT = net available time ÷ demand = 25,200 ÷ 840 = 30 seconds per unit.",
        "q_script": "Быстрая проверка. В смене двадцать пять тысяч двести чистых секунд. Клиенту нужно "
                    "восемьсот сорок изделий. Каково время такта? Подумайте несколько секунд.",
        "a_script": "Тридцать секунд. Такт — чистое доступное время, делённое на спрос. Изделие каждые "
                    "тридцать секунд.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "Final test takes 38 s per unit, but TAKT is 30 s. A manager says: \"Tell the testers to "
                    "go faster.\" What should the team do FIRST?",
        "options": ["Skip part of the test to save time", "Analyze the test station's losses and capacity",
                    "Build extra stock upstream", "Recalculate TAKT using gross shift time"],
        "correct": 1,
        "explanation": "A cycle time above TAKT is a capacity problem. Study the station's losses, cycle and "
                       "uptime, then improve or add verified capacity. Skipping tests or hiding it with stock "
                       "creates new problems.",
        "q_script": "Ещё один, и это ситуация. Финальный тест занимает тридцать восемь секунд, а такт — "
                    "тридцать. Менеджер говорит: пусть тестеры работают быстрее. Что команде сделать сначала? "
                    "Подумайте.",
        "a_script": "Сначала изучите участок теста: потери, цикл и время работы. Затем улучшите его или "
                    "добавьте проверенную мощность. Пропуск тестов или запасы лишь создают новые проблемы.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
