"""burn_down_chart in Swahili, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Swahili neural female voice (sw-KE-ZuriNeural).

  bash tools/build_hindi.sh burn_down_chart_sw --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "bd_sw"
NAME = "burn_down_chart_sw"
LANG = "sw"
VOICE = "sw-KE-ZuriNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Swahili script for the voice. Longest first.
SPOKEN = {
    "Cycle Time Study": "saiko taimu stadi",
    "Burn Down Chart": "ben daun chati",
    "Kaizen": "Kaizen",
    "RF": "aa efu",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Mwezi uliopita, lori liliondoka likikosa ruta themanini. Hakuna aliyeona, hadi Ijumaa "
    "mchana. Unalijua hili? Katika somo hili, utajifunza Burn Down Chart. Utaona jinsi ya "
    "kufuatilia kazi iliyobaki. Utaona ucheleweshaji siku ya pili, si ya tano, na kurekebisha "
    "kwa wakati. Tutamfuata Sneha, msimamizi wa uzalishaji kwenye laini ya ruta za Wi-Fi, "
    "anapohakikisha halitokei tena."
)
OUTRO_SCRIPT = (
    "Basi, mambo matatu ya kukumbuka. Chora mstari bora kwanza, na usiuchore upya ili "
    "uonekane bora. Hesabu kazi iliyokamilika kweli na nzuri tu. Na mstari ukipanda juu ya "
    "bora, chukua hatua siku hiyohiyo, na mwenye jukumu. Hii ndiyo hatua yako wiki hii. "
    "Chagua kazi moja yenye tarehe ya mwisho, na uchore chati yake ya kushuka kabla ya zamu "
    "ya kesho. Kazi nzuri kumaliza somo hili. Ifuatayo, utajifunza Cycle Time Study."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What a Burn-Down Shows",
        "points": [("Work left vs time available", "kazi kiasi gani imebaki"),
                   ("Up: work remaining. Across: time", "Mhimili wima"),
                   ("The line falls toward zero", "mstari unapaswa kushuka")],
        "example": "Sneha's chart: a whiteboard beside the line, visible to every shift.",
        "example_cue": "Sneha anachora yake",
        "script": "Wazo ni hili. Chati ya kushuka inaonyesha kazi kiasi gani imebaki, dhidi ya muda ulio "
                  "nao. Mhimili wima ni kazi iliyobaki. Mhimili mlalo ni muda. Timu inapomaliza kazi, "
                  "mstari unapaswa kushuka kuelekea sifuri. Basi. Rahisi, lakini yenye nguvu. Sneha "
                  "anachora yake kwenye ubao kando ya laini, kila zamu ione. Kwa nini Lean inapenda chati "
                  "rahisi hivi?",
    },
    {
        "key": "p02", "num": 2, "title": "Why Lean Uses It",
        "points": [("A target becomes a visible path", "inageuza lengo kuwa njia"),
                   ("See a gap while it's small", "Unaona pengo"),
                   ("Focus on the constraint", "kuelekeza watu wako")],
        "example": "Last month: only a due date. The gap showed up on Friday afternoon.",
        "example_cue": "Mwezi uliopita, Sneha",
        "script": "Kwa sababu inageuza lengo kuwa njia unayoiona. Tarehe ya mwisho pekee haikuambii kitu, "
                  "hadi ipitwe. Chati ya kushuka inakuonyesha kila siku kama uko sawa. Unaona pengo likiwa "
                  "bado dogo. Na unaweza kuelekeza watu wako kwenye kizuizi kimoja kinachozuia kukamilika. "
                  "Mwezi uliopita, Sneha alikuwa na tarehe ya mwisho tu. Aliona pengo Ijumaa. Siku mbili "
                  "zaidi zingekuwa na thamani gani kwako?",
    },
    {
        "key": "p03", "num": 3, "title": "What It's For",
        "points": [("Remaining work visible to everyone", "Inafanya kazi iliyobaki ionekane"),
                   ("Actual progress vs required pace", "Inalinganisha maendeleo halisi"),
                   ("Catch delays early", "Inagundua ucheleweshaji mapema"),
                   ("Recovery backed by facts", "inaunga mkono hatua zako")],
        "example": "The goal: every planned unit reaches zero by the due date.",
        "example_cue": "Lengo ni rahisi",
        "script": "Basi chati ya kushuka inakufanyia nini hasa? Inafanya kazi iliyobaki ionekane kwa timu "
                  "nzima, si mpangaji tu. Inalinganisha maendeleo halisi na kasi unayohitaji. Inagundua "
                  "ucheleweshaji mapema, urekebishaji ukiwa bado nafuu. Na inaunga mkono hatua zako za "
                  "urekebishaji kwa ukweli, si hisia. Lengo ni rahisi. Kila kipimo kilichopangwa kifike "
                  "sifuri kwa tarehe ya mwisho. Tuangalie kilicho kwenye chati.",
    },
    {
        "key": "p04", "num": 4, "title": "The Five Elements",
        "points": [("Axes: work remaining, time", "Mhimili wima"),
                   ("Ideal line: the pace you need", "Mstari bora"),
                   ("Actual line: what really happened", "Mstari halisi"),
                   ("Gap: actual minus ideal", "pengo ni")],
        "example": "Sneha tracks routers still waiting to finish, day by day.",
        "example_cue": "Sneha anafuatilia ruta",
        "script": "Chati ya kushuka ina sehemu tano. Mhimili wima ni kazi iliyobaki, kwa vipande, kasoro, "
                  "hatua au saa. Mhimili mlalo ni muda, kwa zamu, siku au wiki. Mstari bora ni kasi "
                  "unayohitaji. Mstari halisi ni kilichotokea kweli. Na pengo ni umbali kati yao. Sneha "
                  "anafuatilia ruta zinazosubiri kukamilika, siku kwa siku. Wewe ungehesabu kipimo gani "
                  "kwenye laini yako?",
    },
    {
        "key": "p05", "num": 5, "title": "Sneha's Challenge",
        "points": [("1,000 routers in work in progress", "Ruta elfu moja"),
                   ("5 working days to the truck", "Lori linaondoka"),
                   ("Remaining = planned − completed", "Kazi iliyobaki ni sawa")],
        "example": "Day 0: nothing completed, 1,000 routers remaining.",
        "example_cue": "Siku ya sifuri",
        "script": "Hii ndiyo changamoto ya Sneha mwezi huu. Ruta elfu moja zimekwama kwenye kazi "
                  "inayoendelea. Bado zinahitaji jaribio la mwisho na kufungashwa, na vipande vizuri tu "
                  "ndivyo vinahesabika. Lori linaondoka baada ya siku tano za kazi. Hesabu ni rahisi. Kazi "
                  "iliyobaki ni sawa na kazi yote iliyopangwa, toa uliyokamilisha hadi sasa. Siku ya "
                  "sifuri, hakuna kilichofanyika, zote elfu moja zimebaki. Anahitaji kasi gani kila siku?",
    },
    {
        "key": "p06", "num": 6, "title": "The Ideal Burn Rate",
        "points": [("Rate = total work ÷ periods", "kazi yote kugawanywa"),
                   ("1,000 ÷ 5 = 200 a day", "Mia mbili kwa siku"),
                   ("Draw it first, never redraw it", "Uchore kabla")],
        "example": "Ideal line: 1,000 → 800 → 600 → 400 → 200 → 0",
        "example_cue": "Kwa hiyo mstari wake bora",
        "script": "Kasi bora ya kushuka ni kazi yote kugawanywa kwa vipindi ulivyo navyo. Kwa Sneha, ni "
                  "ruta elfu moja kwa siku tano. Mia mbili kwa siku. Kwa hiyo mstari wake bora unashuka "
                  "hadi sifuri kwa hatua tano sawa. Mstari huo ulionyooka ni mpango wake. Uchore kabla kazi "
                  "haijaanza, na usiuchore upya ili uonekane bora. Ukisogeza mpango, unaficha pengo. Sasa, "
                  "nini kilitokea baada ya siku mbili?",
    },
    {
        "key": "p07", "num": 7, "title": "Day Two: Finding the Gap",
        "points": [("Completed: 320", "Timu yake imekamilisha"),
                   ("Remaining: 680. Ideal: 600", "Kwa hiyo mia sita na themanini"),
                   ("Gap: 80 behind plan", "Pengo ni"),
                   ("Three days to recover, quality intact", "Ana siku tatu")],
        "example": "Spotted on Tuesday, not Friday.",
        "example_cue": "anajua Jumanne",
        "script": "Mwisho wa siku ya pili, Sneha anasasisha chati yake. Timu yake imekamilisha ruta mia "
                  "tatu na ishirini. Kwa hiyo mia sita na themanini zimebaki. Lakini mstari bora unasema "
                  "mia sita zingebaki. Pengo ni ruta themanini nyuma ya mpango. Je, ni maafa? Hapana, "
                  "lakini ni ishara. Ana siku tatu za kulirekebisha, bila kupunguza ubora. Na anajua "
                  "Jumanne, si Ijumaa.",
    },
    {
        "key": "p08", "num": 8, "title": "Reading the Lines",
        "points": [("Above ideal: behind. Find the constraint", "Mstari halisi ukiwa juu"),
                   ("Below ideal: ahead. Confirm quality", "Ukiwa chini"),
                   ("Ahead with bad units isn't ahead", "Kuwa mbele na vipande vibaya")],
        "example": "Sneha's line sits above the ideal. What's stopping routers from finishing?",
        "example_cue": "Mstari wa Sneha ulikuwa juu",
        "script": "Basi unasomaje mistari? Mstari halisi ukiwa juu ya ule bora, kazi zaidi imebaki kuliko "
                  "ilivyopangwa. Tafuta kizuizi, na weka hatua ya urekebishaji. Ukiwa chini, uko mbele. "
                  "Vizuri, lakini thibitisha ubora, na dumisha kasi. Kuwa mbele na vipande vibaya si kuwa "
                  "mbele hata kidogo. Mstari wa Sneha ulikuwa juu. Kwa hiyo swali lake lilikuwa rahisi. "
                  "Nini kinazuia ruta kukamilika? Wewe ungeangalia nini kwanza?",
    },
    {
        "key": "p09", "num": 9, "title": "Flat Lines & Reaching Zero",
        "points": [("Flat line: nothing closed", "Mstari bapa unamaanisha"),
                   ("Check stoppage, owner, data", "Kwa hiyo angalia kusimama"),
                   ("At zero: verify, then close", "mstari ukifika sifuri")],
        "example": "Wednesday: Sneha's line went flat for a whole shift.",
        "example_cue": "Jumatano",
        "script": "Mifumo miwili zaidi ni muhimu. Mstari bapa unamaanisha hakuna kilichokamilika. Ama kazi "
                  "ilisimama, ama hakuna aliyesasisha chati. Wakati mwingine vyote. Kwa hiyo angalia "
                  "kusimama kwa kazi, angalia mwenye jukumu, na angalia data. Na mstari ukifika sifuri? "
                  "Usisherehekee tu. Thibitisha kila kipande kinatimiza vigezo vya kukubalika, kisha ufunge "
                  "rasmi. Jumatano, mstari wa Sneha ulikuwa bapa zamu nzima. Kwa nini?",
    },
    {
        "key": "p10", "num": 10, "title": "The Daily Review",
        "points": [("Update and compare", "Sasisha, kwa kuandika"),
                   ("Explain the main cause", "Eleza chanzo kikuu"),
                   ("Act: an owner and a due time", "Chukua hatua, na mwenye jukumu"),
                   ("Confirm at the next update", "Kisha thibitisha")],
        "example": "Sneha runs the review in 10 minutes, at the start of every shift.",
        "example_cue": "Sneha anafanya hili",
        "script": "Kabla hatujajua, hii ndiyo tabia inayoligundua. Chati inasaidia tu ukiipitia kwa njia "
                  "ileile kila siku. Sasisha, kwa kuandika kilichokamilika na kuhesabu upya kilichobaki. "
                  "Linganisha halisi na bora. Eleza chanzo kikuu cha pengo baya. Chukua hatua, na mwenye "
                  "jukumu na muda wa mwisho. Kisha thibitisha, kwenye sasisho linalofuata, kwamba mstari "
                  "unarudi. Sneha anafanya hili kwa dakika kumi, mwanzoni mwa kila zamu. Wewe je?",
    },
    {
        "key": "p11", "num": 11, "title": "Sneha's Recovery",
        "points": [("Constraint: one RF tester down", "Kituo kimoja cha jaribio cha RF"),
                   ("Second tester, priority staffing", "Fundi aliwasha"),
                   ("One named owner updates the chart", "Aliteua mwenye jukumu mmoja")],
        "example": "Friday: zero routers remaining, a few hours before the truck.",
        "example_cue": "Kufikia Ijumaa",
        "script": "Mstari bapa wa Jumatano ulimaanisha hivi. Kituo kimoja cha jaribio cha RF kilisimama kwa "
                  "urekebishaji wa vipimo. Ruta zilirundikana mbele yake. Na hakuna aliyesasisha chati, kwa "
                  "sababu hakuna aliyeteuliwa. Sneha alirekebisha yote mawili. Fundi aliwasha kipima cha "
                  "pili, na jaribio likapewa wafanyakazi kwanza. Aliteua mwenye jukumu mmoja kusasisha "
                  "chati kwa saa maalum. Kufikia Ijumaa, mstari uligusa sifuri, saa chache kabla ya lori. "
                  "Wapi pengine ungetumia hili?",
    },
    {
        "key": "p12", "num": 12, "title": "Where to Use It",
        "points": [("A clear start, a clear finish, a deadline", "kazi ikiwa na"),
                   ("Production: work in progress, recovery", "Ondoa kazi inayoendelea"),
                   ("Quality: critical defects to zero", "Funga kila kasoro muhimu"),
                   ("Maintenance and kaizen actions", "Maliza hatua za matengenezo")],
        "example": "Sneha's quality team now burns down open defects to zero before shipment.",
        "example_cue": "Timu ya ubora ya Sneha",
        "script": "Chati za kushuka si za uzalishaji tu. Tumia moja kazi ikiwa na kiasi wazi cha kuanzia, "
                  "mwisho wazi, na tarehe ya mwisho. Ondoa kazi inayoendelea kabla ya kubadilisha bidhaa. "
                  "Rekebisha upungufu kabla ya muda wa kusafirisha. Funga kila kasoro muhimu kabla ya "
                  "usafirishaji. Maliza hatua za matengenezo zilizo wazi, au kazi za Kaizen, kabla ya "
                  "ukaguzi. Timu ya ubora ya Sneha sasa inashusha kasoro zilizo wazi pia. Nini kina tarehe "
                  "ya mwisho kwako wiki hii?",
    },
    {
        "key": "p13", "num": 13, "title": "Honest Data",
        "points": [("One unit, a frozen starting quantity", "Tumia kipimo kimoja"),
                   ("Define “complete” before you start", "Eleza hasa lini"),
                   ("Count only good output", "hesabu matokeo")],
        "example": "Routers waiting for retest: not counted as complete.",
        "example_cue": "Alhamisi",
        "script": "Chati ni ya kweli kama data yake tu. Tumia kipimo kimoja tangu mwanzo hadi mwisho. "
                  "Usibadilishe kiasi cha kuanzia, isipokuwa mabadiliko ya wigo yameidhinishwa. Eleza hasa "
                  "lini kitu kinahesabiwa kimekamilika. Na hesabu matokeo yenye ubora tu. Alhamisi, timu ya "
                  "Sneha ilitaka kuhesabu ruta zinazosubiri jaribio upya. Alikataa. Nusu si kamili, na "
                  "kipande kilichoshindwa hakijakamilika pia. Wewe ungezihesabu?",
    },
    {
        "key": "p14", "num": 14, "title": "Common Mistakes",
        "points": [("Changing the starting quantity", "Kubadilisha kiasi cha kuanzia"),
                   ("Late or irregular updates", "Masasisho ya kuchelewa"),
                   ("Counting partial or rejected units", "Kuhesabu kazi nusu"),
                   ("A chart with no actions", "chati bila hatua")],
        "example": "Sneha logs approved scope changes in a separate box beside her chart.",
        "example_cue": "Sneha anaandika mabadiliko",
        "script": "Jihadhari na makosa ya kawaida. Kubadilisha kiasi cha kuanzia kunaficha pengo la awali. "
                  "Masasisho ya kuchelewa yanamaanisha unachukua hatua ucheleweshaji ukishakua. Kuhesabu "
                  "kazi nusu, au vipande vilivyokataliwa, kunafanya maendeleo yaonekane bora kuliko "
                  "yalivyo. Na chati bila hatua ni ripoti tu. Sneha anaandika mabadiliko ya wigo "
                  "yaliyoidhinishwa kwenye kisanduku chake kando ya chati. Pengo la awali linabaki "
                  "kuonekana. Kosa lipi umeshaliona?",
    },
    {
        "key": "p15", "num": 15, "title": "Strengths, Limits & Checklist",
        "points": [("Simple, fast, an early warning", "Chati ya kushuka ni rahisi"),
                   ("Won't find the root cause by itself", "haitaeleza"),
                   ("Define, confirm, calculate, name an owner", "Hii ndiyo orodha yako"),
                   ("Update, act, close only at zero", "Kisha sasisha")],
        "example": "Sneha pins this checklist beside every new chart.",
        "example_cue": "Sneha anabandika orodha hii",
        "script": "Basi uamuzi ni upi? Chati ya kushuka ni rahisi, inasomeka haraka, na inakuonya kabla ya "
                  "tarehe ya mwisho. Lakini haitaeleza chanzo cha msingi yenyewe. Na inategemea masasisho "
                  "ya kweli na ya wakati. Hii ndiyo orodha yako. Fafanua kazi, na maana ya kukamilika. "
                  "Thibitisha kiasi cha kuanzia na tarehe. Hesabu kasi bora, na teua mwenye jukumu. Kisha "
                  "sasisha, chukua hatua, na funga ukifika sifuri tu. Sneha anabandika orodha hii kando ya "
                  "kila chati mpya.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Work left", "icon": "stack", "with": 0},
        {"label": "Time available", "icon": "clock", "with": 1},
        {"label": "Falls to zero", "icon": "chartDown", "tone": "good", "with": 2}]},
    "p02": {"type": "versus", "items": [
        {"label": "Only a due date", "sub": "Gap found on Friday", "icon": "calendar", "tone": "bad", "with": "example"},
        {"label": "A burn-down", "sub": "Gap seen while it's small", "icon": "chartDown", "tone": "good", "with": 1}]},
    "p03": {"type": "icons", "items": [
        {"label": "Visible to all", "icon": "search", "with": 0},
        {"label": "Actual vs pace", "icon": "scale", "with": 1},
        {"label": "Early warning", "icon": "warning", "with": 2},
        {"label": "Facts, not feelings", "icon": "clipboard", "with": 3}]},
    "p04": {"type": "icons", "items": [
        {"label": "Work remaining", "sub": "Vertical axis", "icon": "stack", "with": 0},
        {"label": "Time", "sub": "Horizontal axis", "icon": "calendar", "with": 0},
        {"label": "Ideal line", "icon": "chartDown", "with": 1},
        {"label": "Actual line", "icon": "pin", "with": 2},
        {"label": "Gap", "icon": "scale", "tone": "bad", "with": 3}]},
    "p05": {"type": "stat", "value": 1000, "icon": "box", "label": "routers in work in progress",
            "unit": "5 working days to the truck", "with": 0},
    "p06": {"type": "bars", "label": "", "note": "Ideal line: 200 fewer routers each day", "with": "example", "items": [
        {"label": "Day 0", "value": 1000, "with": "example"},
        {"label": "Day 1", "value": 800, "with": "example"},
        {"label": "Day 2", "value": 600, "with": "example"},
        {"label": "Day 3", "value": 400, "with": "example"},
        {"label": "Day 4", "value": 200, "with": "example"},
        {"label": "Day 5", "value": 0, "tone": "good", "with": "example"}]},
    "p07": {"type": "bars", "label": "", "note": "Routers remaining, end of day 2: 80 behind plan", "items": [
        {"label": "Ideal", "value": 600, "tone": "good", "with": 1},
        {"label": "Actual", "value": 680, "tone": "bad", "with": 1}]},
    "p08": {"type": "versus", "items": [
        {"label": "Above ideal", "sub": "Behind: find the constraint", "icon": "chartUp", "tone": "bad", "with": 0},
        {"label": "Below ideal", "sub": "Ahead: confirm quality", "icon": "chartDown", "tone": "good", "with": 1}]},
    "p09": {"type": "flow", "items": [
        {"label": "Flat line", "sub": "Nothing closed", "icon": "warning", "tone": "bad", "with": 0},
        {"label": "Stoppage? Owner? Data?", "icon": "search", "with": 1},
        {"label": "At zero: verify, close", "icon": "check", "tone": "good", "with": 2}]},
    "p10": {"type": "steps", "items": [
        {"label": "Update", "with": 0}, {"label": "Compare", "with": 0},
        {"label": "Explain", "with": 1}, {"label": "Act", "with": 2},
        {"label": "Confirm", "with": 3}]},
    "p11": {"type": "flow", "items": [
        {"label": "RF tester down", "icon": "test", "tone": "bad", "with": 0},
        {"label": "Second tester online", "icon": "wrench", "with": 1},
        {"label": "One chart owner", "icon": "person", "with": 2}],
        "then": {"type": "stat", "value": 0, "icon": "check", "label": "routers remaining on Friday",
                 "unit": "a few hours before the truck", "with": "example"}},
    "p12": {"type": "icons", "items": [
        {"label": "Work in progress", "icon": "box", "with": 1},
        {"label": "Shortfall recovery", "icon": "chartUp", "with": 1},
        {"label": "Critical defects", "icon": "warning", "with": 2},
        {"label": "Maintenance, kaizen", "icon": "wrench", "with": 3}]},
    "p13": {"type": "icons", "items": [
        {"label": "One unit, frozen start", "icon": "lock", "with": 0},
        {"label": "“Complete” defined", "icon": "clipboard", "with": 1},
        {"label": "Good output only", "icon": "check", "tone": "good", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Waiting for retest", "sub": "Not complete", "icon": "cross", "tone": "bad", "with": "example"},
            {"label": "Passed and packed", "sub": "Counts", "icon": "check", "tone": "good", "with": "example"}]}},
    "p14": {"type": "icons", "items": [
        {"label": "Moved start quantity", "icon": "stack", "tone": "bad", "with": 0},
        {"label": "Late updates", "icon": "clock", "tone": "bad", "with": 1},
        {"label": "Partial or rejected", "icon": "trash", "tone": "bad", "with": 2},
        {"label": "No actions", "icon": "cross", "tone": "bad", "with": 3}]},
    "p15": {"type": "doc", "items": [
        {"label": "Define the work and “complete”", "icon": "clipboard", "with": 2},
        {"label": "Confirm start quantity and date", "icon": "calendar", "with": 2},
        {"label": "Ideal rate, one owner", "icon": "person", "with": 2},
        {"label": "Update, act, close only at zero", "icon": "check", "with": 3}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "800 units must be cleared in 4 days. After day 2, 340 are done. Where is the team?",
        "options": ["60 units ahead of plan", "60 units behind plan", "Exactly on plan"],
        "correct": 1,
        "explanation": "Ideal remaining at day 2 = 800 − 2 × 200 = 400. Actual remaining = 800 − 340 = 460. 460 "
                       "− 400 = 60 behind plan.",
        "q_script": "Jaribu haraka. Vipande mia nane lazima vimalizwe kwa siku nne. Baada ya siku ya pili, "
                    "mia tatu na arobaini vimekamilika. Timu iko wapi? Chukua sekunde chache.",
        "a_script": "Wako nyuma kwa vipande sitini. Mia nne zingepaswa kubaki, lakini mia nne na sitini bado "
                    "zimebaki. Mstari halisi uko juu ya ule bora.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "A defect burn-down has been flat for two days. What should the team check first?",
        "options": ["Nothing: a flat line means things are stable",
                    "Whether work stopped, who owns it, and whether the data was updated",
                    "Redraw the ideal line to match reality"],
        "correct": 1,
        "explanation": "A flat line means nothing closed. Check for a stoppage, the owner and the data. "
                       "Redrawing the ideal line only hides the gap.",
        "q_script": "Moja zaidi, ni kisa cha mfano. Chati ya kushuka ya kasoro imekuwa bapa kwa siku mbili. "
                    "Timu iangalie nini kwanza? Fikiria.",
        "a_script": "Angalia kama kazi ilisimama, nani mwenye jukumu, na kama kuna aliyesasisha data. Kuchora "
                    "upya mstari bora kungeficha pengo tu.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
