"""next_inspection in Swahili, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Swahili neural female voice (sw-KE-ZuriNeural).

  bash tools/build_hindi.sh next_inspection_sw --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "ni_sw"
NAME = "next_inspection_sw"
LANG = "sw"
VOICE = "sw-KE-ZuriNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Swahili script for the voice. Longest first.
SPOKEN = {
    "One Point Lesson": "wan pointi lesoni",
    "Next Inspection": "neksti inspekshon",
    "Poka Yoke": "Poka Yoke",
    "Pareto": "Pareto",
    "Jidoka": "Jidoka",
    "Andon": "Andon",
    "FMEA": "efu emu ii ei",
    "CTQ": "sii tii kyuu",
    "SOP": "esi ou pii",
    "SMT": "esi emu tii",
    "PCB": "pii sii bii",
    "MSA": "emu esi ei",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Kiunganishi kimoja kilicholegea, kituo cha tatu. Hakuna aliyeona. Kilipita vituo vinne "
    "zaidi, jaribio la mwisho na kufungashwa. Kisha mteja akafungua boksi. Unalijua hili? "
    "Katika somo hili, utajifunza Next Inspection. Utaona jinsi kila mchakato unavyolinda "
    "unaofuata, na kunasa kasoro zinapoanzia. Tutamfuata Anita, mhandisi wa ubora kwenye "
    "laini ya kamera za usalama, akifanya hivyo hasa."
)
OUTRO_SCRIPT = (
    "Basi, mambo matatu ya kukumbuka. Usitengeneze, usipitishe, na usikubali kasoro. Kagua "
    "pointi muhimu mapema kadri uwezavyo, na chukua hatua haraka. Na sogeza udhibiti juu, "
    "kuelekea kuzuia. Zoezi lako la wiki hii. Chagua makabidhiano moja kwenye laini yako, na "
    "andika mchakato unaofuata unahitaji nini kutoka kwake. Kazi nzuri kwa kumaliza somo "
    "hili. Ijayo, utajifunza One Point Lesson."
)

# One story thread: Anita's security-camera line. Assembly -> firmware -> test ->
# packing. Loose connectors and wrong labels were escaping downstream.
# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Next Inspection Is",
        "points": [("Each process protects the next one", "kila mchakato unalinda"),
                   ("Confirm critical points before hand-off", "Kabla ya kukabidhi kazi"),
                   ("Usitengeneze kasoro", "Usitengeneze kasoro"),
                   ("Don't pass a defect", "Usipitishe kasoro"),
                   ("Don't accept a defect", "Usikubali kasoro")],
        "example": "Anita's housing station now checks the connector lock first.",
        "example_cue": "Kwenye laini ya Anita",
        "script": "Wazo kuu ni hili. Next Inspection maana yake kila mchakato unalinda unaofuata. Kabla ya "
                  "kukabidhi kazi, thibitisha pointi muhimu. Na kituo kinachopokea hakikubali kasoro kimya "
                  "kimya. Kinairudisha mara moja. Kanuni tatu zinatosha. Usitengeneze kasoro. Usipitishe "
                  "kasoro. Usikubali kasoro. Kwenye laini ya Anita, kituo cha kasha sasa kinakagua kufuli "
                  "ya kiunganishi kwanza. Kwa nini hili ni muhimu sana?",
    },
    {
        "key": "p02", "num": 2, "title": "Why Catch It Early",
        "points": [("Defects cost more at every step", "Kasoro inakuwa ghali zaidi"),
                   ("Early detection = fast feedback", "Kugundua mapema pia"),
                   ("More inspection ≠ quality", "Ukaguzi zaidi hauleti")],
        "example": "Loose connector: seconds to fix at assembly → open, repair, retest after test → a return "
                   "at the customer.",
        "example_cue": "Kwenye uunganishaji, kiunganishi kilicholegea",
        "script": "Kasoro inakuwa ghali zaidi kila hatua. Kwenye uunganishaji, kiunganishi kilicholegea "
                  "kinarekebishwa kwa sekunde. Baada ya jaribio, unafungua kasha, unarekebisha na kujaribu "
                  "tena. Kwa mteja, ni kurudishwa, na jina lako kuharibika. Kugundua mapema pia hukupa "
                  "mrejesho wa haraka. Chanzo bado ni kipya, ni rahisi kukipata. Lakini tahadhari. Ukaguzi "
                  "zaidi hauleti ubora. Basi ukaguzi ufanyike wapi?",
    },
    {
        "key": "p03", "num": 3, "title": "Three Levels of Inspection",
        "points": [("Source: check the condition first", "Ukaguzi wa chanzo hukagua"),
                   ("Self: check your own output", "Kujikagua maana yake"),
                   ("Next process: check before accepting", "Ukaguzi wa mchakato unaofuata")],
        "example": "Anita's line: a sensor checks orientation, the assembler confirms the lock, the tester "
                   "confirms the model.",
        "example_cue": "Kwenye laini ya Anita",
        "script": "Kuna ngazi tatu. Ukaguzi wa chanzo hukagua hali inayoweza kuleta kasoro, kabla "
                  "haijatokea. Kujikagua maana yake unakagua kazi yako mwenyewe, pale ulipoifanya. Ukaguzi "
                  "wa mchakato unaofuata maana yake kituo kinachopokea hukagua kabla ya kukubali. Kwenye "
                  "laini ya Anita, sensa hukagua mwelekeo. Muunganishaji anathibitisha kufuli. Na mjaribu "
                  "anathibitisha modeli. Ngazi ipi ina nguvu zaidi? Iliyo karibu zaidi na chanzo.",
    },
    {
        "key": "p04", "num": 4, "title": "The Next Process Is My Customer",
        "points": [("The next process is your customer", "Mchakato unaofuata ni mteja wako"),
                   ("Right product, quantity, quality, label, timing", "Unahitaji bidhaa sahihi"),
                   ("Never knowingly pass an abnormal unit", "Usipitishe kwa kujua"),
                   ("Raise it through Andon", "Ripoti kupitia Andon")],
        "example": "Anita's assemblers asked the firmware team: what do you need from us?",
        "example_cue": "Waunganishaji wa Anita waliuliza",
        "script": "Chukulia kila makabidhiano kama mauzo. Mchakato unaofuata ni mteja wako. Unahitaji "
                  "bidhaa sahihi, idadi na ubora sahihi, na lebo na muda sahihi. Basi fuata SOP, na "
                  "thibitisha pointi zako muhimu. Usipitishe kwa kujua kipande chenye hitilafu. Ripoti "
                  "kupitia Andon badala yake. Waunganishaji wa Anita waliuliza tu timu ya firmware, "
                  "mnahitaji nini kutoka kwetu? Umewahi kuuliza mchakato wako unaofuata swali hilo?",
    },
    {
        "key": "p05", "num": 5, "title": "Leaders Make It Real",
        "points": [("Leaders back anyone who stops for quality", "Viongozi lazima wamuunge"),
                   ("Respond quickly when called", "Lazima wajibu"),
                   ("Record defects to learn, never to blame", "Na kasoro lazima zirekodiwe")],
        "example": "An operator stopped Anita's line for a cracked lens — her manager thanked her in front "
                   "of the team.",
        "example_cue": "Mwendeshaji aliposimamisha",
        "script": "Hiki ndicho kinachojenga au kuvunja Next Inspection. Viongozi wako. Watu wakisukumwa "
                  "kuendelea licha ya tatizo, ukaguzi unakuwa desturi tu. Viongozi lazima wamuunge mkono "
                  "yeyote anayesimama kwa ubora. Lazima wajibu haraka wanapoitwa. Na kasoro lazima "
                  "zirekodiwe ili kujifunza, si kulaumu. Mwendeshaji aliposimamisha laini ya Anita kwa "
                  "lenzi iliyopasuka, meneja wake alimshukuru mbele ya timu. Ingekuwaje kwenye laini yako?",
    },
    {
        "key": "p06", "num": 6, "title": "Choosing What to Inspect",
        "points": [("Choose checks by risk", "Basi chagua kwa hatari"),
                   ("Customer CTQ: function, safety, fit", "Anza na anachohisi mteja"),
                   ("FMEA and repeat escapes", "Kisha angalia FMEA yako"),
                   ("Where can a wrong part or label slip in?", "Uliza wapi kipande")],
        "example": "Anita chose four: connector lock, firmware version, housing seal and label.",
        "example_cue": "Anita alichagua nne",
        "script": "Huwezi kukagua kila kitu kwa uangalifu sawa. Basi chagua kwa hatari. Anza na anachohisi "
                  "mteja, kama utendaji, usalama na kutoshea. Hizo ni pointi zako za CTQ. Kisha angalia "
                  "FMEA yako, na kasoro zinazoendelea kutoroka. Uliza wapi kipande, mpangilio au lebo mbaya "
                  "kinaweza kuingia. Anita alichagua nne: kufuli ya kiunganishi, toleo la firmware, muhuri "
                  "wa kasha na lebo. Kwa hatari kubwa, zuia badala ya kukagua kwa macho. Lango zuri "
                  "hujengwaje?",
    },
    {
        "key": "p07", "num": 7, "title": "Designing an Inspection Gate",
        "points": [("Define good and bad, with samples", "Kwanza, eleza kizuri"),
                   ("Choose the method", "Kisha chagua njia"),
                   ("Set how often you check", "Weka unakagua mara ngapi"),
                   ("Decide the reaction in advance", "Na amua hatua")],
        "example": "Anita's seal gate: boundary samples on the bench and a red bin for rejects.",
        "example_cue": "Lango la muhuri la Anita",
        "script": "Lango zuri ni la haraka, wazi na gumu kurukwa. Kwanza, eleza kizuri na kibaya "
                  "kinavyoonekana, na sampuli za mpaka inapowezekana. Kisha chagua njia, geji, sensa, skani "
                  "au ukaguzi wa macho. Weka unakagua mara ngapi. Na amua hatua kabla kasoro haijatokea. "
                  "Lango la muhuri la Anita lina sampuli mezani, na pipa jekundu la vilivyokataliwa. Basi "
                  "nini hutokea lango linapopata kitu?",
    },
    {
        "key": "p08", "num": 8, "title": "The Reaction Plan",
        "points": [("Stop or signal with Andon", "Simamisha au ashiria kwa Andon"),
                   ("Identify defect, model, serial", "Tambua kasoro"),
                   ("Contain back to the last good unit", "Zuia vipande vyote"),
                   ("Correct, verify, prevent", "Rekebisha mchakato")],
        "example": "Wrong firmware at test: every unit since the last good check was held.",
        "example_cue": "Mjaribu wa Anita alipokuta",
        "script": "Jibu haraka, kwa mpangilio. Simamisha au ashiria kwa Andon. Tambua kasoro, modeli na "
                  "serial. Zuia vipande vyote hadi kizuri cha mwisho kinachojulikana. Rekebisha mchakato, "
                  "thibitisha kizuri cha kwanza kabla ya kuanza. Kisha tafuta chanzo, kizuie kisirudi. "
                  "Mjaribu wa Anita alipokuta firmware mbaya, vipande vyote tangu ukaguzi mzuri wa mwisho "
                  "vilizuiwa. Mpango hafifu huleta kuchelewa na mzigo mchanganyiko.",
    },
    {
        "key": "p09", "num": 9, "title": "Lean Tools That Help",
        "points": [("Poka Yoke stops the wrong part or step", "Poka Yoke huzuia"),
                   ("Jidoka and Andon stop and call help", "Jidoka na Andon"),
                   ("Standard work makes good and bad obvious", "Kazi sanifu na viwango"),
                   ("FMEA defines risks, audits check controls", "FMEA yako inaeleza")],
        "example": "Anita swapped a visual label check for a scan match — now the wrong label can't print.",
        "example_cue": "Anita aliweka skani",
        "script": "Next Inspection hufaulu zaidi na zana zingine za Lean. Poka Yoke huzuia kabisa kipande "
                  "au hatua mbaya. Jidoka na Andon husimamisha laini na kuita msaada. Kazi sanifu na "
                  "viwango vya kuona huonyesha wazi kizuri na kibaya. FMEA yako inaeleza hatari, na ukaguzi "
                  "wa ndani huhakiki udhibiti unatumika kweli. Anita aliweka skani badala ya kukagua lebo "
                  "kwa macho. Sasa lebo mbaya haiwezi kuchapishwa. Lingefaa wapi kwingine?",
    },
    {
        "key": "p10", "num": 10, "title": "Electronics Examples",
        "points": [("SMT: optical inspection, verified feeders", "Kwenye SMT"),
                   ("Assembly: barcode for the PCB, screw counter", "Kwenye uunganishaji"),
                   ("Firmware: version interlock", "Kwenye firmware"),
                   ("Packing: weight check and scans", "Kwenye ufungashaji")],
        "example": "Each check sits right after the step it protects. Final inspection is the last safety "
                   "net.",
        "example_cue": "Kila ukaguzi uko mara baada",
        "script": "Tupite laini. Kwenye SMT, ukaguzi otomatiki wa macho hukagua bodi, na vilishaji "
                  "vinathibitishwa. Kwenye uunganishaji, barcode huhakiki PCB sahihi, na kihesabu huhakiki "
                  "kila skrubu. Kwenye firmware, kizuizi hukagua toleo kabla ya kutoa. Kwenye ufungashaji, "
                  "mizani na skani hunasa kifaa kilichokosekana. Angalia mpangilio. Kila ukaguzi uko mara "
                  "baada ya hatua inayolinda. Na ukaguzi wa mwisho? Ni kinga yako ya mwisho, si mfumo wako "
                  "wa ubora.",
    },
    {
        "key": "p11", "num": 11, "title": "Quality at the Source",
        "points": [("Upstream builds to standard", "Mchakato wa kabla hutengeneza"),
                   ("Downstream accepts only good output", "Wa baada hukubali"),
                   ("Problems go back to the station that made them", "Tatizo lolote linarudi"),
                   ("Beware the inspection trap", "jihadhari na mtego wa ukaguzi")],
        "example": "Anita's line once had an inspector after every station. She moved three into prevention "
                   "projects.",
        "example_cue": "Laini ya Anita iliwahi",
        "script": "Next Inspection husaidia ubora kwenye chanzo. Mchakato wa kabla hutengeneza kwa kiwango. "
                  "Wa baada hukubali kazi nzuri tu. Tatizo lolote linarudi moja kwa moja kituo "
                  "kilicholileta, na chanzo kinarekebishwa. Sasa, jihadhari na mtego wa ukaguzi. Mkaguzi "
                  "baada ya kila kituo hugharimu sana, na huficha michakato dhaifu. Laini ya Anita iliwahi "
                  "kuwa hivyo. Akawahamisha wakaguzi watatu kwenye miradi ya kuzuia. Unaweza kuamini "
                  "ukaguzi uliobaki?",
    },
    {
        "key": "p12", "num": 12, "title": "Can You Trust the Check?",
        "points": [("False accepts let defects escape", "Kukubali kimakosa"),
                   ("False rejects invite bypassing", "Kukataa kimakosa"),
                   ("Clear definitions, photos, boundary samples", "Basi eleza kasoro wazi"),
                   ("Train the checkers", "Wafunze watu wanaokagua"),
                   ("Calibrate gauges, run MSA", "Sawazisha geji"),
                   ("Control lighting and viewing distance", "Dhibiti mwanga")],
        "example": "Anita's two inspectors disagreed on one seal in five. Better samples fixed it.",
        "example_cue": "Wakaguzi wawili wa Anita",
        "script": "Ukaguzi unafaa tu ukiweza kuuamini. Kukubali kimakosa huacha kasoro itoroke. Kukataa "
                  "kimakosa huleta kurudia kazi bure, na watu wanaanza kuukwepa ukaguzi. Basi eleza kasoro "
                  "wazi, kwa picha na sampuli za mpaka. Wafunze watu wanaokagua. Sawazisha geji, na fanya "
                  "utafiti wa vipimo, unaoitwa MSA. Dhibiti mwanga na umbali wa kuangalia. Wakaguzi wawili "
                  "wa Anita walitofautiana kwa muhuri mmoja kati ya tano. Sampuli bora zilitatua hilo. Basi "
                  "unapimaje mafanikio?",
    },
    {
        "key": "p13", "num": 13, "title": "KPIs for Next Inspection",
        "points": [("First pass yield up", "Mavuno ya mara ya kwanza yapande"),
                   ("Escape rate down", "Kiwango cha kutoroka kishuke"),
                   ("Rework, repeat defects, response time", "Angalia kiwango cha kazi ya kurudia"),
                   ("False calls tracked", "Na fuatilia maamuzi ya uongo")],
        "example": "Yield rising while inspection effort falls = you're winning.",
        "example_cue": "Mavuno yakipanda",
        "script": "Fuatilia namba zenye uwiano. Mavuno ya mara ya kwanza yapande. Kiwango cha kutoroka "
                  "kishuke. Yaani kasoro zinazopatikana mbele ambazo zingenaswa mapema. Angalia kiwango cha "
                  "kazi ya kurudia na kasoro zinazojirudia. Pima muda wa kujibu, kutoka ishara hadi kuzuia. "
                  "Na fuatilia maamuzi ya uongo, ujue ukaguzi wako unaaminika. Mavuno yakipanda na juhudi "
                  "za ukaguzi zikishuka, unashinda. Uko tayari kuona matokeo ya Anita?",
    },
    {
        "key": "p14", "num": 14, "title": "Case Study: Camera Line",
        "points": [("Hand-off checks at 4 risk points", "Aliweka ukaguzi wa makabidhiano"),
                   ("Reaction plan posted at each gate", "Kila lango lilipata"),
                   ("Seal and label checks became interlocks", "Ukaguzi wa muhuri na lebo"),
                   ("Weekly escape review with the source", "Kila wiki")],
        "example": "After 8 weeks: escapes 18 → 3 a week, rework more than halved, first pass yield 98.5%.",
        "example_cue": "Baada ya wiki nane",
        "script": "Anita alifanya hivi. Aliweka ukaguzi wa makabidhiano pointi nne za hatari. Kila lango "
                  "lilipata mpango wa hatua ukutani. Ukaguzi wa muhuri na lebo ukawa vizuizi. Kila wiki, "
                  "alipitia kila kasoro iliyotoroka na kituo husika. Baada ya wiki nane, zilishuka kutoka "
                  "kumi na nane kwa wiki hadi tatu. Kurudia kazi kulipungua zaidi ya nusu. Mavuno ya mara "
                  "ya kwanza yakafika asilimia tisini na nane na nusu. Ungeanzaje?",
    },
    {
        "key": "p15", "num": 15, "title": "Roadmap & Daily Checklist",
        "points": [("Select by risk and Pareto, map the flow", "Chagua bidhaa moja kwa hatari na Pareto"),
                   ("Design checks with reaction plans", "Buni ukaguzi wa chanzo"),
                   ("Pilot one line, compare before / after", "Jaribu kwenye laini moja"),
                   ("Standardize SOP, FMEA, training", "Kisha sanifisha SOP")],
        "example": "Daily questions: Are the criteria visible? Can your operators explain the reaction plan?",
        "example_cue": "Kila siku, uliza maswali rahisi",
        "script": "Anza hatua kwa hatua. Chagua bidhaa moja kwa hatari na Pareto. Chora mtiririko, na "
                  "orodhesha pointi muhimu. Buni ukaguzi wa chanzo, wa kujikagua na wa mchakato unaofuata, "
                  "na mipango ya hatua. Jaribu kwenye laini moja, na linganisha kabla na baada. Kisha "
                  "sanifisha SOP, FMEA na mafunzo. Kila siku, uliza maswali rahisi. Vigezo vinaonekana? "
                  "Waendeshaji wako wanaweza kueleza mpango wa hatua? Linda mchakato unaofuata, kila mara.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Don't make", "sub": "a defect", "icon": "wrench", "with": 2},
        {"label": "Don't pass", "sub": "a defect", "icon": "lock", "with": 3},
        {"label": "Don't accept", "sub": "a defect", "icon": "shield", "with": 4}]},
    "p02": {"type": "flow", "items": [
        {"label": "At assembly", "sub": "Seconds to fix", "icon": "wrench", "tone": "good", "with": "example"},
        {"label": "After test", "sub": "Open, repair, retest", "icon": "test", "with": "example"},
        {"label": "At the customer", "sub": "A return, and a hit to your name", "icon": "box", "tone": "bad", "with": "example"}]},
    "p03": {"type": "ladder", "top": "STRONGEST: CLOSEST TO THE SOURCE", "bottom": "LAST LINE OF DEFENSE", "items": [
        {"label": "Source", "icon": "sensor"}, {"label": "Self", "icon": "hand"},
        {"label": "Next process", "icon": "search"}]},
    "p04": {"type": "flow", "items": [
        {"label": "Your station", "sub": "Follow the SOP", "icon": "wrench", "with": 0},
        {"label": "Check the critical points", "sub": "Product, quantity, label, timing", "icon": "check", "with": 1},
        {"label": "Next process", "sub": "Your customer", "icon": "person", "tone": "good", "with": 2}]},
    "p05": {"type": "icons", "items": [
        {"label": "Back the stop", "icon": "shield"}, {"label": "Respond fast", "icon": "clock"},
        {"label": "Learn, never blame", "icon": "person", "tone": "good"}]},
    "p06": {"type": "icons", "items": [
        {"label": "Customer CTQ", "sub": "Function, safety, fit", "icon": "person", "with": 1},
        {"label": "FMEA + escapes", "sub": "What keeps getting out", "icon": "clipboard", "with": 2},
        {"label": "Slip-in points", "sub": "Wrong part, setting, label", "icon": "label", "with": 3}],
        "then": {"type": "icons", "with": "example", "items": [
            {"label": "Connector lock", "icon": "lock", "with": "example"},
            {"label": "Firmware version", "icon": "chip", "with": "example"},
            {"label": "Housing seal", "icon": "shield", "with": "example"},
            {"label": "Label", "icon": "label", "with": "example"}]}},
    "p07": {"type": "icons", "items": [
        {"label": "Good vs bad samples", "icon": "shape"}, {"label": "The method", "icon": "sensor"},
        {"label": "How often", "icon": "clock"}, {"label": "The reaction", "icon": "warning"}]},
    "p08": {"type": "flow", "items": [
        {"label": "Stop: Andon", "icon": "warning", "tone": "bad"},
        {"label": "Identify", "sub": "Defect, model, serial", "icon": "search"},
        {"label": "Contain", "sub": "Back to the last good unit", "icon": "lock"},
        {"label": "Correct, verify, prevent", "icon": "check", "tone": "good"}]},
    "p09": {"type": "icons", "items": [
        {"label": "Poka Yoke", "icon": "key"}, {"label": "Jidoka + Andon", "icon": "warning"},
        {"label": "Standard work", "icon": "clipboard"}, {"label": "FMEA + audits", "icon": "shield"}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Visual label check", "sub": "Easy to miss", "icon": "search"},
            {"label": "Scan match", "sub": "The wrong label can't print", "icon": "barcode"}]}},
    "p10": {"type": "flow", "items": [
        {"label": "SMT", "sub": "Optical inspection, verified feeders", "icon": "chip"},
        {"label": "Assembly", "sub": "PCB barcode, screw counter", "icon": "barcode"},
        {"label": "Firmware", "sub": "Version interlock", "icon": "lock"},
        {"label": "Packing", "sub": "Weight check and scans", "icon": "scale"}]},
    "p11": {"type": "flow", "items": [
        {"label": "Upstream builds to standard", "icon": "wrench", "with": 0},
        {"label": "Downstream accepts only good", "icon": "check", "with": 1},
        {"label": "Problems go back to the source", "icon": "sequence", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "An inspector after every station", "sub": "Costly; hides weak processes", "icon": "person"},
            {"label": "3 moved to prevention", "sub": "Quality at the source", "icon": "shield"}]}},
    "p12": {"type": "icons", "items": [
        {"label": "False accept", "icon": "cross", "tone": "bad"}, {"label": "False reject", "icon": "warning", "tone": "bad"},
        {"label": "Clear definitions", "icon": "clipboard"}, {"label": "Trained checkers", "icon": "person"},
        {"label": "Calibrate, MSA", "icon": "gear"}, {"label": "Lighting", "icon": "sensor"}],
        "then": {"type": "stat", "value": 5, "prefix": "1 / ", "icon": "search", "label": "seals the two inspectors disagreed on",
                 "unit": "Better boundary samples fixed it", "with": "example"}},
    "p13": {"type": "icons", "items": [
        {"label": "First pass yield", "sub": "Up", "icon": "chartUp", "tone": "good"},
        {"label": "Escape rate", "sub": "Down", "icon": "chartDown", "tone": "good"},
        {"label": "Rework, response time", "icon": "clock"},
        {"label": "False calls", "icon": "warning"}]},
    "p14": {"type": "flow", "items": [
        {"label": "Checks at 4 risk points", "icon": "search", "tone": "good"},
        {"label": "Reaction plan at each gate", "icon": "clipboard", "tone": "good"},
        {"label": "Seal + label interlocks", "icon": "lock", "tone": "good"},
        {"label": "Weekly escape review", "icon": "calendar", "tone": "good"}],
        "then": {"type": "compare", "before": {"label": "Before", "value": 18}, "after": {"label": "After 8 weeks", "value": 3},
                 "unit": "escapes a week", "note": "First pass yield 98.5%", "with": "example"}},
    "p15": {"type": "steps", "items": [
        {"label": "Select by risk", "with": 0}, {"label": "Map the flow", "with": 0},
        {"label": "Design checks", "with": 1}, {"label": "Pilot one line", "with": 2},
        {"label": "Standardize", "with": 3}, {"label": "Ask daily", "with": "example"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "A sensor stops the wrong connector orientation before the part is fitted. Which level of "
                    "inspection is this?",
        "options": ["Source inspection", "Self inspection", "Next-process inspection"],
        "correct": 0,
        "explanation": "It checks the condition that would create the defect, before it happens. That is source "
                       "inspection — the strongest level.",
        "q_script": "Swali la haraka. Sensa inazuia mwelekeo mbaya wa kiunganishi kabla kipande hakijawekwa. "
                    "Huo ni ukaguzi wa ngazi gani? Chukua sekunde chache.",
        "a_script": "Ni ukaguzi wa chanzo. Unakagua hali kabla kasoro haijatokea. Hiyo ndiyo ngazi yenye "
                    "nguvu zaidi.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "Test keeps finding the same loose connector from assembly, so a manager adds an "
                    "inspector after assembly. What's the better move?",
        "options": ["Add a second inspector to be safe", "Keep the inspector and also fix the cause at assembly",
                    "Remove all checks to save cost", "Ask test to stop reporting it"],
        "correct": 1,
        "explanation": "An extra inspector can contain the risk for now, but a repeat defect means the process "
                       "must be fixed at the source — then the temporary check can be removed.",
        "q_script": "Moja zaidi, la kisa. Jaribio hupata kila mara kiunganishi kilekile kilicholegea toka "
                    "uunganishaji. Meneja anaongeza mkaguzi baada ya uunganishaji. Hatua bora ni ipi? "
                    "Fikiria.",
        "a_script": "Bakiza ukaguzi sasa, ila ondoa chanzo kwenye uunganishaji. Kasoro inayojirudia ni ishara "
                    "mchakato uboreshwe chanzoni. Kisha ukaguzi wa ziada uishe.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
