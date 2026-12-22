"""skill_matrix in Urdu, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Urdu neural female voice (ur-PK-UzmaNeural).

  bash tools/build_hindi.sh skill_matrix_ur --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "sk_ur"
NAME = "skill_matrix_ur"
LANG = "ur"
VOICE = "ur-PK-UzmaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Urdu script for the voice. Longest first.
SPOKEN = {
    "Skill Training Matrix": "اسکل ٹریننگ میٹرکس",
    "One Point Lesson": "ون پوائنٹ لیسن",
    "Dojo": "ڈوجو",
    "TAKT": "ٹیکٹ",
    "SOP": "ایس او پی",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "پیر کی صبح. بالا بیمار ہو کر چھٹی پر ہیں. صرف وہی لینز فوکس سیٹ کر سکتے ہیں. دس بجے تک "
    "پورا کیمرا سیل رک چکا ہے. جانی پہچانی بات ہے نا? اس سبق میں آپ Skill Training Matrix "
    "سیکھیں گے. آپ دیکھیں گے کہ کون واقعی کون سا کام کر سکتا ہے, کمی کہاں ہے, اور اسے کیسے "
    "پورا کریں. ہم سیل لیڈر وکرم کو دیکھیں گے, جو اپنی ٹیم کے لیے ایک میٹرکس بناتے ہیں."
)
OUTRO_SCRIPT = (
    "تو, تین باتیں یاد رکھیں. اسکل میٹرکس ثابت شدہ صلاحیت دکھاتا ہے, حاضری نہیں. ہر اہم کام "
    "کے لیے, ہر شفٹ پر, اہل بیک اپ گنیں. اور اسے زندہ رکھیں, ہر ریٹنگ کے پیچھے ثبوت کے ساتھ. "
    "اس ہفتے کا کام یہ ہے. اپنے تین سب سے اہم اسٹیشن لکھیں, اور ہر ایک کے اہل لوگ گنیں. سبق "
    "مکمل کرنے پر شاباش. اگلے سبق میں آپ TAKT ٹائم سیکھیں گے, آپ کی لائن کی دھڑکن."
)

# One story thread: Vikram's network-camera cell. Operators Asha, Bala, Chitra,
# Deepa; skills ESD, PCB assembly, lens focus, test, packing; L0-L4, L3 = qualified.
# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What a Skill Matrix Is",
        "points": [("Who can do which job, and how well", "کون کون سا کام کر سکتا ہے"),
                   ("The proven level for each person", "یہ ہر شخص کا ہر آپریشن پر ثابت شدہ لیول"),
                   ("The gaps", "اور یہ کمیاں بھی دکھاتا ہے"),
                   ("Not an attendance sheet", "یہ حاضری شیٹ نہیں")],
        "example": "Vikram's cell: board assembly, lens focus, test and packing — with approved backups for "
                   "each.",
        "example_cue": "وکرم کے سیل میں",
        "script": "بنیادی بات یہ ہے. Skill Training Matrix ایک نظر آنے والا ریکارڈ ہے کہ کون کون سا کام کر "
                  "سکتا ہے, اور کتنا اچھا. یہ ہر شخص کا ہر آپریشن پر ثابت شدہ لیول دکھاتا ہے. اور یہ کمیاں "
                  "بھی دکھاتا ہے. یہ حاضری شیٹ نہیں, نہ کورسز کی فہرست. وکرم کے سیل میں بورڈ اسمبلی, لینز "
                  "فوکس, ٹیسٹ اور پیکنگ ہیں. ان کا میٹرکس ہر ایک کے منظور شدہ بیک اپ دکھاتا ہے. آپ کی لائن "
                  "پر یہ اتنا اہم کیوں ہے?",
    },
    {
        "key": "p02", "num": 2, "title": "Why It Matters",
        "points": [("Plan staffing, cover absences, balance", "سپروائزر اس سے"),
                   ("Confirm competence on critical steps", "کوالٹی اس سے"),
                   ("A clear path to grow", "اور لوگ آگے بڑھنے")],
        "example": "Skilled at feeder setup ≠ authorized to release a program. Two different skills.",
        "example_cue": "ایک ٹیکنیشن فیڈر سیٹ اپ میں ماہر",
        "script": "کیونکہ یہ لوگوں کو نتائج سے جوڑتا ہے. سپروائزر اس سے اسٹافنگ پلان کرتے ہیں, غیر حاضری "
                  "پوری کرتے ہیں, اور لائن بیلنس کرتے ہیں. کوالٹی اس سے تصدیق کرتی ہے کہ اہم مراحل پر کون "
                  "اہل ہے. اور لوگ آگے بڑھنے کا واضح راستہ دیکھتے ہیں. ایک باریک نکتہ. ایک ٹیکنیشن فیڈر سیٹ "
                  "اپ میں ماہر ہو سکتا ہے, مگر پروگرام ریلیز کرنے کا مجاز نہ ہو. یہ دو الگ مہارتیں ہیں. کون "
                  "سے تین اسٹیشن سب سے زیادہ متاثر ہوں گے اگر ان کا اکلوتا ماہر غیر حاضر ہو?",
    },
    {
        "key": "p03", "num": 3, "title": "Matrix Structure",
        "points": [("Rows: people", "لوگ قطاروں میں"),
                   ("Columns: skills", "مہارتیں کالموں میں"),
                   ("Each cell: level + last assessed", "ہر خانہ"),
                   ("Each skill linked to its SOP", "ہر مہارت اپنے"),
                   ("Don't lump tasks into one skill", "مختلف کاموں کو کبھی ایک مہارت میں نہ ملائیں")],
        "example": "Production keeps it current; trainers assess; Quality validates the critical skills.",
        "example_cue": "پروڈکشن میٹرکس کو",
        "script": "ترتیب سادہ ہے. لوگ قطاروں میں. مہارتیں کالموں میں. ہر خانہ اس شخص کا لیول دکھاتا ہے, اور "
                  "آخری جانچ کب ہوئی. ہر مہارت اپنے SOP سے جڑی ہے, اور دکھاتی ہے کہ کتنی اہم ہے. پروڈکشن "
                  "میٹرکس کو اپ ٹو ڈیٹ رکھتی ہے. ٹرینر جانچتے ہیں, اور کوالٹی اہم مہارتوں کی تصدیق کرتی ہے. "
                  "اور ایک اصول. چارٹ کو بھرا دکھانے کے لیے مختلف کاموں کو کبھی ایک مہارت میں نہ ملائیں. تو "
                  "لیولز کا مطلب کیا ہے?",
    },
    {
        "key": "p04", "num": 4, "title": "Proficiency Levels L0–L4",
        "points": [("L0 not trained", "لیول صفر کا مطلب"),
                   ("L1 understands safety and sequence", "لیول ایک کا مطلب"),
                   ("L2 works under supervision", "لیول دو کا مطلب"),
                   ("L3 qualified to work alone", "لیول تین کا مطلب"),
                   ("L4 trains others, troubleshoots", "لیول چار کا مطلب")],
        "example": "A level isn't a permit: machine and safety authorization are recorded separately.",
        "example_cue": "مگر لیول کوئی اجازت نامہ نہیں",
        "script": "پانچ لیول کا پیمانہ استعمال کریں. لیول صفر کا مطلب ہے تربیت نہیں ہوئی. لیول ایک کا مطلب "
                  "ہے آپ حفاظت, ترتیب اور بڑے خطرات سمجھتے ہیں. لیول دو کا مطلب ہے آپ نگرانی میں کر سکتے "
                  "ہیں. لیول تین کا مطلب ہے آپ سائیکل ٹائم اور کوالٹی کی حدود میں, اکیلے کام کے اہل ہیں. "
                  "لیول چار کا مطلب ہے آپ دوسروں کو سکھا اور خرابی ڈھونڈ سکتے ہیں. مگر لیول کوئی اجازت نامہ "
                  "نہیں. مشین اور سیفٹی کی اجازت الگ درج ہوتی ہے. کون سی مہارتیں پہلے آتی ہیں?",
    },
    {
        "key": "p05", "num": 5, "title": "Find the Critical Skills",
        "points": [("Map every step and its SOP", "ہر قدم لکھیں"),
                   ("Flag safety, quality, customer impact", "پھر وہ مہارتیں نشان زد کریں"),
                   ("Rate impact, difficulty, backups", "اثر, مہارت سیکھنے کی مشکل"),
                   ("Minimum qualified headcount per shift", "فی شفٹ کم از کم اہل افراد")],
        "example": "Vikram's cell: lens focus and firmware flashing rank highest; carton handling ranks "
                   "lower.",
        "example_cue": "وکرم کے سیل میں",
        "script": "اپنے پروسیس میپ سے شروع کریں. ہر قدم لکھیں, اور وہ SOP جو اسے چلاتا ہے. پھر وہ مہارتیں "
                  "نشان زد کریں جہاں غلطی حفاظت, کوالٹی یا گاہک پر اثر ڈالے. اثر, مہارت سیکھنے کی مشکل, اور "
                  "بیک اپ کی تعداد کو ریٹ کریں. وکرم کے سیل میں لینز فوکس اور فرم ویئر فلیشنگ سب سے اوپر "
                  "ہیں. وہاں غلط سیٹنگ گاہک تک پہنچتی ہے. کارٹن ہینڈلنگ نیچے ہے. ہر اہم مہارت کے لیے, فی "
                  "شفٹ کم از کم اہل افراد کی تعداد طے کریں.",
    },
    {
        "key": "p06", "num": 6, "title": "Assessing Real Skill",
        "points": [("Brief theory check", "تھیوری مختصر چیک کریں"),
                   ("Watch real cycles + one abnormal situation", "کئی اصل سائیکل دیکھیں"),
                   ("Record date, assessor, results", "تاریخ, جانچنے والا")],
        "example": "A test operator passed the theory but kept missing failed serial scans — she stays at "
                   "level two.",
        "example_cue": "وکرم کی ایک ٹیسٹ آپریٹر",
        "script": "اب, آپ کیسے جانیں کہ کوئی واقعی لیول تین پر ہے? آپ جانچتے ہیں کہ وہ اصل میں کیا کر سکتا "
                  "ہے. تھیوری مختصر چیک کریں, پھر عملی کام دیکھیں. کئی اصل سائیکل دیکھیں, اور کم از کم ایک "
                  "غیر معمولی صورتحال. تاریخ, جانچنے والا اور نتائج درج کریں. وکرم کی ایک ٹیسٹ آپریٹر نے "
                  "تھیوری آسانی سے پاس کی. مگر وہ فیل سیریل اسکین بار بار چھوڑ دیتی تھیں. اس لیے وہ فی "
                  "الحال لیول دو پر رہیں گی. دوبارہ جانچ کب کریں?",
    },
    {
        "key": "p07", "num": 7, "title": "Training Needs & Gaps",
        "points": [("Reassess after absence or changes", "لمبی غیر حاضری, پروسیس میں تبدیلی"),
                   ("Need = required level − proven level", "ضرورت وہ فرق ہے"),
                   ("Count qualified people vs positions", "اپنے اہل لوگوں کو"),
                   ("Find single points of failure", "واحد ناکامی کے نقطے")],
        "example": "Vikram's shift needs 4 qualified firmware operators and has 2: a gap of 2.",
        "example_cue": "وکرم کی شفٹ کو",
        "script": "لمبی غیر حاضری, پروسیس میں تبدیلی یا بار بار نقائص کے بعد دوبارہ جانچیں. پھر اپنی تربیتی "
                  "ضروریات نکالیں. ضرورت وہ فرق ہے جو مطلوبہ لیول اور ثابت شدہ لیول کے بیچ ہے. اپنے اہل "
                  "لوگوں کو ان پوزیشنز سے گنیں جو آپ کو بھرنی ہیں. وکرم کی شفٹ کو چار اہل فرم ویئر آپریٹر "
                  "چاہییں. ان کے پاس دو ہیں. یعنی دو کی کمی. واحد ناکامی کے نقطے غور سے ڈھونڈیں, جیسے لینز "
                  "فوکس پر بالا. یہ کمی کیسے پوری کریں?",
    },
    {
        "key": "p08", "num": 8, "title": "Training Methods",
        "points": [("Structured on-the-job training", "منظم آن دی جاب ٹریننگ"),
                   ("Independent assessor checks the result", "ایک آزاد جانچنے والا"),
                   ("Dojo: safe practice off the line", "Dojo لائن سے ہٹ کر"),
                   ("One Point Lessons for key points", "One Point Lesson ایک ایک اہم نکتہ")],
        "example": "Vikram's packing Dojo uses wrong labels and missing accessories on purpose.",
        "example_cue": "وکرم کے پیکنگ",
        "script": "اپنے لوگوں کو منظم آن دی جاب ٹریننگ سے سکھائیں. ٹرینر تیاری کرتا ہے, معیاری رفتار سے کر "
                  "کے دکھاتا ہے, پھر سیکھنے والا فیڈبیک کے ساتھ مشق کرتا ہے. ایک آزاد جانچنے والا نتیجہ چیک "
                  "کرتا ہے. Dojo لائن سے ہٹ کر تربیت کی جگہ ہے, جہاں لوگ محفوظ طریقے سے مشق کر سکیں. وکرم "
                  "کے پیکنگ Dojo میں جان بوجھ کر غلط لیبل اور غائب لوازمات رکھے جاتے ہیں. One Point Lesson "
                  "ایک ایک اہم نکتہ پکا کرتے ہیں. اور یاد رکھیں, صرف عام قدم نہیں, مسائل پر ردعمل بھی "
                  "سکھائیں.",
    },
    {
        "key": "p09", "num": 9, "title": "The 90-Day Training Plan",
        "points": [("Days 1–30: map, define levels, assess", "پہلے تیس دنوں میں"),
                   ("Days 31–60: train the critical gaps", "اگلے تیس میں"),
                   ("Days 61–90: certify backups, scale up", "آخری تیس میں")],
        "example": "Vikram's first priority: get a second lens focus expert qualified.",
        "example_cue": "وکرم کی پہلی ترجیح",
        "script": "ہر تربیتی منصوبے کو ذمہ دار, تاریخیں اور واضح نتیجہ چاہیے. یہ رہا نوّے دن کا ورژن. پہلے "
                  "تیس دنوں میں, مہارتوں کا نقشہ بنائیں, لیول طے کریں, اور جانچیں کہ آپ کہاں ہیں. اگلے تیس "
                  "میں, اہم کمیوں کی تربیت دیں, اور لیول تین پر جانے والوں کی تصدیق کریں. آخری تیس میں, بیک "
                  "اپ سرٹیفائی کریں اور بڑھائیں. وکرم کی پہلی ترجیح واضح تھی. لینز فوکس کا دوسرا ماہر اہل "
                  "بنانا. آپ کی کیا ہوگی?",
    },
    {
        "key": "p10", "num": 10, "title": "Matrix KPIs",
        "points": [("کوالیفیکیشن کوریج", "کوالیفیکیشن کوریج پوچھتی ہے"),
                   ("اسکل اٹینمنٹ", "اسکل اٹینمنٹ ان منصوبہ بند"),
                   ("کراس ٹریننگ ریٹ", "کراس ٹریننگ ریٹ ان لوگوں"),
                   ("ختم شدہ کوالیفیکیشنز", "ختم شدہ کوالیفیکیشنز گنیں")],
        "example": "18 of 24 critical positions covered = 75%. Calculate it per shift.",
        "example_cue": "وکرم کی چوبیس میں سے اٹھارہ",
        "script": "تربیت کے گھنٹے نہیں, اپنی اصل مضبوطی ناپیں. کوالیفیکیشن کوریج پوچھتی ہے کہ کتنی ضروری "
                  "پوزیشنز پر اہل شخص ہے. اسکل اٹینمنٹ ان منصوبہ بند اپ گریڈز کو ٹریک کرتی ہے جن کی تصدیق "
                  "ہو چکی. کراس ٹریننگ ریٹ ان لوگوں کو گنتی ہے جو دو یا زیادہ کاموں پر اہل ہیں. اور ختم شدہ "
                  "کوالیفیکیشنز گنیں. وکرم کی چوبیس میں سے اٹھارہ اہم پوزیشنز کور ہیں. یعنی پچھتر فیصد. اسے "
                  "فی شفٹ نکالیں, کیونکہ ایک شخص ایک ساتھ دو اسٹیشن نہیں سنبھال سکتا.",
    },
    {
        "key": "p11", "num": 11, "title": "Worked Example: Vikram's Cell",
        "points": [("Asha: board assembly L4", "آشا بورڈ اسمبلی پر لیول چار"),
                   ("Chitra now joins Bala: lens focus L3", "چترا اب لینز فوکس"),
                   ("Chitra, Deepa: test L3+", "چترا اور دیپا"),
                   ("Next priority: another focus backup", "تو اگلی تربیتی ترجیح")],
        "example": "Focus + test at once: Bala on focus, Deepa on test. Chitra can't do both.",
        "example_cue": "تو ایک ہی وقت میں",
        "script": "یہ ہے نوّے دن بعد وکرم کا میٹرکس. آشا بورڈ اسمبلی پر لیول چار ہیں. چترا اب لینز فوکس پر "
                  "بالا کے ساتھ لیول تین پر ہیں. چترا اور دیپا ٹیسٹ پر اہل ہیں. تو ایک ہی وقت میں فوکس اور "
                  "ٹیسٹ کون سنبھالے? فوکس پر بالا, اور ٹیسٹ پر دیپا. چترا ایک ساتھ دونوں نہیں کر سکتیں. اگر "
                  "بالا غیر حاضر ہوں, تو چترا کو فوکس پر جانا ہوگا. تو اگلی تربیتی ترجیح کیا ہے? لینز فوکس "
                  "کا ایک اور بیک اپ.",
    },
    {
        "key": "p12", "num": 12, "title": "Link to Quality & Safety",
        "points": [("Level + authorization + SOP training", "تبھی کام کرے جب تین چیزیں"),
                   ("Each skill tied to its SOP revision", "ہر مہارت کو"),
                   ("Process change → reassess", "جب پروسیس بدلے"),
                   ("Training never replaces process design", "تربیت اچھے پروسیس ڈیزائن")],
        "example": "Vikram's firmware technician was L3 on the old recipe — the new one changed critical "
                   "steps, so he was reassessed.",
        "example_cue": "وکرم کا فرم ویئر ٹیکنیشن",
        "script": "اسکل میٹرکس کوالٹی کا تحفظ ہے. کوئی اہم قدم پر اکیلے تبھی کام کرے جب تین چیزیں تازہ ہوں. "
                  "اس کا لیول, اس کی اجازت, اور اس کی SOP ٹریننگ. ہر مہارت کو اس کے SOP ریویژن سے جوڑیں. جب "
                  "پروسیس بدلے, دوبارہ جانچیں. وکرم کا فرم ویئر ٹیکنیشن پرانی ریسپی پر لیول تین تھا. نئی "
                  "میں اہم قدم بدل گئے, اس لیے اس کی دوبارہ جانچ ہوئی. اور یاد رکھیں, تربیت اچھے پروسیس "
                  "ڈیزائن کی جگہ کبھی نہیں لیتی. کیا سافٹ ویئر مدد کر سکتا ہے?",
    },
    {
        "key": "p13", "num": 13, "title": "Digital Matrix & Visual Board",
        "points": [("Unique codes for people and skills", "منفرد کوڈ رکھیں"),
                   ("Audit trail of every change", "ہر تبدیلی کا آڈٹ ٹریل رکھیں"),
                   ("Reminders for expiring qualifications", "ریمائنڈر لگائیں"),
                   ("No self-approval of critical skills", "کسی کو اپنی اہم مہارت خود منظور")],
        "example": "Vikram's dashboard warns him when an authorization is about to expire.",
        "example_cue": "وکرم کا ڈیش بورڈ",
        "script": "ہاں, اگر ڈیٹا قابل بھروسہ ہو. ڈیجیٹل میٹرکس جانچ, SOP ریویژن اور شفٹ پلان جوڑتا ہے. "
                  "لوگوں اور مہارتوں کے لیے منفرد کوڈ رکھیں, اور ہر تبدیلی کا آڈٹ ٹریل رکھیں. ختم ہوتی "
                  "کوالیفیکیشنز کے ریمائنڈر لگائیں. کسی کو اپنی اہم مہارت خود منظور نہ کرنے دیں. وکرم کا "
                  "ڈیش بورڈ انہیں خبردار کرتا ہے جب کوئی اجازت ختم ہونے والی ہو. اور ایک آڈٹ سوال. کیا آپ "
                  "کسی بھی لیول تین ریٹنگ کے پیچھے ثبوت دکھا سکتے ہیں?",
    },
    {
        "key": "p14", "num": 14, "title": "Governance & Review",
        "points": [("Daily: qualified staffing at start-up", "ہر دن"),
                   ("Weekly: gaps, cross-training, overdue", "ہر ہفتے"),
                   ("Monthly: coverage, people leaving", "ہر مہینے"),
                   ("Quarterly: assessor consistency", "ہر سہ ماہی")],
        "example": "Seniority and attendance don't equal qualification.",
        "example_cue": "سینیارٹی اور حاضری",
        "script": "باقاعدہ جائزے سے میٹرکس کو زندہ رکھیں. ہر دن, دیکھیں کہ اسٹارٹ اپ پر اہم اسٹیشنز پر اہل "
                  "لوگ ہیں. ہر ہفتے, کمیاں, کراس ٹریننگ اور رکی ہوئی جانچیں دیکھیں. ہر مہینے, کوریج اور "
                  "لوگوں کے چھوڑ جانے کا خطرہ دیکھیں. ہر سہ ماہی, دیکھیں کہ جانچنے والے یکساں ریٹ کرتے ہیں. "
                  "اور لیول تب بدلیں جب صلاحیت واقعی بدلے, کیلنڈر پر نہیں. سینیارٹی اور حاضری اہلیت کے "
                  "برابر نہیں. اپنا بنانے کے لیے تیار ہیں?",
    },
    {
        "key": "p15", "num": 15, "title": "Templates & Audit",
        "points": [("Matrix: skill, SOP rev, level, expiry", "میٹرکس میں ہر شخص"),
                   ("Assessment form: theory, cycles, safety", "جانچ فارم"),
                   ("A training plan for each gap", "ہر کمی کا"),
                   ("Audit cells against real work", "پھر آڈٹ کریں")],
        "example": "Another supervisor should see who is qualified today, at a glance.",
        "example_cue": "کوئی دوسرا سپروائزر",
        "script": "اپنے میٹرکس کے لیے کنٹرولڈ ٹیمپلیٹ استعمال کریں. میٹرکس میں ہر شخص, مہارت, SOP ریویژن, "
                  "لیول, جانچ کی تاریخ اور میعاد ہوتی ہے. جانچ فارم تھیوری, دیکھے گئے سائیکل, سیفٹی چیک اور "
                  "نتیجہ درج کرتا ہے. ہر کمی کا تربیتی منصوبہ بنتا ہے. پھر آڈٹ کریں. چند خانے چنیں, اور "
                  "ثبوت کو فلور پر اصل کام سے ملائیں. کوئی دوسرا سپروائزر ایک نظر میں دیکھ لے کہ آج کون اہل "
                  "ہے. یہ زندہ کنٹرول سسٹم ہے, سجاوٹ نہیں.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Who does which job", "icon": "person"}, {"label": "Proven level", "icon": "check"},
        {"label": "The gaps", "icon": "warning", "tone": "bad"},
        {"label": "Not attendance", "icon": "cross", "tone": "bad"}]},
    "p02": {"type": "icons", "items": [
        {"label": "Staffing, absences", "icon": "calendar"},
        {"label": "Competence on critical steps", "icon": "shield"},
        {"label": "A path to grow", "icon": "chartUp", "tone": "good"}]},
    "p03": {"type": "matrix", "cols": ["Lens", "Fasten", "Test", "Pack"], "note": "Illustration: each cell is a proven level", "items": [
        {"label": "Person A", "cells": [3, 4, 2, None], "with": 0},
        {"label": "Person B", "cells": [1, 3, 3, 2], "with": 1},
        {"label": "Person C", "cells": [None, 2, 4, 3], "with": 2}]},
    "p04": {"type": "steps", "items": [
        {"label": "Not trained", "sub": "L0"}, {"label": "Understands", "sub": "L1"},
        {"label": "Supervised", "sub": "L2"}, {"label": "Works alone", "sub": "L3"},
        {"label": "Trains others", "sub": "L4"}]},
    "p05": {"type": "flow", "items": [
        {"label": "Map every step + SOP", "icon": "clipboard"},
        {"label": "Flag safety, quality, customer", "icon": "warning"},
        {"label": "Rate impact, difficulty, backups", "icon": "scale"},
        {"label": "Minimum qualified per shift", "icon": "person", "tone": "good"}],
        "then": {"type": "icons", "with": "example", "items": [
            {"label": "Lens focus", "sub": "Highest risk", "icon": "camera", "tone": "bad", "with": "example"},
            {"label": "Firmware flashing", "sub": "Highest risk", "icon": "chip", "tone": "bad", "with": "example"},
            {"label": "Carton handling", "sub": "Lower", "icon": "box", "with": "example"}]}},
    "p06": {"type": "icons", "items": [
        {"label": "Brief theory check", "icon": "clipboard", "with": 0},
        {"label": "Real cycles + one abnormal", "icon": "search", "with": 1},
        {"label": "Date, assessor, result", "icon": "calendar", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Theory: passed", "icon": "clipboard", "tone": "good", "with": "example"},
            {"label": "Real work: missed failed scans", "icon": "search", "tone": "bad", "with": "example"},
            {"label": "She stays at level 2", "icon": "person", "with": "example"}]}},
    "p07": {"type": "icons", "items": [
        {"label": "Reassess after changes", "icon": "sequence", "with": 0},
        {"label": "Need = required − proven", "icon": "count", "with": 1}],
        "then": {"type": "bars", "label": "", "note": "A gap of 2", "unit": "qualified firmware operators per shift", "with": "example", "items": [
            {"label": "Needed", "value": 4, "with": "example"},
            {"label": "Have", "value": 2, "tone": "bad", "with": "example"}]}},
    "p08": {"type": "icons", "items": [
        {"label": "On-the-job training", "icon": "person"}, {"label": "Independent assessor", "icon": "shield"},
        {"label": "Dojo", "sub": "Safe practice off the line", "icon": "tray"}, {"label": "One Point Lesson", "icon": "clipboard"}]},
    "p09": {"type": "timeline", "items": [
        {"label": "Map skills, define levels, assess", "sub": "Days 1–30", "icon": "clipboard"},
        {"label": "Train the critical gaps", "sub": "31–60", "icon": "person"},
        {"label": "Certify backups, scale up", "sub": "61–90", "icon": "check"}]},
    "p10": {"type": "icons", "items": [
        {"label": "Qualification coverage", "icon": "count"}, {"label": "Skill attainment", "icon": "chartUp"},
        {"label": "Cross-training rate", "icon": "sequence"}, {"label": "Expired qualifications", "icon": "clock", "tone": "bad"}],
        "then": {"type": "stat", "value": 75, "suffix": "%", "icon": "person", "label": "of critical positions covered",
                 "unit": "18 of 24: calculate it per shift", "with": "example"}},
    "p11": {"type": "matrix", "cols": ["Board", "Focus", "Test"], "note": "After 90 days. Focus + test at once: Bala and Deepa. Next: another focus backup.", "items": [
        {"label": "Asha", "cells": [4, None, None], "with": 0},
        {"label": "Bala", "cells": [None, 3, None], "with": 1},
        {"label": "Chitra", "cells": [None, 3, 3], "with": 1},
        {"label": "Deepa", "cells": [None, None, 3], "with": 2}]},
    "p12": {"type": "icons", "items": [
        {"label": "Level", "icon": "person", "with": 0}, {"label": "Authorization", "icon": "key", "with": 0},
        {"label": "SOP training", "icon": "clipboard", "with": 0},
        {"label": "Process change: reassess", "icon": "sequence", "with": 2}]},
    "p13": {"type": "icons", "items": [
        {"label": "Unique codes", "icon": "barcode"}, {"label": "Audit trail", "icon": "sequence"},
        {"label": "Expiry reminders", "icon": "clock"}, {"label": "No self-approval", "icon": "cross", "tone": "bad"}]},
    "p14": {"type": "timeline", "items": [
        {"label": "Qualified staffing at start-up", "sub": "Daily", "icon": "person"},
        {"label": "Gaps, cross-training, overdue", "sub": "Weekly", "icon": "calendar"},
        {"label": "Coverage, people leaving", "sub": "Monthly", "icon": "chartUp"},
        {"label": "Assessor consistency", "sub": "Quarterly", "icon": "scale"}]},
    "p15": {"type": "doc", "items": [
        {"label": "Skill matrix · Cell 2 · Rev C", "icon": "label", "with": 0},
        {"label": "Skill · SOP rev · level · expiry", "icon": "clipboard", "with": 0},
        {"label": "Assessment: theory, cycles, safety", "icon": "test", "with": 1},
        {"label": "A training plan for each gap", "icon": "calendar", "with": 2},
        {"label": "Audited against real work", "icon": "search", "with": 3}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p07",
        "question": "An operator has finished the training course but hasn't been assessed yet. Can they be "
                    "counted as L3?",
        "options": ["Yes — the course is complete", "No — L3 needs demonstrated, assessed performance",
                    "Yes, if they've worked there a long time"],
        "correct": 1,
        "explanation": "Attendance and seniority aren't competence. Level 3 means independent performance proven "
                       "by an assessment with evidence.",
        "q_script": "فوری چیک. ایک آپریٹر نے ٹریننگ کورس مکمل کر لیا, مگر ابھی جانچ نہیں ہوئی. کیا اسے لیول "
                    "تین گنا جا سکتا ہے? چند سیکنڈ سوچیں.",
        "a_script": "نہیں. لیول تین کے لیے جانچی اور ثابت شدہ کارکردگی چاہیے. کورس میں شرکت اہل ہونے جیسی "
                    "نہیں.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "Only one person on the shift is qualified on lens focus, and output depends on it. What "
                    "should the cell leader do FIRST?",
        "options": ["Train everyone on every skill", "Qualify a backup for lens focus as the top priority",
                    "Ask the expert never to take leave", "Train low-risk skills first because they're quicker"],
        "correct": 1,
        "explanation": "A single-point dependency on a critical skill is the biggest risk. Prioritize qualifying "
                       "a backup there, then widen cross-training.",
        "q_script": "ایک اور, اور یہ ایک صورتحال ہے. شفٹ پر صرف ایک شخص لینز فوکس پر اہل ہے, اور پورا سیل اسی "
                    "پر چلتا ہے. سیل لیڈر پہلے کیا کرے? ذرا سوچیں.",
        "a_script": "پہلے لینز فوکس پر ایک بیک اپ اہل بنائیں. اہم مہارت پر واحد ناکامی کا نقطہ سب سے بڑا خطرہ "
                    "ہے. پھر کراس ٹریننگ بڑھائیں.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
