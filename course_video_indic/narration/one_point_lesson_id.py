"""one_point_lesson in Indonesian, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Indonesian neural female voice (id-ID-GadisNeural).

  bash tools/build_hindi.sh one_point_lesson_id --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "op_id"
NAME = "one_point_lesson_id"
LANG = "id"
VOICE = "id-ID-GadisNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Indonesian script for the voice. Longest first.
SPOKEN = {
    "One Point Lesson": "wan poin leson",
    "Poka Yoke": "Poka Yoke",
    "Kaizen": "Kaizen",
    "Gemba": "Gemba",
    "OPL": "o pe el",
    "SOP": "es o pe",
    "PCB": "pe ce be",
    "AOI": "a o i",
    "ESD": "e es de",
    "TPM": "te pe em",
    "5S": "lima es",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Shift malam. Operator baru memasang konektor terbalik, hingga retak. Shift siang tahu "
    "triknya. Tak ada yang berbagi. Pernah mengalaminya? Di sini Anda belajar One Point "
    "Lesson. Cara visual satu halaman untuk mengajarkan satu hal dengan baik, di stasiun "
    "kerja. Kita ikuti Ravi, supervisor shift di lini perekam video, saat membuat yang "
    "pertama."
)
OUTRO_SCRIPT = (
    "Jadi, tiga hal untuk diingat. Satu topik, satu poin jelas, dan visual yang kuat. Ajarkan "
    "di Gemba, dan pastikan dengan mengamati kerja. Dan kendalikan, agar selalu sesuai "
    "standar terkini. Tugas Anda minggu ini. Pilih satu kesalahan yang terus berulang, dan "
    "buat draf One Point Lesson untuknya. Kerja bagus, pelajaran selesai. Berikutnya, Poka "
    "Yoke, pencegahan kesalahan."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What a One Point Lesson Is",
        "points": [("One thing, on one page", "mengajarkan satu hal di satu halaman"),
                   ("Short: learned in minutes", "Singkat"),
                   ("Visual: good and bad examples", "Visual, dengan foto"),
                   ("Taught at the workplace", "diajarkan di tempat kerja")],
        "example": "Ravi's first OPL, connector insertion: the right grip, the wrong grip, and the click to "
                   "listen for.",
        "example_cue": "Pelajaran pertama Ravi",
        "script": "Ini ide intinya. One Point Lesson, atau OPL, mengajarkan satu hal di satu halaman. "
                  "Singkat, dipelajari dalam menit. Visual, dengan foto dan contoh baik dan buruk. Dan "
                  "diajarkan di tempat kerja. Pelajaran pertama Ravi soal pemasangan konektor. Foto "
                  "pegangan benar, foto pegangan salah, dan bunyi klik yang didengar. Menurut Anda, apa "
                  "yang tak boleh ia gantikan?",
    },
    {
        "key": "p02", "num": 2, "title": "What an OPL Is Not",
        "points": [("Never replaces your SOP", "OPL tak pernah menggantikan SOP"),
                   ("No big topic squeezed onto one page", "Ia juga tidak memadatkan"),
                   ("Reinforces one critical point", "Ia memperkuat satu poin penting")],
        "example": "Ravi's connector lesson sits beside the SOP and points to the exact step it supports.",
        "example_cue": "Pelajaran konektor Ravi",
        "script": "OPL tak pernah menggantikan SOP Anda. Ia bukan instruksi kerja, spesifikasi lengkap, "
                  "atau sertifikasi. Ia juga tidak memadatkan topik besar ke satu halaman. Ia memperkuat "
                  "satu poin penting, agar diingat. Pelajaran konektor Ravi ada di samping SOP. Ia menunjuk "
                  "langkah persis yang didukungnya. Jadi standar tetap acuan, dan OPL membuatnya melekat. "
                  "Kenapa ini sepadan?",
    },
    {
        "key": "p03", "num": 3, "title": "Why OPLs Pay Off",
        "points": [("Closes skill gaps between shifts", "OPL menutup celah keterampilan"),
                   ("New people learn faster", "Orang baru belajar lebih cepat"),
                   ("Lessons from defects shared quickly", "Pelajaran dari cacat"),
                   ("Skilled operators become trainers", "operator terampil Anda")],
        "example": "Night shift cracked 14 connectors a week; day shift cracked 2. Same SOP, different "
                   "know-how.",
        "example_cue": "Shift malam Ravi meretakkan",
        "script": "OPL menutup celah keterampilan antar orang dan shift. Shift malam Ravi meretakkan empat "
                  "belas konektor seminggu. Shift siang dua. SOP sama, cara kerjanya beda. One Point Lesson "
                  "menyebarkannya dalam menit. Orang baru belajar lebih cepat. Pelajaran dari cacat dan "
                  "kerusakan cepat dibagikan. Dan operator terampil Anda jadi pelatih, membangun rasa "
                  "memiliki. Hasil tampak di kualitas, keselamatan, dan biaya. Jenisnya apa saja?",
    },
    {
        "key": "p04", "num": 4, "title": "Types of OPL",
        "points": [("Basic knowledge, e.g. ESD handling", "Pelajaran pengetahuan dasar"),
                   ("Problem: defect, cause and fix", "Pelajaran masalah"),
                   ("Improvement: a better method from Kaizen", "Pelajaran perbaikan"),
                   ("Safety · Quality · Maintenance", "Lalu ada pelajaran keselamatan")],
        "example": "Ravi's cracked-connector lesson is a problem type.",
        "example_cue": "Pelajaran konektor retak Ravi",
        "script": "Ada enam jenis umum. Pelajaran pengetahuan dasar mengajarkan hal wajib, seperti "
                  "penanganan ESD. Pelajaran masalah menjelaskan cacat, penyebab, dan solusinya. Pelajaran "
                  "perbaikan membagikan metode baru dari Kaizen. Lalu ada pelajaran keselamatan, kualitas, "
                  "dan perawatan. Pelajaran konektor retak Ravi jenis masalah. Namanya bisa beda. Aturannya "
                  "tidak. Satu poin jelas. Kapan perlu membuatnya?",
    },
    {
        "key": "p05", "num": 5, "title": "When to Create One",
        "points": [("A repeat defect just solved", "Cacat berulang baru"),
                   ("New product, machine or jig", "Produk, mesin, atau jig baru"),
                   ("A step keeps being misunderstood", "Satu langkah di SOP"),
                   ("A near miss or a skilled person's trick", "Nyaris celaka")],
        "example": "Ravi's trigger: the cause of the cracked connectors was found — now the fix had to reach "
                   "every shift.",
        "example_cue": "Bagi Ravi, pemicunya",
        "script": "Buat saat sedikit pengetahuan bisa mengubah perilaku. Cacat berulang baru terpecahkan. "
                  "Produk, mesin, atau jig baru datang. Satu langkah di SOP sering disalahpahami. Nyaris "
                  "celaka mengungkap celah. Atau orang terampil tahu trik yang tak diketahui orang lain. "
                  "Bagi Ravi, pemicunya jelas. Penyebab retaknya ditemukan. Kini solusinya harus sampai ke "
                  "tiap shift. Apa isi halamannya?",
    },
    {
        "key": "p06", "num": 6, "title": "Structure of a Good OPL",
        "points": [("Number, title, revision, date", "Mulai dengan nomor"),
                   ("Why it matters + the one key point", "Lalu jelaskan kenapa penting"),
                   ("Visuals, steps, caution", "Tambahkan visual"),
                   ("Owner, approval, training record", "Akhiri dengan pemilik")],
        "example": "The page should make sense at a glance — could your newest operator read it in a minute?",
        "example_cue": "Halaman harus jelas",
        "script": "Tiap OPL memakai tata letak sama, agar orang tahu arah lihatnya. Mulai dengan nomor, "
                  "judul singkat, revisi, dan tanggal. Lalu jelaskan kenapa penting, dan tulis satu poin "
                  "kunci. Tambahkan visual dan langkah sederhana. Beri peringatan bila ada risiko. Akhiri "
                  "dengan pemilik, persetujuan, dan catatan pelatihan. Halaman harus jelas sekilas. Bisakah "
                  "operator terbaru membacanya semenit?",
    },
    {
        "key": "p07", "num": 7, "title": "How to Prepare It",
        "points": [("Define one learning objective", "menetapkan satu tujuan belajar"),
                   ("Go to the gemba, verify the standard", "Lalu pergi ke Gemba"),
                   ("Simple words, real photos, good vs bad", "Berikutnya, tulis"),
                   ("Check, then approve", "Lalu minta bagian Mutu")],
        "example": "Ravi photographed the real connector, at the real station.",
        "example_cue": "Ravi memotret",
        "script": "Mulai dengan menetapkan satu tujuan belajar. Lalu pergi ke Gemba, amati kerja nyata. Cek "
                  "standar resmi dan akar masalahnya. Berikutnya, tulis dengan kata sederhana operator. "
                  "Tambahkan foto asli, panah, dan contoh baik dan buruk. Buat draf di template standar. "
                  "Lalu minta bagian Mutu atau Teknik memeriksa dan menyetujuinya. Ravi memotret konektor "
                  "asli di stasiun asli. Bagaimana agar visualnya efektif?",
    },
    {
        "key": "p08", "num": 8, "title": "Visual Communication",
        "points": [("Real photos, arrows on the exact spot", "Pakai foto asli"),
                   ("Good and bad side by side", "Taruh baik dan buruk"),
                   ("Large text, plenty of space", "Pakai teks besar"),
                   ("Never use color as the only signal", "Jangan pakai warna")],
        "example": "Ravi's OPL shows a tick, a cross, and the words good and not good.",
        "example_cue": "Ravi menambah centang",
        "script": "Visual adalah jantung OPL. Pelajar harus paham poinnya sebelum membaca. Pakai foto asli, "
                  "dengan panah dan lingkaran di titiknya. Taruh baik dan buruk berdampingan. Pakai teks "
                  "besar dan ruang lega. Hindari paragraf panjang dan jargon. Jangan pakai warna sebagai "
                  "satu-satunya tanda. Ravi menambah centang, silang, dan kata baik dan tidak baik. "
                  "Bagaimana mengajarkannya?",
    },
    {
        "key": "p09", "num": 9, "title": "Delivering at the Gemba",
        "points": [("Explain why it matters", "Jelaskan kenapa penting"),
                   ("Show, demonstrate, compare", "Tunjukkan part aslinya"),
                   ("Ask questions, let them try", "Ajukan pertanyaan singkat"),
                   ("A signature alone proves nothing", "Tanda tangan saja")],
        "example": "Ravi teaches each lesson in 5 minutes at shift start, then watches every operator do it.",
        "example_cue": "Ravi mengajar tiap pelajaran",
        "script": "Ajarkan di tempat kerja. Jelaskan kenapa penting, bagi kualitas atau keselamatan. "
                  "Tunjukkan part aslinya. Peragakan pelan, lalu bandingkan baik dan buruk. Ajukan "
                  "pertanyaan singkat untuk cek paham. Biarkan pelajar mencoba, koreksi langsung. Ravi "
                  "mengajar tiap pelajaran lima menit di awal shift. Lalu ia mengamati tiap operator. Tanda "
                  "tangan saja tak membuktikan. Di mana lagi OPL membantu?",
    },
    {
        "key": "p10", "num": 10, "title": "OPLs for Box Build & Quality",
        "points": [("Boards: AOI false call vs real defect", "Di board"),
                   ("Assembly: screw sequence, connector locking", "Di perakitan"),
                   ("Test: firmware version check", "Di pengujian"),
                   ("Packing: label and accessory checks", "Di pengemasan")],
        "example": "Wrong PCB prevention: where to read the board number, how to match the model, what to do "
                   "on a mismatch.",
        "example_cue": "Pelajaran Ravi berikutnya",
        "script": "Hampir tiap proses punya topik OPL. Di board, ajarkan beda alarm palsu AOI dan cacat "
                  "nyata. Di perakitan, urutan sekrup dan penguncian konektor. Di pengujian, cek versi "
                  "firmware. Di pengemasan, cek label dan aksesori. Pelajaran Ravi berikutnya mencegah "
                  "salah PCB. Di mana membaca nomor board, cara mencocokkan model, dan tindakan bila tak "
                  "cocok. Topik mana yang paling membantu Anda?",
    },
    {
        "key": "p11", "num": 11, "title": "OPLs and Other Lean Tools",
        "points": [("After a Kaizen: the new method", "Setelah Kaizen"),
                   ("After a Poka Yoke: what its alarm means", "Setelah Poka Yoke"),
                   ("5S standards and machine care", "Ia mengajarkan standar 5S"),
                   ("Lessons from root cause analysis", "Ia berbagi pelajaran")],
        "example": "New fixture → an OPL on how to load it, and what the red light means.",
        "example_cue": "Tim Ravi memasang",
        "script": "OPL membantu alat Lean lain di lantai. Setelah Kaizen, OPL mengajarkan metode baru. "
                  "Setelah Poka Yoke dipasang, ia menjelaskan cara kerja alatnya, dan arti alarmnya. Ia "
                  "mengajarkan standar 5S, dan rawat dasar mesin untuk TPM. Ia berbagi pelajaran dari "
                  "analisis akar masalah. Tim Ravi memasang fixture baru. OPL mereka mengajarkan cara "
                  "memuat, dan arti lampu merah. Bagaimana menjaga OPL tetap benar?",
    },
    {
        "key": "p12", "num": 12, "title": "Control and Revisions",
        "points": [("Number, owner, approver", "Beri nomor unik"),
                   ("Linked to the SOP it supports", "Tautkan ke SOP"),
                   ("Reviewed whenever anything changes", "Tinjau tiap kali"),
                   ("Old copies removed from the line", "Dan singkirkan salinan lama")],
        "example": "When the connector supplier changed, Ravi revised the lesson and pulled every old copy.",
        "example_cue": "Saat pemasok konektor Ravi",
        "script": "OPL adalah dokumen terkendali, meski singkat. Beri nomor unik, pemilik, dan penyetuju. "
                  "Tautkan ke SOP yang didukungnya. Tinjau tiap kali produk, proses, atau standar berubah. "
                  "Dan singkirkan salinan lama dari lini. Saat pemasok konektor Ravi berganti, ia merevisi "
                  "pelajarannya, dan menarik semua salinan lama. Ini aturan emasnya. OPL tak boleh "
                  "bertentangan dengan standar terkini. Jadi, berhasilkah?",
    },
    {
        "key": "p13", "num": 13, "title": "Measuring Effectiveness",
        "points": [("Changed behavior is the result", "Hasilnya perubahan perilaku"),
                   ("Check knowledge with questions", "Jadi cek pengetahuan"),
                   ("Watch the method days later", "Lalu amati metodenya"),
                   ("Track the targeted defect", "Dan pantau cacat")],
        "example": "Night shift: 14 cracked connectors a week → 1 a week, six weeks after the lesson.",
        "example_cue": "Shift malam Ravi meretakkan",
        "script": "Ini ujian sejatinya. Pelatihan selesai bukan hasil. Hasilnya perubahan perilaku. Jadi "
                  "cek pengetahuan dengan sedikit pertanyaan. Lalu amati metodenya di Gemba, beberapa hari "
                  "kemudian. Dan pantau cacat sasaran Anda. Shift malam Ravi meretakkan empat belas "
                  "konektor seminggu. Enam minggu kemudian, hanya satu. Jika masalah berlanjut, jangan cuma "
                  "latih ulang. Cek juga standar dan proses. Salah apa yang dihindari?",
    },
    {
        "key": "p14", "num": 14, "title": "Common Mistakes",
        "points": [("Too much content → split it", "Terlalu banyak isi"),
                   ("Text only → add real photos", "Hanya teks"),
                   ("Signature only → demonstrate and observe", "Pelatihan cuma tanda tangan"),
                   ("Old version on the wall → revision control", "Versi lama")],
        "example": "Ravi's first draft covered four topics. He split it into four lessons.",
        "example_cue": "Draf pertama Ravi",
        "script": "Waspadai salah klasik. Terlalu banyak isi di satu halaman? Pecah. Hanya teks, tanpa "
                  "gambar? Tambah foto asli. Pelatihan cuma tanda tangan? Peragakan, tanya, amati. Versi "
                  "lama masih di dinding? Kontrol revisi. Tak dicek hasilnya? Pantau cacatnya. Jangan pakai "
                  "OPL untuk menyalahkan. Draf pertama Ravi memuat empat topik, dipecah jadi empat "
                  "pelajaran. Siap?",
    },
    {
        "key": "p15", "num": 15, "title": "Roadmap & Creator Checklist",
        "points": [("Plan template, numbering, approval", "Rencanakan template"),
                   ("Pilot on the biggest defects or risks", "Uji coba beberapa pelajaran"),
                   ("Train the trainers, use at the gemba", "Latih supervisor"),
                   ("Measure the effect, build a library", "Ukur dampak")],
        "example": "Before release, ask: Is it correct? Is the point obvious?",
        "example_cue": "Sebelum merilis pelajaran",
        "script": "Terapkan dalam tahap sederhana. Rencanakan template, penomoran, dan alur setuju. Uji "
                  "coba beberapa pelajaran pada cacat atau risiko keselamatan besar. Latih supervisor dan "
                  "operator terampil mengajarkannya. Lalu pakai di rapat shift dan Gemba. Ukur dampak, "
                  "bangun pustaka terkendali. Sebelum merilis pelajaran, tanyakan. Sudah benar? Poinnya "
                  "jelas? Ajarkan satu poin dengan baik, jaga agar terkini.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "One thing", "icon": "check"}, {"label": "Minutes to learn", "icon": "clock"},
        {"label": "Visual", "icon": "camera"}, {"label": "At the workplace", "icon": "wrench"}]},
    "p02": {"type": "versus", "items": [
        {"label": "Replacing the SOP", "sub": "or cramming a big topic", "icon": "cross", "with": 0},
        {"label": "Beside the SOP", "sub": "Points to the exact step", "icon": "clipboard", "with": 2}]},
    "p03": {"type": "compare", "before": {"label": "Night shift", "value": 14}, "after": {"label": "Day shift", "value": 2},
            "unit": "cracked connectors a week", "note": "Same SOP, different know-how", "with": "example"},
    "p04": {"type": "icons", "items": [
        {"label": "Basic knowledge", "icon": "chip", "with": 0}, {"label": "Problem", "icon": "warning", "with": 1},
        {"label": "Improvement", "icon": "chartUp", "with": 2}, {"label": "Safety", "icon": "shield", "with": 3},
        {"label": "Quality", "icon": "check", "with": 3}, {"label": "Maintenance", "icon": "wrench", "with": 3}]},
    "p05": {"type": "icons", "items": [
        {"label": "Repeat defect solved", "icon": "check"}, {"label": "New product or jig", "icon": "box"},
        {"label": "Misunderstood step", "icon": "search"}, {"label": "Near miss, or a trick", "icon": "warning"}]},
    "p06": {"type": "doc", "items": [
        {"label": "OPL-012 · Connector insertion · Rev B", "icon": "label", "with": 0},
        {"label": "Key point: push until it clicks", "icon": "key", "with": 1},
        {"label": "", "icon": "goodbad", "with": 2},
        {"label": "Caution: never force it", "icon": "warning", "with": 2},
        {"label": "Owner · approved · trained", "icon": "person", "with": 3}]},
    "p07": {"type": "flow", "items": [
        {"label": "One learning objective", "icon": "search"},
        {"label": "Go to the gemba", "sub": "Verify the standard", "icon": "walk"},
        {"label": "Simple words, real photos", "icon": "camera"},
        {"label": "Check, then approve", "icon": "check", "tone": "good"}]},
    "p08": {"type": "icons", "items": [
        {"label": "Real photos, arrows", "icon": "camera", "with": 0},
        {"label": "Good and bad side by side", "icon": "shape", "with": 1},
        {"label": "Large text, space", "icon": "label", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Color only", "sub": "Not everyone sees it", "icon": "warning"},
            {"label": "Tick, cross + words", "sub": "Good / not good", "icon": "check"}]}},
    "p09": {"type": "flow", "items": [
        {"label": "Explain why it matters", "icon": "person"},
        {"label": "Show, demonstrate, compare", "icon": "camera"},
        {"label": "Ask, then let them try", "icon": "hand"},
        {"label": "A signature proves nothing", "icon": "cross", "tone": "bad"}]},
    "p10": {"type": "flow", "items": [
        {"label": "Boards", "sub": "AOI false call vs real defect", "icon": "chip"},
        {"label": "Assembly", "sub": "Screw sequence, connector locking", "icon": "screw"},
        {"label": "Test", "sub": "Firmware version check", "icon": "test"},
        {"label": "Packing", "sub": "Label and accessories", "icon": "label"}]},
    "p11": {"type": "icons", "items": [
        {"label": "Kaizen", "icon": "chartUp"}, {"label": "Poka Yoke", "icon": "key"},
        {"label": "5S + TPM", "icon": "tray"}, {"label": "Root cause", "icon": "search"}]},
    "p12": {"type": "flow", "items": [
        {"label": "Number, owner, approver", "icon": "label"},
        {"label": "Linked to its SOP", "icon": "clipboard"},
        {"label": "Reviewed on every change", "icon": "sequence"},
        {"label": "Old copies removed", "icon": "trash", "tone": "good"}]},
    "p13": {"type": "icons", "items": [
        {"label": "Changed behavior", "icon": "person", "with": 0},
        {"label": "A few questions", "icon": "search", "with": 1},
        {"label": "Watch, days later", "icon": "clock", "with": 2}],
        "then": {"type": "compare", "before": {"label": "Before", "value": 14}, "after": {"label": "6 weeks after", "value": 1},
                 "unit": "cracked connectors a week, night shift", "note": "The lesson changed behavior", "with": "example"}},
    "p14": {"type": "icons", "items": [
        {"label": "Too much?", "sub": "Split it", "icon": "stack"},
        {"label": "Text only?", "sub": "Add real photos", "icon": "camera"},
        {"label": "Signature only?", "sub": "Observe the work", "icon": "hand"},
        {"label": "Old version?", "sub": "Revision control", "icon": "sequence"}]},
    "p15": {"type": "steps", "items": [
        {"label": "Template + numbering", "with": 0}, {"label": "Pilot on big defects", "with": 1},
        {"label": "Train the trainers", "with": 2}, {"label": "Use at the gemba", "with": 2},
        {"label": "Measure the effect", "with": 3}, {"label": "Build a library", "with": 3}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "A draft OPL covers connector insertion, screw torque, label checks and ESD on one page. "
                    "What's the problem?",
        "options": ["It needs more text", "It has too many points — split it into separate OPLs",
                    "It should be in color only"],
        "correct": 1,
        "explanation": "An OPL teaches ONE point. Four topics on one page dilute the message — make four focused "
                       "OPLs instead.",
        "q_script": "Cek cepat. Draf pelajaran memuat pemasangan konektor, torsi sekrup, cek label, dan ESD, "
                    "di satu halaman. Apa masalahnya? Pikirkan sejenak.",
        "a_script": "Poinnya terlalu banyak. One Point Lesson mengajarkan satu hal. Pecah jadi empat "
                    "pelajaran.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "Everyone signed the OPL two weeks ago, but the same defect is back. What should the "
                    "supervisor do FIRST?",
        "options": ["Make everyone sign it again", "Observe the work and check the standard, method and lesson",
                    "Blame the operators who signed", "Remove the OPL from the line"],
        "correct": 1,
        "explanation": "Signatures don't prove learning. Go and observe: is the method followed, is the standard "
                       "right, is the OPL clear? Then fix the cause.",
        "q_script": "Satu lagi, sebuah skenario. Semua meneken pelajaran dua minggu lalu, tapi cacat yang "
                    "sama kembali. Apa langkah pertama supervisor? Coba pikirkan.",
        "a_script": "Pergi dan amati kerjanya. Cek metode, standar, dan pelajarannya. Tanda tangan tak "
                    "membuktikan belajar, cari penyebab sebenarnya.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
