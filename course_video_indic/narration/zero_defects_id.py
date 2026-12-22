"""zero_defects in Indonesian, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Indonesian neural female voice (id-ID-GadisNeural).

  bash tools/build_hindi.sh zero_defects_id --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "zd_id"
NAME = "zero_defects_id"
LANG = "id"
VOICE = "id-ID-GadisNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Indonesian script for the voice. Longest first.
SPOKEN = {
    "Zero Defects": "ziro difeks",
    "Poka Yoke": "Poka Yoke",
    "Crosby": "Krosbi",
    "Jidoka": "Jidoka",
    "Andon": "Andon",
    "PFMEA": "pe ef em e a",
    "DPMO": "de pe em o",
    "Cpk": "ce pe ka",
    "PPM": "pe pe em",
    "FPY": "ef pe ye",
    "SOP": "es o pe",
    "SKU": "es ka u",
    "Cp": "ce pe",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Satu konektor, terpasang tak pas. Lolos semua cek visual. Lalu empat ratus ponsel "
    "kembali untuk rework. Pernah mengalaminya? Di pelajaran ini, Anda belajar Zero Defects: "
    "cara mengukur kualitas dengan jujur, dan membuat kesalahan seperti itu mustahil. Kita "
    "ikuti Priya, engineer lini perakitan ponsel, saat ia melakukannya."
)
OUTRO_SCRIPT = (
    "Jadi, ingat tiga hal. Cegah cacat, jangan hanya menginspeksinya. Ukur dengan jujur, "
    "dengan definisi jelas. Dan saat ada yang gagal, perbaiki sistemnya, bukan orangnya. "
    "Tugas Anda minggu ini: pilih satu cacat yang terus berulang di lini Anda, dan cari cara "
    "membuatnya mustahil. Kerja bagus, pelajaran ini dan seluruh kursus dari A sampai Z "
    "selesai. Sekarang, buat satu perbaikan di lini Anda."
)

# Each page: title, 2-5 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "Meaning & Philosophy",
        "points": [("Every defect is preventable", "menganggap tiap cacat bisa dicegah"),
                   ("Right the first time", "Targetnya, tiap unit"),
                   ("Design and control the process", "Dengan merancang dan mengendalikan"),
                   ("A discipline, not a promise", "Ini disiplin")],
        "example": "Priya's line: a station now confirms the connector is seated before electrical test.",
        "example_cue": "Di lini Priya",
        "script": "Ini ide intinya. Zero Defects menganggap tiap cacat bisa dicegah, bukan biaya wajar "
                  "berbisnis. Targetnya, tiap unit benar sejak pertama. Caranya? Dengan merancang dan "
                  "mengendalikan proses dengan baik. Ini disiplin, bukan janji bahwa tak akan ada yang "
                  "salah. Di lini Priya, satu stasiun kini memastikan konektor terpasang sebelum uji "
                  "listrik. Lalu dari mana ide ini berasal?",
    },
    {
        "key": "p02", "num": 2, "title": "History & Business Value",
        "points": [("Crosby, 1960s: quality = meeting requirements", "Philip Crosby memopulerkan"),
                   ("Lean adds built-in quality & mistake-proofing", "Lean modern menambah"),
                   ("Fix the system, not the person", "perbaiki sistemnya"),
                   ("Leaders remove barriers; operators stop & react", "Pimpinan menghapus hambatan")],
        "example": "To win leaders' support, you need to show the money.",
        "example_cue": "Tapi agar didukung",
        "script": "Philip Crosby memopulerkan Zero Defects tahun seribu sembilan ratus enam puluhan. "
                  "Definisinya sederhana. Kualitas artinya memenuhi syarat yang jelas. Lean modern menambah "
                  "kualitas bawaan, kerja standar dan mistake-proofing. Kuncinya, saat ada cacat, perbaiki "
                  "sistemnya, bukan salahkan orang. Pimpinan menghapus hambatan, operator dipercaya "
                  "berhenti dan bereaksi. Tapi agar didukung, tunjukkan uangnya.",
    },
    {
        "key": "p03", "num": 3, "title": "Cost of Poor Quality",
        "points": [("Internal failure: scrap, rework, retest", "Kegagalan internal"),
                   ("External failure: warranty, returns", "Kegagalan eksternal"),
                   ("Hidden: delays, handling, lost capacity", "Lalu biaya tersembunyi"),
                   ("Prevention costs far less", "Mencegah jauh lebih murah")],
        "example": "Priya's line: 400 reworked phones = ₹32,000 of direct rework — before a single late "
                   "shipment.",
        "example_cue": "Bulan lalu, lini Priya",
        "script": "Kualitas buruk lebih mahal dari dugaan. Kegagalan internal itu scrap, rework, retest. "
                  "Kegagalan eksternal itu klaim garansi dan retur. Lalu biaya tersembunyi: keterlambatan, "
                  "penanganan ekstra, kapasitas hilang. Bulan lalu, lini Priya me-rework empat ratus "
                  "ponsel. Itu tiga puluh dua ribu rupee rework langsung, sebelum ada kiriman telat. "
                  "Mencegah jauh lebih murah. Bagaimana mengukur letak kualitas hilang?",
    },
    {
        "key": "p04", "num": 4, "title": "FTR, FPY & RTY",
        "points": [("First Time Right: no correction at all", "First Time Right berarti"),
                   ("First Pass Yield: pass a step first time", "First Pass Yield adalah"),
                   ("Rolled Throughput Yield: multiply every step", "Rolled Throughput Yield mengalikan")],
        "example": "Three stages at 98% each give only about 94% together.",
        "example_cue": "Tiga tahap masing-masing sembilan puluh delapan",
        "script": "Ada tiga ukuran yield. First Time Right berarti memenuhi persyaratan tanpa koreksi. "
                  "First Pass Yield adalah porsi unit lolos satu tahap sekali jalan. Rolled Throughput "
                  "Yield mengalikan yield tiap tahap. Ini jebakannya. Tiga tahap masing-masing sembilan "
                  "puluh delapan persen terdengar bagus. Totalnya cuma sekitar sembilan puluh empat persen. "
                  "Tahap mana di lini Anda diam-diam menurunkan total?",
    },
    {
        "key": "p05", "num": 5, "title": "PPM, DPMO & Targets",
        "points": [("PPM: defective units per million", "PPM menghitung"),
                   ("DPMO: defects per million opportunities", "DPMO menghitung"),
                   ("Report sample size and scope", "Selalu laporkan ukuran sampel"),
                   ("Never compare PPM with DPMO", "Dan jangan pernah bandingkan")],
        "example": "Priya found 25 bad phones in 50,000 = 500 PPM.",
        "example_cue": "Priya menemukan dua puluh lima",
        "script": "Tingkat cacat butuh penyebut yang tepat. PPM menghitung unit cacat per sejuta. DPMO "
                  "menghitung cacat per sejuta peluang. Jadi tentukan dulu peluang tiap unit. Priya "
                  "menemukan dua puluh lima ponsel cacat dari lima puluh ribu. Itu lima ratus PPM. Selalu "
                  "laporkan ukuran sampel dan cakupan. Dan jangan pernah bandingkan PPM dengan DPMO. Nah, "
                  "bagaimana agar cacat tak terjadi?",
    },
    {
        "key": "p06", "num": 6, "title": "Quality at Source",
        "points": [("Every operation owns its output", "tiap operasi memiliki"),
                   ("Next station = your customer", "Anggap stasiun berikutnya"),
                   ("Check inputs and setup, follow the SOP", "Cek input"),
                   ("Wrong? Stop, segregate, escalate", "Jika ada yang janggal")],
        "example": "Set-top box line: operators check the thermal pad and screw torque before a unit moves "
                   "on.",
        "example_cue": "Di lini set-top box",
        "script": "Kualitas di sumber berarti tiap operasi memiliki hasilnya sendiri. Anggap stasiun "
                  "berikutnya pelanggan Anda. Cek input dan setup dulu, lalu ikuti SOP terkini. Jika ada "
                  "yang janggal, stop, pisahkan, eskalasi. Jangan teruskan. Di lini set-top box sebelah, "
                  "operator mengecek thermal pad dan torsi sekrup sebelum unit lanjut. Inspeksi belakangan "
                  "tak bisa menolong proses tak stabil. Tapi kalau orang tetap keliru?",
    },
    {
        "key": "p07", "num": 7, "title": "Poka Yoke",
        "points": [("Poka Yoke = mistake-proofing", "Artinya mistake-proofing"),
                   ("Make errors impossible, or catch them", "Bentuk, interlock, dan sensor"),
                   ("Prevention beats a warning label", "Mencegah lebih baik dari label"),
                   ("Challenge with good & bad samples", "Uji tiap alat")],
        "example": "Priya's battery-connector fixture only fits one way; the phone can't move on until the "
                   "check is recorded.",
        "example_cue": "Priya menambah fixture",
        "script": "Di sinilah Poka Yoke berperan. Artinya mistake-proofing. Bentuk, interlock, dan sensor "
                  "membuat kesalahan mustahil, atau langsung menangkapnya. Mencegah lebih baik dari label "
                  "peringatan, yang bergantung pada ingatan. Priya menambah fixture konektor baterai yang "
                  "hanya pas satu arah. Ponsel tak bisa lanjut sebelum cek tercatat. Uji tiap alat dengan "
                  "sampel baik dan buruk, tiap shift. Jadi, bila masih ada yang salah?",
    },
    {
        "key": "p08", "num": 8, "title": "Jidoka, Andon & Response",
        "points": [("Jidoka: the process stops itself", "Jidoka berarti"),
                   ("Andon makes the problem visible", "Sinyal Andon"),
                   ("Clear stop criteria, a named owner", "Perlu kriteria stop yang jelas"),
                   ("Restart only when the cause is controlled", "restart hanya saat")],
        "example": "An audio tester flags repeated channel imbalance: the line stops and suspect units are "
                   "held.",
        "example_cue": "Bayangkan tester audio",
        "script": "Jidoka berarti proses mendeteksi kelainan dan berhenti sendiri. Sinyal Andon menampakkan "
                  "masalah, agar orang yang tepat cepat bereaksi. Perlu kriteria stop yang jelas, dan "
                  "pemilik tiap panggilan Andon. Bayangkan tester audio berulang kali menandai kanal tak "
                  "seimbang. Lini berhenti, unit suspect ditahan. Fixture dicek, restart hanya saat "
                  "penyebab terkendali. Berhenti bukan kegagalan. Menutupi masalah, itulah gagal.",
    },
    {
        "key": "p09", "num": 9, "title": "Standard Work & Audits",
        "points": [("Standard work: best, safest method", "Dengan kerja standar"),
                   ("Verify the first unit after changeover", "verifikasi unit pertama"),
                   ("Layered audits confirm controls", "Lalu audit proses berlapis"),
                   ("Audit controls, not paperwork", "Audit kontrol")],
        "example": "Firmware release needs the approved image, a recipe match and a checksum.",
        "example_cue": "Di stasiun firmware",
        "script": "Bagaimana menjaga hasil baik tetap stabil? Dengan kerja standar. Yaitu metode terbaik "
                  "dan teraman saat ini, termasuk cek, setelan, keterlacakan. Tampilkan, dan verifikasi "
                  "unit pertama setelah tiap changeover. Lalu audit proses berlapis memastikan kontrol "
                  "kritis masih jalan. Audit kontrol, bukan dokumen. Di stasiun firmware, rilis butuh image "
                  "yang disetujui, resep cocok, dan checksum. Tapi seberapa stabil prosesnya sendiri?",
    },
    {
        "key": "p10", "num": 10, "title": "SPC & Process Capability",
        "points": [("SPC: normal variation vs real signals", "Ia memisahkan variasi normal"),
                   ("Cp: spread vs specification", "Cp membandingkan"),
                   ("Cpk: also checks centering", "Cpk juga mengecek"),
                   ("Only with a stable process & calibrated gauge", "Keduanya hanya bermakna")],
        "example": "Screw torque on Priya's line: tight, centered variation gives Cpk ≈ 1.33. That's "
                   "capable.",
        "example_cue": "Ambil torsi sekrup",
        "script": "Statistical Process Control menjawabnya. Ia memisahkan variasi normal dari sinyal nyata "
                  "yang perlu tindakan. Cp membandingkan sebaran proses dengan spesifikasi. Cpk juga "
                  "mengecek apakah proses terpusat. Keduanya hanya bermakna jika proses stabil dan alat "
                  "ukur terkalibrasi. Ambil torsi sekrup di lini Priya. Dengan variasi sempit dan terpusat, "
                  "Cpk sekitar satu koma tiga tiga. Artinya mampu. Tapi bagaimana melihat risiko datang?",
    },
    {
        "key": "p11", "num": 11, "title": "PFMEA & Control Plans",
        "points": [("PFMEA: how each step can fail, and why", "Ia bertanya bagaimana tiap tahap"),
                   ("Control Plan turns it into real checks", "Control Plan menjadikannya"),
                   ("Method · frequency · owner · reaction", "Tiap cek punya metode"),
                   ("Update both after real failures", "Perbarui keduanya")],
        "example": "Missing insulation pad can cause a short → presence interlock + stop-and-hold rule.",
        "example_cue": "Di perangkat audio",
        "script": "Pakai Process FMEA. Ia bertanya bagaimana tiap tahap bisa gagal, kenapa, dan apa "
                  "pencegah atau pendeteksinya. Control Plan menjadikannya cek nyata. Tiap cek punya "
                  "metode, frekuensi, pemilik, reaksi. Di perangkat audio, pad insulasi hilang bisa memicu "
                  "korsleting. Maka FMEA menetapkan interlock keberadaan dan aturan stop-tahan yang jelas. "
                  "Perbarui keduanya tiap kegagalan nyata mengajari.",
    },
    {
        "key": "p12", "num": 12, "title": "Root Cause Analysis",
        "points": [("Define the problem precisely", "dimulai dengan mendefinisikan"),
                   ("Contain suspect stock first", "Amankan dulu stok"),
                   ("Facts, five whys, controlled tests", "Lalu pakai fakta"),
                   ("Why did it happen? Why wasn't it stopped?", "Perbaikan harus menjawab")],
        "example": "Priya's team traced their charging failures to loose connector seating.",
        "example_cue": "Tim Priya melacak",
        "script": "Kegagalan mengajari, jika digali dengan benar. Root Cause Analysis dimulai dengan "
                  "mendefinisikan masalah secara tepat. Amankan dulu stok suspect. Lalu pakai fakta, lima "
                  "mengapa, dan uji terkendali, bukan asumsi. Perbaikan harus menjawab dua hal. Kenapa "
                  "cacat terjadi? Dan kenapa kontrol kita tak mencegahnya? Tim Priya melacak gagal charging "
                  "ke konektor longgar. Mari lihat lanjutannya.",
    },
    {
        "key": "p13", "num": 13, "title": "Case Study: Mobile Phone",
        "points": [("1,200 of 40,000 failed: 3%", "Seribu dua ratus dari empat puluh"),
                   ("Data split by lot, fixture, station, shift", "Tim memilah data"),
                   ("Keyed fixture + automatic seating check", "Jadi mereka mencoba"),
                   ("FMEA and SOP updated", "Mereka memperbarui FMEA")],
        "example": "Failures fell to 0.5% — an 83% reduction.",
        "example_cue": "Kegagalan turun ke setengah",
        "script": "Ini kasus Priya. Seribu dua ratus dari empat puluh ribu ponsel gagal uji charging "
                  "pertama. Itu tingkat gagal tiga persen. Tim memilah data per lot konektor, fixture, "
                  "stasiun, dan shift. Polanya mengarah ke fixture. Jadi mereka mencoba fixture berkunci "
                  "dengan cek pemasangan otomatis. Kegagalan turun ke setengah persen. Itu turun delapan "
                  "puluh tiga persen. Apa yang membuatnya awet? Mereka memperbarui FMEA dan SOP.",
    },
    {
        "key": "p14", "num": 14, "title": "Set-Top Box & Audio",
        "points": [("Same thinking, tailored controls", "Cukup sesuaikan kontrolnya"),
                   ("Set-top box: firmware matched to SKU", "Jadi cocokkan firmware"),
                   ("Audio: keyed connectors, golden units", "Konektor berkunci dan cek golden-unit"),
                   ("Packing: serial matched to carton", "Saat packing")],
        "example": "Set-top box: firmware, power, labels. Audio: polarity, sealing, channel balance.",
        "example_cue": "Cacat set-top box sering",
        "script": "Cara pikir ini berlaku di tiap keluarga produk. Cukup sesuaikan kontrolnya. Cacat "
                  "set-top box sering soal firmware, daya, dan label. Jadi cocokkan firmware ke SKU, dan "
                  "blokir flashing salah. Perangkat audio gagal di polaritas speaker, sealing, balans "
                  "kanal. Konektor berkunci dan cek golden-unit mengatasinya. Saat packing, sistem "
                  "mencocokkan serial dan karton. Apa yang Anda lindungi dulu di lini Anda?",
    },
    {
        "key": "p15", "num": 15, "title": "KPIs & 90-Day Roadmap",
        "points": [("Lagging: FPY, PPM, cost of poor quality", "Pantau hasil lagging"),
                   ("Leading: challenge tests, audit scores", "Juga kontrol leading"),
                   ("Days 1–30: baseline and contain", "Tiga puluh hari pertama"),
                   ("Days 31–60: root causes, pilot Poka Yoke", "Tiga puluh berikutnya"),
                   ("Days 61–90: verify gains, deploy everywhere", "Tiga puluh terakhir")],
        "example": "Last 30 days: verify the gains and deploy them on every line.",
        "example_cue": "Tiga puluh terakhir",
        "script": "Terakhir, masukkan ke manajemen harian. Pantau hasil lagging: FPY, PPM, dan biaya "
                  "kualitas buruk. Juga kontrol leading: uji tantang interlock dan skor audit. Ini rencana "
                  "sederhana sembilan puluh hari. Tiga puluh hari pertama, buat baseline dan containment. "
                  "Tiga puluh berikutnya, cari akar masalah dan pilot Poka Yoke. Tiga puluh terakhir, "
                  "verifikasi hasil, terapkan di semua lini.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Every defect preventable", "icon": "shield", "with": 0},
        {"label": "Right the first time", "icon": "check", "tone": "good", "with": 1},
        {"label": "Design the process", "icon": "gear", "with": 2},
        {"label": "A discipline", "icon": "clipboard", "with": 3}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Connector seated?", "icon": "sensor", "with": "example"},
            {"label": "Then electrical test", "icon": "test", "tone": "good", "with": "example"}]}},
    "p02": {"type": "timeline", "items": [
        {"label": "Quality = meeting requirements", "sub": "Crosby, 1960s", "icon": "clipboard", "with": 0},
        {"label": "Built-in quality, mistake-proofing", "sub": "Modern Lean", "icon": "key", "with": 1},
        {"label": "Fix the system, not the person", "sub": "Today", "icon": "gear", "with": 2}]},
    "p03": {"type": "icons", "items": [
        {"label": "Internal", "sub": "Scrap, rework, retest", "icon": "trash", "tone": "bad", "with": 0},
        {"label": "External", "sub": "Warranty, returns", "icon": "box", "tone": "bad", "with": 1},
        {"label": "Hidden", "sub": "Delays, handling, capacity", "icon": "clock", "tone": "bad", "with": 2}],
        "then": {"type": "stat", "value": 32000, "prefix": "₹", "icon": "wrench", "label": "of direct rework",
                 "unit": "400 phones reworked in one month", "with": "example"}},
    "p04": {"type": "icons", "items": [
        {"label": "First Time Right", "sub": "No correction at all", "icon": "check", "with": 0},
        {"label": "First Pass Yield", "sub": "Pass a step first time", "icon": "test", "with": 1},
        {"label": "Rolled Throughput Yield", "sub": "Multiply every step", "icon": "sequence", "with": 2}],
        "then": {"type": "bars", "label": "", "note": "98% × 98% × 98% ≈ 94%", "suffix": "%", "with": "example", "items": [
            {"label": "Stage 1", "value": 98, "with": "example"},
            {"label": "Stage 2", "value": 98, "with": "example"},
            {"label": "Stage 3", "value": 98, "with": "example"},
            {"label": "Together", "value": 94, "tone": "bad", "with": "example"}]}},
    "p05": {"type": "versus", "items": [
        {"label": "PPM", "sub": "Defective units per million", "icon": "count", "with": 0},
        {"label": "DPMO", "sub": "Defects per million opportunities", "icon": "search", "with": 1}],
        "then": {"type": "stat", "value": 500, "suffix": " PPM", "icon": "count", "label": "25 bad phones in 50,000",
                 "unit": "Always report sample size and scope", "with": "example"}},
    "p06": {"type": "flow", "items": [
        {"label": "Own your output", "icon": "hand", "with": 0},
        {"label": "Next station = customer", "icon": "person", "with": 1},
        {"label": "Inputs, setup, SOP", "icon": "clipboard", "with": 2},
        {"label": "Stop, segregate, escalate", "icon": "warning", "tone": "bad", "with": 3}]},
    "p07": {"type": "ladder", "top": "STRONGEST", "bottom": "WEAKEST", "items": [
        {"label": "Make it impossible", "icon": "key", "with": 1},
        {"label": "Catch it instantly", "icon": "sensor", "with": 1},
        {"label": "Warning label", "icon": "warning", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Fixture fits one way", "icon": "shape", "with": "example"},
            {"label": "Check recorded", "icon": "clipboard", "with": "example"},
            {"label": "Only then the phone moves on", "icon": "check", "tone": "good", "with": "example"}]}},
    "p08": {"type": "flow", "items": [
        {"label": "Abnormality detected", "sub": "Jidoka", "icon": "sensor", "with": 0},
        {"label": "Andon: make it visible", "icon": "warning", "with": 1},
        {"label": "Stop, hold suspects", "icon": "lock", "tone": "bad", "with": "example"},
        {"label": "Restart when controlled", "icon": "check", "tone": "good", "with": 3}]},
    "p09": {"type": "doc", "items": [
        {"label": "Standard work · Firmware station", "icon": "label", "with": 0},
        {"label": "First unit verified after changeover", "icon": "check", "with": 1},
        {"label": "Approved image + recipe match", "icon": "chip", "with": "example"},
        {"label": "Checksum before release", "icon": "lock", "with": "example"},
        {"label": "Layered audit: controls, not paperwork", "icon": "search", "with": 3}]},
    "p10": {"type": "icons", "items": [
        {"label": "Noise vs real signal", "icon": "wave", "with": 0},
        {"label": "Cp: spread vs spec", "icon": "scale", "with": 1},
        {"label": "Cpk: centered too", "icon": "pin", "with": 2},
        {"label": "Stable process, calibrated gauge", "icon": "gear", "with": 3}],
        "then": {"type": "stat", "value": 1.33, "decimals": 2, "icon": "screw", "label": "Cpk on screw torque",
                 "unit": "Tight, centered variation: capable", "with": "example"}},
    "p11": {"type": "flow", "items": [
        {"label": "PFMEA: how it can fail", "icon": "search", "with": 0},
        {"label": "Control Plan: real checks", "icon": "clipboard", "with": 1},
        {"label": "Method · frequency · owner · reaction", "icon": "person", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Missing insulation pad", "sub": "Can cause a short", "icon": "warning", "tone": "bad", "with": "example"},
            {"label": "Presence interlock", "icon": "sensor", "with": "example"},
            {"label": "Stop-and-hold rule", "icon": "lock", "tone": "good", "with": "example"}]}},
    "p12": {"type": "flow", "items": [
        {"label": "Define precisely", "icon": "clipboard", "with": 0},
        {"label": "Contain suspect stock", "icon": "lock", "with": 1},
        {"label": "Facts, five whys, tests", "icon": "test", "with": 2},
        {"label": "Why made? Why not stopped?", "icon": "search", "tone": "good", "with": 3}]},
    "p13": {"type": "stat", "value": 3, "suffix": "%", "icon": "power", "label": "failed the first charging test",
            "unit": "1,200 of 40,000 phones", "with": 0,
            "then": {"type": "compare", "before": {"label": "Before", "value": 3}, "after": {"label": "After", "value": 0.5},
                     "decimals": 1, "suffix": "%", "unit": "phones failing the first charging test",
                     "note": "An 83% reduction", "with": "example"}},
    "p14": {"type": "icons", "items": [
        {"label": "Set-top box", "sub": "Firmware matched to SKU", "icon": "chip", "with": 1},
        {"label": "Audio", "sub": "Keyed connectors, golden units", "icon": "wave", "with": 2},
        {"label": "Packing", "sub": "Serial matched to carton", "icon": "barcode", "with": 3}]},
    "p15": {"type": "timeline", "items": [
        {"label": "Baseline and contain", "sub": "Days 1–30", "icon": "lock", "with": 2},
        {"label": "Root causes, pilot Poka Yoke", "sub": "31–60", "icon": "search", "with": 3},
        {"label": "Verify gains, deploy everywhere", "sub": "61–90", "icon": "chartUp", "with": 4}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "970 of 1,000 units pass the first test with no rework. What is the First Pass Yield?",
        "options": ["3%", "97%", "9.7 per unit"],
        "correct": 1,
        "explanation": "FPY = first-pass accepted ÷ total = 970 ÷ 1,000 = 97%. It counts only the units that "
                       "passed the first time, with no rework.",
        "q_script": "Cek cepat. Sembilan ratus tujuh puluh dari seribu unit lolos uji pertama, tanpa rework. "
                    "Berapa First Pass Yield-nya? Pikirkan sejenak.",
        "a_script": "Sembilan puluh tujuh persen. First Pass Yield hanya menghitung unit yang lolos pertama "
                    "kali, dibagi total.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "An audio line finds reversed speaker polarity on 30 units this shift. What should the "
                    "team do FIRST?",
        "options": ["Retrain the operator and carry on", "Stop, contain suspect units, then find the root cause",
                    "Add a warning label to the speaker", "Increase final inspection"],
        "correct": 1,
        "explanation": "Contain first: stop and hold suspect units back to the last good point. Then find the "
                       "root cause and prevent it, e.g. with a keyed polarity connector. Blame, labels and extra "
                       "inspection don't stop it recurring.",
        "q_script": "Satu lagi, skenario. Lini audio menemukan polaritas speaker terbalik pada tiga puluh "
                    "unit shift ini. Apa yang tim lakukan dulu? Coba pikirkan.",
        "a_script": "Stop dan amankan dulu unit suspect. Lalu cari akar masalah dan cegah, misal dengan "
                    "konektor polaritas berkunci. Menyalahkan, label, dan inspeksi ekstra takkan mencegah "
                    "terulang.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
