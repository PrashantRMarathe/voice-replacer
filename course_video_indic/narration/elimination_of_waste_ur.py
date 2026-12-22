"""elimination_of_waste in Urdu, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Urdu neural female voice (ur-PK-UzmaNeural).

  bash tools/build_hindi.sh elimination_of_waste_ur --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "ew_ur"
NAME = "elimination_of_waste_ur"
LANG = "ur"
VOICE = "ur-PK-UzmaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Urdu script for the voice. Longest first.
SPOKEN = {
    "Elimination of Waste": "ایلیمینیشن آف ویسٹ",
    "TIMWOODS": "ٹم ووڈز",
    "Pareto": "پیریٹو",
    "Gemba": "گیمبا",
    "Muda": "مُودا",
    "ECRS": "ای سی آر ایس",
    "FMEA": "ایف ایم ای اے",
    "SOP": "ایس او پی",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "ہر مہینے پندرہ سو ساؤنڈ بار دوبارہ کام کے لیے واپس جاتے تھے. ہر ایک کو ٹھیک کرنے پر "
    "بیالیس روپے لگتے تھے. کسی نے کبھی حساب نہیں جوڑا. جانا پہچانا لگا? اس سبق میں آپ "
    "Elimination of Waste سیکھیں گے. آپ دیکھیں گے کہ وہ کام کیسے پہچانیں جس کے پیسے گاہک نہیں "
    "دے گا, اس کی وجہ کیسے ختم کریں, اور فائدہ کیسے ثابت کریں. ہم ساؤنڈ بار لائن کے پروڈکشن "
    "مینیجر دیپک کو دیکھیں گے."
)
OUTRO_SCRIPT = (
    "تو تین باتیں یاد رکھیں. ضیاع ہر وہ چیز ہے جس کے پیسے گاہک نہ دے, مگر سیفٹی یا کوالٹی چیک "
    "کبھی نہیں. اسے Gemba پر حقائق سے ڈھونڈیں, رایوں سے نہیں. اور وجہ ہٹائیں, پھر فائدہ ثابت "
    "کریں اور قائم رکھیں. اس ہفتے کا کام یہ ہے. تیس منٹ اپنی لائن پر چلیں, اور تین ضیاع حقائق "
    "کی صورت میں لکھیں. یہ سبق مکمل کرنے پر شاباش. اگلے سبق میں آپ FMEA سیکھیں گے, فیلیئر موڈ "
    "اینڈ ایفیکٹس اینالیسس."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Waste Really Is",
        "points": [("Uses resources, adds no customer value", "ضیاع ہر وہ سرگرمی"),
                   ("Not one-time cost cutting", "ایک بار کی لاگت"),
                   ("Remove the cause, prevent it returning", "جڑ کی وجہ ہٹاتے ہیں")],
        "example": "Deepak's line: 1,500 soundbars reworked every month.",
        "example_cue": "دیپک کی لائن پر",
        "script": "پہلے تعریف سے شروع کرتے ہیں. ضیاع ہر وہ سرگرمی ہے جو وقت, جگہ, مال یا محنت لیتی ہے, مگر "
                  "گاہک کے لیے کوئی قدر نہیں بڑھاتی. اسے ختم کرنا ایک بار کی لاگت کٹوتی مہم نہیں ہے. آپ "
                  "ضیاع ڈھونڈتے ہیں, اس کی جڑ کی وجہ ہٹاتے ہیں, اور اسے واپس آنے سے روکتے ہیں. دیپک کی لائن "
                  "پر ہر مہینے پندرہ سو ساؤنڈ بار دوبارہ بنتے تھے. تو آپ کیسے طے کریں کہ قدر کیا ہے اور "
                  "ضیاع کیا?",
    },
    {
        "key": "p02", "num": 2, "title": "The Value Test",
        "points": [("Changes the product", "وہ پروڈکٹ کو بدلتی ہے"),
                   ("The customer would pay for it", "گاہک اس تبدیلی"),
                   ("Done right, the first time", "پہلی بار میں صحیح"),
                   ("Else: necessary, or pure waste", "باقی سب")],
        "example": "Fitting the speaker: value. Re-fitting it after a rattle: pure waste.",
        "example_cue": "اسپیکر لگانا",
        "script": "ایک سادہ قدر کا ٹیسٹ لگائیں. کوئی سرگرمی تبھی قدر بڑھاتی ہے جب تین باتیں سچ ہوں. وہ "
                  "پروڈکٹ کو بدلتی ہے. گاہک اس تبدیلی کے پیسے دے گا. اور وہ پہلی بار میں صحیح ہوتی ہے. باقی "
                  "سب یا تو ضروری ہے, جیسے قانونی چیک, یا خالص ضیاع. اسپیکر لگانا قدر ہے. کھڑکھڑاہٹ کے بعد "
                  "اسے دوبارہ لگانا خالص ضیاع ہے. آپ کے دن کا کتنا حصہ یہ ٹیسٹ پاس کرتا ہے?",
    },
    {
        "key": "p03", "num": 3, "title": "Why It Matters",
        "points": [("Faster flow, shorter lead time", "کام تیزی سے بہتا ہے"),
                   ("Fewer defects and less rework", "کم خرابیاں"),
                   ("Capacity released, no new spend", "آپ لوگ, مشینیں"),
                   ("Ideas from the people doing the work", "آپ کے لوگ اپنے خیال")],
        "example": "Deepak's target: free capacity for a new model, without adding a shift.",
        "example_cue": "دیپک کو نئے",
        "script": "یہ محنت کیوں? کیونکہ ضیاع آپ کی گنجائش چھپا لیتا ہے. اسے ہٹائیں, تو کام تیزی سے بہتا ہے "
                  "اور لیڈ ٹائم گھٹتا ہے. کم خرابیاں یعنی کم دوبارہ کام اور کم واپسی. آپ لوگ, مشینیں, جگہ "
                  "اور پیسہ آزاد کرتے ہیں, بغیر نئی سرمایہ کاری کے. اور آپ کے لوگ اپنے خیال استعمال کر پاتے "
                  "ہیں. دیپک کو نئے ساؤنڈ بار ماڈل کے لیے جگہ چاہیے تھی, بغیر نئی شفٹ کے. آپ کی فالتو "
                  "گنجائش کہاں سے آئے گی?",
    },
    {
        "key": "p04", "num": 4, "title": "Three Guardrails",
        "points": [("Safety and quality checks aren't waste", "کسی سیفٹی یا کوالٹی چیک"),
                   ("Don't push waste onto someone else", "ضیاع کو دوسری شفٹ"),
                   ("People are never the waste", "لوگ کبھی ضیاع نہیں")],
        "example": "The final audio test stays. It protects the customer.",
        "example_cue": "دیپک کی لائن پر",
        "script": "کاٹنا شروع کرنے سے پہلے تین حدیں. کسی سیفٹی یا کوالٹی چیک کو کبھی ضیاع نہ کہیں, جب تک "
                  "رسک ریویو منظوری نہ دے. ضیاع کو دوسری شفٹ, سپلائر یا گاہک پر نہ ڈالیں. اسے سرکانا ہٹانا "
                  "نہیں ہے. اور لوگ کبھی ضیاع نہیں ہوتے. ضائع ہوتی مہارت ہوتی ہے. دیپک کی لائن پر آخری آڈیو "
                  "ٹیسٹ رہتا ہے. یہ ہر گاہک کی حفاظت کرتا ہے. تو آپ کون سے ضیاع ڈھونڈیں?",
    },
    {
        "key": "p05", "num": 5, "title": "The Eight Wastes",
        "points": [("Transport, inventory, motion, waiting", "ٹرانسپورٹ, انوینٹری"),
                   ("Overproduction, overprocessing", "زیادہ پیداوار"),
                   ("Defects, unused skills", "خرابیاں اور استعمال نہ ہونے والی مہارتیں")],
        "example": "Remember them as TIMWOODS.",
        "example_cue": "انہیں TIMWOODS کے نام سے",
        "script": "لین ضیاع کو آٹھ قسموں میں بانٹتا ہے. آپ انہیں Muda کے سبق میں پھر ملیں گے. ٹرانسپورٹ, "
                  "انوینٹری, حرکت اور انتظار. پھر زیادہ پیداوار, اور زیادہ پروسیسنگ, یعنی گاہک کی ضرورت سے "
                  "زیادہ کام. آخر میں خرابیاں اور استعمال نہ ہونے والی مہارتیں. انہیں TIMWOODS کے نام سے "
                  "یاد رکھیں. ان میں سے ہر ایک ہر لائن پر کہیں چھپا ہے, آپ کی لائن پر بھی. اصل ہنر نام لینا "
                  "نہیں. اپنی لائن پر انہیں دیکھنا ہے. تو دیکھیں کیسے?",
    },
    {
        "key": "p06", "num": 6, "title": "The Waste Walk",
        "points": [("Go to the gemba during normal work", "Gemba جائیں"),
                   ("Record facts, never blame", "حقائق لکھیں"),
                   ("Where, what, how long, how often", "لکھیں کہ کہاں ہوا")],
        "example": "Fact: “Four operators waited 12 minutes for missing grilles.” Opinion: “Stores is always "
                   "late.”",
        "example_cue": "ان دو کا موازنہ کریں",
        "script": "ضیاع کی واک کریں. عام پیداوار کے دوران Gemba جائیں, کسی دورے کے وقت نہیں. حقائق لکھیں, "
                  "اور کبھی کسی شخص پر الزام نہ لگائیں. لکھیں کہ کہاں ہوا, کون سا پروڈکٹ, کتنی دیر اور کتنی "
                  "بار. لوگوں, پرزوں اور کاغذات کو دیکھیں. ان دو کا موازنہ کریں. چار آپریٹر گرِلز نہ ہونے "
                  "پر بارہ منٹ رکے رہے. یا, اسٹور ہمیشہ دیر کرتا ہے. صرف پہلی بات بتاتی ہے کہ کہاں دیکھنا "
                  "ہے اور مسئلہ کتنا بڑا ہے. آپ اصل میں کسے ٹھیک کر سکتے ہیں?",
    },
    {
        "key": "p07", "num": 7, "title": "What Deepak Found",
        "points": [("Waiting for late kits", "آپریٹر دیر سے"),
                   ("Reaching and walking for tools", "ہاتھ بڑھاتے اور چلتے"),
                   ("A duplicate barcode scan", "ایک ہی بارکوڈ"),
                   ("Rework: buzzing soundbars", "سب سے بڑا")],
        "example": "Rework was the biggest: 1,500 buzzing soundbars a month.",
        "example_cue": "سب سے بڑا",
        "script": "ایک گھنٹے میں دیپک کی ٹیم نے پورا صفحہ بھر دیا. آپریٹر دیر سے آنے والی کٹس کا انتظار "
                  "کرتے رہے. وہ ہر سائیکل میں اسکرو ڈرائیور کے لیے ہاتھ بڑھاتے اور چلتے تھے. پیکنگ ایک ہی "
                  "بارکوڈ دو الگ سسٹمز میں دو بار اسکین کرتی تھی. مگر سب سے بڑا مسئلہ دوبارہ کام تھا. ہر "
                  "مہینے پندرہ سو ساؤنڈ بار بز ٹیسٹ میں فیل ہو کر مرمت کی بینچ پر جاتے تھے. آپ کیسے ناپیں "
                  "کہ اصل میں کتنا وقت قدر ہے?",
    },
    {
        "key": "p08", "num": 8, "title": "Measure the Flow",
        "points": [("Flow efficiency = value time ÷ lead time", "فلو ایفیشنسی یعنی"),
                   ("18 min of value in 240 min", "اٹھارہ منٹ"),
                   ("Only 7.5% of the time adds value", "ساڑھے سات")],
        "example": "A soundbar spends 4 hours in the plant. Only 18 minutes change it.",
        "example_cue": "ایک ساؤنڈ بار دیپک",
        "script": "اسے عدد میں لائیں. فلو ایفیشنسی یعنی قدر بڑھانے والا وقت, کل لیڈ ٹائم سے تقسیم. ایک "
                  "ساؤنڈ بار دیپک کے پلانٹ میں چار گھنٹے گزارتا ہے. ان میں سے صرف اٹھارہ منٹ اسے اصل میں "
                  "بدلتے ہیں. یعنی فلو ایفیشنسی ساڑھے سات فیصد. باقی سب انتظار, حرکت, چیکنگ یا مرمت ہے. "
                  "گھبرائیں نہیں. شروع میں یہ عام بات ہے. مگر پہلے کس ضیاع پر وار کریں?",
    },
    {
        "key": "p09", "num": 9, "title": "Find the Root Cause",
        "points": [("Pareto: pick the biggest loss", "Pareto لگائیں"),
                   ("Ask why, with evidence", "پھر ثبوت کے ساتھ پوچھیں"),
                   ("Fix the cause, not the symptom", "وجہ ٹھیک کریں")],
        "example": "Root cause: no fixed route for the speaker wire, so it touched the cone.",
        "example_cue": "تار کا کوئی طے راستہ",
        "script": "Pareto لگائیں, اور سب سے بڑا نقصان پہلے چنیں. دیپک کے لیے وہ دوبارہ کام تھا. پھر ثبوت کے "
                  "ساتھ پوچھیں کیوں. ساؤنڈ بار بز کیوں کرتے تھے? اسپیکر کی تار کون کو چھو رہی تھی. کیوں? "
                  "تار کا کوئی طے راستہ نہیں تھا, تو ہر آپریٹر اسے الگ رکھتا تھا. یہ عمل کی وجہ ہے, لاپروا "
                  "شخص نہیں. وجہ ٹھیک کریں, علامت نہیں. تو آپ کون سا جوابی قدم چنیں گے?",
    },
    {
        "key": "p10", "num": 10, "title": "Countermeasures: ECRS",
        "points": [("Eliminate the unnecessary", "جو ضروری نہیں"),
                   ("Combine tasks or checks", "جو کام یا چیک"),
                   ("Rearrange sequence or layout", "ترتیب یا لے آؤٹ"),
                   ("Simplify what's left", "جو بچے")],
        "example": "A wire-routing clip, kit carts at the line, one scan instead of two.",
        "example_cue": "دیپک کی ٹیم نے تین",
        "script": "ECRS سوچیں. جو ضروری نہیں اسے ختم کریں. جو کام یا چیک ساتھ بنتے ہیں انہیں ملائیں. ترتیب "
                  "یا لے آؤٹ بدلیں. جو بچے اسے آسان اور نظر آنے والا بنائیں. دیپک کی ٹیم نے تین تبدیلیاں "
                  "چنیں. ایک چھوٹا کلپ جو اسپیکر کی تار کو ایک ہی راستے سے لے جائے. ہر گھنٹے لائن پر کٹ "
                  "کارٹ کی ترسیل. اور پیکنگ پر دو کی جگہ ایک اسکین. ہر ایک ECRS کے کس حرف میں آتا ہے?",
    },
    {
        "key": "p11", "num": 11, "title": "The Cost of Defects",
        "points": [("Internal: scrap, rework, retest", "اندرونی ناکامی"),
                   ("External: returns, warranty, freight", "بیرونی ناکامی"),
                   ("Every repair hides more waste", "ہر مرمت")],
        "example": "Rework: ₹42 per soundbar, 1,500 a month.",
        "example_cue": "ہر دوبارہ کام",
        "script": "خرابیاں سب سے مہنگا ضیاع ہیں. اندرونی ناکامی یعنی اسکریپ, دوبارہ کام, دوبارہ ٹیسٹ اور "
                  "رکی ہوئی لائنیں. بیرونی ناکامی یعنی واپسیاں, وارنٹی کلیم اور ہنگامی ترسیل. اور ہر مرمت "
                  "مزید ضیاع چھپاتی ہے, جیسے اٹھانا رکھنا, انتظار اور کاغذی کام. بز کرتا ساؤنڈ بار کھولا "
                  "گیا, تار دوبارہ لگائی گئی, پھر ٹیسٹ ہوا اور پھر درج ہوا. دیپک کی لائن پر ہر دوبارہ کام "
                  "بیالیس روپے کا تھا. مہینے میں پندرہ سو, تو رقم تیزی سے بڑھی. تو کیا کلپ کام آیا?",
    },
    {
        "key": "p12", "num": 12, "title": "The Results",
        "points": [("Rework: 1,500 down to 300 a month", "دوبارہ کام ہر مہینے"),
                   ("First pass yield up to 99%", "فرسٹ پاس ییلڈ"),
                   ("Reaching for tools: 22 s down to 13 s", "اوزار کی طرف ہاتھ بڑھانا")],
        "example": "Same people, same shift. Room for the new model.",
        "example_cue": "وہی لوگ",
        "script": "ہاں, چار ہفتے کے ٹرائل کے بعد. دوبارہ کام ہر مہینے پندرہ سو سے گھٹ کر تین سو ساؤنڈ بار "
                  "رہ گیا. فرسٹ پاس ییلڈ ننانوے فیصد ہو گئی. کٹ کارٹ اور قریب رکھے اوزاروں سے, اوزار کی طرف "
                  "ہاتھ بڑھانا ہر سائیکل میں بائیس سیکنڈ سے تیرہ رہ گیا. وہی لوگ, وہی شفٹ, اور اب نئے ماڈل "
                  "کی جگہ ہے. مگر پیسوں میں یہ کتنا تھا?",
    },
    {
        "key": "p13", "num": 13, "title": "Proving the Money",
        "points": [("Savings = avoided cost − cost of the fix", "بچت وہ لاگت ہے"),
                   ("Separate hard savings from capacity", "پکی بچت کو"),
                   ("Finance confirms the numbers", "فنانس اعداد کی تصدیق")],
        "example": "1,200 fewer reworks × ₹42 × 12 months ≈ ₹6 lakh. Minus ₹1.2 lakh for the fix: ≈ ₹4.8 "
                   "lakh net.",
        "example_cue": "مہینے میں بارہ سو کم",
        "script": "بچت وہ لاگت ہے جو آپ بچاتے ہیں, منہا حل کی لاگت. مہینے میں بارہ سو کم دوبارہ کام, بیالیس "
                  "روپے کے حساب سے, ایک سال میں. یہ تقریباً چھ لاکھ روپے ہیں. کلپ, کارٹ اور سسٹم کی تبدیلی "
                  "پر تقریباً ایک اعشاریہ دو لاکھ لگے. تو پہلے سال کا خالص فائدہ تقریباً چار اعشاریہ آٹھ "
                  "لاکھ ہے. پکی بچت کو آزاد گنجائش سے الگ رکھیں. اور فنانس اعداد کی تصدیق کرے. اسے قائم "
                  "کیسے رکھیں?",
    },
    {
        "key": "p14", "num": 14, "title": "Make It Stick",
        "points": [("Update SOP, layout, training", "SOP, لے آؤٹ"),
                   ("Daily board: target, actual, gap, action", "روزانہ کا بورڈ"),
                   ("Audit at 7, 30 and 90 days", "سات, تیس اور نوے دن پر آڈٹ")],
        "example": "Deepak's day-30 audit: one shift had stopped using the clip. Fixed the same day.",
        "example_cue": "تیسویں دن",
        "script": "نیا طریقہ ہی عام طریقہ بنائیں. SOP, لے آؤٹ اور ٹریننگ اپ ڈیٹ کریں. روزانہ کا بورڈ ہدف, "
                  "اصل, فرق اور ایکشن دکھاتا ہے, ایک ذمہ دار کے ساتھ. سات, تیس اور نوے دن پر آڈٹ کریں, "
                  "کیونکہ بھٹکنا خاموشی سے ہوتا ہے. تیسویں دن ایک شفٹ نے کلپ استعمال کرنا چھوڑ دیا تھا. "
                  "دیپک کی ٹیم نے اسے پکڑا اور اسی دن ٹھیک کیا. کیا آپ کا آڈٹ یہ پکڑ لیتا?",
    },
    {
        "key": "p15", "num": 15, "title": "Your 30-Day Plan",
        "points": [("Days 1–7: pick a product, walk, map", "پہلے ہفتے میں"),
                   ("Days 8–18: Pareto, root cause, pilot", "اگلے گیارہ دنوں میں"),
                   ("Days 19–30: measure, standardize, audit", "آخری بارہ دنوں میں")],
        "example": "Then share it: other lines copy what worked, after checking it fits.",
        "example_cue": "پھر اسے بانٹیں",
        "script": "یہ رہا تیس دن کا پلان جو آپ ابھی شروع کر سکتے ہیں. پہلے ہفتے میں ایک پروڈکٹ فیملی چنیں, "
                  "Gemba واک کریں, اور فلو کا نقشہ بنائیں. اگلے گیارہ دنوں میں Pareto لگائیں, جڑ کی وجہ "
                  "ڈھونڈیں, اور چھوٹا پائلٹ چلائیں. آخری بارہ دنوں میں نتیجہ ناپیں, اسٹینڈرڈ اپ ڈیٹ کریں, "
                  "اور آڈٹ کریں. پھر اسے بانٹیں, تاکہ دوسری لائنیں کامیاب طریقہ اپنائیں. آپ پہلے کس پروڈکٹ "
                  "پر واک کریں گے?",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "No customer value", "icon": "trash", "tone": "bad", "with": 0},
        {"label": "Not one-off cuts", "icon": "calendar", "with": 1},
        {"label": "Remove the cause", "icon": "key", "tone": "good", "with": 2}],
        "then": {"type": "stat", "value": 1500, "icon": "wave", "label": "soundbars reworked every month",
                 "unit": "Deepak's line", "with": "example"}},
    "p02": {"type": "steps", "items": [
        {"label": "Changes the product", "with": 0},
        {"label": "Customer would pay", "with": 1},
        {"label": "Right first time", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Re-fit after a rattle", "sub": "Pure waste", "icon": "wrench", "tone": "bad", "with": "example"},
            {"label": "Fit the speaker", "sub": "Value", "icon": "wave", "tone": "good", "with": "example"}]}},
    "p03": {"type": "icons", "items": [
        {"label": "Faster flow", "icon": "chartDown", "with": 0},
        {"label": "Fewer defects", "icon": "check", "with": 1},
        {"label": "Capacity freed", "icon": "box", "with": 2},
        {"label": "People's ideas", "icon": "person", "tone": "good", "with": 3}]},
    "p04": {"type": "icons", "items": [
        {"label": "Keep safety & quality checks", "icon": "shield", "tone": "good", "with": 0},
        {"label": "Don't shift waste", "icon": "sequence", "with": 1},
        {"label": "People aren't waste", "icon": "person", "with": 2}]},
    "p05": {"type": "icons", "items": [
        {"label": "Transport", "icon": "sequence", "with": 0},
        {"label": "Inventory", "icon": "stack", "with": 0},
        {"label": "Motion", "icon": "walk", "with": 0},
        {"label": "Waiting", "icon": "clock", "with": 0},
        {"label": "Overproduction", "icon": "box", "with": 1},
        {"label": "Overprocessing", "icon": "gear", "with": 1},
        {"label": "Defects", "icon": "cross", "with": 2},
        {"label": "Unused skills", "icon": "person", "with": 2}]},
    "p06": {"type": "flow", "items": [
        {"label": "Normal production", "icon": "walk", "with": 0},
        {"label": "Facts, no blame", "icon": "clipboard", "with": 1},
        {"label": "Where · how long · how often", "icon": "clock", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "“Stores is always late”", "sub": "Opinion", "icon": "cross", "tone": "bad", "with": "example"},
            {"label": "“4 waited 12 min for grilles”", "sub": "Fact", "icon": "check", "tone": "good", "with": "example"}]}},
    "p07": {"type": "icons", "items": [
        {"label": "Late kits", "icon": "clock", "tone": "bad", "with": 0},
        {"label": "Reaching for tools", "icon": "walk", "tone": "bad", "with": 1},
        {"label": "Double scan", "icon": "barcode", "tone": "bad", "with": 2},
        {"label": "Buzzing soundbars", "icon": "wave", "tone": "bad", "with": 3}]},
    "p08": {"type": "compare", "before": {"label": "Lead time", "value": 240}, "after": {"label": "Value-added", "value": 18},
            "unit": "minutes per soundbar", "note": "Flow efficiency 7.5%", "with": 1},
    "p09": {"type": "steps", "items": [
        {"label": "Soundbars buzz", "with": 1},
        {"label": "Wire touches the cone", "with": 1},
        {"label": "No fixed wire route", "with": "example"}]},
    "p10": {"type": "steps", "items": [
        {"label": "Eliminate", "with": 0}, {"label": "Combine", "with": 1},
        {"label": "Rearrange", "with": 2}, {"label": "Simplify", "with": 3}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Wire-routing clip", "icon": "shape", "tone": "good", "with": "example"},
            {"label": "Hourly kit carts", "icon": "box", "with": "example"},
            {"label": "One scan, not two", "icon": "barcode", "with": "example"}]}},
    "p11": {"type": "icons", "items": [
        {"label": "Internal", "sub": "Scrap, rework, retest", "icon": "trash", "tone": "bad", "with": 0},
        {"label": "External", "sub": "Returns, warranty", "icon": "box", "tone": "bad", "with": 1},
        {"label": "Hidden", "sub": "Handling, waiting, paperwork", "icon": "clock", "tone": "bad", "with": 2}],
        "then": {"type": "stat", "value": 42, "prefix": "₹", "icon": "wrench", "label": "per rework",
                 "unit": "1,500 reworks a month", "with": "example"}},
    "p12": {"type": "compare", "before": {"label": "Before", "value": 1500}, "after": {"label": "After", "value": 300},
            "unit": "soundbars reworked a month", "note": "FPY 99% · tool reach 22 s → 13 s", "with": 0},
    "p13": {"type": "stat", "value": 4.8, "decimals": 1, "prefix": "₹", "suffix": " lakh", "icon": "chartUp",
            "label": "net benefit, first year", "unit": "₹6 lakh avoided − ₹1.2 lakh for the fix", "with": "example"},
    "p14": {"type": "timeline", "items": [
        {"label": "Standard updated", "sub": "Day 0", "icon": "clipboard", "with": 0},
        {"label": "Audit", "sub": "Day 7", "icon": "search", "with": 2},
        {"label": "Drift caught", "sub": "Day 30", "icon": "warning", "with": "example"},
        {"label": "Audit", "sub": "Day 90", "icon": "check", "tone": "good", "with": 2}]},
    "p15": {"type": "timeline", "items": [
        {"label": "Walk and map", "sub": "Days 1–7", "icon": "walk", "with": 0},
        {"label": "Cause and pilot", "sub": "Days 8–18", "icon": "search", "with": 1},
        {"label": "Prove and hold", "sub": "Days 19–30", "icon": "check", "tone": "good", "with": 2}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "A product spends 300 minutes in the plant, but only 30 minutes change it. What is the "
                    "flow efficiency?",
        "options": ["10%", "30%", "90%"],
        "correct": 0,
        "explanation": "Flow efficiency = value-added time ÷ total lead time = 30 ÷ 300 = 10%. The other 90% is "
                       "waiting, moving, checking or fixing.",
        "q_script": "فوری چیک. ایک پروڈکٹ پلانٹ میں تین سو منٹ گزارتا ہے. صرف تیس منٹ اسے اصل میں بدلتے ہیں. "
                    "فلو ایفیشنسی کیا ہے? چند سیکنڈ سوچیں.",
        "a_script": "دس فیصد. قدر بڑھانے والا وقت کل لیڈ ٹائم سے تقسیم کریں. باقی انتظار, حرکت, چیکنگ یا مرمت "
                    "ہے.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "To cut cycle time, a team proposes removing the final audio test. What should happen?",
        "options": ["Remove it: tests don't change the product",
                    "Keep it unless a risk review approves, and cut the defects it catches",
                    "Move the test to the customer's site"],
        "correct": 1,
        "explanation": "Required quality checks aren't waste to cut on a whim. Keep the test unless a risk "
                       "review approves a change, and attack the defects behind it. Moving it to the customer "
                       "only shifts the waste.",
        "q_script": "ایک اور, اور یہ ایک صورتحال ہے. سائیکل ٹائم کم کرنے کے لیے ٹیم آخری آڈیو ٹیسٹ ہٹانا "
                    "چاہتی ہے. کیا ہونا چاہیے? ذرا سوچیں.",
        "a_script": "ٹیسٹ رکھیں, جب تک رسک ریویو تبدیلی منظور نہ کرے. پھر ان خرابیوں پر وار کریں جو یہ پکڑتا "
                    "ہے. اسے گاہک پر ڈالنا صرف ضیاع کو سرکانا ہے.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
