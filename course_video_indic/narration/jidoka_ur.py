"""jidoka in Urdu, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Urdu neural female voice (ur-PK-UzmaNeural).

  bash tools/build_hindi.sh jidoka_ur --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "jd_ur"
NAME = "jidoka_ur"
LANG = "ur"
VOICE = "ur-PK-UzmaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Urdu script for the voice. Longest first.
SPOKEN = {
    "Sakichi Toyoda": "ساکیچی ٹویوڈا",
    "Poka Yoke": "پوکا یوکے",
    "Jidoka": "جیدوکا",
    "Kaizen": "کائیزن",
    "Andon": "اینڈون",
    "PFMEA": "پی ایف ایم ای اے",
    "SOP": "ایس او پی",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "ڈسپنسر ساری رات ٹھیک چلتا رہا. بس اس کی نوزل آدھی بند تھی. صبح تک ایک سو چالیس پیشنٹ "
    "مانیٹرز کی سیل پتلی تھی. جانی پہچانی بات ہے نا? اس سبق میں آپ Jidoka سیکھیں گے, انسانی "
    "سمجھ والی آٹومیشن. آپ دیکھیں گے کہ پروسیس خود مسئلہ پکڑے, خود رکے, اور مدد بلائے, اس سے "
    "پہلے کہ نقص جمع ہوں. ہم انجلی کو دیکھیں گے, جو پیشنٹ مانیٹر لائن پر پروسیس انجینئر ہیں."
)
OUTRO_SCRIPT = (
    "تو تین باتیں یاد رکھیں. پہلے نارمل طے کریں, تاکہ پروسیس جانے کہ غیر معمولی کیسا ہوتا ہے. "
    "جڑ پر پکڑیں, روکیں اور الگ کریں, اور کبھی نقص آگے نہ بھیجیں. اور ہر رکاوٹ کو سبق سمجھیں, "
    "بنیادی وجہ ٹھیک کریں تاکہ دوبارہ نہ ہو. اس ہفتے کا کام یہ ہے. ایک خودکار پروسیس چنیں, "
    "اور لکھیں کہ اسے کس بات پر رکنا چاہیے. سبق مکمل کرنے پر شاباش. اگلے سبق میں آپ Kaizen "
    "سیکھیں گے."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Jidoka Is",
        "points": [("Detect an abnormality", "غیر معمولی حالت خود پکڑ"),
                   ("Stop or contain", "روک دیتا ہے یا الگ کر دیتا ہے"),
                   ("Correct, then prevent", "پھر لوگ اسے ٹھیک")],
        "example": "Anjali's dispenser seals the front bezel of every patient monitor.",
        "example_cue": "انجلی کا چیلنج",
        "script": "Jidoka کو اکثر انسانی سمجھ والی آٹومیشن کہا جاتا ہے. یعنی ایسا پروسیس جو غیر معمولی حالت "
                  "خود پکڑ لے. یہ کام روک دیتا ہے یا الگ کر دیتا ہے, تاکہ کوئی نقص آگے نہ جائے. پھر لوگ اسے "
                  "ٹھیک کرتے ہیں, اور دوبارہ ہونے سے روکتے ہیں. انجلی کا چیلنج ایک ایڈہیسو ڈسپنسر تھا. یہ "
                  "ہر پیشنٹ مانیٹر کا اگلا بیزل سیل کرتا ہے. تو Jidoka لگانے سے کیا بدلتا ہے?",
    },
    {
        "key": "p02", "num": 2, "title": "Without and With Jidoka",
        "points": [("Defects travel vs caught at source", "Jidoka کے بغیر نقص"),
                   ("Hesitation vs clear stop rules", "لوگ روکنے سے ہچکچاتے"),
                   ("Inspection vs built-in quality", "کوالٹی آخری انسپیکشن پر منحصر")],
        "example": "Without it: 140 thin seals, found at leak test the next morning.",
        "example_cue": "اس کے بغیر",
        "script": "Jidoka کے بغیر نقص کئی اسٹیشنوں سے گزر جاتا ہے, اس سے پہلے کہ کوئی دیکھے. لوگ روکنے سے "
                  "ہچکچاتے ہیں, کیونکہ کسی نے اجازت نہیں دی. چھانٹی معمول بن جاتی ہے, اور کوالٹی آخری "
                  "انسپیکشن پر منحصر ہوتی ہے. Jidoka کے ساتھ نقص اپنی جگہ کے قریب پکڑا جاتا ہے. روکنے کے "
                  "اصول واضح ہیں, اور کوالٹی پروسیس میں بنی ہوتی ہے. اس کے بغیر انجلی کو اگلی صبح ایک سو "
                  "چالیس پتلی سیلیں ملیں. یہ خیال کہاں سے شروع ہوا?",
    },
    {
        "key": "p03", "num": 3, "title": "Where It Came From",
        "points": [("Sakichi Toyoda's automatic loom", "یہ Sakichi Toyoda کی"),
                   ("It stopped when a thread broke", "کھڈی خود رک جاتی"),
                   ("One of the two pillars of TPS", "دو ستونوں")],
        "example": "Just-in-Time moves material well. Jidoka makes sure it doesn't move defects well.",
        "example_cue": "تعلق یہ ہے",
        "script": "یہ Sakichi Toyoda کی خودکار کھڈی سے شروع ہوا. کمال رفتار میں نہیں تھا. دھاگا ٹوٹتے ہی "
                  "کھڈی خود رک جاتی, خراب کپڑا بننے کے بجائے. یہی خیال ٹویوٹا پروڈکشن سسٹم کے دو ستونوں میں "
                  "سے ایک بنا. تعلق یہ ہے. جسٹ اِن ٹائم مال کو کارکردگی سے چلاتا ہے. Jidoka یقینی بناتا ہے "
                  "کہ آپ نقص کارکردگی سے آگے نہ بڑھائیں. کیا اس کا مطلب کم لوگ ہیں?",
    },
    {
        "key": "p04", "num": 4, "title": "People Still Matter",
        "points": [("Machines watch, people think", "مشینیں نگرانی کرتی ہیں"),
                   ("One person can run several machines", "ایک شخص کئی مشینیں"),
                   ("Judgment, repair, improvement", "فیصلے, مرمت")],
        "example": "Anjali's operator used to stare at the bead all shift. Now she runs two stations.",
        "example_cue": "انجلی کی آپریٹر",
        "script": "نہیں. Jidoka لوگوں کو نہیں ہٹاتا. مشینیں نگرانی کرتی ہیں, اور لوگ سوچتے ہیں. چونکہ مشین "
                  "مدد کی ضرورت پر اشارہ دیتی ہے, ایک شخص کئی مشینیں سنبھال سکتا ہے. ان کا وقت فیصلے, مرمت, "
                  "معیار اور بہتری پر لگتا ہے. انجلی کی آپریٹر پوری شفٹ ایڈہیسو بیڈ کو تکتی رہتی تھی. اب وہ "
                  "دو اسٹیشن چلاتی ہے, اور مسئلے حل کرتی ہے. یہ سائیکل کیسے چلتا ہے?",
    },
    {
        "key": "p05", "num": 5, "title": "Step 1: Detect",
        "points": [("Define normal first", "نارمل طے کرنا"),
                   ("Then sense the deviation", "پھر آپ دیکھتے ہیں کب"),
                   ("Sensors, checks, tests, monitors", "سینسر, ویژن")],
        "example": "Normal bead: 2.0 to 2.4 mm wide, no gaps.",
        "example_cue": "انجلی کے لیے",
        "script": "سائیکل کے چار قدم ہیں. پکڑنا, روکنا, ٹھیک کرنا اور روک تھام. پکڑنے کے لیے پہلے ایک چیز "
                  "چاہیے. آپ کو نارمل طے کرنا ہوگا. جب تک اچھا معلوم نہ ہو, غیر معمولی محسوس نہیں ہو سکتا. "
                  "پھر آپ دیکھتے ہیں کب پروسیس اس سے ہٹتا ہے. سینسر, ویژن, ٹیسٹ, ٹارک مانیٹر اور آپریٹر "
                  "چیک, سب یہ کر سکتے ہیں. انجلی کے لیے نارمل تھا دو سے دو اعشاریہ چار ملی میٹر چوڑی بیڈ, "
                  "بغیر خلا کے. آگے کیا?",
    },
    {
        "key": "p06", "num": 6, "title": "Steps 2 to 4: Stop, Correct, Prevent",
        "points": [("Stop or contain to match the risk", "روکیں یا الگ کریں"),
                   ("Correct: restore the standard", "ٹھیک کرنے کا مطلب"),
                   ("Prevent: remove the root cause", "روک تھام کا مطلب")],
        "example": "Correcting isn't the same as preventing. A cleaned nozzle can block again.",
        "example_cue": "یہ یاد رکھیں",
        "script": "روکیں یا الگ کریں, خطرے کے مطابق. یہ مشین کا رکنا, اسٹیشن کا لاک, روکا گیا یونٹ, یا بلاک "
                  "ٹرانزیکشن ہو سکتا ہے. ٹھیک کرنے کا مطلب ہے منظور شدہ معیار بحال کرنا, اور متاثرہ پروڈکٹ "
                  "ڈھونڈنا. روک تھام کا مطلب ہے بنیادی وجہ ختم کرنا, اور معیار اپ ڈیٹ کرنا. یہ یاد رکھیں. "
                  "ٹھیک کرنا روک تھام نہیں. صاف کی گئی نوزل کل پھر بند ہو سکتی ہے. تو یہ آٹومیشن سے کیسے "
                  "مختلف ہے?",
    },
    {
        "key": "p07", "num": 7, "title": "Jidoka vs Plain Automation",
        "points": [("Automation does the work", "سادہ آٹومیشن"),
                   ("Jidoka also judges the work", "Jidoka کام کے بارے"),
                   ("Fast machines make fast defects", "تیز مشین")],
        "example": "Anjali's dispenser: fully automatic, but blind. It kept dispensing all night.",
        "example_cue": "انجلی کا ڈسپنسر",
        "script": "سادہ آٹومیشن کام کرتی ہے. Jidoka کام کے بارے میں فیصلہ جوڑتا ہے. عام مشین چلتی رہتی ہے, "
                  "جب تک کچھ پھنس نہ جائے. Jidoka مشین طے شدہ خرابی دیکھ کر رک جاتی ہے, اور انسان کو بلاتی "
                  "ہے. اور خطرہ یہ ہے. تیز مشین نقص بھی تیزی سے بناتی ہے. انجلی کا ڈسپنسر پوری طرح خودکار "
                  "تھا, مگر اندھا. وہ ساری رات پتلی بیڈ لگاتا رہا. کن اصولوں پر چلیں?",
    },
    {
        "key": "p08", "num": 8, "title": "Core Principles",
        "points": [("No defect forward", "کوئی نقص آگے نہیں"),
                   ("No abnormality hidden", "کوئی خرابی چھپی نہیں"),
                   ("No repeat accepted without action", "کوئی دہرایا مسئلہ")],
        "example": "Three questions: what's normal? How do we detect a deviation? What happens next?",
        "example_cue": "تین سوال پوچھیں",
        "script": "تین مختصر اصول یاد رکھیں. کوئی نقص آگے نہیں. کوئی خرابی چھپی نہیں. کوئی دہرایا مسئلہ "
                  "بغیر کارروائی قبول نہیں. مشین کی پکڑ اور انسانی فیصلہ ساتھ استعمال کریں. اور کبھی کچھ "
                  "سیکھے بغیر دوبارہ شروع نہ کریں. ہر رکاوٹ پروسیس کو تھوڑا مضبوط کرے. کسی بھی پروسیس پر "
                  "تین سوال پوچھیں. نارمل کیا ہے? انحراف کیسے پکڑیں گے? اور پکڑنے کے بعد ٹھیک کیا ہوگا? کیا "
                  "آپ اپنی لائن کے لیے جواب دے سکتے ہیں?",
    },
    {
        "key": "p09", "num": 9, "title": "Andon",
        "points": [("Green: normal", "سبز کا مطلب"),
                   ("Yellow: help needed", "پیلے کا مطلب"),
                   ("Red: stop, contain, escalate", "سرخ کا مطلب")],
        "example": "Anjali's rule: the team leader answers a yellow within two minutes.",
        "example_cue": "انجلی کی لائن پر",
        "script": "Andon مسئلوں کو روشنی, آواز یا اسکرین سے نظر آنے والا بناتا ہے. سبز کا مطلب نارمل, تو "
                  "معیار کے مطابق کام جاری رکھیں. پیلے کا مطلب مدد چاہیے, اور لیڈر فوراً آتا ہے. سرخ کا "
                  "مطلب سنگین خرابی. محفوظ طریقے سے روکیں, الگ کریں, اور آگے بتائیں. پھر آخری اچھا یونٹ "
                  "ڈھونڈیں. انجلی کی لائن پر ٹیم لیڈر ہر پیلے کا جواب دو منٹ میں دیتا ہے. آپ کی لائن پر مدد "
                  "کتنی جلدی پہنچتی ہے?",
    },
    {
        "key": "p10", "num": 10, "title": "An Andon Culture",
        "points": [("A call is useful information", "سچی Andon کال"),
                   ("Never punish a stop", "کبھی سزا نہ دیں"),
                   ("Calls may rise at first", "کالیں اکثر بڑھتی ہیں")],
        "example": "Andon calls doubled in month one, then halved by month three.",
        "example_cue": "انجلی کی لائن پر",
        "script": "Andon تبھی کام کرتا ہے جب لوگ اس پر بھروسہ کریں. سچی Andon کال مفید معلومات ہے, پریشانی "
                  "نہیں. رکنے پر کبھی سزا نہ دیں, ورنہ لوگ پیداوار بچانے کو مسئلے چھپائیں گے. اور ایک حیرت "
                  "کے لیے تیار رہیں. جب مسئلے نظر آنے لگیں تو شروع میں کالیں اکثر بڑھتی ہیں. انجلی کی لائن "
                  "پر پہلے مہینے Andon کالیں دگنی ہوئیں. تیسرے مہینے تک آدھی رہ گئیں, کیونکہ وجوہات ٹھیک ہو "
                  "رہی تھیں. کیا آپ کی ٹیم کال کرے گی?",
    },
    {
        "key": "p11", "num": 11, "title": "Strongest Controls First",
        "points": [("Eliminate, or prevent by design", "پہلے غلطی کا امکان"),
                   ("Detect and stop immediately", "پھر غلطی پکڑیں"),
                   ("Warnings and inspection last", "وارننگ اس کے بعد")],
        "example": "Good poka yoke: simple, close to the source, hard to bypass, easy to challenge-test.",
        "example_cue": "اچھا Poka",
        "script": "جتنا مضبوط کنٹرول ممکن ہو, لگائیں. پہلے غلطی کا امکان ختم کریں, یا ڈیزائن سے روکیں. پھر "
                  "غلطی پکڑیں اور فوراً روکیں. وارننگ اس کے بعد آتی ہے, اور آگے کی انسپیکشن صرف اضافی بچاؤ "
                  "ہے. اچھا Poka Yoke سادہ ہوتا ہے, جڑ کے قریب, اور اسے بائی پاس کرنا مشکل ہو. اور ہر شفٹ "
                  "اسے آزمانا آسان ہو. تو انجلی نے کیا بنایا?",
    },
    {
        "key": "p12", "num": 12, "title": "Anjali's Jidoka Station",
        "points": [("A sensor measures every bead", "ہر بیڈ ناپتا ہے"),
                   ("Out of limits: dispenser stops", "ڈسپنسر رک جاتا ہے"),
                   ("Andon, and hold to the last good unit", "Andon ٹیم لیڈر")],
        "example": "First real stop: one monitor affected, not 140.",
        "example_cue": "پہلا اصل رکنا",
        "script": "انہوں نے ایک ویژن سینسر لگایا جو ڈسپنس ہوتے ہی ہر بیڈ ناپتا ہے. اگر چوڑائی حد سے باہر ہو "
                  "تو ڈسپنسر رک جاتا ہے, اور یونٹ روک لیا جاتا ہے. Andon ٹیم لیڈر کو بلاتا ہے. آخری اچھے "
                  "یونٹ کے بعد سے سب چیک ہوتا ہے. پہلا اصل رکنا دو ہفتے بعد آیا. ایک مانیٹر متاثر ہوا, ایک "
                  "سو چالیس نہیں. مگر نوزل بند کیوں ہوئی?",
    },
    {
        "key": "p13", "num": 13, "title": "Root Cause After the Stop",
        "points": [("Stopping reveals; analysis improves", "رکنا مسئلہ دکھاتا ہے"),
                   ("Ask why, with evidence", "نوزل کیوں بند ہوئی"),
                   ("Fix it, then standardize", "تو انہوں نے")],
        "example": "Adhesive cured in the nozzle during breaks. No purge step in the standard.",
        "example_cue": "ایڈہیسو اس کے اندر جم گیا",
        "script": "رکنا مسئلہ دکھاتا ہے. بنیادی وجہ کا تجزیہ اسے بہتری میں بدلتا ہے. نوزل کیوں بند ہوئی? "
                  "وقفوں میں ایڈہیسو اس کے اندر جم گیا. کیوں? رکنے کے بعد صفائی کا قدم نہیں تھا. کیوں? "
                  "معیار میں وقفوں کا ذکر ہی نہیں تھا. تو انہوں نے ہر وقفے کے بعد خودکار صفائی, اور پریشر "
                  "مانیٹر لگایا. PFMEA اور SOP بھی اپ ڈیٹ ہوئے. کامیابی کیسے ناپیں گے?",
    },
    {
        "key": "p14", "num": 14, "title": "Measure the Right Things",
        "points": [("First pass yield and escapes", "فرسٹ پاس ییلڈ, اور"),
                   ("Andon رسپانس ٹائم", "Andon رسپانس ٹائم"),
                   ("Repeat abnormalities", "دہرائی خرابیاں")],
        "example": "First pass yield: 97.5% → 99.0%. Escapes: zero in 90 days.",
        "example_cue": "انجلی کے نتائج",
        "script": "ردعمل اور دہراؤ ناپیں, صرف رکنے کی تعداد نہیں. فرسٹ پاس ییلڈ, اور کسٹمر تک پہنچے نقص "
                  "دیکھیں. Andon رسپانس ٹائم ٹریک کریں, کال سے مدد پہنچنے تک. اور دہرائی خرابیاں دیکھیں. "
                  "وقت کے ساتھ یہ کم ہونی چاہئیں. انجلی کے نتائج واضح تھے. فرسٹ پاس ییلڈ ڈیڑھ پوائنٹ بڑھ کر "
                  "ننانوے فیصد ہوئی. نوے دن میں ایک بھی سیل باہر نہ گئی. یہ سب کون چلاتا ہے?",
    },
    {
        "key": "p15", "num": 15, "title": "Roles and Your Roadmap",
        "points": [("Operators detect, call and stop", "آپریٹر پکڑتے"),
                   ("Leaders respond and restore", "لیڈر جلدی جواب"),
                   ("A 30-60-90 day rollout", "نوے دن میں نافذ")],
        "example": "Days 0–30: define abnormal. 31–60: detect and train. 61–90: fix top repeats.",
        "example_cue": "پہلے تیس دن میں",
        "script": "ہر ایک کا کردار ہے. آپریٹر پکڑتے, کال کرتے, روکتے اور حقائق دیتے ہیں. لیڈر جلدی جواب "
                  "دیتے ہیں, اور معیار بحال کرتے ہیں. مینٹیننس سینسر اور انٹرلاک چالو رکھتی ہے, اور مینجمنٹ "
                  "رکنے کے حق کی حفاظت کرتی ہے. اسے نوے دن میں نافذ کریں. پہلے تیس دن میں غیر معمولی طے "
                  "کریں اور ایک پائلٹ چنیں. پھر پکڑ بنائیں اور تربیت دیں. آخر میں بڑی دہرائی وجوہات ٹھیک "
                  "کریں. آپ کہاں سے شروع کریں گے?",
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
        "q_script": "فوری جانچ. Jidoka عام آٹومیشن سے کیسے مختلف ہے? چند سیکنڈ سوچیں.",
        "a_script": "دوسرا جواب. یہ طے شدہ خرابی پکڑتا ہے, خود رکتا ہے, اور انسان کو بلاتا ہے. تو نقص بڑھتے "
                    "نہیں.",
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
        "q_script": "ایک اور, اور یہ ایک صورتحال ہے. آپریٹر کو غیر معمولی سیل نظر آتی ہے, مگر لائن ہدف سے "
                    "پیچھے ہے. اسے کیا کرنا چاہیے? سوچیں.",
        "a_script": "Andon کال کریں, اور یونٹ روک لیں, جیسا روکنے کے اصول کہتے ہیں. کوئی نقص آگے نہیں, کوئی "
                    "خرابی چھپی نہیں, چاہے پیداوار پیچھے ہو.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
