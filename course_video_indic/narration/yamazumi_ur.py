"""yamazumi in Urdu, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Urdu neural female voice (ur-PK-UzmaNeural).

  bash tools/build_hindi.sh yamazumi_ur --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "yz_ur"
NAME = "yamazumi_ur"
LANG = "ur"
VOICE = "ur-PK-UzmaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Urdu script for the voice. Longest first.
SPOKEN = {
    "Zero Defects": "زیرو ڈیفیکٹس",
    "Yamazumi": "یامازومی",
    "Heijunka": "ہیجونکا",
    "Gemba": "گیمبا",
    "TAKT": "ٹیکٹ",
    "ECRS": "ای سی آر ایس",
    "SMED": "ایس میڈ",
    "ESD": "ای ایس ڈی",
    "SOP": "ایس او پی",
    "A": "اے",
    "B": "بی",
    "C": "سی",
    "D": "ڈی",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "ہر دوپہر مِیرا کا سیٹ ٹاپ باکس سیل پیچھے رہ جاتا ہے. تین آپریٹر انتظار کرتے ہیں, اور ایک "
    "پیچوں میں دبا ہے. کوئی سست نہیں, بس کام غیر برابر بٹا ہے. اس سبق میں آپ Yamazumi سیکھیں "
    "گے, ایک سادہ چارٹ جو ٹھیک دکھاتا ہے کہ کام کہاں جمع ہوتا ہے. اور آپ دیکھیں گے کہ مِیرا "
    "اصل ڈیٹا سے اپنی لائن کیسے متوازن کرتی ہیں."
)
OUTRO_SCRIPT = (
    "تو تین باتیں یاد رکھیں. اصل کام ناپیں, بہترین صورت نہیں. اسے TAKT کے مقابلے میں جوڑیں "
    "تاکہ دکھے کام کہاں جمع ہوتا ہے. اور احتیاط سے دوبارہ توازن کریں, کبھی سیفٹی یا کوالٹی کی "
    "قیمت پر نہیں. اس ہفتے کا کام, اپنی لائن کے ایک اسٹیشن کا وقت ناپیں, اور TAKT کے مقابلے "
    "میں اس کا کالم بنائیں. یہ سبق مکمل کرنے پر شاباش. اگلا سبق Zero Defects ہے, کورس کا آخری "
    "سبق."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Yamazumi Is",
        "points": [("A stacked bar chart of work per station", "یہ ہر اسٹیشن کے کام کا"),
                   ("Japanese: 'piling up'", "جاپانی لفظ کا مطلب"),
                   ("Each bar: one operator's tasks", "ہر کالم میں ایک آپریٹر"),
                   ("Above the TAKT line = can't keep up", "اس لکیر سے اوپر")],
        "example": "Meera's set-top box cell: four operators, four stacked bars, one TAKT line.",
        "example_cue": "یہ رہا مِیرا کا سیل",
        "script": "تو Yamazumi کیا ہے? یہ ہر اسٹیشن کے کام کا اسٹیکڈ بار چارٹ ہے. جاپانی لفظ کا مطلب ہے "
                  "ڈھیر لگانا. ہر کالم میں ایک آپریٹر کے کام سیکنڈوں میں جُڑے ہوتے ہیں. افقی لکیر TAKT ٹائم "
                  "دکھاتی ہے, یعنی گاہک کی ضرورت کی رفتار. اس لکیر سے اوپر کوئی بھی کالم رفتار نہیں رکھ "
                  "سکتا. یہ ٹائم اسٹڈیز کو توازن کی گفتگو بنا دیتا ہے. یہ رہا مِیرا کا سیل, چار آپریٹروں کے "
                  "ساتھ. کیا مسئلہ ابھی نظر آیا?",
    },
    {
        "key": "p02", "num": 2, "title": "Purpose & Benefits",
        "points": [("Imbalance, waiting, overload at a glance", "آپ عدم توازن"),
                   ("Objective basis for staffing", "یہ آپ کو عملے"),
                   ("Shows where cross-training helps", "یہ بھی دکھاتا ہے"),
                   ("Never replaces engineering checks", "مگر Yamazumi")],
        "example": "One operator waits while another fights a long screw-fastening job — moving one small "
                   "task could smooth the flow.",
        "example_cue": "مِیرا کے سیل میں",
        "script": "اس کی کیا ضرورت? کیونکہ یہ چارٹ مسئلے دکھاتا ہے. آپ عدم توازن, انتظار اور زیادہ بوجھ ایک "
                  "نظر میں دیکھتے ہیں. یہ آپ کو عملے کے لیے ٹھوس بنیاد دیتا ہے, اندازہ نہیں. یہ بھی دکھاتا "
                  "ہے کہ کراس ٹریننگ کہاں مدد کرے گی. مِیرا کے سیل میں ایک آپریٹر انتظار کرتا ہے, اور دوسرا "
                  "پیچ کسنے کے لمبے کام سے لڑتا ہے. ایک چھوٹا کام منتقل کرنے سے فلو ہموار ہو سکتا ہے. مگر "
                  "Yamazumi انجینئرنگ چیک کی جگہ کبھی نہیں لیتا. پہلے تین اہم وقت چاہئیں.",
    },
    {
        "key": "p03", "num": 3, "title": "TAKT, Cycle & Work Content",
        "points": [("TAKT: net time ÷ good units needed", "یہ آپ کا خالص دستیاب وقت"),
                   ("Cycle time: how often a unit leaves", "سائیکل ٹائم یہ ہے"),
                   ("Work content: sum of manual tasks", "ورک کانٹینٹ"),
                   ("Keep machine time separate", "مشین کا وقت الگ رکھیں")],
        "example": "420 net minutes ÷ 840 units = TAKT of 30 seconds. Station B needs 35.",
        "example_cue": "مِیرا کے پاس چار سو",
        "script": "پہلے, TAKT ٹائم. یہ آپ کا خالص دستیاب وقت ہے, گاہک کی ضرورت کے اچھے یونٹس سے تقسیم. "
                  "سائیکل ٹائم یہ ہے کہ اسٹیشن سے یونٹ اصل میں کتنی بار نکلتا ہے. ورک کانٹینٹ ایک یونٹ کے "
                  "دستی کاموں کا مجموعہ ہے. مشین کا وقت الگ رکھیں. مِیرا کے پاس چار سو بیس خالص منٹ ہیں. "
                  "طلب آٹھ سو چالیس یونٹ ہے. یعنی TAKT تیس سیکنڈ. ان کے اسٹیشن B کو پینتیس چاہئیں. کیا یہ "
                  "اکیلا رفتار رکھ سکتا ہے?",
    },
    {
        "key": "p04", "num": 4, "title": "Chart Structure",
        "points": [("One bar per operator or station", "ہر آپریٹر یا اسٹیشن"),
                   ("Seconds up the side, TAKT line across", "عمودی محور"),
                   ("Each block = a task, in order", "ہر رنگین بلاک"),
                   ("Colors show task types, not scores", "رنگ کام کی قسم")],
        "example": "Station A stacks to 22 seconds; Station B reaches 35, well above the line.",
        "example_cue": "مِیرا کے چارٹ میں",
        "script": "اب چارٹ بنائیں. ہر آپریٹر یا اسٹیشن کے لیے ایک عمودی کالم بنائیں. عمودی محور سیکنڈ "
                  "دکھاتا ہے. ایک افقی لکیر TAKT دکھاتی ہے. ہر رنگین بلاک ایک کام ہے, اسٹینڈرڈ ورک کی ترتیب "
                  "میں جُڑا ہوا. رنگ کام کی قسم دکھاتے ہیں, کارکردگی کے نمبر کبھی نہیں. ہر کالم پر اس کا "
                  "نمونہ اور شفٹ لکھیں. مِیرا کے چارٹ میں اسٹیشن A بائیس سیکنڈ تک جاتا ہے. اسٹیشن B پینتیس "
                  "تک, لکیر سے کافی اوپر. تو یہ نمبر کہاں سے آتے ہیں?",
    },
    {
        "key": "p05", "num": 5, "title": "Reliable Time Study",
        "points": [("Define where each task starts and ends", "طے کریں کہ ہر کام"),
                   ("Many cycles, across shifts", "کئی سائیکل دیکھیں"),
                   ("Capture walking, stops, changeovers", "چھوٹے رکنے"),
                   ("Separate machine from manual time", "مشین کا وقت دستی")],
        "example": "Firmware flashing runs while the operator fastens screws, so Meera times each element "
                   "separately.",
        "example_cue": "مِیرا کے سیل میں",
        "script": "یہ Gemba پر اصل مشاہدے سے آتے ہیں. آپ کا چارٹ اتنا ہی اچھا ہے جتنا اس کا ڈیٹا. طے کریں "
                  "کہ ہر کام کہاں شروع اور کہاں ختم ہوتا ہے. کئی سائیکل دیکھیں, مختلف شفٹوں میں, صرف سب سے "
                  "تیز نہیں. چھوٹے رکنے, چلنے اور چینج اوور کا وقت بھی لکھیں. مشین کا وقت دستی کام سے الگ "
                  "کریں. مِیرا کے سیل میں فرم ویئر فلیشنگ چلتی رہتی ہے جبکہ آپریٹر پیچ کستا ہے. اس لیے وہ "
                  "ہر حصے کا وقت الگ ناپتی ہیں. آپ کو کس قسم کا کام ملے گا?",
    },
    {
        "key": "p06", "num": 6, "title": "Classifying the Work",
        "points": [("Value-added: what the customer wants", "ویلیو ایڈڈ کام پروڈکٹ"),
                   ("Necessary non-value-added: checks, traceability", "ضروری نان ویلیو"),
                   ("Waste: searching, walking, waiting", "ضیاع ہے ڈھونڈنا"),
                   ("ECRS — but keep quality & safety checks", "ہر قدم کو")],
        "example": "Meera's operator walks 5 seconds to fetch screws. Point-of-use bins remove that waste.",
        "example_cue": "مِیرا کا آپریٹر",
        "script": "آپ کو تین قسم کا کام ملے گا. ویلیو ایڈڈ کام پروڈکٹ کو ویسے بدلتا ہے جیسے گاہک چاہتا ہے. "
                  "ضروری نان ویلیو ایڈڈ کام میں لازمی چیک اور ٹریس ایبلٹی آتے ہیں. ضیاع ہے ڈھونڈنا, چلنا "
                  "اور انتظار. ہر قدم کو ECRS سے پرکھیں. ختم کریں, ملائیں, ترتیب بدلیں, آسان کریں. مگر کوئی "
                  "لازمی کوالٹی یا سیفٹی چیک کبھی نہ ہٹائیں. مِیرا کا آپریٹر پیچ لانے پانچ سیکنڈ چلتا ہے. "
                  "استعمال کی جگہ پر رکھے ڈبے یہ ضیاع ختم کرتے ہیں. اب آپ موجودہ حالت کا نقشہ بنا سکتے ہیں.",
    },
    {
        "key": "p07", "num": 7, "title": "Building Current State",
        "points": [("Approved demand → TAKT", "منظور شدہ طلب"),
                   ("One bar per station, TAKT line drawn", "ہر اسٹیشن کا ایک کالم"),
                   ("Check the chart against reality", "پھر فلور پر"),
                   ("A short bar ≠ spare capacity", "چھوٹا کالم ثابت نہیں")],
        "example": "TAKT 30 s: A = 22, B = 35, C = 27, D = 20. B is 5 seconds over — the first priority.",
        "example_cue": "یہ رہی مِیرا کی موجودہ حالت",
        "script": "منظور شدہ طلب سے شروع کریں, اور TAKT نکالیں. ہر اسٹیشن کا ایک کالم بنائیں, ہر کام جوڑیں, "
                  "اور TAKT کی لکیر کھینچیں. پھر فلور پر جا کر چارٹ کو حقیقت سے ملائیں. یہ رہی مِیرا کی "
                  "موجودہ حالت. اسٹیشن A بائیس سیکنڈ لیتا ہے, اور B پینتیس. C ستائیس, اور D بیس. اسٹیشن B, "
                  "TAKT سے پانچ سیکنڈ اوپر ہے. یہی ان کی پہلی ترجیح ہے. اور یاد رکھیں, چھوٹا کالم ثابت نہیں "
                  "کرتا کہ آپ کے پاس فالتو گنجائش ہے.",
    },
    {
        "key": "p08", "num": 8, "title": "Line Balancing",
        "points": [("Move tasks or improve methods", "توازن کا مطلب"),
                   ("Not perfectly equal bars", "مقصد بالکل برابر"),
                   ("Respect layout, sequence, skills, checks", "آپ کو لے آؤٹ"),
                   ("Try ECRS before adding people", "لوگ بڑھانے سے پہلے")],
        "example": "A 5-second labeling task moves from B to D: B = 30, D = 25. Then pilot and re-measure.",
        "example_cue": "مِیرا کو پانچ سیکنڈ",
        "script": "توازن کا مطلب ہے قابلِ عمل کام منتقل کرنا, یا طریقے بہتر کرنا, تاکہ ہر اسٹیشن رفتار رکھ "
                  "سکے. مقصد بالکل برابر کالم نہیں. آپ کو لے آؤٹ, کام کی ترتیب, فکسچر, مہارت اور کوالٹی چیک "
                  "کا خیال رکھنا ہے. لوگ بڑھانے سے پہلے ECRS آزمائیں. مِیرا کو پانچ سیکنڈ کا لیبل لگانے کا "
                  "کام ملتا ہے جو B کے باقی کام پر منحصر نہیں. وہ اسے اسٹیشن D پر لے جاتی ہیں. B تیس پر آ "
                  "جاتا ہے, اور D پچیس تک بڑھتا ہے. پھر وہ آزمائش کرتی ہیں اور دوبارہ ناپتی ہیں.",
    },
    {
        "key": "p09", "num": 9, "title": "Manpower & Efficiency",
        "points": [("Manual work ÷ TAKT, round up", "دستی کام جمع کریں"),
                   ("Balance efficiency: work vs capacity", "بیلنس ایفیشنسی"),
                   ("A planning floor, not a promise", "اسے منصوبے کی کم از کم حد"),
                   ("Prove output before cutting people", "کبھی آپریٹر کم نہ کریں")],
        "example": "104 seconds of work at a 30-second TAKT = 4 operators; efficiency about 87%.",
        "example_cue": "مِیرا کے سیل میں ایک سو",
        "script": "آپ کو اصل میں کتنے لوگ چاہئیں? دستی کام جمع کریں, TAKT سے تقسیم کریں, اور اوپر کی طرف "
                  "پورا کریں. مِیرا کے سیل میں ایک سو چار سیکنڈ کا کام ہے. تیس سیکنڈ کے TAKT پر, یہ چار "
                  "آپریٹر بنتے ہیں. بیلنس ایفیشنسی دیے گئے کام کا عملے کی گنجائش سے موازنہ کرتی ہے. ان کی "
                  "تقریباً ستاسی فیصد ہے. اسے منصوبے کی کم از کم حد سمجھیں, وعدہ نہیں. اچھی پیداوار محفوظ "
                  "اور مسلسل ثابت ہونے سے پہلے کبھی آپریٹر کم نہ کریں.",
    },
    {
        "key": "p10", "num": 10, "title": "Bottlenecks & Machines",
        "points": [("Not every long bar is an operator bottleneck", "ہر لمبا کالم"),
                   ("Shared machines need their own check", "لوگ کام کرتے ہوئے مشینیں"),
                   ("Split manual, automatic, loading, waiting", "دستی وقت"),
                   ("Adjust for uptime, changeovers, yield", "پھر اپ ٹائم")],
        "example": "Two audio testers: 160 units/hour on paper — about 140 good ones in reality.",
        "example_cue": "اسکرین پر آڈیو لائن",
        "script": "یہ ایک عام غلطی ہے. ہر لمبا کالم آپریٹر کی رکاوٹ نہیں ہوتا. لوگ کام کرتے ہوئے مشینیں چل "
                  "سکتی ہیں, اس لیے مشترکہ سامان کی گنجائش الگ جانچیں. دستی وقت, خودکار سائیکل, لوڈنگ اور "
                  "انتظار الگ کریں. پھر اپ ٹائم, چینج اوور اور فرسٹ پاس ییلڈ کے حساب سے ایڈجسٹ کریں. اسکرین "
                  "پر آڈیو لائن کے دو ٹیسٹر دیکھیں. کاغذ پر وہ ایک گھنٹے میں ایک سو ساٹھ یونٹ سنبھالتے ہیں. "
                  "حقیقت میں تقریباً ایک سو چالیس اچھے. کیا آپ نے اس کی منصوبہ بندی کی ہوتی?",
    },
    {
        "key": "p11", "num": 11, "title": "Mixed-Model Lines",
        "points": [("One chart can hide trouble", "تب ایک چارٹ"),
                   ("Model-specific bars, worst case", "اس لیے ہر ماڈل کے الگ"),
                   ("Flexible, qualified staff", "لچکدار, تربیت یافتہ عملہ"),
                   ("Heijunka and SMED smooth the mix", "اور مکس ہموار")],
        "example": "Averages 27 s across the mix, but 42 s on the audio model — a long batch piles up work "
                   "fast.",
        "example_cue": "کوئی اسٹیشن پورے مکس",
        "script": "اگر آپ کی لائن کئی ماڈل بناتی ہو تو? تب ایک چارٹ مسئلہ چھپا سکتا ہے. کوئی اسٹیشن پورے "
                  "مکس میں اوسطاً ستائیس سیکنڈ لے سکتا ہے. مگر آڈیو ماڈل پر اسے بیالیس چاہئیں. اس ماڈل کا "
                  "لمبا بیچ چلائیں, تو کام تیزی سے جمع ہوتا ہے. اس لیے ہر ماڈل کے الگ کالم بنائیں, اور "
                  "بدترین صورت جانچیں. لچکدار, تربیت یافتہ عملہ رکھیں. اور مکس ہموار کرنے کے لیے Heijunka "
                  "اور SMED استعمال کریں. تو کیسے جانیں کہ نیا توازن واقعی کامیاب ہوا?",
    },
    {
        "key": "p12", "num": 12, "title": "KPIs & Verification",
        "points": [("A balanced chart is a hypothesis", "متوازن چارٹ صرف"),
                   ("Leading: standard-work adherence", "پیشگی پیمانے دیکھیں"),
                   ("Lagging: good output, defects, UPPH", "بعد والے بھی دیکھیں"),
                   ("Check ergonomics with operators", "ارگونومکس جانچیں")],
        "example": "Plan attainment counts good units against the plan; first-pass yield counts units "
                   "passing first time.",
        "example_cue": "پلان اٹینمنٹ",
        "script": "متوازن چارٹ صرف ایک مفروضہ ہے. آپ اسے نتائج سے ثابت کرتے ہیں. پیشگی پیمانے دیکھیں, جیسے "
                  "اسٹینڈرڈ ورک کی پابندی. بعد والے بھی دیکھیں, جیسے اچھی پیداوار, نقائص اور فی شخص گھنٹہ "
                  "یونٹ. اپنی تعریفیں یکساں رکھیں. اسکرین پر دو پیمانے ایک جیسے لگتے ہیں مگر مطلب الگ ہے. "
                  "پلان اٹینمنٹ اچھے یونٹس کو پلان کے مقابلے میں گنتا ہے. فرسٹ پاس ییلڈ وہ یونٹ گنتا ہے جو "
                  "پہلی بار میں پاس ہوں. اور کسی بھی تبدیلی کے بعد اپنے آپریٹروں کے ساتھ ارگونومکس جانچیں.",
    },
    {
        "key": "p13", "num": 13, "title": "Case: Set-Top Box Cell",
        "points": [("Before: B capped output near 103/hour", "پہلے اسٹیشن B"),
                   ("After: B down to 30 seconds", "پائلٹ کے بعد"),
                   ("About 116 good/hour vs 120 theoretical", "پیداوار بڑھ کر"),
                   ("Done only after two stable weeks", "انہوں نے دو مستحکم")],
        "example": "Short of 120 is normal: uptime and yield always cost something.",
        "example_cue": "اور یہ معمول ہے",
        "script": "دیکھتے ہیں مِیرا کی تبدیلی کا کیا نتیجہ نکلا. پہلے اسٹیشن B سیل کو تقریباً ایک سو تین "
                  "یونٹ فی گھنٹہ پر روکے ہوئے تھا. پائلٹ کے بعد اسٹیشن B تیس سیکنڈ پر آ گیا. پیداوار بڑھ کر "
                  "تقریباً ایک سو سولہ اچھے یونٹ فی گھنٹہ ہو گئی. یہ نظریاتی ایک سو بیس سے کم ہے. اور یہ "
                  "معمول ہے, کیونکہ اپ ٹائم اور ییلڈ کی ہمیشہ کچھ قیمت ہوتی ہے. انہوں نے دو مستحکم ہفتوں کے "
                  "بعد ہی اسے مکمل کہا. آپ آگے کیا جانچیں گے?",
    },
    {
        "key": "p14", "num": 14, "title": "Do's & Don'ts",
        "points": [("Measure real work, keep data current", "اصل کام ناپیں"),
                   ("Involve operators, Quality, Engineering", "آپریٹروں, کوالٹی اور انجینئرنگ"),
                   ("Protect safety, ESD, testing, traceability", "سیفٹی, ESD"),
                   ("No best-case times, no headcount cutting", "بہترین صورت کے سائیکل ٹائم")],
        "example": "Removing a barcode check looks like 6 seconds saved. It's not a balance — it's a "
                   "traceability risk.",
        "example_cue": "بارکوڈ چیک ہٹانا",
        "script": "چند سخت اصول. اصل کام ناپیں, اور اپنا ڈیٹا تازہ رکھیں. آپریٹروں, کوالٹی اور انجینئرنگ کو "
                  "شامل کریں. سیفٹی, ESD, ٹیسٹنگ اور ٹریس ایبلٹی کی حفاظت کریں. بہترین صورت کے سائیکل ٹائم "
                  "استعمال نہ کریں. اور Yamazumi کو عملہ کم کرنے کا آلہ نہ بنائیں, ورنہ لوگ اصل ڈیٹا دینا "
                  "چھوڑ دیں گے. یہ رہا ایک جال. بارکوڈ چیک ہٹانا چھ سیکنڈ کی بچت لگتا ہے. یہ توازن نہیں. یہ "
                  "ٹریس ایبلٹی کا خطرہ ہے. کیا آپ کی ٹیم اسے پکڑ لے گی?",
    },
    {
        "key": "p15", "num": 15, "title": "90-Day Roadmap",
        "points": [("Days 1–30: pilot line, time studies, baseline", "پہلے تیس دنوں میں"),
                   ("Days 31–60: ECRS, rebalance, qualify", "اگلے تیس میں"),
                   ("Days 61–90: verify, update SOPs, expand", "آخری تیس میں"),
                   ("Keep charts current", "پھر جب بھی طلب")],
        "example": "An out-of-date chart is worse than no chart at all.",
        "example_cue": "پرانا چارٹ",
        "script": "شروع کرنے کو تیار? یہ رہا نوّے دن کا پلان. پہلے تیس دنوں میں ایک پائلٹ لائن چنیں, طلب "
                  "اور ٹائم اسٹڈیز جمع کریں, اور بنیادی چارٹ بنائیں. اگلے تیس میں ECRS ورکشاپس کریں, دوبارہ "
                  "توازن کریں اور آپریٹروں کو اہل بنائیں. آخری تیس میں ییلڈ اور پیداوار کی تصدیق کریں, SOP "
                  "اپڈیٹ کریں, اور ملتی جلتی لائنوں تک پھیلائیں. پھر جب بھی طلب, مکس یا عملہ بدلے, چارٹ "
                  "تازہ رکھیں. پرانا چارٹ کوئی چارٹ نہ ہونے سے بھی بدتر ہے.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson). Station bars use the
# current state from p07 (TAKT 30 s).
CURRENT = [("A", 22, None), ("B", 35, "bad"), ("C", 27, None), ("D", 20, None)]


def takt_bars(stations, note, unit, with_="example"):
    return {"type": "bars", "label": "TAKT", "value": 30, "suffix": " s", "note": note, "unit": unit,
            "with": with_, "items": [{"label": f"اسٹیشن {s}", "value": v, "tone": t, "with": with_}
                                     for s, v, t in stations]}


VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "-", "icon": "stack", "with": 0},
        {"label": "-", "icon": "box", "with": 1},
        {"label": "-", "icon": "person", "with": 2},
        {"label": "TAKT", "icon": "warning", "tone": "bad", "with": 3}],
        "then": takt_bars(CURRENT, "B", "-")},
    "p02": {"type": "icons", "items": [
        {"label": "-", "icon": "search", "with": 0},
        {"label": "-", "icon": "person", "with": 1},
        {"label": "-", "icon": "sequence", "with": 2},
        {"label": "-", "icon": "wrench", "tone": "bad", "with": 3}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "-", "sub": "-", "icon": "screw", "with": "example"},
            {"label": "-", "sub": "-", "icon": "sequence", "with": "example"}]}},
    "p03": {"type": "icons", "items": [
        {"label": "TAKT", "sub": "-", "icon": "clock", "with": 0},
        {"label": "-", "sub": "-", "icon": "sequence", "with": 1},
        {"label": "-", "sub": "-", "icon": "hand", "with": 2},
        {"label": "-", "sub": "-", "icon": "gear", "with": 3}],
        "then": {"type": "stat", "value": 30, "suffix": " s", "icon": "clock", "label": "TAKT",
                 "unit": "420 840", "with": "example"}},
    "p04": takt_bars([("A", 22, None), ("B", 35, "bad")], "B",
                     "TAKT", with_=0),
    "p05": {"type": "flow", "items": [
        {"label": "-", "icon": "pin", "with": 0},
        {"label": "-", "icon": "clock", "with": 1},
        {"label": "-", "icon": "walk", "with": 2},
        {"label": "-", "icon": "gear", "tone": "good", "with": 3}]},
    "p06": {"type": "icons", "items": [
        {"label": "-", "icon": "check", "tone": "good", "with": 0},
        {"label": "-", "icon": "shield", "with": 1},
        {"label": "-", "icon": "cross", "tone": "bad", "with": 2},
        {"label": "ECRS", "icon": "wrench", "with": 3}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "s 5", "sub": "-", "icon": "walk", "with": "example"},
            {"label": "-", "sub": "-", "icon": "tray", "with": "example"}]}},
    "p07": takt_bars(CURRENT, "B s 5", "-"),
    "p08": {"type": "icons", "items": [
        {"label": "-", "icon": "sequence", "with": 0},
        {"label": "-", "icon": "scale", "with": 1},
        {"label": "-", "icon": "clipboard", "with": 2},
        {"label": "ECRS", "icon": "person", "with": 3}],
        "then": takt_bars([("A", 22, None), ("B", 30, "good"), ("C", 27, None), ("D", 25, None)],
                          "s B D 5", "-")},
    "p09": {"type": "stat", "value": 4, "suffix": "-", "icon": "person", "label": "s s TAKT 104 30",
            "unit": "87", "with": "example"},
    "p10": {"type": "icons", "items": [
        {"label": "-", "icon": "person", "with": 0},
        {"label": "-", "icon": "gear", "with": 1},
        {"label": "-", "icon": "clock", "with": 2},
        {"label": "-", "icon": "chartDown", "with": 3}],
        "then": {"type": "compare", "before": {"label": "-", "value": 160}, "after": {"label": "-", "value": 140},
                 "unit": "-", "note": "-", "with": "example"}},
    "p11": {"type": "bars", "label": "TAKT", "value": 30, "suffix": " s", "note": "-",
            "unit": "-", "with": "example", "items": [
        {"label": "-", "value": 27, "with": "example"},
        {"label": "-", "value": 42, "tone": "bad", "with": "example"}]},
    "p12": {"type": "icons", "items": [
        {"label": "-", "icon": "test", "with": 0},
        {"label": "-", "icon": "clipboard", "with": 1},
        {"label": "UPPH", "icon": "chartUp", "with": 2},
        {"label": "-", "icon": "person", "with": 3}]},
    "p13": {"type": "compare", "before": {"label": "-", "value": 103}, "after": {"label": "-", "value": 116},
            "unit": "120", "note": "-", "with": 2},
    "p14": {"type": "icons", "items": [
        {"label": "-", "icon": "clock", "tone": "good", "with": 0},
        {"label": "-", "icon": "person", "tone": "good", "with": 1},
        {"label": "ESD", "icon": "shield", "tone": "good", "with": 2},
        {"label": "-", "icon": "cross", "tone": "bad", "with": 3}]},
    "p15": {"type": "timeline", "items": [
        {"label": "-", "sub": "1 30", "icon": "clock", "with": 0},
        {"label": "ECRS", "sub": "31–60", "icon": "sequence", "with": 1},
        {"label": "SOP", "sub": "61–90", "icon": "chartUp", "with": 2}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "Station 4 runs 33 s against a 30-second TAKT; Station 1 runs 22 s. What should you try "
                    "first?",
        "options": ["Ask station 4's operator to work faster",
                    "Move a feasible task from station 4 to station 1, or improve its method, then pilot and "
                    "re-measure",
                    "Remove a quality check at station 4",
                    "Change the TAKT to 33 seconds"],
        "correct": 1,
        "explanation": "Balancing moves feasible work or improves the method. Pushing people, dropping checks or "
                       "redefining TAKT hides the problem instead of fixing it.",
        "q_script": "فوری جانچ, اور یہ ایک صورتحال ہے. اسٹیشن چار تیس سیکنڈ کے TAKT کے مقابلے میں تینتیس "
                    "سیکنڈ لیتا ہے. اسٹیشن ایک بائیس لیتا ہے. آپ پہلے کیا آزمائیں گے? چند سیکنڈ سوچیں.",
        "a_script": "کوئی قابلِ عمل کام ڈھونڈیں جو اسٹیشن چار سے اسٹیشن ایک پر جا سکے, یا اس کا طریقہ بہتر "
                    "کریں. پھر آزمائیں اور دوبارہ ناپیں. لوگوں پر دباؤ ڈالنا یا چیک ہٹانا توازن نہیں.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "420 net minutes serve demand of 840 good units. What is the TAKT time?",
        "options": ["20 seconds per unit",
                    "30 seconds per unit",
                    "2 seconds per unit",
                    "60 seconds per unit"],
        "correct": 1,
        "explanation": "TAKT = net time ÷ demand = 420 × 60 ÷ 840 = 30 seconds per unit.",
        "q_script": "ایک اور. آپ کی لائن کے پاس چار سو بیس خالص منٹ ہیں. طلب آٹھ سو چالیس اچھے یونٹ ہے. آپ کا "
                    "TAKT ٹائم کیا ہے? سوچیں.",
        "a_script": "فی یونٹ تیس سیکنڈ. منٹوں کو سیکنڈ میں بدلیں, پھر طلب سے تقسیم کریں.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
