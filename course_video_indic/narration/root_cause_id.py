"""root_cause in Indonesian, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Indonesian neural female voice (id-ID-GadisNeural).

  bash tools/build_hindi.sh root_cause_id --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "rc_id"
NAME = "root_cause_id"
LANG = "id"
VOICE = "id-ID-GadisNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Indonesian script for the voice. Longest first.
SPOKEN = {
    "Root Cause Analysis": "rut kos analisis",
    "Skill Training Matrix": "skil treining metriks",
    "Poka Yoke": "Poka Yoke",
    "Ishikawa": "Isikawa",
    "Pareto": "Pareto",
    "5W2H": "lima we dua ha",
    "QRQC": "ki er ki ce",
    "FMEA": "ef em e a",
    "RCA": "er ce a",
    "DOE": "de o e",
    "MES": "em e es",
    "SOP": "es o pe",
    "SKU": "es ka u",
    "AOI": "a o i",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Tiga puluh enam kamera gagal uji fokus dalam satu pagi. Dalam sejam, tiga orang punya "
    "tiga jawaban. Fixture. Lensa. Tester. Siapa benar? Di pelajaran ini, Anda belajar Root "
    "Cause Analysis. Anda akan beralih dari gejala ke sebab yang bisa dibuktikan, dan "
    "menghentikannya. Kita ikuti Lakshmi, insinyur mutu di pabrik kamera, saat ia mencari "
    "tahu."
)
OUTRO_SCRIPT = (
    "Jadi, ingat tiga hal. Definisikan masalah dengan tajam, dan lindungi pelanggan dulu. "
    "Anggap tiap sebab hipotesis sampai uji membuktikannya. Dan perbaiki kenapa terjadi, dan "
    "kenapa lolos. Tugas Anda minggu ini. Ambil satu masalah yang sudah ditutup, dan cek "
    "apakah akar masalahnya pernah benar diuji. Kerja bagus, pelajaran selesai. Berikutnya, "
    "Skill Training Matrix."
)

# One story thread: Lakshmi's network-camera plant. Line 3: 36 of 1,200 units fail
# focus after the 10:00 changeover (3.0% vs 0.5% baseline); Line 2 has no failures.
# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What RCA Is",
        "points": [("Symptom: what you observe", "Gejala adalah"),
                   ("Mechanism: how it happened", "Mekanisme adalah"),
                   ("Root cause: controllable, with evidence", "Akar masalah adalah")],
        "example": "Blurry image = the symptom. A wrong spacer might be the cause — not confirmed until it's "
                   "tested.",
        "example_cue": "Di lini Lakshmi",
        "script": "Ini inti idenya. Root Cause Analysis adalah investigasi berbasis bukti tentang kenapa "
                  "sesuatu salah. Ia memisahkan tiga hal. Gejala adalah yang Anda amati. Mekanisme adalah "
                  "cara terjadinya. Akar masalah adalah kondisi yang bisa Anda kendalikan, didukung bukti. "
                  "Di lini Lakshmi, gambar buram itu gejala. Spacer salah mungkin sebabnya. Tapi belum "
                  "pasti sampai diuji. Di mana posisinya?",
    },
    {
        "key": "p02", "num": 2, "title": "RCA in the Quality System",
        "points": [("Detect a deviation", "Pertama, Anda deteksi"),
                   ("Contain to protect the customer", "Lalu Anda tahan"),
                   ("Investigate with real data", "Berikutnya, Anda selidiki"),
                   ("Correct, then verify over time", "Anda koreksi sebab terbukti")],
        "example": "A successful sort protects the customer — it doesn't prove the cause is gone.",
        "example_cue": "Sortir sukses melindungi",
        "script": "RCA satu mata rantai di loop tertutup. Pertama, Anda deteksi penyimpangan. Lalu Anda "
                  "tahan, demi pelanggan. Berikutnya, Anda selidiki dengan data nyata. Anda koreksi sebab "
                  "terbukti, dan cek hasilnya berkala. Ia sejajar dengan QRQC, FMEA, control plan, dan Poka "
                  "Yoke. Poin kunci. Sortir sukses melindungi pelanggan. Tapi apakah sebabnya terbukti "
                  "hilang? Sama sekali tidak.",
    },
    {
        "key": "p03", "num": 3, "title": "Define: 5W2H & Is / Is Not",
        "points": [("Sharp, measurable problem", "dimulai dengan masalah yang tajam"),
                   ("5W2H captures the facts", "Pakai 5W2H"),
                   ("Is / Is Not: where it occurs, and doesn't", "disebut Is, Is Not")],
        "example": "Line 3: 36 of 1,200 cameras failed focus after the 10:00 changeover. Line 2, another "
                   "fixture: none.",
        "example_cue": "Pernyataan Lakshmi jelas",
        "script": "Tiap RCA yang baik dimulai dengan masalah yang tajam dan terukur. Pakai 5W2H untuk "
                  "mencatat fakta. Lalu tambah pembanding ampuh, disebut Is, Is Not. Di mana masalah "
                  "terjadi, dan di mana tidak? Pernyataan Lakshmi jelas. Di Lini tiga, tiga puluh enam dari "
                  "seribu dua ratus kamera gagal fokus. Mulai setelah changeover jam sepuluh. Lini dua, "
                  "dengan fixture lain, nihil. Apa arti pembanding itu?",
    },
    {
        "key": "p04", "num": 4, "title": "Evidence & Traceability",
        "points": [("Gather evidence before changing settings", "kumpulkan bukti dulu"),
                   ("Keep failed and known-good samples", "Simpan part gagal"),
                   ("Pull MES records, test logs, alarms", "Tarik data MES"),
                   ("Record every recent change", "Catat tiap perubahan baru"),
                   ("Check gauge calibration", "Dan pastikan alat ukur")],
        "example": "Lakshmi bagged ten failed and ten good cameras before anyone touched the fixture.",
        "example_cue": "Lakshmi mengantongi sepuluh",
        "script": "Itu menunjuk ke changeover. Tapi kumpulkan bukti dulu, sebelum ada yang ubah setelan. "
                  "Simpan part gagal dan sampel pasti baik. Tarik data MES, log uji, dan alarm mesin. Catat "
                  "tiap perubahan baru, di tooling, firmware, resep, dan lot material. Dan pastikan alat "
                  "ukur terkalibrasi sebelum percaya selisih kecil. Lakshmi mengantongi sepuluh kamera "
                  "gagal dan sepuluh baik. Bisakah insinyur lain mengulang temuan dari bukti Anda?",
    },
    {
        "key": "p05", "num": 5, "title": "Pareto: Pick Your Battle",
        "points": [("Rank by count, cost or risk", "Urutkan jenis cacat"),
                   ("Sort and add the running %", "Susun"),
                   ("Split the top one by shift, station, supplier", "Lalu pecah yang teratas"),
                   ("Severe risks jump the queue", "Risiko berat keselamatan")],
        "example": "Wrong PCB 40 · missing screw 25 · focus 20 · label 10 · other 5 → top three = 85%.",
        "example_cue": "Di lini Lakshmi, tiga",
        "script": "Bila banyak masalah, Pareto bantu memilih. Urutkan jenis cacat per jumlah, biaya, atau "
                  "risiko. Susun, jumlahkan persen kumulatif. Sering sedikit sebab jadi rugi terbesar. Di "
                  "lini Lakshmi, tiga jenis cacat capai delapan puluh lima persen. Lalu pecah yang teratas "
                  "per shift, stasiun, atau pemasok. Tapi awas. Risiko berat keselamatan atau pelanggan "
                  "didahulukan, apa pun urutannya. Cara menggalinya?",
    },
    {
        "key": "p06", "num": 6, "title": "5 Why: Test the Chain",
        "points": [("Five isn't a rule", "Lima bukan aturan"),
                   ("Evidence for every link", "Tiap mata rantai butuh bukti"),
                   ("Branch when there's more than one cause", "Bercabanglah bila"),
                   ("Never stop at 'operator error'", "Jangan berhenti di kesalahan operator")],
        "example": "Missing screw → cycle finished without confirming it → torque signal not linked to MES.",
        "example_cue": "Misal sekrup hilang",
        "script": "Pakai lima kenapa, sebagai rantai klaim untuk dicek. Lima bukan aturan. Tiap mata rantai "
                  "butuh bukti. Bercabanglah bila sebab lebih dari satu. Jangan berhenti di kesalahan "
                  "operator, atau kurang latihan. Tanya, desain kerja apa yang memungkinkannya. Misal "
                  "sekrup hilang. Stasiun biarkan siklus selesai tanpa cek sekrup. Kenapa? Sinyal torsi tak "
                  "terhubung ke MES. Cerita logis bukan bukti. Sudah cek log?",
    },
    {
        "key": "p07", "num": 7, "title": "Fishbone & the 6M",
        "points": [("Fishbone = Ishikawa diagram", "Tulang ikan, atau diagram Ishikawa"),
                   ("People · machine · method", "Manusia, mesin, metode"),
                   ("Material · measurement · environment", "material, pengukuran, dan lingkungan"),
                   ("It doesn't prove which cause is true", "Tulang ikan tak membuktikan")],
        "example": "Lakshmi's fishbone: fixture wear, wrong recipe, lens tolerance, tester repeatability, "
                   "handling, heat.",
        "example_cue": "Tim Lakshmi mengisinya",
        "script": "Tulang ikan, atau diagram Ishikawa, menata ide Anda. Ada enam cabang. Manusia, mesin, "
                  "metode, material, pengukuran, dan lingkungan. Tim Lakshmi mengisinya. Fixture aus, resep "
                  "salah, toleransi lensa, keterulangan tester, penanganan, dan panas. Daftar tersangka "
                  "bagus. Tapi ini poin kuncinya. Tulang ikan tak membuktikan sebab mana yang benar. Tiap "
                  "cabang, tulis uji yang menerima atau menolaknya. Apa yang berubah?",
    },
    {
        "key": "p08", "num": 8, "title": "Change Analysis & Fault Trees",
        "points": [("Change analysis: failing vs last stable", "Itu analisis perubahan"),
                   ("Fault tree: work back with AND / OR", "pakai fault tree"),
                   ("Together ≠ cause", "Dua hal terjadi bersamaan")],
        "example": "No picture escapes only if the firmware is wrong AND the interlock is missing.",
        "example_cue": "Perekam video lolos",
        "script": "Itu analisis perubahan. Bandingkan kondisi gagal dengan kondisi stabil terakhir, dan "
                  "catat tiap perubahan di antaranya. Untuk masalah rumit, pakai fault tree. Ia bekerja "
                  "mundur dari kegagalan, dengan logika dan, atau. Perekam video lolos tanpa gambar hanya "
                  "jika firmware salah, dan interlock tak ada. Tapi awas. Dua hal terjadi bersamaan bukan "
                  "berarti satu menyebabkan yang lain. Lalu bagaimana buktinya?",
    },
    {
        "key": "p09", "num": 9, "title": "Test Your Hypothesis",
        "points": [("Write a prediction", "Tulis prediksi"),
                   ("One factor at a time, or a DOE", "Ubah satu faktor"),
                   ("Enough samples, repeated", "Pakai sampel cukup"),
                   ("Check the gauge first", "Ia cek alat ukur dulu")],
        "example": "Approved vs suspect spacers, with the same camera, recipe and room.",
        "example_cue": "Lakshmi membandingkan spacer",
        "script": "Tulis prediksi. Jika spacer salah, gagal fokus harus naik. Lalu uji. Ubah satu faktor "
                  "sekali waktu, atau pakai eksperimen terencana, disebut DOE, bila faktor saling terkait. "
                  "Pakai sampel cukup, dan ulangi uji. Lakshmi membandingkan spacer resmi dan tersangka, "
                  "dengan kamera, resep, dan ruang sama. Ia cek alat ukur dulu. Jika ukuran sangat "
                  "bervariasi, selisih nyata pun bisa tersembunyi. Siap perbaiki?",
    },
    {
        "key": "p10", "num": 10, "title": "Contain vs Correct vs Prevent",
        "points": [("Contain: protect the customer now", "Containment melindungi"),
                   ("Correct: remove the verified cause", "Tindakan korektif menghapus"),
                   ("Prevent: spread to similar lines", "Tindakan preventif"),
                   ("Fix the escape cause too", "Perbaiki juga sebab lolosnya")],
        "example": "Wrong board: scan the held stock → add an MES match → copy it to other variants.",
        "example_cue": "Untuk board salah",
        "script": "Pisahkan tiga tindakan. Containment melindungi pelanggan kini. Tindakan korektif "
                  "menghapus sebab terbukti. Tindakan preventif menyebar pelajaran ke lini serupa. Perbaiki "
                  "juga sebab lolosnya, dengan interlock atau cek keberadaan. Untuk board salah, scan stok "
                  "tertahan. Lalu tambah pencocokan MES, dan salin ke varian lain. Satu aturan. Jangan "
                  "lepas stok tertahan cuma karena perbaikan dipesan. Cara agar awet?",
    },
    {
        "key": "p11", "num": 11, "title": "Link to FMEA & Poka Yoke",
        "points": [("Link each cause to a failure mode", "Kaitkan tiap sebab pasti"),
                   ("Update the control plan", "Perbarui control plan"),
                   ("Validate Poka Yoke: good, bad, borderline", "Validasi tiap Poka Yoke"),
                   ("Update SOP, training, audits", "Lalu perbarui SOP")],
        "example": "Ask: does the new control prevent the error, detect it, or only make it visible?",
        "example_cue": "Apakah kontrol baru mencegah",
        "script": "Masukkan pelajaran kembali ke sistem. Kaitkan tiap sebab pasti ke mode kegagalan di "
                  "FMEA, dan nilai ulang risikonya. Perbarui control plan, dengan metode, reaksi, dan "
                  "pemilik. Validasi tiap Poka Yoke dengan part pasti baik, pasti buruk, dan batas. Lalu "
                  "perbarui SOP, pelatihan, dan soal audit. Tanyakan satu hal. Apakah kontrol baru mencegah "
                  "kesalahan, mendeteksinya, atau cuma membuatnya terlihat?",
    },
    {
        "key": "p12", "num": 12, "title": "RCA Metrics",
        "points": [("Don't count closed forms as success", "Jangan klaim sukses"),
                   ("Defect rate ≠ first pass yield", "Pantau tingkat cacat"),
                   ("Track repeats after closure", "Pantau seberapa sering"),
                   ("Cost and payback", "Berapa biayanya")],
        "example": "60 → 12 defects per 20,000: an 80% cut. ₹90,000 control saving ₹15,000/month = 6-month "
                   "payback.",
        "example_cue": "Kontrol yang memangkas cacat",
        "script": "Ukur mutu investigasi, dan dampak bisnisnya. Jangan klaim sukses cuma karena formulir "
                  "ditutup. Pantau tingkat cacat, dan first pass yield, tapi jangan dicampur. Pantau "
                  "seberapa sering masalah kembali usai ditutup. Kontrol yang memangkas cacat delapan puluh "
                  "persen terdengar hebat. Berapa biayanya, dan secepat apa balik modal? Milik Lakshmi "
                  "balik modal enam bulan. Kini, kasus lengkapnya.",
    },
    {
        "key": "p13", "num": 13, "title": "Case Study: Focus Failure",
        "points": [("Held every camera since the last good first-off", "Lakshmi menahan tiap kamera"),
                   ("Four suspects: spacer, recipe, seating, tester", "Timnya mendaftar empat"),
                   ("Measured, compared logs, cross-over test", "Mereka ukur spacer"),
                   ("Keyed spacer + fixture scan linked to recipe", "Perbaikannya spacer berkunci")],
        "example": "Swapping spacers moved the failures. Swapping testers didn't. That was the proof.",
        "example_cue": "Tukar spacer, kegagalan pindah",
        "script": "Lakshmi menahan tiap kamera sejak unit first-off terakhir yang tervalidasi. Timnya "
                  "mendaftar empat tersangka. Tebal spacer, resep tak cocok, dudukan lensa, dan drift "
                  "tester. Mereka ukur spacer, bandingkan log, dan jalankan uji silang. Tukar spacer, "
                  "kegagalan pindah. Tukar tester, tidak. Kini ada bukti. Perbaikannya spacer berkunci, dan "
                  "scan fixture yang terkait resep. Bukti apa yang Anda perlukan?",
    },
    {
        "key": "p14", "num": 14, "title": "Two More Cases: SMT & Label",
        "points": [("Board line: wrong component placed", "Di lini board"),
                   ("Fix: feeder interlock against the BOM", "Perbaikannya interlock feeder"),
                   ("Packing: carton label ≠ device", "Di pengemasan"),
                   ("Fix: box can't close until all match", "Perbaikannya memblok")],
        "example": "Both fixes were challenge-tested before closure.",
        "example_cue": "Keduanya diuji",
        "script": "Dua kasus singkat menunjukkan pola sama. Di lini board, komponen salah terpasang. Tim "
                  "membandingkan bill of materials, setelan feeder, barcode reel, dan gambar AOI. "
                  "Perbaikannya interlock feeder terhadap bill. Di pengemasan, label karton tak cocok "
                  "dengan perangkat. Perbaikannya memblok kotak tertutup sampai serial, SKU, dan label "
                  "cocok. Keduanya diuji tantang. Bisakah Anda buktikan tiap unit tersangka ditemukan?",
    },
    {
        "key": "p15", "num": 15, "title": "90-Day Deployment",
        "points": [("Days 1–30: triggers, roles, forms, pilots", "Di tiga puluh hari pertama"),
                   ("Days 31–60: train, investigate", "Di tiga puluh berikutnya"),
                   ("Days 61–90: audit, update FMEA, expand", "Di tiga puluh terakhir"),
                   ("Closure: reconciled, verified, tested", "Sebelum menutup masalah")],
        "example": "Make RCA a routine, not a one-time workshop.",
        "example_cue": "Jadikan RCA rutinitas",
        "script": "Jadikan RCA rutinitas, bukan workshop sekali jalan. Di tiga puluh hari pertama, tetapkan "
                  "pemicu, peran, formulir, dan area pilot. Di tiga puluh berikutnya, latih tim, dan "
                  "jalankan investigasi nyata. Di tiga puluh terakhir, audit hasil, perbarui FMEA dan "
                  "control plan, lalu perluas. Sebelum menutup masalah, cek. Containment tuntas? Sebab "
                  "terbukti, tindakan teruji? Buktikan sebabnya, lalu cegah.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "flow", "items": [
        {"label": "Symptom", "sub": "A blurry image", "icon": "camera", "tone": "bad"},
        {"label": "Mechanism", "sub": "How it happened", "icon": "gear"},
        {"label": "Root cause", "sub": "A wrong spacer? Test it first", "icon": "search"}]},
    "p02": {"type": "flow", "items": [
        {"label": "Detect", "icon": "sensor"}, {"label": "Contain", "icon": "lock"},
        {"label": "Investigate with data", "icon": "search"},
        {"label": "Correct, verify over time", "icon": "check", "tone": "good"}]},
    "p03": {"type": "compare", "before": {"label": "Line 3", "value": 36}, "after": {"label": "Line 2", "value": 0},
            "unit": "focus failures after the changeover (Line 2 has another fixture)",
            "note": "Is / Is Not points at the fixture", "with": "example"},
    "p04": {"type": "icons", "items": [
        {"label": "Evidence first", "icon": "search"}, {"label": "Failed + good samples", "icon": "box"},
        {"label": "Logs and alarms", "icon": "clipboard"}, {"label": "Recent changes", "icon": "sequence"},
        {"label": "Calibration", "icon": "scale"}]},
    "p05": {"type": "bars", "label": "", "note": "Top three = 85% of defects", "items": [
        {"label": "Wrong PCB", "value": 40, "tone": "bad", "with": "example"},
        {"label": "Missing screw", "value": 25, "tone": "bad", "with": "example"},
        {"label": "Focus", "value": 20, "tone": "bad", "with": "example"},
        {"label": "Label", "value": 10, "with": "example"},
        {"label": "Other", "value": 5, "with": "example"}]},
    "p06": {"type": "icons", "items": [
        {"label": "Five isn't a rule", "icon": "count"}, {"label": "Evidence per link", "icon": "search"},
        {"label": "Branch when needed", "icon": "sequence"}, {"label": "Never 'operator error'", "icon": "cross", "tone": "bad"}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "A missing screw", "icon": "screw", "tone": "bad", "with": "example"},
            {"label": "Why? The cycle finished anyway", "icon": "sequence", "with": "example"},
            {"label": "Why? Torque not linked to MES", "icon": "chip", "with": "example"}]}},
    "p07": {"type": "icons", "items": [
        {"label": "People", "sub": "Handling", "icon": "person", "with": 1},
        {"label": "Machine", "sub": "Fixture wear", "icon": "gear", "with": 1},
        {"label": "Method", "sub": "Wrong recipe", "icon": "clipboard", "with": 1},
        {"label": "Material", "sub": "Lens tolerance", "icon": "box", "with": 2},
        {"label": "Measurement", "sub": "Tester repeatability", "icon": "scale", "with": 2},
        {"label": "Environment", "sub": "Heat", "icon": "wave", "with": 2}]},
    "p08": {"type": "icons", "items": [
        {"label": "Change analysis", "sub": "Failing vs last stable", "icon": "sequence", "with": 0},
        {"label": "Fault tree", "sub": "AND / OR, worked backward", "icon": "gear", "with": 1}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Firmware is wrong", "icon": "chip", "tone": "bad", "with": "example"},
            {"label": "AND the interlock is missing", "icon": "lock", "tone": "bad", "with": "example"},
            {"label": "A no-picture unit escapes", "icon": "box", "tone": "bad", "with": "example"}]}},
    "p09": {"type": "icons", "items": [
        {"label": "Write a prediction", "icon": "clipboard"}, {"label": "One factor, or a DOE", "icon": "gear"},
        {"label": "Enough samples", "icon": "stack"}, {"label": "Check the gauge", "icon": "scale"}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Suspect spacer", "sub": "Same camera, recipe, room", "icon": "shape"},
            {"label": "Approved spacer", "sub": "Same camera, recipe, room", "icon": "shape"}]}},
    "p10": {"type": "flow", "items": [
        {"label": "Contain", "sub": "Scan the held stock", "icon": "lock"},
        {"label": "Correct", "sub": "Add an MES match", "icon": "barcode"},
        {"label": "Prevent", "sub": "Copy it to other variants", "icon": "sequence", "tone": "good"}]},
    "p11": {"type": "icons", "items": [
        {"label": "FMEA", "icon": "clipboard"}, {"label": "Control plan", "icon": "shield"},
        {"label": "Validate Poka Yoke", "icon": "test"}, {"label": "SOP, training, audits", "icon": "person"}],
        "then": {"type": "ladder", "top": "BEST", "bottom": "WEAKEST", "with": "example", "items": [
            {"label": "Prevents the error", "icon": "key", "with": "example"},
            {"label": "Detects it", "icon": "sensor", "with": "example"},
            {"label": "Only makes it visible", "icon": "search", "with": "example"}]}},
    "p12": {"type": "icons", "items": [
        {"label": "Closed form ≠ success", "icon": "cross", "tone": "bad"},
        {"label": "Defect rate vs FPY", "icon": "chartUp"},
        {"label": "Repeats after closure", "icon": "sequence"}, {"label": "Cost and payback", "icon": "calendar"}],
        "then": {"type": "compare", "before": {"label": "Before", "value": 60}, "after": {"label": "After", "value": 12},
                 "unit": "defects per 20,000 cameras", "note": "80% fewer, 6-month payback", "with": "example"}},
    "p13": {"type": "flow", "items": [
        {"label": "Hold since the last good first-off", "icon": "lock"},
        {"label": "Four suspects listed", "icon": "search"},
        {"label": "Cross-over test", "sub": "Spacers moved it; testers didn't", "icon": "test"},
        {"label": "Keyed spacer + fixture scan", "icon": "key", "tone": "good"}]},
    "p14": {"type": "icons", "items": [
        {"label": "Wrong component", "sub": "Board line", "icon": "chip", "tone": "bad"},
        {"label": "Feeder interlock", "sub": "Checked against the BOM", "icon": "lock", "tone": "good"},
        {"label": "Label ≠ device", "sub": "Packing", "icon": "label", "tone": "bad"},
        {"label": "Box can't close", "sub": "Until all three match", "icon": "box", "tone": "good"}]},
    "p15": {"type": "timeline", "items": [
        {"label": "Triggers, roles, forms, pilots", "sub": "Days 1–30", "icon": "clipboard", "with": 0},
        {"label": "Train, run real investigations", "sub": "31–60", "icon": "person", "with": 1},
        {"label": "Audit, update FMEA, expand", "sub": "61–90", "icon": "chartUp", "with": 2}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p07",
        "question": "A team's fishbone diagram lists six possible causes. What does it prove?",
        "options": ["The biggest branch is the root cause", "Nothing yet — each cause must be tested",
                    "All six causes are true"],
        "correct": 1,
        "explanation": "A fishbone organizes hypotheses. It proves nothing until each candidate is confirmed or "
                       "rejected by a test.",
        "q_script": "Cek cepat. Tulang ikan sebuah tim berisi enam kemungkinan sebab. Apa yang terbukti? "
                    "Pikirkan dulu.",
        "a_script": "Belum ada. Tulang ikan adalah daftar hipotesis. Tiap hipotesis harus diuji sebelum jadi "
                    "sebab.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "A wrong-PCB defect is found. The new MES interlock has been ordered but isn't installed. "
                    "Can the held WIP be released?",
        "options": ["Yes — the fix is on its way", "No — release only after screening and authorized disposition",
                    "Yes, if the operator is retrained", "Yes, if the next shift is told"],
        "correct": 1,
        "explanation": "Ordering a fix doesn't protect the customer. Held stock is released only after it's "
                       "screened and dispositioned through the Quality process.",
        "q_script": "Satu lagi, kali ini skenario. Cacat board salah ditemukan. Interlock baru sudah dipesan, "
                    "tapi belum dipasang. Bolehkah stok tertahan dilepas? Pikirkan.",
        "a_script": "Tidak. Lepas hanya setelah penyaringan, dan keputusan resmi. Memesan perbaikan tak "
                    "melindungi pelanggan.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
