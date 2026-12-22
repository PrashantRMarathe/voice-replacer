"""takt_time in Egyptian Arabic, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Egyptian Arabic neural female voice (ar-EG-SalmaNeural).

  bash tools/build_hindi.sh takt_time_arz --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "tt_arz"
NAME = "takt_time_arz"
LANG = "arz"
VOICE = "ar-EG-SalmaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Egyptian Arabic script for the voice. Longest first.
SPOKEN = {
    "Uniform Production": "يونيفورم برودكشن",
    "Yamazumi": "يامازومي",
    "Heijunka": "هيجونكا",
    "Kanban": "كانبان",
    "SMED": "سميد",
    "TAKT": "تاكت",
    "UPPH": "يو بي بي إتش",
    "UPH": "يو بي إتش",
    "WIP": "دبليو آي بي",
    "SOP": "إس أو بي",
    "A": "إيه",
    "B": "بي",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "كل مكنة على خط كاميرات روهان كانت باينة مشغولة. المحطات الأولى بتجري. ومع ذلك الشحن "
    "بيفوّت العربية. إزاي خط مشغول يتأخر? في الدرس ده هتتعلموا زمن الـ TAKT, الإيقاع اللي "
    "بيحدده العميل. هتشوفوا تحسبوه صح, وتوزنوا بيه الخط وعمالته وتشغلوه. هنتابع روهان, مهندس "
    "تخطيط في مصنع كاميرات."
)
OUTRO_SCRIPT = (
    "فيه تلات حاجات تفتكروها. الـ TAKT هو الوقت المتاح الصافي على طلب العميل. هو السرعة "
    "المطلوبة, مش الوقت اللي المحطة بتاخده. وخططوا للخسارة الحقيقية, زي الأعطال والجودة, مش "
    "السرعة النظرية. مهمة الأسبوع ده. احسبوا الـ TAKT لخط من خطوطكم, وقارنوه بأبطأ محطة. شغل "
    "عظيم إنكم خلصتوا الدرس ده. الدرس الجاي هتتعلموا Uniform Production."
)

# One story thread: Rohan's network-camera plant. 7,200 good cameras/day, 1,200 net
# minutes/day over three shifts -> TAKT 10 s; final test 18 s per unit is the constraint.
# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What TAKT Time Is",
        "points": [("Takt: German for beat, or rhythm", "TAKT جاية من"),
                   ("The pace that meets customer demand", "هي السرعة"),
                   ("TAKT = net available time ÷ demand", "اقسموا الوقت المتاح الصافي")],
        "example": "420 net minutes ÷ 840 cameras = one camera every 30 seconds.",
        "example_cue": "لو الوردية",
        "script": "دي الفكرة الأساسية. TAKT جاية من كلمة ألماني معناها إيقاع. هي السرعة اللي لازم تخلصوا "
                  "بيها الوحدات علشان طلب العميل. المعادلة بسيطة. اقسموا الوقت المتاح الصافي على الطلب. لو "
                  "الوردية أربعمية وعشرين دقيقة. والعميل عايز تمنمية وأربعين كاميرا. يبقى كاميرا كل تلاتين "
                  "ثانية. ده الوقت اللي العامل بياخده فعلًا? لأ.",
    },
    {
        "key": "p02", "num": 2, "title": "Why TAKT Matters",
        "points": [("Links your customer to the shop floor", "الـ TAKT بيربط العميل"),
                   ("No shared pace → overproduction, WIP", "من غير إيقاع واحد"),
                   ("Plan staffing, balance work, pace materials", "الـ TAKT بيساعدكم تخططوا")],
        "example": "Rohan's assembly built 1,000 cameras ahead of test. Utilization looked great; the trucks "
                   "still left late.",
        "example_cue": "التجميع عمل",
        "script": "الـ TAKT بيربط العميل بأرض المصنع. من غير إيقاع واحد, المحطات الأولى بتنتج زيادة, والـ "
                  "WIP يتكوم. النقص يستخبى, والشحن يبقى لخبطة. ده اللي حصل لروهان. التجميع عمل ألف كاميرا "
                  "قبل الاختبار. الاستغلال كان حلو. بس العربيات اتأخرت برضه. الـ TAKT بيساعدكم تخططوا "
                  "العمالة, وتوزنوا الشغل, وتظبطوا الخامات. بس الأول محتاجين أرقام صح. تبدأوا منين?",
    },
    {
        "key": "p03", "num": 3, "title": "Net Available Time",
        "points": [("Start with shift length", "خدوا طول الوردية"),
                   ("Subtract planned breaks, meetings, cleaning", "اطرحوا البريكات"),
                   ("Don't subtract random downtime here", "ماتطرحوش الأعطال العشوائية"),
                   ("Write down your assumptions", "واكتبوا افتراضاتكم")],
        "example": "480 min shift − breaks − a short meeting = 420 net minutes.",
        "example_cue": "وردية تمن ساعات",
        "script": "ابدأوا بالوقت المتاح الصافي. خدوا طول الوردية. اطرحوا البريكات والاجتماعات والتنضيف "
                  "المخطط. وردية تمن ساعات يعني أربعمية وتمانين دقيقة. شيلوا البريكات واجتماع قصير, يطلع "
                  "أربعمية وعشرين. بس ماتطرحوش الأعطال العشوائية هنا. دي خسارة بتتعامل معاها في الطاقة. "
                  "خليكم ثابتين, واكتبوا افتراضاتكم. والنص التاني من المعادلة?",
    },
    {
        "key": "p04", "num": 4, "title": "Customer Demand",
        "points": [("Demand and time: same period", "الطلب لازم يغطي"),
                   ("Good units needed, not units started", "استخدموا الوحدات السليمة"),
                   ("Mixed models: check each one", "في خط موديلات مختلطة"),
                   ("Recalculate when demand or shifts change", "وأعيدوا الحساب")],
        "example": "Daily demand with one shift's time = nonsense.",
        "example_cue": "طلب يومي مع وقت",
        "script": "الطلب لازم يغطي نفس فترة الوقت. طلب يومي, يبقى وقت صافي يومي. طلب يومي مع وقت وردية "
                  "واحدة كلام فاضي. استخدموا الوحدات السليمة اللي العميل عايزها, مش اللي بتبدأوها. في خط "
                  "موديلات مختلطة, الـ TAKT الكلي دليل. بس كل موديل محتاج مراجعة طاقة. وأعيدوا الحساب كل ما "
                  "الطلب أو الورديات تتغير. طب الـ TAKT غير زمن الدورة إزاي?",
    },
    {
        "key": "p05", "num": 5, "title": "TAKT vs Cycle vs Lead Time",
        "points": [("TAKT: the pace you need", "الـ TAKT هو السرعة المطلوبة"),
                   ("Cycle time: what a station takes", "زمن الدورة هو"),
                   ("Lead time: the whole journey", "المدة الكلية هي"),
                   ("Cycle > TAKT = can't keep up", "لو زمن الدورة")],
        "example": "One of Rohan's lines: final test 38 s vs TAKT 30 s. It needed improvement, or a second "
                   "tester.",
        "example_cue": "في خط من خطوط روهان",
        "script": "ده أشهر لخبطة. الـ TAKT هو السرعة المطلوبة. زمن الدورة هو اللي المحطة بتاخده فعلًا, "
                  "متقاس على الأرض. المدة الكلية هي الرحلة كلها, بالانتظار والنقل. لو زمن الدورة أطول من "
                  "الـ TAKT, المحطة مش هتلحق. في خط من خطوط روهان, الاختبار النهائي خد تمانية وتلاتين "
                  "ثانية, والـ TAKT تلاتين. كان محتاج تحسين, أو جهاز تاني. حددوا البداية والنهاية الأول.",
    },
    {
        "key": "p06", "num": 6, "title": "Pitch, UPH and UPPH",
        "points": [("UPH: the hourly rate you need", "الوحدات في الساعة"),
                   ("Pitch: time to fill one pack", "البيتش هو"),
                   ("UPPH: good output per person-hour", "الـ UPPH بيقيس"),
                   ("Theory isn't output", "النظري مش إنتاج")],
        "example": "TAKT 24 s → 150 units an hour. Pack of 20 → a pitch of 8 minutes.",
        "example_cue": "أربعة وعشرين ثانية",
        "script": "الـ TAKT مربوط بأرقام تانية مفيدة. الوحدات في الساعة, أو UPH, هي المعدل المطلوب. البيتش "
                  "هو وقت ملو عبوة قياسية. بـ TAKT أربعة وعشرين ثانية, محتاجين مية وخمسين وحدة في الساعة. "
                  "عبوة عشرين تدي بيتش تمن دقايق. الـ UPPH بيقيس الإنتاج السليم لكل ساعة عامل. بس النظري مش "
                  "إنتاج. الحقيقي بيعتمد على التشغيل والجودة. طب توزنوا الشغل إزاي?",
    },
    {
        "key": "p07", "num": 7, "title": "Balancing with Yamazumi",
        "points": [("Time each work element", "قسموا كل شغلانة"),
                   ("Stack each operator's work as a bar", "حطوا شغل كل عامل"),
                   ("Draw the TAKT line across", "وارسموا خط الـ TAKT"),
                   ("Move or redesign within safety & skill", "فبتنقلوا المهام")],
        "example": "TAKT 40 s: Operator A has 52 s of work, Operator B only 25 s.",
        "example_cue": "في خلية من خلايا روهان",
        "script": "استخدموا رسم Yamazumi. قسموا كل شغلانة لعناصر متكررة ووقتوها. حطوا شغل كل عامل عمود. "
                  "وارسموا خط الـ TAKT بالعرض. أي عمود فوق الخط حمله زيادة. في خلية من خلايا روهان, الـ "
                  "TAKT كان أربعين ثانية. العامل A عنده اتنين وخمسين ثانية. والعامل B خمسة وعشرين. فبتنقلوا "
                  "المهام أو تعيدوا تصميمها, في حدود الأمان والمهارة. محتاجين كام واحد?",
    },
    {
        "key": "p08", "num": 8, "title": "Minimum Operators",
        "points": [("Work content ÷ TAKT, round up", "اقسموا الشغل اليدوي"),
                   ("A starting point only", "دي نقطة بداية"),
                   ("Use a stable time study", "استخدموا دراسة وقت ثابتة")],
        "example": "310 s of work ÷ 40 s TAKT = 7.75 → at least 8 operators.",
        "example_cue": "خلية روهان",
        "script": "تقدير سريع. اقسموا الشغل اليدوي كله على الـ TAKT, وقرّبوا لفوق. خلية روهان كان فيها "
                  "تلتمية وعشرة ثانية شغل للكاميرا. بـ TAKT أربعين, يطلع سبعة وخمسة وسبعين من مية. يعني تمن "
                  "عمال على الأقل. بس دي نقطة بداية. المشي والتغذية والجودة والمهارة كلهم مهمين. استخدموا "
                  "دراسة وقت ثابتة, مش أحسن دورة. إيه اللي بيحدد إنتاجكم?",
    },
    {
        "key": "p09", "num": 9, "title": "Bottlenecks & Parallel Stations",
        "points": [("The bottleneck limits good output", "هي الخطوة اللي بتحدد"),
                   ("Capacity = 3,600 ÷ cycle time", "طاقة المحطة في الساعة"),
                   ("Apply uptime and first pass yield", "طبقوا التشغيل"),
                   ("Evidence before buying a machine", "شوفوا الدليل")],
        "example": "Two testers at 50 s = 144 attempts an hour → about 127 good units after uptime and "
                   "yield.",
        "example_cue": "جهازين اختبار, خمسين",
        "script": "عنق الزجاجة. هي الخطوة اللي بتحدد إنتاجكم السليم. طاقة المحطة في الساعة تلاتة آلاف "
                  "وستمية ثانية, على زمن الدورة. جهازين اختبار, خمسين ثانية لكل واحد, يدوا مية أربعة "
                  "وأربعين محاولة في الساعة. بس الأجهزة بتقف, ووحدات بتفشل. طبقوا التشغيل والنجاح من أول "
                  "مرة, يطلع حوالي مية سبعة وعشرين سليمة. شوفوا الدليل قبل ما تشتروا مكنة. والموديلات "
                  "المختلطة?",
    },
    {
        "key": "p10", "num": 10, "title": "Mixed Models & Heijunka",
        "points": [("One TAKT doesn't fit every model", "TAKT واحد"),
                   ("Check each model's station times", "فراجعوا أوقات محطات كل موديل"),
                   ("Heijunka: level volume and mix", "استخدموا Heijunka"),
                   ("SMED: cut changeover losses", "واستخدموا SMED")],
        "example": "60% Model A, 40% Model B with a longer test: schedule all the Bs together and test "
                   "drowns.",
        "example_cue": "لو ستين في المية",
        "script": "TAKT واحد مايضمنش إن كل موديل يلحق. لو ستين في المية من طلب روهان موديل A, وأربعين في "
                  "المية موديل B. موديل B اختباره أطول. لو الخطة جمعت الـ B كلهم مع بعض, الاختبار يغرق, حتى "
                  "لو المتوسط كويس. فراجعوا أوقات محطات كل موديل. استخدموا Heijunka لتسوية الكمية والخليط. "
                  "واستخدموا SMED لتقليل خسارة التغيير. والخامات?",
    },
    {
        "key": "p11", "num": 11, "title": "Material Flow & Kanban",
        "points": [("TAKT sets the material rhythm", "الـ TAKT بيحدد"),
                   ("Kanban: lead time, container size", "كميات الـ Kanban"),
                   ("WIP limits between processes", "حطوا حدود"),
                   ("Don't release work just to stay busy", "ماتنزلوش أوامر شغل جديدة")],
        "example": "TAKT 30 s, tote of 40 → lasts 20 minutes; replenishment must beat that.",
        "example_cue": "تلاتين ثانية, صندوق",
        "script": "الـ TAKT بيحدد إيقاع الخامات كمان. بـ TAKT تلاتين ثانية, صندوق أربعين قطعة يقعد عشرين "
                  "دقيقة. فالتغذية لازم توصل قبل ما يخلص, بهامش للتغير. كميات الـ Kanban بتعتمد على مدة "
                  "التوريد وحجم العبوة. حطوا حدود WIP بين العمليات. وفيه قاعدة صارمة. ماتنزلوش أوامر شغل "
                  "جديدة علشان المحطات تفضل مشغولة. طب تشغلوا اليوم إزاي?",
    },
    {
        "key": "p12", "num": 12, "title": "Hourly Plan vs Actual",
        "points": [("Planned = net seconds ÷ TAKT", "الوحدات المخططة هي"),
                   ("Compare actual with plan", "لو عملتوا"),
                   ("Record why: downtime, rejects, material", "اكتبوا السبب"),
                   ("Don't blame operator speed", "ماترموش كل نقص")],
        "example": "TAKT 30 s → 120 planned an hour. Made 108 = 90%, a gap of 12.",
        "example_cue": "تلاتين ثانية, بتخططوا",
        "script": "استخدموا لوحة خطة وفعلي بالساعة. الوحدات المخططة هي ثواني الساعة الصافية على الـ TAKT. "
                  "بـ TAKT تلاتين ثانية, بتخططوا مية وعشرين كاميرا سليمة. لو عملتوا مية وتمانية. يبقى تسعين "
                  "في المية, وفجوة اتناشر. اكتبوا السبب. أعطال, أو رفض, أو خامات, أو عمالة. ماترموش كل نقص "
                  "على سرعة العامل. جاهزين لحالة روهان كاملة?",
    },
    {
        "key": "p13", "num": 13, "title": "Case Study: Camera Plant",
        "points": [("7,200 good cameras a day, 1,200 net min", "مصنع روهان لازم يشحن"),
                   ("TAKT = 10 seconds", "يبقى الـ TAKT عشر ثواني"),
                   ("Test takes 18 s — the constraint", "بس الاختبار بياخد"),
                   ("Two testers ≈ 353 good/hour vs 360", "جهازين بيدوا")],
        "example": "2 testers = 400 attempts/hour on paper → ≈ 353 good with real uptime and yield. Target: "
                   "360.",
        "example_cue": "بالتشغيل والجودة الحقيقيين",
        "script": "مصنع روهان لازم يشحن سبعة آلاف ومتين كاميرا سليمة يوميًا. عنده ألف ومتين دقيقة صافية في "
                  "تلات ورديات. يبقى الـ TAKT عشر ثواني. محطات العدسة والتجميع أسرع من كده. بس الاختبار "
                  "بياخد تمنتاشر ثانية. جهازين بيدوا أربعمية محاولة بالساعة على الورق. بالتشغيل والجودة "
                  "الحقيقيين, حوالي تلتمية تلاتة وخمسين سليمة. الهدف تلتمية وستين. هتعملوا إيه?",
    },
    {
        "key": "p14", "num": 14, "title": "Common Mistakes",
        "points": [("DO use approved demand & net time", "استخدموا الطلب المعتمد"),
                   ("DO update TAKT when things change", "لما الطلب أو الورديات"),
                   ("DON'T confuse it with cycle time", "ماتخلطوش بينه"),
                   ("DON'T skip tests, steps or breaks", "بتخطي اختبار أو SOP")],
        "example": "Rohan improved tester uptime and trimmed the test cycle before buying a third tester.",
        "example_cue": "روهان حسّن تشغيل الأجهزة",
        "script": "روهان حسّن تشغيل الأجهزة وقصّر دورة الاختبار, قبل ما يشتري تالت. دي الأخطاء الشائعة. "
                  "استخدموا الطلب المعتمد والوقت الصافي الصح. حدثوا الـ TAKT لما الطلب أو الورديات تتغير. "
                  "ماتخلطوش بينه وزمن الدورة. ولا ساعات الوردية الإجمالية. وأبدًا ماتجروش ورا السرعة بتخطي "
                  "اختبار أو SOP أو بريك. قادتكم يشرحوا أرقام الـ TAKT على لوحتكم?",
    },
    {
        "key": "p15", "num": 15, "title": "90-Day Roadmap",
        "points": [("Days 1–30: demand, net time, cycle times", "في أول تلاتين يوم"),
                   ("Days 31–60: Yamazumi, hourly boards", "في التلاتين اللي بعدها"),
                   ("Days 61–90: verify output & yield, scale", "في آخر تلاتين"),
                   ("Aim: reliable good output", "افتكروا الهدف")],
        "example": "Reliable good output at the customer's pace — not keeping every station busy.",
        "example_cue": "إنتاج سليم ثابت",
        "script": "ابدأوا بخط واحد يمثل مصنعكم. في أول تلاتين يوم, اجمعوا الطلب والوقت الصافي والدورات "
                  "الحقيقية, وارسموا التوازن الحالي. في التلاتين اللي بعدها, جربوا Yamazumi والشغل القياسي "
                  "ولوحات الساعة. هاجموا عنق الزجاجة. في آخر تلاتين, اتأكدوا من الإنتاج والجودة, ودربوا "
                  "بدلا ووسعوا. افتكروا الهدف. إنتاج سليم ثابت بسرعة العميل. مش كل محطة مشغولة.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Takt = beat", "icon": "wave", "with": 0}, {"label": "The pace demand sets", "icon": "clock", "with": 1},
        {"label": "Net time ÷ demand", "icon": "count", "with": 2}],
        "then": {"type": "stat", "value": 30, "suffix": " s", "icon": "camera", "label": "one camera every 30 seconds",
                 "unit": "420 net minutes ÷ 840 cameras", "with": "example"}},
    "p02": {"type": "versus", "items": [
        {"label": "1,000 built ahead of test", "sub": "Busy stations, late trucks", "icon": "stack", "with": "example"},
        {"label": "One shared pace", "sub": "Staffing, balance, materials", "icon": "clock", "with": 2}]},
    "p03": {"type": "flow", "items": [
        {"label": "480 min shift", "icon": "clock", "with": 0},
        {"label": "− breaks, meeting, cleaning", "icon": "calendar", "with": 1},
        {"label": "= 420 net minutes", "sub": "Random downtime is not taken off here", "icon": "check", "tone": "good", "with": "example"}]},
    "p04": {"type": "versus", "items": [
        {"label": "Daily demand ÷ one shift", "sub": "Gives nonsense", "icon": "cross", "with": "example"},
        {"label": "Same period for both", "sub": "Good units, not units started", "icon": "calendar", "with": 0}]},
    "p05": {"type": "icons", "items": [
        {"label": "TAKT", "sub": "The pace you need", "icon": "clock", "with": 0},
        {"label": "Cycle time", "sub": "What a station takes", "icon": "gear", "with": 1},
        {"label": "Lead time", "sub": "The whole journey", "icon": "sequence", "with": 2}],
        "then": {"type": "bars", "label": "", "note": "Test can't keep up: improve it, or add a tester", "unit": "seconds per camera", "with": "example", "items": [
            {"label": "TAKT", "value": 30, "tone": "good", "with": "example"},
            {"label": "Final test", "value": 38, "tone": "bad", "with": "example"}]}},
    "p06": {"type": "icons", "items": [
        {"label": "UPH", "sub": "Hourly rate needed", "icon": "chartUp", "with": 0},
        {"label": "Pitch", "sub": "Time to fill a pack", "icon": "box", "with": 1},
        {"label": "UPPH", "sub": "Good output per person-hour", "icon": "person", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "TAKT 24 s", "icon": "clock", "with": "example"},
            {"label": "= 150 units an hour", "icon": "chartUp", "with": "example"},
            {"label": "Pack of 20 = pitch of 8 min", "icon": "box", "tone": "good", "with": "example"}]}},
    "p07": {"type": "icons", "items": [
        {"label": "Time each element", "icon": "clock"}, {"label": "Stack each operator", "icon": "stack"},
        {"label": "Draw the TAKT line", "icon": "sequence"}, {"label": "Move work, safely", "icon": "person"}],
        "then": {"type": "bars", "label": "TAKT", "value": 40, "suffix": " s", "note": "A is overloaded", "unit": "seconds of work per operator", "with": "example", "items": [
            {"label": "Operator A", "value": 52, "tone": "bad", "with": "example"},
            {"label": "Operator B", "value": 25, "with": "example"}]}},
    "p08": {"type": "icons", "items": [
        {"label": "Work ÷ TAKT, round up", "icon": "count", "with": 0},
        {"label": "A starting point", "icon": "sequence", "with": 1},
        {"label": "Stable time study", "icon": "clock", "with": 2}],
        "then": {"type": "stat", "value": 8, "icon": "person", "label": "operators, at least",
                 "unit": "310 s of work ÷ 40 s TAKT = 7.75, rounded up", "with": "example"}},
    "p09": {"type": "icons", "items": [
        {"label": "The bottleneck", "icon": "warning", "tone": "bad"}, {"label": "3,600 ÷ cycle time", "icon": "count"},
        {"label": "Uptime × yield", "icon": "chartUp"}, {"label": "Evidence first", "icon": "search"}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "2 testers at 50 s", "icon": "test", "with": "example"},
            {"label": "144 attempts an hour", "icon": "count", "with": "example"},
            {"label": "≈ 127 good after uptime, yield", "icon": "check", "tone": "good", "with": "example"}]}},
    "p10": {"type": "versus", "items": [
        {"label": "All the Bs together", "sub": "Test drowns", "icon": "stack", "with": "example"},
        {"label": "Level the mix", "sub": "Heijunka + SMED", "icon": "sequence", "with": 2}]},
    "p11": {"type": "stat", "value": 20, "suffix": " min", "icon": "box", "label": "a tote of 40 parts lasts",
            "unit": "at a 30 s TAKT: replenishment must beat it", "with": "example"},
    "p12": {"type": "bars", "label": "", "note": "90%: a gap of 12. Record why.", "unit": "good cameras in one hour, TAKT 30 s", "items": [
        {"label": "Planned", "value": 120, "with": "example"},
        {"label": "Made", "value": 108, "tone": "bad", "with": "example"}]},
    "p13": {"type": "stat", "value": 10, "suffix": " s", "icon": "clock", "label": "TAKT for 7,200 good cameras a day",
            "unit": "1,200 net minutes ÷ 7,200 cameras", "with": 1,
            "then": {"type": "bars", "label": "Target", "value": 360, "unit": "good cameras an hour, two testers", "with": 3, "items": [
                {"label": "On paper", "value": 400, "with": 3},
                {"label": "Real", "value": 353, "tone": "bad", "with": 3}]}},
    "p14": {"type": "icons", "items": [
        {"label": "Approved demand + net time", "icon": "check", "tone": "good"},
        {"label": "Update when things change", "icon": "sequence", "tone": "good"},
        {"label": "Not cycle time", "icon": "cross", "tone": "bad"},
        {"label": "Never skip tests or breaks", "icon": "warning", "tone": "bad"}]},
    "p15": {"type": "timeline", "items": [
        {"label": "Demand, net time, cycle times", "sub": "Days 1–30", "icon": "clipboard", "with": 0},
        {"label": "Yamazumi, hourly boards", "sub": "31–60", "icon": "stack", "with": 1},
        {"label": "Verify output and yield, scale", "sub": "61–90", "icon": "chartUp", "with": 2}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "A shift has 25,200 net seconds and the customer needs 840 units. What is the TAKT time?",
        "options": ["20 seconds", "30 seconds", "40 seconds"],
        "correct": 1,
        "explanation": "TAKT = net available time ÷ demand = 25,200 ÷ 840 = 30 seconds per unit.",
        "q_script": "سؤال سريع. وردية فيها خمسة وعشرين ألف ومتين ثانية صافية. العميل عايز تمنمية وأربعين "
                    "وحدة. زمن الـ TAKT كام? خدوا كام ثانية.",
        "a_script": "تلاتين ثانية. الـ TAKT هو الوقت الصافي على الطلب. يعني وحدة كل تلاتين ثانية.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "Final test takes 38 s per unit, but TAKT is 30 s. A manager says: \"Tell the testers to "
                    "go faster.\" What should the team do FIRST?",
        "options": ["Skip part of the test to save time", "Analyze the test station's losses and capacity",
                    "Build extra stock upstream", "Recalculate TAKT using gross shift time"],
        "correct": 1,
        "explanation": "A cycle time above TAKT is a capacity problem. Study the station's losses, cycle and "
                       "uptime, then improve or add verified capacity. Skipping tests or hiding it with stock "
                       "creates new problems.",
        "q_script": "كمان سؤال, سيناريو. الاختبار النهائي بياخد تمانية وتلاتين ثانية, والـ TAKT تلاتين. مدير "
                    "بيقول, خلوا الفاحصين يسرعوا. الفريق يعمل إيه الأول? فكروا.",
        "a_script": "حللوا محطة الاختبار الأول. ادرسوا خسايرها ودورتها وتشغيلها, وحسنوها أو زودوا طاقة مجربة. "
                    "تخطي الاختبار أو التخزين بيجيب مشاكل جديدة.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
