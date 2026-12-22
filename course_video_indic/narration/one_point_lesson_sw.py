"""one_point_lesson in Swahili, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Swahili neural female voice (sw-KE-ZuriNeural).

  bash tools/build_hindi.sh one_point_lesson_sw --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "op_sw"
NAME = "one_point_lesson_sw"
LANG = "sw"
VOICE = "sw-KE-ZuriNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Swahili script for the voice. Longest first.
SPOKEN = {
    "One Point Lesson": "wan pointi lesoni",
    "Poka Yoke": "Poka Yoke",
    "Kaizen": "Kaizen",
    "Gemba": "Gemba",
    "OPL": "ou pii eli",
    "SOP": "esi ou pii",
    "PCB": "pii sii bii",
    "AOI": "ei ou ai",
    "ESD": "ii esi dii",
    "TPM": "tii pii emu",
    "5S": "tano esi",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Zamu ya usiku. Mwendeshaji mpya anafunga kiunganishi vibaya, na kukipasua. Zamu ya "
    "mchana walijua mbinu. Hakuna aliyeieleza. Unalijua hili? Katika somo hili, utajifunza "
    "One Point Lesson. Ni njia ya ukurasa mmoja, ya picha, kufundisha jambo moja vizuri, "
    "kituoni. Tutamfuata Ravi, msimamizi wa zamu kwenye laini ya rekoda za video, "
    "anapotengeneza zake za kwanza."
)
OUTRO_SCRIPT = (
    "Basi, mambo matatu ya kukumbuka. Mada moja, jambo moja wazi, na picha imara. Lifundishe "
    "Gemba, na lithibitishe kwa kutazama kazi. Na lidhibiti, ili lilingane daima na kiwango "
    "cha sasa. Kazi yako wiki hii. Chagua kosa moja linalojirudia, na andika rasimu ya One "
    "Point Lesson kwa ajili yake. Kazi nzuri kumaliza somo hili. Ijayo, utajifunza Poka Yoke, "
    "kuzuia makosa."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What a One Point Lesson Is",
        "points": [("One thing, on one page", "inafundisha jambo moja kwa ukurasa mmoja"),
                   ("Short: learned in minutes", "Ni fupi"),
                   ("Visual: good and bad examples", "Ni ya picha"),
                   ("Taught at the workplace", "inafundishwa palepale kazini")],
        "example": "Ravi's first OPL, connector insertion: the right grip, the wrong grip, and the click to "
                   "listen for.",
        "example_cue": "Ya kwanza ya Ravi",
        "script": "Wazo kuu ni hili. One Point Lesson, au OPL, inafundisha jambo moja kwa ukurasa mmoja. Ni "
                  "fupi, unaijifunza kwa dakika chache. Ni ya picha, na mifano wazi ya sahihi na kosa. Na "
                  "inafundishwa palepale kazini. Ya kwanza ya Ravi ilihusu kuingiza kiunganishi. Picha ya "
                  "mshiko sahihi, ya mshiko mbaya, na mlio wa kusikiliza. Unadhani haipaswi kuchukua nafasi "
                  "ya nini?",
    },
    {
        "key": "p02", "num": 2, "title": "What an OPL Is Not",
        "points": [("Never replaces your SOP", "OPL haichukui nafasi ya SOP"),
                   ("No big topic squeezed onto one page", "Wala haibani"),
                   ("Reinforces one critical point", "inaimarisha jambo moja muhimu")],
        "example": "Ravi's connector lesson sits beside the SOP and points to the exact step it supports.",
        "example_cue": "Somo la kiunganishi la Ravi",
        "script": "OPL haichukui nafasi ya SOP yako. Si maelekezo ya kazi, vipimo kamili, wala cheti. Wala "
                  "haibani mada kubwa kwenye ukurasa mmoja uliojaa. Badala yake, inaimarisha jambo moja "
                  "muhimu, ili watu walikumbuke. Somo la kiunganishi la Ravi liko kando ya SOP. Linaonyesha "
                  "hatua halisi linayoisaidia. Kiwango kinabaki kikuu, na OPL inakifanya kidumu. Kwa nini "
                  "inafaa juhudi?",
    },
    {
        "key": "p03", "num": 3, "title": "Why OPLs Pay Off",
        "points": [("Closes skill gaps between shifts", "OPL zinaziba mapengo ya ujuzi"),
                   ("New people learn faster", "Wapya wanajifunza haraka"),
                   ("Lessons from defects shared quickly", "Mafunzo ya kasoro"),
                   ("Skilled operators become trainers", "waendeshaji stadi")],
        "example": "Night shift cracked 14 connectors a week; day shift cracked 2. Same SOP, different "
                   "know-how.",
        "example_cue": "Zamu ya usiku ya Ravi ilipasua",
        "script": "OPL zinaziba mapengo ya ujuzi kati ya watu na zamu. Zamu ya usiku ya Ravi ilipasua "
                  "viunganishi kumi na vinne kwa wiki. Mchana, viwili. SOP ile ile, ujuzi tofauti. One "
                  "Point Lesson inasambaza ujuzi huo kwa dakika. Wapya wanajifunza haraka. Mafunzo ya "
                  "kasoro na hitilafu yanashirikiwa haraka. Na waendeshaji stadi wanakuwa wakufunzi, "
                  "wanamiliki kazi kweli. Faida inaonekana katika ubora, usalama na gharama. Unaweza "
                  "kutengeneza aina gani?",
    },
    {
        "key": "p04", "num": 4, "title": "Types of OPL",
        "points": [("Basic knowledge, e.g. ESD handling", "Somo la maarifa ya msingi"),
                   ("Problem: defect, cause and fix", "Somo la tatizo"),
                   ("Improvement: a better method from Kaizen", "Somo la uboreshaji"),
                   ("Safety · Quality · Maintenance", "Kisha kuna masomo ya usalama")],
        "example": "Ravi's cracked-connector lesson is a problem type.",
        "example_cue": "Somo la Ravi",
        "script": "Kuna aina sita za kawaida. Somo la maarifa ya msingi linafundisha kile kila mtu lazima "
                  "ajue, kama kushughulikia ESD. Somo la tatizo linaeleza kasoro, chanzo na suluhisho. Somo "
                  "la uboreshaji linashiriki njia bora kutoka Kaizen. Kisha kuna masomo ya usalama, ubora "
                  "na matengenezo. Somo la Ravi la viunganishi vilivyopasuka ni la aina ya tatizo. Majina "
                  "yanaweza kutofautiana. Kanuni haibadiliki. Jambo moja wazi. Utengeneze lini?",
    },
    {
        "key": "p05", "num": 5, "title": "When to Create One",
        "points": [("A repeat defect just solved", "Kasoro inayojirudia imetatuliwa"),
                   ("New product, machine or jig", "Bidhaa, mashine"),
                   ("A step keeps being misunderstood", "Hatua ya SOP"),
                   ("A near miss or a skilled person's trick", "Karibu-ajali")],
        "example": "Ravi's trigger: the cause of the cracked connectors was found — now the fix had to reach "
                   "every shift.",
        "example_cue": "Kwa Ravi, kichocheo",
        "script": "Tengeneza moja pale maarifa madogo yanaweza kubadili tabia. Kasoro inayojirudia "
                  "imetatuliwa sasa hivi. Bidhaa, mashine au jig mpya inafika. Hatua ya SOP inaeleweka "
                  "vibaya mara kwa mara. Karibu-ajali inaonyesha pengo. Au mtu stadi anajua mbinu ambayo "
                  "wengine hawajui. Kwa Ravi, kichocheo kilikuwa wazi. Chanzo cha mipasuko kilipatikana. "
                  "Sasa suluhisho lifikie kila zamu. Ukurasani kuna nini?",
    },
    {
        "key": "p06", "num": 6, "title": "Structure of a Good OPL",
        "points": [("Number, title, revision, date", "Anza na namba"),
                   ("Why it matters + the one key point", "Kisha eleza kwa nini ni muhimu"),
                   ("Visuals, steps, caution", "Ongeza picha"),
                   ("Owner, approval, training record", "Malizia na mwenye jukumu")],
        "example": "The page should make sense at a glance — could your newest operator read it in a minute?",
        "example_cue": "Ukurasa ueleweke",
        "script": "Kila OPL ina mpangilio uleule, watu wajue pa kuangalia. Anza na namba, kichwa kifupi, "
                  "toleo na tarehe. Kisha eleza kwa nini ni muhimu, na taja jambo kuu moja. Ongeza picha na "
                  "hatua rahisi. Weka tahadhari palipo na hatari. Malizia na mwenye jukumu, idhini na "
                  "rekodi ya mafunzo. Ukurasa ueleweke kwa kutazama mara moja. Mwendeshaji wako mpya kabisa "
                  "angeusoma kwa dakika?",
    },
    {
        "key": "p07", "num": 7, "title": "How to Prepare It",
        "points": [("Define one learning objective", "kuweka lengo moja la kujifunza"),
                   ("Go to the gemba, verify the standard", "Kisha nenda Gemba"),
                   ("Simple words, real photos, good vs bad", "Kisha, liweke"),
                   ("Check, then approve", "Kisha Ubora")],
        "example": "Ravi photographed the real connector, at the real station.",
        "example_cue": "Ravi alipiga picha",
        "script": "Anza kwa kuweka lengo moja la kujifunza. Kisha nenda Gemba, utazame kazi halisi. "
                  "Thibitisha kiwango kilichoidhinishwa, na chanzo cha tatizo. Kisha, liweke kwa maneno "
                  "rahisi ya waendeshaji. Ongeza picha halisi, mishale na mifano ya sahihi na kosa. "
                  "Liandike kwenye kiolezo rasmi. Kisha Ubora au Uhandisi walikague na kuliidhinisha. Ravi "
                  "alipiga picha kiunganishi halisi, kituoni halisi. Picha zifanye kazi vipi?",
    },
    {
        "key": "p08", "num": 8, "title": "Visual Communication",
        "points": [("Real photos, arrows on the exact spot", "Tumia picha halisi"),
                   ("Good and bad side by side", "Weka sahihi na kosa"),
                   ("Large text, plenty of space", "Tumia herufi kubwa"),
                   ("Never use color as the only signal", "usitumie rangi")],
        "example": "Ravi's OPL shows a tick, a cross, and the words good and not good.",
        "example_cue": "Ravi aliweka vema",
        "script": "Picha ndizo moyo wa OPL. Mwanafunzi apate ujumbe kabla ya kusoma sentensi yoyote. Tumia "
                  "picha halisi, na mishale na duara mahali kamili. Weka sahihi na kosa kando kwa kando. "
                  "Tumia herufi kubwa na nafasi ya kutosha. Epuka aya ndefu na maneno magumu. Na usitumie "
                  "rangi kama ishara pekee. Ravi aliweka vema, kosa, na maneno sahihi na si sahihi. Sasa "
                  "unafundishaje?",
    },
    {
        "key": "p09", "num": 9, "title": "Delivering at the Gemba",
        "points": [("Explain why it matters", "Eleza kwa nini ni muhimu"),
                   ("Show, demonstrate, compare", "Onyesha kipande halisi"),
                   ("Ask questions, let them try", "Uliza maswali mafupi"),
                   ("A signature alone proves nothing", "Sahihi pekee")],
        "example": "Ravi teaches each lesson in 5 minutes at shift start, then watches every operator do it.",
        "example_cue": "Ravi anafundisha kila somo",
        "script": "Fundisha pale kazi inapofanyika. Eleza kwa nini ni muhimu, kwa ubora au usalama. Onyesha "
                  "kipande halisi. Fanya polepole, kisha linganisha sahihi na kosa. Uliza maswali mafupi "
                  "kupima kuelewa. Mwache mwanafunzi ajaribu, sahihisha makosa palepale. Ravi anafundisha "
                  "kila somo kwa dakika tano mwanzoni mwa zamu. Kisha anamtazama kila mwendeshaji. Sahihi "
                  "pekee haithibitishi kitu. OPL zinasaidia wapi kwingine?",
    },
    {
        "key": "p10", "num": 10, "title": "OPLs for Box Build & Quality",
        "points": [("Boards: AOI false call vs real defect", "Kwenye bodi"),
                   ("Assembly: screw sequence, connector locking", "Kwenye uunganishaji"),
                   ("Test: firmware version check", "Kwenye majaribio"),
                   ("Packing: label and accessory checks", "Kwenye ufungashaji")],
        "example": "Wrong PCB prevention: where to read the board number, how to match the model, what to do "
                   "on a mismatch.",
        "example_cue": "Somo lililofuata la Ravi",
        "script": "Karibu kila mchakato una mada nzuri ya OPL. Kwenye bodi, tofautisha onyo la uongo la AOI "
                  "na kasoro halisi. Kwenye uunganishaji, mpangilio wa skrubu na kufunga kiunganishi. "
                  "Kwenye majaribio, ukaguzi wa toleo la programu. Kwenye ufungashaji, kukagua lebo na "
                  "vifaa. Somo lililofuata la Ravi lilizuia PCB isiyo sahihi. Wapi kusoma namba ya bodi, "
                  "kulinganisha modeli, na nini kufanya zikitofautiana. Mada ipi ingekufaa zaidi?",
    },
    {
        "key": "p11", "num": 11, "title": "OPLs and Other Lean Tools",
        "points": [("After a Kaizen: the new method", "Baada ya Kaizen"),
                   ("After a Poka Yoke: what its alarm means", "Poka Yoke ikiwekwa"),
                   ("5S standards and machine care", "Inafundisha viwango vya 5S"),
                   ("Lessons from root cause analysis", "Inashiriki mafunzo")],
        "example": "New fixture → an OPL on how to load it, and what the red light means.",
        "example_cue": "Timu ya Ravi iliweka",
        "script": "OPL zinasaidia zana nyingine za Lean kazini. Baada ya Kaizen, OPL inafundisha njia mpya. "
                  "Poka Yoke ikiwekwa, inaeleza kifaa kinavyofanya kazi, na kengele yake inamaanisha nini. "
                  "Inafundisha viwango vya 5S, na utunzaji wa msingi wa mashine kwa TPM. Inashiriki mafunzo "
                  "ya uchambuzi wa chanzo. Timu ya Ravi iliweka kishikio kipya. OPL yao ilifundisha "
                  "kukipakia, na maana ya taa nyekundu. Lakini OPL zibaki sahihi vipi?",
    },
    {
        "key": "p12", "num": 12, "title": "Control and Revisions",
        "points": [("Number, owner, approver", "Ipe namba ya kipekee"),
                   ("Linked to the SOP it supports", "Iunganishe na SOP"),
                   ("Reviewed whenever anything changes", "Ikague kila"),
                   ("Old copies removed from the line", "Na ondoa nakala za zamani")],
        "example": "When the connector supplier changed, Ravi revised the lesson and pulled every old copy.",
        "example_cue": "Msambazaji wa viunganishi wa Ravi",
        "script": "OPL ni hati inayodhibitiwa, ingawa ni fupi. Ipe namba ya kipekee, mwenye jukumu na "
                  "mwidhinishaji. Iunganishe na SOP inayoisaidia. Ikague kila bidhaa, mchakato au kiwango "
                  "kinapobadilika. Na ondoa nakala za zamani laini. Msambazaji wa viunganishi wa Ravi "
                  "alipobadilika, alirekebisha somo, akaondoa kila nakala ya zamani. Kanuni ya dhahabu ni "
                  "hii. OPL isipingane kamwe na kiwango chako cha sasa. Je, ilifanya kazi?",
    },
    {
        "key": "p13", "num": 13, "title": "Measuring Effectiveness",
        "points": [("Changed behavior is the result", "Tabia iliyobadilika ndiyo"),
                   ("Check knowledge with questions", "Kwa hiyo pima maarifa"),
                   ("Watch the method days later", "Kisha tazama njia"),
                   ("Track the targeted defect", "Na fuatilia kasoro")],
        "example": "Night shift: 14 cracked connectors a week → 1 a week, six weeks after the lesson.",
        "example_cue": "Zamu ya usiku ya Ravi ilipasua",
        "script": "Hiki ndicho kipimo halisi. Kukamilisha mafunzo si matokeo. Tabia iliyobadilika ndiyo. "
                  "Kwa hiyo pima maarifa kwa maswali machache. Kisha tazama njia kwenye Gemba, siku kadhaa "
                  "baadaye. Na fuatilia kasoro uliyolenga. Zamu ya usiku ya Ravi ilipasua viunganishi kumi "
                  "na vinne kwa wiki. Wiki sita baada ya somo, kimoja. Tatizo likiendelea, usifundishe upya "
                  "tu. Angalia kiwango na mchakato pia. Makosa gani uepuke?",
    },
    {
        "key": "p14", "num": 14, "title": "Common Mistakes",
        "points": [("Too much content → split it", "Maudhui mengi mno"),
                   ("Text only → add real photos", "Maandishi tu"),
                   ("Signature only → demonstrate and observe", "Mafunzo kwa sahihi"),
                   ("Old version on the wall → revision control", "Toleo la zamani")],
        "example": "Ravi's first draft covered four topics. He split it into four lessons.",
        "example_cue": "Rasimu ya kwanza ya Ravi",
        "script": "Jihadhari na makosa ya kawaida. Maudhui mengi mno kwenye ukurasa mmoja? Gawanya. "
                  "Maandishi tu, bila picha? Ongeza picha halisi. Mafunzo kwa sahihi tu? Onyesha, uliza na "
                  "tazama. Toleo la zamani bado ukutani? Dhibiti matoleo. Hakuna ukaguzi kama ilifanya "
                  "kazi? Fuatilia kasoro. Na usitumie OPL kumlaumu mtu. Rasimu ya kwanza ya Ravi ilikuwa na "
                  "mada nne. Aliigawa kuwa masomo manne. Tayari kuanza?",
    },
    {
        "key": "p15", "num": 15, "title": "Roadmap & Creator Checklist",
        "points": [("Plan template, numbering, approval", "Panga kiolezo"),
                   ("Pilot on the biggest defects or risks", "Jaribu masomo machache"),
                   ("Train the trainers, use at the gemba", "Funza wasimamizi"),
                   ("Measure the effect, build a library", "Pima matokeo")],
        "example": "Before release, ask: Is it correct? Is the point obvious?",
        "example_cue": "Kabla ya kutoa somo lolote",
        "script": "Anzisha kwa hatua rahisi. Panga kiolezo, namba na mtiririko wa idhini. Jaribu masomo "
                  "machache kwenye kasoro kubwa au hatari za usalama. Funza wasimamizi na waendeshaji stadi "
                  "kuyafundisha. Kisha yatumie kwenye mikutano ya zamu na Gemba. Pima matokeo, na jenga "
                  "maktaba inayodhibitiwa. Kabla ya kutoa somo lolote, jiulize. Ni sahihi? Jambo liko wazi? "
                  "Fundisha jambo moja vizuri, na lisasishe.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "One thing", "icon": "check"}, {"label": "Minutes to learn", "icon": "clock"},
        {"label": "Visual", "icon": "camera"}, {"label": "At the workplace", "icon": "wrench"}]},
    "p02": {"type": "versus", "items": [
        {"label": "Replacing the SOP", "sub": "or cramming a big topic", "icon": "cross", "with": 0},
        {"label": "Beside the SOP", "sub": "Points to the exact step", "icon": "clipboard", "with": 2}]},
    "p03": {"type": "compare", "before": {"label": "Night shift", "value": 14}, "after": {"label": "Day shift", "value": 2},
            "unit": "cracked connectors a week", "note": "Same SOP, different know-how", "with": "example"},
    "p04": {"type": "icons", "items": [
        {"label": "Basic knowledge", "icon": "chip", "with": 0}, {"label": "Problem", "icon": "warning", "with": 1},
        {"label": "Improvement", "icon": "chartUp", "with": 2}, {"label": "Safety", "icon": "shield", "with": 3},
        {"label": "Quality", "icon": "check", "with": 3}, {"label": "Maintenance", "icon": "wrench", "with": 3}]},
    "p05": {"type": "icons", "items": [
        {"label": "Repeat defect solved", "icon": "check"}, {"label": "New product or jig", "icon": "box"},
        {"label": "Misunderstood step", "icon": "search"}, {"label": "Near miss, or a trick", "icon": "warning"}]},
    "p06": {"type": "doc", "items": [
        {"label": "OPL-012 · Connector insertion · Rev B", "icon": "label", "with": 0},
        {"label": "Key point: push until it clicks", "icon": "key", "with": 1},
        {"label": "", "icon": "goodbad", "with": 2},
        {"label": "Caution: never force it", "icon": "warning", "with": 2},
        {"label": "Owner · approved · trained", "icon": "person", "with": 3}]},
    "p07": {"type": "flow", "items": [
        {"label": "One learning objective", "icon": "search"},
        {"label": "Go to the gemba", "sub": "Verify the standard", "icon": "walk"},
        {"label": "Simple words, real photos", "icon": "camera"},
        {"label": "Check, then approve", "icon": "check", "tone": "good"}]},
    "p08": {"type": "icons", "items": [
        {"label": "Real photos, arrows", "icon": "camera", "with": 0},
        {"label": "Good and bad side by side", "icon": "shape", "with": 1},
        {"label": "Large text, space", "icon": "label", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Color only", "sub": "Not everyone sees it", "icon": "warning"},
            {"label": "Tick, cross + words", "sub": "Good / not good", "icon": "check"}]}},
    "p09": {"type": "flow", "items": [
        {"label": "Explain why it matters", "icon": "person"},
        {"label": "Show, demonstrate, compare", "icon": "camera"},
        {"label": "Ask, then let them try", "icon": "hand"},
        {"label": "A signature proves nothing", "icon": "cross", "tone": "bad"}]},
    "p10": {"type": "flow", "items": [
        {"label": "Boards", "sub": "AOI false call vs real defect", "icon": "chip"},
        {"label": "Assembly", "sub": "Screw sequence, connector locking", "icon": "screw"},
        {"label": "Test", "sub": "Firmware version check", "icon": "test"},
        {"label": "Packing", "sub": "Label and accessories", "icon": "label"}]},
    "p11": {"type": "icons", "items": [
        {"label": "Kaizen", "icon": "chartUp"}, {"label": "Poka Yoke", "icon": "key"},
        {"label": "5S + TPM", "icon": "tray"}, {"label": "Root cause", "icon": "search"}]},
    "p12": {"type": "flow", "items": [
        {"label": "Number, owner, approver", "icon": "label"},
        {"label": "Linked to its SOP", "icon": "clipboard"},
        {"label": "Reviewed on every change", "icon": "sequence"},
        {"label": "Old copies removed", "icon": "trash", "tone": "good"}]},
    "p13": {"type": "icons", "items": [
        {"label": "Changed behavior", "icon": "person", "with": 0},
        {"label": "A few questions", "icon": "search", "with": 1},
        {"label": "Watch, days later", "icon": "clock", "with": 2}],
        "then": {"type": "compare", "before": {"label": "Before", "value": 14}, "after": {"label": "6 weeks after", "value": 1},
                 "unit": "cracked connectors a week, night shift", "note": "The lesson changed behavior", "with": "example"}},
    "p14": {"type": "icons", "items": [
        {"label": "Too much?", "sub": "Split it", "icon": "stack"},
        {"label": "Text only?", "sub": "Add real photos", "icon": "camera"},
        {"label": "Signature only?", "sub": "Observe the work", "icon": "hand"},
        {"label": "Old version?", "sub": "Revision control", "icon": "sequence"}]},
    "p15": {"type": "steps", "items": [
        {"label": "Template + numbering", "with": 0}, {"label": "Pilot on big defects", "with": 1},
        {"label": "Train the trainers", "with": 2}, {"label": "Use at the gemba", "with": 2},
        {"label": "Measure the effect", "with": 3}, {"label": "Build a library", "with": 3}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "A draft OPL covers connector insertion, screw torque, label checks and ESD on one page. "
                    "What's the problem?",
        "options": ["It needs more text", "It has too many points — split it into separate OPLs",
                    "It should be in color only"],
        "correct": 1,
        "explanation": "An OPL teaches ONE point. Four topics on one page dilute the message — make four focused "
                       "OPLs instead.",
        "q_script": "Jaribio fupi. Rasimu ya somo ina kuingiza kiunganishi, nguvu ya skrubu, ukaguzi wa lebo "
                    "na ESD, ukurasa mmoja. Tatizo ni nini? Fikiria kidogo.",
        "a_script": "Ina mambo mengi mno. One Point Lesson inafundisha jambo moja. Ligawe kuwa masomo manne "
                    "mahususi.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "Everyone signed the OPL two weeks ago, but the same defect is back. What should the "
                    "supervisor do FIRST?",
        "options": ["Make everyone sign it again", "Observe the work and check the standard, method and lesson",
                    "Blame the operators who signed", "Remove the OPL from the line"],
        "correct": 1,
        "explanation": "Signatures don't prove learning. Go and observe: is the method followed, is the standard "
                       "right, is the OPL clear? Then fix the cause.",
        "q_script": "Moja zaidi, na hili ni tukio. Wote walisaini somo wiki mbili zilizopita, lakini kasoro "
                    "ileile imerudi. Msimamizi afanye nini kwanza? Fikiria.",
        "a_script": "Nenda ukatazame kazi. Kagua njia, kiwango na somo lenyewe. Sahihi haithibitishi "
                    "kujifunza, kwa hiyo tafuta chanzo halisi.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
