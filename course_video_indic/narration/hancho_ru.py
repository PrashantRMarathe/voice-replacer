"""hancho in Russian, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Russian neural female voice (ru-RU-SvetlanaNeural).

  bash tools/build_hindi.sh hancho_ru --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "hc_ru"
NAME = "hancho_ru"
LANG = "ru"
VOICE = "ru-RU-SvetlanaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Russian script for the voice. Longest first.
SPOKEN = {
    "Ishikawa": "Исикава",
    "Hancho": "ханчо",
    "Gemba": "гемба",
    "TAKT": "такт",
    "SOP": "эс-о-пи",
    "LED": "светодиод",
    "TV": "ти-ви",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "В прошлом месяце линия целую смену недодавала двадцать телевизоров в час. Никто не "
    "заметил до утреннего отчёта. А тогда потеря уже стала историей. Знакомо? В этом уроке вы "
    "изучите ханчо, лидерство прямо на участке. Вы увидите, как бригадир находит отклонение в "
    "первый час и устраняет его до конца смены. Следим за Сунитой, новым ханчо на линии "
    "LED-телевизоров."
)
OUTRO_SCRIPT = (
    "Итак, три вещи на память. Руководите с гембы, сравнивая стандарт с тем, что происходит "
    "на деле. Делайте каждое отклонение видимым, каждый час, и реагируйте в ту же смену. И "
    "развивайте людей, чтобы линия не зависела от вас. Задание на эту неделю. Напишите свою "
    "стандартную работу лидера на одну смену. Отличная работа! Дальше вы изучите диаграмму "
    "Исикавы."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What a Hancho Is",
        "points": [("Japanese for team leader", "по-японски значит"),
                   ("A leadership system, not a tool", "Это не бланк"),
                   ("Leads where the value is made", "который ведёт людей")],
        "example": "Sunita: twelve operators, one LED TV line, every shift's results.",
        "example_cue": "на линии LED-телевизоров",
        "script": "Ханчо по-японски значит бригадир, или руководитель первой линии. Это не бланк для "
                  "заполнения. Это система лидерства вокруг одного человека, который ведёт людей там, где "
                  "создаётся ценность. Рядом с операторами, процессом и проблемами. Сунита руководит "
                  "двенадцатью операторами на линии LED-телевизоров. Она отвечает за итог каждой смены. Так "
                  "как думает ханчо?",
    },
    {
        "key": "p02", "num": 2, "title": "The Hancho Mindset",
        "points": [("What's the standard? What's actual?", "Каков стандарт"),
                   ("Where's the gap, and why?", "Где отклонение"),
                   ("Act now, then stop it repeating", "Что делаем прямо сейчас")],
        "example": "Sunita keeps these questions on a card in her pocket.",
        "example_cue": "Сунита носит",
        "script": "Ханчо каждый раз задаёт одни и те же вопросы. Каков стандарт? Что происходит на деле? "
                  "Где отклонение и что его вызвало? Что делаем прямо сейчас и что изменить, чтобы это не "
                  "повторилось? Заметьте: ни в одном нет поиска виноватых. Только стандарт, факт, "
                  "отклонение и действие. Сунита носит эти вопросы на карточке в кармане. Зачем линии такая "
                  "роль?",
    },
    {
        "key": "p03", "num": 3, "title": "Why Lines Need a Hancho",
        "points": [("Small gaps grow when leaders are far away", "Когда руководители далеко"),
                   ("Faster response, clear ownership", "Ханчо даёт"),
                   ("Daily kaizen, not just projects", "А улучшения идут")],
        "example": "Last month: a 20-TV-an-hour gap, found the next morning.",
        "example_cue": "Помните прошлое",
        "script": "Когда руководители далеко от процесса, мелкие отклонения растут. Ослабшая оснастка "
                  "становится простоем. Пара дефектов становится жалобой клиента. Ханчо даёт быструю "
                  "реакцию и ясную ответственность в каждой смене. Стандарты соблюдают, потому что кто-то "
                  "проверяет. А улучшения идут каждый день, а не только в спецпроектах. Помните прошлое "
                  "отклонение, найденное утром? За что именно отвечает ханчо?",
    },
    {
        "key": "p04", "num": 4, "title": "What a Hancho Owns",
        "points": [("Safety and quality", "Сначала безопасность"),
                   ("Delivery and cost", "Поставка"),
                   ("People and the process", "И люди")],
        "example": "Sunita's rule: solve it, call support, or escalate. Know which.",
        "example_cue": "Сунита усвоила",
        "script": "Ханчо отвечает за шесть областей. Сначала безопасность, затем качество: защищать "
                  "стандарт и сдерживать дефекты. Поставка: план против факта каждый час. Затраты: меньше "
                  "брака, переделок и простоев. И люди, и процесс: обучение, стандартная работа и "
                  "готовность линии. Сунита усвоила ещё одно. Знать, когда решать самой, когда звать "
                  "помощь, а когда эскалировать. Как начинается её день?",
    },
    {
        "key": "p05", "num": 5, "title": "Before the Shift Starts",
        "points": [("Pre-shift readiness check", "Сначала готовность"),
                   ("A short team briefing", "Потом короткая планёрка"),
                   ("Start-up and first-piece checks", "Затем пусковые проверки")],
        "example": "Today's briefing: a model change to the 43-inch TV at 10 o'clock.",
        "example_cue": "Сегодня на планёрке",
        "script": "День Суниты начинается раньше линии. Сначала готовность. Готовы ли люди, материалы, "
                  "станки, инструменты и документы? Потом короткая планёрка. Цель, сигналы по качеству, "
                  "безопасность и уроки прошлой смены. Затем пусковые проверки, включая первую деталь. "
                  "Сегодня на планёрке главное одно. В десять часов переход на телевизор сорок три дюйма. "
                  "Что дальше, когда линия пошла?",
    },
    {
        "key": "p06", "num": 6, "title": "During and After the Shift",
        "points": [("Hourly plan vs actual", "Каждый час"),
                   ("React to every abnormality", "Она реагирует"),
                   ("Coach at the process", "Она учит"),
                   ("A factual handover", "В конце")],
        "example": "Handover note: open issues, WIP, quality status, actions and owners.",
        "example_cue": "В передаче",
        "script": "Каждый час она сверяет план с фактом. Выпуск, выход годных с первого раза, простои и "
                  "незавершёнку. Она реагирует на каждое отклонение и записывает его. Она учит операторов у "
                  "процесса, а не в переговорной. В конце она передаёт смену с фактами, а не "
                  "воспоминаниями. В передаче открытые вопросы, качество, действия и ответственные. Где она "
                  "проводит больше всего времени?",
    },
    {
        "key": "p07", "num": 7, "title": "Leading at the Gemba",
        "points": [("Watch the real process and product", "Она смотрит"),
                   ("Talk with the operator", "Говорит с оператором"),
                   ("Ask questions, don't just give answers", "И задаёт вопросы")],
        "example": "“What should be happening? What's actually happening? What changed?”",
        "example_cue": "Три её любимых",
        "script": "На гембе, а не за столом. Она смотрит на реальный процесс и реальный продукт. Говорит с "
                  "оператором, который делает работу. Сравнивает фактический метод со стандартом. И задаёт "
                  "вопросы, которые учат думать, а не раздаёт готовые ответы. Три её любимых вопроса "
                  "просты. Что должно происходить? Что происходит на деле? И что изменилось? Какой вы "
                  "спросите первым?",
    },
    {
        "key": "p08", "num": 8, "title": "Leader Standard Work",
        "points": [("Checks by frequency", "перечисляет её проверки"),
                   ("Sequence, cycle time, quality points", "Она проверяет"),
                   ("Latest SOP at every station", "А свежая SOP")],
        "example": "Sunita's list: start of shift, every hour, every model change, end of shift.",
        "example_cue": "Список идёт",
        "script": "Ханчо тоже нужна стандартная работа. Стандартная работа лидера перечисляет её проверки "
                  "по частоте. Она проверяет порядок операций, время цикла против TAKT и точки качества. "
                  "Проверяет, что инструменты и оснастка в порядке. А свежая SOP должна быть на каждом "
                  "посту, и её должны понимать. Список идёт в начале смены, каждый час, при каждой смене "
                  "модели и в конце. Что вошло бы в ваш?",
    },
    {
        "key": "p09", "num": 9, "title": "Visual Management",
        "points": [("Plan vs actual, every hour", "План против факта"),
                   ("Quality, downtime, open actions", "Выход годных"),
                   ("See, react, record, follow up", "Каждая красная цифра")],
        "example": "10 to 11 a.m.: plan 120 TVs, actual 98. Red.",
        "example_cue": "В одиннадцать часов",
        "script": "Сделайте линию понятной с одного взгляда. План против факта каждый час. Выход годных, "
                  "главные дефекты, причины простоев и открытые действия с ответственными. Но доска не "
                  "украшение. Каждая красная цифра требует реакции. Увидеть, отреагировать, записать и "
                  "проконтролировать. В одиннадцать часов доска Суниты покраснела. План: сто двадцать "
                  "телевизоров. Факт: девяносто восемь. Что ей делать сначала?",
    },
    {
        "key": "p10", "num": 10, "title": "Abnormality Response",
        "points": [("Detect, contain, call", "Найдите отклонение"),
                   ("Correct and confirm", "Исправьте процесс"),
                   ("Prevent and share", "Затем предотвратите")],
        "example": "Level 1: team fixes it. Level 2: call support. Level 3: escalate to management.",
        "example_cue": "Есть три уровня",
        "script": "Действуйте по чёткой схеме. Найдите отклонение, сдержите его, чтобы защитить клиента, и "
                  "позовите нужную помощь. Исправьте процесс и подтвердите, что выпуск снова годный. Затем "
                  "предотвратите повтор и поделитесь опытом. Есть три уровня. Первый: команда решает сама. "
                  "Второй: зовите качество, инженеров или ремонт. Третий: риск для безопасности или "
                  "клиента, эскалируйте сразу. Какой уровень у Суниты?",
    },
    {
        "key": "p11", "num": 11, "title": "Sunita's Red Hour",
        "points": [("Output: 98 against 120 an hour", "Выпуск упал"),
                   ("First pass yield: 98.5% to 95.8%", "Выход годных"),
                   ("Work piling up before test", "А перед постом теста")],
        "example": "It started right after the 10 o'clock model change.",
        "example_cue": "Всё началось",
        "script": "Вот что она увидела. Выпуск упал до девяноста восьми телевизоров в час при плане сто "
                  "двадцать. Выход годных упал почти на три пункта. А перед постом теста копилась работа. "
                  "Три цифры, и все идут не туда. Всё началось сразу после смены модели в десять. Вы бы "
                  "пошли сначала к посту теста?",
    },
    {
        "key": "p12", "num": 12, "title": "Contain, Then Go and See",
        "points": [("Hold the suspect TVs", "она задержала"),
                   ("Find the bottleneck station", "нашла узкое место"),
                   ("Compare method with standard", "Сравнила метод")],
        "example": "Station 6: on the new model, the panel cable took a new path, and operators bent it by "
                   "hand.",
        "example_cue": "На шестом посту",
        "script": "Пока нет. Сначала она задержала каждый подозрительный телевизор с десяти часов. Клиент "
                  "защищён. Потом прошла по линии и нашла узкое место перед тестом. Сравнила метод со "
                  "стандартом на каждом посту. На шестом посту кабель панели новой модели шёл иначе. А "
                  "оснастка вела его по-старому. Операторы гнули кабель руками, и часть не садилась. Это "
                  "первый уровень?",
    },
    {
        "key": "p13", "num": 13, "title": "Call, Correct, Confirm",
        "points": [("Level 2: call engineering", "Она позвала инженеров"),
                   ("Correct the fixture, update the SOP", "поправили направляющую кабеля"),
                   ("Confirm over several cycles", "проверила это")],
        "example": "By 1 p.m.: 120 TVs an hour, first pass yield 98.6%.",
        "example_cue": "К часу дня",
        "script": "Это был второй уровень. Она позвала инженеров с фактами, фото и браком. Инженеры "
                  "поправили направляющую кабеля под новую модель, и SOP обновили. Сунита проверила это на "
                  "нескольких циклах, а не на одном хорошем телевизоре. К часу дня линия вернулась к ста "
                  "двадцати в час. Выход годных: девяносто восемь и шесть. Кто позаботился, чтобы знала "
                  "каждая смена?",
    },
    {
        "key": "p14", "num": 14, "title": "Building People",
        "points": [("Explain, show, practice, verify", "Объясните, покажите"),
                   ("Certify critical skills", "Аттестуйте критичные навыки"),
                   ("Cross-train for cover", "Обучайте смежным")],
        "example": "Sunita trained two operators on the new cable routing before the night shift.",
        "example_cue": "Сунита обучила",
        "script": "Ханчо развивает способности, а не зависимость. Ритм обучения прост. Объясните, покажите, "
                  "дайте попробовать, затем проверьте. Аттестуйте критичные навыки до самостоятельной "
                  "работы. Обучайте смежным операциям, чтобы одно отсутствие не остановило линию. И учите "
                  "решать проблемы, а не только работе. Сунита обучила двух операторов новой прокладке "
                  "кабеля до ночной смены. Сможет ли ваша линия работать без вас?",
    },
    {
        "key": "p15", "num": 15, "title": "Measure It, Then Start",
        "points": [("KPIs hourly, daily, weekly", "Выпуск и простои"),
                   ("Audit to coach, not to blame", "Аудит, чтобы учить"),
                   ("A 30-day plan", "Вот план на тридцать дней")],
        "example": "Week 1 roles · week 2 hourly board · week 3 skills · week 4 audit and review.",
        "example_cue": "Вот план на тридцать дней",
        "script": "Измеряйте и результаты, и дисциплину. Выпуск и простои ежечасно, качество ежедневно, "
                  "навыки и кайдзен еженедельно. Зелёная цифра без дисциплины долго не продержится. Аудит, "
                  "чтобы учить команду, а не ловить людей. Вот план на тридцать дней. Неделя один: роли и "
                  "стандартная работа лидера. Неделя два: запуск часовой доски. Неделя три: навыки и "
                  "наставничество. Неделя четыре: аудит и обзор. С какой недели начнёте?",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Team leader", "sub": "班長", "icon": "person", "with": 0},
        {"label": "A system", "icon": "gear", "with": 1},
        {"label": "At the gemba", "icon": "walk", "tone": "good", "with": 2}]},
    "p02": {"type": "steps", "items": [
        {"label": "Standard?", "with": 0}, {"label": "Actual?", "with": 0},
        {"label": "Gap and cause?", "with": 1}, {"label": "Act and prevent", "with": 2}]},
    "p03": {"type": "versus", "items": [
        {"label": "Leader far away", "sub": "Gap found next morning", "icon": "clock", "tone": "bad", "with": 0},
        {"label": "Hancho on the line", "sub": "Gap found this hour", "icon": "person", "tone": "good", "with": 1}]},
    "p04": {"type": "icons", "items": [
        {"label": "Safety", "icon": "shield", "with": 0},
        {"label": "Quality", "icon": "check", "with": 0},
        {"label": "Delivery", "icon": "calendar", "with": 1},
        {"label": "Cost", "icon": "scale", "with": 1},
        {"label": "People", "icon": "person", "with": 2},
        {"label": "Process", "icon": "clipboard", "with": 2}]},
    "p05": {"type": "flow", "items": [
        {"label": "Readiness", "sub": "People, material, tools", "icon": "clipboard", "with": 0},
        {"label": "Briefing", "sub": "Target, alerts, learning", "icon": "person", "with": 1},
        {"label": "Start-up checks", "sub": "First piece", "icon": "check", "tone": "good", "with": 2}]},
    "p06": {"type": "timeline", "items": [
        {"label": "Plan vs actual", "sub": "Hourly", "icon": "clock", "with": 0},
        {"label": "React, coach", "sub": "All shift", "icon": "hand", "with": 1},
        {"label": "Handover", "sub": "End of shift", "icon": "clipboard", "tone": "good", "with": 3}]},
    "p07": {"type": "icons", "items": [
        {"label": "Watch", "icon": "search", "with": 0},
        {"label": "Talk", "icon": "person", "with": 1},
        {"label": "Ask, don't tell", "icon": "key", "tone": "good", "with": 2}]},
    "p08": {"type": "doc", "items": [
        {"label": "Start of shift: readiness", "icon": "calendar", "with": "example"},
        {"label": "Hourly: plan vs actual", "icon": "clock", "with": "example"},
        {"label": "Model change: first piece", "icon": "check", "with": "example"},
        {"label": "End of shift: handover", "icon": "clipboard", "with": "example"}]},
    "p09": {"type": "bars", "label": "", "note": "10–11 a.m.: plan vs actual", "with": "example", "items": [
        {"label": "Plan", "value": 120, "tone": "good", "with": "example"},
        {"label": "Actual", "value": 98, "tone": "bad", "with": "example"}]},
    "p10": {"type": "ladder", "top": "LEVEL 3", "bottom": "LEVEL 1", "items": [
        {"label": "Safety or customer risk: escalate now", "icon": "warning", "tone": "bad", "with": "example"},
        {"label": "Call support functions", "icon": "person", "with": "example"},
        {"label": "Team restores the standard", "icon": "hand", "tone": "good", "with": "example"}]},
    "p11": {"type": "icons", "items": [
        {"label": "98 vs 120 an hour", "icon": "chartDown", "tone": "bad", "with": 0},
        {"label": "FPY 98.5% → 95.8%", "icon": "test", "tone": "bad", "with": 1},
        {"label": "WIP before test", "icon": "stack", "tone": "bad", "with": 2}]},
    "p12": {"type": "flow", "items": [
        {"label": "Hold suspect TVs", "icon": "lock", "with": 0},
        {"label": "Find the bottleneck", "icon": "search", "with": 1},
        {"label": "Station 6: cable path changed", "icon": "wrench", "tone": "bad", "with": "example"}]},
    "p13": {"type": "compare", "before": {"label": "11 a.m.", "value": 98}, "after": {"label": "1 p.m.", "value": 120},
            "unit": "TVs an hour", "note": "First pass yield back to 98.6%", "with": "example"},
    "p14": {"type": "steps", "items": [
        {"label": "Explain", "with": 0}, {"label": "Demonstrate", "with": 0},
        {"label": "Practice", "with": 0}, {"label": "Verify", "with": 1}]},
    "p15": {"type": "timeline", "items": [
        {"label": "Roles, leader standard work", "sub": "Week 1", "icon": "clipboard", "with": 2},
        {"label": "Hourly board", "sub": "Week 2", "icon": "chartUp", "with": 2},
        {"label": "Skills, coaching", "sub": "Week 3", "icon": "person", "with": 2},
        {"label": "Audit, review", "sub": "Week 4", "icon": "check", "tone": "good", "with": 2}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "A Hancho's job is mainly to…",
        "options": ["Fill in the shift report at the end of the day",
                    "Lead at the gemba: keep the standard, react to gaps, develop people",
                    "Do the hardest station personally, every shift"],
        "correct": 1,
        "explanation": "A Hancho leads where the value is made: protecting the standard, responding to "
                       "abnormalities fast and building the team's capability. Reports and covering stations "
                       "aren't the core of the role.",
        "q_script": "Быстрая проверка. Главная задача ханчо? Подумайте секунду.",
        "a_script": "Второй вариант. Руководить на гембе. Держать стандарт, реагировать на отклонения и "
                    "развивать людей.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "The hourly board turns red and suspect units may have a safety risk. Which response "
                    "level?",
        "options": ["Level 1: the team fixes it quietly",
                    "Level 2: call maintenance when they're free",
                    "Level 3: contain and escalate to management immediately"],
        "correct": 2,
        "explanation": "Safety or customer risk is level 3: contain the units and escalate immediately. Don't "
                       "wait to see if the team can handle it.",
        "q_script": "Ещё один, и это ситуация. Часовая доска покраснела, а подозрительные изделия могут нести "
                    "риск для безопасности. Какой это уровень реакции? Подумайте.",
        "a_script": "Третий уровень. Задержите изделия и сразу эскалируйте руководству. Риск для безопасности "
                    "не ждёт.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
