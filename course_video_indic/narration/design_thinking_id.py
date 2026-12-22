"""design_thinking in Indonesian, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Indonesian neural female voice (id-ID-GadisNeural).

  bash tools/build_hindi.sh design_thinking_id --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "dt_id"
NAME = "design_thinking_id"
LANG = "id"
VOICE = "id-ID-GadisNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Indonesian script for the voice. Longest first.
SPOKEN = {
    "Elimination of Waste": "eliminesyen of weist",
    "Design Thinking": "disain tingking",
    "Poka Yoke": "Poka Yoke",
    "SCAMPER": "skemper",
    "Kaizen": "Kaizen",
    "Gemba": "Gemba",
    "TAKT": "takt",
    "A3": "a tiga",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Lini pengemasan terus meleset dari target. Label salah terus lolos. Ide pertamanya "
    "printer lebih cepat, dengan biaya besar. Tak ada yang bertanya pada pengemas. Pernah "
    "mengalaminya? Di pelajaran ini, Anda belajar Design Thinking. Anda akan memahami orang "
    "yang bekerja, memecahkan masalah yang tepat, dan menguji ide dengan murah. Kita ikuti "
    "Pooja, insinyur perbaikan di pabrik alat medis."
)
OUTRO_SCRIPT = (
    "Jadi, tiga hal untuk diingat. Mulai dari orang yang bekerja, amati sebelum memutuskan. "
    "Tentukan kebutuhan tanpa menyembunyikan solusi di dalamnya. Dan uji kecil-kecil, ukur "
    "hasilnya dan apakah orang benar-benar memakainya. Tugas Anda minggu ini. Amati sepuluh "
    "siklus satu tugas sulit, dan bicara dengan tiga orang yang mengerjakannya. Kerja bagus, "
    "pelajaran selesai. Berikutnya, Anda belajar Elimination of Waste."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Design Thinking Is",
        "points": [("Start with the people in the process", "dimulai dari orang"),
                   ("Empathize, define, ideate", "Anda berempati"),
                   ("Prototype and test, then repeat", "Lalu Anda buat prototipe")],
        "example": "Pooja's packing station: infusion pumps, labels, and packers nobody had asked.",
        "example_cue": "Tantangan Pooja",
        "script": "Design Thinking adalah cara memecahkan masalah yang dimulai dari orang dalam proses. "
                  "Yang mengerjakan, mendukung, atau menerima hasilnya. Anda berempati, dengan mengamati "
                  "kerja nyata. Anda tentukan kebutuhan nyata, dan cari banyak opsi. Lalu Anda buat "
                  "prototipe kecil, uji, dan belajar. Lalu ulangi. Tantangan Pooja adalah stasiun "
                  "pengemasan pompa infus. Jadi, apa hubungannya dengan Lean?",
    },
    {
        "key": "p02", "num": 2, "title": "Design Thinking and Lean",
        "points": [("It doesn't replace Lean tools", "Ini tidak menggantikan A3"),
                   ("It finds the right problem first", "Ini membantu Anda menemukan"),
                   ("People adopt what they help design", "orang mau memakai")],
        "example": "Last year's new packing method lasted two weeks. The packers went back to the old way.",
        "example_cue": "Tahun lalu",
        "script": "Ini tidak menggantikan A3, Kaizen, atau Poka Yoke. Ini membantu Anda menemukan masalah "
                  "yang tepat sebelum memilihnya. Lean membuang pemborosan. Design Thinking memastikan "
                  "perubahan cocok dengan orang dan kerja nyata. Bonusnya, orang mau memakai apa yang ikut "
                  "mereka rancang. Tahun lalu, metode kemas baru bertahan dua minggu. Lalu pengemas "
                  "diam-diam kembali ke cara lama. Menurut Anda, kenapa?",
    },
    {
        "key": "p03", "num": 3, "title": "Working Principles",
        "points": [("Observe without assuming", "Amati tanpa menganggap"),
                   ("Separate facts from opinions", "Pisahkan fakta"),
                   ("Prototype small before big changes", "Coba ide kecil-kecil"),
                   ("Measure results and acceptance", "Ukur hasilnya")],
        "example": "Pooja's rule: “Show me” before “tell me”.",
        "example_cue": "Aturan Pooja",
        "script": "Beberapa prinsip menjaga Anda tetap jujur. Amati tanpa menganggap Anda sudah tahu "
                  "jawabannya. Pisahkan fakta dari opini, dan dari usulan solusi. Anggap operator dan tim "
                  "pendukung sebagai pengguna Anda. Coba ide kecil-kecil, sebelum mengubah seluruh proses. "
                  "Ukur hasilnya, dan apakah orang benar-benar menerima perubahan. Aturan Pooja sederhana. "
                  "Tunjukkan dulu, baru jelaskan. Mana yang paling sering Anda lewati?",
    },
    {
        "key": "p04", "num": 4, "title": "What It Prevents",
        "points": [("Automating a broken process", "Mengotomasi proses rusak"),
                   ("Fixing only the visible symptom", "Hanya memperbaiki"),
                   ("Solutions people can't follow", "Memaksakan solusi"),
                   ("Big spending before testing", "belanja besar")],
        "example": "The faster printer: a big spend, on a problem nobody had checked.",
        "example_cue": "Printer lebih cepat",
        "script": "Untuk apa? Karena ini mencegah kesalahan mahal. Mengotomasi proses rusak yang tak "
                  "benar-benar Anda pahami. Hanya memperbaiki gejala yang terlihat. Memaksakan solusi yang "
                  "tak bisa diikuti saat shift sibuk. Dan belanja besar, sebelum menguji satu asumsi pun. "
                  "Printer lebih cepat itu contoh sempurna. Belanja besar, untuk masalah yang tak pernah "
                  "dicek. Jadi, apa langkah-langkahnya?",
    },
    {
        "key": "p05", "num": 5, "title": "Five Stages, One Loop",
        "points": [("Empathize · Define · Ideate", "Empati bertanya"),
                   ("Prototype · Test", "Prototipe bertanya"),
                   ("Desirable, feasible, viable", "Jawaban yang baik itu"),
                   ("Move on with evidence, not meetings", "Lanjut ke tahap berikut")],
        "example": "Pooja's gate: no ideas until she had real observations and a baseline.",
        "example_cue": "Pooja pasang satu gerbang",
        "script": "Ada lima tahap, bisa diulang. Empati bertanya apa yang dialami pengguna. Definisi "
                  "bertanya masalah terpenting. Ideasi bertanya apa solusinya. Prototipe bertanya cara "
                  "kerjanya. Uji bertanya apakah ada nilainya. Jawaban yang baik itu diinginkan, bisa "
                  "dibuat, dan layak bisnis. Lanjut ke tahap berikut karena bukti, bukan rapat selesai. "
                  "Pooja pasang satu gerbang. Tak ada ide tanpa pengamatan. Siap?",
    },
    {
        "key": "p06", "num": 6, "title": "Empathize at the Gemba",
        "points": [("Observe across shifts", "Amati beberapa siklus"),
                   ("Interview after you observe", "Lalu ajukan pertanyaan terbuka"),
                   ("Shadow one role end to end", "Ikuti satu orang"),
                   ("Empathy map: say, think, do, feel", "Peta empati")],
        "example": "Pooja watched ten cycles on each shift, then spoke with five packers.",
        "example_cue": "Pooja mengamati",
        "script": "Empati dimulai di Gemba. Amati beberapa siklus, di shift normal dan sibuk. Lalu ajukan "
                  "pertanyaan terbuka, setelah melihat kerja. Ikuti satu orang sepanjang tugasnya, lihat "
                  "serah terimanya. Peta empati membantu memilahnya. Apa yang mereka katakan, pikirkan, "
                  "lakukan, dan rasakan? Pooja mengamati sepuluh siklus tiap shift. Lalu ia bicara dengan "
                  "lima pengemas. Apa yang ia lihat?",
    },
    {
        "key": "p07", "num": 7, "title": "What Pooja Saw",
        "points": [("Walking to fetch labels", "Pengemas berjalan"),
                   ("Two look-alike labels side by side", "Dua label yang nyaris sama"),
                   ("Waiting for the printer", "printer kadang")],
        "example": "“I'm not slow. I'm searching.” A packer, on the night shift.",
        "example_cue": "Seorang pengemas berkata",
        "script": "Bukan pengemas yang lambat. Pengemas berjalan ke rak bersama untuk tiap label. Dua label "
                  "yang nyaris sama diletakkan bersebelahan. Dan printer kadang berhenti, jadi mereka "
                  "menunggu. Seorang pengemas berkata tepat. Saya tidak lambat. Saya sedang mencari. "
                  "Perhatikan yang tak ada? Tak ada yang menyalahkan. Ini fakta kerja, bukan orangnya. "
                  "Bagaimana menjadikannya masalah yang layak dipecahkan?",
    },
    {
        "key": "p08", "num": 8, "title": "Define the Need",
        "points": [("User · need · insight", "pengguna, kebutuhan"),
                   ("No solution inside the statement", "Ia tidak menyebut"),
                   ("A baseline you can measure", "Tambahkan baseline")],
        "example": "Packers need the right label at hand, because look-alike labels and walking cause "
                   "errors. Now: 52 s vs 45 s TAKT, 12 errors per 1,000.",
        "example_cue": "Pooja menulis",
        "script": "Sekarang tentukan kebutuhannya. Pernyataan yang baik menyebut pengguna, kebutuhan, dan "
                  "wawasan. Ia tidak menyebut solusinya. Pooja menulis satu kalimat. Pengemas butuh label "
                  "yang tepat di dekat tangan, karena label mirip dan berjalan memicu kesalahan. Tambahkan "
                  "baseline. Stasiun butuh lima puluh dua detik, dengan TAKT empat puluh lima. Dan dua "
                  "belas pompa per seribu salah label. Ada printer dalam pernyataan itu?",
    },
    {
        "key": "p09", "num": 9, "title": "Ideate: Go Wide First",
        "points": [("Brainwrite before you discuss", "Brainwriting"),
                   ("Ask “How might we…?”", "bagaimana kita bisa"),
                   ("SCAMPER and the waste lens", "Coba SCAMPER")],
        "example": "Pooja's team: 23 ideas in 30 minutes, from packers, quality and stores.",
        "example_cue": "Tim Pooja",
        "script": "Sekarang perluas, sebelum memilih. Brainwriting artinya tiap orang menulis ide sendiri, "
                  "sebelum grup berdiskusi. Jadi suara paling keras tidak menang. Tanyakan bagaimana kita "
                  "bisa, agar batasan jadi peluang. Coba SCAMPER, atau telusuri delapan pemborosan. Tim "
                  "Pooja menulis dua puluh tiga ide dalam tiga puluh menit. Pengemas, mutu, dan gudang "
                  "ikut. Bagaimana memilih satu saja?",
    },
    {
        "key": "p10", "num": 10, "title": "Select With a Scorecard",
        "points": [("Weight each criterion", "Beri bobot tiap kriteria"),
                   ("Rate each concept, add the scores", "Nilai tiap konsep"),
                   ("Safety and quality are gates", "keselamatan dan mutu")],
        "example": "Label slots + scan check: 4.15. New printer at the station: 4.10.",
        "example_cue": "Dua teratas",
        "script": "Pakai kartu skor. Beri bobot tiap kriteria, seperti mutu, penerimaan pengguna, dampak, "
                  "kelayakan, dan biaya. Nilai tiap konsep, satu sampai lima. Kalikan dan jumlahkan. Tapi "
                  "keselamatan dan mutu itu gerbang, bukan skor. Gagal satu, gugur. Dua teratas nyaris "
                  "seri. Slot label per model dengan cek pindai, dan printer baru. Slot menang tipis. Uji "
                  "apa dulu?",
    },
    {
        "key": "p11", "num": 11, "title": "Prototype Small and Cheap",
        "points": [("Paper, cardboard or tape first", "Mulai dengan kertas"),
                   ("One station before the line", "Coba satu stasiun"),
                   ("Hours, not months", "diukur dalam jam")],
        "example": "Cardboard label slots, one per model, taped beside the packer.",
        "example_cue": "Prototipe pertama Pooja",
        "script": "Wujudkan idenya, semurah mungkin. Mulai dengan kertas, kardus, atau selotip di lantai. "
                  "Coba satu stasiun sebelum seluruh lini. Prototipe yang baik diukur dalam jam, bukan "
                  "bulan. Prototipe pertama Pooja dari kardus. Satu slot label per model, ditempel tepat di "
                  "samping pengemas, dengan pemindai di dekat tangan. Biayanya hampir nol. Tapi bagaimana "
                  "ia tahu itu berhasil?",
    },
    {
        "key": "p12", "num": 12, "title": "Plan the Test",
        "points": [("A clear hypothesis", "Tulis hipotesis"),
                   ("Scope, metrics and comparison", "Tetapkan cakupan"),
                   ("A decision rule agreed up front", "Sepakati aturan keputusan")],
        "example": "Hypothesis: label slots + scan check bring cycle time inside TAKT and cut label errors "
                   "by at least 75%.",
        "example_cue": "Hipotesis Pooja",
        "script": "Rencanakan uji sebelum memulainya. Tulis hipotesis. Jika kita ubah ini, kita harapkan "
                  "itu. Tetapkan cakupan, ukuran, dan pembandingnya. Sepakati aturan keputusan di awal. "
                  "Terapkan, sesuaikan, atau hentikan. Hipotesis Pooja jelas. Slot dan cek pindai akan "
                  "membawa cycle time masuk TAKT. Dan kesalahan label turun minimal tiga perempat. Menurut "
                  "Anda, apa yang terjadi?",
    },
    {
        "key": "p13", "num": 13, "title": "The Results",
        "points": [("Cycle time: 52 s down to 44 s", "Cycle time turun"),
                   ("Good pumps per shift: 500 up to 610", "Pompa baik per shift"),
                   ("Label errors: 12 down to 2 per 1,000", "Kesalahan label turun"),
                   ("Walking: 4 m down to 1.2 m", "Jalan kaki turun")],
        "example": "18 of 20 packers used the new method: 90% adoption.",
        "example_cue": "delapan belas dari dua puluh",
        "script": "Uji coba umumnya berhasil. Cycle time turun dari lima puluh dua ke empat puluh empat "
                  "detik. Masuk TAKT. Pompa baik per shift naik dari lima ratus ke enam ratus sepuluh. "
                  "Kesalahan label turun dari dua belas ke dua per seribu. Jalan kaki turun lebih dari "
                  "separuh. Dan delapan belas dari dua puluh pengemas pakai metode baru, sembilan puluh "
                  "persen. Haruskah Pooja menerapkannya besok?",
    },
    {
        "key": "p14", "num": 14, "title": "Adapt Before You Roll Out",
        "points": [("Not 100% adoption? Find out why", "Dua pengemas"),
                   ("Simplify the hard step, test again", "menyederhanakan langkah itu"),
                   ("Check other factors didn't cause it", "Dan pastikan")],
        "example": "The two packers were left-handed. The slots were on the right. Mirror the layout.",
        "example_cue": "Ternyata",
        "script": "Belum. Dua pengemas tidak mengikuti metodenya. Jadi ia tanya kenapa. Ternyata mereka "
                  "kidal, dan slotnya di kanan. Ia menyederhanakan langkah itu, dengan tata letak cermin, "
                  "lalu menguji lagi. Dan pastikan faktor lain tidak memicu kenaikan, seperti campuran "
                  "model lebih mudah atau staf tambahan. Baru setelah itu Anda standarkan. Bagaimana Anda "
                  "mengukur keberhasilan?",
    },
    {
        "key": "p15", "num": 15, "title": "Measure, Standardize, Start",
        "points": [("Outcome, process, adoption, balance", "Ukur hasil"),
                   ("Standardize, train, review at 30/60/90", "standarkan, latih"),
                   ("Start tomorrow: 10 cycles, 3 people", "Mulai besok")],
        "example": "Pooja's 90-day review: errors held at 2 per 1,000, adoption at 100%.",
        "example_cue": "Di hari sembilan puluh",
        "script": "Ukur hasil, proses, adopsi, dan keseimbangan. Ada yang memburuk, seperti keselamatan "
                  "atau biaya? Lalu standarkan, latih tiap shift, tinjau di hari tiga puluh, enam puluh, "
                  "dan sembilan puluh. Di hari sembilan puluh, kesalahan Pooja tetap dua per seribu, dan "
                  "semua pengemas memakainya. Mulai besok. Amati sepuluh siklus satu tugas sulit, bicara "
                  "dengan tiga orang, tulis satu kebutuhan.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "steps", "items": [
        {"label": "Empathize", "with": 1}, {"label": "Define", "with": 1},
        {"label": "Ideate", "with": 1}, {"label": "Prototype", "with": 2},
        {"label": "Test", "with": 2}]},
    "p02": {"type": "icons", "items": [
        {"label": "Lean tools stay", "icon": "wrench", "with": 0},
        {"label": "Right problem first", "icon": "search", "with": 1},
        {"label": "Owned by the users", "icon": "hand", "tone": "good", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Imposed method", "sub": "Gone in two weeks", "icon": "cross", "tone": "bad", "with": "example"},
            {"label": "Co-designed method", "sub": "People keep it", "icon": "check", "tone": "good", "with": "example"}]}},
    "p03": {"type": "icons", "items": [
        {"label": "Observe", "icon": "search", "with": 0},
        {"label": "Facts first", "icon": "clipboard", "with": 1},
        {"label": "Small trials", "icon": "shape", "with": 2},
        {"label": "Acceptance", "icon": "person", "tone": "good", "with": 3}]},
    "p04": {"type": "icons", "items": [
        {"label": "Automating a mess", "icon": "gear", "tone": "bad", "with": 0},
        {"label": "Symptom only", "icon": "warning", "tone": "bad", "with": 1},
        {"label": "Can't be followed", "icon": "cross", "tone": "bad", "with": 2},
        {"label": "Big spend, no test", "icon": "trash", "tone": "bad", "with": 3}]},
    "p05": {"type": "steps", "items": [
        {"label": "Empathize", "with": 0}, {"label": "Define", "with": 0},
        {"label": "Ideate", "with": 0}, {"label": "Prototype", "with": 1},
        {"label": "Test", "with": 1}],
        "then": {"type": "icons", "with": 2, "items": [
            {"label": "Desirable", "sub": "Users need it", "icon": "person", "with": 2},
            {"label": "Feasible", "sub": "We can do it", "icon": "wrench", "with": 2},
            {"label": "Viable", "sub": "Worth the cost", "icon": "scale", "tone": "good", "with": 2}]}},
    "p06": {"type": "icons", "items": [
        {"label": "Observe", "icon": "search", "with": 0},
        {"label": "Interview", "icon": "person", "with": 1},
        {"label": "Shadow", "icon": "walk", "with": 2},
        {"label": "Say · think · do · feel", "icon": "clipboard", "with": 3}]},
    "p07": {"type": "flow", "items": [
        {"label": "Walk to the rack", "icon": "walk", "tone": "bad", "with": 0},
        {"label": "Look-alike labels", "icon": "label", "tone": "bad", "with": 1},
        {"label": "Wait for the printer", "icon": "clock", "tone": "bad", "with": 2}]},
    "p08": {"type": "doc", "items": [
        {"label": "User: the packers", "icon": "person", "with": 0},
        {"label": "Need: the right label at hand", "icon": "label", "with": "example"},
        {"label": "Insight: look-alikes and walking", "icon": "search", "with": "example"},
        {"label": "Baseline: 52 s vs 45 s, 12 per 1,000", "icon": "chartUp", "with": 2}]},
    "p09": {"type": "icons", "items": [
        {"label": "Brainwriting", "icon": "clipboard", "with": 0},
        {"label": "How might we…?", "icon": "key", "with": 1},
        {"label": "SCAMPER, 8 wastes", "icon": "search", "with": 2}],
        "then": {"type": "stat", "value": 23, "icon": "key", "label": "ideas in 30 minutes",
                 "unit": "packers, quality and stores", "with": "example"}},
    "p10": {"type": "versus", "items": [
        {"label": "New printer", "sub": "Score 4.10 of 5", "icon": "cross", "tone": "bad", "with": "example"},
        {"label": "Label slots + scan check", "sub": "Score 4.15 of 5", "icon": "check", "tone": "good", "with": "example"}]},
    "p11": {"type": "ladder", "top": "CHEAPEST", "bottom": "BIGGEST", "items": [
        {"label": "Paper, cardboard, tape", "icon": "shape", "with": 0},
        {"label": "One-station pilot", "icon": "pin", "with": 1},
        {"label": "Line trial", "icon": "sequence", "with": 1}],
        "then": {"type": "stat", "value": 1, "suffix": " slot per model", "icon": "label", "label": "cardboard, taped by the packer",
                 "unit": "scanner within reach", "with": "example"}},
    "p12": {"type": "flow", "items": [
        {"label": "Hypothesis", "icon": "key", "with": 0},
        {"label": "Scope and metrics", "icon": "clipboard", "with": 1},
        {"label": "Adopt · adapt · stop", "icon": "scale", "tone": "good", "with": 2}]},
    "p13": {"type": "compare", "before": {"label": "Before", "value": 12}, "after": {"label": "Trial", "value": 2},
            "unit": "label errors per 1,000 pumps", "note": "Cycle 52 s → 44 s · 500 → 610 good pumps", "with": 2,
            "then": {"type": "stat", "value": 90, "suffix": "%", "icon": "person", "label": "adoption",
                     "unit": "18 of 20 packers", "with": "example"}},
    "p14": {"type": "flow", "items": [
        {"label": "Ask why", "icon": "person", "with": 0},
        {"label": "Mirror the layout", "icon": "shape", "with": 1},
        {"label": "Check the model mix", "icon": "search", "with": 2},
        {"label": "Then standardize", "icon": "check", "tone": "good", "with": 2}]},
    "p15": {"type": "timeline", "items": [
        {"label": "Standardize, train", "sub": "Day 0", "icon": "clipboard", "with": 1},
        {"label": "Review", "sub": "30 · 60", "icon": "search", "with": 1},
        {"label": "Errors held at 2", "sub": "90 days", "icon": "check", "tone": "good", "with": "example"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "Which is the best Design Thinking challenge statement?",
        "options": ["We need a faster label printer at packing",
                    "Packers need the right label at hand, because look-alike labels and walking cause errors",
                    "Packers must be more careful with labels"],
        "correct": 1,
        "explanation": "It names the user, the need and the insight, without choosing a solution or blaming "
                       "anyone. The others are a solution and a blame.",
        "q_script": "Cek singkat. Mana pernyataan tantangan terbaik? Ambil beberapa detik.",
        "a_script": "Yang kedua. Ia menyebut pengguna, kebutuhan, dan wawasan. Yang pertama sudah berupa "
                    "solusi, dan yang terakhir hanya menyalahkan.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "A pilot cuts cycle time, but only 6 of 10 operators use the new method. What next?",
        "options": ["Roll it out: the numbers improved",
                    "Ask the other four why, simplify, and test again",
                    "Make it mandatory and audit daily"],
        "correct": 1,
        "explanation": "Low adoption is evidence too. Find out what makes the method hard for those users, "
                       "improve it, and re-test before you standardize.",
        "q_script": "Satu lagi, sebuah skenario. Uji coba memangkas cycle time. Tapi hanya enam dari sepuluh "
                    "operator pakai metode baru. Apa langkah tim? Pikirkan.",
        "a_script": "Tanya empat lainnya kenapa, sederhanakan bagian sulit, uji lagi. Adopsi rendah juga "
                    "bukti, perlakukan seperti hasil lain.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
