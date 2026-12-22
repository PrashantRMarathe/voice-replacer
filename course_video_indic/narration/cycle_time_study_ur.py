"""cycle_time_study in Urdu, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Urdu neural female voice (ur-PK-UzmaNeural).

  bash tools/build_hindi.sh cycle_time_study_ur --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "ct_ur"
NAME = "cycle_time_study_ur"
LANG = "ur"
VOICE = "ur-PK-UzmaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Urdu script for the voice. Longest first.
SPOKEN = {
    "Cycle Time Study": "سائیکل ٹائم اسٹڈی",
    "Design Thinking": "ڈیزائن تھنکنگ",
    "Gemba": "گیمبا",
    "TAKT": "ٹیکٹ",
    "ECRS": "ای سی آر ایس",
    "UPH": "یو پی ایچ",
    "FPY": "ایف پی وائی",
    "SOP": "ایس او پی",
    "ESD": "ای ایس ڈی",
    "A": "اے",
    "C": "سی",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "رپورٹ کہتی تھی کہ ہر اسٹیشن چوبیس سیکنڈ سے تیز ہے. پھر بھی مانیٹر لائن ہر شفٹ میں گھنٹے "
    "کا ہدف چوک جاتی. تو غلط نمبر کس کے تھے? جانی پہچانی بات ہے نا? اس سبق میں آپ Cycle Time "
    "Study سیکھیں گے. آپ دیکھیں گے کہ اسٹیشن کا وقت صحیح کیسے ناپیں, اصل رکاوٹ کیسے ڈھونڈیں, "
    "اور لوگوں کو تیز دوڑائے بغیر اسے کیسے ٹھیک کریں. ہم مانیٹر اسمبلی لائن کے پروسیس انجینئر "
    "عمران کو دیکھیں گے."
)
OUTRO_SCRIPT = (
    "تو تین باتیں یاد رکھیں. پہلے حد طے کریں, ورنہ آپ کے نمبر ملائے نہیں جا سکتے. صرف اوسط "
    "نہیں, پھیلاؤ دیکھیں. اور رکاوٹ پر طریقہ ٹھیک کریں, کوالٹی چیک چھوڑ کر کبھی نہیں. اس ہفتے "
    "کا کام یہ ہے. ایک اسٹیشن پر دس سائیکل ناپیں, اور سب سے لمبے کو TAKT سے ملائیں. یہ سبق "
    "مکمل کرنے پر شاباش. اگلے سبق میں آپ Design Thinking سیکھیں گے."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Cycle Time Is",
        "points": [("Time between completed units", "کے بیچ کا وقت"),
                   ("At a defined boundary", "اس حد پر ناپا جاتا ہے جو آپ طے کریں"),
                   ("Under stated conditions", "ان حالات میں جو آپ بتائیں")],
        "example": "The report said station C took 21 seconds. Imran's stopwatch said 28.",
        "example_cue": "رپورٹ کہتی تھی",
        "script": "پہلے ایک صاف تعریف. سائیکل ٹائم ایک مکمل یونٹ اور اگلے کے بیچ کا وقت ہے. یہ اس حد پر "
                  "ناپا جاتا ہے جو آپ طے کریں, ان حالات میں جو آپ بتائیں. آسان لگتا ہے نا? مگر ایسا نہیں. "
                  "رپورٹ کہتی تھی کہ ڈسپلے ٹیسٹ اسٹیشن اکیس سیکنڈ لیتا ہے. عمران نے اسٹاپ واچ سے ناپا تو "
                  "اٹھائیس نکلا. دونوں نمبر ایماندار تھے. تو دونوں سچ کیسے ہیں?",
    },
    {
        "key": "p02", "num": 2, "title": "Boundaries Matter",
        "points": [("Manual time: hands-on work", "مینوئل ٹائم ہاتھ کا کام ہے"),
                   ("Machine time: test, dispense, cure", "مشین ٹائم خودکار ہے"),
                   ("Station cycle: the real repeat interval", "اسٹیشن سائیکل اصل دہرانے کا وقفہ ہے"),
                   ("Same boundary, or no comparison", "اگر دو ٹیمیں الگ حدیں لیں")],
        "example": "21 seconds came from old standard times. 28 seconds was the real unit-to-unit interval.",
        "example_cue": "رپورٹ نے پرانے معیاری وقت لیے",
        "script": "کیونکہ دونوں نے الگ چیزیں ناپیں. مینوئل ٹائم ہاتھ کا کام ہے, جیسے کسنا اور جوڑنا. مشین "
                  "ٹائم خودکار ہے, جیسے ٹیسٹ یا سکھانا. اسٹیشن سائیکل اصل دہرانے کا وقفہ ہے, اوورلیپ سمیت. "
                  "انہیں بس جوڑا نہیں جا سکتا. رپورٹ نے پرانے معیاری وقت لیے, بغیر دوبارہ کوشش یا انتظار "
                  "کے. عمران نے ایک تیار مانیٹر سے اگلے تک وقت ناپا. اگر دو ٹیمیں الگ حدیں لیں, تو ان کے "
                  "نمبر ملائے نہیں جا سکتے. تو آپ کے گاہک کے لیے کون سا نمبر اہم ہے?",
    },
    {
        "key": "p03", "num": 3, "title": "Cycle Time vs TAKT, Lead Time, UPH",
        "points": [("Cycle time: how often you finish one", "سائیکل ٹائم پوچھتا ہے"),
                   ("TAKT: the pace demand needs", "TAKT پوچھتا ہے"),
                   ("Lead time: order to finish, with waiting", "لیڈ ٹائم آرڈر سے تکمیل تک کا پورا سفر ہے"),
                   ("UPH: good units per hour", "UPH فی گھنٹہ اچھے یونٹ گنتا ہے")],
        "example": "Imran's line: TAKT 24 seconds, so it needs 150 monitors an hour.",
        "example_cue": "عمران کی لائن پر",
        "script": "چار پیمانے ملتے جلتے لگتے ہیں, مگر الگ سوالوں کا جواب دیتے ہیں. سائیکل ٹائم پوچھتا ہے, "
                  "ایک کتنی دیر میں بنتا ہے? TAKT پوچھتا ہے, مانگ کو کون سی رفتار چاہیے? لیڈ ٹائم آرڈر سے "
                  "تکمیل تک کا پورا سفر ہے, انتظار سمیت. یہ دنوں کا ہو سکتا ہے, چاہے سائیکل سیکنڈوں کا ہو. "
                  "UPH فی گھنٹہ اچھے یونٹ گنتا ہے. عمران کی لائن پر TAKT چوبیس سیکنڈ ہے. یعنی گھنٹے میں ایک "
                  "سو پچاس مانیٹر. آپ ان میں سے کیا ٹریک کرتے ہیں?",
    },
    {
        "key": "p04", "num": 4, "title": "Comparing With TAKT",
        "points": [("Above TAKT: a capacity shortfall", "اگر سائیکل ٹائم"),
                   ("Equal to TAKT: no headroom", "اگر برابر ہے"),
                   ("Below TAKT: headroom, don't overproduce", "اگر کم ہے")],
        "example": "Station C at 28 seconds sits 4 seconds above a 24-second TAKT.",
        "example_cue": "عمران کا ڈسپلے ٹیسٹ اسٹیشن",
        "script": "اب اپنے سائیکل کو TAKT سے ملائیں. اگر سائیکل ٹائم TAKT سے زیادہ ہے, تو وہ اسٹیشن ساتھ "
                  "نہیں چل سکتا. آپ کے پاس گنجائش کم ہے. اگر برابر ہے, تو کسی رکاوٹ یا ڈاؤن ٹائم کی جگہ "
                  "نہیں. اگر کم ہے, تو آپ کے پاس گنجائش ہے. مگر اس سے زیادہ پیداوار نہ کریں. عمران کا ڈسپلے "
                  "ٹیسٹ اسٹیشن اٹھائیس سیکنڈ پر تھا. یعنی ہر سائیکل میں TAKT سے چار سیکنڈ زیادہ. تو بھروسے "
                  "والی اسٹڈی کیسے کریں?",
    },
    {
        "key": "p05", "num": 5, "title": "Preparing the Study",
        "points": [("A clear purpose and station", "اسٹیشن چنیں"),
                   ("Record the conditions", "حالات لکھیں"),
                   ("Normal cycles only, delays logged", "اسٹارٹ اپ, چینج اوور اور دوبارہ کام کو"),
                   ("Explain it to the operator", "اور آپریٹر کو بتائیں")],
        "example": "Imran's goal: measure station C's repeat interval to check capacity against TAKT.",
        "example_cue": "عمران کا مقصد",
        "script": "اچھی اسٹڈی ایک مقصد سے شروع ہوتی ہے. اسٹیشن چنیں, شاید کوئی مشکوک رکاوٹ, یا بہت بدلنے "
                  "والا. حالات لکھیں. یعنی ماڈل, آپریٹر, شفٹ اور اوزار. اسٹارٹ اپ, چینج اوور اور دوبارہ کام "
                  "کو عام سائیکلوں سے الگ رکھیں. اور آپریٹر کو بتائیں کہ آپ کیوں آئے ہیں. آپ پروسیس دیکھ "
                  "رہے ہیں, انہیں پرکھ نہیں رہے. عمران کا مقصد ایک جملہ تھا. اسٹیشن C کو TAKT سے ملاؤ. کام "
                  "کو توڑنے کے لیے تیار?",
    },
    {
        "key": "p06", "num": 6, "title": "Breaking Down the Elements",
        "points": [("Split work into visible elements", "کام کو ایسے چھوٹے حصوں میں بانٹیں"),
                   ("Clear start and finish for each", "ہر حصے کا صاف آغاز اور اختتام ہو"),
                   ("Waiting recorded separately", "انتظار کو ہاتھ کے کام سے الگ لکھیں"),
                   ("Never cut quality or safety checks", "کبھی نہ ہٹائیں")],
        "example": "Station C: load 4 s, scan label 3 s, display test 13 s, serial label 4 s, unload 3 s, "
                   "waiting 1 s.",
        "example_cue": "عمران نے اسٹیشن",
        "script": "کام کو ایسے چھوٹے حصوں میں بانٹیں جو نظر آئیں. ہر حصے کا صاف آغاز اور اختتام ہو, تاکہ "
                  "کچھ دو بار نہ گنا جائے. انتظار کو ہاتھ کے کام سے الگ لکھیں. پھر ہر قدم کو قدر بڑھانے "
                  "والا, ضروری, یا خالص ضیاع میں بانٹیں. کوئی ضروری کوالٹی یا حفاظتی چیک کبھی نہ ہٹائیں. "
                  "عمران نے اسٹیشن C کو چھ حصوں میں بانٹا. لوڈ, لیبل اسکین, ڈسپلے ٹیسٹ, سیریل لیبل, ان لوڈ, "
                  "اور تھوڑا انتظار. آپ پہلے کہاں دیکھیں گے?",
    },
    {
        "key": "p07", "num": 7, "title": "The Stopwatch Sheet",
        "points": [("Time repeated cycles, not one", "لگاتار کئی سائیکل ناپیں"),
                   ("Average: 28 s. Range: 26 to 32 s", "اوسط اٹھائیس سیکنڈ تھا"),
                   ("Log every abnormal cycle", "ہر غیر معمولی سائیکل")],
        "example": "The longest cycle: 32 seconds, when the label scan failed twice.",
        "example_cue": "سب سے لمبا سائیکل",
        "script": "ایک اچھے دکھنے والے سائیکل پر کبھی بھروسہ نہ کریں. لگاتار کئی سائیکل ناپیں. عمران نے دس "
                  "ناپے. اوسط اٹھائیس سیکنڈ تھا. مگر پھیلاؤ چھبیس سے بتیس تک تھا. ہر غیر معمولی سائیکل اس "
                  "کی وجہ کے ساتھ لکھیں, صرف نمبر نہیں. سب سے لمبا سائیکل تب آیا جب لیبل اسکین دو بار فیل "
                  "ہوا. اکیلا اوسط یہ چھپا دیتا. آپ کا سب سے لمبا سائیکل کیا چھپا رہا ہے?",
    },
    {
        "key": "p08", "num": 8, "title": "Calculating Capacity",
        "points": [("Hourly output = 3,600 ÷ cycle time", "فی گھنٹہ پیداوار ہے"),
                   ("Station C: about 129 an hour", "اٹھائیس سیکنڈ پر"),
                   ("Stations needed = work content ÷ TAKT", "کتنے اسٹیشن چاہئیں")],
        "example": "Demand needs 150 an hour. Station C makes about 129. That's the gap.",
        "example_cue": "مانگ ایک سو پچاس کی ہے",
        "script": "اب وقت کو گنجائش میں بدلیں. فی گھنٹہ پیداوار ہے گھنٹے کے سیکنڈ, تقسیم سائیکل ٹائم. "
                  "اٹھائیس سیکنڈ پر اسٹیشن C گھنٹے میں تقریباً ایک سو انتیس مانیٹر بناتا ہے. مانگ ایک سو "
                  "پچاس کی ہے. یہی فرق ہے, سیدھے نمبروں میں. کتنے اسٹیشن چاہئیں, یہ جاننے کے لیے کل کام کو "
                  "TAKT سے تقسیم کریں, پھر اوپر گول کریں. ہر مفروضہ لکھیں. کیا آپ کا پلان وقفوں کے بعد کا "
                  "خالص وقت لیتا ہے?",
    },
    {
        "key": "p09", "num": 9, "title": "Variation Matters",
        "points": [("Averages hide long cycles", "اوسط وہ لمبے سائیکل چھپاتے ہیں"),
                   ("Plot cycles in time order", "اپنے سائیکل وقت کی ترتیب میں"),
                   ("Never delete long cycles to look good", "کبھی نہ مٹائیں"),
                   ("Report spread and % over TAKT", "عام وقت, پھیلاؤ")],
        "example": "Station C: 3 of 10 cycles ran 30 seconds or more.",
        "example_cue": "اسٹیشن C پر",
        "script": "ایک جال ہے. دو اسٹیشنوں کا اوسط ایک ہو سکتا ہے, اور رویہ بالکل الگ. اوسط وہ لمبے سائیکل "
                  "چھپاتے ہیں جو قطار بناتے ہیں. تو اپنے سائیکل وقت کی ترتیب میں چارٹ پر لگائیں. ملانے سے "
                  "پہلے انہیں ماڈل اور شفٹ کے حساب سے الگ کریں. اوسط بہتر کرنے کے لیے لمبے سائیکل کبھی نہ "
                  "مٹائیں. ان کی چھان بین کریں. عام وقت, پھیلاؤ, اور TAKT سے کتنی بار اوپر گئے, یہ رپورٹ "
                  "کریں. اسٹیشن C پر دس میں سے تین سائیکل تیس سیکنڈ یا زیادہ چلے. جانی پہچانی بات ہے نا?",
    },
    {
        "key": "p10", "num": 10, "title": "Finding the Bottleneck",
        "points": [("The slowest station sets the pace", "سب سے سست اسٹیشن"),
                   ("Look for queues before, idle after", "اس کے آگے بنتی قطار"),
                   ("Fix the constraint first", "پہلے رکاوٹ ٹھیک کریں")],
        "example": "Stations A 19 s, B 22 s, C 28 s, D 21 s. Station C caps the line.",
        "example_cue": "عمران نے چاروں اسٹیشن ناپے",
        "script": "تو آپ کی لائن کو اصل میں کون سا اسٹیشن روکتا ہے? سب سے سست اسٹیشن عموماً رفتار طے کرتا "
                  "ہے. اس کے آگے بنتی قطار, اور اس کے بعد انتظار کرتے لوگ دیکھیں. عمران نے چاروں اسٹیشن "
                  "ناپے. اسٹینڈ اور کور, بورڈ فٹ, ڈسپلے ٹیسٹ اور پیکنگ. صرف ڈسپلے ٹیسٹ TAKT سے اوپر تھا. "
                  "پہلے رکاوٹ ٹھیک کریں. کسی اور اسٹیشن کو تیز کرنے سے بس زیر عمل کام کا ڈھیر بڑھتا ہے. تو "
                  "اسٹیشن C سست کیوں تھا?",
    },
    {
        "key": "p11", "num": 11, "title": "Why Is It Slow?",
        "points": [("Go and see: the real station", "عمران Gemba گئے"),
                   ("Method, design, machine or waiting?", "سست اسٹیشن طریقے کا مسئلہ ہو سکتا ہے"),
                   ("Check retries, alarms and timestamps", "انہوں نے اسکین کی دوبارہ کوششیں")],
        "example": "Label scan retries, and a serial label applied at the test station itself.",
        "example_cue": "انہیں دو چیزیں ملیں",
        "script": "عمران Gemba گئے, اور اصل اسٹیشن دیکھا. سست اسٹیشن طریقے کا مسئلہ ہو سکتا ہے, ڈیزائن کا "
                  "مسئلہ, سست مشین, یا بس انتظار. ہر ایک کا علاج الگ ہے. انہوں نے اسکین کی دوبارہ کوششیں, "
                  "الارم کوڈ اور ٹیسٹ کے اوقات دیکھے. انہیں دو چیزیں ملیں. لیبل ترچھے لگے تھے, تو اسکینر "
                  "اکثر چوک جاتا. اور آپریٹر سیریل لیبل بھی وہیں, سائیکل کے اندر لگاتا تھا. آپ کیا آزمائیں "
                  "گے?",
    },
    {
        "key": "p12", "num": 12, "title": "Improve the Method",
        "points": [("Eliminate, Combine, Rearrange, Simplify", "ECRS سوچیں"),
                   ("Simple, low-cost fixes first", "پھر سادہ, سستے حل دیکھیں"),
                   ("Never skip tests to save time", "سائیکل کبھی نہ گھٹائیں")],
        "example": "A label guide straightens every label. The scanner reads first time.",
        "example_cue": "عمران نے ایک چھوٹا لیبل گائیڈ لگایا",
        "script": "کسی کو تیز چلنے کا کہنے سے پہلے طریقہ ٹھیک کریں. ECRS سوچیں. ختم کریں, ملائیں, ترتیب "
                  "بدلیں اور آسان کریں. پھر سادہ, سستے حل دیکھیں, جیسے گائیڈ, فیڈر اور بارکوڈ چیک. مگر "
                  "ٹیسٹ, ٹارک چیک یا ESD کنٹرول چھوڑ کر سائیکل کبھی نہ گھٹائیں. یہ بہتری نہیں. عمران نے ایک "
                  "چھوٹا لیبل گائیڈ لگایا. اب ہر لیبل سیدھا لگتا ہے, اور اسکینر پہلی بار میں پڑھ لیتا ہے. "
                  "اور سیریل لیبل کا کیا?",
    },
    {
        "key": "p13", "num": 13, "title": "Rebalancing the Line",
        "points": [("Move work to stations with spare time", "کام فالتو وقت والے اسٹیشنوں پر منتقل کریں"),
                   ("Keep sequence, skills and checks", "نئے اسٹیشن پر ترتیب"),
                   ("No new walking or ergonomic risk", "اور یقینی بنائیں")],
        "example": "Serial label moved to station A: A 23 s, C 23 s. Every station now sits below TAKT.",
        "example_cue": "عمران نے سیریل لیبل",
        "script": "اب لائن کو دوبارہ متوازن کریں. کام فالتو وقت والے اسٹیشنوں پر منتقل کریں, مگر صرف اگر "
                  "محفوظ ہو. نئے اسٹیشن پر ترتیب, اوزار, مہارت اور چیک دیکھیں. اور یقینی بنائیں کہ چلنا, "
                  "تھکن یا خرابی کا خطرہ نہ بڑھے. عمران نے سیریل لیبل اسٹیشن A پر منتقل کیا. اسٹیشن A تئیس "
                  "سیکنڈ پر گیا. اسٹیشن C تئیس پر آ گیا. اب ہر اسٹیشن TAKT سے نیچے ہے. کیا کہانی ختم?",
    },
    {
        "key": "p14", "num": 14, "title": "Prove It, Then Standardize",
        "points": [("Trial across shifts and models", "آزمائش شفٹوں اور ماڈلوں میں چلائیں"),
                   ("Compare spread, FPY and output", "پھیلاؤ, فرسٹ پاس ییلڈ اور پیداوار ملائیں"),
                   ("Update standard work and train", "معیاری کام اپ ڈیٹ کریں"),
                   ("Escalate drift fast", "ایک ٹرگر رکھیں")],
        "example": "Trigger: 3 cycles in a row over TAKT means the team leader checks the station.",
        "example_cue": "عمران کا ٹرگر",
        "script": "ابھی نہیں. ایک تیز صبح کچھ ثابت نہیں کرتی. آزمائش شفٹوں اور ماڈلوں میں چلائیں. صرف اوسط "
                  "نہیں, پھیلاؤ, فرسٹ پاس ییلڈ اور پیداوار ملائیں. اگر کوالٹی قائم رہے, تو معیاری کام اپ "
                  "ڈیٹ کریں اور ہر شفٹ کو تربیت دیں. ایک ٹرگر رکھیں, تاکہ بھٹکاؤ جلد پکڑا جائے. عمران کا "
                  "ٹرگر سادہ تھا. لگاتار تین سائیکل TAKT سے اوپر, اور ٹیم لیڈر اسٹیشن چیک کرے. آپ کا کون "
                  "چیک کرے گا?",
    },
    {
        "key": "p15", "num": 15, "title": "Your 30-Day Plan",
        "points": [("Week 1: define and baseline", "پہلے ہفتے میں"),
                   ("Week 2: find the bottleneck", "دوسرے ہفتے میں"),
                   ("Week 3: trial one countermeasure", "تیسرے ہفتے میں"),
                   ("Week 4: verify, standardize, train", "چوتھے ہفتے میں")],
        "example": "Imran's line now meets 150 monitors an hour, with first pass yield unchanged.",
        "example_cue": "عمران کی لائن اب",
        "script": "اب آپ کی باری. یہ رہا تیس دن کا سادہ پلان. پہلے ہفتے میں, ایک اسٹیشن کی حد طے کریں, اور "
                  "کم از کم دس سائیکل ناپیں. دوسرے ہفتے میں, رکاوٹ اور اس کی وجوہات ڈھونڈیں. تیسرے ہفتے "
                  "میں, ایک حل آزمائیں. چوتھے ہفتے میں, اس کی تصدیق کریں, SOP اپ ڈیٹ کریں, اور تربیت دیں. "
                  "عمران کی لائن اب گھنٹے میں ایک سو پچاس پورے کرتی ہے, اور فرسٹ پاس ییلڈ نہیں ہلی. آپ پہلے "
                  "کس اسٹیشن کا وقت ناپیں گے?",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Unit to unit", "icon": "sequence", "with": 0},
        {"label": "Defined boundary", "icon": "pin", "with": 1},
        {"label": "Stated conditions", "icon": "clipboard", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "21 s", "sub": "The report", "icon": "clipboard", "with": "example"},
            {"label": "28 s", "sub": "Imran's stopwatch", "icon": "clock", "with": "example"}]}},
    "p02": {"type": "icons", "items": [
        {"label": "Manual", "sub": "Hands-on work", "icon": "hand", "with": 0},
        {"label": "Machine", "sub": "Test, dispense, cure", "icon": "gear", "with": 1},
        {"label": "Station cycle", "sub": "Real repeat interval", "icon": "clock", "tone": "good", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Old standard times", "sub": "21 seconds", "icon": "clipboard", "with": "example"},
            {"label": "Unit to unit", "sub": "28 seconds", "icon": "sequence", "tone": "good", "with": "example"}]}},
    "p03": {"type": "icons", "items": [
        {"label": "Cycle time", "sub": "How often you finish", "icon": "clock", "with": 0},
        {"label": "TAKT", "sub": "Pace demand needs", "icon": "wave", "with": 1},
        {"label": "Lead time", "sub": "Order to finish", "icon": "calendar", "with": 2},
        {"label": "UPH", "sub": "Good units per hour", "icon": "count", "with": 3}],
        "then": {"type": "stat", "value": 150, "icon": "count", "label": "monitors an hour needed",
                 "unit": "TAKT 24 seconds", "with": "example"}},
    "p04": {"type": "ladder", "top": "SHORTFALL", "bottom": "HEADROOM", "items": [
        {"label": "Above TAKT", "icon": "warning", "tone": "bad", "with": 0},
        {"label": "Equal to TAKT", "icon": "scale", "with": 1},
        {"label": "Below TAKT", "icon": "check", "tone": "good", "with": 2}],
        "then": {"type": "bars", "label": "TAKT", "value": 24, "suffix": " s", "with": "example", "items": [
            {"label": "Station C", "value": 28, "tone": "bad", "with": "example"}]}},
    "p05": {"type": "flow", "items": [
        {"label": "Purpose and station", "icon": "pin", "with": 0},
        {"label": "Conditions", "icon": "clipboard", "with": 1},
        {"label": "Normal cycles only", "icon": "clock", "with": 2},
        {"label": "Explain to operator", "icon": "person", "tone": "good", "with": 3}]},
    "p06": {"type": "bars", "label": "", "note": "Station C elements: 28 s in total", "with": "example", "items": [
        {"label": "Load", "value": 4, "with": "example"},
        {"label": "Scan", "value": 3, "with": "example"},
        {"label": "Test", "value": 13, "with": "example"},
        {"label": "Serial label", "value": 4, "with": "example"},
        {"label": "Unload", "value": 3, "with": "example"},
        {"label": "Wait", "value": 1, "tone": "bad", "with": "example"}]},
    "p07": {"type": "bars", "label": "", "note": "Ten cycles timed at station C (seconds)", "items": [
        {"label": "Fastest", "value": 26, "tone": "good", "with": 1},
        {"label": "Average", "value": 28, "with": 1},
        {"label": "Slowest", "value": 32, "tone": "bad", "with": "example"}]},
    "p08": {"type": "compare", "before": {"label": "Station C", "value": 129}, "after": {"label": "Demand", "value": 150},
            "unit": "monitors an hour", "note": "3,600 ÷ 28 ≈ 129", "with": 1},
    "p09": {"type": "icons", "items": [
        {"label": "Averages hide", "icon": "search", "tone": "bad", "with": 0},
        {"label": "Time order", "icon": "chartUp", "with": 1},
        {"label": "Keep long cycles", "icon": "lock", "with": 2},
        {"label": "Spread, % over TAKT", "icon": "scale", "with": 3}],
        "then": {"type": "stat", "value": 3, "suffix": " / 10", "icon": "clock", "label": "cycles at 30 seconds or more",
                 "unit": "station C", "with": "example"}},
    "p10": {"type": "bars", "label": "TAKT", "value": 24, "suffix": " s", "with": "example", "items": [
        {"label": "A", "value": 19, "with": "example"},
        {"label": "B", "value": 22, "with": "example"},
        {"label": "C", "value": 28, "tone": "bad", "with": "example"},
        {"label": "D", "value": 21, "with": "example"}]},
    "p11": {"type": "icons", "items": [
        {"label": "Method", "icon": "clipboard", "with": 1},
        {"label": "Design", "icon": "shape", "with": 1},
        {"label": "Machine", "icon": "gear", "with": 1},
        {"label": "Waiting", "icon": "clock", "with": 1}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Labels at an angle", "icon": "label", "tone": "bad", "with": "example"},
            {"label": "Scan retries", "icon": "barcode", "tone": "bad", "with": "example"},
            {"label": "Serial label inside the cycle", "icon": "sticker", "tone": "bad", "with": "example"}]}},
    "p12": {"type": "steps", "items": [
        {"label": "Eliminate", "with": 0}, {"label": "Combine", "with": 0},
        {"label": "Rearrange", "with": 0}, {"label": "Simplify", "with": 0}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Before", "sub": "Labels at an angle, scan retries", "icon": "barcode", "tone": "bad", "with": "example"},
            {"label": "Label guide", "sub": "Reads first time", "icon": "check", "tone": "good", "with": "example"}]}},
    "p13": {"type": "bars", "label": "TAKT", "value": 24, "suffix": " s", "with": "example", "items": [
        {"label": "A", "value": 23, "with": "example"},
        {"label": "B", "value": 22, "with": "example"},
        {"label": "C", "value": 23, "tone": "good", "with": "example"},
        {"label": "D", "value": 21, "with": "example"}]},
    "p14": {"type": "flow", "items": [
        {"label": "Trial: shifts, models", "icon": "calendar", "with": 0},
        {"label": "Spread, FPY, output", "icon": "chartUp", "with": 1},
        {"label": "Standard work, training", "icon": "clipboard", "with": 2},
        {"label": "Trigger: 3 over TAKT", "icon": "warning", "tone": "good", "with": "example"}]},
    "p15": {"type": "timeline", "items": [
        {"label": "Define and baseline", "sub": "Week 1", "icon": "clock", "with": 0},
        {"label": "Bottleneck", "sub": "Week 2", "icon": "search", "with": 1},
        {"label": "Trial", "sub": "Week 3", "icon": "wrench", "with": 2},
        {"label": "Standardize", "sub": "Week 4", "icon": "check", "tone": "good", "with": 3}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "A station's cycle time is 30 seconds. What is its theoretical output per hour?",
        "options": ["90 units", "120 units", "180 units"],
        "correct": 1,
        "explanation": "Hourly output = 3,600 ÷ cycle time = 3,600 ÷ 30 = 120 units an hour, before any losses.",
        "q_script": "فوری جانچ. ایک اسٹیشن کا سائیکل ٹائم تیس سیکنڈ ہے. نظریاتی طور پر گھنٹے میں کتنی پیداوار "
                    "ہوگی? چند سیکنڈ سوچیں.",
        "a_script": "ایک سو بیس. گھنٹے کے سیکنڈ کو سائیکل ٹائم سے تقسیم کریں, اور یاد رکھیں, یہ کسی نقصان سے "
                    "پہلے ہے.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "After a change, a station's cycle time drops from 28 to 22 seconds, but first pass yield "
                    "falls. What now?",
        "options": ["Standardize it: the station is faster",
                    "Hold the change and find why quality dropped",
                    "Add a final inspector to catch the defects"],
        "correct": 1,
        "explanation": "A faster cycle that makes more defects isn't an improvement. Hold the change, find why "
                       "yield fell, and only standardize once quality holds.",
        "q_script": "ایک اور, اور یہ ایک صورتحال ہے. تبدیلی کے بعد ایک اسٹیشن چھ سیکنڈ تیز ہو جاتا ہے. مگر "
                    "فرسٹ پاس ییلڈ گر جاتی ہے. ٹیم کو کیا کرنا چاہیے? ذرا سوچیں.",
        "a_script": "تبدیلی روکیں, اور معلوم کریں کہ کوالٹی کیوں گری. تیز سائیکل جو زیادہ خرابیاں بنائے, "
                    "بہتری ہے ہی نہیں.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
