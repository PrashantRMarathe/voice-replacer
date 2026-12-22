"""hancho in Egyptian Arabic, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Egyptian Arabic neural female voice (ar-EG-SalmaNeural).

  bash tools/build_hindi.sh hancho_arz --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "hc_arz"
NAME = "hancho_arz"
LANG = "arz"
VOICE = "ar-EG-SalmaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Egyptian Arabic script for the voice. Longest first.
SPOKEN = {
    "Ishikawa": "إيشيكاوا",
    "Hancho": "هانتشو",
    "Gemba": "غيمبا",
    "TAKT": "تاكت",
    "SOP": "إس أو بي",
    "LED": "إل إي دي",
    "TV": "تي في",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "الشهر اللي فات, الخط طلع ناقص عشرين TV في الساعة, وردية كاملة. محدش أخد باله لحد تقرير "
    "تاني يوم الصبح. ساعتها الخسارة كانت خلاص حصلت. حصلت معاكم قبل كده? في الدرس ده هتتعلموا "
    "الـ Hancho, القيادة على أرض المصنع. هتشوفوا قائد الفريق بيلقط الفجوة في أول ساعة, "
    "ويصلحها قبل الوردية ما تخلص. هنتابع سونيتا, Hancho جديدة على خط LED TV."
)
OUTRO_SCRIPT = (
    "يبقى, تلات حاجات تفتكروها. قودوا من الـ Gemba, وقارنوا المعيار باللي بيحصل فعلاً. خلوا "
    "كل فجوة باينة كل ساعة, واتحركوا في نفس الوردية. وابنوا ناسكم, علشان الخط مايعتمدش عليكم. "
    "ده المطلوب منكم الأسبوع ده. اكتبوا شغل القائد القياسي بتاعكم لوردية واحدة. شغل عظيم إنكم "
    "خلصتوا الدرس ده. الجاي, هتتعلموا رسم الـ Ishikawa."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What a Hancho Is",
        "points": [("Japanese for team leader", "يعني بالياباني"),
                   ("A leadership system, not a tool", "دي مش أداة"),
                   ("Leads where the value is made", "بيقود مكان ما القيمة")],
        "example": "Sunita: twelve operators, one LED TV line, every shift's results.",
        "example_cue": "سونيتا بتقود اتناشر عامل على خط LED",
        "script": "كلمة Hancho يعني بالياباني قائد الفريق, أو قائد الخط الأول. دي مش أداة بتملوها. دي نظام "
                  "قيادة, حوالين شخص واحد بيقود مكان ما القيمة بتتعمل. قريب من العمال, ومن العملية, ومن "
                  "المشاكل. سونيتا بتقود اتناشر عامل على خط LED TV. هي مسؤولة عن نتايج كل وردية. طب الـ "
                  "Hancho بيفكر إزاي?",
    },
    {
        "key": "p02", "num": 2, "title": "The Hancho Mindset",
        "points": [("What's the standard? What's actual?", "إيه المعيار"),
                   ("Where's the gap, and why?", "فين الفجوة"),
                   ("Act now, then stop it repeating", "نعمل إيه دلوقتي")],
        "example": "Sunita keeps these questions on a card in her pocket.",
        "example_cue": "سونيتا شايلة",
        "script": "الـ Hancho بيسأل نفس الأسئلة كل مرة. إيه المعيار? إيه اللي بيحصل فعلاً? فين الفجوة, وإيه "
                  "سببها? نعمل إيه دلوقتي, وإيه اللي لازم يتغير علشان ماتتكررش? لاحظوا مفيش لوم في أي سؤال. "
                  "معيار, وفعلي, وفجوة, وإجراء. سونيتا شايلة الأسئلة دي على كارت صغير في جيبها. طب الخط "
                  "محتاج الدور ده ليه?",
    },
    {
        "key": "p03", "num": 3, "title": "Why Lines Need a Hancho",
        "points": [("Small gaps grow when leaders are far away", "لما القادة يبعدوا"),
                   ("Faster response, clear ownership", "الـ Hancho يعني"),
                   ("Daily kaizen, not just projects", "والتحسين بيحصل")],
        "example": "Last month: a 20-TV-an-hour gap, found the next morning.",
        "example_cue": "فاكرين فجوة",
        "script": "لما القادة يبعدوا عن العملية, الفجوات الصغيرة بتكبر. تثبيتة سايبة تبقى توقف. شوية عيوب "
                  "تبقى شكوى عميل. الـ Hancho يعني رد أسرع, ومسؤولية واضحة في كل وردية. المعايير بتتطبق, "
                  "علشان فيه حد بيراجع. والتحسين بيحصل كل يوم, مش في مشاريع خاصة بس. فاكرين فجوة الشهر اللي "
                  "فات, اللي اتلقت تاني يوم الصبح? طب الـ Hancho مسؤول عن إيه بالظبط?",
    },
    {
        "key": "p04", "num": 4, "title": "What a Hancho Owns",
        "points": [("Safety and quality", "السلامة الأول"),
                   ("Delivery and cost", "التسليم يعني"),
                   ("People and the process", "والناس")],
        "example": "Sunita's rule: solve it, call support, or escalate. Know which.",
        "example_cue": "سونيتا اتعلمت",
        "script": "الـ Hancho مسؤول عن ست حاجات. السلامة الأول, بعدين الجودة, بحماية المعيار وحصر العيوب. "
                  "التسليم يعني متابعة الخطة قصاد الفعلي كل ساعة. التكلفة يعني تقليل الخردة وإعادة الشغل "
                  "والتوقف. والناس, والعملية, بالتدريب والشغل القياسي وجاهزية الخط. سونيتا اتعلمت حاجة "
                  "كمان. تعرف إمتى تحلها, وإمتى تطلب دعم, وإمتى تصعّد. يومها بيبدأ إزاي?",
    },
    {
        "key": "p05", "num": 5, "title": "Before the Shift Starts",
        "points": [("Pre-shift readiness check", "الأول الجاهزية"),
                   ("A short team briefing", "بعدين اجتماع قصير"),
                   ("Start-up and first-piece checks", "بعدين فحوصات التشغيل")],
        "example": "Today's briefing: a model change to the 43-inch TV at 10 o'clock.",
        "example_cue": "اجتماع النهارده",
        "script": "يوم سونيتا بيبدأ قبل الخط. الأول الجاهزية. الناس والخامات والمكن والعدد والمستندات "
                  "جاهزين? بعدين اجتماع قصير. الهدف, وتنبيهات الجودة, ونقط السلامة, واللي الوردية اللي فاتت "
                  "اتعلمته. بعدين فحوصات التشغيل, ومنها أول قطعة. اجتماع النهارده فيه نقطة كبيرة. تغيير "
                  "موديل لـ TV تلاتة وأربعين بوصة الساعة عشرة. إيه اللي بيحصل لما الخط يشتغل?",
    },
    {
        "key": "p06", "num": 6, "title": "During and After the Shift",
        "points": [("Hourly plan vs actual", "كل ساعة"),
                   ("React to every abnormality", "بترد على كل حاجة"),
                   ("Coach at the process", "بتدرب العمال"),
                   ("A factual handover", "وفي الآخر")],
        "example": "Handover note: open issues, WIP, quality status, actions and owners.",
        "example_cue": "التسليم فيه",
        "script": "كل ساعة بتقارن الخطة بالفعلي. الإنتاج, والجودة من أول مرة, والتوقف, والشغل اللي تحت "
                  "التشغيل. بترد على كل حاجة غير طبيعية, وبتسجلها. بتدرب العمال عند العملية, مش في أوضة "
                  "اجتماعات. وفي الآخر, بتسلم للوردية الجاية بحقايق, مش ذكريات. التسليم فيه المشاكل "
                  "المفتوحة, وحالة الجودة, والإجراءات والمسؤولين. بتقضي أغلب وقتها فين?",
    },
    {
        "key": "p07", "num": 7, "title": "Leading at the Gemba",
        "points": [("Watch the real process and product", "بتتفرج على العملية"),
                   ("Talk with the operator", "بتتكلم مع العامل"),
                   ("Ask questions, don't just give answers", "وبتسأل أسئلة")],
        "example": "“What should be happening? What's actually happening? What changed?”",
        "example_cue": "أحسن تلات أسئلة",
        "script": "في الـ Gemba, مش على مكتب. بتتفرج على العملية الحقيقية والمنتج الحقيقي. بتتكلم مع العامل "
                  "اللي بيعمل الشغل. بتقارن الطريقة الفعلية بالمعيار. وبتسأل أسئلة تبني التفكير, بدل ما تدي "
                  "كل الإجابات. أحسن تلات أسئلة عندها بسيطة. إيه اللي المفروض يحصل? إيه اللي بيحصل فعلاً? "
                  "وإيه اللي اتغير? إنتوا هتسألوا أنهي الأول?",
    },
    {
        "key": "p08", "num": 8, "title": "Leader Standard Work",
        "points": [("Checks by frequency", "فيه فحوصاتها"),
                   ("Sequence, cycle time, quality points", "بتراجع ترتيب الشغل"),
                   ("Latest SOP at every station", "وآخر SOP")],
        "example": "Sunita's list: start of shift, every hour, every model change, end of shift.",
        "example_cue": "قايمتها بتمشي",
        "script": "الـ Hancho محتاج شغل قياسي هو كمان. شغل القائد القياسي فيه فحوصاتها, حسب بتتعمل كل قد "
                  "إيه. بتراجع ترتيب الشغل, وزمن الدورة قصاد الـ TAKT, ونقط الجودة. بتراجع إن العدد "
                  "والتثبيتات صح. وآخر SOP لازم يكون في كل محطة, ومفهوم. قايمتها بتمشي أول الوردية, وكل "
                  "ساعة, ومع كل تغيير موديل, وفي الآخر. قايمتكم فيها إيه?",
    },
    {
        "key": "p09", "num": 9, "title": "Visual Management",
        "points": [("Plan vs actual, every hour", "الخطة قصاد الفعلي"),
                   ("Quality, downtime, open actions", "الجودة من أول مرة"),
                   ("See, react, record, follow up", "كل رقم أحمر")],
        "example": "10 to 11 a.m.: plan 120 TVs, actual 98. Red.",
        "example_cue": "الساعة حداشر",
        "script": "خلّوا الخط يتقري من نظرة. الخطة قصاد الفعلي كل ساعة. الجودة من أول مرة, وأكتر العيوب, "
                  "وأسباب التوقف, والإجراءات المفتوحة بمسؤوليها. واللوحة مش زينة. كل رقم أحمر لازم له رد. "
                  "شوفه, اتحرك, سجله, وتابع. الساعة حداشر, لوحة سونيتا احمرت. الخطة مية وعشرين TV. الفعلي "
                  "تمانية وتسعين. تعمل إيه الأول?",
    },
    {
        "key": "p10", "num": 10, "title": "Abnormality Response",
        "points": [("Detect, contain, call", "اكتشفوا الفجوة"),
                   ("Correct and confirm", "صلحوا العملية"),
                   ("Prevent and share", "بعدين امنعوا تكرارها")],
        "example": "Level 1: team fixes it. Level 2: call support. Level 3: escalate to management.",
        "example_cue": "فيه تلات مستويات",
        "script": "امشوا على رد واضح. اكتشفوا الفجوة, احصروها علشان تحموا العميل, واطلبوا الدعم الصح. صلحوا "
                  "العملية, واتأكدوا إن الإنتاج رجع سليم. بعدين امنعوا تكرارها, وشاركوا اللي اتعلمتوه. فيه "
                  "تلات مستويات. المستوى الأول, الفريق يصلحها. التاني, اطلبوا الجودة أو الهندسة أو الصيانة. "
                  "التالت, خطر سلامة أو عميل, صعّدوا فوراً. سونيتا كانت في أنهي مستوى?",
    },
    {
        "key": "p11", "num": 11, "title": "Sunita's Red Hour",
        "points": [("Output: 98 against 120 an hour", "الإنتاج نزل"),
                   ("First pass yield: 98.5% to 95.8%", "الجودة من أول مرة"),
                   ("Work piling up before test", "والشغل كان بيتكوم")],
        "example": "It started right after the 10 o'clock model change.",
        "example_cue": "ده كله بدأ",
        "script": "ده اللي شافته. الإنتاج نزل لتمانية وتسعين TV في الساعة, والخطة مية وعشرين. الجودة من أول "
                  "مرة وقعت حوالي تلات نقط. والشغل كان بيتكوم قدام محطة الاختبار. تلات أرقام, كلها ماشية "
                  "غلط. ده كله بدأ بعد تغيير الموديل الساعة عشرة على طول. هتروحوا محطة الاختبار الأول?",
    },
    {
        "key": "p12", "num": 12, "title": "Contain, Then Go and See",
        "points": [("Hold the suspect TVs", "حجزت"),
                   ("Find the bottleneck station", "ولقت عنق الزجاجة"),
                   ("Compare method with standard", "قارنت الطريقة")],
        "example": "Station 6: on the new model, the panel cable took a new path, and operators bent it by "
                   "hand.",
        "example_cue": "في محطة ستة",
        "script": "لسه. الأول, حجزت كل TV مشكوك فيه من الساعة عشرة. العميل اتحمى. بعدين لفت على الخط, ولقت "
                  "عنق الزجاجة قبل الاختبار. قارنت الطريقة بالمعيار في كل محطة. في محطة ستة, كابل الشاشة في "
                  "الموديل الجديد ماشي في طريق تاني. والتثبيتة لسه بتوجه للطريق القديم. فالعمال بيتنوا "
                  "الكابل بإيدهم, وشوية ماركبوش. ده المستوى الأول?",
    },
    {
        "key": "p13", "num": 13, "title": "Call, Correct, Confirm",
        "points": [("Level 2: call engineering", "كلمت الهندسة"),
                   ("Correct the fixture, update the SOP", "ظبطت موجه الكابل"),
                   ("Confirm over several cycles", "اتأكدت")],
        "example": "By 1 p.m.: 120 TVs an hour, first pass yield 98.6%.",
        "example_cue": "الساعة واحدة",
        "script": "كان المستوى التاني. كلمت الهندسة بحقايق وصور والوحدات اللي فشلت. الهندسة ظبطت موجه "
                  "الكابل للموديل الجديد, والـ SOP اتحدث. سونيتا اتأكدت على كذا دورة, مش TV واحد سليم. "
                  "الساعة واحدة, الخط رجع مية وعشرين في الساعة. الجودة من أول مرة بقت تمانية وتسعين وستة من "
                  "عشرة. مين اتأكد إن كل وردية عرفت?",
    },
    {
        "key": "p14", "num": 14, "title": "Building People",
        "points": [("Explain, show, practice, verify", "اشرح, وري"),
                   ("Certify critical skills", "اعتمدوا المهارات الحرجة"),
                   ("Cross-train for cover", "دربوا الناس على أكتر من شغلانة")],
        "example": "Sunita trained two operators on the new cable routing before the night shift.",
        "example_cue": "سونيتا دربت",
        "script": "الـ Hancho بيبني قدرة, مش اعتمادية. استخدموا إيقاع تدريب بسيط. اشرح, وري, خليهم يتمرنوا, "
                  "وبعدين اتأكد. اعتمدوا المهارات الحرجة قبل ما حد يشتغل لوحده. دربوا الناس على أكتر من "
                  "شغلانة, علشان غياب واحد مايوقفش الخط. وعلموهم حل المشاكل كمان. سونيتا دربت اتنين عمال "
                  "على مسار الكابل الجديد قبل وردية الليل. خطكم يقدر يشتغل من غيركم?",
    },
    {
        "key": "p15", "num": 15, "title": "Measure It, Then Start",
        "points": [("KPIs hourly, daily, weekly", "راجعوا الإنتاج"),
                   ("Audit to coach, not to blame", "المراجعة علشان تدربوا"),
                   ("A 30-day plan", "دي خطة تلاتين يوم")],
        "example": "Week 1 roles · week 2 hourly board · week 3 skills · week 4 audit and review.",
        "example_cue": "دي خطة تلاتين يوم",
        "script": "قيسوا النتايج والانضباط. راجعوا الإنتاج والتوقف كل ساعة, والجودة كل يوم, والمهارات "
                  "والكايزن كل أسبوع. الأخضر من غير انضباط مايدومش. المراجعة علشان تدربوا فريقكم, مش تمسكوا "
                  "الناس. دي خطة تلاتين يوم. أول أسبوع, حددوا الأدوار وشغل القائد القياسي. التاني, شغلوا "
                  "لوحة كل ساعة. التالت, المهارات والتدريب. الرابع, مراجعة. هتبدأوا بأنهي?",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Team leader", "sub": "班長", "icon": "person", "with": 0},
        {"label": "A system", "icon": "gear", "with": 1},
        {"label": "At the gemba", "icon": "walk", "tone": "good", "with": 2}]},
    "p02": {"type": "steps", "items": [
        {"label": "Standard?", "with": 0}, {"label": "Actual?", "with": 0},
        {"label": "Gap and cause?", "with": 1}, {"label": "Act and prevent", "with": 2}]},
    "p03": {"type": "versus", "items": [
        {"label": "Leader far away", "sub": "Gap found next morning", "icon": "clock", "tone": "bad", "with": 0},
        {"label": "Hancho on the line", "sub": "Gap found this hour", "icon": "person", "tone": "good", "with": 1}]},
    "p04": {"type": "icons", "items": [
        {"label": "Safety", "icon": "shield", "with": 0},
        {"label": "Quality", "icon": "check", "with": 0},
        {"label": "Delivery", "icon": "calendar", "with": 1},
        {"label": "Cost", "icon": "scale", "with": 1},
        {"label": "People", "icon": "person", "with": 2},
        {"label": "Process", "icon": "clipboard", "with": 2}]},
    "p05": {"type": "flow", "items": [
        {"label": "Readiness", "sub": "People, material, tools", "icon": "clipboard", "with": 0},
        {"label": "Briefing", "sub": "Target, alerts, learning", "icon": "person", "with": 1},
        {"label": "Start-up checks", "sub": "First piece", "icon": "check", "tone": "good", "with": 2}]},
    "p06": {"type": "timeline", "items": [
        {"label": "Plan vs actual", "sub": "Hourly", "icon": "clock", "with": 0},
        {"label": "React, coach", "sub": "All shift", "icon": "hand", "with": 1},
        {"label": "Handover", "sub": "End of shift", "icon": "clipboard", "tone": "good", "with": 3}]},
    "p07": {"type": "icons", "items": [
        {"label": "Watch", "icon": "search", "with": 0},
        {"label": "Talk", "icon": "person", "with": 1},
        {"label": "Ask, don't tell", "icon": "key", "tone": "good", "with": 2}]},
    "p08": {"type": "doc", "items": [
        {"label": "Start of shift: readiness", "icon": "calendar", "with": "example"},
        {"label": "Hourly: plan vs actual", "icon": "clock", "with": "example"},
        {"label": "Model change: first piece", "icon": "check", "with": "example"},
        {"label": "End of shift: handover", "icon": "clipboard", "with": "example"}]},
    "p09": {"type": "bars", "label": "", "note": "10–11 a.m.: plan vs actual", "with": "example", "items": [
        {"label": "Plan", "value": 120, "tone": "good", "with": "example"},
        {"label": "Actual", "value": 98, "tone": "bad", "with": "example"}]},
    "p10": {"type": "ladder", "top": "LEVEL 3", "bottom": "LEVEL 1", "items": [
        {"label": "Safety or customer risk: escalate now", "icon": "warning", "tone": "bad", "with": "example"},
        {"label": "Call support functions", "icon": "person", "with": "example"},
        {"label": "Team restores the standard", "icon": "hand", "tone": "good", "with": "example"}]},
    "p11": {"type": "icons", "items": [
        {"label": "98 vs 120 an hour", "icon": "chartDown", "tone": "bad", "with": 0},
        {"label": "FPY 98.5% → 95.8%", "icon": "test", "tone": "bad", "with": 1},
        {"label": "WIP before test", "icon": "stack", "tone": "bad", "with": 2}]},
    "p12": {"type": "flow", "items": [
        {"label": "Hold suspect TVs", "icon": "lock", "with": 0},
        {"label": "Find the bottleneck", "icon": "search", "with": 1},
        {"label": "Station 6: cable path changed", "icon": "wrench", "tone": "bad", "with": "example"}]},
    "p13": {"type": "compare", "before": {"label": "11 a.m.", "value": 98}, "after": {"label": "1 p.m.", "value": 120},
            "unit": "TVs an hour", "note": "First pass yield back to 98.6%", "with": "example"},
    "p14": {"type": "steps", "items": [
        {"label": "Explain", "with": 0}, {"label": "Demonstrate", "with": 0},
        {"label": "Practice", "with": 0}, {"label": "Verify", "with": 1}]},
    "p15": {"type": "timeline", "items": [
        {"label": "Roles, leader standard work", "sub": "Week 1", "icon": "clipboard", "with": 2},
        {"label": "Hourly board", "sub": "Week 2", "icon": "chartUp", "with": 2},
        {"label": "Skills, coaching", "sub": "Week 3", "icon": "person", "with": 2},
        {"label": "Audit, review", "sub": "Week 4", "icon": "check", "tone": "good", "with": 2}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "A Hancho's job is mainly to…",
        "options": ["Fill in the shift report at the end of the day",
                    "Lead at the gemba: keep the standard, react to gaps, develop people",
                    "Do the hardest station personally, every shift"],
        "correct": 1,
        "explanation": "A Hancho leads where the value is made: protecting the standard, responding to "
                       "abnormalities fast and building the team's capability. Reports and covering stations "
                       "aren't the core of the role.",
        "q_script": "سؤال سريع. إيه أهم شغل للـ Hancho? خدوا ثواني.",
        "a_script": "التانية. القيادة في الـ Gemba. احموا المعيار, عالجوا الفجوات, وطوروا ناسكم.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "The hourly board turns red and suspect units may have a safety risk. Which response "
                    "level?",
        "options": ["Level 1: the team fixes it quietly",
                    "Level 2: call maintenance when they're free",
                    "Level 3: contain and escalate to management immediately"],
        "correct": 2,
        "explanation": "Safety or customer risk is level 3: contain the units and escalate immediately. Don't "
                       "wait to see if the team can handle it.",
        "q_script": "سؤال كمان, موقف. لوحة كل ساعة احمرت, ووحدات مشكوك فيها ممكن فيها خطر سلامة. أنهي مستوى "
                    "رد? فكروا شوية.",
        "a_script": "المستوى التالت. احصروا الوحدات, وصعّدوا للإدارة على طول. خطر السلامة عمره ما يستنى.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
