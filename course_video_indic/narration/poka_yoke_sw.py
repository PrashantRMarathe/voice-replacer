"""poka_yoke in Swahili, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Swahili neural female voice (sw-KE-ZuriNeural).

  bash tools/build_hindi.sh poka_yoke_sw --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "pk_sw"
NAME = "poka_yoke_sw"
LANG = "sw"
VOICE = "sw-KE-ZuriNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Swahili script for the voice. Longest first.
SPOKEN = {
    "Shigeo Shingo": "Shigeo Shingo",
    "Poka Yokes": "Poka Yoke",
    "Poka Yoke": "Poka Yoke",
    "Pareto": "Pareto",
    "QRQC": "kyuu aa kyuu sii",
    "FMEA": "efu emu ii ei",
    "NVR": "eni vii aa",
    "MES": "emu ii esi",
    "SOP": "esi ou pii",
    "PPM": "pii pii emu",
    "SMT": "esi emu tii",
    "BOM": "bii ou emu",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Virekodi kumi na nane vya video vilisafirishwa bila skrubu moja. Mwendeshaji alikuwa "
    "stadi na makini. Ni binadamu tu. Umewahi kuona hili? Katika somo hili, utajifunza Poka "
    "Yoke, yaani kuzuia makosa. Utaona jinsi ya kubuni mchakato ambapo hatua mbaya "
    "haiwezekani, au inanaswa papo hapo. Tutamfuata Divya, mhandisi wa mchakato kwenye laini "
    "ya kuunganisha NVR, anapoondoa utegemezi wa kumbukumbu katika ubora."
)
OUTRO_SCRIPT = (
    "Basi, mambo matatu ya kukumbuka. Makosa yanatabirika, kwa hiyo yaondoe kwa ubunifu. "
    "Pendelea kuzuia kuliko kugundua, na kugundua kuliko onyo. Na jaribu kila kifaa kwa "
    "sampuli mbaya, ili ujue bado kinafanya kazi. Hili ndilo jukumu lako wiki hii. Tafuta "
    "ukaguzi mmoja kwenye laini yako unaotegemea kumbukumbu, na chora Poka Yoke yake. Hongera "
    "kwa kumaliza somo hili. Ijayo, utajifunza QRQC, udhibiti wa ubora kwa mwitikio wa "
    "haraka."
)

# Each page: title, 2-5 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Poka Yoke Is",
        "points": [("Japanese for mistake-proofing", "Poka Yoke ni neno la Kijapani"),
                   ("Don't rely on memory", "Usitegemee mtu"),
                   ("Wrong action impossible, or seen instantly", "Buni mchakato ili")],
        "example": "Divya replaced a 'check orientation' sticker with a keyed connector. A sticker warns. A "
                   "key prevents.",
        "example_cue": "Laini ya Divya ilikuwa na stika",
        "script": "Hili ndilo wazo kuu. Poka Yoke ni neno la Kijapani la kuzuia makosa. Usitegemee mtu "
                  "akumbuke kufanya jambo sahihi. Buni mchakato ili hatua mbaya isiweze kutokea, au "
                  "ionekane papo hapo. Laini ya Divya ilikuwa na stika iliyosema, kagua mwelekeo wa "
                  "kiunganishi. Aliibadilisha kwa kiunganishi chenye ufunguo kinachoingia upande mmoja tu. "
                  "Stika inaonya. Ufunguo unazuia. Basi wazo hili lilitoka wapi?",
    },
    {
        "key": "p02", "num": 2, "title": "Error vs Defect",
        "points": [("From the Toyota Production System", "Poka Yoke ilikua"),
                   ("Error: the wrong action", "Kosa ni hatua mbaya"),
                   ("Defect: the bad product that follows", "Kasoro ni bidhaa mbaya"),
                   ("Stop the error before it's a defect", "Unazuia kosa")],
        "example": "End-of-line inspection finds problems after the labor and parts are spent.",
        "example_cue": "Ukaguzi wa mwisho wa laini hugundua",
        "script": "Poka Yoke ilikua ndani ya Mfumo wa Uzalishaji wa Toyota, kupitia mhandisi Shigeo Shingo. "
                  "Ufahamu wake mkuu ulikuwa rahisi. Kosa na kasoro ni vitu tofauti. Kosa ni hatua mbaya, "
                  "kama kugeuza kiunganishi. Kasoro ni bidhaa mbaya inayofuata. Unazuia kosa kabla halijawa "
                  "kasoro. Ukaguzi wa mwisho wa laini hugundua matatizo baada ya kutumia nguvukazi na "
                  "vipuri. Kwa nini usubiri muda wote huo?",
    },
    {
        "key": "p03", "num": 3, "title": "The Control Hierarchy",
        "points": [("1 Eliminate: asymmetric locating pins", "Bora zaidi, ondoa"),
                   ("2 Prevent: barcode interlock", "Kisha, zuia"),
                   ("3 Detect and stop: missing-screw sensor", "Halafu gundua na simamisha"),
                   ("4 Warn: an alarm", "Dhaifu zaidi"),
                   ("5 Inspect later — weakest", "Dhaifu kabisa, kagua baadaye")],
        "example": "Choose controls by how reliably they stop errors — not by how easy they are to install.",
        "example_cue": "Chagua udhibiti kwa jinsi unavyozuia",
        "script": "Si udhibiti wote ulio sawa. Huu ndio mpangilio wa nguvu. Bora zaidi, ondoa nafasi ya "
                  "kosa, kwa pini za kuelekeza zisizolingana. Kisha, zuia hatua mbaya, kama kufuli ya "
                  "barcode. Halafu gundua na simamisha, kama sensa inayoona skrubu iliyokosekana. Dhaifu "
                  "zaidi, kengele ya onyo. Dhaifu kabisa, kagua baadaye. Chagua udhibiti kwa jinsi "
                  "unavyozuia makosa kwa uhakika, si kwa urahisi wa kuufunga. Ukaguzi wako leo uko ngazi "
                  "gani?",
    },
    {
        "key": "p04", "num": 4, "title": "Engineering Rules",
        "points": [("A positive pass signal, not 'no alarm'", "Kwanza, tafuta"),
                   ("Fail safe on power or sensor loss", "Pili, udhibiti lazima ubaki salama ukishindwa"),
                   ("Bypass: rare, logged, time-limited", "Tatu, ukwepaji wowote"),
                   ("Test it with wrong conditions", "Nne, usidai kamwe")],
        "example": "Divya pulled the sensor cable during a trial. The fixture stayed locked.",
        "example_cue": "Divya alichomoa kebo ya sensa",
        "script": "Fuata kanuni nne za uhandisi. Kwanza, tafuta ishara chanya ya kupita, si tu kukosekana "
                  "kwa kengele. Pili, udhibiti lazima ubaki salama ukishindwa. Umeme au sensa ikipotea, "
                  "unasimama. Tatu, ukwepaji wowote uwe nadra, urekodiwe na uwe na kikomo cha muda. Nne, "
                  "usidai kamwe kinafanya kazi kabla ya kukijaribu kwa hali mbaya. Divya alichomoa kebo ya "
                  "sensa wakati wa jaribio. Fixture ilibaki imefungwa. Basi kuna aina gani za Poka Yoke?",
    },
    {
        "key": "p05", "num": 5, "title": "Three Methods",
        "points": [("Contact: shape, size, position", "Mbinu ya mguso"),
                   ("Fixed value: the right count", "Mbinu ya thamani isiyobadilika"),
                   ("Motion step: the right sequence", "Mbinu ya hatua za mwendo")],
        "example": "Orientation problem → contact. Missing part → fixed value. Scan, program, test, label in "
                   "order → motion step.",
        "example_cue": "Una tatizo la mwelekeo",
        "script": "Kuna mbinu tatu kuu. Mbinu ya mguso hutumia umbo, ukubwa au nafasi kutofautisha sahihi "
                  "na kosa. Kiota kisicholingana ni mfano. Mbinu ya thamani isiyobadilika hukagua idadi, "
                  "kama kihesabu kinachohitaji skrubu zote sita. Mbinu ya hatua za mwendo hukagua mfuatano. "
                  "Skani, weka programu, jaribu, kisha weka lebo, kwa mpangilio huo. Kila moja inaweza "
                  "kuzuia au kugundua. Una tatizo la mwelekeo? Tumia mguso. Kipuri kimekosekana? Tumia "
                  "thamani isiyobadilika.",
    },
    {
        "key": "p06", "num": 6, "title": "Human Error Is Predictable",
        "points": [("Human errors are predictable", "Makosa ya binadamu yanatabirika"),
                   ("Skip, wrong part, reversed, out of order", "Watu huruka hatua"),
                   ("Ask what made it possible, not who", "Basi uliza nini")],
        "example": "Wrong firmware → similar recipe names → model chosen by hand → MES scan not linked to "
                   "the programmer.",
        "example_cue": "Divya alifuatilia firmware mbaya",
        "script": "Makosa ya binadamu yanatabirika, hivyo yachukulie kama hatari za mfumo. Watu huruka "
                  "hatua, huchukua kipuri kibaya, hugeuza vitu, au hufanya hatua bila mpangilio. Huweka "
                  "setting mbaya, au huchanganya lebo. Basi uliza nini kiliwezesha kosa, si nani "
                  "alilifanya. Divya alifuatilia firmware mbaya hadi recipe zenye majina yanayofanana. "
                  "Modeli ilichaguliwa kwa mkono. Skani ya MES haikuunganishwa na kipanga programu. Unaona "
                  "suluhisho tayari?",
    },
    {
        "key": "p07", "num": 7, "title": "An 8-Step Design Method",
        "points": [("Define, observe, measure, find the cause", "Fafanua kasoro"),
                   ("Choose the simplest robust idea", "Chagua wazo rahisi"),
                   ("Prototype and challenge with bad parts", "Tengeneza mfano"),
                   ("Update the SOP, train, monitor", "Kisha sasisha SOP")],
        "example": "Agree success before installing: wrong parts rejected, good parts pass, pace still "
                   "holds.",
        "example_cue": "Kabla hujafunga chochote",
        "script": "Tumia timu ya idara mbalimbali, na fanya kazi kwa hatua nane. Fafanua kasoro. Angalia "
                  "kazi halisi, na utafute kosa linapotokea. Pima hali ya msingi, na utafute chanzo. Chagua "
                  "wazo rahisi na imara zaidi. Tengeneza mfano, na uujaribu kwa vipuri vizuri na vibaya. "
                  "Kisha sasisha SOP, fundisha, na endelea kufuatilia. Kabla hujafunga chochote, "
                  "kubalianeni mafanikio yanaonekanaje. Vipuri vibaya vinakataliwa, vizuri vinapita, na "
                  "kasi yako bado inadumu.",
    },
    {
        "key": "p08", "num": 8, "title": "Assembly Applications",
        "points": [("Torque signal linked to the work order", "Aliunganisha ishara ya torque"),
                   ("Fixture releases only when every screw is good", "Fixture huachia tu"),
                   ("Keyed connectors, gasket sensor", "Pia aliongeza viunganishi")],
        "example": "Missing screws: 18 in 10,000 → 1 in 10,000, about 94% fewer.",
        "example_cue": "Skrubu zilizokosekana zilishuka",
        "script": "Sasa twende kwenye laini ya Divya ya kuunganisha. Tatizo kubwa lilikuwa skrubu "
                  "zilizokosekana. Aliunganisha ishara ya torque ya bisibisi na oda ya kazi. Fixture "
                  "huachia tu kila skrubu ikiwa na matokeo mazuri. Trei ya sumaku isingeweza kuthibitisha "
                  "hilo. Skrubu zilizokosekana zilishuka kutoka kumi na nane kwa elfu kumi hadi moja. Ni "
                  "pungufu kwa takriban asilimia tisini na nne. Pia aliongeza viunganishi vyenye ufunguo, "
                  "na sensa ya gasket kabla ya kufunga. Na bodi za ndani je?",
    },
    {
        "key": "p09", "num": 9, "title": "SMT and Test Applications",
        "points": [("Every feeder reel scanned against the BOM", "Basi skani kila reel"),
                   ("Program version checked before start", "Kagua toleo la programu"),
                   ("Serial bound to model, firmware, pass record", "Kwenye jaribio, unganisha kila"),
                   ("Network drop must never 'pass'", "Na hakikisha mtandao ukikatika")],
        "example": "Divya's tester can't print a label without a pass record for that serial.",
        "example_cue": "Kipimaji cha Divya hakiwezi kuchapisha",
        "script": "Kwenye laini ya bodi, setting mbaya zinaweza kuzalisha maelfu ya kasoro haraka. Basi "
                  "skani kila reel ya feeder dhidi ya orodha ya vipuri. Kagua toleo la programu kabla "
                  "mashine haijaanza. Kwenye jaribio, unganisha kila namba ya serial na modeli yake, "
                  "firmware na rekodi ya kupita. Kipimaji cha Divya hakiwezi kuchapisha lebo bila rekodi "
                  "hiyo. Na hakikisha mtandao ukikatika hauleti kamwe kupita kwa uongo. Umejaribu yako "
                  "hivyo?",
    },
    {
        "key": "p10", "num": 10, "title": "Packing and Dispatch",
        "points": [("Serial scan + carton label match", "Basi skani serial"),
                   ("Accessories counted before closing", "hesabu vifaa vya ziada"),
                   ("Weight checks have blind spots", "Ukaguzi wa uzito husaidia"),
                   ("Barcodes can be defeated", "barcode haizuii makosa moja kwa moja")],
        "example": "A wrong adapter weighed the same as the right one — a shaped kit tray caught it.",
        "example_cue": "Divya alikuta adapta mbaya",
        "script": "Bidhaa kamilifu bado inaweza kuwa lalamiko wakati wa kufunga. Basi skani serial, "
                  "linganisha lebo ya katoni, na hesabu vifaa vya ziada kabla boksi halijafungwa. Ukaguzi "
                  "wa uzito husaidia, lakini una mapungufu. Divya alikuta adapta mbaya yenye uzito sawa na "
                  "ile sahihi. Trei ya kit yenye umbo ndiyo iliyoinasa. Na kumbuka, barcode haizuii makosa "
                  "moja kwa moja. Lebo zilizorudiwa na kupita kwa mkono zinaweza kuishinda. Basi kila "
                  "suluhisho liwe ghali?",
    },
    {
        "key": "p11", "num": 11, "title": "Low-Cost & Safe",
        "points": [("Simple: pins, guides, switches, trays", "Pini, vielekezi, swichi za kikomo"),
                   ("Never create a pinch point", "Kifaa kisiwahi"),
                   ("Quality sensors aren't safety systems", "sensa ya kawaida ya ubora"),
                   ("Plan cleaning and calibration", "Panga usafishaji")],
        "example": "Divya's best device cost ₹1,200: two pins that stop the rear panel going on upside down.",
        "example_cue": "Kifaa bora cha Divya kiligharimu",
        "script": "Hapana kabisa. Poka Yokes nyingi bora ni rahisi. Pini, vielekezi, swichi za kikomo, trei "
                  "za kuhesabu na geji za go, no-go. Kifaa bora cha Divya kiligharimu rupia elfu moja na "
                  "mia mbili. Pini mbili zinazozuia paneli ya nyuma kuwekwa juu chini. Lakini usalama "
                  "kwanza. Kifaa kisiwahi kuleta sehemu ya kubana vidole. Na sensa ya kawaida ya ubora si "
                  "mfumo wa usalama. Panga usafishaji na urekebishaji wake pia. Basi unafanyaje ili idumu?",
    },
    {
        "key": "p12", "num": 12, "title": "FMEA, Control Plan & Audits",
        "points": [("FMEA: link to the failure mode", "Katika FMEA"),
                   ("Control plan: method and reaction", "Katika mpango wa udhibiti"),
                   ("Standard work: pass signal, who resets", "Katika kazi sanifu"),
                   ("Audit with a known bad sample", "Kipe sampuli mbaya inayojulikana")],
        "example": "Divya feeds every device a known bad sample, every shift.",
        "example_cue": "Divya hufanya hivyo kila zamu",
        "script": "Weka kila kifaa ndani ya mfumo wako wa ubora. Katika FMEA, kiunganishe na hali ya "
                  "kushindwa kinayoidhibiti. Katika mpango wa udhibiti, andika mbinu na hatua ya kuchukua. "
                  "Katika kazi sanifu, onyesha kupita kunaonekanaje, na nani anaweza kuweka upya kifaa. "
                  "Kisha kikague. Usikague tu kama kifaa kipo. Kipe sampuli mbaya inayojulikana, na "
                  "uthibitishe kinaikataa. Divya hufanya hivyo kila zamu. Unapimaje faida?",
    },
    {
        "key": "p13", "num": 13, "title": "KPIs & Savings",
        "points": [("Defect PPM and escapes down", "PPM ya kasoro"),
                   ("First pass yield up", "Mavuno ya mara ya kwanza yapande"),
                   ("Watch false rejects", "Na angalia kukataliwa kwa uongo")],
        "example": "60,000 units/month, defects cut from 0.8% to 0.2% ≈ ₹65,000 saved a month, minus running "
                   "cost.",
        "example_cue": "Laini ya Divya hutengeneza",
        "script": "Pima matokeo, na afya ya kifaa chako. PPM ya kasoro na kasoro zinazomfikia mteja "
                  "zishuke. Mavuno ya mara ya kwanza yapande. Na angalia kukataliwa kwa uongo. Sensa "
                  "inayoendelea kukataa bidhaa nzuri inawavutia watu kuikwepa. Laini ya Divya hutengeneza "
                  "bidhaa elfu sitini kwa mwezi. Kupunguza kasoro kutoka karibu asilimia moja hadi robo "
                  "yake huokoa takriban rupia elfu sitini na tano kwa mwezi. Kisha toa gharama zako za "
                  "uendeshaji.",
    },
    {
        "key": "p14", "num": 14, "title": "90-Day Roadmap",
        "points": [("Weeks 1–2: top failure modes + baseline", "Katika wiki mbili za kwanza"),
                   ("Weeks 3–4: design options, agree logic", "Katika wiki mbili zinazofuata"),
                   ("Month 2: pilot one station", "Katika mwezi wa pili"),
                   ("Month 3: document, train, copy", "Katika mwezi wa mwisho")],
        "example": "Test every wrong condition you know during the pilot.",
        "example_cue": "jaribu kila hali mbaya",
        "script": "Huu ni mpango rahisi wa siku tisini. Katika wiki mbili za kwanza, chagua hali kuu za "
                  "kushindwa kutoka Pareto na FMEA, na weka msingi. Katika wiki mbili zinazofuata, buni "
                  "chaguo na kubalianeni mantiki. Katika mwezi wa pili, anza na kituo kimoja, na jaribu "
                  "kila hali mbaya unayoijua. Katika mwezi wa mwisho, sasisha nyaraka, fundisha watu, kisha "
                  "nakili kwenye laini nyingine. Nani anamiliki kila sehemu ya hilo?",
    },
    {
        "key": "p15", "num": 15, "title": "Release Checklist",
        "points": [("Failure mode clear, with a baseline", "Je, hali ya kushindwa iko wazi"),
                   ("Safety and ergonomics reviewed", "Je, usalama na ergonomiki"),
                   ("Bad samples tested on every model", "Je, kilijaribiwa"),
                   ("Power loss, offline, bypass handled", "Je, kinashughulikia kupotea kwa umeme")],
        "example": "Production owns the station. Engineering designs it. Quality challenge-tests it.",
        "example_cue": "Uzalishaji unamiliki kituo",
        "script": "Uzalishaji unamiliki kituo. Uhandisi unakibuni, na Ubora unakijaribu kwa hali mbaya. "
                  "Kabla ya kuachilia kifaa chochote, pitia orodha ya mwisho. Je, hali ya kushindwa iko "
                  "wazi, na msingi? Je, usalama na ergonomiki vilikaguliwa? Je, kilijaribiwa kwa sampuli "
                  "mbaya kwenye kila modeli? Je, kinashughulikia kupotea kwa umeme, hali ya nje ya mtandao "
                  "na ukwepaji? Poka Yoke bora hufanya hatua sahihi iwe ya kawaida, na mbaya isiwezekane.",
    },
]

# The picture beside each page's boxes (same layouts and icons as English, Swahili
# labels). Items appear with their box: `with` = box index or "example".
VISUALS = {
    "p01": {"type": "versus", "items": [
        {"label": "A sticker warns", "sub": "'Check orientation'", "icon": "sticker", "with": "example"},
        {"label": "A key prevents", "sub": "Fits only one way", "icon": "key", "with": "example"}]},
    "p02": {"type": "flow", "stop": {"after": 0, "label": "STOP HERE", "with": 3}, "items": [
        {"label": "Error", "sub": "The wrong action", "icon": "hand", "tone": "bad", "with": 1},
        {"label": "Defect", "sub": "The bad product", "icon": "cross", "tone": "bad", "with": 2},
        {"label": "Found at end of line", "sub": "Labor and parts already spent", "icon": "search", "tone": "bad", "with": "example"}]},
    "p03": {"type": "ladder", "items": [
        {"label": "Eliminate", "icon": "pin"}, {"label": "Prevent", "icon": "barcode"},
        {"label": "Detect and stop", "icon": "sensor"}, {"label": "Warn", "icon": "warning"},
        {"label": "Inspect later", "icon": "search"}]},
    "p04": {"type": "icons", "items": [
        {"label": "Positive pass", "icon": "check"}, {"label": "Fail safe", "icon": "power"},
        {"label": "Bypass logged", "icon": "lock"}, {"label": "Test wrong cases", "icon": "test"}]},
    "p05": {"type": "icons", "items": [
        {"label": "Contact", "sub": "Shape, size, position", "icon": "shape"},
        {"label": "Fixed value", "sub": "The right count", "icon": "count"},
        {"label": "Motion step", "sub": "The right order", "icon": "sequence"}]},
    "p06": {"type": "flow", "items": [
        {"label": "Similar recipe names", "icon": "sticker", "tone": "bad", "with": 2},
        {"label": "Model chosen by hand", "icon": "hand", "tone": "bad", "with": 2},
        {"label": "Wrong firmware", "icon": "chip", "tone": "bad", "with": 2},
        {"label": "Fix: link the MES scan", "sub": "to the programmer", "icon": "barcode", "tone": "good", "with": "example"}]},
    "p07": {"type": "steps", "items": [
        {"label": "Define", "with": 0}, {"label": "Observe", "with": 0},
        {"label": "Measure", "with": 0}, {"label": "Find the cause", "with": 0},
        {"label": "Choose an idea", "with": 1}, {"label": "Prototype", "with": 2},
        {"label": "Challenge it", "with": 2}, {"label": "Standardize", "with": 3}]},
    "p08": {"type": "assembly", "label": "Divya's NVR line: the fixture counts every screw",
            "then": {"type": "compare", "before": {"label": "Before", "value": 18}, "after": {"label": "After", "value": 1},
                     "unit": "missing screws per 10,000 units", "note": "about 94% fewer"}},
    "p09": {"type": "flow", "stop": {"after": 2, "label": "NO PASS, NO LABEL", "with": "example"}, "items": [
        {"label": "Reel scanned vs BOM", "icon": "barcode", "with": 0},
        {"label": "Program version checked", "icon": "chip", "with": 1},
        {"label": "Pass record per serial", "icon": "test", "with": 2},
        {"label": "Label prints", "icon": "label", "tone": "good", "with": "example"}]},
    "p10": {"type": "versus", "items": [
        {"label": "Weight check", "sub": "Wrong adapter, same weight", "icon": "scale", "with": "example"},
        {"label": "Shaped kit tray", "sub": "Wrong adapter can't fit", "icon": "tray", "with": "example"}]},
    "p11": {"type": "stat", "value": 1200, "prefix": "₹", "icon": "pin", "label": "Two locating pins",
            "unit": "No more rear panels fitted upside down"},
    "p12": {"type": "flow", "items": [
        {"label": "FMEA", "sub": "The failure mode", "icon": "clipboard"},
        {"label": "Control plan", "sub": "Method and reaction", "icon": "shield"},
        {"label": "Standard work", "sub": "Pass signal, who resets", "icon": "person"},
        {"label": "Audit", "sub": "A known bad sample", "icon": "test", "tone": "good"}]},
    "p13": {"type": "compare", "before": {"label": "Before", "value": 0.8}, "after": {"label": "After", "value": 0.2},
            "suffix": "%", "decimals": 1, "unit": "defect rate, 60,000 units a month", "note": "≈ ₹65,000 saved a month"},
    "p14": {"type": "timeline", "items": [
        {"label": "Failure modes + baseline", "sub": "W1–2", "span": 2, "icon": "search"},
        {"label": "Design options, agree logic", "sub": "W3–4", "span": 2, "icon": "gear"},
        {"label": "Pilot one station", "sub": "Month 2", "span": 4, "icon": "test"},
        {"label": "Document, train, copy", "sub": "Month 3", "span": 4, "icon": "clipboard"}]},
    "p15": {"type": "icons", "items": [
        {"label": "Production", "sub": "Owns the station", "icon": "person", "with": "example"},
        {"label": "Engineering", "sub": "Designs it", "icon": "gear", "with": "example"},
        {"label": "Quality", "sub": "Challenge-tests it", "icon": "shield", "with": "example"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "A fixture won't release until it counts all six screws. Which Poka Yoke method is this?",
        "options": ["Contact method", "Fixed-value method", "Motion-step method"],
        "correct": 1,
        "explanation": "It confirms the correct count, so it's the fixed-value method. Contact checks shape or "
                       "position; motion-step checks sequence.",
        "q_script": "Swali la haraka. Fixture haiachii hadi ihesabu skrubu zote sita. Hiyo ni mbinu gani ya "
                    "Poka Yoke? Chukua sekunde chache.",
        "a_script": "Ni mbinu ya thamani isiyobadilika. Inathibitisha idadi sahihi. Mguso hukagua umbo, na "
                    "hatua za mwendo hukagua mfuatano.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "A new gasket sensor rejects so many good units that operators start bypassing it. What "
                    "should the team do FIRST?",
        "options": ["Remove the sensor", "Discipline the operators",
                    "Control the bypass and fix the false rejects with verified samples",
                    "Add a reminder sign"],
        "correct": 2,
        "explanation": "False rejects invite bypass. Lock down the bypass, then improve positioning, lighting or "
                       "thresholds using known good and bad samples, and track the false-reject rate.",
        "q_script": "Moja zaidi, na hiki ni kisa cha mfano. Sensa mpya ya gasket inakataa bidhaa nzuri nyingi "
                    "hadi waendeshaji wanaanza kuikwepa. Timu ifanye nini kwanza? Fikiria kidogo.",
        "a_script": "Dhibiti ukwepaji, kisha tatua kukataliwa kwa uongo. Boresha mpangilio wa sensa kwa "
                    "sampuli nzuri na mbaya zinazojulikana. Kukataliwa kwa uongo huwavutia watu kukwepa "
                    "kifaa.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
