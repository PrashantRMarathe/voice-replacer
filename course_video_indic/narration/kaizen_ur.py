"""kaizen in Urdu, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Urdu neural female voice (ur-PK-UzmaNeural).

  bash tools/build_hindi.sh kaizen_ur --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "kz_ur"
NAME = "kaizen_ur"
LANG = "ur"
VOICE = "ur-PK-UzmaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Urdu script for the voice. Longest first.
SPOKEN = {
    "Low Cost Automation": "لو کاسٹ آٹومیشن",
    "Kaizen": "کائیزن",
    "Gemba": "گیمبا",
    "Check": "چیک",
    "Plan": "پلان",
    "PDCA": "پی ڈی سی اے",
    "SDCA": "ایس ڈی سی اے",
    "ECRS": "ای سی آر ایس",
    "TAKT": "ٹیکٹ",
    "SOP": "ایس او پی",
    "Act": "ایکٹ",
    "Do": "ڈو",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "سریش کی لائن پر ہر مانیٹر دو بار پلٹا جاتا تھا. پہلے الٹا, پھر سیدھا. کسی نے وجہ نہیں "
    "پوچھی. ہمیشہ سے یہی ہوتا آیا تھا. جانی پہچانی بات ہے نا? اس سبق میں آپ Kaizen سیکھیں گے, "
    "یعنی مسلسل بہتری. آپ دیکھیں گے کہ کام کرنے والوں کی چھوٹی, آزمائی ہوئی تبدیلیاں بڑے "
    "نتائج بنتی ہیں. ہم مانیٹر اسمبلی کے لائن لیڈر سریش کو دیکھیں گے."
)
OUTRO_SCRIPT = (
    "تو تین باتیں یاد رکھیں. Kaizen روز کی عادت ہے, ایک بار کا ایونٹ نہیں. چھوٹا آزمائیں, "
    "ایمانداری سے ناپیں, اور جانچیں کہ کچھ اور خراب نہ ہوا. اور ہر فائدے کو معیار بنائیں, "
    "تاکہ وہ اگلے کا نقطہ آغاز بنے. اس ہفتے کا کام یہ ہے. ایک آپریٹر سے پوچھیں کہ اس کا کام "
    "کیا مشکل بناتا ہے, اور ایک چھوٹا حل آزمائیں. یہ سبق مکمل کرنے پر شاباش. آگے آپ Low Cost "
    "Automation سیکھیں گے."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Kaizen Means",
        "points": [("Change for the better", "بہتر کے لیے تبدیلی"),
                   ("Many small, disciplined changes", "بہت سی چھوٹی تبدیلیوں"),
                   ("Made by the people closest to the work", "کام کے سب سے قریب لوگ")],
        "example": "Suresh's line: two flips of every monitor, every unit, every shift.",
        "example_cue": "سریش کی لائن پر",
        "script": "Kaizen جاپانی لفظ ہے, جس کا مطلب ہے بہتر کے لیے تبدیلی. فیکٹری میں اس کا مطلب ہے بہت سی "
                  "چھوٹی تبدیلیوں سے مسلسل بہتری. یہ کام کے سب سے قریب لوگ کرتے ہیں, ہر روز. سال میں ایک "
                  "بڑا پروجیکٹ نہیں. سریش کی لائن پر ہر مانیٹر, ہر شفٹ میں, دو بار پلٹتا تھا. یعنی ہفتے میں "
                  "ہزاروں بھاری اٹھانے. تو کون سی بہتری Kaizen کہلاتی ہے?",
    },
    {
        "key": "p02", "num": 2, "title": "What Makes It Kaizen",
        "points": [("Continuous and people-driven", "یہ مسلسل ہے"),
                   ("Starts at the gemba", "یہ Gemba سے شروع ہوتا ہے"),
                   ("Low cost first, backed by data", "یہ پہلے کم خرچ"),
                   ("Ends in a new standard", "اور یہ ایک نئے معیار")],
        "example": "Each improved standard is the baseline for the next Kaizen.",
        "example_cue": "پھر چکر",
        "script": "چند باتیں اسے الگ کرتی ہیں. یہ مسلسل ہے, اور لوگ اسے چلاتے ہیں, صرف انجینئر نہیں. یہ "
                  "Gemba سے شروع ہوتا ہے, جو آپ واقعی دیکھتے ہیں. یہ پہلے کم خرچ آئیڈیاز آزماتا ہے, اور "
                  "نتائج ڈیٹا سے جانچتا ہے. اور یہ ایک نئے معیار پر ختم ہوتا ہے, آج کا بہترین طریقہ. پھر "
                  "چکر اسی نئی بنیاد سے دوبارہ شروع ہوتا ہے. اس کے لیے کیسی سوچ چاہیے?",
    },
    {
        "key": "p03", "num": 3, "title": "The Kaizen Mindset",
        "points": [("Every process can improve", "ہر عمل بہتر ہو سکتا ہے"),
                   ("Problems are for learning, not blame", "مسئلے سیکھنے کا موقع ہیں"),
                   ("Creativity before capital", "پیسے سے پہلے تخلیقی سوچ")],
        "example": "“We've always flipped it” is exactly the sentence Kaizen questions.",
        "example_cue": "ہمیشہ سے ایسے ہی",
        "script": "یہ ایک یقین سے شروع ہوتا ہے. ہر عمل بہتر ہو سکتا ہے, اچھا بھی. مسئلے سیکھنے کا موقع ہیں, "
                  "کسی پر الزام کی وجہ نہیں. فیصلے سے پہلے جا کر دیکھیں. اور پیسے سے پہلے تخلیقی سوچ "
                  "لگائیں. ٹیپ کا نشان اکثر نئی مشین سے بہتر ہوتا ہے. ہمیشہ سے ایسے ہی ہوتا آیا ہے, یہی وہ "
                  "جملہ ہے جس پر Kaizen سوال اٹھاتا ہے. آپ نے اپنی لائن پر یہ آخری بار کب سنا?",
    },
    {
        "key": "p04", "num": 4, "title": "Types of Kaizen",
        "points": [("Daily Kaizen: minutes to days", "روزانہ کا Kaizen"),
                   ("Point Kaizen: one specific loss", "پوائنٹ Kaizen ایک خاص"),
                   ("Kaizen event: three to five days", "Kaizen ایونٹ"),
                   ("System Kaizen: end-to-end flow", "سسٹم Kaizen")],
        "example": "The double flip: a point Kaizen, owned by Suresh's own team.",
        "example_cue": "دوہرا پلٹنا",
        "script": "Kaizen مختلف سائز میں آتا ہے. روزانہ کا Kaizen چھوٹا اور مقامی ہوتا ہے, جیسے اوزار قریب "
                  "رکھنا. پوائنٹ Kaizen ایک خاص نقصان پر, گھنٹوں یا دنوں میں کام کرتا ہے. Kaizen ایونٹ میں "
                  "مختلف شعبوں کی ٹیم تین سے پانچ دن اکٹھی ہوتی ہے. سسٹم Kaizen ہفتوں میں شعبوں کے درمیان "
                  "بہاؤ ٹھیک کرتا ہے. دوہرا پلٹنا پوائنٹ Kaizen تھا, جو سریش کی اپنی ٹیم کا تھا. آپ کی سب "
                  "سے بڑی تکلیف کے لیے کون سا سائز ٹھیک ہے?",
    },
    {
        "key": "p05", "num": 5, "title": "Kaizen Runs on PDCA",
        "points": [("Plan: observe, define, find the cause", "Plan کا مطلب"),
                   ("Do: a small, safe trial", "Do کا مطلب"),
                   ("Check: compare with the baseline", "Check کا مطلب"),
                   ("Act: standardize, or learn and repeat", "Act کا مطلب")],
        "example": "SDCA holds the standard. PDCA improves it.",
        "example_cue": "اس کا جڑواں",
        "script": "ہر Kaizen PDCA پر چلتا ہے. Plan کا مطلب ہے دیکھنا, فرق طے کرنا, اور وجہ ڈھونڈنا. Do کا "
                  "مطلب ہے چھوٹا, محفوظ تجربہ. Check کا مطلب ہے نتیجے کو بنیاد اور ہدف سے ملانا. Act کا "
                  "مطلب ہے اسے معیار بنانا, یا سیکھ کر پھر آزمانا. اس کا جڑواں SDCA ہے, جو معیار کو قائم "
                  "رکھتا ہے. مضبوط ٹیمیں دونوں میں بدلتی رہتی ہیں. PDCA کے بغیر آئیڈیا بس ایک بے آزمائی "
                  "تبدیلی ہے. آپ کہاں سے شروع کریں?",
    },
    {
        "key": "p06", "num": 6, "title": "See It at the Gemba",
        "points": [("Watch the work as it really is", "کام کو ویسا دیکھیں"),
                   ("Count walking, reaching, flipping", "چلنا, ہاتھ بڑھانا"),
                   ("Ask what makes the job hard", "آپریٹرز سے پوچھیں")],
        "example": "Flip face down to fit the stand, flip face up to test. Two lifts of a 6 kg monitor.",
        "example_cue": "سریش کی ٹیم نے",
        "script": "Gemba پر, ظاہر ہے. کام کو ویسا دیکھیں جیسا وہ واقعی ہے, نہ کہ جیسا SOP کہتا ہے. چلنا, "
                  "ہاتھ بڑھانا, ڈھونڈنا اور اٹھانا گنیں. آپریٹرز سے پوچھیں کہ ان کا کام کیا مشکل بناتا ہے. "
                  "سریش کی ٹیم نے فوراً دیکھ لیا. ہر مانیٹر اسٹینڈ لگانے کو الٹا ہوتا, پھر ٹیسٹ کے لیے "
                  "سیدھا. ہر بار چھ کلو کا مانیٹر دو بار اٹھانا. آپ کیا لکھیں گے?",
    },
    {
        "key": "p07", "num": 7, "title": "Define the Problem",
        "points": [("Symptom, then the facts", "علامت سے شروع کریں"),
                   ("Measure the loss", "نقصان ناپیں"),
                   ("A target with a deadline", "ہدف رکھیں, اور حل")],
        "example": "Cycle 38 s vs 35 s TAKT. 2 flips per unit. 15 panel scratches per 1,000.",
        "example_cue": "سریش کے حقائق",
        "script": "علامت سے شروع کریں. لائن اپنا گھنٹے کا ہدف چُوک گئی. پھر حقائق لیں. نقصان ناپیں, اور "
                  "حقائق کو رائے سے الگ رکھیں. سریش کے حقائق صاف تھے. سائیکل ٹائم اڑتیس سیکنڈ تھا, جبکہ "
                  "TAKT پینتیس. ہر پلٹ پر خراش کا خطرہ تھا, اور ہزار میں پندرہ پینل خراش والے تھے. آخری "
                  "تاریخ کے ساتھ ہدف رکھیں, اور حل اس میں نہ ڈالیں. آپ کیا ہدف رکھیں گے?",
    },
    {
        "key": "p08", "num": 8, "title": "Generate Ideas",
        "points": [("Ask the operators first", "پہلے آپریٹرز سے پوچھیں"),
                   ("Use ECRS", "ECRS استعمال کریں"),
                   ("Look at other lines", "دوسری لائنیں")],
        "example": "Leela, an operator: “Why not fit the stand while the monitor's still in its tray?”",
        "example_cue": "رات کی شفٹ کی آپریٹر لیلا",
        "script": "اب آئیڈیاز سوچیں, اور بہت سے. پہلے آپریٹرز سے پوچھیں. یہ کام مشکل کیوں ہے? کون سا ایک "
                  "قدم ہٹ سکتا ہے? ECRS استعمال کریں: ہٹائیں, ملائیں, ترتیب بدلیں اور آسان کریں. دوسری "
                  "لائنیں اور دوسری صنعتیں بھی دیکھیں. رات کی شفٹ کی آپریٹر لیلا کا آئیڈیا سب سے اچھا تھا. "
                  "کیوں نہ اسٹینڈ تب لگایا جائے جب مانیٹر ابھی ٹرے میں الٹا ہو? پہلے کسی نے اس سے کیوں نہیں "
                  "پوچھا?",
    },
    {
        "key": "p09", "num": 9, "title": "Choose the Idea",
        "points": [("Safety and quality are gates", "حفاظت اور کوالٹی"),
                   ("Score impact, ease, cost, speed", "پھر اثر"),
                   ("It must fix a verified cause", "اور آئیڈیا کسی")],
        "example": "Leela's idea: high on impact, ease and cost. It won.",
        "example_cue": "لیلا کا آئیڈیا",
        "script": "ایک سادہ اسکور کارڈ سے چنیں. حفاظت اور کوالٹی دروازے ہیں. ان میں ناکام تو آئیڈیا باہر, "
                  "اسکور جو بھی ہو. پھر اثر, آسانی, لاگت اور رفتار کو طے شدہ وزن سے اسکور دیں. اور آئیڈیا "
                  "کسی تصدیق شدہ وجہ کو حل کرے. یہ اتنا سادہ ہو کہ سب اپنا سکیں. لیلا کا آئیڈیا اثر, آسانی "
                  "اور لاگت میں آگے رہا. آسانی سے جیت گیا. اسے کیسے آزمائیں?",
    },
    {
        "key": "p10", "num": 10, "title": "Trial It Small",
        "points": [("A hypothesis and a scope", "ایک مفروضہ لکھیں"),
                   ("Same measures as the baseline", "اسے ویسے ہی ناپیں"),
                   ("Watch the people, not just the numbers", "آپریٹرز کو دیکھیں")],
        "example": "One station, one shift: re-sequenced steps and a foam pad in the tray. Cost: almost "
                   "nothing.",
        "example_cue": "سریش کا تجربہ",
        "script": "پہلے چھوٹا اور محفوظ. ایک مفروضہ لکھیں. اگر اسٹینڈ ٹرے میں لگے تو دونوں پلٹ ختم. دائرہ "
                  "طے کریں, ایک اسٹیشن اور ایک شفٹ. اسے ویسے ہی ناپیں جیسے بنیاد ناپی تھی. آپریٹرز کو "
                  "دیکھیں, صرف نمبر نہیں. سریش کا تجربہ ایک اسٹیشن پر, ایک شفٹ چلا. اس میں کام کی نئی ترتیب "
                  "اور ٹرے میں فوم پیڈ تھا. لاگت تقریباً کچھ نہیں. کیا ہوا?",
    },
    {
        "key": "p11", "num": 11, "title": "Check the Results",
        "points": [("Cycle time: 38 s down to 33 s", "سائیکل ٹائم تینتیس"),
                   ("Flips per unit: 2 down to 0", "دونوں پلٹ"),
                   ("Scratches: 15 down to 3 per 1,000", "خراشیں ہزار میں"),
                   ("Nothing else got worse", "کچھ اور خراب نہیں ہوا")],
        "example": "Balanced rule: the target improves, and safety, quality and delivery don't suffer.",
        "example_cue": "یہی متوازن اصول ہے",
        "script": "سائیکل ٹائم تینتیس سیکنڈ رہ گیا, اب TAKT کے اندر. دونوں پلٹ ختم ہو گئے. خراشیں ہزار میں "
                  "پندرہ سے تین رہ گئیں. اور ٹیم نے جانچا کہ کچھ اور خراب نہیں ہوا. ٹیسٹ نتائج, حفاظت اور "
                  "اگلا اسٹیشن سب ٹھیک رہے. دوپہر تک آپریٹرز کی کمر نے فرق محسوس کیا. یہی متوازن اصول ہے. "
                  "ایک نمبر بہتر کر کے دوسرا بگاڑنا Kaizen نہیں. مگر کیسے پتا چلے کہ یہ قائم رہے گا?",
    },
    {
        "key": "p12", "num": 12, "title": "Measure Honestly",
        "points": [("Same definitions, before and after", "ایک ہی تعریفیں رکھیں"),
                   ("Count good output, not gross", "اچھی پیداوار گنیں"),
                   ("Check again at 30, 60, 90 days", "دوبارہ جانچیں")],
        "example": "Day 30: still 33 s. Day 90: still 33 s, and 3 scratches per 1,000.",
        "example_cue": "سریش نے تیسویں دن",
        "script": "ایمانداری سے ناپیں. پہلے اور بعد ایک ہی تعریفیں رکھیں. اچھی پیداوار گنیں, کل پیداوار "
                  "نہیں. اصل تبدیلی دکھائیں, صرف فیصد نہیں. اور جانچیں کہ کسی اور چیز نے, جیسے آسان ماڈل "
                  "مکس, یہ نہیں کیا. پھر تیس, ساٹھ اور نوے دن پر دوبارہ جانچیں. سریش نے تیسویں دن جانچا, "
                  "اور نوے پر پھر. اب بھی تینتیس سیکنڈ. اسے پکا کیا کرتا ہے?",
    },
    {
        "key": "p13", "num": 13, "title": "Standardize the Gain",
        "points": [("Update the SOP and standard work", "SOP اور اسٹینڈرڈ ورک"),
                   ("Train everyone, remove the old way", "ہر آپریٹر کو تربیت"),
                   ("Name an owner and audit it", "ایک مالک مقرر کریں")],
        "example": "The old flip instructions were removed from every station the same week.",
        "example_cue": "سریش نے اسی ہفتے",
        "script": "Kaizen تب تک ختم نہیں جب تک وہ معیار نہ بنے. SOP اور اسٹینڈرڈ ورک اپڈیٹ کریں. ہر آپریٹر "
                  "کو تربیت دیں, اور سمجھ کی تصدیق کریں. پرانا طریقہ ہٹائیں, تاکہ کوئی واپس نہ جائے. ایک "
                  "مالک مقرر کریں, اور آڈٹ کریں. سریش نے اسی ہفتے ہر اسٹیشن سے پلٹنے کی پرانی ہدایات ہٹا "
                  "دیں. نیا طریقہ بنیاد بن گیا. اور یہی بنیاد اگلے Kaizen کا آغاز ہے. آئیڈیاز آتے کیسے "
                  "رہیں?",
    },
    {
        "key": "p14", "num": 14, "title": "Make It a Habit",
        "points": [("A visible idea board", "نظر آنے والا آئیڈیا بورڈ"),
                   ("Quick replies to every idea", "ہر آئیڈیا کا"),
                   ("Recognize the people", "لوگوں کو سراہیں")],
        "example": "Suresh's team: 40 ideas in 3 months, 27 tested, 19 standardized.",
        "example_cue": "تین مہینوں میں",
        "script": "Kaizen کو روز کی عادت بنائیں. نظر آنے والا آئیڈیا بورڈ لوگوں کو دکھاتا ہے کہ ان کے "
                  "آئیڈیاز اہم ہیں. ہر آئیڈیا کا ایک ہفتے میں جواب دیں, چاہے جواب نہیں ہو. لوگوں کو سراہیں, "
                  "صرف بچت کو نہیں. اور ہر ہفتے پائپ لائن دیکھیں. تین مہینوں میں سریش کی ٹیم نے چالیس "
                  "آئیڈیاز لکھے. ستائیس آزمائے, اور انیس کو معیار بنایا. آپ کی لائن پر کیا ہوگا?",
    },
    {
        "key": "p15", "num": 15, "title": "Start Tomorrow",
        "points": [("Pick one recurring pain", "ایک بار بار کی تکلیف"),
                   ("Watch ten cycles, talk to the team", "دس سائیکل دیکھیں"),
                   ("Test the smallest safe fix", "سب سے چھوٹا محفوظ حل")],
        "example": "Kaizen = small improvements × disciplined repetition × ownership.",
        "example_cue": "چھوٹی بہتریاں",
        "script": "کل سے یوں شروع کریں. اپنی لائن کی ایک بار بار کی تکلیف چنیں. دس سائیکل دیکھیں, اور نقصان "
                  "ناپیں. کام کرنے والوں سے بات کریں, اور ایک ناپنے لائق ہدف رکھیں. پھر سب سے چھوٹا محفوظ "
                  "حل آزمائیں. کام کرے تو معیار بنائیں. چھوٹی بہتریاں, نظم سے دہرائی ہوئی, ان کے مالک لوگوں "
                  "کے ہاتھوں. یوں عام لائنیں عظیم بنتی ہیں. آپ پہلے کس سے پوچھیں گے?",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Change for the better", "icon": "chartUp", "with": 0},
        {"label": "Small steps", "icon": "sequence", "with": 1},
        {"label": "By the team", "icon": "person", "tone": "good", "with": 2}],
        "then": {"type": "stat", "value": 2, "icon": "weight", "label": "flips of every monitor",
                 "unit": "every unit, every shift", "with": "example"}},
    "p02": {"type": "icons", "items": [
        {"label": "Continuous", "icon": "sequence", "with": 0},
        {"label": "Gemba-based", "icon": "walk", "with": 1},
        {"label": "Low cost, data", "icon": "scale", "with": 2},
        {"label": "New standard", "icon": "clipboard", "tone": "good", "with": 3}]},
    "p03": {"type": "versus", "items": [
        {"label": "“We've always done it”", "sub": "Accept the loss", "icon": "cross", "tone": "bad", "with": "example"},
        {"label": "“Every process can improve”", "sub": "Kaizen", "icon": "check", "tone": "good", "with": 0}]},
    "p04": {"type": "ladder", "top": "BIGGEST", "bottom": "SMALLEST", "items": [
        {"label": "System Kaizen", "sub": "Weeks", "icon": "stack", "with": 3},
        {"label": "Kaizen event", "sub": "3–5 days", "icon": "calendar", "with": 2},
        {"label": "Point Kaizen", "sub": "Hours to days", "icon": "pin", "with": 1},
        {"label": "Daily Kaizen", "sub": "Minutes", "icon": "hand", "with": 0}]},
    "p05": {"type": "flow", "items": [
        {"label": "Plan", "icon": "clipboard", "with": 0},
        {"label": "Do", "icon": "wrench", "with": 1},
        {"label": "Check", "icon": "search", "with": 2},
        {"label": "Act", "icon": "check", "tone": "good", "with": 3}]},
    "p06": {"type": "flow", "items": [
        {"label": "Face down: fit stand", "icon": "weight", "tone": "bad", "with": "example"},
        {"label": "Face up: test", "icon": "weight", "tone": "bad", "with": "example"},
        {"label": "Two 6 kg lifts", "icon": "warning", "tone": "bad", "with": "example"}]},
    "p07": {"type": "bars", "label": "TAKT", "value": 35, "suffix": " s", "with": "example", "items": [
        {"label": "Cycle time", "value": 38, "tone": "bad", "with": "example"}]},
    "p08": {"type": "icons", "items": [
        {"label": "Ask operators", "icon": "person", "with": 0},
        {"label": "ECRS", "icon": "key", "with": 1},
        {"label": "Other lines", "icon": "search", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Flip twice", "sub": "Today", "icon": "weight", "tone": "bad", "with": "example"},
            {"label": "Fit stand in the tray", "sub": "Leela's idea", "icon": "check", "tone": "good", "with": "example"}]}},
    "p09": {"type": "icons", "with": "example", "items": [
        {"label": "Robot arm", "sub": "Score 2.4", "icon": "gear", "with": "example"},
        {"label": "Lifting aid", "sub": "Score 3.6", "icon": "weight", "with": "example"},
        {"label": "Leela's idea", "sub": "Score 4.7 of 5", "icon": "check", "tone": "good", "with": "example"}]},
    "p10": {"type": "doc", "items": [
        {"label": "Hypothesis: both flips disappear", "icon": "key", "with": 0},
        {"label": "Scope: one station, one shift", "icon": "pin", "with": 0},
        {"label": "Same measures as baseline", "icon": "scale", "with": 1},
        {"label": "Foam pad + new sequence", "icon": "shape", "with": "example"}]},
    "p11": {"type": "compare", "before": {"label": "Before", "value": 15}, "after": {"label": "Trial", "value": 3},
            "unit": "panel scratches per 1,000 monitors", "note": "Cycle 38 s → 33 s · flips 2 → 0", "with": 2},
    "p12": {"type": "timeline", "items": [
        {"label": "Baseline", "sub": "Before", "icon": "clipboard", "with": 0},
        {"label": "Still 33 s", "sub": "Day 30", "icon": "check", "with": "example"},
        {"label": "Still 33 s", "sub": "Day 90", "icon": "check", "tone": "good", "with": "example"}]},
    "p13": {"type": "flow", "items": [
        {"label": "Update SOP", "icon": "clipboard", "with": 0},
        {"label": "Train, remove old way", "icon": "person", "with": 1},
        {"label": "Owner and audit", "icon": "search", "tone": "good", "with": 2}]},
    "p14": {"type": "bars", "label": "", "note": "Suresh's team, first three months", "with": "example", "items": [
        {"label": "Ideas", "value": 40, "with": "example"},
        {"label": "Tested", "value": 27, "with": "example"},
        {"label": "Standardized", "value": 19, "tone": "good", "with": "example"}]},
    "p15": {"type": "steps", "items": [
        {"label": "One recurring pain", "with": 0},
        {"label": "Ten cycles, talk to the team", "with": 1},
        {"label": "Smallest safe fix", "with": 2},
        {"label": "Standardize", "with": "example"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "Which is the best Kaizen problem statement?",
        "options": ["“We need a robot arm on the monitor line”",
                    "“Cycle time is 38 s vs a 35 s TAKT, with 2 flips per unit; reach 35 s in 4 weeks”",
                    "“Operators are too slow”"],
        "correct": 1,
        "explanation": "A good statement has the measured gap, the observed loss and a target with a deadline, "
                       "without naming a solution or blaming people.",
        "q_script": "فوری جانچ. ان میں سے Kaizen کا بہترین مسئلہ بیان کون سا ہے? چند سیکنڈ لیں.",
        "a_script": "دوسرا. اس میں ناپا ہوا فرق, دیکھا ہوا نقصان, اور آخری تاریخ کے ساتھ ہدف ہے. باقی ایک حل "
                    "ہے اور ایک الزام.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "A trial cuts cycle time by 4 seconds, but operators report shoulder strain. What now?",
        "options": ["Standardize it: the target improved",
                    "Treat it as not yet successful: adapt the method and re-test",
                    "Rotate operators every hour and keep it"],
        "correct": 1,
        "explanation": "The balanced rule: a Kaizen succeeds only if safety, quality and people don't suffer. "
                       "Strain means the method needs changing before it becomes the standard.",
        "q_script": "ایک اور, اور یہ ایک صورتحال ہے. ایک تجربہ سائیکل ٹائم چار سیکنڈ کم کرتا ہے. مگر آپریٹرز "
                    "کندھے میں کھنچاؤ بتاتے ہیں. ٹیم کیا کرے? سوچیں.",
        "a_script": "یہ ابھی کامیابی نہیں. طریقہ بدلیں اور پھر آزمائیں. Kaizen تبھی گنا جاتا ہے جب فائدے کی "
                    "قیمت حفاظت اور لوگ نہ چکائیں.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
