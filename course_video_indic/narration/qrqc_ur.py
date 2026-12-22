"""qrqc in Urdu, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Urdu neural female voice (ur-PK-UzmaNeural).

  bash tools/build_hindi.sh qrqc_ur --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "qr_ur"
NAME = "qrqc_ur"
LANG = "ur"
VOICE = "ur-PK-UzmaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Urdu script for the voice. Longest first.
SPOKEN = {
    "Root Cause Analysis": "روٹ کاز اینالیسس",
    "QRQC": "کیو آر کیو سی",
    "FMEA": "ایف ایم ای اے",
    "5W2H": "فائیو ڈبلیو ٹو ایچ",
    "MES": "ایم ای ایس",
    "SKU": "ایس کے یو",
    "SOP": "ایس او پی",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "دس بجے. کیمرے فوکس ٹیسٹ میں فیل ہونے لگتے ہیں. کوئی ٹیسٹر ری سیٹ کرتا ہے, اور لائن چلتی "
    "رہتی ہے. دوپہر تک مشکوک کیمروں کی پوری شفٹ گودام جا رہی ہوتی ہے. جانی پہچانی بات ہے نا? "
    "اس سبق میں آپ QRQC سیکھیں گے, یعنی کوئیک ریسپانس کوالٹی کنٹرول. آپ دیکھیں گے کہ منٹوں "
    "میں ردعمل کیسے دیں, گاہک کو کیسے بچائیں, اور پھر بھی اصل وجہ کیسے ڈھونڈیں. ہم کیمرا "
    "پلانٹ کے کوالٹی لیڈ فرحان کو دیکھیں گے."
)
OUTRO_SCRIPT = (
    "تو, تین باتیں یاد رکھیں. جلدی ردعمل دیں, مگر ثبوت کے ساتھ. پہلے روکیں, اور ہر مشکوک یونٹ "
    "کا حساب ملائیں. اور مسئلہ تب ہی بند کریں جب حل اصل پروڈکشن میں ثابت ہو جائے. اس ہفتے کا "
    "کام یہ ہے. کسی ایک اہم نقص کے لیے اپنے ردعمل پلان کے پہلے تیس منٹ لکھیں. یہ سبق مکمل "
    "کرنے پر شاباش. آگے آپ Root Cause Analysis میں مزید گہرائی میں جائیں گے."
)

# Each page: title, 2-5 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What QRQC Is",
        "points": [("Detect it and make it visible", "آپ اسے پکڑتے ہیں"),
                   ("Contain it to protect the customer", "آپ اسے روکتے ہیں"),
                   ("Find the cause with facts, prove the fix", "پھر آپ حقائق سے وجہ ڈھونڈتے ہیں"),
                   ("Speed never replaces evidence", "رفتار اہم ہے")],
        "example": "Line 4: QRQC starts by isolating the work order — not by resetting the tester.",
        "example_cue": "فرحان کی لائن چار پر",
        "script": "بنیادی بات یہ ہے. QRQC کا مطلب ہے کوئیک ریسپانس کوالٹی کنٹرول. یہ مسئلے پر ردعمل کا ایک "
                  "منظم طریقہ ہے. آپ اسے پکڑتے ہیں اور سب کو دکھاتے ہیں. آپ اسے روکتے ہیں, تاکہ گاہک محفوظ "
                  "رہے. پھر آپ حقائق سے وجہ ڈھونڈتے ہیں, اور ثابت کرتے ہیں کہ حل کام کرتا ہے. رفتار اہم ہے, "
                  "مگر ثبوت کی جگہ کبھی نہیں لیتی. فرحان کی لائن چار پر QRQC ورک آرڈر کو الگ کرنے سے شروع "
                  "ہوتا ہے. ٹیسٹر ری سیٹ کرنے سے نہیں. تو اس طریقے کے پیچھے کیا ہے?",
    },
    {
        "key": "p02", "num": 2, "title": "Core Principles",
        "points": [("Real place, real parts", "اصل جگہ پر جائیں"),
                   ("Verified facts, never blame", "تصدیق شدہ حقائق استعمال کریں"),
                   ("React at once to customer or safety risk", "فوراً ردعمل دیں"),
                   ("Containment ≠ permanent fix", "اور عارضی روک تھام")],
        "example": "Farhan's huddle starts with the failed camera on the table, next to its records.",
        "example_cue": "فرحان کی میٹنگ",
        "script": "QRQC آٹوموٹو سپلائر کوالٹی سے نکلا. یہ چند اصولوں پر قائم ہے. اصل جگہ پر جائیں, اور اصل "
                  "پرزے دیکھیں. تصدیق شدہ حقائق استعمال کریں, کبھی رائے یا الزام نہیں. گاہک یا حفاظت کے کسی "
                  "بھی خطرے پر فوراً ردعمل دیں. اور عارضی روک تھام کو مستقل حل سے الگ رکھیں. فرحان کی میٹنگ "
                  "میز پر فیل کیمرے اور اس کے ریکارڈ سے شروع ہوتی ہے. آپ اپنی میز پر کیا رکھیں گے?",
    },
    {
        "key": "p03", "num": 3, "title": "Three Escalation Levels",
        "points": [("Level 1: line or shift reacts", "لیول ایک پر"),
                   ("Level 2: cross-functional team", "لیول دو پر"),
                   ("Level 3: plant leaders, customer", "لیول تین پر"),
                   ("Escalate at once: safety, repeat escape", "فوراً اوپر بتائیں")],
        "example": "Your site sets the escalation timings, based on risk.",
        "example_cue": "وقت آپ کی سائٹ",
        "script": "اچھے QRQC نظام کے تین لیول ہوتے ہیں. لیول ایک پر, لائن یا شفٹ مسئلہ پکڑتی ہے, روکتی یا "
                  "الگ کرتی ہے, اور ثبوت لکھتی ہے. لیول دو پر, مختلف شعبوں کی ٹیم تحقیق کر کے قدم اٹھاتی "
                  "ہے. لیول تین پر, پلانٹ لیڈر وسائل دیتے ہیں, یا گاہک سے بات کرتے ہیں. حفاظت یا دوبارہ "
                  "نکلنے والے نقص پر فوراً اوپر بتائیں. وقت آپ کی سائٹ خطرے کے حساب سے طے کرتی ہے. تو پہلے "
                  "چند منٹ میں کیا ہوتا ہے?",
    },
    {
        "key": "p04", "num": 4, "title": "The First 30 Minutes",
        "points": [("0–5 min: detect, find station & lot, isolate", "پہلے پانچ منٹ میں"),
                   ("Then: tell lead & Quality, keep samples", "پھر شفٹ لیڈ"),
                   ("Then: find the last known good point", "پھر آخری معلوم ٹھیک نقطہ"),
                   ("By 30 min: quarantine, record, assign", "تیس منٹ تک")],
        "example": "Never restart a critical process on a verbal okay.",
        "example_cue": "کسی اہم عمل کو",
        "script": "پہلا آدھا گھنٹہ سمت طے کرتا ہے. پہلے پانچ منٹ میں مسئلہ پکڑیں, اسٹیشن اور لاٹ ڈھونڈیں, "
                  "اور بہاؤ روکیں یا الگ کریں. پھر شفٹ لیڈ اور کوالٹی کو بتائیں, اور فیل اور ٹھیک نمونے "
                  "رکھیں. پھر آخری معلوم ٹھیک نقطہ ڈھونڈیں. تیس منٹ تک مشکوک اسٹاک قرنطینہ کریں, اور تعداد "
                  "اور ذمہ دار لکھیں. اور کسی اہم عمل کو زبانی اجازت پر کبھی دوبارہ شروع نہ کریں. آپ پہلی "
                  "کال کسے کریں گے?",
    },
    {
        "key": "p05", "num": 5, "title": "5W2H: Define the Problem",
        "points": [("What, where, when, who", "کیا فیل ہوا, کہاں"),
                   ("How detected, how many", "کیسے پکڑا گیا"),
                   ("Confirmed rejects vs suspect population", "پکے ریجیکٹ کو")],
        "example": "Line 4: 24 of 800 cameras failed focus between 10:00 and noon, right after a lens "
                   "fixture changeover.",
        "example_cue": "لائن چار پر, اس صبح آٹھ سو میں سے چوبیس",
        "script": "صاف مسئلے کا بیان آپ کو غلط چیز کے پیچھے بھاگنے سے بچاتا ہے. 5W2H استعمال کریں. کیا فیل "
                  "ہوا, کہاں, کب, کس نے دیکھا, کیسے پکڑا گیا, اور کتنے. پکے ریجیکٹ کو مشکوک تعداد سے الگ "
                  "کریں. یہ ہے فرحان کا بیان. لائن چار پر, اس صبح آٹھ سو میں سے چوبیس کیمرے فوکس میں فیل "
                  "ہوئے. یہ لینز فکسچر کی تبدیلی کے فوراً بعد شروع ہوا. دیکھیں, یہ پہلے ہی ایک طرف اشارہ "
                  "کرتا ہے. مگر پہلے, مشکوک یونٹس کا کیا?",
    },
    {
        "key": "p06", "num": 6, "title": "Containment & Reconciliation",
        "points": [("Find the suspect scope", "مشکوک دائرہ ڈھونڈیں"),
                   ("Hold it: physically and in the system", "وہ اسٹاک روکیں"),
                   ("Screen based on risk", "خطرے کے حساب سے اس کی جانچ کریں"),
                   ("Reconcile every unit", "پھر ہر یونٹ کا حساب ملائیں")],
        "example": "2,000 suspect cameras: screened good + failed + waiting must add up exactly. No unit may "
                   "disappear.",
        "example_cue": "فرحان کے پاس دو ہزار",
        "script": "روک تھام رکاوٹ ہے, علاج نہیں. سیریل نمبر, ورک آرڈر اور شفٹ سے مشکوک دائرہ ڈھونڈیں. وہ "
                  "اسٹاک روکیں, جسمانی طور پر بھی اور سسٹم میں بھی. خطرے کے حساب سے اس کی جانچ کریں. پھر ہر "
                  "یونٹ کا حساب ملائیں. فرحان کے پاس دو ہزار مشکوک کیمرے تھے. زیادہ تر ٹھیک نکلے, کچھ فیل "
                  "ہوئے, اور باقی ابھی انتظار میں تھے. گنتی بالکل پوری ہونی چاہیے. کوئی یونٹ یونہی غائب "
                  "نہیں ہو سکتا. تو ٹیم یہ سب کہاں ٹریک کرتی ہے?",
    },
    {
        "key": "p07", "num": 7, "title": "The QRQC Board & Huddle",
        "points": [("Risk, containment, cause, action, owner, date", "ہر مسئلے کا خطرہ"),
                   ("Red open · amber verifying · green proven", "کھلے کے لیے لال"),
                   ("Bring real samples and trend charts", "اصل نمونے اور ٹرینڈ چارٹ"),
                   ("Nothing 'done' without proof", "دکھاوے کی میٹنگ سے بچیں")],
        "example": "Farhan's 15-minute huddle: new problems, then containment, then actions and escalations.",
        "example_cue": "فرحان ہر شفٹ بورڈ پر پندرہ منٹ",
        "script": "QRQC بورڈ آپ کا کنٹرول سینٹر ہے. ہر مسئلے کا خطرہ, روک تھام, وجہ, قدم, ذمہ دار اور آخری "
                  "تاریخ دکھتی ہے. کھلے کے لیے لال, تصدیق کے لیے پیلا, اور ہرا صرف ثابت شدہ بندش کے لیے. "
                  "فرحان ہر شفٹ بورڈ پر پندرہ منٹ کی میٹنگ کرتے ہیں. پہلے نئے مسئلے, پھر روک تھام, پھر قدم "
                  "اور اوپر بتائی گئی باتیں. اصل نمونے اور ٹرینڈ چارٹ ساتھ لائیں. اور دکھاوے کی میٹنگ سے "
                  "بچیں. کیا کچھ بغیر ثبوت کے مکمل لکھا ہے?",
    },
    {
        "key": "p08", "num": 8, "title": "Root Cause with Evidence",
        "points": [("Five whys = a hypothesis, not proof", "پانچ کیوں کی زنجیر"),
                   ("Reproduce the failure safely", "خرابی محفوظ طریقے سے دہرائیں"),
                   ("Brainstorm across the 6M", "ماحول میں وجوہات سوچیں"),
                   ("Happened · escaped · system allowed", "تین وجوہات ڈھونڈیں")],
        "example": "A fishbone alone isn't enough: each competing idea has to be tested.",
        "example_cue": "پھر مقابل خیالات کو آزمائیں",
        "script": "اب ثبوت کے ساتھ جڑ کی وجہ ڈھونڈیں. پانچ کیوں کی زنجیر ایک مفروضہ ہے, ثبوت نہیں. ہو سکے "
                  "تو خرابی محفوظ طریقے سے دہرائیں. لوگ, مشین, طریقہ, مٹیریل, پیمائش اور ماحول میں وجوہات "
                  "سوچیں. پھر مقابل خیالات کو آزمائیں. تین وجوہات ڈھونڈیں. یہ کیوں ہوا, کیوں نکل گیا, اور "
                  "نظام میں کس چیز نے دونوں ہونے دیے. کیا آپ دیکھ سکتے ہیں کہ صرف فش بون کیوں کافی نہیں?",
    },
    {
        "key": "p09", "num": 9, "title": "Corrective Action & Change Control",
        "points": [("Fix how it happened and how it escaped", "دونوں کو حل کریں"),
                   ("Engineered controls over reminders", "انجینئرڈ کنٹرول کو ترجیح دیں"),
                   ("Check cycle time, safety, false rejects", "پر اثر چیک کریں"),
                   ("Update FMEA, SOP, training", "پھر FMEA")],
        "example": "A verbal 'check the fixture' became a scan: each fixture linked to its approved recipe.",
        "example_cue": "فرحان کی لائن پر",
        "script": "اب ہر تصدیق شدہ وجہ ٹھیک کریں. دونوں کو حل کریں, یہ کیسے ہوا اور کیسے نکل گیا. یاد دہانی "
                  "کے بجائے انجینئرڈ کنٹرول کو ترجیح دیں, جیسے کی والے فکسچر اور اسکین انٹرلاک. سائیکل "
                  "ٹائم, حفاظت اور غلط ریجیکٹ پر اثر چیک کریں. پھر FMEA, SOP اور ٹریننگ اپ ڈیٹ کریں. فرحان "
                  "کی لائن پر, فکسچر چیک کرنے کی زبانی ہدایت اسکین بن گئی. اب ہر فکسچر اپنی منظور شدہ ریسپی "
                  "سے جڑا ہے. تو اسے کب بند کر سکتے ہیں?",
    },
    {
        "key": "p10", "num": 10, "title": "Closure Criteria",
        "points": [("Installed ≠ proven", "حل لگانا"),
                   ("Challenge: good, bad, borderline parts", "معلوم ٹھیک, معلوم خراب"),
                   ("Across shifts, models, changeovers", "شفٹوں, ماڈلز اور تبدیلیوں میں"),
                   ("Every suspect unit decided, then sign-off", "یقینی بنائیں کہ ہر مشکوک")],
        "example": "Farhan's rule: ten production days with no repeat before the board turns green.",
        "example_cue": "فرحان دس",
        "script": "یہ ہے جال. حل لگانا اسے ثابت کرنے جیسا نہیں. بند کرنے کے لیے اسے معلوم ٹھیک, معلوم خراب "
                  "اور سرحدی پرزوں سے آزمائیں. شفٹوں, ماڈلز اور تبدیلیوں میں چیک کریں. ایک مقررہ مدت تک "
                  "دوبارہ ہونا اور ییلڈ ٹریک کریں. یقینی بنائیں کہ ہر مشکوک یونٹ کا فیصلہ ہو. پھر کوالٹی "
                  "اور ذمہ دار منظوری دیں. فرحان دس پروڈکشن دن انتظار کرتے ہیں, کہ خرابی دوبارہ نہ ہو. تب "
                  "ہی بورڈ ہرا ہوتا ہے. یہ سب کیسے ناپیں?",
    },
    {
        "key": "p11", "num": 11, "title": "QRQC KPIs",
        "points": [("Response time: detection → containment", "ریسپانس ٹائم"),
                   ("Containment coverage %", "روک تھام کوریج"),
                   ("First pass yield and defect rate", "فرسٹ پاس ییلڈ"),
                   ("On-time action closure", "وقت پر بندش ناپیں")],
        "example": "95% of suspect units found = not done: 5% are still out there.",
        "example_cue": "اگر پچانوے فیصد",
        "script": "پیمائشوں کا متوازن سیٹ رکھیں. ریسپانس ٹائم پکڑنے سے پہلی مؤثر روک تھام تک چلتا ہے. روک "
                  "تھام کوریج مشکوک یونٹس کا وہ حصہ ہے جن کا حساب مل گیا. فرسٹ پاس ییلڈ اور نقص کی شرح ٹریک "
                  "کریں. اور قدموں کی وقت پر بندش ناپیں. یہ ایک باریک بات ہے. اگر پچانوے فیصد مشکوک یونٹ مل "
                  "گئے, تو کام ختم نہیں. پانچ فیصد ابھی باہر ہیں. فرحان کے کیس کے لیے تیار?",
    },
    {
        "key": "p12", "num": 12, "title": "Case Study: Focus Failure",
        "points": [("24 of 800 fail focus vs < 0.5% normal", "تبدیلی کے بعد"),
                   ("Hold work order + output since last good setup", "فرحان نے ورک آرڈر روکا"),
                   ("Compare fixture, recipe, focus trend", "ٹیم نے فکسچر ریکارڈ"),
                   ("Test the recipe hypothesis", "ان کا مفروضہ")],
        "example": "The wrong focus recipe reproduced the failure on controlled samples. Only then was it "
                   "called the cause.",
        "example_cue": "تو انہوں نے کنٹرول نمونوں پر آزمایا",
        "script": "یہ ہے پوری کہانی. تبدیلی کے بعد آٹھ سو میں سے چوبیس کیمرے فوکس میں فیل ہوئے. عام شرح "
                  "آدھے فیصد سے کم تھی. فرحان نے ورک آرڈر روکا, اور آخری ٹھیک سیٹ اپ کے بعد کا سب کچھ. ٹیم "
                  "نے فکسچر ریکارڈ, ریسپی ورژن اور فوکس ٹرینڈ ملائے. ان کا مفروضہ غلط فوکس ریسپی تھا. تو "
                  "انہوں نے کنٹرول نمونوں پر آزمایا, اور وہی خرابی دوبارہ ہوئی. تب ہی انہوں نے اسے وجہ کہا. "
                  "کیا آپ کی ٹیم انتظار کرتی?",
    },
    {
        "key": "p13", "num": 13, "title": "Case Study: Label Mismatch",
        "points": [("Carton label ≠ device inside", "ویڈیو ریکارڈر کے ڈبے"),
                   ("Hold the pallet, match every serial", "ٹیم نے پیلیٹ روکا"),
                   ("Trace scans and printer jobs", "پھر اسکین اور پرنٹر"),
                   ("Force serial-to-SKU match, log bypasses", "تو حل نے")],
        "example": "Root cause: the MES match was switched off during a printer fault, and nobody logged it.",
        "example_cue": "میچ بند کر دیا گیا تھا",
        "script": "پیکنگ سے ایک اور کیس. ویڈیو ریکارڈر کے ڈبے پر غلط SKU تھا. اندر کی پروڈکٹ بالکل ٹھیک "
                  "تھی. مگر گاہک کو پھر بھی غلط چیز ملتی. ٹیم نے پیلیٹ روکا, اور ہر سیریل کو اس کے لیبل سے "
                  "ملایا. پھر اسکین اور پرنٹر کے کام کھنگالے. پرنٹر کی خرابی کے دوران MES میچ بند کر دیا "
                  "گیا تھا. کسی نے نہیں لکھا. تو حل نے پرنٹ سے پہلے سیریل اور SKU کا میچ لازمی کیا, اور ہر "
                  "بائی پاس لکھا. کیا آپ وہاں دیکھتے?",
    },
    {
        "key": "p14", "num": 14, "title": "90-Day Deployment",
        "points": [("Pilot one high-risk area first", "ایک زیادہ خطرے والے"),
                   ("Days 1–30: triggers, levels, board", "پہلے تیس دن میں"),
                   ("Days 31–60: train leaders, run huddles", "اگلے تیس میں"),
                   ("Days 61–90: audit, link to FMEA, expand", "آخری تیس میں")],
        "example": "Roll out QRQC like an operating system, not a standalone form.",
        "example_cue": "اب QRQC کو",
        "script": "اب QRQC کو ایک الگ فارم نہیں, آپریٹنگ سسٹم کی طرح لاگو کریں. ایک زیادہ خطرے والے پائلٹ "
                  "ایریا سے شروع کریں, اور وہاں طریقہ پکا کریں. پہلے تیس دن میں ٹرگر, لیول اور بورڈ طے "
                  "کریں. اگلے تیس میں لائن لیڈرز کو سکھائیں اور میٹنگز چلائیں. آخری تیس میں قدموں کا آڈٹ "
                  "کریں, انہیں FMEA سے جوڑیں, اور دوسری لائنوں تک پھیلائیں. کون کس کا ذمہ دار ہے?",
    },
    {
        "key": "p15", "num": 15, "title": "The Issue Record & Roles",
        "points": [("Plant head sponsors", "پلانٹ ہیڈ"),
                   ("Quality owns the method", "کوالٹی طریقے کی مالک ہے"),
                   ("Production owns the reaction", "پروڈکشن فوری ردعمل"),
                   ("Engineering owns the technical fixes", "اور انجینئرنگ"),
                   ("One record for every issue", "ہر مسئلے کا ایک ریکارڈ رکھیں")],
        "example": "The test: could someone rebuild the whole event from your record alone?",
        "example_cue": "کیا کوئی صرف آپ کے ریکارڈ سے",
        "script": "پلانٹ ہیڈ اس کی سرپرستی کرتے ہیں. کوالٹی طریقے کی مالک ہے. پروڈکشن فوری ردعمل کی مالک "
                  "ہے. اور انجینئرنگ تکنیکی حل کی مالک ہے. ہر مسئلے کا ایک ریکارڈ رکھیں. اس میں مسئلہ, "
                  "تصویریں اور مشکوک وقت ہو. اس میں روک تھام اور حساب, وجوہات, قدم اور ثبوت ہو. یہ ہے "
                  "امتحان. کیا کوئی صرف آپ کے ریکارڈ سے پورا واقعہ دوبارہ بنا سکتا ہے? جلدی ردعمل دیں, مگر "
                  "ہمیشہ ثبوت کے ساتھ بند کریں.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "flow", "items": [
        {"label": "Detect, make it visible", "icon": "sensor", "with": 0},
        {"label": "Contain: protect the customer", "icon": "lock", "with": 1},
        {"label": "Cause with facts, prove the fix", "icon": "search", "tone": "good", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Reset the tester", "sub": "and run on", "icon": "power"},
            {"label": "Isolate the work order", "sub": "QRQC starts here", "icon": "lock"}]}},
    "p02": {"type": "icons", "items": [
        {"label": "Real place, real parts", "icon": "walk"}, {"label": "Facts, never blame", "icon": "search"},
        {"label": "React at once", "icon": "warning"}, {"label": "Containment is not the fix", "icon": "lock"}]},
    "p03": {"type": "flow", "items": [
        {"label": "Level 1: line or shift", "sub": "Stop, segregate, log", "icon": "person", "with": 0},
        {"label": "Level 2: cross-functional team", "sub": "Investigate and act", "icon": "gear", "with": 1},
        {"label": "Level 3: plant leaders", "sub": "Resources, the customer", "icon": "shield", "with": 2}]},
    "p04": {"type": "timeline", "items": [
        {"label": "Detect, find station and lot, isolate", "sub": "0–5", "span": 5, "icon": "sensor"},
        {"label": "Tell the lead and Quality, keep samples", "sub": "Next", "span": 8, "icon": "person"},
        {"label": "Find the last known good point", "sub": "Then", "span": 7, "icon": "search"},
        {"label": "Quarantine, record, assign", "sub": "By 30", "span": 10, "icon": "lock"}]},
    "p05": {"type": "icons", "items": [
        {"label": "What, where, when, who", "icon": "search", "with": 0},
        {"label": "How detected, how many", "icon": "count", "with": 1},
        {"label": "Rejects vs suspects", "icon": "stack", "with": 2}],
        "then": {"type": "stat", "value": 24, "suffix": " / 800", "icon": "camera", "label": "cameras failed focus",
                 "unit": "10:00 to noon, right after a lens fixture changeover", "with": "example"}},
    "p06": {"type": "icons", "items": [
        {"label": "Find the scope", "icon": "search"}, {"label": "Hold it", "icon": "lock"},
        {"label": "Screen by risk", "icon": "test"}, {"label": "Reconcile", "icon": "count"}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "2,000 suspect cameras", "icon": "stack", "with": "example"},
            {"label": "Good + failed + waiting", "icon": "count", "with": "example"},
            {"label": "= 2,000: none missing", "icon": "check", "tone": "good", "with": "example"}]}},
    "p07": {"type": "icons", "items": [
        {"label": "Open", "icon": "warning", "tone": "bad", "with": 1},
        {"label": "Verifying", "icon": "clock", "with": 1},
        {"label": "Proven", "sub": "Only then: green", "icon": "check", "tone": "good", "with": 1}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "New problems", "icon": "warning", "with": "example"},
            {"label": "Containment", "icon": "lock", "with": "example"},
            {"label": "Actions, escalations", "icon": "sequence", "with": "example"}]}},
    "p08": {"type": "icons", "items": [
        {"label": "People", "icon": "person", "with": 2}, {"label": "Machine", "icon": "gear", "with": 2},
        {"label": "Method", "icon": "clipboard", "with": 2}, {"label": "Material", "icon": "box", "with": 2},
        {"label": "Measurement", "icon": "scale", "with": 2}, {"label": "Environment", "icon": "wave", "with": 2}]},
    "p09": {"type": "icons", "items": [
        {"label": "Happened + escaped", "icon": "search"}, {"label": "Engineered controls", "icon": "key"},
        {"label": "Cycle time, safety", "icon": "clock"}, {"label": "FMEA, SOP, training", "icon": "clipboard"}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "“Check the fixture”", "sub": "A verbal reminder", "icon": "person"},
            {"label": "Fixture scan", "sub": "Linked to its approved recipe", "icon": "barcode"}]}},
    "p10": {"type": "icons", "items": [
        {"label": "Installed is not proven", "icon": "cross", "tone": "bad"}, {"label": "Challenge it", "icon": "test"},
        {"label": "Across shifts, models", "icon": "sequence"}, {"label": "Every unit decided", "icon": "check"}],
        "then": {"type": "stat", "value": 10, "suffix": " days", "icon": "calendar", "label": "of production with no repeat",
                 "unit": "before the board turns green", "with": "example"}},
    "p11": {"type": "icons", "items": [
        {"label": "Response time", "icon": "clock"}, {"label": "Containment coverage", "icon": "count"},
        {"label": "Yield, defect rate", "icon": "chartUp"}, {"label": "On-time closure", "icon": "calendar"}],
        "then": {"type": "stat", "value": 5, "suffix": "%", "icon": "warning", "label": "of suspect units still out there",
                 "unit": "Finding 95% is not done", "with": "example"}},
    "p12": {"type": "flow", "items": [
        {"label": "24 of 800 fail focus", "sub": "Normal: under 0.5%", "icon": "camera", "tone": "bad", "with": 0},
        {"label": "Hold since the last good setup", "icon": "lock", "with": 1},
        {"label": "Compare fixture, recipe, trend", "icon": "search", "with": 2},
        {"label": "Wrong recipe reproduced it", "sub": "Only then: the cause", "icon": "test", "tone": "good", "with": "example"}]},
    "p13": {"type": "flow", "items": [
        {"label": "Carton label ≠ device", "icon": "label", "tone": "bad", "with": 0},
        {"label": "Hold the pallet, match serials", "icon": "lock", "with": 1},
        {"label": "MES match switched off", "sub": "During a printer fault, not logged", "icon": "warning", "tone": "bad", "with": "example"},
        {"label": "Forced serial-to-SKU match", "sub": "Every bypass logged", "icon": "barcode", "tone": "good", "with": 3}]},
    "p14": {"type": "timeline", "items": [
        {"label": "Triggers, levels, board", "sub": "Days 1–30", "icon": "clipboard", "with": 1},
        {"label": "Train leaders, run huddles", "sub": "31–60", "icon": "person", "with": 2},
        {"label": "Audit, link to FMEA, expand", "sub": "61–90", "icon": "chartUp", "with": 3}]},
    "p15": {"type": "icons", "items": [
        {"label": "Plant head", "sub": "Sponsors", "icon": "person"}, {"label": "Quality", "sub": "The method", "icon": "shield"},
        {"label": "Production", "sub": "The reaction", "icon": "wrench"}, {"label": "Engineering", "sub": "The fixes", "icon": "gear"},
        {"label": "One record", "sub": "Every issue", "icon": "clipboard"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p07",
        "question": "1,900 of 2,000 suspect units have been found and screened. Is containment complete?",
        "options": ["Yes — 95% is good enough", "No — 100 suspect units are still unaccounted for",
                    "Yes, if the fix is installed"],
        "correct": 1,
        "explanation": "Containment coverage of 95% means 5% of the suspect population is still out there. "
                       "Containment is complete only when every unit is accounted for.",
        "q_script": "فوری جانچ. دو ہزار میں سے انیس سو مشکوک یونٹ مل کر جانچے جا چکے ہیں. کیا روک تھام مکمل "
                    "ہے? چند سیکنڈ سوچیں.",
        "a_script": "نہیں. ایک سو مشکوک یونٹ کا ابھی حساب نہیں. روک تھام تب ہی مکمل ہے جب ہر یونٹ مل جائے.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "Focus failures jump at test right after a fixture changeover. The tester is reset and "
                    "passes. What should happen FIRST?",
        "options": ["Keep running — the tester passed", "Isolate units since the last good setup and record the evidence",
                    "Change the fixture back and say nothing", "Wait for the end-of-day meeting"],
        "correct": 1,
        "explanation": "Protect the customer first: hold everything since the last verified setup, keep samples "
                       "and records, then investigate. Resetting the tester hides the abnormality.",
        "q_script": "ایک اور, اور یہ ایک صورتحال ہے. فکسچر کی تبدیلی کے فوراً بعد فوکس فیل بڑھ جاتے ہیں. کوئی "
                    "ٹیسٹر ری سیٹ کرتا ہے, اور وہ پاس ہو جاتا ہے. پہلے کیا ہونا چاہیے? سوچیں.",
        "a_script": "آخری ٹھیک سیٹ اپ کے بعد کا ہر یونٹ الگ کریں, اور ثبوت لکھیں. پھر تحقیق کریں. ٹیسٹر ری "
                    "سیٹ کرنا صرف مسئلہ چھپاتا ہے.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
