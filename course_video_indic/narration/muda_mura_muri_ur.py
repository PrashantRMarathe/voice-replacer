"""muda_mura_muri in Urdu, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Urdu neural female voice (ur-PK-UzmaNeural).

  bash tools/build_hindi.sh muda_mura_muri_ur --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "mm_ur"
NAME = "muda_mura_muri_ur"
LANG = "ur"
VOICE = "ur-PK-UzmaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Urdu script for the voice. Longest first.
SPOKEN = {
    "Next Inspection": "نیکسٹ انسپیکشن",
    "Poka Yoke": "پوکا یوکے",
    "TIMWOODS": "ٹم ووڈز",
    "Heijunka": "ہیجونکا",
    "Gemba": "گیمبا",
    "CCTV": "سی سی ٹی وی",
    "SMED": "ایس میڈ",
    "TAKT": "ٹیکٹ",
    "Muda": "مُودا",
    "Mura": "مُورا",
    "Muri": "مُوری",
    "TPM": "ٹی پی ایم",
    "WIP": "ڈبلیو آئی پی",
    "3M": "تھری ایم",
    "5S": "فائیو ایس",
    "M": "ایم",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "چھ بجے ہیں. شفٹ ایک گھنٹے میں ختم ہوگی, اور سنجے کی لائن چالیس کیمرے پیچھے ہے. سب جلدی "
    "میں ہیں. ٹیسٹ پر غلطیاں جمع ہو رہی ہیں. کل پھر یہی ہوگا. جانی پہچانی بات ہے نا? اس سبق "
    "میں آپ لین کے 3M سیکھیں گے, Muda, Mura اور Muri. آپ دیکھیں گے کہ ضیاع, ناہمواری اور "
    "زیادہ بوجھ ایک دوسرے کو کیسے بڑھاتے ہیں. اور ہم CCTV کیمرہ لائن کے سپروائزر سنجے کو "
    "دیکھیں گے, جو یہ چکر توڑتے ہیں."
)
OUTRO_SCRIPT = (
    "تو تین باتیں یاد رکھیں. Muda ضیاع ہے, Mura ناہمواری ہے, اور Muri زیادہ بوجھ ہے. یہ ایک "
    "دوسرے کو بڑھاتے ہیں, اس لیے انہیں ساتھ بہتر کریں. اور مقصد مستحکم بہاؤ ہے, لوگوں کا تیز "
    "کام کرنا نہیں. اس ہفتے آپ کا کام یہ ہے. ایک پروڈکٹ کو اپنی لائن میں سے گزاریں, اور ہر M "
    "کی ایک مثال پر ٹیگ لگائیں. یہ سبق مکمل کرنے پر شاباش. اگلے سبق میں آپ Next Inspection "
    "سیکھیں گے, یعنی اپنے بعد والے پراسیس کی حفاظت."
)

# One story thread: Sanjay's CCTV camera assembly line. Big work-order releases,
# WIP waves before test, walking for parts, end-of-shift rush and overtime.
# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "Meet the 3M",
        "points": [("Muda: waste — no value for the customer", "Muda ضیاع ہے"),
                   ("Mura: unevenness — load swings up and down", "Mura ناہمواری ہے"),
                   ("Muri: overburden — beyond safe capacity", "Muri زیادہ بوجھ ہے")],
        "example": "Sanjay's line, in one hour: operators wait for kits (Muda), output swings (Mura), then "
                   "everyone rushes (Muri).",
        "example_cue": "سنجے کی لائن پر",
        "script": "اصل بات یہ ہے. لین اچھے بہاؤ کے تین دشمن ڈھونڈتا ہے. Muda ضیاع ہے, یعنی وہ کام جو آپ کے "
                  "گاہک کے لیے ویلیو نہیں بڑھاتا. Mura ناہمواری ہے, یعنی بوجھ جو اوپر نیچے ہوتا رہے. Muri "
                  "زیادہ بوجھ ہے, یعنی لوگوں یا مشینوں سے اس سے زیادہ مانگنا جتنا وہ محفوظ طریقے سے دے "
                  "سکیں. سنجے کی لائن پر آپ تینوں کو ایک گھنٹے میں دیکھ سکتے ہیں. آپریٹر کٹ کا انتظار کرتے "
                  "ہیں, پیداوار اوپر نیچے ہوتی ہے, اور پھر سب جلدی کرتے ہیں. تو پہلے کس پر وار کریں?",
    },
    {
        "key": "p02", "num": 2, "title": "How the 3M Connect",
        "points": [("You can't fix them one at a time", "آپ انہیں ایک ایک کر کے"),
                   ("Mura creates Muri, Muri creates Muda", "Mura اکثر"),
                   ("Chase only the waste and it comes back", "اگر آپ صرف ضیاع")],
        "example": "Monday's huge batch (Mura) → operators and tester rushed (Muri) → defects, rework, "
                   "overtime (Muda).",
        "example_cue": "سنجے کے پلانر نے",
        "script": "حیرت کی بات یہ ہے. آپ انہیں ایک ایک کر کے ٹھیک نہیں کر سکتے. Mura اکثر Muri پیدا کرتا "
                  "ہے, اور Muri سے Muda پیدا ہوتا ہے. سنجے کے پلانر نے پیر کی صبح ایک بہت بڑا بیچ جاری کیا. "
                  "یہ Mura ہے. پورا کرنے کے لیے آپریٹروں نے جلدی کی, اور ٹیسٹر کبھی نہیں رکا. یہ Muri ہے. "
                  "پھر خرابیاں, دوبارہ کام اور اوور ٹائم آئے. یہ Muda ہے. اگر آپ صرف ضیاع کے پیچھے بھاگیں, "
                  "تو وہ فوراً لوٹ آتا ہے. تو آئیے ہر ایک کو غور سے دیکھیں, ضیاع سے شروع کر کے.",
    },
    {
        "key": "p03", "num": 3, "title": "Muda: The Value Test",
        "points": [("Does it change the product the customer needs?", "کیا یہ قدم پروڈکٹ کو"),
                   ("Is it done right the first time?", "کیا یہ پہلی بار میں"),
                   ("Would the customer pay for it?", "کیا گاہک خوشی سے"),
                   ("If not — challenge it", "اگر جواب نہیں ہے")],
        "example": "Fitting the lens adds value. Walking to fetch labels, waiting for a kit and testing "
                   "twice do not.",
        "example_cue": "سنجے کی لائن پر لینس",
        "script": "ضیاع کو کیسے پہچانیں? ایک سادہ ویلیو ٹیسٹ لگائیں. کیا یہ قدم پروڈکٹ کو اس طرح بدلتا ہے "
                  "جس کی آپ کے گاہک کو ضرورت ہے? کیا یہ پہلی بار میں صحیح ہوتا ہے? کیا گاہک خوشی سے اس کے "
                  "پیسے دے گا? اگر جواب نہیں ہے, تو اس پر سوال اٹھائیں. سنجے کی لائن پر لینس لگانا ویلیو "
                  "بڑھاتا ہے. لیبل لانے کے لیے چلنا نہیں. نہ کٹ کا انتظار, نہ کیمرے کو دو بار ٹیسٹ کرنا. "
                  "لیکن کیا آپ ہر وہ قدم ہٹا سکتے ہیں جو اس ٹیسٹ میں فیل ہو?",
    },
    {
        "key": "p04", "num": 4, "title": "Necessary vs Pure Waste",
        "points": [("Type 1: needed today — simplify it", "کچھ قدم ویلیو نہیں بڑھاتے"),
                   ("Type 2: pure waste — remove it", "دوسری قسم خالص ضیاع ہے"),
                   ("Never call a person waste", "کسی انسان کو کبھی ضیاع نہ کہیں")],
        "example": "Type 1: a required safety check. Type 2: typing the same serial into two systems.",
        "example_cue": "لازمی سیفٹی چیک",
        "script": "ہمیشہ نہیں. کچھ قدم ویلیو نہیں بڑھاتے, مگر آج بھی ان کی ضرورت ہے. لازمی سیفٹی چیک ایک "
                  "مثال ہے. یہ پہلی قسم کا ضیاع ہے. اسے آسان بنائیں, یا ایسا ڈیزائن کریں کہ اس کی ضرورت ہی "
                  "نہ رہے. دوسری قسم خالص ضیاع ہے, جیسے ایک ہی سیریل نمبر دو سسٹمز میں ٹائپ کرنا. اسے ہٹا "
                  "دیں. اور ایک اصول ہمیشہ یاد رکھیں. کسی انسان کو کبھی ضیاع نہ کہیں. ضیاع پراسیس میں ہوتا "
                  "ہے. آپ کا کام, کام کو آسان اور محفوظ بنانا ہے. تو ضیاع دکھتا کیسا ہے?",
    },
    {
        "key": "p05", "num": 5, "title": "The 8 Wastes: TIMWOODS",
        "points": [("Transport · Inventory · Motion · Waiting", "ٹرانسپورٹ, انوینٹری"),
                   ("Overproduction · Over-processing", "زیادہ پیداوار اور زیادہ پروسیسنگ"),
                   ("Defects · unused Skills", "خرابیاں, اور استعمال نہ ہونے والی مہارتیں"),
                   ("Waste walk: follow one product", "سنجے نے ویسٹ واک کی")],
        "example": "Sanjay's waste walk: 3 kit waits in 2 hours, long walks for labels, a wall of WIP before "
                   "test.",
        "example_cue": "کٹ کے لیے تین بار انتظار",
        "script": "آٹھ ضیاع ایک لفظ سے یاد رکھیں, TIMWOODS. ٹرانسپورٹ, انوینٹری, حرکت اور انتظار. زیادہ "
                  "پیداوار اور زیادہ پروسیسنگ. خرابیاں, اور استعمال نہ ہونے والی مہارتیں. سنجے نے ویسٹ واک "
                  "کی. وہ ایک کیمرے کے ساتھ کٹ بننے سے پیکنگ تک گئے, اور جو دیکھا لکھ لیا. کٹ کے لیے تین "
                  "بار انتظار, دو گھنٹوں میں. لیبلز کے لیے لمبی واک. اور ٹیسٹ کے سامنے WIP کی دیوار. آپ "
                  "اپنی لائن پر ان آٹھ میں سے کون سا پہلے ڈھونڈیں گے?",
    },
    {
        "key": "p06", "num": 6, "title": "Mura: Unevenness",
        "points": [("Big batches, then nothing", "بڑے بیچ آتے ہیں"),
                   ("میٹریل رک رک کر", "میٹریل رک رک کر آتا ہے"),
                   ("Same job, different methods", "دو آپریٹر ایک ہی کام"),
                   ("Averages hide the peaks and valleys", "اوسط ٹھیک لگتی ہے")],
        "example": "Sanjay's hourly board: 60, then 105, then 70. The average looks fine; the line doesn't.",
        "example_cue": "سنجے کا گھنٹہ وار بورڈ",
        "script": "اب Mura. یہ ڈیمانڈ, کام کے بوجھ یا بہاؤ میں ناہمواری ہے. بڑے بیچ آتے ہیں, پھر کچھ نہیں. "
                  "میٹریل رک رک کر آتا ہے. دو آپریٹر ایک ہی کام الگ الگ طریقے سے کرتے ہیں. سنجے کا گھنٹہ "
                  "وار بورڈ دیکھیں. ساٹھ, پھر ایک سو پانچ, پھر ستر. اوسط ٹھیک لگتی ہے. مگر آپ کی لائن اوسط "
                  "پر نہیں چلتی. وہ انہی اتار چڑھاؤ پر چلتی ہے. اور ہر چڑھاؤ کسی پر دباؤ ڈالتا ہے. آپ کے "
                  "خیال میں قیمت کون چکاتا ہے?",
    },
    {
        "key": "p07", "num": 7, "title": "Muri: Overburden",
        "points": [("People: lifting, reaches, alarms, too little training", "لوگوں کے لیے, بھاری"),
                   ("Machines: past rated load, skipped maintenance", "مشینوں کے لیے, مقررہ"),
                   ("Leads to fatigue, errors, breakdowns", "Muri سے تھکن")],
        "example": "An operator reaches above shoulder height 120 times an hour; the tester runs through "
                   "every break.",
        "example_cue": "سنجے کی ایک آپریٹر",
        "script": "لوگ اور مشینیں چکاتے ہیں. یہ Muri ہے, زیادہ بوجھ. لوگوں کے لیے, بھاری وزن اٹھانا, مشکل "
                  "سے ہاتھ بڑھانا, بہت زیادہ الارم, یا بہت کم ٹریننگ. مشینوں کے لیے, مقررہ لوڈ سے زیادہ "
                  "چلانا, اور پیداوار پوری کرنے کے لیے مینٹیننس چھوڑ دینا. سنجے کی ایک آپریٹر گھنٹے میں ایک "
                  "سو بیس بار کندھے سے اوپر ہاتھ بڑھاتی ہیں. اور ٹیسٹر ہر وقفے میں بھی چلتا رہتا ہے. Muri "
                  "سے تھکن, غلطیاں اور بریک ڈاؤن ہوتے ہیں. تو یہ تینوں مل کر کیسے کام کرتے ہیں?",
    },
    {
        "key": "p08", "num": 8, "title": "When All Three Collide",
        "points": [("4 hours of demand in one release", "چار گھنٹے کی ڈیمانڈ"),
                   ("Stations built ahead — WIP piled up", "پہلے اسٹیشنوں نے"),
                   ("Test became the bottleneck", "ٹیسٹ بوٹل نیک بن گیا"),
                   ("Overtime, rushing, defects, rework", "سپروائزروں نے لوگ")],
        "example": "Looked like 'low test capacity'. Really: uneven release (Mura) + rushing (Muri) + rework "
                   "(Muda).",
        "example_cue": "یہ ٹیسٹ کی گنجائش",
        "script": "پیر کو یہ ہوا. چار گھنٹے کی ڈیمانڈ ایک ہی ریلیز میں آ گئی. پہلے اسٹیشنوں نے آگے کا مال "
                  "بنا لیا, اور WIP جمع ہو گیا. ٹیسٹ بوٹل نیک بن گیا. سپروائزروں نے لوگ اور اوور ٹائم بڑھا "
                  "دیے. آپریٹروں نے جلدی کی, خرابیاں بڑھیں, اور دوبارہ کام نے ٹیسٹ پر بوجھ اور بڑھا دیا. یہ "
                  "ٹیسٹ کی گنجائش کا مسئلہ لگتا تھا. لیکن اس کہانی میں آپ تینوں M دیکھ سکتے ہیں. تو آپ اپنی "
                  "لائن پر انہیں کیسے ڈھونڈیں?",
    },
    {
        "key": "p09", "num": 9, "title": "Finding 3M at the Gemba",
        "points": [("Watch before you change anything", "کچھ بدلنے سے پہلے دیکھیں"),
                   ("Record times, waits, walks, WIP, rework", "سائیکل ٹائم, انتظار"),
                   ("Ask operators what's hard", "پھر آپریٹروں سے پوچھیں"),
                   ("Check the data before choosing a fix", "پھر حل چننے سے پہلے")],
        "example": "Sanjay tagged each finding Muda, Mura or Muri. A 20-minute kit wait got two tags: waste "
                   "and unevenness.",
        "example_cue": "سنجے نے ہر نتیجے پر",
        "script": "Gemba پر جائیں, اور کچھ بدلنے سے پہلے دیکھیں. ایک پروڈکٹ فیملی چنیں, اور اس کے ساتھ "
                  "چلیں. سائیکل ٹائم, انتظار, چلنا, WIP اور دوبارہ کام لکھیں. پھر آپریٹروں سے پوچھیں کہ کام "
                  "کو کیا مشکل, ناہموار یا غیر محفوظ بناتا ہے. وہ عموماً جانتے ہیں. سنجے نے ہر نتیجے پر "
                  "Muda, Mura یا Muri کا ٹیگ لگایا. کچھ کو دو ٹیگ ملے. کٹ کا بیس منٹ کا انتظار ضیاع بھی ہے "
                  "اور ناہمواری بھی. پھر حل چننے سے پہلے ڈیٹا چیک کریں.",
    },
    {
        "key": "p10", "num": 10, "title": "Tools to Remove Muda",
        "points": [("5S: less searching and walking", "5S تلاش"),
                   ("Standard work: the best, safest method", "اسٹینڈرڈ ورک"),
                   ("Poka Yoke: stop errors at the source", "Poka Yoke غلطی"),
                   ("SMED and TPM: changeovers, reliability", "SMED چینج اوور"),
                   ("Root cause analysis: no repeat defects", "روٹ کاز اینالیسس"),
                   ("Don't automate a waste", "ضیاع کو آٹومیٹ نہ کریں")],
        "example": "Labels and screws moved to racks at each station: walking dropped from 40 m to 8 m.",
        "example_cue": "سنجے نے لیبل",
        "script": "آئیے ضیاع ہٹانا شروع کریں. 5S تلاش اور چلنا کم کرتا ہے. اسٹینڈرڈ ورک بہترین اور محفوظ "
                  "ترین طریقہ طے کرتا ہے. Poka Yoke غلطی کو جڑ پر روکتا ہے. SMED چینج اوور کا وقت کم کرتا "
                  "ہے, اور TPM مشینوں کو قابل بھروسہ رکھتا ہے. روٹ کاز اینالیسس بار بار کی خرابیاں روکتا "
                  "ہے. سنجے نے لیبل اور پیچ ہر اسٹیشن کے ریک پر رکھ دیے. چلنا چالیس میٹر سے آٹھ رہ گیا. "
                  "لیکن ایک تنبیہ. ضیاع کو آٹومیٹ نہ کریں. آپ بس اسے تیز کر دیں گے.",
    },
    {
        "key": "p11", "num": 11, "title": "Tools to Level Mura",
        "points": [("Heijunka: level volume and mix", "Heijunka مقدار"),
                   ("TAKT links your pace to demand", "TAKT ٹائم آپ کی رفتار"),
                   ("Release every pitch, not in waves", "ہر پچ پر جاری کرتے ہیں"),
                   ("Pull and first-in, first-out lanes", "پُل سگنل")],
        "example": "TAKT = 27,000 s ÷ 450 cameras = one camera every 60 seconds.",
        "example_cue": "سنجے کی شفٹ میں",
        "script": "اب بہاؤ کو ہموار کریں. Heijunka مقدار اور مکس دونوں کو برابر کرتا ہے. TAKT ٹائم آپ کی "
                  "رفتار کو گاہک کی ڈیمانڈ سے جوڑتا ہے. سنجے کی شفٹ میں ستائیس ہزار سیکنڈ کام کا وقت ہے. "
                  "گاہک کو چار سو پچاس کیمرے چاہییں. یعنی ہر ساٹھ سیکنڈ میں ایک کیمرہ. اس لیے وہ اب کام "
                  "لہروں میں نہیں, ہر پچ پر جاری کرتے ہیں. پُل سگنل اور فرسٹ اِن فرسٹ آؤٹ لینیں اسے مستحکم "
                  "رکھتی ہیں. TAKT ایک تال ہے, چابک نہیں. تو آپ اپنے لوگوں کو کیسے بچائیں?",
    },
    {
        "key": "p12", "num": 12, "title": "Tools to Relieve Muri",
        "points": [("Balance each station to TAKT", "ہر اسٹیشن کو"),
                   ("Reaches and lifts in a safe zone", "ہاتھ بڑھانا اور وزن اٹھانا"),
                   ("Fixtures where hands hold parts", "فکسچر اور جِگ لگائیں"),
                   ("Respect machine limits and maintenance", "مشین کی حدود کا احترام کریں")],
        "example": "A fixture now holds the camera during screwing; the high bin moved down into easy reach.",
        "example_cue": "سنجے نے ایک فکسچر",
        "script": "کام کو ایسا ڈیزائن کریں کہ وہ لوگوں اور مشینوں کے مطابق ہو. ہر اسٹیشن کو اصل سائیکل ٹائم "
                  "سے TAKT کے مطابق بیلنس کریں. ہاتھ بڑھانا اور وزن اٹھانا محفوظ حد میں رکھیں. جہاں ہاتھ "
                  "پرزے پکڑے ہوں, وہاں فکسچر اور جِگ لگائیں. مشین کی حدود کا احترام کریں, اور پیداوار بچانے "
                  "کے لیے کبھی مینٹیننس نہ چھوڑیں. سنجے نے ایک فکسچر لگایا جو پیچ کسنے کے دوران کیمرہ "
                  "تھامتا ہے. اونچا ڈبہ نیچے آسان پہنچ میں آ گیا. کبھی سو فیصد استعمال کا پلان نہ بنائیں. "
                  "تو یہ سب ایک ساتھ کیسے کریں?",
    },
    {
        "key": "p13", "num": 13, "title": "An 8-Step 3M Method",
        "points": [("Define, then observe at the gemba", "مسئلہ واضح کریں"),
                   ("Classify into the three Ms", "جو دیکھیں اسے"),
                   ("Measure a baseline, find root causes", "بیس لائن ناپیں"),
                   ("Test small changes with PDCA", "چھوٹی تبدیلیاں"),
                   ("Standardize, keep auditing", "جب تبدیلی کام کرے")],
        "example": "Sanjay's baseline: hourly output swinging widely, 2.5 hours of overtime a day.",
        "example_cue": "سنجے کی بیس لائن واضح تھی",
        "script": "آٹھ قدموں کا ایک سادہ طریقہ اپنائیں. مسئلہ واضح کریں, پھر Gemba پر مشاہدہ کریں. جو "
                  "دیکھیں اسے تین M میں بانٹیں. بیس لائن ناپیں, پھر بنیادی وجوہات ڈھونڈیں. چھوٹی تبدیلیاں "
                  "پلان, ڈو, چیک, ایکٹ سے آزمائیں. جب تبدیلی کام کرے, تو اسے نیا اسٹینڈرڈ بنائیں, اور اس کا "
                  "آڈٹ جاری رکھیں. سنجے کی بیس لائن واضح تھی. گھنٹہ وار پیداوار بہت اوپر نیچے ہوتی تھی, اور "
                  "اوور ٹائم روزانہ ڈھائی گھنٹے تھا. اب ان کے نتائج دیکھتے ہیں.",
    },
    {
        "key": "p14", "num": 14, "title": "Case Study: CCTV Line",
        "points": [("Smaller, steady releases + first-in, first-out lane", "چھوٹی, مستقل ریلیز"),
                   ("Parts and labels at the point of use", "پرزے اور لیبل"),
                   ("Release matched to test capacity", "کام ٹیسٹ کی گنجائش کے مطابق"),
                   ("Hourly board, problems raised early", "اور ایک گھنٹہ وار بورڈ")],
        "example": "After 6 weeks: hourly swing almost gone, overtime close to zero, first pass yield up to "
                   "98%.",
        "example_cue": "چھ ہفتوں بعد",
        "script": "سنجے نے یہ بدلا. چھوٹی, مستقل ریلیز, اور ٹیسٹ سے پہلے فرسٹ اِن فرسٹ آؤٹ لین. پرزے اور "
                  "لیبل استعمال کی جگہ پر. کام ٹیسٹ کی گنجائش کے مطابق جاری. اور ایک گھنٹہ وار بورڈ, تاکہ "
                  "مسئلے جلدی اٹھیں, چھ بجے نہیں. چھ ہفتوں بعد, گھنٹہ وار اتار چڑھاؤ تقریباً ختم ہو گیا. "
                  "اوور ٹائم تقریباً صفر پر آ گیا. فرسٹ پاس ییلڈ اٹھانوے فیصد تک پہنچ گئی. غور کریں, انہوں "
                  "نے کسی سے تیز کام کرنے کو نہیں کہا. تو کیسے ثابت کریں کہ یہ قائم رہے گا?",
    },
    {
        "key": "p15", "num": 15, "title": "KPIs & Sustaining",
        "points": [("Flow: lead time, WIP", "بہاؤ کے لیے"),
                   ("Mura: hourly output range", "Mura کے لیے"),
                   ("Quality: FPY, rework", "کوالٹی کے لیے"),
                   ("Muri: overtime, ergonomic risk", "Muri کے لیے")],
        "example": "Units per hour up, but quality down and overtime up? You've only moved the loss.",
        "example_cue": "اگر فی گھنٹہ یونٹ",
        "script": "صرف پیداوار نہیں, تینوں M کو ناپیں. بہاؤ کے لیے, لیڈ ٹائم اور WIP ٹریک کریں. Mura کے "
                  "لیے, صرف اوسط نہیں, گھنٹہ وار پیداوار کی رینج دیکھیں. کوالٹی کے لیے, فرسٹ پاس ییلڈ اور "
                  "دوبارہ کام ٹریک کریں. Muri کے لیے, اوور ٹائم اور ارگونومک خطرات دیکھیں. اور کبھی صرف ایک "
                  "نمبر کے پیچھے نہ بھاگیں. اگر فی گھنٹہ یونٹ بڑھیں, مگر کوالٹی گرے اور اوور ٹائم چڑھے, تو "
                  "آپ نے صرف نقصان کی جگہ بدلی ہے. ہر ہفتے Gemba پر اس کا جائزہ لیتے رہیں.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Muda", "sub": "Waste: waiting for kits", "icon": "trash", "tone": "bad"},
        {"label": "Mura", "sub": "Unevenness: output swings", "icon": "wave", "tone": "bad"},
        {"label": "Muri", "sub": "Overburden: everyone rushes", "icon": "weight", "tone": "bad"}]},
    "p02": {"type": "flow", "items": [
        {"label": "Mura", "sub": "A huge Monday batch", "icon": "wave", "tone": "bad", "with": 1},
        {"label": "Muri", "sub": "Rushing; the tester never rests", "icon": "weight", "tone": "bad", "with": "example"},
        {"label": "Muda", "sub": "Defects, rework, overtime", "icon": "trash", "tone": "bad", "with": "example"}]},
    "p03": {"type": "versus", "items": [
        {"label": "Walking for labels", "sub": "No value (nor waiting, testing twice)", "icon": "walk", "with": "example"},
        {"label": "Fitting the lens", "sub": "Adds value", "icon": "camera", "with": "example"}]},
    "p04": {"type": "icons", "items": [
        {"label": "Type 1: simplify", "sub": "A required safety check", "icon": "shield"},
        {"label": "Type 2: remove", "sub": "One serial typed twice", "icon": "cross", "tone": "bad"},
        {"label": "People are never waste", "sub": "Waste lives in the process", "icon": "person", "tone": "good"}]},
    "p05": {"type": "steps", "items": [
        {"label": "Transport", "sub": "T", "with": 0}, {"label": "Inventory", "sub": "I", "with": 0},
        {"label": "Motion", "sub": "M", "with": 0}, {"label": "Waiting", "sub": "W", "with": 0},
        {"label": "Overproduction", "sub": "O", "with": 1}, {"label": "Over-processing", "sub": "O", "with": 1},
        {"label": "Defects", "sub": "D", "with": 2}, {"label": "Unused skills", "sub": "S", "with": 2}]},
    "p06": {"type": "bars", "label": "Average", "note": "looks fine, hides the swings", "unit": "Sanjay's hourly board: cameras per hour", "items": [
        {"label": "Hour 1", "value": 60, "with": "example"},
        {"label": "Hour 2", "value": 105, "tone": "bad", "with": "example"},
        {"label": "Hour 3", "value": 70, "with": "example"}]},
    "p07": {"type": "icons", "items": [
        {"label": "People", "sub": "Lifting, reaches, alarms", "icon": "person", "tone": "bad", "with": 0},
        {"label": "Machines", "sub": "Past rated load", "icon": "gear", "tone": "bad", "with": 1}],
        "then": {"type": "stat", "value": 120, "icon": "hand", "label": "reaches above shoulder height",
                 "unit": "every hour, for one operator", "with": "example"}},
    "p08": {"type": "flow", "items": [
        {"label": "4 hours of demand at once", "icon": "wave", "tone": "bad"},
        {"label": "WIP piles up", "icon": "stack", "tone": "bad"},
        {"label": "Test becomes the bottleneck", "icon": "test", "tone": "bad"},
        {"label": "Overtime, rushing, rework", "icon": "clock", "tone": "bad"}]},
    "p09": {"type": "icons", "items": [
        {"label": "Watch first", "icon": "search"}, {"label": "Record it", "icon": "clipboard"},
        {"label": "Ask operators", "icon": "person"}, {"label": "Check the data", "icon": "chartUp"}]},
    "p10": {"type": "icons", "items": [
        {"label": "5S", "icon": "tray", "with": 0}, {"label": "Standard work", "icon": "clipboard", "with": 1},
        {"label": "Poka Yoke", "icon": "key", "with": 2}, {"label": "SMED + TPM", "icon": "wrench", "with": 3},
        {"label": "Root cause", "icon": "search", "with": 4}],
        "then": {"type": "compare", "before": {"label": "Before", "value": 40}, "after": {"label": "After", "value": 8},
                 "suffix": " m", "unit": "walking per camera", "note": "80% less walking", "with": "example"}},
    "p11": {"type": "icons", "items": [
        {"label": "Heijunka", "sub": "Level volume and mix", "icon": "sequence", "with": 0},
        {"label": "TAKT", "sub": "Pace set by demand", "icon": "clock", "with": 1}],
        "then": {"type": "stat", "value": 60, "suffix": " s", "icon": "camera", "label": "one camera every 60 seconds",
                 "unit": "27,000 s of work time ÷ 450 cameras", "with": "example"}},
    "p12": {"type": "icons", "items": [
        {"label": "Balance to TAKT", "icon": "scale"}, {"label": "Safe reach zone", "icon": "person"},
        {"label": "Fixtures and jigs", "icon": "wrench"}, {"label": "Machine limits", "icon": "gear"}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Hands hold the camera", "sub": "High bin above the shoulder", "icon": "hand"},
            {"label": "A fixture holds it", "sub": "Bin moved into easy reach", "icon": "wrench"}]}},
    "p13": {"type": "steps", "items": [
        {"label": "Define", "with": 0}, {"label": "Observe", "with": 0}, {"label": "Classify 3M", "with": 1},
        {"label": "Measure", "with": 2}, {"label": "Find causes", "with": 2}, {"label": "Test (PDCA)", "with": 3},
        {"label": "Standardize", "with": 4}, {"label": "Audit", "with": 4}]},
    "p14": {"type": "flow", "items": [
        {"label": "Small, steady releases", "icon": "sequence", "tone": "good"},
        {"label": "Parts at point of use", "icon": "tray", "tone": "good"},
        {"label": "Release = test capacity", "icon": "test", "tone": "good"},
        {"label": "Hourly board", "icon": "chartUp", "tone": "good"}],
        "then": {"type": "stat", "value": 98, "suffix": "%", "icon": "check", "label": "first pass yield after 6 weeks",
                 "unit": "Overtime close to zero. Nobody worked faster.", "with": "example"}},
    "p15": {"type": "icons", "items": [
        {"label": "Flow", "sub": "Lead time, WIP", "icon": "clock"},
        {"label": "Mura", "sub": "Hourly range", "icon": "wave"},
        {"label": "Quality", "sub": "FPY, rework", "icon": "check"},
        {"label": "Muri", "sub": "Overtime, ergonomics", "icon": "weight"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p07",
        "question": "Hourly output on a line reads 60, 105, 70, 110. Which M does this show most clearly?",
        "options": ["Muda — waste", "Mura — unevenness", "Muri — overburden"],
        "correct": 1,
        "explanation": "Output swinging hour to hour is Mura: unevenness in load and flow. Left alone, it "
                       "usually creates Muri (rushing) and then Muda (defects, overtime).",
        "q_script": "فوری جانچ. ایک لائن کی گھنٹہ وار پیداوار ساٹھ اور ایک سو دس کے درمیان اوپر نیچے ہوتی "
                    "رہتی ہے. یہ سب سے واضح کون سا M دکھاتی ہے? چند سیکنڈ سوچیں.",
        "a_script": "یہ Mura ہے, ناہمواری. بوجھ ہر گھنٹے بدلتا ہے. اگر چھوڑ دیا جائے, تو یہ عموماً جلدبازی "
                    "پیدا کرتا ہے, اور پھر ضیاع.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "A supervisor hits the daily plan by adding two hours of overtime every day. What should "
                    "the team do FIRST?",
        "options": ["Ask operators to work faster", "Add more overtime to build a buffer",
                    "Observe the flow and find the Mura and Muri behind the shortfall",
                    "Buy another tester"],
        "correct": 2,
        "explanation": "Overtime hides the problem. Go to the gemba and find the unevenness and overburden "
                       "causing the loss, then level and rebalance. Speed-ups, buffers or new machines just move "
                       "the loss.",
        "q_script": "ایک اور, اور یہ ایک صورتحال ہے. ایک سپروائزر ہر دن دو گھنٹے اوور ٹائم لگا کر پلان پورا "
                    "کرتا ہے. ٹیم کو پہلے کیا کرنا چاہیے? ذرا سوچیں.",
        "a_script": "پہلے جا کر بہاؤ کا مشاہدہ کریں. کمی کے پیچھے ناہمواری اور زیادہ بوجھ ڈھونڈیں, پھر لیول "
                    "اور دوبارہ بیلنس کریں. اوور ٹائم صرف مسئلہ چھپاتا ہے.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
