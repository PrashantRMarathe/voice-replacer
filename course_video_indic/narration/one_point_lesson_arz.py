"""one_point_lesson in Egyptian Arabic, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Egyptian Arabic neural female voice (ar-EG-SalmaNeural).

  bash tools/build_hindi.sh one_point_lesson_arz --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "op_arz"
NAME = "one_point_lesson_arz"
LANG = "arz"
VOICE = "ar-EG-SalmaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Egyptian Arabic script for the voice. Longest first.
SPOKEN = {
    "One Point Lesson": "وان بوينت ليسون",
    "Poka Yoke": "بوكا يوكي",
    "Kaizen": "كايزن",
    "Gemba": "غيمبا",
    "OPL": "أو بي إل",
    "SOP": "إس أو بي",
    "PCB": "بي سي بي",
    "AOI": "إيه أو آي",
    "ESD": "إي إس دي",
    "TPM": "تي بي إم",
    "5S": "خمسة إس",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "وردية الليل. عامل جديد ركّب كونكتور بالمقلوب وكسره. وردية النهار كانت عارفة الحركة, بس "
    "محدش قالها. حصلت معاكم? في الدرس ده هتتعلموا الـ One Point Lesson. صفحة واحدة بالصور "
    "تعلّم حاجة واحدة كويس, عند المحطة نفسها. هنتابع رافي, مشرف وردية على خط أجهزة تسجيل "
    "فيديو, وهو بيعمل أول دروسه."
)
OUTRO_SCRIPT = (
    "تلات حاجات تفتكروها. موضوع واحد, ونقطة واحدة واضحة, وصورة قوية. علّموه في الـ Gemba, "
    "واتأكدوا منه بمراقبة الشغل. واتحكموا فيه, علشان يفضل مطابق للمعيار الحالي. مهمتكم "
    "الأسبوع ده: اختاروا غلطة بتتكرر, واكتبوا لها One Point Lesson. شغل ممتاز إنكم خلصتوا "
    "الدرس ده. الجاي, هتتعلموا Poka Yoke, منع الغلط."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What a One Point Lesson Is",
        "points": [("One thing, on one page", "بيعلّم حاجة واحدة في صفحة واحدة"),
                   ("Short: learned in minutes", "قصير, فتتعلموه"),
                   ("Visual: good and bad examples", "بالصور"),
                   ("Taught at the workplace", "وبيتشرح في مكان الشغل نفسه")],
        "example": "Ravi's first OPL, connector insertion: the right grip, the wrong grip, and the click to "
                   "listen for.",
        "example_cue": "أول درس لرافي",
        "script": "الفكرة الأساسية. الـ One Point Lesson, أو OPL, بيعلّم حاجة واحدة في صفحة واحدة. قصير, "
                  "فتتعلموه في دقايق. بالصور, فيه أمثلة واضحة للصح والغلط. وبيتشرح في مكان الشغل نفسه. أول "
                  "درس لرافي كان عن تركيب الكونكتور. صورة للمسكة الصح, وصورة للغلط, والتكة اللي تسمعوها. "
                  "تفتكروا ماينفعش يحل محل إيه?",
    },
    {
        "key": "p02", "num": 2, "title": "What an OPL Is Not",
        "points": [("Never replaces your SOP", "الـ OPL عمره ما بيحل محل الـ SOP"),
                   ("No big topic squeezed onto one page", "ومش بيحشر"),
                   ("Reinforces one critical point", "بيثبّت نقطة مهمة واحدة")],
        "example": "Ravi's connector lesson sits beside the SOP and points to the exact step it supports.",
        "example_cue": "درس الكونكتور بتاع رافي",
        "script": "الـ OPL عمره ما بيحل محل الـ SOP. مش تعليمات شغل, ولا مواصفات كاملة, ولا شهادة. ومش "
                  "بيحشر موضوع كبير في صفحة زحمة. بالعكس, بيثبّت نقطة مهمة واحدة علشان الناس تفتكرها. درس "
                  "الكونكتور بتاع رافي متعلق جنب الـ SOP, وبيشاور على الخطوة اللي بيدعمها بالظبط. فالمعيار "
                  "يفضل هو الأساس, والـ OPL يثبّته. ليه ده يستاهل التعب?",
    },
    {
        "key": "p03", "num": 3, "title": "Why OPLs Pay Off",
        "points": [("Closes skill gaps between shifts", "الـ OPL بيقفل فجوات المهارة"),
                   ("New people learn faster", "الجداد بيتعلموا أسرع"),
                   ("Lessons from defects shared quickly", "دروس العيوب"),
                   ("Skilled operators become trainers", "والعمال الشاطرين")],
        "example": "Night shift cracked 14 connectors a week; day shift cracked 2. Same SOP, different "
                   "know-how.",
        "example_cue": "وردية رافي الليل كسرت",
        "script": "الـ OPL بيقفل فجوات المهارة بين الناس والورديات. وردية رافي الليل كسرت أربعتاشر كونكتور "
                  "في الأسبوع. وردية النهار كسرت اتنين. نفس الـ SOP, والخبرة مختلفة. الـ One Point Lesson "
                  "بينشرها في دقايق. الجداد بيتعلموا أسرع. دروس العيوب والأعطال بتتنقل بسرعة. والعمال "
                  "الشاطرين بيبقوا مدربين, وده بيبني ملكية حقيقية. والمكسب في الجودة والأمان والتكلفة. طب "
                  "أنهي أنواع?",
    },
    {
        "key": "p04", "num": 4, "title": "Types of OPL",
        "points": [("Basic knowledge, e.g. ESD handling", "درس معرفة أساسية"),
                   ("Problem: defect, cause and fix", "درس مشكلة"),
                   ("Improvement: a better method from Kaizen", "درس تحسين"),
                   ("Safety · Quality · Maintenance", "وبعدين فيه دروس الأمان")],
        "example": "Ravi's cracked-connector lesson is a problem type.",
        "example_cue": "درس الكونكتور المكسور بتاع رافي",
        "script": "فيه ستة أنواع شائعة. درس معرفة أساسية بيعلّم حاجة لازم الكل يعرفها, زي التعامل مع الـ "
                  "ESD. درس مشكلة بيشرح عيب, وسببه, وحله. درس تحسين بينقل طريقة أحسن من Kaizen. وبعدين فيه "
                  "دروس الأمان والجودة والصيانة. درس الكونكتور المكسور بتاع رافي نوعه مشكلة. الأسامي ممكن "
                  "تختلف عندكم. القاعدة لأ. نقطة واحدة واضحة. طب امتى تعملوا واحد?",
    },
    {
        "key": "p05", "num": 5, "title": "When to Create One",
        "points": [("A repeat defect just solved", "عيب متكرر لسه اتحل"),
                   ("New product, machine or jig", "منتج أو ماكينة"),
                   ("A step keeps being misunderstood", "خطوة في الـ SOP"),
                   ("A near miss or a skilled person's trick", "حادثة كانت هتحصل")],
        "example": "Ravi's trigger: the cause of the cracked connectors was found — now the fix had to reach "
                   "every shift.",
        "example_cue": "بالنسبة لرافي",
        "script": "اعملوه لما معلومة صغيرة تقدر تغيّر السلوك. عيب متكرر لسه اتحل. منتج أو ماكينة أو جيج "
                  "جديد وصل. خطوة في الـ SOP الناس بتفهمها غلط على طول. حادثة كانت هتحصل كشفت فجوة. أو حد "
                  "شاطر عارف حركة محدش غيره يعرفها. بالنسبة لرافي, السبب كان واضح. سبب كسر الكونكتورات "
                  "اتعرف. ودلوقتي الحل لازم يوصل لكل وردية. إيه اللي يتكتب في الصفحة?",
    },
    {
        "key": "p06", "num": 6, "title": "Structure of a Good OPL",
        "points": [("Number, title, revision, date", "ابدأوا برقم"),
                   ("Why it matters + the one key point", "بعدين قولوا ليه ده مهم"),
                   ("Visuals, steps, caution", "ضيفوا الصور"),
                   ("Owner, approval, training record", "واختموا بالمسؤول")],
        "example": "The page should make sense at a glance — could your newest operator read it in a minute?",
        "example_cue": "الصفحة لازم تتفهم",
        "script": "كل OPL ليه نفس الشكل, علشان الناس تعرف تبص فين. ابدأوا برقم, وعنوان قصير, والمراجعة, "
                  "والتاريخ. بعدين قولوا ليه ده مهم, واكتبوا النقطة الأساسية الواحدة. ضيفوا الصور وأي خطوات "
                  "بسيطة. حطوا تحذير لو فيه خطر. واختموا بالمسؤول, والاعتماد, وسجل التدريب. الصفحة لازم "
                  "تتفهم من نظرة. أجدد عامل عندكم يقدر يقرا بتاعكم في دقيقة?",
    },
    {
        "key": "p07", "num": 7, "title": "How to Prepare It",
        "points": [("Define one learning objective", "بتحديد هدف تعليمي واحد"),
                   ("Go to the gemba, verify the standard", "بعدين روحوا الـ Gemba"),
                   ("Simple words, real photos, good vs bad", "بعدها, اكتبوه"),
                   ("Check, then approve", "وبعدين خلوا الجودة")],
        "example": "Ravi photographed the real connector, at the real station.",
        "example_cue": "رافي صوّر",
        "script": "ابدأوا بتحديد هدف تعليمي واحد. بعدين روحوا الـ Gemba, وشوفوا الشغل الحقيقي. اتأكدوا من "
                  "المعيار المعتمد والسبب الجذري. بعدها, اكتبوه بكلام العمال البسيط. ضيفوا صور حقيقية, "
                  "وأسهم, وأمثلة صح وغلط. اكتبوه على النموذج المعتمد. وبعدين خلوا الجودة أو الهندسة تراجعه "
                  "وتعتمده. رافي صوّر الكونكتور الحقيقي, في المحطة الحقيقية. طب إزاي الصور تنجح?",
    },
    {
        "key": "p08", "num": 8, "title": "Visual Communication",
        "points": [("Real photos, arrows on the exact spot", "استخدموا صور حقيقية"),
                   ("Good and bad side by side", "حطوا الصح والغلط"),
                   ("Large text, plenty of space", "استخدموا خط كبير"),
                   ("Never use color as the only signal", "وعمركم ما تستخدموا اللون")],
        "example": "Ravi's OPL shows a tick, a cross, and the words good and not good.",
        "example_cue": "رافي حط علامة صح",
        "script": "الصور هي قلب الـ OPL. المتعلم يفهم النقطة قبل ما يقرا جملة. استخدموا صور حقيقية, بأسهم "
                  "ودواير على المكان بالظبط. حطوا الصح والغلط جنب بعض. استخدموا خط كبير ومساحة كفاية. بلاش "
                  "فقرات طويلة ومصطلحات. وعمركم ما تستخدموا اللون لوحده كإشارة. رافي حط علامة صح, وعلامة "
                  "غلط, وكلمتين كويس ومش كويس. طب تعلّموه إزاي?",
    },
    {
        "key": "p09", "num": 9, "title": "Delivering at the Gemba",
        "points": [("Explain why it matters", "اشرحوا ليه مهم"),
                   ("Show, demonstrate, compare", "وروا القطعة الحقيقية"),
                   ("Ask questions, let them try", "اسألوا أسئلة قصيرة"),
                   ("A signature alone proves nothing", "الإمضا لوحده")],
        "example": "Ravi teaches each lesson in 5 minutes at shift start, then watches every operator do it.",
        "example_cue": "رافي بيعلّم كل درس",
        "script": "علّموه مكان الشغل. اشرحوا ليه مهم للجودة أو الأمان. وروا القطعة الحقيقية. اعملوها ببطء, "
                  "وبعدين قارنوا الصح بالغلط. اسألوا أسئلة قصيرة للتأكد من الفهم. خلوا المتعلم يجرب, وصلحوا "
                  "الغلط فوراً. رافي بيعلّم كل درس في خمس دقايق أول الوردية. وبعدين بيراقب كل عامل وهو "
                  "بيعملها. الإمضا لوحده مابيثبتش حاجة. الـ OPL يفيد فين كمان?",
    },
    {
        "key": "p10", "num": 10, "title": "OPLs for Box Build & Quality",
        "points": [("Boards: AOI false call vs real defect", "على البوردات"),
                   ("Assembly: screw sequence, connector locking", "في التجميع"),
                   ("Test: firmware version check", "في الاختبار"),
                   ("Packing: label and accessory checks", "في التغليف")],
        "example": "Wrong PCB prevention: where to read the board number, how to match the model, what to do "
                   "on a mismatch.",
        "example_cue": "درس رافي اللي بعده",
        "script": "كل عملية تقريباً فيها موضوع OPL. على البوردات, علّموا الفرق بين إنذار AOI كاذب وعيب "
                  "حقيقي. في التجميع, علّموا ترتيب المسامير وقفل الكونكتور. في الاختبار, علّموا فحص نسخة "
                  "الفيرموير. في التغليف, علّموا فحص الليبل والملحقات. درس رافي اللي بعده كان منع الـ PCB "
                  "الغلط. رقم البورد فين, ومطابقة الموديل, وتعملوا إيه لو مختلف. أنهي موضوع يفيدكم?",
    },
    {
        "key": "p11", "num": 11, "title": "OPLs and Other Lean Tools",
        "points": [("After a Kaizen: the new method", "بعد Kaizen"),
                   ("After a Poka Yoke: what its alarm means", "بعد ما Poka Yoke"),
                   ("5S standards and machine care", "بيعلّم معايير الـ 5S"),
                   ("Lessons from root cause analysis", "بينقل دروس")],
        "example": "New fixture → an OPL on how to load it, and what the red light means.",
        "example_cue": "فريق رافي ركّب",
        "script": "الـ OPL بيشغّل أدوات اللين التانية على الأرض. بعد Kaizen, الـ OPL بيعلّم الطريقة "
                  "الجديدة. بعد ما Poka Yoke يتركب, بيشرح شغل الجهاز ومعنى إنذاره. بيعلّم معايير الـ 5S, "
                  "والعناية الأساسية بالمكن للـ TPM. بينقل دروس تحليل السبب الجذري. فريق رافي ركّب فكسشر "
                  "جديد. الـ OPL بتاعهم علّم إزاي يحمّلوه, ومعنى النور الأحمر. بس إزاي الـ OPL يفضل صح?",
    },
    {
        "key": "p12", "num": 12, "title": "Control and Revisions",
        "points": [("Number, owner, approver", "ادوله رقم مميز"),
                   ("Linked to the SOP it supports", "اربطوه بالـ SOP"),
                   ("Reviewed whenever anything changes", "راجعوه كل ما"),
                   ("Old copies removed from the line", "وشيلوا النسخ القديمة")],
        "example": "When the connector supplier changed, Ravi revised the lesson and pulled every old copy.",
        "example_cue": "لما مورد الكونكتور بتاع رافي",
        "script": "الـ OPL مستند متحكم فيه, حتى لو قصير. ادوله رقم مميز, ومسؤول, ومعتمِد. اربطوه بالـ SOP "
                  "اللي بيدعمه. راجعوه كل ما المنتج أو العملية أو المعيار يتغير. وشيلوا النسخ القديمة من "
                  "الخط. لما مورد الكونكتور بتاع رافي اتغير, عدّل الدرس وسحب كل نسخة قديمة. ودي القاعدة "
                  "الذهبية. الـ OPL عمره ما يتعارض مع المعيار الحالي. طب, نفع?",
    },
    {
        "key": "p13", "num": 13, "title": "Measuring Effectiveness",
        "points": [("Changed behavior is the result", "تغيير السلوك هو النتيجة"),
                   ("Check knowledge with questions", "فاختبروا المعرفة"),
                   ("Watch the method days later", "بعدين راقبوا الطريقة"),
                   ("Track the targeted defect", "وتابعوا العيب")],
        "example": "Night shift: 14 cracked connectors a week → 1 a week, six weeks after the lesson.",
        "example_cue": "وردية رافي الليل",
        "script": "ده الاختبار. خلاص التدريب مش النتيجة. تغيير السلوك هو النتيجة. فاختبروا المعرفة بأسئلة. "
                  "بعدين راقبوا الطريقة في الـ Gemba, بعدها بأيام. وتابعوا العيب المستهدف. وردية رافي الليل "
                  "كسرت أربعتاشر كونكتور في الأسبوع. بعد الدرس بست أسابيع, كسرت واحد. لو المشكلة فضلت, "
                  "ماتعيدوش التدريب وبس. بصوا للمعيار والعملية كمان. إيه الغلطات اللي تتجنبوها?",
    },
    {
        "key": "p14", "num": 14, "title": "Common Mistakes",
        "points": [("Too much content → split it", "محتوى كتير"),
                   ("Text only → add real photos", "كلام بس"),
                   ("Signature only → demonstrate and observe", "تدريب بالإمضا"),
                   ("Old version on the wall → revision control", "نسخة قديمة لسه")],
        "example": "Ravi's first draft covered four topics. He split it into four lessons.",
        "example_cue": "أول مسودة لرافي",
        "script": "خلوا بالكم من الغلطات دي. محتوى كتير في صفحة? قسّموه. كلام بس ومافيش صور? ضيفوا صور "
                  "حقيقية. تدريب بالإمضا بس? اشرحوا, واسألوا, وراقبوا. نسخة قديمة لسه على الحيطة? اتحكموا "
                  "في النسخ. مافيش متابعة? تابعوا العيب. وماتلوموش حد بالـ OPL. أول مسودة لرافي فيها أربع "
                  "مواضيع, قسّمها لأربع دروس. جاهزين?",
    },
    {
        "key": "p15", "num": 15, "title": "Roadmap & Creator Checklist",
        "points": [("Plan template, numbering, approval", "خططوا للنموذج"),
                   ("Pilot on the biggest defects or risks", "جربوا كام درس"),
                   ("Train the trainers, use at the gemba", "دربوا المشرفين"),
                   ("Measure the effect, build a library", "قيسوا الأثر")],
        "example": "Before release, ask: Is it correct? Is the point obvious?",
        "example_cue": "قبل ما تطلعوا أي درس",
        "script": "طبقوه على مراحل بسيطة. خططوا للنموذج والترقيم والاعتماد. جربوا كام درس على أكبر عيوبكم "
                  "أو مخاطر الأمان. دربوا المشرفين والعمال الشاطرين يعلّموها. بعدين استخدموها في اجتماعات "
                  "الوردية وفي الـ Gemba. قيسوا الأثر, وابنوا مكتبة متحكم فيها. قبل ما تطلعوا أي درس, "
                  "اسألوا نفسكم. هو صح? النقطة واضحة? علّموا نقطة واحدة كويس, وخلوها محدثة.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "One thing", "icon": "check"}, {"label": "Minutes to learn", "icon": "clock"},
        {"label": "Visual", "icon": "camera"}, {"label": "At the workplace", "icon": "wrench"}]},
    "p02": {"type": "versus", "items": [
        {"label": "Replacing the SOP", "sub": "or cramming a big topic", "icon": "cross", "with": 0},
        {"label": "Beside the SOP", "sub": "Points to the exact step", "icon": "clipboard", "with": 2}]},
    "p03": {"type": "compare", "before": {"label": "Night shift", "value": 14}, "after": {"label": "Day shift", "value": 2},
            "unit": "cracked connectors a week", "note": "Same SOP, different know-how", "with": "example"},
    "p04": {"type": "icons", "items": [
        {"label": "Basic knowledge", "icon": "chip", "with": 0}, {"label": "Problem", "icon": "warning", "with": 1},
        {"label": "Improvement", "icon": "chartUp", "with": 2}, {"label": "Safety", "icon": "shield", "with": 3},
        {"label": "Quality", "icon": "check", "with": 3}, {"label": "Maintenance", "icon": "wrench", "with": 3}]},
    "p05": {"type": "icons", "items": [
        {"label": "Repeat defect solved", "icon": "check"}, {"label": "New product or jig", "icon": "box"},
        {"label": "Misunderstood step", "icon": "search"}, {"label": "Near miss, or a trick", "icon": "warning"}]},
    "p06": {"type": "doc", "items": [
        {"label": "OPL-012 · Connector insertion · Rev B", "icon": "label", "with": 0},
        {"label": "Key point: push until it clicks", "icon": "key", "with": 1},
        {"label": "", "icon": "goodbad", "with": 2},
        {"label": "Caution: never force it", "icon": "warning", "with": 2},
        {"label": "Owner · approved · trained", "icon": "person", "with": 3}]},
    "p07": {"type": "flow", "items": [
        {"label": "One learning objective", "icon": "search"},
        {"label": "Go to the gemba", "sub": "Verify the standard", "icon": "walk"},
        {"label": "Simple words, real photos", "icon": "camera"},
        {"label": "Check, then approve", "icon": "check", "tone": "good"}]},
    "p08": {"type": "icons", "items": [
        {"label": "Real photos, arrows", "icon": "camera", "with": 0},
        {"label": "Good and bad side by side", "icon": "shape", "with": 1},
        {"label": "Large text, space", "icon": "label", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Color only", "sub": "Not everyone sees it", "icon": "warning"},
            {"label": "Tick, cross + words", "sub": "Good / not good", "icon": "check"}]}},
    "p09": {"type": "flow", "items": [
        {"label": "Explain why it matters", "icon": "person"},
        {"label": "Show, demonstrate, compare", "icon": "camera"},
        {"label": "Ask, then let them try", "icon": "hand"},
        {"label": "A signature proves nothing", "icon": "cross", "tone": "bad"}]},
    "p10": {"type": "flow", "items": [
        {"label": "Boards", "sub": "AOI false call vs real defect", "icon": "chip"},
        {"label": "Assembly", "sub": "Screw sequence, connector locking", "icon": "screw"},
        {"label": "Test", "sub": "Firmware version check", "icon": "test"},
        {"label": "Packing", "sub": "Label and accessories", "icon": "label"}]},
    "p11": {"type": "icons", "items": [
        {"label": "Kaizen", "icon": "chartUp"}, {"label": "Poka Yoke", "icon": "key"},
        {"label": "5S + TPM", "icon": "tray"}, {"label": "Root cause", "icon": "search"}]},
    "p12": {"type": "flow", "items": [
        {"label": "Number, owner, approver", "icon": "label"},
        {"label": "Linked to its SOP", "icon": "clipboard"},
        {"label": "Reviewed on every change", "icon": "sequence"},
        {"label": "Old copies removed", "icon": "trash", "tone": "good"}]},
    "p13": {"type": "icons", "items": [
        {"label": "Changed behavior", "icon": "person", "with": 0},
        {"label": "A few questions", "icon": "search", "with": 1},
        {"label": "Watch, days later", "icon": "clock", "with": 2}],
        "then": {"type": "compare", "before": {"label": "Before", "value": 14}, "after": {"label": "6 weeks after", "value": 1},
                 "unit": "cracked connectors a week, night shift", "note": "The lesson changed behavior", "with": "example"}},
    "p14": {"type": "icons", "items": [
        {"label": "Too much?", "sub": "Split it", "icon": "stack"},
        {"label": "Text only?", "sub": "Add real photos", "icon": "camera"},
        {"label": "Signature only?", "sub": "Observe the work", "icon": "hand"},
        {"label": "Old version?", "sub": "Revision control", "icon": "sequence"}]},
    "p15": {"type": "steps", "items": [
        {"label": "Template + numbering", "with": 0}, {"label": "Pilot on big defects", "with": 1},
        {"label": "Train the trainers", "with": 2}, {"label": "Use at the gemba", "with": 2},
        {"label": "Measure the effect", "with": 3}, {"label": "Build a library", "with": 3}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "A draft OPL covers connector insertion, screw torque, label checks and ESD on one page. "
                    "What's the problem?",
        "options": ["It needs more text", "It has too many points — split it into separate OPLs",
                    "It should be in color only"],
        "correct": 1,
        "explanation": "An OPL teaches ONE point. Four topics on one page dilute the message — make four focused "
                       "OPLs instead.",
        "q_script": "سؤال سريع. درس فيها تركيب الكونكتور, وعزم المسامير, وفحص الليبل, والـ ESD, في صفحة "
                    "واحدة. إيه المشكلة? فكروا ثواني.",
        "a_script": "فيها نقط كتير. الـ One Point Lesson بيعلّم حاجة واحدة. قسّموها لأربع دروس.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "Everyone signed the OPL two weeks ago, but the same defect is back. What should the "
                    "supervisor do FIRST?",
        "options": ["Make everyone sign it again", "Observe the work and check the standard, method and lesson",
                    "Blame the operators who signed", "Remove the OPL from the line"],
        "correct": 1,
        "explanation": "Signatures don't prove learning. Go and observe: is the method followed, is the standard "
                       "right, is the OPL clear? Then fix the cause.",
        "q_script": "واحد كمان, والمرة دي موقف. الكل مضى على الدرس من أسبوعين, بس نفس العيب رجع. المشرف يعمل "
                    "إيه الأول? فكروا شوية.",
        "a_script": "روحوا راقبوا الشغل. افحصوا الطريقة, والمعيار, والدرس نفسه. الإمضا مابيثبتش التعلم, "
                    "فدوروا على السبب الحقيقي.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
