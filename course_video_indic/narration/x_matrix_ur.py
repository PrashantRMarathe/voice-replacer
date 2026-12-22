"""x_matrix in Urdu, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Urdu neural female voice (ur-PK-UzmaNeural).

  bash tools/build_hindi.sh x_matrix_ur --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "xm_ur"
NAME = "x_matrix_ur"
LANG = "ur"
VOICE = "ur-PK-UzmaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Urdu script for the voice. Longest first.
SPOKEN = {
    "Hoshin Kanri": "ہوشن کانری",
    "X-Matrix": "ایکس میٹرکس",
    "Yamazumi": "یامازومی",
    "Kaizen": "کائیزن",
    "RACI": "ریسی",
    "KPI": "کے پی آئی",
    "BOM": "بی او ایم",
    "SMED": "ایس میڈ",
    "IT": "آئی ٹی",
    "Plan": "پلان",
    "Check": "چیک",
    "Act": "ایکٹ",
    "Do": "ڈو",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "چالیس بہتری کے پروجیکٹ. ہر ٹیم مصروف. پھر بھی ڈیلیوری ہر سہ ماہی پیچھے رہی. جانی پہچانی "
    "بات ہے نا? اس سبق میں آپ X-Matrix سیکھیں گے, جو Hoshin Kanri کا ایک صفحے والا دل ہے. آپ "
    "دیکھیں گے کہ چند بڑے اہداف کو ان پروجیکٹس اور اعداد سے کیسے جوڑیں جو انہیں ثابت کرتے "
    "ہیں. ہم الیکٹرانکس پلانٹ کے آپریشنز ہیڈ ارجُن کو دیکھیں گے, جو مصروف پورٹ فولیو کو مرکوز "
    "بناتے ہیں."
)
OUTRO_SCRIPT = (
    "تو تین باتیں یاد رکھیں. چند اصل ترجیحات چنیں, خواہشوں کی فہرست نہیں. ہر ہدف کو ایک "
    "پروجیکٹ, ایک KPI اور ایک مالک سے جوڑیں. اور ایمانداری سے جائزہ لیں, کیونکہ نمبر بدلنے "
    "چاہئیں, صرف چارٹ نہیں. اس ہفتے کا کام یہ ہے. اپنے شعبے کا ایک مقصد نتیجے کی صورت میں "
    "لکھیں, سرگرمی کی نہیں. سبق مکمل کرنے پر شاباش. اگلی بار آپ Yamazumi سیکھیں گے, یعنی اپنی "
    "لائن پر کام کا توازن."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "X-Matrix & Hoshin Kanri",
        "points": [("Your whole strategy on one page", "آپ کی پوری حکمتِ عملی"),
                   ("Objectives → goals → projects → targets → owners", "یہ طویل مدتی مقاصد"),
                   ("A short list of real actions", "اس کا کام"),
                   ("Not a chart for the wall", "یہ دیوار پر")],
        "example": "Arjun wants reliable delivery and fewer defects. Can he trace that goal to work on the "
                   "floor?",
        "example_cue": "ارجُن قابلِ بھروسا ڈیلیوری",
        "script": "بنیادی بات یہ ہے. X-Matrix آپ کی پوری حکمتِ عملی ایک صفحے پر رکھتا ہے. یہ طویل مدتی "
                  "مقاصد, اس سال کے اہداف, بہتری کے پروجیکٹس, قابلِ پیمائش ٹارگٹس اور ان کے ذمہ داروں کو "
                  "جوڑتا ہے. اس کا کام حکمتِ عملی کو اصل اقدامات کی مختصر فہرست بنانا ہے. یہ دیوار پر "
                  "لٹکانے والا رنگین چارٹ نہیں. ارجُن قابلِ بھروسا ڈیلیوری اور کم نقائص چاہتے ہیں. کیا وہ "
                  "اس ہدف کو فلور کے کام تک جوڑ سکتے ہیں? پہلے, یہ طریقہ آیا کہاں سے?",
    },
    {
        "key": "p02", "num": 2, "title": "Origins & Alignment",
        "points": [("Hoshin Kanri: direction management", "موٹے طور پر"),
                   ("Aligns direction with daily work", "یہ آپ کی منزل"),
                   ("Limit priorities to what you can resource", "اس لیے ترجیحات"),
                   ("Two-way, not top-down", "اور بات چیت")],
        "example": "Arjun's site ran dozens of local Kaizens — only a few truly helped customer delivery.",
        "example_cue": "ان کی سائٹ پر",
        "script": "Hoshin Kanri ایک جاپانی طریقہ ہے. موٹے طور پر اس کا مطلب ہے سمت کا انتظام. یہ آپ کی منزل "
                  "کو روزمرہ کے اصل کام سے ہم آہنگ کرتا ہے. X-Matrix بس اسی ہم آہنگی کی تصویر ہے. ارجُن کو "
                  "یہ جال ملا. ان کی سائٹ پر درجنوں مقامی Kaizen چل رہے تھے. صرف چند نے واقعی کسٹمر ڈیلیوری "
                  "میں مدد کی. اس لیے ترجیحات اتنی رکھیں جتنے وسائل ہوں. اور بات چیت دو طرفہ رکھیں, صرف "
                  "اوپر سے نیچے نہیں. اب صفحے پر کیا آتا ہے?",
    },
    {
        "key": "p03", "num": 3, "title": "Four Core Quadrants",
        "points": [("Breakthrough objectives: 3–5 years", "پہلا, بریک تھرو مقاصد"),
                   ("Annual objectives: this year", "دوسرا, سالانہ مقاصد"),
                   ("Improvement projects", "تیسرا, بہتری کے پروجیکٹس"),
                   ("KPIs and targets: the proof", "چوتھا, KPI اور ٹارگٹس")],
        "example": "Arjun's chain runs from world-class quality down to one yield target.",
        "example_cue": "ارجُن کی کڑی",
        "script": "عام X-Matrix کے چار جڑے ہوئے حصے ہوتے ہیں. پہلا, بریک تھرو مقاصد, تین سے پانچ سال آگے "
                  "کے. دوسرا, سالانہ مقاصد, اس سال کی ضروری پیش رفت. تیسرا, بہتری کے پروجیکٹس, وہ کام جو "
                  "کارکردگی بدلتا ہے. چوتھا, KPI اور ٹارگٹس, ثبوت کہ یہ کام کر رہا ہے. ساتھ میں ذمہ داری کے "
                  "خانے میں مالکان ہوتے ہیں. ترتیب ٹیمپلیٹ کے حساب سے بدلتی ہے, اس لیے ہمیشہ لیجنڈ لکھیں. "
                  "ارجُن کی کڑی عالمی معیار کی کوالٹی سے ایک ییلڈ ٹارگٹ تک جاتی ہے. آئیے اوپر سے شروع کریں.",
    },
    {
        "key": "p04", "num": 4, "title": "Breakthrough Objectives",
        "points": [("A few big outcomes: 3 to 5", "تین سے پانچ چنیں"),
                   ("Result, horizon, today's baseline", "نتیجہ, مدت"),
                   ("Check for goals that fight", "اور دیکھیں کہ")],
        "example": "Arjun's outcome: cut customer returns by two thirds, while output grows.",
        "example_cue": "ارجُن نے ایک واضح نتیجہ",
        "script": "بریک تھرو مقاصد چند بڑے نتائج بتاتے ہیں, روزمرہ کی عام بہتری سے آگے. تین سے پانچ چنیں, "
                  "خواہشوں کی فہرست نہیں. نتیجہ, مدت اور آج کی بنیادی سطح لکھیں. اور دیکھیں کہ اہداف آپس "
                  "میں نہ ٹکرائیں, جیسے رفتار بمقابلہ حفاظت. ارجُن نے ایک واضح نتیجہ لکھا. کسٹمر واپسیاں دو "
                  "تہائی کم کریں, جبکہ پیداوار بڑھے. دیکھیں, یہ نتیجہ ہے, سرگرمی نہیں. آپ اسے ناپ سکتے ہیں. "
                  "تو اسے اس سال کے لیے کیسے توڑیں?",
    },
    {
        "key": "p05", "num": 5, "title": "Annual Objectives",
        "points": [("Measurable results for this year", "سالانہ مقاصد اس سمت"),
                   ("Baseline, target, period, data source", "بنیادی سطح, ٹارگٹ"),
                   ("Catchball: test feasibility together", "پھر کیچ بال")],
        "example": "Year one: part of the returns drop, agreed after studying field failures.",
        "example_cue": "پہلے سال",
        "script": "سالانہ مقاصد اس سمت کو اس سال کے قابلِ پیمائش نتائج میں بدلتے ہیں. صرف گول فیصد نہ "
                  "بانٹیں. بنیادی سطح, ٹارگٹ, مدت اور ڈیٹا کا ذریعہ طے کریں. فہرست مختصر رکھیں. پھر کیچ بال "
                  "استعمال کریں. یعنی آگے پیچھے بات, جس میں ٹیمیں جانچتی ہیں کہ ٹارگٹ واقعی ممکن ہے یا "
                  "نہیں. پہلے سال ارجُن کمی کا ایک حصہ چاہتے ہیں, پوری نہیں. ان کی ٹیموں نے فیلڈ کی خرابیاں "
                  "دیکھ کر اس پر اتفاق کیا. تو کون سے پروجیکٹ آپ کو وہاں پہنچائیں گے?",
    },
    {
        "key": "p06", "num": 6, "title": "Improvement Projects",
        "points": [("Problem, scope, owner, milestones, check", "اچھے پروجیکٹ میں"),
                   ("More inspection rarely = breakthrough", "مزید معائنہ"),
                   ("Choose on evidence: impact vs effort", "پروجیکٹ ثبوت پر چنیں")],
        "example": "A barcode-to-BOM interlock blocks wrong components — success claimed only when tests and "
                   "defect data agree.",
        "example_cue": "ارجُن کی فون لائن پر",
        "script": "پروجیکٹ وہ تبدیلیاں ہیں جو آپ کے سالانہ ٹارگٹ آگے بڑھاتی ہیں. اچھے پروجیکٹ میں مسئلے کا "
                  "بیان, دائرہ, مالک, سنگِ میل اور نتائج جانچنے کا طریقہ ہوتا ہے. ایک عام غلطی یہ ہے. مزید "
                  "معائنہ شاذ ہی بڑی کامیابی لاتا ہے. پروجیکٹ ثبوت پر چنیں, اور اثر کو محنت, لاگت اور خطرے "
                  "سے تولیں. ارجُن کی فون لائن پر بارکوڈ سے BOM انٹرلاک غلط پرزے روکتا ہے. مگر وہ کامیابی "
                  "تبھی مانتے ہیں جب ٹیسٹ اور نقائص کا ڈیٹا متفق ہوں. آپ کیسے جانیں گے کہ یہ کام کر رہا ہے?",
    },
    {
        "key": "p07", "num": 7, "title": "Leading & Lagging KPIs",
        "points": [("Lagging: results already got", "لیگنگ انڈیکیٹر"),
                   ("Leading: conditions that predict them", "لیڈنگ انڈیکیٹر"),
                   ("Define denominator and data source", "ہر ایک کا نسب نُما"),
                   ("Don't reward redefined numbers", "اور کبھی ایسے نمبر")],
        "example": "On Arjun's line, 98% of units pass first time.",
        "example_cue": "ارجُن کی لائن پر",
        "script": "یہ KPI کا کام ہے. لیگنگ انڈیکیٹر حاصل شدہ نتائج ناپتے ہیں, جیسے فرسٹ پاس ییلڈ, واپسیاں "
                  "اور وقت پر ڈیلیوری. لیڈنگ انڈیکیٹر وہ حالات ناپتے ہیں جو ان کی پیش گوئی کرتے ہیں, جیسے "
                  "آڈٹ, سیٹ اپ چیک اور تربیت. دونوں ضروری ہیں. ہر ایک کا نسب نُما اور ڈیٹا کا ذریعہ طے "
                  "کریں. اور کبھی ایسے نمبر پر انعام نہ دیں جو صرف تعریف بدلنے سے بہتر ہوا. ارجُن کی لائن "
                  "پر اٹھانوے فیصد یونٹ پہلی بار پاس ہوتے ہیں. مگر ہر پروجیکٹ ہر نمبر کو کتنا آگے بڑھاتا "
                  "ہے?",
    },
    {
        "key": "p08", "num": 8, "title": "Correlation Strength",
        "points": [("Symbols show link strength", "میٹرکس علامتوں سے"),
                   ("Agree the legend first", "پہلے لیجنڈ پر اتفاق کریں"),
                   ("Score the link, not importance", "ربط کو اسکور کریں"),
                   ("Look for gaps and over-claims", "پھر خلا ڈھونڈیں")],
        "example": "Arjun's fixture interlock strongly cuts wrong parts — and barely touches energy use.",
        "example_cue": "ارجُن کا فکسچر انٹرلاک",
        "script": "میٹرکس علامتوں سے دکھاتا ہے کہ دو چیزیں کتنی مضبوطی سے جڑی ہیں. اکثر بھرا دائرہ مضبوط "
                  "اور خالی دائرہ درمیانہ ہوتا ہے. کوئی طریقہ ہر جگہ ایک نہیں, اس لیے پہلے لیجنڈ پر اتفاق "
                  "کریں. ربط کو اسکور کریں, چیز کی اہمیت کو نہیں. پھر خلا ڈھونڈیں. کیا کوئی سالانہ ہدف بغیر "
                  "پروجیکٹ کے ہے? کیا کوئی پروجیکٹ ہر چیز میں مدد کا دعویٰ کرتا ہے? ارجُن کا فکسچر انٹرلاک "
                  "غلط پرزے بہت کم کرتا ہے. توانائی کے استعمال پر اس کا اثر نہ ہونے کے برابر ہے. تو اسے کون "
                  "یقینی بناتا ہے?",
    },
    {
        "key": "p09", "num": 9, "title": "Ownership & Catchball",
        "points": [("One accountable owner each", "ہر مقصد اور پروجیکٹ"),
                   ("Name supporting teams", "مددگار ٹیموں"),
                   ("RACI: responsible, accountable, consulted, informed", "ذمہ دار کون"),
                   ("Owner needs budget and authority", "یقینی بنائیں کہ مالک")],
        "example": "Set-top box test automation: Engineering, Production, Quality and IT help — one project "
                   "leader stays accountable.",
        "example_cue": "ارجُن کے سیٹ ٹاپ باکس",
        "script": "ذمہ داری دھندلی ہو تو اہداف ناکام ہوتے ہیں. ہر مقصد اور پروجیکٹ کا ایک جواب دہ مالک "
                  "بنائیں. مددگار ٹیموں کے نام بھی لکھیں. RACI کا یہی خیال ہے. ذمہ دار کون, جواب دہ کون, "
                  "مشورہ کس سے, اور اطلاع کسے? یقینی بنائیں کہ مالک کے پاس رکاوٹیں ہٹانے کا بجٹ اور اختیار "
                  "ہو. ارجُن کے سیٹ ٹاپ باکس ٹیسٹ آٹومیشن میں انجینئرنگ, پروڈکشن, کوالٹی اور IT سب مدد کرتے "
                  "ہیں. مگر ایک پروجیکٹ لیڈر جواب دہ رہتا ہے. کام رُکے تو آپ جانتے ہیں کس سے پوچھنا ہے.",
    },
    {
        "key": "p10", "num": 10, "title": "Construction Workshop",
        "points": [("Gather evidence first", "ورکشاپ سے پہلے"),
                   ("Scope, baseline, objectives, outcomes", "دائرہ اور بنیادی سطح"),
                   ("High-impact projects, each with a KPI", "زیادہ اثر والے پروجیکٹ"),
                   ("Score links, assign owners, set reviews", "آخر میں ربط")],
        "example": "In Arjun's workshop, three departments linked projects to one delivery target.",
        "example_cue": "ارجُن کی ورکشاپ میں",
        "script": "میٹرکس حکمتِ عملی سے اصل کام تک بنائیں. ورکشاپ سے پہلے کسٹمر, کارکردگی, گنجائش اور لاگت "
                  "کے ثبوت جمع کریں. پھر قدم بہ قدم چلیں. دائرہ اور بنیادی سطح طے کریں. چند بریک تھرو مقاصد "
                  "چنیں. اس سال کے نتائج طے کریں. زیادہ اثر والے پروجیکٹ چنیں, اور ہر ایک کو KPI دیں. آخر "
                  "میں ربط اسکور کریں, مالک مقرر کریں اور جائزے کا معمول طے کریں. ارجُن کی ورکشاپ میں تین "
                  "شعبوں نے پروجیکٹس کو ایک ڈیلیوری ٹارگٹ سے جوڑا. آپ کا مکمل میٹرکس کیسا دکھتا ہے?",
    },
    {
        "key": "p11", "num": 11, "title": "Worked Example",
        "points": [("Delivery 90% → 98%", "وقت پر ڈیلیوری نوّے سے"),
                   ("First-pass yield → 99%", "فرسٹ پاس ییلڈ ننانوے"),
                   ("Changeover 50 → 20 minutes", "چینج اوور پچاس منٹ"),
                   ("Planning, Quality, Engineering own one each", "ڈیلیوری پلاننگ کی")],
        "example": "Projects: a readiness dashboard, a barcode interlock and a SMED pilot.",
        "example_cue": "پروجیکٹ ہیں ریڈی نیس",
        "script": "یہ ارجُن کا مکمل میٹرکس ہے. اعداد تربیتی مفروضے ہیں. ان کے بریک تھرو قابلِ بھروسا "
                  "ڈیلیوری, نقائص کی روک تھام اور لچکدار گنجائش ہیں. اس سال وقت پر ڈیلیوری نوّے سے اٹھانوے "
                  "فیصد ہوتی ہے. فرسٹ پاس ییلڈ ننانوے تک جاتی ہے. چینج اوور پچاس منٹ سے بیس پر آتا ہے. "
                  "پروجیکٹ ہیں ریڈی نیس ڈیش بورڈ, بارکوڈ انٹرلاک اور SMED پائلٹ. ڈیلیوری پلاننگ کی, ییلڈ "
                  "کوالٹی کی, اور چینج اوور انجینئرنگ کی ذمہ داری ہے. کیا آپ ہر لائن آف سائٹ دیکھ سکتے ہیں?",
    },
    {
        "key": "p12", "num": 12, "title": "Review Cadence — PDCA",
        "points": [("A living tool: Plan, Do, Check, Act", "Plan, Do, Check"),
                   ("Daily / weekly: exceptions, milestones", "روزانہ اور ہفتہ وار"),
                   ("Monthly: KPI trends and risks", "ماہانہ جائزہ لیں"),
                   ("Quarterly: still supports strategy?", "سہ ماہی, پوچھیں")],
        "example": "Yield stalled even after training — so Arjun checked whether the process control really "
                   "changed.",
        "example_cue": "ییلڈ رُکی رہی",
        "script": "X-Matrix ایک زندہ ٹول ہے, پوسٹر نہیں. اس کا جائزہ Plan, Do, Check, Act سے لیں. نتائج کو "
                  "ٹارگٹ سے ملائیں, فرق کی وجوہات ڈھونڈیں اور طریقہ بدلیں. روزانہ اور ہفتہ وار, استثنائی "
                  "معاملات اور سنگِ میل دیکھیں. ماہانہ جائزہ لیں, KPI کے رجحانات اور خطرات کا. سہ ماہی, "
                  "پوچھیں کہ کیا ہر پروجیکٹ اب بھی حکمتِ عملی کا ساتھ دیتا ہے. ارجُن نے یہ سیکھا. تربیت "
                  "مکمل ہونے پر بھی ییلڈ رُکی رہی. تو انہوں نے دیکھا کہ کیا پروسیس کنٹرول واقعی بدلا تھا. "
                  "آپ کو کن جالوں سے بچنا چاہیے?",
    },
    {
        "key": "p13", "num": 13, "title": "Do's & Don'ts",
        "points": [("A few measurable outcomes, clear owners", "تو واضح مالکوں"),
                   ("Check causal links and resources", "وجہ اور نتیجے کے ربط"),
                   ("Not everything 'strongly linked'", "مگر ہر پروجیکٹ کو"),
                   ("Finished project ≠ delivered benefit", "مکمل پروجیکٹ کو")],
        "example": "One project was marked complete, yet complaints held steady.",
        "example_cue": "ارجُن کا ایک پروجیکٹ",
        "script": "میٹرکس جلد بے کار کاغذ بن جاتا ہے. بہت زیادہ اہداف, مبہم الفاظ اور بغیر جانچے ربط یہی "
                  "کرتے ہیں. تو واضح مالکوں کے ساتھ چند قابلِ پیمائش نتائج رکھیں. وجہ اور نتیجے کے ربط اور "
                  "ان کے پیچھے وسائل ضرور جانچیں. مگر ہر پروجیکٹ کو ہر KPI سے مضبوط جڑا نہ دکھائیں. مکمل "
                  "پروجیکٹ کو حاصل شدہ فائدہ نہ سمجھیں. اور بنیادی سطح کبھی چپکے سے نہ بدلیں. ارجُن کا ایک "
                  "پروجیکٹ مکمل قرار پایا, مگر شکایات ویسی ہی رہیں. آپ اصل فائدہ کیسے ثابت کریں گے?",
    },
    {
        "key": "p14", "num": 14, "title": "Cost–Benefit Math",
        "points": [("On-time delivery = on time ÷ total due", "وقت پر ڈیلیوری یعنی"),
                   ("Relative drop = drop ÷ old rate", "نسبتی کمی یعنی"),
                   ("Payback = investment ÷ monthly savings", "پے بیک یعنی")],
        "example": "Defects 2% → 1.2% sounds small — it's a 40% relative drop. The interlock pays back in 6 "
                   "months.",
        "example_cue": "نقائص کا دو فیصد",
        "script": "فوائد کے فارمولے یکساں ہوں, ورنہ کوئی ان پر بھروسا نہیں کرے گا. وقت پر ڈیلیوری یعنی وقت "
                  "پر کھیپیں تقسیم کُل واجب کھیپیں. نسبتی کمی یعنی کمی تقسیم پرانی شرح. پے بیک یعنی سرمایہ "
                  "کاری تقسیم تصدیق شدہ ماہانہ بچت. یہ جال آپ کو ملے گا. نقائص کا دو فیصد سے ایک اعشاریہ دو "
                  "پر آنا معمولی لگتا ہے. دراصل یہ چالیس فیصد نسبتی کمی ہے. اور ارجُن کا انٹرلاک چھ مہینے "
                  "میں لاگت پوری کر دیتا ہے. تو آپ کل سے کیسے شروع کریں?",
    },
    {
        "key": "p15", "num": 15, "title": "90-Day Roadmap",
        "points": [("Days 1–30: baselines, draft matrix", "پہلے تیس دنوں میں"),
                   ("Days 31–60: catchball, projects, owners", "اگلے تیس میں"),
                   ("Days 61–90: check links, review, audit", "آخری تیس میں")],
        "example": "What outcome? Which target? Which project? Which KPI? Who owns the result?",
        "example_cue": "کون سا نتیجہ اہم ہے",
        "script": "پائلٹ سے شروع کریں, اور ہر جگہ پھیلانے سے پہلے جائزے کی عادت بنائیں. پہلے تیس دنوں میں "
                  "بنیادی سطحیں جمع کریں اور میٹرکس کا خاکہ بنائیں. اگلے تیس میں کیچ بال کریں, پروجیکٹ "
                  "منظور کریں اور مالک مقرر کریں. آخری تیس میں ربط جانچیں, خلا کا جائزہ لیں اور نتیجے کا "
                  "آڈٹ کریں. پھر اپنے پانچ سوال پوچھیں. کون سا نتیجہ اہم ہے? کون سا ٹارگٹ اس کا ساتھ دیتا "
                  "ہے? کون سا پروجیکٹ عمل بدلتا ہے? کون سا KPI اسے ثابت کرتا ہے? اور نتیجے کا مالک کون ہے?",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "flow", "items": [
        {"label": "Long-term objectives", "icon": "chartUp", "with": 1},
        {"label": "This year's goals", "icon": "calendar", "with": 1},
        {"label": "Improvement projects", "icon": "wrench", "with": 1},
        {"label": "Targets and owners", "icon": "person", "tone": "good", "with": 2}]},
    "p02": {"type": "icons", "items": [
        {"label": "Direction management", "icon": "sequence", "with": 0},
        {"label": "Strategy meets daily work", "icon": "calendar", "with": 1}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Dozens of local Kaizens", "sub": "Few helped delivery", "icon": "stack", "with": "example"},
            {"label": "A few resourced priorities", "sub": "Two-way, not top-down", "icon": "key", "with": 2}]}},
    "p03": {"type": "icons", "items": [
        {"label": "Breakthrough", "sub": "3–5 years", "icon": "chartUp", "with": 0},
        {"label": "Annual", "sub": "This year", "icon": "calendar", "with": 1},
        {"label": "Projects", "sub": "The work", "icon": "wrench", "with": 2},
        {"label": "KPIs & targets", "sub": "The proof", "icon": "check", "tone": "good", "with": 3}]},
    "p04": {"type": "icons", "items": [
        {"label": "3 to 5 big outcomes", "icon": "key", "with": 0},
        {"label": "Result, horizon, baseline", "icon": "clipboard", "with": 1},
        {"label": "Goals that fight", "sub": "Speed vs safety", "icon": "scale", "tone": "bad", "with": 2}],
        "then": {"type": "stat", "value": 2, "suffix": "/3", "icon": "chartDown", "label": "fewer customer returns",
                 "unit": "While output grows: a result, not an activity", "with": "example"}},
    "p05": {"type": "doc", "items": [
        {"label": "Annual objective · Year 1", "icon": "label", "with": 0},
        {"label": "Baseline · target · period", "icon": "clipboard", "with": 1},
        {"label": "Data source named", "icon": "search", "with": 1},
        {"label": "Catchball: is it feasible?", "icon": "sequence", "with": 2},
        {"label": "Agreed from field failures", "icon": "check", "with": "example"}]},
    "p06": {"type": "icons", "items": [
        {"label": "Problem, scope, owner", "icon": "clipboard", "with": 0},
        {"label": "More inspection", "sub": "Rarely a breakthrough", "icon": "search", "tone": "bad", "with": 1},
        {"label": "Impact vs effort", "icon": "scale", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Scan the part barcode", "icon": "barcode", "with": "example"},
            {"label": "Check against the BOM", "icon": "clipboard", "with": "example"},
            {"label": "Wrong part? Blocked", "icon": "lock", "tone": "good", "with": "example"}]}},
    "p07": {"type": "versus", "items": [
        {"label": "Lagging", "sub": "Yield, returns, delivery", "icon": "chartUp", "with": 0},
        {"label": "Leading", "sub": "Audits, setups, training", "icon": "search", "with": 1}],
        "then": {"type": "stat", "value": 98, "suffix": "%", "icon": "check", "label": "pass first time",
                 "unit": "First-pass yield on Arjun's line", "with": "example"}},
    "p08": {"type": "matrix", "prefix": "check", "cols": ["Wrong parts", "Yield", "Energy"],
            "note": "Score the link, not the importance", "items": [
        {"label": "Interlock", "cells": [3, 3, None], "with": "example"},
        {"label": "SMED pilot", "cells": [None, None, 3], "with": "example"}]},
    "p09": {"type": "icons", "items": [
        {"label": "Responsible", "icon": "wrench", "with": 2},
        {"label": "Accountable", "sub": "One owner", "icon": "person", "tone": "good", "with": 0},
        {"label": "Consulted", "icon": "search", "with": 2},
        {"label": "Informed", "icon": "clipboard", "with": 2}]},
    "p10": {"type": "steps", "items": [
        {"label": "Evidence", "with": 0}, {"label": "Scope, baseline", "with": 1},
        {"label": "Objectives", "with": 1}, {"label": "Projects + KPI", "with": 2},
        {"label": "Links, owners", "with": 3}, {"label": "Review rhythm", "with": 3}]},
    "p11": {"type": "compare", "before": {"label": "Today", "value": 90}, "after": {"label": "This year", "value": 98},
            "suffix": "%", "unit": "on-time delivery", "note": "Planning owns it", "with": 0,
            "then": {"type": "icons", "with": "example", "items": [
                {"label": "Readiness dashboard", "sub": "Delivery", "icon": "chartUp", "with": "example"},
                {"label": "Barcode interlock", "sub": "Yield to 99%", "icon": "barcode", "with": "example"},
                {"label": "SMED pilot", "sub": "Changeover 50 → 20 min", "icon": "clock", "with": "example"}]}},
    "p12": {"type": "timeline", "items": [
        {"label": "Exceptions, milestones", "sub": "Daily / weekly", "icon": "calendar", "with": 1},
        {"label": "KPI trends, risks", "sub": "Monthly", "icon": "chartUp", "with": 2},
        {"label": "Still on strategy?", "sub": "Quarterly", "icon": "search", "with": 3}]},
    "p13": {"type": "icons", "items": [
        {"label": "Few outcomes, clear owners", "icon": "person", "tone": "good", "with": 0},
        {"label": "Check links + resources", "icon": "check", "tone": "good", "with": 1},
        {"label": "Everything 'strong'", "icon": "cross", "tone": "bad", "with": 2},
        {"label": "Finished ≠ delivered", "icon": "warning", "tone": "bad", "with": 3}]},
    "p14": {"type": "compare", "before": {"label": "Before", "value": 2}, "after": {"label": "After", "value": 1.2},
            "decimals": 1, "suffix": "%", "unit": "defect rate", "note": "A 40% relative drop · 6-month payback", "with": "example"},
    "p15": {"type": "timeline", "items": [
        {"label": "Baselines, draft matrix", "sub": "Days 1–30", "icon": "clipboard", "with": 0},
        {"label": "Catchball, projects, owners", "sub": "31–60", "icon": "person", "with": 1},
        {"label": "Check links, review, audit", "sub": "61–90", "icon": "search", "with": 2}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "Which of these belongs in the KPIs / targets dimension, not the breakthrough objectives?",
        "options": ["Become world-class in product quality", "Raise first-pass yield to 99% this year", "Delight every customer"],
        "correct": 1,
        "explanation": "A target is measurable, with a number and a date. The others are directional objectives, "
                       "not measures.",
        "q_script": "فوری جانچ. ان میں سے کون سا بریک تھرو مقاصد کے بجائے KPI اور ٹارگٹس میں آتا ہے? چند "
                    "سیکنڈ سوچیں.",
        "a_script": "اس سال فرسٹ پاس ییلڈ ننانوے فیصد تک لے جائیں. ٹارگٹ میں ایک عدد اور ایک تاریخ ہوتی ہے. "
                    "باقی دو سمتیں ہیں, پیمانے نہیں.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "A plant's annual on-time delivery goal has no project linked to it. What should the team "
                    "do FIRST?",
        "options": ["Mark a strong link to the nearest project", "Find or launch a project that can move delivery — or rethink the goal",
                    "Leave it; the KPI will improve on its own"],
        "correct": 1,
        "explanation": "A goal with no supporting project is a gap. Close it with real work, or revise the goal; "
                       "never fill the box with a link that has no mechanism.",
        "q_script": "ایک اور, اور یہ ایک صورتِ حال ہے. ایک پلانٹ کے سالانہ ڈیلیوری ہدف سے کوئی پروجیکٹ جڑا "
                    "نہیں. ٹیم پہلے کیا کرے? ذرا سوچیں.",
        "a_script": "ایسا پروجیکٹ ڈھونڈیں یا شروع کریں جو واقعی ڈیلیوری بدل سکے, یا ہدف پر دوبارہ سوچیں. اصل "
                    "طریقۂ کار کے بغیر ربط بنانا صرف خلا چھپاتا ہے.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
