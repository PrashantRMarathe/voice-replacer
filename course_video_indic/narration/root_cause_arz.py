"""root_cause in Egyptian Arabic, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Egyptian Arabic neural female voice (ar-EG-SalmaNeural).

  bash tools/build_hindi.sh root_cause_arz --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "rc_arz"
NAME = "root_cause_arz"
LANG = "arz"
VOICE = "ar-EG-SalmaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Egyptian Arabic script for the voice. Longest first.
SPOKEN = {
    "Root Cause Analysis": "روت كوز أناليسيس",
    "Skill Training Matrix": "سكيل ترينينج ماتريكس",
    "Poka Yoke": "بوكا يوكي",
    "Ishikawa": "إيشيكاوا",
    "Pareto": "باريتو",
    "5W2H": "خمسة دبليو اثنين إتش",
    "QRQC": "كيو آر كيو سي",
    "FMEA": "إف إم إي إيه",
    "RCA": "آر سي إيه",
    "DOE": "دي أو إي",
    "MES": "إم إي إس",
    "SOP": "إس أو بي",
    "SKU": "إس كيه يو",
    "AOI": "إيه أو آي",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "ستة وتلاتين كاميرا فشلوا في اختبار الفوكس في صباح واحد. في ساعة, تلات أشخاص قالوا تلات "
    "إجابات. الفيكستشر. العدسة. جهاز الاختبار. مين صح? في الدرس ده هتتعلموا Root Cause "
    "Analysis. هتشوفوا إزاي تنتقلوا من العرض لسبب تقدروا تثبتوه, وتوقفوه نهائي. هنتابع "
    "لاكشمي, مهندسة جودة في مصنع كاميرات, وهي بتكتشف."
)
OUTRO_SCRIPT = (
    "يبقى تلات حاجات تفتكروها. حددوا المشكلة بوضوح, واحموا العميل الأول. اعتبروا كل سبب فرضية "
    "لحد ما اختبار يثبته. وصلحوا ليه حصل, وليه عدى. ومهمتكم الأسبوع ده. خدوا مشكلة مقفولة, "
    "وشوفوا هل سببها الجذري اتختبر فعلًا. شغل عظيم إنكم خلصتوا الدرس. الدرس الجاي هتتعلموا "
    "Skill Training Matrix."
)

# One story thread: Lakshmi's network-camera plant. Line 3: 36 of 1,200 units fail
# focus after the 10:00 changeover (3.0% vs 0.5% baseline); Line 2 has no failures.
# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What RCA Is",
        "points": [("Symptom: what you observe", "العرض هو"),
                   ("Mechanism: how it happened", "الآلية هي"),
                   ("Root cause: controllable, with evidence", "السبب الجذري")],
        "example": "Blurry image = the symptom. A wrong spacer might be the cause — not confirmed until it's "
                   "tested.",
        "example_cue": "على خط لاكشمي",
        "script": "الفكرة الأساسية. Root Cause Analysis تحقيق مبني على الأدلة في سبب الغلط. بيفصل تلات "
                  "حاجات. العرض هو اللي بتشوفوه. الآلية هي إزاي حصل. السبب الجذري حالة تقدروا تتحكموا فيها, "
                  "وعليها دليل. على خط لاكشمي, الصورة المهزوزة هي العرض. ممكن السبب فاصل غلط. بس مفيش حاجة "
                  "مؤكدة قبل الاختبار. ده بيدخل فين?",
    },
    {
        "key": "p02", "num": 2, "title": "RCA in the Quality System",
        "points": [("Detect a deviation", "الأول, بتكتشفوا"),
                   ("Contain to protect the customer", "بعدين تحتووه"),
                   ("Investigate with real data", "بعد كده, تحققوا"),
                   ("Correct, then verify over time", "تصلحوا الأسباب المؤكدة")],
        "example": "A successful sort protects the customer — it doesn't prove the cause is gone.",
        "example_cue": "الفرز الناجح بيحمي",
        "script": "RCA حلقة في دايرة مقفولة. الأول, بتكتشفوا الانحراف. بعدين تحتووه, علشان تحموا العميل. "
                  "بعد كده, تحققوا ببيانات حقيقية. تصلحوا الأسباب المؤكدة, وتتأكدوا من النتيجة مع الوقت. "
                  "وهي جنب QRQC والـ FMEA وخطط التحكم والـ Poka Yoke. ونقطة مهمة. الفرز الناجح بيحمي "
                  "العميل. بس هل بيثبت إن السبب راح? لأ خالص.",
    },
    {
        "key": "p03", "num": 3, "title": "Define: 5W2H & Is / Is Not",
        "points": [("Sharp, measurable problem", "بيبدأ بمشكلة واضحة"),
                   ("5W2H captures the facts", "استخدموا 5W2H"),
                   ("Is / Is Not: where it occurs, and doesn't", "اسمها هو, مش هو")],
        "example": "Line 3: 36 of 1,200 cameras failed focus after the 10:00 changeover. Line 2, another "
                   "fixture: none.",
        "example_cue": "وصف لاكشمي كان واضح",
        "script": "كل RCA كويس بيبدأ بمشكلة واضحة وتتقاس. استخدموا 5W2H لتسجيل الحقايق. وبعدين مقارنة قوية "
                  "اسمها هو, مش هو. المشكلة بتحصل فين, ومبتحصلش فين? وصف لاكشمي كان واضح. على خط تلاتة, ستة "
                  "وتلاتين من ألف ومتين كاميرا فشلوا في الفوكس. بدأت بعد تغيير الساعة عشرة. خط اتنين, "
                  "بفيكستشر مختلف, مفيهوش ولا واحدة. المقارنة دي بتقولكم إيه?",
    },
    {
        "key": "p04", "num": 4, "title": "Evidence & Traceability",
        "points": [("Gather evidence before changing settings", "اجمعوا الأدلة"),
                   ("Keep failed and known-good samples", "احتفظوا بالقطع الفاشلة"),
                   ("Pull MES records, test logs, alarms", "اسحبوا سجلات MES"),
                   ("Record every recent change", "سجلوا كل تغيير"),
                   ("Check gauge calibration", "واتأكدوا إن أجهزة القياس")],
        "example": "Lakshmi bagged ten failed and ten good cameras before anyone touched the fixture.",
        "example_cue": "لاكشمي شالت عشرة",
        "script": "بتشاور على التغيير. بس الأول, اجمعوا الأدلة قبل ما حد يغير أي إعداد. احتفظوا بالقطع "
                  "الفاشلة وعينات سليمة. اسحبوا سجلات MES وسجلات الاختبار وإنذارات المكن. سجلوا كل تغيير في "
                  "العدد والفيرموير والوصفة ولوط الخامة. واتأكدوا إن أجهزة القياس متعايرة قبل ما تثقوا في "
                  "فروق صغيرة. لاكشمي شالت عشرة فاشلين وعشرة سليمين. مهندس تاني يقدر يكرر نتايجكم من "
                  "أدلتكم?",
    },
    {
        "key": "p05", "num": 5, "title": "Pareto: Pick Your Battle",
        "points": [("Rank by count, cost or risk", "رتبوا العيوب"),
                   ("Sort and add the running %", "رتبوها"),
                   ("Split the top one by shift, station, supplier", "بعدين قسموا أكبرهم"),
                   ("Severe risks jump the queue", "خطر كبير على السلامة")],
        "example": "Wrong PCB 40 · missing screw 25 · focus 20 · label 10 · other 5 → top three = 85%.",
        "example_cue": "على خط لاكشمي, تلات",
        "script": "مع مشاكل كتير, Pareto بيساعدكم تختاروا. رتبوا العيوب بالعدد أو التكلفة أو الخطر. رتبوها, "
                  "واجمعوا النسبة التراكمية. أسباب قليلة غالبًا أغلب الخسارة. على خط لاكشمي, تلات عيوب "
                  "عملوا خمسة وتمانين في المية. بعدين قسموا أكبرهم بالوردية أو المحطة أو المورد. تحذير. خطر "
                  "كبير على السلامة أو العميل ليه الأولوية مهما كان ترتيبه. إزاي تتعمقوا?",
    },
    {
        "key": "p06", "num": 6, "title": "5 Why: Test the Chain",
        "points": [("Five isn't a rule", "خمسة مش قاعدة"),
                   ("Evidence for every link", "كل حلقة محتاجة دليل"),
                   ("Branch when there's more than one cause", "افتحوا فرع"),
                   ("Never stop at 'operator error'", "وماتقفوش أبدًا عند غلطة العامل")],
        "example": "Missing screw → cycle finished without confirming it → torque signal not linked to MES.",
        "example_cue": "خدوا مسمار ناقص",
        "script": "استخدموا الخمس ليه, كسلسلة ادعاءات لازم تتشيك. خمسة مش قاعدة. كل حلقة محتاجة دليل. "
                  "افتحوا فرع لما يكون فيه أكتر من سبب. وماتقفوش أبدًا عند غلطة العامل أو قلة التدريب. "
                  "اسألوا إيه في تصميم الشغل سمح بده. خدوا مسمار ناقص. المحطة سابت الدورة تخلص من غير ما "
                  "تأكد المسمار. ليه? إشارة العزم مكانتش مربوطة بـ MES. قصة مقنعة مش دليل. راجعتوا السجلات?",
    },
    {
        "key": "p07", "num": 7, "title": "Fishbone & the 6M",
        "points": [("Fishbone = Ishikawa diagram", "عضمة السمكة, أو رسم Ishikawa"),
                   ("People · machine · method", "الناس, المكنة, الطريقة"),
                   ("Material · measurement · environment", "الخامة, القياس والبيئة"),
                   ("It doesn't prove which cause is true", "عضمة السمكة مابتثبتش")],
        "example": "Lakshmi's fishbone: fixture wear, wrong recipe, lens tolerance, tester repeatability, "
                   "handling, heat.",
        "example_cue": "فريق لاكشمي ملاه",
        "script": "عضمة السمكة, أو رسم Ishikawa, بينظم أفكاركم. ليه ست فروع. الناس, المكنة, الطريقة, "
                  "الخامة, القياس والبيئة. فريق لاكشمي ملاه. تآكل الفيكستشر, وصفة غلط, تسامح العدسة, "
                  "تكرارية جهاز الاختبار, التداول, والحرارة. قايمة مشتبه فيهم ممتازة. بس النقطة المهمة. "
                  "عضمة السمكة مابتثبتش أنهي سبب صح. لكل فرع, تكتبوا الاختبار اللي يأكده أو يرفضه. إيه اللي "
                  "اتغير?",
    },
    {
        "key": "p08", "num": 8, "title": "Change Analysis & Fault Trees",
        "points": [("Change analysis: failing vs last stable", "ده تحليل التغيير"),
                   ("Fault tree: work back with AND / OR", "استخدموا شجرة الأعطال"),
                   ("Together ≠ cause", "حاجتين حصلوا مع بعض")],
        "example": "No picture escapes only if the firmware is wrong AND the interlock is missing.",
        "example_cue": "مسجل الفيديو يوصل",
        "script": "ده تحليل التغيير. تقارنوا حالة الفشل بآخر حالة مستقرة, وتكتبوا كل تغيير بينهم. للمشاكل "
                  "المعقدة, استخدموا شجرة الأعطال. بتشتغل بالعكس من العطل, بمنطق و, أو. مسجل الفيديو يوصل "
                  "للعميل من غير صورة بس لو الفيرموير غلط, والإنترلوك ناقص. بس خلوا بالكم. حاجتين حصلوا مع "
                  "بعض مش معناه إن واحدة سببت التانية. طب تثبتوه إزاي?",
    },
    {
        "key": "p09", "num": 9, "title": "Test Your Hypothesis",
        "points": [("Write a prediction", "اكتبوا توقع"),
                   ("One factor at a time, or a DOE", "غيروا عامل واحد"),
                   ("Enough samples, repeated", "استخدموا عينات كفاية"),
                   ("Check the gauge first", "واتأكدت من جهاز القياس الأول")],
        "example": "Approved vs suspect spacers, with the same camera, recipe and room.",
        "example_cue": "لاكشمي قارنت فواصل معتمدة",
        "script": "اكتبوا توقع. لو الفاصل غلط, فشل الفوكس لازم يزيد. بعدين اختبروه. غيروا عامل واحد في "
                  "المرة, أو تجربة مخططة اسمها DOE لما العوامل تتداخل. استخدموا عينات كفاية, وكرروا "
                  "التجربة. لاكشمي قارنت فواصل معتمدة ومشكوك فيها, بنفس الكاميرا والوصفة والأوضة. واتأكدت "
                  "من جهاز القياس الأول. لو القياس بيتذبذب كتير, حتى الفرق الحقيقي يستخبى. جاهزين للحل?",
    },
    {
        "key": "p10", "num": 10, "title": "Contain vs Correct vs Prevent",
        "points": [("Contain: protect the customer now", "الاحتواء بيحمي"),
                   ("Correct: remove the verified cause", "الإجراء التصحيحي بيشيل"),
                   ("Prevent: spread to similar lines", "والإجراء الوقائي"),
                   ("Fix the escape cause too", "وصلحوا سبب التسريب")],
        "example": "Wrong board: scan the held stock → add an MES match → copy it to other variants.",
        "example_cue": "لبورد غلط",
        "script": "افصلوا تلات إجراءات. الاحتواء بيحمي العميل دلوقتي. الإجراء التصحيحي بيشيل السبب المؤكد. "
                  "والإجراء الوقائي بينشر الدرس للخطوط الشبيهة. وصلحوا سبب التسريب كمان, بإنترلوك أو فحص "
                  "وجود. لبورد غلط, تعملوا سكان للمخزون المحجوز. بعدين تضيفوا مطابقة MES, وتنقلوها لباقي "
                  "الأنواع. قاعدة واحدة. ماتفرجوش عن المحجوز لمجرد إن الحل اتطلب. إزاي تخلوه يدوم?",
    },
    {
        "key": "p11", "num": 11, "title": "Link to FMEA & Poka Yoke",
        "points": [("Link each cause to a failure mode", "اربطوا كل سبب مؤكد"),
                   ("Update the control plan", "حدثوا خطة التحكم"),
                   ("Validate Poka Yoke: good, bad, borderline", "اعتمدوا أي Poka"),
                   ("Update SOP, training, audits", "بعدين حدثوا الـ SOP")],
        "example": "Ask: does the new control prevent the error, detect it, or only make it visible?",
        "example_cue": "التحكم الجديد بيمنع",
        "script": "رجعوا اللي اتعلمتوه للنظام. اربطوا كل سبب مؤكد بنمط فشل في الـ FMEA, وقيموا الخطر تاني. "
                  "حدثوا خطة التحكم بالطريقة ورد الفعل والمسؤول. اعتمدوا أي Poka Yoke بقطع سليمة وقطع بايظة "
                  "وقطع على الحدود. بعدين حدثوا الـ SOP والتدريب وأسئلة المراجعة. اسألوا نفسكم سؤال. التحكم "
                  "الجديد بيمنع الغلط, ولا بيكشفه, ولا بس بيخليه باين?",
    },
    {
        "key": "p12", "num": 12, "title": "RCA Metrics",
        "points": [("Don't count closed forms as success", "ماتعلنوش النجاح"),
                   ("Defect rate ≠ first pass yield", "تابعوا نسبة العيوب"),
                   ("Track repeats after closure", "تابعوا المشاكل بترجع"),
                   ("Cost and payback", "بس تكلفته كام")],
        "example": "60 → 12 defects per 20,000: an 80% cut. ₹90,000 control saving ₹15,000/month = 6-month "
                   "payback.",
        "example_cue": "تحكم بيقلل العيوب",
        "script": "قيسوا جودة تحقيقاتكم, وأثرها على الشغل. ماتعلنوش النجاح لمجرد إن استمارة اتقفلت. تابعوا "
                  "نسبة العيوب, ونسبة النجاح من أول مرة, بس ماتخلطوش بينهم. تابعوا المشاكل بترجع قد إيه بعد "
                  "القفل. تحكم بيقلل العيوب تمانين في المية شكله ممتاز. بس تكلفته كام, وبيرجع فلوسه في قد "
                  "إيه? بتاع لاكشمي رجع فلوسه في ست شهور. دلوقتي, حالتها كاملة.",
    },
    {
        "key": "p13", "num": 13, "title": "Case Study: Focus Failure",
        "points": [("Held every camera since the last good first-off", "لاكشمي حجزت كل كاميرا"),
                   ("Four suspects: spacer, recipe, seating, tester", "فريقها حدد أربع"),
                   ("Measured, compared logs, cross-over test", "قاسوا الفواصل"),
                   ("Keyed spacer + fixture scan linked to recipe", "الحل كان فاصل بمفتاح")],
        "example": "Swapping spacers moved the failures. Swapping testers didn't. That was the proof.",
        "example_cue": "تبديل الفواصل نقل",
        "script": "لاكشمي حجزت كل كاميرا من آخر أول قطعة معتمدة. فريقها حدد أربع مشتبه فيهم. سمك الفاصل, "
                  "عدم تطابق الوصفة, تركيب العدسة, وانحراف جهاز الاختبار. قاسوا الفواصل, وقارنوا السجلات, "
                  "وعملوا اختبار تبديل. تبديل الفواصل نقل الفشل. تبديل الأجهزة لأ. بقى عندهم دليل. الحل كان "
                  "فاصل بمفتاح, وسكان للفيكستشر مربوط بالوصفة. كنتوا هتحتاجوا أنهي دليل?",
    },
    {
        "key": "p14", "num": 14, "title": "Two More Cases: SMT & Label",
        "points": [("Board line: wrong component placed", "على خط البوردات"),
                   ("Fix: feeder interlock against the BOM", "الحل كان إنترلوك للفيدر"),
                   ("Packing: carton label ≠ device", "في التغليف"),
                   ("Fix: box can't close until all match", "الحل ده منع")],
        "example": "Both fixes were challenge-tested before closure.",
        "example_cue": "الحلين اتختبروا",
        "script": "حالتين أقصر بيوروا نفس النمط. على خط البوردات, اتركبت قطعة غلط. الفريق قارن قايمة "
                  "المواد, وضبط الفيدر, وباركود البكرة, وصور AOI. الحل كان إنترلوك للفيدر على القايمة. في "
                  "التغليف, ليبل الكرتونة مكانش مطابق للجهاز. الحل ده منع قفل الكرتونة لحد ما السيريال والـ "
                  "SKU والليبل يتطابقوا. الحلين اتختبروا بتحدي. تقدروا تثبتوا إن كل وحدة مشكوك فيها اتلقت?",
    },
    {
        "key": "p15", "num": 15, "title": "90-Day Deployment",
        "points": [("Days 1–30: triggers, roles, forms, pilots", "في أول تلاتين يوم"),
                   ("Days 31–60: train, investigate", "في التلاتين التانية"),
                   ("Days 61–90: audit, update FMEA, expand", "في آخر تلاتين"),
                   ("Closure: reconciled, verified, tested", "قبل ما تقفلوا أي مشكلة")],
        "example": "Make RCA a routine, not a one-time workshop.",
        "example_cue": "خلوا الـ RCA روتين",
        "script": "خلوا الـ RCA روتين, مش ورشة وخلاص. في أول تلاتين يوم, حددوا المحفزات والأدوار والنماذج "
                  "ومناطق التجربة. في التلاتين التانية, دربوا الفرق, واعملوا تحقيقات حقيقية. في آخر تلاتين, "
                  "راجعوا النتايج, وحدثوا الـ FMEA وخطط التحكم, ووسعوا. قبل ما تقفلوا أي مشكلة, راجعوها. "
                  "الاحتواء اتسوى? الأسباب اتأكدت, والإجراءات اتختبرت? أثبتوا السبب, وامنعوه.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "flow", "items": [
        {"label": "Symptom", "sub": "A blurry image", "icon": "camera", "tone": "bad"},
        {"label": "Mechanism", "sub": "How it happened", "icon": "gear"},
        {"label": "Root cause", "sub": "A wrong spacer? Test it first", "icon": "search"}]},
    "p02": {"type": "flow", "items": [
        {"label": "Detect", "icon": "sensor"}, {"label": "Contain", "icon": "lock"},
        {"label": "Investigate with data", "icon": "search"},
        {"label": "Correct, verify over time", "icon": "check", "tone": "good"}]},
    "p03": {"type": "compare", "before": {"label": "Line 3", "value": 36}, "after": {"label": "Line 2", "value": 0},
            "unit": "focus failures after the changeover (Line 2 has another fixture)",
            "note": "Is / Is Not points at the fixture", "with": "example"},
    "p04": {"type": "icons", "items": [
        {"label": "Evidence first", "icon": "search"}, {"label": "Failed + good samples", "icon": "box"},
        {"label": "Logs and alarms", "icon": "clipboard"}, {"label": "Recent changes", "icon": "sequence"},
        {"label": "Calibration", "icon": "scale"}]},
    "p05": {"type": "bars", "label": "", "note": "Top three = 85% of defects", "items": [
        {"label": "Wrong PCB", "value": 40, "tone": "bad", "with": "example"},
        {"label": "Missing screw", "value": 25, "tone": "bad", "with": "example"},
        {"label": "Focus", "value": 20, "tone": "bad", "with": "example"},
        {"label": "Label", "value": 10, "with": "example"},
        {"label": "Other", "value": 5, "with": "example"}]},
    "p06": {"type": "icons", "items": [
        {"label": "Five isn't a rule", "icon": "count"}, {"label": "Evidence per link", "icon": "search"},
        {"label": "Branch when needed", "icon": "sequence"}, {"label": "Never 'operator error'", "icon": "cross", "tone": "bad"}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "A missing screw", "icon": "screw", "tone": "bad", "with": "example"},
            {"label": "Why? The cycle finished anyway", "icon": "sequence", "with": "example"},
            {"label": "Why? Torque not linked to MES", "icon": "chip", "with": "example"}]}},
    "p07": {"type": "icons", "items": [
        {"label": "People", "sub": "Handling", "icon": "person", "with": 1},
        {"label": "Machine", "sub": "Fixture wear", "icon": "gear", "with": 1},
        {"label": "Method", "sub": "Wrong recipe", "icon": "clipboard", "with": 1},
        {"label": "Material", "sub": "Lens tolerance", "icon": "box", "with": 2},
        {"label": "Measurement", "sub": "Tester repeatability", "icon": "scale", "with": 2},
        {"label": "Environment", "sub": "Heat", "icon": "wave", "with": 2}]},
    "p08": {"type": "icons", "items": [
        {"label": "Change analysis", "sub": "Failing vs last stable", "icon": "sequence", "with": 0},
        {"label": "Fault tree", "sub": "AND / OR, worked backward", "icon": "gear", "with": 1}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Firmware is wrong", "icon": "chip", "tone": "bad", "with": "example"},
            {"label": "AND the interlock is missing", "icon": "lock", "tone": "bad", "with": "example"},
            {"label": "A no-picture unit escapes", "icon": "box", "tone": "bad", "with": "example"}]}},
    "p09": {"type": "icons", "items": [
        {"label": "Write a prediction", "icon": "clipboard"}, {"label": "One factor, or a DOE", "icon": "gear"},
        {"label": "Enough samples", "icon": "stack"}, {"label": "Check the gauge", "icon": "scale"}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Suspect spacer", "sub": "Same camera, recipe, room", "icon": "shape"},
            {"label": "Approved spacer", "sub": "Same camera, recipe, room", "icon": "shape"}]}},
    "p10": {"type": "flow", "items": [
        {"label": "Contain", "sub": "Scan the held stock", "icon": "lock"},
        {"label": "Correct", "sub": "Add an MES match", "icon": "barcode"},
        {"label": "Prevent", "sub": "Copy it to other variants", "icon": "sequence", "tone": "good"}]},
    "p11": {"type": "icons", "items": [
        {"label": "FMEA", "icon": "clipboard"}, {"label": "Control plan", "icon": "shield"},
        {"label": "Validate Poka Yoke", "icon": "test"}, {"label": "SOP, training, audits", "icon": "person"}],
        "then": {"type": "ladder", "top": "BEST", "bottom": "WEAKEST", "with": "example", "items": [
            {"label": "Prevents the error", "icon": "key", "with": "example"},
            {"label": "Detects it", "icon": "sensor", "with": "example"},
            {"label": "Only makes it visible", "icon": "search", "with": "example"}]}},
    "p12": {"type": "icons", "items": [
        {"label": "Closed form ≠ success", "icon": "cross", "tone": "bad"},
        {"label": "Defect rate vs FPY", "icon": "chartUp"},
        {"label": "Repeats after closure", "icon": "sequence"}, {"label": "Cost and payback", "icon": "calendar"}],
        "then": {"type": "compare", "before": {"label": "Before", "value": 60}, "after": {"label": "After", "value": 12},
                 "unit": "defects per 20,000 cameras", "note": "80% fewer, 6-month payback", "with": "example"}},
    "p13": {"type": "flow", "items": [
        {"label": "Hold since the last good first-off", "icon": "lock"},
        {"label": "Four suspects listed", "icon": "search"},
        {"label": "Cross-over test", "sub": "Spacers moved it; testers didn't", "icon": "test"},
        {"label": "Keyed spacer + fixture scan", "icon": "key", "tone": "good"}]},
    "p14": {"type": "icons", "items": [
        {"label": "Wrong component", "sub": "Board line", "icon": "chip", "tone": "bad"},
        {"label": "Feeder interlock", "sub": "Checked against the BOM", "icon": "lock", "tone": "good"},
        {"label": "Label ≠ device", "sub": "Packing", "icon": "label", "tone": "bad"},
        {"label": "Box can't close", "sub": "Until all three match", "icon": "box", "tone": "good"}]},
    "p15": {"type": "timeline", "items": [
        {"label": "Triggers, roles, forms, pilots", "sub": "Days 1–30", "icon": "clipboard", "with": 0},
        {"label": "Train, run real investigations", "sub": "31–60", "icon": "person", "with": 1},
        {"label": "Audit, update FMEA, expand", "sub": "61–90", "icon": "chartUp", "with": 2}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p07",
        "question": "A team's fishbone diagram lists six possible causes. What does it prove?",
        "options": ["The biggest branch is the root cause", "Nothing yet — each cause must be tested",
                    "All six causes are true"],
        "correct": 1,
        "explanation": "A fishbone organizes hypotheses. It proves nothing until each candidate is confirmed or "
                       "rejected by a test.",
        "q_script": "سؤال سريع. عضمة السمكة بتاعة فريق فيها ست أسباب محتملة. بتثبت إيه? خدوا كام ثانية.",
        "a_script": "لسه ولا حاجة. عضمة السمكة قايمة فرضيات. كل واحدة لازم تتختبر قبل ما تسموها سبب.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "A wrong-PCB defect is found. The new MES interlock has been ordered but isn't installed. "
                    "Can the held WIP be released?",
        "options": ["Yes — the fix is on its way", "No — release only after screening and authorized disposition",
                    "Yes, if the operator is retrained", "Yes, if the next shift is told"],
        "correct": 1,
        "explanation": "Ordering a fix doesn't protect the customer. Held stock is released only after it's "
                       "screened and dispositioned through the Quality process.",
        "q_script": "كمان سؤال, وده موقف. اتلقى عيب بورد غلط. الإنترلوك الجديد اتطلب, بس لسه ماتركبش. ينفع "
                    "نفرج عن المخزون المحجوز? فكروا شوية.",
        "a_script": "لأ. افرجوا عنه بس بعد الفرز, وقرار معتمد. طلب الحل مابيحميش العميل.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
