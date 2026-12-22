"""why_why in Indonesian, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Indonesian neural female voice (id-ID-GadisNeural).

  bash tools/build_hindi.sh why_why_id --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "ww_id"
NAME = "why_why_id"
LANG = "id"
VOICE = "id-ID-GadisNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Indonesian script for the voice. Longest first.
SPOKEN = {
    "X-Matrix": "eks metriks",
    "Why-Why": "wai wai",
    "Pareto": "Pareto",
    "Gemba": "Gemba",
    "5W2H": "lima we dua ha",
    "FMEA": "ef em e a",
    "HDMI": "ha de em i",
    "SOP": "es o pe",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Dua puluh satu ponsel gagal mengisi daya di tes akhir. Jawaban pertama cepat. Salah "
    "operator. Dua hari kemudian, terulang. Pernah alami? Di pelajaran ini, Anda belajar "
    "analisis Why-Why, sering disebut lima why. Anda akan menggali lewat jawaban mudah, ke "
    "penyebab yang bisa dibuktikan dan dikendalikan. Ikuti Neha, insinyur mutu lini ponsel, "
    "saat ia melakukannya."
)
OUTRO_SCRIPT = (
    "Jadi, tiga hal diingat. Mulai dengan masalah yang tajam, dan lindungi pelanggan dulu. "
    "Dukung tiap why dengan bukti, dan uji sebelum disebut akar masalah. Dan perbaiki cara "
    "terjadinya, dan mengapa lolos. Tugas Anda minggu ini. Ambil satu cacat berulang, dan "
    "tulis pernyataan 5W2H-nya. Kerja bagus, pelajaran selesai. Berikutnya, X-Matrix, "
    "menghubungkan strategi dengan tindakan."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Why-Why Is",
        "points": [("Ask why, again and again, with facts", "Analisis Why-Why berarti"),
                   ("Five isn't a rule", "tapi lima bukan aturan"),
                   ("Stop at a cause you can prove & control", "Anda berhenti saat")],
        "example": "Charging failure is the symptom: connector seating, board damage, fixture contact or "
                   "tester setup could cause it.",
        "example_cue": "Di lini Neha",
        "script": "Intinya. Analisis Why-Why berarti bertanya mengapa masalah terjadi, berulang kali, "
                  "dengan fakta tiap jawaban. Sering disebut lima why, tapi lima bukan aturan. Anda "
                  "berhenti saat menemukan penyebab yang terbukti dan terkendali. Di lini Neha, gagal isi "
                  "daya adalah gejala. Bisa dudukan konektor, kerusakan papan, kontak fixture, atau setelan "
                  "tester. Belum satu pun akar masalah sebelum diuji. Apa kaitannya dengan alat lain?",
    },
    {
        "key": "p02", "num": 2, "title": "Why-Why & Root Cause Analysis",
        "points": [("One tool inside root cause analysis", "Why-Why satu alat"),
                   ("Go to the real place, see the real product", "Pergi ke tempat nyata"),
                   ("What evidence supports this why?", "tanyakan bukti apa"),
                   ("Human action is a clue, not the answer", "Anggap tindakan manusia")],
        "example": "Missing screws on an audio line: 'operator forgot' wasn't enough — the team checked the "
                   "feeder and sequence.",
        "example_cue": "Saat sekrup hilang",
        "script": "Why-Why satu alat dalam analisis akar masalah. Tulang ikan, diagram Pareto, dan "
                  "eksperimen ada di sampingnya. Paling cocok untuk rantai sebab-akibat jelas. Pergi ke "
                  "tempat nyata, lihat produk asli. Di tiap langkah, tanyakan bukti apa yang mendukung why "
                  "ini. Anggap tindakan manusia sebagai petunjuk, bukan jawaban akhir. Saat sekrup hilang "
                  "di lini audio, operator lupa tidak cukup. Tim memeriksa feeder dan urutannya. Jadi mulai "
                  "dari mana?",
    },
    {
        "key": "p03", "num": 3, "title": "Step 1: Define with 5W2H",
        "points": [("A sharp problem statement", "Mulai dengan pernyataan masalah"),
                   ("5W2H: what, where, when, how found, how many", "Pakai 5W2H"),
                   ("Include the last known good", "Sertakan kondisi baik terakhir")],
        "example": "Line 2: 21 of 700 phones (3%) failed charging after the 11:00 fixture change; the shift "
                   "before ran under 0.5%.",
        "example_cue": "Di Lini dua",
        "script": "Mulai dengan pernyataan masalah yang tajam. Masalah kabur, jawaban kabur. Pakai 5W2H. "
                  "Apa yang gagal, di mana, kapan, cara ditemukan, dan berapa. Sertakan kondisi baik "
                  "terakhir. Ini pernyataan Neha. Di Lini dua, dua puluh satu dari tujuh ratus ponsel gagal "
                  "isi daya. Itu tiga persen, tepat setelah ganti fixture jam sebelas. Shift sebelumnya di "
                  "bawah setengah persen. Lihat, itu sudah banyak bicara. Lalu ponsel yang sudah dibuat?",
    },
    {
        "key": "p04", "num": 4, "title": "Step 2: Contain First",
        "points": [("Protect your customer first", "lindungi pelanggan Anda"),
                   ("Find the last known good point", "Cari titik baik terakhir"),
                   ("Hold stock physically and in the system", "Tahan stok itu"),
                   ("Reconcile every unit", "Lalu cocokkan tiap unit")],
        "example": "Sorting 100% protects the customer — it doesn't prove you've removed the cause.",
        "example_cue": "Sortir seratus persen",
        "script": "Sebelum menganalisis, lindungi pelanggan Anda. Penahanan membatasi risiko selama "
                  "diselidiki. Cari titik baik terakhir, dan tiap serial atau lot sejak itu. Tahan stok itu "
                  "secara fisik, dan di sistem. Lalu cocokkan tiap unit. Disortir, gagal, dikerjakan ulang, "
                  "dirilis, atau tertunda. Neha menahan tiap ponsel sejak ganti fixture. Tapi ada jebakan. "
                  "Sortir seratus persen melindungi pelanggan. Itu tak membuktikan penyebabnya hilang. Lalu "
                  "apa berikutnya?",
    },
    {
        "key": "p05", "num": 5, "title": "Step 3: Facts at the Gemba",
        "points": [("Compare failed vs known-good units", "bandingkan unit gagal"),
                   ("Check settings, fixtures, versions, lots", "Periksa setelan"),
                   ("Preserve evidence before adjusting", "Amankan bukti"),
                   ("Saw · source · might mean", "Buat tiga kolom")],
        "example": "Neha photographed and labeled each failed phone by serial, then pulled the tester and "
                   "maintenance logs.",
        "example_cue": "Neha memotret",
        "script": "Analisis Anda sebaik bukti Anda. Pergi ke Gemba, bandingkan unit gagal dengan unit yang "
                  "baik. Periksa setelan, fixture, kalibrasi, versi software, dan lot pemasok. Amankan "
                  "bukti sebelum ada yang mengubah apa pun. Neha memotret dan melabeli tiap ponsel gagal "
                  "per nomor serial. Lalu ia menarik log tester dan catatan perawatan. Buat tiga kolom. Apa "
                  "yang dilihat, dari mana, dan apa artinya. Kini Anda siap bertanya why.",
    },
    {
        "key": "p06", "num": 6, "title": "Step 4: Build the Chain",
        "points": [("Start from the observed event", "Tulis kejadian yang diamati"),
                   ("Each arrow is a claim you can check", "Tiap panah adalah klaim"),
                   ("Facts, not 'carelessness'", "Pakai fakta spesifik"),
                   ("Branch when causes combine", "Cabangkan rantai")],
        "example": "Wrong carton label → old print job → software allowed it → printer not linked to the "
                   "scanned product.",
        "example_cue": "Label karton salah",
        "script": "Tulis kejadian yang diamati di atas. Tanyakan mengapa terjadi. Lalu tanyakan mengapa "
                  "kondisi itu ada. Tiap panah adalah klaim yang harus bisa dicek. Tanya mengapa cacat "
                  "terjadi, bukan siapa salah. Pakai fakta spesifik, bukan label seperti ceroboh. Contoh "
                  "packing. Label karton salah berasal dari cetakan lama. Software membiarkannya, sebab "
                  "printer tak terhubung ke produk yang dipindai. Cabangkan rantai bila penyebabnya lebih "
                  "dari satu.",
    },
    {
        "key": "p07", "num": 7, "title": "Occurrence, Escape & System",
        "points": [("Occurrence: how the defect was made", "Penyebab kejadian"),
                   ("Escape: why nobody caught it", "Penyebab lolos"),
                   ("System: why controls missed the risk", "Dan penyebab sistem"),
                   ("Each needs its own fix", "Tiap rantai butuh")],
        "example": "Fixture allows partial battery seating (occurrence); final test missed intermittent "
                   "contact (escape).",
        "example_cue": "Di lini Neha",
        "script": "Analisis lengkap biasanya punya beberapa rantai. Penyebab kejadian menjelaskan bagaimana "
                  "cacat dibuat. Penyebab lolos menjelaskan mengapa tak tertangkap. Dan penyebab sistem "
                  "menjelaskan mengapa kontrol Anda melewatkan risiko itu. Di lini Neha, fixture bisa "
                  "membuat baterai terpasang sebagian. Itu kejadian. Tes akhir tak mengecek kontak "
                  "putus-sambung. Itu lolos. Tiap rantai butuh perbaikan sendiri. Tapi bila penyebabnya "
                  "banyak?",
    },
    {
        "key": "p08", "num": 8, "title": "Fishbone & Pareto",
        "points": [("Fishbone: 6 cause groups", "Diagram tulang ikan mengelompokkan"),
                   ("Pareto: rank by frequency", "Diagram Pareto mengurutkan"),
                   ("Rare safety risks still matter", "Tapi risiko keselamatan"),
                   ("A fishbone is guesses, not proof", "tulang ikan adalah daftar")],
        "example": "Neha's top two defect types made up 65% of the total — that's where she focused first.",
        "example_cue": "Dua jenis cacat teratas Neha",
        "script": "Bila banyak kemungkinan, mulai luas. Diagram tulang ikan mengelompokkan ide ke orang, "
                  "mesin, metode, material, pengukuran, dan lingkungan. Diagram Pareto mengurutkan cacat "
                  "menurut frekuensinya. Dua jenis cacat teratas Neha mencakup enam puluh lima persen "
                  "total. Di situlah ia fokus dulu. Tapi risiko keselamatan yang jarang tetap penting. Dan "
                  "ingat, tulang ikan adalah daftar dugaan, bukan bukti. Lalu cara membuktikannya?",
    },
    {
        "key": "p09", "num": 9, "title": "Prove the Cause",
        "points": [("Predict what should change", "Sebelum uji coba"),
                   ("Keep other factors fixed", "Jaga faktor lain tetap"),
                   ("Test good and bad, across shifts", "Uji kondisi baik dan buruk")],
        "example": "Good vs worn fixture pins, with the same parts: the failures followed the worn pins.",
        "example_cue": "Neha menduga",
        "script": "Rantai logis saja tak cukup. Anda harus mengujinya. Sebelum uji coba, tulis apa yang "
                  "harus berubah jika penyebab Anda benar. Jaga faktor lain tetap, seperti lot material dan "
                  "versi program. Uji kondisi baik dan buruk, lintas shift. Neha menduga pin fixture aus. "
                  "Ia mencoba pin baik dan pin aus, dengan part yang sama. Kegagalan mengikuti pin aus. Apa "
                  "yang akan membuktikan ia salah? Kegagalan yang tetap di pin baik.",
    },
    {
        "key": "p10", "num": 10, "title": "Corrective Action & Poka Yoke",
        "points": [("Fix the cause, not the symptom", "Kini perbaiki penyebabnya"),
                   ("Engineered prevention beats reminders", "Pencegahan rekayasa"),
                   ("Fix occurrence + independent escape check", "Perbaiki kejadiannya"),
                   ("Update FMEA, SOP, training", "Lalu perbarui FMEA")],
        "example": "Wrong audio labels: the printer now needs a matching serial scan first. Retraining "
                   "relies on memory.",
        "example_cue": "Untuk label salah",
        "script": "Kini perbaiki penyebabnya, bukan gejala saja. Pencegahan rekayasa lebih baik dari "
                  "pengingat. Misal fixture berkunci, interlock barcode, sensor kehadiran. Perbaiki "
                  "kejadiannya, tambah cek independen untuk lolosnya. Lalu perbarui FMEA, SOP, dan "
                  "pelatihan. Untuk label salah di perangkat audio, printer kini perlu scan serial cocok "
                  "dulu. Mengapa latih ulang lemah? Ia andalkan ingatan, dan ingatan gagal. Apa tanda "
                  "perbaikan berhasil?",
    },
    {
        "key": "p11", "num": 11, "title": "Verify & Close",
        "points": [("Finished ≠ proven", "Menyelesaikan tindakan"),
                   ("Challenge: good, bad, boundary samples", "Uji kontrol baru"),
                   ("Watch recurrence and yield", "Pantau pengulangan"),
                   ("No new downtime or false rejects", "Cek Anda tak menciptakan")],
        "example": "Neha's closure rule: zero repeats over 10 production days, challenge tests passed, every "
                   "suspect unit accounted for.",
        "example_cue": "Neha menetapkan aturan penutupan",
        "script": "Menyelesaikan tindakan tak sama dengan membuktikan hasilnya. Uji kontrol baru dengan "
                  "sampel baik, buruk, batas. Pantau pengulangan dan first-pass yield lintas shift, model, "
                  "dan changeover. Cek Anda tak menciptakan downtime atau reject palsu baru. Neha "
                  "menetapkan aturan penutupan dengan pabrik. Nol pengulangan dalam sepuluh hari kerja, uji "
                  "tantangan lulus, tiap unit tersangka tercatat. Pabrik Anda perlu aturan sendiri. Lalu "
                  "Quality menyetujui.",
    },
    {
        "key": "p12", "num": 12, "title": "Why-Why KPIs",
        "points": [("Measure speed and results", "Ukur kecepatan dan hasil"),
                   ("Leading: fast containment, verified actions", "Ukuran awal"),
                   ("Lagging: defect rate, recurrence", "Ukuran akhir"),
                   ("Keep definitions stable", "Jaga definisi tetap")],
        "example": "50 → 15 defects = a 70% drop. ₹1.2 lakh cost, ₹30,000 saved a month = 4-month payback.",
        "example_cue": "Cacat Neha turun",
        "script": "Ukur kecepatan dan hasil. Ukuran awal mencakup penahanan cepat dan tindakan "
                  "terverifikasi. Ukuran akhir mencakup tingkat cacat dan pengulangan. Jaga definisi tetap, "
                  "agar angka tak membaik karena definisinya diubah. Cacat Neha turun dari lima puluh ke "
                  "lima belas, volume sama. Itu turun tujuh puluh persen. Biayanya satu koma dua lakh "
                  "rupee, hemat tiga puluh ribu sebulan. Jadi balik modal dalam empat bulan. Mana yang "
                  "dipantau tim Anda kini?",
    },
    {
        "key": "p13", "num": 13, "title": "Case Study: Charging Failure",
        "points": [("Phone or tester? Test that first", "Salahnya di ponsel"),
                   ("Retested on a second tester: still failed", "Ia menguji ulang ponsel gagal"),
                   ("Worn pin on the assembly fixture", "Konektor baterai terpasang"),
                   ("Fix: new pins, life limits, setup check", "Perbaikannya pin baru")],
        "example": "The failed phones failed again on a second tester: the phones really were faulty.",
        "example_cue": "Di sana pun gagal",
        "script": "Begini kasus Neha tersusun. Salahnya di ponsel, atau di tester? Ia menguji ulang ponsel "
                  "gagal di tester kedua. Di sana pun gagal, jadi ponselnya memang rusak. Rantainya begini. "
                  "Konektor baterai terpasang setengah, karena pin pegas aus di fixture perakitan baru tak "
                  "menekannya penuh. Pin aus karena tak ada interval penggantian. Perbaikannya pin baru, "
                  "batas umur, dan cek setup. Apakah Anda akan mengecek tester dulu?",
    },
    {
        "key": "p14", "num": 14, "title": "Set-Top Box & Audio",
        "points": [("Different products, different evidence", "Produk berbeda butuh"),
                   ("Set-top box: HDMI soldering, firmware, tester", "Pada set-top box"),
                   ("Audio: trace kit, packing sequence, scans", "Pada perangkat audio"),
                   ("Deploy proven fixes to similar lines", "Setelah perbaikan terbukti")],
        "example": "Missing remote: the kit skipped it, then the carton closed without a remote scan.",
        "example_cue": "Kit melewatkan remote",
        "script": "Produk berbeda butuh bukti berbeda. Pada set-top box tanpa tampilan, Anda cek solder "
                  "HDMI, firmware, dan setelan tester. Dan tanyakan mengapa cek tampilan di akhir lini "
                  "melewatkannya. Pada perangkat audio tanpa remote, telusuri kit, urutan packing, dan "
                  "scan. Kit melewatkan remote. Lalu karton ditutup tanpa scan remote. Setelah perbaikan "
                  "terbukti, terapkan juga ke lini serupa. Siap untuk rencana penerapan?",
    },
    {
        "key": "p15", "num": 15, "title": "90-Day Deployment",
        "points": [("Pilot line + a few facilitators", "Mulai dengan satu lini pilot"),
                   ("Days 1–30: triggers, roles, templates", "Di tiga puluh hari pertama"),
                   ("Days 31–60: investigate, test hypotheses", "Tiga puluh berikutnya"),
                   ("Days 61–90: challenge, update, spread", "Tiga puluh terakhir")],
        "example": "Audit for real samples and verified links — not neat forms.",
        "example_cue": "Audit sampel nyata",
        "script": "Jadikan Why-Why bagian kerja harian. Mulai dengan satu lini pilot berisiko tinggi, latih "
                  "beberapa fasilitator. Di tiga puluh hari pertama, tetapkan pemicu, peran, template. Tiga "
                  "puluh berikutnya, jalankan investigasi nyata, uji hipotesis. Tiga puluh terakhir, uji "
                  "perbaikan, perbarui kontrol, sebarkan pelajarannya. Audit sampel nyata, kaitan teruji, "
                  "bukan formulir rapi. Ingat, tanya why hingga penyebab terbukti. Lalu buat mustahil "
                  "terulang.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "flow", "items": [
        {"label": "Why?", "sub": "Backed by a fact", "icon": "search", "with": 0},
        {"label": "Why again?", "sub": "Five isn't a rule", "icon": "count", "with": 1},
        {"label": "A cause you can prove & control", "icon": "key", "tone": "good", "with": 2}],
        "then": {"type": "icons", "with": "example", "items": [
            {"label": "Connector seating", "icon": "pin", "with": "example"},
            {"label": "Board damage", "icon": "chip", "with": "example"},
            {"label": "Fixture contact", "icon": "wrench", "with": "example"},
            {"label": "Tester setup", "icon": "test", "with": "example"}]}},
    "p02": {"type": "icons", "items": [
        {"label": "Why-Why", "sub": "One tool of many", "icon": "search", "tone": "good", "with": 0},
        {"label": "Real place, real product", "icon": "walk", "with": 1},
        {"label": "Evidence for every why", "icon": "clipboard", "with": 2},
        {"label": "People are a clue", "icon": "person", "with": 3}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Operator forgot", "sub": "Not enough", "icon": "person", "with": "example"},
            {"label": "Check the feeder and sequence", "sub": "Facts", "icon": "search", "with": "example"}]}},
    "p03": {"type": "doc", "items": [
        {"label": "Problem statement · Line 2", "icon": "label", "with": 0},
        {"label": "What: charging failure at final test", "icon": "power", "with": 1},
        {"label": "When: after the 11:00 fixture change", "icon": "clock", "with": 1},
        {"label": "How many: 21 of 700 phones (3%)", "icon": "count", "with": 1},
        {"label": "Last known good: under 0.5%", "icon": "check", "with": 2}]},
    "p04": {"type": "flow", "items": [
        {"label": "Protect the customer", "icon": "shield", "with": 0},
        {"label": "Find the last known good", "icon": "search", "with": 1},
        {"label": "Hold stock: floor and system", "icon": "lock", "with": 2},
        {"label": "Reconcile every unit", "icon": "count", "tone": "good", "with": 3}]},
    "p05": {"type": "icons", "items": [
        {"label": "Failed vs known-good", "icon": "scale", "with": 0},
        {"label": "Settings, versions, lots", "icon": "gear", "with": 1},
        {"label": "Preserve the evidence", "icon": "camera", "with": 2},
        {"label": "Saw · source · meaning", "icon": "clipboard", "with": 3}]},
    "p06": {"type": "icons", "items": [
        {"label": "Start from the event", "icon": "search", "with": 0},
        {"label": "Each arrow: a claim to check", "icon": "check", "with": 1},
        {"label": "Facts, not labels", "icon": "cross", "tone": "bad", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Wrong carton label", "icon": "label", "tone": "bad", "with": "example"},
            {"label": "Old print job", "icon": "sequence", "with": "example"},
            {"label": "Software allowed it", "icon": "chip", "with": "example"},
            {"label": "Printer not linked to the scan", "icon": "barcode", "tone": "good", "with": "example"}]}},
    "p07": {"type": "icons", "items": [
        {"label": "Occurrence", "sub": "How it was made", "icon": "wrench", "with": 0},
        {"label": "Escape", "sub": "Why nobody caught it", "icon": "search", "with": 1},
        {"label": "System", "sub": "Why controls missed it", "icon": "gear", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Fixture allows partial seating", "sub": "Occurrence", "icon": "pin", "tone": "bad", "with": "example"},
            {"label": "Final test misses intermittent contact", "sub": "Escape", "icon": "test", "tone": "bad", "with": "example"},
            {"label": "A fix for each", "icon": "check", "tone": "good", "with": 3}]}},
    "p08": {"type": "icons", "items": [
        {"label": "Fishbone: 6 groups", "icon": "gear", "with": 0},
        {"label": "Pareto: rank by count", "icon": "chartUp", "with": 1},
        {"label": "Rare safety risks", "icon": "warning", "tone": "bad", "with": 2},
        {"label": "Guesses, not proof", "icon": "search", "with": 3}],
        "then": {"type": "bars", "label": "", "note": "Top two = 65% of defects", "with": "example", "items": [
            {"label": "Type 1", "value": 40, "tone": "bad", "with": "example"},
            {"label": "Type 2", "value": 25, "tone": "bad", "with": "example"},
            {"label": "Type 3", "value": 15, "with": "example"},
            {"label": "Type 4", "value": 12, "with": "example"},
            {"label": "Other", "value": 8, "with": "example"}]}},
    "p09": {"type": "steps", "items": [
        {"label": "Predict the change", "with": 0}, {"label": "Fix other factors", "with": 1},
        {"label": "Test good and bad", "with": 2}, {"label": "Across shifts", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Worn pins", "sub": "Failures followed", "icon": "pin", "with": "example"},
            {"label": "Good pins", "sub": "Same parts passed", "icon": "check", "with": "example"}]}},
    "p10": {"type": "ladder", "top": "STRONGEST", "bottom": "WEAKEST", "items": [
        {"label": "Keyed fixture, interlock", "icon": "key", "with": 1},
        {"label": "Presence sensor", "icon": "sensor", "with": 1},
        {"label": "Independent escape check", "icon": "search", "with": 2},
        {"label": "Retraining, reminders", "icon": "warning", "tone": "bad", "with": "example"}]},
    "p11": {"type": "icons", "items": [
        {"label": "Known-good", "icon": "check", "tone": "good", "with": 1},
        {"label": "Known-bad", "icon": "cross", "tone": "bad", "with": 1},
        {"label": "Boundary samples", "icon": "scale", "with": 1},
        {"label": "Recurrence and yield", "icon": "chartUp", "with": 2}],
        "then": {"type": "doc", "with": "example", "items": [
            {"label": "Closure rule · Line 2", "icon": "label", "with": "example"},
            {"label": "Zero repeats in 10 production days", "icon": "calendar", "with": "example"},
            {"label": "Challenge tests passed", "icon": "test", "with": "example"},
            {"label": "Every suspect unit accounted for", "icon": "count", "with": "example"},
            {"label": "Quality signs it off", "icon": "person", "with": "example"}]}},
    "p12": {"type": "icons", "items": [
        {"label": "Speed and results", "icon": "clock", "with": 0},
        {"label": "Leading: fast containment", "icon": "shield", "with": 1},
        {"label": "Lagging: defects, repeats", "icon": "chartDown", "with": 2},
        {"label": "Stable definitions", "icon": "scale", "with": 3}],
        "then": {"type": "compare", "before": {"label": "Before", "value": 50}, "after": {"label": "After", "value": 15},
                 "unit": "charging defects, same volume", "note": "A 70% drop · 4-month payback", "with": "example"}},
    "p13": {"type": "flow", "items": [
        {"label": "Phone or tester?", "icon": "search", "with": 0},
        {"label": "Second tester: still failed", "icon": "test", "with": 1},
        {"label": "Worn assembly-fixture pin, no replacement interval", "icon": "pin", "tone": "bad", "with": 2},
        {"label": "New pins, life limits, setup check", "icon": "check", "tone": "good", "with": 3}]},
    "p14": {"type": "icons", "items": [
        {"label": "Set-top box", "sub": "HDMI, firmware, tester", "icon": "chip", "with": 1},
        {"label": "Audio device", "sub": "Kit, sequence, scans", "icon": "wave", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Kit skipped the remote", "icon": "tray", "tone": "bad", "with": "example"},
            {"label": "Carton closed, no remote scan", "icon": "box", "tone": "bad", "with": "example"},
            {"label": "Spread the proven fix", "icon": "sequence", "tone": "good", "with": 3}]}},
    "p15": {"type": "timeline", "items": [
        {"label": "Triggers, roles, templates", "sub": "Days 1–30", "icon": "clipboard", "with": 1},
        {"label": "Investigate, test hypotheses", "sub": "31–60", "icon": "search", "with": 2},
        {"label": "Challenge, update, spread", "sub": "61–90", "icon": "chartUp", "with": 3}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p07",
        "question": "Final test didn't detect a half-seated battery connector. What kind of cause is that?",
        "options": ["Occurrence cause", "Escape cause", "System cause"],
        "correct": 1,
        "explanation": "The defect was made earlier (occurrence). The escape cause explains why the detection "
                       "barrier — here, final test — didn't catch it.",
        "q_script": "Cek cepat. Tes akhir tak mendeteksi konektor baterai terpasang setengah. Penyebab jenis "
                    "apa itu? Pikirkan sebentar.",
        "a_script": "Itu penyebab lolos. Cacat dibuat lebih dulu. Penyebab lolos jelaskan mengapa cek tak "
                    "menangkap.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "30 cartons got wrong labels and someone says “operator error”. What should the team do "
                    "FIRST?",
        "options": ["Retrain the operator and close it", "Contain suspect cartons, then ask why the process allowed it",
                    "Put a reminder sign at packing"],
        "correct": 1,
        "explanation": "Contain first, then find why the process allowed a wrong label at all. Retraining or a "
                       "sign relies on memory, so it rarely stops a repeat.",
        "q_script": "Satu lagi, kali ini skenario. Tiga puluh karton salah label, ada yang bilang salah "
                    "operator. Apa yang tim lakukan dulu? Coba pikirkan.",
        "a_script": "Tahan dulu karton tersangka. Lalu tanya mengapa proses membiarkan label salah. Latih "
                    "ulang atau tanda andalkan ingatan, jadi jarang cegah terulang.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
