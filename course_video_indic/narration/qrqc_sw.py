"""qrqc in Swahili, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Swahili neural female voice (sw-KE-ZuriNeural).

  bash tools/build_hindi.sh qrqc_sw --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "qr_sw"
NAME = "qrqc_sw"
LANG = "sw"
VOICE = "sw-KE-ZuriNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Swahili script for the voice. Longest first.
SPOKEN = {
    "Root Cause Analysis": "ruti kozi analisisi",
    "QRQC": "kyuu aa kyuu sii",
    "FMEA": "efu emu ii ei",
    "5W2H": "tano dabliyuu mbili eichi",
    "MES": "emu ii esi",
    "SKU": "esi kei yuu",
    "SOP": "esi ou pii",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Saa nne asubuhi. Kamera zinaanza kufeli jaribio la ulengaji. Mtu anawasha upya kipimaji, "
    "laini inaendelea. Kufikia mchana, zamu nzima ya kamera zenye shaka inaelekea ghalani. "
    "Unalijua hili? Leo utajifunza QRQC, udhibiti wa ubora kwa mwitikio wa haraka. Utaona "
    "jinsi ya kujibu kwa dakika, kumlinda mteja, na bado kupata chanzo halisi. Tutamfuata "
    "Farhan, kiongozi wa ubora wa kiwanda cha kamera."
)
OUTRO_SCRIPT = (
    "Basi, mambo matatu ya kukumbuka. Jibu haraka, lakini kwa ushahidi. Zuia kwanza, na "
    "hesabu kila kipande chenye shaka. Na funga tatizo tu suluhisho likithibitishwa kwenye "
    "uzalishaji halisi. Kazi yako ya wiki hii. Andika dakika thelathini za kwanza za mpango "
    "wako wa mwitikio kwa kasoro moja muhimu. Kazi nzuri kumaliza somo hili. Ijayo, utazama "
    "zaidi kwenye Root Cause Analysis."
)

# Each page: title, 2-5 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What QRQC Is",
        "points": [("Detect it and make it visible", "Unaligundua"),
                   ("Contain it to protect the customer", "Unalizuia"),
                   ("Find the cause with facts, prove the fix", "Kisha unapata chanzo"),
                   ("Speed never replaces evidence", "Kasi ni muhimu")],
        "example": "Line 4: QRQC starts by isolating the work order — not by resetting the tester.",
        "example_cue": "Kwenye Laini nne ya Farhan",
        "script": "Wazo kuu ni hili. QRQC ni udhibiti wa ubora kwa mwitikio wa haraka. Ni njia ya nidhamu "
                  "ya kujibu tatizo. Unaligundua na kulifanya lionekane. Unalizuia, kumlinda mteja wako. "
                  "Kisha unapata chanzo kwa ukweli, na kuthibitisha suluhisho linafaa. Kasi ni muhimu, "
                  "lakini haichukui nafasi ya ushahidi. Kwenye Laini nne ya Farhan, QRQC huanza kwa kutenga "
                  "agizo la kazi. Si kwa kuwasha upya kipimaji. Nini kiko nyuma ya mbinu hii?",
    },
    {
        "key": "p02", "num": 2, "title": "Core Principles",
        "points": [("Real place, real parts", "Nenda mahali halisi"),
                   ("Verified facts, never blame", "Tumia ukweli uliothibitishwa"),
                   ("React at once to customer or safety risk", "Chukua hatua mara moja"),
                   ("Containment ≠ permanent fix", "Na tenganisha uzuiaji wa muda")],
        "example": "Farhan's huddle starts with the failed camera on the table, next to its records.",
        "example_cue": "Kikao cha Farhan huanza",
        "script": "QRQC ilianzia kwenye ubora wa wasambazaji wa magari. Ina kanuni chache. Nenda mahali "
                  "halisi, na uangalie vipuri halisi. Tumia ukweli uliothibitishwa, kamwe si maoni au "
                  "lawama. Chukua hatua mara moja kwa hatari yoyote ya mteja au usalama. Na tenganisha "
                  "uzuiaji wa muda na suluhisho la kudumu. Kikao cha Farhan huanza na kamera iliyofeli "
                  "mezani, kando ya rekodi zake. Wewe ungeweka nini mezani?",
    },
    {
        "key": "p03", "num": 3, "title": "Three Escalation Levels",
        "points": [("Level 1: line or shift reacts", "Ngazi ya kwanza"),
                   ("Level 2: cross-functional team", "Ngazi ya pili"),
                   ("Level 3: plant leaders, customer", "Ngazi ya tatu"),
                   ("Escalate at once: safety, repeat escape", "Panda ngazi mara moja")],
        "example": "Your site sets the escalation timings, based on risk.",
        "example_cue": "Kiwanda chako huweka muda",
        "script": "QRQC nzuri ina ngazi tatu. Ngazi ya kwanza, laini au zamu inagundua tatizo, inasimamisha "
                  "au kutenga, na kurekodi ushahidi. Ngazi ya pili, timu ya idara tofauti inachunguza na "
                  "kutenda. Ngazi ya tatu, viongozi wa kiwanda wanaongeza rasilimali, au kuongea na mteja. "
                  "Panda ngazi mara moja kwa usalama, au kasoro iliyovuja tena. Kiwanda chako huweka muda, "
                  "kulingana na hatari. Na dakika za kwanza je?",
    },
    {
        "key": "p04", "num": 4, "title": "The First 30 Minutes",
        "points": [("0–5 min: detect, find station & lot, isolate", "Dakika tano za kwanza"),
                   ("Then: tell lead & Quality, keep samples", "Kisha, mwambie kiongozi wa zamu"),
                   ("Then: find the last known good point", "Kisha tafuta hatua ya mwisho"),
                   ("By 30 min: quarantine, record, assign", "Kufikia dakika thelathini")],
        "example": "Never restart a critical process on a verbal okay.",
        "example_cue": "kamwe usianzishe tena mchakato muhimu",
        "script": "Nusu saa ya kwanza huweka mwelekeo. Dakika tano za kwanza, ligundue, tafuta kituo na "
                  "kundi, simamisha au tenga mtiririko. Kisha, mwambie kiongozi wa zamu na Ubora, hifadhi "
                  "sampuli mbovu na nzuri. Kisha tafuta hatua ya mwisho iliyokuwa nzuri. Kufikia dakika "
                  "thelathini, tenga bidhaa zenye shaka, rekodi idadi na wahusika. Na kamwe usianzishe tena "
                  "mchakato muhimu kwa ruhusa ya mdomo. Ungempigia nani kwanza?",
    },
    {
        "key": "p05", "num": 5, "title": "5W2H: Define the Problem",
        "points": [("What, where, when, who", "Nini kilifeli, wapi"),
                   ("How detected, how many", "kiligunduliwa vipi"),
                   ("Confirmed rejects vs suspect population", "Tenganisha vilivyokataliwa kwa uhakika")],
        "example": "Line 4: 24 of 800 cameras failed focus between 10:00 and noon, right after a lens "
                   "fixture changeover.",
        "example_cue": "Kwenye Laini nne, kamera ishirini na nne",
        "script": "Kauli kali ya tatizo inakuzuia kufukuza kitu kibaya. Tumia 5W2H. Nini kilifeli, wapi, "
                  "lini, nani aliona, kiligunduliwa vipi, na ngapi. Tenganisha vilivyokataliwa kwa uhakika "
                  "na kundi lenye shaka. Hii ni kauli ya Farhan. Kwenye Laini nne, kamera ishirini na nne "
                  "kati ya mia nane zilifeli ulengaji asubuhi hiyo. Ilianza mara baada ya kubadilisha "
                  "kishikio cha lenzi. Hilo tayari linaelekeza mahali. Lakini kwanza, vipande vyenye shaka "
                  "je?",
    },
    {
        "key": "p06", "num": 6, "title": "Containment & Reconciliation",
        "points": [("Find the suspect scope", "Tafuta wigo wenye shaka"),
                   ("Hold it: physically and in the system", "Shikilia bidhaa hizo"),
                   ("Screen based on risk", "Zichunguze kulingana na hatari"),
                   ("Reconcile every unit", "Kisha hesabu kila kipande")],
        "example": "2,000 suspect cameras: screened good + failed + waiting must add up exactly. No unit may "
                   "disappear.",
        "example_cue": "Farhan alikuwa na kamera elfu mbili",
        "script": "Uzuiaji ni kizuizi, si tiba. Tafuta wigo wenye shaka kwa namba ya mfululizo, agizo la "
                  "kazi na zamu. Shikilia bidhaa hizo, kimwili na kwenye mfumo. Zichunguze kulingana na "
                  "hatari. Kisha hesabu kila kipande. Farhan alikuwa na kamera elfu mbili zenye shaka. "
                  "Nyingi zilikuwa nzuri, baadhi zilifeli, zilizobaki zilisubiri. Hesabu lazima ilingane "
                  "kabisa. Hakuna kipande kinachopotea tu. Timu inafuatilia haya wapi?",
    },
    {
        "key": "p07", "num": 7, "title": "The QRQC Board & Huddle",
        "points": [("Risk, containment, cause, action, owner, date", "Kila tatizo linaonyesha"),
                   ("Red open · amber verifying · green proven", "Tumia nyekundu kwa wazi"),
                   ("Bring real samples and trend charts", "Leta sampuli halisi"),
                   ("Nothing 'done' without proof", "Jihadhari na mikutano ya maonyesho")],
        "example": "Farhan's 15-minute huddle: new problems, then containment, then actions and escalations.",
        "example_cue": "Farhan anaendesha kikao cha dakika kumi na tano",
        "script": "Ubao wa QRQC ni kituo cha udhibiti. Kila tatizo linaonyesha hatari, uzuiaji, chanzo, "
                  "hatua, mhusika na tarehe. Tumia nyekundu kwa wazi, njano kwa kuhakiki, kijani tu kwa "
                  "ufungaji uliothibitishwa. Farhan anaendesha kikao cha dakika kumi na tano ubaoni kila "
                  "zamu. Mapya kwanza, kisha uzuiaji, hatua na upandishaji. Leta sampuli halisi na chati za "
                  "mwenendo. Jihadhari na mikutano ya maonyesho. Kuna kilichofungwa bila ushahidi?",
    },
    {
        "key": "p08", "num": 8, "title": "Root Cause with Evidence",
        "points": [("Five whys = a hypothesis, not proof", "Mnyororo wa kwa nini tano"),
                   ("Reproduce the failure safely", "Rudia kasoro"),
                   ("Brainstorm across the 6M", "Jadili vyanzo kwa"),
                   ("Happened · escaped · system allowed", "Tafuta vyanzo vitatu")],
        "example": "A fishbone alone isn't enough: each competing idea has to be tested.",
        "example_cue": "Kisha jaribu mawazo yanayoshindana",
        "script": "Sasa tafuta chanzo kikuu, kwa ushahidi. Mnyororo wa kwa nini tano ni dhana, si "
                  "uthibitisho. Rudia kasoro kwa usalama ukiweza. Jadili vyanzo kwa watu, mashine, njia, "
                  "malighafi, vipimo na mazingira. Kisha jaribu mawazo yanayoshindana. Tafuta vyanzo "
                  "vitatu. Kwa nini ilitokea, kwa nini ilivuja, na nini kwenye mfumo kiliruhusu vyote. "
                  "Unaona kwa nini mchoro wa samaki pekee hautoshi?",
    },
    {
        "key": "p09", "num": 9, "title": "Corrective Action & Change Control",
        "points": [("Fix how it happened and how it escaped", "Shughulikia vyote"),
                   ("Engineered controls over reminders", "Pendelea udhibiti wa kihandisi"),
                   ("Check cycle time, safety, false rejects", "Angalia athari"),
                   ("Update FMEA, SOP, training", "Kisha sasisha FMEA")],
        "example": "A verbal 'check the fixture' became a scan: each fixture linked to its approved recipe.",
        "example_cue": "Kwenye laini ya Farhan",
        "script": "Rekebisha kila chanzo kilichothibitishwa. Shughulikia vyote, ilivyotokea na ilivyovuja. "
                  "Pendelea udhibiti wa kihandisi, kama vishikio vya ufunguo na kufuli za skani, si "
                  "vikumbusho. Angalia athari kwa muda wa mzunguko, usalama na ukataaji wa uongo. Kisha "
                  "sasisha FMEA, SOP na mafunzo. Kwenye laini ya Farhan, agizo la mdomo kukagua kishikio "
                  "likawa skani. Kila kishikio sasa kina programu yake rasmi. Utalifunga lini?",
    },
    {
        "key": "p10", "num": 10, "title": "Closure Criteria",
        "points": [("Installed ≠ proven", "Kuweka suluhisho"),
                   ("Challenge: good, bad, borderline parts", "lijaribu kwa vipande vizuri"),
                   ("Across shifts, models, changeovers", "Likague katika zamu"),
                   ("Every suspect unit decided, then sign-off", "Hakikisha kila kipande chenye shaka")],
        "example": "Farhan's rule: ten production days with no repeat before the board turns green.",
        "example_cue": "Farhan anasubiri siku kumi",
        "script": "Huu ndio mtego. Kuweka suluhisho si sawa na kulithibitisha. Ili kufunga, lijaribu kwa "
                  "vipande vizuri na vibovu vinavyojulikana, na vya mpakani. Likague katika zamu, modeli na "
                  "mabadiliko. Fuatilia kujirudia na mavuno kwa kipindi maalum. Hakikisha kila kipande "
                  "chenye shaka kina uamuzi. Kisha Ubora na mhusika watie sahihi. Farhan anasubiri siku "
                  "kumi za uzalishaji bila kujirudia. Ndipo ubao unakuwa kijani. Unapimaje haya yote?",
    },
    {
        "key": "p11", "num": 11, "title": "QRQC KPIs",
        "points": [("Response time: detection → containment", "Muda wa mwitikio ni"),
                   ("Containment coverage %", "Ufikiaji wa uzuiaji ni"),
                   ("First pass yield and defect rate", "Fuatilia mavuno ya mara ya kwanza"),
                   ("On-time action closure", "pima ufungaji wa hatua")],
        "example": "95% of suspect units found = not done: 5% are still out there.",
        "example_cue": "Ukipata asilimia",
        "script": "Tumia vipimo vilivyosawazishwa. Muda wa mwitikio ni kutoka kugundua hadi uzuiaji wa "
                  "kwanza wenye ufanisi. Ufikiaji wa uzuiaji ni sehemu ya vipande vyenye shaka ulivyopata. "
                  "Fuatilia mavuno ya mara ya kwanza na kiwango cha kasoro. Na pima ufungaji wa hatua kwa "
                  "wakati. Hili ni gumu kidogo. Ukipata asilimia tisini na tano ya vipande hivyo, bado "
                  "hujamaliza. Asilimia tano bado ziko nje. Tayari kwa kisa cha Farhan?",
    },
    {
        "key": "p12", "num": 12, "title": "Case Study: Focus Failure",
        "points": [("24 of 800 fail focus vs < 0.5% normal", "Baada ya mabadiliko"),
                   ("Hold work order + output since last good setup", "Farhan alishikilia agizo la kazi"),
                   ("Compare fixture, recipe, focus trend", "Timu ililinganisha"),
                   ("Test the recipe hypothesis", "Dhana yao")],
        "example": "The wrong focus recipe reproduced the failure on controlled samples. Only then was it "
                   "called the cause.",
        "example_cue": "Basi waliijaribu",
        "script": "Hiki ndicho kisa kamili. Baada ya mabadiliko, kamera ishirini na nne kati ya mia nane "
                  "zilifeli ulengaji. Kawaida ilikuwa chini ya nusu asilimia. Farhan alishikilia agizo la "
                  "kazi, na kila kitu tangu usanidi mzuri wa mwisho. Timu ililinganisha rekodi za vishikio, "
                  "matoleo ya programu na mienendo ya ulengaji. Dhana yao: programu mbaya ya ulengaji. Basi "
                  "waliijaribu kwa sampuli zilizodhibitiwa, na ilirudia kasoro. Ndipo tu wakakiita chanzo. "
                  "Timu yako ingesubiri?",
    },
    {
        "key": "p13", "num": 13, "title": "Case Study: Label Mismatch",
        "points": [("Carton label ≠ device inside", "Katoni ya kinasa video"),
                   ("Hold the pallet, match every serial", "Timu ilishikilia paleti"),
                   ("Trace scans and printer jobs", "Kisha wakafuatilia"),
                   ("Force serial-to-SKU match, log bypasses", "Basi suluhisho lililazimisha")],
        "example": "Root cause: the MES match was switched off during a printer fault, and nobody logged it.",
        "example_cue": "Ulinganisho wa MES",
        "script": "Kisa cha pili, kutoka ufungashaji. Katoni ya kinasa video ilionyesha SKU mbaya. Bidhaa "
                  "ndani ilifanya kazi kikamilifu. Lakini mteja angepata bidhaa tofauti. Timu ilishikilia "
                  "paleti, ikalinganisha kila namba ya mfululizo na lebo yake. Kisha wakafuatilia skani na "
                  "kazi za printa. Ulinganisho wa MES ulizimwa printa ilipoharibika. Hakuna aliyeandika. "
                  "Basi suluhisho lililazimisha namba ilingane na SKU kabla ya kuchapa, na kuandika kila "
                  "ukwepaji. Ungeangalia hapo?",
    },
    {
        "key": "p14", "num": 14, "title": "90-Day Deployment",
        "points": [("Pilot one high-risk area first", "Anza na eneo moja"),
                   ("Days 1–30: triggers, levels, board", "Siku thelathini za kwanza"),
                   ("Days 31–60: train leaders, run huddles", "Thelathini zinazofuata"),
                   ("Days 61–90: audit, link to FMEA, expand", "Thelathini za mwisho")],
        "example": "Roll out QRQC like an operating system, not a standalone form.",
        "example_cue": "sambaza QRQC kama mfumo",
        "script": "Sasa sambaza QRQC kama mfumo wa uendeshaji, si fomu tu. Anza na eneo moja la majaribio "
                  "lenye hatari kubwa, na uimarishe mbinu hapo. Siku thelathini za kwanza, weka vichochezi, "
                  "ngazi na ubao. Thelathini zinazofuata, fundisha viongozi wa laini, endesha vikao. "
                  "Thelathini za mwisho, kagua hatua, ziunganishe na FMEA, upanue kwa laini nyingine. Nani "
                  "anamiliki nini?",
    },
    {
        "key": "p15", "num": 15, "title": "The Issue Record & Roles",
        "points": [("Plant head sponsors", "Mkuu wa kiwanda anaufadhili"),
                   ("Quality owns the method", "Ubora unamiliki mbinu"),
                   ("Production owns the reaction", "Uzalishaji unamiliki"),
                   ("Engineering owns the technical fixes", "Na Uhandisi unamiliki"),
                   ("One record for every issue", "Weka rekodi moja")],
        "example": "The test: could someone rebuild the whole event from your record alone?",
        "example_cue": "Je, mtu angeweza kujenga upya",
        "script": "Mkuu wa kiwanda anaufadhili. Ubora unamiliki mbinu. Uzalishaji unamiliki mwitikio wa "
                  "papo hapo. Na Uhandisi unamiliki marekebisho ya kiufundi. Weka rekodi moja kwa kila "
                  "tatizo. Inabeba tatizo, picha na kipindi cha shaka. Inabeba uzuiaji na uhesabuji, "
                  "vyanzo, hatua na uthibitisho. Huu ndio mtihani. Je, mtu angeweza kujenga upya tukio zima "
                  "kwa rekodi yako pekee? Chukua hatua haraka, lakini funga kila mara kwa ushahidi.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "flow", "items": [
        {"label": "Detect, make it visible", "icon": "sensor", "with": 0},
        {"label": "Contain: protect the customer", "icon": "lock", "with": 1},
        {"label": "Cause with facts, prove the fix", "icon": "search", "tone": "good", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Reset the tester", "sub": "and run on", "icon": "power"},
            {"label": "Isolate the work order", "sub": "QRQC starts here", "icon": "lock"}]}},
    "p02": {"type": "icons", "items": [
        {"label": "Real place, real parts", "icon": "walk"}, {"label": "Facts, never blame", "icon": "search"},
        {"label": "React at once", "icon": "warning"}, {"label": "Containment is not the fix", "icon": "lock"}]},
    "p03": {"type": "flow", "items": [
        {"label": "Level 1: line or shift", "sub": "Stop, segregate, log", "icon": "person", "with": 0},
        {"label": "Level 2: cross-functional team", "sub": "Investigate and act", "icon": "gear", "with": 1},
        {"label": "Level 3: plant leaders", "sub": "Resources, the customer", "icon": "shield", "with": 2}]},
    "p04": {"type": "timeline", "items": [
        {"label": "Detect, find station and lot, isolate", "sub": "0–5", "span": 5, "icon": "sensor"},
        {"label": "Tell the lead and Quality, keep samples", "sub": "Next", "span": 8, "icon": "person"},
        {"label": "Find the last known good point", "sub": "Then", "span": 7, "icon": "search"},
        {"label": "Quarantine, record, assign", "sub": "By 30", "span": 10, "icon": "lock"}]},
    "p05": {"type": "icons", "items": [
        {"label": "What, where, when, who", "icon": "search", "with": 0},
        {"label": "How detected, how many", "icon": "count", "with": 1},
        {"label": "Rejects vs suspects", "icon": "stack", "with": 2}],
        "then": {"type": "stat", "value": 24, "suffix": " / 800", "icon": "camera", "label": "cameras failed focus",
                 "unit": "10:00 to noon, right after a lens fixture changeover", "with": "example"}},
    "p06": {"type": "icons", "items": [
        {"label": "Find the scope", "icon": "search"}, {"label": "Hold it", "icon": "lock"},
        {"label": "Screen by risk", "icon": "test"}, {"label": "Reconcile", "icon": "count"}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "2,000 suspect cameras", "icon": "stack", "with": "example"},
            {"label": "Good + failed + waiting", "icon": "count", "with": "example"},
            {"label": "= 2,000: none missing", "icon": "check", "tone": "good", "with": "example"}]}},
    "p07": {"type": "icons", "items": [
        {"label": "Open", "icon": "warning", "tone": "bad", "with": 1},
        {"label": "Verifying", "icon": "clock", "with": 1},
        {"label": "Proven", "sub": "Only then: green", "icon": "check", "tone": "good", "with": 1}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "New problems", "icon": "warning", "with": "example"},
            {"label": "Containment", "icon": "lock", "with": "example"},
            {"label": "Actions, escalations", "icon": "sequence", "with": "example"}]}},
    "p08": {"type": "icons", "items": [
        {"label": "People", "icon": "person", "with": 2}, {"label": "Machine", "icon": "gear", "with": 2},
        {"label": "Method", "icon": "clipboard", "with": 2}, {"label": "Material", "icon": "box", "with": 2},
        {"label": "Measurement", "icon": "scale", "with": 2}, {"label": "Environment", "icon": "wave", "with": 2}]},
    "p09": {"type": "icons", "items": [
        {"label": "Happened + escaped", "icon": "search"}, {"label": "Engineered controls", "icon": "key"},
        {"label": "Cycle time, safety", "icon": "clock"}, {"label": "FMEA, SOP, training", "icon": "clipboard"}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "“Check the fixture”", "sub": "A verbal reminder", "icon": "person"},
            {"label": "Fixture scan", "sub": "Linked to its approved recipe", "icon": "barcode"}]}},
    "p10": {"type": "icons", "items": [
        {"label": "Installed is not proven", "icon": "cross", "tone": "bad"}, {"label": "Challenge it", "icon": "test"},
        {"label": "Across shifts, models", "icon": "sequence"}, {"label": "Every unit decided", "icon": "check"}],
        "then": {"type": "stat", "value": 10, "suffix": " days", "icon": "calendar", "label": "of production with no repeat",
                 "unit": "before the board turns green", "with": "example"}},
    "p11": {"type": "icons", "items": [
        {"label": "Response time", "icon": "clock"}, {"label": "Containment coverage", "icon": "count"},
        {"label": "Yield, defect rate", "icon": "chartUp"}, {"label": "On-time closure", "icon": "calendar"}],
        "then": {"type": "stat", "value": 5, "suffix": "%", "icon": "warning", "label": "of suspect units still out there",
                 "unit": "Finding 95% is not done", "with": "example"}},
    "p12": {"type": "flow", "items": [
        {"label": "24 of 800 fail focus", "sub": "Normal: under 0.5%", "icon": "camera", "tone": "bad", "with": 0},
        {"label": "Hold since the last good setup", "icon": "lock", "with": 1},
        {"label": "Compare fixture, recipe, trend", "icon": "search", "with": 2},
        {"label": "Wrong recipe reproduced it", "sub": "Only then: the cause", "icon": "test", "tone": "good", "with": "example"}]},
    "p13": {"type": "flow", "items": [
        {"label": "Carton label ≠ device", "icon": "label", "tone": "bad", "with": 0},
        {"label": "Hold the pallet, match serials", "icon": "lock", "with": 1},
        {"label": "MES match switched off", "sub": "During a printer fault, not logged", "icon": "warning", "tone": "bad", "with": "example"},
        {"label": "Forced serial-to-SKU match", "sub": "Every bypass logged", "icon": "barcode", "tone": "good", "with": 3}]},
    "p14": {"type": "timeline", "items": [
        {"label": "Triggers, levels, board", "sub": "Days 1–30", "icon": "clipboard", "with": 1},
        {"label": "Train leaders, run huddles", "sub": "31–60", "icon": "person", "with": 2},
        {"label": "Audit, link to FMEA, expand", "sub": "61–90", "icon": "chartUp", "with": 3}]},
    "p15": {"type": "icons", "items": [
        {"label": "Plant head", "sub": "Sponsors", "icon": "person"}, {"label": "Quality", "sub": "The method", "icon": "shield"},
        {"label": "Production", "sub": "The reaction", "icon": "wrench"}, {"label": "Engineering", "sub": "The fixes", "icon": "gear"},
        {"label": "One record", "sub": "Every issue", "icon": "clipboard"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p07",
        "question": "1,900 of 2,000 suspect units have been found and screened. Is containment complete?",
        "options": ["Yes — 95% is good enough", "No — 100 suspect units are still unaccounted for",
                    "Yes, if the fix is installed"],
        "correct": 1,
        "explanation": "Containment coverage of 95% means 5% of the suspect population is still out there. "
                       "Containment is complete only when every unit is accounted for.",
        "q_script": "Swali fupi. Vipande elfu moja na mia tisa kati ya elfu mbili vyenye shaka vimepatikana "
                    "na kuchunguzwa. Uzuiaji umekamilika? Fikiria.",
        "a_script": "Hapana. Vipande mia moja vyenye shaka bado havijapatikana. Uzuiaji umekamilika tu kila "
                    "kipande kikipatikana.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "Focus failures jump at test right after a fixture changeover. The tester is reset and "
                    "passes. What should happen FIRST?",
        "options": ["Keep running — the tester passed", "Isolate units since the last good setup and record the evidence",
                    "Change the fixture back and say nothing", "Wait for the end-of-day meeting"],
        "correct": 1,
        "explanation": "Protect the customer first: hold everything since the last verified setup, keep samples "
                       "and records, then investigate. Resetting the tester hides the abnormality.",
        "q_script": "Moja zaidi, na hili ni kisa. Kasoro za ulengaji zinaruka mara baada ya kubadilisha "
                    "kishikio. Mtu anawasha upya kipimaji, na kinapita. Nini kifanyike kwanza? Fikiria.",
        "a_script": "Tenga kila kipande tangu usanidi mzuri wa mwisho, na urekodi ushahidi. Kisha chunguza. "
                    "Kuwasha upya kipimaji kunaficha tatizo tu.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
