"""one_point_lesson in Urdu, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Urdu neural female voice (ur-PK-UzmaNeural).

  bash tools/build_hindi.sh one_point_lesson_ur --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "op_ur"
NAME = "one_point_lesson_ur"
LANG = "ur"
VOICE = "ur-PK-UzmaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Urdu script for the voice. Longest first.
SPOKEN = {
    "One Point Lesson": "ون پوائنٹ لیسن",
    "Poka Yoke": "پوکا یوکے",
    "Kaizen": "کائیزن",
    "Gemba": "گیمبا",
    "OPL": "او پی ایل",
    "SOP": "ایس او پی",
    "PCB": "پی سی بی",
    "AOI": "اے او آئی",
    "ESD": "ای ایس ڈی",
    "TPM": "ٹی پی ایم",
    "5S": "فائیو ایس",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "رات کی شفٹ. نیا آپریٹر کنیکٹر الٹا لگاتا ہے, اور وہ ٹوٹ جاتا ہے. دن کی شفٹ یہ گُر جانتی "
    "تھی. کسی نے بتایا نہیں تھا. جانی پہچانی بات ہے نا? اس سبق میں آپ One Point Lesson سیکھیں "
    "گے. یہ ایک صفحے کا, تصویری طریقہ ہے, ایک بات اچھی طرح سکھانے کا, عین ورک اسٹیشن پر. ہم "
    "ویڈیو ریکارڈر لائن کے شفٹ سپروائزر روی کو دیکھیں گے, جب وہ اپنے پہلے سبق بناتے ہیں."
)
OUTRO_SCRIPT = (
    "تو, تین باتیں یاد رکھیں. ایک موضوع, ایک واضح بات, اور مضبوط تصویر. اسے Gemba پر سکھائیں, "
    "اور کام دیکھ کر تصدیق کریں. اور اسے کنٹرول کریں, تاکہ ہمیشہ موجودہ معیار سے ملے. اس ہفتے "
    "کا کام یہ ہے. ایک بار بار کی غلطی چنیں, اور اس کے لیے One Point Lesson کا مسودہ بنائیں. "
    "سبق مکمل کرنے پر شاباش. اگلے سبق میں آپ Poka Yoke سیکھیں گے, غلطی سے بچاؤ."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What a One Point Lesson Is",
        "points": [("One thing, on one page", "ایک صفحے پر ایک بات سکھاتا ہے"),
                   ("Short: learned in minutes", "یہ مختصر ہے"),
                   ("Visual: good and bad examples", "یہ تصویری ہے"),
                   ("Taught at the workplace", "یہ عین کام کی جگہ پر سکھایا جاتا ہے")],
        "example": "Ravi's first OPL, connector insertion: the right grip, the wrong grip, and the click to "
                   "listen for.",
        "example_cue": "روی کا پہلا سبق",
        "script": "بنیادی بات یہ ہے. One Point Lesson, یعنی OPL, ایک صفحے پر ایک بات سکھاتا ہے. یہ مختصر "
                  "ہے, اس لیے چند منٹ میں سیکھ لیتے ہیں. یہ تصویری ہے, تصویروں اور صحیح غلط کی واضح مثالوں "
                  "کے ساتھ. اور یہ عین کام کی جگہ پر سکھایا جاتا ہے. روی کا پہلا سبق کنیکٹر لگانے پر تھا. "
                  "ایک تصویر صحیح پکڑ کی, ایک غلط پکڑ کی, اور سننے والی کلک. آپ کے خیال میں یہ کس چیز کی "
                  "جگہ کبھی نہ لے?",
    },
    {
        "key": "p02", "num": 2, "title": "What an OPL Is Not",
        "points": [("Never replaces your SOP", "OPL کبھی آپ کے SOP کی جگہ نہیں لیتا"),
                   ("No big topic squeezed onto one page", "یہ کسی بڑے موضوع کو ایک بھرے صفحے پر ٹھونستا"),
                   ("Reinforces one critical point", "یہ ایک اہم بات کو پکا کرتا ہے")],
        "example": "Ravi's connector lesson sits beside the SOP and points to the exact step it supports.",
        "example_cue": "روی کا کنیکٹر والا سبق",
        "script": "OPL کبھی آپ کے SOP کی جگہ نہیں لیتا. یہ ورک انسٹرکشن, پوری اسپیسیفکیشن یا سرٹیفیکیشن "
                  "نہیں. یہ کسی بڑے موضوع کو ایک بھرے صفحے پر ٹھونستا بھی نہیں. بلکہ یہ ایک اہم بات کو پکا "
                  "کرتا ہے, تاکہ لوگ اسے یاد رکھیں. روی کا کنیکٹر والا سبق SOP کے بالکل ساتھ لگا ہے. یہ اسی "
                  "قدم کی طرف اشارہ کرتا ہے جس کی مدد کرتا ہے. یوں معیار اصل رہتا ہے, اور OPL اسے ذہن میں "
                  "بٹھاتا ہے. یہ محنت کیوں فائدہ مند ہے?",
    },
    {
        "key": "p03", "num": 3, "title": "Why OPLs Pay Off",
        "points": [("Closes skill gaps between shifts", "OPL لوگوں اور شفٹوں کے بیچ مہارت کا فرق دور کرتے ہیں"),
                   ("New people learn faster", "نئے لوگ جلدی سیکھتے ہیں"),
                   ("Lessons from defects shared quickly", "نقائص اور خرابیوں کے سبق"),
                   ("Skilled operators become trainers", "آپ کے ماہر آپریٹر")],
        "example": "Night shift cracked 14 connectors a week; day shift cracked 2. Same SOP, different "
                   "know-how.",
        "example_cue": "روی کی رات کی شفٹ ہفتے میں چودہ کنیکٹر توڑتی تھی",
        "script": "OPL لوگوں اور شفٹوں کے بیچ مہارت کا فرق دور کرتے ہیں. روی کی رات کی شفٹ ہفتے میں چودہ "
                  "کنیکٹر توڑتی تھی. دن کی شفٹ دو. وہی SOP, مگر الگ ہنر. One Point Lesson یہ ہنر منٹوں میں "
                  "پھیلا دیتا ہے. نئے لوگ جلدی سیکھتے ہیں. نقائص اور خرابیوں کے سبق جلد بانٹے جاتے ہیں. اور "
                  "آپ کے ماہر آپریٹر ٹرینر بنتے ہیں, جس سے اصل اپنائیت آتی ہے. فائدہ کوالٹی, سیفٹی اور لاگت "
                  "میں دکھتا ہے. تو آپ کون سی قسمیں بنا سکتے ہیں?",
    },
    {
        "key": "p04", "num": 4, "title": "Types of OPL",
        "points": [("Basic knowledge, e.g. ESD handling", "بنیادی معلومات کا سبق"),
                   ("Problem: defect, cause and fix", "مسئلے کا سبق"),
                   ("Improvement: a better method from Kaizen", "بہتری کا سبق"),
                   ("Safety · Quality · Maintenance", "پھر سیفٹی, کوالٹی اور مینٹیننس کے سبق ہیں")],
        "example": "Ravi's cracked-connector lesson is a problem type.",
        "example_cue": "روی کا ٹوٹے کنیکٹر والا سبق",
        "script": "چھ عام قسمیں ہیں. بنیادی معلومات کا سبق وہ سکھاتا ہے جو سب کو معلوم ہونا چاہیے, جیسے ESD "
                  "سے بچاؤ. مسئلے کا سبق ایک نقص, اس کی وجہ اور اس کا حل بتاتا ہے. بہتری کا سبق Kaizen سے "
                  "نکلا بہتر طریقہ بانٹتا ہے. پھر سیفٹی, کوالٹی اور مینٹیننس کے سبق ہیں. روی کا ٹوٹے کنیکٹر "
                  "والا سبق مسئلے کی قسم ہے. آپ کی جگہ نام الگ ہو سکتے ہیں. اصول نہیں. ایک واضح بات. تو سبق "
                  "کب بنائیں?",
    },
    {
        "key": "p05", "num": 5, "title": "When to Create One",
        "points": [("A repeat defect just solved", "کوئی بار بار کا نقص ابھی حل ہوا ہو"),
                   ("New product, machine or jig", "نئی پروڈکٹ"),
                   ("A step keeps being misunderstood", "SOP کا کوئی قدم"),
                   ("A near miss or a skilled person's trick", "کوئی بال بال بچنے والا واقعہ")],
        "example": "Ravi's trigger: the cause of the cracked connectors was found — now the fix had to reach "
                   "every shift.",
        "example_cue": "روی کے لیے وجہ واضح تھی",
        "script": "تب بنائیں جب تھوڑی سی معلومات رویہ بدل سکے. کوئی بار بار کا نقص ابھی حل ہوا ہو. نئی "
                  "پروڈکٹ, مشین یا جِگ آئے. SOP کا کوئی قدم بار بار غلط سمجھا جائے. کوئی بال بال بچنے والا "
                  "واقعہ کمی دکھائے. یا کسی ماہر کو ایسا گُر آتا ہو جو کسی اور کو نہیں. روی کے لیے وجہ واضح "
                  "تھی. ٹوٹے کنیکٹروں کی وجہ مل گئی تھی. اب حل کو ہر شفٹ تک پہنچنا تھا. صفحے پر کیا آتا ہے?",
    },
    {
        "key": "p06", "num": 6, "title": "Structure of a Good OPL",
        "points": [("Number, title, revision, date", "نمبر, مختصر عنوان"),
                   ("Why it matters + the one key point", "پھر بتائیں یہ کیوں اہم ہے"),
                   ("Visuals, steps, caution", "تصویریں اور کوئی سادہ قدم"),
                   ("Owner, approval, training record", "آخر میں مالک")],
        "example": "The page should make sense at a glance — could your newest operator read it in a minute?",
        "example_cue": "صفحہ ایک نظر میں سمجھ آنا چاہیے",
        "script": "ہر OPL ایک ہی ترتیب پر ہوتا ہے, تاکہ لوگ جانیں کہاں دیکھنا ہے. نمبر, مختصر عنوان, ریویژن "
                  "اور تاریخ سے شروع کریں. پھر بتائیں یہ کیوں اہم ہے, اور ایک اہم نکتہ لکھیں. تصویریں اور "
                  "کوئی سادہ قدم شامل کریں. جہاں خطرہ ہو وہاں احتیاط لکھیں. آخر میں مالک, منظوری اور ٹریننگ "
                  "ریکارڈ. صفحہ ایک نظر میں سمجھ آنا چاہیے. کیا آپ کا سب سے نیا آپریٹر آپ کا سبق ایک منٹ "
                  "میں پڑھ لے گا?",
    },
    {
        "key": "p07", "num": 7, "title": "How to Prepare It",
        "points": [("Define one learning objective", "سیکھنے کا ایک مقصد طے کریں"),
                   ("Go to the gemba, verify the standard", "پھر Gemba پر جائیں"),
                   ("Simple words, real photos, good vs bad", "اگلا, اسے"),
                   ("Check, then approve", "پھر کوالٹی")],
        "example": "Ravi photographed the real connector, at the real station.",
        "example_cue": "روی نے اصل اسٹیشن",
        "script": "پہلے سیکھنے کا ایک مقصد طے کریں. پھر Gemba پر جائیں, اور اصل کام دیکھیں. منظور شدہ معیار "
                  "اور بنیادی وجہ کی تصدیق کریں. اگلا, اسے ان سادہ لفظوں میں لکھیں جو آپ کے آپریٹر بولتے "
                  "ہیں. اصل تصویریں, تیر اور صحیح غلط مثالیں لگائیں. معیاری ٹیمپلیٹ پر مسودہ بنائیں. پھر "
                  "کوالٹی یا انجینئرنگ سے جانچ اور منظوری لیں. روی نے اصل اسٹیشن پر اصل کنیکٹر کی تصویر لی. "
                  "اب تصویروں کو کارآمد کیسے بنائیں?",
    },
    {
        "key": "p08", "num": 8, "title": "Visual Communication",
        "points": [("Real photos, arrows on the exact spot", "اصل تصویریں لگائیں"),
                   ("Good and bad side by side", "صحیح اور غلط ساتھ ساتھ"),
                   ("Large text, plenty of space", "بڑا متن"),
                   ("Never use color as the only signal", "کبھی صرف رنگ")],
        "example": "Ravi's OPL shows a tick, a cross, and the words good and not good.",
        "example_cue": "روی نے صحیح کا نشان",
        "script": "تصویریں OPL کی جان ہیں. سیکھنے والا ایک جملہ پڑھنے سے پہلے بات سمجھ لے. اصل تصویریں "
                  "لگائیں, عین جگہ پر تیر اور دائرے کے ساتھ. صحیح اور غلط ساتھ ساتھ رکھیں. بڑا متن اور کافی "
                  "خالی جگہ رکھیں. لمبے پیراگراف اور مشکل اصطلاحات سے بچیں. اور کبھی صرف رنگ کو اشارہ نہ "
                  "بنائیں. روی نے صحیح کا نشان, کراس, اور الفاظ ٹھیک اور غلط لکھے. تو اسے اصل میں سکھائیں "
                  "کیسے?",
    },
    {
        "key": "p09", "num": 9, "title": "Delivering at the Gemba",
        "points": [("Explain why it matters", "بتائیں یہ کوالٹی یا سیفٹی کے لحاظ سے کیوں اہم ہے"),
                   ("Show, demonstrate, compare", "اصل پرزہ دکھائیں"),
                   ("Ask questions, let them try", "مختصر سوال پوچھیں"),
                   ("A signature alone proves nothing", "صرف دستخط")],
        "example": "Ravi teaches each lesson in 5 minutes at shift start, then watches every operator do it.",
        "example_cue": "روی ہر سبق",
        "script": "وہیں سکھائیں جہاں کام ہوتا ہے. بتائیں یہ کوالٹی یا سیفٹی کے لحاظ سے کیوں اہم ہے. اصل "
                  "پرزہ دکھائیں. آہستہ کر کے دکھائیں, پھر صحیح غلط کا موازنہ کریں. سمجھ جانچنے کو مختصر "
                  "سوال پوچھیں. سیکھنے والے کو کرنے دیں, اور غلطیاں وہیں درست کریں. روی ہر سبق شفٹ کے شروع "
                  "میں پانچ منٹ میں سکھاتے ہیں. پھر ہر آپریٹر کو کرتے دیکھتے ہیں. صرف دستخط کچھ ثابت نہیں "
                  "کرتا. OPL اور کہاں مدد کر سکتے ہیں?",
    },
    {
        "key": "p10", "num": 10, "title": "OPLs for Box Build & Quality",
        "points": [("Boards: AOI false call vs real defect", "بورڈز پر"),
                   ("Assembly: screw sequence, connector locking", "اسمبلی پر"),
                   ("Test: firmware version check", "ٹیسٹ پر"),
                   ("Packing: label and accessory checks", "پیکنگ پر")],
        "example": "Wrong PCB prevention: where to read the board number, how to match the model, what to do "
                   "on a mismatch.",
        "example_cue": "روی کا اگلا سبق",
        "script": "تقریباً ہر پروسیس میں OPL کا اچھا موضوع ہوتا ہے. بورڈز پر سکھائیں کہ AOI کی غلط کال اور "
                  "اصل نقص میں فرق کیسے کریں. اسمبلی پر پیچ کی ترتیب اور کنیکٹر لاکنگ. ٹیسٹ پر فرم ویئر "
                  "ورژن کی جانچ. پیکنگ پر لیبل اور ایکسیسریز کی جانچ. روی کا اگلا سبق غلط PCB سے بچاؤ پر "
                  "تھا. بورڈ نمبر کہاں پڑھیں, ماڈل کیسے ملائیں, اور فرق ہو تو کیا کریں. آپ کے لیے کون سا "
                  "موضوع سب سے مفید ہوگا?",
    },
    {
        "key": "p11", "num": 11, "title": "OPLs and Other Lean Tools",
        "points": [("After a Kaizen: the new method", "Kaizen کے بعد"),
                   ("After a Poka Yoke: what its alarm means", "Poka Yoke لگنے کے بعد"),
                   ("5S standards and machine care", "یہ 5S کے معیار سکھاتا ہے"),
                   ("Lessons from root cause analysis", "یہ روٹ کاز تجزیے کے سبق بانٹتا ہے")],
        "example": "New fixture → an OPL on how to load it, and what the red light means.",
        "example_cue": "روی کی ٹیم نے نیا فکسچر لگایا",
        "script": "OPL لین کے باقی ٹولز کو فلور پر چلنے میں مدد دیتے ہیں. Kaizen کے بعد OPL نیا طریقہ "
                  "سکھاتا ہے. Poka Yoke لگنے کے بعد یہ بتاتا ہے کہ آلہ کیسے کام کرتا ہے, اور اس کے الارم کا "
                  "مطلب کیا ہے. یہ 5S کے معیار سکھاتا ہے, اور TPM کے لیے مشین کی بنیادی دیکھ بھال. یہ روٹ "
                  "کاز تجزیے کے سبق بانٹتا ہے. روی کی ٹیم نے نیا فکسچر لگایا. ان کے OPL نے سکھایا کہ اسے "
                  "کیسے لوڈ کریں, اور سرخ بتی کا مطلب کیا ہے. مگر OPL کو درست کیسے رکھیں?",
    },
    {
        "key": "p12", "num": 12, "title": "Control and Revisions",
        "points": [("Number, owner, approver", "اسے الگ نمبر"),
                   ("Linked to the SOP it supports", "اسے اس SOP سے جوڑیں"),
                   ("Reviewed whenever anything changes", "جب بھی پروڈکٹ, پروسیس یا معیار بدلے"),
                   ("Old copies removed from the line", "اور پرانی کاپیاں")],
        "example": "When the connector supplier changed, Ravi revised the lesson and pulled every old copy.",
        "example_cue": "جب روی کا کنیکٹر سپلائر",
        "script": "OPL ایک کنٹرولڈ دستاویز ہے, چاہے مختصر ہو. اسے الگ نمبر, مالک اور منظور کرنے والا دیں. "
                  "اسے اس SOP سے جوڑیں جس کی یہ مدد کرتا ہے. جب بھی پروڈکٹ, پروسیس یا معیار بدلے, اس کا "
                  "جائزہ لیں. اور پرانی کاپیاں لائن سے ہٹا دیں. جب روی کا کنیکٹر سپلائر بدلا, انہوں نے سبق "
                  "اپ ڈیٹ کیا, اور ہر پرانی کاپی ہٹا دی. سنہری اصول یہ ہے. OPL کبھی آپ کے موجودہ معیار سے "
                  "نہ ٹکرائے. تو کیا یہ کام آیا?",
    },
    {
        "key": "p13", "num": 13, "title": "Measuring Effectiveness",
        "points": [("Changed behavior is the result", "بدلا ہوا رویہ نتیجہ ہے"),
                   ("Check knowledge with questions", "تو چند سوالوں سے معلومات جانچیں"),
                   ("Watch the method days later", "پھر کچھ دن بعد"),
                   ("Track the targeted defect", "اور جس نقص کو نشانہ بنایا تھا")],
        "example": "Night shift: 14 cracked connectors a week → 1 a week, six weeks after the lesson.",
        "example_cue": "روی کی رات کی شفٹ ہفتے میں چودہ کنیکٹر توڑتی تھی",
        "script": "اصل امتحان یہ ہے. ٹریننگ مکمل ہونا نتیجہ نہیں. بدلا ہوا رویہ نتیجہ ہے. تو چند سوالوں سے "
                  "معلومات جانچیں. پھر کچھ دن بعد Gemba پر طریقہ دیکھیں. اور جس نقص کو نشانہ بنایا تھا اسے "
                  "ٹریک کریں. روی کی رات کی شفٹ ہفتے میں چودہ کنیکٹر توڑتی تھی. سبق کے چھ ہفتے بعد, صرف "
                  "ایک. اگر مسئلہ جاری رہے تو صرف دوبارہ ٹریننگ نہ دیں. معیار اور پروسیس کو بھی دیکھیں. کن "
                  "غلطیوں سے بچنا چاہیے?",
    },
    {
        "key": "p14", "num": 14, "title": "Common Mistakes",
        "points": [("Too much content → split it", "بہت زیادہ مواد"),
                   ("Text only → add real photos", "صرف متن"),
                   ("Signature only → demonstrate and observe", "صرف دستخط سے ٹریننگ"),
                   ("Old version on the wall → revision control", "پرانا ورژن")],
        "example": "Ravi's first draft covered four topics. He split it into four lessons.",
        "example_cue": "روی کے پہلے مسودے",
        "script": "چند عام غلطیوں سے بچیں. ایک صفحے پر بہت زیادہ مواد? تقسیم کریں. صرف متن, کوئی تصویر "
                  "نہیں? اصل تصویریں لگائیں. صرف دستخط سے ٹریننگ? دکھائیں, پوچھیں اور دیکھیں. پرانا ورژن "
                  "ابھی دیوار پر? ریویژن کنٹرول رکھیں. کام آنے کی جانچ نہیں? نقص کو ٹریک کریں. اور OPL سے "
                  "کبھی کسی پر الزام نہ لگائیں. روی کے پہلے مسودے میں چار موضوع تھے. انہوں نے اسے چار سبقوں "
                  "میں بانٹ دیا. اپنے سبق شروع کرنے کو تیار ہیں?",
    },
    {
        "key": "p15", "num": 15, "title": "Roadmap & Creator Checklist",
        "points": [("Plan template, numbering, approval", "اپنا ٹیمپلیٹ"),
                   ("Pilot on the biggest defects or risks", "چند سبق آزمائیں"),
                   ("Train the trainers, use at the gemba", "سپروائزرز اور ماہر آپریٹرز"),
                   ("Measure the effect, build a library", "اثر ناپیں")],
        "example": "Before release, ask: Is it correct? Is the point obvious?",
        "example_cue": "کوئی بھی سبق جاری کرنے سے پہلے",
        "script": "سادہ مرحلوں میں شروع کریں. اپنا ٹیمپلیٹ, نمبرنگ اور منظوری کا طریقہ طے کریں. سب سے بڑے "
                  "نقائص یا سیفٹی خطروں پر چند سبق آزمائیں. سپروائزرز اور ماہر آپریٹرز کو سکھانے کی ٹریننگ "
                  "دیں. پھر انہیں شفٹ میٹنگز اور Gemba پر استعمال کریں. اثر ناپیں, اور کنٹرولڈ لائبریری "
                  "بنائیں. کوئی بھی سبق جاری کرنے سے پہلے خود سے پوچھیں. کیا یہ درست ہے? کیا بات صاف ہے? "
                  "ایک بات اچھی طرح سکھائیں, اور اسے تازہ رکھیں.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "One thing", "icon": "check"}, {"label": "Minutes to learn", "icon": "clock"},
        {"label": "Visual", "icon": "camera"}, {"label": "At the workplace", "icon": "wrench"}]},
    "p02": {"type": "versus", "items": [
        {"label": "Replacing the SOP", "sub": "or cramming a big topic", "icon": "cross", "with": 0},
        {"label": "Beside the SOP", "sub": "Points to the exact step", "icon": "clipboard", "with": 2}]},
    "p03": {"type": "compare", "before": {"label": "Night shift", "value": 14}, "after": {"label": "Day shift", "value": 2},
            "unit": "cracked connectors a week", "note": "Same SOP, different know-how", "with": "example"},
    "p04": {"type": "icons", "items": [
        {"label": "Basic knowledge", "icon": "chip", "with": 0}, {"label": "Problem", "icon": "warning", "with": 1},
        {"label": "Improvement", "icon": "chartUp", "with": 2}, {"label": "Safety", "icon": "shield", "with": 3},
        {"label": "Quality", "icon": "check", "with": 3}, {"label": "Maintenance", "icon": "wrench", "with": 3}]},
    "p05": {"type": "icons", "items": [
        {"label": "Repeat defect solved", "icon": "check"}, {"label": "New product or jig", "icon": "box"},
        {"label": "Misunderstood step", "icon": "search"}, {"label": "Near miss, or a trick", "icon": "warning"}]},
    "p06": {"type": "doc", "items": [
        {"label": "OPL-012 · Connector insertion · Rev B", "icon": "label", "with": 0},
        {"label": "Key point: push until it clicks", "icon": "key", "with": 1},
        {"label": "", "icon": "goodbad", "with": 2},
        {"label": "Caution: never force it", "icon": "warning", "with": 2},
        {"label": "Owner · approved · trained", "icon": "person", "with": 3}]},
    "p07": {"type": "flow", "items": [
        {"label": "One learning objective", "icon": "search"},
        {"label": "Go to the gemba", "sub": "Verify the standard", "icon": "walk"},
        {"label": "Simple words, real photos", "icon": "camera"},
        {"label": "Check, then approve", "icon": "check", "tone": "good"}]},
    "p08": {"type": "icons", "items": [
        {"label": "Real photos, arrows", "icon": "camera", "with": 0},
        {"label": "Good and bad side by side", "icon": "shape", "with": 1},
        {"label": "Large text, space", "icon": "label", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Color only", "sub": "Not everyone sees it", "icon": "warning"},
            {"label": "Tick, cross + words", "sub": "Good / not good", "icon": "check"}]}},
    "p09": {"type": "flow", "items": [
        {"label": "Explain why it matters", "icon": "person"},
        {"label": "Show, demonstrate, compare", "icon": "camera"},
        {"label": "Ask, then let them try", "icon": "hand"},
        {"label": "A signature proves nothing", "icon": "cross", "tone": "bad"}]},
    "p10": {"type": "flow", "items": [
        {"label": "Boards", "sub": "AOI false call vs real defect", "icon": "chip"},
        {"label": "Assembly", "sub": "Screw sequence, connector locking", "icon": "screw"},
        {"label": "Test", "sub": "Firmware version check", "icon": "test"},
        {"label": "Packing", "sub": "Label and accessories", "icon": "label"}]},
    "p11": {"type": "icons", "items": [
        {"label": "Kaizen", "icon": "chartUp"}, {"label": "Poka Yoke", "icon": "key"},
        {"label": "5S + TPM", "icon": "tray"}, {"label": "Root cause", "icon": "search"}]},
    "p12": {"type": "flow", "items": [
        {"label": "Number, owner, approver", "icon": "label"},
        {"label": "Linked to its SOP", "icon": "clipboard"},
        {"label": "Reviewed on every change", "icon": "sequence"},
        {"label": "Old copies removed", "icon": "trash", "tone": "good"}]},
    "p13": {"type": "icons", "items": [
        {"label": "Changed behavior", "icon": "person", "with": 0},
        {"label": "A few questions", "icon": "search", "with": 1},
        {"label": "Watch, days later", "icon": "clock", "with": 2}],
        "then": {"type": "compare", "before": {"label": "Before", "value": 14}, "after": {"label": "6 weeks after", "value": 1},
                 "unit": "cracked connectors a week, night shift", "note": "The lesson changed behavior", "with": "example"}},
    "p14": {"type": "icons", "items": [
        {"label": "Too much?", "sub": "Split it", "icon": "stack"},
        {"label": "Text only?", "sub": "Add real photos", "icon": "camera"},
        {"label": "Signature only?", "sub": "Observe the work", "icon": "hand"},
        {"label": "Old version?", "sub": "Revision control", "icon": "sequence"}]},
    "p15": {"type": "steps", "items": [
        {"label": "Template + numbering", "with": 0}, {"label": "Pilot on big defects", "with": 1},
        {"label": "Train the trainers", "with": 2}, {"label": "Use at the gemba", "with": 2},
        {"label": "Measure the effect", "with": 3}, {"label": "Build a library", "with": 3}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "A draft OPL covers connector insertion, screw torque, label checks and ESD on one page. "
                    "What's the problem?",
        "options": ["It needs more text", "It has too many points — split it into separate OPLs",
                    "It should be in color only"],
        "correct": 1,
        "explanation": "An OPL teaches ONE point. Four topics on one page dilute the message — make four focused "
                       "OPLs instead.",
        "q_script": "فوری جانچ. ایک مسودہ سبق میں کنیکٹر لگانا, پیچ کا ٹارک, لیبل چیک اور ESD, سب ایک صفحے پر "
                    "ہیں. مسئلہ کیا ہے? چند سیکنڈ سوچیں.",
        "a_script": "اس میں بہت زیادہ باتیں ہیں. One Point Lesson ایک بات سکھاتا ہے. اسے چار الگ سبقوں میں "
                    "بانٹیں.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "Everyone signed the OPL two weeks ago, but the same defect is back. What should the "
                    "supervisor do FIRST?",
        "options": ["Make everyone sign it again", "Observe the work and check the standard, method and lesson",
                    "Blame the operators who signed", "Remove the OPL from the line"],
        "correct": 1,
        "explanation": "Signatures don't prove learning. Go and observe: is the method followed, is the standard "
                       "right, is the OPL clear? Then fix the cause.",
        "q_script": "ایک اور, اور یہ ایک صورتحال ہے. دو ہفتے پہلے سب نے سبق پر دستخط کیے, مگر وہی نقص واپس آ "
                    "گیا. سپروائزر پہلے کیا کرے? سوچیں.",
        "a_script": "جا کر کام دیکھیں. طریقہ, معیار اور خود سبق جانچیں. دستخط سیکھنا ثابت نہیں کرتا, تو اصل "
                    "وجہ ڈھونڈیں.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
