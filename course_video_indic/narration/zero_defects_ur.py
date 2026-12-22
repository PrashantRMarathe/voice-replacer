"""zero_defects in Urdu, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Urdu neural female voice (ur-PK-UzmaNeural).

  bash tools/build_hindi.sh zero_defects_ur --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "zd_ur"
NAME = "zero_defects_ur"
LANG = "ur"
VOICE = "ur-PK-UzmaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Urdu script for the voice. Longest first.
SPOKEN = {
    "Zero Defects": "زیرو ڈیفیکٹس",
    "Poka Yoke": "پوکا یوکے",
    "Crosby": "کروسبی",
    "Jidoka": "جیدوکا",
    "Andon": "اینڈون",
    "PFMEA": "پی ایف ایم ای اے",
    "DPMO": "ڈی پی ایم او",
    "Cpk": "سی پی کے",
    "PPM": "پی پی ایم",
    "FPY": "ایف پی وائی",
    "SOP": "ایس او پی",
    "SKU": "ایس کے یو",
    "Cp": "سی پی",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "ایک کنیکٹر, غلط بیٹھا ہوا. وہ ہر بصری جانچ سے گزر گیا. پھر چار سو فون ری ورک کے لیے واپس "
    "آئے. جانی پہچانی بات ہے نا? اس سبق میں آپ Zero Defects سیکھیں گے. آپ دیکھیں گے کہ کوالٹی "
    "کو ایمانداری سے کیسے ناپیں, اور ایسی غلطیوں کو ناممکن کیسے بنائیں. ہم موبائل فون اسمبلی "
    "لائن کی لائن انجینئر پریا کو دیکھیں گے, جو بالکل یہی کرتی ہیں."
)
OUTRO_SCRIPT = (
    "تو تین باتیں یاد رکھیں. نقائص کو روکیں, صرف ان کی انسپیکشن نہ کریں. واضح تعریفوں کے ساتھ "
    "ایمانداری سے ناپیں. اور جب کچھ فیل ہو, تو سسٹم ٹھیک کریں, انسان کو نہیں. اس ہفتے آپ کا "
    "کام یہ ہے. اپنی لائن پر بار بار آنے والا ایک نقص چنیں, اور پوچھیں کہ اسے ناممکن کیسے "
    "بنائیں. سبق مکمل کرنے پر شاباش, اور اے سے زیڈ تک پورا کورس بھی. اب جائیں اور اپنی لائن "
    "پر ایک بہتری لائیں."
)

# Each page: title, 2-5 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "Meaning & Philosophy",
        "points": [("Every defect is preventable", "ہر نقص کو روکا جا سکنے والا مانتا ہے"),
                   ("Right the first time", "آپ کا مقصد ہے"),
                   ("Design and control the process", "پروسیس کو اچھی طرح ڈیزائن اور کنٹرول"),
                   ("A discipline, not a promise", "یہ ایک نظم و ضبط ہے")],
        "example": "Priya's line: a station now confirms the connector is seated before electrical test.",
        "example_cue": "پریا کی لائن پر",
        "script": "بنیادی بات یہ ہے. Zero Defects ہر نقص کو روکا جا سکنے والا مانتا ہے, کاروبار کا عام خرچ "
                  "نہیں. آپ کا مقصد ہے ہر یونٹ پہلی بار میں ٹھیک بنے. کیسے? پروسیس کو اچھی طرح ڈیزائن اور "
                  "کنٹرول کر کے. یہ ایک نظم و ضبط ہے, یہ وعدہ نہیں کہ کبھی کچھ غلط نہیں ہوگا. پریا کی لائن "
                  "پر اب ایک اسٹیشن الیکٹریکل ٹیسٹ سے پہلے پکا کرتا ہے کہ کنیکٹر بیٹھا ہے. تو یہ خیال کہاں "
                  "سے آیا?",
    },
    {
        "key": "p02", "num": 2, "title": "History & Business Value",
        "points": [("Crosby, 1960s: quality = meeting requirements", "فلپ Crosby نے"),
                   ("Lean adds built-in quality & mistake-proofing", "آج کا لین"),
                   ("Fix the system, not the person", "آپ سسٹم ٹھیک کرتے ہیں"),
                   ("Leaders remove barriers; operators stop & react", "لیڈر رکاوٹیں ہٹاتے ہیں")],
        "example": "To win leaders' support, you need to show the money.",
        "example_cue": "مگر یہ حمایت پانے کے لیے",
        "script": "فلپ Crosby نے انیس سو ساٹھ کی دہائی میں Zero Defects کو مشہور کیا. ان کی تعریف سادہ ہے. "
                  "کوالٹی کا مطلب ہے واضح طے شدہ تقاضے پورے کرنا. آج کا لین اس میں بلٹ اِن کوالٹی, اسٹینڈرڈ "
                  "ورک اور غلطی سے بچاؤ جوڑتا ہے. اصل تبدیلی یہ ہے. جب نقص ہو, تو آپ سسٹم ٹھیک کرتے ہیں, "
                  "انسان کو الزام نہیں دیتے. لیڈر رکاوٹیں ہٹاتے ہیں, اور آپریٹرز پر بھروسا ہوتا ہے کہ وہ "
                  "رکیں اور ردعمل دیں. مگر یہ حمایت پانے کے لیے آپ کو پیسہ دکھانا ہوگا.",
    },
    {
        "key": "p03", "num": 3, "title": "Cost of Poor Quality",
        "points": [("Internal failure: scrap, rework, retest", "اندرونی ناکامیوں میں"),
                   ("External failure: warranty, returns", "بیرونی ناکامیوں میں"),
                   ("Hidden: delays, handling, lost capacity", "پھر آتے ہیں چھپے خرچ"),
                   ("Prevention costs far less", "روک تھام کہیں سستی ہے")],
        "example": "Priya's line: 400 reworked phones = ₹32,000 of direct rework — before a single late "
                   "shipment.",
        "example_cue": "پچھلے مہینے پریا کی لائن",
        "script": "خراب کوالٹی آپ کی سوچ سے زیادہ مہنگی ہے. اندرونی ناکامیوں میں اسکریپ, ری ورک اور ری ٹیسٹ "
                  "شامل ہیں. بیرونی ناکامیوں میں وارنٹی کلیم اور واپسیاں شامل ہیں. پھر آتے ہیں چھپے خرچ, "
                  "جیسے دیر, اضافی ہینڈلنگ اور کھوئی ہوئی گنجائش. پچھلے مہینے پریا کی لائن نے چار سو فون ری "
                  "ورک کیے. یہ بتیس ہزار روپے کا براہ راست ری ورک ہے, کسی ایک لیٹ شپمنٹ سے بھی پہلے. روک "
                  "تھام کہیں سستی ہے. تو کیسے ناپیں کہ کوالٹی کہاں ضائع ہوتی ہے?",
    },
    {
        "key": "p04", "num": 4, "title": "FTR, FPY & RTY",
        "points": [("First Time Right: no correction at all", "فرسٹ ٹائم رائٹ کا مطلب"),
                   ("First Pass Yield: pass a step first time", "فرسٹ پاس ییلڈ ان یونٹس"),
                   ("Rolled Throughput Yield: multiply every step", "رولڈ تھروپٹ ییلڈ ہر مرحلے")],
        "example": "Three stages at 98% each give only about 94% together.",
        "example_cue": "تین مرحلے, ہر ایک اٹھانوے",
        "script": "تین ییلڈ پیمانوں سے شروع کریں. فرسٹ ٹائم رائٹ کا مطلب ہے بغیر کسی درستی کے تقاضے پورے "
                  "کرنا. فرسٹ پاس ییلڈ ان یونٹس کا حصہ ہے جو کسی مرحلے سے پہلی بار میں پاس ہوں. رولڈ تھروپٹ "
                  "ییلڈ ہر مرحلے کی ییلڈ کو آپس میں ضرب دیتا ہے. یہاں جال ہے. تین مرحلے, ہر ایک اٹھانوے "
                  "فیصد, بہت اچھا لگتا ہے. مل کر یہ صرف تقریباً چورانوے فیصد دیتے ہیں. آپ کی لائن کا کون سا "
                  "مرحلہ خاموشی سے کُل کو نیچے کھینچتا ہے?",
    },
    {
        "key": "p05", "num": 5, "title": "PPM, DPMO & Targets",
        "points": [("PPM: defective units per million", "PPM فی ملین"),
                   ("DPMO: defects per million opportunities", "DPMO فی ملین"),
                   ("Report sample size and scope", "ہمیشہ اپنا نمونہ"),
                   ("Never compare PPM with DPMO", "اور کبھی")],
        "example": "Priya found 25 bad phones in 50,000 = 500 PPM.",
        "example_cue": "پریا کو پچاس ہزار میں پچیس",
        "script": "نقص کی شرح کو درست نسب نما چاہیے. PPM فی ملین خراب یونٹ گنتا ہے. DPMO فی ملین مواقع پر "
                  "نقائص گنتا ہے. اس لیے پہلے ہر یونٹ کے مواقع طے کریں. پریا کو پچاس ہزار میں پچیس خراب فون "
                  "ملے. یہ پانچ سو PPM ہے. ہمیشہ اپنا نمونہ سائز اور دائرہ بتائیں. اور کبھی PPM کا DPMO سے "
                  "موازنہ نہ کریں. اب, نقص بننے سے ہی کیسے روکیں?",
    },
    {
        "key": "p06", "num": 6, "title": "Quality at Source",
        "points": [("Every operation owns its output", "ہر آپریشن اپنے آؤٹ پٹ"),
                   ("Next station = your customer", "اگلے اسٹیشن کو"),
                   ("Check inputs and setup, follow the SOP", "پہلے اپنے اِن پٹ"),
                   ("Wrong? Stop, segregate, escalate", "اگر کچھ غلط لگے")],
        "example": "Set-top box line: operators check the thermal pad and screw torque before a unit moves "
                   "on.",
        "example_cue": "ساتھ والی سیٹ ٹاپ باکس لائن",
        "script": "سورس پر کوالٹی کا مطلب ہے ہر آپریشن اپنے آؤٹ پٹ کا ذمہ دار ہے. اگلے اسٹیشن کو اپنا کسٹمر "
                  "سمجھیں. پہلے اپنے اِن پٹ اور سیٹ اپ چیک کریں, پھر موجودہ SOP پر چلیں. اگر کچھ غلط لگے, "
                  "تو رکیں, الگ کریں اور اوپر بتائیں. اسے آگے نہ بڑھائیں. ساتھ والی سیٹ ٹاپ باکس لائن پر "
                  "آپریٹرز یونٹ آگے جانے سے پہلے تھرمل پیڈ اور اسکرو ٹارک چیک کرتے ہیں. بعد کی انسپیکشن غیر "
                  "مستحکم پروسیس کو نہیں بچا سکتی. مگر اگر لوگ پھر بھی چوکیں تو?",
    },
    {
        "key": "p07", "num": 7, "title": "Poka Yoke",
        "points": [("Poka Yoke = mistake-proofing", "اس کا مطلب ہے غلطی سے بچاؤ"),
                   ("Make errors impossible, or catch them", "شکلیں, انٹرلاک اور سینسر"),
                   ("Prevention beats a warning label", "روک تھام وارننگ لیبل سے"),
                   ("Challenge with good & bad samples", "ہر ڈیوائس کو")],
        "example": "Priya's battery-connector fixture only fits one way; the phone can't move on until the "
                   "check is recorded.",
        "example_cue": "پریا نے بیٹری",
        "script": "یہیں Poka Yoke کام آتا ہے. اس کا مطلب ہے غلطی سے بچاؤ. شکلیں, انٹرلاک اور سینسر یا تو "
                  "غلطی کو ناممکن بناتے ہیں, یا فوراً پکڑ لیتے ہیں. روک تھام وارننگ لیبل سے بہتر ہے, کیونکہ "
                  "وارننگ یادداشت پر چلتی ہے. پریا نے بیٹری کنیکٹر کا ایسا فکسچر لگایا جو صرف ایک طرف سے فٹ "
                  "ہوتا ہے. چیک ریکارڈ ہونے تک فون آگے نہیں جا سکتا. ہر شفٹ, ہر ڈیوائس کو اچھے اور خراب "
                  "نمونوں سے آزمائیں. تو جب پھر بھی کچھ غلط ہو, تب کیا?",
    },
    {
        "key": "p08", "num": 8, "title": "Jidoka, Andon & Response",
        "points": [("Jidoka: the process stops itself", "Jidoka کا مطلب"),
                   ("Andon makes the problem visible", "Andon سگنل"),
                   ("Clear stop criteria, a named owner", "آپ کو رکنے کے واضح اصول"),
                   ("Restart only when the cause is controlled", "آپ تبھی دوبارہ چلاتے ہیں")],
        "example": "An audio tester flags repeated channel imbalance: the line stops and suspect units are "
                   "held.",
        "example_cue": "سوچیں, ایک آڈیو ٹیسٹر",
        "script": "Jidoka کا مطلب ہے پروسیس خود خرابی پکڑے اور رک جائے. Andon سگنل مسئلہ سب کو دکھاتا ہے, "
                  "تاکہ صحیح لوگ جلدی آئیں. آپ کو رکنے کے واضح اصول چاہییں, اور ہر Andon کال کا ایک نامزد "
                  "مالک. سوچیں, ایک آڈیو ٹیسٹر بار بار چینل کا عدم توازن دکھاتا ہے. لائن رکتی ہے, اور مشکوک "
                  "یونٹ روک لیے جاتے ہیں. فکسچر چیک ہوتا ہے, اور آپ تبھی دوبارہ چلاتے ہیں جب وجہ قابو میں "
                  "ہو. رکنا ناکامی نہیں. مسئلہ چھپانا ناکامی ہے.",
    },
    {
        "key": "p09", "num": 9, "title": "Standard Work & Audits",
        "points": [("Standard work: best, safest method", "اسٹینڈرڈ ورک سے"),
                   ("Verify the first unit after changeover", "پہلا یونٹ جانچیں"),
                   ("Layered audits confirm controls", "پھر لیئرڈ پروسیس آڈٹ"),
                   ("Audit controls, not paperwork", "کنٹرول کا آڈٹ کریں")],
        "example": "Firmware release needs the approved image, a recipe match and a checksum.",
        "example_cue": "فرم ویئر اسٹیشن پر",
        "script": "اب اچھے نتائج کو مستحکم کیسے رکھیں? اسٹینڈرڈ ورک سے. یعنی موجودہ سب سے اچھا اور محفوظ "
                  "طریقہ, چیک, سیٹنگز اور ٹریس ایبلٹی سمیت. اسے سامنے رکھیں, اور ہر چینج اوور کے بعد پہلا "
                  "یونٹ جانچیں. پھر لیئرڈ پروسیس آڈٹ تصدیق کرتے ہیں کہ آپ کے اہم کنٹرول اب بھی کام کر رہے "
                  "ہیں. کنٹرول کا آڈٹ کریں, کاغذات کا نہیں. فرم ویئر اسٹیشن پر ریلیز کے لیے منظور شدہ امیج, "
                  "ریسپی میچ اور چیک سم چاہیے. مگر خود پروسیس کتنا مستحکم ہے?",
    },
    {
        "key": "p10", "num": 10, "title": "SPC & Process Capability",
        "points": [("SPC: normal variation vs real signals", "یہ عام اتار چڑھاؤ کو"),
                   ("Cp: spread vs specification", "Cp آپ کے پروسیس"),
                   ("Cpk: also checks centering", "Cpk یہ بھی دیکھتا ہے"),
                   ("Only with a stable process & calibrated gauge", "دونوں کا مطلب تبھی ہے")],
        "example": "Screw torque on Priya's line: tight, centered variation gives Cpk ≈ 1.33. That's "
                   "capable.",
        "example_cue": "پریا کی لائن پر اسکرو ٹارک",
        "script": "اسٹیٹسٹیکل پروسیس کنٹرول اس کا جواب دیتا ہے. یہ عام اتار چڑھاؤ کو ان اصل سگنلز سے الگ "
                  "کرتا ہے جن پر قدم اٹھانا ہو. Cp آپ کے پروسیس کے پھیلاؤ کو اسپیسیفکیشن سے ملاتا ہے. Cpk "
                  "یہ بھی دیکھتا ہے کہ پروسیس بیچ میں ہے یا نہیں. دونوں کا مطلب تبھی ہے جب پروسیس مستحکم ہو "
                  "اور گیج کیلیبریٹڈ ہو. پریا کی لائن پر اسکرو ٹارک لیں. تنگ اور بیچ میں اتار چڑھاؤ کے ساتھ "
                  "Cpk تقریباً ایک اعشاریہ تین تین آتا ہے. یہ قابل ہے. مگر خطرے آتے کیسے دیکھیں?",
    },
    {
        "key": "p11", "num": 11, "title": "PFMEA & Control Plans",
        "points": [("PFMEA: how each step can fail, and why", "یہ پوچھتا ہے ہر مرحلہ"),
                   ("Control Plan turns it into real checks", "پھر کنٹرول پلان"),
                   ("Method · frequency · owner · reaction", "ہر چیک کا ایک طریقہ"),
                   ("Update both after real failures", "دونوں اپڈیٹ کریں")],
        "example": "Missing insulation pad can cause a short → presence interlock + stop-and-hold rule.",
        "example_cue": "آڈیو ڈیوائس میں",
        "script": "آپ پروسیس ایف ایم ای اے استعمال کرتے ہیں. یہ پوچھتا ہے ہر مرحلہ کیسے ناکام ہو سکتا ہے, "
                  "کیوں, اور کیا اسے روکتا یا پکڑتا ہے. پھر کنٹرول پلان اسے اصل چیکس میں بدلتا ہے. ہر چیک "
                  "کا ایک طریقہ, وقفہ, مالک اور ردعمل ہوتا ہے. آڈیو ڈیوائس میں, غائب انسولیشن پیڈ شارٹ کر "
                  "سکتا ہے. تو ایف ایم ای اے سے ایک موجودگی انٹرلاک اور واضح روکو اور تھامو اصول نکلتا ہے. "
                  "جب بھی کوئی اصل ناکامی کچھ سکھائے, دونوں اپڈیٹ کریں.",
    },
    {
        "key": "p12", "num": 12, "title": "Root Cause Analysis",
        "points": [("Define the problem precisely", "ٹھیک ٹھیک طے کرنے سے شروع"),
                   ("Contain suspect stock first", "پہلے مشکوک اسٹاک"),
                   ("Facts, five whys, controlled tests", "پھر حقائق"),
                   ("Why did it happen? Why wasn't it stopped?", "آپ کے حل کو")],
        "example": "Priya's team traced their charging failures to loose connector seating.",
        "example_cue": "پریا کی ٹیم نے",
        "script": "اور ناکامیاں سکھائیں گی, اگر آپ ٹھیک سے کھودیں. روٹ کاز اینالیسس مسئلے کو ٹھیک ٹھیک طے "
                  "کرنے سے شروع ہوتا ہے. پہلے مشکوک اسٹاک کو روکیں. پھر حقائق, پانچ کیوں اور کنٹرولڈ ٹیسٹ "
                  "استعمال کریں, کبھی اندازے نہیں. آپ کے حل کو دو سوالوں کا جواب دینا ہے. نقص کیوں ہوا? اور "
                  "ہمارے کنٹرول نے اسے کیوں نہیں روکا? پریا کی ٹیم نے چارجنگ کی ناکامیوں کی وجہ ڈھیلا بیٹھا "
                  "کنیکٹر پائی. دیکھیں انہوں نے آگے کیا کیا.",
    },
    {
        "key": "p13", "num": 13, "title": "Case Study: Mobile Phone",
        "points": [("1,200 of 40,000 failed: 3%", "چالیس ہزار میں سے بارہ سو"),
                   ("Data split by lot, fixture, station, shift", "ٹیم نے ڈیٹا"),
                   ("Keyed fixture + automatic seating check", "تو انہوں نے"),
                   ("FMEA and SOP updated", "انہوں نے ایف ایم ای اے")],
        "example": "Failures fell to 0.5% — an 83% reduction.",
        "example_cue": "ناکامیاں آدھے فیصد",
        "script": "یہ ہے پریا کا کیس. چالیس ہزار میں سے بارہ سو فون پہلے چارجنگ ٹیسٹ میں فیل ہوئے. یہ تین "
                  "فیصد ناکامی کی شرح ہے. ٹیم نے ڈیٹا کو کنیکٹر لاٹ, فکسچر, اسٹیشن اور شفٹ کے حساب سے "
                  "بانٹا. پیٹرن نے فکسچر کی طرف اشارہ کیا. تو انہوں نے خودکار بیٹھنے کی جانچ والا کیڈ فکسچر "
                  "آزمایا. ناکامیاں آدھے فیصد پر آ گئیں. یہ تراسی فیصد کمی ہے. اور اسے پکا کس چیز نے کیا? "
                  "انہوں نے ایف ایم ای اے اور SOP اپڈیٹ کیے.",
    },
    {
        "key": "p14", "num": 14, "title": "Set-Top Box & Audio",
        "points": [("Same thinking, tailored controls", "آپ بس کنٹرول ڈھال لیتے ہیں"),
                   ("Set-top box: firmware matched to SKU", "تو فرم ویئر کو"),
                   ("Audio: keyed connectors, golden units", "کیڈ کنیکٹر اور گولڈن یونٹ"),
                   ("Packing: serial matched to carton", "پیکنگ پر")],
        "example": "Set-top box: firmware, power, labels. Audio: polarity, sealing, channel balance.",
        "example_cue": "سیٹ ٹاپ باکس کے نقائص",
        "script": "یہی سوچ ہر پروڈکٹ فیملی پر کام کرتی ہے. آپ بس کنٹرول ڈھال لیتے ہیں. سیٹ ٹاپ باکس کے "
                  "نقائص میں اکثر فرم ویئر, پاور اور لیبل ہوتے ہیں. تو فرم ویئر کو SKU سے ملائیں, اور غلط "
                  "فلیشنگ روکیں. آڈیو ڈیوائسز اسپیکر پولیریٹی, سیلنگ اور چینل بیلنس پر فیل ہوتی ہیں. کیڈ "
                  "کنیکٹر اور گولڈن یونٹ چیک انہیں سنبھالتے ہیں. پیکنگ پر سسٹم ہر سیریل کو اس کے کارٹن سے "
                  "ملاتا ہے. آپ اپنی لائن پر پہلے کیا بچائیں گے?",
    },
    {
        "key": "p15", "num": 15, "title": "KPIs & 90-Day Roadmap",
        "points": [("Lagging: FPY, PPM, cost of poor quality", "پیچھے رہنے والے نتائج"),
                   ("Leading: challenge tests, audit scores", "آگے کے کنٹرول بھی"),
                   ("Days 1–30: baseline and contain", "پہلے تیس دنوں میں"),
                   ("Days 31–60: root causes, pilot Poka Yoke", "اگلے تیس میں"),
                   ("Days 61–90: verify gains, deploy everywhere", "آخری تیس میں")],
        "example": "Last 30 days: verify the gains and deploy them on every line.",
        "example_cue": "آخری تیس میں",
        "script": "آخر میں, اسے روز کے انتظام کا حصہ بنائیں. پیچھے رہنے والے نتائج دیکھیں, جیسے FPY, PPM "
                  "اور خراب کوالٹی کی لاگت. آگے کے کنٹرول بھی دیکھیں, جیسے انٹرلاک چیلنج ٹیسٹ اور آڈٹ "
                  "اسکور. یہ رہا ایک سادہ نوے دن کا پلان. پہلے تیس دنوں میں بیس لائن بنائیں اور روکیں. اگلے "
                  "تیس میں جڑ کی وجوہات ڈھونڈیں اور Poka Yoke آزمائیں. آخری تیس میں فائدے تصدیق کریں اور "
                  "انہیں ہر لائن پر لاگو کریں.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Every defect preventable", "icon": "shield", "with": 0},
        {"label": "Right the first time", "icon": "check", "tone": "good", "with": 1},
        {"label": "Design the process", "icon": "gear", "with": 2},
        {"label": "A discipline", "icon": "clipboard", "with": 3}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Connector seated?", "icon": "sensor", "with": "example"},
            {"label": "Then electrical test", "icon": "test", "tone": "good", "with": "example"}]}},
    "p02": {"type": "timeline", "items": [
        {"label": "Quality = meeting requirements", "sub": "Crosby, 1960s", "icon": "clipboard", "with": 0},
        {"label": "Built-in quality, mistake-proofing", "sub": "Modern Lean", "icon": "key", "with": 1},
        {"label": "Fix the system, not the person", "sub": "Today", "icon": "gear", "with": 2}]},
    "p03": {"type": "icons", "items": [
        {"label": "Internal", "sub": "Scrap, rework, retest", "icon": "trash", "tone": "bad", "with": 0},
        {"label": "External", "sub": "Warranty, returns", "icon": "box", "tone": "bad", "with": 1},
        {"label": "Hidden", "sub": "Delays, handling, capacity", "icon": "clock", "tone": "bad", "with": 2}],
        "then": {"type": "stat", "value": 32000, "prefix": "₹", "icon": "wrench", "label": "of direct rework",
                 "unit": "400 phones reworked in one month", "with": "example"}},
    "p04": {"type": "icons", "items": [
        {"label": "First Time Right", "sub": "No correction at all", "icon": "check", "with": 0},
        {"label": "First Pass Yield", "sub": "Pass a step first time", "icon": "test", "with": 1},
        {"label": "Rolled Throughput Yield", "sub": "Multiply every step", "icon": "sequence", "with": 2}],
        "then": {"type": "bars", "label": "", "note": "98% × 98% × 98% ≈ 94%", "suffix": "%", "with": "example", "items": [
            {"label": "Stage 1", "value": 98, "with": "example"},
            {"label": "Stage 2", "value": 98, "with": "example"},
            {"label": "Stage 3", "value": 98, "with": "example"},
            {"label": "Together", "value": 94, "tone": "bad", "with": "example"}]}},
    "p05": {"type": "versus", "items": [
        {"label": "PPM", "sub": "Defective units per million", "icon": "count", "with": 0},
        {"label": "DPMO", "sub": "Defects per million opportunities", "icon": "search", "with": 1}],
        "then": {"type": "stat", "value": 500, "suffix": " PPM", "icon": "count", "label": "25 bad phones in 50,000",
                 "unit": "Always report sample size and scope", "with": "example"}},
    "p06": {"type": "flow", "items": [
        {"label": "Own your output", "icon": "hand", "with": 0},
        {"label": "Next station = customer", "icon": "person", "with": 1},
        {"label": "Inputs, setup, SOP", "icon": "clipboard", "with": 2},
        {"label": "Stop, segregate, escalate", "icon": "warning", "tone": "bad", "with": 3}]},
    "p07": {"type": "ladder", "top": "STRONGEST", "bottom": "WEAKEST", "items": [
        {"label": "Make it impossible", "icon": "key", "with": 1},
        {"label": "Catch it instantly", "icon": "sensor", "with": 1},
        {"label": "Warning label", "icon": "warning", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Fixture fits one way", "icon": "shape", "with": "example"},
            {"label": "Check recorded", "icon": "clipboard", "with": "example"},
            {"label": "Only then the phone moves on", "icon": "check", "tone": "good", "with": "example"}]}},
    "p08": {"type": "flow", "items": [
        {"label": "Abnormality detected", "sub": "Jidoka", "icon": "sensor", "with": 0},
        {"label": "Andon: make it visible", "icon": "warning", "with": 1},
        {"label": "Stop, hold suspects", "icon": "lock", "tone": "bad", "with": "example"},
        {"label": "Restart when controlled", "icon": "check", "tone": "good", "with": 3}]},
    "p09": {"type": "doc", "items": [
        {"label": "Standard work · Firmware station", "icon": "label", "with": 0},
        {"label": "First unit verified after changeover", "icon": "check", "with": 1},
        {"label": "Approved image + recipe match", "icon": "chip", "with": "example"},
        {"label": "Checksum before release", "icon": "lock", "with": "example"},
        {"label": "Layered audit: controls, not paperwork", "icon": "search", "with": 3}]},
    "p10": {"type": "icons", "items": [
        {"label": "Noise vs real signal", "icon": "wave", "with": 0},
        {"label": "Cp: spread vs spec", "icon": "scale", "with": 1},
        {"label": "Cpk: centered too", "icon": "pin", "with": 2},
        {"label": "Stable process, calibrated gauge", "icon": "gear", "with": 3}],
        "then": {"type": "stat", "value": 1.33, "decimals": 2, "icon": "screw", "label": "Cpk on screw torque",
                 "unit": "Tight, centered variation: capable", "with": "example"}},
    "p11": {"type": "flow", "items": [
        {"label": "PFMEA: how it can fail", "icon": "search", "with": 0},
        {"label": "Control Plan: real checks", "icon": "clipboard", "with": 1},
        {"label": "Method · frequency · owner · reaction", "icon": "person", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Missing insulation pad", "sub": "Can cause a short", "icon": "warning", "tone": "bad", "with": "example"},
            {"label": "Presence interlock", "icon": "sensor", "with": "example"},
            {"label": "Stop-and-hold rule", "icon": "lock", "tone": "good", "with": "example"}]}},
    "p12": {"type": "flow", "items": [
        {"label": "Define precisely", "icon": "clipboard", "with": 0},
        {"label": "Contain suspect stock", "icon": "lock", "with": 1},
        {"label": "Facts, five whys, tests", "icon": "test", "with": 2},
        {"label": "Why made? Why not stopped?", "icon": "search", "tone": "good", "with": 3}]},
    "p13": {"type": "stat", "value": 3, "suffix": "%", "icon": "power", "label": "failed the first charging test",
            "unit": "1,200 of 40,000 phones", "with": 0,
            "then": {"type": "compare", "before": {"label": "Before", "value": 3}, "after": {"label": "After", "value": 0.5},
                     "decimals": 1, "suffix": "%", "unit": "phones failing the first charging test",
                     "note": "An 83% reduction", "with": "example"}},
    "p14": {"type": "icons", "items": [
        {"label": "Set-top box", "sub": "Firmware matched to SKU", "icon": "chip", "with": 1},
        {"label": "Audio", "sub": "Keyed connectors, golden units", "icon": "wave", "with": 2},
        {"label": "Packing", "sub": "Serial matched to carton", "icon": "barcode", "with": 3}]},
    "p15": {"type": "timeline", "items": [
        {"label": "Baseline and contain", "sub": "Days 1–30", "icon": "lock", "with": 2},
        {"label": "Root causes, pilot Poka Yoke", "sub": "31–60", "icon": "search", "with": 3},
        {"label": "Verify gains, deploy everywhere", "sub": "61–90", "icon": "chartUp", "with": 4}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "970 of 1,000 units pass the first test with no rework. What is the First Pass Yield?",
        "options": ["3%", "97%", "9.7 per unit"],
        "correct": 1,
        "explanation": "FPY = first-pass accepted ÷ total = 970 ÷ 1,000 = 97%. It counts only the units that "
                       "passed the first time, with no rework.",
        "q_script": "فوری جانچ. ایک ہزار میں سے نو سو ستر یونٹ بغیر ری ورک پہلے ٹیسٹ میں پاس ہوتے ہیں. فرسٹ "
                    "پاس ییلڈ کیا ہے? چند سیکنڈ سوچیں.",
        "a_script": "یہ ستانوے فیصد ہے. فرسٹ پاس ییلڈ صرف وہ یونٹ گنتا ہے جو پہلی بار میں پاس ہوئے, کُل سے "
                    "تقسیم کر کے.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "An audio line finds reversed speaker polarity on 30 units this shift. What should the "
                    "team do FIRST?",
        "options": ["Retrain the operator and carry on", "Stop, contain suspect units, then find the root cause",
                    "Add a warning label to the speaker", "Increase final inspection"],
        "correct": 1,
        "explanation": "Contain first: stop and hold suspect units back to the last good point. Then find the "
                       "root cause and prevent it, e.g. with a keyed polarity connector. Blame, labels and extra "
                       "inspection don't stop it recurring.",
        "q_script": "ایک اور, اور یہ ایک منظرنامہ ہے. ایک آڈیو لائن کو اس شفٹ میں تیس یونٹس پر الٹی اسپیکر "
                    "پولیریٹی ملتی ہے. ٹیم پہلے کیا کرے? سوچیں.",
        "a_script": "پہلے رکیں اور مشکوک یونٹ الگ کریں. پھر جڑ کی وجہ ڈھونڈیں, اور اسے روکیں, مثلاً کیڈ "
                    "پولیریٹی کنیکٹر سے. الزام, لیبل اور اضافی انسپیکشن اسے واپس آنے سے نہیں روکیں گے.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
