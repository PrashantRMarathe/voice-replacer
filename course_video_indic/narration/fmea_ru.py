"""fmea in Russian, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Russian neural female voice (ru-RU-SvetlanaNeural).

  bash tools/build_hindi.sh fmea_ru --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "fm_ru"
NAME = "fmea_ru"
LANG = "ru"
VOICE = "ru-RU-SvetlanaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Russian script for the voice. Longest first.
SPOKEN = {
    "Gemba": "гемба",
    "FMEA": "эф-эм-и-эй",
    "RPN": "ар-пи-эн",
    "SOP": "эс-о-пи",
    "5G": "пять-джи",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Шесть уличных радиоблоков вернулись с объекта, полные воды. В двух не было уплотнителя. "
    "В четырёх он был перекручен. Все прошли финальный контроль. Знакомо? В этом уроке вы "
    "изучите FMEA, анализ видов и последствий отказов. Вы увидите, как найти риски до клиента "
    "и сначала заняться самыми крупными. Наш пример — Аша, инженер по качеству на "
    "телеком-заводе."
)
OUTRO_SCRIPT = (
    "Итак, три вещи на память. Стройте чёткую цепочку: от последствия к виду отказа и к "
    "причине, которой вы управляете. Оценивайте по фактам и не давайте числу заменить "
    "суждение. Предпочитайте профилактику и докажите, что она работает, до переоценки. Ваше "
    "задание на неделю. Выберите один критичный шаг и запишите его цепочку отказа с командой. "
    "Отличная работа! Дальше вы изучите гемба, реальное место."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What FMEA Is",
        "points": [("How could it fail, and why?", "Он спрашивает, как"),
                   ("What would the effect be?", "каким будет последствие"),
                   ("Act before it reaches the customer", "Затем вы действуете")],
        "example": "Asha's target: the housing gasket on an outdoor 5G small cell.",
        "example_cue": "Цель Аши",
        "script": "FMEA — командный метод, чтобы думать до отказа. Он спрашивает, как продукт или процесс "
                  "может отказать и почему. Он спрашивает, каким будет последствие и какой контроль есть "
                  "сегодня. Затем вы действуете, пока отказ не дошёл до клиента. Это встроенное качество, а "
                  "не контроль. Цель Аши — уплотнитель корпуса уличной малой соты 5G. Какие слова вам "
                  "нужны?",
    },
    {
        "key": "p02", "num": 2, "title": "The Key Words",
        "points": [("Failure mode: how it fails", "Вид отказа"),
                   ("Effect: what the customer suffers", "Последствие"),
                   ("Cause: why it could happen", "Причина"),
                   ("Control and action", "Контроль предотвращает")],
        "example": "Mode: gasket twisted. Effect: water inside. Cause: no seating check.",
        "example_cue": "У Аши",
        "script": "Выучите пять слов. Вид отказа — как не выполняется требование. Последствие — что будет "
                  "со следующим процессом или клиентом. Причина — почему это может случиться. Контроль "
                  "предотвращает причину или обнаруживает отказ. А действие снижает риск. У Аши вид отказа "
                  "— перекрученный уплотнитель. Последствие — вода внутри. Угадаете причину?",
    },
    {
        "key": "p03", "num": 3, "title": "Types of FMEA",
        "points": [("System and design FMEA", "Системный и конструкторский"),
                   ("Process FMEA: manufacturing steps", "Процессный FMEA"),
                   ("Clear start and end boundaries", "Задайте чёткие границы")],
        "example": "Asha's scope: from gasket pick-up to the sealed, tested housing.",
        "example_cue": "Рамки Аши",
        "script": "Есть несколько типов. Системный и конструкторский FMEA смотрят на продукт и "
                  "взаимодействие деталей. FMEA оборудования смотрит на машины. Процессный FMEA смотрит на "
                  "шаги производства, его и используют большинство Лин-команд. Задайте чёткие границы, "
                  "чтобы работа была посильной. Рамки Аши: от взятия уплотнителя до герметичного "
                  "проверенного корпуса. Когда его составлять?",
    },
    {
        "key": "p04", "num": 4, "title": "When to Start or Update",
        "points": [("New product or process", "нового продукта"),
                   ("Any change: material, tool, layout", "любого изменения"),
                   ("After a complaint or escape", "после жалобы")],
        "example": "Asha updated hers the day the six wet radios came back.",
        "example_cue": "Аша обновила",
        "script": "Начните его для нового продукта или процесса. Обновляйте после любого изменения. Это "
                  "материал, оборудование, ПО, оснастка, планировка или метод. И обновляйте после жалобы "
                  "или когда узнали, что контроль не работает. FMEA двухлетней давности описывает завод, "
                  "которого уже нет. Аша обновила свой в день возврата мокрых радиоблоков. Кто его "
                  "составляет?",
    },
    {
        "key": "p05", "num": 5, "title": "The Team and the Inputs",
        "points": [("A cross-functional team", "Позовите производство"),
                   ("Включите опытных операторов", "операторов, знающих"),
                   ("Flow chart, data, work instructions", "Возьмите и входные данные"),
                   ("Visit the gemba before scoring", "идите на гемба")],
        "example": "At the gemba, Asha saw two gasket sizes sharing one bin.",
        "example_cue": "На гемба",
        "script": "Позовите производство, инженеров, качество, техобслуживание и испытания. Включите "
                  "опытных операторов, знающих реальную работу. Возьмите и входные данные. Схему процесса, "
                  "данные о дефектах, инструкции и извлечённые уроки. Затем идите на гемба, прежде чем "
                  "что-то оценивать. Сравните написанный метод с реальностью. На гемба Аша увидела два "
                  "размера уплотнителей в одном ящике. Что бы вы записали?",
    },
    {
        "key": "p06", "num": 6, "title": "The Seven Steps",
        "points": [("Plan, structure, function", "Спланируйте рамки"),
                   ("Failure analysis", "проанализируйте отказы"),
                   ("Risk analysis", "оцените риск"),
                   ("Optimize and document", "действуйте")],
        "example": "Asha's team: one requirement and one failure chain at a time.",
        "example_cue": "Команда Аши",
        "script": "В методе семь шагов. Спланируйте рамки, постройте структуру и запишите, чего должен "
                  "достичь каждый шаг. Затем проанализируйте отказы и оцените риск. Наконец, действуйте и "
                  "задокументируйте изменения. Простое правило спасает совещания. Команда Аши брала одно "
                  "требование и одну цепочку отказа за раз. Как выглядит хорошее требование?",
    },
    {
        "key": "p07", "num": 7, "title": "Write Clear Functions",
        "points": [("An action verb plus a requirement", "как глагол плюс"),
                   ("Measurable, not vague", "Измеримо")],
        "example": "Weak: “Fit gasket.” Strong: “Place the correct gasket fully in the groove, with no twist "
                   "or damage.”",
        "example_cue": "Сравните",
        "script": "Пишите каждую функцию как глагол плюс проверяемое требование. Измеримо, а не "
                  "расплывчато. «Собрать правильно» ничего не говорит. Сравните. Установить уплотнитель. "
                  "Или: уложить нужный уплотнитель полностью в канавку, без перекрута и повреждений. Второе "
                  "точно говорит, как может быть отказ. Нет, не тот размер, не сел или перекручен. "
                  "Перепишете так свой шаг?",
    },
    {
        "key": "p08", "num": 8, "title": "The Failure Chain",
        "points": [("Effect: water ingress, field failure", "Последствие — вода"),
                   ("Mode: gasket missing or twisted", "Вид отказа — уплотнитель"),
                   ("Cause: something you can control", "Причина должна")],
        "example": "Cause: two gasket sizes in one bin, and no check that it's seated.",
        "example_cue": "Причины у Аши были",
        "script": "Теперь свяжите цепочку. Последствие — вода внутри и отказ радиоблока на опоре. Вид "
                  "отказа — уплотнитель отсутствует или перекручен. Причина должна быть тем, чем вы реально "
                  "управляете. Никогда не пишите «небрежность» или «человеческий фактор». Причины у Аши "
                  "были конкретны. Два размера уплотнителей в одном ящике. И никто не проверял посадку "
                  "уплотнителя. Теперь можно придумать решение. Но какой риск первый?",
    },
    {
        "key": "p09", "num": 9, "title": "Severity, Occurrence, Detection",
        "points": [("Severity: how bad the effect is", "Значимость"),
                   ("Occurrence: how often the cause happens", "Возникновение"),
                   ("Detection: how likely we catch it", "Обнаружение"),
                   ("Every score needs evidence", "Подкрепляйте оценки")],
        "example": "Gasket risk: Severity 8, Occurrence 5, Detection 6.",
        "example_cue": "Команда Аши дала",
        "script": "Вы оцениваете три вещи, обычно от одного до десяти. Значимость — насколько плохо "
                  "последствие. Возникновение — как часто случается причина при нынешней профилактике. "
                  "Обнаружение — насколько вероятно поймать её до выхода. Здесь десять значит, что вряд ли "
                  "поймаете. Подкрепляйте оценки данными, а не ощущениями. Команда Аши дала уплотнителю "
                  "восемь, пять и шесть. Сколько это вместе?",
    },
    {
        "key": "p10", "num": 10, "title": "Приоритетное число риска",
        "points": [("RPN = Severity × Occurrence × Detection", "Приоритетное число риска перемножает"),
                   ("8 × 5 × 6 = 240", "Это двести"),
                   ("A guide, not a verdict", "Но это ориентир")],
        "example": "Gasket RPN: 240, the highest on Asha's sheet.",
        "example_cue": "Самое высокое",
        "script": "Приоритетное число риска перемножает три оценки. Для уплотнителя восемь на пять на "
                  "шесть. Это двести сорок. Самое высокое число в таблице Аши. Но это ориентир, а не "
                  "приговор. Разные оценки дают одинаковое RPN. А командам хочется подогнать оценки под "
                  "лимит. На что ещё смотреть?",
    },
    {
        "key": "p11", "num": 11, "title": "Severity Comes First",
        "points": [("High severity needs action anyway", "Высокая значимость"),
                   ("High, medium, low action priority", "Многие команды теперь используют"),
                   ("Ask: is prevention or detection weak?", "И всегда спрашивайте")],
        "example": "A safety risk with RPN 90 can matter more than a cosmetic one at 200.",
        "example_cue": "Риск безопасности",
        "script": "Сначала — значимость. Высокая значимость требует действий, даже если RPN невелико. "
                  "Многие команды теперь используют приоритет действий: высокий, средний или низкий. "
                  "Высокий — действуйте или формально обоснуйте, почему нельзя. И всегда спрашивайте, какой "
                  "контроль слаб: профилактика или обнаружение. Риск безопасности на девяносто бывает "
                  "важнее косметического на двести. Согласны?",
    },
    {
        "key": "p12", "num": 12, "title": "Prevention vs Detection",
        "points": [("Prevention: stop the cause happening", "Профилактический контроль"),
                   ("Detection: catch it before release", "Контроль обнаружения"),
                   ("Automatic beats human judgment", "Автоматика бьёт")],
        "example": "Asha's only control: a final visual check. Detection, and a weak one.",
        "example_cue": "У Аши был лишь",
        "script": "Знайте, какой у вас контроль. Профилактический контроль не даёт причине возникнуть, как "
                  "ключ-деталь или блокировка рецепта. Контроль обнаружения ловит отказ до выпуска, как "
                  "датчик или тест. Спросите, проверяет ли он каждое изделие и можно ли его обойти. "
                  "Автоматика бьёт человеческое суждение почти всегда. У Аши был лишь финальный визуальный "
                  "осмотр. Обнаружение, и слабое. Что бы вы добавили?",
    },
    {
        "key": "p13", "num": 13, "title": "Choose Strong Actions",
        "points": [("Eliminate the cause", "Сначала устраните"),
                   ("Prevent it: lock, key, interlock", "Затем предотвратите"),
                   ("Improve detection", "Потом улучшите обнаружение"),
                   ("Training and checklists last", "Обучение и чек-листы")],
        "example": "Asha's actions: one gasket per keyed tray, a groove fixture, a presence sensor and a "
                   "leak test.",
        "example_cue": "Аша выбрала",
        "script": "Одни действия сильнее других. Сначала устраните причину конструкцией, если можете. Затем "
                  "предотвратите её замком, ключом или блокировкой. Потом уменьшите разброс. Потом улучшите "
                  "обнаружение автопроверкой. Обучение и чек-листы — последними, когда сильнее ничего нет. "
                  "Аша выбрала ключевой лоток с одним размером, фиксатор канавки, датчик наличия и тест на "
                  "утечку. Сработало?",
    },
    {
        "key": "p14", "num": 14, "title": "Verify, Then Rescore",
        "points": [("Prove it under real conditions", "докажите, что он работает"),
                   ("Severity stays 8: same effect", "Значимость осталась"),
                   ("Occurrence 5 → 2, Detection 6 → 2", "Возникновение упало"),
                   ("RPN 240 → 32", "RPN упало")],
        "example": "Proof first: the sensor caught every bad sample in a 500-unit trial.",
        "example_cue": "Доказательство Аши",
        "script": "Никогда не переоценивайте лишь потому, что купили датчик. Сначала докажите, что он "
                  "работает в реальных условиях. Доказательство Аши — испытание на пятьсот изделий. Датчик "
                  "поймал каждый плохой образец. Значимость осталась восемь: вода внутри так же плоха. "
                  "Возникновение упало до двух, обнаружение до двух. RPN упало с двухсот сорока до тридцати "
                  "двух. Работа закончена?",
    },
    {
        "key": "p15", "num": 15, "title": "Keep It Alive",
        "points": [("Update control plan, SOP, training", "Обновите план контроля, SOP"),
                   ("Review high risks every week", "Открытые высокие риски"),
                   ("Copy lessons to similar products", "Переносите уроки")],
        "example": "Asha's team copied the keyed tray to two other outdoor units.",
        "example_cue": "Команда Аши перенесла",
        "script": "Не совсем. FMEA — живой документ, а не бланк в папку. Обновите план контроля, SOP, "
                  "обучение и аудиты. Открытые высокие риски проверяйте каждую неделю, а всю таблицу после "
                  "любой жалобы. Переносите уроки на похожие продукты. Команда Аши перенесла ключевой лоток "
                  "на два других уличных блока. И ни один мокрый радиоблок с тех пор не вернулся. С чего "
                  "начнёте вы?",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "flow", "items": [
        {"label": "How could it fail?", "icon": "search", "with": 0},
        {"label": "What's the effect?", "icon": "warning", "with": 1},
        {"label": "Act first", "icon": "shield", "tone": "good", "with": 2}]},
    "p02": {"type": "icons", "items": [
        {"label": "Failure mode", "sub": "How it fails", "icon": "cross", "with": 0},
        {"label": "Effect", "sub": "What it causes", "icon": "warning", "with": 1},
        {"label": "Cause", "sub": "Why it happens", "icon": "search", "with": 2},
        {"label": "Control, action", "sub": "What stops it", "icon": "shield", "tone": "good", "with": 3}]},
    "p03": {"type": "icons", "items": [
        {"label": "System", "icon": "stack", "with": 0},
        {"label": "Design", "icon": "shape", "with": 0},
        {"label": "Process", "icon": "sequence", "tone": "good", "with": 1},
        {"label": "Boundaries", "icon": "pin", "with": 2}]},
    "p04": {"type": "icons", "items": [
        {"label": "New product or process", "icon": "box", "with": 0},
        {"label": "Any change", "icon": "gear", "with": 1},
        {"label": "Complaint or escape", "icon": "warning", "tone": "bad", "with": 2}]},
    "p05": {"type": "icons", "items": [
        {"label": "Cross-functional", "icon": "person", "with": 0},
        {"label": "Operators", "icon": "hand", "with": 1},
        {"label": "Data and flow", "icon": "clipboard", "with": 2},
        {"label": "Gemba first", "icon": "walk", "tone": "good", "with": 3}]},
    "p06": {"type": "steps", "items": [
        {"label": "Plan", "with": 0}, {"label": "Structure", "with": 0},
        {"label": "Function", "with": 0}, {"label": "Failure", "with": 1},
        {"label": "Risk", "with": 2}, {"label": "Optimize", "with": 3},
        {"label": "Document", "with": 3}]},
    "p07": {"type": "versus", "items": [
        {"label": "“Fit gasket”", "sub": "Vague", "icon": "cross", "tone": "bad", "with": "example"},
        {"label": "“Correct gasket, fully seated, no twist”", "sub": "Measurable", "icon": "check", "tone": "good", "with": "example"}]},
    "p08": {"type": "flow", "items": [
        {"label": "Effect", "sub": "Water ingress", "icon": "warning", "tone": "bad", "with": 0},
        {"label": "Failure mode", "sub": "Missing or twisted", "icon": "cross", "tone": "bad", "with": 1},
        {"label": "Cause", "sub": "Mixed bin, no seating check", "icon": "search", "with": "example"}]},
    "p09": {"type": "bars", "label": "", "note": "Severity · Occurrence · Detection, 1 to 10", "with": "example", "items": [
        {"label": "Sev.", "value": 8, "tone": "bad", "with": "example"},
        {"label": "Occ.", "value": 5, "with": "example"},
        {"label": "Det.", "value": 6, "with": "example"}]},
    "p10": {"type": "stat", "value": 240, "icon": "warning", "label": "RPN for the gasket",
            "unit": "8 × 5 × 6", "with": 1},
    "p11": {"type": "ladder", "top": "HIGH", "bottom": "LOW", "items": [
        {"label": "Act, or justify why not", "icon": "warning", "tone": "bad", "with": 1},
        {"label": "Review and improve", "icon": "search", "with": 1},
        {"label": "Maintain and monitor", "icon": "check", "tone": "good", "with": 1}]},
    "p12": {"type": "versus", "items": [
        {"label": "Detection", "sub": "Final visual check", "icon": "search", "with": 1},
        {"label": "Prevention", "sub": "Stop the cause", "icon": "key", "tone": "good", "with": 0}]},
    "p13": {"type": "ladder", "top": "STRONGEST", "bottom": "WEAKEST", "items": [
        {"label": "Eliminate by design", "icon": "shape", "with": 0},
        {"label": "Prevent: key, lock", "icon": "key", "with": 1},
        {"label": "Detect automatically", "icon": "sensor", "with": 2},
        {"label": "Train, checklist", "icon": "clipboard", "with": 3}]},
    "p14": {"type": "compare", "before": {"label": "Before", "value": 240}, "after": {"label": "After", "value": 32},
            "unit": "RPN for the gasket", "note": "Occurrence 5 → 2 · Detection 6 → 2", "with": 3},
    "p15": {"type": "flow", "items": [
        {"label": "Control plan, SOP", "icon": "clipboard", "with": 0},
        {"label": "Weekly risk review", "icon": "calendar", "with": 1},
        {"label": "Copy to similar units", "icon": "sequence", "tone": "good", "with": 2}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "Which is a useful FMEA cause?",
        "options": ["Operator carelessness",
                    "Two gasket sizes share one bin at the station",
                    "Water gets inside the radio"],
        "correct": 1,
        "explanation": "A useful cause is a specific condition you can control. Carelessness is blame, and water "
                       "inside is the effect.",
        "q_script": "Быстрая проверка. Какая из этих причин полезна для FMEA? Подумайте пару секунд.",
        "a_script": "Вторая. Это конкретное условие, которым можно управлять. Небрежность — просто обвинение, "
                    "а вода внутри — последствие.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "After adding a sensor and a leak test, the team wants to cut Severity from 8 to 4. Is "
                    "that right?",
        "options": ["Yes: the risk is lower now",
                    "No: Severity changes only if the effect changes",
                    "Yes, if the RPN stays under 100"],
        "correct": 1,
        "explanation": "Severity rates the effect. Water inside a radio is just as bad as before. The new "
                       "controls lower Occurrence and Detection, not Severity.",
        "q_script": "Ещё один, на этот раз ситуация. Добавив датчик и тест на утечку, команда хочет снизить "
                    "значимость с восьми до четырёх. Это верно? Подумайте.",
        "a_script": "Нет. Значимость оценивает последствие, а вода внутри так же плоха, как раньше. Новый "
                    "контроль снижает возникновение и обнаружение.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
