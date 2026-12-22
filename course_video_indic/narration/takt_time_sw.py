"""takt_time in Swahili, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Swahili neural female voice (sw-KE-ZuriNeural).

  bash tools/build_hindi.sh takt_time_sw --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "tt_sw"
NAME = "takt_time_sw"
LANG = "sw"
VOICE = "sw-KE-ZuriNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Swahili script for the voice. Longest first.
SPOKEN = {
    "Uniform Production": "yuniform prodakshon",
    "Yamazumi": "Yamazumi",
    "Heijunka": "Heijunka",
    "Kanban": "Kanban",
    "SMED": "esmedi",
    "TAKT": "takti",
    "UPPH": "yuu pii pii eichi",
    "UPH": "yuu pii eichi",
    "WIP": "dabliyuu ai pii",
    "SOP": "esi ou pii",
    "A": "ei",
    "B": "bii",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Kila mashine kwenye laini ya kamera ya Rohan ilikuwa na kazi. Vituo vya mwanzo "
    "vilikimbia. Lakini mizigo iliendelea kukosa lori. Laini yenye shughuli inachelewaje? "
    "Katika somo hili, utajifunza muda wa TAKT, mdundo wa mteja wako. Utaona jinsi ya "
    "kuuhesabu sahihi, na kuutumia kusawazisha, kupanga watu na kuendesha laini. Tutamfuata "
    "Rohan, mhandisi wa mipango kiwandani."
)
OUTRO_SCRIPT = (
    "Basi, mambo matatu ya kukumbuka. TAKT ni muda halisi ukigawa kwa mahitaji ya mteja. Ni "
    "kasi unayohitaji, si muda ambao kituo huchukua kweli. Na panga kwa hasara halisi, kama "
    "mikwamo na mavuno, si kasi ya nadharia. Hii ni kazi yako wiki hii. Hesabu TAKT ya laini "
    "yako moja, na uilinganishe na kituo chako cha polepole zaidi. Kazi nzuri kwa kumaliza "
    "somo hili. Kisha, utajifunza Uniform Production."
)

# One story thread: Rohan's network-camera plant. 7,200 good cameras/day, 1,200 net
# minutes/day over three shifts -> TAKT 10 s; final test 18 s per unit is the constraint.
# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What TAKT Time Is",
        "points": [("Takt: German for beat, or rhythm", "TAKT ni neno la Kijerumani"),
                   ("The pace that meets customer demand", "Ni kasi ya kumaliza"),
                   ("TAKT = net available time ÷ demand", "Gawa muda wako halisi")],
        "example": "420 net minutes ÷ 840 cameras = one camera every 30 seconds.",
        "example_cue": "Tuseme zamu ina",
        "script": "Wazo kuu ni hili. TAKT ni neno la Kijerumani la mdundo, au mapigo. Ni kasi ya kumaliza "
                  "vipande ili kukidhi mahitaji ya mteja. Fomula ni rahisi. Gawa muda wako halisi uliopo "
                  "kwa mahitaji. Tuseme zamu ina dakika mia nne na ishirini. Mteja anahitaji kamera mia "
                  "nane na arobaini. Hiyo ni kamera moja kila sekunde thelathini. Je, huo ndio muda "
                  "anaochukua mfanyakazi kweli? Hapana.",
    },
    {
        "key": "p02", "num": 2, "title": "Why TAKT Matters",
        "points": [("Links your customer to the shop floor", "TAKT inaunganisha mteja wako"),
                   ("No shared pace → overproduction, WIP", "Bila kasi ya pamoja"),
                   ("Plan staffing, balance work, pace materials", "TAKT inakusaidia kupanga")],
        "example": "Rohan's assembly built 1,000 cameras ahead of test. Utilization looked great; the trucks "
                   "still left late.",
        "example_cue": "Uunganishaji wake ulitengeneza",
        "script": "TAKT inaunganisha mteja wako na kiwanda. Bila kasi ya pamoja, vituo vya mwanzo "
                  "vinazalisha ziada, na WIP inarundikana. Upungufu unajificha, na usafirishaji unakuwa "
                  "vurugu. Ndicho kilichompata Rohan. Uunganishaji wake ulitengeneza kamera elfu moja mbele "
                  "ya jaribio. Matumizi yalionekana bora. Lakini malori bado yalichelewa. TAKT inakusaidia "
                  "kupanga watu, kusawazisha kazi, na kasi ya vifaa. Kwanza, unahitaji namba sahihi. Uanzie "
                  "wapi?",
    },
    {
        "key": "p03", "num": 3, "title": "Net Available Time",
        "points": [("Start with shift length", "Chukua urefu wa zamu"),
                   ("Subtract planned breaks, meetings, cleaning", "Kisha toa mapumziko"),
                   ("Don't subtract random downtime here", "usitoe hapa mikwamo ya ghafla"),
                   ("Write down your assumptions", "andika dhana zako")],
        "example": "480 min shift − breaks − a short meeting = 420 net minutes.",
        "example_cue": "Zamu ya saa nane",
        "script": "Anza na muda halisi uliopo. Chukua urefu wa zamu yako. Kisha toa mapumziko, mikutano na "
                  "usafi uliopangwa. Zamu ya saa nane ni dakika mia nne na themanini. Ondoa mapumziko na "
                  "mkutano mfupi, unapata mia nne na ishirini. Lakini usitoe hapa mikwamo ya ghafla. Hiyo "
                  "ni hasara unayoshughulikia ukikagua uwezo. Kuwa thabiti, na andika dhana zako. Na nusu "
                  "nyingine ya fomula je?",
    },
    {
        "key": "p04", "num": 4, "title": "Customer Demand",
        "points": [("Demand and time: same period", "Mahitaji lazima yawe"),
                   ("Good units needed, not units started", "Tumia vipande vizuri"),
                   ("Mixed models: check each one", "Kwenye laini ya modeli nyingi"),
                   ("Recalculate when demand or shifts change", "hesabu upya")],
        "example": "Daily demand with one shift's time = nonsense.",
        "example_cue": "Kuchanganya mahitaji ya siku",
        "script": "Mahitaji lazima yawe ya kipindi sawa na muda wako. Ukitumia mahitaji ya siku, tumia muda "
                  "halisi wa siku. Kuchanganya mahitaji ya siku na muda wa zamu moja ni upuuzi. Tumia "
                  "vipande vizuri anavyohitaji mteja, si unavyoanza. Kwenye laini ya modeli nyingi, TAKT ya "
                  "jumla ni mwongozo. Lakini kila modeli inahitaji ukaguzi wa uwezo. Na hesabu upya "
                  "mahitaji au zamu zikibadilika. Basi TAKT na muda wa mzunguko vinatofautianaje?",
    },
    {
        "key": "p05", "num": 5, "title": "TAKT vs Cycle vs Lead Time",
        "points": [("TAKT: the pace you need", "TAKT ni kasi unayohitaji"),
                   ("Cycle time: what a station takes", "Muda wa mzunguko ni"),
                   ("Lead time: the whole journey", "Muda wa uongozi ni"),
                   ("Cycle > TAKT = can't keep up", "Muda wa mzunguko ukizidi")],
        "example": "One of Rohan's lines: final test 38 s vs TAKT 30 s. It needed improvement, or a second "
                   "tester.",
        "example_cue": "Kwenye laini moja ya Rohan",
        "script": "Hili ndilo kosa la kawaida zaidi. TAKT ni kasi unayohitaji. Muda wa mzunguko ni muda "
                  "halisi wa kituo, hupimwa sakafuni. Muda wa uongozi ni safari nzima, ikiwemo kusubiri na "
                  "kusogeza. Muda wa mzunguko ukizidi TAKT, kituo hicho kinachelewa. Kwenye laini moja ya "
                  "Rohan, jaribio la mwisho lilichukua sekunde thelathini na nane dhidi ya TAKT ya "
                  "thelathini. Lilihitaji uboreshaji au kipimaji cha pili. Daima fafanua mwanzo na mwisho "
                  "kwanza.",
    },
    {
        "key": "p06", "num": 6, "title": "Pitch, UPH and UPPH",
        "points": [("UPH: the hourly rate you need", "Vipande kwa saa"),
                   ("Pitch: time to fill one pack", "Kipindi cha pakiti ni"),
                   ("UPPH: good output per person-hour", "UPPH inapima"),
                   ("Theory isn't output", "nadharia si uzalishaji")],
        "example": "TAKT 24 s → 150 units an hour. Pack of 20 → a pitch of 8 minutes.",
        "example_cue": "Kwa TAKT ya sekunde",
        "script": "TAKT inahusiana na namba nyingine. Vipande kwa saa, au UPH, ni kasi unayohitaji kwa saa. "
                  "Kipindi cha pakiti ni muda wa kujaza pakiti sanifu. Kwa TAKT ya sekunde ishirini na nne "
                  "unahitaji vipande mia moja hamsini kwa saa. Pakiti ya ishirini inatoa kipindi cha dakika "
                  "nane. UPPH inapima vipande vizuri kwa saa ya mtu. Kumbuka, nadharia si uzalishaji. "
                  "Uzalishaji halisi unategemea upatikanaji na mavuno. Unasawazishaje kazi?",
    },
    {
        "key": "p07", "num": 7, "title": "Balancing with Yamazumi",
        "points": [("Time each work element", "Gawa kila kazi"),
                   ("Stack each operator's work as a bar", "Panga kazi ya kila mfanyakazi"),
                   ("Draw the TAKT line across", "Kisha chora mstari wa TAKT"),
                   ("Move or redesign within safety & skill", "Basi hamisha au buni upya")],
        "example": "TAKT 40 s: Operator A has 52 s of work, Operator B only 25 s.",
        "example_cue": "Kwenye seli moja ya Rohan",
        "script": "Tumia chati ya Yamazumi. Gawa kila kazi kwa hatua zinazojirudia, uzipime muda. Panga "
                  "kazi ya kila mfanyakazi kama nguzo. Kisha chora mstari wa TAKT. Nguzo juu ya mstari "
                  "imezidiwa. Kwenye seli moja ya Rohan, TAKT ni sekunde arobaini. Mfanyakazi A alibeba "
                  "sekunde hamsini na mbili. Mfanyakazi B ishirini na tano tu. Basi hamisha au buni upya "
                  "kazi ndani ya mipaka ya usalama na ujuzi. Unahitaji watu wangapi?",
    },
    {
        "key": "p08", "num": 8, "title": "Minimum Operators",
        "points": [("Work content ÷ TAKT, round up", "Gawa jumla ya kazi ya mikono"),
                   ("A starting point only", "chukulia huo kama mwanzo"),
                   ("Use a stable time study", "Tumia utafiti wa muda")],
        "example": "310 s of work ÷ 40 s TAKT = 7.75 → at least 8 operators.",
        "example_cue": "Seli ya Rohan ilikuwa",
        "script": "Haya ni makadirio ya haraka. Gawa jumla ya kazi ya mikono kwa TAKT, kisha kadiria juu. "
                  "Seli ya Rohan ilikuwa na sekunde mia tatu na kumi za kazi kwa kamera. Kwa TAKT ya "
                  "arobaini ni saba nukta saba tano. Basi unahitaji angalau wafanyakazi wanane. Lakini "
                  "chukulia huo kama mwanzo. Kutembea, kujaza vifaa, ukaguzi wa ubora na ujuzi ni muhimu. "
                  "Tumia utafiti wa muda thabiti, si mzunguko mmoja bora. Nini kinazuia uzalishaji?",
    },
    {
        "key": "p09", "num": 9, "title": "Bottlenecks & Parallel Stations",
        "points": [("The bottleneck limits good output", "Ni hatua inayobana"),
                   ("Capacity = 3,600 ÷ cycle time", "Uwezo wa kituo kwa saa"),
                   ("Apply uptime and first pass yield", "Ukitumia upatikanaji"),
                   ("Evidence before buying a machine", "Kagua ushahidi")],
        "example": "Two testers at 50 s = 144 attempts an hour → about 127 good units after uptime and "
                   "yield.",
        "example_cue": "Vipimaji viwili vya sekunde hamsini",
        "script": "Ni kizuizi. Ni hatua inayobana vipande vizuri. Uwezo wa kituo kwa saa ni sekunde elfu "
                  "tatu na mia sita, gawa kwa mzunguko wake. Vipimaji viwili vya sekunde hamsini vinatoa "
                  "majaribio mia moja arobaini na nne kwa saa. Lakini vipimaji husimama na vipande vingine "
                  "hufeli. Ukitumia upatikanaji na mavuno ya mara ya kwanza unapata vipande vizuri karibu "
                  "mia moja ishirini na saba. Kagua ushahidi kabla ya kununua mashine. Na modeli "
                  "mchanganyiko?",
    },
    {
        "key": "p10", "num": 10, "title": "Mixed Models & Heijunka",
        "points": [("One TAKT doesn't fit every model", "TAKT moja"),
                   ("Check each model's station times", "Basi kagua muda wa vituo"),
                   ("Heijunka: level volume and mix", "Tumia Heijunka"),
                   ("SMED: cut changeover losses", "tumia SMED")],
        "example": "60% Model A, 40% Model B with a longer test: schedule all the Bs together and test "
                   "drowns.",
        "example_cue": "Tuseme asilimia sitini",
        "script": "TAKT moja haihakikishi kila modeli inatosha. Tuseme asilimia sitini ya mahitaji ya Rohan "
                  "ni Modeli A, na arobaini ni Modeli B. Modeli B inahitaji jaribio refu zaidi. Mpango "
                  "ukipanga B zote pamoja, jaribio linazama, ingawa wastani unaonekana sawa. Basi kagua "
                  "muda wa vituo kwa kila modeli. Tumia Heijunka kusawazisha kiasi na mchanganyiko. Na "
                  "tumia SMED kupunguza hasara za kubadilisha. Na vifaa?",
    },
    {
        "key": "p11", "num": 11, "title": "Material Flow & Kanban",
        "points": [("TAKT sets the material rhythm", "TAKT pia inaweka"),
                   ("Kanban: lead time, container size", "Idadi za Kanban"),
                   ("WIP limits between processes", "Weka mipaka ya WIP"),
                   ("Don't release work just to stay busy", "Usitoe oda mpya za kazi")],
        "example": "TAKT 30 s, tote of 40 → lasts 20 minutes; replenishment must beat that.",
        "example_cue": "Kwa TAKT ya sekunde thelathini",
        "script": "TAKT pia inaweka mdundo wa vifaa. Kwa TAKT ya sekunde thelathini, chombo cha vipuri "
                  "arobaini kinadumu dakika ishirini. Hivyo vifaa vipya lazima vifike kabla havijaisha, na "
                  "kinga kidogo kwa tofauti. Idadi za Kanban zinategemea muda wa uongozi na ukubwa wa "
                  "chombo. Weka mipaka ya WIP kati ya michakato. Hii ni sheria kali. Usitoe oda mpya za "
                  "kazi ili tu kila kituo kiwe na shughuli. Basi unaendeshaje siku?",
    },
    {
        "key": "p12", "num": 12, "title": "Hourly Plan vs Actual",
        "points": [("Planned = net seconds ÷ TAKT", "Vipande vilivyopangwa ni"),
                   ("Compare actual with plan", "Tuseme unatengeneza"),
                   ("Record why: downtime, rejects, material", "Sasa andika sababu"),
                   ("Don't blame operator speed", "Usilaumu kila upungufu")],
        "example": "TAKT 30 s → 120 planned an hour. Made 108 = 90%, a gap of 12.",
        "example_cue": "Kwa TAKT ya sekunde thelathini",
        "script": "Tumia ubao wa saa wa mpango dhidi ya halisi. Vipande vilivyopangwa ni sekunde halisi za "
                  "saa, gawa kwa TAKT. Kwa TAKT ya sekunde thelathini unapanga kamera nzuri mia moja "
                  "ishirini. Tuseme unatengeneza mia moja na nane. Ni asilimia tisini, pengo la kumi na "
                  "mbili. Sasa andika sababu. Mikwamo, vibovu, vifaa au watu. Usilaumu kila upungufu kwa "
                  "kasi ya mfanyakazi. Tayari kwa kisa cha Rohan?",
    },
    {
        "key": "p13", "num": 13, "title": "Case Study: Camera Plant",
        "points": [("7,200 good cameras a day, 1,200 net min", "Kiwanda cha Rohan lazima kisafirishe"),
                   ("TAKT = 10 seconds", "Kwa hiyo TAKT ni sekunde kumi"),
                   ("Test takes 18 s — the constraint", "Lakini jaribio ni"),
                   ("Two testers ≈ 353 good/hour vs 360", "Vipimaji viwili vinatoa")],
        "example": "2 testers = 400 attempts/hour on paper → ≈ 353 good with real uptime and yield. Target: "
                   "360.",
        "example_cue": "Kwa upatikanaji na mavuno halisi",
        "script": "Kiwanda cha Rohan lazima kisafirishe kamera nzuri elfu saba mia mbili kwa siku. Kina "
                  "dakika halisi elfu moja mia mbili, zamu tatu. Kwa hiyo TAKT ni sekunde kumi. Lenzi na "
                  "uunganishaji ni haraka. Lakini jaribio ni sekunde kumi na nane. Vipimaji viwili vinatoa "
                  "majaribio mia nne kwa saa kinadharia. Kwa upatikanaji na mavuno halisi ni vipande vizuri "
                  "karibu mia tatu hamsini na tatu. Lengo ni mia tatu sitini. Ungefanya nini?",
    },
    {
        "key": "p14", "num": 14, "title": "Common Mistakes",
        "points": [("DO use approved demand & net time", "Tumia mahitaji yaliyoidhinishwa"),
                   ("DO update TAKT when things change", "Sasisha TAKT"),
                   ("DON'T confuse it with cycle time", "Usiichanganye"),
                   ("DON'T skip tests, steps or breaks", "Kamwe usitafute kasi kwa kuruka majaribio, hatua za SOP")],
        "example": "Rohan improved tester uptime and trimmed the test cycle before buying a third tester.",
        "example_cue": "Rohan aliboresha upatikanaji",
        "script": "Rohan aliboresha upatikanaji wa vipimaji, akapunguza mzunguko wa jaribio kabla ya "
                  "kununua cha tatu. Epuka makosa ya kawaida. Tumia mahitaji yaliyoidhinishwa na muda "
                  "halisi sahihi. Sasisha TAKT mahitaji au zamu zikibadilika. Usiichanganye na muda wa "
                  "mzunguko. Usitumie saa za zamu nzima. Kamwe usitafute kasi kwa kuruka majaribio, hatua "
                  "za SOP au mapumziko. Viongozi wako wanaeleza namba za TAKT ubaoni?",
    },
    {
        "key": "p15", "num": 15, "title": "90-Day Roadmap",
        "points": [("Days 1–30: demand, net time, cycle times", "Katika siku thelathini za kwanza"),
                   ("Days 31–60: Yamazumi, hourly boards", "Katika thelathini zinazofuata"),
                   ("Days 61–90: verify output & yield, scale", "Katika thelathini za mwisho"),
                   ("Aim: reliable good output", "Kumbuka lengo")],
        "example": "Reliable good output at the customer's pace — not keeping every station busy.",
        "example_cue": "Ni vipande vizuri vya uhakika",
        "script": "Anza na laini moja wakilishi. Katika siku thelathini za kwanza, kusanya mahitaji, muda "
                  "halisi na mizunguko halisi, chora usawa wa sasa. Katika thelathini zinazofuata, jaribu "
                  "Yamazumi, kazi sanifu na ubao wa kila saa. Shughulikia kizuizi. Katika thelathini za "
                  "mwisho, thibitisha uzalishaji na mavuno, funza wasaidizi, panua. Kumbuka lengo. Ni "
                  "vipande vizuri vya uhakika kwa kasi ya mteja. Si kila kituo kuwa na kazi.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Takt = beat", "icon": "wave", "with": 0}, {"label": "The pace demand sets", "icon": "clock", "with": 1},
        {"label": "Net time ÷ demand", "icon": "count", "with": 2}],
        "then": {"type": "stat", "value": 30, "suffix": " s", "icon": "camera", "label": "one camera every 30 seconds",
                 "unit": "420 net minutes ÷ 840 cameras", "with": "example"}},
    "p02": {"type": "versus", "items": [
        {"label": "1,000 built ahead of test", "sub": "Busy stations, late trucks", "icon": "stack", "with": "example"},
        {"label": "One shared pace", "sub": "Staffing, balance, materials", "icon": "clock", "with": 2}]},
    "p03": {"type": "flow", "items": [
        {"label": "480 min shift", "icon": "clock", "with": 0},
        {"label": "− breaks, meeting, cleaning", "icon": "calendar", "with": 1},
        {"label": "= 420 net minutes", "sub": "Random downtime is not taken off here", "icon": "check", "tone": "good", "with": "example"}]},
    "p04": {"type": "versus", "items": [
        {"label": "Daily demand ÷ one shift", "sub": "Gives nonsense", "icon": "cross", "with": "example"},
        {"label": "Same period for both", "sub": "Good units, not units started", "icon": "calendar", "with": 0}]},
    "p05": {"type": "icons", "items": [
        {"label": "TAKT", "sub": "The pace you need", "icon": "clock", "with": 0},
        {"label": "Cycle time", "sub": "What a station takes", "icon": "gear", "with": 1},
        {"label": "Lead time", "sub": "The whole journey", "icon": "sequence", "with": 2}],
        "then": {"type": "bars", "label": "", "note": "Test can't keep up: improve it, or add a tester", "unit": "seconds per camera", "with": "example", "items": [
            {"label": "TAKT", "value": 30, "tone": "good", "with": "example"},
            {"label": "Final test", "value": 38, "tone": "bad", "with": "example"}]}},
    "p06": {"type": "icons", "items": [
        {"label": "UPH", "sub": "Hourly rate needed", "icon": "chartUp", "with": 0},
        {"label": "Pitch", "sub": "Time to fill a pack", "icon": "box", "with": 1},
        {"label": "UPPH", "sub": "Good output per person-hour", "icon": "person", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "TAKT 24 s", "icon": "clock", "with": "example"},
            {"label": "= 150 units an hour", "icon": "chartUp", "with": "example"},
            {"label": "Pack of 20 = pitch of 8 min", "icon": "box", "tone": "good", "with": "example"}]}},
    "p07": {"type": "icons", "items": [
        {"label": "Time each element", "icon": "clock"}, {"label": "Stack each operator", "icon": "stack"},
        {"label": "Draw the TAKT line", "icon": "sequence"}, {"label": "Move work, safely", "icon": "person"}],
        "then": {"type": "bars", "label": "TAKT", "value": 40, "suffix": " s", "note": "A is overloaded", "unit": "seconds of work per operator", "with": "example", "items": [
            {"label": "Operator A", "value": 52, "tone": "bad", "with": "example"},
            {"label": "Operator B", "value": 25, "with": "example"}]}},
    "p08": {"type": "icons", "items": [
        {"label": "Work ÷ TAKT, round up", "icon": "count", "with": 0},
        {"label": "A starting point", "icon": "sequence", "with": 1},
        {"label": "Stable time study", "icon": "clock", "with": 2}],
        "then": {"type": "stat", "value": 8, "icon": "person", "label": "operators, at least",
                 "unit": "310 s of work ÷ 40 s TAKT = 7.75, rounded up", "with": "example"}},
    "p09": {"type": "icons", "items": [
        {"label": "The bottleneck", "icon": "warning", "tone": "bad"}, {"label": "3,600 ÷ cycle time", "icon": "count"},
        {"label": "Uptime × yield", "icon": "chartUp"}, {"label": "Evidence first", "icon": "search"}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "2 testers at 50 s", "icon": "test", "with": "example"},
            {"label": "144 attempts an hour", "icon": "count", "with": "example"},
            {"label": "≈ 127 good after uptime, yield", "icon": "check", "tone": "good", "with": "example"}]}},
    "p10": {"type": "versus", "items": [
        {"label": "All the Bs together", "sub": "Test drowns", "icon": "stack", "with": "example"},
        {"label": "Level the mix", "sub": "Heijunka + SMED", "icon": "sequence", "with": 2}]},
    "p11": {"type": "stat", "value": 20, "suffix": " min", "icon": "box", "label": "a tote of 40 parts lasts",
            "unit": "at a 30 s TAKT: replenishment must beat it", "with": "example"},
    "p12": {"type": "bars", "label": "", "note": "90%: a gap of 12. Record why.", "unit": "good cameras in one hour, TAKT 30 s", "items": [
        {"label": "Planned", "value": 120, "with": "example"},
        {"label": "Made", "value": 108, "tone": "bad", "with": "example"}]},
    "p13": {"type": "stat", "value": 10, "suffix": " s", "icon": "clock", "label": "TAKT for 7,200 good cameras a day",
            "unit": "1,200 net minutes ÷ 7,200 cameras", "with": 1,
            "then": {"type": "bars", "label": "Target", "value": 360, "unit": "good cameras an hour, two testers", "with": 3, "items": [
                {"label": "On paper", "value": 400, "with": 3},
                {"label": "Real", "value": 353, "tone": "bad", "with": 3}]}},
    "p14": {"type": "icons", "items": [
        {"label": "Approved demand + net time", "icon": "check", "tone": "good"},
        {"label": "Update when things change", "icon": "sequence", "tone": "good"},
        {"label": "Not cycle time", "icon": "cross", "tone": "bad"},
        {"label": "Never skip tests or breaks", "icon": "warning", "tone": "bad"}]},
    "p15": {"type": "timeline", "items": [
        {"label": "Demand, net time, cycle times", "sub": "Days 1–30", "icon": "clipboard", "with": 0},
        {"label": "Yamazumi, hourly boards", "sub": "31–60", "icon": "stack", "with": 1},
        {"label": "Verify output and yield, scale", "sub": "61–90", "icon": "chartUp", "with": 2}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "A shift has 25,200 net seconds and the customer needs 840 units. What is the TAKT time?",
        "options": ["20 seconds", "30 seconds", "40 seconds"],
        "correct": 1,
        "explanation": "TAKT = net available time ÷ demand = 25,200 ÷ 840 = 30 seconds per unit.",
        "q_script": "Jaribio fupi. Zamu ina sekunde halisi elfu ishirini na tano na mia mbili. Mteja "
                    "anahitaji vipande mia nane na arobaini. TAKT ni ngapi? Chukua sekunde chache.",
        "a_script": "Sekunde thelathini. TAKT ni muda halisi gawa kwa mahitaji. Kipande kimoja kila sekunde "
                    "thelathini.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "Final test takes 38 s per unit, but TAKT is 30 s. A manager says: \"Tell the testers to "
                    "go faster.\" What should the team do FIRST?",
        "options": ["Skip part of the test to save time", "Analyze the test station's losses and capacity",
                    "Build extra stock upstream", "Recalculate TAKT using gross shift time"],
        "correct": 1,
        "explanation": "A cycle time above TAKT is a capacity problem. Study the station's losses, cycle and "
                       "uptime, then improve or add verified capacity. Skipping tests or hiding it with stock "
                       "creates new problems.",
        "q_script": "Moja zaidi, kisa halisi. Jaribio la mwisho ni sekunde thelathini na nane, lakini TAKT ni "
                    "thelathini. Meneja anasema, waambie wapimaji waongeze kasi. Timu ifanye nini kwanza? "
                    "Fikiria.",
        "a_script": "Kagua kituo cha jaribio kwanza. Soma hasara, mzunguko na upatikanaji, kisha kiboreshe au "
                    "ongeza uwezo uliothibitishwa. Kuruka majaribio au kujaza stoo huzaa shida mpya.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
