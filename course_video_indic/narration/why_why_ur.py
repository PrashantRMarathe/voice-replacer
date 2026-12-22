"""why_why in Urdu, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Urdu neural female voice (ur-PK-UzmaNeural).

  bash tools/build_hindi.sh why_why_ur --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "ww_ur"
NAME = "why_why_ur"
LANG = "ur"
VOICE = "ur-PK-UzmaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Urdu script for the voice. Longest first.
SPOKEN = {
    "X-Matrix": "ایکس میٹرکس",
    "Why-Why": "وائی وائی",
    "Pareto": "پیریٹو",
    "Gemba": "گیمبا",
    "5W2H": "فائیو ڈبلیو ٹو ایچ",
    "FMEA": "ایف ایم ای اے",
    "HDMI": "ایچ ڈی ایم آئی",
    "SOP": "ایس او پی",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "اِکیس فون فائنل ٹیسٹ میں چارجنگ میں فیل ہوئے. پہلا جواب فوراً آیا. آپریٹر کی غلطی. دو دن "
    "بعد پھر یہی ہوا. جانی پہچانی بات ہے نا? اس سبق میں آپ Why-Why تجزیہ سیکھیں گے, جسے اکثر "
    "پانچ کیوں کہتے ہیں. آپ دیکھیں گے کہ آسان جواب سے آگے کیسے کھودیں, ایسی وجہ تک جسے آپ "
    "ثابت اور کنٹرول کر سکیں. ہم موبائل فون لائن کی کوالٹی انجینئر نیہا کے ساتھ چلیں گے, جو "
    "بالکل یہی کرتی ہیں."
)
OUTRO_SCRIPT = (
    "تو تین باتیں یاد رکھیں. واضح مسئلے سے شروع کریں, اور پہلے اپنے کسٹمر کو بچائیں. ہر کیوں "
    "کو ثبوت سے سہارا دیں, اور جڑ کی وجہ کہنے سے پہلے اسے آزمائیں. اور دونوں ٹھیک کریں, یہ "
    "کیسے ہوا, اور یہ کیوں بچ نکلا. اس ہفتے کا کام یہ ہے. ایک بار بار ہونے والی خرابی لیں, "
    "اور اس کا 5W2H بیان لکھیں. یہ سبق مکمل کرنے پر شاباش. اگلے سبق میں آپ X-Matrix سیکھیں "
    "گے, جو حکمتِ عملی کو عمل سے جوڑتا ہے."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Why-Why Is",
        "points": [("Ask why, again and again, with facts", "Why-Why تجزیہ کا مطلب ہے"),
                   ("Five isn't a rule", "مگر پانچ کوئی اصول نہیں"),
                   ("Stop at a cause you can prove & control", "آپ تب رُکتے ہیں")],
        "example": "Charging failure is the symptom: connector seating, board damage, fixture contact or "
                   "tester setup could cause it.",
        "example_cue": "نیہا کی لائن پر",
        "script": "اصل خیال یہ ہے. Why-Why تجزیہ کا مطلب ہے بار بار پوچھنا کہ مسئلہ کیوں ہوا, اور ہر جواب "
                  "کے پیچھے حقائق ہوں. اسے اکثر پانچ کیوں کہتے ہیں, مگر پانچ کوئی اصول نہیں. آپ تب رُکتے "
                  "ہیں جب ایسی وجہ تک پہنچیں جسے ثابت اور کنٹرول کر سکیں. نیہا کی لائن پر چارجنگ فیل ہونا "
                  "علامت ہے. وجہ کنیکٹر کا ٹھیک نہ بیٹھنا, بورڈ کا نقصان, فکسچر کا رابطہ, یا ٹیسٹر کی سیٹنگ "
                  "ہو سکتی ہے. جانچ سے پہلے ان میں سے کوئی بھی جڑ کی وجہ نہیں. تو یہ دوسرے ٹولز کے ساتھ "
                  "کیسے جڑتا ہے?",
    },
    {
        "key": "p02", "num": 2, "title": "Why-Why & Root Cause Analysis",
        "points": [("One tool inside root cause analysis", "Why-Why جڑ کی وجہ کے تجزیے"),
                   ("Go to the real place, see the real product", "اصل جگہ پر جائیں"),
                   ("What evidence supports this why?", "پوچھیں کہ اس کیوں کا ثبوت"),
                   ("Human action is a clue, not the answer", "اور انسانی عمل کو")],
        "example": "Missing screws on an audio line: 'operator forgot' wasn't enough — the team checked the "
                   "feeder and sequence.",
        "example_cue": "جب آڈیو لائن پر پیچ غائب",
        "script": "Why-Why جڑ کی وجہ کے تجزیے کا ایک ٹول ہے. فش بون, Pareto چارٹ اور تجربات بھی اس کے ساتھ "
                  "ہیں. یہ وجہ اور اثر کی واضح زنجیر کے لیے سب سے اچھا ہے. اصل جگہ پر جائیں, اور اصل پروڈکٹ "
                  "دیکھیں. ہر قدم پر پوچھیں کہ اس کیوں کا ثبوت کیا ہے. اور انسانی عمل کو سراغ سمجھیں, آخری "
                  "جواب نہیں. جب آڈیو لائن پر پیچ غائب ہوئے, تو یہ کہنا کہ آپریٹر بھول گیا, کافی نہیں تھا. "
                  "ٹیم نے فیڈر اور ترتیب چیک کی. تو شروع کہاں سے کریں?",
    },
    {
        "key": "p03", "num": 3, "title": "Step 1: Define with 5W2H",
        "points": [("A sharp problem statement", "ایک واضح مسئلے کے بیان"),
                   ("5W2H: what, where, when, how found, how many", "5W2H استعمال کریں"),
                   ("Include the last known good", "آخری معلوم ٹھیک حالت")],
        "example": "Line 2: 21 of 700 phones (3%) failed charging after the 11:00 fixture change; the shift "
                   "before ran under 0.5%.",
        "example_cue": "لائن دو پر",
        "script": "ایک واضح مسئلے کے بیان سے شروع کریں. مبہم مسئلے کے جواب بھی مبہم ہوتے ہیں. 5W2H استعمال "
                  "کریں. کیا فیل ہوا, کہاں, کب, کیسے پتا چلا, اور کتنے. آخری معلوم ٹھیک حالت بھی لکھیں. یہ "
                  "رہا نیہا کا بیان. لائن دو پر, سات سو میں سے اِکیس فون چارجنگ میں فیل ہوئے. یہ تین فیصد "
                  "ہے, گیارہ بجے فکسچر بدلنے کے فوراً بعد. پچھلی شفٹ میں یہ آدھے فیصد سے کم تھا. دیکھیں, اس "
                  "سے کتنا کچھ پتا چل جاتا ہے. لیکن جو فون پہلے ہی بن چکے, ان کا کیا?",
    },
    {
        "key": "p04", "num": 4, "title": "Step 2: Contain First",
        "points": [("Protect your customer first", "اپنے کسٹمر کو بچائیں"),
                   ("Find the last known good point", "آخری معلوم ٹھیک نقطہ"),
                   ("Hold stock physically and in the system", "وہ اسٹاک جسمانی طور پر"),
                   ("Reconcile every unit", "پھر ہر یونٹ کا حساب")],
        "example": "Sorting 100% protects the customer — it doesn't prove you've removed the cause.",
        "example_cue": "سو فیصد چھانٹی",
        "script": "تجزیے سے پہلے اپنے کسٹمر کو بچائیں. کنٹینمنٹ تفتیش کے دوران خطرہ محدود رکھتی ہے. آخری "
                  "معلوم ٹھیک نقطہ ڈھونڈیں, اور اس کے بعد بنا ہر سیریل یا لاٹ. وہ اسٹاک جسمانی طور پر "
                  "روکیں, اور سسٹم میں بھی. پھر ہر یونٹ کا حساب ملائیں. اسکرین شدہ, فیل, دوبارہ کام شدہ, "
                  "جاری شدہ, یا زیرِ التوا. نیہا نے فکسچر بدلنے کے بعد بنا ہر فون روک لیا. مگر یہاں ایک جال "
                  "ہے. سو فیصد چھانٹی کسٹمر کو بچاتی ہے. یہ ثابت نہیں کرتی کہ وجہ ختم ہو گئی. تو آگے کیا "
                  "ہے?",
    },
    {
        "key": "p05", "num": 5, "title": "Step 3: Facts at the Gemba",
        "points": [("Compare failed vs known-good units", "فیل یونٹس کا ٹھیک یونٹس سے موازنہ"),
                   ("Check settings, fixtures, versions, lots", "سیٹنگز, فکسچرز"),
                   ("Preserve evidence before adjusting", "کسی کے کچھ بدلنے سے پہلے ثبوت"),
                   ("Saw · source · might mean", "تین کالم رکھیں")],
        "example": "Neha photographed and labeled each failed phone by serial, then pulled the tester and "
                   "maintenance logs.",
        "example_cue": "نیہا نے ہر فیل فون",
        "script": "آپ کا تجزیہ اتنا ہی اچھا ہے جتنا آپ کا ثبوت. Gemba پر جائیں, اور فیل یونٹس کا ٹھیک یونٹس "
                  "سے موازنہ کریں. سیٹنگز, فکسچرز, کیلیبریشن, سافٹ ویئر ورژن اور سپلائر لاٹ چیک کریں. کسی "
                  "کے کچھ بدلنے سے پہلے ثبوت محفوظ کریں. نیہا نے ہر فیل فون کی تصویر لی اور سیریل نمبر سے "
                  "لیبل لگایا. پھر ٹیسٹر لاگز اور مینٹیننس ریکارڈ نکالے. تین کالم رکھیں. آپ نے کیا دیکھا, "
                  "وہ کہاں سے آیا, اور اس کا مطلب کیا ہو سکتا ہے. اب آپ کیوں پوچھنے کو تیار ہیں.",
    },
    {
        "key": "p06", "num": 6, "title": "Step 4: Build the Chain",
        "points": [("Start from the observed event", "جو واقعہ دیکھا"),
                   ("Each arrow is a claim you can check", "ہر تیر ایک دعویٰ ہے"),
                   ("Facts, not 'carelessness'", "ٹھوس حقائق لیں"),
                   ("Branch when causes combine", "زنجیر کو شاخوں میں بانٹیں")],
        "example": "Wrong carton label → old print job → software allowed it → printer not linked to the "
                   "scanned product.",
        "example_cue": "غلط کارٹن لیبل",
        "script": "جو واقعہ دیکھا, اسے سب سے اوپر لکھیں. پوچھیں یہ کیوں ہوا. پھر پوچھیں وہ حالت کیوں موجود "
                  "تھی. ہر تیر ایک دعویٰ ہے جسے جانچا جا سکے. پوچھیں خرابی کیوں ہوئی, یہ کبھی نہیں کہ قصور "
                  "کس کا ہے. ٹھوس حقائق لیں, لاپروائی جیسے لیبل نہیں. پیکنگ کی ایک مثال. غلط کارٹن لیبل ایک "
                  "پرانے پرنٹ جاب سے نکلا. سافٹ ویئر نے اسے ہونے دیا, کیونکہ پرنٹر اسکین شدہ پروڈکٹ سے جڑا "
                  "نہیں تھا. جب ایک سے زیادہ وجوہات ہوں, زنجیر کو شاخوں میں بانٹیں.",
    },
    {
        "key": "p07", "num": 7, "title": "Occurrence, Escape & System",
        "points": [("Occurrence: how the defect was made", "بننے کی وجہ بتاتی"),
                   ("Escape: why nobody caught it", "بچ نکلنے کی وجہ بتاتی"),
                   ("System: why controls missed the risk", "اور سسٹم کی وجہ"),
                   ("Each needs its own fix", "ہر ایک کو اپنا")],
        "example": "Fixture allows partial battery seating (occurrence); final test missed intermittent "
                   "contact (escape).",
        "example_cue": "نیہا کی لائن پر",
        "script": "مکمل تجزیے میں عموماً ایک سے زیادہ زنجیریں ہوتی ہیں. بننے کی وجہ بتاتی ہے کہ خرابی کیسے "
                  "بنی. بچ نکلنے کی وجہ بتاتی ہے کہ کسی نے اسے کیوں نہیں پکڑا. اور سسٹم کی وجہ بتاتی ہے کہ "
                  "آپ کے کنٹرولز شروع ہی میں خطرہ کیوں نہ دیکھ سکے. نیہا کی لائن پر, ایک فکسچر بیٹری کو "
                  "آدھا بیٹھنے دے سکتا تھا. یہ بننے کی وجہ ہے. فائنل ٹیسٹ نے رُک رُک کر ہونے والا رابطہ چیک "
                  "نہیں کیا. یہ بچ نکلنا ہے. ہر ایک کو اپنا الگ حل چاہیے. مگر اگر ممکنہ وجوہات بہت سی ہوں "
                  "تو?",
    },
    {
        "key": "p08", "num": 8, "title": "Fishbone & Pareto",
        "points": [("Fishbone: 6 cause groups", "فش بون ڈایاگرام خیالات"),
                   ("Pareto: rank by frequency", "Pareto چارٹ خرابیوں"),
                   ("Rare safety risks still matter", "مگر ایک نایاب حفاظتی خطرہ"),
                   ("A fishbone is guesses, not proof", "فش بون اندازوں کی فہرست")],
        "example": "Neha's top two defect types made up 65% of the total — that's where she focused first.",
        "example_cue": "نیہا کی سب سے بڑی دو",
        "script": "جب کئی وجوہات ممکن ہوں, کھلے دائرے سے شروع کریں. فش بون ڈایاگرام خیالات کو لوگ, مشین, "
                  "طریقہ, مٹیریل, پیمائش اور ماحول کے تحت گروپ کرتا ہے. Pareto چارٹ خرابیوں کو اس حساب سے "
                  "ترتیب دیتا ہے کہ وہ کتنی بار ہوتی ہیں. نیہا کی سب سے بڑی دو خرابی کی قسمیں کُل کا پینسٹھ "
                  "فیصد تھیں. انہوں نے پہلے انہی پر توجہ دی. مگر ایک نایاب حفاظتی خطرہ اب بھی اہم ہے, گنتی "
                  "کم ہو تب بھی. اور یاد رکھیں, فش بون اندازوں کی فہرست ہے, ثبوت نہیں. تو وجہ ثابت کیسے "
                  "کریں?",
    },
    {
        "key": "p09", "num": 9, "title": "Prove the Cause",
        "points": [("Predict what should change", "ٹرائل سے پہلے"),
                   ("Keep other factors fixed", "باقی عوامل ایک جیسے رکھیں"),
                   ("Test good and bad, across shifts", "ٹھیک اور خراب دونوں")],
        "example": "Good vs worn fixture pins, with the same parts: the failures followed the worn pins.",
        "example_cue": "نیہا کو گِھسی ہوئی",
        "script": "منطقی زنجیر کافی نہیں. اسے آزمانا ہوگا. ٹرائل سے پہلے لکھیں کہ اگر آپ کی وجہ سچ ہے تو "
                  "کیا بدلنا چاہیے. باقی عوامل ایک جیسے رکھیں, جیسے مٹیریل لاٹ اور پروگرام ورژن. ٹھیک اور "
                  "خراب دونوں حالتیں, مختلف شفٹوں میں آزمائیں. نیہا کو گِھسی ہوئی فکسچر پن پر شک تھا. انہوں "
                  "نے اُنہی پرزوں کے ساتھ ٹھیک پنیں اور گِھسی پنیں آزمائیں. فیل گِھسی پنوں کے ساتھ گئے. کیا "
                  "چیز انہیں غلط ثابت کرتی? ایسے فیل جو ٹھیک پنوں کے ساتھ رہتے.",
    },
    {
        "key": "p10", "num": 10, "title": "Corrective Action & Poka Yoke",
        "points": [("Fix the cause, not the symptom", "اب وجہ ٹھیک کریں"),
                   ("Engineered prevention beats reminders", "انجینئرڈ روک تھام"),
                   ("Fix occurrence + independent escape check", "بننے کی وجہ ٹھیک کریں"),
                   ("Update FMEA, SOP, training", "پھر FMEA")],
        "example": "Wrong audio labels: the printer now needs a matching serial scan first. Retraining "
                   "relies on memory.",
        "example_cue": "آڈیو ڈیوائسز پر غلط لیبل",
        "script": "اب وجہ ٹھیک کریں, صرف علامت نہیں. انجینئرڈ روک تھام یاد دہانیوں سے بہتر ہے. جیسے کیڈ "
                  "فکسچر, بارکوڈ انٹرلاک, اور موجودگی سینسر. بننے کی وجہ ٹھیک کریں, اور بچ نکلنے کے لیے ایک "
                  "آزاد چیک لگائیں. پھر FMEA, SOP اور ٹریننگ اپڈیٹ کریں. آڈیو ڈیوائسز پر غلط لیبل کے لیے, "
                  "پرنٹر کو اب پہلے ملتا ہوا سیریل اسکین چاہیے. دوبارہ ٹریننگ عموماً کمزور حل کیوں ہے? "
                  "کیونکہ وہ یادداشت پر چلتی ہے, اور یادداشت چُوک جاتی ہے. آپ کیسے جانیں کہ حل کام کر گیا?",
    },
    {
        "key": "p11", "num": 11, "title": "Verify & Close",
        "points": [("Finished ≠ proven", "کام مکمل کرنا"),
                   ("Challenge: good, bad, boundary samples", "نئے کنٹرول کو"),
                   ("Watch recurrence and yield", "دہراؤ اور فرسٹ پاس"),
                   ("No new downtime or false rejects", "چیک کریں کہ نیا")],
        "example": "Neha's closure rule: zero repeats over 10 production days, challenge tests passed, every "
                   "suspect unit accounted for.",
        "example_cue": "نیہا نے اپنے پلانٹ",
        "script": "کام مکمل کرنا یہ ثابت کرنا نہیں کہ وہ کام کرتا ہے. نئے کنٹرول کو ٹھیک, خراب اور سرحدی "
                  "نمونوں سے آزمائیں. دہراؤ اور فرسٹ پاس ییلڈ پر نظر رکھیں, شفٹوں, ماڈلز اور چینج اوورز "
                  "میں. چیک کریں کہ نیا ڈاؤن ٹائم یا غلط ریجیکٹ پیدا نہ ہوئے ہوں. نیہا نے اپنے پلانٹ کے "
                  "ساتھ بندش کا اصول طے کیا. دس پروڈکشن دنوں میں صفر دہراؤ, چیلنج ٹیسٹ پاس, اور ہر مشکوک "
                  "یونٹ کا حساب. آپ کا پلانٹ اپنا اصول خود طے کرے. پھر کوالٹی اس کی منظوری دے.",
    },
    {
        "key": "p12", "num": 12, "title": "Why-Why KPIs",
        "points": [("Measure speed and results", "رفتار اور نتائج دونوں"),
                   ("Leading: fast containment, verified actions", "لیڈنگ پیمانوں"),
                   ("Lagging: defect rate, recurrence", "لیگنگ پیمانوں"),
                   ("Keep definitions stable", "تعریفیں مستقل رکھیں")],
        "example": "50 → 15 defects = a 70% drop. ₹1.2 lakh cost, ₹30,000 saved a month = 4-month payback.",
        "example_cue": "نیہا کی خرابیاں",
        "script": "رفتار اور نتائج دونوں ناپیں. لیڈنگ پیمانوں میں تیز کنٹینمنٹ اور تصدیق شدہ اقدامات ہیں. "
                  "لیگنگ پیمانوں میں خرابی کی شرح اور دہراؤ ہیں. تعریفیں مستقل رکھیں, تاکہ کوئی تعریف بدل "
                  "کر نمبر بہتر نہ کرے. نیہا کی خرابیاں اُسی حجم پر پچاس سے پندرہ پر آ گئیں. یہ ستر فیصد "
                  "کمی ہے. ان کے حل پر ایک اعشاریہ دو لاکھ روپے لگے, اور ہر مہینے تیس ہزار بچتے ہیں. تو چار "
                  "مہینے میں پیسے واپس. آپ کی ٹیم آج ان میں سے کیا ٹریک کرتی ہے?",
    },
    {
        "key": "p13", "num": 13, "title": "Case Study: Charging Failure",
        "points": [("Phone or tester? Test that first", "خرابی فون میں تھی"),
                   ("Retested on a second tester: still failed", "انہوں نے فیل فون دوسرے ٹیسٹر"),
                   ("Worn pin on the assembly fixture", "بیٹری کنیکٹر آدھا"),
                   ("Fix: new pins, life limits, setup check", "ان کا حل")],
        "example": "The failed phones failed again on a second tester: the phones really were faulty.",
        "example_cue": "وہ وہاں بھی فیل",
        "script": "نیہا کا کیس یوں جڑا. خرابی فون میں تھی یا ٹیسٹر میں? انہوں نے فیل فون دوسرے ٹیسٹر پر "
                  "دوبارہ ٹیسٹ کیے. وہ وہاں بھی فیل ہوئے, تو فون واقعی خراب تھے. زنجیر یوں چلی. بیٹری "
                  "کنیکٹر آدھا بیٹھا تھا, کیونکہ نئے اسمبلی فکسچر کی گِھسی اسپرنگ پن اسے پورا نہیں دباتی "
                  "تھی. وہ گِھسی ہوئی تھی کیونکہ بدلنے کا کوئی وقفہ طے نہیں تھا. ان کا حل نئی پنیں, عمر کی "
                  "حد, اور سیٹ اپ چیک تھا. کیا آپ پہلے ٹیسٹر چیک کرتے?",
    },
    {
        "key": "p14", "num": 14, "title": "Set-Top Box & Audio",
        "points": [("Different products, different evidence", "مختلف پروڈکٹس کو"),
                   ("Set-top box: HDMI soldering, firmware, tester", "سیٹ ٹاپ باکس پر"),
                   ("Audio: trace kit, packing sequence, scans", "آڈیو ڈیوائس میں ریموٹ"),
                   ("Deploy proven fixes to similar lines", "حل ثابت ہو جائے")],
        "example": "Missing remote: the kit skipped it, then the carton closed without a remote scan.",
        "example_cue": "کٹ میں ریموٹ چھوٹ گیا",
        "script": "مختلف پروڈکٹس کو مختلف ثبوت چاہیے. سیٹ ٹاپ باکس پر ڈسپلے نہ آئے, تو آپ HDMI سولڈرنگ, فرم "
                  "ویئر اور ٹیسٹر سیٹنگز چیک کریں گے. اور پوچھیں گے کہ لائن کے آخر والے ڈسپلے چیک نے اسے "
                  "کیوں نہ پکڑا. آڈیو ڈیوائس میں ریموٹ نہ ہو, تو آپ کٹ, پیکنگ کی ترتیب اور اسکین ٹریس کریں "
                  "گے. کٹ میں ریموٹ چھوٹ گیا. پھر کارٹن ریموٹ اسکین کے بغیر بند ہو گیا. حل ثابت ہو جائے تو "
                  "اسے ملتی جلتی لائنوں پر بھی لگائیں. رول آؤٹ پلان کے لیے تیار?",
    },
    {
        "key": "p15", "num": 15, "title": "90-Day Deployment",
        "points": [("Pilot line + a few facilitators", "ایک زیادہ خطرے والی"),
                   ("Days 1–30: triggers, roles, templates", "پہلے تیس دنوں میں"),
                   ("Days 31–60: investigate, test hypotheses", "اگلے تیس میں"),
                   ("Days 61–90: challenge, update, spread", "آخری تیس میں")],
        "example": "Audit for real samples and verified links — not neat forms.",
        "example_cue": "آڈٹ میں اصل نمونے",
        "script": "Why-Why کو روزانہ مینجمنٹ کا حصہ بنائیں. ایک زیادہ خطرے والی پائلٹ لائن سے شروع کریں, "
                  "اور چند فیسلیٹیٹرز کو تربیت دیں. پہلے تیس دنوں میں ٹرگر, کردار اور ٹیمپلیٹ طے کریں. اگلے "
                  "تیس میں اصل تفتیشیں چلائیں اور اپنے مفروضے آزمائیں. آخری تیس میں حل چیلنج ٹیسٹ کریں, "
                  "کنٹرول اپڈیٹ کریں, اور سبق پھیلائیں. آڈٹ میں اصل نمونے اور تصدیق شدہ کڑیاں دیکھیں, صاف "
                  "فارم نہیں. یاد رکھیں, تب تک کیوں پوچھیں جب تک وجہ ثابت نہ کر سکیں. پھر اسے دہرانا ناممکن "
                  "بنا دیں.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "flow", "items": [
        {"label": "Why?", "sub": "Backed by a fact", "icon": "search", "with": 0},
        {"label": "Why again?", "sub": "Five isn't a rule", "icon": "count", "with": 1},
        {"label": "A cause you can prove & control", "icon": "key", "tone": "good", "with": 2}],
        "then": {"type": "icons", "with": "example", "items": [
            {"label": "Connector seating", "icon": "pin", "with": "example"},
            {"label": "Board damage", "icon": "chip", "with": "example"},
            {"label": "Fixture contact", "icon": "wrench", "with": "example"},
            {"label": "Tester setup", "icon": "test", "with": "example"}]}},
    "p02": {"type": "icons", "items": [
        {"label": "Why-Why", "sub": "One tool of many", "icon": "search", "tone": "good", "with": 0},
        {"label": "Real place, real product", "icon": "walk", "with": 1},
        {"label": "Evidence for every why", "icon": "clipboard", "with": 2},
        {"label": "People are a clue", "icon": "person", "with": 3}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Operator forgot", "sub": "Not enough", "icon": "person", "with": "example"},
            {"label": "Check the feeder and sequence", "sub": "Facts", "icon": "search", "with": "example"}]}},
    "p03": {"type": "doc", "items": [
        {"label": "Problem statement · Line 2", "icon": "label", "with": 0},
        {"label": "What: charging failure at final test", "icon": "power", "with": 1},
        {"label": "When: after the 11:00 fixture change", "icon": "clock", "with": 1},
        {"label": "How many: 21 of 700 phones (3%)", "icon": "count", "with": 1},
        {"label": "Last known good: under 0.5%", "icon": "check", "with": 2}]},
    "p04": {"type": "flow", "items": [
        {"label": "Protect the customer", "icon": "shield", "with": 0},
        {"label": "Find the last known good", "icon": "search", "with": 1},
        {"label": "Hold stock: floor and system", "icon": "lock", "with": 2},
        {"label": "Reconcile every unit", "icon": "count", "tone": "good", "with": 3}]},
    "p05": {"type": "icons", "items": [
        {"label": "Failed vs known-good", "icon": "scale", "with": 0},
        {"label": "Settings, versions, lots", "icon": "gear", "with": 1},
        {"label": "Preserve the evidence", "icon": "camera", "with": 2},
        {"label": "Saw · source · meaning", "icon": "clipboard", "with": 3}]},
    "p06": {"type": "icons", "items": [
        {"label": "Start from the event", "icon": "search", "with": 0},
        {"label": "Each arrow: a claim to check", "icon": "check", "with": 1},
        {"label": "Facts, not labels", "icon": "cross", "tone": "bad", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Wrong carton label", "icon": "label", "tone": "bad", "with": "example"},
            {"label": "Old print job", "icon": "sequence", "with": "example"},
            {"label": "Software allowed it", "icon": "chip", "with": "example"},
            {"label": "Printer not linked to the scan", "icon": "barcode", "tone": "good", "with": "example"}]}},
    "p07": {"type": "icons", "items": [
        {"label": "Occurrence", "sub": "How it was made", "icon": "wrench", "with": 0},
        {"label": "Escape", "sub": "Why nobody caught it", "icon": "search", "with": 1},
        {"label": "System", "sub": "Why controls missed it", "icon": "gear", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Fixture allows partial seating", "sub": "Occurrence", "icon": "pin", "tone": "bad", "with": "example"},
            {"label": "Final test misses intermittent contact", "sub": "Escape", "icon": "test", "tone": "bad", "with": "example"},
            {"label": "A fix for each", "icon": "check", "tone": "good", "with": 3}]}},
    "p08": {"type": "icons", "items": [
        {"label": "Fishbone: 6 groups", "icon": "gear", "with": 0},
        {"label": "Pareto: rank by count", "icon": "chartUp", "with": 1},
        {"label": "Rare safety risks", "icon": "warning", "tone": "bad", "with": 2},
        {"label": "Guesses, not proof", "icon": "search", "with": 3}],
        "then": {"type": "bars", "label": "", "note": "Top two = 65% of defects", "with": "example", "items": [
            {"label": "Type 1", "value": 40, "tone": "bad", "with": "example"},
            {"label": "Type 2", "value": 25, "tone": "bad", "with": "example"},
            {"label": "Type 3", "value": 15, "with": "example"},
            {"label": "Type 4", "value": 12, "with": "example"},
            {"label": "Other", "value": 8, "with": "example"}]}},
    "p09": {"type": "steps", "items": [
        {"label": "Predict the change", "with": 0}, {"label": "Fix other factors", "with": 1},
        {"label": "Test good and bad", "with": 2}, {"label": "Across shifts", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Worn pins", "sub": "Failures followed", "icon": "pin", "with": "example"},
            {"label": "Good pins", "sub": "Same parts passed", "icon": "check", "with": "example"}]}},
    "p10": {"type": "ladder", "top": "STRONGEST", "bottom": "WEAKEST", "items": [
        {"label": "Keyed fixture, interlock", "icon": "key", "with": 1},
        {"label": "Presence sensor", "icon": "sensor", "with": 1},
        {"label": "Independent escape check", "icon": "search", "with": 2},
        {"label": "Retraining, reminders", "icon": "warning", "tone": "bad", "with": "example"}]},
    "p11": {"type": "icons", "items": [
        {"label": "Known-good", "icon": "check", "tone": "good", "with": 1},
        {"label": "Known-bad", "icon": "cross", "tone": "bad", "with": 1},
        {"label": "Boundary samples", "icon": "scale", "with": 1},
        {"label": "Recurrence and yield", "icon": "chartUp", "with": 2}],
        "then": {"type": "doc", "with": "example", "items": [
            {"label": "Closure rule · Line 2", "icon": "label", "with": "example"},
            {"label": "Zero repeats in 10 production days", "icon": "calendar", "with": "example"},
            {"label": "Challenge tests passed", "icon": "test", "with": "example"},
            {"label": "Every suspect unit accounted for", "icon": "count", "with": "example"},
            {"label": "Quality signs it off", "icon": "person", "with": "example"}]}},
    "p12": {"type": "icons", "items": [
        {"label": "Speed and results", "icon": "clock", "with": 0},
        {"label": "Leading: fast containment", "icon": "shield", "with": 1},
        {"label": "Lagging: defects, repeats", "icon": "chartDown", "with": 2},
        {"label": "Stable definitions", "icon": "scale", "with": 3}],
        "then": {"type": "compare", "before": {"label": "Before", "value": 50}, "after": {"label": "After", "value": 15},
                 "unit": "charging defects, same volume", "note": "A 70% drop · 4-month payback", "with": "example"}},
    "p13": {"type": "flow", "items": [
        {"label": "Phone or tester?", "icon": "search", "with": 0},
        {"label": "Second tester: still failed", "icon": "test", "with": 1},
        {"label": "Worn assembly-fixture pin, no replacement interval", "icon": "pin", "tone": "bad", "with": 2},
        {"label": "New pins, life limits, setup check", "icon": "check", "tone": "good", "with": 3}]},
    "p14": {"type": "icons", "items": [
        {"label": "Set-top box", "sub": "HDMI, firmware, tester", "icon": "chip", "with": 1},
        {"label": "Audio device", "sub": "Kit, sequence, scans", "icon": "wave", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Kit skipped the remote", "icon": "tray", "tone": "bad", "with": "example"},
            {"label": "Carton closed, no remote scan", "icon": "box", "tone": "bad", "with": "example"},
            {"label": "Spread the proven fix", "icon": "sequence", "tone": "good", "with": 3}]}},
    "p15": {"type": "timeline", "items": [
        {"label": "Triggers, roles, templates", "sub": "Days 1–30", "icon": "clipboard", "with": 1},
        {"label": "Investigate, test hypotheses", "sub": "31–60", "icon": "search", "with": 2},
        {"label": "Challenge, update, spread", "sub": "61–90", "icon": "chartUp", "with": 3}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p07",
        "question": "Final test didn't detect a half-seated battery connector. What kind of cause is that?",
        "options": ["Occurrence cause", "Escape cause", "System cause"],
        "correct": 1,
        "explanation": "The defect was made earlier (occurrence). The escape cause explains why the detection "
                       "barrier — here, final test — didn't catch it.",
        "q_script": "فوری جانچ. فائنل ٹیسٹ نے آدھا بیٹھا بیٹری کنیکٹر نہیں پکڑا. یہ کس قسم کی وجہ ہے? چند "
                    "سیکنڈ سوچیں.",
        "a_script": "یہ بچ نکلنے کی وجہ ہے. خرابی پہلے بنی تھی. بچ نکلنا بتاتا ہے کہ ہمارے چیک اسے کیوں نہ "
                    "پکڑ سکے.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "30 cartons got wrong labels and someone says “operator error”. What should the team do "
                    "FIRST?",
        "options": ["Retrain the operator and close it", "Contain suspect cartons, then ask why the process allowed it",
                    "Put a reminder sign at packing"],
        "correct": 1,
        "explanation": "Contain first, then find why the process allowed a wrong label at all. Retraining or a "
                       "sign relies on memory, so it rarely stops a repeat.",
        "q_script": "ایک اور, اور یہ ایک منظر ہے. تیس کارٹنوں پر غلط لیبل لگے, اور کوئی کہتا ہے آپریٹر کی "
                    "غلطی. ٹیم کو پہلے کیا کرنا چاہیے? سوچیں.",
        "a_script": "پہلے مشکوک کارٹن روکیں. پھر پوچھیں کہ عمل نے غلط لیبل کی اجازت ہی کیوں دی. دوبارہ ٹریننگ "
                    "یا نوٹس بورڈ یادداشت پر چلتے ہیں, اس لیے دہراؤ شاذ ہی روکتے ہیں.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
