"""jidoka in Swahili, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Swahili neural female voice (sw-KE-ZuriNeural).

  bash tools/build_hindi.sh jidoka_sw --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "jd_sw"
NAME = "jidoka_sw"
LANG = "sw"
VOICE = "sw-KE-ZuriNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Swahili script for the voice. Longest first.
SPOKEN = {
    "Sakichi Toyoda": "Sakichi Toyoda",
    "Poka Yoke": "Poka Yoke",
    "Jidoka": "Jidoka",
    "Kaizen": "Kaizen",
    "Andon": "Andon",
    "PFMEA": "pii efu emu ii ei",
    "SOP": "esi ou pii",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Mashine ya gundi ilifanya kazi vizuri usiku kucha. Lakini pua yake iliziba nusu. "
    "Asubuhi, vifaa mia moja arobaini vya wagonjwa vilikuwa na gundi nyembamba. Unalijua "
    "hili? Katika somo hili, utajifunza Jidoka, mitambo yenye mguso wa binadamu. Utaona "
    "mchakato ukigundua tatizo, ukijisimamisha, na kuita msaada, kabla kasoro "
    "hazijarundikana. Tutamfuata Anjali, mhandisi wa mchakato wa laini hiyo."
)
OUTRO_SCRIPT = (
    "Basi, mambo matatu ya kukumbuka. Fafanua kawaida kwanza, ili mchakato ujue isiyo ya "
    "kawaida inaonekanaje. Gundua, simamisha na zuia kwenye chanzo, na usipitishe kasoro. Na "
    "chukulia kila kusimama kama somo, ukirekebisha chanzo kisijirudie. Hatua yako wiki hii. "
    "Chagua mchakato mmoja wa kiotomatiki, na uandike nini kinapaswa kuusimamisha. Kazi nzuri "
    "kukamilisha somo hili. Ijayo, utajifunza Kaizen."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Jidoka Is",
        "points": [("Detect an abnormality", "unaogundua hali isiyo ya kawaida"),
                   ("Stop or contain", "Unasimamisha au kuzuia"),
                   ("Correct, then prevent", "Kisha watu wanarekebisha")],
        "example": "Anjali's dispenser seals the front bezel of every patient monitor.",
        "example_cue": "Changamoto ya Anjali",
        "script": "Jidoka huitwa mitambo yenye mguso wa binadamu. Ni mchakato unaogundua hali isiyo ya "
                  "kawaida wenyewe. Unasimamisha au kuzuia kazi, kasoro isiendelee. Kisha watu "
                  "wanarekebisha, na kuzuia isitokee tena. Changamoto ya Anjali ilikuwa mashine ya gundi. "
                  "Inafunga fremu ya mbele ya kila kifaa. Basi nini hubadilika ukiongeza Jidoka?",
    },
    {
        "key": "p02", "num": 2, "title": "Without and With Jidoka",
        "points": [("Defects travel vs caught at source", "Bila Jidoka, kasoro"),
                   ("Hesitation vs clear stop rules", "Watu wanasita"),
                   ("Inspection vs built-in quality", "ubora unategemea")],
        "example": "Without it: 140 thin seals, found at leak test the next morning.",
        "example_cue": "Bila hiyo",
        "script": "Bila Jidoka, kasoro hupita vituo vingi kabla mtu hajaiona. Watu wanasita kusimamisha, "
                  "kwa sababu hakuna aliyewaruhusu. Kuchambua kunakuwa kawaida, na ubora unategemea ukaguzi "
                  "wa mwisho. Ukiwa na Jidoka, inanaswa karibu na chanzo. Sheria za kusimamisha ziko wazi, "
                  "na ubora umejengwa ndani. Bila hiyo, Anjali alikuta gundi nyembamba mia moja arobaini "
                  "asubuhi. Wazo hili lilianzia wapi?",
    },
    {
        "key": "p03", "num": 3, "title": "Where It Came From",
        "points": [("Sakichi Toyoda's automatic loom", "Linarudi kwenye kitanzi cha kufuma cha Sakichi Toyoda"),
                   ("It stopped when a thread broke", "Kitanzi kilijisimamisha"),
                   ("One of the two pillars of TPS", "nguzo mbili")],
        "example": "Just-in-Time moves material well. Jidoka makes sure it doesn't move defects well.",
        "example_cue": "Uhusiano ni huu",
        "script": "Linarudi kwenye kitanzi cha kufuma cha Sakichi Toyoda. Ujanja haukuwa kasi. Kitanzi "
                  "kilijisimamisha uzi ulipokatika, badala ya kufuma kitambaa kibovu. Wazo hilo likawa "
                  "mojawapo ya nguzo mbili za Mfumo wa Uzalishaji wa Toyota. Uhusiano ni huu. Just-in-time "
                  "husogeza vifaa kwa ufanisi. Jidoka huhakikisha husogezi kasoro kwa ufanisi. Je, hiyo "
                  "inamaanisha watu wachache?",
    },
    {
        "key": "p04", "num": 4, "title": "People Still Matter",
        "points": [("Machines watch, people think", "Mashine zinaangalia"),
                   ("One person can run several machines", "mtu mmoja anaweza"),
                   ("Judgment, repair, improvement", "kwenye uamuzi")],
        "example": "Anjali's operator used to stare at the bead all shift. Now she runs two stations.",
        "example_cue": "Mwendeshaji wa Anjali",
        "script": "Hapana. Jidoka haiondoi watu. Mashine zinaangalia, na watu wanafikiri. Kwa kuwa mashine "
                  "inaashiria inapohitaji msaada, mtu mmoja anaweza kusimamia mashine kadhaa. Muda wake "
                  "unaenda kwenye uamuzi, matengenezo, viwango na uboreshaji. Mwendeshaji wa Anjali alikuwa "
                  "akitazama gundi zamu nzima. Sasa anaendesha vituo viwili, na kutatua matatizo. Mzunguko "
                  "unafanyaje kazi?",
    },
    {
        "key": "p05", "num": 5, "title": "Step 1: Detect",
        "points": [("Define normal first", "ufafanue kawaida"),
                   ("Then sense the deviation", "Kisha unahisi"),
                   ("Sensors, checks, tests, monitors", "Vihisi, kamera")],
        "example": "Normal bead: 2.0 to 2.4 mm wide, no gaps.",
        "example_cue": "Kwa Anjali",
        "script": "Mzunguko una hatua nne. Gundua, simamisha, rekebisha, zuia. Kugundua kunahitaji jambo "
                  "moja. Lazima ufafanue kawaida. Huwezi kuhisi isiyo ya kawaida bila kujua zuri. Kisha "
                  "unahisi mchakato ukiacha kawaida. Vihisi, kamera, majaribio, vipima nguvu na ukaguzi wa "
                  "mwendeshaji vinaweza kufanya hivi. Kwa Anjali, kawaida ilikuwa gundi ya upana wa "
                  "milimita mbili hadi mbili nukta nne, bila mapengo. Kisha nini?",
    },
    {
        "key": "p06", "num": 6, "title": "Steps 2 to 4: Stop, Correct, Prevent",
        "points": [("Stop or contain to match the risk", "Simamisha au zuia"),
                   ("Correct: restore the standard", "Kurekebisha ni"),
                   ("Prevent: remove the root cause", "Kuzuia ni")],
        "example": "Correcting isn't the same as preventing. A cleaned nozzle can block again.",
        "example_cue": "Kumbuka hili",
        "script": "Simamisha au zuia, kulingana na hatari. Inaweza kuwa kusimamisha mashine, kufunga kituo, "
                  "kushikilia kifaa, au kuzuia muamala. Kurekebisha ni kurudisha kiwango kilichoidhinishwa, "
                  "na kupata bidhaa zilizoathirika. Kuzuia ni kuondoa chanzo, na kusasisha kiwango. Kumbuka "
                  "hili. Kurekebisha si kuzuia. Pua iliyosafishwa inaweza kuziba tena kesho. Basi hii "
                  "inatofautianaje na mitambo?",
    },
    {
        "key": "p07", "num": 7, "title": "Jidoka vs Plain Automation",
        "points": [("Automation does the work", "Mitambo tu"),
                   ("Jidoka also judges the work", "Jidoka huongeza"),
                   ("Fast machines make fast defects", "Mashine ya kasi")],
        "example": "Anjali's dispenser: fully automatic, but blind. It kept dispensing all night.",
        "example_cue": "Mashine ya Anjali",
        "script": "Mitambo tu hufanya kazi. Jidoka huongeza uamuzi juu ya kazi. Mashine ya kawaida "
                  "huendelea, isipokwama. Mashine ya Jidoka husimama ikiona hitilafu iliyofafanuliwa, na "
                  "kuita mtu. Na hatari ni hii. Mashine ya kasi hutengeneza kasoro kwa kasi. Mashine ya "
                  "Anjali ilikuwa ya kiotomatiki kabisa, lakini kipofu. Iliweka gundi nyembamba usiku "
                  "kucha. Kanuni gani zikuongoze?",
    },
    {
        "key": "p08", "num": 8, "title": "Core Principles",
        "points": [("No defect forward", "Hakuna kasoro kusonga mbele"),
                   ("No abnormality hidden", "Hakuna hitilafu kufichwa"),
                   ("No repeat accepted without action", "Hakuna tatizo linalojirudia")],
        "example": "Three questions: what's normal? How do we detect a deviation? What happens next?",
        "example_cue": "Uliza maswali matatu",
        "script": "Kumbuka sheria tatu fupi. Hakuna kasoro kusonga mbele. Hakuna hitilafu kufichwa. Hakuna "
                  "tatizo linalojirudia kukubaliwa bila hatua. Tumia ugunduzi wa mashine na uamuzi wa "
                  "binadamu pamoja. Na usiwashe tena bila kujifunza kitu. Kila kusimama kuuimarishe "
                  "mchakato kidogo. Uliza maswali matatu. Kawaida ni nini? Tutagunduaje mkengeuko? Na nini "
                  "hasa hufuata? Unaweza kuyajibu kwa laini yako?",
    },
    {
        "key": "p09", "num": 9, "title": "Andon",
        "points": [("Green: normal", "Kijani ni"),
                   ("Yellow: help needed", "Njano ni"),
                   ("Red: stop, contain, escalate", "Nyekundu ni")],
        "example": "Anjali's rule: the team leader answers a yellow within two minutes.",
        "example_cue": "Kwenye laini ya Anjali",
        "script": "Andon huonyesha matatizo, kwa taa, sauti au skrini. Kijani ni kawaida, endelea kwa "
                  "kiwango. Njano ni msaada unahitajika, na kiongozi anakuja haraka. Nyekundu ni hitilafu "
                  "kubwa. Simamisha salama, zuia, na upandishe. Kisha tafuta kifaa cha mwisho kilicho sawa. "
                  "Kwenye laini ya Anjali, kiongozi hujibu njano yoyote ndani ya dakika mbili. Msaada "
                  "unafika haraka kiasi gani kwako?",
    },
    {
        "key": "p10", "num": 10, "title": "An Andon Culture",
        "points": [("A call is useful information", "Wito halisi wa Andon"),
                   ("Never punish a stop", "Usiadhibu"),
                   ("Calls may rise at first", "wito huongezeka")],
        "example": "Andon calls doubled in month one, then halved by month three.",
        "example_cue": "Kwenye laini ya Anjali",
        "script": "Andon hufanya kazi watu wakiiamini tu. Wito halisi wa Andon ni taarifa muhimu, si "
                  "usumbufu. Usiadhibu kusimama, la sivyo watu wataficha matatizo. Na tarajia mshangao. "
                  "Matatizo yakionekana, wito huongezeka mwanzoni. Kwenye laini ya Anjali, wito wa Andon "
                  "uliongezeka mara mbili mwezi wa kwanza. Kufikia mwezi wa tatu, ulipungua nusu, kwa "
                  "sababu vyanzo vilirekebishwa. Timu yako ingeita?",
    },
    {
        "key": "p11", "num": 11, "title": "Strongest Controls First",
        "points": [("Eliminate, or prevent by design", "Kwanza, ondoa"),
                   ("Detect and stop immediately", "Kisha, gundua"),
                   ("Warnings and inspection last", "Maonyo huja")],
        "example": "Good poka yoke: simple, close to the source, hard to bypass, easy to challenge-test.",
        "example_cue": "Poka Yoke nzuri",
        "script": "Tumia udhibiti imara zaidi. Kwanza, ondoa uwezekano wa kosa, au lizuie kwa muundo. "
                  "Kisha, gundua kosa na usimame mara moja. Maonyo huja baadaye, na ukaguzi wa mwisho ni "
                  "kinga ya ziada tu. Poka Yoke nzuri ni rahisi, karibu na chanzo, na ngumu kukwepa. Na ni "
                  "rahisi kuijaribu kila zamu. Basi Anjali alijenga nini?",
    },
    {
        "key": "p12", "num": 12, "title": "Anjali's Jidoka Station",
        "points": [("A sensor measures every bead", "inayopima kila gundi"),
                   ("Out of limits: dispenser stops", "mashine inasimama"),
                   ("Andon, and hold to the last good unit", "Andon inamwita")],
        "example": "First real stop: one monitor affected, not 140.",
        "example_cue": "Kusimama kwake halisi",
        "script": "Aliongeza kamera inayopima kila gundi, mara ikiwekwa. Upana ukitoka nje ya mipaka, "
                  "mashine inasimama, na kifaa kinashikiliwa. Andon inamwita kiongozi. Kila kitu tangu "
                  "kifaa cha mwisho kilicho sawa kinakaguliwa. Kusimama kwake halisi kwa kwanza kulikuja "
                  "wiki mbili baadaye. Kifaa kimoja kiliathirika, si mia moja arobaini. Lakini kwa nini pua "
                  "iliziba?",
    },
    {
        "key": "p13", "num": 13, "title": "Root Cause After the Stop",
        "points": [("Stopping reveals; analysis improves", "Kusimama kunafichua"),
                   ("Ask why, with evidence", "Kwa nini pua iliziba"),
                   ("Fix it, then standardize", "Kwa hiyo aliongeza")],
        "example": "Adhesive cured in the nozzle during breaks. No purge step in the standard.",
        "example_cue": "Gundi iliganda",
        "script": "Kusimama kunafichua tatizo. Uchambuzi wa chanzo unaufanya uboreshaji. Kwa nini pua "
                  "iliziba? Gundi iliganda ndani wakati wa mapumziko. Kwa nini? Hakukuwa na hatua ya "
                  "kusafisha baada ya kusimama. Kwa nini? Kiwango hakikuhusu mapumziko. Kwa hiyo aliongeza "
                  "usafishaji wa kiotomatiki kila kusimama, na kipima shinikizo. PFMEA na SOP zilisasishwa "
                  "pia. Ungepimaje mafanikio?",
    },
    {
        "key": "p14", "num": 14, "title": "Measure the Right Things",
        "points": [("First pass yield and escapes", "Angalia mavuno ya mara ya kwanza"),
                   ("muda wa mwitikio wa Andon", "muda wa mwitikio wa Andon"),
                   ("Repeat abnormalities", "hitilafu zinazojirudia")],
        "example": "First pass yield: 97.5% → 99.0%. Escapes: zero in 90 days.",
        "example_cue": "Matokeo ya Anjali",
        "script": "Pima mwitikio na kujirudia, si idadi ya kusimama tu. Angalia mavuno ya mara ya kwanza, "
                  "na kasoro zinazomfikia mteja. Fuatilia muda wa mwitikio wa Andon, wito hadi msaada. "
                  "Angalia hitilafu zinazojirudia. Zipungue kwa muda. Matokeo ya Anjali yalikuwa wazi. "
                  "Mavuno ya kwanza yalipanda pointi moja na nusu, hadi asilimia tisini na tisa. Hakuna "
                  "gundi iliyotoroka siku tisini. Nani anafanikisha yote?",
    },
    {
        "key": "p15", "num": 15, "title": "Roles and Your Roadmap",
        "points": [("Operators detect, call and stop", "Waendeshaji hugundua"),
                   ("Leaders respond and restore", "Viongozi wanajibu"),
                   ("A 30-60-90 day rollout", "Tekeleza")],
        "example": "Days 0–30: define abnormal. 31–60: detect and train. 61–90: fix top repeats.",
        "example_cue": "Katika siku thelathini za kwanza",
        "script": "Kila mtu ana jukumu. Waendeshaji hugundua, huita, husimamisha na kutoa ukweli. Viongozi "
                  "wanajibu haraka, na kurudisha kiwango. Matengenezo hutunza vihisi na vizuizi, na uongozi "
                  "hulinda haki ya kusimamisha. Tekeleza kwa siku tisini. Katika siku thelathini za kwanza, "
                  "fafanua hitilafu na uchague jaribio. Kisha jenga ugunduzi na fundisha. Mwisho, rekebisha "
                  "vyanzo vikuu. Utaanzia wapi?",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "flow", "items": [
        {"label": "Detect", "icon": "sensor", "with": 0},
        {"label": "Stop", "icon": "lock", "with": 1},
        {"label": "Correct", "icon": "wrench", "with": 2},
        {"label": "Prevent", "icon": "shield", "tone": "good", "with": 2}]},
    "p02": {"type": "versus", "items": [
        {"label": "Without Jidoka", "sub": "Defects travel, found later", "icon": "cross", "tone": "bad", "with": 0},
        {"label": "With Jidoka", "sub": "Caught at the source", "icon": "check", "tone": "good", "with": 2}],
        "then": {"type": "stat", "value": 140, "icon": "warning", "label": "thin seals by morning",
                 "unit": "found at leak test", "with": "example"}},
    "p03": {"type": "timeline", "items": [
        {"label": "Loom stops on a broken thread", "sub": "Early 1900s", "icon": "gear", "with": 0},
        {"label": "Pillar of TPS", "sub": "TPS", "icon": "stack", "with": 2},
        {"label": "No defects moved on", "sub": "Today", "icon": "shield", "tone": "good", "with": "example"}]},
    "p04": {"type": "versus", "items": [
        {"label": "Watching one machine", "sub": "All shift", "icon": "search", "tone": "bad", "with": 0},
        {"label": "Running two stations", "sub": "And solving problems", "icon": "person", "tone": "good", "with": "example"}]},
    "p05": {"type": "icons", "items": [
        {"label": "Define normal", "icon": "clipboard", "with": 0},
        {"label": "Sense the drift", "icon": "sensor", "with": 1},
        {"label": "Tests, monitors", "icon": "test", "with": 2}],
        "then": {"type": "stat", "value": 2.0, "decimals": 1, "suffix": "–2.4 mm", "icon": "pin", "label": "normal bead width",
                 "unit": "no gaps", "with": "example"}},
    "p06": {"type": "steps", "items": [
        {"label": "Stop or contain", "with": 0},
        {"label": "Correct", "with": 1},
        {"label": "Prevent", "with": 2}]},
    "p07": {"type": "versus", "items": [
        {"label": "Plain automation", "sub": "Kept dispensing all night", "icon": "gear", "tone": "bad", "with": 0},
        {"label": "Jidoka", "sub": "Stops and calls", "icon": "sensor", "tone": "good", "with": 1}]},
    "p08": {"type": "icons", "items": [
        {"label": "No defect forward", "icon": "lock", "with": 0},
        {"label": "No abnormality hidden", "icon": "search", "with": 1},
        {"label": "No repeat without action", "icon": "key", "tone": "good", "with": 2}]},
    "p09": {"type": "icons", "items": [
        {"label": "Green: normal", "sub": "Keep to standard", "icon": "check", "tone": "good", "with": 0},
        {"label": "Yellow: help", "sub": "Leader comes fast", "icon": "person", "with": 1},
        {"label": "Red: stop", "sub": "Contain, escalate", "icon": "warning", "tone": "bad", "with": 2}]},
    "p10": {"type": "bars", "label": "", "note": "Andon calls per week", "with": 2, "items": [
        {"label": "Before", "value": 10, "with": 2},
        {"label": "Month 1", "value": 20, "with": "example"},
        {"label": "Month 3", "value": 10, "tone": "good", "with": "example"}]},
    "p11": {"type": "ladder", "top": "STRONGEST", "bottom": "WEAKEST", "items": [
        {"label": "Eliminate or prevent", "icon": "shape", "with": 0},
        {"label": "Detect and stop", "icon": "sensor", "with": 1},
        {"label": "Warn", "icon": "warning", "with": 2},
        {"label": "Inspect later", "icon": "search", "with": 2}]},
    "p12": {"type": "flow", "items": [
        {"label": "Sensor checks every bead", "icon": "sensor", "with": 0},
        {"label": "Dispenser stops", "icon": "lock", "with": 1},
        {"label": "Andon, hold to last good", "icon": "warning", "with": 2}],
        "then": {"type": "compare", "before": {"label": "Before", "value": 140}, "after": {"label": "With Jidoka", "value": 1},
                 "unit": "monitors affected per nozzle problem", "with": "example"}},
    "p13": {"type": "steps", "items": [
        {"label": "Nozzle blocked", "with": 1},
        {"label": "Adhesive cured in breaks", "with": "example"},
        {"label": "No purge step", "with": "example"},
        {"label": "Auto-purge + pressure monitor", "with": 2}]},
    "p14": {"type": "compare", "before": {"label": "Before", "value": 97.5}, "after": {"label": "After", "value": 99.0},
            "decimals": 1, "suffix": "%", "unit": "first pass yield", "note": "Zero escapes in 90 days", "with": "example"},
    "p15": {"type": "timeline", "items": [
        {"label": "Define abnormal, pilot", "sub": "Days 0–30", "icon": "clipboard", "with": 2},
        {"label": "Detect, train", "sub": "31–60", "icon": "sensor", "with": 2},
        {"label": "Fix top repeats", "sub": "61–90", "icon": "check", "tone": "good", "with": 2}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "What makes Jidoka different from ordinary automation?",
        "options": ["It runs faster",
                    "It detects a defined abnormality, stops, and calls a person",
                    "It needs no people at all"],
        "correct": 1,
        "explanation": "Automation does the work; Jidoka also judges it. It stops on a defined abnormality and "
                       "signals for human help, so defects don't multiply.",
        "q_script": "Swali la haraka. Jidoka inatofautianaje na mitambo ya kawaida? Chukua sekunde chache.",
        "a_script": "Ni la pili. Inagundua hitilafu iliyofafanuliwa, inajisimamisha, na kuita mtu. Hivyo "
                    "kasoro haziongezeki.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "An operator sees an abnormal seal, but the line is behind target. What should she do?",
        "options": ["Keep going and report it at the end of the shift",
                    "Call Andon and hold the unit, as the stop rules say",
                    "Fix it quietly herself and carry on"],
        "correct": 1,
        "explanation": "No defect forward, no abnormality hidden. Calling Andon and holding the unit protects "
                       "the customer, even when output is behind.",
        "q_script": "Moja zaidi, na hili ni tukio. Mwendeshaji anaona gundi isiyo ya kawaida, lakini laini "
                    "iko nyuma ya lengo. Afanye nini? Fikiria.",
        "a_script": "Ita Andon, na shikilia kifaa, kama sheria zinavyosema. Hakuna kasoro mbele, wala "
                    "hitilafu kufichwa, hata uzalishaji ukiwa nyuma.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
