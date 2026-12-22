"""a3_problem_solving in Egyptian Arabic, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Egyptian Arabic neural female voice (ar-EG-SalmaNeural).

  bash tools/build_hindi.sh a3_problem_solving_arz --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "a3_arz"
NAME = "a3_problem_solving_arz"
LANG = "arz"
VOICE = "ar-EG-SalmaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Egyptian Arabic script for the voice. Longest first.
SPOKEN = {
    "Burn Down Chart": "بيرن داون تشارت",
    "Five Whys": "فايف وايز",
    "Ishikawa": "إيشيكاوا",
    "Genbutsu": "غينبوتسو",
    "Genjitsu": "غينجيتسو",
    "Pareto": "باريتو",
    "Gemba": "غيمبا",
    "PDCA": "بي دي سي إيه",
    "MES": "إم إي إس",
    "SOP": "إس أو بي",
    "A3": "إيه ثلاثة",
    "3G": "ثري جي",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "خمسمية ستة وسبعين سيرفر فشلوا في أول اختبار تشغيل في أربع أسابيع. أول حل اتقال? نزود "
    "اتنين مفتشين كمان. حصلت معاكم قبل كده? في الدرس ده هتتعلموا حل المشاكل بالـ A3. هتشوفوا "
    "إزاي تحكوا قصة المشكلة كلها في صفحة واحدة, من الفجوة الحقيقية لحد حل متثبت. هنتابع "
    "كارتيك, مهندس اختبار على خط تجميع سيرفرات, وهو بيكتب أول A3 ليه."
)
OUTRO_SCRIPT = (
    "يبقى, تلات حاجات تفتكروها. ابدأوا بفجوة تتقاس, عمرها ما تكون سبب أو حل. روحوا وشوفوا, "
    "وأثبتوا كل سبب بدليل. وما توحدوش غير اللي التجربة أثبتته فعلًا. ودي مهمتكم الأسبوع ده. "
    "اختاروا مشكلة بتتكرر, واكتبوا بيان المشكلة بتاعها على ورقة A3. برافو عليكم إنكم خلصتوا "
    "الدرس ده. الجاي, هتتعلموا الـ Burn Down Chart, متابعة الشغل قدام الوقت."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What an A3 Is",
        "points": [("Named after the A3 paper size", "الـ A3 اسمه جاي"),
                   ("The whole problem story on one page", "بيحكي قصة المشكلة كلها"),
                   ("Define, find causes, test, sustain", "بتحددوا المشكلة"),
                   ("Visual, and built as a team", "هو مرئي")],
        "example": "Karthik's report said “operators are careless”. His manager handed back one blank A3 "
                   "sheet.",
        "example_cue": "تقريره قال",
        "script": "الـ A3 اسمه جاي من مقاس ورق. بيحكي قصة المشكلة كلها في صفحة واحدة. بتحددوا المشكلة, "
                  "وتلاقوا أسبابها الحقيقية, وتجربوا حلول وتحافظوا على النتايج. هو مرئي, وبتبنوه كفريق. وده "
                  "أول A3 لكارتيك. تقريره قال إن العمال مهملين. مديره رجعهوله, ومعاه ورقة A3 فاضية. طب إيه "
                  "اللي يتحسب مشكلة بجد?",
    },
    {
        "key": "p02", "num": 2, "title": "Problems Are Gaps",
        "points": [("A problem is a measurable gap", "المشكلة هي فجوة"),
                   ("Don't jump from complaint to solution", "الـ A3 بيمنعكم تنطوا"),
                   ("A gap can be measured and investigated", "الفجوة تتقاس")],
        "example": "“Operators are careless” is blame. “Boot failures rose to 4.8%” is a gap.",
        "example_cue": "قارنوا جملتين",
        "script": "الفكرة الأساسية كده. المشكلة هي فجوة, بين اللي بيحصل والمعيار اللي محتاجينه. الـ A3 "
                  "بيمنعكم تنطوا من الشكوى للحل على طول. قارنوا جملتين. العمال مهملين, ده لوم. أعطال "
                  "التشغيل زادت لأربعة وتمنية من عشرة في المية. دي فجوة. الفجوة تتقاس. وكمان تقدروا تحققوا "
                  "فيها. أنهي نوع من الجمل بتسمعوه أكتر عندكم?",
    },
    {
        "key": "p03", "num": 3, "title": "Where A3 Fits: PDCA",
        "points": [("Problems that keep coming back", "استخدموه للمشاكل"),
                   ("Problems teams must solve together", "بيلمع لما"),
                   ("Built on Plan · Do · Check · Act", "هو ماشي على PDCA")],
        "example": "Karthik's boot failures: repeated, costly and cross-functional.",
        "example_cue": "أعطال كارتيك",
        "script": "الـ A3 مكانه فين? استخدموه للمشاكل اللي بترجع تاني. العيوب المتكررة, والتوقفات, "
                  "والنواقص, والإنتاج الناقص أمثلة كويسة. بيلمع لما الإنتاج والجودة والهندسة يحلوا حاجة مع "
                  "بعض. ومن تحت, هو ماشي على PDCA. بتخططوا, وبعدين تعملوا تجربة صغيرة. تراجعوا النتايج قدام "
                  "الهدف. وبعدين تتصرفوا, بالتوحيد أو بإعادة التفكير. أعطال كارتيك مناسبة جدًا. طب إيه اللي "
                  "يتكتب في الورقة?",
    },
    {
        "key": "p04", "num": 4, "title": "Anatomy of an A3",
        "points": [("Left: background, current condition, target", "الجنب الشمال"),
                   ("Root-cause analysis: why the gap exists", "تحليل السبب الجذري بيشرح"),
                   ("Right: countermeasures, plan, follow-up", "الجنب اليمين"),
                   ("Each panel answers one question", "كل خانة بتجاوب")],
        "example": "Karthik's sheet: seven panels, one page, read left to right.",
        "example_cue": "ورقة كارتيك فيها",
        "script": "تخيلوا الورقة. الجنب الشمال بيحكي القصة لحد دلوقتي. الخلفية بتقول ليه ده مهم دلوقتي. "
                  "الوضع الحالي بيوري اللي بيحصل. الهدف بيقول أنهي نتيجة, وإمتى. تحليل السبب الجذري بيشرح "
                  "ليه الفجوة موجودة. الجنب اليمين بيروح للتنفيذ, بالإجراءات المضادة والخطة والمتابعة. كل "
                  "خانة بتجاوب على سؤال واحد. ورقة كارتيك فيها سبع خانات, بتتقري من الشمال لليمين. تعرفوا "
                  "السؤال ورا كل واحدة?",
    },
    {
        "key": "p05", "num": 5, "title": "The Problem Statement",
        "points": [("Name the gap, never a cause", "بيسمي الفجوة"),
                   ("Line · product · period · measure", "سموا الخط"),
                   ("Clear denominator, same definitions", "استخدموا مقام واحد واضح"),
                   ("No blame, no solution", "مفيش لوم")],
        "example": "Line 2, last month: 4.8% of 12,000 servers failed first boot test, vs a 1.5% reference.",
        "example_cue": "ودي نسخة كارتيك",
        "script": "دلوقتي, أصعب خانة تظبطوها. بيان المشكلة الكويس بيسمي الفجوة, بس عمره ما يدّعي سبب. سموا "
                  "الخط, والمنتج, والفترة, والمقياس. استخدموا مقام واحد واضح ونفس التعريفات. ودي نسخة "
                  "كارتيك. في آخر شهر على خط اتنين, أعطال أول اختبار تشغيل كان متوسطها أربعة وتمنية من عشرة "
                  "في المية. المرجع كان واحد ونص, على اتناشر ألف سيرفر. لاحظتوا إيه اللي ناقص? مفيش لوم, "
                  "ومفيش حل.",
    },
    {
        "key": "p06", "num": 6, "title": "Go and See: the 3G",
        "points": [("Gemba: the real place", "Gemba هو المكان الحقيقي"),
                   ("Genbutsu: the real things", "Genbutsu يعني"),
                   ("Genjitsu: the real facts", "Genjitsu يعني")],
        "example": "7 of 10 failed servers at the bench: a memory module sitting slightly raised.",
        "example_cue": "كارتيك جاب عشرة",
        "script": "قبل ما تفتحوا أي شيت, روحوا وشوفوا. اللين بيسميها 3G. Gemba هو المكان الحقيقي, فتقفوا "
                  "عند محطة الاختبار. Genbutsu يعني الحاجات الحقيقية, زي السيرفرات البايظة والتجهيزات "
                  "وسجلات الاختبار. Genjitsu يعني الحقايق الحقيقية, اللي بتتأكدوا منها بنفسكم. كارتيك جاب "
                  "عشرة سيرفرات بايظة على البنش. في سبعة منهم, موديول الميموري كان مرفوع شوية. هل كان أي "
                  "تقرير هيوريه ده?",
    },
    {
        "key": "p07", "num": 7, "title": "Data You Can Trust",
        "points": [("One clear definition", "بتبدأ بتعريف واضح"),
                   ("Count unique units: retests can't hide failures", "ليه فريدة?"),
                   ("Check timestamps, serials, calibration", "التوقيتات مظبوطة"),
                   ("Line log matches the MES", "سجل الخط")],
        "example": "First-pass failure rate = unique servers failing their first valid test ÷ unique servers "
                   "tested.",
        "example_cue": "نسبة الفشل من أول مرة هي",
        "script": "الداتا الكويسة بتبدأ بتعريف واضح. قاعدة كارتيك بسيطة. نسبة الفشل من أول مرة هي السيرفرات "
                  "الفريدة اللي فشلت في أول اختبار صالح, مقسومة على السيرفرات الفريدة اللي اتختبرت. ليه "
                  "فريدة? إعادة الاختبار ممكن تخبي الأعطال, أو تعد سيرفر واحد مرتين. وبعدين راجعوا الداتا "
                  "نفسها. التوقيتات مظبوطة, وكل رقم مسلسل فريد? جهاز الاختبار معاير? سجل الخط مطابق للـ "
                  "MES? ساعتها بس تثقوا في الرسم.",
    },
    {
        "key": "p08", "num": 8, "title": "Seeing the Gap",
        "points": [("Weekly trend: rising every week", "الاتجاه الأسبوعي عند كارتيك زاد"),
                   ("About 400 extra failures", "يعني تقريبًا أربعمية"),
                   ("Pareto: sort failures by mode", "وبعدين رسم Pareto")],
        "example": "Memory not detected: 288 of 576 failures, half of the total.",
        "example_cue": "الميموري مش متعرفة",
        "script": "طب الرسم وَرّى إيه? الاتجاه الأسبوعي عند كارتيك زاد كل أسبوع. في الأسبوع الرابع, وصل "
                  "خمسة ونص في المية. بالنسبة المرجعية, المتوقع حوالي مية وتمانين عطل. هو كان عنده خمسمية "
                  "ستة وسبعين. يعني تقريبًا أربعمية زيادة. وبعدين رسم Pareto قسمهم حسب نوع العطل. الميموري "
                  "مش متعرفة كانت نصهم. الفجوة واضحة, بس ده ما يثبتش السبب. هتبدأوا منين?",
    },
    {
        "key": "p09", "num": 9, "title": "Target & Scope",
        "points": [("Target: 2% or less within 6 weeks", "هدف كارتيك كان واضح"),
                   ("Guardrails: test time, retests, escapes", "وحطوا حدود أمان كمان"),
                   ("Scope: what's in, what's out", "وبعدين حددوا النطاق")],
        "example": "Out of scope: loosening the test limits to look better.",
        "example_cue": "توسيع حدود الاختبار",
        "script": "بعد كده, حطوا هدف يتختبر فعلًا. هدف كارتيك كان واضح. نقلل أعطال أول اختبار تشغيل على خط "
                  "اتنين لاتنين في المية أو أقل, خلال ست أسابيع. وحطوا حدود أمان كمان, زي وقت الاختبار "
                  "ونسبة إعادة الاختبار والعيوب اللي بتهرب. دي بتمنع المكسب بالغش. وبعدين حددوا النطاق. "
                  "أعطال الميموري على خط اتنين جوه. توسيع حدود الاختبار برّه. شايفين ليه?",
    },
    {
        "key": "p10", "num": 10, "title": "Exploring Causes: Ishikawa",
        "points": [("Think broadly first", "فكروا على نطاق واسع"),
                   ("Six M's: people, machine, method…", "بيقسم الأسباب المحتملة"),
                   ("Every branch is a guess until checked", "كل فرع مجرد")],
        "example": "Is insertion trained? Has the chassis changed? Does latching vary by lot?",
        "example_cue": "فريق كارتيك سأل",
        "script": "طب ليه الفجوة موجودة? أولًا, فكروا على نطاق واسع بمخطط Ishikawa. بيقسم الأسباب المحتملة "
                  "على ستة إم. الناس, والماكينة, والطريقة, والخامة, والقياس, والبيئة. فريق كارتيك سأل أسئلة "
                  "في كل واحدة. طريقة التركيب متدربين عليها? الشاسيه اتغير? قفل الموديول بيختلف حسب اللوط? "
                  "خلوا بالكم. كل فرع مجرد تخمين لحد ما تتأكدوا منه. طب إزاي تضيقوا الدايرة?",
    },
    {
        "key": "p11", "num": 11, "title": "Root Cause: Five Whys",
        "points": [("Ask why, step by step", "انزلوا لتحت بالـ Five Whys"),
                   ("End at a process cause you can fix", "ده سبب في العملية"),
                   ("A chain isn't proof: test it", "بس السلسلة")],
        "example": "Root cause: work instructions weren't reviewed when the chassis changed.",
        "example_cue": "تعليمات الشغل ما اتراجعتش",
        "script": "وبعدين انزلوا لتحت بالـ Five Whys. ليه السيرفرات فشلت في اختبار التشغيل? موديول ميموري "
                  "ما دخلش للآخر. ليه? القفل اتقفل قبل ما الموديول ينزل خالص. ليه? الشاسيه الجديد ساب مساحة "
                  "أقل للضغط على طول. ليه الطريقة ما اتغيرتش? تعليمات الشغل ما اتراجعتش لما الشاسيه اتغير. "
                  "ده سبب في العملية تقدروا تصلحوه. بس السلسلة مش دليل. كارتيك ضغط موديولات بزاوية, والعطل "
                  "ظهر كل مرة.",
    },
    {
        "key": "p12", "num": 12, "title": "Countermeasures & Containment",
        "points": [("Break the verified cause", "تكسر السبب"),
                   ("Judge: effect, risk, cost, sustain", "قيّموا كل واحد"),
                   ("Contain now, fix for good", "وفي نفس الوقت, احتووا")],
        "example": "Insertion guide · latch check · work-instruction review on every chassis change",
        "example_cue": "فريق كارتيك اختار تلاتة",
        "script": "دلوقتي اختاروا إجراءات مضادة تكسر السبب. فريق كارتيك اختار تلاتة. دليل تركيب يخلي "
                  "الموديول مستقيم. فحص للقفل قبل ما السيرفر يسيب المحطة. ومراجعة لتعليمات الشغل مع كل "
                  "تغيير في الشاسيه. قيّموا كل واحد بالتأثير والمخاطرة والتكلفة وسهولة الاستمرار. وفي نفس "
                  "الوقت, احتووا المشكلة. السيرفرات المشكوك فيها اتحجزت واتفحصت تاني. الاحتواء بيحمي "
                  "العميل, بس هو مش الحل.",
    },
    {
        "key": "p13", "num": 13, "title": "Plan & Owners",
        "points": [("One owner, a due date, evidence", "خطتكم بتحدد مسؤول واحد"),
                   ("Weeks 1–2: confirm cause, pilot", "هندسة الاختبار تأكد"),
                   ("Weeks 3–4: update SOP, train every shift", "الصيانة والإنتاج"),
                   ("Weeks 5–6: verify the results", "الجودة تتحقق")],
        "example": "Stuck? Escalate with the exact blocker and the decision you need.",
        "example_cue": "وقفتوا?",
        "script": "الإجراء اللي ملوش مسؤول نادرًا ما يحصل. يبقى خطتكم بتحدد مسؤول واحد, وميعاد تسليم, "
                  "والدليل لكل إجراء. هندسة الاختبار تأكد السبب في الأسبوع الأول. هندسة العمليات تجرب دليل "
                  "التركيب في الأسبوع التاني. الصيانة والإنتاج يحدثوا الـ SOP ويدربوا كل وردية لحد الأسبوع "
                  "الرابع. الجودة تتحقق من النتايج في الأسبوع الخامس والسادس. وقفتوا? صعّدوا بالعائق "
                  "بالظبط. طب إزاي تعرفوا إنها نجحت?",
    },
    {
        "key": "p14", "num": 14, "title": "Pilot & Check",
        "points": [("Same product mix as the baseline", "بنفس خليط المنتجات"),
                   ("4.8% down to 1.6%: target met", "الأعطال نزلت"),
                   ("Guardrails checked too", "هو راجع حدود الأمان"),
                   ("Missed? Revisit the cause, not the target", "لو ما كانتش ثبتت")],
        "example": "Pilot: 48 failures in 3,000 servers = 1.6%.",
        "example_cue": "كارتيك عملها",
        "script": "التجربة تجربة, مش إعلان. كارتيك عملها على تلات تلاف سيرفر, بنفس خليط المنتجات اللي في "
                  "الأساس. الأعطال نزلت لواحد وستة من عشرة في المية. الهدف اتحقق. بس هو راجع حدود الأمان "
                  "كمان. وقت الاختبار فضل ثابت, ومفيش نوع عطل تاني زاد. هل ثبتت في كل وردية? أيوه. لو ما "
                  "كانتش ثبتت, ترجعوا للسبب, وعمركم ما تغيروا الهدف في السر.",
    },
    {
        "key": "p15", "num": 15, "title": "Sustain & Your 30-Day A3",
        "points": [("Update SOP, checklist, training", "حدثوا الـ SOP"),
                   ("Shift-start check; review at 30/60/90 days", "ضيفوا فحص للقفل"),
                   ("Copy only to lines that truly match", "انقلوها لخطوط تانية"),
                   ("Your own A3 in 30 days", "دلوقتي دوركم")],
        "example": "Days 1–5: one real problem, baseline at the gemba. Day 20: causes and pilot. Day 30: "
                   "present your A3.",
        "example_cue": "في أول خمس أيام",
        "script": "وأخيرًا, خلوا الطريقة الجديدة هي العادية. حدثوا الـ SOP والتشيك ليست والتدريب. ضيفوا فحص "
                  "للقفل في بداية كل وردية, وراجعوا الاتجاه بعد تلاتين وستين وتسعين يوم. انقلوها لخطوط "
                  "تانية بس بعد ما تتأكدوا إنها شبهها فعلًا. دلوقتي دوركم. في أول خمس أيام, اختاروا مشكلة "
                  "حقيقية وشوفوا الأساس بتاعها في الـ Gemba. لحد يوم عشرين, اتأكدوا من الأسباب واعملوا "
                  "تجربة. لحد يوم تلاتين, اعرضوا الـ A3 بتاعكم.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "A3 paper size", "icon": "label", "with": 0},
        {"label": "One-page story", "icon": "clipboard", "with": 1},
        {"label": "Causes, tests, results", "icon": "search", "with": 2},
        {"label": "Built as a team", "icon": "person", "with": 3}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "“Operators are careless”", "sub": "Karthik's first report", "icon": "cross", "tone": "bad", "with": "example"},
            {"label": "One blank A3 sheet", "sub": "His manager's answer", "icon": "clipboard", "tone": "good", "with": "example"}]}},
    "p02": {"type": "versus", "items": [
        {"label": "Blame", "sub": "“Operators are careless”", "icon": "person", "tone": "bad", "with": "example"},
        {"label": "Gap", "sub": "Boot failures up to 4.8%", "icon": "chartUp", "tone": "good", "with": "example"}]},
    "p03": {"type": "icons", "items": [
        {"label": "Repeated defects", "icon": "warning", "with": 0},
        {"label": "Downtime, shortages", "icon": "clock", "with": 0},
        {"label": "Cross-functional", "icon": "person", "with": 1}],
        "then": {"type": "flow", "with": 2, "items": [
            {"label": "Plan", "icon": "clipboard", "with": 2},
            {"label": "Do", "sub": "Small pilot", "icon": "wrench", "with": 2},
            {"label": "Check", "sub": "Against target", "icon": "search", "with": 2},
            {"label": "Act", "sub": "Standardize", "icon": "check", "tone": "good", "with": 2}]}},
    "p04": {"type": "doc", "items": [
        {"label": "Background · why now", "icon": "label", "with": 0},
        {"label": "Current condition · target", "icon": "chartUp", "with": 0},
        {"label": "Root cause · why the gap", "icon": "search", "with": 1},
        {"label": "Countermeasures · plan", "icon": "wrench", "with": 2},
        {"label": "Follow-up · did it work?", "icon": "check", "with": 2}]},
    "p05": {"type": "versus", "items": [
        {"label": "Weak", "sub": "“Quality is poor everywhere”", "icon": "cross", "tone": "bad", "with": 0},
        {"label": "Precise", "sub": "Line 2 · last month · 4.8% vs 1.5%", "icon": "check", "tone": "good", "with": "example"}]},
    "p06": {"type": "icons", "items": [
        {"label": "Gemba", "sub": "Real place", "icon": "walk", "with": 0},
        {"label": "Genbutsu", "sub": "Real things", "icon": "chip", "with": 1},
        {"label": "Genjitsu", "sub": "Real facts", "icon": "search", "with": 2}],
        "then": {"type": "stat", "value": 7, "suffix": " / 10", "icon": "chip", "label": "failed servers on the bench",
                 "unit": "a memory module sitting slightly raised", "with": "example"}},
    "p07": {"type": "flow", "items": [
        {"label": "Clear definition", "icon": "clipboard", "with": 0},
        {"label": "Unique servers", "icon": "count", "with": 1},
        {"label": "Timestamps, serials", "icon": "barcode", "with": 2},
        {"label": "Log matches MES", "icon": "check", "tone": "good", "with": 3}]},
    "p08": {"type": "bars", "label": "", "note": "First boot-test failures per 1,000 servers, by week", "items": [
        {"label": "W1", "value": 41, "with": 0},
        {"label": "W2", "value": 46, "with": 0},
        {"label": "W3", "value": 50, "with": 0},
        {"label": "W4", "value": 55, "tone": "bad", "with": 0}],
        "then": {"type": "bars", "label": "", "note": "Failure modes: 576 first-pass failures", "with": 2, "items": [
            {"label": "Memory", "value": 288, "tone": "bad", "with": 2},
            {"label": "Fan", "value": 144, "with": 2},
            {"label": "Network", "value": 86, "with": 2},
            {"label": "Other", "value": 58, "with": 2}]}},
    "p09": {"type": "icons", "items": [
        {"label": "Target", "sub": "≤ 2% in 6 weeks", "icon": "pin", "tone": "good", "with": 0},
        {"label": "Guardrails", "sub": "Test time, retests, escapes", "icon": "shield", "with": 1}],
        "then": {"type": "versus", "with": 2, "items": [
            {"label": "Out of scope", "sub": "Loosening test limits", "icon": "cross", "tone": "bad", "with": 2},
            {"label": "In scope", "sub": "Memory failures, Line 2", "icon": "check", "tone": "good", "with": 2}]}},
    "p10": {"type": "icons", "items": [
        {"label": "People", "icon": "person", "with": 1},
        {"label": "Machine", "icon": "gear", "with": 1},
        {"label": "Method", "icon": "clipboard", "with": 1},
        {"label": "Material", "icon": "box", "with": 1},
        {"label": "Measurement", "icon": "scale", "with": 1},
        {"label": "Environment", "icon": "wave", "with": 1}]},
    "p11": {"type": "steps", "items": [
        {"label": "Module not fully seated", "with": 0},
        {"label": "Latch closed too early", "with": 0},
        {"label": "Less room in new chassis", "with": 0},
        {"label": "Instructions not reviewed", "with": "example"}],
        "then": {"type": "stat", "value": 100, "suffix": "%", "icon": "test", "label": "fault reproduced",
                 "unit": "pressing modules at an angle", "with": 2}},
    "p12": {"type": "flow", "items": [
        {"label": "Insertion guide", "icon": "shape", "with": "example"},
        {"label": "Latch check", "icon": "sensor", "with": "example"},
        {"label": "Review on chassis change", "icon": "clipboard", "tone": "good", "with": "example"}],
        "then": {"type": "flow", "with": 2, "items": [
            {"label": "Containment", "sub": "Protects the customer now", "icon": "lock", "with": 2},
            {"label": "Countermeasure", "sub": "Removes the cause for good", "icon": "key", "tone": "good", "with": 2}]}},
    "p13": {"type": "timeline", "items": [
        {"label": "Confirm cause, pilot", "sub": "Weeks 1–2", "icon": "test", "with": 1},
        {"label": "Update SOP, train", "sub": "Weeks 3–4", "icon": "clipboard", "with": 2},
        {"label": "Verify results", "sub": "Weeks 5–6", "icon": "check", "tone": "good", "with": 3}]},
    "p14": {"type": "compare", "before": {"label": "Baseline", "value": 4.8}, "after": {"label": "Pilot", "value": 1.6},
            "decimals": 1, "suffix": "%", "unit": "servers failing first boot test",
            "note": "Target ≤ 2%: met", "with": 1},
    "p15": {"type": "timeline", "items": [
        {"label": "One real problem, baseline", "sub": "Days 1–5", "icon": "walk", "with": "example"},
        {"label": "Causes and pilot", "sub": "By day 20", "icon": "search", "with": "example"},
        {"label": "Present your A3", "sub": "Day 30", "icon": "clipboard", "tone": "good", "with": "example"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "Which is the best A3 problem statement?",
        "options": ["Operators are careless when fitting memory",
                    "Line 2 first boot-test failures averaged 4.8% vs 1.5% over 4 weeks",
                    "We need two more inspectors at test"],
        "correct": 1,
        "explanation": "It names the line, period and measure, with a reference, and claims no cause. The others "
                       "are a blame and a solution.",
        "q_script": "سؤال سريع. أنهي واحد من دول أحسن بيان مشكلة في الـ A3? خدوا كام ثانية.",
        "a_script": "التاني. بيسمي الخط والفترة والمقياس, وما بيدّعيش سبب. الباقيين واحد لوم وواحد حل.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "Karthik's pilot meets the target, but the retest rate doubles. What should he do?",
        "options": ["Standardize anyway: the target is met",
                    "Investigate the guardrail before standardizing",
                    "Raise the target to 3% to be safe"],
        "correct": 1,
        "explanation": "A guardrail moved, so the change may be hiding failures in retests instead of removing "
                       "them. Understand it before you standardize.",
        "q_script": "كمان سؤال, والمرة دي موقف. تجربة كارتيك حققت الهدف, بس نسبة إعادة الاختبار اتضاعفت. يعمل "
                    "إيه? فكروا شوية.",
        "a_script": "حققوا قبل ما توحدوا. حد أمان اتحرك, يبقى الحل ممكن يكون بيخبي الأعطال, مش بيشيلها.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
