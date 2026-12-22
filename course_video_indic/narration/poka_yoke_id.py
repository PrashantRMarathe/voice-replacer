"""poka_yoke in Indonesian, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Indonesian neural female voice (id-ID-GadisNeural).

  bash tools/build_hindi.sh poka_yoke_id --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "pk_id"
NAME = "poka_yoke_id"
LANG = "id"
VOICE = "id-ID-GadisNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Indonesian script for the voice. Longest first.
SPOKEN = {
    "Shigeo Shingo": "Sigeo Singo",
    "Poka Yokes": "Poka Yoke",
    "Poka Yoke": "Poka Yoke",
    "Pareto": "Pareto",
    "QRQC": "ki er ki ce",
    "FMEA": "ef em e a",
    "NVR": "en ve er",
    "MES": "em e es",
    "SOP": "es o pe",
    "PPM": "pe pe em",
    "SMT": "es em te",
    "BOM": "be o em",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Delapan belas perekam video terkirim tanpa satu sekrup. Operatornya terampil dan teliti. "
    "Ia hanya manusia. Pernah mengalaminya? Di pelajaran ini, Anda akan belajar Poka Yoke, "
    "atau pencegahan kesalahan. Anda akan melihat cara merancang proses agar tindakan salah "
    "mustahil terjadi, atau langsung ketahuan. Kita ikuti Divya, insinyur proses di lini "
    "perakitan NVR, saat ia membuat kualitas tak bergantung pada ingatan."
)
OUTRO_SCRIPT = (
    "Jadi, tiga hal untuk diingat. Kesalahan bisa diprediksi, jadi rancang agar tidak "
    "terjadi. Utamakan pencegahan daripada deteksi, dan deteksi daripada peringatan. Dan uji "
    "setiap alat dengan sampel jelek, agar Anda tahu alat masih berfungsi. Tugas Anda minggu "
    "ini: cari satu pengecekan di lini Anda yang bergantung pada ingatan, dan buat sketsa "
    "Poka Yoke untuknya. Kerja bagus, pelajaran ini selesai. Berikutnya, Anda akan belajar "
    "QRQC, quick response quality control."
)

# Each page: title, 2-5 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Poka Yoke Is",
        "points": [("Japanese for mistake-proofing", "Poka Yoke adalah bahasa Jepang"),
                   ("Don't rely on memory", "Jangan andalkan orang"),
                   ("Wrong action impossible, or seen instantly", "Rancang prosesnya supaya")],
        "example": "Divya replaced a 'check orientation' sticker with a keyed connector. A sticker warns. A "
                   "key prevents.",
        "example_cue": "Lini Divya punya stiker",
        "script": "Ini ide intinya. Poka Yoke adalah bahasa Jepang untuk anti-salah. Jangan andalkan orang "
                  "untuk ingat melakukan hal yang benar. Rancang prosesnya supaya tindakan salah tidak bisa "
                  "terjadi, atau langsung terlihat. Lini Divya punya stiker bertuliskan, cek arah konektor. "
                  "Ia menggantinya dengan konektor berkunci yang hanya pas satu arah. Stiker "
                  "memperingatkan. Kunci mencegah. Lalu, dari mana ide ini berasal?",
    },
    {
        "key": "p02", "num": 2, "title": "Error vs Defect",
        "points": [("From the Toyota Production System", "Poka Yoke lahir di"),
                   ("Error: the wrong action", "Kesalahan adalah tindakan yang salah"),
                   ("Defect: the bad product that follows", "Cacat adalah produk jelek"),
                   ("Stop the error before it's a defect", "Anda hentikan kesalahan")],
        "example": "End-of-line inspection finds problems after the labor and parts are spent.",
        "example_cue": "Inspeksi akhir lini menemukan",
        "script": "Poka Yoke lahir di Toyota Production System, lewat insinyur Shigeo Shingo. Wawasan "
                  "utamanya sederhana. Kesalahan dan cacat itu berbeda. Kesalahan adalah tindakan yang "
                  "salah, seperti memasang konektor terbalik. Cacat adalah produk jelek yang dihasilkannya. "
                  "Anda hentikan kesalahan sebelum menjadi cacat. Inspeksi akhir lini menemukan masalah "
                  "setelah tenaga dan part terpakai. Kenapa menunggu selama itu?",
    },
    {
        "key": "p03", "num": 3, "title": "The Control Hierarchy",
        "points": [("1 Eliminate: asymmetric locating pins", "Terbaik, hilangkan"),
                   ("2 Prevent: barcode interlock", "Berikutnya, cegah"),
                   ("3 Detect and stop: missing-screw sensor", "Lalu deteksi dan hentikan"),
                   ("4 Warn: an alarm", "Lebih lemah lagi"),
                   ("5 Inspect later — weakest", "Paling lemah, inspeksi belakangan")],
        "example": "Choose controls by how reliably they stop errors — not by how easy they are to install.",
        "example_cue": "Pilih kontrol dari seberapa andal",
        "script": "Tidak semua kontrol sama kuat. Ini urutan kekuatannya. Terbaik, hilangkan peluang salah, "
                  "dengan pin locating asimetris. Berikutnya, cegah tindakan salah, seperti interlock "
                  "barcode. Lalu deteksi dan hentikan, seperti sensor yang mendeteksi sekrup hilang. Lebih "
                  "lemah lagi, alarm peringatan. Paling lemah, inspeksi belakangan. Pilih kontrol dari "
                  "seberapa andal ia menghentikan kesalahan, bukan dari mudahnya dipasang. Pengecekan Anda "
                  "hari ini di level mana?",
    },
    {
        "key": "p04", "num": 4, "title": "Engineering Rules",
        "points": [("A positive pass signal, not 'no alarm'", "Pertama, cari"),
                   ("Fail safe on power or sensor loss", "Kedua, kontrol harus fail safe"),
                   ("Bypass: rare, logged, time-limited", "Ketiga, buat bypass"),
                   ("Test it with wrong conditions", "Keempat, jangan pernah bilang")],
        "example": "Divya pulled the sensor cable during a trial. The fixture stayed locked.",
        "example_cue": "Divya mencabut kabel sensor",
        "script": "Ikuti empat aturan teknik. Pertama, cari sinyal lolos positif, bukan sekadar tanpa "
                  "alarm. Kedua, kontrol harus fail safe. Jika listrik atau sensor hilang, ia berhenti. "
                  "Ketiga, buat bypass jarang, tercatat, dan dibatasi waktu. Keempat, jangan pernah bilang "
                  "berhasil sebelum diuji dengan kondisi salah. Divya mencabut kabel sensor saat uji coba. "
                  "Fixture tetap terkunci. Jadi, apa saja jenis Poka Yoke?",
    },
    {
        "key": "p05", "num": 5, "title": "Three Methods",
        "points": [("Contact: shape, size, position", "Metode kontak"),
                   ("Fixed value: the right count", "Metode nilai tetap"),
                   ("Motion step: the right sequence", "Metode langkah gerak")],
        "example": "Orientation problem → contact. Missing part → fixed value. Scan, program, test, label in "
                   "order → motion step.",
        "example_cue": "Ada masalah arah pasang",
        "script": "Ada tiga metode klasik. Metode kontak pakai bentuk, ukuran atau posisi guna membedakan "
                  "benar dan salah. Misal nest asimetris. Metode nilai tetap mengecek jumlah, seperti "
                  "counter yang butuh keenam sekrup. Metode langkah gerak mengecek urutan. Scan, program, "
                  "tes, lalu label. Semuanya bisa cegah atau deteksi. Ada masalah arah pasang? Pakai "
                  "kontak. Part hilang? Pakai nilai tetap.",
    },
    {
        "key": "p06", "num": 6, "title": "Human Error Is Predictable",
        "points": [("Human errors are predictable", "Kesalahan manusia bisa diprediksi"),
                   ("Skip, wrong part, reversed, out of order", "Orang melewatkan langkah"),
                   ("Ask what made it possible, not who", "Jadi tanyakan apa yang membuat")],
        "example": "Wrong firmware → similar recipe names → model chosen by hand → MES scan not linked to "
                   "the programmer.",
        "example_cue": "Divya melacak firmware salah",
        "script": "Kesalahan manusia bisa diprediksi, jadi perlakukan sebagai risiko sistem. Orang "
                  "melewatkan langkah, salah ambil part, memasang terbalik, atau salah urutan. Mereka salah "
                  "memasukkan setting, atau tertukar label. Jadi tanyakan apa yang membuat kesalahan itu "
                  "mungkin, bukan siapa orangnya. Divya melacak firmware salah ke resep yang namanya mirip. "
                  "Model dipilih manual. Scan MES tidak terhubung ke programmer. Sudah terlihat solusinya?",
    },
    {
        "key": "p07", "num": 7, "title": "An 8-Step Design Method",
        "points": [("Define, observe, measure, find the cause", "Definisikan cacatnya"),
                   ("Choose the simplest robust idea", "Pilih ide paling sederhana"),
                   ("Prototype and challenge with bad parts", "Buat prototipe"),
                   ("Update the SOP, train, monitor", "Lalu perbarui SOP")],
        "example": "Agree success before installing: wrong parts rejected, good parts pass, pace still "
                   "holds.",
        "example_cue": "Sebelum memasang apa pun",
        "script": "Pakai tim lintas fungsi, dan kerjakan dalam delapan langkah. Definisikan cacatnya. Amati "
                  "operasi nyata, dan temukan di mana kesalahan terjadi. Ukur baseline, dan temukan "
                  "penyebabnya. Pilih ide paling sederhana yang kokoh. Buat prototipe, dan uji dengan part "
                  "bagus dan jelek. Lalu perbarui SOP, latih, dan terus pantau. Sebelum memasang apa pun, "
                  "sepakati seperti apa keberhasilan. Part salah ditolak, part bagus lolos, dan kecepatan "
                  "kerja tetap terjaga.",
    },
    {
        "key": "p08", "num": 8, "title": "Assembly Applications",
        "points": [("Torque signal linked to the work order", "Ia menghubungkan sinyal torsi obeng"),
                   ("Fixture releases only when every screw is good", "Fixture hanya terlepas"),
                   ("Keyed connectors, gasket sensor", "Ia juga menambah konektor berkunci")],
        "example": "Missing screws: 18 in 10,000 → 1 in 10,000, about 94% fewer.",
        "example_cue": "Sekrup hilang turun",
        "script": "Sekarang kita ke lini perakitan Divya. Masalah terbesarnya sekrup hilang. Ia "
                  "menghubungkan sinyal torsi obeng ke work order. Fixture hanya terlepas jika setiap "
                  "sekrup hasilnya bagus. Tray magnet tidak bisa membuktikan itu. Sekrup hilang turun dari "
                  "delapan belas per sepuluh ribu menjadi satu. Itu turun sekitar sembilan puluh empat "
                  "persen. Ia juga menambah konektor berkunci, dan sensor gasket sebelum ditutup. Bagaimana "
                  "dengan board di dalamnya?",
    },
    {
        "key": "p09", "num": 9, "title": "SMT and Test Applications",
        "points": [("Every feeder reel scanned against the BOM", "Jadi scan setiap reel feeder"),
                   ("Program version checked before start", "Cek versi program"),
                   ("Serial bound to model, firmware, pass record", "Saat tes, kaitkan setiap"),
                   ("Network drop must never 'pass'", "Dan pastikan putusnya jaringan")],
        "example": "Divya's tester can't print a label without a pass record for that serial.",
        "example_cue": "Tester Divya tidak bisa mencetak",
        "script": "Di lini board, setting yang salah bisa membuat ribuan cacat dengan cepat. Jadi scan "
                  "setiap reel feeder terhadap bill of materials. Cek versi program sebelum mesin jalan. "
                  "Saat tes, kaitkan setiap nomor seri ke model, firmware, dan catatan lolosnya. Tester "
                  "Divya tidak bisa mencetak label tanpa catatan itu. Dan pastikan putusnya jaringan tidak "
                  "pernah menghasilkan lolos palsu. Sudahkah Anda mengujinya seperti itu?",
    },
    {
        "key": "p10", "num": 10, "title": "Packing and Dispatch",
        "points": [("Serial scan + carton label match", "Jadi scan nomor seri"),
                   ("Accessories counted before closing", "hitung aksesori"),
                   ("Weight checks have blind spots", "Cek berat membantu"),
                   ("Barcodes can be defeated", "barcode tidak otomatis")],
        "example": "A wrong adapter weighed the same as the right one — a shaped kit tray caught it.",
        "example_cue": "Divya menemukan adaptor salah",
        "script": "Produk sempurna tetap bisa jadi komplain saat packing. Jadi scan nomor seri, cocokkan "
                  "label karton, dan hitung aksesori sebelum kotak ditutup. Cek berat membantu, tapi punya "
                  "titik buta. Divya menemukan adaptor salah yang beratnya sama dengan yang benar. Tray kit "
                  "berbentuk khusus yang menangkapnya. Dan ingat, barcode tidak otomatis anti-salah. Label "
                  "ganda dan override manual bisa mengalahkannya. Jadi, apakah setiap perbaikan harus "
                  "mahal?",
    },
    {
        "key": "p11", "num": 11, "title": "Low-Cost & Safe",
        "points": [("Simple: pins, guides, switches, trays", "Pin, guide, limit switch"),
                   ("Never create a pinch point", "Alat tidak boleh"),
                   ("Quality sensors aren't safety systems", "sensor kualitas biasa"),
                   ("Plan cleaning and calibration", "Rencanakan juga pembersihan")],
        "example": "Divya's best device cost ₹1,200: two pins that stop the rear panel going on upside down.",
        "example_cue": "Alat terbaik Divya seharga",
        "script": "Sama sekali tidak. Banyak Poka Yoke terbaik itu sederhana. Pin, guide, limit switch, "
                  "tray hitung, dan gauge go, no-go. Alat terbaik Divya seharga seribu dua ratus rupee. Dua "
                  "pin yang mencegah panel belakang terpasang terbalik. Tapi utamakan keselamatan. Alat "
                  "tidak boleh menciptakan titik jepit. Dan sensor kualitas biasa bukan sistem keselamatan. "
                  "Rencanakan juga pembersihan dan kalibrasinya. Jadi bagaimana agar ini bertahan?",
    },
    {
        "key": "p12", "num": 12, "title": "FMEA, Control Plan & Audits",
        "points": [("FMEA: link to the failure mode", "Di FMEA"),
                   ("Control plan: method and reaction", "Di control plan"),
                   ("Standard work: pass signal, who resets", "Di standard work"),
                   ("Audit with a known bad sample", "Beri sampel jelek")],
        "example": "Divya feeds every device a known bad sample, every shift.",
        "example_cue": "Divya melakukannya setiap shift",
        "script": "Masukkan setiap alat ke sistem kualitas Anda. Di FMEA, kaitkan ke failure mode yang "
                  "dikontrolnya. Di control plan, tulis metode dan reaksinya. Di standard work, tunjukkan "
                  "seperti apa hasil lolos, dan siapa yang boleh me-reset alat. Lalu audit. Jangan hanya "
                  "cek alatnya ada. Beri sampel jelek yang sudah diketahui, dan pastikan alat menolaknya. "
                  "Divya melakukannya setiap shift. Bagaimana mengukur manfaatnya?",
    },
    {
        "key": "p13", "num": 13, "title": "KPIs & Savings",
        "points": [("Defect PPM and escapes down", "PPM cacat"),
                   ("First pass yield up", "First pass yield harus naik"),
                   ("Watch false rejects", "Dan awasi penolakan palsu")],
        "example": "60,000 units/month, defects cut from 0.8% to 0.2% ≈ ₹65,000 saved a month, minus running "
                   "cost.",
        "example_cue": "Lini Divya membuat",
        "script": "Ukur hasilnya, dan kesehatan alat Anda. PPM cacat dan cacat yang lolos ke pelanggan "
                  "harus turun. First pass yield harus naik. Dan awasi penolakan palsu. Sensor yang terus "
                  "menolak unit bagus mendorong orang mem-bypass-nya. Lini Divya membuat enam puluh ribu "
                  "unit per bulan. Menurunkan cacat dari hampir satu persen ke seperempatnya menghemat "
                  "sekitar enam puluh lima ribu rupee per bulan. Lalu kurangi biaya operasionalnya.",
    },
    {
        "key": "p14", "num": 14, "title": "90-Day Roadmap",
        "points": [("Weeks 1–2: top failure modes + baseline", "Di dua minggu pertama"),
                   ("Weeks 3–4: design options, agree logic", "Di dua minggu berikutnya"),
                   ("Month 2: pilot one station", "Di bulan kedua"),
                   ("Month 3: document, train, copy", "Di bulan terakhir")],
        "example": "Test every wrong condition you know during the pilot.",
        "example_cue": "uji setiap kondisi salah",
        "script": "Ini rencana sembilan puluh hari yang sederhana. Di dua minggu pertama, pilih failure "
                  "mode teratas dari Pareto dan FMEA, lalu tetapkan baseline. Di dua minggu berikutnya, "
                  "rancang opsi dan sepakati logikanya. Di bulan kedua, uji coba di satu stasiun, dan uji "
                  "setiap kondisi salah yang Anda tahu. Di bulan terakhir, perbarui dokumen, latih orang, "
                  "lalu salin ke lini lain. Siapa pemilik tiap bagiannya?",
    },
    {
        "key": "p15", "num": 15, "title": "Release Checklist",
        "points": [("Failure mode clear, with a baseline", "Apakah failure mode jelas"),
                   ("Safety and ergonomics reviewed", "Apakah keselamatan dan ergonomi"),
                   ("Bad samples tested on every model", "Apakah sudah diuji"),
                   ("Power loss, offline, bypass handled", "Apakah ia menangani listrik padam")],
        "example": "Production owns the station. Engineering designs it. Quality challenge-tests it.",
        "example_cue": "Produksi memiliki stasiun",
        "script": "Produksi memiliki stasiun. Engineering merancangnya, dan Quality melakukan challenge "
                  "test. Sebelum merilis alat apa pun, jalankan checklist akhir. Apakah failure mode jelas, "
                  "ada baseline? Apakah keselamatan dan ergonomi sudah ditinjau? Apakah sudah diuji dengan "
                  "sampel jelek di setiap model? Apakah ia menangani listrik padam, mode offline, dan "
                  "bypass? Poka Yoke terbaik membuat tindakan benar jadi alami, dan yang salah mustahil.",
    },
]

# The picture beside each page's boxes (same layouts and icons as English, Indonesian
# labels). Items appear with their box: `with` = box index or "example".
VISUALS = {
    "p01": {"type": "versus", "items": [
        {"label": "A sticker warns", "sub": "'Check orientation'", "icon": "sticker", "with": "example"},
        {"label": "A key prevents", "sub": "Fits only one way", "icon": "key", "with": "example"}]},
    "p02": {"type": "flow", "stop": {"after": 0, "label": "STOP HERE", "with": 3}, "items": [
        {"label": "Error", "sub": "The wrong action", "icon": "hand", "tone": "bad", "with": 1},
        {"label": "Defect", "sub": "The bad product", "icon": "cross", "tone": "bad", "with": 2},
        {"label": "Found at end of line", "sub": "Labor and parts already spent", "icon": "search", "tone": "bad", "with": "example"}]},
    "p03": {"type": "ladder", "items": [
        {"label": "Eliminate", "icon": "pin"}, {"label": "Prevent", "icon": "barcode"},
        {"label": "Detect and stop", "icon": "sensor"}, {"label": "Warn", "icon": "warning"},
        {"label": "Inspect later", "icon": "search"}]},
    "p04": {"type": "icons", "items": [
        {"label": "Positive pass", "icon": "check"}, {"label": "Fail safe", "icon": "power"},
        {"label": "Bypass logged", "icon": "lock"}, {"label": "Test wrong cases", "icon": "test"}]},
    "p05": {"type": "icons", "items": [
        {"label": "Contact", "sub": "Shape, size, position", "icon": "shape"},
        {"label": "Fixed value", "sub": "The right count", "icon": "count"},
        {"label": "Motion step", "sub": "The right order", "icon": "sequence"}]},
    "p06": {"type": "flow", "items": [
        {"label": "Similar recipe names", "icon": "sticker", "tone": "bad", "with": 2},
        {"label": "Model chosen by hand", "icon": "hand", "tone": "bad", "with": 2},
        {"label": "Wrong firmware", "icon": "chip", "tone": "bad", "with": 2},
        {"label": "Fix: link the MES scan", "sub": "to the programmer", "icon": "barcode", "tone": "good", "with": "example"}]},
    "p07": {"type": "steps", "items": [
        {"label": "Define", "with": 0}, {"label": "Observe", "with": 0},
        {"label": "Measure", "with": 0}, {"label": "Find the cause", "with": 0},
        {"label": "Choose an idea", "with": 1}, {"label": "Prototype", "with": 2},
        {"label": "Challenge it", "with": 2}, {"label": "Standardize", "with": 3}]},
    "p08": {"type": "assembly", "label": "Divya's NVR line: the fixture counts every screw",
            "then": {"type": "compare", "before": {"label": "Before", "value": 18}, "after": {"label": "After", "value": 1},
                     "unit": "missing screws per 10,000 units", "note": "about 94% fewer"}},
    "p09": {"type": "flow", "stop": {"after": 2, "label": "NO PASS, NO LABEL", "with": "example"}, "items": [
        {"label": "Reel scanned vs BOM", "icon": "barcode", "with": 0},
        {"label": "Program version checked", "icon": "chip", "with": 1},
        {"label": "Pass record per serial", "icon": "test", "with": 2},
        {"label": "Label prints", "icon": "label", "tone": "good", "with": "example"}]},
    "p10": {"type": "versus", "items": [
        {"label": "Weight check", "sub": "Wrong adapter, same weight", "icon": "scale", "with": "example"},
        {"label": "Shaped kit tray", "sub": "Wrong adapter can't fit", "icon": "tray", "with": "example"}]},
    "p11": {"type": "stat", "value": 1200, "prefix": "₹", "icon": "pin", "label": "Two locating pins",
            "unit": "No more rear panels fitted upside down"},
    "p12": {"type": "flow", "items": [
        {"label": "FMEA", "sub": "The failure mode", "icon": "clipboard"},
        {"label": "Control plan", "sub": "Method and reaction", "icon": "shield"},
        {"label": "Standard work", "sub": "Pass signal, who resets", "icon": "person"},
        {"label": "Audit", "sub": "A known bad sample", "icon": "test", "tone": "good"}]},
    "p13": {"type": "compare", "before": {"label": "Before", "value": 0.8}, "after": {"label": "After", "value": 0.2},
            "suffix": "%", "decimals": 1, "unit": "defect rate, 60,000 units a month", "note": "≈ ₹65,000 saved a month"},
    "p14": {"type": "timeline", "items": [
        {"label": "Failure modes + baseline", "sub": "W1–2", "span": 2, "icon": "search"},
        {"label": "Design options, agree logic", "sub": "W3–4", "span": 2, "icon": "gear"},
        {"label": "Pilot one station", "sub": "Month 2", "span": 4, "icon": "test"},
        {"label": "Document, train, copy", "sub": "Month 3", "span": 4, "icon": "clipboard"}]},
    "p15": {"type": "icons", "items": [
        {"label": "Production", "sub": "Owns the station", "icon": "person", "with": "example"},
        {"label": "Engineering", "sub": "Designs it", "icon": "gear", "with": "example"},
        {"label": "Quality", "sub": "Challenge-tests it", "icon": "shield", "with": "example"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "A fixture won't release until it counts all six screws. Which Poka Yoke method is this?",
        "options": ["Contact method", "Fixed-value method", "Motion-step method"],
        "correct": 1,
        "explanation": "It confirms the correct count, so it's the fixed-value method. Contact checks shape or "
                       "position; motion-step checks sequence.",
        "q_script": "Cek singkat. Fixture tidak mau terlepas sampai menghitung keenam sekrup. Itu metode Poka "
                    "Yoke yang mana? Pikirkan sejenak.",
        "a_script": "Itu metode nilai tetap. Ia memastikan jumlahnya benar. Kontak mengecek bentuk, dan "
                    "langkah gerak mengecek urutan.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "A new gasket sensor rejects so many good units that operators start bypassing it. What "
                    "should the team do FIRST?",
        "options": ["Remove the sensor", "Discipline the operators",
                    "Control the bypass and fix the false rejects with verified samples",
                    "Add a reminder sign"],
        "correct": 2,
        "explanation": "False rejects invite bypass. Lock down the bypass, then improve positioning, lighting or "
                       "thresholds using known good and bad samples, and track the false-reject rate.",
        "q_script": "Satu lagi, kali ini berupa skenario. Sensor gasket baru menolak begitu banyak unit bagus "
                    "sampai operator mulai mem-bypass-nya. Apa yang harus tim lakukan pertama? Coba pikirkan.",
        "a_script": "Kendalikan bypass, lalu atasi penolakan palsu. Perbaiki setelan sensor dengan sampel "
                    "bagus dan jelek yang sudah diketahui. Penolakan palsu mendorong orang mem-bypass alat.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
