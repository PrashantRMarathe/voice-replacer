"""zero_defects in Swahili, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Swahili neural female voice (sw-KE-ZuriNeural).

  bash tools/build_hindi.sh zero_defects_sw --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "zd_sw"
NAME = "zero_defects_sw"
LANG = "sw"
VOICE = "sw-KE-ZuriNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Swahili script for the voice. Longest first.
SPOKEN = {
    "Zero Defects": "ziro difekti",
    "Poka Yoke": "Poka Yoke",
    "Crosby": "Krosbi",
    "Jidoka": "Jidoka",
    "Andon": "Andon",
    "PFMEA": "pii efu emu ii ei",
    "DPMO": "dii pii emu ou",
    "Cpk": "sii pii kei",
    "PPM": "pii pii emu",
    "FPY": "efu pii wai",
    "SOP": "esi ou pii",
    "SKU": "esi kei yuu",
    "Cp": "sii pii",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Kiunganishi kimoja, kilichokaa vibaya. Kilipita kila ukaguzi wa macho. Kisha simu mia "
    "nne zilirudi kwa marekebisho. Unalijua hili? Katika somo hili, utajifunza Zero Defects. "
    "Utaona jinsi ya kupima ubora kwa uaminifu, na kufanya makosa kama hayo yasiwezekane. "
    "Tutamfuata Priya, mhandisi wa laini ya kuunganisha simu, anapofanya hivyo hasa."
)
OUTRO_SCRIPT = (
    "Basi, mambo matatu ya kukumbuka. Zuia kasoro, usizikague tu. Pima kwa uaminifu, kwa "
    "ufafanuzi wazi. Na kitu kikishindwa, rekebisha mfumo, si mtu. Hatua yako ya wiki hii. "
    "Chagua kasoro moja inayorudi mara kwa mara kwenye laini yako, na uliza jinsi ya kuifanya "
    "isiwezekane. Kazi nzuri kwa kumaliza somo hili, na kozi nzima, kutoka A hadi Z. Sasa "
    "nenda ufanye uboreshaji mmoja kwenye laini yako."
)

# Each page: title, 2-5 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "Meaning & Philosophy",
        "points": [("Every defect is preventable", "inachukulia kila kasoro kuwa inazuilika"),
                   ("Right the first time", "Unalenga kila kipande"),
                   ("Design and control the process", "Kwa kubuni na kudhibiti"),
                   ("A discipline, not a promise", "Ni nidhamu")],
        "example": "Priya's line: a station now confirms the connector is seated before electrical test.",
        "example_cue": "Kwenye laini ya Priya",
        "script": "Wazo kuu ni hili. Zero Defects inachukulia kila kasoro kuwa inazuilika, si gharama ya "
                  "kawaida ya biashara. Unalenga kila kipande kiwe sahihi mara ya kwanza. Vipi? Kwa kubuni "
                  "na kudhibiti mchakato vizuri. Ni nidhamu, si ahadi kwamba hakuna kitakachoharibika. "
                  "Kwenye laini ya Priya, kituo sasa kinathibitisha kiunganishi kimekaa kabla ya jaribio la "
                  "umeme. Basi wazo hili lilitoka wapi?",
    },
    {
        "key": "p02", "num": 2, "title": "History & Business Value",
        "points": [("Crosby, 1960s: quality = meeting requirements", "Philip Crosby aliifanya"),
                   ("Lean adds built-in quality & mistake-proofing", "Lean ya kisasa inaongeza"),
                   ("Fix the system, not the person", "unarekebisha mfumo"),
                   ("Leaders remove barriers; operators stop & react", "Viongozi wanaondoa vizuizi")],
        "example": "To win leaders' support, you need to show the money.",
        "example_cue": "Lakini ili kupata uungwaji huo",
        "script": "Philip Crosby aliifanya Zero Defects ijulikane miaka ya elfu moja mia tisa na sitini. "
                  "Ufafanuzi wake ni rahisi. Ubora ni kutimiza mahitaji yaliyo wazi. Lean ya kisasa "
                  "inaongeza ubora uliojengwa ndani, kazi sanifu na kuzuia makosa. Badiliko kuu: kasoro "
                  "ikitokea, unarekebisha mfumo, si kumlaumu mtu. Viongozi wanaondoa vizuizi, waendeshaji "
                  "wanaaminiwa kusimama na kuchukua hatua. Lakini ili kupata uungwaji huo, onyesha pesa.",
    },
    {
        "key": "p03", "num": 3, "title": "Cost of Poor Quality",
        "points": [("Internal failure: scrap, rework, retest", "Hitilafu za ndani ni"),
                   ("External failure: warranty, returns", "Hitilafu za nje ni"),
                   ("Hidden: delays, handling, lost capacity", "Kisha gharama zilizofichika"),
                   ("Prevention costs far less", "Kuzuia kunagharimu kidogo sana")],
        "example": "Priya's line: 400 reworked phones = ₹32,000 of direct rework — before a single late "
                   "shipment.",
        "example_cue": "Mwezi uliopita, laini ya Priya",
        "script": "Ubora duni hugharimu zaidi ya unavyodhani. Hitilafu za ndani ni chakavu, marekebisho na "
                  "kupima upya. Hitilafu za nje ni madai ya dhamana na marejesho. Kisha gharama "
                  "zilizofichika: kuchelewa, kubeba zaidi na uwezo uliopotea. Mwezi uliopita, laini ya "
                  "Priya ilirekebisha simu mia nne. Ni rupia elfu thelathini na mbili za marekebisho tu, "
                  "kabla ya mzigo kuchelewa. Kuzuia kunagharimu kidogo sana. Basi unapimaje ubora unapotea "
                  "wapi?",
    },
    {
        "key": "p04", "num": 4, "title": "FTR, FPY & RTY",
        "points": [("First Time Right: no correction at all", "First Time Right ni"),
                   ("First Pass Yield: pass a step first time", "First Pass Yield ni"),
                   ("Rolled Throughput Yield: multiply every step", "Rolled Throughput Yield inazidisha")],
        "example": "Three stages at 98% each give only about 94% together.",
        "example_cue": "Hatua tatu za asilimia tisini na nane",
        "script": "Anza na vipimo vitatu vya mavuno. First Time Right ni kutimiza mahitaji bila marekebisho "
                  "yoyote. First Pass Yield ni sehemu ya vipande vinavyopita hatua mara ya kwanza. Rolled "
                  "Throughput Yield inazidisha mavuno ya kila hatua. Mtego ni huu. Hatua tatu za asilimia "
                  "tisini na nane kila moja zinasikika vizuri. Pamoja, zinatoa takriban asilimia tisini na "
                  "nne tu. Hatua gani kwenye laini yako inashusha jumla kimyakimya?",
    },
    {
        "key": "p05", "num": 5, "title": "PPM, DPMO & Targets",
        "points": [("PPM: defective units per million", "PPM inahesabu"),
                   ("DPMO: defects per million opportunities", "DPMO inahesabu"),
                   ("Report sample size and scope", "Daima ripoti ukubwa wa sampuli"),
                   ("Never compare PPM with DPMO", "Na usilinganishe")],
        "example": "Priya found 25 bad phones in 50,000 = 500 PPM.",
        "example_cue": "Priya alipata simu ishirini na tano",
        "script": "Viwango vya kasoro vinahitaji kigawanyo sahihi. PPM inahesabu vipande vyenye kasoro kwa "
                  "milioni. DPMO inahesabu kasoro kwa kila fursa milioni. Kwa hiyo kwanza fafanua fursa za "
                  "kila kipande. Priya alipata simu ishirini na tano mbovu kati ya elfu hamsini. Hiyo ni "
                  "PPM mia tano. Daima ripoti ukubwa wa sampuli na wigo. Na usilinganishe kamwe PPM na "
                  "DPMO. Sasa, unazuiaje kasoro zisitengenezwe kabisa?",
    },
    {
        "key": "p06", "num": 6, "title": "Quality at Source",
        "points": [("Every operation owns its output", "kila operesheni inamiliki"),
                   ("Next station = your customer", "Kituo kinachofuata"),
                   ("Check inputs and setup, follow the SOP", "Kagua pembejeo"),
                   ("Wrong? Stop, segregate, escalate", "Kitu kikionekana si sawa")],
        "example": "Set-top box line: operators check the thermal pad and screw torque before a unit moves "
                   "on.",
        "example_cue": "Kwenye laini ya king'amuzi",
        "script": "Ubora kwenye chanzo unamaanisha kila operesheni inamiliki matokeo yake. Kituo "
                  "kinachofuata ni mteja wako. Kagua pembejeo na mpangilio kwanza, kisha fuata SOP ya sasa. "
                  "Kitu kikionekana si sawa, simama, tenganisha na peleka juu. Usikipitishe. Kwenye laini "
                  "ya king'amuzi jirani, waendeshaji hukagua pedi ya joto na nguvu ya skrubu kabla kipande "
                  "hakijasonga. Ukaguzi wa baadaye hauwezi kuokoa mchakato usio thabiti. Na watu wakikosea?",
    },
    {
        "key": "p07", "num": 7, "title": "Poka Yoke",
        "points": [("Poka Yoke = mistake-proofing", "Inamaanisha kuzuia makosa"),
                   ("Make errors impossible, or catch them", "Maumbo, vifungo na vihisi"),
                   ("Prevention beats a warning label", "Kuzuia kunashinda lebo ya onyo"),
                   ("Challenge with good & bad samples", "Jaribu kila kifaa")],
        "example": "Priya's battery-connector fixture only fits one way; the phone can't move on until the "
                   "check is recorded.",
        "example_cue": "Priya aliongeza fixture",
        "script": "Hapo ndipo Poka Yoke inapoingia. Inamaanisha kuzuia makosa. Maumbo, vifungo na vihisi "
                  "ama hufanya kosa lisiwezekane, ama hulinasa papo hapo. Kuzuia kunashinda lebo ya onyo, "
                  "kwa sababu maonyo hutegemea kumbukumbu. Priya aliongeza fixture ya kiunganishi cha betri "
                  "inayoingia upande mmoja tu. Simu haiwezi kuendelea hadi ukaguzi urekodiwe. Jaribu kila "
                  "kifaa kwa sampuli nzuri na mbovu, kila zamu. Basi nini hutokea kitu kikiharibika bado?",
    },
    {
        "key": "p08", "num": 8, "title": "Jidoka, Andon & Response",
        "points": [("Jidoka: the process stops itself", "Jidoka inamaanisha"),
                   ("Andon makes the problem visible", "Ishara ya Andon"),
                   ("Clear stop criteria, a named owner", "Unahitaji vigezo wazi vya kusimamisha"),
                   ("Restart only when the cause is controlled", "unaanza tena pale tu")],
        "example": "An audio tester flags repeated channel imbalance: the line stops and suspect units are "
                   "held.",
        "example_cue": "Fikiria kipima sauti",
        "script": "Jidoka inamaanisha mchakato hugundua hali isiyo ya kawaida na kujisimamisha. Ishara ya "
                  "Andon huonyesha tatizo, watu sahihi wajibu haraka. Unahitaji vigezo wazi vya "
                  "kusimamisha, na mwenye jukumu wa kila mwito wa Andon. Fikiria kipima sauti kikiripoti "
                  "kutolingana kwa chaneli kila mara. Laini inasimama, vipande vya shaka vinazuiwa. Fixture "
                  "hukaguliwa, unaanza tena pale tu chanzo kikidhibitiwa. Kusimama si kushindwa. Kuficha "
                  "tatizo ndiko.",
    },
    {
        "key": "p09", "num": 9, "title": "Standard Work & Audits",
        "points": [("Standard work: best, safest method", "Kwa kazi sanifu"),
                   ("Verify the first unit after changeover", "thibitisha kipande cha kwanza"),
                   ("Layered audits confirm controls", "Kisha ukaguzi wa ngazi nyingi"),
                   ("Audit controls, not paperwork", "Kagua udhibiti")],
        "example": "Firmware release needs the approved image, a recipe match and a checksum.",
        "example_cue": "Kwenye kituo cha firmware",
        "script": "Sasa unadumishaje matokeo mazuri? Kwa kazi sanifu. Ni njia bora na salama zaidi ya sasa, "
                  "pamoja na ukaguzi, mipangilio na ufuatiliaji. Iweke ionekane, thibitisha kipande cha "
                  "kwanza baada ya kila changeover. Kisha ukaguzi wa ngazi nyingi huthibitisha udhibiti "
                  "muhimu bado unafanya kazi. Kagua udhibiti, si makaratasi. Kwenye kituo cha firmware, "
                  "kutoa kunahitaji picha iliyoidhinishwa, mapishi sahihi na checksum. Lakini mchakato "
                  "wenyewe ni thabiti vipi?",
    },
    {
        "key": "p10", "num": 10, "title": "SPC & Process Capability",
        "points": [("SPC: normal variation vs real signals", "Unatenganisha tofauti za kawaida"),
                   ("Cp: spread vs specification", "Cp inalinganisha"),
                   ("Cpk: also checks centering", "Cpk pia inakagua"),
                   ("Only with a stable process & calibrated gauge", "Zote zina maana tu")],
        "example": "Screw torque on Priya's line: tight, centered variation gives Cpk ≈ 1.33. That's "
                   "capable.",
        "example_cue": "Chukua nguvu ya skrubu",
        "script": "Udhibiti wa Mchakato kwa Takwimu unajibu hilo. Unatenganisha tofauti za kawaida na "
                  "ishara halisi zinazohitaji hatua. Cp inalinganisha upana wa mchakato na vipimo "
                  "vinavyotakiwa. Cpk pia inakagua kama mchakato uko katikati. Zote zina maana tu mchakato "
                  "ukiwa thabiti na kipimo kimesawazishwa. Chukua nguvu ya skrubu kwenye laini ya Priya. "
                  "Kwa tofauti ndogo iliyo katikati, Cpk ni karibu moja nukta tatu tatu. Mchakato una "
                  "uwezo. Lakini unaonaje hatari zikija?",
    },
    {
        "key": "p11", "num": 11, "title": "PFMEA & Control Plans",
        "points": [("PFMEA: how each step can fail, and why", "Inauliza kila hatua"),
                   ("Control Plan turns it into real checks", "Kisha Mpango wa Udhibiti"),
                   ("Method · frequency · owner · reaction", "Kila ukaguzi una mbinu"),
                   ("Update both after real failures", "Sasisha vyote viwili")],
        "example": "Missing insulation pad can cause a short → presence interlock + stop-and-hold rule.",
        "example_cue": "Kwenye kifaa cha sauti",
        "script": "Tumia FMEA ya Mchakato. Inauliza kila hatua itashindwaje, kwa nini, na nini huzuia au "
                  "hugundua. Kisha Mpango wa Udhibiti huigeuza kuwa ukaguzi halisi. Kila ukaguzi una mbinu, "
                  "marudio, mwenye jukumu na jibu. Kwenye kifaa cha sauti, pedi ya kuhami ikikosekana "
                  "huweza kuleta shoti. Hivyo FMEA huleta kifungo cha uwepo na kanuni wazi ya kusimama na "
                  "kuzuia. Sasisha vyote viwili kila hitilafu halisi ikikufundisha.",
    },
    {
        "key": "p12", "num": 12, "title": "Root Cause Analysis",
        "points": [("Define the problem precisely", "unaanza kwa kufafanua"),
                   ("Contain suspect stock first", "Kwanza zuia bidhaa"),
                   ("Facts, five whys, controlled tests", "Kisha tumia ukweli"),
                   ("Why did it happen? Why wasn't it stopped?", "Suluhisho lijibu")],
        "example": "Priya's team traced their charging failures to loose connector seating.",
        "example_cue": "Timu ya Priya ilifuatilia",
        "script": "Na hitilafu zitakufundisha, ukichimba vizuri. Uchambuzi wa chanzo kikuu unaanza kwa "
                  "kufafanua tatizo kwa usahihi. Kwanza zuia bidhaa za shaka. Kisha tumia ukweli, kwa nini "
                  "tano na majaribio ya kudhibitiwa, si dhana. Suluhisho lijibu maswali mawili. Kwa nini "
                  "kasoro ilitokea? Na kwa nini udhibiti wetu haukuizuia? Timu ya Priya ilifuatilia "
                  "hitilafu za kuchaji hadi kiunganishi kilicholegea. Tuone walichofanya.",
    },
    {
        "key": "p13", "num": 13, "title": "Case Study: Mobile Phone",
        "points": [("1,200 of 40,000 failed: 3%", "Simu elfu moja mia mbili kati ya elfu arobaini"),
                   ("Data split by lot, fixture, station, shift", "Timu iligawa data"),
                   ("Keyed fixture + automatic seating check", "Kwa hiyo walijaribu"),
                   ("FMEA and SOP updated", "Walisasisha FMEA")],
        "example": "Failures fell to 0.5% — an 83% reduction.",
        "example_cue": "Hitilafu zilishuka hadi nusu",
        "script": "Kisa cha Priya ni hiki. Simu elfu moja mia mbili kati ya elfu arobaini zilishindwa "
                  "jaribio la kwanza la kuchaji. Hiyo ni asilimia tatu. Timu iligawa data kwa loti ya "
                  "kiunganishi, fixture, kituo na zamu. Mwelekeo ulionyesha fixture. Kwa hiyo walijaribu "
                  "fixture yenye ufunguo na ukaguzi otomatiki wa kukaa. Hitilafu zilishuka hadi nusu "
                  "asilimia. Punguzo la asilimia themanini na tatu. Nini kiliifanya idumu? Walisasisha FMEA "
                  "na SOP.",
    },
    {
        "key": "p14", "num": 14, "title": "Set-Top Box & Audio",
        "points": [("Same thinking, tailored controls", "Rekebisha tu udhibiti"),
                   ("Set-top box: firmware matched to SKU", "Kwa hiyo linganisha firmware"),
                   ("Audio: keyed connectors, golden units", "Viunganishi vyenye ufunguo"),
                   ("Packing: serial matched to carton", "Wakati wa kufunga")],
        "example": "Set-top box: firmware, power, labels. Audio: polarity, sealing, channel balance.",
        "example_cue": "Kasoro za king'amuzi mara nyingi",
        "script": "Fikra hii inafaa kila aina ya bidhaa. Rekebisha tu udhibiti. Kasoro za king'amuzi mara "
                  "nyingi ni firmware, umeme na lebo. Kwa hiyo linganisha firmware na SKU, zuia upakiaji "
                  "mbaya. Vifaa vya sauti hushindwa kwa polariti ya spika, kuziba na usawa wa chaneli. "
                  "Viunganishi vyenye ufunguo na ukaguzi wa kielelezo huyatatua. Wakati wa kufunga, mfumo "
                  "hulinganisha kila serial na katoni yake. Ungelinda nini kwanza kwenye laini yako?",
    },
    {
        "key": "p15", "num": 15, "title": "KPIs & 90-Day Roadmap",
        "points": [("Lagging: FPY, PPM, cost of poor quality", "Fuatilia matokeo ya nyuma"),
                   ("Leading: challenge tests, audit scores", "Pia fuatilia udhibiti wa mbele"),
                   ("Days 1–30: baseline and contain", "Siku thelathini za kwanza"),
                   ("Days 31–60: root causes, pilot Poka Yoke", "Thelathini zinazofuata"),
                   ("Days 61–90: verify gains, deploy everywhere", "Thelathini za mwisho")],
        "example": "Last 30 days: verify the gains and deploy them on every line.",
        "example_cue": "Thelathini za mwisho",
        "script": "Mwisho, ifanye sehemu ya usimamizi wa kila siku. Fuatilia matokeo ya nyuma, kama FPY, "
                  "PPM na gharama ya ubora duni. Pia fuatilia udhibiti wa mbele, kama majaribio ya vifungo "
                  "na alama za ukaguzi. Huu ni mpango rahisi wa siku tisini. Siku thelathini za kwanza, "
                  "weka msingi na zuia. Thelathini zinazofuata, tafuta vyanzo, jaribu Poka Yoke. Thelathini "
                  "za mwisho, thibitisha mafanikio na yaeneze kila laini.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Every defect preventable", "icon": "shield", "with": 0},
        {"label": "Right the first time", "icon": "check", "tone": "good", "with": 1},
        {"label": "Design the process", "icon": "gear", "with": 2},
        {"label": "A discipline", "icon": "clipboard", "with": 3}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Connector seated?", "icon": "sensor", "with": "example"},
            {"label": "Then electrical test", "icon": "test", "tone": "good", "with": "example"}]}},
    "p02": {"type": "timeline", "items": [
        {"label": "Quality = meeting requirements", "sub": "Crosby, 1960s", "icon": "clipboard", "with": 0},
        {"label": "Built-in quality, mistake-proofing", "sub": "Modern Lean", "icon": "key", "with": 1},
        {"label": "Fix the system, not the person", "sub": "Today", "icon": "gear", "with": 2}]},
    "p03": {"type": "icons", "items": [
        {"label": "Internal", "sub": "Scrap, rework, retest", "icon": "trash", "tone": "bad", "with": 0},
        {"label": "External", "sub": "Warranty, returns", "icon": "box", "tone": "bad", "with": 1},
        {"label": "Hidden", "sub": "Delays, handling, capacity", "icon": "clock", "tone": "bad", "with": 2}],
        "then": {"type": "stat", "value": 32000, "prefix": "₹", "icon": "wrench", "label": "of direct rework",
                 "unit": "400 phones reworked in one month", "with": "example"}},
    "p04": {"type": "icons", "items": [
        {"label": "First Time Right", "sub": "No correction at all", "icon": "check", "with": 0},
        {"label": "First Pass Yield", "sub": "Pass a step first time", "icon": "test", "with": 1},
        {"label": "Rolled Throughput Yield", "sub": "Multiply every step", "icon": "sequence", "with": 2}],
        "then": {"type": "bars", "label": "", "note": "98% × 98% × 98% ≈ 94%", "suffix": "%", "with": "example", "items": [
            {"label": "Stage 1", "value": 98, "with": "example"},
            {"label": "Stage 2", "value": 98, "with": "example"},
            {"label": "Stage 3", "value": 98, "with": "example"},
            {"label": "Together", "value": 94, "tone": "bad", "with": "example"}]}},
    "p05": {"type": "versus", "items": [
        {"label": "PPM", "sub": "Defective units per million", "icon": "count", "with": 0},
        {"label": "DPMO", "sub": "Defects per million opportunities", "icon": "search", "with": 1}],
        "then": {"type": "stat", "value": 500, "suffix": " PPM", "icon": "count", "label": "25 bad phones in 50,000",
                 "unit": "Always report sample size and scope", "with": "example"}},
    "p06": {"type": "flow", "items": [
        {"label": "Own your output", "icon": "hand", "with": 0},
        {"label": "Next station = customer", "icon": "person", "with": 1},
        {"label": "Inputs, setup, SOP", "icon": "clipboard", "with": 2},
        {"label": "Stop, segregate, escalate", "icon": "warning", "tone": "bad", "with": 3}]},
    "p07": {"type": "ladder", "top": "STRONGEST", "bottom": "WEAKEST", "items": [
        {"label": "Make it impossible", "icon": "key", "with": 1},
        {"label": "Catch it instantly", "icon": "sensor", "with": 1},
        {"label": "Warning label", "icon": "warning", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Fixture fits one way", "icon": "shape", "with": "example"},
            {"label": "Check recorded", "icon": "clipboard", "with": "example"},
            {"label": "Only then the phone moves on", "icon": "check", "tone": "good", "with": "example"}]}},
    "p08": {"type": "flow", "items": [
        {"label": "Abnormality detected", "sub": "Jidoka", "icon": "sensor", "with": 0},
        {"label": "Andon: make it visible", "icon": "warning", "with": 1},
        {"label": "Stop, hold suspects", "icon": "lock", "tone": "bad", "with": "example"},
        {"label": "Restart when controlled", "icon": "check", "tone": "good", "with": 3}]},
    "p09": {"type": "doc", "items": [
        {"label": "Standard work · Firmware station", "icon": "label", "with": 0},
        {"label": "First unit verified after changeover", "icon": "check", "with": 1},
        {"label": "Approved image + recipe match", "icon": "chip", "with": "example"},
        {"label": "Checksum before release", "icon": "lock", "with": "example"},
        {"label": "Layered audit: controls, not paperwork", "icon": "search", "with": 3}]},
    "p10": {"type": "icons", "items": [
        {"label": "Noise vs real signal", "icon": "wave", "with": 0},
        {"label": "Cp: spread vs spec", "icon": "scale", "with": 1},
        {"label": "Cpk: centered too", "icon": "pin", "with": 2},
        {"label": "Stable process, calibrated gauge", "icon": "gear", "with": 3}],
        "then": {"type": "stat", "value": 1.33, "decimals": 2, "icon": "screw", "label": "Cpk on screw torque",
                 "unit": "Tight, centered variation: capable", "with": "example"}},
    "p11": {"type": "flow", "items": [
        {"label": "PFMEA: how it can fail", "icon": "search", "with": 0},
        {"label": "Control Plan: real checks", "icon": "clipboard", "with": 1},
        {"label": "Method · frequency · owner · reaction", "icon": "person", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Missing insulation pad", "sub": "Can cause a short", "icon": "warning", "tone": "bad", "with": "example"},
            {"label": "Presence interlock", "icon": "sensor", "with": "example"},
            {"label": "Stop-and-hold rule", "icon": "lock", "tone": "good", "with": "example"}]}},
    "p12": {"type": "flow", "items": [
        {"label": "Define precisely", "icon": "clipboard", "with": 0},
        {"label": "Contain suspect stock", "icon": "lock", "with": 1},
        {"label": "Facts, five whys, tests", "icon": "test", "with": 2},
        {"label": "Why made? Why not stopped?", "icon": "search", "tone": "good", "with": 3}]},
    "p13": {"type": "stat", "value": 3, "suffix": "%", "icon": "power", "label": "failed the first charging test",
            "unit": "1,200 of 40,000 phones", "with": 0,
            "then": {"type": "compare", "before": {"label": "Before", "value": 3}, "after": {"label": "After", "value": 0.5},
                     "decimals": 1, "suffix": "%", "unit": "phones failing the first charging test",
                     "note": "An 83% reduction", "with": "example"}},
    "p14": {"type": "icons", "items": [
        {"label": "Set-top box", "sub": "Firmware matched to SKU", "icon": "chip", "with": 1},
        {"label": "Audio", "sub": "Keyed connectors, golden units", "icon": "wave", "with": 2},
        {"label": "Packing", "sub": "Serial matched to carton", "icon": "barcode", "with": 3}]},
    "p15": {"type": "timeline", "items": [
        {"label": "Baseline and contain", "sub": "Days 1–30", "icon": "lock", "with": 2},
        {"label": "Root causes, pilot Poka Yoke", "sub": "31–60", "icon": "search", "with": 3},
        {"label": "Verify gains, deploy everywhere", "sub": "61–90", "icon": "chartUp", "with": 4}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "970 of 1,000 units pass the first test with no rework. What is the First Pass Yield?",
        "options": ["3%", "97%", "9.7 per unit"],
        "correct": 1,
        "explanation": "FPY = first-pass accepted ÷ total = 970 ÷ 1,000 = 97%. It counts only the units that "
                       "passed the first time, with no rework.",
        "q_script": "Swali fupi. Vipande mia tisa na sabini kati ya elfu moja vinapita jaribio la kwanza bila "
                    "marekebisho. First Pass Yield ni ngapi? Fikiri kidogo.",
        "a_script": "Ni asilimia tisini na saba. First Pass Yield huhesabu tu vipande vilivyopita mara ya "
                    "kwanza, ikigawanywa kwa jumla.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "An audio line finds reversed speaker polarity on 30 units this shift. What should the "
                    "team do FIRST?",
        "options": ["Retrain the operator and carry on", "Stop, contain suspect units, then find the root cause",
                    "Add a warning label to the speaker", "Increase final inspection"],
        "correct": 1,
        "explanation": "Contain first: stop and hold suspect units back to the last good point. Then find the "
                       "root cause and prevent it, e.g. with a keyed polarity connector. Blame, labels and extra "
                       "inspection don't stop it recurring.",
        "q_script": "Moja zaidi, na hili ni tukio. Laini ya sauti inagundua polariti ya spika iliyogeuzwa "
                    "kwenye vipande thelathini zamu hii. Timu ifanye nini kwanza? Fikiria.",
        "a_script": "Simamisha na zuia vipande vya shaka kwanza. Kisha tafuta chanzo kikuu, kizuie, mfano kwa "
                    "kiunganishi cha polariti chenye ufunguo. Lawama, lebo na ukaguzi wa ziada havitazuia "
                    "kurudi kwake.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
