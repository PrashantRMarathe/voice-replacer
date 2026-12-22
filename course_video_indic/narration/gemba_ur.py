"""gemba in Urdu, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Urdu neural female voice (ur-PK-UzmaNeural).

  bash tools/build_hindi.sh gemba_ur --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "gb_ur"
NAME = "gemba_ur"
LANG = "ur"
VOICE = "ur-PK-UzmaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Urdu script for the voice. Longest first.
SPOKEN = {
    "Genbutsu": "گینبوتسو",
    "Genjitsu": "گینجتسو",
    "Hancho": "ہانچو",
    "Gemba": "گیمبا",
    "PPE": "پی پی ای",
    "ESD": "ای ایس ڈی",
    "3G": "تھری جی",
    "G": "جی",
    "A": "اے",
    "B": "بی",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "ڈیش بورڈ نے کہا کہ شفٹ B لاپروا ہے. شفٹ A کے مقابلے میں دُگنے ایئر بڈز آڈیو ٹیسٹ میں فیل "
    "ہوئے. پلان سادہ تھا. شفٹ B کو دوبارہ ٹریننگ دو. کسی نے ایک بھی فیل ایئر بڈ نہیں دیکھا "
    "تھا. جانی پہچانی بات ہے نا? اس سبق میں آپ Gemba سیکھیں گے, اور اس کے پیچھے 3G. آپ دیکھیں "
    "گے کہ اصل جگہ کیسے جائیں, اصل چیز کو جانچیں, اور اصل حقائق دیکھیں. ہم وائرلیس ایئر بڈز "
    "لائن کے پروڈکشن سپروائزر منوج کو دیکھیں گے."
)
OUTRO_SCRIPT = (
    "تو, تین باتیں یاد رکھیں. اصل جگہ جائیں, اور فیصلے سے پہلے اصل سائیکل دیکھیں. اصل چیز "
    "ہاتھ میں لیں, اور اچھی چیز سے ملائیں. اور اصل حقائق جانچیں, گنتی, وقت اور کل تعداد کے "
    "ساتھ. اس ہفتے کا کام یہ ہے. ایک بار بار ہونے والا مسئلہ لیں, اور تیس منٹ کا 3G دورہ "
    "کریں. یہ سبق مکمل کرنے پر شاباش. آگے آپ Hancho سیکھیں گے, شاپ فلور پر قیادت."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "Go and See",
        "points": [("Gemba: the real place", "Gemba کا مطلب ہے"),
                   ("Genbutsu: the real thing", "Genbutsu کا مطلب ہے"),
                   ("Genjitsu: the real facts", "Genjitsu کا مطلب ہے")],
        "example": "Manoj's rule: no decision on shift B until he'd held a failed earbud.",
        "example_cue": "منوج نے ایک اصول بنایا",
        "script": "لین کی ایک سادہ عادت ہے. فیصلے سے پہلے جا کر دیکھیں. یہ تین جاپانی الفاظ ہیں, جنہیں اکثر "
                  "3G کہتے ہیں. Gemba کا مطلب ہے اصل جگہ, جہاں کام ہوتا ہے. Genbutsu کا مطلب ہے اصل چیز, "
                  "جیسے فیل پرزہ. Genjitsu کا مطلب ہے اصل حقائق. منوج نے ایک اصول بنایا. شفٹ B کے بارے میں "
                  "کوئی فیصلہ نہیں, جب تک فیل ایئر بڈ ہاتھ میں نہ ہو. یہ اہم کیوں ہے?",
    },
    {
        "key": "p02", "num": 2, "title": "Why Reports Aren't Enough",
        "points": [("Dashboards show symptoms", "ڈیش بورڈ علامات دکھاتے ہیں"),
                   ("Reports hide the context", "رپورٹیں ترتیب"),
                   ("Facts stop the blame", "اور حقائق الزام روکتے ہیں")],
        "example": "The dashboard showed shift B's failures. It didn't show why.",
        "example_cue": "منوج کے ڈیش بورڈ",
        "script": "کیونکہ رپورٹیں کہانی کا صرف حصہ بتاتی ہیں. ڈیش بورڈ علامات دکھاتے ہیں, وجوہات نہیں. "
                  "رپورٹیں ترتیب, جگاڑ اور پس منظر چھپا لیتی ہیں. ایک پرزہ, فکسچر یا ورک اسٹیشن اکثر وہ "
                  "ثبوت دکھاتا ہے جو کوئی اسپریڈشیٹ نہیں دکھا سکتی. اور حقائق الزام روکتے ہیں, اور غلط حل "
                  "پر ضائع پیسہ بھی. منوج کے ڈیش بورڈ نے دکھایا کہ شفٹ B زیادہ فیل ہوئی. کیوں, یہ نہیں دکھا "
                  "سکا. تو آغاز کہاں سے کریں?",
    },
    {
        "key": "p03", "num": 3, "title": "3G in One View",
        "points": [("Where did it happen?", "Gemba پوچھتا ہے"),
                   ("What exactly was affected?", "Genbutsu پوچھتا ہے"),
                   ("What actually occurred?", "Genjitsu پوچھتا ہے")],
        "example": "Line 2 · audio test · left earbud · 22 of 1,100 on shift B",
        "example_cue": "منوج کے لیے",
        "script": "ہر G کو ایک سوال سمجھیں. Gemba پوچھتا ہے, یہ کہاں ہوا? لائن, اسٹیشن, مرحلہ. Genbutsu "
                  "پوچھتا ہے, بالکل کیا متاثر ہوا? یونٹ, پرزہ, ٹول. Genjitsu پوچھتا ہے, اصل میں کیا ہوا? "
                  "وقت, گنتی اور پیمائش. منوج کے لیے یہ لائن دو, آڈیو ٹیسٹ, اور بایاں ایئر بڈ تھا. گیارہ سو "
                  "میں بائیس فیل, شفٹ B پر. تو چلیں جگہ پر.",
    },
    {
        "key": "p04", "num": 4, "title": "Gemba: The Real Place",
        "points": [("Have a clear question", "ایک واضح سوال"),
                   ("Tell the area owner, wear the PPE", "ایریا کے مالک کو بتائیں"),
                   ("Watch several full cycles", "کئی پورے سائیکل دیکھیں"),
                   ("Compare with the standard", "جو دیکھیں")],
        "example": "Manoj's question: what's different at audio test on shift B?",
        "example_cue": "منوج کا سوال",
        "script": "ایک واضح سوال اور ایک ہدف پروسیس سے شروع کریں. ایریا کے مالک کو بتائیں کہ آپ آ رہے ہیں, "
                  "اور PPE اور ESD کے اصول مانیں. بغیر مداخلت کیے کئی پورے سائیکل دیکھیں. جو دیکھیں اسے "
                  "منظور شدہ معیاری کام سے ملائیں. پھر غیر جانبدار سوال پوچھیں, اور ہر فرق وقت اور جگہ کے "
                  "ساتھ لکھیں. منوج کا سوال مختصر تھا. شفٹ B پر آڈیو ٹیسٹ میں کیا مختلف ہے? وہاں آپ کا رویہ "
                  "کیسا ہو?",
    },
    {
        "key": "p05", "num": 5, "title": "Gemba Manners",
        "points": [("اچانک معائنہ نہیں", "اچانک معائنہ"),
                   ("Listen before suggesting", "پہلے سنیں"),
                   ("Never judge from one cycle", "کبھی ایک سائیکل سے فیصلہ نہ کریں")],
        "example": "Manoj stayed through a full shift B hour, and asked: “What makes this job hard?”",
        "example_cue": "منوج شفٹ B پر پورا ایک گھنٹہ رکے",
        "script": "Gemba کا دورہ اچانک معائنہ نہیں, نہ کسی کو الزام دینے کی تلاش. کچھ تجویز کرنے سے پہلے "
                  "سنیں. اہم کام میں رکاوٹ نہ ڈالیں. اور کبھی ایک سائیکل سے فیصلہ نہ کریں, کیونکہ ایک "
                  "سائیکل گمراہ کر سکتا ہے. منوج شفٹ B پر پورا ایک گھنٹہ رکے. انہوں نے ایک سوال پوچھا. آپ "
                  "کے لیے یہ کام کیا چیز مشکل بناتی ہے? جواب حیران کن تھے. مگر ہاتھ میں کیا پکڑنا چاہیے?",
    },
    {
        "key": "p06", "num": 6, "title": "Genbutsu: The Real Thing",
        "points": [("The failed unit, the part, the tool", "یعنی فیل یونٹ"),
                   ("Record model, lot, time, station", "ماڈل, لاٹ"),
                   ("Compare bad with good", "خراب یونٹ کو اچھے یونٹ کے ساتھ")],
        "example": "Failed left earbuds: dull, grainy solder on the speaker wire. Good ones: bright and "
                   "smooth.",
        "example_cue": "منوج نے فیل بائیں ایئر بڈز",
        "script": "اصل چیز ہاتھ میں لیں. یعنی فیل یونٹ, پرزہ, فکسچر یا ٹول. چھونے سے پہلے ماڈل, لاٹ, وقت "
                  "اور اسٹیشن لکھیں. ثبوت بدلے بغیر جانچیں. خراب یونٹ کو اچھے یونٹ کے ساتھ, ایک ہی روشنی "
                  "میں ملائیں. منوج نے فیل بائیں ایئر بڈز کو اچھوں سے ملایا. فیل سولڈر جوڑ مدھم اور دانے "
                  "دار لگے. اس کی وجہ کیا ہو سکتی ہے?",
    },
    {
        "key": "p07", "num": 7, "title": "Safety Comes First",
        "points": [("Never bypass an interlock", "کبھی انٹرلاک بائی پاس نہ کریں"),
                   ("Lockout before opening equipment", "پہلے لاک آؤٹ کریں"),
                   ("ESD handling for electronics", "الیکٹرانکس کو")],
        "example": "Manoj asked the technician to cool and lock out the iron before checking it.",
        "example_cue": "منوج نے ٹیکنیشن سے کہا",
        "script": "ایک اصول تجسس سے اوپر ہے. اصل چیز دیکھنے کے لیے کبھی انٹرلاک بائی پاس نہ کریں, نہ چلتا "
                  "سامان کھولیں. پہلے لاک آؤٹ کریں, اور یہ کام ماہر شخص کرے. الیکٹرانکس کو ESD تحفظ سے "
                  "پکڑیں, ورنہ جانچ کے دوران نئے نقص بن جائیں گے. منوج نے ٹیکنیشن سے کہا کہ جانچ سے پہلے "
                  "سولڈرنگ اسٹیشن ٹھنڈا اور لاک آؤٹ کریں. محفوظ ثبوت اچھا ثبوت ہے. اب حقائق کا کیا?",
    },
    {
        "key": "p08", "num": 8, "title": "Genjitsu: The Real Facts",
        "points": [("Facts, not opinions", "رائے کی جگہ حقائق"),
                   ("کل تعداد کے ساتھ گنتی", "گنتی استعمال کریں"),
                   ("A signal isn't proof", "جانچ کا اشارہ ہے")],
        "example": "Shift B: 22 of 1,100 (2.0%). Shift A: 9 of 1,050 (0.9%).",
        "example_cue": "شفٹ B میں",
        "script": "رائے کی جگہ حقائق رکھیں. ٹیسٹنگ سست ہے, یہ رائے ہے. میڈین ٹیسٹ ٹائم چھیالیس سے اکسٹھ "
                  "سیکنڈ ہو گیا, یہ حقیقت ہے. کل تعداد کے ساتھ گنتی استعمال کریں, اور قابل بھروسہ ٹائم "
                  "اسٹیمپ. شفٹ B میں گیارہ سو میں بائیس فیل تھے. شفٹ A میں تقریباً ایک ہزار میں نو. یہ فرق "
                  "جانچ کا اشارہ ہے. مگر کیا یہ ثبوت ہے کہ شفٹ B ذمہ دار ہے?",
    },
    {
        "key": "p09", "num": 9, "title": "One Connected Investigation",
        "points": [("Define and contain first", "مسئلے کو نمبروں میں بیان کریں"),
                   ("Place, thing, facts, together", "جگہ پر جائیں"),
                   ("Test causes before fixing", "پھر ممکنہ وجوہات آزمائیں")],
        "example": "Manoj held suspect earbuds from shift B before anything else.",
        "example_cue": "منوج نے پہلے",
        "script": "نہیں. تو 3G کو ایک جڑی ہوئی تحقیق کی طرح استعمال کریں, تین خانے ٹک کرنے کی طرح نہیں. "
                  "مسئلے کو نمبروں میں بیان کریں, اور پہلے گاہک کو بچائیں. پھر جگہ پر جائیں, چیز جانچیں, "
                  "اور حقائق جمع کریں, ایک ساتھ. پھر ممکنہ وجوہات آزمائیں, کچھ مستقل بدلنے سے پہلے. منوج نے "
                  "پہلے شفٹ B کے سب مشکوک ایئر بڈز روک لیے. پھر وہ اسٹیشن پر واپس گئے. جگہ نے انہیں کیا "
                  "دکھایا?",
    },
    {
        "key": "p10", "num": 10, "title": "What the Place Showed",
        "points": [("Same people, same method", "والا ہی طریقہ اپنایا"),
                   ("A different soldering tip", "سولڈرنگ ٹِپ"),
                   ("Changed on Monday night", "پیر کی رات بدلا گیا")],
        "example": "Shift B's iron had a smaller tip from the spares crib. Not the standard one.",
        "example_cue": "یہ اسپیئرز اسٹور سے آئی تھی",
        "script": "پہلے کچھ غلط نہیں لگا. شفٹ B نے شفٹ A والا ہی طریقہ اپنایا, قدم بہ قدم. پھر منوج نے "
                  "سولڈرنگ ٹِپ کو غور سے دیکھا. یہ شفٹ A کے اسٹیشن والی سے چھوٹی تھی. اسے پیر کی رات بدلا "
                  "گیا تھا. یہ اسپیئرز اسٹور سے آئی تھی, اور معیاری ٹِپ نہیں تھی. کیا چھوٹی ٹِپ کمزور جوڑ "
                  "بنا سکتی ہے? آپ کیسے پتا کریں گے?",
    },
    {
        "key": "p11", "num": 11, "title": "What the Facts Showed",
        "points": [("Failures by station and time", "منوج نے ہر فیل"),
                   ("Started right after the tip change", "بعد والی شفٹ سے شروع ہوئے"),
                   ("A controlled trial confirmed it", "پھر انجینئرنگ کی منظوری سے")],
        "example": "Trial: standard tip 1 failure in 300. Smaller tip: 7 in 300.",
        "example_cue": "معیاری ٹِپ سے",
        "script": "منوج نے ہر فیل کو اسٹیشن, وقت اور لاٹ کے حساب سے لکھا. یہ ٹِپ بدلنے کے بعد والی شفٹ سے "
                  "شروع ہوئے, اور صرف اسی ایک اسٹیشن پر. پھر انجینئرنگ کی منظوری سے ایک کنٹرول ٹرائل نے "
                  "دونوں ٹِپس آزمائیں. معیاری ٹِپ سے تین سو میں ایک ایئر بڈ فیل ہوا. چھوٹی ٹِپ سے سات فیل "
                  "ہوئے. چھوٹی ٹِپ جوڑ میں کافی حرارت نہیں ڈال پاتی تھی. تو کیا شفٹ B لاپروا تھی?",
    },
    {
        "key": "p12", "num": 12, "title": "3G Feeds Root Cause",
        "points": [("Every why backed by evidence", "ہر کیوں"),
                   ("Never end at “operator error”", "کبھی آپریٹر کی غلطی"),
                   ("Ask what made the error possible", "پوچھیں کہ پروسیس")],
        "example": "Root cause: the spares crib stocked the wrong tip, and the standard didn't name it.",
        "example_cue": "منوج کا آخری کیوں",
        "script": "نہیں. 3G آپ کے روٹ کاز ٹولز کو اصل ثبوت دیتا ہے. فائیو وائی میں, ہر کیوں کے پیچھے کچھ "
                  "دیکھا یا ناپا ہوا ہونا چاہیے. کبھی آپریٹر کی غلطی یا مزید ٹریننگ پر ختم نہ کریں. پوچھیں "
                  "کہ پروسیس کی کس حالت نے غلطی ممکن بنائی. منوج کا آخری کیوں واضح تھا. اسپیئرز اسٹور میں "
                  "غلط ٹِپ رکھی تھی, اور معیار میں ٹِپ کی قسم درج نہیں تھی. تو انہوں نے کیا بدلا?",
    },
    {
        "key": "p13", "num": 13, "title": "Fix and Verify",
        "points": [("Correct tip, named on the standard", "ٹِپ کی قسم درج تھی"),
                   ("Tip check at every shift start", "ٹِپ چیک"),
                   ("Verified over five shifts", "نتیجہ پانچ پوری شفٹوں تک جانچا")],
        "example": "Shift B: 20 per 1,000 down to 8 per 1,000, level with shift A.",
        "example_cue": "شفٹ B کے فیل",
        "script": "حل سادہ تھا. اب معیار میں ٹِپ کی قسم درج تھی, اور اسپیئرز اسٹور میں صرف صحیح ٹِپ رکھی "
                  "گئی. شفٹ کے آغاز کے معمول میں ٹِپ چیک شامل ہوا. پھر انہوں نے نتیجہ پانچ پوری شفٹوں تک "
                  "جانچا, ایک اچھے گھنٹے تک نہیں. شفٹ B کے فیل فی ہزار بیس سے گر کر آٹھ ہو گئے, شفٹ A کے "
                  "برابر. اور شفٹ B کو کبھی دوبارہ ٹریننگ کی ضرورت نہیں پڑی. آپ اسے روز کی عادت کیسے بنائیں "
                  "گے?",
    },
    {
        "key": "p14", "num": 14, "title": "The 30-Minute Gemba Walk",
        "points": [("Purpose and safety first", "پہلے حفاظت"),
                   ("Observe, then check the thing and data", "دس منٹ پروسیس دیکھیں"),
                   ("Agree containment and an owner", "روک تھام طے کریں")],
        "example": "Manoj's question at every stop: “What's the standard, and what's actually happening?”",
        "example_cue": "منوج کا پسندیدہ سوال",
        "script": "اسے معیاری کام بنائیں. تیس منٹ کے دورے میں, پہلے حفاظت, فرق اور اپنا مقصد دیکھیں. پھر "
                  "کام کی جگہ پر دس منٹ پروسیس دیکھیں. متاثرہ چیز جانچیں, اور اہم ڈیٹا دیکھیں. ٹیم سے "
                  "وجوہات پوچھیں, روک تھام طے کریں, اور تاریخ کے ساتھ ذمہ دار مقرر کریں. منوج کا پسندیدہ "
                  "سوال سادہ ہے. معیار کیا ہے, اور اصل میں کیا ہو رہا ہے? آپ کیا پوچھیں گے?",
    },
    {
        "key": "p15", "num": 15, "title": "Mistakes to Avoid",
        "points": [("Managing from the dashboard", "صرف ڈیش بورڈ سے چلانا"),
                   ("Treating one sample as the truth", "ایک نمونے کو سچ مان لینا"),
                   ("Closing after training", "ٹریننگ کے بعد مسئلہ بند کر دینا")],
        "example": "Manoj now spends his first 30 minutes of every shift at the gemba.",
        "example_cue": "منوج اب",
        "script": "چند عام غلطیوں سے بچیں. صرف ڈیش بورڈ سے چلانا. پرزہ ہاتھ میں لیے بغیر انٹرویوز پر "
                  "بھروسہ. ایک نمونے کو سچ مان لینا. تحقیق کے دوران سیٹنگز بدل کر ثبوت مٹا دینا. ٹریننگ کے "
                  "بعد مسئلہ بند کر دینا, یہ دیکھے بغیر کہ رکا یا نہیں. منوج اب ہر شفٹ کے پہلے تیس منٹ "
                  "Gemba میں گزارتے ہیں. کیا آپ بھی ایسا کر سکتے ہیں?",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Gemba", "sub": "Real place", "icon": "walk", "with": 0},
        {"label": "Genbutsu", "sub": "Real thing", "icon": "wave", "with": 1},
        {"label": "Genjitsu", "sub": "Real facts", "icon": "search", "with": 2}]},
    "p02": {"type": "versus", "items": [
        {"label": "Dashboard", "sub": "Shows symptoms", "icon": "chartUp", "with": 0},
        {"label": "The real place", "sub": "Shows causes", "icon": "walk", "tone": "good", "with": 2}]},
    "p03": {"type": "flow", "items": [
        {"label": "Where?", "sub": "Line 2, audio test", "icon": "pin", "with": 0},
        {"label": "What?", "sub": "Left earbud", "icon": "wave", "with": 1},
        {"label": "What occurred?", "sub": "22 of 1,100", "icon": "count", "with": 2}]},
    "p04": {"type": "steps", "items": [
        {"label": "Clear question", "with": 0}, {"label": "Owner, PPE, ESD", "with": 1},
        {"label": "Watch full cycles", "with": 2}, {"label": "Compare with standard", "with": 3}]},
    "p05": {"type": "versus", "items": [
        {"label": "Surprise inspection", "sub": "Hunting for blame", "icon": "cross", "tone": "bad", "with": 0},
        {"label": "Respectful visit", "sub": "“What makes this hard?”", "icon": "person", "tone": "good", "with": "example"}]},
    "p06": {"type": "versus", "items": [
        {"label": "Failed earbud", "sub": "Dull, grainy joint", "icon": "cross", "tone": "bad", "with": "example"},
        {"label": "Good earbud", "sub": "Bright, smooth joint", "icon": "check", "tone": "good", "with": "example"}]},
    "p07": {"type": "icons", "items": [
        {"label": "No bypassed interlocks", "icon": "lock", "with": 0},
        {"label": "Lockout first", "icon": "key", "with": 1},
        {"label": "ESD protection", "icon": "shield", "tone": "good", "with": 2}]},
    "p08": {"type": "bars", "label": "", "note": "Failures per 1,000 earbuds: a signal, not proof", "with": "example", "items": [
        {"label": "Shift A", "value": 9, "with": "example"},
        {"label": "Shift B", "value": 20, "tone": "bad", "with": "example"}]},
    "p09": {"type": "steps", "items": [
        {"label": "Define and contain", "with": 0},
        {"label": "Place", "with": 1}, {"label": "Thing", "with": 1}, {"label": "Facts", "with": 1},
        {"label": "Test causes", "with": 2}]},
    "p10": {"type": "versus", "items": [
        {"label": "Shift B tip", "sub": "Smaller, from the spares crib", "icon": "wrench", "tone": "bad", "with": 1},
        {"label": "Standard tip", "sub": "Shift A", "icon": "check", "tone": "good", "with": 1}]},
    "p11": {"type": "bars", "label": "", "note": "Controlled trial: failures in 300 earbuds", "with": "example", "items": [
        {"label": "Standard tip", "value": 1, "tone": "good", "with": "example"},
        {"label": "Smaller tip", "value": 7, "tone": "bad", "with": "example"}]},
    "p12": {"type": "steps", "items": [
        {"label": "Weak solder joints", "with": 0},
        {"label": "Smaller tip, too little heat", "with": 0},
        {"label": "Wrong tip in the spares crib", "with": "example"},
        {"label": "Tip type not on the standard", "with": "example"}]},
    "p13": {"type": "compare", "before": {"label": "Before", "value": 20}, "after": {"label": "After", "value": 8},
            "unit": "failures per 1,000 earbuds, shift B", "note": "Level with shift A, verified over 5 shifts", "with": "example"},
    "p14": {"type": "timeline", "items": [
        {"label": "Safety, gap, purpose", "sub": "0–5", "icon": "shield", "with": 0, "span": 5},
        {"label": "Observe", "sub": "5–15", "icon": "walk", "with": 1, "span": 10},
        {"label": "Thing and data", "sub": "15–22", "icon": "search", "with": 1, "span": 7},
        {"label": "Causes, owner", "sub": "22–30", "icon": "person", "tone": "good", "with": 2, "span": 8}]},
    "p15": {"type": "icons", "items": [
        {"label": "Dashboard only", "icon": "chartUp", "tone": "bad", "with": 0},
        {"label": "One sample", "icon": "count", "tone": "bad", "with": 1},
        {"label": "Closed after training", "icon": "clipboard", "tone": "bad", "with": 2}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "Which statement is a real fact (Genjitsu)?",
        "options": ["“Shift B is always careless.”",
                    "“The supplier caused it.”",
                    "“18 of 24 failures came from lot B.”"],
        "correct": 2,
        "explanation": "A fact has counts, a denominator and a scope you can check. The others are opinions, and "
                       "the supplier claim is still unproven.",
        "q_script": "فوری جانچ. ان میں سے کون سا بیان اصل حقیقت ہے? چند سیکنڈ لیں.",
        "a_script": "آخری والا. اس میں گنتی, کل تعداد اور دائرہ ہے جو آپ جانچ سکتے ہیں. باقی دو صرف رائے ہیں.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "The dashboard shows one shift with twice the defects. The manager wants to retrain that "
                    "shift. What first?",
        "options": ["Retrain them today: the data is clear",
                    "Go to the station, hold the failed units, and check the facts",
                    "Swap the two shifts' operators"],
        "correct": 1,
        "explanation": "A difference between shifts is a signal, not proof. Go and see: the real place, the real "
                       "thing and the real facts, before you decide on any fix.",
        "q_script": "ایک اور, اور یہ ایک صورتحال ہے. ڈیش بورڈ ایک شفٹ کے دُگنے نقص دکھاتا ہے. مینیجر اس شفٹ "
                    "کو دوبارہ ٹریننگ دینا چاہتا ہے. پہلے کیا ہونا چاہیے? سوچیے.",
        "a_script": "جا کر دیکھیں. اسٹیشن پر جائیں, فیل یونٹ ہاتھ میں لیں, اور حقائق جانچیں. شفٹوں کا فرق "
                    "اشارہ ہے, ثبوت نہیں.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
