"""cycle_time_study in Indonesian, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Indonesian neural female voice (id-ID-GadisNeural).

  bash tools/build_hindi.sh cycle_time_study_id --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "ct_id"
NAME = "cycle_time_study_id"
LANG = "id"
VOICE = "id-ID-GadisNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Indonesian script for the voice. Longest first.
SPOKEN = {
    "Cycle Time Study": "saikel taim stadi",
    "Design Thinking": "disain tingking",
    "Gemba": "Gemba",
    "TAKT": "takt",
    "ECRS": "e ce er es",
    "UPH": "u pe ha",
    "FPY": "ef pe ye",
    "SOP": "es o pe",
    "ESD": "e es de",
    "A": "a",
    "C": "ce",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Laporan: tiap stasiun lebih cepat dari dua puluh empat detik. Tapi lini monitor meleset "
    "dari target per jam, shift demi shift. Jadi angka siapa yang salah? Pernah mengalaminya? "
    "Di pelajaran ini, Anda belajar Cycle Time Study. Anda akan tahu cara mengukur stasiun "
    "dengan benar, menemukan bottleneck sebenarnya, dan memperbaikinya tanpa memaksa orang "
    "lebih cepat. Ikuti Imran, process engineer lini perakitan monitor."
)
OUTRO_SCRIPT = (
    "Jadi, tiga hal untuk diingat. Tentukan batas dulu, atau angka Anda tak bisa "
    "dibandingkan. Lihat rentangnya, bukan hanya rata-rata. Dan perbaiki metode di "
    "bottleneck, jangan dengan melewatkan cek mutu. Tugas Anda minggu ini: ukur sepuluh "
    "siklus di satu stasiun, dan bandingkan yang terlama dengan TAKT. Kerja bagus, pelajaran "
    "selesai. Berikutnya, Anda akan belajar Design Thinking."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Cycle Time Is",
        "points": [("Time between completed units", "waktu antara"),
                   ("At a defined boundary", "pada batas yang Anda tentukan"),
                   ("Under stated conditions", "dalam kondisi yang Anda sebutkan")],
        "example": "The report said station C took 21 seconds. Imran's stopwatch said 28.",
        "example_cue": "Laporan menyebut",
        "script": "Mulai dari definisi yang jelas. Cycle time adalah waktu antara satu unit selesai dan "
                  "unit berikutnya. Diukur pada batas yang Anda tentukan, dalam kondisi yang Anda sebutkan. "
                  "Mudah, kan? Ternyata tidak. Laporan menyebut stasiun uji layar butuh dua puluh satu "
                  "detik. Imran berdiri dengan stopwatch, dan mengukur dua puluh delapan. Kedua angka itu "
                  "jujur. Jadi bagaimana keduanya bisa benar?",
    },
    {
        "key": "p02", "num": 2, "title": "Boundaries Matter",
        "points": [("Manual time: hands-on work", "Waktu manual adalah"),
                   ("Machine time: test, dispense, cure", "Waktu mesin"),
                   ("Station cycle: the real repeat interval", "Siklus stasiun"),
                   ("Same boundary, or no comparison", "Jika dua tim")],
        "example": "21 seconds came from old standard times. 28 seconds was the real unit-to-unit interval.",
        "example_cue": "Laporan memakai",
        "script": "Yang diukur berbeda. Waktu manual adalah kerja tangan, seperti mengencangkan dan "
                  "menyambung. Waktu mesin berjalan otomatis, seperti uji atau curing. Siklus stasiun "
                  "adalah interval ulang yang nyata, termasuk tumpang tindih. Tak bisa dijumlahkan. Laporan "
                  "memakai waktu standar lama, tanpa pengulangan atau menunggu. Imran mengukur dari monitor "
                  "jadi ke berikutnya. Jika dua tim memakai batas berbeda, angkanya tak bisa dibandingkan. "
                  "Jadi angka mana yang penting bagi pelanggan Anda?",
    },
    {
        "key": "p03", "num": 3, "title": "Cycle Time vs TAKT, Lead Time, UPH",
        "points": [("Cycle time: how often you finish one", "Cycle time bertanya"),
                   ("TAKT: the pace demand needs", "TAKT bertanya"),
                   ("Lead time: order to finish, with waiting", "Lead time adalah"),
                   ("UPH: good units per hour", "UPH menghitung")],
        "example": "Imran's line: TAKT 24 seconds, so it needs 150 monitors an hour.",
        "example_cue": "Di lini Imran",
        "script": "Empat ukuran mirip, tapi menjawab pertanyaan berbeda. Cycle time bertanya, seberapa "
                  "sering satu selesai? TAKT bertanya, laju apa yang dibutuhkan permintaan? Lead time "
                  "adalah seluruh perjalanan, dari pesanan sampai selesai, termasuk menunggu. Bisa "
                  "berhari-hari walau siklus hanya detik. UPH menghitung unit bagus per jam. Di lini Imran, "
                  "TAKT dua puluh empat detik. Itu seratus lima puluh monitor per jam. Mana yang Anda "
                  "pantau?",
    },
    {
        "key": "p04", "num": 4, "title": "Comparing With TAKT",
        "points": [("Above TAKT: a capacity shortfall", "Jika cycle time di atas"),
                   ("Equal to TAKT: no headroom", "Jika sama"),
                   ("Below TAKT: headroom, don't overproduce", "Jika di bawah")],
        "example": "Station C at 28 seconds sits 4 seconds above a 24-second TAKT.",
        "example_cue": "Stasiun uji layar Imran",
        "script": "Sekarang bandingkan siklus Anda dengan TAKT. Jika cycle time di atas TAKT, stasiun itu "
                  "tak bisa mengejar. Kapasitasnya kurang. Jika sama, tak ada ruang untuk gangguan atau "
                  "downtime. Jika di bawah, Anda punya cadangan. Tapi jangan dipakai untuk produksi "
                  "berlebih. Stasiun uji layar Imran dua puluh delapan detik. Itu empat detik di atas TAKT, "
                  "setiap siklus. Jadi bagaimana menjalankan studi yang bisa dipercaya?",
    },
    {
        "key": "p05", "num": 5, "title": "Preparing the Study",
        "points": [("A clear purpose and station", "Pilih stasiunnya"),
                   ("Record the conditions", "Catat kondisinya"),
                   ("Normal cycles only, delays logged", "Pisahkan startup"),
                   ("Explain it to the operator", "Dan beri tahu operator")],
        "example": "Imran's goal: measure station C's repeat interval to check capacity against TAKT.",
        "example_cue": "Tujuan Imran",
        "script": "Studi yang baik dimulai dengan tujuan. Pilih stasiunnya, mungkin dugaan bottleneck, atau "
                  "yang sangat bervariasi. Catat kondisinya. Yaitu model, operator, shift, dan alatnya. "
                  "Pisahkan startup, changeover, dan rework dari siklus normal. Dan beri tahu operator "
                  "kenapa Anda di sana. Anda mempelajari proses, bukan menilai mereka. Tujuan Imran satu "
                  "kalimat. Cek stasiun C terhadap TAKT. Siap memecah pekerjaannya?",
    },
    {
        "key": "p06", "num": 6, "title": "Breaking Down the Elements",
        "points": [("Split work into visible elements", "Pecah pekerjaan"),
                   ("Clear start and finish for each", "Tiap elemen butuh"),
                   ("Waiting recorded separately", "Catat waktu tunggu terpisah"),
                   ("Never cut quality or safety checks", "Jangan pernah hapus")],
        "example": "Station C: load 4 s, scan label 3 s, display test 13 s, serial label 4 s, unload 3 s, "
                   "waiting 1 s.",
        "example_cue": "Imran memecah stasiun C",
        "script": "Pecah pekerjaan jadi elemen kecil yang terlihat. Tiap elemen butuh awal dan akhir yang "
                  "jelas, agar tak ada yang terhitung dua kali. Catat waktu tunggu terpisah dari waktu "
                  "sentuh. Golongkan tiap langkah: nilai tambah, perlu, atau murni pemborosan. Jangan "
                  "pernah hapus cek mutu atau keselamatan yang wajib. Imran memecah stasiun C jadi enam "
                  "bagian. Muat, pindai label, uji layar, label seri, bongkar, dan sedikit menunggu. Anda "
                  "lihat mana dulu?",
    },
    {
        "key": "p07", "num": 7, "title": "The Stopwatch Sheet",
        "points": [("Time repeated cycles, not one", "Ukur banyak siklus"),
                   ("Average: 28 s. Range: 26 to 32 s", "Rata-ratanya"),
                   ("Log every abnormal cycle", "Catat tiap siklus abnormal")],
        "example": "The longest cycle: 32 seconds, when the label scan failed twice.",
        "example_cue": "Siklus terlama",
        "script": "Jangan percaya satu siklus bagus. Ukur banyak siklus berturut-turut. Imran mengukur "
                  "sepuluh. Rata-ratanya dua puluh delapan detik. Tapi rentangnya dari dua puluh enam "
                  "sampai tiga puluh dua. Catat tiap siklus abnormal, dengan alasannya, bukan cuma "
                  "angkanya. Siklus terlama terjadi saat pindai label gagal dua kali. Rata-rata "
                  "menyembunyikannya. Apa yang disembunyikan siklus terlama Anda?",
    },
    {
        "key": "p08", "num": 8, "title": "Calculating Capacity",
        "points": [("Hourly output = 3,600 ÷ cycle time", "Output per jam adalah"),
                   ("Station C: about 129 an hour", "Pada dua puluh delapan detik"),
                   ("Stations needed = work content ÷ TAKT", "Untuk tahu berapa")],
        "example": "Demand needs 150 an hour. Station C makes about 129. That's the gap.",
        "example_cue": "Permintaan butuh",
        "script": "Ubah waktu jadi kapasitas. Output per jam adalah detik dalam satu jam, dibagi cycle "
                  "time. Pada dua puluh delapan detik, stasiun C membuat kira-kira seratus dua puluh "
                  "sembilan monitor per jam. Permintaan butuh seratus lima puluh. Itulah gap-nya. Untuk "
                  "tahu berapa stasiun perlu, bagi total isi kerja dengan TAKT, lalu bulatkan ke atas. "
                  "Sebutkan tiap asumsi. Rencana Anda pakai waktu bersih, setelah istirahat?",
    },
    {
        "key": "p09", "num": 9, "title": "Variation Matters",
        "points": [("Averages hide long cycles", "Rata-rata menyembunyikan"),
                   ("Plot cycles in time order", "plot siklus Anda"),
                   ("Never delete long cycles to look good", "Jangan hapus"),
                   ("Report spread and % over TAKT", "Laporkan waktu tipikal")],
        "example": "Station C: 3 of 10 cycles ran 30 seconds or more.",
        "example_cue": "Di stasiun C",
        "script": "Ini jebakannya. Dua stasiun bisa sama rata-ratanya, tapi sangat beda perilakunya. "
                  "Rata-rata menyembunyikan siklus panjang yang membentuk antrean. Jadi plot siklus Anda "
                  "menurut urutan waktu. Pisahkan per model dan shift sebelum digabung. Jangan hapus siklus "
                  "panjang demi rata-rata. Selidiki. Laporkan waktu tipikal, rentang, dan seberapa sering "
                  "melewati TAKT. Di stasiun C, tiga dari sepuluh siklus tiga puluh detik atau lebih. "
                  "Pernah mengalaminya?",
    },
    {
        "key": "p10", "num": 10, "title": "Finding the Bottleneck",
        "points": [("The slowest station sets the pace", "Stasiun paling lambat"),
                   ("Look for queues before, idle after", "Cari antrean"),
                   ("Fix the constraint first", "Perbaiki kendala dulu")],
        "example": "Stations A 19 s, B 22 s, C 28 s, D 21 s. Station C caps the line.",
        "example_cue": "Imran mengukur keempat",
        "script": "Stasiun mana yang membatasi lini Anda? Stasiun paling lambat biasanya menentukan laju. "
                  "Cari antrean yang menumpuk di depannya, dan orang yang menunggu setelahnya. Imran "
                  "mengukur keempat stasiun. Dudukan dan penutup, pasang board, uji layar, dan pengemasan. "
                  "Hanya uji layar yang di atas TAKT. Perbaiki kendala dulu. Mempercepat stasiun lain hanya "
                  "menumpuk stok antara. Jadi kenapa stasiun C lambat?",
    },
    {
        "key": "p11", "num": 11, "title": "Why Is It Slow?",
        "points": [("Go and see: the real station", "Imran pergi ke Gemba"),
                   ("Method, design, machine or waiting?", "Stasiun lambat bisa"),
                   ("Check retries, alarms and timestamps", "Ia memeriksa")],
        "example": "Label scan retries, and a serial label applied at the test station itself.",
        "example_cue": "Ia menemukan dua hal",
        "script": "Imran pergi ke Gemba, dan mengamati stasiun nyata. Stasiun lambat bisa karena masalah "
                  "metode, desain, mesin lambat, atau sekadar menunggu. Masing-masing butuh solusi berbeda. "
                  "Ia memeriksa pengulangan pindai, kode alarm, dan cap waktu uji. Ia menemukan dua hal. "
                  "Label terpasang miring, jadi pemindai sering gagal. Dan operator juga menempel label "
                  "seri, di situ, di dalam siklus. Apa yang akan Anda coba?",
    },
    {
        "key": "p12", "num": 12, "title": "Improve the Method",
        "points": [("Eliminate, Combine, Rearrange, Simplify", "Ingat ECRS"),
                   ("Simple, low-cost fixes first", "Lalu cari"),
                   ("Never skip tests to save time", "Tapi jangan memangkas siklus")],
        "example": "A label guide straightens every label. The scanner reads first time.",
        "example_cue": "Imran menambah",
        "script": "Perbaiki metode sebelum meminta siapa pun lebih cepat. Ingat ECRS. Hilangkan, gabungkan, "
                  "atur ulang, dan sederhanakan. Lalu cari solusi sederhana dan murah, seperti pemandu, "
                  "feeder, dan cek barcode. Tapi jangan memangkas siklus dengan melewatkan uji, cek torsi, "
                  "atau kontrol ESD. Itu bukan perbaikan. Imran menambah pemandu label. Kini tiap label "
                  "lurus, dan pemindai langsung membacanya. Bagaimana dengan label seri?",
    },
    {
        "key": "p13", "num": 13, "title": "Rebalancing the Line",
        "points": [("Move work to stations with spare time", "Pindahkan kerja ke"),
                   ("Keep sequence, skills and checks", "Cek urutan"),
                   ("No new walking or ergonomic risk", "Dan pastikan")],
        "example": "Serial label moved to station A: A 23 s, C 23 s. Every station now sits below TAKT.",
        "example_cue": "Imran memindahkan label seri",
        "script": "Berikutnya, seimbangkan ulang lini. Pindahkan kerja ke stasiun yang longgar, tapi hanya "
                  "jika aman. Cek urutan, alat, keterampilan, dan pemeriksaan di stasiun baru. Dan pastikan "
                  "tak menambah jalan kaki, beban, atau risiko cacat. Imran memindahkan label seri ke "
                  "stasiun A. Stasiun A jadi dua puluh tiga detik. Stasiun C turun ke dua puluh tiga. Kini "
                  "semua stasiun di bawah TAKT. Apakah ceritanya selesai?",
    },
    {
        "key": "p14", "num": 14, "title": "Prove It, Then Standardize",
        "points": [("Trial across shifts and models", "Uji coba"),
                   ("Compare spread, FPY and output", "Bandingkan rentang"),
                   ("Update standard work and train", "perbarui standard work"),
                   ("Escalate drift fast", "Pasang pemicu")],
        "example": "Trigger: 3 cycles in a row over TAKT means the team leader checks the station.",
        "example_cue": "Pemicu Imran",
        "script": "Belum. Pagi yang cepat tak membuktikan apa-apa. Uji coba lintas shift dan model. "
                  "Bandingkan rentang, first pass yield, dan output, bukan hanya rata-rata. Jika mutu "
                  "terjaga, perbarui standard work dan latih tiap shift. Pasang pemicu, agar penyimpangan "
                  "cepat ketahuan. Pemicu Imran sederhana. Tiga siklus berturut-turut di atas TAKT, dan "
                  "team leader memeriksa stasiun. Siapa pemeriksa Anda?",
    },
    {
        "key": "p15", "num": 15, "title": "Your 30-Day Plan",
        "points": [("Week 1: define and baseline", "Di minggu pertama"),
                   ("Week 2: find the bottleneck", "Di minggu kedua"),
                   ("Week 3: trial one countermeasure", "Di minggu ketiga"),
                   ("Week 4: verify, standardize, train", "Di minggu keempat")],
        "example": "Imran's line now meets 150 monitors an hour, with first pass yield unchanged.",
        "example_cue": "Lini Imran kini",
        "script": "Giliran Anda. Ini rencana tiga puluh hari. Di minggu pertama, tentukan batas satu "
                  "stasiun, dan ukur minimal sepuluh siklus. Di minggu kedua, temukan bottleneck dan "
                  "penyebabnya. Di minggu ketiga, uji satu penanggulangan. Di minggu keempat, verifikasi, "
                  "perbarui SOP, dan latih. Lini Imran kini capai seratus lima puluh per jam, dan first "
                  "pass yield tak berubah. Stasiun mana yang Anda ukur dulu?",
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
        "q_script": "Cek cepat. Cycle time sebuah stasiun tiga puluh detik. Berapa output teoretisnya per "
                    "jam? Pikirkan sebentar.",
        "a_script": "Seratus dua puluh. Bagi detik dalam satu jam dengan cycle time, dan ingat, itu sebelum "
                    "ada kerugian.",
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
        "q_script": "Satu lagi, skenario. Setelah perubahan, sebuah stasiun enam detik lebih cepat. Tapi "
                    "first pass yield turun. Apa yang harus dilakukan tim? Coba pikirkan.",
        "a_script": "Tahan perubahannya, dan cari tahu kenapa mutu turun. Siklus lebih cepat yang menambah "
                    "cacat bukan perbaikan sama sekali.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
