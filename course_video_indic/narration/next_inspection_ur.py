"""next_inspection in Urdu, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Urdu neural female voice (ur-PK-UzmaNeural).

  bash tools/build_hindi.sh next_inspection_ur --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "ni_ur"
NAME = "next_inspection_ur"
LANG = "ur"
VOICE = "ur-PK-UzmaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Urdu script for the voice. Longest first.
SPOKEN = {
    "One Point Lesson": "ون پوائنٹ لیسن",
    "Next Inspection": "نیکسٹ انسپیکشن",
    "Poka Yoke": "پوکا یوکے",
    "Pareto": "پیریٹو",
    "Jidoka": "جیدوکا",
    "Andon": "اینڈون",
    "FMEA": "ایف ایم ای اے",
    "CTQ": "سی ٹی کیو",
    "SOP": "ایس او پی",
    "SMT": "ایس ایم ٹی",
    "PCB": "پی سی بی",
    "MSA": "ایم ایس اے",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "اسٹیشن تین پر ایک ڈھیلا کنیکٹر. کسی نے نہیں دیکھا. وہ چار مزید اسٹیشنوں, فائنل ٹیسٹ اور "
    "پیکنگ سے گزر گیا. پھر ایک گاہک نے ڈبہ کھولا. جانی پہچانی بات ہے نا? اس سبق میں آپ Next "
    "Inspection سیکھیں گے. آپ دیکھیں گے کہ ہر عمل اگلے کو کیسے بچا سکتا ہے, اور نقص وہیں پکڑ "
    "سکتا ہے جہاں وہ شروع ہو. ہم سکیورٹی کیمرا لائن کی کوالٹی انجینئر انیتا کو دیکھیں گے, جو "
    "بالکل یہی کرتی ہیں."
)
OUTRO_SCRIPT = (
    "تو یاد رکھنے کی تین باتیں. نقص نہ بنائیں, آگے نہ دیں, اور قبول نہ کریں. اہم نکات سب سے "
    "پہلی ممکن جگہ پر چیک کریں, اور تیزی سے ردعمل دیں. اور اپنے کنٹرول اوپر کی طرف, روک تھام "
    "کی طرف لے جاتے رہیں. اس ہفتے کا کام یہ ہے. اپنی لائن پر ایک حوالگی چنیں, اور لکھیں کہ "
    "اگلے عمل کو اس سے کیا چاہیے. یہ سبق مکمل کرنے پر شاباش. آگے آپ One Point Lesson سیکھیں "
    "گے."
)

# One story thread: Anita's security-camera line. Assembly -> firmware -> test ->
# packing. Loose connectors and wrong labels were escaping downstream.
# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Next Inspection Is",
        "points": [("Each process protects the next one", "ہر عمل اگلے کو بچاتا ہے"),
                   ("Confirm critical points before hand-off", "کام آگے دینے سے پہلے"),
                   ("نقص نہ بنائیں", "نقص نہ بنائیں"),
                   ("Don't pass a defect", "نقص آگے نہ دیں"),
                   ("Don't accept a defect", "نقص قبول نہ کریں")],
        "example": "Anita's housing station now checks the connector lock first.",
        "example_cue": "انیتا کی لائن پر",
        "script": "بنیادی بات یہ ہے. Next Inspection کا مطلب ہے ہر عمل اگلے کو بچاتا ہے. کام آگے دینے سے "
                  "پہلے آپ اہم نکات کی تصدیق کرتے ہیں. اور وصول کرنے والا اسٹیشن خاموشی سے نقص قبول نہیں "
                  "کرتا. وہ اسے سیدھا واپس بھیجتا ہے. تین اصول سب کہہ دیتے ہیں. نقص نہ بنائیں. نقص آگے نہ "
                  "دیں. نقص قبول نہ کریں. انیتا کی لائن پر ہاؤسنگ اسٹیشن اب پہلے کنیکٹر لاک چیک کرتا ہے. تو "
                  "یہ اتنا اہم کیوں ہے?",
    },
    {
        "key": "p02", "num": 2, "title": "Why Catch It Early",
        "points": [("Defects cost more at every step", "نقص جتنا آگے جاتا ہے"),
                   ("Early detection = fast feedback", "جلدی پکڑنے سے فیڈ بیک بھی"),
                   ("More inspection ≠ quality", "زیادہ انسپیکشن کوالٹی نہیں بناتی")],
        "example": "Loose connector: seconds to fix at assembly → open, repair, retest after test → a return "
                   "at the customer.",
        "example_cue": "اسمبلی پر ڈھیلا کنیکٹر",
        "script": "نقص جتنا آگے جاتا ہے, ہر قدم پر اتنا مہنگا ہوتا ہے. اسمبلی پر ڈھیلا کنیکٹر ٹھیک کرنے میں "
                  "چند سیکنڈ لگتے ہیں. ٹیسٹ کے بعد آپ ہاؤسنگ کھولتے ہیں, مرمت کرتے ہیں اور دوبارہ ٹیسٹ کرتے "
                  "ہیں. گاہک کے پاس یہ واپسی ہے, اور آپ کے نام کو دھچکا. جلدی پکڑنے سے فیڈ بیک بھی جلدی "
                  "ملتا ہے. وجہ ابھی تازہ ہوتی ہے, اس لیے ڈھونڈنا آسان ہے. مگر ایک خبردار. زیادہ انسپیکشن "
                  "کوالٹی نہیں بناتی. تو چیک کہاں ہونے چاہئیں?",
    },
    {
        "key": "p03", "num": 3, "title": "Three Levels of Inspection",
        "points": [("Source: check the condition first", "سورس انسپیکشن اس حالت کو چیک کرتی ہے"),
                   ("Self: check your own output", "سیلف انسپیکشن کا مطلب ہے"),
                   ("Next process: check before accepting", "نیکسٹ پروسیس انسپیکشن کا مطلب ہے")],
        "example": "Anita's line: a sensor checks orientation, the assembler confirms the lock, the tester "
                   "confirms the model.",
        "example_cue": "انیتا کی لائن پر",
        "script": "تین درجے ہیں. سورس انسپیکشن اس حالت کو چیک کرتی ہے جو نقص پیدا کر سکتی ہے, اس کے ہونے سے "
                  "پہلے. سیلف انسپیکشن کا مطلب ہے آپ اپنا کام خود چیک کریں, وہیں جہاں آپ نے بنایا. نیکسٹ "
                  "پروسیس انسپیکشن کا مطلب ہے وصول کرنے والا اسٹیشن قبول کرنے سے پہلے چیک کرے. انیتا کی "
                  "لائن پر ایک سینسر رخ چیک کرتا ہے. اسمبلر لاک کی تصدیق کرتا ہے. اور ٹیسٹر ماڈل کی. کون سا "
                  "درجہ سب سے مضبوط ہے? جو سورس کے سب سے قریب ہو.",
    },
    {
        "key": "p04", "num": 4, "title": "The Next Process Is My Customer",
        "points": [("The next process is your customer", "اگلا عمل آپ کا گاہک ہے"),
                   ("Right product, quantity, quality, label, timing", "اسے صحیح پروڈکٹ"),
                   ("Never knowingly pass an abnormal unit", "جان بوجھ کر کبھی غیر معمولی یونٹ آگے نہ دیں"),
                   ("Raise it through Andon", "اس کے بجائے")],
        "example": "Anita's assemblers asked the firmware team: what do you need from us?",
        "example_cue": "انیتا کے اسمبلرز نے بس",
        "script": "ہر حوالگی کو ایک فروخت سمجھیں. اگلا عمل آپ کا گاہک ہے. اسے صحیح پروڈکٹ, صحیح مقدار اور "
                  "کوالٹی, اور صحیح لیبل اور وقت چاہیے. تو SOP پر چلیں, اور اپنے اہم نکات کی تصدیق کریں. "
                  "جان بوجھ کر کبھی غیر معمولی یونٹ آگے نہ دیں. اس کے بجائے Andon سے آواز اٹھائیں. انیتا کے "
                  "اسمبلرز نے بس فرم ویئر ٹیم سے پوچھا, آپ کو ہم سے کیا چاہیے? کیا آپ نے کبھی اپنے اگلے عمل "
                  "سے یہ سوال پوچھا ہے?",
    },
    {
        "key": "p05", "num": 5, "title": "Leaders Make It Real",
        "points": [("Leaders back anyone who stops for quality", "لیڈروں کو کوالٹی کے لیے رکنے والے"),
                   ("Respond quickly when called", "بلانے پر انہیں جلدی جواب"),
                   ("Record defects to learn, never to blame", "اور نقص سیکھنے کے لیے درج ہوں")],
        "example": "An operator stopped Anita's line for a cracked lens — her manager thanked her in front "
                   "of the team.",
        "example_cue": "جب ایک آپریٹر نے",
        "script": "Next Inspection کو کامیاب یا ناکام آپ کے لیڈر بناتے ہیں. اگر لوگوں پر مسئلے کے باوجود "
                  "چلتے رہنے کا دباؤ ہو, تو چیک صرف خانہ پُری بن جاتے ہیں. لیڈروں کو کوالٹی کے لیے رکنے "
                  "والے ہر شخص کا ساتھ دینا چاہیے. بلانے پر انہیں جلدی جواب دینا چاہیے. اور نقص سیکھنے کے "
                  "لیے درج ہوں, الزام کے لیے کبھی نہیں. جب ایک آپریٹر نے ٹوٹے لینز پر انیتا کی لائن روکی, "
                  "تو مینیجر نے ٹیم کے سامنے اس کا شکریہ ادا کیا. آپ کی لائن پر کیا ہوتا?",
    },
    {
        "key": "p06", "num": 6, "title": "Choosing What to Inspect",
        "points": [("Choose checks by risk", "تو خطرے کے حساب سے چنیں"),
                   ("Customer CTQ: function, safety, fit", "اس سے شروع کریں جو آپ کا گاہک"),
                   ("FMEA and repeat escapes", "پھر اپنا FMEA دیکھیں"),
                   ("Where can a wrong part or label slip in?", "پوچھیں کہ غلط پرزہ")],
        "example": "Anita chose four: connector lock, firmware version, housing seal and label.",
        "example_cue": "انیتا نے چار چنے",
        "script": "آپ ہر چیز کو ایک جیسی توجہ سے چیک نہیں کر سکتے. تو خطرے کے حساب سے چنیں. اس سے شروع کریں "
                  "جو آپ کا گاہک محسوس کرتا ہے, جیسے کام, حفاظت اور فٹ. یہ آپ کے CTQ نکات ہیں. پھر اپنا "
                  "FMEA دیکھیں, اور وہ نقص جو بار بار نکل جاتے ہیں. پوچھیں کہ غلط پرزہ, سیٹنگ یا لیبل کہاں "
                  "گھس سکتا ہے. انیتا نے چار چنے, کنیکٹر لاک, فرم ویئر ورژن, ہاؤسنگ سیل اور لیبل. زیادہ "
                  "خطرے پر نظری چیک کے بجائے روک تھام کو ترجیح دیں. تو اچھا گیٹ کیسے بنائیں?",
    },
    {
        "key": "p07", "num": 7, "title": "Designing an Inspection Gate",
        "points": [("Define good and bad, with samples", "پہلے طے کریں کہ اچھا"),
                   ("Choose the method", "پھر طریقہ چنیں"),
                   ("Set how often you check", "طے کریں کہ کتنی بار چیک کرنا ہے"),
                   ("Decide the reaction in advance", "اور نقص آنے سے پہلے ہی ردعمل")],
        "example": "Anita's seal gate: boundary samples on the bench and a red bin for rejects.",
        "example_cue": "انیتا کے سیل گیٹ",
        "script": "اچھا گیٹ تیز, واضح اور چھوڑنا مشکل ہوتا ہے. پہلے طے کریں کہ اچھا اور خراب کیسا دکھتا ہے, "
                  "جہاں ہو سکے بارڈر سیمپل کے ساتھ. پھر طریقہ چنیں, گیج, سینسر, اسکین یا نظری چیک. طے کریں "
                  "کہ کتنی بار چیک کرنا ہے. اور نقص آنے سے پہلے ہی ردعمل طے کر لیں. انیتا کے سیل گیٹ پر "
                  "بینچ پر سیمپل ہیں, اور ریجیکٹ کے لیے سرخ ڈبہ. تو جب گیٹ کچھ پکڑے تو کیا ہوتا ہے?",
    },
    {
        "key": "p08", "num": 8, "title": "The Reaction Plan",
        "points": [("Stop or signal with Andon", "رکیں یا Andon سے سگنل دیں"),
                   ("Identify defect, model, serial", "نقص, ماڈل اور سیریل کی پہچان"),
                   ("Contain back to the last good unit", "آخری درست یونٹ تک ہر یونٹ"),
                   ("Correct, verify, prevent", "عمل درست کریں")],
        "example": "Wrong firmware at test: every unit since the last good check was held.",
        "example_cue": "جب انیتا کے ٹیسٹر نے",
        "script": "آپ ردعمل دیتے ہیں, تیزی سے اور ترتیب سے. رکیں یا Andon سے سگنل دیں. نقص, ماڈل اور سیریل "
                  "کی پہچان کریں. آخری درست یونٹ تک ہر یونٹ کو روک لیں. عمل درست کریں, اور دوبارہ شروع کرنے "
                  "سے پہلے پہلے اچھے یونٹ کی تصدیق کریں. پھر اصل وجہ ڈھونڈیں, اور اس کی واپسی روکیں. جب "
                  "انیتا کے ٹیسٹر نے غلط فرم ویئر پکڑا, تو آخری اچھے چیک کے بعد کا ہر یونٹ روک لیا گیا. "
                  "مبہم پلان کا مطلب ہے دیر اور ملا جلا اسٹاک.",
    },
    {
        "key": "p09", "num": 9, "title": "Lean Tools That Help",
        "points": [("Poka Yoke stops the wrong part or step", "Poka Yoke غلط پرزے"),
                   ("Jidoka and Andon stop and call help", "Jidoka اور Andon"),
                   ("Standard work makes good and bad obvious", "اسٹینڈرڈ ورک اور بصری"),
                   ("FMEA defines risks, audits check controls", "آپ کا FMEA خطرے")],
        "example": "Anita swapped a visual label check for a scan match — now the wrong label can't print.",
        "example_cue": "انیتا نے نظری لیبل",
        "script": "Next Inspection دوسرے لین ٹولز کے ساتھ بہترین کام کرتا ہے. Poka Yoke غلط پرزے یا قدم کو "
                  "ہونے ہی نہیں دیتا. Jidoka اور Andon لائن روک کر مدد بلاتے ہیں. اسٹینڈرڈ ورک اور بصری "
                  "معیار اچھے اور خراب کو واضح کرتے ہیں. آپ کا FMEA خطرے طے کرتا ہے, اور آڈٹ دیکھتے ہیں کہ "
                  "کنٹرول واقعی استعمال ہوں. انیتا نے نظری لیبل چیک کی جگہ اسکین میچ لگایا. اب غلط لیبل "
                  "پرنٹ ہی نہیں ہو سکتا. یہ اور کہاں کام کر سکتا ہے?",
    },
    {
        "key": "p10", "num": 10, "title": "Electronics Examples",
        "points": [("SMT: optical inspection, verified feeders", "SMT پر"),
                   ("Assembly: barcode for the PCB, screw counter", "اسمبلی پر"),
                   ("Firmware: version interlock", "فرم ویئر پر"),
                   ("Packing: weight check and scans", "پیکنگ پر")],
        "example": "Each check sits right after the step it protects. Final inspection is the last safety "
                   "net.",
        "example_cue": "ہر چیک اس قدم کے فوراً بعد",
        "script": "آئیے لائن پر چلیں. SMT پر آٹومیٹک آپٹیکل انسپیکشن بورڈ چیک کرتی ہے, اور فیڈرز کی تصدیق "
                  "ہوتی ہے. اسمبلی پر بارکوڈ صحیح PCB کی تصدیق کرتا ہے, اور کاؤنٹر ہر پیچ کی. فرم ویئر پر "
                  "انٹرلاک ریلیز سے پہلے ورژن چیک کرتا ہے. پیکنگ پر وزن چیک اور اسکین غائب ایکسیسری پکڑتے "
                  "ہیں. پیٹرن دیکھیں. ہر چیک اس قدم کے فوراً بعد ہے جسے وہ بچاتا ہے. اور فائنل انسپیکشن? یہ "
                  "آپ کا آخری حفاظتی جال ہے, کوالٹی سسٹم نہیں.",
    },
    {
        "key": "p11", "num": 11, "title": "Quality at the Source",
        "points": [("Upstream builds to standard", "اوپر والا معیار کے مطابق بناتا ہے"),
                   ("Downstream accepts only good output", "نیچے والا صرف اچھا کام"),
                   ("Problems go back to the station that made them", "ہر مسئلہ سیدھا بنانے والے اسٹیشن"),
                   ("Beware the inspection trap", "انسپیکشن کے جال سے بچیں")],
        "example": "Anita's line once had an inspector after every station. She moved three into prevention "
                   "projects.",
        "example_cue": "انیتا کی لائن کبھی ایسے",
        "script": "Next Inspection سورس پر کوالٹی کو سہارا دیتا ہے. اوپر والا معیار کے مطابق بناتا ہے. نیچے "
                  "والا صرف اچھا کام قبول کرتا ہے. ہر مسئلہ سیدھا بنانے والے اسٹیشن کو واپس جاتا ہے, اور "
                  "وجہ ٹھیک ہوتی ہے. اب انسپیکشن کے جال سے بچیں. ہر اسٹیشن کے بعد انسپیکٹر لگانا بہت مہنگا "
                  "ہے, اور کمزور عمل چھپا دیتا ہے. انیتا کی لائن کبھی ایسے چلتی تھی. انہوں نے تین انسپیکٹرز "
                  "کو روک تھام کے پروجیکٹس میں لگا دیا. کیا آپ باقی چیکس پر بھروسہ کر سکتے ہیں?",
    },
    {
        "key": "p12", "num": 12, "title": "Can You Trust the Check?",
        "points": [("False accepts let defects escape", "غلط قبولیت"),
                   ("False rejects invite bypassing", "غلط رد"),
                   ("Clear definitions, photos, boundary samples", "تو نقص صاف بیان کریں"),
                   ("Train the checkers", "چیک کرنے والوں کو تربیت دیں"),
                   ("Calibrate gauges, run MSA", "گیج کیلیبریٹ کریں"),
                   ("Control lighting and viewing distance", "روشنی اور دیکھنے کا فاصلہ")],
        "example": "Anita's two inspectors disagreed on one seal in five. Better samples fixed it.",
        "example_cue": "انیتا کے دو انسپیکٹرز",
        "script": "چیک تبھی کام کا ہے جب آپ اس پر بھروسہ کر سکیں. غلط قبولیت نقص کو نکل جانے دیتی ہے. غلط "
                  "رد بے کار ری ورک بناتا ہے, اور لوگ چیک کو بائی پاس کرنے لگتے ہیں. تو نقص صاف بیان کریں, "
                  "تصویروں اور بارڈر سیمپلز کے ساتھ. چیک کرنے والوں کو تربیت دیں. گیج کیلیبریٹ کریں, اور "
                  "پیمائش کا مطالعہ کریں, جسے MSA کہتے ہیں. روشنی اور دیکھنے کا فاصلہ کنٹرول کریں. انیتا کے "
                  "دو انسپیکٹرز پانچ میں سے ایک سیل پر متفق نہ تھے. بہتر سیمپلز نے یہ ٹھیک کیا. تو کامیابی "
                  "کیسے ناپیں?",
    },
    {
        "key": "p13", "num": 13, "title": "KPIs for Next Inspection",
        "points": [("First pass yield up", "فرسٹ پاس ییلڈ بڑھنی چاہیے"),
                   ("Escape rate down", "ایسکیپ ریٹ گرنا چاہیے"),
                   ("Rework, repeat defects, response time", "ری ورک ریٹ اور بار بار کے نقص"),
                   ("False calls tracked", "اور غلط کالز ٹریک کریں")],
        "example": "Yield rising while inspection effort falls = you're winning.",
        "example_cue": "اگر ییلڈ بڑھے",
        "script": "نمبروں کا متوازن سیٹ ٹریک کریں. فرسٹ پاس ییلڈ بڑھنی چاہیے. ایسکیپ ریٹ گرنا چاہیے. یعنی "
                  "وہ نقص جو آگے جا کر ملے, حالانکہ پہلے پکڑے جانے تھے. ری ورک ریٹ اور بار بار کے نقص "
                  "دیکھیں. سگنل سے روک تک پکڑنے کے ردعمل کا وقت ناپیں. اور غلط کالز ٹریک کریں, تاکہ پتا ہو "
                  "کہ چیک قابل بھروسہ ہیں. اگر ییلڈ بڑھے اور انسپیکشن کی محنت گھٹے, تو آپ جیت رہے ہیں. "
                  "انیتا کے نتائج دیکھنے کو تیار ہیں?",
    },
    {
        "key": "p14", "num": 14, "title": "Case Study: Camera Line",
        "points": [("Hand-off checks at 4 risk points", "انہوں نے چار خطرے والے نکات پر"),
                   ("Reaction plan posted at each gate", "ہر گیٹ پر ردعمل کا پلان"),
                   ("Seal and label checks became interlocks", "سیل اور لیبل چیک انٹرلاک"),
                   ("Weekly escape review with the source", "اور ہر ہفتے")],
        "example": "After 8 weeks: escapes 18 → 3 a week, rework more than halved, first pass yield 98.5%.",
        "example_cue": "آٹھ ہفتوں بعد",
        "script": "انیتا نے یہ کیا. انہوں نے چار خطرے والے نکات پر حوالگی چیک لگائے. ہر گیٹ پر ردعمل کا "
                  "پلان لگایا گیا. سیل اور لیبل چیک انٹرلاک بن گئے. اور ہر ہفتے انہوں نے ہر ایسکیپ کو بنانے "
                  "والے اسٹیشن کے ساتھ دیکھا. آٹھ ہفتوں بعد ایسکیپ ہفتے میں اٹھارہ سے گھٹ کر تین رہ گئے. ری "
                  "ورک آدھے سے زیادہ کم ہوا. فرسٹ پاس ییلڈ ساڑھے اٹھانوے فیصد تک پہنچ گئی. آپ اسے کیسے نافذ "
                  "کریں گے?",
    },
    {
        "key": "p15", "num": 15, "title": "Roadmap & Daily Checklist",
        "points": [("Select by risk and Pareto, map the flow", "خطرے اور Pareto سے ایک پروڈکٹ چنیں"),
                   ("Design checks with reaction plans", "سورس, سیلف اور نیکسٹ پروسیس چیک"),
                   ("Pilot one line, compare before / after", "ایک لائن پر آزمائیں"),
                   ("Standardize SOP, FMEA, training", "پھر SOP")],
        "example": "Daily questions: Are the criteria visible? Can your operators explain the reaction plan?",
        "example_cue": "ہر روز سادہ سوال پوچھیں",
        "script": "اسے قدم بہ قدم نافذ کریں. خطرے اور Pareto سے ایک پروڈکٹ چنیں. فلو کا نقشہ بنائیں, اور "
                  "اہم نکات لکھیں. سورس, سیلف اور نیکسٹ پروسیس چیک ردعمل کے پلان کے ساتھ ڈیزائن کریں. ایک "
                  "لائن پر آزمائیں, اور پہلے اور بعد کا موازنہ کریں. پھر SOP, FMEA اور تربیت کو معیاری "
                  "بنائیں. ہر روز سادہ سوال پوچھیں. کیا معیار نظر آتے ہیں? کیا آپریٹر ردعمل کا پلان سمجھا "
                  "سکتے ہیں? ہر بار اگلے عمل کو بچائیں.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Don't make", "sub": "a defect", "icon": "wrench", "with": 2},
        {"label": "Don't pass", "sub": "a defect", "icon": "lock", "with": 3},
        {"label": "Don't accept", "sub": "a defect", "icon": "shield", "with": 4}]},
    "p02": {"type": "flow", "items": [
        {"label": "At assembly", "sub": "Seconds to fix", "icon": "wrench", "tone": "good", "with": "example"},
        {"label": "After test", "sub": "Open, repair, retest", "icon": "test", "with": "example"},
        {"label": "At the customer", "sub": "A return, and a hit to your name", "icon": "box", "tone": "bad", "with": "example"}]},
    "p03": {"type": "ladder", "top": "STRONGEST: CLOSEST TO THE SOURCE", "bottom": "LAST LINE OF DEFENSE", "items": [
        {"label": "Source", "icon": "sensor"}, {"label": "Self", "icon": "hand"},
        {"label": "Next process", "icon": "search"}]},
    "p04": {"type": "flow", "items": [
        {"label": "Your station", "sub": "Follow the SOP", "icon": "wrench", "with": 0},
        {"label": "Check the critical points", "sub": "Product, quantity, label, timing", "icon": "check", "with": 1},
        {"label": "Next process", "sub": "Your customer", "icon": "person", "tone": "good", "with": 2}]},
    "p05": {"type": "icons", "items": [
        {"label": "Back the stop", "icon": "shield"}, {"label": "Respond fast", "icon": "clock"},
        {"label": "Learn, never blame", "icon": "person", "tone": "good"}]},
    "p06": {"type": "icons", "items": [
        {"label": "Customer CTQ", "sub": "Function, safety, fit", "icon": "person", "with": 1},
        {"label": "FMEA + escapes", "sub": "What keeps getting out", "icon": "clipboard", "with": 2},
        {"label": "Slip-in points", "sub": "Wrong part, setting, label", "icon": "label", "with": 3}],
        "then": {"type": "icons", "with": "example", "items": [
            {"label": "Connector lock", "icon": "lock", "with": "example"},
            {"label": "Firmware version", "icon": "chip", "with": "example"},
            {"label": "Housing seal", "icon": "shield", "with": "example"},
            {"label": "Label", "icon": "label", "with": "example"}]}},
    "p07": {"type": "icons", "items": [
        {"label": "Good vs bad samples", "icon": "shape"}, {"label": "The method", "icon": "sensor"},
        {"label": "How often", "icon": "clock"}, {"label": "The reaction", "icon": "warning"}]},
    "p08": {"type": "flow", "items": [
        {"label": "Stop: Andon", "icon": "warning", "tone": "bad"},
        {"label": "Identify", "sub": "Defect, model, serial", "icon": "search"},
        {"label": "Contain", "sub": "Back to the last good unit", "icon": "lock"},
        {"label": "Correct, verify, prevent", "icon": "check", "tone": "good"}]},
    "p09": {"type": "icons", "items": [
        {"label": "Poka Yoke", "icon": "key"}, {"label": "Jidoka + Andon", "icon": "warning"},
        {"label": "Standard work", "icon": "clipboard"}, {"label": "FMEA + audits", "icon": "shield"}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Visual label check", "sub": "Easy to miss", "icon": "search"},
            {"label": "Scan match", "sub": "The wrong label can't print", "icon": "barcode"}]}},
    "p10": {"type": "flow", "items": [
        {"label": "SMT", "sub": "Optical inspection, verified feeders", "icon": "chip"},
        {"label": "Assembly", "sub": "PCB barcode, screw counter", "icon": "barcode"},
        {"label": "Firmware", "sub": "Version interlock", "icon": "lock"},
        {"label": "Packing", "sub": "Weight check and scans", "icon": "scale"}]},
    "p11": {"type": "flow", "items": [
        {"label": "Upstream builds to standard", "icon": "wrench", "with": 0},
        {"label": "Downstream accepts only good", "icon": "check", "with": 1},
        {"label": "Problems go back to the source", "icon": "sequence", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "An inspector after every station", "sub": "Costly; hides weak processes", "icon": "person"},
            {"label": "3 moved to prevention", "sub": "Quality at the source", "icon": "shield"}]}},
    "p12": {"type": "icons", "items": [
        {"label": "False accept", "icon": "cross", "tone": "bad"}, {"label": "False reject", "icon": "warning", "tone": "bad"},
        {"label": "Clear definitions", "icon": "clipboard"}, {"label": "Trained checkers", "icon": "person"},
        {"label": "Calibrate, MSA", "icon": "gear"}, {"label": "Lighting", "icon": "sensor"}],
        "then": {"type": "stat", "value": 5, "prefix": "1 / ", "icon": "search", "label": "seals the two inspectors disagreed on",
                 "unit": "Better boundary samples fixed it", "with": "example"}},
    "p13": {"type": "icons", "items": [
        {"label": "First pass yield", "sub": "Up", "icon": "chartUp", "tone": "good"},
        {"label": "Escape rate", "sub": "Down", "icon": "chartDown", "tone": "good"},
        {"label": "Rework, response time", "icon": "clock"},
        {"label": "False calls", "icon": "warning"}]},
    "p14": {"type": "flow", "items": [
        {"label": "Checks at 4 risk points", "icon": "search", "tone": "good"},
        {"label": "Reaction plan at each gate", "icon": "clipboard", "tone": "good"},
        {"label": "Seal + label interlocks", "icon": "lock", "tone": "good"},
        {"label": "Weekly escape review", "icon": "calendar", "tone": "good"}],
        "then": {"type": "compare", "before": {"label": "Before", "value": 18}, "after": {"label": "After 8 weeks", "value": 3},
                 "unit": "escapes a week", "note": "First pass yield 98.5%", "with": "example"}},
    "p15": {"type": "steps", "items": [
        {"label": "Select by risk", "with": 0}, {"label": "Map the flow", "with": 0},
        {"label": "Design checks", "with": 1}, {"label": "Pilot one line", "with": 2},
        {"label": "Standardize", "with": 3}, {"label": "Ask daily", "with": "example"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "A sensor stops the wrong connector orientation before the part is fitted. Which level of "
                    "inspection is this?",
        "options": ["Source inspection", "Self inspection", "Next-process inspection"],
        "correct": 0,
        "explanation": "It checks the condition that would create the defect, before it happens. That is source "
                       "inspection — the strongest level.",
        "q_script": "فوری سوال. ایک سینسر کنیکٹر کا غلط رخ پرزہ لگنے سے پہلے ہی روک دیتا ہے. یہ انسپیکشن کا "
                    "کون سا درجہ ہے? چند سیکنڈ سوچیں.",
        "a_script": "یہ سورس انسپیکشن ہے. یہ نقص ہونے سے پہلے حالت چیک کرتی ہے. یہی سب سے مضبوط درجہ ہے.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "Test keeps finding the same loose connector from assembly, so a manager adds an "
                    "inspector after assembly. What's the better move?",
        "options": ["Add a second inspector to be safe", "Keep the inspector and also fix the cause at assembly",
                    "Remove all checks to save cost", "Ask test to stop reporting it"],
        "correct": 1,
        "explanation": "An extra inspector can contain the risk for now, but a repeat defect means the process "
                       "must be fixed at the source — then the temporary check can be removed.",
        "q_script": "ایک اور, اور یہ ایک صورتحال ہے. ٹیسٹ بار بار اسمبلی سے وہی ڈھیلا کنیکٹر پکڑتا ہے. مینیجر "
                    "اسمبلی کے بعد انسپیکٹر لگا دیتا ہے. بہتر قدم کیا ہے? ذرا سوچیں.",
        "a_script": "ابھی چیک رکھیں, مگر اسمبلی پر وجہ ٹھیک کریں. بار بار کا نقص بتاتا ہے کہ عمل کو سورس پر "
                    "بہتر کرنا ہے. پھر اضافی چیک ہٹ سکتا ہے.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
