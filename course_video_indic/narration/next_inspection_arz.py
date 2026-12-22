"""next_inspection in Egyptian Arabic, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Egyptian Arabic neural female voice (ar-EG-SalmaNeural).

  bash tools/build_hindi.sh next_inspection_arz --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "ni_arz"
NAME = "next_inspection_arz"
LANG = "arz"
VOICE = "ar-EG-SalmaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Egyptian Arabic script for the voice. Longest first.
SPOKEN = {
    "One Point Lesson": "وان بوينت ليسون",
    "Next Inspection": "نكست إنسبكشن",
    "Poka Yoke": "بوكا يوكي",
    "Pareto": "باريتو",
    "Jidoka": "جيدوكا",
    "Andon": "أندون",
    "FMEA": "إف إم إي إيه",
    "CTQ": "سي تي كيو",
    "SOP": "إس أو بي",
    "SMT": "إس إم تي",
    "PCB": "بي سي بي",
    "MSA": "إم إس إيه",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "كونكتور واحد سايب, في المحطة التالتة. محدش خد باله. عدى على أربع محطات كمان, الاختبار "
    "النهائي والتغليف. وبعدين عميل فتح العلبة. حصلت معاكم قبل كده? في الدرس ده هتتعلموا الـ "
    "Next Inspection. هتشوفوا إزاي كل عملية تحمي اللي بعدها, وتمسك العيوب من مكان ما بتبدأ. "
    "هنتابع أنيتا, مهندسة جودة على خط كاميرات مراقبة, وهي بتعمل كده بالظبط."
)
OUTRO_SCRIPT = (
    "يبقى, تلات حاجات تفتكروها. ماتعملوش, وماتعدوش, وماتقبلوش عيب. افحصوا النقط الحرجة في "
    "أبدر مكان تقدروا, واتصرفوا بسرعة. وفضلوا تنقلوا الضوابط لورا, ناحية المنع. ودي مهمتكم "
    "الأسبوع ده. اختاروا تسليم واحد على خطكم, واكتبوا العملية اللي بعده محتاجة منه إيه. شغل "
    "عظيم إنكم خلصتوا الدرس ده. الجاي, هتتعلموا الـ One Point Lesson."
)

# One story thread: Anita's security-camera line. Assembly -> firmware -> test ->
# packing. Loose connectors and wrong labels were escaping downstream.
# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Next Inspection Is",
        "points": [("Each process protects the next one", "كل عملية بتحمي"),
                   ("Confirm critical points before hand-off", "قبل ما تسلموا الشغل"),
                   ("ماتعملش عيب", "ماتعملش عيب"),
                   ("Don't pass a defect", "ماتعديش عيب"),
                   ("Don't accept a defect", "ماتقبلش عيب")],
        "example": "Anita's housing station now checks the connector lock first.",
        "example_cue": "على خط أنيتا",
        "script": "الفكرة الأساسية كده. الـ Next Inspection يعني كل عملية بتحمي اللي بعدها. قبل ما تسلموا "
                  "الشغل, تتأكدوا من النقط الحرجة. والمحطة اللي بتستلم ماتقبلش العيب وتسكت. بترجعه على طول. "
                  "تلات قواعد بتلخص الموضوع. ماتعملش عيب. ماتعديش عيب. ماتقبلش عيب. على خط أنيتا, محطة "
                  "الغطا بقت تشيك على قفل الكونكتور الأول. طب ليه ده مهم قوي كده?",
    },
    {
        "key": "p02", "num": 2, "title": "Why Catch It Early",
        "points": [("Defects cost more at every step", "العيب بيغلى"),
                   ("Early detection = fast feedback", "الكشف بدري كمان"),
                   ("More inspection ≠ quality", "تفتيش أكتر مابيعملش")],
        "example": "Loose connector: seconds to fix at assembly → open, repair, retest after test → a return "
                   "at the customer.",
        "example_cue": "في التجميع, الكونكتور السايب",
        "script": "العيب بيغلى مع كل خطوة بيمشيها. في التجميع, الكونكتور السايب بيتصلح في ثواني. بعد "
                  "الاختبار, بتفتحوا الغطا وتصلحوا وتختبروا تاني. عند العميل, ده مرتجع, وضربة لاسمكم. الكشف "
                  "بدري كمان بيدي رد فعل سريع. السبب لسه جديد, فسهل تلاقوه. بس خدوا بالكم. تفتيش أكتر "
                  "مابيعملش جودة. طب الفحص يحصل فين?",
    },
    {
        "key": "p03", "num": 3, "title": "Three Levels of Inspection",
        "points": [("Source: check the condition first", "فحص المصدر بيشيك"),
                   ("Self: check your own output", "الفحص الذاتي يعني"),
                   ("Next process: check before accepting", "فحص العملية اللي بعدها يعني")],
        "example": "Anita's line: a sensor checks orientation, the assembler confirms the lock, the tester "
                   "confirms the model.",
        "example_cue": "على خط أنيتا",
        "script": "فيه تلات مستويات. فحص المصدر بيشيك على الظرف اللي ممكن يعمل العيب, قبل ما يحصل. الفحص "
                  "الذاتي يعني تفحصوا شغلكم بنفسكم, في نفس المكان اللي عملتوه فيه. فحص العملية اللي بعدها "
                  "يعني المحطة اللي بتستلم تفحص قبل ما تقبل. على خط أنيتا, حساس بيشيك على الاتجاه. اللي "
                  "بيجمع بيتأكد من القفل. والمختبر بيتأكد من الموديل. أنهي مستوى أقوى? الأقرب للمصدر.",
    },
    {
        "key": "p04", "num": 4, "title": "The Next Process Is My Customer",
        "points": [("The next process is your customer", "العملية اللي بعدكم هي عميلكم"),
                   ("Right product, quantity, quality, label, timing", "محتاجة المنتج الصح"),
                   ("Never knowingly pass an abnormal unit", "وماتعدوش وحدة"),
                   ("Raise it through Andon", "ارفعوها بدل كده")],
        "example": "Anita's assemblers asked the firmware team: what do you need from us?",
        "example_cue": "ناس التجميع عند أنيتا سألوا",
        "script": "اعتبروا كل تسليم بيعة. العملية اللي بعدكم هي عميلكم. محتاجة المنتج الصح, والكمية والجودة "
                  "الصح, والليبل والتوقيت الصح. فامشوا على الـ SOP, واتأكدوا من نقطكم الحرجة. وماتعدوش وحدة "
                  "فيها مشكلة وإنتوا عارفين. ارفعوها بدل كده بالـ Andon. ناس التجميع عند أنيتا سألوا فريق "
                  "السوفت وير ببساطة, محتاجين مننا إيه? عمركم سألتوا العملية اللي بعدكم السؤال ده?",
    },
    {
        "key": "p05", "num": 5, "title": "Leaders Make It Real",
        "points": [("Leaders back anyone who stops for quality", "القادة لازم يسندوا"),
                   ("Respond quickly when called", "لازم يستجيبوا"),
                   ("Record defects to learn, never to blame", "والعيوب لازم تتسجل")],
        "example": "An operator stopped Anita's line for a cracked lens — her manager thanked her in front "
                   "of the team.",
        "example_cue": "لما عاملة وقفت",
        "script": "ده اللي بينجح الـ Next Inspection أو بيبوظه. القادة بتوعكم. لو الناس اتضغطت تكمل رغم "
                  "المشكلة, الفحص بيبقى مجرد علامات صح. القادة لازم يسندوا أي حد يوقف علشان الجودة. لازم "
                  "يستجيبوا بسرعة لما حد ينادي. والعيوب لازم تتسجل علشان نتعلم, مش علشان نلوم. لما عاملة "
                  "وقفت خط أنيتا علشان عدسة مشروخة, مديرتها شكرتها قدام الفريق. إيه اللي هيحصل على خطكم?",
    },
    {
        "key": "p06", "num": 6, "title": "Choosing What to Inspect",
        "points": [("Choose checks by risk", "فاختاروا حسب المخاطرة"),
                   ("Customer CTQ: function, safety, fit", "ابدأوا باللي العميل"),
                   ("FMEA and repeat escapes", "بعدين بصوا على الـ FMEA"),
                   ("Where can a wrong part or label slip in?", "اسألوا منين ممكن قطعة")],
        "example": "Anita chose four: connector lock, firmware version, housing seal and label.",
        "example_cue": "أنيتا اختارت أربعة",
        "script": "ماينفعش تفحصوا كله بنفس الاهتمام. فاختاروا حسب المخاطرة. ابدأوا باللي العميل بيحس بيه, "
                  "زي الوظيفة والأمان والتركيب. دي نقط الـ CTQ بتاعتكم. بعدين بصوا على الـ FMEA, والعيوب "
                  "اللي بتهرب. اسألوا منين ممكن قطعة أو ضبط أو ليبل غلط يدخل. أنيتا اختارت أربعة: قفل "
                  "الكونكتور, نسخة السوفت وير, عزل الغطا, والليبل. للمخاطر العالية, المنع أحسن من الفحص "
                  "بالعين. طب إزاي تبنوا بوابة كويسة?",
    },
    {
        "key": "p07", "num": 7, "title": "Designing an Inspection Gate",
        "points": [("Define good and bad, with samples", "الأول, حددوا شكل السليم"),
                   ("Choose the method", "بعدين اختاروا الطريقة"),
                   ("Set how often you check", "حددوا هتفحصوا كل قد إيه"),
                   ("Decide the reaction in advance", "وقرروا رد الفعل")],
        "example": "Anita's seal gate: boundary samples on the bench and a red bin for rejects.",
        "example_cue": "بوابة العزل عند أنيتا",
        "script": "البوابة الكويسة سريعة وواضحة وصعب تتنط. الأول, حددوا شكل السليم والبايظ, بعينات حدود لو "
                  "تقدروا. بعدين اختاروا الطريقة, جيدج أو حساس أو سكان أو فحص بالعين. حددوا هتفحصوا كل قد "
                  "إيه. وقرروا رد الفعل قبل ما أي عيب يظهر. بوابة العزل عند أنيتا عليها عينات على "
                  "الترابيزة, وصندوق أحمر للمرفوض. طب إيه اللي بيحصل لما البوابة تلاقي حاجة?",
    },
    {
        "key": "p08", "num": 8, "title": "The Reaction Plan",
        "points": [("Stop or signal with Andon", "وقفوا أو نبهوا بالـ Andon"),
                   ("Identify defect, model, serial", "حددوا العيب"),
                   ("Contain back to the last good unit", "احجزوا كل وحدة"),
                   ("Correct, verify, prevent", "صلحوا العملية")],
        "example": "Wrong firmware at test: every unit since the last good check was held.",
        "example_cue": "لما المختبر عند أنيتا لقى",
        "script": "بتتصرفوا بسرعة وبالترتيب. وقفوا أو نبهوا بالـ Andon. حددوا العيب والموديل والسيريال. "
                  "احجزوا كل وحدة لحد آخر وحدة سليمة معروفة. صلحوا العملية, واتأكدوا من أول وحدة سليمة قبل "
                  "ما تشغلوا تاني. بعدين دوروا على السبب الجذري, وامنعوه يرجع. لما المختبر عند أنيتا لقى "
                  "سوفت وير غلط, كل الوحدات من آخر فحص سليم اتحجزت. الخطة المش واضحة يعني تأخير ومخزون "
                  "متلخبط.",
    },
    {
        "key": "p09", "num": 9, "title": "Lean Tools That Help",
        "points": [("Poka Yoke stops the wrong part or step", "الـ Poka Yoke بيمنع"),
                   ("Jidoka and Andon stop and call help", "الـ Jidoka والـ Andon"),
                   ("Standard work makes good and bad obvious", "الشغل القياسي والمعايير المرئية"),
                   ("FMEA defines risks, audits check controls", "الـ FMEA بتاعتكم بتحدد")],
        "example": "Anita swapped a visual label check for a scan match — now the wrong label can't print.",
        "example_cue": "أنيتا بدلت فحص الليبل",
        "script": "الـ Next Inspection بيشتغل أحسن مع أدوات لين التانية. الـ Poka Yoke بيمنع القطعة أو "
                  "الخطوة الغلط أصلاً. الـ Jidoka والـ Andon بيوقفوا الخط وينادوا. الشغل القياسي والمعايير "
                  "المرئية بيوضحوا السليم والبايظ. الـ FMEA بتاعتكم بتحدد المخاطر, والمراجعات بتتأكد إن "
                  "الضوابط متطبقة. أنيتا بدلت فحص الليبل بالعين بسكان. دلوقتي الليبل الغلط مايتطبعش. ينفع "
                  "فين تاني?",
    },
    {
        "key": "p10", "num": 10, "title": "Electronics Examples",
        "points": [("SMT: optical inspection, verified feeders", "في الـ SMT"),
                   ("Assembly: barcode for the PCB, screw counter", "في التجميع"),
                   ("Firmware: version interlock", "في السوفت وير"),
                   ("Packing: weight check and scans", "في التغليف")],
        "example": "Each check sits right after the step it protects. Final inspection is the last safety "
                   "net.",
        "example_cue": "كل فحص قاعد بعد",
        "script": "يلا نمشي على الخط. في الـ SMT, الفحص البصري الأوتوماتيك بيشيك على البوردات, والفيدرز "
                  "بتتراجع. في التجميع, باركود بيأكد إن الـ PCB صح, وعداد بيأكد كل مسمار. في السوفت وير, "
                  "إنترلوك بيشيك على النسخة قبل الإفراج. في التغليف, فحص الوزن والسكان بيمسكوا أي إكسسوار "
                  "ناقص. لاحظوا النمط. كل فحص قاعد بعد الخطوة اللي بيحميها على طول. والفحص النهائي? ده آخر "
                  "شبكة أمان, مش نظام الجودة بتاعكم.",
    },
    {
        "key": "p11", "num": 11, "title": "Quality at the Source",
        "points": [("Upstream builds to standard", "اللي قبل بيصنع على المعيار"),
                   ("Downstream accepts only good output", "واللي بعد بيقبل"),
                   ("Problems go back to the station that made them", "أي مشكلة بترجع على طول"),
                   ("Beware the inspection trap", "خلوا بالكم من فخ التفتيش")],
        "example": "Anita's line once had an inspector after every station. She moved three into prevention "
                   "projects.",
        "example_cue": "خط أنيتا كان ماشي",
        "script": "الـ Next Inspection بيسند الجودة من المصدر. اللي قبل بيصنع على المعيار. واللي بعد بيقبل "
                  "الشغل السليم بس. أي مشكلة بترجع على طول للمحطة اللي عملتها, والسبب بيتصلح. بس خلوا بالكم "
                  "من فخ التفتيش. إنكم تحطوا مفتش بعد كل محطة بيكلف كتير, وبيخبي العمليات الضعيفة. خط أنيتا "
                  "كان ماشي كده زمان. نقلت تلات مفتشين لمشاريع منع بدل كده. تقدروا تثقوا في الفحص اللي "
                  "فاضل?",
    },
    {
        "key": "p12", "num": 12, "title": "Can You Trust the Check?",
        "points": [("False accepts let defects escape", "القبول الغلط"),
                   ("False rejects invite bypassing", "والرفض الغلط"),
                   ("Clear definitions, photos, boundary samples", "فحددوا العيوب بوضوح"),
                   ("Train the checkers", "دربوا الناس اللي بتفحص"),
                   ("Calibrate gauges, run MSA", "عايروا الجيدجات"),
                   ("Control lighting and viewing distance", "اضبطوا الإضاءة")],
        "example": "Anita's two inspectors disagreed on one seal in five. Better samples fixed it.",
        "example_cue": "المفتشتين عند أنيتا",
        "script": "الفحص مفيد بس لو تقدروا تثقوا فيه. القبول الغلط بيخلي العيب يهرب. والرفض الغلط بيعمل "
                  "إعادة شغل مالهاش لازمة, والناس تبدأ تتجاهل الفحص. فحددوا العيوب بوضوح, بصور وعينات حدود. "
                  "دربوا الناس اللي بتفحص. عايروا الجيدجات, واعملوا دراسة قياس اسمها MSA. اضبطوا الإضاءة "
                  "ومسافة النظر. المفتشتين عند أنيتا كانوا بيختلفوا على عزل من كل خمسة. عينات أحسن حلت ده. "
                  "طب إزاي تقيسوا النجاح?",
    },
    {
        "key": "p13", "num": 13, "title": "KPIs for Next Inspection",
        "points": [("First pass yield up", "العائد من أول مرة لازم يطلع"),
                   ("Escape rate down", "ونسبة الهروب لازم تنزل"),
                   ("Rework, repeat defects, response time", "راقبوا نسبة إعادة الشغل"),
                   ("False calls tracked", "وتابعوا الإنذارات الغلط")],
        "example": "Yield rising while inspection effort falls = you're winning.",
        "example_cue": "لو العائد طلع",
        "script": "تابعوا مجموعة أرقام متوازنة. العائد من أول مرة لازم يطلع. ونسبة الهروب لازم تنزل. دي "
                  "العيوب اللي اتلقت بعدين وكان المفروض تتمسك بدري. راقبوا نسبة إعادة الشغل والعيوب "
                  "المتكررة. قيسوا وقت الاستجابة, من الإشارة لحد الحجز. وتابعوا الإنذارات الغلط, علشان "
                  "تعرفوا إن الفحص بتاعكم موثوق. لو العائد طلع والتفتيش قل, يبقى إنتوا كسبانين. جاهزين "
                  "تشوفوا نتايج أنيتا?",
    },
    {
        "key": "p14", "num": 14, "title": "Case Study: Camera Line",
        "points": [("Hand-off checks at 4 risk points", "حطت فحص تسليم"),
                   ("Reaction plan posted at each gate", "كل بوابة خدت"),
                   ("Seal and label checks became interlocks", "فحص العزل والليبل"),
                   ("Weekly escape review with the source", "وكل أسبوع")],
        "example": "After 8 weeks: escapes 18 → 3 a week, rework more than halved, first pass yield 98.5%.",
        "example_cue": "بعد تمن أسابيع",
        "script": "أنيتا عملت كده. حطت فحص تسليم عند أربع نقط مخاطرة. كل بوابة خدت خطة رد فعل متعلقة. فحص "
                  "العزل والليبل بقوا إنترلوك. وكل أسبوع, كانت بتراجع كل هروب مع المحطة اللي عملته. بعد تمن "
                  "أسابيع, الهروب نزل من تمنتاشر في الأسبوع لتلاتة. إعادة الشغل قلت أكتر من النص. والعائد "
                  "من أول مرة طلع لتمانية وتسعين ونص في المية. هتطبقوا ده إزاي عندكم?",
    },
    {
        "key": "p15", "num": 15, "title": "Roadmap & Daily Checklist",
        "points": [("Select by risk and Pareto, map the flow", "اختاروا منتج واحد بالمخاطرة والـ Pareto"),
                   ("Design checks with reaction plans", "صمموا فحص المصدر"),
                   ("Pilot one line, compare before / after", "جربوا على خط واحد"),
                   ("Standardize SOP, FMEA, training", "بعدين وحدوا الـ SOP")],
        "example": "Daily questions: Are the criteria visible? Can your operators explain the reaction plan?",
        "example_cue": "كل يوم, اسألوا أسئلة بسيطة",
        "script": "طبقوه خطوة بخطوة. اختاروا منتج واحد بالمخاطرة والـ Pareto. ارسموا التدفق, واكتبوا النقط "
                  "الحرجة. صمموا فحص المصدر والذاتي والعملية اللي بعدها, بخطط رد فعل. جربوا على خط واحد, "
                  "وقارنوا قبل وبعد. بعدين وحدوا الـ SOP والـ FMEA والتدريب. كل يوم, اسألوا أسئلة بسيطة. "
                  "المعايير باينة? العمال يقدروا يشرحوا خطة رد الفعل? احموا العملية اللي بعدكم, كل مرة.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Don't make", "sub": "a defect", "icon": "wrench", "with": 2},
        {"label": "Don't pass", "sub": "a defect", "icon": "lock", "with": 3},
        {"label": "Don't accept", "sub": "a defect", "icon": "shield", "with": 4}]},
    "p02": {"type": "flow", "items": [
        {"label": "At assembly", "sub": "Seconds to fix", "icon": "wrench", "tone": "good", "with": "example"},
        {"label": "After test", "sub": "Open, repair, retest", "icon": "test", "with": "example"},
        {"label": "At the customer", "sub": "A return, and a hit to your name", "icon": "box", "tone": "bad", "with": "example"}]},
    "p03": {"type": "ladder", "top": "STRONGEST: CLOSEST TO THE SOURCE", "bottom": "LAST LINE OF DEFENSE", "items": [
        {"label": "Source", "icon": "sensor"}, {"label": "Self", "icon": "hand"},
        {"label": "Next process", "icon": "search"}]},
    "p04": {"type": "flow", "items": [
        {"label": "Your station", "sub": "Follow the SOP", "icon": "wrench", "with": 0},
        {"label": "Check the critical points", "sub": "Product, quantity, label, timing", "icon": "check", "with": 1},
        {"label": "Next process", "sub": "Your customer", "icon": "person", "tone": "good", "with": 2}]},
    "p05": {"type": "icons", "items": [
        {"label": "Back the stop", "icon": "shield"}, {"label": "Respond fast", "icon": "clock"},
        {"label": "Learn, never blame", "icon": "person", "tone": "good"}]},
    "p06": {"type": "icons", "items": [
        {"label": "Customer CTQ", "sub": "Function, safety, fit", "icon": "person", "with": 1},
        {"label": "FMEA + escapes", "sub": "What keeps getting out", "icon": "clipboard", "with": 2},
        {"label": "Slip-in points", "sub": "Wrong part, setting, label", "icon": "label", "with": 3}],
        "then": {"type": "icons", "with": "example", "items": [
            {"label": "Connector lock", "icon": "lock", "with": "example"},
            {"label": "Firmware version", "icon": "chip", "with": "example"},
            {"label": "Housing seal", "icon": "shield", "with": "example"},
            {"label": "Label", "icon": "label", "with": "example"}]}},
    "p07": {"type": "icons", "items": [
        {"label": "Good vs bad samples", "icon": "shape"}, {"label": "The method", "icon": "sensor"},
        {"label": "How often", "icon": "clock"}, {"label": "The reaction", "icon": "warning"}]},
    "p08": {"type": "flow", "items": [
        {"label": "Stop: Andon", "icon": "warning", "tone": "bad"},
        {"label": "Identify", "sub": "Defect, model, serial", "icon": "search"},
        {"label": "Contain", "sub": "Back to the last good unit", "icon": "lock"},
        {"label": "Correct, verify, prevent", "icon": "check", "tone": "good"}]},
    "p09": {"type": "icons", "items": [
        {"label": "Poka Yoke", "icon": "key"}, {"label": "Jidoka + Andon", "icon": "warning"},
        {"label": "Standard work", "icon": "clipboard"}, {"label": "FMEA + audits", "icon": "shield"}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Visual label check", "sub": "Easy to miss", "icon": "search"},
            {"label": "Scan match", "sub": "The wrong label can't print", "icon": "barcode"}]}},
    "p10": {"type": "flow", "items": [
        {"label": "SMT", "sub": "Optical inspection, verified feeders", "icon": "chip"},
        {"label": "Assembly", "sub": "PCB barcode, screw counter", "icon": "barcode"},
        {"label": "Firmware", "sub": "Version interlock", "icon": "lock"},
        {"label": "Packing", "sub": "Weight check and scans", "icon": "scale"}]},
    "p11": {"type": "flow", "items": [
        {"label": "Upstream builds to standard", "icon": "wrench", "with": 0},
        {"label": "Downstream accepts only good", "icon": "check", "with": 1},
        {"label": "Problems go back to the source", "icon": "sequence", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "An inspector after every station", "sub": "Costly; hides weak processes", "icon": "person"},
            {"label": "3 moved to prevention", "sub": "Quality at the source", "icon": "shield"}]}},
    "p12": {"type": "icons", "items": [
        {"label": "False accept", "icon": "cross", "tone": "bad"}, {"label": "False reject", "icon": "warning", "tone": "bad"},
        {"label": "Clear definitions", "icon": "clipboard"}, {"label": "Trained checkers", "icon": "person"},
        {"label": "Calibrate, MSA", "icon": "gear"}, {"label": "Lighting", "icon": "sensor"}],
        "then": {"type": "stat", "value": 5, "prefix": "1 / ", "icon": "search", "label": "seals the two inspectors disagreed on",
                 "unit": "Better boundary samples fixed it", "with": "example"}},
    "p13": {"type": "icons", "items": [
        {"label": "First pass yield", "sub": "Up", "icon": "chartUp", "tone": "good"},
        {"label": "Escape rate", "sub": "Down", "icon": "chartDown", "tone": "good"},
        {"label": "Rework, response time", "icon": "clock"},
        {"label": "False calls", "icon": "warning"}]},
    "p14": {"type": "flow", "items": [
        {"label": "Checks at 4 risk points", "icon": "search", "tone": "good"},
        {"label": "Reaction plan at each gate", "icon": "clipboard", "tone": "good"},
        {"label": "Seal + label interlocks", "icon": "lock", "tone": "good"},
        {"label": "Weekly escape review", "icon": "calendar", "tone": "good"}],
        "then": {"type": "compare", "before": {"label": "Before", "value": 18}, "after": {"label": "After 8 weeks", "value": 3},
                 "unit": "escapes a week", "note": "First pass yield 98.5%", "with": "example"}},
    "p15": {"type": "steps", "items": [
        {"label": "Select by risk", "with": 0}, {"label": "Map the flow", "with": 0},
        {"label": "Design checks", "with": 1}, {"label": "Pilot one line", "with": 2},
        {"label": "Standardize", "with": 3}, {"label": "Ask daily", "with": "example"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "A sensor stops the wrong connector orientation before the part is fitted. Which level of "
                    "inspection is this?",
        "options": ["Source inspection", "Self inspection", "Next-process inspection"],
        "correct": 0,
        "explanation": "It checks the condition that would create the defect, before it happens. That is source "
                       "inspection — the strongest level.",
        "q_script": "سؤال سريع. حساس بيمنع اتجاه الكونكتور الغلط قبل ما القطعة تتركب أصلاً. ده أنهي مستوى "
                    "فحص? خدوا كام ثانية.",
        "a_script": "ده فحص المصدر. بيشيك على الظرف قبل ما العيب يحصل. وده أقوى مستوى.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "Test keeps finding the same loose connector from assembly, so a manager adds an "
                    "inspector after assembly. What's the better move?",
        "options": ["Add a second inspector to be safe", "Keep the inspector and also fix the cause at assembly",
                    "Remove all checks to save cost", "Ask test to stop reporting it"],
        "correct": 1,
        "explanation": "An extra inspector can contain the risk for now, but a repeat defect means the process "
                       "must be fixed at the source — then the temporary check can be removed.",
        "q_script": "كمان سؤال, وده موقف. الاختبار بيلاقي نفس الكونكتور السايب من التجميع كل مرة. مدير بيحط "
                    "مفتش بعد التجميع. إيه الحل الأحسن? فكروا شوية.",
        "a_script": "سيبوا الفحص دلوقتي, بس صلحوا السبب في التجميع. العيب المتكرر معناه العملية محتاجة تحسين "
                    "من المصدر. وبعدين الفحص الزيادة يمشي.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
