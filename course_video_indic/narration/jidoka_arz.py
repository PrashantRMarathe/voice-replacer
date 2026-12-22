"""jidoka in Egyptian Arabic, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Egyptian Arabic neural female voice (ar-EG-SalmaNeural).

  bash tools/build_hindi.sh jidoka_arz --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "jd_arz"
NAME = "jidoka_arz"
LANG = "arz"
VOICE = "ar-EG-SalmaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Egyptian Arabic script for the voice. Longest first.
SPOKEN = {
    "Sakichi Toyoda": "ساكيتشي تويودا",
    "Poka Yoke": "بوكا يوكي",
    "Jidoka": "جيدوكا",
    "Kaizen": "كايزن",
    "Andon": "أندون",
    "PFMEA": "بي إف إم إي إيه",
    "SOP": "إس أو بي",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "ماكينة اللصق اشتغلت طول الليل تمام. بس البزبوز كان نصه مسدود. الصبح, مية وأربعين جهاز "
    "مراقبة مرضى كان خط الغرا فيهم رفيع. حصلت معاكم? في الدرس ده هتتعلموا الـ Jidoka, أتمتة "
    "بلمسة إنسان. هتشوفوا إزاي العملية تكتشف المشكلة, وتقف لوحدها, وتطلب مساعدة, قبل ما "
    "العيوب تتراكم. هنتابع أنجالي, مهندسة عمليات على خط أجهزة مراقبة."
)
OUTRO_SCRIPT = (
    "يبقى, تلات حاجات تفتكروها. حددوا الطبيعي الأول, علشان العملية تعرف الغلط شكله إيه. "
    "اكتشفوا ووقفوا واحجزوا عند المصدر, وماتعدوش عيب أبدًا. واعتبروا كل وقفة درس, وصلحوا "
    "السبب الجذري علشان مايتكررش. مهمتكم الأسبوع ده. اختاروا عملية أوتوماتيك, واكتبوا إيه "
    "اللي المفروض يوقفها. شغل عظيم. الدرس الجاي هتتعلموا Kaizen."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Jidoka Is",
        "points": [("Detect an abnormality", "بتكتشف الحالة الغلط"),
                   ("Stop or contain", "بتوقف الشغل أو تحجزه"),
                   ("Correct, then prevent", "بعدين الناس تصلحه")],
        "example": "Anjali's dispenser seals the front bezel of every patient monitor.",
        "example_cue": "تحدي أنجالي",
        "script": "الـ Jidoka اسمها أتمتة بلمسة إنسان. يعني عملية بتكتشف الحالة الغلط لوحدها. بتوقف الشغل "
                  "أو تحجزه, فمفيش عيب يعدي. بعدين الناس تصلحه, وتمنع إنه يتكرر. تحدي أنجالي كان ماكينة "
                  "لصق. بتقفل الإطار الأمامي لكل جهاز. طب إيه اللي بيتغير مع Jidoka?",
    },
    {
        "key": "p02", "num": 2, "title": "Without and With Jidoka",
        "points": [("Defects travel vs caught at source", "من غير Jidoka, العيب"),
                   ("Hesitation vs clear stop rules", "الناس بتتردد"),
                   ("Inspection vs built-in quality", "والجودة معتمدة")],
        "example": "Without it: 140 thin seals, found at leak test the next morning.",
        "example_cue": "من غيرها",
        "script": "من غير Jidoka, العيب يعدي على محطات كتير قبل ما حد يشوفه. الناس بتتردد توقف, محدش قالهم "
                  "ينفع. الفرز بيبقى روتين, والجودة معتمدة على الفحص النهائي. بالـ Jidoka, بيتمسك جنب "
                  "مصدره. قواعد الوقوف واضحة, والجودة جوه العملية. من غيرها, أنجالي لقت مية وأربعين خط غرا "
                  "رفيع تاني يوم. الفكرة دي بدأت منين?",
    },
    {
        "key": "p03", "num": 3, "title": "Where It Came From",
        "points": [("Sakichi Toyoda's automatic loom", "ترجع لنول Sakichi Toyoda"),
                   ("It stopped when a thread broke", "بيقف لوحده"),
                   ("One of the two pillars of TPS", "عمود من عمودين")],
        "example": "Just-in-Time moves material well. Jidoka makes sure it doesn't move defects well.",
        "example_cue": "الربط كده",
        "script": "ترجع لنول Sakichi Toyoda الأوتوماتيك. الذكاء مكانش في السرعة. النول كان بيقف لوحده لما "
                  "خيط يتقطع, بدل ما ينسج قماش بايظ. الفكرة دي بقت عمود من عمودين نظام إنتاج تويوتا. الربط "
                  "كده. التوريد في وقته بينقل الخامات بكفاءة. الـ Jidoka بتضمن إنكم ماتنقلوش عيوب بكفاءة. "
                  "يعني ناس أقل?",
    },
    {
        "key": "p04", "num": 4, "title": "People Still Matter",
        "points": [("Machines watch, people think", "المكن بيراقب"),
                   ("One person can run several machines", "شخص واحد يقدر"),
                   ("Judgment, repair, improvement", "في الحكم")],
        "example": "Anjali's operator used to stare at the bead all shift. Now she runs two stations.",
        "example_cue": "عاملة أنجالي",
        "script": "لأ. الـ Jidoka مابتشيلش ناس. المكن بيراقب, والناس بتفكر. علشان المكنة بتنبه لما تحتاج "
                  "مساعدة, شخص واحد يقدر يتابع كذا مكنة. وقته يروح في الحكم والتصليح والمعايير والتحسين. "
                  "عاملة أنجالي كانت بتبحلق في خط الغرا طول الوردية. دلوقتي بتشغل محطتين وبتحل مشاكل. "
                  "الدورة بتمشي إزاي?",
    },
    {
        "key": "p05", "num": 5, "title": "Step 1: Detect",
        "points": [("Define normal first", "تحددوا الطبيعي"),
                   ("Then sense the deviation", "تحسوا لما"),
                   ("Sensors, checks, tests, monitors", "حساسات, رؤية")],
        "example": "Normal bead: 2.0 to 2.4 mm wide, no gaps.",
        "example_cue": "عند أنجالي",
        "script": "الدورة أربع خطوات. اكتشف, وقف, صلح, وامنع. الاكتشاف محتاج حاجة الأول. لازم تحددوا "
                  "الطبيعي. مش هتحسوا بالغلط غير لما تعرفوا الصح شكله إيه. بعدين تحسوا لما العملية تبعد "
                  "عنه. حساسات, رؤية, اختبارات, مراقبة عزم, وفحص العامل. عند أنجالي, الطبيعي خط عرضه من "
                  "اتنين لاتنين وأربعة من عشرة مللي, من غير فراغات. وبعدين?",
    },
    {
        "key": "p06", "num": 6, "title": "Steps 2 to 4: Stop, Correct, Prevent",
        "points": [("Stop or contain to match the risk", "وقف أو احجز"),
                   ("Correct: restore the standard", "التصليح يعني"),
                   ("Prevent: remove the root cause", "المنع يعني")],
        "example": "Correcting isn't the same as preventing. A cleaned nozzle can block again.",
        "example_cue": "افتكروا",
        "script": "وقف أو احجز, على قد الخطر. ممكن وقفة مكنة, قفل محطة, حجز وحدة, أو منع معاملة. التصليح "
                  "يعني ترجعوا المعيار المعتمد, وتلاقوا المنتج المتأثر. المنع يعني تشيلوا السبب الجذري, "
                  "وتحدثوا المعيار. افتكروا. التصليح مش منع. البزبوز النضيف ممكن يتسد بكرة. طب ده يفرق إزاي "
                  "عن الأتمتة?",
    },
    {
        "key": "p07", "num": 7, "title": "Jidoka vs Plain Automation",
        "points": [("Automation does the work", "الأتمتة العادية"),
                   ("Jidoka also judges the work", "الـ Jidoka بتضيف"),
                   ("Fast machines make fast defects", "المكنة السريعة")],
        "example": "Anjali's dispenser: fully automatic, but blind. It kept dispensing all night.",
        "example_cue": "ماكينة أنجالي",
        "script": "الأتمتة العادية بتعمل الشغل. الـ Jidoka بتضيف حكم على الشغل. المكنة العادية تفضل شغالة, "
                  "إلا لو حاجة اتزنقت. مكنة الـ Jidoka تقف لما تشوف حالة غلط محددة, وتنادي حد. والخطر هنا. "
                  "المكنة السريعة بتعمل عيوب بسرعة. ماكينة أنجالي كانت أوتوماتيك بالكامل, بس عامية. لصقت "
                  "خطوط رفيعة طول الليل. إيه المبادئ?",
    },
    {
        "key": "p08", "num": 8, "title": "Core Principles",
        "points": [("No defect forward", "مفيش عيب يعدي"),
                   ("No abnormality hidden", "مفيش حالة غلط تستخبى"),
                   ("No repeat accepted without action", "مفيش مشكلة متكررة")],
        "example": "Three questions: what's normal? How do we detect a deviation? What happens next?",
        "example_cue": "اسألوا تلات أسئلة",
        "script": "افتكروا تلات قواعد. مفيش عيب يعدي. مفيش حالة غلط تستخبى. مفيش مشكلة متكررة تتقبل من غير "
                  "تصرف. استخدموا اكتشاف المكنة وحكم الإنسان مع بعض. وماتشغلوش تاني من غير ما تتعلموا. كل "
                  "وقفة تسيب العملية أقوى. اسألوا تلات أسئلة. إيه الطبيعي? هنكتشف الانحراف إزاي? وإيه اللي "
                  "يحصل بعدها بالظبط? تقدروا تجاوبوا لخطكم?",
    },
    {
        "key": "p09", "num": 9, "title": "Andon",
        "points": [("Green: normal", "الأخضر يعني"),
                   ("Yellow: help needed", "الأصفر يعني"),
                   ("Red: stop, contain, escalate", "الأحمر يعني")],
        "example": "Anjali's rule: the team leader answers a yellow within two minutes.",
        "example_cue": "على خط أنجالي",
        "script": "الـ Andon بيبين المشاكل, بنور أو صوت أو شاشات. الأخضر يعني طبيعي, كملوا على المعيار. "
                  "الأصفر يعني محتاجين مساعدة, والقائد ييجي بسرعة. الأحمر يعني حالة خطيرة. وقفوا بأمان, "
                  "احجزوا, وصعّدوا. بعدين دوروا على آخر وحدة سليمة. على خط أنجالي, قائد الفريق بيرد على أي "
                  "أصفر في دقيقتين. المساعدة بتوصل خطكم في قد إيه?",
    },
    {
        "key": "p10", "num": 10, "title": "An Andon Culture",
        "points": [("A call is useful information", "نداء Andon حقيقي"),
                   ("Never punish a stop", "ماتعاقبوش"),
                   ("Calls may rise at first", "النداءات بتزيد")],
        "example": "Andon calls doubled in month one, then halved by month three.",
        "example_cue": "على خط أنجالي",
        "script": "الـ Andon بيشتغل بس لو الناس واثقة فيه. نداء Andon حقيقي معلومة مفيدة, مش إزعاج. "
                  "ماتعاقبوش على وقفة, وإلا الناس هتخبي المشاكل علشان الإنتاج. واستنوا مفاجأة. لما المشاكل "
                  "تبان, النداءات بتزيد في الأول. على خط أنجالي, نداءات Andon اتضاعفت أول شهر. في تالت شهر, "
                  "اتنصت, علشان الأسباب بتتصلح. فريقكم هينادي?",
    },
    {
        "key": "p11", "num": 11, "title": "Strongest Controls First",
        "points": [("Eliminate, or prevent by design", "الأول, الغوا"),
                   ("Detect and stop immediately", "بعدها, اكتشفوا"),
                   ("Warnings and inspection last", "التحذيرات بعد كده")],
        "example": "Good poka yoke: simple, close to the source, hard to bypass, easy to challenge-test.",
        "example_cue": "الـ Poka",
        "script": "استخدموا أقوى تحكم تقدروا عليه. الأول, الغوا فرصة الغلط, أو امنعوه بالتصميم. بعدها, "
                  "اكتشفوا الغلط ووقفوا فورًا. التحذيرات بعد كده, والفحص اللي بعد كده كحماية زيادة بس. الـ "
                  "Poka Yoke الكويس بسيط, قريب من المصدر, وصعب تتحايلوا عليه. وسهل تختبروه كل وردية. طب "
                  "أنجالي عملت إيه?",
    },
    {
        "key": "p12", "num": 12, "title": "Anjali's Jidoka Station",
        "points": [("A sensor measures every bead", "بيقيس كل خط"),
                   ("Out of limits: dispenser stops", "الماكينة تقف"),
                   ("Andon, and hold to the last good unit", "الـ Andon بينادي")],
        "example": "First real stop: one monitor affected, not 140.",
        "example_cue": "أول وقفة حقيقية",
        "script": "ركبت حساس رؤية بيقيس كل خط, بعد اللصق على طول. لو العرض طلع برة الحدود, الماكينة تقف, "
                  "والوحدة تتحجز. الـ Andon بينادي قائد الفريق. كل حاجة من آخر وحدة سليمة بتتفحص. أول وقفة "
                  "حقيقية جت بعد أسبوعين. جهاز واحد اتأثر, مش مية وأربعين. بس البزبوز اتسد ليه?",
    },
    {
        "key": "p13", "num": 13, "title": "Root Cause After the Stop",
        "points": [("Stopping reveals; analysis improves", "الوقوف بيكشف"),
                   ("Ask why, with evidence", "البزبوز اتسد ليه"),
                   ("Fix it, then standardize", "فضافت تنضيف")],
        "example": "Adhesive cured in the nozzle during breaks. No purge step in the standard.",
        "example_cue": "الغرا نشف",
        "script": "الوقوف بيكشف المشكلة. تحليل السبب الجذري بيحولها لتحسين. البزبوز اتسد ليه? الغرا نشف "
                  "جواه في البريكات. ليه? مكانش فيه تنضيف بعد الوقفة. ليه? المعيار ماغطاش البريكات. فضافت "
                  "تنضيف أوتوماتيك بعد أي وقفة, ومراقبة ضغط. واتحدث الـ PFMEA والـ SOP كمان. هتقيسوا النجاح "
                  "إزاي?",
    },
    {
        "key": "p14", "num": 14, "title": "Measure the Right Things",
        "points": [("First pass yield and escapes", "راقبوا العائد من أول مرة"),
                   ("زمن استجابة Andon", "زمن استجابة Andon"),
                   ("Repeat abnormalities", "الحالات المتكررة")],
        "example": "First pass yield: 97.5% → 99.0%. Escapes: zero in 90 days.",
        "example_cue": "نتايج أنجالي",
        "script": "قيسوا الاستجابة والتكرار, مش عدد الوقفات بس. راقبوا العائد من أول مرة, والعيوب اللي توصل "
                  "للعميل. تابعوا زمن استجابة Andon, من النداء لحد ما المساعدة توصل. وراقبوا الحالات "
                  "المتكررة. لازم تقل. نتايج أنجالي واضحة. العائد من أول مرة زاد نقطة ونص, لتسعة وتسعين في "
                  "المية. ولا خط غرا معيوب عدى في تسعين يوم. مين بيخلي ده يشتغل?",
    },
    {
        "key": "p15", "num": 15, "title": "Roles and Your Roadmap",
        "points": [("Operators detect, call and stop", "العمال يكتشفوا"),
                   ("Leaders respond and restore", "القادة يردوا"),
                   ("A 30-60-90 day rollout", "طبقوها")],
        "example": "Days 0–30: define abnormal. 31–60: detect and train. 61–90: fix top repeats.",
        "example_cue": "في أول تلاتين يوم",
        "script": "كل واحد له دور. العمال يكتشفوا, ينادوا, يوقفوا, ويدوا حقايق. القادة يردوا بسرعة ويرجعوا "
                  "المعيار. الصيانة تخلي الحساسات والأقفال شغالة, والإدارة تحمي حق الوقوف. طبقوها في تسعين "
                  "يوم. في أول تلاتين يوم, حددوا الغلط واختاروا تجربة. بعدين ابنوا الاكتشاف ودربوا. "
                  "وأخيرًا, صلحوا أكتر الأسباب تكرارًا. هتبدأوا منين?",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "flow", "items": [
        {"label": "Detect", "icon": "sensor", "with": 0},
        {"label": "Stop", "icon": "lock", "with": 1},
        {"label": "Correct", "icon": "wrench", "with": 2},
        {"label": "Prevent", "icon": "shield", "tone": "good", "with": 2}]},
    "p02": {"type": "versus", "items": [
        {"label": "Without Jidoka", "sub": "Defects travel, found later", "icon": "cross", "tone": "bad", "with": 0},
        {"label": "With Jidoka", "sub": "Caught at the source", "icon": "check", "tone": "good", "with": 2}],
        "then": {"type": "stat", "value": 140, "icon": "warning", "label": "thin seals by morning",
                 "unit": "found at leak test", "with": "example"}},
    "p03": {"type": "timeline", "items": [
        {"label": "Loom stops on a broken thread", "sub": "Early 1900s", "icon": "gear", "with": 0},
        {"label": "Pillar of TPS", "sub": "TPS", "icon": "stack", "with": 2},
        {"label": "No defects moved on", "sub": "Today", "icon": "shield", "tone": "good", "with": "example"}]},
    "p04": {"type": "versus", "items": [
        {"label": "Watching one machine", "sub": "All shift", "icon": "search", "tone": "bad", "with": 0},
        {"label": "Running two stations", "sub": "And solving problems", "icon": "person", "tone": "good", "with": "example"}]},
    "p05": {"type": "icons", "items": [
        {"label": "Define normal", "icon": "clipboard", "with": 0},
        {"label": "Sense the drift", "icon": "sensor", "with": 1},
        {"label": "Tests, monitors", "icon": "test", "with": 2}],
        "then": {"type": "stat", "value": 2.0, "decimals": 1, "suffix": "–2.4 mm", "icon": "pin", "label": "normal bead width",
                 "unit": "no gaps", "with": "example"}},
    "p06": {"type": "steps", "items": [
        {"label": "Stop or contain", "with": 0},
        {"label": "Correct", "with": 1},
        {"label": "Prevent", "with": 2}]},
    "p07": {"type": "versus", "items": [
        {"label": "Plain automation", "sub": "Kept dispensing all night", "icon": "gear", "tone": "bad", "with": 0},
        {"label": "Jidoka", "sub": "Stops and calls", "icon": "sensor", "tone": "good", "with": 1}]},
    "p08": {"type": "icons", "items": [
        {"label": "No defect forward", "icon": "lock", "with": 0},
        {"label": "No abnormality hidden", "icon": "search", "with": 1},
        {"label": "No repeat without action", "icon": "key", "tone": "good", "with": 2}]},
    "p09": {"type": "icons", "items": [
        {"label": "Green: normal", "sub": "Keep to standard", "icon": "check", "tone": "good", "with": 0},
        {"label": "Yellow: help", "sub": "Leader comes fast", "icon": "person", "with": 1},
        {"label": "Red: stop", "sub": "Contain, escalate", "icon": "warning", "tone": "bad", "with": 2}]},
    "p10": {"type": "bars", "label": "", "note": "Andon calls per week", "with": 2, "items": [
        {"label": "Before", "value": 10, "with": 2},
        {"label": "Month 1", "value": 20, "with": "example"},
        {"label": "Month 3", "value": 10, "tone": "good", "with": "example"}]},
    "p11": {"type": "ladder", "top": "STRONGEST", "bottom": "WEAKEST", "items": [
        {"label": "Eliminate or prevent", "icon": "shape", "with": 0},
        {"label": "Detect and stop", "icon": "sensor", "with": 1},
        {"label": "Warn", "icon": "warning", "with": 2},
        {"label": "Inspect later", "icon": "search", "with": 2}]},
    "p12": {"type": "flow", "items": [
        {"label": "Sensor checks every bead", "icon": "sensor", "with": 0},
        {"label": "Dispenser stops", "icon": "lock", "with": 1},
        {"label": "Andon, hold to last good", "icon": "warning", "with": 2}],
        "then": {"type": "compare", "before": {"label": "Before", "value": 140}, "after": {"label": "With Jidoka", "value": 1},
                 "unit": "monitors affected per nozzle problem", "with": "example"}},
    "p13": {"type": "steps", "items": [
        {"label": "Nozzle blocked", "with": 1},
        {"label": "Adhesive cured in breaks", "with": "example"},
        {"label": "No purge step", "with": "example"},
        {"label": "Auto-purge + pressure monitor", "with": 2}]},
    "p14": {"type": "compare", "before": {"label": "Before", "value": 97.5}, "after": {"label": "After", "value": 99.0},
            "decimals": 1, "suffix": "%", "unit": "first pass yield", "note": "Zero escapes in 90 days", "with": "example"},
    "p15": {"type": "timeline", "items": [
        {"label": "Define abnormal, pilot", "sub": "Days 0–30", "icon": "clipboard", "with": 2},
        {"label": "Detect, train", "sub": "31–60", "icon": "sensor", "with": 2},
        {"label": "Fix top repeats", "sub": "61–90", "icon": "check", "tone": "good", "with": 2}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "What makes Jidoka different from ordinary automation?",
        "options": ["It runs faster",
                    "It detects a defined abnormality, stops, and calls a person",
                    "It needs no people at all"],
        "correct": 1,
        "explanation": "Automation does the work; Jidoka also judges it. It stops on a defined abnormality and "
                       "signals for human help, so defects don't multiply.",
        "q_script": "سؤال سريع. إيه اللي بيفرق الـ Jidoka عن الأتمتة العادية? خدوا ثواني.",
        "a_script": "التانية. بتكتشف حالة غلط محددة, وتقف لوحدها, وتنادي حد. فالعيوب ماتتضاعفش.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "An operator sees an abnormal seal, but the line is behind target. What should she do?",
        "options": ["Keep going and report it at the end of the shift",
                    "Call Andon and hold the unit, as the stop rules say",
                    "Fix it quietly herself and carry on"],
        "correct": 1,
        "explanation": "No defect forward, no abnormality hidden. Calling Andon and holding the unit protects "
                       "the customer, even when output is behind.",
        "q_script": "كمان سؤال, وده موقف. عاملة شافت لزقة غلط, بس الخط متأخر عن الهدف. تعمل إيه? فكروا.",
        "a_script": "تنادي Andon وتحجز الوحدة, زي ما قواعد الوقوف بتقول. مفيش عيب يعدي, ولا حالة غلط تستخبى, "
                    "حتى لو الإنتاج متأخر.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
