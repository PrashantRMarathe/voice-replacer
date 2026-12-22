"""gemba in Egyptian Arabic, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Egyptian Arabic neural female voice (ar-EG-SalmaNeural).

  bash tools/build_hindi.sh gemba_arz --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "gb_arz"
NAME = "gemba_arz"
LANG = "arz"
VOICE = "ar-EG-SalmaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Egyptian Arabic script for the voice. Longest first.
SPOKEN = {
    "Genbutsu": "غينبوتسو",
    "Genjitsu": "غينجيتسو",
    "Hancho": "هانتشو",
    "Gemba": "غيمبا",
    "PPE": "بي بي إي",
    "ESD": "إي إس دي",
    "3G": "ثري جي",
    "G": "جي",
    "A": "إيه",
    "B": "بي",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "الداشبورد قال إن وردية B مهملة. سماعات فشلت في اختبار الصوت ضعف وردية A. الخطة بسيطة. "
    "ندرب وردية B تاني. محدش بص على سماعة واحدة بايظة. حصلت معاكم? في الدرس ده هتتعلموا "
    "Gemba, والـ 3G اللي وراها. هتشوفوا إزاي تروحوا المكان الحقيقي, وتفحصوا الحاجة الحقيقية, "
    "وتتأكدوا من الحقايق. هنتابع مانوج, مشرف إنتاج على خط سماعات لاسلكية."
)
OUTRO_SCRIPT = (
    "يبقى, تلات حاجات تفتكروها. روحوا المكان الحقيقي, واتفرجوا على دورات حقيقية قبل ما "
    "تقرروا. امسكوا الحاجة الحقيقية, وقارنوها بواحدة سليمة. واتأكدوا من الحقايق, بأعداد "
    "وأوقات ومقام. ده المطلوب منكم الأسبوع ده. خدوا مشكلة متكررة, واعملوا زيارة 3G نص ساعة. "
    "شغل عظيم إنكم خلصتوا الدرس ده. الجاي, هتتعلموا Hancho, القيادة في أرض المصنع."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "Go and See",
        "points": [("Gemba: the real place", "Gemba يعني"),
                   ("Genbutsu: the real thing", "Genbutsu يعني"),
                   ("Genjitsu: the real facts", "Genjitsu يعني")],
        "example": "Manoj's rule: no decision on shift B until he'd held a failed earbud.",
        "example_cue": "مانوج حط قاعدة واحدة",
        "script": "اللين عنده عادة بسيطة. روح وشوف قبل ما تقرر. وهي تلات كلمات يابانية, اسمها الـ 3G. Gemba "
                  "يعني المكان الحقيقي, فين الشغل بيحصل. Genbutsu يعني الحاجة الحقيقية, زي القطعة البايظة. "
                  "Genjitsu يعني الحقايق. مانوج حط قاعدة واحدة. مفيش قرار عن وردية B, قبل ما يمسك سماعة "
                  "بايظة في إيده. ليه ده مهم?",
    },
    {
        "key": "p02", "num": 2, "title": "Why Reports Aren't Enough",
        "points": [("Dashboards show symptoms", "الداشبورد بيوري"),
                   ("Reports hide the context", "التقارير بتخبي"),
                   ("Facts stop the blame", "والحقايق بتوقف")],
        "example": "The dashboard showed shift B's failures. It didn't show why.",
        "example_cue": "داشبورد مانوج",
        "script": "علشان التقارير بتحكي جزء من الحكاية بس. الداشبورد بيوري الأعراض, مش الأسباب. التقارير "
                  "بتخبي الترتيب والتحايل والظروف. القطعة أو التثبيتة أو المحطة بتوري دليل مفيش شيت يوريه. "
                  "والحقايق بتوقف اللوم, والفلوس اللي بتضيع على حل غلط. داشبورد مانوج ورى إن وردية B بتفشل "
                  "أكتر. ماقدرش يقول ليه. طب نبدأ منين?",
    },
    {
        "key": "p03", "num": 3, "title": "3G in One View",
        "points": [("Where did it happen?", "Gemba بتسأل"),
                   ("What exactly was affected?", "Genbutsu بتسأل"),
                   ("What actually occurred?", "Genjitsu بتسأل")],
        "example": "Line 2 · audio test · left earbud · 22 of 1,100 on shift B",
        "example_cue": "عند مانوج",
        "script": "اعتبروا كل G سؤال. Gemba بتسأل, حصل فين? الخط, المحطة, الخطوة. Genbutsu بتسأل, إيه اللي "
                  "اتأثر? الوحدة, القطعة, العدة. Genjitsu بتسأل, حصل إيه فعلًا? أوقات وأعداد وقياسات. عند "
                  "مانوج, الخط التاني, اختبار الصوت, السماعة الشمال. اتنين وعشرين فشل من ألف ومية, في وردية "
                  "B. يلا نروح المكان.",
    },
    {
        "key": "p04", "num": 4, "title": "Gemba: The Real Place",
        "points": [("Have a clear question", "ابدأوا بسؤال واضح"),
                   ("Tell the area owner, wear the PPE", "بلغوا صاحب المكان"),
                   ("Watch several full cycles", "اتفرجوا على كذا"),
                   ("Compare with the standard", "قارنوا اللي بتشوفوه")],
        "example": "Manoj's question: what's different at audio test on shift B?",
        "example_cue": "سؤال مانوج",
        "script": "ابدأوا بسؤال واضح وعملية محددة. بلغوا صاحب المكان إنكم جايين, واتبعوا قواعد PPE و ESD. "
                  "اتفرجوا على كذا دورة كاملة من غير تدخل. قارنوا اللي بتشوفوه بالشغل القياسي المعتمد. "
                  "وبعدين اسألوا أسئلة محايدة, واكتبوا أي فجوة بوقتها ومكانها. سؤال مانوج كان قصير. إيه "
                  "المختلف في اختبار الصوت في وردية B? تتصرفوا إزاي هناك?",
    },
    {
        "key": "p05", "num": 5, "title": "Gemba Manners",
        "points": [("مش تفتيش مفاجئ", "تفتيش مفاجئ"),
                   ("Listen before suggesting", "اسمعوا قبل"),
                   ("Never judge from one cycle", "وماتحكموش")],
        "example": "Manoj stayed through a full shift B hour, and asked: “What makes this job hard?”",
        "example_cue": "مانوج فضل ساعة كاملة في وردية B",
        "script": "زيارة الـ Gemba مش تفتيش مفاجئ, ولا تدوير على حد تلوموه. اسمعوا قبل ما تقترحوا. "
                  "ماتقاطعوش شغل حساس. وماتحكموش من دورة واحدة, لأنها ممكن تضللكم. مانوج فضل ساعة كاملة في "
                  "وردية B. سأل سؤال واحد. إيه اللي مصعب الشغل ده عليكم? الإجابات فاجئته. بس تمسكوا إيه في "
                  "إيدكم?",
    },
    {
        "key": "p06", "num": 6, "title": "Genbutsu: The Real Thing",
        "points": [("The failed unit, the part, the tool", "يعني الوحدة البايظة"),
                   ("Record model, lot, time, station", "سجلوا الموديل"),
                   ("Compare bad with good", "قارنوا وحدة بايظة")],
        "example": "Failed left earbuds: dull, grainy solder on the speaker wire. Good ones: bright and "
                   "smooth.",
        "example_cue": "مانوج قارن",
        "script": "امسكوا الحاجة الحقيقية. يعني الوحدة البايظة, المكون, التثبيتة أو العدة. سجلوا الموديل "
                  "واللوط والوقت والمحطة قبل ما تلمسوها. افحصوها من غير ما تغيروا الدليل. قارنوا وحدة بايظة "
                  "بوحدة سليمة, جنب بعض, تحت نفس النور. مانوج قارن سماعات شمال بايظة بسليمة. لحامات البايظة "
                  "كانت باهتة ومحببة. إيه السبب?",
    },
    {
        "key": "p07", "num": 7, "title": "Safety Comes First",
        "points": [("Never bypass an interlock", "عمركم ما تتخطوا"),
                   ("Lockout before opening equipment", "اقفلوا الطاقة"),
                   ("ESD handling for electronics", "اتعاملوا مع الإلكترونيات")],
        "example": "Manoj asked the technician to cool and lock out the iron before checking it.",
        "example_cue": "مانوج طلب",
        "script": "قاعدة واحدة أهم من الفضول. عمركم ما تتخطوا حماية, أو تفتحوا جهاز شغال, علشان تشوفوا بس. "
                  "اقفلوا الطاقة الأول, وخلوا حد مؤهل يعملها. اتعاملوا مع الإلكترونيات بحماية ESD, وإلا "
                  "هتعملوا عيوب جديدة وإنتوا بتحققوا. مانوج طلب من الفني يبرد محطة اللحام ويقفلها قبل "
                  "الفحص. الدليل الآمن دليل كويس. طب والحقايق?",
    },
    {
        "key": "p08", "num": 8, "title": "Genjitsu: The Real Facts",
        "points": [("Facts, not opinions", "بدلوا الآراء"),
                   ("أعداد ليها مقام", "استخدموا أعداد"),
                   ("A signal isn't proof", "إشارة للتحقيق")],
        "example": "Shift B: 22 of 1,100 (2.0%). Shift A: 9 of 1,050 (0.9%).",
        "example_cue": "وردية B فيها",
        "script": "بدلوا الآراء بحقايق. الاختبار بطيء ده رأي. وسيط وقت الاختبار زاد من ستة وأربعين لواحد "
                  "وستين ثانية, دي حقيقة. استخدموا أعداد ليها مقام, وأوقات تثقوا فيها. وردية B فيها اتنين "
                  "وعشرين فشل من ألف ومية. وردية A فيها تسعة من حوالي ألف. الفرق ده إشارة للتحقيق. بس هل هو "
                  "دليل إن وردية B السبب?",
    },
    {
        "key": "p09", "num": 9, "title": "One Connected Investigation",
        "points": [("Define and contain first", "حددوا المشكلة"),
                   ("Place, thing, facts, together", "روحوا المكان"),
                   ("Test causes before fixing", "وبعدين اختبروا")],
        "example": "Manoj held suspect earbuds from shift B before anything else.",
        "example_cue": "مانوج حجز",
        "script": "لأ. استخدموا الـ 3G كتحقيق واحد متصل, مش تلات خانات تعلموا عليها. حددوا المشكلة "
                  "بالأرقام, واحموا العميل الأول. وبعدين روحوا المكان, افحصوا الحاجة, واجمعوا الحقايق مع "
                  "بعض. وبعدين اختبروا الأسباب قبل أي تغيير دايم. مانوج حجز كل السماعات المشكوك فيها من "
                  "وردية B الأول. ورجع للمحطة. المكان وراله إيه?",
    },
    {
        "key": "p10", "num": 10, "title": "What the Place Showed",
        "points": [("Same people, same method", "بنفس طريقة"),
                   ("A different soldering tip", "سن اللحام"),
                   ("Changed on Monday night", "اتغير ليلة الاتنين")],
        "example": "Shift B's iron had a smaller tip from the spares crib. Not the standard one.",
        "example_cue": "جه من مخزن",
        "script": "في الأول مفيش حاجة باينة غلط. وردية B ماشية بنفس طريقة وردية A, خطوة خطوة. بعدين مانوج "
                  "بص كويس على سن اللحام. كان أصغر من اللي في محطة وردية A. اتغير ليلة الاتنين. جه من مخزن "
                  "قطع الغيار, ومكانش السن القياسي. سن أصغر ممكن يعمل لحام أضعف? هتعرفوا إزاي?",
    },
    {
        "key": "p11", "num": 11, "title": "What the Facts Showed",
        "points": [("Failures by station and time", "مانوج رسم"),
                   ("Started right after the tip change", "بدأت في الوردية"),
                   ("A controlled trial confirmed it", "بعدين تجربة مضبوطة")],
        "example": "Trial: standard tip 1 failure in 300. Smaller tip: 7 in 300.",
        "example_cue": "بالسن القياسي",
        "script": "مانوج رسم كل فشل حسب المحطة والوقت واللوط. بدأت في الوردية اللي بعد تغيير السن, وفي "
                  "المحطة دي بس. بعدين تجربة مضبوطة, بموافقة الهندسة, اختبرت السنين. بالسن القياسي, سماعة "
                  "واحدة فشلت من تلتمية. بالسن الأصغر, سبعة فشلوا. السن الأصغر ماكانش بيدي حرارة كفاية "
                  "للحام. يعني وردية B كانت مهملة?",
    },
    {
        "key": "p12", "num": 12, "title": "3G Feeds Root Cause",
        "points": [("Every why backed by evidence", "كل ليه"),
                   ("Never end at “operator error”", "عمركم ما تقفوا"),
                   ("Ask what made the error possible", "اسألوا إيه ظرف العملية")],
        "example": "Root cause: the spares crib stocked the wrong tip, and the standard didn't name it.",
        "example_cue": "آخر ليه عند مانوج",
        "script": "لأ. الـ 3G بتدي أدوات السبب الجذري دليل حقيقي. مع الخمس ليه, كل ليه لازم يسنده حاجة "
                  "شفتوها أو قستوها. عمركم ما تقفوا عند غلطة العامل أو تدريب أكتر. اسألوا إيه ظرف العملية "
                  "اللي سمح بالغلطة. آخر ليه عند مانوج كان واضح. المخزن كان فيه السن الغلط, والمعيار ماسماش "
                  "نوع السن. طب غير إيه?",
    },
    {
        "key": "p13", "num": 13, "title": "Fix and Verify",
        "points": [("Correct tip, named on the standard", "بيسمي نوع السن"),
                   ("Tip check at every shift start", "فحص السن"),
                   ("Verified over five shifts", "اتأكد من النتيجة")],
        "example": "Shift B: 20 per 1,000 down to 8 per 1,000, level with shift A.",
        "example_cue": "فشل وردية B نزل",
        "script": "الحل كان بسيط. المعيار بقى بيسمي نوع السن, والمخزن بقى فيه الصح بس. فحص السن دخل روتين "
                  "أول الوردية. وبعدين اتأكد من النتيجة على خمس ورديات كاملة, مش ساعة حلوة. فشل وردية B نزل "
                  "من عشرين في الألف لتمانية, زي وردية A. ووردية B ماحتاجتش تدريب. تخلوها عادة يومية إزاي?",
    },
    {
        "key": "p14", "num": 14, "title": "The 30-Minute Gemba Walk",
        "points": [("Purpose and safety first", "راجعوا الأمان"),
                   ("Observe, then check the thing and data", "راقبوا العملية"),
                   ("Agree containment and an owner", "اتفقوا على الاحتواء")],
        "example": "Manoj's question at every stop: “What's the standard, and what's actually happening?”",
        "example_cue": "سؤال مانوج المفضل",
        "script": "خلوها شغل قياسي. في جولة نص ساعة, راجعوا الأمان والفجوة وهدفكم الأول. بعدين راقبوا "
                  "العملية في مكان الشغل عشر دقايق. افحصوا الحاجة المتأثرة, وشوفوا البيانات المهمة. اسألوا "
                  "الفريق عن الأسباب, اتفقوا على الاحتواء, وسموا مسؤول بميعاد. سؤال مانوج المفضل بسيط. إيه "
                  "المعيار, وإيه اللي بيحصل فعلًا? إنتوا هتسألوا إيه?",
    },
    {
        "key": "p15", "num": 15, "title": "Mistakes to Avoid",
        "points": [("Managing from the dashboard", "الإدارة من الداشبورد"),
                   ("Treating one sample as the truth", "اعتبار عينة واحدة"),
                   ("Closing after training", "قفل المشكلة")],
        "example": "Manoj now spends his first 30 minutes of every shift at the gemba.",
        "example_cue": "مانوج دلوقتي",
        "script": "خلوا بالكم من أخطاء شائعة. الإدارة من الداشبورد بس. الاعتماد على المقابلات من غير مسك "
                  "القطعة. اعتبار عينة واحدة هي الحقيقة. تغيير الإعدادات وقت التحقيق وضياع الدليل. قفل "
                  "المشكلة بعد التدريب من غير ما تتأكدوا إنها وقفت. مانوج دلوقتي بيقضي أول نص ساعة من كل "
                  "وردية في الـ Gemba. تقدروا تعملوا كده?",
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
        "q_script": "سؤال سريع. أنهي جملة فيهم حقيقة فعلًا? خدوا كام ثانية.",
        "a_script": "الأخيرة. فيها عدد ومقام ونطاق تقدروا تتأكدوا منه. التانيين مجرد آراء.",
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
        "q_script": "كمان سؤال, وده موقف. الداشبورد بيوري وردية فيها ضعف العيوب. المدير عايز يدرب الوردية دي "
                    "تاني. إيه اللي لازم يحصل الأول? فكروا.",
        "a_script": "روحوا وشوفوا. زوروا المحطة, امسكوا الوحدات البايظة, واتأكدوا من الحقايق. الفرق بين "
                    "الورديات إشارة, مش دليل.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
