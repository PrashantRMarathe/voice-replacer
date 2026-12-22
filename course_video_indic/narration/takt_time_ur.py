"""takt_time in Urdu, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Urdu neural female voice (ur-PK-UzmaNeural).

  bash tools/build_hindi.sh takt_time_ur --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "tt_ur"
NAME = "takt_time_ur"
LANG = "ur"
VOICE = "ur-PK-UzmaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Urdu script for the voice. Longest first.
SPOKEN = {
    "Uniform Production": "یونیفارم پروڈکشن",
    "Yamazumi": "یامازومی",
    "Heijunka": "ہیجونکا",
    "Kanban": "کانبان",
    "SMED": "ایس میڈ",
    "TAKT": "ٹیکٹ",
    "UPPH": "یو پی پی ایچ",
    "UPH": "یو پی ایچ",
    "WIP": "ڈبلیو آئی پی",
    "SOP": "ایس او پی",
    "A": "اے",
    "B": "بی",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "روہن کی کیمرہ لائن پر ہر مشین مصروف لگتی تھی. پچھلے اسٹیشن تیزی سے چل رہے تھے. پھر بھی "
    "ڈسپیچ بار بار ٹرک چھوڑ دیتا تھا. مصروف لائن پھر بھی لیٹ کیسے ہو سکتی ہے? اس سبق میں آپ "
    "TAKT ٹائم سیکھیں گے, وہ رفتار جو گاہک طے کرتا ہے. آپ دیکھیں گے کہ اسے درست کیسے نکالیں, "
    "اور اس سے لائن کو بیلنس کریں, عملہ لگائیں اور چلائیں. ہم کیمرہ پلانٹ کے پلاننگ انجینئر "
    "روہن کو دیکھیں گے."
)
OUTRO_SCRIPT = (
    "تو, تین باتیں یاد رکھیں. TAKT نیٹ دستیاب وقت تقسیم گاہک کی مانگ ہے. یہ وہ رفتار ہے جو آپ "
    "کو چاہیے, وہ وقت نہیں جو اسٹیشن واقعی لیتا ہے. اور اصل نقصانات, جیسے ڈاؤن ٹائم اور ییلڈ, "
    "کا پلان کریں, نظریاتی رفتار کا نہیں. اس ہفتے کا کام یہ ہے. اپنی ایک لائن کا TAKT نکالیں, "
    "اور اسے اپنے سب سے سست اسٹیشن سے ملائیں. یہ سبق مکمل کرنے پر شاباش. اگلے سبق میں آپ "
    "Uniform Production سیکھیں گے."
)

# One story thread: Rohan's network-camera plant. 7,200 good cameras/day, 1,200 net
# minutes/day over three shifts -> TAKT 10 s; final test 18 s per unit is the constraint.
# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What TAKT Time Is",
        "points": [("Takt: German for beat, or rhythm", "TAKT جرمن لفظ سے"),
                   ("The pace that meets customer demand", "یہ وہ رفتار ہے"),
                   ("TAKT = net available time ÷ demand", "اپنا نیٹ دستیاب وقت")],
        "example": "420 net minutes ÷ 840 cameras = one camera every 30 seconds.",
        "example_cue": "مان لیں ایک شفٹ",
        "script": "بنیادی بات یہ ہے. TAKT جرمن لفظ سے آیا ہے, جس کا مطلب ہے تال یا ردھم. یہ وہ رفتار ہے جس "
                  "پر گاہک کی مانگ پوری کرنے کو یونٹ مکمل کرنے ہیں. فارمولا سادہ ہے. اپنا نیٹ دستیاب وقت "
                  "مانگ سے تقسیم کریں. مان لیں ایک شفٹ چار سو بیس منٹ کی ہے. گاہک کو آٹھ سو چالیس کیمرے "
                  "چاہئیں. یعنی ہر تیس سیکنڈ میں ایک کیمرہ. کیا آپریٹر واقعی اتنا ہی وقت لیتا ہے? نہیں.",
    },
    {
        "key": "p02", "num": 2, "title": "Why TAKT Matters",
        "points": [("Links your customer to the shop floor", "TAKT آپ کے گاہک کو"),
                   ("No shared pace → overproduction, WIP", "مشترکہ رفتار کے بغیر"),
                   ("Plan staffing, balance work, pace materials", "TAKT سے آپ عملہ")],
        "example": "Rohan's assembly built 1,000 cameras ahead of test. Utilization looked great; the trucks "
                   "still left late.",
        "example_cue": "ان کی اسمبلی نے",
        "script": "TAKT آپ کے گاہک کو شاپ فلور سے جوڑتا ہے. مشترکہ رفتار کے بغیر شروع کے اسٹیشن زیادہ بناتے "
                  "ہیں, اور WIP جمع ہو جاتا ہے. کمی چھپ جاتی ہے, اور ڈسپیچ میں افراتفری مچتی ہے. روہن کے "
                  "ساتھ بالکل یہی ہوا. ان کی اسمبلی نے ٹیسٹ سے آگے ایک ہزار کیمرے بنا ڈالے. یوٹیلائزیشن "
                  "شاندار لگی. مگر ٹرک پھر بھی لیٹ نکلے. TAKT سے آپ عملہ, کام کا بیلنس اور مٹیریل کی رفتار "
                  "پلان کرتے ہیں. مگر پہلے درست نمبر چاہئیں. شروع کہاں سے کریں?",
    },
    {
        "key": "p03", "num": 3, "title": "Net Available Time",
        "points": [("Start with shift length", "اپنی شفٹ کی لمبائی"),
                   ("Subtract planned breaks, meetings, cleaning", "پھر طے شدہ وقفے"),
                   ("Don't subtract random downtime here", "اچانک ڈاؤن ٹائم نہ نکالیں"),
                   ("Write down your assumptions", "اپنے مفروضے لکھ لیں")],
        "example": "480 min shift − breaks − a short meeting = 420 net minutes.",
        "example_cue": "آٹھ گھنٹے کی شفٹ",
        "script": "نیٹ دستیاب وقت سے شروع کریں. اپنی شفٹ کی لمبائی لیں. پھر طے شدہ وقفے, میٹنگز اور طے شدہ "
                  "صفائی نکال دیں. آٹھ گھنٹے کی شفٹ چار سو اسّی منٹ کی ہوتی ہے. وقفے اور ایک مختصر میٹنگ "
                  "نکالیں, تو چار سو بیس بچتے ہیں. مگر یہاں اچانک ڈاؤن ٹائم نہ نکالیں. وہ نقصان کیپیسٹی چیک "
                  "کرتے وقت دیکھا جاتا ہے. ایک جیسا طریقہ رکھیں, اور اپنے مفروضے لکھ لیں. اور فارمولے کا "
                  "دوسرا حصہ?",
    },
    {
        "key": "p04", "num": 4, "title": "Customer Demand",
        "points": [("Demand and time: same period", "مانگ اسی مدت کی"),
                   ("Good units needed, not units started", "وہ اچھے یونٹ لیں"),
                   ("Mixed models: check each one", "مکسڈ ماڈل لائن پر"),
                   ("Recalculate when demand or shifts change", "دوبارہ حساب کریں")],
        "example": "Daily demand with one shift's time = nonsense.",
        "example_cue": "روزانہ کی مانگ کو ایک شفٹ",
        "script": "مانگ اسی مدت کی ہو جو آپ کے وقت کی ہے. روزانہ کی مانگ لیں تو نیٹ وقت بھی روزانہ کا لیں. "
                  "روزانہ کی مانگ کو ایک شفٹ کے وقت سے ملانا بے معنی ہے. وہ اچھے یونٹ لیں جو گاہک کو "
                  "چاہئیں, وہ نہیں جو آپ شروع کرتے ہیں. مکسڈ ماڈل لائن پر کل TAKT ایک رہنما ہے. مگر ہر ماڈل "
                  "کا اپنا کیپیسٹی چیک پھر بھی ضروری ہے. اور جب بھی مانگ یا شفٹیں بدلیں, دوبارہ حساب کریں. "
                  "تو TAKT سائیکل ٹائم سے کیسے مختلف ہے?",
    },
    {
        "key": "p05", "num": 5, "title": "TAKT vs Cycle vs Lead Time",
        "points": [("TAKT: the pace you need", "TAKT وہ رفتار ہے جو آپ کو چاہیے"),
                   ("Cycle time: what a station takes", "سائیکل ٹائم وہ ہے"),
                   ("Lead time: the whole journey", "لیڈ ٹائم پورا سفر"),
                   ("Cycle > TAKT = can't keep up", "اگر آپ کا سائیکل ٹائم")],
        "example": "One of Rohan's lines: final test 38 s vs TAKT 30 s. It needed improvement, or a second "
                   "tester.",
        "example_cue": "روہن کی ایک لائن پر",
        "script": "سب سے عام الجھن یہ ہے. TAKT وہ رفتار ہے جو آپ کو چاہیے. سائیکل ٹائم وہ ہے جو اسٹیشن "
                  "واقعی لیتا ہے, فلور پر ناپا ہوا. لیڈ ٹائم پورا سفر ہے, انتظار اور نقل و حرکت سمیت. اگر "
                  "آپ کا سائیکل ٹائم TAKT سے لمبا ہے, تو وہ اسٹیشن ساتھ نہیں دے سکتا. روہن کی ایک لائن پر "
                  "فائنل ٹیسٹ اڑتیس سیکنڈ لیتا تھا, جبکہ TAKT تیس تھا. اسے بہتری چاہیے تھی, یا دوسرا ٹیسٹر. "
                  "ہمیشہ پہلے شروع اور آخر کے پوائنٹ طے کریں.",
    },
    {
        "key": "p06", "num": 6, "title": "Pitch, UPH and UPPH",
        "points": [("UPH: the hourly rate you need", "یونٹس فی گھنٹہ"),
                   ("Pitch: time to fill one pack", "پچ ایک اسٹینڈرڈ پیک"),
                   ("UPPH: good output per person-hour", "UPPH فی شخص"),
                   ("Theory isn't output", "نظریہ پیداوار نہیں")],
        "example": "TAKT 24 s → 150 units an hour. Pack of 20 → a pitch of 8 minutes.",
        "example_cue": "چوبیس سیکنڈ کے",
        "script": "TAKT چند اور کارآمد نمبروں سے جڑا ہے. یونٹس فی گھنٹہ, یعنی UPH, وہ گھنٹے کی رفتار ہے جو "
                  "چاہیے. پچ ایک اسٹینڈرڈ پیک بھرنے کا وقت ہے. چوبیس سیکنڈ کے TAKT پر آپ کو گھنٹے میں ایک "
                  "سو پچاس یونٹ چاہئیں. بیس کا پیک آٹھ منٹ کی پچ دیتا ہے. UPPH فی شخص فی گھنٹہ اچھی پیداوار "
                  "ناپتا ہے. مگر یاد رکھیں, نظریہ پیداوار نہیں. اصل آؤٹ پٹ اپ ٹائم اور ییلڈ پر منحصر ہے. تو "
                  "کام بیلنس کیسے کریں?",
    },
    {
        "key": "p07", "num": 7, "title": "Balancing with Yamazumi",
        "points": [("Time each work element", "ہر کام کو"),
                   ("Stack each operator's work as a bar", "ہر آپریٹر کا کام"),
                   ("Draw the TAKT line across", "پھر TAKT کی لکیر"),
                   ("Move or redesign within safety & skill", "تو آپ کام منتقل کریں")],
        "example": "TAKT 40 s: Operator A has 52 s of work, Operator B only 25 s.",
        "example_cue": "روہن کے ایک سیل میں",
        "script": "آپ Yamazumi چارٹ استعمال کرتے ہیں. ہر کام کو دہرائے جانے والے حصوں میں توڑیں, اور ان کا "
                  "وقت لیں. ہر آپریٹر کا کام ایک کالم کی طرح اوپر تلے رکھیں. پھر TAKT کی لکیر آر پار "
                  "کھینچیں. لکیر سے اوپر ہر کالم اوورلوڈ ہے. روہن کے ایک سیل میں TAKT چالیس سیکنڈ تھا. "
                  "آپریٹر A کے پاس باون سیکنڈ کا کام تھا. آپریٹر B کے پاس صرف پچیس. تو آپ کام منتقل کریں یا "
                  "نیا ڈیزائن کریں, حفاظت اور مہارت کی حد میں. کتنے لوگ چاہئیں?",
    },
    {
        "key": "p08", "num": 8, "title": "Minimum Operators",
        "points": [("Work content ÷ TAKT, round up", "کل دستی کام کو"),
                   ("A starting point only", "اسے صرف شروعات سمجھیں"),
                   ("Use a stable time study", "مستحکم ٹائم اسٹڈی")],
        "example": "310 s of work ÷ 40 s TAKT = 7.75 → at least 8 operators.",
        "example_cue": "روہن کے سیل میں",
        "script": "ایک فوری اندازہ یہ ہے. کل دستی کام کو TAKT سے تقسیم کریں, پھر اوپر کی طرف راؤنڈ کریں. "
                  "روہن کے سیل میں فی کیمرہ تین سو دس سیکنڈ کا کام تھا. چالیس کے TAKT پر یہ سات پوائنٹ سات "
                  "پانچ بنتا ہے. یعنی کم از کم آٹھ آپریٹر چاہئیں. مگر اسے صرف شروعات سمجھیں. چلنا, مٹیریل "
                  "بھرنا, کوالٹی چیک اور مہارت, سب اہم ہیں. مستحکم ٹائم اسٹڈی استعمال کریں, ایک بہترین "
                  "سائیکل نہیں. آپ کی پیداوار کو کیا محدود کرتا ہے?",
    },
    {
        "key": "p09", "num": 9, "title": "Bottlenecks & Parallel Stations",
        "points": [("The bottleneck limits good output", "یہ وہ مرحلہ ہے"),
                   ("Capacity = 3,600 ÷ cycle time", "ایک اسٹیشن کی گھنٹے کی کیپیسٹی"),
                   ("Apply uptime and first pass yield", "اپ ٹائم اور فرسٹ پاس ییلڈ"),
                   ("Evidence before buying a machine", "نئی مشین خریدنے سے پہلے ثبوت دیکھیں")],
        "example": "Two testers at 50 s = 144 attempts an hour → about 127 good units after uptime and "
                   "yield.",
        "example_cue": "پچاس پچاس سیکنڈ والے دو ٹیسٹر",
        "script": "بوٹل نیک کرتا ہے. یہ وہ مرحلہ ہے جو آپ کی اچھی پیداوار کو محدود کرتا ہے. ایک اسٹیشن کی "
                  "گھنٹے کی کیپیسٹی ہے چھتیس سو سیکنڈ, اس کے سائیکل ٹائم سے تقسیم. پچاس پچاس سیکنڈ والے دو "
                  "ٹیسٹر گھنٹے میں ایک سو چوالیس کوششیں دیتے ہیں. مگر ٹیسٹر رکتے ہیں, اور کچھ یونٹ فیل ہوتے "
                  "ہیں. اپ ٹائم اور فرسٹ پاس ییلڈ لگائیں, تو لگ بھگ ایک سو ستائیس اچھے یونٹ ملتے ہیں. نئی "
                  "مشین خریدنے سے پہلے ثبوت دیکھیں. اور مکسڈ ماڈلز?",
    },
    {
        "key": "p10", "num": 10, "title": "Mixed Models & Heijunka",
        "points": [("One TAKT doesn't fit every model", "ایک TAKT"),
                   ("Check each model's station times", "تو ہر ماڈل کے"),
                   ("Heijunka: level volume and mix", "Heijunka استعمال کریں"),
                   ("SMED: cut changeover losses", "SMED استعمال کریں")],
        "example": "60% Model A, 40% Model B with a longer test: schedule all the Bs together and test "
                   "drowns.",
        "example_cue": "مان لیں روہن کی ساٹھ فیصد",
        "script": "ایک TAKT یہ ضمانت نہیں دیتا کہ ہر ماڈل فٹ ہو. مان لیں روہن کی ساٹھ فیصد مانگ ماڈل A ہے, "
                  "اور چالیس فیصد ماڈل B. ماڈل B کو لمبا ٹیسٹ چاہیے. اگر پلان سارے B ایک ساتھ رکھے, تو ٹیسٹ "
                  "پر بوجھ بڑھ جاتا ہے, چاہے اوسط ٹھیک لگے. تو ہر ماڈل کے اسٹیشن ٹائم چیک کریں. مقدار اور "
                  "مکس برابر کرنے کو Heijunka استعمال کریں. اور چینج اوور کا نقصان کم کرنے کو SMED استعمال "
                  "کریں. اور مٹیریل?",
    },
    {
        "key": "p11", "num": 11, "title": "Material Flow & Kanban",
        "points": [("TAKT sets the material rhythm", "TAKT مٹیریل کی رفتار"),
                   ("Kanban: lead time, container size", "Kanban کی مقدار"),
                   ("WIP limits between processes", "کی حد لگائیں"),
                   ("Don't release work just to stay busy", "نئے ورک آرڈر جاری نہ کریں")],
        "example": "TAKT 30 s, tote of 40 → lasts 20 minutes; replenishment must beat that.",
        "example_cue": "تیس سیکنڈ کے",
        "script": "TAKT مٹیریل کی رفتار بھی طے کرتا ہے. تیس سیکنڈ کے TAKT پر, چالیس پرزوں کا ڈبا بیس منٹ "
                  "چلتا ہے. تو مٹیریل ختم ہونے سے پہلے پہنچے, اتار چڑھاؤ کے لیے کچھ گنجائش کے ساتھ. Kanban "
                  "کی مقدار لیڈ ٹائم اور کنٹینر کے سائز پر بھی منحصر ہے. پراسیسز کے بیچ WIP کی حد لگائیں. "
                  "اور ایک سخت اصول. صرف ہر اسٹیشن کو مصروف رکھنے کے لیے نئے ورک آرڈر جاری نہ کریں. تو دن "
                  "کیسے چلائیں?",
    },
    {
        "key": "p12", "num": 12, "title": "Hourly Plan vs Actual",
        "points": [("Planned = net seconds ÷ TAKT", "پلان شدہ یونٹ"),
                   ("Compare actual with plan", "مان لیں آپ"),
                   ("Record why: downtime, rejects, material", "اب وجہ لکھیں"),
                   ("Don't blame operator speed", "ہر کمی کا الزام")],
        "example": "TAKT 30 s → 120 planned an hour. Made 108 = 90%, a gap of 12.",
        "example_cue": "تیس سیکنڈ کے",
        "script": "گھنٹہ وار پلان بمقابلہ اصل بورڈ استعمال کریں. پلان شدہ یونٹ برابر ہیں گھنٹے کے نیٹ "
                  "سیکنڈ, TAKT سے تقسیم. تیس سیکنڈ کے TAKT پر آپ ایک سو بیس اچھے کیمرے پلان کرتے ہیں. مان "
                  "لیں آپ ایک سو آٹھ بناتے ہیں. یہ نوے فیصد ہے, اور بارہ کی کمی. اب وجہ لکھیں. ڈاؤن ٹائم, "
                  "ریجیکٹ, مٹیریل, یا عملہ. ہر کمی کا الزام آپریٹر کی رفتار پر نہ ڈالیں. روہن کا پورا کیس "
                  "دیکھنے کو تیار ہیں?",
    },
    {
        "key": "p13", "num": 13, "title": "Case Study: Camera Plant",
        "points": [("7,200 good cameras a day, 1,200 net min", "روہن کے پلانٹ کو"),
                   ("TAKT = 10 seconds", "تو TAKT دس سیکنڈ ہے"),
                   ("Test takes 18 s — the constraint", "مگر ٹیسٹ اٹھارہ"),
                   ("Two testers ≈ 353 good/hour vs 360", "دو ٹیسٹر کاغذ پر")],
        "example": "2 testers = 400 attempts/hour on paper → ≈ 353 good with real uptime and yield. Target: "
                   "360.",
        "example_cue": "اصل اپ ٹائم اور ییلڈ",
        "script": "روہن کے پلانٹ کو روزانہ سات ہزار دو سو اچھے کیمرے بھیجنے ہیں. تین شفٹوں میں بارہ سو نیٹ "
                  "منٹ ہیں. تو TAKT دس سیکنڈ ہے. لینز اور اسمبلی اسٹیشن اس سے تیز ہیں. مگر ٹیسٹ اٹھارہ "
                  "سیکنڈ لیتا ہے. دو ٹیسٹر کاغذ پر گھنٹے میں چار سو کوششیں دیتے ہیں. اصل اپ ٹائم اور ییلڈ "
                  "کے ساتھ یہ لگ بھگ تین سو ترپن اچھے یونٹ ہیں. ہدف تین سو ساٹھ ہے. آپ کیا کریں گے?",
    },
    {
        "key": "p14", "num": 14, "title": "Common Mistakes",
        "points": [("DO use approved demand & net time", "منظور شدہ مانگ"),
                   ("DO update TAKT when things change", "اپ ڈیٹ کریں"),
                   ("DON'T confuse it with cycle time", "اسے سائیکل ٹائم نہ سمجھیں"),
                   ("DON'T skip tests, steps or breaks", "رفتار کے لیے کبھی ٹیسٹ, SOP کے مراحل")],
        "example": "Rohan improved tester uptime and trimmed the test cycle before buying a third tester.",
        "example_cue": "روہن نے ٹیسٹر کا اپ ٹائم بہتر کیا",
        "script": "روہن نے ٹیسٹر کا اپ ٹائم بہتر کیا, اور ٹیسٹ سائیکل کم کیا, تیسرا ٹیسٹر خریدنے سے پہلے. "
                  "اب عام غلطیوں سے بچیں. منظور شدہ مانگ اور درست نیٹ وقت ہی لیں. مانگ یا شفٹیں بدلیں تو "
                  "TAKT اپ ڈیٹ کریں. اسے سائیکل ٹائم نہ سمجھیں. کل شفٹ کے گھنٹے نہ لیں. اور رفتار کے لیے "
                  "کبھی ٹیسٹ, SOP کے مراحل یا وقفے نہ چھوڑیں. کیا آپ کے لیڈر بورڈ پر لکھے TAKT کے پیچھے کے "
                  "نمبر سمجھا سکتے ہیں?",
    },
    {
        "key": "p15", "num": 15, "title": "90-Day Roadmap",
        "points": [("Days 1–30: demand, net time, cycle times", "پہلے تیس دنوں میں"),
                   ("Days 31–60: Yamazumi, hourly boards", "اگلے تیس میں"),
                   ("Days 61–90: verify output & yield, scale", "آخری تیس میں"),
                   ("Aim: reliable good output", "مقصد یاد رکھیں")],
        "example": "Reliable good output at the customer's pace — not keeping every station busy.",
        "example_cue": "یہ گاہک کی رفتار پر",
        "script": "اپنے پلانٹ کی ایک نمائندہ لائن سے شروع کریں. پہلے تیس دنوں میں مانگ, نیٹ وقت اور اصل "
                  "سائیکل ٹائم جمع کریں, اور موجودہ بیلنس کا نقشہ بنائیں. اگلے تیس میں Yamazumi, اسٹینڈرڈ "
                  "ورک اور گھنٹہ وار بورڈ آزمائیں. بوٹل نیک سے نمٹیں. آخری تیس میں پیداوار اور ییلڈ کی "
                  "تصدیق کریں, بیک اپ تیار کریں, اور پھیلائیں. مقصد یاد رکھیں. یہ گاہک کی رفتار پر قابل "
                  "اعتماد اچھی پیداوار ہے. ہر اسٹیشن کو مصروف رکھنا نہیں.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Takt = beat", "icon": "wave", "with": 0}, {"label": "The pace demand sets", "icon": "clock", "with": 1},
        {"label": "Net time ÷ demand", "icon": "count", "with": 2}],
        "then": {"type": "stat", "value": 30, "suffix": " s", "icon": "camera", "label": "one camera every 30 seconds",
                 "unit": "420 net minutes ÷ 840 cameras", "with": "example"}},
    "p02": {"type": "versus", "items": [
        {"label": "1,000 built ahead of test", "sub": "Busy stations, late trucks", "icon": "stack", "with": "example"},
        {"label": "One shared pace", "sub": "Staffing, balance, materials", "icon": "clock", "with": 2}]},
    "p03": {"type": "flow", "items": [
        {"label": "480 min shift", "icon": "clock", "with": 0},
        {"label": "− breaks, meeting, cleaning", "icon": "calendar", "with": 1},
        {"label": "= 420 net minutes", "sub": "Random downtime is not taken off here", "icon": "check", "tone": "good", "with": "example"}]},
    "p04": {"type": "versus", "items": [
        {"label": "Daily demand ÷ one shift", "sub": "Gives nonsense", "icon": "cross", "with": "example"},
        {"label": "Same period for both", "sub": "Good units, not units started", "icon": "calendar", "with": 0}]},
    "p05": {"type": "icons", "items": [
        {"label": "TAKT", "sub": "The pace you need", "icon": "clock", "with": 0},
        {"label": "Cycle time", "sub": "What a station takes", "icon": "gear", "with": 1},
        {"label": "Lead time", "sub": "The whole journey", "icon": "sequence", "with": 2}],
        "then": {"type": "bars", "label": "", "note": "Test can't keep up: improve it, or add a tester", "unit": "seconds per camera", "with": "example", "items": [
            {"label": "TAKT", "value": 30, "tone": "good", "with": "example"},
            {"label": "Final test", "value": 38, "tone": "bad", "with": "example"}]}},
    "p06": {"type": "icons", "items": [
        {"label": "UPH", "sub": "Hourly rate needed", "icon": "chartUp", "with": 0},
        {"label": "Pitch", "sub": "Time to fill a pack", "icon": "box", "with": 1},
        {"label": "UPPH", "sub": "Good output per person-hour", "icon": "person", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "TAKT 24 s", "icon": "clock", "with": "example"},
            {"label": "= 150 units an hour", "icon": "chartUp", "with": "example"},
            {"label": "Pack of 20 = pitch of 8 min", "icon": "box", "tone": "good", "with": "example"}]}},
    "p07": {"type": "icons", "items": [
        {"label": "Time each element", "icon": "clock"}, {"label": "Stack each operator", "icon": "stack"},
        {"label": "Draw the TAKT line", "icon": "sequence"}, {"label": "Move work, safely", "icon": "person"}],
        "then": {"type": "bars", "label": "TAKT", "value": 40, "suffix": " s", "note": "A is overloaded", "unit": "seconds of work per operator", "with": "example", "items": [
            {"label": "Operator A", "value": 52, "tone": "bad", "with": "example"},
            {"label": "Operator B", "value": 25, "with": "example"}]}},
    "p08": {"type": "icons", "items": [
        {"label": "Work ÷ TAKT, round up", "icon": "count", "with": 0},
        {"label": "A starting point", "icon": "sequence", "with": 1},
        {"label": "Stable time study", "icon": "clock", "with": 2}],
        "then": {"type": "stat", "value": 8, "icon": "person", "label": "operators, at least",
                 "unit": "310 s of work ÷ 40 s TAKT = 7.75, rounded up", "with": "example"}},
    "p09": {"type": "icons", "items": [
        {"label": "The bottleneck", "icon": "warning", "tone": "bad"}, {"label": "3,600 ÷ cycle time", "icon": "count"},
        {"label": "Uptime × yield", "icon": "chartUp"}, {"label": "Evidence first", "icon": "search"}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "2 testers at 50 s", "icon": "test", "with": "example"},
            {"label": "144 attempts an hour", "icon": "count", "with": "example"},
            {"label": "≈ 127 good after uptime, yield", "icon": "check", "tone": "good", "with": "example"}]}},
    "p10": {"type": "versus", "items": [
        {"label": "All the Bs together", "sub": "Test drowns", "icon": "stack", "with": "example"},
        {"label": "Level the mix", "sub": "Heijunka + SMED", "icon": "sequence", "with": 2}]},
    "p11": {"type": "stat", "value": 20, "suffix": " min", "icon": "box", "label": "a tote of 40 parts lasts",
            "unit": "at a 30 s TAKT: replenishment must beat it", "with": "example"},
    "p12": {"type": "bars", "label": "", "note": "90%: a gap of 12. Record why.", "unit": "good cameras in one hour, TAKT 30 s", "items": [
        {"label": "Planned", "value": 120, "with": "example"},
        {"label": "Made", "value": 108, "tone": "bad", "with": "example"}]},
    "p13": {"type": "stat", "value": 10, "suffix": " s", "icon": "clock", "label": "TAKT for 7,200 good cameras a day",
            "unit": "1,200 net minutes ÷ 7,200 cameras", "with": 1,
            "then": {"type": "bars", "label": "Target", "value": 360, "unit": "good cameras an hour, two testers", "with": 3, "items": [
                {"label": "On paper", "value": 400, "with": 3},
                {"label": "Real", "value": 353, "tone": "bad", "with": 3}]}},
    "p14": {"type": "icons", "items": [
        {"label": "Approved demand + net time", "icon": "check", "tone": "good"},
        {"label": "Update when things change", "icon": "sequence", "tone": "good"},
        {"label": "Not cycle time", "icon": "cross", "tone": "bad"},
        {"label": "Never skip tests or breaks", "icon": "warning", "tone": "bad"}]},
    "p15": {"type": "timeline", "items": [
        {"label": "Demand, net time, cycle times", "sub": "Days 1–30", "icon": "clipboard", "with": 0},
        {"label": "Yamazumi, hourly boards", "sub": "31–60", "icon": "stack", "with": 1},
        {"label": "Verify output and yield, scale", "sub": "61–90", "icon": "chartUp", "with": 2}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "A shift has 25,200 net seconds and the customer needs 840 units. What is the TAKT time?",
        "options": ["20 seconds", "30 seconds", "40 seconds"],
        "correct": 1,
        "explanation": "TAKT = net available time ÷ demand = 25,200 ÷ 840 = 30 seconds per unit.",
        "q_script": "فوری سوال. ایک شفٹ میں پچیس ہزار دو سو نیٹ سیکنڈ ہیں. گاہک کو آٹھ سو چالیس یونٹ چاہئیں. "
                    "TAKT ٹائم کیا ہے? چند سیکنڈ سوچیں.",
        "a_script": "تیس سیکنڈ. TAKT نیٹ دستیاب وقت تقسیم مانگ ہے. یعنی ہر تیس سیکنڈ میں ایک یونٹ.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "Final test takes 38 s per unit, but TAKT is 30 s. A manager says: \"Tell the testers to "
                    "go faster.\" What should the team do FIRST?",
        "options": ["Skip part of the test to save time", "Analyze the test station's losses and capacity",
                    "Build extra stock upstream", "Recalculate TAKT using gross shift time"],
        "correct": 1,
        "explanation": "A cycle time above TAKT is a capacity problem. Study the station's losses, cycle and "
                       "uptime, then improve or add verified capacity. Skipping tests or hiding it with stock "
                       "creates new problems.",
        "q_script": "ایک اور, اور یہ ایک صورتحال ہے. فائنل ٹیسٹ اڑتیس سیکنڈ لیتا ہے, مگر TAKT تیس ہے. ایک "
                    "مینیجر کہتا ہے, ٹیسٹرز سے کہو تیز چلیں. ٹیم کو پہلے کیا کرنا چاہیے? ذرا سوچیں.",
        "a_script": "پہلے ٹیسٹ اسٹیشن کا تجزیہ کریں. اس کے نقصان, سائیکل اور اپ ٹائم دیکھیں, پھر اسے بہتر "
                    "کریں, یا ثابت شدہ کیپیسٹی بڑھائیں. ٹیسٹ چھوڑنا یا اسٹاک بنانا بس نئے مسئلے لاتا ہے.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
