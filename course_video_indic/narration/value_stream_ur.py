"""value_stream in Urdu, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Urdu neural female voice (ur-PK-UzmaNeural).

  bash tools/build_hindi.sh value_stream_ur --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "vs_ur"
NAME = "value_stream_ur"
LANG = "ur"
VOICE = "ur-PK-UzmaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Urdu script for the voice. Longest first.
SPOKEN = {
    "Value Stream Mapping": "ویلیو اسٹریم میپنگ",
    "Why-Why": "وائی وائی",
    "Pareto": "پیریٹو",
    "Kanban": "کانبان",
    "Kaizen": "کائیزن",
    "Gemba": "گیمبا",
    "TAKT": "ٹیکٹ",
    "WIP": "ڈبلیو آئی پی",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "سیٹ ٹاپ باکس بنانے اور ٹیسٹ کرنے میں پندرہ منٹ لگتے ہیں. پھر بھی گاہک تک پہنچنے میں "
    "تقریباً چار دن لگتے ہیں. یہ سارا وقت کہاں جاتا ہے? اس سبق میں آپ Value Stream Mapping "
    "سیکھیں گے. آپ دیکھیں گے کہ مال اور معلومات کا اصل بہاؤ کیسے بنائیں. پھر آپ انتظار "
    "ڈھونڈیں گے, اور بہتر مستقبل کی حالت بنائیں گے. ہم امپروومنٹ انجینئر راہل کو دیکھیں گے, "
    "جو اپنے پلانٹ کی سیٹ ٹاپ باکس لائن کا نقشہ بناتے ہیں."
)
OUTRO_SCRIPT = (
    "تو تین باتیں یاد رکھیں. اصل بہاؤ میپ کریں, مال اور معلومات دونوں کا. آپ کا زیادہ تر لیڈ "
    "ٹائم کام میں نہیں, انتظار میں چھپا ہے. اور اسٹاک کم کرنے سے پہلے ایسی مستقبل کی حالت "
    "بنائیں جو آپ ثابت کر سکیں. اس ہفتے کا کام یہ ہے. ایک پروڈکٹ فیملی کو ڈسپیچ سے الٹا چلیں, "
    "اور راستے کا ہر ڈھیر گنیں. یہ سبق مکمل کرنے پر شاباش. اگلے سبق میں آپ Why-Why تجزیہ "
    "سیکھیں گے, اصل وجوہات ڈھونڈنے کے لیے."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What a VSM Shows",
        "points": [("One product family, order to delivery", "پورا سفر دکھاتا ہے"),
                   ("Material and the information driving it", "اس میں مال شامل ہے"),
                   ("Value-added work, waiting, inventory", "یہ ویلیو ایڈڈ کام"),
                   ("A shared picture of reality", "یہ حقیقت کی ایک مشترکہ تصویر")],
        "example": "Rahul follows a set-top box from incoming boards to dispatch — including planning "
                   "signals and warehouse release.",
        "example_cue": "راہل ایک سیٹ ٹاپ باکس",
        "script": "بنیادی بات یہ ہے. ویلیو اسٹریم میپ ایک پروڈکٹ فیملی کا پورا سفر دکھاتا ہے, گاہک کے آرڈر "
                  "سے ڈیلیوری تک. اس میں مال شامل ہے, اور وہ معلومات بھی جو اسے چلاتی ہیں. یہ ویلیو ایڈڈ "
                  "کام, انتظار, انوینٹری کے ڈھیر اور سست سگنل دکھاتا ہے. یہ حقیقت کی ایک مشترکہ تصویر ہے, "
                  "سجاوٹی فلو چارٹ نہیں. راہل ایک سیٹ ٹاپ باکس کو آنے والے بورڈز سے ڈسپیچ تک دیکھتے ہیں. وہ "
                  "پلاننگ سگنل اور گودام کی ریلیز بھی شامل کرتے ہیں, صرف لائن نہیں. تو آپ کے لیے ویلیو کیا "
                  "ہے?",
    },
    {
        "key": "p02", "num": 2, "title": "Value, Flow & Waste",
        "points": [("Value: what the customer would pay for", "ویلیو وہ ہے"),
                   ("Needed today, but no value", "کچھ کام ویلیو نہیں بڑھاتے"),
                   ("Pure waste: waiting, transport, rework", "پھر خالص ضیاع ہے")],
        "example": "Rahul's box: 15 minutes built and tested vs 2 days waiting for material release.",
        "example_cue": "راہل کا باکس",
        "script": "ویلیو وہ ہے جس کی قیمت آپ کا گاہک خوشی سے دے. یہ پروڈکٹ کی شکل, فٹ یا کام بدلتی ہے, پہلی "
                  "بار میں ٹھیک. کچھ کام ویلیو نہیں بڑھاتے مگر آج بھی ضروری ہیں, جیسے لازمی معائنہ. پھر "
                  "خالص ضیاع ہے, جیسے انتظار, نقل و حمل اور دوبارہ کام. راہل کا باکس بننے اور ٹیسٹ ہونے میں "
                  "پندرہ منٹ لیتا ہے. مال کی ریلیز کے انتظار میں دو دن گزارتا ہے. آپ پہلے کس سے نمٹیں گے? "
                  "اسمبلی کے سیکنڈ, یا انتظار کے دن?",
    },
    {
        "key": "p03", "num": 3, "title": "Product Families & Scope",
        "points": [("Don't map everything at once", "سب کچھ ایک ساتھ میپ نہ کریں"),
                   ("Family: same steps and equipment", "پروڈکٹ فیملی ایسی چیزوں"),
                   ("Products × processes grid", "ایک سادہ جدول بنائیں"),
                   ("Group products that share a route", "پھر ایک ہی راستے والی")],
        "example": "Phones and audio devices share packing but test very differently — so they get separate "
                   "maps.",
        "example_cue": "راہل نے دیکھا",
        "script": "سب کچھ ایک ساتھ میپ نہ کریں. پروڈکٹ فیملی ایسی چیزوں کا گروپ ہے جو زیادہ تر ایک جیسے "
                  "مراحل اور مشینوں سے گزرتی ہیں. غیر متعلق پروڈکٹس ملانے سے فرق چھپ جاتا ہے, اور اوسط جھوٹ "
                  "بولنے لگتے ہیں. ایک سادہ جدول بنائیں, ایک طرف پروڈکٹس اور اوپر پروسیس. پھر ایک ہی راستے "
                  "والی پروڈکٹس کو گروپ کریں. راہل نے دیکھا کہ فون اور آڈیو آلات کی پیکنگ ایک ہے, مگر ٹیسٹ "
                  "بہت الگ. تو ان کے نقشے الگ ہیں. آپ پہلے کون سی فیملی میپ کریں گے?",
    },
    {
        "key": "p04", "num": 4, "title": "Symbols & Conventions",
        "points": [("Factory icons: customer and supplier", "فیکٹری کے نشان"),
                   ("Process boxes + data boxes", "پروسیس باکس کام دکھاتے ہیں"),
                   ("Triangles: inventory waiting", "تکونیں"),
                   ("Material vs information arrows", "ٹھوس تیر")],
        "example": "Kaizen bursts mark ideas; a timeline splits processing from waiting. Always add a "
                   "legend.",
        "example_cue": "Kaizen برسٹ",
        "script": "ویلیو اسٹریم میپ ایک سادہ تصویری زبان استعمال کرتے ہیں. فیکٹری کے نشان گاہک اور سپلائر "
                  "دکھاتے ہیں. پروسیس باکس کام دکھاتے ہیں, نیچے ڈیٹا باکس میں سائیکل ٹائم, چینج اوور, اپ "
                  "ٹائم اور ییلڈ. تکونیں رکی ہوئی انوینٹری دکھاتی ہیں. ٹھوس تیر مال لے جاتے ہیں, اور پتلے "
                  "تیر معلومات. Kaizen برسٹ بہتری کے آئیڈیا دکھاتے ہیں. نیچے ٹائم لائن پروسیسنگ کو انتظار "
                  "سے الگ کرتی ہے. نشان ہر کمپنی میں الگ ہوتے ہیں, تو ہمیشہ لیجنڈ لگائیں. اصل ڈیٹا جمع کرنے "
                  "کو تیار?",
    },
    {
        "key": "p05", "num": 5, "title": "Gemba Walk & Data",
        "points": [("Start at the gemba", "میپنگ Gemba سے شروع ہوتی ہے"),
                   ("Walk from dispatch back to supplier", "ڈسپیچ سے سپلائر کی طرف"),
                   ("Time real cycles yourself", "اصل سائیکل خود"),
                   ("Count WIP at every buffer", "ہر بفر پر WIP گنیں")],
        "example": "Rahul's system showed one number for test WIP, his physical count another. He reconciled "
                   "them before any math.",
        "example_cue": "راہل کے سسٹم میں",
        "script": "میپنگ Gemba سے شروع ہوتی ہے, جہاں اصل کام ہوتا ہے. ڈسپیچ سے سپلائر کی طرف الٹا چلیں. آپ "
                  "اصل قطاریں دیکھیں گے, اور یہ کہ مال کھینچا جاتا ہے یا دھکیلا. معیاری وقت پر بھروسے کے "
                  "بجائے اصل سائیکل خود, کئی بار ناپیں. ہر بفر پر WIP گنیں. راہل کے سسٹم میں ٹیسٹ WIP کا "
                  "ایک نمبر تھا. ہاتھ کی گنتی میں دوسرا. حساب سے پہلے انہوں نے دونوں ملائے. اب, آپ کے گاہک "
                  "کو کتنی رفتار چاہیے?",
    },
    {
        "key": "p06", "num": 6, "title": "Customer Demand & TAKT",
        "points": [("TAKT: the pace your customer needs", "TAKT وہ رفتار طے کرتا ہے"),
                   ("Net time ÷ good units, same period", "اپنا خالص دستیاب وقت"),
                   ("Compare every station against it", "اب ہر اسٹیشن کا")],
        "example": "1,200 good boxes in one shift → TAKT 21 seconds, about 170 an hour. A 24-second station "
                   "can't keep up alone.",
        "example_cue": "راہل کی لائن",
        "script": "TAKT وہ رفتار طے کرتا ہے جو گاہک کو چاہیے. اپنا خالص دستیاب وقت, اُسی مدت میں مانگے گئے "
                  "اچھے یونٹس سے تقسیم کریں. خالص وقت میں طے شدہ وقفے اور رکاوٹیں شامل نہیں. راہل کی لائن "
                  "ایک شفٹ چلتی ہے, اور روزانہ بارہ سو اچھے باکس چاہئیں. اس سے TAKT اکیس سیکنڈ فی یونٹ بنتا "
                  "ہے, یعنی گھنٹے میں تقریباً ایک سو ستر. اب ہر اسٹیشن کا اس سے موازنہ کریں. ایک اسٹیشن "
                  "چوبیس سیکنڈ پر چلتا ہے. آپ کے لیے اس کا کیا مطلب ہے? وہ ساتھ نہیں چل سکتا, جب تک دوسرا "
                  "اسٹیشن متوازی نہ چلے.",
    },
    {
        "key": "p07", "num": 7, "title": "The Current-State Map",
        "points": [("Demand on the right, work upstream", "گاہک کی مانگ دائیں طرف"),
                   ("Data under each box", "ہر باکس کے نیچے ڈیٹا"),
                   ("Draw the information flow", "پھر معلومات کا بہاؤ بنائیں"),
                   ("Check it with your operators", "آخر میں, اپنے آپریٹرز سے پوچھیں")],
        "example": "Planning released weekly batches; test could only handle a daily rate — boxes piled up "
                   "in between.",
        "example_cue": "راہل کے نقشے نے",
        "script": "اب موجودہ حالت بنائیں. گاہک کی مانگ دائیں طرف رکھیں, پھر ہر پروسیس اور بفر سے ہوتے ہوئے "
                  "پیچھے کی طرف چلیں. ہر باکس کے نیچے ڈیٹا لکھیں. پھر معلومات کا بہاؤ بنائیں. پیشگوئیاں, "
                  "روزانہ شیڈول, ورک آرڈر اور Kanban سگنل. راہل کے نقشے نے ایک فرق پکڑا. پلاننگ اسمبلی کو "
                  "ہفتہ وار کھیپ دیتی تھی, مگر ٹیسٹ صرف روزانہ کی رفتار سنبھال سکتا تھا. تو بیچ میں ادھورے "
                  "باکس جمع ہو گئے. آخر میں, اپنے آپریٹرز سے پوچھیں. کیا تیر عام دن جیسے ہیں?",
    },
    {
        "key": "p08", "num": 8, "title": "Lead Time & Inventory",
        "points": [("Timeline: working vs waiting", "ٹائم لائن کام کے وقت"),
                   ("Waiting = buffer ÷ daily demand", "انتظار کا اندازہ لگانے"),
                   ("Value-added ratio: a signal, not proof", "یہ چھوٹا سا حصہ")],
        "example": "Three buffers at 1,200 a day = 3.5 days of waiting vs 15 minutes of processing.",
        "example_cue": "راہل کے تین بفر ہیں",
        "script": "ٹائم لائن کام کے وقت کو انتظار کے وقت سے الگ کرتی ہے. انتظار کا اندازہ لگانے کے لیے, ہر "
                  "بفر کی انوینٹری کو روزانہ کی مانگ سے تقسیم کریں. راہل کے تین بفر ہیں, اور مانگ روزانہ "
                  "بارہ سو. مل کر ان میں ساڑھے تین دن کا انتظار ہے. اصل پروسیسنگ کُل صرف پندرہ منٹ ہے. کیا "
                  "آپ کو فرق دکھتا ہے? یہ چھوٹا سا حصہ ویلیو ایڈڈ تناسب ہے. اسے ایک اشارہ سمجھیں, یہ ثبوت "
                  "نہیں کہ سارا انتظار ختم ہو سکتا ہے. تو یہ اسٹاک وہاں کیوں ہے?",
    },
    {
        "key": "p09", "num": 9, "title": "Constraints & Causes",
        "points": [("A map shows where, not why", "نقشہ بتاتا ہے"),
                   ("Long queues, expediting, rework loops", "لمبی قطاریں"),
                   ("Dig deeper: Pareto, five whys, fishbone", "گہرائی میں جائیں")],
        "example": "2,000 boxes waiting at test: too few testers, downtime, firmware or batch releases? "
                   "Check before buying.",
        "example_cue": "راہل کو ٹیسٹ پر دو ہزار",
        "script": "نقشہ بتاتا ہے کہاں دیکھنا ہے, یہ نہیں کہ کیوں ہوتا ہے. لمبی قطاریں, بار بار کی جلدی, اور "
                  "دوبارہ کام کے چکر ڈھونڈیں. پھر Pareto چارٹ, پانچ کیوں, یا فش بون سے گہرائی میں جائیں. "
                  "راہل کو ٹیسٹ پر دو ہزار باکس انتظار میں ملے. کیا ٹیسٹر کم تھے? ڈاؤن ٹائم? غیر مستحکم فرم "
                  "ویئر? یا بڑی کھیپ کی ریلیز? ہر ایک کا علاج الگ ہے. تو کسی کے نیا ٹیسٹر خریدنے سے پہلے "
                  "انہوں نے ڈیٹا چیک کیا. آپ پہلے کیا چیک کریں گے?",
    },
    {
        "key": "p10", "num": 10, "title": "Future State: Flow & Pull",
        "points": [("Continuous flow at or below TAKT", "مسلسل بہاؤ رکھیں"),
                   ("Capped first-in, first-out lanes", "پکی حد والی فرسٹ اِن فرسٹ آؤٹ لین"),
                   ("Supermarket with pull signals", "پُل سگنل والی سپرمارکیٹ"),
                   ("One pacemaker process", "پھر ایک پیس میکر چنیں")],
        "example": "Rahul's design: assembly and packing share a capped lane; boards are pulled from a "
                   "supermarket.",
        "example_cue": "راہل کے ڈیزائن میں",
        "script": "اب مستقبل کی حالت بنائیں. یہ بہتر بھی ہو, اور حقیقت پسند بھی. جہاں مراحل TAKT پر یا اس "
                  "سے کم پر چل سکیں, وہاں مسلسل بہاؤ رکھیں. جہاں نہ چل سکیں, وہاں پکی حد والی فرسٹ اِن فرسٹ "
                  "آؤٹ لین رکھیں. جہاں بہاؤ بالکل نہ جڑ سکے, وہاں پُل سگنل والی سپرمارکیٹ رکھیں. پھر ایک "
                  "پیس میکر چنیں, وہ واحد پروسیس جس کا آپ شیڈول بناتے ہیں. راہل کے ڈیزائن میں اسمبلی اور "
                  "پیکنگ ایک حد والی لین بانٹتے ہیں. بورڈ سپرمارکیٹ سے کھینچے جاتے ہیں. آپ کی لائن کہاں بہہ "
                  "سکتی ہے?",
    },
    {
        "key": "p11", "num": 11, "title": "Pitch, Kanban & Refill",
        "points": [("Pitch = TAKT × pack quantity", "پِچ ایک معیاری پیک"),
                   ("Kanban size: lead time and demand", "Kanban کا سائز"),
                   ("Prove replenishment before cutting stock", "ثابت کریں کہ دوبارہ بھرائی چلتی ہے")],
        "example": "Packs of 20 → a 7-minute pitch. A kit lasts 6 minutes but a refill takes 12: more kits, "
                   "or a faster refill.",
        "example_cue": "راہل کے پیک میں",
        "script": "لیولنگ پُل سگنلز کو قابلِ پیشگوئی بناتی ہے. پِچ ایک معیاری پیک منتقل کرنے کی تال ہے. یہ "
                  "TAKT ضرب پیک کی تعداد ہے. راہل کے پیک میں بیس باکس ہیں, تو ان کی پِچ سات منٹ ہے. Kanban "
                  "کا سائز دوبارہ بھرائی کے لیڈ ٹائم اور مانگ پر منحصر ہے. ایک کِٹ چھ منٹ چلتی ہے, مگر "
                  "بھرنے میں بارہ لگتے ہیں. تو انہیں زیادہ کِٹس چاہئیں, یا تیز بھرائی. آپ کے لیے اصول یہ "
                  "ہے. اسٹاک کم کرنے سے پہلے ثابت کریں کہ دوبارہ بھرائی چلتی ہے. پورے کیس کے لیے تیار?",
    },
    {
        "key": "p12", "num": 12, "title": "Worked Case Study",
        "points": [("1,200 boxes a day; 4,200 waiting", "مانگ روزانہ بارہ سو"),
                   ("3.5 days of queue time", "یعنی ساڑھے تین دن"),
                   ("Future state: buffers halved", "ان کی مستقبل کی حالت"),
                   ("Validate capacity, material, quality first", "کیا ٹیسٹ کی گنجائش")],
        "example": "Queue time falls to under two days — a 50% cut. But he doesn't flip the switch yet.",
        "example_cue": "قطار کا وقت دو دن",
        "script": "یہ راہل کا کیس ہے, تربیتی نمبروں کے ساتھ. مانگ روزانہ بارہ سو باکس ہے. آج تین بفرز میں "
                  "بیالیس سو یونٹ انتظار میں ہیں. یعنی ساڑھے تین دن کی قطار. ان کی مستقبل کی حالت ہر بفر "
                  "آدھا کرتی ہے, اکیس سو یونٹ تک. قطار کا وقت دو دن سے کم ہو جاتا ہے. یعنی پچاس فیصد کمی. "
                  "مگر وہ ابھی سوئچ نہیں دباتے. کیا ٹیسٹ کی گنجائش, مال کی ترسیل اور کوالٹی کنٹرول کم بفر "
                  "سنبھال سکتے ہیں? آپ کیسے چیک کریں گے?",
    },
    {
        "key": "p13", "num": 13, "title": "KPIs & Real Benefits",
        "points": [("Measure the whole flow", "پورا بہاؤ ناپیں"),
                   ("Lead time, WIP, delivery, FPY", "لیڈ ٹائم, WIP"),
                   ("Baseline, then verify for weeks", "ابتدائی سطح طے کریں"),
                   ("Watch for stock that just moved", "اس اسٹاک پر نظر رکھیں")],
        "example": "Lower WIP frees about ₹31 lakh of inventory — cash released once, not profit every year.",
        "example_cue": "راہل کا کم WIP",
        "script": "صرف اسٹیشن کی رفتار نہیں, پورا بہاؤ ناپیں. لیڈ ٹائم, WIP, وقت پر ڈیلیوری اور پہلی بار کی "
                  "ییلڈ ٹریک کریں. ابتدائی سطح طے کریں, پھر کئی نمائندہ ہفتوں تک تصدیق کریں. اس اسٹاک پر "
                  "نظر رکھیں جو بس کہیں اور چلا گیا. یہ رہا پیسے کا جال. راہل کا کم WIP تقریباً اکتیس لاکھ "
                  "روپے کی انوینٹری آزاد کرتا ہے. یہ ایک بار ملنے والی نقدی ہے. یہ ہر سال اکتیس لاکھ کا "
                  "منافع نہیں. کیا آپ کی فنانس ٹیم فرق پکڑے گی? اسے ایمانداری سے رپورٹ کریں.",
    },
    {
        "key": "p14", "num": 14, "title": "Governance & 90 Days",
        "points": [("Every function has a role", "ویلیو اسٹریم کی بہتری"),
                   ("Days 1–30: pick family, map current", "پہلے تیس دن میں"),
                   ("Days 31–60: design future, pilot pull", "اگلے تیس میں"),
                   ("Days 61–90: stabilize, audit, scale", "آخری تیس میں")],
        "example": "Rahul fixed the test bottleneck before cutting its buffer — otherwise the line starves.",
        "example_cue": "راہل نے بفر کم کرنے",
        "script": "ویلیو اسٹریم کی بہتری کو ہر شعبہ چاہیے. پلاننگ شیڈول کی منطق سنبھالتی ہے. پروڈکشن بہاؤ "
                  "سنبھالتی ہے, کوالٹی کنٹرول, اور میٹیریلز دوبارہ بھرائی. مینجمنٹ رکاوٹیں ہٹاتی ہے. پہلے "
                  "تیس دن میں فیملی چنیں اور موجودہ حالت میپ کریں. اگلے تیس میں مستقبل کی حالت بنائیں اور "
                  "پُل کی تبدیلیاں آزمائیں. آخری تیس میں مستحکم کریں, آڈٹ کریں اور پھیلائیں. راہل نے بفر کم "
                  "کرنے سے پہلے ٹیسٹ کی رکاوٹ ٹھیک کی. ورنہ لائن بھوکی رہ جاتی ہے. آپ کا پہلا پائلٹ کیا "
                  "ہوگا?",
    },
    {
        "key": "p15", "num": 15, "title": "Do's, Don'ts & Template",
        "points": [("Update when demand or routing changes", "جب مانگ, روٹنگ"),
                   ("Map real flow, involve operators", "تو اصل بہاؤ میپ کریں"),
                   ("Cycle time ≠ lead time", "سائیکل ٹائم کو لیڈ ٹائم نہ سمجھیں"),
                   ("Check capacity before removing buffers", "چیک کیے بغیر بفر نہ ہٹائیں")],
        "example": "A map with only process boxes isn't a value stream map. It's just a flowchart.",
        "example_cue": "صرف پروسیس باکس والا نقشہ",
        "script": "اچھا نقشہ ایک زندہ فیصلہ ساز اوزار ہے. جب مانگ, روٹنگ یا بڑی رکاوٹیں بدلیں, اسے اپڈیٹ "
                  "کریں. تو اصل بہاؤ میپ کریں, یکساں یونٹس کے ساتھ, اور آپریٹرز کو شامل کریں. دوبارہ کام کے "
                  "راستے اور پلاننگ سگنل ضرور دکھائیں. مگر سائیکل ٹائم کو لیڈ ٹائم نہ سمجھیں. ایک بار کی "
                  "نقدی کو سالانہ بچت نہ کہیں. اور گنجائش اور دوبارہ بھرائی چیک کیے بغیر بفر نہ ہٹائیں. صرف "
                  "پروسیس باکس والا نقشہ ویلیو اسٹریم میپ نہیں. وہ بس ایک فلو چارٹ ہے.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "One product family", "icon": "box"}, {"label": "Material + information", "icon": "sequence"},
        {"label": "Work vs waiting", "icon": "clock"}, {"label": "A shared picture", "icon": "person"}]},
    "p02": {"type": "versus", "items": [
        {"label": "2 days waiting", "sub": "for material release", "icon": "clock", "with": "example"},
        {"label": "15 minutes of real work", "sub": "built and tested", "icon": "wrench", "with": "example"}]},
    "p03": {"type": "matrix", "prefix": "check", "cols": ["Assembly", "Phone test", "Audio test", "Packing"],
            "note": "Same packing, different test: separate maps", "items": [
        {"label": "Phones", "cells": [3, 3, None, 3], "with": 2},
        {"label": "Audio", "cells": [3, None, 3, 3], "with": 3}]},
    "p04": {"type": "icons", "items": [
        {"label": "Customer, supplier", "icon": "box"}, {"label": "Process + data boxes", "icon": "clipboard"},
        {"label": "Triangles: inventory", "icon": "stack"}, {"label": "Material vs information", "icon": "sequence"}]},
    "p05": {"type": "flow", "items": [
        {"label": "Go to the gemba", "icon": "walk"},
        {"label": "Walk back from dispatch", "icon": "sequence"},
        {"label": "Time real cycles", "icon": "clock"},
        {"label": "Count every buffer", "sub": "Reconcile with the system", "icon": "count", "tone": "good"}]},
    "p06": {"type": "icons", "items": [
        {"label": "TAKT", "sub": "The customer's pace", "icon": "clock", "with": 0},
        {"label": "Net time ÷ good units", "icon": "count", "with": 1},
        {"label": "Compare every station", "icon": "scale", "with": 2}],
        "then": {"type": "bars", "label": "TAKT", "value": 21, "suffix": " s", "note": "can't keep up alone",
                 "unit": "1,200 good boxes a shift ≈ 170 an hour", "with": "example", "items": [
            {"label": "One station", "value": 24, "tone": "bad", "with": "example"}]}},
    "p07": {"type": "flow", "items": [
        {"label": "Planning: weekly batches", "icon": "calendar", "with": "example"},
        {"label": "Boxes pile up", "sub": "Semi-finished, waiting", "icon": "stack", "tone": "bad", "with": "example"},
        {"label": "Test: a daily rate", "icon": "test", "with": "example"}]},
    "p08": {"type": "icons", "items": [
        {"label": "Working vs waiting", "icon": "clock", "with": 0},
        {"label": "Buffer ÷ daily demand", "icon": "count", "with": 1},
        {"label": "Value-added ratio", "sub": "A signal, not proof", "icon": "search", "with": 2}],
        "then": {"type": "stat", "value": 3.5, "decimals": 1, "suffix": " days", "icon": "clock", "label": "of waiting",
                 "unit": "vs just 15 minutes of processing", "with": "example"}},
    "p09": {"type": "flow", "items": [
        {"label": "A map shows where, not why", "icon": "search", "with": 0},
        {"label": "Queues, expediting, rework", "icon": "stack", "with": 1},
        {"label": "Pareto, five whys, fishbone", "icon": "gear", "with": 2}],
        "then": {"type": "icons", "with": "example", "items": [
            {"label": "Too few testers?", "icon": "test", "with": "example"},
            {"label": "Downtime?", "icon": "clock", "with": "example"},
            {"label": "Firmware?", "icon": "chip", "with": "example"},
            {"label": "Batch releases?", "icon": "stack", "with": "example"}]}},
    "p10": {"type": "flow", "items": [
        {"label": "Boards pulled from a supermarket", "icon": "tray"},
        {"label": "Assembly", "icon": "wrench"},
        {"label": "A capped FIFO lane", "icon": "sequence"},
        {"label": "Packing: the pacemaker", "icon": "box", "tone": "good"}]},
    "p11": {"type": "icons", "items": [
        {"label": "Pitch = TAKT × pack", "icon": "count", "with": 0},
        {"label": "Kanban size", "icon": "label", "with": 1},
        {"label": "Prove the refill", "icon": "check", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Packs of 20: a 7-minute pitch", "icon": "box", "with": "example"},
            {"label": "A kit lasts 6 min; a refill takes 12", "icon": "clock", "tone": "bad", "with": "example"},
            {"label": "More kits, or a faster refill", "icon": "check", "tone": "good", "with": "example"}]}},
    "p12": {"type": "stat", "value": 3.5, "decimals": 1, "suffix": " days", "icon": "clock", "label": "of queue time today",
            "unit": "4,200 units waiting ÷ 1,200 a day", "with": 1,
            "then": {"type": "compare", "before": {"label": "Today", "value": 4200}, "after": {"label": "Future state", "value": 2100},
                     "unit": "units waiting across three buffers", "note": "Queue time cut by half (planned)", "with": 2}},
    "p13": {"type": "icons", "items": [
        {"label": "The whole flow", "icon": "sequence"}, {"label": "Lead time, WIP, delivery, FPY", "icon": "chartUp"},
        {"label": "Baseline, then weeks", "icon": "calendar"}, {"label": "Stock that just moved", "icon": "stack", "tone": "bad"}],
        "then": {"type": "stat", "value": 31, "prefix": "₹", "suffix": " lakh", "icon": "box", "label": "of inventory freed",
                 "unit": "Cash released once: not profit every year", "with": "example"}},
    "p14": {"type": "timeline", "items": [
        {"label": "Pick the family, map current", "sub": "Days 1–30", "icon": "search", "with": 1},
        {"label": "Design future, pilot pull", "sub": "31–60", "icon": "sequence", "with": 2},
        {"label": "Stabilize, audit, scale", "sub": "61–90", "icon": "chartUp", "with": 3}]},
    "p15": {"type": "icons", "items": [
        {"label": "Update when things change", "icon": "sequence", "tone": "good"},
        {"label": "Real flow, with operators", "icon": "person", "tone": "good"},
        {"label": "Cycle ≠ lead time", "icon": "cross", "tone": "bad"},
        {"label": "Capacity before cutting buffers", "icon": "warning", "tone": "bad"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "A buffer holds 2,400 units and demand is 1,200 a day. How many days of inventory is "
                    "that?",
        "options": ["Half a day", "2 days", "1,200 days"],
        "correct": 1,
        "explanation": "Inventory days = units waiting ÷ daily demand = 2,400 ÷ 1,200 = 2 days.",
        "q_script": "فوری جانچ. ایک بفر میں چوبیس سو یونٹ ہیں, اور مانگ روزانہ بارہ سو ہے. یہ کتنے دن کی "
                    "انوینٹری ہے? چند سیکنڈ سوچیں.",
        "a_script": "دو دن. انتظار والے یونٹس کو روزانہ کی مانگ سے تقسیم کریں. بفر میں ٹھیک دو دن کی پیداوار "
                    "ہے.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "Rahul finds 2,000 boxes waiting at test. What should the team do FIRST?",
        "options": ["Buy another tester right away", "Confirm the cause: capacity, downtime, firmware or batch release",
                    "Cut the buffer in half to force flow"],
        "correct": 1,
        "explanation": "A map shows where to look, not why. Confirm the mechanism first; buying a tester or "
                       "cutting the buffer blindly may fix nothing, or starve the line.",
        "q_script": "ایک اور, اور یہ ایک صورتحال ہے. راہل کو ٹیسٹ پر دو ہزار باکس انتظار میں ملتے ہیں. ٹیم کو "
                    "پہلے کیا کرنا چاہیے? ذرا سوچیں.",
        "a_script": "پہلے وجہ کی تصدیق کریں. یہ گنجائش, ڈاؤن ٹائم, فرم ویئر یا بڑی کھیپ کی ریلیز ہو سکتی ہے. "
                    "بلا سوچے ٹیسٹر خریدنا یا بفر کم کرنا شاید کچھ ٹھیک نہ کرے, یا لائن کو بھوکا رکھے.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
