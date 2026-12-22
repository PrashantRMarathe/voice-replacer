"""qrqc in Russian, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Russian neural female voice (ru-RU-SvetlanaNeural).

  bash tools/build_hindi.sh qrqc_ru --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "qr_ru"
NAME = "qrqc_ru"
LANG = "ru"
VOICE = "ru-RU-SvetlanaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Russian script for the voice. Longest first.
SPOKEN = {
    "Root Cause Analysis": "анализ коренных причин",
    "QRQC": "кью-ар-кью-си",
    "FMEA": "эф-эм-и-эй",
    "5W2H": "пять-дабл-ю-два-эйч",
    "MES": "эм-и-эс",
    "SKU": "эс-кей-ю",
    "SOP": "эс-о-пи",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Десять утра. Камеры начинают проваливать тест фокуса. Кто-то сбрасывает тестер, и линия "
    "идёт дальше. К полудню целая смена подозрительных камер едет на склад. Знакомо? В этом "
    "уроке вы изучите QRQC, быстрое реагирование на проблемы качества. Вы увидите, как "
    "реагировать за минуты, защитить клиента и всё же найти истинную причину. Наш пример — "
    "Фархан, лидер по качеству на заводе камер."
)
OUTRO_SCRIPT = (
    "Итак, три вещи на память. Реагируйте быстро, но с доказательствами. Сначала сдерживайте "
    "и сверяйте каждую подозрительную единицу. И закрывайте проблему, только когда решение "
    "доказано в реальном производстве. Задание на неделю. Запишите первые тридцать минут "
    "плана реакции на один критичный дефект. Отличная работа, урок пройден. Дальше вы глубже "
    "изучите анализ коренных причин."
)

# Each page: title, 2-5 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What QRQC Is",
        "points": [("Detect it and make it visible", "Вы обнаруживаете её"),
                   ("Contain it to protect the customer", "Вы сдерживаете её"),
                   ("Find the cause with facts, prove the fix", "Затем находите причину"),
                   ("Speed never replaces evidence", "Скорость важна")],
        "example": "Line 4: QRQC starts by isolating the work order — not by resetting the tester.",
        "example_cue": "На четвёртой линии Фархана",
        "script": "Главная идея. QRQC — это быстрое реагирование на проблемы качества. Это чёткий порядок "
                  "реакции на проблему. Вы обнаруживаете её и делаете видимой. Вы сдерживаете её, чтобы "
                  "защитить клиента. Затем находите причину по фактам и доказываете, что решение работает. "
                  "Скорость важна, но не заменяет доказательств. На четвёртой линии Фархана QRQC начинается "
                  "с изоляции заказа. А не со сброса тестера. Что стоит за этим подходом?",
    },
    {
        "key": "p02", "num": 2, "title": "Core Principles",
        "points": [("Real place, real parts", "Идите на реальное место"),
                   ("Verified facts, never blame", "Опирайтесь на проверенные факты"),
                   ("React at once to customer or safety risk", "Реагируйте сразу"),
                   ("Containment ≠ permanent fix", "И отделяйте временное сдерживание")],
        "example": "Farhan's huddle starts with the failed camera on the table, next to its records.",
        "example_cue": "Летучка Фархана начинается",
        "script": "QRQC вырос у автопоставщиков. В основе — несколько принципов. Идите на реальное место и "
                  "смотрите на сами детали. Опирайтесь на проверенные факты, не на мнения или вину. "
                  "Реагируйте сразу на риск для клиента или безопасности. И отделяйте временное сдерживание "
                  "от постоянного решения. Летучка Фархана начинается с бракованной камеры на столе, рядом "
                  "с записями. Что бы вы положили на стол?",
    },
    {
        "key": "p03", "num": 3, "title": "Three Escalation Levels",
        "points": [("Level 1: line or shift reacts", "На первом уровне"),
                   ("Level 2: cross-functional team", "На втором уровне"),
                   ("Level 3: plant leaders, customer", "На третьем уровне"),
                   ("Escalate at once: safety, repeat escape", "Эскалируйте сразу")],
        "example": "Your site sets the escalation timings, based on risk.",
        "example_cue": "Сроки задаёт ваш завод",
        "script": "В хорошей системе QRQC три уровня. На первом уровне линия или смена находит проблему, "
                  "останавливает или отделяет и фиксирует факты. На втором уровне сводная команда "
                  "расследует и действует. На третьем уровне руководство завода даёт ресурсы или говорит с "
                  "клиентом. Эскалируйте сразу при риске безопасности или повторном пропуске. Сроки задаёт "
                  "ваш завод, исходя из риска. А что в первые минуты?",
    },
    {
        "key": "p04", "num": 4, "title": "The First 30 Minutes",
        "points": [("0–5 min: detect, find station & lot, isolate", "В первые пять минут"),
                   ("Then: tell lead & Quality, keep samples", "Затем сообщите мастеру смены"),
                   ("Then: find the last known good point", "Найдите последнюю точку"),
                   ("By 30 min: quarantine, record, assign", "К тридцатой минуте")],
        "example": "Never restart a critical process on a verbal okay.",
        "example_cue": "никогда не перезапускайте критичный процесс",
        "script": "Первые полчаса задают тон. В первые пять минут выявите проблему, найдите пост и партию, "
                  "остановите или изолируйте поток. Затем сообщите мастеру смены и качеству, сохраните "
                  "плохие и годные образцы. Найдите последнюю точку без брака. К тридцатой минуте отправьте "
                  "подозрительное в карантин, запишите число и ответственных. И никогда не перезапускайте "
                  "критичный процесс по устному «ок». Кому вы звоните первым?",
    },
    {
        "key": "p05", "num": 5, "title": "5W2H: Define the Problem",
        "points": [("What, where, when, who", "Что отказало, где"),
                   ("How detected, how many", "как обнаружили"),
                   ("Confirmed rejects vs suspect population", "Отделяйте подтверждённый брак")],
        "example": "Line 4: 24 of 800 cameras failed focus between 10:00 and noon, right after a lens "
                   "fixture changeover.",
        "example_cue": "На четвёртой линии двадцать четыре",
        "script": "Чёткая формулировка проблемы не даст гнаться не за тем. Используйте 5W2H. Что отказало, "
                  "где, когда, кто увидел, как обнаружили и сколько. Отделяйте подтверждённый брак от "
                  "подозрительной партии. Вот формулировка Фархана. На четвёртой линии двадцать четыре из "
                  "восьмисот камер не прошли фокус тем утром. Это началось сразу после переналадки оснастки "
                  "линз. Заметьте, это уже куда-то указывает. Но сначала, что с подозрительными изделиями?",
    },
    {
        "key": "p06", "num": 6, "title": "Containment & Reconciliation",
        "points": [("Find the suspect scope", "Определите подозрительный объём"),
                   ("Hold it: physically and in the system", "Заблокируйте эти запасы"),
                   ("Screen based on risk", "Проверяйте их с учётом риска"),
                   ("Reconcile every unit", "Затем сверьте каждую единицу")],
        "example": "2,000 suspect cameras: screened good + failed + waiting must add up exactly. No unit may "
                   "disappear.",
        "example_cue": "У Фархана было две тысячи",
        "script": "Сдерживание — это барьер, а не лечение. Определите подозрительный объём по серийному "
                  "номеру, заказу и смене. Заблокируйте эти запасы физически и в системе. Проверяйте их с "
                  "учётом риска. Затем сверьте каждую единицу. У Фархана было две тысячи подозрительных "
                  "камер. Большинство годные, часть с браком, остальные ещё ждали. Цифры должны сойтись "
                  "точно. Ни одна не должна просто исчезнуть. Где команда всё это ведёт?",
    },
    {
        "key": "p07", "num": 7, "title": "The QRQC Board & Huddle",
        "points": [("Risk, containment, cause, action, owner, date", "У каждой проблемы видны"),
                   ("Red open · amber verifying · green proven", "Красный — открыто"),
                   ("Bring real samples and trend charts", "Приносите реальные образцы"),
                   ("Nothing 'done' without proof", "остерегайтесь театра совещаний")],
        "example": "Farhan's 15-minute huddle: new problems, then containment, then actions and escalations.",
        "example_cue": "Фархан проводит пятнадцатиминутную",
        "script": "Доска QRQC — ваш центр управления. У каждой проблемы видны риск, сдерживание, причина, "
                  "мера, владелец и срок. Красный — открыто, жёлтый — на проверке, зелёный — только "
                  "доказанное закрытие. Фархан проводит пятнадцатиминутную летучку у доски каждую смену. "
                  "Сначала новые проблемы, затем сдерживание, действия и эскалации. Приносите реальные "
                  "образцы и тренды. И остерегайтесь театра совещаний. Что-то закрыто без доказательств?",
    },
    {
        "key": "p08", "num": 8, "title": "Root Cause with Evidence",
        "points": [("Five whys = a hypothesis, not proof", "Цепочка пяти почему"),
                   ("Reproduce the failure safely", "безопасно воспроизведите отказ"),
                   ("Brainstorm across the 6M", "Ищите причины в людях"),
                   ("Happened · escaped · system allowed", "Ищите три причины")],
        "example": "A fishbone alone isn't enough: each competing idea has to be tested.",
        "example_cue": "Затем проверьте конкурирующие идеи",
        "script": "Теперь ищите коренную причину по фактам. Цепочка пяти почему — это гипотеза, а не "
                  "доказательство. Если можно, безопасно воспроизведите отказ. Ищите причины в людях, "
                  "оборудовании, методе, материале, измерении и среде. Затем проверьте конкурирующие идеи. "
                  "Ищите три причины. Почему это случилось, почему пропустили, и что в системе допустило "
                  "оба. Видите, почему одной рыбьей кости мало?",
    },
    {
        "key": "p09", "num": 9, "title": "Corrective Action & Change Control",
        "points": [("Fix how it happened and how it escaped", "Работайте и с тем"),
                   ("Engineered controls over reminders", "Технические барьеры"),
                   ("Check cycle time, safety, false rejects", "Проверьте влияние"),
                   ("Update FMEA, SOP, training", "Затем обновите FMEA")],
        "example": "A verbal 'check the fixture' became a scan: each fixture linked to its approved recipe.",
        "example_cue": "На линии Фархана",
        "script": "Теперь устраните каждую доказанную причину. Работайте и с тем, как это случилось, и как "
                  "пропустили. Технические барьеры, вроде оснастки с ключом и блокировок по скану, лучше "
                  "напоминаний. Проверьте влияние на цикл, безопасность и ложный брак. Затем обновите FMEA, "
                  "SOP и обучение. На линии Фархана устное указание проверять оснастку стало сканом. Каждая "
                  "оснастка теперь связана с утверждённым рецептом. Когда же закрывать?",
    },
    {
        "key": "p10", "num": 10, "title": "Closure Criteria",
        "points": [("Installed ≠ proven", "Внедрить решение"),
                   ("Challenge: good, bad, borderline parts", "проверьте его на заведомо годных"),
                   ("Across shifts, models, changeovers", "Проверьте на разных сменах"),
                   ("Every suspect unit decided, then sign-off", "Убедитесь, что по каждой подозрительной")],
        "example": "Farhan's rule: ten production days with no repeat before the board turns green.",
        "example_cue": "Фархан ждёт десять",
        "script": "Вот ловушка. Внедрить решение — не значит доказать. Для закрытия проверьте его на "
                  "заведомо годных, плохих и пограничных деталях. Проверьте на разных сменах, моделях и "
                  "переналадках. Отслеживайте повторы и выход годных за заданный срок. Убедитесь, что по "
                  "каждой подозрительной единице есть решение. Затем качество и владелец подписывают. "
                  "Фархан ждёт десять рабочих дней без повторов. Лишь тогда доска зеленеет. Как это "
                  "измерить?",
    },
    {
        "key": "p11", "num": 11, "title": "QRQC KPIs",
        "points": [("Response time: detection → containment", "Время реакции считается"),
                   ("Containment coverage %", "Охват сдерживания"),
                   ("First pass yield and defect rate", "Отслеживайте выход годных"),
                   ("On-time action closure", "измеряйте закрытие действий в срок")],
        "example": "95% of suspect units found = not done: 5% are still out there.",
        "example_cue": "Если вы нашли",
        "script": "Нужен сбалансированный набор показателей. Время реакции считается от обнаружения до "
                  "первого рабочего сдерживания. Охват сдерживания — доля учтённых подозрительных единиц. "
                  "Отслеживайте выход годных с первого раза и долю брака. И измеряйте закрытие действий в "
                  "срок. Тонкий момент. Если вы нашли девяносто пять процентов подозрительных, вы не "
                  "закончили. Пять процентов ещё где-то там. Готовы к случаю Фархана?",
    },
    {
        "key": "p12", "num": 12, "title": "Case Study: Focus Failure",
        "points": [("24 of 800 fail focus vs < 0.5% normal", "После переналадки"),
                   ("Hold work order + output since last good setup", "Фархан заблокировал заказ"),
                   ("Compare fixture, recipe, focus trend", "Команда сравнила"),
                   ("Test the recipe hypothesis", "Их гипотеза")],
        "example": "The wrong focus recipe reproduced the failure on controlled samples. Only then was it "
                   "called the cause.",
        "example_cue": "Её проверили",
        "script": "Вот вся история. После переналадки двадцать четыре из восьмисот камер не прошли фокус. "
                  "Обычный уровень был меньше половины процента. Фархан заблокировал заказ и всё, что "
                  "сделано после последней хорошей наладки. Команда сравнила записи оснастки, версии "
                  "рецептов и тренды фокуса. Их гипотеза — неверный рецепт фокуса. Её проверили на "
                  "контрольных образцах, и отказ повторился. Только тогда это назвали причиной. А ваша "
                  "команда подождала бы?",
    },
    {
        "key": "p13", "num": 13, "title": "Case Study: Label Mismatch",
        "points": [("Carton label ≠ device inside", "На коробке видеорегистратора"),
                   ("Hold the pallet, match every serial", "Команда заблокировала паллету"),
                   ("Trace scans and printer jobs", "Затем отследили"),
                   ("Force serial-to-SKU match, log bypasses", "Поэтому исправление ввело")],
        "example": "Root cause: the MES match was switched off during a printer fault, and nobody logged it.",
        "example_cue": "отключили во время сбоя принтера",
        "script": "Вот второй случай, с упаковки. На коробке видеорегистратора был неверный SKU. Изделие "
                  "внутри работало отлично. Но клиент всё равно получил бы не тот товар. Команда "
                  "заблокировала паллету и сверила каждый серийный номер с этикеткой. Затем отследили сканы "
                  "и задания принтера. Сверку в MES отключили во время сбоя принтера. Никто это не записал. "
                  "Поэтому исправление ввело сверку серийного номера с SKU перед печатью и запись каждого "
                  "обхода. Вы бы стали там искать?",
    },
    {
        "key": "p14", "num": 14, "title": "90-Day Deployment",
        "points": [("Pilot one high-risk area first", "Начните с одного пилотного"),
                   ("Days 1–30: triggers, levels, board", "В первые тридцать дней"),
                   ("Days 31–60: train leaders, run huddles", "В следующие тридцать"),
                   ("Days 61–90: audit, link to FMEA, expand", "В последние тридцать")],
        "example": "Roll out QRQC like an operating system, not a standalone form.",
        "example_cue": "Внедряйте QRQC как операционную",
        "script": "Внедряйте QRQC как операционную систему, а не отдельную форму. Начните с одного "
                  "пилотного участка высокого риска и отладьте там метод. В первые тридцать дней задайте "
                  "триггеры, уровни и доску. В следующие тридцать обучите мастеров линий и проводите "
                  "летучки. В последние тридцать проверьте действия, свяжите их с FMEA и расширьтесь на "
                  "другие линии. Кто за что отвечает?",
    },
    {
        "key": "p15", "num": 15, "title": "The Issue Record & Roles",
        "points": [("Plant head sponsors", "Руководитель завода спонсирует"),
                   ("Quality owns the method", "Качество владеет методом"),
                   ("Production owns the reaction", "Производство отвечает"),
                   ("Engineering owns the technical fixes", "А инженеры"),
                   ("One record for every issue", "Ведите одну запись")],
        "example": "The test: could someone rebuild the whole event from your record alone?",
        "example_cue": "Сможет ли кто-то восстановить",
        "script": "Руководитель завода спонсирует. Качество владеет методом. Производство отвечает за "
                  "срочную реакцию. А инженеры — за технические решения. Ведите одну запись по каждой "
                  "проблеме. В ней проблема, фото и подозрительный период. В ней сдерживание и сверка, "
                  "причины, действия и доказательства. Вот проверка. Сможет ли кто-то восстановить всё "
                  "событие лишь по вашей записи? Реагируйте быстро, но всегда закрывайте с "
                  "доказательствами.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "flow", "items": [
        {"label": "Detect, make it visible", "icon": "sensor", "with": 0},
        {"label": "Contain: protect the customer", "icon": "lock", "with": 1},
        {"label": "Cause with facts, prove the fix", "icon": "search", "tone": "good", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Reset the tester", "sub": "and run on", "icon": "power"},
            {"label": "Isolate the work order", "sub": "QRQC starts here", "icon": "lock"}]}},
    "p02": {"type": "icons", "items": [
        {"label": "Real place, real parts", "icon": "walk"}, {"label": "Facts, never blame", "icon": "search"},
        {"label": "React at once", "icon": "warning"}, {"label": "Containment is not the fix", "icon": "lock"}]},
    "p03": {"type": "flow", "items": [
        {"label": "Level 1: line or shift", "sub": "Stop, segregate, log", "icon": "person", "with": 0},
        {"label": "Level 2: cross-functional team", "sub": "Investigate and act", "icon": "gear", "with": 1},
        {"label": "Level 3: plant leaders", "sub": "Resources, the customer", "icon": "shield", "with": 2}]},
    "p04": {"type": "timeline", "items": [
        {"label": "Detect, find station and lot, isolate", "sub": "0–5", "span": 5, "icon": "sensor"},
        {"label": "Tell the lead and Quality, keep samples", "sub": "Next", "span": 8, "icon": "person"},
        {"label": "Find the last known good point", "sub": "Then", "span": 7, "icon": "search"},
        {"label": "Quarantine, record, assign", "sub": "By 30", "span": 10, "icon": "lock"}]},
    "p05": {"type": "icons", "items": [
        {"label": "What, where, when, who", "icon": "search", "with": 0},
        {"label": "How detected, how many", "icon": "count", "with": 1},
        {"label": "Rejects vs suspects", "icon": "stack", "with": 2}],
        "then": {"type": "stat", "value": 24, "suffix": " / 800", "icon": "camera", "label": "cameras failed focus",
                 "unit": "10:00 to noon, right after a lens fixture changeover", "with": "example"}},
    "p06": {"type": "icons", "items": [
        {"label": "Find the scope", "icon": "search"}, {"label": "Hold it", "icon": "lock"},
        {"label": "Screen by risk", "icon": "test"}, {"label": "Reconcile", "icon": "count"}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "2,000 suspect cameras", "icon": "stack", "with": "example"},
            {"label": "Good + failed + waiting", "icon": "count", "with": "example"},
            {"label": "= 2,000: none missing", "icon": "check", "tone": "good", "with": "example"}]}},
    "p07": {"type": "icons", "items": [
        {"label": "Open", "icon": "warning", "tone": "bad", "with": 1},
        {"label": "Verifying", "icon": "clock", "with": 1},
        {"label": "Proven", "sub": "Only then: green", "icon": "check", "tone": "good", "with": 1}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "New problems", "icon": "warning", "with": "example"},
            {"label": "Containment", "icon": "lock", "with": "example"},
            {"label": "Actions, escalations", "icon": "sequence", "with": "example"}]}},
    "p08": {"type": "icons", "items": [
        {"label": "People", "icon": "person", "with": 2}, {"label": "Machine", "icon": "gear", "with": 2},
        {"label": "Method", "icon": "clipboard", "with": 2}, {"label": "Material", "icon": "box", "with": 2},
        {"label": "Measurement", "icon": "scale", "with": 2}, {"label": "Environment", "icon": "wave", "with": 2}]},
    "p09": {"type": "icons", "items": [
        {"label": "Happened + escaped", "icon": "search"}, {"label": "Engineered controls", "icon": "key"},
        {"label": "Cycle time, safety", "icon": "clock"}, {"label": "FMEA, SOP, training", "icon": "clipboard"}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "“Check the fixture”", "sub": "A verbal reminder", "icon": "person"},
            {"label": "Fixture scan", "sub": "Linked to its approved recipe", "icon": "barcode"}]}},
    "p10": {"type": "icons", "items": [
        {"label": "Installed is not proven", "icon": "cross", "tone": "bad"}, {"label": "Challenge it", "icon": "test"},
        {"label": "Across shifts, models", "icon": "sequence"}, {"label": "Every unit decided", "icon": "check"}],
        "then": {"type": "stat", "value": 10, "suffix": " days", "icon": "calendar", "label": "of production with no repeat",
                 "unit": "before the board turns green", "with": "example"}},
    "p11": {"type": "icons", "items": [
        {"label": "Response time", "icon": "clock"}, {"label": "Containment coverage", "icon": "count"},
        {"label": "Yield, defect rate", "icon": "chartUp"}, {"label": "On-time closure", "icon": "calendar"}],
        "then": {"type": "stat", "value": 5, "suffix": "%", "icon": "warning", "label": "of suspect units still out there",
                 "unit": "Finding 95% is not done", "with": "example"}},
    "p12": {"type": "flow", "items": [
        {"label": "24 of 800 fail focus", "sub": "Normal: under 0.5%", "icon": "camera", "tone": "bad", "with": 0},
        {"label": "Hold since the last good setup", "icon": "lock", "with": 1},
        {"label": "Compare fixture, recipe, trend", "icon": "search", "with": 2},
        {"label": "Wrong recipe reproduced it", "sub": "Only then: the cause", "icon": "test", "tone": "good", "with": "example"}]},
    "p13": {"type": "flow", "items": [
        {"label": "Carton label ≠ device", "icon": "label", "tone": "bad", "with": 0},
        {"label": "Hold the pallet, match serials", "icon": "lock", "with": 1},
        {"label": "MES match switched off", "sub": "During a printer fault, not logged", "icon": "warning", "tone": "bad", "with": "example"},
        {"label": "Forced serial-to-SKU match", "sub": "Every bypass logged", "icon": "barcode", "tone": "good", "with": 3}]},
    "p14": {"type": "timeline", "items": [
        {"label": "Triggers, levels, board", "sub": "Days 1–30", "icon": "clipboard", "with": 1},
        {"label": "Train leaders, run huddles", "sub": "31–60", "icon": "person", "with": 2},
        {"label": "Audit, link to FMEA, expand", "sub": "61–90", "icon": "chartUp", "with": 3}]},
    "p15": {"type": "icons", "items": [
        {"label": "Plant head", "sub": "Sponsors", "icon": "person"}, {"label": "Quality", "sub": "The method", "icon": "shield"},
        {"label": "Production", "sub": "The reaction", "icon": "wrench"}, {"label": "Engineering", "sub": "The fixes", "icon": "gear"},
        {"label": "One record", "sub": "Every issue", "icon": "clipboard"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p07",
        "question": "1,900 of 2,000 suspect units have been found and screened. Is containment complete?",
        "options": ["Yes — 95% is good enough", "No — 100 suspect units are still unaccounted for",
                    "Yes, if the fix is installed"],
        "correct": 1,
        "explanation": "Containment coverage of 95% means 5% of the suspect population is still out there. "
                       "Containment is complete only when every unit is accounted for.",
        "q_script": "Быстрая проверка. Найдены и проверены тысяча девятьсот из двух тысяч подозрительных. "
                    "Сдерживание завершено? Подумайте пару секунд.",
        "a_script": "Нет. Сто подозрительных единиц всё ещё не учтены. Сдерживание завершено, только когда "
                    "найдена каждая единица.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "Focus failures jump at test right after a fixture changeover. The tester is reset and "
                    "passes. What should happen FIRST?",
        "options": ["Keep running — the tester passed", "Isolate units since the last good setup and record the evidence",
                    "Change the fixture back and say nothing", "Wait for the end-of-day meeting"],
        "correct": 1,
        "explanation": "Protect the customer first: hold everything since the last verified setup, keep samples "
                       "and records, then investigate. Resetting the tester hides the abnormality.",
        "q_script": "Ещё один, и это ситуация. Сразу после переналадки оснастки резко растут отказы фокуса. "
                    "Кто-то сбрасывает тестер, и тест проходит. Что должно произойти первым? Подумайте.",
        "a_script": "Изолируйте каждую единицу с последней хорошей наладки и запишите факты. Затем "
                    "расследуйте. Сброс тестера лишь скрывает проблему.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
