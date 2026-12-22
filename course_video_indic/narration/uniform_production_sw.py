"""uniform_production in Swahili, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Swahili neural female voice (sw-KE-ZuriNeural).

  bash tools/build_hindi.sh uniform_production_sw --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "up_sw"
NAME = "uniform_production_sw"
LANG = "sw"
VOICE = "sw-KE-ZuriNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Swahili script for the voice. Longest first.
SPOKEN = {
    "Heijunka": "Heijunka",
    "Kanban": "Kanban",
    "Mura": "Mura",
    "Muri": "Muri",
    "Muda": "Muda",
    "TAKT": "takti",
    "EPEI": "ii pii ii ai",
    "SMED": "esmedi",
    "WIP": "dabliyuu ai pii",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Jumatatu, simu elfu tatu. Jumanne, karibu hakuna. Jumatano, benchi la majaribio "
    "limezidiwa na malipo ya saa za ziada yanapanda. Unalijua hili? Leo utajifunza uzalishaji "
    "sawia. Utaona jinsi ya kusawazisha kiasi na mchanganyiko, laini yako iende kwa kasi "
    "thabiti inayoweza kudumu. Tutamfuata Kavya, mpangaji wa uzalishaji katika kiwanda cha "
    "elektroniki, anapotuliza ratiba yenye misukosuko."
)
OUTRO_SCRIPT = (
    "Basi, mambo matatu ya kukumbuka. Sawazisha kiasi na mchanganyiko, kulingana na mahitaji "
    "halisi. Kagua vizuizi na ubadilishaji kabla ya kuamini mpangilio. Na fanya mpango "
    "uonekane, na kanuni wazi za mabadiliko. Zoezi lako wiki hii. Tafuta bidhaa moja "
    "unayotengeneza kwa kundi kubwa, na uchore mpangilio mdogo unaojirudia. Kazi nzuri "
    "kumaliza somo hili. Ijayo, utachora ramani ya mkondo mzima wa thamani."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "Uzalishaji sawia maana yake",
        "points": [("Leveling — Heijunka", "Uzalishaji sawia maana yake ni kusawazisha"),
                   ("Smooth volume and mix", "Unalainisha kiasi"),
                   ("A steady release pattern", "Oda zisizo na mpangilio"),
                   ("Match real demand, not equal amounts", "Lakini kusawazisha hakumaanishi")],
        "example": "Kavya's plant builds phones, boxes and audio devices — in small, repeating sequences, "
                   "not all phones first.",
        "example_cue": "Kiwanda cha Kavya",
        "script": "Wazo ni hili. Uzalishaji sawia maana yake ni kusawazisha. Lean inauita Heijunka. "
                  "Unalainisha kiasi na mchanganyiko wa unachotengeneza, kwa kipindi maalum. Oda zisizo na "
                  "mpangilio zinakuwa utoaji thabiti unaowezekana. Lakini kusawazisha hakumaanishi kiasi "
                  "sawa cha kila kitu. Ni kulinganisha mchanganyiko na kasi na mahitaji halisi. Kiwanda cha "
                  "Kavya kinatengeneza simu, ving'amuzi na vifaa vya sauti. Badala ya simu zote kwanza, "
                  "anapanga mifuatano midogo inayojirudia. Kwa nini ni muhimu?",
    },
    {
        "key": "p02", "num": 2, "title": "Why Leveling Matters",
        "points": [("Demand never arrives evenly", "Mahitaji karibu kamwe hayaji"),
                   ("Chasing spikes: overtime, stock, shaky quality", "Ukifukuzia kila mlipuko"),
                   ("Leveling smooths within a planning window", "Kusawazisha kunalainisha utoaji"),
                   ("You still need some buffer", "bado utahitaji akiba")],
        "example": "A big phone order landed on Monday. Kavya spread it across the week, as the delivery "
                   "date allowed.",
        "example_cue": "Wiki iliyopita, oda kubwa ya simu",
        "script": "Mahitaji karibu kamwe hayaji kwa usawa. Ukifukuzia kila mlipuko, unapata saa za ziada, "
                  "mirundo ya bidhaa, wasambazaji wanaobanwa, na ubora unaoyumba. Kusawazisha kunalainisha "
                  "utoaji ndani ya kipindi cha mpango kilichokubaliwa. Hakuondoi mabadiliko ya mahitaji, na "
                  "bado utahitaji akiba. Wiki iliyopita, oda kubwa ya simu ilifika Jumatatu. Kavya "
                  "hakuitengeneza yote siku ile. Aliigawa wiki nzima, kwa kuwa tarehe ya kufikisha "
                  "iliruhusu. Kazi isipolingana, nini huharibika?",
    },
    {
        "key": "p03", "num": 3, "title": "Mura, Muri & Muda",
        "points": [("Mura: unevenness", "Mura ni kutolingana"),
                   ("Muri: overburden", "Muri ni mzigo kupita kiasi"),
                   ("Muda: waste", "Muda ni upotevu")],
        "example": "Tester handles ~2,000 units a day; assembly released over 3,000 for test in one day — a "
                   "queue piled up.",
        "example_cue": "Kipima utendaji cha Kavya",
        "script": "Lean inataja matatizo matatu yanayohusiana. Mura ni kutolingana. Muri ni mzigo kupita "
                  "kiasi. Muda ni upotevu. Uhusiano ni huu. Utoaji usio sawa huleta vilele. Vilele "
                  "huwalemea watu na mashine. Mzigo huzaa kasoro, kusubiri, na bidhaa za ziada. Kipima "
                  "utendaji cha Kavya hupima vipande elfu mbili hivi kwa siku. Mwezi uliopita, uunganishaji "
                  "ulitoa zaidi ya elfu tatu kwa majaribio siku moja. Uunganishaji ulitimiza mpango, lakini "
                  "foleni ikajaa kipimani. Unaona mnyororo huo kwako?",
    },
    {
        "key": "p04", "num": 4, "title": "Volume Leveling",
        "points": [("Spread output across a horizon", "Kusawazisha kiasi hueneza"),
                   ("Net demand = demand + end stock − stock", "Kwanza, hesabu mahitaji halisi"),
                   ("Divide by production days", "Kisha gawa kwa siku za uzalishaji"),
                   ("Check materials, yield, uptime, staff", "Kagua kwanza malighafi")],
        "example": "30,000 units of net need over 5 days = a steady 6,000 good units a day.",
        "example_cue": "Hitaji halisi la Kavya",
        "script": "Anza na kiasi. Kusawazisha kiasi hueneza uzalishaji uliopangwa kwa kipindi kifaacho. "
                  "Kwanza, hesabu mahitaji halisi. Yaani mahitaji ya mteja, jumlisha akiba unayotaka "
                  "mwishoni, toa akiba inayotumika uliyo nayo. Kisha gawa kwa siku za uzalishaji zilizopo. "
                  "Hitaji halisi la Kavya wiki hii ni vipande elfu thelathini, kwa siku tano. Yaani vipande "
                  "vizuri elfu sita kwa siku. Lakini laini yako itaweza? Kagua kwanza malighafi, mavuno, "
                  "muda wa mashine, na watu.",
    },
    {
        "key": "p05", "num": 5, "title": "Mix Leveling",
        "points": [("Small repeating patterns that follow demand", "Kusawazisha mchanganyiko hurudia"),
                   ("Ratio from demand", "Huo ni uwiano wa tatu, mbili, moja"),
                   ("Check changeovers, fixtures, parts", "Kagua kwanza ubadilishaji")],
        "example": "3,000 phones, 2,000 boxes, 1,000 audio → 3 : 2 : 1 → Phone–Box–Phone–Audio–Box–Phone.",
        "example_cue": "Kavya anahitaji simu elfu tatu",
        "script": "Sasa mchanganyiko. Kusawazisha mchanganyiko hurudia bidhaa kwa mipangilio midogo kufuata "
                  "mahitaji, si kundi moja kubwa. Kavya anahitaji simu elfu tatu, ving'amuzi elfu mbili, na "
                  "vifaa vya sauti elfu moja. Huo ni uwiano wa tatu, mbili, moja. Mpangilio wa vipande sita "
                  "unaweza kuwa simu, king'amuzi, simu, sauti, king'amuzi, simu. Lakini tahadhari. "
                  "Mpangilio nadhifu karatasini si lazima utengenezeke. Kagua kwanza ubadilishaji, "
                  "vishikio, na vipuri. Uende kwa kasi gani?",
    },
    {
        "key": "p06", "num": 6, "title": "TAKT Time & Pitch",
        "points": [("TAKT: the pace the customer demands", "TAKT ni kasi"),
                   ("Net time ÷ good units required", "Gawa muda halisi uliopo"),
                   ("Pitch: time to release one batch", "Kipindi cha pakiti ni muda"),
                   ("Average TAKT ≠ every model keeps up", "TAKT ya wastani haithibitishi")],
        "example": "A unit every 4.2 seconds → a 100-unit pitch of 7 minutes.",
        "example_cue": "Zamu ya Kavya inahitaji",
        "script": "Hapo ndipo TAKT inaingia. TAKT ni kasi anayodai mteja wako. Gawa muda halisi uliopo kwa "
                  "vipande vizuri vinavyotakiwa. Kusawazisha hupanga utoaji kwa kasi hiyo. Kipindi cha "
                  "pakiti ni muda wa kutoa kundi moja, mara nyingi vipande mia moja. Zamu ya Kavya "
                  "inahitaji kipande kila sekunde nne nukta mbili. Pakiti ya mia moja inatoa kipindi cha "
                  "dakika saba. Makini. TAKT ya wastani haithibitishi kila modeli inaweza kwenda nayo. "
                  "Utaonyeshaje mpango kwa wafanyakazi?",
    },
    {
        "key": "p07", "num": 7, "title": "The Leveling Box",
        "points": [("A visual schedule", "Ni ratiba inayoonekana"),
                   ("Time slots across, products down", "Vipindi vya muda viko"),
                   ("Cards: what to release, how many", "Kadi katika kila kipindi"),
                   ("Misses and shortages visible", "Vipindi vilivyokosekana")],
        "example": "Every 30 minutes Kavya's board releases the next lot; kits are prepared in that order.",
        "example_cue": "Kila dakika thelathini",
        "script": "Kwa sanduku la kusawazisha. Ni ratiba inayoonekana. Vipindi vya muda viko safu wima, "
                  "bidhaa safu mlalo. Kadi katika kila kipindi zinaonyesha nini kitolewe, na ngapi. Kila "
                  "dakika thelathini, ubao wa Kavya hutoa kundi linalofuata. Vifurushi huandaliwa kwa "
                  "mpangilio huo, si kwa urahisi. Vipindi vilivyokosekana na upungufu huonekana haraka. "
                  "Jaribu hili kwako. Mfanyakazi anaona utoaji ujao, na nani wa kumpigia, bila kuuliza?",
    },
    {
        "key": "p08", "num": 8, "title": "EPEI & Changeover",
        "points": [("Small patterns = more changeovers", "Mipangilio midogo huleta"),
                   ("EPEI: every part every interval", "EPEI hupima"),
                   ("SMED: setup outside stopped time", "Ndiyo maana SMED ni muhimu")],
        "example": "6 daily changeovers: 20 → 8 minutes = 72 minutes back every day.",
        "example_cue": "Ubadilishaji sita wa Kavya",
        "script": "Mipangilio midogo huleta ubadilishaji mwingi. EPEI hupima mara ngapi unatengeneza kila "
                  "bidhaa. Yaani kila bidhaa kila kipindi. Kavya hutengeneza kila familia mara moja kwa "
                  "siku: EPEI ya siku moja. Mara mbili kwa zamu ni haraka, ila ubadilishaji ni maradufu. "
                  "Ndiyo maana SMED ni muhimu. Maandalizi hufanywa nje ya muda wa kusimama. Ubadilishaji "
                  "sita wa Kavya kwa siku ulishuka dakika ishirini hadi nane. Dakika sabini na mbili "
                  "zinarudi kila siku. Wewe hupoteza muda wapi?",
    },
    {
        "key": "p09", "num": 9, "title": "Bottlenecks & Mixed Models",
        "points": [("Leveling can't beat a capacity limit", "Kusawazisha hakushindi"),
                   ("Load stations from the actual mix", "Lazima upakie kila kituo"),
                   ("Don't block the slowest model", "Na akipanga modeli")],
        "example": "40% of units need a 12-second test = about 340 tests/hour vs one tester's ~300. Add a "
                   "second tester.",
        "example_cue": "Asilimia arobaini ya vipande",
        "script": "Huu ni ukweli mgumu. Kusawazisha hakushindi kikomo halisi cha uwezo. Lazima upakie kila "
                  "kituo kwa mchanganyiko halisi, si wastani. Kavya alikagua majaribio. Asilimia arobaini "
                  "ya vipande vinahitaji jaribio la sekunde kumi na mbili. Hayo ni majaribio mia tatu "
                  "arobaini hivi kwa saa. Kipima kimoja hutoa mia tatu hivi, kabla ya hasara. Basi "
                  "anahitaji kipima cha pili, mfuatano wowote. Na akipanga modeli ya polepole kwa kundi "
                  "moja refu, kipima kinazidiwa. Unaijua modeli yako ya polepole?",
    },
    {
        "key": "p10", "num": 10, "title": "Kanban & WIP Control",
        "points": [("Kanban: what to replenish, when", "Ishara za Kanban huambia"),
                   ("Standard containers, first-in, first-out lanes", "Makontena sanifu"),
                   ("WIP limits stop overproduction", "Vikomo vya WIP huzuia"),
                   ("Kitting matched to pitch and mix", "Panga vifurushi")],
        "example": "A set-top box kit was short — the team logged it and followed the approved reschedule "
                   "rule.",
        "example_cue": "Jumanne iliyopita",
        "script": "Ratiba sawia huhitaji malighafi thabiti. Ishara za Kanban huambia stoo nini kijazwe, na "
                  "lini. Makontena sanifu na njia za kwanza kuingia, kwanza kutoka huzuia laini kukauka. "
                  "Vikomo vya WIP huzuia hatua za awali kuzalisha mno. Panga vifurushi kwa kipindi cha "
                  "pakiti na mchanganyiko. Jumanne iliyopita, kifurushi cha king'amuzi kilipungua. Timu ya "
                  "Kavya haikubadili kipuri kimya. Waliandika, wakafuata kanuni rasmi ya kupanga upya. Timu "
                  "yako ingefanyaje?",
    },
    {
        "key": "p11", "num": 11, "title": "Handling Demand Changes",
        "points": [("A frozen near-term window", "unahitaji kipindi cha mpango"),
                   ("Floor rescheduling causes chaos", "Kupanga upya kila mara"),
                   ("Decide who approves changes", "Amua nani anaidhinisha")],
        "example": "500 audio devices wanted early: Kavya checked due dates, stock, parts and test capacity "
                   "first.",
        "example_cue": "Asubuhi moja, mteja",
        "script": "Mahitaji bado yatabadilika. Unahitaji kipindi cha mpango, na dirisha la karibu "
                  "lililogandishwa au kudhibitiwa vikali. Kupanga upya kila mara sakafuni huleta vurugu. "
                  "Amua nani anaidhinisha kubadili mfuatano, na kwa nini. Asubuhi moja, mteja aliomba vifaa "
                  "vya sauti mia tano mapema. Kavya hakuruka foleni tu. Alikagua kwanza tarehe za mwisho, "
                  "bidhaa tayari, vipuri, na uwezo wa majaribio. Kisha akabadili vipindi vya utoaji "
                  "vijavyo. Kwako, nani huidhinisha mabadiliko?",
    },
    {
        "key": "p12", "num": 12, "title": "Leveling KPIs",
        "points": [("Track output and stability together", "Fuatilia uzalishaji na uthabiti"),
                   ("Ufuasi wa ratiba", "Ufuasi wa ratiba unalinganisha"),
                   ("WIP days", "Siku za WIP zinaonyesha"),
                   ("Plus FPY, downtime, overtime", "Ongeza mavuno ya mara ya kwanza")],
        "example": "95% of scheduled units done. 12,000 units of WIP = 2 days of output.",
        "example_cue": "Laini ya Kavya ilimaliza",
        "script": "Utajuaje kusawazisha kunafaulu? Fuatilia uzalishaji na uthabiti pamoja. Ufuasi wa ratiba "
                  "unalinganisha ulichomaliza na ulichopanga. Laini ya Kavya ilimaliza asilimia tisini na "
                  "tano ya ratiba. Siku za WIP zinaonyesha kazi husubiri muda gani. WIP yake ya vipande "
                  "elfu kumi na mbili ni siku mbili za kazi. Ongeza mavuno ya mara ya kwanza, muda wa "
                  "kusimama, na saa za ziada. La sivyo ufuasi unapanda, ubora unashuka kimya. Timu yako "
                  "hukagua namba zipi kila siku?",
    },
    {
        "key": "p13", "num": 13, "title": "Case Study: Shared Line",
        "points": [("Mix 3 : 2 : 1, TAKT 4.2 s", "Mchanganyiko ni tatu"),
                   ("60-unit pattern: 30 · 20 · 10", "Anajaribu mpangilio wa vipande sitini"),
                   ("Check routing, tooling, test limits", "Lakini kwanza anakagua"),
                   ("Faster changeovers, no shortcuts", "Aliharakisha ubadilishaji")],
        "example": "One pattern about every four minutes in theory — but her setups were too slow for that "
                   "pace.",
        "example_cue": "Kinadharia, ni mpangilio mmoja",
        "script": "Tuunganishe yote, laini ya pamoja ya Kavya. Mchanganyiko ni tatu kwa mbili kwa moja. "
                  "TAKT ya wastani ni sekunde nne nukta mbili. Anajaribu mpangilio wa vipande sitini. Simu "
                  "thelathini, ving'amuzi ishirini, vifaa vya sauti kumi. Kinadharia, ni mpangilio mmoja "
                  "kila dakika nne hivi. Lakini kwanza anakagua njia, zana za pamoja na vikomo vya "
                  "majaribio vya kila bidhaa. Maandalizi hayakuendana na kasi hiyo. Alifanya nini? "
                  "Aliharakisha ubadilishaji, si njia za mkato hatari. Wewe je?",
    },
    {
        "key": "p14", "num": 14, "title": "Common Mistakes",
        "points": [("Kusawazisha kwa muda wa jumla", "Kusawazisha kwa muda wa jumla"),
                   ("Equal quantities for an unequal mix", "Kulazimisha kiasi sawa"),
                   ("More output than the line can make", "Kupanga uzalishaji mzuri zaidi"),
                   ("Skipping first-off checks to catch up", "usiruke ukaguzi wa kipande cha kwanza")],
        "example": "Firmware testers down while the board called for boxes: more WIP only moves the "
                   "bottleneck. Escalate.",
        "example_cue": "Siku moja, ubao wa Kavya",
        "script": "Mpango waweza kuonekana sawia karatasini, sakafuni kukiwa vurugu. Jihadhari na makosa "
                  "haya. Kusawazisha kwa muda wa jumla, ukipuuza mapumziko na hasara. Kulazimisha kiasi "
                  "sawa wakati mchanganyiko wa mteja si sawa. Kupanga uzalishaji mzuri zaidi ya uwezo "
                  "halisi wa laini. Siku moja, ubao wa Kavya uliita ving'amuzi, ila vipima vya programu "
                  "vilikuwa vibovu. Kazi zaidi ingehamisha kizuizi tu. Basi aliripoti juu, akasasisha "
                  "mpango. Na usiruke ukaguzi wa kipande cha kwanza ili kufidia.",
    },
    {
        "key": "p15", "num": 15, "title": "90-Day Roadmap",
        "points": [("One family, one horizon", "Anza kidogo"),
                   ("Days 1–30: demand, mix, TAKT, setups", "Siku thelathini za kwanza"),
                   ("Days 31–60: pilot board, kitting, changeovers", "Thelathini zijazo"),
                   ("Days 61–90: verify, standardize, expand", "Thelathini za mwisho")],
        "example": "Planning sets releases, Production builds, Engineering checks capacity, Quality protects "
                   "controls, Materials keeps kits ready.",
        "example_cue": "Mipango hupanga utoaji",
        "script": "Anza kidogo: familia moja ya bidhaa, kipindi kimoja cha mpango. Siku thelathini za "
                  "kwanza, chora mahitaji, mchanganyiko, TAKT, vizuizi, maandalizi. Thelathini zijazo, "
                  "jaribu ubao wa kusawazisha, mdundo wa vifurushi, ubadilishaji wa haraka. Thelathini za "
                  "mwisho, thibitisha mavuno, ufuasi, ufikishaji. Kisha weka viwango, panua. Kila mtu apewe "
                  "jukumu wazi. Mipango hupanga utoaji, Uzalishaji hutengeneza, Uhandisi hukagua uwezo. "
                  "Ubora hulinda udhibiti, Stoo huandaa vifurushi. Nani angeongoza jaribio?",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "versus", "items": [
        {"label": "All phones first", "sub": "Then boxes, then audio", "icon": "stack", "with": 1},
        {"label": "Small repeating sequences", "sub": "Matched to real demand", "icon": "sequence", "with": "example"}]},
    "p02": {"type": "icons", "items": [
        {"label": "Demand is uneven", "icon": "wave"}, {"label": "Chasing spikes", "sub": "Overtime, stock", "icon": "clock", "tone": "bad"},
        {"label": "Level the releases", "icon": "sequence"}, {"label": "Some buffer", "icon": "box"}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Build it all Monday", "sub": "Overtime, rushed test", "icon": "stack"},
            {"label": "Spread across the week", "sub": "Due date allowed it", "icon": "calendar"}]}},
    "p03": {"type": "flow", "items": [
        {"label": "Mura", "sub": "Uneven releases make peaks", "icon": "wave", "tone": "bad", "with": 0},
        {"label": "Muri", "sub": "Peaks overload people, machines", "icon": "weight", "tone": "bad", "with": 1},
        {"label": "Muda", "sub": "Defects, waiting, inventory", "icon": "trash", "tone": "bad", "with": 2}],
        "then": {"type": "bars", "label": "", "note": "A queue piles up at test", "unit": "units in one day", "with": "example", "items": [
            {"label": "Tester can do", "value": 2000, "tone": "good", "with": "example"},
            {"label": "Released", "value": 3200, "tone": "bad", "with": "example"}]}},
    "p04": {"type": "icons", "items": [
        {"label": "A sensible horizon", "icon": "calendar"}, {"label": "Net demand", "icon": "count"},
        {"label": "÷ production days", "icon": "sequence"}, {"label": "Check it can hold", "icon": "search"}],
        "then": {"type": "stat", "value": 6000, "icon": "chartUp", "label": "good units a day, every day",
                 "unit": "30,000 units of net need ÷ 5 days", "with": "example"}},
    "p05": {"type": "steps", "items": [
        {"label": "Phone", "sub": "P", "with": "example"}, {"label": "Box", "sub": "B", "with": "example"},
        {"label": "Phone", "sub": "P", "with": "example"}, {"label": "Audio", "sub": "A", "with": "example"},
        {"label": "Box", "sub": "B", "with": "example"}, {"label": "Phone", "sub": "P", "with": "example"}]},
    "p06": {"type": "icons", "items": [
        {"label": "TAKT", "sub": "The customer's pace", "icon": "clock", "with": 0},
        {"label": "Net time ÷ good units", "icon": "count", "with": 1},
        {"label": "Pitch", "sub": "Time to release one batch", "icon": "box", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "One unit every 4.2 s", "icon": "clock", "with": "example"},
            {"label": "× a 100-unit batch", "icon": "box", "with": "example"},
            {"label": "= a 7-minute pitch", "icon": "check", "tone": "good", "with": "example"}]}},
    "p07": {"type": "doc", "items": [
        {"label": "Leveling box · shared line", "icon": "calendar", "with": 0},
        {"label": "08:00  Phone · Box · Phone", "icon": "sequence", "with": 1},
        {"label": "08:30  Audio · Box · Phone", "icon": "sequence", "with": 1},
        {"label": "09:00  Next lot: kits ready", "icon": "box", "with": 2},
        {"label": "Missed slot? Visible at once", "icon": "warning", "with": 3}]},
    "p08": {"type": "icons", "items": [
        {"label": "More changeovers", "icon": "sequence", "with": 0},
        {"label": "EPEI", "sub": "Every part every interval", "icon": "calendar", "with": 1},
        {"label": "SMED", "sub": "Setup outside stopped time", "icon": "wrench", "with": 2}],
        "then": {"type": "compare", "before": {"label": "Before", "value": 20}, "after": {"label": "After SMED", "value": 8},
                 "suffix": " min", "unit": "per changeover, six a day", "note": "72 minutes back every day", "with": "example"}},
    "p09": {"type": "bars", "label": "One tester", "value": 300, "note": "short even before losses: add a second tester", "unit": "tests an hour (40% of units need a 12 s test)", "items": [
        {"label": "Tests needed", "value": 343, "tone": "bad", "with": "example"}]},
    "p10": {"type": "icons", "items": [
        {"label": "Kanban signals", "icon": "label"}, {"label": "FIFO lanes", "icon": "sequence"},
        {"label": "WIP limits", "icon": "stack"}, {"label": "Kitting to the pitch", "icon": "tray"}]},
    "p11": {"type": "icons", "items": [
        {"label": "A frozen window", "icon": "lock", "with": 0},
        {"label": "Floor rescheduling", "sub": "Causes chaos", "icon": "warning", "tone": "bad", "with": 1},
        {"label": "Who approves", "icon": "person", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "500 audio wanted early", "icon": "box", "with": "example"},
            {"label": "Check dates, stock, parts, test", "icon": "search", "with": "example"},
            {"label": "Then change the next slots", "icon": "sequence", "tone": "good", "with": "example"}]}},
    "p12": {"type": "icons", "items": [
        {"label": "Output + stability", "icon": "chartUp"}, {"label": "Schedule adherence", "icon": "check"},
        {"label": "WIP days", "icon": "clock"}, {"label": "FPY, downtime, overtime", "icon": "shield"}],
        "then": {"type": "stat", "value": 95, "suffix": "%", "icon": "check", "label": "of scheduled units completed",
                 "unit": "12,000 units of WIP = 2 days of output", "with": "example"}},
    "p13": {"type": "stat", "value": 4.2, "decimals": 1, "suffix": " s", "icon": "clock", "label": "average TAKT, mix 3 : 2 : 1",
            "unit": "phones : set-top boxes : audio", "with": 0,
            "then": {"type": "bars", "label": "", "note": "One pattern about every 4 minutes", "unit": "units in a 60-unit pattern", "with": 1, "items": [
                {"label": "Phones", "value": 30, "with": 1}, {"label": "Boxes", "value": 20, "with": 1},
                {"label": "Audio", "value": 10, "with": 1}]}},
    "p14": {"type": "icons", "items": [
        {"label": "Gross time", "icon": "clock", "tone": "bad"}, {"label": "Equal quantities", "icon": "scale", "tone": "bad"},
        {"label": "Over-planning", "icon": "stack", "tone": "bad"}, {"label": "Skipping first-off", "icon": "warning", "tone": "bad"}]},
    "p15": {"type": "timeline", "items": [
        {"label": "Demand, mix, TAKT, setups", "sub": "Days 1–30", "icon": "clipboard", "with": 1},
        {"label": "Pilot board, kitting, changeovers", "sub": "31–60", "icon": "calendar", "with": 2},
        {"label": "Verify, standardize, expand", "sub": "61–90", "icon": "chartUp", "with": 3}],
        "then": {"type": "icons", "with": "example", "items": [
            {"label": "Planning", "icon": "calendar", "with": "example"}, {"label": "Production", "icon": "wrench", "with": "example"},
            {"label": "Engineering", "icon": "gear", "with": "example"}, {"label": "Quality", "icon": "shield", "with": "example"},
            {"label": "Materials", "icon": "box", "with": "example"}]}},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p06",
        "question": "Kavya needs 3,000 phones, 2,000 boxes and 1,000 audio devices. Which sequence is "
                    "mix-leveled?",
        "options": ["All phones, then all boxes, then all audio", "Phone–Box–Phone–Audio–Box–Phone, repeated",
                    "One of each product, in turn"],
        "correct": 1,
        "explanation": "The repeating pattern follows the 3 : 2 : 1 demand ratio. Big batches create peaks; "
                       "equal quantities ignore the real mix.",
        "q_script": "Jaribio fupi. Kavya anahitaji simu elfu tatu, ving'amuzi elfu mbili, na vifaa vya sauti "
                    "elfu moja. Mfuatano upi umesawazishwa? Fikiri kidogo.",
        "a_script": "Mpangilio unaojirudia. Simu, king'amuzi, simu, sauti, king'amuzi, simu. Hufuata uwiano "
                    "wa mahitaji. Kiasi sawa hupuuza mchanganyiko.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "A customer suddenly wants 500 audio devices early. What should Kavya do FIRST?",
        "options": ["Insert them in the very next slot", "Check due dates, stock, parts and test capacity, then change the slots",
                    "Refuse — the schedule is frozen", "Add overtime and build them all today"],
        "correct": 1,
        "explanation": "Check the impact first, then change the next release slots using the agreed rules. "
                       "Jumping the queue blindly, or refusing outright, both cause trouble.",
        "q_script": "Moja zaidi, na hili ni hali halisi. Mteja ghafla anataka vifaa vya sauti mia tano "
                    "mapema. Kavya afanye nini kwanza? Fikiria kidogo.",
        "a_script": "Kagua athari kwanza. Tarehe za mwisho, bidhaa tayari, vipuri, na uwezo wa majaribio. "
                    "Kisha badili vipindi vya utoaji vijavyo, kwa kanuni zilizokubaliwa. Kuruka foleni ovyo, "
                    "au kukataa kabisa, huleta shida.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
