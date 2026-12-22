"""gemba in Russian, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Russian neural female voice (ru-RU-SvetlanaNeural).

  bash tools/build_hindi.sh gemba_ru --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "gb_ru"
NAME = "gemba_ru"
LANG = "ru"
VOICE = "ru-RU-SvetlanaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Russian script for the voice. Longest first.
SPOKEN = {
    "Genbutsu": "гэмбуцу",
    "Genjitsu": "гэндзицу",
    "Hancho": "ханчо",
    "Gemba": "гемба",
    "PPE": "пи-пи-и",
    "ESD": "и-эс-ди",
    "3G": "три-джи",
    "G": "джи",
    "A": "эй",
    "B": "би",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Дашборд говорил: смена B небрежна. На аудиотесте у неё вдвое больше брака наушников, чем "
    "у смены A. План был прост: переобучить смену B. Никто не держал в руках ни одного "
    "бракованного наушника. Знакомо? В этом уроке вы изучите гемба и 3G за ним. Вы узнаете, "
    "как идти на реальное место, осматривать реальную вещь и проверять реальные факты. Наш "
    "пример — Манодж, мастер линии беспроводных наушников."
)
OUTRO_SCRIPT = (
    "Итак, три вещи на память. Идите на реальное место и наблюдайте реальные циклы, прежде "
    "чем решать. Берите в руки реальную вещь и сравнивайте с хорошей. И проверяйте реальные "
    "факты: количество, время и знаменатель. Ваше задание на неделю: возьмите одну "
    "повторяющуюся проблему и проведите тридцатиминутный визит 3G. Отличная работа! Дальше вы "
    "изучите ханчо, лидерство в цеху."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "Go and See",
        "points": [("Gemba: the real place", "Гемба значит"),
                   ("Genbutsu: the real thing", "Гэмбуцу значит"),
                   ("Genjitsu: the real facts", "Гэндзицу значит")],
        "example": "Manoj's rule: no decision on shift B until he'd held a failed earbud.",
        "example_cue": "Манодж ввёл одно правило",
        "script": "Лин учит простой привычке: сначала пойди и посмотри, потом решай. Это три японских "
                  "слова, их часто называют 3G. Гемба значит реальное место, где идёт работа. Гэмбуцу "
                  "значит реальная вещь, например бракованная деталь. Гэндзицу значит реальные факты. "
                  "Манодж ввёл одно правило: никаких решений по смене B, пока он не подержит бракованный "
                  "наушник в руке. Почему это важно?",
    },
    {
        "key": "p02", "num": 2, "title": "Why Reports Aren't Enough",
        "points": [("Dashboards show symptoms", "Дашборды показывают"),
                   ("Reports hide the context", "Отчёты скрывают"),
                   ("Facts stop the blame", "А факты останавливают")],
        "example": "The dashboard showed shift B's failures. It didn't show why.",
        "example_cue": "Дашборд Маноджа",
        "script": "Потому что отчёты рассказывают лишь часть истории. Дашборды показывают симптомы, а не "
                  "причины. Отчёты скрывают порядок действий, обходные пути и контекст. Деталь, оснастка "
                  "или рабочее место часто показывают то, чего нет в таблицах. А факты останавливают поиск "
                  "виноватых и трату денег на неверное решение. Дашборд Маноджа показал, что смена B "
                  "бракует больше. Но не показал почему. С чего же начать?",
    },
    {
        "key": "p03", "num": 3, "title": "3G in One View",
        "points": [("Where did it happen?", "Гемба спрашивает"),
                   ("What exactly was affected?", "Гэмбуцу спрашивает"),
                   ("What actually occurred?", "Гэндзицу спрашивает")],
        "example": "Line 2 · audio test · left earbud · 22 of 1,100 on shift B",
        "example_cue": "У Маноджа",
        "script": "Думайте о каждом G как о вопросе. Гемба спрашивает: где это случилось? Линия, пост, "
                  "операция. Гэмбуцу спрашивает: что именно затронуто? Изделие, деталь, инструмент. "
                  "Гэндзицу спрашивает: что произошло на самом деле? Время, количество, измерения. У "
                  "Маноджа это линия два, аудиотест и левый наушник. Двадцать два отказа на тысячу сто, в "
                  "смене B. Итак, идём на место.",
    },
    {
        "key": "p04", "num": 4, "title": "Gemba: The Real Place",
        "points": [("Have a clear question", "Начните с ясного вопроса"),
                   ("Tell the area owner, wear the PPE", "Предупредите владельца участка"),
                   ("Watch several full cycles", "Наблюдайте несколько"),
                   ("Compare with the standard", "Сравните увиденное")],
        "example": "Manoj's question: what's different at audio test on shift B?",
        "example_cue": "Вопрос Маноджа",
        "script": "Начните с ясного вопроса и целевого процесса. Предупредите владельца участка и "
                  "соблюдайте правила СИЗ и ESD. Наблюдайте несколько полных циклов, не вмешиваясь. "
                  "Сравните увиденное с утверждённой стандартной работой. Потом задайте нейтральные вопросы "
                  "и запишите каждое отклонение, со временем и местом. Вопрос Маноджа был коротким: что "
                  "иначе на аудиотесте в смене B? Как же вести себя там?",
    },
    {
        "key": "p05", "num": 5, "title": "Gemba Manners",
        "points": [("не внезапная проверка", "это не внезапная"),
                   ("Listen before suggesting", "Сначала слушайте"),
                   ("Never judge from one cycle", "никогда не судите")],
        "example": "Manoj stayed through a full shift B hour, and asked: “What makes this job hard?”",
        "example_cue": "Манодж провёл в смене B",
        "script": "Визит на гемба — это не внезапная проверка и не поиск виноватого. Сначала слушайте, "
                  "потом предлагайте. Не прерывайте критичную работу. И никогда не судите по одному циклу: "
                  "один цикл может обмануть. Манодж провёл в смене B целый час. Он задал один вопрос: что "
                  "делает эту работу трудной для вас? Ответы его удивили. Но что нужно взять в руки?",
    },
    {
        "key": "p06", "num": 6, "title": "Genbutsu: The Real Thing",
        "points": [("The failed unit, the part, the tool", "Это бракованное изделие"),
                   ("Record model, lot, time, station", "Запишите модель"),
                   ("Compare bad with good", "Сравните плохое изделие")],
        "example": "Failed left earbuds: dull, grainy solder on the speaker wire. Good ones: bright and "
                   "smooth.",
        "example_cue": "Манодж сравнил",
        "script": "Возьмите реальную вещь. Это бракованное изделие, компонент, оснастка или инструмент. "
                  "Запишите модель, партию, время и пост, прежде чем трогать. Осмотрите, не меняя улик. "
                  "Сравните плохое изделие с хорошим, рядом, при одном свете. Манодж сравнил бракованные "
                  "левые наушники с хорошими. Бракованные пайки были тусклыми и зернистыми. Что могло это "
                  "вызвать?",
    },
    {
        "key": "p07", "num": 7, "title": "Safety Comes First",
        "points": [("Never bypass an interlock", "Никогда не обходите"),
                   ("Lockout before opening equipment", "Сначала заблокируйте"),
                   ("ESD handling for electronics", "С электроникой работайте")],
        "example": "Manoj asked the technician to cool and lock out the iron before checking it.",
        "example_cue": "Манодж попросил",
        "script": "Одно правило важнее любопытства. Никогда не обходите блокировку и не вскрывайте "
                  "оборудование под напряжением, лишь бы увидеть. Сначала заблокируйте, и пусть это делает "
                  "квалифицированный человек. С электроникой работайте с защитой ESD, иначе создадите новые "
                  "дефекты во время расследования. Манодж попросил техника остудить и заблокировать "
                  "паяльную станцию до проверки. Безопасные улики — хорошие улики. А что с фактами?",
    },
    {
        "key": "p08", "num": 8, "title": "Genjitsu: The Real Facts",
        "points": [("Facts, not opinions", "Заменяйте мнения"),
                   ("количество со знаменателем", "Берите количество"),
                   ("A signal isn't proof", "сигнал к расследованию")],
        "example": "Shift B: 22 of 1,100 (2.0%). Shift A: 9 of 1,050 (0.9%).",
        "example_cue": "У смены B",
        "script": "Заменяйте мнения фактами. «Тест идёт медленно» — это мнение. «Медиана времени теста "
                  "выросла с сорока шести до шестидесяти одной секунды» — это факт. Берите количество со "
                  "знаменателем и надёжные отметки времени. У смены B двадцать два отказа на тысячу сто. У "
                  "смены A девять примерно на тысячу. Эта разница — сигнал к расследованию. Но доказывает "
                  "ли она, что виновата смена B?",
    },
    {
        "key": "p09", "num": 9, "title": "One Connected Investigation",
        "points": [("Define and contain first", "Опишите проблему"),
                   ("Place, thing, facts, together", "идите на место"),
                   ("Test causes before fixing", "Потом проверяйте")],
        "example": "Manoj held suspect earbuds from shift B before anything else.",
        "example_cue": "Манодж сначала задержал",
        "script": "Нет. Поэтому используйте 3G как одно связанное расследование, а не три галочки. Опишите "
                  "проблему в цифрах и сначала защитите клиента. Затем идите на место, осматривайте вещь и "
                  "собирайте факты, всё вместе. Потом проверяйте возможные причины, прежде чем менять "
                  "что-то навсегда. Манодж сначала задержал все подозрительные наушники смены B. Потом "
                  "вернулся на пост. Что показало ему место?",
    },
    {
        "key": "p10", "num": 10, "title": "What the Place Showed",
        "points": [("Same people, same method", "работала тем же методом"),
                   ("A different soldering tip", "к жалу паяльника"),
                   ("Changed on Monday night", "сменили в понедельник")],
        "example": "Shift B's iron had a smaller tip from the spares crib. Not the standard one.",
        "example_cue": "Оно пришло",
        "script": "Сначала всё выглядело нормально. Смена B работала тем же методом, что и смена A, шаг за "
                  "шагом. Потом Манодж присмотрелся к жалу паяльника. Оно было меньше, чем на посту смены "
                  "A. Его сменили в понедельник ночью. Оно пришло со склада запчастей и не было "
                  "стандартным. Может ли меньшее жало давать слабую пайку? Как это выяснить?",
    },
    {
        "key": "p11", "num": 11, "title": "What the Facts Showed",
        "points": [("Failures by station and time", "Манодж разложил"),
                   ("Started right after the tip change", "начались со смены"),
                   ("A controlled trial confirmed it", "Затем контролируемое испытание")],
        "example": "Trial: standard tip 1 failure in 300. Smaller tip: 7 in 300.",
        "example_cue": "Со стандартным жалом",
        "script": "Манодж разложил каждый отказ по посту, времени и партии. Они начались со смены после "
                  "замены жала, и только на этом посту. Затем контролируемое испытание, одобренное "
                  "инженерами, проверило оба жала. Со стандартным жалом отказал один наушник из трёхсот. С "
                  "меньшим — семь. Меньшее жало не давало пайке достаточно тепла. Так была ли смена B "
                  "небрежной?",
    },
    {
        "key": "p12", "num": 12, "title": "3G Feeds Root Cause",
        "points": [("Every why backed by evidence", "каждое почему"),
                   ("Never end at “operator error”", "Никогда не останавливайтесь"),
                   ("Ask what made the error possible", "Спросите, какое условие процесса")],
        "example": "Root cause: the spares crib stocked the wrong tip, and the standard didn't name it.",
        "example_cue": "Последнее почему Маноджа",
        "script": "Нет. 3G дают анализу коренных причин реальные улики. В пяти почему каждое почему должно "
                  "опираться на увиденное или измеренное. Никогда не останавливайтесь на ошибке оператора "
                  "или переобучении. Спросите, какое условие процесса сделало ошибку возможной. Последнее "
                  "почему Маноджа было ясным. Склад держал не то жало, а стандарт не называл его тип. Что "
                  "же он изменил?",
    },
    {
        "key": "p13", "num": 13, "title": "Fix and Verify",
        "points": [("Correct tip, named on the standard", "указывал тип жала"),
                   ("Tip check at every shift start", "Проверка жала"),
                   ("Verified over five shifts", "подтвердил результат")],
        "example": "Shift B: 20 per 1,000 down to 8 per 1,000, level with shift A.",
        "example_cue": "Отказы смены B упали",
        "script": "Решение было простым. Стандарт теперь указывал тип жала, а склад держал только нужное. "
                  "Проверка жала вошла в начало каждой смены. Затем он подтвердил результат за пять полных "
                  "смен, а не за один удачный час. Отказы смены B упали с двадцати на тысячу до восьми, как "
                  "у смены A. И переобучать смену B не пришлось. Как сделать это ежедневной привычкой?",
    },
    {
        "key": "p14", "num": 14, "title": "The 30-Minute Gemba Walk",
        "points": [("Purpose and safety first", "обсудите безопасность"),
                   ("Observe, then check the thing and data", "наблюдайте процесс"),
                   ("Agree containment and an owner", "согласуйте сдерживание")],
        "example": "Manoj's question at every stop: “What's the standard, and what's actually happening?”",
        "example_cue": "Любимый вопрос Маноджа",
        "script": "Сделайте это стандартной работой. За тридцатиминутный обход сначала обсудите "
                  "безопасность, отклонение и цель. Потом десять минут наблюдайте процесс на месте работы. "
                  "Осмотрите затронутое изделие и проверьте ключевые данные. Спросите команду о причинах, "
                  "согласуйте сдерживание и назначьте ответственного со сроком. Любимый вопрос Маноджа "
                  "прост: какой стандарт и что происходит на деле? А что спросили бы вы?",
    },
    {
        "key": "p15", "num": 15, "title": "Mistakes to Avoid",
        "points": [("Managing from the dashboard", "Управлять только"),
                   ("Treating one sample as the truth", "Считать один образец"),
                   ("Closing after training", "Закрывать проблему")],
        "example": "Manoj now spends his first 30 minutes of every shift at the gemba.",
        "example_cue": "Теперь Манодж",
        "script": "Остерегайтесь частых ошибок. Управлять только по дашборду. Полагаться на беседы, не "
                  "держа деталь в руках. Считать один образец истиной. Менять настройки во время "
                  "расследования и уничтожать улики. Закрывать проблему после обучения, не проверив, что "
                  "она ушла. Теперь Манодж проводит первые тридцать минут каждой смены на гемба. Смогли бы "
                  "вы так же?",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Gemba", "sub": "Real place", "icon": "walk", "with": 0},
        {"label": "Genbutsu", "sub": "Real thing", "icon": "wave", "with": 1},
        {"label": "Genjitsu", "sub": "Real facts", "icon": "search", "with": 2}]},
    "p02": {"type": "versus", "items": [
        {"label": "Dashboard", "sub": "Shows symptoms", "icon": "chartUp", "with": 0},
        {"label": "The real place", "sub": "Shows causes", "icon": "walk", "tone": "good", "with": 2}]},
    "p03": {"type": "flow", "items": [
        {"label": "Where?", "sub": "Line 2, audio test", "icon": "pin", "with": 0},
        {"label": "What?", "sub": "Left earbud", "icon": "wave", "with": 1},
        {"label": "What occurred?", "sub": "22 of 1,100", "icon": "count", "with": 2}]},
    "p04": {"type": "steps", "items": [
        {"label": "Clear question", "with": 0}, {"label": "Owner, PPE, ESD", "with": 1},
        {"label": "Watch full cycles", "with": 2}, {"label": "Compare with standard", "with": 3}]},
    "p05": {"type": "versus", "items": [
        {"label": "Surprise inspection", "sub": "Hunting for blame", "icon": "cross", "tone": "bad", "with": 0},
        {"label": "Respectful visit", "sub": "“What makes this hard?”", "icon": "person", "tone": "good", "with": "example"}]},
    "p06": {"type": "versus", "items": [
        {"label": "Failed earbud", "sub": "Dull, grainy joint", "icon": "cross", "tone": "bad", "with": "example"},
        {"label": "Good earbud", "sub": "Bright, smooth joint", "icon": "check", "tone": "good", "with": "example"}]},
    "p07": {"type": "icons", "items": [
        {"label": "No bypassed interlocks", "icon": "lock", "with": 0},
        {"label": "Lockout first", "icon": "key", "with": 1},
        {"label": "ESD protection", "icon": "shield", "tone": "good", "with": 2}]},
    "p08": {"type": "bars", "label": "", "note": "Failures per 1,000 earbuds: a signal, not proof", "with": "example", "items": [
        {"label": "Shift A", "value": 9, "with": "example"},
        {"label": "Shift B", "value": 20, "tone": "bad", "with": "example"}]},
    "p09": {"type": "steps", "items": [
        {"label": "Define and contain", "with": 0},
        {"label": "Place", "with": 1}, {"label": "Thing", "with": 1}, {"label": "Facts", "with": 1},
        {"label": "Test causes", "with": 2}]},
    "p10": {"type": "versus", "items": [
        {"label": "Shift B tip", "sub": "Smaller, from the spares crib", "icon": "wrench", "tone": "bad", "with": 1},
        {"label": "Standard tip", "sub": "Shift A", "icon": "check", "tone": "good", "with": 1}]},
    "p11": {"type": "bars", "label": "", "note": "Controlled trial: failures in 300 earbuds", "with": "example", "items": [
        {"label": "Standard tip", "value": 1, "tone": "good", "with": "example"},
        {"label": "Smaller tip", "value": 7, "tone": "bad", "with": "example"}]},
    "p12": {"type": "steps", "items": [
        {"label": "Weak solder joints", "with": 0},
        {"label": "Smaller tip, too little heat", "with": 0},
        {"label": "Wrong tip in the spares crib", "with": "example"},
        {"label": "Tip type not on the standard", "with": "example"}]},
    "p13": {"type": "compare", "before": {"label": "Before", "value": 20}, "after": {"label": "After", "value": 8},
            "unit": "failures per 1,000 earbuds, shift B", "note": "Level with shift A, verified over 5 shifts", "with": "example"},
    "p14": {"type": "timeline", "items": [
        {"label": "Safety, gap, purpose", "sub": "0–5", "icon": "shield", "with": 0, "span": 5},
        {"label": "Observe", "sub": "5–15", "icon": "walk", "with": 1, "span": 10},
        {"label": "Thing and data", "sub": "15–22", "icon": "search", "with": 1, "span": 7},
        {"label": "Causes, owner", "sub": "22–30", "icon": "person", "tone": "good", "with": 2, "span": 8}]},
    "p15": {"type": "icons", "items": [
        {"label": "Dashboard only", "icon": "chartUp", "tone": "bad", "with": 0},
        {"label": "One sample", "icon": "count", "tone": "bad", "with": 1},
        {"label": "Closed after training", "icon": "clipboard", "tone": "bad", "with": 2}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "Which statement is a real fact (Genjitsu)?",
        "options": ["“Shift B is always careless.”",
                    "“The supplier caused it.”",
                    "“18 of 24 failures came from lot B.”"],
        "correct": 2,
        "explanation": "A fact has counts, a denominator and a scope you can check. The others are opinions, and "
                       "the supplier claim is still unproven.",
        "q_script": "Быстрая проверка. Какое утверждение — реальный факт? Подумайте пару секунд.",
        "a_script": "Последнее. В нём есть количество, знаменатель и охват, которые можно проверить. "
                    "Остальные два — просто мнения.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "The dashboard shows one shift with twice the defects. The manager wants to retrain that "
                    "shift. What first?",
        "options": ["Retrain them today: the data is clear",
                    "Go to the station, hold the failed units, and check the facts",
                    "Swap the two shifts' operators"],
        "correct": 1,
        "explanation": "A difference between shifts is a signal, not proof. Go and see: the real place, the real "
                       "thing and the real facts, before you decide on any fix.",
        "q_script": "Ещё один, и это ситуация. Дашборд показывает смену с вдвое большим браком. Руководитель "
                    "хочет её переобучить. Что нужно сделать сначала? Подумайте.",
        "a_script": "Пойти и посмотреть. Прийти на пост, взять брак в руки и проверить факты. Разница между "
                    "сменами — сигнал, не доказательство.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
