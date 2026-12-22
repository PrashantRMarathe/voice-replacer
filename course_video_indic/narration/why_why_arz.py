"""why_why in Egyptian Arabic, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Egyptian Arabic neural female voice (ar-EG-SalmaNeural).

  bash tools/build_hindi.sh why_why_arz --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "ww_arz"
NAME = "why_why_arz"
LANG = "arz"
VOICE = "ar-EG-SalmaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Egyptian Arabic script for the voice. Longest first.
SPOKEN = {
    "X-Matrix": "إكس ماتريكس",
    "Why-Why": "واي واي",
    "Pareto": "باريتو",
    "Gemba": "غيمبا",
    "5W2H": "خمسة دبليو اثنين إتش",
    "FMEA": "إف إم إي إيه",
    "HDMI": "إتش دي إم آي",
    "SOP": "إس أو بي",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "واحد وعشرين موبايل فشلوا في الشحن في الاختبار النهائي. أول إجابة جت بسرعة. غلطة عامل. "
    "بعد يومين, حصلت تاني. حصلت معاكم قبل كده? في الدرس ده هتتعلموا تحليل Why-Why, واسمه "
    "الخمس ليه. هتشوفوا إزاي تعدوا الإجابة السهلة لسبب تقدروا تثبتوه وتتحكموا فيه. هنتابع "
    "نيها, مهندسة جودة على خط موبايلات, وهي بتعمل كده."
)
OUTRO_SCRIPT = (
    "يبقى, تلات حاجات تفتكروها. ابدأوا بمشكلة واضحة, واحموا العميل الأول. كل ليه لازم وراها "
    "دليل, واختبروها قبل ما تسموها السبب الجذري. وصلحوا الاتنين, حصلت إزاي, وهربت ليه. مهمتكم "
    "الأسبوع ده. خدوا عيب متكرر, واكتبوا وصف 5W2H بتاعه. شغل عظيم إنكم خلصتوا الدرس. الجاي, "
    "هتتعلموا الـ X-Matrix, اللي بيربط الاستراتيجية بالتنفيذ."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Why-Why Is",
        "points": [("Ask why, again and again, with facts", "تحليل Why-Why يعني"),
                   ("Five isn't a rule", "بس الخمسة مش قاعدة"),
                   ("Stop at a cause you can prove & control", "بتقفوا لما")],
        "example": "Charging failure is the symptom: connector seating, board damage, fixture contact or "
                   "tester setup could cause it.",
        "example_cue": "على خط نيها",
        "script": "الفكرة. تحليل Why-Why يعني تسألوا المشكلة حصلت ليه, مرة ورا مرة, وكل إجابة بحقايق. اسمه "
                  "الخمس ليه, بس الخمسة مش قاعدة. بتقفوا لما توصلوا لسبب تقدروا تثبتوه وتتحكموا فيه. على خط "
                  "نيها, فشل الشحن هو العَرَض. ممكن تركيب الكونكتور, أو تلف البوردة, أو تلامس التثبيتة, أو "
                  "ضبط جهاز الاختبار. ولا واحد سبب جذري قبل ما يتختبر. طب ده بيركب إزاي مع باقي الأدوات?",
    },
    {
        "key": "p02", "num": 2, "title": "Why-Why & Root Cause Analysis",
        "points": [("One tool inside root cause analysis", "Why-Why أداة واحدة"),
                   ("Go to the real place, see the real product", "روحوا المكان الحقيقي"),
                   ("What evidence supports this why?", "اسألوا إيه الدليل"),
                   ("Human action is a clue, not the answer", "واعتبروا تصرف الإنسان")],
        "example": "Missing screws on an audio line: 'operator forgot' wasn't enough — the team checked the "
                   "feeder and sequence.",
        "example_cue": "لما مسامير اختفت",
        "script": "Why-Why أداة واحدة جوه تحليل السبب الجذري. جنبها عضمة السمكة, ورسوم Pareto, والتجارب. "
                  "بتشتغل أحسن مع سلسلة سبب ونتيجة واضحة. روحوا المكان الحقيقي, وبصوا على المنتج الحقيقي. "
                  "في كل خطوة, اسألوا إيه الدليل على الليه دي. واعتبروا تصرف الإنسان علامة, مش الإجابة "
                  "الأخيرة. لما مسامير اختفت على خط صوتيات, العامل نسي ماكانتش كفاية. الفريق فحص المغذي "
                  "والترتيب. طب تبدأوا منين?",
    },
    {
        "key": "p03", "num": 3, "title": "Step 1: Define with 5W2H",
        "points": [("A sharp problem statement", "ابدأوا بوصف دقيق"),
                   ("5W2H: what, where, when, how found, how many", "استخدموا 5W2H"),
                   ("Include the last known good", "وحطوا آخر حالة سليمة")],
        "example": "Line 2: 21 of 700 phones (3%) failed charging after the 11:00 fixture change; the shift "
                   "before ran under 0.5%.",
        "example_cue": "على خط اتنين",
        "script": "ابدأوا بوصف دقيق للمشكلة. المشكلة المبهمة إجاباتها مبهمة. استخدموا 5W2H. إيه اللي فشل, "
                  "فين, إمتى, اتكشف إزاي, وكام واحد. وحطوا آخر حالة سليمة معروفة. ده وصف نيها. على خط "
                  "اتنين, واحد وعشرين من سبعمية موبايل فشلوا في الشحن. يعني تلاتة في المية, بعد تغيير "
                  "تثبيتة الساعة حداشر. الوردية اللي قبلها أقل من نص في المية. لاحظوا ده بيقول كتير. طب "
                  "والموبايلات اللي اتعملت خلاص?",
    },
    {
        "key": "p04", "num": 4, "title": "Step 2: Contain First",
        "points": [("Protect your customer first", "احموا العميل"),
                   ("Find the last known good point", "لاقوا آخر نقطة سليمة"),
                   ("Hold stock physically and in the system", "احجزوا المخزون ده"),
                   ("Reconcile every unit", "وبعدين طابقوا كل وحدة")],
        "example": "Sorting 100% protects the customer — it doesn't prove you've removed the cause.",
        "example_cue": "الفرز مية في المية",
        "script": "قبل ما تحللوا, احموا العميل. الاحتواء بيقلل الخطر والتحقيق شغال. لاقوا آخر نقطة سليمة, "
                  "وكل سيريال أو لوط اتعمل بعدها. احجزوا المخزون ده فعلياً, وعلى السيستم كمان. وبعدين "
                  "طابقوا كل وحدة. اتفحصت, فشلت, اتصلحت, اتسلمت, أو مستنية. نيها حجزت كل موبايل اتعمل بعد "
                  "تغيير التثبيتة. بس فيه فخ. الفرز مية في المية بيحمي العميل. بس مابيثبتش إنكم شلتوا "
                  "السبب. طب بعد كده إيه?",
    },
    {
        "key": "p05", "num": 5, "title": "Step 3: Facts at the Gemba",
        "points": [("Compare failed vs known-good units", "وقارنوا الوحدات الفاشلة"),
                   ("Check settings, fixtures, versions, lots", "افحصوا الضبط"),
                   ("Preserve evidence before adjusting", "احفظوا الدليل"),
                   ("Saw · source · might mean", "اعملوا تلات عواميد")],
        "example": "Neha photographed and labeled each failed phone by serial, then pulled the tester and "
                   "maintenance logs.",
        "example_cue": "نيها صورت",
        "script": "التحليل قوته من قوة الدليل. روحوا الـ Gemba, وقارنوا الوحدات الفاشلة بالسليمة. افحصوا "
                  "الضبط, والتثبيتات, والمعايرة, ونسخ السوفتوير, ولوطات المورد. احفظوا الدليل قبل ما حد "
                  "يعدل أي حاجة. نيها صورت كل موبايل فاشل وعلمته برقمه التسلسلي. وبعدين سحبت سجلات جهاز "
                  "الاختبار والصيانة. اعملوا تلات عواميد. شفتوا إيه, جه منين, وممكن يعني إيه. دلوقتي جاهزين "
                  "تسألوا ليه.",
    },
    {
        "key": "p06", "num": 6, "title": "Step 4: Build the Chain",
        "points": [("Start from the observed event", "اكتبوا الحدث اللي شفتوه"),
                   ("Each arrow is a claim you can check", "كل سهم ادعاء"),
                   ("Facts, not 'carelessness'", "استخدموا حقايق محددة"),
                   ("Branch when causes combine", "فرعوا السلسلة")],
        "example": "Wrong carton label → old print job → software allowed it → printer not linked to the "
                   "scanned product.",
        "example_cue": "ليبل كرتونة غلط",
        "script": "اكتبوا الحدث اللي شفتوه فوق. اسألوا حصل ليه. وبعدين اسألوا الحالة دي كانت موجودة ليه. كل "
                  "سهم ادعاء لازم تقدروا تتأكدوا منه. اسألوا العيب حصل ليه, مش مين الغلطان. استخدموا حقايق "
                  "محددة, مش أوصاف زي الإهمال. ده مثال من التغليف. ليبل كرتونة غلط رجع لأمر طباعة قديم. "
                  "السوفتوير سمح بده, علشان الطابعة مش مربوطة بالمنتج اللي اتسكن. فرعوا السلسلة لما أكتر من "
                  "سبب يشارك.",
    },
    {
        "key": "p07", "num": 7, "title": "Occurrence, Escape & System",
        "points": [("Occurrence: how the defect was made", "سبب الحدوث"),
                   ("Escape: why nobody caught it", "سبب الهروب"),
                   ("System: why controls missed the risk", "وسبب النظام"),
                   ("Each needs its own fix", "كل واحد محتاج")],
        "example": "Fixture allows partial battery seating (occurrence); final test missed intermittent "
                   "contact (escape).",
        "example_cue": "على خط نيها",
        "script": "التحليل الكامل غالباً فيه أكتر من سلسلة. سبب الحدوث بيشرح العيب اتعمل إزاي. سبب الهروب "
                  "بيشرح ليه محدش مسكه. وسبب النظام بيشرح ليه الضوابط فوتت الخطر من الأول. على خط نيها, "
                  "تثبيتة ممكن تسيب البطارية متركبة نص تركيبة. ده حدوث. الاختبار النهائي ماكانش بيفحص "
                  "التلامس المتقطع. ده هروب. كل واحد محتاج حل لوحده. طب لو فيه أسباب كتير محتملة?",
    },
    {
        "key": "p08", "num": 8, "title": "Fishbone & Pareto",
        "points": [("Fishbone: 6 cause groups", "رسم عضمة السمكة بيجمع"),
                   ("Pareto: rank by frequency", "رسم Pareto بيرتب"),
                   ("Rare safety risks still matter", "بس خطر سلامة نادر"),
                   ("A fishbone is guesses, not proof", "عضمة السمكة قايمة")],
        "example": "Neha's top two defect types made up 65% of the total — that's where she focused first.",
        "example_cue": "أكبر نوعين عيوب عند نيها",
        "script": "لما الأسباب تكتر, ابدأوا واسع. رسم عضمة السمكة بيجمع الأفكار تحت الناس, والمكنة, "
                  "والطريقة, والخامة, والقياس, والبيئة. رسم Pareto بيرتب العيوب حسب تكرارها. أكبر نوعين "
                  "عيوب عند نيها كانوا خمسة وستين في المية من الإجمالي. وده اللي ركزت عليه الأول. بس خطر "
                  "سلامة نادر لسه مهم, ولو عدده قليل. وافتكروا, عضمة السمكة قايمة تخمينات, مش إثبات. طب "
                  "تثبتوا السبب إزاي?",
    },
    {
        "key": "p09", "num": 9, "title": "Prove the Cause",
        "points": [("Predict what should change", "قبل التجربة"),
                   ("Keep other factors fixed", "ثبتوا العوامل التانية"),
                   ("Test good and bad, across shifts", "اختبروا الحالة السليمة والوحشة")],
        "example": "Good vs worn fixture pins, with the same parts: the failures followed the worn pins.",
        "example_cue": "نيها شكت",
        "script": "السلسلة المنطقية مش كفاية. لازم تختبروها. قبل التجربة, اكتبوا إيه هيتغير لو السبب صح. "
                  "ثبتوا العوامل التانية, زي لوط الخامة ونسخة البرنامج. اختبروا الحالة السليمة والوحشة, على "
                  "ورديات. نيها شكت في دبوس تثبيتة دايب. جربت دبابيس سليمة ودايبة, بنفس القطع. الفشل مشي "
                  "ورا الدبابيس الدايبة. إيه اللي كان هيثبت إنها غلطانة? فشل يفضل مع الدبابيس السليمة.",
    },
    {
        "key": "p10", "num": 10, "title": "Corrective Action & Poka Yoke",
        "points": [("Fix the cause, not the symptom", "دلوقتي صلحوا السبب"),
                   ("Engineered prevention beats reminders", "المنع الهندسي"),
                   ("Fix occurrence + independent escape check", "صلحوا الحدوث"),
                   ("Update FMEA, SOP, training", "وبعدين حدثوا الـ FMEA")],
        "example": "Wrong audio labels: the printer now needs a matching serial scan first. Retraining "
                   "relies on memory.",
        "example_cue": "لليبلات الغلط",
        "script": "دلوقتي صلحوا السبب, مش العَرَض. المنع الهندسي أحسن من التنبيهات. زي تثبيتات بمفتاح, وقفل "
                  "بالباركود, وحساسات وجود. صلحوا الحدوث, وزودوا فحص مستقل للهروب. وبعدين حدثوا الـ FMEA "
                  "والـ SOP والتدريب. لليبلات الغلط على أجهزة الصوت, الطابعة بقت محتاجة سكان سيريال مطابق "
                  "الأول. ليه إعادة التدريب حل ضعيف غالباً? علشان بيعتمد على الذاكرة, والذاكرة بتخون. إزاي "
                  "تعرفوا إن الحل نجح?",
    },
    {
        "key": "p11", "num": 11, "title": "Verify & Close",
        "points": [("Finished ≠ proven", "إنكم تخلصوا إجراء"),
                   ("Challenge: good, bad, boundary samples", "اختبروا الضابط الجديد"),
                   ("Watch recurrence and yield", "راقبوا التكرار"),
                   ("No new downtime or false rejects", "اتأكدوا إنكم ماعملتوش")],
        "example": "Neha's closure rule: zero repeats over 10 production days, challenge tests passed, every "
                   "suspect unit accounted for.",
        "example_cue": "نيها حطت قاعدة قفل",
        "script": "إنكم تخلصوا إجراء مش زي إنكم تثبتوا إنه شغال. اختبروا الضابط الجديد بعينات سليمة ووحشة "
                  "وعلى الحدود. راقبوا التكرار ونسبة النجاح من أول مرة, على الورديات والموديلات والتغييرات. "
                  "اتأكدوا إنكم ماعملتوش توقف جديد أو رفض غلط. نيها حطت قاعدة قفل مع مصنعها. صفر تكرار على "
                  "عشر أيام إنتاج, واختبارات التحدي نجحت, وكل وحدة مشكوك فيها متحسوبة. مصنعكم يحط قاعدته. "
                  "وبعدين الجودة توقع عليها.",
    },
    {
        "key": "p12", "num": 12, "title": "Why-Why KPIs",
        "points": [("Measure speed and results", "قيسوا السرعة"),
                   ("Leading: fast containment, verified actions", "المقاييس السابقة"),
                   ("Lagging: defect rate, recurrence", "المقاييس اللاحقة"),
                   ("Keep definitions stable", "ثبتوا التعريفات")],
        "example": "50 → 15 defects = a 70% drop. ₹1.2 lakh cost, ₹30,000 saved a month = 4-month payback.",
        "example_cue": "عيوب نيها نزلت",
        "script": "قيسوا السرعة والنتايج. المقاييس السابقة زي الاحتواء السريع والإجراءات المتأكدة. المقاييس "
                  "اللاحقة زي نسبة العيوب والتكرار. ثبتوا التعريفات, علشان محدش يحسن رقم بإنه يغيره. عيوب "
                  "نيها نزلت من خمسين لخمستاشر, على نفس الكمية. نزول سبعين في المية. الحل كلف واحد فاصلة "
                  "اتنين لاك روبية, وبيوفر تلاتين ألف في الشهر. فبيرجع فلوسه في أربع شهور. فريقكم بيتابع "
                  "أنهي واحد النهارده?",
    },
    {
        "key": "p13", "num": 13, "title": "Case Study: Charging Failure",
        "points": [("Phone or tester? Test that first", "العطل كان في الموبايل"),
                   ("Retested on a second tester: still failed", "عادت اختبار الموبايلات الفاشلة"),
                   ("Worn pin on the assembly fixture", "كونكتور البطارية كان"),
                   ("Fix: new pins, life limits, setup check", "حلها كان")],
        "example": "The failed phones failed again on a second tester: the phones really were faulty.",
        "example_cue": "فشلوا هناك كمان",
        "script": "دي قضية نيها. العطل كان في الموبايل, ولا في جهاز الاختبار? عادت اختبار الموبايلات "
                  "الفاشلة على جهاز تاني. فشلوا هناك كمان, يعني الموبايلات بايظة فعلاً. السلسلة كانت كده. "
                  "كونكتور البطارية كان متركب نص تركيبة, علشان دبوس ياي دايب في تثبيتة التجميع الجديدة "
                  "مابيضغطوش للآخر. وكان دايب علشان مفيش فترة تغيير محددة. حلها كان دبابيس جديدة, وحدود "
                  "عمر, وفحص ضبط. كنتوا هتفحصوا جهاز الاختبار الأول?",
    },
    {
        "key": "p14", "num": 14, "title": "Set-Top Box & Audio",
        "points": [("Different products, different evidence", "المنتجات المختلفة محتاجة"),
                   ("Set-top box: HDMI soldering, firmware, tester", "في رسيفر"),
                   ("Audio: trace kit, packing sequence, scans", "في جهاز صوت"),
                   ("Deploy proven fixes to similar lines", "لما الحل يثبت")],
        "example": "Missing remote: the kit skipped it, then the carton closed without a remote scan.",
        "example_cue": "الكيت فوت الريموت",
        "script": "المنتجات المختلفة محتاجة أدلة مختلفة. في رسيفر مفيهوش صورة, هتفحصوا لحام الـ HDMI, "
                  "والفيرموير, وضبط جهاز الاختبار. وهتسألوا ليه فحص الشاشة في آخر الخط فوته. في جهاز صوت "
                  "ناقصه الريموت, هتتتبعوا الكيت, وترتيب التغليف, والسكانات. الكيت فوت الريموت. وبعدين "
                  "الكرتونة اتقفلت من غير سكان ريموت. لما الحل يثبت, طبقوه على الخطوط الشبيهة كمان. جاهزين "
                  "لخطة النشر?",
    },
    {
        "key": "p15", "num": 15, "title": "90-Day Deployment",
        "points": [("Pilot line + a few facilitators", "ابدأوا بخط تجريبي"),
                   ("Days 1–30: triggers, roles, templates", "في أول تلاتين يوم"),
                   ("Days 31–60: investigate, test hypotheses", "في التلاتين اللي بعدهم"),
                   ("Days 61–90: challenge, update, spread", "في آخر تلاتين")],
        "example": "Audit for real samples and verified links — not neat forms.",
        "example_cue": "راجعوا على عينات",
        "script": "خلوا Why-Why جزء من الإدارة كل يوم. ابدأوا بخط تجريبي عالي الخطورة, ودربوا كام مدرب. في "
                  "أول تلاتين يوم, حددوا المحفزات والأدوار والقوالب. في التلاتين اللي بعدهم, اعملوا تحقيقات "
                  "بجد واختبروا فرضياتكم. في آخر تلاتين, اختبروا الحلول, وحدثوا الضوابط, وانشروا الدروس. "
                  "راجعوا على عينات حقيقية وروابط متأكدة, مش ورق شيك. وافتكروا, اسألوا ليه لحد ما تثبتوا "
                  "السبب. وخلوه مستحيل يتكرر.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "flow", "items": [
        {"label": "Why?", "sub": "Backed by a fact", "icon": "search", "with": 0},
        {"label": "Why again?", "sub": "Five isn't a rule", "icon": "count", "with": 1},
        {"label": "A cause you can prove & control", "icon": "key", "tone": "good", "with": 2}],
        "then": {"type": "icons", "with": "example", "items": [
            {"label": "Connector seating", "icon": "pin", "with": "example"},
            {"label": "Board damage", "icon": "chip", "with": "example"},
            {"label": "Fixture contact", "icon": "wrench", "with": "example"},
            {"label": "Tester setup", "icon": "test", "with": "example"}]}},
    "p02": {"type": "icons", "items": [
        {"label": "Why-Why", "sub": "One tool of many", "icon": "search", "tone": "good", "with": 0},
        {"label": "Real place, real product", "icon": "walk", "with": 1},
        {"label": "Evidence for every why", "icon": "clipboard", "with": 2},
        {"label": "People are a clue", "icon": "person", "with": 3}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Operator forgot", "sub": "Not enough", "icon": "person", "with": "example"},
            {"label": "Check the feeder and sequence", "sub": "Facts", "icon": "search", "with": "example"}]}},
    "p03": {"type": "doc", "items": [
        {"label": "Problem statement · Line 2", "icon": "label", "with": 0},
        {"label": "What: charging failure at final test", "icon": "power", "with": 1},
        {"label": "When: after the 11:00 fixture change", "icon": "clock", "with": 1},
        {"label": "How many: 21 of 700 phones (3%)", "icon": "count", "with": 1},
        {"label": "Last known good: under 0.5%", "icon": "check", "with": 2}]},
    "p04": {"type": "flow", "items": [
        {"label": "Protect the customer", "icon": "shield", "with": 0},
        {"label": "Find the last known good", "icon": "search", "with": 1},
        {"label": "Hold stock: floor and system", "icon": "lock", "with": 2},
        {"label": "Reconcile every unit", "icon": "count", "tone": "good", "with": 3}]},
    "p05": {"type": "icons", "items": [
        {"label": "Failed vs known-good", "icon": "scale", "with": 0},
        {"label": "Settings, versions, lots", "icon": "gear", "with": 1},
        {"label": "Preserve the evidence", "icon": "camera", "with": 2},
        {"label": "Saw · source · meaning", "icon": "clipboard", "with": 3}]},
    "p06": {"type": "icons", "items": [
        {"label": "Start from the event", "icon": "search", "with": 0},
        {"label": "Each arrow: a claim to check", "icon": "check", "with": 1},
        {"label": "Facts, not labels", "icon": "cross", "tone": "bad", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Wrong carton label", "icon": "label", "tone": "bad", "with": "example"},
            {"label": "Old print job", "icon": "sequence", "with": "example"},
            {"label": "Software allowed it", "icon": "chip", "with": "example"},
            {"label": "Printer not linked to the scan", "icon": "barcode", "tone": "good", "with": "example"}]}},
    "p07": {"type": "icons", "items": [
        {"label": "Occurrence", "sub": "How it was made", "icon": "wrench", "with": 0},
        {"label": "Escape", "sub": "Why nobody caught it", "icon": "search", "with": 1},
        {"label": "System", "sub": "Why controls missed it", "icon": "gear", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Fixture allows partial seating", "sub": "Occurrence", "icon": "pin", "tone": "bad", "with": "example"},
            {"label": "Final test misses intermittent contact", "sub": "Escape", "icon": "test", "tone": "bad", "with": "example"},
            {"label": "A fix for each", "icon": "check", "tone": "good", "with": 3}]}},
    "p08": {"type": "icons", "items": [
        {"label": "Fishbone: 6 groups", "icon": "gear", "with": 0},
        {"label": "Pareto: rank by count", "icon": "chartUp", "with": 1},
        {"label": "Rare safety risks", "icon": "warning", "tone": "bad", "with": 2},
        {"label": "Guesses, not proof", "icon": "search", "with": 3}],
        "then": {"type": "bars", "label": "", "note": "Top two = 65% of defects", "with": "example", "items": [
            {"label": "Type 1", "value": 40, "tone": "bad", "with": "example"},
            {"label": "Type 2", "value": 25, "tone": "bad", "with": "example"},
            {"label": "Type 3", "value": 15, "with": "example"},
            {"label": "Type 4", "value": 12, "with": "example"},
            {"label": "Other", "value": 8, "with": "example"}]}},
    "p09": {"type": "steps", "items": [
        {"label": "Predict the change", "with": 0}, {"label": "Fix other factors", "with": 1},
        {"label": "Test good and bad", "with": 2}, {"label": "Across shifts", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Worn pins", "sub": "Failures followed", "icon": "pin", "with": "example"},
            {"label": "Good pins", "sub": "Same parts passed", "icon": "check", "with": "example"}]}},
    "p10": {"type": "ladder", "top": "STRONGEST", "bottom": "WEAKEST", "items": [
        {"label": "Keyed fixture, interlock", "icon": "key", "with": 1},
        {"label": "Presence sensor", "icon": "sensor", "with": 1},
        {"label": "Independent escape check", "icon": "search", "with": 2},
        {"label": "Retraining, reminders", "icon": "warning", "tone": "bad", "with": "example"}]},
    "p11": {"type": "icons", "items": [
        {"label": "Known-good", "icon": "check", "tone": "good", "with": 1},
        {"label": "Known-bad", "icon": "cross", "tone": "bad", "with": 1},
        {"label": "Boundary samples", "icon": "scale", "with": 1},
        {"label": "Recurrence and yield", "icon": "chartUp", "with": 2}],
        "then": {"type": "doc", "with": "example", "items": [
            {"label": "Closure rule · Line 2", "icon": "label", "with": "example"},
            {"label": "Zero repeats in 10 production days", "icon": "calendar", "with": "example"},
            {"label": "Challenge tests passed", "icon": "test", "with": "example"},
            {"label": "Every suspect unit accounted for", "icon": "count", "with": "example"},
            {"label": "Quality signs it off", "icon": "person", "with": "example"}]}},
    "p12": {"type": "icons", "items": [
        {"label": "Speed and results", "icon": "clock", "with": 0},
        {"label": "Leading: fast containment", "icon": "shield", "with": 1},
        {"label": "Lagging: defects, repeats", "icon": "chartDown", "with": 2},
        {"label": "Stable definitions", "icon": "scale", "with": 3}],
        "then": {"type": "compare", "before": {"label": "Before", "value": 50}, "after": {"label": "After", "value": 15},
                 "unit": "charging defects, same volume", "note": "A 70% drop · 4-month payback", "with": "example"}},
    "p13": {"type": "flow", "items": [
        {"label": "Phone or tester?", "icon": "search", "with": 0},
        {"label": "Second tester: still failed", "icon": "test", "with": 1},
        {"label": "Worn assembly-fixture pin, no replacement interval", "icon": "pin", "tone": "bad", "with": 2},
        {"label": "New pins, life limits, setup check", "icon": "check", "tone": "good", "with": 3}]},
    "p14": {"type": "icons", "items": [
        {"label": "Set-top box", "sub": "HDMI, firmware, tester", "icon": "chip", "with": 1},
        {"label": "Audio device", "sub": "Kit, sequence, scans", "icon": "wave", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Kit skipped the remote", "icon": "tray", "tone": "bad", "with": "example"},
            {"label": "Carton closed, no remote scan", "icon": "box", "tone": "bad", "with": "example"},
            {"label": "Spread the proven fix", "icon": "sequence", "tone": "good", "with": 3}]}},
    "p15": {"type": "timeline", "items": [
        {"label": "Triggers, roles, templates", "sub": "Days 1–30", "icon": "clipboard", "with": 1},
        {"label": "Investigate, test hypotheses", "sub": "31–60", "icon": "search", "with": 2},
        {"label": "Challenge, update, spread", "sub": "61–90", "icon": "chartUp", "with": 3}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p07",
        "question": "Final test didn't detect a half-seated battery connector. What kind of cause is that?",
        "options": ["Occurrence cause", "Escape cause", "System cause"],
        "correct": 1,
        "explanation": "The defect was made earlier (occurrence). The escape cause explains why the detection "
                       "barrier — here, final test — didn't catch it.",
        "q_script": "سؤال سريع. الاختبار النهائي ماكشفش كونكتور بطارية متركب نص تركيبة. ده سبب نوعه إيه? خدوا "
                    "ثواني.",
        "a_script": "ده سبب هروب. العيب اتعمل قبل كده. والهروب بيشرح ليه الفحص مامسكهوش.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "30 cartons got wrong labels and someone says “operator error”. What should the team do "
                    "FIRST?",
        "options": ["Retrain the operator and close it", "Contain suspect cartons, then ask why the process allowed it",
                    "Put a reminder sign at packing"],
        "correct": 1,
        "explanation": "Contain first, then find why the process allowed a wrong label at all. Retraining or a "
                       "sign relies on memory, so it rarely stops a repeat.",
        "q_script": "سؤال كمان, والمرة دي موقف. تلاتين كرتونة خدت ليبلات غلط, وحد قال غلطة عامل. الفريق يعمل "
                    "إيه الأول? فكروا شوية.",
        "a_script": "اعزلوا الكراتين المشبوهة الأول. واسألوا العملية سمحت بالغلط ليه. التدريب واللافتة "
                    "معتمدين عالذاكرة, فنادراً يمنعوا تكراره.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
