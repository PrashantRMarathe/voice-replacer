"""hancho in Indonesian, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Indonesian neural female voice (id-ID-GadisNeural).

  bash tools/build_hindi.sh hancho_id --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "hc_id"
NAME = "hancho_id"
LANG = "id"
VOICE = "id-ID-GadisNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Indonesian script for the voice. Longest first.
SPOKEN = {
    "Ishikawa": "Isikawa",
    "Hancho": "Hanco",
    "Gemba": "Gemba",
    "TAKT": "takt",
    "SOP": "es o pe",
    "LED": "el e de",
    "TV": "te ve",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Bulan lalu, lini kurang dua puluh TV per jam, satu shift penuh. Tak ada yang sadar "
    "sampai laporan esok pagi. Kerugian sudah terjadi. Pernah mengalaminya? Di pelajaran ini, "
    "Anda belajar Hancho, kepemimpinan di lantai produksi. Lihat cara ketua tim menemukan gap "
    "di jam pertama, dan membereskannya sebelum shift selesai. Kita ikuti Sunita, Hancho baru "
    "di lini TV LED."
)
OUTRO_SCRIPT = (
    "Jadi, tiga hal untuk diingat. Pimpin dari Gemba, bandingkan standar dengan yang "
    "sebenarnya terjadi. Buat tiap gap terlihat, tiap jam, dan respons di shift yang sama. "
    "Dan bangun orang Anda, agar lini tak bergantung pada Anda. Tugas Anda minggu ini. Tulis "
    "kerja standar pemimpin Anda, untuk satu shift. Kerja bagus. Berikutnya, Anda belajar "
    "diagram Ishikawa."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What a Hancho Is",
        "points": [("Japanese for team leader", "adalah bahasa Jepang untuk"),
                   ("A leadership system, not a tool", "Ini bukan alat"),
                   ("Leads where the value is made", "yang memimpin langsung")],
        "example": "Sunita: twelve operators, one LED TV line, every shift's results.",
        "example_cue": "Sunita memimpin dua belas operator di lini TV LED",
        "script": "Hancho adalah bahasa Jepang untuk ketua tim, atau pemimpin lini. Ini bukan alat yang "
                  "Anda isi. Ini sistem kepemimpinan, berpusat pada orang yang memimpin langsung di tempat "
                  "nilai dibuat. Dekat operator, dekat proses, dekat masalah. Sunita memimpin dua belas "
                  "operator di lini TV LED. Ia memiliki hasil tiap shift. Jadi bagaimana Hancho berpikir?",
    },
    {
        "key": "p02", "num": 2, "title": "The Hancho Mindset",
        "points": [("What's the standard? What's actual?", "Apa standarnya"),
                   ("Where's the gap, and why?", "Di mana gap-nya"),
                   ("Act now, then stop it repeating", "Apa tindakan kita sekarang")],
        "example": "Sunita keeps these questions on a card in her pocket.",
        "example_cue": "Sunita menyimpan",
        "script": "Hancho selalu bertanya sama. Apa standarnya? Apa yang sebenarnya terjadi? Di mana "
                  "gap-nya, apa penyebabnya? Apa tindakan kita sekarang, dan apa yang harus berubah agar "
                  "tak terulang? Tak ada yang menyalahkan. Hanya standar, aktual, gap, dan tindakan. Sunita "
                  "menyimpan pertanyaan ini di kartu kecil di sakunya. Kenapa peran ini perlu?",
    },
    {
        "key": "p03", "num": 3, "title": "Why Lines Need a Hancho",
        "points": [("Small gaps grow when leaders are far away", "Saat pemimpin jauh"),
                   ("Faster response, clear ownership", "Hancho berarti"),
                   ("Daily kaizen, not just projects", "Dan perbaikan terjadi")],
        "example": "Last month: a 20-TV-an-hour gap, found the next morning.",
        "example_cue": "Ingat gap bulan lalu",
        "script": "Saat pemimpin jauh dari proses, gap kecil membesar. Fixture longgar jadi downtime. "
                  "Sedikit cacat jadi keluhan pelanggan. Hancho berarti respons lebih cepat, dan tanggung "
                  "jawab jelas tiap shift. Standar dipatuhi, karena ada yang memeriksa. Dan perbaikan "
                  "terjadi tiap hari, bukan cuma di proyek khusus. Ingat gap bulan lalu, yang ketahuan esok "
                  "pagi? Apa tanggung jawab Hancho?",
    },
    {
        "key": "p04", "num": 4, "title": "What a Hancho Owns",
        "points": [("Safety and quality", "Keselamatan dulu"),
                   ("Delivery and cost", "Pengiriman berarti"),
                   ("People and the process", "Lalu orang")],
        "example": "Sunita's rule: solve it, call support, or escalate. Know which.",
        "example_cue": "Sunita belajar",
        "script": "Hancho memegang enam area. Keselamatan dulu, lalu kualitas: jaga standar, tahan cacat. "
                  "Pengiriman berarti pantau rencana lawan aktual, tiap jam. Biaya berarti memangkas scrap, "
                  "rework, dan downtime. Lalu orang, dan proses, lewat pelatihan, kerja standar, dan "
                  "kesiapan lini. Sunita belajar satu hal lagi. Kapan menyelesaikan, kapan minta bantuan, "
                  "kapan eskalasi. Bagaimana harinya dimulai?",
    },
    {
        "key": "p05", "num": 5, "title": "Before the Shift Starts",
        "points": [("Pre-shift readiness check", "Pertama, kesiapan"),
                   ("A short team briefing", "Lalu briefing singkat"),
                   ("Start-up and first-piece checks", "Lalu cek awal")],
        "example": "Today's briefing: a model change to the 43-inch TV at 10 o'clock.",
        "example_cue": "Briefing hari ini",
        "script": "Hari Sunita dimulai sebelum lini jalan. Pertama, kesiapan. Apakah orang, material, "
                  "mesin, alat, dan dokumen siap? Lalu briefing singkat. Target, peringatan kualitas, poin "
                  "keselamatan, dan pelajaran shift lalu. Lalu cek awal, termasuk produk pertama. Briefing "
                  "hari ini punya satu poin besar. Ganti model ke TV empat puluh tiga inci pukul sepuluh. "
                  "Lalu saat lini jalan?",
    },
    {
        "key": "p06", "num": 6, "title": "During and After the Shift",
        "points": [("Hourly plan vs actual", "Tiap jam"),
                   ("React to every abnormality", "Ia merespons"),
                   ("Coach at the process", "Ia melatih operator"),
                   ("A factual handover", "Di akhir")],
        "example": "Handover note: open issues, WIP, quality status, actions and owners.",
        "example_cue": "Serah terimanya",
        "script": "Tiap jam, ia membandingkan rencana dengan aktual. Output, first pass yield, downtime, "
                  "dan WIP. Ia merespons tiap kelainan, dan mencatatnya. Ia melatih operator di proses, "
                  "bukan di ruang rapat. Di akhir, ia serah terima dengan fakta, bukan ingatan. Serah "
                  "terimanya mencakup masalah terbuka, status kualitas, tindakan, dan pemiliknya. Di mana "
                  "waktunya paling banyak?",
    },
    {
        "key": "p07", "num": 7, "title": "Leading at the Gemba",
        "points": [("Watch the real process and product", "Ia mengamati"),
                   ("Talk with the operator", "Ia bicara"),
                   ("Ask questions, don't just give answers", "ia bertanya")],
        "example": "“What should be happening? What's actually happening? What changed?”",
        "example_cue": "Tiga favoritnya",
        "script": "Di Gemba, bukan di meja. Ia mengamati proses nyata dan produk nyata. Ia bicara dengan "
                  "operator yang mengerjakannya. Ia membandingkan metode aktual dengan standar. Dan ia "
                  "bertanya untuk membangun pemikiran, bukan memberi jawaban. Tiga favoritnya sederhana. "
                  "Apa yang seharusnya terjadi? Apa yang sebenarnya terjadi? Dan apa yang berubah? Mana "
                  "yang Anda tanyakan dulu?",
    },
    {
        "key": "p08", "num": 8, "title": "Leader Standard Work",
        "points": [("Checks by frequency", "mencantumkan cek-nya"),
                   ("Sequence, cycle time, quality points", "Ia cek urutan kerja"),
                   ("Latest SOP at every station", "Dan SOP terbaru")],
        "example": "Sunita's list: start of shift, every hour, every model change, end of shift.",
        "example_cue": "Daftarnya berjalan",
        "script": "Hancho juga butuh kerja standar. Kerja standar pemimpin mencantumkan cek-nya, menurut "
                  "seberapa sering. Ia cek urutan kerja, cycle time dibanding TAKT, dan poin kualitas. Ia "
                  "cek alat dan fixture sudah benar. Dan SOP terbaru harus ada di tiap stasiun, dan "
                  "dipahami. Daftarnya berjalan di awal shift, tiap jam, tiap ganti model, dan di akhir. "
                  "Apa isi daftar Anda?",
    },
    {
        "key": "p09", "num": 9, "title": "Visual Management",
        "points": [("Plan vs actual, every hour", "Rencana lawan aktual"),
                   ("Quality, downtime, open actions", "First pass yield"),
                   ("See, react, record, follow up", "Angka merah")],
        "example": "10 to 11 a.m.: plan 120 TVs, actual 98. Red.",
        "example_cue": "Pukul sebelas",
        "script": "Lini harus terbaca sekilas. Rencana lawan aktual, per jam. First pass yield, cacat "
                  "teratas, alasan downtime, tindakan terbuka dan pemiliknya. Papan bukan hiasan. Angka "
                  "merah harus memicu respons. Lihat, respons, catat, tindak lanjuti. Pukul sebelas, papan "
                  "Sunita merah. Rencana seratus dua puluh TV. Aktual sembilan puluh delapan. Langkah "
                  "pertama?",
    },
    {
        "key": "p10", "num": 10, "title": "Abnormality Response",
        "points": [("Detect, contain, call", "Deteksi gap"),
                   ("Correct and confirm", "Perbaiki proses"),
                   ("Prevent and share", "Lalu cegah")],
        "example": "Level 1: team fixes it. Level 2: call support. Level 3: escalate to management.",
        "example_cue": "Ada tiga level",
        "script": "Respons yang jelas. Deteksi gap, tahan untuk melindungi pelanggan, dan panggil bantuan "
                  "tepat. Perbaiki proses, dan pastikan output kembali baik. Lalu cegah, bagikan "
                  "pelajarannya. Ada tiga level. Level satu, tim membereskannya. Level dua, panggil "
                  "quality, engineering, atau maintenance. Level tiga, risiko keselamatan atau pelanggan, "
                  "segera eskalasi. Sunita level berapa?",
    },
    {
        "key": "p11", "num": 11, "title": "Sunita's Red Hour",
        "points": [("Output: 98 against 120 an hour", "Output turun"),
                   ("First pass yield: 98.5% to 95.8%", "First pass yield"),
                   ("Work piling up before test", "Dan barang menumpuk")],
        "example": "It started right after the 10 o'clock model change.",
        "example_cue": "Semua mulai",
        "script": "Ini yang ia lihat. Output turun jadi sembilan puluh delapan TV per jam, dari rencana "
                  "seratus dua puluh. First pass yield turun hampir tiga poin. Dan barang menumpuk di depan "
                  "stasiun tes. Tiga angka, semua ke arah salah. Semua mulai tepat setelah ganti model "
                  "pukul sepuluh. Apakah Anda langsung ke stasiun tes?",
    },
    {
        "key": "p12", "num": 12, "title": "Contain, Then Go and See",
        "points": [("Hold the suspect TVs", "ia menahan"),
                   ("Find the bottleneck station", "menemukan bottleneck"),
                   ("Compare method with standard", "membandingkan metode")],
        "example": "Station 6: on the new model, the panel cable took a new path, and operators bent it by "
                   "hand.",
        "example_cue": "Di stasiun enam",
        "script": "Belum. Ia menahan dulu semua TV tersangka sejak pukul sepuluh. Pelanggan terlindungi. "
                  "Lalu menyusuri lini, dan menemukan bottleneck sebelum tes. Ia membandingkan metode "
                  "dengan standar, di tiap stasiun. Di stasiun enam, kabel panel model baru beda jalur. "
                  "Fixture masih memandu jalur lama. Operator menekuk kabel dengan tangan, sebagian tak "
                  "terpasang. Ini level satu?",
    },
    {
        "key": "p13", "num": 13, "title": "Call, Correct, Confirm",
        "points": [("Level 2: call engineering", "Ia memanggil engineering"),
                   ("Correct the fixture, update the SOP", "menyetel pemandu kabel"),
                   ("Confirm over several cycles", "memastikannya")],
        "example": "By 1 p.m.: 120 TVs an hour, first pass yield 98.6%.",
        "example_cue": "Pukul satu",
        "script": "Level dua. Ia memanggil engineering, dengan fakta, foto, dan unit gagal. Engineering "
                  "menyetel pemandu kabel untuk model baru, dan SOP diperbarui. Sunita memastikannya "
                  "beberapa siklus, bukan hanya satu TV bagus. Pukul satu, lini kembali ke seratus dua "
                  "puluh per jam. First pass yield sembilan puluh delapan koma enam. Siapa memastikan tiap "
                  "shift tahu?",
    },
    {
        "key": "p14", "num": 14, "title": "Building People",
        "points": [("Explain, show, practice, verify", "Jelaskan, peragakan"),
                   ("Certify critical skills", "Sertifikasi keahlian kritis"),
                   ("Cross-train for cover", "Latih silang")],
        "example": "Sunita trained two operators on the new cable routing before the night shift.",
        "example_cue": "Sunita melatih",
        "script": "Hancho membangun kemampuan, bukan ketergantungan. Ritme latihnya sederhana. Jelaskan, "
                  "peragakan, biarkan berlatih, lalu verifikasi. Sertifikasi keahlian kritis sebelum kerja "
                  "mandiri. Latih silang, agar satu absen tak hentikan lini. Latih pemecahan masalah, bukan "
                  "cuma kerja. Sunita melatih dua operator jalur kabel baru sebelum shift malam. Bisa lini "
                  "Anda jalan tanpa Anda?",
    },
    {
        "key": "p15", "num": 15, "title": "Measure It, Then Start",
        "points": [("KPIs hourly, daily, weekly", "Tinjau output"),
                   ("Audit to coach, not to blame", "Audit untuk melatih"),
                   ("A 30-day plan", "Ini rencana tiga puluh hari")],
        "example": "Week 1 roles · week 2 hourly board · week 3 skills · week 4 audit and review.",
        "example_cue": "Ini rencana tiga puluh hari",
        "script": "Ukur hasil dan disiplin. Tinjau output dan downtime tiap jam, kualitas harian, keahlian "
                  "dan perbaikan mingguan. Angka hijau tanpa disiplin tak bertahan. Audit untuk melatih "
                  "tim, bukan menjebak. Ini rencana tiga puluh hari. Minggu satu, peran dan kerja standar "
                  "pemimpin. Minggu dua, papan per jam. Minggu tiga, keahlian dan coaching. Minggu empat, "
                  "audit dan tinjauan. Mulai minggu berapa?",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Team leader", "sub": "班長", "icon": "person", "with": 0},
        {"label": "A system", "icon": "gear", "with": 1},
        {"label": "At the gemba", "icon": "walk", "tone": "good", "with": 2}]},
    "p02": {"type": "steps", "items": [
        {"label": "Standard?", "with": 0}, {"label": "Actual?", "with": 0},
        {"label": "Gap and cause?", "with": 1}, {"label": "Act and prevent", "with": 2}]},
    "p03": {"type": "versus", "items": [
        {"label": "Leader far away", "sub": "Gap found next morning", "icon": "clock", "tone": "bad", "with": 0},
        {"label": "Hancho on the line", "sub": "Gap found this hour", "icon": "person", "tone": "good", "with": 1}]},
    "p04": {"type": "icons", "items": [
        {"label": "Safety", "icon": "shield", "with": 0},
        {"label": "Quality", "icon": "check", "with": 0},
        {"label": "Delivery", "icon": "calendar", "with": 1},
        {"label": "Cost", "icon": "scale", "with": 1},
        {"label": "People", "icon": "person", "with": 2},
        {"label": "Process", "icon": "clipboard", "with": 2}]},
    "p05": {"type": "flow", "items": [
        {"label": "Readiness", "sub": "People, material, tools", "icon": "clipboard", "with": 0},
        {"label": "Briefing", "sub": "Target, alerts, learning", "icon": "person", "with": 1},
        {"label": "Start-up checks", "sub": "First piece", "icon": "check", "tone": "good", "with": 2}]},
    "p06": {"type": "timeline", "items": [
        {"label": "Plan vs actual", "sub": "Hourly", "icon": "clock", "with": 0},
        {"label": "React, coach", "sub": "All shift", "icon": "hand", "with": 1},
        {"label": "Handover", "sub": "End of shift", "icon": "clipboard", "tone": "good", "with": 3}]},
    "p07": {"type": "icons", "items": [
        {"label": "Watch", "icon": "search", "with": 0},
        {"label": "Talk", "icon": "person", "with": 1},
        {"label": "Ask, don't tell", "icon": "key", "tone": "good", "with": 2}]},
    "p08": {"type": "doc", "items": [
        {"label": "Start of shift: readiness", "icon": "calendar", "with": "example"},
        {"label": "Hourly: plan vs actual", "icon": "clock", "with": "example"},
        {"label": "Model change: first piece", "icon": "check", "with": "example"},
        {"label": "End of shift: handover", "icon": "clipboard", "with": "example"}]},
    "p09": {"type": "bars", "label": "", "note": "10–11 a.m.: plan vs actual", "with": "example", "items": [
        {"label": "Plan", "value": 120, "tone": "good", "with": "example"},
        {"label": "Actual", "value": 98, "tone": "bad", "with": "example"}]},
    "p10": {"type": "ladder", "top": "LEVEL 3", "bottom": "LEVEL 1", "items": [
        {"label": "Safety or customer risk: escalate now", "icon": "warning", "tone": "bad", "with": "example"},
        {"label": "Call support functions", "icon": "person", "with": "example"},
        {"label": "Team restores the standard", "icon": "hand", "tone": "good", "with": "example"}]},
    "p11": {"type": "icons", "items": [
        {"label": "98 vs 120 an hour", "icon": "chartDown", "tone": "bad", "with": 0},
        {"label": "FPY 98.5% → 95.8%", "icon": "test", "tone": "bad", "with": 1},
        {"label": "WIP before test", "icon": "stack", "tone": "bad", "with": 2}]},
    "p12": {"type": "flow", "items": [
        {"label": "Hold suspect TVs", "icon": "lock", "with": 0},
        {"label": "Find the bottleneck", "icon": "search", "with": 1},
        {"label": "Station 6: cable path changed", "icon": "wrench", "tone": "bad", "with": "example"}]},
    "p13": {"type": "compare", "before": {"label": "11 a.m.", "value": 98}, "after": {"label": "1 p.m.", "value": 120},
            "unit": "TVs an hour", "note": "First pass yield back to 98.6%", "with": "example"},
    "p14": {"type": "steps", "items": [
        {"label": "Explain", "with": 0}, {"label": "Demonstrate", "with": 0},
        {"label": "Practice", "with": 0}, {"label": "Verify", "with": 1}]},
    "p15": {"type": "timeline", "items": [
        {"label": "Roles, leader standard work", "sub": "Week 1", "icon": "clipboard", "with": 2},
        {"label": "Hourly board", "sub": "Week 2", "icon": "chartUp", "with": 2},
        {"label": "Skills, coaching", "sub": "Week 3", "icon": "person", "with": 2},
        {"label": "Audit, review", "sub": "Week 4", "icon": "check", "tone": "good", "with": 2}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "A Hancho's job is mainly to…",
        "options": ["Fill in the shift report at the end of the day",
                    "Lead at the gemba: keep the standard, react to gaps, develop people",
                    "Do the hardest station personally, every shift"],
        "correct": 1,
        "explanation": "A Hancho leads where the value is made: protecting the standard, responding to "
                       "abnormalities fast and building the team's capability. Reports and covering stations "
                       "aren't the core of the role.",
        "q_script": "Cek singkat. Apa tugas utama Hancho? Pikirkan sejenak.",
        "a_script": "Jawaban kedua. Memimpin di Gemba. Jaga standar, respons gap, dan kembangkan orang Anda.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "The hourly board turns red and suspect units may have a safety risk. Which response "
                    "level?",
        "options": ["Level 1: the team fixes it quietly",
                    "Level 2: call maintenance when they're free",
                    "Level 3: contain and escalate to management immediately"],
        "correct": 2,
        "explanation": "Safety or customer risk is level 3: contain the units and escalate immediately. Don't "
                       "wait to see if the team can handle it.",
        "q_script": "Satu lagi, kali ini skenario. Papan per jam jadi merah, dan unit tersangka mungkin "
                    "berisiko keselamatan. Level respons berapa? Coba pikirkan.",
        "a_script": "Level tiga. Tahan unit, segera eskalasi ke manajemen. Risiko keselamatan tak pernah "
                    "menunggu.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
