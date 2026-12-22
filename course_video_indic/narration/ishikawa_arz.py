"""ishikawa in Egyptian Arabic, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Egyptian Arabic neural female voice (ar-EG-SalmaNeural).

  bash tools/build_hindi.sh ishikawa_arz --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "ik_arz"
NAME = "ishikawa_arz"
LANG = "arz"
VOICE = "ar-EG-SalmaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Egyptian Arabic script for the voice. Longest first.
SPOKEN = {
    "Kaoru Ishikawa": "كاورو إيشيكاوا",
    "Ishikawa": "إيشيكاوا",
    "Pareto": "باريتو",
    "Jidoka": "جيدوكا",
    "Gemba": "غيمبا",
    "PFMEA": "بي إف إم إي إيه",
    "SOP": "إس أو بي",
    "ESD": "إي إس دي",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "أعطال اختبار البورت على خط السويتشات زادت ست مرات في أسبوع. أول اجتماع خد ساعتين, وطلع "
    "بقرار واحد: نشتري تستر جديد. حصلت معاكم? في الدرس ده هتتعلموا رسم Ishikawa, اسمه كمان "
    "عضمة السمكة. هتشوفوا إزاي تدوروا على الأسباب بتوسع, وتثبتوا الحقيقي قبل ما تصرفوا روبية. "
    "هنتابع نيخيل, مهندس جودة على خط سويتشات."
)
OUTRO_SCRIPT = (
    "يبقى, تلات حاجات تفتكروها. ابدأوا بنتيجة واضحة ومتقاسة في الراس. دوروا بتوسع في الستة "
    "ميم, من غير لوم. واعتبروا كل عضمة تخمين لحد ما الدليل يثبتها. ودي مهمتكم الأسبوع ده: "
    "ارسموا سمكة لمشكلة بتتكرر, واختاروا تلات أسباب تختبروها الأول. شغل عظيم إنكم خلصتوا "
    "الدرس ده. الجاي هتتعلموا Jidoka."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What a Fishbone Is",
        "points": [("One problem at the head", "مشكلة واحدة في الراس"),
                   ("Possible causes on the bones", "الأسباب الممكنة"),
                   ("A team thinking tool", "هي أداة فريق")],
        "example": "Nikhil's problem: network switches failing the port-link test.",
        "example_cue": "مشكلة نيخيل",
        "script": "رسم Ishikawa شبه هيكل سمكة. مشكلة واحدة في الراس. كل الأسباب الممكنة طالعة من العضم, "
                  "متقسمة عائلات. هي أداة فريق, الكل يشوف البحث كله في صفحة. بتمنعكم تجروا ورا أول فكرة. "
                  "مشكلة نيخيل كانت سويتشات بتفشل في اختبار اللينك. الأداة دي جت منين?",
    },
    {
        "key": "p02", "num": 2, "title": "Origins, and Its Limits",
        "points": [("Kaoru Ishikawa, quality pioneer", "خبير جودة ياباني"),
                   ("One of seven basic quality tools", "أدوات الجودة السبعة الأساسية"),
                   ("Shows possible causes, proves nothing", "ومابتثبتش")],
        "example": "Buying a new tester was a guess. The fishbone would make it one guess among many.",
        "example_cue": "شرا تستر جديد",
        "script": "اشتهرت على إيد Kaoru Ishikawa, خبير جودة ياباني. وهي من أدوات الجودة السبعة الأساسية. بس "
                  "المهم: بتوري الأسباب الممكنة, ومابتثبتش ولا واحد منها. الإثبات بييجي بعدين, بالملاحظة "
                  "والقياس والتجارب. شرا تستر جديد كان مجرد تخمين. السمكة بتخليه تخمين وسط كتير. طب السمكة "
                  "شكلها إيه?",
    },
    {
        "key": "p03", "num": 3, "title": "Anatomy of the Fish",
        "points": [("Head: the effect", "الراس هي النتيجة"),
                   ("Spine and major bones: cause families", "العمود الفقري بيوصل"),
                   ("Minor bones: specific causes", "العضم الصغير فيه")],
        "example": "Write a cause as “suspected” until it's proven.",
        "example_cue": "قاعدة نيخيل",
        "script": "اقروها من الشمال لليمين. الراس هي النتيجة, المشكلة اللي عايزين تحلوها. العمود الفقري "
                  "بيوصل كل حاجة بيها. العضم الكبير عائلات أسباب, زي الماكينة أو الطريقة. العضم الصغير فيه "
                  "أسباب محددة, وفيه أصغر بيدخل أعمق. قاعدة نيخيل بسيطة: كل سبب متهم لحد ما يتثبت. إيه اللي "
                  "يتحط في الراس?",
    },
    {
        "key": "p04", "num": 4, "title": "A Sharp Effect",
        "points": [("What, where, when, how much", "قولوا إيه اللي بيفشل"),
                   ("A baseline and a denominator", "حطوا خط أساس"),
                   ("One defect mode at a time", "عيب واحد بس")],
        "example": "“Port-link failures on switch Line 3 rose from 5 to 32 per 1,000 this week.”",
        "example_cue": "نيخيل كتب",
        "script": "راس مش واضحة تديكم سمكة مش واضحة. الجودة وحشة مابتفيدش حد. قولوا إيه اللي بيفشل, فين, "
                  "إمتى, وقد إيه. حطوا خط أساس ومقام واضح. عيب واحد بس كل مرة. نيخيل كتب جملة واحدة: أعطال "
                  "اللينك على خط السويتشات تلاتة زادت من خمسة لاتنين وتلاتين في الألف الأسبوع ده. شايفين "
                  "أوضح قد إيه?",
    },
    {
        "key": "p05", "num": 5, "title": "The 6M: People, Machine, Method",
        "points": [("People: skill, workload, handover", "الناس: المهارة"),
                   ("Machine: wear, settings, maintenance", "الماكينة: تآكل"),
                   ("Method: sequence, SOP, changeover", "الطريقة: التسلسل")],
        "example": "Use the families as prompts, not rigid boxes.",
        "example_cue": "استخدموها كتلميحات",
        "script": "أغلب الفرق بتستخدم ست عائلات, اسمها الستة ميم. الناس: المهارة والتدريب وضغط الشغل "
                  "والتسليم. الماكينة: تآكل الفكسشر والضبط والصيانة والسوفتوير. الطريقة: التسلسل والـ SOP "
                  "والتغيير وفحص الإعداد. لكل عيلة اسألوا فريقكم: ده ممكن يفسر النتيجة? استخدموها كتلميحات, "
                  "مش صناديق جامدة. سبب واحد ممكن يلمس عيلتين. والتلاتة ميم التانيين?",
    },
    {
        "key": "p06", "num": 6, "title": "Material, Measurement, Environment",
        "points": [("Material: supplier, lot, handling", "الخامات: اختلاف"),
                   ("Measurement: gauges, test limits, false rejects", "القياس: الأجهزة"),
                   ("Environment: ESD, humidity, dust, heat", "البيئة:")],
        "example": "Measurement is the one teams forget. Is the tester itself telling the truth?",
        "example_cue": "القياس هو اللي",
        "script": "الخامات: اختلاف المورد, اللوط الغلط, والتلف في النقل. القياس: الأجهزة وحدود الاختبار "
                  "والمعايرة والرفض الغلط. البيئة: ESD والرطوبة والتراب والنور والحرارة. القياس هو اللي "
                  "الفرق بتنساه أكتر. التستر نفسه بيقولكم الحقيقة? افتكروا السؤال ده. فكسشر اختبار متآكل "
                  "ممكن يرفض وحدات سليمة طول اليوم. قبل الرسم, تجمعوا إيه?",
    },
    {
        "key": "p07", "num": 7, "title": "Collect Evidence First",
        "points": [("A Pareto of defect types", "لأنواع العيوب"),
                   ("Split by shift, lot, station, tester", "قسموا البيانات"),
                   ("Compare good units with bad", "قارنوا الوحدات السليمة")],
        "example": "Failures clustered on two of the four test stations.",
        "example_cue": "أول تقسيم لنيخيل",
        "script": "هاتوا بيانات معاكم. ابدأوا بـ Pareto لأنواع العيوب, علشان تشتغلوا على الأكبر. قسموا "
                  "البيانات بالوردية واللوط والمحطة والتستر. قارنوا الوحدات السليمة بالبايظة جنب بعض. أول "
                  "تقسيم لنيخيل كان مفاجأة. أغلب الأعطال جت من محطتين بس من أربعة. تشكوا في إيه من دي "
                  "لوحدها?",
    },
    {
        "key": "p08", "num": 8, "title": "Build It: Eight Steps",
        "points": [("Define the effect, gather the team", "حددوا النتيجة"),
                   ("Draw the bones, brainstorm, no blame", "ارسموا الراس"),
                   ("Ask why, merge, prioritize", "اسألوا ليه ممكن ده"),
                   ("Assign owners to test causes", "حطوا مسؤول")],
        "example": "Nikhil's team: production, quality, test, maintenance and stores.",
        "example_cue": "فريق نيخيل",
        "script": "ابنوها في تمان خطوات. حددوا النتيجة, وجمعوا فريق من أقسام مختلفة. ارسموا الراس والعمود "
                  "والعائلات. فكروا في الأسباب من غير جدال ولا لوم. اسألوا ليه ممكن ده يحصل, علشان تدخلوا "
                  "أعمق. ادمجوا المكرر, ورتبوا بالبيانات. حطوا مسؤول يختبر كل سبب. فريق نيخيل جمع الإنتاج "
                  "والجودة والاختبار والصيانة والمخازن. ليه المخازن?",
    },
    {
        "key": "p09", "num": 9, "title": "Nikhil's Fishbone",
        "points": [("Machine: press-fit height drift", "الماكينة فيها"),
                   ("Measurement: worn test cables", "القياس فيه"),
                   ("Material, method, people, environment", "عضم تاني")],
        "example": "Twenty-three possible causes in forty minutes.",
        "example_cue": "في أربعين دقيقة",
        "script": "علشان مشاكل الخامات غالبا بتبدأ في المخازن. ده اللي الفريق لقاه. الماكينة فيها عدة كبس "
                  "ارتفاع وقفتها ممكن يزحف. القياس فيه كابلات اختبار لوب باك, اتركبت آلاف المرات. عضم تاني "
                  "فيه لوط بورتات جديد, وفحص تعشيق ناقص, وطاقم مؤقت, وسجلات ESD. في أربعين دقيقة, كان عندهم "
                  "تلاتة وعشرين سبب ممكن. تختبروا إيه الأول?",
    },
    {
        "key": "p10", "num": 10, "title": "Fishbone, Then Five Whys",
        "points": [("Fishbone goes wide", "السمكة بتروح بالعرض"),
                   ("Five whys goes deep", "الخمس ليه بتروح بالعمق"),
                   ("Never stop at operator error", "ماتقفوش")],
        "example": "Why worn cables? No change limit. Why? Cables weren't in the maintenance plan.",
        "example_cue": "خدوا كابلات الاختبار",
        "script": "استخدموا أداتين. السمكة بتروح بالعرض, تلاقي المرشحين. الخمس ليه بتروح بالعمق, في طريق "
                  "واحد. خدوا كابلات الاختبار. اتآكلت ليه? محدش غيرها. ليه? مش في خطة صيانة. ماتقفوش عند "
                  "غلطة العامل. اسألوا إيه اللي خلى الغلطة ممكنة. بس السلسلة مش إثبات. تثبتوا السبب إزاي?",
    },
    {
        "key": "p11", "num": 11, "title": "Prove It: The Evidence Ladder",
        "points": [("Observe it at the gemba", "شوفوا الحالة في الـ Gemba"),
                   ("Trace and measure", "تتبعوا الأعطال"),
                   ("Experiment, then replicate", "اعملوا تجربة مضبوطة")],
        "example": "Votes don't count. A single good trial isn't proof either.",
        "example_cue": "التصويت مش دليل",
        "script": "اطلعوا سلم الأدلة. شوفوا الحالة في الـ Gemba. تتبعوا الأعطال للوط والوردية والمحطة "
                  "والمعدة. قيسوا بأجهزة متعايرة. اعملوا تجربة مضبوطة, وغيروا عامل واحد كل مرة. وبعدين "
                  "كرروها, علشان تثبتوا إن الأثر راح فعلا. التصويت مش دليل. وتجربة واحدة ناجحة برضه مش "
                  "إثبات. طب نيخيل أثبت إيه?",
    },
    {
        "key": "p12", "num": 12, "title": "Two Causes, Both Real",
        "points": [("Worn cables: false failures", "الكابلات الجديدة قطعت"),
                   ("Press height drift: real failures", "وقفة الكبس"),
                   ("Causes can coexist", "سببين")],
        "example": "Retest with new cables: 6 of 10 'failed' switches passed. The other 4 had shallow ports.",
        "example_cue": "اختبر تاني",
        "script": "اختبر تاني عشر سويتشات فاشلة, بكابلات جديدة. ستة منهم نجحوا. الكابلات الجديدة قطعت "
                  "الأعطال الكدابة على طول. الأربعة التانيين فاشلين فعلا. البورتات كانت داخلة ناقص, علشان "
                  "وقفة الكبس زحفت. سببين, الاتنين حقيقيين, في نفس الوقت. ده بيحصل أكتر ما تتخيلوا. تصليح "
                  "واحد بس يسيب نص المشكلة. وتستر جديد ماكانش هيصلح ولا واحد. طب تعملوا إيه?",
    },
    {
        "key": "p13", "num": 13, "title": "Strong Corrective Actions",
        "points": [("Design it out before retraining", "شيلوا السبب بالتصميم"),
                   ("Locks, interlocks, counters", "استخدموا أقفال"),
                   ("Update SOP, PFMEA, control plan", "حدثوا الـ SOP")],
        "example": "Cable insertion counter with a change limit. Press height check and lock at every shift "
                   "start.",
        "example_cue": "فريق نيخيل حط",
        "script": "شيلوا السبب بالتصميم, قبل ما تعتمدوا على التذكير أو التدريب. استخدموا أقفال وإنترلوك "
                  "وعدادات وفكسشرات. وبعدين حدثوا الـ SOP والـ PFMEA وخطة التحكم والتدريب, مع بعض. فريق "
                  "نيخيل حط عداد تركيب على كل كابل اختبار, بحد للتغيير. وارتفاع الكبس اتفحص واتقفل أول كل "
                  "وردية. تعرفوا إزاي إنه نجح?",
    },
    {
        "key": "p14", "num": 14, "title": "Prove It Worked",
        "points": [("Set the target before you start", "حطوا هدفكم"),
                   ("A fixed window and sample size", "فترة ثابتة"),
                   ("32 → 4 per 1,000, held for 30 days", "الأعطال نزلت")],
        "example": "Zero false failures from worn cables, over 30 production days.",
        "example_cue": "ولا عطل كداب",
        "script": "حطوا هدفكم قبل التغيير, مش بعد ما تشوفوا النتايج. حددوا فترة ثابتة وحجم عينة. نيخيل "
                  "اختار تلاتين يوم إنتاج. وجرب العداد بكابل متآكل, يثبت إنه بيمنعه. الأعطال نزلت من اتنين "
                  "وتلاتين في الألف لأربعة, وفضلت كده. ولا عطل كداب واحد جه من كابل متآكل. ميزانية التستر "
                  "رجعت الدرج. تتجنبوا أنهي غلطات?",
    },
    {
        "key": "p15", "num": 15, "title": "Mistakes and Best Practices",
        "points": [("Vague effects and mixed defects", "نتيجة مش واضحة"),
                   ("Missing functions in the room", "نسيان الصيانة"),
                   ("No validation after the session", "الوقوف بعد العصف")],
        "example": "Keep rejected causes on the chart, with the evidence that ruled them out.",
        "example_cue": "سيبوا الأسباب المرفوضة",
        "script": "خلوا بالكم من شوية غلطات. نتيجة مش واضحة, أو عيوب كتير مع بعض. نسيان الصيانة أو الاختبار "
                  "أو المخازن. كتابة إهمال العامل بدل ما تبصوا على النظام. الوقوف بعد العصف الذهني, من غير "
                  "اختبارات ولا مسؤولين. سيبوا الأسباب المرفوضة على الرسم, بالدليل اللي استبعدها. فريقكم "
                  "الجاي هيشكركم. شفتوا أنهي غلطة?",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "flow", "items": [
        {"label": "Possible causes", "icon": "search", "with": 1},
        {"label": "Cause families", "icon": "stack", "with": 1},
        {"label": "The problem", "sub": "At the head", "icon": "warning", "tone": "bad", "with": 0}]},
    "p02": {"type": "versus", "items": [
        {"label": "Proof", "sub": "Not from the fishbone", "icon": "cross", "tone": "bad", "with": 2},
        {"label": "Possible causes", "sub": "What it shows", "icon": "search", "tone": "good", "with": 2}]},
    "p03": {"type": "icons", "items": [
        {"label": "Head", "sub": "The effect", "icon": "warning", "with": 0},
        {"label": "Major bones", "sub": "Cause families", "icon": "stack", "with": 1},
        {"label": "Minor bones", "sub": "Specific causes", "icon": "search", "with": 2}]},
    "p04": {"type": "versus", "items": [
        {"label": "“Quality is bad”", "sub": "Vague", "icon": "cross", "tone": "bad", "with": 0},
        {"label": "5 → 32 per 1,000", "sub": "Line 3, port-link, this week", "icon": "check", "tone": "good", "with": "example"}]},
    "p05": {"type": "icons", "items": [
        {"label": "People", "icon": "person", "with": 0},
        {"label": "Machine", "icon": "gear", "with": 1},
        {"label": "Method", "icon": "clipboard", "with": 2}]},
    "p06": {"type": "icons", "items": [
        {"label": "Material", "icon": "box", "with": 0},
        {"label": "Measurement", "icon": "scale", "tone": "bad", "with": 1},
        {"label": "Environment", "icon": "wave", "with": 2}]},
    "p07": {"type": "bars", "label": "", "note": "Port-link failures by test station", "with": "example", "items": [
        {"label": "T1", "value": 14, "tone": "bad", "with": "example"},
        {"label": "T2", "value": 3, "with": "example"},
        {"label": "T3", "value": 12, "tone": "bad", "with": "example"},
        {"label": "T4", "value": 3, "with": "example"}]},
    "p08": {"type": "steps", "items": [
        {"label": "Define, team", "with": 0}, {"label": "Draw, brainstorm", "with": 1},
        {"label": "Why? Merge, rank", "with": 2}, {"label": "Owners test", "with": 3}]},
    "p09": {"type": "icons", "items": [
        {"label": "Machine", "sub": "Press height drift", "icon": "gear", "with": 0},
        {"label": "Measurement", "sub": "Worn test cables", "icon": "scale", "with": 1},
        {"label": "Material", "sub": "New port lot", "icon": "box", "with": 2},
        {"label": "Method", "sub": "No engagement check", "icon": "clipboard", "with": 2},
        {"label": "People", "sub": "Temporary crew", "icon": "person", "with": 2},
        {"label": "Environment", "sub": "ESD records", "icon": "wave", "with": 2}],
        "then": {"type": "stat", "value": 23, "icon": "search", "label": "possible causes in 40 minutes",
                 "unit": "every one still a guess", "with": "example"}},
    "p10": {"type": "steps", "items": [
        {"label": "Cables worn", "with": "example"},
        {"label": "Never replaced", "with": "example"},
        {"label": "Not in the maintenance plan", "with": "example"}]},
    "p11": {"type": "ladder", "top": "STRONGEST", "bottom": "WEAKEST", "items": [
        {"label": "Replicate", "icon": "check", "with": 2},
        {"label": "Experiment", "icon": "test", "with": 2},
        {"label": "Trace and measure", "icon": "scale", "with": 1},
        {"label": "Observe", "icon": "search", "with": 0}]},
    "p12": {"type": "bars", "label": "", "note": "10 failed switches retested with new cables: 6 passed, 4 had shallow ports", "with": "example", "items": [
        {"label": "False fails", "value": 6, "with": "example"},
        {"label": "Real fails", "value": 4, "tone": "bad", "with": "example"}]},
    "p13": {"type": "flow", "items": [
        {"label": "Cable insertion counter", "icon": "count", "with": "example"},
        {"label": "Press height lock", "icon": "lock", "with": "example"},
        {"label": "SOP, PFMEA, control plan", "icon": "clipboard", "tone": "good", "with": 2}]},
    "p14": {"type": "compare", "before": {"label": "Before", "value": 32}, "after": {"label": "After", "value": 4},
            "unit": "port-link failures per 1,000 switches", "note": "Held for 30 production days", "with": 2},
    "p15": {"type": "icons", "items": [
        {"label": "Vague effect", "icon": "warning", "tone": "bad", "with": 0},
        {"label": "Missing functions", "icon": "person", "tone": "bad", "with": 1},
        {"label": "No validation", "icon": "cross", "tone": "bad", "with": 2},
        {"label": "Keep rejected causes", "icon": "clipboard", "tone": "good", "with": "example"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "Which is the best effect to put at the head of a fishbone?",
        "options": ["“Quality problems on the switch line”",
                    "“Port-link failures on Line 3 rose from 5 to 32 per 1,000 this week”",
                    "“The tester is bad”"],
        "correct": 1,
        "explanation": "A good head names one defect, the place, the period and the size, with a baseline. “The "
                       "tester is bad” is already a cause.",
        "q_script": "سؤال سريع. أنهي واحدة أحسن نتيجة تتحط في راس السمكة? خدوا كام ثانية.",
        "a_script": "التانية. بتحدد عيب واحد, والمكان, والفترة, والحجم. الأخيرة دي أصلا سبب.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "After brainstorming, the team votes “operator carelessness” as the top cause. What next?",
        "options": ["Retrain the operators: the team agreed",
                    "Ask what made the error possible, and test causes with evidence",
                    "Add a warning sign at the station"],
        "correct": 1,
        "explanation": "A vote isn't evidence, and carelessness isn't a controllable cause. Ask which process "
                       "condition made the error possible, then prove it.",
        "q_script": "كمان واحد, وده موقف. بعد العصف الذهني, الفريق صوت إن إهمال العامل هو أهم سبب. المفروض "
                    "يحصل إيه بعدها? فكروا شوية.",
        "a_script": "اسألوا إيه اللي خلى الغلطة ممكنة, واختبروا كل سبب بدليل. التصويت مش إثبات, والإهمال مش "
                    "سبب تقدروا تتحكموا فيه.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
