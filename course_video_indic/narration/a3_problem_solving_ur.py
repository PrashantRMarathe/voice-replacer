"""a3_problem_solving in Urdu, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Urdu neural female voice (ur-PK-UzmaNeural).

  bash tools/build_hindi.sh a3_problem_solving_ur --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "a3_ur"
NAME = "a3_problem_solving_ur"
LANG = "ur"
VOICE = "ur-PK-UzmaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Urdu script for the voice. Longest first.
SPOKEN = {
    "Burn Down Chart": "برن ڈاؤن چارٹ",
    "Five Whys": "فائیو وائیز",
    "Ishikawa": "اشیکاوا",
    "Genbutsu": "گینبوتسو",
    "Genjitsu": "گینجتسو",
    "Pareto": "پیریٹو",
    "Gemba": "گیمبا",
    "PDCA": "پی ڈی سی اے",
    "MES": "ایم ای ایس",
    "SOP": "ایس او پی",
    "A3": "اے تھری",
    "3G": "تھری جی",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "چار ہفتوں میں پانچ سو چھہتر سرور اپنے پہلے بوٹ ٹیسٹ میں فیل ہوئے. پہلا حل کیا آیا? دو "
    "اور انسپکٹر رکھ لیں. جانی پہچانی بات ہے نا? اس سبق میں آپ A3 پرابلم سالونگ سیکھیں گے. آپ "
    "دیکھیں گے کہ پورے مسئلے کی کہانی ایک صفحے پر کیسے بتائیں, اصل فرق سے لے کر ثابت شدہ حل "
    "تک. ہم سرور اسمبلی لائن کے ٹیسٹ انجینئر کارتک کو دیکھیں گے, جو اپنا پہلا A3 لکھ رہے ہیں."
)
OUTRO_SCRIPT = (
    "تو, تین باتیں یاد رکھیں. ناپے جا سکنے والے فرق سے شروع کریں, وجہ یا حل سے کبھی نہیں. جا "
    "کر دیکھیں, اور ہر وجہ ثبوت سے ثابت کریں. اور صرف وہی اسٹینڈرڈ بنائیں جو پائلٹ نے واقعی "
    "ثابت کیا. اس ہفتے کا آپ کا کام. ایک بار بار آنے والا مسئلہ چنیں, اور اس کی پرابلم "
    "اسٹیٹمنٹ ایک A3 شیٹ پر لکھیں. سبق مکمل کرنے پر مبارکباد. آگے آپ Burn Down Chart سیکھیں "
    "گے, یعنی وقت کے مقابلے کام کی نگرانی."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What an A3 Is",
        "points": [("Named after the A3 paper size", "A3 کا نام"),
                   ("The whole problem story on one page", "یہ پورے مسئلے کی کہانی"),
                   ("Define, find causes, test, sustain", "آپ مسئلہ واضح کرتے ہیں"),
                   ("Visual, and built as a team", "یہ تصویری ہوتا ہے")],
        "example": "Karthik's report said “operators are careless”. His manager handed back one blank A3 "
                   "sheet.",
        "example_cue": "ان کی رپورٹ میں",
        "script": "A3 کا نام ایک کاغذ کے سائز پر رکھا گیا ہے. یہ پورے مسئلے کی کہانی ایک صفحے پر بتاتا ہے. "
                  "آپ مسئلہ واضح کرتے ہیں, اصل وجوہات ڈھونڈتے ہیں, حل آزماتے ہیں اور نتیجے قائم رکھتے ہیں. "
                  "یہ تصویری ہوتا ہے, اور ٹیم مل کر بناتی ہے. کارتک کا پہلا A3 ایسے ہوا. ان کی رپورٹ میں "
                  "لکھا تھا کہ آپریٹر لاپرواہ ہیں. مینیجر نے رپورٹ واپس کر دی, ساتھ ایک خالی A3 شیٹ. تو اصل "
                  "میں مسئلہ کسے کہتے ہیں?",
    },
    {
        "key": "p02", "num": 2, "title": "Problems Are Gaps",
        "points": [("A problem is a measurable gap", "مسئلہ ایک فرق ہے"),
                   ("Don't jump from complaint to solution", "A3 آپ کو شکایت سے"),
                   ("A gap can be measured and investigated", "فرق کو ناپا جا سکتا ہے")],
        "example": "“Operators are careless” is blame. “Boot failures rose to 4.8%” is a gap.",
        "example_cue": "دو جملے دیکھیں",
        "script": "اہم بات یہ ہے. مسئلہ ایک فرق ہے, جو ہو رہا ہے اور جو اسٹینڈرڈ چاہیے, ان کے درمیان. A3 آپ "
                  "کو شکایت سے سیدھا حل پر کودنے سے روکتا ہے. دو جملے دیکھیں. آپریٹر لاپرواہ ہیں, یہ الزام "
                  "ہے. بوٹ فیلیئر بڑھ کر چار اعشاریہ آٹھ فیصد ہو گئے. یہ فرق ہے. فرق کو ناپا جا سکتا ہے. اس "
                  "کی چھان بین بھی ہو سکتی ہے. آپ کے فلور پر زیادہ کون سا جملہ سنائی دیتا ہے?",
    },
    {
        "key": "p03", "num": 3, "title": "Where A3 Fits: PDCA",
        "points": [("Problems that keep coming back", "ان مسئلوں کے لیے"),
                   ("Problems teams must solve together", "یہ تب سب سے کارآمد ہے"),
                   ("Built on Plan · Do · Check · Act", "اس کی بنیاد PDCA ہے")],
        "example": "Karthik's boot failures: repeated, costly and cross-functional.",
        "example_cue": "کارتک کے بوٹ فیلیئر",
        "script": "A3 کہاں کام آتا ہے? ان مسئلوں کے لیے جو بار بار لوٹ آتے ہیں. بار بار کی خرابیاں, ڈاؤن "
                  "ٹائم, کمی اور پوری نہ ہونے والی پیداوار اچھی مثالیں ہیں. یہ تب سب سے کارآمد ہے جب "
                  "پروڈکشن, کوالٹی اور انجینئرنگ کو مل کر کچھ حل کرنا ہو. اور اس کی بنیاد PDCA ہے. آپ پلان "
                  "کرتے ہیں, پھر چھوٹا پائلٹ کرتے ہیں. نتیجے ٹارگٹ سے ملاتے ہیں. پھر قدم اٹھاتے ہیں, "
                  "اسٹینڈرڈ بنا کر یا دوبارہ سوچ کر. کارتک کے بوٹ فیلیئر بالکل اس میں فٹ ہیں. تو آپ کی شیٹ "
                  "پر کیا آتا ہے?",
    },
    {
        "key": "p04", "num": 4, "title": "Anatomy of an A3",
        "points": [("Left: background, current condition, target", "بائیں طرف"),
                   ("Root-cause analysis: why the gap exists", "روٹ کاز اینالیسس بتاتا ہے"),
                   ("Right: countermeasures, plan, follow-up", "دائیں طرف"),
                   ("Each panel answers one question", "ہر خانہ ایک سوال")],
        "example": "Karthik's sheet: seven panels, one page, read left to right.",
        "example_cue": "کارتک کی شیٹ میں",
        "script": "شیٹ کا تصور کریں. بائیں طرف اب تک کی کہانی ہے. بیک گراؤنڈ بتاتا ہے کہ یہ ابھی کیوں اہم "
                  "ہے. موجودہ حالت دکھاتی ہے کہ اصل میں کیا ہو رہا ہے. ٹارگٹ بتاتا ہے کہ کیا نتیجہ, کب تک. "
                  "روٹ کاز اینالیسس بتاتا ہے کہ فرق کیوں ہے. دائیں طرف عمل ہے, کاؤنٹر میژرز, پلان اور فالو "
                  "اپ. ہر خانہ ایک سوال کا جواب دیتا ہے. کارتک کی شیٹ میں سات خانے ہیں, بائیں سے دائیں "
                  "پڑھیں. کیا آپ ہر خانے کے پیچھے کا سوال بتا سکتے ہیں?",
    },
    {
        "key": "p05", "num": 5, "title": "The Problem Statement",
        "points": [("Name the gap, never a cause", "فرق کا نام لیتی ہے"),
                   ("Line · product · period · measure", "لائن, پروڈکٹ"),
                   ("Clear denominator, same definitions", "ایک واضح ڈینومینیٹر"),
                   ("No blame, no solution", "نہ کوئی الزام")],
        "example": "Line 2, last month: 4.8% of 12,000 servers failed first boot test, vs a 1.5% reference.",
        "example_cue": "کارتک کا جملہ یہ ہے",
        "script": "اب, سب سے مشکل خانہ. اچھی پرابلم اسٹیٹمنٹ فرق کا نام لیتی ہے, مگر کبھی وجہ کا دعویٰ نہیں "
                  "کرتی. لائن, پروڈکٹ, مدت اور پیمانہ بتائیں. ایک واضح ڈینومینیٹر اور ایک جیسی تعریفیں "
                  "رکھیں. کارتک کا جملہ یہ ہے. پچھلے مہینے لائن دو پر پہلے بوٹ ٹیسٹ کے فیلیئر اوسطاً چار "
                  "اعشاریہ آٹھ فیصد رہے. ریفرنس ایک اعشاریہ پانچ تھا, بارہ ہزار سرورز پر. دیکھا کیا نہیں "
                  "ہے? نہ کوئی الزام, نہ کوئی حل.",
    },
    {
        "key": "p06", "num": 6, "title": "Go and See: the 3G",
        "points": [("Gemba: the real place", "Gemba یعنی اصل جگہ"),
                   ("Genbutsu: the real things", "Genbutsu یعنی"),
                   ("Genjitsu: the real facts", "Genjitsu یعنی")],
        "example": "7 of 10 failed servers at the bench: a memory module sitting slightly raised.",
        "example_cue": "کارتک نے دس",
        "script": "اسپریڈ شیٹ کھولنے سے پہلے جا کر دیکھیں. لین اسے 3G کہتا ہے. Gemba یعنی اصل جگہ, تو آپ "
                  "ٹیسٹ اسٹیشن پر کھڑے ہوتے ہیں. Genbutsu یعنی اصل چیزیں, جیسے فیل سرور, فکسچر اور ٹیسٹ "
                  "لاگ. Genjitsu یعنی اصل حقائق, جو آپ خود چیک کرتے ہیں. کارتک نے دس فیل سرور بینچ پر رکھے. "
                  "سات میں ایک میموری ماڈیول تھوڑا اٹھا ہوا تھا. کیا کوئی رپورٹ انہیں یہ دکھا پاتی?",
    },
    {
        "key": "p07", "num": 7, "title": "Data You Can Trust",
        "points": [("One clear definition", "واضح تعریف سے شروع ہوتا ہے"),
                   ("Count unique units: retests can't hide failures", "الگ الگ کیوں?"),
                   ("Check timestamps, serials, calibration", "کیا ٹائم اسٹیمپ درست ہیں"),
                   ("Line log matches the MES", "کیا لائن لاگ")],
        "example": "First-pass failure rate = unique servers failing their first valid test ÷ unique servers "
                   "tested.",
        "example_cue": "فرسٹ پاس فیلیئر ریٹ یعنی",
        "script": "اچھا ڈیٹا واضح تعریف سے شروع ہوتا ہے. کارتک کا اصول سادہ تھا. فرسٹ پاس فیلیئر ریٹ یعنی "
                  "پہلے درست ٹیسٹ میں فیل ہونے والے الگ الگ سرور, تقسیم ٹیسٹ ہونے والے الگ الگ سرور. الگ "
                  "الگ کیوں? کیونکہ دوبارہ ٹیسٹ فیلیئر چھپا سکتے ہیں, یا ایک سرور دو بار گن سکتے ہیں. پھر "
                  "خود ڈیٹا چیک کریں. کیا ٹائم اسٹیمپ درست ہیں, اور ہر سیریل نمبر الگ ہے? کیا ٹیسٹر "
                  "کیلیبریٹڈ ہے? کیا لائن لاگ MES سے ملتا ہے? تب ہی اپنے چارٹ پر بھروسہ کریں.",
    },
    {
        "key": "p08", "num": 8, "title": "Seeing the Gap",
        "points": [("Weekly trend: rising every week", "ہفتہ وار رجحان ہر ہفتے بڑھا"),
                   ("About 400 extra failures", "یعنی تقریباً چار سو"),
                   ("Pareto: sort failures by mode", "پھر Pareto چارٹ")],
        "example": "Memory not detected: 288 of 576 failures, half of the total.",
        "example_cue": "میموری نظر نہ آنا",
        "script": "تو چارٹ نے کیا دکھایا? کارتک کا ہفتہ وار رجحان ہر ہفتے بڑھا. چوتھے ہفتے تک یہ ساڑھے پانچ "
                  "فیصد ہو گیا. ریفرنس ریٹ پر تقریباً ایک سو اسی فیلیئر ہونے چاہیے تھے. ان کے پانچ سو چھہتر "
                  "تھے. یعنی تقریباً چار سو زیادہ. پھر Pareto چارٹ نے انہیں فیلیئر کی قسم کے حساب سے بانٹا. "
                  "میموری نظر نہ آنا آدھے تھے. فرق واضح ہے, مگر یہ وجہ ثابت نہیں کرتا. آپ کہاں سے شروع کریں "
                  "گے?",
    },
    {
        "key": "p09", "num": 9, "title": "Target & Scope",
        "points": [("Target: 2% or less within 6 weeks", "کارتک کا ٹارگٹ واضح تھا"),
                   ("Guardrails: test time, retests, escapes", "ساتھ حفاظتی پیمانے بھی رکھیں"),
                   ("Scope: what's in, what's out", "پھر دائرہ طے کریں")],
        "example": "Out of scope: loosening the test limits to look better.",
        "example_cue": "ٹیسٹ کی حدیں ڈھیلی کرنا",
        "script": "اب ایسا ٹارگٹ رکھیں جو واقعی ٹیسٹ ہو سکے. کارتک کا ٹارگٹ واضح تھا. لائن دو پر پہلے بوٹ "
                  "ٹیسٹ کے فیلیئر چھ ہفتوں میں دو فیصد یا کم کریں. ساتھ حفاظتی پیمانے بھی رکھیں, جیسے ٹیسٹ "
                  "ٹائم, ری ٹیسٹ ریٹ اور باہر نکلی خرابیاں. یہ یقینی بناتے ہیں کہ آپ دھوکے سے نہ جیتیں. پھر "
                  "دائرہ طے کریں. لائن دو کے میموری فیلیئر شامل ہیں. ٹیسٹ کی حدیں ڈھیلی کرنا شامل نہیں. کیا "
                  "آپ دیکھ سکتے ہیں یہ کیوں اہم ہے?",
    },
    {
        "key": "p10", "num": 10, "title": "Exploring Causes: Ishikawa",
        "points": [("Think broadly first", "کھل کر سوچیں"),
                   ("Six M's: people, machine, method…", "یہ ممکنہ وجوہات کو"),
                   ("Every branch is a guess until checked", "ہر شاخ تب تک")],
        "example": "Is insertion trained? Has the chassis changed? Does latching vary by lot?",
        "example_cue": "کارتک کی ٹیم نے",
        "script": "اب, فرق کیوں ہے? پہلے Ishikawa ڈایاگرام سے کھل کر سوچیں. یہ ممکنہ وجوہات کو چھ ایم میں "
                  "بانٹتا ہے. لوگ, مشین, طریقہ, میٹیریل, پیمائش اور ماحول. کارتک کی ٹیم نے ہر ایک میں سوال "
                  "پوچھے. کیا لگانے کے طریقے کی ٹریننگ ہوئی ہے? کیا چیسس بدلا ہے? کیا ماڈیول کی لیچنگ لاٹ "
                  "کے حساب سے بدلتی ہے? مگر دھیان رکھیں. ہر شاخ تب تک صرف اندازہ ہے جب تک آپ چیک نہ کریں. "
                  "تو اسے محدود کیسے کریں?",
    },
    {
        "key": "p11", "num": 11, "title": "Root Cause: Five Whys",
        "points": [("Ask why, step by step", "Five Whys سے گہرائی میں جائیں"),
                   ("End at a process cause you can fix", "یہ پراسیس کی وجہ ہے"),
                   ("A chain isn't proof: test it", "مگر زنجیر")],
        "example": "Root cause: work instructions weren't reviewed when the chassis changed.",
        "example_cue": "چیسس بدلنے پر ورک انسٹرکشنز",
        "script": "پھر Five Whys سے گہرائی میں جائیں. سرور بوٹ ٹیسٹ میں کیوں فیل ہوئے? میموری ماڈیول پوری "
                  "طرح نہیں بیٹھا تھا. کیوں? ماڈیول پورا نیچے جانے سے پہلے لیچ بند ہو گیا. کیوں? نئے چیسس "
                  "میں سیدھا دبانے کی جگہ کم تھی. طریقہ کیوں نہیں بدلا گیا? چیسس بدلنے پر ورک انسٹرکشنز "
                  "ریویو نہیں ہوئیں. یہ پراسیس کی وجہ ہے جسے آپ ٹھیک کر سکتے ہیں. مگر زنجیر ثبوت نہیں. "
                  "کارتک نے ماڈیول ترچھے دبائے, اور خرابی ہر بار آئی.",
    },
    {
        "key": "p12", "num": 12, "title": "Countermeasures & Containment",
        "points": [("Break the verified cause", "وجہ کو توڑیں"),
                   ("Judge: effect, risk, cost, sustain", "ہر ایک کو اثر"),
                   ("Contain now, fix for good", "اس دوران, روک تھام کریں")],
        "example": "Insertion guide · latch check · work-instruction review on every chassis change",
        "example_cue": "کارتک کی ٹیم نے تین چنے",
        "script": "اب ایسے کاؤنٹر میژرز چنیں جو وجہ کو توڑیں. کارتک کی ٹیم نے تین چنے. ایک انسرشن گائیڈ جو "
                  "ماڈیول سیدھا رکھے. سرور کے اسٹیشن چھوڑنے سے پہلے لیچ چیک. اور ہر چیسس تبدیلی پر ورک "
                  "انسٹرکشن ریویو. ہر ایک کو اثر, رسک, لاگت اور قائم رکھنے کی آسانی پر پرکھیں. اس دوران, "
                  "روک تھام کریں. مشکوک سرور روک کر دوبارہ چیک کیے گئے. روک تھام کسٹمر کو بچاتی ہے, مگر یہ "
                  "حل نہیں.",
    },
    {
        "key": "p13", "num": 13, "title": "Plan & Owners",
        "points": [("One owner, a due date, evidence", "آپ کا پلان ہر کام کا ایک مالک"),
                   ("Weeks 1–2: confirm cause, pilot", "ٹیسٹ انجینئرنگ پہلے ہفتے میں"),
                   ("Weeks 3–4: update SOP, train every shift", "مینٹیننس اور پروڈکشن"),
                   ("Weeks 5–6: verify the results", "کوالٹی پانچویں")],
        "example": "Stuck? Escalate with the exact blocker and the decision you need.",
        "example_cue": "اٹک گئے?",
        "script": "جس کام کا کوئی مالک نہ ہو, وہ کم ہی ہوتا ہے. اس لیے آپ کا پلان ہر کام کا ایک مالک, آخری "
                  "تاریخ اور ثبوت بتاتا ہے. ٹیسٹ انجینئرنگ پہلے ہفتے میں وجہ کی تصدیق کرتی ہے. پراسیس "
                  "انجینئرنگ دوسرے ہفتے میں انسرشن گائیڈ کا پائلٹ کرتی ہے. مینٹیننس اور پروڈکشن چوتھے ہفتے "
                  "تک SOP اپڈیٹ کر کے ہر شفٹ کو ٹریننگ دیتے ہیں. کوالٹی پانچویں اور چھٹے ہفتے میں نتیجے چیک "
                  "کرتی ہے. اٹک گئے? اصل رکاوٹ بتا کر اوپر لے جائیں. تو کیسے پتا چلے کہ کام بنا?",
    },
    {
        "key": "p14", "num": 14, "title": "Pilot & Check",
        "points": [("Same product mix as the baseline", "بیس لائن جیسے ہی پروڈکٹ مکس"),
                   ("4.8% down to 1.6%: target met", "فیلیئر گر کر"),
                   ("Guardrails checked too", "انہوں نے حفاظتی پیمانے بھی"),
                   ("Missed? Revisit the cause, not the target", "اگر نہ رہتا")],
        "example": "Pilot: 48 failures in 3,000 servers = 1.6%.",
        "example_cue": "کارتک نے اسے",
        "script": "پائلٹ ایک تجربہ ہے, اعلان نہیں. کارتک نے اسے تین ہزار سرورز پر چلایا, بیس لائن جیسے ہی "
                  "پروڈکٹ مکس کے ساتھ. فیلیئر گر کر ایک اعشاریہ چھ فیصد ہو گئے. ٹارگٹ پورا. مگر انہوں نے "
                  "حفاظتی پیمانے بھی چیک کیے. ٹیسٹ ٹائم برقرار رہا, اور کوئی اور فیلیئر نہیں بڑھا. کیا ہر "
                  "شفٹ پر یہی رہا? ہاں. اگر نہ رہتا, تو آپ وجہ دوبارہ دیکھتے, ٹارگٹ چپکے سے کبھی نہ بدلتے.",
    },
    {
        "key": "p15", "num": 15, "title": "Sustain & Your 30-Day A3",
        "points": [("Update SOP, checklist, training", "SOP, چیک لسٹ"),
                   ("Shift-start check; review at 30/60/90 days", "ہر شفٹ کے شروع میں لیچ چیک"),
                   ("Copy only to lines that truly match", "دوسری لائنوں پر"),
                   ("Your own A3 in 30 days", "اب آپ کی باری")],
        "example": "Days 1–5: one real problem, baseline at the gemba. Day 20: causes and pilot. Day 30: "
                   "present your A3.",
        "example_cue": "پہلے پانچ دن میں",
        "script": "آخر میں, نئے طریقے کو معمول بنائیں. SOP, چیک لسٹ اور ٹریننگ اپڈیٹ کریں. ہر شفٹ کے شروع "
                  "میں لیچ چیک رکھیں, اور تیس, ساٹھ اور نوے دن پر رجحان دیکھیں. دوسری لائنوں پر تب ہی "
                  "لگائیں جب پکا ہو کہ وہ واقعی ملتی ہیں. اب آپ کی باری. پہلے پانچ دن میں ایک اصل مسئلہ "
                  "چنیں اور Gemba پر اس کی بیس لائن چیک کریں. بیسویں دن تک وجوہات کی تصدیق کریں اور پائلٹ "
                  "چلائیں. تیسویں دن تک اپنا A3 پیش کریں.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "A3 paper size", "icon": "label", "with": 0},
        {"label": "One-page story", "icon": "clipboard", "with": 1},
        {"label": "Causes, tests, results", "icon": "search", "with": 2},
        {"label": "Built as a team", "icon": "person", "with": 3}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "“Operators are careless”", "sub": "Karthik's first report", "icon": "cross", "tone": "bad", "with": "example"},
            {"label": "One blank A3 sheet", "sub": "His manager's answer", "icon": "clipboard", "tone": "good", "with": "example"}]}},
    "p02": {"type": "versus", "items": [
        {"label": "Blame", "sub": "“Operators are careless”", "icon": "person", "tone": "bad", "with": "example"},
        {"label": "Gap", "sub": "Boot failures up to 4.8%", "icon": "chartUp", "tone": "good", "with": "example"}]},
    "p03": {"type": "icons", "items": [
        {"label": "Repeated defects", "icon": "warning", "with": 0},
        {"label": "Downtime, shortages", "icon": "clock", "with": 0},
        {"label": "Cross-functional", "icon": "person", "with": 1}],
        "then": {"type": "flow", "with": 2, "items": [
            {"label": "Plan", "icon": "clipboard", "with": 2},
            {"label": "Do", "sub": "Small pilot", "icon": "wrench", "with": 2},
            {"label": "Check", "sub": "Against target", "icon": "search", "with": 2},
            {"label": "Act", "sub": "Standardize", "icon": "check", "tone": "good", "with": 2}]}},
    "p04": {"type": "doc", "items": [
        {"label": "Background · why now", "icon": "label", "with": 0},
        {"label": "Current condition · target", "icon": "chartUp", "with": 0},
        {"label": "Root cause · why the gap", "icon": "search", "with": 1},
        {"label": "Countermeasures · plan", "icon": "wrench", "with": 2},
        {"label": "Follow-up · did it work?", "icon": "check", "with": 2}]},
    "p05": {"type": "versus", "items": [
        {"label": "Weak", "sub": "“Quality is poor everywhere”", "icon": "cross", "tone": "bad", "with": 0},
        {"label": "Precise", "sub": "Line 2 · last month · 4.8% vs 1.5%", "icon": "check", "tone": "good", "with": "example"}]},
    "p06": {"type": "icons", "items": [
        {"label": "Gemba", "sub": "Real place", "icon": "walk", "with": 0},
        {"label": "Genbutsu", "sub": "Real things", "icon": "chip", "with": 1},
        {"label": "Genjitsu", "sub": "Real facts", "icon": "search", "with": 2}],
        "then": {"type": "stat", "value": 7, "suffix": " / 10", "icon": "chip", "label": "failed servers on the bench",
                 "unit": "a memory module sitting slightly raised", "with": "example"}},
    "p07": {"type": "flow", "items": [
        {"label": "Clear definition", "icon": "clipboard", "with": 0},
        {"label": "Unique servers", "icon": "count", "with": 1},
        {"label": "Timestamps, serials", "icon": "barcode", "with": 2},
        {"label": "Log matches MES", "icon": "check", "tone": "good", "with": 3}]},
    "p08": {"type": "bars", "label": "", "note": "First boot-test failures per 1,000 servers, by week", "items": [
        {"label": "W1", "value": 41, "with": 0},
        {"label": "W2", "value": 46, "with": 0},
        {"label": "W3", "value": 50, "with": 0},
        {"label": "W4", "value": 55, "tone": "bad", "with": 0}],
        "then": {"type": "bars", "label": "", "note": "Failure modes: 576 first-pass failures", "with": 2, "items": [
            {"label": "Memory", "value": 288, "tone": "bad", "with": 2},
            {"label": "Fan", "value": 144, "with": 2},
            {"label": "Network", "value": 86, "with": 2},
            {"label": "Other", "value": 58, "with": 2}]}},
    "p09": {"type": "icons", "items": [
        {"label": "Target", "sub": "≤ 2% in 6 weeks", "icon": "pin", "tone": "good", "with": 0},
        {"label": "Guardrails", "sub": "Test time, retests, escapes", "icon": "shield", "with": 1}],
        "then": {"type": "versus", "with": 2, "items": [
            {"label": "Out of scope", "sub": "Loosening test limits", "icon": "cross", "tone": "bad", "with": 2},
            {"label": "In scope", "sub": "Memory failures, Line 2", "icon": "check", "tone": "good", "with": 2}]}},
    "p10": {"type": "icons", "items": [
        {"label": "People", "icon": "person", "with": 1},
        {"label": "Machine", "icon": "gear", "with": 1},
        {"label": "Method", "icon": "clipboard", "with": 1},
        {"label": "Material", "icon": "box", "with": 1},
        {"label": "Measurement", "icon": "scale", "with": 1},
        {"label": "Environment", "icon": "wave", "with": 1}]},
    "p11": {"type": "steps", "items": [
        {"label": "Module not fully seated", "with": 0},
        {"label": "Latch closed too early", "with": 0},
        {"label": "Less room in new chassis", "with": 0},
        {"label": "Instructions not reviewed", "with": "example"}],
        "then": {"type": "stat", "value": 100, "suffix": "%", "icon": "test", "label": "fault reproduced",
                 "unit": "pressing modules at an angle", "with": 2}},
    "p12": {"type": "flow", "items": [
        {"label": "Insertion guide", "icon": "shape", "with": "example"},
        {"label": "Latch check", "icon": "sensor", "with": "example"},
        {"label": "Review on chassis change", "icon": "clipboard", "tone": "good", "with": "example"}],
        "then": {"type": "flow", "with": 2, "items": [
            {"label": "Containment", "sub": "Protects the customer now", "icon": "lock", "with": 2},
            {"label": "Countermeasure", "sub": "Removes the cause for good", "icon": "key", "tone": "good", "with": 2}]}},
    "p13": {"type": "timeline", "items": [
        {"label": "Confirm cause, pilot", "sub": "Weeks 1–2", "icon": "test", "with": 1},
        {"label": "Update SOP, train", "sub": "Weeks 3–4", "icon": "clipboard", "with": 2},
        {"label": "Verify results", "sub": "Weeks 5–6", "icon": "check", "tone": "good", "with": 3}]},
    "p14": {"type": "compare", "before": {"label": "Baseline", "value": 4.8}, "after": {"label": "Pilot", "value": 1.6},
            "decimals": 1, "suffix": "%", "unit": "servers failing first boot test",
            "note": "Target ≤ 2%: met", "with": 1},
    "p15": {"type": "timeline", "items": [
        {"label": "One real problem, baseline", "sub": "Days 1–5", "icon": "walk", "with": "example"},
        {"label": "Causes and pilot", "sub": "By day 20", "icon": "search", "with": "example"},
        {"label": "Present your A3", "sub": "Day 30", "icon": "clipboard", "tone": "good", "with": "example"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "Which is the best A3 problem statement?",
        "options": ["Operators are careless when fitting memory",
                    "Line 2 first boot-test failures averaged 4.8% vs 1.5% over 4 weeks",
                    "We need two more inspectors at test"],
        "correct": 1,
        "explanation": "It names the line, period and measure, with a reference, and claims no cause. The others "
                       "are a blame and a solution.",
        "q_script": "جلدی سے چیک کریں. ان میں سب سے اچھی A3 پرابلم اسٹیٹمنٹ کون سی ہے? چند سیکنڈ لیں.",
        "a_script": "دوسری والی. یہ لائن, مدت اور پیمانہ بتاتی ہے, اور وجہ کا دعویٰ نہیں کرتی. باقی میں ایک "
                    "الزام ہے اور ایک حل.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "Karthik's pilot meets the target, but the retest rate doubles. What should he do?",
        "options": ["Standardize anyway: the target is met",
                    "Investigate the guardrail before standardizing",
                    "Raise the target to 3% to be safe"],
        "correct": 1,
        "explanation": "A guardrail moved, so the change may be hiding failures in retests instead of removing "
                       "them. Understand it before you standardize.",
        "q_script": "ایک اور, اور یہ ایک صورتحال ہے. کارتک کا پائلٹ ٹارگٹ پورا کرتا ہے, مگر ری ٹیسٹ ریٹ دگنا "
                    "ہو جاتا ہے. انہیں کیا کرنا چاہیے? سوچیں.",
        "a_script": "اسٹینڈرڈ بنانے سے پہلے چھان بین کریں. ایک حفاظتی پیمانہ ہل گیا ہے, تو ہو سکتا ہے حل "
                    "فیلیئر ختم نہیں, چھپا رہا ہو.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
