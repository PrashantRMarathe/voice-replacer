"""ishikawa in Urdu, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Urdu neural female voice (ur-PK-UzmaNeural).

  bash tools/build_hindi.sh ishikawa_ur --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "ik_ur"
NAME = "ishikawa_ur"
LANG = "ur"
VOICE = "ur-PK-UzmaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Urdu script for the voice. Longest first.
SPOKEN = {
    "Kaoru Ishikawa": "کاؤرو اشیکاوا",
    "Ishikawa": "اشیکاوا",
    "Pareto": "پیریٹو",
    "Jidoka": "جیدوکا",
    "Gemba": "گیمبا",
    "PFMEA": "پی ایف ایم ای اے",
    "SOP": "ایس او پی",
    "ESD": "ای ایس ڈی",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "سوئچ لائن پر پورٹ ٹیسٹ کی ناکامیاں ایک ہفتے میں چھ گنا بڑھ گئیں. پہلی میٹنگ دو گھنٹے "
    "چلی. نتیجہ ایک فیصلہ تھا. نیا ٹیسٹر خریدو. جانی پہچانی بات ہے نا? اس سبق میں آپ Ishikawa "
    "ڈایاگرام سیکھیں گے, جسے فش بون بھی کہتے ہیں. آپ دیکھیں گے کہ وجوہات کو وسیع پیمانے پر "
    "کیسے ڈھونڈیں, اور ایک روپیہ خرچ کرنے سے پہلے اصل وجوہات ثابت کریں. ہم نکھل کو دیکھیں گے, "
    "جو نیٹ ورک سوئچ لائن پر کوالٹی انجینئر ہیں."
)
OUTRO_SCRIPT = (
    "تو, تین باتیں یاد رکھیں. سر پر ایک واضح, ناپنے کے قابل اثر سے شروع کریں. سکس ایم میں "
    "وسیع تلاش کریں, بغیر الزام. اور ہر ہڈی کو اندازہ سمجھیں جب تک ثبوت اسے ثابت نہ کرے. اس "
    "ہفتے کا کام یہ ہے. کسی بار بار ہونے والے مسئلے کا فش بون بنائیں, اور وہ تین وجوہات چنیں "
    "جو آپ پہلے جانچیں گے. سبق مکمل کرنے پر شاباش. آگے آپ Jidoka سیکھیں گے."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What a Fishbone Is",
        "points": [("One problem at the head", "ایک مسئلہ سر پر"),
                   ("Possible causes on the bones", "ممکنہ وجوہات"),
                   ("A team thinking tool", "یہ ٹیم کا ٹول ہے")],
        "example": "Nikhil's problem: network switches failing the port-link test.",
        "example_cue": "نکھل کا مسئلہ",
        "script": "Ishikawa ڈایاگرام مچھلی کے ڈھانچے جیسا لگتا ہے. ایک مسئلہ سر پر ہوتا ہے. تمام ممکنہ "
                  "وجوہات ہڈیوں پر نکلتی ہیں, گروپوں میں بٹی ہوئی. یہ ٹیم کا ٹول ہے, تاکہ سب پوری تلاش ایک "
                  "صفحے پر دیکھ سکیں. یہ آپ کو پہلے خیال پر کودنے سے روکتا ہے. نکھل کا مسئلہ تھا نیٹ ورک "
                  "سوئچ جو پورٹ لنک ٹیسٹ میں فیل ہو رہے تھے. یہ ٹول کہاں سے آیا?",
    },
    {
        "key": "p02", "num": 2, "title": "Origins, and Its Limits",
        "points": [("Kaoru Ishikawa, quality pioneer", "جاپانی کوالٹی ماہر"),
                   ("One of seven basic quality tools", "سات بنیادی کوالٹی ٹولز"),
                   ("Shows possible causes, proves nothing", "کسی کو ثابت نہیں کرتا")],
        "example": "Buying a new tester was a guess. The fishbone would make it one guess among many.",
        "example_cue": "نیا ٹیسٹر خریدنا",
        "script": "اسے Kaoru Ishikawa نے مشہور کیا, جو جاپانی کوالٹی ماہر تھے. یہ سات بنیادی کوالٹی ٹولز "
                  "میں سے ایک ہے. مگر اہم بات یہ ہے. یہ ممکنہ وجوہات دکھاتا ہے, اور ان میں سے کسی کو ثابت "
                  "نہیں کرتا. ثبوت بعد میں آتا ہے, مشاہدے, پیمائش اور تجربوں سے. نیا ٹیسٹر خریدنا صرف ایک "
                  "اندازہ تھا. فش بون اسے کئی اندازوں میں سے ایک بنا دیتا. تو مچھلی دکھتی کیسی ہے?",
    },
    {
        "key": "p03", "num": 3, "title": "Anatomy of the Fish",
        "points": [("Head: the effect", "سر اثر ہے"),
                   ("Spine and major bones: cause families", "ریڑھ کی ہڈی سب کو"),
                   ("Minor bones: specific causes", "چھوٹی ہڈیوں پر")],
        "example": "Write a cause as “suspected” until it's proven.",
        "example_cue": "نکھل کا اصول",
        "script": "اسے بائیں سے دائیں پڑھیں. سر اثر ہے, وہ مسئلہ جو آپ حل کرنا چاہتے ہیں. ریڑھ کی ہڈی سب کو "
                  "اس سے جوڑتی ہے. بڑی ہڈیاں وجوہات کے گروپ ہیں, جیسے مشین یا طریقہ. چھوٹی ہڈیوں پر مخصوص "
                  "ممکنہ وجوہات ہیں, اور ان سے چھوٹی ہڈیاں مزید گہرائی میں جاتی ہیں. نکھل کا اصول سادہ تھا. "
                  "ہر وجہ مشکوک ہے, جب تک ثابت نہ ہو. سر میں کیا جاتا ہے?",
    },
    {
        "key": "p04", "num": 4, "title": "A Sharp Effect",
        "points": [("What, where, when, how much", "بتائیں کیا فیل ہو رہا ہے"),
                   ("A baseline and a denominator", "ایک بنیادی سطح شامل کریں"),
                   ("One defect mode at a time", "ایک وقت میں ایک ہی")],
        "example": "“Port-link failures on switch Line 3 rose from 5 to 32 per 1,000 this week.”",
        "example_cue": "نکھل نے ایک جملہ لکھا",
        "script": "مبہم سر, مبہم مچھلی. کوالٹی خراب ہے, اس سے کسی کو مدد نہیں ملتی. بتائیں کیا فیل ہو رہا "
                  "ہے, کہاں, کب, اور کتنا. ایک بنیادی سطح شامل کریں, اور واضح نسبت. ایک وقت میں ایک ہی نقص "
                  "رکھیں. نکھل نے ایک جملہ لکھا. سوئچ لائن تین پر پورٹ لنک ناکامیاں اس ہفتے پانچ سے بڑھ کر "
                  "بتیس فی ہزار ہو گئیں. دیکھا یہ کتنا واضح ہے?",
    },
    {
        "key": "p05", "num": 5, "title": "The 6M: People, Machine, Method",
        "points": [("People: skill, workload, handover", "لوگ میں مہارت"),
                   ("Machine: wear, settings, maintenance", "مشین میں فکسچر"),
                   ("Method: sequence, SOP, changeover", "طریقہ میں ترتیب")],
        "example": "Use the families as prompts, not rigid boxes.",
        "example_cue": "انہیں اشارے سمجھیں",
        "script": "زیادہ تر ٹیمیں چھ گروپ استعمال کرتی ہیں, جنہیں سکس ایم کہتے ہیں. لوگ میں مہارت, ٹریننگ, "
                  "کام کا بوجھ اور ہینڈ اوور آتے ہیں. مشین میں فکسچر کی گھسائی, سیٹنگز, مینٹیننس اور سافٹ "
                  "ویئر. طریقہ میں ترتیب, SOP, چینج اوور اور سیٹ اپ چیک. ہر گروپ کے لیے ٹیم سے ایک سوال "
                  "پوچھیں. کیا یہ ہمارا اثر سمجھا سکتا ہے? انہیں اشارے سمجھیں, سخت خانے نہیں. ایک وجہ دو "
                  "گروپوں کو چھو سکتی ہے. اور باقی تین ایم?",
    },
    {
        "key": "p06", "num": 6, "title": "Material, Measurement, Environment",
        "points": [("Material: supplier, lot, handling", "میٹیریل میں سپلائر"),
                   ("Measurement: gauges, test limits, false rejects", "پیمائش میں گیج"),
                   ("Environment: ESD, humidity, dust, heat", "ماحول میں")],
        "example": "Measurement is the one teams forget. Is the tester itself telling the truth?",
        "example_cue": "ٹیمیں سب سے زیادہ پیمائش",
        "script": "میٹیریل میں سپلائر کا فرق, غلط لاٹ, اور ہینڈلنگ میں نقصان. پیمائش میں گیج, ٹیسٹ حدیں, "
                  "کیلیبریشن اور غلط ریجیکٹ. ماحول میں ESD, نمی, گرد, روشنی اور گرمی. ٹیمیں سب سے زیادہ "
                  "پیمائش کو بھولتی ہیں. کیا ٹیسٹر خود سچ بتا رہا ہے? یہ سوال یاد رکھیں. گھسا ہوا ٹیسٹ "
                  "فکسچر سارا دن اچھے یونٹ فیل کر سکتا ہے. ڈرا کرنے سے پہلے, کیا جمع کریں?",
    },
    {
        "key": "p07", "num": 7, "title": "Collect Evidence First",
        "points": [("A Pareto of defect types", "نقائص کی قسموں کے"),
                   ("Split by shift, lot, station, tester", "ڈیٹا کو شفٹ"),
                   ("Compare good units with bad", "اچھے یونٹوں کا")],
        "example": "Failures clustered on two of the four test stations.",
        "example_cue": "نکھل کی پہلی تقسیم",
        "script": "کمرے میں کچھ ڈیٹا لائیں. نقائص کی قسموں کے Pareto سے شروع کریں, تاکہ سب سے بڑے پر کام "
                  "کریں. ڈیٹا کو شفٹ, لاٹ, اسٹیشن اور ٹیسٹر کے حساب سے بانٹیں. اچھے یونٹوں کا خراب یونٹوں "
                  "سے ساتھ ساتھ موازنہ کریں. نکھل کی پہلی تقسیم حیران کن تھی. زیادہ تر ناکامیاں چار میں سے "
                  "صرف دو ٹیسٹ اسٹیشنوں سے آئیں. صرف اس سے آپ کو کس پر شک ہوگا?",
    },
    {
        "key": "p08", "num": 8, "title": "Build It: Eight Steps",
        "points": [("Define the effect, gather the team", "اثر طے کریں"),
                   ("Draw the bones, brainstorm, no blame", "سر, ریڑھ اور گروپ"),
                   ("Ask why, merge, prioritize", "گہرائی کے لیے پوچھیں"),
                   ("Assign owners to test causes", "ذمہ دار مقرر کریں")],
        "example": "Nikhil's team: production, quality, test, maintenance and stores.",
        "example_cue": "نکھل کی ٹیم",
        "script": "اسے آٹھ قدموں میں بنائیں. اثر طے کریں, اور مختلف شعبوں کی ٹیم جمع کریں. سر, ریڑھ اور "
                  "گروپ بنائیں. بغیر بحث اور بغیر الزام وجوہات سوچیں. گہرائی کے لیے پوچھیں, یہ کیوں ہو سکتا "
                  "ہے. دہرائی گئی وجوہات ملائیں, اور ڈیٹا سے ترجیح دیں. ہر وجہ کو جانچنے کا ذمہ دار مقرر "
                  "کریں. نکھل کی ٹیم میں پروڈکشن, کوالٹی, ٹیسٹ, مینٹیننس اور اسٹورز تھے. اسٹورز کیوں?",
    },
    {
        "key": "p09", "num": 9, "title": "Nikhil's Fishbone",
        "points": [("Machine: press-fit height drift", "مشین میں ایک پریس فٹ"),
                   ("Measurement: worn test cables", "پیمائش میں لوپ بیک"),
                   ("Material, method, people, environment", "باقی ہڈیوں پر")],
        "example": "Twenty-three possible causes in forty minutes.",
        "example_cue": "چالیس منٹ میں",
        "script": "کیونکہ میٹیریل کے مسئلے اکثر اسٹورز سے شروع ہوتے ہیں. ٹیم کو یہ ملا. مشین میں ایک پریس "
                  "فٹ ٹول تھا جس کی اسٹاپ اونچائی کھسک سکتی تھی. پیمائش میں لوپ بیک ٹیسٹ کیبل تھیں, جو "
                  "ہزاروں بار لگائی گئیں. باقی ہڈیوں پر نئے پورٹ سپلائر کا لاٹ, غائب انگیجمنٹ چیک, عارضی "
                  "عملہ اور ESD ریکارڈ تھے. چالیس منٹ میں ان کے پاس تئیس ممکنہ وجوہات تھیں. پہلے کسے جانچیں "
                  "گے?",
    },
    {
        "key": "p10", "num": 10, "title": "Fishbone, Then Five Whys",
        "points": [("Fishbone goes wide", "فش بون چوڑائی میں جاتا ہے"),
                   ("Five whys goes deep", "فائیو وائی گہرائی میں جاتا ہے"),
                   ("Never stop at operator error", "کبھی آپریٹر کی غلطی پر نہ رکیں")],
        "example": "Why worn cables? No change limit. Why? Cables weren't in the maintenance plan.",
        "example_cue": "ٹیسٹ کیبل لیں",
        "script": "دو ٹولز ساتھ استعمال کریں. فش بون چوڑائی میں جاتا ہے, امیدوار ڈھونڈنے کے لیے. فائیو وائی "
                  "گہرائی میں جاتا ہے, ایک چنے ہوئے راستے پر. ٹیسٹ کیبل لیں. وہ گھسی کیوں تھیں? کسی نے بدلی "
                  "نہیں. کیوں? وہ کسی مینٹیننس پلان میں نہیں تھیں. اور کبھی آپریٹر کی غلطی پر نہ رکیں. "
                  "پوچھیں غلطی ممکن کس نے بنائی. مگر قائل کرنے والی کڑی بھی ثبوت نہیں. وجہ ثابت کیسے کریں?",
    },
    {
        "key": "p11", "num": 11, "title": "Prove It: The Evidence Ladder",
        "points": [("Observe it at the gemba", "Gemba پر حالت دیکھیں"),
                   ("Trace and measure", "ناکامیوں کو لاٹ"),
                   ("Experiment, then replicate", "کنٹرولڈ تجربہ کریں")],
        "example": "Votes don't count. A single good trial isn't proof either.",
        "example_cue": "ووٹ ثبوت نہیں ہوتے",
        "script": "ثبوت کی سیڑھی چڑھیں. Gemba پر حالت دیکھیں. ناکامیوں کو لاٹ, شفٹ, اسٹیشن اور آلات تک ٹریس "
                  "کریں. کیلیبریٹڈ آلات سے ناپیں. کنٹرولڈ تجربہ کریں, ایک وقت میں ایک چیز بدل کر. پھر اسے "
                  "دہرائیں, تاکہ ثابت ہو کہ اثر واقعی ختم ہوتا ہے. ووٹ ثبوت نہیں ہوتے. اور ایک اچھا تجربہ "
                  "بھی ثبوت نہیں. تو نکھل نے کیا ثابت کیا?",
    },
    {
        "key": "p12", "num": 12, "title": "Two Causes, Both Real",
        "points": [("Worn cables: false failures", "نئی کیبلوں نے غلط ناکامیاں"),
                   ("Press height drift: real failures", "پریس فٹ اسٹاپ"),
                   ("Causes can coexist", "دو وجوہات")],
        "example": "Retest with new cables: 6 of 10 'failed' switches passed. The other 4 had shallow ports.",
        "example_cue": "انہوں نے دس فیل سوئچ",
        "script": "انہوں نے دس فیل سوئچ بالکل نئی کیبلوں سے دوبارہ ٹیسٹ کیے. ان میں سے چھ پاس ہو گئے. نئی "
                  "کیبلوں نے غلط ناکامیاں فوراً کم کر دیں. باقی چار واقعی خراب تھے. ان کے پورٹ کم گہرے "
                  "بیٹھے تھے, کیونکہ پریس فٹ اسٹاپ کھسک گیا تھا. دو وجوہات, دونوں اصلی, ایک ہی وقت میں. یہ "
                  "سوچ سے زیادہ ہوتا ہے. صرف ایک ٹھیک کرنے سے آدھا مسئلہ رہ جاتا. نیا ٹیسٹر کوئی بھی ٹھیک "
                  "نہ کرتا. تو آپ کیا اقدامات کریں گے?",
    },
    {
        "key": "p13", "num": 13, "title": "Strong Corrective Actions",
        "points": [("Design it out before retraining", "وجہ کو ڈیزائن سے ختم کریں"),
                   ("Locks, interlocks, counters", "لاک, انٹر لاک"),
                   ("Update SOP, PFMEA, control plan", "پھر SOP")],
        "example": "Cable insertion counter with a change limit. Press height check and lock at every shift "
                   "start.",
        "example_cue": "نکھل کی ٹیم نے",
        "script": "یاد دہانی یا دوبارہ ٹریننگ سے پہلے, وجہ کو ڈیزائن سے ختم کریں. لاک, انٹر لاک, کاؤنٹر اور "
                  "فکسچر استعمال کریں. پھر SOP, PFMEA, کنٹرول پلان اور ٹریننگ ایک ساتھ اپ ڈیٹ کریں. نکھل کی "
                  "ٹیم نے ہر ٹیسٹ کیبل پر انسرشن کاؤنٹر لگایا, بدلنے کی حد کے ساتھ. اور پریس کی اونچائی ہر "
                  "شفٹ کے شروع میں چیک اور لاک ہوئی. آپ کیسے جانیں گے کہ یہ کام کر گیا?",
    },
    {
        "key": "p14", "num": 14, "title": "Prove It Worked",
        "points": [("Set the target before you start", "ہدف تبدیلی سے پہلے"),
                   ("A fixed window and sample size", "ایک مقررہ مدت"),
                   ("32 → 4 per 1,000, held for 30 days", "ناکامیاں بتیس فی ہزار")],
        "example": "Zero false failures from worn cables, over 30 production days.",
        "example_cue": "اور ایک بھی غلط ناکامی",
        "script": "ہدف تبدیلی سے پہلے طے کریں, نتائج دیکھنے کے بعد نہیں. ایک مقررہ مدت اور نمونے کا سائز طے "
                  "کریں. نکھل نے تیس پروڈکشن دن چنے. انہوں نے گھسی کیبل سے کاؤنٹر کو آزمایا بھی, یہ ثابت "
                  "کرنے کو کہ وہ استعمال روکتا ہے. ناکامیاں بتیس فی ہزار سے چار پر آ گئیں, اور وہیں رہیں. "
                  "اور ایک بھی غلط ناکامی گھسی کیبل سے نہیں آئی. ٹیسٹر کا بجٹ واپس دراز میں چلا گیا. کن "
                  "غلطیوں سے بچنا چاہیے?",
    },
    {
        "key": "p15", "num": 15, "title": "Mistakes and Best Practices",
        "points": [("Vague effects and mixed defects", "مبہم اثر"),
                   ("Missing functions in the room", "مینٹیننس, ٹیسٹ یا اسٹورز کو چھوڑ دینا"),
                   ("No validation after the session", "ذہن سازی کے بعد رک جانا")],
        "example": "Keep rejected causes on the chart, with the evidence that ruled them out.",
        "example_cue": "رد کی گئی وجوہات",
        "script": "کچھ غلطیوں سے بچیں. مبہم اثر, یا کئی نقائص ملے ہوئے. مینٹیننس, ٹیسٹ یا اسٹورز کو چھوڑ "
                  "دینا. سسٹم دیکھنے کے بجائے آپریٹر کی لاپرواہی لکھنا. ذہن سازی کے بعد رک جانا, بغیر ٹیسٹ "
                  "اور بغیر ذمہ دار. رد کی گئی وجوہات چارٹ پر رکھیں, اس ثبوت کے ساتھ جس نے انہیں رد کیا. آپ "
                  "کی اگلی ٹیم شکریہ کہے گی. آپ نے کون سی غلطی دیکھی ہے?",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "flow", "items": [
        {"label": "Possible causes", "icon": "search", "with": 1},
        {"label": "Cause families", "icon": "stack", "with": 1},
        {"label": "The problem", "sub": "At the head", "icon": "warning", "tone": "bad", "with": 0}]},
    "p02": {"type": "versus", "items": [
        {"label": "Proof", "sub": "Not from the fishbone", "icon": "cross", "tone": "bad", "with": 2},
        {"label": "Possible causes", "sub": "What it shows", "icon": "search", "tone": "good", "with": 2}]},
    "p03": {"type": "icons", "items": [
        {"label": "Head", "sub": "The effect", "icon": "warning", "with": 0},
        {"label": "Major bones", "sub": "Cause families", "icon": "stack", "with": 1},
        {"label": "Minor bones", "sub": "Specific causes", "icon": "search", "with": 2}]},
    "p04": {"type": "versus", "items": [
        {"label": "“Quality is bad”", "sub": "Vague", "icon": "cross", "tone": "bad", "with": 0},
        {"label": "5 → 32 per 1,000", "sub": "Line 3, port-link, this week", "icon": "check", "tone": "good", "with": "example"}]},
    "p05": {"type": "icons", "items": [
        {"label": "People", "icon": "person", "with": 0},
        {"label": "Machine", "icon": "gear", "with": 1},
        {"label": "Method", "icon": "clipboard", "with": 2}]},
    "p06": {"type": "icons", "items": [
        {"label": "Material", "icon": "box", "with": 0},
        {"label": "Measurement", "icon": "scale", "tone": "bad", "with": 1},
        {"label": "Environment", "icon": "wave", "with": 2}]},
    "p07": {"type": "bars", "label": "", "note": "Port-link failures by test station", "with": "example", "items": [
        {"label": "T1", "value": 14, "tone": "bad", "with": "example"},
        {"label": "T2", "value": 3, "with": "example"},
        {"label": "T3", "value": 12, "tone": "bad", "with": "example"},
        {"label": "T4", "value": 3, "with": "example"}]},
    "p08": {"type": "steps", "items": [
        {"label": "Define, team", "with": 0}, {"label": "Draw, brainstorm", "with": 1},
        {"label": "Why? Merge, rank", "with": 2}, {"label": "Owners test", "with": 3}]},
    "p09": {"type": "icons", "items": [
        {"label": "Machine", "sub": "Press height drift", "icon": "gear", "with": 0},
        {"label": "Measurement", "sub": "Worn test cables", "icon": "scale", "with": 1},
        {"label": "Material", "sub": "New port lot", "icon": "box", "with": 2},
        {"label": "Method", "sub": "No engagement check", "icon": "clipboard", "with": 2},
        {"label": "People", "sub": "Temporary crew", "icon": "person", "with": 2},
        {"label": "Environment", "sub": "ESD records", "icon": "wave", "with": 2}],
        "then": {"type": "stat", "value": 23, "icon": "search", "label": "possible causes in 40 minutes",
                 "unit": "every one still a guess", "with": "example"}},
    "p10": {"type": "steps", "items": [
        {"label": "Cables worn", "with": "example"},
        {"label": "Never replaced", "with": "example"},
        {"label": "Not in the maintenance plan", "with": "example"}]},
    "p11": {"type": "ladder", "top": "STRONGEST", "bottom": "WEAKEST", "items": [
        {"label": "Replicate", "icon": "check", "with": 2},
        {"label": "Experiment", "icon": "test", "with": 2},
        {"label": "Trace and measure", "icon": "scale", "with": 1},
        {"label": "Observe", "icon": "search", "with": 0}]},
    "p12": {"type": "bars", "label": "", "note": "10 failed switches retested with new cables: 6 passed, 4 had shallow ports", "with": "example", "items": [
        {"label": "False fails", "value": 6, "with": "example"},
        {"label": "Real fails", "value": 4, "tone": "bad", "with": "example"}]},
    "p13": {"type": "flow", "items": [
        {"label": "Cable insertion counter", "icon": "count", "with": "example"},
        {"label": "Press height lock", "icon": "lock", "with": "example"},
        {"label": "SOP, PFMEA, control plan", "icon": "clipboard", "tone": "good", "with": 2}]},
    "p14": {"type": "compare", "before": {"label": "Before", "value": 32}, "after": {"label": "After", "value": 4},
            "unit": "port-link failures per 1,000 switches", "note": "Held for 30 production days", "with": 2},
    "p15": {"type": "icons", "items": [
        {"label": "Vague effect", "icon": "warning", "tone": "bad", "with": 0},
        {"label": "Missing functions", "icon": "person", "tone": "bad", "with": 1},
        {"label": "No validation", "icon": "cross", "tone": "bad", "with": 2},
        {"label": "Keep rejected causes", "icon": "clipboard", "tone": "good", "with": "example"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "Which is the best effect to put at the head of a fishbone?",
        "options": ["“Quality problems on the switch line”",
                    "“Port-link failures on Line 3 rose from 5 to 32 per 1,000 this week”",
                    "“The tester is bad”"],
        "correct": 1,
        "explanation": "A good head names one defect, the place, the period and the size, with a baseline. “The "
                       "tester is bad” is already a cause.",
        "q_script": "فوری چیک. فش بون کے سر پر رکھنے کے لیے ان میں سے بہترین اثر کون سا ہے? چند سیکنڈ لیں.",
        "a_script": "دوسرا والا. اس میں ایک نقص, جگہ, مدت اور مقدار ہے. آخری والا تو پہلے ہی ایک وجہ ہے.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "After brainstorming, the team votes “operator carelessness” as the top cause. What next?",
        "options": ["Retrain the operators: the team agreed",
                    "Ask what made the error possible, and test causes with evidence",
                    "Add a warning sign at the station"],
        "correct": 1,
        "explanation": "A vote isn't evidence, and carelessness isn't a controllable cause. Ask which process "
                       "condition made the error possible, then prove it.",
        "q_script": "ایک اور, اور یہ ایک صورتحال ہے. ذہن سازی کے بعد ٹیم ووٹ دیتی ہے کہ آپریٹر کی لاپرواہی سب "
                    "سے بڑی وجہ ہے. آگے کیا ہونا چاہیے? سوچیں.",
        "a_script": "پوچھیں غلطی ممکن کس نے بنائی, اور ہر وجہ کو ثبوت سے جانچیں. ووٹ ثبوت نہیں, اور لاپرواہی "
                    "ایسی وجہ نہیں جسے آپ کنٹرول کر سکیں.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
