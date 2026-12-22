"""kaizen in Russian, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Russian neural female voice (ru-RU-SvetlanaNeural).

  bash tools/build_hindi.sh kaizen_ru --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "kz_ru"
NAME = "kaizen_ru"
LANG = "ru"
VOICE = "ru-RU-SvetlanaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Russian script for the voice. Longest first.
SPOKEN = {
    "Low Cost Automation": "малозатратная автоматизация",
    "Kaizen": "кайдзен",
    "Gemba": "гемба",
    "Check": "чек",
    "Plan": "план",
    "PDCA": "пи-ди-си-эй",
    "SDCA": "эс-ди-си-эй",
    "ECRS": "и-си-ар-эс",
    "TAKT": "такт",
    "SOP": "эс-о-пи",
    "Act": "акт",
    "Do": "ду",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "На линии Суреша каждый монитор переворачивали дважды. Экраном вниз, потом снова вверх. "
    "Никто не спрашивал зачем. Так было всегда. Знакомо? В этом уроке вы изучите кайдзен, "
    "непрерывное улучшение. Вы увидите, как малые проверенные изменения от тех, кто делает "
    "работу, дают большой результат. Наш пример — Суреш, бригадир сборки мониторов."
)
OUTRO_SCRIPT = (
    "Итак, три вещи. Кайдзен — ежедневная привычка, а не разовое событие. Испытывайте малое, "
    "измеряйте честно и следите, чтобы ничего не стало хуже. И закрепляйте каждый выигрыш "
    "стандартом, чтобы он стал стартом для следующего. Задание на неделю. Спросите одного "
    "оператора, что мешает ему работать, и испытайте одно малое решение. Отличная работа! "
    "Дальше — малозатратная автоматизация."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Kaizen Means",
        "points": [("Change for the better", "изменение к лучшему"),
                   ("Many small, disciplined changes", "множество малых изменений"),
                   ("Made by the people closest to the work", "Их каждый день делают люди")],
        "example": "Suresh's line: two flips of every monitor, every unit, every shift.",
        "example_cue": "На линии Суреша",
        "script": "Кайдзен — японское слово, значит изменение к лучшему. На заводе это непрерывное "
                  "улучшение через множество малых изменений. Их каждый день делают люди, которые ближе "
                  "всех к работе. Не один большой проект раз в год. На линии Суреша каждый монитор "
                  "переворачивали дважды, в каждую смену. Это тысячи тяжёлых подъёмов в неделю. Что же "
                  "делает улучшение кайдзеном?",
    },
    {
        "key": "p02", "num": 2, "title": "What Makes It Kaizen",
        "points": [("Continuous and people-driven", "Оно непрерывно"),
                   ("Starts at the gemba", "Оно начинается на гемба"),
                   ("Low cost first, backed by data", "Сначала пробуют дешёвые"),
                   ("Ends in a new standard", "А в конце")],
        "example": "Each improved standard is the baseline for the next Kaizen.",
        "example_cue": "Затем цикл",
        "script": "Его отличает несколько вещей. Оно непрерывно и идёт от людей, а не только от инженеров. "
                  "Оно начинается на гемба, с того, что вы реально видите. Сначала пробуют дешёвые идеи и "
                  "подтверждают результат данными. А в конце — новый стандарт, лучший метод на сегодня. "
                  "Затем цикл идёт снова, от новой базы. Какое мышление для этого нужно?",
    },
    {
        "key": "p03", "num": 3, "title": "The Kaizen Mindset",
        "points": [("Every process can improve", "Любой процесс можно"),
                   ("Problems are for learning, not blame", "Проблемы — шанс"),
                   ("Creativity before capital", "креативность прежде капитала")],
        "example": "“We've always flipped it” is exactly the sentence Kaizen questions.",
        "example_cue": "«Мы всегда",
        "script": "Всё начинается с убеждения. Любой процесс можно улучшить, даже хороший. Проблемы — шанс "
                  "научиться, а не повод винить. Сначала пойдите и посмотрите, потом решайте. И "
                  "креативность прежде капитала. Метка скотчем часто лучше нового станка. «Мы всегда так "
                  "делали» — именно то, что кайдзен ставит под вопрос. Когда вы слышали это на своей линии?",
    },
    {
        "key": "p04", "num": 4, "title": "Types of Kaizen",
        "points": [("Daily Kaizen: minutes to days", "Ежедневный кайдзен"),
                   ("Point Kaizen: one specific loss", "Точечный кайдзен"),
                   ("Kaizen event: three to five days", "Кайдзен-сессия"),
                   ("System Kaizen: end-to-end flow", "Системный кайдзен")],
        "example": "The double flip: a point Kaizen, owned by Suresh's own team.",
        "example_cue": "Двойной переворот",
        "script": "Кайдзен бывает разного масштаба. Ежедневный кайдзен мал и локален, например, инструмент "
                  "поближе. Точечный кайдзен бьёт по одной потере, за часы или дни. Кайдзен-сессия собирает "
                  "смешанную команду на три-пять дней. Системный кайдзен чинит поток между отделами, за "
                  "недели. Двойной переворот — точечный кайдзен команды Суреша. Какой масштаб подходит "
                  "вашей главной боли?",
    },
    {
        "key": "p05", "num": 5, "title": "Kaizen Runs on PDCA",
        "points": [("Plan: observe, define, find the cause", "План —"),
                   ("Do: a small, safe trial", "Делай —"),
                   ("Check: compare with the baseline", "Проверяй —"),
                   ("Act: standardize, or learn and repeat", "Действуй —")],
        "example": "SDCA holds the standard. PDCA improves it.",
        "example_cue": "Его близнец",
        "script": "Любой кайдзен идёт по PDCA. План — наблюдать, найти разрыв и причину. Делай — малое "
                  "безопасное испытание. Проверяй — сравнить итог с базой и целью. Действуй — закрепить "
                  "стандартом или учиться и пробовать снова. Его близнец — SDCA, он держит стандарт. "
                  "Сильные команды чередуют оба. Без PDCA идея — просто непроверенное изменение. С чего "
                  "начать?",
    },
    {
        "key": "p06", "num": 6, "title": "See It at the Gemba",
        "points": [("Watch the work as it really is", "Смотрите на работу"),
                   ("Count walking, reaching, flipping", "Считайте ходьбу"),
                   ("Ask what makes the job hard", "Спросите операторов")],
        "example": "Flip face down to fit the stand, flip face up to test. Two lifts of a 6 kg monitor.",
        "example_cue": "Команда Суреша увидела",
        "script": "Конечно, на гемба. Смотрите на работу, как она есть, а не как в SOP. Считайте ходьбу, "
                  "тянущиеся движения, поиски и подъёмы. Спросите операторов, что мешает им работать. "
                  "Команда Суреша увидела сразу. Монитор клали экраном вниз, чтобы поставить подставку, "
                  "потом вверх для теста. Два подъёма шестикилограммового монитора, каждый раз. Что бы вы "
                  "записали?",
    },
    {
        "key": "p07", "num": 7, "title": "Define the Problem",
        "points": [("Symptom, then the facts", "Начните с симптома"),
                   ("Measure the loss", "Измерьте потерю"),
                   ("A target with a deadline", "Поставьте цель")],
        "example": "Cycle 38 s vs 35 s TAKT. 2 flips per unit. 15 panel scratches per 1,000.",
        "example_cue": "Факты Суреша",
        "script": "Начните с симптома. Линия не выполняла часовой план. Затем соберите факты. Измерьте "
                  "потерю и отделяйте факты от мнений. Факты Суреша были ясны. Время цикла тридцать восемь "
                  "секунд при такте тридцать пять. Каждый переворот грозил царапиной, и пятнадцать панелей "
                  "из тысячи были поцарапаны. Поставьте цель со сроком, без готового решения. Какую цель вы "
                  "бы взяли?",
    },
    {
        "key": "p08", "num": 8, "title": "Generate Ideas",
        "points": [("Ask the operators first", "спросите операторов"),
                   ("Use ECRS", "Примените ECRS"),
                   ("Look at other lines", "Посмотрите на другие линии")],
        "example": "Leela, an operator: “Why not fit the stand while the monitor's still in its tray?”",
        "example_cue": "Лучшую идею дала Лила",
        "script": "Теперь генерируйте идеи, и побольше. Сначала спросите операторов. Что делает эту работу "
                  "трудной? Что уберёт один шаг? Примените ECRS: исключить, объединить, переставить, "
                  "упростить. Посмотрите на другие линии и другие отрасли. Лучшую идею дала Лила, оператор "
                  "ночной смены. Почему не ставить подставку, пока монитор лежит экраном вниз в лотке? "
                  "Почему её раньше не спросили?",
    },
    {
        "key": "p09", "num": 9, "title": "Choose the Idea",
        "points": [("Safety and quality are gates", "Безопасность и качество"),
                   ("Score impact, ease, cost, speed", "Затем оцените"),
                   ("It must fix a verified cause", "Идея должна устранять")],
        "example": "Leela's idea: high on impact, ease and cost. It won.",
        "example_cue": "Идея Лилы",
        "script": "Выбирайте по простой карте оценки. Безопасность и качество — фильтры. Не прошла их — "
                  "идея отпадает, какой бы ни был балл. Затем оцените эффект, простоту, стоимость и "
                  "скорость с согласованными весами. Идея должна устранять подтверждённую причину. И быть "
                  "достаточно простой для всех. Идея Лилы набрала много за эффект, простоту и стоимость. "
                  "Она легко победила. Как её опробовать?",
    },
    {
        "key": "p10", "num": 10, "title": "Trial It Small",
        "points": [("A hypothesis and a scope", "Запишите гипотезу"),
                   ("Same measures as the baseline", "Измеряйте так же"),
                   ("Watch the people, not just the numbers", "Следите за операторами")],
        "example": "One station, one shift: re-sequenced steps and a foam pad in the tray. Cost: almost "
                   "nothing.",
        "example_cue": "Испытание Суреша",
        "script": "Сначала малое и безопасное. Запишите гипотезу. Если ставить подставку в лотке, оба "
                  "переворота исчезнут. Задайте рамки: один пост и одна смена. Измеряйте так же, как "
                  "измеряли базу. Следите за операторами, а не только за цифрами. Испытание Суреша шло на "
                  "одном посту, одну смену. Новый порядок операций и поролон в лотке. Это почти ничего не "
                  "стоило. Что вышло?",
    },
    {
        "key": "p11", "num": 11, "title": "Check the Results",
        "points": [("Cycle time: 38 s down to 33 s", "Время цикла упало"),
                   ("Flips per unit: 2 down to 0", "Оба переворота"),
                   ("Scratches: 15 down to 3 per 1,000", "Царапин стало"),
                   ("Nothing else got worse", "ничего не стало хуже")],
        "example": "Balanced rule: the target improves, and safety, quality and delivery don't suffer.",
        "example_cue": "Это правило баланса",
        "script": "Время цикла упало до тридцати трёх секунд, теперь в пределах такта. Оба переворота "
                  "исчезли. Царапин стало три на тысячу вместо пятнадцати. И команда убедилась, что ничего "
                  "не стало хуже. Тесты, безопасность и следующий пост — всё в норме. К обеду операторы "
                  "почувствовали разницу спиной. Это правило баланса. Улучшить одно, навредив другому, — не "
                  "кайдзен. Но как понять, что это надолго?",
    },
    {
        "key": "p12", "num": 12, "title": "Measure Honestly",
        "points": [("Same definitions, before and after", "Одни и те же определения"),
                   ("Count good output, not gross", "Считайте годный выпуск"),
                   ("Check again at 30, 60, 90 days", "снова оцените")],
        "example": "Day 30: still 33 s. Day 90: still 33 s, and 3 scratches per 1,000.",
        "example_cue": "Суреш смотрел",
        "script": "Измеряйте честно. Одни и те же определения до и после. Считайте годный выпуск, а не "
                  "валовый. Показывайте реальное изменение, а не только процент. И убедитесь, что причина "
                  "не в другом, например, в лёгком миксе моделей. Затем снова оцените через тридцать, "
                  "шестьдесят и девяносто дней. Суреш смотрел на тридцатый день и на девяностый. Всё ещё "
                  "тридцать три секунды. Что это закрепляет?",
    },
    {
        "key": "p13", "num": 13, "title": "Standardize the Gain",
        "points": [("Update the SOP and standard work", "Обновите SOP"),
                   ("Train everyone, remove the old way", "Обучите каждого оператора"),
                   ("Name an owner and audit it", "Назначьте владельца")],
        "example": "The old flip instructions were removed from every station the same week.",
        "example_cue": "Суреш убрал",
        "script": "Кайдзен не закончен, пока не стал стандартом. Обновите SOP и стандартную работу. Обучите "
                  "каждого оператора и убедитесь, что понял. Уберите старый метод, чтобы никто не вернулся "
                  "к нему. Назначьте владельца и проводите аудит. Суреш убрал старые инструкции переворота "
                  "со всех постов за ту же неделю. Новый метод стал базой. А с базы начинается следующий "
                  "кайдзен. Как не дать идеям иссякнуть?",
    },
    {
        "key": "p14", "num": 14, "title": "Make It a Habit",
        "points": [("A visible idea board", "Видимая доска идей"),
                   ("Quick replies to every idea", "Отвечайте на каждую идею"),
                   ("Recognize the people", "Отмечайте")],
        "example": "Suresh's team: 40 ideas in 3 months, 27 tested, 19 standardized.",
        "example_cue": "За три месяца",
        "script": "Сделайте кайдзен ежедневной привычкой. Видимая доска идей показывает людям, что их идеи "
                  "важны. Отвечайте на каждую идею за неделю, даже если ответ «нет». Отмечайте людей, а не "
                  "только экономию. И каждую неделю смотрите поток идей. За три месяца команда Суреша "
                  "записала сорок идей. Испытали двадцать семь, стандартизировали девятнадцать. Что было бы "
                  "на вашей линии?",
    },
    {
        "key": "p15", "num": 15, "title": "Start Tomorrow",
        "points": [("Pick one recurring pain", "Выберите одну повторяющуюся боль"),
                   ("Watch ten cycles, talk to the team", "Посмотрите десять циклов"),
                   ("Test the smallest safe fix", "испытайте самое малое")],
        "example": "Kaizen = small improvements × disciplined repetition × ownership.",
        "example_cue": "Малые улучшения",
        "script": "Вот как начать завтра. Выберите одну повторяющуюся боль на линии. Посмотрите десять "
                  "циклов и измерьте потерю. Поговорите с теми, кто делает работу, и задайте одну измеримую "
                  "цель. Затем испытайте самое малое безопасное решение. Сработает — стандартизируйте. "
                  "Малые улучшения, с дисциплиной, от людей, которые ими владеют. Так обычные линии "
                  "становятся отличными. Кого вы спросите первым?",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Change for the better", "icon": "chartUp", "with": 0},
        {"label": "Small steps", "icon": "sequence", "with": 1},
        {"label": "By the team", "icon": "person", "tone": "good", "with": 2}],
        "then": {"type": "stat", "value": 2, "icon": "weight", "label": "flips of every monitor",
                 "unit": "every unit, every shift", "with": "example"}},
    "p02": {"type": "icons", "items": [
        {"label": "Continuous", "icon": "sequence", "with": 0},
        {"label": "Gemba-based", "icon": "walk", "with": 1},
        {"label": "Low cost, data", "icon": "scale", "with": 2},
        {"label": "New standard", "icon": "clipboard", "tone": "good", "with": 3}]},
    "p03": {"type": "versus", "items": [
        {"label": "“We've always done it”", "sub": "Accept the loss", "icon": "cross", "tone": "bad", "with": "example"},
        {"label": "“Every process can improve”", "sub": "Kaizen", "icon": "check", "tone": "good", "with": 0}]},
    "p04": {"type": "ladder", "top": "BIGGEST", "bottom": "SMALLEST", "items": [
        {"label": "System Kaizen", "sub": "Weeks", "icon": "stack", "with": 3},
        {"label": "Kaizen event", "sub": "3–5 days", "icon": "calendar", "with": 2},
        {"label": "Point Kaizen", "sub": "Hours to days", "icon": "pin", "with": 1},
        {"label": "Daily Kaizen", "sub": "Minutes", "icon": "hand", "with": 0}]},
    "p05": {"type": "flow", "items": [
        {"label": "Plan", "icon": "clipboard", "with": 0},
        {"label": "Do", "icon": "wrench", "with": 1},
        {"label": "Check", "icon": "search", "with": 2},
        {"label": "Act", "icon": "check", "tone": "good", "with": 3}]},
    "p06": {"type": "flow", "items": [
        {"label": "Face down: fit stand", "icon": "weight", "tone": "bad", "with": "example"},
        {"label": "Face up: test", "icon": "weight", "tone": "bad", "with": "example"},
        {"label": "Two 6 kg lifts", "icon": "warning", "tone": "bad", "with": "example"}]},
    "p07": {"type": "bars", "label": "TAKT", "value": 35, "suffix": " s", "with": "example", "items": [
        {"label": "Cycle time", "value": 38, "tone": "bad", "with": "example"}]},
    "p08": {"type": "icons", "items": [
        {"label": "Ask operators", "icon": "person", "with": 0},
        {"label": "ECRS", "icon": "key", "with": 1},
        {"label": "Other lines", "icon": "search", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Flip twice", "sub": "Today", "icon": "weight", "tone": "bad", "with": "example"},
            {"label": "Fit stand in the tray", "sub": "Leela's idea", "icon": "check", "tone": "good", "with": "example"}]}},
    "p09": {"type": "icons", "with": "example", "items": [
        {"label": "Robot arm", "sub": "Score 2.4", "icon": "gear", "with": "example"},
        {"label": "Lifting aid", "sub": "Score 3.6", "icon": "weight", "with": "example"},
        {"label": "Leela's idea", "sub": "Score 4.7 of 5", "icon": "check", "tone": "good", "with": "example"}]},
    "p10": {"type": "doc", "items": [
        {"label": "Hypothesis: both flips disappear", "icon": "key", "with": 0},
        {"label": "Scope: one station, one shift", "icon": "pin", "with": 0},
        {"label": "Same measures as baseline", "icon": "scale", "with": 1},
        {"label": "Foam pad + new sequence", "icon": "shape", "with": "example"}]},
    "p11": {"type": "compare", "before": {"label": "Before", "value": 15}, "after": {"label": "Trial", "value": 3},
            "unit": "panel scratches per 1,000 monitors", "note": "Cycle 38 s → 33 s · flips 2 → 0", "with": 2},
    "p12": {"type": "timeline", "items": [
        {"label": "Baseline", "sub": "Before", "icon": "clipboard", "with": 0},
        {"label": "Still 33 s", "sub": "Day 30", "icon": "check", "with": "example"},
        {"label": "Still 33 s", "sub": "Day 90", "icon": "check", "tone": "good", "with": "example"}]},
    "p13": {"type": "flow", "items": [
        {"label": "Update SOP", "icon": "clipboard", "with": 0},
        {"label": "Train, remove old way", "icon": "person", "with": 1},
        {"label": "Owner and audit", "icon": "search", "tone": "good", "with": 2}]},
    "p14": {"type": "bars", "label": "", "note": "Suresh's team, first three months", "with": "example", "items": [
        {"label": "Ideas", "value": 40, "with": "example"},
        {"label": "Tested", "value": 27, "with": "example"},
        {"label": "Standardized", "value": 19, "tone": "good", "with": "example"}]},
    "p15": {"type": "steps", "items": [
        {"label": "One recurring pain", "with": 0},
        {"label": "Ten cycles, talk to the team", "with": 1},
        {"label": "Smallest safe fix", "with": 2},
        {"label": "Standardize", "with": "example"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "Which is the best Kaizen problem statement?",
        "options": ["“We need a robot arm on the monitor line”",
                    "“Cycle time is 38 s vs a 35 s TAKT, with 2 flips per unit; reach 35 s in 4 weeks”",
                    "“Operators are too slow”"],
        "correct": 1,
        "explanation": "A good statement has the measured gap, the observed loss and a target with a deadline, "
                       "without naming a solution or blaming people.",
        "q_script": "Быстрый вопрос. Какая постановка проблемы для кайдзен лучшая? Подумайте пару секунд.",
        "a_script": "Вторая. В ней есть измеренный разрыв, наблюдаемая потеря и цель со сроком. Остальные — "
                    "это решение и поиск виноватых.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "A trial cuts cycle time by 4 seconds, but operators report shoulder strain. What now?",
        "options": ["Standardize it: the target improved",
                    "Treat it as not yet successful: adapt the method and re-test",
                    "Rotate operators every hour and keep it"],
        "correct": 1,
        "explanation": "The balanced rule: a Kaizen succeeds only if safety, quality and people don't suffer. "
                       "Strain means the method needs changing before it becomes the standard.",
        "q_script": "Ещё один, на этот раз ситуация. Испытание сократило время цикла на четыре секунды. Но "
                    "операторы жалуются на боль в плече. Что делать команде? Подумайте.",
        "a_script": "Это ещё не успех. Измените метод и испытайте снова. Кайдзен засчитывается, только если "
                    "безопасность и люди не платят за выигрыш.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
