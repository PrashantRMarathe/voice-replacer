"""uniform_production in Egyptian Arabic, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Egyptian Arabic neural female voice (ar-EG-SalmaNeural).

  bash tools/build_hindi.sh uniform_production_arz --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "up_arz"
NAME = "uniform_production_arz"
LANG = "arz"
VOICE = "ar-EG-SalmaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Egyptian Arabic script for the voice. Longest first.
SPOKEN = {
    "Heijunka": "هيجونكا",
    "Kanban": "كانبان",
    "Mura": "مورا",
    "Muri": "موري",
    "Muda": "مودا",
    "TAKT": "تاكت",
    "EPEI": "إي بي إي آي",
    "SMED": "سميد",
    "WIP": "دبليو آي بي",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "الاتنين, تلات تلاف موبايل. التلات, تقريبًا ولا حاجة. ويوم الأربع, طاولة الاختبار غرقانة "
    "وفاتورة الأوفرتايم بتزيد. مر عليكم ده? في الدرس ده هتتعلموا الإنتاج المنتظم. هتشوفوا "
    "إزاي توزنوا الكمية والتشكيلة, علشان خطكم يمشي بإيقاع ثابت يقدر عليه. هنتابع كافيا, مخططة "
    "إنتاج في مصنع إلكترونيات, وهي بتهدّي جدول متلخبط قوي."
)
OUTRO_SCRIPT = (
    "يبقى, تلات حاجات افتكروها. سووا الكمية والتشكيلة على الطلب الحقيقي. راجعوا الاختناقات "
    "والتغييرات قبل ما تثقوا في نمط. وخلوا الخطة باينة, بقواعد واضحة للتغيير. ودي مهمتكم "
    "الأسبوع ده. لاقوا منتج بتعملوه في دفعة كبيرة, وارسموا نمط أصغر بيتكرر. شغل عظيم إنكم "
    "خلصتوا الدرس. الجاي, هترسموا سلسلة القيمة كلها."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "دي الفكرة الأساسية",
        "points": [("Leveling — Heijunka", "الإنتاج المنتظم يعني التسوية"),
                   ("Smooth volume and mix", "بتسوّوا الكمية"),
                   ("A steady release pattern", "الطلبات المتلخبطة"),
                   ("Match real demand, not equal amounts", "بس التسوية مش معناها")],
        "example": "Kavya's plant builds phones, boxes and audio devices — in small, repeating sequences, "
                   "not all phones first.",
        "example_cue": "مصنع كافيا بيعمل",
        "script": "دي الفكرة الأساسية. الإنتاج المنتظم يعني التسوية. اللين بيسميها Heijunka. بتسوّوا الكمية "
                  "والتشكيلة اللي بتصنعوها, على فترة محددة. الطلبات المتلخبطة تبقى نمط إطلاق ثابت خطكم يقدر "
                  "يحققه. بس التسوية مش معناها كميات متساوية من كل حاجة. معناها التشكيلة والمعدل يطابقوا "
                  "الطلب الحقيقي. مصنع كافيا بيعمل موبايلات وريسيفرات وأجهزة صوت. بدل الموبايلات كلها "
                  "الأول, بتخطط تسلسلات صغيرة بتتكرر. ليه ده مهم?",
    },
    {
        "key": "p02", "num": 2, "title": "Why Leveling Matters",
        "points": [("Demand never arrives evenly", "الطلب نادرًا ما بييجي"),
                   ("Chasing spikes: overtime, stock, shaky quality", "لو جريتوا ورا كل قفزة"),
                   ("Leveling smooths within a planning window", "التسوية بتنعّم الإطلاق"),
                   ("You still need some buffer", "ولسه هتحتاجوا مخزون أمان")],
        "example": "A big phone order landed on Monday. Kavya spread it across the week, as the delivery "
                   "date allowed.",
        "example_cue": "الأسبوع اللي فات, طلب موبايلات كبير",
        "script": "الطلب نادرًا ما بييجي منتظم. لو جريتوا ورا كل قفزة, هيجيلكم أوفرتايم, وأكوام مخزون جاهز, "
                  "وموردين مستعجلين, وجودة مهزوزة. التسوية بتنعّم الإطلاق في فترة تخطيط متفق عليها. مش "
                  "هتلغي تقلب الطلب, ولسه هتحتاجوا مخزون أمان. الأسبوع اللي فات, طلب موبايلات كبير وصل "
                  "الاتنين. كافيا ماعملتهوش كله يومها. وزعته على الأسبوع, لأن ميعاد التسليم سامح. طب إيه "
                  "اللي بيبوظ لما الشغل مش منتظم?",
    },
    {
        "key": "p03", "num": 3, "title": "Mura, Muri & Muda",
        "points": [("Mura: unevenness", "Mura يعني عدم انتظام"),
                   ("Muri: overburden", "Muri يعني حمل زيادة"),
                   ("Muda: waste", "Muda يعني هدر")],
        "example": "Tester handles ~2,000 units a day; assembly released over 3,000 for test in one day — a "
                   "queue piled up.",
        "example_cue": "جهاز الاختبار الوظيفي عند كافيا",
        "script": "اللين عنده تلات مشاكل مترابطة. Mura يعني عدم انتظام. Muri يعني حمل زيادة. Muda يعني هدر. "
                  "والربط كده. الإطلاق المتلخبط بيعمل ذروات. والذروات بتضغط الناس والمكن. والحمل ده بيجيب "
                  "عيوب وانتظار ومخزون زيادة. جهاز الاختبار الوظيفي عند كافيا بيعدي حوالي ألفين يوميًا. "
                  "الشهر اللي فات, التجميع بعت للاختبار فوق تلات تلاف في يوم. التجميع حقق خطته, بس الاختبار "
                  "اتزحم. شايفين السلسلة دي عندكم?",
    },
    {
        "key": "p04", "num": 4, "title": "Volume Leveling",
        "points": [("Spread output across a horizon", "تسوية الكمية بتوزع"),
                   ("Net demand = demand + end stock − stock", "الأول, احسبوا صافي الطلب"),
                   ("Divide by production days", "بعدين اقسموا على أيام الإنتاج"),
                   ("Check materials, yield, uptime, staff", "راجعوا الخامات")],
        "example": "30,000 units of net need over 5 days = a steady 6,000 good units a day.",
        "example_cue": "صافي احتياج كافيا",
        "script": "ابدأوا بالكمية. تسوية الكمية بتوزع الإنتاج المخطط على مدى معقول. الأول, احسبوا صافي "
                  "الطلب. يعني طلب العميل, زائد مخزون آخر الفترة, ناقص المخزون الصالح الموجود. بعدين اقسموا "
                  "على أيام الإنتاج المتاحة. صافي احتياج كافيا الأسبوع ده تلاتين ألف وحدة, في خمس أيام. "
                  "يعني ستة آلاف سليمة يوميًا بثبات. بس خطكم يقدر على ده? راجعوا الخامات والعائد والجاهزية "
                  "والعمالة الأول.",
    },
    {
        "key": "p05", "num": 5, "title": "Mix Leveling",
        "points": [("Small repeating patterns that follow demand", "تسوية التشكيلة بتكرر"),
                   ("Ratio from demand", "يعني نسبة تلاتة, اتنين, واحد"),
                   ("Check changeovers, fixtures, parts", "لازم تراجعوا التغييرات")],
        "example": "3,000 phones, 2,000 boxes, 1,000 audio → 3 : 2 : 1 → Phone–Box–Phone–Audio–Box–Phone.",
        "example_cue": "كافيا محتاجة تلات تلاف",
        "script": "ودلوقتي التشكيلة. تسوية التشكيلة بتكرر منتجاتكم في أنماط صغيرة حسب الطلب, بدل دفعة كبيرة "
                  "لكل منتج. كافيا محتاجة تلات تلاف موبايل, وألفين ريسيفر, وألف جهاز صوت. يعني نسبة تلاتة, "
                  "اتنين, واحد. فنمط ست وحدات ممكن يبقى موبايل, ريسيفر, موبايل, صوت, ريسيفر, موبايل. بس فيه "
                  "مشكلة. نمط حلو على الورق مش شرط يتعمل. لازم تراجعوا التغييرات والتجهيزات والقطع الأول. "
                  "طب النمط يمشي بأي سرعة?",
    },
    {
        "key": "p06", "num": 6, "title": "TAKT Time & Pitch",
        "points": [("TAKT: the pace the customer demands", "الـ TAKT هو الإيقاع"),
                   ("Net time ÷ good units required", "اقسموا الوقت المتاح الصافي"),
                   ("Pitch: time to release one batch", "البيتش هو وقت"),
                   ("Average TAKT ≠ every model keeps up", "متوسط الـ TAKT مايثبتش")],
        "example": "A unit every 4.2 seconds → a 100-unit pitch of 7 minutes.",
        "example_cue": "وردية كافيا محتاجة",
        "script": "هنا ييجي الـ TAKT. الـ TAKT هو الإيقاع اللي عميلكم طالبه. اقسموا الوقت المتاح الصافي على "
                  "الوحدات السليمة المطلوبة. والتسوية بتحدد ترتيب الإطلاق العملي على الإيقاع ده. البيتش هو "
                  "وقت إطلاق دفعة, غالبًا مية وحدة. وردية كافيا محتاجة وحدة كل أربعة فاصل اتنين ثانية. يعني "
                  "بيتش المية سبع دقايق. بس حاسبوا. متوسط الـ TAKT مايثبتش إن كل موديل يلحق. إزاي توروا "
                  "الخطة لناس الخط?",
    },
    {
        "key": "p07", "num": 7, "title": "The Leveling Box",
        "points": [("A visual schedule", "ده جدول مرئي"),
                   ("Time slots across, products down", "خانات الوقت ماشية"),
                   ("Cards: what to release, how many", "الكروت في كل خانة"),
                   ("Misses and shortages visible", "الخانات اللي فاتت")],
        "example": "Every 30 minutes Kavya's board releases the next lot; kits are prepared in that order.",
        "example_cue": "كل تلاتين دقيقة",
        "script": "بصندوق تسوية. ده جدول مرئي. خانات الوقت ماشية في العواميد, والمنتجات نازلة في الصفوف. "
                  "الكروت في كل خانة بتقول تطلقوا إيه, وكام. كل تلاتين دقيقة, لوحة كافيا بتطلق الدفعة اللي "
                  "بعدها. الكيتات بتتجهز بالترتيب ده, مش على المزاج. الخانات اللي فاتت والنواقص بتبان من "
                  "أول نظرة. وده اختبار سريع لخطكم. العامل يقدر يشوف الإطلاق الجاي, ويكلم مين, من غير ما "
                  "يسأل حد?",
    },
    {
        "key": "p08", "num": 8, "title": "EPEI & Changeover",
        "points": [("Small patterns = more changeovers", "الأنماط الصغيرة يعني"),
                   ("EPEI: every part every interval", "الـ EPEI بيقيس"),
                   ("SMED: setup outside stopped time", "علشان كده الـ SMED مهم")],
        "example": "6 daily changeovers: 20 → 8 minutes = 72 minutes back every day.",
        "example_cue": "الست تغييرات اليومية",
        "script": "الأنماط الصغيرة يعني تغييرات أكتر. الـ EPEI بيقيس بتعملوا كل قطعة كل قد إيه. معناه كل "
                  "قطعة كل فترة. كافيا بتعمل كل عيلة مرة يوميًا, فالـ EPEI بتاعها يوم. مرتين في الوردية "
                  "استجابة أسرع, بس ضعف التغييرات. علشان كده الـ SMED مهم. بتطلّعوا التجهيز برة وقت الوقفة. "
                  "الست تغييرات اليومية عند كافيا نزلت من عشرين دقيقة لتمانية. يعني اتنين وسبعين دقيقة "
                  "راجعة يوميًا. خطكم بيضيع وقت فين?",
    },
    {
        "key": "p09", "num": 9, "title": "Bottlenecks & Mixed Models",
        "points": [("Leveling can't beat a capacity limit", "التسوية ماتقدرش تتغلب"),
                   ("Load stations from the actual mix", "لازم تحمّلوا كل محطة"),
                   ("Don't block the slowest model", "ولو جدولت أبطأ موديل")],
        "example": "40% of units need a 12-second test = about 340 tests/hour vs one tester's ~300. Add a "
                   "second tester.",
        "example_cue": "أربعين في المية من الوحدات",
        "script": "حقيقة صعبة. التسوية ماتقدرش تتغلب على حد طاقة حقيقي. لازم تحمّلوا كل محطة من التشكيلة "
                  "الفعلية, مش المتوسط. كافيا راجعت منطقة الاختبار. أربعين في المية من الوحدات محتاجة "
                  "اختبار اتناشر ثانية. يعني حوالي تلتمية وأربعين اختبار في الساعة. جهاز واحد بيدي حوالي "
                  "تلتمية, قبل الخسائر كمان. فمحتاجة جهاز تاني, أيًا كان التسلسل. ولو جدولت أبطأ موديل في "
                  "بلوك طويل, الجهاز يغرق. تعرفوا أبطأ موديل عندكم?",
    },
    {
        "key": "p10", "num": 10, "title": "Kanban & WIP Control",
        "points": [("Kanban: what to replenish, when", "إشارات الـ Kanban بتقول"),
                   ("Standard containers, first-in, first-out lanes", "العلب القياسية"),
                   ("WIP limits stop overproduction", "حدود الـ WIP بتمنع"),
                   ("Kitting matched to pitch and mix", "خلوا إيقاع الكيتات")],
        "example": "A set-top box kit was short — the team logged it and followed the approved reschedule "
                   "rule.",
        "example_cue": "التلات اللي فات",
        "script": "الجدول المتسوي محتاج خامات ثابتة. إشارات الـ Kanban بتقول للمخازن تعوض إيه وإمتى. العلب "
                  "القياسية وحارات أول داخل أول خارج بتمنع الخط يجوع. حدود الـ WIP بتمنع اللي قبل من "
                  "الإنتاج الزيادة. خلوا إيقاع الكيتات ماشي مع البيتش والتشكيلة. التلات اللي فات, كيت "
                  "ريسيفر كان ناقص. فريق كافيا ماغيرش القطعة في السر. سجلوه, وطبقوا قاعدة إعادة الجدولة "
                  "المعتمدة. وفريقكم هيعمل إيه?",
    },
    {
        "key": "p11", "num": 11, "title": "Handling Demand Changes",
        "points": [("A frozen near-term window", "فمحتاجين مدى تخطيط"),
                   ("Floor rescheduling causes chaos", "إعادة الجدولة على طول"),
                   ("Decide who approves changes", "حددوا مين يوافق")],
        "example": "500 audio devices wanted early: Kavya checked due dates, stock, parts and test capacity "
                   "first.",
        "example_cue": "في يوم الصبح, عميل",
        "script": "الطلب هيفضل يتغير. فمحتاجين مدى تخطيط, وفترة قريبة متجمدة أو متحكم فيها كويس. إعادة "
                  "الجدولة على طول في الأرضية بتعمل فوضى. حددوا مين يوافق على تغيير التسلسل, وليه. في يوم "
                  "الصبح, عميل طلب خمسمية جهاز صوت بدري. كافيا مانطّتش الطابور وخلاص. راجعت مواعيد التسليم "
                  "والمخزون الجاهز والمكونات وطاقة الاختبار الأول. بعدين غيرت خانات الإطلاق الجاية. مين "
                  "بيوافق على التغييرات في خطكم?",
    },
    {
        "key": "p12", "num": 12, "title": "Leveling KPIs",
        "points": [("Track output and stability together", "تابعوا الإنتاج والاستقرار"),
                   ("الالتزام بالجدول", "الالتزام بالجدول بيقارن"),
                   ("WIP days", "أيام الـ WIP بتوري"),
                   ("Plus FPY, downtime, overtime", "ضيفوا العائد")],
        "example": "95% of scheduled units done. 12,000 units of WIP = 2 days of output.",
        "example_cue": "خط كافيا خلص",
        "script": "إزاي تعرفوا إن التسوية شغالة? تابعوا الإنتاج والاستقرار مع بعض. الالتزام بالجدول بيقارن "
                  "اللي خلص باللي اتخطط. خط كافيا خلص خمسة وتسعين في المية من المجدول. أيام الـ WIP بتوري "
                  "الشغل بيستنى قد إيه. الاتناشر ألف WIP عندها يعني يومين إنتاج. ضيفوا العائد من أول مرة, "
                  "والأعطال, والأوفرتايم. وإلا ممكن تحسنوا الالتزام وتأذوا الجودة في السر. فريقكم بيراجع "
                  "أنهي أرقام يوميًا?",
    },
    {
        "key": "p13", "num": 13, "title": "Case Study: Shared Line",
        "points": [("Mix 3 : 2 : 1, TAKT 4.2 s", "التشكيلة تلاتة"),
                   ("60-unit pattern: 30 · 20 · 10", "بتجرب نمط من ستين وحدة"),
                   ("Check routing, tooling, test limits", "بس الأول بتراجع"),
                   ("Faster changeovers, no shortcuts", "سرّعت التغييرات")],
        "example": "One pattern about every four minutes in theory — but her setups were too slow for that "
                   "pace.",
        "example_cue": "نظريًا, ده نمط",
        "script": "يلا نجمعها على خط كافيا المشترك. التشكيلة تلاتة لاتنين لواحد. متوسط الـ TAKT أربعة فاصل "
                  "اتنين ثانية. بتجرب نمط من ستين وحدة. تلاتين موبايل, وعشرين ريسيفر, وعشرة أجهزة صوت. "
                  "نظريًا, ده نمط كل أربع دقايق تقريبًا. بس الأول بتراجع المسار, والعدد المشتركة, وحدود "
                  "اختبار كل منتج. طلع التجهيز عندها بطيء على السرعة دي. طب عملت إيه? سرّعت التغييرات, بدل "
                  "ما تفرض اختصارات مش آمنة. وإنتوا?",
    },
    {
        "key": "p14", "num": 14, "title": "Common Mistakes",
        "points": [("التسوية على الوقت الإجمالي", "التسوية على الوقت الإجمالي"),
                   ("Equal quantities for an unequal mix", "فرض كميات متساوية"),
                   ("More output than the line can make", "جدولة إنتاج سليم"),
                   ("Skipping first-off checks to catch up", "وأبدًا ماتفوتوش فحص أول قطعة")],
        "example": "Firmware testers down while the board called for boxes: more WIP only moves the "
                   "bottleneck. Escalate.",
        "example_cue": "في يوم, لوحة كافيا",
        "script": "الخطة ممكن تبان متسوية على الورق والأرضية فوضى. خلوا بالكم من الأخطاء دي. التسوية على "
                  "الوقت الإجمالي, وتجاهل البريكات والخسائر. فرض كميات متساوية وتشكيلة عميلكم مش متساوية. "
                  "جدولة إنتاج سليم أكتر من طاقة خطكم الحقيقية. في يوم, لوحة كافيا طلبت ريسيفرات, بس أجهزة "
                  "اختبار الفيرموير كانت واقفة. شغل زيادة كان هينقل الاختناق بس. فصعّدت وحدّثت الخطة. "
                  "وأبدًا ماتفوتوش فحص أول قطعة علشان تلحقوا.",
    },
    {
        "key": "p15", "num": 15, "title": "90-Day Roadmap",
        "points": [("One family, one horizon", "ابدأوا صغير"),
                   ("Days 1–30: demand, mix, TAKT, setups", "في أول تلاتين يوم"),
                   ("Days 31–60: pilot board, kitting, changeovers", "في التلاتين التانية"),
                   ("Days 61–90: verify, standardize, expand", "في آخر تلاتين")],
        "example": "Planning sets releases, Production builds, Engineering checks capacity, Quality protects "
                   "controls, Materials keeps kits ready.",
        "example_cue": "التخطيط يحدد الإطلاق",
        "script": "ابدأوا صغير, بعيلة منتجات ومدى تخطيط واحد. في أول تلاتين يوم, ارسموا الطلب والتشكيلة "
                  "والـ TAKT والاختناقات والتجهيزات. في التلاتين التانية, جربوا لوحة التسوية وإيقاع الكيتات "
                  "وتغييرات أسرع. في آخر تلاتين, أكدوا العائد والالتزام والتسليم. بعدين وحّدوا ووسّعوا. لكل "
                  "واحد دور واضح. التخطيط يحدد الإطلاق, والإنتاج يصنع, والهندسة تراجع الطاقة. الجودة تحمي "
                  "الضوابط, والخامات تجهز الكيتات. مين هيمسك تجربتكم?",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "versus", "items": [
        {"label": "All phones first", "sub": "Then boxes, then audio", "icon": "stack", "with": 1},
        {"label": "Small repeating sequences", "sub": "Matched to real demand", "icon": "sequence", "with": "example"}]},
    "p02": {"type": "icons", "items": [
        {"label": "Demand is uneven", "icon": "wave"}, {"label": "Chasing spikes", "sub": "Overtime, stock", "icon": "clock", "tone": "bad"},
        {"label": "Level the releases", "icon": "sequence"}, {"label": "Some buffer", "icon": "box"}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Build it all Monday", "sub": "Overtime, rushed test", "icon": "stack"},
            {"label": "Spread across the week", "sub": "Due date allowed it", "icon": "calendar"}]}},
    "p03": {"type": "flow", "items": [
        {"label": "Mura", "sub": "Uneven releases make peaks", "icon": "wave", "tone": "bad", "with": 0},
        {"label": "Muri", "sub": "Peaks overload people, machines", "icon": "weight", "tone": "bad", "with": 1},
        {"label": "Muda", "sub": "Defects, waiting, inventory", "icon": "trash", "tone": "bad", "with": 2}],
        "then": {"type": "bars", "label": "", "note": "A queue piles up at test", "unit": "units in one day", "with": "example", "items": [
            {"label": "Tester can do", "value": 2000, "tone": "good", "with": "example"},
            {"label": "Released", "value": 3200, "tone": "bad", "with": "example"}]}},
    "p04": {"type": "icons", "items": [
        {"label": "A sensible horizon", "icon": "calendar"}, {"label": "Net demand", "icon": "count"},
        {"label": "÷ production days", "icon": "sequence"}, {"label": "Check it can hold", "icon": "search"}],
        "then": {"type": "stat", "value": 6000, "icon": "chartUp", "label": "good units a day, every day",
                 "unit": "30,000 units of net need ÷ 5 days", "with": "example"}},
    "p05": {"type": "steps", "items": [
        {"label": "Phone", "sub": "P", "with": "example"}, {"label": "Box", "sub": "B", "with": "example"},
        {"label": "Phone", "sub": "P", "with": "example"}, {"label": "Audio", "sub": "A", "with": "example"},
        {"label": "Box", "sub": "B", "with": "example"}, {"label": "Phone", "sub": "P", "with": "example"}]},
    "p06": {"type": "icons", "items": [
        {"label": "TAKT", "sub": "The customer's pace", "icon": "clock", "with": 0},
        {"label": "Net time ÷ good units", "icon": "count", "with": 1},
        {"label": "Pitch", "sub": "Time to release one batch", "icon": "box", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "One unit every 4.2 s", "icon": "clock", "with": "example"},
            {"label": "× a 100-unit batch", "icon": "box", "with": "example"},
            {"label": "= a 7-minute pitch", "icon": "check", "tone": "good", "with": "example"}]}},
    "p07": {"type": "doc", "items": [
        {"label": "Leveling box · shared line", "icon": "calendar", "with": 0},
        {"label": "08:00  Phone · Box · Phone", "icon": "sequence", "with": 1},
        {"label": "08:30  Audio · Box · Phone", "icon": "sequence", "with": 1},
        {"label": "09:00  Next lot: kits ready", "icon": "box", "with": 2},
        {"label": "Missed slot? Visible at once", "icon": "warning", "with": 3}]},
    "p08": {"type": "icons", "items": [
        {"label": "More changeovers", "icon": "sequence", "with": 0},
        {"label": "EPEI", "sub": "Every part every interval", "icon": "calendar", "with": 1},
        {"label": "SMED", "sub": "Setup outside stopped time", "icon": "wrench", "with": 2}],
        "then": {"type": "compare", "before": {"label": "Before", "value": 20}, "after": {"label": "After SMED", "value": 8},
                 "suffix": " min", "unit": "per changeover, six a day", "note": "72 minutes back every day", "with": "example"}},
    "p09": {"type": "bars", "label": "One tester", "value": 300, "note": "short even before losses: add a second tester", "unit": "tests an hour (40% of units need a 12 s test)", "items": [
        {"label": "Tests needed", "value": 343, "tone": "bad", "with": "example"}]},
    "p10": {"type": "icons", "items": [
        {"label": "Kanban signals", "icon": "label"}, {"label": "FIFO lanes", "icon": "sequence"},
        {"label": "WIP limits", "icon": "stack"}, {"label": "Kitting to the pitch", "icon": "tray"}]},
    "p11": {"type": "icons", "items": [
        {"label": "A frozen window", "icon": "lock", "with": 0},
        {"label": "Floor rescheduling", "sub": "Causes chaos", "icon": "warning", "tone": "bad", "with": 1},
        {"label": "Who approves", "icon": "person", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "500 audio wanted early", "icon": "box", "with": "example"},
            {"label": "Check dates, stock, parts, test", "icon": "search", "with": "example"},
            {"label": "Then change the next slots", "icon": "sequence", "tone": "good", "with": "example"}]}},
    "p12": {"type": "icons", "items": [
        {"label": "Output + stability", "icon": "chartUp"}, {"label": "Schedule adherence", "icon": "check"},
        {"label": "WIP days", "icon": "clock"}, {"label": "FPY, downtime, overtime", "icon": "shield"}],
        "then": {"type": "stat", "value": 95, "suffix": "%", "icon": "check", "label": "of scheduled units completed",
                 "unit": "12,000 units of WIP = 2 days of output", "with": "example"}},
    "p13": {"type": "stat", "value": 4.2, "decimals": 1, "suffix": " s", "icon": "clock", "label": "average TAKT, mix 3 : 2 : 1",
            "unit": "phones : set-top boxes : audio", "with": 0,
            "then": {"type": "bars", "label": "", "note": "One pattern about every 4 minutes", "unit": "units in a 60-unit pattern", "with": 1, "items": [
                {"label": "Phones", "value": 30, "with": 1}, {"label": "Boxes", "value": 20, "with": 1},
                {"label": "Audio", "value": 10, "with": 1}]}},
    "p14": {"type": "icons", "items": [
        {"label": "Gross time", "icon": "clock", "tone": "bad"}, {"label": "Equal quantities", "icon": "scale", "tone": "bad"},
        {"label": "Over-planning", "icon": "stack", "tone": "bad"}, {"label": "Skipping first-off", "icon": "warning", "tone": "bad"}]},
    "p15": {"type": "timeline", "items": [
        {"label": "Demand, mix, TAKT, setups", "sub": "Days 1–30", "icon": "clipboard", "with": 1},
        {"label": "Pilot board, kitting, changeovers", "sub": "31–60", "icon": "calendar", "with": 2},
        {"label": "Verify, standardize, expand", "sub": "61–90", "icon": "chartUp", "with": 3}],
        "then": {"type": "icons", "with": "example", "items": [
            {"label": "Planning", "icon": "calendar", "with": "example"}, {"label": "Production", "icon": "wrench", "with": "example"},
            {"label": "Engineering", "icon": "gear", "with": "example"}, {"label": "Quality", "icon": "shield", "with": "example"},
            {"label": "Materials", "icon": "box", "with": "example"}]}},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p06",
        "question": "Kavya needs 3,000 phones, 2,000 boxes and 1,000 audio devices. Which sequence is "
                    "mix-leveled?",
        "options": ["All phones, then all boxes, then all audio", "Phone–Box–Phone–Audio–Box–Phone, repeated",
                    "One of each product, in turn"],
        "correct": 1,
        "explanation": "The repeating pattern follows the 3 : 2 : 1 demand ratio. Big batches create peaks; "
                       "equal quantities ignore the real mix.",
        "q_script": "سؤال سريع. كافيا محتاجة تلات تلاف موبايل, وألفين ريسيفر, وألف جهاز صوت. أنهي تسلسل متسوي "
                    "التشكيلة? خدوا كام ثانية.",
        "a_script": "النمط المتكرر. موبايل, ريسيفر, موبايل, صوت, ريسيفر, موبايل. ماشي بنسبة الطلب. التساوي "
                    "يتجاهل التشكيلة.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "A customer suddenly wants 500 audio devices early. What should Kavya do FIRST?",
        "options": ["Insert them in the very next slot", "Check due dates, stock, parts and test capacity, then change the slots",
                    "Refuse — the schedule is frozen", "Add overtime and build them all today"],
        "correct": 1,
        "explanation": "Check the impact first, then change the next release slots using the agreed rules. "
                       "Jumping the queue blindly, or refusing outright, both cause trouble.",
        "q_script": "كمان واحد, وده موقف. عميل فجأة عايز خمسمية جهاز صوت بدري. كافيا تعمل إيه الأول? فكروا "
                    "شوية.",
        "a_script": "راجعوا التأثير الأول. مواعيد التسليم والمخزون الجاهز والمكونات وطاقة الاختبار. بعدين "
                    "غيروا الخانات الجاية بالقواعد المتفق عليها. النط عمياني أو الرفض التام, الاتنين غلط.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
