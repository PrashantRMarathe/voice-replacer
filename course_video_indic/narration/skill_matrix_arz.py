"""skill_matrix in Egyptian Arabic, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Egyptian Arabic neural female voice (ar-EG-SalmaNeural).

  bash tools/build_hindi.sh skill_matrix_arz --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "sk_arz"
NAME = "skill_matrix_arz"
LANG = "arz"
VOICE = "ar-EG-SalmaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Egyptian Arabic script for the voice. Longest first.
SPOKEN = {
    "Skill Training Matrix": "سكيل ترينينج ماتريكس",
    "One Point Lesson": "وان بوينت ليسون",
    "Dojo": "دوجو",
    "TAKT": "تاكت",
    "SOP": "إس أو بي",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "الاتنين الصبح. بالا عيان. وهو الوحيد اللي بيظبط فوكس العدسة. الساعة عشرة, خلية الكاميرات "
    "كلها وقفت. حصلت معاكم? في الدرس ده هتتعلموا الـ Skill Training Matrix. هتشوفوا مين بيعرف "
    "يعمل أنهي شغلانة فعلاً, والفجوات فين, وإزاي تقفلوها. هنتابع فيكرام, قائد خلية, وهو بيعمل "
    "واحدة لفريقه."
)
OUTRO_SCRIPT = (
    "يبقى, تلات حاجات تفتكروها. مصفوفة المهارات بتوضح القدرة المثبتة, مش الحضور. عدّوا "
    "البدلاء المؤهلين لكل شغلانة حرجة, في كل وردية. وخلوها عايشة, بدليل ورا كل تقييم. ودي "
    "مهمتكم الأسبوع ده. اكتبوا أهم تلات محطات حرجة عندكم, وعدّوا المؤهلين في كل واحدة. شغل "
    "عظيم إنكم خلصتوا الدرس ده. الدرس الجاي, هتتعلموا زمن الـ TAKT, نبض خطكم."
)

# One story thread: Vikram's network-camera cell. Operators Asha, Bala, Chitra,
# Deepa; skills ESD, PCB assembly, lens focus, test, packing; L0-L4, L3 = qualified.
# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What a Skill Matrix Is",
        "points": [("Who can do which job, and how well", "لمين يقدر يعمل"),
                   ("The proven level for each person", "بيوضح المستوى المثبت"),
                   ("The gaps", "وبيوضح الفجوات"),
                   ("Not an attendance sheet", "ده مش كشف حضور")],
        "example": "Vikram's cell: board assembly, lens focus, test and packing — with approved backups for "
                   "each.",
        "example_cue": "خلية فيكرام فيها",
        "script": "الفكرة. الـ Skill Training Matrix سجل مرئي لمين يقدر يعمل أنهي شغلانة, وبأي مستوى. بيوضح "
                  "المستوى المثبت لكل شخص, في كل عملية. وبيوضح الفجوات. ده مش كشف حضور, ولا قايمة كورسات. "
                  "خلية فيكرام فيها تجميع البوردة, وفوكس العدسة, والاختبار, والتغليف. مصفوفته فيها البدلاء "
                  "المعتمدين لكل واحدة. ليه ده مهم أوي على خطكم?",
    },
    {
        "key": "p02", "num": 2, "title": "Why It Matters",
        "points": [("Plan staffing, cover absences, balance", "المشرفين بيستخدموها"),
                   ("Confirm competence on critical steps", "الجودة بتستخدمها"),
                   ("A clear path to grow", "والناس بتشوف")],
        "example": "Skilled at feeder setup ≠ authorized to release a program. Two different skills.",
        "example_cue": "فني ممكن يكون شاطر",
        "script": "علشان بتربط ناسكم بنتايجكم. المشرفين بيستخدموها يخططوا العمالة, ويغطوا الغياب, ويوزنوا "
                  "الخط. الجودة بتستخدمها تتأكد مين كفء في الخطوات الحرجة. والناس بتشوف طريق واضح تكبر فيه. "
                  "نقطة دقيقة. فني ممكن يكون شاطر في ضبط الفيدر, بس مش مصرح له يعتمد برنامج. دول مهارتين "
                  "مختلفين. أنهي تلات محطات هتتأذي أكتر لو خبيرها الوحيد غاب?",
    },
    {
        "key": "p03", "num": 3, "title": "Matrix Structure",
        "points": [("Rows: people", "الناس في الصفوف"),
                   ("Columns: skills", "المهارات في العواميد"),
                   ("Each cell: level + last assessed", "كل خانة بتوضح"),
                   ("Each skill linked to its SOP", "كل مهارة مربوطة"),
                   ("Don't lump tasks into one skill", "ماتجمعوش مهام مختلفة")],
        "example": "Production keeps it current; trainers assess; Quality validates the critical skills.",
        "example_cue": "الإنتاج بيحدّث المصفوفة",
        "script": "الشكل بسيط. الناس في الصفوف. المهارات في العواميد. كل خانة بتوضح مستوى الشخص, وآخر تقييم "
                  "إمتى. كل مهارة مربوطة بالـ SOP بتاعها, وبتوضح هي حرجة قد إيه. الإنتاج بيحدّث المصفوفة. "
                  "المدربين بيقيموا, والجودة بتعتمد المهارات الحرجة. وفيه قاعدة. ماتجمعوش مهام مختلفة في "
                  "مهارة واحدة, علشان الجدول يبان مليان. طب المستويات معناها إيه?",
    },
    {
        "key": "p04", "num": 4, "title": "Proficiency Levels L0–L4",
        "points": [("L0 not trained", "مستوى صفر يعني"),
                   ("L1 understands safety and sequence", "مستوى واحد يعني"),
                   ("L2 works under supervision", "مستوى اتنين يعني"),
                   ("L3 qualified to work alone", "مستوى تلاتة يعني"),
                   ("L4 trains others, troubleshoots", "مستوى أربعة يعني")],
        "example": "A level isn't a permit: machine and safety authorization are recorded separately.",
        "example_cue": "بس المستوى مش تصريح",
        "script": "استخدموا مقياس من خمس مستويات. مستوى صفر يعني مش متدرب. مستوى واحد يعني فاهم الأمان "
                  "والتسلسل والمخاطر الأساسية. مستوى اتنين يعني بيشتغل تحت إشراف. مستوى تلاتة يعني مؤهل "
                  "يشتغل لوحده, في حدود زمن الدورة والجودة. مستوى أربعة يعني يقدر يدرب غيره ويحل المشاكل. "
                  "بس المستوى مش تصريح. تصريح الماكينة والأمان بيتسجل لوحده. أنهي مهارات الأول?",
    },
    {
        "key": "p05", "num": 5, "title": "Find the Critical Skills",
        "points": [("Map every step and its SOP", "اكتبوا كل خطوة"),
                   ("Flag safety, quality, customer impact", "بعدين علّموا المهارات"),
                   ("Rate impact, difficulty, backups", "قيّموا التأثير"),
                   ("Minimum qualified headcount per shift", "حددوا أقل عدد مؤهلين")],
        "example": "Vikram's cell: lens focus and firmware flashing rank highest; carton handling ranks "
                   "lower.",
        "example_cue": "في خلية فيكرام",
        "script": "ابدأوا بخريطة العملية. اكتبوا كل خطوة, والـ SOP اللي بيحكمها. بعدين علّموا المهارات اللي "
                  "غلطتها بتضرب الأمان أو الجودة أو العميل. قيّموا التأثير, وصعوبة تعلم المهارة, وعدد "
                  "البدلاء. في خلية فيكرام, فوكس العدسة وتحميل الفيرموير في الأول. ضبط غلط هناك بيوصل "
                  "للعميل. شيل الكراتين أهميته أقل. لكل مهارة حرجة, حددوا أقل عدد مؤهلين في الوردية.",
    },
    {
        "key": "p06", "num": 6, "title": "Assessing Real Skill",
        "points": [("Brief theory check", "افحصوا النظري بسرعة"),
                   ("Watch real cycles + one abnormal situation", "شوفوا كذا دورة حقيقية"),
                   ("Record date, assessor, results", "سجلوا التاريخ")],
        "example": "A test operator passed the theory but kept missing failed serial scans — she stays at "
                   "level two.",
        "example_cue": "واحدة من مشغلات الاختبار",
        "script": "إزاي تعرفوا إن حد فعلاً مستوى تلاتة? اختبروا شغله الفعلي. افحصوا النظري بسرعة, وبعدين "
                  "راقبوا الشغل العملي. شوفوا كذا دورة حقيقية, وموقف غير طبيعي واحد على الأقل. سجلوا "
                  "التاريخ والمقيّم والنتايج. واحدة من مشغلات الاختبار عند فيكرام عدّت النظري بسهولة. بس "
                  "بتفوّت مسح السيريال الفاشل. فهتفضل مستوى اتنين حالياً. إمتى تعيدوا التقييم?",
    },
    {
        "key": "p07", "num": 7, "title": "Training Needs & Gaps",
        "points": [("Reassess after absence or changes", "أعيدوا التقييم بعد"),
                   ("Need = required level − proven level", "الاحتياج هو الفجوة"),
                   ("Count qualified people vs positions", "عدّوا المؤهلين"),
                   ("Find single points of failure", "دوروا كويس على نقط")],
        "example": "Vikram's shift needs 4 qualified firmware operators and has 2: a gap of 2.",
        "example_cue": "وردية فيكرام محتاجة",
        "script": "أعيدوا التقييم بعد غياب طويل, أو تغيير العملية, أو عيوب متكررة. بعدين حددوا احتياجات "
                  "التدريب. الاحتياج هو الفجوة بين المستوى المطلوب والمستوى المثبت. عدّوا المؤهلين قصاد "
                  "المواقع المطلوبة. وردية فيكرام محتاجة أربع مشغلين فيرموير مؤهلين. عنده اتنين. يعني فجوة "
                  "اتنين. دوروا كويس على نقط الفشل الفردي, زي بالا في فوكس العدسة. إزاي تقفلوا الفجوة?",
    },
    {
        "key": "p08", "num": 8, "title": "Training Methods",
        "points": [("Structured on-the-job training", "بتدريب منظم في موقع الشغل"),
                   ("Independent assessor checks the result", "مقيّم مستقل"),
                   ("Dojo: safe practice off the line", "الـ Dojo منطقة"),
                   ("One Point Lessons for key points", "الـ One Point Lesson بتأكد")],
        "example": "Vikram's packing Dojo uses wrong labels and missing accessories on purpose.",
        "example_cue": "بتاع التغليف عند فيكرام",
        "script": "دربوا ناسكم بتدريب منظم في موقع الشغل. المدرب بيجهز, ويوري بالسرعة القياسية, وبعدين "
                  "المتدرب يتمرن مع ملاحظات. مقيّم مستقل بيراجع النتيجة. الـ Dojo منطقة تدريب برة الخط, "
                  "الناس تتمرن فيها بأمان. الـ Dojo بتاع التغليف عند فيكرام فيه ليبلات غلط وإكسسوارات ناقصة "
                  "بالقصد. الـ One Point Lesson بتأكد نقطة أساسية واحدة. وافتكروا تعلموا التصرف وقت "
                  "المشاكل, مش الخطوات العادية بس.",
    },
    {
        "key": "p09", "num": 9, "title": "The 90-Day Training Plan",
        "points": [("Days 1–30: map, define levels, assess", "في أول تلاتين يوم"),
                   ("Days 31–60: train the critical gaps", "في التلاتين اللي بعدهم"),
                   ("Days 61–90: certify backups, scale up", "في آخر تلاتين")],
        "example": "Vikram's first priority: get a second lens focus expert qualified.",
        "example_cue": "أولوية فيكرام",
        "script": "كل خطة تدريب محتاجة مسؤولين ومواعيد ونتيجة واضحة. دي نسخة تسعين يوم. في أول تلاتين يوم, "
                  "ارسموا المهارات, وحددوا المستويات, وقيّموا وضعكم. في التلاتين اللي بعدهم, دربوا على "
                  "الفجوات الحرجة, وأكدوا اللي طالعين لمستوى تلاتة. في آخر تلاتين, اعتمدوا البدلاء ووسعوا. "
                  "أولوية فيكرام كانت واضحة. تأهيل خبير تاني لفوكس العدسة. وأولويتكم إيه?",
    },
    {
        "key": "p10", "num": 10, "title": "Matrix KPIs",
        "points": [("تغطية التأهيل", "تغطية التأهيل بتسأل"),
                   ("إنجاز المهارات", "إنجاز المهارات بيتابع"),
                   ("نسبة التدريب المتبادل", "نسبة التدريب المتبادل بتعد"),
                   ("المؤهلات المنتهية", "وعدّوا المؤهلات المنتهية")],
        "example": "18 of 24 critical positions covered = 75%. Calculate it per shift.",
        "example_cue": "فيكرام مغطي تمنتاشر",
        "script": "قيسوا قدرة التحمل الحقيقية, مش ساعات التدريب. تغطية التأهيل بتسأل كام موقع مطلوب فيه شخص "
                  "مؤهل. إنجاز المهارات بيتابع الترقيات المخططة اللي اتأكدت. نسبة التدريب المتبادل بتعد "
                  "المؤهلين على شغلانتين أو أكتر. وعدّوا المؤهلات المنتهية. فيكرام مغطي تمنتاشر من أربعة "
                  "وعشرين موقع حرج. يعني خمسة وسبعين في المية. احسبوها لكل وردية, علشان شخص واحد مايقدرش "
                  "يغطي محطتين مع بعض.",
    },
    {
        "key": "p11", "num": 11, "title": "Worked Example: Vikram's Cell",
        "points": [("Asha: board assembly L4", "آشا مستوى أربعة"),
                   ("Chitra now joins Bala: lens focus L3", "شيترا انضمت"),
                   ("Chitra, Deepa: test L3+", "شيترا وديبا مؤهلين"),
                   ("Next priority: another focus backup", "طب الأولوية الجاية")],
        "example": "Focus + test at once: Bala on focus, Deepa on test. Chitra can't do both.",
        "example_cue": "طب مين يغطي الفوكس",
        "script": "مصفوفة فيكرام بعد تسعين يوم. آشا مستوى أربعة في تجميع البوردة. شيترا انضمت لبالا في "
                  "مستوى تلاتة على الفوكس. شيترا وديبا مؤهلين على الاختبار. طب مين يغطي الفوكس والاختبار مع "
                  "بعض? بالا للفوكس, وديبا للاختبار. شيترا ماتقدرش تعمل الاتنين. لو بالا غاب, شيترا تروح "
                  "للفوكس. طب الأولوية الجاية إيه? بديل تاني لفوكس العدسة.",
    },
    {
        "key": "p12", "num": 12, "title": "Link to Quality & Safety",
        "points": [("Level + authorization + SOP training", "إلا لما تلات حاجات"),
                   ("Each skill tied to its SOP revision", "اربطوا كل مهارة"),
                   ("Process change → reassess", "لما العملية تتغير"),
                   ("Training never replaces process design", "التدريب عمره ما يغني")],
        "example": "Vikram's firmware technician was L3 on the old recipe — the new one changed critical "
                   "steps, so he was reassessed.",
        "example_cue": "فني الفيرموير عند فيكرام",
        "script": "مصفوفة المهارات حماية للجودة. محدش يشتغل لوحده في خطوة حرجة إلا لما تلات حاجات تكون "
                  "سارية. مستواه وتصريحه وتدريبه على الـ SOP. اربطوا كل مهارة بإصدار الـ SOP بتاعها. لما "
                  "العملية تتغير, قيّموا تاني. فني الفيرموير عند فيكرام كان مستوى تلاتة في الوصفة القديمة. "
                  "الجديدة غيرت خطوات حرجة, فاتقيم. وافتكروا, التدريب عمره ما يغني عن تصميم عملية كويس. "
                  "السوفتوير يفيد?",
    },
    {
        "key": "p13", "num": 13, "title": "Digital Matrix & Visual Board",
        "points": [("Unique codes for people and skills", "استخدموا أكواد مميزة"),
                   ("Audit trail of every change", "واحتفظوا بسجل تدقيق"),
                   ("Reminders for expiring qualifications", "حطوا تنبيهات"),
                   ("No self-approval of critical skills", "ماتسيبوش حد يعتمد")],
        "example": "Vikram's dashboard warns him when an authorization is about to expire.",
        "example_cue": "لوحة فيكرام بتنبهه",
        "script": "أيوه, لو الداتا موثوقة. المصفوفة الرقمية بتربط التقييمات وإصدارات الـ SOP وخطط الورديات. "
                  "استخدموا أكواد مميزة للناس والمهارات, واحتفظوا بسجل تدقيق لكل تغيير. حطوا تنبيهات "
                  "للمؤهلات اللي قربت تخلص. ماتسيبوش حد يعتمد مهارته الحرجة بنفسه. لوحة فيكرام بتنبهه لما "
                  "تصريح يقرب يخلص. وده سؤال تدقيق. تقدروا توروا الدليل ورا أي تقييم مستوى تلاتة?",
    },
    {
        "key": "p14", "num": 14, "title": "Governance & Review",
        "points": [("Daily: qualified staffing at start-up", "كل يوم"),
                   ("Weekly: gaps, cross-training, overdue", "كل أسبوع"),
                   ("Monthly: coverage, people leaving", "كل شهر"),
                   ("Quarterly: assessor consistency", "كل ربع سنة")],
        "example": "Seniority and attendance don't equal qualification.",
        "example_cue": "الأقدمية والحضور",
        "script": "خلوا المصفوفة حية بمراجعة منتظمة. كل يوم, اتأكدوا إن المحطات الحرجة فيها مؤهلين في بداية "
                  "التشغيل. كل أسبوع, راجعوا الفجوات والتدريب المتبادل والتقييمات المتأخرة. كل شهر, بصوا "
                  "على التغطية وخطر إن الناس تمشي. كل ربع سنة, اتأكدوا إن المقيّمين بيقيموا زي بعض. وحدّثوا "
                  "المستويات لما القدرة تتغير فعلاً, مش حسب التقويم. الأقدمية والحضور مش تأهيل. جاهزين "
                  "تعملوا بتاعتكم?",
    },
    {
        "key": "p15", "num": 15, "title": "Templates & Audit",
        "points": [("Matrix: skill, SOP rev, level, expiry", "المصفوفة فيها"),
                   ("Assessment form: theory, cycles, safety", "استمارة التقييم"),
                   ("A training plan for each gap", "كل فجوة ليها"),
                   ("Audit cells against real work", "بعدين دققوا عليها")],
        "example": "Another supervisor should see who is qualified today, at a glance.",
        "example_cue": "أي مشرف تاني لازم يشوف",
        "script": "استخدموا قالب مضبوط للمصفوفة. المصفوفة فيها كل شخص ومهارة وإصدار الـ SOP والمستوى وتاريخ "
                  "التقييم والانتهاء. استمارة التقييم بتسجل النظري والدورات المراقبة وفحوص الأمان والنتيجة. "
                  "كل فجوة ليها خطة تدريب. بعدين دققوا عليها. اختاروا كام خانة, وقارنوا الدليل بالشغل "
                  "الفعلي. أي مشرف تاني لازم يشوف مين مؤهل النهارده بنظرة. ده نظام تحكم حي, مش ديكور.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Who does which job", "icon": "person"}, {"label": "Proven level", "icon": "check"},
        {"label": "The gaps", "icon": "warning", "tone": "bad"},
        {"label": "Not attendance", "icon": "cross", "tone": "bad"}]},
    "p02": {"type": "icons", "items": [
        {"label": "Staffing, absences", "icon": "calendar"},
        {"label": "Competence on critical steps", "icon": "shield"},
        {"label": "A path to grow", "icon": "chartUp", "tone": "good"}]},
    "p03": {"type": "matrix", "cols": ["Lens", "Fasten", "Test", "Pack"], "note": "Illustration: each cell is a proven level", "items": [
        {"label": "Person A", "cells": [3, 4, 2, None], "with": 0},
        {"label": "Person B", "cells": [1, 3, 3, 2], "with": 1},
        {"label": "Person C", "cells": [None, 2, 4, 3], "with": 2}]},
    "p04": {"type": "steps", "items": [
        {"label": "Not trained", "sub": "L0"}, {"label": "Understands", "sub": "L1"},
        {"label": "Supervised", "sub": "L2"}, {"label": "Works alone", "sub": "L3"},
        {"label": "Trains others", "sub": "L4"}]},
    "p05": {"type": "flow", "items": [
        {"label": "Map every step + SOP", "icon": "clipboard"},
        {"label": "Flag safety, quality, customer", "icon": "warning"},
        {"label": "Rate impact, difficulty, backups", "icon": "scale"},
        {"label": "Minimum qualified per shift", "icon": "person", "tone": "good"}],
        "then": {"type": "icons", "with": "example", "items": [
            {"label": "Lens focus", "sub": "Highest risk", "icon": "camera", "tone": "bad", "with": "example"},
            {"label": "Firmware flashing", "sub": "Highest risk", "icon": "chip", "tone": "bad", "with": "example"},
            {"label": "Carton handling", "sub": "Lower", "icon": "box", "with": "example"}]}},
    "p06": {"type": "icons", "items": [
        {"label": "Brief theory check", "icon": "clipboard", "with": 0},
        {"label": "Real cycles + one abnormal", "icon": "search", "with": 1},
        {"label": "Date, assessor, result", "icon": "calendar", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Theory: passed", "icon": "clipboard", "tone": "good", "with": "example"},
            {"label": "Real work: missed failed scans", "icon": "search", "tone": "bad", "with": "example"},
            {"label": "She stays at level 2", "icon": "person", "with": "example"}]}},
    "p07": {"type": "icons", "items": [
        {"label": "Reassess after changes", "icon": "sequence", "with": 0},
        {"label": "Need = required − proven", "icon": "count", "with": 1}],
        "then": {"type": "bars", "label": "", "note": "A gap of 2", "unit": "qualified firmware operators per shift", "with": "example", "items": [
            {"label": "Needed", "value": 4, "with": "example"},
            {"label": "Have", "value": 2, "tone": "bad", "with": "example"}]}},
    "p08": {"type": "icons", "items": [
        {"label": "On-the-job training", "icon": "person"}, {"label": "Independent assessor", "icon": "shield"},
        {"label": "Dojo", "sub": "Safe practice off the line", "icon": "tray"}, {"label": "One Point Lesson", "icon": "clipboard"}]},
    "p09": {"type": "timeline", "items": [
        {"label": "Map skills, define levels, assess", "sub": "Days 1–30", "icon": "clipboard"},
        {"label": "Train the critical gaps", "sub": "31–60", "icon": "person"},
        {"label": "Certify backups, scale up", "sub": "61–90", "icon": "check"}]},
    "p10": {"type": "icons", "items": [
        {"label": "Qualification coverage", "icon": "count"}, {"label": "Skill attainment", "icon": "chartUp"},
        {"label": "Cross-training rate", "icon": "sequence"}, {"label": "Expired qualifications", "icon": "clock", "tone": "bad"}],
        "then": {"type": "stat", "value": 75, "suffix": "%", "icon": "person", "label": "of critical positions covered",
                 "unit": "18 of 24: calculate it per shift", "with": "example"}},
    "p11": {"type": "matrix", "cols": ["Board", "Focus", "Test"], "note": "After 90 days. Focus + test at once: Bala and Deepa. Next: another focus backup.", "items": [
        {"label": "Asha", "cells": [4, None, None], "with": 0},
        {"label": "Bala", "cells": [None, 3, None], "with": 1},
        {"label": "Chitra", "cells": [None, 3, 3], "with": 1},
        {"label": "Deepa", "cells": [None, None, 3], "with": 2}]},
    "p12": {"type": "icons", "items": [
        {"label": "Level", "icon": "person", "with": 0}, {"label": "Authorization", "icon": "key", "with": 0},
        {"label": "SOP training", "icon": "clipboard", "with": 0},
        {"label": "Process change: reassess", "icon": "sequence", "with": 2}]},
    "p13": {"type": "icons", "items": [
        {"label": "Unique codes", "icon": "barcode"}, {"label": "Audit trail", "icon": "sequence"},
        {"label": "Expiry reminders", "icon": "clock"}, {"label": "No self-approval", "icon": "cross", "tone": "bad"}]},
    "p14": {"type": "timeline", "items": [
        {"label": "Qualified staffing at start-up", "sub": "Daily", "icon": "person"},
        {"label": "Gaps, cross-training, overdue", "sub": "Weekly", "icon": "calendar"},
        {"label": "Coverage, people leaving", "sub": "Monthly", "icon": "chartUp"},
        {"label": "Assessor consistency", "sub": "Quarterly", "icon": "scale"}]},
    "p15": {"type": "doc", "items": [
        {"label": "Skill matrix · Cell 2 · Rev C", "icon": "label", "with": 0},
        {"label": "Skill · SOP rev · level · expiry", "icon": "clipboard", "with": 0},
        {"label": "Assessment: theory, cycles, safety", "icon": "test", "with": 1},
        {"label": "A training plan for each gap", "icon": "calendar", "with": 2},
        {"label": "Audited against real work", "icon": "search", "with": 3}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p07",
        "question": "An operator has finished the training course but hasn't been assessed yet. Can they be "
                    "counted as L3?",
        "options": ["Yes — the course is complete", "No — L3 needs demonstrated, assessed performance",
                    "Yes, if they've worked there a long time"],
        "correct": 1,
        "explanation": "Attendance and seniority aren't competence. Level 3 means independent performance proven "
                       "by an assessment with evidence.",
        "q_script": "سؤال سريع. مشغل خلص كورس التدريب, بس لسه ماتقيمش. ينفع يتحسب مستوى تلاتة? خدوا كام "
                    "ثانية.",
        "a_script": "لأ. مستوى تلاتة محتاج أداء اتقيم واتثبت. حضور كورس مش زي إنك تكون مؤهل.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "Only one person on the shift is qualified on lens focus, and output depends on it. What "
                    "should the cell leader do FIRST?",
        "options": ["Train everyone on every skill", "Qualify a backup for lens focus as the top priority",
                    "Ask the expert never to take leave", "Train low-risk skills first because they're quicker"],
        "correct": 1,
        "explanation": "A single-point dependency on a critical skill is the biggest risk. Prioritize qualifying "
                       "a backup there, then widen cross-training.",
        "q_script": "كمان واحد, وده سيناريو. شخص واحد بس في الوردية مؤهل على فوكس العدسة, والخلية كلها معتمدة "
                    "عليه. قائد الخلية يعمل إيه الأول? فكروا شوية.",
        "a_script": "أهّلوا بديل لفوكس العدسة الأول. نقطة الفشل الفردي في مهارة حرجة أكبر خطر. بعدين وسّعوا "
                    "التدريب المتبادل.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
