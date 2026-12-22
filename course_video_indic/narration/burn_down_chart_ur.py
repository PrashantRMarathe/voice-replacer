"""burn_down_chart in Urdu, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Urdu neural female voice (ur-PK-UzmaNeural).

  bash tools/build_hindi.sh burn_down_chart_ur --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "bd_ur"
NAME = "burn_down_chart_ur"
LANG = "ur"
VOICE = "ur-PK-UzmaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Urdu script for the voice. Longest first.
SPOKEN = {
    "Cycle Time Study": "سائیکل ٹائم اسٹڈی",
    "Burn Down Chart": "برن ڈاؤن چارٹ",
    "Kaizen": "کائیزن",
    "RF": "آر ایف",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "پچھلے مہینے ٹرک اسّی راؤٹر کم لے کر چلا گیا. جمعہ کی دوپہر تک کسی کو پتا نہ چلا. جانی "
    "پہچانی بات ہے نا? اس سبق میں آپ Burn Down Chart سیکھیں گے. آپ دیکھیں گے کہ باقی کام کو "
    "کیسے ٹریک کریں. آپ دیر کو پانچویں دن نہیں, دوسرے دن پکڑیں گے, اور وقت پر سنبھال لیں گے. "
    "ہم وائی فائی راؤٹر لائن کی پروڈکشن سپروائزر سنیہا کو دیکھیں گے, جو یقینی بناتی ہیں کہ "
    "ایسا پھر کبھی نہ ہو."
)
OUTRO_SCRIPT = (
    "تو تین باتیں یاد رکھیں. پہلے آئیڈیل لائن بنائیں, اور بہتر دکھانے کے لیے کبھی دوبارہ نہ "
    "بنائیں. صرف وہ کام گنیں جو واقعی مکمل اور اچھا ہو. اور جب لائن آئیڈیل سے اوپر جائے, اسی "
    "دن قدم اٹھائیں, مالک کے ساتھ. اس ہفتے آپ کا کام یہ ہے. ڈیڈلائن والا ایک کام چنیں, اور کل "
    "کی شفٹ سے پہلے اس کا برن ڈاؤن چارٹ بنائیں. سبق مکمل کرنے پر شاباش. آگے آپ Cycle Time "
    "Study سیکھیں گے."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What a Burn-Down Shows",
        "points": [("Work left vs time available", "کتنا کام باقی ہے"),
                   ("Up: work remaining. Across: time", "عمودی محور"),
                   ("The line falls toward zero", "لائن نیچے گرنی چاہیے")],
        "example": "Sneha's chart: a whiteboard beside the line, visible to every shift.",
        "example_cue": "سنیہا اپنا چارٹ",
        "script": "بات یہ ہے. برن ڈاؤن چارٹ دکھاتا ہے کہ کتنا کام باقی ہے, آپ کے پاس موجود وقت کے مقابلے "
                  "میں. عمودی محور باقی کام ہے. افقی محور وقت ہے. جیسے جیسے ٹیم کام ختم کرتی ہے, لائن نیچے "
                  "گرنی چاہیے, صفر کی طرف. بس اتنا ہی. سادہ, مگر طاقتور. سنیہا اپنا چارٹ لائن کے پاس وائٹ "
                  "بورڈ پر بناتی ہیں, تاکہ ہر شفٹ دیکھ سکے. تو لین کو اتنا سادہ چارٹ کیوں پسند ہے?",
    },
    {
        "key": "p02", "num": 2, "title": "Why Lean Uses It",
        "points": [("A target becomes a visible path", "ہدف کو ایک نظر آنے والا راستہ"),
                   ("See a gap while it's small", "آپ فرق کو"),
                   ("Focus on the constraint", "اپنے لوگوں کو")],
        "example": "Last month: only a due date. The gap showed up on Friday afternoon.",
        "example_cue": "پچھلے مہینے سنیہا",
        "script": "کیونکہ یہ ہدف کو ایک نظر آنے والا راستہ بنا دیتا ہے. صرف آخری تاریخ کچھ نہیں بتاتی, جب "
                  "تک وہ گزر نہ جائے. برن ڈاؤن ہر دن دکھاتا ہے کہ آپ صحیح راستے پر ہیں یا نہیں. آپ فرق کو "
                  "تب دیکھتے ہیں جب وہ ابھی چھوٹا ہو. اور آپ اپنے لوگوں کو اس ایک رکاوٹ پر لگا سکتے ہیں جو "
                  "کام مکمل ہونے سے روک رہی ہے. پچھلے مہینے سنیہا کے پاس صرف آخری تاریخ تھی. فرق جمعہ کو "
                  "ملا. آپ کے لیے دو اضافی دن کتنے قیمتی ہوتے?",
    },
    {
        "key": "p03", "num": 3, "title": "What It's For",
        "points": [("Remaining work visible to everyone", "باقی کام پوری ٹیم کو دکھاتا ہے"),
                   ("Actual progress vs required pace", "یہ اصل پیش رفت"),
                   ("Catch delays early", "یہ دیر کو جلدی پکڑتا ہے"),
                   ("Recovery backed by facts", "آپ کے ریکوری اقدامات")],
        "example": "The goal: every planned unit reaches zero by the due date.",
        "example_cue": "مقصد سادہ ہے",
        "script": "تو برن ڈاؤن اصل میں آپ کے لیے کیا کرتا ہے? یہ باقی کام پوری ٹیم کو دکھاتا ہے, صرف پلانر "
                  "کو نہیں. یہ اصل پیش رفت کو مطلوبہ رفتار سے ملاتا ہے. یہ دیر کو جلدی پکڑتا ہے, جب "
                  "سنبھالنا ابھی سستا ہو. اور یہ آپ کے ریکوری اقدامات کو احساسات نہیں, حقائق سے سہارا دیتا "
                  "ہے. مقصد سادہ ہے. ہر پلان شدہ یونٹ آخری تاریخ تک صفر پر پہنچے. آئیے دیکھیں چارٹ پر کیا "
                  "ہوتا ہے.",
    },
    {
        "key": "p04", "num": 4, "title": "The Five Elements",
        "points": [("Axes: work remaining, time", "عمودی محور"),
                   ("Ideal line: the pace you need", "آئیڈیل لائن"),
                   ("Actual line: what really happened", "اصل لائن"),
                   ("Gap: actual minus ideal", "فرق دونوں")],
        "example": "Sneha tracks routers still waiting to finish, day by day.",
        "example_cue": "سنیہا روز بہ روز",
        "script": "برن ڈاؤن کے پانچ حصے ہیں. عمودی محور باقی کام ہے, یونٹ, نقائص, اقدامات یا گھنٹوں میں. "
                  "افقی محور وقت ہے, شفٹوں, دنوں یا ہفتوں میں. آئیڈیل لائن مطلوبہ رفتار ہے. اصل لائن وہ ہے "
                  "جو واقعی ہوا. اور فرق دونوں کے بیچ کا فاصلہ ہے. سنیہا روز بہ روز وہ راؤٹر گنتی ہیں جو "
                  "ابھی مکمل ہونے باقی ہیں. آپ اپنی لائن پر کون سا یونٹ گنیں گے?",
    },
    {
        "key": "p05", "num": 5, "title": "Sneha's Challenge",
        "points": [("1,000 routers in work in progress", "ایک ہزار راؤٹر"),
                   ("5 working days to the truck", "ٹرک پانچ ورکنگ دنوں"),
                   ("Remaining = planned − completed", "باقی کام برابر ہے")],
        "example": "Day 0: nothing completed, 1,000 routers remaining.",
        "example_cue": "دن صفر پر",
        "script": "اس مہینے سنیہا کا چیلنج یہ ہے. ایک ہزار راؤٹر ورک اِن پراگریس میں پھنسے ہیں. انہیں ابھی "
                  "فائنل ٹیسٹ اور پیکنگ چاہیے, اور صرف اچھے یونٹ گنے جاتے ہیں. ٹرک پانچ ورکنگ دنوں میں نکلے "
                  "گا. حساب سادہ ہے. باقی کام برابر ہے کُل پلان شدہ کام, منفی اب تک مکمل کام. دن صفر پر کچھ "
                  "نہیں ہوا, تو پورے ایک ہزار باقی ہیں. اندازہ لگائیں, انہیں روز کتنی رفتار چاہیے?",
    },
    {
        "key": "p06", "num": 6, "title": "The Ideal Burn Rate",
        "points": [("Rate = total work ÷ periods", "کُل کام تقسیم"),
                   ("1,000 ÷ 5 = 200 a day", "روز دو سو"),
                   ("Draw it first, never redraw it", "اسے کام شروع ہونے سے پہلے")],
        "example": "Ideal line: 1,000 → 800 → 600 → 400 → 200 → 0",
        "example_cue": "تو ان کی آئیڈیل لائن",
        "script": "آئیڈیل برن ریٹ ہے کُل کام تقسیم موجود مدتیں. سنیہا کے لیے, ایک ہزار راؤٹر پانچ دنوں میں. "
                  "روز دو سو. تو ان کی آئیڈیل لائن پانچ برابر قدموں میں صفر تک گرتی ہے. یہ سیدھی لائن ان کا "
                  "پلان ہے. اسے کام شروع ہونے سے پہلے بنائیں, اور بہتر دکھانے کے لیے کبھی دوبارہ نہ بنائیں. "
                  "پلان ہلایا تو فرق چھپ گیا. اب, دو دن بعد کیا ہوا?",
    },
    {
        "key": "p07", "num": 7, "title": "Day Two: Finding the Gap",
        "points": [("Completed: 320", "ٹیم نے تین سو بیس"),
                   ("Remaining: 680. Ideal: 600", "تو چھ سو اسی"),
                   ("Gap: 80 behind plan", "فرق ہے اسّی راؤٹر"),
                   ("Three days to recover, quality intact", "ان کے پاس سنبھالنے کو تین دن")],
        "example": "Spotted on Tuesday, not Friday.",
        "example_cue": "انہیں منگل کو پتا ہے",
        "script": "دوسرے دن کے آخر میں سنیہا اپنا چارٹ اپڈیٹ کرتی ہیں. ٹیم نے تین سو بیس راؤٹر مکمل کیے "
                  "ہیں. تو چھ سو اسی باقی ہیں. مگر آئیڈیل لائن کہتی ہے چھ سو باقی ہونے چاہییں. فرق ہے اسّی "
                  "راؤٹر, پلان سے پیچھے. کیا یہ تباہی ہے? نہیں, مگر یہ اشارہ ہے. ان کے پاس سنبھالنے کو تین "
                  "دن ہیں, کوالٹی سے سمجھوتا کیے بغیر. اور انہیں منگل کو پتا ہے, جمعہ کو نہیں.",
    },
    {
        "key": "p08", "num": 8, "title": "Reading the Lines",
        "points": [("Above ideal: behind. Find the constraint", "اصل لائن آئیڈیل سے اوپر"),
                   ("Below ideal: ahead. Confirm quality", "اگر نیچے ہے"),
                   ("Ahead with bad units isn't ahead", "خراب یونٹ کے ساتھ")],
        "example": "Sneha's line sits above the ideal. What's stopping routers from finishing?",
        "example_cue": "سنیہا کی لائن اوپر تھی",
        "script": "تو لائنیں کیسے پڑھیں? اگر اصل لائن آئیڈیل سے اوپر ہے, تو پلان سے زیادہ کام باقی ہے. "
                  "رکاوٹ ڈھونڈیں, اور ریکوری کا قدم طے کریں. اگر نیچے ہے, تو آپ آگے ہیں. بہت خوب, مگر "
                  "کوالٹی پکی کریں, اور رفتار قائم رکھیں. خراب یونٹ کے ساتھ آگے ہونا, آگے ہونا نہیں. سنیہا "
                  "کی لائن اوپر تھی. تو ان کا سوال سادہ تھا. راؤٹر مکمل ہونے سے کیا روک رہا ہے? آپ پہلے کیا "
                  "چیک کریں گے?",
    },
    {
        "key": "p09", "num": 9, "title": "Flat Lines & Reaching Zero",
        "points": [("Flat line: nothing closed", "سیدھی سپاٹ لائن کا مطلب"),
                   ("Check stoppage, owner, data", "تو رکاوٹ چیک کریں"),
                   ("At zero: verify, then close", "جب لائن صفر پر پہنچے")],
        "example": "Wednesday: Sneha's line went flat for a whole shift.",
        "example_cue": "بدھ کو",
        "script": "دو اور پیٹرن اہم ہیں. سیدھی سپاٹ لائن کا مطلب ہے کچھ مکمل نہیں ہوا. یا کام رکا, یا کسی "
                  "نے چارٹ اپڈیٹ نہیں کیا. کبھی دونوں. تو رکاوٹ چیک کریں, مالک چیک کریں, اور ڈیٹا چیک کریں. "
                  "اور جب لائن صفر پر پہنچے? صرف جشن نہ منائیں. تصدیق کریں کہ ہر یونٹ قبولیت کے معیار پر "
                  "پورا ہے, پھر باقاعدہ بند کریں. بدھ کو سنیہا کی لائن پوری ایک شفٹ سپاٹ رہی. اندازہ لگائیں "
                  "کیوں?",
    },
    {
        "key": "p10", "num": 10, "title": "The Daily Review",
        "points": [("Update and compare", "اپڈیٹ کریں, مکمل کام لکھ کر"),
                   ("Explain the main cause", "برے فرق کی بڑی وجہ"),
                   ("Act: an owner and a due time", "قدم اٹھائیں, مالک"),
                   ("Confirm at the next update", "پھر اگلی اپڈیٹ پر تصدیق")],
        "example": "Sneha runs the review in 10 minutes, at the start of every shift.",
        "example_cue": "سنیہا یہ ہر شفٹ",
        "script": "جاننے سے پہلے, وہ عادت دیکھیں جو اسے پکڑتی ہے. چارٹ تبھی مدد کرتا ہے جب آپ اسے روز ایک "
                  "ہی طریقے سے دیکھیں. اپڈیٹ کریں, مکمل کام لکھ کر اور باقی دوبارہ گن کر. اصل کو آئیڈیل سے "
                  "ملائیں. کسی بھی برے فرق کی بڑی وجہ بتائیں. قدم اٹھائیں, مالک اور وقت کے ساتھ. پھر اگلی "
                  "اپڈیٹ پر تصدیق کریں کہ لائن واپس مڑ رہی ہے. سنیہا یہ ہر شفٹ کے شروع میں دس منٹ میں کرتی "
                  "ہیں. کیا آپ کر سکتے ہیں?",
    },
    {
        "key": "p11", "num": 11, "title": "Sneha's Recovery",
        "points": [("Constraint: one RF tester down", "ایک RF ٹیسٹ اسٹیشن"),
                   ("Second tester, priority staffing", "ایک ٹیکنیشن نے"),
                   ("One named owner updates the chart", "انہوں نے ایک مالک مقرر کیا")],
        "example": "Friday: zero routers remaining, a few hours before the truck.",
        "example_cue": "جمعہ تک",
        "script": "تو بدھ کی سپاٹ لائن کا مطلب یہ تھا. ایک RF ٹیسٹ اسٹیشن کیلیبریشن کے لیے بند تھا. اس کے "
                  "آگے راؤٹر جمع ہوتے گئے. اور کسی نے چارٹ اپڈیٹ نہیں کیا, کیونکہ کسی کو ذمہ داری نہیں دی "
                  "گئی تھی. سنیہا نے دونوں ٹھیک کیے. ایک ٹیکنیشن نے دوسرا ٹیسٹر چالو کیا, اور ٹیسٹ کو عملے "
                  "میں ترجیح ملی. انہوں نے ایک مالک مقرر کیا جو مقررہ وقت پر چارٹ اپڈیٹ کرے. جمعہ تک لائن "
                  "صفر کو چھو گئی, ٹرک سے چند گھنٹے پہلے. آپ یہ اور کہاں استعمال کر سکتے ہیں?",
    },
    {
        "key": "p12", "num": 12, "title": "Where to Use It",
        "points": [("A clear start, a clear finish, a deadline", "جب بھی کام کی"),
                   ("Production: work in progress, recovery", "ورک اِن پراگریس صاف کریں"),
                   ("Quality: critical defects to zero", "ہر سنگین نقص بند کریں"),
                   ("Maintenance and kaizen actions", "کھلے مینٹیننس کام")],
        "example": "Sneha's quality team now burns down open defects to zero before shipment.",
        "example_cue": "سنیہا کی کوالٹی ٹیم",
        "script": "برن ڈاؤن صرف پروڈکشن کے لیے نہیں. جب بھی کام کی شروعاتی مقدار واضح ہو, اختتام واضح ہو, "
                  "اور ڈیڈلائن ہو, اسے استعمال کریں. چینج اوور سے پہلے ورک اِن پراگریس صاف کریں. ڈسپیچ کٹ "
                  "آف سے پہلے کمی پوری کریں. شپمنٹ سے پہلے ہر سنگین نقص بند کریں. ریویو سے پہلے کھلے "
                  "مینٹیننس کام یا Kaizen کام ختم کریں. سنیہا کی کوالٹی ٹیم اب کھلے نقائص کا بھی برن ڈاؤن "
                  "کرتی ہے. اس ہفتے آپ کے فلور پر کس چیز کی ڈیڈلائن ہے?",
    },
    {
        "key": "p13", "num": 13, "title": "Honest Data",
        "points": [("One unit, a frozen starting quantity", "ایک ہی پیمائش کی اکائی"),
                   ("Define “complete” before you start", "ٹھیک طے کریں"),
                   ("Count only good output", "صرف وہ آؤٹ پٹ گنیں")],
        "example": "Routers waiting for retest: not counted as complete.",
        "example_cue": "جمعرات کو",
        "script": "چارٹ اتنا ہی سچا ہے جتنا اس کا ڈیٹا. شروع سے آخر تک ایک ہی پیمائش کی اکائی رکھیں. "
                  "شروعاتی مقدار پکی رکھیں, جب تک اسکوپ کی تبدیلی منظور نہ ہو. ٹھیک طے کریں کہ کوئی چیز کب "
                  "مکمل گنی جائے گی. اور صرف وہ آؤٹ پٹ گنیں جو کوالٹی پر پورا ہو. جمعرات کو سنیہا کی ٹیم ری "
                  "ٹیسٹ کے منتظر راؤٹر گننا چاہتی تھی. انہوں نے منع کر دیا. آدھا کام مکمل نہیں, اور فیل "
                  "یونٹ بھی مکمل نہیں. کیا آپ انہیں گنتے?",
    },
    {
        "key": "p14", "num": 14, "title": "Common Mistakes",
        "points": [("Changing the starting quantity", "شروعاتی مقدار بدلنے سے"),
                   ("Late or irregular updates", "دیر سے اپڈیٹ"),
                   ("Counting partial or rejected units", "ادھورا کام یا ریجیکٹ یونٹ"),
                   ("A chart with no actions", "بغیر اقدامات کا چارٹ")],
        "example": "Sneha logs approved scope changes in a separate box beside her chart.",
        "example_cue": "سنیہا منظور شدہ",
        "script": "چند عام غلطیوں سے بچیں. شروعاتی مقدار بدلنے سے اصل فرق چھپ جاتا ہے. دیر سے اپڈیٹ کا مطلب "
                  "ہے آپ تب ردعمل دیتے ہیں جب دیر بڑھ چکی ہو. ادھورا کام یا ریجیکٹ یونٹ گننے سے پیش رفت اصل "
                  "سے بہتر لگتی ہے. اور بغیر اقدامات کا چارٹ بس ایک رپورٹ ہے. سنیہا منظور شدہ اسکوپ "
                  "تبدیلیاں چارٹ کے پاس الگ خانے میں لکھتی ہیں. اصل فرق نظر آتا رہتا ہے. آپ نے کون سی غلطی "
                  "پہلے دیکھی ہے?",
    },
    {
        "key": "p15", "num": 15, "title": "Strengths, Limits & Checklist",
        "points": [("Simple, fast, an early warning", "برن ڈاؤن سادہ ہے"),
                   ("Won't find the root cause by itself", "یہ خود جڑ کی وجہ نہیں بتائے گا"),
                   ("Define, confirm, calculate, name an owner", "یہ رہی آپ کی چیک لسٹ"),
                   ("Update, act, close only at zero", "پھر اپڈیٹ کریں")],
        "example": "Sneha pins this checklist beside every new chart.",
        "example_cue": "سنیہا یہ چیک لسٹ",
        "script": "تو فیصلہ کیا ہے? برن ڈاؤن سادہ ہے, جلدی پڑھا جاتا ہے, اور آخری تاریخ سے پہلے خبردار کرتا "
                  "ہے. مگر یہ خود جڑ کی وجہ نہیں بتائے گا. اور یہ سچی, بروقت اپڈیٹ پر منحصر ہے. تو یہ رہی "
                  "آپ کی چیک لسٹ. کام طے کریں, اور مکمل کا مطلب. شروعاتی مقدار اور تاریخ پکی کریں. آئیڈیل "
                  "ریٹ نکالیں, اور مالک مقرر کریں. پھر اپڈیٹ کریں, قدم اٹھائیں, اور صرف صفر پر بند کریں. "
                  "سنیہا یہ چیک لسٹ ہر نئے چارٹ کے پاس لگاتی ہیں.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Work left", "icon": "stack", "with": 0},
        {"label": "Time available", "icon": "clock", "with": 1},
        {"label": "Falls to zero", "icon": "chartDown", "tone": "good", "with": 2}]},
    "p02": {"type": "versus", "items": [
        {"label": "Only a due date", "sub": "Gap found on Friday", "icon": "calendar", "tone": "bad", "with": "example"},
        {"label": "A burn-down", "sub": "Gap seen while it's small", "icon": "chartDown", "tone": "good", "with": 1}]},
    "p03": {"type": "icons", "items": [
        {"label": "Visible to all", "icon": "search", "with": 0},
        {"label": "Actual vs pace", "icon": "scale", "with": 1},
        {"label": "Early warning", "icon": "warning", "with": 2},
        {"label": "Facts, not feelings", "icon": "clipboard", "with": 3}]},
    "p04": {"type": "icons", "items": [
        {"label": "Work remaining", "sub": "Vertical axis", "icon": "stack", "with": 0},
        {"label": "Time", "sub": "Horizontal axis", "icon": "calendar", "with": 0},
        {"label": "Ideal line", "icon": "chartDown", "with": 1},
        {"label": "Actual line", "icon": "pin", "with": 2},
        {"label": "Gap", "icon": "scale", "tone": "bad", "with": 3}]},
    "p05": {"type": "stat", "value": 1000, "icon": "box", "label": "routers in work in progress",
            "unit": "5 working days to the truck", "with": 0},
    "p06": {"type": "bars", "label": "", "note": "Ideal line: 200 fewer routers each day", "with": "example", "items": [
        {"label": "Day 0", "value": 1000, "with": "example"},
        {"label": "Day 1", "value": 800, "with": "example"},
        {"label": "Day 2", "value": 600, "with": "example"},
        {"label": "Day 3", "value": 400, "with": "example"},
        {"label": "Day 4", "value": 200, "with": "example"},
        {"label": "Day 5", "value": 0, "tone": "good", "with": "example"}]},
    "p07": {"type": "bars", "label": "", "note": "Routers remaining, end of day 2: 80 behind plan", "items": [
        {"label": "Ideal", "value": 600, "tone": "good", "with": 1},
        {"label": "Actual", "value": 680, "tone": "bad", "with": 1}]},
    "p08": {"type": "versus", "items": [
        {"label": "Above ideal", "sub": "Behind: find the constraint", "icon": "chartUp", "tone": "bad", "with": 0},
        {"label": "Below ideal", "sub": "Ahead: confirm quality", "icon": "chartDown", "tone": "good", "with": 1}]},
    "p09": {"type": "flow", "items": [
        {"label": "Flat line", "sub": "Nothing closed", "icon": "warning", "tone": "bad", "with": 0},
        {"label": "Stoppage? Owner? Data?", "icon": "search", "with": 1},
        {"label": "At zero: verify, close", "icon": "check", "tone": "good", "with": 2}]},
    "p10": {"type": "steps", "items": [
        {"label": "Update", "with": 0}, {"label": "Compare", "with": 0},
        {"label": "Explain", "with": 1}, {"label": "Act", "with": 2},
        {"label": "Confirm", "with": 3}]},
    "p11": {"type": "flow", "items": [
        {"label": "RF tester down", "icon": "test", "tone": "bad", "with": 0},
        {"label": "Second tester online", "icon": "wrench", "with": 1},
        {"label": "One chart owner", "icon": "person", "with": 2}],
        "then": {"type": "stat", "value": 0, "icon": "check", "label": "routers remaining on Friday",
                 "unit": "a few hours before the truck", "with": "example"}},
    "p12": {"type": "icons", "items": [
        {"label": "Work in progress", "icon": "box", "with": 1},
        {"label": "Shortfall recovery", "icon": "chartUp", "with": 1},
        {"label": "Critical defects", "icon": "warning", "with": 2},
        {"label": "Maintenance, kaizen", "icon": "wrench", "with": 3}]},
    "p13": {"type": "icons", "items": [
        {"label": "One unit, frozen start", "icon": "lock", "with": 0},
        {"label": "“Complete” defined", "icon": "clipboard", "with": 1},
        {"label": "Good output only", "icon": "check", "tone": "good", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Waiting for retest", "sub": "Not complete", "icon": "cross", "tone": "bad", "with": "example"},
            {"label": "Passed and packed", "sub": "Counts", "icon": "check", "tone": "good", "with": "example"}]}},
    "p14": {"type": "icons", "items": [
        {"label": "Moved start quantity", "icon": "stack", "tone": "bad", "with": 0},
        {"label": "Late updates", "icon": "clock", "tone": "bad", "with": 1},
        {"label": "Partial or rejected", "icon": "trash", "tone": "bad", "with": 2},
        {"label": "No actions", "icon": "cross", "tone": "bad", "with": 3}]},
    "p15": {"type": "doc", "items": [
        {"label": "Define the work and “complete”", "icon": "clipboard", "with": 2},
        {"label": "Confirm start quantity and date", "icon": "calendar", "with": 2},
        {"label": "Ideal rate, one owner", "icon": "person", "with": 2},
        {"label": "Update, act, close only at zero", "icon": "check", "with": 3}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "800 units must be cleared in 4 days. After day 2, 340 are done. Where is the team?",
        "options": ["60 units ahead of plan", "60 units behind plan", "Exactly on plan"],
        "correct": 1,
        "explanation": "Ideal remaining at day 2 = 800 − 2 × 200 = 400. Actual remaining = 800 − 340 = 460. 460 "
                       "− 400 = 60 behind plan.",
        "q_script": "فوری جانچ. آٹھ سو یونٹ چار دنوں میں نکالنے ہیں. دوسرے دن کے بعد تین سو چالیس مکمل ہیں. "
                    "ٹیم کہاں ہے? چند سیکنڈ سوچیں.",
        "a_script": "وہ ساٹھ یونٹ پیچھے ہیں. چار سو باقی ہونے چاہییں, مگر چار سو ساٹھ باقی ہیں. اصل لائن "
                    "آئیڈیل سے اوپر ہے.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "A defect burn-down has been flat for two days. What should the team check first?",
        "options": ["Nothing: a flat line means things are stable",
                    "Whether work stopped, who owns it, and whether the data was updated",
                    "Redraw the ideal line to match reality"],
        "correct": 1,
        "explanation": "A flat line means nothing closed. Check for a stoppage, the owner and the data. "
                       "Redrawing the ideal line only hides the gap.",
        "q_script": "ایک اور, اور یہ ایک منظرنامہ ہے. نقائص کا برن ڈاؤن دو دن سے سپاٹ ہے. ٹیم پہلے کیا چیک "
                    "کرے? سوچیں.",
        "a_script": "چیک کریں کہ کام رکا یا نہیں, مالک کون ہے, اور کسی نے ڈیٹا اپڈیٹ کیا یا نہیں. آئیڈیل لائن "
                    "دوبارہ بنانے سے بس فرق چھپے گا.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
