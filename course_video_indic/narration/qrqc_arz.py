"""qrqc in Egyptian Arabic, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Egyptian Arabic neural female voice (ar-EG-SalmaNeural).

  bash tools/build_hindi.sh qrqc_arz --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "qr_arz"
NAME = "qrqc_arz"
LANG = "arz"
VOICE = "ar-EG-SalmaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Egyptian Arabic script for the voice. Longest first.
SPOKEN = {
    "Root Cause Analysis": "روت كوز أناليسيس",
    "QRQC": "كيو آر كيو سي",
    "FMEA": "إف إم إي إيه",
    "5W2H": "خمسة دبليو اثنين إتش",
    "MES": "إم إي إس",
    "SKU": "إس كيه يو",
    "SOP": "إس أو بي",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "الساعة عشرة. الكاميرات بتبدأ تفشل في اختبار الفوكس. حد بيعمل ريست للتستر, والخط يكمل. "
    "الضهر, وردية كاملة كاميرات مشكوك فيها رايحة المخزن. حصلت معاكم قبل كده? في الدرس ده "
    "هتتعلموا QRQC, الرد السريع على الجودة. هتشوفوا إزاي تتصرفوا في دقايق, تحموا العميل, "
    "وتلاقوا السبب. هنتابع فرحان, مسؤول جودة في مصنع كاميرات."
)
OUTRO_SCRIPT = (
    "يبقى, تلات حاجات تفتكروها. اتصرفوا بسرعة, بس بدليل. احجزوا الأول, وطابقوا كل وحدة مشكوك "
    "فيها. واقفلوا المشكلة بس لما الحل يثبت في الإنتاج. ودي مهمتكم الأسبوع ده. اكتبوا أول "
    "تلاتين دقيقة من خطة ردكم على عيب حرج. شغل عظيم إنكم خلصتوا الدرس ده. الجاي, هتتعمقوا في "
    "الـ Root Cause Analysis."
)

# Each page: title, 2-5 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What QRQC Is",
        "points": [("Detect it and make it visible", "بتكشفوها"),
                   ("Contain it to protect the customer", "بتحجزوها"),
                   ("Find the cause with facts, prove the fix", "وبعدين بتلاقوا السبب"),
                   ("Speed never replaces evidence", "السرعة مهمة")],
        "example": "Line 4: QRQC starts by isolating the work order — not by resetting the tester.",
        "example_cue": "على خط أربعة عند فرحان",
        "script": "الفكرة الأساسية. QRQC يعني الرد السريع على الجودة. طريقة منضبطة للتصرف مع المشكلة. "
                  "بتكشفوها وتخلوها باينة. بتحجزوها, علشان تحموا العميل. وبعدين بتلاقوا السبب بحقايق, "
                  "وتثبتوا إن الحل شغال. السرعة مهمة, بس عمرها ما تغني عن الدليل. على خط أربعة عند فرحان, "
                  "QRQC بيبدأ بعزل أمر الشغل. مش بريست التستر. طب إيه اللي ورا الطريقة دي?",
    },
    {
        "key": "p02", "num": 2, "title": "Core Principles",
        "points": [("Real place, real parts", "روحوا المكان الحقيقي"),
                   ("Verified facts, never blame", "استخدموا حقايق متأكدة"),
                   ("React at once to customer or safety risk", "اتصرفوا فورًا"),
                   ("Containment ≠ permanent fix", "وافصلوا الحجز المؤقت")],
        "example": "Farhan's huddle starts with the failed camera on the table, next to its records.",
        "example_cue": "اجتماع فرحان بيبدأ",
        "script": "QRQC طلع من جودة موردين العربيات. قايم على كام مبدأ. روحوا المكان الحقيقي, وبصوا للقطع "
                  "الحقيقية. استخدموا حقايق متأكدة, مش آراء ولا لوم. اتصرفوا فورًا لأي خطر على العميل أو "
                  "السلامة. وافصلوا الحجز المؤقت عن الحل الدايم. اجتماع فرحان بيبدأ بالكاميرا البايظة على "
                  "الترابيزة, جنب سجلاتها. هتحطوا إيه على ترابيزتكم?",
    },
    {
        "key": "p03", "num": 3, "title": "Three Escalation Levels",
        "points": [("Level 1: line or shift reacts", "في المستوى الأول"),
                   ("Level 2: cross-functional team", "في المستوى التاني"),
                   ("Level 3: plant leaders, customer", "في المستوى التالت"),
                   ("Escalate at once: safety, repeat escape", "صعّدوا فورًا")],
        "example": "Your site sets the escalation timings, based on risk.",
        "example_cue": "موقعكم بيحدد التوقيتات",
        "script": "نظام QRQC الكويس تلات مستويات. في المستوى الأول, الخط أو الوردية يكشف المشكلة, يوقف أو "
                  "يفصل, ويسجل الدليل. في المستوى التاني, فريق من أقسام مختلفة يحقق ويتصرف. في المستوى "
                  "التالت, الإدارة تزود الموارد, أو تكلم العميل. صعّدوا فورًا للسلامة, أو هروب متكرر. "
                  "موقعكم بيحدد التوقيتات, حسب الخطر. طب إيه اللي يحصل أول دقايق?",
    },
    {
        "key": "p04", "num": 4, "title": "The First 30 Minutes",
        "points": [("0–5 min: detect, find station & lot, isolate", "في أول خمس دقايق"),
                   ("Then: tell lead & Quality, keep samples", "بعدها, بلغوا مشرف الوردية"),
                   ("Then: find the last known good point", "وبعدين لاقوا آخر نقطة سليمة"),
                   ("By 30 min: quarantine, record, assign", "على تلاتين دقيقة")],
        "example": "Never restart a critical process on a verbal okay.",
        "example_cue": "ما تشغلوا عملية حرجة",
        "script": "أول نص ساعة بتحدد الباقي. في أول خمس دقايق, اكشفوها, حددوا المحطة واللوط, ووقفوا أو "
                  "اعزلوا السريان. بعدها, بلغوا مشرف الوردية والجودة, وخلوا عينات بايظة وسليمة. وبعدين "
                  "لاقوا آخر نقطة سليمة معروفة. على تلاتين دقيقة, احجزوا المشكوك فيه, وسجلوا الكميات "
                  "والمسؤولين. وعمركم ما تشغلوا عملية حرجة بكلمة شفوية. أول تليفون لمين?",
    },
    {
        "key": "p05", "num": 5, "title": "5W2H: Define the Problem",
        "points": [("What, where, when, who", "إيه اللي فشل, فين"),
                   ("How detected, how many", "اتكشف إزاي"),
                   ("Confirmed rejects vs suspect population", "افصلوا المرفوض المؤكد")],
        "example": "Line 4: 24 of 800 cameras failed focus between 10:00 and noon, right after a lens "
                   "fixture changeover.",
        "example_cue": "على خط أربعة, أربعة وعشرين",
        "script": "بيان مشكلة واضح يمنعكم تجروا ورا الحاجة الغلط. استخدموا 5W2H. إيه اللي فشل, فين, إمتى, "
                  "مين شافه, اتكشف إزاي, وكام. افصلوا المرفوض المؤكد عن المشكوك فيه. ده بيان فرحان. على خط "
                  "أربعة, أربعة وعشرين من تمنمية كاميرا فشلوا في الفوكس الصبح ده. بدأت بعد تغيير تثبيتة "
                  "العدسة على طول. لاحظوا إنها بتشاور على حاجة. بس الأول, والوحدات المشكوك فيها?",
    },
    {
        "key": "p06", "num": 6, "title": "Containment & Reconciliation",
        "points": [("Find the suspect scope", "حددوا نطاق المشكوك فيه"),
                   ("Hold it: physically and in the system", "احجزوا المخزون ده"),
                   ("Screen based on risk", "افحصوه حسب الخطر"),
                   ("Reconcile every unit", "وبعدين طابقوا كل وحدة")],
        "example": "2,000 suspect cameras: screened good + failed + waiting must add up exactly. No unit may "
                   "disappear.",
        "example_cue": "فرحان كان عنده ألفين",
        "script": "الحجز حاجز, مش علاج. حددوا نطاق المشكوك فيه بالرقم المسلسل وأمر الشغل والوردية. احجزوا "
                  "المخزون ده, فعليًا وعلى السيستم. افحصوه حسب الخطر. وبعدين طابقوا كل وحدة. فرحان كان عنده "
                  "ألفين كاميرا مشكوك فيها. أغلبها طلع سليم, شوية فشلوا, والباقي لسه مستني. الأرقام لازم "
                  "تتطابق بالظبط. مفيش وحدة تختفي كده. طب الفريق بيتابع ده كله فين?",
    },
    {
        "key": "p07", "num": 7, "title": "The QRQC Board & Huddle",
        "points": [("Risk, containment, cause, action, owner, date", "كل مشكلة بتبين"),
                   ("Red open · amber verifying · green proven", "الأحمر للمفتوح"),
                   ("Bring real samples and trend charts", "هاتوا العينات الحقيقية"),
                   ("Nothing 'done' without proof", "وخلوا بالكم من اجتماعات التمثيل")],
        "example": "Farhan's 15-minute huddle: new problems, then containment, then actions and escalations.",
        "example_cue": "فرحان بيعمل اجتماع ربع ساعة",
        "script": "لوحة QRQC هي غرفة التحكم. كل مشكلة بتبين الخطر والحجز والسبب والإجراء والمسؤول والميعاد. "
                  "الأحمر للمفتوح, والأصفر للتحقق, والأخضر بس للقفل المثبت. فرحان بيعمل اجتماع ربع ساعة عند "
                  "اللوحة كل وردية. الجديد الأول, والحجز, وبعدين الإجراءات والتصعيد. هاتوا العينات الحقيقية "
                  "ورسوم الاتجاه. وخلوا بالكم من اجتماعات التمثيل. حاجة خلصت من غير دليل?",
    },
    {
        "key": "p08", "num": 8, "title": "Root Cause with Evidence",
        "points": [("Five whys = a hypothesis, not proof", "سلسلة الخمس ليه"),
                   ("Reproduce the failure safely", "كرروا الفشل"),
                   ("Brainstorm across the 6M", "فكروا في أسباب من"),
                   ("Happened · escaped · system allowed", "دوروا على تلات أسباب")],
        "example": "A fishbone alone isn't enough: each competing idea has to be tested.",
        "example_cue": "وبعدين اختبروا الأفكار المتنافسة",
        "script": "دلوقتي لاقوا السبب الجذري, بدليل. سلسلة الخمس ليه فرضية, مش إثبات. كرروا الفشل بأمان لو "
                  "تقدروا. فكروا في أسباب من الناس والمكنة والطريقة والخامة والقياس والبيئة. وبعدين اختبروا "
                  "الأفكار المتنافسة. دوروا على تلات أسباب. ليه حصل, ليه هرب, وإيه في النظام سمح بالاتنين. "
                  "شايفين ليه عضمة السمكة لوحدها مش كفاية?",
    },
    {
        "key": "p09", "num": 9, "title": "Corrective Action & Change Control",
        "points": [("Fix how it happened and how it escaped", "عالجوا الاتنين"),
                   ("Engineered controls over reminders", "فضلوا الضوابط الهندسية"),
                   ("Check cycle time, safety, false rejects", "شوفوا الأثر"),
                   ("Update FMEA, SOP, training", "وبعدين حدثوا الـ FMEA")],
        "example": "A verbal 'check the fixture' became a scan: each fixture linked to its approved recipe.",
        "example_cue": "على خط فرحان",
        "script": "دلوقتي صلحوا كل سبب متأكد منه. عالجوا الاتنين, إزاي حصل, وإزاي هرب. فضلوا الضوابط "
                  "الهندسية, زي تثبيتات بمفتاح وقفل بالسكان, عن التذكير. شوفوا الأثر على وقت الدورة "
                  "والسلامة والرفض الغلط. وبعدين حدثوا الـ FMEA والـ SOP والتدريب. على خط فرحان, تعليمة "
                  "شفوية بفحص التثبيتة بقت سكان. كل تثبيتة دلوقتي مربوطة بوصفتها المعتمدة. طب تقفلوها إمتى?",
    },
    {
        "key": "p10", "num": 10, "title": "Closure Criteria",
        "points": [("Installed ≠ proven", "تركيب الحل"),
                   ("Challenge: good, bad, borderline parts", "اختبروه بقطع سليمة معروفة"),
                   ("Across shifts, models, changeovers", "شوفوه على الورديات"),
                   ("Every suspect unit decided, then sign-off", "اتأكدوا إن كل وحدة مشكوك فيها")],
        "example": "Farhan's rule: ten production days with no repeat before the board turns green.",
        "example_cue": "فرحان بيستنى عشر",
        "script": "ده الفخ. تركيب الحل مش زي إثباته. علشان تقفلوا, اختبروه بقطع سليمة معروفة, وبايظة "
                  "معروفة, وعلى الحدود. شوفوه على الورديات والموديلات والتغييرات. تابعوا التكرار والإنتاجية "
                  "لفترة محددة. اتأكدوا إن كل وحدة مشكوك فيها ليها قرار. وبعدين الجودة والمسؤول يوقعوا. "
                  "فرحان بيستنى عشر أيام إنتاج من غير تكرار. ساعتها بس اللوحة تخضر. طب تقيسوا ده كله إزاي?",
    },
    {
        "key": "p11", "num": 11, "title": "QRQC KPIs",
        "points": [("Response time: detection → containment", "زمن الرد"),
                   ("Containment coverage %", "تغطية الحجز هي"),
                   ("First pass yield and defect rate", "تابعوا إنتاجية أول مرة"),
                   ("On-time action closure", "وقيسوا قفل الإجراءات")],
        "example": "95% of suspect units found = not done: 5% are still out there.",
        "example_cue": "لو لقيتوا",
        "script": "استخدموا مجموعة مقاييس متوازنة. زمن الرد من الكشف لأول حجز فعال. تغطية الحجز هي نسبة "
                  "الوحدات المشكوك فيها اللي اتعرف مكانها. تابعوا إنتاجية أول مرة ومعدل العيوب. وقيسوا قفل "
                  "الإجراءات في ميعادها. ودي دقيقة. لو لقيتوا خمسة وتسعين في المية من المشكوك فيه, لسه "
                  "ماخلصتوش. خمسة في المية لسه برة. جاهزين لحالة فرحان?",
    },
    {
        "key": "p12", "num": 12, "title": "Case Study: Focus Failure",
        "points": [("24 of 800 fail focus vs < 0.5% normal", "بعد التغيير"),
                   ("Hold work order + output since last good setup", "فرحان حجز أمر الشغل"),
                   ("Compare fixture, recipe, focus trend", "الفريق قارن"),
                   ("Test the recipe hypothesis", "فرضيتهم كانت")],
        "example": "The wrong focus recipe reproduced the failure on controlled samples. Only then was it "
                   "called the cause.",
        "example_cue": "فاختبروها",
        "script": "دي القصة كاملة. بعد التغيير, أربعة وعشرين من تمنمية كاميرا فشلوا في الفوكس. المعدل "
                  "العادي كان أقل من نص في المية. فرحان حجز أمر الشغل, وكل حاجة من آخر ضبط سليم. الفريق "
                  "قارن سجلات التثبيتات ونسخ الوصفات واتجاهات الفوكس. فرضيتهم كانت وصفة فوكس غلط. فاختبروها "
                  "على عينات محكومة, وكررت الفشل. ساعتها بس سموها السبب. فريقكم كان هيستنى?",
    },
    {
        "key": "p13", "num": 13, "title": "Case Study: Label Mismatch",
        "points": [("Carton label ≠ device inside", "كرتونة جهاز تسجيل فيديو"),
                   ("Hold the pallet, match every serial", "الفريق حجز البالتة"),
                   ("Trace scans and printer jobs", "وبعدين تتبعوا"),
                   ("Force serial-to-SKU match, log bypasses", "فالحل فرض")],
        "example": "Root cause: the MES match was switched off during a printer fault, and nobody logged it.",
        "example_cue": "كانت اتقفلت وقت عطل",
        "script": "ودي حالة تانية, من التغليف. كرتونة جهاز تسجيل فيديو عليها SKU غلط. المنتج جوه شغال تمام. "
                  "بس العميل برضه هيستلم حاجة غلط. الفريق حجز البالتة, وطابق كل رقم مسلسل بالليبل بتاعه. "
                  "وبعدين تتبعوا السكان وأوامر الطباعة. مطابقة الـ MES كانت اتقفلت وقت عطل في الطابعة. محدش "
                  "سجل ده. فالحل فرض مطابقة الرقم المسلسل بالـ SKU قبل الطباعة, وسجل كل تخطي. كنتوا هتدوروا "
                  "هناك?",
    },
    {
        "key": "p14", "num": 14, "title": "90-Day Deployment",
        "points": [("Pilot one high-risk area first", "ابدأوا بمنطقة تجربة واحدة"),
                   ("Days 1–30: triggers, levels, board", "أول تلاتين يوم"),
                   ("Days 31–60: train leaders, run huddles", "التلاتين التانية"),
                   ("Days 61–90: audit, link to FMEA, expand", "آخر تلاتين")],
        "example": "Roll out QRQC like an operating system, not a standalone form.",
        "example_cue": "طبقوا الـ QRQC كنظام تشغيل",
        "script": "طبقوا الـ QRQC كنظام تشغيل, مش استمارة منفصلة. ابدأوا بمنطقة تجربة واحدة عالية الخطر, "
                  "وثبتوا الطريقة. أول تلاتين يوم, حددوا المحفزات والمستويات واللوحة. التلاتين التانية, "
                  "دربوا قادة الخطوط وشغلوا الاجتماعات. آخر تلاتين, راجعوا الإجراءات, اربطوها بالـ FMEA, "
                  "ووسعوا لخطوط تانية. مين مسؤول عن إيه?",
    },
    {
        "key": "p15", "num": 15, "title": "The Issue Record & Roles",
        "points": [("Plant head sponsors", "مدير المصنع هو الراعي"),
                   ("Quality owns the method", "الجودة صاحبة الطريقة"),
                   ("Production owns the reaction", "الإنتاج صاحب"),
                   ("Engineering owns the technical fixes", "والهندسة صاحبة"),
                   ("One record for every issue", "خلوا سجل واحد")],
        "example": "The test: could someone rebuild the whole event from your record alone?",
        "example_cue": "حد يقدر يعيد",
        "script": "مدير المصنع هو الراعي. الجودة صاحبة الطريقة. الإنتاج صاحب رد الفعل الفوري. والهندسة "
                  "صاحبة الحلول الفنية. خلوا سجل واحد لكل مشكلة. فيه المشكلة والصور وفترة الشك. وفيه الحجز "
                  "والمطابقة, والأسباب والإجراءات والإثبات. ودي الاختبار. حد يقدر يعيد بناء الحدث كله من "
                  "سجلكم بس? اتصرفوا بسرعة, بس اقفلوا دايمًا بدليل.",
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
        "q_script": "سؤال سريع. ألف وتسعمية من ألفين وحدة مشكوك فيها اتلقوا واتفحصوا. الحجز خلص? خدوا كام "
                    "ثانية.",
        "a_script": "لأ. لسه مية وحدة مشكوك فيها مش معروف مكانها. الحجز يخلص بس لما كل وحدة تتلاقى.",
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
        "q_script": "كمان سؤال, والمرة دي موقف. فشل الفوكس بيزيد بعد تغيير تثبيتة على طول. حد بيعمل ريست "
                    "للتستر, ويعدي. إيه اللي لازم يحصل الأول? فكروا.",
        "a_script": "اعزلوا كل وحدة من آخر ضبط سليم, وسجلوا الدليل. وبعدين حققوا. ريست التستر بيخبي المشكلة "
                    "بس.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
