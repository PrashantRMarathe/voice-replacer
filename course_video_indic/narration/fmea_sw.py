"""fmea in Swahili, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Swahili neural female voice (sw-KE-ZuriNeural).

  bash tools/build_hindi.sh fmea_sw --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "fm_sw"
NAME = "fmea_sw"
LANG = "sw"
VOICE = "sw-KE-ZuriNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Swahili script for the voice. Longest first.
SPOKEN = {
    "Gemba": "Gemba",
    "FMEA": "efu emu ii ei",
    "RPN": "aa pii eni",
    "SOP": "esi ou pii",
    "5G": "tano jii",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Redio sita za nje zilirudi kutoka kazini, zimejaa maji. Mbili hazikuwa na gasketi. Nne, "
    "gasketi ilikuwa imepinda. Zote zilipita ukaguzi wa mwisho. Unalijua hili? Katika somo "
    "hili, utajifunza FMEA, uchambuzi wa njia za kushindwa na athari zake. Utaona jinsi ya "
    "kupata hatari kabla hazijamfikia mteja, na kushughulikia kubwa kwanza. Tutamfuata Asha, "
    "mhandisi wa ubora kiwandani."
)
OUTRO_SCRIPT = (
    "Mambo matatu ya kukumbuka. Jenga mnyororo wazi, kutoka athari hadi njia ya kushindwa "
    "hadi chanzo unachoweza kudhibiti. Toa alama kwa ushahidi, na namba isichukue nafasi ya "
    "busara. Na pendelea kinga, kisha thibitisha inafanya kazi kabla kupima upya. Hatua yako "
    "wiki hii. Chagua hatua moja muhimu, andika mnyororo wake wa kushindwa na timu yako. "
    "Hongera kumaliza somo hili. Kisha, utajifunza Gemba, mahali halisi."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What FMEA Is",
        "points": [("How could it fail, and why?", "Inauliza jinsi"),
                   ("What would the effect be?", "athari ingekuwa nini"),
                   ("Act before it reaches the customer", "Kisha unachukua hatua")],
        "example": "Asha's target: the housing gasket on an outdoor 5G small cell.",
        "example_cue": "Lengo la Asha",
        "script": "FMEA ni njia ya timu ya kufikiri kabla kushindwa hakujatokea. Inauliza jinsi bidhaa au "
                  "mchakato unavyoweza kushindwa, na kwa nini. Inauliza athari ingekuwa nini, na udhibiti "
                  "gani upo leo. Kisha unachukua hatua, kabla kasoro haijamfikia mteja. Huo ni ubora "
                  "uliojengwa, si ukaguzi. Lengo la Asha lilikuwa gasketi ya kifuniko cha kituo kidogo cha "
                  "5G. Unahitaji maneno gani?",
    },
    {
        "key": "p02", "num": 2, "title": "The Key Words",
        "points": [("Failure mode: how it fails", "Njia ya kushindwa"),
                   ("Effect: what the customer suffers", "Athari ni"),
                   ("Cause: why it could happen", "Chanzo ni"),
                   ("Control and action", "Udhibiti huzuia")],
        "example": "Mode: gasket twisted. Effect: water inside. Cause: no seating check.",
        "example_cue": "Kwa Asha",
        "script": "Jifunze maneno matano. Njia ya kushindwa ni jinsi hitaji linavyoshindwa. Athari ni "
                  "kinachotokea kwa mchakato unaofuata, au mteja. Chanzo ni kwa nini inaweza kutokea. "
                  "Udhibiti huzuia chanzo, au hugundua kasoro. Na hatua hupunguza hatari. Kwa Asha, njia "
                  "ilikuwa gasketi iliyopinda. Athari ilikuwa maji ndani. Unaweza kukisia chanzo?",
    },
    {
        "key": "p03", "num": 3, "title": "Types of FMEA",
        "points": [("System and design FMEA", "ya mfumo na ya muundo"),
                   ("Process FMEA: manufacturing steps", "Process FMEA"),
                   ("Clear start and end boundaries", "Weka mipaka wazi")],
        "example": "Asha's scope: from gasket pick-up to the sealed, tested housing.",
        "example_cue": "Wigo wa Asha",
        "script": "Kuna aina chache. FMEA ya mfumo na ya muundo huangalia bidhaa na jinsi sehemu zake "
                  "zinavyofanya kazi pamoja. FMEA ya mashine huangalia vifaa. Process FMEA huangalia hatua "
                  "za uzalishaji, na ndiyo timu nyingi za Lean hutumia. Weka mipaka wazi, kazi ibaki rahisi "
                  "kusimamia. Wigo wa Asha ulianzia kuokota gasketi hadi kifuniko kilichofungwa na kupimwa. "
                  "Unaitengeneza lini?",
    },
    {
        "key": "p04", "num": 4, "title": "When to Start or Update",
        "points": [("New product or process", "bidhaa mpya"),
                   ("Any change: material, tool, layout", "mabadiliko yoyote"),
                   ("After a complaint or escape", "baada ya malalamiko")],
        "example": "Asha updated hers the day the six wet radios came back.",
        "example_cue": "Asha alisasisha",
        "script": "Anza moja kwa bidhaa mpya au mchakato mpya. Isasishe baada ya mabadiliko yoyote. "
                  "Malighafi, vifaa, programu, zana, mpangilio au mbinu. Na isasishe baada ya malalamiko, "
                  "au ukigundua udhibiti haufanyi kazi. FMEA ya miaka miwili inaeleza kiwanda ambacho "
                  "hakipo tena. Asha alisasisha yake siku redio zenye maji zilirudi. Nani anaitengeneza?",
    },
    {
        "key": "p05", "num": 5, "title": "The Team and the Inputs",
        "points": [("A cross-functional team", "Leta uzalishaji"),
                   ("waendeshaji wenye uzoefu", "wanaojua kazi"),
                   ("Flow chart, data, work instructions", "Leta pia taarifa"),
                   ("Visit the gemba before scoring", "nenda Gemba")],
        "example": "At the gemba, Asha saw two gasket sizes sharing one bin.",
        "example_cue": "Kule Gemba",
        "script": "Leta uzalishaji, uhandisi, ubora, matengenezo na upimaji. Ongeza waendeshaji wenye "
                  "uzoefu wanaojua kazi halisi. Leta pia taarifa. Mtiririko wa mchakato, data ya kasoro, "
                  "maelekezo ya kazi na mafunzo yaliyopatikana. Kisha nenda Gemba kabla ya kutoa alama. "
                  "Linganisha mbinu iliyoandikwa na kinachotokea kweli. Kule Gemba, Asha aliona saizi mbili "
                  "za gasketi kwenye pipa moja. Ungeandika nini?",
    },
    {
        "key": "p06", "num": 6, "title": "The Seven Steps",
        "points": [("Plan, structure, function", "Panga wigo"),
                   ("Failure analysis", "changanua kasoro"),
                   ("Risk analysis", "pima hatari"),
                   ("Optimize and document", "chukua hatua")],
        "example": "Asha's team: one requirement and one failure chain at a time.",
        "example_cue": "Timu ya Asha",
        "script": "Mbinu ina hatua saba. Panga wigo, chora muundo, na andika kila hatua inapaswa kufikia "
                  "nini. Kisha changanua kasoro, na pima hatari. Mwisho, chukua hatua, na andika "
                  "kilichobadilika. Kanuni rahisi huweka mikutano sawa. Timu ya Asha ilishughulikia hitaji "
                  "moja na mnyororo mmoja wa kushindwa kwa wakati. Hitaji zuri linaonekanaje?",
    },
    {
        "key": "p07", "num": 7, "title": "Write Clear Functions",
        "points": [("An action verb plus a requirement", "kitenzi, pamoja"),
                   ("Measurable, not vague", "linapimika")],
        "example": "Weak: “Fit gasket.” Strong: “Place the correct gasket fully in the groove, with no twist "
                   "or damage.”",
        "example_cue": "Linganisha haya",
        "script": "Andika kila kazi kama kitenzi, pamoja na hitaji unaloweza kukagua. Liwe linapimika, si "
                  "jumla. Unganisha vizuri haimwambii mtu kitu. Linganisha haya. Weka gasketi. Au, weka "
                  "gasketi sahihi kikamilifu kwenye mfereji, bila kupinda wala kuharibika. La pili "
                  "linakuambia hasa jinsi linavyoweza kushindwa. Haipo, saizi mbaya, haijakaa, au imepinda. "
                  "Unaweza kuandika upya hatua yako hivyo?",
    },
    {
        "key": "p08", "num": 8, "title": "The Failure Chain",
        "points": [("Effect: water ingress, field failure", "Athari ni"),
                   ("Mode: gasket missing or twisted", "Njia ya kushindwa ni"),
                   ("Cause: something you can control", "Chanzo lazima")],
        "example": "Cause: two gasket sizes in one bin, and no check that it's seated.",
        "example_cue": "Vyanzo vya Asha",
        "script": "Sasa unganisha mnyororo. Athari ni maji kuingia, na redio kufa juu ya nguzo. Njia ya "
                  "kushindwa ni gasketi isiyokuwepo, au iliyopinda. Chanzo lazima kiwe kitu unachoweza "
                  "kudhibiti. Usiandike uzembe wala kosa la binadamu. Vyanzo vya Asha vilikuwa mahususi. "
                  "Saizi mbili za gasketi kwenye pipa moja. Na hakuna kilichokagua gasketi imekaa. Sasa "
                  "unaweza kubuni suluhisho. Lakini hatari ipi kwanza?",
    },
    {
        "key": "p09", "num": 9, "title": "Severity, Occurrence, Detection",
        "points": [("Severity: how bad the effect is", "Ukali hupima"),
                   ("Occurrence: how often the cause happens", "Kutokea hupima"),
                   ("Detection: how likely we catch it", "Ugunduzi hupima"),
                   ("Every score needs evidence", "Kila alama")],
        "example": "Gasket risk: Severity 8, Occurrence 5, Detection 6.",
        "example_cue": "Timu ya Asha ilipa",
        "script": "Unapima mambo matatu, kwa kawaida moja hadi kumi. Ukali hupima athari ni mbaya kiasi "
                  "gani. Kutokea hupima chanzo hutokea mara ngapi, kwa kinga ya leo. Ugunduzi hupima "
                  "uwezekano wa kukikamata kabla hakijatoka. Hapa, kumi inamaanisha huenda hutakikamata. "
                  "Kila alama iwe na data, si hisia. Timu ya Asha ilipa gasketi nane, tano na sita. Jumla "
                  "yake ni nini?",
    },
    {
        "key": "p10", "num": 10, "title": "Kipaumbele cha Hatari",
        "points": [("RPN = Severity × Occurrence × Detection", "Namba ya Kipaumbele"),
                   ("8 × 5 × 6 = 240", "Hiyo ni mia mbili"),
                   ("A guide, not a verdict", "Lakini ichukue")],
        "example": "Gasket RPN: 240, the highest on Asha's sheet.",
        "example_cue": "Ilikuwa namba kubwa",
        "script": "Namba ya Kipaumbele cha Hatari huzidisha alama hizo tatu. Kwa gasketi, nane mara tano "
                  "mara sita. Hiyo ni mia mbili arobaini. Ilikuwa namba kubwa zaidi kwenye karatasi ya "
                  "Asha. Lakini ichukue kama mwongozo, si hukumu. Alama tofauti zinaweza kutoa RPN ileile. "
                  "Na timu zinaweza kushawishika kusogeza alama kupita kikomo. Basi uangalie nini pia?",
    },
    {
        "key": "p11", "num": 11, "title": "Severity Comes First",
        "points": [("High severity needs action anyway", "Ukali wa juu"),
                   ("High, medium, low action priority", "Timu nyingi sasa"),
                   ("Ask: is prevention or detection weak?", "Na daima uliza")],
        "example": "A safety risk with RPN 90 can matter more than a cosmetic one at 200.",
        "example_cue": "Hatari ya usalama",
        "script": "Angalia ukali kwanza. Ukali wa juu unahitaji hatua, hata RPN ikionekana wastani. Timu "
                  "nyingi sasa hutumia kipaumbele cha hatua, juu, wastani au chini. Juu ni chukua hatua, au "
                  "eleza rasmi kwa nini huwezi. Na daima uliza udhibiti upi ni dhaifu, kinga au ugunduzi. "
                  "Hatari ya usalama yenye tisini inaweza kuwa muhimu kuliko ya mwonekano yenye mia mbili. "
                  "Unakubali?",
    },
    {
        "key": "p12", "num": 12, "title": "Prevention vs Detection",
        "points": [("Prevention: stop the cause happening", "Udhibiti wa kinga"),
                   ("Detection: catch it before release", "Udhibiti wa ugunduzi"),
                   ("Automatic beats human judgment", "otomatiki hushinda")],
        "example": "Asha's only control: a final visual check. Detection, and a weak one.",
        "example_cue": "Udhibiti pekee wa Asha",
        "script": "Jua una udhibiti wa aina gani. Udhibiti wa kinga huzuia chanzo, kama sehemu yenye "
                  "ufunguo au kufuli ya mapishi. Udhibiti wa ugunduzi hukamata kasoro kabla kutoka, kama "
                  "sensa au jaribio. Uliza kama kila mmoja hukagua kila kipande, na kama unaweza kukwepwa. "
                  "Na otomatiki hushinda uamuzi wa binadamu, karibu kila mara. Udhibiti pekee wa Asha "
                  "ulikuwa ukaguzi wa macho wa mwisho. Ugunduzi, na dhaifu. Ungeongeza nini?",
    },
    {
        "key": "p13", "num": 13, "title": "Choose Strong Actions",
        "points": [("Eliminate the cause", "Kwanza, ondoa"),
                   ("Prevent it: lock, key, interlock", "Kisha, kizuie"),
                   ("Improve detection", "Kisha boresha ugunduzi"),
                   ("Training and checklists last", "Mafunzo na orodha")],
        "example": "Asha's actions: one gasket per keyed tray, a groove fixture, a presence sensor and a "
                   "leak test.",
        "example_cue": "Asha alichagua",
        "script": "Hatua zingine zina nguvu kuliko zingine. Kwanza, ondoa chanzo kwa muundo, ukiweza. "
                  "Kisha, kizuie, kwa kufuli, ufunguo au kizuizi. Kisha punguza tofauti. Kisha boresha "
                  "ugunduzi kwa ukaguzi wa otomatiki. Mafunzo na orodha huja mwisho, kusipo na kitu chenye "
                  "nguvu zaidi. Asha alichagua trei yenye ufunguo ya saizi moja, kishikio cha mfereji, "
                  "sensa ya uwepo, na jaribio la kuvuja. Ilifanya kazi?",
    },
    {
        "key": "p14", "num": 14, "title": "Verify, Then Rescore",
        "points": [("Prove it under real conditions", "thibitisha inafanya kazi"),
                   ("Severity stays 8: same effect", "Ukali ulibaki"),
                   ("Occurrence 5 → 2, Detection 6 → 2", "Kutokea kulishuka"),
                   ("RPN 240 → 32", "RPN ilishuka")],
        "example": "Proof first: the sensor caught every bad sample in a 500-unit trial.",
        "example_cue": "Uthibitisho wa Asha",
        "script": "Usibadili alama kwa kununua sensa tu. Kwanza thibitisha inafanya kazi kwa hali halisi. "
                  "Uthibitisho wa Asha ulitoka kwa jaribio la vipande mia tano. Sensa ilikamata kila "
                  "sampuli mbaya. Ukali ulibaki nane, kwa kuwa maji ndani bado ni mabaya. Kutokea kulishuka "
                  "hadi mbili, na ugunduzi hadi mbili. RPN ilishuka kutoka mia mbili arobaini hadi "
                  "thelathini na mbili. Kazi imekwisha?",
    },
    {
        "key": "p15", "num": 15, "title": "Keep It Alive",
        "points": [("Update control plan, SOP, training", "Sasisha mpango wa udhibiti, SOP"),
                   ("Review high risks every week", "Pitia hatari kubwa"),
                   ("Copy lessons to similar products", "Nakili ulichojifunza")],
        "example": "Asha's team copied the keyed tray to two other outdoor units.",
        "example_cue": "Timu ya Asha ilinakili",
        "script": "Bado. FMEA ni hati hai, si fomu ya kuhifadhi. Sasisha mpango wa udhibiti, SOP, mafunzo "
                  "na ukaguzi. Pitia hatari kubwa zilizo wazi kila wiki, na karatasi nzima baada ya "
                  "malalamiko. Nakili ulichojifunza kwa bidhaa zinazofanana. Timu ya Asha ilinakili trei "
                  "yenye ufunguo kwa redio nyingine mbili za nje. Na hakuna redio yenye maji iliyorudi "
                  "tangu hapo. Utaanzia wapi?",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "flow", "items": [
        {"label": "How could it fail?", "icon": "search", "with": 0},
        {"label": "What's the effect?", "icon": "warning", "with": 1},
        {"label": "Act first", "icon": "shield", "tone": "good", "with": 2}]},
    "p02": {"type": "icons", "items": [
        {"label": "Failure mode", "sub": "How it fails", "icon": "cross", "with": 0},
        {"label": "Effect", "sub": "What it causes", "icon": "warning", "with": 1},
        {"label": "Cause", "sub": "Why it happens", "icon": "search", "with": 2},
        {"label": "Control, action", "sub": "What stops it", "icon": "shield", "tone": "good", "with": 3}]},
    "p03": {"type": "icons", "items": [
        {"label": "System", "icon": "stack", "with": 0},
        {"label": "Design", "icon": "shape", "with": 0},
        {"label": "Process", "icon": "sequence", "tone": "good", "with": 1},
        {"label": "Boundaries", "icon": "pin", "with": 2}]},
    "p04": {"type": "icons", "items": [
        {"label": "New product or process", "icon": "box", "with": 0},
        {"label": "Any change", "icon": "gear", "with": 1},
        {"label": "Complaint or escape", "icon": "warning", "tone": "bad", "with": 2}]},
    "p05": {"type": "icons", "items": [
        {"label": "Cross-functional", "icon": "person", "with": 0},
        {"label": "Operators", "icon": "hand", "with": 1},
        {"label": "Data and flow", "icon": "clipboard", "with": 2},
        {"label": "Gemba first", "icon": "walk", "tone": "good", "with": 3}]},
    "p06": {"type": "steps", "items": [
        {"label": "Plan", "with": 0}, {"label": "Structure", "with": 0},
        {"label": "Function", "with": 0}, {"label": "Failure", "with": 1},
        {"label": "Risk", "with": 2}, {"label": "Optimize", "with": 3},
        {"label": "Document", "with": 3}]},
    "p07": {"type": "versus", "items": [
        {"label": "“Fit gasket”", "sub": "Vague", "icon": "cross", "tone": "bad", "with": "example"},
        {"label": "“Correct gasket, fully seated, no twist”", "sub": "Measurable", "icon": "check", "tone": "good", "with": "example"}]},
    "p08": {"type": "flow", "items": [
        {"label": "Effect", "sub": "Water ingress", "icon": "warning", "tone": "bad", "with": 0},
        {"label": "Failure mode", "sub": "Missing or twisted", "icon": "cross", "tone": "bad", "with": 1},
        {"label": "Cause", "sub": "Mixed bin, no seating check", "icon": "search", "with": "example"}]},
    "p09": {"type": "bars", "label": "", "note": "Severity · Occurrence · Detection, 1 to 10", "with": "example", "items": [
        {"label": "Sev.", "value": 8, "tone": "bad", "with": "example"},
        {"label": "Occ.", "value": 5, "with": "example"},
        {"label": "Det.", "value": 6, "with": "example"}]},
    "p10": {"type": "stat", "value": 240, "icon": "warning", "label": "RPN for the gasket",
            "unit": "8 × 5 × 6", "with": 1},
    "p11": {"type": "ladder", "top": "HIGH", "bottom": "LOW", "items": [
        {"label": "Act, or justify why not", "icon": "warning", "tone": "bad", "with": 1},
        {"label": "Review and improve", "icon": "search", "with": 1},
        {"label": "Maintain and monitor", "icon": "check", "tone": "good", "with": 1}]},
    "p12": {"type": "versus", "items": [
        {"label": "Detection", "sub": "Final visual check", "icon": "search", "with": 1},
        {"label": "Prevention", "sub": "Stop the cause", "icon": "key", "tone": "good", "with": 0}]},
    "p13": {"type": "ladder", "top": "STRONGEST", "bottom": "WEAKEST", "items": [
        {"label": "Eliminate by design", "icon": "shape", "with": 0},
        {"label": "Prevent: key, lock", "icon": "key", "with": 1},
        {"label": "Detect automatically", "icon": "sensor", "with": 2},
        {"label": "Train, checklist", "icon": "clipboard", "with": 3}]},
    "p14": {"type": "compare", "before": {"label": "Before", "value": 240}, "after": {"label": "After", "value": 32},
            "unit": "RPN for the gasket", "note": "Occurrence 5 → 2 · Detection 6 → 2", "with": 3},
    "p15": {"type": "flow", "items": [
        {"label": "Control plan, SOP", "icon": "clipboard", "with": 0},
        {"label": "Weekly risk review", "icon": "calendar", "with": 1},
        {"label": "Copy to similar units", "icon": "sequence", "tone": "good", "with": 2}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "Which is a useful FMEA cause?",
        "options": ["Operator carelessness",
                    "Two gasket sizes share one bin at the station",
                    "Water gets inside the radio"],
        "correct": 1,
        "explanation": "A useful cause is a specific condition you can control. Carelessness is blame, and water "
                       "inside is the effect.",
        "q_script": "Swali fupi. Kipi kati ya hivi ni chanzo kizuri cha FMEA? Chukua sekunde chache.",
        "a_script": "Ni cha pili. Ni hali mahususi unayoweza kudhibiti. Uzembe ni lawama tu, na maji ndani ni "
                    "athari.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "After adding a sensor and a leak test, the team wants to cut Severity from 8 to 4. Is "
                    "that right?",
        "options": ["Yes: the risk is lower now",
                    "No: Severity changes only if the effect changes",
                    "Yes, if the RPN stays under 100"],
        "correct": 1,
        "explanation": "Severity rates the effect. Water inside a radio is just as bad as before. The new "
                       "controls lower Occurrence and Detection, not Severity.",
        "q_script": "Moja zaidi, hili ni tukio. Baada ya kuongeza sensa na jaribio la kuvuja, timu inataka "
                    "kushusha ukali kutoka nane hadi nne. Ni sahihi? Fikiria.",
        "a_script": "Hapana. Ukali hupima athari, na maji ndani ni mabaya kama awali. Udhibiti mpya hushusha "
                    "kutokea na ugunduzi badala yake.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
