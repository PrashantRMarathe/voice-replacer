"""zero_defects in Egyptian Arabic, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Egyptian Arabic neural female voice (ar-EG-SalmaNeural).

  bash tools/build_hindi.sh zero_defects_arz --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "zd_arz"
NAME = "zero_defects_arz"
LANG = "arz"
VOICE = "ar-EG-SalmaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Egyptian Arabic script for the voice. Longest first.
SPOKEN = {
    "Zero Defects": "زيرو ديفكتس",
    "Poka Yoke": "بوكا يوكي",
    "Crosby": "كروسبي",
    "Jidoka": "جيدوكا",
    "Andon": "أندون",
    "PFMEA": "بي إف إم إي إيه",
    "DPMO": "دي بي إم أو",
    "Cpk": "سي بي كيه",
    "PPM": "بي بي إم",
    "FPY": "إف بي واي",
    "SOP": "إس أو بي",
    "SKU": "إس كيه يو",
    "Cp": "سي بي",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "كونكتور واحد متركب غلط. عدّى من كل الفحص بالعين. وبعدين أربعمية تليفون رجعوا للتصليح. "
    "حصلت معاكم? في الدرس ده هتتعلموا Zero Defects. هتشوفوا إزاي تقيسوا الجودة بأمانة, وإزاي "
    "تخلوا غلط زي ده مستحيل. هنتابع بريا, مهندسة خط تجميع موبايلات, وهي بتعمل كده بالظبط."
)
OUTRO_SCRIPT = (
    "يبقى, تلات حاجات افتكروها. امنعوا العيوب, ماتكتفوش بفحصها. قيسوا بأمانة, بتعريفات واضحة. "
    "ولما حاجة تفشل, صلحوا النظام, مش الشخص. ودي مهمتكم الأسبوع ده. اختاروا عيب واحد بيرجع "
    "على خطكم, واسألوا إزاي تخلوه مستحيل. شغل عظيم إنكم خلصتوا الدرس ده, والكورس كله, من "
    "الألف للياء. يلا اعملوا تحسين واحد على خطكم."
)

# Each page: title, 2-5 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "Meaning & Philosophy",
        "points": [("Every defect is preventable", "بيعتبر كل عيب ممكن نمنعه"),
                   ("Right the first time", "هدفكم كل وحدة"),
                   ("Design and control the process", "بتصميم العملية والتحكم"),
                   ("A discipline, not a promise", "دي انضباط")],
        "example": "Priya's line: a station now confirms the connector is seated before electrical test.",
        "example_cue": "على خط بريا",
        "script": "الفكرة الأساسية. Zero Defects بيعتبر كل عيب ممكن نمنعه, مش تكلفة عادية للشغل. هدفكم كل "
                  "وحدة تطلع صح من أول مرة. إزاي? بتصميم العملية والتحكم فيها كويس. دي انضباط, مش وعد إن "
                  "مفيش حاجة هتغلط. على خط بريا, محطة بتتأكد إن الكونكتور راكب قبل الاختبار الكهربا. طب "
                  "الفكرة دي جت منين?",
    },
    {
        "key": "p02", "num": 2, "title": "History & Business Value",
        "points": [("Crosby, 1960s: quality = meeting requirements", "Crosby شهّر"),
                   ("Lean adds built-in quality & mistake-proofing", "اللين الحديث زوّد"),
                   ("Fix the system, not the person", "صلحوا النظام"),
                   ("Leaders remove barriers; operators stop & react", "القادة بيشيلوا العوائق")],
        "example": "To win leaders' support, you need to show the money.",
        "example_cue": "بس علشان تكسبوا الدعم",
        "script": "Crosby شهّر Zero Defects في الستينات. تعريفه بسيط. الجودة يعني تحققوا متطلبات واضحة. "
                  "اللين الحديث زوّد الجودة المدمجة, والشغل القياسي, ومنع الغلط. التحول المهم. لما يحصل "
                  "عيب, صلحوا النظام, ماتلوموش الشخص. القادة بيشيلوا العوائق, والعمال متوثق فيهم يوقفوا "
                  "ويتصرفوا. بس علشان تكسبوا الدعم ده, لازم توروا الفلوس.",
    },
    {
        "key": "p03", "num": 3, "title": "Cost of Poor Quality",
        "points": [("Internal failure: scrap, rework, retest", "الأعطال الداخلية زي"),
                   ("External failure: warranty, returns", "الأعطال الخارجية زي"),
                   ("Hidden: delays, handling, lost capacity", "وبعدين التكاليف المستخبية"),
                   ("Prevention costs far less", "المنع أرخص بكتير")],
        "example": "Priya's line: 400 reworked phones = ₹32,000 of direct rework — before a single late "
                   "shipment.",
        "example_cue": "الشهر اللي فات, خط بريا",
        "script": "الجودة الوحشة بتكلف أكتر ما تتخيلوا. الأعطال الداخلية زي الخردة والتصليح وإعادة "
                  "الاختبار. الأعطال الخارجية زي الضمان والمرتجعات. وبعدين التكاليف المستخبية, زي التأخير "
                  "والنقل الزيادة والطاقة الإنتاجية الضايعة. الشهر اللي فات, خط بريا صلّح أربعمية تليفون. "
                  "يعني اتنين وتلاتين ألف روبية تصليح مباشر, قبل أي شحنة متأخرة. المنع أرخص بكتير. طب "
                  "الجودة بتضيع فين?",
    },
    {
        "key": "p04", "num": 4, "title": "FTR, FPY & RTY",
        "points": [("First Time Right: no correction at all", "صح من أول مرة يعني"),
                   ("First Pass Yield: pass a step first time", "عائد أول مرور هو"),
                   ("Rolled Throughput Yield: multiply every step", "العائد التراكمي بيضرب")],
        "example": "Three stages at 98% each give only about 94% together.",
        "example_cue": "تلات مراحل كل واحدة تمانية وتسعين",
        "script": "ابدأوا بتلات مقاييس. صح من أول مرة يعني المتطلبات تتحقق من غير تصليح. عائد أول مرور هو "
                  "نسبة الوحدات اللي بتعدي الخطوة من أول مرة. العائد التراكمي بيضرب عوائد كل الخطوات. هنا "
                  "الفخ. تلات مراحل كل واحدة تمانية وتسعين في المية شكلها حلو. مع بعض حوالي أربعة وتسعين في "
                  "المية بس. أنهي خطوة عندكم بتنزّل الإجمالي في السر?",
    },
    {
        "key": "p05", "num": 5, "title": "PPM, DPMO & Targets",
        "points": [("PPM: defective units per million", "PPM بيعد"),
                   ("DPMO: defects per million opportunities", "DPMO بيعد"),
                   ("Report sample size and scope", "دايمًا قولوا حجم العينة"),
                   ("Never compare PPM with DPMO", "وأبدًا ماتقارنوش")],
        "example": "Priya found 25 bad phones in 50,000 = 500 PPM.",
        "example_cue": "بريا لقت خمسة وعشرين",
        "script": "نسب العيوب محتاجة مقام دقيق. PPM بيعد الوحدات المعيبة في المليون. DPMO بيعد العيوب في "
                  "المليون فرصة. فلازم تحددوا الفرص في كل وحدة الأول. بريا لقت خمسة وعشرين تليفون بايظ في "
                  "خمسين ألف. يعني خمسمية PPM. دايمًا قولوا حجم العينة والنطاق. وأبدًا ماتقارنوش PPM بـ "
                  "DPMO. طب إزاي تمنعوا العيوب تتعمل أصلًا?",
    },
    {
        "key": "p06", "num": 6, "title": "Quality at Source",
        "points": [("Every operation owns its output", "كل عملية مسؤولة"),
                   ("Next station = your customer", "اعتبروا المحطة الجاية"),
                   ("Check inputs and setup, follow the SOP", "شيكوا على المدخلات"),
                   ("Wrong? Stop, segregate, escalate", "لو حاجة شكلها غلط")],
        "example": "Set-top box line: operators check the thermal pad and screw torque before a unit moves "
                   "on.",
        "example_cue": "على خط الريسيفر",
        "script": "الجودة من المصدر يعني كل عملية مسؤولة عن ناتجها. اعتبروا المحطة الجاية زبونكم. شيكوا على "
                  "المدخلات والضبط الأول, وبعدين امشوا بالـ SOP الحالي. لو حاجة شكلها غلط, وقفوا وافصلوها "
                  "وبلغوا. ماتعدوهاش. على خط الريسيفر جنبهم, العمال بيشيكوا الباد الحراري وعزم المسامير قبل "
                  "ما الوحدة تتحرك. الفحص بعدين مايلحقش عملية مش مستقرة. بس لو الناس غلطت برضه?",
    },
    {
        "key": "p07", "num": 7, "title": "Poka Yoke",
        "points": [("Poka Yoke = mistake-proofing", "يعني منع الغلط"),
                   ("Make errors impossible, or catch them", "أشكال وأقفال وحساسات"),
                   ("Prevention beats a warning label", "المنع أحسن من ورقة تحذير"),
                   ("Challenge with good & bad samples", "اختبروا كل جهاز")],
        "example": "Priya's battery-connector fixture only fits one way; the phone can't move on until the "
                   "check is recorded.",
        "example_cue": "بريا ركبت فكسشر",
        "script": "هنا ييجي Poka Yoke. يعني منع الغلط. أشكال وأقفال وحساسات يا تخلي الغلط مستحيل, يا تمسكه "
                  "فورًا. المنع أحسن من ورقة تحذير, لأن التحذير بيعتمد على الذاكرة. بريا ركبت فكسشر "
                  "لكونكتور البطارية بيدخل بطريقة واحدة بس. التليفون مايتحركش غير لما الفحص يتسجل. اختبروا "
                  "كل جهاز بعينات سليمة وبايظة, كل وردية. طب لو حاجة غلطت برضه?",
    },
    {
        "key": "p08", "num": 8, "title": "Jidoka, Andon & Response",
        "points": [("Jidoka: the process stops itself", "Jidoka يعني"),
                   ("Andon makes the problem visible", "إشارة Andon"),
                   ("Clear stop criteria, a named owner", "محتاجين شروط وقوف واضحة"),
                   ("Restart only when the cause is controlled", "وترجعوا تشتغلوا بس لما")],
        "example": "An audio tester flags repeated channel imbalance: the line stops and suspect units are "
                   "held.",
        "example_cue": "تخيلوا جهاز اختبار صوت",
        "script": "Jidoka يعني العملية تكتشف المشكلة وتوقف نفسها. إشارة Andon بتبين المشكلة, فالناس الصح "
                  "تتحرك بسرعة. محتاجين شروط وقوف واضحة, ومسؤول باسمه لكل نداء Andon. تخيلوا جهاز اختبار "
                  "صوت بيبلغ عن خلل متكرر في توازن القنوات. الخط بيقف, والوحدات المشكوك فيها تتحجز. الفكسشر "
                  "بيتفحص, وترجعوا تشتغلوا بس لما السبب يتسيطر عليه. الوقوف مش فشل. تخبية المشكلة هي الفشل.",
    },
    {
        "key": "p09", "num": 9, "title": "Standard Work & Audits",
        "points": [("Standard work: best, safest method", "بالشغل القياسي"),
                   ("Verify the first unit after changeover", "وشيكوا على أول وحدة"),
                   ("Layered audits confirm controls", "وبعدين مراجعات العملية المتدرجة"),
                   ("Audit controls, not paperwork", "راجعوا التحكمات")],
        "example": "Firmware release needs the approved image, a recipe match and a checksum.",
        "example_cue": "في محطة السوفتوير",
        "script": "طب إزاي تخلوا النتايج الحلوة ثابتة? بالشغل القياسي. ده أحسن وآمن طريقة حالية, بالفحوص "
                  "والضبط والتتبع. خلوه باين, وشيكوا على أول وحدة بعد كل تغيير موديل. وبعدين مراجعات "
                  "العملية المتدرجة بتأكد إن التحكمات المهمة لسه شغالة. راجعوا التحكمات, مش الورق. في محطة "
                  "السوفتوير, الإفراج محتاج النسخة المعتمدة, وتطابق الوصفة, والتشيكسم. بس العملية نفسها "
                  "مستقرة قد إيه?",
    },
    {
        "key": "p10", "num": 10, "title": "SPC & Process Capability",
        "points": [("SPC: normal variation vs real signals", "بيفرق بين التغير العادي"),
                   ("Cp: spread vs specification", "Cp بيقارن"),
                   ("Cpk: also checks centering", "Cpk كمان بيشوف"),
                   ("Only with a stable process & calibrated gauge", "الاتنين ليهم معنى بس")],
        "example": "Screw torque on Priya's line: tight, centered variation gives Cpk ≈ 1.33. That's "
                   "capable.",
        "example_cue": "خدوا عزم المسامير",
        "script": "التحكم الإحصائي في العملية بيجاوب. بيفرق بين التغير العادي والإشارات الحقيقية اللي "
                  "محتاجة تصرف. Cp بيقارن انتشار عمليتكم بالمواصفة. Cpk كمان بيشوف العملية متمركزة ولا لأ. "
                  "الاتنين ليهم معنى بس لو العملية مستقرة وجهاز القياس معاير. خدوا عزم المسامير على خط "
                  "بريا. بتغير ضيق ومتمركز, Cpk بيطلع حوالي واحد فاصلة تلاتة تلاتة. ده قادر. بس إزاي تشوفوا "
                  "المخاطر جاية?",
    },
    {
        "key": "p11", "num": 11, "title": "PFMEA & Control Plans",
        "points": [("PFMEA: how each step can fail, and why", "بيسأل كل خطوة"),
                   ("Control Plan turns it into real checks", "وبعدين خطة التحكم"),
                   ("Method · frequency · owner · reaction", "كل فحص ليه طريقة"),
                   ("Update both after real failures", "حدثوا الاتنين")],
        "example": "Missing insulation pad can cause a short → presence interlock + stop-and-hold rule.",
        "example_cue": "في جهاز صوت",
        "script": "بتستخدموا إف إم إي إيه للعملية. بيسأل كل خطوة ممكن تفشل إزاي, وليه, وإيه يمنعه أو يكشفه. "
                  "وبعدين خطة التحكم بتحول ده لفحوص حقيقية. كل فحص ليه طريقة, وتكرار, ومسؤول, ورد فعل. في "
                  "جهاز صوت, باد عازل ناقص ممكن يعمل قفلة. فالإف إم إي إيه يوصل لقفل يتأكد من وجوده وقاعدة "
                  "واضحة وقّف واحجز. حدثوا الاتنين كل ما عطل حقيقي يعلمكم.",
    },
    {
        "key": "p12", "num": 12, "title": "Root Cause Analysis",
        "points": [("Define the problem precisely", "بيبدأ بتحديد"),
                   ("Contain suspect stock first", "احجزوا المخزون المشكوك فيه"),
                   ("Facts, five whys, controlled tests", "وبعدين استخدموا حقايق"),
                   ("Why did it happen? Why wasn't it stopped?", "الحل لازم يجاوب")],
        "example": "Priya's team traced their charging failures to loose connector seating.",
        "example_cue": "فريق بريا وصل",
        "script": "والأعطال هتعلمكم, لو حفرتوا صح. تحليل السبب الجذري بيبدأ بتحديد المشكلة بدقة. احجزوا "
                  "المخزون المشكوك فيه الأول. وبعدين استخدموا حقايق, وخمس ليه, واختبارات مضبوطة, مش "
                  "افتراضات. الحل لازم يجاوب على سؤالين. العيب حصل ليه? وتحكماتنا ماوقفتوش ليه? فريق بريا "
                  "وصل إن أعطال الشحن سببها كونكتور مش راكب كويس. يلا نشوف عملوا إيه.",
    },
    {
        "key": "p13", "num": 13, "title": "Case Study: Mobile Phone",
        "points": [("1,200 of 40,000 failed: 3%", "ألف ومتين من أربعين"),
                   ("Data split by lot, fixture, station, shift", "الفريق قسّم البيانات"),
                   ("Keyed fixture + automatic seating check", "فجربوا فكسشر"),
                   ("FMEA and SOP updated", "حدثوا الإف إم إي إيه")],
        "example": "Failures fell to 0.5% — an 83% reduction.",
        "example_cue": "الأعطال نزلت لنص",
        "script": "دي حالة بريا. ألف ومتين من أربعين ألف تليفون فشلوا في أول اختبار شحن. يعني نسبة فشل "
                  "تلاتة في المية. الفريق قسّم البيانات حسب لوط الكونكتور, والفكسشر, والمحطة, والوردية. "
                  "النمط شاور على الفكسشر. فجربوا فكسشر بمفتاح مع فحص تركيب أوتوماتيك. الأعطال نزلت لنص في "
                  "المية. يعني تقليل تلاتة وتمانين في المية. وإيه اللي ثبته? حدثوا الإف إم إي إيه والـ SOP.",
    },
    {
        "key": "p14", "num": 14, "title": "Set-Top Box & Audio",
        "points": [("Same thinking, tailored controls", "بس فصّلوا التحكمات"),
                   ("Set-top box: firmware matched to SKU", "فطابقوا السوفتوير"),
                   ("Audio: keyed connectors, golden units", "الكونكتورات بمفتاح وفحص الوحدة المرجعية"),
                   ("Packing: serial matched to carton", "في التغليف")],
        "example": "Set-top box: firmware, power, labels. Audio: polarity, sealing, channel balance.",
        "example_cue": "عيوب الريسيفر غالبًا",
        "script": "نفس التفكير ينفع لكل عيلة منتجات. بس فصّلوا التحكمات. عيوب الريسيفر غالبًا في السوفتوير "
                  "والكهربا والليبلز. فطابقوا السوفتوير مع الـ SKU, وامنعوا التحميل الغلط. أجهزة الصوت "
                  "بتفشل في قطبية السماعة والإحكام وتوازن القنوات. الكونكتورات بمفتاح وفحص الوحدة المرجعية "
                  "بيحلوا ده. في التغليف, السيستم بيطابق كل سيريال بكرتونته. هتحموا إيه الأول عندكم?",
    },
    {
        "key": "p15", "num": 15, "title": "KPIs & 90-Day Roadmap",
        "points": [("Lagging: FPY, PPM, cost of poor quality", "تابعوا النتايج المتأخرة"),
                   ("Leading: challenge tests, audit scores", "وتابعوا كمان التحكمات السابقة"),
                   ("Days 1–30: baseline and contain", "في أول تلاتين يوم"),
                   ("Days 31–60: root causes, pilot Poka Yoke", "في التلاتين اللي بعدهم"),
                   ("Days 61–90: verify gains, deploy everywhere", "في آخر تلاتين")],
        "example": "Last 30 days: verify the gains and deploy them on every line.",
        "example_cue": "في آخر تلاتين",
        "script": "أخيرًا, خلوه من الإدارة اليومية. تابعوا النتايج المتأخرة, زي FPY و PPM وتكلفة الجودة "
                  "الوحشة. وتابعوا كمان التحكمات السابقة, زي اختبار الأقفال ودرجات المراجعات. خطة بسيطة "
                  "تسعين يوم. في أول تلاتين يوم, قيسوا واحجزوا. في التلاتين اللي بعدهم, لاقوا الأسباب "
                  "الجذرية وجربوا Poka Yoke. في آخر تلاتين, أكدوا المكاسب وعمموها على كل خط.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Every defect preventable", "icon": "shield", "with": 0},
        {"label": "Right the first time", "icon": "check", "tone": "good", "with": 1},
        {"label": "Design the process", "icon": "gear", "with": 2},
        {"label": "A discipline", "icon": "clipboard", "with": 3}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Connector seated?", "icon": "sensor", "with": "example"},
            {"label": "Then electrical test", "icon": "test", "tone": "good", "with": "example"}]}},
    "p02": {"type": "timeline", "items": [
        {"label": "Quality = meeting requirements", "sub": "Crosby, 1960s", "icon": "clipboard", "with": 0},
        {"label": "Built-in quality, mistake-proofing", "sub": "Modern Lean", "icon": "key", "with": 1},
        {"label": "Fix the system, not the person", "sub": "Today", "icon": "gear", "with": 2}]},
    "p03": {"type": "icons", "items": [
        {"label": "Internal", "sub": "Scrap, rework, retest", "icon": "trash", "tone": "bad", "with": 0},
        {"label": "External", "sub": "Warranty, returns", "icon": "box", "tone": "bad", "with": 1},
        {"label": "Hidden", "sub": "Delays, handling, capacity", "icon": "clock", "tone": "bad", "with": 2}],
        "then": {"type": "stat", "value": 32000, "prefix": "₹", "icon": "wrench", "label": "of direct rework",
                 "unit": "400 phones reworked in one month", "with": "example"}},
    "p04": {"type": "icons", "items": [
        {"label": "First Time Right", "sub": "No correction at all", "icon": "check", "with": 0},
        {"label": "First Pass Yield", "sub": "Pass a step first time", "icon": "test", "with": 1},
        {"label": "Rolled Throughput Yield", "sub": "Multiply every step", "icon": "sequence", "with": 2}],
        "then": {"type": "bars", "label": "", "note": "98% × 98% × 98% ≈ 94%", "suffix": "%", "with": "example", "items": [
            {"label": "Stage 1", "value": 98, "with": "example"},
            {"label": "Stage 2", "value": 98, "with": "example"},
            {"label": "Stage 3", "value": 98, "with": "example"},
            {"label": "Together", "value": 94, "tone": "bad", "with": "example"}]}},
    "p05": {"type": "versus", "items": [
        {"label": "PPM", "sub": "Defective units per million", "icon": "count", "with": 0},
        {"label": "DPMO", "sub": "Defects per million opportunities", "icon": "search", "with": 1}],
        "then": {"type": "stat", "value": 500, "suffix": " PPM", "icon": "count", "label": "25 bad phones in 50,000",
                 "unit": "Always report sample size and scope", "with": "example"}},
    "p06": {"type": "flow", "items": [
        {"label": "Own your output", "icon": "hand", "with": 0},
        {"label": "Next station = customer", "icon": "person", "with": 1},
        {"label": "Inputs, setup, SOP", "icon": "clipboard", "with": 2},
        {"label": "Stop, segregate, escalate", "icon": "warning", "tone": "bad", "with": 3}]},
    "p07": {"type": "ladder", "top": "STRONGEST", "bottom": "WEAKEST", "items": [
        {"label": "Make it impossible", "icon": "key", "with": 1},
        {"label": "Catch it instantly", "icon": "sensor", "with": 1},
        {"label": "Warning label", "icon": "warning", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Fixture fits one way", "icon": "shape", "with": "example"},
            {"label": "Check recorded", "icon": "clipboard", "with": "example"},
            {"label": "Only then the phone moves on", "icon": "check", "tone": "good", "with": "example"}]}},
    "p08": {"type": "flow", "items": [
        {"label": "Abnormality detected", "sub": "Jidoka", "icon": "sensor", "with": 0},
        {"label": "Andon: make it visible", "icon": "warning", "with": 1},
        {"label": "Stop, hold suspects", "icon": "lock", "tone": "bad", "with": "example"},
        {"label": "Restart when controlled", "icon": "check", "tone": "good", "with": 3}]},
    "p09": {"type": "doc", "items": [
        {"label": "Standard work · Firmware station", "icon": "label", "with": 0},
        {"label": "First unit verified after changeover", "icon": "check", "with": 1},
        {"label": "Approved image + recipe match", "icon": "chip", "with": "example"},
        {"label": "Checksum before release", "icon": "lock", "with": "example"},
        {"label": "Layered audit: controls, not paperwork", "icon": "search", "with": 3}]},
    "p10": {"type": "icons", "items": [
        {"label": "Noise vs real signal", "icon": "wave", "with": 0},
        {"label": "Cp: spread vs spec", "icon": "scale", "with": 1},
        {"label": "Cpk: centered too", "icon": "pin", "with": 2},
        {"label": "Stable process, calibrated gauge", "icon": "gear", "with": 3}],
        "then": {"type": "stat", "value": 1.33, "decimals": 2, "icon": "screw", "label": "Cpk on screw torque",
                 "unit": "Tight, centered variation: capable", "with": "example"}},
    "p11": {"type": "flow", "items": [
        {"label": "PFMEA: how it can fail", "icon": "search", "with": 0},
        {"label": "Control Plan: real checks", "icon": "clipboard", "with": 1},
        {"label": "Method · frequency · owner · reaction", "icon": "person", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Missing insulation pad", "sub": "Can cause a short", "icon": "warning", "tone": "bad", "with": "example"},
            {"label": "Presence interlock", "icon": "sensor", "with": "example"},
            {"label": "Stop-and-hold rule", "icon": "lock", "tone": "good", "with": "example"}]}},
    "p12": {"type": "flow", "items": [
        {"label": "Define precisely", "icon": "clipboard", "with": 0},
        {"label": "Contain suspect stock", "icon": "lock", "with": 1},
        {"label": "Facts, five whys, tests", "icon": "test", "with": 2},
        {"label": "Why made? Why not stopped?", "icon": "search", "tone": "good", "with": 3}]},
    "p13": {"type": "stat", "value": 3, "suffix": "%", "icon": "power", "label": "failed the first charging test",
            "unit": "1,200 of 40,000 phones", "with": 0,
            "then": {"type": "compare", "before": {"label": "Before", "value": 3}, "after": {"label": "After", "value": 0.5},
                     "decimals": 1, "suffix": "%", "unit": "phones failing the first charging test",
                     "note": "An 83% reduction", "with": "example"}},
    "p14": {"type": "icons", "items": [
        {"label": "Set-top box", "sub": "Firmware matched to SKU", "icon": "chip", "with": 1},
        {"label": "Audio", "sub": "Keyed connectors, golden units", "icon": "wave", "with": 2},
        {"label": "Packing", "sub": "Serial matched to carton", "icon": "barcode", "with": 3}]},
    "p15": {"type": "timeline", "items": [
        {"label": "Baseline and contain", "sub": "Days 1–30", "icon": "lock", "with": 2},
        {"label": "Root causes, pilot Poka Yoke", "sub": "31–60", "icon": "search", "with": 3},
        {"label": "Verify gains, deploy everywhere", "sub": "61–90", "icon": "chartUp", "with": 4}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "970 of 1,000 units pass the first test with no rework. What is the First Pass Yield?",
        "options": ["3%", "97%", "9.7 per unit"],
        "correct": 1,
        "explanation": "FPY = first-pass accepted ÷ total = 970 ÷ 1,000 = 97%. It counts only the units that "
                       "passed the first time, with no rework.",
        "q_script": "سؤال سريع. تسعمية وسبعين من ألف وحدة بيعدوا أول اختبار, من غير تصليح. عائد أول مرور كام? "
                    "خدوا كام ثانية.",
        "a_script": "سبعة وتسعين في المية. عائد أول مرور بيعد اللي عدى من أول مرة بس, على الإجمالي.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "An audio line finds reversed speaker polarity on 30 units this shift. What should the "
                    "team do FIRST?",
        "options": ["Retrain the operator and carry on", "Stop, contain suspect units, then find the root cause",
                    "Add a warning label to the speaker", "Increase final inspection"],
        "correct": 1,
        "explanation": "Contain first: stop and hold suspect units back to the last good point. Then find the "
                       "root cause and prevent it, e.g. with a keyed polarity connector. Blame, labels and extra "
                       "inspection don't stop it recurring.",
        "q_script": "سؤال كمان, والمرة دي موقف. خط صوت لقى قطبية سماعات معكوسة في تلاتين وحدة الوردية دي. "
                    "الفريق يعمل إيه الأول? فكروا.",
        "a_script": "وقفوا واحجزوا الوحدات المشكوك فيها الأول. وبعدين لاقوا السبب الجذري وامنعوه, زي كونكتور "
                    "قطبية بمفتاح. اللوم والليبلز والفحص الزيادة مش هيمنعوا رجوعه.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
