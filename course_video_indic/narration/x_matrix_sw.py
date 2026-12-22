"""x_matrix in Swahili, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Swahili neural female voice (sw-KE-ZuriNeural).

  bash tools/build_hindi.sh x_matrix_sw --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "xm_sw"
NAME = "x_matrix_sw"
LANG = "sw"
VOICE = "sw-KE-ZuriNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Swahili script for the voice. Longest first.
SPOKEN = {
    "Hoshin Kanri": "Hoshin Kanri",
    "X-Matrix": "eksi meitriksi",
    "Yamazumi": "Yamazumi",
    "Kaizen": "Kaizen",
    "RACI": "reisi",
    "KPI": "kei pii ai",
    "BOM": "bii ou emu",
    "SMED": "esmedi",
    "IT": "ai tii",
    "Plan": "plani",
    "Check": "cheki",
    "Act": "akti",
    "Do": "du",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Miradi arobaini ya uboreshaji. Kila timu ina shughuli. Bado utoaji ulichelewa kila robo. "
    "Unalijua hili? Katika somo hili, utajifunza X-Matrix, kiini cha ukurasa mmoja cha Hoshin "
    "Kanri. Utaona jinsi ya kuunganisha malengo machache makubwa na miradi na takwimu za "
    "kuyathibitisha. Tutamfuata Arjun, mkuu wa uendeshaji kiwanda cha elektroniki, akipunguza "
    "miradi mingi iwe na lengo."
)
OUTRO_SCRIPT = (
    "Basi, mambo matatu ya kukumbuka. Chagua vipaumbele vichache halisi, si orodha ya "
    "matamanio. Unganisha kila lengo na mradi, KPI, na mwenye jukumu mmoja. Na pitia kwa "
    "uaminifu, namba lazima zisogee, si chati tu. Kitendo chako wiki hii ni hiki. Andika "
    "lengo moja la eneo lako kama tokeo, si shughuli. Hongera kwa kumaliza somo hili. Kisha, "
    "utajifunza Yamazumi, kusawazisha kazi ya laini yako."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "X-Matrix & Hoshin Kanri",
        "points": [("Your whole strategy on one page", "inaweka mkakati wako wote"),
                   ("Objectives → goals → projects → targets → owners", "Inaunganisha malengo ya muda mrefu"),
                   ("A short list of real actions", "Kazi yake ni kugeuza"),
                   ("Not a chart for the wall", "Si chati ya rangi")],
        "example": "Arjun wants reliable delivery and fewer defects. Can he trace that goal to work on the "
                   "floor?",
        "example_cue": "Arjun anataka utoaji",
        "script": "Wazo kuu ni hili. X-Matrix inaweka mkakati wako wote kwenye ukurasa mmoja. Inaunganisha "
                  "malengo ya muda mrefu, malengo ya mwaka huu, miradi ya uboreshaji, malengo yanayopimika, "
                  "na wenye jukumu. Kazi yake ni kugeuza mkakati kuwa orodha fupi ya hatua halisi. Si chati "
                  "ya rangi ya kutundika ukutani. Arjun anataka utoaji wa uhakika na kasoro chache. Je, "
                  "anaweza kufuatilia lengo hilo hadi kazi sakafuni? Kwanza, mbinu hii inatoka wapi?",
    },
    {
        "key": "p02", "num": 2, "title": "Origins & Alignment",
        "points": [("Hoshin Kanri: direction management", "Kwa ufupi, inamaanisha"),
                   ("Aligns direction with daily work", "Inalinganisha unakoelekea"),
                   ("Limit priorities to what you can resource", "Kwa hiyo punguza vipaumbele"),
                   ("Two-way, not top-down", "Na mazungumzo yawe")],
        "example": "Arjun's site ran dozens of local Kaizens — only a few truly helped customer delivery.",
        "example_cue": "Kiwanda chake kiliendesha",
        "script": "Hoshin Kanri ni mbinu ya Kijapani. Kwa ufupi, inamaanisha usimamizi wa mwelekeo. "
                  "Inalinganisha unakoelekea na unachofanya kila siku. X-Matrix ni picha tu ya ulinganifu "
                  "huo. Arjun aligundua mtego huu. Kiwanda chake kiliendesha Kaizen nyingi za ndani. Ni "
                  "chache tu zilizosaidia utoaji kwa wateja. Kwa hiyo punguza vipaumbele hadi unavyoweza "
                  "kuwekea rasilimali. Na mazungumzo yawe ya pande mbili, si ya juu tu. Sasa, nini "
                  "kinaingia?",
    },
    {
        "key": "p03", "num": 3, "title": "Four Core Quadrants",
        "points": [("Breakthrough objectives: 3–5 years", "Kwanza, malengo ya mafanikio makubwa"),
                   ("Annual objectives: this year", "Pili, malengo ya mwaka"),
                   ("Improvement projects", "Tatu, miradi ya uboreshaji"),
                   ("KPIs and targets: the proof", "Nne, KPI na malengo")],
        "example": "Arjun's chain runs from world-class quality down to one yield target.",
        "example_cue": "Mnyororo wa Arjun unaanzia",
        "script": "X-Matrix ya kawaida ina sehemu nne zilizounganishwa. Kwanza, malengo ya mafanikio "
                  "makubwa, ya miaka mitatu hadi mitano. Pili, malengo ya mwaka, maendeleo ya mwaka huu. "
                  "Tatu, miradi ya uboreshaji, kazi inayobadilisha utendaji. Nne, KPI na malengo, ushahidi "
                  "kwamba inafanya kazi. Wenye jukumu wako kando, kwenye jedwali. Mpangilio hutofautiana, "
                  "kwa hiyo weka ufunguo. Mnyororo wa Arjun unaanzia ubora wa kiwango cha dunia hadi lengo "
                  "moja la ufaulu. Tuanze juu.",
    },
    {
        "key": "p04", "num": 4, "title": "Breakthrough Objectives",
        "points": [("A few big outcomes: 3 to 5", "Chagua matatu hadi matano"),
                   ("Result, horizon, today's baseline", "Taja matokeo"),
                   ("Check for goals that fight", "Na angalia malengo")],
        "example": "Arjun's outcome: cut customer returns by two thirds, while output grows.",
        "example_cue": "Arjun aliandika tokeo moja wazi",
        "script": "Malengo ya mafanikio makubwa yanataja matokeo machache makubwa, zaidi ya uboreshaji wa "
                  "kila siku. Chagua matatu hadi matano, si orodha ya matamanio. Taja matokeo, muda, na "
                  "hali ya msingi ya leo. Na angalia malengo yanayopingana, kama kasi dhidi ya usalama. "
                  "Arjun aliandika tokeo moja wazi. Punguza bidhaa zinazorudishwa theluthi mbili, "
                  "uzalishaji ukiongezeka. Ona ni tokeo, si shughuli. Unaweza kulipima. Basi unaligawaje "
                  "kwa mwaka huu?",
    },
    {
        "key": "p05", "num": 5, "title": "Annual Objectives",
        "points": [("Measurable results for this year", "Malengo ya mwaka yanageuza"),
                   ("Baseline, target, period, data source", "Fafanua msingi"),
                   ("Catchball: test feasibility together", "Kisha tumia catchball")],
        "example": "Year one: part of the returns drop, agreed after studying field failures.",
        "example_cue": "Kwa mwaka wa kwanza",
        "script": "Malengo ya mwaka yanageuza mwelekeo huo kuwa matokeo unayoweza kupima mwaka huu. Usigawe "
                  "tu asilimia za mviringo. Fafanua msingi, lengo, kipindi, na chanzo cha data. Orodha iwe "
                  "fupi. Kisha tumia catchball. Ni majadiliano ya kurudiana ambapo timu hupima kama lengo "
                  "linawezekana kweli. Kwa mwaka wa kwanza, Arjun analenga sehemu ya upunguzaji, si wote. "
                  "Timu zake zilikubali baada ya kuchunguza hitilafu za uwanjani. Basi miradi ipi "
                  "itakufikisha huko?",
    },
    {
        "key": "p06", "num": 6, "title": "Improvement Projects",
        "points": [("Problem, scope, owner, milestones, check", "Mradi mzuri una"),
                   ("More inspection rarely = breakthrough", "ukaguzi zaidi"),
                   ("Choose on evidence: impact vs effort", "Chagua miradi kwa ushahidi")],
        "example": "A barcode-to-BOM interlock blocks wrong components — success claimed only when tests and "
                   "defect data agree.",
        "example_cue": "Kwenye laini ya simu ya Arjun",
        "script": "Miradi ni mabadiliko yanayosogeza malengo ya mwaka. Mradi mzuri una tamko la tatizo, "
                  "wigo, mwenye jukumu, hatua muhimu, na njia ya kuhakiki matokeo. Kosa la kawaida: ukaguzi "
                  "zaidi mara chache huleta mafanikio makubwa. Chagua miradi kwa ushahidi, na pima athari "
                  "dhidi ya juhudi, gharama, na hatari. Kwenye laini ya simu ya Arjun, kufuli ya "
                  "barcode-kwa-BOM huzuia vipuri visivyo sahihi. Lakini anadai mafanikio tu majaribio na "
                  "data ya kasoro zikiafikiana. Utajuaje inafaa?",
    },
    {
        "key": "p07", "num": 7, "title": "Leading & Lagging KPIs",
        "points": [("Lagging: results already got", "Viashiria vya nyuma hupima"),
                   ("Leading: conditions that predict them", "Viashiria vya mbele hupima"),
                   ("Define denominator and data source", "Fafanua kigawanyo"),
                   ("Don't reward redefined numbers", "Na usituze kamwe")],
        "example": "On Arjun's line, 98% of units pass first time.",
        "example_cue": "Kwenye laini ya Arjun",
        "script": "Hiyo ni kazi ya KPI. Viashiria vya nyuma hupima matokeo yaliyopatikana: ufaulu wa mara "
                  "ya kwanza, bidhaa zilizorudishwa, na utoaji kwa wakati. Viashiria vya mbele hupima hali "
                  "zinazoyatabiri: ukaguzi, ukaguzi wa maandalizi, mafunzo. Vyote vinahitajika. Fafanua "
                  "kigawanyo na chanzo cha data cha kila kimoja. Na usituze kamwe namba iliyoboreka kwa "
                  "kubadili ufafanuzi wake tu. Kwenye laini ya Arjun, asilimia tisini na nane ya vipande "
                  "hupita mara ya kwanza. Kila mradi unaathiri kila namba kiasi gani?",
    },
    {
        "key": "p08", "num": 8, "title": "Correlation Strength",
        "points": [("Symbols show link strength", "Matrix hutumia alama"),
                   ("Agree the legend first", "kubalianeni ufunguo kwanza"),
                   ("Score the link, not importance", "Pima kiungo"),
                   ("Look for gaps and over-claims", "Kisha tafuta mapengo")],
        "example": "Arjun's fixture interlock strongly cuts wrong parts — and barely touches energy use.",
        "example_cue": "Kufuli ya fixture ya Arjun",
        "script": "Matrix hutumia alama kuonyesha nguvu ya kiungo kati ya vitu viwili. Mara nyingi duara "
                  "lililojazwa ni imara, na duara wazi ni wastani. Hakuna kanuni ya wote, kwa hiyo "
                  "kubalianeni ufunguo kwanza. Pima kiungo, si umuhimu wa kitu. Kisha tafuta mapengo. Lipo "
                  "lengo la mwaka lisilo na mradi? Kuna mradi unaodai kusaidia kila kitu? Kufuli ya fixture "
                  "ya Arjun inapunguza sana vipuri visivyo sahihi. Karibu haigusi matumizi ya nishati. Basi "
                  "nani anahakikisha inatokea?",
    },
    {
        "key": "p09", "num": 9, "title": "Ownership & Catchball",
        "points": [("One accountable owner each", "Mpe kila lengo"),
                   ("Name supporting teams", "Taja pia timu"),
                   ("RACI: responsible, accountable, consulted, informed", "Nani anatekeleza"),
                   ("Owner needs budget and authority", "Hakikisha mwenye jukumu")],
        "example": "Set-top box test automation: Engineering, Production, Quality and IT help — one project "
                   "leader stays accountable.",
        "example_cue": "Kwenye otomatiki ya majaribio",
        "script": "Malengo hushindwa umiliki usipokuwa wazi. Mpe kila lengo na mradi mwenye jukumu mmoja "
                  "anayewajibika. Taja pia timu zinazosaidia. Hilo ndilo wazo la RACI. Nani anatekeleza, "
                  "nani anawajibika, nani anashauriwa, na nani anajulishwa? Hakikisha mwenye jukumu ana "
                  "bajeti na mamlaka ya kuondoa vikwazo. Kwenye otomatiki ya majaribio ya ving'amuzi vya "
                  "Arjun, Uhandisi, Uzalishaji, Ubora, na IT husaidia. Lakini kiongozi mmoja anawajibika. "
                  "Ikikwama, unajua umuulize nani.",
    },
    {
        "key": "p10", "num": 10, "title": "Construction Workshop",
        "points": [("Gather evidence first", "Kabla ya warsha"),
                   ("Scope, baseline, objectives, outcomes", "Kubalianeni wigo"),
                   ("High-impact projects, each with a KPI", "Chagua miradi yenye athari kubwa"),
                   ("Score links, assign owners, set reviews", "Mwisho, pima viungo")],
        "example": "In Arjun's workshop, three departments linked projects to one delivery target.",
        "example_cue": "Katika warsha ya Arjun",
        "script": "Jenga matrix kutoka mkakati hadi kazi halisi. Kabla ya warsha, kusanya ushahidi kuhusu "
                  "wateja, utendaji, uwezo, na gharama. Kisha nenda hatua kwa hatua. Kubalianeni wigo na "
                  "msingi. Chagua malengo machache ya mafanikio makubwa. Fafanua matokeo ya mwaka huu. "
                  "Chagua miradi yenye athari kubwa, kila mmoja na KPI. Mwisho, pima viungo, teua wenye "
                  "jukumu, na weka ratiba ya mapitio. Katika warsha ya Arjun, idara tatu ziliunganisha "
                  "miradi na lengo moja la utoaji. Matrix yako kamili inaonekanaje?",
    },
    {
        "key": "p11", "num": 11, "title": "Worked Example",
        "points": [("Delivery 90% → 98%", "utoaji kwa wakati unapanda"),
                   ("First-pass yield → 99%", "Ufaulu wa mara ya kwanza unapanda"),
                   ("Changeover 50 → 20 minutes", "Muda wa kubadili unashuka"),
                   ("Planning, Quality, Engineering own one each", "Mipango inamiliki utoaji")],
        "example": "Projects: a readiness dashboard, a barcode interlock and a SMED pilot.",
        "example_cue": "Miradi ni dashibodi",
        "script": "Hii ni matrix kamili ya Arjun. Namba ni dhana za mafunzo. Mafanikio yake makubwa ni "
                  "utoaji wa uhakika, kuzuia kasoro, na uwezo unaobadilika. Mwaka huu, utoaji kwa wakati "
                  "unapanda kutoka asilimia tisini hadi tisini na nane. Ufaulu wa mara ya kwanza unapanda "
                  "hadi tisini na tisa. Muda wa kubadili unashuka kutoka dakika hamsini hadi ishirini. "
                  "Miradi ni dashibodi ya utayari, kufuli ya barcode, na majaribio ya SMED. Mipango "
                  "inamiliki utoaji, Ubora ufaulu, Uhandisi kubadili. Unaona kila mnyororo?",
    },
    {
        "key": "p12", "num": 12, "title": "Review Cadence — PDCA",
        "points": [("A living tool: Plan, Do, Check, Act", "Plan, Do, Check"),
                   ("Daily / weekly: exceptions, milestones", "Kila siku na kila wiki"),
                   ("Monthly: KPI trends and risks", "Kila mwezi, pitia"),
                   ("Quarterly: still supports strategy?", "Kila robo mwaka, uliza")],
        "example": "Yield stalled even after training — so Arjun checked whether the process control really "
                   "changed.",
        "example_cue": "Ufaulu ulikwama",
        "script": "X-Matrix ni zana hai, si bango. Ipitie kwa Plan, Do, Check, Act. Linganisha matokeo na "
                  "malengo, tafuta sababu za mapengo, na badilika. Kila siku na kila wiki, fuatilia "
                  "hitilafu na hatua muhimu. Kila mwezi, pitia mwenendo wa KPI na hatari. Kila robo mwaka, "
                  "uliza kama kila mradi bado unaunga mkono mkakati. Arjun alijifunza hili. Ufaulu ulikwama "
                  "hata baada ya mafunzo kumalizika. Kwa hiyo alikagua kama udhibiti wa mchakato "
                  "ulibadilika kweli. Ni mitego gani uepuke?",
    },
    {
        "key": "p13", "num": 13, "title": "Do's & Don'ts",
        "points": [("A few measurable outcomes, clear owners", "Kwa hiyo weka matokeo machache"),
                   ("Check causal links and resources", "Kagua viungo vya sababu"),
                   ("Not everything 'strongly linked'", "usiweke kila mradi"),
                   ("Finished project ≠ delivered benefit", "Mradi uliokamilika si faida")],
        "example": "One project was marked complete, yet complaints held steady.",
        "example_cue": "Mradi mmoja wa Arjun",
        "script": "Matrix hugeuka karatasi tupu haraka. Malengo mengi mno, maneno yasiyo wazi, na viungo "
                  "visivyokaguliwa husababisha hivyo. Kwa hiyo weka matokeo machache yanayopimika na wenye "
                  "jukumu wazi. Kagua viungo vya sababu na rasilimali. Lakini usiweke kila mradi kama "
                  "kiungo imara na kila KPI. Mradi uliokamilika si faida iliyopatikana. Na kamwe "
                  "usibadilishe msingi kimyakimya. Mradi mmoja wa Arjun uliitwa umekamilika, malalamiko "
                  "yakabaki palepale. Ungethibitishaje thamani halisi?",
    },
    {
        "key": "p14", "num": 14, "title": "Cost–Benefit Math",
        "points": [("On-time delivery = on time ÷ total due", "Utoaji kwa wakati ni"),
                   ("Relative drop = drop ÷ old rate", "Upunguzaji wa uwiano ni"),
                   ("Payback = investment ÷ monthly savings", "Muda wa kurudisha gharama ni")],
        "example": "Defects 2% → 1.2% sounds small — it's a 40% relative drop. The interlock pays back in 6 "
                   "months.",
        "example_cue": "Kasoro kushuka kutoka asilimia mbili",
        "script": "Faida zinahitaji fomula thabiti, au hazitaaminika. Utoaji kwa wakati ni mizigo ya wakati "
                  "gawanya jumla inayodaiwa. Upunguzaji wa uwiano ni kushuka gawanya kiwango cha zamani. "
                  "Muda wa kurudisha gharama ni uwekezaji gawanya akiba ya mwezi iliyohakikiwa. Mtego "
                  "mmoja. Kasoro kushuka kutoka asilimia mbili hadi moja nukta mbili inaonekana kidogo. "
                  "Kumbe ni kushuka kwa asilimia arobaini. Kufuli ya Arjun inajilipa kwa miezi sita. Basi "
                  "unaanzaje kesho?",
    },
    {
        "key": "p15", "num": 15, "title": "90-Day Roadmap",
        "points": [("Days 1–30: baselines, draft matrix", "Katika siku thelathini za kwanza"),
                   ("Days 31–60: catchball, projects, owners", "Thelathini zinazofuata"),
                   ("Days 61–90: check links, review, audit", "Katika thelathini za mwisho")],
        "example": "What outcome? Which target? Which project? Which KPI? Who owns the result?",
        "example_cue": "Tokeo gani ni muhimu",
        "script": "Anza na majaribio, jenga tabia ya mapitio kabla ya kusambaza. Katika siku thelathini za "
                  "kwanza, kusanya misingi na andaa rasimu ya matrix. Thelathini zinazofuata, endesha "
                  "catchball, idhinisha miradi, teua wenye jukumu. Katika thelathini za mwisho, kagua "
                  "viungo, pitia mapengo, kagua matokeo. Kisha uliza maswali matano. Tokeo gani ni muhimu? "
                  "Lengo gani linalisaidia? Mradi gani unabadilisha mchakato? KPI ipi inalithibitisha? Na "
                  "nani anamiliki tokeo?",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "flow", "items": [
        {"label": "Long-term objectives", "icon": "chartUp", "with": 1},
        {"label": "This year's goals", "icon": "calendar", "with": 1},
        {"label": "Improvement projects", "icon": "wrench", "with": 1},
        {"label": "Targets and owners", "icon": "person", "tone": "good", "with": 2}]},
    "p02": {"type": "icons", "items": [
        {"label": "Direction management", "icon": "sequence", "with": 0},
        {"label": "Strategy meets daily work", "icon": "calendar", "with": 1}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Dozens of local Kaizens", "sub": "Few helped delivery", "icon": "stack", "with": "example"},
            {"label": "A few resourced priorities", "sub": "Two-way, not top-down", "icon": "key", "with": 2}]}},
    "p03": {"type": "icons", "items": [
        {"label": "Breakthrough", "sub": "3–5 years", "icon": "chartUp", "with": 0},
        {"label": "Annual", "sub": "This year", "icon": "calendar", "with": 1},
        {"label": "Projects", "sub": "The work", "icon": "wrench", "with": 2},
        {"label": "KPIs & targets", "sub": "The proof", "icon": "check", "tone": "good", "with": 3}]},
    "p04": {"type": "icons", "items": [
        {"label": "3 to 5 big outcomes", "icon": "key", "with": 0},
        {"label": "Result, horizon, baseline", "icon": "clipboard", "with": 1},
        {"label": "Goals that fight", "sub": "Speed vs safety", "icon": "scale", "tone": "bad", "with": 2}],
        "then": {"type": "stat", "value": 2, "suffix": "/3", "icon": "chartDown", "label": "fewer customer returns",
                 "unit": "While output grows: a result, not an activity", "with": "example"}},
    "p05": {"type": "doc", "items": [
        {"label": "Annual objective · Year 1", "icon": "label", "with": 0},
        {"label": "Baseline · target · period", "icon": "clipboard", "with": 1},
        {"label": "Data source named", "icon": "search", "with": 1},
        {"label": "Catchball: is it feasible?", "icon": "sequence", "with": 2},
        {"label": "Agreed from field failures", "icon": "check", "with": "example"}]},
    "p06": {"type": "icons", "items": [
        {"label": "Problem, scope, owner", "icon": "clipboard", "with": 0},
        {"label": "More inspection", "sub": "Rarely a breakthrough", "icon": "search", "tone": "bad", "with": 1},
        {"label": "Impact vs effort", "icon": "scale", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Scan the part barcode", "icon": "barcode", "with": "example"},
            {"label": "Check against the BOM", "icon": "clipboard", "with": "example"},
            {"label": "Wrong part? Blocked", "icon": "lock", "tone": "good", "with": "example"}]}},
    "p07": {"type": "versus", "items": [
        {"label": "Lagging", "sub": "Yield, returns, delivery", "icon": "chartUp", "with": 0},
        {"label": "Leading", "sub": "Audits, setups, training", "icon": "search", "with": 1}],
        "then": {"type": "stat", "value": 98, "suffix": "%", "icon": "check", "label": "pass first time",
                 "unit": "First-pass yield on Arjun's line", "with": "example"}},
    "p08": {"type": "matrix", "prefix": "check", "cols": ["Wrong parts", "Yield", "Energy"],
            "note": "Score the link, not the importance", "items": [
        {"label": "Interlock", "cells": [3, 3, None], "with": "example"},
        {"label": "SMED pilot", "cells": [None, None, 3], "with": "example"}]},
    "p09": {"type": "icons", "items": [
        {"label": "Responsible", "icon": "wrench", "with": 2},
        {"label": "Accountable", "sub": "One owner", "icon": "person", "tone": "good", "with": 0},
        {"label": "Consulted", "icon": "search", "with": 2},
        {"label": "Informed", "icon": "clipboard", "with": 2}]},
    "p10": {"type": "steps", "items": [
        {"label": "Evidence", "with": 0}, {"label": "Scope, baseline", "with": 1},
        {"label": "Objectives", "with": 1}, {"label": "Projects + KPI", "with": 2},
        {"label": "Links, owners", "with": 3}, {"label": "Review rhythm", "with": 3}]},
    "p11": {"type": "compare", "before": {"label": "Today", "value": 90}, "after": {"label": "This year", "value": 98},
            "suffix": "%", "unit": "on-time delivery", "note": "Planning owns it", "with": 0,
            "then": {"type": "icons", "with": "example", "items": [
                {"label": "Readiness dashboard", "sub": "Delivery", "icon": "chartUp", "with": "example"},
                {"label": "Barcode interlock", "sub": "Yield to 99%", "icon": "barcode", "with": "example"},
                {"label": "SMED pilot", "sub": "Changeover 50 → 20 min", "icon": "clock", "with": "example"}]}},
    "p12": {"type": "timeline", "items": [
        {"label": "Exceptions, milestones", "sub": "Daily / weekly", "icon": "calendar", "with": 1},
        {"label": "KPI trends, risks", "sub": "Monthly", "icon": "chartUp", "with": 2},
        {"label": "Still on strategy?", "sub": "Quarterly", "icon": "search", "with": 3}]},
    "p13": {"type": "icons", "items": [
        {"label": "Few outcomes, clear owners", "icon": "person", "tone": "good", "with": 0},
        {"label": "Check links + resources", "icon": "check", "tone": "good", "with": 1},
        {"label": "Everything 'strong'", "icon": "cross", "tone": "bad", "with": 2},
        {"label": "Finished ≠ delivered", "icon": "warning", "tone": "bad", "with": 3}]},
    "p14": {"type": "compare", "before": {"label": "Before", "value": 2}, "after": {"label": "After", "value": 1.2},
            "decimals": 1, "suffix": "%", "unit": "defect rate", "note": "A 40% relative drop · 6-month payback", "with": "example"},
    "p15": {"type": "timeline", "items": [
        {"label": "Baselines, draft matrix", "sub": "Days 1–30", "icon": "clipboard", "with": 0},
        {"label": "Catchball, projects, owners", "sub": "31–60", "icon": "person", "with": 1},
        {"label": "Check links, review, audit", "sub": "61–90", "icon": "search", "with": 2}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "Which of these belongs in the KPIs / targets dimension, not the breakthrough objectives?",
        "options": ["Become world-class in product quality", "Raise first-pass yield to 99% this year", "Delight every customer"],
        "correct": 1,
        "explanation": "A target is measurable, with a number and a date. The others are directional objectives, "
                       "not measures.",
        "q_script": "Swali fupi. Kipi kati ya hivi ni cha KPI na malengo, badala ya malengo ya mafanikio "
                    "makubwa? Chukua sekunde chache.",
        "a_script": "Ongeza ufaulu wa mara ya kwanza hadi asilimia tisini na tisa mwaka huu. Lengo lina namba "
                    "na tarehe. Mengine mawili ni mielekeo, si vipimo.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "A plant's annual on-time delivery goal has no project linked to it. What should the team "
                    "do FIRST?",
        "options": ["Mark a strong link to the nearest project", "Find or launch a project that can move delivery — or rethink the goal",
                    "Leave it; the KPI will improve on its own"],
        "correct": 1,
        "explanation": "A goal with no supporting project is a gap. Close it with real work, or revise the goal; "
                       "never fill the box with a link that has no mechanism.",
        "q_script": "Moja zaidi, na hili ni la hali halisi. Lengo la mwaka la utoaji la kiwanda halina mradi "
                    "unaohusiana nalo. Timu ifanye nini kwanza? Fikiria.",
        "a_script": "Tafuta au anzisha mradi unaoweza kusogeza utoaji kweli, au fikiria upya lengo. Kuchora "
                    "kiungo bila utaratibu halisi huficha pengo tu.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
