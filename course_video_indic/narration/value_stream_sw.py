"""value_stream in Swahili, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Swahili neural female voice (sw-KE-ZuriNeural).

  bash tools/build_hindi.sh value_stream_sw --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "vs_sw"
NAME = "value_stream_sw"
LANG = "sw"
VOICE = "sw-KE-ZuriNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Swahili script for the voice. Longest first.
SPOKEN = {
    "Value Stream Mapping": "valyu strimu mapingi",
    "Why-Why": "wai wai",
    "Pareto": "Pareto",
    "Kanban": "Kanban",
    "Kaizen": "Kaizen",
    "Gemba": "Gemba",
    "TAKT": "takti",
    "WIP": "dabliyuu ai pii",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "King'amuzi huchukua dakika kumi na tano kuunganishwa na kujaribiwa. Lakini huchukua "
    "karibu siku nne kumfikia mteja. Muda huo wote unaenda wapi? Katika somo hili, utajifunza "
    "Value Stream Mapping. Utaona jinsi ya kuchora mtiririko halisi wa vifaa na taarifa. "
    "Kisha utapata kusubiri, na kubuni hali bora ya baadaye. Tutamfuata Rahul, mhandisi wa "
    "uboreshaji, akichora laini ya ving'amuzi ya kiwanda chake."
)
OUTRO_SCRIPT = (
    "Basi, mambo matatu ya kukumbuka. Chora mtiririko halisi, wa vifaa na taarifa. Muda "
    "mwingi wa uongozi hujificha kwenye kusubiri, si kazini. Na buni hali ya baadaye "
    "unayoweza kuthibitisha, kabla ya kupunguza stoo. Hii ni kazi yako wiki hii. Fuata "
    "familia moja ya bidhaa nyuma kutoka usafirishaji, uhesabu kila rundo. Kazi nzuri kwa "
    "kumaliza somo hili. Kisha, utajifunza uchambuzi wa Why-Why, kupata vyanzo halisi."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What a VSM Shows",
        "points": [("One product family, order to delivery", "inaonyesha safari nzima"),
                   ("Material and the information driving it", "Inajumuisha vifaa"),
                   ("Value-added work, waiting, inventory", "Inaonyesha kazi yenye thamani"),
                   ("A shared picture of reality", "Ni picha ya pamoja")],
        "example": "Rahul follows a set-top box from incoming boards to dispatch — including planning "
                   "signals and warehouse release.",
        "example_cue": "Rahul anafuata king'amuzi",
        "script": "Wazo kuu ni hili. Ramani ya thamani inaonyesha safari nzima ya familia moja ya bidhaa, "
                  "kutoka oda ya mteja hadi usafirishaji. Inajumuisha vifaa, na taarifa zinazoviendesha. "
                  "Inaonyesha kazi yenye thamani, kusubiri, marundo ya stoo, na ishara za polepole. Ni "
                  "picha ya pamoja ya ukweli, si chati ya mapambo. Rahul anafuata king'amuzi kutoka bodi "
                  "zinazoingia hadi usafirishaji. Anajumuisha ishara za mipango na utoaji wa ghala, si "
                  "laini tu. Kwako, thamani ni nini?",
    },
    {
        "key": "p02", "num": 2, "title": "Value, Flow & Waste",
        "points": [("Value: what the customer would pay for", "Thamani ni kile mteja wako"),
                   ("Needed today, but no value", "Kazi fulani haiongezi thamani"),
                   ("Pure waste: waiting, transport, rework", "Kisha kuna upotevu mtupu")],
        "example": "Rahul's box: 15 minutes built and tested vs 2 days waiting for material release.",
        "example_cue": "King'amuzi cha Rahul kinatumia",
        "script": "Thamani ni kile mteja wako angelipia kwa hiari. Inabadilisha umbo, ufaaji au kazi ya "
                  "bidhaa, sawa mara ya kwanza. Kazi fulani haiongezi thamani ila inahitajika leo, kama "
                  "ukaguzi wa lazima. Kisha kuna upotevu mtupu, kama kusubiri, usafiri na marekebisho. "
                  "King'amuzi cha Rahul kinatumia dakika kumi na tano kujengwa na kujaribiwa. Kinasubiri "
                  "siku mbili vifaa vitolewe. Ungeshambulia kipi kwanza? Sekunde za kuunganisha, au siku za "
                  "kusubiri?",
    },
    {
        "key": "p03", "num": 3, "title": "Product Families & Scope",
        "points": [("Don't map everything at once", "Usichore kila kitu"),
                   ("Family: same steps and equipment", "Familia ya bidhaa ni"),
                   ("Products × processes grid", "Tengeneza jedwali rahisi"),
                   ("Group products that share a route", "Kisha panga pamoja bidhaa")],
        "example": "Phones and audio devices share packing but test very differently — so they get separate "
                   "maps.",
        "example_cue": "Rahul aliona simu",
        "script": "Usichore kila kitu mara moja. Familia ya bidhaa ni kundi la bidhaa zinazopitia karibu "
                  "hatua na vifaa vilevile. Kuchanganya bidhaa zisizohusiana huficha tofauti, na wastani "
                  "huanza kudanganya. Tengeneza jedwali rahisi, bidhaa ubavuni na michakato juu. Kisha "
                  "panga pamoja bidhaa zenye njia moja. Rahul aliona simu na vifaa vya sauti vinashiriki "
                  "ufungaji, lakini majaribio yao ni tofauti kabisa. Basi zinapata ramani tofauti. Ungeanza "
                  "na familia ipi?",
    },
    {
        "key": "p04", "num": 4, "title": "Symbols & Conventions",
        "points": [("Factory icons: customer and supplier", "Alama za kiwanda zinaonyesha"),
                   ("Process boxes + data boxes", "Visanduku vya mchakato vinaonyesha"),
                   ("Triangles: inventory waiting", "Pembetatu zinaonyesha"),
                   ("Material vs information arrows", "Mishale minene hubeba")],
        "example": "Kaizen bursts mark ideas; a timeline splits processing from waiting. Always add a "
                   "legend.",
        "example_cue": "Milipuko ya Kaizen huonyesha",
        "script": "Ramani hizi hutumia lugha rahisi ya picha. Alama za kiwanda zinaonyesha mteja na "
                  "msambazaji wako. Visanduku vya mchakato vinaonyesha kazi, chini yake data ya muda wa "
                  "mzunguko, kubadilisha, upatikanaji na mavuno. Pembetatu zinaonyesha stoo inayosubiri. "
                  "Mishale minene hubeba vifaa, na myembamba taarifa. Milipuko ya Kaizen huonyesha mawazo "
                  "ya kuboresha. Mstari wa muda chini hutenganisha kazi na kusubiri. Alama hutofautiana kwa "
                  "kampuni, weka ufunguo daima. Tayari kukusanya data halisi?",
    },
    {
        "key": "p05", "num": 5, "title": "Gemba Walk & Data",
        "points": [("Start at the gemba", "Kuchora kunaanzia Gemba"),
                   ("Walk from dispatch back to supplier", "Tembea kutoka usafirishaji"),
                   ("Time real cycles yourself", "Pima mizunguko halisi"),
                   ("Count WIP at every buffer", "Hesabu WIP")],
        "example": "Rahul's system showed one number for test WIP, his physical count another. He reconciled "
                   "them before any math.",
        "example_cue": "Mfumo wa Rahul ulionyesha",
        "script": "Kuchora kunaanzia Gemba, mahali kazi inapofanyika kweli. Tembea kutoka usafirishaji "
                  "kurudi kwa msambazaji. Utaona foleni halisi, na kama vifaa vinavutwa au vinasukumwa. "
                  "Pima mizunguko halisi mwenyewe, mara kadhaa, badala ya kuamini muda sanifu. Hesabu WIP "
                  "kwenye kila kinga. Mfumo wa Rahul ulionyesha namba moja ya WIP ya jaribio. Hesabu yake "
                  "ya mkono ilionyesha nyingine. Alizipatanisha kabla ya hesabu yoyote. Kisha, mteja wako "
                  "anahitaji uende kasi gani?",
    },
    {
        "key": "p06", "num": 6, "title": "Customer Demand & TAKT",
        "points": [("TAKT: the pace your customer needs", "TAKT inaweka kasi"),
                   ("Net time ÷ good units, same period", "Gawa muda halisi uliopo"),
                   ("Compare every station against it", "Sasa linganisha kila kituo")],
        "example": "1,200 good boxes in one shift → TAKT 21 seconds, about 170 an hour. A 24-second station "
                   "can't keep up alone.",
        "example_cue": "Laini ya Rahul ina zamu moja",
        "script": "TAKT inaweka kasi anayohitaji mteja wako. Gawa muda halisi uliopo kwa vipande vizuri "
                  "vinavyohitajika, kipindi kilekile. Muda halisi huondoa mapumziko na mikwamo iliyopangwa. "
                  "Laini ya Rahul ina zamu moja, inahitaji ving'amuzi vizuri elfu moja mia mbili kwa siku. "
                  "Ni TAKT ya sekunde ishirini na moja kwa kipande, au karibu mia moja sabini kwa saa. Sasa "
                  "linganisha kila kituo nayo. Kituo kimoja ni sekunde ishirini na nne. Inamaanisha nini "
                  "kwako? Hakimudu, isipokuwa kituo cha pili kiende sambamba.",
    },
    {
        "key": "p07", "num": 7, "title": "The Current-State Map",
        "points": [("Demand on the right, work upstream", "Weka mahitaji ya mteja"),
                   ("Data under each box", "Ongeza data"),
                   ("Draw the information flow", "Kisha chora mtiririko wa taarifa"),
                   ("Check it with your operators", "Mwisho, waulize wafanyakazi wako")],
        "example": "Planning released weekly batches; test could only handle a daily rate — boxes piled up "
                   "in between.",
        "example_cue": "Ramani ya Rahul ilifichua",
        "script": "Chora hali ya sasa. Weka mahitaji ya mteja kulia, kisha rudi nyuma kila mchakato na "
                  "kinga. Ongeza data chini ya kila kisanduku. Kisha chora mtiririko wa taarifa. Utabiri, "
                  "ratiba za siku, oda za kazi na ishara za Kanban. Ramani ya Rahul ilifichua mgongano. "
                  "Mipango ilitoa makundi ya wiki kwa kuunganisha, lakini jaribio liliweza kiwango cha siku "
                  "tu. Basi ving'amuzi nusu vilirundikana kati. Mwisho, waulize wafanyakazi wako. Mishale "
                  "inalingana na siku ya kawaida?",
    },
    {
        "key": "p08", "num": 8, "title": "Lead Time & Inventory",
        "points": [("Timeline: working vs waiting", "Mstari wa muda unatenganisha"),
                   ("Waiting = buffer ÷ daily demand", "Kukadiria kusubiri"),
                   ("Value-added ratio: a signal, not proof", "Sehemu hiyo ndogo")],
        "example": "Three buffers at 1,200 a day = 3.5 days of waiting vs 15 minutes of processing.",
        "example_cue": "Rahul ana kinga tatu",
        "script": "Mstari wa muda unatenganisha muda wa kazi na wa kusubiri. Kukadiria kusubiri, gawa stoo "
                  "ya kila kinga kwa mahitaji ya siku. Rahul ana kinga tatu, na mahitaji ya elfu moja mia "
                  "mbili kwa siku. Pamoja zinashika siku tatu na nusu za kusubiri. Kazi halisi ni dakika "
                  "kumi na tano tu. Unaona pengo? Sehemu hiyo ndogo ni uwiano wa thamani. Ichukue kama "
                  "ishara, si uthibitisho kwamba kusubiri kote kunaweza kutoweka. Basi kwa nini stoo hiyo "
                  "iko pale?",
    },
    {
        "key": "p09", "num": 9, "title": "Constraints & Causes",
        "points": [("A map shows where, not why", "Ramani inakuambia"),
                   ("Long queues, expediting, rework loops", "Tafuta foleni ndefu"),
                   ("Dig deeper: Pareto, five whys, fishbone", "Kisha chimba zaidi")],
        "example": "2,000 boxes waiting at test: too few testers, downtime, firmware or batch releases? "
                   "Check before buying.",
        "example_cue": "Rahul alikuta ving'amuzi elfu mbili",
        "script": "Ramani inakuambia pa kuangalia, si kwa nini inatokea. Tafuta foleni ndefu, haraka za "
                  "kila mara, na kazi inayorudiwa. Kisha chimba zaidi kwa chati za Pareto, kwa nini tano, "
                  "au mfupa wa samaki. Rahul alikuta ving'amuzi elfu mbili vikisubiri jaribio. Wapimaji "
                  "wachache? Mikwamo? Programu dhaifu? Au makundi makubwa? Kila moja lina suluhisho lake. "
                  "Basi alikagua data kabla ya kununua kipimaji. Ungekagua nini kwanza?",
    },
    {
        "key": "p10", "num": 10, "title": "Future State: Flow & Pull",
        "points": [("Continuous flow at or below TAKT", "Tumia mtiririko endelevu"),
                   ("Capped first-in, first-out lanes", "tumia njia ya kwanza kuingia, kwanza kutoka"),
                   ("Supermarket with pull signals", "tumia supamaketi"),
                   ("One pacemaker process", "Kisha chagua kiongoza-kasi kimoja")],
        "example": "Rahul's design: assembly and packing share a capped lane; boards are pulled from a "
                   "supermarket.",
        "example_cue": "Kwenye muundo wa Rahul",
        "script": "Sasa buni hali ya baadaye. Iwe bora, na halisi. Tumia mtiririko endelevu hatua zikimudu "
                  "TAKT au chini. Zisipoweza, tumia njia ya kwanza kuingia, kwanza kutoka, yenye kikomo. "
                  "Mtiririko usipoungana kabisa, tumia supamaketi yenye ishara za kuvuta. Kisha chagua "
                  "kiongoza-kasi kimoja, mchakato pekee wenye ratiba. Kwenye muundo wa Rahul, uunganishaji "
                  "na ufungaji vina njia moja yenye kikomo. Bodi huvutwa kutoka supamaketi. Laini yako "
                  "ingetiririka wapi?",
    },
    {
        "key": "p11", "num": 11, "title": "Pitch, Kanban & Refill",
        "points": [("Pitch = TAKT × pack quantity", "Kipindi cha pakiti ni mdundo"),
                   ("Kanban size: lead time and demand", "Ukubwa wa Kanban hutegemea"),
                   ("Prove replenishment before cutting stock", "Thibitisha kujaza kunafanya kazi")],
        "example": "Packs of 20 → a 7-minute pitch. A kit lasts 6 minutes but a refill takes 12: more kits, "
                   "or a faster refill.",
        "example_cue": "Pakiti za Rahul zina",
        "script": "Kusawazisha hufanya ishara za kuvuta zitabirike. Kipindi cha pakiti ni mdundo wa "
                  "kusogeza pakiti sanifu. Ni TAKT mara idadi ya pakiti. Pakiti za Rahul zina ving'amuzi "
                  "ishirini, kipindi ni dakika saba. Ukubwa wa Kanban hutegemea muda wa kujaza na mahitaji. "
                  "Kifurushi hudumu dakika sita, kujaza ni kumi na mbili. Anahitaji vifurushi zaidi au "
                  "kujaza haraka. Sheria: Thibitisha kujaza kunafanya kazi kabla ya kupunguza stoo. Tayari "
                  "kwa kisa chote?",
    },
    {
        "key": "p12", "num": 12, "title": "Worked Case Study",
        "points": [("1,200 boxes a day; 4,200 waiting", "Mahitaji ni ving'amuzi elfu moja mia mbili"),
                   ("3.5 days of queue time", "Hizo ni siku tatu na nusu"),
                   ("Future state: buffers halved", "Hali yake ya baadaye inapunguza nusu"),
                   ("Validate capacity, material, quality first", "Uwezo wa jaribio")],
        "example": "Queue time falls to under two days — a 50% cut. But he doesn't flip the switch yet.",
        "example_cue": "Muda wa foleni unashuka",
        "script": "Hiki ni kisa cha Rahul, kwa namba za mafunzo. Mahitaji ni ving'amuzi elfu moja mia mbili "
                  "kwa siku. Leo, vipande elfu nne mia mbili vinasubiri kwenye kinga tatu. Hizo ni siku "
                  "tatu na nusu za foleni. Hali yake ya baadaye inapunguza nusu kila kinga, hadi elfu mbili "
                  "mia moja. Muda wa foleni unashuka chini ya siku mbili. Punguzo la asilimia hamsini. "
                  "Lakini bado hajabadilisha. Uwezo wa jaribio, vifaa na udhibiti wa ubora vitamudu kinga "
                  "ndogo? Ungekaguaje?",
    },
    {
        "key": "p13", "num": 13, "title": "KPIs & Real Benefits",
        "points": [("Measure the whole flow", "Pima mtiririko mzima"),
                   ("Lead time, WIP, delivery, FPY", "Fuatilia muda wa uongozi, WIP"),
                   ("Baseline, then verify for weeks", "Weka msingi"),
                   ("Watch for stock that just moved", "Angalia stoo")],
        "example": "Lower WIP frees about ₹31 lakh of inventory — cash released once, not profit every year.",
        "example_cue": "WIP ndogo ya Rahul",
        "script": "Pima mtiririko mzima, si kasi ya kituo tu. Fuatilia muda wa uongozi, WIP, usafirishaji "
                  "kwa wakati na mavuno ya mara ya kwanza. Weka msingi, kisha thibitisha kwa wiki kadhaa "
                  "wakilishi. Angalia stoo iliyohamia mahali pengine. Huu ni mtego wa pesa. WIP ndogo ya "
                  "Rahul inaachilia stoo ya karibu rupia laki thelathini na moja. Ni pesa ya mara moja. Si "
                  "faida ya laki thelathini na moja kila mwaka. Timu yako ya fedha ingeona tofauti? Ripoti "
                  "kwa uaminifu.",
    },
    {
        "key": "p14", "num": 14, "title": "Governance & 90 Days",
        "points": [("Every function has a role", "Uboreshaji wa mtiririko wa thamani unahitaji"),
                   ("Days 1–30: pick family, map current", "Katika siku thelathini za kwanza"),
                   ("Days 31–60: design future, pilot pull", "Katika thelathini zinazofuata"),
                   ("Days 61–90: stabilize, audit, scale", "Katika thelathini za mwisho")],
        "example": "Rahul fixed the test bottleneck before cutting its buffer — otherwise the line starves.",
        "example_cue": "Rahul alirekebisha kizuizi cha jaribio",
        "script": "Uboreshaji wa mtiririko wa thamani unahitaji kila idara. Mipango inamiliki mantiki ya "
                  "ratiba. Uzalishaji unamiliki mtiririko, Ubora udhibiti, Vifaa kujaza. Uongozi huondoa "
                  "vizuizi. Katika siku thelathini za kwanza, chagua familia na chora hali ya sasa. Katika "
                  "thelathini zinazofuata, buni hali ya baadaye, jaribu kuvuta. Katika thelathini za "
                  "mwisho, imarisha, kagua na panua. Rahul alirekebisha kizuizi cha jaribio kabla ya "
                  "kupunguza kinga. Sivyo, laini hukosa vifaa. Ungeanza na jaribio lipi?",
    },
    {
        "key": "p15", "num": 15, "title": "Do's, Don'ts & Template",
        "points": [("Update when demand or routing changes", "Isasishe mahitaji"),
                   ("Map real flow, involve operators", "Basi chora mtiririko halisi"),
                   ("Cycle time ≠ lead time", "usichanganye muda wa mzunguko"),
                   ("Check capacity before removing buffers", "usiondoe kinga")],
        "example": "A map with only process boxes isn't a value stream map. It's just a flowchart.",
        "example_cue": "Ramani yenye visanduku vya mchakato tu",
        "script": "Ramani nzuri ni chombo hai cha maamuzi. Isasishe mahitaji, njia au vikwazo vikubwa "
                  "vikibadilika. Basi chora mtiririko halisi, kwa vipimo thabiti, na shirikisha wafanyakazi "
                  "wako. Onyesha njia za kurekebisha na ishara za mipango. Lakini usichanganye muda wa "
                  "mzunguko na muda wa uongozi. Usiite pesa ya mara moja akiba ya mwaka. Na usiondoe kinga "
                  "kabla ya kukagua uwezo na kujaza. Ramani yenye visanduku vya mchakato tu si ramani ya "
                  "thamani. Ni chati ya mtiririko tu.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "One product family", "icon": "box"}, {"label": "Material + information", "icon": "sequence"},
        {"label": "Work vs waiting", "icon": "clock"}, {"label": "A shared picture", "icon": "person"}]},
    "p02": {"type": "versus", "items": [
        {"label": "2 days waiting", "sub": "for material release", "icon": "clock", "with": "example"},
        {"label": "15 minutes of real work", "sub": "built and tested", "icon": "wrench", "with": "example"}]},
    "p03": {"type": "matrix", "prefix": "check", "cols": ["Assembly", "Phone test", "Audio test", "Packing"],
            "note": "Same packing, different test: separate maps", "items": [
        {"label": "Phones", "cells": [3, 3, None, 3], "with": 2},
        {"label": "Audio", "cells": [3, None, 3, 3], "with": 3}]},
    "p04": {"type": "icons", "items": [
        {"label": "Customer, supplier", "icon": "box"}, {"label": "Process + data boxes", "icon": "clipboard"},
        {"label": "Triangles: inventory", "icon": "stack"}, {"label": "Material vs information", "icon": "sequence"}]},
    "p05": {"type": "flow", "items": [
        {"label": "Go to the gemba", "icon": "walk"},
        {"label": "Walk back from dispatch", "icon": "sequence"},
        {"label": "Time real cycles", "icon": "clock"},
        {"label": "Count every buffer", "sub": "Reconcile with the system", "icon": "count", "tone": "good"}]},
    "p06": {"type": "icons", "items": [
        {"label": "TAKT", "sub": "The customer's pace", "icon": "clock", "with": 0},
        {"label": "Net time ÷ good units", "icon": "count", "with": 1},
        {"label": "Compare every station", "icon": "scale", "with": 2}],
        "then": {"type": "bars", "label": "TAKT", "value": 21, "suffix": " s", "note": "can't keep up alone",
                 "unit": "1,200 good boxes a shift ≈ 170 an hour", "with": "example", "items": [
            {"label": "One station", "value": 24, "tone": "bad", "with": "example"}]}},
    "p07": {"type": "flow", "items": [
        {"label": "Planning: weekly batches", "icon": "calendar", "with": "example"},
        {"label": "Boxes pile up", "sub": "Semi-finished, waiting", "icon": "stack", "tone": "bad", "with": "example"},
        {"label": "Test: a daily rate", "icon": "test", "with": "example"}]},
    "p08": {"type": "icons", "items": [
        {"label": "Working vs waiting", "icon": "clock", "with": 0},
        {"label": "Buffer ÷ daily demand", "icon": "count", "with": 1},
        {"label": "Value-added ratio", "sub": "A signal, not proof", "icon": "search", "with": 2}],
        "then": {"type": "stat", "value": 3.5, "decimals": 1, "suffix": " days", "icon": "clock", "label": "of waiting",
                 "unit": "vs just 15 minutes of processing", "with": "example"}},
    "p09": {"type": "flow", "items": [
        {"label": "A map shows where, not why", "icon": "search", "with": 0},
        {"label": "Queues, expediting, rework", "icon": "stack", "with": 1},
        {"label": "Pareto, five whys, fishbone", "icon": "gear", "with": 2}],
        "then": {"type": "icons", "with": "example", "items": [
            {"label": "Too few testers?", "icon": "test", "with": "example"},
            {"label": "Downtime?", "icon": "clock", "with": "example"},
            {"label": "Firmware?", "icon": "chip", "with": "example"},
            {"label": "Batch releases?", "icon": "stack", "with": "example"}]}},
    "p10": {"type": "flow", "items": [
        {"label": "Boards pulled from a supermarket", "icon": "tray"},
        {"label": "Assembly", "icon": "wrench"},
        {"label": "A capped FIFO lane", "icon": "sequence"},
        {"label": "Packing: the pacemaker", "icon": "box", "tone": "good"}]},
    "p11": {"type": "icons", "items": [
        {"label": "Pitch = TAKT × pack", "icon": "count", "with": 0},
        {"label": "Kanban size", "icon": "label", "with": 1},
        {"label": "Prove the refill", "icon": "check", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Packs of 20: a 7-minute pitch", "icon": "box", "with": "example"},
            {"label": "A kit lasts 6 min; a refill takes 12", "icon": "clock", "tone": "bad", "with": "example"},
            {"label": "More kits, or a faster refill", "icon": "check", "tone": "good", "with": "example"}]}},
    "p12": {"type": "stat", "value": 3.5, "decimals": 1, "suffix": " days", "icon": "clock", "label": "of queue time today",
            "unit": "4,200 units waiting ÷ 1,200 a day", "with": 1,
            "then": {"type": "compare", "before": {"label": "Today", "value": 4200}, "after": {"label": "Future state", "value": 2100},
                     "unit": "units waiting across three buffers", "note": "Queue time cut by half (planned)", "with": 2}},
    "p13": {"type": "icons", "items": [
        {"label": "The whole flow", "icon": "sequence"}, {"label": "Lead time, WIP, delivery, FPY", "icon": "chartUp"},
        {"label": "Baseline, then weeks", "icon": "calendar"}, {"label": "Stock that just moved", "icon": "stack", "tone": "bad"}],
        "then": {"type": "stat", "value": 31, "prefix": "₹", "suffix": " lakh", "icon": "box", "label": "of inventory freed",
                 "unit": "Cash released once: not profit every year", "with": "example"}},
    "p14": {"type": "timeline", "items": [
        {"label": "Pick the family, map current", "sub": "Days 1–30", "icon": "search", "with": 1},
        {"label": "Design future, pilot pull", "sub": "31–60", "icon": "sequence", "with": 2},
        {"label": "Stabilize, audit, scale", "sub": "61–90", "icon": "chartUp", "with": 3}]},
    "p15": {"type": "icons", "items": [
        {"label": "Update when things change", "icon": "sequence", "tone": "good"},
        {"label": "Real flow, with operators", "icon": "person", "tone": "good"},
        {"label": "Cycle ≠ lead time", "icon": "cross", "tone": "bad"},
        {"label": "Capacity before cutting buffers", "icon": "warning", "tone": "bad"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "A buffer holds 2,400 units and demand is 1,200 a day. How many days of inventory is "
                    "that?",
        "options": ["Half a day", "2 days", "1,200 days"],
        "correct": 1,
        "explanation": "Inventory days = units waiting ÷ daily demand = 2,400 ÷ 1,200 = 2 days.",
        "q_script": "Jaribio fupi. Kinga ina vipande elfu mbili mia nne, na mahitaji ni elfu moja mia mbili "
                    "kwa siku. Ni siku ngapi za stoo? Chukua sekunde chache.",
        "a_script": "Siku mbili. Gawa vipande vinavyongoja kwa mahitaji ya siku. Kinga ina uzalishaji wa siku "
                    "mbili hasa.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "Rahul finds 2,000 boxes waiting at test. What should the team do FIRST?",
        "options": ["Buy another tester right away", "Confirm the cause: capacity, downtime, firmware or batch release",
                    "Cut the buffer in half to force flow"],
        "correct": 1,
        "explanation": "A map shows where to look, not why. Confirm the mechanism first; buying a tester or "
                       "cutting the buffer blindly may fix nothing, or starve the line.",
        "q_script": "Moja zaidi, kisa halisi. Rahul anakuta ving'amuzi elfu mbili vikisubiri jaribio. Timu "
                    "ifanye nini kwanza? Fikiria.",
        "a_script": "Thibitisha chanzo kwanza. Huenda ni uwezo, mikwamo, programu au makundi makubwa. Kununua "
                    "kipimaji au kupunguza kinga bila kujua huenda kusisaidie, au kuinyima laini vifaa.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
