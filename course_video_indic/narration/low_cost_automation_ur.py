"""low_cost_automation in Urdu, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Urdu neural female voice (ur-PK-UzmaNeural).

  bash tools/build_hindi.sh low_cost_automation_ur --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "lc_ur"
NAME = "low_cost_automation_ur"
LANG = "ur"
VOICE = "ur-PK-UzmaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Urdu script for the voice. Longest first.
SPOKEN = {
    "Low Cost Automation": "لو کاسٹ آٹومیشن",
    "Gemba": "گیمبا",
    "Muda": "مُودا",
    "Mura": "مُورا",
    "Muri": "مُوری",
    "ECRS": "ای سی آر ایس",
    "LCA": "ایل سی اے",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "گورو کی لائن پر ہر اسپیکر کی جالی ربڑ کے ہتھوڑے سے بٹھائی جاتی تھی. ہر آپریٹر, گھنٹے میں "
    "چار سو ضربیں. کلائیوں میں درد, اور ٹیسٹ پر ڈھیلی جالیوں کی کھڑکھڑاہٹ. جانی پہچانی بات ہے "
    "نا? اس سبق میں آپ Low Cost Automation سیکھیں گے. آپ دیکھیں گے کہ سادہ, محفوظ آلات پورا "
    "روبوٹ خریدے بغیر بار بار کا کام اور غلطیاں کیسے ختم کرتے ہیں. ہم بلوٹوتھ اسپیکر لائن کے "
    "پروسیس انجینئر گورو کو دیکھیں گے."
)
OUTRO_SCRIPT = (
    "تو, تین باتیں یاد رکھیں. پہلے سادہ کریں, اور ضیاع کو کبھی خودکار نہ بنائیں. سب سے سادہ "
    "محفوظ حل چنیں جو کام کرے, حفاظت پہلا دروازہ ہو. اور اصل فائدہ ثابت کریں, پھر اسے کسی بھی "
    "مشین کی طرح سنبھالیں. اس ہفتے کا آپ کا کام. اپنی لائن پر ایک بار بار والی حرکت ڈھونڈیں, "
    "اور پوچھیں کہ کیا اسے خودکار بنانے سے پہلے ختم کیا جا سکتا ہے. سبق مکمل کرنے پر شاباش. "
    "اگلے سبق میں آپ Muda, Mura اور Muri سیکھیں گے."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Low Cost Automation Is",
        "points": [("Simple, reliable, economical devices", "سادہ, قابلِ بھروسہ"),
                   ("Remove repetitive work and errors", "بار بار کا کام ختم"),
                   ("No full automation needed", "چھلانگ لگائے بغیر")],
        "example": "Gaurav's target: grille seating, done by hand with a rubber mallet.",
        "example_cue": "گورو کا ہدف",
        "script": "Low Cost Automation, یعنی LCA, کا مطلب ہے سادہ, قابلِ بھروسہ اور کم خرچ آلات. ان سے آپ "
                  "بار بار کا کام ختم کرتے ہیں, غلطیاں روکتے ہیں اور حفاظت بڑھاتے ہیں. اور یہ سب پوری "
                  "خودکار لائن پر چھلانگ لگائے بغیر. جیسے کلیمپ, گائیڈ, سینسر اور چھوٹے ہوا کے سلنڈر. گورو "
                  "کا ہدف جالی بٹھانا تھا, جو اب بھی ربڑ کے ہتھوڑے سے ہاتھ سے ہوتا تھا. LCA کے پیچھے کون سے "
                  "اصول ہیں?",
    },
    {
        "key": "p02", "num": 2, "title": "The Core Philosophy",
        "points": [("Automate the need, not the complexity", "ضرورت کو خودکار بنائیں"),
                   ("Simplify before automating", "خودکار بنانے سے پہلے سادہ"),
                   ("Keep people in the loop", "لوگوں کو شامل رکھیں"),
                   ("Measure it, maintain it", "اور فائدہ ناپیں")],
        "example": "A fancy robot was quoted at ₹18 lakh. Gaurav asked: what does the job really need?",
        "example_cue": "ایک روبوٹ کی قیمت",
        "script": "چند اصول ہر اچھے LCA کی رہنمائی کرتے ہیں. ضرورت کو خودکار بنائیں, پیچیدگی کو نہیں. مسئلے "
                  "سے شروع کریں, اور اس کام سے جو آپ کو چاہیے. خودکار بنانے سے پہلے سادہ بنائیں. لوگوں کو "
                  "شامل رکھیں, تاکہ گڑبڑ نظر آتی رہے. اور فائدہ ناپیں, پھر اسے برقرار رکھیں. ایک روبوٹ کی "
                  "قیمت اٹھارہ لاکھ روپے بتائی گئی. گورو نے ایک سوال پوچھا. اس کام کو اصل میں کیا چاہیے?",
    },
    {
        "key": "p03", "num": 3, "title": "When LCA Makes Sense",
        "points": [("Frequent, repetitive motions", "ہر سائیکل میں"),
                   ("Ergonomic or safety risk", "لوگوں کو تکلیف دے"),
                   ("Steps missed or done the wrong way", "جب قدم چھوٹ جائیں"),
                   ("Bottleneck, but no case for a robot", "رکاوٹ ہو")],
        "example": "Grille seating: every cycle, wrist strain, and uneven seating. All four boxes ticked.",
        "example_cue": "جالی بٹھانا ہر شرط",
        "script": "LCA تب ٹھیک ہے جب کوئی حرکت ہر سائیکل میں, ایک شفٹ میں کئی بار دہرائی جائے. جب کام لوگوں "
                  "کو تکلیف دے, یا حفاظت کا خطرہ بنے. جب قدم چھوٹ جائیں, الٹ جائیں یا غلط جگہ ہوں. اور جب "
                  "رکاوٹ ہو, مگر پوری آٹومیشن پیسے کے قابل نہ ہو. یہ غیر یقینی مقدار والی پروڈکٹس کے لیے "
                  "بھی موزوں ہے. جالی بٹھانا ہر شرط پر پورا اترا. مگر کم لاگت کا مطلب کبھی کیا نہیں ہونا "
                  "چاہیے?",
    },
    {
        "key": "p04", "num": 4, "title": "Low Cost, Never Low Safety",
        "points": [("Safety is the first design gate", "حفاظت پہلا"),
                   ("Guards, stops, risk assessment", "گارڈ, ایمرجنسی اسٹاپ"),
                   ("A normal sensor isn't a safety device", "عام سینسر")],
        "example": "Gaurav's rule: no device runs until the safety team signs the risk assessment.",
        "example_cue": "گورو کا اصول",
        "script": "کم لاگت کا مطلب کبھی کم حفاظت یا کمزور انجینئرنگ نہیں. حفاظت پہلا ڈیزائن دروازہ ہے, لاگت "
                  "یا رفتار سے پہلے. گارڈ, ایمرجنسی اسٹاپ, رسک اسیسمنٹ اور بجلی کے معیار سب لاگو رہتے ہیں. "
                  "اور یاد رکھیں, عام سینسر یا کنٹرولر خود بخود حفاظتی آلہ نہیں ہوتا. گورو کا اصول سادہ "
                  "تھا. کوئی آلہ تب تک نہیں چلے گا جب تک سیفٹی ٹیم رسک اسیسمنٹ پر دستخط نہ کرے. LCA کی کون "
                  "سی قسمیں ہیں?",
    },
    {
        "key": "p05", "num": 5, "title": "Levels of LCA",
        "points": [("Mechanical: gravity, springs, guides", "مکینیکل مدد"),
                   ("Pneumatic: clamps, presses, grippers", "نیومیٹک مدد"),
                   ("Sensors and simple controls", "سینسر موجودگی"),
                   ("Pick the lowest level that works", "سب سے نیچے والا درجہ")],
        "example": "Manual → assisted → semi-automatic → automatic.",
        "example_cue": "ایک سیڑھی سوچیں",
        "script": "اس کے کئی درجے ہیں. مکینیکل مدد کشش ثقل, اسپرنگ, لیور اور گائیڈ استعمال کرتی ہے, بالکل "
                  "بجلی کے بغیر. نیومیٹک مدد چھوٹے ہوا کے سلنڈر سے پکڑتی یا دباتی ہے. سینسر موجودگی, جگہ یا "
                  "ترتیب پہچانتے ہیں, اور سادہ کنٹرول قدم چلاتے ہیں. ایک سیڑھی سوچیں, دستی سے پوری خودکار "
                  "تک. سب سے نیچے والا درجہ چنیں جو محفوظ طریقے سے ضرورت پوری کرے. شروع کہاں سے کریں?",
    },
    {
        "key": "p06", "num": 6, "title": "The LCA Method",
        "points": [("Observe and measure", "اصل کام دیکھیں"),
                   ("Simplify, then define the function", "پھر اسے سادہ کریں"),
                   ("Concept, risk review, prototype", "خاکہ بنائیں"),
                   ("Validate, standardize, replicate", "اسے پرکھیں")],
        "example": "Gaurav's baseline: 28 s cycle, 18 loose grilles per 1,000 speakers.",
        "example_cue": "گورو کی شروعات",
        "script": "ایک واضح طریقہ اپنائیں. اصل کام دیکھیں, اور وقت, حرکت, نقص اور خطرہ ناپیں. پھر اسے سادہ "
                  "کریں, اور ٹھیک طے کریں کہ آلے کو کیا کام کرنا ہے. اس کے بعد خاکہ بنائیں, خطرے جانچیں, "
                  "اور پروٹوٹائپ بنائیں. آخر میں اسے پرکھیں, معیاری بنائیں, اور جہاں فٹ ہو نقل کریں. گورو "
                  "کی شروعات اٹھائیس سیکنڈ کا سائیکل تھی, اور ہر ہزار میں اٹھارہ ڈھیلی جالیاں. پہلے کیا آتا "
                  "ہے?",
    },
    {
        "key": "p07", "num": 7, "title": "ECRS Before Automation",
        "points": [("Eliminate, combine, rearrange, simplify", "ختم کریں, جوڑیں"),
                   ("Only then automate", "اس کے بعد ہی"),
                   ("Automated waste is still waste", "خودکار ضیاع")],
        "example": "Gaurav eliminated a separate tap-test step: the new press would confirm seating itself.",
        "example_cue": "گورو کو سب سے پہلے",
        "script": "پہلے ECRS سے سادہ کریں. ختم کریں, جوڑیں, ترتیب بدلیں اور سادہ کریں. اس کے بعد ہی جو بچے "
                  "اسے خودکار بنائیں. کیوں? کیونکہ خودکار ضیاع بھی ضیاع ہی ہے. بس زیادہ تیز, مہنگا, اور بعد "
                  "میں بدلنا مشکل. گورو کو سب سے پہلے ختم کرنے کا ایک قدم ملا. آپریٹر ہر جالی کو صرف جانچنے "
                  "کے لیے دوبارہ ٹھونکتے تھے. اچھا بنا پریس خود جالی بیٹھنے کی تصدیق کر سکتا تھا. انہوں نے "
                  "Gemba میں کیا دیکھا?",
    },
    {
        "key": "p08", "num": 8, "title": "Gaurav's Opportunity",
        "points": [("Repeated motion every cycle", "ایک ہی حرکت"),
                   ("Uneven force, uneven seating", "زور الگ تھا"),
                   ("Wrist strain, every shift", "کلائی میں درد")],
        "example": "Loose grilles: 18 per 1,000 speakers, all found at the rattle test.",
        "example_cue": "ڈھیلی جالیاں ہر ہزار",
        "script": "Gemba میں انہوں نے ہر سائیکل میں ایک ہی حرکت دیکھی. ہتھوڑا اٹھاؤ, جالی کے گرد ٹھونکو, "
                  "جانچو, ہتھوڑا رکھ دو. ہر آپریٹر کا زور الگ تھا, اس لیے جالی برابر نہ بیٹھتی. کچھ جالیاں "
                  "ڈھیلی رہتیں, اور ٹیسٹ پر کھڑکھڑاتیں. اور آپریٹرز آدھی شفٹ تک کلائی میں درد بتاتے. ڈھیلی "
                  "جالیاں ہر ہزار اسپیکر میں اٹھارہ تھیں. آپ کون سی ٹیکنالوجی چنیں گے?",
    },
    {
        "key": "p09", "num": 9, "title": "Choose Simple Technology",
        "points": [("Match technology to the function", "کام کے حساب سے چنیں"),
                   ("Fewest parts, standard parts", "کم سے کم پرزے"),
                   ("Easy to clean, adjust and fix", "اسے صاف کرنا")],
        "example": "Gaurav's choice: a small air cylinder, a locating nest and one presence sensor.",
        "example_cue": "گورو نے ایک چھوٹا",
        "script": "کام کے حساب سے چنیں, اس لیے نہیں کہ کوئی چیز جدید لگتی ہے. درستگی, سائیکل ٹائم, ماحول, "
                  "اور اسے کون سنبھالے گا, سب سوچیں. کم سے کم پرزے لیں, اور جہاں ہو سکے معیاری پرزے. اسے "
                  "صاف کرنا, سیٹ کرنا اور ٹھیک کرنا آسان بنائیں. اور اس کی حالت ایک نظر میں واضح ہو. گورو "
                  "نے ایک چھوٹا ہوا کا سلنڈر, ایک لوکیٹنگ نیسٹ اور ایک سینسر چنا. اسے محفوظ کیسے بنائیں?",
    },
    {
        "key": "p10", "num": 10, "title": "Design It Safe",
        "points": [("Find pinch points and stored energy", "دبنے کی جگہیں"),
                   ("Guards and two-hand start", "گارڈ لگائیں"),
                   ("Safe stop, safe restart", "رکنے یا ہوا جانے")],
        "example": "A two-hand start keeps both hands out of the press zone. Air pressure releases on stop.",
        "example_cue": "گورو کا پریس",
        "script": "دبنے کی جگہیں, کچلنا, چلتے پرزے, اور جمع ہوا کا دباؤ دیکھیں. گارڈ لگائیں, اور ایسا "
                  "اسٹارٹ جو ہاتھ خطرے سے دور رکھے. رکنے یا ہوا جانے کے بعد آلہ محفوظ حالت میں آئے, خود "
                  "دوبارہ نہ چلے. گورو کا پریس دونوں ہاتھوں سے شروع ہوتا ہے, تاکہ دونوں ہاتھ دور رہیں. کسی "
                  "بھی اسٹاپ پر ہوا کا دباؤ نکل جاتا ہے. کیا آپ کے موجودہ فکسچر یہ امتحان پاس کریں گے?",
    },
    {
        "key": "p11", "num": 11, "title": "Gaurav's Press",
        "points": [("Nest locates the speaker", "ایک نیسٹ اسپیکر"),
                   ("Sensor confirms the grille is present", "ایک سینسر تصدیق"),
                   ("Controlled force, OK or not-OK lamp", "ناپے ہوئے زور")],
        "example": "No grille, no press. Wrong position, no press. Seated: green lamp.",
        "example_cue": "جالی نہیں",
        "script": "یہ ہے جو انہوں نے بنایا. ایک نیسٹ اسپیکر کو ہر بار ایک ہی جگہ رکھتا ہے. ایک سینسر تصدیق "
                  "کرتا ہے کہ جالی موجود اور صحیح جگہ ہے. پھر سلنڈر ناپے ہوئے زور سے دباتا ہے, اور ایک لیمپ "
                  "ٹھیک یا غلط دکھاتا ہے. جالی نہیں, تو پریس نہیں. غلط جگہ, تو پریس نہیں. صحیح بیٹھی, تو "
                  "ہری بتی. آپریٹر رکھتا اور نکالتا ہے, باقی پریس کرتا ہے. یہ کتنا تیز تھا?",
    },
    {
        "key": "p12", "num": 12, "title": "Count the Real Gain",
        "points": [("Cycle time: 28 s down to 22 s", "سائیکل ٹائم اٹھائیس"),
                   ("Theoretical output: about 35 more an hour", "تقریباً پینتیس"),
                   ("Include stops and recovery", "رکھنا, نکالنا")],
        "example": "Real-world check: two short jams a shift, one minute each. The gain held.",
        "example_cue": "گورو نے دو ہفتے",
        "script": "سائیکل ٹائم اٹھائیس سیکنڈ سے بائیس ہو گیا. نظریے میں, یہ گھنٹے میں تقریباً پینتیس اسپیکر "
                  "زیادہ ہیں. مگر صرف نظریے پر بھروسہ نہ کریں. بار بار رکنے والا تیز اسٹیشن پوری لائن سست "
                  "کر سکتا ہے. رکھنا, نکالنا, چھوٹے اسٹاپ, جام اور خرابی سے بحالی شامل کریں. گورو نے دو "
                  "ہفتے اصل پیداوار ناپی. ہر شفٹ دو چھوٹے جام آئے, تقریباً ایک ایک منٹ کے. فائدہ قائم رہا. "
                  "مگر کیا یہ پیسے کے قابل تھا?",
    },
    {
        "key": "p13", "num": 13, "title": "Cost and Payback",
        "points": [("Total cost of ownership", "ملکیت کی کل لاگت"),
                   ("Net benefit, validated", "صرف وہ فائدے"),
                   ("Payback = investment ÷ monthly benefit", "واپسی کی مدت")],
        "example": "₹1.2 lakh invested ÷ ₹30,000 net benefit a month = 4-month payback.",
        "example_cue": "گورو کا پریس ایک لاکھ",
        "script": "ملکیت کی کل لاگت گنیں. یعنی ڈیزائن, پرزے, تنصیب, تربیت, ہوا, اسپیئر اور دیکھ بھال. صرف "
                  "وہ فائدے گنیں جو ثابت ہو سکیں, جیسے کم ری ورک اور بچا ہوا مزدوری کا وقت. واپسی کی مدت ہے "
                  "سرمایہ, تقسیم ماہانہ خالص فائدہ. گورو کا پریس ایک لاکھ بیس ہزار روپے کا تھا. اس نے "
                  "ماہانہ تیس ہزار بچائے. یعنی چار مہینے میں واپسی. اسے چلتا کیسے رکھیں?",
    },
    {
        "key": "p14", "num": 14, "title": "Validate and Maintain",
        "points": [("Trial all models and shifts", "اسے مختلف ماڈلز"),
                   ("Preventive maintenance and spares", "دیکھ بھال کا منصوبہ"),
                   ("Clear fault codes and recovery", "واضح فالٹ کوڈ")],
        "example": "Loose grilles: 18 → 2 per 1,000. Wrist complaints: none in 60 days.",
        "example_cue": "ڈھیلی جالیاں ہزار",
        "script": "مکمل کہنے سے پہلے اسے مختلف ماڈلز اور شفٹوں پر آزمائیں. حفاظت, کوالٹی, رفتار, بھروسہ, "
                  "اور آپریٹر خرابی سے کتنی آسانی سے سنبھلتے ہیں, جانچیں. اسے دیکھ بھال کا منصوبہ, ضروری "
                  "اسپیئر اور سینسر چیک دیں. واضح فالٹ کوڈ لکھیں, تاکہ ٹیکنیشن جلدی ٹھیک کریں. ڈھیلی جالیاں "
                  "ہزار میں اٹھارہ سے دو رہ گئیں. اور ساٹھ دن میں کلائی کی کوئی شکایت نہیں. کن غلطیوں سے "
                  "بچیں?",
    },
    {
        "key": "p15", "num": 15, "title": "Mistakes and Your Next Step",
        "points": [("Automating a process you don't understand", "ایسا عمل خودکار"),
                   ("Choosing technology first", "ٹیکنالوجی چننا"),
                   ("Forgetting maintenance and spares", "دیکھ بھال, اسپیئر")],
        "example": "Gaurav's press now runs on three lines, copied after checking each one fits.",
        "example_cue": "گورو کا پریس اب",
        "script": "عام غلطیوں سے بچیں. ایسا عمل خودکار بنانا جو آپ سمجھتے نہیں. مسئلہ طے کرنے سے پہلے "
                  "ٹیکنالوجی چننا. دیکھ بھال, اسپیئر اور خرابی سے بحالی بھولنا. ایسی نظریاتی بچت کا دعویٰ "
                  "جو کبھی ثابت نہ کی. آپریٹرز کی بات نظر انداز کرنا. اور بعد میں معیار اپ ڈیٹ نہ کرنا. "
                  "گورو کا پریس اب تین لائنوں پر چلتا ہے, ہر ایک میں فٹ ہونے کی جانچ کے بعد ہی نقل کیا گیا. "
                  "آپ پہلے کون سا بار بار والا کام دیکھیں گے?",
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
        "q_script": "فوری جانچ. کسی دستی قدم کو خودکار بنانے سے پہلے, سب سے پہلے کیا کریں? چند سیکنڈ لیں.",
        "a_script": "اسے ECRS سے سادہ کریں, اور ضیاع ختم کریں. خودکار ضیاع بھی ضیاع ہے, بس تیز اور بدلنا "
                    "مشکل.",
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
        "q_script": "ایک اور, اور یہ ایک صورتحال ہے. ایک نیا اسٹیشن کاغذ پر چھ سیکنڈ بچاتا ہے. مگر شفٹ میں دس "
                    "بار جام ہوتا ہے. ٹیم کیا کرے? سوچیں.",
        "a_script": "اسٹاپ سمیت اصل پیداوار ناپیں, اور پہلے بھروسہ ٹھیک کریں. نظریہ صلاحیت نہیں, اور سینسر "
                    "ہٹانے سے صرف کوالٹی کمزور ہوگی.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
