"""muda_mura_muri in Indonesian, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Indonesian neural female voice (id-ID-GadisNeural).

  bash tools/build_hindi.sh muda_mura_muri_id --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "mm_id"
NAME = "muda_mura_muri_id"
LANG = "id"
VOICE = "id-ID-GadisNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Indonesian script for the voice. Longest first.
SPOKEN = {
    "Next Inspection": "nekst inspeksyen",
    "Poka Yoke": "Poka Yoke",
    "TIMWOODS": "tim wuds",
    "Heijunka": "Heijunka",
    "Gemba": "Gemba",
    "CCTV": "ce ce te ve",
    "SMED": "esmed",
    "TAKT": "takt",
    "Muda": "Muda",
    "Mura": "Mura",
    "Muri": "Muri",
    "TPM": "te pe em",
    "WIP": "we i pe",
    "3M": "tiga em",
    "5S": "lima es",
    "M": "em",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Pukul enam. Shift usai sejam lagi, dan lini Sanjay kurang empat puluh kamera. Semua "
    "terburu-buru. Kesalahan menumpuk di pengujian. Besok terulang. Pernah begitu? Di "
    "pelajaran ini, Anda belajar 3M dalam Lean: Muda, Mura, dan Muri. Anda lihat cara "
    "pemborosan, ketidakrataan, dan beban berlebih saling memicu. Kita ikuti Sanjay, "
    "supervisor lini kamera CCTV, memutus siklus itu."
)
OUTRO_SCRIPT = (
    "Jadi, ingat tiga hal. Muda adalah pemborosan, Mura ketidakrataan, dan Muri beban "
    "berlebih. Ketiganya saling memicu, jadi perbaiki bersama. Tujuannya aliran stabil, bukan "
    "kerja lebih cepat. Tugas Anda minggu ini: telusuri satu produk di lini Anda, tandai satu "
    "contoh tiap M. Kerja bagus, pelajaran selesai. Berikutnya, Anda belajar Next Inspection, "
    "melindungi proses setelah Anda."
)

# One story thread: Sanjay's CCTV camera assembly line. Big work-order releases,
# WIP waves before test, walking for parts, end-of-shift rush and overtime.
# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "Meet the 3M",
        "points": [("Muda: waste — no value for the customer", "Muda adalah pemborosan"),
                   ("Mura: unevenness — load swings up and down", "Mura adalah ketidakrataan"),
                   ("Muri: overburden — beyond safe capacity", "Muri adalah beban berlebih")],
        "example": "Sanjay's line, in one hour: operators wait for kits (Muda), output swings (Mura), then "
                   "everyone rushes (Muri).",
        "example_cue": "Di lini Sanjay",
        "script": "Ini intinya. Lean mencari tiga musuh aliran yang baik. Muda adalah pemborosan, kerja "
                  "tanpa nilai bagi pelanggan. Mura adalah ketidakrataan, beban yang naik turun. Muri "
                  "adalah beban berlebih, menuntut orang atau mesin melebihi batas aman. Di lini Sanjay, "
                  "ketiganya terlihat dalam sejam. Operator menunggu kit, output naik turun, lalu semua "
                  "terburu-buru. Mana yang Anda serang dulu?",
    },
    {
        "key": "p02", "num": 2, "title": "How the 3M Connect",
        "points": [("You can't fix them one at a time", "Anda tak bisa membereskannya"),
                   ("Mura creates Muri, Muri creates Muda", "Mura sering memicu Muri"),
                   ("Chase only the waste and it comes back", "Jika Anda hanya mengejar")],
        "example": "Monday's huge batch (Mura) → operators and tester rushed (Muri) → defects, rework, "
                   "overtime (Muda).",
        "example_cue": "Perencana Sanjay merilis",
        "script": "Ini kejutannya. Anda tak bisa membereskannya satu per satu. Mura sering memicu Muri, dan "
                  "Muri memicu Muda. Perencana Sanjay merilis batch besar Senin pagi. Itu Mura. Untuk "
                  "mengejar, operator tergesa dan alat uji tak rehat. Itu Muri. Lalu muncul cacat, kerja "
                  "ulang, dan lembur. Itu Muda. Jika Anda hanya mengejar pemborosan, ia kembali. Mari lihat "
                  "satu per satu, mulai dari pemborosan.",
    },
    {
        "key": "p03", "num": 3, "title": "Muda: The Value Test",
        "points": [("Does it change the product the customer needs?", "Apakah langkah ini mengubah"),
                   ("Is it done right the first time?", "Apakah dikerjakan benar"),
                   ("Would the customer pay for it?", "Apakah pelanggan rela"),
                   ("If not — challenge it", "Jika jawabannya tidak")],
        "example": "Fitting the lens adds value. Walking to fetch labels, waiting for a kit and testing "
                   "twice do not.",
        "example_cue": "Di lini Sanjay, memasang",
        "script": "Bagaimana mengenali pemborosan? Pakai uji nilai sederhana. Apakah langkah ini mengubah "
                  "produk sesuai kebutuhan pelanggan? Apakah dikerjakan benar sejak awal? Apakah pelanggan "
                  "rela membayarnya? Jika jawabannya tidak, pertanyakan. Di lini Sanjay, memasang lensa "
                  "bernilai. Jalan ambil label tidak. Begitu pula menunggu kit atau uji kamera dua kali. "
                  "Tapi bisakah semua yang gagal uji dihapus?",
    },
    {
        "key": "p04", "num": 4, "title": "Necessary vs Pure Waste",
        "points": [("Type 1: needed today — simplify it", "Ada langkah yang tak memberi nilai"),
                   ("Type 2: pure waste — remove it", "Tipe dua adalah pemborosan murni"),
                   ("Never call a person waste", "jangan pernah sebut orang")],
        "example": "Type 1: a required safety check. Type 2: typing the same serial into two systems.",
        "example_cue": "pemeriksaan keselamatan wajib",
        "script": "Tidak selalu. Ada langkah yang tak memberi nilai, tapi masih perlu. Misalnya pemeriksaan "
                  "keselamatan wajib. Itu pemborosan tipe satu. Sederhanakan, atau rancang ulang agar tak "
                  "perlu lagi. Tipe dua adalah pemborosan murni, seperti mengetik nomor seri sama di dua "
                  "sistem. Hapus. Aturan wajib: jangan pernah sebut orang pemborosan. Pemborosan ada di "
                  "proses. Tugas Anda membuat kerja mudah dan aman. Seperti apa wujudnya?",
    },
    {
        "key": "p05", "num": 5, "title": "The 8 Wastes: TIMWOODS",
        "points": [("Transport · Inventory · Motion · Waiting", "Transportasi, inventori"),
                   ("Overproduction · Over-processing", "Produksi berlebih dan proses berlebih"),
                   ("Defects · unused Skills", "Cacat, dan keahlian"),
                   ("Waste walk: follow one product", "Sanjay menelusuri pemborosan")],
        "example": "Sanjay's waste walk: 3 kit waits in 2 hours, long walks for labels, a wall of WIP before "
                   "test.",
        "example_cue": "Tiga kali menunggu kit",
        "script": "Ingat delapan pemborosan dengan satu kata, TIMWOODS. Transportasi, inventori, gerakan, "
                  "menunggu. Produksi berlebih dan proses berlebih. Cacat, dan keahlian terbuang. Sanjay "
                  "menelusuri pemborosan. Ia ikuti satu kamera dari kitting ke pengemasan, mencatat "
                  "temuannya. Tiga kali menunggu kit dalam dua jam. Jalan jauh ambil label. Tumpukan WIP di "
                  "depan uji. Mana yang pertama di lini Anda?",
    },
    {
        "key": "p06", "num": 6, "title": "Mura: Unevenness",
        "points": [("Big batches, then nothing", "Batch besar datang"),
                   ("Material datang tersendat-sendat", "Material datang"),
                   ("Same job, different methods", "Dua operator mengerjakan"),
                   ("Averages hide the peaks and valleys", "Rata-ratanya tampak baik")],
        "example": "Sanjay's hourly board: 60, then 105, then 70. The average looks fine; the line doesn't.",
        "example_cue": "Lihat papan per jam Sanjay",
        "script": "Kini, Mura. Ini ketidakrataan permintaan, beban kerja, atau aliran. Batch besar datang, "
                  "lalu kosong. Material datang tersendat-sendat. Dua operator mengerjakan tugas sama "
                  "secara beda. Lihat papan per jam Sanjay. Enam puluh, seratus lima, lalu tujuh puluh. "
                  "Rata-ratanya tampak baik. Lini Anda tak hidup di rata-rata, tapi di puncak dan lembah "
                  "itu. Puncak menekan seseorang. Siapa menanggungnya?",
    },
    {
        "key": "p07", "num": 7, "title": "Muri: Overburden",
        "points": [("People: lifting, reaches, alarms, too little training", "Bagi orang, itu angkat"),
                   ("Machines: past rated load, skipped maintenance", "Bagi mesin, itu berjalan"),
                   ("Leads to fatigue, errors, breakdowns", "Muri memicu lelah")],
        "example": "An operator reaches above shoulder height 120 times an hour; the tester runs through "
                   "every break.",
        "example_cue": "Seorang operator Sanjay",
        "script": "Orang dan mesin. Itu Muri, beban berlebih. Bagi orang, itu angkat berat, jangkauan "
                  "sulit, alarm berlebihan, atau pelatihan kurang. Bagi mesin, itu berjalan melebihi beban "
                  "terukur, dan lewati perawatan demi output. Seorang operator Sanjay menjangkau di atas "
                  "bahu seratus dua puluh kali sejam. Dan alat uji jalan terus melewati tiap istirahat. "
                  "Muri memicu lelah, kesalahan, dan kerusakan. Bagaimana ketiganya berpadu?",
    },
    {
        "key": "p08", "num": 8, "title": "When All Three Collide",
        "points": [("4 hours of demand in one release", "Permintaan empat jam"),
                   ("Stations built ahead — WIP piled up", "Stasiun awal memproduksi"),
                   ("Test became the bottleneck", "Pengujian menjadi bottleneck"),
                   ("Overtime, rushing, defects, rework", "Supervisor menambah orang")],
        "example": "Looked like 'low test capacity'. Really: uneven release (Mura) + rushing (Muri) + rework "
                   "(Muda).",
        "example_cue": "Tampaknya masalah kapasitas uji",
        "script": "Inilah yang terjadi Senin itu. Permintaan empat jam datang dalam satu rilis. Stasiun "
                  "awal memproduksi lebih dulu, dan WIP menumpuk. Pengujian menjadi bottleneck. Supervisor "
                  "menambah orang dan lembur. Operator tergesa, cacat naik, kerja ulang makin membebani "
                  "uji. Tampaknya masalah kapasitas uji. Tapi ketiga M ada di cerita itu. Bagaimana "
                  "menemukannya di lini Anda?",
    },
    {
        "key": "p09", "num": 9, "title": "Finding 3M at the Gemba",
        "points": [("Watch before you change anything", "amati sebelum mengubah"),
                   ("Record times, waits, walks, WIP, rework", "Catat waktu siklus"),
                   ("Ask operators what's hard", "Lalu tanya operator"),
                   ("Check the data before choosing a fix", "Lalu periksa data")],
        "example": "Sanjay tagged each finding Muda, Mura or Muri. A 20-minute kit wait got two tags: waste "
                   "and unevenness.",
        "example_cue": "Sanjay menandai tiap temuan",
        "script": "Ke Gemba, amati sebelum mengubah apa pun. Pilih satu keluarga produk, ikuti. Catat waktu "
                  "siklus, tunggu, jalan, WIP, dan kerja ulang. Lalu tanya operator apa yang membuat kerja "
                  "sulit, tak rata, atau tak aman. Mereka tahu. Sanjay menandai tiap temuan: Muda, Mura, "
                  "atau Muri. Ada yang dua. Tunggu kit dua puluh menit itu boros dan tak rata. Lalu periksa "
                  "data sebelum pilih solusi.",
    },
    {
        "key": "p10", "num": 10, "title": "Tools to Remove Muda",
        "points": [("5S: less searching and walking", "5S memangkas"),
                   ("Standard work: the best, safest method", "Kerja standar menetapkan"),
                   ("Poka Yoke: stop errors at the source", "Poka Yoke menghentikan kesalahan"),
                   ("SMED and TPM: changeovers, reliability", "SMED memangkas waktu changeover"),
                   ("Root cause analysis: no repeat defects", "Analisis akar masalah"),
                   ("Don't automate a waste", "jangan otomatiskan pemborosan")],
        "example": "Labels and screws moved to racks at each station: walking dropped from 40 m to 8 m.",
        "example_cue": "Sanjay memindah label",
        "script": "Hapus pemborosan. 5S memangkas mencari, berjalan. Kerja standar menetapkan cara terbaik, "
                  "teraman. Poka Yoke menghentikan kesalahan di sumber. SMED memangkas waktu changeover, "
                  "TPM menjaga mesin andal. Analisis akar masalah cegah cacat berulang. Sanjay memindah "
                  "label, sekrup ke rak stasiun. Jalan kaki turun dari empat puluh ke delapan meter. Awas, "
                  "jangan otomatiskan pemborosan. Ia cuma makin cepat.",
    },
    {
        "key": "p11", "num": 11, "title": "Tools to Level Mura",
        "points": [("Heijunka: level volume and mix", "Heijunka meratakan"),
                   ("TAKT links your pace to demand", "Waktu TAKT mengaitkan"),
                   ("Release every pitch, not in waves", "merilis kerja tiap pitch"),
                   ("Pull and first-in, first-out lanes", "Sinyal tarik")],
        "example": "TAKT = 27,000 s ÷ 450 cameras = one camera every 60 seconds.",
        "example_cue": "Shift Sanjay punya",
        "script": "Berikutnya, ratakan aliran. Heijunka meratakan volume dan variasi. Waktu TAKT mengaitkan "
                  "laju Anda dengan permintaan pelanggan. Shift Sanjay punya dua puluh tujuh ribu detik "
                  "kerja. Pelanggan butuh empat ratus lima puluh kamera. Jadi satu kamera tiap enam puluh "
                  "detik. Kini ia merilis kerja tiap pitch, tak bergelombang. Sinyal tarik dan jalur FIFO "
                  "menjaganya stabil. TAKT itu irama, bukan cambuk. Lalu, orangnya?",
    },
    {
        "key": "p12", "num": 12, "title": "Tools to Relieve Muri",
        "points": [("Balance each station to TAKT", "Seimbangkan tiap stasiun"),
                   ("Reaches and lifts in a safe zone", "Jaga jangkauan"),
                   ("Fixtures where hands hold parts", "Tambah fixture"),
                   ("Respect machine limits and maintenance", "Hormati batas mesin")],
        "example": "A fixture now holds the camera during screwing; the high bin moved down into easy reach.",
        "example_cue": "Sanjay menambah fixture",
        "script": "Rancang kerja agar cocok bagi orang dan mesin. Seimbangkan tiap stasiun dengan TAKT, "
                  "pakai waktu siklus nyata. Jaga jangkauan dan angkatan di zona aman. Tambah fixture dan "
                  "jig bila tangan memegang part. Hormati batas mesin, jangan lewati perawatan demi output. "
                  "Sanjay menambah fixture penahan kamera saat menyekrup. Wadah tinggi diturunkan, mudah "
                  "dijangkau. Jangan rencanakan utilisasi seratus persen. Bagaimana menyatukannya?",
    },
    {
        "key": "p13", "num": 13, "title": "An 8-Step 3M Method",
        "points": [("Define, then observe at the gemba", "Definisikan masalah"),
                   ("Classify into the three Ms", "Kelompokkan yang Anda lihat"),
                   ("Measure a baseline, find root causes", "Ukur baseline"),
                   ("Test small changes with PDCA", "Uji perubahan kecil"),
                   ("Standardize, keep auditing", "Jika perubahan berhasil")],
        "example": "Sanjay's baseline: hourly output swinging widely, 2.5 hours of overtime a day.",
        "example_cue": "Baseline Sanjay jelas",
        "script": "Pakai metode delapan langkah sederhana. Definisikan masalah, lalu amati di Gemba. "
                  "Kelompokkan yang Anda lihat ke tiga M. Ukur baseline, lalu temukan akar masalah. Uji "
                  "perubahan kecil dengan Plan, Do, Check, Act. Jika perubahan berhasil, jadikan standar "
                  "baru, dan terus audit. Baseline Sanjay jelas. Output per jam naik turun tajam, dan "
                  "lembur dua setengah jam sehari. Mari lihat hasilnya.",
    },
    {
        "key": "p14", "num": 14, "title": "Case Study: CCTV Line",
        "points": [("Smaller, steady releases + first-in, first-out lane", "Rilis lebih kecil dan stabil"),
                   ("Parts and labels at the point of use", "Part dan label"),
                   ("Release matched to test capacity", "Kerja dirilis sesuai"),
                   ("Hourly board, problems raised early", "Dan papan per jam")],
        "example": "After 6 weeks: hourly swing almost gone, overtime close to zero, first pass yield up to "
                   "98%.",
        "example_cue": "Setelah enam minggu",
        "script": "Inilah yang Sanjay ubah. Rilis lebih kecil dan stabil, dengan jalur FIFO sebelum "
                  "pengujian. Part dan label di titik pakai. Kerja dirilis sesuai kapasitas uji. Dan papan "
                  "per jam, agar masalah muncul lebih awal, bukan pukul enam. Setelah enam minggu, ayunan "
                  "per jam nyaris hilang. Lembur hampir nol. First pass yield naik ke sembilan puluh "
                  "delapan persen. Tak ada yang disuruh kerja lebih cepat. Bagaimana memastikan ini "
                  "bertahan?",
    },
    {
        "key": "p15", "num": 15, "title": "KPIs & Sustaining",
        "points": [("Flow: lead time, WIP", "Untuk aliran"),
                   ("Mura: hourly output range", "Untuk Mura"),
                   ("Quality: FPY, rework", "Untuk kualitas"),
                   ("Muri: overtime, ergonomic risk", "Untuk Muri")],
        "example": "Units per hour up, but quality down and overtime up? You've only moved the loss.",
        "example_cue": "Jika unit per jam",
        "script": "Ukur ketiga M, bukan cuma output. Untuk aliran, pantau lead time dan WIP. Untuk Mura, "
                  "pantau rentang output per jam, bukan cuma rata-rata. Untuk kualitas, pantau first pass "
                  "yield dan kerja ulang. Untuk Muri, awasi lembur dan risiko ergonomi. Jangan kejar satu "
                  "angka. Jika unit per jam naik tapi kualitas turun dan lembur naik, rugi cuma pindah. "
                  "Tinjau terus di Gemba tiap minggu.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Muda", "sub": "Waste: waiting for kits", "icon": "trash", "tone": "bad"},
        {"label": "Mura", "sub": "Unevenness: output swings", "icon": "wave", "tone": "bad"},
        {"label": "Muri", "sub": "Overburden: everyone rushes", "icon": "weight", "tone": "bad"}]},
    "p02": {"type": "flow", "items": [
        {"label": "Mura", "sub": "A huge Monday batch", "icon": "wave", "tone": "bad", "with": 1},
        {"label": "Muri", "sub": "Rushing; the tester never rests", "icon": "weight", "tone": "bad", "with": "example"},
        {"label": "Muda", "sub": "Defects, rework, overtime", "icon": "trash", "tone": "bad", "with": "example"}]},
    "p03": {"type": "versus", "items": [
        {"label": "Walking for labels", "sub": "No value (nor waiting, testing twice)", "icon": "walk", "with": "example"},
        {"label": "Fitting the lens", "sub": "Adds value", "icon": "camera", "with": "example"}]},
    "p04": {"type": "icons", "items": [
        {"label": "Type 1: simplify", "sub": "A required safety check", "icon": "shield"},
        {"label": "Type 2: remove", "sub": "One serial typed twice", "icon": "cross", "tone": "bad"},
        {"label": "People are never waste", "sub": "Waste lives in the process", "icon": "person", "tone": "good"}]},
    "p05": {"type": "steps", "items": [
        {"label": "Transport", "sub": "T", "with": 0}, {"label": "Inventory", "sub": "I", "with": 0},
        {"label": "Motion", "sub": "M", "with": 0}, {"label": "Waiting", "sub": "W", "with": 0},
        {"label": "Overproduction", "sub": "O", "with": 1}, {"label": "Over-processing", "sub": "O", "with": 1},
        {"label": "Defects", "sub": "D", "with": 2}, {"label": "Unused skills", "sub": "S", "with": 2}]},
    "p06": {"type": "bars", "label": "Average", "note": "looks fine, hides the swings", "unit": "Sanjay's hourly board: cameras per hour", "items": [
        {"label": "Hour 1", "value": 60, "with": "example"},
        {"label": "Hour 2", "value": 105, "tone": "bad", "with": "example"},
        {"label": "Hour 3", "value": 70, "with": "example"}]},
    "p07": {"type": "icons", "items": [
        {"label": "People", "sub": "Lifting, reaches, alarms", "icon": "person", "tone": "bad", "with": 0},
        {"label": "Machines", "sub": "Past rated load", "icon": "gear", "tone": "bad", "with": 1}],
        "then": {"type": "stat", "value": 120, "icon": "hand", "label": "reaches above shoulder height",
                 "unit": "every hour, for one operator", "with": "example"}},
    "p08": {"type": "flow", "items": [
        {"label": "4 hours of demand at once", "icon": "wave", "tone": "bad"},
        {"label": "WIP piles up", "icon": "stack", "tone": "bad"},
        {"label": "Test becomes the bottleneck", "icon": "test", "tone": "bad"},
        {"label": "Overtime, rushing, rework", "icon": "clock", "tone": "bad"}]},
    "p09": {"type": "icons", "items": [
        {"label": "Watch first", "icon": "search"}, {"label": "Record it", "icon": "clipboard"},
        {"label": "Ask operators", "icon": "person"}, {"label": "Check the data", "icon": "chartUp"}]},
    "p10": {"type": "icons", "items": [
        {"label": "5S", "icon": "tray", "with": 0}, {"label": "Standard work", "icon": "clipboard", "with": 1},
        {"label": "Poka Yoke", "icon": "key", "with": 2}, {"label": "SMED + TPM", "icon": "wrench", "with": 3},
        {"label": "Root cause", "icon": "search", "with": 4}],
        "then": {"type": "compare", "before": {"label": "Before", "value": 40}, "after": {"label": "After", "value": 8},
                 "suffix": " m", "unit": "walking per camera", "note": "80% less walking", "with": "example"}},
    "p11": {"type": "icons", "items": [
        {"label": "Heijunka", "sub": "Level volume and mix", "icon": "sequence", "with": 0},
        {"label": "TAKT", "sub": "Pace set by demand", "icon": "clock", "with": 1}],
        "then": {"type": "stat", "value": 60, "suffix": " s", "icon": "camera", "label": "one camera every 60 seconds",
                 "unit": "27,000 s of work time ÷ 450 cameras", "with": "example"}},
    "p12": {"type": "icons", "items": [
        {"label": "Balance to TAKT", "icon": "scale"}, {"label": "Safe reach zone", "icon": "person"},
        {"label": "Fixtures and jigs", "icon": "wrench"}, {"label": "Machine limits", "icon": "gear"}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Hands hold the camera", "sub": "High bin above the shoulder", "icon": "hand"},
            {"label": "A fixture holds it", "sub": "Bin moved into easy reach", "icon": "wrench"}]}},
    "p13": {"type": "steps", "items": [
        {"label": "Define", "with": 0}, {"label": "Observe", "with": 0}, {"label": "Classify 3M", "with": 1},
        {"label": "Measure", "with": 2}, {"label": "Find causes", "with": 2}, {"label": "Test (PDCA)", "with": 3},
        {"label": "Standardize", "with": 4}, {"label": "Audit", "with": 4}]},
    "p14": {"type": "flow", "items": [
        {"label": "Small, steady releases", "icon": "sequence", "tone": "good"},
        {"label": "Parts at point of use", "icon": "tray", "tone": "good"},
        {"label": "Release = test capacity", "icon": "test", "tone": "good"},
        {"label": "Hourly board", "icon": "chartUp", "tone": "good"}],
        "then": {"type": "stat", "value": 98, "suffix": "%", "icon": "check", "label": "first pass yield after 6 weeks",
                 "unit": "Overtime close to zero. Nobody worked faster.", "with": "example"}},
    "p15": {"type": "icons", "items": [
        {"label": "Flow", "sub": "Lead time, WIP", "icon": "clock"},
        {"label": "Mura", "sub": "Hourly range", "icon": "wave"},
        {"label": "Quality", "sub": "FPY, rework", "icon": "check"},
        {"label": "Muri", "sub": "Overtime, ergonomics", "icon": "weight"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p07",
        "question": "Hourly output on a line reads 60, 105, 70, 110. Which M does this show most clearly?",
        "options": ["Muda — waste", "Mura — unevenness", "Muri — overburden"],
        "correct": 1,
        "explanation": "Output swinging hour to hour is Mura: unevenness in load and flow. Left alone, it "
                       "usually creates Muri (rushing) and then Muda (defects, overtime).",
        "q_script": "Cek cepat. Output per jam sebuah lini terus naik turun, antara enam puluh dan seratus "
                    "sepuluh. M mana yang paling jelas? Pikirkan sejenak.",
        "a_script": "Itu Mura, ketidakrataan. Bebannya berubah tiap jam. Jika dibiarkan, ia memicu "
                    "ketergesaan, lalu pemborosan.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "A supervisor hits the daily plan by adding two hours of overtime every day. What should "
                    "the team do FIRST?",
        "options": ["Ask operators to work faster", "Add more overtime to build a buffer",
                    "Observe the flow and find the Mura and Muri behind the shortfall",
                    "Buy another tester"],
        "correct": 2,
        "explanation": "Overtime hides the problem. Go to the gemba and find the unevenness and overburden "
                       "causing the loss, then level and rebalance. Speed-ups, buffers or new machines just move "
                       "the loss.",
        "q_script": "Satu lagi, kali ini skenario. Supervisor mencapai rencana tiap hari dengan lembur dua "
                    "jam. Apa yang harus tim lakukan dulu? Coba pikirkan.",
        "a_script": "Amati aliran dulu. Cari ketidakrataan dan beban berlebih di balik kekurangannya, lalu "
                    "ratakan, seimbangkan. Lembur cuma menutupi masalah.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
