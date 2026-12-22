"""root_cause in Urdu, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Urdu neural female voice (ur-PK-UzmaNeural).

  bash tools/build_hindi.sh root_cause_ur --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "rc_ur"
NAME = "root_cause_ur"
LANG = "ur"
VOICE = "ur-PK-UzmaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Urdu script for the voice. Longest first.
SPOKEN = {
    "Root Cause Analysis": "روٹ کاز اینالیسس",
    "Skill Training Matrix": "اسکل ٹریننگ میٹرکس",
    "Poka Yoke": "پوکا یوکے",
    "Ishikawa": "اشیکاوا",
    "Pareto": "پیریٹو",
    "5W2H": "فائیو ڈبلیو ٹو ایچ",
    "QRQC": "کیو آر کیو سی",
    "FMEA": "ایف ایم ای اے",
    "RCA": "آر سی اے",
    "DOE": "ڈی او ای",
    "MES": "ایم ای ایس",
    "SOP": "ایس او پی",
    "SKU": "ایس کے یو",
    "AOI": "اے او آئی",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "ایک ہی صبح میں چھتیس کیمرے فوکس ٹیسٹ میں فیل ہو گئے. ایک گھنٹے میں تین لوگوں کے تین "
    "مختلف جواب تھے. فکسچر. لینس. ٹیسٹر. صحیح کون تھا? اس سبق میں آپ Root Cause Analysis "
    "سیکھیں گے. آپ دیکھیں گے کہ علامت سے ایسی وجہ تک کیسے پہنچیں جو ثابت ہو سکے, اور اسے "
    "ہمیشہ کے لیے روکیں. ہم کیمرا پلانٹ کی کوالٹی انجینئر لکشمی کو دیکھیں گے, جب وہ وجہ "
    "ڈھونڈتی ہیں."
)
OUTRO_SCRIPT = (
    "تو تین باتیں یاد رکھیں. مسئلے کی واضح تعریف کریں, اور پہلے گاہک کو بچائیں. ہر وجہ کو "
    "مفروضہ سمجھیں, جب تک ٹیسٹ اسے ثابت نہ کرے. اور دونوں ٹھیک کریں, یہ کیوں ہوا, اور کیوں "
    "نکل گیا. اس ہفتے کا کام یہ ہے. ایک بند مسئلہ لیں, اور دیکھیں کہ کیا اس کی بنیادی وجہ "
    "کبھی واقعی ٹیسٹ ہوئی تھی. سبق مکمل کرنے پر شاباش. اگلے سبق میں آپ Skill Training Matrix "
    "سیکھیں گے."
)

# One story thread: Lakshmi's network-camera plant. Line 3: 36 of 1,200 units fail
# focus after the 10:00 changeover (3.0% vs 0.5% baseline); Line 2 has no failures.
# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What RCA Is",
        "points": [("Symptom: what you observe", "علامت وہ ہے"),
                   ("Mechanism: how it happened", "میکانزم یہ ہے"),
                   ("Root cause: controllable, with evidence", "بنیادی وجہ ایک")],
        "example": "Blurry image = the symptom. A wrong spacer might be the cause — not confirmed until it's "
                   "tested.",
        "example_cue": "لکشمی کی لائن پر",
        "script": "بنیادی بات یہ ہے. Root Cause Analysis ثبوت پر مبنی تفتیش ہے کہ کچھ غلط کیوں ہوا. یہ تین "
                  "چیزیں الگ کرتا ہے. علامت وہ ہے جو آپ دیکھتے ہیں. میکانزم یہ ہے کہ یہ کیسے ہوا. بنیادی "
                  "وجہ ایک ایسی حالت ہے جسے آپ قابو کر سکیں, ثبوت کے ساتھ. لکشمی کی لائن پر دھندلی تصویر "
                  "علامت ہے. غلط اسپیسر وجہ ہو سکتا ہے. مگر ٹیسٹ کے بغیر کچھ بھی ثابت نہیں. یہ کہاں فٹ ہوتا "
                  "ہے?",
    },
    {
        "key": "p02", "num": 2, "title": "RCA in the Quality System",
        "points": [("Detect a deviation", "پہلے آپ کسی انحراف"),
                   ("Contain to protect the customer", "پھر اسے روکتے ہیں"),
                   ("Investigate with real data", "اس کے بعد اصل ڈیٹا"),
                   ("Correct, then verify over time", "آپ تصدیق شدہ وجوہات")],
        "example": "A successful sort protects the customer — it doesn't prove the cause is gone.",
        "example_cue": "کامیاب چھانٹی گاہک",
        "script": "RCA ایک بند لوپ کی ایک کڑی ہے. پہلے آپ کسی انحراف کو پکڑتے ہیں. پھر اسے روکتے ہیں, تاکہ "
                  "گاہک محفوظ رہے. اس کے بعد اصل ڈیٹا سے تفتیش کرتے ہیں. آپ تصدیق شدہ وجوہات درست کرتے ہیں, "
                  "اور وقت کے ساتھ نتیجہ جانچتے ہیں. یہ QRQC, FMEA, کنٹرول پلان اور Poka Yoke کے ساتھ چلتا "
                  "ہے. اور ایک اہم بات. کامیاب چھانٹی گاہک کو بچاتی ہے. مگر کیا یہ ثابت کرتی ہے کہ وجہ ختم "
                  "ہو گئی? بالکل نہیں.",
    },
    {
        "key": "p03", "num": 3, "title": "Define: 5W2H & Is / Is Not",
        "points": [("Sharp, measurable problem", "ایک واضح, ناپنے کے قابل مسئلے"),
                   ("5W2H captures the facts", "5W2H استعمال کریں"),
                   ("Is / Is Not: where it occurs, and doesn't", "جسے ہے, نہیں ہے کہتے ہیں")],
        "example": "Line 3: 36 of 1,200 cameras failed focus after the 10:00 changeover. Line 2, another "
                   "fixture: none.",
        "example_cue": "لکشمی کا بیان واضح تھا",
        "script": "ہر اچھا RCA ایک واضح, ناپنے کے قابل مسئلے سے شروع ہوتا ہے. حقائق لکھنے کے لیے 5W2H "
                  "استعمال کریں. پھر ایک طاقتور موازنہ جوڑیں, جسے ہے, نہیں ہے کہتے ہیں. مسئلہ کہاں ہوتا ہے, "
                  "اور کہاں نہیں? لکشمی کا بیان واضح تھا. لائن تین پر بارہ سو میں سے چھتیس کیمرے فوکس میں "
                  "فیل ہوئے. یہ دس بجے کے چینج اوور کے بعد شروع ہوا. لائن دو پر, جہاں فکسچر مختلف تھا, کوئی "
                  "نہیں. یہ موازنہ آپ کو کیا بتاتا ہے?",
    },
    {
        "key": "p04", "num": 4, "title": "Evidence & Traceability",
        "points": [("Gather evidence before changing settings", "پہلے ثبوت جمع کریں"),
                   ("Keep failed and known-good samples", "فیل پرزے اور ٹھیک نمونے"),
                   ("Pull MES records, test logs, alarms", "MES ریکارڈ"),
                   ("Record every recent change", "ہر حالیہ تبدیلی لکھیں"),
                   ("Check gauge calibration", "اور چھوٹے فرق پر")],
        "example": "Lakshmi bagged ten failed and ten good cameras before anyone touched the fixture.",
        "example_cue": "لکشمی نے دس فیل",
        "script": "یہ چینج اوور کی طرف اشارہ کرتا ہے. مگر پہلے ثبوت جمع کریں, اس سے پہلے کہ کوئی سیٹنگ "
                  "بدلے. فیل پرزے اور ٹھیک نمونے رکھیں. MES ریکارڈ, ٹیسٹ لاگ اور مشین الارم نکالیں. ہر "
                  "حالیہ تبدیلی لکھیں, ٹولنگ, فرم ویئر, ریسیپی اور میٹیریل لاٹ میں. اور چھوٹے فرق پر بھروسا "
                  "کرنے سے پہلے تصدیق کریں کہ گیج کیلیبریٹ ہیں. لکشمی نے دس فیل اور دس ٹھیک کیمرے تھیلے میں "
                  "رکھے. کیا کوئی اور انجینئر آپ کے ثبوت سے یہی نتیجہ دہرا سکتا ہے?",
    },
    {
        "key": "p05", "num": 5, "title": "Pareto: Pick Your Battle",
        "points": [("Rank by count, cost or risk", "نقص کی اقسام کو"),
                   ("Sort and add the running %", "انہیں ترتیب دیں"),
                   ("Split the top one by shift, station, supplier", "پھر سب سے اوپر والی"),
                   ("Severe risks jump the queue", "حفاظت یا گاہک کا سنگین خطرہ")],
        "example": "Wrong PCB 40 · missing screw 25 · focus 20 · label 10 · other 5 → top three = 85%.",
        "example_cue": "لکشمی کی لائن پر تین",
        "script": "جب بہت سے مسائل ہوں تو Pareto چننے میں مدد دیتا ہے. نقص کی اقسام کو تعداد, لاگت یا خطرے "
                  "سے درجہ دیں. انہیں ترتیب دیں, اور جمع ہوتا فیصد جوڑیں. اکثر چند وجوہات ہی زیادہ تر نقصان "
                  "کرتی ہیں. لکشمی کی لائن پر تین اقسام کا حصہ پچاسی فیصد تھا. پھر سب سے اوپر والی کو شفٹ, "
                  "اسٹیشن یا سپلائر کے حساب سے بانٹیں. مگر ایک تنبیہ. حفاظت یا گاہک کا سنگین خطرہ, درجہ جو "
                  "بھی ہو, سب سے آگے آتا ہے. تو گہرائی میں کیسے جائیں?",
    },
    {
        "key": "p06", "num": 6, "title": "5 Why: Test the Chain",
        "points": [("Five isn't a rule", "پانچ کوئی اصول نہیں"),
                   ("Evidence for every link", "ہر کڑی کو ثبوت چاہیے"),
                   ("Branch when there's more than one cause", "ایک سے زیادہ وجہ"),
                   ("Never stop at 'operator error'", "آپریٹر کی غلطی")],
        "example": "Missing screw → cycle finished without confirming it → torque signal not linked to MES.",
        "example_cue": "ایک غائب پیچ لیں",
        "script": "پانچ کیوں استعمال کریں, مگر اسے دعووں کی زنجیر سمجھیں جنہیں جانچنا ہے. پانچ کوئی اصول "
                  "نہیں. ہر کڑی کو ثبوت چاہیے. ایک سے زیادہ وجہ ہو تو شاخ بنائیں. اور آپریٹر کی غلطی یا "
                  "تربیت کی کمی پر کبھی نہ رکیں. پوچھیں کہ کام کے ڈیزائن میں کس چیز نے اسے ہونے دیا. ایک "
                  "غائب پیچ لیں. اسٹیشن نے پیچ کی تصدیق کے بغیر سائیکل پورا ہونے دیا. کیوں? ٹارک سگنل MES "
                  "سے جڑا نہیں تھا. معقول کہانی ثبوت نہیں ہوتی. کیا آپ نے لاگ دیکھے?",
    },
    {
        "key": "p07", "num": 7, "title": "Fishbone & the 6M",
        "points": [("Fishbone = Ishikawa diagram", "فش بون, یعنی Ishikawa"),
                   ("People · machine · method", "لوگ, مشین, طریقہ"),
                   ("Material · measurement · environment", "میٹیریل, پیمائش اور ماحول"),
                   ("It doesn't prove which cause is true", "فش بون یہ ثابت نہیں کرتا")],
        "example": "Lakshmi's fishbone: fixture wear, wrong recipe, lens tolerance, tester repeatability, "
                   "handling, heat.",
        "example_cue": "لکشمی کی ٹیم نے اسے بھرا",
        "script": "فش بون, یعنی Ishikawa ڈایاگرام, آپ کے خیالات کو ترتیب دیتا ہے. اس کی چھ شاخیں ہیں. لوگ, "
                  "مشین, طریقہ, میٹیریل, پیمائش اور ماحول. لکشمی کی ٹیم نے اسے بھرا. فکسچر کی گھسائی, غلط "
                  "ریسیپی, لینس ٹالرنس, ٹیسٹر کی دہرائی, ہینڈلنگ, اور گرمی. مشکوک وجوہات کی بہترین فہرست. "
                  "مگر اہم بات یہ ہے. فش بون یہ ثابت نہیں کرتا کہ کون سی وجہ سچ ہے. ہر شاخ کے لیے وہ ٹیسٹ "
                  "لکھیں جو اسے ثابت یا رد کرے. کیا بدلا?",
    },
    {
        "key": "p08", "num": 8, "title": "Change Analysis & Fault Trees",
        "points": [("Change analysis: failing vs last stable", "یہ چینج انالیسس ہے"),
                   ("Fault tree: work back with AND / OR", "فالٹ ٹری استعمال کریں"),
                   ("Together ≠ cause", "دو چیزیں ایک ساتھ")],
        "example": "No picture escapes only if the firmware is wrong AND the interlock is missing.",
        "example_cue": "ویڈیو ریکارڈر بغیر تصویر",
        "script": "یہ چینج انالیسس ہے. آپ فیل حالت کا آخری مستحکم حالت سے موازنہ کرتے ہیں, اور بیچ کی ہر "
                  "تبدیلی لکھتے ہیں. پیچیدہ مسائل کے لیے فالٹ ٹری استعمال کریں. یہ ناکامی سے پیچھے کی طرف "
                  "چلتا ہے, اور, یا کی منطق سے. ویڈیو ریکارڈر بغیر تصویر کے تبھی باہر نکلتا ہے جب فرم ویئر "
                  "غلط ہو, اور انٹرلاک غائب ہو. مگر محتاط رہیں. دو چیزیں ایک ساتھ ہوئیں, تو اس کا مطلب یہ "
                  "نہیں کہ ایک نے دوسری کو پیدا کیا. تو اسے ثابت کیسے کریں?",
    },
    {
        "key": "p09", "num": 9, "title": "Test Your Hypothesis",
        "points": [("Write a prediction", "ایک پیشگوئی لکھیں"),
                   ("One factor at a time, or a DOE", "ایک وقت میں ایک فیکٹر"),
                   ("Enough samples, repeated", "کافی نمونے لیں"),
                   ("Check the gauge first", "انہوں نے پہلے گیج جانچا")],
        "example": "Approved vs suspect spacers, with the same camera, recipe and room.",
        "example_cue": "لکشمی نے منظور شدہ",
        "script": "ایک پیشگوئی لکھیں. اگر اسپیسر غلط ہے تو فوکس فیل بڑھنے چاہئیں. پھر اسے ٹیسٹ کریں. ایک "
                  "وقت میں ایک فیکٹر بدلیں, یا جب فیکٹر ایک دوسرے پر اثر ڈالیں تو منصوبہ بند تجربہ کریں, "
                  "جسے DOE کہتے ہیں. کافی نمونے لیں, اور ٹرائل دہرائیں. لکشمی نے منظور شدہ اور مشکوک اسپیسر "
                  "کا موازنہ کیا, اسی کیمرے, ریسیپی اور کمرے کے ساتھ. اور انہوں نے پہلے گیج جانچا. اگر "
                  "پیمائش بہت بدلتی ہو, تو اصل فرق بھی چھپ سکتا ہے. حل کے لیے تیار?",
    },
    {
        "key": "p10", "num": 10, "title": "Contain vs Correct vs Prevent",
        "points": [("Contain: protect the customer now", "کنٹینمنٹ ابھی گاہک کو بچاتی ہے"),
                   ("Correct: remove the verified cause", "اصلاحی کارروائی"),
                   ("Prevent: spread to similar lines", "اور احتیاطی کارروائی"),
                   ("Fix the escape cause too", "نکلنے کی وجہ بھی ٹھیک کریں")],
        "example": "Wrong board: scan the held stock → add an MES match → copy it to other variants.",
        "example_cue": "غلط بورڈ کے لیے",
        "script": "تین کارروائیاں الگ رکھیں. کنٹینمنٹ ابھی گاہک کو بچاتی ہے. اصلاحی کارروائی تصدیق شدہ وجہ "
                  "ختم کرتی ہے. اور احتیاطی کارروائی سبق کو ملتی جلتی لائنوں تک پھیلاتی ہے. نکلنے کی وجہ "
                  "بھی ٹھیک کریں, انٹرلاک یا موجودگی چیک سے. غلط بورڈ کے لیے آپ روکا ہوا اسٹاک اسکین کرتے "
                  "ہیں. پھر MES میچ جوڑتے ہیں, اور اسے دوسرے ویریئنٹس پر لگاتے ہیں. ایک اصول. روکا ہوا "
                  "اسٹاک صرف اس لیے کبھی نہ چھوڑیں کہ حل کا آرڈر ہو گیا. اسے پائیدار کیسے بنائیں?",
    },
    {
        "key": "p11", "num": 11, "title": "Link to FMEA & Poka Yoke",
        "points": [("Link each cause to a failure mode", "ہر تصدیق شدہ وجہ کو"),
                   ("Update the control plan", "کنٹرول پلان اپڈیٹ کریں"),
                   ("Validate Poka Yoke: good, bad, borderline", "ہر Poka"),
                   ("Update SOP, training, audits", "پھر SOP, تربیت")],
        "example": "Ask: does the new control prevent the error, detect it, or only make it visible?",
        "example_cue": "کیا نیا کنٹرول غلطی روکتا ہے",
        "script": "جو سیکھا, اسے واپس نظام میں ڈالیں. ہر تصدیق شدہ وجہ کو اپنے FMEA کے کسی فیلیئر موڈ سے "
                  "جوڑیں, اور خطرہ دوبارہ جانچیں. کنٹرول پلان اپڈیٹ کریں, طریقے, ردعمل اور ذمہ دار کے ساتھ. "
                  "ہر Poka Yoke کو ٹھیک, خراب اور سرحدی پرزوں سے پرکھیں. پھر SOP, تربیت اور آڈٹ کے سوال "
                  "اپڈیٹ کریں. خود سے ایک سوال پوچھیں. کیا نیا کنٹرول غلطی روکتا ہے, اسے پکڑتا ہے, یا صرف "
                  "دکھاتا ہے?",
    },
    {
        "key": "p12", "num": 12, "title": "RCA Metrics",
        "points": [("Don't count closed forms as success", "کامیابی کا دعویٰ نہ کریں"),
                   ("Defect rate ≠ first pass yield", "نقص کی شرح"),
                   ("Track repeats after closure", "ٹریک کریں کہ بند ہونے"),
                   ("Cost and payback", "اس کی لاگت کیا ہے")],
        "example": "60 → 12 defects per 20,000: an 80% cut. ₹90,000 control saving ₹15,000/month = 6-month "
                   "payback.",
        "example_cue": "جو کنٹرول نقص اسّی فیصد",
        "script": "اپنی تفتیش کا معیار بھی ناپیں, اور اس کا کاروباری اثر بھی. صرف فارم بند ہونے پر کامیابی "
                  "کا دعویٰ نہ کریں. نقص کی شرح اور فرسٹ پاس ییلڈ ٹریک کریں, مگر انہیں کبھی گڈمڈ نہ کریں. "
                  "ٹریک کریں کہ بند ہونے کے بعد مسائل کتنی بار لوٹتے ہیں. جو کنٹرول نقص اسّی فیصد کم کرے, "
                  "وہ اچھا لگتا ہے. اس کی لاگت کیا ہے, اور یہ کتنی جلدی پیسے واپس دیتا ہے? لکشمی کا خرچ چھ "
                  "مہینے میں پورا ہوا. اب, ان کا پورا کیس.",
    },
    {
        "key": "p13", "num": 13, "title": "Case Study: Focus Failure",
        "points": [("Held every camera since the last good first-off", "لکشمی نے آخری تصدیق شدہ"),
                   ("Four suspects: spacer, recipe, seating, tester", "ان کی ٹیم نے چار"),
                   ("Measured, compared logs, cross-over test", "انہوں نے اسپیسر ناپے"),
                   ("Keyed spacer + fixture scan linked to recipe", "حل تھا غلط نہ لگنے والا اسپیسر")],
        "example": "Swapping spacers moved the failures. Swapping testers didn't. That was the proof.",
        "example_cue": "اسپیسر بدلنے سے",
        "script": "لکشمی نے آخری تصدیق شدہ فرسٹ آف یونٹ کے بعد کا ہر کیمرا روک لیا. ان کی ٹیم نے چار مشکوک "
                  "وجوہات لکھیں. اسپیسر کی موٹائی, ریسیپی کا فرق, لینس کی بیٹھک, اور ٹیسٹر کا ڈرفٹ. انہوں "
                  "نے اسپیسر ناپے, لاگ ملائے, اور کراس اوور ٹیسٹ کیا. اسپیسر بدلنے سے فیل بھی ساتھ گئے. "
                  "ٹیسٹر بدلنے سے نہیں. اب ان کے پاس ثبوت تھا. حل تھا غلط نہ لگنے والا اسپیسر, اور ریسیپی "
                  "سے جڑا فکسچر اسکین. آپ کو کون سا ثبوت چاہیے ہوتا?",
    },
    {
        "key": "p14", "num": 14, "title": "Two More Cases: SMT & Label",
        "points": [("Board line: wrong component placed", "بورڈ لائن پر"),
                   ("Fix: feeder interlock against the BOM", "حل تھا بل کے مطابق فیڈر"),
                   ("Packing: carton label ≠ device", "پیکنگ پر"),
                   ("Fix: box can't close until all match", "اس حل نے ڈبا")],
        "example": "Both fixes were challenge-tested before closure.",
        "example_cue": "دونوں حل",
        "script": "دو چھوٹے کیس یہی پیٹرن دکھاتے ہیں. بورڈ لائن پر ایک غلط پرزہ لگ گیا. ٹیم نے بل آف "
                  "میٹیریلز, فیڈر سیٹ اپ, ریل بارکوڈ اور AOI تصاویر کا موازنہ کیا. حل تھا بل کے مطابق فیڈر "
                  "انٹرلاک. پیکنگ پر ایک کارٹن لیبل ڈیوائس سے میل نہیں کھاتا تھا. اس حل نے ڈبا تب تک بند نہ "
                  "ہونے دیا جب تک سیریل, SKU اور لیبل سب نہ ملیں. دونوں حل چیلنج ٹیسٹ ہوئے. کیا آپ ثابت کر "
                  "سکتے ہیں کہ ہر مشکوک یونٹ مل گیا?",
    },
    {
        "key": "p15", "num": 15, "title": "90-Day Deployment",
        "points": [("Days 1–30: triggers, roles, forms, pilots", "پہلے تیس دنوں میں"),
                   ("Days 31–60: train, investigate", "اگلے تیس میں"),
                   ("Days 61–90: audit, update FMEA, expand", "آخری تیس میں"),
                   ("Closure: reconciled, verified, tested", "کوئی بھی مسئلہ بند کرنے سے پہلے")],
        "example": "Make RCA a routine, not a one-time workshop.",
        "example_cue": "RCA کو ایک بار",
        "script": "RCA کو ایک بار کی ورکشاپ نہیں, معمول بنائیں. پہلے تیس دنوں میں ٹرگر, رول, فارم اور پائلٹ "
                  "ایریا طے کریں. اگلے تیس میں ٹیموں کو تربیت دیں, اور اصل تفتیش چلائیں. آخری تیس میں نتائج "
                  "کا آڈٹ کریں, FMEA اور کنٹرول پلان اپڈیٹ کریں, اور پھیلائیں. کوئی بھی مسئلہ بند کرنے سے "
                  "پہلے جانچیں. کیا کنٹینمنٹ کا حساب پورا ہے? کیا وجوہات تصدیق شدہ ہیں, اور کارروائیاں ٹیسٹ "
                  "شدہ? وجہ ثابت کریں, پھر اسے روکیں.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "flow", "items": [
        {"label": "Symptom", "sub": "A blurry image", "icon": "camera", "tone": "bad"},
        {"label": "Mechanism", "sub": "How it happened", "icon": "gear"},
        {"label": "Root cause", "sub": "A wrong spacer? Test it first", "icon": "search"}]},
    "p02": {"type": "flow", "items": [
        {"label": "Detect", "icon": "sensor"}, {"label": "Contain", "icon": "lock"},
        {"label": "Investigate with data", "icon": "search"},
        {"label": "Correct, verify over time", "icon": "check", "tone": "good"}]},
    "p03": {"type": "compare", "before": {"label": "Line 3", "value": 36}, "after": {"label": "Line 2", "value": 0},
            "unit": "focus failures after the changeover (Line 2 has another fixture)",
            "note": "Is / Is Not points at the fixture", "with": "example"},
    "p04": {"type": "icons", "items": [
        {"label": "Evidence first", "icon": "search"}, {"label": "Failed + good samples", "icon": "box"},
        {"label": "Logs and alarms", "icon": "clipboard"}, {"label": "Recent changes", "icon": "sequence"},
        {"label": "Calibration", "icon": "scale"}]},
    "p05": {"type": "bars", "label": "", "note": "Top three = 85% of defects", "items": [
        {"label": "Wrong PCB", "value": 40, "tone": "bad", "with": "example"},
        {"label": "Missing screw", "value": 25, "tone": "bad", "with": "example"},
        {"label": "Focus", "value": 20, "tone": "bad", "with": "example"},
        {"label": "Label", "value": 10, "with": "example"},
        {"label": "Other", "value": 5, "with": "example"}]},
    "p06": {"type": "icons", "items": [
        {"label": "Five isn't a rule", "icon": "count"}, {"label": "Evidence per link", "icon": "search"},
        {"label": "Branch when needed", "icon": "sequence"}, {"label": "Never 'operator error'", "icon": "cross", "tone": "bad"}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "A missing screw", "icon": "screw", "tone": "bad", "with": "example"},
            {"label": "Why? The cycle finished anyway", "icon": "sequence", "with": "example"},
            {"label": "Why? Torque not linked to MES", "icon": "chip", "with": "example"}]}},
    "p07": {"type": "icons", "items": [
        {"label": "People", "sub": "Handling", "icon": "person", "with": 1},
        {"label": "Machine", "sub": "Fixture wear", "icon": "gear", "with": 1},
        {"label": "Method", "sub": "Wrong recipe", "icon": "clipboard", "with": 1},
        {"label": "Material", "sub": "Lens tolerance", "icon": "box", "with": 2},
        {"label": "Measurement", "sub": "Tester repeatability", "icon": "scale", "with": 2},
        {"label": "Environment", "sub": "Heat", "icon": "wave", "with": 2}]},
    "p08": {"type": "icons", "items": [
        {"label": "Change analysis", "sub": "Failing vs last stable", "icon": "sequence", "with": 0},
        {"label": "Fault tree", "sub": "AND / OR, worked backward", "icon": "gear", "with": 1}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Firmware is wrong", "icon": "chip", "tone": "bad", "with": "example"},
            {"label": "AND the interlock is missing", "icon": "lock", "tone": "bad", "with": "example"},
            {"label": "A no-picture unit escapes", "icon": "box", "tone": "bad", "with": "example"}]}},
    "p09": {"type": "icons", "items": [
        {"label": "Write a prediction", "icon": "clipboard"}, {"label": "One factor, or a DOE", "icon": "gear"},
        {"label": "Enough samples", "icon": "stack"}, {"label": "Check the gauge", "icon": "scale"}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Suspect spacer", "sub": "Same camera, recipe, room", "icon": "shape"},
            {"label": "Approved spacer", "sub": "Same camera, recipe, room", "icon": "shape"}]}},
    "p10": {"type": "flow", "items": [
        {"label": "Contain", "sub": "Scan the held stock", "icon": "lock"},
        {"label": "Correct", "sub": "Add an MES match", "icon": "barcode"},
        {"label": "Prevent", "sub": "Copy it to other variants", "icon": "sequence", "tone": "good"}]},
    "p11": {"type": "icons", "items": [
        {"label": "FMEA", "icon": "clipboard"}, {"label": "Control plan", "icon": "shield"},
        {"label": "Validate Poka Yoke", "icon": "test"}, {"label": "SOP, training, audits", "icon": "person"}],
        "then": {"type": "ladder", "top": "BEST", "bottom": "WEAKEST", "with": "example", "items": [
            {"label": "Prevents the error", "icon": "key", "with": "example"},
            {"label": "Detects it", "icon": "sensor", "with": "example"},
            {"label": "Only makes it visible", "icon": "search", "with": "example"}]}},
    "p12": {"type": "icons", "items": [
        {"label": "Closed form ≠ success", "icon": "cross", "tone": "bad"},
        {"label": "Defect rate vs FPY", "icon": "chartUp"},
        {"label": "Repeats after closure", "icon": "sequence"}, {"label": "Cost and payback", "icon": "calendar"}],
        "then": {"type": "compare", "before": {"label": "Before", "value": 60}, "after": {"label": "After", "value": 12},
                 "unit": "defects per 20,000 cameras", "note": "80% fewer, 6-month payback", "with": "example"}},
    "p13": {"type": "flow", "items": [
        {"label": "Hold since the last good first-off", "icon": "lock"},
        {"label": "Four suspects listed", "icon": "search"},
        {"label": "Cross-over test", "sub": "Spacers moved it; testers didn't", "icon": "test"},
        {"label": "Keyed spacer + fixture scan", "icon": "key", "tone": "good"}]},
    "p14": {"type": "icons", "items": [
        {"label": "Wrong component", "sub": "Board line", "icon": "chip", "tone": "bad"},
        {"label": "Feeder interlock", "sub": "Checked against the BOM", "icon": "lock", "tone": "good"},
        {"label": "Label ≠ device", "sub": "Packing", "icon": "label", "tone": "bad"},
        {"label": "Box can't close", "sub": "Until all three match", "icon": "box", "tone": "good"}]},
    "p15": {"type": "timeline", "items": [
        {"label": "Triggers, roles, forms, pilots", "sub": "Days 1–30", "icon": "clipboard", "with": 0},
        {"label": "Train, run real investigations", "sub": "31–60", "icon": "person", "with": 1},
        {"label": "Audit, update FMEA, expand", "sub": "61–90", "icon": "chartUp", "with": 2}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p07",
        "question": "A team's fishbone diagram lists six possible causes. What does it prove?",
        "options": ["The biggest branch is the root cause", "Nothing yet — each cause must be tested",
                    "All six causes are true"],
        "correct": 1,
        "explanation": "A fishbone organizes hypotheses. It proves nothing until each candidate is confirmed or "
                       "rejected by a test.",
        "q_script": "فوری جانچ. ایک ٹیم کے فش بون ڈایاگرام میں چھ ممکنہ وجوہات ہیں. یہ کیا ثابت کرتا ہے? چند "
                    "سیکنڈ لیں.",
        "a_script": "ابھی کچھ نہیں. فش بون مفروضوں کی فہرست ہے. کسی کو وجہ کہنے سے پہلے ہر ایک کو ٹیسٹ کرنا "
                    "ضروری ہے.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "A wrong-PCB defect is found. The new MES interlock has been ordered but isn't installed. "
                    "Can the held WIP be released?",
        "options": ["Yes — the fix is on its way", "No — release only after screening and authorized disposition",
                    "Yes, if the operator is retrained", "Yes, if the next shift is told"],
        "correct": 1,
        "explanation": "Ordering a fix doesn't protect the customer. Held stock is released only after it's "
                       "screened and dispositioned through the Quality process.",
        "q_script": "ایک اور, اور یہ ایک صورتحال ہے. غلط بورڈ کا نقص ملا ہے. نئے انٹرلاک کا آرڈر ہو گیا ہے, "
                    "مگر لگا نہیں. کیا روکا ہوا اسٹاک چھوڑا جا سکتا ہے? سوچیے.",
        "a_script": "نہیں. اسے صرف اسکریننگ اور مجاز فیصلے کے بعد چھوڑیں. حل کا آرڈر دینے سے گاہک محفوظ نہیں "
                    "ہوتا.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
