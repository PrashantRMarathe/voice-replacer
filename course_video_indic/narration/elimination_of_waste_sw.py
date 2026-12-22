"""elimination_of_waste in Swahili, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Swahili neural female voice (sw-KE-ZuriNeural).

  bash tools/build_hindi.sh elimination_of_waste_sw --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "ew_sw"
NAME = "elimination_of_waste_sw"
LANG = "sw"
VOICE = "sw-KE-ZuriNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Swahili script for the voice. Longest first.
SPOKEN = {
    "Elimination of Waste": "elimineshon ov weisti",
    "TIMWOODS": "tim wudsi",
    "Pareto": "Pareto",
    "Gemba": "Gemba",
    "Muda": "Muda",
    "ECRS": "ii sii aa esi",
    "FMEA": "efu emu ii ei",
    "SOP": "esi ou pii",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Kila mwezi, spika elfu moja mia tano zilirudi kurekebishwa. Kila moja iligharimu rupia "
    "arobaini na mbili. Hakuna aliyewahi kujumlisha. Unalijua hili? Katika somo hili, "
    "utajifunza Elimination of Waste. Utaona jinsi ya kuona kazi ambayo mteja hatailipia, "
    "kuondoa chanzo chake, na kuthibitisha faida. Tutamfuata Deepak, meneja wa uzalishaji "
    "kwenye laini ya spika."
)
OUTRO_SCRIPT = (
    "Basi, mambo matatu ya kukumbuka. Upotevu ni chochote ambacho mteja hangekilipia, lakini "
    "kamwe si ukaguzi wako wa usalama au ubora. Upate kwa ukweli Gemba, si maoni. Na ondoa "
    "chanzo, kisha thibitisha faida na uidumishe. Hii ndiyo kazi yako wiki hii. Tembea laini "
    "yako kwa dakika thelathini, na andika aina tatu za upotevu kama ukweli. Kazi nzuri "
    "kumaliza somo hili. Ijayo, utajifunza FMEA, failure mode and effects analysis."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Waste Really Is",
        "points": [("Uses resources, adds no customer value", "Upotevu ni shughuli yoyote"),
                   ("Not one-time cost cutting", "si kampeni ya mara moja"),
                   ("Remove the cause, prevent it returning", "unaondoa chanzo chake halisi")],
        "example": "Deepak's line: 1,500 soundbars reworked every month.",
        "example_cue": "Kwenye laini ya Deepak",
        "script": "Tuanze na maana. Upotevu ni shughuli yoyote inayotumia muda, nafasi, malighafi au "
                  "juhudi, bila kuongeza thamani kwa mteja wako. Kuuondoa si kampeni ya mara moja ya "
                  "kupunguza gharama. Unaupata upotevu, unaondoa chanzo chake halisi, na unauzuia kurudi. "
                  "Kwenye laini ya Deepak, spika elfu moja mia tano zilirekebishwa kila mwezi. Basi "
                  "unaamuaje kipi ni thamani, na kipi ni upotevu?",
    },
    {
        "key": "p02", "num": 2, "title": "The Value Test",
        "points": [("Changes the product", "Inabadilisha bidhaa"),
                   ("The customer would pay for it", "Mteja angelipia"),
                   ("Done right, the first time", "inafanywa sawa"),
                   ("Else: necessary, or pure waste", "Kila kitu kingine")],
        "example": "Fitting the speaker: value. Re-fitting it after a rattle: pure waste.",
        "example_cue": "Kufunga spika",
        "script": "Tumia kipimo rahisi cha thamani. Shughuli inaongeza thamani tu mambo matatu yakiwa "
                  "kweli. Inabadilisha bidhaa. Mteja angelipia badiliko hilo. Na inafanywa sawa, mara ya "
                  "kwanza. Kila kitu kingine ni cha lazima, kama ukaguzi wa kisheria, au upotevu mtupu. "
                  "Kufunga spika ni thamani. Kuifunga upya baada ya mtikisiko ni upotevu mtupu. Siku yako "
                  "kiasi gani inapita kipimo hiki?",
    },
    {
        "key": "p03", "num": 3, "title": "Why It Matters",
        "points": [("Faster flow, shorter lead time", "kazi inatiririka haraka"),
                   ("Fewer defects and less rework", "Kasoro chache"),
                   ("Capacity released, no new spend", "Unaachilia watu"),
                   ("Ideas from the people doing the work", "watu wako wanatumia")],
        "example": "Deepak's target: free capacity for a new model, without adding a shift.",
        "example_cue": "Deepak alihitaji",
        "script": "Kwa nini ujisumbue? Kwa sababu upotevu unaficha uwezo wako. Uondoe, na kazi inatiririka "
                  "haraka, hivyo muda wa kusubiri unapungua. Kasoro chache ni marekebisho na marejesho "
                  "machache. Unaachilia watu, mashine, nafasi na pesa, bila uwekezaji mpya. Na watu wako "
                  "wanatumia mawazo yao. Deepak alihitaji nafasi kwa modeli mpya ya spika, bila zamu ya "
                  "ziada. Uwezo wako wa ziada ungetoka wapi?",
    },
    {
        "key": "p04", "num": 4, "title": "Three Guardrails",
        "points": [("Safety and quality checks aren't waste", "Usiite ukaguzi wa usalama"),
                   ("Don't push waste onto someone else", "Usisukume upotevu"),
                   ("People are never the waste", "watu si upotevu kamwe")],
        "example": "The final audio test stays. It protects the customer.",
        "example_cue": "Kwenye laini ya Deepak",
        "script": "Kabla ya kukata, kanuni tatu za ulinzi. Usiite ukaguzi wa usalama au ubora upotevu, "
                  "isipokuwa tathmini ya hatari iidhinishe. Usisukume upotevu kwa zamu nyingine, msambazaji "
                  "au mteja wako. Kuuhamisha si kuuondoa. Na watu si upotevu kamwe. Ujuzi usiotumika ndio "
                  "upotevu. Kwenye laini ya Deepak, jaribio la mwisho la sauti linabaki. Linamlinda kila "
                  "mteja. Basi unatafuta upotevu upi?",
    },
    {
        "key": "p05", "num": 5, "title": "The Eight Wastes",
        "points": [("Transport, inventory, motion, waiting", "Usafirishaji, hesabu ya bidhaa"),
                   ("Overproduction, overprocessing", "kuzalisha kupita kiasi"),
                   ("Defects, unused skills", "kasoro na ujuzi usiotumika")],
        "example": "Remember them as TIMWOODS.",
        "example_cue": "Zikumbuke kama TIMWOODS",
        "script": "Lean inagawa upotevu katika aina nane. Utazikuta tena katika somo la Muda. Usafirishaji, "
                  "hesabu ya bidhaa, mwendo na kusubiri. Kisha kuzalisha kupita kiasi, na kuchakata kupita "
                  "kiasi, yaani kufanya zaidi ya mteja anavyohitaji. Mwisho, kasoro na ujuzi usiotumika. "
                  "Zikumbuke kama TIMWOODS. Kila moja imejificha kwenye kila laini, hata yako. Ujuzi halisi "
                  "si kuzitaja. Ni kuziona kwenye laini yako. Basi unaangaliaje?",
    },
    {
        "key": "p06", "num": 6, "title": "The Waste Walk",
        "points": [("Go to the gemba during normal work", "Nenda Gemba"),
                   ("Record facts, never blame", "Andika ukweli"),
                   ("Where, what, how long, how often", "Andika ilitokea wapi")],
        "example": "Fact: “Four operators waited 12 minutes for missing grilles.” Opinion: “Stores is always "
                   "late.”",
        "example_cue": "Linganisha haya mawili",
        "script": "Fanya matembezi ya upotevu. Nenda Gemba wakati wa uzalishaji wa kawaida, si wakati wa "
                  "ziara. Andika ukweli, na usimlaumu mtu kamwe. Andika ilitokea wapi, bidhaa gani, kwa "
                  "muda gani na mara ngapi. Tazama watu, vipuri na makaratasi. Linganisha haya mawili. "
                  "Waendeshaji wanne walisubiri dakika kumi na mbili grili zilizokosekana. Au, stoo "
                  "huchelewa kila mara. La kwanza tu linakuambia wapi pa kuangalia, na ukubwa wake. Lipi "
                  "unaweza kurekebisha kweli?",
    },
    {
        "key": "p07", "num": 7, "title": "What Deepak Found",
        "points": [("Waiting for late kits", "Waendeshaji walisubiri"),
                   ("Reaching and walking for tools", "Walinyoosha mikono na kutembea"),
                   ("A duplicate barcode scan", "barcode ileile"),
                   ("Rework: buzzing soundbars", "kubwa zaidi")],
        "example": "Rework was the biggest: 1,500 buzzing soundbars a month.",
        "example_cue": "kubwa zaidi",
        "script": "Ndani ya saa moja, timu ya Deepak ilijaza ukurasa. Waendeshaji walisubiri vifaa "
                  "vilivyochelewa. Walinyoosha mikono na kutembea kutafuta bisibisi kila mzunguko. Upakiaji "
                  "ulisoma barcode ileile mara mbili, kwenye mifumo miwili. Lakini kubwa zaidi ilikuwa "
                  "marekebisho. Spika elfu moja mia tano kwa mwezi zilishindwa jaribio la mvumo, zikarudi "
                  "benchi la ukarabati. Unapimaje muda ulio thamani kweli?",
    },
    {
        "key": "p08", "num": 8, "title": "Measure the Flow",
        "points": [("Flow efficiency = value time ÷ lead time", "Ufanisi wa mtiririko ni"),
                   ("18 min of value in 240 min", "Dakika kumi na nane"),
                   ("Only 7.5% of the time adds value", "saba na nusu")],
        "example": "A soundbar spends 4 hours in the plant. Only 18 minutes change it.",
        "example_cue": "Spika inakaa saa nne",
        "script": "Weka namba. Ufanisi wa mtiririko ni muda wa thamani, ukigawanywa kwa muda wote wa "
                  "kusubiri. Spika inakaa saa nne ndani ya kiwanda cha Deepak. Dakika kumi na nane tu ndizo "
                  "zinaibadilisha. Huo ni ufanisi wa mtiririko wa asilimia saba na nusu. Kingine chote ni "
                  "kusubiri, kuhamisha, kukagua au kurekebisha. Usiogope. Hiyo ni kawaida mwanzoni. Lakini "
                  "upotevu upi ushambulie kwanza?",
    },
    {
        "key": "p09", "num": 9, "title": "Find the Root Cause",
        "points": [("Pareto: pick the biggest loss", "Tumia Pareto"),
                   ("Ask why, with evidence", "Kisha uliza kwa nini"),
                   ("Fix the cause, not the symptom", "Rekebisha chanzo")],
        "example": "Root cause: no fixed route for the speaker wire, so it touched the cone.",
        "example_cue": "Waya haukuwa na njia",
        "script": "Tumia Pareto, na chagua hasara kubwa zaidi kwanza. Kwa Deepak, ilikuwa marekebisho. "
                  "Kisha uliza kwa nini, kwa ushahidi. Kwa nini spika zilivuma? Waya wa spika uligusa koni. "
                  "Kwa nini? Waya haukuwa na njia maalum, hivyo kila mwendeshaji aliuweka tofauti. Hicho ni "
                  "chanzo cha mchakato, si mtu mzembe. Rekebisha chanzo, si dalili. Basi ungechagua hatua "
                  "gani?",
    },
    {
        "key": "p10", "num": 10, "title": "Countermeasures: ECRS",
        "points": [("Eliminate the unnecessary", "Ondoa kisichohitajika"),
                   ("Combine tasks or checks", "Unganisha kazi"),
                   ("Rearrange sequence or layout", "Panga upya"),
                   ("Simplify what's left", "Rahisisha")],
        "example": "A wire-routing clip, kit carts at the line, one scan instead of two.",
        "example_cue": "Timu ya Deepak ilichagua",
        "script": "Fikiria ECRS. Ondoa kisichohitajika. Unganisha kazi au ukaguzi unaoendana. Panga upya "
                  "mfuatano au mpangilio. Rahisisha kilichobaki, na kifanye kionekane. Timu ya Deepak "
                  "ilichagua mabadiliko matatu. Klipu ndogo inayopitisha waya wa spika njia moja tu. Toroli "
                  "za vifaa zinazoletwa kwenye laini kila saa. Na kusoma mara moja kwenye upakiaji badala "
                  "ya mara mbili. Kila moja ni herufi ipi ya ECRS?",
    },
    {
        "key": "p11", "num": 11, "title": "The Cost of Defects",
        "points": [("Internal: scrap, rework, retest", "Kushindwa ndani"),
                   ("External: returns, warranty, freight", "Kushindwa nje"),
                   ("Every repair hides more waste", "kila ukarabati")],
        "example": "Rework: ₹42 per soundbar, 1,500 a month.",
        "example_cue": "Kila marekebisho",
        "script": "Kasoro ndio upotevu ghali zaidi. Kushindwa ndani ni chakavu, marekebisho, kupima upya na "
                  "laini kusimama. Kushindwa nje ni marejesho, madai ya dhamana na usafiri wa dharura. Na "
                  "kila ukarabati huficha upotevu zaidi: kubeba, kusubiri, makaratasi. Spika iliyovuma "
                  "ilifunguliwa, waya ukapangwa upya, ikapimwa na kuandikwa tena. Kila marekebisho kwenye "
                  "laini ya Deepak yaligharimu rupia arobaini na mbili. Kwa elfu moja mia tano kwa mwezi, "
                  "iliongezeka haraka. Basi klipu ilifanya kazi?",
    },
    {
        "key": "p12", "num": 12, "title": "The Results",
        "points": [("Rework: 1,500 down to 300 a month", "Marekebisho yalishuka"),
                   ("First pass yield up to 99%", "Mavuno ya mara ya kwanza"),
                   ("Reaching for tools: 22 s down to 13 s", "kunyoosha mkono kwa zana")],
        "example": "Same people, same shift. Room for the new model.",
        "example_cue": "Watu walewale",
        "script": "Ndiyo, baada ya jaribio la wiki nne. Marekebisho yalishuka kutoka elfu moja mia tano "
                  "hadi mia tatu kwa mwezi. Mavuno ya mara ya kwanza yalifika asilimia tisini na tisa. "
                  "Toroli na zana zikiwa karibu, kunyoosha mkono kwa zana kulishuka kutoka sekunde ishirini "
                  "na mbili hadi kumi na tatu kwa mzunguko. Watu walewale, zamu ileile, na sasa kuna nafasi "
                  "kwa modeli mpya. Ilikuwa na thamani gani kwa pesa?",
    },
    {
        "key": "p13", "num": 13, "title": "Proving the Money",
        "points": [("Savings = avoided cost − cost of the fix", "Akiba ni gharama"),
                   ("Separate hard savings from capacity", "Tenganisha akiba halisi"),
                   ("Finance confirms the numbers", "Fedha wathibitishe")],
        "example": "1,200 fewer reworks × ₹42 × 12 months ≈ ₹6 lakh. Minus ₹1.2 lakh for the fix: ≈ ₹4.8 "
                   "lakh net.",
        "example_cue": "Marekebisho elfu moja mia mbili",
        "script": "Akiba ni gharama unayoepuka, ukiondoa gharama ya suluhisho. Marekebisho elfu moja mia "
                  "mbili machache kwa mwezi, kwa rupia arobaini na mbili, kwa mwaka. Hiyo ni karibu rupia "
                  "laki sita. Klipu, toroli na badiliko la mfumo viligharimu karibu laki moja nukta mbili. "
                  "Hivyo faida halisi ya mwaka wa kwanza ni karibu laki nne nukta nane. Tenganisha akiba "
                  "halisi na uwezo ulioachiliwa. Na Fedha wathibitishe namba. Unadumishaje?",
    },
    {
        "key": "p14", "num": 14, "title": "Make It Stick",
        "points": [("Update SOP, layout, training", "Sasisha SOP"),
                   ("Daily board: target, actual, gap, action", "Ubao wa kila siku"),
                   ("Audit at 7, 30 and 90 days", "Kagua siku ya saba")],
        "example": "Deepak's day-30 audit: one shift had stopped using the clip. Fixed the same day.",
        "example_cue": "Siku ya thelathini",
        "script": "Fanya njia mpya kuwa njia ya kawaida. Sasisha SOP, mpangilio na mafunzo. Ubao wa kila "
                  "siku unaonyesha lengo, halisi, pengo na hatua, na mwenye jukumu. Kagua siku ya saba, "
                  "thelathini na tisini, kwa sababu kuteleza ni kimya. Siku ya thelathini, zamu moja "
                  "iliacha kutumia klipu. Timu ya Deepak iligundua, ikarekebisha siku ileile. Ukaguzi wako "
                  "ungegundua hilo?",
    },
    {
        "key": "p15", "num": 15, "title": "Your 30-Day Plan",
        "points": [("Days 1–7: pick a product, walk, map", "Wiki ya kwanza"),
                   ("Days 8–18: Pareto, root cause, pilot", "Siku kumi na moja zinazofuata"),
                   ("Days 19–30: measure, standardize, audit", "Siku kumi na mbili za mwisho")],
        "example": "Then share it: other lines copy what worked, after checking it fits.",
        "example_cue": "Kisha shiriki",
        "script": "Huu ni mpango wa siku thelathini unaoweza kuanza sasa. Wiki ya kwanza, chagua familia "
                  "moja ya bidhaa, tembea Gemba, na chora mtiririko. Siku kumi na moja zinazofuata, tumia "
                  "Pareto, pata chanzo halisi, na fanya jaribio dogo. Siku kumi na mbili za mwisho, pima "
                  "matokeo, sasisha kiwango, na ukague. Kisha shiriki, ili laini nyingine ziige "
                  "kilichofanya kazi. Utatembelea bidhaa ipi kwanza?",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "No customer value", "icon": "trash", "tone": "bad", "with": 0},
        {"label": "Not one-off cuts", "icon": "calendar", "with": 1},
        {"label": "Remove the cause", "icon": "key", "tone": "good", "with": 2}],
        "then": {"type": "stat", "value": 1500, "icon": "wave", "label": "soundbars reworked every month",
                 "unit": "Deepak's line", "with": "example"}},
    "p02": {"type": "steps", "items": [
        {"label": "Changes the product", "with": 0},
        {"label": "Customer would pay", "with": 1},
        {"label": "Right first time", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Re-fit after a rattle", "sub": "Pure waste", "icon": "wrench", "tone": "bad", "with": "example"},
            {"label": "Fit the speaker", "sub": "Value", "icon": "wave", "tone": "good", "with": "example"}]}},
    "p03": {"type": "icons", "items": [
        {"label": "Faster flow", "icon": "chartDown", "with": 0},
        {"label": "Fewer defects", "icon": "check", "with": 1},
        {"label": "Capacity freed", "icon": "box", "with": 2},
        {"label": "People's ideas", "icon": "person", "tone": "good", "with": 3}]},
    "p04": {"type": "icons", "items": [
        {"label": "Keep safety & quality checks", "icon": "shield", "tone": "good", "with": 0},
        {"label": "Don't shift waste", "icon": "sequence", "with": 1},
        {"label": "People aren't waste", "icon": "person", "with": 2}]},
    "p05": {"type": "icons", "items": [
        {"label": "Transport", "icon": "sequence", "with": 0},
        {"label": "Inventory", "icon": "stack", "with": 0},
        {"label": "Motion", "icon": "walk", "with": 0},
        {"label": "Waiting", "icon": "clock", "with": 0},
        {"label": "Overproduction", "icon": "box", "with": 1},
        {"label": "Overprocessing", "icon": "gear", "with": 1},
        {"label": "Defects", "icon": "cross", "with": 2},
        {"label": "Unused skills", "icon": "person", "with": 2}]},
    "p06": {"type": "flow", "items": [
        {"label": "Normal production", "icon": "walk", "with": 0},
        {"label": "Facts, no blame", "icon": "clipboard", "with": 1},
        {"label": "Where · how long · how often", "icon": "clock", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "“Stores is always late”", "sub": "Opinion", "icon": "cross", "tone": "bad", "with": "example"},
            {"label": "“4 waited 12 min for grilles”", "sub": "Fact", "icon": "check", "tone": "good", "with": "example"}]}},
    "p07": {"type": "icons", "items": [
        {"label": "Late kits", "icon": "clock", "tone": "bad", "with": 0},
        {"label": "Reaching for tools", "icon": "walk", "tone": "bad", "with": 1},
        {"label": "Double scan", "icon": "barcode", "tone": "bad", "with": 2},
        {"label": "Buzzing soundbars", "icon": "wave", "tone": "bad", "with": 3}]},
    "p08": {"type": "compare", "before": {"label": "Lead time", "value": 240}, "after": {"label": "Value-added", "value": 18},
            "unit": "minutes per soundbar", "note": "Flow efficiency 7.5%", "with": 1},
    "p09": {"type": "steps", "items": [
        {"label": "Soundbars buzz", "with": 1},
        {"label": "Wire touches the cone", "with": 1},
        {"label": "No fixed wire route", "with": "example"}]},
    "p10": {"type": "steps", "items": [
        {"label": "Eliminate", "with": 0}, {"label": "Combine", "with": 1},
        {"label": "Rearrange", "with": 2}, {"label": "Simplify", "with": 3}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Wire-routing clip", "icon": "shape", "tone": "good", "with": "example"},
            {"label": "Hourly kit carts", "icon": "box", "with": "example"},
            {"label": "One scan, not two", "icon": "barcode", "with": "example"}]}},
    "p11": {"type": "icons", "items": [
        {"label": "Internal", "sub": "Scrap, rework, retest", "icon": "trash", "tone": "bad", "with": 0},
        {"label": "External", "sub": "Returns, warranty", "icon": "box", "tone": "bad", "with": 1},
        {"label": "Hidden", "sub": "Handling, waiting, paperwork", "icon": "clock", "tone": "bad", "with": 2}],
        "then": {"type": "stat", "value": 42, "prefix": "₹", "icon": "wrench", "label": "per rework",
                 "unit": "1,500 reworks a month", "with": "example"}},
    "p12": {"type": "compare", "before": {"label": "Before", "value": 1500}, "after": {"label": "After", "value": 300},
            "unit": "soundbars reworked a month", "note": "FPY 99% · tool reach 22 s → 13 s", "with": 0},
    "p13": {"type": "stat", "value": 4.8, "decimals": 1, "prefix": "₹", "suffix": " lakh", "icon": "chartUp",
            "label": "net benefit, first year", "unit": "₹6 lakh avoided − ₹1.2 lakh for the fix", "with": "example"},
    "p14": {"type": "timeline", "items": [
        {"label": "Standard updated", "sub": "Day 0", "icon": "clipboard", "with": 0},
        {"label": "Audit", "sub": "Day 7", "icon": "search", "with": 2},
        {"label": "Drift caught", "sub": "Day 30", "icon": "warning", "with": "example"},
        {"label": "Audit", "sub": "Day 90", "icon": "check", "tone": "good", "with": 2}]},
    "p15": {"type": "timeline", "items": [
        {"label": "Walk and map", "sub": "Days 1–7", "icon": "walk", "with": 0},
        {"label": "Cause and pilot", "sub": "Days 8–18", "icon": "search", "with": 1},
        {"label": "Prove and hold", "sub": "Days 19–30", "icon": "check", "tone": "good", "with": 2}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "A product spends 300 minutes in the plant, but only 30 minutes change it. What is the "
                    "flow efficiency?",
        "options": ["10%", "30%", "90%"],
        "correct": 0,
        "explanation": "Flow efficiency = value-added time ÷ total lead time = 30 ÷ 300 = 10%. The other 90% is "
                       "waiting, moving, checking or fixing.",
        "q_script": "Swali la haraka. Bidhaa inakaa dakika mia tatu kiwandani. Dakika thelathini tu ndizo "
                    "zinaibadilisha. Ufanisi wa mtiririko ni upi? Chukua sekunde chache.",
        "a_script": "Ni asilimia kumi. Gawanya muda wa thamani kwa muda wote. Kilichobaki ni kusubiri, "
                    "kuhamisha, kukagua au kurekebisha.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "To cut cycle time, a team proposes removing the final audio test. What should happen?",
        "options": ["Remove it: tests don't change the product",
                    "Keep it unless a risk review approves, and cut the defects it catches",
                    "Move the test to the customer's site"],
        "correct": 1,
        "explanation": "Required quality checks aren't waste to cut on a whim. Keep the test unless a risk "
                       "review approves a change, and attack the defects behind it. Moving it to the customer "
                       "only shifts the waste.",
        "q_script": "Moja zaidi, na hili ni tukio. Kupunguza muda wa mzunguko, timu inataka kuondoa jaribio "
                    "la mwisho la sauti. Nini kifanyike? Fikiria.",
        "a_script": "Bakiza jaribio, isipokuwa tathmini ya hatari iidhinishe. Kisha shambulia kasoro "
                    "linazokamata. Kulihamishia kwa mteja kunahamisha upotevu tu.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
