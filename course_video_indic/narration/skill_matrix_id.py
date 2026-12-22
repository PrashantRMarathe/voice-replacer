"""skill_matrix in Indonesian, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Indonesian neural female voice (id-ID-GadisNeural).

  bash tools/build_hindi.sh skill_matrix_id --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "sk_id"
NAME = "skill_matrix_id"
LANG = "id"
VOICE = "id-ID-GadisNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Indonesian script for the voice. Longest first.
SPOKEN = {
    "Skill Training Matrix": "skil treining metriks",
    "One Point Lesson": "wan poin leson",
    "Dojo": "Dojo",
    "TAKT": "takt",
    "SOP": "es o pe",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Senin pagi. Bala izin sakit. Hanya dia yang bisa setel fokus lensa. Pukul sepuluh, "
    "seluruh sel kamera berhenti. Pernah mengalaminya? Di pelajaran ini, Anda belajar Skill "
    "Training Matrix. Anda lihat siapa yang sungguh bisa tugas apa, di mana gap-nya, dan cara "
    "menutupnya. Kita ikuti Vikram, pemimpin sel, saat ia membuatnya untuk timnya."
)
OUTRO_SCRIPT = (
    "Jadi, tiga hal untuk diingat. Matriks keahlian menunjukkan kemampuan terbukti, bukan "
    "kehadiran. Hitung cadangan layak untuk tiap tugas kritis, di tiap shift. Jaga tetap "
    "hidup, dengan bukti di balik tiap nilai. Tugas Anda minggu ini: catat tiga stasiun "
    "paling kritis, hitung orang layak masing-masing. Kerja bagus, pelajaran selesai. "
    "Berikutnya, Anda belajar waktu TAKT, detak lini Anda."
)

# One story thread: Vikram's network-camera cell. Operators Asha, Bala, Chitra,
# Deepa; skills ESD, PCB assembly, lens focus, test, packing; L0-L4, L3 = qualified.
# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What a Skill Matrix Is",
        "points": [("Who can do which job, and how well", "siapa bisa tugas apa"),
                   ("The proven level for each person", "Ia menunjukkan level terbukti"),
                   ("The gaps", "Dan ia menunjukkan gap-nya"),
                   ("Not an attendance sheet", "Ini bukan daftar hadir")],
        "example": "Vikram's cell: board assembly, lens focus, test and packing — with approved backups for "
                   "each.",
        "example_cue": "Sel Vikram punya",
        "script": "Ini ide intinya. Skill Training Matrix adalah catatan visual siapa bisa tugas apa, dan "
                  "seberapa baik. Ia menunjukkan level terbukti tiap orang, di tiap operasi. Dan ia "
                  "menunjukkan gap-nya. Ini bukan daftar hadir, atau daftar kursus. Sel Vikram punya rakit "
                  "papan, fokus lensa, tes, dan kemas. Matriksnya memuat cadangan resmi tiap tugas. Kenapa "
                  "itu penting di lini Anda?",
    },
    {
        "key": "p02", "num": 2, "title": "Why It Matters",
        "points": [("Plan staffing, cover absences, balance", "Supervisor memakainya"),
                   ("Confirm competence on critical steps", "Bagian mutu memakainya"),
                   ("A clear path to grow", "Dan orang melihat")],
        "example": "Skilled at feeder setup ≠ authorized to release a program. Two different skills.",
        "example_cue": "Teknisi bisa mahir",
        "script": "Karena ia mengaitkan orang dengan hasil Anda. Supervisor memakainya untuk atur staf, "
                  "tutup absen, dan seimbangkan lini. Bagian mutu memakainya untuk pastikan siapa kompeten "
                  "di langkah kritis. Dan orang melihat jalur jelas untuk tumbuh. Ada poin halus. Teknisi "
                  "bisa mahir setel feeder, tapi tak berwenang rilis program. Itu dua keahlian berbeda. "
                  "Tiga stasiun mana paling terdampak jika ahli tunggalnya absen?",
    },
    {
        "key": "p03", "num": 3, "title": "Matrix Structure",
        "points": [("Rows: people", "Orang di baris"),
                   ("Columns: skills", "Keahlian di kolom"),
                   ("Each cell: level + last assessed", "Tiap sel menunjukkan"),
                   ("Each skill linked to its SOP", "Tiap keahlian terhubung"),
                   ("Don't lump tasks into one skill", "Jangan gabungkan tugas berbeda")],
        "example": "Production keeps it current; trainers assess; Quality validates the critical skills.",
        "example_cue": "Produksi menjaga matriks",
        "script": "Tata letaknya sederhana. Orang di baris. Keahlian di kolom. Tiap sel menunjukkan level "
                  "orang itu, dan kapan terakhir dinilai. Tiap keahlian terhubung ke SOP-nya, dan tingkat "
                  "kritisnya. Produksi menjaga matriks tetap terbaru. Pelatih menilai, bagian mutu "
                  "memvalidasi keahlian kritis. Ini aturannya. Jangan gabungkan tugas berbeda jadi satu "
                  "keahlian, agar grafik tampak penuh. Apa arti levelnya?",
    },
    {
        "key": "p04", "num": 4, "title": "Proficiency Levels L0–L4",
        "points": [("L0 not trained", "Level nol berarti"),
                   ("L1 understands safety and sequence", "Level satu berarti"),
                   ("L2 works under supervision", "Level dua berarti"),
                   ("L3 qualified to work alone", "Level tiga berarti"),
                   ("L4 trains others, troubleshoots", "Level empat berarti")],
        "example": "A level isn't a permit: machine and safety authorization are recorded separately.",
        "example_cue": "Tapi level bukan izin",
        "script": "Pakai skala lima level. Level nol berarti belum dilatih. Level satu berarti paham "
                  "keselamatan, urutan, dan risiko utama. Level dua berarti bisa dengan pengawasan. Level "
                  "tiga berarti layak kerja sendiri, dalam waktu siklus dan batas mutu. Level empat berarti "
                  "bisa melatih orang dan atasi masalah. Tapi level bukan izin. Otorisasi mesin dan "
                  "keselamatan dicatat terpisah. Keahlian mana yang duluan?",
    },
    {
        "key": "p05", "num": 5, "title": "Find the Critical Skills",
        "points": [("Map every step and its SOP", "Catat tiap langkah"),
                   ("Flag safety, quality, customer impact", "Lalu tandai keahlian"),
                   ("Rate impact, difficulty, backups", "Nilai dampaknya"),
                   ("Minimum qualified headcount per shift", "tetapkan jumlah minimum")],
        "example": "Vikram's cell: lens focus and firmware flashing rank highest; carton handling ranks "
                   "lower.",
        "example_cue": "Di sel Vikram",
        "script": "Mulai dari peta proses. Catat tiap langkah, dan SOP yang mengaturnya. Lalu tandai "
                  "keahlian yang kesalahannya kena keselamatan, mutu, atau pelanggan. Nilai dampaknya, "
                  "sesulit apa dipelajari, dan berapa cadangan Anda. Di sel Vikram, fokus lensa dan "
                  "flashing firmware tertinggi. Setelan salah di sana sampai ke pelanggan. Urusan karton "
                  "lebih rendah. Tiap keahlian kritis, tetapkan jumlah minimum orang layak per shift.",
    },
    {
        "key": "p06", "num": 6, "title": "Assessing Real Skill",
        "points": [("Brief theory check", "Cek teori sebentar"),
                   ("Watch real cycles + one abnormal situation", "Amati beberapa siklus nyata"),
                   ("Record date, assessor, results", "Catat tanggal")],
        "example": "A test operator passed the theory but kept missing failed serial scans — she stays at "
                   "level two.",
        "example_cue": "Satu operator tes Vikram",
        "script": "Nah, bagaimana tahu seseorang sungguh di level tiga? Uji apa yang benar-benar bisa ia "
                  "lakukan. Cek teori sebentar, lalu amati kerja praktiknya. Amati beberapa siklus nyata, "
                  "dan minimal satu situasi abnormal. Catat tanggal, penilai, dan hasilnya. Satu operator "
                  "tes Vikram lulus teori dengan mudah. Tapi ia terus lewatkan scan serial gagal. Jadi ia "
                  "tetap di level dua dulu. Kapan menilai ulang?",
    },
    {
        "key": "p07", "num": 7, "title": "Training Needs & Gaps",
        "points": [("Reassess after absence or changes", "Nilai ulang setelah"),
                   ("Need = required level − proven level", "Kebutuhan adalah gap"),
                   ("Count qualified people vs positions", "Hitung orang layak"),
                   ("Find single points of failure", "Cari baik-baik titik kegagalan tunggal")],
        "example": "Vikram's shift needs 4 qualified firmware operators and has 2: a gap of 2.",
        "example_cue": "Shift Vikram butuh",
        "script": "Nilai ulang setelah absen lama, perubahan proses, atau cacat berulang. Lalu hitung "
                  "kebutuhan pelatihan. Kebutuhan adalah gap antara level yang diminta dan level yang "
                  "terbukti. Hitung orang layak dibanding posisi yang harus diisi. Shift Vikram butuh empat "
                  "operator firmware layak. Ia punya dua. Gap-nya dua. Cari baik-baik titik kegagalan "
                  "tunggal, seperti Bala di fokus lensa. Bagaimana menutup gap-nya?",
    },
    {
        "key": "p08", "num": 8, "title": "Training Methods",
        "points": [("Structured on-the-job training", "pelatihan terstruktur di tempat kerja"),
                   ("Independent assessor checks the result", "Penilai independen"),
                   ("Dojo: safe practice off the line", "Dojo adalah"),
                   ("One Point Lessons for key points", "One Point Lesson menguatkan")],
        "example": "Vikram's packing Dojo uses wrong labels and missing accessories on purpose.",
        "example_cue": "Dojo pengemasan Vikram",
        "script": "Latih orang dengan pelatihan terstruktur di tempat kerja. Pelatih bersiap, memperagakan "
                  "dengan laju standar, lalu peserta berlatih dengan umpan balik. Penilai independen "
                  "memeriksa hasilnya. Dojo adalah area latihan di luar lini, tempat orang berlatih dengan "
                  "aman. Dojo pengemasan Vikram sengaja memakai label salah dan aksesori hilang. One Point "
                  "Lesson menguatkan satu poin kunci. Ajarkan juga reaksi atas masalah, bukan hanya langkah "
                  "normal.",
    },
    {
        "key": "p09", "num": 9, "title": "The 90-Day Training Plan",
        "points": [("Days 1–30: map, define levels, assess", "Di tiga puluh hari pertama"),
                   ("Days 31–60: train the critical gaps", "Di tiga puluh berikutnya"),
                   ("Days 61–90: certify backups, scale up", "Di tiga puluh terakhir")],
        "example": "Vikram's first priority: get a second lens focus expert qualified.",
        "example_cue": "Prioritas pertama Vikram",
        "script": "Rencana pelatihan butuh pemilik, tanggal, dan hasil jelas. Ini versi sembilan puluh "
                  "hari. Di tiga puluh hari pertama, petakan keahlian, tetapkan level, nilai kondisi kini. "
                  "Di tiga puluh berikutnya, latih gap kritis, verifikasi yang naik ke level tiga. Di tiga "
                  "puluh terakhir, sertifikasi cadangan dan perluas. Prioritas pertama Vikram jelas. "
                  "Luluskan ahli fokus lensa kedua. Prioritas Anda?",
    },
    {
        "key": "p10", "num": 10, "title": "Matrix KPIs",
        "points": [("Cakupan kualifikasi", "Cakupan kualifikasi menanyakan"),
                   ("Capaian keahlian", "Capaian keahlian melacak"),
                   ("Tingkat lintas-latih", "Tingkat lintas-latih menghitung"),
                   ("kualifikasi kedaluwarsa", "hitung kualifikasi kedaluwarsa")],
        "example": "18 of 24 critical positions covered = 75%. Calculate it per shift.",
        "example_cue": "Vikram menutup delapan belas",
        "script": "Ukur ketahanan nyata, bukan jam pelatihan. Cakupan kualifikasi menanyakan berapa posisi "
                  "wajib punya orang layak. Capaian keahlian melacak peningkatan terencana yang "
                  "terverifikasi. Tingkat lintas-latih menghitung orang layak di dua tugas atau lebih. Dan "
                  "hitung kualifikasi kedaluwarsa. Vikram menutup delapan belas dari dua puluh empat posisi "
                  "kritis. Itu tujuh puluh lima persen. Hitung per shift, sebab satu orang tak bisa jaga "
                  "dua stasiun.",
    },
    {
        "key": "p11", "num": 11, "title": "Worked Example: Vikram's Cell",
        "points": [("Asha: board assembly L4", "Asha level empat"),
                   ("Chitra now joins Bala: lens focus L3", "Chitra kini menyusul"),
                   ("Chitra, Deepa: test L3+", "Chitra dan Deepa layak"),
                   ("Next priority: another focus backup", "Jadi apa prioritas")],
        "example": "Focus + test at once: Bala on focus, Deepa on test. Chitra can't do both.",
        "example_cue": "Jadi siapa jaga fokus",
        "script": "Ini matriks Vikram setelah sembilan puluh hari. Asha level empat di rakit papan. Chitra "
                  "kini menyusul Bala di level tiga fokus lensa. Chitra dan Deepa layak tes. Jadi siapa "
                  "jaga fokus dan tes bersamaan? Bala di fokus, Deepa di tes. Chitra tak bisa keduanya. "
                  "Jika Bala absen, Chitra harus pindah ke fokus. Jadi apa prioritas pelatihan berikutnya? "
                  "Satu cadangan fokus lensa lagi.",
    },
    {
        "key": "p12", "num": 12, "title": "Link to Quality & Safety",
        "points": [("Level + authorization + SOP training", "hanya jika tiga hal"),
                   ("Each skill tied to its SOP revision", "Kaitkan tiap keahlian"),
                   ("Process change → reassess", "Saat proses berubah"),
                   ("Training never replaces process design", "pelatihan tak pernah menggantikan")],
        "example": "Vikram's firmware technician was L3 on the old recipe — the new one changed critical "
                   "steps, so he was reassessed.",
        "example_cue": "Teknisi firmware Vikram",
        "script": "Matriks keahlian adalah pengaman mutu. Orang boleh kerja sendiri di langkah kritis hanya "
                  "jika tiga hal masih berlaku. Levelnya, otorisasinya, dan pelatihan SOP-nya. Kaitkan tiap "
                  "keahlian ke revisi SOP-nya. Saat proses berubah, nilai ulang. Teknisi firmware Vikram "
                  "level tiga di resep lama. Resep baru ubah langkah kritis, jadi ia dinilai ulang. Ingat, "
                  "pelatihan tak pernah menggantikan desain proses baik. Software bisa bantu?",
    },
    {
        "key": "p13", "num": 13, "title": "Digital Matrix & Visual Board",
        "points": [("Unique codes for people and skills", "Pakai kode unik"),
                   ("Audit trail of every change", "simpan jejak audit"),
                   ("Reminders for expiring qualifications", "Pasang pengingat"),
                   ("No self-approval of critical skills", "Jangan biarkan siapa pun menyetujui")],
        "example": "Vikram's dashboard warns him when an authorization is about to expire.",
        "example_cue": "Dasbor Vikram memberi peringatan",
        "script": "Ya, jika datanya terpercaya. Matriks digital kaitkan penilaian, revisi SOP, dan rencana "
                  "shift. Pakai kode unik untuk orang dan keahlian, simpan jejak audit tiap perubahan. "
                  "Pasang pengingat kualifikasi yang mau habis. Jangan biarkan siapa pun menyetujui "
                  "keahlian kritisnya sendiri. Dasbor Vikram memberi peringatan jika otorisasi mau habis. "
                  "Pertanyaan audit: bisakah Anda tunjukkan bukti tiap nilai level tiga?",
    },
    {
        "key": "p14", "num": 14, "title": "Governance & Review",
        "points": [("Daily: qualified staffing at start-up", "Tiap hari"),
                   ("Weekly: gaps, cross-training, overdue", "Tiap minggu"),
                   ("Monthly: coverage, people leaving", "Tiap bulan"),
                   ("Quarterly: assessor consistency", "Tiap kuartal")],
        "example": "Seniority and attendance don't equal qualification.",
        "example_cue": "Senioritas dan kehadiran",
        "script": "Jaga matriks tetap hidup dengan ritme tinjauan rutin. Tiap hari, cek stasiun kritis "
                  "diisi orang layak saat mulai. Tiap minggu, tinjau gap, lintas-latih, dan penilaian "
                  "terlambat. Tiap bulan, lihat cakupan dan risiko orang keluar. Tiap kuartal, cek penilai "
                  "menilai konsisten. Perbarui level saat kemampuan sungguh berubah, bukan menurut "
                  "kalender. Senioritas dan kehadiran tak sama dengan kualifikasi. Siap membuat milik Anda?",
    },
    {
        "key": "p15", "num": 15, "title": "Templates & Audit",
        "points": [("Matrix: skill, SOP rev, level, expiry", "Matriks memuat"),
                   ("Assessment form: theory, cycles, safety", "Formulir penilaian"),
                   ("A training plan for each gap", "Tiap gap mendapat"),
                   ("Audit cells against real work", "Lalu audit")],
        "example": "Another supervisor should see who is qualified today, at a glance.",
        "example_cue": "Supervisor lain harus bisa lihat",
        "script": "Pakai templat terkendali. Matriks memuat tiap orang, keahlian, revisi SOP, level, "
                  "tanggal penilaian, dan masa berlaku. Formulir penilaian mencatat teori, siklus diamati, "
                  "cek keselamatan, dan hasil. Tiap gap mendapat rencana pelatihan. Lalu audit. Pilih "
                  "beberapa sel, cek buktinya dengan kerja nyata di lantai. Supervisor lain harus bisa "
                  "lihat siapa layak hari ini, sekilas. Ini sistem kendali hidup, bukan hiasan.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Who does which job", "icon": "person"}, {"label": "Proven level", "icon": "check"},
        {"label": "The gaps", "icon": "warning", "tone": "bad"},
        {"label": "Not attendance", "icon": "cross", "tone": "bad"}]},
    "p02": {"type": "icons", "items": [
        {"label": "Staffing, absences", "icon": "calendar"},
        {"label": "Competence on critical steps", "icon": "shield"},
        {"label": "A path to grow", "icon": "chartUp", "tone": "good"}]},
    "p03": {"type": "matrix", "cols": ["Lens", "Fasten", "Test", "Pack"], "note": "Illustration: each cell is a proven level", "items": [
        {"label": "Person A", "cells": [3, 4, 2, None], "with": 0},
        {"label": "Person B", "cells": [1, 3, 3, 2], "with": 1},
        {"label": "Person C", "cells": [None, 2, 4, 3], "with": 2}]},
    "p04": {"type": "steps", "items": [
        {"label": "Not trained", "sub": "L0"}, {"label": "Understands", "sub": "L1"},
        {"label": "Supervised", "sub": "L2"}, {"label": "Works alone", "sub": "L3"},
        {"label": "Trains others", "sub": "L4"}]},
    "p05": {"type": "flow", "items": [
        {"label": "Map every step + SOP", "icon": "clipboard"},
        {"label": "Flag safety, quality, customer", "icon": "warning"},
        {"label": "Rate impact, difficulty, backups", "icon": "scale"},
        {"label": "Minimum qualified per shift", "icon": "person", "tone": "good"}],
        "then": {"type": "icons", "with": "example", "items": [
            {"label": "Lens focus", "sub": "Highest risk", "icon": "camera", "tone": "bad", "with": "example"},
            {"label": "Firmware flashing", "sub": "Highest risk", "icon": "chip", "tone": "bad", "with": "example"},
            {"label": "Carton handling", "sub": "Lower", "icon": "box", "with": "example"}]}},
    "p06": {"type": "icons", "items": [
        {"label": "Brief theory check", "icon": "clipboard", "with": 0},
        {"label": "Real cycles + one abnormal", "icon": "search", "with": 1},
        {"label": "Date, assessor, result", "icon": "calendar", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Theory: passed", "icon": "clipboard", "tone": "good", "with": "example"},
            {"label": "Real work: missed failed scans", "icon": "search", "tone": "bad", "with": "example"},
            {"label": "She stays at level 2", "icon": "person", "with": "example"}]}},
    "p07": {"type": "icons", "items": [
        {"label": "Reassess after changes", "icon": "sequence", "with": 0},
        {"label": "Need = required − proven", "icon": "count", "with": 1}],
        "then": {"type": "bars", "label": "", "note": "A gap of 2", "unit": "qualified firmware operators per shift", "with": "example", "items": [
            {"label": "Needed", "value": 4, "with": "example"},
            {"label": "Have", "value": 2, "tone": "bad", "with": "example"}]}},
    "p08": {"type": "icons", "items": [
        {"label": "On-the-job training", "icon": "person"}, {"label": "Independent assessor", "icon": "shield"},
        {"label": "Dojo", "sub": "Safe practice off the line", "icon": "tray"}, {"label": "One Point Lesson", "icon": "clipboard"}]},
    "p09": {"type": "timeline", "items": [
        {"label": "Map skills, define levels, assess", "sub": "Days 1–30", "icon": "clipboard"},
        {"label": "Train the critical gaps", "sub": "31–60", "icon": "person"},
        {"label": "Certify backups, scale up", "sub": "61–90", "icon": "check"}]},
    "p10": {"type": "icons", "items": [
        {"label": "Qualification coverage", "icon": "count"}, {"label": "Skill attainment", "icon": "chartUp"},
        {"label": "Cross-training rate", "icon": "sequence"}, {"label": "Expired qualifications", "icon": "clock", "tone": "bad"}],
        "then": {"type": "stat", "value": 75, "suffix": "%", "icon": "person", "label": "of critical positions covered",
                 "unit": "18 of 24: calculate it per shift", "with": "example"}},
    "p11": {"type": "matrix", "cols": ["Board", "Focus", "Test"], "note": "After 90 days. Focus + test at once: Bala and Deepa. Next: another focus backup.", "items": [
        {"label": "Asha", "cells": [4, None, None], "with": 0},
        {"label": "Bala", "cells": [None, 3, None], "with": 1},
        {"label": "Chitra", "cells": [None, 3, 3], "with": 1},
        {"label": "Deepa", "cells": [None, None, 3], "with": 2}]},
    "p12": {"type": "icons", "items": [
        {"label": "Level", "icon": "person", "with": 0}, {"label": "Authorization", "icon": "key", "with": 0},
        {"label": "SOP training", "icon": "clipboard", "with": 0},
        {"label": "Process change: reassess", "icon": "sequence", "with": 2}]},
    "p13": {"type": "icons", "items": [
        {"label": "Unique codes", "icon": "barcode"}, {"label": "Audit trail", "icon": "sequence"},
        {"label": "Expiry reminders", "icon": "clock"}, {"label": "No self-approval", "icon": "cross", "tone": "bad"}]},
    "p14": {"type": "timeline", "items": [
        {"label": "Qualified staffing at start-up", "sub": "Daily", "icon": "person"},
        {"label": "Gaps, cross-training, overdue", "sub": "Weekly", "icon": "calendar"},
        {"label": "Coverage, people leaving", "sub": "Monthly", "icon": "chartUp"},
        {"label": "Assessor consistency", "sub": "Quarterly", "icon": "scale"}]},
    "p15": {"type": "doc", "items": [
        {"label": "Skill matrix · Cell 2 · Rev C", "icon": "label", "with": 0},
        {"label": "Skill · SOP rev · level · expiry", "icon": "clipboard", "with": 0},
        {"label": "Assessment: theory, cycles, safety", "icon": "test", "with": 1},
        {"label": "A training plan for each gap", "icon": "calendar", "with": 2},
        {"label": "Audited against real work", "icon": "search", "with": 3}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p07",
        "question": "An operator has finished the training course but hasn't been assessed yet. Can they be "
                    "counted as L3?",
        "options": ["Yes — the course is complete", "No — L3 needs demonstrated, assessed performance",
                    "Yes, if they've worked there a long time"],
        "correct": 1,
        "explanation": "Attendance and seniority aren't competence. Level 3 means independent performance proven "
                       "by an assessment with evidence.",
        "q_script": "Cek singkat. Seorang operator sudah selesai kursus pelatihan, tapi belum dinilai. "
                    "Bisakah ia dihitung level tiga? Pikirkan sebentar.",
        "a_script": "Tidak. Level tiga butuh kinerja yang sudah dinilai dan terbukti. Ikut kursus tidak sama "
                    "dengan layak.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "Only one person on the shift is qualified on lens focus, and output depends on it. What "
                    "should the cell leader do FIRST?",
        "options": ["Train everyone on every skill", "Qualify a backup for lens focus as the top priority",
                    "Ask the expert never to take leave", "Train low-risk skills first because they're quicker"],
        "correct": 1,
        "explanation": "A single-point dependency on a critical skill is the biggest risk. Prioritize qualifying "
                       "a backup there, then widen cross-training.",
        "q_script": "Satu lagi, kali ini skenario. Hanya satu orang di shift yang layak fokus lensa, dan "
                    "seluruh sel bergantung padanya. Apa yang dilakukan pemimpin sel dulu? Coba pikirkan.",
        "a_script": "Luluskan cadangan fokus lensa dulu. Titik gagal tunggal di keahlian kritis adalah risiko "
                    "terbesar. Lalu perluas lintas-latih.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
