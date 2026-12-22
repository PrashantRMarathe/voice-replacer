"""next_inspection in Russian, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Russian neural female voice (ru-RU-SvetlanaNeural).

  bash tools/build_hindi.sh next_inspection_ru --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "ni_ru"
NAME = "next_inspection_ru"
LANG = "ru"
VOICE = "ru-RU-SvetlanaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Russian script for the voice. Longest first.
SPOKEN = {
    "One Point Lesson": "уан пойнт лессон",
    "Next Inspection": "некст инспекшн",
    "Poka Yoke": "пока-ёкэ",
    "Pareto": "Парето",
    "Jidoka": "дзидока",
    "Andon": "андон",
    "FMEA": "эф-эм-и-эй",
    "CTQ": "си-ти-кью",
    "SOP": "эс-о-пи",
    "SMT": "эс-эм-ти",
    "PCB": "пи-си-би",
    "MSA": "эм-эс-эй",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Один незакреплённый разъём на третьей станции. Никто не заметил. Он прошёл ещё четыре "
    "станции, финальный тест и упаковку. А потом клиент открыл коробку. Знакомо? Тема урока — "
    "контроль следующим процессом. Вы увидите, как каждый процесс защищает следующий и ловит "
    "дефекты там, где они возникают. Наш пример — Анита, инженер по качеству на линии камер "
    "видеонаблюдения. Именно этим она и займётся."
)
OUTRO_SCRIPT = (
    "Итак, три вещи, которые стоит запомнить. Не делайте, не передавайте и не принимайте "
    "дефект. Проверяйте критические точки как можно раньше и быстро реагируйте. И продолжайте "
    "сдвигать контроль вверх по потоку, к предотвращению. Ваше задание на эту неделю. "
    "Выберите одну передачу на вашей линии и запишите, что нужно от неё следующему процессу. "
    "Отличная работа! Дальше вы изучите урок одного пункта."
)

# One story thread: Anita's security-camera line. Assembly -> firmware -> test ->
# packing. Loose connectors and wrong labels were escaping downstream.
# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Next Inspection Is",
        "points": [("Each process protects the next one", "каждый процесс"),
                   ("Confirm critical points before hand-off", "Прежде чем передать"),
                   ("Не делай дефект", "Не делай дефект"),
                   ("Don't pass a defect", "Не передавай дефект"),
                   ("Don't accept a defect", "Не принимай дефект")],
        "example": "Anita's housing station now checks the connector lock first.",
        "example_cue": "На линии Аниты",
        "script": "Главная идея. Контроль следующим процессом значит: каждый процесс защищает следующий. "
                  "Прежде чем передать работу, вы проверяете критические точки. А принимающая станция не "
                  "берёт дефект молча. Она сразу возвращает его. Всё сводится к трём правилам. Не делай "
                  "дефект. Не передавай дефект. Не принимай дефект. На линии Аниты станция корпусов теперь "
                  "первой проверяет защёлку разъёма. Почему это так важно?",
    },
    {
        "key": "p02", "num": 2, "title": "Why Catch It Early",
        "points": [("Defects cost more at every step", "Дефект дорожает"),
                   ("Early detection = fast feedback", "Раннее обнаружение"),
                   ("More inspection ≠ quality", "Больше контроля")],
        "example": "Loose connector: seconds to fix at assembly → open, repair, retest after test → a return "
                   "at the customer.",
        "example_cue": "На сборке",
        "script": "Дефект дорожает на каждом шаге своего пути. На сборке незакреплённый разъём чинят за "
                  "секунды. После теста надо вскрыть корпус, починить и проверить снова. У клиента это "
                  "возврат и удар по вашей репутации. Раннее обнаружение также даёт быструю обратную связь. "
                  "Причина ещё свежа, её легко найти. Но есть предупреждение. Больше контроля не создаёт "
                  "качество. Так где же должны быть проверки?",
    },
    {
        "key": "p03", "num": 3, "title": "Three Levels of Inspection",
        "points": [("Source: check the condition first", "Контроль у источника"),
                   ("Self: check your own output", "Самоконтроль"),
                   ("Next process: check before accepting", "Контроль следующим процессом")],
        "example": "Anita's line: a sensor checks orientation, the assembler confirms the lock, the tester "
                   "confirms the model.",
        "example_cue": "На линии Аниты",
        "script": "Есть три уровня. Контроль у источника проверяет условие, которое может создать дефект, "
                  "ещё до него. Самоконтроль — вы проверяете свою работу прямо там, где её сделали. "
                  "Контроль следующим процессом — принимающая станция проверяет перед приёмкой. На линии "
                  "Аниты датчик проверяет ориентацию. Сборщик подтверждает защёлку. А тестировщик — модель. "
                  "Какой уровень сильнее всех? Тот, что ближе к источнику.",
    },
    {
        "key": "p04", "num": 4, "title": "The Next Process Is My Customer",
        "points": [("The next process is your customer", "Следующий процесс — ваш клиент"),
                   ("Right product, quantity, quality, label, timing", "Ему нужен правильный"),
                   ("Never knowingly pass an abnormal unit", "Никогда сознательно"),
                   ("Raise it through Andon", "Подайте сигнал")],
        "example": "Anita's assemblers asked the firmware team: what do you need from us?",
        "example_cue": "Сборщики Аниты просто спросили",
        "script": "Считайте каждую передачу продажей. Следующий процесс — ваш клиент. Ему нужен правильный "
                  "продукт, нужное количество и качество, верная этикетка и срок. Так что соблюдайте SOP и "
                  "подтверждайте критические точки. Никогда сознательно не передавайте изделие с "
                  "отклонением. Подайте сигнал через андон. Сборщики Аниты просто спросили команду "
                  "прошивки: что вам от нас нужно? А вы задавали этот вопрос своему следующему процессу?",
    },
    {
        "key": "p05", "num": 5, "title": "Leaders Make It Real",
        "points": [("Leaders back anyone who stops for quality", "Руководители"),
                   ("Respond quickly when called", "Они должны быстро"),
                   ("Record defects to learn, never to blame", "А дефекты нужно записывать")],
        "example": "An operator stopped Anita's line for a cracked lens — her manager thanked her in front "
                   "of the team.",
        "example_cue": "Когда сотрудница",
        "script": "Успех контроля следующим процессом зависит от руководителей. Если людей гонят работать "
                  "при проблеме, проверки становятся формальностью. Руководители должны поддержать всех, "
                  "кто остановился ради качества. Они должны быстро реагировать на вызов. А дефекты нужно "
                  "записывать, для учёбы, а не поиска виноватых. Когда сотрудница остановила линию Аниты "
                  "из-за треснувшей линзы, руководитель поблагодарил её при команде. Что было бы на вашей "
                  "линии?",
    },
    {
        "key": "p06", "num": 6, "title": "Choosing What to Inspect",
        "points": [("Choose checks by risk", "Поэтому выбирайте"),
                   ("Customer CTQ: function, safety, fit", "Начните с того, что чувствует"),
                   ("FMEA and repeat escapes", "Затем посмотрите FMEA"),
                   ("Where can a wrong part or label slip in?", "Спросите, где может")],
        "example": "Anita chose four: connector lock, firmware version, housing seal and label.",
        "example_cue": "Анита выбрала",
        "script": "Всё одинаково тщательно не проверить. Поэтому выбирайте по риску. Начните с того, что "
                  "чувствует клиент: функция, безопасность и посадка. Это ваши точки CTQ. Затем посмотрите "
                  "FMEA и дефекты, которые всё время ускользают. Спросите, где может проскочить не та "
                  "деталь, настройка или этикетка. Анита выбрала четыре: защёлка разъёма, версия прошивки, "
                  "уплотнение корпуса и этикетка. При высоком риске — предотвращение, а не осмотр. Как же "
                  "построить хороший пост контроля?",
    },
    {
        "key": "p07", "num": 7, "title": "Designing an Inspection Gate",
        "points": [("Define good and bad, with samples", "Сначала определите"),
                   ("Choose the method", "Затем выберите метод"),
                   ("Set how often you check", "Задайте частоту проверок"),
                   ("Decide the reaction in advance", "И решите, как")],
        "example": "Anita's seal gate: boundary samples on the bench and a red bin for rejects.",
        "example_cue": "посту уплотнения",
        "script": "Хороший пост контроля быстрый, понятный, и его трудно обойти. Сначала определите годное "
                  "и брак, по возможности с пограничными образцами. Затем выберите метод: калибр, датчик, "
                  "сканер или осмотр. Задайте частоту проверок. И решите, как реагировать, ещё до появления "
                  "дефекта. На посту уплотнения у Аниты образцы лежат на столе, а для брака есть красный "
                  "ящик. Что же бывает, когда пост что-то находит?",
    },
    {
        "key": "p08", "num": 8, "title": "The Reaction Plan",
        "points": [("Stop or signal with Andon", "сигнал андоном"),
                   ("Identify defect, model, serial", "Определите дефект"),
                   ("Contain back to the last good unit", "Изолируйте все"),
                   ("Correct, verify, prevent", "Исправьте процесс")],
        "example": "Wrong firmware at test: every unit since the last good check was held.",
        "example_cue": "Когда тестировщик",
        "script": "Реагируйте быстро и по порядку. Остановитесь или подайте сигнал андоном. Определите "
                  "дефект, модель и серийный номер. Изолируйте все изделия до последнего заведомо годного. "
                  "Исправьте процесс и проверьте первое годное перед запуском. Затем найдите коренную "
                  "причину и не дайте ей вернуться. Когда тестировщик Аниты нашёл не ту прошивку, задержали "
                  "всё после последней хорошей проверки. Размытый план — это задержки и смешанные запасы.",
    },
    {
        "key": "p09", "num": 9, "title": "Lean Tools That Help",
        "points": [("Poka Yoke stops the wrong part or step", "Пока-ёкэ"),
                   ("Jidoka and Andon stop and call help", "Дзидока и андон"),
                   ("Standard work makes good and bad obvious", "Стандартная работа"),
                   ("FMEA defines risks, audits check controls", "FMEA определяет")],
        "example": "Anita swapped a visual label check for a scan match — now the wrong label can't print.",
        "example_cue": "Анита заменила",
        "script": "Контроль следующим процессом сильнее вместе с другими методами Лин. Пока-ёкэ исключает "
                  "неверную деталь или шаг. Дзидока и андон останавливают линию и зовут помощь. Стандартная "
                  "работа и визуальные стандарты показывают годное и брак. FMEA определяет риски, а аудиты "
                  "проверяют, что контроль реально работает. Анита заменила визуальную проверку этикетки "
                  "сканированием. Теперь неверная этикетка просто не напечатается. Где ещё это сработает?",
    },
    {
        "key": "p10", "num": 10, "title": "Electronics Examples",
        "points": [("SMT: optical inspection, verified feeders", "На SMT"),
                   ("Assembly: barcode for the PCB, screw counter", "На сборке"),
                   ("Firmware: version interlock", "На прошивке"),
                   ("Packing: weight check and scans", "упаковке")],
        "example": "Each check sits right after the step it protects. Final inspection is the last safety "
                   "net.",
        "example_cue": "Каждая проверка стоит",
        "script": "Пройдём по линии. На SMT автоматическая оптическая инспекция проверяет платы, а питатели "
                  "сверяют. На сборке штрихкод подтверждает нужную PCB, а счётчик — каждый винт. На "
                  "прошивке блокировка проверяет версию до выпуска. На упаковке взвешивание и сканы ловят "
                  "недостающий аксессуар. Заметьте закономерность. Каждая проверка стоит сразу после шага, "
                  "который защищает. А финальный контроль? Это последняя страховка, а не ваша система "
                  "качества.",
    },
    {
        "key": "p11", "num": 11, "title": "Quality at the Source",
        "points": [("Upstream builds to standard", "Предыдущий этап"),
                   ("Downstream accepts only good output", "Следующий"),
                   ("Problems go back to the station that made them", "Любая проблема сразу"),
                   ("Beware the inspection trap", "осторожно: ловушка контроля")],
        "example": "Anita's line once had an inspector after every station. She moved three into prevention "
                   "projects.",
        "example_cue": "Линия Аниты когда-то",
        "script": "Контроль следующим процессом поддерживает качество у источника. Предыдущий этап работает "
                  "по стандарту. Следующий принимает только годное. Любая проблема сразу возвращается на "
                  "станцию, где возникла, и причину устраняют. А теперь осторожно: ловушка контроля. "
                  "Контролёр после каждой станции стоит дорого и скрывает слабые процессы. Линия Аниты "
                  "когда-то так и работала. Она перевела трёх контролёров в проекты по предотвращению. "
                  "Можно ли доверять оставшимся проверкам?",
    },
    {
        "key": "p12", "num": 12, "title": "Can You Trust the Check?",
        "points": [("False accepts let defects escape", "Ложный пропуск"),
                   ("False rejects invite bypassing", "Ложный отказ"),
                   ("Clear definitions, photos, boundary samples", "Поэтому чётко опишите"),
                   ("Train the checkers", "Обучите тех, кто проверяет"),
                   ("Calibrate gauges, run MSA", "Калибруйте"),
                   ("Control lighting and viewing distance", "Контролируйте")],
        "example": "Anita's two inspectors disagreed on one seal in five. Better samples fixed it.",
        "example_cue": "Два контролёра Аниты",
        "script": "Проверка полезна, только если ей можно доверять. Ложный пропуск выпускает дефект дальше. "
                  "Ложный отказ даёт лишнюю переделку, и люди начинают обходить проверку. Поэтому чётко "
                  "опишите дефекты, с фото и пограничными образцами. Обучите тех, кто проверяет. Калибруйте "
                  "средства измерения и проведите анализ измерений, MSA. Контролируйте освещение и "
                  "расстояние обзора. Два контролёра Аниты расходились по одному уплотнению из пяти. Лучшие "
                  "образцы это исправили. Как же измерить успех?",
    },
    {
        "key": "p13", "num": 13, "title": "KPIs for Next Inspection",
        "points": [("First pass yield up", "Выход годных с первого раза"),
                   ("Escape rate down", "Доля пропусков должна падать"),
                   ("Rework, repeat defects, response time", "Следите за долей"),
                   ("False calls tracked", "И считайте ложные")],
        "example": "Yield rising while inspection effort falls = you're winning.",
        "example_cue": "Если выход",
        "script": "Нужен сбалансированный набор показателей. Выход годных с первого раза должен расти. Доля "
                  "пропусков должна падать. Это дефекты, пойманные дальше по потоку, позже, чем следовало. "
                  "Следите за долей переделок и повторными дефектами. Измеряйте время реакции, от сигнала "
                  "до изоляции. И считайте ложные срабатывания, чтобы знать надёжность проверок. Если выход "
                  "растёт, а затраты на контроль падают, вы выигрываете. Готовы увидеть результаты Аниты?",
    },
    {
        "key": "p14", "num": 14, "title": "Case Study: Camera Line",
        "points": [("Hand-off checks at 4 risk points", "Она ввела проверки"),
                   ("Reaction plan posted at each gate", "У каждого"),
                   ("Seal and label checks became interlocks", "Проверки уплотнения"),
                   ("Weekly escape review with the source", "И еженедельно")],
        "example": "After 8 weeks: escapes 18 → 3 a week, rework more than halved, first pass yield 98.5%.",
        "example_cue": "Через восемь",
        "script": "Вот что сделала Анита. Она ввела проверки передачи в четырёх точках риска. У каждого "
                  "поста — вывешенный план реагирования. Проверки уплотнения и этикетки стали блокировками. "
                  "И еженедельно разбирала каждый пропуск со станцией-источником. Через восемь недель "
                  "пропуски упали с восемнадцати в неделю до трёх. Переделки упали больше чем вдвое. Выход "
                  "с первого раза вырос до девяноста восьми с половиной процентов. А как внедрите вы?",
    },
    {
        "key": "p15", "num": 15, "title": "Roadmap & Daily Checklist",
        "points": [("Select by risk and Pareto, map the flow", "по риску и Парето"),
                   ("Design checks with reaction plans", "Спланируйте"),
                   ("Pilot one line, compare before / after", "Опробуйте"),
                   ("Standardize SOP, FMEA, training", "SOP")],
        "example": "Daily questions: Are the criteria visible? Can your operators explain the reaction plan?",
        "example_cue": "Каждый день задавайте",
        "script": "Внедряйте шаг за шагом. Выберите один продукт по риску и Парето. Нарисуйте поток и "
                  "перечислите критические точки. Спланируйте проверки у источника, самоконтроль и "
                  "следующим процессом, с планами реагирования. Опробуйте на одной линии и сравните до и "
                  "после. Затем стандартизируйте SOP, FMEA и обучение. Каждый день задавайте простые "
                  "вопросы. Видны ли критерии? Могут ли операторы объяснить план реагирования? Всегда "
                  "защищайте следующий процесс.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Don't make", "sub": "a defect", "icon": "wrench", "with": 2},
        {"label": "Don't pass", "sub": "a defect", "icon": "lock", "with": 3},
        {"label": "Don't accept", "sub": "a defect", "icon": "shield", "with": 4}]},
    "p02": {"type": "flow", "items": [
        {"label": "At assembly", "sub": "Seconds to fix", "icon": "wrench", "tone": "good", "with": "example"},
        {"label": "After test", "sub": "Open, repair, retest", "icon": "test", "with": "example"},
        {"label": "At the customer", "sub": "A return, and a hit to your name", "icon": "box", "tone": "bad", "with": "example"}]},
    "p03": {"type": "ladder", "top": "STRONGEST: CLOSEST TO THE SOURCE", "bottom": "LAST LINE OF DEFENSE", "items": [
        {"label": "Source", "icon": "sensor"}, {"label": "Self", "icon": "hand"},
        {"label": "Next process", "icon": "search"}]},
    "p04": {"type": "flow", "items": [
        {"label": "Your station", "sub": "Follow the SOP", "icon": "wrench", "with": 0},
        {"label": "Check the critical points", "sub": "Product, quantity, label, timing", "icon": "check", "with": 1},
        {"label": "Next process", "sub": "Your customer", "icon": "person", "tone": "good", "with": 2}]},
    "p05": {"type": "icons", "items": [
        {"label": "Back the stop", "icon": "shield"}, {"label": "Respond fast", "icon": "clock"},
        {"label": "Learn, never blame", "icon": "person", "tone": "good"}]},
    "p06": {"type": "icons", "items": [
        {"label": "Customer CTQ", "sub": "Function, safety, fit", "icon": "person", "with": 1},
        {"label": "FMEA + escapes", "sub": "What keeps getting out", "icon": "clipboard", "with": 2},
        {"label": "Slip-in points", "sub": "Wrong part, setting, label", "icon": "label", "with": 3}],
        "then": {"type": "icons", "with": "example", "items": [
            {"label": "Connector lock", "icon": "lock", "with": "example"},
            {"label": "Firmware version", "icon": "chip", "with": "example"},
            {"label": "Housing seal", "icon": "shield", "with": "example"},
            {"label": "Label", "icon": "label", "with": "example"}]}},
    "p07": {"type": "icons", "items": [
        {"label": "Good vs bad samples", "icon": "shape"}, {"label": "The method", "icon": "sensor"},
        {"label": "How often", "icon": "clock"}, {"label": "The reaction", "icon": "warning"}]},
    "p08": {"type": "flow", "items": [
        {"label": "Stop: Andon", "icon": "warning", "tone": "bad"},
        {"label": "Identify", "sub": "Defect, model, serial", "icon": "search"},
        {"label": "Contain", "sub": "Back to the last good unit", "icon": "lock"},
        {"label": "Correct, verify, prevent", "icon": "check", "tone": "good"}]},
    "p09": {"type": "icons", "items": [
        {"label": "Poka Yoke", "icon": "key"}, {"label": "Jidoka + Andon", "icon": "warning"},
        {"label": "Standard work", "icon": "clipboard"}, {"label": "FMEA + audits", "icon": "shield"}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Visual label check", "sub": "Easy to miss", "icon": "search"},
            {"label": "Scan match", "sub": "The wrong label can't print", "icon": "barcode"}]}},
    "p10": {"type": "flow", "items": [
        {"label": "SMT", "sub": "Optical inspection, verified feeders", "icon": "chip"},
        {"label": "Assembly", "sub": "PCB barcode, screw counter", "icon": "barcode"},
        {"label": "Firmware", "sub": "Version interlock", "icon": "lock"},
        {"label": "Packing", "sub": "Weight check and scans", "icon": "scale"}]},
    "p11": {"type": "flow", "items": [
        {"label": "Upstream builds to standard", "icon": "wrench", "with": 0},
        {"label": "Downstream accepts only good", "icon": "check", "with": 1},
        {"label": "Problems go back to the source", "icon": "sequence", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "An inspector after every station", "sub": "Costly; hides weak processes", "icon": "person"},
            {"label": "3 moved to prevention", "sub": "Quality at the source", "icon": "shield"}]}},
    "p12": {"type": "icons", "items": [
        {"label": "False accept", "icon": "cross", "tone": "bad"}, {"label": "False reject", "icon": "warning", "tone": "bad"},
        {"label": "Clear definitions", "icon": "clipboard"}, {"label": "Trained checkers", "icon": "person"},
        {"label": "Calibrate, MSA", "icon": "gear"}, {"label": "Lighting", "icon": "sensor"}],
        "then": {"type": "stat", "value": 5, "prefix": "1 / ", "icon": "search", "label": "seals the two inspectors disagreed on",
                 "unit": "Better boundary samples fixed it", "with": "example"}},
    "p13": {"type": "icons", "items": [
        {"label": "First pass yield", "sub": "Up", "icon": "chartUp", "tone": "good"},
        {"label": "Escape rate", "sub": "Down", "icon": "chartDown", "tone": "good"},
        {"label": "Rework, response time", "icon": "clock"},
        {"label": "False calls", "icon": "warning"}]},
    "p14": {"type": "flow", "items": [
        {"label": "Checks at 4 risk points", "icon": "search", "tone": "good"},
        {"label": "Reaction plan at each gate", "icon": "clipboard", "tone": "good"},
        {"label": "Seal + label interlocks", "icon": "lock", "tone": "good"},
        {"label": "Weekly escape review", "icon": "calendar", "tone": "good"}],
        "then": {"type": "compare", "before": {"label": "Before", "value": 18}, "after": {"label": "After 8 weeks", "value": 3},
                 "unit": "escapes a week", "note": "First pass yield 98.5%", "with": "example"}},
    "p15": {"type": "steps", "items": [
        {"label": "Select by risk", "with": 0}, {"label": "Map the flow", "with": 0},
        {"label": "Design checks", "with": 1}, {"label": "Pilot one line", "with": 2},
        {"label": "Standardize", "with": 3}, {"label": "Ask daily", "with": "example"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "A sensor stops the wrong connector orientation before the part is fitted. Which level of "
                    "inspection is this?",
        "options": ["Source inspection", "Self inspection", "Next-process inspection"],
        "correct": 0,
        "explanation": "It checks the condition that would create the defect, before it happens. That is source "
                       "inspection — the strongest level.",
        "q_script": "Быстрая проверка. Датчик останавливает неверную ориентацию разъёма ещё до установки "
                    "детали. Какой это уровень контроля? Подумайте несколько секунд.",
        "a_script": "Это контроль у источника. Он проверяет условие до возникновения дефекта. Это самый "
                    "сильный уровень.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "Test keeps finding the same loose connector from assembly, so a manager adds an "
                    "inspector after assembly. What's the better move?",
        "options": ["Add a second inspector to be safe", "Keep the inspector and also fix the cause at assembly",
                    "Remove all checks to save cost", "Ask test to stop reporting it"],
        "correct": 1,
        "explanation": "An extra inspector can contain the risk for now, but a repeat defect means the process "
                       "must be fixed at the source — then the temporary check can be removed.",
        "q_script": "Ещё один, и это ситуация. Тест снова и снова находит тот же незакреплённый разъём со "
                    "сборки. Руководитель ставит контролёра после сборки. Как поступить лучше? Подумайте.",
        "a_script": "Пока оставьте проверку, но устраните причину на сборке. Повторный дефект значит: процесс "
                    "надо улучшить у источника. Тогда лишнюю проверку можно убрать.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
