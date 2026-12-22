"""takt_time in Indonesian, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Indonesian neural female voice (id-ID-GadisNeural).

  bash tools/build_hindi.sh takt_time_id --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "tt_id"
NAME = "takt_time_id"
LANG = "id"
VOICE = "id-ID-GadisNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Indonesian script for the voice. Longest first.
SPOKEN = {
    "Uniform Production": "yuniform prodaksyen",
    "Yamazumi": "Yamazumi",
    "Heijunka": "Heijunka",
    "Kanban": "Kanban",
    "SMED": "esmed",
    "TAKT": "takt",
    "UPPH": "u pe pe ha",
    "UPH": "u pe ha",
    "WIP": "we i pe",
    "SOP": "es o pe",
    "A": "a",
    "B": "be",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Tiap mesin di lini kamera Rohan tampak sibuk. Stasiun hulu berpacu. Tapi kiriman selalu "
    "ketinggalan truk. Kok lini sibuk masih telat? Kini Anda belajar TAKT time, irama dari "
    "pelanggan. Anda lihat cara tepat menghitungnya, lalu memakainya untuk menyeimbangkan, "
    "mengatur orang, dan menjalankan lini. Kita ikuti Rohan, insinyur perencana pabrik "
    "kamera."
)
OUTRO_SCRIPT = (
    "Jadi, ingat tiga hal. TAKT adalah waktu tersedia bersih dibagi permintaan pelanggan. Itu "
    "laju yang Anda butuhkan, bukan waktu nyata stasiun. Dan rencanakan kerugian nyata, "
    "seperti downtime dan yield, bukan kecepatan teoretis. Tugas Anda minggu ini: hitung TAKT "
    "satu lini Anda, bandingkan dengan stasiun paling lambat. Kerja bagus, pelajaran selesai. "
    "Selanjutnya, Uniform Production."
)

# One story thread: Rohan's network-camera plant. 7,200 good cameras/day, 1,200 net
# minutes/day over three shifts -> TAKT 10 s; final test 18 s per unit is the constraint.
# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What TAKT Time Is",
        "points": [("Takt: German for beat, or rhythm", "TAKT berasal dari"),
                   ("The pace that meets customer demand", "Itu laju"),
                   ("TAKT = net available time ÷ demand", "Bagi waktu tersedia")],
        "example": "420 net minutes ÷ 840 cameras = one camera every 30 seconds.",
        "example_cue": "Misal satu shift punya",
        "script": "Intinya begini. TAKT berasal dari kata Jerman untuk ketukan, atau irama. Itu laju "
                  "penyelesaian unit agar permintaan pelanggan terpenuhi. Rumusnya mudah. Bagi waktu "
                  "tersedia bersih dengan permintaan. Misal satu shift punya empat ratus dua puluh menit. "
                  "Pelanggan butuh delapan ratus empat puluh kamera. Satu kamera tiap tiga puluh detik. Apa "
                  "itu waktu kerja nyata operator? Bukan.",
    },
    {
        "key": "p02", "num": 2, "title": "Why TAKT Matters",
        "points": [("Links your customer to the shop floor", "TAKT menghubungkan pelanggan"),
                   ("No shared pace → overproduction, WIP", "Tanpa laju bersama"),
                   ("Plan staffing, balance work, pace materials", "TAKT membantu merencanakan")],
        "example": "Rohan's assembly built 1,000 cameras ahead of test. Utilization looked great; the trucks "
                   "still left late.",
        "example_cue": "Perakitannya membuat",
        "script": "TAKT menghubungkan pelanggan dengan lantai pabrik. Tanpa laju bersama, stasiun awal "
                  "produksi berlebih, WIP menumpuk. Kekurangan tersembunyi, pengiriman kacau. Itu yang "
                  "dialami Rohan. Perakitannya membuat seribu kamera mendahului tes. Utilisasi tampak "
                  "bagus. Tapi truk tetap telat. TAKT membantu merencanakan tenaga, menyeimbangkan kerja, "
                  "dan memacu material. Tapi dulu, perlu angka tepat. Mulai dari mana?",
    },
    {
        "key": "p03", "num": 3, "title": "Net Available Time",
        "points": [("Start with shift length", "Ambil panjang shift"),
                   ("Subtract planned breaks, meetings, cleaning", "Lalu kurangi"),
                   ("Don't subtract random downtime here", "jangan kurangi downtime acak"),
                   ("Write down your assumptions", "catat asumsi Anda")],
        "example": "480 min shift − breaks − a short meeting = 420 net minutes.",
        "example_cue": "Shift delapan jam",
        "script": "Mulailah dari waktu tersedia bersih. Ambil panjang shift Anda. Lalu kurangi istirahat, "
                  "rapat, dan pembersihan terencana. Shift delapan jam adalah empat ratus delapan puluh "
                  "menit. Kurangi istirahat dan rapat singkat, jadi empat ratus dua puluh. Tapi jangan "
                  "kurangi downtime acak di sini. Itu kerugian yang ditangani saat cek kapasitas. "
                  "Konsisten, dan catat asumsi Anda. Lalu separuh rumus lainnya?",
    },
    {
        "key": "p04", "num": 4, "title": "Customer Demand",
        "points": [("Demand and time: same period", "Permintaan dan waktu harus"),
                   ("Good units needed, not units started", "Pakai unit baik"),
                   ("Mixed models: check each one", "Di lini multi-model"),
                   ("Recalculate when demand or shifts change", "hitung ulang tiap kali")],
        "example": "Daily demand with one shift's time = nonsense.",
        "example_cue": "Mencampur permintaan harian",
        "script": "Permintaan dan waktu harus satu periode. Permintaan harian, pakai waktu bersih harian. "
                  "Mencampur permintaan harian dan waktu satu shift itu kacau. Pakai unit baik yang diminta "
                  "pelanggan, bukan unit yang dimulai. Di lini multi-model, TAKT total hanya panduan. Tiap "
                  "model tetap perlu cek kapasitas sendiri. Dan hitung ulang tiap kali permintaan atau "
                  "shift berubah. Apa beda TAKT dan cycle time?",
    },
    {
        "key": "p05", "num": 5, "title": "TAKT vs Cycle vs Lead Time",
        "points": [("TAKT: the pace you need", "TAKT adalah laju yang Anda butuhkan"),
                   ("Cycle time: what a station takes", "Cycle time adalah"),
                   ("Lead time: the whole journey", "Lead time adalah"),
                   ("Cycle > TAKT = can't keep up", "Jika cycle time")],
        "example": "One of Rohan's lines: final test 38 s vs TAKT 30 s. It needed improvement, or a second "
                   "tester.",
        "example_cue": "Di salah satu lini Rohan",
        "script": "Kekeliruan paling umum. TAKT adalah laju yang Anda butuhkan. Cycle time adalah waktu "
                  "nyata stasiun, diukur di lantai. Lead time adalah seluruh perjalanan, termasuk tunggu "
                  "dan pindah. Jika cycle time melebihi TAKT, stasiun tertinggal. Di salah satu lini Rohan, "
                  "tes akhir butuh tiga puluh delapan detik, dengan TAKT tiga puluh. Perlu perbaikan, atau "
                  "penguji kedua. Selalu tentukan titik awal dan akhir dulu.",
    },
    {
        "key": "p06", "num": 6, "title": "Pitch, UPH and UPPH",
        "points": [("UPH: the hourly rate you need", "Unit per jam"),
                   ("Pitch: time to fill one pack", "Pitch adalah"),
                   ("UPPH: good output per person-hour", "UPPH mengukur"),
                   ("Theory isn't output", "teori bukan output")],
        "example": "TAKT 24 s → 150 units an hour. Pack of 20 → a pitch of 8 minutes.",
        "example_cue": "Dengan TAKT dua puluh",
        "script": "TAKT terkait angka berguna lain. Unit per jam, atau UPH, laju per jam yang perlu. Pitch "
                  "adalah waktu mengisi satu kemasan standar. Dengan TAKT dua puluh empat detik, perlu "
                  "seratus lima puluh unit sejam. Kemasan isi dua puluh, pitch delapan menit. UPPH mengukur "
                  "output baik per jam orang. Ingat, teori bukan output. Throughput nyata tergantung uptime "
                  "dan yield. Bagaimana menyeimbangkan kerja?",
    },
    {
        "key": "p07", "num": 7, "title": "Balancing with Yamazumi",
        "points": [("Time each work element", "Pecah tiap tugas"),
                   ("Stack each operator's work as a bar", "Susun kerja tiap operator"),
                   ("Draw the TAKT line across", "Lalu tarik garis TAKT"),
                   ("Move or redesign within safety & skill", "Jadi pindahkan atau desain ulang")],
        "example": "TAKT 40 s: Operator A has 52 s of work, Operator B only 25 s.",
        "example_cue": "Di salah satu sel Rohan",
        "script": "Grafik Yamazumi. Pecah tiap tugas jadi elemen kerja berulang, lalu ukur waktunya. Susun "
                  "kerja tiap operator jadi batang. Lalu tarik garis TAKT. Batang di atas garis kelebihan "
                  "beban. Di salah satu sel Rohan, TAKT empat puluh detik. Operator A lima puluh dua detik, "
                  "Operator B hanya dua puluh lima. Jadi pindahkan atau desain ulang tugas, dalam batas "
                  "aman dan keahlian. Perlu berapa orang?",
    },
    {
        "key": "p08", "num": 8, "title": "Minimum Operators",
        "points": [("Work content ÷ TAKT, round up", "Bagi total kerja manual"),
                   ("A starting point only", "anggap itu titik awal"),
                   ("Use a stable time study", "Pakai studi waktu yang stabil")],
        "example": "310 s of work ÷ 40 s TAKT = 7.75 → at least 8 operators.",
        "example_cue": "Sel Rohan punya",
        "script": "Perkiraan cepat. Bagi total kerja manual dengan TAKT, lalu bulatkan ke atas. Sel Rohan "
                  "punya kerja tiga ratus sepuluh detik per kamera. TAKT empat puluh, jadi tujuh koma tujuh "
                  "lima. Perlu minimal delapan operator. Tapi anggap itu titik awal. Jalan kaki, isi ulang, "
                  "cek kualitas, dan keahlian juga penting. Pakai studi waktu yang stabil, bukan satu "
                  "siklus terbaik. Apa yang membatasi output?",
    },
    {
        "key": "p09", "num": 9, "title": "Bottlenecks & Parallel Stations",
        "points": [("The bottleneck limits good output", "Itu langkah yang membatasi"),
                   ("Capacity = 3,600 ÷ cycle time", "Kapasitas per jam satu stasiun"),
                   ("Apply uptime and first pass yield", "Terapkan uptime"),
                   ("Evidence before buying a machine", "Cek buktinya")],
        "example": "Two testers at 50 s = 144 attempts an hour → about 127 good units after uptime and "
                   "yield.",
        "example_cue": "Dua penguji masing-masing lima puluh",
        "script": "Bottleneck. Itu langkah yang membatasi output baik. Kapasitas per jam satu stasiun ialah "
                  "tiga ribu enam ratus detik dibagi cycle time-nya. Dua penguji masing-masing lima puluh "
                  "detik memberi seratus empat puluh empat percobaan sejam. Tapi penguji berhenti, sebagian "
                  "unit gagal. Terapkan uptime dan first pass yield, jadi sekitar seratus dua puluh tujuh "
                  "unit baik. Cek buktinya sebelum beli mesin lagi. Lalu multi-model?",
    },
    {
        "key": "p10", "num": 10, "title": "Mixed Models & Heijunka",
        "points": [("One TAKT doesn't fit every model", "Satu TAKT"),
                   ("Check each model's station times", "Jadi cek waktu stasiun"),
                   ("Heijunka: level volume and mix", "Pakai Heijunka"),
                   ("SMED: cut changeover losses", "pakai SMED")],
        "example": "60% Model A, 40% Model B with a longer test: schedule all the Bs together and test "
                   "drowns.",
        "example_cue": "Misal enam puluh persen",
        "script": "Satu TAKT tak menjamin tiap model muat. Misal enam puluh persen permintaan Rohan Model "
                  "A, empat puluh persen Model B. Model B butuh tes lebih lama. Jika semua B dijadwal "
                  "bersama, tes kewalahan, meski rata-rata tampak baik. Jadi cek waktu stasiun tiap model. "
                  "Pakai Heijunka untuk meratakan volume dan campuran. Dan pakai SMED untuk pangkas "
                  "kerugian changeover. Lalu material?",
    },
    {
        "key": "p11", "num": 11, "title": "Material Flow & Kanban",
        "points": [("TAKT sets the material rhythm", "TAKT juga menentukan"),
                   ("Kanban: lead time, container size", "Jumlah Kanban"),
                   ("WIP limits between processes", "Tetapkan batas WIP"),
                   ("Don't release work just to stay busy", "Jangan rilis perintah kerja baru")],
        "example": "TAKT 30 s, tote of 40 → lasts 20 minutes; replenishment must beat that.",
        "example_cue": "Dengan TAKT tiga puluh detik",
        "script": "TAKT juga menentukan irama material. Dengan TAKT tiga puluh detik, wadah empat puluh "
                  "part bertahan dua puluh menit. Isi ulang harus tiba sebelum habis, dengan cadangan "
                  "variasi. Jumlah Kanban juga tergantung lead time dan ukuran wadah. Tetapkan batas WIP "
                  "antar proses. Ini aturan keras. Jangan rilis perintah kerja baru cuma agar tiap stasiun "
                  "sibuk. Bagaimana menjalankan hari?",
    },
    {
        "key": "p12", "num": 12, "title": "Hourly Plan vs Actual",
        "points": [("Planned = net seconds ÷ TAKT", "Unit rencana sama dengan"),
                   ("Compare actual with plan", "Misal Anda buat"),
                   ("Record why: downtime, rejects, material", "Sekarang catat sebabnya"),
                   ("Don't blame operator speed", "Jangan salahkan tiap kekurangan")],
        "example": "TAKT 30 s → 120 planned an hour. Made 108 = 90%, a gap of 12.",
        "example_cue": "Dengan TAKT tiga puluh detik",
        "script": "Pakai papan rencana-aktual per jam. Unit rencana sama dengan detik bersih per jam dibagi "
                  "TAKT. Dengan TAKT tiga puluh detik, rencana seratus dua puluh kamera baik. Misal Anda "
                  "buat seratus delapan. Sembilan puluh persen, gap dua belas. Sekarang catat sebabnya. "
                  "Downtime, reject, material, tenaga. Jangan salahkan tiap kekurangan pada laju operator. "
                  "Siap ke kasus Rohan?",
    },
    {
        "key": "p13", "num": 13, "title": "Case Study: Camera Plant",
        "points": [("7,200 good cameras a day, 1,200 net min", "Pabrik Rohan harus mengirim"),
                   ("TAKT = 10 seconds", "Jadi TAKT sepuluh detik"),
                   ("Test takes 18 s — the constraint", "Tapi tes butuh"),
                   ("Two testers ≈ 353 good/hour vs 360", "Dua penguji memberi")],
        "example": "2 testers = 400 attempts/hour on paper → ≈ 353 good with real uptime and yield. Target: "
                   "360.",
        "example_cue": "Dengan uptime dan yield nyata",
        "script": "Pabrik Rohan harus mengirim tujuh ribu dua ratus kamera baik sehari. Ada seribu dua "
                  "ratus menit bersih, tiga shift. Jadi TAKT sepuluh detik. Lensa dan perakitan lebih "
                  "cepat. Tapi tes butuh delapan belas detik. Dua penguji memberi empat ratus percobaan "
                  "sejam di atas kertas. Dengan uptime dan yield nyata, sekitar tiga ratus lima puluh tiga "
                  "unit baik. Target tiga ratus enam puluh. Apa langkah Anda?",
    },
    {
        "key": "p14", "num": 14, "title": "Common Mistakes",
        "points": [("DO use approved demand & net time", "Pakai permintaan resmi"),
                   ("DO update TAKT when things change", "Perbarui TAKT"),
                   ("DON'T confuse it with cycle time", "Jangan samakan"),
                   ("DON'T skip tests, steps or breaks", "jangan kejar kecepatan dengan lewati tes, langkah SOP")],
        "example": "Rohan improved tester uptime and trimmed the test cycle before buying a third tester.",
        "example_cue": "Rohan menaikkan uptime penguji",
        "script": "Rohan menaikkan uptime penguji, memangkas siklus tes, sebelum beli yang ketiga. Awas "
                  "kesalahan umum. Pakai permintaan resmi dan waktu bersih benar. Perbarui TAKT saat "
                  "permintaan atau shift berubah. Jangan samakan dengan cycle time, atau pakai jam shift "
                  "kotor. Dan jangan kejar kecepatan dengan lewati tes, langkah SOP, atau istirahat. Bisa "
                  "pemimpin Anda jelaskan angka TAKT di papan?",
    },
    {
        "key": "p15", "num": 15, "title": "90-Day Roadmap",
        "points": [("Days 1–30: demand, net time, cycle times", "Dalam tiga puluh hari pertama"),
                   ("Days 31–60: Yamazumi, hourly boards", "Dalam tiga puluh berikutnya"),
                   ("Days 61–90: verify output & yield, scale", "Dalam tiga puluh terakhir"),
                   ("Aim: reliable good output", "Ingat tujuannya")],
        "example": "Reliable good output at the customer's pace — not keeping every station busy.",
        "example_cue": "Output baik yang andal",
        "script": "Mulai di satu lini contoh. Dalam tiga puluh hari pertama, kumpulkan permintaan, waktu "
                  "bersih, cycle time nyata, petakan keseimbangan kini. Dalam tiga puluh berikutnya, uji "
                  "Yamazumi, kerja standar, papan per jam. Atasi bottleneck. Dalam tiga puluh terakhir, cek "
                  "output dan yield, latih cadangan, perluas. Ingat tujuannya. Output baik yang andal, "
                  "sesuai laju pelanggan. Bukan menyibukkan stasiun.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Takt = beat", "icon": "wave", "with": 0}, {"label": "The pace demand sets", "icon": "clock", "with": 1},
        {"label": "Net time ÷ demand", "icon": "count", "with": 2}],
        "then": {"type": "stat", "value": 30, "suffix": " s", "icon": "camera", "label": "one camera every 30 seconds",
                 "unit": "420 net minutes ÷ 840 cameras", "with": "example"}},
    "p02": {"type": "versus", "items": [
        {"label": "1,000 built ahead of test", "sub": "Busy stations, late trucks", "icon": "stack", "with": "example"},
        {"label": "One shared pace", "sub": "Staffing, balance, materials", "icon": "clock", "with": 2}]},
    "p03": {"type": "flow", "items": [
        {"label": "480 min shift", "icon": "clock", "with": 0},
        {"label": "− breaks, meeting, cleaning", "icon": "calendar", "with": 1},
        {"label": "= 420 net minutes", "sub": "Random downtime is not taken off here", "icon": "check", "tone": "good", "with": "example"}]},
    "p04": {"type": "versus", "items": [
        {"label": "Daily demand ÷ one shift", "sub": "Gives nonsense", "icon": "cross", "with": "example"},
        {"label": "Same period for both", "sub": "Good units, not units started", "icon": "calendar", "with": 0}]},
    "p05": {"type": "icons", "items": [
        {"label": "TAKT", "sub": "The pace you need", "icon": "clock", "with": 0},
        {"label": "Cycle time", "sub": "What a station takes", "icon": "gear", "with": 1},
        {"label": "Lead time", "sub": "The whole journey", "icon": "sequence", "with": 2}],
        "then": {"type": "bars", "label": "", "note": "Test can't keep up: improve it, or add a tester", "unit": "seconds per camera", "with": "example", "items": [
            {"label": "TAKT", "value": 30, "tone": "good", "with": "example"},
            {"label": "Final test", "value": 38, "tone": "bad", "with": "example"}]}},
    "p06": {"type": "icons", "items": [
        {"label": "UPH", "sub": "Hourly rate needed", "icon": "chartUp", "with": 0},
        {"label": "Pitch", "sub": "Time to fill a pack", "icon": "box", "with": 1},
        {"label": "UPPH", "sub": "Good output per person-hour", "icon": "person", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "TAKT 24 s", "icon": "clock", "with": "example"},
            {"label": "= 150 units an hour", "icon": "chartUp", "with": "example"},
            {"label": "Pack of 20 = pitch of 8 min", "icon": "box", "tone": "good", "with": "example"}]}},
    "p07": {"type": "icons", "items": [
        {"label": "Time each element", "icon": "clock"}, {"label": "Stack each operator", "icon": "stack"},
        {"label": "Draw the TAKT line", "icon": "sequence"}, {"label": "Move work, safely", "icon": "person"}],
        "then": {"type": "bars", "label": "TAKT", "value": 40, "suffix": " s", "note": "A is overloaded", "unit": "seconds of work per operator", "with": "example", "items": [
            {"label": "Operator A", "value": 52, "tone": "bad", "with": "example"},
            {"label": "Operator B", "value": 25, "with": "example"}]}},
    "p08": {"type": "icons", "items": [
        {"label": "Work ÷ TAKT, round up", "icon": "count", "with": 0},
        {"label": "A starting point", "icon": "sequence", "with": 1},
        {"label": "Stable time study", "icon": "clock", "with": 2}],
        "then": {"type": "stat", "value": 8, "icon": "person", "label": "operators, at least",
                 "unit": "310 s of work ÷ 40 s TAKT = 7.75, rounded up", "with": "example"}},
    "p09": {"type": "icons", "items": [
        {"label": "The bottleneck", "icon": "warning", "tone": "bad"}, {"label": "3,600 ÷ cycle time", "icon": "count"},
        {"label": "Uptime × yield", "icon": "chartUp"}, {"label": "Evidence first", "icon": "search"}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "2 testers at 50 s", "icon": "test", "with": "example"},
            {"label": "144 attempts an hour", "icon": "count", "with": "example"},
            {"label": "≈ 127 good after uptime, yield", "icon": "check", "tone": "good", "with": "example"}]}},
    "p10": {"type": "versus", "items": [
        {"label": "All the Bs together", "sub": "Test drowns", "icon": "stack", "with": "example"},
        {"label": "Level the mix", "sub": "Heijunka + SMED", "icon": "sequence", "with": 2}]},
    "p11": {"type": "stat", "value": 20, "suffix": " min", "icon": "box", "label": "a tote of 40 parts lasts",
            "unit": "at a 30 s TAKT: replenishment must beat it", "with": "example"},
    "p12": {"type": "bars", "label": "", "note": "90%: a gap of 12. Record why.", "unit": "good cameras in one hour, TAKT 30 s", "items": [
        {"label": "Planned", "value": 120, "with": "example"},
        {"label": "Made", "value": 108, "tone": "bad", "with": "example"}]},
    "p13": {"type": "stat", "value": 10, "suffix": " s", "icon": "clock", "label": "TAKT for 7,200 good cameras a day",
            "unit": "1,200 net minutes ÷ 7,200 cameras", "with": 1,
            "then": {"type": "bars", "label": "Target", "value": 360, "unit": "good cameras an hour, two testers", "with": 3, "items": [
                {"label": "On paper", "value": 400, "with": 3},
                {"label": "Real", "value": 353, "tone": "bad", "with": 3}]}},
    "p14": {"type": "icons", "items": [
        {"label": "Approved demand + net time", "icon": "check", "tone": "good"},
        {"label": "Update when things change", "icon": "sequence", "tone": "good"},
        {"label": "Not cycle time", "icon": "cross", "tone": "bad"},
        {"label": "Never skip tests or breaks", "icon": "warning", "tone": "bad"}]},
    "p15": {"type": "timeline", "items": [
        {"label": "Demand, net time, cycle times", "sub": "Days 1–30", "icon": "clipboard", "with": 0},
        {"label": "Yamazumi, hourly boards", "sub": "31–60", "icon": "stack", "with": 1},
        {"label": "Verify output and yield, scale", "sub": "61–90", "icon": "chartUp", "with": 2}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "A shift has 25,200 net seconds and the customer needs 840 units. What is the TAKT time?",
        "options": ["20 seconds", "30 seconds", "40 seconds"],
        "correct": 1,
        "explanation": "TAKT = net available time ÷ demand = 25,200 ÷ 840 = 30 seconds per unit.",
        "q_script": "Cek cepat. Satu shift punya dua puluh lima ribu dua ratus detik bersih. Pelanggan butuh "
                    "delapan ratus empat puluh unit. Berapa TAKT-nya? Pikir sejenak.",
        "a_script": "Tiga puluh detik. TAKT itu waktu bersih dibagi permintaan. Satu unit per tiga puluh "
                    "detik.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "Final test takes 38 s per unit, but TAKT is 30 s. A manager says: \"Tell the testers to "
                    "go faster.\" What should the team do FIRST?",
        "options": ["Skip part of the test to save time", "Analyze the test station's losses and capacity",
                    "Build extra stock upstream", "Recalculate TAKT using gross shift time"],
        "correct": 1,
        "explanation": "A cycle time above TAKT is a capacity problem. Study the station's losses, cycle and "
                       "uptime, then improve or add verified capacity. Skipping tests or hiding it with stock "
                       "creates new problems.",
        "q_script": "Satu lagi, kini skenario. Tes akhir butuh tiga puluh delapan detik, tapi TAKT tiga "
                    "puluh. Manajer bilang, suruh penguji lebih cepat. Apa langkah pertama tim? Coba "
                    "pikirkan.",
        "a_script": "Analisis stasiun tes dulu. Cek kerugian, siklus, uptime, lalu perbaiki atau tambah "
                    "kapasitas terbukti. Lewati tes atau timbun stok malah bikin masalah baru.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
