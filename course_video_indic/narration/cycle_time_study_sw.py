"""cycle_time_study in Swahili, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Swahili neural female voice (sw-KE-ZuriNeural).

  bash tools/build_hindi.sh cycle_time_study_sw --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "ct_sw"
NAME = "cycle_time_study_sw"
LANG = "sw"
VOICE = "sw-KE-ZuriNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Swahili script for the voice. Longest first.
SPOKEN = {
    "Cycle Time Study": "saiko taimu stadi",
    "Design Thinking": "dizaini thinking",
    "Gemba": "Gemba",
    "TAKT": "takti",
    "ECRS": "ii sii aa esi",
    "UPH": "yuu pii eichi",
    "FPY": "efu pii wai",
    "SOP": "esi ou pii",
    "ESD": "ii esi dii",
    "A": "ei",
    "C": "sii",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Ripoti ilisema kila kituo kilikuwa chini ya sekunde ishirini na nne. Lakini laini ya "
    "monita ilikosa lengo la saa, zamu baada ya zamu. Nani alikosea hesabu? Unalijua hili? "
    "Katika somo hili, utajifunza Cycle Time Study. Utaona jinsi ya kupima kituo vizuri, "
    "kupata kizuizi halisi, na kukirekebisha bila kuwasukuma watu. Tutamfuata Imran, mhandisi "
    "wa mchakato kwenye laini ya kuunganisha monita."
)
OUTRO_SCRIPT = (
    "Basi, mambo matatu ya kukumbuka. Weka mpaka kwanza, la sivyo hesabu zako "
    "hazilinganishwi. Angalia tofauti, si wastani tu. Na rekebisha njia kwenye kizuizi, kamwe "
    "si kwa kuruka ukaguzi wa ubora. Kazi yako wiki hii. Pima mizunguko kumi kwenye kituo "
    "kimoja, na linganisha mrefu zaidi na TAKT. Kazi nzuri kumaliza somo hili. Ijayo, "
    "utajifunza Design Thinking."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Cycle Time Is",
        "points": [("Time between completed units", "muda kati ya"),
                   ("At a defined boundary", "kwenye mpaka unaouweka"),
                   ("Under stated conditions", "katika hali unazotaja")],
        "example": "The report said station C took 21 seconds. Imran's stopwatch said 28.",
        "example_cue": "Ripoti ilisema",
        "script": "Tuanze na maana wazi. Muda wa mzunguko ni muda kati ya kipande kimoja kilichokamilika na "
                  "kinachofuata. Hupimwa kwenye mpaka unaouweka, katika hali unazotaja. Rahisi, sivyo? Si "
                  "rahisi hivyo. Ripoti ilisema kituo cha kupima skrini kilichukua sekunde ishirini na "
                  "moja. Imran alisimama hapo na saa, akapima ishirini na nane. Hesabu zote mbili zilikuwa "
                  "za kweli. Zote zinawezaje kuwa kweli?",
    },
    {
        "key": "p02", "num": 2, "title": "Boundaries Matter",
        "points": [("Manual time: hands-on work", "Muda wa mkono ni"),
                   ("Machine time: test, dispense, cure", "Muda wa mashine ni"),
                   ("Station cycle: the real repeat interval", "Mzunguko wa kituo"),
                   ("Same boundary, or no comparison", "Timu mbili zikitumia")],
        "example": "21 seconds came from old standard times. 28 seconds was the real unit-to-unit interval.",
        "example_cue": "Ripoti ilitumia",
        "script": "Kwa sababu walipima vitu tofauti. Muda wa mkono ni kazi ya mikono, kama kufunga na "
                  "kuunganisha. Muda wa mashine ni wa kiotomatiki, kama kipimo au kukausha. Mzunguko wa "
                  "kituo ni muda halisi wa kurudia, pamoja na mwingiliano. Huwezi kuvijumlisha tu. Ripoti "
                  "ilitumia muda sanifu wa zamani, bila kurudia wala kusubiri. Imran alipima kutoka monita "
                  "moja kamili hadi inayofuata. Timu mbili zikitumia mipaka tofauti, hesabu zao "
                  "hazilinganishwi. Ni hesabu ipi muhimu kwa mteja wako?",
    },
    {
        "key": "p03", "num": 3, "title": "Cycle Time vs TAKT, Lead Time, UPH",
        "points": [("Cycle time: how often you finish one", "Muda wa mzunguko unauliza"),
                   ("TAKT: the pace demand needs", "TAKT inauliza"),
                   ("Lead time: order to finish, with waiting", "Muda wa uongozi ni"),
                   ("UPH: good units per hour", "UPH inahesabu")],
        "example": "Imran's line: TAKT 24 seconds, so it needs 150 monitors an hour.",
        "example_cue": "Kwenye laini ya Imran",
        "script": "Vipimo vinne vinafanana, lakini vinajibu maswali tofauti. Muda wa mzunguko unauliza, "
                  "unamaliza kimoja kila baada ya muda gani? TAKT inauliza, mahitaji yanataka kasi gani? "
                  "Muda wa uongozi ni safari nzima, kutoka oda hadi kukamilika, pamoja na kusubiri. Unaweza "
                  "kuwa siku, mzunguko ukiwa sekunde. UPH inahesabu vipande vizuri kwa saa. Kwenye laini ya "
                  "Imran, TAKT ni sekunde ishirini na nne. Hiyo ni monita mia moja hamsini kwa saa. "
                  "Unafuatilia ipi?",
    },
    {
        "key": "p04", "num": 4, "title": "Comparing With TAKT",
        "points": [("Above TAKT: a capacity shortfall", "Muda wa mzunguko ukiwa juu"),
                   ("Equal to TAKT: no headroom", "Ukiwa sawa"),
                   ("Below TAKT: headroom, don't overproduce", "Ukiwa chini")],
        "example": "Station C at 28 seconds sits 4 seconds above a 24-second TAKT.",
        "example_cue": "Kituo cha Imran cha kupima skrini",
        "script": "Sasa linganisha mzunguko wako na TAKT. Muda wa mzunguko ukiwa juu ya TAKT, kituo hicho "
                  "hakiwezi kwenda sambamba. Una upungufu wa uwezo. Ukiwa sawa, huna nafasi ya hitilafu "
                  "yoyote. Ukiwa chini, una nafasi. Lakini usiitumie kuzalisha kupita kiasi. Kituo cha "
                  "Imran cha kupima skrini kilikuwa sekunde ishirini na nane. Sekunde nne juu ya TAKT, kila "
                  "mzunguko. Basi unafanyaje utafiti wa kuaminika?",
    },
    {
        "key": "p05", "num": 5, "title": "Preparing the Study",
        "points": [("A clear purpose and station", "Chagua kituo"),
                   ("Record the conditions", "Andika hali"),
                   ("Normal cycles only, delays logged", "Tenganisha kuanza"),
                   ("Explain it to the operator", "Na mwambie mwendeshaji")],
        "example": "Imran's goal: measure station C's repeat interval to check capacity against TAKT.",
        "example_cue": "Lengo la Imran lilikuwa",
        "script": "Utafiti mzuri huanza na lengo. Chagua kituo, labda kinachoshukiwa kuwa kizuizi, au "
                  "kinachobadilika sana. Andika hali. Yaani modeli, mwendeshaji, zamu na zana. Tenganisha "
                  "kuanza, kubadilisha na kurekebisha na mizunguko ya kawaida. Na mwambie mwendeshaji kwa "
                  "nini upo. Unachunguza mchakato, si kumhukumu. Lengo la Imran lilikuwa sentensi moja. "
                  "Linganisha kituo C na TAKT. Tayari kuigawa kazi?",
    },
    {
        "key": "p06", "num": 6, "title": "Breaking Down the Elements",
        "points": [("Split work into visible elements", "Gawa kazi"),
                   ("Clear start and finish for each", "Kila hatua iwe"),
                   ("Waiting recorded separately", "Andika kusubiri peke yake"),
                   ("Never cut quality or safety checks", "Kamwe usiondoe")],
        "example": "Station C: load 4 s, scan label 3 s, display test 13 s, serial label 4 s, unload 3 s, "
                   "waiting 1 s.",
        "example_cue": "Imran aligawa kituo C",
        "script": "Gawa kazi katika hatua ndogo unazoziona. Kila hatua iwe na mwanzo na mwisho wazi, "
                  "isihesabiwe mara mbili. Andika kusubiri peke yake, mbali na muda wa kugusa. Kisha panga "
                  "kila hatua: inaongeza thamani, ni lazima, au ni upotevu mtupu. Kamwe usiondoe ukaguzi wa "
                  "ubora au usalama unaohitajika. Imran aligawa kituo C katika sehemu sita. Kupakia, "
                  "kuskani lebo, kupima skrini, lebo ya namba, kupakua, na kusubiri kidogo. Ungeanza "
                  "kuangalia wapi?",
    },
    {
        "key": "p07", "num": 7, "title": "The Stopwatch Sheet",
        "points": [("Time repeated cycles, not one", "Pima mizunguko mingi"),
                   ("Average: 28 s. Range: 26 to 32 s", "Wastani ulikuwa"),
                   ("Log every abnormal cycle", "Andika kila mzunguko usio wa kawaida")],
        "example": "The longest cycle: 32 seconds, when the label scan failed twice.",
        "example_cue": "Mzunguko mrefu zaidi",
        "script": "Usiamini mzunguko mmoja mzuri. Pima mizunguko mingi mfululizo. Imran alipima kumi. "
                  "Wastani ulikuwa sekunde ishirini na nane. Lakini tofauti ilianzia ishirini na sita hadi "
                  "thelathini na mbili. Andika kila mzunguko usio wa kawaida, na sababu yake, si namba tu. "
                  "Mzunguko mrefu zaidi ulitokea skani ya lebo iliposhindwa mara mbili. Wastani pekee "
                  "ungeficha hilo. Mzunguko wako mrefu zaidi unaficha nini?",
    },
    {
        "key": "p08", "num": 8, "title": "Calculating Capacity",
        "points": [("Hourly output = 3,600 ÷ cycle time", "Uzalishaji wa saa ni"),
                   ("Station C: about 129 an hour", "Kwa sekunde ishirini na nane"),
                   ("Stations needed = work content ÷ TAKT", "Kujua vituo vingapi")],
        "example": "Demand needs 150 an hour. Station C makes about 129. That's the gap.",
        "example_cue": "Mahitaji ni",
        "script": "Sasa geuza muda kuwa uwezo. Uzalishaji wa saa ni sekunde za saa moja, gawanya kwa muda "
                  "wa mzunguko. Kwa sekunde ishirini na nane, kituo C hutoa takriban monita mia moja "
                  "ishirini na tisa kwa saa. Mahitaji ni mia moja hamsini. Hilo ndilo pengo, wazi kabisa. "
                  "Kujua vituo vingapi unahitaji, gawanya kazi yote kwa TAKT, kisha zungusha juu. Taja kila "
                  "dhana. Mpango wako unatumia muda halisi, baada ya mapumziko?",
    },
    {
        "key": "p09", "num": 9, "title": "Variation Matters",
        "points": [("Averages hide long cycles", "Wastani huficha"),
                   ("Plot cycles in time order", "Chora mizunguko yako"),
                   ("Never delete long cycles to look good", "Kamwe usifute"),
                   ("Report spread and % over TAKT", "Ripoti muda wa kawaida")],
        "example": "Station C: 3 of 10 cycles ran 30 seconds or more.",
        "example_cue": "Kwenye kituo C",
        "script": "Hapa kuna mtego. Vituo viwili vyenye wastani mmoja vinaweza kufanya kazi tofauti sana. "
                  "Wastani huficha mizunguko mirefu inayojenga foleni. Chora mizunguko yako kwa mpangilio "
                  "wa muda. Itenganishe kwa modeli na zamu kabla ya kuiunganisha. Kamwe usifute mizunguko "
                  "mirefu ili kuboresha wastani. Ichunguze badala yake. Ripoti muda wa kawaida, tofauti, na "
                  "mara ngapi unazidi TAKT. Kwenye kituo C, mizunguko mitatu kati ya kumi ilichukua sekunde "
                  "thelathini au zaidi. Unalijua hili?",
    },
    {
        "key": "p10", "num": 10, "title": "Finding the Bottleneck",
        "points": [("The slowest station sets the pace", "Kituo cha polepole zaidi"),
                   ("Look for queues before, idle after", "Tafuta foleni"),
                   ("Fix the constraint first", "Rekebisha kizuizi kwanza")],
        "example": "Stations A 19 s, B 22 s, C 28 s, D 21 s. Station C caps the line.",
        "example_cue": "Imran alipima vituo vyote vinne",
        "script": "Basi ni kituo gani kinachozuia laini yako? Kituo cha polepole zaidi kwa kawaida huweka "
                  "kasi. Tafuta foleni inayojengeka mbele yake, na watu wanaosubiri baada yake. Imran "
                  "alipima vituo vyote vinne. Stendi na kifuniko, kuweka bodi, kupima skrini na kufunga. "
                  "Kupima skrini pekee kilikuwa juu ya TAKT. Rekebisha kizuizi kwanza. Kuharakisha kituo "
                  "kingine kunarundika tu kazi zaidi zinazoendelea. Basi kwa nini kituo C kilikuwa "
                  "polepole?",
    },
    {
        "key": "p11", "num": 11, "title": "Why Is It Slow?",
        "points": [("Go and see: the real station", "Imran alikwenda Gemba"),
                   ("Method, design, machine or waiting?", "Kituo cha polepole kinaweza kuwa"),
                   ("Check retries, alarms and timestamps", "Alikagua")],
        "example": "Label scan retries, and a serial label applied at the test station itself.",
        "example_cue": "Alipata mambo mawili",
        "script": "Imran alikwenda Gemba, akatazama kituo halisi. Kituo cha polepole kinaweza kuwa tatizo "
                  "la njia, la muundo, mashine ya polepole, au kusubiri tu. Kila moja linahitaji suluhisho "
                  "tofauti. Alikagua skani zilizorudiwa, misimbo ya kengele na nyakati za vipimo. Alipata "
                  "mambo mawili. Lebo zilikaa kwa mshazari, kwa hiyo skana mara nyingi ilikosa. Na "
                  "mwendeshaji pia alibandika lebo ya namba, hapo hapo, ndani ya mzunguko. Ungejaribu nini?",
    },
    {
        "key": "p12", "num": 12, "title": "Improve the Method",
        "points": [("Eliminate, Combine, Rearrange, Simplify", "Fikiria ECRS"),
                   ("Simple, low-cost fixes first", "Kisha angalia"),
                   ("Never skip tests to save time", "Lakini kamwe usipunguze mzunguko")],
        "example": "A label guide straightens every label. The scanner reads first time.",
        "example_cue": "Imran aliongeza",
        "script": "Rekebisha njia kabla ya kumwomba mtu aende kasi. Fikiria ECRS. Ondoa, unganisha, panga "
                  "upya na rahisisha. Kisha angalia suluhisho rahisi za gharama nafuu, kama miongozo, "
                  "vilisha na ukaguzi wa msimbopau. Lakini kamwe usipunguze mzunguko kwa kuruka kipimo, "
                  "ukaguzi wa torki au udhibiti wa ESD. Huo si uboreshaji. Imran aliongeza mwongozo mdogo "
                  "wa lebo. Kila lebo sasa inakaa sawa, na skana inaisoma mara ya kwanza. Na lebo ya namba "
                  "je?",
    },
    {
        "key": "p13", "num": 13, "title": "Rebalancing the Line",
        "points": [("Move work to stations with spare time", "Hamisha kazi kwenda"),
                   ("Keep sequence, skills and checks", "Kagua mfuatano"),
                   ("No new walking or ergonomic risk", "Na hakikisha")],
        "example": "Serial label moved to station A: A 23 s, C 23 s. Every station now sits below TAKT.",
        "example_cue": "Imran alihamisha lebo ya namba",
        "script": "Kisha, sawazisha laini upya. Hamisha kazi kwenda vituo vyenye muda wa ziada, lakini kama "
                  "ni salama tu. Kagua mfuatano, zana, ujuzi na ukaguzi kwenye kituo kipya. Na hakikisha "
                  "huongezi kutembea, mkazo au hatari ya kasoro. Imran alihamisha lebo ya namba kwenda "
                  "kituo A. Kituo A kilifika sekunde ishirini na tatu. Kituo C kilishuka hadi ishirini na "
                  "tatu. Kila kituo sasa kiko chini ya TAKT. Je, huo ndio mwisho?",
    },
    {
        "key": "p14", "num": 14, "title": "Prove It, Then Standardize",
        "points": [("Trial across shifts and models", "Fanya jaribio"),
                   ("Compare spread, FPY and output", "Linganisha tofauti"),
                   ("Update standard work and train", "sasisha kazi sanifu"),
                   ("Escalate drift fast", "Weka kichocheo")],
        "example": "Trigger: 3 cycles in a row over TAKT means the team leader checks the station.",
        "example_cue": "Kichocheo cha Imran",
        "script": "Bado. Asubuhi ya kasi haithibitishi kitu. Fanya jaribio kwa zamu na modeli zote. "
                  "Linganisha tofauti, mavuno ya mara ya kwanza na uzalishaji, si wastani tu. Ubora "
                  "ukidumu, sasisha kazi sanifu na fundisha kila zamu. Weka kichocheo, ili mkengeuko "
                  "ugunduliwe haraka. Kichocheo cha Imran kilikuwa rahisi. Mizunguko mitatu mfululizo juu "
                  "ya TAKT, na kiongozi wa timu anakagua kituo. Nani angekagua chako?",
    },
    {
        "key": "p15", "num": 15, "title": "Your 30-Day Plan",
        "points": [("Week 1: define and baseline", "Wiki ya kwanza"),
                   ("Week 2: find the bottleneck", "Wiki ya pili"),
                   ("Week 3: trial one countermeasure", "Wiki ya tatu"),
                   ("Week 4: verify, standardize, train", "Wiki ya nne")],
        "example": "Imran's line now meets 150 monitors an hour, with first pass yield unchanged.",
        "example_cue": "Laini ya Imran sasa",
        "script": "Sasa ni zamu yako. Huu ni mpango rahisi wa siku thelathini. Wiki ya kwanza, weka mpaka "
                  "wa kituo kimoja, na pima angalau mizunguko kumi. Wiki ya pili, tafuta kizuizi na sababu "
                  "zake. Wiki ya tatu, jaribu hatua moja. Wiki ya nne, ithibitishe, sasisha SOP, na "
                  "fundisha. Laini ya Imran sasa inafikia mia moja hamsini kwa saa, na mavuno ya mara ya "
                  "kwanza hayakushuka. Utapima kituo kipi kwanza?",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Unit to unit", "icon": "sequence", "with": 0},
        {"label": "Defined boundary", "icon": "pin", "with": 1},
        {"label": "Stated conditions", "icon": "clipboard", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "21 s", "sub": "The report", "icon": "clipboard", "with": "example"},
            {"label": "28 s", "sub": "Imran's stopwatch", "icon": "clock", "with": "example"}]}},
    "p02": {"type": "icons", "items": [
        {"label": "Manual", "sub": "Hands-on work", "icon": "hand", "with": 0},
        {"label": "Machine", "sub": "Test, dispense, cure", "icon": "gear", "with": 1},
        {"label": "Station cycle", "sub": "Real repeat interval", "icon": "clock", "tone": "good", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Old standard times", "sub": "21 seconds", "icon": "clipboard", "with": "example"},
            {"label": "Unit to unit", "sub": "28 seconds", "icon": "sequence", "tone": "good", "with": "example"}]}},
    "p03": {"type": "icons", "items": [
        {"label": "Cycle time", "sub": "How often you finish", "icon": "clock", "with": 0},
        {"label": "TAKT", "sub": "Pace demand needs", "icon": "wave", "with": 1},
        {"label": "Lead time", "sub": "Order to finish", "icon": "calendar", "with": 2},
        {"label": "UPH", "sub": "Good units per hour", "icon": "count", "with": 3}],
        "then": {"type": "stat", "value": 150, "icon": "count", "label": "monitors an hour needed",
                 "unit": "TAKT 24 seconds", "with": "example"}},
    "p04": {"type": "ladder", "top": "SHORTFALL", "bottom": "HEADROOM", "items": [
        {"label": "Above TAKT", "icon": "warning", "tone": "bad", "with": 0},
        {"label": "Equal to TAKT", "icon": "scale", "with": 1},
        {"label": "Below TAKT", "icon": "check", "tone": "good", "with": 2}],
        "then": {"type": "bars", "label": "TAKT", "value": 24, "suffix": " s", "with": "example", "items": [
            {"label": "Station C", "value": 28, "tone": "bad", "with": "example"}]}},
    "p05": {"type": "flow", "items": [
        {"label": "Purpose and station", "icon": "pin", "with": 0},
        {"label": "Conditions", "icon": "clipboard", "with": 1},
        {"label": "Normal cycles only", "icon": "clock", "with": 2},
        {"label": "Explain to operator", "icon": "person", "tone": "good", "with": 3}]},
    "p06": {"type": "bars", "label": "", "note": "Station C elements: 28 s in total", "with": "example", "items": [
        {"label": "Load", "value": 4, "with": "example"},
        {"label": "Scan", "value": 3, "with": "example"},
        {"label": "Test", "value": 13, "with": "example"},
        {"label": "Serial label", "value": 4, "with": "example"},
        {"label": "Unload", "value": 3, "with": "example"},
        {"label": "Wait", "value": 1, "tone": "bad", "with": "example"}]},
    "p07": {"type": "bars", "label": "", "note": "Ten cycles timed at station C (seconds)", "items": [
        {"label": "Fastest", "value": 26, "tone": "good", "with": 1},
        {"label": "Average", "value": 28, "with": 1},
        {"label": "Slowest", "value": 32, "tone": "bad", "with": "example"}]},
    "p08": {"type": "compare", "before": {"label": "Station C", "value": 129}, "after": {"label": "Demand", "value": 150},
            "unit": "monitors an hour", "note": "3,600 ÷ 28 ≈ 129", "with": 1},
    "p09": {"type": "icons", "items": [
        {"label": "Averages hide", "icon": "search", "tone": "bad", "with": 0},
        {"label": "Time order", "icon": "chartUp", "with": 1},
        {"label": "Keep long cycles", "icon": "lock", "with": 2},
        {"label": "Spread, % over TAKT", "icon": "scale", "with": 3}],
        "then": {"type": "stat", "value": 3, "suffix": " / 10", "icon": "clock", "label": "cycles at 30 seconds or more",
                 "unit": "station C", "with": "example"}},
    "p10": {"type": "bars", "label": "TAKT", "value": 24, "suffix": " s", "with": "example", "items": [
        {"label": "A", "value": 19, "with": "example"},
        {"label": "B", "value": 22, "with": "example"},
        {"label": "C", "value": 28, "tone": "bad", "with": "example"},
        {"label": "D", "value": 21, "with": "example"}]},
    "p11": {"type": "icons", "items": [
        {"label": "Method", "icon": "clipboard", "with": 1},
        {"label": "Design", "icon": "shape", "with": 1},
        {"label": "Machine", "icon": "gear", "with": 1},
        {"label": "Waiting", "icon": "clock", "with": 1}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Labels at an angle", "icon": "label", "tone": "bad", "with": "example"},
            {"label": "Scan retries", "icon": "barcode", "tone": "bad", "with": "example"},
            {"label": "Serial label inside the cycle", "icon": "sticker", "tone": "bad", "with": "example"}]}},
    "p12": {"type": "steps", "items": [
        {"label": "Eliminate", "with": 0}, {"label": "Combine", "with": 0},
        {"label": "Rearrange", "with": 0}, {"label": "Simplify", "with": 0}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Before", "sub": "Labels at an angle, scan retries", "icon": "barcode", "tone": "bad", "with": "example"},
            {"label": "Label guide", "sub": "Reads first time", "icon": "check", "tone": "good", "with": "example"}]}},
    "p13": {"type": "bars", "label": "TAKT", "value": 24, "suffix": " s", "with": "example", "items": [
        {"label": "A", "value": 23, "with": "example"},
        {"label": "B", "value": 22, "with": "example"},
        {"label": "C", "value": 23, "tone": "good", "with": "example"},
        {"label": "D", "value": 21, "with": "example"}]},
    "p14": {"type": "flow", "items": [
        {"label": "Trial: shifts, models", "icon": "calendar", "with": 0},
        {"label": "Spread, FPY, output", "icon": "chartUp", "with": 1},
        {"label": "Standard work, training", "icon": "clipboard", "with": 2},
        {"label": "Trigger: 3 over TAKT", "icon": "warning", "tone": "good", "with": "example"}]},
    "p15": {"type": "timeline", "items": [
        {"label": "Define and baseline", "sub": "Week 1", "icon": "clock", "with": 0},
        {"label": "Bottleneck", "sub": "Week 2", "icon": "search", "with": 1},
        {"label": "Trial", "sub": "Week 3", "icon": "wrench", "with": 2},
        {"label": "Standardize", "sub": "Week 4", "icon": "check", "tone": "good", "with": 3}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "A station's cycle time is 30 seconds. What is its theoretical output per hour?",
        "options": ["90 units", "120 units", "180 units"],
        "correct": 1,
        "explanation": "Hourly output = 3,600 ÷ cycle time = 3,600 ÷ 30 = 120 units an hour, before any losses.",
        "q_script": "Swali fupi. Muda wa mzunguko wa kituo ni sekunde thelathini. Uzalishaji wake wa "
                    "kinadharia kwa saa ni upi? Fikiria kidogo.",
        "a_script": "Ni mia moja ishirini. Gawanya sekunde za saa kwa muda wa mzunguko, na kumbuka, hiyo ni "
                    "kabla ya hasara yoyote.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "After a change, a station's cycle time drops from 28 to 22 seconds, but first pass yield "
                    "falls. What now?",
        "options": ["Standardize it: the station is faster",
                    "Hold the change and find why quality dropped",
                    "Add a final inspector to catch the defects"],
        "correct": 1,
        "explanation": "A faster cycle that makes more defects isn't an improvement. Hold the change, find why "
                       "yield fell, and only standardize once quality holds.",
        "q_script": "Moja zaidi, na hili ni tukio. Baada ya mabadiliko, kituo kinakuwa haraka kwa sekunde "
                    "sita. Lakini mavuno ya mara ya kwanza yanashuka. Timu ifanye nini? Fikiria.",
        "a_script": "Sitisha mabadiliko, na tafuta kwa nini ubora ulishuka. Mzunguko wa kasi unaoleta kasoro "
                    "zaidi si uboreshaji hata kidogo.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
