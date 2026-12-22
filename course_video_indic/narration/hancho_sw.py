"""hancho in Swahili, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Swahili neural female voice (sw-KE-ZuriNeural).

  bash tools/build_hindi.sh hancho_sw --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "hc_sw"
NAME = "hancho_sw"
LANG = "sw"
VOICE = "sw-KE-ZuriNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Swahili script for the voice. Longest first.
SPOKEN = {
    "Ishikawa": "Ishikawa",
    "Hancho": "Hancho",
    "Gemba": "Gemba",
    "TAKT": "takti",
    "SOP": "esi ou pii",
    "LED": "eli ii dii",
    "TV": "tii vii",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Mwezi uliopita, laini ilikosa TV ishirini kwa saa, zamu nzima. Hakuna aliyeona hadi "
    "ripoti ya asubuhi. Hasara ilikuwa imeshapita. Unalijua hili? Katika somo hili, "
    "utajifunza Hancho, uongozi sakafuni pa kiwanda. Utaona kiongozi wa timu akiona pengo saa "
    "ya kwanza, na kulirekebisha kabla zamu kuisha. Tutamfuata Sunita, Hancho mpya kwenye "
    "laini ya LED TV."
)
OUTRO_SCRIPT = (
    "Basi, mambo matatu ya kukumbuka. Ongoza kutoka Gemba, ukilinganisha kiwango na "
    "kinachotokea kweli. Fanya kila pengo lionekane, kila saa, na jibu zamu ile ile. Na jenga "
    "watu wako, laini isikutegemee. Hatua yako wiki hii. Andika kazi sanifu yako ya kiongozi, "
    "kwa zamu moja. Kazi nzuri kumaliza somo hili. Ijayo, utajifunza mchoro wa Ishikawa."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What a Hancho Is",
        "points": [("Japanese for team leader", "ni Kijapani kwa"),
                   ("A leadership system, not a tool", "Si fomu unayojaza"),
                   ("Leads where the value is made", "anayeongoza pale")],
        "example": "Sunita: twelve operators, one LED TV line, every shift's results.",
        "example_cue": "Sunita anaongoza waendeshaji kumi na wawili kwenye laini ya LED",
        "script": "Hancho ni Kijapani kwa kiongozi wa timu, au wa mstari wa mbele. Si fomu unayojaza. Ni "
                  "mfumo wa uongozi, wa mtu mmoja anayeongoza pale thamani inapoundwa. Karibu na "
                  "waendeshaji, mchakato, na matatizo. Sunita anaongoza waendeshaji kumi na wawili kwenye "
                  "laini ya LED TV. Anamiliki matokeo ya kila zamu. Basi Hancho anafikiri vipi?",
    },
    {
        "key": "p02", "num": 2, "title": "The Hancho Mindset",
        "points": [("What's the standard? What's actual?", "Kiwango ni nini"),
                   ("Where's the gap, and why?", "Pengo liko wapi"),
                   ("Act now, then stop it repeating", "Tufanye nini sasa")],
        "example": "Sunita keeps these questions on a card in her pocket.",
        "example_cue": "Sunita anayabeba",
        "script": "Hancho huuliza maswali yale yale kila mara. Kiwango ni nini? Nini kinatokea kweli? Pengo "
                  "liko wapi, na chanzo ni nini? Tufanye nini sasa, na nini kibadilike lisijirudie? Hakuna "
                  "lawama hapa. Kiwango, hali halisi, pengo na hatua. Sunita anayabeba maswali haya kwenye "
                  "kadi mfukoni. Kwa nini laini inahitaji jukumu hili?",
    },
    {
        "key": "p03", "num": 3, "title": "Why Lines Need a Hancho",
        "points": [("Small gaps grow when leaders are far away", "Viongozi wakiwa mbali"),
                   ("Faster response, clear ownership", "Hancho maana yake"),
                   ("Daily kaizen, not just projects", "Na uboreshaji hufanyika")],
        "example": "Last month: a 20-TV-an-hour gap, found the next morning.",
        "example_cue": "Unakumbuka pengo",
        "script": "Viongozi wakiwa mbali na mchakato, mapengo madogo hukua. Kifaa kilicholegea huleta "
                  "kusimama. Kasoro chache huleta malalamiko ya mteja. Hancho maana yake ni hatua ya "
                  "haraka, na uwajibikaji wazi kila zamu. Viwango hufuatwa, kwa sababu mtu anakagua. Na "
                  "uboreshaji hufanyika kila siku, si kwenye miradi maalum tu. Unakumbuka pengo la mwezi "
                  "uliopita? Hancho anamiliki nini hasa?",
    },
    {
        "key": "p04", "num": 4, "title": "What a Hancho Owns",
        "points": [("Safety and quality", "Usalama kwanza"),
                   ("Delivery and cost", "Usafirishaji ni"),
                   ("People and the process", "Na watu")],
        "example": "Sunita's rule: solve it, call support, or escalate. Know which.",
        "example_cue": "Sunita alijifunza",
        "script": "Hancho anamiliki maeneo sita. Usalama kwanza, kisha ubora, kwa kulinda kiwango na kuzuia "
                  "kasoro. Usafirishaji ni kufuatilia mpango dhidi ya halisi, kila saa. Gharama ni "
                  "kupunguza chakavu, marudio na kusimama. Na watu, na mchakato, kupitia mafunzo, kazi "
                  "sanifu na utayari wa laini. Sunita alijifunza jambo moja zaidi. Ajue lini kutatua, lini "
                  "kuita msaada, na lini kupandisha. Siku yake inaanzaje?",
    },
    {
        "key": "p05", "num": 5, "title": "Before the Shift Starts",
        "points": [("Pre-shift readiness check", "Kwanza, utayari"),
                   ("A short team briefing", "Kisha kikao kifupi"),
                   ("Start-up and first-piece checks", "Kisha ukaguzi wa kuanza")],
        "example": "Today's briefing: a model change to the 43-inch TV at 10 o'clock.",
        "example_cue": "Leo kulikuwa",
        "script": "Siku ya Sunita huanza kabla ya laini. Kwanza, utayari. Watu, vifaa, mashine, zana na "
                  "nyaraka viko tayari? Kisha kikao kifupi. Lengo, tahadhari za ubora, usalama, na funzo la "
                  "zamu iliyopita. Kisha ukaguzi wa kuanza, pamoja na kipande cha kwanza. Leo kulikuwa na "
                  "jambo moja kubwa. Kubadili modeli kwenda TV ya inchi arobaini na tatu saa nne. Laini "
                  "ikianza, nini kinafuata?",
    },
    {
        "key": "p06", "num": 6, "title": "During and After the Shift",
        "points": [("Hourly plan vs actual", "Kila saa"),
                   ("React to every abnormality", "Anajibu kila hitilafu"),
                   ("Coach at the process", "Anafundisha waendeshaji"),
                   ("A factual handover", "Mwishoni")],
        "example": "Handover note: open issues, WIP, quality status, actions and owners.",
        "example_cue": "Makabidhiano yake",
        "script": "Kila saa, analinganisha mpango na halisi. Uzalishaji, mavuno ya mara ya kwanza, kusimama "
                  "na kazi inayoendelea. Anajibu kila hitilafu, na kuiandika. Anafundisha waendeshaji "
                  "kazini, si chumba cha mkutano. Mwishoni, anakabidhi zamu ijayo kwa ukweli, si "
                  "kumbukumbu. Makabidhiano yake ni masuala wazi, ubora, hatua na wahusika. Muda wake "
                  "mwingi yuko wapi?",
    },
    {
        "key": "p07", "num": 7, "title": "Leading at the Gemba",
        "points": [("Watch the real process and product", "Anaangalia mchakato"),
                   ("Talk with the operator", "Anaongea na mwendeshaji"),
                   ("Ask questions, don't just give answers", "anauliza maswali")],
        "example": "“What should be happening? What's actually happening? What changed?”",
        "example_cue": "Matatu anayopenda",
        "script": "Kwenye Gemba, si mezani. Anaangalia mchakato na bidhaa halisi. Anaongea na mwendeshaji "
                  "anayefanya kazi. Analinganisha njia halisi na kiwango. Na anauliza maswali yanayojenga "
                  "fikra, badala ya kutoa kila jibu. Matatu anayopenda ni rahisi. Nini kinapaswa kutokea? "
                  "Nini kinatokea kweli? Na nini kimebadilika? Wewe ungeuliza lipi kwanza?",
    },
    {
        "key": "p08", "num": 8, "title": "Leader Standard Work",
        "points": [("Checks by frequency", "inaorodhesha ukaguzi wake"),
                   ("Sequence, cycle time, quality points", "Anakagua mfuatano"),
                   ("Latest SOP at every station", "Na SOP mpya")],
        "example": "Sunita's list: start of shift, every hour, every model change, end of shift.",
        "example_cue": "Orodha yake",
        "script": "Hancho naye anahitaji kazi sanifu. Kazi sanifu ya kiongozi inaorodhesha ukaguzi wake, "
                  "kwa marudio. Anakagua mfuatano wa kazi, muda wa mzunguko dhidi ya TAKT, na pointi za "
                  "ubora. Anakagua zana na vifaa viko sawa. Na SOP mpya lazima iwe kila kituo, na ieleweke. "
                  "Orodha yake ni mwanzo wa zamu, kila saa, kila kubadili modeli, na mwishoni. Yako "
                  "ingekuwa na nini?",
    },
    {
        "key": "p09", "num": 9, "title": "Visual Management",
        "points": [("Plan vs actual, every hour", "Mpango dhidi ya halisi"),
                   ("Quality, downtime, open actions", "Mavuno ya mara ya kwanza"),
                   ("See, react, record, follow up", "Kila namba nyekundu")],
        "example": "10 to 11 a.m.: plan 120 TVs, actual 98. Red.",
        "example_cue": "Saa tano",
        "script": "Fanya laini isomeke kwa mtazamo mmoja. Mpango dhidi ya halisi, kila saa. Mavuno ya mara "
                  "ya kwanza, kasoro kuu, sababu za kusimama, na hatua wazi na wahusika. Lakini ubao si "
                  "pambo. Kila namba nyekundu ichochee hatua. Ione, jibu, iandike, na fuatilia. Saa tano, "
                  "ubao wa Sunita ukawa mwekundu. Mpango, TV mia moja ishirini. Halisi, tisini na nane. "
                  "Afanye nini kwanza?",
    },
    {
        "key": "p10", "num": 10, "title": "Abnormality Response",
        "points": [("Detect, contain, call", "Gundua pengo"),
                   ("Correct and confirm", "Rekebisha mchakato"),
                   ("Prevent and share", "Kisha zuia")],
        "example": "Level 1: team fixes it. Level 2: call support. Level 3: escalate to management.",
        "example_cue": "Kuna ngazi tatu",
        "script": "Fuata mwitikio wazi. Gundua pengo, lizuie kumlinda mteja, na ita msaada sahihi. "
                  "Rekebisha mchakato, na thibitisha uzalishaji ni mzuri tena. Kisha zuia lisirudi, na "
                  "shiriki funzo. Kuna ngazi tatu. Ngazi ya kwanza, timu inarekebisha. Ngazi ya pili, ita "
                  "ubora, uhandisi au matengenezo. Ngazi ya tatu, hatari ya usalama au mteja, pandisha "
                  "sasa. Ya Sunita ilikuwa ipi?",
    },
    {
        "key": "p11", "num": 11, "title": "Sunita's Red Hour",
        "points": [("Output: 98 against 120 an hour", "Uzalishaji ulishuka"),
                   ("First pass yield: 98.5% to 95.8%", "Mavuno ya mara ya kwanza"),
                   ("Work piling up before test", "Na kazi ilirundikana")],
        "example": "It started right after the 10 o'clock model change.",
        "example_cue": "Yote yalianza",
        "script": "Hiki ndicho alichoona. Uzalishaji ulishuka hadi TV tisini na nane kwa saa, dhidi ya "
                  "mpango wa mia moja ishirini. Mavuno ya mara ya kwanza yalishuka karibu pointi tatu. Na "
                  "kazi ilirundikana mbele ya kituo cha majaribio. Namba tatu, zote vibaya. Yote yalianza "
                  "baada ya kubadili modeli saa nne. Ungeenda kituo cha majaribio kwanza?",
    },
    {
        "key": "p12", "num": 12, "title": "Contain, Then Go and See",
        "points": [("Hold the suspect TVs", "alizuia"),
                   ("Find the bottleneck station", "akakuta kizuizi"),
                   ("Compare method with standard", "Alilinganisha njia")],
        "example": "Station 6: on the new model, the panel cable took a new path, and operators bent it by "
                   "hand.",
        "example_cue": "Kituo cha sita",
        "script": "Bado. Kwanza, alizuia kila TV yenye shaka tangu saa nne. Mteja amelindwa. Kisha "
                  "alitembea laini, akakuta kizuizi kabla ya majaribio. Alilinganisha njia na kiwango, kila "
                  "kituo. Kituo cha sita, kebo ya paneli ya modeli mpya ilipita njia tofauti. Kifaa bado "
                  "kiliongoza njia ya zamani. Waendeshaji walikunja kebo kwa mkono, na nyingine hazikukaa. "
                  "Hii ilikuwa ngazi ya kwanza?",
    },
    {
        "key": "p13", "num": 13, "title": "Call, Correct, Confirm",
        "points": [("Level 2: call engineering", "Aliita uhandisi"),
                   ("Correct the fixture, update the SOP", "ulirekebisha mwongozo wa kebo"),
                   ("Confirm over several cycles", "Sunita alithibitisha")],
        "example": "By 1 p.m.: 120 TVs an hour, first pass yield 98.6%.",
        "example_cue": "Kufikia saa saba",
        "script": "Ilikuwa ngazi ya pili. Aliita uhandisi, na ukweli, picha na vipande vibovu. Uhandisi "
                  "ulirekebisha mwongozo wa kebo kwa modeli mpya, na SOP ikasasishwa. Sunita alithibitisha "
                  "kwa mizunguko kadhaa, si TV moja nzuri tu. Kufikia saa saba, laini ilirudi mia moja "
                  "ishirini kwa saa. Mavuno ya mara ya kwanza yalikuwa tisini na nane nukta sita. Nani "
                  "alihakikisha kila zamu inajua?",
    },
    {
        "key": "p14", "num": 14, "title": "Building People",
        "points": [("Explain, show, practice, verify", "Eleza, onyesha"),
                   ("Certify critical skills", "Thibitisha ujuzi muhimu"),
                   ("Cross-train for cover", "Fundisha kazi nyingi")],
        "example": "Sunita trained two operators on the new cable routing before the night shift.",
        "example_cue": "Sunita aliwafundisha",
        "script": "Hancho hujenga uwezo, si utegemezi. Tumia mdundo rahisi wa mafunzo. Eleza, onyesha, "
                  "waache wajizoeze, kisha thibitisha. Thibitisha ujuzi muhimu kabla mtu hajafanya kazi "
                  "peke yake. Fundisha kazi nyingi, ili mmoja akikosa laini isisimame. Na fundisha kutatua "
                  "matatizo, si kazi tu. Sunita aliwafundisha waendeshaji wawili njia mpya ya kebo kabla ya "
                  "zamu ya usiku. Laini yako ingeenda bila wewe?",
    },
    {
        "key": "p15", "num": 15, "title": "Measure It, Then Start",
        "points": [("KPIs hourly, daily, weekly", "Kagua uzalishaji"),
                   ("Audit to coach, not to blame", "Kagua ili kufundisha"),
                   ("A 30-day plan", "Huu ni mpango wa siku thelathini")],
        "example": "Week 1 roles · week 2 hourly board · week 3 skills · week 4 audit and review.",
        "example_cue": "Huu ni mpango wa siku thelathini",
        "script": "Pima matokeo na nidhamu. Kagua uzalishaji na kusimama kila saa, ubora kila siku, ujuzi "
                  "na uboreshaji kila wiki. Namba ya kijani bila nidhamu haidumu. Kagua ili kufundisha "
                  "timu, si kukamata watu. Huu ni mpango wa siku thelathini. Wiki ya kwanza, majukumu na "
                  "kazi sanifu ya kiongozi. Wiki ya pili, ubao wa kila saa. Wiki ya tatu, ujuzi na "
                  "ufundishaji. Wiki ya nne, ukaguzi na tathmini. Utaanza wiki ipi?",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Team leader", "sub": "班長", "icon": "person", "with": 0},
        {"label": "A system", "icon": "gear", "with": 1},
        {"label": "At the gemba", "icon": "walk", "tone": "good", "with": 2}]},
    "p02": {"type": "steps", "items": [
        {"label": "Standard?", "with": 0}, {"label": "Actual?", "with": 0},
        {"label": "Gap and cause?", "with": 1}, {"label": "Act and prevent", "with": 2}]},
    "p03": {"type": "versus", "items": [
        {"label": "Leader far away", "sub": "Gap found next morning", "icon": "clock", "tone": "bad", "with": 0},
        {"label": "Hancho on the line", "sub": "Gap found this hour", "icon": "person", "tone": "good", "with": 1}]},
    "p04": {"type": "icons", "items": [
        {"label": "Safety", "icon": "shield", "with": 0},
        {"label": "Quality", "icon": "check", "with": 0},
        {"label": "Delivery", "icon": "calendar", "with": 1},
        {"label": "Cost", "icon": "scale", "with": 1},
        {"label": "People", "icon": "person", "with": 2},
        {"label": "Process", "icon": "clipboard", "with": 2}]},
    "p05": {"type": "flow", "items": [
        {"label": "Readiness", "sub": "People, material, tools", "icon": "clipboard", "with": 0},
        {"label": "Briefing", "sub": "Target, alerts, learning", "icon": "person", "with": 1},
        {"label": "Start-up checks", "sub": "First piece", "icon": "check", "tone": "good", "with": 2}]},
    "p06": {"type": "timeline", "items": [
        {"label": "Plan vs actual", "sub": "Hourly", "icon": "clock", "with": 0},
        {"label": "React, coach", "sub": "All shift", "icon": "hand", "with": 1},
        {"label": "Handover", "sub": "End of shift", "icon": "clipboard", "tone": "good", "with": 3}]},
    "p07": {"type": "icons", "items": [
        {"label": "Watch", "icon": "search", "with": 0},
        {"label": "Talk", "icon": "person", "with": 1},
        {"label": "Ask, don't tell", "icon": "key", "tone": "good", "with": 2}]},
    "p08": {"type": "doc", "items": [
        {"label": "Start of shift: readiness", "icon": "calendar", "with": "example"},
        {"label": "Hourly: plan vs actual", "icon": "clock", "with": "example"},
        {"label": "Model change: first piece", "icon": "check", "with": "example"},
        {"label": "End of shift: handover", "icon": "clipboard", "with": "example"}]},
    "p09": {"type": "bars", "label": "", "note": "10–11 a.m.: plan vs actual", "with": "example", "items": [
        {"label": "Plan", "value": 120, "tone": "good", "with": "example"},
        {"label": "Actual", "value": 98, "tone": "bad", "with": "example"}]},
    "p10": {"type": "ladder", "top": "LEVEL 3", "bottom": "LEVEL 1", "items": [
        {"label": "Safety or customer risk: escalate now", "icon": "warning", "tone": "bad", "with": "example"},
        {"label": "Call support functions", "icon": "person", "with": "example"},
        {"label": "Team restores the standard", "icon": "hand", "tone": "good", "with": "example"}]},
    "p11": {"type": "icons", "items": [
        {"label": "98 vs 120 an hour", "icon": "chartDown", "tone": "bad", "with": 0},
        {"label": "FPY 98.5% → 95.8%", "icon": "test", "tone": "bad", "with": 1},
        {"label": "WIP before test", "icon": "stack", "tone": "bad", "with": 2}]},
    "p12": {"type": "flow", "items": [
        {"label": "Hold suspect TVs", "icon": "lock", "with": 0},
        {"label": "Find the bottleneck", "icon": "search", "with": 1},
        {"label": "Station 6: cable path changed", "icon": "wrench", "tone": "bad", "with": "example"}]},
    "p13": {"type": "compare", "before": {"label": "11 a.m.", "value": 98}, "after": {"label": "1 p.m.", "value": 120},
            "unit": "TVs an hour", "note": "First pass yield back to 98.6%", "with": "example"},
    "p14": {"type": "steps", "items": [
        {"label": "Explain", "with": 0}, {"label": "Demonstrate", "with": 0},
        {"label": "Practice", "with": 0}, {"label": "Verify", "with": 1}]},
    "p15": {"type": "timeline", "items": [
        {"label": "Roles, leader standard work", "sub": "Week 1", "icon": "clipboard", "with": 2},
        {"label": "Hourly board", "sub": "Week 2", "icon": "chartUp", "with": 2},
        {"label": "Skills, coaching", "sub": "Week 3", "icon": "person", "with": 2},
        {"label": "Audit, review", "sub": "Week 4", "icon": "check", "tone": "good", "with": 2}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "A Hancho's job is mainly to…",
        "options": ["Fill in the shift report at the end of the day",
                    "Lead at the gemba: keep the standard, react to gaps, develop people",
                    "Do the hardest station personally, every shift"],
        "correct": 1,
        "explanation": "A Hancho leads where the value is made: protecting the standard, responding to "
                       "abnormalities fast and building the team's capability. Reports and covering stations "
                       "aren't the core of the role.",
        "q_script": "Swali fupi. Kazi kuu ya Hancho ni ipi? Chukua sekunde chache.",
        "a_script": "Ni ya pili. Ongoza kwenye Gemba. Linda kiwango, jibu mapengo, na kuza watu wako.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "The hourly board turns red and suspect units may have a safety risk. Which response "
                    "level?",
        "options": ["Level 1: the team fixes it quietly",
                    "Level 2: call maintenance when they're free",
                    "Level 3: contain and escalate to management immediately"],
        "correct": 2,
        "explanation": "Safety or customer risk is level 3: contain the units and escalate immediately. Don't "
                       "wait to see if the team can handle it.",
        "q_script": "Moja zaidi, la hali halisi. Ubao wa kila saa unakuwa mwekundu, na vipande vyenye shaka "
                    "vina hatari ya usalama. Ni ngazi gani ya mwitikio? Fikiria.",
        "a_script": "Ni ngazi ya tatu. Zuia vipande, na pandisha kwa uongozi mara moja. Hatari ya usalama "
                    "haisubiri.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
