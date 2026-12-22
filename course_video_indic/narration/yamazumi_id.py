"""yamazumi in Indonesian, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Indonesian neural female voice (id-ID-GadisNeural).

  bash tools/build_hindi.sh yamazumi_id --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "yz_id"
NAME = "yamazumi_id"
LANG = "id"
VOICE = "id-ID-GadisNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Indonesian script for the voice. Longest first.
SPOKEN = {
    "Zero Defects": "ziro difeks",
    "Yamazumi": "Yamazumi",
    "Heijunka": "Heijunka",
    "Gemba": "Gemba",
    "TAKT": "takt",
    "ECRS": "e ce er es",
    "SMED": "esmed",
    "ESD": "e es de",
    "SOP": "es o pe",
    "A": "a",
    "B": "be",
    "C": "ce",
    "D": "de",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9À-ɏḀ-ỿ]){re.escape(en)}(?![A-Za-z0-9À-ɏḀ-ỿ])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Tiap sore, sel set-top box Meera tertinggal. Tiga operator menunggu, satu tenggelam "
    "dalam sekrup. Tak ada yang malas. Kerjanya ditumpuk tak rata. Kini Anda belajar "
    "Yamazumi, grafik sederhana yang menunjukkan di mana kerja menumpuk. Lalu lihat Meera "
    "menyeimbangkan lini dengan data nyata."
)
OUTRO_SCRIPT = (
    "Jadi, ingat tiga hal. Ukur kerja nyata, bukan kasus terbaik. Tumpuk terhadap TAKT untuk "
    "melihat di mana menumpuk. Seimbangkan ulang dengan cermat, tanpa korbankan keselamatan "
    "atau mutu. Tugas minggu ini: ukur satu stasiun di lini Anda, gambar batangnya terhadap "
    "TAKT. Kerja bagus, pelajaran selesai. Berikutnya, Zero Defects, pelajaran terakhir."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Yamazumi Is",
        "points": [("A stacked bar chart of work per station", "Ini grafik batang bertumpuk"),
                   ("Japanese: 'piling up'", "Kata Jepang ini berarti"),
                   ("Each bar: one operator's tasks", "Tiap batang menumpuk"),
                   ("Above the TAKT line = can't keep up", "Batang di atas garis")],
        "example": "Meera's set-top box cell: four operators, four stacked bars, one TAKT line.",
        "example_cue": "Ini sel Meera",
        "script": "Jadi apa itu Yamazumi? Ini grafik batang bertumpuk dari kerja tiap stasiun. Kata Jepang "
                  "ini berarti menumpuk. Tiap batang menumpuk tugas satu operator, dalam detik. Garis datar "
                  "menandai TAKT time, laju yang dibutuhkan pelanggan. Batang di atas garis itu tak bisa "
                  "mengejar. Studi waktu Anda jadi diskusi penyeimbangan. Ini sel Meera, empat operator. "
                  "Sudah lihat masalahnya?",
    },
    {
        "key": "p02", "num": 2, "title": "Purpose & Benefits",
        "points": [("Imbalance, waiting, overload at a glance", "Anda melihat ketidakseimbangan"),
                   ("Objective basis for staffing", "Ini dasar objektif"),
                   ("Shows where cross-training helps", "Juga menunjukkan di mana"),
                   ("Never replaces engineering checks", "Tapi Yamazumi tak menggantikan")],
        "example": "One operator waits while another fights a long screw-fastening job — moving one small "
                   "task could smooth the flow.",
        "example_cue": "Di sel Meera",
        "script": "Untuk apa? Grafik membuat masalah terlihat. Anda melihat ketidakseimbangan, menunggu, "
                  "dan beban lebih sekilas. Ini dasar objektif untuk staf, bukan firasat. Juga menunjukkan "
                  "di mana pelatihan silang membantu. Di sel Meera, satu operator menunggu, yang lain lama "
                  "memasang sekrup. Memindah satu tugas kecil bisa melancarkan alur. Tapi Yamazumi tak "
                  "menggantikan cek teknik. Pertama, tiga waktu kunci.",
    },
    {
        "key": "p03", "num": 3, "title": "TAKT, Cycle & Work Content",
        "points": [("TAKT: net time ÷ good units needed", "waktu tersedia bersih"),
                   ("Cycle time: how often a unit leaves", "Cycle time adalah"),
                   ("Work content: sum of manual tasks", "Work content adalah"),
                   ("Keep machine time separate", "Pisahkan waktu mesin")],
        "example": "420 net minutes ÷ 840 units = TAKT of 30 seconds. Station B needs 35.",
        "example_cue": "Meera punya empat ratus",
        "script": "Pertama, TAKT time: waktu tersedia bersih dibagi unit bagus yang dibutuhkan pelanggan. "
                  "Cycle time adalah seberapa sering unit keluar dari stasiun. Work content adalah total "
                  "tugas manual satu unit. Pisahkan waktu mesin. Meera punya empat ratus dua puluh menit "
                  "bersih. Permintaan delapan ratus empat puluh unit. TAKT tiga puluh detik. Stasiun B "
                  "butuh tiga puluh lima. Bisa kejar sendiri?",
    },
    {
        "key": "p04", "num": 4, "title": "Chart Structure",
        "points": [("One bar per operator or station", "Gambar satu batang tegak"),
                   ("Seconds up the side, TAKT line across", "Sumbu tegak"),
                   ("Each block = a task, in order", "Tiap blok berwarna"),
                   ("Colors show task types, not scores", "Warna menunjukkan jenis tugas")],
        "example": "Station A stacks to 22 seconds; Station B reaches 35, well above the line.",
        "example_cue": "Di grafik Meera",
        "script": "Sekarang, mari buat grafiknya. Gambar satu batang tegak per operator atau stasiun. Sumbu "
                  "tegak menunjukkan detik. Garis datar menandai TAKT. Tiap blok berwarna adalah tugas, "
                  "ditumpuk sesuai urutan kerja standar. Warna menunjukkan jenis tugas, bukan nilai "
                  "kinerja. Beri tiap batang label sampel dan shift. Di grafik Meera, Stasiun A dua puluh "
                  "dua detik. Stasiun B tiga puluh lima, jauh di atas garis. Dari mana angka ini?",
    },
    {
        "key": "p05", "num": 5, "title": "Reliable Time Study",
        "points": [("Define where each task starts and ends", "Tentukan di mana tiap tugas"),
                   ("Many cycles, across shifts", "Amati banyak siklus"),
                   ("Capture walking, stops, changeovers", "Catat juga jalan"),
                   ("Separate machine from manual time", "Pisahkan waktu mesin")],
        "example": "Firmware flashing runs while the operator fastens screws, so Meera times each element "
                   "separately.",
        "example_cue": "Di sel Meera",
        "script": "Dari pengamatan nyata di Gemba. Grafik hanya sebagus datanya. Tentukan di mana tiap "
                  "tugas mulai dan selesai. Amati banyak siklus, lintas shift, bukan hanya yang tercepat. "
                  "Catat juga jalan, henti kecil, dan changeover. Pisahkan waktu mesin dari kerja manual. "
                  "Di sel Meera, flashing firmware berjalan saat operator memasang sekrup. Jadi ia mengukur "
                  "tiap elemen terpisah. Jenis kerja apa yang Anda temukan?",
    },
    {
        "key": "p06", "num": 6, "title": "Classifying the Work",
        "points": [("Value-added: what the customer wants", "Kerja bernilai tambah mengubah"),
                   ("Necessary non-value-added: checks, traceability", "Kerja perlu tanpa nilai tambah"),
                   ("Waste: searching, walking, waiting", "Pemborosan adalah mencari"),
                   ("ECRS — but keep quality & safety checks", "Uji tiap langkah")],
        "example": "Meera's operator walks 5 seconds to fetch screws. Point-of-use bins remove that waste.",
        "example_cue": "Operator Meera berjalan",
        "script": "Ada tiga jenis kerja. Kerja bernilai tambah mengubah produk sesuai mau pelanggan. Kerja "
                  "perlu tanpa nilai tambah mencakup cek wajib dan ketertelusuran. Pemborosan adalah "
                  "mencari, berjalan, dan menunggu. Uji tiap langkah dengan ECRS: hilangkan, gabungkan, "
                  "atur ulang, sederhanakan. Tapi jangan hapus cek mutu atau keselamatan wajib. Operator "
                  "Meera berjalan lima detik ambil sekrup. Wadah di titik pakai menghapusnya. Kini petakan "
                  "kondisinya.",
    },
    {
        "key": "p07", "num": 7, "title": "Building Current State",
        "points": [("Approved demand → TAKT", "Mulai dari permintaan yang disetujui"),
                   ("One bar per station, TAKT line drawn", "Buat satu batang per stasiun"),
                   ("Check the chart against reality", "Lalu turun ke lantai"),
                   ("A short bar ≠ spare capacity", "batang pendek tak membuktikan")],
        "example": "TAKT 30 s: A = 22, B = 35, C = 27, D = 20. B is 5 seconds over — the first priority.",
        "example_cue": "Ini kondisi Meera saat ini",
        "script": "Mulai dari permintaan yang disetujui, lalu hitung TAKT. Buat satu batang per stasiun, "
                  "tumpuk tiap tugas, tarik garis TAKT. Lalu turun ke lantai dan cocokkan grafik dengan "
                  "kenyataan. Ini kondisi Meera saat ini. Stasiun A dua puluh dua detik, B tiga puluh lima. "
                  "C dua puluh tujuh, D dua puluh. Stasiun B lima detik di atas TAKT. Itu prioritas "
                  "pertamanya. Ingat, batang pendek tak membuktikan kapasitas lebih.",
    },
    {
        "key": "p08", "num": 8, "title": "Line Balancing",
        "points": [("Move tasks or improve methods", "Menyeimbangkan berarti memindah"),
                   ("Not perfectly equal bars", "Tujuannya bukan batang yang persis sama"),
                   ("Respect layout, sequence, skills, checks", "Hormati tata letak"),
                   ("Try ECRS before adding people", "Coba ECRS")],
        "example": "A 5-second labeling task moves from B to D: B = 30, D = 25. Then pilot and re-measure.",
        "example_cue": "Meera menemukan tugas label lima detik",
        "script": "Menyeimbangkan berarti memindah tugas yang layak, atau memperbaiki metode, agar tiap "
                  "stasiun menjaga laju. Tujuannya bukan batang yang persis sama. Hormati tata letak, "
                  "urutan, fixture, keahlian, dan cek mutu. Coba ECRS sebelum tambah orang. Meera menemukan "
                  "tugas label lima detik yang tak bergantung kerja lain B. Ia pindahkan ke Stasiun D. B "
                  "jadi tiga puluh, D dua puluh lima. Lalu uji coba, ukur ulang.",
    },
    {
        "key": "p09", "num": 9, "title": "Manpower & Efficiency",
        "points": [("Manual work ÷ TAKT, round up", "Jumlahkan kerja manual"),
                   ("Balance efficiency: work vs capacity", "Efisiensi keseimbangan membandingkan"),
                   ("A planning floor, not a promise", "Ini batas bawah rencana"),
                   ("Prove output before cutting people", "Jangan kurangi operator")],
        "example": "104 seconds of work at a 30-second TAKT = 4 operators; efficiency about 87%.",
        "example_cue": "Sel Meera punya seratus",
        "script": "Berapa orang yang perlu? Jumlahkan kerja manual, bagi TAKT, bulatkan ke atas. Sel Meera "
                  "punya seratus empat detik kerja. Dengan TAKT tiga puluh detik, itu empat operator. "
                  "Efisiensi keseimbangan membandingkan beban tugas dengan kapasitas staf. Nilainya sekitar "
                  "delapan puluh tujuh persen. Ini batas bawah rencana, bukan janji. Jangan kurangi "
                  "operator sebelum output bagus terbukti aman dan stabil.",
    },
    {
        "key": "p10", "num": 10, "title": "Bottlenecks & Machines",
        "points": [("Not every long bar is an operator bottleneck", "Tak semua batang panjang"),
                   ("Shared machines need their own check", "Mesin bisa jalan"),
                   ("Split manual, automatic, loading, waiting", "Pisahkan waktu manual"),
                   ("Adjust for uptime, changeovers, yield", "Lalu sesuaikan dengan uptime")],
        "example": "Two audio testers: 160 units/hour on paper — about 140 good ones in reality.",
        "example_cue": "Lihat dua tester lini audio",
        "script": "Ini kesalahan umum. Tak semua batang panjang adalah bottleneck operator. Mesin bisa "
                  "jalan saat orang bekerja, jadi alat bersama perlu cek kapasitas sendiri. Pisahkan waktu "
                  "manual, siklus otomatis, muat, dan tunggu. Lalu sesuaikan dengan uptime, changeover, dan "
                  "first-pass yield. Lihat dua tester lini audio di layar. Di kertas, keduanya seratus enam "
                  "puluh unit per jam. Nyatanya, sekitar seratus empat puluh bagus. Anda rencanakan itu?",
    },
    {
        "key": "p11", "num": 11, "title": "Mixed-Model Lines",
        "points": [("One chart can hide trouble", "Satu grafik bisa menyembunyikan"),
                   ("Model-specific bars, worst case", "Jadi pakai batang per model"),
                   ("Flexible, qualified staff", "Rencanakan staf fleksibel terlatih"),
                   ("Heijunka and SMED smooth the mix", "Ratakan campuran")],
        "example": "Averages 27 s across the mix, but 42 s on the audio model — a long batch piles up work "
                   "fast.",
        "example_cue": "Suatu stasiun bisa rata-rata",
        "script": "Lini Anda membuat beberapa model? Satu grafik bisa menyembunyikan masalah. Suatu stasiun "
                  "bisa rata-rata dua puluh tujuh detik. Tapi model audio butuh empat puluh dua. Jalankan "
                  "batch panjang model itu, kerja segera menumpuk. Jadi pakai batang per model, cek kasus "
                  "terburuk. Rencanakan staf fleksibel terlatih. Ratakan campuran dengan Heijunka dan SMED. "
                  "Bagaimana tahu keseimbangan baru berhasil?",
    },
    {
        "key": "p12", "num": 12, "title": "KPIs & Verification",
        "points": [("A balanced chart is a hypothesis", "Grafik seimbang hanyalah hipotesis"),
                   ("Leading: standard-work adherence", "Pantau ukuran awal"),
                   ("Lagging: good output, defects, UPPH", "Pantau ukuran akhir"),
                   ("Check ergonomics with operators", "cek ergonomi")],
        "example": "Plan attainment counts good units against the plan; first-pass yield counts units "
                   "passing first time.",
        "example_cue": "Plan attainment menghitung",
        "script": "Grafik seimbang hanyalah hipotesis. Buktikan dengan hasil. Pantau ukuran awal, seperti "
                  "kepatuhan kerja standar. Pantau ukuran akhir, seperti output bagus, cacat, dan unit per "
                  "jam-orang. Jaga definisi konsisten. Di layar, dua ukuran tampak mirip tapi beda arti. "
                  "Plan attainment menghitung unit bagus terhadap rencana. First-pass yield menghitung unit "
                  "yang lolos pertama kali. Setelah perubahan, cek ergonomi bersama operator.",
    },
    {
        "key": "p13", "num": 13, "title": "Case: Set-Top Box Cell",
        "points": [("Before: B capped output near 103/hour", "Sebelumnya, Stasiun B membatasi"),
                   ("After: B down to 30 seconds", "Setelah uji coba"),
                   ("About 116 good/hour vs 120 theoretical", "Output naik"),
                   ("Done only after two stable weeks", "Ia baru menyatakan selesai")],
        "example": "Short of 120 is normal: uptime and yield always cost something.",
        "example_cue": "Dan itu wajar",
        "script": "Mari lihat hasil perubahan Meera. Sebelumnya, Stasiun B membatasi sel di sekitar seratus "
                  "tiga unit per jam. Setelah uji coba, Stasiun B turun ke tiga puluh detik. Output naik ke "
                  "sekitar seratus enam belas unit bagus per jam. Itu di bawah teori seratus dua puluh. Dan "
                  "itu wajar, karena uptime dan yield selalu ada biayanya. Ia baru menyatakan selesai "
                  "setelah dua minggu stabil. Apa yang akan Anda cek berikutnya?",
    },
    {
        "key": "p14", "num": 14, "title": "Do's & Don'ts",
        "points": [("Measure real work, keep data current", "Ukur kerja nyata"),
                   ("Involve operators, Quality, Engineering", "Libatkan operator"),
                   ("Protect safety, ESD, testing, traceability", "Lindungi keselamatan, ESD"),
                   ("No best-case times, no headcount cutting", "Jangan pakai cycle time terbaik")],
        "example": "Removing a barcode check looks like 6 seconds saved. It's not a balance — it's a "
                   "traceability risk.",
        "example_cue": "Menghapus cek barcode",
        "script": "Aturan tegas. Ukur kerja nyata, jaga data terkini. Libatkan operator, Quality, dan "
                  "Engineering. Lindungi keselamatan, ESD, uji, dan ketertelusuran. Jangan pakai cycle time "
                  "terbaik. Jangan jadikan Yamazumi alat potong orang, atau orang berhenti jujur. "
                  "Jebakannya: Menghapus cek barcode tampak hemat enam detik. Bukan penyeimbangan, tapi "
                  "risiko ketertelusuran. Tim Anda sadar?",
    },
    {
        "key": "p15", "num": 15, "title": "90-Day Roadmap",
        "points": [("Days 1–30: pilot line, time studies, baseline", "Di tiga puluh hari pertama"),
                   ("Days 31–60: ECRS, rebalance, qualify", "Di tiga puluh berikutnya"),
                   ("Days 61–90: verify, update SOPs, expand", "Di tiga puluh terakhir"),
                   ("Keep charts current", "Lalu perbarui grafik")],
        "example": "An out-of-date chart is worse than no chart at all.",
        "example_cue": "Grafik usang",
        "script": "Siap? Rencana sembilan puluh hari. Di tiga puluh hari pertama, pilih lini pilot, "
                  "kumpulkan permintaan dan studi waktu, buat grafik dasar. Di tiga puluh berikutnya, "
                  "workshop ECRS, seimbangkan ulang, kualifikasi operator. Di tiga puluh terakhir, cek "
                  "yield dan output, perbarui SOP, perluas ke lini serupa. Lalu perbarui grafik saat "
                  "permintaan, campuran, atau staf berubah. Grafik usang lebih buruk dari tak ada grafik.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson). Station bars use the
# current state from p07 (TAKT 30 s).
CURRENT = [("A", 22, None), ("B", 35, "bad"), ("C", 27, None), ("D", 20, None)]


def takt_bars(stations, note, unit, with_="example"):
    return {"type": "bars", "label": "TAKT", "value": 30, "suffix": " s", "note": note, "unit": unit,
            "with": with_, "items": [{"label": f"stasiun {s}", "value": v, "tone": t, "with": with_}
                                     for s, v, t in stations]}


VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "-", "icon": "stack", "with": 0},
        {"label": "-", "icon": "box", "with": 1},
        {"label": "-", "icon": "person", "with": 2},
        {"label": "TAKT", "icon": "warning", "tone": "bad", "with": 3}],
        "then": takt_bars(CURRENT, "B", "-")},
    "p02": {"type": "icons", "items": [
        {"label": "-", "icon": "search", "with": 0},
        {"label": "-", "icon": "person", "with": 1},
        {"label": "-", "icon": "sequence", "with": 2},
        {"label": "-", "icon": "wrench", "tone": "bad", "with": 3}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "-", "sub": "-", "icon": "screw", "with": "example"},
            {"label": "-", "sub": "-", "icon": "sequence", "with": "example"}]}},
    "p03": {"type": "icons", "items": [
        {"label": "TAKT", "sub": "-", "icon": "clock", "with": 0},
        {"label": "-", "sub": "-", "icon": "sequence", "with": 1},
        {"label": "-", "sub": "-", "icon": "hand", "with": 2},
        {"label": "-", "sub": "-", "icon": "gear", "with": 3}],
        "then": {"type": "stat", "value": 30, "suffix": " s", "icon": "clock", "label": "TAKT",
                 "unit": "420 840", "with": "example"}},
    "p04": takt_bars([("A", 22, None), ("B", 35, "bad")], "B",
                     "TAKT", with_=0),
    "p05": {"type": "flow", "items": [
        {"label": "-", "icon": "pin", "with": 0},
        {"label": "-", "icon": "clock", "with": 1},
        {"label": "-", "icon": "walk", "with": 2},
        {"label": "-", "icon": "gear", "tone": "good", "with": 3}]},
    "p06": {"type": "icons", "items": [
        {"label": "-", "icon": "check", "tone": "good", "with": 0},
        {"label": "-", "icon": "shield", "with": 1},
        {"label": "-", "icon": "cross", "tone": "bad", "with": 2},
        {"label": "ECRS", "icon": "wrench", "with": 3}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "s 5", "sub": "-", "icon": "walk", "with": "example"},
            {"label": "-", "sub": "-", "icon": "tray", "with": "example"}]}},
    "p07": takt_bars(CURRENT, "B s 5", "-"),
    "p08": {"type": "icons", "items": [
        {"label": "-", "icon": "sequence", "with": 0},
        {"label": "-", "icon": "scale", "with": 1},
        {"label": "-", "icon": "clipboard", "with": 2},
        {"label": "ECRS", "icon": "person", "with": 3}],
        "then": takt_bars([("A", 22, None), ("B", 30, "good"), ("C", 27, None), ("D", 25, None)],
                          "s B D 5", "-")},
    "p09": {"type": "stat", "value": 4, "suffix": "-", "icon": "person", "label": "s s TAKT 104 30",
            "unit": "87", "with": "example"},
    "p10": {"type": "icons", "items": [
        {"label": "-", "icon": "person", "with": 0},
        {"label": "-", "icon": "gear", "with": 1},
        {"label": "-", "icon": "clock", "with": 2},
        {"label": "-", "icon": "chartDown", "with": 3}],
        "then": {"type": "compare", "before": {"label": "-", "value": 160}, "after": {"label": "-", "value": 140},
                 "unit": "-", "note": "-", "with": "example"}},
    "p11": {"type": "bars", "label": "TAKT", "value": 30, "suffix": " s", "note": "-",
            "unit": "-", "with": "example", "items": [
        {"label": "-", "value": 27, "with": "example"},
        {"label": "-", "value": 42, "tone": "bad", "with": "example"}]},
    "p12": {"type": "icons", "items": [
        {"label": "-", "icon": "test", "with": 0},
        {"label": "-", "icon": "clipboard", "with": 1},
        {"label": "UPPH", "icon": "chartUp", "with": 2},
        {"label": "-", "icon": "person", "with": 3}]},
    "p13": {"type": "compare", "before": {"label": "-", "value": 103}, "after": {"label": "-", "value": 116},
            "unit": "120", "note": "-", "with": 2},
    "p14": {"type": "icons", "items": [
        {"label": "-", "icon": "clock", "tone": "good", "with": 0},
        {"label": "-", "icon": "person", "tone": "good", "with": 1},
        {"label": "ESD", "icon": "shield", "tone": "good", "with": 2},
        {"label": "-", "icon": "cross", "tone": "bad", "with": 3}]},
    "p15": {"type": "timeline", "items": [
        {"label": "-", "sub": "1 30", "icon": "clock", "with": 0},
        {"label": "ECRS", "sub": "31–60", "icon": "sequence", "with": 1},
        {"label": "SOP", "sub": "61–90", "icon": "chartUp", "with": 2}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "Station 4 runs 33 s against a 30-second TAKT; Station 1 runs 22 s. What should you try "
                    "first?",
        "options": ["Ask station 4's operator to work faster",
                    "Move a feasible task from station 4 to station 1, or improve its method, then pilot and "
                    "re-measure",
                    "Remove a quality check at station 4",
                    "Change the TAKT to 33 seconds"],
        "correct": 1,
        "explanation": "Balancing moves feasible work or improves the method. Pushing people, dropping checks or "
                       "redefining TAKT hides the problem instead of fixing it.",
        "q_script": "Cek cepat, berupa skenario. Stasiun empat tiga puluh tiga detik, dengan TAKT tiga puluh "
                    "detik. Stasiun satu dua puluh dua. Apa yang Anda coba dulu? Pikirkan sejenak.",
        "a_script": "Pindahkan tugas layak dari stasiun empat ke satu, atau perbaiki metodenya. Lalu uji coba "
                    "dan ukur ulang. Menekan orang atau buang cek bukan menyeimbangkan.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "420 net minutes serve demand of 840 good units. What is the TAKT time?",
        "options": ["20 seconds per unit",
                    "30 seconds per unit",
                    "2 seconds per unit",
                    "60 seconds per unit"],
        "correct": 1,
        "explanation": "TAKT = net time ÷ demand = 420 × 60 ÷ 840 = 30 seconds per unit.",
        "q_script": "Satu lagi. Lini Anda punya empat ratus dua puluh menit bersih. Permintaan delapan ratus "
                    "empat puluh unit bagus. Berapa TAKT time? Coba.",
        "a_script": "Tiga puluh detik per unit. Ubah menit ke detik, lalu bagi dengan permintaan.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
