"""kaizen in Swahili, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Swahili neural female voice (sw-KE-ZuriNeural).

  bash tools/build_hindi.sh kaizen_sw --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "kz_sw"
NAME = "kaizen_sw"
LANG = "sw"
VOICE = "sw-KE-ZuriNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Swahili script for the voice. Longest first.
SPOKEN = {
    "Low Cost Automation": "lou kosti otomeshon",
    "Kaizen": "Kaizen",
    "Gemba": "Gemba",
    "Check": "cheki",
    "Plan": "plani",
    "PDCA": "pii dii sii ei",
    "SDCA": "esi dii sii ei",
    "ECRS": "ii sii aa esi",
    "TAKT": "takti",
    "SOP": "esi ou pii",
    "Act": "akti",
    "Do": "du",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Kila skrini kwenye laini ya Suresh ilipinduliwa mara mbili. Kifudifudi, kisha juu tena. "
    "Hakuna aliyeuliza kwa nini. Ilikuwa desturi tu. Unalijua hili? Katika somo hili, "
    "utajifunza Kaizen, uboreshaji endelevu. Utaona jinsi mabadiliko madogo yaliyojaribiwa, "
    "ya watu wanaofanya kazi, yanaleta matokeo makubwa. Tutamfuata Suresh, kiongozi wa laini "
    "ya kuunganisha skrini."
)
OUTRO_SCRIPT = (
    "Basi, mambo matatu ya kukumbuka. Kaizen ni tabia ya kila siku, si tukio la mara moja. "
    "Jaribu kidogo, pima kwa uaminifu, na hakikisha hakuna kingine kilichozorota. Na fanya "
    "kila faida kuwa kiwango, ili iwe mwanzo wa inayofuata. Kazi yako wiki hii: muulize "
    "mwendeshaji mmoja nini hufanya kazi yake ngumu, na jaribu suluhisho moja dogo. Hongera "
    "kumaliza somo hili. Ijayo, utajifunza Low Cost Automation."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Kaizen Means",
        "points": [("Change for the better", "badiliko kwa bora"),
                   ("Many small, disciplined changes", "mabadiliko madogo mengi"),
                   ("Made by the people closest to the work", "Hufanywa na watu")],
        "example": "Suresh's line: two flips of every monitor, every unit, every shift.",
        "example_cue": "Kwenye laini ya Suresh",
        "script": "Kaizen ni neno la Kijapani linalomaanisha badiliko kwa bora. Kiwandani, ni uboreshaji "
                  "endelevu kupitia mabadiliko madogo mengi. Hufanywa na watu walio karibu na kazi, kila "
                  "siku. Si mradi mmoja mkubwa kwa mwaka. Kwenye laini ya Suresh, kila skrini ilipinduliwa "
                  "mara mbili, kila zamu. Ni maelfu ya kubeba mizigo mizito kwa wiki. Basi nini hufanya "
                  "uboreshaji kuwa Kaizen?",
    },
    {
        "key": "p02", "num": 2, "title": "What Makes It Kaizen",
        "points": [("Continuous and people-driven", "Ni endelevu"),
                   ("Starts at the gemba", "Inaanza Gemba"),
                   ("Low cost first, backed by data", "Hujaribu mawazo ya gharama nafuu"),
                   ("Ends in a new standard", "Na inaishia")],
        "example": "Each improved standard is the baseline for the next Kaizen.",
        "example_cue": "Kisha mzunguko",
        "script": "Mambo machache yanaitofautisha. Ni endelevu, na inaendeshwa na watu, si wahandisi tu. "
                  "Inaanza Gemba, na unachokiona kweli. Hujaribu mawazo ya gharama nafuu kwanza, na hupima "
                  "matokeo kwa data. Na inaishia kwa kiwango kipya, njia bora unayoijua leo. Kisha mzunguko "
                  "unaanza tena, kutoka msingi huo mpya. Inahitaji fikra gani?",
    },
    {
        "key": "p03", "num": 3, "title": "The Kaizen Mindset",
        "points": [("Every process can improve", "Kila mchakato unaweza"),
                   ("Problems are for learning, not blame", "Matatizo ni"),
                   ("Creativity before capital", "ubunifu kabla ya mtaji")],
        "example": "“We've always flipped it” is exactly the sentence Kaizen questions.",
        "example_cue": "Tumefanya hivyo",
        "script": "Inaanza na imani. Kila mchakato unaweza kuboreshwa, hata mzuri. Matatizo ni nafasi za "
                  "kujifunza, si sababu ya kumlaumu mtu. Nenda uone kabla ya kuamua. Tumia ubunifu kabla ya "
                  "mtaji. Alama ya utepe mara nyingi hushinda mashine mpya. Tumefanya hivyo siku zote ndiyo "
                  "sentensi ambayo Kaizen huihoji. Uliisikia lini mara ya mwisho kwenye laini yako?",
    },
    {
        "key": "p04", "num": 4, "title": "Types of Kaizen",
        "points": [("Daily Kaizen: minutes to days", "Daily Kaizen"),
                   ("Point Kaizen: one specific loss", "Point Kaizen"),
                   ("Kaizen event: three to five days", "Kaizen event"),
                   ("System Kaizen: end-to-end flow", "System Kaizen")],
        "example": "The double flip: a point Kaizen, owned by Suresh's own team.",
        "example_cue": "Kupindua mara mbili",
        "script": "Kaizen ina ukubwa tofauti. Daily Kaizen ni ndogo na ya eneo, kama kusogeza zana karibu. "
                  "Point Kaizen inalenga hasara moja, kwa saa au siku. Kaizen event huleta timu ya idara "
                  "mbalimbali kwa siku tatu hadi tano. System Kaizen hurekebisha mtiririko kati ya idara, "
                  "kwa wiki. Kupindua mara mbili kulikuwa point Kaizen ya timu ya Suresh. Ukubwa upi unafaa "
                  "tatizo lako kubwa?",
    },
    {
        "key": "p05", "num": 5, "title": "Kaizen Runs on PDCA",
        "points": [("Plan: observe, define, find the cause", "Plan ni"),
                   ("Do: a small, safe trial", "Do ni"),
                   ("Check: compare with the baseline", "Check ni"),
                   ("Act: standardize, or learn and repeat", "Act ni")],
        "example": "SDCA holds the standard. PDCA improves it.",
        "example_cue": "Pacha wake",
        "script": "Kila Kaizen hufuata PDCA. Plan ni kuchunguza, kufafanua pengo, na kupata chanzo. Do ni "
                  "jaribio dogo, salama. Check ni kulinganisha matokeo na msingi na lengo. Act ni kuifanya "
                  "kiwango, au kujifunza na kujaribu tena. Pacha wake ni SDCA, unaoshikilia kiwango. Timu "
                  "imara hubadilishana kati ya hivi viwili. Bila PDCA, wazo ni badiliko lisilojaribiwa. "
                  "Unaanzia wapi?",
    },
    {
        "key": "p06", "num": 6, "title": "See It at the Gemba",
        "points": [("Watch the work as it really is", "Tazama kazi"),
                   ("Count walking, reaching, flipping", "Hesabu kutembea"),
                   ("Ask what makes the job hard", "Waulize waendeshaji")],
        "example": "Flip face down to fit the stand, flip face up to test. Two lifts of a 6 kg monitor.",
        "example_cue": "Timu ya Suresh iliona",
        "script": "Gemba, bila shaka. Tazama kazi ilivyo kweli, si jinsi SOP inavyosema. Hesabu kutembea, "
                  "kunyoosha mkono, kutafuta na kubeba. Waulize waendeshaji nini hufanya kazi yao ngumu. "
                  "Timu ya Suresh iliona mara moja. Kila skrini ililazwa kifudifudi kuweka stendi, kisha "
                  "juu tena kwa jaribio. Kubeba mara mbili skrini ya kilo sita, kila mara. Ungeandika nini?",
    },
    {
        "key": "p07", "num": 7, "title": "Define the Problem",
        "points": [("Symptom, then the facts", "Anza na dalili"),
                   ("Measure the loss", "Pima hasara"),
                   ("A target with a deadline", "Weka lengo")],
        "example": "Cycle 38 s vs 35 s TAKT. 2 flips per unit. 15 panel scratches per 1,000.",
        "example_cue": "Ukweli wa Suresh",
        "script": "Anza na dalili. Laini ilikosa lengo la kila saa. Kisha pata ukweli. Pima hasara, na "
                  "tenga ukweli na maoni. Ukweli wa Suresh ulikuwa wazi. Cycle time ilikuwa sekunde "
                  "thelathini na nane, dhidi ya TAKT ya thelathini na tano. Kila mpinduo ulihatarisha "
                  "mkwaruzo, na paneli kumi na tano kati ya elfu zilikwaruzwa. Weka lengo lenye tarehe, "
                  "bila suluhisho. Ungelenga nini?",
    },
    {
        "key": "p08", "num": 8, "title": "Generate Ideas",
        "points": [("Ask the operators first", "Waulize waendeshaji"),
                   ("Use ECRS", "Tumia ECRS"),
                   ("Look at other lines", "Angalia laini nyingine")],
        "example": "Leela, an operator: “Why not fit the stand while the monitor's still in its tray?”",
        "example_cue": "Leela, mwendeshaji",
        "script": "Sasa toa mawazo, mengi. Waulize waendeshaji kwanza. Nini hufanya kazi hii ngumu? Nini "
                  "kingeondoa hatua moja? Tumia ECRS, ondoa, unganisha, panga upya na rahisisha. Angalia "
                  "laini nyingine, na sekta nyingine pia. Leela, mwendeshaji wa zamu ya usiku, alikuwa na "
                  "wazo bora. Kwa nini usiweke stendi skrini ikiwa bado kifudifudi, kwenye trei? Kwa nini "
                  "hakuna aliyemwuliza?",
    },
    {
        "key": "p09", "num": 9, "title": "Choose the Idea",
        "points": [("Safety and quality are gates", "Usalama na ubora"),
                   ("Score impact, ease, cost, speed", "Kisha pima"),
                   ("It must fix a verified cause", "Wazo lazima")],
        "example": "Leela's idea: high on impact, ease and cost. It won.",
        "example_cue": "Wazo la Leela",
        "script": "Chagua kwa kadi rahisi ya alama. Usalama na ubora ni milango. Ukishindwa hapo, wazo "
                  "linatoka, hata alama zake ziwe zipi. Kisha pima athari, urahisi, gharama na kasi, kwa "
                  "uzito uliokubaliwa. Wazo lazima litatue chanzo ulichothibitisha. Liwe rahisi kwa kila "
                  "mtu kufuata. Wazo la Leela lilipata alama juu kwa athari, urahisi na gharama. "
                  "Lilishinda. Ungelijaribu vipi?",
    },
    {
        "key": "p10", "num": 10, "title": "Trial It Small",
        "points": [("A hypothesis and a scope", "Andika dhana"),
                   ("Same measures as the baseline", "Pima kwa njia ile ile"),
                   ("Watch the people, not just the numbers", "Tazama waendeshaji")],
        "example": "One station, one shift: re-sequenced steps and a foam pad in the tray. Cost: almost "
                   "nothing.",
        "example_cue": "Jaribio la Suresh",
        "script": "Kidogo na salama, kwanza. Andika dhana. Tukiweka stendi kwenye trei, mipinduo yote "
                  "miwili inatoweka. Weka wigo, kituo kimoja na zamu moja. Pima kwa njia ile ile ya msingi. "
                  "Tazama waendeshaji, si namba tu. Jaribio la Suresh lilikuwa kituo kimoja, zamu moja. "
                  "Lilitumia mpangilio mpya wa kazi na pedi ya povu kwenye trei. Liligharimu karibu bure. "
                  "Nini kilitokea?",
    },
    {
        "key": "p11", "num": 11, "title": "Check the Results",
        "points": [("Cycle time: 38 s down to 33 s", "Cycle time ilishuka"),
                   ("Flips per unit: 2 down to 0", "Mipinduo yote"),
                   ("Scratches: 15 down to 3 per 1,000", "Mikwaruzo ilishuka"),
                   ("Nothing else got worse", "hakuna kingine kilichozorota")],
        "example": "Balanced rule: the target improves, and safety, quality and delivery don't suffer.",
        "example_cue": "Hiyo ndiyo kanuni ya usawa",
        "script": "Cycle time ilishuka hadi sekunde thelathini na tatu, ndani ya TAKT. Mipinduo yote "
                  "ilitoweka. Mikwaruzo ilishuka kutoka kumi na tano hadi tatu kwa elfu. Timu ilihakikisha "
                  "hakuna kingine kilichozorota. Majaribio, usalama na kituo kifuatacho vilibaki sawa. "
                  "Waendeshaji walihisi tofauti mgongoni kufikia mchana. Hiyo ndiyo kanuni ya usawa. "
                  "Kuboresha namba moja ukiharibu nyingine si Kaizen. Utajuaje itadumu?",
    },
    {
        "key": "p12", "num": 12, "title": "Measure Honestly",
        "points": [("Same definitions, before and after", "Tumia maana zile zile"),
                   ("Count good output, not gross", "Hesabu matokeo mazuri"),
                   ("Check again at 30, 60, 90 days", "kagua tena")],
        "example": "Day 30: still 33 s. Day 90: still 33 s, and 3 scratches per 1,000.",
        "example_cue": "Suresh alikagua",
        "script": "Pima kwa uaminifu. Tumia maana zile zile kabla na baada. Hesabu matokeo mazuri, si "
                  "jumla. Onyesha badiliko halisi, si asilimia tu. Hakikisha kitu kingine, kama "
                  "mchanganyiko rahisi wa modeli, hakikusababisha. Kisha kagua tena siku ya thelathini, "
                  "sitini na tisini. Suresh alikagua siku ya thelathini, na tisini. Bado sekunde thelathini "
                  "na tatu. Nini huifunga?",
    },
    {
        "key": "p13", "num": 13, "title": "Standardize the Gain",
        "points": [("Update the SOP and standard work", "Sasisha SOP"),
                   ("Train everyone, remove the old way", "Funza kila mwendeshaji"),
                   ("Name an owner and audit it", "Teua mwenye jukumu")],
        "example": "The old flip instructions were removed from every station the same week.",
        "example_cue": "Suresh aliondoa",
        "script": "Kaizen haijaisha hadi iwe kiwango. Sasisha SOP na kazi sanifu. Funza kila mwendeshaji, "
                  "na hakikisha wameelewa. Ondoa njia ya zamani, asirudi mtu nyuma. Teua mwenye jukumu, na "
                  "ukague. Suresh aliondoa maagizo ya kupindua kila kituo, wiki hiyo hiyo. Njia mpya ikawa "
                  "msingi. Na msingi ndipo Kaizen ijayo inapoanza. Utaendeleaje kupata mawazo?",
    },
    {
        "key": "p14", "num": 14, "title": "Make It a Habit",
        "points": [("A visible idea board", "Ubao wa mawazo unaoonekana"),
                   ("Quick replies to every idea", "Jibu kila wazo"),
                   ("Recognize the people", "Tambua watu")],
        "example": "Suresh's team: 40 ideas in 3 months, 27 tested, 19 standardized.",
        "example_cue": "Kwa miezi mitatu",
        "script": "Fanya Kaizen tabia ya kila siku. Ubao wa mawazo unaoonekana huonyesha watu kuwa mawazo "
                  "yao yana thamani. Jibu kila wazo ndani ya wiki, hata jibu likiwa hapana. Tambua watu, si "
                  "akiba tu. Kagua mawazo kila wiki. Kwa miezi mitatu, timu ya Suresh ilirekodi mawazo "
                  "arobaini. Ilijaribu ishirini na saba, ikafanya kiwango kumi na tisa. Laini yako "
                  "ingekuwaje?",
    },
    {
        "key": "p15", "num": 15, "title": "Start Tomorrow",
        "points": [("Pick one recurring pain", "Chagua tatizo moja"),
                   ("Watch ten cycles, talk to the team", "Tazama mizunguko kumi"),
                   ("Test the smallest safe fix", "jaribu suluhisho dogo")],
        "example": "Kaizen = small improvements × disciplined repetition × ownership.",
        "example_cue": "Maboresho madogo",
        "script": "Hivi ndivyo utakavyoanza kesho. Chagua tatizo moja linalojirudia kwenye laini yako. "
                  "Tazama mizunguko kumi, na pima hasara. Ongea na wanaofanya kazi, na weka lengo moja "
                  "linalopimika. Kisha jaribu suluhisho dogo salama zaidi. Likifaulu, lifanye kiwango. "
                  "Maboresho madogo, yakirudiwa kwa nidhamu, na watu wanaoyamiliki. Hivyo laini za kawaida "
                  "huwa bora. Utamwuliza nani kwanza?",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Change for the better", "icon": "chartUp", "with": 0},
        {"label": "Small steps", "icon": "sequence", "with": 1},
        {"label": "By the team", "icon": "person", "tone": "good", "with": 2}],
        "then": {"type": "stat", "value": 2, "icon": "weight", "label": "flips of every monitor",
                 "unit": "every unit, every shift", "with": "example"}},
    "p02": {"type": "icons", "items": [
        {"label": "Continuous", "icon": "sequence", "with": 0},
        {"label": "Gemba-based", "icon": "walk", "with": 1},
        {"label": "Low cost, data", "icon": "scale", "with": 2},
        {"label": "New standard", "icon": "clipboard", "tone": "good", "with": 3}]},
    "p03": {"type": "versus", "items": [
        {"label": "“We've always done it”", "sub": "Accept the loss", "icon": "cross", "tone": "bad", "with": "example"},
        {"label": "“Every process can improve”", "sub": "Kaizen", "icon": "check", "tone": "good", "with": 0}]},
    "p04": {"type": "ladder", "top": "BIGGEST", "bottom": "SMALLEST", "items": [
        {"label": "System Kaizen", "sub": "Weeks", "icon": "stack", "with": 3},
        {"label": "Kaizen event", "sub": "3–5 days", "icon": "calendar", "with": 2},
        {"label": "Point Kaizen", "sub": "Hours to days", "icon": "pin", "with": 1},
        {"label": "Daily Kaizen", "sub": "Minutes", "icon": "hand", "with": 0}]},
    "p05": {"type": "flow", "items": [
        {"label": "Plan", "icon": "clipboard", "with": 0},
        {"label": "Do", "icon": "wrench", "with": 1},
        {"label": "Check", "icon": "search", "with": 2},
        {"label": "Act", "icon": "check", "tone": "good", "with": 3}]},
    "p06": {"type": "flow", "items": [
        {"label": "Face down: fit stand", "icon": "weight", "tone": "bad", "with": "example"},
        {"label": "Face up: test", "icon": "weight", "tone": "bad", "with": "example"},
        {"label": "Two 6 kg lifts", "icon": "warning", "tone": "bad", "with": "example"}]},
    "p07": {"type": "bars", "label": "TAKT", "value": 35, "suffix": " s", "with": "example", "items": [
        {"label": "Cycle time", "value": 38, "tone": "bad", "with": "example"}]},
    "p08": {"type": "icons", "items": [
        {"label": "Ask operators", "icon": "person", "with": 0},
        {"label": "ECRS", "icon": "key", "with": 1},
        {"label": "Other lines", "icon": "search", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Flip twice", "sub": "Today", "icon": "weight", "tone": "bad", "with": "example"},
            {"label": "Fit stand in the tray", "sub": "Leela's idea", "icon": "check", "tone": "good", "with": "example"}]}},
    "p09": {"type": "icons", "with": "example", "items": [
        {"label": "Robot arm", "sub": "Score 2.4", "icon": "gear", "with": "example"},
        {"label": "Lifting aid", "sub": "Score 3.6", "icon": "weight", "with": "example"},
        {"label": "Leela's idea", "sub": "Score 4.7 of 5", "icon": "check", "tone": "good", "with": "example"}]},
    "p10": {"type": "doc", "items": [
        {"label": "Hypothesis: both flips disappear", "icon": "key", "with": 0},
        {"label": "Scope: one station, one shift", "icon": "pin", "with": 0},
        {"label": "Same measures as baseline", "icon": "scale", "with": 1},
        {"label": "Foam pad + new sequence", "icon": "shape", "with": "example"}]},
    "p11": {"type": "compare", "before": {"label": "Before", "value": 15}, "after": {"label": "Trial", "value": 3},
            "unit": "panel scratches per 1,000 monitors", "note": "Cycle 38 s → 33 s · flips 2 → 0", "with": 2},
    "p12": {"type": "timeline", "items": [
        {"label": "Baseline", "sub": "Before", "icon": "clipboard", "with": 0},
        {"label": "Still 33 s", "sub": "Day 30", "icon": "check", "with": "example"},
        {"label": "Still 33 s", "sub": "Day 90", "icon": "check", "tone": "good", "with": "example"}]},
    "p13": {"type": "flow", "items": [
        {"label": "Update SOP", "icon": "clipboard", "with": 0},
        {"label": "Train, remove old way", "icon": "person", "with": 1},
        {"label": "Owner and audit", "icon": "search", "tone": "good", "with": 2}]},
    "p14": {"type": "bars", "label": "", "note": "Suresh's team, first three months", "with": "example", "items": [
        {"label": "Ideas", "value": 40, "with": "example"},
        {"label": "Tested", "value": 27, "with": "example"},
        {"label": "Standardized", "value": 19, "tone": "good", "with": "example"}]},
    "p15": {"type": "steps", "items": [
        {"label": "One recurring pain", "with": 0},
        {"label": "Ten cycles, talk to the team", "with": 1},
        {"label": "Smallest safe fix", "with": 2},
        {"label": "Standardize", "with": "example"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "Which is the best Kaizen problem statement?",
        "options": ["“We need a robot arm on the monitor line”",
                    "“Cycle time is 38 s vs a 35 s TAKT, with 2 flips per unit; reach 35 s in 4 weeks”",
                    "“Operators are too slow”"],
        "correct": 1,
        "explanation": "A good statement has the measured gap, the observed loss and a target with a deadline, "
                       "without naming a solution or blaming people.",
        "q_script": "Swali fupi. Ipi ni kauli bora ya tatizo la Kaizen? Chukua sekunde chache.",
        "a_script": "Ni ya pili. Ina pengo lililopimwa, hasara iliyoonekana, na lengo lenye tarehe. Nyingine "
                    "ni suluhisho na lawama.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "A trial cuts cycle time by 4 seconds, but operators report shoulder strain. What now?",
        "options": ["Standardize it: the target improved",
                    "Treat it as not yet successful: adapt the method and re-test",
                    "Rotate operators every hour and keep it"],
        "correct": 1,
        "explanation": "The balanced rule: a Kaizen succeeds only if safety, quality and people don't suffer. "
                       "Strain means the method needs changing before it becomes the standard.",
        "q_script": "Moja zaidi, na hili ni tukio. Jaribio linapunguza cycle time kwa sekunde nne. Lakini "
                    "waendeshaji wanalalamika maumivu ya bega. Timu ifanye nini? Fikiria.",
        "a_script": "Bado si mafanikio. Badilisha njia na ujaribu tena. Kaizen huhesabika tu pale usalama na "
                    "watu hawalipii faida.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
