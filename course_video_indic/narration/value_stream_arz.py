"""value_stream in Egyptian Arabic, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Egyptian Arabic neural female voice (ar-EG-SalmaNeural).

  bash tools/build_hindi.sh value_stream_arz --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "vs_arz"
NAME = "value_stream_arz"
LANG = "arz"
VOICE = "ar-EG-SalmaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Egyptian Arabic script for the voice. Longest first.
SPOKEN = {
    "Value Stream Mapping": "فاليو ستريم مابينج",
    "Why-Why": "واي واي",
    "Pareto": "باريتو",
    "Kanban": "كانبان",
    "Kaizen": "كايزن",
    "Gemba": "غيمبا",
    "TAKT": "تاكت",
    "WIP": "دبليو آي بي",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "جهاز الرسيفر بياخد خمستاشر دقيقة تجميع واختبار. بس بيوصل للعميل بعد أربع أيام تقريبًا. "
    "الوقت ده كله بيروح فين? في الدرس ده هتتعلموا Value Stream Mapping. هتشوفوا إزاي ترسموا "
    "التدفق الحقيقي للخامات والمعلومات. وبعدين تلاقوا الانتظار, وتصمموا حالة مستقبلية أحسن. "
    "هنتابع راهول, مهندس تحسين, وهو بيرسم خط الرسيفر في مصنعه."
)
OUTRO_SCRIPT = (
    "تلات حاجات افتكروها. ارسموا التدفق الحقيقي للخامات والمعلومات. أغلب الزمن الكلي مستخبي "
    "في الانتظار, مش الشغل. وصمموا حالة مستقبلية تقدروا تثبتوها, قبل ما تقللوا أي مخزون. "
    "مطلوب منكم الأسبوع ده. امشوا لورا مع عيلة منتج واحدة من الشحن, وعدوا كل كومة. برافو, "
    "خلصتوا الدرس. الجاي, هتتعلموا تحليل Why-Why, علشان تلاقوا الأسباب الحقيقية."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What a VSM Shows",
        "points": [("One product family, order to delivery", "بتوري الرحلة كلها"),
                   ("Material and the information driving it", "فيها الخامات"),
                   ("Value-added work, waiting, inventory", "بتوري الشغل اللي بيضيف قيمة"),
                   ("A shared picture of reality", "دي صورة مشتركة")],
        "example": "Rahul follows a set-top box from incoming boards to dispatch — including planning "
                   "signals and warehouse release.",
        "example_cue": "راهول بيتابع رسيفر",
        "script": "الفكرة الأساسية كده. خريطة تدفق القيمة بتوري الرحلة كلها لعيلة منتج واحدة, من طلب العميل "
                  "للتسليم. فيها الخامات, والمعلومات اللي بتحركها. بتوري الشغل اللي بيضيف قيمة, والانتظار, "
                  "وأكوام المخزون, والإشارات البطيئة. دي صورة مشتركة للواقع, مش رسم للزينة. راهول بيتابع "
                  "رسيفر من البوردات الداخلة لحد الشحن. وبيحط إشارات التخطيط وإفراج المخزن, مش الخط بس. طب "
                  "إيه اللي يعتبر قيمة عندكم?",
    },
    {
        "key": "p02", "num": 2, "title": "Value, Flow & Waste",
        "points": [("Value: what the customer would pay for", "القيمة هي اللي العميل"),
                   ("Needed today, but no value", "فيه شغل مابيضيفش قيمة"),
                   ("Pure waste: waiting, transport, rework", "وبعدين فيه هدر صافي")],
        "example": "Rahul's box: 15 minutes built and tested vs 2 days waiting for material release.",
        "example_cue": "رسيفر راهول بياخد",
        "script": "القيمة هي اللي العميل يدفع فيه وهو مبسوط. بتغير شكل المنتج أو مقاسه أو وظيفته, صح من أول "
                  "مرة. فيه شغل مابيضيفش قيمة بس لازم النهارده, زي الفحص الإجباري. وبعدين فيه هدر صافي, زي "
                  "الانتظار والنقل وإعادة الشغل. رسيفر راهول بياخد خمستاشر دقيقة تجميع واختبار. وبيقعد "
                  "يومين مستني إفراج الخامات. تهاجموا أنهي الأول? ثواني التجميع, ولا أيام الانتظار?",
    },
    {
        "key": "p03", "num": 3, "title": "Product Families & Scope",
        "points": [("Don't map everything at once", "ماترسموش كل حاجة"),
                   ("Family: same steps and equipment", "عيلة المنتج هي"),
                   ("Products × processes grid", "اعملوا جدول بسيط"),
                   ("Group products that share a route", "وبعدين جمعوا المنتجات")],
        "example": "Phones and audio devices share packing but test very differently — so they get separate "
                   "maps.",
        "example_cue": "راهول لاحظ",
        "script": "ماترسموش كل حاجة مرة واحدة. عيلة المنتج هي أصناف بتمشي في نفس الخطوات والمعدات تقريبًا. "
                  "خلط منتجات مالهاش علاقة بيخبي التفاوت, والمتوسطات تبدأ تكدب. اعملوا جدول بسيط, المنتجات "
                  "على الجنب والعمليات فوق. وبعدين جمعوا المنتجات اللي مسارها واحد. راهول لاحظ إن "
                  "التليفونات وأجهزة الصوت بتتغلف سوا, بس اختبارها مختلف خالص. فليهم خرايط منفصلة. هترسموا "
                  "أنهي عيلة الأول?",
    },
    {
        "key": "p04", "num": 4, "title": "Symbols & Conventions",
        "points": [("Factory icons: customer and supplier", "أيقونات المصنع"),
                   ("Process boxes + data boxes", "مربعات العمليات"),
                   ("Triangles: inventory waiting", "المثلثات بتوري"),
                   ("Material vs information arrows", "الأسهم المصمتة")],
        "example": "Kaizen bursts mark ideas; a timeline splits processing from waiting. Always add a "
                   "legend.",
        "example_cue": "انفجارات Kaizen بتعلم",
        "script": "للخرايط لغة مرئية بسيطة. أيقونات المصنع بتوري العميل والمورد. مربعات العمليات بتوري "
                  "التشغيل, وتحتها بيانات زمن الدورة والتغيير والتشغيل الفعلي ونسبة السليم. المثلثات بتوري "
                  "المخزون المستني. الأسهم المصمتة بتشيل الخامات, والأرفع المعلومات. انفجارات Kaizen بتعلم "
                  "أفكار التحسين. خط زمني تحت بيفصل التشغيل عن الانتظار. الرموز بتختلف بين الشركات, فحطوا "
                  "مفتاح دايمًا. جاهزين نجمع بيانات حقيقية?",
    },
    {
        "key": "p05", "num": 5, "title": "Gemba Walk & Data",
        "points": [("Start at the gemba", "الرسم بيبدأ في الـ Gemba"),
                   ("Walk from dispatch back to supplier", "امشوا من الشحن"),
                   ("Time real cycles yourself", "قيسوا الدورات الحقيقية"),
                   ("Count WIP at every buffer", "عدوا الـ WIP")],
        "example": "Rahul's system showed one number for test WIP, his physical count another. He reconciled "
                   "them before any math.",
        "example_cue": "السيستم عند راهول",
        "script": "الرسم بيبدأ في الـ Gemba, مكان الشغل الحقيقي. امشوا من الشحن لورا ناحية المورد. هتشوفوا "
                  "الطوابير الحقيقية, والخامات بتتسحب ولا بتتزق. قيسوا الدورات الحقيقية بنفسكم كذا مرة, بدل "
                  "الأزمنة القياسية. عدوا الـ WIP عند كل مخزن وسيط. السيستم عند راهول ورّى رقم لـ WIP "
                  "الاختبار. والعد الفعلي ورّى رقم تاني. ظبطهم قبل أي حساب. وبعدين, العميل محتاجكم بسرعة قد "
                  "إيه?",
    },
    {
        "key": "p06", "num": 6, "title": "Customer Demand & TAKT",
        "points": [("TAKT: the pace your customer needs", "الـ TAKT بيحدد السرعة"),
                   ("Net time ÷ good units, same period", "اقسموا الوقت المتاح"),
                   ("Compare every station against it", "قارنوا كل محطة")],
        "example": "1,200 good boxes in one shift → TAKT 21 seconds, about 170 an hour. A 24-second station "
                   "can't keep up alone.",
        "example_cue": "خط راهول وردية",
        "script": "الـ TAKT بيحدد السرعة اللي العميل محتاجها. اقسموا الوقت المتاح الصافي على الوحدات "
                  "السليمة المطلوبة, لنفس الفترة. الوقت الصافي من غير البريكات والتوقفات المخططة. خط راهول "
                  "وردية واحدة, ومحتاج ألف ومتين رسيفر سليم يوميًا. يعني TAKT واحد وعشرين ثانية للوحدة, أو "
                  "حوالي مية وسبعين في الساعة. قارنوا كل محطة بيه. محطة واحدة بأربعة وعشرين ثانية. ده معناه "
                  "إيه? مش هتلحق, إلا لو محطة تانية اشتغلت جنبها.",
    },
    {
        "key": "p07", "num": 7, "title": "The Current-State Map",
        "points": [("Demand on the right, work upstream", "حطوا طلب العميل"),
                   ("Data under each box", "حطوا البيانات"),
                   ("Draw the information flow", "وبعدين ارسموا تدفق المعلومات"),
                   ("Check it with your operators", "وأخيرًا, اسألوا العمال")],
        "example": "Planning released weekly batches; test could only handle a daily rate — boxes piled up "
                   "in between.",
        "example_cue": "خريطة راهول كشفت",
        "script": "دلوقتي ارسموا الحالة الحالية. حطوا طلب العميل يمين, وارجعوا لورا في كل عملية ومخزن. حطوا "
                  "البيانات تحت كل مربع. وبعدين ارسموا تدفق المعلومات. التوقعات والجداول اليومية وأوامر "
                  "الشغل وإشارات Kanban. خريطة راهول كشفت خلل. التخطيط بيفرج للتجميع دفعات أسبوعية, "
                  "والاختبار بيقدر على اليومي بس. فالنص مصنع اتكوم بينهم. وأخيرًا, اسألوا العمال. الأسهم دي "
                  "شبه اليوم العادي?",
    },
    {
        "key": "p08", "num": 8, "title": "Lead Time & Inventory",
        "points": [("Timeline: working vs waiting", "الخط الزمني بيفصل"),
                   ("Waiting = buffer ÷ daily demand", "لتقدير الانتظار"),
                   ("Value-added ratio: a signal, not proof", "النسبة الصغيرة دي")],
        "example": "Three buffers at 1,200 a day = 3.5 days of waiting vs 15 minutes of processing.",
        "example_cue": "راهول عنده تلات مخازن",
        "script": "الخط الزمني بيفصل وقت الشغل عن الانتظار. لتقدير الانتظار, اقسموا مخزون كل مخزن وسيط على "
                  "الطلب اليومي. راهول عنده تلات مخازن وسيطة, وطلب ألف ومتين يوميًا. مع بعض, فيهم تلات أيام "
                  "ونص انتظار. والتشغيل الفعلي كله خمستاشر دقيقة بس. شايفين الفجوة? النسبة الصغيرة دي هي "
                  "نسبة القيمة المضافة. اعتبروها إشارة, مش دليل إن كل الانتظار ممكن يختفي. طب المخزون ده "
                  "موجود ليه?",
    },
    {
        "key": "p09", "num": 9, "title": "Constraints & Causes",
        "points": [("A map shows where, not why", "الخريطة بتقولكم"),
                   ("Long queues, expediting, rework loops", "دوروا على الطوابير"),
                   ("Dig deeper: Pareto, five whys, fishbone", "وبعدين ادخلوا أعمق")],
        "example": "2,000 boxes waiting at test: too few testers, downtime, firmware or batch releases? "
                   "Check before buying.",
        "example_cue": "راهول لقى ألفين",
        "script": "الخريطة بتقولكم فين, مش ليه. دوروا على الطوابير الطويلة والاستعجال الكتير ولفات إعادة "
                  "الشغل. وبعدين ادخلوا أعمق بـ Pareto أو الخمس ليه أو عضمة السمكة. راهول لقى ألفين رسيفر "
                  "مستنيين الاختبار. فنيين قليلين? أعطال? فيرموير مش مستقر? ولا دفعات إفراج كبيرة? لكل سبب "
                  "حل مختلف. فراجع البيانات قبل شرا جهاز اختبار جديد. هتراجعوا إيه الأول?",
    },
    {
        "key": "p10", "num": 10, "title": "Future State: Flow & Pull",
        "points": [("Continuous flow at or below TAKT", "اعملوا تدفق مستمر"),
                   ("Capped first-in, first-out lanes", "حارة أول داخل أول خارج"),
                   ("Supermarket with pull signals", "سوبرماركت بإشارات سحب"),
                   ("One pacemaker process", "وبعدين اختاروا ضابط إيقاع")],
        "example": "Rahul's design: assembly and packing share a capped lane; boards are pulled from a "
                   "supermarket.",
        "example_cue": "في تصميم راهول",
        "script": "دلوقتي صمموا الحالة المستقبلية. أحسن وواقعية. اعملوا تدفق مستمر مطرح ما الخطوات تمشي على "
                  "الـ TAKT أو أقل. ولو ماتقدرش, حارة أول داخل أول خارج بحد أقصى. ولو التدفق مستحيل خالص, "
                  "سوبرماركت بإشارات سحب. وبعدين اختاروا ضابط إيقاع واحد, العملية الوحيدة اللي تجدولوها. في "
                  "تصميم راهول, التجميع والتغليف في حارة محدودة. والبوردات بتتسحب من سوبرماركت. خطكم يتدفق "
                  "فين?",
    },
    {
        "key": "p11", "num": 11, "title": "Pitch, Kanban & Refill",
        "points": [("Pitch = TAKT × pack quantity", "البيتش هو إيقاع"),
                   ("Kanban size: lead time and demand", "مقاسات الـ Kanban بتعتمد"),
                   ("Prove replenishment before cutting stock", "اتأكدوا إن التعويض شغال")],
        "example": "Packs of 20 → a 7-minute pitch. A kit lasts 6 minutes but a refill takes 12: more kits, "
                   "or a faster refill.",
        "example_cue": "عبوة راهول",
        "script": "التسوية بتخلي إشارات السحب متوقعة. البيتش هو إيقاع نقل عبوة قياسية. يعني الـ TAKT في "
                  "كمية العبوة. عبوة راهول عشرين رسيفر, فالبيتش سبع دقايق. مقاسات الـ Kanban بتعتمد على وقت "
                  "التعويض والطلب. الطقم بيكفي ست دقايق, بس التعويض بياخد اتناشر. فمحتاج أطقم أكتر, أو "
                  "تعويض أسرع. القاعدة ليكم. اتأكدوا إن التعويض شغال قبل ما تقللوا أي مخزون. جاهزين للحالة "
                  "كلها?",
    },
    {
        "key": "p12", "num": 12, "title": "Worked Case Study",
        "points": [("1,200 boxes a day; 4,200 waiting", "الطلب ألف ومتين"),
                   ("3.5 days of queue time", "يعني تلات أيام ونص"),
                   ("Future state: buffers halved", "حالته المستقبلية بتقسم"),
                   ("Validate capacity, material, quality first", "هل سعة الاختبار")],
        "example": "Queue time falls to under two days — a 50% cut. But he doesn't flip the switch yet.",
        "example_cue": "الطابور بينزل",
        "script": "دي حالة راهول, بأرقام تدريب. الطلب ألف ومتين رسيفر يوميًا. النهارده, أربعة آلاف ومتين "
                  "وحدة مستنية في تلات مخازن. يعني تلات أيام ونص طابور. حالته المستقبلية بتقسم كل مخزن "
                  "نصين, لألفين ومية وحدة. الطابور بينزل لأقل من يومين. تخفيض خمسين في المية. بس لسه مش "
                  "هيقلب الزرار. هل سعة الاختبار, وتوريد الخامات, وضوابط الجودة, هتستحمل مخزون أقل? "
                  "هتتأكدوا إزاي?",
    },
    {
        "key": "p13", "num": 13, "title": "KPIs & Real Benefits",
        "points": [("Measure the whole flow", "قيسوا التدفق كله"),
                   ("Lead time, WIP, delivery, FPY", "تابعوا الزمن الكلي, والـ WIP"),
                   ("Baseline, then verify for weeks", "حطوا خط أساس"),
                   ("Watch for stock that just moved", "خلوا بالكم من مخزون")],
        "example": "Lower WIP frees about ₹31 lakh of inventory — cash released once, not profit every year.",
        "example_cue": "الـ WIP الأقل عند راهول",
        "script": "قيسوا التدفق كله, مش سرعة المحطة بس. تابعوا الزمن الكلي, والـ WIP, والتسليم في الميعاد "
                  "والسليم من أول مرة. حطوا خط أساس, واتأكدوا على كذا أسبوع ممثل. خلوا بالكم من مخزون اتنقل "
                  "مكان تاني. وده فخ فلوس. الـ WIP الأقل عند راهول بيحرر حوالي واحد وتلاتين لاك روبية "
                  "مخزون. دي فلوس بتتحرر مرة. مش واحد وتلاتين لاك مكسب كل سنة. الماليات هتلاحظ الفرق? "
                  "قولوها بأمانة.",
    },
    {
        "key": "p14", "num": 14, "title": "Governance & 90 Days",
        "points": [("Every function has a role", "تحسين تدفق القيمة محتاج"),
                   ("Days 1–30: pick family, map current", "في أول تلاتين يوم"),
                   ("Days 31–60: design future, pilot pull", "في التلاتين اللي بعدها"),
                   ("Days 61–90: stabilize, audit, scale", "وفي آخر تلاتين")],
        "example": "Rahul fixed the test bottleneck before cutting its buffer — otherwise the line starves.",
        "example_cue": "راهول صلح عنق الزجاجة",
        "script": "تحسين تدفق القيمة محتاج كل الأقسام. التخطيط عليه منطق الجدولة. الإنتاج التدفق, والجودة "
                  "الضوابط, والخامات التعويض. والإدارة بتشيل العوائق. في أول تلاتين يوم, اختاروا العيلة "
                  "وارسموا الحالة الحالية. في التلاتين اللي بعدها, صمموا الحالة المستقبلية وجربوا تغييرات "
                  "السحب. وفي آخر تلاتين, ثبتوا وراجعوا ووسعوا. راهول صلح عنق الزجاجة في الاختبار قبل ما "
                  "يقلل مخزونه. وإلا الخط يجوع. أول تجربة ليكم إيه?",
    },
    {
        "key": "p15", "num": 15, "title": "Do's, Don'ts & Template",
        "points": [("Update when demand or routing changes", "حدثوها لما الطلب"),
                   ("Map real flow, involve operators", "فارسموا التدفق الحقيقي"),
                   ("Cycle time ≠ lead time", "وماتخلطوش زمن الدورة"),
                   ("Check capacity before removing buffers", "وماتشيلوش المخازن الوسيطة")],
        "example": "A map with only process boxes isn't a value stream map. It's just a flowchart.",
        "example_cue": "خريطة فيها مربعات عمليات بس",
        "script": "الخريطة الكويسة أداة قرار حية. حدثوها لما الطلب أو المسار أو القيود الكبيرة تتغير. "
                  "فارسموا التدفق الحقيقي بوحدات ثابتة, وشاركوا العمال. وبينوا لفات إعادة الشغل وإشارات "
                  "التخطيط. وماتخلطوش زمن الدورة بالزمن الكلي. ماتسموش فلوس اتحررت مرة توفير سنوي. "
                  "وماتشيلوش المخازن الوسيطة قبل ما تتأكدوا من السعة والتعويض. خريطة فيها مربعات عمليات بس "
                  "مش خريطة تدفق قيمة. ده رسم سير عمل بس.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "One product family", "icon": "box"}, {"label": "Material + information", "icon": "sequence"},
        {"label": "Work vs waiting", "icon": "clock"}, {"label": "A shared picture", "icon": "person"}]},
    "p02": {"type": "versus", "items": [
        {"label": "2 days waiting", "sub": "for material release", "icon": "clock", "with": "example"},
        {"label": "15 minutes of real work", "sub": "built and tested", "icon": "wrench", "with": "example"}]},
    "p03": {"type": "matrix", "prefix": "check", "cols": ["Assembly", "Phone test", "Audio test", "Packing"],
            "note": "Same packing, different test: separate maps", "items": [
        {"label": "Phones", "cells": [3, 3, None, 3], "with": 2},
        {"label": "Audio", "cells": [3, None, 3, 3], "with": 3}]},
    "p04": {"type": "icons", "items": [
        {"label": "Customer, supplier", "icon": "box"}, {"label": "Process + data boxes", "icon": "clipboard"},
        {"label": "Triangles: inventory", "icon": "stack"}, {"label": "Material vs information", "icon": "sequence"}]},
    "p05": {"type": "flow", "items": [
        {"label": "Go to the gemba", "icon": "walk"},
        {"label": "Walk back from dispatch", "icon": "sequence"},
        {"label": "Time real cycles", "icon": "clock"},
        {"label": "Count every buffer", "sub": "Reconcile with the system", "icon": "count", "tone": "good"}]},
    "p06": {"type": "icons", "items": [
        {"label": "TAKT", "sub": "The customer's pace", "icon": "clock", "with": 0},
        {"label": "Net time ÷ good units", "icon": "count", "with": 1},
        {"label": "Compare every station", "icon": "scale", "with": 2}],
        "then": {"type": "bars", "label": "TAKT", "value": 21, "suffix": " s", "note": "can't keep up alone",
                 "unit": "1,200 good boxes a shift ≈ 170 an hour", "with": "example", "items": [
            {"label": "One station", "value": 24, "tone": "bad", "with": "example"}]}},
    "p07": {"type": "flow", "items": [
        {"label": "Planning: weekly batches", "icon": "calendar", "with": "example"},
        {"label": "Boxes pile up", "sub": "Semi-finished, waiting", "icon": "stack", "tone": "bad", "with": "example"},
        {"label": "Test: a daily rate", "icon": "test", "with": "example"}]},
    "p08": {"type": "icons", "items": [
        {"label": "Working vs waiting", "icon": "clock", "with": 0},
        {"label": "Buffer ÷ daily demand", "icon": "count", "with": 1},
        {"label": "Value-added ratio", "sub": "A signal, not proof", "icon": "search", "with": 2}],
        "then": {"type": "stat", "value": 3.5, "decimals": 1, "suffix": " days", "icon": "clock", "label": "of waiting",
                 "unit": "vs just 15 minutes of processing", "with": "example"}},
    "p09": {"type": "flow", "items": [
        {"label": "A map shows where, not why", "icon": "search", "with": 0},
        {"label": "Queues, expediting, rework", "icon": "stack", "with": 1},
        {"label": "Pareto, five whys, fishbone", "icon": "gear", "with": 2}],
        "then": {"type": "icons", "with": "example", "items": [
            {"label": "Too few testers?", "icon": "test", "with": "example"},
            {"label": "Downtime?", "icon": "clock", "with": "example"},
            {"label": "Firmware?", "icon": "chip", "with": "example"},
            {"label": "Batch releases?", "icon": "stack", "with": "example"}]}},
    "p10": {"type": "flow", "items": [
        {"label": "Boards pulled from a supermarket", "icon": "tray"},
        {"label": "Assembly", "icon": "wrench"},
        {"label": "A capped FIFO lane", "icon": "sequence"},
        {"label": "Packing: the pacemaker", "icon": "box", "tone": "good"}]},
    "p11": {"type": "icons", "items": [
        {"label": "Pitch = TAKT × pack", "icon": "count", "with": 0},
        {"label": "Kanban size", "icon": "label", "with": 1},
        {"label": "Prove the refill", "icon": "check", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Packs of 20: a 7-minute pitch", "icon": "box", "with": "example"},
            {"label": "A kit lasts 6 min; a refill takes 12", "icon": "clock", "tone": "bad", "with": "example"},
            {"label": "More kits, or a faster refill", "icon": "check", "tone": "good", "with": "example"}]}},
    "p12": {"type": "stat", "value": 3.5, "decimals": 1, "suffix": " days", "icon": "clock", "label": "of queue time today",
            "unit": "4,200 units waiting ÷ 1,200 a day", "with": 1,
            "then": {"type": "compare", "before": {"label": "Today", "value": 4200}, "after": {"label": "Future state", "value": 2100},
                     "unit": "units waiting across three buffers", "note": "Queue time cut by half (planned)", "with": 2}},
    "p13": {"type": "icons", "items": [
        {"label": "The whole flow", "icon": "sequence"}, {"label": "Lead time, WIP, delivery, FPY", "icon": "chartUp"},
        {"label": "Baseline, then weeks", "icon": "calendar"}, {"label": "Stock that just moved", "icon": "stack", "tone": "bad"}],
        "then": {"type": "stat", "value": 31, "prefix": "₹", "suffix": " lakh", "icon": "box", "label": "of inventory freed",
                 "unit": "Cash released once: not profit every year", "with": "example"}},
    "p14": {"type": "timeline", "items": [
        {"label": "Pick the family, map current", "sub": "Days 1–30", "icon": "search", "with": 1},
        {"label": "Design future, pilot pull", "sub": "31–60", "icon": "sequence", "with": 2},
        {"label": "Stabilize, audit, scale", "sub": "61–90", "icon": "chartUp", "with": 3}]},
    "p15": {"type": "icons", "items": [
        {"label": "Update when things change", "icon": "sequence", "tone": "good"},
        {"label": "Real flow, with operators", "icon": "person", "tone": "good"},
        {"label": "Cycle ≠ lead time", "icon": "cross", "tone": "bad"},
        {"label": "Capacity before cutting buffers", "icon": "warning", "tone": "bad"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "A buffer holds 2,400 units and demand is 1,200 a day. How many days of inventory is "
                    "that?",
        "options": ["Half a day", "2 days", "1,200 days"],
        "correct": 1,
        "explanation": "Inventory days = units waiting ÷ daily demand = 2,400 ÷ 1,200 = 2 days.",
        "q_script": "سؤال سريع. مخزن وسيط فيه ألفين وأربعمية وحدة, والطلب ألف ومتين في اليوم. ده مخزون كام "
                    "يوم? خدوا كام ثانية.",
        "a_script": "يومين. اقسموا الوحدات المستنية على الطلب اليومي. المخزن فيه إنتاج يومين بالظبط.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "Rahul finds 2,000 boxes waiting at test. What should the team do FIRST?",
        "options": ["Buy another tester right away", "Confirm the cause: capacity, downtime, firmware or batch release",
                    "Cut the buffer in half to force flow"],
        "correct": 1,
        "explanation": "A map shows where to look, not why. Confirm the mechanism first; buying a tester or "
                       "cutting the buffer blindly may fix nothing, or starve the line.",
        "q_script": "سؤال كمان, والمرة دي موقف. راهول لقى ألفين رسيفر مستنيين الاختبار. الفريق يعمل إيه "
                    "الأول? فكروا شوية.",
        "a_script": "اتأكدوا من السبب الأول. يمكن السعة, الأعطال, الفيرموير, أو دفعات إفراج كبيرة. شرا جهاز "
                    "أو تقليل مخزون عمياني ممكن مايصلحش أو يجوع الخط.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
