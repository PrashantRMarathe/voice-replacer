"""jidoka in Russian, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Russian neural female voice (ru-RU-SvetlanaNeural).

  bash tools/build_hindi.sh jidoka_ru --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "jd_ru"
NAME = "jidoka_ru"
LANG = "ru"
VOICE = "ru-RU-SvetlanaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Russian script for the voice. Longest first.
SPOKEN = {
    "Sakichi Toyoda": "Сакити Тоёда",
    "Poka Yoke": "пока-ёкэ",
    "Jidoka": "дзидока",
    "Kaizen": "кайдзен",
    "Andon": "андон",
    "PFMEA": "пи-эф-эм-и-эй",
    "SOP": "эс-о-пи",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Дозатор работал всю ночь без сбоев. Но сопло было наполовину забито. К утру у ста сорока "
    "мониторов пациента был тонкий шов. Знакомо? В этом уроке вы изучите дзидоку, "
    "автоматизацию с человеческим участием. Вы увидите, как процесс замечает проблему, сам "
    "останавливается и зовёт помощь, пока брак не накопился. Следим за Анджали, инженером "
    "процесса на линии мониторов пациента."
)
OUTRO_SCRIPT = (
    "Итак, три вещи. Сначала определите норму, чтобы процесс знал, как выглядит отклонение. "
    "Обнаруживайте, останавливайте и изолируйте у источника, не передавайте брак дальше. И "
    "каждая остановка это урок: устраняйте коренную причину, чтобы не повторялось. Задание на "
    "неделю. Выберите один автоматический процесс и запишите, что должно его останавливать. "
    "Отличная работа! Дальше вы изучите кайдзен."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Jidoka Is",
        "points": [("Detect an abnormality", "сам обнаруживает отклонение"),
                   ("Stop or contain", "останавливает или изолирует"),
                   ("Correct, then prevent", "Затем люди исправляют")],
        "example": "Anjali's dispenser seals the front bezel of every patient monitor.",
        "example_cue": "Задачей Анджали",
        "script": "Дзидоку часто называют автоматизацией с человеческим участием. Процесс сам обнаруживает "
                  "отклонение от нормы. Он останавливает или изолирует работу, чтобы брак не ушёл дальше. "
                  "Затем люди исправляют это и не дают повториться. Задачей Анджали был дозатор клея. Он "
                  "герметизирует рамку каждого монитора пациента. Так что меняется с дзидокой?",
    },
    {
        "key": "p02", "num": 2, "title": "Without and With Jidoka",
        "points": [("Defects travel vs caught at source", "Без дзидоки брак"),
                   ("Hesitation vs clear stop rules", "Люди боятся"),
                   ("Inspection vs built-in quality", "качество зависит")],
        "example": "Without it: 140 thin seals, found at leak test the next morning.",
        "example_cue": "Без неё",
        "script": "Без дзидоки брак проходит много постов, пока его кто-то заметит. Люди боятся остановить, "
                  "ведь никто не разрешал. Сортировка становится нормой, а качество зависит от финального "
                  "контроля. С дзидокой брак ловят у источника. Правила остановки ясны, качество встроено в "
                  "процесс. Без неё Анджали утром нашла сто сорок тонких швов. Откуда эта идея?",
    },
    {
        "key": "p03", "num": 3, "title": "Where It Came From",
        "points": [("Sakichi Toyoda's automatic loom", "Она восходит к автоматическому станку Сакити Тоёды"),
                   ("It stopped when a thread broke", "сам останавливался"),
                   ("One of the two pillars of TPS", "двух опор")],
        "example": "Just-in-Time moves material well. Jidoka makes sure it doesn't move defects well.",
        "example_cue": "Вот связь",
        "script": "Она восходит к автоматическому станку Сакити Тоёды. Хитрость была не в скорости. Станок "
                  "сам останавливался при обрыве нити, а не ткал плохую ткань. Эта идея стала одной из двух "
                  "опор Производственной системы Тойоты. Вот связь. «Точно вовремя» эффективно движет "
                  "материал. Дзидока следит, чтобы вы не двигали эффективно брак. Значит ли это меньше "
                  "людей?",
    },
    {
        "key": "p04", "num": 4, "title": "People Still Matter",
        "points": [("Machines watch, people think", "Машины наблюдают"),
                   ("One person can run several machines", "один человек может"),
                   ("Judgment, repair, improvement", "на решения")],
        "example": "Anjali's operator used to stare at the bead all shift. Now she runs two stations.",
        "example_cue": "Оператор Анджали",
        "script": "Нет. Дзидока не убирает людей. Машины наблюдают, а люди думают. Машина сама сигналит, "
                  "когда нужна помощь, поэтому один человек может вести несколько машин. Его время идёт на "
                  "решения, ремонт, стандарты и улучшения. Оператор Анджали раньше всю смену смотрела на "
                  "валик клея. Теперь она ведёт два поста и решает проблемы. Как работает цикл?",
    },
    {
        "key": "p05", "num": 5, "title": "Step 1: Detect",
        "points": [("Define normal first", "Определите норму"),
                   ("Then sense the deviation", "вы замечаете, когда"),
                   ("Sensors, checks, tests, monitors", "датчики, зрение")],
        "example": "Normal bead: 2.0 to 2.4 mm wide, no gaps.",
        "example_cue": "Для Анджали",
        "script": "В цикле четыре шага. Обнаружить, остановить, исправить и предотвратить. Для обнаружения "
                  "сначала нужно одно. Определите норму. Нельзя заметить отклонение, не зная, как выглядит "
                  "хорошее. Затем вы замечаете, когда процесс уходит от нормы. Это делают датчики, зрение, "
                  "тесты, контроль момента и проверки оператора. Для Анджали норма была валик шириной от "
                  "двух до двух целых четырёх десятых миллиметра, без разрывов. Что дальше?",
    },
    {
        "key": "p06", "num": 6, "title": "Steps 2 to 4: Stop, Correct, Prevent",
        "points": [("Stop or contain to match the risk", "Остановить или изолировать"),
                   ("Correct: restore the standard", "Исправить значит"),
                   ("Prevent: remove the root cause", "Предотвратить значит")],
        "example": "Correcting isn't the same as preventing. A cleaned nozzle can block again.",
        "example_cue": "Запомните",
        "script": "Остановить или изолировать, по уровню риска. Это может быть остановка машины, блокировка "
                  "поста, задержанное изделие или заблокированная операция. Исправить значит вернуть "
                  "утверждённый стандарт и найти затронутую продукцию. Предотвратить значит устранить "
                  "коренную причину и обновить стандарт. Запомните. Исправить не значит предотвратить. "
                  "Чистое сопло завтра снова забьётся. Чем это отличается от автоматизации?",
    },
    {
        "key": "p07", "num": 7, "title": "Jidoka vs Plain Automation",
        "points": [("Automation does the work", "Простая автоматизация"),
                   ("Jidoka also judges the work", "Дзидока добавляет"),
                   ("Fast machines make fast defects", "Быстрая машина")],
        "example": "Anjali's dispenser: fully automatic, but blind. It kept dispensing all night.",
        "example_cue": "Дозатор Анджали",
        "script": "Простая автоматизация делает работу. Дзидока добавляет суждение о работе. Обычная машина "
                  "работает, пока что-то не заклинит. Машина с дзидокой останавливается при заданном "
                  "отклонении и зовёт человека. И вот опасность. Быстрая машина быстро делает брак. Дозатор "
                  "Анджали был полностью автоматическим, но слепым. Он всю ночь клал тонкие валики. Какие "
                  "принципы вам нужны?",
    },
    {
        "key": "p08", "num": 8, "title": "Core Principles",
        "points": [("No defect forward", "Брак дальше не идёт"),
                   ("No abnormality hidden", "Отклонения не скрываем"),
                   ("No repeat accepted without action", "Повтор проблемы")],
        "example": "Three questions: what's normal? How do we detect a deviation? What happens next?",
        "example_cue": "Задайте о любом процессе",
        "script": "Запомните три коротких правила. Брак дальше не идёт. Отклонения не скрываем. Повтор "
                  "проблемы без действий не принимаем. Сочетайте контроль машины и суждение человека. И не "
                  "перезапускайте, ничему не научившись. Каждая остановка должна делать процесс чуть "
                  "сильнее. Задайте о любом процессе три вопроса. Что норма? Как обнаружим отклонение? И "
                  "что именно будет после? Ответите для своей линии?",
    },
    {
        "key": "p09", "num": 9, "title": "Andon",
        "points": [("Green: normal", "Зелёный значит"),
                   ("Yellow: help needed", "Жёлтый значит"),
                   ("Red: stop, contain, escalate", "Красный значит")],
        "example": "Anjali's rule: the team leader answers a yellow within two minutes.",
        "example_cue": "На линии Анджали",
        "script": "Андон делает проблемы видимыми: огни, звуки, экраны. Зелёный значит норма, работайте по "
                  "стандарту. Жёлтый значит нужна помощь, и быстро идёт лидер. Красный значит критическое "
                  "отклонение. Безопасно остановите, изолируйте и эскалируйте. Затем найдите последнее "
                  "хорошее изделие. На линии Анджали лидер отвечает на жёлтый за две минуты. Как быстро "
                  "помощь приходит к вам?",
    },
    {
        "key": "p10", "num": 10, "title": "An Andon Culture",
        "points": [("A call is useful information", "Настоящий вызов андона"),
                   ("Never punish a stop", "Не наказывайте"),
                   ("Calls may rise at first", "вызовов сначала больше")],
        "example": "Andon calls doubled in month one, then halved by month three.",
        "example_cue": "На линии Анджали",
        "script": "Андон работает, только если ему доверяют. Настоящий вызов андона это полезная "
                  "информация, а не помеха. Не наказывайте за остановку, иначе люди скроют проблемы ради "
                  "выработки. И ждите сюрприза. Когда проблемы видны, вызовов сначала больше. На линии "
                  "Анджали вызовы андона в первый месяц удвоились. К третьему месяцу их стало вдвое меньше, "
                  "причины устраняли. Ваша команда подаст сигнал?",
    },
    {
        "key": "p11", "num": 11, "title": "Strongest Controls First",
        "points": [("Eliminate, or prevent by design", "Сначала исключите"),
                   ("Detect and stop immediately", "Затем обнаружьте"),
                   ("Warnings and inspection last", "Потом предупреждения")],
        "example": "Good poka yoke: simple, close to the source, hard to bypass, easy to challenge-test.",
        "example_cue": "Хорошая Poka",
        "script": "Используйте самый сильный контроль. Сначала исключите возможность ошибки или "
                  "предотвратите её конструкцией. Затем обнаружьте ошибку и сразу остановитесь. Потом "
                  "предупреждения, а контроль ниже по потоку лишь как запасная защита. Хорошая Poka Yoke "
                  "проста, близка к источнику и трудно обходится. И её легко проверить каждую смену. Что же "
                  "построила Анджали?",
    },
    {
        "key": "p12", "num": 12, "title": "Anjali's Jidoka Station",
        "points": [("A sensor measures every bead", "измеряет каждый валик"),
                   ("Out of limits: dispenser stops", "дозатор останавливается"),
                   ("Andon, and hold to the last good unit", "Андон зовёт")],
        "example": "First real stop: one monitor affected, not 140.",
        "example_cue": "Первая реальная остановка",
        "script": "Она добавила датчик зрения, который сразу после нанесения измеряет каждый валик. Если "
                  "ширина вне допуска, дозатор останавливается, а изделие задерживается. Андон зовёт "
                  "лидера. Всё с последнего хорошего изделия проверяется. Первая реальная остановка была "
                  "через две недели. Затронут один монитор, а не сто сорок. Но почему забилось сопло?",
    },
    {
        "key": "p13", "num": 13, "title": "Root Cause After the Stop",
        "points": [("Stopping reveals; analysis improves", "Остановка выявляет"),
                   ("Ask why, with evidence", "Почему забилось сопло"),
                   ("Fix it, then standardize", "Она добавила")],
        "example": "Adhesive cured in the nozzle during breaks. No purge step in the standard.",
        "example_cue": "Клей застывал",
        "script": "Остановка выявляет проблему. Анализ коренных причин превращает её в улучшение. Почему "
                  "забилось сопло? Клей застывал в нём в перерывах. Почему? Не было продувки после паузы. "
                  "Почему? Стандарт не учитывал перерывы. Она добавила автопродувку после любой паузы и "
                  "датчик давления. PFMEA и SOP тоже обновили. Как вы измерите успех?",
    },
    {
        "key": "p14", "num": 14, "title": "Measure the Right Things",
        "points": [("First pass yield and escapes", "Следите за выходом с первого раза"),
                   ("время реакции на андон", "время реакции на андон"),
                   ("Repeat abnormalities", "повторными отклонениями")],
        "example": "First pass yield: 97.5% → 99.0%. Escapes: zero in 90 days.",
        "example_cue": "Итоги Анджали",
        "script": "Измеряйте реакцию и повторы, а не только число остановок. Следите за выходом с первого "
                  "раза и утечками к клиенту. Отслеживайте время реакции на андон, от вызова до прихода "
                  "помощи. Следите за повторными отклонениями. Их должно становиться меньше. Итоги Анджали "
                  "ясны. Выход с первого раза вырос на полтора пункта, до девяноста девяти процентов. За "
                  "девяносто дней ни одного ушедшего шва. Кто всё это делает?",
    },
    {
        "key": "p15", "num": 15, "title": "Roles and Your Roadmap",
        "points": [("Operators detect, call and stop", "Операторы обнаруживают"),
                   ("Leaders respond and restore", "Лидеры быстро реагируют"),
                   ("A 30-60-90 day rollout", "Внедрите за девяносто дней")],
        "example": "Days 0–30: define abnormal. 31–60: detect and train. 61–90: fix top repeats.",
        "example_cue": "В первые тридцать дней",
        "script": "У каждого своя роль. Операторы обнаруживают, зовут, останавливают и дают факты. Лидеры "
                  "быстро реагируют и восстанавливают стандарт. Ремонтники держат датчики и блокировки в "
                  "порядке, руководство защищает право остановки. Внедрите за девяносто дней. В первые "
                  "тридцать дней определите отклонение и выберите пилот. Затем стройте обнаружение и "
                  "обучайте. Наконец, устраните главные повторы. С чего начнёте?",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "flow", "items": [
        {"label": "Detect", "icon": "sensor", "with": 0},
        {"label": "Stop", "icon": "lock", "with": 1},
        {"label": "Correct", "icon": "wrench", "with": 2},
        {"label": "Prevent", "icon": "shield", "tone": "good", "with": 2}]},
    "p02": {"type": "versus", "items": [
        {"label": "Without Jidoka", "sub": "Defects travel, found later", "icon": "cross", "tone": "bad", "with": 0},
        {"label": "With Jidoka", "sub": "Caught at the source", "icon": "check", "tone": "good", "with": 2}],
        "then": {"type": "stat", "value": 140, "icon": "warning", "label": "thin seals by morning",
                 "unit": "found at leak test", "with": "example"}},
    "p03": {"type": "timeline", "items": [
        {"label": "Loom stops on a broken thread", "sub": "Early 1900s", "icon": "gear", "with": 0},
        {"label": "Pillar of TPS", "sub": "TPS", "icon": "stack", "with": 2},
        {"label": "No defects moved on", "sub": "Today", "icon": "shield", "tone": "good", "with": "example"}]},
    "p04": {"type": "versus", "items": [
        {"label": "Watching one machine", "sub": "All shift", "icon": "search", "tone": "bad", "with": 0},
        {"label": "Running two stations", "sub": "And solving problems", "icon": "person", "tone": "good", "with": "example"}]},
    "p05": {"type": "icons", "items": [
        {"label": "Define normal", "icon": "clipboard", "with": 0},
        {"label": "Sense the drift", "icon": "sensor", "with": 1},
        {"label": "Tests, monitors", "icon": "test", "with": 2}],
        "then": {"type": "stat", "value": 2.0, "decimals": 1, "suffix": "–2.4 mm", "icon": "pin", "label": "normal bead width",
                 "unit": "no gaps", "with": "example"}},
    "p06": {"type": "steps", "items": [
        {"label": "Stop or contain", "with": 0},
        {"label": "Correct", "with": 1},
        {"label": "Prevent", "with": 2}]},
    "p07": {"type": "versus", "items": [
        {"label": "Plain automation", "sub": "Kept dispensing all night", "icon": "gear", "tone": "bad", "with": 0},
        {"label": "Jidoka", "sub": "Stops and calls", "icon": "sensor", "tone": "good", "with": 1}]},
    "p08": {"type": "icons", "items": [
        {"label": "No defect forward", "icon": "lock", "with": 0},
        {"label": "No abnormality hidden", "icon": "search", "with": 1},
        {"label": "No repeat without action", "icon": "key", "tone": "good", "with": 2}]},
    "p09": {"type": "icons", "items": [
        {"label": "Green: normal", "sub": "Keep to standard", "icon": "check", "tone": "good", "with": 0},
        {"label": "Yellow: help", "sub": "Leader comes fast", "icon": "person", "with": 1},
        {"label": "Red: stop", "sub": "Contain, escalate", "icon": "warning", "tone": "bad", "with": 2}]},
    "p10": {"type": "bars", "label": "", "note": "Andon calls per week", "with": 2, "items": [
        {"label": "Before", "value": 10, "with": 2},
        {"label": "Month 1", "value": 20, "with": "example"},
        {"label": "Month 3", "value": 10, "tone": "good", "with": "example"}]},
    "p11": {"type": "ladder", "top": "STRONGEST", "bottom": "WEAKEST", "items": [
        {"label": "Eliminate or prevent", "icon": "shape", "with": 0},
        {"label": "Detect and stop", "icon": "sensor", "with": 1},
        {"label": "Warn", "icon": "warning", "with": 2},
        {"label": "Inspect later", "icon": "search", "with": 2}]},
    "p12": {"type": "flow", "items": [
        {"label": "Sensor checks every bead", "icon": "sensor", "with": 0},
        {"label": "Dispenser stops", "icon": "lock", "with": 1},
        {"label": "Andon, hold to last good", "icon": "warning", "with": 2}],
        "then": {"type": "compare", "before": {"label": "Before", "value": 140}, "after": {"label": "With Jidoka", "value": 1},
                 "unit": "monitors affected per nozzle problem", "with": "example"}},
    "p13": {"type": "steps", "items": [
        {"label": "Nozzle blocked", "with": 1},
        {"label": "Adhesive cured in breaks", "with": "example"},
        {"label": "No purge step", "with": "example"},
        {"label": "Auto-purge + pressure monitor", "with": 2}]},
    "p14": {"type": "compare", "before": {"label": "Before", "value": 97.5}, "after": {"label": "After", "value": 99.0},
            "decimals": 1, "suffix": "%", "unit": "first pass yield", "note": "Zero escapes in 90 days", "with": "example"},
    "p15": {"type": "timeline", "items": [
        {"label": "Define abnormal, pilot", "sub": "Days 0–30", "icon": "clipboard", "with": 2},
        {"label": "Detect, train", "sub": "31–60", "icon": "sensor", "with": 2},
        {"label": "Fix top repeats", "sub": "61–90", "icon": "check", "tone": "good", "with": 2}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "What makes Jidoka different from ordinary automation?",
        "options": ["It runs faster",
                    "It detects a defined abnormality, stops, and calls a person",
                    "It needs no people at all"],
        "correct": 1,
        "explanation": "Automation does the work; Jidoka also judges it. It stops on a defined abnormality and "
                       "signals for human help, so defects don't multiply.",
        "q_script": "Быстрая проверка. Чем дзидока отличается от обычной автоматизации? Подумайте пару "
                    "секунд.",
        "a_script": "Второй вариант. Она обнаруживает заданное отклонение, сама останавливается и зовёт "
                    "человека. И брак не множится.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "An operator sees an abnormal seal, but the line is behind target. What should she do?",
        "options": ["Keep going and report it at the end of the shift",
                    "Call Andon and hold the unit, as the stop rules say",
                    "Fix it quietly herself and carry on"],
        "correct": 1,
        "explanation": "No defect forward, no abnormality hidden. Calling Andon and holding the unit protects "
                       "the customer, even when output is behind.",
        "q_script": "Ещё один, это ситуация. Оператор видит плохой шов, но линия отстаёт от плана. Что ей "
                    "делать? Подумайте.",
        "a_script": "Вызвать андон и задержать изделие, как говорят правила. Брак дальше не идёт, отклонения "
                    "не скрываем, даже при отставании.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
