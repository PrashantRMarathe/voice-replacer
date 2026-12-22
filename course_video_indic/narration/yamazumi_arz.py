"""yamazumi in Egyptian Arabic, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Egyptian Arabic neural female voice (ar-EG-SalmaNeural).

  bash tools/build_hindi.sh yamazumi_arz --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "yz_arz"
NAME = "yamazumi_arz"
LANG = "arz"
VOICE = "ar-EG-SalmaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Egyptian Arabic script for the voice. Longest first.
SPOKEN = {
    "Zero Defects": "زيرو ديفكتس",
    "Yamazumi": "يامازومي",
    "Heijunka": "هيجونكا",
    "Gemba": "غيمبا",
    "TAKT": "تاكت",
    "ECRS": "إي سي آر إس",
    "SMED": "سميد",
    "ESD": "إي إس دي",
    "SOP": "إس أو بي",
    "A": "إيه",
    "B": "بي",
    "C": "سي",
    "D": "دي",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "كل يوم بعد الضهر, خلية ريسيفرات ميرا بتتأخر. تلات عمال مستنيين, وواحد غرقان في المسامير. "
    "محدش كسلان. الشغل بس متوزع غلط. في الدرس ده هتتعلموا Yamazumi, رسم بسيط بيوري الشغل "
    "بيتكوم فين بالظبط. وهتشوفوا ميرا بتوزن خطها ببيانات حقيقية."
)
OUTRO_SCRIPT = (
    "افتكروا تلات حاجات. قيسوا الشغل الحقيقي, مش أحسن حالة. رصوه قصاد الـ TAKT علشان تشوفوا "
    "بيتكوم فين. ووزنوا بحرص, مش على حساب السلامة أو الجودة. مهمتكم الأسبوع ده: قيسوا وقت "
    "محطة في خطكم, وارسموا عمودها قصاد الـ TAKT. برافو إنكم خلصتوا الدرس. الجاي هتتعلموا Zero "
    "Defects, آخر درس في الكورس."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Yamazumi Is",
        "points": [("A stacked bar chart of work per station", "ده رسم أعمدة متراكمة"),
                   ("Japanese: 'piling up'", "الكلمة اليابانية معناها"),
                   ("Each bar: one operator's tasks", "كل عمود بيرص"),
                   ("Above the TAKT line = can't keep up", "أي عمود فوق")],
        "example": "Meera's set-top box cell: four operators, four stacked bars, one TAKT line.",
        "example_cue": "دي خلية ميرا",
        "script": "يعني إيه Yamazumi? ده رسم أعمدة متراكمة لشغل كل محطة. الكلمة اليابانية معناها التكويم. "
                  "كل عمود بيرص مهام عامل واحد, بالثواني. خط أفقي بيحدد زمن الـ TAKT, السرعة اللي العميل "
                  "محتاجها. أي عمود فوق الخط ده مش هيلحق. كده دراسات الوقت بتبقى نقاش توزين. دي خلية ميرا, "
                  "فيها أربع عمال. شايفين المشكلة من دلوقتي?",
    },
    {
        "key": "p02", "num": 2, "title": "Purpose & Benefits",
        "points": [("Imbalance, waiting, overload at a glance", "بتشوفوا عدم التوازن"),
                   ("Objective basis for staffing", "بيديكم أساس موضوعي"),
                   ("Shows where cross-training helps", "وبيوري فين"),
                   ("Never replaces engineering checks", "بس Yamazumi عمره ما يغني")],
        "example": "One operator waits while another fights a long screw-fastening job — moving one small "
                   "task could smooth the flow.",
        "example_cue": "في خلية ميرا",
        "script": "ليه نعمله? علشان الرسم بيكشف المشاكل. بتشوفوا عدم التوازن والانتظار والضغط من نظرة. "
                  "بيديكم أساس موضوعي لتوزيع العمالة, مش إحساس. وبيوري فين التدريب المتبادل هيفيد. في خلية "
                  "ميرا, عامل مستني وتاني بيصارع في ربط مسامير طويل. نقل مهمة صغيرة ممكن يظبط الانسياب. بس "
                  "Yamazumi عمره ما يغني عن مراجعات الهندسة. الأول, محتاجين تلات أزمنة أساسية.",
    },
    {
        "key": "p03", "num": 3, "title": "TAKT, Cycle & Work Content",
        "points": [("TAKT: net time ÷ good units needed", "الوقت الصافي المتاح"),
                   ("Cycle time: how often a unit leaves", "زمن الدورة هو"),
                   ("Work content: sum of manual tasks", "محتوى الشغل"),
                   ("Keep machine time separate", "خلوا وقت الماكينة لوحده")],
        "example": "420 net minutes ÷ 840 units = TAKT of 30 seconds. Station B needs 35.",
        "example_cue": "ميرا عندها أربعمية",
        "script": "الأول, زمن الـ TAKT. الوقت الصافي المتاح مقسوم على الوحدات السليمة المطلوبة. زمن الدورة "
                  "هو كل قد إيه بتخرج وحدة من المحطة. محتوى الشغل مجموع المهام اليدوية للوحدة. خلوا وقت "
                  "الماكينة لوحده. ميرا عندها أربعمية وعشرين دقيقة صافي. الطلب تمنمية وأربعين وحدة. يعني "
                  "TAKT تلاتين ثانية. محطة B محتاجة خمسة وتلاتين. تقدر تلحق لوحدها?",
    },
    {
        "key": "p04", "num": 4, "title": "Chart Structure",
        "points": [("One bar per operator or station", "ارسموا عمود رأسي واحد"),
                   ("Seconds up the side, TAKT line across", "المحور الرأسي"),
                   ("Each block = a task, in order", "كل بلوك ملون"),
                   ("Colors show task types, not scores", "الألوان بتوري نوع المهمة")],
        "example": "Station A stacks to 22 seconds; Station B reaches 35, well above the line.",
        "example_cue": "في رسم ميرا",
        "script": "يلا نبني الرسم. ارسموا عمود رأسي واحد لكل عامل أو محطة. المحور الرأسي بيوري الثواني. خط "
                  "أفقي بيحدد الـ TAKT. كل بلوك ملون مهمة, متراكمة بترتيب الشغل القياسي. الألوان بتوري نوع "
                  "المهمة, مش تقييم أداء. اكتبوا على كل عمود العينة والوردية. في رسم ميرا, محطة A بتوصل "
                  "لاتنين وعشرين ثانية. محطة B بتوصل خمسة وتلاتين, فوق الخط بكتير. طب الأرقام دي جاية منين?",
    },
    {
        "key": "p05", "num": 5, "title": "Reliable Time Study",
        "points": [("Define where each task starts and ends", "حددوا كل مهمة"),
                   ("Many cycles, across shifts", "لاحظوا دورات كتير"),
                   ("Capture walking, stops, changeovers", "سجلوا المشي"),
                   ("Separate machine from manual time", "افصلوا وقت الماكينة")],
        "example": "Firmware flashing runs while the operator fastens screws, so Meera times each element "
                   "separately.",
        "example_cue": "في خلية ميرا",
        "script": "جاية من ملاحظة حقيقية في الـ Gemba. الرسم كويس قد بياناته بس. حددوا كل مهمة بتبدأ وتخلص "
                  "فين. لاحظوا دورات كتير, في ورديات مختلفة, مش أسرع واحدة بس. سجلوا المشي والوقفات الصغيرة "
                  "والتغيير. افصلوا وقت الماكينة عن الشغل اليدوي. في خلية ميرا, تحميل الفيرموير بيشتغل "
                  "والعامل بيربط المسامير. علشان كده بتقيس كل عنصر لوحده. هتلاقوا أنواع شغل إيه?",
    },
    {
        "key": "p06", "num": 6, "title": "Classifying the Work",
        "points": [("Value-added: what the customer wants", "الشغل اللي بيضيف قيمة"),
                   ("Necessary non-value-added: checks, traceability", "الضروري من غير قيمة"),
                   ("Waste: searching, walking, waiting", "الهدر هو البحث"),
                   ("ECRS — but keep quality & safety checks", "راجعوا كل خطوة")],
        "example": "Meera's operator walks 5 seconds to fetch screws. Point-of-use bins remove that waste.",
        "example_cue": "عامل ميرا بيمشي",
        "script": "هتلاقوا تلات أنواع شغل. الشغل اللي بيضيف قيمة بيغير المنتج زي ما العميل عايز. الضروري من "
                  "غير قيمة بيشمل الفحوصات المطلوبة والتتبع. الهدر هو البحث والمشي والانتظار. راجعوا كل "
                  "خطوة بـ ECRS: الغوا, ادمجوا, رتبوا, بسطوا. بس عمركم ما تشيلوا فحص جودة أو سلامة مطلوب. "
                  "عامل ميرا بيمشي خمس ثواني يجيب مسامير. صناديق عند مكان الاستخدام بتشيل الهدر ده. دلوقتي "
                  "ارسموا الوضع الحالي.",
    },
    {
        "key": "p07", "num": 7, "title": "Building Current State",
        "points": [("Approved demand → TAKT", "ابدأوا بالطلب المعتمد"),
                   ("One bar per station, TAKT line drawn", "اعملوا عمود لكل محطة"),
                   ("Check the chart against reality", "بعدين انزلوا الأرضية"),
                   ("A short bar ≠ spare capacity", "العمود القصير مش دليل")],
        "example": "TAKT 30 s: A = 22, B = 35, C = 27, D = 20. B is 5 seconds over — the first priority.",
        "example_cue": "ده الوضع الحالي عند ميرا",
        "script": "ابدأوا بالطلب المعتمد, واحسبوا الـ TAKT. اعملوا عمود لكل محطة, رصوا كل مهمة, وارسموا خط "
                  "الـ TAKT. بعدين انزلوا الأرضية وقارنوا الرسم بالواقع. ده الوضع الحالي عند ميرا. محطة A "
                  "اتنين وعشرين ثانية, وB خمسة وتلاتين. C سبعة وعشرين, وD عشرين. محطة B فوق الـ TAKT بخمس "
                  "ثواني. دي أول أولوية ليها. وافتكروا, العمود القصير مش دليل إن عندكم طاقة فاضية.",
    },
    {
        "key": "p08", "num": 8, "title": "Line Balancing",
        "points": [("Move tasks or improve methods", "التوزين يعني نقل"),
                   ("Not perfectly equal bars", "الهدف مش أعمدة متساوية"),
                   ("Respect layout, sequence, skills, checks", "لازم تحترموا المكان"),
                   ("Try ECRS before adding people", "قبل ما تزودوا ناس")],
        "example": "A 5-second labeling task moves from B to D: B = 30, D = 25. Then pilot and re-measure.",
        "example_cue": "ميرا لقت مهمة",
        "script": "التوزين يعني نقل مهام ممكنة, أو تحسين الطرق, علشان كل محطة تمسك السرعة. الهدف مش أعمدة "
                  "متساوية بالظبط. لازم تحترموا المكان والتسلسل والتجهيزات والمهارات وفحوصات الجودة. جربوا "
                  "ECRS قبل ما تزودوا ناس. ميرا لقت مهمة لزق ليبل خمس ثواني مش مرتبطة بباقي شغل B. نقلتها "
                  "لمحطة D. B نزلت لتلاتين, وD طلعت لخمسة وعشرين. بعدين بتجرب وتقيس تاني.",
    },
    {
        "key": "p09", "num": 9, "title": "Manpower & Efficiency",
        "points": [("Manual work ÷ TAKT, round up", "اجمعوا الشغل اليدوي"),
                   ("Balance efficiency: work vs capacity", "كفاءة التوزين بتقارن"),
                   ("A planning floor, not a promise", "اعتبروها حد أدنى"),
                   ("Prove output before cutting people", "عمركم ما تقللوا عمال")],
        "example": "104 seconds of work at a 30-second TAKT = 4 operators; efficiency about 87%.",
        "example_cue": "خلية ميرا فيها مية",
        "script": "محتاجين كام عامل? اجمعوا الشغل اليدوي, اقسموه على الـ TAKT, وقربوا لفوق. خلية ميرا فيها "
                  "مية وأربعة ثانية شغل. على TAKT تلاتين ثانية, يبقى أربع عمال. كفاءة التوزين بتقارن الشغل "
                  "المتوزع بالطاقة المتاحة. بتاعتها حوالي سبعة وتمانين في المية. اعتبروها حد أدنى للتخطيط, "
                  "مش وعد. عمركم ما تقللوا عمال قبل ما الإنتاج السليم يثبت, بأمان وباستمرار.",
    },
    {
        "key": "p10", "num": 10, "title": "Bottlenecks & Machines",
        "points": [("Not every long bar is an operator bottleneck", "مش كل عمود طويل"),
                   ("Shared machines need their own check", "الماكينات بتشتغل"),
                   ("Split manual, automatic, loading, waiting", "افصلوا الوقت اليدوي"),
                   ("Adjust for uptime, changeovers, yield", "بعدين اظبطوا حسب وقت التشغيل")],
        "example": "Two audio testers: 160 units/hour on paper — about 140 good ones in reality.",
        "example_cue": "بصوا على جهازين اختبار",
        "script": "دي غلطة شائعة. مش كل عمود طويل عنق زجاجة بشري. الماكينات بتشتغل والناس شغالة, فالمعدات "
                  "المشتركة محتاجة فحص طاقة خاص. افصلوا الوقت اليدوي والدورة الأوتوماتيك والتحميل "
                  "والانتظار. بعدين اظبطوا حسب وقت التشغيل والتغيير والسليم من أول مرة. بصوا على جهازين "
                  "اختبار خط الصوت على الشاشة. على الورق, مية وستين وحدة في الساعة. في الحقيقة, حوالي مية "
                  "وأربعين سليمة. كنتوا هتحسبوا حسابها?",
    },
    {
        "key": "p11", "num": 11, "title": "Mixed-Model Lines",
        "points": [("One chart can hide trouble", "رسم واحد ممكن يخبي"),
                   ("Model-specific bars, worst case", "فاستخدموا أعمدة لكل موديل"),
                   ("Flexible, qualified staff", "خططوا لعمالة مرنة"),
                   ("Heijunka and SMED smooth the mix", "لتنعيم الخلطة")],
        "example": "Averages 27 s across the mix, but 42 s on the audio model — a long batch piles up work "
                   "fast.",
        "example_cue": "محطة ممكن متوسطها",
        "script": "لو خطكم بيعمل كذا موديل? رسم واحد ممكن يخبي مشاكل. محطة ممكن متوسطها سبعة وعشرين ثانية "
                  "على الخلطة. بس في موديل الصوت, محتاجة اتنين وأربعين. دفعة طويلة منه, والشغل هيتكوم "
                  "بسرعة. فاستخدموا أعمدة لكل موديل, وشوفوا أسوأ حالة. خططوا لعمالة مرنة ومؤهلة. واستخدموا "
                  "Heijunka وSMED لتنعيم الخلطة. طب إزاي تعرفوا إن التوزين الجديد نجح?",
    },
    {
        "key": "p12", "num": 12, "title": "KPIs & Verification",
        "points": [("A balanced chart is a hypothesis", "الرسم المتوزن مجرد"),
                   ("Leading: standard-work adherence", "راقبوا المؤشرات السابقة"),
                   ("Lagging: good output, defects, UPPH", "وراقبوا اللاحقة"),
                   ("Check ergonomics with operators", "راجعوا الراحة الجسدية")],
        "example": "Plan attainment counts good units against the plan; first-pass yield counts units "
                   "passing first time.",
        "example_cue": "تحقيق الخطة بيعد",
        "script": "الرسم المتوزن مجرد فرضية. بتثبتوها بالنتايج. راقبوا المؤشرات السابقة, زي الالتزام بالشغل "
                  "القياسي. وراقبوا اللاحقة, زي الإنتاج السليم والعيوب والوحدات لكل ساعة عامل. ثبتوا "
                  "التعريفات. على الشاشة, مقياسين شبه بعض بس معناهم مختلف. تحقيق الخطة بيعد السليم قصاد "
                  "الخطة. السليم من أول مرة بيعد اللي بيعدي من أول مرة. وبعد أي تغيير, راجعوا الراحة "
                  "الجسدية مع العمال.",
    },
    {
        "key": "p13", "num": 13, "title": "Case: Set-Top Box Cell",
        "points": [("Before: B capped output near 103/hour", "قبل كده, محطة B كانت مقفلة"),
                   ("After: B down to 30 seconds", "بعد التجربة"),
                   ("About 116 good/hour vs 120 theoretical", "الإنتاج طلع"),
                   ("Done only after two stable weeks", "وماقالتش إنها خلصت")],
        "example": "Short of 120 is normal: uptime and yield always cost something.",
        "example_cue": "وده طبيعي",
        "script": "يلا نشوف تغيير ميرا عمل إيه. قبل كده, محطة B كانت مقفلة الخلية على حوالي مية وتلاتة وحدة "
                  "في الساعة. بعد التجربة, محطة B نزلت لتلاتين ثانية. الإنتاج طلع لحوالي مية وستاشر وحدة "
                  "سليمة في الساعة. ده أقل من المية وعشرين النظرية. وده طبيعي, علشان وقت التشغيل والسليم "
                  "دايماً ليهم تمن. وماقالتش إنها خلصت غير بعد أسبوعين مستقرين. هتراجعوا إيه بعد كده?",
    },
    {
        "key": "p14", "num": 14, "title": "Do's & Don'ts",
        "points": [("Measure real work, keep data current", "قيسوا الشغل الحقيقي"),
                   ("Involve operators, Quality, Engineering", "شاركوا العمال"),
                   ("Protect safety, ESD, testing, traceability", "احموا السلامة والـ ESD"),
                   ("No best-case times, no headcount cutting", "ماتستخدموش أحسن")],
        "example": "Removing a barcode check looks like 6 seconds saved. It's not a balance — it's a "
                   "traceability risk.",
        "example_cue": "شيل فحص الباركود",
        "script": "شوية قواعد صارمة. قيسوا الشغل الحقيقي, وخلوا بياناتكم محدثة. شاركوا العمال والجودة "
                  "والهندسة. احموا السلامة والـ ESD والاختبار والتتبع. ماتستخدموش أحسن أزمنة دورة. وماتخلوش "
                  "Yamazumi أداة لتقليل العمالة, وإلا الناس هتخبي البيانات الحقيقية. وده فخ. شيل فحص "
                  "الباركود شكله توفير ست ثواني. ده مش توزين. ده خطر على التتبع. فريقكم هياخد باله?",
    },
    {
        "key": "p15", "num": 15, "title": "90-Day Roadmap",
        "points": [("Days 1–30: pilot line, time studies, baseline", "في أول تلاتين يوم"),
                   ("Days 31–60: ECRS, rebalance, qualify", "في التلاتين التانية"),
                   ("Days 61–90: verify, update SOPs, expand", "في آخر تلاتين"),
                   ("Keep charts current", "وبعدها حدثوا رسوماتكم")],
        "example": "An out-of-date chart is worse than no chart at all.",
        "example_cue": "الرسم القديم",
        "script": "جاهزين? دي خطة تسعين يوم. في أول تلاتين يوم, اختاروا خط تجربة, اجمعوا الطلب ودراسات "
                  "الوقت, وابنوا رسوم البداية. في التلاتين التانية, اعملوا ورش ECRS, وزنوا تاني وأهلوا "
                  "العمال. في آخر تلاتين, اتأكدوا من السليم والإنتاج, حدثوا الـ SOP, ووسعوا لخطوط شبهها. "
                  "وبعدها حدثوا رسوماتكم كل ما الطلب أو الخلطة أو العمالة تتغير. الرسم القديم أوحش من مفيش "
                  "رسم.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson). Station bars use the
# current state from p07 (TAKT 30 s).
CURRENT = [("A", 22, None), ("B", 35, "bad"), ("C", 27, None), ("D", 20, None)]


def takt_bars(stations, note, unit, with_="example"):
    return {"type": "bars", "label": "TAKT", "value": 30, "suffix": " s", "note": note, "unit": unit,
            "with": with_, "items": [{"label": f"المحطة {s}", "value": v, "tone": t, "with": with_}
                                     for s, v, t in stations]}


VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "-", "icon": "stack", "with": 0},
        {"label": "-", "icon": "box", "with": 1},
        {"label": "-", "icon": "person", "with": 2},
        {"label": "TAKT", "icon": "warning", "tone": "bad", "with": 3}],
        "then": takt_bars(CURRENT, "B", "-")},
    "p02": {"type": "icons", "items": [
        {"label": "-", "icon": "search", "with": 0},
        {"label": "-", "icon": "person", "with": 1},
        {"label": "-", "icon": "sequence", "with": 2},
        {"label": "-", "icon": "wrench", "tone": "bad", "with": 3}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "-", "sub": "-", "icon": "screw", "with": "example"},
            {"label": "-", "sub": "-", "icon": "sequence", "with": "example"}]}},
    "p03": {"type": "icons", "items": [
        {"label": "TAKT", "sub": "-", "icon": "clock", "with": 0},
        {"label": "-", "sub": "-", "icon": "sequence", "with": 1},
        {"label": "-", "sub": "-", "icon": "hand", "with": 2},
        {"label": "-", "sub": "-", "icon": "gear", "with": 3}],
        "then": {"type": "stat", "value": 30, "suffix": " s", "icon": "clock", "label": "TAKT",
                 "unit": "420 840", "with": "example"}},
    "p04": takt_bars([("A", 22, None), ("B", 35, "bad")], "B",
                     "TAKT", with_=0),
    "p05": {"type": "flow", "items": [
        {"label": "-", "icon": "pin", "with": 0},
        {"label": "-", "icon": "clock", "with": 1},
        {"label": "-", "icon": "walk", "with": 2},
        {"label": "-", "icon": "gear", "tone": "good", "with": 3}]},
    "p06": {"type": "icons", "items": [
        {"label": "-", "icon": "check", "tone": "good", "with": 0},
        {"label": "-", "icon": "shield", "with": 1},
        {"label": "-", "icon": "cross", "tone": "bad", "with": 2},
        {"label": "ECRS", "icon": "wrench", "with": 3}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "s 5", "sub": "-", "icon": "walk", "with": "example"},
            {"label": "-", "sub": "-", "icon": "tray", "with": "example"}]}},
    "p07": takt_bars(CURRENT, "B s 5", "-"),
    "p08": {"type": "icons", "items": [
        {"label": "-", "icon": "sequence", "with": 0},
        {"label": "-", "icon": "scale", "with": 1},
        {"label": "-", "icon": "clipboard", "with": 2},
        {"label": "ECRS", "icon": "person", "with": 3}],
        "then": takt_bars([("A", 22, None), ("B", 30, "good"), ("C", 27, None), ("D", 25, None)],
                          "s B D 5", "-")},
    "p09": {"type": "stat", "value": 4, "suffix": "-", "icon": "person", "label": "s s TAKT 104 30",
            "unit": "87", "with": "example"},
    "p10": {"type": "icons", "items": [
        {"label": "-", "icon": "person", "with": 0},
        {"label": "-", "icon": "gear", "with": 1},
        {"label": "-", "icon": "clock", "with": 2},
        {"label": "-", "icon": "chartDown", "with": 3}],
        "then": {"type": "compare", "before": {"label": "-", "value": 160}, "after": {"label": "-", "value": 140},
                 "unit": "-", "note": "-", "with": "example"}},
    "p11": {"type": "bars", "label": "TAKT", "value": 30, "suffix": " s", "note": "-",
            "unit": "-", "with": "example", "items": [
        {"label": "-", "value": 27, "with": "example"},
        {"label": "-", "value": 42, "tone": "bad", "with": "example"}]},
    "p12": {"type": "icons", "items": [
        {"label": "-", "icon": "test", "with": 0},
        {"label": "-", "icon": "clipboard", "with": 1},
        {"label": "UPPH", "icon": "chartUp", "with": 2},
        {"label": "-", "icon": "person", "with": 3}]},
    "p13": {"type": "compare", "before": {"label": "-", "value": 103}, "after": {"label": "-", "value": 116},
            "unit": "120", "note": "-", "with": 2},
    "p14": {"type": "icons", "items": [
        {"label": "-", "icon": "clock", "tone": "good", "with": 0},
        {"label": "-", "icon": "person", "tone": "good", "with": 1},
        {"label": "ESD", "icon": "shield", "tone": "good", "with": 2},
        {"label": "-", "icon": "cross", "tone": "bad", "with": 3}]},
    "p15": {"type": "timeline", "items": [
        {"label": "-", "sub": "1 30", "icon": "clock", "with": 0},
        {"label": "ECRS", "sub": "31–60", "icon": "sequence", "with": 1},
        {"label": "SOP", "sub": "61–90", "icon": "chartUp", "with": 2}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "Station 4 runs 33 s against a 30-second TAKT; Station 1 runs 22 s. What should you try "
                    "first?",
        "options": ["Ask station 4's operator to work faster",
                    "Move a feasible task from station 4 to station 1, or improve its method, then pilot and "
                    "re-measure",
                    "Remove a quality check at station 4",
                    "Change the TAKT to 33 seconds"],
        "correct": 1,
        "explanation": "Balancing moves feasible work or improves the method. Pushing people, dropping checks or "
                       "redefining TAKT hides the problem instead of fixing it.",
        "q_script": "تشييك سريع بموقف. محطة أربعة بتاخد تلاتة وتلاتين ثانية والـ TAKT تلاتين ثانية. محطة واحد "
                    "بتاخد اتنين وعشرين. تجربوا إيه الأول? خدوا كام ثانية.",
        "a_script": "دوروا على مهمة ممكن تتنقل من محطة أربعة لمحطة واحد, أو حسنوا طريقتها. بعدين جربوا وقيسوا "
                    "تاني. الضغط على الناس أو شيل الفحوصات مش توزين.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "420 net minutes serve demand of 840 good units. What is the TAKT time?",
        "options": ["20 seconds per unit",
                    "30 seconds per unit",
                    "2 seconds per unit",
                    "60 seconds per unit"],
        "correct": 1,
        "explanation": "TAKT = net time ÷ demand = 420 × 60 ÷ 840 = 30 seconds per unit.",
        "q_script": "سؤال كمان. خطكم عنده أربعمية وعشرين دقيقة صافي. الطلب تمنمية وأربعين وحدة سليمة. زمن الـ "
                    "TAKT كام? فكروا شوية.",
        "a_script": "تلاتين ثانية للوحدة. حولوا الدقايق لثواني, وبعدين اقسموا على الطلب.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
