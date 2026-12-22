"""low_cost_automation in Swahili, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Swahili neural female voice (sw-KE-ZuriNeural).

  bash tools/build_hindi.sh low_cost_automation_sw --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "lc_sw"
NAME = "low_cost_automation_sw"
LANG = "sw"
VOICE = "sw-KE-ZuriNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Swahili script for the voice. Longest first.
SPOKEN = {
    "Low Cost Automation": "lou kosti otomeshon",
    "Gemba": "Gemba",
    "Muda": "Muda",
    "Mura": "Mura",
    "Muri": "Muri",
    "ECRS": "ii sii aa esi",
    "LCA": "eli sii ei",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Kila grili ya spika kwenye laini ya Gaurav iliwekwa kwa nyundo ya mpira. Mapigo mia nne "
    "kwa saa, kila mfanyakazi. Viganja vinauma, grili legevu zinatikisika kwenye jaribio. "
    "Unalijua hili? Leo utajifunza Low Cost Automation. Utaona vifaa rahisi na salama "
    "vikiondoa kazi ya kujirudia na makosa, bila kununua laini ya roboti. Tutamfuata Gaurav, "
    "mhandisi wa mchakato kwenye laini ya spika za blututhi."
)
OUTRO_SCRIPT = (
    "Basi, mambo matatu ya kukumbuka. Rahisisha kwanza, usiweke otomatiki upotevu. Chagua "
    "suluhisho rahisi na salama linalofanya kazi, usalama ukiwa lango la kwanza. Na "
    "thibitisha faida halisi, kisha itunze kama mashine yoyote. Kazi yako wiki hii. Tafuta "
    "mwendo mmoja wa kujirudia kwenye laini yako, uliza kama unaweza kuondolewa kabla ya "
    "otomatiki. Kazi nzuri kumaliza somo hili. Ijayo, utajifunza Muda, Mura na Muri."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Low Cost Automation Is",
        "points": [("Simple, reliable, economical devices", "rahisi, vya kuaminika"),
                   ("Remove repetitive work and errors", "kuondoa kazi ya kujirudia"),
                   ("No full automation needed", "bila kuruka")],
        "example": "Gaurav's target: grille seating, done by hand with a rubber mallet.",
        "example_cue": "Lengo la Gaurav",
        "script": "Low Cost Automation, au LCA, ni kutumia vifaa rahisi, vya kuaminika na vya bei nafuu. "
                  "Unavitumia kuondoa kazi ya kujirudia, kuzuia makosa na kuboresha usalama. Na bila kuruka "
                  "moja kwa moja hadi otomatiki kamili. Fikiria klampu, miongozo, sensa na silinda ndogo za "
                  "hewa. Lengo la Gaurav lilikuwa kuweka grili, bado kwa mkono na nyundo ya mpira. Mawazo "
                  "gani huongoza LCA?",
    },
    {
        "key": "p02", "num": 2, "title": "The Core Philosophy",
        "points": [("Automate the need, not the complexity", "Weka otomatiki hitaji"),
                   ("Simplify before automating", "Rahisisha kabla"),
                   ("Keep people in the loop", "Waweke watu"),
                   ("Measure it, maintain it", "Na pima faida")],
        "example": "A fancy robot was quoted at ₹18 lakh. Gaurav asked: what does the job really need?",
        "example_cue": "Roboti ilinukuliwa",
        "script": "Mawazo machache huongoza kila LCA nzuri. Weka otomatiki hitaji, si ugumu. Anza na "
                  "tatizo, na kazi unayohitaji. Rahisisha kabla ya kuweka otomatiki. Waweke watu ndani, ili "
                  "kasoro zionekane. Na pima faida, kisha uitunze. Roboti ilinukuliwa kwa rupia laki kumi "
                  "na nane. Gaurav aliuliza swali moja. Kazi hii inahitaji nini hasa?",
    },
    {
        "key": "p03", "num": 3, "title": "When LCA Makes Sense",
        "points": [("Frequent, repetitive motions", "mwendo unaporudiwa"),
                   ("Ergonomic or safety risk", "inapoumiza watu"),
                   ("Steps missed or done the wrong way", "Hatua zinaporukwa"),
                   ("Bottleneck, but no case for a robot", "kuna kizuizi")],
        "example": "Grille seating: every cycle, wrist strain, and uneven seating. All four boxes ticked.",
        "example_cue": "Kuweka grili kulitimiza",
        "script": "LCA inafaa mwendo unaporudiwa kila mzunguko, mara nyingi kwa zamu. Kazi inapoumiza watu, "
                  "au kuleta hatari. Hatua zinaporukwa, kugeuzwa au kukosewa. Na kuna kizuizi, lakini "
                  "otomatiki kamili haistahili gharama. Inafaa pia bidhaa zenye kiasi kisichojulikana. "
                  "Kuweka grili kulitimiza yote. Lakini gharama ndogo isimaanishe nini?",
    },
    {
        "key": "p04", "num": 4, "title": "Low Cost, Never Low Safety",
        "points": [("Safety is the first design gate", "Usalama ni lango"),
                   ("Guards, stops, risk assessment", "Kinga, vituo vya dharura"),
                   ("A normal sensor isn't a safety device", "sensa ya kawaida")],
        "example": "Gaurav's rule: no device runs until the safety team signs the risk assessment.",
        "example_cue": "Kanuni ya Gaurav",
        "script": "Gharama ndogo isimaanishe usalama mdogo, au uhandisi duni. Usalama ni lango la kwanza, "
                  "kabla ya gharama au kasi. Kinga, vituo vya dharura, tathmini ya hatari na viwango vya "
                  "umeme bado vinahusika. Kumbuka, sensa ya kawaida au kidhibiti si kifaa cha usalama moja "
                  "kwa moja. Kanuni ya Gaurav ilikuwa rahisi. Hakuna kifaa kinachoendeshwa hadi timu ya "
                  "usalama isaini tathmini. Kuna aina gani za LCA?",
    },
    {
        "key": "p05", "num": 5, "title": "Levels of LCA",
        "points": [("Mechanical: gravity, springs, guides", "Visaidizi vya mitambo"),
                   ("Pneumatic: clamps, presses, grippers", "Visaidizi vya hewa"),
                   ("Sensors and simple controls", "Sensa hugundua"),
                   ("Pick the lowest level that works", "Chagua ngazi ya chini")],
        "example": "Manual → assisted → semi-automatic → automatic.",
        "example_cue": "Fikiria ngazi",
        "script": "Kuna ngazi kadhaa. Visaidizi vya mitambo hutumia mvuto, springi, wenzo na miongozo, bila "
                  "nguvu yoyote. Visaidizi vya hewa hutumia silinda ndogo kubana au kushinikiza. Sensa "
                  "hugundua uwepo, nafasi au mpangilio, na vidhibiti rahisi huendesha hatua. Fikiria ngazi, "
                  "kutoka mkono hadi otomatiki kamili. Chagua ngazi ya chini kabisa inayofaa salama. "
                  "Unaanzia wapi?",
    },
    {
        "key": "p06", "num": 6, "title": "The LCA Method",
        "points": [("Observe and measure", "Tazama kazi halisi"),
                   ("Simplify, then define the function", "irahisishe"),
                   ("Concept, risk review, prototype", "chora wazo"),
                   ("Validate, standardize, replicate", "ithibitishe")],
        "example": "Gaurav's baseline: 28 s cycle, 18 loose grilles per 1,000 speakers.",
        "example_cue": "Mwanzo wa Gaurav",
        "script": "Fuata njia wazi. Tazama kazi halisi, na pima muda, mwendo, kasoro na hatari. Kisha "
                  "irahisishe, na eleza hasa kifaa kitafanya kazi gani. Kisha chora wazo, kagua hatari, na "
                  "jenga mfano. Mwisho, ithibitishe, iwekee kiwango, na inakili inapofaa. Mwanzo wa Gaurav "
                  "ulikuwa mzunguko wa sekunde ishirini na nane, na grili kumi na nane legevu kwa elfu. "
                  "Nini kwanza?",
    },
    {
        "key": "p07", "num": 7, "title": "ECRS Before Automation",
        "points": [("Eliminate, combine, rearrange, simplify", "Ondoa, unganisha"),
                   ("Only then automate", "Kisha tu"),
                   ("Automated waste is still waste", "upotevu wa otomatiki")],
        "example": "Gaurav eliminated a separate tap-test step: the new press would confirm seating itself.",
        "example_cue": "Gaurav alipata",
        "script": "Rahisisha kwanza, kwa ECRS. Ondoa, unganisha, panga upya na rahisisha. Kisha tu weka "
                  "otomatiki kilichobaki. Kwa nini? Kwa sababu upotevu wa otomatiki bado ni upotevu. Ni wa "
                  "haraka zaidi, ghali zaidi, na mgumu kubadilisha. Gaurav alipata hatua moja ya kuondoa "
                  "kwanza. Wafanyakazi waligonga kila grili tena, kuikagua tu. Mashine nzuri ingethibitisha "
                  "yenyewe. Aliona nini kwenye Gemba?",
    },
    {
        "key": "p08", "num": 8, "title": "Gaurav's Opportunity",
        "points": [("Repeated motion every cycle", "mwendo ule ule"),
                   ("Uneven force, uneven seating", "nguvu isiyo sawa"),
                   ("Wrist strain, every shift", "waliumia viganja")],
        "example": "Loose grilles: 18 per 1,000 speakers, all found at the rattle test.",
        "example_cue": "Grili legevu",
        "script": "Kwenye Gemba, aliona mwendo ule ule, kila mzunguko. Chukua nyundo, gonga grili, kagua, "
                  "weka nyundo chini. Kila mfanyakazi alitumia nguvu isiyo sawa, uwekaji ukatofautiana. "
                  "Grili zingine zilikuwa legevu, zikatikisika kwenye jaribio. Wafanyakazi waliumia viganja "
                  "katikati ya zamu. Grili legevu zilikuwa kumi na nane kwa spika elfu. Ungechagua "
                  "teknolojia gani?",
    },
    {
        "key": "p09", "num": 9, "title": "Choose Simple Technology",
        "points": [("Match technology to the function", "Chagua kwa kazi"),
                   ("Fewest parts, standard parts", "Tumia sehemu chache"),
                   ("Easy to clean, adjust and fix", "Kifanye rahisi")],
        "example": "Gaurav's choice: a small air cylinder, a locating nest and one presence sensor.",
        "example_cue": "Gaurav alichagua",
        "script": "Chagua kwa kazi, si kwa sababu kitu kinaonekana cha kisasa. Fikiria usahihi, muda wa "
                  "mzunguko, mazingira, na nani atakitunza. Tumia sehemu chache, na za kawaida "
                  "inapowezekana. Kifanye rahisi kusafisha, kurekebisha na kutengeneza. Na hali yake "
                  "ionekane mara moja. Gaurav alichagua silinda ndogo ya hewa, kishikio na sensa moja. "
                  "Unakifanyaje kuwa salama?",
    },
    {
        "key": "p10", "num": 10, "title": "Design It Safe",
        "points": [("Find pinch points and stored energy", "Tafuta sehemu za kubana"),
                   ("Guards and two-hand start", "Weka kinga"),
                   ("Safe stop, safe restart", "Baada ya kusimama")],
        "example": "A two-hand start keeps both hands out of the press zone. Air pressure releases on stop.",
        "example_cue": "Mashine ya Gaurav",
        "script": "Tafuta sehemu za kubana, kuponda, sehemu zinazosogea, na hewa iliyobanwa. Weka kinga, na "
                  "njia ya kuanzisha inayoweka mikono mbali na hatari. Baada ya kusimama au kukosa hewa, "
                  "kifaa kirudi hali salama, kisijianzishe chenyewe. Mashine ya Gaurav huanzishwa kwa "
                  "mikono miwili, ili mikono yote iwe mbali. Hewa huachiliwa kila kusimama. Vifaa vyako "
                  "vingepita jaribio hilo?",
    },
    {
        "key": "p11", "num": 11, "title": "Gaurav's Press",
        "points": [("Nest locates the speaker", "Kishikio kinaweka"),
                   ("Sensor confirms the grille is present", "Sensa inathibitisha"),
                   ("Controlled force, OK or not-OK lamp", "nguvu iliyodhibitiwa")],
        "example": "No grille, no press. Wrong position, no press. Seated: green lamp.",
        "example_cue": "Hakuna grili",
        "script": "Hiki ndicho alichojenga. Kishikio kinaweka spika vile vile kila wakati. Sensa "
                  "inathibitisha grili ipo mahali pake. Kisha silinda inashinikiza kwa nguvu "
                  "iliyodhibitiwa, na taa inaonyesha sawa au si sawa. Hakuna grili, hakuna kushinikiza. "
                  "Mahali pabaya, hakuna kushinikiza. Imekaa sawa, taa ya kijani. Mfanyakazi anaweka na "
                  "kutoa, mashine inamaliza. Ilikuwa haraka kiasi gani?",
    },
    {
        "key": "p12", "num": 12, "title": "Count the Real Gain",
        "points": [("Cycle time: 28 s down to 22 s", "Muda wa mzunguko ulishuka"),
                   ("Theoretical output: about 35 more an hour", "karibu spika thelathini na tano"),
                   ("Include stops and recovery", "Hesabu kuweka")],
        "example": "Real-world check: two short jams a shift, one minute each. The gain held.",
        "example_cue": "Gaurav alipima",
        "script": "Muda wa mzunguko ulishuka kutoka sekunde ishirini na nane hadi ishirini na mbili. "
                  "Kinadharia, karibu spika thelathini na tano zaidi kwa saa. Usiamini nadharia tu. Kituo "
                  "cha kasi kinachosimama huchelewesha laini. Hesabu kuweka, kutoa, vituo vidogo, kukwama "
                  "na marekebisho. Gaurav alipima uzalishaji halisi wiki mbili. Kulikuwa na kukwama kufupi "
                  "kuwili kwa zamu, kama dakika moja. Faida ilibaki. Lakini ilistahili pesa?",
    },
    {
        "key": "p13", "num": 13, "title": "Cost and Payback",
        "points": [("Total cost of ownership", "Hesabu gharama kamili"),
                   ("Net benefit, validated", "Hesabu faida"),
                   ("Payback = investment ÷ monthly benefit", "Muda wa kurudisha ni")],
        "example": "₹1.2 lakh invested ÷ ₹30,000 net benefit a month = 4-month payback.",
        "example_cue": "Mashine ya Gaurav iligharimu",
        "script": "Hesabu gharama kamili ya umiliki. Yaani usanifu, sehemu, ufungaji, mafunzo, hewa, vipuri "
                  "na matengenezo. Hesabu faida zinazothibitishwa tu, kama kazi upya kidogo na muda wa "
                  "wafanyakazi. Muda wa kurudisha ni uwekezaji, gawanya kwa faida halisi ya mwezi. Mashine "
                  "ya Gaurav iligharimu rupia laki moja nukta mbili. Iliokoa elfu thelathini kwa mwezi. "
                  "Inarudi kwa miezi minne. Unaiendeshaje?",
    },
    {
        "key": "p14", "num": 14, "title": "Validate and Maintain",
        "points": [("Trial all models and shifts", "Ijaribu"),
                   ("Preventive maintenance and spares", "Iwekee mpango wa matengenezo"),
                   ("Clear fault codes and recovery", "Andika misimbo wazi")],
        "example": "Loose grilles: 18 → 2 per 1,000. Wrist complaints: none in 60 days.",
        "example_cue": "Grili legevu zilishuka",
        "script": "Ijaribu kwa modeli na zamu zote, kabla ya kusema imekamilika. Kagua usalama, ubora, "
                  "kasi, uaminifu na urahisi wa kurekebisha. Iwekee mpango wa matengenezo, vipuri muhimu, "
                  "na ukaguzi wa sensa. Andika misimbo wazi ya hitilafu, mafundi warekebishe upesi. Grili "
                  "legevu zilishuka kutoka kumi na nane hadi mbili kwa elfu. Na hakuna malalamiko ya "
                  "viganja kwa siku sitini. Makosa gani uepuke?",
    },
    {
        "key": "p15", "num": 15, "title": "Mistakes and Your Next Step",
        "points": [("Automating a process you don't understand", "Kuweka otomatiki mchakato"),
                   ("Choosing technology first", "Kuchagua teknolojia"),
                   ("Forgetting maintenance and spares", "Kusahau")],
        "example": "Gaurav's press now runs on three lines, copied after checking each one fits.",
        "example_cue": "Mashine ya Gaurav sasa",
        "script": "Jihadhari na makosa ya kawaida. Kuweka otomatiki mchakato usioulewa. Kuchagua teknolojia "
                  "kabla ya kueleza tatizo. Kusahau matengenezo, vipuri na kurekebisha hitilafu. Kudai "
                  "akiba ya kinadharia ambayo hukuthibitisha. Kupuuza wafanyakazi wanachokuambia. Na "
                  "kutosasisha viwango baadaye. Mashine ya Gaurav sasa iko kwenye laini tatu, imenakiliwa "
                  "baada ya kuthibitisha inafaa kila moja. Kazi gani ya kujirudia utaitazama kwanza?",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Simple devices", "icon": "gear", "with": 0},
        {"label": "Less repetition, fewer errors", "icon": "check", "with": 1},
        {"label": "No full robot line", "icon": "scale", "tone": "good", "with": 2}],
        "then": {"type": "stat", "value": 400, "icon": "hand", "label": "mallet taps an hour",
                 "unit": "per operator", "with": "example"}},
    "p02": {"type": "icons", "items": [
        {"label": "Need, not complexity", "icon": "key", "with": 0},
        {"label": "Simplify first", "icon": "shape", "with": 1},
        {"label": "People in the loop", "icon": "person", "with": 2},
        {"label": "Measure, maintain", "icon": "wrench", "tone": "good", "with": 3}]},
    "p03": {"type": "icons", "items": [
        {"label": "Repetitive", "icon": "sequence", "with": 0},
        {"label": "Ergonomic risk", "icon": "warning", "with": 1},
        {"label": "Missed steps", "icon": "cross", "with": 2},
        {"label": "Bottleneck", "icon": "clock", "with": 3}]},
    "p04": {"type": "flow", "items": [
        {"label": "Safety gate first", "icon": "shield", "tone": "good", "with": 0},
        {"label": "Guards, e-stops, risk review", "icon": "lock", "with": 1},
        {"label": "Signed before it runs", "icon": "clipboard", "with": "example"}]},
    "p05": {"type": "ladder", "top": "AUTOMATIC", "bottom": "MANUAL", "items": [
        {"label": "Sensors and simple controls", "icon": "sensor", "with": 2},
        {"label": "Pneumatic assist", "icon": "gear", "with": 1},
        {"label": "Mechanical assist", "icon": "shape", "with": 0},
        {"label": "Manual", "icon": "hand", "with": 3}]},
    "p06": {"type": "steps", "items": [
        {"label": "Observe, measure", "with": 0}, {"label": "Simplify, define", "with": 1},
        {"label": "Concept, risk, prototype", "with": 2}, {"label": "Validate, standardize, copy", "with": 3}]},
    "p07": {"type": "steps", "items": [
        {"label": "Eliminate", "with": 0}, {"label": "Combine", "with": 0},
        {"label": "Rearrange", "with": 0}, {"label": "Simplify", "with": 0},
        {"label": "Then automate", "with": 1}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Re-tap every grille", "sub": "Eliminated", "icon": "cross", "tone": "bad", "with": "example"},
            {"label": "Press confirms seating", "sub": "Built in", "icon": "check", "tone": "good", "with": "example"}]}},
    "p08": {"type": "flow", "items": [
        {"label": "Same motion every cycle", "icon": "hand", "tone": "bad", "with": 0},
        {"label": "Uneven force", "icon": "scale", "tone": "bad", "with": 1},
        {"label": "Wrist strain", "icon": "warning", "tone": "bad", "with": 2}],
        "then": {"type": "stat", "value": 18, "icon": "wave", "label": "loose grilles per 1,000",
                 "unit": "found at the rattle test", "with": "example"}},
    "p09": {"type": "icons", "items": [
        {"label": "Air cylinder", "icon": "gear", "with": "example"},
        {"label": "Locating nest", "icon": "shape", "with": "example"},
        {"label": "Presence sensor", "icon": "sensor", "with": "example"}]},
    "p10": {"type": "icons", "items": [
        {"label": "Pinch points", "icon": "warning", "tone": "bad", "with": 0},
        {"label": "Two-hand start", "icon": "hand", "with": 1},
        {"label": "Air released on stop", "icon": "lock", "tone": "good", "with": 2}]},
    "p11": {"type": "flow", "items": [
        {"label": "Nest locates", "icon": "shape", "with": 0},
        {"label": "Sensor confirms", "icon": "sensor", "with": 1},
        {"label": "Controlled press", "icon": "gear", "with": 2},
        {"label": "Green: seated", "icon": "check", "tone": "good", "with": "example"}]},
    "p12": {"type": "compare", "before": {"label": "Mallet", "value": 28}, "after": {"label": "Press", "value": 22},
            "suffix": " s", "unit": "cycle time per speaker", "note": "About 35 more an hour, in theory", "with": 0},
    "p13": {"type": "bars", "label": "", "note": "Savings so far, ₹ thousand: paid back in month 4", "with": "example", "items": [
        {"label": "Month 1", "value": 30, "with": "example"},
        {"label": "Month 2", "value": 60, "with": "example"},
        {"label": "Month 3", "value": 90, "with": "example"},
        {"label": "Month 4", "value": 120, "tone": "good", "with": "example"}]},
    "p14": {"type": "compare", "before": {"label": "Mallet", "value": 18}, "after": {"label": "Press", "value": 2},
            "unit": "loose grilles per 1,000 speakers", "note": "No wrist complaints in 60 days", "with": "example"},
    "p15": {"type": "icons", "items": [
        {"label": "Automating the unknown", "icon": "cross", "tone": "bad", "with": 0},
        {"label": "Technology first", "icon": "gear", "tone": "bad", "with": 1},
        {"label": "No spares, no PM", "icon": "wrench", "tone": "bad", "with": 2},
        {"label": "Copied to 3 lines", "icon": "check", "tone": "good", "with": "example"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "Before adding any automation to a manual step, what should you do first?",
        "options": ["Buy the fastest machine available",
                    "Simplify it with ECRS, and eliminate waste",
                    "Ask operators to work faster"],
        "correct": 1,
        "explanation": "Simplify first: eliminate, combine, rearrange and simplify. Automated waste is still "
                       "waste, just faster and harder to change.",
        "q_script": "Swali fupi. Kabla ya otomatiki ya hatua ya mkono, ufanye nini kwanza? Chukua sekunde "
                    "chache.",
        "a_script": "Irahisishe kwa ECRS, na ondoa upotevu. Upotevu wa otomatiki bado ni upotevu, wa haraka "
                    "na mgumu kubadilisha.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "A new LCA station saves 6 seconds on paper, but jams ten times a shift. What should the "
                    "team do?",
        "options": ["Roll it out: the cycle time is better",
                    "Measure real output with the stops, and fix reliability first",
                    "Remove the sensor so it jams less"],
        "correct": 1,
        "explanation": "Theoretical cycle time isn't real capacity. Include jams and recovery, fix reliability, "
                       "and only then roll it out. Removing a sensor would weaken quality control.",
        "q_script": "Moja zaidi, la hali halisi. Kituo kipya kinaokoa sekunde sita kwenye karatasi. Lakini "
                    "kinakwama mara kumi kwa zamu. Timu ifanye nini? Fikiria.",
        "a_script": "Pima matokeo halisi, pamoja na vituo, na rekebisha uaminifu kwanza. Nadharia si uwezo, "
                    "na kuondoa sensa kungedhoofisha ubora tu.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
