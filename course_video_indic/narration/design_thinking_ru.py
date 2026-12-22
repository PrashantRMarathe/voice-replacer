"""design_thinking in Russian, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Russian neural female voice (ru-RU-SvetlanaNeural).

  bash tools/build_hindi.sh design_thinking_ru --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "dt_ru"
NAME = "design_thinking_ru"
LANG = "ru"
VOICE = "ru-RU-SvetlanaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Russian script for the voice. Longest first.
SPOKEN = {
    "Elimination of Waste": "устранение потерь",
    "Design Thinking": "дизайн-мышление",
    "Poka Yoke": "пока-ёкэ",
    "SCAMPER": "скампер",
    "Kaizen": "кайдзен",
    "Gemba": "гемба",
    "TAKT": "такт",
    "A3": "эй-три",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Упаковочная линия не выполняла план. Неверные этикетки снова и снова проскакивали. "
    "Первая идея — быстрый принтер за большие деньги. Упаковщиков никто не спросил. Знакомо? "
    "В этом уроке вы изучите дизайн-мышление. Вы увидите, как понять людей, которые делают "
    "работу, решить нужную проблему и дёшево проверить идеи. Наш пример — Пуджа, инженер по "
    "улучшениям на заводе медицинских изделий."
)
OUTRO_SCRIPT = (
    "Итак, три вещи. Начинайте с людей, которые делают работу, и наблюдайте до решений. "
    "Определяйте потребность, не пряча внутри решение. И проверяйте в малом, измеряя "
    "результат и то, пользуются ли этим люди. Ваше действие на эту неделю. Пронаблюдайте "
    "десять циклов одной тяжёлой работы и поговорите с тремя людьми, которые её делают. "
    "Отличная работа! Дальше — устранение потерь."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Design Thinking Is",
        "points": [("Start with the people in the process", "начинается с людей"),
                   ("Empathize, define, ideate", "Вы сопереживаете"),
                   ("Prototype and test, then repeat", "Затем вы делаете прототип")],
        "example": "Pooja's packing station: infusion pumps, labels, and packers nobody had asked.",
        "example_cue": "Задача Пуджи",
        "script": "Дизайн-мышление — это способ решать проблемы, который начинается с людей в процессе. С "
                  "тех, кто делает работу, обеспечивает её или получает результат. Вы сопереживаете, "
                  "наблюдая реальную работу. Определяете настоящую потребность и генерируете много "
                  "вариантов. Затем вы делаете прототип, проверяете и учитесь. И повторяете. Задача Пуджи — "
                  "участок упаковки инфузионных насосов. Как это сочетается с Лин?",
    },
    {
        "key": "p02", "num": 2, "title": "Design Thinking and Lean",
        "points": [("It doesn't replace Lean tools", "Оно не заменяет A3"),
                   ("It finds the right problem first", "Оно помогает найти"),
                   ("People adopt what they help design", "Люди принимают")],
        "example": "Last year's new packing method lasted two weeks. The packers went back to the old way.",
        "example_cue": "В прошлом году",
        "script": "Оно не заменяет A3, кайдзен или пока-ёкэ. Оно помогает найти нужную проблему до выбора "
                  "инструмента. Лин устраняет потери. Дизайн-мышление следит, чтобы изменение подходило "
                  "реальным людям и работе. И бонус. Люди принимают то, что помогали создать. В прошлом "
                  "году новый метод упаковки продержался две недели. Потом упаковщики тихо вернулись к "
                  "старому. Как вы думаете, почему?",
    },
    {
        "key": "p03", "num": 3, "title": "Working Principles",
        "points": [("Observe without assuming", "Наблюдайте, не считая"),
                   ("Separate facts from opinions", "Отделяйте факты"),
                   ("Prototype small before big changes", "Пробуйте идеи в малом"),
                   ("Measure results and acceptance", "Измеряйте и результат")],
        "example": "Pooja's rule: “Show me” before “tell me”.",
        "example_cue": "Правило Пуджи",
        "script": "Несколько принципов держат вас честными. Наблюдайте, не считая, что уже знаете ответ. "
                  "Отделяйте факты от мнений и от предлагаемых решений. Считайте операторов и службы "
                  "поддержки своими пользователями. Пробуйте идеи в малом, прежде чем менять весь процесс. "
                  "Измеряйте и результат, и то, принимают ли люди изменение. Правило Пуджи было простым. "
                  "Сначала покажи, потом расскажи. Что из этого вы пропускаете чаще всего?",
    },
    {
        "key": "p04", "num": 4, "title": "What It Prevents",
        "points": [("Automating a broken process", "Автоматизировать сломанный"),
                   ("Fixing only the visible symptom", "Лечить только"),
                   ("Solutions people can't follow", "Навязать решение"),
                   ("Big spending before testing", "И тратить много")],
        "example": "The faster printer: a big spend, on a problem nobody had checked.",
        "example_cue": "Быстрый принтер",
        "script": "Зачем это нужно? Чтобы избежать дорогих ошибок. Автоматизировать сломанный процесс, "
                  "который вы толком не понимаете. Лечить только видимый симптом. Навязать решение, которое "
                  "люди не выдержат в загруженную смену. И тратить много, не проверив ни одного "
                  "предположения. Быстрый принтер — идеальный пример. Большие траты на проблему, которую "
                  "никто не проверил. Какие же шаги вы пройдёте?",
    },
    {
        "key": "p05", "num": 5, "title": "Five Stages, One Loop",
        "points": [("Empathize · Define · Ideate", "Эмпатия: что переживают"),
                   ("Prototype · Test", "Прототип: как это"),
                   ("Desirable, feasible, viable", "Хороший ответ"),
                   ("Move on with evidence, not meetings", "Переходите к следующему этапу")],
        "example": "Pooja's gate: no ideas until she had real observations and a baseline.",
        "example_cue": "Пуджа ввела один барьер",
        "script": "Этапов пять, и к ним можно возвращаться. Эмпатия: что переживают пользователи? "
                  "Определение: какая проблема важнее? Идеи: что может её решить? Прототип: как это может "
                  "работать? Тест: создаёт ли это ценность? Хороший ответ желанен, выполним и выгоден. "
                  "Переходите к следующему этапу с доказательствами, а не потому, что кончилось совещание. "
                  "Пуджа ввела один барьер. Никаких идей без наблюдений. Готовы наблюдать?",
    },
    {
        "key": "p06", "num": 6, "title": "Empathize at the Gemba",
        "points": [("Observe across shifts", "Наблюдайте несколько циклов"),
                   ("Interview after you observe", "Потом задавайте открытые вопросы"),
                   ("Shadow one role end to end", "Пройдите с одним человеком"),
                   ("Empathy map: say, think, do, feel", "Карта эмпатии")],
        "example": "Pooja watched ten cycles on each shift, then spoke with five packers.",
        "example_cue": "Пуджа наблюдала",
        "script": "Эмпатия начинается на гемба. Наблюдайте несколько циклов, в обычные и загруженные смены. "
                  "Потом задавайте открытые вопросы, уже увидев работу. Пройдите с одним человеком всю "
                  "работу, видя передачи. Карта эмпатии всё упорядочит. Что они говорят, думают, делают и "
                  "чувствуют? Пуджа наблюдала десять циклов в каждой смене. Потом поговорила с пятью "
                  "упаковщиками. Что она увидела, как думаете?",
    },
    {
        "key": "p07", "num": 7, "title": "What Pooja Saw",
        "points": [("Walking to fetch labels", "Упаковщики ходили"),
                   ("Two look-alike labels side by side", "Две почти одинаковые этикетки"),
                   ("Waiting for the printer", "А принтер иногда")],
        "example": "“I'm not slow. I'm searching.” A packer, on the night shift.",
        "example_cue": "Один упаковщик сказал",
        "script": "Не медленных упаковщиков. Упаковщики ходили к общему стеллажу за каждой этикеткой. Две "
                  "почти одинаковые этикетки лежали рядом. А принтер иногда вставал, и они ждали. Один "
                  "упаковщик сказал точно. Я не медленный. Я ищу. Заметили, чего нет? Никто никого не "
                  "винил. Это факты о работе, а не о людях. Как превратить их в проблему, которую стоит "
                  "решать?",
    },
    {
        "key": "p08", "num": 8, "title": "Define the Need",
        "points": [("User · need · insight", "пользователя, потребность"),
                   ("No solution inside the statement", "Решение она не называет"),
                   ("A baseline you can measure", "Добавьте исходные данные")],
        "example": "Packers need the right label at hand, because look-alike labels and walking cause "
                   "errors. Now: 52 s vs 45 s TAKT, 12 errors per 1,000.",
        "example_cue": "Пуджа написала",
        "script": "Теперь определите потребность. Хорошая формулировка называет пользователя, потребность и "
                  "инсайт. Решение она не называет. Пуджа написала одно предложение. Упаковщикам нужна "
                  "нужная этикетка под рукой, потому что похожие этикетки и ходьба вызывают ошибки. "
                  "Добавьте исходные данные. Участок тратил пятьдесят две секунды при такте сорок пять. И "
                  "на каждую тысячу насосов двенадцать имели ошибку этикетки. Видите где-нибудь принтер?",
    },
    {
        "key": "p09", "num": 9, "title": "Ideate: Go Wide First",
        "points": [("Brainwrite before you discuss", "Брейнрайтинг"),
                   ("Ask “How might we…?”", "как мы могли бы"),
                   ("SCAMPER and the waste lens", "Попробуйте SCAMPER")],
        "example": "Pooja's team: 23 ideas in 30 minutes, from packers, quality and stores.",
        "example_cue": "Команда Пуджи",
        "script": "Теперь думайте широко, до выбора. Брейнрайтинг: каждый пишет идеи один, до общего "
                  "обсуждения. Так не побеждает самый громкий голос. Задавайте вопросы «как мы могли бы», "
                  "чтобы превратить ограничения в возможности. Попробуйте SCAMPER или пройдитесь по восьми "
                  "потерям. Команда Пуджи записала двадцать три идеи за тридцать минут. Участвовали "
                  "упаковщики, качество и склад. Как выбрать одну?",
    },
    {
        "key": "p10", "num": 10, "title": "Select With a Scorecard",
        "points": [("Weight each criterion", "Задайте вес каждому критерию"),
                   ("Rate each concept, add the scores", "Оцените каждую идею"),
                   ("Safety and quality are gates", "безопасность и качество")],
        "example": "Label slots + scan check: 4.15. New printer at the station: 4.10.",
        "example_cue": "Лидеры шли близко",
        "script": "Используйте простую оценочную таблицу. Задайте вес каждому критерию: качество, принятие "
                  "людьми, эффект, выполнимость и стоимость. Оцените каждую идею от одного до пяти. "
                  "Умножьте и сложите. Но безопасность и качество — не просто баллы. Это барьеры. Провал по "
                  "одному, и идея отпадает. Лидеры шли близко. Ячейки под каждую модель со сканированием и "
                  "новый принтер на участке. Ячейки победили, едва. Что бы вы проверили первым?",
    },
    {
        "key": "p11", "num": 11, "title": "Prototype Small and Cheap",
        "points": [("Paper, cardboard or tape first", "Начните с бумаги"),
                   ("One station before the line", "Попробуйте один участок"),
                   ("Hours, not months", "делают за часы")],
        "example": "Cardboard label slots, one per model, taped beside the packer.",
        "example_cue": "Первый прототип Пуджи",
        "script": "Воплотите идею как можно дешевле. Начните с бумаги, картона или скотча на полу. "
                  "Попробуйте один участок до всей линии. Хороший прототип делают за часы, а не месяцы. "
                  "Первый прототип Пуджи был из картона. Одна ячейка для этикеток на модель, приклеенная "
                  "рядом с упаковщиком, сканер под рукой. Стоило почти ничего. Но как узнать, сработало ли?",
    },
    {
        "key": "p12", "num": 12, "title": "Plan the Test",
        "points": [("A clear hypothesis", "Запишите гипотезу"),
                   ("Scope, metrics and comparison", "Задайте рамки"),
                   ("A decision rule agreed up front", "Заранее договоритесь о правиле решения")],
        "example": "Hypothesis: label slots + scan check bring cycle time inside TAKT and cut label errors "
                   "by at least 75%.",
        "example_cue": "Гипотеза Пуджи",
        "script": "Спланируйте тест до начала. Запишите гипотезу. Если изменим это, ожидаем то. Задайте "
                  "рамки, показатели и с чем сравнивать. Заранее договоритесь о правиле решения. Внедрить, "
                  "доработать или остановить. Гипотеза Пуджи была ясной. Ячейки и сканирование уложат время "
                  "цикла в такт. А ошибки этикеток упадут минимум на три четверти. Как думаете, что вышло?",
    },
    {
        "key": "p13", "num": 13, "title": "The Results",
        "points": [("Cycle time: 52 s down to 44 s", "Время цикла упало"),
                   ("Good pumps per shift: 500 up to 610", "Годных насосов за смену"),
                   ("Label errors: 12 down to 2 per 1,000", "Ошибки этикеток упали"),
                   ("Walking: 4 m down to 1.2 m", "Ходьба сократилась")],
        "example": "18 of 20 packers used the new method: 90% adoption.",
        "example_cue": "восемнадцать из двадцати",
        "script": "Пробный запуск сработал, в основном. Время цикла упало с пятидесяти двух до сорока "
                  "четырёх секунд. Теперь это в пределах такта. Годных насосов за смену стало не пятьсот, а "
                  "шестьсот десять. Ошибки этикеток упали с двенадцати до двух на тысячу. Ходьба "
                  "сократилась больше чем вдвое. И восемнадцать из двадцати упаковщиков работали по-новому. "
                  "Это девяносто процентов. Внедрять завтра?",
    },
    {
        "key": "p14", "num": 14, "title": "Adapt Before You Roll Out",
        "points": [("Not 100% adoption? Find out why", "Два упаковщика"),
                   ("Simplify the hard step, test again", "упростила этот шаг"),
                   ("Check other factors didn't cause it", "И проверьте, что")],
        "example": "The two packers were left-handed. The slots were on the right. Mirror the layout.",
        "example_cue": "Оказалось",
        "script": "Пока нет. Два упаковщика не следовали методу. Она спросила их почему. Оказалось, они "
                  "левши, а ячейки стояли справа. Она упростила этот шаг зеркальной раскладкой и проверила "
                  "снова. И проверьте, что выигрыш не дали другие факторы, например более лёгкий набор "
                  "моделей или лишние люди. Только тогда стандартизируйте. Как бы вы измерили успех?",
    },
    {
        "key": "p15", "num": 15, "title": "Measure, Standardize, Start",
        "points": [("Outcome, process, adoption, balance", "Измеряйте результат"),
                   ("Standardize, train, review at 30/60/90", "Затем стандартизируйте"),
                   ("Start tomorrow: 10 cycles, 3 people", "Начните завтра")],
        "example": "Pooja's 90-day review: errors held at 2 per 1,000, adoption at 100%.",
        "example_cue": "Через девяносто дней",
        "script": "Измеряйте результат, процесс, принятие и баланс. Не пострадало ли другое: безопасность, "
                  "цена? Затем стандартизируйте, обучите все смены и проверьте через тридцать, шестьдесят и "
                  "девяносто дней. Через девяносто дней у Пуджи осталось две ошибки на тысячу, метод "
                  "применяли все. Начните завтра. Понаблюдайте десять циклов трудной работы, поговорите с "
                  "тремя людьми, запишите одну потребность.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "steps", "items": [
        {"label": "Empathize", "with": 1}, {"label": "Define", "with": 1},
        {"label": "Ideate", "with": 1}, {"label": "Prototype", "with": 2},
        {"label": "Test", "with": 2}]},
    "p02": {"type": "icons", "items": [
        {"label": "Lean tools stay", "icon": "wrench", "with": 0},
        {"label": "Right problem first", "icon": "search", "with": 1},
        {"label": "Owned by the users", "icon": "hand", "tone": "good", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Imposed method", "sub": "Gone in two weeks", "icon": "cross", "tone": "bad", "with": "example"},
            {"label": "Co-designed method", "sub": "People keep it", "icon": "check", "tone": "good", "with": "example"}]}},
    "p03": {"type": "icons", "items": [
        {"label": "Observe", "icon": "search", "with": 0},
        {"label": "Facts first", "icon": "clipboard", "with": 1},
        {"label": "Small trials", "icon": "shape", "with": 2},
        {"label": "Acceptance", "icon": "person", "tone": "good", "with": 3}]},
    "p04": {"type": "icons", "items": [
        {"label": "Automating a mess", "icon": "gear", "tone": "bad", "with": 0},
        {"label": "Symptom only", "icon": "warning", "tone": "bad", "with": 1},
        {"label": "Can't be followed", "icon": "cross", "tone": "bad", "with": 2},
        {"label": "Big spend, no test", "icon": "trash", "tone": "bad", "with": 3}]},
    "p05": {"type": "steps", "items": [
        {"label": "Empathize", "with": 0}, {"label": "Define", "with": 0},
        {"label": "Ideate", "with": 0}, {"label": "Prototype", "with": 1},
        {"label": "Test", "with": 1}],
        "then": {"type": "icons", "with": 2, "items": [
            {"label": "Desirable", "sub": "Users need it", "icon": "person", "with": 2},
            {"label": "Feasible", "sub": "We can do it", "icon": "wrench", "with": 2},
            {"label": "Viable", "sub": "Worth the cost", "icon": "scale", "tone": "good", "with": 2}]}},
    "p06": {"type": "icons", "items": [
        {"label": "Observe", "icon": "search", "with": 0},
        {"label": "Interview", "icon": "person", "with": 1},
        {"label": "Shadow", "icon": "walk", "with": 2},
        {"label": "Say · think · do · feel", "icon": "clipboard", "with": 3}]},
    "p07": {"type": "flow", "items": [
        {"label": "Walk to the rack", "icon": "walk", "tone": "bad", "with": 0},
        {"label": "Look-alike labels", "icon": "label", "tone": "bad", "with": 1},
        {"label": "Wait for the printer", "icon": "clock", "tone": "bad", "with": 2}]},
    "p08": {"type": "doc", "items": [
        {"label": "User: the packers", "icon": "person", "with": 0},
        {"label": "Need: the right label at hand", "icon": "label", "with": "example"},
        {"label": "Insight: look-alikes and walking", "icon": "search", "with": "example"},
        {"label": "Baseline: 52 s vs 45 s, 12 per 1,000", "icon": "chartUp", "with": 2}]},
    "p09": {"type": "icons", "items": [
        {"label": "Brainwriting", "icon": "clipboard", "with": 0},
        {"label": "How might we…?", "icon": "key", "with": 1},
        {"label": "SCAMPER, 8 wastes", "icon": "search", "with": 2}],
        "then": {"type": "stat", "value": 23, "icon": "key", "label": "ideas in 30 minutes",
                 "unit": "packers, quality and stores", "with": "example"}},
    "p10": {"type": "versus", "items": [
        {"label": "New printer", "sub": "Score 4.10 of 5", "icon": "cross", "tone": "bad", "with": "example"},
        {"label": "Label slots + scan check", "sub": "Score 4.15 of 5", "icon": "check", "tone": "good", "with": "example"}]},
    "p11": {"type": "ladder", "top": "CHEAPEST", "bottom": "BIGGEST", "items": [
        {"label": "Paper, cardboard, tape", "icon": "shape", "with": 0},
        {"label": "One-station pilot", "icon": "pin", "with": 1},
        {"label": "Line trial", "icon": "sequence", "with": 1}],
        "then": {"type": "stat", "value": 1, "suffix": " slot per model", "icon": "label", "label": "cardboard, taped by the packer",
                 "unit": "scanner within reach", "with": "example"}},
    "p12": {"type": "flow", "items": [
        {"label": "Hypothesis", "icon": "key", "with": 0},
        {"label": "Scope and metrics", "icon": "clipboard", "with": 1},
        {"label": "Adopt · adapt · stop", "icon": "scale", "tone": "good", "with": 2}]},
    "p13": {"type": "compare", "before": {"label": "Before", "value": 12}, "after": {"label": "Trial", "value": 2},
            "unit": "label errors per 1,000 pumps", "note": "Cycle 52 s → 44 s · 500 → 610 good pumps", "with": 2,
            "then": {"type": "stat", "value": 90, "suffix": "%", "icon": "person", "label": "adoption",
                     "unit": "18 of 20 packers", "with": "example"}},
    "p14": {"type": "flow", "items": [
        {"label": "Ask why", "icon": "person", "with": 0},
        {"label": "Mirror the layout", "icon": "shape", "with": 1},
        {"label": "Check the model mix", "icon": "search", "with": 2},
        {"label": "Then standardize", "icon": "check", "tone": "good", "with": 2}]},
    "p15": {"type": "timeline", "items": [
        {"label": "Standardize, train", "sub": "Day 0", "icon": "clipboard", "with": 1},
        {"label": "Review", "sub": "30 · 60", "icon": "search", "with": 1},
        {"label": "Errors held at 2", "sub": "90 days", "icon": "check", "tone": "good", "with": "example"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "Which is the best Design Thinking challenge statement?",
        "options": ["We need a faster label printer at packing",
                    "Packers need the right label at hand, because look-alike labels and walking cause errors",
                    "Packers must be more careful with labels"],
        "correct": 1,
        "explanation": "It names the user, the need and the insight, without choosing a solution or blaming "
                       "anyone. The others are a solution and a blame.",
        "q_script": "Быстрая проверка. Какая формулировка задачи лучшая? Подумайте несколько секунд.",
        "a_script": "Вторая. Она называет пользователя, потребность и инсайт. Первая уже готовое решение, а "
                    "последняя — просто обвинение.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "A pilot cuts cycle time, but only 6 of 10 operators use the new method. What next?",
        "options": ["Roll it out: the numbers improved",
                    "Ask the other four why, simplify, and test again",
                    "Make it mandatory and audit daily"],
        "correct": 1,
        "explanation": "Low adoption is evidence too. Find out what makes the method hard for those users, "
                       "improve it, and re-test before you standardize.",
        "q_script": "Ещё один, на этот раз ситуация. Пилот сократил время цикла. Но новым методом пользуются "
                    "только шесть операторов из десяти. Что делать команде? Подумайте.",
        "a_script": "Спросить остальных четверых почему, упростить трудное место и проверить снова. Низкое "
                    "принятие — тоже данные, как любой результат.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
