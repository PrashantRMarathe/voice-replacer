"""muda_mura_muri in Egyptian Arabic, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Egyptian Arabic neural female voice (ar-EG-SalmaNeural).

  bash tools/build_hindi.sh muda_mura_muri_arz --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "mm_arz"
NAME = "muda_mura_muri_arz"
LANG = "arz"
VOICE = "ar-EG-SalmaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Egyptian Arabic script for the voice. Longest first.
SPOKEN = {
    "Next Inspection": "نكست إنسبكشن",
    "Poka Yoke": "بوكا يوكي",
    "TIMWOODS": "تيم وودز",
    "Heijunka": "هيجونكا",
    "Gemba": "غيمبا",
    "CCTV": "سي سي تي في",
    "SMED": "سميد",
    "TAKT": "تاكت",
    "Muda": "مودا",
    "Mura": "مورا",
    "Muri": "موري",
    "TPM": "تي بي إم",
    "WIP": "دبليو آي بي",
    "3M": "ثلاثة إم",
    "5S": "خمسة إس",
    "M": "إم",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "الساعة ستة. الوردية بتخلص كمان ساعة, وخط سانجاي متأخر أربعين كاميرا. الكل بيجري. الغلطات "
    "بتتكوم عند الاختبار. وبكرة تتكرر. حصلت معاكم? في الدرس ده هتتعلموا الـ 3M في اللين: Muda "
    "وMura وMuri. هتشوفوا إزاي الهدر وعدم الانتظام والحمل الزيادة بيغذوا بعض. وهنتابع سانجاي, "
    "مشرف خط كاميرات CCTV, وهو بيكسر الدايرة دي."
)
OUTRO_SCRIPT = (
    "يبقى نفتكر تلات حاجات. الـ Muda هدر, والـ Mura عدم انتظام, والـ Muri حمل زيادة. بيغذوا "
    "بعض, فحسنوهم مع بعض. والهدف تدفق ثابت, مش ناس بتشتغل أسرع. ومهمتكم الأسبوع ده. امشوا ورا "
    "منتج واحد على خطكم, وعلّموا مثال لكل M. شغل عظيم إنكم خلصتوا الدرس. الجاي, هتتعلموا Next "
    "Inspection, حماية العملية اللي بعدكم."
)

# One story thread: Sanjay's CCTV camera assembly line. Big work-order releases,
# WIP waves before test, walking for parts, end-of-shift rush and overtime.
# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "Meet the 3M",
        "points": [("Muda: waste — no value for the customer", "الـ Muda هي الهدر"),
                   ("Mura: unevenness — load swings up and down", "الـ Mura هي عدم الانتظام"),
                   ("Muri: overburden — beyond safe capacity", "الـ Muri هي الحمل الزيادة")],
        "example": "Sanjay's line, in one hour: operators wait for kits (Muda), output swings (Mura), then "
                   "everyone rushes (Muri).",
        "example_cue": "على خط سانجاي",
        "script": "الفكرة الأساسية. اللين بيدور على تلات أعداء للتدفق. الـ Muda هي الهدر, شغل مابيزودش قيمة "
                  "للزبون. الـ Mura هي عدم الانتظام, حمل بيطلع وينزل. الـ Muri هي الحمل الزيادة, إنكم "
                  "تطلبوا من الناس أو المكن أكتر من طاقتهم بأمان. على خط سانجاي, التلاتة باينين في ساعة "
                  "واحدة. العمال مستنيين الطقم, الإنتاج بيتأرجح, والكل بيجري. طب تبدأوا بأنهي واحد?",
    },
    {
        "key": "p02", "num": 2, "title": "How the 3M Connect",
        "points": [("You can't fix them one at a time", "ماينفعش تصلحوهم"),
                   ("Mura creates Muri, Muri creates Muda", "الـ Mura غالباً بتعمل"),
                   ("Chase only the waste and it comes back", "لو طاردتوا الهدر بس")],
        "example": "Monday's huge batch (Mura) → operators and tester rushed (Muri) → defects, rework, "
                   "overtime (Muda).",
        "example_cue": "مخطط سانجاي نزّل",
        "script": "المفاجأة. ماينفعش تصلحوهم واحد واحد. الـ Mura غالباً بتعمل Muri, والـ Muri بتعمل Muda. "
                  "مخطط سانجاي نزّل دفعة ضخمة يوم الاتنين الصبح. دي Mura. علشان يلحقوا, العمال استعجلوا "
                  "والفاحص مارتاحش. دي Muri. بعدها عيوب وإعادة شغل وأوفر تايم. دي Muda. لو طاردتوا الهدر "
                  "بس, هيرجع على طول. يلا نبص على كل واحد, نبدأ بالهدر.",
    },
    {
        "key": "p03", "num": 3, "title": "Muda: The Value Test",
        "points": [("Does it change the product the customer needs?", "الخطوة دي بتغير"),
                   ("Is it done right the first time?", "معمولة صح"),
                   ("Would the customer pay for it?", "الزبون هيدفع تمنها"),
                   ("If not — challenge it", "لو الإجابة لأ")],
        "example": "Fitting the lens adds value. Walking to fetch labels, waiting for a kit and testing "
                   "twice do not.",
        "example_cue": "على خط سانجاي, تركيب العدسة",
        "script": "إزاي تلاقوا الهدر? اختبار قيمة بسيط. الخطوة دي بتغير المنتج بشكل الزبون محتاجه? معمولة "
                  "صح من أول مرة? الزبون هيدفع تمنها وهو مبسوط? لو الإجابة لأ, ناقشوها. على خط سانجاي, "
                  "تركيب العدسة قيمة. المشي لجيب الليبلات لأ. ولا استنا الطقم, ولا اختبار الكاميرا مرتين. "
                  "بس هل تقدروا تشيلوا كل خطوة بتسقط في الاختبار?",
    },
    {
        "key": "p04", "num": 4, "title": "Necessary vs Pure Waste",
        "points": [("Type 1: needed today — simplify it", "فيه خطوات مابتزودش قيمة"),
                   ("Type 2: pure waste — remove it", "النوع التاني هدر صافي"),
                   ("Never call a person waste", "عمر ما بني آدم يبقى هدر")],
        "example": "Type 1: a required safety check. Type 2: typing the same serial into two systems.",
        "example_cue": "زي فحص أمان إجباري",
        "script": "مش دايماً. فيه خطوات مابتزودش قيمة, بس محتاجينها النهارده. زي فحص أمان إجباري. ده هدر من "
                  "النوع الأول. بسطوه, أو غيروا التصميم علشان مايبقاش لازم. النوع التاني هدر صافي, زي كتابة "
                  "نفس السيريال في نظامين. شيلوه. وفيه قاعدة لازم تمسكوا فيها. عمر ما بني آدم يبقى هدر. "
                  "الهدر في العملية. شغلكم تخلوا الشغل أسهل وآمن. طب الهدر شكله إيه?",
    },
    {
        "key": "p05", "num": 5, "title": "The 8 Wastes: TIMWOODS",
        "points": [("Transport · Inventory · Motion · Waiting", "النقل, والمخزون"),
                   ("Overproduction · Over-processing", "الإنتاج الزيادة, والتشغيل الزيادة"),
                   ("Defects · unused Skills", "العيوب, والمهارات المش مستغلة"),
                   ("Waste walk: follow one product", "سانجاي عمل جولة هدر")],
        "example": "Sanjay's waste walk: 3 kit waits in 2 hours, long walks for labels, a wall of WIP before "
                   "test.",
        "example_cue": "تلات مرات انتظار للطقم",
        "script": "افتكروا التمن أنواع هدر بكلمة, TIMWOODS. النقل, والمخزون, والحركة, والانتظار. الإنتاج "
                  "الزيادة, والتشغيل الزيادة. العيوب, والمهارات المش مستغلة. سانجاي عمل جولة هدر. مشي ورا "
                  "كاميرا من التجهيز للتغليف, وكتب اللي شافه. تلات مرات انتظار للطقم في ساعتين. مشي طويل "
                  "لليبلات. وحيطة WIP قدام الاختبار. وعلى خطكم, أنهي الأول?",
    },
    {
        "key": "p06", "num": 6, "title": "Mura: Unevenness",
        "points": [("Big batches, then nothing", "دفعات كبيرة تيجي"),
                   ("الخامات بتيجي متقطعة", "الخامات بتيجي"),
                   ("Same job, different methods", "عاملين بيعملوا"),
                   ("Averages hide the peaks and valleys", "المتوسط باين كويس")],
        "example": "Sanjay's hourly board: 60, then 105, then 70. The average looks fine; the line doesn't.",
        "example_cue": "بصوا لوحة سانجاي",
        "script": "دلوقتي, الـ Mura. عدم انتظام في الطلب أو الحمل أو التدفق. دفعات كبيرة تيجي, وبعدها ولا "
                  "حاجة. الخامات بتيجي متقطعة. عاملين بيعملوا نفس الشغل بطريقتين. بصوا لوحة سانجاي كل ساعة. "
                  "ستين, ومية وخمسة, وسبعين. المتوسط باين كويس. بس خطكم مابيعيشش في المتوسطات. بيعيش في "
                  "القمم والقيعان. والقمم بتضغط على حد. مين اللي بيدفع?",
    },
    {
        "key": "p07", "num": 7, "title": "Muri: Overburden",
        "points": [("People: lifting, reaches, alarms, too little training", "للناس, شيل تقيل"),
                   ("Machines: past rated load, skipped maintenance", "للمكن, تشغيل"),
                   ("Leads to fatigue, errors, breakdowns", "الـ Muri بتجيب تعب")],
        "example": "An operator reaches above shoulder height 120 times an hour; the tester runs through "
                   "every break.",
        "example_cue": "عاملة عند سانجاي",
        "script": "الناس والمكن بيدفعوا. دي Muri, الحمل الزيادة. للناس, شيل تقيل, ومد إيد بوضع غلط, "
                  "وإنذارات كتير, أو تدريب قليل. للمكن, تشغيل فوق الحمل المقنن, وتفويت الصيانة علشان "
                  "الإنتاج. عاملة عند سانجاي بتمد إيدها فوق كتفها مية وعشرين مرة في الساعة. والفاحص شغال "
                  "طول البريكات. الـ Muri بتجيب تعب وغلطات وأعطال. طب التلاتة بيتجمعوا إزاي?",
    },
    {
        "key": "p08", "num": 8, "title": "When All Three Collide",
        "points": [("4 hours of demand in one release", "طلب أربع ساعات"),
                   ("Stations built ahead — WIP piled up", "أول محطات اشتغلت قدام"),
                   ("Test became the bottleneck", "الاختبار بقى عنق الزجاجة"),
                   ("Overtime, rushing, defects, rework", "المشرفين زودوا ناس")],
        "example": "Looked like 'low test capacity'. Really: uneven release (Mura) + rushing (Muri) + rework "
                   "(Muda).",
        "example_cue": "كأنها مشكلة طاقة اختبار",
        "script": "اللي حصل يوم الاتنين. طلب أربع ساعات نزل مرة واحدة. أول محطات اشتغلت قدام, والـ WIP "
                  "اتكوم. الاختبار بقى عنق الزجاجة. المشرفين زودوا ناس وأوفر تايم. العمال استعجلوا, العيوب "
                  "زادت, وإعادة الشغل حملت الاختبار أكتر. كأنها مشكلة طاقة اختبار. بس تقدروا تشوفوا الـ M "
                  "التلاتة في القصة دي. طب تلاقوهم إزاي على خطكم?",
    },
    {
        "key": "p09", "num": 9, "title": "Finding 3M at the Gemba",
        "points": [("Watch before you change anything", "واتفرجوا قبل ما تغيروا"),
                   ("Record times, waits, walks, WIP, rework", "سجلوا أزمنة الدورة"),
                   ("Ask operators what's hard", "وبعدين اسألوا العمال"),
                   ("Check the data before choosing a fix", "وبعدين راجعوا الأرقام")],
        "example": "Sanjay tagged each finding Muda, Mura or Muri. A 20-minute kit wait got two tags: waste "
                   "and unevenness.",
        "example_cue": "سانجاي علّم كل ملاحظة",
        "script": "انزلوا الـ Gemba, واتفرجوا قبل ما تغيروا. اختاروا عيلة منتج واتبعوها. سجلوا أزمنة "
                  "الدورة, والانتظار, والمشي, والـ WIP, وإعادة الشغل. وبعدين اسألوا العمال إيه اللي مخلي "
                  "الشغل صعب أو متقطع أو خطر. هما عارفين. سانجاي علّم كل ملاحظة Muda أو Mura أو Muri. شوية "
                  "خدوا اتنين. انتظار طقم عشرين دقيقة هدر وعدم انتظام. وبعدين راجعوا الأرقام قبل الحل.",
    },
    {
        "key": "p10", "num": 10, "title": "Tools to Remove Muda",
        "points": [("5S: less searching and walking", "الـ 5S بتقلل"),
                   ("Standard work: the best, safest method", "الشغل القياسي بيحدد"),
                   ("Poka Yoke: stop errors at the source", "الـ Poka Yoke بيوقف الغلط"),
                   ("SMED and TPM: changeovers, reliability", "الـ SMED بيقلل وقت التغيير"),
                   ("Root cause analysis: no repeat defects", "تحليل السبب الجذري بيوقف"),
                   ("Don't automate a waste", "ماتعملوش أتمتة لهدر")],
        "example": "Labels and screws moved to racks at each station: walking dropped from 40 m to 8 m.",
        "example_cue": "سانجاي حط الليبلات",
        "script": "يلا نشيل الهدر. الـ 5S بتقلل الدوَران والمشي. الشغل القياسي بيحدد أحسن وآمن طريقة. الـ "
                  "Poka Yoke بيوقف الغلط من مصدره. الـ SMED بيقلل وقت التغيير, والـ TPM بيخلي المكن يعتمد "
                  "عليه. تحليل السبب الجذري بيوقف العيوب المتكررة. سانجاي حط الليبلات والمسامير على رفوف في "
                  "كل محطة. المشي نزل من أربعين متر لتمانية. بس خلوا بالكم. ماتعملوش أتمتة لهدر. هتخلوه "
                  "أسرع وبس.",
    },
    {
        "key": "p11", "num": 11, "title": "Tools to Level Mura",
        "points": [("Heijunka: level volume and mix", "الـ Heijunka بيوزن"),
                   ("TAKT links your pace to demand", "زمن الـ TAKT بيربط"),
                   ("Release every pitch, not in waves", "ينزل الشغل كل فترة ثابتة"),
                   ("Pull and first-in, first-out lanes", "إشارات السحب")],
        "example": "TAKT = 27,000 s ÷ 450 cameras = one camera every 60 seconds.",
        "example_cue": "وردية سانجاي فيها",
        "script": "بعد كده, نعدل التدفق. الـ Heijunka بيوزن الكمية والتشكيلة. زمن الـ TAKT بيربط سرعتكم "
                  "بطلب الزبون. وردية سانجاي فيها سبعة وعشرين ألف ثانية شغل. الزبون محتاج أربعميت وخمسين "
                  "كاميرا. يعني كاميرا كل ستين ثانية. فبقى ينزل الشغل كل فترة ثابتة, مش موجات. إشارات السحب "
                  "وحارات الأول يدخل أول يخرج بتثبته. الـ TAKT إيقاع, مش كرباج. طب تحموا ناسكم إزاي?",
    },
    {
        "key": "p12", "num": 12, "title": "Tools to Relieve Muri",
        "points": [("Balance each station to TAKT", "وزنوا كل محطة"),
                   ("Reaches and lifts in a safe zone", "خلوا المد والشيل"),
                   ("Fixtures where hands hold parts", "حطوا تثبيتات"),
                   ("Respect machine limits and maintenance", "احترموا حدود المكن")],
        "example": "A fixture now holds the camera during screwing; the high bin moved down into easy reach.",
        "example_cue": "سانجاي ضاف تثبيتة",
        "script": "صمموا الشغل على مقاس الناس والمكن. وزنوا كل محطة على الـ TAKT, بأزمنة دورة حقيقية. خلوا "
                  "المد والشيل في منطقة آمنة. حطوا تثبيتات مكان ما الإيد ماسكة قطع. احترموا حدود المكن, "
                  "وعمركم ماتفوتوا الصيانة علشان الإنتاج. سانجاي ضاف تثبيتة بتمسك الكاميرا وقت ربط "
                  "المسامير. الصندوق العالي نزل في متناول الإيد. ماتخططوش أبداً لاستغلال مية في المية. طب "
                  "نجمع كل ده إزاي?",
    },
    {
        "key": "p13", "num": 13, "title": "An 8-Step 3M Method",
        "points": [("Define, then observe at the gemba", "حددوا المشكلة"),
                   ("Classify into the three Ms", "صنفوا اللي شايفينه"),
                   ("Measure a baseline, find root causes", "قيسوا نقطة البداية"),
                   ("Test small changes with PDCA", "جربوا تغييرات صغيرة"),
                   ("Standardize, keep auditing", "لما التغيير ينجح")],
        "example": "Sanjay's baseline: hourly output swinging widely, 2.5 hours of overtime a day.",
        "example_cue": "نقطة بداية سانجاي كانت واضحة",
        "script": "استخدموا طريقة من تمن خطوات. حددوا المشكلة, وبعدين لاحظوا في الـ Gemba. صنفوا اللي "
                  "شايفينه على الـ M التلاتة. قيسوا نقطة البداية, ولاقوا الأسباب الجذرية. جربوا تغييرات "
                  "صغيرة بخطط, نفذ, افحص, صحح. لما التغيير ينجح, خلوه المعيار وراجعوه. نقطة بداية سانجاي "
                  "كانت واضحة. الإنتاج كل ساعة بيتأرجح جامد, والأوفر تايم ساعتين ونص يومياً. يلا نشوف "
                  "نتايجه.",
    },
    {
        "key": "p14", "num": 14, "title": "Case Study: CCTV Line",
        "points": [("Smaller, steady releases + first-in, first-out lane", "دفعات أصغر وثابتة"),
                   ("Parts and labels at the point of use", "القطع والليبلات"),
                   ("Release matched to test capacity", "الشغل بينزل على قد"),
                   ("Hourly board, problems raised early", "ولوحة كل ساعة")],
        "example": "After 6 weeks: hourly swing almost gone, overtime close to zero, first pass yield up to "
                   "98%.",
        "example_cue": "بعد ست أسابيع",
        "script": "اللي غيره سانجاي. دفعات أصغر وثابتة, مع حارة الأول يدخل أول يخرج قبل الاختبار. القطع "
                  "والليبلات في مكان الاستخدام. الشغل بينزل على قد طاقة الاختبار. ولوحة كل ساعة, علشان "
                  "المشاكل تطلع بدري, مش الساعة ستة. بعد ست أسابيع, التأرجح تقريباً اختفى. الأوفر تايم قرب "
                  "من الصفر. النجاح من أول مرة طلع تمانية وتسعين في المية. ماطلبش من حد يشتغل أسرع. طب "
                  "تثبتوا إنه هيدوم إزاي?",
    },
    {
        "key": "p15", "num": 15, "title": "KPIs & Sustaining",
        "points": [("Flow: lead time, WIP", "للتدفق"),
                   ("Mura: hourly output range", "للـ Mura"),
                   ("Quality: FPY, rework", "للجودة"),
                   ("Muri: overtime, ergonomic risk", "للـ Muri")],
        "example": "Units per hour up, but quality down and overtime up? You've only moved the loss.",
        "example_cue": "لو الوحدات في الساعة",
        "script": "قيسوا الـ M التلاتة, مش الإنتاج بس. للتدفق, تابعوا زمن التوريد والـ WIP. للـ Mura, "
                  "تابعوا مدى الإنتاج كل ساعة, مش المتوسط. للجودة, تابعوا النجاح من أول مرة وإعادة الشغل. "
                  "للـ Muri, راقبوا الأوفر تايم والوضع الغلط. ماتطاردوش رقم لوحده. لو الوحدات في الساعة "
                  "زادت, والجودة وقعت والأوفر تايم طلع, نقلتوا الخسارة بس. راجعوه في الـ Gemba كل أسبوع.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Muda", "sub": "Waste: waiting for kits", "icon": "trash", "tone": "bad"},
        {"label": "Mura", "sub": "Unevenness: output swings", "icon": "wave", "tone": "bad"},
        {"label": "Muri", "sub": "Overburden: everyone rushes", "icon": "weight", "tone": "bad"}]},
    "p02": {"type": "flow", "items": [
        {"label": "Mura", "sub": "A huge Monday batch", "icon": "wave", "tone": "bad", "with": 1},
        {"label": "Muri", "sub": "Rushing; the tester never rests", "icon": "weight", "tone": "bad", "with": "example"},
        {"label": "Muda", "sub": "Defects, rework, overtime", "icon": "trash", "tone": "bad", "with": "example"}]},
    "p03": {"type": "versus", "items": [
        {"label": "Walking for labels", "sub": "No value (nor waiting, testing twice)", "icon": "walk", "with": "example"},
        {"label": "Fitting the lens", "sub": "Adds value", "icon": "camera", "with": "example"}]},
    "p04": {"type": "icons", "items": [
        {"label": "Type 1: simplify", "sub": "A required safety check", "icon": "shield"},
        {"label": "Type 2: remove", "sub": "One serial typed twice", "icon": "cross", "tone": "bad"},
        {"label": "People are never waste", "sub": "Waste lives in the process", "icon": "person", "tone": "good"}]},
    "p05": {"type": "steps", "items": [
        {"label": "Transport", "sub": "T", "with": 0}, {"label": "Inventory", "sub": "I", "with": 0},
        {"label": "Motion", "sub": "M", "with": 0}, {"label": "Waiting", "sub": "W", "with": 0},
        {"label": "Overproduction", "sub": "O", "with": 1}, {"label": "Over-processing", "sub": "O", "with": 1},
        {"label": "Defects", "sub": "D", "with": 2}, {"label": "Unused skills", "sub": "S", "with": 2}]},
    "p06": {"type": "bars", "label": "Average", "note": "looks fine, hides the swings", "unit": "Sanjay's hourly board: cameras per hour", "items": [
        {"label": "Hour 1", "value": 60, "with": "example"},
        {"label": "Hour 2", "value": 105, "tone": "bad", "with": "example"},
        {"label": "Hour 3", "value": 70, "with": "example"}]},
    "p07": {"type": "icons", "items": [
        {"label": "People", "sub": "Lifting, reaches, alarms", "icon": "person", "tone": "bad", "with": 0},
        {"label": "Machines", "sub": "Past rated load", "icon": "gear", "tone": "bad", "with": 1}],
        "then": {"type": "stat", "value": 120, "icon": "hand", "label": "reaches above shoulder height",
                 "unit": "every hour, for one operator", "with": "example"}},
    "p08": {"type": "flow", "items": [
        {"label": "4 hours of demand at once", "icon": "wave", "tone": "bad"},
        {"label": "WIP piles up", "icon": "stack", "tone": "bad"},
        {"label": "Test becomes the bottleneck", "icon": "test", "tone": "bad"},
        {"label": "Overtime, rushing, rework", "icon": "clock", "tone": "bad"}]},
    "p09": {"type": "icons", "items": [
        {"label": "Watch first", "icon": "search"}, {"label": "Record it", "icon": "clipboard"},
        {"label": "Ask operators", "icon": "person"}, {"label": "Check the data", "icon": "chartUp"}]},
    "p10": {"type": "icons", "items": [
        {"label": "5S", "icon": "tray", "with": 0}, {"label": "Standard work", "icon": "clipboard", "with": 1},
        {"label": "Poka Yoke", "icon": "key", "with": 2}, {"label": "SMED + TPM", "icon": "wrench", "with": 3},
        {"label": "Root cause", "icon": "search", "with": 4}],
        "then": {"type": "compare", "before": {"label": "Before", "value": 40}, "after": {"label": "After", "value": 8},
                 "suffix": " m", "unit": "walking per camera", "note": "80% less walking", "with": "example"}},
    "p11": {"type": "icons", "items": [
        {"label": "Heijunka", "sub": "Level volume and mix", "icon": "sequence", "with": 0},
        {"label": "TAKT", "sub": "Pace set by demand", "icon": "clock", "with": 1}],
        "then": {"type": "stat", "value": 60, "suffix": " s", "icon": "camera", "label": "one camera every 60 seconds",
                 "unit": "27,000 s of work time ÷ 450 cameras", "with": "example"}},
    "p12": {"type": "icons", "items": [
        {"label": "Balance to TAKT", "icon": "scale"}, {"label": "Safe reach zone", "icon": "person"},
        {"label": "Fixtures and jigs", "icon": "wrench"}, {"label": "Machine limits", "icon": "gear"}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Hands hold the camera", "sub": "High bin above the shoulder", "icon": "hand"},
            {"label": "A fixture holds it", "sub": "Bin moved into easy reach", "icon": "wrench"}]}},
    "p13": {"type": "steps", "items": [
        {"label": "Define", "with": 0}, {"label": "Observe", "with": 0}, {"label": "Classify 3M", "with": 1},
        {"label": "Measure", "with": 2}, {"label": "Find causes", "with": 2}, {"label": "Test (PDCA)", "with": 3},
        {"label": "Standardize", "with": 4}, {"label": "Audit", "with": 4}]},
    "p14": {"type": "flow", "items": [
        {"label": "Small, steady releases", "icon": "sequence", "tone": "good"},
        {"label": "Parts at point of use", "icon": "tray", "tone": "good"},
        {"label": "Release = test capacity", "icon": "test", "tone": "good"},
        {"label": "Hourly board", "icon": "chartUp", "tone": "good"}],
        "then": {"type": "stat", "value": 98, "suffix": "%", "icon": "check", "label": "first pass yield after 6 weeks",
                 "unit": "Overtime close to zero. Nobody worked faster.", "with": "example"}},
    "p15": {"type": "icons", "items": [
        {"label": "Flow", "sub": "Lead time, WIP", "icon": "clock"},
        {"label": "Mura", "sub": "Hourly range", "icon": "wave"},
        {"label": "Quality", "sub": "FPY, rework", "icon": "check"},
        {"label": "Muri", "sub": "Overtime, ergonomics", "icon": "weight"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p07",
        "question": "Hourly output on a line reads 60, 105, 70, 110. Which M does this show most clearly?",
        "options": ["Muda — waste", "Mura — unevenness", "Muri — overburden"],
        "correct": 1,
        "explanation": "Output swinging hour to hour is Mura: unevenness in load and flow. Left alone, it "
                       "usually creates Muri (rushing) and then Muda (defects, overtime).",
        "q_script": "سؤال سريع. إنتاج خط كل ساعة بيتأرجح بين ستين ومية وعشرة. أنهي M باينة أكتر? خدوا كام "
                    "ثانية.",
        "a_script": "دي Mura, عدم الانتظام. الحمل بيتأرجح من ساعة لساعة. لو سبتوه, غالباً بيجيب استعجال, "
                    "وبعدين هدر.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "A supervisor hits the daily plan by adding two hours of overtime every day. What should "
                    "the team do FIRST?",
        "options": ["Ask operators to work faster", "Add more overtime to build a buffer",
                    "Observe the flow and find the Mura and Muri behind the shortfall",
                    "Buy another tester"],
        "correct": 2,
        "explanation": "Overtime hides the problem. Go to the gemba and find the unevenness and overburden "
                       "causing the loss, then level and rebalance. Speed-ups, buffers or new machines just move "
                       "the loss.",
        "q_script": "كمان واحد, وده موقف. مشرف بيحقق الخطة كل يوم بإنه يزود ساعتين أوفر تايم. الفريق يعمل إيه "
                    "الأول? فكروا.",
        "a_script": "روحوا لاحظوا التدفق الأول. لاقوا عدم الانتظام والحمل الزيادة ورا العجز, وبعدين وزنوا "
                    "ووازنوا. الأوفر تايم بيخبي المشكلة بس.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
