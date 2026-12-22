"""cycle_time_study in Egyptian Arabic, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Egyptian Arabic neural female voice (ar-EG-SalmaNeural).

  bash tools/build_hindi.sh cycle_time_study_arz --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "ct_arz"
NAME = "cycle_time_study_arz"
LANG = "arz"
VOICE = "ar-EG-SalmaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Egyptian Arabic script for the voice. Longest first.
SPOKEN = {
    "Cycle Time Study": "سايكل تايم ستادي",
    "Design Thinking": "ديزاين ثينكنج",
    "Gemba": "غيمبا",
    "TAKT": "تاكت",
    "ECRS": "إي سي آر إس",
    "UPH": "يو بي إتش",
    "FPY": "إف بي واي",
    "SOP": "إس أو بي",
    "ESD": "إي إس دي",
    "A": "إيه",
    "C": "سي",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "التقرير قال إن كل محطة أسرع من أربعة وعشرين ثانية. ومع كده خط الشاشات مابيحققش هدف "
    "الساعة, وردية ورا وردية. يبقى أرقام مين الغلط? حصلت معاكم قبل كده? في الدرس ده هتتعلموا "
    "الـ Cycle Time Study. هتشوفوا إزاي تقيسوا وقت المحطة صح, وتلاقوا عنق الزجاجة الحقيقي, "
    "وتصلحوه من غير ما تزقوا الناس يسرعوا. هنتابع عمران, مهندس عمليات على خط تجميع شاشات."
)
OUTRO_SCRIPT = (
    "يبقى, تلات حاجات تفتكروها. حددوا الحدود الأول, وإلا أرقامكم ماتتقارنش. بصوا على المدى, "
    "مش المتوسط بس. وصلحوا الطريقة عند عنق الزجاجة, أبدا مش بتفويت فحوصات الجودة. ودي مهمتكم "
    "الأسبوع ده. قيسوا عشر دورات في محطة واحدة, وقارنوا أطولها بالـ TAKT. شغل عظيم إنكم "
    "خلصتوا الدرس ده. الدرس الجاي هتتعلموا الـ Design Thinking."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Cycle Time Is",
        "points": [("Time between completed units", "الوقت بين وحدة"),
                   ("At a defined boundary", "عند حد إنتوا بتحددوه"),
                   ("Under stated conditions", "وتحت ظروف إنتوا بتقولوها")],
        "example": "The report said station C took 21 seconds. Imran's stopwatch said 28.",
        "example_cue": "التقرير قال",
        "script": "نبدأ بتعريف واضح. زمن الدورة هو الوقت بين وحدة خلصت واللي بعدها. بيتقاس عند حد إنتوا "
                  "بتحددوه, وتحت ظروف إنتوا بتقولوها. شكله بسيط, صح? بس هو مش كده. التقرير قال إن محطة "
                  "اختبار الشاشة بتاخد واحد وعشرين ثانية. عمران وقف هناك بساعة إيقاف, وقاس تمانية وعشرين. "
                  "الرقمين صادقين. طب إزاي الاتنين صح?",
    },
    {
        "key": "p02", "num": 2, "title": "Boundaries Matter",
        "points": [("Manual time: hands-on work", "الوقت اليدوي هو"),
                   ("Machine time: test, dispense, cure", "وقت الماكينة"),
                   ("Station cycle: the real repeat interval", "دورة المحطة"),
                   ("Same boundary, or no comparison", "لو فريقين")],
        "example": "21 seconds came from old standard times. 28 seconds was the real unit-to-unit interval.",
        "example_cue": "التقرير استخدم",
        "script": "علشان كل واحد قاس حاجة مختلفة. الوقت اليدوي هو شغل الإيد, زي الربط والتوصيل. وقت "
                  "الماكينة أوتوماتيك, زي اختبار أو تجفيف. دورة المحطة هي فترة التكرار الحقيقية, بأي تداخل. "
                  "ماينفعش تجمعوهم وخلاص. التقرير استخدم أوقات قياسية قديمة, من غير إعادات ولا انتظار. "
                  "عمران قاس من شاشة خلصت للي بعدها. لو فريقين بحدود مختلفة, أرقامهم ماتتقارنش. طب أنهي رقم "
                  "يهم عميلكم?",
    },
    {
        "key": "p03", "num": 3, "title": "Cycle Time vs TAKT, Lead Time, UPH",
        "points": [("Cycle time: how often you finish one", "زمن الدورة بيسأل"),
                   ("TAKT: the pace demand needs", "الـ TAKT بيسأل"),
                   ("Lead time: order to finish, with waiting", "زمن التوريد هو"),
                   ("UPH: good units per hour", "الـ UPH بيعد")],
        "example": "Imran's line: TAKT 24 seconds, so it needs 150 monitors an hour.",
        "example_cue": "على خط عمران",
        "script": "أربع مقاييس شبه بعض, بس كل واحد بيجاوب سؤال مختلف. زمن الدورة بيسأل, كل قد إيه بتخلصوا "
                  "واحدة? الـ TAKT بيسأل, الطلب محتاج سرعة قد إيه? زمن التوريد هو الرحلة كلها, من الطلب "
                  "للنهاية, بالانتظار. ممكن يبقى أيام, حتى لو دورتكم ثواني. الـ UPH بيعد الوحدات السليمة في "
                  "الساعة. على خط عمران, الـ TAKT أربعة وعشرين ثانية. يعني مية وخمسين شاشة في الساعة. إنتوا "
                  "بتتابعوا أنهي واحد?",
    },
    {
        "key": "p04", "num": 4, "title": "Comparing With TAKT",
        "points": [("Above TAKT: a capacity shortfall", "لو زمن الدورة أعلى"),
                   ("Equal to TAKT: no headroom", "لو مساوي"),
                   ("Below TAKT: headroom, don't overproduce", "لو أقل")],
        "example": "Station C at 28 seconds sits 4 seconds above a 24-second TAKT.",
        "example_cue": "محطة اختبار الشاشة عند عمران",
        "script": "دلوقتي قارنوا دورتكم بالـ TAKT. لو زمن الدورة أعلى من الـ TAKT, المحطة مش هتلحق. عندكم "
                  "عجز في الطاقة. لو مساوي, مفيش مساحة لأي عطلة أو توقف. لو أقل, عندكم براح. بس "
                  "ماتستخدموهوش في إنتاج زيادة. محطة اختبار الشاشة عند عمران كانت تمانية وعشرين ثانية. يعني "
                  "أربع ثواني فوق الـ TAKT, في كل دورة. طب إزاي تعملوا دراسة تقدروا تثقوا فيها?",
    },
    {
        "key": "p05", "num": 5, "title": "Preparing the Study",
        "points": [("A clear purpose and station", "اختاروا المحطة"),
                   ("Record the conditions", "اكتبوا الظروف"),
                   ("Normal cycles only, delays logged", "افصلوا التشغيل"),
                   ("Explain it to the operator", "وقولوا للعامل")],
        "example": "Imran's goal: measure station C's repeat interval to check capacity against TAKT.",
        "example_cue": "هدف عمران كان",
        "script": "الدراسة الكويسة بتبدأ بهدف. اختاروا المحطة, يمكن عنق زجاجة متوقع, أو واحدة بتتغير كتير. "
                  "اكتبوا الظروف. يعني الموديل, والعامل, والوردية, والعدد. افصلوا التشغيل والتغيير وإعادة "
                  "الشغل عن الدورات العادية. وقولوا للعامل إنتوا هناك ليه. بتدرسوا العملية, مش بتحكموا "
                  "عليه. هدف عمران كان جملة واحدة. نراجع المحطة C قصاد الـ TAKT. جاهزين نقسم الشغل?",
    },
    {
        "key": "p06", "num": 6, "title": "Breaking Down the Elements",
        "points": [("Split work into visible elements", "قسموا الشغل"),
                   ("Clear start and finish for each", "كل عنصر محتاج"),
                   ("Waiting recorded separately", "سجلوا الانتظار لوحده"),
                   ("Never cut quality or safety checks", "أبدا ماتشيلوش")],
        "example": "Station C: load 4 s, scan label 3 s, display test 13 s, serial label 4 s, unload 3 s, "
                   "waiting 1 s.",
        "example_cue": "عمران قسم المحطة",
        "script": "قسموا الشغل لعناصر صغيرة تقدروا تشوفوها فعلا. كل عنصر محتاج بداية ونهاية واضحين, علشان "
                  "مفيش حاجة تتحسب مرتين. سجلوا الانتظار لوحده بعيد عن وقت الشغل. وبعدين صنفوا كل خطوة, "
                  "بتضيف قيمة, أو ضرورية, أو هدر صافي. أبدا ماتشيلوش فحص جودة أو سلامة مطلوب. عمران قسم "
                  "المحطة C لست أجزاء. تحميل, مسح الملصق, اختبار الشاشة, ملصق السيريال, تنزيل, وشوية "
                  "انتظار. هتبصوا فين الأول?",
    },
    {
        "key": "p07", "num": 7, "title": "The Stopwatch Sheet",
        "points": [("Time repeated cycles, not one", "قيسوا دورات كتير"),
                   ("Average: 28 s. Range: 26 to 32 s", "المتوسط كان"),
                   ("Log every abnormal cycle", "سجلوا كل دورة غير طبيعية")],
        "example": "The longest cycle: 32 seconds, when the label scan failed twice.",
        "example_cue": "أطول دورة جت",
        "script": "ماتثقوش أبدا في دورة واحدة شكلها حلو. قيسوا دورات كتير ورا بعض. عمران قاس عشرة. المتوسط "
                  "كان تمانية وعشرين ثانية. بس المدى كان من ستة وعشرين لحد اتنين وتلاتين. سجلوا كل دورة غير "
                  "طبيعية, بسببها, مش الرقم بس. أطول دورة جت لما مسح الملصق فشل مرتين. المتوسط لوحده كان "
                  "هيخبي ده. أطول دورة عندكم مخبية إيه?",
    },
    {
        "key": "p08", "num": 8, "title": "Calculating Capacity",
        "points": [("Hourly output = 3,600 ÷ cycle time", "إنتاج الساعة هو"),
                   ("Station C: about 129 an hour", "عند تمانية وعشرين ثانية"),
                   ("Stations needed = work content ÷ TAKT", "علشان تعرفوا محتاجين كام")],
        "example": "Demand needs 150 an hour. Station C makes about 129. That's the gap.",
        "example_cue": "الطلب محتاج",
        "script": "دلوقتي حولوا الوقت لطاقة. إنتاج الساعة هو ثواني الساعة, مقسومة على زمن الدورة. عند "
                  "تمانية وعشرين ثانية, المحطة C بتعمل حوالي مية وتسعة وعشرين شاشة في الساعة. الطلب محتاج "
                  "مية وخمسين. دي الفجوة, بأرقام واضحة. علشان تعرفوا محتاجين كام محطة, اقسموا محتوى الشغل "
                  "كله على الـ TAKT, وقربوا لفوق. اكتبوا كل افتراض. خطتكم بتستخدم الوقت الصافي, بعد "
                  "الراحات?",
    },
    {
        "key": "p09", "num": 9, "title": "Variation Matters",
        "points": [("Averages hide long cycles", "المتوسطات بتخبي"),
                   ("Plot cycles in time order", "فارسموا دوراتكم"),
                   ("Never delete long cycles to look good", "أبدا ماتمسحوش"),
                   ("Report spread and % over TAKT", "اكتبوا الوقت المعتاد")],
        "example": "Station C: 3 of 10 cycles ran 30 seconds or more.",
        "example_cue": "في المحطة C",
        "script": "خدوا بالكم من الفخ ده. محطتين ممكن يبقى ليهم نفس المتوسط, ويتصرفوا مختلف خالص. المتوسطات "
                  "بتخبي الدورات الطويلة اللي بتعمل طوابير. فارسموا دوراتكم بترتيب الوقت. افصلوها حسب "
                  "الموديل والوردية قبل ما تجمعوها. أبدا ماتمسحوش الدورات الطويلة علشان المتوسط يتحسن. "
                  "ادرسوها بدل كده. اكتبوا الوقت المعتاد, والمدى, وكام مرة بتعدوا الـ TAKT. في المحطة C, "
                  "تلات دورات من عشرة كانت تلاتين ثانية أو أكتر. مألوفة?",
    },
    {
        "key": "p10", "num": 10, "title": "Finding the Bottleneck",
        "points": [("The slowest station sets the pace", "أبطأ محطة"),
                   ("Look for queues before, idle after", "دوروا على طابور"),
                   ("Fix the constraint first", "صلحوا القيد الأول")],
        "example": "Stations A 19 s, B 22 s, C 28 s, D 21 s. Station C caps the line.",
        "example_cue": "عمران قاس الأربع محطات",
        "script": "طب أنهي محطة فعلا بتحدد خطكم? أبطأ محطة غالبا هي اللي بتحدد السرعة. دوروا على طابور "
                  "بيتكون قدامها, وناس مستنية بعدها. عمران قاس الأربع محطات. الحامل والغطا, تركيب اللوحة, "
                  "اختبار الشاشة, والتغليف. اختبار الشاشة بس كان فوق الـ TAKT. صلحوا القيد الأول. تسريع أي "
                  "محطة تانية بيكوم شغل تحت التشغيل زيادة. طب ليه المحطة C كانت بطيئة?",
    },
    {
        "key": "p11", "num": 11, "title": "Why Is It Slow?",
        "points": [("Go and see: the real station", "عمران راح الـ Gemba"),
                   ("Method, design, machine or waiting?", "المحطة البطيئة ممكن تكون"),
                   ("Check retries, alarms and timestamps", "راجع")],
        "example": "Label scan retries, and a serial label applied at the test station itself.",
        "example_cue": "لقى حاجتين",
        "script": "عمران راح الـ Gemba, وشاف المحطة الحقيقية. المحطة البطيئة ممكن تكون مشكلة طريقة, أو "
                  "تصميم, أو ماكينة بطيئة, أو انتظار وبس. كل واحدة ليها حل مختلف. راجع إعادات المسح, وأكواد "
                  "الإنذار, وتوقيتات الاختبار. لقى حاجتين. الملصقات كانت مايلة, فالماسح كان بيفوته كتير. "
                  "والعامل كمان كان بيلزق ملصق السيريال, هناك, جوه الدورة. إنتوا كنتوا هتجربوا إيه?",
    },
    {
        "key": "p12", "num": 12, "title": "Improve the Method",
        "points": [("Eliminate, Combine, Rearrange, Simplify", "فكروا بالـ ECRS"),
                   ("Simple, low-cost fixes first", "وبعدين بصوا على"),
                   ("Never skip tests to save time", "بس أبدا ماتقصروش دورة")],
        "example": "A label guide straightens every label. The scanner reads first time.",
        "example_cue": "عمران ضاف",
        "script": "صلحوا الطريقة قبل ما تطلبوا سرعة. فكروا بالـ ECRS. شيل, ودمج, وإعادة ترتيب, وتبسيط. "
                  "وبعدين بصوا على حلول بسيطة ورخيصة, زي الموجهات والمغذيات وفحص الباركود. بس أبدا ماتقصروش "
                  "دورة بإنكم تفوتوا اختبار, أو فحص عزم, أو تحكم الـ ESD. ده مش تحسين. عمران ضاف موجه "
                  "ملصقات صغير. كل ملصق بقى مستقيم, والماسح بيقراه من أول مرة. وملصق السيريال?",
    },
    {
        "key": "p13", "num": 13, "title": "Rebalancing the Line",
        "points": [("Move work to stations with spare time", "انقلوا الشغل"),
                   ("Keep sequence, skills and checks", "راجعوا الترتيب"),
                   ("No new walking or ergonomic risk", "واتأكدوا")],
        "example": "Serial label moved to station A: A 23 s, C 23 s. Every station now sits below TAKT.",
        "example_cue": "عمران نقل ملصق السيريال",
        "script": "بعد كده, وازنوا الخط من جديد. انقلوا الشغل لمحطات عندها وقت فاضي, بس لو آمن. راجعوا "
                  "الترتيب, والعدد, والمهارات, والفحوصات في المحطة الجديدة. واتأكدوا إنكم مابتزودوش مشي أو "
                  "إجهاد أو خطر عيوب. عمران نقل ملصق السيريال للمحطة A. المحطة A بقت تلاتة وعشرين ثانية. "
                  "المحطة C نزلت لتلاتة وعشرين. كل محطة دلوقتي تحت الـ TAKT. هي دي نهاية الحكاية?",
    },
    {
        "key": "p14", "num": 14, "title": "Prove It, Then Standardize",
        "points": [("Trial across shifts and models", "جربوا على ورديات"),
                   ("Compare spread, FPY and output", "قارنوا المدى"),
                   ("Update standard work and train", "حدثوا الشغل القياسي"),
                   ("Escalate drift fast", "حطوا منبه")],
        "example": "Trigger: 3 cycles in a row over TAKT means the team leader checks the station.",
        "example_cue": "منبه عمران",
        "script": "لسه. صباح سريع مابيثبتش حاجة. جربوا على ورديات وموديلات مختلفة. قارنوا المدى, ونسبة "
                  "النجاح من أول مرة, والإنتاج, مش المتوسط بس. لو الجودة ثابتة, حدثوا الشغل القياسي ودربوا "
                  "كل وردية. حطوا منبه, علشان الانحراف يتمسك بسرعة. منبه عمران كان بسيط. تلات دورات ورا بعض "
                  "فوق الـ TAKT, وقائد الفريق يراجع المحطة. مين هيراجع محطتكم?",
    },
    {
        "key": "p15", "num": 15, "title": "Your 30-Day Plan",
        "points": [("Week 1: define and baseline", "في الأسبوع الأول"),
                   ("Week 2: find the bottleneck", "في الأسبوع التاني"),
                   ("Week 3: trial one countermeasure", "في الأسبوع التالت"),
                   ("Week 4: verify, standardize, train", "في الأسبوع الرابع")],
        "example": "Imran's line now meets 150 monitors an hour, with first pass yield unchanged.",
        "example_cue": "خط عمران دلوقتي",
        "script": "دلوقتي دوركم. دي خطة بسيطة لتلاتين يوم. في الأسبوع الأول, حددوا حدود محطة واحدة, وقيسوا "
                  "عشر دورات على الأقل. في الأسبوع التاني, لاقوا عنق الزجاجة وأسبابه. في الأسبوع التالت, "
                  "جربوا حل واحد. في الأسبوع الرابع, اتأكدوا منه, وحدثوا الـ SOP, ودربوا. خط عمران دلوقتي "
                  "بيحقق مية وخمسين في الساعة, ونسبة النجاح من أول مرة ماتغيرتش. هتقيسوا أنهي محطة الأول?",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Unit to unit", "icon": "sequence", "with": 0},
        {"label": "Defined boundary", "icon": "pin", "with": 1},
        {"label": "Stated conditions", "icon": "clipboard", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "21 s", "sub": "The report", "icon": "clipboard", "with": "example"},
            {"label": "28 s", "sub": "Imran's stopwatch", "icon": "clock", "with": "example"}]}},
    "p02": {"type": "icons", "items": [
        {"label": "Manual", "sub": "Hands-on work", "icon": "hand", "with": 0},
        {"label": "Machine", "sub": "Test, dispense, cure", "icon": "gear", "with": 1},
        {"label": "Station cycle", "sub": "Real repeat interval", "icon": "clock", "tone": "good", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Old standard times", "sub": "21 seconds", "icon": "clipboard", "with": "example"},
            {"label": "Unit to unit", "sub": "28 seconds", "icon": "sequence", "tone": "good", "with": "example"}]}},
    "p03": {"type": "icons", "items": [
        {"label": "Cycle time", "sub": "How often you finish", "icon": "clock", "with": 0},
        {"label": "TAKT", "sub": "Pace demand needs", "icon": "wave", "with": 1},
        {"label": "Lead time", "sub": "Order to finish", "icon": "calendar", "with": 2},
        {"label": "UPH", "sub": "Good units per hour", "icon": "count", "with": 3}],
        "then": {"type": "stat", "value": 150, "icon": "count", "label": "monitors an hour needed",
                 "unit": "TAKT 24 seconds", "with": "example"}},
    "p04": {"type": "ladder", "top": "SHORTFALL", "bottom": "HEADROOM", "items": [
        {"label": "Above TAKT", "icon": "warning", "tone": "bad", "with": 0},
        {"label": "Equal to TAKT", "icon": "scale", "with": 1},
        {"label": "Below TAKT", "icon": "check", "tone": "good", "with": 2}],
        "then": {"type": "bars", "label": "TAKT", "value": 24, "suffix": " s", "with": "example", "items": [
            {"label": "Station C", "value": 28, "tone": "bad", "with": "example"}]}},
    "p05": {"type": "flow", "items": [
        {"label": "Purpose and station", "icon": "pin", "with": 0},
        {"label": "Conditions", "icon": "clipboard", "with": 1},
        {"label": "Normal cycles only", "icon": "clock", "with": 2},
        {"label": "Explain to operator", "icon": "person", "tone": "good", "with": 3}]},
    "p06": {"type": "bars", "label": "", "note": "Station C elements: 28 s in total", "with": "example", "items": [
        {"label": "Load", "value": 4, "with": "example"},
        {"label": "Scan", "value": 3, "with": "example"},
        {"label": "Test", "value": 13, "with": "example"},
        {"label": "Serial label", "value": 4, "with": "example"},
        {"label": "Unload", "value": 3, "with": "example"},
        {"label": "Wait", "value": 1, "tone": "bad", "with": "example"}]},
    "p07": {"type": "bars", "label": "", "note": "Ten cycles timed at station C (seconds)", "items": [
        {"label": "Fastest", "value": 26, "tone": "good", "with": 1},
        {"label": "Average", "value": 28, "with": 1},
        {"label": "Slowest", "value": 32, "tone": "bad", "with": "example"}]},
    "p08": {"type": "compare", "before": {"label": "Station C", "value": 129}, "after": {"label": "Demand", "value": 150},
            "unit": "monitors an hour", "note": "3,600 ÷ 28 ≈ 129", "with": 1},
    "p09": {"type": "icons", "items": [
        {"label": "Averages hide", "icon": "search", "tone": "bad", "with": 0},
        {"label": "Time order", "icon": "chartUp", "with": 1},
        {"label": "Keep long cycles", "icon": "lock", "with": 2},
        {"label": "Spread, % over TAKT", "icon": "scale", "with": 3}],
        "then": {"type": "stat", "value": 3, "suffix": " / 10", "icon": "clock", "label": "cycles at 30 seconds or more",
                 "unit": "station C", "with": "example"}},
    "p10": {"type": "bars", "label": "TAKT", "value": 24, "suffix": " s", "with": "example", "items": [
        {"label": "A", "value": 19, "with": "example"},
        {"label": "B", "value": 22, "with": "example"},
        {"label": "C", "value": 28, "tone": "bad", "with": "example"},
        {"label": "D", "value": 21, "with": "example"}]},
    "p11": {"type": "icons", "items": [
        {"label": "Method", "icon": "clipboard", "with": 1},
        {"label": "Design", "icon": "shape", "with": 1},
        {"label": "Machine", "icon": "gear", "with": 1},
        {"label": "Waiting", "icon": "clock", "with": 1}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Labels at an angle", "icon": "label", "tone": "bad", "with": "example"},
            {"label": "Scan retries", "icon": "barcode", "tone": "bad", "with": "example"},
            {"label": "Serial label inside the cycle", "icon": "sticker", "tone": "bad", "with": "example"}]}},
    "p12": {"type": "steps", "items": [
        {"label": "Eliminate", "with": 0}, {"label": "Combine", "with": 0},
        {"label": "Rearrange", "with": 0}, {"label": "Simplify", "with": 0}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Before", "sub": "Labels at an angle, scan retries", "icon": "barcode", "tone": "bad", "with": "example"},
            {"label": "Label guide", "sub": "Reads first time", "icon": "check", "tone": "good", "with": "example"}]}},
    "p13": {"type": "bars", "label": "TAKT", "value": 24, "suffix": " s", "with": "example", "items": [
        {"label": "A", "value": 23, "with": "example"},
        {"label": "B", "value": 22, "with": "example"},
        {"label": "C", "value": 23, "tone": "good", "with": "example"},
        {"label": "D", "value": 21, "with": "example"}]},
    "p14": {"type": "flow", "items": [
        {"label": "Trial: shifts, models", "icon": "calendar", "with": 0},
        {"label": "Spread, FPY, output", "icon": "chartUp", "with": 1},
        {"label": "Standard work, training", "icon": "clipboard", "with": 2},
        {"label": "Trigger: 3 over TAKT", "icon": "warning", "tone": "good", "with": "example"}]},
    "p15": {"type": "timeline", "items": [
        {"label": "Define and baseline", "sub": "Week 1", "icon": "clock", "with": 0},
        {"label": "Bottleneck", "sub": "Week 2", "icon": "search", "with": 1},
        {"label": "Trial", "sub": "Week 3", "icon": "wrench", "with": 2},
        {"label": "Standardize", "sub": "Week 4", "icon": "check", "tone": "good", "with": 3}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "A station's cycle time is 30 seconds. What is its theoretical output per hour?",
        "options": ["90 units", "120 units", "180 units"],
        "correct": 1,
        "explanation": "Hourly output = 3,600 ÷ cycle time = 3,600 ÷ 30 = 120 units an hour, before any losses.",
        "q_script": "سؤال سريع. زمن دورة محطة تلاتين ثانية. إنتاجها النظري في الساعة كام? خدوا كام ثانية.",
        "a_script": "مية وعشرين. اقسموا ثواني الساعة على زمن الدورة, وافتكروا, ده قبل أي خساير.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "After a change, a station's cycle time drops from 28 to 22 seconds, but first pass yield "
                    "falls. What now?",
        "options": ["Standardize it: the station is faster",
                    "Hold the change and find why quality dropped",
                    "Add a final inspector to catch the defects"],
        "correct": 1,
        "explanation": "A faster cycle that makes more defects isn't an improvement. Hold the change, find why "
                       "yield fell, and only standardize once quality holds.",
        "q_script": "سؤال كمان, وده موقف. بعد تغيير, محطة بقت أسرع بست ثواني. بس نسبة النجاح من أول مرة نزلت. "
                    "الفريق يعمل إيه? فكروا شوية.",
        "a_script": "وقفوا التغيير, واعرفوا الجودة نزلت ليه. دورة أسرع بتعمل عيوب أكتر مش تحسين خالص.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
