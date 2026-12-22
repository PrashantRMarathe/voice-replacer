"""low_cost_automation in Egyptian Arabic, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Egyptian Arabic neural female voice (ar-EG-SalmaNeural).

  bash tools/build_hindi.sh low_cost_automation_arz --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "lc_arz"
NAME = "low_cost_automation_arz"
LANG = "arz"
VOICE = "ar-EG-SalmaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Egyptian Arabic script for the voice. Longest first.
SPOKEN = {
    "Low Cost Automation": "لو كوست أوتوميشن",
    "Gemba": "غيمبا",
    "Muda": "مودا",
    "Mura": "مورا",
    "Muri": "موري",
    "ECRS": "إي سي آر إس",
    "LCA": "إل سي إيه",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "كل شبكة سماعة على خط جاوراف كانت بتتركب بشاكوش كاوتش. أربعمية خبطة في الساعة لكل عامل. "
    "رسغ بيوجع, وشبك سايب بيخشخش في الاختبار. مألوفة? في الدرس ده هتتعلموا الـ Low Cost "
    "Automation. هتشوفوا أدوات بسيطة وآمنة بتشيل الشغل المتكرر والغلط, من غير خط روبوتات "
    "كامل. هنتابع جاوراف, مهندس عمليات على خط سماعات بلوتوث."
)
OUTRO_SCRIPT = (
    "يبقى, تلات حاجات تفتكروها. بسطوا الأول, وماتأتمتوش الهدر أبدا. اختاروا أبسط حل آمن يعمل "
    "الشغل, والأمان أول بوابة. وأثبتوا الفايدة الحقيقية, وصونوها زي أي مكنة. ومهمتكم الأسبوع "
    "ده. لاقوا حركة متكررة على خطكم, واسألوا ينفع تتشال قبل ما تتأتمت. شغل عظيم إنكم خلصتوا "
    "الدرس. الجاي, هتتعلموا Muda وMura وMuri."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Low Cost Automation Is",
        "points": [("Simple, reliable, economical devices", "بسيطة, موثوقة"),
                   ("Remove repetitive work and errors", "علشان نشيل الشغل المتكرر"),
                   ("No full automation needed", "ومن غير ما نقفز")],
        "example": "Gaurav's target: grille seating, done by hand with a rubber mallet.",
        "example_cue": "هدف جاوراف",
        "script": "الـ Low Cost Automation, أو LCA, يعني أدوات بسيطة, موثوقة وموفرة. بنستخدمها علشان نشيل "
                  "الشغل المتكرر, نمنع الغلط ونحسن الأمان. ومن غير ما نقفز على طول لخط أوتوماتيك كامل. زي "
                  "المشابك والدلايل والحساسات وسلندرات الهوا الصغيرة. هدف جاوراف كان تركيب الشبكة, اللي لسه "
                  "بالإيد وبالشاكوش. إيه الأفكار اللي بتوجه الـ LCA?",
    },
    {
        "key": "p02", "num": 2, "title": "The Core Philosophy",
        "points": [("Automate the need, not the complexity", "أتمت الاحتياج"),
                   ("Simplify before automating", "بسّط قبل"),
                   ("Keep people in the loop", "خلي الناس"),
                   ("Measure it, maintain it", "وقيس الفايدة")],
        "example": "A fancy robot was quoted at ₹18 lakh. Gaurav asked: what does the job really need?",
        "example_cue": "روبوت اتسعر",
        "script": "شوية أفكار بتوجه أي LCA كويس. أتمت الاحتياج, مش التعقيد. ابدأ من المشكلة والوظيفة "
                  "المطلوبة. بسّط قبل ما تأتمت أي حاجة. خلي الناس جوه الدايرة, علشان العيوب تفضل باينة. "
                  "وقيس الفايدة, وحافظ عليها. روبوت اتسعر بتمنتاشر لاك روبية. جاوراف سأل سؤال واحد. "
                  "الشغلانة دي محتاجة إيه فعلا?",
    },
    {
        "key": "p03", "num": 3, "title": "When LCA Makes Sense",
        "points": [("Frequent, repetitive motions", "تتكرر كل دورة"),
                   ("Ergonomic or safety risk", "بيوجع الناس"),
                   ("Steps missed or done the wrong way", "خطوات تتنسي"),
                   ("Bottleneck, but no case for a robot", "عنق زجاجة")],
        "example": "Grille seating: every cycle, wrist strain, and uneven seating. All four boxes ticked.",
        "example_cue": "تركيب الشبكة جاب",
        "script": "الـ LCA مفيد لما الحركة تتكرر كل دورة, مرات كتير في الوردية. لما الشغل بيوجع الناس أو "
                  "فيه خطر. لما خطوات تتنسي أو تتعكس أو تتحط غلط. ولما يكون فيه عنق زجاجة, والأوتوماتيك "
                  "الكامل مايستاهلش فلوسه. وكمان للمنتجات اللي كميتها مش مضمونة. تركيب الشبكة جاب كل "
                  "الشروط. بس التكلفة القليلة ماينفعش تعني إيه?",
    },
    {
        "key": "p04", "num": 4, "title": "Low Cost, Never Low Safety",
        "points": [("Safety is the first design gate", "الأمان أول بوابة"),
                   ("Guards, stops, risk assessment", "الحمايات وزراير الطوارئ"),
                   ("A normal sensor isn't a safety device", "الحساس أو التحكم العادي")],
        "example": "Gaurav's rule: no device runs until the safety team signs the risk assessment.",
        "example_cue": "قاعدة جاوراف",
        "script": "التكلفة القليلة ماتعنيش أبدا أمان قليل أو هندسة ضعيفة. الأمان أول بوابة في التصميم, قبل "
                  "التكلفة والسرعة. الحمايات وزراير الطوارئ وتقييم المخاطر ومعايير الكهربا كلها لسه مطلوبة. "
                  "وافتكروا, الحساس أو التحكم العادي مش جهاز أمان لوحده. قاعدة جاوراف بسيطة. مفيش جهاز "
                  "يشتغل قبل ما فريق الأمان يمضي تقييم المخاطر. إيه أنواع الـ LCA?",
    },
    {
        "key": "p05", "num": 5, "title": "Levels of LCA",
        "points": [("Mechanical: gravity, springs, guides", "المساعدات الميكانيكية"),
                   ("Pneumatic: clamps, presses, grippers", "المساعدات الهوائية"),
                   ("Sensors and simple controls", "الحساسات بتكشف"),
                   ("Pick the lowest level that works", "اختاروا أقل مستوى")],
        "example": "Manual → assisted → semi-automatic → automatic.",
        "example_cue": "تخيلوا سلم",
        "script": "فيه كذا مستوى. المساعدات الميكانيكية بتستخدم الجاذبية والسوست والروافع والدلايل, من غير "
                  "كهربا خالص. المساعدات الهوائية بتستخدم سلندرات هوا صغيرة تمسك أو تكبس. الحساسات بتكشف "
                  "الوجود والمكان والترتيب, وتحكم بسيط يمشي الخطوات. تخيلوا سلم, من يدوي لأوتوماتيك كامل. "
                  "اختاروا أقل مستوى يلبي احتياجكم بأمان. نبدأ منين?",
    },
    {
        "key": "p06", "num": 6, "title": "The LCA Method",
        "points": [("Observe and measure", "راقبوا الشغلانة الحقيقية"),
                   ("Simplify, then define the function", "بسطوها"),
                   ("Concept, risk review, prototype", "ارسموا فكرة"),
                   ("Validate, standardize, replicate", "اعتمدوه")],
        "example": "Gaurav's baseline: 28 s cycle, 18 loose grilles per 1,000 speakers.",
        "example_cue": "بداية جاوراف",
        "script": "امشوا بطريقة واضحة. راقبوا الشغلانة الحقيقية, وقيسوا الوقت والحركة والعيوب والخطر. بعدين "
                  "بسطوها, وحددوا بالظبط الجهاز هيعمل إيه. بعد كده ارسموا فكرة, راجعوا مخاطرها, واعملوا "
                  "نموذج. وفي الآخر اعتمدوه, وثبتوه, وانقلوه مكان ما يناسب. بداية جاوراف كانت دورة تمانية "
                  "وعشرين ثانية, وتمنتاشر شبكة سايبة في الألف. إيه اللي الأول?",
    },
    {
        "key": "p07", "num": 7, "title": "ECRS Before Automation",
        "points": [("Eliminate, combine, rearrange, simplify", "شيل, ادمج"),
                   ("Only then automate", "وبعدها بس"),
                   ("Automated waste is still waste", "الهدر المؤتمت")],
        "example": "Gaurav eliminated a separate tap-test step: the new press would confirm seating itself.",
        "example_cue": "جاوراف لقى",
        "script": "بسطوا الأول بالـ ECRS. شيل, ادمج, رتب, وبسّط. وبعدها بس أتمتوا اللي فاضل. ليه? علشان "
                  "الهدر المؤتمت لسه هدر. بس أسرع وأغلى وأصعب في التغيير. جاوراف لقى خطوة يشيلها قبل أي "
                  "حاجة. العمال كانوا بيخبطوا كل شبكة تاني علشان يتأكدوا. مكبس متصمم كويس يأكد التركيب "
                  "لوحده. شاف إيه في الـ Gemba?",
    },
    {
        "key": "p08", "num": 8, "title": "Gaurav's Opportunity",
        "points": [("Repeated motion every cycle", "نفس الحركة"),
                   ("Uneven force, uneven seating", "بقوة مختلفة"),
                   ("Wrist strain, every shift", "اشتكوا من الرسغ")],
        "example": "Loose grilles: 18 per 1,000 speakers, all found at the rattle test.",
        "example_cue": "الشبك السايب",
        "script": "في الـ Gemba شاف نفس الحركة كل دورة. يمسك الشاكوش, يخبط حوالين الشبكة, يتأكد, ويحط "
                  "الشاكوش. كل عامل بقوة مختلفة, فالتركيب بيختلف. شبك قعد سايب وخشخش في الاختبار. والعمال "
                  "اشتكوا من الرسغ نص الوردية. الشبك السايب كان تمنتاشر في كل ألف سماعة. تختاروا أنهي "
                  "تكنولوجيا?",
    },
    {
        "key": "p09", "num": 9, "title": "Choose Simple Technology",
        "points": [("Match technology to the function", "اختاروا حسب الوظيفة"),
                   ("Fewest parts, standard parts", "استخدموا أقل قطع"),
                   ("Easy to clean, adjust and fix", "خلوه سهل")],
        "example": "Gaurav's choice: a small air cylinder, a locating nest and one presence sensor.",
        "example_cue": "جاوراف اختار",
        "script": "اختاروا حسب الوظيفة, مش علشان حاجة شكلها متطور. فكروا في الدقة, وزمن الدورة, والبيئة, "
                  "ومين هيصونه. استخدموا أقل قطع, وقطع قياسية لو ينفع. خلوه سهل في التنضيف والضبط والتصليح. "
                  "وخلوا حالته باينة من نظرة. جاوراف اختار سلندر هوا صغير, وعش تثبيت, وحساس وجود واحد. "
                  "تخلوا ده آمن إزاي?",
    },
    {
        "key": "p10", "num": 10, "title": "Design It Safe",
        "points": [("Find pinch points and stored energy", "دوروا على أماكن القرص"),
                   ("Guards and two-hand start", "حطوا حمايات"),
                   ("Safe stop, safe restart", "بعد أي وقفة")],
        "example": "A two-hand start keeps both hands out of the press zone. Air pressure releases on stop.",
        "example_cue": "مكبس جاوراف",
        "script": "دوروا على أماكن القرص والهرس والأجزاء المتحركة وضغط الهوا المخزن. حطوا حمايات, وطريقة "
                  "تشغيل تبعد الإيد عن الخطر. بعد أي وقفة أو فقد هوا, الجهاز يرجع لوضع آمن, ومايشتغلش "
                  "لوحده. مكبس جاوراف بيشتغل بالإيدين الاتنين, فالإيدين بعيد. ضغط الهوا بيتفرغ مع أي وقفة. "
                  "تجهيزاتكم الحالية تعدي الاختبار ده?",
    },
    {
        "key": "p11", "num": 11, "title": "Gaurav's Press",
        "points": [("Nest locates the speaker", "عش بيثبت"),
                   ("Sensor confirms the grille is present", "حساس بيأكد"),
                   ("Controlled force, OK or not-OK lamp", "بقوة متحكم فيها")],
        "example": "No grille, no press. Wrong position, no press. Seated: green lamp.",
        "example_cue": "مفيش شبكة",
        "script": "ده اللي عمله. عش بيثبت السماعة بنفس الطريقة كل مرة. حساس بيأكد إن الشبكة موجودة وفي "
                  "مكانها. بعدين السلندر يكبس بقوة متحكم فيها, ولمبة توري تمام أو مش تمام. مفيش شبكة, مفيش "
                  "كبس. مكان غلط, مفيش كبس. اتركبت صح, لمبة خضرا. العامل يحط ويشيل, والمكبس يعمل الباقي. "
                  "بقى أسرع قد إيه?",
    },
    {
        "key": "p12", "num": 12, "title": "Count the Real Gain",
        "points": [("Cycle time: 28 s down to 22 s", "زمن الدورة نزل"),
                   ("Theoretical output: about 35 more an hour", "حوالي خمسة وتلاتين"),
                   ("Include stops and recovery", "احسبوا التحميل")],
        "example": "Real-world check: two short jams a shift, one minute each. The gain held.",
        "example_cue": "جاوراف قاس",
        "script": "زمن الدورة نزل من تمانية وعشرين ثانية لاتنين وعشرين. نظريا, ده حوالي خمسة وتلاتين سماعة "
                  "زيادة في الساعة. بس ماتثقوش في النظري لوحده. محطة سريعة بتقف كتير تبطأ الخط كله. احسبوا "
                  "التحميل والتفريغ والوقفات الصغيرة والزنقات وإصلاح الأعطال. جاوراف قاس الإنتاج الحقيقي "
                  "أسبوعين. زنقتين قصيرين في الوردية, دقيقة تقريبا لكل واحدة. المكسب ثبت. بس كان يستاهل "
                  "الفلوس?",
    },
    {
        "key": "p13", "num": 13, "title": "Cost and Payback",
        "points": [("Total cost of ownership", "احسبوا التكلفة الكلية"),
                   ("Net benefit, validated", "احسبوا بس الفوايد"),
                   ("Payback = investment ÷ monthly benefit", "الاسترداد هو")],
        "example": "₹1.2 lakh invested ÷ ₹30,000 net benefit a month = 4-month payback.",
        "example_cue": "مكبس جاوراف كلف",
        "script": "احسبوا التكلفة الكلية للملكية: التصميم والقطع والتركيب والتدريب والهوا وقطع الغيار "
                  "والصيانة. احسبوا بس الفوايد اللي تتثبت, زي إعادة شغل أقل ووقت عمالة متوفر. الاسترداد هو "
                  "الاستثمار مقسوم على صافي الفايدة الشهرية. مكبس جاوراف كلف لاك وعشرين ألف روبية. ووفر "
                  "تلاتين ألف في الشهر. يعني استرداد في أربع شهور. تخلوه شغال إزاي?",
    },
    {
        "key": "p14", "num": 14, "title": "Validate and Maintain",
        "points": [("Trial all models and shifts", "جربوه"),
                   ("Preventive maintenance and spares", "اعملوا له خطة صيانة"),
                   ("Clear fault codes and recovery", "اكتبوا أكواد أعطال")],
        "example": "Loose grilles: 18 → 2 per 1,000. Wrist complaints: none in 60 days.",
        "example_cue": "الشبك السايب نزل",
        "script": "جربوه على الموديلات والورديات قبل ما تقولوا خلصنا. افحصوا الأمان والجودة والسرعة "
                  "والاعتمادية, ورجوع العامل بعد العطل. اعملوا له خطة صيانة, وقطع غيار حرجة, وفحص للحساسات. "
                  "اكتبوا أكواد أعطال واضحة, علشان الفني يصلح بسرعة. الشبك السايب نزل من تمنتاشر لاتنين في "
                  "الألف. ومفيش شكوى من الرسغ في ستين يوم. إيه الغلطات اللي تتجنبوها?",
    },
    {
        "key": "p15", "num": 15, "title": "Mistakes and Your Next Step",
        "points": [("Automating a process you don't understand", "أتمتة عملية"),
                   ("Choosing technology first", "اختيار التكنولوجيا"),
                   ("Forgetting maintenance and spares", "نسيان")],
        "example": "Gaurav's press now runs on three lines, copied after checking each one fits.",
        "example_cue": "مكبس جاوراف دلوقتي",
        "script": "خلوا بالكم من الغلطات المشهورة. أتمتة عملية مش فاهمينها. اختيار التكنولوجيا قبل تحديد "
                  "المشكلة. نسيان الصيانة وقطع الغيار وإصلاح الأعطال. ادعاء توفير نظري ماتثبتش. وتجاهل كلام "
                  "العمال. وعدم تحديث المعايير بعدها. مكبس جاوراف دلوقتي شغال على تلات خطوط, اتنقل بس بعد "
                  "التأكد إنه مناسب لكل واحد. أنهي شغلانة متكررة هتبصوا عليها الأول?",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Simple devices", "icon": "gear", "with": 0},
        {"label": "Less repetition, fewer errors", "icon": "check", "with": 1},
        {"label": "No full robot line", "icon": "scale", "tone": "good", "with": 2}],
        "then": {"type": "stat", "value": 400, "icon": "hand", "label": "mallet taps an hour",
                 "unit": "per operator", "with": "example"}},
    "p02": {"type": "icons", "items": [
        {"label": "Need, not complexity", "icon": "key", "with": 0},
        {"label": "Simplify first", "icon": "shape", "with": 1},
        {"label": "People in the loop", "icon": "person", "with": 2},
        {"label": "Measure, maintain", "icon": "wrench", "tone": "good", "with": 3}]},
    "p03": {"type": "icons", "items": [
        {"label": "Repetitive", "icon": "sequence", "with": 0},
        {"label": "Ergonomic risk", "icon": "warning", "with": 1},
        {"label": "Missed steps", "icon": "cross", "with": 2},
        {"label": "Bottleneck", "icon": "clock", "with": 3}]},
    "p04": {"type": "flow", "items": [
        {"label": "Safety gate first", "icon": "shield", "tone": "good", "with": 0},
        {"label": "Guards, e-stops, risk review", "icon": "lock", "with": 1},
        {"label": "Signed before it runs", "icon": "clipboard", "with": "example"}]},
    "p05": {"type": "ladder", "top": "AUTOMATIC", "bottom": "MANUAL", "items": [
        {"label": "Sensors and simple controls", "icon": "sensor", "with": 2},
        {"label": "Pneumatic assist", "icon": "gear", "with": 1},
        {"label": "Mechanical assist", "icon": "shape", "with": 0},
        {"label": "Manual", "icon": "hand", "with": 3}]},
    "p06": {"type": "steps", "items": [
        {"label": "Observe, measure", "with": 0}, {"label": "Simplify, define", "with": 1},
        {"label": "Concept, risk, prototype", "with": 2}, {"label": "Validate, standardize, copy", "with": 3}]},
    "p07": {"type": "steps", "items": [
        {"label": "Eliminate", "with": 0}, {"label": "Combine", "with": 0},
        {"label": "Rearrange", "with": 0}, {"label": "Simplify", "with": 0},
        {"label": "Then automate", "with": 1}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Re-tap every grille", "sub": "Eliminated", "icon": "cross", "tone": "bad", "with": "example"},
            {"label": "Press confirms seating", "sub": "Built in", "icon": "check", "tone": "good", "with": "example"}]}},
    "p08": {"type": "flow", "items": [
        {"label": "Same motion every cycle", "icon": "hand", "tone": "bad", "with": 0},
        {"label": "Uneven force", "icon": "scale", "tone": "bad", "with": 1},
        {"label": "Wrist strain", "icon": "warning", "tone": "bad", "with": 2}],
        "then": {"type": "stat", "value": 18, "icon": "wave", "label": "loose grilles per 1,000",
                 "unit": "found at the rattle test", "with": "example"}},
    "p09": {"type": "icons", "items": [
        {"label": "Air cylinder", "icon": "gear", "with": "example"},
        {"label": "Locating nest", "icon": "shape", "with": "example"},
        {"label": "Presence sensor", "icon": "sensor", "with": "example"}]},
    "p10": {"type": "icons", "items": [
        {"label": "Pinch points", "icon": "warning", "tone": "bad", "with": 0},
        {"label": "Two-hand start", "icon": "hand", "with": 1},
        {"label": "Air released on stop", "icon": "lock", "tone": "good", "with": 2}]},
    "p11": {"type": "flow", "items": [
        {"label": "Nest locates", "icon": "shape", "with": 0},
        {"label": "Sensor confirms", "icon": "sensor", "with": 1},
        {"label": "Controlled press", "icon": "gear", "with": 2},
        {"label": "Green: seated", "icon": "check", "tone": "good", "with": "example"}]},
    "p12": {"type": "compare", "before": {"label": "Mallet", "value": 28}, "after": {"label": "Press", "value": 22},
            "suffix": " s", "unit": "cycle time per speaker", "note": "About 35 more an hour, in theory", "with": 0},
    "p13": {"type": "bars", "label": "", "note": "Savings so far, ₹ thousand: paid back in month 4", "with": "example", "items": [
        {"label": "Month 1", "value": 30, "with": "example"},
        {"label": "Month 2", "value": 60, "with": "example"},
        {"label": "Month 3", "value": 90, "with": "example"},
        {"label": "Month 4", "value": 120, "tone": "good", "with": "example"}]},
    "p14": {"type": "compare", "before": {"label": "Mallet", "value": 18}, "after": {"label": "Press", "value": 2},
            "unit": "loose grilles per 1,000 speakers", "note": "No wrist complaints in 60 days", "with": "example"},
    "p15": {"type": "icons", "items": [
        {"label": "Automating the unknown", "icon": "cross", "tone": "bad", "with": 0},
        {"label": "Technology first", "icon": "gear", "tone": "bad", "with": 1},
        {"label": "No spares, no PM", "icon": "wrench", "tone": "bad", "with": 2},
        {"label": "Copied to 3 lines", "icon": "check", "tone": "good", "with": "example"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "Before adding any automation to a manual step, what should you do first?",
        "options": ["Buy the fastest machine available",
                    "Simplify it with ECRS, and eliminate waste",
                    "Ask operators to work faster"],
        "correct": 1,
        "explanation": "Simplify first: eliminate, combine, rearrange and simplify. Automated waste is still "
                       "waste, just faster and harder to change.",
        "q_script": "سؤال سريع. قبل ما تأتمتوا خطوة يدوية, تعملوا إيه الأول? خدوا ثواني.",
        "a_script": "بسطوها بالـ ECRS, وشيلوا الهدر. الهدر المؤتمت لسه هدر, بس أسرع وأصعب في التغيير.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "A new LCA station saves 6 seconds on paper, but jams ten times a shift. What should the "
                    "team do?",
        "options": ["Roll it out: the cycle time is better",
                    "Measure real output with the stops, and fix reliability first",
                    "Remove the sensor so it jams less"],
        "correct": 1,
        "explanation": "Theoretical cycle time isn't real capacity. Include jams and recovery, fix reliability, "
                       "and only then roll it out. Removing a sensor would weaken quality control.",
        "q_script": "كمان سؤال, المرة دي موقف. محطة جديدة بتوفر ست ثواني على الورق. بس بتزنق عشر مرات في "
                    "الوردية. الفريق يعمل إيه? فكروا.",
        "a_script": "قيسوا الإنتاج الحقيقي بالوقفات, وصلحوا الاعتمادية الأول. النظري مش طاقة, وشيل الحساس "
                    "هيضعف الجودة بس.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
