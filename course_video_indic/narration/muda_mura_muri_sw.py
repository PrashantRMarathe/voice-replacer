"""muda_mura_muri in Swahili, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Swahili neural female voice (sw-KE-ZuriNeural).

  bash tools/build_hindi.sh muda_mura_muri_sw --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "mm_sw"
NAME = "muda_mura_muri_sw"
LANG = "sw"
VOICE = "sw-KE-ZuriNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Swahili script for the voice. Longest first.
SPOKEN = {
    "Next Inspection": "neksti inspekshon",
    "Poka Yoke": "Poka Yoke",
    "TIMWOODS": "tim wudsi",
    "Heijunka": "Heijunka",
    "Gemba": "Gemba",
    "CCTV": "sii sii tii vii",
    "SMED": "esmedi",
    "TAKT": "takti",
    "Muda": "Muda",
    "Mura": "Mura",
    "Muri": "Muri",
    "TPM": "tii pii emu",
    "WIP": "dabliyuu ai pii",
    "3M": "tatu emu",
    "5S": "tano esi",
    "M": "emu",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Saa kumi na mbili. Zamu inaisha baada ya saa moja, na laini ya Sanjay iko nyuma kwa "
    "kamera arobaini. Wote wanakimbizana. Makosa yanarundikana jaribioni. Kesho, yanarudi. "
    "Unalijua hili? Somo hili litakufundisha 3M za Lean: Muda, Mura na Muri. Utaona jinsi "
    "upotevu, kutokuwa sawa na mzigo kupita kiasi vinavyochochana. Tutamfuata Sanjay, "
    "msimamizi wa laini ya kamera za CCTV, akivunja mzunguko huo."
)
OUTRO_SCRIPT = (
    "Basi, mambo matatu ya kukumbuka. Muda ni upotevu, Mura ni kutokuwa sawa, na Muri ni "
    "mzigo kupita kiasi. Vinachochana, kwa hiyo viboreshe pamoja. Lengo ni mtiririko thabiti, "
    "si watu kufanya kazi haraka zaidi. Hatua yako wiki hii. Fuata bidhaa moja kwenye laini "
    "yako, na weka alama mfano mmoja wa kila M. Kazi nzuri kumaliza somo hili. Ifuatayo, "
    "utajifunza Next Inspection, kulinda mchakato unaofuata."
)

# One story thread: Sanjay's CCTV camera assembly line. Big work-order releases,
# WIP waves before test, walking for parts, end-of-shift rush and overtime.
# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "Meet the 3M",
        "points": [("Muda: waste — no value for the customer", "Muda ni upotevu"),
                   ("Mura: unevenness — load swings up and down", "Mura ni kutokuwa sawa"),
                   ("Muri: overburden — beyond safe capacity", "Muri ni mzigo kupita kiasi")],
        "example": "Sanjay's line, in one hour: operators wait for kits (Muda), output swings (Mura), then "
                   "everyone rushes (Muri).",
        "example_cue": "Kwenye laini ya Sanjay",
        "script": "Wazo kuu ni hili. Lean inatafuta maadui watatu wa mtiririko mzuri. Muda ni upotevu, kazi "
                  "isiyoongeza thamani kwa mteja. Mura ni kutokuwa sawa, mzigo unaopanda na kushuka. Muri "
                  "ni mzigo kupita kiasi, kutaka watu au mashine kutoa zaidi ya uwezo wao salama. Kwenye "
                  "laini ya Sanjay, unaona yote matatu ndani ya saa moja. Waendeshaji wanasubiri vifaa, "
                  "uzalishaji unayumba, kisha wote wanakimbizana. Basi ushambulie lipi kwanza?",
    },
    {
        "key": "p02", "num": 2, "title": "How the 3M Connect",
        "points": [("You can't fix them one at a time", "Huwezi kuyarekebisha"),
                   ("Mura creates Muri, Muri creates Muda", "Mura huzaa Muri"),
                   ("Chase only the waste and it comes back", "Ukifukuza upotevu tu")],
        "example": "Monday's huge batch (Mura) → operators and tester rushed (Muri) → defects, rework, "
                   "overtime (Muda).",
        "example_cue": "Mpangaji wa Sanjay alitoa",
        "script": "Hii inashangaza. Huwezi kuyarekebisha moja moja. Mara nyingi Mura huzaa Muri, na Muri "
                  "huzaa Muda. Mpangaji wa Sanjay alitoa bechi kubwa sana Jumatatu asubuhi. Hiyo ni Mura. "
                  "Ili kufidia, waendeshaji waliharakisha na kipima hakikupumzika. Hiyo ni Muri. Kisha "
                  "zikaja kasoro, kurudia kazi na saa za ziada. Hiyo ni Muda. Ukifukuza upotevu tu, unarudi "
                  "moja kwa moja. Basi tuangalie kila moja kwa karibu, tukianza na upotevu.",
    },
    {
        "key": "p03", "num": 3, "title": "Muda: The Value Test",
        "points": [("Does it change the product the customer needs?", "Je, hatua hii inabadilisha"),
                   ("Is it done right the first time?", "Je, inafanyika sawa"),
                   ("Would the customer pay for it?", "Je, mteja angeilipia"),
                   ("If not — challenge it", "Jibu likiwa hapana")],
        "example": "Fitting the lens adds value. Walking to fetch labels, waiting for a kit and testing "
                   "twice do not.",
        "example_cue": "Kwenye laini ya Sanjay, kufunga",
        "script": "Unatambuaje upotevu? Tumia kipimo rahisi cha thamani. Je, hatua hii inabadilisha bidhaa "
                  "kwa namna mteja wako anayohitaji? Je, inafanyika sawa mara ya kwanza? Je, mteja "
                  "angeilipia kwa furaha? Jibu likiwa hapana, ihoji. Kwenye laini ya Sanjay, kufunga lenzi "
                  "kunaongeza thamani. Kutembea kuleta lebo hakuongezi. Wala kusubiri vifaa, au kupima "
                  "kamera mara mbili. Lakini je, unaweza kuondoa kila hatua isiyopita kipimo?",
    },
    {
        "key": "p04", "num": 4, "title": "Necessary vs Pure Waste",
        "points": [("Type 1: needed today — simplify it", "Hatua nyingine haziongezi thamani"),
                   ("Type 2: pure waste — remove it", "Aina ya pili ni upotevu mtupu"),
                   ("Never call a person waste", "Usimwite mtu upotevu")],
        "example": "Type 1: a required safety check. Type 2: typing the same serial into two systems.",
        "example_cue": "ukaguzi wa usalama wa lazima",
        "script": "Si kila mara. Hatua nyingine haziongezi thamani, ila bado zinahitajika leo. Kama ukaguzi "
                  "wa usalama wa lazima. Huo ni upotevu wa aina ya kwanza. Irahisishe au badili muundo "
                  "isihitajike. Aina ya pili ni upotevu mtupu, kama kuweka namba ileile ya utambulisho "
                  "kwenye mifumo miwili. Iondoe. Kanuni ya lazima: Usimwite mtu upotevu kamwe. Upotevu uko "
                  "kwenye mchakato. Lengo ni kazi rahisi, salama zaidi. Upotevu unaonekanaje?",
    },
    {
        "key": "p05", "num": 5, "title": "The 8 Wastes: TIMWOODS",
        "points": [("Transport · Inventory · Motion · Waiting", "Usafiri, stoki"),
                   ("Overproduction · Over-processing", "Kuzalisha zaidi na kuchakata zaidi"),
                   ("Defects · unused Skills", "Kasoro, na ujuzi usiotumika"),
                   ("Waste walk: follow one product", "Sanjay alifanya matembezi ya upotevu")],
        "example": "Sanjay's waste walk: 3 kit waits in 2 hours, long walks for labels, a wall of WIP before "
                   "test.",
        "example_cue": "Kusubiri vifaa mara tatu",
        "script": "Kumbuka upotevu nane kwa neno moja, TIMWOODS. Usafiri, stoki, mwendo na kusubiri. "
                  "Kuzalisha zaidi na kuchakata zaidi. Kasoro, na ujuzi usiotumika. Sanjay alifanya "
                  "matembezi ya upotevu. Alifuata kamera moja kutoka vifaa hadi kufungasha, akaandika "
                  "alichoona. Kusubiri vifaa mara tatu katika saa mbili. Matembezi marefu kufuata lebo. Na "
                  "ukuta wa WIP mbele ya jaribio. Ipi kati ya hizo ungeona kwanza kwako?",
    },
    {
        "key": "p06", "num": 6, "title": "Mura: Unevenness",
        "points": [("Big batches, then nothing", "Bechi kubwa zinafika"),
                   ("Malighafi inakuja kwa vipindi", "Malighafi inakuja"),
                   ("Same job, different methods", "Waendeshaji wawili wanafanya"),
                   ("Averages hide the peaks and valleys", "Wastani unaonekana sawa")],
        "example": "Sanjay's hourly board: 60, then 105, then 70. The average looks fine; the line doesn't.",
        "example_cue": "Angalia ubao wa kila saa wa Sanjay",
        "script": "Sasa, Mura. Ni kutokuwa sawa kwa mahitaji, mzigo au mtiririko. Bechi kubwa zinafika, "
                  "kisha hakuna. Malighafi inakuja kwa vipindi. Waendeshaji wawili wanafanya kazi ileile "
                  "kwa njia tofauti. Angalia ubao wa kila saa wa Sanjay. Sitini, kisha mia moja na tano, "
                  "kisha sabini. Wastani unaonekana sawa. Lakini laini yako haiishi kwa wastani. Inaishi "
                  "kwenye vilele na mabonde. Na vilele vinambana mtu. Unadhani nani analipa?",
    },
    {
        "key": "p07", "num": 7, "title": "Muri: Overburden",
        "points": [("People: lifting, reaches, alarms, too little training", "Kwa watu, ni kubeba"),
                   ("Machines: past rated load, skipped maintenance", "Kwa mashine, ni kuziendesha"),
                   ("Leads to fatigue, errors, breakdowns", "Muri huleta uchovu")],
        "example": "An operator reaches above shoulder height 120 times an hour; the tester runs through "
                   "every break.",
        "example_cue": "Mwendeshaji mmoja wa Sanjay",
        "script": "Watu na mashine wanalipa. Hiyo ni Muri, mzigo kupita kiasi. Kwa watu, ni kubeba vizito, "
                  "kunyoosha mikono vibaya, kengele nyingi mno, au mafunzo duni. Kwa mashine, ni "
                  "kuziendesha kupita uwezo wake, na kuruka matengenezo ili kufikia uzalishaji. Mwendeshaji "
                  "mmoja wa Sanjay ananyoosha mkono juu ya bega mara mia moja na ishirini kwa saa. Na "
                  "kipima hakisimami hata wakati wa mapumziko. Muri huleta uchovu, makosa na uharibifu. "
                  "Basi matatu haya yanaungana vipi?",
    },
    {
        "key": "p08", "num": 8, "title": "When All Three Collide",
        "points": [("4 hours of demand in one release", "Mahitaji ya saa nne"),
                   ("Stations built ahead — WIP piled up", "Vituo vya kwanza vilizalisha mbele"),
                   ("Test became the bottleneck", "Jaribio likawa kizuizi"),
                   ("Overtime, rushing, defects, rework", "Wasimamizi waliongeza watu")],
        "example": "Looked like 'low test capacity'. Really: uneven release (Mura) + rushing (Muri) + rework "
                   "(Muda).",
        "example_cue": "Ilionekana tatizo la uwezo",
        "script": "Jumatatu kilitokea hiki. Mahitaji ya saa nne yalitolewa mara moja. Vituo vya kwanza "
                  "vilizalisha mbele, na WIP ikarundikana. Jaribio likawa kizuizi. Wasimamizi waliongeza "
                  "watu na saa za ziada. Waendeshaji waliharakisha, kasoro zikaongezeka, na kurudia kazi "
                  "kukalemea jaribio zaidi. Ilionekana tatizo la uwezo wa jaribio. Lakini unaona M zote "
                  "tatu katika hadithi hii. Basi unazipataje kwenye laini yako?",
    },
    {
        "key": "p09", "num": 9, "title": "Finding 3M at the Gemba",
        "points": [("Watch before you change anything", "tazama kabla ya kubadili"),
                   ("Record times, waits, walks, WIP, rework", "Rekodi nyakati za mzunguko"),
                   ("Ask operators what's hard", "Waulize waendeshaji"),
                   ("Check the data before choosing a fix", "Kisha kagua data")],
        "example": "Sanjay tagged each finding Muda, Mura or Muri. A 20-minute kit wait got two tags: waste "
                   "and unevenness.",
        "example_cue": "Sanjay alitia kila ugunduzi",
        "script": "Nenda Gemba, tazama kabla ya kubadili lolote. Chagua aina moja ya bidhaa uifuate. Rekodi "
                  "nyakati za mzunguko, kusubiri, kutembea, WIP na marudio. Waulize waendeshaji "
                  "kinachoifanya kazi ngumu, isiyo sawa au hatari. Huwa wanajua. Sanjay alitia kila "
                  "ugunduzi alama ya Muda, Mura au Muri, mengine mbili. Kusubiri vifaa dakika ishirini ni "
                  "upotevu na kutokuwa sawa. Kisha kagua data kabla ya kuchagua suluhu.",
    },
    {
        "key": "p10", "num": 10, "title": "Tools to Remove Muda",
        "points": [("5S: less searching and walking", "5S inapunguza"),
                   ("Standard work: the best, safest method", "Kazi sanifu inaweka"),
                   ("Poka Yoke: stop errors at the source", "Poka Yoke inazuia makosa"),
                   ("SMED and TPM: changeovers, reliability", "SMED inapunguza wakati"),
                   ("Root cause analysis: no repeat defects", "Uchambuzi wa chanzo kikuu"),
                   ("Don't automate a waste", "Usiweke otomatiki")],
        "example": "Labels and screws moved to racks at each station: walking dropped from 40 m to 8 m.",
        "example_cue": "Sanjay alihamisha lebo",
        "script": "Tuanze kuondoa upotevu. 5S inapunguza kutafuta na kutembea. Kazi sanifu inaweka njia "
                  "bora, salama. Poka Yoke inazuia makosa chanzoni. SMED inapunguza wakati wa kubadili, na "
                  "TPM inaimarisha mashine. Uchambuzi wa chanzo kikuu unazuia kasoro kujirudia. Sanjay "
                  "alihamisha lebo na skrubu hadi rafu za kila kituo. Kutembea kulishuka toka mita arobaini "
                  "hadi nane. Onyo moja. Usiweke otomatiki kwa upotevu. Utauharakisha tu.",
    },
    {
        "key": "p11", "num": 11, "title": "Tools to Level Mura",
        "points": [("Heijunka: level volume and mix", "Heijunka inasawazisha"),
                   ("TAKT links your pace to demand", "TAKT inaunganisha"),
                   ("Release every pitch, not in waves", "anatoa kazi kila kipindi"),
                   ("Pull and first-in, first-out lanes", "Ishara za kuvuta")],
        "example": "TAKT = 27,000 s ÷ 450 cameras = one camera every 60 seconds.",
        "example_cue": "Zamu ya Sanjay ina",
        "script": "Kisha, lainisha mtiririko. Heijunka inasawazisha kiasi na mchanganyiko. TAKT "
                  "inaunganisha kasi yako na mahitaji ya mteja. Zamu ya Sanjay ina sekunde elfu ishirini na "
                  "saba za kazi. Mteja anahitaji kamera mia nne na hamsini. Hiyo ni kamera moja kila "
                  "sekunde sitini. Sasa anatoa kazi kila kipindi, si kwa mawimbi. Ishara za kuvuta na njia "
                  "za kwanza kuingia, kwanza kutoka zinadumisha utulivu. TAKT ni mdundo, si mjeledi. Basi "
                  "unawalindaje watu wako?",
    },
    {
        "key": "p12", "num": 12, "title": "Tools to Relieve Muri",
        "points": [("Balance each station to TAKT", "Sawazisha kila kituo"),
                   ("Reaches and lifts in a safe zone", "Weka kunyoosha"),
                   ("Fixtures where hands hold parts", "Ongeza vishikio"),
                   ("Respect machine limits and maintenance", "Heshimu mipaka ya mashine")],
        "example": "A fixture now holds the camera during screwing; the high bin moved down into easy reach.",
        "example_cue": "Sanjay aliongeza kishikio",
        "script": "Buni kazi iwafae watu na mashine. Sawazisha kila kituo na TAKT, kwa nyakati halisi za "
                  "mzunguko. Weka kunyoosha na kubeba ndani ya eneo salama. Ongeza vishikio na jigi pale "
                  "mikono inaposhika vipande. Heshimu mipaka ya mashine, usiruke matengenezo kamwe ili "
                  "kulinda uzalishaji. Sanjay aliongeza kishikio kinachoshika kamera wakati wa kufunga "
                  "skrubu. Pipa la juu lilishushwa, likafikika kwa urahisi. Usipange kamwe matumizi ya "
                  "asilimia mia. Basi unaunganishaje yote?",
    },
    {
        "key": "p13", "num": 13, "title": "An 8-Step 3M Method",
        "points": [("Define, then observe at the gemba", "Eleza tatizo"),
                   ("Classify into the three Ms", "Panga unachokiona"),
                   ("Measure a baseline, find root causes", "Pima msingi"),
                   ("Test small changes with PDCA", "Jaribu mabadiliko madogo"),
                   ("Standardize, keep auditing", "Badiliko likifanya kazi")],
        "example": "Sanjay's baseline: hourly output swinging widely, 2.5 hours of overtime a day.",
        "example_cue": "Msingi wa Sanjay ulikuwa wazi",
        "script": "Tumia njia rahisi ya hatua nane. Eleza tatizo, kisha tazama kwenye Gemba. Panga "
                  "unachokiona katika M tatu. Pima msingi, kisha tafuta vyanzo vikuu. Jaribu mabadiliko "
                  "madogo kwa Panga, Fanya, Kagua, Tenda. Badiliko likifanya kazi, lifanye kiwango kipya, "
                  "na endelea kulikagua. Msingi wa Sanjay ulikuwa wazi. Uzalishaji wa kila saa uliyumba "
                  "sana, na saa za ziada zilikuwa saa mbili na nusu kwa siku. Sasa, tuone matokeo yake.",
    },
    {
        "key": "p14", "num": 14, "title": "Case Study: CCTV Line",
        "points": [("Smaller, steady releases + first-in, first-out lane", "Utoaji mdogo, thabiti"),
                   ("Parts and labels at the point of use", "Vipande na lebo"),
                   ("Release matched to test capacity", "Kazi inatolewa"),
                   ("Hourly board, problems raised early", "Na ubao wa kila saa")],
        "example": "After 6 weeks: hourly swing almost gone, overtime close to zero, first pass yield up to "
                   "98%.",
        "example_cue": "Baada ya wiki sita",
        "script": "Sanjay alibadili haya. Utoaji mdogo, thabiti, na njia ya kwanza kuingia, kwanza kutoka "
                  "kabla ya jaribio. Vipande na lebo mahali pa matumizi. Kazi inatolewa kwa uwezo wa "
                  "jaribio. Na ubao wa kila saa, matatizo yaibuliwe mapema, si saa kumi na mbili. Baada ya "
                  "wiki sita, kuyumba kwa saa kulikaribia kwisha. Saa za ziada karibu sifuri. Mavuno ya "
                  "mara ya kwanza yalifika asilimia tisini na nane. Ona, hakumwomba mtu aharakishe. "
                  "Unathibitishaje inadumu?",
    },
    {
        "key": "p15", "num": 15, "title": "KPIs & Sustaining",
        "points": [("Flow: lead time, WIP", "Kwa mtiririko"),
                   ("Mura: hourly output range", "Kwa Mura"),
                   ("Quality: FPY, rework", "Kwa ubora"),
                   ("Muri: overtime, ergonomic risk", "Kwa Muri")],
        "example": "Units per hour up, but quality down and overtime up? You've only moved the loss.",
        "example_cue": "Vipande kwa saa vikipanda",
        "script": "Pima M zote tatu, si uzalishaji tu. Kwa mtiririko, fuatilia wakati wa jumla na WIP. Kwa "
                  "Mura, fuatilia tofauti ya kila saa, si wastani tu. Kwa ubora, fuatilia mavuno ya mara ya "
                  "kwanza na kurudia kazi. Kwa Muri, angalia saa za ziada na hatari za kiafya. Usifukuze "
                  "namba moja tu. Vipande kwa saa vikipanda, ubora ukishuka na saa za ziada zikipanda, "
                  "umehamisha hasara tu. Endelea kukagua kwenye Gemba, kila wiki.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Muda", "sub": "Waste: waiting for kits", "icon": "trash", "tone": "bad"},
        {"label": "Mura", "sub": "Unevenness: output swings", "icon": "wave", "tone": "bad"},
        {"label": "Muri", "sub": "Overburden: everyone rushes", "icon": "weight", "tone": "bad"}]},
    "p02": {"type": "flow", "items": [
        {"label": "Mura", "sub": "A huge Monday batch", "icon": "wave", "tone": "bad", "with": 1},
        {"label": "Muri", "sub": "Rushing; the tester never rests", "icon": "weight", "tone": "bad", "with": "example"},
        {"label": "Muda", "sub": "Defects, rework, overtime", "icon": "trash", "tone": "bad", "with": "example"}]},
    "p03": {"type": "versus", "items": [
        {"label": "Walking for labels", "sub": "No value (nor waiting, testing twice)", "icon": "walk", "with": "example"},
        {"label": "Fitting the lens", "sub": "Adds value", "icon": "camera", "with": "example"}]},
    "p04": {"type": "icons", "items": [
        {"label": "Type 1: simplify", "sub": "A required safety check", "icon": "shield"},
        {"label": "Type 2: remove", "sub": "One serial typed twice", "icon": "cross", "tone": "bad"},
        {"label": "People are never waste", "sub": "Waste lives in the process", "icon": "person", "tone": "good"}]},
    "p05": {"type": "steps", "items": [
        {"label": "Transport", "sub": "T", "with": 0}, {"label": "Inventory", "sub": "I", "with": 0},
        {"label": "Motion", "sub": "M", "with": 0}, {"label": "Waiting", "sub": "W", "with": 0},
        {"label": "Overproduction", "sub": "O", "with": 1}, {"label": "Over-processing", "sub": "O", "with": 1},
        {"label": "Defects", "sub": "D", "with": 2}, {"label": "Unused skills", "sub": "S", "with": 2}]},
    "p06": {"type": "bars", "label": "Average", "note": "looks fine, hides the swings", "unit": "Sanjay's hourly board: cameras per hour", "items": [
        {"label": "Hour 1", "value": 60, "with": "example"},
        {"label": "Hour 2", "value": 105, "tone": "bad", "with": "example"},
        {"label": "Hour 3", "value": 70, "with": "example"}]},
    "p07": {"type": "icons", "items": [
        {"label": "People", "sub": "Lifting, reaches, alarms", "icon": "person", "tone": "bad", "with": 0},
        {"label": "Machines", "sub": "Past rated load", "icon": "gear", "tone": "bad", "with": 1}],
        "then": {"type": "stat", "value": 120, "icon": "hand", "label": "reaches above shoulder height",
                 "unit": "every hour, for one operator", "with": "example"}},
    "p08": {"type": "flow", "items": [
        {"label": "4 hours of demand at once", "icon": "wave", "tone": "bad"},
        {"label": "WIP piles up", "icon": "stack", "tone": "bad"},
        {"label": "Test becomes the bottleneck", "icon": "test", "tone": "bad"},
        {"label": "Overtime, rushing, rework", "icon": "clock", "tone": "bad"}]},
    "p09": {"type": "icons", "items": [
        {"label": "Watch first", "icon": "search"}, {"label": "Record it", "icon": "clipboard"},
        {"label": "Ask operators", "icon": "person"}, {"label": "Check the data", "icon": "chartUp"}]},
    "p10": {"type": "icons", "items": [
        {"label": "5S", "icon": "tray", "with": 0}, {"label": "Standard work", "icon": "clipboard", "with": 1},
        {"label": "Poka Yoke", "icon": "key", "with": 2}, {"label": "SMED + TPM", "icon": "wrench", "with": 3},
        {"label": "Root cause", "icon": "search", "with": 4}],
        "then": {"type": "compare", "before": {"label": "Before", "value": 40}, "after": {"label": "After", "value": 8},
                 "suffix": " m", "unit": "walking per camera", "note": "80% less walking", "with": "example"}},
    "p11": {"type": "icons", "items": [
        {"label": "Heijunka", "sub": "Level volume and mix", "icon": "sequence", "with": 0},
        {"label": "TAKT", "sub": "Pace set by demand", "icon": "clock", "with": 1}],
        "then": {"type": "stat", "value": 60, "suffix": " s", "icon": "camera", "label": "one camera every 60 seconds",
                 "unit": "27,000 s of work time ÷ 450 cameras", "with": "example"}},
    "p12": {"type": "icons", "items": [
        {"label": "Balance to TAKT", "icon": "scale"}, {"label": "Safe reach zone", "icon": "person"},
        {"label": "Fixtures and jigs", "icon": "wrench"}, {"label": "Machine limits", "icon": "gear"}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Hands hold the camera", "sub": "High bin above the shoulder", "icon": "hand"},
            {"label": "A fixture holds it", "sub": "Bin moved into easy reach", "icon": "wrench"}]}},
    "p13": {"type": "steps", "items": [
        {"label": "Define", "with": 0}, {"label": "Observe", "with": 0}, {"label": "Classify 3M", "with": 1},
        {"label": "Measure", "with": 2}, {"label": "Find causes", "with": 2}, {"label": "Test (PDCA)", "with": 3},
        {"label": "Standardize", "with": 4}, {"label": "Audit", "with": 4}]},
    "p14": {"type": "flow", "items": [
        {"label": "Small, steady releases", "icon": "sequence", "tone": "good"},
        {"label": "Parts at point of use", "icon": "tray", "tone": "good"},
        {"label": "Release = test capacity", "icon": "test", "tone": "good"},
        {"label": "Hourly board", "icon": "chartUp", "tone": "good"}],
        "then": {"type": "stat", "value": 98, "suffix": "%", "icon": "check", "label": "first pass yield after 6 weeks",
                 "unit": "Overtime close to zero. Nobody worked faster.", "with": "example"}},
    "p15": {"type": "icons", "items": [
        {"label": "Flow", "sub": "Lead time, WIP", "icon": "clock"},
        {"label": "Mura", "sub": "Hourly range", "icon": "wave"},
        {"label": "Quality", "sub": "FPY, rework", "icon": "check"},
        {"label": "Muri", "sub": "Overtime, ergonomics", "icon": "weight"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p07",
        "question": "Hourly output on a line reads 60, 105, 70, 110. Which M does this show most clearly?",
        "options": ["Muda — waste", "Mura — unevenness", "Muri — overburden"],
        "correct": 1,
        "explanation": "Output swinging hour to hour is Mura: unevenness in load and flow. Left alone, it "
                       "usually creates Muri (rushing) and then Muda (defects, overtime).",
        "q_script": "Swali la haraka. Uzalishaji wa kila saa wa laini unayumba, kati ya sitini na mia moja na "
                    "kumi. Hiyo inaonyesha M ipi zaidi? Chukua sekunde chache.",
        "a_script": "Ni Mura, kutokuwa sawa. Mzigo unayumba kutoka saa hadi saa. Ukiachwa, kwa kawaida huleta "
                    "kukimbizana, kisha upotevu.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "A supervisor hits the daily plan by adding two hours of overtime every day. What should "
                    "the team do FIRST?",
        "options": ["Ask operators to work faster", "Add more overtime to build a buffer",
                    "Observe the flow and find the Mura and Muri behind the shortfall",
                    "Buy another tester"],
        "correct": 2,
        "explanation": "Overtime hides the problem. Go to the gemba and find the unevenness and overburden "
                       "causing the loss, then level and rebalance. Speed-ups, buffers or new machines just move "
                       "the loss.",
        "q_script": "Moja zaidi, na hili ni la hali halisi. Msimamizi anafikia mpango kila siku kwa kuongeza "
                    "saa mbili za ziada. Timu ifanye nini kwanza? Fikiri kidogo.",
        "a_script": "Kwanza ukaone mtiririko. Tafuta kutokuwa sawa na mzigo kupita kiasi nyuma ya upungufu, "
                    "kisha sawazisha, gawa upya. Saa za ziada huficha tatizo tu.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
