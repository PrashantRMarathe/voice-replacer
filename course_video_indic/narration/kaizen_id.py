"""kaizen in Indonesian, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Indonesian neural female voice (id-ID-GadisNeural).

  bash tools/build_hindi.sh kaizen_id --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "kz_id"
NAME = "kaizen_id"
LANG = "id"
VOICE = "id-ID-GadisNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Indonesian script for the voice. Longest first.
SPOKEN = {
    "Low Cost Automation": "lou kost otomesyen",
    "Kaizen": "Kaizen",
    "Gemba": "Gemba",
    "Check": "cek",
    "Plan": "plen",
    "PDCA": "pe de ce a",
    "SDCA": "es de ce a",
    "ECRS": "e ce er es",
    "TAKT": "takt",
    "SOP": "es o pe",
    "Act": "ekt",
    "Do": "du",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Tiap monitor di lini Suresh dibalik dua kali. Telungkup, lalu telentang lagi. Tak ada "
    "yang tanya. Selalu begitu. Pernah lihat? Di pelajaran ini, Anda belajar Kaizen, "
    "perbaikan berkelanjutan. Anda lihat bagaimana perubahan kecil yang diuji, oleh orang "
    "yang bekerja, jadi hasil besar. Kita ikuti Suresh, pemimpin lini perakitan monitor."
)
OUTRO_SCRIPT = (
    "Jadi, tiga hal untuk diingat. Kaizen adalah kebiasaan harian, bukan acara sekali. Uji "
    "kecil, ukur jujur, dan pastikan tak ada yang memburuk. Dan standarkan tiap hasil, agar "
    "jadi titik awal berikutnya. Tugas Anda minggu ini. Tanya satu operator apa yang "
    "menyulitkan kerjanya, dan uji satu perbaikan kecil. Kerja bagus menyelesaikan pelajaran "
    "ini. Berikutnya, Low Cost Automation."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Kaizen Means",
        "points": [("Change for the better", "berubah jadi lebih baik"),
                   ("Many small, disciplined changes", "banyak perubahan kecil"),
                   ("Made by the people closest to the work", "Dibuat oleh orang")],
        "example": "Suresh's line: two flips of every monitor, every unit, every shift.",
        "example_cue": "Di lini Suresh",
        "script": "Kaizen, kata Jepang, berarti berubah jadi lebih baik. Di pabrik, artinya perbaikan terus "
                  "lewat banyak perubahan kecil. Dibuat oleh orang terdekat dengan pekerjaan, tiap hari. "
                  "Bukan satu proyek besar setahun sekali. Di lini Suresh, tiap monitor dibalik dua kali, "
                  "tiap shift. Ribuan angkatan berat seminggu. Jadi apa yang membuat perbaikan disebut "
                  "Kaizen?",
    },
    {
        "key": "p02", "num": 2, "title": "What Makes It Kaizen",
        "points": [("Continuous and people-driven", "Ia terus-menerus"),
                   ("Starts at the gemba", "Ia mulai di Gemba"),
                   ("Low cost first, backed by data", "Ia coba ide murah"),
                   ("Ends in a new standard", "Dan ia berakhir")],
        "example": "Each improved standard is the baseline for the next Kaizen.",
        "example_cue": "Lalu siklus",
        "script": "Ada pembedanya. Ia terus-menerus, dan digerakkan orang, bukan hanya insinyur. Ia mulai "
                  "di Gemba, dari yang Anda lihat. Ia coba ide murah dulu, dan cek hasilnya dengan data. "
                  "Dan ia berakhir jadi standar baru, cara terbaik yang Anda tahu hari ini. Lalu siklus "
                  "mulai lagi, dari titik awal baru. Pola pikir apa yang dibutuhkan?",
    },
    {
        "key": "p03", "num": 3, "title": "The Kaizen Mindset",
        "points": [("Every process can improve", "Tiap proses bisa"),
                   ("Problems are for learning, not blame", "Masalah adalah"),
                   ("Creativity before capital", "kreativitas sebelum modal")],
        "example": "“We've always flipped it” is exactly the sentence Kaizen questions.",
        "example_cue": "Kita selalu",
        "script": "Mulai dari keyakinan. Tiap proses bisa membaik, bahkan yang bagus. Masalah adalah "
                  "kesempatan belajar, bukan untuk menyalahkan. Lihat langsung sebelum putuskan. Dan pakai "
                  "kreativitas sebelum modal. Tanda selotip sering kalahkan mesin baru. Kita selalu begini "
                  "adalah kalimat yang dipertanyakan Kaizen. Kapan terakhir Anda dengar?",
    },
    {
        "key": "p04", "num": 4, "title": "Types of Kaizen",
        "points": [("Daily Kaizen: minutes to days", "Daily Kaizen"),
                   ("Point Kaizen: one specific loss", "Point Kaizen"),
                   ("Kaizen event: three to five days", "A Kaizen event"),
                   ("System Kaizen: end-to-end flow", "System Kaizen")],
        "example": "The double flip: a point Kaizen, owned by Suresh's own team.",
        "example_cue": "Balik ganda tadi",
        "script": "Kaizen ada beberapa ukuran. Daily Kaizen kecil dan lokal, seperti mendekatkan alat. "
                  "Point Kaizen menyasar satu kerugian, dalam jam atau hari. A Kaizen event menyatukan tim "
                  "lintas fungsi tiga sampai lima hari. System Kaizen membenahi aliran antar departemen, "
                  "berminggu-minggu. Balik ganda tadi point Kaizen, milik tim Suresh. Mana untuk masalah "
                  "terbesar Anda?",
    },
    {
        "key": "p05", "num": 5, "title": "Kaizen Runs on PDCA",
        "points": [("Plan: observe, define, find the cause", "Plan berarti"),
                   ("Do: a small, safe trial", "Do berarti"),
                   ("Check: compare with the baseline", "Check berarti"),
                   ("Act: standardize, or learn and repeat", "Act berarti")],
        "example": "SDCA holds the standard. PDCA improves it.",
        "example_cue": "Kembarannya",
        "script": "Tiap Kaizen mengikuti PDCA. Plan berarti amati, tentukan gap, dan cari penyebab. Do "
                  "berarti uji coba kecil dan aman. Check berarti bandingkan hasil dengan baseline dan "
                  "target. Act berarti standarkan, atau belajar dan coba lagi. Kembarannya SDCA, yang "
                  "menjaga standar. Tim kuat beralih antara keduanya. Tanpa PDCA, ide hanya perubahan tak "
                  "teruji. Mulai di mana?",
    },
    {
        "key": "p06", "num": 6, "title": "See It at the Gemba",
        "points": [("Watch the work as it really is", "Amati kerja"),
                   ("Count walking, reaching, flipping", "Hitung berjalan"),
                   ("Ask what makes the job hard", "Tanya operator")],
        "example": "Flip face down to fit the stand, flip face up to test. Two lifts of a 6 kg monitor.",
        "example_cue": "Tim Suresh langsung",
        "script": "Di Gemba, tentu saja. Amati kerja apa adanya, bukan menurut SOP. Hitung berjalan, "
                  "menjangkau, mencari, dan mengangkat. Tanya operator apa yang menyulitkan kerja mereka. "
                  "Tim Suresh langsung melihatnya. Tiap monitor ditelungkupkan untuk pasang dudukan, lalu "
                  "dibalik lagi untuk tes. Dua angkatan monitor enam kilo, setiap kali. Apa yang Anda "
                  "catat?",
    },
    {
        "key": "p07", "num": 7, "title": "Define the Problem",
        "points": [("Symptom, then the facts", "Mulai dari gejala"),
                   ("Measure the loss", "Ukur kerugiannya"),
                   ("A target with a deadline", "Tetapkan target")],
        "example": "Cycle 38 s vs 35 s TAKT. 2 flips per unit. 15 panel scratches per 1,000.",
        "example_cue": "Fakta Suresh",
        "script": "Mulai dari gejala. Lini meleset dari target per jam. Lalu kumpulkan fakta. Ukur "
                  "kerugiannya, pisahkan fakta dari opini. Fakta Suresh jelas. Cycle time tiga puluh "
                  "delapan detik, sementara TAKT tiga puluh lima. Tiap balikan berisiko gores, dan lima "
                  "belas dari seribu panel tergores. Tetapkan target dengan tenggat, tanpa solusi. Apa "
                  "target Anda?",
    },
    {
        "key": "p08", "num": 8, "title": "Generate Ideas",
        "points": [("Ask the operators first", "Tanya operator"),
                   ("Use ECRS", "Pakai ECRS"),
                   ("Look at other lines", "Lihat lini lain")],
        "example": "Leela, an operator: “Why not fit the stand while the monitor's still in its tray?”",
        "example_cue": "Leela, operator",
        "script": "Sekarang cari ide, sebanyak mungkin. Tanya operator dulu. Apa yang menyulitkan kerja "
                  "ini? Apa yang bisa hapus satu langkah? Pakai ECRS, hilangkan, gabungkan, atur ulang, "
                  "sederhanakan. Lihat lini lain, juga industri lain. Leela, operator shift malam, punya "
                  "ide terbaik. Kenapa tidak pasang dudukan selagi monitor masih telungkup di baki? Kenapa "
                  "tak ada yang tanya dia?",
    },
    {
        "key": "p09", "num": 9, "title": "Choose the Idea",
        "points": [("Safety and quality are gates", "Keselamatan dan kualitas"),
                   ("Score impact, ease, cost, speed", "Lalu nilai"),
                   ("It must fix a verified cause", "Ide harus")],
        "example": "Leela's idea: high on impact, ease and cost. It won.",
        "example_cue": "Ide Leela",
        "script": "Pilih dengan kartu skor sederhana. Keselamatan dan kualitas adalah gerbang. Gagal, ide "
                  "gugur, berapa pun skornya. Lalu nilai dampak, kemudahan, biaya, dan kecepatan, dengan "
                  "bobot sepakat. Ide harus menjawab penyebab yang terbukti. Mudah diikuti semua. Ide Leela "
                  "unggul di dampak, kemudahan, dan biaya. Menang mudah. Bagaimana mengujinya?",
    },
    {
        "key": "p10", "num": 10, "title": "Trial It Small",
        "points": [("A hypothesis and a scope", "Tulis hipotesis"),
                   ("Same measures as the baseline", "Ukur dengan cara yang sama"),
                   ("Watch the people, not just the numbers", "Amati operator")],
        "example": "One station, one shift: re-sequenced steps and a foam pad in the tray. Cost: almost "
                   "nothing.",
        "example_cue": "Uji coba Suresh",
        "script": "Kecil dan aman, dulu. Tulis hipotesis. Jika dudukan dipasang di baki, kedua balikan "
                  "hilang. Tetapkan cakupan, satu stasiun dan satu shift. Ukur dengan cara yang sama "
                  "seperti baseline. Amati operator, bukan hanya angka. Uji coba Suresh di satu stasiun, "
                  "satu shift. Urutan kerja diubah dan bantalan busa di baki. Biayanya nyaris nol. Apa yang "
                  "terjadi?",
    },
    {
        "key": "p11", "num": 11, "title": "Check the Results",
        "points": [("Cycle time: 38 s down to 33 s", "Cycle time turun"),
                   ("Flips per unit: 2 down to 0", "Kedua balikan"),
                   ("Scratches: 15 down to 3 per 1,000", "Goresan turun"),
                   ("Nothing else got worse", "tak ada yang memburuk")],
        "example": "Balanced rule: the target improves, and safety, quality and delivery don't suffer.",
        "example_cue": "Itulah aturan seimbang",
        "script": "Cycle time turun jadi tiga puluh tiga detik, kini di dalam TAKT. Kedua balikan hilang. "
                  "Goresan turun dari lima belas ke tiga per seribu. Tim memastikan tak ada yang memburuk. "
                  "Hasil tes, keselamatan, dan stasiun berikut aman. Siang itu, punggung operator terasa "
                  "lega. Itulah aturan seimbang. Memperbaiki satu angka tapi merusak yang lain bukan "
                  "Kaizen. Tapi bagaimana agar bertahan?",
    },
    {
        "key": "p12", "num": 12, "title": "Measure Honestly",
        "points": [("Same definitions, before and after", "Pakai definisi yang sama"),
                   ("Count good output, not gross", "Hitung output baik"),
                   ("Check again at 30, 60, 90 days", "cek lagi")],
        "example": "Day 30: still 33 s. Day 90: still 33 s, and 3 scratches per 1,000.",
        "example_cue": "Suresh cek",
        "script": "Ukur jujur. Pakai definisi yang sama sebelum dan sesudah. Hitung output baik, bukan "
                  "kotor. Tunjukkan perubahan nyata, bukan persen. Pastikan bukan hal lain penyebabnya, "
                  "seperti model lebih mudah. Lalu cek lagi hari tiga puluh, enam puluh, sembilan puluh. "
                  "Suresh cek di hari tiga puluh dan sembilan puluh. Tetap tiga puluh tiga detik. Apa "
                  "pengikatnya?",
    },
    {
        "key": "p13", "num": 13, "title": "Standardize the Gain",
        "points": [("Update the SOP and standard work", "Perbarui SOP"),
                   ("Train everyone, remove the old way", "Latih tiap operator"),
                   ("Name an owner and audit it", "Tunjuk pemilik")],
        "example": "The old flip instructions were removed from every station the same week.",
        "example_cue": "Suresh mencabut",
        "script": "Kaizen belum selesai sampai jadi standar. Perbarui SOP dan kerja standar. Latih tiap "
                  "operator, dan pastikan mereka paham. Hapus cara lama, agar tak ada yang kembali. Tunjuk "
                  "pemilik, dan audit. Suresh mencabut instruksi balik lama dari tiap stasiun, minggu itu "
                  "juga. Cara baru jadi baseline. Dan baseline adalah awal Kaizen berikutnya. Bagaimana "
                  "agar ide terus mengalir?",
    },
    {
        "key": "p14", "num": 14, "title": "Make It a Habit",
        "points": [("A visible idea board", "Papan ide yang terlihat"),
                   ("Quick replies to every idea", "Balas tiap ide"),
                   ("Recognize the people", "Hargai")],
        "example": "Suresh's team: 40 ideas in 3 months, 27 tested, 19 standardized.",
        "example_cue": "Dalam tiga bulan",
        "script": "Jadikan Kaizen kebiasaan harian. Papan ide yang terlihat menunjukkan ide orang berarti. "
                  "Balas tiap ide dalam seminggu, walau jawabnya tidak. Hargai orangnya, bukan cuma "
                  "hematnya. Tinjau alurnya tiap minggu. Dalam tiga bulan, tim Suresh mencatat empat puluh "
                  "ide. Diuji dua puluh tujuh, distandarkan sembilan belas. Bagaimana di lini Anda?",
    },
    {
        "key": "p15", "num": 15, "title": "Start Tomorrow",
        "points": [("Pick one recurring pain", "Pilih satu masalah berulang"),
                   ("Watch ten cycles, talk to the team", "Amati sepuluh siklus"),
                   ("Test the smallest safe fix", "uji perbaikan aman terkecil")],
        "example": "Kaizen = small improvements × disciplined repetition × ownership.",
        "example_cue": "Perbaikan kecil",
        "script": "Begini mulai besok. Pilih satu masalah berulang di lini Anda. Amati sepuluh siklus, dan "
                  "ukur kerugiannya. Bicara dengan orang yang bekerja, dan tetapkan satu target terukur. "
                  "Lalu uji perbaikan aman terkecil. Jika berhasil, standarkan. Perbaikan kecil, diulang "
                  "dengan disiplin, oleh pemiliknya. Begitulah lini biasa jadi hebat. Siapa yang Anda tanya "
                  "pertama?",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Change for the better", "icon": "chartUp", "with": 0},
        {"label": "Small steps", "icon": "sequence", "with": 1},
        {"label": "By the team", "icon": "person", "tone": "good", "with": 2}],
        "then": {"type": "stat", "value": 2, "icon": "weight", "label": "flips of every monitor",
                 "unit": "every unit, every shift", "with": "example"}},
    "p02": {"type": "icons", "items": [
        {"label": "Continuous", "icon": "sequence", "with": 0},
        {"label": "Gemba-based", "icon": "walk", "with": 1},
        {"label": "Low cost, data", "icon": "scale", "with": 2},
        {"label": "New standard", "icon": "clipboard", "tone": "good", "with": 3}]},
    "p03": {"type": "versus", "items": [
        {"label": "“We've always done it”", "sub": "Accept the loss", "icon": "cross", "tone": "bad", "with": "example"},
        {"label": "“Every process can improve”", "sub": "Kaizen", "icon": "check", "tone": "good", "with": 0}]},
    "p04": {"type": "ladder", "top": "BIGGEST", "bottom": "SMALLEST", "items": [
        {"label": "System Kaizen", "sub": "Weeks", "icon": "stack", "with": 3},
        {"label": "Kaizen event", "sub": "3–5 days", "icon": "calendar", "with": 2},
        {"label": "Point Kaizen", "sub": "Hours to days", "icon": "pin", "with": 1},
        {"label": "Daily Kaizen", "sub": "Minutes", "icon": "hand", "with": 0}]},
    "p05": {"type": "flow", "items": [
        {"label": "Plan", "icon": "clipboard", "with": 0},
        {"label": "Do", "icon": "wrench", "with": 1},
        {"label": "Check", "icon": "search", "with": 2},
        {"label": "Act", "icon": "check", "tone": "good", "with": 3}]},
    "p06": {"type": "flow", "items": [
        {"label": "Face down: fit stand", "icon": "weight", "tone": "bad", "with": "example"},
        {"label": "Face up: test", "icon": "weight", "tone": "bad", "with": "example"},
        {"label": "Two 6 kg lifts", "icon": "warning", "tone": "bad", "with": "example"}]},
    "p07": {"type": "bars", "label": "TAKT", "value": 35, "suffix": " s", "with": "example", "items": [
        {"label": "Cycle time", "value": 38, "tone": "bad", "with": "example"}]},
    "p08": {"type": "icons", "items": [
        {"label": "Ask operators", "icon": "person", "with": 0},
        {"label": "ECRS", "icon": "key", "with": 1},
        {"label": "Other lines", "icon": "search", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Flip twice", "sub": "Today", "icon": "weight", "tone": "bad", "with": "example"},
            {"label": "Fit stand in the tray", "sub": "Leela's idea", "icon": "check", "tone": "good", "with": "example"}]}},
    "p09": {"type": "icons", "with": "example", "items": [
        {"label": "Robot arm", "sub": "Score 2.4", "icon": "gear", "with": "example"},
        {"label": "Lifting aid", "sub": "Score 3.6", "icon": "weight", "with": "example"},
        {"label": "Leela's idea", "sub": "Score 4.7 of 5", "icon": "check", "tone": "good", "with": "example"}]},
    "p10": {"type": "doc", "items": [
        {"label": "Hypothesis: both flips disappear", "icon": "key", "with": 0},
        {"label": "Scope: one station, one shift", "icon": "pin", "with": 0},
        {"label": "Same measures as baseline", "icon": "scale", "with": 1},
        {"label": "Foam pad + new sequence", "icon": "shape", "with": "example"}]},
    "p11": {"type": "compare", "before": {"label": "Before", "value": 15}, "after": {"label": "Trial", "value": 3},
            "unit": "panel scratches per 1,000 monitors", "note": "Cycle 38 s → 33 s · flips 2 → 0", "with": 2},
    "p12": {"type": "timeline", "items": [
        {"label": "Baseline", "sub": "Before", "icon": "clipboard", "with": 0},
        {"label": "Still 33 s", "sub": "Day 30", "icon": "check", "with": "example"},
        {"label": "Still 33 s", "sub": "Day 90", "icon": "check", "tone": "good", "with": "example"}]},
    "p13": {"type": "flow", "items": [
        {"label": "Update SOP", "icon": "clipboard", "with": 0},
        {"label": "Train, remove old way", "icon": "person", "with": 1},
        {"label": "Owner and audit", "icon": "search", "tone": "good", "with": 2}]},
    "p14": {"type": "bars", "label": "", "note": "Suresh's team, first three months", "with": "example", "items": [
        {"label": "Ideas", "value": 40, "with": "example"},
        {"label": "Tested", "value": 27, "with": "example"},
        {"label": "Standardized", "value": 19, "tone": "good", "with": "example"}]},
    "p15": {"type": "steps", "items": [
        {"label": "One recurring pain", "with": 0},
        {"label": "Ten cycles, talk to the team", "with": 1},
        {"label": "Smallest safe fix", "with": 2},
        {"label": "Standardize", "with": "example"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "Which is the best Kaizen problem statement?",
        "options": ["“We need a robot arm on the monitor line”",
                    "“Cycle time is 38 s vs a 35 s TAKT, with 2 flips per unit; reach 35 s in 4 weeks”",
                    "“Operators are too slow”"],
        "correct": 1,
        "explanation": "A good statement has the measured gap, the observed loss and a target with a deadline, "
                       "without naming a solution or blaming people.",
        "q_script": "Cek cepat. Mana pernyataan masalah Kaizen yang terbaik? Pikirkan sejenak.",
        "a_script": "Yang kedua. Ada gap terukur, kerugian teramati, dan target dengan tenggat. Yang lain "
                    "berupa solusi dan menyalahkan.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "A trial cuts cycle time by 4 seconds, but operators report shoulder strain. What now?",
        "options": ["Standardize it: the target improved",
                    "Treat it as not yet successful: adapt the method and re-test",
                    "Rotate operators every hour and keep it"],
        "correct": 1,
        "explanation": "The balanced rule: a Kaizen succeeds only if safety, quality and people don't suffer. "
                       "Strain means the method needs changing before it becomes the standard.",
        "q_script": "Satu lagi, skenario. Uji coba memangkas cycle time empat detik. Tapi operator mengeluh "
                    "bahu tegang. Apa yang harus dilakukan tim? Pikirkan.",
        "a_script": "Belum berhasil. Sesuaikan caranya dan uji lagi. Kaizen hanya sah jika keselamatan dan "
                    "orang tak membayar hasilnya.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
