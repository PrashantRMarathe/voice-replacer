"""fmea in Egyptian Arabic, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Egyptian Arabic neural female voice (ar-EG-SalmaNeural).

  bash tools/build_hindi.sh fmea_arz --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "fm_arz"
NAME = "fmea_arz"
LANG = "arz"
VOICE = "ar-EG-SalmaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Egyptian Arabic script for the voice. Longest first.
SPOKEN = {
    "Gemba": "غيمبا",
    "FMEA": "إف إم إي إيه",
    "RPN": "آر بي إن",
    "SOP": "إس أو بي",
    "5G": "فايف جي",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "ست وحدات راديو خارجية رجعت من الموقع مليانة مية. في اتنين, الجوان مش موجود. في أربعة, "
    "كان ملفوف. وكلهم عدوا الفحص النهائي. حصلت معاكم قبل كده? في الدرس ده هتتعلموا FMEA, "
    "تحليل أنماط الفشل وآثارها. هتشوفوا إزاي تلاقوا المخاطر قبل ما توصل للعميل, وتبدأوا "
    "بالأكبر. هنتابع آشا, مهندسة جودة في مصنع اتصالات."
)
OUTRO_SCRIPT = (
    "يبقى, تلات حاجات تفتكروها. ابنوا سلسلة واضحة, من الأثر لنمط الفشل لسبب تقدروا تتحكموا "
    "فيه. قيموا بالدليل, وماتخلوش الرقم ياخد مكان الحكم. وفضلوا الوقاية, وأثبتوا إنها شغالة "
    "قبل ما تقيموا تاني. ودي مهمتكم الأسبوع ده. اختاروا خطوة مهمة, واكتبوا سلسلة فشلها مع "
    "فريقكم. شغل عظيم إنكم خلصتوا الدرس ده. الجاي, هتتعلموا Gemba, المكان الحقيقي."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What FMEA Is",
        "points": [("How could it fail, and why?", "بتسأل المنتج"),
                   ("What would the effect be?", "الأثر هيبقى إيه"),
                   ("Act before it reaches the customer", "وبعدين تتحركوا")],
        "example": "Asha's target: the housing gasket on an outdoor 5G small cell.",
        "example_cue": "هدف آشا",
        "script": "الـ FMEA طريقة فريق للتفكير قبل ما الفشل يحصل. بتسأل المنتج أو العملية ممكن يفشلوا إزاي, "
                  "وليه. بتسأل الأثر هيبقى إيه, وإيه الضوابط اللي عندكم النهارده. وبعدين تتحركوا, قبل ما "
                  "الفشل يوصل للعميل. دي جودة من جوه, مش فحص. هدف آشا كان جوان الغطا في خلية 5G صغيرة "
                  "خارجية. طب محتاجين كلمات إيه?",
    },
    {
        "key": "p02", "num": 2, "title": "The Key Words",
        "points": [("Failure mode: how it fails", "نمط الفشل"),
                   ("Effect: what the customer suffers", "الأثر هو"),
                   ("Cause: why it could happen", "السبب هو"),
                   ("Control and action", "الضابط بيمنع")],
        "example": "Mode: gasket twisted. Effect: water inside. Cause: no seating check.",
        "example_cue": "عند آشا",
        "script": "اتعلموا خمس كلمات. نمط الفشل هو إزاي المتطلب يفشل. الأثر هو اللي يحصل للعملية اللي "
                  "بعدها, أو للعميل. السبب هو ليه ممكن يحصل. الضابط بيمنع السبب, أو يكشف الفشل. والإجراء "
                  "بيقلل الخطر. عند آشا, النمط كان جوان ملفوف. والأثر مية جوه. تقدروا تخمنوا السبب?",
    },
    {
        "key": "p03", "num": 3, "title": "Types of FMEA",
        "points": [("System and design FMEA", "النظام والتصميم"),
                   ("Process FMEA: manufacturing steps", "أما FMEA العمليات"),
                   ("Clear start and end boundaries", "حطوا حدود واضحة")],
        "example": "Asha's scope: from gasket pick-up to the sealed, tested housing.",
        "example_cue": "نطاق آشا",
        "script": "فيه كذا نوع. FMEA النظام والتصميم بتبص على المنتج وأجزاؤه بتشتغل مع بعض إزاي. FMEA "
                  "الماكينات بتبص على المعدات. أما FMEA العمليات فبتبص على خطوات التصنيع, ودي اللي أغلب فرق "
                  "اللين بتستخدمها. حطوا حدود واضحة, علشان الشغل يفضل سهل. نطاق آشا كان من مسك الجوان لحد "
                  "غطا مقفول ومتختبر. إمتى تعملوا واحدة?",
    },
    {
        "key": "p04", "num": 4, "title": "When to Start or Update",
        "points": [("New product or process", "لمنتج جديد"),
                   ("Any change: material, tool, layout", "أي تغيير"),
                   ("After a complaint or escape", "بعد شكوى")],
        "example": "Asha updated hers the day the six wet radios came back.",
        "example_cue": "آشا حدثت",
        "script": "ابدأوا واحدة لمنتج جديد أو عملية جديدة. وحدثوها بعد أي تغيير. ده يشمل الخامة, المعدات, "
                  "السوفتوير, العدد, ترتيب المكان أو الطريقة. وحدثوها بعد شكوى, أو لما تعرفوا إن ضابط مش "
                  "شغال. FMEA عمرها سنتين بتوصف مصنع مابقاش موجود. آشا حدثت بتاعتها يوم ما الراديوهات "
                  "المبلولة رجعت. مين بيعملها?",
    },
    {
        "key": "p05", "num": 5, "title": "The Team and the Inputs",
        "points": [("A cross-functional team", "هاتوا الإنتاج"),
                   ("مشغلين خبرة", "عارفين الشغل"),
                   ("Flow chart, data, work instructions", "وهاتوا المدخلات"),
                   ("Visit the gemba before scoring", "وبعدين انزلوا")],
        "example": "At the gemba, Asha saw two gasket sizes sharing one bin.",
        "example_cue": "في الـ Gemba",
        "script": "هاتوا الإنتاج, والهندسة, والجودة, والصيانة, والاختبار. ومعاهم مشغلين خبرة عارفين الشغل "
                  "الحقيقي. وهاتوا المدخلات كمان. خريطة العملية, بيانات العيوب, تعليمات الشغل, والدروس "
                  "المستفادة. وبعدين انزلوا الـ Gemba قبل أي تقييم. قارنوا الطريقة المكتوبة باللي بيحصل "
                  "فعلاً. في الـ Gemba, آشا شافت مقاسين جوان في صندوق واحد. هتكتبوا إيه?",
    },
    {
        "key": "p06", "num": 6, "title": "The Seven Steps",
        "points": [("Plan, structure, function", "خططوا النطاق"),
                   ("Failure analysis", "حللوا الفشل"),
                   ("Risk analysis", "وقيموا الخطر"),
                   ("Optimize and document", "اتحركوا")],
        "example": "Asha's team: one requirement and one failure chain at a time.",
        "example_cue": "فريق آشا",
        "script": "الطريقة سبع خطوات. خططوا النطاق, ارسموا الهيكل, واكتبوا كل خطوة لازم تحقق إيه. بعدين "
                  "حللوا الفشل, وقيموا الخطر. وفي الآخر, اتحركوا, ووثقوا اللي اتغير. قاعدة بسيطة بتخلي "
                  "الاجتماعات معقولة. فريق آشا اشتغل على متطلب واحد وسلسلة فشل واحدة في المرة. طب المتطلب "
                  "الكويس شكله إيه?",
    },
    {
        "key": "p07", "num": 7, "title": "Write Clear Functions",
        "points": [("An action verb plus a requirement", "فعل, ومعاه"),
                   ("Measurable, not vague", "يتقاس")],
        "example": "Weak: “Fit gasket.” Strong: “Place the correct gasket fully in the groove, with no twist "
                   "or damage.”",
        "example_cue": "قارنوا دول",
        "script": "اكتبوا كل وظيفة فعل, ومعاه متطلب تقدروا تتأكدوا منه. خلوه يتقاس, مش مبهم. ركب صح "
                  "مابتقولش لحد حاجة. قارنوا دول. ركب الجوان. أو, حط الجوان الصح كامل في المجرى, من غير لف "
                  "أو تلف. التانية بتقولكم بالظبط ممكن يفشل إزاي. ناقص, مقاس غلط, مش راكب, أو ملفوف. تقدروا "
                  "تكتبوا خطوة من خطواتكم كده?",
    },
    {
        "key": "p08", "num": 8, "title": "The Failure Chain",
        "points": [("Effect: water ingress, field failure", "الأثر هو"),
                   ("Mode: gasket missing or twisted", "نمط الفشل هو"),
                   ("Cause: something you can control", "السبب لازم")],
        "example": "Cause: two gasket sizes in one bin, and no check that it's seated.",
        "example_cue": "أسباب آشا كانت",
        "script": "دلوقتي اربطوا السلسلة. الأثر هو دخول مية, وراديو بيعطل على عمود. نمط الفشل هو جوان ناقص, "
                  "أو ملفوف. السبب لازم يكون حاجة تقدروا تتحكموا فيها فعلاً. ماتكتبوش أبداً إهمال أو خطأ "
                  "بشري. أسباب آشا كانت محددة. مقاسين جوان في صندوق واحد. ومفيش حاجة بتتأكد إن الجوان راكب. "
                  "دلوقتي تقدروا تصمموا حل. بس أنهي خطر الأول?",
    },
    {
        "key": "p09", "num": 9, "title": "Severity, Occurrence, Detection",
        "points": [("Severity: how bad the effect is", "الشدة بتقيس"),
                   ("Occurrence: how often the cause happens", "الحدوث بيقيس"),
                   ("Detection: how likely we catch it", "الاكتشاف بيقيس"),
                   ("Every score needs evidence", "كل درجة")],
        "example": "Gasket risk: Severity 8, Occurrence 5, Detection 6.",
        "example_cue": "فريق آشا قيم",
        "script": "بتقيموا تلات حاجات, عادة من واحد لعشرة. الشدة بتقيس الأثر وحش قد إيه. الحدوث بيقيس السبب "
                  "بيحصل قد إيه, بالوقاية الحالية. الاكتشاف بيقيس احتمال تمسكوه قبل ما يهرب. هنا, عشرة يعني "
                  "غالباً مش هتمسكوه. كل درجة لازم وراها بيانات, مش إحساس. فريق آشا قيم الجوان تمانية وخمسة "
                  "وستة. مجموعهم كام?",
    },
    {
        "key": "p10", "num": 10, "title": "رقم أولوية الخطر",
        "points": [("RPN = Severity × Occurrence × Detection", "رقم أولوية الخطر بيضرب"),
                   ("8 × 5 × 6 = 240", "يعني ميتين"),
                   ("A guide, not a verdict", "بس اعتبروه")],
        "example": "Gasket RPN: 240, the highest on Asha's sheet.",
        "example_cue": "وكان أعلى رقم",
        "script": "رقم أولوية الخطر بيضرب التلات درجات في بعض. للجوان, تمانية في خمسة في ستة. يعني ميتين "
                  "وأربعين. وكان أعلى رقم في شيت آشا. بس اعتبروه دليل, مش حكم. درجات مختلفة ممكن تدي نفس "
                  "الـ RPN. والفرق ممكن تتغري تزق الدرجات علشان تعدي حد. طب تبصوا على إيه كمان?",
    },
    {
        "key": "p11", "num": 11, "title": "Severity Comes First",
        "points": [("High severity needs action anyway", "الشدة العالية"),
                   ("High, medium, low action priority", "فرق كتير دلوقتي"),
                   ("Ask: is prevention or detection weak?", "ودايماً اسألوا")],
        "example": "A safety risk with RPN 90 can matter more than a cosmetic one at 200.",
        "example_cue": "خطر أمان",
        "script": "بصوا على الشدة الأول. الشدة العالية محتاجة إجراء, حتى لو الـ RPN بتاعها شكله متوسط. فرق "
                  "كتير دلوقتي بتستخدم أولوية الإجراء, عالي أو متوسط أو واطي. عالي يعني اتحركوا, أو اشرحوا "
                  "رسمي ليه مش قادرين. ودايماً اسألوا أنهي ضابط ضعيف, الوقاية ولا الاكتشاف. خطر أمان بتسعين "
                  "ممكن يهم أكتر من خطر شكلي بميتين. موافقين?",
    },
    {
        "key": "p12", "num": 12, "title": "Prevention vs Detection",
        "points": [("Prevention: stop the cause happening", "ضوابط الوقاية"),
                   ("Detection: catch it before release", "ضوابط الاكتشاف"),
                   ("Automatic beats human judgment", "والأوتوماتيك بيغلب")],
        "example": "Asha's only control: a final visual check. Detection, and a weak one.",
        "example_cue": "ضابط آشا الوحيد",
        "script": "اعرفوا نوع الضابط اللي عندكم. ضوابط الوقاية بتمنع السبب, زي قطعة بمفتاح أو قفل وصفة. "
                  "ضوابط الاكتشاف بتمسك الفشل قبل الخروج, زي حساس أو اختبار. اسألوا كل واحد بيفحص كل وحدة, "
                  "وممكن يتعدى ولا لأ. والأوتوماتيك بيغلب حكم الإنسان, تقريباً كل مرة. ضابط آشا الوحيد كان "
                  "فحص نظر نهائي. اكتشاف, وضعيف. هتزودوا إيه?",
    },
    {
        "key": "p13", "num": 13, "title": "Choose Strong Actions",
        "points": [("Eliminate the cause", "الأول, شيلوا"),
                   ("Prevent it: lock, key, interlock", "بعدين امنعوه"),
                   ("Improve detection", "بعدين حسنوا الاكتشاف"),
                   ("Training and checklists last", "التدريب والقوايم")],
        "example": "Asha's actions: one gasket per keyed tray, a groove fixture, a presence sensor and a "
                   "leak test.",
        "example_cue": "آشا اختارت",
        "script": "فيه إجراءات أقوى من غيرها. الأول, شيلوا السبب بالتصميم, لو تقدروا. بعدين امنعوه, بقفل أو "
                  "مفتاح أو إنترلوك. بعدين قللوا التباين. بعدين حسنوا الاكتشاف بفحص أوتوماتيك. التدريب "
                  "والقوايم في الآخر, لما مفيش أقوى. آشا اختارت صينية بمفتاح بمقاس جوان واحد, وفيكستشر "
                  "للمجرى, وحساس وجود, واختبار تسريب. نفع?",
    },
    {
        "key": "p14", "num": 14, "title": "Verify, Then Rescore",
        "points": [("Prove it under real conditions", "أثبتوا إنه شغال"),
                   ("Severity stays 8: same effect", "الشدة فضلت"),
                   ("Occurrence 5 → 2, Detection 6 → 2", "الحدوث نزل"),
                   ("RPN 240 → 32", "الـ RPN نزل")],
        "example": "Proof first: the sensor caught every bad sample in a 500-unit trial.",
        "example_cue": "إثبات آشا",
        "script": "ماتقيموش تاني علشان اشتريتوا حساس وبس. أثبتوا إنه شغال في ظروف حقيقية الأول. إثبات آشا "
                  "جه من تجربة على خمسمية وحدة. الحساس مسك كل عينة وحشة. الشدة فضلت تمانية, لأن المية جوه "
                  "لسه وحشة زي ما هي. الحدوث نزل لاتنين, والاكتشاف نزل لاتنين. الـ RPN نزل من ميتين وأربعين "
                  "لاتنين وتلاتين. كده الشغل خلص?",
    },
    {
        "key": "p15", "num": 15, "title": "Keep It Alive",
        "points": [("Update control plan, SOP, training", "حدثوا خطة التحكم, والـ SOP"),
                   ("Review high risks every week", "راجعوا المخاطر العالية"),
                   ("Copy lessons to similar products", "انقلوا اللي اتعلمتوه")],
        "example": "Asha's team copied the keyed tray to two other outdoor units.",
        "example_cue": "فريق آشا نقل",
        "script": "مش بالظبط. الـ FMEA مستند حي, مش ورقة تتحفظ. حدثوا خطة التحكم, والـ SOP, والتدريب, "
                  "والمراجعات. راجعوا المخاطر العالية المفتوحة كل أسبوع, والشيت كله بعد أي شكوى. انقلوا "
                  "اللي اتعلمتوه لمنتجات شبهها. فريق آشا نقل الصينية لوحدتين خارجيتين تانيين. ومن ساعتها "
                  "مفيش راديو مبلول رجع. هتبدأوا منين?",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "flow", "items": [
        {"label": "How could it fail?", "icon": "search", "with": 0},
        {"label": "What's the effect?", "icon": "warning", "with": 1},
        {"label": "Act first", "icon": "shield", "tone": "good", "with": 2}]},
    "p02": {"type": "icons", "items": [
        {"label": "Failure mode", "sub": "How it fails", "icon": "cross", "with": 0},
        {"label": "Effect", "sub": "What it causes", "icon": "warning", "with": 1},
        {"label": "Cause", "sub": "Why it happens", "icon": "search", "with": 2},
        {"label": "Control, action", "sub": "What stops it", "icon": "shield", "tone": "good", "with": 3}]},
    "p03": {"type": "icons", "items": [
        {"label": "System", "icon": "stack", "with": 0},
        {"label": "Design", "icon": "shape", "with": 0},
        {"label": "Process", "icon": "sequence", "tone": "good", "with": 1},
        {"label": "Boundaries", "icon": "pin", "with": 2}]},
    "p04": {"type": "icons", "items": [
        {"label": "New product or process", "icon": "box", "with": 0},
        {"label": "Any change", "icon": "gear", "with": 1},
        {"label": "Complaint or escape", "icon": "warning", "tone": "bad", "with": 2}]},
    "p05": {"type": "icons", "items": [
        {"label": "Cross-functional", "icon": "person", "with": 0},
        {"label": "Operators", "icon": "hand", "with": 1},
        {"label": "Data and flow", "icon": "clipboard", "with": 2},
        {"label": "Gemba first", "icon": "walk", "tone": "good", "with": 3}]},
    "p06": {"type": "steps", "items": [
        {"label": "Plan", "with": 0}, {"label": "Structure", "with": 0},
        {"label": "Function", "with": 0}, {"label": "Failure", "with": 1},
        {"label": "Risk", "with": 2}, {"label": "Optimize", "with": 3},
        {"label": "Document", "with": 3}]},
    "p07": {"type": "versus", "items": [
        {"label": "“Fit gasket”", "sub": "Vague", "icon": "cross", "tone": "bad", "with": "example"},
        {"label": "“Correct gasket, fully seated, no twist”", "sub": "Measurable", "icon": "check", "tone": "good", "with": "example"}]},
    "p08": {"type": "flow", "items": [
        {"label": "Effect", "sub": "Water ingress", "icon": "warning", "tone": "bad", "with": 0},
        {"label": "Failure mode", "sub": "Missing or twisted", "icon": "cross", "tone": "bad", "with": 1},
        {"label": "Cause", "sub": "Mixed bin, no seating check", "icon": "search", "with": "example"}]},
    "p09": {"type": "bars", "label": "", "note": "Severity · Occurrence · Detection, 1 to 10", "with": "example", "items": [
        {"label": "Sev.", "value": 8, "tone": "bad", "with": "example"},
        {"label": "Occ.", "value": 5, "with": "example"},
        {"label": "Det.", "value": 6, "with": "example"}]},
    "p10": {"type": "stat", "value": 240, "icon": "warning", "label": "RPN for the gasket",
            "unit": "8 × 5 × 6", "with": 1},
    "p11": {"type": "ladder", "top": "HIGH", "bottom": "LOW", "items": [
        {"label": "Act, or justify why not", "icon": "warning", "tone": "bad", "with": 1},
        {"label": "Review and improve", "icon": "search", "with": 1},
        {"label": "Maintain and monitor", "icon": "check", "tone": "good", "with": 1}]},
    "p12": {"type": "versus", "items": [
        {"label": "Detection", "sub": "Final visual check", "icon": "search", "with": 1},
        {"label": "Prevention", "sub": "Stop the cause", "icon": "key", "tone": "good", "with": 0}]},
    "p13": {"type": "ladder", "top": "STRONGEST", "bottom": "WEAKEST", "items": [
        {"label": "Eliminate by design", "icon": "shape", "with": 0},
        {"label": "Prevent: key, lock", "icon": "key", "with": 1},
        {"label": "Detect automatically", "icon": "sensor", "with": 2},
        {"label": "Train, checklist", "icon": "clipboard", "with": 3}]},
    "p14": {"type": "compare", "before": {"label": "Before", "value": 240}, "after": {"label": "After", "value": 32},
            "unit": "RPN for the gasket", "note": "Occurrence 5 → 2 · Detection 6 → 2", "with": 3},
    "p15": {"type": "flow", "items": [
        {"label": "Control plan, SOP", "icon": "clipboard", "with": 0},
        {"label": "Weekly risk review", "icon": "calendar", "with": 1},
        {"label": "Copy to similar units", "icon": "sequence", "tone": "good", "with": 2}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "Which is a useful FMEA cause?",
        "options": ["Operator carelessness",
                    "Two gasket sizes share one bin at the station",
                    "Water gets inside the radio"],
        "correct": 1,
        "explanation": "A useful cause is a specific condition you can control. Carelessness is blame, and water "
                       "inside is the effect.",
        "q_script": "سؤال سريع. أنهي واحد فيهم سبب مفيد في الـ FMEA? خدوا كام ثانية.",
        "a_script": "التاني. ده ظرف محدد تقدروا تتحكموا فيه. الإهمال مجرد لوم, والمية جوه هي الأثر.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "After adding a sensor and a leak test, the team wants to cut Severity from 8 to 4. Is "
                    "that right?",
        "options": ["Yes: the risk is lower now",
                    "No: Severity changes only if the effect changes",
                    "Yes, if the RPN stays under 100"],
        "correct": 1,
        "explanation": "Severity rates the effect. Water inside a radio is just as bad as before. The new "
                       "controls lower Occurrence and Detection, not Severity.",
        "q_script": "سؤال كمان, وده سيناريو. بعد إضافة حساس واختبار تسريب, الفريق عايز ينزل الشدة من تمانية "
                    "لأربعة. صح كده? فكروا.",
        "a_script": "لأ. الشدة بتقيس الأثر, والمية جوه وحشة زي الأول بالظبط. الضوابط الجديدة بتنزل الحدوث "
                    "والاكتشاف بدالها.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
