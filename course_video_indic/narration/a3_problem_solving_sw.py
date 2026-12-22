"""a3_problem_solving in Swahili, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Swahili neural female voice (sw-KE-ZuriNeural).

  bash tools/build_hindi.sh a3_problem_solving_sw --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "a3_sw"
NAME = "a3_problem_solving_sw"
LANG = "sw"
VOICE = "sw-KE-ZuriNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Swahili script for the voice. Longest first.
SPOKEN = {
    "Burn Down Chart": "ben daun chati",
    "Five Whys": "faivu wais",
    "Ishikawa": "Ishikawa",
    "Genbutsu": "Genbutsu",
    "Genjitsu": "Genjitsu",
    "Pareto": "Pareto",
    "Gemba": "Gemba",
    "PDCA": "pii dii sii ei",
    "MES": "emu ii esi",
    "SOP": "esi ou pii",
    "A3": "ei tatu",
    "3G": "tatu jii",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Seva mia tano sabini na sita zilishindwa jaribio la kwanza la kuwasha kwa wiki nne. "
    "Suluhisho la kwanza? Ongeza wakaguzi wawili. Umewahi kuona hili? Katika somo hili, "
    "utajifunza utatuzi wa matatizo wa A3. Utaona jinsi ya kueleza hadithi nzima ya tatizo "
    "kwenye ukurasa mmoja, kutoka pengo halisi hadi suluhisho lililothibitishwa. Tutamfuata "
    "Karthik, mhandisi wa majaribio kwenye laini ya kuunganisha seva, anapoandika A3 yake ya "
    "kwanza."
)
OUTRO_SCRIPT = (
    "Basi, mambo matatu ya kukumbuka. Anza na pengo linalopimika, kamwe si kisababishi wala "
    "suluhisho. Nenda ukaone, na thibitisha kila kisababishi kwa ushahidi. Na sanifisha tu "
    "kile ambacho majaribio yako yalithibitisha kweli. Hiki ndicho kitendo chako wiki hii. "
    "Chagua tatizo moja linalojirudia, na uandike kauli yake ya tatizo kwenye karatasi ya A3. "
    "Hongera kwa kumaliza somo hili. Kisha, utajifunza Burn Down Chart, kufuatilia kazi dhidi "
    "ya muda."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What an A3 Is",
        "points": [("Named after the A3 paper size", "A3 imepewa jina"),
                   ("The whole problem story on one page", "Inaeleza hadithi nzima"),
                   ("Define, find causes, test, sustain", "Unafafanua tatizo"),
                   ("Visual, and built as a team", "Ni ya kuona")],
        "example": "Karthik's report said “operators are careless”. His manager handed back one blank A3 "
                   "sheet.",
        "example_cue": "Ripoti yake ilisema",
        "script": "A3 imepewa jina la ukubwa wa karatasi. Inaeleza hadithi nzima ya tatizo kwenye ukurasa "
                  "mmoja. Unafafanua tatizo, unatafuta visababishi halisi, unajaribu suluhisho na kudumisha "
                  "matokeo. Ni ya kuona, na mnaijenga kama timu. Hivi ndivyo Karthik alivyokutana na A3 "
                  "yake ya kwanza. Ripoti yake ilisema waendeshaji ni wazembe. Meneja wake aliirudisha, "
                  "pamoja na karatasi tupu ya A3. Basi tatizo hasa ni nini?",
    },
    {
        "key": "p02", "num": 2, "title": "Problems Are Gaps",
        "points": [("A problem is a measurable gap", "Tatizo ni pengo"),
                   ("Don't jump from complaint to solution", "A3 inakuzuia kuruka"),
                   ("A gap can be measured and investigated", "Unaweza kupima pengo")],
        "example": "“Operators are careless” is blame. “Boot failures rose to 4.8%” is a gap.",
        "example_cue": "Linganisha kauli mbili",
        "script": "Hili ndilo wazo kuu. Tatizo ni pengo, kati ya kinachotokea na kiwango unachohitaji. A3 "
                  "inakuzuia kuruka kutoka lalamiko moja kwa moja hadi suluhisho. Linganisha kauli mbili. "
                  "Waendeshaji ni wazembe ni lawama. Hitilafu za kuwasha zilipanda hadi asilimia nne nukta "
                  "nane. Hilo ni pengo. Unaweza kupima pengo. Unaweza pia kulichunguza. Ni kauli ipi "
                  "unasikia zaidi kazini kwako?",
    },
    {
        "key": "p03", "num": 3, "title": "Where A3 Fits: PDCA",
        "points": [("Problems that keep coming back", "Itumie kwa matatizo"),
                   ("Problems teams must solve together", "Inang'aa pale"),
                   ("Built on Plan · Do · Check · Act", "inafuata PDCA")],
        "example": "Karthik's boot failures: repeated, costly and cross-functional.",
        "example_cue": "Hitilafu za kuwasha za Karthik",
        "script": "A3 inafaa wapi? Itumie kwa matatizo yanayojirudia. Kasoro za mara kwa mara, mashine "
                  "kusimama, uhaba na uzalishaji uliokosa lengo ni mifano mizuri. Inang'aa pale Uzalishaji, "
                  "Ubora na Uhandisi wanapolazimika kutatua jambo pamoja. Na chini yake, inafuata PDCA. "
                  "Unapanga, kisha unafanya majaribio madogo. Unakagua matokeo dhidi ya lengo. Kisha "
                  "unatenda, kwa kusanifisha au kufikiri upya. Hitilafu za kuwasha za Karthik zinafaa "
                  "kabisa. Basi nini kinaingia kwenye karatasi yako?",
    },
    {
        "key": "p04", "num": 4, "title": "Anatomy of an A3",
        "points": [("Left: background, current condition, target", "Upande wa kushoto"),
                   ("Root-cause analysis: why the gap exists", "Uchambuzi wa chanzo kikuu unaeleza"),
                   ("Right: countermeasures, plan, follow-up", "Upande wa kulia"),
                   ("Each panel answers one question", "Kila kisanduku kinajibu")],
        "example": "Karthik's sheet: seven panels, one page, read left to right.",
        "example_cue": "Karatasi ya Karthik ina",
        "script": "Fikiria karatasi. Upande wa kushoto unaeleza hadithi hadi sasa. Usuli unasema kwa nini "
                  "ni muhimu sasa. Hali ya sasa inaonyesha kinachotokea kweli. Lengo linasema matokeo gani, "
                  "kufikia lini. Uchambuzi wa chanzo kikuu unaeleza kwa nini pengo lipo. Upande wa kulia "
                  "unahamia kwenye vitendo, kwa hatua za kukabili, mpango na ufuatiliaji. Kila kisanduku "
                  "kinajibu swali moja. Karatasi ya Karthik ina visanduku saba, vinavyosomwa kushoto kwenda "
                  "kulia. Unaweza kutaja swali la kila kimoja?",
    },
    {
        "key": "p05", "num": 5, "title": "The Problem Statement",
        "points": [("Name the gap, never a cause", "inataja pengo"),
                   ("Line · product · period · measure", "Taja laini"),
                   ("Clear denominator, same definitions", "Tumia kigawanyo kimoja wazi"),
                   ("No blame, no solution", "Hakuna lawama")],
        "example": "Line 2, last month: 4.8% of 12,000 servers failed first boot test, vs a 1.5% reference.",
        "example_cue": "Hii ndiyo ya Karthik",
        "script": "Sasa, kisanduku kigumu zaidi kukipata sawa. Kauli nzuri ya tatizo inataja pengo, lakini "
                  "haidai kisababishi kamwe. Taja laini, bidhaa, kipindi na kipimo. Tumia kigawanyo kimoja "
                  "wazi na fasili zilezile. Hii ndiyo ya Karthik. Mwezi uliopita kwenye Laini ya Pili, "
                  "hitilafu za jaribio la kwanza la kuwasha zilikuwa wastani wa asilimia nne nukta nane. "
                  "Rejeo lilikuwa moja nukta tano, kwa seva elfu kumi na mbili. Umeona kinachokosekana? "
                  "Hakuna lawama, wala suluhisho.",
    },
    {
        "key": "p06", "num": 6, "title": "Go and See: the 3G",
        "points": [("Gemba: the real place", "Gemba ni mahali halisi"),
                   ("Genbutsu: the real things", "Genbutsu ni"),
                   ("Genjitsu: the real facts", "Genjitsu ni")],
        "example": "7 of 10 failed servers at the bench: a memory module sitting slightly raised.",
        "example_cue": "Karthik aliweka seva kumi",
        "script": "Kabla ya kufungua spreadsheet, nenda ukaone. Lean inaita hii 3G. Gemba ni mahali halisi, "
                  "kwa hiyo unasimama kwenye kituo cha majaribio. Genbutsu ni vitu halisi, kama seva "
                  "zilizoshindwa, fixture na kumbukumbu za majaribio. Genjitsu ni ukweli halisi, "
                  "unaouhakiki mwenyewe. Karthik aliweka seva kumi zilizoshindwa mezani. Katika saba kati "
                  "yake, moduli ya kumbukumbu ilikaa juu kidogo. Je, ripoti ingemwonyesha hilo?",
    },
    {
        "key": "p07", "num": 7, "title": "Data You Can Trust",
        "points": [("One clear definition", "huanza na fasili wazi"),
                   ("Count unique units: retests can't hide failures", "Kwa nini za kipekee?"),
                   ("Check timestamps, serials, calibration", "Je, muda umerekodiwa sawa"),
                   ("Line log matches the MES", "Je, kumbukumbu za laini")],
        "example": "First-pass failure rate = unique servers failing their first valid test ÷ unique servers "
                   "tested.",
        "example_cue": "Kiwango cha hitilafu cha mara ya kwanza ni",
        "script": "Data nzuri huanza na fasili wazi. Kanuni ya Karthik ilikuwa rahisi. Kiwango cha hitilafu "
                  "cha mara ya kwanza ni seva za kipekee zilizoshindwa jaribio la kwanza halali, gawanya "
                  "kwa seva za kipekee zilizojaribiwa. Kwa nini za kipekee? Majaribio ya marudio yanaweza "
                  "kuficha hitilafu, au kuhesabu seva moja mara mbili. Kisha kagua data yenyewe. Je, muda "
                  "umerekodiwa sawa, na kila namba ya seriali ni ya kipekee? Je, kipimaji kimesawazishwa? "
                  "Je, kumbukumbu za laini zinalingana na MES? Hapo tu ndipo unaweza kuamini chati yako.",
    },
    {
        "key": "p08", "num": 8, "title": "Seeing the Gap",
        "points": [("Weekly trend: rising every week", "Mwenendo wa kila wiki"),
                   ("About 400 extra failures", "Hiyo ni karibu mia nne"),
                   ("Pareto: sort failures by mode", "Kisha chati ya Pareto")],
        "example": "Memory not detected: 288 of 576 failures, half of the total.",
        "example_cue": "Kumbukumbu kutotambuliwa",
        "script": "Basi chati ilionyesha nini? Mwenendo wa kila wiki wa Karthik ulipanda kila wiki. Kufikia "
                  "wiki ya nne, ulifika asilimia tano na nusu. Kwa kiwango cha rejeo, ungetarajia takriban "
                  "hitilafu mia moja themanini. Alikuwa na mia tano sabini na sita. Hiyo ni karibu mia nne "
                  "za ziada. Kisha chati ya Pareto ilizigawa kwa aina ya hitilafu. Kumbukumbu kutotambuliwa "
                  "ilikuwa nusu yake. Pengo liko wazi, lakini halithibitishi kisababishi. Ungeanzia wapi?",
    },
    {
        "key": "p09", "num": 9, "title": "Target & Scope",
        "points": [("Target: 2% or less within 6 weeks", "La Karthik lilikuwa wazi"),
                   ("Guardrails: test time, retests, escapes", "Ongeza pia vizuizi vya usalama"),
                   ("Scope: what's in, what's out", "Kisha weka wigo")],
        "example": "Out of scope: loosening the test limits to look better.",
        "example_cue": "Kulegeza mipaka ya jaribio",
        "script": "Kisha, weka lengo linalojaribika kweli. La Karthik lilikuwa wazi. Punguza hitilafu za "
                  "jaribio la kwanza la kuwasha kwenye Laini ya Pili hadi asilimia mbili au chini, ndani ya "
                  "wiki sita. Ongeza pia vizuizi vya usalama, kama muda wa jaribio, kiwango cha marudio na "
                  "kasoro zilizovuja. Vinahakikisha hushindi kwa kudanganya. Kisha weka wigo. Hitilafu za "
                  "kumbukumbu kwenye Laini ya Pili zimo. Kulegeza mipaka ya jaribio hakumo. Unaona umuhimu "
                  "wake?",
    },
    {
        "key": "p10", "num": 10, "title": "Exploring Causes: Ishikawa",
        "points": [("Think broadly first", "fikiri kwa upana"),
                   ("Six M's: people, machine, method…", "Unapanga visababishi vinavyowezekana"),
                   ("Every branch is a guess until checked", "Kila tawi ni dhana tu")],
        "example": "Is insertion trained? Has the chassis changed? Does latching vary by lot?",
        "example_cue": "Timu ya Karthik iliuliza",
        "script": "Sasa, kwa nini pengo lipo? Kwanza, fikiri kwa upana kwa mchoro wa Ishikawa. Unapanga "
                  "visababishi vinavyowezekana katika M sita. Watu, mashine, mbinu, malighafi, vipimo na "
                  "mazingira. Timu ya Karthik iliuliza maswali katika kila moja. Je, mbinu ya kuingiza "
                  "imefundishwa? Je, chassis imebadilika? Je, kufunga kishikio cha moduli kunatofautiana "
                  "kwa kila bechi? Lakini kuwa makini. Kila tawi ni dhana tu hadi ulikague. Basi "
                  "unapunguzaje?",
    },
    {
        "key": "p11", "num": 11, "title": "Root Cause: Five Whys",
        "points": [("Ask why, step by step", "chimba ndani kwa Five Whys"),
                   ("End at a process cause you can fix", "Hicho ni kisababishi cha mchakato"),
                   ("A chain isn't proof: test it", "Lakini mnyororo")],
        "example": "Root cause: work instructions weren't reviewed when the chassis changed.",
        "example_cue": "Maelekezo ya kazi hayakupitiwa",
        "script": "Kisha chimba ndani kwa Five Whys. Kwa nini seva zilishindwa jaribio la kuwasha? Moduli "
                  "ya kumbukumbu haikukaa kikamilifu. Kwa nini? Kishikio kilifunga kabla moduli haijashuka "
                  "kabisa. Kwa nini? Chassis mpya iliacha nafasi ndogo ya kubonyeza moja kwa moja. Kwa nini "
                  "mbinu haikubadilishwa? Maelekezo ya kazi hayakupitiwa chassis ilipobadilika. Hicho ni "
                  "kisababishi cha mchakato unachoweza kurekebisha. Lakini mnyororo si uthibitisho. Karthik "
                  "alibonyeza moduli kwa mshazari, na hitilafu ilitokea kila mara.",
    },
    {
        "key": "p12", "num": 12, "title": "Countermeasures & Containment",
        "points": [("Break the verified cause", "zinazovunja kisababishi"),
                   ("Judge: effect, risk, cost, sustain", "Pima kila moja"),
                   ("Contain now, fix for good", "Wakati huo huo, dhibiti")],
        "example": "Insertion guide · latch check · work-instruction review on every chassis change",
        "example_cue": "Timu ya Karthik ilichagua tatu",
        "script": "Sasa chagua hatua za kukabili zinazovunja kisababishi. Timu ya Karthik ilichagua tatu. "
                  "Kielekezi cha kuingiza kinachoweka moduli sawa. Ukaguzi wa kishikio kabla seva "
                  "haijaondoka kituoni. Na mapitio ya maelekezo ya kazi kila chassis inapobadilika. Pima "
                  "kila moja kwa matokeo, hatari, gharama na urahisi wa kuidumisha. Wakati huo huo, "
                  "dhibiti. Seva zinazoshukiwa zilizuiliwa na kukaguliwa upya. Udhibiti unamlinda mteja "
                  "wako, lakini si suluhisho.",
    },
    {
        "key": "p13", "num": 13, "title": "Plan & Owners",
        "points": [("One owner, a due date, evidence", "mpango wako unataja mmiliki mmoja"),
                   ("Weeks 1–2: confirm cause, pilot", "Uhandisi wa majaribio unathibitisha"),
                   ("Weeks 3–4: update SOP, train every shift", "Matengenezo na uzalishaji"),
                   ("Weeks 5–6: verify the results", "Ubora unahakiki")],
        "example": "Stuck? Escalate with the exact blocker and the decision you need.",
        "example_cue": "Umekwama?",
        "script": "Kitendo kisicho na mmiliki mara chache hufanyika. Kwa hiyo mpango wako unataja mmiliki "
                  "mmoja, tarehe ya mwisho na ushahidi kwa kila kitendo. Uhandisi wa majaribio "
                  "unathibitisha kisababishi wiki ya kwanza. Uhandisi wa mchakato unajaribu kielekezi wiki "
                  "ya pili. Matengenezo na uzalishaji wanasasisha SOP na kufundisha kila zamu kufikia wiki "
                  "ya nne. Ubora unahakiki matokeo wiki ya tano na sita. Umekwama? Peleka juu ukitaja "
                  "kizuizi hasa. Basi utajuaje kimefanya kazi?",
    },
    {
        "key": "p14", "num": 14, "title": "Pilot & Check",
        "points": [("Same product mix as the baseline", "zenye mchanganyiko uleule wa bidhaa"),
                   ("4.8% down to 1.6%: target met", "Hitilafu zilishuka"),
                   ("Guardrails checked too", "alikagua vizuizi vya usalama"),
                   ("Missed? Revisit the cause, not the target", "Kama isingedumu")],
        "example": "Pilot: 48 failures in 3,000 servers = 1.6%.",
        "example_cue": "Karthik aliyafanya",
        "script": "Majaribio ni jaribio la kisayansi, si tangazo. Karthik aliyafanya kwa seva elfu tatu, "
                  "zenye mchanganyiko uleule wa bidhaa kama msingi. Hitilafu zilishuka hadi asilimia moja "
                  "nukta sita. Lengo limefikiwa. Lakini alikagua vizuizi vya usalama pia. Muda wa jaribio "
                  "ulibaki thabiti, na hakuna aina nyingine ya hitilafu iliyoongezeka. Je, ilidumu kila "
                  "zamu? Ndiyo. Kama isingedumu, ungerudi kwenye kisababishi, usibadilishe lengo kimyakimya "
                  "kamwe.",
    },
    {
        "key": "p15", "num": 15, "title": "Sustain & Your 30-Day A3",
        "points": [("Update SOP, checklist, training", "Sasisha SOP"),
                   ("Shift-start check; review at 30/60/90 days", "Ongeza ukaguzi wa kishikio"),
                   ("Copy only to lines that truly match", "Inakili kwenye laini nyingine"),
                   ("Your own A3 in 30 days", "Sasa ni zamu yako")],
        "example": "Days 1–5: one real problem, baseline at the gemba. Day 20: causes and pilot. Day 30: "
                   "present your A3.",
        "example_cue": "Katika siku tano za kwanza",
        "script": "Mwisho, fanya njia mpya kuwa njia ya kawaida. Sasisha SOP, orodha ya ukaguzi na mafunzo. "
                  "Ongeza ukaguzi wa kishikio kila mwanzo wa zamu, na kagua mwenendo baada ya siku "
                  "thelathini, sitini na tisini. Inakili kwenye laini nyingine baada tu ya kuhakikisha "
                  "zinalingana kweli. Sasa ni zamu yako. Katika siku tano za kwanza, chagua tatizo moja "
                  "halisi na kagua msingi wake kwenye Gemba. Kufikia siku ya ishirini, thibitisha "
                  "visababishi na fanya majaribio. Kufikia siku ya thelathini, wasilisha A3 yako.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "A3 paper size", "icon": "label", "with": 0},
        {"label": "One-page story", "icon": "clipboard", "with": 1},
        {"label": "Causes, tests, results", "icon": "search", "with": 2},
        {"label": "Built as a team", "icon": "person", "with": 3}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "“Operators are careless”", "sub": "Karthik's first report", "icon": "cross", "tone": "bad", "with": "example"},
            {"label": "One blank A3 sheet", "sub": "His manager's answer", "icon": "clipboard", "tone": "good", "with": "example"}]}},
    "p02": {"type": "versus", "items": [
        {"label": "Blame", "sub": "“Operators are careless”", "icon": "person", "tone": "bad", "with": "example"},
        {"label": "Gap", "sub": "Boot failures up to 4.8%", "icon": "chartUp", "tone": "good", "with": "example"}]},
    "p03": {"type": "icons", "items": [
        {"label": "Repeated defects", "icon": "warning", "with": 0},
        {"label": "Downtime, shortages", "icon": "clock", "with": 0},
        {"label": "Cross-functional", "icon": "person", "with": 1}],
        "then": {"type": "flow", "with": 2, "items": [
            {"label": "Plan", "icon": "clipboard", "with": 2},
            {"label": "Do", "sub": "Small pilot", "icon": "wrench", "with": 2},
            {"label": "Check", "sub": "Against target", "icon": "search", "with": 2},
            {"label": "Act", "sub": "Standardize", "icon": "check", "tone": "good", "with": 2}]}},
    "p04": {"type": "doc", "items": [
        {"label": "Background · why now", "icon": "label", "with": 0},
        {"label": "Current condition · target", "icon": "chartUp", "with": 0},
        {"label": "Root cause · why the gap", "icon": "search", "with": 1},
        {"label": "Countermeasures · plan", "icon": "wrench", "with": 2},
        {"label": "Follow-up · did it work?", "icon": "check", "with": 2}]},
    "p05": {"type": "versus", "items": [
        {"label": "Weak", "sub": "“Quality is poor everywhere”", "icon": "cross", "tone": "bad", "with": 0},
        {"label": "Precise", "sub": "Line 2 · last month · 4.8% vs 1.5%", "icon": "check", "tone": "good", "with": "example"}]},
    "p06": {"type": "icons", "items": [
        {"label": "Gemba", "sub": "Real place", "icon": "walk", "with": 0},
        {"label": "Genbutsu", "sub": "Real things", "icon": "chip", "with": 1},
        {"label": "Genjitsu", "sub": "Real facts", "icon": "search", "with": 2}],
        "then": {"type": "stat", "value": 7, "suffix": " / 10", "icon": "chip", "label": "failed servers on the bench",
                 "unit": "a memory module sitting slightly raised", "with": "example"}},
    "p07": {"type": "flow", "items": [
        {"label": "Clear definition", "icon": "clipboard", "with": 0},
        {"label": "Unique servers", "icon": "count", "with": 1},
        {"label": "Timestamps, serials", "icon": "barcode", "with": 2},
        {"label": "Log matches MES", "icon": "check", "tone": "good", "with": 3}]},
    "p08": {"type": "bars", "label": "", "note": "First boot-test failures per 1,000 servers, by week", "items": [
        {"label": "W1", "value": 41, "with": 0},
        {"label": "W2", "value": 46, "with": 0},
        {"label": "W3", "value": 50, "with": 0},
        {"label": "W4", "value": 55, "tone": "bad", "with": 0}],
        "then": {"type": "bars", "label": "", "note": "Failure modes: 576 first-pass failures", "with": 2, "items": [
            {"label": "Memory", "value": 288, "tone": "bad", "with": 2},
            {"label": "Fan", "value": 144, "with": 2},
            {"label": "Network", "value": 86, "with": 2},
            {"label": "Other", "value": 58, "with": 2}]}},
    "p09": {"type": "icons", "items": [
        {"label": "Target", "sub": "≤ 2% in 6 weeks", "icon": "pin", "tone": "good", "with": 0},
        {"label": "Guardrails", "sub": "Test time, retests, escapes", "icon": "shield", "with": 1}],
        "then": {"type": "versus", "with": 2, "items": [
            {"label": "Out of scope", "sub": "Loosening test limits", "icon": "cross", "tone": "bad", "with": 2},
            {"label": "In scope", "sub": "Memory failures, Line 2", "icon": "check", "tone": "good", "with": 2}]}},
    "p10": {"type": "icons", "items": [
        {"label": "People", "icon": "person", "with": 1},
        {"label": "Machine", "icon": "gear", "with": 1},
        {"label": "Method", "icon": "clipboard", "with": 1},
        {"label": "Material", "icon": "box", "with": 1},
        {"label": "Measurement", "icon": "scale", "with": 1},
        {"label": "Environment", "icon": "wave", "with": 1}]},
    "p11": {"type": "steps", "items": [
        {"label": "Module not fully seated", "with": 0},
        {"label": "Latch closed too early", "with": 0},
        {"label": "Less room in new chassis", "with": 0},
        {"label": "Instructions not reviewed", "with": "example"}],
        "then": {"type": "stat", "value": 100, "suffix": "%", "icon": "test", "label": "fault reproduced",
                 "unit": "pressing modules at an angle", "with": 2}},
    "p12": {"type": "flow", "items": [
        {"label": "Insertion guide", "icon": "shape", "with": "example"},
        {"label": "Latch check", "icon": "sensor", "with": "example"},
        {"label": "Review on chassis change", "icon": "clipboard", "tone": "good", "with": "example"}],
        "then": {"type": "flow", "with": 2, "items": [
            {"label": "Containment", "sub": "Protects the customer now", "icon": "lock", "with": 2},
            {"label": "Countermeasure", "sub": "Removes the cause for good", "icon": "key", "tone": "good", "with": 2}]}},
    "p13": {"type": "timeline", "items": [
        {"label": "Confirm cause, pilot", "sub": "Weeks 1–2", "icon": "test", "with": 1},
        {"label": "Update SOP, train", "sub": "Weeks 3–4", "icon": "clipboard", "with": 2},
        {"label": "Verify results", "sub": "Weeks 5–6", "icon": "check", "tone": "good", "with": 3}]},
    "p14": {"type": "compare", "before": {"label": "Baseline", "value": 4.8}, "after": {"label": "Pilot", "value": 1.6},
            "decimals": 1, "suffix": "%", "unit": "servers failing first boot test",
            "note": "Target ≤ 2%: met", "with": 1},
    "p15": {"type": "timeline", "items": [
        {"label": "One real problem, baseline", "sub": "Days 1–5", "icon": "walk", "with": "example"},
        {"label": "Causes and pilot", "sub": "By day 20", "icon": "search", "with": "example"},
        {"label": "Present your A3", "sub": "Day 30", "icon": "clipboard", "tone": "good", "with": "example"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "Which is the best A3 problem statement?",
        "options": ["Operators are careless when fitting memory",
                    "Line 2 first boot-test failures averaged 4.8% vs 1.5% over 4 weeks",
                    "We need two more inspectors at test"],
        "correct": 1,
        "explanation": "It names the line, period and measure, with a reference, and claims no cause. The others "
                       "are a blame and a solution.",
        "q_script": "Swali fupi. Ipi kati ya hizi ndiyo kauli bora ya tatizo ya A3? Chukua sekunde chache.",
        "a_script": "Ni ya pili. Inataja laini, kipindi na kipimo, na haidai kisababishi. Nyingine ni lawama "
                    "na suluhisho.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "Karthik's pilot meets the target, but the retest rate doubles. What should he do?",
        "options": ["Standardize anyway: the target is met",
                    "Investigate the guardrail before standardizing",
                    "Raise the target to 3% to be safe"],
        "correct": 1,
        "explanation": "A guardrail moved, so the change may be hiding failures in retests instead of removing "
                       "them. Understand it before you standardize.",
        "q_script": "Moja zaidi, ni kisa cha mfano. Majaribio ya Karthik yanafikia lengo, lakini kiwango cha "
                    "marudio kinaongezeka mara mbili. Afanye nini? Fikiria.",
        "a_script": "Chunguza kabla ya kusanifisha. Kizuizi cha usalama kimesogea, kwa hiyo suluhisho huenda "
                    "linaficha hitilafu, si kuziondoa.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
