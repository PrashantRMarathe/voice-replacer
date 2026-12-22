"""elimination_of_waste in Egyptian Arabic, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Egyptian Arabic neural female voice (ar-EG-SalmaNeural).

  bash tools/build_hindi.sh elimination_of_waste_arz --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "ew_arz"
NAME = "elimination_of_waste_arz"
LANG = "arz"
VOICE = "ar-EG-SalmaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Egyptian Arabic script for the voice. Longest first.
SPOKEN = {
    "Elimination of Waste": "إليمينيشن أوف ويست",
    "TIMWOODS": "تيم وودز",
    "Pareto": "باريتو",
    "Gemba": "غيمبا",
    "Muda": "مودا",
    "ECRS": "إي سي آر إس",
    "FMEA": "إف إم إي إيه",
    "SOP": "إس أو بي",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "كل شهر, ألف وخمسميت ساوند بار بيرجعوا يتصلحوا. كل واحد تصليحه باتنين وأربعين روبية. محدش "
    "جمعها قبل كده. حصلت معاكم? في الدرس ده هتتعلموا Elimination of Waste. هتشوفوا إزاي "
    "تلاقوا شغل الزبون مش هيدفع تمنه, وتشيلوا سببه, وتثبتوا المكسب. هنتابع ديباك, مدير إنتاج "
    "على خط ساوند بار."
)
OUTRO_SCRIPT = (
    "يبقى تلات حاجات تفتكروها. الهدر أي حاجة الزبون مش هيدفع تمنها, بس عمره ما يكون فحوص "
    "الأمان أو الجودة. لاقوه بالحقايق في الـ Gemba, مش بالآراء. وشيلوا السبب, وبعدين أثبتوا "
    "المكسب وحافظوا عليه. مطلوب منكم الأسبوع ده. امشوا في خطكم تلاتين دقيقة, واكتبوا تلات "
    "أنواع هدر كحقايق. برافو عليكم إنكم خلصتم الدرس. الدرس الجاي هتتعلموا FMEA, تحليل أنماط "
    "الفشل وتأثيراتها."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Waste Really Is",
        "points": [("Uses resources, adds no customer value", "الهدر هو أي نشاط"),
                   ("Not one-time cost cutting", "مش حملة توفير مرة واحدة"),
                   ("Remove the cause, prevent it returning", "تشيلوا سببه الجذري")],
        "example": "Deepak's line: 1,500 soundbars reworked every month.",
        "example_cue": "على خط ديباك",
        "script": "نبدأ بتعريف. الهدر هو أي نشاط بياخد وقت أو مكان أو خامة أو مجهود, ومايزودش قيمة للزبون. "
                  "شيله مش حملة توفير مرة واحدة. بتلاقوا الهدر, تشيلوا سببه الجذري, وتمنعوه يرجع. على خط "
                  "ديباك, ألف وخمسميت ساوند بار اتصلحوا كل شهر. طب إزاي تفرقوا بين القيمة والهدر?",
    },
    {
        "key": "p02", "num": 2, "title": "The Value Test",
        "points": [("Changes the product", "بيغير المنتج"),
                   ("The customer would pay for it", "الزبون هيدفع"),
                   ("Done right, the first time", "ومعمول صح"),
                   ("Else: necessary, or pure waste", "غير كده")],
        "example": "Fitting the speaker: value. Re-fitting it after a rattle: pure waste.",
        "example_cue": "تركيب السماعة",
        "script": "استخدموا اختبار قيمة بسيط. النشاط بيزود قيمة لو تلات حاجات صح. بيغير المنتج. الزبون "
                  "هيدفع تمن التغيير ده. ومعمول صح من أول مرة. غير كده, يا ضروري زي فحص قانوني, يا هدر "
                  "صافي. تركيب السماعة قيمة. إعادة تركيبها بعد خشخشة هدر صافي. كام من يومكم بينجح في "
                  "الاختبار ده?",
    },
    {
        "key": "p03", "num": 3, "title": "Why It Matters",
        "points": [("Faster flow, shorter lead time", "والشغل يمشي أسرع"),
                   ("Fewer defects and less rework", "عيوب أقل"),
                   ("Capacity released, no new spend", "بتوفروا ناس"),
                   ("Ideas from the people doing the work", "وناسكم يستخدموا")],
        "example": "Deepak's target: free capacity for a new model, without adding a shift.",
        "example_cue": "ديباك كان محتاج",
        "script": "ليه نتعب? لأن الهدر بيخبي طاقتكم. شيلوه, والشغل يمشي أسرع, ووقت التسليم يقصر. عيوب أقل "
                  "يعني إعادة شغل ومرتجعات أقل. بتوفروا ناس ومكن ومكان وفلوس, من غير استثمار جديد. وناسكم "
                  "يستخدموا أفكارهم. ديباك كان محتاج مكان لموديل جديد, من غير وردية زيادة. الطاقة الفاضية "
                  "عندكم هتيجي منين?",
    },
    {
        "key": "p04", "num": 4, "title": "Three Guardrails",
        "points": [("Safety and quality checks aren't waste", "ماتسموش فحص أمان"),
                   ("Don't push waste onto someone else", "ماترموش الهدر"),
                   ("People are never the waste", "والناس عمرهم ما كانوا")],
        "example": "The final audio test stays. It protects the customer.",
        "example_cue": "على خط ديباك",
        "script": "قبل ما تبدأوا تقصوا, تلات حدود. ماتسموش فحص أمان أو جودة هدر, إلا لو مراجعة مخاطر وافقت. "
                  "ماترموش الهدر على وردية تانية أو مورد أو زبون. نقله مش شيله. والناس عمرهم ما كانوا "
                  "الهدر. المهارة اللي مش مستخدمة هي الهدر. على خط ديباك, اختبار الصوت الأخير باقي. بيحمي "
                  "كل زبون. طب بندور على أنهي هدر?",
    },
    {
        "key": "p05", "num": 5, "title": "The Eight Wastes",
        "points": [("Transport, inventory, motion, waiting", "النقل, والمخزون"),
                   ("Overproduction, overprocessing", "الإنتاج الزيادة"),
                   ("Defects, unused skills", "العيوب والمهارات المش مستخدمة")],
        "example": "Remember them as TIMWOODS.",
        "example_cue": "افتكروها باسم TIMWOODS",
        "script": "اللين بيقسم الهدر تمن أنواع. هتقابلوها تاني في درس Muda. النقل, والمخزون, والحركة, "
                  "والانتظار. بعدين الإنتاج الزيادة, والتشغيل الزيادة, يعني تعملوا أكتر من اللي الزبون "
                  "محتاجه. وأخيرًا العيوب والمهارات المش مستخدمة. افتكروها باسم TIMWOODS. كل واحد فيهم "
                  "مستخبي في كل خط, حتى خطكم. المهارة مش إنكم تسموها. المهارة إنكم تشوفوها على خطكم. طب "
                  "إزاي تبصوا?",
    },
    {
        "key": "p06", "num": 6, "title": "The Waste Walk",
        "points": [("Go to the gemba during normal work", "روحوا الـ Gemba"),
                   ("Record facts, never blame", "اكتبوا حقايق"),
                   ("Where, what, how long, how often", "سجلوا فين حصل")],
        "example": "Fact: “Four operators waited 12 minutes for missing grilles.” Opinion: “Stores is always "
                   "late.”",
        "example_cue": "قارنوا دول",
        "script": "اعملوا جولة هدر. روحوا الـ Gemba وقت الإنتاج العادي, مش وقت زيارة. اكتبوا حقايق, "
                  "وماتلوموش حد أبدًا. سجلوا فين حصل, أنهي منتج, قد إيه, وكام مرة. راقبوا الناس والقطع "
                  "والورق. قارنوا دول. أربع عمال استنوا اتناشر دقيقة شبكات ناقصة. أو, المخزن دايمًا متأخر. "
                  "الأولى بس بتقولكم تبصوا فين, وحجمها قد إيه. أنهي واحدة تقدروا تصلحوها فعلًا?",
    },
    {
        "key": "p07", "num": 7, "title": "What Deepak Found",
        "points": [("Waiting for late kits", "العمال استنوا"),
                   ("Reaching and walking for tools", "مدوا إيديهم ومشيوا"),
                   ("A duplicate barcode scan", "لنفس الباركود"),
                   ("Rework: buzzing soundbars", "الأكبر")],
        "example": "Rework was the biggest: 1,500 buzzing soundbars a month.",
        "example_cue": "الأكبر",
        "script": "في ساعة, فريق ديباك ملا صفحة. العمال استنوا كيتات وصلت متأخر. مدوا إيديهم ومشيوا للمفكات "
                  "كل دورة. التغليف عمل سكان لنفس الباركود مرتين, في سيستمين مختلفين. بس الأكبر كان إعادة "
                  "الشغل. ألف وخمسميت ساوند بار في الشهر فشلوا في اختبار الزن, ورجعوا لترابيزة التصليح. "
                  "إزاي تقيسوا الوقت اللي قيمة بجد?",
    },
    {
        "key": "p08", "num": 8, "title": "Measure the Flow",
        "points": [("Flow efficiency = value time ÷ lead time", "كفاءة التدفق هي"),
                   ("18 min of value in 240 min", "تمنتاشر دقيقة"),
                   ("Only 7.5% of the time adds value", "سبعة ونص")],
        "example": "A soundbar spends 4 hours in the plant. Only 18 minutes change it.",
        "example_cue": "الساوند بار بيقضي",
        "script": "حطوا عليه رقم. كفاءة التدفق هي وقت القيمة, مقسوم على وقت التسليم كله. الساوند بار بيقضي "
                  "أربع ساعات جوه مصنع ديباك. تمنتاشر دقيقة بس منهم بتغيره فعلًا. يعني كفاءة تدفق سبعة ونص "
                  "في المية. الباقي انتظار أو نقل أو فحص أو تصليح. ماتقلقوش. ده طبيعي في الأول. بس تهاجموا "
                  "أنهي هدر الأول?",
    },
    {
        "key": "p09", "num": 9, "title": "Find the Root Cause",
        "points": [("Pareto: pick the biggest loss", "استخدموا Pareto"),
                   ("Ask why, with evidence", "بعدين اسألوا ليه"),
                   ("Fix the cause, not the symptom", "صلحوا السبب")],
        "example": "Root cause: no fixed route for the speaker wire, so it touched the cone.",
        "example_cue": "السلك مالوش مسار ثابت",
        "script": "استخدموا Pareto, واختاروا أكبر خسارة الأول. عند ديباك, كانت إعادة الشغل. بعدين اسألوا "
                  "ليه, بالدليل. ليه الساوند بار بيزن? سلك السماعة لمس الكون. ليه? السلك مالوش مسار ثابت, "
                  "فكل عامل حطه بطريقة. ده سبب في العملية, مش شخص مهمل. صلحوا السبب, مش العرض. طب تختاروا "
                  "أنهي إجراء?",
    },
    {
        "key": "p10", "num": 10, "title": "Countermeasures: ECRS",
        "points": [("Eliminate the unnecessary", "شيلوا اللي مش لازم"),
                   ("Combine tasks or checks", "ادمجوا المهام"),
                   ("Rearrange sequence or layout", "رتبوا التسلسل"),
                   ("Simplify what's left", "بسطوا الباقي")],
        "example": "A wire-routing clip, kit carts at the line, one scan instead of two.",
        "example_cue": "فريق ديباك اختار",
        "script": "فكروا بـ ECRS. شيلوا اللي مش لازم. ادمجوا المهام أو الفحوص اللي مكانها مع بعض. رتبوا "
                  "التسلسل أو المكان. بسطوا الباقي, وخلوه مرئي. فريق ديباك اختار تلات تغييرات. كليب صغير "
                  "بيمشي سلك السماعة في اتجاه واحد. عربيات كيتات بتوصل الخط كل ساعة. وسكان واحد في التغليف "
                  "بدل اتنين. أنهي حرف من ECRS يناسب كل واحد?",
    },
    {
        "key": "p11", "num": 11, "title": "The Cost of Defects",
        "points": [("Internal: scrap, rework, retest", "الأعطال الداخلية"),
                   ("External: returns, warranty, freight", "الأعطال الخارجية"),
                   ("Every repair hides more waste", "وكل تصليح")],
        "example": "Rework: ₹42 per soundbar, 1,500 a month.",
        "example_cue": "كل إعادة شغل",
        "script": "العيوب أغلى هدر. الأعطال الداخلية يعني خردة, وإعادة شغل, وإعادة اختبار, وخطوط واقفة. "
                  "الأعطال الخارجية يعني مرتجعات, وضمان, وشحن مستعجل. وكل تصليح بيخبي هدر أكتر, زي نقل "
                  "وانتظار وورق. الساوند بار اللي بيزن اتفتح, واتعدل سلكه, واتختبر, واتسجل تاني. كل إعادة "
                  "شغل عند ديباك باتنين وأربعين روبية. مع ألف وخمسميت في الشهر, بتكبر بسرعة. طب الكليب نفع?",
    },
    {
        "key": "p12", "num": 12, "title": "The Results",
        "points": [("Rework: 1,500 down to 300 a month", "إعادة الشغل نزلت"),
                   ("First pass yield up to 99%", "نسبة النجاح من أول مرة"),
                   ("Reaching for tools: 22 s down to 13 s", "مد الإيد للعدة")],
        "example": "Same people, same shift. Room for the new model.",
        "example_cue": "نفس الناس",
        "script": "نفع, بعد تجربة أربع أسابيع. إعادة الشغل نزلت من ألف وخمسميت لتلتمية ساوند بار في الشهر. "
                  "نسبة النجاح من أول مرة طلعت تسعة وتسعين في المية. بالعربيات والعدة قريبة, مد الإيد للعدة "
                  "نزل من اتنين وعشرين ثانية لتلتاشر في الدورة. نفس الناس, نفس الوردية, ودلوقتي فيه مكان "
                  "للموديل الجديد. بس كان يسوى كام فلوس?",
    },
    {
        "key": "p13", "num": 13, "title": "Proving the Money",
        "points": [("Savings = avoided cost − cost of the fix", "التوفير هو"),
                   ("Separate hard savings from capacity", "افصلوا التوفير الفعلي"),
                   ("Finance confirms the numbers", "والمالية لازم تأكد")],
        "example": "1,200 fewer reworks × ₹42 × 12 months ≈ ₹6 lakh. Minus ₹1.2 lakh for the fix: ≈ ₹4.8 "
                   "lakh net.",
        "example_cue": "ألف ومتين إعادة شغل",
        "script": "التوفير هو التكلفة اللي اتجنبتوها, ناقص تكلفة الحل. ألف ومتين إعادة شغل أقل في الشهر, "
                  "باتنين وأربعين روبية, على سنة. حوالي ست لاخ روبية. الكليبات والعربيات وتغيير السيستم "
                  "كلفوا حوالي واحد فاصلة اتنين لاخ. فصافي مكسب أول سنة حوالي أربعة فاصلة تمانية لاخ. "
                  "افصلوا التوفير الفعلي عن الطاقة المتحررة. والمالية لازم تأكد الأرقام. إزاي تخلوه يثبت?",
    },
    {
        "key": "p14", "num": 14, "title": "Make It Stick",
        "points": [("Update SOP, layout, training", "حدثوا الـ SOP"),
                   ("Daily board: target, actual, gap, action", "لوحة يومية"),
                   ("Audit at 7, 30 and 90 days", "راجعوا بعد سبعة")],
        "example": "Deepak's day-30 audit: one shift had stopped using the clip. Fixed the same day.",
        "example_cue": "في يوم تلاتين",
        "script": "خلوا الطريقة الجديدة هي العادية. حدثوا الـ SOP والترتيب والتدريب. لوحة يومية بتوري الهدف "
                  "والفعلي والفجوة والإجراء, مع مسؤول. راجعوا بعد سبعة وتلاتين وتسعين يوم, لأن الانحراف "
                  "بيحصل بهدوء. في يوم تلاتين, وردية بطلت تستخدم الكليب. فريق ديباك لقاها, وصلحها نفس "
                  "اليوم. المراجعة بتاعتكم كانت هتمسكها?",
    },
    {
        "key": "p15", "num": 15, "title": "Your 30-Day Plan",
        "points": [("Days 1–7: pick a product, walk, map", "أول أسبوع"),
                   ("Days 8–18: Pareto, root cause, pilot", "الإحداشر يوم اللي بعدها"),
                   ("Days 19–30: measure, standardize, audit", "آخر اتناشر يوم")],
        "example": "Then share it: other lines copy what worked, after checking it fits.",
        "example_cue": "وبعدين شاركوه",
        "script": "خطة تلاتين يوم تبدأوها دلوقتي. أول أسبوع, اختاروا عيلة منتجات, امشوا في الـ Gemba, "
                  "وارسموا التدفق. الإحداشر يوم اللي بعدها, استخدموا Pareto, لاقوا السبب الجذري, واعملوا "
                  "تجربة صغيرة. آخر اتناشر يوم, قيسوا النتيجة, حدثوا المعيار, وراجعوه. وبعدين شاركوه, علشان "
                  "باقي الخطوط تنقل اللي نفع. هتمشوا أنهي منتج الأول?",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "No customer value", "icon": "trash", "tone": "bad", "with": 0},
        {"label": "Not one-off cuts", "icon": "calendar", "with": 1},
        {"label": "Remove the cause", "icon": "key", "tone": "good", "with": 2}],
        "then": {"type": "stat", "value": 1500, "icon": "wave", "label": "soundbars reworked every month",
                 "unit": "Deepak's line", "with": "example"}},
    "p02": {"type": "steps", "items": [
        {"label": "Changes the product", "with": 0},
        {"label": "Customer would pay", "with": 1},
        {"label": "Right first time", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Re-fit after a rattle", "sub": "Pure waste", "icon": "wrench", "tone": "bad", "with": "example"},
            {"label": "Fit the speaker", "sub": "Value", "icon": "wave", "tone": "good", "with": "example"}]}},
    "p03": {"type": "icons", "items": [
        {"label": "Faster flow", "icon": "chartDown", "with": 0},
        {"label": "Fewer defects", "icon": "check", "with": 1},
        {"label": "Capacity freed", "icon": "box", "with": 2},
        {"label": "People's ideas", "icon": "person", "tone": "good", "with": 3}]},
    "p04": {"type": "icons", "items": [
        {"label": "Keep safety & quality checks", "icon": "shield", "tone": "good", "with": 0},
        {"label": "Don't shift waste", "icon": "sequence", "with": 1},
        {"label": "People aren't waste", "icon": "person", "with": 2}]},
    "p05": {"type": "icons", "items": [
        {"label": "Transport", "icon": "sequence", "with": 0},
        {"label": "Inventory", "icon": "stack", "with": 0},
        {"label": "Motion", "icon": "walk", "with": 0},
        {"label": "Waiting", "icon": "clock", "with": 0},
        {"label": "Overproduction", "icon": "box", "with": 1},
        {"label": "Overprocessing", "icon": "gear", "with": 1},
        {"label": "Defects", "icon": "cross", "with": 2},
        {"label": "Unused skills", "icon": "person", "with": 2}]},
    "p06": {"type": "flow", "items": [
        {"label": "Normal production", "icon": "walk", "with": 0},
        {"label": "Facts, no blame", "icon": "clipboard", "with": 1},
        {"label": "Where · how long · how often", "icon": "clock", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "“Stores is always late”", "sub": "Opinion", "icon": "cross", "tone": "bad", "with": "example"},
            {"label": "“4 waited 12 min for grilles”", "sub": "Fact", "icon": "check", "tone": "good", "with": "example"}]}},
    "p07": {"type": "icons", "items": [
        {"label": "Late kits", "icon": "clock", "tone": "bad", "with": 0},
        {"label": "Reaching for tools", "icon": "walk", "tone": "bad", "with": 1},
        {"label": "Double scan", "icon": "barcode", "tone": "bad", "with": 2},
        {"label": "Buzzing soundbars", "icon": "wave", "tone": "bad", "with": 3}]},
    "p08": {"type": "compare", "before": {"label": "Lead time", "value": 240}, "after": {"label": "Value-added", "value": 18},
            "unit": "minutes per soundbar", "note": "Flow efficiency 7.5%", "with": 1},
    "p09": {"type": "steps", "items": [
        {"label": "Soundbars buzz", "with": 1},
        {"label": "Wire touches the cone", "with": 1},
        {"label": "No fixed wire route", "with": "example"}]},
    "p10": {"type": "steps", "items": [
        {"label": "Eliminate", "with": 0}, {"label": "Combine", "with": 1},
        {"label": "Rearrange", "with": 2}, {"label": "Simplify", "with": 3}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Wire-routing clip", "icon": "shape", "tone": "good", "with": "example"},
            {"label": "Hourly kit carts", "icon": "box", "with": "example"},
            {"label": "One scan, not two", "icon": "barcode", "with": "example"}]}},
    "p11": {"type": "icons", "items": [
        {"label": "Internal", "sub": "Scrap, rework, retest", "icon": "trash", "tone": "bad", "with": 0},
        {"label": "External", "sub": "Returns, warranty", "icon": "box", "tone": "bad", "with": 1},
        {"label": "Hidden", "sub": "Handling, waiting, paperwork", "icon": "clock", "tone": "bad", "with": 2}],
        "then": {"type": "stat", "value": 42, "prefix": "₹", "icon": "wrench", "label": "per rework",
                 "unit": "1,500 reworks a month", "with": "example"}},
    "p12": {"type": "compare", "before": {"label": "Before", "value": 1500}, "after": {"label": "After", "value": 300},
            "unit": "soundbars reworked a month", "note": "FPY 99% · tool reach 22 s → 13 s", "with": 0},
    "p13": {"type": "stat", "value": 4.8, "decimals": 1, "prefix": "₹", "suffix": " lakh", "icon": "chartUp",
            "label": "net benefit, first year", "unit": "₹6 lakh avoided − ₹1.2 lakh for the fix", "with": "example"},
    "p14": {"type": "timeline", "items": [
        {"label": "Standard updated", "sub": "Day 0", "icon": "clipboard", "with": 0},
        {"label": "Audit", "sub": "Day 7", "icon": "search", "with": 2},
        {"label": "Drift caught", "sub": "Day 30", "icon": "warning", "with": "example"},
        {"label": "Audit", "sub": "Day 90", "icon": "check", "tone": "good", "with": 2}]},
    "p15": {"type": "timeline", "items": [
        {"label": "Walk and map", "sub": "Days 1–7", "icon": "walk", "with": 0},
        {"label": "Cause and pilot", "sub": "Days 8–18", "icon": "search", "with": 1},
        {"label": "Prove and hold", "sub": "Days 19–30", "icon": "check", "tone": "good", "with": 2}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "A product spends 300 minutes in the plant, but only 30 minutes change it. What is the "
                    "flow efficiency?",
        "options": ["10%", "30%", "90%"],
        "correct": 0,
        "explanation": "Flow efficiency = value-added time ÷ total lead time = 30 ÷ 300 = 10%. The other 90% is "
                       "waiting, moving, checking or fixing.",
        "q_script": "سؤال سريع. منتج بيقضي تلتمية دقيقة في المصنع. تلاتين دقيقة بس بتغيره فعلًا. كفاءة التدفق "
                    "كام? خدوا كام ثانية.",
        "a_script": "عشرة في المية. اقسموا وقت القيمة على وقت التسليم كله. الباقي انتظار أو نقل أو فحص أو "
                    "تصليح.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "To cut cycle time, a team proposes removing the final audio test. What should happen?",
        "options": ["Remove it: tests don't change the product",
                    "Keep it unless a risk review approves, and cut the defects it catches",
                    "Move the test to the customer's site"],
        "correct": 1,
        "explanation": "Required quality checks aren't waste to cut on a whim. Keep the test unless a risk "
                       "review approves a change, and attack the defects behind it. Moving it to the customer "
                       "only shifts the waste.",
        "q_script": "كمان سؤال, وده موقف. علشان يقللوا وقت الدورة, فريق عايز يشيل اختبار الصوت الأخير. "
                    "المفروض يحصل إيه? فكروا شوية.",
        "a_script": "سيبوا الاختبار, إلا لو مراجعة مخاطر وافقت على تغيير. وبعدين هاجموا العيوب اللي بيمسكها. "
                    "نقله للزبون بينقل الهدر بس.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
