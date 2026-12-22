"""gemba in Indonesian, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Indonesian neural female voice (id-ID-GadisNeural).

  bash tools/build_hindi.sh gemba_id --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "gb_id"
NAME = "gemba_id"
LANG = "id"
VOICE = "id-ID-GadisNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Indonesian script for the voice. Longest first.
SPOKEN = {
    "Genbutsu": "Genbutsu",
    "Genjitsu": "Genjitsu",
    "Hancho": "Hanco",
    "Gemba": "Gemba",
    "PPE": "pe pe e",
    "ESD": "e es de",
    "3G": "tiga ge",
    "G": "ge",
    "A": "a",
    "B": "be",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Dasbor bilang shift B ceroboh. Earbud yang gagal tes audio dua kali lipat shift A. "
    "Rencananya simpel. Latih ulang shift B. Tak ada yang melihat satu pun earbud gagal. "
    "Pernah mengalaminya? Di pelajaran ini, Anda belajar Gemba, dan 3G di baliknya. Pergi ke "
    "tempat nyata, periksa barang nyata, dan cek fakta nyata. Kita ikuti Manoj, supervisor "
    "produksi lini earbud nirkabel."
)
OUTRO_SCRIPT = (
    "Jadi, tiga hal untuk diingat. Pergi ke tempat nyata, dan amati siklus nyata sebelum "
    "memutuskan. Pegang barang nyata, dan bandingkan dengan yang baik. Cek fakta nyata, "
    "dengan jumlah, waktu, dan penyebut. Tugas Anda minggu ini. Ambil satu masalah berulang, "
    "lakukan kunjungan 3G tiga puluh menit. Kerja bagus! Berikutnya, Anda belajar Hancho, "
    "kepemimpinan di lantai produksi."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "Go and See",
        "points": [("Gemba: the real place", "Gemba berarti"),
                   ("Genbutsu: the real thing", "Genbutsu berarti"),
                   ("Genjitsu: the real facts", "Genjitsu berarti")],
        "example": "Manoj's rule: no decision on shift B until he'd held a failed earbud.",
        "example_cue": "Manoj buat satu aturan",
        "script": "Lean punya kebiasaan sederhana. Lihat dulu, baru putuskan. Ada tiga kata Jepang, sering "
                  "disebut 3G. Gemba berarti tempat nyata, tempat kerja terjadi. Genbutsu berarti barang "
                  "nyata, seperti part gagal. Genjitsu berarti fakta nyata. Manoj buat satu aturan. Tak ada "
                  "keputusan soal shift B, sebelum ia memegang earbud gagal. Kenapa itu penting?",
    },
    {
        "key": "p02", "num": 2, "title": "Why Reports Aren't Enough",
        "points": [("Dashboards show symptoms", "Dasbor menunjukkan"),
                   ("Reports hide the context", "Laporan menyembunyikan"),
                   ("Facts stop the blame", "Dan fakta menghentikan")],
        "example": "The dashboard showed shift B's failures. It didn't show why.",
        "example_cue": "Dasbor Manoj",
        "script": "Laporan cuma bercerita sebagian. Dasbor menunjukkan gejala, bukan sebab. Laporan "
                  "menyembunyikan urutan, akal-akalan, dan konteks. Part, fixture, atau stasiun sering "
                  "punya bukti yang tak ada di spreadsheet. Dan fakta menghentikan saling menyalahkan, dan "
                  "biaya salah perbaikan. Dasbor Manoj tunjukkan shift B lebih sering gagal. Tapi bukan "
                  "kenapa. Mulai dari mana?",
    },
    {
        "key": "p03", "num": 3, "title": "3G in One View",
        "points": [("Where did it happen?", "Gemba bertanya"),
                   ("What exactly was affected?", "Genbutsu bertanya"),
                   ("What actually occurred?", "Genjitsu bertanya")],
        "example": "Line 2 · audio test · left earbud · 22 of 1,100 on shift B",
        "example_cue": "Bagi Manoj",
        "script": "Anggap tiap G pertanyaan. Gemba bertanya, di mana terjadinya? Lini, stasiun, langkah. "
                  "Genbutsu bertanya, apa persisnya kena? Unit, part, alat. Genjitsu bertanya, apa yang "
                  "sebenarnya terjadi? Waktu, jumlah, ukuran. Bagi Manoj, lini dua, tes audio, earbud kiri. "
                  "Dua puluh dua gagal dari seribu seratus, di shift B. Ayo ke sana.",
    },
    {
        "key": "p04", "num": 4, "title": "Gemba: The Real Place",
        "points": [("Have a clear question", "Mulai dengan pertanyaan jelas"),
                   ("Tell the area owner, wear the PPE", "Kabari pemilik area"),
                   ("Watch several full cycles", "Amati beberapa"),
                   ("Compare with the standard", "Bandingkan yang Anda lihat")],
        "example": "Manoj's question: what's different at audio test on shift B?",
        "example_cue": "Pertanyaan Manoj",
        "script": "Mulai dengan pertanyaan jelas, dan proses sasaran. Kabari pemilik area, dan ikuti aturan "
                  "PPE dan ESD. Amati beberapa siklus penuh, tanpa mengganggu. Bandingkan yang Anda lihat "
                  "dengan standard work. Lalu ajukan pertanyaan netral, dan catat tiap gap dengan waktu dan "
                  "tempatnya. Pertanyaan Manoj singkat. Apa bedanya tes audio di shift B? Bagaimana Anda "
                  "bersikap di sana?",
    },
    {
        "key": "p05", "num": 5, "title": "Gemba Manners",
        "points": [("bukan inspeksi mendadak", "bukan inspeksi"),
                   ("Listen before suggesting", "Dengarkan dulu"),
                   ("Never judge from one cycle", "Jangan menilai")],
        "example": "Manoj stayed through a full shift B hour, and asked: “What makes this job hard?”",
        "example_cue": "Manoj tinggal satu jam penuh di shift B",
        "script": "Kunjungan Gemba bukan inspeksi mendadak, atau mencari kambing hitam. Dengarkan dulu "
                  "sebelum memberi saran. Jangan ganggu pekerjaan kritis. Jangan menilai dari satu siklus, "
                  "itu menyesatkan. Manoj tinggal satu jam penuh di shift B. Ia bertanya satu hal. Apa yang "
                  "membuat pekerjaan ini sulit? Jawabannya mengejutkan. Tapi apa yang harus Anda pegang?",
    },
    {
        "key": "p06", "num": 6, "title": "Genbutsu: The Real Thing",
        "points": [("The failed unit, the part, the tool", "Yaitu unit gagal"),
                   ("Record model, lot, time, station", "Catat model"),
                   ("Compare bad with good", "Bandingkan unit buruk")],
        "example": "Failed left earbuds: dull, grainy solder on the speaker wire. Good ones: bright and "
                   "smooth.",
        "example_cue": "Manoj membandingkan",
        "script": "Pegang barang nyata. Yaitu unit gagal, komponen, fixture, atau alat. Catat model, lot, "
                  "waktu, dan stasiun sebelum menyentuhnya. Periksa tanpa mengubah bukti. Bandingkan unit "
                  "buruk dengan yang baik, berdampingan, di cahaya sama. Manoj membandingkan earbud kiri "
                  "yang gagal dengan yang baik. Sambungan solder gagal tampak kusam dan kasar. Apa "
                  "penyebabnya?",
    },
    {
        "key": "p07", "num": 7, "title": "Safety Comes First",
        "points": [("Never bypass an interlock", "Jangan pernah melewati"),
                   ("Lockout before opening equipment", "Lock out dulu"),
                   ("ESD handling for electronics", "Tangani elektronik")],
        "example": "Manoj asked the technician to cool and lock out the iron before checking it.",
        "example_cue": "Manoj minta teknisi",
        "script": "Satu aturan mengalahkan rasa ingin tahu. Jangan pernah melewati interlock, atau membuka "
                  "mesin bertegangan, demi melihat barangnya. Lock out dulu, biar orang berwenang yang "
                  "melakukannya. Tangani elektronik dengan proteksi ESD, atau Anda menciptakan cacat baru. "
                  "Manoj minta teknisi mendinginkan dan me-lock out stasiun solder sebelum dicek. Bukti "
                  "aman, bukti baik. Lalu faktanya?",
    },
    {
        "key": "p08", "num": 8, "title": "Genjitsu: The Real Facts",
        "points": [("Facts, not opinions", "Ganti opini"),
                   ("jumlah dengan penyebut", "Pakai jumlah"),
                   ("A signal isn't proof", "sinyal untuk diselidiki")],
        "example": "Shift B: 22 of 1,100 (2.0%). Shift A: 9 of 1,050 (0.9%).",
        "example_cue": "Shift B gagal",
        "script": "Ganti opini dengan fakta. Tes lambat, itu opini. Median waktu tes naik dari empat puluh "
                  "enam ke enam puluh satu detik, itu fakta. Pakai jumlah dengan penyebut, dan cap waktu "
                  "tepercaya. Shift B gagal dua puluh dua dari seribu seratus. Shift A sembilan dari "
                  "sekitar seribu. Selisih itu sinyal untuk diselidiki. Tapi itukah bukti shift B penyebab?",
    },
    {
        "key": "p09", "num": 9, "title": "One Connected Investigation",
        "points": [("Define and contain first", "Rumuskan masalah"),
                   ("Place, thing, facts, together", "datangi tempatnya"),
                   ("Test causes before fixing", "Lalu uji")],
        "example": "Manoj held suspect earbuds from shift B before anything else.",
        "example_cue": "Manoj menahan",
        "script": "Bukan. Jadi pakai 3G sebagai satu penyelidikan utuh, bukan tiga kotak centang. Rumuskan "
                  "masalah dengan angka, lindungi pelanggan dulu. Lalu datangi tempatnya, periksa "
                  "barangnya, kumpulkan faktanya, bersama-sama. Lalu uji dugaan sebab, sebelum mengubah apa "
                  "pun permanen. Manoj menahan semua earbud shift B yang dicurigai. Lalu kembali ke "
                  "stasiun. Apa yang ia temukan?",
    },
    {
        "key": "p10", "num": 10, "title": "What the Place Showed",
        "points": [("Same people, same method", "memakai metode sama"),
                   ("A different soldering tip", "ujung solder"),
                   ("Changed on Monday night", "Diganti Senin")],
        "example": "Shift B's iron had a smaller tip from the spares crib. Not the standard one.",
        "example_cue": "Diambil dari gudang",
        "script": "Awalnya, tak ada yang tampak salah. Shift B memakai metode sama dengan shift A, langkah "
                  "demi langkah. Lalu Manoj mengamati ujung solder. Ujungnya lebih kecil dari stasiun shift "
                  "A. Diganti Senin malam. Diambil dari gudang suku cadang, dan bukan ujung standar. "
                  "Bisakah ujung lebih kecil membuat sambungan lebih lemah? Bagaimana Anda tahu?",
    },
    {
        "key": "p11", "num": 11, "title": "What the Facts Showed",
        "points": [("Failures by station and time", "Manoj memetakan"),
                   ("Started right after the tip change", "Mulainya sejak shift"),
                   ("A controlled trial confirmed it", "Lalu uji coba terkendali")],
        "example": "Trial: standard tip 1 failure in 300. Smaller tip: 7 in 300.",
        "example_cue": "Dengan ujung standar",
        "script": "Manoj memetakan tiap kegagalan per stasiun, waktu, dan lot. Mulainya sejak shift setelah "
                  "ujung diganti, dan hanya di stasiun itu. Lalu uji coba terkendali, disetujui "
                  "engineering, menguji kedua ujung. Dengan ujung standar, satu earbud gagal dari tiga "
                  "ratus. Dengan ujung kecil, tujuh gagal. Ujung kecil tak memberi cukup panas. Jadi apakah "
                  "shift B ceroboh?",
    },
    {
        "key": "p12", "num": 12, "title": "3G Feeds Root Cause",
        "points": [("Every why backed by evidence", "tiap mengapa"),
                   ("Never end at “operator error”", "Jangan berhenti"),
                   ("Ask what made the error possible", "Tanyakan kondisi proses")],
        "example": "Root cause: the spares crib stocked the wrong tip, and the standard didn't name it.",
        "example_cue": "Mengapa terakhir Manoj",
        "script": "Bukan. 3G memberi alat akar masalah bukti nyata. Dengan lima mengapa, tiap mengapa harus "
                  "didukung yang Anda lihat atau ukur. Jangan berhenti di salah operator, atau latihan "
                  "ulang. Tanyakan kondisi proses yang memungkinkan salah itu. Mengapa terakhir Manoj "
                  "jelas. Gudang stok ujung salah, dan standar tak sebut jenis ujung. Apa yang ia ubah?",
    },
    {
        "key": "p13", "num": 13, "title": "Fix and Verify",
        "points": [("Correct tip, named on the standard", "menyebut jenis ujung"),
                   ("Tip check at every shift start", "Cek ujung"),
                   ("Verified over five shifts", "memverifikasi hasilnya")],
        "example": "Shift B: 20 per 1,000 down to 8 per 1,000, level with shift A.",
        "example_cue": "Kegagalan shift B turun",
        "script": "Solusinya sederhana. Standar kini menyebut jenis ujung, dan gudang hanya menyetok yang "
                  "benar. Cek ujung masuk rutinitas awal shift. Lalu ia memverifikasi hasilnya lima shift "
                  "penuh, bukan satu jam bagus. Kegagalan shift B turun dari dua puluh per seribu ke "
                  "delapan, setara shift A. Shift B tak perlu dilatih ulang. Bagaimana jadikan kebiasaan "
                  "harian?",
    },
    {
        "key": "p14", "num": 14, "title": "The 30-Minute Gemba Walk",
        "points": [("Purpose and safety first", "tinjau dulu keselamatan"),
                   ("Observe, then check the thing and data", "amati proses"),
                   ("Agree containment and an owner", "sepakati penahanan")],
        "example": "Manoj's question at every stop: “What's the standard, and what's actually happening?”",
        "example_cue": "Pertanyaan favorit Manoj",
        "script": "Jadikan standard work. Dalam jalan tiga puluh menit, tinjau dulu keselamatan, gap, dan "
                  "tujuan Anda. Lalu amati proses di titik kerja selama sepuluh menit. Periksa barang "
                  "terdampak, dan cek data kunci. Tanya tim soal sebab, sepakati penahanan, tunjuk pemilik, "
                  "tanggal. Pertanyaan favorit Manoj simpel. Apa standarnya, dan apa yang sebenarnya "
                  "terjadi? Anda akan tanya apa?",
    },
    {
        "key": "p15", "num": 15, "title": "Mistakes to Avoid",
        "points": [("Managing from the dashboard", "Mengelola hanya"),
                   ("Treating one sample as the truth", "Menganggap satu sampel"),
                   ("Closing after training", "Menutup masalah")],
        "example": "Manoj now spends his first 30 minutes of every shift at the gemba.",
        "example_cue": "Kini Manoj",
        "script": "Waspadai beberapa kesalahan umum. Mengelola hanya dari dasbor. Mengandalkan wawancara, "
                  "tanpa memegang part. Menganggap satu sampel sebagai kebenaran. Mengubah setelan saat "
                  "penyelidikan, dan merusak bukti. Menutup masalah setelah pelatihan, tanpa cek apakah "
                  "berhenti. Kini Manoj menghabiskan tiga puluh menit pertama tiap shift di Gemba. Bisakah "
                  "Anda juga?",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Gemba", "sub": "Real place", "icon": "walk", "with": 0},
        {"label": "Genbutsu", "sub": "Real thing", "icon": "wave", "with": 1},
        {"label": "Genjitsu", "sub": "Real facts", "icon": "search", "with": 2}]},
    "p02": {"type": "versus", "items": [
        {"label": "Dashboard", "sub": "Shows symptoms", "icon": "chartUp", "with": 0},
        {"label": "The real place", "sub": "Shows causes", "icon": "walk", "tone": "good", "with": 2}]},
    "p03": {"type": "flow", "items": [
        {"label": "Where?", "sub": "Line 2, audio test", "icon": "pin", "with": 0},
        {"label": "What?", "sub": "Left earbud", "icon": "wave", "with": 1},
        {"label": "What occurred?", "sub": "22 of 1,100", "icon": "count", "with": 2}]},
    "p04": {"type": "steps", "items": [
        {"label": "Clear question", "with": 0}, {"label": "Owner, PPE, ESD", "with": 1},
        {"label": "Watch full cycles", "with": 2}, {"label": "Compare with standard", "with": 3}]},
    "p05": {"type": "versus", "items": [
        {"label": "Surprise inspection", "sub": "Hunting for blame", "icon": "cross", "tone": "bad", "with": 0},
        {"label": "Respectful visit", "sub": "“What makes this hard?”", "icon": "person", "tone": "good", "with": "example"}]},
    "p06": {"type": "versus", "items": [
        {"label": "Failed earbud", "sub": "Dull, grainy joint", "icon": "cross", "tone": "bad", "with": "example"},
        {"label": "Good earbud", "sub": "Bright, smooth joint", "icon": "check", "tone": "good", "with": "example"}]},
    "p07": {"type": "icons", "items": [
        {"label": "No bypassed interlocks", "icon": "lock", "with": 0},
        {"label": "Lockout first", "icon": "key", "with": 1},
        {"label": "ESD protection", "icon": "shield", "tone": "good", "with": 2}]},
    "p08": {"type": "bars", "label": "", "note": "Failures per 1,000 earbuds: a signal, not proof", "with": "example", "items": [
        {"label": "Shift A", "value": 9, "with": "example"},
        {"label": "Shift B", "value": 20, "tone": "bad", "with": "example"}]},
    "p09": {"type": "steps", "items": [
        {"label": "Define and contain", "with": 0},
        {"label": "Place", "with": 1}, {"label": "Thing", "with": 1}, {"label": "Facts", "with": 1},
        {"label": "Test causes", "with": 2}]},
    "p10": {"type": "versus", "items": [
        {"label": "Shift B tip", "sub": "Smaller, from the spares crib", "icon": "wrench", "tone": "bad", "with": 1},
        {"label": "Standard tip", "sub": "Shift A", "icon": "check", "tone": "good", "with": 1}]},
    "p11": {"type": "bars", "label": "", "note": "Controlled trial: failures in 300 earbuds", "with": "example", "items": [
        {"label": "Standard tip", "value": 1, "tone": "good", "with": "example"},
        {"label": "Smaller tip", "value": 7, "tone": "bad", "with": "example"}]},
    "p12": {"type": "steps", "items": [
        {"label": "Weak solder joints", "with": 0},
        {"label": "Smaller tip, too little heat", "with": 0},
        {"label": "Wrong tip in the spares crib", "with": "example"},
        {"label": "Tip type not on the standard", "with": "example"}]},
    "p13": {"type": "compare", "before": {"label": "Before", "value": 20}, "after": {"label": "After", "value": 8},
            "unit": "failures per 1,000 earbuds, shift B", "note": "Level with shift A, verified over 5 shifts", "with": "example"},
    "p14": {"type": "timeline", "items": [
        {"label": "Safety, gap, purpose", "sub": "0–5", "icon": "shield", "with": 0, "span": 5},
        {"label": "Observe", "sub": "5–15", "icon": "walk", "with": 1, "span": 10},
        {"label": "Thing and data", "sub": "15–22", "icon": "search", "with": 1, "span": 7},
        {"label": "Causes, owner", "sub": "22–30", "icon": "person", "tone": "good", "with": 2, "span": 8}]},
    "p15": {"type": "icons", "items": [
        {"label": "Dashboard only", "icon": "chartUp", "tone": "bad", "with": 0},
        {"label": "One sample", "icon": "count", "tone": "bad", "with": 1},
        {"label": "Closed after training", "icon": "clipboard", "tone": "bad", "with": 2}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "Which statement is a real fact (Genjitsu)?",
        "options": ["“Shift B is always careless.”",
                    "“The supplier caused it.”",
                    "“18 of 24 failures came from lot B.”"],
        "correct": 2,
        "explanation": "A fact has counts, a denominator and a scope you can check. The others are opinions, and "
                       "the supplier claim is still unproven.",
        "q_script": "Cek cepat. Pernyataan mana yang fakta nyata? Pikirkan sebentar.",
        "a_script": "Yang terakhir. Ada jumlah, penyebut, dan cakupan yang bisa dicek. Dua lainnya hanya "
                    "opini.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "The dashboard shows one shift with twice the defects. The manager wants to retrain that "
                    "shift. What first?",
        "options": ["Retrain them today: the data is clear",
                    "Go to the station, hold the failed units, and check the facts",
                    "Swap the two shifts' operators"],
        "correct": 1,
        "explanation": "A difference between shifts is a signal, not proof. Go and see: the real place, the real "
                       "thing and the real facts, before you decide on any fix.",
        "q_script": "Satu lagi, skenario. Dasbor menunjukkan satu shift dengan cacat dua kali lipat. Manajer "
                    "ingin melatih ulang shift itu. Apa yang dilakukan dulu? Coba pikirkan.",
        "a_script": "Pergi dan lihat. Datangi stasiun, pegang unit gagal, cek faktanya. Selisih antar-shift "
                    "itu sinyal, bukan bukti.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
