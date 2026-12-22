"""x_matrix in Indonesian, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Indonesian neural female voice (id-ID-GadisNeural).

  bash tools/build_hindi.sh x_matrix_id --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "xm_id"
NAME = "x_matrix_id"
LANG = "id"
VOICE = "id-ID-GadisNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Indonesian script for the voice. Longest first.
SPOKEN = {
    "Hoshin Kanri": "Hosin Kanri",
    "X-Matrix": "eks metriks",
    "Yamazumi": "Yamazumi",
    "Kaizen": "Kaizen",
    "RACI": "resi",
    "KPI": "ka pe i",
    "BOM": "be o em",
    "SMED": "esmed",
    "IT": "i te",
    "Plan": "plen",
    "Check": "cek",
    "Act": "ekt",
    "Do": "du",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Empat puluh proyek perbaikan. Semua tim sibuk. Tapi pengiriman tetap meleset, tiap "
    "kuartal. Akrab? Kini Anda belajar X-Matrix, inti satu halaman dari Hoshin Kanri. Anda "
    "akan mengaitkan sedikit tujuan besar ke proyek dan angka yang membuktikannya. Kita ikuti "
    "Arjun, kepala operasi pabrik elektronik, saat ia membuat portofolio sibuk jadi terfokus."
)
OUTRO_SCRIPT = (
    "Jadi, ingat tiga hal. Pilih sedikit prioritas nyata, bukan daftar keinginan. Kaitkan "
    "tiap tujuan ke satu proyek, satu KPI, dan satu pemilik. Tinjau dengan jujur: angka harus "
    "bergerak, bukan hanya grafik. Aksi Anda minggu ini: tulis satu sasaran untuk area Anda "
    "sebagai hasil, bukan kegiatan. Kerja bagus, pelajaran selesai. Berikutnya, Yamazumi, "
    "menyeimbangkan kerja lini."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "X-Matrix & Hoshin Kanri",
        "points": [("Your whole strategy on one page", "menaruh seluruh strategi"),
                   ("Objectives → goals → projects → targets → owners", "Ia mengaitkan sasaran jangka panjang"),
                   ("A short list of real actions", "Tugasnya mengubah strategi"),
                   ("Not a chart for the wall", "Ini bukan grafik warna-warni")],
        "example": "Arjun wants reliable delivery and fewer defects. Can he trace that goal to work on the "
                   "floor?",
        "example_cue": "Arjun ingin pengiriman andal",
        "script": "Ini ide utamanya. X-Matrix menaruh seluruh strategi Anda di satu halaman. Ia mengaitkan "
                  "sasaran jangka panjang, tujuan tahun ini, proyek perbaikan, target terukur, dan "
                  "pemiliknya. Tugasnya mengubah strategi jadi daftar pendek aksi nyata. Ini bukan grafik "
                  "warna-warni untuk dipajang. Arjun ingin pengiriman andal dan cacat lebih sedikit. "
                  "Bisakah ia telusuri tujuan itu ke lantai produksi? Pertama, dari mana metode ini?",
    },
    {
        "key": "p02", "num": 2, "title": "Origins & Alignment",
        "points": [("Hoshin Kanri: direction management", "Kira-kira artinya"),
                   ("Aligns direction with daily work", "Ia menyelaraskan arah"),
                   ("Limit priorities to what you can resource", "Jadi batasi prioritas"),
                   ("Two-way, not top-down", "Dan jaga dialog")],
        "example": "Arjun's site ran dozens of local Kaizens — only a few truly helped customer delivery.",
        "example_cue": "Lokasinya menjalankan puluhan",
        "script": "Hoshin Kanri adalah pendekatan Jepang. Kira-kira artinya manajemen arah. Ia "
                  "menyelaraskan arah dengan kerja nyata tiap hari. X-Matrix hanyalah gambar keselarasan "
                  "itu. Ini jebakan yang Arjun temukan. Lokasinya menjalankan puluhan Kaizen lokal. Hanya "
                  "sedikit yang membantu pengiriman. Jadi batasi prioritas sesuai sumber daya. Dan jaga "
                  "dialog dua arah, bukan dari atas saja. Lalu, apa isi halamannya?",
    },
    {
        "key": "p03", "num": 3, "title": "Four Core Quadrants",
        "points": [("Breakthrough objectives: 3–5 years", "Pertama, sasaran terobosan"),
                   ("Annual objectives: this year", "Kedua, sasaran tahunan"),
                   ("Improvement projects", "Ketiga, proyek perbaikan"),
                   ("KPIs and targets: the proof", "Keempat, KPI dan target")],
        "example": "Arjun's chain runs from world-class quality down to one yield target.",
        "example_cue": "Rantai Arjun turun",
        "script": "X-Matrix biasanya punya empat bagian terkait. Pertama, sasaran terobosan, tiga sampai "
                  "lima tahun ke depan. Kedua, sasaran tahunan, kemajuan tahun ini. Ketiga, proyek "
                  "perbaikan, kerja yang mengubah kinerja. Keempat, KPI dan target, bukti bahwa ini "
                  "berhasil. Pemilik ada di sampingnya, di tabel tanggung jawab. Tata letak beda per "
                  "templat: beri legenda. Rantai Arjun turun dari mutu kelas dunia ke satu target yield. "
                  "Mari mulai dari atas.",
    },
    {
        "key": "p04", "num": 4, "title": "Breakthrough Objectives",
        "points": [("A few big outcomes: 3 to 5", "Pilih tiga sampai lima"),
                   ("Result, horizon, today's baseline", "Sebut hasil"),
                   ("Check for goals that fight", "Dan cek tujuan")],
        "example": "Arjun's outcome: cut customer returns by two thirds, while output grows.",
        "example_cue": "Arjun menulis satu hasil jelas",
        "script": "Sasaran terobosan menyebut sedikit hasil besar, di luar perbaikan harian. Pilih tiga "
                  "sampai lima, bukan daftar keinginan. Sebut hasil, jangka waktu, dan kondisi awal. Dan "
                  "cek tujuan yang saling bertentangan, seperti kecepatan lawan keselamatan. Arjun menulis "
                  "satu hasil jelas. Kurangi retur pelanggan dua pertiga, sambil output naik. Itu hasil, "
                  "bukan kegiatan. Bisa diukur. Lalu bagaimana memecahnya untuk tahun ini?",
    },
    {
        "key": "p05", "num": 5, "title": "Annual Objectives",
        "points": [("Measurable results for this year", "Sasaran tahunan mengubah"),
                   ("Baseline, target, period, data source", "Tetapkan kondisi awal"),
                   ("Catchball: test feasibility together", "Lalu pakai catchball")],
        "example": "Year one: part of the returns drop, agreed after studying field failures.",
        "example_cue": "Untuk tahun pertama",
        "script": "Sasaran tahunan mengubah arah itu jadi hasil terukur tahun ini. Jangan asal bagi "
                  "persentase bulat. Tetapkan kondisi awal, target, periode, dan sumber data. Buat "
                  "daftarnya pendek. Lalu pakai catchball. Itu diskusi bolak-balik saat tim menguji "
                  "kelayakan target. Untuk tahun pertama, Arjun mengejar sebagian penurunan, tidak semua. "
                  "Timnya setuju setelah mempelajari kegagalan lapangan. Proyek mana yang membawa ke sana?",
    },
    {
        "key": "p06", "num": 6, "title": "Improvement Projects",
        "points": [("Problem, scope, owner, milestones, check", "Proyek yang baik punya"),
                   ("More inspection rarely = breakthrough", "Menambah inspeksi"),
                   ("Choose on evidence: impact vs effort", "Pilih proyek dengan bukti")],
        "example": "A barcode-to-BOM interlock blocks wrong components — success claimed only when tests and "
                   "defect data agree.",
        "example_cue": "Di lini ponsel Arjun",
        "script": "Proyek adalah perubahan yang menggerakkan target tahunan. Proyek yang baik punya "
                  "pernyataan masalah, cakupan, pemilik, milestone, dan cara verifikasi. Ini kesalahan "
                  "umum. Menambah inspeksi jarang memberi terobosan. Pilih proyek dengan bukti, dan timbang "
                  "dampak dengan usaha, biaya, dan risiko. Di lini ponsel Arjun, interlock barcode ke BOM "
                  "memblokir komponen salah. Ia baru klaim sukses jika tes dan data cacat cocok. Bagaimana "
                  "tahu ini berhasil?",
    },
    {
        "key": "p07", "num": 7, "title": "Leading & Lagging KPIs",
        "points": [("Lagging: results already got", "Indikator lagging mengukur"),
                   ("Leading: conditions that predict them", "Indikator leading mengukur"),
                   ("Define denominator and data source", "Tetapkan penyebut"),
                   ("Don't reward redefined numbers", "Jangan hargai angka")],
        "example": "On Arjun's line, 98% of units pass first time.",
        "example_cue": "Di lini Arjun",
        "script": "Itulah tugas KPI. Indikator lagging mengukur hasil yang ada, seperti yield lolos "
                  "pertama, retur, dan pengiriman tepat waktu. Indikator leading mengukur kondisi yang "
                  "memprediksinya, seperti audit, cek setup, dan pelatihan. Anda perlu keduanya. Tetapkan "
                  "penyebut dan sumber data tiap indikator. Jangan hargai angka yang naik hanya karena "
                  "definisinya diubah. Di lini Arjun, sembilan puluh delapan persen unit lolos pertama. "
                  "Seberapa kuat proyek menggerakkan tiap angka?",
    },
    {
        "key": "p08", "num": 8, "title": "Correlation Strength",
        "points": [("Symbols show link strength", "Matriks memakai simbol"),
                   ("Agree the legend first", "sepakati legenda dulu"),
                   ("Score the link, not importance", "Nilai kaitannya"),
                   ("Look for gaps and over-claims", "Lalu cari celah")],
        "example": "Arjun's fixture interlock strongly cuts wrong parts — and barely touches energy use.",
        "example_cue": "Interlock fixture Arjun",
        "script": "Matriks memakai simbol untuk menunjukkan kuatnya kaitan dua hal. Sering lingkaran penuh "
                  "berarti kuat, lingkaran kosong berarti sedang. Tak ada aturan baku, jadi sepakati "
                  "legenda dulu. Nilai kaitannya, bukan rasa pentingnya. Lalu cari celah. Adakah tujuan "
                  "tahunan tanpa proyek? Adakah proyek yang mengaku membantu semuanya? Interlock fixture "
                  "Arjun sangat mengurangi part salah. Ia hampir tak memengaruhi energi. Jadi siapa yang "
                  "memastikannya?",
    },
    {
        "key": "p09", "num": 9, "title": "Ownership & Catchball",
        "points": [("One accountable owner each", "Beri tiap sasaran"),
                   ("Name supporting teams", "Sebut juga tim pendukung"),
                   ("RACI: responsible, accountable, consulted, informed", "Siapa pelaksana"),
                   ("Owner needs budget and authority", "Pastikan pemilik")],
        "example": "Set-top box test automation: Engineering, Production, Quality and IT help — one project "
                   "leader stays accountable.",
        "example_cue": "Di otomasi tes set-top box Arjun",
        "script": "Tujuan gagal jika kepemilikan kabur. Beri tiap sasaran dan proyek satu penanggung jawab. "
                  "Sebut juga tim pendukung. Itulah ide RACI. Siapa pelaksana, penanggung jawab, yang "
                  "dikonsultasi, dan diberi tahu? Pastikan pemilik punya anggaran dan wewenang "
                  "menyingkirkan hambatan. Di otomasi tes set-top box Arjun, Engineering, Produksi, "
                  "Quality, IT membantu. Tapi satu pemimpin proyek tetap bertanggung jawab. Jika macet, "
                  "Anda tahu siapa ditanya.",
    },
    {
        "key": "p10", "num": 10, "title": "Construction Workshop",
        "points": [("Gather evidence first", "Sebelum workshop"),
                   ("Scope, baseline, objectives, outcomes", "Sepakati cakupan"),
                   ("High-impact projects, each with a KPI", "Pilih proyek berdampak tinggi"),
                   ("Score links, assign owners, set reviews", "Terakhir, nilai kaitan")],
        "example": "In Arjun's workshop, three departments linked projects to one delivery target.",
        "example_cue": "Di workshop Arjun",
        "script": "Bangun matriks dari strategi ke kerja nyata. Sebelum workshop, kumpulkan bukti soal "
                  "pelanggan, kinerja, kapasitas, dan biaya. Lalu bertahap. Sepakati cakupan dan kondisi "
                  "awal. Pilih sedikit sasaran terobosan. Tetapkan hasil tahun ini. Pilih proyek berdampak "
                  "tinggi, beri masing-masing KPI. Terakhir, nilai kaitan, tunjuk pemilik, dan atur ritme "
                  "tinjauan. Di workshop Arjun, tiga departemen mengaitkan proyek ke satu target "
                  "pengiriman. Seperti apa hasil akhirnya?",
    },
    {
        "key": "p11", "num": 11, "title": "Worked Example",
        "points": [("Delivery 90% → 98%", "pengiriman tepat waktu naik"),
                   ("First-pass yield → 99%", "Yield lolos pertama naik"),
                   ("Changeover 50 → 20 minutes", "Changeover turun"),
                   ("Planning, Quality, Engineering own one each", "Planning pegang pengiriman")],
        "example": "Projects: a readiness dashboard, a barcode interlock and a SMED pilot.",
        "example_cue": "Proyeknya",
        "script": "Ini matriks Arjun. Angkanya asumsi pelatihan. Terobosannya: pengiriman andal, cegah "
                  "cacat, dan kapasitas fleksibel. Tahun ini, pengiriman tepat waktu naik dari sembilan "
                  "puluh ke sembilan puluh delapan persen. Yield lolos pertama naik ke sembilan puluh "
                  "sembilan. Changeover turun dari lima puluh menit ke dua puluh. Proyeknya: dashboard "
                  "kesiapan, interlock barcode, dan pilot SMED. Planning pegang pengiriman, Quality yield, "
                  "Engineering changeover. Terlihat tiap kaitannya?",
    },
    {
        "key": "p12", "num": 12, "title": "Review Cadence — PDCA",
        "points": [("A living tool: Plan, Do, Check, Act", "Plan, Do, Check"),
                   ("Daily / weekly: exceptions, milestones", "Harian dan mingguan"),
                   ("Monthly: KPI trends and risks", "Bulanan, tinjau"),
                   ("Quarterly: still supports strategy?", "Tiap kuartal, tanya")],
        "example": "Yield stalled even after training — so Arjun checked whether the process control really "
                   "changed.",
        "example_cue": "Yield mandek",
        "script": "X-Matrix adalah alat hidup, bukan poster. Tinjau dengan Plan, Do, Check, Act. Bandingkan "
                  "hasil dengan target, cari penyebab celah, lalu sesuaikan. Harian dan mingguan, pantau "
                  "pengecualian dan milestone. Bulanan, tinjau tren KPI dan risiko. Tiap kuartal, tanya "
                  "apakah tiap proyek masih mendukung strategi. Ini pelajaran Arjun. Yield mandek padahal "
                  "pelatihan selesai. Ia cek apakah kontrol proses benar berubah. Jebakan apa yang "
                  "dihindari?",
    },
    {
        "key": "p13", "num": 13, "title": "Do's & Don'ts",
        "points": [("A few measurable outcomes, clear owners", "Jadi pertahankan sedikit"),
                   ("Check causal links and resources", "Cek kaitan sebab-akibat"),
                   ("Not everything 'strongly linked'", "jangan tandai tiap proyek"),
                   ("Finished project ≠ delivered benefit", "Jangan anggap proyek selesai")],
        "example": "One project was marked complete, yet complaints held steady.",
        "example_cue": "Satu proyek Arjun",
        "script": "Matriks cepat jadi kertas mati. Terlalu banyak tujuan, kata kabur, dan kaitan tak dicek. "
                  "Jadi pertahankan sedikit hasil terukur dengan pemilik jelas. Cek kaitan sebab-akibat dan "
                  "sumber dayanya. Tapi jangan tandai tiap proyek terkait kuat dengan tiap KPI. Jangan "
                  "anggap proyek selesai sebagai manfaat tercapai. Jangan diam-diam ubah kondisi awal. Satu "
                  "proyek Arjun ditandai selesai, tapi keluhan tetap sama. Bagaimana membuktikan nilai "
                  "nyata?",
    },
    {
        "key": "p14", "num": 14, "title": "Cost–Benefit Math",
        "points": [("On-time delivery = on time ÷ total due", "Pengiriman tepat waktu adalah"),
                   ("Relative drop = drop ÷ old rate", "Penurunan relatif adalah"),
                   ("Payback = investment ÷ monthly savings", "Payback adalah")],
        "example": "Defects 2% → 1.2% sounds small — it's a 40% relative drop. The interlock pays back in 6 "
                   "months.",
        "example_cue": "cacat turun dari dua",
        "script": "Manfaat perlu rumus tetap, atau tak dipercaya. Pengiriman tepat waktu adalah kiriman "
                  "tepat waktu dibagi total jatuh tempo. Penurunan relatif adalah selisih dibagi angka "
                  "lama. Payback adalah investasi dibagi hemat bulanan teruji. Jebakan umum: cacat turun "
                  "dari dua persen ke satu koma dua terdengar kecil. Padahal itu turun relatif empat puluh "
                  "persen. Interlock Arjun balik modal dalam enam bulan. Jadi bagaimana mulai besok?",
    },
    {
        "key": "p15", "num": 15, "title": "90-Day Roadmap",
        "points": [("Days 1–30: baselines, draft matrix", "Tiga puluh hari pertama"),
                   ("Days 31–60: catchball, projects, owners", "Tiga puluh berikutnya"),
                   ("Days 61–90: check links, review, audit", "Tiga puluh terakhir")],
        "example": "What outcome? Which target? Which project? Which KPI? Who owns the result?",
        "example_cue": "Hasil apa yang penting",
        "script": "Mulai dengan pilot, bangun kebiasaan tinjauan sebelum memperluasnya. Tiga puluh hari "
                  "pertama, kumpulkan kondisi awal dan susun draf matriks. Tiga puluh berikutnya, jalankan "
                  "catchball, setujui proyek, tunjuk pemilik. Tiga puluh terakhir, cek kaitan, tinjau "
                  "celah, audit hasil. Lalu tanya lima hal. Hasil apa yang penting? Target mana "
                  "pendukungnya? Proyek mana yang mengubah proses? KPI mana buktinya? Siapa pemilik "
                  "hasilnya?",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "flow", "items": [
        {"label": "Long-term objectives", "icon": "chartUp", "with": 1},
        {"label": "This year's goals", "icon": "calendar", "with": 1},
        {"label": "Improvement projects", "icon": "wrench", "with": 1},
        {"label": "Targets and owners", "icon": "person", "tone": "good", "with": 2}]},
    "p02": {"type": "icons", "items": [
        {"label": "Direction management", "icon": "sequence", "with": 0},
        {"label": "Strategy meets daily work", "icon": "calendar", "with": 1}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Dozens of local Kaizens", "sub": "Few helped delivery", "icon": "stack", "with": "example"},
            {"label": "A few resourced priorities", "sub": "Two-way, not top-down", "icon": "key", "with": 2}]}},
    "p03": {"type": "icons", "items": [
        {"label": "Breakthrough", "sub": "3–5 years", "icon": "chartUp", "with": 0},
        {"label": "Annual", "sub": "This year", "icon": "calendar", "with": 1},
        {"label": "Projects", "sub": "The work", "icon": "wrench", "with": 2},
        {"label": "KPIs & targets", "sub": "The proof", "icon": "check", "tone": "good", "with": 3}]},
    "p04": {"type": "icons", "items": [
        {"label": "3 to 5 big outcomes", "icon": "key", "with": 0},
        {"label": "Result, horizon, baseline", "icon": "clipboard", "with": 1},
        {"label": "Goals that fight", "sub": "Speed vs safety", "icon": "scale", "tone": "bad", "with": 2}],
        "then": {"type": "stat", "value": 2, "suffix": "/3", "icon": "chartDown", "label": "fewer customer returns",
                 "unit": "While output grows: a result, not an activity", "with": "example"}},
    "p05": {"type": "doc", "items": [
        {"label": "Annual objective · Year 1", "icon": "label", "with": 0},
        {"label": "Baseline · target · period", "icon": "clipboard", "with": 1},
        {"label": "Data source named", "icon": "search", "with": 1},
        {"label": "Catchball: is it feasible?", "icon": "sequence", "with": 2},
        {"label": "Agreed from field failures", "icon": "check", "with": "example"}]},
    "p06": {"type": "icons", "items": [
        {"label": "Problem, scope, owner", "icon": "clipboard", "with": 0},
        {"label": "More inspection", "sub": "Rarely a breakthrough", "icon": "search", "tone": "bad", "with": 1},
        {"label": "Impact vs effort", "icon": "scale", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Scan the part barcode", "icon": "barcode", "with": "example"},
            {"label": "Check against the BOM", "icon": "clipboard", "with": "example"},
            {"label": "Wrong part? Blocked", "icon": "lock", "tone": "good", "with": "example"}]}},
    "p07": {"type": "versus", "items": [
        {"label": "Lagging", "sub": "Yield, returns, delivery", "icon": "chartUp", "with": 0},
        {"label": "Leading", "sub": "Audits, setups, training", "icon": "search", "with": 1}],
        "then": {"type": "stat", "value": 98, "suffix": "%", "icon": "check", "label": "pass first time",
                 "unit": "First-pass yield on Arjun's line", "with": "example"}},
    "p08": {"type": "matrix", "prefix": "check", "cols": ["Wrong parts", "Yield", "Energy"],
            "note": "Score the link, not the importance", "items": [
        {"label": "Interlock", "cells": [3, 3, None], "with": "example"},
        {"label": "SMED pilot", "cells": [None, None, 3], "with": "example"}]},
    "p09": {"type": "icons", "items": [
        {"label": "Responsible", "icon": "wrench", "with": 2},
        {"label": "Accountable", "sub": "One owner", "icon": "person", "tone": "good", "with": 0},
        {"label": "Consulted", "icon": "search", "with": 2},
        {"label": "Informed", "icon": "clipboard", "with": 2}]},
    "p10": {"type": "steps", "items": [
        {"label": "Evidence", "with": 0}, {"label": "Scope, baseline", "with": 1},
        {"label": "Objectives", "with": 1}, {"label": "Projects + KPI", "with": 2},
        {"label": "Links, owners", "with": 3}, {"label": "Review rhythm", "with": 3}]},
    "p11": {"type": "compare", "before": {"label": "Today", "value": 90}, "after": {"label": "This year", "value": 98},
            "suffix": "%", "unit": "on-time delivery", "note": "Planning owns it", "with": 0,
            "then": {"type": "icons", "with": "example", "items": [
                {"label": "Readiness dashboard", "sub": "Delivery", "icon": "chartUp", "with": "example"},
                {"label": "Barcode interlock", "sub": "Yield to 99%", "icon": "barcode", "with": "example"},
                {"label": "SMED pilot", "sub": "Changeover 50 → 20 min", "icon": "clock", "with": "example"}]}},
    "p12": {"type": "timeline", "items": [
        {"label": "Exceptions, milestones", "sub": "Daily / weekly", "icon": "calendar", "with": 1},
        {"label": "KPI trends, risks", "sub": "Monthly", "icon": "chartUp", "with": 2},
        {"label": "Still on strategy?", "sub": "Quarterly", "icon": "search", "with": 3}]},
    "p13": {"type": "icons", "items": [
        {"label": "Few outcomes, clear owners", "icon": "person", "tone": "good", "with": 0},
        {"label": "Check links + resources", "icon": "check", "tone": "good", "with": 1},
        {"label": "Everything 'strong'", "icon": "cross", "tone": "bad", "with": 2},
        {"label": "Finished ≠ delivered", "icon": "warning", "tone": "bad", "with": 3}]},
    "p14": {"type": "compare", "before": {"label": "Before", "value": 2}, "after": {"label": "After", "value": 1.2},
            "decimals": 1, "suffix": "%", "unit": "defect rate", "note": "A 40% relative drop · 6-month payback", "with": "example"},
    "p15": {"type": "timeline", "items": [
        {"label": "Baselines, draft matrix", "sub": "Days 1–30", "icon": "clipboard", "with": 0},
        {"label": "Catchball, projects, owners", "sub": "31–60", "icon": "person", "with": 1},
        {"label": "Check links, review, audit", "sub": "61–90", "icon": "search", "with": 2}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "Which of these belongs in the KPIs / targets dimension, not the breakthrough objectives?",
        "options": ["Become world-class in product quality", "Raise first-pass yield to 99% this year", "Delight every customer"],
        "correct": 1,
        "explanation": "A target is measurable, with a number and a date. The others are directional objectives, "
                       "not measures.",
        "q_script": "Cek cepat. Mana yang termasuk KPI dan target, bukan sasaran terobosan? Pikirkan "
                    "sebentar.",
        "a_script": "Naikkan yield lolos pertama ke sembilan puluh sembilan persen tahun ini. Target ada "
                    "angka dan tanggal. Dua lain arah, bukan ukuran.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "A plant's annual on-time delivery goal has no project linked to it. What should the team "
                    "do FIRST?",
        "options": ["Mark a strong link to the nearest project", "Find or launch a project that can move delivery — or rethink the goal",
                    "Leave it; the KPI will improve on its own"],
        "correct": 1,
        "explanation": "A goal with no supporting project is a gap. Close it with real work, or revise the goal; "
                       "never fill the box with a link that has no mechanism.",
        "q_script": "Satu lagi, skenario. Tujuan pengiriman tahunan pabrik tak punya proyek terkait. Apa yang "
                    "harus tim lakukan dulu? Coba pikirkan.",
        "a_script": "Cari atau mulai proyek yang sungguh menggerakkan pengiriman, atau ubah tujuan. Kaitan "
                    "tanpa mekanisme nyata cuma menutup celah.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
