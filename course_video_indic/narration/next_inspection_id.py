"""next_inspection in Indonesian, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Indonesian neural female voice (id-ID-GadisNeural).

  bash tools/build_hindi.sh next_inspection_id --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "ni_id"
NAME = "next_inspection_id"
LANG = "id"
VOICE = "id-ID-GadisNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Indonesian script for the voice. Longest first.
SPOKEN = {
    "One Point Lesson": "wan poin leson",
    "Next Inspection": "nekst inspeksyen",
    "Poka Yoke": "Poka Yoke",
    "Pareto": "Pareto",
    "Jidoka": "Jidoka",
    "Andon": "Andon",
    "FMEA": "ef em e a",
    "CTQ": "ce te ki",
    "SOP": "es o pe",
    "SMT": "es em te",
    "PCB": "pe ce be",
    "MSA": "em es a",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Satu konektor longgar di stasiun tiga. Tak ada yang sadar. Ia lolos empat stasiun lagi, "
    "tes akhir dan pengemasan. Lalu pelanggan membuka kotaknya. Tak asing, kan? Di pelajaran "
    "ini, Anda belajar Next Inspection. Anda lihat cara tiap proses melindungi proses "
    "berikutnya, dan menangkap cacat di sumbernya. Kita ikuti Anita, insinyur mutu lini "
    "kamera keamanan, yang melakukannya."
)
OUTRO_SCRIPT = (
    "Jadi, ingat tiga hal. Jangan buat, jangan teruskan, dan jangan terima cacat. Cek titik "
    "kritis sedini mungkin, dan bereaksi cepat. Dan terus geser kontrol ke hulu, menuju "
    "pencegahan. Tugas Anda minggu ini: pilih satu serah terima di lini Anda, dan tulis apa "
    "yang dibutuhkan proses berikutnya darinya. Kerja bagus, pelajaran selesai. Berikutnya, "
    "Anda akan belajar One Point Lesson."
)

# One story thread: Anita's security-camera line. Assembly -> firmware -> test ->
# packing. Loose connectors and wrong labels were escaping downstream.
# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Next Inspection Is",
        "points": [("Each process protects the next one", "tiap proses melindungi"),
                   ("Confirm critical points before hand-off", "Sebelum menyerahkan pekerjaan"),
                   ("Jangan buat cacat", "Jangan buat cacat"),
                   ("Don't pass a defect", "Jangan teruskan cacat"),
                   ("Don't accept a defect", "Jangan terima cacat")],
        "example": "Anita's housing station now checks the connector lock first.",
        "example_cue": "Di lini Anita",
        "script": "Intinya begini. Next Inspection berarti tiap proses melindungi proses berikutnya. "
                  "Sebelum menyerahkan pekerjaan, Anda pastikan titik kritis. Dan stasiun penerima tak "
                  "diam-diam menerima cacat. Ia langsung mengembalikannya. Tiga aturan merangkumnya. Jangan "
                  "buat cacat. Jangan teruskan cacat. Jangan terima cacat. Di lini Anita, stasiun casing "
                  "kini cek kunci konektor dulu. Kenapa ini begitu penting?",
    },
    {
        "key": "p02", "num": 2, "title": "Why Catch It Early",
        "points": [("Defects cost more at every step", "Cacat makin mahal"),
                   ("Early detection = fast feedback", "Deteksi dini juga"),
                   ("More inspection ≠ quality", "Inspeksi lebih banyak")],
        "example": "Loose connector: seconds to fix at assembly → open, repair, retest after test → a return "
                   "at the customer.",
        "example_cue": "Di perakitan, konektor longgar",
        "script": "Cacat makin mahal di tiap langkah yang dilewati. Di perakitan, konektor longgar "
                  "diperbaiki dalam detik. Setelah tes, casing dibuka, diperbaiki, dites ulang. Di "
                  "pelanggan, itu jadi retur, dan nama Anda tercoreng. Deteksi dini juga beri umpan balik "
                  "cepat. Penyebabnya masih segar, jadi mudah dicari. Tapi awas. Inspeksi lebih banyak tak "
                  "menciptakan mutu. Jadi, cek di mana?",
    },
    {
        "key": "p03", "num": 3, "title": "Three Levels of Inspection",
        "points": [("Source: check the condition first", "Inspeksi sumber memeriksa"),
                   ("Self: check your own output", "Inspeksi mandiri berarti"),
                   ("Next process: check before accepting", "Inspeksi proses berikutnya berarti")],
        "example": "Anita's line: a sensor checks orientation, the assembler confirms the lock, the tester "
                   "confirms the model.",
        "example_cue": "Di lini Anita",
        "script": "Ada tiga level. Inspeksi sumber memeriksa kondisi yang bisa memicu cacat, sebelum "
                  "terjadi. Inspeksi mandiri berarti Anda cek hasil sendiri, tepat di tempat membuatnya. "
                  "Inspeksi proses berikutnya berarti stasiun penerima memeriksa sebelum menerima. Di lini "
                  "Anita, sensor memeriksa orientasi. Perakit memastikan kunci. Dan penguji memastikan "
                  "model. Level mana yang terkuat? Yang paling dekat dengan sumber.",
    },
    {
        "key": "p04", "num": 4, "title": "The Next Process Is My Customer",
        "points": [("The next process is your customer", "Proses berikutnya adalah pelanggan Anda"),
                   ("Right product, quantity, quality, label, timing", "Ia butuh produk"),
                   ("Never knowingly pass an abnormal unit", "Jangan sengaja meneruskan"),
                   ("Raise it through Andon", "Laporkan lewat Andon")],
        "example": "Anita's assemblers asked the firmware team: what do you need from us?",
        "example_cue": "Perakit Anita cukup bertanya",
        "script": "Anggap tiap serah terima sebagai penjualan. Proses berikutnya adalah pelanggan Anda. Ia "
                  "butuh produk, jumlah dan mutu, serta label dan waktu yang tepat. Jadi ikuti SOP, dan "
                  "pastikan titik kritis Anda. Jangan sengaja meneruskan unit abnormal. Laporkan lewat "
                  "Andon. Perakit Anita cukup bertanya ke tim firmware, apa yang Anda butuhkan dari kami? "
                  "Pernahkah Anda tanyakan itu ke proses berikutnya?",
    },
    {
        "key": "p05", "num": 5, "title": "Leaders Make It Real",
        "points": [("Leaders back anyone who stops for quality", "Pemimpin harus mendukung"),
                   ("Respond quickly when called", "Mereka harus cepat merespons"),
                   ("Record defects to learn, never to blame", "Dan cacat harus dicatat")],
        "example": "An operator stopped Anita's line for a cracked lens — her manager thanked her in front "
                   "of the team.",
        "example_cue": "Saat operator menghentikan",
        "script": "Penentu sukses-gagalnya Next Inspection? Pemimpin Anda. Jika orang didesak jalan terus "
                  "walau bermasalah, cek jadi formalitas. Pemimpin harus mendukung siapa pun yang berhenti "
                  "demi mutu. Mereka harus cepat merespons panggilan. Dan cacat harus dicatat untuk "
                  "belajar, bukan menyalahkan. Saat operator menghentikan lini Anita karena lensa retak, "
                  "manajernya berterima kasih di depan tim. Bagaimana di lini Anda?",
    },
    {
        "key": "p06", "num": 6, "title": "Choosing What to Inspect",
        "points": [("Choose checks by risk", "Jadi pilih berdasarkan risiko"),
                   ("Customer CTQ: function, safety, fit", "Mulai dari yang dirasakan pelanggan"),
                   ("FMEA and repeat escapes", "Lalu lihat FMEA Anda"),
                   ("Where can a wrong part or label slip in?", "Di mana part")],
        "example": "Anita chose four: connector lock, firmware version, housing seal and label.",
        "example_cue": "Anita memilih empat",
        "script": "Tak semua bisa dicek sama cermat. Jadi pilih berdasarkan risiko. Mulai dari yang "
                  "dirasakan pelanggan, seperti fungsi, keamanan, kecocokan. Itu titik CTQ Anda. Lalu lihat "
                  "FMEA Anda, dan cacat yang terus lolos. Di mana part, setelan, atau label salah bisa "
                  "masuk? Anita memilih empat: kunci konektor, versi firmware, segel casing, label. Risiko "
                  "tinggi? Utamakan pencegahan, bukan cek visual. Bagaimana gerbang yang baik?",
    },
    {
        "key": "p07", "num": 7, "title": "Designing an Inspection Gate",
        "points": [("Define good and bad, with samples", "Pertama, tetapkan wujud baik"),
                   ("Choose the method", "Lalu pilih metodenya"),
                   ("Set how often you check", "Tentukan frekuensi cek"),
                   ("Decide the reaction in advance", "Dan putuskan reaksinya")],
        "example": "Anita's seal gate: boundary samples on the bench and a red bin for rejects.",
        "example_cue": "Gerbang segel Anita",
        "script": "Gerbang yang baik cepat, jelas, dan sulit dilewati. Pertama, tetapkan wujud baik dan "
                  "buruk, dengan sampel batas bila bisa. Lalu pilih metodenya, alat ukur, sensor, scan, "
                  "atau cek visual. Tentukan frekuensi cek. Dan putuskan reaksinya sebelum cacat muncul. "
                  "Gerbang segel Anita punya sampel di meja, dan wadah merah untuk reject. Lalu bila "
                  "gerbang menemukan sesuatu?",
    },
    {
        "key": "p08", "num": 8, "title": "The Reaction Plan",
        "points": [("Stop or signal with Andon", "Stop atau beri sinyal Andon"),
                   ("Identify defect, model, serial", "Kenali cacat"),
                   ("Contain back to the last good unit", "Tahan semua unit"),
                   ("Correct, verify, prevent", "Perbaiki proses")],
        "example": "Wrong firmware at test: every unit since the last good check was held.",
        "example_cue": "Saat penguji Anita temukan",
        "script": "Anda bereaksi, cepat dan berurutan. Stop atau beri sinyal Andon. Kenali cacat, model, "
                  "dan nomor seri. Tahan semua unit sampai unit baik terakhir. Perbaiki proses, dan cek "
                  "unit baik pertama sebelum mulai lagi. Lalu cari akar masalah, dan cegah terulang. Saat "
                  "penguji Anita temukan firmware salah, semua unit sejak cek baik terakhir ditahan. "
                  "Rencana samar berarti telat dan stok tercampur.",
    },
    {
        "key": "p09", "num": 9, "title": "Lean Tools That Help",
        "points": [("Poka Yoke stops the wrong part or step", "Poka Yoke mencegah"),
                   ("Jidoka and Andon stop and call help", "Jidoka dan Andon"),
                   ("Standard work makes good and bad obvious", "Kerja standar dan standar visual"),
                   ("FMEA defines risks, audits check controls", "FMEA Anda menetapkan")],
        "example": "Anita swapped a visual label check for a scan match — now the wrong label can't print.",
        "example_cue": "Anita mengganti cek label visual",
        "script": "Next Inspection paling ampuh dengan alat Lean lain. Poka Yoke mencegah part atau langkah "
                  "salah sejak awal. Jidoka dan Andon menghentikan lini dan minta bantuan. Kerja standar "
                  "dan standar visual membuat baik dan buruk jelas. FMEA Anda menetapkan risiko, audit "
                  "memastikan kontrol benar dipakai. Anita mengganti cek label visual dengan scan. Kini "
                  "label salah tak bisa tercetak. Di mana lagi itu cocok?",
    },
    {
        "key": "p10", "num": 10, "title": "Electronics Examples",
        "points": [("SMT: optical inspection, verified feeders", "Di SMT"),
                   ("Assembly: barcode for the PCB, screw counter", "Di perakitan"),
                   ("Firmware: version interlock", "Di firmware"),
                   ("Packing: weight check and scans", "Di pengemasan")],
        "example": "Each check sits right after the step it protects. Final inspection is the last safety "
                   "net.",
        "example_cue": "Tiap cek ada tepat setelah",
        "script": "Mari susuri lini. Di SMT, inspeksi optik otomatis cek papan, dan feeder diverifikasi. Di "
                  "perakitan, barcode memastikan PCB benar, dan penghitung memastikan tiap sekrup. Di "
                  "firmware, interlock cek versi sebelum rilis. Di pengemasan, cek berat dan scan menangkap "
                  "aksesori hilang. Perhatikan polanya. Tiap cek ada tepat setelah langkah yang "
                  "dilindunginya. Dan inspeksi akhir? Itu jaring pengaman terakhir, bukan sistem mutu Anda.",
    },
    {
        "key": "p11", "num": 11, "title": "Quality at the Source",
        "points": [("Upstream builds to standard", "Hulu membuat sesuai standar"),
                   ("Downstream accepts only good output", "Hilir hanya menerima"),
                   ("Problems go back to the station that made them", "Tiap masalah langsung kembali"),
                   ("Beware the inspection trap", "waspadai jebakan inspeksi")],
        "example": "Anita's line once had an inspector after every station. She moved three into prevention "
                   "projects.",
        "example_cue": "Lini Anita dulu bekerja",
        "script": "Next Inspection mendukung mutu di sumber. Hulu membuat sesuai standar. Hilir hanya "
                  "menerima hasil baik. Tiap masalah langsung kembali ke stasiun pembuatnya, dan "
                  "penyebabnya diperbaiki. Nah, waspadai jebakan inspeksi. Inspektur setelah tiap stasiun "
                  "itu mahal, dan menyembunyikan proses yang lemah. Lini Anita dulu bekerja begitu. Ia "
                  "memindahkan tiga inspektur ke proyek pencegahan. Bisakah Anda percaya cek yang tersisa?",
    },
    {
        "key": "p12", "num": 12, "title": "Can You Trust the Check?",
        "points": [("False accepts let defects escape", "Terima palsu"),
                   ("False rejects invite bypassing", "Tolak palsu"),
                   ("Clear definitions, photos, boundary samples", "Jadi definisikan cacat jelas"),
                   ("Train the checkers", "Latih orang yang memeriksa"),
                   ("Calibrate gauges, run MSA", "Kalibrasi alat ukur"),
                   ("Control lighting and viewing distance", "Kendalikan pencahayaan")],
        "example": "Anita's two inspectors disagreed on one seal in five. Better samples fixed it.",
        "example_cue": "Dua inspektur Anita",
        "script": "Cek berguna hanya bila tepercaya. Terima palsu membuat cacat lolos. Tolak palsu memicu "
                  "kerja ulang sia-sia, lalu orang mengakali cek. Jadi definisikan cacat jelas, pakai foto "
                  "dan sampel batas. Latih orang yang memeriksa. Kalibrasi alat ukur, jalankan studi "
                  "pengukuran, MSA. Kendalikan pencahayaan dan jarak pandang. Dua inspektur Anita berbeda "
                  "di satu dari lima segel. Sampel lebih baik mengatasinya. Bagaimana mengukur sukses?",
    },
    {
        "key": "p13", "num": 13, "title": "KPIs for Next Inspection",
        "points": [("First pass yield up", "Hasil lolos pertama harus naik"),
                   ("Escape rate down", "Tingkat lolos cacat harus turun"),
                   ("Rework, repeat defects, response time", "Pantau tingkat kerja ulang"),
                   ("False calls tracked", "Dan pantau panggilan palsu")],
        "example": "Yield rising while inspection effort falls = you're winning.",
        "example_cue": "Jika hasil naik",
        "script": "Pantau angka yang seimbang. Hasil lolos pertama harus naik. Tingkat lolos cacat harus "
                  "turun. Yaitu cacat di hilir yang mestinya tertangkap lebih awal. Pantau tingkat kerja "
                  "ulang dan cacat berulang. Ukur waktu respons deteksi, dari sinyal sampai penahanan. Dan "
                  "pantau panggilan palsu, agar tahu cek Anda andal. Jika hasil naik sementara upaya "
                  "inspeksi turun, Anda menang. Siap lihat hasil Anita?",
    },
    {
        "key": "p14", "num": 14, "title": "Case Study: Camera Line",
        "points": [("Hand-off checks at 4 risk points", "Ia pasang cek serah terima"),
                   ("Reaction plan posted at each gate", "Tiap gerbang diberi"),
                   ("Seal and label checks became interlocks", "Cek segel dan label"),
                   ("Weekly escape review with the source", "Tiap minggu")],
        "example": "After 8 weeks: escapes 18 → 3 a week, rework more than halved, first pass yield 98.5%.",
        "example_cue": "Setelah delapan minggu",
        "script": "Aksi Anita: Ia pasang cek serah terima di empat titik risiko. Tiap gerbang diberi "
                  "rencana reaksi tertempel. Cek segel dan label jadi interlock. Tiap minggu, ia bahas tiap "
                  "cacat lolos dengan stasiun asal. Setelah delapan minggu, cacat lolos turun dari delapan "
                  "belas seminggu jadi tiga. Kerja ulang turun separuh lebih. Hasil lolos pertama capai "
                  "sembilan puluh delapan setengah persen. Penerapannya?",
    },
    {
        "key": "p15", "num": 15, "title": "Roadmap & Daily Checklist",
        "points": [("Select by risk and Pareto, map the flow", "Pilih satu produk lewat risiko dan Pareto"),
                   ("Design checks with reaction plans", "Rancang cek sumber"),
                   ("Pilot one line, compare before / after", "Uji coba di satu lini"),
                   ("Standardize SOP, FMEA, training", "Lalu standarkan SOP")],
        "example": "Daily questions: Are the criteria visible? Can your operators explain the reaction plan?",
        "example_cue": "Tiap hari, tanyakan hal sederhana",
        "script": "Terapkan bertahap. Pilih satu produk lewat risiko dan Pareto. Petakan alur, dan daftar "
                  "titik kritis. Rancang cek sumber, mandiri, dan proses berikutnya, dengan rencana reaksi. "
                  "Uji coba di satu lini, bandingkan sebelum dan sesudah. Lalu standarkan SOP, FMEA, dan "
                  "pelatihan. Tiap hari, tanyakan hal sederhana. Kriterianya terlihat? Operator bisa "
                  "jelaskan rencana reaksi? Lindungi proses berikutnya, selalu.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Don't make", "sub": "a defect", "icon": "wrench", "with": 2},
        {"label": "Don't pass", "sub": "a defect", "icon": "lock", "with": 3},
        {"label": "Don't accept", "sub": "a defect", "icon": "shield", "with": 4}]},
    "p02": {"type": "flow", "items": [
        {"label": "At assembly", "sub": "Seconds to fix", "icon": "wrench", "tone": "good", "with": "example"},
        {"label": "After test", "sub": "Open, repair, retest", "icon": "test", "with": "example"},
        {"label": "At the customer", "sub": "A return, and a hit to your name", "icon": "box", "tone": "bad", "with": "example"}]},
    "p03": {"type": "ladder", "top": "STRONGEST: CLOSEST TO THE SOURCE", "bottom": "LAST LINE OF DEFENSE", "items": [
        {"label": "Source", "icon": "sensor"}, {"label": "Self", "icon": "hand"},
        {"label": "Next process", "icon": "search"}]},
    "p04": {"type": "flow", "items": [
        {"label": "Your station", "sub": "Follow the SOP", "icon": "wrench", "with": 0},
        {"label": "Check the critical points", "sub": "Product, quantity, label, timing", "icon": "check", "with": 1},
        {"label": "Next process", "sub": "Your customer", "icon": "person", "tone": "good", "with": 2}]},
    "p05": {"type": "icons", "items": [
        {"label": "Back the stop", "icon": "shield"}, {"label": "Respond fast", "icon": "clock"},
        {"label": "Learn, never blame", "icon": "person", "tone": "good"}]},
    "p06": {"type": "icons", "items": [
        {"label": "Customer CTQ", "sub": "Function, safety, fit", "icon": "person", "with": 1},
        {"label": "FMEA + escapes", "sub": "What keeps getting out", "icon": "clipboard", "with": 2},
        {"label": "Slip-in points", "sub": "Wrong part, setting, label", "icon": "label", "with": 3}],
        "then": {"type": "icons", "with": "example", "items": [
            {"label": "Connector lock", "icon": "lock", "with": "example"},
            {"label": "Firmware version", "icon": "chip", "with": "example"},
            {"label": "Housing seal", "icon": "shield", "with": "example"},
            {"label": "Label", "icon": "label", "with": "example"}]}},
    "p07": {"type": "icons", "items": [
        {"label": "Good vs bad samples", "icon": "shape"}, {"label": "The method", "icon": "sensor"},
        {"label": "How often", "icon": "clock"}, {"label": "The reaction", "icon": "warning"}]},
    "p08": {"type": "flow", "items": [
        {"label": "Stop: Andon", "icon": "warning", "tone": "bad"},
        {"label": "Identify", "sub": "Defect, model, serial", "icon": "search"},
        {"label": "Contain", "sub": "Back to the last good unit", "icon": "lock"},
        {"label": "Correct, verify, prevent", "icon": "check", "tone": "good"}]},
    "p09": {"type": "icons", "items": [
        {"label": "Poka Yoke", "icon": "key"}, {"label": "Jidoka + Andon", "icon": "warning"},
        {"label": "Standard work", "icon": "clipboard"}, {"label": "FMEA + audits", "icon": "shield"}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Visual label check", "sub": "Easy to miss", "icon": "search"},
            {"label": "Scan match", "sub": "The wrong label can't print", "icon": "barcode"}]}},
    "p10": {"type": "flow", "items": [
        {"label": "SMT", "sub": "Optical inspection, verified feeders", "icon": "chip"},
        {"label": "Assembly", "sub": "PCB barcode, screw counter", "icon": "barcode"},
        {"label": "Firmware", "sub": "Version interlock", "icon": "lock"},
        {"label": "Packing", "sub": "Weight check and scans", "icon": "scale"}]},
    "p11": {"type": "flow", "items": [
        {"label": "Upstream builds to standard", "icon": "wrench", "with": 0},
        {"label": "Downstream accepts only good", "icon": "check", "with": 1},
        {"label": "Problems go back to the source", "icon": "sequence", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "An inspector after every station", "sub": "Costly; hides weak processes", "icon": "person"},
            {"label": "3 moved to prevention", "sub": "Quality at the source", "icon": "shield"}]}},
    "p12": {"type": "icons", "items": [
        {"label": "False accept", "icon": "cross", "tone": "bad"}, {"label": "False reject", "icon": "warning", "tone": "bad"},
        {"label": "Clear definitions", "icon": "clipboard"}, {"label": "Trained checkers", "icon": "person"},
        {"label": "Calibrate, MSA", "icon": "gear"}, {"label": "Lighting", "icon": "sensor"}],
        "then": {"type": "stat", "value": 5, "prefix": "1 / ", "icon": "search", "label": "seals the two inspectors disagreed on",
                 "unit": "Better boundary samples fixed it", "with": "example"}},
    "p13": {"type": "icons", "items": [
        {"label": "First pass yield", "sub": "Up", "icon": "chartUp", "tone": "good"},
        {"label": "Escape rate", "sub": "Down", "icon": "chartDown", "tone": "good"},
        {"label": "Rework, response time", "icon": "clock"},
        {"label": "False calls", "icon": "warning"}]},
    "p14": {"type": "flow", "items": [
        {"label": "Checks at 4 risk points", "icon": "search", "tone": "good"},
        {"label": "Reaction plan at each gate", "icon": "clipboard", "tone": "good"},
        {"label": "Seal + label interlocks", "icon": "lock", "tone": "good"},
        {"label": "Weekly escape review", "icon": "calendar", "tone": "good"}],
        "then": {"type": "compare", "before": {"label": "Before", "value": 18}, "after": {"label": "After 8 weeks", "value": 3},
                 "unit": "escapes a week", "note": "First pass yield 98.5%", "with": "example"}},
    "p15": {"type": "steps", "items": [
        {"label": "Select by risk", "with": 0}, {"label": "Map the flow", "with": 0},
        {"label": "Design checks", "with": 1}, {"label": "Pilot one line", "with": 2},
        {"label": "Standardize", "with": 3}, {"label": "Ask daily", "with": "example"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "A sensor stops the wrong connector orientation before the part is fitted. Which level of "
                    "inspection is this?",
        "options": ["Source inspection", "Self inspection", "Next-process inspection"],
        "correct": 0,
        "explanation": "It checks the condition that would create the defect, before it happens. That is source "
                       "inspection — the strongest level.",
        "q_script": "Cek cepat. Sensor mencegah orientasi konektor yang salah sebelum part dipasang. Itu "
                    "level inspeksi yang mana? Pikirkan sejenak.",
        "a_script": "Itu inspeksi sumber. Ia memeriksa kondisi sebelum cacat bisa terjadi. Itulah level "
                    "terkuat.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "Test keeps finding the same loose connector from assembly, so a manager adds an "
                    "inspector after assembly. What's the better move?",
        "options": ["Add a second inspector to be safe", "Keep the inspector and also fix the cause at assembly",
                    "Remove all checks to save cost", "Ask test to stop reporting it"],
        "correct": 1,
        "explanation": "An extra inspector can contain the risk for now, but a repeat defect means the process "
                       "must be fixed at the source — then the temporary check can be removed.",
        "q_script": "Satu lagi, kali ini skenario. Tes terus temukan konektor longgar yang sama dari "
                    "perakitan. Manajer menambah inspektur setelah perakitan. Langkah lebih baik? Pikirkan.",
        "a_script": "Biarkan cek dulu, tapi atasi penyebab di perakitan. Cacat berulang berarti proses harus "
                    "dibenahi di sumber. Lalu cek tambahan bisa dihapus.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
