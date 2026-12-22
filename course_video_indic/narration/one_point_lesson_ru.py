"""one_point_lesson in Russian, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Russian neural female voice (ru-RU-SvetlanaNeural).

  bash tools/build_hindi.sh one_point_lesson_ru --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "op_ru"
NAME = "one_point_lesson_ru"
LANG = "ru"
VOICE = "ru-RU-SvetlanaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Russian script for the voice. Longest first.
SPOKEN = {
    "One Point Lesson": "уан пойнт лессон",
    "Poka Yoke": "пока-ёкэ",
    "Kaizen": "кайдзен",
    "Gemba": "гемба",
    "OPL": "о-пи-эл",
    "SOP": "эс-о-пи",
    "PCB": "пи-си-би",
    "AOI": "эй-о-ай",
    "ESD": "и-эс-ди",
    "TPM": "ти-пи-эм",
    "5S": "пять-эс",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Ночная смена. Новый оператор ставит разъём не той стороной и ломает его. Дневная смена "
    "знала хитрость. Никто ею не поделился. Знакомо? Тема урока — одноточечный урок. Это "
    "наглядная страница, чтобы хорошо научить одному делу прямо на рабочем месте. Рави, "
    "мастер смены на линии видеорегистраторов, создаёт свои первые такие уроки."
)
OUTRO_SCRIPT = (
    "Итак, запомните три вещи. Одна тема, один ясный пункт и сильное изображение. Учите на "
    "гемба и подтверждайте, наблюдая за работой. И управляйте уроком, чтобы он всегда "
    "соответствовал текущему стандарту. Ваше задание на неделю. Выберите одну повторяющуюся "
    "ошибку и подготовьте для неё одноточечный урок. Отличная работа, урок пройден. Далее — "
    "пока-ёкэ, защита от ошибок."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What a One Point Lesson Is",
        "points": [("One thing, on one page", "учит одному на одной"),
                   ("Short: learned in minutes", "Он короткий"),
                   ("Visual: good and bad examples", "Он наглядный"),
                   ("Taught at the workplace", "его проводят прямо на рабочем месте")],
        "example": "Ravi's first OPL, connector insertion: the right grip, the wrong grip, and the click to "
                   "listen for.",
        "example_cue": "Первый урок Рави",
        "script": "Главная идея. Одноточечный урок, или OPL, учит одному на одной странице. Он короткий, "
                  "его осваивают за пару минут. Он наглядный: фото и ясные примеры, как правильно и как "
                  "нет. И его проводят прямо на рабочем месте. Первый урок Рави был об установке разъёма. "
                  "Фото правильного хвата, фото неправильного и щелчок, который надо услышать. Как думаете, "
                  "что он не должен заменять никогда?",
    },
    {
        "key": "p02", "num": 2, "title": "What an OPL Is Not",
        "points": [("Never replaces your SOP", "OPL никогда не заменяет вашу SOP"),
                   ("No big topic squeezed onto one page", "Он не втискивает"),
                   ("Reinforces one critical point", "Он закрепляет один важный пункт")],
        "example": "Ravi's connector lesson sits beside the SOP and points to the exact step it supports.",
        "example_cue": "Урок Рави о разъёме",
        "script": "OPL никогда не заменяет вашу SOP. Это не рабочая инструкция, не полная спецификация и не "
                  "сертификация. Он не втискивает большую тему на одну тесную страницу. Он закрепляет один "
                  "важный пункт, чтобы его запомнили. Урок Рави о разъёме висит рядом с SOP. Он указывает "
                  "на точный шаг, который поддерживает. Стандарт остаётся главным, а OPL помогает его "
                  "запомнить. Почему это стоит усилий?",
    },
    {
        "key": "p03", "num": 3, "title": "Why OPLs Pay Off",
        "points": [("Closes skill gaps between shifts", "OPL закрывают разрывы в навыках"),
                   ("New people learn faster", "Новички учатся быстрее"),
                   ("Lessons from defects shared quickly", "Уроки из дефектов"),
                   ("Skilled operators become trainers", "ваши опытные операторы")],
        "example": "Night shift cracked 14 connectors a week; day shift cracked 2. Same SOP, different "
                   "know-how.",
        "example_cue": "Ночная смена Рави ломала",
        "script": "OPL закрывают разрывы в навыках между людьми и сменами. Ночная смена Рави ломала "
                  "четырнадцать разъёмов в неделю. Дневная — два. SOP та же, а ноу-хау разное. Одноточечный "
                  "урок передаёт это ноу-хау за минуты. Новички учатся быстрее. Уроки из дефектов и поломок "
                  "быстро расходятся. А ваши опытные операторы становятся тренерами, и это рождает "
                  "настоящую ответственность. Отдача видна в качестве, безопасности и затратах. Какие же "
                  "виды бывают?",
    },
    {
        "key": "p04", "num": 4, "title": "Types of OPL",
        "points": [("Basic knowledge, e.g. ESD handling", "Урок базовых знаний"),
                   ("Problem: defect, cause and fix", "Урок о проблеме"),
                   ("Improvement: a better method from Kaizen", "Урок об улучшении"),
                   ("Safety · Quality · Maintenance", "Есть также уроки по безопасности")],
        "example": "Ravi's cracked-connector lesson is a problem type.",
        "example_cue": "Урок Рави о треснувшем разъёме",
        "script": "Есть шесть основных типов. Урок базовых знаний учит тому, что должен знать каждый, "
                  "например защите от ESD. Урок о проблеме объясняет дефект, его причину и решение. Урок об "
                  "улучшении передаёт лучший метод после кайдзен. Есть также уроки по безопасности, "
                  "качеству и обслуживанию. Урок Рави о треснувшем разъёме — урок о проблеме. Названия на "
                  "вашем участке могут отличаться. Правило — нет. Один ясный пункт. Так когда же его "
                  "делать?",
    },
    {
        "key": "p05", "num": 5, "title": "When to Create One",
        "points": [("A repeat defect just solved", "Повторный дефект только что"),
                   ("New product, machine or jig", "Пришёл новый продукт"),
                   ("A step keeps being misunderstood", "Шаг в SOP"),
                   ("A near miss or a skilled person's trick", "Почти-инцидент")],
        "example": "Ravi's trigger: the cause of the cracked connectors was found — now the fix had to reach "
                   "every shift.",
        "example_cue": "Для Рави повод",
        "script": "Делайте его, когда небольшое знание может изменить поведение. Повторный дефект только "
                  "что устранён. Пришёл новый продукт, станок или оснастка. Шаг в SOP постоянно понимают "
                  "неверно. Почти-инцидент выявил пробел. Или опытный человек знает хитрость, которой не "
                  "знает никто. Для Рави повод был ясен. Причину трещин в разъёмах нашли. Теперь решение "
                  "должно дойти до каждой смены. Что же будет на странице?",
    },
    {
        "key": "p06", "num": 6, "title": "Structure of a Good OPL",
        "points": [("Number, title, revision, date", "Начните с номера"),
                   ("Why it matters + the one key point", "Затем скажите, почему это важно"),
                   ("Visuals, steps, caution", "Добавьте изображения"),
                   ("Owner, approval, training record", "В конце — владелец")],
        "example": "The page should make sense at a glance — could your newest operator read it in a minute?",
        "example_cue": "Страница должна быть понятна",
        "script": "У каждого OPL один и тот же макет, чтобы люди знали, куда смотреть. Начните с номера, "
                  "короткого названия, ревизии и даты. Затем скажите, почему это важно, и укажите один "
                  "ключевой пункт. Добавьте изображения и простые шаги. Укажите предостережение, где есть "
                  "риск. В конце — владелец, утверждение и запись об обучении. Страница должна быть понятна "
                  "с первого взгляда. Сможет ли ваш самый новый оператор прочесть урок за минуту?",
    },
    {
        "key": "p07", "num": 7, "title": "How to Prepare It",
        "points": [("Define one learning objective", "определите одну учебную цель"),
                   ("Go to the gemba, verify the standard", "Затем идите на гемба"),
                   ("Simple words, real photos, good vs bad", "Дальше изложите"),
                   ("Check, then approve", "Затем пусть отдел качества")],
        "example": "Ravi photographed the real connector, at the real station.",
        "example_cue": "Рави сфотографировал",
        "script": "Сначала определите одну учебную цель. Затем идите на гемба и смотрите на реальную "
                  "работу. Проверьте утверждённый стандарт и коренную причину. Дальше изложите всё простыми "
                  "словами операторов. Добавьте реальные фото, стрелки, хорошие и плохие примеры. Черновик "
                  "— по стандартному шаблону. Затем пусть отдел качества или инженеры проверят и утвердят. "
                  "Рави сфотографировал настоящий разъём на настоящем посту. Как сделать фото понятными?",
    },
    {
        "key": "p08", "num": 8, "title": "Visual Communication",
        "points": [("Real photos, arrows on the exact spot", "Используйте реальные фото"),
                   ("Good and bad side by side", "Ставьте хорошее и плохое"),
                   ("Large text, plenty of space", "Крупный шрифт"),
                   ("Never use color as the only signal", "никогда не используйте цвет")],
        "example": "Ravi's OPL shows a tick, a cross, and the words good and not good.",
        "example_cue": "Рави добавил галочку",
        "script": "Изображения — сердце OPL. Ученик должен понять суть, не прочитав ни одного предложения. "
                  "Используйте реальные фото со стрелками и кругами на точном месте. Ставьте хорошее и "
                  "плохое рядом. Крупный шрифт и много свободного места. Избегайте длинных абзацев и "
                  "жаргона. И никогда не используйте цвет как единственный сигнал. Рави добавил галочку, "
                  "крестик и слова «хорошо» и «плохо». Так как же этому учить?",
    },
    {
        "key": "p09", "num": 9, "title": "Delivering at the Gemba",
        "points": [("Explain why it matters", "Объясните, почему это важно"),
                   ("Show, demonstrate, compare", "Покажите реальную деталь"),
                   ("Ask questions, let them try", "Задайте короткие вопросы"),
                   ("A signature alone proves nothing", "Одна подпись")],
        "example": "Ravi teaches each lesson in 5 minutes at shift start, then watches every operator do it.",
        "example_cue": "Рави проводит каждый урок",
        "script": "Учите там, где идёт работа. Объясните, почему это важно для качества или безопасности. "
                  "Покажите реальную деталь. Покажите медленно, сравните хорошее и плохое. Задайте короткие "
                  "вопросы для проверки понимания. Дайте ученику попробовать, сразу исправляя ошибки. Рави "
                  "проводит каждый урок за пять минут в начале смены. Потом смотрит, как это делает каждый "
                  "оператор. Одна подпись ничего не доказывает. Где ещё помогают OPL?",
    },
    {
        "key": "p10", "num": 10, "title": "OPLs for Box Build & Quality",
        "points": [("Boards: AOI false call vs real defect", "На платах"),
                   ("Assembly: screw sequence, connector locking", "На сборке"),
                   ("Test: firmware version check", "На тесте"),
                   ("Packing: label and accessory checks", "На упаковке")],
        "example": "Wrong PCB prevention: where to read the board number, how to match the model, what to do "
                   "on a mismatch.",
        "example_cue": "Следующий урок Рави",
        "script": "Почти в каждом процессе есть хорошая тема для OPL. На платах учите отличать ложное "
                  "срабатывание AOI от реального дефекта. На сборке — порядок затяжки винтов и фиксацию "
                  "разъёмов. На тесте — проверку версии прошивки. На упаковке — проверку этикеток и "
                  "комплектующих. Следующий урок Рави был о защите от неверной PCB. Где прочитать номер "
                  "платы, как сверить модель и что делать при несовпадении. Какая тема помогла бы вам "
                  "больше всего?",
    },
    {
        "key": "p11", "num": 11, "title": "OPLs and Other Lean Tools",
        "points": [("After a Kaizen: the new method", "После кайдзен"),
                   ("After a Poka Yoke: what its alarm means", "После установки пока-ёкэ"),
                   ("5S standards and machine care", "Он учит стандартам 5S"),
                   ("Lessons from root cause analysis", "Он передаёт уроки")],
        "example": "New fixture → an OPL on how to load it, and what the red light means.",
        "example_cue": "Команда Рави установила",
        "script": "OPL помогают другим инструментам Лин работать в цеху. После кайдзен OPL учит новому "
                  "методу. После установки пока-ёкэ он объясняет, как работает устройство и что значит его "
                  "сигнал. Он учит стандартам 5S и базовому уходу за оборудованием для TPM. Он передаёт "
                  "уроки анализа коренных причин. Команда Рави установила новое приспособление. Их OPL "
                  "научил, как его загружать и что значит красный свет. Но как сохранить OPL верными?",
    },
    {
        "key": "p12", "num": 12, "title": "Control and Revisions",
        "points": [("Number, owner, approver", "Дайте ему уникальный номер"),
                   ("Linked to the SOP it supports", "Свяжите его с SOP"),
                   ("Reviewed whenever anything changes", "Пересматривайте его"),
                   ("Old copies removed from the line", "И убирайте старые копии")],
        "example": "When the connector supplier changed, Ravi revised the lesson and pulled every old copy.",
        "example_cue": "Когда у Рави сменился поставщик",
        "script": "OPL — управляемый документ, хоть он и короткий. Дайте ему уникальный номер, владельца и "
                  "утверждающего. Свяжите его с SOP, которую он поддерживает. Пересматривайте его при любом "
                  "изменении продукта, процесса или стандарта. И убирайте старые копии с линии. Когда у "
                  "Рави сменился поставщик разъёмов, он обновил урок и изъял все старые копии. Золотое "
                  "правило. OPL никогда не должен противоречить вашему текущему стандарту. Так сработало ли "
                  "это?",
    },
    {
        "key": "p13", "num": 13, "title": "Measuring Effectiveness",
        "points": [("Changed behavior is the result", "а изменённое поведение"),
                   ("Check knowledge with questions", "Поэтому проверьте знания"),
                   ("Watch the method days later", "Затем через несколько дней"),
                   ("Track the targeted defect", "И отслеживайте дефект")],
        "example": "Night shift: 14 cracked connectors a week → 1 a week, six weeks after the lesson.",
        "example_cue": "Ночная смена Рави ломала",
        "script": "Вот настоящая проверка. Результат — не пройденное обучение, а изменённое поведение. "
                  "Поэтому проверьте знания парой вопросов. Затем через несколько дней посмотрите на метод "
                  "на гемба. И отслеживайте дефект, на который вы целились. Ночная смена Рави ломала "
                  "четырнадцать разъёмов в неделю. Через шесть недель после урока — один. Если проблема "
                  "остаётся, не просто переобучайте. Посмотрите и на стандарт, и на процесс. Каких ошибок "
                  "избегать?",
    },
    {
        "key": "p14", "num": 14, "title": "Common Mistakes",
        "points": [("Too much content → split it", "Слишком много на одной странице"),
                   ("Text only → add real photos", "Только текст"),
                   ("Signature only → demonstrate and observe", "Обучение по одной подписи"),
                   ("Old version on the wall → revision control", "Старая версия")],
        "example": "Ravi's first draft covered four topics. He split it into four lessons.",
        "example_cue": "Первый черновик Рави",
        "script": "Типичные ошибки. Слишком много на одной странице? Разделите. Только текст, без фото? "
                  "Добавьте фото. Обучение по одной подписи? Показывайте, спрашивайте, наблюдайте. Старая "
                  "версия всё ещё на стене? Контролируйте ревизии. Нет проверки? Отслеживайте дефект. И не "
                  "используйте OPL для обвинений. Первый черновик Рави охватывал четыре темы, он разделил "
                  "его на четыре урока. Готовы?",
    },
    {
        "key": "p15", "num": 15, "title": "Roadmap & Creator Checklist",
        "points": [("Plan template, numbering, approval", "Спланируйте шаблон"),
                   ("Pilot on the biggest defects or risks", "Запустите пилот"),
                   ("Train the trainers, use at the gemba", "Обучите мастеров"),
                   ("Measure the effect, build a library", "Измерьте эффект")],
        "example": "Before release, ask: Is it correct? Is the point obvious?",
        "example_cue": "Перед выпуском любого урока",
        "script": "Внедряйте простыми этапами. Спланируйте шаблон, нумерацию и порядок утверждения. "
                  "Запустите пилот из нескольких уроков по главным дефектам или рискам безопасности. "
                  "Обучите мастеров и опытных операторов их проводить. Затем используйте их на сменных "
                  "собраниях и на гемба. Измерьте эффект и создайте управляемую библиотеку. Перед выпуском "
                  "любого урока спросите себя. Он верный? Суть очевидна? Учите одному пункту хорошо и "
                  "держите урок актуальным.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "One thing", "icon": "check"}, {"label": "Minutes to learn", "icon": "clock"},
        {"label": "Visual", "icon": "camera"}, {"label": "At the workplace", "icon": "wrench"}]},
    "p02": {"type": "versus", "items": [
        {"label": "Replacing the SOP", "sub": "or cramming a big topic", "icon": "cross", "with": 0},
        {"label": "Beside the SOP", "sub": "Points to the exact step", "icon": "clipboard", "with": 2}]},
    "p03": {"type": "compare", "before": {"label": "Night shift", "value": 14}, "after": {"label": "Day shift", "value": 2},
            "unit": "cracked connectors a week", "note": "Same SOP, different know-how", "with": "example"},
    "p04": {"type": "icons", "items": [
        {"label": "Basic knowledge", "icon": "chip", "with": 0}, {"label": "Problem", "icon": "warning", "with": 1},
        {"label": "Improvement", "icon": "chartUp", "with": 2}, {"label": "Safety", "icon": "shield", "with": 3},
        {"label": "Quality", "icon": "check", "with": 3}, {"label": "Maintenance", "icon": "wrench", "with": 3}]},
    "p05": {"type": "icons", "items": [
        {"label": "Repeat defect solved", "icon": "check"}, {"label": "New product or jig", "icon": "box"},
        {"label": "Misunderstood step", "icon": "search"}, {"label": "Near miss, or a trick", "icon": "warning"}]},
    "p06": {"type": "doc", "items": [
        {"label": "OPL-012 · Connector insertion · Rev B", "icon": "label", "with": 0},
        {"label": "Key point: push until it clicks", "icon": "key", "with": 1},
        {"label": "", "icon": "goodbad", "with": 2},
        {"label": "Caution: never force it", "icon": "warning", "with": 2},
        {"label": "Owner · approved · trained", "icon": "person", "with": 3}]},
    "p07": {"type": "flow", "items": [
        {"label": "One learning objective", "icon": "search"},
        {"label": "Go to the gemba", "sub": "Verify the standard", "icon": "walk"},
        {"label": "Simple words, real photos", "icon": "camera"},
        {"label": "Check, then approve", "icon": "check", "tone": "good"}]},
    "p08": {"type": "icons", "items": [
        {"label": "Real photos, arrows", "icon": "camera", "with": 0},
        {"label": "Good and bad side by side", "icon": "shape", "with": 1},
        {"label": "Large text, space", "icon": "label", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Color only", "sub": "Not everyone sees it", "icon": "warning"},
            {"label": "Tick, cross + words", "sub": "Good / not good", "icon": "check"}]}},
    "p09": {"type": "flow", "items": [
        {"label": "Explain why it matters", "icon": "person"},
        {"label": "Show, demonstrate, compare", "icon": "camera"},
        {"label": "Ask, then let them try", "icon": "hand"},
        {"label": "A signature proves nothing", "icon": "cross", "tone": "bad"}]},
    "p10": {"type": "flow", "items": [
        {"label": "Boards", "sub": "AOI false call vs real defect", "icon": "chip"},
        {"label": "Assembly", "sub": "Screw sequence, connector locking", "icon": "screw"},
        {"label": "Test", "sub": "Firmware version check", "icon": "test"},
        {"label": "Packing", "sub": "Label and accessories", "icon": "label"}]},
    "p11": {"type": "icons", "items": [
        {"label": "Kaizen", "icon": "chartUp"}, {"label": "Poka Yoke", "icon": "key"},
        {"label": "5S + TPM", "icon": "tray"}, {"label": "Root cause", "icon": "search"}]},
    "p12": {"type": "flow", "items": [
        {"label": "Number, owner, approver", "icon": "label"},
        {"label": "Linked to its SOP", "icon": "clipboard"},
        {"label": "Reviewed on every change", "icon": "sequence"},
        {"label": "Old copies removed", "icon": "trash", "tone": "good"}]},
    "p13": {"type": "icons", "items": [
        {"label": "Changed behavior", "icon": "person", "with": 0},
        {"label": "A few questions", "icon": "search", "with": 1},
        {"label": "Watch, days later", "icon": "clock", "with": 2}],
        "then": {"type": "compare", "before": {"label": "Before", "value": 14}, "after": {"label": "6 weeks after", "value": 1},
                 "unit": "cracked connectors a week, night shift", "note": "The lesson changed behavior", "with": "example"}},
    "p14": {"type": "icons", "items": [
        {"label": "Too much?", "sub": "Split it", "icon": "stack"},
        {"label": "Text only?", "sub": "Add real photos", "icon": "camera"},
        {"label": "Signature only?", "sub": "Observe the work", "icon": "hand"},
        {"label": "Old version?", "sub": "Revision control", "icon": "sequence"}]},
    "p15": {"type": "steps", "items": [
        {"label": "Template + numbering", "with": 0}, {"label": "Pilot on big defects", "with": 1},
        {"label": "Train the trainers", "with": 2}, {"label": "Use at the gemba", "with": 2},
        {"label": "Measure the effect", "with": 3}, {"label": "Build a library", "with": 3}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "A draft OPL covers connector insertion, screw torque, label checks and ESD on one page. "
                    "What's the problem?",
        "options": ["It needs more text", "It has too many points — split it into separate OPLs",
                    "It should be in color only"],
        "correct": 1,
        "explanation": "An OPL teaches ONE point. Four topics on one page dilute the message — make four focused "
                       "OPLs instead.",
        "q_script": "Проверим. Черновик урока на одной странице: установка разъёма, момент затяжки винтов, "
                    "проверка этикеток и ESD. В чём проблема? Подумайте пару секунд.",
        "a_script": "В нём слишком много пунктов. Одноточечный урок учит одному. Разделите его на четыре "
                    "отдельных урока.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "Everyone signed the OPL two weeks ago, but the same defect is back. What should the "
                    "supervisor do FIRST?",
        "options": ["Make everyone sign it again", "Observe the work and check the standard, method and lesson",
                    "Blame the operators who signed", "Remove the OPL from the line"],
        "correct": 1,
        "explanation": "Signatures don't prove learning. Go and observe: is the method followed, is the standard "
                       "right, is the OPL clear? Then fix the cause.",
        "q_script": "Ещё один, и это ситуация. Две недели назад все подписали урок, но тот же дефект "
                    "вернулся. Что мастер должен сделать первым? Подумайте.",
        "a_script": "Идите и наблюдайте за работой. Проверьте метод, стандарт и сам урок. Подпись не "
                    "доказывает обучение, так что найдите настоящую причину.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
