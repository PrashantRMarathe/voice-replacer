"""design_thinking in Urdu, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Urdu neural female voice (ur-PK-UzmaNeural).

  bash tools/build_hindi.sh design_thinking_ur --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "dt_ur"
NAME = "design_thinking_ur"
LANG = "ur"
VOICE = "ur-PK-UzmaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Urdu script for the voice. Longest first.
SPOKEN = {
    "Elimination of Waste": "ایلیمینیشن آف ویسٹ",
    "Design Thinking": "ڈیزائن تھنکنگ",
    "Poka Yoke": "پوکا یوکے",
    "SCAMPER": "اسکیمپر",
    "Kaizen": "کائیزن",
    "Gemba": "گیمبا",
    "TAKT": "ٹیکٹ",
    "A3": "اے تھری",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "پیکنگ لائن بار بار اپنا ہدف پورا نہیں کر پا رہی تھی. غلط لیبل بار بار نکل جاتے تھے. پہلا "
    "خیال تھا ایک تیز پرنٹر, بہت مہنگا. پیکرز سے کسی نے پوچھا ہی نہیں تھا. جانی پہچانی بات ہے "
    "نا? اس سبق میں آپ Design Thinking سیکھیں گے. آپ دیکھیں گے کہ کام کرنے والوں کو کیسے "
    "سمجھیں, صحیح مسئلہ حل کریں, اور خیالات سستے میں آزمائیں. ہم پوجا کو دیکھیں گے, جو میڈیکل "
    "ڈیوائسز پلانٹ میں امپروومنٹ انجینئر ہیں."
)
OUTRO_SCRIPT = (
    "تو تین باتیں یاد رکھیں. کام کرنے والوں سے شروع کریں, اور فیصلے سے پہلے دیکھیں. ضرورت "
    "ایسے طے کریں کہ اس میں کوئی حل چھپا نہ ہو. اور چھوٹا آزمائیں, نتائج بھی ناپیں اور یہ بھی "
    "کہ لوگ اسے واقعی استعمال کرتے ہیں یا نہیں. اس ہفتے کا کام یہ ہے. ایک تکلیف دہ کام کے دس "
    "سائیکل دیکھیں, اور اسے کرنے والے تین لوگوں سے بات کریں. یہ سبق مکمل کرنے پر شاباش. اگلے "
    "سبق میں آپ Elimination of Waste سیکھیں گے."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Design Thinking Is",
        "points": [("Start with the people in the process", "عمل کے لوگوں سے شروع"),
                   ("Empathize, define, ideate", "آپ ہمدردی سے سمجھتے ہیں"),
                   ("Prototype and test, then repeat", "پھر آپ چھوٹا نمونہ")],
        "example": "Pooja's packing station: infusion pumps, labels, and packers nobody had asked.",
        "example_cue": "پوجا کا چیلنج",
        "script": "Design Thinking مسئلے حل کرنے کا ایسا طریقہ ہے جو عمل کے لوگوں سے شروع ہوتا ہے. جو کام "
                  "کرتے ہیں, اس میں مدد کرتے ہیں, یا اسے وصول کرتے ہیں. آپ ہمدردی سے سمجھتے ہیں, اصل کام "
                  "دیکھ کر. آپ اصل ضرورت طے کرتے ہیں, اور کئی خیالات سوچتے ہیں. پھر آپ چھوٹا نمونہ بناتے "
                  "ہیں, آزماتے ہیں, اور سیکھتے ہیں. اور یہ دہراتے ہیں. پوجا کا چیلنج انفیوژن پمپ کی پیکنگ "
                  "اسٹیشن تھی. تو یہ لین سے کیسے جڑتا ہے?",
    },
    {
        "key": "p02", "num": 2, "title": "Design Thinking and Lean",
        "points": [("It doesn't replace Lean tools", "یہ A3,"),
                   ("It finds the right problem first", "صحیح مسئلہ ڈھونڈنے میں مدد"),
                   ("People adopt what they help design", "لوگ وہی اپناتے ہیں")],
        "example": "Last year's new packing method lasted two weeks. The packers went back to the old way.",
        "example_cue": "پچھلے سال",
        "script": "یہ A3, Kaizen یا Poka Yoke کی جگہ نہیں لیتا. یہ ان میں سے کوئی چننے سے پہلے صحیح مسئلہ "
                  "ڈھونڈنے میں مدد کرتا ہے. لین ضیاع ہٹاتا ہے. Design Thinking یقینی بناتا ہے کہ تبدیلی اصل "
                  "لوگوں اور اصل کام کے مطابق ہو. اور فائدہ یہ ہے. لوگ وہی اپناتے ہیں جسے بنانے میں انہوں "
                  "نے مدد کی. پچھلے سال پیکنگ کا نیا طریقہ دو ہفتے چلا. پھر پیکرز چپکے سے پرانے طریقے پر "
                  "لوٹ گئے. آپ کے خیال میں ایسا کیوں ہوا?",
    },
    {
        "key": "p03", "num": 3, "title": "Working Principles",
        "points": [("Observe without assuming", "یہ مانے بغیر دیکھیں"),
                   ("Separate facts from opinions", "حقائق کو رائے سے الگ"),
                   ("Prototype small before big changes", "خیالات چھوٹے پیمانے پر آزمائیں"),
                   ("Measure results and acceptance", "نتائج بھی ناپیں")],
        "example": "Pooja's rule: “Show me” before “tell me”.",
        "example_cue": "پوجا کا اصول",
        "script": "چند اصول آپ کو ایماندار رکھتے ہیں. یہ مانے بغیر دیکھیں کہ جواب آپ کو پہلے سے معلوم ہے. "
                  "حقائق کو رائے سے الگ کریں, اور تجویز کردہ حل سے بھی. آپریٹرز اور سپورٹ ٹیموں کو اپنے "
                  "صارف سمجھیں. پورا عمل بدلنے سے پہلے خیالات چھوٹے پیمانے پر آزمائیں. نتائج بھی ناپیں, اور "
                  "یہ بھی کہ لوگ تبدیلی واقعی قبول کرتے ہیں یا نہیں. پوجا کا اصول سادہ تھا. بتانے سے پہلے "
                  "دکھائیں. ان میں سے آپ کون سا سب سے زیادہ چھوڑ دیتے ہیں?",
    },
    {
        "key": "p04", "num": 4, "title": "What It Prevents",
        "points": [("Automating a broken process", "خراب عمل کو خودکار بنانا"),
                   ("Fixing only the visible symptom", "صرف نظر آنے والی علامت"),
                   ("Solutions people can't follow", "ایسا حل تھوپنا"),
                   ("Big spending before testing", "بڑا خرچ کرنا")],
        "example": "The faster printer: a big spend, on a problem nobody had checked.",
        "example_cue": "تیز پرنٹر",
        "script": "یہ زحمت کیوں? کیونکہ یہ کچھ مہنگی غلطیوں سے بچاتا ہے. ایسے خراب عمل کو خودکار بنانا جسے "
                  "آپ ٹھیک سے سمجھتے ہی نہیں. صرف نظر آنے والی علامت ٹھیک کرنا. ایسا حل تھوپنا جس پر مصروف "
                  "شفٹ میں لوگ چل نہ سکیں. اور ایک بھی مفروضہ آزمانے سے پہلے بڑا خرچ کرنا. تیز پرنٹر اس کی "
                  "پوری مثال تھا. بڑا خرچ, ایسے مسئلے پر جسے کسی نے جانچا ہی نہیں. تو آپ کون سے مراحل "
                  "اپنائیں گے?",
    },
    {
        "key": "p05", "num": 5, "title": "Five Stages, One Loop",
        "points": [("Empathize · Define · Ideate", "ہمدردی پوچھتی ہے"),
                   ("Prototype · Test", "نمونہ پوچھتا ہے"),
                   ("Desirable, feasible, viable", "اچھا جواب"),
                   ("Move on with evidence, not meetings", "اگلے مرحلے پر")],
        "example": "Pooja's gate: no ideas until she had real observations and a baseline.",
        "example_cue": "پوجا نے ایک شرط رکھی",
        "script": "پانچ مراحل ہیں, اور آپ پیچھے بھی جا سکتے ہیں. ہمدردی پوچھتی ہے صارف کیا محسوس کرتے ہیں. "
                  "تعریف پوچھتی ہے کون سا مسئلہ سب سے اہم ہے. خیال سازی پوچھتی ہے اسے کیا حل کر سکتا ہے. "
                  "نمونہ پوچھتا ہے یہ کیسے کام کرے گا. ٹیسٹ پوچھتا ہے کیا یہ فائدہ دیتا ہے. اچھا جواب "
                  "مطلوب, ممکن اور قابلِ عمل ہوتا ہے. اگلے مرحلے پر ثبوت کے ساتھ جائیں, اس لیے نہیں کہ "
                  "میٹنگ ختم ہو گئی. پوجا نے ایک شرط رکھی. مشاہدے کے بغیر کوئی خیال نہیں. دیکھنے کو تیار?",
    },
    {
        "key": "p06", "num": 6, "title": "Empathize at the Gemba",
        "points": [("Observe across shifts", "کئی سائیکل دیکھیں"),
                   ("Interview after you observe", "پھر کام دیکھنے کے بعد کھلے سوال"),
                   ("Shadow one role end to end", "ایک شخص کے ساتھ"),
                   ("Empathy map: say, think, do, feel", "ایمپیتھی میپ")],
        "example": "Pooja watched ten cycles on each shift, then spoke with five packers.",
        "example_cue": "پوجا نے ہر شفٹ میں",
        "script": "ہمدردی Gemba سے شروع ہوتی ہے. عام اور مصروف شفٹوں میں کئی سائیکل دیکھیں. پھر کام دیکھنے "
                  "کے بعد کھلے سوال پوچھیں. ایک شخص کے ساتھ پورا کام کریں, تاکہ کام کا لین دین دیکھ سکیں. "
                  "ایمپیتھی میپ سب ترتیب دینے میں مدد کرتا ہے. وہ کیا کہتے, سوچتے, کرتے اور محسوس کرتے ہیں? "
                  "پوجا نے ہر شفٹ میں دس سائیکل دیکھے. پھر پانچ پیکرز سے بات کی. آپ کے خیال میں انہوں نے "
                  "کیا دیکھا?",
    },
    {
        "key": "p07", "num": 7, "title": "What Pooja Saw",
        "points": [("Walking to fetch labels", "پیکرز ہر لیبل لینے"),
                   ("Two look-alike labels side by side", "ایک جیسے دکھنے والے دو لیبل"),
                   ("Waiting for the printer", "اور پرنٹر کبھی کبھی")],
        "example": "“I'm not slow. I'm searching.” A packer, on the night shift.",
        "example_cue": "ایک پیکر نے",
        "script": "سست پیکرز نہیں. پیکرز ہر لیبل لینے کے لیے مشترکہ ریک تک چل کر جاتے تھے. تقریباً ایک جیسے "
                  "دکھنے والے دو لیبل ساتھ ساتھ رکھے تھے. اور پرنٹر کبھی کبھی رک جاتا تھا, تو وہ انتظار "
                  "کرتے تھے. ایک پیکر نے بالکل ٹھیک کہا. میں سست نہیں ہوں. میں ڈھونڈ رہا ہوں. دیکھا کیا "
                  "غائب ہے? کسی نے کسی پر الزام نہیں لگایا. یہ کام کے بارے میں حقائق ہیں, لوگوں کے بارے میں "
                  "نہیں. آپ انہیں حل کے قابل مسئلے میں کیسے بدلیں گے?",
    },
    {
        "key": "p08", "num": 8, "title": "Define the Need",
        "points": [("User · need · insight", "ایک صارف, ایک ضرورت"),
                   ("No solution inside the statement", "یہ حل نہیں بتاتا"),
                   ("A baseline you can measure", "ایک بنیادی پیمانہ شامل کریں")],
        "example": "Packers need the right label at hand, because look-alike labels and walking cause "
                   "errors. Now: 52 s vs 45 s TAKT, 12 errors per 1,000.",
        "example_cue": "پوجا نے ایک جملہ",
        "script": "اب ضرورت طے کریں. اچھا بیان ایک صارف, ایک ضرورت اور ایک بصیرت بتاتا ہے. یہ حل نہیں "
                  "بتاتا. پوجا نے ایک جملہ لکھا. پیکرز کو صحیح لیبل بالکل ہاتھ کے پاس چاہیے, کیونکہ ملتے "
                  "جلتے لیبل اور چلنا غلطیاں کرواتے ہیں. ایک بنیادی پیمانہ شامل کریں. اسٹیشن باون سیکنڈ "
                  "لیتا تھا, جبکہ TAKT پینتالیس تھا. اور ہر ہزار میں سے بارہ پمپوں پر لیبل کی غلطی تھی. کیا "
                  "اس بیان میں آپ کو کہیں پرنٹر نظر آیا?",
    },
    {
        "key": "p09", "num": 9, "title": "Ideate: Go Wide First",
        "points": [("Brainwrite before you discuss", "برین رائٹنگ"),
                   ("Ask “How might we…?”", "ہم کیسے کر سکتے ہیں"),
                   ("SCAMPER and the waste lens", "SCAMPER آزمائیں")],
        "example": "Pooja's team: 23 ideas in 30 minutes, from packers, quality and stores.",
        "example_cue": "پوجا کی ٹیم",
        "script": "چننے سے پہلے کھل کر سوچیں. برین رائٹنگ کا مطلب ہے, گروپ کی بات سے پہلے ہر کوئی اکیلے "
                  "خیالات لکھے. یوں سب سے اونچی آواز نہیں جیتتی. ہم کیسے کر سکتے ہیں والے سوال پوچھیں, تاکہ "
                  "حدیں موقع بن جائیں. SCAMPER آزمائیں, یا آٹھ ضیاعوں پر نظر ڈالیں. پوجا کی ٹیم نے تیس منٹ "
                  "میں تئیس خیالات لکھے. پیکرز, کوالٹی اور اسٹورز سب شامل ہوئے. صرف ایک کیسے چنیں?",
    },
    {
        "key": "p10", "num": 10, "title": "Select With a Scorecard",
        "points": [("Weight each criterion", "ہر معیار کو وزن دیں"),
                   ("Rate each concept, add the scores", "ہر تصور کو"),
                   ("Safety and quality are gates", "حفاظت اور کوالٹی")],
        "example": "Label slots + scan check: 4.15. New printer at the station: 4.10.",
        "example_cue": "اوپر کے دو",
        "script": "ایک سادہ اسکور کارڈ استعمال کریں. ہر معیار کو وزن دیں, جیسے کوالٹی, صارف کی قبولیت, اثر, "
                  "ممکن ہونا اور لاگت. ہر تصور کو ایک سے پانچ تک نمبر دیں. ضرب دیں اور جمع کریں. مگر حفاظت "
                  "اور کوالٹی صرف نمبر نہیں. یہ دروازے ہیں. ایک میں ناکام, تو خیال باہر. اوپر کے دو قریب "
                  "تھے. ماڈل کے حساب سے لیبل خانے اسکین چیک کے ساتھ, اور اسٹیشن پر نیا پرنٹر. خانے جیتے, بس "
                  "تھوڑے سے. آپ پہلے کیا آزمائیں گے?",
    },
    {
        "key": "p11", "num": 11, "title": "Prototype Small and Cheap",
        "points": [("Paper, cardboard or tape first", "کاغذ, گتے"),
                   ("One station before the line", "ایک اسٹیشن آزمائیں"),
                   ("Hours, not months", "گھنٹوں میں ناپا جاتا ہے")],
        "example": "Cardboard label slots, one per model, taped beside the packer.",
        "example_cue": "پوجا کا پہلا نمونہ",
        "script": "خیال کو حقیقی بنائیں, جتنا سستا ہو سکے. کاغذ, گتے یا فرش پر ٹیپ سے شروع کریں. پوری لائن "
                  "سے پہلے ایک اسٹیشن آزمائیں. اچھا نمونہ گھنٹوں میں ناپا جاتا ہے, مہینوں میں نہیں. پوجا کا "
                  "پہلا نمونہ گتے کا تھا. ہر ماڈل کا ایک لیبل خانہ, پیکر کے بالکل ساتھ چپکا ہوا, اور اسکینر "
                  "ہاتھ کے پاس. اس پر تقریباً کچھ خرچ نہیں ہوا. مگر انہیں کیسے پتا چلتا کہ یہ کام کر رہا "
                  "ہے?",
    },
    {
        "key": "p12", "num": 12, "title": "Plan the Test",
        "points": [("A clear hypothesis", "ایک مفروضہ لکھیں"),
                   ("Scope, metrics and comparison", "دائرہ, پیمانے"),
                   ("A decision rule agreed up front", "فیصلے کا اصول")],
        "example": "Hypothesis: label slots + scan check bring cycle time inside TAKT and cut label errors "
                   "by at least 75%.",
        "example_cue": "پوجا کا مفروضہ",
        "script": "ٹیسٹ شروع کرنے سے پہلے اس کا منصوبہ بنائیں. ایک مفروضہ لکھیں. اگر ہم یہ بدلیں, تو یہ "
                  "توقع ہے. دائرہ, پیمانے, اور کس سے موازنہ کریں گے, طے کریں. فیصلے کا اصول پہلے سے طے "
                  "کریں. اپنائیں, بدلیں یا روکیں. پوجا کا مفروضہ واضح تھا. خانے اور اسکین چیک سائیکل ٹائم "
                  "کو TAKT کے اندر لے آئیں گے. اور لیبل کی غلطیاں کم از کم تین چوتھائی گھٹیں گی. آپ کے خیال "
                  "میں کیا ہوا?",
    },
    {
        "key": "p13", "num": 13, "title": "The Results",
        "points": [("Cycle time: 52 s down to 44 s", "سائیکل ٹائم باون سے"),
                   ("Good pumps per shift: 500 up to 610", "ہر شفٹ کے اچھے پمپ"),
                   ("Label errors: 12 down to 2 per 1,000", "لیبل کی غلطیاں"),
                   ("Walking: 4 m down to 1.2 m", "چلنا آدھے سے")],
        "example": "18 of 20 packers used the new method: 90% adoption.",
        "example_cue": "بیس میں سے اٹھارہ",
        "script": "ٹرائل کامیاب رہا, زیادہ تر. سائیکل ٹائم باون سے گھٹ کر چوالیس سیکنڈ ہو گیا. اب یہ TAKT "
                  "کے اندر ہے. ہر شفٹ کے اچھے پمپ پانچ سو سے بڑھ کر چھ سو دس ہو گئے. لیبل کی غلطیاں فی ہزار "
                  "بارہ سے دو رہ گئیں. چلنا آدھے سے زیادہ کم ہوا. اور بیس میں سے اٹھارہ پیکرز نے نیا طریقہ "
                  "اپنایا. یعنی نوے فیصد. تو کیا پوجا کل ہی اسے ہر جگہ لگا دیں?",
    },
    {
        "key": "p14", "num": 14, "title": "Adapt Before You Roll Out",
        "points": [("Not 100% adoption? Find out why", "دو پیکرز"),
                   ("Simplify the hard step, test again", "وہ قدم آسان کیا"),
                   ("Check other factors didn't cause it", "اور جانچیں کہ")],
        "example": "The two packers were left-handed. The slots were on the right. Mirror the layout.",
        "example_cue": "پتا چلا",
        "script": "ابھی نہیں. دو پیکرز نے طریقہ نہیں اپنایا. تو انہوں نے ان سے وجہ پوچھی. پتا چلا وہ بائیں "
                  "ہاتھ سے کام کرتے تھے, اور خانے دائیں طرف تھے. انہوں نے الٹی ترتیب سے وہ قدم آسان کیا, "
                  "اور پھر آزمایا. اور جانچیں کہ فائدہ کسی اور وجہ سے تو نہیں آیا, جیسے آسان ماڈل مکس یا "
                  "زیادہ عملہ. اس کے بعد ہی معیاری بنائیں. آپ کامیابی کیسے ناپیں گے?",
    },
    {
        "key": "p15", "num": 15, "title": "Measure, Standardize, Start",
        "points": [("Outcome, process, adoption, balance", "نتیجہ, عمل, اپنانا"),
                   ("Standardize, train, review at 30/60/90", "پھر معیاری بنائیں"),
                   ("Start tomorrow: 10 cycles, 3 people", "کل سے شروع کریں")],
        "example": "Pooja's 90-day review: errors held at 2 per 1,000, adoption at 100%.",
        "example_cue": "نوے دن پر",
        "script": "نتیجہ, عمل, اپنانا اور توازن ناپیں. کیا کچھ اور خراب ہوا, جیسے حفاظت یا لاگت? پھر معیاری "
                  "بنائیں, ہر شفٹ کو تربیت دیں, اور تیس, ساٹھ اور نوے دن پر جائزہ لیں. نوے دن پر پوجا کی "
                  "غلطیاں فی ہزار دو پر رکیں, اور ہر پیکر نے طریقہ اپنایا. کل سے شروع کریں. ایک تکلیف دہ "
                  "کام کے دس سائیکل دیکھیں, تین لوگوں سے بات کریں, اور ایک ضرورت لکھیں.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "steps", "items": [
        {"label": "Empathize", "with": 1}, {"label": "Define", "with": 1},
        {"label": "Ideate", "with": 1}, {"label": "Prototype", "with": 2},
        {"label": "Test", "with": 2}]},
    "p02": {"type": "icons", "items": [
        {"label": "Lean tools stay", "icon": "wrench", "with": 0},
        {"label": "Right problem first", "icon": "search", "with": 1},
        {"label": "Owned by the users", "icon": "hand", "tone": "good", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Imposed method", "sub": "Gone in two weeks", "icon": "cross", "tone": "bad", "with": "example"},
            {"label": "Co-designed method", "sub": "People keep it", "icon": "check", "tone": "good", "with": "example"}]}},
    "p03": {"type": "icons", "items": [
        {"label": "Observe", "icon": "search", "with": 0},
        {"label": "Facts first", "icon": "clipboard", "with": 1},
        {"label": "Small trials", "icon": "shape", "with": 2},
        {"label": "Acceptance", "icon": "person", "tone": "good", "with": 3}]},
    "p04": {"type": "icons", "items": [
        {"label": "Automating a mess", "icon": "gear", "tone": "bad", "with": 0},
        {"label": "Symptom only", "icon": "warning", "tone": "bad", "with": 1},
        {"label": "Can't be followed", "icon": "cross", "tone": "bad", "with": 2},
        {"label": "Big spend, no test", "icon": "trash", "tone": "bad", "with": 3}]},
    "p05": {"type": "steps", "items": [
        {"label": "Empathize", "with": 0}, {"label": "Define", "with": 0},
        {"label": "Ideate", "with": 0}, {"label": "Prototype", "with": 1},
        {"label": "Test", "with": 1}],
        "then": {"type": "icons", "with": 2, "items": [
            {"label": "Desirable", "sub": "Users need it", "icon": "person", "with": 2},
            {"label": "Feasible", "sub": "We can do it", "icon": "wrench", "with": 2},
            {"label": "Viable", "sub": "Worth the cost", "icon": "scale", "tone": "good", "with": 2}]}},
    "p06": {"type": "icons", "items": [
        {"label": "Observe", "icon": "search", "with": 0},
        {"label": "Interview", "icon": "person", "with": 1},
        {"label": "Shadow", "icon": "walk", "with": 2},
        {"label": "Say · think · do · feel", "icon": "clipboard", "with": 3}]},
    "p07": {"type": "flow", "items": [
        {"label": "Walk to the rack", "icon": "walk", "tone": "bad", "with": 0},
        {"label": "Look-alike labels", "icon": "label", "tone": "bad", "with": 1},
        {"label": "Wait for the printer", "icon": "clock", "tone": "bad", "with": 2}]},
    "p08": {"type": "doc", "items": [
        {"label": "User: the packers", "icon": "person", "with": 0},
        {"label": "Need: the right label at hand", "icon": "label", "with": "example"},
        {"label": "Insight: look-alikes and walking", "icon": "search", "with": "example"},
        {"label": "Baseline: 52 s vs 45 s, 12 per 1,000", "icon": "chartUp", "with": 2}]},
    "p09": {"type": "icons", "items": [
        {"label": "Brainwriting", "icon": "clipboard", "with": 0},
        {"label": "How might we…?", "icon": "key", "with": 1},
        {"label": "SCAMPER, 8 wastes", "icon": "search", "with": 2}],
        "then": {"type": "stat", "value": 23, "icon": "key", "label": "ideas in 30 minutes",
                 "unit": "packers, quality and stores", "with": "example"}},
    "p10": {"type": "versus", "items": [
        {"label": "New printer", "sub": "Score 4.10 of 5", "icon": "cross", "tone": "bad", "with": "example"},
        {"label": "Label slots + scan check", "sub": "Score 4.15 of 5", "icon": "check", "tone": "good", "with": "example"}]},
    "p11": {"type": "ladder", "top": "CHEAPEST", "bottom": "BIGGEST", "items": [
        {"label": "Paper, cardboard, tape", "icon": "shape", "with": 0},
        {"label": "One-station pilot", "icon": "pin", "with": 1},
        {"label": "Line trial", "icon": "sequence", "with": 1}],
        "then": {"type": "stat", "value": 1, "suffix": " slot per model", "icon": "label", "label": "cardboard, taped by the packer",
                 "unit": "scanner within reach", "with": "example"}},
    "p12": {"type": "flow", "items": [
        {"label": "Hypothesis", "icon": "key", "with": 0},
        {"label": "Scope and metrics", "icon": "clipboard", "with": 1},
        {"label": "Adopt · adapt · stop", "icon": "scale", "tone": "good", "with": 2}]},
    "p13": {"type": "compare", "before": {"label": "Before", "value": 12}, "after": {"label": "Trial", "value": 2},
            "unit": "label errors per 1,000 pumps", "note": "Cycle 52 s → 44 s · 500 → 610 good pumps", "with": 2,
            "then": {"type": "stat", "value": 90, "suffix": "%", "icon": "person", "label": "adoption",
                     "unit": "18 of 20 packers", "with": "example"}},
    "p14": {"type": "flow", "items": [
        {"label": "Ask why", "icon": "person", "with": 0},
        {"label": "Mirror the layout", "icon": "shape", "with": 1},
        {"label": "Check the model mix", "icon": "search", "with": 2},
        {"label": "Then standardize", "icon": "check", "tone": "good", "with": 2}]},
    "p15": {"type": "timeline", "items": [
        {"label": "Standardize, train", "sub": "Day 0", "icon": "clipboard", "with": 1},
        {"label": "Review", "sub": "30 · 60", "icon": "search", "with": 1},
        {"label": "Errors held at 2", "sub": "90 days", "icon": "check", "tone": "good", "with": "example"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "Which is the best Design Thinking challenge statement?",
        "options": ["We need a faster label printer at packing",
                    "Packers need the right label at hand, because look-alike labels and walking cause errors",
                    "Packers must be more careful with labels"],
        "correct": 1,
        "explanation": "It names the user, the need and the insight, without choosing a solution or blaming "
                       "anyone. The others are a solution and a blame.",
        "q_script": "فوری جانچ. ان میں سے بہترین چیلنج بیان کون سا ہے? چند سیکنڈ لیں.",
        "a_script": "دوسرا والا. یہ صارف, ضرورت اور بصیرت بتاتا ہے. پہلا تو پہلے سے حل ہے, اور آخری صرف الزام "
                    "ہے.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "A pilot cuts cycle time, but only 6 of 10 operators use the new method. What next?",
        "options": ["Roll it out: the numbers improved",
                    "Ask the other four why, simplify, and test again",
                    "Make it mandatory and audit daily"],
        "correct": 1,
        "explanation": "Low adoption is evidence too. Find out what makes the method hard for those users, "
                       "improve it, and re-test before you standardize.",
        "q_script": "ایک اور, اور یہ ایک صورتحال ہے. ایک پائلٹ سائیکل ٹائم کم کرتا ہے. مگر دس میں سے صرف چھ "
                    "آپریٹر نیا طریقہ اپناتے ہیں. ٹیم کو کیا کرنا چاہیے? ذرا سوچیں.",
        "a_script": "باقی چار سے وجہ پوچھیں, مشکل حصہ آسان کریں, اور پھر آزمائیں. کم اپنانا بھی ثبوت ہے, تو "
                    "اسے کسی بھی اور نتیجے کی طرح لیں.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
