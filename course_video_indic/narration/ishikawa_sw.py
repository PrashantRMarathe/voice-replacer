"""ishikawa in Swahili, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Swahili neural female voice (sw-KE-ZuriNeural).

  bash tools/build_hindi.sh ishikawa_sw --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "ik_sw"
NAME = "ishikawa_sw"
LANG = "sw"
VOICE = "sw-KE-ZuriNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Swahili script for the voice. Longest first.
SPOKEN = {
    "Kaoru Ishikawa": "Kaoru Ishikawa",
    "Ishikawa": "Ishikawa",
    "Pareto": "Pareto",
    "Jidoka": "Jidoka",
    "Gemba": "Gemba",
    "PFMEA": "pii efu emu ii ei",
    "SOP": "esi ou pii",
    "ESD": "ii esi dii",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Hitilafu za jaribio la port kwenye laini ya swichi ziliruka mara sita kwa wiki. Mkutano "
    "wa kwanza ulichukua saa mbili. Uliisha na uamuzi mmoja. Nunua kipimaji kipya. Unalijua "
    "hili? Leo utajifunza mchoro wa Ishikawa, au mfupa wa samaki. Utaona jinsi kutafuta "
    "visababishi kwa upana, kisha kuthibitisha vya kweli kabla ya kutumia rupia. Tutamfuata "
    "Nikhil, mhandisi wa ubora wa laini ya swichi za mtandao."
)
OUTRO_SCRIPT = (
    "Basi, mambo matatu ya kukumbuka. Anza na athari kali, inayopimika kichwani. Tafuta kwa "
    "upana katika M sita, bila lawama. Na chukulia kila mfupa kama kubahatisha hadi ushahidi "
    "uthibitishe. Kitendo chako wiki hii. Chora mfupa wa samaki kwa tatizo moja "
    "linalojirudia, na chagua visababishi vitatu utakavyopima kwanza. Hongera kwa kumaliza "
    "somo. Ifuatayo, utajifunza Jidoka."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What a Fishbone Is",
        "points": [("One problem at the head", "Tatizo moja liko kichwani"),
                   ("Possible causes on the bones", "Visababishi vyote vinavyowezekana"),
                   ("A team thinking tool", "Ni zana ya timu")],
        "example": "Nikhil's problem: network switches failing the port-link test.",
        "example_cue": "Tatizo la Nikhil",
        "script": "Mchoro wa Ishikawa unafanana na mifupa ya samaki. Tatizo moja liko kichwani. Visababishi "
                  "vyote vinavyowezekana hutoka kwenye mifupa, vikipangwa kwa familia. Ni zana ya timu, "
                  "kila mtu aone utafutaji wote kwenye ukurasa mmoja. Inakuzuia kurukia wazo la kwanza. "
                  "Tatizo la Nikhil lilikuwa swichi kushindwa jaribio la port-link. Zana hii ilitoka wapi?",
    },
    {
        "key": "p02", "num": 2, "title": "Origins, and Its Limits",
        "points": [("Kaoru Ishikawa, quality pioneer", "Kaoru Ishikawa"),
                   ("One of seven basic quality tools", "zana saba za msingi za ubora"),
                   ("Shows possible causes, proves nothing", "haithibitishi hata kimoja")],
        "example": "Buying a new tester was a guess. The fishbone would make it one guess among many.",
        "example_cue": "Kununua kipimaji kipya",
        "script": "Ilienezwa na Kaoru Ishikawa, mtaalamu wa ubora wa Kijapani. Ni moja ya zana saba za "
                  "msingi za ubora. Jambo kuu ni hili. Inaonyesha visababishi vinavyowezekana, "
                  "haithibitishi hata kimoja. Uthibitisho huja baadaye, kwa kuangalia, kupima na majaribio. "
                  "Kununua kipimaji kipya ni kubahatisha tu. Mfupa wa samaki ungekifanya kubahatisha kimoja "
                  "kati ya vingi. Samaki anaonekanaje?",
    },
    {
        "key": "p03", "num": 3, "title": "Anatomy of the Fish",
        "points": [("Head: the effect", "Kichwa ni athari"),
                   ("Spine and major bones: cause families", "Uti wa mgongo unaunganisha"),
                   ("Minor bones: specific causes", "Mifupa midogo hubeba")],
        "example": "Write a cause as “suspected” until it's proven.",
        "example_cue": "Kanuni ya Nikhil",
        "script": "Soma kushoto hadi kulia. Kichwa ni athari, tatizo unalotaka kutatua. Uti wa mgongo "
                  "unaunganisha kila kitu nacho. Mifupa mikuu ni familia za visababishi, kama mashine au "
                  "mbinu. Mifupa midogo hubeba visababishi mahususi, na midogo zaidi huenda ndani. Kanuni "
                  "ya Nikhil ni rahisi. Kila kisababishi ni shaka hadi kithibitishwe. Nini kinaingia "
                  "kichwani?",
    },
    {
        "key": "p04", "num": 4, "title": "A Sharp Effect",
        "points": [("What, where, when, how much", "Sema nini kinashindwa"),
                   ("A baseline and a denominator", "Ongeza msingi"),
                   ("One defect mode at a time", "Kasoro moja kwa wakati")],
        "example": "“Port-link failures on switch Line 3 rose from 5 to 32 per 1,000 this week.”",
        "example_cue": "Nikhil aliandika",
        "script": "Kichwa kisicho wazi, samaki asiye wazi. Ubora ni mbaya haimsaidii mtu. Sema nini "
                  "kinashindwa, wapi, lini, na kiasi gani. Ongeza msingi na kigawanyo wazi. Kasoro moja kwa "
                  "wakati. Nikhil aliandika sentensi moja. Hitilafu za port-link kwenye laini ya swichi "
                  "namba tatu zilipanda kutoka tano hadi thelathini na mbili kwa elfu wiki hii. Unaona "
                  "ukali wake?",
    },
    {
        "key": "p05", "num": 5, "title": "The 6M: People, Machine, Method",
        "points": [("People: skill, workload, handover", "Watu ni ujuzi"),
                   ("Machine: wear, settings, maintenance", "Mashine ni uchakavu"),
                   ("Method: sequence, SOP, changeover", "Mbinu ni mfuatano")],
        "example": "Use the families as prompts, not rigid boxes.",
        "example_cue": "Zitumie kama vichocheo",
        "script": "Timu nyingi hutumia familia sita, yaani M sita. Watu ni ujuzi, mafunzo, mzigo wa kazi na "
                  "makabidhiano. Mashine ni uchakavu wa fixture, mipangilio, matengenezo na programu. Mbinu "
                  "ni mfuatano, SOP, changeover na ukaguzi wa setup. Kila familia, uliza timu swali moja. "
                  "Hiki kingeeleza athari yetu? Zitumie kama vichocheo, si masanduku magumu. Kisababishi "
                  "kimoja chaweza kugusa familia mbili. Na M tatu zingine?",
    },
    {
        "key": "p06", "num": 6, "title": "Material, Measurement, Environment",
        "points": [("Material: supplier, lot, handling", "Malighafi ni tofauti"),
                   ("Measurement: gauges, test limits, false rejects", "Vipimo ni geji"),
                   ("Environment: ESD, humidity, dust, heat", "Mazingira ni")],
        "example": "Measurement is the one teams forget. Is the tester itself telling the truth?",
        "example_cue": "Vipimo ndivyo timu husahau",
        "script": "Malighafi ni tofauti za wasambazaji, lot isiyo sahihi, na uharibifu wa kubeba. Vipimo ni "
                  "geji, mipaka ya majaribio, calibration na kukataa kwa uongo. Mazingira ni ESD, unyevu, "
                  "vumbi, mwanga na joto. Vipimo ndivyo timu husahau zaidi. Je, kipimaji chenyewe "
                  "kinakuambia ukweli? Kumbuka swali hilo. Fixture iliyochakaa inaweza kukataa vitu vizuri "
                  "siku nzima. Kabla ya kuchora, ukusanye nini?",
    },
    {
        "key": "p07", "num": 7, "title": "Collect Evidence First",
        "points": [("A Pareto of defect types", "Pareto"),
                   ("Split by shift, lot, station, tester", "Gawanya data"),
                   ("Compare good units with bad", "Linganisha vitu vizuri")],
        "example": "Failures clustered on two of the four test stations.",
        "example_cue": "Mgawanyo wa kwanza wa Nikhil",
        "script": "Leta data chumbani. Anza na Pareto ya aina za kasoro, ufanyie kazi kubwa zaidi. Gawanya "
                  "data kwa zamu, lot, kituo na kipimaji. Linganisha vitu vizuri na vibaya, kando kwa "
                  "kando. Mgawanyo wa kwanza wa Nikhil ulishangaza. Hitilafu nyingi zilitoka kwa vituo "
                  "viwili tu kati ya vinne vya majaribio. Ungeshuku nini, kwa hilo pekee?",
    },
    {
        "key": "p08", "num": 8, "title": "Build It: Eight Steps",
        "points": [("Define the effect, gather the team", "Fafanua athari"),
                   ("Draw the bones, brainstorm, no blame", "Chora kichwa"),
                   ("Ask why, merge, prioritize", "Uliza kwa nini hili"),
                   ("Assign owners to test causes", "Mpe mtu jukumu")],
        "example": "Nikhil's team: production, quality, test, maintenance and stores.",
        "example_cue": "Timu ya Nikhil",
        "script": "Ijenge kwa hatua nane. Fafanua athari, na kusanya timu mseto ya idara. Chora kichwa, uti "
                  "wa mgongo na familia. Tafakari visababishi bila mjadala wala lawama. Uliza kwa nini hili "
                  "hutokea, kwenda ndani. Unganisha marudio, weka vipaumbele kwa data. Mpe mtu jukumu "
                  "kupima kila kisababishi. Timu ya Nikhil ilichanganya uzalishaji, ubora, majaribio, "
                  "matengenezo na stoo. Kwa nini stoo?",
    },
    {
        "key": "p09", "num": 9, "title": "Nikhil's Fishbone",
        "points": [("Machine: press-fit height drift", "Mashine ilikuwa na"),
                   ("Measurement: worn test cables", "Vipimo vilikuwa na"),
                   ("Material, method, people, environment", "Mifupa mingine")],
        "example": "Twenty-three possible causes in forty minutes.",
        "example_cue": "Kwa dakika arobaini",
        "script": "Matatizo ya malighafi mara nyingi huanzia stoo. Timu ilipata haya. Mashine ilikuwa na "
                  "zana ya press-fit yenye kimo kinachoweza kuhama. Vipimo vilikuwa na nyaya za loopback, "
                  "zilizochomekwa maelfu ya mara. Mifupa mingine ilikuwa na lot mpya ya port, ukaguzi "
                  "uliokosekana, wafanyakazi wa muda na rekodi za ESD. Kwa dakika arobaini, walipata "
                  "visababishi ishirini na tatu. Kipi kipimwe kwanza?",
    },
    {
        "key": "p10", "num": 10, "title": "Fishbone, Then Five Whys",
        "points": [("Fishbone goes wide", "Mfupa wa samaki huenda kwa upana"),
                   ("Five whys goes deep", "Kwa nini tano huenda kwa kina"),
                   ("Never stop at operator error", "usisimame")],
        "example": "Why worn cables? No change limit. Why? Cables weren't in the maintenance plan.",
        "example_cue": "Chukua nyaya za majaribio",
        "script": "Tumia zana mbili pamoja. Mfupa wa samaki huenda kwa upana, kwa wagombea. Kwa nini tano "
                  "huenda kwa kina, njia moja. Chukua nyaya za majaribio. Kwa nini zilichakaa? "
                  "Hazikubadilishwa. Kwa nini? Hazikuwa kwenye mpango wa matengenezo. Na usisimame kwa kosa "
                  "la opereta. Uliza kilichowezesha kosa. Mnyororo mzuri si uthibitisho. Unathibitishaje "
                  "kisababishi?",
    },
    {
        "key": "p11", "num": 11, "title": "Prove It: The Evidence Ladder",
        "points": [("Observe it at the gemba", "Angalia hali kwenye Gemba"),
                   ("Trace and measure", "Fuatilia hitilafu"),
                   ("Experiment, then replicate", "Fanya jaribio lililodhibitiwa")],
        "example": "Votes don't count. A single good trial isn't proof either.",
        "example_cue": "Kura si ushahidi",
        "script": "Panda ngazi ya ushahidi. Angalia hali kwenye Gemba. Fuatilia hitilafu hadi lot, zamu, "
                  "vituo na vifaa. Pima kwa vifaa vilivyorekebishwa. Fanya jaribio lililodhibitiwa, "
                  "ukibadilisha kitu kimoja kwa wakati. Kisha lirudie, kuonyesha athari inaondoka kweli. "
                  "Kura si ushahidi. Na jaribio moja zuri si uthibitisho pia. Basi Nikhil alithibitisha "
                  "nini?",
    },
    {
        "key": "p12", "num": 12, "title": "Two Causes, Both Real",
        "points": [("Worn cables: false failures", "Nyaya mpya zilikata"),
                   ("Press height drift: real failures", "kizuizi cha press-fit"),
                   ("Causes can coexist", "Visababishi viwili")],
        "example": "Retest with new cables: 6 of 10 'failed' switches passed. The other 4 had shallow ports.",
        "example_cue": "Alipima upya",
        "script": "Alipima upya swichi kumi zilizoshindwa kwa nyaya mpya. Sita zilipita. Nyaya mpya "
                  "zilikata hitilafu za uongo mara moja. Nne zilishindwa kweli. Port zake hazikuingia "
                  "kikamilifu, kwa sababu kizuizi cha press-fit kilihama. Visababishi viwili, vyote kweli, "
                  "kwa wakati mmoja. Hutokea mara nyingi kuliko unavyodhani. Kurekebisha kimoja kungeacha "
                  "nusu ya tatizo. Kipimaji kipya kisingerekebisha chochote. Ungechukua hatua gani?",
    },
    {
        "key": "p13", "num": 13, "title": "Strong Corrective Actions",
        "points": [("Design it out before retraining", "Ondoa kisababishi kwa muundo"),
                   ("Locks, interlocks, counters", "Tumia kufuli"),
                   ("Update SOP, PFMEA, control plan", "sasisha SOP")],
        "example": "Cable insertion counter with a change limit. Press height check and lock at every shift "
                   "start.",
        "example_cue": "Timu ya Nikhil iliweka",
        "script": "Ondoa kisababishi kwa muundo, kabla ya kutegemea vikumbusho au mafunzo upya. Tumia "
                  "kufuli, interlock, kaunta na fixture. Kisha sasisha SOP, PFMEA, mpango wa udhibiti na "
                  "mafunzo, pamoja. Timu ya Nikhil iliweka kaunta ya kuchomeka kwenye kila waya wa "
                  "majaribio, na kikomo cha kubadili. Na kimo cha press kilikaguliwa na kufungwa kila "
                  "mwanzo wa zamu. Utajuaje imefaulu?",
    },
    {
        "key": "p14", "num": 14, "title": "Prove It Worked",
        "points": [("Set the target before you start", "Weka lengo lako"),
                   ("A fixed window and sample size", "kipindi maalum"),
                   ("32 → 4 per 1,000, held for 30 days", "Hitilafu zilishuka")],
        "example": "Zero false failures from worn cables, over 30 production days.",
        "example_cue": "Hakuna hitilafu ya uongo",
        "script": "Weka lengo lako kabla ya mabadiliko, si baada ya kuona matokeo. Amua kipindi maalum na "
                  "ukubwa wa sampuli. Nikhil alichagua siku thelathini za uzalishaji. Pia alijaribu kaunta "
                  "kwa waya uliochakaa, kuthibitisha unazuia matumizi. Hitilafu zilishuka kutoka thelathini "
                  "na mbili kwa elfu hadi nne, zikabaki hapo. Hakuna hitilafu ya uongo iliyotoka kwa waya "
                  "uliochakaa. Bajeti ya kipimaji ilirudi droo. Makosa gani uepuke?",
    },
    {
        "key": "p15", "num": 15, "title": "Mistakes and Best Practices",
        "points": [("Vague effects and mixed defects", "Athari isiyo wazi"),
                   ("Missing functions in the room", "Kuacha matengenezo"),
                   ("No validation after the session", "Kusimama baada ya")],
        "example": "Keep rejected causes on the chart, with the evidence that ruled them out.",
        "example_cue": "Weka visababishi vilivyokataliwa",
        "script": "Angalia makosa machache. Athari isiyo wazi, au kasoro kadhaa zilizochanganywa. Kuacha "
                  "matengenezo, majaribio au stoo. Kuandika uzembe wa opereta badala ya kuangalia mfumo. "
                  "Kusimama baada ya kutafakari, bila majaribio wala wahusika. Weka visababishi "
                  "vilivyokataliwa kwenye chati, na ushahidi ulioviondoa. Timu yako ijayo itakushukuru. "
                  "Kosa gani umeliona?",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "flow", "items": [
        {"label": "Possible causes", "icon": "search", "with": 1},
        {"label": "Cause families", "icon": "stack", "with": 1},
        {"label": "The problem", "sub": "At the head", "icon": "warning", "tone": "bad", "with": 0}]},
    "p02": {"type": "versus", "items": [
        {"label": "Proof", "sub": "Not from the fishbone", "icon": "cross", "tone": "bad", "with": 2},
        {"label": "Possible causes", "sub": "What it shows", "icon": "search", "tone": "good", "with": 2}]},
    "p03": {"type": "icons", "items": [
        {"label": "Head", "sub": "The effect", "icon": "warning", "with": 0},
        {"label": "Major bones", "sub": "Cause families", "icon": "stack", "with": 1},
        {"label": "Minor bones", "sub": "Specific causes", "icon": "search", "with": 2}]},
    "p04": {"type": "versus", "items": [
        {"label": "“Quality is bad”", "sub": "Vague", "icon": "cross", "tone": "bad", "with": 0},
        {"label": "5 → 32 per 1,000", "sub": "Line 3, port-link, this week", "icon": "check", "tone": "good", "with": "example"}]},
    "p05": {"type": "icons", "items": [
        {"label": "People", "icon": "person", "with": 0},
        {"label": "Machine", "icon": "gear", "with": 1},
        {"label": "Method", "icon": "clipboard", "with": 2}]},
    "p06": {"type": "icons", "items": [
        {"label": "Material", "icon": "box", "with": 0},
        {"label": "Measurement", "icon": "scale", "tone": "bad", "with": 1},
        {"label": "Environment", "icon": "wave", "with": 2}]},
    "p07": {"type": "bars", "label": "", "note": "Port-link failures by test station", "with": "example", "items": [
        {"label": "T1", "value": 14, "tone": "bad", "with": "example"},
        {"label": "T2", "value": 3, "with": "example"},
        {"label": "T3", "value": 12, "tone": "bad", "with": "example"},
        {"label": "T4", "value": 3, "with": "example"}]},
    "p08": {"type": "steps", "items": [
        {"label": "Define, team", "with": 0}, {"label": "Draw, brainstorm", "with": 1},
        {"label": "Why? Merge, rank", "with": 2}, {"label": "Owners test", "with": 3}]},
    "p09": {"type": "icons", "items": [
        {"label": "Machine", "sub": "Press height drift", "icon": "gear", "with": 0},
        {"label": "Measurement", "sub": "Worn test cables", "icon": "scale", "with": 1},
        {"label": "Material", "sub": "New port lot", "icon": "box", "with": 2},
        {"label": "Method", "sub": "No engagement check", "icon": "clipboard", "with": 2},
        {"label": "People", "sub": "Temporary crew", "icon": "person", "with": 2},
        {"label": "Environment", "sub": "ESD records", "icon": "wave", "with": 2}],
        "then": {"type": "stat", "value": 23, "icon": "search", "label": "possible causes in 40 minutes",
                 "unit": "every one still a guess", "with": "example"}},
    "p10": {"type": "steps", "items": [
        {"label": "Cables worn", "with": "example"},
        {"label": "Never replaced", "with": "example"},
        {"label": "Not in the maintenance plan", "with": "example"}]},
    "p11": {"type": "ladder", "top": "STRONGEST", "bottom": "WEAKEST", "items": [
        {"label": "Replicate", "icon": "check", "with": 2},
        {"label": "Experiment", "icon": "test", "with": 2},
        {"label": "Trace and measure", "icon": "scale", "with": 1},
        {"label": "Observe", "icon": "search", "with": 0}]},
    "p12": {"type": "bars", "label": "", "note": "10 failed switches retested with new cables: 6 passed, 4 had shallow ports", "with": "example", "items": [
        {"label": "False fails", "value": 6, "with": "example"},
        {"label": "Real fails", "value": 4, "tone": "bad", "with": "example"}]},
    "p13": {"type": "flow", "items": [
        {"label": "Cable insertion counter", "icon": "count", "with": "example"},
        {"label": "Press height lock", "icon": "lock", "with": "example"},
        {"label": "SOP, PFMEA, control plan", "icon": "clipboard", "tone": "good", "with": 2}]},
    "p14": {"type": "compare", "before": {"label": "Before", "value": 32}, "after": {"label": "After", "value": 4},
            "unit": "port-link failures per 1,000 switches", "note": "Held for 30 production days", "with": 2},
    "p15": {"type": "icons", "items": [
        {"label": "Vague effect", "icon": "warning", "tone": "bad", "with": 0},
        {"label": "Missing functions", "icon": "person", "tone": "bad", "with": 1},
        {"label": "No validation", "icon": "cross", "tone": "bad", "with": 2},
        {"label": "Keep rejected causes", "icon": "clipboard", "tone": "good", "with": "example"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "Which is the best effect to put at the head of a fishbone?",
        "options": ["“Quality problems on the switch line”",
                    "“Port-link failures on Line 3 rose from 5 to 32 per 1,000 this week”",
                    "“The tester is bad”"],
        "correct": 1,
        "explanation": "A good head names one defect, the place, the period and the size, with a baseline. “The "
                       "tester is bad” is already a cause.",
        "q_script": "Swali la haraka. Ipi ni athari bora kuweka kichwani mwa mfupa wa samaki? Chukua sekunde "
                    "chache.",
        "a_script": "Ni cha pili. Kinataja kasoro moja, mahali, kipindi na ukubwa. Cha mwisho tayari ni "
                    "kisababishi.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "After brainstorming, the team votes “operator carelessness” as the top cause. What next?",
        "options": ["Retrain the operators: the team agreed",
                    "Ask what made the error possible, and test causes with evidence",
                    "Add a warning sign at the station"],
        "correct": 1,
        "explanation": "A vote isn't evidence, and carelessness isn't a controllable cause. Ask which process "
                       "condition made the error possible, then prove it.",
        "q_script": "Moja zaidi, hili ni tukio. Baada ya kutafakari, timu inapiga kura uzembe wa opereta kuwa "
                    "kisababishi kikuu. Nini kifuate? Fikiria.",
        "a_script": "Uliza nini kiliwezesha kosa, na pima kila kisababishi kwa ushahidi. Kura si uthibitisho, "
                    "na uzembe si kisababishi unachoweza kudhibiti.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
