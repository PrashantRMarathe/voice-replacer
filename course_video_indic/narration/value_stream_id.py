"""value_stream in Indonesian, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Indonesian neural female voice (id-ID-GadisNeural).

  bash tools/build_hindi.sh value_stream_id --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "vs_id"
NAME = "value_stream_id"
LANG = "id"
VOICE = "id-ID-GadisNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Indonesian script for the voice. Longest first.
SPOKEN = {
    "Value Stream Mapping": "velyu strim meping",
    "Why-Why": "wai wai",
    "Pareto": "Pareto",
    "Kanban": "Kanban",
    "Kaizen": "Kaizen",
    "Gemba": "Gemba",
    "TAKT": "takt",
    "WIP": "we i pe",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Satu set-top box dirakit dan diuji dalam lima belas menit. Tapi sampai ke pelanggan "
    "butuh hampir empat hari. Ke mana waktunya? Di pelajaran ini, Anda belajar Value Stream "
    "Mapping. Anda gambar aliran nyata material dan informasi. Lalu temukan waktu tunggu, dan "
    "rancang kondisi masa depan lebih baik. Kita ikuti Rahul, insinyur perbaikan, yang "
    "memetakan lini set-top box pabriknya."
)
OUTRO_SCRIPT = (
    "Ingat tiga hal. Petakan aliran nyata, material dan informasi. Sebagian besar waktu "
    "tempuh sembunyi di tunggu, bukan kerja. Dan rancang kondisi masa depan yang terbukti "
    "sebelum pangkas stok. Tugas Anda minggu ini: telusuri satu keluarga produk mundur dari "
    "pengiriman, hitung tiap tumpukan yang dilewati. Kerja bagus, pelajaran selesai. "
    "Berikutnya, analisis Why-Why, untuk temukan sebab nyata."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What a VSM Shows",
        "points": [("One product family, order to delivery", "menunjukkan seluruh perjalanan"),
                   ("Material and the information driving it", "Ia mencakup material"),
                   ("Value-added work, waiting, inventory", "Ia menunjukkan kerja bernilai tambah"),
                   ("A shared picture of reality", "Ini gambaran bersama")],
        "example": "Rahul follows a set-top box from incoming boards to dispatch — including planning "
                   "signals and warehouse release.",
        "example_cue": "Rahul mengikuti set-top box",
        "script": "Ini intinya. Peta aliran nilai menunjukkan seluruh perjalanan satu keluarga produk, dari "
                  "pesanan hingga kirim. Ia mencakup material, dan informasi yang menggerakkannya. Ia "
                  "menunjukkan kerja bernilai tambah, menunggu, tumpukan stok, dan sinyal lambat. Ini "
                  "gambaran bersama atas kenyataan, bukan hiasan. Rahul mengikuti set-top box dari papan "
                  "masuk hingga kirim. Juga sinyal perencanaan dan rilis gudang, bukan cuma lini. Jadi, apa "
                  "nilai bagi Anda?",
    },
    {
        "key": "p02", "num": 2, "title": "Value, Flow & Waste",
        "points": [("Value: what the customer would pay for", "Nilai adalah yang"),
                   ("Needed today, but no value", "Ada kerja tanpa nilai"),
                   ("Pure waste: waiting, transport, rework", "Lalu ada pemborosan murni")],
        "example": "Rahul's box: 15 minutes built and tested vs 2 days waiting for material release.",
        "example_cue": "Kotak Rahul dirakit",
        "script": "Nilai adalah yang rela dibayar pelanggan Anda. Ia mengubah bentuk, kecocokan, atau "
                  "fungsi produk, benar sejak awal. Ada kerja tanpa nilai tapi masih perlu kini, seperti "
                  "inspeksi wajib. Lalu ada pemborosan murni, seperti menunggu, transportasi, dan kerja "
                  "ulang. Kotak Rahul dirakit dan diuji lima belas menit. Lalu menunggu dua hari untuk "
                  "rilis material. Mana yang Anda serang dulu? Detik perakitan, atau hari menunggu?",
    },
    {
        "key": "p03", "num": 3, "title": "Product Families & Scope",
        "points": [("Don't map everything at once", "Jangan petakan semuanya"),
                   ("Family: same steps and equipment", "Keluarga produk adalah"),
                   ("Products × processes grid", "Buat tabel sederhana"),
                   ("Group products that share a route", "Lalu kelompokkan produk")],
        "example": "Phones and audio devices share packing but test very differently — so they get separate "
                   "maps.",
        "example_cue": "Rahul melihat ponsel",
        "script": "Jangan petakan semuanya sekaligus. Keluarga produk adalah kelompok item yang langkah dan "
                  "alatnya hampir sama. Mencampur produk tak terkait menyembunyikan variasi, dan "
                  "rata-ratanya menipu. Buat tabel sederhana, produk di sisi kiri, proses di atas. Lalu "
                  "kelompokkan produk yang serute. Rahul melihat ponsel dan perangkat audio sama kemasnya, "
                  "tapi ujinya sangat beda. Jadi petanya dipisah. Keluarga mana yang Anda petakan dulu?",
    },
    {
        "key": "p04", "num": 4, "title": "Symbols & Conventions",
        "points": [("Factory icons: customer and supplier", "Ikon pabrik menunjukkan"),
                   ("Process boxes + data boxes", "Kotak proses menunjukkan"),
                   ("Triangles: inventory waiting", "Segitiga menunjukkan"),
                   ("Material vs information arrows", "Panah tebal membawa")],
        "example": "Kaizen bursts mark ideas; a timeline splits processing from waiting. Always add a "
                   "legend.",
        "example_cue": "Ledakan Kaizen menandai",
        "script": "Peta aliran nilai berbahasa visual sederhana. Ikon pabrik menunjukkan pelanggan dan "
                  "pemasok. Kotak proses menunjukkan operasi, kotak data di bawahnya memuat waktu siklus, "
                  "waktu ganti, waktu jalan, dan yield. Segitiga menunjukkan stok tunggu. Panah tebal "
                  "membawa material, panah tipis membawa informasi. Ledakan Kaizen menandai ide perbaikan. "
                  "Garis waktu di bawah memisahkan proses dari tunggu. Simbol tiap perusahaan beda, beri "
                  "legenda. Siap ambil data nyata?",
    },
    {
        "key": "p05", "num": 5, "title": "Gemba Walk & Data",
        "points": [("Start at the gemba", "Pemetaan dimulai di Gemba"),
                   ("Walk from dispatch back to supplier", "Jalanlah dari pengiriman"),
                   ("Time real cycles yourself", "Ukur sendiri siklus nyata"),
                   ("Count WIP at every buffer", "Hitung WIP")],
        "example": "Rahul's system showed one number for test WIP, his physical count another. He reconciled "
                   "them before any math.",
        "example_cue": "Sistem Rahul menunjukkan",
        "script": "Pemetaan dimulai di Gemba, tempat kerja terjadi. Jalanlah dari pengiriman mundur ke "
                  "pemasok. Anda lihat antrean nyata, dan apakah material ditarik atau didorong. Ukur "
                  "sendiri siklus nyata, beberapa kali, jangan percaya waktu standar. Hitung WIP di tiap "
                  "bufer. Sistem Rahul menunjukkan satu angka WIP uji. Hitungan fisiknya lain. Ia cocokkan "
                  "dulu sebelum berhitung. Berikutnya, seberapa cepat pelanggan butuh Anda bekerja?",
    },
    {
        "key": "p06", "num": 6, "title": "Customer Demand & TAKT",
        "points": [("TAKT: the pace your customer needs", "TAKT menentukan laju"),
                   ("Net time ÷ good units, same period", "Bagi waktu tersedia bersih"),
                   ("Compare every station against it", "Kini bandingkan tiap stasiun")],
        "example": "1,200 good boxes in one shift → TAKT 21 seconds, about 170 an hour. A 24-second station "
                   "can't keep up alone.",
        "example_cue": "Lini Rahul jalan",
        "script": "TAKT menentukan laju yang dibutuhkan pelanggan. Bagi waktu tersedia bersih dengan unit "
                  "baik yang diminta, di periode sama. Waktu bersih tak termasuk istirahat dan henti "
                  "terencana. Lini Rahul jalan satu shift, butuh seribu dua ratus kotak baik sehari. Jadi "
                  "TAKT-nya dua puluh satu detik per unit, sekitar seratus tujuh puluh per jam. Kini "
                  "bandingkan tiap stasiun. Satu stasiun dua puluh empat detik. Artinya bagi Anda? Ia "
                  "tertinggal, kecuali ada stasiun kedua paralel.",
    },
    {
        "key": "p07", "num": 7, "title": "The Current-State Map",
        "points": [("Demand on the right, work upstream", "Taruh permintaan pelanggan"),
                   ("Data under each box", "Tambahkan data"),
                   ("Draw the information flow", "Lalu gambar aliran informasi"),
                   ("Check it with your operators", "Terakhir, tanya operator Anda")],
        "example": "Planning released weekly batches; test could only handle a daily rate — boxes piled up "
                   "in between.",
        "example_cue": "Peta Rahul mengungkap",
        "script": "Kini gambar kondisi saat ini. Taruh permintaan pelanggan di kanan, lalu mundur lewat "
                  "tiap proses dan bufer. Tambahkan data di bawah kotak. Lalu gambar aliran informasi. "
                  "Perkiraan, jadwal harian, perintah kerja, dan sinyal Kanban. Peta Rahul mengungkap "
                  "ketidakcocokan. Perencanaan merilis lot mingguan ke perakitan, tapi uji cuma sanggup "
                  "harian. Kotak setengah jadi pun menumpuk. Terakhir, tanya operator Anda. Panahnya sesuai "
                  "hari biasa?",
    },
    {
        "key": "p08", "num": 8, "title": "Lead Time & Inventory",
        "points": [("Timeline: working vs waiting", "Garis waktu memisahkan"),
                   ("Waiting = buffer ÷ daily demand", "Untuk menaksir waktu tunggu"),
                   ("Value-added ratio: a signal, not proof", "Porsi kecil itu")],
        "example": "Three buffers at 1,200 a day = 3.5 days of waiting vs 15 minutes of processing.",
        "example_cue": "Rahul punya tiga bufer",
        "script": "Garis waktu memisahkan waktu kerja dari waktu tunggu. Untuk menaksir waktu tunggu, bagi "
                  "stok di tiap bufer dengan permintaan harian. Rahul punya tiga bufer, dan permintaan "
                  "seribu dua ratus sehari. Totalnya tiga setengah hari tunggu. Proses nyatanya hanya lima "
                  "belas menit. Lihat selisihnya? Porsi kecil itu adalah rasio nilai tambah. Anggap itu "
                  "sinyal, bukan bukti semua tunggu bisa hilang. Jadi kenapa stok itu ada di sana?",
    },
    {
        "key": "p09", "num": 9, "title": "Constraints & Causes",
        "points": [("A map shows where, not why", "Peta menunjukkan"),
                   ("Long queues, expediting, rework loops", "Cari antrean panjang"),
                   ("Dig deeper: Pareto, five whys, fishbone", "Lalu gali")],
        "example": "2,000 boxes waiting at test: too few testers, downtime, firmware or batch releases? "
                   "Check before buying.",
        "example_cue": "Rahul menemukan dua ribu",
        "script": "Peta menunjukkan di mana melihat, bukan kenapa. Cari antrean panjang, sering dikebut, "
                  "dan kerja ulang berulang. Lalu gali dengan diagram Pareto, lima kenapa, atau tulang "
                  "ikan. Rahul menemukan dua ribu kotak menunggu uji. Alat uji kurang? Mesin mati? Firmware "
                  "tak stabil? Atau rilis lot besar? Tiap sebab butuh solusi lain. Jadi ia cek data sebelum "
                  "ada yang beli alat uji. Anda cek apa dulu?",
    },
    {
        "key": "p10", "num": 10, "title": "Future State: Flow & Pull",
        "points": [("Continuous flow at or below TAKT", "Pakai aliran kontinu"),
                   ("Capped first-in, first-out lanes", "pakai jalur antre urut"),
                   ("Supermarket with pull signals", "pakai supermarket"),
                   ("One pacemaker process", "Lalu pilih satu pengatur laju")],
        "example": "Rahul's design: assembly and packing share a capped lane; boards are pulled from a "
                   "supermarket.",
        "example_cue": "Di rancangan Rahul",
        "script": "Rancang kondisi masa depan. Lebih baik, tapi realistis. Pakai aliran kontinu bila "
                  "langkah bisa jalan pada atau di bawah TAKT. Bila tidak, pakai jalur antre urut dengan "
                  "batas tetap. Bila aliran terputus, pakai supermarket dengan sinyal tarik. Lalu pilih "
                  "satu pengatur laju, satu proses yang dijadwal. Di rancangan Rahul, rakit dan kemas "
                  "berbagi jalur berbatas. Papan ditarik dari supermarket. Di mana lini Anda bisa mengalir?",
    },
    {
        "key": "p11", "num": 11, "title": "Pitch, Kanban & Refill",
        "points": [("Pitch = TAKT × pack quantity", "Pitch adalah ritme"),
                   ("Kanban size: lead time and demand", "Ukuran Kanban tergantung"),
                   ("Prove replenishment before cutting stock", "Buktikan isi ulang lancar")],
        "example": "Packs of 20 → a 7-minute pitch. A kit lasts 6 minutes but a refill takes 12: more kits, "
                   "or a faster refill.",
        "example_cue": "Kemasan Rahul isi",
        "script": "Perataan membuat sinyal tarik bisa ditebak. Pitch adalah ritme memindah satu kemasan. "
                  "Yaitu TAKT dikali isi kemasan. Kemasan Rahul isi dua puluh kotak, jadi pitch-nya tujuh "
                  "menit. Ukuran Kanban tergantung waktu isi ulang dan permintaan. Satu kit habis enam "
                  "menit, tapi isi ulang butuh dua belas. Jadi perlu tambah kit, atau isi ulang lebih "
                  "cepat. Aturannya: Buktikan isi ulang lancar sebelum pangkas stok. Siap kasus utuhnya?",
    },
    {
        "key": "p12", "num": 12, "title": "Worked Case Study",
        "points": [("1,200 boxes a day; 4,200 waiting", "Permintaan seribu dua ratus"),
                   ("3.5 days of queue time", "Itu tiga setengah hari"),
                   ("Future state: buffers halved", "Kondisi masa depannya memotong"),
                   ("Validate capacity, material, quality first", "Sanggupkah kapasitas uji")],
        "example": "Queue time falls to under two days — a 50% cut. But he doesn't flip the switch yet.",
        "example_cue": "Waktu antre turun",
        "script": "Ini kasus Rahul, dengan angka latihan. Permintaan seribu dua ratus kotak sehari. Kini "
                  "empat ribu dua ratus unit menunggu di tiga bufer. Itu tiga setengah hari antre. Kondisi "
                  "masa depannya memotong tiap bufer separuh, jadi dua ribu seratus. Waktu antre turun di "
                  "bawah dua hari. Turun lima puluh persen. Tapi ia belum mengubahnya. Sanggupkah kapasitas "
                  "uji, pasokan material, dan kontrol mutu dengan bufer kecil? Cara Anda cek?",
    },
    {
        "key": "p13", "num": 13, "title": "KPIs & Real Benefits",
        "points": [("Measure the whole flow", "Ukur seluruh aliran"),
                   ("Lead time, WIP, delivery, FPY", "Pantau waktu tempuh, WIP"),
                   ("Baseline, then verify for weeks", "Tetapkan data awal"),
                   ("Watch for stock that just moved", "Waspadai stok")],
        "example": "Lower WIP frees about ₹31 lakh of inventory — cash released once, not profit every year.",
        "example_cue": "WIP Rahul yang turun",
        "script": "Ukur seluruh aliran, bukan cuma kecepatan stasiun. Pantau waktu tempuh, WIP, kirim tepat "
                  "waktu, dan yield pertama. Tetapkan data awal, lalu cek beberapa minggu yang mewakili. "
                  "Waspadai stok yang cuma pindah tempat. Ini jebakan uang. WIP Rahul yang turun "
                  "membebaskan sekitar tiga puluh satu lakh rupee stok. Itu kas yang lepas sekali. Bukan "
                  "laba tiga puluh satu lakh tiap tahun. Tim keuangan tahu bedanya? Laporkan dengan jujur.",
    },
    {
        "key": "p14", "num": 14, "title": "Governance & 90 Days",
        "points": [("Every function has a role", "Perbaikan aliran nilai butuh"),
                   ("Days 1–30: pick family, map current", "Di tiga puluh hari pertama"),
                   ("Days 31–60: design future, pilot pull", "Di tiga puluh berikutnya"),
                   ("Days 61–90: stabilize, audit, scale", "Di tiga puluh terakhir")],
        "example": "Rahul fixed the test bottleneck before cutting its buffer — otherwise the line starves.",
        "example_cue": "Rahul atasi macet di uji",
        "script": "Perbaikan aliran nilai butuh semua fungsi. Perencanaan pegang jadwal. Produksi pegang "
                  "aliran, Mutu pegang kontrol, Material pegang isi ulang. Manajemen hapus hambatan. Di "
                  "tiga puluh hari pertama, pilih keluarga dan petakan kondisi kini. Di tiga puluh "
                  "berikutnya, rancang kondisi masa depan dan uji coba tarik. Di tiga puluh terakhir, "
                  "stabilkan, audit, perluas. Rahul atasi macet di uji sebelum pangkas bufernya. Kalau "
                  "tidak, lini kehabisan bahan. Uji coba pertama Anda?",
    },
    {
        "key": "p15", "num": 15, "title": "Do's, Don'ts & Template",
        "points": [("Update when demand or routing changes", "Perbarui saat"),
                   ("Map real flow, involve operators", "Jadi petakan aliran nyata"),
                   ("Cycle time ≠ lead time", "jangan samakan waktu siklus"),
                   ("Check capacity before removing buffers", "jangan hapus bufer")],
        "example": "A map with only process boxes isn't a value stream map. It's just a flowchart.",
        "example_cue": "Peta yang cuma berisi kotak proses",
        "script": "Peta yang baik itu alat keputusan hidup. Perbarui saat permintaan, rute, atau kendala "
                  "utama berubah. Jadi petakan aliran nyata, satuan konsisten, libatkan operator. Tampilkan "
                  "jalur kerja ulang dan sinyal rencana. Tapi jangan samakan waktu siklus dengan waktu "
                  "tempuh. Kas lepas sekali bukan hemat tahunan. Dan jangan hapus bufer sebelum cek "
                  "kapasitas, isi ulang. Peta yang cuma berisi kotak proses bukan peta aliran nilai, cuma "
                  "diagram alir.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "One product family", "icon": "box"}, {"label": "Material + information", "icon": "sequence"},
        {"label": "Work vs waiting", "icon": "clock"}, {"label": "A shared picture", "icon": "person"}]},
    "p02": {"type": "versus", "items": [
        {"label": "2 days waiting", "sub": "for material release", "icon": "clock", "with": "example"},
        {"label": "15 minutes of real work", "sub": "built and tested", "icon": "wrench", "with": "example"}]},
    "p03": {"type": "matrix", "prefix": "check", "cols": ["Assembly", "Phone test", "Audio test", "Packing"],
            "note": "Same packing, different test: separate maps", "items": [
        {"label": "Phones", "cells": [3, 3, None, 3], "with": 2},
        {"label": "Audio", "cells": [3, None, 3, 3], "with": 3}]},
    "p04": {"type": "icons", "items": [
        {"label": "Customer, supplier", "icon": "box"}, {"label": "Process + data boxes", "icon": "clipboard"},
        {"label": "Triangles: inventory", "icon": "stack"}, {"label": "Material vs information", "icon": "sequence"}]},
    "p05": {"type": "flow", "items": [
        {"label": "Go to the gemba", "icon": "walk"},
        {"label": "Walk back from dispatch", "icon": "sequence"},
        {"label": "Time real cycles", "icon": "clock"},
        {"label": "Count every buffer", "sub": "Reconcile with the system", "icon": "count", "tone": "good"}]},
    "p06": {"type": "icons", "items": [
        {"label": "TAKT", "sub": "The customer's pace", "icon": "clock", "with": 0},
        {"label": "Net time ÷ good units", "icon": "count", "with": 1},
        {"label": "Compare every station", "icon": "scale", "with": 2}],
        "then": {"type": "bars", "label": "TAKT", "value": 21, "suffix": " s", "note": "can't keep up alone",
                 "unit": "1,200 good boxes a shift ≈ 170 an hour", "with": "example", "items": [
            {"label": "One station", "value": 24, "tone": "bad", "with": "example"}]}},
    "p07": {"type": "flow", "items": [
        {"label": "Planning: weekly batches", "icon": "calendar", "with": "example"},
        {"label": "Boxes pile up", "sub": "Semi-finished, waiting", "icon": "stack", "tone": "bad", "with": "example"},
        {"label": "Test: a daily rate", "icon": "test", "with": "example"}]},
    "p08": {"type": "icons", "items": [
        {"label": "Working vs waiting", "icon": "clock", "with": 0},
        {"label": "Buffer ÷ daily demand", "icon": "count", "with": 1},
        {"label": "Value-added ratio", "sub": "A signal, not proof", "icon": "search", "with": 2}],
        "then": {"type": "stat", "value": 3.5, "decimals": 1, "suffix": " days", "icon": "clock", "label": "of waiting",
                 "unit": "vs just 15 minutes of processing", "with": "example"}},
    "p09": {"type": "flow", "items": [
        {"label": "A map shows where, not why", "icon": "search", "with": 0},
        {"label": "Queues, expediting, rework", "icon": "stack", "with": 1},
        {"label": "Pareto, five whys, fishbone", "icon": "gear", "with": 2}],
        "then": {"type": "icons", "with": "example", "items": [
            {"label": "Too few testers?", "icon": "test", "with": "example"},
            {"label": "Downtime?", "icon": "clock", "with": "example"},
            {"label": "Firmware?", "icon": "chip", "with": "example"},
            {"label": "Batch releases?", "icon": "stack", "with": "example"}]}},
    "p10": {"type": "flow", "items": [
        {"label": "Boards pulled from a supermarket", "icon": "tray"},
        {"label": "Assembly", "icon": "wrench"},
        {"label": "A capped FIFO lane", "icon": "sequence"},
        {"label": "Packing: the pacemaker", "icon": "box", "tone": "good"}]},
    "p11": {"type": "icons", "items": [
        {"label": "Pitch = TAKT × pack", "icon": "count", "with": 0},
        {"label": "Kanban size", "icon": "label", "with": 1},
        {"label": "Prove the refill", "icon": "check", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Packs of 20: a 7-minute pitch", "icon": "box", "with": "example"},
            {"label": "A kit lasts 6 min; a refill takes 12", "icon": "clock", "tone": "bad", "with": "example"},
            {"label": "More kits, or a faster refill", "icon": "check", "tone": "good", "with": "example"}]}},
    "p12": {"type": "stat", "value": 3.5, "decimals": 1, "suffix": " days", "icon": "clock", "label": "of queue time today",
            "unit": "4,200 units waiting ÷ 1,200 a day", "with": 1,
            "then": {"type": "compare", "before": {"label": "Today", "value": 4200}, "after": {"label": "Future state", "value": 2100},
                     "unit": "units waiting across three buffers", "note": "Queue time cut by half (planned)", "with": 2}},
    "p13": {"type": "icons", "items": [
        {"label": "The whole flow", "icon": "sequence"}, {"label": "Lead time, WIP, delivery, FPY", "icon": "chartUp"},
        {"label": "Baseline, then weeks", "icon": "calendar"}, {"label": "Stock that just moved", "icon": "stack", "tone": "bad"}],
        "then": {"type": "stat", "value": 31, "prefix": "₹", "suffix": " lakh", "icon": "box", "label": "of inventory freed",
                 "unit": "Cash released once: not profit every year", "with": "example"}},
    "p14": {"type": "timeline", "items": [
        {"label": "Pick the family, map current", "sub": "Days 1–30", "icon": "search", "with": 1},
        {"label": "Design future, pilot pull", "sub": "31–60", "icon": "sequence", "with": 2},
        {"label": "Stabilize, audit, scale", "sub": "61–90", "icon": "chartUp", "with": 3}]},
    "p15": {"type": "icons", "items": [
        {"label": "Update when things change", "icon": "sequence", "tone": "good"},
        {"label": "Real flow, with operators", "icon": "person", "tone": "good"},
        {"label": "Cycle ≠ lead time", "icon": "cross", "tone": "bad"},
        {"label": "Capacity before cutting buffers", "icon": "warning", "tone": "bad"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "A buffer holds 2,400 units and demand is 1,200 a day. How many days of inventory is "
                    "that?",
        "options": ["Half a day", "2 days", "1,200 days"],
        "correct": 1,
        "explanation": "Inventory days = units waiting ÷ daily demand = 2,400 ÷ 1,200 = 2 days.",
        "q_script": "Cek singkat. Satu bufer berisi dua ribu empat ratus unit, permintaan seribu dua ratus "
                    "sehari. Berapa hari stok itu? Ambil beberapa detik.",
        "a_script": "Dua hari. Bagi unit menunggu dengan permintaan harian. Itu tepat dua hari produksi.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "Rahul finds 2,000 boxes waiting at test. What should the team do FIRST?",
        "options": ["Buy another tester right away", "Confirm the cause: capacity, downtime, firmware or batch release",
                    "Cut the buffer in half to force flow"],
        "correct": 1,
        "explanation": "A map shows where to look, not why. Confirm the mechanism first; buying a tester or "
                       "cutting the buffer blindly may fix nothing, or starve the line.",
        "q_script": "Satu lagi, kali ini skenario. Rahul temukan dua ribu kotak menunggu uji. Apa yang harus "
                    "tim lakukan dulu? Coba pikirkan.",
        "a_script": "Pastikan sebab dulu. Bisa kapasitas, mesin mati, firmware, atau rilis lot besar. Beli "
                    "penguji atau potong bufer asal bisa sia-sia, atau bikin lini kehabisan bahan.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
