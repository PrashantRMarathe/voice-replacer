"""burn_down_chart in Indonesian, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Indonesian neural female voice (id-ID-GadisNeural).

  bash tools/build_hindi.sh burn_down_chart_id --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "bd_id"
NAME = "burn_down_chart_id"
LANG = "id"
VOICE = "id-ID-GadisNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Indonesian script for the voice. Longest first.
SPOKEN = {
    "Cycle Time Study": "saikel taim stadi",
    "Burn Down Chart": "bern daun cart",
    "Kaizen": "Kaizen",
    "RF": "er ef",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Bulan lalu, truk berangkat dengan kurang delapan puluh router. Tak ada yang menduga, "
    "sampai Jumat sore. Pernah mengalaminya? Di pelajaran ini, Anda akan belajar Burn Down "
    "Chart. Anda akan memantau sisa pekerjaan, dan melihat keterlambatan di hari kedua, bukan "
    "hari kelima, lalu memulihkannya. Kita ikuti Sneha, supervisor produksi di lini router "
    "Wi-Fi, saat ia memastikan itu tak terulang."
)
OUTRO_SCRIPT = (
    "Jadi, tiga hal untuk diingat. Gambar garis ideal dulu, dan jangan digambar ulang agar "
    "tampak lebih baik. Hitung hanya pekerjaan yang benar-benar selesai dan baik. Dan saat "
    "garis naik di atas ideal, bertindak hari itu juga, dengan pemilik. Tugas Anda minggu "
    "ini: pilih satu pekerjaan bertenggat, dan gambar burn-down chart-nya sebelum shift "
    "besok. Kerja bagus, pelajaran selesai. Berikutnya, Anda akan belajar Cycle Time Study."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What a Burn-Down Shows",
        "points": [("Work left vs time available", "berapa sisa pekerjaan"),
                   ("Up: work remaining. Across: time", "Sumbu tegak"),
                   ("The line falls toward zero", "garisnya harus turun")],
        "example": "Sneha's chart: a whiteboard beside the line, visible to every shift.",
        "example_cue": "Sneha menggambarnya",
        "script": "Begini idenya. Grafik burn-down menunjukkan berapa sisa pekerjaan, dibanding waktu yang "
                  "Anda punya. Sumbu tegak adalah sisa pekerjaan. Sumbu datar adalah waktu. Saat tim "
                  "menyelesaikan pekerjaan, garisnya harus turun menuju nol. Itu saja. Sederhana, tapi "
                  "ampuh. Sneha menggambarnya di papan tulis di samping lini, agar tiap shift bisa "
                  "melihatnya. Jadi kenapa Lean suka grafik sesederhana ini?",
    },
    {
        "key": "p02", "num": 2, "title": "Why Lean Uses It",
        "points": [("A target becomes a visible path", "mengubah target jadi jalur"),
                   ("See a gap while it's small", "Anda melihat gap"),
                   ("Focus on the constraint", "memfokuskan orang")],
        "example": "Last month: only a due date. The gap showed up on Friday afternoon.",
        "example_cue": "Bulan lalu, Sneha",
        "script": "Karena ia mengubah target jadi jalur yang terlihat. Tanggal jatuh tempo saja tak berkata "
                  "apa-apa, sampai terlewat. Burn-down menunjukkan tiap hari apakah Anda sesuai jalur. Anda "
                  "melihat gap selagi masih kecil. Dan Anda bisa memfokuskan orang pada satu kendala yang "
                  "menghambat penyelesaian. Bulan lalu, Sneha hanya punya tanggal jatuh tempo. Ia menemukan "
                  "gap pada hari Jumat. Berapa nilai dua hari ekstra bagi Anda?",
    },
    {
        "key": "p03", "num": 3, "title": "What It's For",
        "points": [("Remaining work visible to everyone", "membuat sisa pekerjaan terlihat"),
                   ("Actual progress vs required pace", "Ia membandingkan kemajuan nyata"),
                   ("Catch delays early", "Ia menangkap keterlambatan lebih awal"),
                   ("Recovery backed by facts", "mendukung tindakan pemulihan")],
        "example": "The goal: every planned unit reaches zero by the due date.",
        "example_cue": "Tujuannya sederhana",
        "script": "Jadi apa manfaat burn-down bagi Anda? Ia membuat sisa pekerjaan terlihat oleh seluruh "
                  "tim, bukan hanya perencana. Ia membandingkan kemajuan nyata dengan laju yang perlu. Ia "
                  "menangkap keterlambatan lebih awal, selagi pemulihan masih murah. Dan ia mendukung "
                  "tindakan pemulihan dengan fakta, bukan perasaan. Tujuannya sederhana. Tiap unit yang "
                  "direncanakan capai nol sebelum jatuh tempo. Mari lihat grafiknya.",
    },
    {
        "key": "p04", "num": 4, "title": "The Five Elements",
        "points": [("Axes: work remaining, time", "Sumbu tegak"),
                   ("Ideal line: the pace you need", "Garis ideal"),
                   ("Actual line: what really happened", "Garis aktual"),
                   ("Gap: actual minus ideal", "gap adalah")],
        "example": "Sneha tracks routers still waiting to finish, day by day.",
        "example_cue": "Sneha memantau router",
        "script": "Burn-down punya lima bagian. Sumbu tegak adalah sisa pekerjaan, dalam unit, cacat, "
                  "tindakan, atau jam. Sumbu datar adalah waktu, dalam shift, hari, atau minggu. Garis "
                  "ideal adalah laju yang dibutuhkan. Garis aktual adalah yang terjadi. Dan gap adalah "
                  "jarak di antara keduanya. Sneha memantau router yang belum selesai, hari demi hari. Unit "
                  "apa yang Anda hitung di lini Anda?",
    },
    {
        "key": "p05", "num": 5, "title": "Sneha's Challenge",
        "points": [("1,000 routers in work in progress", "Seribu router"),
                   ("5 working days to the truck", "Truk berangkat"),
                   ("Remaining = planned − completed", "Sisa pekerjaan sama dengan")],
        "example": "Day 0: nothing completed, 1,000 routers remaining.",
        "example_cue": "Di hari nol",
        "script": "Ini tantangan Sneha bulan ini. Seribu router tertahan sebagai barang setengah jadi. "
                  "Masih perlu tes akhir dan pengemasan, dan hanya unit baik yang dihitung. Truk berangkat "
                  "dalam lima hari kerja. Hitungannya sederhana. Sisa pekerjaan sama dengan total rencana, "
                  "dikurangi yang sudah selesai. Di hari nol, belum ada yang selesai, jadi seribu semuanya "
                  "tersisa. Bisa tebak laju yang ia butuhkan tiap hari?",
    },
    {
        "key": "p06", "num": 6, "title": "The Ideal Burn Rate",
        "points": [("Rate = total work ÷ periods", "total pekerjaan dibagi"),
                   ("1,000 ÷ 5 = 200 a day", "Dua ratus per hari"),
                   ("Draw it first, never redraw it", "Gambar sebelum")],
        "example": "Ideal line: 1,000 → 800 → 600 → 400 → 200 → 0",
        "example_cue": "Jadi garis idealnya",
        "script": "Laju burn ideal adalah total pekerjaan dibagi periode yang Anda punya. Bagi Sneha, itu "
                  "seribu router dalam lima hari. Dua ratus per hari. Jadi garis idealnya turun ke nol "
                  "dalam lima langkah sama. Garis lurus itu rencananya. Gambar sebelum kerja dimulai, dan "
                  "jangan digambar ulang agar tampak lebih baik. Jika rencana digeser, gap tersembunyi. "
                  "Nah, apa yang terjadi setelah dua hari?",
    },
    {
        "key": "p07", "num": 7, "title": "Day Two: Finding the Gap",
        "points": [("Completed: 320", "Timnya sudah menyelesaikan"),
                   ("Remaining: 680. Ideal: 600", "Jadi enam ratus delapan puluh"),
                   ("Gap: 80 behind plan", "Gap-nya"),
                   ("Three days to recover, quality intact", "Ia punya tiga hari")],
        "example": "Spotted on Tuesday, not Friday.",
        "example_cue": "ia tahu di hari Selasa",
        "script": "Di akhir hari kedua, Sneha memperbarui grafiknya. Timnya sudah menyelesaikan tiga ratus "
                  "dua puluh router. Jadi enam ratus delapan puluh tersisa. Tapi menurut garis ideal, enam "
                  "ratus harus tersisa. Gap-nya delapan puluh router di belakang rencana. Apakah itu "
                  "bencana? Bukan, tapi itu sinyal. Ia punya tiga hari untuk memulihkannya, tanpa korbankan "
                  "kualitas. Dan ia tahu di hari Selasa, bukan Jumat.",
    },
    {
        "key": "p08", "num": 8, "title": "Reading the Lines",
        "points": [("Above ideal: behind. Find the constraint", "garis aktual berada di atas"),
                   ("Below ideal: ahead. Confirm quality", "Jika di bawah"),
                   ("Ahead with bad units isn't ahead", "Lebih cepat dengan unit buruk")],
        "example": "Sneha's line sits above the ideal. What's stopping routers from finishing?",
        "example_cue": "Garis Sneha di atas",
        "script": "Jadi bagaimana membaca garisnya? Jika garis aktual berada di atas ideal, sisa pekerjaan "
                  "lebih banyak dari rencana. Cari kendalanya, dan tetapkan tindakan pemulihan. Jika di "
                  "bawah, Anda lebih cepat. Bagus, tapi pastikan kualitas, dan pertahankan lajunya. Lebih "
                  "cepat dengan unit buruk sama sekali bukan lebih cepat. Garis Sneha di atas. Jadi "
                  "pertanyaannya sederhana. Apa yang menghambat router selesai? Apa yang akan Anda cek "
                  "dulu?",
    },
    {
        "key": "p09", "num": 9, "title": "Flat Lines & Reaching Zero",
        "points": [("Flat line: nothing closed", "Garis datar berarti"),
                   ("Check stoppage, owner, data", "Jadi cek penghentian"),
                   ("At zero: verify, then close", "saat garis mencapai nol")],
        "example": "Wednesday: Sneha's line went flat for a whole shift.",
        "example_cue": "Hari Rabu",
        "script": "Dua pola lagi penting. Garis datar berarti tak ada yang selesai. Entah kerja berhenti, "
                  "atau tak ada yang memperbarui grafik. Kadang keduanya. Jadi cek penghentian, cek "
                  "pemiliknya, dan cek datanya. Dan saat garis mencapai nol? Jangan hanya merayakan. "
                  "Pastikan tiap unit memenuhi kriteria penerimaan, lalu tutup secara resmi. Hari Rabu, "
                  "garis Sneha datar selama satu shift penuh. Bisa tebak kenapa?",
    },
    {
        "key": "p10", "num": 10, "title": "The Daily Review",
        "points": [("Update and compare", "Perbarui, dengan mencatat"),
                   ("Explain the main cause", "Jelaskan penyebab utama"),
                   ("Act: an owner and a due time", "Bertindak, dengan pemilik"),
                   ("Confirm at the next update", "Lalu pastikan")],
        "example": "Sneha runs the review in 10 minutes, at the start of every shift.",
        "example_cue": "Sneha melakukannya",
        "script": "Sebelum kita tahu, ini kebiasaan yang menangkapnya. Grafik hanya membantu jika ditinjau "
                  "dengan cara sama tiap hari. Perbarui, dengan mencatat yang selesai dan menghitung ulang "
                  "sisanya. Bandingkan aktual dengan ideal. Jelaskan penyebab utama gap yang buruk. "
                  "Bertindak, dengan pemilik dan batas waktu. Lalu pastikan, di pembaruan berikutnya, "
                  "garisnya kembali turun. Sneha melakukannya sepuluh menit, di awal tiap shift. Anda bisa?",
    },
    {
        "key": "p11", "num": 11, "title": "Sneha's Recovery",
        "points": [("Constraint: one RF tester down", "Satu stasiun tes RF"),
                   ("Second tester, priority staffing", "Seorang teknisi menyalakan"),
                   ("One named owner updates the chart", "Ia menunjuk satu pemilik")],
        "example": "Friday: zero routers remaining, a few hours before the truck.",
        "example_cue": "Hari Jumat",
        "script": "Jadi inilah arti garis datar hari Rabu. Satu stasiun tes RF sedang dikalibrasi. Router "
                  "menumpuk di depannya. Dan tak ada yang memperbarui grafik, karena tak ada yang ditunjuk. "
                  "Sneha memperbaiki keduanya. Seorang teknisi menyalakan penguji kedua, dan tes mendapat "
                  "prioritas tenaga. Ia menunjuk satu pemilik untuk memperbarui grafik pada jam tetap. Hari "
                  "Jumat, garisnya menyentuh nol, beberapa jam sebelum truk. Di mana lagi Anda bisa "
                  "memakainya?",
    },
    {
        "key": "p12", "num": 12, "title": "Where to Use It",
        "points": [("A clear start, a clear finish, a deadline", "saat pekerjaan punya"),
                   ("Production: work in progress, recovery", "Habiskan barang setengah jadi"),
                   ("Quality: critical defects to zero", "Tutup tiap cacat kritis"),
                   ("Maintenance and kaizen actions", "Selesaikan tindakan perawatan")],
        "example": "Sneha's quality team now burns down open defects to zero before shipment.",
        "example_cue": "Tim kualitas Sneha",
        "script": "Burn-down bukan hanya untuk produksi. Pakailah saat pekerjaan punya jumlah awal yang "
                  "jelas, akhir yang jelas, dan tenggat. Habiskan barang setengah jadi sebelum changeover. "
                  "Pulihkan kekurangan sebelum batas pengiriman. Tutup tiap cacat kritis sebelum dikirim. "
                  "Selesaikan tindakan perawatan terbuka, atau tugas Kaizen, sebelum tinjauan. Tim kualitas "
                  "Sneha kini juga membuat burn-down cacat terbuka. Apa yang punya tenggat di lantai Anda "
                  "minggu ini?",
    },
    {
        "key": "p13", "num": 13, "title": "Honest Data",
        "points": [("One unit, a frozen starting quantity", "Pakai satu satuan"),
                   ("Define “complete” before you start", "Tetapkan persis kapan"),
                   ("Count only good output", "hitung hanya hasil")],
        "example": "Routers waiting for retest: not counted as complete.",
        "example_cue": "Hari Kamis",
        "script": "Grafik hanya sejujur datanya. Pakai satu satuan ukur dari awal sampai akhir. Bekukan "
                  "jumlah awal, kecuali perubahan lingkup disetujui. Tetapkan persis kapan sesuatu dihitung "
                  "selesai. Dan hitung hanya hasil yang memenuhi kualitas. Hari Kamis, tim Sneha ingin "
                  "menghitung router yang menunggu tes ulang. Ia menolak. Setengah jadi belum selesai, dan "
                  "unit gagal juga belum selesai. Apakah Anda akan menghitungnya?",
    },
    {
        "key": "p14", "num": 14, "title": "Common Mistakes",
        "points": [("Changing the starting quantity", "Mengubah jumlah awal"),
                   ("Late or irregular updates", "Pembaruan terlambat"),
                   ("Counting partial or rejected units", "Menghitung kerja sebagian"),
                   ("A chart with no actions", "grafik tanpa tindakan")],
        "example": "Sneha logs approved scope changes in a separate box beside her chart.",
        "example_cue": "Sneha mencatat perubahan",
        "script": "Waspadai kesalahan umum. Mengubah jumlah awal menyembunyikan gap asli. Pembaruan "
                  "terlambat berarti Anda bereaksi setelah keterlambatan membesar. Menghitung kerja "
                  "sebagian, atau unit ditolak, membuat kemajuan tampak lebih baik. Dan grafik tanpa "
                  "tindakan hanyalah laporan. Sneha mencatat perubahan lingkup yang disetujui di kotak lain "
                  "di samping grafiknya. Gap asli tetap terlihat. Kesalahan mana yang pernah Anda lihat?",
    },
    {
        "key": "p15", "num": 15, "title": "Strengths, Limits & Checklist",
        "points": [("Simple, fast, an early warning", "Burn-down itu sederhana"),
                   ("Won't find the root cause by itself", "ia tak menjelaskan"),
                   ("Define, confirm, calculate, name an owner", "ini daftar periksa Anda"),
                   ("Update, act, close only at zero", "Lalu perbarui")],
        "example": "Sneha pins this checklist beside every new chart.",
        "example_cue": "Sneha menempel daftar ini",
        "script": "Kesimpulannya? Burn-down itu sederhana, cepat dibaca, dan memperingatkan sebelum jatuh "
                  "tempo. Tapi ia tak menjelaskan akar penyebab sendiri. Dan ia bergantung pada pembaruan "
                  "yang jujur dan tepat waktu. Jadi ini daftar periksa Anda. Definisikan pekerjaan, dan "
                  "arti selesai. Pastikan jumlah awal dan tanggalnya. Hitung laju ideal, dan tunjuk "
                  "pemilik. Lalu perbarui, bertindak, dan tutup hanya di nol. Sneha menempel daftar ini di "
                  "samping tiap grafik baru.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Work left", "icon": "stack", "with": 0},
        {"label": "Time available", "icon": "clock", "with": 1},
        {"label": "Falls to zero", "icon": "chartDown", "tone": "good", "with": 2}]},
    "p02": {"type": "versus", "items": [
        {"label": "Only a due date", "sub": "Gap found on Friday", "icon": "calendar", "tone": "bad", "with": "example"},
        {"label": "A burn-down", "sub": "Gap seen while it's small", "icon": "chartDown", "tone": "good", "with": 1}]},
    "p03": {"type": "icons", "items": [
        {"label": "Visible to all", "icon": "search", "with": 0},
        {"label": "Actual vs pace", "icon": "scale", "with": 1},
        {"label": "Early warning", "icon": "warning", "with": 2},
        {"label": "Facts, not feelings", "icon": "clipboard", "with": 3}]},
    "p04": {"type": "icons", "items": [
        {"label": "Work remaining", "sub": "Vertical axis", "icon": "stack", "with": 0},
        {"label": "Time", "sub": "Horizontal axis", "icon": "calendar", "with": 0},
        {"label": "Ideal line", "icon": "chartDown", "with": 1},
        {"label": "Actual line", "icon": "pin", "with": 2},
        {"label": "Gap", "icon": "scale", "tone": "bad", "with": 3}]},
    "p05": {"type": "stat", "value": 1000, "icon": "box", "label": "routers in work in progress",
            "unit": "5 working days to the truck", "with": 0},
    "p06": {"type": "bars", "label": "", "note": "Ideal line: 200 fewer routers each day", "with": "example", "items": [
        {"label": "Day 0", "value": 1000, "with": "example"},
        {"label": "Day 1", "value": 800, "with": "example"},
        {"label": "Day 2", "value": 600, "with": "example"},
        {"label": "Day 3", "value": 400, "with": "example"},
        {"label": "Day 4", "value": 200, "with": "example"},
        {"label": "Day 5", "value": 0, "tone": "good", "with": "example"}]},
    "p07": {"type": "bars", "label": "", "note": "Routers remaining, end of day 2: 80 behind plan", "items": [
        {"label": "Ideal", "value": 600, "tone": "good", "with": 1},
        {"label": "Actual", "value": 680, "tone": "bad", "with": 1}]},
    "p08": {"type": "versus", "items": [
        {"label": "Above ideal", "sub": "Behind: find the constraint", "icon": "chartUp", "tone": "bad", "with": 0},
        {"label": "Below ideal", "sub": "Ahead: confirm quality", "icon": "chartDown", "tone": "good", "with": 1}]},
    "p09": {"type": "flow", "items": [
        {"label": "Flat line", "sub": "Nothing closed", "icon": "warning", "tone": "bad", "with": 0},
        {"label": "Stoppage? Owner? Data?", "icon": "search", "with": 1},
        {"label": "At zero: verify, close", "icon": "check", "tone": "good", "with": 2}]},
    "p10": {"type": "steps", "items": [
        {"label": "Update", "with": 0}, {"label": "Compare", "with": 0},
        {"label": "Explain", "with": 1}, {"label": "Act", "with": 2},
        {"label": "Confirm", "with": 3}]},
    "p11": {"type": "flow", "items": [
        {"label": "RF tester down", "icon": "test", "tone": "bad", "with": 0},
        {"label": "Second tester online", "icon": "wrench", "with": 1},
        {"label": "One chart owner", "icon": "person", "with": 2}],
        "then": {"type": "stat", "value": 0, "icon": "check", "label": "routers remaining on Friday",
                 "unit": "a few hours before the truck", "with": "example"}},
    "p12": {"type": "icons", "items": [
        {"label": "Work in progress", "icon": "box", "with": 1},
        {"label": "Shortfall recovery", "icon": "chartUp", "with": 1},
        {"label": "Critical defects", "icon": "warning", "with": 2},
        {"label": "Maintenance, kaizen", "icon": "wrench", "with": 3}]},
    "p13": {"type": "icons", "items": [
        {"label": "One unit, frozen start", "icon": "lock", "with": 0},
        {"label": "“Complete” defined", "icon": "clipboard", "with": 1},
        {"label": "Good output only", "icon": "check", "tone": "good", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Waiting for retest", "sub": "Not complete", "icon": "cross", "tone": "bad", "with": "example"},
            {"label": "Passed and packed", "sub": "Counts", "icon": "check", "tone": "good", "with": "example"}]}},
    "p14": {"type": "icons", "items": [
        {"label": "Moved start quantity", "icon": "stack", "tone": "bad", "with": 0},
        {"label": "Late updates", "icon": "clock", "tone": "bad", "with": 1},
        {"label": "Partial or rejected", "icon": "trash", "tone": "bad", "with": 2},
        {"label": "No actions", "icon": "cross", "tone": "bad", "with": 3}]},
    "p15": {"type": "doc", "items": [
        {"label": "Define the work and “complete”", "icon": "clipboard", "with": 2},
        {"label": "Confirm start quantity and date", "icon": "calendar", "with": 2},
        {"label": "Ideal rate, one owner", "icon": "person", "with": 2},
        {"label": "Update, act, close only at zero", "icon": "check", "with": 3}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "800 units must be cleared in 4 days. After day 2, 340 are done. Where is the team?",
        "options": ["60 units ahead of plan", "60 units behind plan", "Exactly on plan"],
        "correct": 1,
        "explanation": "Ideal remaining at day 2 = 800 − 2 × 200 = 400. Actual remaining = 800 − 340 = 460. 460 "
                       "− 400 = 60 behind plan.",
        "q_script": "Cek cepat. Delapan ratus unit harus selesai dalam empat hari. Setelah hari kedua, tiga "
                    "ratus empat puluh selesai. Di mana posisi tim? Ambil beberapa detik.",
        "a_script": "Mereka enam puluh unit di belakang. Seharusnya empat ratus tersisa, tapi masih empat "
                    "ratus enam puluh. Garis aktual berada di atas ideal.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "A defect burn-down has been flat for two days. What should the team check first?",
        "options": ["Nothing: a flat line means things are stable",
                    "Whether work stopped, who owns it, and whether the data was updated",
                    "Redraw the ideal line to match reality"],
        "correct": 1,
        "explanation": "A flat line means nothing closed. Check for a stoppage, the owner and the data. "
                       "Redrawing the ideal line only hides the gap.",
        "q_script": "Satu lagi, sebuah skenario. Burn-down cacat sudah datar selama dua hari. Apa yang harus "
                    "dicek tim dulu? Coba pikirkan.",
        "a_script": "Cek apakah kerja berhenti, siapa pemiliknya, dan apakah data diperbarui. Menggambar "
                    "ulang garis ideal hanya menyembunyikan gap.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
