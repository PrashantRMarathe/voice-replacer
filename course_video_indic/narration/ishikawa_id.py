"""ishikawa in Indonesian, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Indonesian neural female voice (id-ID-GadisNeural).

  bash tools/build_hindi.sh ishikawa_id --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "ik_id"
NAME = "ishikawa_id"
LANG = "id"
VOICE = "id-ID-GadisNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Indonesian script for the voice. Longest first.
SPOKEN = {
    "Kaoru Ishikawa": "Kaoru Isikawa",
    "Ishikawa": "Isikawa",
    "Pareto": "Pareto",
    "Jidoka": "Jidoka",
    "Gemba": "Gemba",
    "PFMEA": "pe ef em e a",
    "SOP": "es o pe",
    "ESD": "e es de",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Kegagalan uji port di lini switch naik enam kali lipat dalam seminggu. Rapat pertama dua "
    "jam. Hasilnya satu keputusan. Beli tester baru. Familiar? Di pelajaran ini, Anda belajar "
    "diagram Ishikawa, disebut juga tulang ikan. Anda akan mencari penyebab secara luas, lalu "
    "membuktikan yang nyata sebelum keluar satu rupee pun. Kita ikuti Nikhil, insinyur mutu "
    "di lini network switch."
)
OUTRO_SCRIPT = (
    "Jadi, ingat tiga hal. Mulai dengan akibat yang tajam dan terukur di kepala. Cari luas di "
    "enam M, tanpa menyalahkan. Dan anggap tiap tulang tebakan sampai bukti membuktikannya. "
    "Tugas Anda minggu ini. Gambar tulang ikan untuk satu masalah berulang, dan pilih tiga "
    "penyebab yang diuji dulu. Kerja bagus, pelajaran selesai. Berikutnya, Anda belajar "
    "Jidoka."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What a Fishbone Is",
        "points": [("One problem at the head", "Satu masalah ada"),
                   ("Possible causes on the bones", "penyebab yang mungkin"),
                   ("A team thinking tool", "Ini alat tim")],
        "example": "Nikhil's problem: network switches failing the port-link test.",
        "example_cue": "Masalah Nikhil",
        "script": "Diagram Ishikawa mirip kerangka ikan. Satu masalah ada di kepala. Semua penyebab yang "
                  "mungkin bercabang di tulang, dikelompokkan per keluarga. Ini alat tim, jadi semua "
                  "melihat seluruh pencarian di satu halaman. Alat ini mencegah Anda melompat ke ide "
                  "pertama. Masalah Nikhil: switch gagal uji port-link. Dari mana alat ini berasal?",
    },
    {
        "key": "p02", "num": 2, "title": "Origins, and Its Limits",
        "points": [("Kaoru Ishikawa, quality pioneer", "Kaoru Ishikawa"),
                   ("One of seven basic quality tools", "tujuh alat mutu dasar"),
                   ("Shows possible causes, proves nothing", "tak membuktikan")],
        "example": "Buying a new tester was a guess. The fishbone would make it one guess among many.",
        "example_cue": "Membeli tester baru",
        "script": "Dipopulerkan oleh Kaoru Ishikawa, pakar mutu Jepang. Ini salah satu dari tujuh alat mutu "
                  "dasar. Kuncinya: ia menunjukkan penyebab yang mungkin, tapi tak membuktikan satu pun. "
                  "Bukti datang nanti, dari pengamatan, pengukuran dan uji coba. Membeli tester baru cuma "
                  "tebakan. Tulang ikan menjadikannya satu tebakan di antara banyak. Jadi seperti apa "
                  "ikannya?",
    },
    {
        "key": "p03", "num": 3, "title": "Anatomy of the Fish",
        "points": [("Head: the effect", "Kepala adalah"),
                   ("Spine and major bones: cause families", "Tulang punggung menghubungkan"),
                   ("Minor bones: specific causes", "Tulang kecil memuat")],
        "example": "Write a cause as “suspected” until it's proven.",
        "example_cue": "Aturan Nikhil",
        "script": "Baca dari kiri ke kanan. Kepala adalah akibat, masalah yang dipecahkan. Tulang punggung "
                  "menghubungkan semua. Tulang besar: keluarga penyebab, seperti mesin atau metode. Tulang "
                  "kecil memuat penyebab spesifik, tulang lebih kecil lebih dalam lagi. Aturan Nikhil "
                  "sederhana. Tiap penyebab dicurigai, sampai terbukti. Apa isi kepalanya?",
    },
    {
        "key": "p04", "num": 4, "title": "A Sharp Effect",
        "points": [("What, where, when, how much", "Sebutkan apa yang gagal"),
                   ("A baseline and a denominator", "Tambahkan baseline"),
                   ("One defect mode at a time", "Satu mode cacat")],
        "example": "“Port-link failures on switch Line 3 rose from 5 to 32 per 1,000 this week.”",
        "example_cue": "Nikhil menulis",
        "script": "Kepala kabur, ikan pun kabur. Mutu jelek tak membantu. Sebutkan apa yang gagal, di mana, "
                  "kapan, berapa banyak. Tambahkan baseline dan penyebut yang jelas. Satu mode cacat per "
                  "kali. Nikhil menulis satu kalimat. Kegagalan port-link di lini switch tiga naik dari "
                  "lima menjadi tiga puluh dua per seribu minggu ini. Lebih tajam, kan?",
    },
    {
        "key": "p05", "num": 5, "title": "The 6M: People, Machine, Method",
        "points": [("People: skill, workload, handover", "Manusia mencakup"),
                   ("Machine: wear, settings, maintenance", "Mesin mencakup"),
                   ("Method: sequence, SOP, changeover", "Metode mencakup")],
        "example": "Use the families as prompts, not rigid boxes.",
        "example_cue": "Pakai sebagai pemicu",
        "script": "Umumnya tim pakai enam keluarga, enam M. Manusia mencakup keahlian, pelatihan, beban "
                  "kerja dan serah terima. Mesin mencakup aus fixture, setelan, perawatan dan software. "
                  "Metode mencakup urutan, SOP, changeover dan cek setup. Tiap keluarga, tanya tim satu "
                  "hal. Bisakah ini menjelaskan akibatnya? Pakai sebagai pemicu, bukan kotak kaku. Satu "
                  "penyebab bisa di dua keluarga. Tiga M lainnya?",
    },
    {
        "key": "p06", "num": 6, "title": "Material, Measurement, Environment",
        "points": [("Material: supplier, lot, handling", "Material mencakup"),
                   ("Measurement: gauges, test limits, false rejects", "Pengukuran mencakup"),
                   ("Environment: ESD, humidity, dust, heat", "Lingkungan mencakup")],
        "example": "Measurement is the one teams forget. Is the tester itself telling the truth?",
        "example_cue": "Pengukuran paling sering",
        "script": "Material mencakup variasi pemasok, lot yang salah, dan rusak saat handling. Pengukuran "
                  "mencakup alat ukur, batas uji, kalibrasi dan reject palsu. Lingkungan mencakup ESD, "
                  "kelembapan, debu, cahaya dan panas. Pengukuran paling sering dilupakan. Apakah tester "
                  "itu sendiri jujur? Ingat itu. Fixture uji yang aus bisa menggagalkan unit bagus "
                  "seharian. Sebelum menggambar, kumpulkan apa?",
    },
    {
        "key": "p07", "num": 7, "title": "Collect Evidence First",
        "points": [("A Pareto of defect types", "Pareto"),
                   ("Split by shift, lot, station, tester", "Pilah data"),
                   ("Compare good units with bad", "Bandingkan unit bagus")],
        "example": "Failures clustered on two of the four test stations.",
        "example_cue": "Pemilahan pertama Nikhil",
        "script": "Bawa data ke ruangan. Mulai dengan Pareto jenis cacat, agar Anda menggarap yang "
                  "terbesar. Pilah data per shift, lot, stasiun dan tester. Bandingkan unit bagus dan buruk "
                  "berdampingan. Pemilahan pertama Nikhil mengejutkan. Kebanyakan kegagalan datang dari dua "
                  "dari empat stasiun uji. Apa yang Anda curigai dari itu saja?",
    },
    {
        "key": "p08", "num": 8, "title": "Build It: Eight Steps",
        "points": [("Define the effect, gather the team", "Tetapkan akibat"),
                   ("Draw the bones, brainstorm, no blame", "Gambar kepala"),
                   ("Ask why, merge, prioritize", "Tanya kenapa ini"),
                   ("Assign owners to test causes", "Tunjuk pemilik")],
        "example": "Nikhil's team: production, quality, test, maintenance and stores.",
        "example_cue": "Tim Nikhil",
        "script": "Delapan langkah. Tetapkan akibat, kumpulkan tim lintas fungsi. Gambar kepala, tulang "
                  "punggung, keluarga. Brainstorm penyebab tanpa debat, tanpa menyalahkan. Tanya kenapa ini "
                  "bisa terjadi, untuk menggali. Gabung duplikat, prioritaskan pakai data. Tunjuk pemilik "
                  "untuk menguji tiap penyebab. Tim Nikhil: produksi, mutu, uji, perawatan dan gudang. "
                  "Kenapa gudang?",
    },
    {
        "key": "p09", "num": 9, "title": "Nikhil's Fishbone",
        "points": [("Machine: press-fit height drift", "Mesin punya"),
                   ("Measurement: worn test cables", "Pengukuran punya"),
                   ("Material, method, people, environment", "Tulang lain")],
        "example": "Twenty-three possible causes in forty minutes.",
        "example_cue": "Dalam empat puluh menit",
        "script": "Karena masalah material sering bermula di gudang. Ini temuan tim. Mesin punya alat "
                  "press-fit yang tinggi stopnya mungkin bergeser. Pengukuran punya kabel uji loopback, "
                  "dicolok ribuan kali. Tulang lain memuat lot port pemasok baru, cek pemasangan yang "
                  "hilang, kru sementara dan catatan ESD. Dalam empat puluh menit, ada dua puluh tiga "
                  "penyebab. Mana yang diuji dulu?",
    },
    {
        "key": "p10", "num": 10, "title": "Fishbone, Then Five Whys",
        "points": [("Fishbone goes wide", "Tulang ikan melebar"),
                   ("Five whys goes deep", "Lima kenapa menggali dalam"),
                   ("Never stop at operator error", "jangan pernah berhenti")],
        "example": "Why worn cables? No change limit. Why? Cables weren't in the maintenance plan.",
        "example_cue": "Ambil kabel uji",
        "script": "Pakai dua alat. Tulang ikan melebar, mencari kandidat. Lima kenapa menggali dalam, di "
                  "satu jalur. Ambil kabel uji. Kenapa aus? Tak ada yang menggantinya. Kenapa? Tak ada di "
                  "rencana perawatan. Jangan pernah berhenti di kesalahan operator. Tanya apa yang "
                  "memungkinkannya. Rantai meyakinkan pun bukan bukti. Bagaimana membuktikannya?",
    },
    {
        "key": "p11", "num": 11, "title": "Prove It: The Evidence Ladder",
        "points": [("Observe it at the gemba", "Amati kondisi di Gemba"),
                   ("Trace and measure", "Telusuri kegagalan"),
                   ("Experiment, then replicate", "Jalankan eksperimen terkendali")],
        "example": "Votes don't count. A single good trial isn't proof either.",
        "example_cue": "Voting bukan bukti",
        "script": "Naiki tangga bukti. Amati kondisi di Gemba. Telusuri kegagalan ke lot, shift, stasiun "
                  "dan peralatan. Ukur dengan alat terkalibrasi. Jalankan eksperimen terkendali, ubah satu "
                  "faktor per kali. Lalu ulangi, untuk menunjukkan akibatnya benar hilang. Voting bukan "
                  "bukti. Satu uji coba bagus pun bukan bukti. Jadi apa yang dibuktikan Nikhil?",
    },
    {
        "key": "p12", "num": 12, "title": "Two Causes, Both Real",
        "points": [("Worn cables: false failures", "Kabel baru langsung memangkas"),
                   ("Press height drift: real failures", "stop press-fit"),
                   ("Causes can coexist", "Dua penyebab")],
        "example": "Retest with new cables: 6 of 10 'failed' switches passed. The other 4 had shallow ports.",
        "example_cue": "Ia menguji ulang",
        "script": "Ia menguji ulang sepuluh switch gagal, dengan kabel baru. Enam lolos. Kabel baru "
                  "langsung memangkas kegagalan palsu. Empat lainnya benar gagal. Port-nya dangkal, karena "
                  "stop press-fit bergeser. Dua penyebab, keduanya nyata, bersamaan. Ini lebih sering dari "
                  "dugaan Anda. Memperbaiki satu saja menyisakan separuh masalah. Tester baru tak akan "
                  "memperbaiki keduanya. Jadi tindakan apa yang Anda ambil?",
    },
    {
        "key": "p13", "num": 13, "title": "Strong Corrective Actions",
        "points": [("Design it out before retraining", "Rancang agar penyebabnya hilang"),
                   ("Locks, interlocks, counters", "Pakai kunci"),
                   ("Update SOP, PFMEA, control plan", "perbarui SOP")],
        "example": "Cable insertion counter with a change limit. Press height check and lock at every shift "
                   "start.",
        "example_cue": "Tim Nikhil memasang",
        "script": "Rancang agar penyebabnya hilang, sebelum andalkan pengingat atau pelatihan ulang. Pakai "
                  "kunci, interlock, penghitung dan fixture. Lalu perbarui SOP, PFMEA, control plan dan "
                  "pelatihan, bersamaan. Tim Nikhil memasang penghitung colokan tiap kabel uji, dengan "
                  "batas ganti. Tinggi press dicek dan dikunci tiap awal shift. Bagaimana Anda tahu "
                  "berhasil?",
    },
    {
        "key": "p14", "num": 14, "title": "Prove It Worked",
        "points": [("Set the target before you start", "Tetapkan target"),
                   ("A fixed window and sample size", "jendela tetap"),
                   ("32 → 4 per 1,000, held for 30 days", "Kegagalan turun")],
        "example": "Zero false failures from worn cables, over 30 production days.",
        "example_cue": "Tak satu pun",
        "script": "Tetapkan target sebelum perubahan, bukan sesudah hasil. Tentukan jendela tetap dan "
                  "ukuran sampel. Nikhil memilih tiga puluh hari produksi. Ia juga menguji penghitung "
                  "dengan kabel aus, membuktikan ia diblokir. Kegagalan turun dari tiga puluh dua per "
                  "seribu ke empat, dan bertahan. Tak satu pun kegagalan palsu dari kabel aus. Anggaran "
                  "tester kembali ke laci. Kesalahan apa yang perlu dihindari?",
    },
    {
        "key": "p15", "num": 15, "title": "Mistakes and Best Practices",
        "points": [("Vague effects and mixed defects", "Akibat yang kabur"),
                   ("Missing functions in the room", "Melupakan perawatan"),
                   ("No validation after the session", "Berhenti setelah")],
        "example": "Keep rejected causes on the chart, with the evidence that ruled them out.",
        "example_cue": "Simpan penyebab yang ditolak",
        "script": "Waspadai kesalahan ini. Akibat yang kabur, atau beberapa cacat dicampur. Melupakan "
                  "perawatan, uji atau gudang. Menulis operator ceroboh alih-alih melihat sistemnya. "
                  "Berhenti setelah brainstorm, tanpa uji dan pemilik. Simpan penyebab yang ditolak di "
                  "diagram, dengan bukti penolakannya. Tim berikutnya berterima kasih. Kesalahan mana yang "
                  "pernah Anda lihat?",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "flow", "items": [
        {"label": "Possible causes", "icon": "search", "with": 1},
        {"label": "Cause families", "icon": "stack", "with": 1},
        {"label": "The problem", "sub": "At the head", "icon": "warning", "tone": "bad", "with": 0}]},
    "p02": {"type": "versus", "items": [
        {"label": "Proof", "sub": "Not from the fishbone", "icon": "cross", "tone": "bad", "with": 2},
        {"label": "Possible causes", "sub": "What it shows", "icon": "search", "tone": "good", "with": 2}]},
    "p03": {"type": "icons", "items": [
        {"label": "Head", "sub": "The effect", "icon": "warning", "with": 0},
        {"label": "Major bones", "sub": "Cause families", "icon": "stack", "with": 1},
        {"label": "Minor bones", "sub": "Specific causes", "icon": "search", "with": 2}]},
    "p04": {"type": "versus", "items": [
        {"label": "“Quality is bad”", "sub": "Vague", "icon": "cross", "tone": "bad", "with": 0},
        {"label": "5 → 32 per 1,000", "sub": "Line 3, port-link, this week", "icon": "check", "tone": "good", "with": "example"}]},
    "p05": {"type": "icons", "items": [
        {"label": "People", "icon": "person", "with": 0},
        {"label": "Machine", "icon": "gear", "with": 1},
        {"label": "Method", "icon": "clipboard", "with": 2}]},
    "p06": {"type": "icons", "items": [
        {"label": "Material", "icon": "box", "with": 0},
        {"label": "Measurement", "icon": "scale", "tone": "bad", "with": 1},
        {"label": "Environment", "icon": "wave", "with": 2}]},
    "p07": {"type": "bars", "label": "", "note": "Port-link failures by test station", "with": "example", "items": [
        {"label": "T1", "value": 14, "tone": "bad", "with": "example"},
        {"label": "T2", "value": 3, "with": "example"},
        {"label": "T3", "value": 12, "tone": "bad", "with": "example"},
        {"label": "T4", "value": 3, "with": "example"}]},
    "p08": {"type": "steps", "items": [
        {"label": "Define, team", "with": 0}, {"label": "Draw, brainstorm", "with": 1},
        {"label": "Why? Merge, rank", "with": 2}, {"label": "Owners test", "with": 3}]},
    "p09": {"type": "icons", "items": [
        {"label": "Machine", "sub": "Press height drift", "icon": "gear", "with": 0},
        {"label": "Measurement", "sub": "Worn test cables", "icon": "scale", "with": 1},
        {"label": "Material", "sub": "New port lot", "icon": "box", "with": 2},
        {"label": "Method", "sub": "No engagement check", "icon": "clipboard", "with": 2},
        {"label": "People", "sub": "Temporary crew", "icon": "person", "with": 2},
        {"label": "Environment", "sub": "ESD records", "icon": "wave", "with": 2}],
        "then": {"type": "stat", "value": 23, "icon": "search", "label": "possible causes in 40 minutes",
                 "unit": "every one still a guess", "with": "example"}},
    "p10": {"type": "steps", "items": [
        {"label": "Cables worn", "with": "example"},
        {"label": "Never replaced", "with": "example"},
        {"label": "Not in the maintenance plan", "with": "example"}]},
    "p11": {"type": "ladder", "top": "STRONGEST", "bottom": "WEAKEST", "items": [
        {"label": "Replicate", "icon": "check", "with": 2},
        {"label": "Experiment", "icon": "test", "with": 2},
        {"label": "Trace and measure", "icon": "scale", "with": 1},
        {"label": "Observe", "icon": "search", "with": 0}]},
    "p12": {"type": "bars", "label": "", "note": "10 failed switches retested with new cables: 6 passed, 4 had shallow ports", "with": "example", "items": [
        {"label": "False fails", "value": 6, "with": "example"},
        {"label": "Real fails", "value": 4, "tone": "bad", "with": "example"}]},
    "p13": {"type": "flow", "items": [
        {"label": "Cable insertion counter", "icon": "count", "with": "example"},
        {"label": "Press height lock", "icon": "lock", "with": "example"},
        {"label": "SOP, PFMEA, control plan", "icon": "clipboard", "tone": "good", "with": 2}]},
    "p14": {"type": "compare", "before": {"label": "Before", "value": 32}, "after": {"label": "After", "value": 4},
            "unit": "port-link failures per 1,000 switches", "note": "Held for 30 production days", "with": 2},
    "p15": {"type": "icons", "items": [
        {"label": "Vague effect", "icon": "warning", "tone": "bad", "with": 0},
        {"label": "Missing functions", "icon": "person", "tone": "bad", "with": 1},
        {"label": "No validation", "icon": "cross", "tone": "bad", "with": 2},
        {"label": "Keep rejected causes", "icon": "clipboard", "tone": "good", "with": "example"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "Which is the best effect to put at the head of a fishbone?",
        "options": ["“Quality problems on the switch line”",
                    "“Port-link failures on Line 3 rose from 5 to 32 per 1,000 this week”",
                    "“The tester is bad”"],
        "correct": 1,
        "explanation": "A good head names one defect, the place, the period and the size, with a baseline. “The "
                       "tester is bad” is already a cause.",
        "q_script": "Cek cepat. Mana akibat terbaik untuk kepala tulang ikan? Pikirkan beberapa detik.",
        "a_script": "Yang kedua. Ia menyebut satu cacat, tempat, periode dan besarnya. Yang terakhir sudah "
                    "berupa penyebab.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "After brainstorming, the team votes “operator carelessness” as the top cause. What next?",
        "options": ["Retrain the operators: the team agreed",
                    "Ask what made the error possible, and test causes with evidence",
                    "Add a warning sign at the station"],
        "correct": 1,
        "explanation": "A vote isn't evidence, and carelessness isn't a controllable cause. Ask which process "
                       "condition made the error possible, then prove it.",
        "q_script": "Satu lagi, kali ini skenario. Setelah brainstorm, tim memilih operator ceroboh sebagai "
                    "penyebab utama. Apa langkah berikutnya? Coba pikirkan.",
        "a_script": "Tanya apa yang memungkinkan kesalahan itu, uji tiap penyebab dengan bukti. Voting bukan "
                    "bukti, ceroboh bukan penyebab terkendali.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
