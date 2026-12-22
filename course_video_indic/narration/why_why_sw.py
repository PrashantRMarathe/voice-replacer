"""why_why in Swahili, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Swahili neural female voice (sw-KE-ZuriNeural).

  bash tools/build_hindi.sh why_why_sw --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "ww_sw"
NAME = "why_why_sw"
LANG = "sw"
VOICE = "sw-KE-ZuriNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Swahili script for the voice. Longest first.
SPOKEN = {
    "X-Matrix": "eksi meitriksi",
    "Why-Why": "wai wai",
    "Pareto": "Pareto",
    "Gemba": "Gemba",
    "5W2H": "tano dabliyuu mbili eichi",
    "FMEA": "efu emu ii ei",
    "HDMI": "eichi dii emu ai",
    "SOP": "esi ou pii",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Simu ishirini na moja zilishindwa kuchaji jaribio la mwisho. Jibu la kwanza lilikuja "
    "haraka. Kosa la mwendeshaji. Siku mbili baadaye, likatokea tena. Unalijua hili? Leo "
    "utajifunza uchambuzi wa Why-Why, au kwa nini tano. Utaona jinsi ya kupita jibu rahisi, "
    "hadi chanzo unachoweza kuthibitisha na kudhibiti. Tutamfuata Neha, mhandisi wa ubora "
    "kwenye laini ya simu, akifanya hivyo."
)
OUTRO_SCRIPT = (
    "Mambo matatu ya kukumbuka. Anza na tatizo lililo wazi, na mlinde mteja wako kwanza. "
    "Thibitisha kila kwa nini kwa ushahidi, na ulijaribu kabla ya kuliita chanzo kikuu. Na "
    "rekebisha jinsi lilivyotokea, na kwa nini liliponyoka. Hatua yako ya wiki hii. Chagua "
    "kasoro moja inayojirudia, uandike taarifa yake ya 5W2H. Hongera kumaliza somo hili. "
    "Ijayo ni X-Matrix, inayounganisha mkakati na vitendo."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Why-Why Is",
        "points": [("Ask why, again and again, with facts", "Uchambuzi wa Why-Why"),
                   ("Five isn't a rule", "lakini tano si sheria"),
                   ("Stop at a cause you can prove & control", "Unasimama unapofikia")],
        "example": "Charging failure is the symptom: connector seating, board damage, fixture contact or "
                   "tester setup could cause it.",
        "example_cue": "Kwenye laini ya Neha",
        "script": "Wazo kuu. Uchambuzi wa Why-Why ni kuuliza kwa nini tatizo lilitokea, tena na tena, kwa "
                  "ukweli nyuma ya kila jibu. Huitwa kwa nini tano, lakini tano si sheria. Unasimama "
                  "unapofikia chanzo unachoweza kuthibitisha na kudhibiti. Kwenye laini ya Neha, kushindwa "
                  "kuchaji ni dalili. Huenda ni kiunganishi kutokaa, bodi kuharibika, mguso wa kishikio, au "
                  "mpangilio wa kipima. Hakuna kati ya hizo ni chanzo kikuu hadi kipimwe. Inaendanaje na "
                  "zana nyingine?",
    },
    {
        "key": "p02", "num": 2, "title": "Why-Why & Root Cause Analysis",
        "points": [("One tool inside root cause analysis", "Why-Why ni zana moja"),
                   ("Go to the real place, see the real product", "Nenda mahali halisi"),
                   ("What evidence supports this why?", "uliza ushahidi gani"),
                   ("Human action is a clue, not the answer", "Na chukulia kitendo cha mtu")],
        "example": "Missing screws on an audio line: 'operator forgot' wasn't enough — the team checked the "
                   "feeder and sequence.",
        "example_cue": "Skrubu zilipokosekana",
        "script": "Why-Why ni zana moja ndani ya uchambuzi wa chanzo kikuu. Mfupa wa samaki, chati za "
                  "Pareto, na majaribio ni wenzake. Inafaa zaidi kwa mnyororo wazi wa chanzo na matokeo. "
                  "Nenda mahali halisi, uone bidhaa halisi. Kila hatua, uliza ushahidi gani unaunga mkono "
                  "kwa nini hii. Na chukulia kitendo cha mtu kama dokezo, si jibu la mwisho. Skrubu "
                  "zilipokosekana kwenye laini ya sauti, mwendeshaji alisahau haikutosha. Timu ilikagua "
                  "kilishaji na mfuatano. Unaanzia wapi?",
    },
    {
        "key": "p03", "num": 3, "title": "Step 1: Define with 5W2H",
        "points": [("A sharp problem statement", "Anza na taarifa kali"),
                   ("5W2H: what, where, when, how found, how many", "Tumia 5W2H"),
                   ("Include the last known good", "Weka hali ya mwisho")],
        "example": "Line 2: 21 of 700 phones (3%) failed charging after the 11:00 fixture change; the shift "
                   "before ran under 0.5%.",
        "example_cue": "Kwenye Laini ya pili",
        "script": "Anza na taarifa kali ya tatizo. Tatizo lisilo wazi, majibu yasiyo wazi. Tumia 5W2H. Nini "
                  "kilishindwa, wapi, lini, kiligunduliwaje, ngapi. Weka hali ya mwisho iliyokuwa nzuri. "
                  "Taarifa ya Neha ni hii. Kwenye Laini ya pili, simu ishirini na moja kati ya mia saba "
                  "zilishindwa kuchaji. Hiyo ni asilimia tatu, baada ya kubadilisha kishikio saa tano "
                  "asubuhi. Zamu iliyotangulia ilikuwa chini ya nusu asilimia. Hiyo tayari inaeleza mengi. "
                  "Na simu zilizokwisha undwa je?",
    },
    {
        "key": "p04", "num": 4, "title": "Step 2: Contain First",
        "points": [("Protect your customer first", "mlinde mteja wako"),
                   ("Find the last known good point", "Tafuta hatua ya mwisho"),
                   ("Hold stock physically and in the system", "Zuia bidhaa hizo"),
                   ("Reconcile every unit", "Kisha hesabu kila kipande")],
        "example": "Sorting 100% protects the customer — it doesn't prove you've removed the cause.",
        "example_cue": "Kuchuja asilimia mia",
        "script": "Kabla ya kuchambua, mlinde mteja wako. Udhibiti wa awali hupunguza hatari uchunguzi "
                  "ukiendelea. Tafuta hatua ya mwisho iliyokuwa nzuri, na kila namba au kundi tangu hapo. "
                  "Zuia bidhaa hizo kimwili, na kwenye mfumo. Kisha hesabu kila kipande. Kilichochujwa, "
                  "kilichoshindwa, kilichorekebishwa, kilichotolewa, au kinasubiri. Neha alizuia kila simu "
                  "tangu kishikio kibadilishwe. Kuna mtego. Kuchuja asilimia mia kunamlinda mteja. "
                  "Hakuthibitishi chanzo kimeondoka. Nini kinafuata?",
    },
    {
        "key": "p05", "num": 5, "title": "Step 3: Facts at the Gemba",
        "points": [("Compare failed vs known-good units", "ulinganishe vipande vilivyoshindwa"),
                   ("Check settings, fixtures, versions, lots", "Kagua mipangilio"),
                   ("Preserve evidence before adjusting", "Hifadhi ushahidi"),
                   ("Saw · source · might mean", "Weka safu tatu")],
        "example": "Neha photographed and labeled each failed phone by serial, then pulled the tester and "
                   "maintenance logs.",
        "example_cue": "Neha alipiga picha",
        "script": "Uchambuzi ni mzuri kama ushahidi wako tu. Nenda Gemba, ulinganishe vipande "
                  "vilivyoshindwa na vizuri. Kagua mipangilio, vishikio, kalibresheni, matoleo ya programu, "
                  "na makundi ya wasambazaji. Hifadhi ushahidi kabla mtu hajarekebisha kitu. Neha alipiga "
                  "picha na kuweka lebo kila simu iliyoshindwa kwa namba yake. Kisha akachukua kumbukumbu "
                  "za kipima na rekodi za matengenezo. Weka safu tatu. Ulichoona, kilikotoka, na kinaweza "
                  "kumaanisha nini. Sasa uko tayari kuuliza kwa nini.",
    },
    {
        "key": "p06", "num": 6, "title": "Step 4: Build the Chain",
        "points": [("Start from the observed event", "Andika tukio lililoonekana"),
                   ("Each arrow is a claim you can check", "Kila mshale ni dai"),
                   ("Facts, not 'carelessness'", "Tumia ukweli mahususi"),
                   ("Branch when causes combine", "Gawanya mnyororo")],
        "example": "Wrong carton label → old print job → software allowed it → printer not linked to the "
                   "scanned product.",
        "example_cue": "Lebo mbaya ya katoni",
        "script": "Andika tukio lililoonekana juu. Uliza kwa nini lilitokea. Kisha uliza kwa nini hali hiyo "
                  "ilikuwepo. Kila mshale ni dai unaloweza kukagua. Uliza kwa nini kasoro ilitokea, kamwe "
                  "si nani wa kulaumiwa. Tumia ukweli mahususi, si lebo kama uzembe. Mfano wa ufungashaji. "
                  "Lebo mbaya ya katoni ilitokana na kazi ya zamani ya uchapishaji. Programu iliruhusu, kwa "
                  "sababu printa haikuunganishwa na bidhaa iliyoskaniwa. Gawanya mnyororo kila sababu zaidi "
                  "ya moja zilipochangia.",
    },
    {
        "key": "p07", "num": 7, "title": "Occurrence, Escape & System",
        "points": [("Occurrence: how the defect was made", "Chanzo cha kutokea"),
                   ("Escape: why nobody caught it", "Chanzo cha kuponyoka"),
                   ("System: why controls missed the risk", "Na chanzo cha mfumo"),
                   ("Each needs its own fix", "Kila kimoja kinahitaji")],
        "example": "Fixture allows partial battery seating (occurrence); final test missed intermittent "
                   "contact (escape).",
        "example_cue": "Kwenye laini ya Neha",
        "script": "Uchambuzi kamili huwa na mnyororo zaidi ya mmoja. Chanzo cha kutokea kinaeleza kasoro "
                  "ilivyotengenezwa. Chanzo cha kuponyoka kinaeleza kwa nini hakuna aliyeigundua. Na chanzo "
                  "cha mfumo kinaeleza kwa nini udhibiti wako ulikosa hatari tangu mwanzo. Kwenye laini ya "
                  "Neha, kishikio kiliweza kuacha betri nusu. Hicho ni kutokea. Jaribio la mwisho "
                  "halikukagua mguso wa kukatika. Hicho ni kuponyoka. Kila kimoja kinahitaji suluhisho "
                  "lake. Je, sababu zikiwa nyingi?",
    },
    {
        "key": "p08", "num": 8, "title": "Fishbone & Pareto",
        "points": [("Fishbone: 6 cause groups", "Mchoro wa mfupa wa samaki unapanga"),
                   ("Pareto: rank by frequency", "Chati ya Pareto inapanga"),
                   ("Rare safety risks still matter", "Lakini hatari adimu"),
                   ("A fishbone is guesses, not proof", "mfupa wa samaki ni orodha")],
        "example": "Neha's top two defect types made up 65% of the total — that's where she focused first.",
        "example_cue": "Aina mbili kuu",
        "script": "Sababu nyingi zikiwezekana, anza kwa upana. Mchoro wa mfupa wa samaki unapanga mawazo "
                  "chini ya watu, mashine, mbinu, malighafi, kipimo, na mazingira. Chati ya Pareto inapanga "
                  "kasoro kwa jinsi zinavyotokea. Aina mbili kuu za kasoro za Neha zilikuwa asilimia sitini "
                  "na tano ya jumla. Alianzia hapo. Lakini hatari adimu ya usalama bado ni muhimu, hata "
                  "ikiwa chache. Kumbuka, mfupa wa samaki ni orodha ya makisio, si uthibitisho. "
                  "Unathibitishaje chanzo?",
    },
    {
        "key": "p09", "num": 9, "title": "Prove the Cause",
        "points": [("Predict what should change", "Kabla ya jaribio"),
                   ("Keep other factors fixed", "Weka mambo mengine"),
                   ("Test good and bad, across shifts", "Jaribu hali nzuri na mbaya")],
        "example": "Good vs worn fixture pins, with the same parts: the failures followed the worn pins.",
        "example_cue": "Neha alishuku",
        "script": "Mnyororo wa mantiki hautoshi. Lazima uujaribu. Kabla ya jaribio, andika nini "
                  "kitabadilika kama chanzo chako ni kweli. Weka mambo mengine sawa, kama kundi la "
                  "malighafi na toleo la programu. Jaribu hali nzuri na mbaya, katika zamu tofauti. Neha "
                  "alishuku pini iliyochakaa ya kishikio. Alijaribu pini nzuri na zilizochakaa, na vipuri "
                  "vile vile. Kasoro zilifuata pini zilizochakaa. Nini kingethibitisha amekosea? Kasoro "
                  "kubaki na pini nzuri.",
    },
    {
        "key": "p10", "num": 10, "title": "Corrective Action & Poka Yoke",
        "points": [("Fix the cause, not the symptom", "Sasa rekebisha chanzo"),
                   ("Engineered prevention beats reminders", "Kinga ya kihandisi"),
                   ("Fix occurrence + independent escape check", "Rekebisha kutokea"),
                   ("Update FMEA, SOP, training", "Kisha sasisha FMEA")],
        "example": "Wrong audio labels: the printer now needs a matching serial scan first. Retraining "
                   "relies on memory.",
        "example_cue": "Kwa lebo mbaya",
        "script": "Sasa rekebisha chanzo, si dalili tu. Kinga ya kihandisi hushinda vikumbusho. Fikiria "
                  "vishikio vyenye ufunguo, vizuizi vya msimbopau, na vihisi vya uwepo. Rekebisha kutokea, "
                  "na ongeza ukaguzi huru wa kuponyoka. Kisha sasisha FMEA, SOP, na mafunzo. Kwa lebo mbaya "
                  "kwenye vifaa vya sauti, printa sasa inahitaji kwanza skani ya namba inayolingana. Kwa "
                  "nini mafunzo upya ni dhaifu? Kwa sababu yanategemea kumbukumbu, na kumbukumbu hushindwa. "
                  "Utajuaje limefanya kazi?",
    },
    {
        "key": "p11", "num": 11, "title": "Verify & Close",
        "points": [("Finished ≠ proven", "Kumaliza hatua"),
                   ("Challenge: good, bad, boundary samples", "Pima udhibiti mpya"),
                   ("Watch recurrence and yield", "Fuatilia kujirudia"),
                   ("No new downtime or false rejects", "Hakikisha hujaleta")],
        "example": "Neha's closure rule: zero repeats over 10 production days, challenge tests passed, every "
                   "suspect unit accounted for.",
        "example_cue": "Neha aliweka kanuni",
        "script": "Kumaliza hatua si kuthibitisha inafanya kazi. Pima udhibiti mpya kwa sampuli nzuri, "
                  "mbaya, na za mpakani. Fuatilia kujirudia na mavuno ya mara ya kwanza katika zamu, "
                  "modeli, na mabadiliko. Hakikisha hujaleta muda mpya wa kusimama au makataa ya uongo. "
                  "Neha aliweka kanuni ya kufunga na kiwanda. Hakuna kujirudia kwa siku kumi za uzalishaji, "
                  "majaribio yamepita, na kila kipande kinachoshukiwa kimehesabiwa. Kiwanda chako kiweke "
                  "kanuni yake. Kisha Ubora huidhinisha.",
    },
    {
        "key": "p12", "num": 12, "title": "Why-Why KPIs",
        "points": [("Measure speed and results", "Pima kasi na matokeo"),
                   ("Leading: fast containment, verified actions", "Vipimo vya mbele"),
                   ("Lagging: defect rate, recurrence", "Vipimo vya nyuma"),
                   ("Keep definitions stable", "Weka maana za vipimo thabiti")],
        "example": "50 → 15 defects = a 70% drop. ₹1.2 lakh cost, ₹30,000 saved a month = 4-month payback.",
        "example_cue": "Kasoro za Neha zilishuka",
        "script": "Pima kasi na matokeo. Vipimo vya mbele ni udhibiti wa haraka na hatua zilizothibitishwa. "
                  "Vipimo vya nyuma ni kiwango cha kasoro na kujirudia. Weka maana za vipimo thabiti, mtu "
                  "asiboreshe namba kwa kuibadili. Kasoro za Neha zilishuka kutoka hamsini hadi kumi na "
                  "tano, kwa kiasi sawa. Ni kushuka kwa asilimia sabini. Suluhisho liligharimu rupia laki "
                  "moja na elfu ishirini, na linaokoa elfu thelathini kwa mwezi. Linajilipa kwa miezi "
                  "minne. Timu yako hufuatilia kipi?",
    },
    {
        "key": "p13", "num": 13, "title": "Case Study: Charging Failure",
        "points": [("Phone or tester? Test that first", "hitilafu ilikuwa kwenye simu"),
                   ("Retested on a second tester: still failed", "Alipima tena simu zilizoshindwa"),
                   ("Worn pin on the assembly fixture", "Kiunganishi cha betri kilikaa"),
                   ("Fix: new pins, life limits, setup check", "Suluhisho lake lilikuwa")],
        "example": "The failed phones failed again on a second tester: the phones really were faulty.",
        "example_cue": "Zilishindwa huko pia",
        "script": "Kesi ya Neha ilikamilika hivi. Je, hitilafu ilikuwa kwenye simu, au kwenye kipima? "
                  "Alipima tena simu zilizoshindwa kwa kipima cha pili. Zilishindwa huko pia, hivyo simu "
                  "zilikuwa na hitilafu kweli. Mnyororo ni huu. Kiunganishi cha betri kilikaa nusu, kwa "
                  "sababu pini ya springi iliyochakaa kwenye kishikio kipya haikukibonyeza kikamilifu. "
                  "Ilichakaa kwa kukosa muda wa kubadilisha. Suluhisho lake lilikuwa pini mpya, kikomo cha "
                  "umri, na ukaguzi wa mpangilio. Ungekagua kipima kwanza?",
    },
    {
        "key": "p14", "num": 14, "title": "Set-Top Box & Audio",
        "points": [("Different products, different evidence", "Bidhaa tofauti zinahitaji"),
                   ("Set-top box: HDMI soldering, firmware, tester", "Kwenye kisanduku cha televisheni"),
                   ("Audio: trace kit, packing sequence, scans", "Kwenye kifaa cha sauti"),
                   ("Deploy proven fixes to similar lines", "Suluhisho likishathibitishwa")],
        "example": "Missing remote: the kit skipped it, then the carton closed without a remote scan.",
        "example_cue": "Seti iliruka rimoti",
        "script": "Bidhaa tofauti zinahitaji ushahidi tofauti. Kwenye kisanduku cha televisheni bila picha, "
                  "kagua uchomeleaji wa HDMI, programu dhibiti, na mipangilio ya kipima. Na uliza kwa nini "
                  "ukaguzi wa skrini wa mwisho ulikosa. Kwenye kifaa cha sauti bila rimoti, fuatilia seti, "
                  "mfuatano wa ufungashaji, na skani. Seti iliruka rimoti. Kisha katoni ikafungwa bila "
                  "skani yake. Suluhisho likishathibitishwa, lipeleke laini zinazofanana. Tayari kwa mpango "
                  "wa kueneza?",
    },
    {
        "key": "p15", "num": 15, "title": "90-Day Deployment",
        "points": [("Pilot line + a few facilitators", "Anza na laini moja"),
                   ("Days 1–30: triggers, roles, templates", "Katika siku thelathini za kwanza"),
                   ("Days 31–60: investigate, test hypotheses", "Katika thelathini zinazofuata"),
                   ("Days 61–90: challenge, update, spread", "Katika thelathini za mwisho")],
        "example": "Audit for real samples and verified links — not neat forms.",
        "example_cue": "Kagua sampuli halisi",
        "script": "Fanya Why-Why sehemu ya usimamizi wa kila siku. Anza na laini moja ya majaribio yenye "
                  "hatari, fundisha wawezeshaji kadhaa. Katika siku thelathini za kwanza, weka vichochezi, "
                  "majukumu, violezo. Katika thelathini zinazofuata, chunguza kesi halisi na jaribu dhana. "
                  "Katika thelathini za mwisho, jaribu masuluhisho, sasisha udhibiti, sambaza mafunzo. "
                  "Kagua sampuli halisi na viungo vilivyohakikiwa, si fomu nzuri. Uliza kwa nini hadi "
                  "uthibitishe chanzo. Kisha zuia kurudia.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "flow", "items": [
        {"label": "Why?", "sub": "Backed by a fact", "icon": "search", "with": 0},
        {"label": "Why again?", "sub": "Five isn't a rule", "icon": "count", "with": 1},
        {"label": "A cause you can prove & control", "icon": "key", "tone": "good", "with": 2}],
        "then": {"type": "icons", "with": "example", "items": [
            {"label": "Connector seating", "icon": "pin", "with": "example"},
            {"label": "Board damage", "icon": "chip", "with": "example"},
            {"label": "Fixture contact", "icon": "wrench", "with": "example"},
            {"label": "Tester setup", "icon": "test", "with": "example"}]}},
    "p02": {"type": "icons", "items": [
        {"label": "Why-Why", "sub": "One tool of many", "icon": "search", "tone": "good", "with": 0},
        {"label": "Real place, real product", "icon": "walk", "with": 1},
        {"label": "Evidence for every why", "icon": "clipboard", "with": 2},
        {"label": "People are a clue", "icon": "person", "with": 3}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Operator forgot", "sub": "Not enough", "icon": "person", "with": "example"},
            {"label": "Check the feeder and sequence", "sub": "Facts", "icon": "search", "with": "example"}]}},
    "p03": {"type": "doc", "items": [
        {"label": "Problem statement · Line 2", "icon": "label", "with": 0},
        {"label": "What: charging failure at final test", "icon": "power", "with": 1},
        {"label": "When: after the 11:00 fixture change", "icon": "clock", "with": 1},
        {"label": "How many: 21 of 700 phones (3%)", "icon": "count", "with": 1},
        {"label": "Last known good: under 0.5%", "icon": "check", "with": 2}]},
    "p04": {"type": "flow", "items": [
        {"label": "Protect the customer", "icon": "shield", "with": 0},
        {"label": "Find the last known good", "icon": "search", "with": 1},
        {"label": "Hold stock: floor and system", "icon": "lock", "with": 2},
        {"label": "Reconcile every unit", "icon": "count", "tone": "good", "with": 3}]},
    "p05": {"type": "icons", "items": [
        {"label": "Failed vs known-good", "icon": "scale", "with": 0},
        {"label": "Settings, versions, lots", "icon": "gear", "with": 1},
        {"label": "Preserve the evidence", "icon": "camera", "with": 2},
        {"label": "Saw · source · meaning", "icon": "clipboard", "with": 3}]},
    "p06": {"type": "icons", "items": [
        {"label": "Start from the event", "icon": "search", "with": 0},
        {"label": "Each arrow: a claim to check", "icon": "check", "with": 1},
        {"label": "Facts, not labels", "icon": "cross", "tone": "bad", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Wrong carton label", "icon": "label", "tone": "bad", "with": "example"},
            {"label": "Old print job", "icon": "sequence", "with": "example"},
            {"label": "Software allowed it", "icon": "chip", "with": "example"},
            {"label": "Printer not linked to the scan", "icon": "barcode", "tone": "good", "with": "example"}]}},
    "p07": {"type": "icons", "items": [
        {"label": "Occurrence", "sub": "How it was made", "icon": "wrench", "with": 0},
        {"label": "Escape", "sub": "Why nobody caught it", "icon": "search", "with": 1},
        {"label": "System", "sub": "Why controls missed it", "icon": "gear", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Fixture allows partial seating", "sub": "Occurrence", "icon": "pin", "tone": "bad", "with": "example"},
            {"label": "Final test misses intermittent contact", "sub": "Escape", "icon": "test", "tone": "bad", "with": "example"},
            {"label": "A fix for each", "icon": "check", "tone": "good", "with": 3}]}},
    "p08": {"type": "icons", "items": [
        {"label": "Fishbone: 6 groups", "icon": "gear", "with": 0},
        {"label": "Pareto: rank by count", "icon": "chartUp", "with": 1},
        {"label": "Rare safety risks", "icon": "warning", "tone": "bad", "with": 2},
        {"label": "Guesses, not proof", "icon": "search", "with": 3}],
        "then": {"type": "bars", "label": "", "note": "Top two = 65% of defects", "with": "example", "items": [
            {"label": "Type 1", "value": 40, "tone": "bad", "with": "example"},
            {"label": "Type 2", "value": 25, "tone": "bad", "with": "example"},
            {"label": "Type 3", "value": 15, "with": "example"},
            {"label": "Type 4", "value": 12, "with": "example"},
            {"label": "Other", "value": 8, "with": "example"}]}},
    "p09": {"type": "steps", "items": [
        {"label": "Predict the change", "with": 0}, {"label": "Fix other factors", "with": 1},
        {"label": "Test good and bad", "with": 2}, {"label": "Across shifts", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Worn pins", "sub": "Failures followed", "icon": "pin", "with": "example"},
            {"label": "Good pins", "sub": "Same parts passed", "icon": "check", "with": "example"}]}},
    "p10": {"type": "ladder", "top": "STRONGEST", "bottom": "WEAKEST", "items": [
        {"label": "Keyed fixture, interlock", "icon": "key", "with": 1},
        {"label": "Presence sensor", "icon": "sensor", "with": 1},
        {"label": "Independent escape check", "icon": "search", "with": 2},
        {"label": "Retraining, reminders", "icon": "warning", "tone": "bad", "with": "example"}]},
    "p11": {"type": "icons", "items": [
        {"label": "Known-good", "icon": "check", "tone": "good", "with": 1},
        {"label": "Known-bad", "icon": "cross", "tone": "bad", "with": 1},
        {"label": "Boundary samples", "icon": "scale", "with": 1},
        {"label": "Recurrence and yield", "icon": "chartUp", "with": 2}],
        "then": {"type": "doc", "with": "example", "items": [
            {"label": "Closure rule · Line 2", "icon": "label", "with": "example"},
            {"label": "Zero repeats in 10 production days", "icon": "calendar", "with": "example"},
            {"label": "Challenge tests passed", "icon": "test", "with": "example"},
            {"label": "Every suspect unit accounted for", "icon": "count", "with": "example"},
            {"label": "Quality signs it off", "icon": "person", "with": "example"}]}},
    "p12": {"type": "icons", "items": [
        {"label": "Speed and results", "icon": "clock", "with": 0},
        {"label": "Leading: fast containment", "icon": "shield", "with": 1},
        {"label": "Lagging: defects, repeats", "icon": "chartDown", "with": 2},
        {"label": "Stable definitions", "icon": "scale", "with": 3}],
        "then": {"type": "compare", "before": {"label": "Before", "value": 50}, "after": {"label": "After", "value": 15},
                 "unit": "charging defects, same volume", "note": "A 70% drop · 4-month payback", "with": "example"}},
    "p13": {"type": "flow", "items": [
        {"label": "Phone or tester?", "icon": "search", "with": 0},
        {"label": "Second tester: still failed", "icon": "test", "with": 1},
        {"label": "Worn assembly-fixture pin, no replacement interval", "icon": "pin", "tone": "bad", "with": 2},
        {"label": "New pins, life limits, setup check", "icon": "check", "tone": "good", "with": 3}]},
    "p14": {"type": "icons", "items": [
        {"label": "Set-top box", "sub": "HDMI, firmware, tester", "icon": "chip", "with": 1},
        {"label": "Audio device", "sub": "Kit, sequence, scans", "icon": "wave", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Kit skipped the remote", "icon": "tray", "tone": "bad", "with": "example"},
            {"label": "Carton closed, no remote scan", "icon": "box", "tone": "bad", "with": "example"},
            {"label": "Spread the proven fix", "icon": "sequence", "tone": "good", "with": 3}]}},
    "p15": {"type": "timeline", "items": [
        {"label": "Triggers, roles, templates", "sub": "Days 1–30", "icon": "clipboard", "with": 1},
        {"label": "Investigate, test hypotheses", "sub": "31–60", "icon": "search", "with": 2},
        {"label": "Challenge, update, spread", "sub": "61–90", "icon": "chartUp", "with": 3}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p07",
        "question": "Final test didn't detect a half-seated battery connector. What kind of cause is that?",
        "options": ["Occurrence cause", "Escape cause", "System cause"],
        "correct": 1,
        "explanation": "The defect was made earlier (occurrence). The escape cause explains why the detection "
                       "barrier — here, final test — didn't catch it.",
        "q_script": "Swali fupi. Jaribio la mwisho halikugundua kiunganishi cha betri kilichokaa nusu. Ni "
                    "chanzo cha aina gani? Fikiria kidogo.",
        "a_script": "Ni chanzo cha kuponyoka. Kasoro ilitokea mapema. Kuponyoka kunaeleza kwa nini ukaguzi "
                    "haukuigundua.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "30 cartons got wrong labels and someone says “operator error”. What should the team do "
                    "FIRST?",
        "options": ["Retrain the operator and close it", "Contain suspect cartons, then ask why the process allowed it",
                    "Put a reminder sign at packing"],
        "correct": 1,
        "explanation": "Contain first, then find why the process allowed a wrong label at all. Retraining or a "
                       "sign relies on memory, so it rarely stops a repeat.",
        "q_script": "Moja zaidi, na hili ni tukio. Katoni thelathini zilipata lebo mbaya, na mtu anasema ni "
                    "kosa la mwendeshaji. Timu ifanye nini kwanza? Fikiria.",
        "a_script": "Zuia katoni zenye shaka kwanza. Kisha uliza kwa nini mfumo ulikubali lebo mbaya. Mafunzo "
                    "au bango hutegemea kumbukumbu, hivyo huzuia kujirudia mara chache.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
