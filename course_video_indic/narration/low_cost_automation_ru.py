"""low_cost_automation in Russian, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Russian neural female voice (ru-RU-SvetlanaNeural).

  bash tools/build_hindi.sh low_cost_automation_ru --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "lc_ru"
NAME = "low_cost_automation_ru"
LANG = "ru"
VOICE = "ru-RU-SvetlanaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Russian script for the voice. Longest first.
SPOKEN = {
    "Low Cost Automation": "малозатратная автоматизация",
    "Gemba": "гемба",
    "Muda": "муда",
    "Mura": "мура",
    "Muri": "мури",
    "ECRS": "и-си-ар-эс",
    "LCA": "эл-си-эй",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "На линии Гаурава каждую решётку динамика сажали резиновым молотком. Четыреста ударов в "
    "час на оператора. Больные запястья и дребезг слабых решёток на тесте. Знакомо? Тема "
    "урока — малозатратная автоматизация. Вы увидите, как простые безопасные устройства "
    "убирают повторы и ошибки без покупки целой линии роботов. Наш пример — Гаурав, инженер "
    "линии блютуз-колонок."
)
OUTRO_SCRIPT = (
    "Итак, три вывода. Сначала упрощайте и никогда не автоматизируйте потери. Выбирайте самое "
    "простое безопасное решение, где безопасность — первые ворота. И докажите реальную "
    "пользу, а потом обслуживайте как любую машину. Задание на неделю. Найдите на линии одно "
    "повторяющееся движение и спросите, можно ли его устранить до автоматизации. Отличная "
    "работа! Дальше — муда, мура и мури."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Low Cost Automation Is",
        "points": [("Simple, reliable, economical devices", "простые, надёжные"),
                   ("Remove repetitive work and errors", "вы убираете повторы"),
                   ("No full automation needed", "без прыжка")],
        "example": "Gaurav's target: grille seating, done by hand with a rubber mallet.",
        "example_cue": "Цель Гаурава",
        "script": "Малозатратная автоматизация, или LCA, — это простые, надёжные и экономичные устройства. "
                  "С ними вы убираете повторы, предотвращаете ошибки и повышаете безопасность. И без прыжка "
                  "сразу к полностью автоматической линии. Это зажимы, направляющие, датчики и малые "
                  "пневмоцилиндры. Цель Гаурава — посадка решёток, всё ещё вручную, резиновым молотком. "
                  "Какие идеи ведут LCA?",
    },
    {
        "key": "p02", "num": 2, "title": "The Core Philosophy",
        "points": [("Automate the need, not the complexity", "Автоматизируйте потребность"),
                   ("Simplify before automating", "Упростите, прежде"),
                   ("Keep people in the loop", "Оставьте людей"),
                   ("Measure it, maintain it", "И измеряйте")],
        "example": "A fancy robot was quoted at ₹18 lakh. Gaurav asked: what does the job really need?",
        "example_cue": "Робота оценили",
        "script": "Хорошую LCA ведут несколько идей. Автоматизируйте потребность, а не сложность. Начните с "
                  "проблемы и нужной функции. Упростите, прежде чем автоматизировать. Оставьте людей в "
                  "процессе, чтобы отклонения были видны. И измеряйте пользу, а потом поддерживайте её. "
                  "Робота оценили в восемнадцать лакхов рупий. Гаурав задал один вопрос. Что этой работе "
                  "действительно нужно?",
    },
    {
        "key": "p03", "num": 3, "title": "When LCA Makes Sense",
        "points": [("Frequent, repetitive motions", "повторяется каждый цикл"),
                   ("Ergonomic or safety risk", "вредит людям"),
                   ("Steps missed or done the wrong way", "шаги пропускают"),
                   ("Bottleneck, but no case for a robot", "узкое место")],
        "example": "Grille seating: every cycle, wrist strain, and uneven seating. All four boxes ticked.",
        "example_cue": "Посадка решёток подошла",
        "script": "LCA уместна, когда движение повторяется каждый цикл, много раз за смену. Когда работа "
                  "вредит людям или опасна. Когда шаги пропускают, путают или ставят не туда. И когда есть "
                  "узкое место, а полная автоматизация не окупится. Подходит и для изделий с неясным "
                  "объёмом. Посадка решёток подошла по всем пунктам. Но чем малая цена не должна стать "
                  "никогда?",
    },
    {
        "key": "p04", "num": 4, "title": "Low Cost, Never Low Safety",
        "points": [("Safety is the first design gate", "Безопасность — первые ворота"),
                   ("Guards, stops, risk assessment", "Ограждения, аварийные стопы"),
                   ("A normal sensor isn't a safety device", "обычный датчик")],
        "example": "Gaurav's rule: no device runs until the safety team signs the risk assessment.",
        "example_cue": "Правило Гаурава",
        "script": "Малая цена никогда не значит малую безопасность или слабую инженерию. Безопасность — "
                  "первые ворота проекта, раньше цены и скорости. Ограждения, аварийные стопы, оценка "
                  "рисков и электронормы действуют по-прежнему. И помните: обычный датчик или контроллер не "
                  "становится сам защитным устройством. Правило Гаурава простое. Устройство не работает, "
                  "пока служба безопасности не подпишет оценку рисков. Какие бывают LCA?",
    },
    {
        "key": "p05", "num": 5, "title": "Levels of LCA",
        "points": [("Mechanical: gravity, springs, guides", "Механические помощники"),
                   ("Pneumatic: clamps, presses, grippers", "Пневматические помощники"),
                   ("Sensors and simple controls", "Датчики видят"),
                   ("Pick the lowest level that works", "Выбирайте самый низкий")],
        "example": "Manual → assisted → semi-automatic → automatic.",
        "example_cue": "Представьте лестницу",
        "script": "Уровней несколько. Механические помощники используют силу тяжести, пружины, рычаги и "
                  "направляющие, совсем без энергии. Пневматические помощники зажимают или прессуют малыми "
                  "цилиндрами. Датчики видят наличие, положение или порядок, а простое управление ведёт "
                  "шаги. Представьте лестницу от ручного до автомата. Выбирайте самый низкий уровень, "
                  "который безопасно решает задачу. С чего начать?",
    },
    {
        "key": "p06", "num": 6, "title": "The LCA Method",
        "points": [("Observe and measure", "Наблюдайте реальную работу"),
                   ("Simplify, then define the function", "упростите её"),
                   ("Concept, risk review, prototype", "эскиз концепции"),
                   ("Validate, standardize, replicate", "проверьте, стандартизируйте")],
        "example": "Gaurav's baseline: 28 s cycle, 18 loose grilles per 1,000 speakers.",
        "example_cue": "Исходно у Гаурава",
        "script": "Следуйте чёткому методу. Наблюдайте реальную работу, измерьте время, движения, дефекты и "
                  "риск. Затем упростите её и точно определите функцию устройства. Дальше эскиз концепции, "
                  "разбор рисков и прототип. Наконец, проверьте, стандартизируйте и копируйте, где "
                  "подходит. Исходно у Гаурава был цикл двадцать восемь секунд и восемнадцать слабых "
                  "решёток на тысячу. Что первым делом?",
    },
    {
        "key": "p07", "num": 7, "title": "ECRS Before Automation",
        "points": [("Eliminate, combine, rearrange, simplify", "Устранить, объединить"),
                   ("Only then automate", "Только потом"),
                   ("Automated waste is still waste", "Автоматизированные потери")],
        "example": "Gaurav eliminated a separate tap-test step: the new press would confirm seating itself.",
        "example_cue": "Гаурав нашёл",
        "script": "Сначала упрощайте по ECRS. Устранить, объединить, переставить, упростить. Только потом "
                  "автоматизируйте остальное. Почему? Автоматизированные потери — всё равно потери. Просто "
                  "быстрее, дороже и их труднее менять. Гаурав нашёл шаг, который надо устранить первым. "
                  "Операторы снова стучали по каждой решётке, просто для проверки. Хороший пресс сам "
                  "подтвердит посадку. Что он увидел на гембе?",
    },
    {
        "key": "p08", "num": 8, "title": "Gaurav's Opportunity",
        "points": [("Repeated motion every cycle", "одно движение"),
                   ("Uneven force, uneven seating", "с разной силой"),
                   ("Wrist strain, every shift", "жаловались на запястья")],
        "example": "Loose grilles: 18 per 1,000 speakers, all found at the rattle test.",
        "example_cue": "Слабых решёток",
        "script": "На гембе он увидел одно движение каждый цикл. Взять молоток, обстучать решётку, "
                  "проверить, положить молоток. Каждый оператор бил с разной силой, и посадка менялась. "
                  "Часть решёток сидела слабо и дребезжала на тесте. А к середине смены операторы "
                  "жаловались на запястья. Слабых решёток было восемнадцать на тысячу колонок. Какую "
                  "технологию выбрали бы вы?",
    },
    {
        "key": "p09", "num": 9, "title": "Choose Simple Technology",
        "points": [("Match technology to the function", "Выбирайте по функции"),
                   ("Fewest parts, standard parts", "Меньше деталей"),
                   ("Easy to clean, adjust and fix", "Пусть его легко")],
        "example": "Gaurav's choice: a small air cylinder, a locating nest and one presence sensor.",
        "example_cue": "Гаурав выбрал",
        "script": "Выбирайте по функции, а не потому, что это выглядит передово. Думайте о точности, "
                  "времени цикла, среде и о том, кто будет обслуживать. Меньше деталей, и стандартные, где "
                  "можно. Пусть его легко чистить, настраивать и чинить. И пусть его состояние видно с "
                  "одного взгляда. Гаурав выбрал малый пневмоцилиндр, ложемент и один датчик наличия. Как "
                  "сделать это безопасным?",
    },
    {
        "key": "p10", "num": 10, "title": "Design It Safe",
        "points": [("Find pinch points and stored energy", "Ищите места защемления"),
                   ("Guards and two-hand start", "Добавьте ограждения"),
                   ("Safe stop, safe restart", "После остановки")],
        "example": "A two-hand start keeps both hands out of the press zone. Air pressure releases on stop.",
        "example_cue": "У пресса Гаурава",
        "script": "Ищите места защемления, раздавливания, подвижные части и запас сжатого воздуха. Добавьте "
                  "ограждения и пуск, держащий руки вдали от опасности. После остановки или потери воздуха "
                  "устройство должно стать безопасным, а не запуститься само. У пресса Гаурава пуск двумя "
                  "руками, обе руки в стороне. При любой остановке давление сбрасывается. Пройдут ли её "
                  "ваши приспособления?",
    },
    {
        "key": "p11", "num": 11, "title": "Gaurav's Press",
        "points": [("Nest locates the speaker", "Ложемент каждый раз"),
                   ("Sensor confirms the grille is present", "Датчик подтверждает"),
                   ("Controlled force, OK or not-OK lamp", "контролируемой силой")],
        "example": "No grille, no press. Wrong position, no press. Seated: green lamp.",
        "example_cue": "Нет решётки",
        "script": "Вот что он построил. Ложемент каждый раз фиксирует колонку одинаково. Датчик "
                  "подтверждает, что решётка на месте и в позиции. Затем цилиндр давит с контролируемой "
                  "силой, а лампа показывает годно или негодно. Нет решётки — нет нажима. Не та позиция — "
                  "нет нажима. Села верно — зелёный свет. Оператор ставит и снимает, остальное делает "
                  "пресс. Насколько стало быстрее?",
    },
    {
        "key": "p12", "num": 12, "title": "Count the Real Gain",
        "points": [("Cycle time: 28 s down to 22 s", "Время цикла упало"),
                   ("Theoretical output: about 35 more an hour", "около тридцати пяти"),
                   ("Include stops and recovery", "Учитывайте загрузку")],
        "example": "Real-world check: two short jams a shift, one minute each. The gain held.",
        "example_cue": "Гаурав две недели",
        "script": "Время цикла упало с двадцати восьми секунд до двадцати двух. В теории это около тридцати "
                  "пяти колонок в час больше. Но одной теории не верьте. Быстрый пост с частыми остановками "
                  "может тормозить всю линию. Учитывайте загрузку, выгрузку, мелкие остановки, заклинивания "
                  "и устранение сбоев. Гаурав две недели мерил реальный выпуск. Было два коротких "
                  "заклинивания за смену, около минуты каждое. Выигрыш удержался. Но стоил ли он денег?",
    },
    {
        "key": "p13", "num": 13, "title": "Cost and Payback",
        "points": [("Total cost of ownership", "Считайте полную стоимость"),
                   ("Net benefit, validated", "Считайте только"),
                   ("Payback = investment ÷ monthly benefit", "Окупаемость — это")],
        "example": "₹1.2 lakh invested ÷ ₹30,000 net benefit a month = 4-month payback.",
        "example_cue": "Пресс Гаурава стоил",
        "script": "Считайте полную стоимость владения. Это проект, детали, монтаж, обучение, воздух, "
                  "запчасти и обслуживание. Считайте только проверяемую пользу, например меньше переделок и "
                  "освобождённое время. Окупаемость — это вложения, делённые на чистую пользу за месяц. "
                  "Пресс Гаурава стоил одну целую две десятых лакха рупий. Он экономил тридцать тысяч в "
                  "месяц. Окупаемость — четыре месяца. Как держать его в работе?",
    },
    {
        "key": "p14", "num": 14, "title": "Validate and Maintain",
        "points": [("Trial all models and shifts", "Испытайте его"),
                   ("Preventive maintenance and spares", "Дайте ему план обслуживания"),
                   ("Clear fault codes and recovery", "Пишите понятные коды")],
        "example": "Loose grilles: 18 → 2 per 1,000. Wrist complaints: none in 60 days.",
        "example_cue": "Слабых решёток стало",
        "script": "Испытайте его на разных моделях и сменах до завершения. Проверьте безопасность, "
                  "качество, скорость, надёжность и как легко операторы устраняют сбой. Дайте ему план "
                  "обслуживания, важные запчасти и проверки датчиков. Пишите понятные коды ошибок, чтобы "
                  "наладчики чинили быстро. Слабых решёток стало не восемнадцать, а две на тысячу. И ни "
                  "одной жалобы на запястья за шестьдесят дней. Каких ошибок избегать?",
    },
    {
        "key": "p15", "num": 15, "title": "Mistakes and Your Next Step",
        "points": [("Automating a process you don't understand", "Автоматизировать процесс"),
                   ("Choosing technology first", "Выбирать технологию"),
                   ("Forgetting maintenance and spares", "Забывать")],
        "example": "Gaurav's press now runs on three lines, copied after checking each one fits.",
        "example_cue": "Пресс Гаурава теперь",
        "script": "Остерегайтесь частых ошибок. Автоматизировать процесс, который вы не понимаете. Выбирать "
                  "технологию раньше, чем определена проблема. Забывать об обслуживании, запчастях и "
                  "устранении сбоев. Заявлять теоретическую экономию, которую вы не проверили. Игнорировать "
                  "слова операторов. И не обновлять потом стандарты. Пресс Гаурава теперь на трёх линиях, "
                  "скопирован после проверки каждой. Какую повторяющуюся работу вы изучите первой?",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Simple devices", "icon": "gear", "with": 0},
        {"label": "Less repetition, fewer errors", "icon": "check", "with": 1},
        {"label": "No full robot line", "icon": "scale", "tone": "good", "with": 2}],
        "then": {"type": "stat", "value": 400, "icon": "hand", "label": "mallet taps an hour",
                 "unit": "per operator", "with": "example"}},
    "p02": {"type": "icons", "items": [
        {"label": "Need, not complexity", "icon": "key", "with": 0},
        {"label": "Simplify first", "icon": "shape", "with": 1},
        {"label": "People in the loop", "icon": "person", "with": 2},
        {"label": "Measure, maintain", "icon": "wrench", "tone": "good", "with": 3}]},
    "p03": {"type": "icons", "items": [
        {"label": "Repetitive", "icon": "sequence", "with": 0},
        {"label": "Ergonomic risk", "icon": "warning", "with": 1},
        {"label": "Missed steps", "icon": "cross", "with": 2},
        {"label": "Bottleneck", "icon": "clock", "with": 3}]},
    "p04": {"type": "flow", "items": [
        {"label": "Safety gate first", "icon": "shield", "tone": "good", "with": 0},
        {"label": "Guards, e-stops, risk review", "icon": "lock", "with": 1},
        {"label": "Signed before it runs", "icon": "clipboard", "with": "example"}]},
    "p05": {"type": "ladder", "top": "AUTOMATIC", "bottom": "MANUAL", "items": [
        {"label": "Sensors and simple controls", "icon": "sensor", "with": 2},
        {"label": "Pneumatic assist", "icon": "gear", "with": 1},
        {"label": "Mechanical assist", "icon": "shape", "with": 0},
        {"label": "Manual", "icon": "hand", "with": 3}]},
    "p06": {"type": "steps", "items": [
        {"label": "Observe, measure", "with": 0}, {"label": "Simplify, define", "with": 1},
        {"label": "Concept, risk, prototype", "with": 2}, {"label": "Validate, standardize, copy", "with": 3}]},
    "p07": {"type": "steps", "items": [
        {"label": "Eliminate", "with": 0}, {"label": "Combine", "with": 0},
        {"label": "Rearrange", "with": 0}, {"label": "Simplify", "with": 0},
        {"label": "Then automate", "with": 1}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Re-tap every grille", "sub": "Eliminated", "icon": "cross", "tone": "bad", "with": "example"},
            {"label": "Press confirms seating", "sub": "Built in", "icon": "check", "tone": "good", "with": "example"}]}},
    "p08": {"type": "flow", "items": [
        {"label": "Same motion every cycle", "icon": "hand", "tone": "bad", "with": 0},
        {"label": "Uneven force", "icon": "scale", "tone": "bad", "with": 1},
        {"label": "Wrist strain", "icon": "warning", "tone": "bad", "with": 2}],
        "then": {"type": "stat", "value": 18, "icon": "wave", "label": "loose grilles per 1,000",
                 "unit": "found at the rattle test", "with": "example"}},
    "p09": {"type": "icons", "items": [
        {"label": "Air cylinder", "icon": "gear", "with": "example"},
        {"label": "Locating nest", "icon": "shape", "with": "example"},
        {"label": "Presence sensor", "icon": "sensor", "with": "example"}]},
    "p10": {"type": "icons", "items": [
        {"label": "Pinch points", "icon": "warning", "tone": "bad", "with": 0},
        {"label": "Two-hand start", "icon": "hand", "with": 1},
        {"label": "Air released on stop", "icon": "lock", "tone": "good", "with": 2}]},
    "p11": {"type": "flow", "items": [
        {"label": "Nest locates", "icon": "shape", "with": 0},
        {"label": "Sensor confirms", "icon": "sensor", "with": 1},
        {"label": "Controlled press", "icon": "gear", "with": 2},
        {"label": "Green: seated", "icon": "check", "tone": "good", "with": "example"}]},
    "p12": {"type": "compare", "before": {"label": "Mallet", "value": 28}, "after": {"label": "Press", "value": 22},
            "suffix": " s", "unit": "cycle time per speaker", "note": "About 35 more an hour, in theory", "with": 0},
    "p13": {"type": "bars", "label": "", "note": "Savings so far, ₹ thousand: paid back in month 4", "with": "example", "items": [
        {"label": "Month 1", "value": 30, "with": "example"},
        {"label": "Month 2", "value": 60, "with": "example"},
        {"label": "Month 3", "value": 90, "with": "example"},
        {"label": "Month 4", "value": 120, "tone": "good", "with": "example"}]},
    "p14": {"type": "compare", "before": {"label": "Mallet", "value": 18}, "after": {"label": "Press", "value": 2},
            "unit": "loose grilles per 1,000 speakers", "note": "No wrist complaints in 60 days", "with": "example"},
    "p15": {"type": "icons", "items": [
        {"label": "Automating the unknown", "icon": "cross", "tone": "bad", "with": 0},
        {"label": "Technology first", "icon": "gear", "tone": "bad", "with": 1},
        {"label": "No spares, no PM", "icon": "wrench", "tone": "bad", "with": 2},
        {"label": "Copied to 3 lines", "icon": "check", "tone": "good", "with": "example"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "Before adding any automation to a manual step, what should you do first?",
        "options": ["Buy the fastest machine available",
                    "Simplify it with ECRS, and eliminate waste",
                    "Ask operators to work faster"],
        "correct": 1,
        "explanation": "Simplify first: eliminate, combine, rearrange and simplify. Automated waste is still "
                       "waste, just faster and harder to change.",
        "q_script": "Быстрая проверка. Что сделать прежде, чем автоматизировать ручной шаг? Подумайте пару "
                    "секунд.",
        "a_script": "Упростите по ECRS, устраните потери. Автоматизированные потери — тоже потери, только "
                    "быстрее и менять их труднее.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "A new LCA station saves 6 seconds on paper, but jams ten times a shift. What should the "
                    "team do?",
        "options": ["Roll it out: the cycle time is better",
                    "Measure real output with the stops, and fix reliability first",
                    "Remove the sensor so it jams less"],
        "correct": 1,
        "explanation": "Theoretical cycle time isn't real capacity. Include jams and recovery, fix reliability, "
                       "and only then roll it out. Removing a sensor would weaken quality control.",
        "q_script": "Ещё один, теперь ситуация. Новый пост экономит шесть секунд на бумаге. Но заклинивает "
                    "десять раз за смену. Что делать команде? Подумайте.",
        "a_script": "Измерьте реальный выпуск с учётом остановок и сначала исправьте надёжность. Теория — не "
                    "мощность, а снять датчик значит лишь ослабить качество.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
