"""elimination_of_waste in Indonesian, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Indonesian neural female voice (id-ID-GadisNeural).

  bash tools/build_hindi.sh elimination_of_waste_id --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "ew_id"
NAME = "elimination_of_waste_id"
LANG = "id"
VOICE = "id-ID-GadisNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Indonesian script for the voice. Longest first.
SPOKEN = {
    "Elimination of Waste": "eliminesyen of weist",
    "TIMWOODS": "tim wuds",
    "Pareto": "Pareto",
    "Gemba": "Gemba",
    "Muda": "Muda",
    "ECRS": "e ce er es",
    "FMEA": "ef em e a",
    "SOP": "es o pe",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Tiap bulan, seribu lima ratus soundbar kembali untuk kerja ulang. Perbaikannya empat "
    "puluh dua rupee per unit. Tak ada yang menghitungnya. Familiar? Kini Anda belajar "
    "Elimination of Waste: cara menemukan kerja yang tak mau dibayar pelanggan, menghapus "
    "penyebabnya, dan membuktikan hasilnya. Kita ikuti Deepak, manajer lini soundbar."
)
OUTRO_SCRIPT = (
    "Jadi, ingat tiga hal. Pemborosan adalah apa pun yang tak mau dibayar pelanggan, tapi "
    "bukan cek keselamatan atau kualitas. Temukan dengan fakta di Gemba, bukan opini. Hapus "
    "penyebabnya, buktikan hasilnya, pertahankan. Tugas minggu ini: telusuri lini Anda tiga "
    "puluh menit, catat tiga pemborosan sebagai fakta. Kerja bagus. Berikutnya, Anda belajar "
    "FMEA, failure mode and effects analysis."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Waste Really Is",
        "points": [("Uses resources, adds no customer value", "Pemborosan adalah aktivitas"),
                   ("Not one-time cost cutting", "bukan sekadar potong biaya"),
                   ("Remove the cause, prevent it returning", "hapus akar penyebabnya")],
        "example": "Deepak's line: 1,500 soundbars reworked every month.",
        "example_cue": "Di lini Deepak",
        "script": "Mulai dari definisi. Pemborosan adalah aktivitas yang memakai waktu, ruang, bahan atau "
                  "tenaga, tapi tak menambah nilai bagi pelanggan. Ini bukan sekadar potong biaya sekali "
                  "jalan. Temukan pemborosan, hapus akar penyebabnya, cegah ia kembali. Di lini Deepak, "
                  "seribu lima ratus soundbar dikerjakan ulang tiap bulan. Jadi, mana nilai, mana "
                  "pemborosan?",
    },
    {
        "key": "p02", "num": 2, "title": "The Value Test",
        "points": [("Changes the product", "Ia mengubah produk"),
                   ("The customer would pay for it", "Pelanggan mau membayar"),
                   ("Done right, the first time", "dikerjakan benar sejak awal"),
                   ("Else: necessary, or pure waste", "Sisanya perlu")],
        "example": "Fitting the speaker: value. Re-fitting it after a rattle: pure waste.",
        "example_cue": "Memasang speaker",
        "script": "Pakai uji nilai sederhana. Aktivitas menambah nilai hanya jika tiga hal benar. Ia "
                  "mengubah produk. Pelanggan mau membayar perubahan itu. Dan dikerjakan benar sejak awal. "
                  "Sisanya perlu, seperti cek hukum, atau murni pemborosan. Memasang speaker itu nilai. "
                  "Memasang ulang karena berderak, itu pemborosan. Berapa banyak hari Anda lolos uji itu?",
    },
    {
        "key": "p03", "num": 3, "title": "Why It Matters",
        "points": [("Faster flow, shorter lead time", "kerja mengalir lebih cepat"),
                   ("Fewer defects and less rework", "Cacat lebih sedikit"),
                   ("Capacity released, no new spend", "Orang, mesin, ruang"),
                   ("Ideas from the people doing the work", "tim Anda bisa")],
        "example": "Deepak's target: free capacity for a new model, without adding a shift.",
        "example_cue": "Deepak butuh ruang",
        "script": "Untuk apa? Pemborosan menyembunyikan kapasitas. Hapus, maka kerja mengalir lebih cepat, "
                  "lead time menyusut. Cacat lebih sedikit, berarti kerja ulang dan retur berkurang. Orang, "
                  "mesin, ruang dan uang jadi lega, tanpa investasi baru. Dan tim Anda bisa memakai ide "
                  "mereka. Deepak butuh ruang untuk model baru, tanpa tambah shift. Dari mana kapasitas "
                  "Anda?",
    },
    {
        "key": "p04", "num": 4, "title": "Three Guardrails",
        "points": [("Safety and quality checks aren't waste", "Jangan sebut cek keselamatan"),
                   ("Don't push waste onto someone else", "Jangan lempar pemborosan"),
                   ("People are never the waste", "orang tak pernah")],
        "example": "The final audio test stays. It protects the customer.",
        "example_cue": "Di lini Deepak",
        "script": "Sebelum memangkas, ada tiga pagar. Jangan sebut cek keselamatan atau kualitas "
                  "pemborosan, tanpa izin kajian risiko. Jangan lempar pemborosan ke shift lain, pemasok "
                  "atau pelanggan. Memindahkan bukan menghapus. Dan orang tak pernah jadi pemborosan. "
                  "Keahlian tak terpakai, iya. Di lini Deepak, tes audio akhir tetap, demi pelanggan. Jadi, "
                  "apa yang dicari?",
    },
    {
        "key": "p05", "num": 5, "title": "The Eight Wastes",
        "points": [("Transport, inventory, motion, waiting", "Transportasi, persediaan"),
                   ("Overproduction, overprocessing", "produksi berlebih"),
                   ("Defects, unused skills", "cacat dan keahlian tak terpakai")],
        "example": "Remember them as TIMWOODS.",
        "example_cue": "Ingat sebagai TIMWOODS",
        "script": "Lean membagi pemborosan jadi delapan jenis, yang dibahas lagi di pelajaran Muda. "
                  "Transportasi, persediaan, gerakan dan menunggu. Lalu produksi berlebih, dan proses "
                  "berlebih, yaitu melebihi kebutuhan pelanggan. Terakhir, cacat dan keahlian tak terpakai. "
                  "Ingat sebagai TIMWOODS. Semuanya ada di tiap lini, termasuk lini Anda. Kuncinya "
                  "melihatnya di lini sendiri. Caranya?",
    },
    {
        "key": "p06", "num": 6, "title": "The Waste Walk",
        "points": [("Go to the gemba during normal work", "Pergi ke Gemba"),
                   ("Record facts, never blame", "Catat fakta"),
                   ("Where, what, how long, how often", "Catat di mana")],
        "example": "Fact: “Four operators waited 12 minutes for missing grilles.” Opinion: “Stores is always "
                   "late.”",
        "example_cue": "Bandingkan dua ini",
        "script": "Lakukan waste walk. Pergi ke Gemba saat produksi normal, bukan saat kunjungan. Catat "
                  "fakta, jangan salahkan orang. Catat di mana, produk apa, berapa lama dan seberapa "
                  "sering. Amati orang, part dan dokumen. Bandingkan dua ini. Empat operator menunggu dua "
                  "belas menit karena grille kurang. Atau, gudang selalu telat. Hanya yang pertama "
                  "menunjukkan di mana dan seberapa besar. Mana yang bisa Anda perbaiki?",
    },
    {
        "key": "p07", "num": 7, "title": "What Deepak Found",
        "points": [("Waiting for late kits", "Operator menunggu"),
                   ("Reaching and walking for tools", "menjangkau dan berjalan"),
                   ("A duplicate barcode scan", "barcode yang sama"),
                   ("Rework: buzzing soundbars", "yang terbesar")],
        "example": "Rework was the biggest: 1,500 buzzing soundbars a month.",
        "example_cue": "yang terbesar",
        "script": "Dalam satu jam, tim Deepak mengisi satu halaman. Operator menunggu kit yang telat. "
                  "Mereka menjangkau dan berjalan ambil obeng tiap siklus. Packing memindai barcode yang "
                  "sama dua kali, di dua sistem. Tapi yang terbesar adalah kerja ulang. Seribu lima ratus "
                  "soundbar sebulan gagal tes dengung, dan kembali ke meja perbaikan. Bagaimana mengukur "
                  "waktu bernilai?",
    },
    {
        "key": "p08", "num": 8, "title": "Measure the Flow",
        "points": [("Flow efficiency = value time ÷ lead time", "Flow efficiency adalah"),
                   ("18 min of value in 240 min", "delapan belas menit"),
                   ("Only 7.5% of the time adds value", "tujuh setengah")],
        "example": "A soundbar spends 4 hours in the plant. Only 18 minutes change it.",
        "example_cue": "Soundbar berada",
        "script": "Beri angka. Flow efficiency adalah waktu bernilai tambah, dibagi total lead time. "
                  "Soundbar berada empat jam di pabrik Deepak. Hanya delapan belas menit yang benar-benar "
                  "mengubahnya. Itu flow efficiency tujuh setengah persen. Sisanya menunggu, pindah, cek "
                  "atau perbaikan. Jangan panik. Itu wajar di awal. Tapi pemborosan mana yang diserang "
                  "dulu?",
    },
    {
        "key": "p09", "num": 9, "title": "Find the Root Cause",
        "points": [("Pareto: pick the biggest loss", "Pakai Pareto"),
                   ("Ask why, with evidence", "Lalu tanya kenapa"),
                   ("Fix the cause, not the symptom", "Perbaiki penyebab")],
        "example": "Root cause: no fixed route for the speaker wire, so it touched the cone.",
        "example_cue": "Kabel tak punya",
        "script": "Pakai Pareto, pilih kerugian terbesar dulu. Bagi Deepak, itu kerja ulang. Lalu tanya "
                  "kenapa, dengan bukti. Kenapa soundbar berdengung? Kabel speaker menyentuh cone. Kenapa? "
                  "Kabel tak punya jalur tetap, jadi tiap operator memasangnya beda. Itu penyebab proses, "
                  "bukan orang ceroboh. Perbaiki penyebab, bukan gejala. Tindakan Anda?",
    },
    {
        "key": "p10", "num": 10, "title": "Countermeasures: ECRS",
        "points": [("Eliminate the unnecessary", "Hapus yang tak perlu"),
                   ("Combine tasks or checks", "Gabungkan tugas"),
                   ("Rearrange sequence or layout", "Atur ulang"),
                   ("Simplify what's left", "Sederhanakan")],
        "example": "A wire-routing clip, kit carts at the line, one scan instead of two.",
        "example_cue": "Tim Deepak memilih",
        "script": "Pikirkan ECRS. Hapus yang tak perlu. Gabungkan tugas atau cek yang sejalan. Atur ulang "
                  "urutan atau tata letak. Sederhanakan sisanya, dan buat visual. Tim Deepak memilih tiga "
                  "perubahan. Klip kecil agar kabel speaker hanya satu jalur. Kereta kit dikirim ke lini "
                  "tiap jam. Dan satu scan di packing, bukan dua. Huruf ECRS mana yang cocok untuk "
                  "masing-masing?",
    },
    {
        "key": "p11", "num": 11, "title": "The Cost of Defects",
        "points": [("Internal: scrap, rework, retest", "Kegagalan internal"),
                   ("External: returns, warranty, freight", "Kegagalan eksternal"),
                   ("Every repair hides more waste", "Tiap perbaikan")],
        "example": "Rework: ₹42 per soundbar, 1,500 a month.",
        "example_cue": "Tiap kerja ulang",
        "script": "Cacat, pemborosan termahal. Kegagalan internal: scrap, kerja ulang, tes ulang, lini "
                  "berhenti. Kegagalan eksternal: retur, klaim garansi, kiriman darurat. Tiap perbaikan "
                  "menyembunyikan pemborosan lain: penanganan, menunggu, dokumen. Soundbar berdengung "
                  "dibuka, diatur, dites dan dicatat lagi. Tiap kerja ulang di lini Deepak empat puluh dua "
                  "rupee. Seribu lima ratus sebulan, cepat menumpuk. Klip berhasil?",
    },
    {
        "key": "p12", "num": 12, "title": "The Results",
        "points": [("Rework: 1,500 down to 300 a month", "Kerja ulang turun"),
                   ("First pass yield up to 99%", "First pass yield"),
                   ("Reaching for tools: 22 s down to 13 s", "menjangkau alat")],
        "example": "Same people, same shift. Room for the new model.",
        "example_cue": "Orang sama",
        "script": "Berhasil, setelah uji empat minggu. Kerja ulang turun dari seribu lima ratus ke tiga "
                  "ratus soundbar sebulan. First pass yield jadi sembilan puluh sembilan persen. Dengan "
                  "kereta kit dan alat dekat, menjangkau alat turun dari dua puluh dua detik ke tiga belas "
                  "per siklus. Orang sama, shift sama, ada ruang model baru. Nilai uangnya?",
    },
    {
        "key": "p13", "num": 13, "title": "Proving the Money",
        "points": [("Savings = avoided cost − cost of the fix", "Penghematan adalah"),
                   ("Separate hard savings from capacity", "Pisahkan penghematan nyata"),
                   ("Finance confirms the numbers", "Finance harus mengonfirmasi")],
        "example": "1,200 fewer reworks × ₹42 × 12 months ≈ ₹6 lakh. Minus ₹1.2 lakh for the fix: ≈ ₹4.8 "
                   "lakh net.",
        "example_cue": "Seribu dua ratus",
        "script": "Penghematan adalah biaya dihindari, minus biaya perbaikan. Seribu dua ratus kerja ulang "
                  "lebih sedikit sebulan, kali empat puluh dua rupee, setahun. Sekitar enam lakh rupee. "
                  "Klip, kereta, sistem sekitar satu koma dua lakh. Untung bersih tahun pertama sekitar "
                  "empat koma delapan lakh. Pisahkan penghematan nyata dan kapasitas lega. Finance harus "
                  "mengonfirmasi. Cara agar bertahan?",
    },
    {
        "key": "p14", "num": 14, "title": "Make It Stick",
        "points": [("Update SOP, layout, training", "Perbarui SOP"),
                   ("Daily board: target, actual, gap, action", "Papan harian"),
                   ("Audit at 7, 30 and 90 days", "Audit di hari tujuh")],
        "example": "Deepak's day-30 audit: one shift had stopped using the clip. Fixed the same day.",
        "example_cue": "Di hari tiga puluh",
        "script": "Jadikan cara baru normal. Perbarui SOP, tata letak dan pelatihan. Papan harian memuat "
                  "target, aktual, gap dan tindakan, dengan pemilik. Audit di hari tujuh, tiga puluh dan "
                  "sembilan puluh, karena penyimpangan diam-diam. Di hari tiga puluh, satu shift berhenti "
                  "pakai klip. Tim Deepak menemukannya, dan memperbaikinya hari itu. Audit Anda tahu?",
    },
    {
        "key": "p15", "num": 15, "title": "Your 30-Day Plan",
        "points": [("Days 1–7: pick a product, walk, map", "Di minggu pertama"),
                   ("Days 8–18: Pareto, root cause, pilot", "Sebelas hari berikutnya"),
                   ("Days 19–30: measure, standardize, audit", "Dua belas hari terakhir")],
        "example": "Then share it: other lines copy what worked, after checking it fits.",
        "example_cue": "Lalu bagikan",
        "script": "Ini rencana tiga puluh hari, siap dimulai. Di minggu pertama, pilih satu keluarga "
                  "produk, jalani Gemba, petakan alurnya. Sebelas hari berikutnya, pakai Pareto, cari akar "
                  "penyebab, jalankan pilot kecil. Dua belas hari terakhir, ukur hasil, perbarui standar, "
                  "dan audit. Lalu bagikan, agar lini lain meniru. Produk mana yang Anda telusuri dulu?",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "No customer value", "icon": "trash", "tone": "bad", "with": 0},
        {"label": "Not one-off cuts", "icon": "calendar", "with": 1},
        {"label": "Remove the cause", "icon": "key", "tone": "good", "with": 2}],
        "then": {"type": "stat", "value": 1500, "icon": "wave", "label": "soundbars reworked every month",
                 "unit": "Deepak's line", "with": "example"}},
    "p02": {"type": "steps", "items": [
        {"label": "Changes the product", "with": 0},
        {"label": "Customer would pay", "with": 1},
        {"label": "Right first time", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Re-fit after a rattle", "sub": "Pure waste", "icon": "wrench", "tone": "bad", "with": "example"},
            {"label": "Fit the speaker", "sub": "Value", "icon": "wave", "tone": "good", "with": "example"}]}},
    "p03": {"type": "icons", "items": [
        {"label": "Faster flow", "icon": "chartDown", "with": 0},
        {"label": "Fewer defects", "icon": "check", "with": 1},
        {"label": "Capacity freed", "icon": "box", "with": 2},
        {"label": "People's ideas", "icon": "person", "tone": "good", "with": 3}]},
    "p04": {"type": "icons", "items": [
        {"label": "Keep safety & quality checks", "icon": "shield", "tone": "good", "with": 0},
        {"label": "Don't shift waste", "icon": "sequence", "with": 1},
        {"label": "People aren't waste", "icon": "person", "with": 2}]},
    "p05": {"type": "icons", "items": [
        {"label": "Transport", "icon": "sequence", "with": 0},
        {"label": "Inventory", "icon": "stack", "with": 0},
        {"label": "Motion", "icon": "walk", "with": 0},
        {"label": "Waiting", "icon": "clock", "with": 0},
        {"label": "Overproduction", "icon": "box", "with": 1},
        {"label": "Overprocessing", "icon": "gear", "with": 1},
        {"label": "Defects", "icon": "cross", "with": 2},
        {"label": "Unused skills", "icon": "person", "with": 2}]},
    "p06": {"type": "flow", "items": [
        {"label": "Normal production", "icon": "walk", "with": 0},
        {"label": "Facts, no blame", "icon": "clipboard", "with": 1},
        {"label": "Where · how long · how often", "icon": "clock", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "“Stores is always late”", "sub": "Opinion", "icon": "cross", "tone": "bad", "with": "example"},
            {"label": "“4 waited 12 min for grilles”", "sub": "Fact", "icon": "check", "tone": "good", "with": "example"}]}},
    "p07": {"type": "icons", "items": [
        {"label": "Late kits", "icon": "clock", "tone": "bad", "with": 0},
        {"label": "Reaching for tools", "icon": "walk", "tone": "bad", "with": 1},
        {"label": "Double scan", "icon": "barcode", "tone": "bad", "with": 2},
        {"label": "Buzzing soundbars", "icon": "wave", "tone": "bad", "with": 3}]},
    "p08": {"type": "compare", "before": {"label": "Lead time", "value": 240}, "after": {"label": "Value-added", "value": 18},
            "unit": "minutes per soundbar", "note": "Flow efficiency 7.5%", "with": 1},
    "p09": {"type": "steps", "items": [
        {"label": "Soundbars buzz", "with": 1},
        {"label": "Wire touches the cone", "with": 1},
        {"label": "No fixed wire route", "with": "example"}]},
    "p10": {"type": "steps", "items": [
        {"label": "Eliminate", "with": 0}, {"label": "Combine", "with": 1},
        {"label": "Rearrange", "with": 2}, {"label": "Simplify", "with": 3}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Wire-routing clip", "icon": "shape", "tone": "good", "with": "example"},
            {"label": "Hourly kit carts", "icon": "box", "with": "example"},
            {"label": "One scan, not two", "icon": "barcode", "with": "example"}]}},
    "p11": {"type": "icons", "items": [
        {"label": "Internal", "sub": "Scrap, rework, retest", "icon": "trash", "tone": "bad", "with": 0},
        {"label": "External", "sub": "Returns, warranty", "icon": "box", "tone": "bad", "with": 1},
        {"label": "Hidden", "sub": "Handling, waiting, paperwork", "icon": "clock", "tone": "bad", "with": 2}],
        "then": {"type": "stat", "value": 42, "prefix": "₹", "icon": "wrench", "label": "per rework",
                 "unit": "1,500 reworks a month", "with": "example"}},
    "p12": {"type": "compare", "before": {"label": "Before", "value": 1500}, "after": {"label": "After", "value": 300},
            "unit": "soundbars reworked a month", "note": "FPY 99% · tool reach 22 s → 13 s", "with": 0},
    "p13": {"type": "stat", "value": 4.8, "decimals": 1, "prefix": "₹", "suffix": " lakh", "icon": "chartUp",
            "label": "net benefit, first year", "unit": "₹6 lakh avoided − ₹1.2 lakh for the fix", "with": "example"},
    "p14": {"type": "timeline", "items": [
        {"label": "Standard updated", "sub": "Day 0", "icon": "clipboard", "with": 0},
        {"label": "Audit", "sub": "Day 7", "icon": "search", "with": 2},
        {"label": "Drift caught", "sub": "Day 30", "icon": "warning", "with": "example"},
        {"label": "Audit", "sub": "Day 90", "icon": "check", "tone": "good", "with": 2}]},
    "p15": {"type": "timeline", "items": [
        {"label": "Walk and map", "sub": "Days 1–7", "icon": "walk", "with": 0},
        {"label": "Cause and pilot", "sub": "Days 8–18", "icon": "search", "with": 1},
        {"label": "Prove and hold", "sub": "Days 19–30", "icon": "check", "tone": "good", "with": 2}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "A product spends 300 minutes in the plant, but only 30 minutes change it. What is the "
                    "flow efficiency?",
        "options": ["10%", "30%", "90%"],
        "correct": 0,
        "explanation": "Flow efficiency = value-added time ÷ total lead time = 30 ÷ 300 = 10%. The other 90% is "
                       "waiting, moving, checking or fixing.",
        "q_script": "Cek cepat. Sebuah produk berada tiga ratus menit di pabrik. Hanya tiga puluh menit "
                    "mengubahnya. Berapa flow efficiency-nya? Pikirkan sejenak.",
        "a_script": "Sepuluh persen. Bagi waktu bernilai tambah dengan total lead time. Sisanya menunggu, "
                    "pindah, cek atau perbaikan.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "To cut cycle time, a team proposes removing the final audio test. What should happen?",
        "options": ["Remove it: tests don't change the product",
                    "Keep it unless a risk review approves, and cut the defects it catches",
                    "Move the test to the customer's site"],
        "correct": 1,
        "explanation": "Required quality checks aren't waste to cut on a whim. Keep the test unless a risk "
                       "review approves a change, and attack the defects behind it. Moving it to the customer "
                       "only shifts the waste.",
        "q_script": "Satu lagi, skenario. Untuk memangkas cycle time, tim ingin menghapus tes audio akhir. "
                    "Apa yang harus terjadi? Coba pikirkan.",
        "a_script": "Tes tetap, kecuali disetujui kajian risiko. Lalu serang cacat temuannya. Melemparnya ke "
                    "pelanggan cuma menggeser pemborosan.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
