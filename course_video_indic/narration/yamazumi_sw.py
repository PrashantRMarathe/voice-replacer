"""yamazumi in Swahili, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Swahili neural female voice (sw-KE-ZuriNeural).

  bash tools/build_hindi.sh yamazumi_sw --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "yz_sw"
NAME = "yamazumi_sw"
LANG = "sw"
VOICE = "sw-KE-ZuriNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Swahili script for the voice. Longest first.
SPOKEN = {
    "Zero Defects": "ziro difekti",
    "Yamazumi": "Yamazumi",
    "Heijunka": "Heijunka",
    "Gemba": "Gemba",
    "TAKT": "takti",
    "ECRS": "ii sii aa esi",
    "SMED": "esmedi",
    "ESD": "ii esi dii",
    "SOP": "esi ou pii",
    "A": "ei",
    "B": "bii",
    "C": "sii",
    "D": "dii",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Kila mchana, seli ya ving'amuzi ya Meera inabaki nyuma. Waendeshaji watatu wanasubiri, "
    "mmoja amezama kwenye skrubu. Hakuna mvivu. Kazi imepangwa bila uwiano tu. Katika somo "
    "hili, utajifunza Yamazumi, chati rahisi inayoonyesha hasa kazi inapolundikana. Na utaona "
    "Meera akisawazisha laini yake kwa data halisi."
)
OUTRO_SCRIPT = (
    "Basi, mambo matatu ya kukumbuka. Pima kazi halisi, si hali bora. Irundike dhidi ya TAKT "
    "uone inapolundikana. Sawazisha upya kwa uangalifu, kamwe si kwa gharama ya usalama au "
    "ubora. Kazi yako wiki hii: pima muda wa kituo kimoja cha laini yako, na chora nguzo yake "
    "dhidi ya TAKT. Kazi nzuri kumaliza somo hili. Ijayo, utajifunza Zero Defects, somo la "
    "mwisho la kozi."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Yamazumi Is",
        "points": [("A stacked bar chart of work per station", "Ni chati ya nguzo"),
                   ("Japanese: 'piling up'", "Neno la Kijapani linamaanisha"),
                   ("Each bar: one operator's tasks", "Kila nguzo inarundika"),
                   ("Above the TAKT line = can't keep up", "Nguzo juu ya mstari")],
        "example": "Meera's set-top box cell: four operators, four stacked bars, one TAKT line.",
        "example_cue": "Hii ni seli ya Meera",
        "script": "Yamazumi ni nini? Ni chati ya nguzo za kazi kwa kila kituo. Neno la Kijapani "
                  "linamaanisha kurundika. Kila nguzo inarundika kazi za mwendeshaji mmoja, kwa sekunde. "
                  "Mstari mlalo unaonyesha TAKT, kasi anayohitaji mteja. Nguzo juu ya mstari huo haimudu "
                  "kasi. Inageuza tafiti za muda kuwa mazungumzo ya kusawazisha. Hii ni seli ya Meera, na "
                  "waendeshaji wanne. Unaona tatizo tayari?",
    },
    {
        "key": "p02", "num": 2, "title": "Purpose & Benefits",
        "points": [("Imbalance, waiting, overload at a glance", "Unaona kutolingana"),
                   ("Objective basis for staffing", "Inakupa msingi"),
                   ("Shows where cross-training helps", "Pia inaonyesha wapi"),
                   ("Never replaces engineering checks", "Lakini Yamazumi haichukui")],
        "example": "One operator waits while another fights a long screw-fastening job — moving one small "
                   "task could smooth the flow.",
        "example_cue": "Kwenye seli ya Meera",
        "script": "Kwa nini? Chati inaonyesha matatizo wazi. Unaona kutolingana, kusubiri na mzigo mzito "
                  "mara moja. Inakupa msingi halisi wa kupanga watu, si hisia. Pia inaonyesha wapi mafunzo "
                  "mtambuka yangesaidia. Kwenye seli ya Meera, mmoja anasubiri huku mwingine akihangaika "
                  "kufunga skrubu muda mrefu. Kuhamisha kazi moja ndogo kungelainisha mtiririko. Lakini "
                  "Yamazumi haichukui nafasi ya ukaguzi wa uhandisi. Kwanza, nyakati tatu muhimu.",
    },
    {
        "key": "p03", "num": 3, "title": "TAKT, Cycle & Work Content",
        "points": [("TAKT: net time ÷ good units needed", "Ni muda halisi uliopo"),
                   ("Cycle time: how often a unit leaves", "Muda wa mzunguko ni"),
                   ("Work content: sum of manual tasks", "Maudhui ya kazi ni"),
                   ("Keep machine time separate", "Tenganisha muda wa mashine")],
        "example": "420 net minutes ÷ 840 units = TAKT of 30 seconds. Station B needs 35.",
        "example_cue": "Meera ana dakika mia nne",
        "script": "Kwanza, muda wa TAKT. Ni muda halisi uliopo ukigawanywa kwa vipande vizuri vya mteja. "
                  "Muda wa mzunguko ni kasi halisi ya vipande kutoka kituoni. Maudhui ya kazi ni jumla ya "
                  "kazi za mkono kwa kipande. Tenganisha muda wa mashine. Meera ana dakika mia nne na "
                  "ishirini halisi. Mahitaji ni vipande mia nane na arobaini. Ni TAKT ya sekunde "
                  "thelathini. Kituo B kinahitaji thelathini na tano. Kinamudu peke yake?",
    },
    {
        "key": "p04", "num": 4, "title": "Chart Structure",
        "points": [("One bar per operator or station", "Unachora nguzo moja wima"),
                   ("Seconds up the side, TAKT line across", "Mhimili wima"),
                   ("Each block = a task, in order", "Kila sehemu ya rangi"),
                   ("Colors show task types, not scores", "Rangi zinaonyesha aina")],
        "example": "Station A stacks to 22 seconds; Station B reaches 35, well above the line.",
        "example_cue": "Kwenye chati ya Meera",
        "script": "Tujenge chati. Unachora nguzo moja wima kwa kila mwendeshaji au kituo. Mhimili wima "
                  "unaonyesha sekunde. Mstari mlalo unaonyesha TAKT. Kila sehemu ya rangi ni kazi, kwa "
                  "mpangilio wa kazi sanifu. Rangi zinaonyesha aina za kazi, si alama za utendaji. Weka "
                  "lebo kila nguzo na sampuli na zamu yake. Kwenye chati ya Meera, Kituo A kinafika sekunde "
                  "ishirini na mbili. Kituo B kinafika thelathini na tano, juu ya mstari. Namba hizi "
                  "zinatoka wapi?",
    },
    {
        "key": "p05", "num": 5, "title": "Reliable Time Study",
        "points": [("Define where each task starts and ends", "Fafanua kila kazi"),
                   ("Many cycles, across shifts", "Chunguza mizunguko mingi"),
                   ("Capture walking, stops, changeovers", "Rekodi kutembea"),
                   ("Separate machine from manual time", "Tenganisha muda wa mashine")],
        "example": "Firmware flashing runs while the operator fastens screws, so Meera times each element "
                   "separately.",
        "example_cue": "Kwenye seli ya Meera",
        "script": "Zinatoka kwa uchunguzi halisi Gemba. Chati yako ni nzuri kama data yake tu. Fafanua kila "
                  "kazi inapoanzia na kuishia. Chunguza mizunguko mingi, katika zamu tofauti, si ya kasi "
                  "zaidi tu. Rekodi kutembea, visimamo vidogo na ubadilishaji pia. Tenganisha muda wa "
                  "mashine na kazi ya mikono. Kwenye seli ya Meera, firmware inapakiwa huku mwendeshaji "
                  "akifunga skrubu. Hivyo anapima kila kipengele peke yake. Utapata aina gani za kazi?",
    },
    {
        "key": "p06", "num": 6, "title": "Classifying the Work",
        "points": [("Value-added: what the customer wants", "Kazi yenye thamani inabadilisha"),
                   ("Necessary non-value-added: checks, traceability", "Kazi ya lazima isiyo na thamani"),
                   ("Waste: searching, walking, waiting", "Upotevu ni kutafuta"),
                   ("ECRS — but keep quality & safety checks", "Hoji kila hatua")],
        "example": "Meera's operator walks 5 seconds to fetch screws. Point-of-use bins remove that waste.",
        "example_cue": "Mwendeshaji wa Meera anatembea",
        "script": "Utapata aina tatu za kazi. Kazi yenye thamani inabadilisha bidhaa kama mteja anavyotaka. "
                  "Kazi ya lazima isiyo na thamani ni ukaguzi unaohitajika na ufuatiliaji. Upotevu ni "
                  "kutafuta, kutembea na kusubiri. Hoji kila hatua kwa ECRS: ondoa, unganisha, panga upya, "
                  "rahisisha. Lakini kamwe usiondoe ukaguzi wa ubora au usalama unaohitajika. Mwendeshaji "
                  "wa Meera anatembea sekunde tano kuchukua skrubu. Mapipa kazini yanaondoa upotevu huo. "
                  "Sasa chora hali ya sasa.",
    },
    {
        "key": "p07", "num": 7, "title": "Building Current State",
        "points": [("Approved demand → TAKT", "Anza na mahitaji yaliyoidhinishwa"),
                   ("One bar per station, TAKT line drawn", "Jenga nguzo moja kwa kila kituo"),
                   ("Check the chart against reality", "Kisha tembea sakafuni"),
                   ("A short bar ≠ spare capacity", "nguzo fupi haithibitishi")],
        "example": "TAKT 30 s: A = 22, B = 35, C = 27, D = 20. B is 5 seconds over — the first priority.",
        "example_cue": "Hii ni hali ya sasa ya Meera",
        "script": "Anza na mahitaji yaliyoidhinishwa, hesabu TAKT. Jenga nguzo moja kwa kila kituo, rundika "
                  "kila kazi, na chora mstari wa TAKT. Kisha tembea sakafuni ulinganishe chati na uhalisia. "
                  "Hii ni hali ya sasa ya Meera. Kituo A ni sekunde ishirini na mbili, na B ni thelathini "
                  "na tano. C ni ishirini na saba, na D ni ishirini. Kituo B kimezidi TAKT kwa sekunde "
                  "tano. Ndicho kipaumbele chake. Kumbuka, nguzo fupi haithibitishi uwezo wa ziada.",
    },
    {
        "key": "p08", "num": 8, "title": "Line Balancing",
        "points": [("Move tasks or improve methods", "Kusawazisha ni kuhamisha"),
                   ("Not perfectly equal bars", "Lengo si nguzo zinazolingana"),
                   ("Respect layout, sequence, skills, checks", "Lazima uheshimu mpangilio"),
                   ("Try ECRS before adding people", "Jaribu ECRS")],
        "example": "A 5-second labeling task moves from B to D: B = 30, D = 25. Then pilot and re-measure.",
        "example_cue": "Meera anapata kazi ya lebo",
        "script": "Kusawazisha ni kuhamisha kazi zinazowezekana, au kuboresha njia, ili kila kituo kishike "
                  "kasi. Lengo si nguzo zinazolingana kabisa. Lazima uheshimu mpangilio, mfuatano, "
                  "vishikio, ujuzi na ukaguzi wa ubora. Jaribu ECRS kabla kuongeza watu. Meera anapata kazi "
                  "ya lebo ya sekunde tano isiyotegemea kazi nyingine za B. Anaihamishia Kituo D. B "
                  "inashuka hadi thelathini, D inapanda hadi ishirini na tano. Kisha anajaribu, anapima "
                  "tena.",
    },
    {
        "key": "p09", "num": 9, "title": "Manpower & Efficiency",
        "points": [("Manual work ÷ TAKT, round up", "Jumlisha kazi ya mikono"),
                   ("Balance efficiency: work vs capacity", "Ufanisi wa usawazishaji unalinganisha"),
                   ("A planning floor, not a promise", "Hiki ni kiwango cha chini"),
                   ("Prove output before cutting people", "Usipunguze waendeshaji")],
        "example": "104 seconds of work at a 30-second TAKT = 4 operators; efficiency about 87%.",
        "example_cue": "Seli ya Meera ina sekunde mia moja",
        "script": "Unahitaji watu wangapi? Jumlisha kazi ya mikono, gawanya kwa TAKT, pandisha juu. Seli ya "
                  "Meera ina sekunde mia moja na nne za kazi. Kwa TAKT ya thelathini, ni waendeshaji wanne. "
                  "Ufanisi wa usawazishaji unalinganisha kazi iliyopewa na uwezo wa watu. Wake ni karibu "
                  "asilimia themanini na saba. Hiki ni kiwango cha chini cha mpango, si ahadi. Usipunguze "
                  "waendeshaji kabla matokeo mazuri kuthibitika, kwa usalama na uthabiti.",
    },
    {
        "key": "p10", "num": 10, "title": "Bottlenecks & Machines",
        "points": [("Not every long bar is an operator bottleneck", "Si kila nguzo ndefu"),
                   ("Shared machines need their own check", "Mashine hufanya kazi"),
                   ("Split manual, automatic, loading, waiting", "Tenganisha muda wa mikono"),
                   ("Adjust for uptime, changeovers, yield", "Kisha rekebisha kwa muda")],
        "example": "Two audio testers: 160 units/hour on paper — about 140 good ones in reality.",
        "example_cue": "Angalia skrinini vipimaji viwili",
        "script": "Kosa la kawaida. Si kila nguzo ndefu ni kikwazo cha mwendeshaji. Mashine hufanya kazi "
                  "sambamba na watu, hivyo vifaa vya pamoja vinahitaji ukaguzi wa uwezo. Tenganisha muda wa "
                  "mikono, mzunguko otomatiki, kupakia na kusubiri. Kisha rekebisha kwa muda wa kazi, "
                  "ubadilishaji na mavuno ya kwanza. Angalia skrinini vipimaji viwili vya laini ya sauti. "
                  "Kinadharia, vinapima vipande mia moja na sitini kwa saa. Halisi ni karibu mia moja na "
                  "arobaini vilivyo vizuri. Ungelipanga hilo?",
    },
    {
        "key": "p11", "num": 11, "title": "Mixed-Model Lines",
        "points": [("One chart can hide trouble", "Chati moja inaweza kuficha"),
                   ("Model-specific bars, worst case", "Hivyo tumia nguzo za kila modeli"),
                   ("Flexible, qualified staff", "Panga watu stadi"),
                   ("Heijunka and SMED smooth the mix", "Na tumia Heijunka")],
        "example": "Averages 27 s across the mix, but 42 s on the audio model — a long batch piles up work "
                   "fast.",
        "example_cue": "Kituo kinaweza kuwa na wastani",
        "script": "Laini ikitengeneza modeli kadhaa je? Chati moja inaweza kuficha tatizo. Kituo kinaweza "
                  "kuwa na wastani wa sekunde ishirini na saba. Kwa modeli ya sauti, kinahitaji arobaini na "
                  "mbili. Kundi refu la modeli hiyo, na kazi inarundikana haraka. Hivyo tumia nguzo za kila "
                  "modeli, angalia hali mbaya zaidi. Panga watu stadi wanaobadilika. Na tumia Heijunka na "
                  "SMED kulainisha mchanganyiko. Utajuaje usawa mpya umefanikiwa?",
    },
    {
        "key": "p12", "num": 12, "title": "KPIs & Verification",
        "points": [("A balanced chart is a hypothesis", "Chati iliyosawazishwa ni dhana"),
                   ("Leading: standard-work adherence", "Fuatilia vipimo vya mbele"),
                   ("Lagging: good output, defects, UPPH", "Fuatilia vya nyuma"),
                   ("Check ergonomics with operators", "kagua ergonomia")],
        "example": "Plan attainment counts good units against the plan; first-pass yield counts units "
                   "passing first time.",
        "example_cue": "Ufikiaji wa mpango unahesabu",
        "script": "Chati iliyosawazishwa ni dhana tu. Unaithibitisha kwa matokeo. Fuatilia vipimo vya "
                  "mbele, kama kufuata kazi sanifu. Fuatilia vya nyuma, kama matokeo mazuri, kasoro na "
                  "vipande kwa saa ya mtu. Weka maana thabiti. Skrinini, vipimo viwili vinafanana ila maana "
                  "tofauti. Ufikiaji wa mpango unahesabu vipande vizuri dhidi ya mpango. Mavuno ya kwanza "
                  "yanahesabu vipande vinavyopita mara ya kwanza. Baada ya kila badiliko, kagua ergonomia "
                  "na waendeshaji wako.",
    },
    {
        "key": "p13", "num": 13, "title": "Case: Set-Top Box Cell",
        "points": [("Before: B capped output near 103/hour", "Kabla, Kituo B kilibana"),
                   ("After: B down to 30 seconds", "Baada ya jaribio"),
                   ("About 116 good/hour vs 120 theoretical", "Matokeo yalipanda"),
                   ("Done only after two stable weeks", "Alisema imekamilika")],
        "example": "Short of 120 is normal: uptime and yield always cost something.",
        "example_cue": "Ni kawaida",
        "script": "Tuone badiliko la Meera lilivyokwenda. Kabla, Kituo B kilibana seli karibu mia moja na "
                  "tatu kwa saa. Baada ya jaribio, Kituo B kilishuka hadi sekunde thelathini. Matokeo "
                  "yalipanda hadi karibu mia moja na kumi na sita vilivyo vizuri kwa saa. Ni pungufu ya mia "
                  "moja na ishirini ya kinadharia. Ni kawaida, kwa sababu muda wa kazi na mavuno hugharimu "
                  "kitu daima. Alisema imekamilika baada ya wiki mbili thabiti tu. Ungeangalia nini kisha?",
    },
    {
        "key": "p14", "num": 14, "title": "Do's & Don'ts",
        "points": [("Measure real work, keep data current", "Pima kazi halisi"),
                   ("Involve operators, Quality, Engineering", "Shirikisha waendeshaji"),
                   ("Protect safety, ESD, testing, traceability", "Linda usalama, ESD"),
                   ("No best-case times, no headcount cutting", "Usitumie nyakati bora")],
        "example": "Removing a barcode check looks like 6 seconds saved. It's not a balance — it's a "
                   "traceability risk.",
        "example_cue": "Kuondoa ukaguzi wa msimbopau",
        "script": "Sheria chache kali. Pima kazi halisi, na weka data yako ya sasa. Shirikisha waendeshaji, "
                  "Ubora na Uhandisi. Linda usalama, ESD, upimaji na ufuatiliaji. Usitumie nyakati bora za "
                  "mzunguko. Na usigeuze Yamazumi kuwa chombo cha kupunguza watu, la sivyo watu wataacha "
                  "kutoa data halisi. Huu ni mtego. Kuondoa ukaguzi wa msimbopau kunaonekana kuokoa sekunde "
                  "sita. Si usawazishaji. Ni hatari ya ufuatiliaji. Timu yako ingeuona?",
    },
    {
        "key": "p15", "num": 15, "title": "90-Day Roadmap",
        "points": [("Days 1–30: pilot line, time studies, baseline", "Siku thelathini za kwanza"),
                   ("Days 31–60: ECRS, rebalance, qualify", "Thelathini zijazo"),
                   ("Days 61–90: verify, update SOPs, expand", "Thelathini za mwisho"),
                   ("Keep charts current", "Kisha sasisha chati")],
        "example": "An out-of-date chart is worse than no chart at all.",
        "example_cue": "Chati ya zamani",
        "script": "Tayari? Huu ni mpango wa siku tisini. Siku thelathini za kwanza, chagua laini moja ya "
                  "jaribio, kusanya mahitaji na tafiti za muda, jenga chati za msingi. Thelathini zijazo, "
                  "fanya warsha za ECRS, sawazisha upya na thibitisha waendeshaji. Thelathini za mwisho, "
                  "hakiki mavuno na matokeo, sasisha SOP, panua kwa laini kama hizo. Kisha sasisha chati "
                  "kila mahitaji, mchanganyiko au watu wakibadilika. Chati ya zamani ni mbaya kuliko kukosa "
                  "chati.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson). Station bars use the
# current state from p07 (TAKT 30 s).
CURRENT = [("A", 22, None), ("B", 35, "bad"), ("C", 27, None), ("D", 20, None)]


def takt_bars(stations, note, unit, with_="example"):
    return {"type": "bars", "label": "TAKT", "value": 30, "suffix": " s", "note": note, "unit": unit,
            "with": with_, "items": [{"label": f"kituo {s}", "value": v, "tone": t, "with": with_}
                                     for s, v, t in stations]}


VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "-", "icon": "stack", "with": 0},
        {"label": "-", "icon": "box", "with": 1},
        {"label": "-", "icon": "person", "with": 2},
        {"label": "TAKT", "icon": "warning", "tone": "bad", "with": 3}],
        "then": takt_bars(CURRENT, "B", "-")},
    "p02": {"type": "icons", "items": [
        {"label": "-", "icon": "search", "with": 0},
        {"label": "-", "icon": "person", "with": 1},
        {"label": "-", "icon": "sequence", "with": 2},
        {"label": "-", "icon": "wrench", "tone": "bad", "with": 3}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "-", "sub": "-", "icon": "screw", "with": "example"},
            {"label": "-", "sub": "-", "icon": "sequence", "with": "example"}]}},
    "p03": {"type": "icons", "items": [
        {"label": "TAKT", "sub": "-", "icon": "clock", "with": 0},
        {"label": "-", "sub": "-", "icon": "sequence", "with": 1},
        {"label": "-", "sub": "-", "icon": "hand", "with": 2},
        {"label": "-", "sub": "-", "icon": "gear", "with": 3}],
        "then": {"type": "stat", "value": 30, "suffix": " s", "icon": "clock", "label": "TAKT",
                 "unit": "420 840", "with": "example"}},
    "p04": takt_bars([("A", 22, None), ("B", 35, "bad")], "B",
                     "TAKT", with_=0),
    "p05": {"type": "flow", "items": [
        {"label": "-", "icon": "pin", "with": 0},
        {"label": "-", "icon": "clock", "with": 1},
        {"label": "-", "icon": "walk", "with": 2},
        {"label": "-", "icon": "gear", "tone": "good", "with": 3}]},
    "p06": {"type": "icons", "items": [
        {"label": "-", "icon": "check", "tone": "good", "with": 0},
        {"label": "-", "icon": "shield", "with": 1},
        {"label": "-", "icon": "cross", "tone": "bad", "with": 2},
        {"label": "ECRS", "icon": "wrench", "with": 3}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "s 5", "sub": "-", "icon": "walk", "with": "example"},
            {"label": "-", "sub": "-", "icon": "tray", "with": "example"}]}},
    "p07": takt_bars(CURRENT, "B s 5", "-"),
    "p08": {"type": "icons", "items": [
        {"label": "-", "icon": "sequence", "with": 0},
        {"label": "-", "icon": "scale", "with": 1},
        {"label": "-", "icon": "clipboard", "with": 2},
        {"label": "ECRS", "icon": "person", "with": 3}],
        "then": takt_bars([("A", 22, None), ("B", 30, "good"), ("C", 27, None), ("D", 25, None)],
                          "s B D 5", "-")},
    "p09": {"type": "stat", "value": 4, "suffix": "-", "icon": "person", "label": "s s TAKT 104 30",
            "unit": "87", "with": "example"},
    "p10": {"type": "icons", "items": [
        {"label": "-", "icon": "person", "with": 0},
        {"label": "-", "icon": "gear", "with": 1},
        {"label": "-", "icon": "clock", "with": 2},
        {"label": "-", "icon": "chartDown", "with": 3}],
        "then": {"type": "compare", "before": {"label": "-", "value": 160}, "after": {"label": "-", "value": 140},
                 "unit": "-", "note": "-", "with": "example"}},
    "p11": {"type": "bars", "label": "TAKT", "value": 30, "suffix": " s", "note": "-",
            "unit": "-", "with": "example", "items": [
        {"label": "-", "value": 27, "with": "example"},
        {"label": "-", "value": 42, "tone": "bad", "with": "example"}]},
    "p12": {"type": "icons", "items": [
        {"label": "-", "icon": "test", "with": 0},
        {"label": "-", "icon": "clipboard", "with": 1},
        {"label": "UPPH", "icon": "chartUp", "with": 2},
        {"label": "-", "icon": "person", "with": 3}]},
    "p13": {"type": "compare", "before": {"label": "-", "value": 103}, "after": {"label": "-", "value": 116},
            "unit": "120", "note": "-", "with": 2},
    "p14": {"type": "icons", "items": [
        {"label": "-", "icon": "clock", "tone": "good", "with": 0},
        {"label": "-", "icon": "person", "tone": "good", "with": 1},
        {"label": "ESD", "icon": "shield", "tone": "good", "with": 2},
        {"label": "-", "icon": "cross", "tone": "bad", "with": 3}]},
    "p15": {"type": "timeline", "items": [
        {"label": "-", "sub": "1 30", "icon": "clock", "with": 0},
        {"label": "ECRS", "sub": "31–60", "icon": "sequence", "with": 1},
        {"label": "SOP", "sub": "61–90", "icon": "chartUp", "with": 2}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "Station 4 runs 33 s against a 30-second TAKT; Station 1 runs 22 s. What should you try "
                    "first?",
        "options": ["Ask station 4's operator to work faster",
                    "Move a feasible task from station 4 to station 1, or improve its method, then pilot and "
                    "re-measure",
                    "Remove a quality check at station 4",
                    "Change the TAKT to 33 seconds"],
        "correct": 1,
        "explanation": "Balancing moves feasible work or improves the method. Pushing people, dropping checks or "
                       "redefining TAKT hides the problem instead of fixing it.",
        "q_script": "Swali la haraka, kwa mfano. Kituo cha nne ni sekunde thelathini na tatu dhidi ya TAKT ya "
                    "thelathini. Kituo cha kwanza ni ishirini na mbili. Ujaribu nini kwanza? Fikiria kidogo.",
        "a_script": "Tafuta kazi inayowezekana kuhamisha toka kituo cha nne hadi cha kwanza, au boresha njia "
                    "yake. Kisha jaribu, pima tena. Kusukuma watu au kuruka ukaguzi si kusawazisha.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "420 net minutes serve demand of 840 good units. What is the TAKT time?",
        "options": ["20 seconds per unit",
                    "30 seconds per unit",
                    "2 seconds per unit",
                    "60 seconds per unit"],
        "correct": 1,
        "explanation": "TAKT = net time ÷ demand = 420 × 60 ÷ 840 = 30 seconds per unit.",
        "q_script": "Jingine. Laini yako ina dakika mia nne na ishirini halisi. Mahitaji ni vipande vizuri "
                    "mia nane na arobaini. Muda wako wa TAKT ni upi? Fikiria.",
        "a_script": "Sekunde thelathini kwa kipande. Geuza dakika kuwa sekunde, kisha gawanya kwa mahitaji.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
