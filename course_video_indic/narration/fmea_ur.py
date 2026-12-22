"""fmea in Urdu, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Urdu neural female voice (ur-PK-UzmaNeural).

  bash tools/build_hindi.sh fmea_ur --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "fm_ur"
NAME = "fmea_ur"
LANG = "ur"
VOICE = "ur-PK-UzmaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Urdu script for the voice. Longest first.
SPOKEN = {
    "Gemba": "گیمبا",
    "FMEA": "ایف ایم ای اے",
    "RPN": "آر پی این",
    "SOP": "ایس او پی",
    "5G": "فائیو جی",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "چھ آؤٹ ڈور ریڈیو یونٹ فیلڈ سے پانی سے بھرے واپس آئے. دو میں گیسکٹ غائب تھا. چار میں مڑا "
    "ہوا تھا. ہر ایک فائنل انسپیکشن پاس کر چکا تھا. جانی پہچانی بات ہے نا? اس سبق میں آپ FMEA "
    "سیکھیں گے, یعنی فیلیئر موڈ اینڈ ایفیکٹس اینالسس. آپ دیکھیں گے کہ خطرے گاہک تک پہنچنے سے "
    "پہلے کیسے ڈھونڈیں, اور سب سے بڑے خطرے پر پہلے عمل کریں. ہم ٹیلی کام پلانٹ کی کوالٹی "
    "انجینئر آشا کو دیکھیں گے."
)
OUTRO_SCRIPT = (
    "تو تین باتیں یاد رکھیں. ایک واضح چین بنائیں, اثر سے فیلیئر موڈ تک اور ایسی وجہ تک جسے آپ "
    "کنٹرول کر سکیں. ثبوت سے اسکور دیں, اور نمبر کو کبھی سمجھ بوجھ کی جگہ نہ لینے دیں. اور "
    "روک تھام کو ترجیح دیں, پھر دوبارہ اسکور سے پہلے ثابت کریں کہ یہ کام کرتی ہے. اس ہفتے کا "
    "آپ کا کام یہ ہے. ایک اہم مرحلہ چنیں, اور اپنی ٹیم کے ساتھ اس کی فیلیئر چین لکھیں. یہ سبق "
    "مکمل کرنے پر شاباش. اگلے سبق میں آپ Gemba سیکھیں گے, یعنی اصل جگہ."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What FMEA Is",
        "points": [("How could it fail, and why?", "یہ پوچھتا ہے کہ پروڈکٹ"),
                   ("What would the effect be?", "اثر کیا ہوگا"),
                   ("Act before it reaches the customer", "پھر آپ عمل کرتے ہیں")],
        "example": "Asha's target: the housing gasket on an outdoor 5G small cell.",
        "example_cue": "آشا کا ہدف",
        "script": "FMEA ناکامی سے پہلے سوچنے کا ٹیم طریقہ ہے. یہ پوچھتا ہے کہ پروڈکٹ یا پروسیس کیسے ناکام "
                  "ہو سکتا ہے, اور کیوں. یہ پوچھتا ہے کہ اثر کیا ہوگا, اور آج آپ کے پاس کون سے کنٹرول ہیں. "
                  "پھر آپ عمل کرتے ہیں, ناکامی گاہک تک پہنچنے سے پہلے. یہ بلٹ اِن کوالٹی ہے, انسپیکشن نہیں. "
                  "آشا کا ہدف آؤٹ ڈور 5G سمال سیل کا ہاؤسنگ گیسکٹ تھا. تو آپ کو کون سے الفاظ چاہییں?",
    },
    {
        "key": "p02", "num": 2, "title": "The Key Words",
        "points": [("Failure mode: how it fails", "فیلیئر موڈ یہ ہے"),
                   ("Effect: what the customer suffers", "اثر وہ ہے"),
                   ("Cause: why it could happen", "وجہ یہ ہے"),
                   ("Control and action", "کنٹرول وجہ کو روکتا ہے")],
        "example": "Mode: gasket twisted. Effect: water inside. Cause: no seating check.",
        "example_cue": "آشا کے لیے",
        "script": "پانچ الفاظ سیکھیں. فیلیئر موڈ یہ ہے کہ ضرورت کیسے پوری نہیں ہوتی. اثر وہ ہے جو اگلے "
                  "پروسیس یا گاہک کے ساتھ ہوتا ہے. وجہ یہ ہے کہ ایسا کیوں ہو سکتا ہے. کنٹرول وجہ کو روکتا "
                  "ہے, یا ناکامی کو پکڑتا ہے. اور ایکشن خطرہ کم کرتا ہے. آشا کے لیے موڈ مڑا ہوا گیسکٹ تھا. "
                  "اثر اندر پانی تھا. کیا آپ وجہ کا اندازہ لگا سکتے ہیں?",
    },
    {
        "key": "p03", "num": 3, "title": "Types of FMEA",
        "points": [("System and design FMEA", "سسٹم اور ڈیزائن"),
                   ("Process FMEA: manufacturing steps", "پروسیس FMEA"),
                   ("Clear start and end boundaries", "واضح حدیں طے کریں")],
        "example": "Asha's scope: from gasket pick-up to the sealed, tested housing.",
        "example_cue": "آشا کا دائرہ",
        "script": "اس کی چند قسمیں ہیں. سسٹم اور ڈیزائن FMEA پروڈکٹ اور اس کے پرزوں کے مل کر کام کرنے کو "
                  "دیکھتے ہیں. مشینری FMEA آلات کو دیکھتا ہے. پروسیس FMEA آپ کے مینوفیکچرنگ مراحل کو دیکھتا "
                  "ہے, اور زیادہ تر لین ٹیمیں یہی استعمال کرتی ہیں. واضح حدیں طے کریں, تاکہ کام قابو میں "
                  "رہے. آشا کا دائرہ گیسکٹ اٹھانے سے لے کر سیل شدہ, ٹیسٹ شدہ ہاؤسنگ تک تھا. اسے کب بنانا "
                  "چاہیے?",
    },
    {
        "key": "p04", "num": 4, "title": "When to Start or Update",
        "points": [("New product or process", "نئی پروڈکٹ"),
                   ("Any change: material, tool, layout", "ہر تبدیلی"),
                   ("After a complaint or escape", "شکایت کے بعد")],
        "example": "Asha updated hers the day the six wet radios came back.",
        "example_cue": "آشا نے اپنا",
        "script": "نئی پروڈکٹ یا نئے پروسیس کے لیے ایک شروع کریں. ہر تبدیلی کے بعد اسے اپ ڈیٹ کریں. اس میں "
                  "میٹیریل, آلات, سافٹ ویئر, ٹولنگ, لے آؤٹ یا طریقہ شامل ہے. اور شکایت کے بعد اپ ڈیٹ کریں, "
                  "یا جب پتا چلے کہ کوئی کنٹرول کام نہیں کر رہا. دو سال پرانا FMEA ایسی فیکٹری بیان کرتا ہے "
                  "جو اب موجود ہی نہیں. آشا نے اپنا اُسی دن اپ ڈیٹ کیا جب گیلے ریڈیو واپس آئے. اسے کون "
                  "بناتا ہے?",
    },
    {
        "key": "p05", "num": 5, "title": "The Team and the Inputs",
        "points": [("A cross-functional team", "پروڈکشن, انجینئرنگ"),
                   ("تجربہ کار آپریٹر", "آپریٹر شامل کریں جو اصل کام جانتے ہیں"),
                   ("Flow chart, data, work instructions", "معلومات بھی لائیں"),
                   ("Visit the gemba before scoring", "پھر کوئی اسکور دینے سے پہلے")],
        "example": "At the gemba, Asha saw two gasket sizes sharing one bin.",
        "example_cue": "Gemba میں آشا",
        "script": "پروڈکشن, انجینئرنگ, کوالٹی, مینٹیننس اور ٹیسٹ کو بلائیں. تجربہ کار آپریٹر شامل کریں جو "
                  "اصل کام جانتے ہیں. معلومات بھی لائیں. پروسیس فلو, نقص کا ڈیٹا, ورک انسٹرکشنز اور سیکھے "
                  "گئے سبق. پھر کوئی اسکور دینے سے پہلے Gemba جائیں. لکھے ہوئے طریقے کا اصل کام سے موازنہ "
                  "کریں. Gemba میں آشا نے دیکھا کہ گیسکٹ کے دو سائز ایک ہی ڈبے میں تھے. آپ کیا لکھیں گے?",
    },
    {
        "key": "p06", "num": 6, "title": "The Seven Steps",
        "points": [("Plan, structure, function", "دائرہ پلان کریں"),
                   ("Failure analysis", "ناکامیوں کا تجزیہ کریں"),
                   ("Risk analysis", "خطرے کو اسکور دیں"),
                   ("Optimize and document", "آخر میں عمل کریں")],
        "example": "Asha's team: one requirement and one failure chain at a time.",
        "example_cue": "آشا کی ٹیم",
        "script": "اس طریقے کے سات مراحل ہیں. دائرہ پلان کریں, ڈھانچہ بنائیں, اور لکھیں کہ ہر مرحلے کو کیا "
                  "حاصل کرنا ہے. پھر ناکامیوں کا تجزیہ کریں, اور خطرے کو اسکور دیں. آخر میں عمل کریں, اور "
                  "جو بدلا اسے لکھ لیں. ایک سادہ اصول میٹنگز کو قابو میں رکھتا ہے. آشا کی ٹیم ایک وقت میں "
                  "ایک ضرورت اور ایک فیلیئر چین پر کام کرتی تھی. تو اچھی ضرورت کیسی ہوتی ہے?",
    },
    {
        "key": "p07", "num": 7, "title": "Write Clear Functions",
        "points": [("An action verb plus a requirement", "ایک فعل اور"),
                   ("Measurable, not vague", "قابلِ پیمائش")],
        "example": "Weak: “Fit gasket.” Strong: “Place the correct gasket fully in the groove, with no twist "
                   "or damage.”",
        "example_cue": "ان کا موازنہ کریں",
        "script": "ہر کام کو ایک فعل اور ایسی ضرورت کے ساتھ لکھیں جو چیک ہو سکے. اسے قابلِ پیمائش بنائیں, "
                  "مبہم نہیں. صحیح جوڑیں, کسی کو کچھ نہیں بتاتا. ان کا موازنہ کریں. گیسکٹ لگائیں. یا, صحیح "
                  "گیسکٹ کو گروو میں پورا بٹھائیں, بغیر مڑے یا خراب ہوئے. دوسرا بالکل بتاتا ہے کہ یہ کیسے "
                  "ناکام ہو سکتا ہے. غائب, غلط سائز, ٹھیک نہ بیٹھا, یا مڑا ہوا. کیا آپ اپنا کوئی مرحلہ اسی "
                  "طرح لکھ سکتے ہیں?",
    },
    {
        "key": "p08", "num": 8, "title": "The Failure Chain",
        "points": [("Effect: water ingress, field failure", "اثر ہے"),
                   ("Mode: gasket missing or twisted", "فیلیئر موڈ ہے"),
                   ("Cause: something you can control", "وجہ ایسی ہونی چاہیے")],
        "example": "Cause: two gasket sizes in one bin, and no check that it's seated.",
        "example_cue": "آشا کی وجوہات",
        "script": "اب چین جوڑیں. اثر ہے پانی کا اندر جانا, اور کھمبے پر ریڈیو کا خراب ہونا. فیلیئر موڈ ہے "
                  "گیسکٹ کا غائب ہونا یا مڑنا. وجہ ایسی ہونی چاہیے جسے آپ واقعی کنٹرول کر سکیں. کبھی "
                  "لاپروائی یا انسانی غلطی نہ لکھیں. آشا کی وجوہات واضح تھیں. گیسکٹ کے دو سائز ایک ڈبے میں "
                  "تھے. اور کوئی چیک نہیں کرتا تھا کہ گیسکٹ ٹھیک بیٹھا ہے. اب آپ حل بنا سکتے ہیں. مگر کون "
                  "سا خطرہ پہلے?",
    },
    {
        "key": "p09", "num": 9, "title": "Severity, Occurrence, Detection",
        "points": [("Severity: how bad the effect is", "سیویرٹی بتاتی ہے"),
                   ("Occurrence: how often the cause happens", "آکرنس بتاتی ہے"),
                   ("Detection: how likely we catch it", "ڈیٹیکشن بتاتی ہے"),
                   ("Every score needs evidence", "ہر اسکور ڈیٹا سے")],
        "example": "Gasket risk: Severity 8, Occurrence 5, Detection 6.",
        "example_cue": "آشا کی ٹیم نے",
        "script": "آپ تین چیزوں کو اسکور دیتے ہیں, عام طور پر ایک سے دس تک. سیویرٹی بتاتی ہے کہ اثر کتنا "
                  "برا ہے. آکرنس بتاتی ہے کہ آج کی روک تھام کے ساتھ وجہ کتنی بار ہوتی ہے. ڈیٹیکشن بتاتی ہے "
                  "کہ نکلنے سے پہلے پکڑنے کا کتنا امکان ہے. یہاں دس کا مطلب ہے شاید نہیں پکڑیں گے. ہر اسکور "
                  "ڈیٹا سے ثابت کریں, احساس سے نہیں. آشا کی ٹیم نے گیسکٹ کو آٹھ, پانچ اور چھ دیے. اس کا "
                  "حاصل کیا ہے?",
    },
    {
        "key": "p10", "num": 10, "title": "رسک پرائیورٹی نمبر",
        "points": [("RPN = Severity × Occurrence × Detection", "رسک پرائیورٹی نمبر تینوں"),
                   ("8 × 5 × 6 = 240", "یہ ہوا دو سو"),
                   ("A guide, not a verdict", "مگر اسے رہنما")],
        "example": "Gasket RPN: 240, the highest on Asha's sheet.",
        "example_cue": "یہ آشا کی شیٹ",
        "script": "رسک پرائیورٹی نمبر تینوں اسکور کو آپس میں ضرب دیتا ہے. گیسکٹ کے لیے آٹھ ضرب پانچ ضرب چھ. "
                  "یہ ہوا دو سو چالیس. یہ آشا کی شیٹ پر سب سے بڑا نمبر تھا. مگر اسے رہنما سمجھیں, فیصلہ "
                  "نہیں. مختلف اسکور ایک ہی RPN دے سکتے ہیں. اور ٹیمیں حد پار کرنے کے لیے اسکور تھوڑا بدلنے "
                  "کا لالچ کر سکتی ہیں. تو ساتھ میں کیا دیکھنا چاہیے?",
    },
    {
        "key": "p11", "num": 11, "title": "Severity Comes First",
        "points": [("High severity needs action anyway", "زیادہ سیویرٹی"),
                   ("High, medium, low action priority", "اب بہت سی ٹیمیں"),
                   ("Ask: is prevention or detection weak?", "اور ہمیشہ پوچھیں")],
        "example": "A safety risk with RPN 90 can matter more than a cosmetic one at 200.",
        "example_cue": "نوے اسکور والا حفاظتی خطرہ",
        "script": "پہلے سیویرٹی دیکھیں. زیادہ سیویرٹی پر عمل ضروری ہے, چاہے اس کا RPN درمیانہ لگے. اب بہت "
                  "سی ٹیمیں ایکشن پرائیورٹی استعمال کرتی ہیں, ہائی, میڈیم یا لو. ہائی کا مطلب ہے عمل کریں, "
                  "یا باقاعدہ بتائیں کہ کیوں نہیں کر سکتے. اور ہمیشہ پوچھیں کہ کون سا کنٹرول کمزور ہے, روک "
                  "تھام یا ڈیٹیکشن. نوے اسکور والا حفاظتی خطرہ دو سو والے ظاہری خطرے سے زیادہ اہم ہو سکتا "
                  "ہے. کیا آپ متفق ہیں?",
    },
    {
        "key": "p12", "num": 12, "title": "Prevention vs Detection",
        "points": [("Prevention: stop the cause happening", "روک تھام کے کنٹرول"),
                   ("Detection: catch it before release", "ڈیٹیکشن کنٹرول"),
                   ("Automatic beats human judgment", "خودکار چیک تقریباً")],
        "example": "Asha's only control: a final visual check. Detection, and a weak one.",
        "example_cue": "آشا کا واحد کنٹرول",
        "script": "جانیں کہ آپ کے پاس کس قسم کا کنٹرول ہے. روک تھام کے کنٹرول وجہ کو ہونے سے روکتے ہیں, "
                  "جیسے کیڈ پارٹ یا ریسیپی لاک. ڈیٹیکشن کنٹرول ریلیز سے پہلے ناکامی پکڑتے ہیں, جیسے سینسر "
                  "یا ٹیسٹ. پوچھیں کہ کیا ہر ایک ہر یونٹ چیک کرتا ہے, اور کیا اسے بائی پاس کیا جا سکتا ہے. "
                  "اور خودکار چیک تقریباً ہر بار انسانی اندازے سے بہتر ہے. آشا کا واحد کنٹرول آخری بصری چیک "
                  "تھا. ڈیٹیکشن, اور وہ بھی کمزور. آپ کیا شامل کریں گے?",
    },
    {
        "key": "p13", "num": 13, "title": "Choose Strong Actions",
        "points": [("Eliminate the cause", "پہلے, ہو سکے تو"),
                   ("Prevent it: lock, key, interlock", "پھر, لاک"),
                   ("Improve detection", "پھر خودکار چیک سے ڈیٹیکشن"),
                   ("Training and checklists last", "ٹریننگ اور چیک لسٹ")],
        "example": "Asha's actions: one gasket per keyed tray, a groove fixture, a presence sensor and a "
                   "leak test.",
        "example_cue": "آشا نے ایک سائز",
        "script": "کچھ ایکشن دوسروں سے زیادہ مضبوط ہیں. پہلے, ہو سکے تو ڈیزائن سے وجہ ختم کریں. پھر, لاک, "
                  "کی یا انٹرلاک سے اسے روکیں. پھر فرق کم کریں. پھر خودکار چیک سے ڈیٹیکشن بہتر کریں. ٹریننگ "
                  "اور چیک لسٹ سب سے آخر میں, جب کچھ مضبوط ممکن نہ ہو. آشا نے ایک سائز والی کیڈ ٹرے, گروو "
                  "فکسچر, پریزنس سینسر اور لیک ٹیسٹ چنا. کیا یہ کام آیا?",
    },
    {
        "key": "p14", "num": 14, "title": "Verify, Then Rescore",
        "points": [("Prove it under real conditions", "پہلے اصل حالات میں ثابت کریں"),
                   ("Severity stays 8: same effect", "سیویرٹی آٹھ ہی رہی"),
                   ("Occurrence 5 → 2, Detection 6 → 2", "آکرنس دو پر آ گئی"),
                   ("RPN 240 → 32", "RPN دو سو چالیس سے")],
        "example": "Proof first: the sensor caught every bad sample in a 500-unit trial.",
        "example_cue": "آشا کا ثبوت",
        "script": "صرف سینسر خرید لینے پر دوبارہ اسکور نہ کریں. پہلے اصل حالات میں ثابت کریں کہ یہ کام کرتا "
                  "ہے. آشا کا ثبوت پانچ سو یونٹ کے ٹرائل سے آیا. سینسر نے ہر خراب نمونہ پکڑا. سیویرٹی آٹھ "
                  "ہی رہی, کیونکہ اندر پانی اب بھی اتنا ہی برا ہے. آکرنس دو پر آ گئی, اور ڈیٹیکشن دو پر. "
                  "RPN دو سو چالیس سے بتیس پر آ گیا. کیا اب کام ختم ہو گیا?",
    },
    {
        "key": "p15", "num": 15, "title": "Keep It Alive",
        "points": [("Update control plan, SOP, training", "کنٹرول پلان, SOP"),
                   ("Review high risks every week", "کھلے بڑے خطروں کو"),
                   ("Copy lessons to similar products", "جو سیکھا")],
        "example": "Asha's team copied the keyed tray to two other outdoor units.",
        "example_cue": "آشا کی ٹیم نے کیڈ ٹرے",
        "script": "ابھی نہیں. FMEA ایک زندہ دستاویز ہے, فائل کرنے والا فارم نہیں. کنٹرول پلان, SOP, ٹریننگ "
                  "اور آڈٹ اپ ڈیٹ کریں. کھلے بڑے خطروں کو ہر ہفتے دیکھیں, اور کسی بھی شکایت کے بعد پوری "
                  "شیٹ. جو سیکھا, ملتی جلتی پروڈکٹس پر لاگو کریں. آشا کی ٹیم نے کیڈ ٹرے دو اور آؤٹ ڈور "
                  "یونٹس پر لگائی. اور تب سے کوئی گیلا ریڈیو واپس نہیں آیا. آپ اپنا کہاں سے شروع کریں گے?",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "flow", "items": [
        {"label": "How could it fail?", "icon": "search", "with": 0},
        {"label": "What's the effect?", "icon": "warning", "with": 1},
        {"label": "Act first", "icon": "shield", "tone": "good", "with": 2}]},
    "p02": {"type": "icons", "items": [
        {"label": "Failure mode", "sub": "How it fails", "icon": "cross", "with": 0},
        {"label": "Effect", "sub": "What it causes", "icon": "warning", "with": 1},
        {"label": "Cause", "sub": "Why it happens", "icon": "search", "with": 2},
        {"label": "Control, action", "sub": "What stops it", "icon": "shield", "tone": "good", "with": 3}]},
    "p03": {"type": "icons", "items": [
        {"label": "System", "icon": "stack", "with": 0},
        {"label": "Design", "icon": "shape", "with": 0},
        {"label": "Process", "icon": "sequence", "tone": "good", "with": 1},
        {"label": "Boundaries", "icon": "pin", "with": 2}]},
    "p04": {"type": "icons", "items": [
        {"label": "New product or process", "icon": "box", "with": 0},
        {"label": "Any change", "icon": "gear", "with": 1},
        {"label": "Complaint or escape", "icon": "warning", "tone": "bad", "with": 2}]},
    "p05": {"type": "icons", "items": [
        {"label": "Cross-functional", "icon": "person", "with": 0},
        {"label": "Operators", "icon": "hand", "with": 1},
        {"label": "Data and flow", "icon": "clipboard", "with": 2},
        {"label": "Gemba first", "icon": "walk", "tone": "good", "with": 3}]},
    "p06": {"type": "steps", "items": [
        {"label": "Plan", "with": 0}, {"label": "Structure", "with": 0},
        {"label": "Function", "with": 0}, {"label": "Failure", "with": 1},
        {"label": "Risk", "with": 2}, {"label": "Optimize", "with": 3},
        {"label": "Document", "with": 3}]},
    "p07": {"type": "versus", "items": [
        {"label": "“Fit gasket”", "sub": "Vague", "icon": "cross", "tone": "bad", "with": "example"},
        {"label": "“Correct gasket, fully seated, no twist”", "sub": "Measurable", "icon": "check", "tone": "good", "with": "example"}]},
    "p08": {"type": "flow", "items": [
        {"label": "Effect", "sub": "Water ingress", "icon": "warning", "tone": "bad", "with": 0},
        {"label": "Failure mode", "sub": "Missing or twisted", "icon": "cross", "tone": "bad", "with": 1},
        {"label": "Cause", "sub": "Mixed bin, no seating check", "icon": "search", "with": "example"}]},
    "p09": {"type": "bars", "label": "", "note": "Severity · Occurrence · Detection, 1 to 10", "with": "example", "items": [
        {"label": "Sev.", "value": 8, "tone": "bad", "with": "example"},
        {"label": "Occ.", "value": 5, "with": "example"},
        {"label": "Det.", "value": 6, "with": "example"}]},
    "p10": {"type": "stat", "value": 240, "icon": "warning", "label": "RPN for the gasket",
            "unit": "8 × 5 × 6", "with": 1},
    "p11": {"type": "ladder", "top": "HIGH", "bottom": "LOW", "items": [
        {"label": "Act, or justify why not", "icon": "warning", "tone": "bad", "with": 1},
        {"label": "Review and improve", "icon": "search", "with": 1},
        {"label": "Maintain and monitor", "icon": "check", "tone": "good", "with": 1}]},
    "p12": {"type": "versus", "items": [
        {"label": "Detection", "sub": "Final visual check", "icon": "search", "with": 1},
        {"label": "Prevention", "sub": "Stop the cause", "icon": "key", "tone": "good", "with": 0}]},
    "p13": {"type": "ladder", "top": "STRONGEST", "bottom": "WEAKEST", "items": [
        {"label": "Eliminate by design", "icon": "shape", "with": 0},
        {"label": "Prevent: key, lock", "icon": "key", "with": 1},
        {"label": "Detect automatically", "icon": "sensor", "with": 2},
        {"label": "Train, checklist", "icon": "clipboard", "with": 3}]},
    "p14": {"type": "compare", "before": {"label": "Before", "value": 240}, "after": {"label": "After", "value": 32},
            "unit": "RPN for the gasket", "note": "Occurrence 5 → 2 · Detection 6 → 2", "with": 3},
    "p15": {"type": "flow", "items": [
        {"label": "Control plan, SOP", "icon": "clipboard", "with": 0},
        {"label": "Weekly risk review", "icon": "calendar", "with": 1},
        {"label": "Copy to similar units", "icon": "sequence", "tone": "good", "with": 2}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "Which is a useful FMEA cause?",
        "options": ["Operator carelessness",
                    "Two gasket sizes share one bin at the station",
                    "Water gets inside the radio"],
        "correct": 1,
        "explanation": "A useful cause is a specific condition you can control. Carelessness is blame, and water "
                       "inside is the effect.",
        "q_script": "فوری چیک. FMEA کے لیے ان میں سے کون سی وجہ مفید ہے? چند سیکنڈ لیں.",
        "a_script": "دوسری والی. یہ ایک واضح حالت ہے جسے آپ کنٹرول کر سکتے ہیں. لاپروائی صرف الزام ہے, اور "
                    "اندر پانی اثر ہے.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "After adding a sensor and a leak test, the team wants to cut Severity from 8 to 4. Is "
                    "that right?",
        "options": ["Yes: the risk is lower now",
                    "No: Severity changes only if the effect changes",
                    "Yes, if the RPN stays under 100"],
        "correct": 1,
        "explanation": "Severity rates the effect. Water inside a radio is just as bad as before. The new "
                       "controls lower Occurrence and Detection, not Severity.",
        "q_script": "ایک اور, اور یہ ایک صورتحال ہے. سینسر اور لیک ٹیسٹ لگانے کے بعد, ٹیم سیویرٹی آٹھ سے چار "
                    "کرنا چاہتی ہے. کیا یہ درست ہے? ذرا سوچیں.",
        "a_script": "نہیں. سیویرٹی اثر کو اسکور دیتی ہے, اور اندر پانی پہلے جتنا ہی برا ہے. نئے کنٹرول اس کی "
                    "جگہ آکرنس اور ڈیٹیکشن کم کرتے ہیں.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
