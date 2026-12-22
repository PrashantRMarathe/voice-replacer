"""root_cause in Swahili, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Swahili neural female voice (sw-KE-ZuriNeural).

  bash tools/build_hindi.sh root_cause_sw --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "rc_sw"
NAME = "root_cause_sw"
LANG = "sw"
VOICE = "sw-KE-ZuriNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Swahili script for the voice. Longest first.
SPOKEN = {
    "Root Cause Analysis": "ruti kozi analisisi",
    "Skill Training Matrix": "skili treining meitriksi",
    "Poka Yoke": "Poka Yoke",
    "Ishikawa": "Ishikawa",
    "Pareto": "Pareto",
    "5W2H": "tano dabliyuu mbili eichi",
    "QRQC": "kyuu aa kyuu sii",
    "FMEA": "efu emu ii ei",
    "RCA": "aa sii ei",
    "DOE": "dii ou ii",
    "MES": "emu ii esi",
    "SOP": "esi ou pii",
    "SKU": "esi kei yuu",
    "AOI": "ei ou ai",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Kamera thelathini na sita zilishindwa jaribio la fokasi asubuhi moja. Ndani ya saa moja, "
    "watu watatu walikuwa na majibu matatu. Kishikilio. Lenzi. Kipimaji. Nani yuko sahihi? "
    "Leo utajifunza Root Cause Analysis. Utaona jinsi ya kutoka dalili hadi kisababishi "
    "unachothibitisha, na kukizuia kabisa. Tutamfuata Lakshmi, mhandisi wa ubora wa kiwanda "
    "cha kamera, akichunguza."
)
OUTRO_SCRIPT = (
    "Basi, mambo matatu ya kukumbuka. Fafanua tatizo wazi, na mlinde mteja wako kwanza. "
    "Chukulia kila kisababishi kama dhana hadi jaribio likithibitishe. Na rekebisha kwa nini "
    "kilitokea, na kwa nini kilitoroka. Kazi yako wiki hii. Chukua tatizo moja lililofungwa, "
    "na angalia kama kisababishi chake cha msingi kilijaribiwa kweli. Hongera kwa kumaliza "
    "somo. Ifuatayo, utajifunza Skill Training Matrix."
)

# One story thread: Lakshmi's network-camera plant. Line 3: 36 of 1,200 units fail
# focus after the 10:00 changeover (3.0% vs 0.5% baseline); Line 2 has no failures.
# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What RCA Is",
        "points": [("Symptom: what you observe", "Dalili ni"),
                   ("Mechanism: how it happened", "Utaratibu ni"),
                   ("Root cause: controllable, with evidence", "Kisababishi cha msingi ni")],
        "example": "Blurry image = the symptom. A wrong spacer might be the cause — not confirmed until it's "
                   "tested.",
        "example_cue": "Kwenye laini ya Lakshmi",
        "script": "Wazo kuu. Root Cause Analysis ni uchunguzi wa ushahidi, kwa nini jambo liliharibika. "
                  "Inatenganisha mambo matatu. Dalili ni unachokiona. Utaratibu ni jinsi lilivyotokea. "
                  "Kisababishi cha msingi ni hali unayoweza kudhibiti, yenye ushahidi. Kwenye laini ya "
                  "Lakshmi, picha yenye ukungu ni dalili. Kitenganishi kisicho sahihi kinaweza kuwa "
                  "kisababishi. Lakini hakuna kinachothibitishwa hadi kijaribiwe. Hii inakaa wapi?",
    },
    {
        "key": "p02", "num": 2, "title": "RCA in the Quality System",
        "points": [("Detect a deviation", "Kwanza, unagundua"),
                   ("Contain to protect the customer", "Kisha unaudhibiti"),
                   ("Investigate with real data", "Halafu, unachunguza"),
                   ("Correct, then verify over time", "Unarekebisha visababishi")],
        "example": "A successful sort protects the customer — it doesn't prove the cause is gone.",
        "example_cue": "Uchujaji uliofanikiwa",
        "script": "RCA ni kiungo kimoja katika mzunguko uliofungwa. Kwanza, unagundua mkengeuko. Kisha "
                  "unaudhibiti, kumlinda mteja. Halafu, unachunguza kwa data halisi. Unarekebisha "
                  "visababishi vilivyothibitishwa, na kuhakiki matokeo kwa muda. Inakaa pamoja na QRQC, "
                  "FMEA, mipango ya udhibiti na Poka Yoke. Muhimu. Uchujaji uliofanikiwa unamlinda mteja. "
                  "Lakini unathibitisha kisababishi kimeondoka? Hapana.",
    },
    {
        "key": "p03", "num": 3, "title": "Define: 5W2H & Is / Is Not",
        "points": [("Sharp, measurable problem", "huanza na tatizo kali"),
                   ("5W2H captures the facts", "Tumia 5W2H"),
                   ("Is / Is Not: where it occurs, and doesn't", "uitwao Iko, Haiko")],
        "example": "Line 3: 36 of 1,200 cameras failed focus after the 10:00 changeover. Line 2, another "
                   "fixture: none.",
        "example_cue": "Kauli ya Lakshmi ilikuwa wazi",
        "script": "Kila RCA nzuri huanza na tatizo kali, linalopimika. Tumia 5W2H kunasa ukweli. Kisha "
                  "ongeza ulinganisho imara, uitwao Iko, Haiko. Linatokea wapi, na halitokei wapi? Kauli ya "
                  "Lakshmi ilikuwa wazi. Laini ya tatu, kamera thelathini na sita kati ya elfu moja mia "
                  "mbili zilishindwa fokasi. Ilianza baada ya ubadilishaji wa saa nne asubuhi. Laini ya "
                  "pili, yenye kishikilio tofauti, haikuwa nayo. Hilo linakuambia nini?",
    },
    {
        "key": "p04", "num": 4, "title": "Evidence & Traceability",
        "points": [("Gather evidence before changing settings", "kusanya ushahidi"),
                   ("Keep failed and known-good samples", "Hifadhi vipande vilivyoshindwa"),
                   ("Pull MES records, test logs, alarms", "Toa rekodi za MES"),
                   ("Record every recent change", "Andika kila badiliko"),
                   ("Check gauge calibration", "Na hakikisha vipimo vyako")],
        "example": "Lakshmi bagged ten failed and ten good cameras before anyone touched the fixture.",
        "example_cue": "Lakshmi alifunga",
        "script": "Inaelekeza ubadilishaji. Lakini kwanza, kusanya ushahidi, kabla ya kubadili mpangilio. "
                  "Hifadhi vipande vilivyoshindwa na sampuli nzuri. Toa rekodi za MES, logi za majaribio na "
                  "kengele za mashine. Andika kila badiliko jipya, vifaa, firmware, fomula na kundi la "
                  "malighafi. Na hakikisha vipimo vyako vimesawazishwa kabla kuamini tofauti ndogo. Lakshmi "
                  "alifunga kamera kumi mbovu na kumi nzuri. Mhandisi mwingine angerudia matokeo kwa "
                  "ushahidi huo?",
    },
    {
        "key": "p05", "num": 5, "title": "Pareto: Pick Your Battle",
        "points": [("Rank by count, cost or risk", "Orodhesha aina za kasoro"),
                   ("Sort and add the running %", "Zipange"),
                   ("Split the top one by shift, station, supplier", "Kisha gawanya ya juu"),
                   ("Severe risks jump the queue", "Hatari kubwa ya usalama")],
        "example": "Wrong PCB 40 · missing screw 25 · focus 20 · label 10 · other 5 → top three = 85%.",
        "example_cue": "Kwenye laini ya Lakshmi, aina tatu",
        "script": "Matatizo yakiwa mengi, Pareto inakusaidia kuchagua. Orodhesha aina za kasoro kwa idadi, "
                  "gharama au hatari. Zipange, ujumlishe asilimia limbikizi. Mara nyingi visababishi "
                  "vichache huleta hasara nyingi. Kwenye laini ya Lakshmi, aina tatu zilikuwa asilimia "
                  "themanini na tano. Kisha gawanya ya juu kwa zamu, kituo au msambazaji. Onyo moja. Hatari "
                  "kubwa ya usalama au ya mteja inatangulia, vyovyote. Basi unachimbaje?",
    },
    {
        "key": "p06", "num": 6, "title": "5 Why: Test the Chain",
        "points": [("Five isn't a rule", "Tano si sheria"),
                   ("Evidence for every link", "Kila kiungo kinahitaji ushahidi"),
                   ("Branch when there's more than one cause", "Gawanya pale"),
                   ("Never stop at 'operator error'", "Usisimame kwa kosa la opereta")],
        "example": "Missing screw → cycle finished without confirming it → torque signal not linked to MES.",
        "example_cue": "Chukua skrubu iliyokosekana",
        "script": "Tumia kwa nini tano, kama mnyororo wa madai ya kukagua. Tano si sheria. Kila kiungo "
                  "kinahitaji ushahidi. Gawanya pale kuna kisababishi zaidi ya kimoja. Usisimame kwa kosa "
                  "la opereta, au ukosefu wa mafunzo. Uliza muundo wa kazi uliruhusu nini. Chukua skrubu "
                  "iliyokosekana. Kituo kiliacha mzunguko umalizike bila kuthibitisha skrubu. Kwa nini? "
                  "Ishara ya torki haikuunganishwa na MES. Hadithi nzuri si uthibitisho. Umekagua logi?",
    },
    {
        "key": "p07", "num": 7, "title": "Fishbone & the 6M",
        "points": [("Fishbone = Ishikawa diagram", "Mfupa wa samaki, au mchoro wa Ishikawa"),
                   ("People · machine · method", "Watu, mashine, mbinu"),
                   ("Material · measurement · environment", "malighafi, vipimo na mazingira"),
                   ("It doesn't prove which cause is true", "Mfupa wa samaki hauthibitishi")],
        "example": "Lakshmi's fishbone: fixture wear, wrong recipe, lens tolerance, tester repeatability, "
                   "handling, heat.",
        "example_cue": "Timu ya Lakshmi iliujaza",
        "script": "Mfupa wa samaki, au mchoro wa Ishikawa, unapanga mawazo. Una matawi sita. Watu, mashine, "
                  "mbinu, malighafi, vipimo na mazingira. Timu ya Lakshmi iliujaza. Uchakavu wa kishikilio, "
                  "fomula isiyo sahihi, uvumilivu wa lenzi, urudiaji wa kipimaji, ushikaji, na joto. Orodha "
                  "nzuri ya washukiwa. Lakini muhimu. Mfupa wa samaki hauthibitishi kisababishi kipi ni "
                  "kweli. Kwa kila tawi, andika jaribio litakalokithibitisha au kukikataa. Nini "
                  "kilibadilika?",
    },
    {
        "key": "p08", "num": 8, "title": "Change Analysis & Fault Trees",
        "points": [("Change analysis: failing vs last stable", "Huo ni uchambuzi wa mabadiliko"),
                   ("Fault tree: work back with AND / OR", "tumia mti wa hitilafu"),
                   ("Together ≠ cause", "Mambo mawili kutokea pamoja")],
        "example": "No picture escapes only if the firmware is wrong AND the interlock is missing.",
        "example_cue": "Kinasa video kinatoroka",
        "script": "Huo ni uchambuzi wa mabadiliko. Unalinganisha hali inayoshindwa na hali thabiti ya "
                  "mwisho, na kuorodhesha kila badiliko katikati. Kwa matatizo magumu, tumia mti wa "
                  "hitilafu. Unarudi nyuma kutoka hitilafu, kwa mantiki ya na, au. Kinasa video kinatoroka "
                  "bila picha tu ikiwa firmware ni mbaya, na kizuizi hakipo. Lakini kuwa makini. Mambo "
                  "mawili kutokea pamoja hakumaanishi moja lilisababisha jingine. Basi unathibitishaje?",
    },
    {
        "key": "p09", "num": 9, "title": "Test Your Hypothesis",
        "points": [("Write a prediction", "Andika utabiri"),
                   ("One factor at a time, or a DOE", "Badilisha kigezo kimoja"),
                   ("Enough samples, repeated", "Tumia sampuli za kutosha"),
                   ("Check the gauge first", "alikagua kipimo kwanza")],
        "example": "Approved vs suspect spacers, with the same camera, recipe and room.",
        "example_cue": "Lakshmi alilinganisha",
        "script": "Andika utabiri. Kama kitenganishi si sahihi, hitilafu za fokasi zitapanda. Kisha jaribu. "
                  "Badilisha kigezo kimoja kwa wakati, au tumia jaribio lililopangwa, liitwalo DOE, vigezo "
                  "vinapoathiriana. Tumia sampuli za kutosha, na rudia. Lakshmi alilinganisha vitenganishi "
                  "halali na vya shaka, kwa kamera, fomula na chumba kilekile. Na alikagua kipimo kwanza. "
                  "Kipimo kikiyumba sana, hata tofauti halisi hujificha. Tayari kwa suluhisho?",
    },
    {
        "key": "p10", "num": 10, "title": "Contain vs Correct vs Prevent",
        "points": [("Contain: protect the customer now", "Udhibiti unamlinda"),
                   ("Correct: remove the verified cause", "Hatua ya kurekebisha inaondoa"),
                   ("Prevent: spread to similar lines", "Na hatua ya kuzuia"),
                   ("Fix the escape cause too", "Rekebisha pia kisababishi")],
        "example": "Wrong board: scan the held stock → add an MES match → copy it to other variants.",
        "example_cue": "Kwa bodi isiyo sahihi",
        "script": "Tenganisha hatua tatu. Udhibiti unamlinda mteja sasa. Hatua ya kurekebisha inaondoa "
                  "kisababishi halisi. Na hatua ya kuzuia inaeneza somo kwa laini sawa. Rekebisha pia "
                  "kisababishi cha kutoroka, kwa kizuizi au ukaguzi wa uwepo. Kwa bodi isiyo sahihi, "
                  "unakagua bidhaa zilizozuiliwa. Kisha ongeza ulinganisho wa MES, uunakili kwa aina "
                  "nyingine. Kanuni moja. Usiachilie bidhaa hizo kwa kuwa suluhisho limeagizwa tu. "
                  "Unaifanyaje idumu?",
    },
    {
        "key": "p11", "num": 11, "title": "Link to FMEA & Poka Yoke",
        "points": [("Link each cause to a failure mode", "Unganisha kila kisababishi"),
                   ("Update the control plan", "Sasisha mpango wa udhibiti"),
                   ("Validate Poka Yoke: good, bad, borderline", "Hakiki kila Poka Yoke"),
                   ("Update SOP, training, audits", "Kisha sasisha SOP")],
        "example": "Ask: does the new control prevent the error, detect it, or only make it visible?",
        "example_cue": "udhibiti mpya unazuia",
        "script": "Rudisha ulichojifunza kwenye mfumo. Unganisha kila kisababishi kilichothibitishwa na "
                  "hali ya hitilafu kwenye FMEA yako, upime hatari upya. Sasisha mpango wa udhibiti, kwa "
                  "mbinu, hatua ya kujibu na mwenye jukumu. Hakiki kila Poka Yoke kwa vipande vizuri, "
                  "vibovu na vya mpakani. Kisha sasisha SOP, mafunzo na maswali ya ukaguzi. Jiulize swali "
                  "moja. Je, udhibiti mpya unazuia kosa, unaligundua, au unalifanya lionekane tu?",
    },
    {
        "key": "p12", "num": 12, "title": "RCA Metrics",
        "points": [("Don't count closed forms as success", "Usidai mafanikio"),
                   ("Defect rate ≠ first pass yield", "Fuatilia kiwango cha kasoro"),
                   ("Track repeats after closure", "Fuatilia mara ngapi"),
                   ("Cost and payback", "Unagharimu kiasi gani")],
        "example": "60 → 12 defects per 20,000: an 80% cut. ₹90,000 control saving ₹15,000/month = 6-month "
                   "payback.",
        "example_cue": "Udhibiti unaopunguza kasoro",
        "script": "Pima ubora wa uchunguzi, na athari yake kibiashara. Usidai mafanikio kwa sababu tu fomu "
                  "imefungwa. Fuatilia kiwango cha kasoro, na mavuno ya mara ya kwanza, bila kuchanganya. "
                  "Fuatilia mara ngapi matatizo hurudi yakishafungwa. Udhibiti unaopunguza kasoro kwa "
                  "asilimia themanini unavutia. Unagharimu kiasi gani, na unalipa gharama kwa haraka gani? "
                  "Wa Lakshmi ulilipa ndani ya miezi sita. Sasa, kesi yake kamili.",
    },
    {
        "key": "p13", "num": 13, "title": "Case Study: Focus Failure",
        "points": [("Held every camera since the last good first-off", "Lakshmi alizuia kila kamera"),
                   ("Four suspects: spacer, recipe, seating, tester", "Timu ilitaja"),
                   ("Measured, compared logs, cross-over test", "Walipima vitenganishi"),
                   ("Keyed spacer + fixture scan linked to recipe", "Suluhisho ni kitenganishi")],
        "example": "Swapping spacers moved the failures. Swapping testers didn't. That was the proof.",
        "example_cue": "Kubadili vitenganishi kulihamisha",
        "script": "Lakshmi alizuia kila kamera tangu kipande cha kwanza halali cha mwisho. Timu ilitaja "
                  "washukiwa wanne. Unene wa kitenganishi, fomula tofauti, ukaaji wa lenzi, na kipimaji "
                  "kuyumba. Walipima vitenganishi, wakalinganisha logi, wakabadili sehemu. Kubadili "
                  "vitenganishi kulihamisha hitilafu. Vipimaji, hapana. Uthibitisho upo. Suluhisho ni "
                  "kitenganishi chenye ufunguo, na skani ya kishikilio kwa fomula. Ungehitaji ushahidi "
                  "gani?",
    },
    {
        "key": "p14", "num": 14, "title": "Two More Cases: SMT & Label",
        "points": [("Board line: wrong component placed", "Kwenye laini ya bodi"),
                   ("Fix: feeder interlock against the BOM", "Suluhisho lilikuwa kizuizi cha feeder"),
                   ("Packing: carton label ≠ device", "Kwenye ufungaji"),
                   ("Fix: box can't close until all match", "Suluhisho hilo lilizuia")],
        "example": "Both fixes were challenge-tested before closure.",
        "example_cue": "Zote mbili zilijaribiwa",
        "script": "Kesi mbili fupi, mtindo uleule. Kwenye laini ya bodi, kijenzi kisicho sahihi kiliwekwa. "
                  "Timu ililinganisha orodha ya vifaa, mpangilio wa feeder, barcode ya reeli na picha za "
                  "AOI. Suluhisho lilikuwa kizuizi cha feeder dhidi ya orodha. Kwenye ufungaji, lebo ya "
                  "katoni haikulingana na kifaa. Suluhisho hilo lilizuia sanduku kufungwa hadi serial, SKU "
                  "na lebo zilingane. Zote mbili zilijaribiwa. Ungethibitisha kila kifaa cha shaka "
                  "kilipatikana?",
    },
    {
        "key": "p15", "num": 15, "title": "90-Day Deployment",
        "points": [("Days 1–30: triggers, roles, forms, pilots", "Siku thelathini za kwanza"),
                   ("Days 31–60: train, investigate", "Thelathini zinazofuata"),
                   ("Days 61–90: audit, update FMEA, expand", "Thelathini za mwisho"),
                   ("Closure: reconciled, verified, tested", "Kabla ya kufunga tatizo")],
        "example": "Make RCA a routine, not a one-time workshop.",
        "example_cue": "Fanya RCA iwe utaratibu",
        "script": "Fanya RCA iwe utaratibu, si warsha ya mara moja. Siku thelathini za kwanza, weka "
                  "vichochezi, majukumu, fomu na maeneo ya majaribio. Thelathini zinazofuata, funza timu, "
                  "fanya uchunguzi halisi. Thelathini za mwisho, kagua matokeo, sasisha FMEA na mipango ya "
                  "udhibiti, panua. Kabla ya kufunga tatizo, likague. Udhibiti umepatanishwa? Visababishi "
                  "vimethibitishwa, hatua zimejaribiwa? Thibitisha kisababishi, kisha kizuie.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "flow", "items": [
        {"label": "Symptom", "sub": "A blurry image", "icon": "camera", "tone": "bad"},
        {"label": "Mechanism", "sub": "How it happened", "icon": "gear"},
        {"label": "Root cause", "sub": "A wrong spacer? Test it first", "icon": "search"}]},
    "p02": {"type": "flow", "items": [
        {"label": "Detect", "icon": "sensor"}, {"label": "Contain", "icon": "lock"},
        {"label": "Investigate with data", "icon": "search"},
        {"label": "Correct, verify over time", "icon": "check", "tone": "good"}]},
    "p03": {"type": "compare", "before": {"label": "Line 3", "value": 36}, "after": {"label": "Line 2", "value": 0},
            "unit": "focus failures after the changeover (Line 2 has another fixture)",
            "note": "Is / Is Not points at the fixture", "with": "example"},
    "p04": {"type": "icons", "items": [
        {"label": "Evidence first", "icon": "search"}, {"label": "Failed + good samples", "icon": "box"},
        {"label": "Logs and alarms", "icon": "clipboard"}, {"label": "Recent changes", "icon": "sequence"},
        {"label": "Calibration", "icon": "scale"}]},
    "p05": {"type": "bars", "label": "", "note": "Top three = 85% of defects", "items": [
        {"label": "Wrong PCB", "value": 40, "tone": "bad", "with": "example"},
        {"label": "Missing screw", "value": 25, "tone": "bad", "with": "example"},
        {"label": "Focus", "value": 20, "tone": "bad", "with": "example"},
        {"label": "Label", "value": 10, "with": "example"},
        {"label": "Other", "value": 5, "with": "example"}]},
    "p06": {"type": "icons", "items": [
        {"label": "Five isn't a rule", "icon": "count"}, {"label": "Evidence per link", "icon": "search"},
        {"label": "Branch when needed", "icon": "sequence"}, {"label": "Never 'operator error'", "icon": "cross", "tone": "bad"}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "A missing screw", "icon": "screw", "tone": "bad", "with": "example"},
            {"label": "Why? The cycle finished anyway", "icon": "sequence", "with": "example"},
            {"label": "Why? Torque not linked to MES", "icon": "chip", "with": "example"}]}},
    "p07": {"type": "icons", "items": [
        {"label": "People", "sub": "Handling", "icon": "person", "with": 1},
        {"label": "Machine", "sub": "Fixture wear", "icon": "gear", "with": 1},
        {"label": "Method", "sub": "Wrong recipe", "icon": "clipboard", "with": 1},
        {"label": "Material", "sub": "Lens tolerance", "icon": "box", "with": 2},
        {"label": "Measurement", "sub": "Tester repeatability", "icon": "scale", "with": 2},
        {"label": "Environment", "sub": "Heat", "icon": "wave", "with": 2}]},
    "p08": {"type": "icons", "items": [
        {"label": "Change analysis", "sub": "Failing vs last stable", "icon": "sequence", "with": 0},
        {"label": "Fault tree", "sub": "AND / OR, worked backward", "icon": "gear", "with": 1}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Firmware is wrong", "icon": "chip", "tone": "bad", "with": "example"},
            {"label": "AND the interlock is missing", "icon": "lock", "tone": "bad", "with": "example"},
            {"label": "A no-picture unit escapes", "icon": "box", "tone": "bad", "with": "example"}]}},
    "p09": {"type": "icons", "items": [
        {"label": "Write a prediction", "icon": "clipboard"}, {"label": "One factor, or a DOE", "icon": "gear"},
        {"label": "Enough samples", "icon": "stack"}, {"label": "Check the gauge", "icon": "scale"}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Suspect spacer", "sub": "Same camera, recipe, room", "icon": "shape"},
            {"label": "Approved spacer", "sub": "Same camera, recipe, room", "icon": "shape"}]}},
    "p10": {"type": "flow", "items": [
        {"label": "Contain", "sub": "Scan the held stock", "icon": "lock"},
        {"label": "Correct", "sub": "Add an MES match", "icon": "barcode"},
        {"label": "Prevent", "sub": "Copy it to other variants", "icon": "sequence", "tone": "good"}]},
    "p11": {"type": "icons", "items": [
        {"label": "FMEA", "icon": "clipboard"}, {"label": "Control plan", "icon": "shield"},
        {"label": "Validate Poka Yoke", "icon": "test"}, {"label": "SOP, training, audits", "icon": "person"}],
        "then": {"type": "ladder", "top": "BEST", "bottom": "WEAKEST", "with": "example", "items": [
            {"label": "Prevents the error", "icon": "key", "with": "example"},
            {"label": "Detects it", "icon": "sensor", "with": "example"},
            {"label": "Only makes it visible", "icon": "search", "with": "example"}]}},
    "p12": {"type": "icons", "items": [
        {"label": "Closed form ≠ success", "icon": "cross", "tone": "bad"},
        {"label": "Defect rate vs FPY", "icon": "chartUp"},
        {"label": "Repeats after closure", "icon": "sequence"}, {"label": "Cost and payback", "icon": "calendar"}],
        "then": {"type": "compare", "before": {"label": "Before", "value": 60}, "after": {"label": "After", "value": 12},
                 "unit": "defects per 20,000 cameras", "note": "80% fewer, 6-month payback", "with": "example"}},
    "p13": {"type": "flow", "items": [
        {"label": "Hold since the last good first-off", "icon": "lock"},
        {"label": "Four suspects listed", "icon": "search"},
        {"label": "Cross-over test", "sub": "Spacers moved it; testers didn't", "icon": "test"},
        {"label": "Keyed spacer + fixture scan", "icon": "key", "tone": "good"}]},
    "p14": {"type": "icons", "items": [
        {"label": "Wrong component", "sub": "Board line", "icon": "chip", "tone": "bad"},
        {"label": "Feeder interlock", "sub": "Checked against the BOM", "icon": "lock", "tone": "good"},
        {"label": "Label ≠ device", "sub": "Packing", "icon": "label", "tone": "bad"},
        {"label": "Box can't close", "sub": "Until all three match", "icon": "box", "tone": "good"}]},
    "p15": {"type": "timeline", "items": [
        {"label": "Triggers, roles, forms, pilots", "sub": "Days 1–30", "icon": "clipboard", "with": 0},
        {"label": "Train, run real investigations", "sub": "31–60", "icon": "person", "with": 1},
        {"label": "Audit, update FMEA, expand", "sub": "61–90", "icon": "chartUp", "with": 2}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p07",
        "question": "A team's fishbone diagram lists six possible causes. What does it prove?",
        "options": ["The biggest branch is the root cause", "Nothing yet — each cause must be tested",
                    "All six causes are true"],
        "correct": 1,
        "explanation": "A fishbone organizes hypotheses. It proves nothing until each candidate is confirmed or "
                       "rejected by a test.",
        "q_script": "Swali la haraka. Mfupa wa samaki wa timu una visababishi sita. Unathibitisha nini? "
                    "Chukua sekunde chache.",
        "a_script": "Bado hakuna. Mfupa wa samaki ni orodha ya dhana. Kila moja ijaribiwe kabla ya kuiita "
                    "kisababishi.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "A wrong-PCB defect is found. The new MES interlock has been ordered but isn't installed. "
                    "Can the held WIP be released?",
        "options": ["Yes — the fix is on its way", "No — release only after screening and authorized disposition",
                    "Yes, if the operator is retrained", "Yes, if the next shift is told"],
        "correct": 1,
        "explanation": "Ordering a fix doesn't protect the customer. Held stock is released only after it's "
                       "screened and dispositioned through the Quality process.",
        "q_script": "Moja zaidi, na hili ni tukio. Kasoro ya bodi isiyo sahihi imepatikana. Kizuizi kipya "
                    "kimeagizwa, lakini hakijawekwa. Bidhaa zilizozuiliwa zinaweza kuachiliwa? Fikiria.",
        "a_script": "Hapana. Ziachilie tu baada ya uchunguzi, na uamuzi ulioidhinishwa. Kuagiza suluhisho "
                    "hakumlindi mteja wako.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
