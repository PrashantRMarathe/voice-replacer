"""jidoka in Indonesian, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Indonesian neural female voice (id-ID-GadisNeural).

  bash tools/build_hindi.sh jidoka_id --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "jd_id"
NAME = "jidoka_id"
LANG = "id"
VOICE = "id-ID-GadisNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Indonesian script for the voice. Longest first.
SPOKEN = {
    "Sakichi Toyoda": "Sakici Toyoda",
    "Poka Yoke": "Poka Yoke",
    "Jidoka": "Jidoka",
    "Kaizen": "Kaizen",
    "Andon": "Andon",
    "PFMEA": "pe ef em e a",
    "SOP": "es o pe",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Dispenser jalan mulus semalaman. Tapi nosel-nya setengah tersumbat. Paginya, seratus "
    "empat puluh monitor pasien bersegel tipis. Pernah mengalaminya? Kini belajar Jidoka, "
    "otomasi dengan sentuhan manusia. Anda lihat cara membuat proses mengenali masalah, "
    "berhenti sendiri, dan minta bantuan, sebelum cacat menumpuk. Kita ikuti Anjali, insinyur "
    "proses di lini monitor pasien."
)
OUTRO_SCRIPT = (
    "Jadi, tiga hal untuk diingat. Tetapkan normal dulu, agar proses tahu seperti apa "
    "abnormal. Deteksi, hentikan, dan tahan di sumbernya, jangan teruskan cacat. Jadikan tiap "
    "henti pelajaran, perbaiki akar masalahnya agar tak terulang. Tugas Anda minggu ini. "
    "Pilih satu proses otomatis, dan tulis apa yang harus membuatnya berhenti. Kerja bagus! "
    "Berikutnya, Anda belajar Kaizen."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Jidoka Is",
        "points": [("Detect an abnormality", "mendeteksi kondisi abnormal"),
                   ("Stop or contain", "menghentikan atau menahan"),
                   ("Correct, then prevent", "Lalu orang memperbaikinya")],
        "example": "Anjali's dispenser seals the front bezel of every patient monitor.",
        "example_cue": "Tantangan Anjali",
        "script": "Jidoka sering disebut otomasi dengan sentuhan manusia. Artinya proses yang mendeteksi "
                  "kondisi abnormal sendiri. Ia menghentikan atau menahan kerja, agar tak ada cacat lolos. "
                  "Lalu orang memperbaikinya, dan mencegahnya terulang. Tantangan Anjali adalah dispenser "
                  "lem. Ia menyegel bezel depan tiap monitor pasien. Apa yang berubah dengan Jidoka?",
    },
    {
        "key": "p02", "num": 2, "title": "Without and With Jidoka",
        "points": [("Defects travel vs caught at source", "Tanpa Jidoka, cacat"),
                   ("Hesitation vs clear stop rules", "Orang ragu"),
                   ("Inspection vs built-in quality", "mutu bergantung")],
        "example": "Without it: 140 thin seals, found at leak test the next morning.",
        "example_cue": "Tanpanya",
        "script": "Tanpa Jidoka, cacat bisa melewati banyak stasiun sebelum terlihat. Orang ragu berhenti, "
                  "tanpa izin. Menyortir jadi rutin, dan mutu bergantung pada inspeksi akhir. Dengan "
                  "Jidoka, cacat tertangkap dekat sumbernya. Aturan berhenti jelas, dan mutu dibangun dalam "
                  "proses. Tanpanya, Anjali menemukan seratus empat puluh segel tipis keesokan paginya. "
                  "Dari mana ide ini berasal?",
    },
    {
        "key": "p03", "num": 3, "title": "Where It Came From",
        "points": [("Sakichi Toyoda's automatic loom", "Asalnya dari mesin tenun otomatis Sakichi Toyoda"),
                   ("It stopped when a thread broke", "berhenti sendiri"),
                   ("One of the two pillars of TPS", "dua pilar")],
        "example": "Just-in-Time moves material well. Jidoka makes sure it doesn't move defects well.",
        "example_cue": "Ini kaitannya",
        "script": "Asalnya dari mesin tenun otomatis Sakichi Toyoda. Hebatnya bukan kecepatan. Mesin itu "
                  "berhenti sendiri tiap benang putus, bukan menenun kain buruk. Ide itu jadi salah satu "
                  "dari dua pilar Sistem Produksi Toyota. Ini kaitannya. Just-in-time memindahkan material "
                  "dengan efisien. Jidoka memastikan Anda tak memindahkan cacat dengan efisien. Orangnya "
                  "berkurang?",
    },
    {
        "key": "p04", "num": 4, "title": "People Still Matter",
        "points": [("Machines watch, people think", "Mesin yang mengawasi"),
                   ("One person can run several machines", "satu orang bisa"),
                   ("Judgment, repair, improvement", "untuk menilai")],
        "example": "Anjali's operator used to stare at the bead all shift. Now she runs two stations.",
        "example_cue": "Operator Anjali",
        "script": "Tidak. Jidoka tidak menghapus orang. Mesin yang mengawasi, orang yang berpikir. Karena "
                  "mesin memberi sinyal saat butuh bantuan, satu orang bisa menjaga beberapa mesin. "
                  "Waktunya untuk menilai, perbaikan, standar, dan peningkatan. Operator Anjali dulu "
                  "menatap jalur lem sepanjang shift. Kini ia pegang dua stasiun, dan memecahkan masalah. "
                  "Bagaimana siklusnya?",
    },
    {
        "key": "p05", "num": 5, "title": "Step 1: Detect",
        "points": [("Define normal first", "menetapkan normal"),
                   ("Then sense the deviation", "Anda deteksi saat"),
                   ("Sensors, checks, tests, monitors", "Sensor, kamera")],
        "example": "Normal bead: 2.0 to 2.4 mm wide, no gaps.",
        "example_cue": "Bagi Anjali",
        "script": "Siklusnya empat langkah. Deteksi, berhenti, perbaiki, dan cegah. Deteksi butuh satu hal "
                  "dulu. Anda harus menetapkan normal. Anda tak bisa mengenali abnormal sebelum tahu yang "
                  "baik. Lalu Anda deteksi saat proses menyimpang. Sensor, kamera, uji, monitor torsi, dan "
                  "cek operator bisa. Bagi Anjali, normal adalah jalur lem dua hingga dua koma empat "
                  "milimeter, tanpa celah. Lalu apa?",
    },
    {
        "key": "p06", "num": 6, "title": "Steps 2 to 4: Stop, Correct, Prevent",
        "points": [("Stop or contain to match the risk", "Hentikan atau tahan"),
                   ("Correct: restore the standard", "Perbaiki berarti"),
                   ("Prevent: remove the root cause", "Cegah berarti")],
        "example": "Correcting isn't the same as preventing. A cleaned nozzle can block again.",
        "example_cue": "Ingat ini",
        "script": "Hentikan atau tahan, sesuai risikonya. Bisa mesin berhenti, stasiun dikunci, unit "
                  "ditahan, atau transaksi diblokir. Perbaiki berarti memulihkan standar yang disetujui, "
                  "dan menemukan produk terdampak. Cegah berarti menghapus akar masalah, dan memperbarui "
                  "standar. Ingat ini. Memperbaiki bukan mencegah. Nosel yang dibersihkan bisa tersumbat "
                  "lagi besok. Jadi apa bedanya dengan otomasi?",
    },
    {
        "key": "p07", "num": 7, "title": "Jidoka vs Plain Automation",
        "points": [("Automation does the work", "Otomasi biasa"),
                   ("Jidoka also judges the work", "Jidoka menambah"),
                   ("Fast machines make fast defects", "Mesin cepat")],
        "example": "Anjali's dispenser: fully automatic, but blind. It kept dispensing all night.",
        "example_cue": "Dispenser Anjali",
        "script": "Otomasi biasa mengerjakan pekerjaan. Jidoka menambah penilaian atasnya. Mesin biasa "
                  "terus jalan, kecuali macet secara fisik. Mesin Jidoka berhenti saat melihat abnormal "
                  "yang ditetapkan, dan memanggil orang. Dan ini bahayanya. Mesin cepat membuat cacat "
                  "dengan cepat. Dispenser Anjali otomatis penuh, tapi buta. Ia mengeluarkan lem tipis "
                  "semalaman. Prinsip apa pemandunya?",
    },
    {
        "key": "p08", "num": 8, "title": "Core Principles",
        "points": [("No defect forward", "Tak ada cacat diteruskan"),
                   ("No abnormality hidden", "Tak ada abnormal disembunyikan"),
                   ("No repeat accepted without action", "Tak ada masalah berulang")],
        "example": "Three questions: what's normal? How do we detect a deviation? What happens next?",
        "example_cue": "Ajukan tiga pertanyaan",
        "script": "Ingat tiga aturan singkat. Tak ada cacat diteruskan. Tak ada abnormal disembunyikan. Tak "
                  "ada masalah berulang dibiarkan tanpa tindakan. Padukan deteksi mesin dan penilaian "
                  "manusia. Jangan menyalakan ulang tanpa belajar. Tiap berhenti harus membuat proses lebih "
                  "kuat. Ajukan tiga pertanyaan. Apa normalnya? Bagaimana mendeteksi penyimpangan? Apa "
                  "tepatnya yang terjadi setelahnya? Bisakah Anda menjawabnya?",
    },
    {
        "key": "p09", "num": 9, "title": "Andon",
        "points": [("Green: normal", "Hijau berarti"),
                   ("Yellow: help needed", "Kuning berarti"),
                   ("Red: stop, contain, escalate", "Merah berarti")],
        "example": "Anjali's rule: the team leader answers a yellow within two minutes.",
        "example_cue": "Di lini Anjali",
        "script": "Andon membuat masalah terlihat, lewat lampu, bunyi, atau layar. Hijau berarti normal, "
                  "terus bekerja sesuai standar. Kuning berarti butuh bantuan, pemimpin datang. Merah "
                  "berarti abnormal kritis. Berhenti aman, tahan, dan eskalasi. Lalu cari unit baik "
                  "terakhir. Di lini Anjali, ketua tim menjawab tiap kuning dalam dua menit. Secepat apa "
                  "bantuan tiba di lini Anda?",
    },
    {
        "key": "p10", "num": 10, "title": "An Andon Culture",
        "points": [("A call is useful information", "Panggilan Andon yang sungguhan"),
                   ("Never punish a stop", "Jangan hukum"),
                   ("Calls may rise at first", "panggilan sering naik")],
        "example": "Andon calls doubled in month one, then halved by month three.",
        "example_cue": "Di lini Anjali",
        "script": "Andon berhasil jika orang percaya. Panggilan Andon yang sungguhan itu informasi, bukan "
                  "gangguan. Jangan hukum yang berhenti, atau masalah disembunyikan demi output. Siap "
                  "kaget. Saat masalah terlihat, panggilan sering naik dulu. Di lini Anjali, panggilan "
                  "Andon berlipat dua di bulan pertama. Bulan ketiga, turun separuh, penyebab diperbaiki. "
                  "Tim Anda akan memanggil?",
    },
    {
        "key": "p11", "num": 11, "title": "Strongest Controls First",
        "points": [("Eliminate, or prevent by design", "Pertama, hilangkan"),
                   ("Detect and stop immediately", "Berikutnya, deteksi"),
                   ("Warnings and inspection last", "Peringatan setelah")],
        "example": "Good poka yoke: simple, close to the source, hard to bypass, easy to challenge-test.",
        "example_cue": "Poka Yoke yang baik",
        "script": "Pakai kontrol terkuat yang bisa. Pertama, hilangkan peluang kesalahan, atau cegah lewat "
                  "desain. Berikutnya, deteksi kesalahan dan langsung berhenti. Peringatan setelah itu, "
                  "inspeksi hilir hanya pertahanan tambahan. Poka Yoke yang baik itu sederhana, dekat "
                  "sumber, dan sulit diakali. Dan mudah diuji tiap shift. Jadi apa yang dibuat Anjali?",
    },
    {
        "key": "p12", "num": 12, "title": "Anjali's Jidoka Station",
        "points": [("A sensor measures every bead", "mengukur tiap jalur lem"),
                   ("Out of limits: dispenser stops", "dispenser berhenti"),
                   ("Andon, and hold to the last good unit", "Andon memanggil")],
        "example": "First real stop: one monitor affected, not 140.",
        "example_cue": "Henti nyata pertamanya",
        "script": "Ia pasang sensor visual yang mengukur tiap jalur lem, tepat setelah dikeluarkan. Jika "
                  "lebar di luar batas, dispenser berhenti, unit ditahan. Andon memanggil ketua tim. Semua "
                  "sejak unit baik terakhir dicek. Henti nyata pertamanya dua minggu kemudian. Satu monitor "
                  "terdampak, bukan seratus empat puluh. Tapi kenapa nosel tersumbat?",
    },
    {
        "key": "p13", "num": 13, "title": "Root Cause After the Stop",
        "points": [("Stopping reveals; analysis improves", "Berhenti mengungkap"),
                   ("Ask why, with evidence", "Kenapa nosel"),
                   ("Fix it, then standardize", "Maka ia menambah")],
        "example": "Adhesive cured in the nozzle during breaks. No purge step in the standard.",
        "example_cue": "Lem mengeras",
        "script": "Berhenti mengungkap masalah. Analisis akar masalah mengubahnya jadi perbaikan. Kenapa "
                  "nosel tersumbat? Lem mengeras di dalamnya saat jeda. Kenapa? Tak ada purge setelah jeda. "
                  "Kenapa? Standar tak mencakup jeda. Maka ia menambah purge otomatis setelah jeda, dan "
                  "monitor tekanan. PFMEA dan SOP juga diperbarui. Bagaimana mengukur keberhasilan?",
    },
    {
        "key": "p14", "num": 14, "title": "Measure the Right Things",
        "points": [("First pass yield and escapes", "Pantau first pass yield"),
                   ("waktu respons Andon", "waktu respons Andon"),
                   ("Repeat abnormalities", "abnormal berulang")],
        "example": "First pass yield: 97.5% → 99.0%. Escapes: zero in 90 days.",
        "example_cue": "Hasil Anjali",
        "script": "Ukur respons dan kekambuhan, bukan sekadar jumlah henti. Pantau first pass yield, dan "
                  "cacat lolos ke pelanggan. Lacak waktu respons Andon, dari panggilan sampai bantuan tiba. "
                  "Pantau abnormal berulang, harus turun. Hasil Anjali jelas. First pass yield naik satu "
                  "setengah poin, jadi sembilan puluh sembilan persen. Nol segel lolos dalam sembilan puluh "
                  "hari. Siapa penggeraknya?",
    },
    {
        "key": "p15", "num": 15, "title": "Roles and Your Roadmap",
        "points": [("Operators detect, call and stop", "Operator mendeteksi"),
                   ("Leaders respond and restore", "Pemimpin merespons"),
                   ("A 30-60-90 day rollout", "Terapkan dalam")],
        "example": "Days 0–30: define abnormal. 31–60: detect and train. 61–90: fix top repeats.",
        "example_cue": "Di tiga puluh hari pertama",
        "script": "Semua berperan. Operator mendeteksi, memanggil, berhenti, beri fakta. Pemimpin merespons "
                  "cepat, pulihkan standar. Perawatan menjaga sensor dan interlock, manajemen menjaga hak "
                  "berhenti. Terapkan dalam sembilan puluh hari. Di tiga puluh hari pertama, tetapkan "
                  "abnormal, pilih pilot. Lalu bangun deteksi, latih, dan atasi penyebab berulang utama. "
                  "Mulai di mana?",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "flow", "items": [
        {"label": "Detect", "icon": "sensor", "with": 0},
        {"label": "Stop", "icon": "lock", "with": 1},
        {"label": "Correct", "icon": "wrench", "with": 2},
        {"label": "Prevent", "icon": "shield", "tone": "good", "with": 2}]},
    "p02": {"type": "versus", "items": [
        {"label": "Without Jidoka", "sub": "Defects travel, found later", "icon": "cross", "tone": "bad", "with": 0},
        {"label": "With Jidoka", "sub": "Caught at the source", "icon": "check", "tone": "good", "with": 2}],
        "then": {"type": "stat", "value": 140, "icon": "warning", "label": "thin seals by morning",
                 "unit": "found at leak test", "with": "example"}},
    "p03": {"type": "timeline", "items": [
        {"label": "Loom stops on a broken thread", "sub": "Early 1900s", "icon": "gear", "with": 0},
        {"label": "Pillar of TPS", "sub": "TPS", "icon": "stack", "with": 2},
        {"label": "No defects moved on", "sub": "Today", "icon": "shield", "tone": "good", "with": "example"}]},
    "p04": {"type": "versus", "items": [
        {"label": "Watching one machine", "sub": "All shift", "icon": "search", "tone": "bad", "with": 0},
        {"label": "Running two stations", "sub": "And solving problems", "icon": "person", "tone": "good", "with": "example"}]},
    "p05": {"type": "icons", "items": [
        {"label": "Define normal", "icon": "clipboard", "with": 0},
        {"label": "Sense the drift", "icon": "sensor", "with": 1},
        {"label": "Tests, monitors", "icon": "test", "with": 2}],
        "then": {"type": "stat", "value": 2.0, "decimals": 1, "suffix": "–2.4 mm", "icon": "pin", "label": "normal bead width",
                 "unit": "no gaps", "with": "example"}},
    "p06": {"type": "steps", "items": [
        {"label": "Stop or contain", "with": 0},
        {"label": "Correct", "with": 1},
        {"label": "Prevent", "with": 2}]},
    "p07": {"type": "versus", "items": [
        {"label": "Plain automation", "sub": "Kept dispensing all night", "icon": "gear", "tone": "bad", "with": 0},
        {"label": "Jidoka", "sub": "Stops and calls", "icon": "sensor", "tone": "good", "with": 1}]},
    "p08": {"type": "icons", "items": [
        {"label": "No defect forward", "icon": "lock", "with": 0},
        {"label": "No abnormality hidden", "icon": "search", "with": 1},
        {"label": "No repeat without action", "icon": "key", "tone": "good", "with": 2}]},
    "p09": {"type": "icons", "items": [
        {"label": "Green: normal", "sub": "Keep to standard", "icon": "check", "tone": "good", "with": 0},
        {"label": "Yellow: help", "sub": "Leader comes fast", "icon": "person", "with": 1},
        {"label": "Red: stop", "sub": "Contain, escalate", "icon": "warning", "tone": "bad", "with": 2}]},
    "p10": {"type": "bars", "label": "", "note": "Andon calls per week", "with": 2, "items": [
        {"label": "Before", "value": 10, "with": 2},
        {"label": "Month 1", "value": 20, "with": "example"},
        {"label": "Month 3", "value": 10, "tone": "good", "with": "example"}]},
    "p11": {"type": "ladder", "top": "STRONGEST", "bottom": "WEAKEST", "items": [
        {"label": "Eliminate or prevent", "icon": "shape", "with": 0},
        {"label": "Detect and stop", "icon": "sensor", "with": 1},
        {"label": "Warn", "icon": "warning", "with": 2},
        {"label": "Inspect later", "icon": "search", "with": 2}]},
    "p12": {"type": "flow", "items": [
        {"label": "Sensor checks every bead", "icon": "sensor", "with": 0},
        {"label": "Dispenser stops", "icon": "lock", "with": 1},
        {"label": "Andon, hold to last good", "icon": "warning", "with": 2}],
        "then": {"type": "compare", "before": {"label": "Before", "value": 140}, "after": {"label": "With Jidoka", "value": 1},
                 "unit": "monitors affected per nozzle problem", "with": "example"}},
    "p13": {"type": "steps", "items": [
        {"label": "Nozzle blocked", "with": 1},
        {"label": "Adhesive cured in breaks", "with": "example"},
        {"label": "No purge step", "with": "example"},
        {"label": "Auto-purge + pressure monitor", "with": 2}]},
    "p14": {"type": "compare", "before": {"label": "Before", "value": 97.5}, "after": {"label": "After", "value": 99.0},
            "decimals": 1, "suffix": "%", "unit": "first pass yield", "note": "Zero escapes in 90 days", "with": "example"},
    "p15": {"type": "timeline", "items": [
        {"label": "Define abnormal, pilot", "sub": "Days 0–30", "icon": "clipboard", "with": 2},
        {"label": "Detect, train", "sub": "31–60", "icon": "sensor", "with": 2},
        {"label": "Fix top repeats", "sub": "61–90", "icon": "check", "tone": "good", "with": 2}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "What makes Jidoka different from ordinary automation?",
        "options": ["It runs faster",
                    "It detects a defined abnormality, stops, and calls a person",
                    "It needs no people at all"],
        "correct": 1,
        "explanation": "Automation does the work; Jidoka also judges it. It stops on a defined abnormality and "
                       "signals for human help, so defects don't multiply.",
        "q_script": "Cek cepat. Apa yang membedakan Jidoka dari otomasi biasa? Pikirkan sejenak.",
        "a_script": "Yang kedua. Mendeteksi abnormal yang ditetapkan, berhenti sendiri, dan memanggil orang. "
                    "Cacat tak berlipat.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "An operator sees an abnormal seal, but the line is behind target. What should she do?",
        "options": ["Keep going and report it at the end of the shift",
                    "Call Andon and hold the unit, as the stop rules say",
                    "Fix it quietly herself and carry on"],
        "correct": 1,
        "explanation": "No defect forward, no abnormality hidden. Calling Andon and holding the unit protects "
                       "the customer, even when output is behind.",
        "q_script": "Satu lagi, skenario. Operator melihat segel abnormal, tapi lini tertinggal dari target. "
                    "Apa yang harus ia lakukan? Pikirkan.",
        "a_script": "Panggil Andon, tahan unit, sesuai aturan. Tak ada cacat diteruskan, tak ada abnormal "
                    "disembunyikan, meski output tertinggal.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
