"""low_cost_automation in Indonesian, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Indonesian neural female voice (id-ID-GadisNeural).

  bash tools/build_hindi.sh low_cost_automation_id --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "lc_id"
NAME = "low_cost_automation_id"
LANG = "id"
VOICE = "id-ID-GadisNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Indonesian script for the voice. Longest first.
SPOKEN = {
    "Low Cost Automation": "lou kost otomesyen",
    "Gemba": "Gemba",
    "Muda": "Muda",
    "Mura": "Mura",
    "Muri": "Muri",
    "ECRS": "e ce er es",
    "LCA": "el ce a",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Setiap grille speaker di lini Gaurav dipasang dengan palu karet. Empat ratus ketukan per "
    "jam, per operator. Pergelangan pegal, dan grille longgar berderak saat tes. Pernah "
    "mengalaminya? Di pelajaran ini, Anda belajar Low Cost Automation. Alat sederhana dan "
    "aman bisa hapus kerja berulang dan kesalahan, tanpa beli lini robot. Ikuti Gaurav, "
    "insinyur proses lini speaker Bluetooth."
)
OUTRO_SCRIPT = (
    "Jadi, ingat tiga hal. Sederhanakan dulu, jangan otomatiskan pemborosan. Pilih solusi "
    "aman paling sederhana, dengan keselamatan sebagai gerbang pertama. Buktikan manfaat "
    "nyata, lalu rawat seperti mesin lain. Tugas Anda minggu ini: cari satu gerakan berulang "
    "di lini Anda, dan tanya apakah bisa dihapus sebelum diotomatiskan. Kerja bagus, "
    "pelajaran selesai. Berikutnya, Anda belajar Muda, Mura dan Muri."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Low Cost Automation Is",
        "points": [("Simple, reliable, economical devices", "simpel, andal"),
                   ("Remove repetitive work and errors", "untuk menghapus kerja berulang"),
                   ("No full automation needed", "tanpa langsung lompat")],
        "example": "Gaurav's target: grille seating, done by hand with a rubber mallet.",
        "example_cue": "Sasaran Gaurav",
        "script": "Low Cost Automation, atau LCA, berarti memakai alat yang simpel, andal dan hemat. "
                  "Gunanya untuk menghapus kerja berulang, cegah kesalahan, dan tingkatkan keselamatan. "
                  "Semua tanpa langsung lompat ke lini otomatis penuh. Misalnya klem, pemandu, sensor, dan "
                  "silinder udara kecil. Sasaran Gaurav: pemasangan grille, masih pakai palu karet. Apa "
                  "prinsip LCA?",
    },
    {
        "key": "p02", "num": 2, "title": "The Core Philosophy",
        "points": [("Automate the need, not the complexity", "Otomatiskan kebutuhan"),
                   ("Simplify before automating", "Sederhanakan dulu"),
                   ("Keep people in the loop", "Libatkan orang"),
                   ("Measure it, maintain it", "Ukur manfaatnya")],
        "example": "A fancy robot was quoted at ₹18 lakh. Gaurav asked: what does the job really need?",
        "example_cue": "Robot ditawar",
        "script": "Beberapa prinsip memandu LCA yang baik. Otomatiskan kebutuhan, bukan kerumitan. Mulai "
                  "dari masalah dan fungsi yang diperlukan. Sederhanakan dulu sebelum otomatisasi. Libatkan "
                  "orang, agar kelainan tetap terlihat. Ukur manfaatnya, lalu rawat. Robot ditawar delapan "
                  "belas lakh rupee. Gaurav bertanya satu hal. Apa kebutuhan nyata pekerjaan ini?",
    },
    {
        "key": "p03", "num": 3, "title": "When LCA Makes Sense",
        "points": [("Frequent, repetitive motions", "diulang tiap siklus"),
                   ("Ergonomic or safety risk", "menyakiti orang"),
                   ("Steps missed or done the wrong way", "langkah terlewat"),
                   ("Bottleneck, but no case for a robot", "ada hambatan")],
        "example": "Grille seating: every cycle, wrist strain, and uneven seating. All four boxes ticked.",
        "example_cue": "Pemasangan grille memenuhi",
        "script": "LCA cocok saat gerakan diulang tiap siklus, berkali-kali per shift. Saat kerja menyakiti "
                  "orang, atau berisiko. Saat langkah terlewat, terbalik atau salah tempat. Dan saat ada "
                  "hambatan, tapi otomasi penuh tak sepadan biayanya. Juga cocok untuk volume tak pasti. "
                  "Pemasangan grille memenuhi semuanya. Tapi murah tak boleh berarti apa?",
    },
    {
        "key": "p04", "num": 4, "title": "Low Cost, Never Low Safety",
        "points": [("Safety is the first design gate", "Keselamatan gerbang desain pertama"),
                   ("Guards, stops, risk assessment", "Pelindung, tombol darurat"),
                   ("A normal sensor isn't a safety device", "sensor atau kontroler biasa")],
        "example": "Gaurav's rule: no device runs until the safety team signs the risk assessment.",
        "example_cue": "Aturan Gaurav",
        "script": "Murah tak boleh berarti kurang aman, atau rekayasa buruk. Keselamatan gerbang desain "
                  "pertama, sebelum biaya atau kecepatan. Pelindung, tombol darurat, kajian risiko dan "
                  "standar listrik tetap berlaku. Ingat, sensor atau kontroler biasa bukan otomatis alat "
                  "keselamatan. Aturan Gaurav sederhana. Alat tak jalan sebelum tim keselamatan teken "
                  "kajian risiko. Apa saja jenis LCA?",
    },
    {
        "key": "p05", "num": 5, "title": "Levels of LCA",
        "points": [("Mechanical: gravity, springs, guides", "Alat bantu mekanis"),
                   ("Pneumatic: clamps, presses, grippers", "Alat bantu pneumatik"),
                   ("Sensors and simple controls", "Sensor mendeteksi"),
                   ("Pick the lowest level that works", "Pilih tingkat terendah")],
        "example": "Manual → assisted → semi-automatic → automatic.",
        "example_cue": "Bayangkan tangga",
        "script": "Ada beberapa tingkat. Alat bantu mekanis pakai gravitasi, pegas, tuas dan pemandu, tanpa "
                  "daya. Alat bantu pneumatik pakai silinder udara kecil untuk jepit atau tekan. Sensor "
                  "mendeteksi keberadaan, posisi atau urutan, kontrol sederhana menjalankan langkah. "
                  "Bayangkan tangga, manual ke otomatis penuh. Pilih tingkat terendah yang aman. Mulai dari "
                  "mana?",
    },
    {
        "key": "p06", "num": 6, "title": "The LCA Method",
        "points": [("Observe and measure", "Amati pekerjaan nyata"),
                   ("Simplify, then define the function", "sederhanakan"),
                   ("Concept, risk review, prototype", "buat sketsa konsep"),
                   ("Validate, standardize, replicate", "validasi")],
        "example": "Gaurav's baseline: 28 s cycle, 18 loose grilles per 1,000 speakers.",
        "example_cue": "Awal Gaurav",
        "script": "Ikuti metode yang jelas. Amati pekerjaan nyata, ukur waktu, gerakan, cacat dan risiko. "
                  "Lalu sederhanakan, dan tetapkan fungsi pasti alatnya. Berikutnya, buat sketsa konsep, "
                  "kaji risiko, dan buat prototipe. Terakhir, validasi, bakukan, dan tiru di tempat yang "
                  "cocok. Awal Gaurav: siklus dua puluh delapan detik, dan delapan belas grille longgar per "
                  "seribu. Apa yang pertama?",
    },
    {
        "key": "p07", "num": 7, "title": "ECRS Before Automation",
        "points": [("Eliminate, combine, rearrange, simplify", "Hapus, gabung"),
                   ("Only then automate", "Baru otomatiskan"),
                   ("Automated waste is still waste", "pemborosan yang diotomatisasi")],
        "example": "Gaurav eliminated a separate tap-test step: the new press would confirm seating itself.",
        "example_cue": "Gaurav temukan",
        "script": "Sederhanakan dulu dengan ECRS. Hapus, gabung, atur ulang, sederhanakan. Baru otomatiskan "
                  "sisanya. Kenapa? Karena pemborosan yang diotomatisasi tetap pemborosan. Hanya lebih "
                  "cepat, mahal, dan sulit diubah. Gaurav temukan satu langkah untuk dihapus. Operator "
                  "mengetuk tiap grille lagi, hanya untuk cek. Mesin pres yang baik bisa memastikannya "
                  "sendiri. Apa yang ia lihat di Gemba?",
    },
    {
        "key": "p08", "num": 8, "title": "Gaurav's Opportunity",
        "points": [("Repeated motion every cycle", "gerakan sama"),
                   ("Uneven force, uneven seating", "tenaga tak rata"),
                   ("Wrist strain, every shift", "pegal pergelangan")],
        "example": "Loose grilles: 18 per 1,000 speakers, all found at the rattle test.",
        "example_cue": "Grille longgar",
        "script": "Di Gemba, ia lihat gerakan sama tiap siklus. Ambil palu, ketuk keliling grille, cek, "
                  "taruh palu. Tiap operator memakai tenaga tak rata, jadi hasilnya beragam. Ada grille "
                  "longgar, dan berderak saat tes. Operator mengeluh pegal pergelangan di tengah shift. "
                  "Grille longgar delapan belas per seribu speaker. Teknologi apa yang Anda pilih?",
    },
    {
        "key": "p09", "num": 9, "title": "Choose Simple Technology",
        "points": [("Match technology to the function", "Pilih berdasar fungsi"),
                   ("Fewest parts, standard parts", "Pakai komponen sesedikit"),
                   ("Easy to clean, adjust and fix", "Buat mudah")],
        "example": "Gaurav's choice: a small air cylinder, a locating nest and one presence sensor.",
        "example_cue": "Gaurav pilih",
        "script": "Pilih berdasar fungsi, bukan karena tampak canggih. Pikirkan akurasi, waktu siklus, "
                  "lingkungan, dan siapa yang merawat. Pakai komponen sesedikit mungkin, dan standar bila "
                  "bisa. Buat mudah dibersihkan, disetel dan diperbaiki. Dan statusnya jelas sekilas. "
                  "Gaurav pilih silinder udara kecil, dudukan, dan satu sensor. Bagaimana membuatnya aman?",
    },
    {
        "key": "p10", "num": 10, "title": "Design It Safe",
        "points": [("Find pinch points and stored energy", "Cari titik jepit"),
                   ("Guards and two-hand start", "Pasang pelindung"),
                   ("Safe stop, safe restart", "Setelah berhenti")],
        "example": "A two-hand start keeps both hands out of the press zone. Air pressure releases on stop.",
        "example_cue": "Pres Gaurav",
        "script": "Cari titik jepit, risiko tergencet, bagian bergerak, dan tekanan udara tersimpan. Pasang "
                  "pelindung, dan cara mulai yang menjauhkan tangan. Setelah berhenti atau udara hilang, "
                  "alat harus kembali aman, bukan jalan sendiri. Pres Gaurav pakai start dua tangan, jadi "
                  "tangan aman. Tekanan udara dilepas saat berhenti. Luluskah perlengkapan Anda?",
    },
    {
        "key": "p11", "num": 11, "title": "Gaurav's Press",
        "points": [("Nest locates the speaker", "Dudukan menempatkan"),
                   ("Sensor confirms the grille is present", "Sensor memastikan"),
                   ("Controlled force, OK or not-OK lamp", "tenaga terkendali")],
        "example": "No grille, no press. Wrong position, no press. Seated: green lamp.",
        "example_cue": "Tanpa grille",
        "script": "Ini buatannya. Dudukan menempatkan speaker sama setiap kali. Sensor memastikan grille "
                  "ada dan tepat posisinya. Lalu silinder menekan dengan tenaga terkendali, dan lampu "
                  "menunjukkan oke atau tidak. Tanpa grille, tak ada tekanan. Posisi salah, tak ada "
                  "tekanan. Terpasang benar, lampu hijau. Operator muat dan bongkar, sisanya mesin. "
                  "Seberapa cepat?",
    },
    {
        "key": "p12", "num": 12, "title": "Count the Real Gain",
        "points": [("Cycle time: 28 s down to 22 s", "Waktu siklus turun"),
                   ("Theoretical output: about 35 more an hour", "kira-kira tiga puluh lima"),
                   ("Include stops and recovery", "Hitung muat")],
        "example": "Real-world check: two short jams a shift, one minute each. The gain held.",
        "example_cue": "Gaurav ukur",
        "script": "Waktu siklus turun dari dua puluh delapan detik ke dua puluh dua. Secara teori, "
                  "kira-kira tiga puluh lima speaker lebih per jam. Tapi jangan percaya teori saja. Stasiun "
                  "cepat yang sering berhenti memperlambat lini. Hitung muat, bongkar, henti kecil, macet "
                  "dan pemulihan. Gaurav ukur produksi nyata dua minggu. Dua macet singkat per shift, "
                  "sekitar semenit. Hasilnya bertahan. Sepadankah biayanya?",
    },
    {
        "key": "p13", "num": 13, "title": "Cost and Payback",
        "points": [("Total cost of ownership", "Hitung biaya kepemilikan"),
                   ("Net benefit, validated", "Hitung hanya manfaat"),
                   ("Payback = investment ÷ monthly benefit", "Balik modal adalah")],
        "example": "₹1.2 lakh invested ÷ ₹30,000 net benefit a month = 4-month payback.",
        "example_cue": "Pres Gaurav satu",
        "script": "Hitung biaya kepemilikan total: desain, komponen, pemasangan, pelatihan, udara, suku "
                  "cadang dan perawatan. Hitung hanya manfaat yang terbukti, seperti kurang kerja ulang dan "
                  "waktu kerja bebas. Balik modal adalah investasi dibagi manfaat bersih bulanan. Pres "
                  "Gaurav satu koma dua lakh rupee. Hemat tiga puluh ribu sebulan. Balik modal empat bulan. "
                  "Cara menjaganya?",
    },
    {
        "key": "p14", "num": 14, "title": "Validate and Maintain",
        "points": [("Trial all models and shifts", "Uji di semua"),
                   ("Preventive maintenance and spares", "Beri rencana perawatan"),
                   ("Clear fault codes and recovery", "Tulis kode gangguan")],
        "example": "Loose grilles: 18 → 2 per 1,000. Wrist complaints: none in 60 days.",
        "example_cue": "Grille longgar turun",
        "script": "Uji di semua model dan shift sebelum selesai. Cek keselamatan, mutu, kecepatan, "
                  "keandalan, dan mudah pulih dari gangguan. Beri rencana perawatan, cadangan kritis, cek "
                  "sensor. Tulis kode gangguan yang jelas, agar teknisi cepat bertindak. Grille longgar "
                  "turun dari delapan belas jadi dua per seribu. Nol keluhan pergelangan dalam enam puluh "
                  "hari. Hindari kesalahan apa?",
    },
    {
        "key": "p15", "num": 15, "title": "Mistakes and Your Next Step",
        "points": [("Automating a process you don't understand", "Mengotomatiskan proses"),
                   ("Choosing technology first", "Memilih teknologi"),
                   ("Forgetting maintenance and spares", "Lupa")],
        "example": "Gaurav's press now runs on three lines, copied after checking each one fits.",
        "example_cue": "Pres Gaurav kini",
        "script": "Waspadai kesalahan umum. Mengotomatiskan proses yang tak dipahami. Memilih teknologi "
                  "sebelum menetapkan masalah. Lupa perawatan, suku cadang dan pemulihan gangguan. Klaim "
                  "hemat teoretis yang tak divalidasi. Mengabaikan kata operator. Dan tak memperbarui "
                  "standar. Pres Gaurav kini di tiga lini, ditiru setelah dicek kecocokannya. Pekerjaan "
                  "berulang mana yang Anda lihat dulu?",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Simple devices", "icon": "gear", "with": 0},
        {"label": "Less repetition, fewer errors", "icon": "check", "with": 1},
        {"label": "No full robot line", "icon": "scale", "tone": "good", "with": 2}],
        "then": {"type": "stat", "value": 400, "icon": "hand", "label": "mallet taps an hour",
                 "unit": "per operator", "with": "example"}},
    "p02": {"type": "icons", "items": [
        {"label": "Need, not complexity", "icon": "key", "with": 0},
        {"label": "Simplify first", "icon": "shape", "with": 1},
        {"label": "People in the loop", "icon": "person", "with": 2},
        {"label": "Measure, maintain", "icon": "wrench", "tone": "good", "with": 3}]},
    "p03": {"type": "icons", "items": [
        {"label": "Repetitive", "icon": "sequence", "with": 0},
        {"label": "Ergonomic risk", "icon": "warning", "with": 1},
        {"label": "Missed steps", "icon": "cross", "with": 2},
        {"label": "Bottleneck", "icon": "clock", "with": 3}]},
    "p04": {"type": "flow", "items": [
        {"label": "Safety gate first", "icon": "shield", "tone": "good", "with": 0},
        {"label": "Guards, e-stops, risk review", "icon": "lock", "with": 1},
        {"label": "Signed before it runs", "icon": "clipboard", "with": "example"}]},
    "p05": {"type": "ladder", "top": "AUTOMATIC", "bottom": "MANUAL", "items": [
        {"label": "Sensors and simple controls", "icon": "sensor", "with": 2},
        {"label": "Pneumatic assist", "icon": "gear", "with": 1},
        {"label": "Mechanical assist", "icon": "shape", "with": 0},
        {"label": "Manual", "icon": "hand", "with": 3}]},
    "p06": {"type": "steps", "items": [
        {"label": "Observe, measure", "with": 0}, {"label": "Simplify, define", "with": 1},
        {"label": "Concept, risk, prototype", "with": 2}, {"label": "Validate, standardize, copy", "with": 3}]},
    "p07": {"type": "steps", "items": [
        {"label": "Eliminate", "with": 0}, {"label": "Combine", "with": 0},
        {"label": "Rearrange", "with": 0}, {"label": "Simplify", "with": 0},
        {"label": "Then automate", "with": 1}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Re-tap every grille", "sub": "Eliminated", "icon": "cross", "tone": "bad", "with": "example"},
            {"label": "Press confirms seating", "sub": "Built in", "icon": "check", "tone": "good", "with": "example"}]}},
    "p08": {"type": "flow", "items": [
        {"label": "Same motion every cycle", "icon": "hand", "tone": "bad", "with": 0},
        {"label": "Uneven force", "icon": "scale", "tone": "bad", "with": 1},
        {"label": "Wrist strain", "icon": "warning", "tone": "bad", "with": 2}],
        "then": {"type": "stat", "value": 18, "icon": "wave", "label": "loose grilles per 1,000",
                 "unit": "found at the rattle test", "with": "example"}},
    "p09": {"type": "icons", "items": [
        {"label": "Air cylinder", "icon": "gear", "with": "example"},
        {"label": "Locating nest", "icon": "shape", "with": "example"},
        {"label": "Presence sensor", "icon": "sensor", "with": "example"}]},
    "p10": {"type": "icons", "items": [
        {"label": "Pinch points", "icon": "warning", "tone": "bad", "with": 0},
        {"label": "Two-hand start", "icon": "hand", "with": 1},
        {"label": "Air released on stop", "icon": "lock", "tone": "good", "with": 2}]},
    "p11": {"type": "flow", "items": [
        {"label": "Nest locates", "icon": "shape", "with": 0},
        {"label": "Sensor confirms", "icon": "sensor", "with": 1},
        {"label": "Controlled press", "icon": "gear", "with": 2},
        {"label": "Green: seated", "icon": "check", "tone": "good", "with": "example"}]},
    "p12": {"type": "compare", "before": {"label": "Mallet", "value": 28}, "after": {"label": "Press", "value": 22},
            "suffix": " s", "unit": "cycle time per speaker", "note": "About 35 more an hour, in theory", "with": 0},
    "p13": {"type": "bars", "label": "", "note": "Savings so far, ₹ thousand: paid back in month 4", "with": "example", "items": [
        {"label": "Month 1", "value": 30, "with": "example"},
        {"label": "Month 2", "value": 60, "with": "example"},
        {"label": "Month 3", "value": 90, "with": "example"},
        {"label": "Month 4", "value": 120, "tone": "good", "with": "example"}]},
    "p14": {"type": "compare", "before": {"label": "Mallet", "value": 18}, "after": {"label": "Press", "value": 2},
            "unit": "loose grilles per 1,000 speakers", "note": "No wrist complaints in 60 days", "with": "example"},
    "p15": {"type": "icons", "items": [
        {"label": "Automating the unknown", "icon": "cross", "tone": "bad", "with": 0},
        {"label": "Technology first", "icon": "gear", "tone": "bad", "with": 1},
        {"label": "No spares, no PM", "icon": "wrench", "tone": "bad", "with": 2},
        {"label": "Copied to 3 lines", "icon": "check", "tone": "good", "with": "example"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "Before adding any automation to a manual step, what should you do first?",
        "options": ["Buy the fastest machine available",
                    "Simplify it with ECRS, and eliminate waste",
                    "Ask operators to work faster"],
        "correct": 1,
        "explanation": "Simplify first: eliminate, combine, rearrange and simplify. Automated waste is still "
                       "waste, just faster and harder to change.",
        "q_script": "Cek cepat. Sebelum otomatisasi langkah manual, apa yang dilakukan dulu? Pikirkan.",
        "a_script": "Sederhanakan pakai ECRS, hapus pemborosan. Pemborosan otomatis tetap pemborosan, lebih "
                    "cepat, susah diubah.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "A new LCA station saves 6 seconds on paper, but jams ten times a shift. What should the "
                    "team do?",
        "options": ["Roll it out: the cycle time is better",
                    "Measure real output with the stops, and fix reliability first",
                    "Remove the sensor so it jams less"],
        "correct": 1,
        "explanation": "Theoretical cycle time isn't real capacity. Include jams and recovery, fix reliability, "
                       "and only then roll it out. Removing a sensor would weaken quality control.",
        "q_script": "Satu lagi, sebuah skenario. Stasiun baru hemat enam detik di kertas. Tapi macet sepuluh "
                    "kali per shift. Apa tindakan tim? Pikirkan.",
        "a_script": "Ukur output nyata, termasuk hentinya, dan perbaiki keandalan dulu. Teori bukan "
                    "kapasitas, dan melepas sensor hanya melemahkan mutu.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
