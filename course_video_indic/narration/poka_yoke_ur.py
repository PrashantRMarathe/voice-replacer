"""poka_yoke in Urdu, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Urdu neural female voice (ur-PK-UzmaNeural).

  bash tools/build_hindi.sh poka_yoke_ur --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "pk_ur"
NAME = "poka_yoke_ur"
LANG = "ur"
VOICE = "ur-PK-UzmaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Urdu script for the voice. Longest first.
SPOKEN = {
    "Shigeo Shingo": "شیگیو شنگو",
    "Poka Yokes": "پوکا یوکے",
    "Poka Yoke": "پوکا یوکے",
    "Pareto": "پیریٹو",
    "QRQC": "کیو آر کیو سی",
    "FMEA": "ایف ایم ای اے",
    "NVR": "این وی آر",
    "MES": "ایم ای ایس",
    "SOP": "ایس او پی",
    "PPM": "پی پی ایم",
    "SMT": "ایس ایم ٹی",
    "BOM": "بی او ایم",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "اٹھارہ ویڈیو ریکارڈر ایک اسکرو کے بغیر بھیج دیے گئے. آپریٹر ماہر اور محتاط تھی. بس وہ "
    "انسان تھی. جانی پہچانی بات ہے نا? اس سبق میں آپ Poka Yoke یعنی غلطی سے بچاؤ سیکھیں گے. "
    "آپ دیکھیں گے کہ پراسیس کیسے بنائیں کہ غلط کام ہو ہی نہ سکے, یا فوراً پکڑا جائے. ہم NVR "
    "اسمبلی لائن کی پراسیس انجینئر دیویا کو دیکھیں گے, جو کوالٹی کو یادداشت سے آزاد کرتی ہیں."
)
OUTRO_SCRIPT = (
    "تو تین باتیں یاد رکھیں. غلطیاں متوقع ہوتی ہیں, اس لیے انہیں ڈیزائن سے ختم کریں. پکڑنے سے "
    "بہتر روکنا ہے, اور وارننگ سے بہتر پکڑنا. اور ہر ڈیوائس کو خراب سیمپل سے آزمائیں, تاکہ "
    "پتا رہے وہ اب بھی کام کرتا ہے. اس ہفتے کا کام یہ ہے. اپنی لائن پر ایک چیکنگ ڈھونڈیں جو "
    "یادداشت پر چلتی ہو, اور اس کے لیے Poka Yoke کا خاکہ بنائیں. سبق مکمل کرنے پر مبارکباد. "
    "اگلے سبق میں آپ QRQC یعنی فوری ردعمل کوالٹی کنٹرول سیکھیں گے."
)

# Each page: title, 2-5 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Poka Yoke Is",
        "points": [("Japanese for mistake-proofing", "Poka Yoke جاپانی لفظ ہے"),
                   ("Don't rely on memory", "اس پر بھروسہ نہ کریں"),
                   ("Wrong action impossible, or seen instantly", "پراسیس ایسا بنائیں")],
        "example": "Divya replaced a 'check orientation' sticker with a keyed connector. A sticker warns. A "
                   "key prevents.",
        "example_cue": "دیویا کی لائن پر ایک اسٹیکر",
        "script": "بنیادی بات یہ ہے. Poka Yoke جاپانی لفظ ہے, مطلب غلطی سے بچاؤ. اس پر بھروسہ نہ کریں کہ "
                  "کسی کو صحیح کام یاد رہے گا. پراسیس ایسا بنائیں کہ غلط کام ہو ہی نہ سکے, یا فوراً نظر آ "
                  "جائے. دیویا کی لائن پر ایک اسٹیکر لگا تھا: کنیکٹر کی سمت چیک کریں. انہوں نے اس کی جگہ "
                  "کھانچے والا کنیکٹر لگایا جو صرف ایک طرف سے لگتا ہے. اسٹیکر خبردار کرتا ہے. کھانچا روک "
                  "دیتا ہے. تو یہ خیال آیا کہاں سے?",
    },
    {
        "key": "p02", "num": 2, "title": "Error vs Defect",
        "points": [("From the Toyota Production System", "Poka Yoke ٹویوٹا پروڈکشن سسٹم میں"),
                   ("Error: the wrong action", "غلطی وہ غلط کام ہے"),
                   ("Defect: the bad product that follows", "خرابی وہ خراب پروڈکٹ ہے"),
                   ("Stop the error before it's a defect", "آپ غلطی کو")],
        "example": "End-of-line inspection finds problems after the labor and parts are spent.",
        "example_cue": "لائن کے آخر کی انسپیکشن",
        "script": "Poka Yoke ٹویوٹا پروڈکشن سسٹم میں انجینئر Shigeo Shingo کے ذریعے پروان چڑھا. ان کی اہم "
                  "بات سادہ تھی. غلطی اور خرابی الگ چیزیں ہیں. غلطی وہ غلط کام ہے, جیسے کنیکٹر الٹا لگانا. "
                  "خرابی وہ خراب پروڈکٹ ہے جو اس کے بعد بنتی ہے. آپ غلطی کو خرابی بننے سے پہلے روکتے ہیں. "
                  "لائن کے آخر کی انسپیکشن مسئلے تب ڈھونڈتی ہے جب محنت اور پارٹس لگ چکے ہوں. اتنا انتظار "
                  "کیوں?",
    },
    {
        "key": "p03", "num": 3, "title": "The Control Hierarchy",
        "points": [("1 Eliminate: asymmetric locating pins", "سب سے بہتر"),
                   ("2 Prevent: barcode interlock", "اس کے بعد"),
                   ("3 Detect and stop: missing-screw sensor", "پھر پکڑیں اور روکیں"),
                   ("4 Warn: an alarm", "اس سے کمزور"),
                   ("5 Inspect later — weakest", "سب سے کمزور, بعد میں انسپیکشن")],
        "example": "Choose controls by how reliably they stop errors — not by how easy they are to install.",
        "example_cue": "کنٹرول اس بنیاد پر چنیں",
        "script": "سب کنٹرول برابر نہیں ہوتے. ان کی طاقت کی ترتیب یہ ہے. سب سے بہتر, غلطی کا امکان ہی ختم "
                  "کریں, جیسے اسیمیٹرک لوکیٹنگ پن. اس کے بعد, غلط کام روکیں, جیسے بارکوڈ انٹرلاک. پھر پکڑیں "
                  "اور روکیں, جیسے سینسر جو غائب اسکرو پکڑ لے. اس سے کمزور, وارننگ الارم. سب سے کمزور, بعد "
                  "میں انسپیکشن. کنٹرول اس بنیاد پر چنیں کہ وہ غلطی کتنے پکے طریقے سے روکتے ہیں, نہ کہ "
                  "لگانے میں کتنے آسان ہیں. آج آپ کی چیکنگ کس لیول پر ہے?",
    },
    {
        "key": "p04", "num": 4, "title": "Engineering Rules",
        "points": [("A positive pass signal, not 'no alarm'", "پہلا, پاس کا واضح سگنل"),
                   ("Fail safe on power or sensor loss", "دوسرا, کنٹرول خرابی میں بھی محفوظ رہے"),
                   ("Bypass: rare, logged, time-limited", "تیسرا, کوئی بھی بائی پاس"),
                   ("Test it with wrong conditions", "چوتھا, جب تک")],
        "example": "Divya pulled the sensor cable during a trial. The fixture stayed locked.",
        "example_cue": "دیویا نے ٹرائل میں سینسر کی کیبل",
        "script": "چار انجینئرنگ اصول اپنائیں. پہلا, پاس کا واضح سگنل دیکھیں, صرف الارم کا نہ بجنا کافی "
                  "نہیں. دوسرا, کنٹرول خرابی میں بھی محفوظ رہے. بجلی یا سینسر چلا جائے تو کام رک جائے. "
                  "تیسرا, کوئی بھی بائی پاس کم ہو, ریکارڈ ہو اور وقت کی حد میں ہو. چوتھا, جب تک غلط حالات "
                  "میں ٹیسٹ نہ کر لیں, یہ دعویٰ نہ کریں کہ یہ کام کرتا ہے. دیویا نے ٹرائل میں سینسر کی کیبل "
                  "کھینچ دی. فکسچر لاک ہی رہا. تو Poka Yoke کی کون سی قسمیں ہیں?",
    },
    {
        "key": "p05", "num": 5, "title": "Three Methods",
        "points": [("Contact: shape, size, position", "کانٹیکٹ طریقہ"),
                   ("Fixed value: the right count", "فکسڈ ویلیو طریقہ"),
                   ("Motion step: the right sequence", "موشن اسٹیپ طریقہ")],
        "example": "Orientation problem → contact. Missing part → fixed value. Scan, program, test, label in "
                   "order → motion step.",
        "example_cue": "سمت کا مسئلہ ہے",
        "script": "تین کلاسک طریقے ہیں. کانٹیکٹ طریقہ شکل, سائز یا پوزیشن سے صحیح اور غلط میں فرق کرتا ہے. "
                  "اسیمیٹرک نیسٹ اس کی ایک مثال ہے. فکسڈ ویلیو طریقہ گنتی چیک کرتا ہے, جیسے کاؤنٹر جسے پورے "
                  "چھ اسکرو چاہئیں. موشن اسٹیپ طریقہ ترتیب چیک کرتا ہے. اسکین, پروگرام, ٹیسٹ, پھر لیبل, اسی "
                  "ترتیب میں. ہر طریقہ روک بھی سکتا ہے اور پکڑ بھی. سمت کا مسئلہ ہے? کانٹیکٹ استعمال کریں. "
                  "کوئی پارٹ غائب ہے? فکسڈ ویلیو استعمال کریں.",
    },
    {
        "key": "p06", "num": 6, "title": "Human Error Is Predictable",
        "points": [("Human errors are predictable", "انسانی غلطیاں متوقع ہوتی ہیں"),
                   ("Skip, wrong part, reversed, out of order", "لوگ اسٹیپ چھوڑ دیتے ہیں"),
                   ("Ask what made it possible, not who", "تو یہ پوچھیں")],
        "example": "Wrong firmware → similar recipe names → model chosen by hand → MES scan not linked to "
                   "the programmer.",
        "example_cue": "دیویا نے غلط فرم ویئر",
        "script": "انسانی غلطیاں متوقع ہوتی ہیں, اس لیے انہیں سسٹم کا رسک سمجھیں. لوگ اسٹیپ چھوڑ دیتے ہیں, "
                  "غلط پارٹ اٹھا لیتے ہیں, چیزیں الٹی لگاتے ہیں, یا ترتیب بدل دیتے ہیں. غلط سیٹنگ ڈالتے "
                  "ہیں, یا لیبل ملا دیتے ہیں. تو یہ پوچھیں کہ غلطی کیوں ممکن ہوئی, یہ نہیں کہ کس نے کی. "
                  "دیویا نے غلط فرم ویئر کی وجہ ملتے جلتے ناموں والی ریسیپیز میں پائی. ماڈل ہاتھ سے چنا "
                  "جاتا تھا. MES اسکین پروگرامر سے جڑا نہیں تھا. کیا حل ابھی سے نظر آ رہا ہے?",
    },
    {
        "key": "p07", "num": 7, "title": "An 8-Step Design Method",
        "points": [("Define, observe, measure, find the cause", "خرابی کو واضح کریں"),
                   ("Choose the simplest robust idea", "سب سے سادہ"),
                   ("Prototype and challenge with bad parts", "پروٹوٹائپ بنائیں"),
                   ("Update the SOP, train, monitor", "پھر SOP اپ ڈیٹ کریں")],
        "example": "Agree success before installing: wrong parts rejected, good parts pass, pace still "
                   "holds.",
        "example_cue": "کچھ بھی لگانے سے پہلے",
        "script": "کراس فنکشنل ٹیم بنائیں, اور آٹھ اسٹیپس میں کام کریں. خرابی کو واضح کریں. اصل کام کو "
                  "دیکھیں, اور پتا لگائیں کہ غلطی کہاں ہوتی ہے. بیس لائن ناپیں, اور وجہ ڈھونڈیں. سب سے سادہ "
                  "اور مضبوط آئیڈیا چنیں. پروٹوٹائپ بنائیں, اور اچھے اور خراب پارٹس سے اسے آزمائیں. پھر SOP "
                  "اپ ڈیٹ کریں, ٹریننگ دیں, اور نگرانی جاری رکھیں. کچھ بھی لگانے سے پہلے طے کریں کہ کامیابی "
                  "کیسی ہوگی. غلط پارٹس رد ہوں, اچھے پاس ہوں, اور آپ کی رفتار برقرار رہے.",
    },
    {
        "key": "p08", "num": 8, "title": "Assembly Applications",
        "points": [("Torque signal linked to the work order", "انہوں نے اسکرو ڈرائیور"),
                   ("Fixture releases only when every screw is good", "فکسچر تبھی کھلتا ہے"),
                   ("Keyed connectors, gasket sensor", "انہوں نے کھانچے والے")],
        "example": "Missing screws: 18 in 10,000 → 1 in 10,000, about 94% fewer.",
        "example_cue": "غائب اسکرو دس ہزار میں",
        "script": "اب چلتے ہیں دیویا کی اسمبلی لائن پر. سب سے بڑا مسئلہ غائب اسکرو تھے. انہوں نے اسکرو "
                  "ڈرائیور کا ٹارک سگنل ورک آرڈر سے جوڑ دیا. فکسچر تبھی کھلتا ہے جب ہر اسکرو کا نتیجہ ٹھیک "
                  "ہو. مقناطیسی ٹرے یہ ثابت نہیں کر سکتی تھی. غائب اسکرو دس ہزار میں اٹھارہ سے گھٹ کر ایک "
                  "رہ گئے. یعنی تقریباً چورانوے فیصد کم. انہوں نے کھانچے والے کنیکٹر اور بند کرنے سے پہلے "
                  "گیسکٹ سینسر بھی لگایا. اور اندر کے بورڈز کا کیا?",
    },
    {
        "key": "p09", "num": 9, "title": "SMT and Test Applications",
        "points": [("Every feeder reel scanned against the BOM", "اس لیے ہر فیڈر ریل"),
                   ("Program version checked before start", "مشین چلنے سے پہلے"),
                   ("Serial bound to model, firmware, pass record", "ٹیسٹ پر ہر سیریل نمبر"),
                   ("Network drop must never 'pass'", "اور یقینی بنائیں")],
        "example": "Divya's tester can't print a label without a pass record for that serial.",
        "example_cue": "دیویا کا ٹیسٹر",
        "script": "بورڈ لائن پر غلط سیٹنگ بہت جلد ہزاروں خرابیاں بنا سکتی ہے. اس لیے ہر فیڈر ریل کو بل آف "
                  "میٹیریلز سے ملا کر اسکین کریں. مشین چلنے سے پہلے پروگرام ورژن چیک کریں. ٹیسٹ پر ہر سیریل "
                  "نمبر کو اس کے ماڈل, فرم ویئر اور پاس ریکارڈ سے جوڑیں. دیویا کا ٹیسٹر اس ریکارڈ کے بغیر "
                  "لیبل نہیں چھاپ سکتا. اور یقینی بنائیں کہ نیٹ ورک بند ہونے سے کبھی جھوٹا پاس نہ بنے. کیا "
                  "آپ نے اپنا سسٹم ایسے ٹیسٹ کیا ہے?",
    },
    {
        "key": "p10", "num": 10, "title": "Packing and Dispatch",
        "points": [("Serial scan + carton label match", "اس لیے سیریل اسکین کریں"),
                   ("Accessories counted before closing", "ڈبہ بند ہونے سے پہلے"),
                   ("Weight checks have blind spots", "وزن کی چیکنگ مدد کرتی ہے"),
                   ("Barcodes can be defeated", "بارکوڈ خود بخود")],
        "example": "A wrong adapter weighed the same as the right one — a shaped kit tray caught it.",
        "example_cue": "دیویا کو ایک غلط اڈاپٹر",
        "script": "ایک بہترین پروڈکٹ بھی پیکنگ پر شکایت بن سکتی ہے. اس لیے سیریل اسکین کریں, کارٹن لیبل "
                  "ملائیں, اور ڈبہ بند ہونے سے پہلے ایکسیسریز گنیں. وزن کی چیکنگ مدد کرتی ہے, مگر اس میں "
                  "کچھ کمزوریاں ہیں. دیویا کو ایک غلط اڈاپٹر ملا جس کا وزن صحیح والے جتنا تھا. اسے شکل والی "
                  "کٹ ٹرے نے پکڑا. اور یاد رکھیں, بارکوڈ خود بخود غلطی سے محفوظ نہیں ہوتا. ڈپلیکیٹ لیبل اور "
                  "مینوئل اوور رائیڈ اسے ناکام کر سکتے ہیں. تو کیا ہر حل مہنگا ہونا چاہیے?",
    },
    {
        "key": "p11", "num": 11, "title": "Low-Cost & Safe",
        "points": [("Simple: pins, guides, switches, trays", "پن, گائیڈ, لمٹ سوئچ"),
                   ("Never create a pinch point", "کوئی ڈیوائس کبھی"),
                   ("Quality sensors aren't safety systems", "عام کوالٹی سینسر"),
                   ("Plan cleaning and calibration", "اس کی صفائی")],
        "example": "Divya's best device cost ₹1,200: two pins that stop the rear panel going on upside down.",
        "example_cue": "دیویا کا سب سے اچھا ڈیوائس",
        "script": "بالکل نہیں. کئی بہترین Poka Yokes سادہ ہوتے ہیں. پن, گائیڈ, لمٹ سوئچ, گنتی والی ٹرے, اور "
                  "گو نو گو گیج. دیویا کا سب سے اچھا ڈیوائس بارہ سو روپے کا تھا. دو پن جو پچھلا پینل الٹا "
                  "لگنے سے روکتے ہیں. لیکن حفاظت سب سے پہلے. کوئی ڈیوائس کبھی ہاتھ دبنے کی جگہ نہ بنائے. "
                  "اور عام کوالٹی سینسر سیفٹی سسٹم نہیں ہوتا. اس کی صفائی اور کیلیبریشن کا پلان بھی بنائیں. "
                  "تو اسے قائم کیسے رکھیں?",
    },
    {
        "key": "p12", "num": 12, "title": "FMEA, Control Plan & Audits",
        "points": [("FMEA: link to the failure mode", "FMEA میں"),
                   ("Control plan: method and reaction", "کنٹرول پلان میں"),
                   ("Standard work: pass signal, who resets", "اسٹینڈرڈ ورک میں"),
                   ("Audit with a known bad sample", "اسے ایک معلوم خراب سیمپل")],
        "example": "Divya feeds every device a known bad sample, every shift.",
        "example_cue": "دیویا ہر شفٹ میں",
        "script": "ہر ڈیوائس کو اپنے کوالٹی سسٹم کا حصہ بنائیں. FMEA میں اسے اس فیلیئر موڈ سے جوڑیں جسے یہ "
                  "کنٹرول کرتا ہے. کنٹرول پلان میں طریقہ اور ردعمل لکھیں. اسٹینڈرڈ ورک میں دکھائیں کہ پاس "
                  "کیسا ہوتا ہے, اور ڈیوائس کو ری سیٹ کون کر سکتا ہے. پھر اس کا آڈٹ کریں. صرف یہ نہ دیکھیں "
                  "کہ ڈیوائس موجود ہے. اسے ایک معلوم خراب سیمپل دیں, اور تصدیق کریں کہ وہ اسے رد کرتا ہے. "
                  "دیویا ہر شفٹ میں یہی کرتی ہیں. فائدہ کیسے ناپیں?",
    },
    {
        "key": "p13", "num": 13, "title": "KPIs & Savings",
        "points": [("Defect PPM and escapes down", "خرابی کا PPM"),
                   ("First pass yield up", "فرسٹ پاس ییلڈ بڑھنی چاہیے"),
                   ("Watch false rejects", "اور غلط ریجیکٹ")],
        "example": "60,000 units/month, defects cut from 0.8% to 0.2% ≈ ₹65,000 saved a month, minus running "
                   "cost.",
        "example_cue": "دیویا کی لائن",
        "script": "نتیجہ بھی ناپیں اور اپنے ڈیوائس کی صحت بھی. خرابی کا PPM اور کسٹمر تک پہنچی خرابیاں کم "
                  "ہوں. فرسٹ پاس ییلڈ بڑھنی چاہیے. اور غلط ریجیکٹ پر نظر رکھیں. جو سینسر اچھے یونٹ بار بار "
                  "رد کرے, لوگ اسے بائی پاس کرنے لگتے ہیں. دیویا کی لائن مہینے میں ساٹھ ہزار یونٹ بناتی ہے. "
                  "خرابی تقریباً ایک فیصد سے اس کے چوتھائی تک لانے سے ہر ماہ تقریباً پینسٹھ ہزار روپے بچتے "
                  "ہیں. پھر چلانے کا خرچ نکال دیں.",
    },
    {
        "key": "p14", "num": 14, "title": "90-Day Roadmap",
        "points": [("Weeks 1–2: top failure modes + baseline", "پہلے دو ہفتوں میں"),
                   ("Weeks 3–4: design options, agree logic", "اگلے دو ہفتوں میں"),
                   ("Month 2: pilot one station", "دوسرے مہینے میں"),
                   ("Month 3: document, train, copy", "آخری مہینے میں")],
        "example": "Test every wrong condition you know during the pilot.",
        "example_cue": "ہر وہ غلط حالت ٹیسٹ کریں",
        "script": "یہ رہا ایک سادہ نوے دن کا پلان. پہلے دو ہفتوں میں Pareto اور FMEA سے اپنے بڑے فیلیئر موڈ "
                  "چنیں, اور بیس لائن طے کریں. اگلے دو ہفتوں میں آپشن ڈیزائن کریں اور لاجک پر اتفاق کریں. "
                  "دوسرے مہینے میں ایک اسٹیشن پر پائلٹ کریں, اور ہر وہ غلط حالت ٹیسٹ کریں جو آپ جانتے ہیں. "
                  "آخری مہینے میں دستاویزات اپ ڈیٹ کریں, لوگوں کو ٹریننگ دیں, پھر اسے دوسری لائنوں پر لاگو "
                  "کریں. اس کے ہر حصے کا ذمہ دار کون ہے?",
    },
    {
        "key": "p15", "num": 15, "title": "Release Checklist",
        "points": [("Failure mode clear, with a baseline", "کیا فیلیئر موڈ واضح ہے"),
                   ("Safety and ergonomics reviewed", "کیا سیفٹی اور ارگونومکس"),
                   ("Bad samples tested on every model", "کیا ہر ماڈل پر"),
                   ("Power loss, offline, bypass handled", "کیا یہ بجلی جانے")],
        "example": "Production owns the station. Engineering designs it. Quality challenge-tests it.",
        "example_cue": "اسٹیشن کی ذمہ داری پروڈکشن کی ہے",
        "script": "اسٹیشن کی ذمہ داری پروڈکشن کی ہے. انجینئرنگ اسے ڈیزائن کرتی ہے, اور کوالٹی اسے چیلنج "
                  "ٹیسٹ کرتی ہے. کوئی بھی ڈیوائس جاری کرنے سے پہلے آخری چیک لسٹ چلائیں. کیا فیلیئر موڈ واضح "
                  "ہے, بیس لائن کے ساتھ? کیا سیفٹی اور ارگونومکس کا جائزہ ہوا? کیا ہر ماڈل پر خراب سیمپل سے "
                  "ٹیسٹ ہوا? کیا یہ بجلی جانے, آف لائن موڈ اور بائی پاس کو سنبھالتا ہے? بہترین Poka Yoke "
                  "صحیح کام کو آسان اور غلط کو ناممکن بنا دیتا ہے.",
    },
]

# The picture beside each page's boxes (same layouts and icons as English, Urdu
# labels). Items appear with their box: `with` = box index or "example".
VISUALS = {
    "p01": {"type": "versus", "items": [
        {"label": "A sticker warns", "sub": "'Check orientation'", "icon": "sticker", "with": "example"},
        {"label": "A key prevents", "sub": "Fits only one way", "icon": "key", "with": "example"}]},
    "p02": {"type": "flow", "stop": {"after": 0, "label": "STOP HERE", "with": 3}, "items": [
        {"label": "Error", "sub": "The wrong action", "icon": "hand", "tone": "bad", "with": 1},
        {"label": "Defect", "sub": "The bad product", "icon": "cross", "tone": "bad", "with": 2},
        {"label": "Found at end of line", "sub": "Labor and parts already spent", "icon": "search", "tone": "bad", "with": "example"}]},
    "p03": {"type": "ladder", "items": [
        {"label": "Eliminate", "icon": "pin"}, {"label": "Prevent", "icon": "barcode"},
        {"label": "Detect and stop", "icon": "sensor"}, {"label": "Warn", "icon": "warning"},
        {"label": "Inspect later", "icon": "search"}]},
    "p04": {"type": "icons", "items": [
        {"label": "Positive pass", "icon": "check"}, {"label": "Fail safe", "icon": "power"},
        {"label": "Bypass logged", "icon": "lock"}, {"label": "Test wrong cases", "icon": "test"}]},
    "p05": {"type": "icons", "items": [
        {"label": "Contact", "sub": "Shape, size, position", "icon": "shape"},
        {"label": "Fixed value", "sub": "The right count", "icon": "count"},
        {"label": "Motion step", "sub": "The right order", "icon": "sequence"}]},
    "p06": {"type": "flow", "items": [
        {"label": "Similar recipe names", "icon": "sticker", "tone": "bad", "with": 2},
        {"label": "Model chosen by hand", "icon": "hand", "tone": "bad", "with": 2},
        {"label": "Wrong firmware", "icon": "chip", "tone": "bad", "with": 2},
        {"label": "Fix: link the MES scan", "sub": "to the programmer", "icon": "barcode", "tone": "good", "with": "example"}]},
    "p07": {"type": "steps", "items": [
        {"label": "Define", "with": 0}, {"label": "Observe", "with": 0},
        {"label": "Measure", "with": 0}, {"label": "Find the cause", "with": 0},
        {"label": "Choose an idea", "with": 1}, {"label": "Prototype", "with": 2},
        {"label": "Challenge it", "with": 2}, {"label": "Standardize", "with": 3}]},
    "p08": {"type": "assembly", "label": "Divya's NVR line: the fixture counts every screw",
            "then": {"type": "compare", "before": {"label": "Before", "value": 18}, "after": {"label": "After", "value": 1},
                     "unit": "missing screws per 10,000 units", "note": "about 94% fewer"}},
    "p09": {"type": "flow", "stop": {"after": 2, "label": "NO PASS, NO LABEL", "with": "example"}, "items": [
        {"label": "Reel scanned vs BOM", "icon": "barcode", "with": 0},
        {"label": "Program version checked", "icon": "chip", "with": 1},
        {"label": "Pass record per serial", "icon": "test", "with": 2},
        {"label": "Label prints", "icon": "label", "tone": "good", "with": "example"}]},
    "p10": {"type": "versus", "items": [
        {"label": "Weight check", "sub": "Wrong adapter, same weight", "icon": "scale", "with": "example"},
        {"label": "Shaped kit tray", "sub": "Wrong adapter can't fit", "icon": "tray", "with": "example"}]},
    "p11": {"type": "stat", "value": 1200, "prefix": "₹", "icon": "pin", "label": "Two locating pins",
            "unit": "No more rear panels fitted upside down"},
    "p12": {"type": "flow", "items": [
        {"label": "FMEA", "sub": "The failure mode", "icon": "clipboard"},
        {"label": "Control plan", "sub": "Method and reaction", "icon": "shield"},
        {"label": "Standard work", "sub": "Pass signal, who resets", "icon": "person"},
        {"label": "Audit", "sub": "A known bad sample", "icon": "test", "tone": "good"}]},
    "p13": {"type": "compare", "before": {"label": "Before", "value": 0.8}, "after": {"label": "After", "value": 0.2},
            "suffix": "%", "decimals": 1, "unit": "defect rate, 60,000 units a month", "note": "≈ ₹65,000 saved a month"},
    "p14": {"type": "timeline", "items": [
        {"label": "Failure modes + baseline", "sub": "W1–2", "span": 2, "icon": "search"},
        {"label": "Design options, agree logic", "sub": "W3–4", "span": 2, "icon": "gear"},
        {"label": "Pilot one station", "sub": "Month 2", "span": 4, "icon": "test"},
        {"label": "Document, train, copy", "sub": "Month 3", "span": 4, "icon": "clipboard"}]},
    "p15": {"type": "icons", "items": [
        {"label": "Production", "sub": "Owns the station", "icon": "person", "with": "example"},
        {"label": "Engineering", "sub": "Designs it", "icon": "gear", "with": "example"},
        {"label": "Quality", "sub": "Challenge-tests it", "icon": "shield", "with": "example"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "A fixture won't release until it counts all six screws. Which Poka Yoke method is this?",
        "options": ["Contact method", "Fixed-value method", "Motion-step method"],
        "correct": 1,
        "explanation": "It confirms the correct count, so it's the fixed-value method. Contact checks shape or "
                       "position; motion-step checks sequence.",
        "q_script": "فوری سوال. ایک فکسچر تب تک نہیں کھلتا جب تک پورے چھ اسکرو نہ گن لے. یہ Poka Yoke کا کون "
                    "سا طریقہ ہے? چند سیکنڈ سوچیں.",
        "a_script": "یہ فکسڈ ویلیو طریقہ ہے. یہ صحیح گنتی کی تصدیق کرتا ہے. کانٹیکٹ شکل چیک کرتا ہے, اور موشن "
                    "اسٹیپ ترتیب.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "A new gasket sensor rejects so many good units that operators start bypassing it. What "
                    "should the team do FIRST?",
        "options": ["Remove the sensor", "Discipline the operators",
                    "Control the bypass and fix the false rejects with verified samples",
                    "Add a reminder sign"],
        "correct": 2,
        "explanation": "False rejects invite bypass. Lock down the bypass, then improve positioning, lighting or "
                       "thresholds using known good and bad samples, and track the false-reject rate.",
        "q_script": "ایک اور, اور یہ ایک صورتحال ہے. نیا گیسکٹ سینسر اتنے اچھے یونٹ رد کرتا ہے کہ آپریٹر اسے "
                    "بائی پاس کرنے لگتے ہیں. ٹیم کو پہلے کیا کرنا چاہیے? ذرا سوچیں.",
        "a_script": "بائی پاس کو کنٹرول کریں, پھر غلط ریجیکٹ ٹھیک کریں. معلوم اچھے اور خراب سیمپل سے سینسر کی "
                    "سیٹنگ بہتر کریں. غلط ریجیکٹ لوگوں کو ڈیوائس بائی پاس کرنے پر اکساتے ہیں.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
