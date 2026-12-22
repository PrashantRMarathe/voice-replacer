"""skill_matrix in Russian, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Russian neural female voice (ru-RU-SvetlanaNeural).

  bash tools/build_hindi.sh skill_matrix_ru --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "sk_ru"
NAME = "skill_matrix_ru"
LANG = "ru"
VOICE = "ru-RU-SvetlanaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Russian script for the voice. Longest first.
SPOKEN = {
    "Skill Training Matrix": "матрица навыков",
    "One Point Lesson": "уан пойнт лессон",
    "Dojo": "додзё",
    "TAKT": "такт",
    "SOP": "эс-о-пи",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Понедельник, утро. Бала заболел. Только он умеет настраивать фокус объектива. К десяти "
    "вся ячейка камер стоит. Знакомо? Тема урока — матрица навыков. Вы увидите, кто какую "
    "работу реально может делать, где пробелы и как их закрыть. Наш пример — Викрам, лидер "
    "ячейки. Он строит матрицу для своей команды."
)
OUTRO_SCRIPT = (
    "Итак, три вещи. Матрица навыков показывает доказанное умение, а не посещаемость. "
    "Считайте допущенных дублёров на каждой критичной работе, в каждой смене. И держите её "
    "живой, с доказательствами за каждой оценкой. Задание на неделю. Выпишите три самых "
    "критичных поста и посчитайте допущенных на каждом. Отличная работа! Дальше — время "
    "такта, ритм вашей линии."
)

# One story thread: Vikram's network-camera cell. Operators Asha, Bala, Chitra,
# Deepa; skills ESD, PCB assembly, lens focus, test, packing; L0-L4, L3 = qualified.
# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What a Skill Matrix Is",
        "points": [("Who can do which job, and how well", "кто может делать"),
                   ("The proven level for each person", "Она показывает подтверждённый уровень"),
                   ("The gaps", "И она показывает пробелы"),
                   ("Not an attendance sheet", "Это не табель")],
        "example": "Vikram's cell: board assembly, lens focus, test and packing — with approved backups for "
                   "each.",
        "example_cue": "В ячейке Викрама есть",
        "script": "Главная идея. Матрица навыков — наглядная запись того, кто может делать какую работу и "
                  "насколько хорошо. Она показывает подтверждённый уровень каждого на каждой операции. И "
                  "она показывает пробелы. Это не табель и не список курсов. В ячейке Викрама есть сборка "
                  "плат, фокус объектива, тест и упаковка. Его матрица показывает утверждённых дублёров для "
                  "каждой. Почему это так важно на вашей линии?",
    },
    {
        "key": "p02", "num": 2, "title": "Why It Matters",
        "points": [("Plan staffing, cover absences, balance", "Мастера по ней планируют"),
                   ("Confirm competence on critical steps", "Качество по ней подтверждает"),
                   ("A clear path to grow", "А люди видят")],
        "example": "Skilled at feeder setup ≠ authorized to release a program. Two different skills.",
        "example_cue": "Техник может уметь",
        "script": "Потому что она связывает ваших людей с вашими результатами. Мастера по ней планируют "
                  "смены, закрывают отсутствия и балансируют линию. Качество по ней подтверждает, кто "
                  "компетентен на критичных шагах. А люди видят ясный путь роста. Тонкий момент. Техник "
                  "может уметь настраивать питатели, но не иметь права выпускать программу. Это два разных "
                  "навыка. Какие три поста пострадают сильнее всего без их единственного эксперта?",
    },
    {
        "key": "p03", "num": 3, "title": "Matrix Structure",
        "points": [("Rows: people", "Люди — в строках"),
                   ("Columns: skills", "Навыки — в столбцах"),
                   ("Each cell: level + last assessed", "Каждая клетка показывает"),
                   ("Each skill linked to its SOP", "Каждый навык связан"),
                   ("Don't lump tasks into one skill", "Не сваливайте разные задачи")],
        "example": "Production keeps it current; trainers assess; Quality validates the critical skills.",
        "example_cue": "Производство ведёт матрицу",
        "script": "Структура простая. Люди — в строках. Навыки — в столбцах. Каждая клетка показывает "
                  "уровень человека и дату последней оценки. Каждый навык связан со своей SOP и показывает "
                  "свою критичность. Производство ведёт матрицу. Тренеры оценивают, а Качество подтверждает "
                  "критичные навыки. И правило. Не сваливайте разные задачи в один навык, чтобы таблица "
                  "выглядела полной. Что же значат уровни?",
    },
    {
        "key": "p04", "num": 4, "title": "Proficiency Levels L0–L4",
        "points": [("L0 not trained", "Уровень ноль"),
                   ("L1 understands safety and sequence", "Уровень один"),
                   ("L2 works under supervision", "Уровень два"),
                   ("L3 qualified to work alone", "Уровень три"),
                   ("L4 trains others, troubleshoots", "Уровень четыре")],
        "example": "A level isn't a permit: machine and safety authorization are recorded separately.",
        "example_cue": "Но уровень — не допуск",
        "script": "Берите шкалу из пяти уровней. Уровень ноль — не обучен. Уровень один — вы понимаете "
                  "безопасность, порядок и главные риски. Уровень два — можете делать под надзором. Уровень "
                  "три — допущены работать сами, в пределах времени цикла и качества. Уровень четыре — "
                  "можете обучать и решать проблемы. Но уровень — не допуск. Допуск к станку и по "
                  "безопасности ведут отдельно. Какие навыки первыми?",
    },
    {
        "key": "p05", "num": 5, "title": "Find the Critical Skills",
        "points": [("Map every step and its SOP", "Запишите каждый шаг"),
                   ("Flag safety, quality, customer impact", "Отметьте навыки"),
                   ("Rate impact, difficulty, backups", "Оцените влияние"),
                   ("Minimum qualified headcount per shift", "задайте минимум допущенных")],
        "example": "Vikram's cell: lens focus and firmware flashing rank highest; carton handling ranks "
                   "lower.",
        "example_cue": "У Викрама",
        "script": "Начните с карты процесса. Запишите каждый шаг и SOP, которая им управляет. Отметьте "
                  "навыки, где ошибка бьёт по безопасности, качеству или клиенту. Оцените влияние, "
                  "сложность освоения и число дублёров. У Викрама выше всего фокус объектива и прошивка. "
                  "Ошибка в настройке там дойдёт до клиента. Работа с коробками ниже. Для каждого "
                  "критичного навыка задайте минимум допущенных людей на смену.",
    },
    {
        "key": "p06", "num": 6, "title": "Assessing Real Skill",
        "points": [("Brief theory check", "Кратко проверьте теорию"),
                   ("Watch real cycles + one abnormal situation", "Наблюдайте несколько реальных циклов"),
                   ("Record date, assessor, results", "Запишите дату")],
        "example": "A test operator passed the theory but kept missing failed serial scans — she stays at "
                   "level two.",
        "example_cue": "Одна из операторов теста Викрама",
        "script": "Как узнать, что человек правда на третьем уровне? Проверьте, что он реально умеет. "
                  "Кратко проверьте теорию, затем смотрите практику. Наблюдайте несколько реальных циклов и "
                  "хотя бы одну нештатную ситуацию. Запишите дату, оценщика и результат. Одна из операторов "
                  "теста Викрама легко сдала теорию. Но она пропускала сбойные сканы серийных номеров. Пока "
                  "она остаётся на втором уровне. Когда оценивать снова?",
    },
    {
        "key": "p07", "num": 7, "title": "Training Needs & Gaps",
        "points": [("Reassess after absence or changes", "Снова оценивайте после"),
                   ("Need = required level − proven level", "Это разрыв"),
                   ("Count qualified people vs positions", "Сравните число допущенных людей"),
                   ("Find single points of failure", "Ищите единичные точки")],
        "example": "Vikram's shift needs 4 qualified firmware operators and has 2: a gap of 2.",
        "example_cue": "Смене Викрама нужны",
        "script": "Снова оценивайте после долгого отсутствия, смены процесса или повторных дефектов. Затем "
                  "определите потребность в обучении. Это разрыв между нужным и подтверждённым уровнем. "
                  "Сравните число допущенных людей с постами, которые надо закрыть. Смене Викрама нужны "
                  "четыре допущенных оператора прошивки. У него два. Разрыв — два. Ищите единичные точки "
                  "отказа, как Бала на фокусе. Как закрыть разрыв?",
    },
    {
        "key": "p08", "num": 8, "title": "Training Methods",
        "points": [("Structured on-the-job training", "структурно, прямо на рабочем месте"),
                   ("Independent assessor checks the result", "Независимый оценщик"),
                   ("Dojo: safe practice off the line", "Додзё — учебная зона"),
                   ("One Point Lessons for key points", "Одноточечные уроки закрепляют")],
        "example": "Vikram's packing Dojo uses wrong labels and missing accessories on purpose.",
        "example_cue": "В додзё упаковки у Викрама",
        "script": "Обучайте людей структурно, прямо на рабочем месте. Тренер готовится, показывает в "
                  "стандартном темпе, а ученик практикуется с обратной связью. Независимый оценщик "
                  "проверяет результат. Додзё — учебная зона вне линии, где можно безопасно практиковаться. "
                  "В додзё упаковки у Викрама нарочно лежат неверные этикетки и нет аксессуаров. "
                  "Одноточечные уроки закрепляют ключевые моменты. И учите реагировать на проблемы, а не "
                  "только обычным шагам.",
    },
    {
        "key": "p09", "num": 9, "title": "The 90-Day Training Plan",
        "points": [("Days 1–30: map, define levels, assess", "В первые тридцать дней"),
                   ("Days 31–60: train the critical gaps", "В следующие тридцать"),
                   ("Days 61–90: certify backups, scale up", "В последние тридцать")],
        "example": "Vikram's first priority: get a second lens focus expert qualified.",
        "example_cue": "Первый приоритет Викрама",
        "script": "Каждому плану обучения нужны владельцы, сроки и ясный результат. Вот вариант на "
                  "девяносто дней. В первые тридцать дней опишите навыки, задайте уровни и оцените текущее "
                  "состояние. В следующие тридцать обучите критичным пробелам и проверьте переход людей на "
                  "третий уровень. В последние тридцать сертифицируйте дублёров и расширяйте. Первый "
                  "приоритет Викрама был ясен. Допустить второго эксперта по фокусу. А ваш?",
    },
    {
        "key": "p10", "num": 10, "title": "Matrix KPIs",
        "points": [("Покрытие допуском", "Покрытие допуском: сколько"),
                   ("Освоение навыков", "Освоение навыков: сколько"),
                   ("Доля кросс-обучения", "Доля кросс-обучения: люди"),
                   ("просроченные допуски", "считайте просроченные допуски")],
        "example": "18 of 24 critical positions covered = 75%. Calculate it per shift.",
        "example_cue": "У Викрама покрыто восемнадцать",
        "script": "Измеряйте реальную устойчивость, а не часы обучения. Покрытие допуском: сколько нужных "
                  "постов имеют допущенного человека. Освоение навыков: сколько плановых повышений "
                  "подтверждено. Доля кросс-обучения: люди, допущенные на две работы и больше. И считайте "
                  "просроченные допуски. У Викрама покрыто восемнадцать из двадцати четырёх критичных "
                  "постов. Это семьдесят пять процентов. Считайте по сменам: один человек не закроет два "
                  "поста сразу.",
    },
    {
        "key": "p11", "num": 11, "title": "Worked Example: Vikram's Cell",
        "points": [("Asha: board assembly L4", "Аша — на четвёртом уровне"),
                   ("Chitra now joins Bala: lens focus L3", "Читра теперь вместе"),
                   ("Chitra, Deepa: test L3+", "Читра и Дипа допущены"),
                   ("Next priority: another focus backup", "Каков следующий приоритет")],
        "example": "Focus + test at once: Bala on focus, Deepa on test. Chitra can't do both.",
        "example_cue": "Кто же закроет фокус",
        "script": "Вот матрица Викрама через девяносто дней. Аша — на четвёртом уровне по сборке плат. "
                  "Читра теперь вместе с Балой на третьем уровне по фокусу. Читра и Дипа допущены на тест. "
                  "Кто же закроет фокус и тест одновременно? Бала на фокусе, Дипа на тесте. Читра не "
                  "сделает оба сразу. Если Балы нет, Читра идёт на фокус. Каков следующий приоритет "
                  "обучения? Ещё один дублёр по фокусу.",
    },
    {
        "key": "p12", "num": 12, "title": "Link to Quality & Safety",
        "points": [("Level + authorization + SOP training", "только когда три вещи"),
                   ("Each skill tied to its SOP revision", "Привяжите каждый навык"),
                   ("Process change → reassess", "Когда процесс меняется"),
                   ("Training never replaces process design", "обучение не заменит")],
        "example": "Vikram's firmware technician was L3 on the old recipe — the new one changed critical "
                   "steps, so he was reassessed.",
        "example_cue": "Техник прошивки Викрама",
        "script": "Матрица навыков — защита качества. Работать одному на критичном шаге можно, только когда "
                  "три вещи актуальны. Уровень, допуск и обучение по SOP. Привяжите каждый навык к ревизии "
                  "его SOP. Когда процесс меняется, оценивайте снова. Техник прошивки Викрама был на "
                  "третьем уровне по старому рецепту. Новый изменил критичные шаги, и его оценили снова. И "
                  "помните: обучение не заменит хороший дизайн процесса. Поможет ли софт?",
    },
    {
        "key": "p13", "num": 13, "title": "Digital Matrix & Visual Board",
        "points": [("Unique codes for people and skills", "уникальные коды"),
                   ("Audit trail of every change", "ведите журнал"),
                   ("Reminders for expiring qualifications", "Ставьте напоминания"),
                   ("No self-approval of critical skills", "Никто не должен утверждать")],
        "example": "Vikram's dashboard warns him when an authorization is about to expire.",
        "example_cue": "Панель Викрама предупреждает",
        "script": "Да, если данным можно верить. Цифровая матрица связывает оценки, ревизии SOP и планы "
                  "смен. Дайте людям и навыкам уникальные коды и ведите журнал каждого изменения. Ставьте "
                  "напоминания об истекающих допусках. Никто не должен утверждать свой критичный навык. "
                  "Панель Викрама предупреждает, когда допуск скоро истечёт. И вопрос аудита. Покажете "
                  "доказательства за любой оценкой третьего уровня?",
    },
    {
        "key": "p14", "num": 14, "title": "Governance & Review",
        "points": [("Daily: qualified staffing at start-up", "Каждый день"),
                   ("Weekly: gaps, cross-training, overdue", "Каждую неделю"),
                   ("Monthly: coverage, people leaving", "Каждый месяц"),
                   ("Quarterly: assessor consistency", "Каждый квартал")],
        "example": "Seniority and attendance don't equal qualification.",
        "example_cue": "Стаж и посещаемость",
        "script": "Держите матрицу живой, с ровным ритмом проверок. Каждый день: критичные посты на запуске "
                  "заняты допущенными людьми. Каждую неделю: пробелы, кросс-обучение и просроченные оценки. "
                  "Каждый месяц: покрытие и риск ухода людей. Каждый квартал: оценщики ставят оценки "
                  "одинаково. Меняйте уровни, когда умение правда меняется, а не по календарю. Стаж и "
                  "посещаемость — не допуск. Готовы построить свою?",
    },
    {
        "key": "p15", "num": 15, "title": "Templates & Audit",
        "points": [("Matrix: skill, SOP rev, level, expiry", "В матрице"),
                   ("Assessment form: theory, cycles, safety", "Форма оценки"),
                   ("A training plan for each gap", "На каждый пробел"),
                   ("Audit cells against real work", "Затем проверьте")],
        "example": "Another supervisor should see who is qualified today, at a glance.",
        "example_cue": "Другой мастер должен",
        "script": "Ведите матрицу по контролируемому шаблону. В матрице: человек, навык, ревизия SOP, "
                  "уровень, дата оценки и срок. Форма оценки фиксирует теорию, наблюдённые циклы, проверки "
                  "безопасности и результат. На каждый пробел — план обучения. Затем проверьте. Выберите "
                  "несколько клеток и сверьте доказательства с реальной работой в цеху. Другой мастер "
                  "должен сразу видеть, кто допущен сегодня. Это живая система контроля, а не украшение.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Who does which job", "icon": "person"}, {"label": "Proven level", "icon": "check"},
        {"label": "The gaps", "icon": "warning", "tone": "bad"},
        {"label": "Not attendance", "icon": "cross", "tone": "bad"}]},
    "p02": {"type": "icons", "items": [
        {"label": "Staffing, absences", "icon": "calendar"},
        {"label": "Competence on critical steps", "icon": "shield"},
        {"label": "A path to grow", "icon": "chartUp", "tone": "good"}]},
    "p03": {"type": "matrix", "cols": ["Lens", "Fasten", "Test", "Pack"], "note": "Illustration: each cell is a proven level", "items": [
        {"label": "Person A", "cells": [3, 4, 2, None], "with": 0},
        {"label": "Person B", "cells": [1, 3, 3, 2], "with": 1},
        {"label": "Person C", "cells": [None, 2, 4, 3], "with": 2}]},
    "p04": {"type": "steps", "items": [
        {"label": "Not trained", "sub": "L0"}, {"label": "Understands", "sub": "L1"},
        {"label": "Supervised", "sub": "L2"}, {"label": "Works alone", "sub": "L3"},
        {"label": "Trains others", "sub": "L4"}]},
    "p05": {"type": "flow", "items": [
        {"label": "Map every step + SOP", "icon": "clipboard"},
        {"label": "Flag safety, quality, customer", "icon": "warning"},
        {"label": "Rate impact, difficulty, backups", "icon": "scale"},
        {"label": "Minimum qualified per shift", "icon": "person", "tone": "good"}],
        "then": {"type": "icons", "with": "example", "items": [
            {"label": "Lens focus", "sub": "Highest risk", "icon": "camera", "tone": "bad", "with": "example"},
            {"label": "Firmware flashing", "sub": "Highest risk", "icon": "chip", "tone": "bad", "with": "example"},
            {"label": "Carton handling", "sub": "Lower", "icon": "box", "with": "example"}]}},
    "p06": {"type": "icons", "items": [
        {"label": "Brief theory check", "icon": "clipboard", "with": 0},
        {"label": "Real cycles + one abnormal", "icon": "search", "with": 1},
        {"label": "Date, assessor, result", "icon": "calendar", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Theory: passed", "icon": "clipboard", "tone": "good", "with": "example"},
            {"label": "Real work: missed failed scans", "icon": "search", "tone": "bad", "with": "example"},
            {"label": "She stays at level 2", "icon": "person", "with": "example"}]}},
    "p07": {"type": "icons", "items": [
        {"label": "Reassess after changes", "icon": "sequence", "with": 0},
        {"label": "Need = required − proven", "icon": "count", "with": 1}],
        "then": {"type": "bars", "label": "", "note": "A gap of 2", "unit": "qualified firmware operators per shift", "with": "example", "items": [
            {"label": "Needed", "value": 4, "with": "example"},
            {"label": "Have", "value": 2, "tone": "bad", "with": "example"}]}},
    "p08": {"type": "icons", "items": [
        {"label": "On-the-job training", "icon": "person"}, {"label": "Independent assessor", "icon": "shield"},
        {"label": "Dojo", "sub": "Safe practice off the line", "icon": "tray"}, {"label": "One Point Lesson", "icon": "clipboard"}]},
    "p09": {"type": "timeline", "items": [
        {"label": "Map skills, define levels, assess", "sub": "Days 1–30", "icon": "clipboard"},
        {"label": "Train the critical gaps", "sub": "31–60", "icon": "person"},
        {"label": "Certify backups, scale up", "sub": "61–90", "icon": "check"}]},
    "p10": {"type": "icons", "items": [
        {"label": "Qualification coverage", "icon": "count"}, {"label": "Skill attainment", "icon": "chartUp"},
        {"label": "Cross-training rate", "icon": "sequence"}, {"label": "Expired qualifications", "icon": "clock", "tone": "bad"}],
        "then": {"type": "stat", "value": 75, "suffix": "%", "icon": "person", "label": "of critical positions covered",
                 "unit": "18 of 24: calculate it per shift", "with": "example"}},
    "p11": {"type": "matrix", "cols": ["Board", "Focus", "Test"], "note": "After 90 days. Focus + test at once: Bala and Deepa. Next: another focus backup.", "items": [
        {"label": "Asha", "cells": [4, None, None], "with": 0},
        {"label": "Bala", "cells": [None, 3, None], "with": 1},
        {"label": "Chitra", "cells": [None, 3, 3], "with": 1},
        {"label": "Deepa", "cells": [None, None, 3], "with": 2}]},
    "p12": {"type": "icons", "items": [
        {"label": "Level", "icon": "person", "with": 0}, {"label": "Authorization", "icon": "key", "with": 0},
        {"label": "SOP training", "icon": "clipboard", "with": 0},
        {"label": "Process change: reassess", "icon": "sequence", "with": 2}]},
    "p13": {"type": "icons", "items": [
        {"label": "Unique codes", "icon": "barcode"}, {"label": "Audit trail", "icon": "sequence"},
        {"label": "Expiry reminders", "icon": "clock"}, {"label": "No self-approval", "icon": "cross", "tone": "bad"}]},
    "p14": {"type": "timeline", "items": [
        {"label": "Qualified staffing at start-up", "sub": "Daily", "icon": "person"},
        {"label": "Gaps, cross-training, overdue", "sub": "Weekly", "icon": "calendar"},
        {"label": "Coverage, people leaving", "sub": "Monthly", "icon": "chartUp"},
        {"label": "Assessor consistency", "sub": "Quarterly", "icon": "scale"}]},
    "p15": {"type": "doc", "items": [
        {"label": "Skill matrix · Cell 2 · Rev C", "icon": "label", "with": 0},
        {"label": "Skill · SOP rev · level · expiry", "icon": "clipboard", "with": 0},
        {"label": "Assessment: theory, cycles, safety", "icon": "test", "with": 1},
        {"label": "A training plan for each gap", "icon": "calendar", "with": 2},
        {"label": "Audited against real work", "icon": "search", "with": 3}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p07",
        "question": "An operator has finished the training course but hasn't been assessed yet. Can they be "
                    "counted as L3?",
        "options": ["Yes — the course is complete", "No — L3 needs demonstrated, assessed performance",
                    "Yes, if they've worked there a long time"],
        "correct": 1,
        "explanation": "Attendance and seniority aren't competence. Level 3 means independent performance proven "
                       "by an assessment with evidence.",
        "q_script": "Быстрая проверка. Оператор прошёл курс, но ещё не оценён. Можно ли считать его третьим "
                    "уровнем? Подумайте пару секунд.",
        "a_script": "Нет. Третьему уровню нужна оценённая и подтверждённая работа. Посетить курс — не значит "
                    "быть допущенным.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "Only one person on the shift is qualified on lens focus, and output depends on it. What "
                    "should the cell leader do FIRST?",
        "options": ["Train everyone on every skill", "Qualify a backup for lens focus as the top priority",
                    "Ask the expert never to take leave", "Train low-risk skills first because they're quicker"],
        "correct": 1,
        "explanation": "A single-point dependency on a critical skill is the biggest risk. Prioritize qualifying "
                       "a backup there, then widen cross-training.",
        "q_script": "Ещё один, это сценарий. На смене только один человек допущен на фокус объектива, и от "
                    "него зависит вся ячейка. Что лидеру ячейки сделать сначала? Подумайте.",
        "a_script": "Сначала допустите дублёра на фокус объектива. Единичная точка отказа на критичном навыке "
                    "— главный риск. Затем шире кросс-обучение.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
