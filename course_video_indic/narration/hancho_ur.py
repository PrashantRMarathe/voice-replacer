"""hancho in Urdu, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Urdu neural female voice (ur-PK-UzmaNeural).

  bash tools/build_hindi.sh hancho_ur --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "hc_ur"
NAME = "hancho_ur"
LANG = "ur"
VOICE = "ur-PK-UzmaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Urdu script for the voice. Longest first.
SPOKEN = {
    "Ishikawa": "اشیکاوا",
    "Hancho": "ہانچو",
    "Gemba": "گیمبا",
    "TAKT": "ٹیکٹ",
    "SOP": "ایس او پی",
    "LED": "ایل ای ڈی",
    "TV": "ٹی وی",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "پچھلے مہینے لائن پوری شفٹ میں ہر گھنٹے بیس TV کم بناتی رہی. اگلی صبح کی رپورٹ تک کسی کو "
    "پتا نہ چلا. تب تک نقصان ہو چکا تھا. جانی پہچانی بات ہے نا? اس سبق میں آپ Hancho سیکھیں "
    "گے, یعنی شاپ فلور پر ہی قیادت. آپ دیکھیں گے کہ ٹیم لیڈر پہلے گھنٹے میں فرق کیسے پکڑتا "
    "ہے, اور شفٹ ختم ہونے سے پہلے ٹھیک کرتا ہے. ہم سنیتا کو دیکھیں گے, جو LED TV لائن پر نئی "
    "Hancho ہیں."
)
OUTRO_SCRIPT = (
    "تو تین باتیں یاد رکھیں. Gemba سے قیادت کریں, معیار کا اصل سے موازنہ کرتے ہوئے. ہر فرق ہر "
    "گھنٹے دکھائیں, اور اسی شفٹ میں ردعمل دیں. اور اپنے لوگوں کو بنائیں, تاکہ لائن آپ پر "
    "منحصر نہ ہو. اس ہفتے کا کام یہ ہے. ایک شفٹ کے لیے اپنا لیڈر اسٹینڈرڈ ورک لکھیں. سبق مکمل "
    "کرنے پر شاباش. اگلے سبق میں آپ Ishikawa ڈایاگرام سیکھیں گے."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What a Hancho Is",
        "points": [("Japanese for team leader", "جاپانی میں"),
                   ("A leadership system, not a tool", "یہ بھرنے والا کوئی ٹول نہیں"),
                   ("Leads where the value is made", "جو وہیں قیادت کرتا ہے")],
        "example": "Sunita: twelve operators, one LED TV line, every shift's results.",
        "example_cue": "سنیتا LED",
        "script": "جاپانی میں Hancho کا مطلب ہے ٹیم لیڈر, یعنی پہلی سطح کا لیڈر. یہ بھرنے والا کوئی ٹول "
                  "نہیں. یہ قیادت کا نظام ہے, ایک شخص کے گرد جو وہیں قیادت کرتا ہے جہاں ویلیو بنتی ہے. "
                  "آپریٹرز کے قریب, پروسیس کے قریب, اور مسائل کے قریب. سنیتا LED TV لائن پر بارہ آپریٹرز کی "
                  "قیادت کرتی ہیں. ہر شفٹ کے نتائج ان کی ذمہ داری ہیں. تو Hancho سوچتا کیسے ہے?",
    },
    {
        "key": "p02", "num": 2, "title": "The Hancho Mindset",
        "points": [("What's the standard? What's actual?", "معیار کیا ہے"),
                   ("Where's the gap, and why?", "فرق کہاں ہے"),
                   ("Act now, then stop it repeating", "ابھی کیا کریں")],
        "example": "Sunita keeps these questions on a card in her pocket.",
        "example_cue": "سنیتا یہ سوال",
        "script": "Hancho ہر بار وہی سوال پوچھتا ہے. معیار کیا ہے? اصل میں کیا ہو رہا ہے? فرق کہاں ہے, اور "
                  "وجہ کیا تھی? ابھی کیا کریں, اور کیا بدلیں کہ یہ پھر نہ ہو? دیکھیں, کسی سوال میں الزام "
                  "نہیں. بس معیار, اصل, فرق اور ایکشن. سنیتا یہ سوال ایک چھوٹے کارڈ پر جیب میں رکھتی ہیں. "
                  "لائن کو اس کردار کی ضرورت کیوں ہے?",
    },
    {
        "key": "p03", "num": 3, "title": "Why Lines Need a Hancho",
        "points": [("Small gaps grow when leaders are far away", "جب لیڈر پروسیس سے دور ہوں"),
                   ("Faster response, clear ownership", "Hancho کا مطلب ہے"),
                   ("Daily kaizen, not just projects", "اور بہتری ہر دن ہوتی ہے")],
        "example": "Last month: a 20-TV-an-hour gap, found the next morning.",
        "example_cue": "پچھلے مہینے کا فرق یاد ہے",
        "script": "جب لیڈر پروسیس سے دور ہوں, تو چھوٹے فرق بڑھ جاتے ہیں. ڈھیلا فکسچر ڈاؤن ٹائم بن جاتا ہے. "
                  "چند نقص گاہک کی شکایت بن جاتے ہیں. Hancho کا مطلب ہے تیز ردعمل, اور ہر شفٹ پر واضح ذمہ "
                  "داری. معیار پر عمل ہوتا ہے, کیونکہ کوئی چیک کرتا ہے. اور بہتری ہر دن ہوتی ہے, صرف خاص "
                  "پروجیکٹس میں نہیں. پچھلے مہینے کا فرق یاد ہے, جو اگلی صبح ملا? Hancho کی ذمہ داری میں "
                  "ٹھیک ٹھیک کیا آتا ہے?",
    },
    {
        "key": "p04", "num": 4, "title": "What a Hancho Owns",
        "points": [("Safety and quality", "پہلے حفاظت"),
                   ("Delivery and cost", "ڈیلیوری یعنی"),
                   ("People and the process", "اور لوگ")],
        "example": "Sunita's rule: solve it, call support, or escalate. Know which.",
        "example_cue": "سنیتا نے ایک اور بات سیکھی",
        "script": "Hancho چھ شعبوں کا ذمہ دار ہے. پہلے حفاظت, پھر کوالٹی, معیار کی حفاظت اور نقص روک کر. "
                  "ڈیلیوری یعنی ہر گھنٹے پلان اور اصل کا موازنہ. لاگت یعنی اسکریپ, دوبارہ کام اور ڈاؤن ٹائم "
                  "کم کرنا. اور لوگ, اور پروسیس, ٹریننگ, اسٹینڈرڈ ورک اور لائن کی تیاری سے. سنیتا نے ایک "
                  "اور بات سیکھی. کب خود حل کریں, کب مدد بلائیں, اور کب اوپر بتائیں. ان کا دن کیسے شروع "
                  "ہوتا ہے?",
    },
    {
        "key": "p05", "num": 5, "title": "Before the Shift Starts",
        "points": [("Pre-shift readiness check", "پہلے تیاری"),
                   ("A short team briefing", "پھر مختصر بریفنگ"),
                   ("Start-up and first-piece checks", "پھر اسٹارٹ اپ چیکس")],
        "example": "Today's briefing: a model change to the 43-inch TV at 10 o'clock.",
        "example_cue": "آج کی بریفنگ",
        "script": "سنیتا کا دن لائن سے پہلے شروع ہوتا ہے. پہلے تیاری. کیا لوگ, میٹیریل, مشینیں, ٹولز اور "
                  "دستاویزات تیار ہیں? پھر مختصر بریفنگ. ہدف, کوالٹی الرٹس, حفاظتی نکات, اور پچھلی شفٹ کا "
                  "سبق. پھر اسٹارٹ اپ چیکس, پہلے پیس سمیت. آج کی بریفنگ میں ایک بڑی بات تھی. دس بجے "
                  "تینتالیس انچ TV پر ماڈل کی تبدیلی. لائن چلنے کے بعد کیا ہوتا ہے?",
    },
    {
        "key": "p06", "num": 6, "title": "During and After the Shift",
        "points": [("Hourly plan vs actual", "ہر گھنٹے"),
                   ("React to every abnormality", "وہ ہر خرابی پر ردعمل دیتی ہیں"),
                   ("Coach at the process", "وہ آپریٹرز کو پروسیس پر سکھاتی ہیں"),
                   ("A factual handover", "آخر میں")],
        "example": "Handover note: open issues, WIP, quality status, actions and owners.",
        "example_cue": "ہینڈ اوور میں",
        "script": "ہر گھنٹے وہ پلان کا اصل سے موازنہ کرتی ہیں. پیداوار, فرسٹ پاس ییلڈ, ڈاؤن ٹائم اور زیرِ "
                  "عمل کام. وہ ہر خرابی پر ردعمل دیتی ہیں, اور اسے لکھتی ہیں. وہ آپریٹرز کو پروسیس پر "
                  "سکھاتی ہیں, میٹنگ روم میں نہیں. آخر میں وہ اگلی شفٹ کو حقائق کے ساتھ چارج دیتی ہیں, "
                  "یادداشت سے نہیں. ہینڈ اوور میں کھلے مسائل, کوالٹی کی صورتحال, ایکشن اور ذمہ دار شامل "
                  "ہیں. وہ زیادہ وقت کہاں گزارتی ہیں?",
    },
    {
        "key": "p07", "num": 7, "title": "Leading at the Gemba",
        "points": [("Watch the real process and product", "وہ اصل پروسیس"),
                   ("Talk with the operator", "وہ کام کرنے والے آپریٹر سے بات کرتی ہیں"),
                   ("Ask questions, don't just give answers", "ایسے سوال پوچھتی ہیں")],
        "example": "“What should be happening? What's actually happening? What changed?”",
        "example_cue": "ان کے تین پسندیدہ سوال",
        "script": "Gemba میں, میز پر نہیں. وہ اصل پروسیس اور اصل پروڈکٹ دیکھتی ہیں. وہ کام کرنے والے آپریٹر "
                  "سے بات کرتی ہیں. وہ اصل طریقے کا معیار سے موازنہ کرتی ہیں. اور ہر جواب دینے کے بجائے, "
                  "ایسے سوال پوچھتی ہیں جو سوچ بنائیں. ان کے تین پسندیدہ سوال سادہ ہیں. کیا ہونا چاہیے? اصل "
                  "میں کیا ہو رہا ہے? اور کیا بدلا? آپ پہلے کون سا پوچھیں گے?",
    },
    {
        "key": "p08", "num": 8, "title": "Leader Standard Work",
        "points": [("Checks by frequency", "ان کے چیکس"),
                   ("Sequence, cycle time, quality points", "وہ چیک کرتی ہیں"),
                   ("Latest SOP at every station", "اور تازہ SOP")],
        "example": "Sunita's list: start of shift, every hour, every model change, end of shift.",
        "example_cue": "ان کی فہرست",
        "script": "Hancho کو بھی اسٹینڈرڈ ورک چاہیے. لیڈر اسٹینڈرڈ ورک ان کے چیکس کو وقفے کے حساب سے لکھتا "
                  "ہے. وہ کام کی ترتیب, TAKT کے مقابلے سائیکل ٹائم, اور کوالٹی پوائنٹس چیک کرتی ہیں. وہ چیک "
                  "کرتی ہیں کہ ٹولز اور فکسچر درست ہوں. اور تازہ SOP ہر اسٹیشن پر ہو, اور سمجھا گیا ہو. ان "
                  "کی فہرست شفٹ کے شروع, ہر گھنٹے, ہر ماڈل تبدیلی, اور آخر میں چلتی ہے. آپ کی فہرست میں کیا "
                  "ہوگا?",
    },
    {
        "key": "p09", "num": 9, "title": "Visual Management",
        "points": [("Plan vs actual, every hour", "ہر گھنٹے پلان اور اصل"),
                   ("Quality, downtime, open actions", "فرسٹ پاس ییلڈ"),
                   ("See, react, record, follow up", "ہر لال نمبر")],
        "example": "10 to 11 a.m.: plan 120 TVs, actual 98. Red.",
        "example_cue": "گیارہ بجے",
        "script": "لائن کو ایک نظر میں پڑھنے کے قابل بنائیں. ہر گھنٹے پلان اور اصل. فرسٹ پاس ییلڈ, بڑے نقص, "
                  "ڈاؤن ٹائم کی وجوہات, اور ذمہ داروں کے ساتھ کھلے ایکشن. مگر بورڈ سجاوٹ نہیں. ہر لال نمبر "
                  "پر ردعمل ضروری ہے. دیکھیں, ردعمل دیں, لکھیں, اور فالو اپ کریں. گیارہ بجے سنیتا کا بورڈ "
                  "لال ہو گیا. پلان, ایک سو بیس TV. اصل, اٹھانوے. انہیں پہلے کیا کرنا چاہیے?",
    },
    {
        "key": "p10", "num": 10, "title": "Abnormality Response",
        "points": [("Detect, contain, call", "فرق پکڑیں"),
                   ("Correct and confirm", "پروسیس درست کریں"),
                   ("Prevent and share", "پھر اسے دوبارہ ہونے سے روکیں")],
        "example": "Level 1: team fixes it. Level 2: call support. Level 3: escalate to management.",
        "example_cue": "تین لیول ہیں",
        "script": "واضح ردعمل اپنائیں. فرق پکڑیں, گاہک کو بچانے کے لیے اسے روکیں, اور صحیح مدد بلائیں. "
                  "پروسیس درست کریں, اور تصدیق کریں کہ پیداوار پھر ٹھیک ہے. پھر اسے دوبارہ ہونے سے روکیں, "
                  "اور سبق بانٹیں. تین لیول ہیں. لیول ایک, ٹیم خود ٹھیک کرے. لیول دو, کوالٹی, انجینئرنگ یا "
                  "مینٹیننس کو بلائیں. لیول تین, حفاظت یا گاہک کا خطرہ, فوراً اوپر بتائیں. سنیتا کا کون سا "
                  "لیول تھا?",
    },
    {
        "key": "p11", "num": 11, "title": "Sunita's Red Hour",
        "points": [("Output: 98 against 120 an hour", "پیداوار ایک سو بیس"),
                   ("First pass yield: 98.5% to 95.8%", "فرسٹ پاس ییلڈ"),
                   ("Work piling up before test", "اور ٹیسٹ اسٹیشن کے آگے")],
        "example": "It started right after the 10 o'clock model change.",
        "example_cue": "یہ سب دس بجے",
        "script": "انہوں نے یہ دیکھا. پیداوار ایک سو بیس کے پلان کے مقابلے, گھٹ کر اٹھانوے TV فی گھنٹہ رہ "
                  "گئی تھی. فرسٹ پاس ییلڈ تقریباً تین پوائنٹ گر گئی تھی. اور ٹیسٹ اسٹیشن کے آگے کام جمع ہو "
                  "رہا تھا. تین نمبر, سب غلط سمت میں. یہ سب دس بجے کی ماڈل تبدیلی کے فوراً بعد شروع ہوا. "
                  "کیا آپ پہلے ٹیسٹ اسٹیشن جائیں گے?",
    },
    {
        "key": "p12", "num": 12, "title": "Contain, Then Go and See",
        "points": [("Hold the suspect TVs", "پہلے انہوں نے"),
                   ("Find the bottleneck station", "رکاوٹ ڈھونڈی"),
                   ("Compare method with standard", "طریقے کا معیار سے موازنہ کیا")],
        "example": "Station 6: on the new model, the panel cable took a new path, and operators bent it by "
                   "hand.",
        "example_cue": "اسٹیشن چھ پر",
        "script": "ابھی نہیں. پہلے انہوں نے دس بجے سے ہر مشکوک TV روک لیا. گاہک محفوظ. پھر وہ لائن پر چلیں, "
                  "اور ٹیسٹ سے پہلے رکاوٹ ڈھونڈی. انہوں نے ہر اسٹیشن پر طریقے کا معیار سے موازنہ کیا. "
                  "اسٹیشن چھ پر نئے ماڈل کی پینل کیبل کا راستہ الگ تھا. فکسچر ابھی بھی پرانا راستہ دکھاتا "
                  "تھا. تو آپریٹرز ہاتھ سے کیبل موڑتے, اور کچھ ٹھیک نہ بیٹھتیں. کیا یہ لیول ایک تھا?",
    },
    {
        "key": "p13", "num": 13, "title": "Call, Correct, Confirm",
        "points": [("Level 2: call engineering", "انجینئرنگ کو بلایا"),
                   ("Correct the fixture, update the SOP", "کیبل گائیڈ ٹھیک کی"),
                   ("Confirm over several cycles", "کئی سائیکلز پر تصدیق کی")],
        "example": "By 1 p.m.: 120 TVs an hour, first pass yield 98.6%.",
        "example_cue": "ایک بجے تک",
        "script": "یہ لیول دو تھا. انہوں نے حقائق, تصاویر اور خراب یونٹس کے ساتھ انجینئرنگ کو بلایا. "
                  "انجینئرنگ نے نئے ماڈل کے لیے کیبل گائیڈ ٹھیک کی, اور SOP اپڈیٹ ہوا. سنیتا نے کئی سائیکلز "
                  "پر تصدیق کی, صرف ایک اچھے TV پر نہیں. ایک بجے تک لائن پھر ایک سو بیس فی گھنٹہ پر تھی. "
                  "فرسٹ پاس ییلڈ اٹھانوے اعشاریہ چھ تھی. کس نے یقینی بنایا کہ ہر شفٹ کو پتا ہو?",
    },
    {
        "key": "p14", "num": 14, "title": "Building People",
        "points": [("Explain, show, practice, verify", "سمجھائیں, کر کے دکھائیں"),
                   ("Certify critical skills", "اہم مہارتیں سرٹیفائی کریں"),
                   ("Cross-train for cover", "کراس ٹریننگ کریں")],
        "example": "Sunita trained two operators on the new cable routing before the night shift.",
        "example_cue": "سنیتا نے رات کی شفٹ",
        "script": "Hancho صلاحیت بناتا ہے, انحصار نہیں. ٹریننگ کا سادہ طریقہ رکھیں. سمجھائیں, کر کے "
                  "دکھائیں, مشق کرائیں, پھر جانچیں. اکیلے کام سے پہلے اہم مہارتیں سرٹیفائی کریں. کراس "
                  "ٹریننگ کریں, تاکہ ایک غیر حاضری لائن نہ روکے. اور صرف کام نہیں, مسئلہ حل کرنا بھی "
                  "سکھائیں. سنیتا نے رات کی شفٹ سے پہلے دو آپریٹرز کو کیبل کا نیا راستہ سکھایا. کیا آپ کی "
                  "لائن آپ کے بغیر چل سکتی ہے?",
    },
    {
        "key": "p15", "num": 15, "title": "Measure It, Then Start",
        "points": [("KPIs hourly, daily, weekly", "پیداوار اور ڈاؤن ٹائم"),
                   ("Audit to coach, not to blame", "آڈٹ ٹیم کو سکھانے"),
                   ("A 30-day plan", "یہ رہا تیس دن کا پلان")],
        "example": "Week 1 roles · week 2 hourly board · week 3 skills · week 4 audit and review.",
        "example_cue": "یہ رہا تیس دن کا پلان",
        "script": "نتائج اور نظم و ضبط, دونوں ناپیں. پیداوار اور ڈاؤن ٹائم ہر گھنٹے دیکھیں, کوالٹی روزانہ, "
                  "اور مہارتیں اور کائزن ہفتہ وار. نظم و ضبط کے بغیر ہرا نمبر قائم نہیں رہتا. آڈٹ ٹیم کو "
                  "سکھانے کے لیے کریں, لوگوں کو پکڑنے کے لیے نہیں. یہ رہا تیس دن کا پلان. پہلا ہفتہ, کردار "
                  "اور لیڈر اسٹینڈرڈ ورک طے کریں. دوسرا ہفتہ, ہر گھنٹے کا بورڈ شروع کریں. تیسرا ہفتہ, "
                  "مہارتیں اور کوچنگ. چوتھا ہفتہ, آڈٹ اور جائزہ. آپ کس ہفتے سے شروع کریں گے?",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Team leader", "sub": "班長", "icon": "person", "with": 0},
        {"label": "A system", "icon": "gear", "with": 1},
        {"label": "At the gemba", "icon": "walk", "tone": "good", "with": 2}]},
    "p02": {"type": "steps", "items": [
        {"label": "Standard?", "with": 0}, {"label": "Actual?", "with": 0},
        {"label": "Gap and cause?", "with": 1}, {"label": "Act and prevent", "with": 2}]},
    "p03": {"type": "versus", "items": [
        {"label": "Leader far away", "sub": "Gap found next morning", "icon": "clock", "tone": "bad", "with": 0},
        {"label": "Hancho on the line", "sub": "Gap found this hour", "icon": "person", "tone": "good", "with": 1}]},
    "p04": {"type": "icons", "items": [
        {"label": "Safety", "icon": "shield", "with": 0},
        {"label": "Quality", "icon": "check", "with": 0},
        {"label": "Delivery", "icon": "calendar", "with": 1},
        {"label": "Cost", "icon": "scale", "with": 1},
        {"label": "People", "icon": "person", "with": 2},
        {"label": "Process", "icon": "clipboard", "with": 2}]},
    "p05": {"type": "flow", "items": [
        {"label": "Readiness", "sub": "People, material, tools", "icon": "clipboard", "with": 0},
        {"label": "Briefing", "sub": "Target, alerts, learning", "icon": "person", "with": 1},
        {"label": "Start-up checks", "sub": "First piece", "icon": "check", "tone": "good", "with": 2}]},
    "p06": {"type": "timeline", "items": [
        {"label": "Plan vs actual", "sub": "Hourly", "icon": "clock", "with": 0},
        {"label": "React, coach", "sub": "All shift", "icon": "hand", "with": 1},
        {"label": "Handover", "sub": "End of shift", "icon": "clipboard", "tone": "good", "with": 3}]},
    "p07": {"type": "icons", "items": [
        {"label": "Watch", "icon": "search", "with": 0},
        {"label": "Talk", "icon": "person", "with": 1},
        {"label": "Ask, don't tell", "icon": "key", "tone": "good", "with": 2}]},
    "p08": {"type": "doc", "items": [
        {"label": "Start of shift: readiness", "icon": "calendar", "with": "example"},
        {"label": "Hourly: plan vs actual", "icon": "clock", "with": "example"},
        {"label": "Model change: first piece", "icon": "check", "with": "example"},
        {"label": "End of shift: handover", "icon": "clipboard", "with": "example"}]},
    "p09": {"type": "bars", "label": "", "note": "10–11 a.m.: plan vs actual", "with": "example", "items": [
        {"label": "Plan", "value": 120, "tone": "good", "with": "example"},
        {"label": "Actual", "value": 98, "tone": "bad", "with": "example"}]},
    "p10": {"type": "ladder", "top": "LEVEL 3", "bottom": "LEVEL 1", "items": [
        {"label": "Safety or customer risk: escalate now", "icon": "warning", "tone": "bad", "with": "example"},
        {"label": "Call support functions", "icon": "person", "with": "example"},
        {"label": "Team restores the standard", "icon": "hand", "tone": "good", "with": "example"}]},
    "p11": {"type": "icons", "items": [
        {"label": "98 vs 120 an hour", "icon": "chartDown", "tone": "bad", "with": 0},
        {"label": "FPY 98.5% → 95.8%", "icon": "test", "tone": "bad", "with": 1},
        {"label": "WIP before test", "icon": "stack", "tone": "bad", "with": 2}]},
    "p12": {"type": "flow", "items": [
        {"label": "Hold suspect TVs", "icon": "lock", "with": 0},
        {"label": "Find the bottleneck", "icon": "search", "with": 1},
        {"label": "Station 6: cable path changed", "icon": "wrench", "tone": "bad", "with": "example"}]},
    "p13": {"type": "compare", "before": {"label": "11 a.m.", "value": 98}, "after": {"label": "1 p.m.", "value": 120},
            "unit": "TVs an hour", "note": "First pass yield back to 98.6%", "with": "example"},
    "p14": {"type": "steps", "items": [
        {"label": "Explain", "with": 0}, {"label": "Demonstrate", "with": 0},
        {"label": "Practice", "with": 0}, {"label": "Verify", "with": 1}]},
    "p15": {"type": "timeline", "items": [
        {"label": "Roles, leader standard work", "sub": "Week 1", "icon": "clipboard", "with": 2},
        {"label": "Hourly board", "sub": "Week 2", "icon": "chartUp", "with": 2},
        {"label": "Skills, coaching", "sub": "Week 3", "icon": "person", "with": 2},
        {"label": "Audit, review", "sub": "Week 4", "icon": "check", "tone": "good", "with": 2}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "A Hancho's job is mainly to…",
        "options": ["Fill in the shift report at the end of the day",
                    "Lead at the gemba: keep the standard, react to gaps, develop people",
                    "Do the hardest station personally, every shift"],
        "correct": 1,
        "explanation": "A Hancho leads where the value is made: protecting the standard, responding to "
                       "abnormalities fast and building the team's capability. Reports and covering stations "
                       "aren't the core of the role.",
        "q_script": "فوری جانچ. Hancho کا اصل کام کیا ہے? چند سیکنڈ سوچیں.",
        "a_script": "دوسرا جواب. Gemba میں قیادت کریں. معیار قائم رکھیں, فرق پر ردعمل دیں, اور اپنے لوگوں کو "
                    "آگے بڑھائیں.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "The hourly board turns red and suspect units may have a safety risk. Which response "
                    "level?",
        "options": ["Level 1: the team fixes it quietly",
                    "Level 2: call maintenance when they're free",
                    "Level 3: contain and escalate to management immediately"],
        "correct": 2,
        "explanation": "Safety or customer risk is level 3: contain the units and escalate immediately. Don't "
                       "wait to see if the team can handle it.",
        "q_script": "ایک اور, اور یہ ایک صورتحال ہے. ہر گھنٹے کا بورڈ لال ہو جاتا ہے, اور مشکوک یونٹس میں "
                    "حفاظت کا خطرہ ہو سکتا ہے. یہ کون سا ردعمل لیول ہے? ذرا سوچیں.",
        "a_script": "لیول تین. یونٹس روکیں, اور فوراً انتظامیہ کو بتائیں. حفاظت کا خطرہ کبھی انتظار نہیں "
                    "کرتا.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
