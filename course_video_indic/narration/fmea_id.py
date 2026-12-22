"""fmea in Indonesian, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Indonesian neural female voice (id-ID-GadisNeural).

  bash tools/build_hindi.sh fmea_id --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "fm_id"
NAME = "fmea_id"
LANG = "id"
VOICE = "id-ID-GadisNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Indonesian script for the voice. Longest first.
SPOKEN = {
    "Gemba": "Gemba",
    "FMEA": "ef em e a",
    "RPN": "er pe en",
    "SOP": "es o pe",
    "5G": "lima ge",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Enam unit radio luar ruang kembali dari lapangan, penuh air. Di dua, gasketnya hilang. "
    "Di empat, terpuntir. Semua lolos inspeksi akhir. Pernah mengalaminya? Kini Anda belajar "
    "FMEA, analisis mode dan efek kegagalan. Anda akan lihat cara menemukan risiko sebelum "
    "sampai ke pelanggan, dan menangani yang terbesar dulu. Kita ikuti Asha, insinyur mutu di "
    "pabrik telekomunikasi."
)
OUTRO_SCRIPT = (
    "Jadi, ingat tiga hal. Bangun rantai yang jelas, dari efek ke mode kegagalan ke penyebab "
    "yang bisa dikendalikan. Beri skor dengan bukti, angka tak boleh menggantikan penilaian. "
    "Utamakan pencegahan, lalu buktikan berhasil sebelum menilai ulang. Tugas Anda minggu "
    "ini. Pilih satu langkah kritis, tulis rantai kegagalannya bersama tim. Kerja bagus. "
    "Berikutnya, Gemba, tempat nyata."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What FMEA Is",
        "points": [("How could it fail, and why?", "Ia bertanya bagaimana"),
                   ("What would the effect be?", "apa efeknya"),
                   ("Act before it reaches the customer", "Lalu Anda bertindak")],
        "example": "Asha's target: the housing gasket on an outdoor 5G small cell.",
        "example_cue": "Sasaran Asha",
        "script": "FMEA adalah metode tim untuk berpikir sebelum gagal. Ia bertanya bagaimana produk atau "
                  "proses bisa gagal, dan mengapa. Ia bertanya apa efeknya, dan kontrol yang ada kini. Lalu "
                  "Anda bertindak, sebelum kegagalan sampai ke pelanggan. Itu mutu bawaan, bukan inspeksi. "
                  "Sasaran Asha: gasket rumah small cell 5G luar ruang. Jadi, kata apa yang perlu Anda "
                  "tahu?",
    },
    {
        "key": "p02", "num": 2, "title": "The Key Words",
        "points": [("Failure mode: how it fails", "Mode kegagalan"),
                   ("Effect: what the customer suffers", "Efek adalah"),
                   ("Cause: why it could happen", "Penyebab adalah"),
                   ("Control and action", "Kontrol mencegah")],
        "example": "Mode: gasket twisted. Effect: water inside. Cause: no seating check.",
        "example_cue": "Bagi Asha",
        "script": "Pelajari lima kata. Mode kegagalan adalah cara persyaratan gagal. Efek adalah akibat "
                  "bagi proses berikut, atau pelanggan. Penyebab adalah mengapa itu terjadi. Kontrol "
                  "mencegah penyebab, atau mendeteksi kegagalan. Tindakan menurunkan risiko. Bagi Asha, "
                  "modenya gasket terpuntir. Efeknya air masuk. Bisa tebak penyebabnya?",
    },
    {
        "key": "p03", "num": 3, "title": "Types of FMEA",
        "points": [("System and design FMEA", "FMEA sistem dan desain"),
                   ("Process FMEA: manufacturing steps", "Process FMEA"),
                   ("Clear start and end boundaries", "Tetapkan batas yang jelas")],
        "example": "Asha's scope: from gasket pick-up to the sealed, tested housing.",
        "example_cue": "Lingkup Asha",
        "script": "Ada beberapa jenis. FMEA sistem dan desain melihat produk dan cara bagiannya bekerja "
                  "sama. FMEA mesin melihat peralatan. Process FMEA melihat langkah produksi, dan itulah "
                  "yang paling dipakai tim Lean. Tetapkan batas yang jelas, agar tetap terkendali. Lingkup "
                  "Asha dari mengambil gasket, sampai rumah tertutup yang teruji. Kapan Anda membuatnya?",
    },
    {
        "key": "p04", "num": 4, "title": "When to Start or Update",
        "points": [("New product or process", "produk baru"),
                   ("Any change: material, tool, layout", "setiap perubahan"),
                   ("After a complaint or escape", "setelah keluhan")],
        "example": "Asha updated hers the day the six wet radios came back.",
        "example_cue": "Asha memperbaruinya",
        "script": "Mulailah untuk produk baru atau proses baru. Perbarui setelah setiap perubahan. "
                  "Material, peralatan, perangkat lunak, perkakas, tata letak, atau metode. Juga setelah "
                  "keluhan, atau saat kontrol tak jalan. FMEA berumur dua tahun menggambarkan pabrik yang "
                  "sudah tak ada. Asha memperbaruinya hari radio basah itu kembali. Siapa yang menyusunnya?",
    },
    {
        "key": "p05", "num": 5, "title": "The Team and the Inputs",
        "points": [("A cross-functional team", "Ajak produksi"),
                   ("Sertakan operator berpengalaman", "operator berpengalaman yang tahu"),
                   ("Flow chart, data, work instructions", "Bawa juga inputnya"),
                   ("Visit the gemba before scoring", "pergi ke Gemba")],
        "example": "At the gemba, Asha saw two gasket sizes sharing one bin.",
        "example_cue": "Di Gemba",
        "script": "Ajak produksi, teknik, mutu, perawatan, dan pengujian. Sertakan operator berpengalaman "
                  "yang tahu kerja nyata. Bawa juga inputnya. Alur proses, data cacat, instruksi kerja, dan "
                  "pelajaran lalu. Lalu pergi ke Gemba sebelum memberi skor. Bandingkan metode tertulis "
                  "dengan kenyataan. Di Gemba, Asha melihat dua ukuran gasket dalam satu wadah. Apa yang "
                  "Anda catat?",
    },
    {
        "key": "p06", "num": 6, "title": "The Seven Steps",
        "points": [("Plan, structure, function", "Rencanakan lingkup"),
                   ("Failure analysis", "analisis kegagalan"),
                   ("Risk analysis", "nilai risikonya"),
                   ("Optimize and document", "ambil tindakan")],
        "example": "Asha's team: one requirement and one failure chain at a time.",
        "example_cue": "Tim Asha",
        "script": "Metodenya tujuh langkah. Rencanakan lingkup, petakan struktur, tulis target tiap "
                  "langkah. Lalu analisis kegagalan, dan nilai risikonya. Terakhir, ambil tindakan, dan "
                  "catat perubahannya. Satu aturan sederhana menjaga rapat tertib. Tim Asha membahas satu "
                  "syarat dan satu rantai kegagalan sekaligus. Seperti apa syarat yang baik?",
    },
    {
        "key": "p07", "num": 7, "title": "Write Clear Functions",
        "points": [("An action verb plus a requirement", "kata kerja, ditambah"),
                   ("Measurable, not vague", "terukur")],
        "example": "Weak: “Fit gasket.” Strong: “Place the correct gasket fully in the groove, with no twist "
                   "or damage.”",
        "example_cue": "Bandingkan ini",
        "script": "Tulis tiap fungsi sebagai kata kerja, ditambah syarat yang bisa dicek. Buat terukur, "
                  "bukan samar. Rakit dengan benar tak berarti apa-apa. Bandingkan ini. Pasang gasket. "
                  "Atau, letakkan gasket yang benar penuh di alur, tanpa puntir atau rusak. Yang kedua "
                  "menunjukkan cara gagalnya. Hilang, salah ukuran, tak duduk, atau terpuntir. Bisa tulis "
                  "ulang satu langkah Anda?",
    },
    {
        "key": "p08", "num": 8, "title": "The Failure Chain",
        "points": [("Effect: water ingress, field failure", "Efeknya air"),
                   ("Mode: gasket missing or twisted", "Mode kegagalannya"),
                   ("Cause: something you can control", "Penyebabnya harus")],
        "example": "Cause: two gasket sizes in one bin, and no check that it's seated.",
        "example_cue": "Penyebab Asha",
        "script": "Sekarang hubungkan rantainya. Efeknya air masuk, dan radio rusak di tiang. Mode "
                  "kegagalannya gasket hilang, atau terpuntir. Penyebabnya harus sesuatu yang bisa Anda "
                  "kendalikan. Jangan tulis ceroboh atau kesalahan manusia. Penyebab Asha spesifik. Dua "
                  "ukuran gasket satu wadah. Dan tak ada cek gasket sudah duduk. Kini Anda bisa merancang "
                  "solusi. Tapi risiko mana duluan?",
    },
    {
        "key": "p09", "num": 9, "title": "Severity, Occurrence, Detection",
        "points": [("Severity: how bad the effect is", "Severity menilai"),
                   ("Occurrence: how often the cause happens", "Occurrence menilai"),
                   ("Detection: how likely we catch it", "Detection menilai"),
                   ("Every score needs evidence", "Dukung skor")],
        "example": "Gasket risk: Severity 8, Occurrence 5, Detection 6.",
        "example_cue": "Tim Asha memberi",
        "script": "Nilai tiga hal, biasanya satu sampai sepuluh. Severity menilai seberapa buruk efeknya. "
                  "Occurrence menilai seberapa sering penyebab terjadi, dengan pencegahan kini. Detection "
                  "menilai peluang Anda menangkapnya sebelum lolos. Di sini, sepuluh berarti mungkin tidak. "
                  "Dukung skor dengan data, bukan perasaan. Tim Asha memberi gasket delapan, lima, enam. "
                  "Totalnya?",
    },
    {
        "key": "p10", "num": 10, "title": "Risk Priority Number",
        "points": [("RPN = Severity × Occurrence × Detection", "Risk Priority Number mengalikan"),
                   ("8 × 5 × 6 = 240", "Hasilnya dua ratus"),
                   ("A guide, not a verdict", "Tapi anggap itu")],
        "example": "Gasket RPN: 240, the highest on Asha's sheet.",
        "example_cue": "Itu angka tertinggi",
        "script": "Risk Priority Number mengalikan ketiga skor itu. Untuk gasket, delapan kali lima kali "
                  "enam. Hasilnya dua ratus empat puluh. Itu angka tertinggi di lembar Asha. Tapi anggap "
                  "itu panduan, bukan vonis. Skor berbeda bisa memberi RPN yang sama. Dan tim bisa tergoda "
                  "menggeser skor agar lolos batas. Jadi, apa lagi yang perlu Anda lihat?",
    },
    {
        "key": "p11", "num": 11, "title": "Severity Comes First",
        "points": [("High severity needs action anyway", "Severity tinggi"),
                   ("High, medium, low action priority", "Banyak tim kini memakai"),
                   ("Ask: is prevention or detection weak?", "Dan selalu tanyakan")],
        "example": "A safety risk with RPN 90 can matter more than a cosmetic one at 200.",
        "example_cue": "Risiko keselamatan",
        "script": "Lihat severity dulu. Severity tinggi wajib ditindak, meski RPN sedang. Banyak tim kini "
                  "memakai action priority, tinggi, sedang, rendah. Tinggi berarti bertindak, atau beri "
                  "alasan resmi. Dan selalu tanyakan kontrol mana yang lemah, pencegahan atau deteksi. "
                  "Risiko keselamatan skor sembilan puluh bisa melebihi cacat tampilan skor dua ratus. "
                  "Setuju?",
    },
    {
        "key": "p12", "num": 12, "title": "Prevention vs Detection",
        "points": [("Prevention: stop the cause happening", "Kontrol pencegahan"),
                   ("Detection: catch it before release", "Kontrol deteksi"),
                   ("Automatic beats human judgment", "otomatis mengalahkan")],
        "example": "Asha's only control: a final visual check. Detection, and a weak one.",
        "example_cue": "Kontrol Asha hanya",
        "script": "Ketahui jenis kontrol Anda. Kontrol pencegahan menghentikan penyebab, seperti part "
                  "berkunci atau kunci resep. Kontrol deteksi menangkap kegagalan sebelum rilis, seperti "
                  "sensor atau uji. Tanyakan apakah tiap kontrol mengecek semua unit, dan bisakah diakali. "
                  "Dan otomatis mengalahkan penilaian manusia, hampir selalu. Kontrol Asha hanya cek visual "
                  "akhir. Deteksi, dan lemah. Apa tambahan Anda?",
    },
    {
        "key": "p13", "num": 13, "title": "Choose Strong Actions",
        "points": [("Eliminate the cause", "Pertama, hilangkan"),
                   ("Prevent it: lock, key, interlock", "Berikutnya, cegah"),
                   ("Improve detection", "Lalu tingkatkan deteksi"),
                   ("Training and checklists last", "Pelatihan dan checklist")],
        "example": "Asha's actions: one gasket per keyed tray, a groove fixture, a presence sensor and a "
                   "leak test.",
        "example_cue": "Asha memilih",
        "script": "Ada tindakan yang lebih kuat. Pertama, hilangkan penyebab lewat desain, jika bisa. "
                  "Berikutnya, cegah, dengan kunci, pasak, atau interlock. Lalu kurangi variasi. Lalu "
                  "tingkatkan deteksi dengan cek otomatis. Pelatihan dan checklist paling akhir, jika tak "
                  "ada yang lebih kuat. Asha memilih baki berkunci satu ukuran gasket, fixture alur, sensor "
                  "keberadaan, dan uji bocor. Berhasil?",
    },
    {
        "key": "p14", "num": 14, "title": "Verify, Then Rescore",
        "points": [("Prove it under real conditions", "Buktikan dulu"),
                   ("Severity stays 8: same effect", "Severity tetap"),
                   ("Occurrence 5 → 2, Detection 6 → 2", "Occurrence turun"),
                   ("RPN 240 → 32", "RPN turun")],
        "example": "Proof first: the sensor caught every bad sample in a 500-unit trial.",
        "example_cue": "Bukti Asha",
        "script": "Jangan menilai ulang hanya karena beli sensor. Buktikan dulu ia bekerja di kondisi "
                  "nyata. Bukti Asha dari uji coba lima ratus unit. Sensor menangkap semua sampel buruk. "
                  "Severity tetap delapan, karena air di dalam tetap sama buruknya. Occurrence turun ke "
                  "dua, detection turun ke dua. RPN turun dari dua ratus empat puluh ke tiga puluh dua. "
                  "Sudah selesai?",
    },
    {
        "key": "p15", "num": 15, "title": "Keep It Alive",
        "points": [("Update control plan, SOP, training", "Perbarui rencana kontrol, SOP"),
                   ("Review high risks every week", "Tinjau risiko tinggi terbuka"),
                   ("Copy lessons to similar products", "Terapkan pelajaran")],
        "example": "Asha's team copied the keyed tray to two other outdoor units.",
        "example_cue": "Tim Asha menerapkan",
        "script": "Belum. FMEA adalah dokumen hidup, bukan formulir arsip. Perbarui rencana kontrol, SOP, "
                  "pelatihan, dan audit. Tinjau risiko tinggi terbuka tiap minggu, dan seluruh lembar "
                  "setelah keluhan. Terapkan pelajaran ke produk serupa. Tim Asha menerapkan baki berkunci "
                  "ke dua unit luar ruang lain. Sejak itu tak ada radio basah kembali. Di mana Anda mulai?",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "flow", "items": [
        {"label": "How could it fail?", "icon": "search", "with": 0},
        {"label": "What's the effect?", "icon": "warning", "with": 1},
        {"label": "Act first", "icon": "shield", "tone": "good", "with": 2}]},
    "p02": {"type": "icons", "items": [
        {"label": "Failure mode", "sub": "How it fails", "icon": "cross", "with": 0},
        {"label": "Effect", "sub": "What it causes", "icon": "warning", "with": 1},
        {"label": "Cause", "sub": "Why it happens", "icon": "search", "with": 2},
        {"label": "Control, action", "sub": "What stops it", "icon": "shield", "tone": "good", "with": 3}]},
    "p03": {"type": "icons", "items": [
        {"label": "System", "icon": "stack", "with": 0},
        {"label": "Design", "icon": "shape", "with": 0},
        {"label": "Process", "icon": "sequence", "tone": "good", "with": 1},
        {"label": "Boundaries", "icon": "pin", "with": 2}]},
    "p04": {"type": "icons", "items": [
        {"label": "New product or process", "icon": "box", "with": 0},
        {"label": "Any change", "icon": "gear", "with": 1},
        {"label": "Complaint or escape", "icon": "warning", "tone": "bad", "with": 2}]},
    "p05": {"type": "icons", "items": [
        {"label": "Cross-functional", "icon": "person", "with": 0},
        {"label": "Operators", "icon": "hand", "with": 1},
        {"label": "Data and flow", "icon": "clipboard", "with": 2},
        {"label": "Gemba first", "icon": "walk", "tone": "good", "with": 3}]},
    "p06": {"type": "steps", "items": [
        {"label": "Plan", "with": 0}, {"label": "Structure", "with": 0},
        {"label": "Function", "with": 0}, {"label": "Failure", "with": 1},
        {"label": "Risk", "with": 2}, {"label": "Optimize", "with": 3},
        {"label": "Document", "with": 3}]},
    "p07": {"type": "versus", "items": [
        {"label": "“Fit gasket”", "sub": "Vague", "icon": "cross", "tone": "bad", "with": "example"},
        {"label": "“Correct gasket, fully seated, no twist”", "sub": "Measurable", "icon": "check", "tone": "good", "with": "example"}]},
    "p08": {"type": "flow", "items": [
        {"label": "Effect", "sub": "Water ingress", "icon": "warning", "tone": "bad", "with": 0},
        {"label": "Failure mode", "sub": "Missing or twisted", "icon": "cross", "tone": "bad", "with": 1},
        {"label": "Cause", "sub": "Mixed bin, no seating check", "icon": "search", "with": "example"}]},
    "p09": {"type": "bars", "label": "", "note": "Severity · Occurrence · Detection, 1 to 10", "with": "example", "items": [
        {"label": "Sev.", "value": 8, "tone": "bad", "with": "example"},
        {"label": "Occ.", "value": 5, "with": "example"},
        {"label": "Det.", "value": 6, "with": "example"}]},
    "p10": {"type": "stat", "value": 240, "icon": "warning", "label": "RPN for the gasket",
            "unit": "8 × 5 × 6", "with": 1},
    "p11": {"type": "ladder", "top": "HIGH", "bottom": "LOW", "items": [
        {"label": "Act, or justify why not", "icon": "warning", "tone": "bad", "with": 1},
        {"label": "Review and improve", "icon": "search", "with": 1},
        {"label": "Maintain and monitor", "icon": "check", "tone": "good", "with": 1}]},
    "p12": {"type": "versus", "items": [
        {"label": "Detection", "sub": "Final visual check", "icon": "search", "with": 1},
        {"label": "Prevention", "sub": "Stop the cause", "icon": "key", "tone": "good", "with": 0}]},
    "p13": {"type": "ladder", "top": "STRONGEST", "bottom": "WEAKEST", "items": [
        {"label": "Eliminate by design", "icon": "shape", "with": 0},
        {"label": "Prevent: key, lock", "icon": "key", "with": 1},
        {"label": "Detect automatically", "icon": "sensor", "with": 2},
        {"label": "Train, checklist", "icon": "clipboard", "with": 3}]},
    "p14": {"type": "compare", "before": {"label": "Before", "value": 240}, "after": {"label": "After", "value": 32},
            "unit": "RPN for the gasket", "note": "Occurrence 5 → 2 · Detection 6 → 2", "with": 3},
    "p15": {"type": "flow", "items": [
        {"label": "Control plan, SOP", "icon": "clipboard", "with": 0},
        {"label": "Weekly risk review", "icon": "calendar", "with": 1},
        {"label": "Copy to similar units", "icon": "sequence", "tone": "good", "with": 2}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "Which is a useful FMEA cause?",
        "options": ["Operator carelessness",
                    "Two gasket sizes share one bin at the station",
                    "Water gets inside the radio"],
        "correct": 1,
        "explanation": "A useful cause is a specific condition you can control. Carelessness is blame, and water "
                       "inside is the effect.",
        "q_script": "Cek cepat. Mana penyebab yang berguna, untuk FMEA? Pikirkan sejenak.",
        "a_script": "Yang kedua. Kondisi spesifik yang bisa Anda kendalikan. Ceroboh hanya menyalahkan, dan "
                    "air di dalam adalah efeknya.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "After adding a sensor and a leak test, the team wants to cut Severity from 8 to 4. Is "
                    "that right?",
        "options": ["Yes: the risk is lower now",
                    "No: Severity changes only if the effect changes",
                    "Yes, if the RPN stays under 100"],
        "correct": 1,
        "explanation": "Severity rates the effect. Water inside a radio is just as bad as before. The new "
                       "controls lower Occurrence and Detection, not Severity.",
        "q_script": "Satu lagi, kali ini skenario. Setelah menambah sensor dan uji bocor, tim ingin "
                    "menurunkan severity dari delapan ke empat. Benarkah? Coba pikirkan.",
        "a_script": "Tidak. Severity menilai efek, dan air di dalam tetap sama buruknya. Kontrol baru "
                    "menurunkan occurrence dan detection.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
