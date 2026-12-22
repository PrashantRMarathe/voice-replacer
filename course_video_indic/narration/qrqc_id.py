"""qrqc in Indonesian, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Indonesian neural female voice (id-ID-GadisNeural).

  bash tools/build_hindi.sh qrqc_id --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "qr_id"
NAME = "qrqc_id"
LANG = "id"
VOICE = "id-ID-GadisNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Indonesian script for the voice. Longest first.
SPOKEN = {
    "Root Cause Analysis": "rut kos analisis",
    "QRQC": "ki er ki ce",
    "FMEA": "ef em e a",
    "5W2H": "lima we dua ha",
    "MES": "em e es",
    "SKU": "es ka u",
    "SOP": "es o pe",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Jam sepuluh. Kamera mulai gagal uji fokus. Seseorang mereset tester, lini jalan terus. "
    "Siang hari, satu shift penuh kamera tersangka menuju gudang. Pernah mengalaminya? Di "
    "pelajaran ini, Anda belajar QRQC, kontrol mutu respons cepat. Anda akan bereaksi dalam "
    "menit, lindungi pelanggan, dan tetap temukan penyebab nyata. Kita ikuti Farhan, pimpinan "
    "mutu di pabrik kamera."
)
OUTRO_SCRIPT = (
    "Jadi, ingat tiga hal. Bereaksi cepat, tapi dengan bukti. Bendung dulu, dan cocokkan tiap "
    "unit tersangka. Dan tutup isu hanya saat perbaikan terbukti di produksi nyata. Ini tugas "
    "Anda minggu ini. Tulis tiga puluh menit pertama rencana reaksi Anda untuk satu cacat "
    "kritis. Kerja bagus, pelajaran selesai. Berikutnya, Anda akan dalami Root Cause "
    "Analysis."
)

# Each page: title, 2-5 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What QRQC Is",
        "points": [("Detect it and make it visible", "Anda mendeteksinya"),
                   ("Contain it to protect the customer", "Anda membendungnya"),
                   ("Find the cause with facts, prove the fix", "Lalu Anda cari penyebab"),
                   ("Speed never replaces evidence", "Kecepatan penting")],
        "example": "Line 4: QRQC starts by isolating the work order — not by resetting the tester.",
        "example_cue": "Di Lini empat milik Farhan",
        "script": "Ini inti idenya. QRQC artinya kontrol mutu respons cepat. Cara disiplin bereaksi pada "
                  "masalah. Anda mendeteksinya dan membuatnya terlihat. Anda membendungnya, demi lindungi "
                  "pelanggan. Lalu Anda cari penyebab dengan fakta, dan buktikan perbaikannya. Kecepatan "
                  "penting, tapi tak ganti bukti. Di Lini empat milik Farhan, QRQC mulai dengan isolasi "
                  "work order. Bukan mereset tester. Jadi apa dasar cara ini?",
    },
    {
        "key": "p02", "num": 2, "title": "Core Principles",
        "points": [("Real place, real parts", "Pergi ke tempat nyata"),
                   ("Verified facts, never blame", "Pakai fakta terverifikasi"),
                   ("React at once to customer or safety risk", "Bereaksi seketika"),
                   ("Containment ≠ permanent fix", "Dan pisahkan pembendungan sementara")],
        "example": "Farhan's huddle starts with the failed camera on the table, next to its records.",
        "example_cue": "Rapat Farhan dimulai",
        "script": "QRQC lahir dari mutu pemasok otomotif. Ia punya beberapa prinsip. Pergi ke tempat nyata, "
                  "lihat part nyata. Pakai fakta terverifikasi, bukan opini atau salahkan orang. Bereaksi "
                  "seketika pada risiko pelanggan atau keselamatan. Dan pisahkan pembendungan sementara "
                  "dari perbaikan permanen. Rapat Farhan dimulai dengan kamera gagal di meja, dekat "
                  "catatannya. Meja Anda berisi apa?",
    },
    {
        "key": "p03", "num": 3, "title": "Three Escalation Levels",
        "points": [("Level 1: line or shift reacts", "Di level satu"),
                   ("Level 2: cross-functional team", "Di level dua"),
                   ("Level 3: plant leaders, customer", "Di level tiga"),
                   ("Escalate at once: safety, repeat escape", "Eskalasi segera")],
        "example": "Your site sets the escalation timings, based on risk.",
        "example_cue": "Situs Anda menetapkan waktunya",
        "script": "Sistem QRQC yang baik punya tiga level. Di level satu, lini atau shift deteksi masalah, "
                  "berhenti atau pisahkan, dan catat bukti. Di level dua, tim lintas fungsi selidiki dan "
                  "bertindak. Di level tiga, manajemen tambah sumber daya, atau hubungi pelanggan. Eskalasi "
                  "segera untuk keselamatan, atau lolos ulang. Situs Anda menetapkan waktunya, menurut "
                  "risiko. Apa terjadi di menit awal?",
    },
    {
        "key": "p04", "num": 4, "title": "The First 30 Minutes",
        "points": [("0–5 min: detect, find station & lot, isolate", "Dalam lima menit pertama"),
                   ("Then: tell lead & Quality, keep samples", "Lalu, beri tahu ketua shift"),
                   ("Then: find the last known good point", "Lalu cari titik baik terakhir"),
                   ("By 30 min: quarantine, record, assign", "Di menit ketiga puluh")],
        "example": "Never restart a critical process on a verbal okay.",
        "example_cue": "jangan pernah jalankan lagi proses kritis",
        "script": "Setengah jam awal menentukan. Dalam lima menit pertama, deteksi, temukan stasiun dan "
                  "lot, hentikan atau isolasi aliran. Lalu, beri tahu ketua shift dan Quality, simpan "
                  "sampel gagal dan baik. Lalu cari titik baik terakhir. Di menit ketiga puluh, karantina "
                  "stok tersangka, catat jumlah, pemilik. Dan jangan pernah jalankan lagi proses kritis "
                  "atas oke lisan. Siapa Anda telepon dulu?",
    },
    {
        "key": "p05", "num": 5, "title": "5W2H: Define the Problem",
        "points": [("What, where, when, who", "Apa yang gagal, di mana"),
                   ("How detected, how many", "bagaimana terdeteksi"),
                   ("Confirmed rejects vs suspect population", "Pisahkan reject pasti")],
        "example": "Line 4: 24 of 800 cameras failed focus between 10:00 and noon, right after a lens "
                   "fixture changeover.",
        "example_cue": "Di Lini empat, dua puluh empat",
        "script": "Pernyataan masalah yang tajam mencegah Anda kejar hal salah. Pakai 5W2H. Apa yang gagal, "
                  "di mana, kapan, siapa yang lihat, bagaimana terdeteksi, dan berapa. Pisahkan reject "
                  "pasti dari populasi tersangka. Ini pernyataan Farhan. Di Lini empat, dua puluh empat "
                  "dari delapan ratus kamera gagal fokus pagi itu. Mulai tepat setelah changeover fixture "
                  "lensa. Itu sudah menunjuk ke satu arah. Tapi pertama, unit tersangkanya?",
    },
    {
        "key": "p06", "num": 6, "title": "Containment & Reconciliation",
        "points": [("Find the suspect scope", "Temukan lingkup tersangka"),
                   ("Hold it: physically and in the system", "Tahan stok itu"),
                   ("Screen based on risk", "Saring sesuai risiko"),
                   ("Reconcile every unit", "Lalu cocokkan tiap unit")],
        "example": "2,000 suspect cameras: screened good + failed + waiting must add up exactly. No unit may "
                   "disappear.",
        "example_cue": "Farhan punya dua ribu",
        "script": "Pembendungan adalah penghalang, bukan obat. Temukan lingkup tersangka menurut nomor "
                  "seri, work order, dan shift. Tahan stok itu, secara fisik dan di sistem. Saring sesuai "
                  "risiko. Lalu cocokkan tiap unit. Farhan punya dua ribu kamera tersangka. Sebagian besar "
                  "lolos, sebagian gagal, sisanya menunggu. Angkanya harus pas. Tak boleh ada unit hilang "
                  "begitu saja. Di mana tim memantau semua ini?",
    },
    {
        "key": "p07", "num": 7, "title": "The QRQC Board & Huddle",
        "points": [("Risk, containment, cause, action, owner, date", "Tiap isu menunjukkan"),
                   ("Red open · amber verifying · green proven", "Merah untuk terbuka"),
                   ("Bring real samples and trend charts", "Bawa sampel nyata"),
                   ("Nothing 'done' without proof", "waspadai rapat pura-pura")],
        "example": "Farhan's 15-minute huddle: new problems, then containment, then actions and escalations.",
        "example_cue": "Farhan memimpin rapat lima belas menit",
        "script": "Papan QRQC adalah pusat kendali. Tiap isu menunjukkan risiko, pembendungan, penyebab, "
                  "tindakan, pemilik, tenggat. Merah untuk terbuka, kuning untuk verifikasi, hijau hanya "
                  "untuk tutup terbukti. Farhan memimpin rapat lima belas menit di papan tiap shift. "
                  "Masalah baru dulu, lalu pembendungan, tindakan, eskalasi. Bawa sampel nyata dan grafik "
                  "tren. Dan waspadai rapat pura-pura. Ada yang beres tanpa bukti?",
    },
    {
        "key": "p08", "num": 8, "title": "Root Cause with Evidence",
        "points": [("Five whys = a hypothesis, not proof", "Rantai lima kenapa"),
                   ("Reproduce the failure safely", "Ulangi kegagalan"),
                   ("Brainstorm across the 6M", "Curah gagasan penyebab"),
                   ("Happened · escaped · system allowed", "Cari tiga penyebab")],
        "example": "A fishbone alone isn't enough: each competing idea has to be tested.",
        "example_cue": "Lalu uji gagasan yang bersaing",
        "script": "Kini cari akar penyebab, pakai bukti. Rantai lima kenapa adalah hipotesis, bukan bukti. "
                  "Ulangi kegagalan dengan aman bila bisa. Curah gagasan penyebab: orang, mesin, metode, "
                  "material, pengukuran, dan lingkungan. Lalu uji gagasan yang bersaing. Cari tiga "
                  "penyebab. Kenapa terjadi, kenapa lolos, dan apa di sistem yang izinkan keduanya. Tahu "
                  "kenapa fishbone saja kurang?",
    },
    {
        "key": "p09", "num": 9, "title": "Corrective Action & Change Control",
        "points": [("Fix how it happened and how it escaped", "Atasi cara terjadinya"),
                   ("Engineered controls over reminders", "Utamakan kontrol rekayasa"),
                   ("Check cycle time, safety, false rejects", "Cek dampaknya"),
                   ("Update FMEA, SOP, training", "Lalu perbarui FMEA")],
        "example": "A verbal 'check the fixture' became a scan: each fixture linked to its approved recipe.",
        "example_cue": "Di lini Farhan",
        "script": "Kini perbaiki tiap penyebab yang terbukti. Atasi cara terjadinya, dan cara lolosnya. "
                  "Utamakan kontrol rekayasa, seperti fixture berkunci dan interlock pindai, bukan "
                  "pengingat. Cek dampaknya pada cycle time, keselamatan, dan reject palsu. Lalu perbarui "
                  "FMEA, SOP, dan pelatihan. Di lini Farhan, instruksi lisan cek fixture jadi pindaian. "
                  "Tiap fixture kini tertaut ke resep resminya. Kapan bisa ditutup?",
    },
    {
        "key": "p10", "num": 10, "title": "Closure Criteria",
        "points": [("Installed ≠ proven", "Memasang perbaikan"),
                   ("Challenge: good, bad, borderline parts", "uji dengan part baik"),
                   ("Across shifts, models, changeovers", "Cek lintas shift"),
                   ("Every suspect unit decided, then sign-off", "Pastikan tiap unit tersangka")],
        "example": "Farhan's rule: ten production days with no repeat before the board turns green.",
        "example_cue": "Farhan menunggu sepuluh",
        "script": "Ini jebakannya. Memasang perbaikan tak sama dengan membuktikannya. Untuk menutup, uji "
                  "dengan part baik, part buruk, dan part batas. Cek lintas shift, model, dan changeover. "
                  "Pantau kekambuhan dan yield selama periode tertentu. Pastikan tiap unit tersangka punya "
                  "keputusan. Lalu Quality dan pemilik setuju. Farhan menunggu sepuluh hari produksi tanpa "
                  "ulang. Baru papan jadi hijau. Bagaimana mengukur semua ini?",
    },
    {
        "key": "p11", "num": 11, "title": "QRQC KPIs",
        "points": [("Response time: detection → containment", "Waktu respons dihitung"),
                   ("Containment coverage %", "Cakupan pembendungan adalah"),
                   ("First pass yield and defect rate", "Pantau first pass yield"),
                   ("On-time action closure", "ukur penutupan tindakan")],
        "example": "95% of suspect units found = not done: 5% are still out there.",
        "example_cue": "Jika Anda temukan",
        "script": "Pakai ukuran yang seimbang. Waktu respons dihitung dari deteksi ke pembendungan efektif "
                  "pertama. Cakupan pembendungan adalah porsi unit tersangka yang terdata. Pantau first "
                  "pass yield dan tingkat cacat. Dan ukur penutupan tindakan tepat waktu. Ini yang halus. "
                  "Jika Anda temukan sembilan puluh lima persen unit tersangka, Anda belum selesai. Lima "
                  "persen masih di luar. Siap kasus Farhan?",
    },
    {
        "key": "p12", "num": 12, "title": "Case Study: Focus Failure",
        "points": [("24 of 800 fail focus vs < 0.5% normal", "Setelah changeover"),
                   ("Hold work order + output since last good setup", "Farhan menahan work order"),
                   ("Compare fixture, recipe, focus trend", "Tim membandingkan"),
                   ("Test the recipe hypothesis", "Hipotesis mereka")],
        "example": "The wrong focus recipe reproduced the failure on controlled samples. Only then was it "
                   "called the cause.",
        "example_cue": "Lalu mereka mengujinya",
        "script": "Ini kisah lengkapnya. Setelah changeover, dua puluh empat dari delapan ratus kamera "
                  "gagal fokus. Tingkat normal di bawah setengah persen. Farhan menahan work order, dan "
                  "semua sejak setup baik terakhir. Tim membandingkan catatan fixture, versi resep, dan "
                  "tren fokus. Hipotesis mereka: resep fokus yang salah. Lalu mereka mengujinya pada sampel "
                  "terkendali, dan kegagalan terulang. Baru itu disebut penyebab. Akankah tim Anda "
                  "menunggu?",
    },
    {
        "key": "p13", "num": 13, "title": "Case Study: Label Mismatch",
        "points": [("Carton label ≠ device inside", "Karton perekam video"),
                   ("Hold the pallet, match every serial", "Tim menahan palet"),
                   ("Trace scans and printer jobs", "Lalu mereka melacak"),
                   ("Force serial-to-SKU match, log bypasses", "Jadi perbaikannya memaksa")],
        "example": "Root cause: the MES match was switched off during a printer fault, and nobody logged it.",
        "example_cue": "Pencocokan MES dimatikan",
        "script": "Ini kasus kedua, dari packing. Karton perekam video menunjukkan SKU yang salah. Produk "
                  "di dalamnya bekerja sempurna. Tapi pelanggan tetap dapat barang salah. Tim menahan "
                  "palet, mencocokkan tiap nomor seri dengan labelnya. Lalu mereka melacak pindaian dan job "
                  "printer. Pencocokan MES dimatikan saat printer rusak. Tak ada yang mencatat. Jadi "
                  "perbaikannya memaksa cocok seri-ke-SKU sebelum cetak, dan catat tiap bypass. Anda akan "
                  "cari di sana?",
    },
    {
        "key": "p14", "num": 14, "title": "90-Day Deployment",
        "points": [("Pilot one high-risk area first", "Mulai dengan satu area pilot berisiko tinggi"),
                   ("Days 1–30: triggers, levels, board", "Di tiga puluh hari pertama"),
                   ("Days 31–60: train leaders, run huddles", "Di tiga puluh berikutnya"),
                   ("Days 61–90: audit, link to FMEA, expand", "Di tiga puluh terakhir")],
        "example": "Roll out QRQC like an operating system, not a standalone form.",
        "example_cue": "terapkan QRQC seperti sistem operasi",
        "script": "Kini, terapkan QRQC seperti sistem operasi, bukan formulir lepas. Mulai dengan satu area "
                  "pilot berisiko tinggi, stabilkan metodenya. Di tiga puluh hari pertama, tetapkan pemicu, "
                  "level, papan. Di tiga puluh berikutnya, latih pimpinan lini, jalankan rapat. Di tiga "
                  "puluh terakhir, audit tindakan, kaitkan ke FMEA, perluas ke lini lain. Siapa pegang apa?",
    },
    {
        "key": "p15", "num": 15, "title": "The Issue Record & Roles",
        "points": [("Plant head sponsors", "Kepala pabrik mensponsori"),
                   ("Quality owns the method", "Quality memegang metode"),
                   ("Production owns the reaction", "Produksi memegang"),
                   ("Engineering owns the technical fixes", "Dan Engineering memegang"),
                   ("One record for every issue", "Simpan satu catatan")],
        "example": "The test: could someone rebuild the whole event from your record alone?",
        "example_cue": "Bisakah orang menyusun ulang",
        "script": "Kepala pabrik mensponsori. Quality memegang metode. Produksi memegang reaksi langsung. "
                  "Dan Engineering memegang perbaikan teknis. Simpan satu catatan per isu. Isinya masalah, "
                  "foto, dan rentang tersangka. Isinya pembendungan dan rekonsiliasi, penyebab, tindakan, "
                  "dan bukti. Ini ujiannya. Bisakah orang menyusun ulang seluruh kejadian dari catatan Anda "
                  "saja? Bereaksi cepat, tapi selalu tutup dengan bukti.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "flow", "items": [
        {"label": "Detect, make it visible", "icon": "sensor", "with": 0},
        {"label": "Contain: protect the customer", "icon": "lock", "with": 1},
        {"label": "Cause with facts, prove the fix", "icon": "search", "tone": "good", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Reset the tester", "sub": "and run on", "icon": "power"},
            {"label": "Isolate the work order", "sub": "QRQC starts here", "icon": "lock"}]}},
    "p02": {"type": "icons", "items": [
        {"label": "Real place, real parts", "icon": "walk"}, {"label": "Facts, never blame", "icon": "search"},
        {"label": "React at once", "icon": "warning"}, {"label": "Containment is not the fix", "icon": "lock"}]},
    "p03": {"type": "flow", "items": [
        {"label": "Level 1: line or shift", "sub": "Stop, segregate, log", "icon": "person", "with": 0},
        {"label": "Level 2: cross-functional team", "sub": "Investigate and act", "icon": "gear", "with": 1},
        {"label": "Level 3: plant leaders", "sub": "Resources, the customer", "icon": "shield", "with": 2}]},
    "p04": {"type": "timeline", "items": [
        {"label": "Detect, find station and lot, isolate", "sub": "0–5", "span": 5, "icon": "sensor"},
        {"label": "Tell the lead and Quality, keep samples", "sub": "Next", "span": 8, "icon": "person"},
        {"label": "Find the last known good point", "sub": "Then", "span": 7, "icon": "search"},
        {"label": "Quarantine, record, assign", "sub": "By 30", "span": 10, "icon": "lock"}]},
    "p05": {"type": "icons", "items": [
        {"label": "What, where, when, who", "icon": "search", "with": 0},
        {"label": "How detected, how many", "icon": "count", "with": 1},
        {"label": "Rejects vs suspects", "icon": "stack", "with": 2}],
        "then": {"type": "stat", "value": 24, "suffix": " / 800", "icon": "camera", "label": "cameras failed focus",
                 "unit": "10:00 to noon, right after a lens fixture changeover", "with": "example"}},
    "p06": {"type": "icons", "items": [
        {"label": "Find the scope", "icon": "search"}, {"label": "Hold it", "icon": "lock"},
        {"label": "Screen by risk", "icon": "test"}, {"label": "Reconcile", "icon": "count"}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "2,000 suspect cameras", "icon": "stack", "with": "example"},
            {"label": "Good + failed + waiting", "icon": "count", "with": "example"},
            {"label": "= 2,000: none missing", "icon": "check", "tone": "good", "with": "example"}]}},
    "p07": {"type": "icons", "items": [
        {"label": "Open", "icon": "warning", "tone": "bad", "with": 1},
        {"label": "Verifying", "icon": "clock", "with": 1},
        {"label": "Proven", "sub": "Only then: green", "icon": "check", "tone": "good", "with": 1}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "New problems", "icon": "warning", "with": "example"},
            {"label": "Containment", "icon": "lock", "with": "example"},
            {"label": "Actions, escalations", "icon": "sequence", "with": "example"}]}},
    "p08": {"type": "icons", "items": [
        {"label": "People", "icon": "person", "with": 2}, {"label": "Machine", "icon": "gear", "with": 2},
        {"label": "Method", "icon": "clipboard", "with": 2}, {"label": "Material", "icon": "box", "with": 2},
        {"label": "Measurement", "icon": "scale", "with": 2}, {"label": "Environment", "icon": "wave", "with": 2}]},
    "p09": {"type": "icons", "items": [
        {"label": "Happened + escaped", "icon": "search"}, {"label": "Engineered controls", "icon": "key"},
        {"label": "Cycle time, safety", "icon": "clock"}, {"label": "FMEA, SOP, training", "icon": "clipboard"}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "“Check the fixture”", "sub": "A verbal reminder", "icon": "person"},
            {"label": "Fixture scan", "sub": "Linked to its approved recipe", "icon": "barcode"}]}},
    "p10": {"type": "icons", "items": [
        {"label": "Installed is not proven", "icon": "cross", "tone": "bad"}, {"label": "Challenge it", "icon": "test"},
        {"label": "Across shifts, models", "icon": "sequence"}, {"label": "Every unit decided", "icon": "check"}],
        "then": {"type": "stat", "value": 10, "suffix": " days", "icon": "calendar", "label": "of production with no repeat",
                 "unit": "before the board turns green", "with": "example"}},
    "p11": {"type": "icons", "items": [
        {"label": "Response time", "icon": "clock"}, {"label": "Containment coverage", "icon": "count"},
        {"label": "Yield, defect rate", "icon": "chartUp"}, {"label": "On-time closure", "icon": "calendar"}],
        "then": {"type": "stat", "value": 5, "suffix": "%", "icon": "warning", "label": "of suspect units still out there",
                 "unit": "Finding 95% is not done", "with": "example"}},
    "p12": {"type": "flow", "items": [
        {"label": "24 of 800 fail focus", "sub": "Normal: under 0.5%", "icon": "camera", "tone": "bad", "with": 0},
        {"label": "Hold since the last good setup", "icon": "lock", "with": 1},
        {"label": "Compare fixture, recipe, trend", "icon": "search", "with": 2},
        {"label": "Wrong recipe reproduced it", "sub": "Only then: the cause", "icon": "test", "tone": "good", "with": "example"}]},
    "p13": {"type": "flow", "items": [
        {"label": "Carton label ≠ device", "icon": "label", "tone": "bad", "with": 0},
        {"label": "Hold the pallet, match serials", "icon": "lock", "with": 1},
        {"label": "MES match switched off", "sub": "During a printer fault, not logged", "icon": "warning", "tone": "bad", "with": "example"},
        {"label": "Forced serial-to-SKU match", "sub": "Every bypass logged", "icon": "barcode", "tone": "good", "with": 3}]},
    "p14": {"type": "timeline", "items": [
        {"label": "Triggers, levels, board", "sub": "Days 1–30", "icon": "clipboard", "with": 1},
        {"label": "Train leaders, run huddles", "sub": "31–60", "icon": "person", "with": 2},
        {"label": "Audit, link to FMEA, expand", "sub": "61–90", "icon": "chartUp", "with": 3}]},
    "p15": {"type": "icons", "items": [
        {"label": "Plant head", "sub": "Sponsors", "icon": "person"}, {"label": "Quality", "sub": "The method", "icon": "shield"},
        {"label": "Production", "sub": "The reaction", "icon": "wrench"}, {"label": "Engineering", "sub": "The fixes", "icon": "gear"},
        {"label": "One record", "sub": "Every issue", "icon": "clipboard"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p07",
        "question": "1,900 of 2,000 suspect units have been found and screened. Is containment complete?",
        "options": ["Yes — 95% is good enough", "No — 100 suspect units are still unaccounted for",
                    "Yes, if the fix is installed"],
        "correct": 1,
        "explanation": "Containment coverage of 95% means 5% of the suspect population is still out there. "
                       "Containment is complete only when every unit is accounted for.",
        "q_script": "Cek cepat. Seribu sembilan ratus dari dua ribu unit tersangka ditemukan dan disaring. "
                    "Pembendungan tuntas? Pikirkan sejenak.",
        "a_script": "Tidak. Seratus unit tersangka masih belum terdata. Pembendungan baru selesai jika tiap "
                    "unit ditemukan.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "Focus failures jump at test right after a fixture changeover. The tester is reset and "
                    "passes. What should happen FIRST?",
        "options": ["Keep running — the tester passed", "Isolate units since the last good setup and record the evidence",
                    "Change the fixture back and say nothing", "Wait for the end-of-day meeting"],
        "correct": 1,
        "explanation": "Protect the customer first: hold everything since the last verified setup, keep samples "
                       "and records, then investigate. Resetting the tester hides the abnormality.",
        "q_script": "Satu lagi, kali ini skenario. Gagal fokus melonjak tepat setelah changeover fixture. "
                    "Seseorang mereset tester, dan lolos. Apa yang dilakukan dulu? Coba pikirkan.",
        "a_script": "Isolasi tiap unit sejak setup baik terakhir, dan catat buktinya. Lalu selidiki. Mereset "
                    "tester hanya menyembunyikan masalah.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
