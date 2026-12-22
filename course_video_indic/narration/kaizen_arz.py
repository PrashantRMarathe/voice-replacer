"""kaizen in Egyptian Arabic, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Egyptian Arabic neural female voice (ar-EG-SalmaNeural).

  bash tools/build_hindi.sh kaizen_arz --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "kz_arz"
NAME = "kaizen_arz"
LANG = "arz"
VOICE = "ar-EG-SalmaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Egyptian Arabic script for the voice. Longest first.
SPOKEN = {
    "Low Cost Automation": "لو كوست أوتوميشن",
    "Kaizen": "كايزن",
    "Gemba": "غيمبا",
    "Check": "تشيك",
    "Plan": "بلان",
    "PDCA": "بي دي سي إيه",
    "SDCA": "إس دي سي إيه",
    "ECRS": "إي سي آر إس",
    "TAKT": "تاكت",
    "SOP": "إس أو بي",
    "Act": "آكت",
    "Do": "دو",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "كل شاشة على خط سوريش كانت بتتقلب مرتين. على وشها, وبعدين على ضهرها تاني. محدش سأل ليه. "
    "طول عمرها كده. حصلت معاكم? في الدرس ده هتتعلموا الـ Kaizen, التحسين المستمر. هتشوفوا "
    "إزاي تغييرات صغيرة مجربة, من اللي بيعملوا الشغل, بتعمل نتايج كبيرة. هنتابع سوريش, قائد "
    "خط تجميع شاشات."
)
OUTRO_SCRIPT = (
    "يبقى, تلات حاجات تفتكروها. الـ Kaizen عادة يومية, مش حدث مرة واحدة. جربوا صغير, قيسوا "
    "بأمانة, واتأكدوا إن مفيش حاجة باظت. وثبتوا كل مكسب, عشان يبقى البداية للي بعده. ودي "
    "مهمتكم الأسبوع ده. اسألوا عامل واحد إيه اللي مصعّب شغله, وجربوا حل صغير. شغل عظيم إنكم "
    "خلصتوا الدرس ده. الجاي هتتعلموا Low Cost Automation."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Kaizen Means",
        "points": [("Change for the better", "التغيير للأحسن"),
                   ("Many small, disciplined changes", "بتغييرات صغيرة كتير"),
                   ("Made by the people closest to the work", "بيعملها الناس")],
        "example": "Suresh's line: two flips of every monitor, every unit, every shift.",
        "example_cue": "على خط سوريش",
        "script": "الـ Kaizen كلمة يابانية معناها التغيير للأحسن. في المصنع معناها تحسين مستمر بتغييرات "
                  "صغيرة كتير. بيعملها الناس اللي قريبين من الشغل, كل يوم. مش مشروع كبير مرة في السنة. على "
                  "خط سوريش, كل شاشة بتتقلب مرتين, في كل وردية. يعني آلاف الشيلات التقيلة في الأسبوع. طب "
                  "إيه اللي يخلي التحسين Kaizen?",
    },
    {
        "key": "p02", "num": 2, "title": "What Makes It Kaizen",
        "points": [("Continuous and people-driven", "مستمر"),
                   ("Starts at the gemba", "بيبدأ من الـ Gemba"),
                   ("Low cost first, backed by data", "بيجرب الأفكار الرخيصة"),
                   ("Ends in a new standard", "وبيخلص")],
        "example": "Each improved standard is the baseline for the next Kaizen.",
        "example_cue": "وبعدين الدورة",
        "script": "فيه حاجات بتميزه. مستمر, والناس هي اللي بتحركه, مش المهندسين بس. بيبدأ من الـ Gemba, "
                  "باللي بتشوفوه فعلًا. بيجرب الأفكار الرخيصة الأول, ويتأكد من النتايج بالأرقام. وبيخلص "
                  "بستاندرد جديد, أحسن طريقة تعرفوها النهارده. وبعدين الدورة تبدأ تاني من الأساس الجديد. "
                  "محتاج تفكير إزاي?",
    },
    {
        "key": "p03", "num": 3, "title": "The Kaizen Mindset",
        "points": [("Every process can improve", "كل عملية ممكن"),
                   ("Problems are for learning, not blame", "المشاكل فرص"),
                   ("Creativity before capital", "الإبداع قبل الفلوس")],
        "example": "“We've always flipped it” is exactly the sentence Kaizen questions.",
        "example_cue": "جملة طول عمرنا",
        "script": "بيبدأ بإيمان. كل عملية ممكن تتحسن, حتى الكويسة. المشاكل فرص نتعلم منها, مش سبب نلوم حد. "
                  "روحوا وشوفوا قبل ما تقرروا. واستخدموا الإبداع قبل الفلوس. علامة شريط غالبًا أحسن من مكنة "
                  "جديدة. جملة طول عمرنا بنعمل كده هي بالظبط اللي الـ Kaizen بيسأل عليها. آخر مرة سمعتوها "
                  "على خطكم إمتى?",
    },
    {
        "key": "p04", "num": 4, "title": "Types of Kaizen",
        "points": [("Daily Kaizen: minutes to days", "الـ Kaizen اليومي"),
                   ("Point Kaizen: one specific loss", "الـ Kaizen الموضعي"),
                   ("Kaizen event: three to five days", "حدث الـ Kaizen"),
                   ("System Kaizen: end-to-end flow", "الـ Kaizen المنظومي")],
        "example": "The double flip: a point Kaizen, owned by Suresh's own team.",
        "example_cue": "القلبة المزدوجة",
        "script": "الـ Kaizen ليه أحجام. الـ Kaizen اليومي صغير ومحلي, زي تقريب عدة. الـ Kaizen الموضعي "
                  "بيستهدف خسارة واحدة, في ساعات أو أيام. حدث الـ Kaizen بيجمع فريق من كذا قسم من تلات لخمس "
                  "أيام. الـ Kaizen المنظومي بيصلح التدفق بين الأقسام, في أسابيع. القلبة المزدوجة كانت "
                  "Kaizen موضعي, فريق سوريش نفسه ماسكها. أنهي حجم يناسب أكبر وجع عندكم?",
    },
    {
        "key": "p05", "num": 5, "title": "Kaizen Runs on PDCA",
        "points": [("Plan: observe, define, find the cause", "الـ Plan يعني"),
                   ("Do: a small, safe trial", "الـ Do يعني"),
                   ("Check: compare with the baseline", "الـ Check يعني"),
                   ("Act: standardize, or learn and repeat", "الـ Act يعني")],
        "example": "SDCA holds the standard. PDCA improves it.",
        "example_cue": "توأمها",
        "script": "كل Kaizen بيمشي على PDCA. الـ Plan يعني تلاحظوا, تحددوا الفجوة, وتلاقوا السبب. الـ Do "
                  "يعني تجربة صغيرة وآمنة. الـ Check يعني تقارنوا النتيجة بالأساس والهدف. الـ Act يعني "
                  "توحدوها, أو تتعلموا وتجربوا تاني. توأمها SDCA, اللي بيثبت الستاندرد. الفرق القوية بتنقل "
                  "بين الاتنين. من غير PDCA, الفكرة مجرد تغيير مش مجرب. تبدأوا منين?",
    },
    {
        "key": "p06", "num": 6, "title": "See It at the Gemba",
        "points": [("Watch the work as it really is", "بصوا على الشغل"),
                   ("Count walking, reaching, flipping", "عدوا المشي"),
                   ("Ask what makes the job hard", "اسألوا العمال")],
        "example": "Flip face down to fit the stand, flip face up to test. Two lifts of a 6 kg monitor.",
        "example_cue": "فريق سوريش شافها",
        "script": "من الـ Gemba طبعًا. بصوا على الشغل زي ما هو فعلًا, مش زي ما الـ SOP بيقول. عدوا المشي "
                  "والمد والدوَران والشيل. اسألوا العمال إيه اللي مصعّب شغلهم. فريق سوريش شافها على طول. كل "
                  "شاشة بتتقلب على وشها عشان تركيب الحامل, وبعدين على ضهرها للاختبار. شيلتين لشاشة ستة "
                  "كيلو, كل مرة. هتكتبوا إيه?",
    },
    {
        "key": "p07", "num": 7, "title": "Define the Problem",
        "points": [("Symptom, then the facts", "ابدأوا بالعَرَض"),
                   ("Measure the loss", "قيسوا الخسارة"),
                   ("A target with a deadline", "حطوا هدف")],
        "example": "Cycle 38 s vs 35 s TAKT. 2 flips per unit. 15 panel scratches per 1,000.",
        "example_cue": "حقايق سوريش",
        "script": "ابدأوا بالعَرَض. الخط ماوصلش هدف الساعة. وبعدين هاتوا الحقايق. قيسوا الخسارة, وافصلوا "
                  "الحقايق عن الآراء. حقايق سوريش كانت واضحة. زمن الدورة تمانية وتلاتين ثانية, والـ TAKT "
                  "خمسة وتلاتين. كل قلبة ممكن تخدش, وخمستاشر شاشة من كل ألف كانت مخدوشة. حطوا هدف بميعاد, "
                  "ومن غير الحل. هتستهدفوا إيه?",
    },
    {
        "key": "p08", "num": 8, "title": "Generate Ideas",
        "points": [("Ask the operators first", "اسألوا العمال"),
                   ("Use ECRS", "استخدموا ECRS"),
                   ("Look at other lines", "بصوا على خطوط")],
        "example": "Leela, an operator: “Why not fit the stand while the monitor's still in its tray?”",
        "example_cue": "ليلى, عاملة",
        "script": "دلوقتي طلعوا أفكار, وكتير. اسألوا العمال الأول. إيه اللي مصعّب الشغل ده? إيه اللي يشيل "
                  "خطوة? استخدموا ECRS, شيل, دمج, ترتيب, وتبسيط. بصوا على خطوط وصناعات تانية كمان. ليلى, "
                  "عاملة في وردية الليل, كان عندها أحسن فكرة. ليه مانركبش الحامل والشاشة لسه على وشها في "
                  "الصينية? ليه محدش سألها قبل كده?",
    },
    {
        "key": "p09", "num": 9, "title": "Choose the Idea",
        "points": [("Safety and quality are gates", "السلامة والجودة"),
                   ("Score impact, ease, cost, speed", "وبعدين قيّموا"),
                   ("It must fix a verified cause", "والفكرة لازم")],
        "example": "Leela's idea: high on impact, ease and cost. It won.",
        "example_cue": "فكرة ليلى",
        "script": "اختاروا بكارت تقييم بسيط. السلامة والجودة شرط. لو فشلت فيهم, الفكرة برة, مهما كانت "
                  "درجتها. وبعدين قيّموا الأثر والسهولة والتكلفة والسرعة, بأوزان متفق عليها. والفكرة لازم "
                  "تعالج سبب اتأكدتوا منه. وتكون بسيطة يمشي عليها الكل. فكرة ليلى خدت درجات عالية في الأثر "
                  "والسهولة والتكلفة. كسبت بسهولة. تجربوها إزاي?",
    },
    {
        "key": "p10", "num": 10, "title": "Trial It Small",
        "points": [("A hypothesis and a scope", "اكتبوا فرضية"),
                   ("Same measures as the baseline", "قيسوها بنفس طريقة"),
                   ("Watch the people, not just the numbers", "بصوا على العمال")],
        "example": "One station, one shift: re-sequenced steps and a foam pad in the tray. Cost: almost "
                   "nothing.",
        "example_cue": "تجربة سوريش",
        "script": "صغير وآمن الأول. اكتبوا فرضية. لو ركبنا الحامل في الصينية, القلبتين يختفوا. حددوا "
                  "النطاق, محطة ووردية. قيسوها بنفس طريقة قياس الأساس. بصوا على العمال, مش الأرقام بس. "
                  "تجربة سوريش كانت على محطة واحدة, وردية واحدة. بترتيب شغل جديد وفرشة إسفنج في الصينية. "
                  "تكلفتها تقريبًا صفر. حصل إيه?",
    },
    {
        "key": "p11", "num": 11, "title": "Check the Results",
        "points": [("Cycle time: 38 s down to 33 s", "زمن الدورة نزل"),
                   ("Flips per unit: 2 down to 0", "القلبتين اختفوا"),
                   ("Scratches: 15 down to 3 per 1,000", "الخدوش نزلت"),
                   ("Nothing else got worse", "مفيش حاجة تانية باظت")],
        "example": "Balanced rule: the target improves, and safety, quality and delivery don't suffer.",
        "example_cue": "ده قانون التوازن",
        "script": "زمن الدورة نزل لتلاتة وتلاتين ثانية, جوه الـ TAKT. القلبتين اختفوا. الخدوش نزلت من "
                  "خمستاشر لتلاتة في الألف. والفريق اتأكد إن مفيش حاجة تانية باظت. الاختبار والسلامة "
                  "والمحطة اللي بعدها كلهم تمام. العمال قالوا ضهرهم حس بالفرق قبل الغدا. ده قانون التوازن. "
                  "تحسين رقم وبوظان رقم تاني مش Kaizen. بس إزاي تعرفوا إنه هيدوم?",
    },
    {
        "key": "p12", "num": 12, "title": "Measure Honestly",
        "points": [("Same definitions, before and after", "نفس التعريفات"),
                   ("Count good output, not gross", "عدوا الإنتاج السليم"),
                   ("Check again at 30, 60, 90 days", "راجعوا تاني")],
        "example": "Day 30: still 33 s. Day 90: still 33 s, and 3 scratches per 1,000.",
        "example_cue": "سوريش راجع",
        "script": "قيسوا بأمانة. نفس التعريفات قبل وبعد. عدوا الإنتاج السليم, مش الإجمالي. وروا التغيير "
                  "الفعلي, مش نسبة بس. واتأكدوا إن حاجة تانية, زي موديلات أسهل, ماعملتوش. وبعدين راجعوا "
                  "تاني بعد تلاتين وستين وتسعين يوم. سوريش راجع يوم تلاتين, وتاني يوم تسعين. لسه تلاتة "
                  "وتلاتين ثانية. إيه اللي بيثبته?",
    },
    {
        "key": "p13", "num": 13, "title": "Standardize the Gain",
        "points": [("Update the SOP and standard work", "حدّثوا الـ SOP"),
                   ("Train everyone, remove the old way", "دربوا كل عامل"),
                   ("Name an owner and audit it", "حددوا مسؤول")],
        "example": "The old flip instructions were removed from every station the same week.",
        "example_cue": "سوريش شال",
        "script": "الـ Kaizen مايخلصش غير لما يبقى ستاندرد. حدّثوا الـ SOP وطريقة الشغل القياسية. دربوا كل "
                  "عامل, واتأكدوا إنه فاهم. شيلوا الطريقة القديمة, عشان محدش يرجعلها. حددوا مسؤول, وراجعوه. "
                  "سوريش شال تعليمات القلب القديمة من كل محطة, في نفس الأسبوع. الطريقة الجديدة بقت الأساس. "
                  "ومن الأساس ده يبدأ الـ Kaizen الجاي. إزاي الأفكار تفضل جاية?",
    },
    {
        "key": "p14", "num": 14, "title": "Make It a Habit",
        "points": [("A visible idea board", "لوحة أفكار ظاهرة"),
                   ("Quick replies to every idea", "ردوا على كل فكرة"),
                   ("Recognize the people", "قدّروا الناس")],
        "example": "Suresh's team: 40 ideas in 3 months, 27 tested, 19 standardized.",
        "example_cue": "في تلات شهور",
        "script": "خلوا الـ Kaizen عادة يومية. لوحة أفكار ظاهرة بتورّي الناس إن أفكارهم مهمة. ردوا على كل "
                  "فكرة في أسبوع, حتى لو الرد لأ. قدّروا الناس, مش التوفير بس. وراجعوا الأفكار كل أسبوع. في "
                  "تلات شهور, فريق سوريش سجل أربعين فكرة. جربوا سبعة وعشرين, وثبتوا تسعتاشر. إيه اللي هيحصل "
                  "على خطكم?",
    },
    {
        "key": "p15", "num": 15, "title": "Start Tomorrow",
        "points": [("Pick one recurring pain", "اختاروا وجع متكرر"),
                   ("Watch ten cycles, talk to the team", "بصوا على عشر دورات"),
                   ("Test the smallest safe fix", "جربوا أصغر حل")],
        "example": "Kaizen = small improvements × disciplined repetition × ownership.",
        "example_cue": "تحسينات صغيرة",
        "script": "كده تبدأوا بكرة. اختاروا وجع متكرر على خطكم. بصوا على عشر دورات, وقيسوا الخسارة. كلموا "
                  "اللي بيعملوا الشغل, وحطوا هدف واحد يتقاس. وبعدين جربوا أصغر حل آمن. لو نجح, ثبتوه. "
                  "تحسينات صغيرة, بتتكرر بانضباط, من ناس ماسكينها. كده الخطوط العادية بتبقى عظيمة. هتسألوا "
                  "مين الأول?",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Change for the better", "icon": "chartUp", "with": 0},
        {"label": "Small steps", "icon": "sequence", "with": 1},
        {"label": "By the team", "icon": "person", "tone": "good", "with": 2}],
        "then": {"type": "stat", "value": 2, "icon": "weight", "label": "flips of every monitor",
                 "unit": "every unit, every shift", "with": "example"}},
    "p02": {"type": "icons", "items": [
        {"label": "Continuous", "icon": "sequence", "with": 0},
        {"label": "Gemba-based", "icon": "walk", "with": 1},
        {"label": "Low cost, data", "icon": "scale", "with": 2},
        {"label": "New standard", "icon": "clipboard", "tone": "good", "with": 3}]},
    "p03": {"type": "versus", "items": [
        {"label": "“We've always done it”", "sub": "Accept the loss", "icon": "cross", "tone": "bad", "with": "example"},
        {"label": "“Every process can improve”", "sub": "Kaizen", "icon": "check", "tone": "good", "with": 0}]},
    "p04": {"type": "ladder", "top": "BIGGEST", "bottom": "SMALLEST", "items": [
        {"label": "System Kaizen", "sub": "Weeks", "icon": "stack", "with": 3},
        {"label": "Kaizen event", "sub": "3–5 days", "icon": "calendar", "with": 2},
        {"label": "Point Kaizen", "sub": "Hours to days", "icon": "pin", "with": 1},
        {"label": "Daily Kaizen", "sub": "Minutes", "icon": "hand", "with": 0}]},
    "p05": {"type": "flow", "items": [
        {"label": "Plan", "icon": "clipboard", "with": 0},
        {"label": "Do", "icon": "wrench", "with": 1},
        {"label": "Check", "icon": "search", "with": 2},
        {"label": "Act", "icon": "check", "tone": "good", "with": 3}]},
    "p06": {"type": "flow", "items": [
        {"label": "Face down: fit stand", "icon": "weight", "tone": "bad", "with": "example"},
        {"label": "Face up: test", "icon": "weight", "tone": "bad", "with": "example"},
        {"label": "Two 6 kg lifts", "icon": "warning", "tone": "bad", "with": "example"}]},
    "p07": {"type": "bars", "label": "TAKT", "value": 35, "suffix": " s", "with": "example", "items": [
        {"label": "Cycle time", "value": 38, "tone": "bad", "with": "example"}]},
    "p08": {"type": "icons", "items": [
        {"label": "Ask operators", "icon": "person", "with": 0},
        {"label": "ECRS", "icon": "key", "with": 1},
        {"label": "Other lines", "icon": "search", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Flip twice", "sub": "Today", "icon": "weight", "tone": "bad", "with": "example"},
            {"label": "Fit stand in the tray", "sub": "Leela's idea", "icon": "check", "tone": "good", "with": "example"}]}},
    "p09": {"type": "icons", "with": "example", "items": [
        {"label": "Robot arm", "sub": "Score 2.4", "icon": "gear", "with": "example"},
        {"label": "Lifting aid", "sub": "Score 3.6", "icon": "weight", "with": "example"},
        {"label": "Leela's idea", "sub": "Score 4.7 of 5", "icon": "check", "tone": "good", "with": "example"}]},
    "p10": {"type": "doc", "items": [
        {"label": "Hypothesis: both flips disappear", "icon": "key", "with": 0},
        {"label": "Scope: one station, one shift", "icon": "pin", "with": 0},
        {"label": "Same measures as baseline", "icon": "scale", "with": 1},
        {"label": "Foam pad + new sequence", "icon": "shape", "with": "example"}]},
    "p11": {"type": "compare", "before": {"label": "Before", "value": 15}, "after": {"label": "Trial", "value": 3},
            "unit": "panel scratches per 1,000 monitors", "note": "Cycle 38 s → 33 s · flips 2 → 0", "with": 2},
    "p12": {"type": "timeline", "items": [
        {"label": "Baseline", "sub": "Before", "icon": "clipboard", "with": 0},
        {"label": "Still 33 s", "sub": "Day 30", "icon": "check", "with": "example"},
        {"label": "Still 33 s", "sub": "Day 90", "icon": "check", "tone": "good", "with": "example"}]},
    "p13": {"type": "flow", "items": [
        {"label": "Update SOP", "icon": "clipboard", "with": 0},
        {"label": "Train, remove old way", "icon": "person", "with": 1},
        {"label": "Owner and audit", "icon": "search", "tone": "good", "with": 2}]},
    "p14": {"type": "bars", "label": "", "note": "Suresh's team, first three months", "with": "example", "items": [
        {"label": "Ideas", "value": 40, "with": "example"},
        {"label": "Tested", "value": 27, "with": "example"},
        {"label": "Standardized", "value": 19, "tone": "good", "with": "example"}]},
    "p15": {"type": "steps", "items": [
        {"label": "One recurring pain", "with": 0},
        {"label": "Ten cycles, talk to the team", "with": 1},
        {"label": "Smallest safe fix", "with": 2},
        {"label": "Standardize", "with": "example"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "Which is the best Kaizen problem statement?",
        "options": ["“We need a robot arm on the monitor line”",
                    "“Cycle time is 38 s vs a 35 s TAKT, with 2 flips per unit; reach 35 s in 4 weeks”",
                    "“Operators are too slow”"],
        "correct": 1,
        "explanation": "A good statement has the measured gap, the observed loss and a target with a deadline, "
                       "without naming a solution or blaming people.",
        "q_script": "سؤال سريع. أنهي واحدة أحسن صياغة لمشكلة Kaizen? خدوا كام ثانية.",
        "a_script": "التانية. فيها الفجوة المقاسة, والخسارة الملحوظة, وهدف بميعاد. الباقيين حل ولوم.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "A trial cuts cycle time by 4 seconds, but operators report shoulder strain. What now?",
        "options": ["Standardize it: the target improved",
                    "Treat it as not yet successful: adapt the method and re-test",
                    "Rotate operators every hour and keep it"],
        "correct": 1,
        "explanation": "The balanced rule: a Kaizen succeeds only if safety, quality and people don't suffer. "
                       "Strain means the method needs changing before it becomes the standard.",
        "q_script": "كمان سؤال, وده موقف. تجربة قللت زمن الدورة أربع ثواني. بس العمال اشتكوا من وجع في الكتف. "
                    "الفريق يعمل إيه? فكروا شوية.",
        "a_script": "لسه مش نجاح. عدّلوا الطريقة وجربوا تاني. الـ Kaizen مايتحسبش غير لما السلامة والناس "
                    "مايدفعوش تمن المكسب.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
