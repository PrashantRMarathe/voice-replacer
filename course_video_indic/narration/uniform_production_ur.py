"""uniform_production in Urdu, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Urdu neural female voice (ur-PK-UzmaNeural).

  bash tools/build_hindi.sh uniform_production_ur --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "up_ur"
NAME = "uniform_production_ur"
LANG = "ur"
VOICE = "ur-PK-UzmaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Urdu script for the voice. Longest first.
SPOKEN = {
    "Heijunka": "ہیجونکا",
    "Kanban": "کانبان",
    "Mura": "مُورا",
    "Muri": "مُوری",
    "Muda": "مُودا",
    "TAKT": "ٹیکٹ",
    "EPEI": "ای پی ای آئی",
    "SMED": "ایس میڈ",
    "WIP": "ڈبلیو آئی پی",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "پیر کو تین ہزار فون. منگل کو تقریباً کچھ نہیں. بدھ تک ٹیسٹ بینچ کام میں ڈوب جاتا ہے اور "
    "اوور ٹائم کا بل بڑھ رہا ہے. جانی پہچانی بات ہے نا? اس سبق میں آپ یونیفارم پروڈکشن سیکھیں "
    "گے. آپ دیکھیں گے کہ مقدار اور مکس کو کیسے ہموار کریں, تاکہ آپ کی لائن ایسی مستقل رفتار "
    "سے چلے جو وہ برقرار رکھ سکے. ہم الیکٹرانکس پلانٹ کی پروڈکشن پلانر کاویہ کو دیکھیں گے, جو "
    "بہت اونچا نیچا شیڈول قابو میں لاتی ہیں."
)
OUTRO_SCRIPT = (
    "تو, تین باتیں یاد رکھیں. مقدار اور مکس دونوں کو ہموار کریں, اصل مانگ کے مطابق. کسی پیٹرن "
    "پر بھروسہ کرنے سے پہلے رکاوٹیں اور چینج اوور چیک کریں. اور پلان کو نظر آنے والا بنائیں, "
    "تبدیلی کے واضح اصولوں کے ساتھ. اس ہفتے کا کام یہ ہے. کوئی ایک پروڈکٹ چنیں جو آپ بڑی کھیپ "
    "میں بناتے ہیں, اور ایک چھوٹا, دہرایا جانے والا پیٹرن بنائیں. یہ سبق مکمل کرنے پر شاباش. "
    "آگے آپ اپنی پوری ویلیو اسٹریم میپ کریں گے."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "یونیفارم پروڈکشن کا مطلب",
        "points": [("Leveling — Heijunka", "یونیفارم پروڈکشن کا مطلب ہے ہموار کرنا"),
                   ("Smooth volume and mix", "مقدار اور مکس دونوں"),
                   ("A steady release pattern", "بے ترتیب آرڈر"),
                   ("Match real demand, not equal amounts", "لیکن ہموار کرنے کا مطلب")],
        "example": "Kavya's plant builds phones, boxes and audio devices — in small, repeating sequences, "
                   "not all phones first.",
        "example_cue": "کاویہ کا پلانٹ",
        "script": "بنیادی بات یہ ہے. یونیفارم پروڈکشن کا مطلب ہے ہموار کرنا. لین اسے Heijunka کہتا ہے. آپ "
                  "مقررہ مدت میں, جو بناتے ہیں اس کی مقدار اور مکس دونوں کو ہموار کرتے ہیں. بے ترتیب آرڈر "
                  "ایک مستقل ریلیز پیٹرن بن جاتے ہیں جسے آپ کی لائن واقعی پورا کر سکے. لیکن ہموار کرنے کا "
                  "مطلب ہر چیز برابر بنانا نہیں. اس کا مطلب ہے مکس اور رفتار کو اصل مانگ سے ملانا. کاویہ کا "
                  "پلانٹ فون, سیٹ ٹاپ باکس اور آڈیو ڈیوائس بناتا ہے. پہلے سارے فون بنانے کے بجائے, وہ "
                  "چھوٹے, دہرائے جانے والے سلسلے پلان کرتی ہیں. یہ کیوں اہم ہے?",
    },
    {
        "key": "p02", "num": 2, "title": "Why Leveling Matters",
        "points": [("Demand never arrives evenly", "مانگ تقریباً کبھی برابر نہیں آتی"),
                   ("Chasing spikes: overtime, stock, shaky quality", "اگر آپ ہر اچانک اضافے کے پیچھے بھاگیں"),
                   ("Leveling smooths within a planning window", "ہموار کرنا آپ کی ریلیز"),
                   ("You still need some buffer", "کچھ بفر پھر بھی چاہیے")],
        "example": "A big phone order landed on Monday. Kavya spread it across the week, as the delivery "
                   "date allowed.",
        "example_cue": "پچھلے ہفتے فون کا ایک بڑا آرڈر",
        "script": "مانگ تقریباً کبھی برابر نہیں آتی. اگر آپ ہر اچانک اضافے کے پیچھے بھاگیں تو اوور ٹائم, "
                  "تیار مال کے ڈھیر, جلدی میں سپلائرز اور کمزور کوالٹی ملتی ہے. ہموار کرنا آپ کی ریلیز کو "
                  "طے شدہ پلاننگ مدت میں برابر کرتا ہے. یہ مانگ کے اتار چڑھاؤ ختم نہیں کرتا, اور کچھ بفر "
                  "پھر بھی چاہیے ہوگا. پچھلے ہفتے فون کا ایک بڑا آرڈر پیر کو ملا. کاویہ نے سب اُسی دن نہیں "
                  "بنایا. انہوں نے اسے ہفتے بھر میں بانٹا, کیونکہ ڈیلیوری کی تاریخ اجازت دیتی تھی. تو بے "
                  "ترتیب کام سے اصل میں کیا بگڑتا ہے?",
    },
    {
        "key": "p03", "num": 3, "title": "Mura, Muri & Muda",
        "points": [("Mura: unevenness", "Mura یعنی ناہمواری"),
                   ("Muri: overburden", "Muri یعنی حد سے زیادہ بوجھ"),
                   ("Muda: waste", "Muda یعنی ضیاع")],
        "example": "Tester handles ~2,000 units a day; assembly released over 3,000 for test in one day — a "
                   "queue piled up.",
        "example_cue": "کاویہ کا فنکشنل ٹیسٹر",
        "script": "لین تین جڑے مسائل بتاتا ہے. Mura یعنی ناہمواری. Muri یعنی حد سے زیادہ بوجھ. Muda یعنی "
                  "ضیاع. یہ ایسے جڑتے ہیں. بے ترتیب ریلیز سے چوٹیاں بنتی ہیں. چوٹیاں لوگوں اور مشینوں پر "
                  "بوجھ بڑھاتی ہیں. اور زیادہ بوجھ سے نقائص, انتظار اور اضافی انوینٹری بنتی ہے. کاویہ کا "
                  "فنکشنل ٹیسٹر روزانہ تقریباً دو ہزار یونٹ سنبھالتا ہے. پچھلے مہینے اسمبلی نے ایک دن میں "
                  "تین ہزار سے زیادہ یونٹ ٹیسٹ کو بھیجے. اسمبلی کا پلان پورا ہوا مگر ٹیسٹ پر قطار لگ گئی. "
                  "کیا آپ اپنی لائن پر یہ سلسلہ دیکھ سکتے ہیں?",
    },
    {
        "key": "p04", "num": 4, "title": "Volume Leveling",
        "points": [("Spread output across a horizon", "مقدار کو ہموار کرنا"),
                   ("Net demand = demand + end stock − stock", "پہلے, نیٹ مانگ نکالیں"),
                   ("Divide by production days", "پھر اسے دستیاب پروڈکشن دنوں"),
                   ("Check materials, yield, uptime, staff", "پہلے میٹیریل")],
        "example": "30,000 units of net need over 5 days = a steady 6,000 good units a day.",
        "example_cue": "کاویہ کی نیٹ ضرورت",
        "script": "مقدار سے شروع کریں. مقدار کو ہموار کرنا آپ کی پلان شدہ پیداوار کو ایک مناسب مدت پر "
                  "پھیلاتا ہے. پہلے, نیٹ مانگ نکالیں. یعنی کسٹمر کی مانگ, جمع وہ اسٹاک جو آپ آخر میں رکھنا "
                  "چاہتے ہیں, منفی ہاتھ میں موجود قابلِ استعمال اسٹاک. پھر اسے دستیاب پروڈکشن دنوں سے تقسیم "
                  "کریں. اس ہفتے کاویہ کی نیٹ ضرورت پانچ دنوں میں تیس ہزار یونٹ ہے. یعنی روزانہ مستقل چھ "
                  "ہزار اچھے یونٹ. لیکن کیا آپ کی لائن واقعی یہ سنبھال سکتی ہے? پہلے میٹیریل, ییلڈ, اپ ٹائم "
                  "اور عملہ چیک کریں.",
    },
    {
        "key": "p05", "num": 5, "title": "Mix Leveling",
        "points": [("Small repeating patterns that follow demand", "مکس کو ہموار کرنا"),
                   ("Ratio from demand", "تین, دو, ایک کا تناسب"),
                   ("Check changeovers, fixtures, parts", "پہلے آپ کو چینج اوور")],
        "example": "3,000 phones, 2,000 boxes, 1,000 audio → 3 : 2 : 1 → Phone–Box–Phone–Audio–Box–Phone.",
        "example_cue": "کاویہ کو تین ہزار فون",
        "script": "اب مکس. مکس کو ہموار کرنا آپ کی پروڈکٹس کو, ہر ایک کی ایک بڑی کھیپ کے بجائے, مانگ کے "
                  "مطابق چھوٹے پیٹرن میں دہراتا ہے. کاویہ کو تین ہزار فون, دو ہزار باکس اور ایک ہزار آڈیو "
                  "ڈیوائس چاہئیں. یعنی تین, دو, ایک کا تناسب. تو چھ یونٹ کا پیٹرن یوں ہو سکتا ہے, فون, "
                  "باکس, فون, آڈیو, باکس, فون. لیکن ایک مسئلہ ہے. کاغذ پر صاف پیٹرن خود بخود بنانے کے قابل "
                  "نہیں ہوتا. پہلے آپ کو چینج اوور, فکسچر اور پارٹس چیک کرنے ہوں گے. تو پیٹرن کتنی تیزی سے "
                  "چلے?",
    },
    {
        "key": "p06", "num": 6, "title": "TAKT Time & Pitch",
        "points": [("TAKT: the pace the customer demands", "TAKT وہ رفتار ہے"),
                   ("Net time ÷ good units required", "اپنے نیٹ دستیاب وقت"),
                   ("Pitch: time to release one batch", "پچ ایک کھیپ"),
                   ("Average TAKT ≠ every model keeps up", "اوسط TAKT")],
        "example": "A unit every 4.2 seconds → a 100-unit pitch of 7 minutes.",
        "example_cue": "کاویہ کی شفٹ",
        "script": "یہیں TAKT آتا ہے. TAKT وہ رفتار ہے جو آپ کا کسٹمر مانگتا ہے. اپنے نیٹ دستیاب وقت کو "
                  "مطلوبہ اچھے یونٹس سے تقسیم کریں. پھر ہموار کرنا اُسی رفتار پر ریلیز کی عملی ترتیب طے "
                  "کرتا ہے. پچ ایک کھیپ ریلیز کرنے کا وقت ہے, اکثر سو یونٹ. کاویہ کی شفٹ کو ہر چار اعشاریہ "
                  "دو سیکنڈ میں ایک یونٹ چاہیے. تو سو یونٹ کی پچ سات منٹ کی ہے. مگر احتیاط. اوسط TAKT یہ "
                  "ثابت نہیں کرتا کہ ہر ماڈل ساتھ چل سکے گا. آپ فلور کو پلان کیسے دکھائیں گے?",
    },
    {
        "key": "p07", "num": 7, "title": "The Leveling Box",
        "points": [("A visual schedule", "یہ ایک بصری شیڈول ہے"),
                   ("Time slots across, products down", "کالموں میں وقت کے خانے"),
                   ("Cards: what to release, how many", "ہر خانے کے کارڈ"),
                   ("Misses and shortages visible", "چھوٹے ہوئے خانے")],
        "example": "Every 30 minutes Kavya's board releases the next lot; kits are prepared in that order.",
        "example_cue": "ہر تیس منٹ بعد",
        "script": "لیولنگ باکس سے. یہ ایک بصری شیڈول ہے. کالموں میں وقت کے خانے ہوتے ہیں, اور قطاروں میں "
                  "پروڈکٹس. ہر خانے کے کارڈ بتاتے ہیں کہ کیا ریلیز کرنا ہے, اور کتنا. ہر تیس منٹ بعد کاویہ "
                  "کا بورڈ اگلا لاٹ ریلیز کرتا ہے. کِٹس اُسی ترتیب سے تیار ہوتی ہیں, سہولت کے حساب سے نہیں. "
                  "چھوٹے ہوئے خانے اور کمی ایک نظر میں دکھ جاتی ہے. اپنی لائن کے لیے ایک فوری ٹیسٹ. کیا "
                  "آپریٹر کسی سے پوچھے بغیر اگلی ریلیز, اور کسے بلانا ہے, دیکھ سکتا ہے?",
    },
    {
        "key": "p08", "num": 8, "title": "EPEI & Changeover",
        "points": [("Small patterns = more changeovers", "چھوٹے پیٹرن کا مطلب"),
                   ("EPEI: every part every interval", "EPEI ناپتا ہے"),
                   ("SMED: setup outside stopped time", "اِسی لیے SMED اہم ہے")],
        "example": "6 daily changeovers: 20 → 8 minutes = 72 minutes back every day.",
        "example_cue": "کاویہ کے روزانہ چھ چینج اوور",
        "script": "چھوٹے پیٹرن کا مطلب ہے زیادہ چینج اوور. EPEI ناپتا ہے کہ آپ ہر پارٹ کتنی بار بناتے ہیں. "
                  "اس کا مطلب ہے ہر پارٹ ہر وقفے میں. کاویہ ہر فیملی دن میں ایک بار بناتی ہیں, تو ان کا "
                  "EPEI ایک دن ہے. ہر ایک کو شفٹ میں دو بار بنانا تیز ردعمل دیتا ہے, مگر چینج اوور دگنے کر "
                  "دیتا ہے. اِسی لیے SMED اہم ہے. آپ سیٹ اپ کا کام رکے ہوئے وقت سے باہر لے جاتے ہیں. کاویہ "
                  "کے روزانہ چھ چینج اوور بیس منٹ سے آٹھ منٹ پر آ گئے. یعنی ہر روز بہتّر منٹ واپس. آپ کی "
                  "لائن کہاں وقت کھوتی ہے?",
    },
    {
        "key": "p09", "num": 9, "title": "Bottlenecks & Mixed Models",
        "points": [("Leveling can't beat a capacity limit", "ہموار کرنا اصل گنجائش"),
                   ("Load stations from the actual mix", "آپ کو ہر اسٹیشن کا لوڈ"),
                   ("Don't block the slowest model", "اور اگر وہ سب سے سست ماڈل")],
        "example": "40% of units need a 12-second test = about 340 tests/hour vs one tester's ~300. Add a "
                   "second tester.",
        "example_cue": "چالیس فیصد یونٹس",
        "script": "ایک سخت حقیقت سنیں. ہموار کرنا اصل گنجائش کی حد کو پار نہیں کر سکتا. آپ کو ہر اسٹیشن کا "
                  "لوڈ اصل مکس سے نکالنا ہے, اوسط سے نہیں. کاویہ نے اپنا ٹیسٹ ایریا چیک کیا. چالیس فیصد "
                  "یونٹس کو بارہ سیکنڈ کا ٹیسٹ چاہیے. یعنی تقریباً تین سو چالیس ٹیسٹ فی گھنٹہ. ایک ٹیسٹر "
                  "نقصانات سے پہلے ہی تقریباً تین سو دیتا ہے. تو ترتیب جو بھی ہو, انہیں دوسرا ٹیسٹر چاہیے. "
                  "اور اگر وہ سب سے سست ماڈل ایک لمبے بلاک میں رکھیں, تو ٹیسٹر ڈوب جاتا ہے. کیا آپ اپنا سب "
                  "سے سست ماڈل جانتے ہیں?",
    },
    {
        "key": "p10", "num": 10, "title": "Kanban & WIP Control",
        "points": [("Kanban: what to replenish, when", "Kanban سگنل"),
                   ("Standard containers, first-in, first-out lanes", "معیاری کنٹینر"),
                   ("WIP limits stop overproduction", "WIP کی حدیں"),
                   ("Kitting matched to pitch and mix", "اپنی کِٹنگ")],
        "example": "A set-top box kit was short — the team logged it and followed the approved reschedule "
                   "rule.",
        "example_cue": "پچھلے منگل",
        "script": "ہموار شیڈول کو مستقل میٹیریل چاہیے. Kanban سگنل اسٹور کو بتاتے ہیں کہ کیا اور کب بھرنا "
                  "ہے. معیاری کنٹینر اور پہلے آؤ, پہلے جاؤ والی لینیں لائن کو خالی ہونے سے بچاتی ہیں. WIP "
                  "کی حدیں پچھلے مرحلے کو زیادہ پیداوار سے روکتی ہیں. اپنی کِٹنگ کی رفتار کو پچ اور مکس سے "
                  "ملائیں. پچھلے منگل, سیٹ ٹاپ باکس کی ایک کِٹ میں کمی تھی. کاویہ کی ٹیم نے چپکے سے کوئی "
                  "دوسرا پارٹ نہیں لگایا. انہوں نے اسے درج کیا, اور منظور شدہ ری شیڈول اصول پر عمل کیا. آپ "
                  "کی ٹیم کیا کرتی?",
    },
    {
        "key": "p11", "num": 11, "title": "Handling Demand Changes",
        "points": [("A frozen near-term window", "اس لیے آپ کو ایک پلاننگ مدت"),
                   ("Floor rescheduling causes chaos", "فلور پر بار بار شیڈول بدلنے"),
                   ("Decide who approves changes", "طے کریں کہ ترتیب")],
        "example": "500 audio devices wanted early: Kavya checked due dates, stock, parts and test capacity "
                   "first.",
        "example_cue": "ایک صبح, ایک کسٹمر",
        "script": "مانگ پھر بھی بدلے گی. اس لیے آپ کو ایک پلاننگ مدت چاہیے, اور قریبی وقت کی ایک کھڑکی جو "
                  "منجمد ہو یا سختی سے کنٹرول ہو. فلور پر بار بار شیڈول بدلنے سے افراتفری ہوتی ہے. طے کریں "
                  "کہ ترتیب کی تبدیلی کون منظور کر سکتا ہے, اور کیوں. ایک صبح, ایک کسٹمر نے پانچ سو آڈیو "
                  "ڈیوائس جلدی مانگیں. کاویہ نے بس قطار نہیں توڑی. انہوں نے پہلے ڈیلیوری کی تاریخیں, تیار "
                  "اسٹاک, پرزے اور ٹیسٹ کی گنجائش چیک کی. پھر انہوں نے اگلے ریلیز خانے بدلے. آپ کی لائن پر "
                  "تبدیلی کون منظور کرتا ہے?",
    },
    {
        "key": "p12", "num": 12, "title": "Leveling KPIs",
        "points": [("Track output and stability together", "پیداوار اور استحکام"),
                   ("شیڈول کی پابندی", "شیڈول کی پابندی بتاتی ہے"),
                   ("WIP days", "WIP کے دن"),
                   ("Plus FPY, downtime, overtime", "ساتھ میں فرسٹ پاس ییلڈ")],
        "example": "95% of scheduled units done. 12,000 units of WIP = 2 days of output.",
        "example_cue": "کاویہ کی لائن نے",
        "script": "آپ کیسے جانیں کہ ہموار کرنا کام کر رہا ہے? پیداوار اور استحکام ساتھ ٹریک کریں. شیڈول کی "
                  "پابندی بتاتی ہے کہ آپ نے پلان کے مقابلے میں کتنا مکمل کیا. کاویہ کی لائن نے شیڈول شدہ "
                  "یونٹس کا پچانوے فیصد مکمل کیا. WIP کے دن بتاتے ہیں کہ کام کتنی دیر انتظار کرتا ہے. ان کے "
                  "بارہ ہزار یونٹ کا WIP دو دن کی پیداوار ہے. ساتھ میں فرسٹ پاس ییلڈ, ڈاؤن ٹائم اور اوور "
                  "ٹائم بھی جوڑیں. ورنہ آپ پابندی بہتر کر کے چپکے سے کوالٹی خراب کر سکتے ہیں. آپ کی ٹیم روز "
                  "کون سے نمبر دیکھتی ہے?",
    },
    {
        "key": "p13", "num": 13, "title": "Case Study: Shared Line",
        "points": [("Mix 3 : 2 : 1, TAKT 4.2 s", "مکس تین"),
                   ("60-unit pattern: 30 · 20 · 10", "وہ ساٹھ یونٹ کا پیٹرن"),
                   ("Check routing, tooling, test limits", "مگر پہلے وہ"),
                   ("Faster changeovers, no shortcuts", "انہوں نے غیر محفوظ شارٹ کٹ")],
        "example": "One pattern about every four minutes in theory — but her setups were too slow for that "
                   "pace.",
        "example_cue": "نظریاتی طور پر",
        "script": "آئیے کاویہ کی مشترکہ لائن پر سب جوڑیں. مکس تین, دو, ایک ہے. اوسط TAKT چار اعشاریہ دو "
                  "سیکنڈ ہے. وہ ساٹھ یونٹ کا پیٹرن آزماتی ہیں. تیس فون, بیس باکس اور دس آڈیو ڈیوائس. "
                  "نظریاتی طور پر, یہ تقریباً ہر چار منٹ میں ایک پیٹرن ہے. مگر پہلے وہ روٹنگ, مشترکہ ٹولنگ "
                  "اور ہر پروڈکٹ کی ٹیسٹ حدیں چیک کرتی ہیں. پتا چلا کہ ان کے سیٹ اپ اس رفتار کے لیے بہت سست "
                  "تھے. تو انہوں نے کیا کیا? انہوں نے غیر محفوظ شارٹ کٹ کے بجائے چینج اوور تیز کیے. کیا آپ "
                  "بھی ایسا کرتے?",
    },
    {
        "key": "p14", "num": 14, "title": "Common Mistakes",
        "points": [("کُل وقت پر ہموار کرنا", "کُل وقت پر ہموار کرنا"),
                   ("Equal quantities for an unequal mix", "برابر مقداریں"),
                   ("More output than the line can make", "لائن کی اصل صلاحیت سے زیادہ"),
                   ("Skipping first-off checks to catch up", "پہلے پیس کی جانچ کبھی نہ چھوڑیں")],
        "example": "Firmware testers down while the board called for boxes: more WIP only moves the "
                   "bottleneck. Escalate.",
        "example_cue": "ایک دن کاویہ کے بورڈ",
        "script": "پلان کاغذ پر ہموار لگ سکتا ہے جبکہ فلور پر افراتفری رہے. ان غلطیوں پر نظر رکھیں. کُل وقت "
                  "پر ہموار کرنا, اور وقفوں اور نقصانات کو نظرانداز کرنا. برابر مقداریں زبردستی بنانا جب آپ "
                  "کے کسٹمر کا مکس برابر نہ ہو. لائن کی اصل صلاحیت سے زیادہ اچھی پیداوار شیڈول کرنا. ایک دن "
                  "کاویہ کے بورڈ پر سیٹ ٹاپ باکس تھے, مگر فرم ویئر ٹیسٹر بند تھے. مزید کام ریلیز کرنا بس "
                  "رکاوٹ کو کھسکاتا. تو انہوں نے معاملہ اوپر پہنچایا اور پلان اپڈیٹ کیا. اور پیچھے رہ جانے "
                  "پر بھی پہلے پیس کی جانچ کبھی نہ چھوڑیں.",
    },
    {
        "key": "p15", "num": 15, "title": "90-Day Roadmap",
        "points": [("One family, one horizon", "چھوٹے سے شروع کریں"),
                   ("Days 1–30: demand, mix, TAKT, setups", "پہلے تیس دنوں میں"),
                   ("Days 31–60: pilot board, kitting, changeovers", "اگلے تیس میں"),
                   ("Days 61–90: verify, standardize, expand", "آخری تیس میں")],
        "example": "Planning sets releases, Production builds, Engineering checks capacity, Quality protects "
                   "controls, Materials keeps kits ready.",
        "example_cue": "پلاننگ ریلیز طے کرتی ہے",
        "script": "چھوٹے سے شروع کریں, ایک پروڈکٹ فیملی اور ایک پلاننگ مدت کے ساتھ. پہلے تیس دنوں میں مانگ, "
                  "مکس, TAKT, رکاوٹیں اور سیٹ اپ میپ کریں. اگلے تیس میں اپنا لیولنگ بورڈ, کِٹنگ کی رفتار "
                  "اور تیز چینج اوور آزمائیں. آخری تیس میں ییلڈ, پابندی اور ڈیلیوری کی تصدیق کریں. پھر "
                  "معیار بنائیں اور پھیلائیں. ہر ایک کو واضح کردار دیں. پلاننگ ریلیز طے کرتی ہے, پروڈکشن "
                  "بناتی ہے, اور انجینئرنگ گنجائش چیک کرتی ہے. کوالٹی کنٹرولز کی حفاظت کرتی ہے, اور "
                  "میٹیریلز کِٹس تیار رکھتا ہے. آپ کا پائلٹ کون سنبھالے گا?",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "versus", "items": [
        {"label": "All phones first", "sub": "Then boxes, then audio", "icon": "stack", "with": 1},
        {"label": "Small repeating sequences", "sub": "Matched to real demand", "icon": "sequence", "with": "example"}]},
    "p02": {"type": "icons", "items": [
        {"label": "Demand is uneven", "icon": "wave"}, {"label": "Chasing spikes", "sub": "Overtime, stock", "icon": "clock", "tone": "bad"},
        {"label": "Level the releases", "icon": "sequence"}, {"label": "Some buffer", "icon": "box"}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Build it all Monday", "sub": "Overtime, rushed test", "icon": "stack"},
            {"label": "Spread across the week", "sub": "Due date allowed it", "icon": "calendar"}]}},
    "p03": {"type": "flow", "items": [
        {"label": "Mura", "sub": "Uneven releases make peaks", "icon": "wave", "tone": "bad", "with": 0},
        {"label": "Muri", "sub": "Peaks overload people, machines", "icon": "weight", "tone": "bad", "with": 1},
        {"label": "Muda", "sub": "Defects, waiting, inventory", "icon": "trash", "tone": "bad", "with": 2}],
        "then": {"type": "bars", "label": "", "note": "A queue piles up at test", "unit": "units in one day", "with": "example", "items": [
            {"label": "Tester can do", "value": 2000, "tone": "good", "with": "example"},
            {"label": "Released", "value": 3200, "tone": "bad", "with": "example"}]}},
    "p04": {"type": "icons", "items": [
        {"label": "A sensible horizon", "icon": "calendar"}, {"label": "Net demand", "icon": "count"},
        {"label": "÷ production days", "icon": "sequence"}, {"label": "Check it can hold", "icon": "search"}],
        "then": {"type": "stat", "value": 6000, "icon": "chartUp", "label": "good units a day, every day",
                 "unit": "30,000 units of net need ÷ 5 days", "with": "example"}},
    "p05": {"type": "steps", "items": [
        {"label": "Phone", "sub": "P", "with": "example"}, {"label": "Box", "sub": "B", "with": "example"},
        {"label": "Phone", "sub": "P", "with": "example"}, {"label": "Audio", "sub": "A", "with": "example"},
        {"label": "Box", "sub": "B", "with": "example"}, {"label": "Phone", "sub": "P", "with": "example"}]},
    "p06": {"type": "icons", "items": [
        {"label": "TAKT", "sub": "The customer's pace", "icon": "clock", "with": 0},
        {"label": "Net time ÷ good units", "icon": "count", "with": 1},
        {"label": "Pitch", "sub": "Time to release one batch", "icon": "box", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "One unit every 4.2 s", "icon": "clock", "with": "example"},
            {"label": "× a 100-unit batch", "icon": "box", "with": "example"},
            {"label": "= a 7-minute pitch", "icon": "check", "tone": "good", "with": "example"}]}},
    "p07": {"type": "doc", "items": [
        {"label": "Leveling box · shared line", "icon": "calendar", "with": 0},
        {"label": "08:00  Phone · Box · Phone", "icon": "sequence", "with": 1},
        {"label": "08:30  Audio · Box · Phone", "icon": "sequence", "with": 1},
        {"label": "09:00  Next lot: kits ready", "icon": "box", "with": 2},
        {"label": "Missed slot? Visible at once", "icon": "warning", "with": 3}]},
    "p08": {"type": "icons", "items": [
        {"label": "More changeovers", "icon": "sequence", "with": 0},
        {"label": "EPEI", "sub": "Every part every interval", "icon": "calendar", "with": 1},
        {"label": "SMED", "sub": "Setup outside stopped time", "icon": "wrench", "with": 2}],
        "then": {"type": "compare", "before": {"label": "Before", "value": 20}, "after": {"label": "After SMED", "value": 8},
                 "suffix": " min", "unit": "per changeover, six a day", "note": "72 minutes back every day", "with": "example"}},
    "p09": {"type": "bars", "label": "One tester", "value": 300, "note": "short even before losses: add a second tester", "unit": "tests an hour (40% of units need a 12 s test)", "items": [
        {"label": "Tests needed", "value": 343, "tone": "bad", "with": "example"}]},
    "p10": {"type": "icons", "items": [
        {"label": "Kanban signals", "icon": "label"}, {"label": "FIFO lanes", "icon": "sequence"},
        {"label": "WIP limits", "icon": "stack"}, {"label": "Kitting to the pitch", "icon": "tray"}]},
    "p11": {"type": "icons", "items": [
        {"label": "A frozen window", "icon": "lock", "with": 0},
        {"label": "Floor rescheduling", "sub": "Causes chaos", "icon": "warning", "tone": "bad", "with": 1},
        {"label": "Who approves", "icon": "person", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "500 audio wanted early", "icon": "box", "with": "example"},
            {"label": "Check dates, stock, parts, test", "icon": "search", "with": "example"},
            {"label": "Then change the next slots", "icon": "sequence", "tone": "good", "with": "example"}]}},
    "p12": {"type": "icons", "items": [
        {"label": "Output + stability", "icon": "chartUp"}, {"label": "Schedule adherence", "icon": "check"},
        {"label": "WIP days", "icon": "clock"}, {"label": "FPY, downtime, overtime", "icon": "shield"}],
        "then": {"type": "stat", "value": 95, "suffix": "%", "icon": "check", "label": "of scheduled units completed",
                 "unit": "12,000 units of WIP = 2 days of output", "with": "example"}},
    "p13": {"type": "stat", "value": 4.2, "decimals": 1, "suffix": " s", "icon": "clock", "label": "average TAKT, mix 3 : 2 : 1",
            "unit": "phones : set-top boxes : audio", "with": 0,
            "then": {"type": "bars", "label": "", "note": "One pattern about every 4 minutes", "unit": "units in a 60-unit pattern", "with": 1, "items": [
                {"label": "Phones", "value": 30, "with": 1}, {"label": "Boxes", "value": 20, "with": 1},
                {"label": "Audio", "value": 10, "with": 1}]}},
    "p14": {"type": "icons", "items": [
        {"label": "Gross time", "icon": "clock", "tone": "bad"}, {"label": "Equal quantities", "icon": "scale", "tone": "bad"},
        {"label": "Over-planning", "icon": "stack", "tone": "bad"}, {"label": "Skipping first-off", "icon": "warning", "tone": "bad"}]},
    "p15": {"type": "timeline", "items": [
        {"label": "Demand, mix, TAKT, setups", "sub": "Days 1–30", "icon": "clipboard", "with": 1},
        {"label": "Pilot board, kitting, changeovers", "sub": "31–60", "icon": "calendar", "with": 2},
        {"label": "Verify, standardize, expand", "sub": "61–90", "icon": "chartUp", "with": 3}],
        "then": {"type": "icons", "with": "example", "items": [
            {"label": "Planning", "icon": "calendar", "with": "example"}, {"label": "Production", "icon": "wrench", "with": "example"},
            {"label": "Engineering", "icon": "gear", "with": "example"}, {"label": "Quality", "icon": "shield", "with": "example"},
            {"label": "Materials", "icon": "box", "with": "example"}]}},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p06",
        "question": "Kavya needs 3,000 phones, 2,000 boxes and 1,000 audio devices. Which sequence is "
                    "mix-leveled?",
        "options": ["All phones, then all boxes, then all audio", "Phone–Box–Phone–Audio–Box–Phone, repeated",
                    "One of each product, in turn"],
        "correct": 1,
        "explanation": "The repeating pattern follows the 3 : 2 : 1 demand ratio. Big batches create peaks; "
                       "equal quantities ignore the real mix.",
        "q_script": "فوری جانچ. کاویہ کو تین ہزار فون, دو ہزار باکس اور ایک ہزار آڈیو ڈیوائس چاہئیں. کون سی "
                    "ترتیب مکس کے لحاظ سے ہموار ہے? چند سیکنڈ لیں.",
        "a_script": "دہرایا جانے والا پیٹرن. فون, باکس, فون, آڈیو, باکس, فون. یہ مانگ کے تناسب پر چلتا ہے. "
                    "برابر مقداریں اصل مکس کو نظرانداز کر دیتیں.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "A customer suddenly wants 500 audio devices early. What should Kavya do FIRST?",
        "options": ["Insert them in the very next slot", "Check due dates, stock, parts and test capacity, then change the slots",
                    "Refuse — the schedule is frozen", "Add overtime and build them all today"],
        "correct": 1,
        "explanation": "Check the impact first, then change the next release slots using the agreed rules. "
                       "Jumping the queue blindly, or refusing outright, both cause trouble.",
        "q_script": "ایک اور, اور یہ ایک صورتحال ہے. ایک کسٹمر اچانک پانچ سو آڈیو ڈیوائس جلدی چاہتا ہے. کاویہ "
                    "کو پہلے کیا کرنا چاہیے? ذرا سوچیں.",
        "a_script": "پہلے اثر چیک کریں. ڈیلیوری کی تاریخیں, تیار اسٹاک, پرزے اور ٹیسٹ کی گنجائش. پھر طے شدہ "
                    "اصولوں کے مطابق اگلے ریلیز خانے بدلیں. آنکھیں بند کر کے قطار توڑنا, یا صاف انکار کرنا, "
                    "دونوں سے مسئلہ ہوتا ہے.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
