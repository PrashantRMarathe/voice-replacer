"""gemba in Swahili, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Swahili neural female voice (sw-KE-ZuriNeural).

  bash tools/build_hindi.sh gemba_sw --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "gb_sw"
NAME = "gemba_sw"
LANG = "sw"
VOICE = "sw-KE-ZuriNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Swahili script for the voice. Longest first.
SPOKEN = {
    "Genbutsu": "Genbutsu",
    "Genjitsu": "Genjitsu",
    "Hancho": "Hancho",
    "Gemba": "Gemba",
    "PPE": "pii pii ii",
    "ESD": "ii esi dii",
    "3G": "tatu jii",
    "G": "jii",
    "A": "ei",
    "B": "bii",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Dashibodi ilisema zamu B ni wazembe. Vifaa vilivyoshindwa jaribio la sauti vilikuwa mara "
    "mbili ya zamu A. Mpango ulikuwa rahisi. Fundisha upya zamu B. Hakuna aliyekagua kifaa "
    "kimoja kilichoshindwa. Unalijua hili? Leo utajifunza Gemba, na 3G nyuma yake. Utaona "
    "jinsi ya kwenda mahali halisi, kukagua kitu halisi, na kuhakiki ukweli halisi. "
    "Tutamfuata Manoj, msimamizi wa uzalishaji wa laini ya vifaa vya masikioni."
)
OUTRO_SCRIPT = (
    "Basi, mambo matatu ya kukumbuka. Nenda mahali halisi, na tazama mizunguko halisi kabla "
    "ya kuamua. Shika kitu halisi, na ukilinganishe na kizuri. Na hakiki ukweli halisi, kwa "
    "idadi, nyakati na kigawanyo. Kazi yako wiki hii. Chagua tatizo moja linalojirudia, na "
    "fanya ziara ya 3G ya dakika thelathini. Kazi nzuri kumaliza somo hili. Ijayo, utajifunza "
    "Hancho, uongozi sakafuni."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "Go and See",
        "points": [("Gemba: the real place", "Gemba maana yake"),
                   ("Genbutsu: the real thing", "Genbutsu maana yake"),
                   ("Genjitsu: the real facts", "Genjitsu maana yake")],
        "example": "Manoj's rule: no decision on shift B until he'd held a failed earbud.",
        "example_cue": "Manoj aliweka sheria moja",
        "script": "Lean ina tabia rahisi. Nenda ukaone, kisha uamue. Ni maneno matatu ya Kijapani, yaitwayo "
                  "3G. Gemba maana yake ni mahali halisi, kazi inapofanyika. Genbutsu maana yake ni kitu "
                  "halisi, kama kipande kibovu. Genjitsu maana yake ni ukweli halisi. Manoj aliweka sheria "
                  "moja. Hakuna uamuzi kuhusu zamu B, hadi ashike kifaa kilichoshindwa mkononi. Kwa nini ni "
                  "muhimu?",
    },
    {
        "key": "p02", "num": 2, "title": "Why Reports Aren't Enough",
        "points": [("Dashboards show symptoms", "Dashibodi zinaonyesha"),
                   ("Reports hide the context", "Ripoti zinaficha"),
                   ("Facts stop the blame", "Na ukweli unazuia")],
        "example": "The dashboard showed shift B's failures. It didn't show why.",
        "example_cue": "Dashibodi ya Manoj",
        "script": "Kwa sababu ripoti husema nusu ya habari. Dashibodi zinaonyesha dalili, si chanzo. Ripoti "
                  "zinaficha mfuatano, njia za mkato na mazingira. Kipande, fixture au kituo cha kazi mara "
                  "nyingi huonyesha ushahidi usio kwenye jedwali. Na ukweli unazuia lawama, na pesa "
                  "zinazopotea kwa suluhisho baya. Dashibodi ya Manoj ilionyesha zamu B hushindwa zaidi. "
                  "Haikuonyesha sababu. Basi uanzie wapi?",
    },
    {
        "key": "p03", "num": 3, "title": "3G in One View",
        "points": [("Where did it happen?", "Gemba inauliza"),
                   ("What exactly was affected?", "Genbutsu inauliza"),
                   ("What actually occurred?", "Genjitsu inauliza")],
        "example": "Line 2 · audio test · left earbud · 22 of 1,100 on shift B",
        "example_cue": "Kwa Manoj",
        "script": "Fikiria kila G kama swali. Gemba inauliza, ilitokea wapi? Laini, kituo, hatua. Genbutsu "
                  "inauliza, nini hasa kiliathirika? Kifaa, kipande, chombo. Genjitsu inauliza, nini "
                  "kilitokea kweli? Muda, idadi na vipimo. Kwa Manoj, ilikuwa laini ya pili, jaribio la "
                  "sauti, na kifaa cha kushoto. Hitilafu ishirini na mbili kati ya elfu moja na mia moja, "
                  "zamu B. Basi twende mahali.",
    },
    {
        "key": "p04", "num": 4, "title": "Gemba: The Real Place",
        "points": [("Have a clear question", "Anza na swali wazi"),
                   ("Tell the area owner, wear the PPE", "Mwambie mwenye eneo"),
                   ("Watch several full cycles", "Tazama mizunguko kadhaa"),
                   ("Compare with the standard", "Linganisha unachoona")],
        "example": "Manoj's question: what's different at audio test on shift B?",
        "example_cue": "Swali la Manoj",
        "script": "Anza na swali wazi, na mchakato lengwa. Mwambie mwenye eneo unakuja, na fuata sheria za "
                  "PPE na ESD. Tazama mizunguko kadhaa kamili, bila kuingilia. Linganisha unachoona na kazi "
                  "sanifu iliyoidhinishwa. Kisha uliza maswali ya haki, na andika pengo pamoja na muda na "
                  "mahali. Swali la Manoj lilikuwa fupi. Nini tofauti kwenye jaribio la sauti zamu B? Uwe "
                  "na tabia gani huko?",
    },
    {
        "key": "p05", "num": 5, "title": "Gemba Manners",
        "points": [("si ukaguzi wa kushtukiza", "ukaguzi wa kushtukiza"),
                   ("Listen before suggesting", "Sikiliza kabla"),
                   ("Never judge from one cycle", "usihukumu")],
        "example": "Manoj stayed through a full shift B hour, and asked: “What makes this job hard?”",
        "example_cue": "Manoj alikaa saa nzima zamu B",
        "script": "Ziara ya Gemba si ukaguzi wa kushtukiza, wala kumtafuta wa kulaumiwa. Sikiliza kabla ya "
                  "kupendekeza. Usikatize kazi muhimu. Na usihukumu kwa mzunguko mmoja, kwa sababu unaweza "
                  "kukupotosha. Manoj alikaa saa nzima zamu B. Aliuliza swali moja. Nini kinafanya kazi hii "
                  "iwe ngumu kwako? Majibu yalimshangaza. Lakini ushike nini mkononi?",
    },
    {
        "key": "p06", "num": 6, "title": "Genbutsu: The Real Thing",
        "points": [("The failed unit, the part, the tool", "Yaani kifaa kilichoshindwa"),
                   ("Record model, lot, time, station", "Andika modeli"),
                   ("Compare bad with good", "Linganisha kibovu")],
        "example": "Failed left earbuds: dull, grainy solder on the speaker wire. Good ones: bright and "
                   "smooth.",
        "example_cue": "Manoj alilinganisha",
        "script": "Shika kitu halisi. Yaani kifaa kilichoshindwa, kijenzi, fixture au chombo. Andika "
                  "modeli, loti, muda na kituo kabla ya kukigusa. Kikague bila kubadilisha ushahidi. "
                  "Linganisha kibovu na kizuri, kando kwa kando, kwenye mwanga mmoja. Manoj alilinganisha "
                  "vifaa vya kushoto vilivyoshindwa na vizuri. Viungo vya solder vilivyoshindwa vilionekana "
                  "butu na vya chembechembe. Chanzo ni nini?",
    },
    {
        "key": "p07", "num": 7, "title": "Safety Comes First",
        "points": [("Never bypass an interlock", "Usiwahi kukwepa"),
                   ("Lockout before opening equipment", "Funga kwanza"),
                   ("ESD handling for electronics", "Shika vifaa vya kielektroniki")],
        "example": "Manoj asked the technician to cool and lock out the iron before checking it.",
        "example_cue": "Manoj alimwomba fundi",
        "script": "Sheria moja inashinda udadisi. Usiwahi kukwepa interlock, wala kufungua mashine yenye "
                  "umeme, ili tu kuona kitu halisi. Funga kwanza, na mtu aliyehitimu afanye. Shika vifaa "
                  "vya kielektroniki kwa kinga ya ESD, la sivyo utaunda kasoro mpya. Manoj alimwomba fundi "
                  "apoze na kufunga kituo cha solder kabla ya kukikagua. Ushahidi salama ni ushahidi mzuri. "
                  "Sasa, je ukweli?",
    },
    {
        "key": "p08", "num": 8, "title": "Genjitsu: The Real Facts",
        "points": [("Facts, not opinions", "Badilisha maoni"),
                   ("idadi zenye kigawanyo", "Tumia idadi"),
                   ("A signal isn't proof", "ni ishara")],
        "example": "Shift B: 22 of 1,100 (2.0%). Shift A: 9 of 1,050 (0.9%).",
        "example_cue": "Zamu B ilikuwa na",
        "script": "Badilisha maoni kwa ukweli. Jaribio ni polepole ni maoni. Muda wa kati ulipanda kutoka "
                  "sekunde arobaini na sita hadi sitini na moja ni ukweli. Tumia idadi zenye kigawanyo, na "
                  "nyakati sahihi. Zamu B ilikuwa na hitilafu ishirini na mbili kati ya elfu moja na mia "
                  "moja. Zamu A, tisa kwa karibu elfu. Hii ni ishara ya kuchunguza. Je, inathibitisha zamu "
                  "B ni chanzo?",
    },
    {
        "key": "p09", "num": 9, "title": "One Connected Investigation",
        "points": [("Define and contain first", "Eleza tatizo"),
                   ("Place, thing, facts, together", "nenda mahali"),
                   ("Test causes before fixing", "Kisha jaribu")],
        "example": "Manoj held suspect earbuds from shift B before anything else.",
        "example_cue": "Manoj alizuia",
        "script": "Hapana. Basi tumia 3G kama uchunguzi mmoja uliounganika, si visanduku vitatu vya kuweka "
                  "alama. Eleza tatizo kwa namba, na mlinde mteja kwanza. Kisha nenda mahali, kagua kitu, "
                  "na kusanya ukweli, pamoja. Kisha jaribu visababishi, kabla ya kubadilisha chochote kwa "
                  "kudumu. Manoj alizuia kwanza vifaa vyote vya shaka vya zamu B. Kisha akarudi kituoni. "
                  "Mahali palimwonyesha nini?",
    },
    {
        "key": "p10", "num": 10, "title": "What the Place Showed",
        "points": [("Same people, same method", "ilifuata njia ile ile"),
                   ("A different soldering tip", "ncha ya solder"),
                   ("Changed on Monday night", "imebadilishwa Jumatatu")],
        "example": "Shift B's iron had a smaller tip from the spares crib. Not the standard one.",
        "example_cue": "Ilitoka stoo",
        "script": "Mwanzoni, hakuna kilichoonekana vibaya. Zamu B ilifuata njia ile ile ya zamu A, hatua "
                  "kwa hatua. Kisha Manoj aliangalia kwa makini ncha ya solder. Ilikuwa ndogo kuliko ya "
                  "kituo cha zamu A. Ilikuwa imebadilishwa Jumatatu usiku. Ilitoka stoo ya vipuri, na "
                  "haikuwa ncha sanifu. Je, ncha ndogo inaweza kufanya kiungo dhaifu? Ungejuaje?",
    },
    {
        "key": "p11", "num": 11, "title": "What the Facts Showed",
        "points": [("Failures by station and time", "Manoj alipanga"),
                   ("Started right after the tip change", "Zilianza zamu"),
                   ("A controlled trial confirmed it", "Kisha jaribio lililodhibitiwa")],
        "example": "Trial: standard tip 1 failure in 300. Smaller tip: 7 in 300.",
        "example_cue": "Kwa ncha sanifu",
        "script": "Manoj alipanga kila hitilafu kwa kituo, muda na loti. Zilianza zamu iliyofuata "
                  "ubadilishaji wa ncha, na kwenye kituo hicho tu. Kisha jaribio lililodhibitiwa, "
                  "lililoidhinishwa na uhandisi, lilipima ncha zote mbili. Kwa ncha sanifu, kifaa kimoja "
                  "kilishindwa kati ya mia tatu. Kwa ncha ndogo, saba. Ncha ndogo haikuweka joto la kutosha "
                  "kwenye kiungo. Basi, zamu B walikuwa wazembe?",
    },
    {
        "key": "p12", "num": 12, "title": "3G Feeds Root Cause",
        "points": [("Every why backed by evidence", "kila why"),
                   ("Never end at “operator error”", "Usimalize"),
                   ("Ask what made the error possible", "Uliza hali gani ya mchakato")],
        "example": "Root cause: the spares crib stocked the wrong tip, and the standard didn't name it.",
        "example_cue": "Why ya mwisho ya Manoj",
        "script": "Hapana. 3G inavipa zana zako za chanzo ushahidi halisi. Kwa why tano, kila why lazima "
                  "iungwe na kitu ulichoona au kupima. Usimalize kwa kosa la mwendeshaji, au mafunzo zaidi. "
                  "Uliza hali gani ya mchakato iliwezesha kosa. Why ya mwisho ya Manoj ilikuwa wazi. Stoo "
                  "ya vipuri ilikuwa na ncha mbaya, na sanifu haikutaja aina ya ncha. Basi alibadilisha "
                  "nini?",
    },
    {
        "key": "p13", "num": 13, "title": "Fix and Verify",
        "points": [("Correct tip, named on the standard", "ilitaja aina ya ncha"),
                   ("Tip check at every shift start", "Ukaguzi wa ncha"),
                   ("Verified over five shifts", "alihakiki matokeo")],
        "example": "Shift B: 20 per 1,000 down to 8 per 1,000, level with shift A.",
        "example_cue": "Hitilafu za zamu B zilishuka",
        "script": "Suluhisho lilikuwa rahisi. Sanifu sasa ilitaja aina ya ncha, na stoo ilikuwa na sahihi "
                  "tu. Ukaguzi wa ncha uliingia kwenye utaratibu wa mwanzo wa zamu. Kisha alihakiki matokeo "
                  "kwa zamu tano kamili, si saa moja nzuri. Hitilafu za zamu B zilishuka kutoka ishirini "
                  "kwa elfu hadi nane, sawa na zamu A. Na zamu B haikuhitaji mafunzo upya. Ungefanyaje hii "
                  "iwe tabia ya kila siku?",
    },
    {
        "key": "p14", "num": 14, "title": "The 30-Minute Gemba Walk",
        "points": [("Purpose and safety first", "pitia usalama"),
                   ("Observe, then check the thing and data", "tazama mchakato"),
                   ("Agree containment and an owner", "kubalianeni udhibiti")],
        "example": "Manoj's question at every stop: “What's the standard, and what's actually happening?”",
        "example_cue": "Swali pendwa la Manoj",
        "script": "Ifanye kazi sanifu. Katika matembezi ya dakika thelathini, kwanza pitia usalama, pengo "
                  "na lengo lako. Kisha tazama mchakato pale kazi inapofanyika kwa dakika kumi. Kagua kitu "
                  "kilichoathirika, na hakiki data muhimu. Uliza timu visababishi, kubalianeni udhibiti, na "
                  "taja mwenye jukumu na tarehe. Swali pendwa la Manoj ni rahisi. Sanifu ni nini, na nini "
                  "kinatokea kweli? Wewe ungeuliza nini?",
    },
    {
        "key": "p15", "num": 15, "title": "Mistakes to Avoid",
        "points": [("Managing from the dashboard", "Kuongoza kwa dashibodi"),
                   ("Treating one sample as the truth", "Kuchukua sampuli moja"),
                   ("Closing after training", "Kufunga tatizo")],
        "example": "Manoj now spends his first 30 minutes of every shift at the gemba.",
        "example_cue": "Manoj sasa",
        "script": "Jihadhari na makosa ya kawaida. Kuongoza kwa dashibodi tu. Kutegemea mahojiano, bila "
                  "kushika kipande. Kuchukua sampuli moja kama ukweli. Kubadilisha mipangilio wakati wa "
                  "uchunguzi, na kuharibu ushahidi. Kufunga tatizo baada ya mafunzo, bila kuhakiki "
                  "limekoma. Manoj sasa hutumia dakika thelathini za kwanza za kila zamu kwenye Gemba. Nawe "
                  "ungeweza?",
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
        "q_script": "Swali fupi. Kauli ipi hapa ni ukweli halisi? Chukua sekunde chache.",
        "a_script": "Ni ya mwisho. Ina idadi, kigawanyo na upeo unaoweza kuhakiki. Hizo mbili nyingine ni "
                    "maoni tu.",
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
        "q_script": "Moja zaidi, na hii ni hali halisi. Dashibodi inaonyesha zamu moja yenye kasoro mara "
                    "mbili. Meneja anataka kuifundisha upya. Nini kifanyike kwanza? Fikiria.",
        "a_script": "Nenda ukaone. Tembelea kituo, shika vifaa vilivyoshindwa, na hakiki ukweli. Tofauti kati "
                    "ya zamu ni ishara, si uthibitisho.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
