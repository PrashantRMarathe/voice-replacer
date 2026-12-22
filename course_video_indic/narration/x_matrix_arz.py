"""x_matrix in Egyptian Arabic, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Egyptian Arabic neural female voice (ar-EG-SalmaNeural).

  bash tools/build_hindi.sh x_matrix_arz --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "xm_arz"
NAME = "x_matrix_arz"
LANG = "arz"
VOICE = "ar-EG-SalmaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Egyptian Arabic script for the voice. Longest first.
SPOKEN = {
    "Hoshin Kanri": "هوشين كانري",
    "X-Matrix": "إكس ماتريكس",
    "Yamazumi": "يامازومي",
    "Kaizen": "كايزن",
    "RACI": "راسي",
    "KPI": "كيه بي آي",
    "BOM": "بي أو إم",
    "SMED": "سميد",
    "IT": "آي تي",
    "Plan": "بلان",
    "Check": "تشيك",
    "Act": "آكت",
    "Do": "دو",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "أربعين مشروع تحسين. كل فريق مشغول. والتسليم برضه بيتأخر, ربع ورا ربع. حصلت معاكم قبل "
    "كده? في الدرس ده هتتعلموا الـ X-Matrix, قلب Hoshin Kanri في صفحة واحدة. هتشوفوا إزاي "
    "تربطوا كام هدف كبير بالمشاريع والأرقام اللي بتثبتها. هنتابع أرجون, مدير العمليات في مصنع "
    "إلكترونيات, وهو بيحول المشاريع الكتير لشغل مركز."
)
OUTRO_SCRIPT = (
    "يبقى, تلات حاجات تفتكروها. اختاروا كام أولوية حقيقية, مش قايمة أمنيات. اربطوا كل هدف "
    "بمشروع, و KPI, ومسؤول واحد. وراجعوا بأمانة, لأن الأرقام لازم تتحرك, مش الرسمة بس. ودي "
    "مهمتكم الأسبوع ده. اكتبوا هدف واحد لمنطقتكم كنتيجة, مش نشاط. شغل عظيم إنكم خلصتوا الدرس. "
    "الجاي, هتتعلموا Yamazumi, توزيع الشغل على الخط بالتساوي."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "X-Matrix & Hoshin Kanri",
        "points": [("Your whole strategy on one page", "بتحط استراتيجيتكم كلها"),
                   ("Objectives → goals → projects → targets → owners", "بتربط الأهداف طويلة المدى"),
                   ("A short list of real actions", "شغلها إنها تحول"),
                   ("Not a chart for the wall", "مش رسمة ملونة")],
        "example": "Arjun wants reliable delivery and fewer defects. Can he trace that goal to work on the "
                   "floor?",
        "example_cue": "أرجون عايز تسليم مضمون",
        "script": "الفكرة كده. الـ X-Matrix بتحط استراتيجيتكم كلها في صفحة واحدة. بتربط الأهداف طويلة "
                  "المدى, وأهداف السنة دي, ومشاريع التحسين, والمستهدفات المقاسة, والمسؤولين عنها. شغلها "
                  "إنها تحول الاستراتيجية لكام فعل حقيقي. مش رسمة ملونة تتعلق على الحيطة. أرجون عايز تسليم "
                  "مضمون وعيوب أقل. يقدر يتتبع ده لحد الشغل على الأرض? الأول, الطريقة دي جاية منين?",
    },
    {
        "key": "p02", "num": 2, "title": "Origins & Alignment",
        "points": [("Hoshin Kanri: direction management", "معناه تقريبا"),
                   ("Aligns direction with daily work", "بيربط إنتوا رايحين فين"),
                   ("Limit priorities to what you can resource", "فحددوا أولوياتكم"),
                   ("Two-way, not top-down", "وخلوا الكلام رايح جاي")],
        "example": "Arjun's site ran dozens of local Kaizens — only a few truly helped customer delivery.",
        "example_cue": "موقعه كان شغال فيه عشرات",
        "script": "الـ Hoshin Kanri أسلوب ياباني. معناه تقريبا إدارة الاتجاه. بيربط إنتوا رايحين فين باللي "
                  "بتعملوه كل يوم. والـ X-Matrix صورة الربط ده. وده الفخ اللي لقاه أرجون. موقعه كان شغال "
                  "فيه عشرات الـ Kaizen المحلية. قليل منها بس ساعد التسليم للعميل. فحددوا أولوياتكم باللي "
                  "ليه موارد. وخلوا الكلام رايح جاي, مش من فوق لتحت. طب إيه اللي في الصفحة?",
    },
    {
        "key": "p03", "num": 3, "title": "Four Core Quadrants",
        "points": [("Breakthrough objectives: 3–5 years", "أولا, أهداف الطفرة"),
                   ("Annual objectives: this year", "تانيا, الأهداف السنوية"),
                   ("Improvement projects", "تالتا, مشاريع التحسين"),
                   ("KPIs and targets: the proof", "رابعا, الـ KPI والمستهدفات")],
        "example": "Arjun's chain runs from world-class quality down to one yield target.",
        "example_cue": "سلسلة أرجون نازلة",
        "script": "الـ X-Matrix العادية فيها أربع أجزاء مربوطة. أولا, أهداف الطفرة, من تلات لخمس سنين قدام. "
                  "تانيا, الأهداف السنوية, تقدم السنة دي. تالتا, مشاريع التحسين, اللي بيغير الأداء. رابعا, "
                  "الـ KPI والمستهدفات, الدليل إنها شغالة. والمسؤولين جنبها, في جدول مسؤوليات. الشكل بيختلف "
                  "حسب القالب, فحطوا مفتاح للرموز. سلسلة أرجون نازلة من جودة عالمية لمستهدف واحد للسليم. "
                  "نبدأ من فوق.",
    },
    {
        "key": "p04", "num": 4, "title": "Breakthrough Objectives",
        "points": [("A few big outcomes: 3 to 5", "اختاروا من تلاتة لخمسة"),
                   ("Result, horizon, today's baseline", "قولوا النتيجة"),
                   ("Check for goals that fight", "واتأكدوا من الأهداف")],
        "example": "Arjun's outcome: cut customer returns by two thirds, while output grows.",
        "example_cue": "أرجون كتب نتيجة واحدة واضحة",
        "script": "أهداف الطفرة بتسمي كام نتيجة كبيرة, أكبر من التحسين اليومي. اختاروا من تلاتة لخمسة, مش "
                  "قايمة أمنيات. قولوا النتيجة, والمدة, ونقطة البداية. واتأكدوا من الأهداف اللي بتتعارض, زي "
                  "السرعة قصاد الأمان. أرجون كتب نتيجة واحدة واضحة. نقلل مرتجعات العملا بالتلتين, والإنتاج "
                  "بيزيد. لاحظوا إنها نتيجة, مش نشاط. تقدروا تقيسوها. طب إزاي تقسموها للسنة دي?",
    },
    {
        "key": "p05", "num": 5, "title": "Annual Objectives",
        "points": [("Measurable results for this year", "الأهداف السنوية بتحول"),
                   ("Baseline, target, period, data source", "حددوا نقطة البداية"),
                   ("Catchball: test feasibility together", "وبعدين استخدموا الكاتش بول")],
        "example": "Year one: part of the returns drop, agreed after studying field failures.",
        "example_cue": "في أول سنة",
        "script": "الأهداف السنوية بتحول الاتجاه ده لنتايج تتقاس السنة دي. ماتوزعوش نسب مدورة. حددوا نقطة "
                  "البداية, والمستهدف, والفترة, ومصدر البيانات. خلوا القايمة قصيرة. وبعدين استخدموا الكاتش "
                  "بول. ده الأخد والرد اللي الفرق بتختبر فيه المستهدف ممكن ولا لأ. في أول سنة, أرجون عايز "
                  "جزء من النزول, مش كله. فرقه وافقت عليه بعد ما درست أعطال العملا. طب أنهي مشاريع هتوصلكم?",
    },
    {
        "key": "p06", "num": 6, "title": "Improvement Projects",
        "points": [("Problem, scope, owner, milestones, check", "المشروع الكويس ليه"),
                   ("More inspection rarely = breakthrough", "زيادة الفحص"),
                   ("Choose on evidence: impact vs effort", "اختاروا المشاريع بالدليل")],
        "example": "A barcode-to-BOM interlock blocks wrong components — success claimed only when tests and "
                   "defect data agree.",
        "example_cue": "على خط التليفونات بتاع أرجون",
        "script": "المشاريع هي التغييرات اللي بتحرك مستهدفات السنة. المشروع الكويس ليه مشكلة, ونطاق, "
                  "ومسؤول, ومراحل, وطريقة تأكيد للنتايج. غلط منتشر. زيادة الفحص نادرا ما بتجيب طفرة. "
                  "اختاروا المشاريع بالدليل, ووازنوا الأثر بالمجهود والتكلفة والخطر. على خط التليفونات بتاع "
                  "أرجون, قفل باركود مع الـ BOM بيمنع المكونات الغلط. وبيعتبرها نجحت لما الاختبارات وبيانات "
                  "العيوب تتفق بس. هتعرفوا إزاي إنها نجحت?",
    },
    {
        "key": "p07", "num": 7, "title": "Leading & Lagging KPIs",
        "points": [("Lagging: results already got", "المؤشرات المتأخرة بتقيس"),
                   ("Leading: conditions that predict them", "المؤشرات السابقة بتقيس"),
                   ("Define denominator and data source", "حددوا مقام كل واحد"),
                   ("Don't reward redefined numbers", "وأوعوا تكافئوا")],
        "example": "On Arjun's line, 98% of units pass first time.",
        "example_cue": "على خط أرجون",
        "script": "ده شغل الـ KPI. المؤشرات المتأخرة بتقيس نتايج حصلت, زي نسبة السليم من أول مرة, "
                  "والمرتجعات, والتسليم في الميعاد. المؤشرات السابقة بتقيس الظروف اللي بتتنبأ بيها, زي "
                  "المراجعات, وفحص التجهيز, والتدريب. محتاجين الاتنين. حددوا مقام كل واحد ومصدر بياناته. "
                  "وأوعوا تكافئوا رقم اتحسن علشان تعريفه اتغير. على خط أرجون, تمانية وتسعين في المية من "
                  "الوحدات بتعدي من أول مرة. بس كل مشروع بيأثر في كل رقم قد إيه?",
    },
    {
        "key": "p08", "num": 8, "title": "Correlation Strength",
        "points": [("Symbols show link strength", "المصفوفة بتستخدم رموز"),
                   ("Agree the legend first", "فاتفقوا على مفتاح الرموز الأول"),
                   ("Score the link, not importance", "قيموا الربط"),
                   ("Look for gaps and over-claims", "وبعدين دوروا على الفجوات")],
        "example": "Arjun's fixture interlock strongly cuts wrong parts — and barely touches energy use.",
        "example_cue": "قفل التجهيزة بتاع أرجون",
        "script": "المصفوفة بتستخدم رموز توضح قوة الربط بين حاجتين. غالبا الدايرة المليانة يعني قوي, "
                  "والفاضية يعني متوسط. مفيش اتفاق عام, فاتفقوا على مفتاح الرموز الأول. قيموا الربط, مش "
                  "أهمية الحاجة. وبعدين دوروا على الفجوات. فيه هدف سنوي مفيش وراه مشروع? فيه مشروع بيقول "
                  "إنه بيساعد في كله? قفل التجهيزة بتاع أرجون بيقلل القطع الغلط بقوة. وبالكاد بيأثر على "
                  "استهلاك الطاقة. طب مين يضمن ده?",
    },
    {
        "key": "p09", "num": 9, "title": "Ownership & Catchball",
        "points": [("One accountable owner each", "ادوا كل هدف"),
                   ("Name supporting teams", "وسموا الفرق"),
                   ("RACI: responsible, accountable, consulted, informed", "مين المنفذ"),
                   ("Owner needs budget and authority", "اتأكدوا إن المسؤول")],
        "example": "Set-top box test automation: Engineering, Production, Quality and IT help — one project "
                   "leader stays accountable.",
        "example_cue": "في أتمتة اختبار الريسيفر",
        "script": "الأهداف بتفشل لما المسؤولية مش واضحة. ادوا كل هدف وكل مشروع مسؤول واحد يتحاسب. وسموا "
                  "الفرق المساعدة. دي فكرة الـ RACI. مين المنفذ, ومين المحاسب, ومين بيتستشار, ومين بيتبلغ? "
                  "اتأكدوا إن المسؤول عنده ميزانية وصلاحية يشيل العوايق. في أتمتة اختبار الريسيفر عند "
                  "أرجون, الهندسة والإنتاج والجودة والـ IT بيساعدوا. بس قائد مشروع واحد هو المحاسب. لو وقف, "
                  "عارفين تسألوا مين.",
    },
    {
        "key": "p10", "num": 10, "title": "Construction Workshop",
        "points": [("Gather evidence first", "قبل الورشة"),
                   ("Scope, baseline, objectives, outcomes", "اتفقوا على النطاق"),
                   ("High-impact projects, each with a KPI", "اختاروا مشاريع أثرها عالي"),
                   ("Score links, assign owners, set reviews", "وفي الآخر, قيموا الروابط")],
        "example": "In Arjun's workshop, three departments linked projects to one delivery target.",
        "example_cue": "في ورشة أرجون",
        "script": "ابنوا المصفوفة من الاستراتيجية للشغل. قبل الورشة, اجمعوا أدلة عن العملا والأداء والطاقة "
                  "والتكلفة. وبعدين خطوة خطوة. اتفقوا على النطاق ونقطة البداية. اختاروا كام هدف طفرة. حددوا "
                  "نتايج السنة دي. اختاروا مشاريع أثرها عالي, ولكل واحد KPI. وفي الآخر, قيموا الروابط, "
                  "ووزعوا المسؤولين, وحددوا المراجعات. في ورشة أرجون, تلات أقسام ربطوا المشاريع بمستهدف "
                  "تسليم واحد. مصفوفتكم الخلصانة شكلها إيه?",
    },
    {
        "key": "p11", "num": 11, "title": "Worked Example",
        "points": [("Delivery 90% → 98%", "التسليم في الميعاد بيطلع"),
                   ("First-pass yield → 99%", "نسبة السليم من أول مرة بتطلع"),
                   ("Changeover 50 → 20 minutes", "والتغيير بينزل"),
                   ("Planning, Quality, Engineering own one each", "التخطيط مسؤول عن التسليم")],
        "example": "Projects: a readiness dashboard, a barcode interlock and a SMED pilot.",
        "example_cue": "المشاريع هي",
        "script": "دي مصفوفة أرجون خلصانة. الأرقام افتراضات للتدريب. طفراته تسليم مضمون, ومنع العيوب, وطاقة "
                  "مرنة. السنة دي, التسليم في الميعاد بيطلع من تسعين لتمانية وتسعين في المية. نسبة السليم "
                  "من أول مرة بتطلع لتسعة وتسعين. والتغيير بينزل من خمسين دقيقة لعشرين. المشاريع هي لوحة "
                  "جاهزية, وقفل باركود, وتجربة SMED. التخطيط مسؤول عن التسليم, والجودة عن السليم, والهندسة "
                  "عن التغيير. شايفين خط الرؤية لكل واحد?",
    },
    {
        "key": "p12", "num": 12, "title": "Review Cadence — PDCA",
        "points": [("A living tool: Plan, Do, Check, Act", "Plan, Do, Check"),
                   ("Daily / weekly: exceptions, milestones", "يوميا وأسبوعيا"),
                   ("Monthly: KPI trends and risks", "شهريا, راجعوا"),
                   ("Quarterly: still supports strategy?", "كل ربع سنة, اسألوا")],
        "example": "Yield stalled even after training — so Arjun checked whether the process control really "
                   "changed.",
        "example_cue": "نسبة السليم وقفت",
        "script": "الـ X-Matrix أداة حية, مش بوستر. راجعوها بـ Plan, Do, Check, Act. قارنوا بالمستهدفات, "
                  "ولاقوا أسباب الفجوات, وعدلوا. يوميا وأسبوعيا, تابعوا الاستثناءات والمراحل. شهريا, راجعوا "
                  "اتجاه الـ KPI والمخاطر. كل ربع سنة, اسألوا كل مشروع لسه بيخدم الاستراتيجية? ده اللي "
                  "أرجون اتعلمه. نسبة السليم وقفت بعد ما التدريب خلص. فاتأكد إن التحكم في العملية اتغير. "
                  "إيه الفخاخ اللي تتجنبوها?",
    },
    {
        "key": "p13", "num": 13, "title": "Do's & Don'ts",
        "points": [("A few measurable outcomes, clear owners", "فخلوا كام نتيجة"),
                   ("Check causal links and resources", "واتأكدوا من روابط السبب"),
                   ("Not everything 'strongly linked'", "بس ماتعلموش كل مشروع"),
                   ("Finished project ≠ delivered benefit", "ماتعتبروش المشروع الخلصان")],
        "example": "One project was marked complete, yet complaints held steady.",
        "example_cue": "واحد من مشاريع أرجون",
        "script": "المصفوفة بتتحول لورق ميت بسرعة. أهداف كتير, وكلام مبهم, وروابط محدش راجعها. فخلوا كام "
                  "نتيجة تتقاس ولها مسؤولين واضحين. واتأكدوا من روابط السبب والموارد اللي وراها. بس "
                  "ماتعلموش كل مشروع إنه مربوط بقوة بكل KPI. ماتعتبروش المشروع الخلصان فايدة اتسلمت. وأوعوا "
                  "تغيروا نقطة البداية في السر. واحد من مشاريع أرجون اتعلم خلصان, بس الشكاوى زي ما هي. "
                  "هتثبتوا القيمة الحقيقية إزاي?",
    },
    {
        "key": "p14", "num": 14, "title": "Cost–Benefit Math",
        "points": [("On-time delivery = on time ÷ total due", "التسليم في الميعاد هو"),
                   ("Relative drop = drop ÷ old rate", "التخفيض النسبي هو"),
                   ("Payback = investment ÷ monthly savings", "الاسترداد هو")],
        "example": "Defects 2% → 1.2% sounds small — it's a 40% relative drop. The interlock pays back in 6 "
                   "months.",
        "example_cue": "العيوب لما تنزل من اتنين",
        "script": "الفوايد محتاجة معادلات ثابتة, وإلا محدش يصدقها. التسليم في الميعاد هو الشحنات في ميعادها "
                  "على كل المستحق. التخفيض النسبي هو النزول على المعدل القديم. الاسترداد هو الاستثمار على "
                  "التوفير الشهري المؤكد. فخ هتقابلوه. العيوب لما تنزل من اتنين في المية لواحد فاصل اتنين "
                  "تبان قليل. هي نزول نسبي أربعين في المية. وقفل أرجون بيجيب تمنه في ست شهور. طب تبدأوا "
                  "بكرة إزاي?",
    },
    {
        "key": "p15", "num": 15, "title": "90-Day Roadmap",
        "points": [("Days 1–30: baselines, draft matrix", "في أول تلاتين يوم"),
                   ("Days 31–60: catchball, projects, owners", "في التلاتين اللي بعدهم"),
                   ("Days 61–90: check links, review, audit", "في آخر تلاتين")],
        "example": "What outcome? Which target? Which project? Which KPI? Who owns the result?",
        "example_cue": "أنهي نتيجة مهمة",
        "script": "ابدأوا بتجربة, وابنوا عادة المراجعة قبل النشر. في أول تلاتين يوم, اجمعوا نقط البداية "
                  "وارسموا المصفوفة. في التلاتين اللي بعدهم, اعملوا الكاتش بول, واعتمدوا المشاريع, ووزعوا "
                  "المسؤولين. في آخر تلاتين, راجعوا الروابط والفجوات, ودققوا النتيجة. وبعدين اسألوا خمس "
                  "أسئلة. أنهي نتيجة مهمة? أنهي مستهدف يدعمها? أنهي مشروع يغير العملية? أنهي KPI بيثبتها? "
                  "ومين صاحبها?",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "flow", "items": [
        {"label": "Long-term objectives", "icon": "chartUp", "with": 1},
        {"label": "This year's goals", "icon": "calendar", "with": 1},
        {"label": "Improvement projects", "icon": "wrench", "with": 1},
        {"label": "Targets and owners", "icon": "person", "tone": "good", "with": 2}]},
    "p02": {"type": "icons", "items": [
        {"label": "Direction management", "icon": "sequence", "with": 0},
        {"label": "Strategy meets daily work", "icon": "calendar", "with": 1}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Dozens of local Kaizens", "sub": "Few helped delivery", "icon": "stack", "with": "example"},
            {"label": "A few resourced priorities", "sub": "Two-way, not top-down", "icon": "key", "with": 2}]}},
    "p03": {"type": "icons", "items": [
        {"label": "Breakthrough", "sub": "3–5 years", "icon": "chartUp", "with": 0},
        {"label": "Annual", "sub": "This year", "icon": "calendar", "with": 1},
        {"label": "Projects", "sub": "The work", "icon": "wrench", "with": 2},
        {"label": "KPIs & targets", "sub": "The proof", "icon": "check", "tone": "good", "with": 3}]},
    "p04": {"type": "icons", "items": [
        {"label": "3 to 5 big outcomes", "icon": "key", "with": 0},
        {"label": "Result, horizon, baseline", "icon": "clipboard", "with": 1},
        {"label": "Goals that fight", "sub": "Speed vs safety", "icon": "scale", "tone": "bad", "with": 2}],
        "then": {"type": "stat", "value": 2, "suffix": "/3", "icon": "chartDown", "label": "fewer customer returns",
                 "unit": "While output grows: a result, not an activity", "with": "example"}},
    "p05": {"type": "doc", "items": [
        {"label": "Annual objective · Year 1", "icon": "label", "with": 0},
        {"label": "Baseline · target · period", "icon": "clipboard", "with": 1},
        {"label": "Data source named", "icon": "search", "with": 1},
        {"label": "Catchball: is it feasible?", "icon": "sequence", "with": 2},
        {"label": "Agreed from field failures", "icon": "check", "with": "example"}]},
    "p06": {"type": "icons", "items": [
        {"label": "Problem, scope, owner", "icon": "clipboard", "with": 0},
        {"label": "More inspection", "sub": "Rarely a breakthrough", "icon": "search", "tone": "bad", "with": 1},
        {"label": "Impact vs effort", "icon": "scale", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Scan the part barcode", "icon": "barcode", "with": "example"},
            {"label": "Check against the BOM", "icon": "clipboard", "with": "example"},
            {"label": "Wrong part? Blocked", "icon": "lock", "tone": "good", "with": "example"}]}},
    "p07": {"type": "versus", "items": [
        {"label": "Lagging", "sub": "Yield, returns, delivery", "icon": "chartUp", "with": 0},
        {"label": "Leading", "sub": "Audits, setups, training", "icon": "search", "with": 1}],
        "then": {"type": "stat", "value": 98, "suffix": "%", "icon": "check", "label": "pass first time",
                 "unit": "First-pass yield on Arjun's line", "with": "example"}},
    "p08": {"type": "matrix", "prefix": "check", "cols": ["Wrong parts", "Yield", "Energy"],
            "note": "Score the link, not the importance", "items": [
        {"label": "Interlock", "cells": [3, 3, None], "with": "example"},
        {"label": "SMED pilot", "cells": [None, None, 3], "with": "example"}]},
    "p09": {"type": "icons", "items": [
        {"label": "Responsible", "icon": "wrench", "with": 2},
        {"label": "Accountable", "sub": "One owner", "icon": "person", "tone": "good", "with": 0},
        {"label": "Consulted", "icon": "search", "with": 2},
        {"label": "Informed", "icon": "clipboard", "with": 2}]},
    "p10": {"type": "steps", "items": [
        {"label": "Evidence", "with": 0}, {"label": "Scope, baseline", "with": 1},
        {"label": "Objectives", "with": 1}, {"label": "Projects + KPI", "with": 2},
        {"label": "Links, owners", "with": 3}, {"label": "Review rhythm", "with": 3}]},
    "p11": {"type": "compare", "before": {"label": "Today", "value": 90}, "after": {"label": "This year", "value": 98},
            "suffix": "%", "unit": "on-time delivery", "note": "Planning owns it", "with": 0,
            "then": {"type": "icons", "with": "example", "items": [
                {"label": "Readiness dashboard", "sub": "Delivery", "icon": "chartUp", "with": "example"},
                {"label": "Barcode interlock", "sub": "Yield to 99%", "icon": "barcode", "with": "example"},
                {"label": "SMED pilot", "sub": "Changeover 50 → 20 min", "icon": "clock", "with": "example"}]}},
    "p12": {"type": "timeline", "items": [
        {"label": "Exceptions, milestones", "sub": "Daily / weekly", "icon": "calendar", "with": 1},
        {"label": "KPI trends, risks", "sub": "Monthly", "icon": "chartUp", "with": 2},
        {"label": "Still on strategy?", "sub": "Quarterly", "icon": "search", "with": 3}]},
    "p13": {"type": "icons", "items": [
        {"label": "Few outcomes, clear owners", "icon": "person", "tone": "good", "with": 0},
        {"label": "Check links + resources", "icon": "check", "tone": "good", "with": 1},
        {"label": "Everything 'strong'", "icon": "cross", "tone": "bad", "with": 2},
        {"label": "Finished ≠ delivered", "icon": "warning", "tone": "bad", "with": 3}]},
    "p14": {"type": "compare", "before": {"label": "Before", "value": 2}, "after": {"label": "After", "value": 1.2},
            "decimals": 1, "suffix": "%", "unit": "defect rate", "note": "A 40% relative drop · 6-month payback", "with": "example"},
    "p15": {"type": "timeline", "items": [
        {"label": "Baselines, draft matrix", "sub": "Days 1–30", "icon": "clipboard", "with": 0},
        {"label": "Catchball, projects, owners", "sub": "31–60", "icon": "person", "with": 1},
        {"label": "Check links, review, audit", "sub": "61–90", "icon": "search", "with": 2}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "Which of these belongs in the KPIs / targets dimension, not the breakthrough objectives?",
        "options": ["Become world-class in product quality", "Raise first-pass yield to 99% this year", "Delight every customer"],
        "correct": 1,
        "explanation": "A target is measurable, with a number and a date. The others are directional objectives, "
                       "not measures.",
        "q_script": "سؤال سريع. أنهي واحد من دول مكانه في الـ KPI والمستهدفات, مش في أهداف الطفرة? خدوا كام "
                    "ثانية.",
        "a_script": "نرفع السليم من أول مرة لتسعة وتسعين في المية السنة دي. المستهدف فيه رقم وتاريخ. التانيين "
                    "اتجاهات, مش مقاييس.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "A plant's annual on-time delivery goal has no project linked to it. What should the team "
                    "do FIRST?",
        "options": ["Mark a strong link to the nearest project", "Find or launch a project that can move delivery — or rethink the goal",
                    "Leave it; the KPI will improve on its own"],
        "correct": 1,
        "explanation": "A goal with no supporting project is a gap. Close it with real work, or revise the goal; "
                       "never fill the box with a link that has no mechanism.",
        "q_script": "كمان واحد, والمرة دي موقف. مصنع هدف التسليم السنوي بتاعه مفيش مشروع مربوط بيه. الفريق "
                    "يعمل إيه الأول? فكروا.",
        "a_script": "يلاقي أو يبدأ مشروع يقدر يحرك التسليم فعلا, أو يراجع الهدف. رسم رابط من غير آلية حقيقية "
                    "بيخبي الفجوة بس.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
