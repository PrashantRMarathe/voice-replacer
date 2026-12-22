"""burn_down_chart in Egyptian Arabic, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Egyptian Arabic neural female voice (ar-EG-SalmaNeural).

  bash tools/build_hindi.sh burn_down_chart_arz --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "bd_arz"
NAME = "burn_down_chart_arz"
LANG = "arz"
VOICE = "ar-EG-SalmaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Egyptian Arabic script for the voice. Longest first.
SPOKEN = {
    "Cycle Time Study": "سايكل تايم ستادي",
    "Burn Down Chart": "بيرن داون تشارت",
    "Kaizen": "كايزن",
    "RF": "آر إف",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "الشهر اللي فات, العربية مشيت وناقصها تمانين راوتر. محدش شاف ده جاي, لحد بعد ضهر الجمعة. "
    "حصلت معاكم قبل كده? في الدرس ده هتتعلموا الـ Burn Down Chart. هتشوفوا إزاي تتابعوا الشغل "
    "الباقي. هتلاحظوا التأخير في تاني يوم, مش خامس يوم, وتلحقوه في وقته. هنتابع سنيها, مشرفة "
    "إنتاج على خط راوترات واي فاي, وهي بتتأكد إن ده مايتكررش تاني."
)
OUTRO_SCRIPT = (
    "يبقى, تلات حاجات تفتكروها. ارسموا الخط المثالي الأول, وماتعيدوش رسمه علشان يبان أحسن. "
    "عدوا بس الشغل اللي خلص بجد وسليم. ولما الخط يطلع فوق المثالي, اتصرفوا في نفس اليوم, "
    "بمسؤول. ودي مهمتكم الأسبوع ده. اختاروا شغلانة ليها ميعاد, وارسموا رسم الحرق بتاعها قبل "
    "وردية بكرة. شغل عظيم إنكم خلصتوا الدرس ده. الجاي, هتتعلموا الـ Cycle Time Study."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What a Burn-Down Shows",
        "points": [("Work left vs time available", "الشغل الباقي قد إيه"),
                   ("Up: work remaining. Across: time", "المحور الرأسي"),
                   ("The line falls toward zero", "الخط لازم ينزل")],
        "example": "Sneha's chart: a whiteboard beside the line, visible to every shift.",
        "example_cue": "سنيها بترسم بتاعها",
        "script": "الفكرة كده. رسم الحرق بيوريكم الشغل الباقي قد إيه, قصاد الوقت اللي عندكم. المحور الرأسي "
                  "هو الشغل الباقي. المحور الأفقي هو الوقت. وفريقكم بيخلص شغل, الخط لازم ينزل ناحية الصفر. "
                  "بس كده. بسيط, بس قوي. سنيها بترسم بتاعها على سبورة جنب الخط, علشان كل وردية تشوفه. طب "
                  "ليه اللين بيحب رسم بسيط كده?",
    },
    {
        "key": "p02", "num": 2, "title": "Why Lean Uses It",
        "points": [("A target becomes a visible path", "بيحول الهدف لطريق"),
                   ("See a gap while it's small", "بتشوفوا الفجوة"),
                   ("Focus on the constraint", "تركزوا ناسكم")],
        "example": "Last month: only a due date. The gap showed up on Friday afternoon.",
        "example_cue": "الشهر اللي فات, سنيها",
        "script": "علشان بيحول الهدف لطريق تقدروا تشوفوه. ميعاد التسليم لوحده مابيقولكمش حاجة, لحد ما يفوت. "
                  "رسم الحرق بيوريكم كل يوم إنتوا ماشيين صح ولا لأ. بتشوفوا الفجوة وهي لسه صغيرة. وتقدروا "
                  "تركزوا ناسكم على القيد الوحيد اللي مانع القفل. الشهر اللي فات, سنيها كان معاها ميعاد "
                  "تسليم بس. لقت الفجوة يوم الجمعة. يومين زيادة كانوا يسووا إيه عندكم?",
    },
    {
        "key": "p03", "num": 3, "title": "What It's For",
        "points": [("Remaining work visible to everyone", "بيخلي الشغل الباقي باين"),
                   ("Actual progress vs required pace", "بيقارن التقدم الحقيقي"),
                   ("Catch delays early", "بيمسك التأخير بدري"),
                   ("Recovery backed by facts", "وبيسند خطوات التعويض")],
        "example": "The goal: every planned unit reaches zero by the due date.",
        "example_cue": "الهدف بسيط",
        "script": "طب رسم الحرق بيعملكم إيه بالظبط? بيخلي الشغل الباقي باين للفريق كله, مش للمخطط بس. "
                  "بيقارن التقدم الحقيقي بالسرعة اللي محتاجينها. بيمسك التأخير بدري, والتعويض لسه رخيص. "
                  "وبيسند خطوات التعويض بحقايق, مش إحساس. الهدف بسيط. كل وحدة مخططة توصل للصفر في ميعاد "
                  "التسليم. يلا نشوف إيه اللي على الرسم.",
    },
    {
        "key": "p04", "num": 4, "title": "The Five Elements",
        "points": [("Axes: work remaining, time", "المحور الرأسي"),
                   ("Ideal line: the pace you need", "الخط المثالي"),
                   ("Actual line: what really happened", "الخط الفعلي"),
                   ("Gap: actual minus ideal", "والفجوة هي")],
        "example": "Sneha tracks routers still waiting to finish, day by day.",
        "example_cue": "سنيها بتتابع الراوترات",
        "script": "رسم الحرق ليه خمس أجزاء. المحور الرأسي هو الشغل الباقي, بالوحدات أو العيوب أو الإجراءات "
                  "أو الساعات. المحور الأفقي هو الوقت, بالورديات أو الأيام أو الأسابيع. الخط المثالي هو "
                  "السرعة المطلوبة. الخط الفعلي هو اللي حصل بجد. والفجوة هي المسافة بينهم. سنيها بتتابع "
                  "الراوترات اللي لسه مستنية تخلص, يوم بيوم. إنتوا هتعدوا أنهي وحدة على خطكم?",
    },
    {
        "key": "p05", "num": 5, "title": "Sneha's Challenge",
        "points": [("1,000 routers in work in progress", "ألف راوتر"),
                   ("5 working days to the truck", "العربية هتمشي"),
                   ("Remaining = planned − completed", "الشغل الباقي يساوي")],
        "example": "Day 0: nothing completed, 1,000 routers remaining.",
        "example_cue": "في يوم صفر",
        "script": "ده تحدي سنيها الشهر ده. ألف راوتر واقفين في الشغل تحت التشغيل. لسه محتاجين اختبار نهائي "
                  "وتغليف, والوحدات السليمة بس هي اللي تتحسب. العربية هتمشي بعد خمس أيام شغل. الحسبة بتبدأ "
                  "بسيطة. الشغل الباقي يساوي الشغل المخطط كله, ناقص اللي خلصتوه لحد دلوقتي. في يوم صفر, "
                  "مفيش حاجة خلصت, يبقى الألف كلهم باقيين. تقدروا تخمنوا السرعة اللي محتاجاها كل يوم?",
    },
    {
        "key": "p06", "num": 6, "title": "The Ideal Burn Rate",
        "points": [("Rate = total work ÷ periods", "الشغل كله مقسوم"),
                   ("1,000 ÷ 5 = 200 a day", "ميتين في اليوم"),
                   ("Draw it first, never redraw it", "ارسموه قبل")],
        "example": "Ideal line: 1,000 → 800 → 600 → 400 → 200 → 0",
        "example_cue": "يبقى خطها المثالي",
        "script": "معدل الحرق المثالي هو الشغل كله مقسوم على الفترات اللي عندكم. عند سنيها, ده ألف راوتر "
                  "على خمس أيام. ميتين في اليوم. يبقى خطها المثالي بينزل للصفر في خمس خطوات متساوية. الخط "
                  "المستقيم ده هو خطتها. ارسموه قبل الشغل ما يبدأ, وماتعيدوش رسمه علشان يبان أحسن. لو "
                  "حركتوا الخطة, بتخبوا الفجوة. طب إيه اللي حصل بعد يومين?",
    },
    {
        "key": "p07", "num": 7, "title": "Day Two: Finding the Gap",
        "points": [("Completed: 320", "فريقها خلص"),
                   ("Remaining: 680. Ideal: 600", "يبقى ستمية وتمانين"),
                   ("Gap: 80 behind plan", "الفجوة تمانين"),
                   ("Three days to recover, quality intact", "عندها تلات أيام")],
        "example": "Spotted on Tuesday, not Friday.",
        "example_cue": "وهي عارفة يوم التلات",
        "script": "آخر تاني يوم, سنيها بتحدث الرسم. فريقها خلص تلتمية وعشرين راوتر. يبقى ستمية وتمانين "
                  "باقيين. بس خطها المثالي بيقول المفروض ستمية يفضلوا. الفجوة تمانين راوتر ورا الخطة. دي "
                  "كارثة? لأ, بس دي إشارة. عندها تلات أيام تعوضها, من غير ما تستسهل في الجودة. وهي عارفة "
                  "يوم التلات, مش الجمعة.",
    },
    {
        "key": "p08", "num": 8, "title": "Reading the Lines",
        "points": [("Above ideal: behind. Find the constraint", "الخط الفعلي فوق"),
                   ("Below ideal: ahead. Confirm quality", "لو تحته"),
                   ("Ahead with bad units isn't ahead", "إنكم تبقوا سابقين بوحدات بايظة")],
        "example": "Sneha's line sits above the ideal. What's stopping routers from finishing?",
        "example_cue": "خط سنيها كان فوق",
        "script": "طب إزاي تقروا الخطوط? لو الخط الفعلي فوق المثالي, يبقى الشغل الباقي أكتر من المخطط. "
                  "دوروا على القيد, وحددوا خطوة تعويض. لو تحته, يبقى إنتوا سابقين. حلو, بس اتأكدوا من "
                  "الجودة, وحافظوا على السرعة. إنكم تبقوا سابقين بوحدات بايظة ده مش سبق خالص. خط سنيها كان "
                  "فوق. فسؤالها كان بسيط. إيه اللي مانع الراوترات تخلص? إنتوا هتشيكوا على إيه الأول?",
    },
    {
        "key": "p09", "num": 9, "title": "Flat Lines & Reaching Zero",
        "points": [("Flat line: nothing closed", "الخط المسطح معناه"),
                   ("Check stoppage, owner, data", "فشيكوا على التوقف"),
                   ("At zero: verify, then close", "ولما الخط يوصل للصفر")],
        "example": "Wednesday: Sneha's line went flat for a whole shift.",
        "example_cue": "يوم الأربع",
        "script": "فيه نمطين كمان مهمين. الخط المسطح معناه إن مفيش حاجة اتقفلت. يا الشغل وقف, يا محدش حدث "
                  "الرسم. وساعات الاتنين. فشيكوا على التوقف, وعلى المسؤول, وعلى البيانات. ولما الخط يوصل "
                  "للصفر? ماتحتفلوش وبس. اتأكدوا إن كل وحدة مطابقة لشروط القبول, وبعدين اقفلوها رسمي. يوم "
                  "الأربع, خط سنيها فضل مسطح وردية كاملة. تقدروا تخمنوا ليه?",
    },
    {
        "key": "p10", "num": 10, "title": "The Daily Review",
        "points": [("Update and compare", "حدثوا, بتسجيل"),
                   ("Explain the main cause", "اشرحوا السبب الرئيسي"),
                   ("Act: an owner and a due time", "اتصرفوا, بمسؤول"),
                   ("Confirm at the next update", "وبعدين اتأكدوا")],
        "example": "Sneha runs the review in 10 minutes, at the start of every shift.",
        "example_cue": "سنيها بتعمل ده",
        "script": "قبل ما نعرف, دي العادة اللي بتمسكها. الرسم بيفيد بس لو راجعتوه بنفس الطريقة كل يوم. "
                  "حدثوا, بتسجيل اللي خلص وحساب الباقي من جديد. قارنوا الفعلي بالمثالي. اشرحوا السبب "
                  "الرئيسي لأي فجوة وحشة. اتصرفوا, بمسؤول وميعاد. وبعدين اتأكدوا, في التحديث الجاي, إن الخط "
                  "بيرجع. سنيها بتعمل ده في عشر دقايق, أول كل وردية. تقدروا?",
    },
    {
        "key": "p11", "num": 11, "title": "Sneha's Recovery",
        "points": [("Constraint: one RF tester down", "محطة اختبار RF واحدة"),
                   ("Second tester, priority staffing", "فني شغل جهاز"),
                   ("One named owner updates the chart", "وحددت مسؤول واحد")],
        "example": "Friday: zero routers remaining, a few hours before the truck.",
        "example_cue": "يوم الجمعة",
        "script": "يبقى ده معنى الخط المسطح يوم الأربع. محطة اختبار RF واحدة كانت واقفة للمعايرة. الراوترات "
                  "اتكومت قدامها. ومحدش حدث الرسم, لأن محدش اتحدد يعمل كده. سنيها حلت الاتنين. فني شغل جهاز "
                  "اختبار تاني, والاختبار خد أولوية في العمالة. وحددت مسؤول واحد يحدث الرسم في وقت ثابت. "
                  "يوم الجمعة, الخط لمس الصفر, قبل العربية بكام ساعة. تستخدموا ده فين تاني?",
    },
    {
        "key": "p12", "num": 12, "title": "Where to Use It",
        "points": [("A clear start, a clear finish, a deadline", "لما يكون الشغل ليه"),
                   ("Production: work in progress, recovery", "خلصوا الشغل تحت التشغيل"),
                   ("Quality: critical defects to zero", "اقفلوا كل عيب خطير"),
                   ("Maintenance and kaizen actions", "خلصوا إجراءات الصيانة المفتوحة")],
        "example": "Sneha's quality team now burns down open defects to zero before shipment.",
        "example_cue": "فريق الجودة عند سنيها",
        "script": "رسم الحرق مش للإنتاج بس. استخدموه لما يكون الشغل ليه كمية بداية واضحة, ونهاية واضحة, "
                  "وميعاد. خلصوا الشغل تحت التشغيل قبل تغيير الموديل. عوضوا النقص قبل ميعاد الشحن. اقفلوا "
                  "كل عيب خطير قبل التسليم. خلصوا إجراءات الصيانة المفتوحة, أو مهام الـ Kaizen, قبل "
                  "المراجعة. فريق الجودة عند سنيها بيعمل رسم حرق للعيوب المفتوحة كمان. إيه اللي ليه ميعاد "
                  "عندكم الأسبوع ده?",
    },
    {
        "key": "p13", "num": 13, "title": "Honest Data",
        "points": [("One unit, a frozen starting quantity", "استخدموا وحدة قياس واحدة"),
                   ("Define “complete” before you start", "حددوا بالظبط إمتى"),
                   ("Count only good output", "وعدوا بس الإنتاج")],
        "example": "Routers waiting for retest: not counted as complete.",
        "example_cue": "يوم الخميس",
        "script": "الرسم أمين بقد ما بياناته أمينة. استخدموا وحدة قياس واحدة من الأول للآخر. ثبتوا كمية "
                  "البداية, إلا لو اتوافق على تغيير في النطاق. حددوا بالظبط إمتى الحاجة تتحسب خلصت. وعدوا "
                  "بس الإنتاج المطابق للجودة. يوم الخميس, فريق سنيها كان عايز يعد الراوترات المستنية إعادة "
                  "اختبار. قالت لأ. نص الشغل مش شغل خالص, والوحدة الفاشلة كمان مش خالصة. إنتوا كنتوا "
                  "هتعدوهم?",
    },
    {
        "key": "p14", "num": 14, "title": "Common Mistakes",
        "points": [("Changing the starting quantity", "تغيير كمية البداية"),
                   ("Late or irregular updates", "التحديث المتأخر"),
                   ("Counting partial or rejected units", "عد الشغل الناقص"),
                   ("A chart with no actions", "والرسم من غير إجراءات")],
        "example": "Sneha logs approved scope changes in a separate box beside her chart.",
        "example_cue": "سنيها بتسجل تغييرات",
        "script": "خلوا بالكم من شوية غلطات مشهورة. تغيير كمية البداية بيخبي الفجوة الأصلية. التحديث "
                  "المتأخر معناه إنكم تتحركوا بعد ما التأخير كبر. عد الشغل الناقص, أو الوحدات المرفوضة, "
                  "بيخلي التقدم يبان أحسن من الحقيقة. والرسم من غير إجراءات مجرد تقرير. سنيها بتسجل تغييرات "
                  "النطاق الموافق عليها في مربع لوحده جنب الرسم. والفجوة الأصلية تفضل باينة. أنهي غلطة "
                  "شفتوها قبل كده?",
    },
    {
        "key": "p15", "num": 15, "title": "Strengths, Limits & Checklist",
        "points": [("Simple, fast, an early warning", "رسم الحرق بسيط"),
                   ("Won't find the root cause by itself", "مش هيشرح"),
                   ("Define, confirm, calculate, name an owner", "ودي قايمتكم"),
                   ("Update, act, close only at zero", "وبعدين حدثوا")],
        "example": "Sneha pins this checklist beside every new chart.",
        "example_cue": "سنيها بتعلق",
        "script": "طب الخلاصة إيه? رسم الحرق بسيط, وسريع في القراية, وبينبهكم قبل ميعاد التسليم. بس مش "
                  "هيشرح السبب الجذري لوحده. وبيعتمد على تحديثات أمينة وفي وقتها. ودي قايمتكم. حددوا الشغل, "
                  "ومعنى إنه خلص. أكدوا كمية البداية والميعاد. احسبوا المعدل المثالي, وحددوا مسؤول. وبعدين "
                  "حدثوا, واتصرفوا, وماتقفلوش غير عند الصفر. سنيها بتعلق القايمة دي جنب كل رسم جديد.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Work left", "icon": "stack", "with": 0},
        {"label": "Time available", "icon": "clock", "with": 1},
        {"label": "Falls to zero", "icon": "chartDown", "tone": "good", "with": 2}]},
    "p02": {"type": "versus", "items": [
        {"label": "Only a due date", "sub": "Gap found on Friday", "icon": "calendar", "tone": "bad", "with": "example"},
        {"label": "A burn-down", "sub": "Gap seen while it's small", "icon": "chartDown", "tone": "good", "with": 1}]},
    "p03": {"type": "icons", "items": [
        {"label": "Visible to all", "icon": "search", "with": 0},
        {"label": "Actual vs pace", "icon": "scale", "with": 1},
        {"label": "Early warning", "icon": "warning", "with": 2},
        {"label": "Facts, not feelings", "icon": "clipboard", "with": 3}]},
    "p04": {"type": "icons", "items": [
        {"label": "Work remaining", "sub": "Vertical axis", "icon": "stack", "with": 0},
        {"label": "Time", "sub": "Horizontal axis", "icon": "calendar", "with": 0},
        {"label": "Ideal line", "icon": "chartDown", "with": 1},
        {"label": "Actual line", "icon": "pin", "with": 2},
        {"label": "Gap", "icon": "scale", "tone": "bad", "with": 3}]},
    "p05": {"type": "stat", "value": 1000, "icon": "box", "label": "routers in work in progress",
            "unit": "5 working days to the truck", "with": 0},
    "p06": {"type": "bars", "label": "", "note": "Ideal line: 200 fewer routers each day", "with": "example", "items": [
        {"label": "Day 0", "value": 1000, "with": "example"},
        {"label": "Day 1", "value": 800, "with": "example"},
        {"label": "Day 2", "value": 600, "with": "example"},
        {"label": "Day 3", "value": 400, "with": "example"},
        {"label": "Day 4", "value": 200, "with": "example"},
        {"label": "Day 5", "value": 0, "tone": "good", "with": "example"}]},
    "p07": {"type": "bars", "label": "", "note": "Routers remaining, end of day 2: 80 behind plan", "items": [
        {"label": "Ideal", "value": 600, "tone": "good", "with": 1},
        {"label": "Actual", "value": 680, "tone": "bad", "with": 1}]},
    "p08": {"type": "versus", "items": [
        {"label": "Above ideal", "sub": "Behind: find the constraint", "icon": "chartUp", "tone": "bad", "with": 0},
        {"label": "Below ideal", "sub": "Ahead: confirm quality", "icon": "chartDown", "tone": "good", "with": 1}]},
    "p09": {"type": "flow", "items": [
        {"label": "Flat line", "sub": "Nothing closed", "icon": "warning", "tone": "bad", "with": 0},
        {"label": "Stoppage? Owner? Data?", "icon": "search", "with": 1},
        {"label": "At zero: verify, close", "icon": "check", "tone": "good", "with": 2}]},
    "p10": {"type": "steps", "items": [
        {"label": "Update", "with": 0}, {"label": "Compare", "with": 0},
        {"label": "Explain", "with": 1}, {"label": "Act", "with": 2},
        {"label": "Confirm", "with": 3}]},
    "p11": {"type": "flow", "items": [
        {"label": "RF tester down", "icon": "test", "tone": "bad", "with": 0},
        {"label": "Second tester online", "icon": "wrench", "with": 1},
        {"label": "One chart owner", "icon": "person", "with": 2}],
        "then": {"type": "stat", "value": 0, "icon": "check", "label": "routers remaining on Friday",
                 "unit": "a few hours before the truck", "with": "example"}},
    "p12": {"type": "icons", "items": [
        {"label": "Work in progress", "icon": "box", "with": 1},
        {"label": "Shortfall recovery", "icon": "chartUp", "with": 1},
        {"label": "Critical defects", "icon": "warning", "with": 2},
        {"label": "Maintenance, kaizen", "icon": "wrench", "with": 3}]},
    "p13": {"type": "icons", "items": [
        {"label": "One unit, frozen start", "icon": "lock", "with": 0},
        {"label": "“Complete” defined", "icon": "clipboard", "with": 1},
        {"label": "Good output only", "icon": "check", "tone": "good", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Waiting for retest", "sub": "Not complete", "icon": "cross", "tone": "bad", "with": "example"},
            {"label": "Passed and packed", "sub": "Counts", "icon": "check", "tone": "good", "with": "example"}]}},
    "p14": {"type": "icons", "items": [
        {"label": "Moved start quantity", "icon": "stack", "tone": "bad", "with": 0},
        {"label": "Late updates", "icon": "clock", "tone": "bad", "with": 1},
        {"label": "Partial or rejected", "icon": "trash", "tone": "bad", "with": 2},
        {"label": "No actions", "icon": "cross", "tone": "bad", "with": 3}]},
    "p15": {"type": "doc", "items": [
        {"label": "Define the work and “complete”", "icon": "clipboard", "with": 2},
        {"label": "Confirm start quantity and date", "icon": "calendar", "with": 2},
        {"label": "Ideal rate, one owner", "icon": "person", "with": 2},
        {"label": "Update, act, close only at zero", "icon": "check", "with": 3}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "800 units must be cleared in 4 days. After day 2, 340 are done. Where is the team?",
        "options": ["60 units ahead of plan", "60 units behind plan", "Exactly on plan"],
        "correct": 1,
        "explanation": "Ideal remaining at day 2 = 800 − 2 × 200 = 400. Actual remaining = 800 − 340 = 460. 460 "
                       "− 400 = 60 behind plan.",
        "q_script": "سؤال سريع. تمنمية وحدة لازم تخلص في أربع أيام. بعد تاني يوم, تلتمية وأربعين خلصوا. "
                    "الفريق فين? خدوا كام ثانية.",
        "a_script": "هما ورا بستين وحدة. المفروض يفضل أربعمية, بس لسه فاضل أربعمية وستين. الخط الفعلي فوق "
                    "المثالي.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "A defect burn-down has been flat for two days. What should the team check first?",
        "options": ["Nothing: a flat line means things are stable",
                    "Whether work stopped, who owns it, and whether the data was updated",
                    "Redraw the ideal line to match reality"],
        "correct": 1,
        "explanation": "A flat line means nothing closed. Check for a stoppage, the owner and the data. "
                       "Redrawing the ideal line only hides the gap.",
        "q_script": "سؤال كمان, والمرة دي موقف. رسم حرق للعيوب فضل مسطح يومين. الفريق يشيك على إيه الأول? "
                    "فكروا شوية.",
        "a_script": "شيكوا هل الشغل وقف, ومين المسؤول, وهل حد حدث البيانات. إعادة رسم الخط المثالي هتخبي "
                    "الفجوة بس.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
