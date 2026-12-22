"""poka_yoke in Egyptian Arabic, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Egyptian Arabic neural female voice (ar-EG-SalmaNeural).

  bash tools/build_hindi.sh poka_yoke_arz --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "pk_arz"
NAME = "poka_yoke_arz"
LANG = "arz"
VOICE = "ar-EG-SalmaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Egyptian Arabic script for the voice. Longest first.
SPOKEN = {
    "Shigeo Shingo": "شيغيو شينغو",
    "Poka Yokes": "بوكا يوكي",
    "Poka Yoke": "بوكا يوكي",
    "Pareto": "باريتو",
    "QRQC": "كيو آر كيو سي",
    "FMEA": "إف إم إي إيه",
    "NVR": "إن في آر",
    "MES": "إم إي إس",
    "SOP": "إس أو بي",
    "PPM": "بي بي إم",
    "SMT": "إس إم تي",
    "BOM": "بي أو إم",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "تمانتاشر جهاز تسجيل فيديو اتشحنوا ناقصهم مسمار. العاملة كانت شاطرة وحريصة, بس هي بني "
    "آدم. حصلت معاكم قبل كده? في الدرس ده هتتعلموا Poka Yoke, يعني منع الأخطاء. هتشوفوا إزاي "
    "نصمم عملية يبقى فيها الغلط مستحيل, أو يتمسك فورًا. هنتابع ديفيا, مهندسة عمليات على خط "
    "تجميع NVR, وهي بتخلي الجودة ما تعتمدش على الذاكرة."
)
OUTRO_SCRIPT = (
    "يبقى, تلات حاجات تفتكروها. الأخطاء متوقعة, فصمموا العملية بحيث تمنعها. المنع أحسن من "
    "الكشف, والكشف أحسن من التحذير. وجربوا كل جهاز بعينات بايظة, عشان تتأكدوا إنه لسه شغال. "
    "ودي مهمتكم الأسبوع ده: لاقوا فحص واحد على خطكم بيعتمد على الذاكرة, وارسموا له Poka Yoke. "
    "برافو عليكم إنكم خلصتوا الدرس ده. الدرس الجاي هتتعلموا QRQC, التحكم السريع في الجودة."
)

# Each page: title, 2-5 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Poka Yoke Is",
        "points": [("Japanese for mistake-proofing", "Poka Yoke كلمة يابانية"),
                   ("Don't rely on memory", "ما تعتمدوش على إن حد"),
                   ("Wrong action impossible, or seen instantly", "صمموا العملية بحيث")],
        "example": "Divya replaced a 'check orientation' sticker with a keyed connector. A sticker warns. A "
                   "key prevents.",
        "example_cue": "خط ديفيا كان عليه ستيكر",
        "script": "الفكرة الأساسية كده. Poka Yoke كلمة يابانية معناها منع الأخطاء. ما تعتمدوش على إن حد "
                  "يفتكر يعمل الصح. صمموا العملية بحيث الغلط ما يحصلش, أو يبان فورًا. خط ديفيا كان عليه "
                  "ستيكر مكتوب فيه: اتأكدوا من اتجاه الكونكتور. شالته وحطت كونكتور بمفتاح ما يدخلش غير "
                  "بطريقة واحدة. الستيكر بيحذر, والمفتاح بيمنع. طب الفكرة دي جت منين?",
    },
    {
        "key": "p02", "num": 2, "title": "Error vs Defect",
        "points": [("From the Toyota Production System", "Poka Yoke طلعت"),
                   ("Error: the wrong action", "الغلطة هي الحركة الغلط"),
                   ("Defect: the bad product that follows", "العيب هو المنتج البايظ"),
                   ("Stop the error before it's a defect", "بنوقف الغلطة")],
        "example": "End-of-line inspection finds problems after the labor and parts are spent.",
        "example_cue": "فحص آخر الخط بيلاقي",
        "script": "Poka Yoke طلعت من نظام إنتاج تويوتا, على إيد المهندس Shigeo Shingo. فكرته الأساسية كانت "
                  "بسيطة: الغلطة والعيب حاجتين مختلفين. الغلطة هي الحركة الغلط, زي قلب الكونكتور. العيب هو "
                  "المنتج البايظ اللي بيطلع بعدها. إحنا بنوقف الغلطة قبل ما تبقى عيب. فحص آخر الخط بيلاقي "
                  "المشاكل بعد ما صرفنا الشغل والقطع. ليه نستنى كل ده?",
    },
    {
        "key": "p03", "num": 3, "title": "The Control Hierarchy",
        "points": [("1 Eliminate: asymmetric locating pins", "الأحسن, نلغي"),
                   ("2 Prevent: barcode interlock", "بعدها, نمنع"),
                   ("3 Detect and stop: missing-screw sensor", "وبعدين نكشف ونوقف"),
                   ("4 Warn: an alarm", "أضعف من كده"),
                   ("5 Inspect later — weakest", "والأضعف, نفحص بعدين")],
        "example": "Choose controls by how reliably they stop errors — not by how easy they are to install.",
        "example_cue": "اختاروا الضوابط على قد",
        "script": "مش كل الضوابط زي بعض. ده ترتيب القوة. الأحسن, نلغي فرصة الغلط, ببنوز توجيه مش متماثلة. "
                  "بعدها, نمنع الحركة الغلط, زي قفل بالباركود. وبعدين نكشف ونوقف, زي حساس بيلاقي مسمار "
                  "ناقص. أضعف من كده, إنذار. والأضعف, نفحص بعدين. اختاروا الضوابط على قد ما بتوقف الغلط "
                  "بثبات, مش على قد سهولة تركيبها. الفحص عندكم النهاردة في أنهي مستوى?",
    },
    {
        "key": "p04", "num": 4, "title": "Engineering Rules",
        "points": [("A positive pass signal, not 'no alarm'", "أولًا, دوروا على"),
                   ("Fail safe on power or sensor loss", "تانيًا, الضابط لازم يفشل بأمان"),
                   ("Bypass: rare, logged, time-limited", "تالتًا, أي تخطي"),
                   ("Test it with wrong conditions", "رابعًا, ما تقولوش")],
        "example": "Divya pulled the sensor cable during a trial. The fixture stayed locked.",
        "example_cue": "ديفيا شدت كابل الحساس",
        "script": "امشوا على أربع قواعد هندسية. أولًا, دوروا على إشارة نجاح واضحة, مش بس إن مفيش إنذار. "
                  "تانيًا, الضابط لازم يفشل بأمان. لو الكهربا أو الحساس راحوا, يقف. تالتًا, أي تخطي يبقى "
                  "نادر ومتسجل ومحدود بوقت. رابعًا, ما تقولوش إنه شغال غير لما تجربوه بظروف غلط. ديفيا شدت "
                  "كابل الحساس وقت التجربة, والفيكسشر فضل مقفول. طب إيه أنواع Poka Yoke الموجودة?",
    },
    {
        "key": "p05", "num": 5, "title": "Three Methods",
        "points": [("Contact: shape, size, position", "طريقة التلامس"),
                   ("Fixed value: the right count", "طريقة القيمة الثابتة"),
                   ("Motion step: the right sequence", "طريقة خطوات الحركة")],
        "example": "Orientation problem → contact. Missing part → fixed value. Scan, program, test, label in "
                   "order → motion step.",
        "example_cue": "عندكم مشكلة اتجاه",
        "script": "فيه تلات طرق كلاسيكية. طريقة التلامس بتفرق الصح من الغلط بالشكل أو المقاس أو المكان, زي "
                  "قالب مش متماثل. طريقة القيمة الثابتة بتراجع العدد, زي عداد عايز الست مسامير كلهم. طريقة "
                  "خطوات الحركة بتراجع الترتيب: سكان, برمجة, اختبار, وليبل. كلها ممكن تمنع أو تكشف. عندكم "
                  "مشكلة اتجاه? يبقى التلامس. قطعة ناقصة? يبقى القيمة الثابتة.",
    },
    {
        "key": "p06", "num": 6, "title": "Human Error Is Predictable",
        "points": [("Human errors are predictable", "أخطاء البني آدمين متوقعة"),
                   ("Skip, wrong part, reversed, out of order", "الناس بتنط خطوات"),
                   ("Ask what made it possible, not who", "فاسألوا إيه اللي خلى")],
        "example": "Wrong firmware → similar recipe names → model chosen by hand → MES scan not linked to "
                   "the programmer.",
        "example_cue": "ديفيا تتبعت الفيرموير الغلط",
        "script": "أخطاء البني آدمين متوقعة, فاتعاملوا معاها كمخاطر في النظام. الناس بتنط خطوات, أو تاخد "
                  "القطعة الغلط, أو تقلب حاجات, أو تعمل الخطوات من غير ترتيب. بيدخلوا ضبط غلط, أو يلخبطوا "
                  "الليبلات. فاسألوا إيه اللي خلى الغلط ممكن, مش مين عمله. ديفيا تتبعت الفيرموير الغلط لحد "
                  "وصفات أساميها شبه بعض. الموديل كان بيتختار باليد, وسكان MES ماكانش مربوط بجهاز البرمجة. "
                  "شايفين الحل خلاص?",
    },
    {
        "key": "p07", "num": 7, "title": "An 8-Step Design Method",
        "points": [("Define, observe, measure, find the cause", "حددوا العيب"),
                   ("Choose the simplest robust idea", "اختاروا أبسط"),
                   ("Prototype and challenge with bad parts", "اعملوا نموذج"),
                   ("Update the SOP, train, monitor", "وبعدين حدثوا ورقة SOP")],
        "example": "Agree success before installing: wrong parts rejected, good parts pass, pace still "
                   "holds.",
        "example_cue": "قبل ما تركبوا أي حاجة",
        "script": "اشتغلوا بفريق من أقسام مختلفة, وعلى تمن خطوات. حددوا العيب. شوفوا الشغل الحقيقي, ولاقوا "
                  "الغلط بيحصل فين. قيسوا نقطة البداية, ولاقوا السبب. اختاروا أبسط فكرة متينة. اعملوا "
                  "نموذج, وجربوه بقطع سليمة وبايظة. وبعدين حدثوا ورقة SOP, ودربوا, وكملوا متابعة. قبل ما "
                  "تركبوا أي حاجة, اتفقوا النجاح شكله إيه: القطع الغلط تترفض, والسليمة تعدي, وسرعتكم تفضل "
                  "زي ما هي.",
    },
    {
        "key": "p08", "num": 8, "title": "Assembly Applications",
        "points": [("Torque signal linked to the work order", "ربطت إشارة العزم بتاعة المفك"),
                   ("Fixture releases only when every screw is good", "الفيكسشر ما يفكش"),
                   ("Keyed connectors, gasket sensor", "وكمان حطت كونكتورات")],
        "example": "Missing screws: 18 in 10,000 → 1 in 10,000, about 94% fewer.",
        "example_cue": "المسامير الناقصة نزلت",
        "script": "يلا نروح خط تجميع ديفيا. المسامير الناقصة كانت أكبر مشكلة. ربطت إشارة العزم بتاعة المفك "
                  "بأمر الشغل. الفيكسشر ما يفكش غير لما كل مسمار ياخد نتيجة سليمة. الصينية الممغنطة ماكانتش "
                  "تقدر تضمن ده. المسامير الناقصة نزلت من تمانتاشر في كل عشرة آلاف لواحد. يعني أقل بحوالي "
                  "أربعة وتسعين في المية. وكمان حطت كونكتورات بمفتاح, وحساس للجوان قبل القفل. طب والبوردات "
                  "اللي جوه?",
    },
    {
        "key": "p09", "num": 9, "title": "SMT and Test Applications",
        "points": [("Every feeder reel scanned against the BOM", "فاعملوا سكان لكل بكرة فيدر"),
                   ("Program version checked before start", "راجعوا نسخة البرنامج"),
                   ("Serial bound to model, firmware, pass record", "في الاختبار, اربطوا كل"),
                   ("Network drop must never 'pass'", "واتأكدوا إن وقوع الشبكة")],
        "example": "Divya's tester can't print a label without a pass record for that serial.",
        "example_cue": "جهاز اختبار ديفيا ما يقدرش يطبع",
        "script": "على خط البوردات, الضبط الغلط ممكن يطلع آلاف العيوب بسرعة. فاعملوا سكان لكل بكرة فيدر "
                  "قصاد قايمة المواد. راجعوا نسخة البرنامج قبل ما المكنة تشتغل. في الاختبار, اربطوا كل "
                  "سيريال بالموديل والفيرموير وسجل النجاح بتاعه. جهاز اختبار ديفيا ما يقدرش يطبع ليبل من "
                  "غير السجل ده. واتأكدوا إن وقوع الشبكة عمره ما يعمل نجاح مزيف. جربتوا بتاعكم كده?",
    },
    {
        "key": "p10", "num": 10, "title": "Packing and Dispatch",
        "points": [("Serial scan + carton label match", "فاعملوا سكان للسيريال"),
                   ("Accessories counted before closing", "وعدوا الإكسسوارات"),
                   ("Weight checks have blind spots", "فحص الوزن بيساعد"),
                   ("Barcodes can be defeated", "الباركود مش منع أخطاء أوتوماتيك")],
        "example": "A wrong adapter weighed the same as the right one — a shaped kit tray caught it.",
        "example_cue": "ديفيا لقت أدابتر غلط",
        "script": "منتج مظبوط ممكن برضه يبقى شكوى عند التغليف. فاعملوا سكان للسيريال, وطابقوا ليبل "
                  "الكرتونة, وعدوا الإكسسوارات قبل ما العلبة تتقفل. فحص الوزن بيساعد, بس ليه نقط عمى. ديفيا "
                  "لقت أدابتر غلط وزنه زي الصح بالظبط. صينية كيت متشكلة هي اللي مسكته. وافتكروا, الباركود "
                  "مش منع أخطاء أوتوماتيك. الليبلات المكررة والتخطي اليدوي ممكن يبوظوه. طب يعني كل حل لازم "
                  "يبقى غالي?",
    },
    {
        "key": "p11", "num": 11, "title": "Low-Cost & Safe",
        "points": [("Simple: pins, guides, switches, trays", "بنوز, وموجهات, وليميت سويتشات"),
                   ("Never create a pinch point", "ممنوع أي جهاز"),
                   ("Quality sensors aren't safety systems", "وحساس الجودة العادي"),
                   ("Plan cleaning and calibration", "خططوا كمان لتنضيفه")],
        "example": "Divya's best device cost ₹1,200: two pins that stop the rear panel going on upside down.",
        "example_cue": "أحسن جهاز عند ديفيا كلفته",
        "script": "لأ خالص. كتير من أحسن Poka Yokes بسيطة. بنوز, وموجهات, وليميت سويتشات, وصواني عد, "
                  "ومحددات جو نو جو. أحسن جهاز عند ديفيا كلفته ألف ومتين روبية. اتنين بنوز بيمنعوا اللوح "
                  "الخلفي يتركب مقلوب. بس السلامة الأول. ممنوع أي جهاز يعمل نقطة زنق. وحساس الجودة العادي "
                  "مش نظام سلامة. خططوا كمان لتنضيفه ومعايرته. طب إزاي يستمر?",
    },
    {
        "key": "p12", "num": 12, "title": "FMEA, Control Plan & Audits",
        "points": [("FMEA: link to the failure mode", "في FMEA"),
                   ("Control plan: method and reaction", "في خطة التحكم"),
                   ("Standard work: pass signal, who resets", "في الشغل القياسي"),
                   ("Audit with a known bad sample", "ادوله عينة بايظة معروفة")],
        "example": "Divya feeds every device a known bad sample, every shift.",
        "example_cue": "ديفيا بتعمل كده كل وردية",
        "script": "دخلوا كل جهاز في نظام الجودة بتاعكم. في FMEA, اربطوه بنمط العطل اللي بيتحكم فيه. في خطة "
                  "التحكم, اكتبوا الطريقة ورد الفعل. في الشغل القياسي, وضحوا النجاح شكله إيه, ومين يقدر "
                  "يعمل ريسيت للجهاز. وبعدين راجعوه. ما تكتفوش إن الجهاز موجود. ادوله عينة بايظة معروفة, "
                  "واتأكدوا إنه بيرفضها. ديفيا بتعمل كده كل وردية. طب إزاي تقيسوا الفايدة?",
    },
    {
        "key": "p13", "num": 13, "title": "KPIs & Savings",
        "points": [("Defect PPM and escapes down", "عيوب PPM"),
                   ("First pass yield up", "نسبة النجاح من أول مرة لازم تزيد"),
                   ("Watch false rejects", "وخلوا بالكم من الرفض الغلط")],
        "example": "60,000 units/month, defects cut from 0.8% to 0.2% ≈ ₹65,000 saved a month, minus running "
                   "cost.",
        "example_cue": "خط ديفيا بيطلع",
        "script": "قيسوا النتيجة, وصحة الجهاز كمان. عيوب PPM والعيوب اللي بتوصل للعميل لازم تقل. نسبة "
                  "النجاح من أول مرة لازم تزيد. وخلوا بالكم من الرفض الغلط. حساس بيرفض وحدات سليمة على طول "
                  "بيخلي الناس تتخطاه. خط ديفيا بيطلع ستين ألف وحدة في الشهر. لما العيوب تنزل من حوالي واحد "
                  "في المية لربعها, بنوفر حوالي خمسة وستين ألف روبية في الشهر. وبعدين اطرحوا تكلفة التشغيل.",
    },
    {
        "key": "p14", "num": 14, "title": "90-Day Roadmap",
        "points": [("Weeks 1–2: top failure modes + baseline", "في أول أسبوعين"),
                   ("Weeks 3–4: design options, agree logic", "في الأسبوعين اللي بعدهم"),
                   ("Month 2: pilot one station", "في الشهر التاني"),
                   ("Month 3: document, train, copy", "في الشهر الأخير")],
        "example": "Test every wrong condition you know during the pilot.",
        "example_cue": "واختبروا كل ظرف غلط",
        "script": "دي خطة بسيطة لتسعين يوم. في أول أسبوعين, اختاروا أهم أنماط العطل من Pareto و FMEA, "
                  "وحددوا نقطة البداية. في الأسبوعين اللي بعدهم, صمموا البدايل واتفقوا على المنطق. في الشهر "
                  "التاني, جربوا على محطة واحدة, واختبروا كل ظرف غلط تعرفوه. في الشهر الأخير, حدثوا "
                  "المستندات, ودربوا الناس, وبعدين انقلوها لخطوط تانية. مين مسؤول عن كل جزء?",
    },
    {
        "key": "p15", "num": 15, "title": "Release Checklist",
        "points": [("Failure mode clear, with a baseline", "نمط العطل واضح"),
                   ("Safety and ergonomics reviewed", "السلامة والإرجونوميكس"),
                   ("Bad samples tested on every model", "اتجرب بعينات"),
                   ("Power loss, offline, bypass handled", "بيتعامل مع انقطاع الكهربا")],
        "example": "Production owns the station. Engineering designs it. Quality challenge-tests it.",
        "example_cue": "الإنتاج مسؤول عن المحطة",
        "script": "الإنتاج مسؤول عن المحطة. الهندسة بتصممها, والجودة بتعمل لها اختبار تحدي. قبل ما تطلقوا "
                  "أي جهاز, امشوا على تشيك ليست أخيرة. نمط العطل واضح, وليه نقطة بداية? السلامة "
                  "والإرجونوميكس اتراجعوا? اتجرب بعينات بايظة على كل موديل? بيتعامل مع انقطاع الكهربا, "
                  "والشغل أوفلاين, والتخطي? أحسن Poka Yoke بيخلي الصح طبيعي, والغلط مستحيل.",
    },
]

# The picture beside each page's boxes (same layouts and icons as English, Egyptian Arabic
# labels). Items appear with their box: `with` = box index or "example".
VISUALS = {
    "p01": {"type": "versus", "items": [
        {"label": "A sticker warns", "sub": "'Check orientation'", "icon": "sticker", "with": "example"},
        {"label": "A key prevents", "sub": "Fits only one way", "icon": "key", "with": "example"}]},
    "p02": {"type": "flow", "stop": {"after": 0, "label": "STOP HERE", "with": 3}, "items": [
        {"label": "Error", "sub": "The wrong action", "icon": "hand", "tone": "bad", "with": 1},
        {"label": "Defect", "sub": "The bad product", "icon": "cross", "tone": "bad", "with": 2},
        {"label": "Found at end of line", "sub": "Labor and parts already spent", "icon": "search", "tone": "bad", "with": "example"}]},
    "p03": {"type": "ladder", "items": [
        {"label": "Eliminate", "icon": "pin"}, {"label": "Prevent", "icon": "barcode"},
        {"label": "Detect and stop", "icon": "sensor"}, {"label": "Warn", "icon": "warning"},
        {"label": "Inspect later", "icon": "search"}]},
    "p04": {"type": "icons", "items": [
        {"label": "Positive pass", "icon": "check"}, {"label": "Fail safe", "icon": "power"},
        {"label": "Bypass logged", "icon": "lock"}, {"label": "Test wrong cases", "icon": "test"}]},
    "p05": {"type": "icons", "items": [
        {"label": "Contact", "sub": "Shape, size, position", "icon": "shape"},
        {"label": "Fixed value", "sub": "The right count", "icon": "count"},
        {"label": "Motion step", "sub": "The right order", "icon": "sequence"}]},
    "p06": {"type": "flow", "items": [
        {"label": "Similar recipe names", "icon": "sticker", "tone": "bad", "with": 2},
        {"label": "Model chosen by hand", "icon": "hand", "tone": "bad", "with": 2},
        {"label": "Wrong firmware", "icon": "chip", "tone": "bad", "with": 2},
        {"label": "Fix: link the MES scan", "sub": "to the programmer", "icon": "barcode", "tone": "good", "with": "example"}]},
    "p07": {"type": "steps", "items": [
        {"label": "Define", "with": 0}, {"label": "Observe", "with": 0},
        {"label": "Measure", "with": 0}, {"label": "Find the cause", "with": 0},
        {"label": "Choose an idea", "with": 1}, {"label": "Prototype", "with": 2},
        {"label": "Challenge it", "with": 2}, {"label": "Standardize", "with": 3}]},
    "p08": {"type": "assembly", "label": "Divya's NVR line: the fixture counts every screw",
            "then": {"type": "compare", "before": {"label": "Before", "value": 18}, "after": {"label": "After", "value": 1},
                     "unit": "missing screws per 10,000 units", "note": "about 94% fewer"}},
    "p09": {"type": "flow", "stop": {"after": 2, "label": "NO PASS, NO LABEL", "with": "example"}, "items": [
        {"label": "Reel scanned vs BOM", "icon": "barcode", "with": 0},
        {"label": "Program version checked", "icon": "chip", "with": 1},
        {"label": "Pass record per serial", "icon": "test", "with": 2},
        {"label": "Label prints", "icon": "label", "tone": "good", "with": "example"}]},
    "p10": {"type": "versus", "items": [
        {"label": "Weight check", "sub": "Wrong adapter, same weight", "icon": "scale", "with": "example"},
        {"label": "Shaped kit tray", "sub": "Wrong adapter can't fit", "icon": "tray", "with": "example"}]},
    "p11": {"type": "stat", "value": 1200, "prefix": "₹", "icon": "pin", "label": "Two locating pins",
            "unit": "No more rear panels fitted upside down"},
    "p12": {"type": "flow", "items": [
        {"label": "FMEA", "sub": "The failure mode", "icon": "clipboard"},
        {"label": "Control plan", "sub": "Method and reaction", "icon": "shield"},
        {"label": "Standard work", "sub": "Pass signal, who resets", "icon": "person"},
        {"label": "Audit", "sub": "A known bad sample", "icon": "test", "tone": "good"}]},
    "p13": {"type": "compare", "before": {"label": "Before", "value": 0.8}, "after": {"label": "After", "value": 0.2},
            "suffix": "%", "decimals": 1, "unit": "defect rate, 60,000 units a month", "note": "≈ ₹65,000 saved a month"},
    "p14": {"type": "timeline", "items": [
        {"label": "Failure modes + baseline", "sub": "W1–2", "span": 2, "icon": "search"},
        {"label": "Design options, agree logic", "sub": "W3–4", "span": 2, "icon": "gear"},
        {"label": "Pilot one station", "sub": "Month 2", "span": 4, "icon": "test"},
        {"label": "Document, train, copy", "sub": "Month 3", "span": 4, "icon": "clipboard"}]},
    "p15": {"type": "icons", "items": [
        {"label": "Production", "sub": "Owns the station", "icon": "person", "with": "example"},
        {"label": "Engineering", "sub": "Designs it", "icon": "gear", "with": "example"},
        {"label": "Quality", "sub": "Challenge-tests it", "icon": "shield", "with": "example"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "A fixture won't release until it counts all six screws. Which Poka Yoke method is this?",
        "options": ["Contact method", "Fixed-value method", "Motion-step method"],
        "correct": 1,
        "explanation": "It confirms the correct count, so it's the fixed-value method. Contact checks shape or "
                       "position; motion-step checks sequence.",
        "q_script": "سؤال سريع. فيكسشر مش بيفك غير لما يعد الست مسامير كلهم. ده أنهي طريقة Poka Yoke? خدوا "
                    "كام ثانية.",
        "a_script": "دي طريقة القيمة الثابتة, بتتأكد من العدد الصح. التلامس بيراجع الشكل, وخطوات الحركة "
                    "بتراجع الترتيب.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "A new gasket sensor rejects so many good units that operators start bypassing it. What "
                    "should the team do FIRST?",
        "options": ["Remove the sensor", "Discipline the operators",
                    "Control the bypass and fix the false rejects with verified samples",
                    "Add a reminder sign"],
        "correct": 2,
        "explanation": "False rejects invite bypass. Lock down the bypass, then improve positioning, lighting or "
                       "thresholds using known good and bad samples, and track the false-reject rate.",
        "q_script": "واحد كمان, والمرة دي موقف. حساس جوان جديد بيرفض وحدات سليمة كتير لدرجة إن الناس بدأوا "
                    "يتخطوه. الفريق يعمل إيه الأول? فكروا شوية.",
        "a_script": "اتحكموا في التخطي, وبعدين صلحوا الرفض الغلط. حسنوا ضبط الحساس بعينات سليمة وبايظة "
                    "معروفة. الرفض الغلط بيخلي الناس تتخطى الجهاز.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
