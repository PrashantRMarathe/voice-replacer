"""skill_matrix in Swahili, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Swahili neural female voice (sw-KE-ZuriNeural).

  bash tools/build_hindi.sh skill_matrix_sw --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "sk_sw"
NAME = "skill_matrix_sw"
LANG = "sw"
VOICE = "sw-KE-ZuriNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Swahili script for the voice. Longest first.
SPOKEN = {
    "Skill Training Matrix": "skili treining meitriksi",
    "One Point Lesson": "wan pointi lesoni",
    "Dojo": "Dojo",
    "TAKT": "takti",
    "SOP": "esi ou pii",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Jumatatu asubuhi. Bala ni mgonjwa. Ni yeye pekee anayejua kuweka fokasi ya lenzi. "
    "Kufikia saa nne, seli nzima ya kamera imesimama. Unalijua hili? Katika somo hili, "
    "utajifunza Skill Training Matrix. Utaona nani anaweza kweli kufanya kazi ipi, mapengo "
    "yako wapi, na jinsi ya kuyaziba. Tutamfuata Vikram, kiongozi wa seli, anapoitengeneza "
    "kwa timu yake."
)
OUTRO_SCRIPT = (
    "Basi, mambo matatu ya kukumbuka. Jedwali la ujuzi linaonyesha uwezo uliothibitishwa, si "
    "mahudhurio. Hesabu wabadala waliohitimu kwa kila kazi muhimu, kila zamu. Na liweke hai, "
    "na ushahidi nyuma ya kila kiwango. Zoezi lako wiki hii. Orodhesha vituo vyako vitatu "
    "muhimu zaidi, na uhesabu waliohitimu kwa kila kimoja. Kazi nzuri kumaliza somo hili. "
    "Kisha, utajifunza muda wa TAKT, mdundo wa laini yako."
)

# One story thread: Vikram's network-camera cell. Operators Asha, Bala, Chitra,
# Deepa; skills ESD, PCB assembly, lens focus, test, packing; L0-L4, L3 = qualified.
# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What a Skill Matrix Is",
        "points": [("Who can do which job, and how well", "nani anaweza kufanya"),
                   ("The proven level for each person", "Inaonyesha kiwango kilichothibitishwa"),
                   ("The gaps", "Na inaonyesha mapengo"),
                   ("Not an attendance sheet", "Si orodha ya mahudhurio")],
        "example": "Vikram's cell: board assembly, lens focus, test and packing — with approved backups for "
                   "each.",
        "example_cue": "Seli ya Vikram ina",
        "script": "Wazo kuu. Skill Training Matrix ni rekodi ya kuona: nani anaweza kufanya kazi ipi, na "
                  "kwa ubora gani. Inaonyesha kiwango kilichothibitishwa cha kila mtu kwa kila kazi. Na "
                  "inaonyesha mapengo. Si orodha ya mahudhurio wala ya kozi. Seli ya Vikram ina kuunganisha "
                  "bodi, fokasi ya lenzi, majaribio, upakiaji. Jedwali lake linaonyesha wabadala rasmi wa "
                  "kila moja. Kwa nini ni muhimu kwenye laini yako?",
    },
    {
        "key": "p02", "num": 2, "title": "Why It Matters",
        "points": [("Plan staffing, cover absences, balance", "Wasimamizi huitumia"),
                   ("Confirm competence on critical steps", "Ubora huitumia"),
                   ("A clear path to grow", "Na watu wanaona")],
        "example": "Skilled at feeder setup ≠ authorized to release a program. Two different skills.",
        "example_cue": "Fundi anaweza kuwa stadi",
        "script": "Kwa sababu inaunganisha watu wako na matokeo yako. Wasimamizi huitumia kupanga "
                  "wafanyakazi, kuziba wasiokuwepo, na kusawazisha laini. Ubora huitumia kuthibitisha nani "
                  "ana umahiri kwenye hatua muhimu. Na watu wanaona njia wazi ya kukua. Jambo nyeti. Fundi "
                  "anaweza kuwa stadi wa kuseti kilishaji, lakini asiruhusiwe kutoa programu. Ni ujuzi wa "
                  "aina mbili tofauti. Vituo vipi vitatu vingeumia zaidi mtaalamu wao pekee akikosekana?",
    },
    {
        "key": "p03", "num": 3, "title": "Matrix Structure",
        "points": [("Rows: people", "Watu wako kwenye safu za mlalo"),
                   ("Columns: skills", "Ujuzi uko kwenye safu wima"),
                   ("Each cell: level + last assessed", "Kila kisanduku kinaonyesha"),
                   ("Each skill linked to its SOP", "Kila ujuzi umeunganishwa"),
                   ("Don't lump tasks into one skill", "Usichanganye kazi tofauti")],
        "example": "Production keeps it current; trainers assess; Quality validates the critical skills.",
        "example_cue": "Uzalishaji husasisha jedwali",
        "script": "Mpangilio ni rahisi. Watu wako kwenye safu za mlalo. Ujuzi uko kwenye safu wima. Kila "
                  "kisanduku kinaonyesha kiwango cha mtu, na lini alipimwa mwisho. Kila ujuzi umeunganishwa "
                  "na SOP yake, na unaonyesha umuhimu wake. Uzalishaji husasisha jedwali. Wakufunzi hupima, "
                  "na Ubora huthibitisha ujuzi muhimu. Na hii ni sheria. Usichanganye kazi tofauti kuwa "
                  "ujuzi mmoja, ili chati ionekane imejaa. Basi viwango vinamaanisha nini?",
    },
    {
        "key": "p04", "num": 4, "title": "Proficiency Levels L0–L4",
        "points": [("L0 not trained", "Kiwango sifuri ni"),
                   ("L1 understands safety and sequence", "Kiwango cha kwanza ni"),
                   ("L2 works under supervision", "Kiwango cha pili ni"),
                   ("L3 qualified to work alone", "Kiwango cha tatu ni"),
                   ("L4 trains others, troubleshoots", "Kiwango cha nne ni")],
        "example": "A level isn't a permit: machine and safety authorization are recorded separately.",
        "example_cue": "Lakini kiwango si kibali",
        "script": "Tumia viwango vitano. Kiwango sifuri ni hajafunzwa. Kiwango cha kwanza ni unaelewa "
                  "usalama, mfuatano na hatari kuu. Kiwango cha pili ni unaweza kufanya chini ya usimamizi. "
                  "Kiwango cha tatu ni umehitimu kufanya peke yako, ndani ya muda wa mzunguko na mipaka ya "
                  "ubora. Kiwango cha nne ni unaweza kufundisha wengine na kutatua matatizo. Lakini kiwango "
                  "si kibali. Idhini ya mashine na usalama hurekodiwa kando. Ujuzi upi uanze?",
    },
    {
        "key": "p05", "num": 5, "title": "Find the Critical Skills",
        "points": [("Map every step and its SOP", "Orodhesha kila hatua"),
                   ("Flag safety, quality, customer impact", "Kisha weka alama ujuzi"),
                   ("Rate impact, difficulty, backups", "Pima athari"),
                   ("Minimum qualified headcount per shift", "weka idadi ya chini ya waliohitimu")],
        "example": "Vikram's cell: lens focus and firmware flashing rank highest; carton handling ranks "
                   "lower.",
        "example_cue": "Kwenye seli ya Vikram",
        "script": "Anza na ramani ya mchakato wako. Orodhesha kila hatua, na SOP inayoiongoza. Kisha weka "
                  "alama ujuzi ambao kosa linagusa usalama, ubora au mteja. Pima athari, ugumu wa kujifunza "
                  "ujuzi, na wabadala ulio nao. Kwenye seli ya Vikram, fokasi ya lenzi na uwekaji wa "
                  "programu dhibiti ziko juu zaidi. Mpangilio mbaya hapo unamfikia mteja. Kubeba katoni "
                  "kuko chini. Kwa kila ujuzi muhimu, weka idadi ya chini ya waliohitimu kwa kila zamu.",
    },
    {
        "key": "p06", "num": 6, "title": "Assessing Real Skill",
        "points": [("Brief theory check", "Kagua nadharia kwa ufupi"),
                   ("Watch real cycles + one abnormal situation", "Angalia mizunguko kadhaa halisi"),
                   ("Record date, assessor, results", "Rekodi tarehe")],
        "example": "A test operator passed the theory but kept missing failed serial scans — she stays at "
                   "level two.",
        "example_cue": "Mmoja wa waendeshaji wa majaribio",
        "script": "Unajuaje mtu yuko kweli kiwango cha tatu? Pima anachoweza kufanya. Kagua nadharia kwa "
                  "ufupi, kisha tazama vitendo. Angalia mizunguko kadhaa halisi, na angalau hali moja isiyo "
                  "ya kawaida. Rekodi tarehe, mpimaji na matokeo. Mmoja wa waendeshaji wa majaribio wa "
                  "Vikram alifaulu nadharia kwa urahisi. Lakini aliendelea kukosa skani za namba tambulishi "
                  "zilizofeli. Hivyo abaki kiwango cha pili kwa sasa. Upime upya lini?",
    },
    {
        "key": "p07", "num": 7, "title": "Training Needs & Gaps",
        "points": [("Reassess after absence or changes", "Pima upya baada ya"),
                   ("Need = required level − proven level", "Hitaji ni pengo"),
                   ("Count qualified people vs positions", "Hesabu waliohitimu"),
                   ("Find single points of failure", "Tafuta kwa makini")],
        "example": "Vikram's shift needs 4 qualified firmware operators and has 2: a gap of 2.",
        "example_cue": "Zamu ya Vikram inahitaji",
        "script": "Pima upya baada ya kutokuwepo muda mrefu, mabadiliko ya mchakato au kasoro za kurudia. "
                  "Kisha tambua mahitaji ya mafunzo. Hitaji ni pengo kati ya kiwango unachohitaji na "
                  "kilichothibitishwa. Hesabu waliohitimu dhidi ya nafasi za kujaza. Zamu ya Vikram "
                  "inahitaji waendeshaji wanne waliohitimu wa programu dhibiti. Ana wawili. Pengo ni "
                  "wawili. Tafuta kwa makini mtu pekee anayetegemewa, kama Bala kwenye lenzi. Unazibaje "
                  "pengo?",
    },
    {
        "key": "p08", "num": 8, "title": "Training Methods",
        "points": [("Structured on-the-job training", "mafunzo kazini yaliyopangwa"),
                   ("Independent assessor checks the result", "Mpimaji huru"),
                   ("Dojo: safe practice off the line", "Dojo ni"),
                   ("One Point Lessons for key points", "One Point Lesson huimarisha")],
        "example": "Vikram's packing Dojo uses wrong labels and missing accessories on purpose.",
        "example_cue": "Dojo ya upakiaji ya Vikram",
        "script": "Wafunze watu wako kwa mafunzo kazini yaliyopangwa. Mkufunzi hujiandaa, huonyesha kwa "
                  "kasi ya kawaida, kisha mwanafunzi hufanya mazoezi akipewa maoni. Mpimaji huru hukagua "
                  "matokeo. Dojo ni eneo la mafunzo nje ya laini, watu wajizoeze kwa usalama. Dojo ya "
                  "upakiaji ya Vikram hutumia lebo mbaya na vifaa vinavyokosekana kwa makusudi. One Point "
                  "Lesson huimarisha jambo moja muhimu. Na kumbuka kufundisha jinsi ya kukabili matatizo, "
                  "si hatua za kawaida tu.",
    },
    {
        "key": "p09", "num": 9, "title": "The 90-Day Training Plan",
        "points": [("Days 1–30: map, define levels, assess", "Siku thelathini za kwanza"),
                   ("Days 31–60: train the critical gaps", "Thelathini zinazofuata"),
                   ("Days 61–90: certify backups, scale up", "Thelathini za mwisho")],
        "example": "Vikram's first priority: get a second lens focus expert qualified.",
        "example_cue": "Kipaumbele cha kwanza cha Vikram",
        "script": "Kila mpango wa mafunzo unahitaji wahusika, tarehe na matokeo wazi. Mfano wa siku tisini. "
                  "Siku thelathini za kwanza, orodhesha ujuzi, fafanua viwango, na upime ulipo. Thelathini "
                  "zinazofuata, funza mapengo muhimu, thibitisha wanaopanda kiwango cha tatu. Thelathini za "
                  "mwisho, thibitisha wabadala na upanue. Kipaumbele cha kwanza cha Vikram kilikuwa wazi. "
                  "Mtaalamu wa pili wa fokasi ya lenzi ahitimu. Wewe je?",
    },
    {
        "key": "p10", "num": 10, "title": "Matrix KPIs",
        "points": [("Ufikiaji wa sifa", "Ufikiaji wa sifa unauliza"),
                   ("Upataji wa ujuzi", "Upataji wa ujuzi hufuatilia"),
                   ("Kiwango cha mafunzo mtambuka", "Kiwango cha mafunzo mtambuka huhesabu"),
                   ("sifa zilizoisha muda", "hesabu sifa zilizoisha muda")],
        "example": "18 of 24 critical positions covered = 75%. Calculate it per shift.",
        "example_cue": "Vikram ana nafasi kumi na nane",
        "script": "Pima ustahimilivu halisi, si saa za kozi. Ufikiaji wa sifa unauliza nafasi ngapi za "
                  "lazima zina aliyehitimu. Upataji wa ujuzi hufuatilia maboresho yaliyopangwa "
                  "yaliyothibitishwa. Kiwango cha mafunzo mtambuka huhesabu watu waliohitimu kazi mbili au "
                  "zaidi. Na hesabu sifa zilizoisha muda. Vikram ana nafasi kumi na nane kati ya ishirini "
                  "na nne muhimu zimejazwa. Hiyo ni asilimia sabini na tano. Hesabu kila zamu, kwani mtu "
                  "mmoja hawezi kushika vituo viwili pamoja.",
    },
    {
        "key": "p11", "num": 11, "title": "Worked Example: Vikram's Cell",
        "points": [("Asha: board assembly L4", "Asha yuko kiwango cha nne"),
                   ("Chitra now joins Bala: lens focus L3", "Chitra sasa amejiunga"),
                   ("Chitra, Deepa: test L3+", "Chitra na Deepa wamehitimu"),
                   ("Next priority: another focus backup", "Kipaumbele kijacho")],
        "example": "Focus + test at once: Bala on focus, Deepa on test. Chitra can't do both.",
        "example_cue": "Basi nani anashika fokasi",
        "script": "Jedwali la Vikram baada ya siku tisini. Asha yuko kiwango cha nne kuunganisha bodi. "
                  "Chitra sasa amejiunga na Bala, kiwango cha tatu fokasi ya lenzi. Chitra na Deepa "
                  "wamehitimu majaribio. Basi nani anashika fokasi na majaribio pamoja? Bala fokasi, Deepa "
                  "majaribio. Chitra hawezi yote mawili. Bala akikosekana, Chitra ahamie fokasi. Kipaumbele "
                  "kijacho cha mafunzo? Mbadala mwingine wa fokasi ya lenzi.",
    },
    {
        "key": "p12", "num": 12, "title": "Link to Quality & Safety",
        "points": [("Level + authorization + SOP training", "pale tu mambo matatu"),
                   ("Each skill tied to its SOP revision", "Unganisha kila ujuzi"),
                   ("Process change → reassess", "Mchakato ukibadilika"),
                   ("Training never replaces process design", "mafunzo hayachukui nafasi")],
        "example": "Vikram's firmware technician was L3 on the old recipe — the new one changed critical "
                   "steps, so he was reassessed.",
        "example_cue": "Fundi wa programu dhibiti wa Vikram",
        "script": "Jedwali la ujuzi ni kinga ya ubora. Mtu afanye peke yake hatua muhimu pale tu mambo "
                  "matatu ni halali. Kiwango chake, idhini yake, na mafunzo ya SOP. Unganisha kila ujuzi na "
                  "toleo la SOP yake. Mchakato ukibadilika, pima upya. Fundi wa programu dhibiti wa Vikram "
                  "alikuwa kiwango cha tatu kwa mpangilio wa zamani. Mpya ulibadilisha hatua muhimu, "
                  "akapimwa upya. Kumbuka, mafunzo hayachukui nafasi ya muundo bora wa mchakato. Programu "
                  "inaweza kusaidia?",
    },
    {
        "key": "p13", "num": 13, "title": "Digital Matrix & Visual Board",
        "points": [("Unique codes for people and skills", "Tumia misimbo ya kipekee"),
                   ("Audit trail of every change", "weka kumbukumbu ya ukaguzi"),
                   ("Reminders for expiring qualifications", "Weka vikumbusho"),
                   ("No self-approval of critical skills", "Usimruhusu mtu yeyote")],
        "example": "Vikram's dashboard warns him when an authorization is about to expire.",
        "example_cue": "Dashibodi ya Vikram inamwonya",
        "script": "Ndiyo, kama data inaaminika. Jedwali la kidijitali huunganisha tathmini, matoleo ya SOP "
                  "na mipango ya zamu. Tumia misimbo ya kipekee kwa watu na ujuzi, na weka kumbukumbu ya "
                  "ukaguzi ya kila badiliko. Weka vikumbusho vya sifa zinazokaribia kuisha. Usimruhusu mtu "
                  "yeyote kujiidhinisha ujuzi muhimu. Dashibodi ya Vikram inamwonya idhini inapokaribia "
                  "kuisha. Na swali la ukaguzi. Unaweza kuonyesha ushahidi wa kiwango chochote cha tatu?",
    },
    {
        "key": "p14", "num": 14, "title": "Governance & Review",
        "points": [("Daily: qualified staffing at start-up", "Kila siku"),
                   ("Weekly: gaps, cross-training, overdue", "Kila wiki"),
                   ("Monthly: coverage, people leaving", "Kila mwezi"),
                   ("Quarterly: assessor consistency", "Kila robo mwaka")],
        "example": "Seniority and attendance don't equal qualification.",
        "example_cue": "Ukongwe na mahudhurio",
        "script": "Weka jedwali hai kwa mdundo thabiti wa mapitio. Kila siku, hakikisha vituo muhimu vina "
                  "watu waliohitimu wakati wa kuanza. Kila wiki, pitia mapengo, mafunzo mtambuka na "
                  "tathmini zilizochelewa. Kila mwezi, angalia ufikiaji na hatari ya watu kuondoka. Kila "
                  "robo mwaka, hakikisha wapimaji wanakadiria kwa usawa. Na sasisha viwango uwezo "
                  "unapobadilika kweli, si kwa kalenda. Ukongwe na mahudhurio si sawa na kuhitimu. Uko "
                  "tayari kutengeneza lako?",
    },
    {
        "key": "p15", "num": 15, "title": "Templates & Audit",
        "points": [("Matrix: skill, SOP rev, level, expiry", "Jedwali linashika"),
                   ("Assessment form: theory, cycles, safety", "Fomu ya tathmini"),
                   ("A training plan for each gap", "Kila pengo lina"),
                   ("Audit cells against real work", "Kisha likague")],
        "example": "Another supervisor should see who is qualified today, at a glance.",
        "example_cue": "Msimamizi mwingine aone",
        "script": "Tumia kiolezo rasmi kwa jedwali lako. Jedwali linashika kila mtu, ujuzi, toleo la SOP, "
                  "kiwango, tarehe ya tathmini na kuisha. Fomu ya tathmini inarekodi nadharia, mizunguko "
                  "iliyoangaliwa, ukaguzi wa usalama na matokeo. Kila pengo lina mpango wa mafunzo. Kisha "
                  "likague. Chagua visanduku vichache, linganisha ushahidi na kazi halisi sakafuni. "
                  "Msimamizi mwingine aone nani amehitimu leo, kwa mtazamo mmoja. Ni mfumo hai wa udhibiti, "
                  "si pambo.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Who does which job", "icon": "person"}, {"label": "Proven level", "icon": "check"},
        {"label": "The gaps", "icon": "warning", "tone": "bad"},
        {"label": "Not attendance", "icon": "cross", "tone": "bad"}]},
    "p02": {"type": "icons", "items": [
        {"label": "Staffing, absences", "icon": "calendar"},
        {"label": "Competence on critical steps", "icon": "shield"},
        {"label": "A path to grow", "icon": "chartUp", "tone": "good"}]},
    "p03": {"type": "matrix", "cols": ["Lens", "Fasten", "Test", "Pack"], "note": "Illustration: each cell is a proven level", "items": [
        {"label": "Person A", "cells": [3, 4, 2, None], "with": 0},
        {"label": "Person B", "cells": [1, 3, 3, 2], "with": 1},
        {"label": "Person C", "cells": [None, 2, 4, 3], "with": 2}]},
    "p04": {"type": "steps", "items": [
        {"label": "Not trained", "sub": "L0"}, {"label": "Understands", "sub": "L1"},
        {"label": "Supervised", "sub": "L2"}, {"label": "Works alone", "sub": "L3"},
        {"label": "Trains others", "sub": "L4"}]},
    "p05": {"type": "flow", "items": [
        {"label": "Map every step + SOP", "icon": "clipboard"},
        {"label": "Flag safety, quality, customer", "icon": "warning"},
        {"label": "Rate impact, difficulty, backups", "icon": "scale"},
        {"label": "Minimum qualified per shift", "icon": "person", "tone": "good"}],
        "then": {"type": "icons", "with": "example", "items": [
            {"label": "Lens focus", "sub": "Highest risk", "icon": "camera", "tone": "bad", "with": "example"},
            {"label": "Firmware flashing", "sub": "Highest risk", "icon": "chip", "tone": "bad", "with": "example"},
            {"label": "Carton handling", "sub": "Lower", "icon": "box", "with": "example"}]}},
    "p06": {"type": "icons", "items": [
        {"label": "Brief theory check", "icon": "clipboard", "with": 0},
        {"label": "Real cycles + one abnormal", "icon": "search", "with": 1},
        {"label": "Date, assessor, result", "icon": "calendar", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Theory: passed", "icon": "clipboard", "tone": "good", "with": "example"},
            {"label": "Real work: missed failed scans", "icon": "search", "tone": "bad", "with": "example"},
            {"label": "She stays at level 2", "icon": "person", "with": "example"}]}},
    "p07": {"type": "icons", "items": [
        {"label": "Reassess after changes", "icon": "sequence", "with": 0},
        {"label": "Need = required − proven", "icon": "count", "with": 1}],
        "then": {"type": "bars", "label": "", "note": "A gap of 2", "unit": "qualified firmware operators per shift", "with": "example", "items": [
            {"label": "Needed", "value": 4, "with": "example"},
            {"label": "Have", "value": 2, "tone": "bad", "with": "example"}]}},
    "p08": {"type": "icons", "items": [
        {"label": "On-the-job training", "icon": "person"}, {"label": "Independent assessor", "icon": "shield"},
        {"label": "Dojo", "sub": "Safe practice off the line", "icon": "tray"}, {"label": "One Point Lesson", "icon": "clipboard"}]},
    "p09": {"type": "timeline", "items": [
        {"label": "Map skills, define levels, assess", "sub": "Days 1–30", "icon": "clipboard"},
        {"label": "Train the critical gaps", "sub": "31–60", "icon": "person"},
        {"label": "Certify backups, scale up", "sub": "61–90", "icon": "check"}]},
    "p10": {"type": "icons", "items": [
        {"label": "Qualification coverage", "icon": "count"}, {"label": "Skill attainment", "icon": "chartUp"},
        {"label": "Cross-training rate", "icon": "sequence"}, {"label": "Expired qualifications", "icon": "clock", "tone": "bad"}],
        "then": {"type": "stat", "value": 75, "suffix": "%", "icon": "person", "label": "of critical positions covered",
                 "unit": "18 of 24: calculate it per shift", "with": "example"}},
    "p11": {"type": "matrix", "cols": ["Board", "Focus", "Test"], "note": "After 90 days. Focus + test at once: Bala and Deepa. Next: another focus backup.", "items": [
        {"label": "Asha", "cells": [4, None, None], "with": 0},
        {"label": "Bala", "cells": [None, 3, None], "with": 1},
        {"label": "Chitra", "cells": [None, 3, 3], "with": 1},
        {"label": "Deepa", "cells": [None, None, 3], "with": 2}]},
    "p12": {"type": "icons", "items": [
        {"label": "Level", "icon": "person", "with": 0}, {"label": "Authorization", "icon": "key", "with": 0},
        {"label": "SOP training", "icon": "clipboard", "with": 0},
        {"label": "Process change: reassess", "icon": "sequence", "with": 2}]},
    "p13": {"type": "icons", "items": [
        {"label": "Unique codes", "icon": "barcode"}, {"label": "Audit trail", "icon": "sequence"},
        {"label": "Expiry reminders", "icon": "clock"}, {"label": "No self-approval", "icon": "cross", "tone": "bad"}]},
    "p14": {"type": "timeline", "items": [
        {"label": "Qualified staffing at start-up", "sub": "Daily", "icon": "person"},
        {"label": "Gaps, cross-training, overdue", "sub": "Weekly", "icon": "calendar"},
        {"label": "Coverage, people leaving", "sub": "Monthly", "icon": "chartUp"},
        {"label": "Assessor consistency", "sub": "Quarterly", "icon": "scale"}]},
    "p15": {"type": "doc", "items": [
        {"label": "Skill matrix · Cell 2 · Rev C", "icon": "label", "with": 0},
        {"label": "Skill · SOP rev · level · expiry", "icon": "clipboard", "with": 0},
        {"label": "Assessment: theory, cycles, safety", "icon": "test", "with": 1},
        {"label": "A training plan for each gap", "icon": "calendar", "with": 2},
        {"label": "Audited against real work", "icon": "search", "with": 3}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p07",
        "question": "An operator has finished the training course but hasn't been assessed yet. Can they be "
                    "counted as L3?",
        "options": ["Yes — the course is complete", "No — L3 needs demonstrated, assessed performance",
                    "Yes, if they've worked there a long time"],
        "correct": 1,
        "explanation": "Attendance and seniority aren't competence. Level 3 means independent performance proven "
                       "by an assessment with evidence.",
        "q_script": "Swali la haraka. Mwendeshaji amemaliza kozi ya mafunzo, lakini bado hajapimwa. Je, "
                    "anaweza kuhesabiwa kiwango cha tatu? Chukua sekunde chache.",
        "a_script": "Hapana. Kiwango cha tatu kinahitaji utendaji uliopimwa na kuthibitishwa. Kuhudhuria kozi "
                    "si sawa na kuhitimu.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "Only one person on the shift is qualified on lens focus, and output depends on it. What "
                    "should the cell leader do FIRST?",
        "options": ["Train everyone on every skill", "Qualify a backup for lens focus as the top priority",
                    "Ask the expert never to take leave", "Train low-risk skills first because they're quicker"],
        "correct": 1,
        "explanation": "A single-point dependency on a critical skill is the biggest risk. Prioritize qualifying "
                       "a backup there, then widen cross-training.",
        "q_script": "Moja zaidi, na hili ni tukio. Mtu mmoja tu kwenye zamu amehitimu fokasi ya lenzi, na "
                    "seli nzima inamtegemea. Kiongozi wa seli afanye nini kwanza? Fikiria.",
        "a_script": "Kwanza, mbadala wa fokasi ya lenzi ahitimu. Mtu pekee kwenye ujuzi muhimu ndiye hatari "
                    "kubwa zaidi. Kisha panua mafunzo mtambuka.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
