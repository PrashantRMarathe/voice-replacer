"""uniform_production in Indonesian, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Indonesian neural female voice (id-ID-GadisNeural).

  bash tools/build_hindi.sh uniform_production_id --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "up_id"
NAME = "uniform_production_id"
LANG = "id"
VOICE = "id-ID-GadisNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Indonesian script for the voice. Longest first.
SPOKEN = {
    "Heijunka": "Heijunka",
    "Kanban": "Kanban",
    "Mura": "Mura",
    "Muri": "Muri",
    "Muda": "Muda",
    "TAKT": "takt",
    "EPEI": "e pe e i",
    "SMED": "esmed",
    "WIP": "we i pe",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Senin, tiga ribu ponsel. Selasa, hampir kosong. Rabu, meja tes kewalahan dan biaya "
    "lembur naik. Akrab, kan? Di sini, Anda belajar produksi merata. Anda akan lihat cara "
    "meratakan volume dan campuran, agar lini jalan dengan laju stabil yang sanggup dijaga. "
    "Kita ikuti Kavya, perencana produksi di pabrik elektronik, saat ia menenangkan jadwal "
    "yang naik turun."
)
OUTRO_SCRIPT = (
    "Jadi, ingat tiga hal. Ratakan volume dan campuran, sesuai permintaan nyata. Cek "
    "bottleneck dan pergantian sebelum percaya pola. Dan buat rencana terlihat, dengan aturan "
    "jelas saat berubah. Tugas Anda minggu ini: cari satu produk yang dibuat per batch besar, "
    "lalu sketsa pola kecil berulang. Kerja bagus, pelajaran selesai. Berikutnya, Anda akan "
    "memetakan seluruh value stream."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "Produksi merata berarti perataan",
        "points": [("Leveling — Heijunka", "Produksi merata berarti perataan"),
                   ("Smooth volume and mix", "Anda meratakan volume"),
                   ("A steady release pattern", "Pesanan tak teratur"),
                   ("Match real demand, not equal amounts", "Tapi perataan bukan")],
        "example": "Kavya's plant builds phones, boxes and audio devices — in small, repeating sequences, "
                   "not all phones first.",
        "example_cue": "Pabrik Kavya membuat",
        "script": "Intinya begini. Produksi merata berarti perataan. Lean menyebutnya Heijunka. Anda "
                  "meratakan volume dan campuran produk dalam periode tertentu. Pesanan tak teratur jadi "
                  "pola rilis stabil yang sanggup dicapai lini. Tapi perataan bukan membuat jumlah sama "
                  "untuk semua. Artinya campuran dan laju sesuai permintaan nyata. Pabrik Kavya membuat "
                  "ponsel, set-top box, dan perangkat audio. Bukan ponsel dulu semua, ia merencanakan "
                  "urutan kecil berulang. Kenapa penting?",
    },
    {
        "key": "p02", "num": 2, "title": "Why Leveling Matters",
        "points": [("Demand never arrives evenly", "Permintaan hampir tak pernah"),
                   ("Chasing spikes: overtime, stock, shaky quality", "Kalau Anda mengejar setiap lonjakan"),
                   ("Leveling smooths within a planning window", "Perataan menghaluskan rilis"),
                   ("You still need some buffer", "Anda tetap butuh sedikit penyangga")],
        "example": "A big phone order landed on Monday. Kavya spread it across the week, as the delivery "
                   "date allowed.",
        "example_cue": "Minggu lalu, pesanan ponsel besar",
        "script": "Permintaan hampir tak pernah datang rata. Kalau Anda mengejar setiap lonjakan, muncul "
                  "lembur, tumpukan barang jadi, pemasok buru-buru, dan mutu goyah. Perataan menghaluskan "
                  "rilis dalam jendela rencana yang disepakati. Naik turun permintaan tetap ada. Anda tetap "
                  "butuh sedikit penyangga. Minggu lalu, pesanan ponsel besar masuk Senin. Kavya tak "
                  "membuat semua saat itu. Ia menyebarnya sepekan, karena tenggatnya cukup. Apa salahnya "
                  "kerja tak rata?",
    },
    {
        "key": "p03", "num": 3, "title": "Mura, Muri & Muda",
        "points": [("Mura: unevenness", "Mura adalah ketidakrataan"),
                   ("Muri: overburden", "Muri adalah beban berlebih"),
                   ("Muda: waste", "Muda adalah pemborosan")],
        "example": "Tester handles ~2,000 units a day; assembly released over 3,000 for test in one day — a "
                   "queue piled up.",
        "example_cue": "Penguji fungsi Kavya",
        "script": "Lean punya tiga masalah terkait. Mura adalah ketidakrataan. Muri adalah beban berlebih. "
                  "Muda adalah pemborosan. Begini kaitannya. Rilis tak rata membuat puncak. Puncak "
                  "membebani orang dan mesin. Beban lebih memicu cacat, menunggu, dan stok lebih. Penguji "
                  "fungsi Kavya menangani sekitar dua ribu unit sehari. Bulan lalu, perakitan merilis lebih "
                  "dari tiga ribu ke tes sehari. Perakitan capai target, tapi tes antre. Ada rantai itu di "
                  "lini Anda?",
    },
    {
        "key": "p04", "num": 4, "title": "Volume Leveling",
        "points": [("Spread output across a horizon", "Perataan volume menyebar"),
                   ("Net demand = demand + end stock − stock", "Pertama, hitung permintaan bersih"),
                   ("Divide by production days", "Lalu bagi dengan hari produksi"),
                   ("Check materials, yield, uptime, staff", "Cek material")],
        "example": "30,000 units of net need over 5 days = a steady 6,000 good units a day.",
        "example_cue": "Kebutuhan bersih Kavya",
        "script": "Mulai dari volume. Perataan volume menyebar output rencana dalam rentang wajar. Pertama, "
                  "hitung permintaan bersih. Yaitu permintaan pelanggan, ditambah stok akhir yang "
                  "diinginkan, dikurangi stok siap pakai. Lalu bagi dengan hari produksi. Kebutuhan bersih "
                  "Kavya pekan ini tiga puluh ribu unit, dalam lima hari. Jadi stabil enam ribu unit baik "
                  "sehari. Tapi sanggupkah lini Anda? Cek material, yield, uptime, dan tenaga dulu.",
    },
    {
        "key": "p05", "num": 5, "title": "Mix Leveling",
        "points": [("Small repeating patterns that follow demand", "Perataan campuran mengulang"),
                   ("Ratio from demand", "Itu rasio tiga, dua, satu"),
                   ("Check changeovers, fixtures, parts", "Anda harus cek pergantian")],
        "example": "3,000 phones, 2,000 boxes, 1,000 audio → 3 : 2 : 1 → Phone–Box–Phone–Audio–Box–Phone.",
        "example_cue": "Kavya butuh tiga ribu",
        "script": "Kini campurannya. Perataan campuran mengulang produk dalam pola kecil sesuai permintaan, "
                  "bukan satu batch besar tiap produk. Kavya butuh tiga ribu ponsel, dua ribu box, dan "
                  "seribu perangkat audio. Itu rasio tiga, dua, satu. Jadi pola enam unit bisa: ponsel, "
                  "box, ponsel, audio, box, ponsel. Tapi ada jebakannya. Pola rapi di kertas belum tentu "
                  "bisa dibuat. Anda harus cek pergantian, jig, dan part dulu. Lalu seberapa cepat polanya "
                  "jalan?",
    },
    {
        "key": "p06", "num": 6, "title": "TAKT Time & Pitch",
        "points": [("TAKT: the pace the customer demands", "TAKT adalah laju"),
                   ("Net time ÷ good units required", "Bagi waktu tersedia bersih"),
                   ("Pitch: time to release one batch", "Pitch adalah waktu"),
                   ("Average TAKT ≠ every model keeps up", "TAKT rata-rata tak")],
        "example": "A unit every 4.2 seconds → a 100-unit pitch of 7 minutes.",
        "example_cue": "Shift Kavya butuh",
        "script": "Di sinilah TAKT berperan. TAKT adalah laju yang diminta pelanggan. Bagi waktu tersedia "
                  "bersih dengan unit baik yang dibutuhkan. Perataan lalu mengatur urutan rilis pada laju "
                  "itu. Pitch adalah waktu merilis satu batch, biasanya seratus unit. Shift Kavya butuh "
                  "satu unit tiap empat koma dua detik. Jadi pitch seratus unit tujuh menit. Hati-hati. "
                  "TAKT rata-rata tak membuktikan tiap model sanggup. Bagaimana tunjukkan rencana ke "
                  "lantai?",
    },
    {
        "key": "p07", "num": 7, "title": "The Leveling Box",
        "points": [("A visual schedule", "Itu jadwal visual"),
                   ("Time slots across, products down", "Slot waktu berjajar"),
                   ("Cards: what to release, how many", "Kartu di tiap slot"),
                   ("Misses and shortages visible", "Slot terlewat")],
        "example": "Every 30 minutes Kavya's board releases the next lot; kits are prepared in that order.",
        "example_cue": "Tiap tiga puluh menit",
        "script": "Dengan kotak perataan. Itu jadwal visual. Slot waktu berjajar di kolom, produk di baris. "
                  "Kartu di tiap slot menunjukkan apa yang dirilis, dan berapa. Tiap tiga puluh menit, "
                  "papan Kavya merilis lot berikutnya. Kit disiapkan sesuai urutan itu, bukan seenaknya. "
                  "Slot terlewat dan kekurangan langsung terlihat. Ini tes cepat untuk lini Anda. Bisakah "
                  "operator melihat rilis berikutnya, dan siapa yang dihubungi, tanpa bertanya?",
    },
    {
        "key": "p08", "num": 8, "title": "EPEI & Changeover",
        "points": [("Small patterns = more changeovers", "Pola kecil berarti"),
                   ("EPEI: every part every interval", "EPEI mengukur"),
                   ("SMED: setup outside stopped time", "Karena itu SMED penting")],
        "example": "6 daily changeovers: 20 → 8 minutes = 72 minutes back every day.",
        "example_cue": "Enam pergantian harian Kavya",
        "script": "Pola kecil berarti lebih banyak pergantian. EPEI mengukur seberapa sering tiap part "
                  "dibuat. Artinya every part every interval. Kavya membuat tiap keluarga sekali sehari, "
                  "jadi EPEI-nya satu hari. Dua kali per shift lebih responsif, tapi pergantian ganda. "
                  "Karena itu SMED penting. Setup dipindah ke luar waktu henti. Enam pergantian harian "
                  "Kavya turun dari dua puluh menit ke delapan. Hemat tujuh puluh dua menit sehari. Lini "
                  "Anda rugi waktu di mana?",
    },
    {
        "key": "p09", "num": 9, "title": "Bottlenecks & Mixed Models",
        "points": [("Leveling can't beat a capacity limit", "Perataan tak bisa mengatasi"),
                   ("Load stations from the actual mix", "Muat tiap stasiun"),
                   ("Don't block the slowest model", "Dan kalau ia menjadwalkan")],
        "example": "40% of units need a 12-second test = about 340 tests/hour vs one tester's ~300. Add a "
                   "second tester.",
        "example_cue": "Empat puluh persen unit",
        "script": "Fakta pahitnya. Perataan tak bisa mengatasi batas kapasitas nyata. Muat tiap stasiun "
                  "dari campuran nyata, bukan rata-rata. Kavya cek area tesnya. Empat puluh persen unit "
                  "butuh tes dua belas detik. Itu sekitar tiga ratus empat puluh tes per jam. Satu penguji "
                  "sekitar tiga ratus, sebelum rugi. Jadi ia butuh penguji kedua, apa pun urutannya. Dan "
                  "kalau ia menjadwalkan model paling lambat dalam satu blok panjang, penguji kewalahan. "
                  "Tahu model paling lambat Anda?",
    },
    {
        "key": "p10", "num": 10, "title": "Kanban & WIP Control",
        "points": [("Kanban: what to replenish, when", "Sinyal Kanban memberi tahu"),
                   ("Standard containers, first-in, first-out lanes", "Kontainer standar"),
                   ("WIP limits stop overproduction", "Batas WIP mencegah"),
                   ("Kitting matched to pitch and mix", "Samakan ritme kitting")],
        "example": "A set-top box kit was short — the team logged it and followed the approved reschedule "
                   "rule.",
        "example_cue": "Selasa lalu",
        "script": "Jadwal merata butuh material yang stabil. Sinyal Kanban memberi tahu gudang apa yang "
                  "diisi ulang, dan kapan. Kontainer standar dan jalur first-in, first-out mencegah lini "
                  "kekurangan. Batas WIP mencegah hulu produksi berlebih. Samakan ritme kitting dengan "
                  "pitch dan campuran. Selasa lalu, kit set-top box kurang. Tim Kavya tak diam-diam "
                  "mengganti part lain. Mereka mencatatnya, ikuti aturan jadwal ulang resmi. Tim Anda "
                  "bagaimana?",
    },
    {
        "key": "p11", "num": 11, "title": "Handling Demand Changes",
        "points": [("A frozen near-term window", "Jadi Anda butuh horizon rencana"),
                   ("Floor rescheduling causes chaos", "Jadwal ulang terus-menerus"),
                   ("Decide who approves changes", "Tentukan siapa yang boleh menyetujui")],
        "example": "500 audio devices wanted early: Kavya checked due dates, stock, parts and test capacity "
                   "first.",
        "example_cue": "Suatu pagi, pelanggan",
        "script": "Permintaan tetap berubah. Jadi Anda butuh horizon rencana, dan jendela dekat yang "
                  "dibekukan atau diatur ketat. Jadwal ulang terus-menerus di lantai bikin kacau. Tentukan "
                  "siapa yang boleh menyetujui ubah urutan, dan kenapa. Suatu pagi, pelanggan minta lima "
                  "ratus perangkat audio lebih awal. Kavya tak langsung serobot antrean. Ia cek dulu "
                  "tenggat, stok jadi, komponen, kapasitas tes. Lalu ubah slot rilis berikutnya. Siapa "
                  "penyetuju di lini Anda?",
    },
    {
        "key": "p12", "num": 12, "title": "Leveling KPIs",
        "points": [("Track output and stability together", "Pantau output dan stabilitas"),
                   ("Kepatuhan jadwal", "Kepatuhan jadwal membandingkan"),
                   ("WIP days", "Hari WIP menunjukkan"),
                   ("Plus FPY, downtime, overtime", "Tambahkan first-pass yield")],
        "example": "95% of scheduled units done. 12,000 units of WIP = 2 days of output.",
        "example_cue": "Lini Kavya menyelesaikan",
        "script": "Perataan berhasil atau tidak? Pantau output dan stabilitas bersama. Kepatuhan jadwal "
                  "membandingkan hasil dengan rencana. Lini Kavya menyelesaikan sembilan puluh lima persen "
                  "unit terjadwal. Hari WIP menunjukkan berapa lama kerja menunggu. Dua belas ribu unit "
                  "WIP-nya setara dua hari output. Tambahkan first-pass yield, downtime, dan lembur. Jika "
                  "tidak, kepatuhan naik tapi mutu diam-diam turun. Angka apa yang tim Anda tinjau harian?",
    },
    {
        "key": "p13", "num": 13, "title": "Case Study: Shared Line",
        "points": [("Mix 3 : 2 : 1, TAKT 4.2 s", "Campurannya tiga"),
                   ("60-unit pattern: 30 · 20 · 10", "Ia mencoba pola enam puluh unit"),
                   ("Check routing, tooling, test limits", "Tapi dulu ia cek"),
                   ("Faster changeovers, no shortcuts", "Ia mempercepat pergantian")],
        "example": "One pattern about every four minutes in theory — but her setups were too slow for that "
                   "pace.",
        "example_cue": "Secara teori, itu satu pola",
        "script": "Kita satukan di lini bersama Kavya. Campurannya tiga banding dua banding satu. TAKT "
                  "rata-rata empat koma dua detik. Ia mencoba pola enam puluh unit. Tiga puluh ponsel, dua "
                  "puluh box, dan sepuluh perangkat audio. Secara teori, itu satu pola kira-kira tiap empat "
                  "menit. Tapi dulu ia cek routing, tooling bersama, dan batas tes tiap produk. Setup "
                  "terlalu lambat. Lalu apa tindakannya? Ia mempercepat pergantian, bukan paksa jalan "
                  "pintas tak aman. Anda juga?",
    },
    {
        "key": "p14", "num": 14, "title": "Common Mistakes",
        "points": [("Perataan pada waktu kotor", "Perataan pada waktu kotor"),
                   ("Equal quantities for an unequal mix", "Memaksa jumlah sama"),
                   ("More output than the line can make", "Menjadwalkan output baik"),
                   ("Skipping first-off checks to catch up", "jangan pernah lewati cek")],
        "example": "Firmware testers down while the board called for boxes: more WIP only moves the "
                   "bottleneck. Escalate.",
        "example_cue": "Suatu hari, papan Kavya",
        "script": "Rencana bisa rata di kertas, tapi lantai tetap kacau. Waspadai kesalahan ini. Perataan "
                  "pada waktu kotor, abaikan istirahat dan rugi. Memaksa jumlah sama padahal campuran "
                  "pelanggan tak sama. Menjadwalkan output baik melebihi kemampuan nyata lini. Suatu hari, "
                  "papan Kavya minta set-top box, tapi penguji firmware mati. Merilis lebih banyak kerja "
                  "cuma memindah bottleneck. Ia eskalasi dan perbarui rencana. Dan jangan pernah lewati cek "
                  "unit pertama demi mengejar.",
    },
    {
        "key": "p15", "num": 15, "title": "90-Day Roadmap",
        "points": [("One family, one horizon", "Mulai kecil"),
                   ("Days 1–30: demand, mix, TAKT, setups", "Dalam tiga puluh hari pertama"),
                   ("Days 31–60: pilot board, kitting, changeovers", "Tiga puluh berikutnya"),
                   ("Days 61–90: verify, standardize, expand", "Tiga puluh akhir")],
        "example": "Planning sets releases, Production builds, Engineering checks capacity, Quality protects "
                   "controls, Materials keeps kits ready.",
        "example_cue": "Perencanaan menetapkan rilis",
        "script": "Mulai kecil, satu keluarga produk dan satu horizon rencana. Dalam tiga puluh hari "
                  "pertama, petakan permintaan, campuran, TAKT, bottleneck, dan setup. Tiga puluh "
                  "berikutnya, uji papan perataan, ritme kitting, pergantian cepat. Tiga puluh akhir, cek "
                  "yield, kepatuhan, dan pengiriman. Lalu standarkan, perluas. Perencanaan menetapkan "
                  "rilis, Produksi membuat, Engineering cek kapasitas. Quality jaga kontrol, Material "
                  "siapkan kit. Tiap orang berperan. Siapa pemilik pilot Anda?",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "versus", "items": [
        {"label": "All phones first", "sub": "Then boxes, then audio", "icon": "stack", "with": 1},
        {"label": "Small repeating sequences", "sub": "Matched to real demand", "icon": "sequence", "with": "example"}]},
    "p02": {"type": "icons", "items": [
        {"label": "Demand is uneven", "icon": "wave"}, {"label": "Chasing spikes", "sub": "Overtime, stock", "icon": "clock", "tone": "bad"},
        {"label": "Level the releases", "icon": "sequence"}, {"label": "Some buffer", "icon": "box"}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Build it all Monday", "sub": "Overtime, rushed test", "icon": "stack"},
            {"label": "Spread across the week", "sub": "Due date allowed it", "icon": "calendar"}]}},
    "p03": {"type": "flow", "items": [
        {"label": "Mura", "sub": "Uneven releases make peaks", "icon": "wave", "tone": "bad", "with": 0},
        {"label": "Muri", "sub": "Peaks overload people, machines", "icon": "weight", "tone": "bad", "with": 1},
        {"label": "Muda", "sub": "Defects, waiting, inventory", "icon": "trash", "tone": "bad", "with": 2}],
        "then": {"type": "bars", "label": "", "note": "A queue piles up at test", "unit": "units in one day", "with": "example", "items": [
            {"label": "Tester can do", "value": 2000, "tone": "good", "with": "example"},
            {"label": "Released", "value": 3200, "tone": "bad", "with": "example"}]}},
    "p04": {"type": "icons", "items": [
        {"label": "A sensible horizon", "icon": "calendar"}, {"label": "Net demand", "icon": "count"},
        {"label": "÷ production days", "icon": "sequence"}, {"label": "Check it can hold", "icon": "search"}],
        "then": {"type": "stat", "value": 6000, "icon": "chartUp", "label": "good units a day, every day",
                 "unit": "30,000 units of net need ÷ 5 days", "with": "example"}},
    "p05": {"type": "steps", "items": [
        {"label": "Phone", "sub": "P", "with": "example"}, {"label": "Box", "sub": "B", "with": "example"},
        {"label": "Phone", "sub": "P", "with": "example"}, {"label": "Audio", "sub": "A", "with": "example"},
        {"label": "Box", "sub": "B", "with": "example"}, {"label": "Phone", "sub": "P", "with": "example"}]},
    "p06": {"type": "icons", "items": [
        {"label": "TAKT", "sub": "The customer's pace", "icon": "clock", "with": 0},
        {"label": "Net time ÷ good units", "icon": "count", "with": 1},
        {"label": "Pitch", "sub": "Time to release one batch", "icon": "box", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "One unit every 4.2 s", "icon": "clock", "with": "example"},
            {"label": "× a 100-unit batch", "icon": "box", "with": "example"},
            {"label": "= a 7-minute pitch", "icon": "check", "tone": "good", "with": "example"}]}},
    "p07": {"type": "doc", "items": [
        {"label": "Leveling box · shared line", "icon": "calendar", "with": 0},
        {"label": "08:00  Phone · Box · Phone", "icon": "sequence", "with": 1},
        {"label": "08:30  Audio · Box · Phone", "icon": "sequence", "with": 1},
        {"label": "09:00  Next lot: kits ready", "icon": "box", "with": 2},
        {"label": "Missed slot? Visible at once", "icon": "warning", "with": 3}]},
    "p08": {"type": "icons", "items": [
        {"label": "More changeovers", "icon": "sequence", "with": 0},
        {"label": "EPEI", "sub": "Every part every interval", "icon": "calendar", "with": 1},
        {"label": "SMED", "sub": "Setup outside stopped time", "icon": "wrench", "with": 2}],
        "then": {"type": "compare", "before": {"label": "Before", "value": 20}, "after": {"label": "After SMED", "value": 8},
                 "suffix": " min", "unit": "per changeover, six a day", "note": "72 minutes back every day", "with": "example"}},
    "p09": {"type": "bars", "label": "One tester", "value": 300, "note": "short even before losses: add a second tester", "unit": "tests an hour (40% of units need a 12 s test)", "items": [
        {"label": "Tests needed", "value": 343, "tone": "bad", "with": "example"}]},
    "p10": {"type": "icons", "items": [
        {"label": "Kanban signals", "icon": "label"}, {"label": "FIFO lanes", "icon": "sequence"},
        {"label": "WIP limits", "icon": "stack"}, {"label": "Kitting to the pitch", "icon": "tray"}]},
    "p11": {"type": "icons", "items": [
        {"label": "A frozen window", "icon": "lock", "with": 0},
        {"label": "Floor rescheduling", "sub": "Causes chaos", "icon": "warning", "tone": "bad", "with": 1},
        {"label": "Who approves", "icon": "person", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "500 audio wanted early", "icon": "box", "with": "example"},
            {"label": "Check dates, stock, parts, test", "icon": "search", "with": "example"},
            {"label": "Then change the next slots", "icon": "sequence", "tone": "good", "with": "example"}]}},
    "p12": {"type": "icons", "items": [
        {"label": "Output + stability", "icon": "chartUp"}, {"label": "Schedule adherence", "icon": "check"},
        {"label": "WIP days", "icon": "clock"}, {"label": "FPY, downtime, overtime", "icon": "shield"}],
        "then": {"type": "stat", "value": 95, "suffix": "%", "icon": "check", "label": "of scheduled units completed",
                 "unit": "12,000 units of WIP = 2 days of output", "with": "example"}},
    "p13": {"type": "stat", "value": 4.2, "decimals": 1, "suffix": " s", "icon": "clock", "label": "average TAKT, mix 3 : 2 : 1",
            "unit": "phones : set-top boxes : audio", "with": 0,
            "then": {"type": "bars", "label": "", "note": "One pattern about every 4 minutes", "unit": "units in a 60-unit pattern", "with": 1, "items": [
                {"label": "Phones", "value": 30, "with": 1}, {"label": "Boxes", "value": 20, "with": 1},
                {"label": "Audio", "value": 10, "with": 1}]}},
    "p14": {"type": "icons", "items": [
        {"label": "Gross time", "icon": "clock", "tone": "bad"}, {"label": "Equal quantities", "icon": "scale", "tone": "bad"},
        {"label": "Over-planning", "icon": "stack", "tone": "bad"}, {"label": "Skipping first-off", "icon": "warning", "tone": "bad"}]},
    "p15": {"type": "timeline", "items": [
        {"label": "Demand, mix, TAKT, setups", "sub": "Days 1–30", "icon": "clipboard", "with": 1},
        {"label": "Pilot board, kitting, changeovers", "sub": "31–60", "icon": "calendar", "with": 2},
        {"label": "Verify, standardize, expand", "sub": "61–90", "icon": "chartUp", "with": 3}],
        "then": {"type": "icons", "with": "example", "items": [
            {"label": "Planning", "icon": "calendar", "with": "example"}, {"label": "Production", "icon": "wrench", "with": "example"},
            {"label": "Engineering", "icon": "gear", "with": "example"}, {"label": "Quality", "icon": "shield", "with": "example"},
            {"label": "Materials", "icon": "box", "with": "example"}]}},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p06",
        "question": "Kavya needs 3,000 phones, 2,000 boxes and 1,000 audio devices. Which sequence is "
                    "mix-leveled?",
        "options": ["All phones, then all boxes, then all audio", "Phone–Box–Phone–Audio–Box–Phone, repeated",
                    "One of each product, in turn"],
        "correct": 1,
        "explanation": "The repeating pattern follows the 3 : 2 : 1 demand ratio. Big batches create peaks; "
                       "equal quantities ignore the real mix.",
        "q_script": "Cek cepat. Kavya butuh tiga ribu ponsel, dua ribu box, dan seribu perangkat audio. "
                    "Urutan mana yang campurannya merata? Pikirkan sebentar.",
        "a_script": "Pola berulang: ponsel, box, ponsel, audio, box, ponsel, sesuai rasio permintaan. Jumlah "
                    "sama abaikan campuran nyata.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "A customer suddenly wants 500 audio devices early. What should Kavya do FIRST?",
        "options": ["Insert them in the very next slot", "Check due dates, stock, parts and test capacity, then change the slots",
                    "Refuse — the schedule is frozen", "Add overtime and build them all today"],
        "correct": 1,
        "explanation": "Check the impact first, then change the next release slots using the agreed rules. "
                       "Jumping the queue blindly, or refusing outright, both cause trouble.",
        "q_script": "Satu lagi, kali ini skenario. Pelanggan mendadak minta lima ratus perangkat audio lebih "
                    "awal. Apa langkah pertama Kavya? Pikirkan.",
        "a_script": "Cek dampaknya dulu. Tenggat, stok jadi, komponen, dan kapasitas tes. Lalu ubah slot "
                    "rilis berikutnya, sesuai aturan. Serobot antrean asal-asalan, atau langsung menolak, "
                    "sama-sama bikin masalah.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
