"""burn_down_chart in Russian, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Russian neural female voice (ru-RU-SvetlanaNeural).

  bash tools/build_hindi.sh burn_down_chart_ru --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "bd_ru"
NAME = "burn_down_chart_ru"
LANG = "ru"
VOICE = "ru-RU-SvetlanaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Russian script for the voice. Longest first.
SPOKEN = {
    "Cycle Time Study": "сайкл тайм стади",
    "Burn Down Chart": "бёрн-даун чарт",
    "Kaizen": "кайдзен",
    "RF": "ар-эф",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "В прошлом месяце грузовик уехал без восьмидесяти роутеров. Никто этого не ожидал до "
    "вечера пятницы. Знакомо? Тема урока — диаграмма сгорания. Вы увидите, как отслеживать "
    "оставшуюся работу. Вы заметите отставание на второй день, а не на пятый, и успеете "
    "наверстать. Наш пример — Снеха, мастер линии вайфай-роутеров. Она добьётся, чтобы это не "
    "повторилось."
)
OUTRO_SCRIPT = (
    "Итак, запомните три вещи. Сначала рисуйте идеальную линию и никогда не перерисовывайте "
    "её ради красоты. Считайте только действительно готовую и годную работу. А если линия "
    "поднялась выше идеальной, действуйте в тот же день, с ответственным. Ваше задание на "
    "неделю. Выберите одну работу со сроком и нарисуйте её диаграмму сгорания до завтрашней "
    "смены. Отличная работа! Далее вы изучите исследование времени цикла."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What a Burn-Down Shows",
        "points": [("Work left vs time available", "сколько работы осталось"),
                   ("Up: work remaining. Across: time", "Вертикальная ось"),
                   ("The line falls toward zero", "линия должна опускаться")],
        "example": "Sneha's chart: a whiteboard beside the line, visible to every shift.",
        "example_cue": "Снеха рисует свою",
        "script": "Идея такая. Диаграмма сгорания показывает, сколько работы осталось, против имеющегося "
                  "времени. Вертикальная ось — оставшаяся работа. Горизонтальная ось — время. Когда команда "
                  "завершает работу, линия должна опускаться к нулю. Вот и всё. Просто, но мощно. Снеха "
                  "рисует свою на доске у линии, чтобы её видела каждая смена. Почему же Лин так любит "
                  "такую простую диаграмму?",
    },
    {
        "key": "p02", "num": 2, "title": "Why Lean Uses It",
        "points": [("A target becomes a visible path", "превращает цель в видимый путь"),
                   ("See a gap while it's small", "Вы видите разрыв"),
                   ("Focus on the constraint", "направить людей")],
        "example": "Last month: only a due date. The gap showed up on Friday afternoon.",
        "example_cue": "В прошлом месяце у Снехи",
        "script": "Потому что она превращает цель в видимый путь. Один только срок ничего не говорит, пока "
                  "его не сорвут. Диаграмма сгорания каждый день показывает, идёте ли вы по плану. Вы "
                  "видите разрыв, пока он ещё мал. И можете направить людей на то одно ограничение, которое "
                  "мешает закрытию. В прошлом месяце у Снехи был только срок. Разрыв она нашла в пятницу. "
                  "Сколько стоили бы вам два лишних дня?",
    },
    {
        "key": "p03", "num": 3, "title": "What It's For",
        "points": [("Remaining work visible to everyone", "делает оставшуюся работу видимой"),
                   ("Actual progress vs required pace", "Она сравнивает реальный прогресс"),
                   ("Catch delays early", "Она рано ловит задержки"),
                   ("Recovery backed by facts", "подкрепляет ваши меры")],
        "example": "The goal: every planned unit reaches zero by the due date.",
        "example_cue": "Цель проста",
        "script": "Что же на самом деле даёт диаграмма сгорания? Она делает оставшуюся работу видимой всей "
                  "команде, а не только планировщику. Она сравнивает реальный прогресс с нужным темпом. Она "
                  "рано ловит задержки, пока наверстать ещё дёшево. И подкрепляет ваши меры фактами, а не "
                  "ощущениями. Цель проста. Каждая плановая единица доходит до нуля к сроку. Посмотрим, что "
                  "есть на диаграмме.",
    },
    {
        "key": "p04", "num": 4, "title": "The Five Elements",
        "points": [("Axes: work remaining, time", "Вертикальная ось"),
                   ("Ideal line: the pace you need", "Идеальная линия"),
                   ("Actual line: what really happened", "Фактическая линия"),
                   ("Gap: actual minus ideal", "разрыв — это")],
        "example": "Sneha tracks routers still waiting to finish, day by day.",
        "example_cue": "Снеха считает роутеры",
        "script": "У диаграммы сгорания пять частей. Вертикальная ось — оставшаяся работа: штуки, дефекты, "
                  "действия или часы. Горизонтальная ось — время: смены, дни или недели. Идеальная линия — "
                  "нужный вам темп. Фактическая линия — то, что было на деле. А разрыв — это расстояние "
                  "между ними. Снеха считает роутеры, ещё не завершённые, день за днём. Какую единицу вы бы "
                  "считали на своей линии?",
    },
    {
        "key": "p05", "num": 5, "title": "Sneha's Challenge",
        "points": [("1,000 routers in work in progress", "Тысяча роутеров"),
                   ("5 working days to the truck", "Грузовик уходит"),
                   ("Remaining = planned − completed", "Оставшаяся работа равна")],
        "example": "Day 0: nothing completed, 1,000 routers remaining.",
        "example_cue": "В день ноль",
        "script": "Вот задача Снехи в этом месяце. Тысяча роутеров застряла в незавершённом производстве. "
                  "Им ещё нужны финальный тест и упаковка, и считаются только годные. Грузовик уходит через "
                  "пять рабочих дней. Расчёт начинается просто. Оставшаяся работа равна всей плановой "
                  "работе минус уже сделанное. В день ноль ничего не сделано, и осталась вся тысяча. "
                  "Угадаете, какой темп нужен ей в день?",
    },
    {
        "key": "p06", "num": 6, "title": "The Ideal Burn Rate",
        "points": [("Rate = total work ÷ periods", "вся работа, делённая"),
                   ("1,000 ÷ 5 = 200 a day", "Двести в день"),
                   ("Draw it first, never redraw it", "Рисуйте её до")],
        "example": "Ideal line: 1,000 → 800 → 600 → 400 → 200 → 0",
        "example_cue": "Её идеальная линия",
        "script": "Идеальный темп сгорания — это вся работа, делённая на имеющиеся периоды. Для Снехи это "
                  "тысяча роутеров за пять дней. Двести в день. Её идеальная линия падает до нуля пятью "
                  "равными шагами. Эта прямая — её план. Рисуйте её до начала работы и никогда не "
                  "перерисовывайте ради красоты. Сдвинете план — спрячете разрыв. Так что же было через два "
                  "дня?",
    },
    {
        "key": "p07", "num": 7, "title": "Day Two: Finding the Gap",
        "points": [("Completed: 320", "Команда завершила"),
                   ("Remaining: 680. Ideal: 600", "Значит, осталось шестьсот восемьдесят"),
                   ("Gap: 80 behind plan", "Разрыв —"),
                   ("Three days to recover, quality intact", "У неё три дня")],
        "example": "Spotted on Tuesday, not Friday.",
        "example_cue": "она знает это во вторник",
        "script": "В конце второго дня Снеха обновляет диаграмму. Команда завершила триста двадцать "
                  "роутеров. Значит, осталось шестьсот восемьдесят. Но по идеальной линии должно остаться "
                  "шестьсот. Разрыв — восемьдесят роутеров отставания от плана. Это катастрофа? Нет, но это "
                  "сигнал. У неё три дня, чтобы наверстать, не жертвуя качеством. И она знает это во "
                  "вторник, а не в пятницу.",
    },
    {
        "key": "p08", "num": 8, "title": "Reading the Lines",
        "points": [("Above ideal: behind. Find the constraint", "фактическая линия выше"),
                   ("Below ideal: ahead. Confirm quality", "Если она ниже"),
                   ("Ahead with bad units isn't ahead", "Опережение с плохими")],
        "example": "Sneha's line sits above the ideal. What's stopping routers from finishing?",
        "example_cue": "Линия Снехи была выше",
        "script": "Как же читать линии? Если фактическая линия выше идеальной, работы осталось больше "
                  "плана. Найдите ограничение и назначьте меру. Если она ниже, вы опережаете. Отлично, но "
                  "проверьте качество и держите темп. Опережение с плохими изделиями — вовсе не опережение. "
                  "Линия Снехи была выше. Вопрос был простым. Что мешает роутерам завершиться? Что бы вы "
                  "проверили первым?",
    },
    {
        "key": "p09", "num": 9, "title": "Flat Lines & Reaching Zero",
        "points": [("Flat line: nothing closed", "Плоская линия значит"),
                   ("Check stoppage, owner, data", "Проверьте остановку"),
                   ("At zero: verify, then close", "когда линия дошла до нуля")],
        "example": "Wednesday: Sneha's line went flat for a whole shift.",
        "example_cue": "В среду",
        "script": "Важны ещё два шаблона. Плоская линия значит, что ничего не закрыто. Либо работа встала, "
                  "либо диаграмму никто не обновил. Иногда и то, и другое. Проверьте остановку, "
                  "ответственного и данные. А когда линия дошла до нуля? Не просто празднуйте. Убедитесь, "
                  "что каждая единица отвечает критериям приёмки, и официально закройте. В среду линия "
                  "Снехи была плоской целую смену. Угадаете почему?",
    },
    {
        "key": "p10", "num": 10, "title": "The Daily Review",
        "points": [("Update and compare", "Обновите: запишите"),
                   ("Explain the main cause", "Объясните главную причину"),
                   ("Act: an owner and a due time", "Действуйте, с ответственным"),
                   ("Confirm at the next update", "Затем подтвердите")],
        "example": "Sneha runs the review in 10 minutes, at the start of every shift.",
        "example_cue": "Снеха делает это",
        "script": "Прежде чем узнать, вот привычка, которая это ловит. Диаграмма помогает, только если "
                  "разбирать её одинаково каждый день. Обновите: запишите сделанное и пересчитайте остаток. "
                  "Сравните факт с идеалом. Объясните главную причину плохого разрыва. Действуйте, с "
                  "ответственным и сроком. Затем подтвердите при следующем обновлении, что линия "
                  "выправляется. Снеха делает это за десять минут в начале каждой смены. А вы смогли бы?",
    },
    {
        "key": "p11", "num": 11, "title": "Sneha's Recovery",
        "points": [("Constraint: one RF tester down", "Один RF-тестовый стенд"),
                   ("Second tester, priority staffing", "Техник запустил"),
                   ("One named owner updates the chart", "Она назначила одного ответственного")],
        "example": "Friday: zero routers remaining, a few hours before the truck.",
        "example_cue": "К пятнице",
        "script": "Вот что значила плоская линия в среду. Один RF-тестовый стенд стоял на калибровке. Перед "
                  "ним скопились роутеры. И диаграмму никто не обновлял, потому что никого не назначили. "
                  "Снеха исправила и то, и другое. Техник запустил второй тестер, а на тест поставили "
                  "больше людей. Она назначила одного ответственного обновлять диаграмму в фиксированное "
                  "время. К пятнице линия коснулась нуля, за несколько часов до грузовика. Где ещё вы могли "
                  "бы это применить?",
    },
    {
        "key": "p12", "num": 12, "title": "Where to Use It",
        "points": [("A clear start, a clear finish, a deadline", "когда у работы есть"),
                   ("Production: work in progress, recovery", "Убрать незавершёнку"),
                   ("Quality: critical defects to zero", "Закрыть каждый критический"),
                   ("Maintenance and kaizen actions", "Завершить открытые задачи")],
        "example": "Sneha's quality team now burns down open defects to zero before shipment.",
        "example_cue": "Команда качества Снехи",
        "script": "Диаграмма сгорания нужна не только производству. Применяйте её, когда у работы есть "
                  "чёткий начальный объём, чёткий финиш и срок. Убрать незавершёнку перед переналадкой. "
                  "Наверстать недовыпуск до отсечки отгрузки. Закрыть каждый критический дефект до "
                  "отправки. Завершить открытые задачи ТО или кайдзен до проверки. Команда качества Снехи "
                  "теперь так же сжигает открытые дефекты. Что на этой неделе имеет срок в вашем цехе?",
    },
    {
        "key": "p13", "num": 13, "title": "Honest Data",
        "points": [("One unit, a frozen starting quantity", "Используйте одну единицу"),
                   ("Define “complete” before you start", "Точно определите"),
                   ("Count only good output", "считайте только годный выпуск")],
        "example": "Routers waiting for retest: not counted as complete.",
        "example_cue": "В четверг",
        "script": "Диаграмма честна настолько, насколько честны данные. Используйте одну единицу измерения "
                  "от начала до конца. Заморозьте начальный объём, если не утверждено изменение объёма "
                  "работ. Точно определите, когда что-то считается готовым. И считайте только годный "
                  "выпуск. В четверг команда Снехи хотела посчитать роутеры, ждущие повторного теста. Она "
                  "отказала. Наполовину сделанное — не сделано, и забракованное — тоже. Вы бы их посчитали?",
    },
    {
        "key": "p14", "num": 14, "title": "Common Mistakes",
        "points": [("Changing the starting quantity", "Изменение начального объёма"),
                   ("Late or irregular updates", "Поздние обновления"),
                   ("Counting partial or rejected units", "Учёт частичной работы"),
                   ("A chart with no actions", "диаграмма без действий")],
        "example": "Sneha logs approved scope changes in a separate box beside her chart.",
        "example_cue": "Снеха записывает утверждённые",
        "script": "Остерегайтесь частых ошибок. Изменение начального объёма прячет исходный разрыв. Поздние "
                  "обновления значат, что вы реагируете, когда задержка уже выросла. Учёт частичной работы "
                  "или брака делает прогресс лучше, чем он есть. А диаграмма без действий — просто отчёт. "
                  "Снеха записывает утверждённые изменения объёма в отдельной рамке рядом с диаграммой. "
                  "Исходный разрыв остаётся виден. Какую ошибку вы уже встречали?",
    },
    {
        "key": "p15", "num": 15, "title": "Strengths, Limits & Checklist",
        "points": [("Simple, fast, an early warning", "Диаграмма сгорания проста"),
                   ("Won't find the root cause by itself", "сама она не объяснит"),
                   ("Define, confirm, calculate, name an owner", "Вот ваш чек-лист"),
                   ("Update, act, close only at zero", "Затем обновляйте")],
        "example": "Sneha pins this checklist beside every new chart.",
        "example_cue": "Снеха крепит этот",
        "script": "Итак, каков вердикт? Диаграмма сгорания проста, быстро читается и предупреждает до "
                  "срока. Но сама она не объяснит коренную причину. И она зависит от честных и "
                  "своевременных обновлений. Вот ваш чек-лист. Определите работу и что значит «готово». "
                  "Подтвердите начальный объём и дату. Рассчитайте идеальный темп и назначьте "
                  "ответственного. Затем обновляйте, действуйте и закрывайте только на нуле. Снеха крепит "
                  "этот чек-лист рядом с каждой новой диаграммой.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Work left", "icon": "stack", "with": 0},
        {"label": "Time available", "icon": "clock", "with": 1},
        {"label": "Falls to zero", "icon": "chartDown", "tone": "good", "with": 2}]},
    "p02": {"type": "versus", "items": [
        {"label": "Only a due date", "sub": "Gap found on Friday", "icon": "calendar", "tone": "bad", "with": "example"},
        {"label": "A burn-down", "sub": "Gap seen while it's small", "icon": "chartDown", "tone": "good", "with": 1}]},
    "p03": {"type": "icons", "items": [
        {"label": "Visible to all", "icon": "search", "with": 0},
        {"label": "Actual vs pace", "icon": "scale", "with": 1},
        {"label": "Early warning", "icon": "warning", "with": 2},
        {"label": "Facts, not feelings", "icon": "clipboard", "with": 3}]},
    "p04": {"type": "icons", "items": [
        {"label": "Work remaining", "sub": "Vertical axis", "icon": "stack", "with": 0},
        {"label": "Time", "sub": "Horizontal axis", "icon": "calendar", "with": 0},
        {"label": "Ideal line", "icon": "chartDown", "with": 1},
        {"label": "Actual line", "icon": "pin", "with": 2},
        {"label": "Gap", "icon": "scale", "tone": "bad", "with": 3}]},
    "p05": {"type": "stat", "value": 1000, "icon": "box", "label": "routers in work in progress",
            "unit": "5 working days to the truck", "with": 0},
    "p06": {"type": "bars", "label": "", "note": "Ideal line: 200 fewer routers each day", "with": "example", "items": [
        {"label": "Day 0", "value": 1000, "with": "example"},
        {"label": "Day 1", "value": 800, "with": "example"},
        {"label": "Day 2", "value": 600, "with": "example"},
        {"label": "Day 3", "value": 400, "with": "example"},
        {"label": "Day 4", "value": 200, "with": "example"},
        {"label": "Day 5", "value": 0, "tone": "good", "with": "example"}]},
    "p07": {"type": "bars", "label": "", "note": "Routers remaining, end of day 2: 80 behind plan", "items": [
        {"label": "Ideal", "value": 600, "tone": "good", "with": 1},
        {"label": "Actual", "value": 680, "tone": "bad", "with": 1}]},
    "p08": {"type": "versus", "items": [
        {"label": "Above ideal", "sub": "Behind: find the constraint", "icon": "chartUp", "tone": "bad", "with": 0},
        {"label": "Below ideal", "sub": "Ahead: confirm quality", "icon": "chartDown", "tone": "good", "with": 1}]},
    "p09": {"type": "flow", "items": [
        {"label": "Flat line", "sub": "Nothing closed", "icon": "warning", "tone": "bad", "with": 0},
        {"label": "Stoppage? Owner? Data?", "icon": "search", "with": 1},
        {"label": "At zero: verify, close", "icon": "check", "tone": "good", "with": 2}]},
    "p10": {"type": "steps", "items": [
        {"label": "Update", "with": 0}, {"label": "Compare", "with": 0},
        {"label": "Explain", "with": 1}, {"label": "Act", "with": 2},
        {"label": "Confirm", "with": 3}]},
    "p11": {"type": "flow", "items": [
        {"label": "RF tester down", "icon": "test", "tone": "bad", "with": 0},
        {"label": "Second tester online", "icon": "wrench", "with": 1},
        {"label": "One chart owner", "icon": "person", "with": 2}],
        "then": {"type": "stat", "value": 0, "icon": "check", "label": "routers remaining on Friday",
                 "unit": "a few hours before the truck", "with": "example"}},
    "p12": {"type": "icons", "items": [
        {"label": "Work in progress", "icon": "box", "with": 1},
        {"label": "Shortfall recovery", "icon": "chartUp", "with": 1},
        {"label": "Critical defects", "icon": "warning", "with": 2},
        {"label": "Maintenance, kaizen", "icon": "wrench", "with": 3}]},
    "p13": {"type": "icons", "items": [
        {"label": "One unit, frozen start", "icon": "lock", "with": 0},
        {"label": "“Complete” defined", "icon": "clipboard", "with": 1},
        {"label": "Good output only", "icon": "check", "tone": "good", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Waiting for retest", "sub": "Not complete", "icon": "cross", "tone": "bad", "with": "example"},
            {"label": "Passed and packed", "sub": "Counts", "icon": "check", "tone": "good", "with": "example"}]}},
    "p14": {"type": "icons", "items": [
        {"label": "Moved start quantity", "icon": "stack", "tone": "bad", "with": 0},
        {"label": "Late updates", "icon": "clock", "tone": "bad", "with": 1},
        {"label": "Partial or rejected", "icon": "trash", "tone": "bad", "with": 2},
        {"label": "No actions", "icon": "cross", "tone": "bad", "with": 3}]},
    "p15": {"type": "doc", "items": [
        {"label": "Define the work and “complete”", "icon": "clipboard", "with": 2},
        {"label": "Confirm start quantity and date", "icon": "calendar", "with": 2},
        {"label": "Ideal rate, one owner", "icon": "person", "with": 2},
        {"label": "Update, act, close only at zero", "icon": "check", "with": 3}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "800 units must be cleared in 4 days. After day 2, 340 are done. Where is the team?",
        "options": ["60 units ahead of plan", "60 units behind plan", "Exactly on plan"],
        "correct": 1,
        "explanation": "Ideal remaining at day 2 = 800 − 2 × 200 = 400. Actual remaining = 800 − 340 = 460. 460 "
                       "− 400 = 60 behind plan.",
        "q_script": "Быстрая проверка. Восемьсот единиц надо закрыть за четыре дня. После второго дня сделано "
                    "триста сорок. Где команда? Подумайте несколько секунд.",
        "a_script": "Отставание — шестьдесят единиц. Должно остаться четыреста, а осталось четыреста "
                    "шестьдесят. Фактическая линия выше идеальной.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "A defect burn-down has been flat for two days. What should the team check first?",
        "options": ["Nothing: a flat line means things are stable",
                    "Whether work stopped, who owns it, and whether the data was updated",
                    "Redraw the ideal line to match reality"],
        "correct": 1,
        "explanation": "A flat line means nothing closed. Check for a stoppage, the owner and the data. "
                       "Redrawing the ideal line only hides the gap.",
        "q_script": "Ещё один, и это ситуация. Диаграмма сгорания дефектов плоская уже два дня. Что команде "
                    "проверить первым? Подумайте.",
        "a_script": "Проверьте, не встала ли работа, кто ответственный и обновлял ли кто-то данные. "
                    "Перерисовка идеальной линии лишь спрячет разрыв.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
