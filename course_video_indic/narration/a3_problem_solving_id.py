"""a3_problem_solving in Indonesian, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Indonesian neural female voice (id-ID-GadisNeural).

  bash tools/build_hindi.sh a3_problem_solving_id --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "a3_id"
NAME = "a3_problem_solving_id"
LANG = "id"
VOICE = "id-ID-GadisNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Indonesian script for the voice. Longest first.
SPOKEN = {
    "Burn Down Chart": "bern daun cart",
    "Five Whys": "faif wais",
    "Ishikawa": "Isikawa",
    "Genbutsu": "Genbutsu",
    "Genjitsu": "Genjitsu",
    "Pareto": "Pareto",
    "Gemba": "Gemba",
    "PDCA": "pe de ce a",
    "MES": "em e es",
    "SOP": "es o pe",
    "A3": "a tiga",
    "3G": "tiga ge",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Lima ratus tujuh puluh enam server gagal tes boot pertama dalam empat minggu. Usulan "
    "perbaikan pertama? Tambah dua inspektor. Pernah mengalaminya? Di pelajaran ini, Anda "
    "akan belajar A3 problem solving. Anda akan melihat cara menceritakan seluruh masalah di "
    "satu halaman, dari gap nyata sampai perbaikan yang terbukti. Kita ikuti Karthik, "
    "insinyur tes di lini perakitan server, saat ia menulis A3 pertamanya."
)
OUTRO_SCRIPT = (
    "Jadi, tiga hal untuk diingat. Mulai dari gap yang terukur, jangan dari penyebab atau "
    "solusi. Pergi dan lihat, dan buktikan tiap penyebab dengan bukti. Dan standarkan hanya "
    "yang benar-benar terbukti oleh pilot. Tugas Anda minggu ini: pilih satu masalah "
    "berulang, dan tulis pernyataan masalahnya di lembar A3. Kerja bagus, pelajaran ini "
    "selesai. Berikutnya, Anda akan belajar Burn Down Chart, memantau pekerjaan terhadap "
    "waktu."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What an A3 Is",
        "points": [("Named after the A3 paper size", "A3 dinamai"),
                   ("The whole problem story on one page", "Ia menceritakan seluruh"),
                   ("Define, find causes, test, sustain", "Anda definisikan masalah"),
                   ("Visual, and built as a team", "Ia visual")],
        "example": "Karthik's report said “operators are careless”. His manager handed back one blank A3 "
                   "sheet.",
        "example_cue": "Laporannya bilang",
        "script": "A3 dinamai dari ukuran kertas. Ia menceritakan seluruh masalah di satu halaman. Anda "
                  "definisikan masalah, cari akar penyebabnya, uji perbaikan, dan pertahankan hasilnya. Ia "
                  "visual, dan dibuat bersama tim. Begini Karthik mengenal A3 pertamanya. Laporannya bilang "
                  "operator ceroboh. Manajernya mengembalikannya, dengan satu lembar A3 kosong. Jadi, apa "
                  "sebenarnya yang disebut masalah?",
    },
    {
        "key": "p02", "num": 2, "title": "Problems Are Gaps",
        "points": [("A problem is a measurable gap", "Masalah adalah gap"),
                   ("Don't jump from complaint to solution", "A3 mencegah Anda melompat"),
                   ("A gap can be measured and investigated", "Gap bisa diukur")],
        "example": "“Operators are careless” is blame. “Boot failures rose to 4.8%” is a gap.",
        "example_cue": "Bandingkan dua pernyataan",
        "script": "Ini ide kuncinya. Masalah adalah gap, antara yang terjadi dan standar yang Anda "
                  "butuhkan. A3 mencegah Anda melompat dari keluhan langsung ke solusi. Bandingkan dua "
                  "pernyataan. Operator ceroboh, itu menyalahkan. Kegagalan boot naik ke empat koma delapan "
                  "persen. Itu gap. Gap bisa diukur. Gap juga bisa diselidiki. Pernyataan mana yang paling "
                  "sering Anda dengar di lantai produksi?",
    },
    {
        "key": "p03", "num": 3, "title": "Where A3 Fits: PDCA",
        "points": [("Problems that keep coming back", "Pakai untuk masalah"),
                   ("Problems teams must solve together", "Ia unggul saat"),
                   ("Built on Plan · Do · Check · Act", "ia mengikuti PDCA")],
        "example": "Karthik's boot failures: repeated, costly and cross-functional.",
        "example_cue": "Kegagalan boot Karthik",
        "script": "Kapan A3 dipakai? Pakai untuk masalah yang terus berulang. Cacat berulang, downtime, "
                  "kekurangan, dan output yang meleset adalah kandidat bagus. Ia unggul saat Produksi, "
                  "Quality, dan Engineering harus bekerja bersama. Dasarnya, ia mengikuti PDCA. Anda "
                  "rencanakan, lalu jalankan pilot kecil. Cek hasilnya terhadap target. Lalu bertindak, "
                  "dengan standarisasi atau berpikir ulang. Kegagalan boot Karthik sangat cocok. Jadi, apa "
                  "isi lembar Anda?",
    },
    {
        "key": "p04", "num": 4, "title": "Anatomy of an A3",
        "points": [("Left: background, current condition, target", "Sisi kiri"),
                   ("Root-cause analysis: why the gap exists", "Analisis akar penyebab menjelaskan"),
                   ("Right: countermeasures, plan, follow-up", "Sisi kanan"),
                   ("Each panel answers one question", "Tiap panel menjawab")],
        "example": "Karthik's sheet: seven panels, one page, read left to right.",
        "example_cue": "Lembar Karthik punya",
        "script": "Bayangkan lembarnya. Sisi kiri menceritakan kisah sejauh ini. Latar belakang: kenapa "
                  "penting sekarang. Kondisi saat ini: apa yang sebenarnya terjadi. Target: hasil apa, "
                  "kapan. Analisis akar penyebab menjelaskan kenapa gap itu ada. Sisi kanan beralih ke "
                  "tindakan: penanggulangan, rencana, tindak lanjut. Tiap panel menjawab satu pertanyaan. "
                  "Lembar Karthik punya tujuh panel, dibaca dari kiri ke kanan. Bisakah Anda sebut "
                  "pertanyaan tiap panel?",
    },
    {
        "key": "p05", "num": 5, "title": "The Problem Statement",
        "points": [("Name the gap, never a cause", "menyebut gap"),
                   ("Line · product · period · measure", "Sebut lininya"),
                   ("Clear denominator, same definitions", "Pakai satu penyebut yang jelas"),
                   ("No blame, no solution", "Tak ada yang disalahkan")],
        "example": "Line 2, last month: 4.8% of 12,000 servers failed first boot test, vs a 1.5% reference.",
        "example_cue": "Ini versi Karthik",
        "script": "Sekarang, panel yang paling sulit dibuat dengan benar. Pernyataan masalah yang baik "
                  "menyebut gap, tapi tak pernah mengklaim penyebab. Sebut lininya, produknya, periodenya, "
                  "dan ukurannya. Pakai satu penyebut yang jelas dan definisi yang sama. Ini versi Karthik. "
                  "Selama sebulan terakhir di Lini Dua, kegagalan tes boot pertama rata-rata empat koma "
                  "delapan persen. Acuannya satu koma lima, dari dua belas ribu server. Perhatikan yang "
                  "tidak ada? Tak ada yang disalahkan, dan tak ada solusi.",
    },
    {
        "key": "p06", "num": 6, "title": "Go and See: the 3G",
        "points": [("Gemba: the real place", "Gemba adalah tempat nyata"),
                   ("Genbutsu: the real things", "Genbutsu berarti"),
                   ("Genjitsu: the real facts", "Genjitsu berarti")],
        "example": "7 of 10 failed servers at the bench: a memory module sitting slightly raised.",
        "example_cue": "Karthik menaruh sepuluh",
        "script": "Sebelum membuka spreadsheet, pergi dan lihat. Lean menyebutnya 3G. Gemba adalah tempat "
                  "nyata, jadi Anda berdiri di stasiun tes. Genbutsu berarti benda nyata, seperti server "
                  "gagal, fixture, dan log tes. Genjitsu berarti fakta nyata, yang Anda cek sendiri. "
                  "Karthik menaruh sepuluh server gagal di meja kerja. Di tujuh di antaranya, satu modul "
                  "memori sedikit terangkat. Akankah laporan pernah menunjukkan itu?",
    },
    {
        "key": "p07", "num": 7, "title": "Data You Can Trust",
        "points": [("One clear definition", "dimulai dengan definisi yang jelas"),
                   ("Count unique units: retests can't hide failures", "Kenapa unik?"),
                   ("Check timestamps, serials, calibration", "Apakah timestamp-nya benar"),
                   ("Line log matches the MES", "Apakah log lini")],
        "example": "First-pass failure rate = unique servers failing their first valid test ÷ unique servers "
                   "tested.",
        "example_cue": "Tingkat gagal first-pass adalah",
        "script": "Data yang baik dimulai dengan definisi yang jelas. Aturan Karthik sederhana. Tingkat "
                  "gagal first-pass adalah server unik yang gagal tes valid pertamanya, dibagi server unik "
                  "yang dites. Kenapa unik? Karena tes ulang bisa menyembunyikan kegagalan, atau menghitung "
                  "satu server dua kali. Lalu cek datanya sendiri. Apakah timestamp-nya benar, dan tiap "
                  "nomor seri unik? Apakah tester terkalibrasi? Apakah log lini cocok dengan MES? Baru "
                  "setelah itu grafik Anda bisa dipercaya.",
    },
    {
        "key": "p08", "num": 8, "title": "Seeing the Gap",
        "points": [("Weekly trend: rising every week", "Tren mingguan Karthik naik"),
                   ("About 400 extra failures", "Itu hampir empat ratus"),
                   ("Pareto: sort failures by mode", "Lalu grafik Pareto")],
        "example": "Memory not detected: 288 of 576 failures, half of the total.",
        "example_cue": "Memori tidak terdeteksi",
        "script": "Jadi, apa yang ditunjukkan grafiknya? Tren mingguan Karthik naik setiap minggu. Di "
                  "minggu keempat, mencapai lima koma lima persen. Pada tingkat acuan, Anda harapkan "
                  "sekitar seratus delapan puluh kegagalan. Ia punya lima ratus tujuh puluh enam. Itu "
                  "hampir empat ratus kelebihannya. Lalu grafik Pareto memilahnya per failure mode. Memori "
                  "tidak terdeteksi, separuhnya. Gap-nya jelas, tapi itu tidak membuktikan penyebab. Anda "
                  "mulai dari mana?",
    },
    {
        "key": "p09", "num": 9, "title": "Target & Scope",
        "points": [("Target: 2% or less within 6 weeks", "Target Karthik jelas"),
                   ("Guardrails: test time, retests, escapes", "Tambahkan juga guardrail"),
                   ("Scope: what's in, what's out", "Lalu tetapkan cakupannya")],
        "example": "Out of scope: loosening the test limits to look better.",
        "example_cue": "Melonggarkan batas tes",
        "script": "Berikutnya, tetapkan target yang bisa diuji. Target Karthik jelas. Turunkan kegagalan "
                  "tes boot pertama di Lini Dua ke dua persen atau kurang, dalam enam minggu. Tambahkan "
                  "juga guardrail, seperti waktu tes, tingkat tes ulang, dan cacat yang lolos. Agar Anda "
                  "tidak menang dengan curang. Lalu tetapkan cakupannya. Kegagalan memori di Lini Dua "
                  "masuk. Melonggarkan batas tes tidak. Anda lihat kenapa itu penting?",
    },
    {
        "key": "p10", "num": 10, "title": "Exploring Causes: Ishikawa",
        "points": [("Think broadly first", "berpikir luas"),
                   ("Six M's: people, machine, method…", "Ia memilah kemungkinan penyebab"),
                   ("Every branch is a guess until checked", "Tiap cabang hanya")],
        "example": "Is insertion trained? Has the chassis changed? Does latching vary by lot?",
        "example_cue": "Tim Karthik bertanya",
        "script": "Sekarang, kenapa gap itu ada? Pertama, berpikir luas dengan diagram Ishikawa. Ia memilah "
                  "kemungkinan penyebab jadi enam M. Manusia, mesin, metode, material, pengukuran, dan "
                  "lingkungan. Tim Karthik bertanya di tiap kategori. Metode pemasangan sudah dilatih? "
                  "Chassis berubah? Kuncian modul beda per lot? Tapi hati-hati. Tiap cabang hanya dugaan "
                  "sampai Anda cek. Bagaimana mempersempitnya?",
    },
    {
        "key": "p11", "num": 11, "title": "Root Cause: Five Whys",
        "points": [("Ask why, step by step", "gali dalam dengan Five Whys"),
                   ("End at a process cause you can fix", "Itu penyebab proses"),
                   ("A chain isn't proof: test it", "Tapi rantai")],
        "example": "Root cause: work instructions weren't reviewed when the chassis changed.",
        "example_cue": "Instruksi kerja tidak ditinjau",
        "script": "Lalu gali dalam dengan Five Whys. Kenapa server gagal tes boot? Modul memori tidak "
                  "terpasang penuh. Kenapa? Latch menutup sebelum modul turun penuh. Kenapa? Chassis baru "
                  "menyisakan sedikit ruang untuk menekan lurus. Kenapa metodenya tidak diubah? Instruksi "
                  "kerja tidak ditinjau saat chassis berubah. Itu penyebab proses yang bisa diperbaiki. "
                  "Tapi rantai bukan bukti. Karthik menekan modul dengan miring, dan kesalahan muncul "
                  "setiap kali.",
    },
    {
        "key": "p12", "num": 12, "title": "Countermeasures & Containment",
        "points": [("Break the verified cause", "memutus penyebabnya"),
                   ("Judge: effect, risk, cost, sustain", "Nilai masing-masing"),
                   ("Contain now, fix for good", "Sementara itu, lakukan containment")],
        "example": "Insertion guide · latch check · work-instruction review on every chassis change",
        "example_cue": "Tim Karthik memilih tiga",
        "script": "Sekarang pilih penanggulangan yang memutus penyebabnya. Tim Karthik memilih tiga. "
                  "Pemandu pemasangan yang menjaga modul tetap lurus. Cek latch sebelum server meninggalkan "
                  "stasiun. Dan tinjauan instruksi kerja di setiap perubahan chassis. Nilai masing-masing "
                  "dari efek, risiko, biaya, dan kemudahan dipertahankan. Sementara itu, lakukan "
                  "containment. Server yang dicurigai ditahan dan dicek ulang. Containment melindungi "
                  "pelanggan, tapi itu bukan perbaikannya.",
    },
    {
        "key": "p13", "num": 13, "title": "Plan & Owners",
        "points": [("One owner, a due date, evidence", "rencana Anda menyebut satu pemilik"),
                   ("Weeks 1–2: confirm cause, pilot", "Test engineering memastikan"),
                   ("Weeks 3–4: update SOP, train every shift", "Maintenance dan produksi"),
                   ("Weeks 5–6: verify the results", "Quality memverifikasi")],
        "example": "Stuck? Escalate with the exact blocker and the decision you need.",
        "example_cue": "Macet?",
        "script": "Tindakan tanpa pemilik jarang terlaksana. Jadi rencana Anda menyebut satu pemilik, "
                  "tenggat, dan bukti untuk tiap tindakan. Test engineering memastikan penyebab di minggu "
                  "pertama. Process engineering menguji pemandu pemasangan di minggu kedua. Maintenance dan "
                  "produksi memperbarui SOP dan melatih semua shift paling lambat minggu keempat. Quality "
                  "memverifikasi hasil di minggu kelima dan keenam. Macet? Eskalasi dengan hambatan yang "
                  "tepat. Bagaimana tahu itu berhasil?",
    },
    {
        "key": "p14", "num": 14, "title": "Pilot & Check",
        "points": [("Same product mix as the baseline", "dengan campuran produk yang sama"),
                   ("4.8% down to 1.6%: target met", "Kegagalan turun"),
                   ("Guardrails checked too", "ia juga cek guardrail"),
                   ("Missed? Revisit the cause, not the target", "Kalau tidak")],
        "example": "Pilot: 48 failures in 3,000 servers = 1.6%.",
        "example_cue": "Karthik menjalankannya",
        "script": "Pilot adalah eksperimen, bukan pengumuman. Karthik menjalankannya pada tiga ribu server, "
                  "dengan campuran produk yang sama seperti baseline. Kegagalan turun ke satu koma enam "
                  "persen. Target tercapai. Tapi ia juga cek guardrail. Waktu tes tetap stabil, dan tak ada "
                  "failure mode lain yang naik. Apakah bertahan di setiap shift? Ya. Kalau tidak, Anda "
                  "tinjau ulang penyebabnya, jangan diam-diam mengubah target.",
    },
    {
        "key": "p15", "num": 15, "title": "Sustain & Your 30-Day A3",
        "points": [("Update SOP, checklist, training", "Perbarui SOP"),
                   ("Shift-start check; review at 30/60/90 days", "Tambahkan cek latch"),
                   ("Copy only to lines that truly match", "Terapkan ke lini lain"),
                   ("Your own A3 in 30 days", "Sekarang giliran Anda")],
        "example": "Days 1–5: one real problem, baseline at the gemba. Day 20: causes and pilot. Day 30: "
                   "present your A3.",
        "example_cue": "Dalam lima hari pertama",
        "script": "Terakhir, jadikan cara baru sebagai cara normal. Perbarui SOP, checklist, dan "
                  "pelatihannya. Tambahkan cek latch di setiap awal shift, dan tinjau trennya di hari "
                  "ketiga puluh, enam puluh, dan sembilan puluh. Terapkan ke lini lain hanya setelah dicek "
                  "sama. Sekarang giliran Anda. Dalam lima hari pertama, pilih satu masalah nyata dan cek "
                  "baseline-nya di Gemba. Di hari kedua puluh, verifikasi penyebab dan jalankan pilot. Di "
                  "hari ketiga puluh, presentasikan A3 Anda.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "A3 paper size", "icon": "label", "with": 0},
        {"label": "One-page story", "icon": "clipboard", "with": 1},
        {"label": "Causes, tests, results", "icon": "search", "with": 2},
        {"label": "Built as a team", "icon": "person", "with": 3}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "“Operators are careless”", "sub": "Karthik's first report", "icon": "cross", "tone": "bad", "with": "example"},
            {"label": "One blank A3 sheet", "sub": "His manager's answer", "icon": "clipboard", "tone": "good", "with": "example"}]}},
    "p02": {"type": "versus", "items": [
        {"label": "Blame", "sub": "“Operators are careless”", "icon": "person", "tone": "bad", "with": "example"},
        {"label": "Gap", "sub": "Boot failures up to 4.8%", "icon": "chartUp", "tone": "good", "with": "example"}]},
    "p03": {"type": "icons", "items": [
        {"label": "Repeated defects", "icon": "warning", "with": 0},
        {"label": "Downtime, shortages", "icon": "clock", "with": 0},
        {"label": "Cross-functional", "icon": "person", "with": 1}],
        "then": {"type": "flow", "with": 2, "items": [
            {"label": "Plan", "icon": "clipboard", "with": 2},
            {"label": "Do", "sub": "Small pilot", "icon": "wrench", "with": 2},
            {"label": "Check", "sub": "Against target", "icon": "search", "with": 2},
            {"label": "Act", "sub": "Standardize", "icon": "check", "tone": "good", "with": 2}]}},
    "p04": {"type": "doc", "items": [
        {"label": "Background · why now", "icon": "label", "with": 0},
        {"label": "Current condition · target", "icon": "chartUp", "with": 0},
        {"label": "Root cause · why the gap", "icon": "search", "with": 1},
        {"label": "Countermeasures · plan", "icon": "wrench", "with": 2},
        {"label": "Follow-up · did it work?", "icon": "check", "with": 2}]},
    "p05": {"type": "versus", "items": [
        {"label": "Weak", "sub": "“Quality is poor everywhere”", "icon": "cross", "tone": "bad", "with": 0},
        {"label": "Precise", "sub": "Line 2 · last month · 4.8% vs 1.5%", "icon": "check", "tone": "good", "with": "example"}]},
    "p06": {"type": "icons", "items": [
        {"label": "Gemba", "sub": "Real place", "icon": "walk", "with": 0},
        {"label": "Genbutsu", "sub": "Real things", "icon": "chip", "with": 1},
        {"label": "Genjitsu", "sub": "Real facts", "icon": "search", "with": 2}],
        "then": {"type": "stat", "value": 7, "suffix": " / 10", "icon": "chip", "label": "failed servers on the bench",
                 "unit": "a memory module sitting slightly raised", "with": "example"}},
    "p07": {"type": "flow", "items": [
        {"label": "Clear definition", "icon": "clipboard", "with": 0},
        {"label": "Unique servers", "icon": "count", "with": 1},
        {"label": "Timestamps, serials", "icon": "barcode", "with": 2},
        {"label": "Log matches MES", "icon": "check", "tone": "good", "with": 3}]},
    "p08": {"type": "bars", "label": "", "note": "First boot-test failures per 1,000 servers, by week", "items": [
        {"label": "W1", "value": 41, "with": 0},
        {"label": "W2", "value": 46, "with": 0},
        {"label": "W3", "value": 50, "with": 0},
        {"label": "W4", "value": 55, "tone": "bad", "with": 0}],
        "then": {"type": "bars", "label": "", "note": "Failure modes: 576 first-pass failures", "with": 2, "items": [
            {"label": "Memory", "value": 288, "tone": "bad", "with": 2},
            {"label": "Fan", "value": 144, "with": 2},
            {"label": "Network", "value": 86, "with": 2},
            {"label": "Other", "value": 58, "with": 2}]}},
    "p09": {"type": "icons", "items": [
        {"label": "Target", "sub": "≤ 2% in 6 weeks", "icon": "pin", "tone": "good", "with": 0},
        {"label": "Guardrails", "sub": "Test time, retests, escapes", "icon": "shield", "with": 1}],
        "then": {"type": "versus", "with": 2, "items": [
            {"label": "Out of scope", "sub": "Loosening test limits", "icon": "cross", "tone": "bad", "with": 2},
            {"label": "In scope", "sub": "Memory failures, Line 2", "icon": "check", "tone": "good", "with": 2}]}},
    "p10": {"type": "icons", "items": [
        {"label": "People", "icon": "person", "with": 1},
        {"label": "Machine", "icon": "gear", "with": 1},
        {"label": "Method", "icon": "clipboard", "with": 1},
        {"label": "Material", "icon": "box", "with": 1},
        {"label": "Measurement", "icon": "scale", "with": 1},
        {"label": "Environment", "icon": "wave", "with": 1}]},
    "p11": {"type": "steps", "items": [
        {"label": "Module not fully seated", "with": 0},
        {"label": "Latch closed too early", "with": 0},
        {"label": "Less room in new chassis", "with": 0},
        {"label": "Instructions not reviewed", "with": "example"}],
        "then": {"type": "stat", "value": 100, "suffix": "%", "icon": "test", "label": "fault reproduced",
                 "unit": "pressing modules at an angle", "with": 2}},
    "p12": {"type": "flow", "items": [
        {"label": "Insertion guide", "icon": "shape", "with": "example"},
        {"label": "Latch check", "icon": "sensor", "with": "example"},
        {"label": "Review on chassis change", "icon": "clipboard", "tone": "good", "with": "example"}],
        "then": {"type": "flow", "with": 2, "items": [
            {"label": "Containment", "sub": "Protects the customer now", "icon": "lock", "with": 2},
            {"label": "Countermeasure", "sub": "Removes the cause for good", "icon": "key", "tone": "good", "with": 2}]}},
    "p13": {"type": "timeline", "items": [
        {"label": "Confirm cause, pilot", "sub": "Weeks 1–2", "icon": "test", "with": 1},
        {"label": "Update SOP, train", "sub": "Weeks 3–4", "icon": "clipboard", "with": 2},
        {"label": "Verify results", "sub": "Weeks 5–6", "icon": "check", "tone": "good", "with": 3}]},
    "p14": {"type": "compare", "before": {"label": "Baseline", "value": 4.8}, "after": {"label": "Pilot", "value": 1.6},
            "decimals": 1, "suffix": "%", "unit": "servers failing first boot test",
            "note": "Target ≤ 2%: met", "with": 1},
    "p15": {"type": "timeline", "items": [
        {"label": "One real problem, baseline", "sub": "Days 1–5", "icon": "walk", "with": "example"},
        {"label": "Causes and pilot", "sub": "By day 20", "icon": "search", "with": "example"},
        {"label": "Present your A3", "sub": "Day 30", "icon": "clipboard", "tone": "good", "with": "example"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "Which is the best A3 problem statement?",
        "options": ["Operators are careless when fitting memory",
                    "Line 2 first boot-test failures averaged 4.8% vs 1.5% over 4 weeks",
                    "We need two more inspectors at test"],
        "correct": 1,
        "explanation": "It names the line, period and measure, with a reference, and claims no cause. The others "
                       "are a blame and a solution.",
        "q_script": "Cek singkat. Mana pernyataan masalah A3 yang terbaik? Pikirkan beberapa detik.",
        "a_script": "Yang kedua. Ia menyebut lini, periode, dan ukurannya, dan tidak mengklaim penyebab. Yang "
                    "lain adalah menyalahkan dan solusi.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "Karthik's pilot meets the target, but the retest rate doubles. What should he do?",
        "options": ["Standardize anyway: the target is met",
                    "Investigate the guardrail before standardizing",
                    "Raise the target to 3% to be safe"],
        "correct": 1,
        "explanation": "A guardrail moved, so the change may be hiding failures in retests instead of removing "
                       "them. Understand it before you standardize.",
        "q_script": "Satu lagi, skenario. Pilot Karthik capai target, tapi tingkat tes ulang naik dua kali "
                    "lipat. Apa yang harus ia lakukan? Pikirkan sejenak.",
        "a_script": "Selidiki sebelum standarisasi. Satu guardrail bergeser, jadi perbaikan mungkin "
                    "menyembunyikan kegagalan, bukan menghapusnya.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
