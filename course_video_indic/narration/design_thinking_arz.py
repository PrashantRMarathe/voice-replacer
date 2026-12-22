"""design_thinking in Egyptian Arabic, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Egyptian Arabic neural female voice (ar-EG-SalmaNeural).

  bash tools/build_hindi.sh design_thinking_arz --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "dt_arz"
NAME = "design_thinking_arz"
LANG = "arz"
VOICE = "ar-EG-SalmaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Egyptian Arabic script for the voice. Longest first.
SPOKEN = {
    "Elimination of Waste": "إليمينيشن أوف ويست",
    "Design Thinking": "ديزاين ثينكنج",
    "Poka Yoke": "بوكا يوكي",
    "SCAMPER": "سكامبر",
    "Kaizen": "كايزن",
    "Gemba": "غيمبا",
    "TAKT": "تاكت",
    "A3": "إيه ثلاثة",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "خط التغليف كان دايمًا مش بيوصل للهدف. وليبلات غلط كانت بتعدي. أول فكرة كانت طابعة أسرع, "
    "بفلوس كتير. ومحدش سأل عمال التغليف. حصلت معاكم قبل كده? في الدرس ده هتتعلموا الـ Design "
    "Thinking. هتشوفوا إزاي تفهموا الناس اللي بتعمل الشغل, وتحلوا المشكلة الصح, وتجربوا "
    "الأفكار برخص. هنتابع بوجا, مهندسة تحسين في مصنع أجهزة طبية."
)
OUTRO_SCRIPT = (
    "يبقى, تلات حاجات تفتكروها. ابدأوا بالناس اللي بتعمل الشغل, واتفرجوا قبل ما تقرروا. حددوا "
    "الاحتياج من غير ما تخبوا جواه حل. وجربوا على صغير, وقيسوا النتايج وهل الناس فعلًا "
    "بتستخدمه. مهمتكم الأسبوع ده. اتفرجوا على عشر دورات لشغلانة متعبة, وكلموا تلات أشخاص "
    "بيعملوها. شغل عظيم إنكم خلصتوا الدرس ده. الجاي, هتتعلموا الـ Elimination of Waste."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Design Thinking Is",
        "points": [("Start with the people in the process", "بتبدأ بالناس"),
                   ("Empathize, define, ideate", "بتتعاطفوا"),
                   ("Prototype and test, then repeat", "بعدين بتعملوا نموذج")],
        "example": "Pooja's packing station: infusion pumps, labels, and packers nobody had asked.",
        "example_cue": "تحدي بوجا",
        "script": "الـ Design Thinking طريقة لحل المشاكل بتبدأ بالناس اللي في العملية. اللي بيعملوا الشغل, "
                  "أو بيساندوه, أو بيستلموه. بتتعاطفوا, وإنتوا بتتفرجوا على الشغل الحقيقي. بتحددوا الاحتياج "
                  "الحقيقي, وتطلعوا أفكار كتير. بعدين بتعملوا نموذج صغير, تجربوه, وتتعلموا. وتكرروا. تحدي "
                  "بوجا كان محطة تغليف مضخات المحاليل. طب ده يركب إزاي مع اللين?",
    },
    {
        "key": "p02", "num": 2, "title": "Design Thinking and Lean",
        "points": [("It doesn't replace Lean tools", "هو مش بديل للـ A3"),
                   ("It finds the right problem first", "بيساعدكم تلاقوا"),
                   ("People adopt what they help design", "الناس بتتبنى")],
        "example": "Last year's new packing method lasted two weeks. The packers went back to the old way.",
        "example_cue": "السنة اللي فاتت",
        "script": "هو مش بديل للـ A3 أو Kaizen أو Poka Yoke. بيساعدكم تلاقوا المشكلة الصح قبل ما تختاروا "
                  "واحدة منهم. اللين بيشيل الهدر. والـ Design Thinking بيتأكد إن التغيير مناسب للناس والشغل "
                  "الحقيقي. وكمان, الناس بتتبنى اللي شاركت في تصميمه. السنة اللي فاتت, طريقة تغليف جديدة "
                  "عاشت أسبوعين. وبعدين العمال رجعوا بهدوء للطريقة القديمة. تفتكروا ليه?",
    },
    {
        "key": "p03", "num": 3, "title": "Working Principles",
        "points": [("Observe without assuming", "اتفرجوا من غير ما تفترضوا"),
                   ("Separate facts from opinions", "افصلوا الحقايق"),
                   ("Prototype small before big changes", "جربوا الأفكار على صغير"),
                   ("Measure results and acceptance", "قيسوا الاتنين")],
        "example": "Pooja's rule: “Show me” before “tell me”.",
        "example_cue": "قاعدة بوجا",
        "script": "فيه مبادئ بسيطة بتخليكم أمناء. اتفرجوا من غير ما تفترضوا إنكم عارفين الإجابة. افصلوا "
                  "الحقايق عن الآراء, وعن الحلول المقترحة. اعتبروا المشغلين وفرق الدعم هم المستخدمين. جربوا "
                  "الأفكار على صغير, قبل ما تغيروا العملية كلها. قيسوا الاتنين, النتايج وهل الناس قبلت "
                  "التغيير فعلًا. قاعدة بوجا كانت بسيطة. وريني قبل ما تقولّي. إيه أكتر واحدة بتنسوها?",
    },
    {
        "key": "p04", "num": 4, "title": "What It Prevents",
        "points": [("Automating a broken process", "تعملوا أتمتة لعملية بايظة"),
                   ("Fixing only the visible symptom", "تصلحوا العَرَض الظاهر بس"),
                   ("Solutions people can't follow", "تفرضوا حل"),
                   ("Big spending before testing", "تصرفوا كتير")],
        "example": "The faster printer: a big spend, on a problem nobody had checked.",
        "example_cue": "الطابعة الأسرع",
        "script": "ليه نتعب نفسنا? علشان بيمنع غلطات غالية. إنكم تعملوا أتمتة لعملية بايظة مش فاهمينها. "
                  "إنكم تصلحوا العَرَض الظاهر بس. إنكم تفرضوا حل الناس مش قادرة تمشي عليه في وردية زحمة. "
                  "وإنكم تصرفوا كتير قبل ما تختبروا ولا افتراض. الطابعة الأسرع كانت مثال كامل. صرف كبير على "
                  "مشكلة محدش اتأكد منها. طب إيه الخطوات اللي هتمشوا عليها?",
    },
    {
        "key": "p05", "num": 5, "title": "Five Stages, One Loop",
        "points": [("Empathize · Define · Ideate", "التعاطف بيسأل"),
                   ("Prototype · Test", "النموذج بيسأل"),
                   ("Desirable, feasible, viable", "الإجابة الكويسة"),
                   ("Move on with evidence, not meetings", "انقلوا للمرحلة اللي بعدها")],
        "example": "Pooja's gate: no ideas until she had real observations and a baseline.",
        "example_cue": "بوجا حطت بوابة",
        "script": "خمس مراحل, وممكن ترجعوا لورا. التعاطف بيسأل الناس بيعيشوا إيه. التحديد: أنهي مشكلة أهم. "
                  "الأفكار: إيه ممكن يحلها. النموذج بيسأل هيشتغل إزاي. الاختبار: هل بيعمل قيمة. الإجابة "
                  "الكويسة مرغوبة, وممكنة, ومجدية. انقلوا للمرحلة اللي بعدها بدليل, مش بنهاية اجتماع. بوجا "
                  "حطت بوابة. مفيش أفكار من غير ملاحظات. جاهزين?",
    },
    {
        "key": "p06", "num": 6, "title": "Empathize at the Gemba",
        "points": [("Observe across shifts", "اتفرجوا على كذا دورة"),
                   ("Interview after you observe", "بعدين اسألوا أسئلة مفتوحة"),
                   ("Shadow one role end to end", "امشوا ورا شخص واحد"),
                   ("Empathy map: say, think, do, feel", "خريطة التعاطف")],
        "example": "Pooja watched ten cycles on each shift, then spoke with five packers.",
        "example_cue": "بوجا اتفرجت",
        "script": "التعاطف بيبدأ في الـ Gemba. اتفرجوا على كذا دورة, في ورديات عادية وزحمة. بعدين اسألوا "
                  "أسئلة مفتوحة, بعد ما تشوفوا الشغل. امشوا ورا شخص واحد في الشغلانة كلها, علشان تشوفوا "
                  "التسليمات. خريطة التعاطف بترتب ده. بيقولوا, ويفكروا, ويعملوا, ويحسوا بإيه? بوجا اتفرجت "
                  "على عشر دورات في كل وردية, وكلمت خمس عمال. شافت إيه?",
    },
    {
        "key": "p07", "num": 7, "title": "What Pooja Saw",
        "points": [("Walking to fetch labels", "العمال كانوا بيمشوا"),
                   ("Two look-alike labels side by side", "ليبلين شبه بعض"),
                   ("Waiting for the printer", "والطابعة ساعات")],
        "example": "“I'm not slow. I'm searching.” A packer, on the night shift.",
        "example_cue": "عامل واحد قالها",
        "script": "مش عمال بطيئين. العمال كانوا بيمشوا لرف مشترك علشان يجيبوا كل ليبل. ليبلين شبه بعض "
                  "تقريبًا كانوا جنب بعض. والطابعة ساعات كانت بتقف, فيستنوا. عامل واحد قالها بالظبط. أنا مش "
                  "بطيء. أنا بدوّر. واخدين بالكم إيه الناقص? محدش لام حد. دي حقايق عن الشغل, مش عن الناس. "
                  "هتحولوها إزاي لمشكلة تستاهل الحل?",
    },
    {
        "key": "p08", "num": 8, "title": "Define the Need",
        "points": [("User · need · insight", "مستخدم, واحتياج"),
                   ("No solution inside the statement", "ومش بتسمي الحل"),
                   ("A baseline you can measure", "ضيفوا خط أساس")],
        "example": "Packers need the right label at hand, because look-alike labels and walking cause "
                   "errors. Now: 52 s vs 45 s TAKT, 12 errors per 1,000.",
        "example_cue": "بوجا كتبت",
        "script": "دلوقتي حددوا الاحتياج. الجملة الكويسة بتسمي مستخدم, واحتياج, وفهم عميق. ومش بتسمي الحل. "
                  "بوجا كتبت جملة واحدة. العمال محتاجين الليبل الصح في إيدهم, لأن الليبلات المتشابهة والمشي "
                  "بيعملوا أخطاء. ضيفوا خط أساس. المحطة كانت بتاخد اتنين وخمسين ثانية, والـ TAKT خمسة "
                  "وأربعين. وتناشر مضخة من كل ألف فيها غلطة ليبل. شايفين الطابعة في أي حتة في الجملة دي?",
    },
    {
        "key": "p09", "num": 9, "title": "Ideate: Go Wide First",
        "points": [("Brainwrite before you discuss", "الكتابة الذهنية"),
                   ("Ask “How might we…?”", "إزاي ممكن إحنا"),
                   ("SCAMPER and the waste lens", "جربوا SCAMPER")],
        "example": "Pooja's team: 23 ideas in 30 minutes, from packers, quality and stores.",
        "example_cue": "فريق بوجا",
        "script": "دلوقتي وسعوا قبل ما تختاروا. الكتابة الذهنية يعني كل واحد يكتب أفكاره لوحده قبل ما "
                  "المجموعة تتكلم. كده الصوت العالي مايكسبش. اسألوا إزاي ممكن إحنا, علشان تحولوا القيود "
                  "لفرص. جربوا SCAMPER, أو بصوا على الهدر التمانية. فريق بوجا كتب تلاتة وعشرين فكرة في "
                  "تلاتين دقيقة. العمال والجودة والمخازن كلهم شاركوا. طب تختاروا واحدة إزاي?",
    },
    {
        "key": "p10", "num": 10, "title": "Select With a Scorecard",
        "points": [("Weight each criterion", "ادوا وزن لكل معيار"),
                   ("Rate each concept, add the scores", "قيّموا كل فكرة"),
                   ("Safety and quality are gates", "السلامة والجودة")],
        "example": "Label slots + scan check: 4.15. New printer at the station: 4.10.",
        "example_cue": "أول اتنين",
        "script": "استخدموا بطاقة تقييم. ادوا وزن لكل معيار, زي الجودة, وقبول المستخدم, والأثر, والإمكانية, "
                  "والتكلفة. قيّموا كل فكرة من واحد لخمسة, واضربوا واجمعوا. بس السلامة والجودة بوابات, مش "
                  "درجات. فشلت في واحدة? تطلع. أول اتنين كانوا قريبين. خانات ليبل لكل موديل بفحص سكانر, "
                  "وطابعة جديدة. الخانات كسبت بالعافية. هتجربوا إيه الأول?",
    },
    {
        "key": "p11", "num": 11, "title": "Prototype Small and Cheap",
        "points": [("Paper, cardboard or tape first", "ابدأوا بورق"),
                   ("One station before the line", "جربوا محطة واحدة"),
                   ("Hours, not months", "بيتقاس بالساعات")],
        "example": "Cardboard label slots, one per model, taped beside the packer.",
        "example_cue": "أول نموذج لبوجا",
        "script": "خلوا الفكرة حقيقية, بأرخص طريقة. ابدأوا بورق, أو كرتون, أو شريط على الأرض. جربوا محطة "
                  "واحدة قبل الخط كله. النموذج الكويس بيتقاس بالساعات, مش بالشهور. أول نموذج لبوجا كان "
                  "كرتون. خانة ليبل لكل موديل, متلزقة جنب العامل, والسكانر في إيده. تكلفته تقريبًا ولا "
                  "حاجة. بس هتعرف إزاي إنه اشتغل?",
    },
    {
        "key": "p12", "num": 12, "title": "Plan the Test",
        "points": [("A clear hypothesis", "اكتبوا فرضية"),
                   ("Scope, metrics and comparison", "حددوا النطاق"),
                   ("A decision rule agreed up front", "اتفقوا على قاعدة القرار")],
        "example": "Hypothesis: label slots + scan check bring cycle time inside TAKT and cut label errors "
                   "by at least 75%.",
        "example_cue": "فرضية بوجا",
        "script": "خططوا للاختبار قبل ما تبدأوه. اكتبوا فرضية. لو غيرنا ده, نتوقع كده. حددوا النطاق, "
                  "والمقاييس, وهتقارنوا بإيه. اتفقوا على قاعدة القرار من الأول. نعتمد, نعدل, أو نوقف. فرضية "
                  "بوجا كانت واضحة. الخانات وفحص السكانر هينزلوا زمن الدورة جوه الـ TAKT. وأخطاء الليبل "
                  "هتقل تلات أرباع على الأقل. تفتكروا حصل إيه?",
    },
    {
        "key": "p13", "num": 13, "title": "The Results",
        "points": [("Cycle time: 52 s down to 44 s", "زمن الدورة نزل"),
                   ("Good pumps per shift: 500 up to 610", "المضخات السليمة في الوردية"),
                   ("Label errors: 12 down to 2 per 1,000", "أخطاء الليبل نزلت"),
                   ("Walking: 4 m down to 1.2 m", "المشي قل")],
        "example": "18 of 20 packers used the new method: 90% adoption.",
        "example_cue": "وتمنتاشر من عشرين",
        "script": "التجربة نجحت, في الغالب. زمن الدورة نزل من اتنين وخمسين لأربعة وأربعين ثانية. يعني "
                  "دلوقتي جوه الـ TAKT. المضخات السليمة في الوردية زادت من خمسمية لستمية وعشرة. أخطاء "
                  "الليبل نزلت من تناشر لاتنين في الألف. المشي قل أكتر من النص. وتمنتاشر من عشرين عامل "
                  "استخدموا الطريقة الجديدة. يعني تسعين في المية. طب بوجا تعممها بكرة?",
    },
    {
        "key": "p14", "num": 14, "title": "Adapt Before You Roll Out",
        "points": [("Not 100% adoption? Find out why", "اتنين من العمال"),
                   ("Simplify the hard step, test again", "سهلت الخطوة دي"),
                   ("Check other factors didn't cause it", "واتأكدوا إن")],
        "example": "The two packers were left-handed. The slots were on the right. Mirror the layout.",
        "example_cue": "طلع إنهم",
        "script": "لسه. اتنين من العمال مامشيوش على الطريقة. فسألتهم ليه. طلع إنهم بيشتغلوا بالشمال, "
                  "والخانات كانت على اليمين. سهلت الخطوة دي بترتيب معكوس, وجربت تاني. واتأكدوا إن عوامل "
                  "تانية ماعملتش التحسن, زي موديلات أسهل أو ناس زيادة. ساعتها بس توحدوا الطريقة. هتقيسوا "
                  "النجاح إزاي?",
    },
    {
        "key": "p15", "num": 15, "title": "Measure, Standardize, Start",
        "points": [("Outcome, process, adoption, balance", "قيسوا النتيجة"),
                   ("Standardize, train, review at 30/60/90", "بعدين وحدوا الطريقة"),
                   ("Start tomorrow: 10 cycles, 3 people", "ابدأوا بكرة")],
        "example": "Pooja's 90-day review: errors held at 2 per 1,000, adoption at 100%.",
        "example_cue": "بعد تسعين يوم",
        "script": "قيسوا النتيجة, والعملية, والتبني, والتوازن. فيه حاجة تانية بقت أوحش, زي السلامة أو "
                  "التكلفة? بعدين وحدوا الطريقة, ودربوا كل وردية, وراجعوا بعد تلاتين وستين وتسعين يوم. بعد "
                  "تسعين يوم, أخطاء بوجا فضلت اتنين في الألف, وكل العمال استخدموا الطريقة. ابدأوا بكرة. "
                  "اتفرجوا على عشر دورات لشغلانة متعبة, كلموا تلات أشخاص, واكتبوا احتياج واحد.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "steps", "items": [
        {"label": "Empathize", "with": 1}, {"label": "Define", "with": 1},
        {"label": "Ideate", "with": 1}, {"label": "Prototype", "with": 2},
        {"label": "Test", "with": 2}]},
    "p02": {"type": "icons", "items": [
        {"label": "Lean tools stay", "icon": "wrench", "with": 0},
        {"label": "Right problem first", "icon": "search", "with": 1},
        {"label": "Owned by the users", "icon": "hand", "tone": "good", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Imposed method", "sub": "Gone in two weeks", "icon": "cross", "tone": "bad", "with": "example"},
            {"label": "Co-designed method", "sub": "People keep it", "icon": "check", "tone": "good", "with": "example"}]}},
    "p03": {"type": "icons", "items": [
        {"label": "Observe", "icon": "search", "with": 0},
        {"label": "Facts first", "icon": "clipboard", "with": 1},
        {"label": "Small trials", "icon": "shape", "with": 2},
        {"label": "Acceptance", "icon": "person", "tone": "good", "with": 3}]},
    "p04": {"type": "icons", "items": [
        {"label": "Automating a mess", "icon": "gear", "tone": "bad", "with": 0},
        {"label": "Symptom only", "icon": "warning", "tone": "bad", "with": 1},
        {"label": "Can't be followed", "icon": "cross", "tone": "bad", "with": 2},
        {"label": "Big spend, no test", "icon": "trash", "tone": "bad", "with": 3}]},
    "p05": {"type": "steps", "items": [
        {"label": "Empathize", "with": 0}, {"label": "Define", "with": 0},
        {"label": "Ideate", "with": 0}, {"label": "Prototype", "with": 1},
        {"label": "Test", "with": 1}],
        "then": {"type": "icons", "with": 2, "items": [
            {"label": "Desirable", "sub": "Users need it", "icon": "person", "with": 2},
            {"label": "Feasible", "sub": "We can do it", "icon": "wrench", "with": 2},
            {"label": "Viable", "sub": "Worth the cost", "icon": "scale", "tone": "good", "with": 2}]}},
    "p06": {"type": "icons", "items": [
        {"label": "Observe", "icon": "search", "with": 0},
        {"label": "Interview", "icon": "person", "with": 1},
        {"label": "Shadow", "icon": "walk", "with": 2},
        {"label": "Say · think · do · feel", "icon": "clipboard", "with": 3}]},
    "p07": {"type": "flow", "items": [
        {"label": "Walk to the rack", "icon": "walk", "tone": "bad", "with": 0},
        {"label": "Look-alike labels", "icon": "label", "tone": "bad", "with": 1},
        {"label": "Wait for the printer", "icon": "clock", "tone": "bad", "with": 2}]},
    "p08": {"type": "doc", "items": [
        {"label": "User: the packers", "icon": "person", "with": 0},
        {"label": "Need: the right label at hand", "icon": "label", "with": "example"},
        {"label": "Insight: look-alikes and walking", "icon": "search", "with": "example"},
        {"label": "Baseline: 52 s vs 45 s, 12 per 1,000", "icon": "chartUp", "with": 2}]},
    "p09": {"type": "icons", "items": [
        {"label": "Brainwriting", "icon": "clipboard", "with": 0},
        {"label": "How might we…?", "icon": "key", "with": 1},
        {"label": "SCAMPER, 8 wastes", "icon": "search", "with": 2}],
        "then": {"type": "stat", "value": 23, "icon": "key", "label": "ideas in 30 minutes",
                 "unit": "packers, quality and stores", "with": "example"}},
    "p10": {"type": "versus", "items": [
        {"label": "New printer", "sub": "Score 4.10 of 5", "icon": "cross", "tone": "bad", "with": "example"},
        {"label": "Label slots + scan check", "sub": "Score 4.15 of 5", "icon": "check", "tone": "good", "with": "example"}]},
    "p11": {"type": "ladder", "top": "CHEAPEST", "bottom": "BIGGEST", "items": [
        {"label": "Paper, cardboard, tape", "icon": "shape", "with": 0},
        {"label": "One-station pilot", "icon": "pin", "with": 1},
        {"label": "Line trial", "icon": "sequence", "with": 1}],
        "then": {"type": "stat", "value": 1, "suffix": " slot per model", "icon": "label", "label": "cardboard, taped by the packer",
                 "unit": "scanner within reach", "with": "example"}},
    "p12": {"type": "flow", "items": [
        {"label": "Hypothesis", "icon": "key", "with": 0},
        {"label": "Scope and metrics", "icon": "clipboard", "with": 1},
        {"label": "Adopt · adapt · stop", "icon": "scale", "tone": "good", "with": 2}]},
    "p13": {"type": "compare", "before": {"label": "Before", "value": 12}, "after": {"label": "Trial", "value": 2},
            "unit": "label errors per 1,000 pumps", "note": "Cycle 52 s → 44 s · 500 → 610 good pumps", "with": 2,
            "then": {"type": "stat", "value": 90, "suffix": "%", "icon": "person", "label": "adoption",
                     "unit": "18 of 20 packers", "with": "example"}},
    "p14": {"type": "flow", "items": [
        {"label": "Ask why", "icon": "person", "with": 0},
        {"label": "Mirror the layout", "icon": "shape", "with": 1},
        {"label": "Check the model mix", "icon": "search", "with": 2},
        {"label": "Then standardize", "icon": "check", "tone": "good", "with": 2}]},
    "p15": {"type": "timeline", "items": [
        {"label": "Standardize, train", "sub": "Day 0", "icon": "clipboard", "with": 1},
        {"label": "Review", "sub": "30 · 60", "icon": "search", "with": 1},
        {"label": "Errors held at 2", "sub": "90 days", "icon": "check", "tone": "good", "with": "example"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "Which is the best Design Thinking challenge statement?",
        "options": ["We need a faster label printer at packing",
                    "Packers need the right label at hand, because look-alike labels and walking cause errors",
                    "Packers must be more careful with labels"],
        "correct": 1,
        "explanation": "It names the user, the need and the insight, without choosing a solution or blaming "
                       "anyone. The others are a solution and a blame.",
        "q_script": "سؤال سريع. أنهي واحدة فيهم أحسن جملة تحدي? خدوا كام ثانية.",
        "a_script": "التانية. بتسمي المستخدم, والاحتياج, والفهم العميق. الأولى حل جاهز أصلًا, والأخيرة مجرد "
                    "لوم.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "A pilot cuts cycle time, but only 6 of 10 operators use the new method. What next?",
        "options": ["Roll it out: the numbers improved",
                    "Ask the other four why, simplify, and test again",
                    "Make it mandatory and audit daily"],
        "correct": 1,
        "explanation": "Low adoption is evidence too. Find out what makes the method hard for those users, "
                       "improve it, and re-test before you standardize.",
        "q_script": "سؤال كمان, وده موقف. تجربة بتقلل زمن الدورة. بس ستة من عشرة مشغلين بيستخدموا الطريقة "
                    "الجديدة. الفريق يعمل إيه? فكروا.",
        "a_script": "اسألوا الأربعة التانيين ليه, سهلوا الجزء الصعب, وجربوا تاني. التبني الضعيف دليل برضه, "
                    "فعاملوه زي أي نتيجة.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
