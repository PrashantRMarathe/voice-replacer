"""design_thinking in Swahili, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Swahili neural female voice (sw-KE-ZuriNeural).

  bash tools/build_hindi.sh design_thinking_sw --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "dt_sw"
NAME = "design_thinking_sw"
LANG = "sw"
VOICE = "sw-KE-ZuriNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Swahili script for the voice. Longest first.
SPOKEN = {
    "Elimination of Waste": "elimineshon ov weisti",
    "Design Thinking": "dizaini thinking",
    "Poka Yoke": "Poka Yoke",
    "SCAMPER": "skampa",
    "Kaizen": "Kaizen",
    "Gemba": "Gemba",
    "TAKT": "takti",
    "A3": "ei tatu",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Laini ya kufungasha ilikosa lengo lake kila mara. Lebo zisizo sahihi ziliendelea kupita. "
    "Wazo la kwanza lilikuwa printa ya kasi, ghali. Hakuna aliyewauliza wafungashaji. "
    "Unalijua hili? Katika somo hili, utajifunza Design Thinking. Utaona jinsi ya kuwaelewa "
    "watu wanaofanya kazi, kutatua tatizo sahihi, na kujaribu mawazo kwa gharama ndogo. "
    "Tutamfuata Pooja, mhandisi wa uboreshaji kwenye kiwanda cha vifaa vya matibabu."
)
OUTRO_SCRIPT = (
    "Basi, mambo matatu ya kukumbuka. Anza na watu wanaofanya kazi, na tazama kabla ya "
    "kuamua. Fafanua hitaji bila kuficha suluhisho ndani yake. Na jaribu kwa udogo, ukipima "
    "matokeo na kama watu wanaitumia kweli. Hili ndilo jukumu lako wiki hii. Tazama mizunguko "
    "kumi ya kazi moja ngumu, na ongea na watu watatu wanaoifanya. Kazi nzuri kumaliza somo "
    "hili. Ijayo, utajifunza Elimination of Waste."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Design Thinking Is",
        "points": [("Start with the people in the process", "inayoanza na watu"),
                   ("Empathize, define, ideate", "Unaelewa hisia zao"),
                   ("Prototype and test, then repeat", "Kisha unaunda mfano")],
        "example": "Pooja's packing station: infusion pumps, labels, and packers nobody had asked.",
        "example_cue": "Changamoto ya Pooja",
        "script": "Design Thinking ni njia ya kutatua matatizo inayoanza na watu walio kwenye mchakato. "
                  "Wanaofanya kazi, wanaoisaidia, au wanaoipokea. Unaelewa hisia zao, kwa kutazama kazi "
                  "halisi. Unafafanua hitaji halisi, na kubuni chaguo nyingi. Kisha unaunda mfano mdogo, "
                  "unaujaribu, na kujifunza. Na unarudia. Changamoto ya Pooja ilikuwa kituo cha kufungasha "
                  "pampu za dripu. Hii inaendanaje na Lean?",
    },
    {
        "key": "p02", "num": 2, "title": "Design Thinking and Lean",
        "points": [("It doesn't replace Lean tools", "Haichukui nafasi ya A3"),
                   ("It finds the right problem first", "Inakusaidia kupata"),
                   ("People adopt what they help design", "Watu hukubali")],
        "example": "Last year's new packing method lasted two weeks. The packers went back to the old way.",
        "example_cue": "Mwaka jana",
        "script": "Haichukui nafasi ya A3, Kaizen au Poka Yoke. Inakusaidia kupata tatizo sahihi kabla ya "
                  "kuchagua mojawapo. Lean huondoa upotevu. Design Thinking huhakikisha mabadiliko yanafaa "
                  "watu halisi na kazi halisi. Na zaidi ya hayo. Watu hukubali kile walichosaidia kubuni. "
                  "Mwaka jana, njia mpya ya kufungasha ilidumu wiki mbili. Kisha wafungashaji walirudi "
                  "kimya kwa njia ya zamani. Unadhani kwa nini?",
    },
    {
        "key": "p03", "num": 3, "title": "Working Principles",
        "points": [("Observe without assuming", "Tazama bila kudhani"),
                   ("Separate facts from opinions", "Tenganisha ukweli"),
                   ("Prototype small before big changes", "Jaribu mawazo kwa udogo"),
                   ("Measure results and acceptance", "Pima matokeo")],
        "example": "Pooja's rule: “Show me” before “tell me”.",
        "example_cue": "Kanuni ya Pooja",
        "script": "Kanuni chache hukuweka mwaminifu. Tazama bila kudhani tayari unajua jibu. Tenganisha "
                  "ukweli na maoni, na suluhisho zinazopendekezwa. Waone waendeshaji na timu za usaidizi "
                  "kama watumiaji wako. Jaribu mawazo kwa udogo, kabla ya kubadilisha mchakato wote. Pima "
                  "matokeo na pia kama watu wanakubali mabadiliko kweli. Kanuni ya Pooja ilikuwa rahisi. "
                  "Nionyeshe, kabla ya kuniambia. Ipi kati ya hizi huiruka mara nyingi?",
    },
    {
        "key": "p04", "num": 4, "title": "What It Prevents",
        "points": [("Automating a broken process", "Kuweka mashine"),
                   ("Fixing only the visible symptom", "Kurekebisha dalili"),
                   ("Solutions people can't follow", "Kulazimisha suluhisho"),
                   ("Big spending before testing", "kutumia pesa nyingi")],
        "example": "The faster printer: a big spend, on a problem nobody had checked.",
        "example_cue": "Printa ya kasi",
        "script": "Kwa nini ujisumbue? Kwa sababu inazuia makosa ghali. Kuweka mashine kwenye mchakato "
                  "mbovu usioulewa vizuri. Kurekebisha dalili inayoonekana tu. Kulazimisha suluhisho ambalo "
                  "watu hawawezi kufuata kwenye zamu yenye shughuli. Na kutumia pesa nyingi, kabla ya "
                  "kujaribu dhana hata moja. Printa ya kasi ilikuwa mfano kamili. Gharama kubwa, kwa tatizo "
                  "ambalo hakuna aliyelikagua. Basi utafuata hatua zipi?",
    },
    {
        "key": "p05", "num": 5, "title": "Five Stages, One Loop",
        "points": [("Empathize · Define · Ideate", "Kuelewa huuliza"),
                   ("Prototype · Test", "Mfano huuliza"),
                   ("Desirable, feasible, viable", "Jibu zuri"),
                   ("Move on with evidence, not meetings", "Endelea hatua inayofuata")],
        "example": "Pooja's gate: no ideas until she had real observations and a baseline.",
        "example_cue": "Pooja aliweka kizuizi",
        "script": "Kuna hatua tano, na unaweza kurudi nyuma. Kuelewa huuliza watumiaji wanapitia nini. "
                  "Kufafanua huuliza tatizo lipi ni muhimu zaidi. Kubuni huuliza nini kingelitatua. Mfano "
                  "huuliza lingefanyaje kazi. Jaribio huuliza kama linaleta thamani. Jibu zuri "
                  "linatamanika, linawezekana na lina faida. Endelea hatua inayofuata kwa ushahidi, si kwa "
                  "kuwa mkutano umeisha. Pooja aliweka kizuizi kimoja. Hakuna mawazo bila uchunguzi. Tayari "
                  "kutazama?",
    },
    {
        "key": "p06", "num": 6, "title": "Empathize at the Gemba",
        "points": [("Observe across shifts", "Tazama mizunguko kadhaa"),
                   ("Interview after you observe", "Kisha uliza maswali"),
                   ("Shadow one role end to end", "Mfuate mtu mmoja"),
                   ("Empathy map: say, think, do, feel", "Ramani ya hisia")],
        "example": "Pooja watched ten cycles on each shift, then spoke with five packers.",
        "example_cue": "Pooja alitazama",
        "script": "Kuelewa huanza kwenye Gemba. Tazama mizunguko kadhaa, kwenye zamu za kawaida na zenye "
                  "shughuli. Kisha uliza maswali ya wazi, baada ya kuona kazi. Mfuate mtu mmoja kazi nzima, "
                  "uone makabidhiano. Ramani ya hisia hukusaidia kupanga yote. Wanasema, wanawaza, "
                  "wanafanya na kuhisi nini? Pooja alitazama mizunguko kumi kila zamu. Kisha akaongea na "
                  "wafungashaji watano. Unadhani aliona nini?",
    },
    {
        "key": "p07", "num": 7, "title": "What Pooja Saw",
        "points": [("Walking to fetch labels", "Wafungashaji walitembea"),
                   ("Two look-alike labels side by side", "Lebo mbili zinazofanana"),
                   ("Waiting for the printer", "printa wakati mwingine")],
        "example": "“I'm not slow. I'm searching.” A packer, on the night shift.",
        "example_cue": "Mfungashaji mmoja alisema",
        "script": "Si wafungashaji wazito. Wafungashaji walitembea hadi rafu ya pamoja kuchukua kila lebo. "
                  "Lebo mbili zinazofanana sana zilikaa kando kwa kando. Na printa wakati mwingine "
                  "ilisimama, wakasubiri. Mfungashaji mmoja alisema vizuri. Si mzito. Natafuta. Umeona "
                  "kinachokosekana? Hakuna aliyemlaumu mtu. Huu ni ukweli kuhusu kazi, si watu. "
                  "Ungeugeuzaje kuwa tatizo linalostahili kutatuliwa?",
    },
    {
        "key": "p08", "num": 8, "title": "Define the Need",
        "points": [("User · need · insight", "mtumiaji, hitaji"),
                   ("No solution inside the statement", "Haitaji suluhisho"),
                   ("A baseline you can measure", "Ongeza msingi")],
        "example": "Packers need the right label at hand, because look-alike labels and walking cause "
                   "errors. Now: 52 s vs 45 s TAKT, 12 errors per 1,000.",
        "example_cue": "Pooja aliandika",
        "script": "Sasa fafanua hitaji. Kauli nzuri inataja mtumiaji, hitaji na ufahamu. Haitaji suluhisho. "
                  "Pooja aliandika sentensi moja. Wafungashaji wanahitaji lebo sahihi karibu kabisa, kwa "
                  "sababu lebo zinazofanana na kutembea husababisha makosa. Ongeza msingi. Kituo kilichukua "
                  "sekunde hamsini na mbili, dhidi ya TAKT ya arobaini na tano. Na pampu kumi na mbili kati "
                  "ya kila elfu zilikuwa na kosa la lebo. Unaiona printa popote kwenye kauli hiyo?",
    },
    {
        "key": "p09", "num": 9, "title": "Ideate: Go Wide First",
        "points": [("Brainwrite before you discuss", "Uandishi wa mawazo"),
                   ("Ask “How might we…?”", "tungewezaje"),
                   ("SCAMPER and the waste lens", "Jaribu SCAMPER")],
        "example": "Pooja's team: 23 ideas in 30 minutes, from packers, quality and stores.",
        "example_cue": "Timu ya Pooja",
        "script": "Sasa panua, kabla ya kuchagua. Uandishi wa mawazo ni kila mtu kuandika peke yake, kabla "
                  "kikundi hakijaongea. Hivyo, sauti kubwa zaidi haishindi. Uliza maswali ya tungewezaje, "
                  "kugeuza vikwazo kuwa nafasi. Jaribu SCAMPER, au pitia aina nane za upotevu. Timu ya "
                  "Pooja iliandika mawazo ishirini na tatu kwa dakika thelathini. Wafungashaji, ubora na "
                  "stoo wote walishiriki. Unachaguaje moja tu?",
    },
    {
        "key": "p10", "num": 10, "title": "Select With a Scorecard",
        "points": [("Weight each criterion", "Pa kila kigezo uzito"),
                   ("Rate each concept, add the scores", "Kadiria kila wazo"),
                   ("Safety and quality are gates", "usalama na ubora")],
        "example": "Label slots + scan check: 4.15. New printer at the station: 4.10.",
        "example_cue": "Mawili ya juu",
        "script": "Tumia kadi rahisi ya alama. Pa kila kigezo uzito, kama ubora, kukubalika, athari, "
                  "uwezekano na gharama. Kadiria kila wazo, kutoka moja hadi tano. Zidisha na ujumlishe. "
                  "Lakini usalama na ubora si alama tu. Ni vizuizi. Ukishindwa kimoja, wazo linatoka. "
                  "Mawili ya juu yalikaribiana. Nafasi za lebo kwa kila modeli na ukaguzi wa skana, na "
                  "printa mpya kituoni. Nafasi zilishinda, kidogo. Ungejaribu nini kwanza?",
    },
    {
        "key": "p11", "num": 11, "title": "Prototype Small and Cheap",
        "points": [("Paper, cardboard or tape first", "Anza na karatasi"),
                   ("One station before the line", "Jaribu kituo kimoja"),
                   ("Hours, not months", "hupimwa kwa saa")],
        "example": "Cardboard label slots, one per model, taped beside the packer.",
        "example_cue": "Mfano wa kwanza wa Pooja",
        "script": "Fanya wazo liwe halisi, kwa gharama ndogo kadri uwezavyo. Anza na karatasi, kadibodi au "
                  "tepu sakafuni. Jaribu kituo kimoja kabla ya laini nzima. Mfano mzuri hupimwa kwa saa, si "
                  "miezi. Mfano wa kwanza wa Pooja ulikuwa kadibodi. Nafasi moja ya lebo kwa kila modeli, "
                  "imebandikwa kando ya mfungashaji, skana karibu. Iligharimu karibu bure. Lakini angejuaje "
                  "kama ilifanya kazi?",
    },
    {
        "key": "p12", "num": 12, "title": "Plan the Test",
        "points": [("A clear hypothesis", "Andika dhana"),
                   ("Scope, metrics and comparison", "Weka wigo"),
                   ("A decision rule agreed up front", "Kubalianeni kanuni ya uamuzi")],
        "example": "Hypothesis: label slots + scan check bring cycle time inside TAKT and cut label errors "
                   "by at least 75%.",
        "example_cue": "Dhana ya Pooja",
        "script": "Panga jaribio kabla ya kulianza. Andika dhana. Tukibadilisha hiki, tunatarajia kile. "
                  "Weka wigo, vipimo, na utakacholinganisha nacho. Kubalianeni kanuni ya uamuzi mapema. "
                  "Kubali, rekebisha au acha. Dhana ya Pooja ilikuwa wazi. Nafasi na ukaguzi wa skana "
                  "vingeleta muda wa mzunguko ndani ya TAKT. Na makosa ya lebo yangeshuka angalau robo "
                  "tatu. Unadhani nini kilitokea?",
    },
    {
        "key": "p13", "num": 13, "title": "The Results",
        "points": [("Cycle time: 52 s down to 44 s", "Muda wa mzunguko ulishuka"),
                   ("Good pumps per shift: 500 up to 610", "Pampu nzuri kwa zamu"),
                   ("Label errors: 12 down to 2 per 1,000", "Makosa ya lebo yalishuka"),
                   ("Walking: 4 m down to 1.2 m", "Kutembea kulipungua")],
        "example": "18 of 20 packers used the new method: 90% adoption.",
        "example_cue": "Wafungashaji kumi na nane",
        "script": "Jaribio lilifaulu kwa kiasi kikubwa. Muda wa mzunguko ulishuka kutoka sekunde hamsini na "
                  "mbili hadi arobaini na nne, ndani ya TAKT. Pampu nzuri kwa zamu zilipanda kutoka mia "
                  "tano hadi mia sita na kumi. Makosa ya lebo yalishuka kutoka kumi na mbili hadi mbili kwa "
                  "elfu. Kutembea kulipungua zaidi ya nusu. Wafungashaji kumi na nane kati ya ishirini "
                  "waliitumia, yaani asilimia tisini. Pooja aieneze kesho?",
    },
    {
        "key": "p14", "num": 14, "title": "Adapt Before You Roll Out",
        "points": [("Not 100% adoption? Find out why", "Wafungashaji wawili"),
                   ("Simplify the hard step, test again", "Alirahisisha hatua hiyo"),
                   ("Check other factors didn't cause it", "Na hakikisha")],
        "example": "The two packers were left-handed. The slots were on the right. Mirror the layout.",
        "example_cue": "Ikabainika",
        "script": "Bado. Wafungashaji wawili hawakufuata njia hiyo. Kwa hiyo aliwauliza kwa nini. "
                  "Ikabainika wanatumia mkono wa kushoto, na nafasi zilikuwa kulia. Alirahisisha hatua "
                  "hiyo, kwa mpangilio wa kioo, na akajaribu tena. Na hakikisha mambo mengine hayakuleta "
                  "faida, kama modeli rahisi au wafanyakazi wa ziada. Hapo tu ndipo unasanifisha. "
                  "Ungepimaje mafanikio?",
    },
    {
        "key": "p15", "num": 15, "title": "Measure, Standardize, Start",
        "points": [("Outcome, process, adoption, balance", "Pima matokeo"),
                   ("Standardize, train, review at 30/60/90", "Kisha sanifisha"),
                   ("Start tomorrow: 10 cycles, 3 people", "Anza kesho")],
        "example": "Pooja's 90-day review: errors held at 2 per 1,000, adoption at 100%.",
        "example_cue": "Baada ya siku tisini",
        "script": "Pima matokeo, mchakato, kukubalika na uwiano. Kuna kingine kilichozorota, kama usalama "
                  "au gharama? Kisha sanifisha, fundisha kila zamu, na kagua baada ya siku thelathini, "
                  "sitini na tisini. Baada ya siku tisini, makosa ya Pooja yalibaki mbili kwa elfu, na kila "
                  "mfungashaji alitumia njia hiyo. Anza kesho. Tazama mizunguko kumi ya kazi moja ngumu, "
                  "ongea na watu watatu, na uandike hitaji moja.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "steps", "items": [
        {"label": "Empathize", "with": 1}, {"label": "Define", "with": 1},
        {"label": "Ideate", "with": 1}, {"label": "Prototype", "with": 2},
        {"label": "Test", "with": 2}]},
    "p02": {"type": "icons", "items": [
        {"label": "Lean tools stay", "icon": "wrench", "with": 0},
        {"label": "Right problem first", "icon": "search", "with": 1},
        {"label": "Owned by the users", "icon": "hand", "tone": "good", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Imposed method", "sub": "Gone in two weeks", "icon": "cross", "tone": "bad", "with": "example"},
            {"label": "Co-designed method", "sub": "People keep it", "icon": "check", "tone": "good", "with": "example"}]}},
    "p03": {"type": "icons", "items": [
        {"label": "Observe", "icon": "search", "with": 0},
        {"label": "Facts first", "icon": "clipboard", "with": 1},
        {"label": "Small trials", "icon": "shape", "with": 2},
        {"label": "Acceptance", "icon": "person", "tone": "good", "with": 3}]},
    "p04": {"type": "icons", "items": [
        {"label": "Automating a mess", "icon": "gear", "tone": "bad", "with": 0},
        {"label": "Symptom only", "icon": "warning", "tone": "bad", "with": 1},
        {"label": "Can't be followed", "icon": "cross", "tone": "bad", "with": 2},
        {"label": "Big spend, no test", "icon": "trash", "tone": "bad", "with": 3}]},
    "p05": {"type": "steps", "items": [
        {"label": "Empathize", "with": 0}, {"label": "Define", "with": 0},
        {"label": "Ideate", "with": 0}, {"label": "Prototype", "with": 1},
        {"label": "Test", "with": 1}],
        "then": {"type": "icons", "with": 2, "items": [
            {"label": "Desirable", "sub": "Users need it", "icon": "person", "with": 2},
            {"label": "Feasible", "sub": "We can do it", "icon": "wrench", "with": 2},
            {"label": "Viable", "sub": "Worth the cost", "icon": "scale", "tone": "good", "with": 2}]}},
    "p06": {"type": "icons", "items": [
        {"label": "Observe", "icon": "search", "with": 0},
        {"label": "Interview", "icon": "person", "with": 1},
        {"label": "Shadow", "icon": "walk", "with": 2},
        {"label": "Say · think · do · feel", "icon": "clipboard", "with": 3}]},
    "p07": {"type": "flow", "items": [
        {"label": "Walk to the rack", "icon": "walk", "tone": "bad", "with": 0},
        {"label": "Look-alike labels", "icon": "label", "tone": "bad", "with": 1},
        {"label": "Wait for the printer", "icon": "clock", "tone": "bad", "with": 2}]},
    "p08": {"type": "doc", "items": [
        {"label": "User: the packers", "icon": "person", "with": 0},
        {"label": "Need: the right label at hand", "icon": "label", "with": "example"},
        {"label": "Insight: look-alikes and walking", "icon": "search", "with": "example"},
        {"label": "Baseline: 52 s vs 45 s, 12 per 1,000", "icon": "chartUp", "with": 2}]},
    "p09": {"type": "icons", "items": [
        {"label": "Brainwriting", "icon": "clipboard", "with": 0},
        {"label": "How might we…?", "icon": "key", "with": 1},
        {"label": "SCAMPER, 8 wastes", "icon": "search", "with": 2}],
        "then": {"type": "stat", "value": 23, "icon": "key", "label": "ideas in 30 minutes",
                 "unit": "packers, quality and stores", "with": "example"}},
    "p10": {"type": "versus", "items": [
        {"label": "New printer", "sub": "Score 4.10 of 5", "icon": "cross", "tone": "bad", "with": "example"},
        {"label": "Label slots + scan check", "sub": "Score 4.15 of 5", "icon": "check", "tone": "good", "with": "example"}]},
    "p11": {"type": "ladder", "top": "CHEAPEST", "bottom": "BIGGEST", "items": [
        {"label": "Paper, cardboard, tape", "icon": "shape", "with": 0},
        {"label": "One-station pilot", "icon": "pin", "with": 1},
        {"label": "Line trial", "icon": "sequence", "with": 1}],
        "then": {"type": "stat", "value": 1, "suffix": " slot per model", "icon": "label", "label": "cardboard, taped by the packer",
                 "unit": "scanner within reach", "with": "example"}},
    "p12": {"type": "flow", "items": [
        {"label": "Hypothesis", "icon": "key", "with": 0},
        {"label": "Scope and metrics", "icon": "clipboard", "with": 1},
        {"label": "Adopt · adapt · stop", "icon": "scale", "tone": "good", "with": 2}]},
    "p13": {"type": "compare", "before": {"label": "Before", "value": 12}, "after": {"label": "Trial", "value": 2},
            "unit": "label errors per 1,000 pumps", "note": "Cycle 52 s → 44 s · 500 → 610 good pumps", "with": 2,
            "then": {"type": "stat", "value": 90, "suffix": "%", "icon": "person", "label": "adoption",
                     "unit": "18 of 20 packers", "with": "example"}},
    "p14": {"type": "flow", "items": [
        {"label": "Ask why", "icon": "person", "with": 0},
        {"label": "Mirror the layout", "icon": "shape", "with": 1},
        {"label": "Check the model mix", "icon": "search", "with": 2},
        {"label": "Then standardize", "icon": "check", "tone": "good", "with": 2}]},
    "p15": {"type": "timeline", "items": [
        {"label": "Standardize, train", "sub": "Day 0", "icon": "clipboard", "with": 1},
        {"label": "Review", "sub": "30 · 60", "icon": "search", "with": 1},
        {"label": "Errors held at 2", "sub": "90 days", "icon": "check", "tone": "good", "with": "example"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "Which is the best Design Thinking challenge statement?",
        "options": ["We need a faster label printer at packing",
                    "Packers need the right label at hand, because look-alike labels and walking cause errors",
                    "Packers must be more careful with labels"],
        "correct": 1,
        "explanation": "It names the user, the need and the insight, without choosing a solution or blaming "
                       "anyone. The others are a solution and a blame.",
        "q_script": "Ukaguzi wa haraka. Ipi ni kauli bora ya changamoto? Chukua sekunde chache.",
        "a_script": "Ni ya pili. Inataja mtumiaji, hitaji na ufahamu. Ya kwanza tayari ni suluhisho, na ya "
                    "mwisho ni lawama tu.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "A pilot cuts cycle time, but only 6 of 10 operators use the new method. What next?",
        "options": ["Roll it out: the numbers improved",
                    "Ask the other four why, simplify, and test again",
                    "Make it mandatory and audit daily"],
        "correct": 1,
        "explanation": "Low adoption is evidence too. Find out what makes the method hard for those users, "
                       "improve it, and re-test before you standardize.",
        "q_script": "Moja zaidi, hali halisi. Majaribio yanapunguza muda wa mzunguko. Lakini waendeshaji sita "
                    "tu kati ya kumi wanatumia njia mpya. Timu ifanye nini? Fikiria kidogo.",
        "a_script": "Waulize wale wanne kwa nini, rahisisha sehemu ngumu, na jaribu tena. Kukubalika kidogo "
                    "pia ni ushahidi, kichukulie kama matokeo mengine.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
