"""gemba in Vietnamese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Vietnamese neural female voice (vi-VN-HoaiMyNeural).

  bash tools/build_hindi.sh gemba_vi --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "gb_vi"
NAME = "gemba_vi"
LANG = "vi"
VOICE = "vi-VN-HoaiMyNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Vietnamese script for the voice. Longest first.
SPOKEN = {
    "Genbutsu": "Ghen-bút-xư",
    "Genjitsu": "Ghen-dzít-xư",
    "Hancho": "Han-chô",
    "Gemba": "Ghem-ba",
    "PPE": "pê pê e",
    "ESD": "e ét đê",
    "3G": "ba giê",
    "G": "giê",
    "A": "a",
    "B": "bê",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Bảng số liệu nói ca B làm ẩu. Số tai nghe hỏng ở khâu kiểm tra âm thanh gấp đôi ca A. Kế "
    "hoạch rất đơn giản. Đào tạo lại ca B. Chưa ai xem một chiếc tai nghe hỏng nào. Nghe quen "
    "không? Bài này, bạn học về Gemba và 3G đằng sau nó. Bạn sẽ biết cách đến nơi thực tế, "
    "xem vật thực tế và kiểm tra sự thật. Ta theo chân Manoj, tổ trưởng một chuyền tai nghe "
    "không dây."
)
OUTRO_SCRIPT = (
    "Vậy, hãy nhớ ba điều. Đến nơi thực tế, xem chu kỳ thật trước khi quyết định. Cầm vật "
    "thực tế, và so với cái tốt. Kiểm tra sự thật, với số đếm, thời gian và mẫu số. Việc của "
    "bạn tuần này. Chọn một vấn đề lặp lại, và đi 3G ba mươi phút. Bạn đã làm rất tốt. Tiếp "
    "theo, bạn sẽ học Hancho, lãnh đạo tại xưởng."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "Go and See",
        "points": [("Gemba: the real place", "Gemba nghĩa là"),
                   ("Genbutsu: the real thing", "Genbutsu nghĩa là"),
                   ("Genjitsu: the real facts", "Genjitsu nghĩa là")],
        "example": "Manoj's rule: no decision on shift B until he'd held a failed earbud.",
        "example_cue": "Manoj đặt một quy tắc",
        "script": "Lean có một thói quen đơn giản. Đi và xem, rồi mới quyết định. Đó là ba từ tiếng Nhật, "
                  "thường gọi là 3G. Gemba nghĩa là nơi thực tế, nơi công việc diễn ra. Genbutsu nghĩa là "
                  "vật thực tế, như chi tiết hỏng. Genjitsu nghĩa là sự thật. Manoj đặt một quy tắc. Không "
                  "quyết định gì về ca B, khi chưa cầm tai nghe hỏng trong tay. Vì sao điều đó quan trọng?",
    },
    {
        "key": "p02", "num": 2, "title": "Why Reports Aren't Enough",
        "points": [("Dashboards show symptoms", "Bảng số liệu cho thấy"),
                   ("Reports hide the context", "Báo cáo che đi"),
                   ("Facts stop the blame", "Sự thật chặn")],
        "example": "The dashboard showed shift B's failures. It didn't show why.",
        "example_cue": "Bảng số liệu của Manoj",
        "script": "Vì báo cáo chỉ kể một phần câu chuyện. Bảng số liệu cho thấy triệu chứng, không phải "
                  "nguyên nhân. Báo cáo che đi trình tự, cách làm tạm và bối cảnh. Một chi tiết, đồ gá hay "
                  "trạm làm việc thường có bằng chứng mà bảng tính không có. Sự thật chặn việc đổ lỗi, và "
                  "tiền lãng phí cho cách sửa sai. Bảng số liệu của Manoj cho thấy ca B hỏng nhiều hơn. "
                  "Nhưng không nói vì sao. Vậy bắt đầu từ đâu?",
    },
    {
        "key": "p03", "num": 3, "title": "3G in One View",
        "points": [("Where did it happen?", "Gemba hỏi"),
                   ("What exactly was affected?", "Genbutsu hỏi"),
                   ("What actually occurred?", "Genjitsu hỏi")],
        "example": "Line 2 · audio test · left earbud · 22 of 1,100 on shift B",
        "example_cue": "Với Manoj",
        "script": "Hãy xem mỗi G là một câu hỏi. Gemba hỏi, việc xảy ra ở đâu? Chuyền, trạm, bước. Genbutsu "
                  "hỏi, chính xác cái gì bị ảnh hưởng? Sản phẩm, chi tiết, dụng cụ. Genjitsu hỏi, thực tế "
                  "đã xảy ra gì? Thời gian, số đếm, số đo. Với Manoj, đó là chuyền hai, khâu kiểm tra âm "
                  "thanh, tai nghe trái. Hai mươi hai lỗi trên một nghìn một trăm, ở ca B. Vậy hãy đến nơi "
                  "đó.",
    },
    {
        "key": "p04", "num": 4, "title": "Gemba: The Real Place",
        "points": [("Have a clear question", "Bắt đầu bằng một câu hỏi rõ ràng"),
                   ("Tell the area owner, wear the PPE", "Báo người phụ trách khu vực"),
                   ("Watch several full cycles", "Quan sát vài chu kỳ"),
                   ("Compare with the standard", "So sánh điều bạn thấy")],
        "example": "Manoj's question: what's different at audio test on shift B?",
        "example_cue": "Câu hỏi của Manoj",
        "script": "Bắt đầu bằng một câu hỏi rõ ràng và một quy trình cụ thể. Báo người phụ trách khu vực, "
                  "và tuân thủ quy định PPE và ESD. Quan sát vài chu kỳ trọn vẹn, không can thiệp. So sánh "
                  "điều bạn thấy với công việc chuẩn. Rồi hỏi trung lập, ghi lại mọi khác biệt kèm thời "
                  "gian và nơi chốn. Câu hỏi của Manoj rất ngắn. Khâu kiểm tra âm thanh ca B có gì khác? Ở "
                  "đó nên cư xử ra sao?",
    },
    {
        "key": "p05", "num": 5, "title": "Gemba Manners",
        "points": [("không phải là kiểm tra bất ngờ", "không phải là kiểm tra"),
                   ("Listen before suggesting", "Hãy lắng nghe trước"),
                   ("Never judge from one cycle", "Đừng bao giờ đánh giá")],
        "example": "Manoj stayed through a full shift B hour, and asked: “What makes this job hard?”",
        "example_cue": "Manoj ở lại trọn một giờ với ca B",
        "script": "Đi Gemba không phải là kiểm tra bất ngờ, hay tìm người để đổ lỗi. Hãy lắng nghe trước "
                  "khi góp ý. Đừng cắt ngang việc quan trọng. Đừng bao giờ đánh giá từ một chu kỳ, vì nó có "
                  "thể sai lệch. Manoj ở lại trọn một giờ với ca B. Anh hỏi một câu. Điều gì làm việc này "
                  "khó với bạn? Câu trả lời làm anh bất ngờ. Nhưng bạn nên cầm gì trong tay?",
    },
    {
        "key": "p06", "num": 6, "title": "Genbutsu: The Real Thing",
        "points": [("The failed unit, the part, the tool", "Đó là sản phẩm hỏng"),
                   ("Record model, lot, time, station", "Ghi lại mã hàng"),
                   ("Compare bad with good", "So sánh sản phẩm lỗi")],
        "example": "Failed left earbuds: dull, grainy solder on the speaker wire. Good ones: bright and "
                   "smooth.",
        "example_cue": "Manoj so tai nghe",
        "script": "Hãy cầm vật thực tế. Đó là sản phẩm hỏng, linh kiện, đồ gá hay dụng cụ. Ghi lại mã hàng, "
                  "lô, thời gian và trạm trước khi chạm vào. Kiểm tra mà không làm thay đổi bằng chứng. So "
                  "sánh sản phẩm lỗi với sản phẩm tốt, cạnh nhau, cùng ánh sáng. Manoj so tai nghe trái "
                  "hỏng với cái tốt. Mối hàn hỏng trông xỉn và sần. Điều gì gây ra điều đó?",
    },
    {
        "key": "p07", "num": 7, "title": "Safety Comes First",
        "points": [("Never bypass an interlock", "Không bao giờ vô hiệu"),
                   ("Lockout before opening equipment", "Khóa nguồn trước"),
                   ("ESD handling for electronics", "Cầm linh kiện điện tử")],
        "example": "Manoj asked the technician to cool and lock out the iron before checking it.",
        "example_cue": "Manoj nhờ kỹ thuật viên",
        "script": "Một quy tắc quan trọng hơn sự tò mò. Không bao giờ vô hiệu khóa liên động, hay mở thiết "
                  "bị đang có điện, chỉ để xem. Khóa nguồn trước, để người có chuyên môn làm. Cầm linh kiện "
                  "điện tử có bảo vệ ESD, nếu không bạn sẽ tạo lỗi mới khi điều tra. Manoj nhờ kỹ thuật "
                  "viên để nguội và khóa trạm hàn trước khi kiểm tra. Bằng chứng an toàn là bằng chứng tốt. "
                  "Còn sự thật thì sao?",
    },
    {
        "key": "p08", "num": 8, "title": "Genjitsu: The Real Facts",
        "points": [("Facts, not opinions", "Thay ý kiến"),
                   ("số đếm có mẫu số", "Dùng số đếm"),
                   ("A signal isn't proof", "là tín hiệu")],
        "example": "Shift B: 22 of 1,100 (2.0%). Shift A: 9 of 1,050 (0.9%).",
        "example_cue": "Ca B có",
        "script": "Thay ý kiến bằng sự thật. Kiểm tra chậm là ý kiến. Thời gian kiểm tra trung vị tăng từ "
                  "bốn mươi sáu lên sáu mươi mốt giây là sự thật. Dùng số đếm có mẫu số, và mốc thời gian "
                  "đáng tin. Ca B có hai mươi hai lỗi trên một nghìn một trăm. Ca A có chín trên khoảng một "
                  "nghìn. Khác biệt đó là tín hiệu để điều tra. Nhưng có chứng minh ca B gây ra không?",
    },
    {
        "key": "p09", "num": 9, "title": "One Connected Investigation",
        "points": [("Define and contain first", "Xác định vấn đề"),
                   ("Place, thing, facts, together", "đến nơi đó"),
                   ("Test causes before fixing", "Rồi thử")],
        "example": "Manoj held suspect earbuds from shift B before anything else.",
        "example_cue": "Manoj giữ lại",
        "script": "Không. Hãy dùng 3G như một cuộc điều tra liền mạch, không phải ba ô để đánh dấu. Xác "
                  "định vấn đề bằng con số, và bảo vệ khách hàng trước. Rồi đến nơi đó, xem vật, thu thập "
                  "sự thật, cùng lúc. Rồi thử các nguyên nhân, trước khi thay đổi lâu dài. Manoj giữ lại "
                  "mọi tai nghe nghi ngờ của ca B trước. Rồi anh quay lại trạm. Nơi đó cho anh thấy gì?",
    },
    {
        "key": "p10", "num": 10, "title": "What the Place Showed",
        "points": [("Same people, same method", "làm cùng phương pháp"),
                   ("A different soldering tip", "đầu mỏ hàn"),
                   ("Changed on Monday night", "thay vào tối thứ Hai")],
        "example": "Shift B's iron had a smaller tip from the spares crib. Not the standard one.",
        "example_cue": "Nó lấy từ kho",
        "script": "Lúc đầu, không có gì sai. Ca B làm cùng phương pháp như ca A, từng bước. Rồi Manoj nhìn "
                  "kỹ đầu mỏ hàn. Nó nhỏ hơn đầu ở trạm ca A. Nó được thay vào tối thứ Hai. Nó lấy từ kho "
                  "phụ tùng, và không phải đầu chuẩn. Đầu nhỏ hơn có làm mối hàn yếu hơn không? Bạn sẽ kiểm "
                  "chứng thế nào?",
    },
    {
        "key": "p11", "num": 11, "title": "What the Facts Showed",
        "points": [("Failures by station and time", "Manoj vẽ"),
                   ("Started right after the tip change", "bắt đầu từ ca sau"),
                   ("A controlled trial confirmed it", "Rồi một thử nghiệm có kiểm soát")],
        "example": "Trial: standard tip 1 failure in 300. Smaller tip: 7 in 300.",
        "example_cue": "Với đầu chuẩn",
        "script": "Manoj vẽ mọi lỗi theo trạm, thời gian và lô. Lỗi bắt đầu từ ca sau khi thay đầu, và chỉ "
                  "ở trạm đó. Rồi một thử nghiệm có kiểm soát, được kỹ thuật duyệt, thử cả hai đầu. Với đầu "
                  "chuẩn, một tai nghe hỏng trên ba trăm. Với đầu nhỏ, bảy cái hỏng. Đầu nhỏ không truyền "
                  "đủ nhiệt vào mối hàn. Vậy rốt cuộc ca B có ẩu không?",
    },
    {
        "key": "p12", "num": 12, "title": "3G Feeds Root Cause",
        "points": [("Every why backed by evidence", "mỗi tại sao"),
                   ("Never end at “operator error”", "Đừng dừng"),
                   ("Ask what made the error possible", "Hãy hỏi điều kiện quy trình")],
        "example": "Root cause: the spares crib stocked the wrong tip, and the standard didn't name it.",
        "example_cue": "Câu tại sao cuối của Manoj",
        "script": "Không. 3G cho công cụ tìm nguyên nhân gốc bằng chứng thật. Với năm lần tại sao, mỗi tại "
                  "sao phải dựa trên điều bạn thấy hoặc đo. Đừng dừng ở lỗi người vận hành, hay đào tạo "
                  "thêm. Hãy hỏi điều kiện quy trình nào gây ra lỗi. Câu tại sao cuối của Manoj rất rõ. Kho "
                  "phụ tùng để sai đầu, và tiêu chuẩn không ghi loại đầu. Vậy anh đã thay đổi gì?",
    },
    {
        "key": "p13", "num": 13, "title": "Fix and Verify",
        "points": [("Correct tip, named on the standard", "ghi loại đầu"),
                   ("Tip check at every shift start", "Kiểm tra đầu"),
                   ("Verified over five shifts", "xác nhận kết quả")],
        "example": "Shift B: 20 per 1,000 down to 8 per 1,000, level with shift A.",
        "example_cue": "Lỗi ca B giảm",
        "script": "Cách sửa rất đơn giản. Tiêu chuẩn giờ ghi loại đầu, và kho chỉ để đầu đúng. Kiểm tra đầu "
                  "được thêm vào đầu ca. Rồi anh xác nhận kết quả qua năm ca trọn vẹn, không phải một giờ "
                  "tốt. Lỗi ca B giảm từ hai mươi xuống tám trên một nghìn, bằng ca A. Và ca B không cần "
                  "đào tạo lại. Làm sao biến điều này thành thói quen hằng ngày?",
    },
    {
        "key": "p14", "num": 14, "title": "The 30-Minute Gemba Walk",
        "points": [("Purpose and safety first", "xem lại an toàn"),
                   ("Observe, then check the thing and data", "quan sát quy trình"),
                   ("Agree containment and an owner", "thống nhất ngăn chặn")],
        "example": "Manoj's question at every stop: “What's the standard, and what's actually happening?”",
        "example_cue": "Câu hỏi yêu thích của Manoj",
        "script": "Hãy biến nó thành công việc chuẩn. Trong ba mươi phút đi bộ, trước hết xem lại an toàn, "
                  "sai lệch và mục đích. Rồi quan sát quy trình tại điểm làm việc mười phút. Kiểm tra vật "
                  "bị ảnh hưởng, và số liệu chính. Hỏi nhóm về nguyên nhân, thống nhất ngăn chặn, và giao "
                  "người phụ trách kèm ngày. Câu hỏi yêu thích của Manoj rất đơn giản. Chuẩn là gì, và thực "
                  "tế đang ra sao? Bạn sẽ hỏi gì?",
    },
    {
        "key": "p15", "num": 15, "title": "Mistakes to Avoid",
        "points": [("Managing from the dashboard", "Chỉ quản lý"),
                   ("Treating one sample as the truth", "Coi một mẫu"),
                   ("Closing after training", "Đóng vấn đề")],
        "example": "Manoj now spends his first 30 minutes of every shift at the gemba.",
        "example_cue": "Giờ Manoj",
        "script": "Hãy tránh vài lỗi thường gặp. Chỉ quản lý từ bảng số liệu. Dựa vào phỏng vấn, không cầm "
                  "chi tiết. Coi một mẫu là sự thật. Đổi thông số khi đang điều tra, làm mất bằng chứng. "
                  "Đóng vấn đề sau đào tạo, không kiểm tra nó đã dừng chưa. Giờ Manoj dành ba mươi phút đầu "
                  "mỗi ca ở Gemba. Bạn làm vậy được không?",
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
        "q_script": "Kiểm tra nhanh. Câu nào sau đây là sự thật? Hãy nghĩ vài giây.",
        "a_script": "Là câu cuối. Nó có số đếm, mẫu số và phạm vi bạn kiểm tra được. Hai câu kia chỉ là ý "
                    "kiến.",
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
        "q_script": "Thêm một câu, lần này là tình huống. Bảng số liệu cho thấy một ca có lỗi gấp đôi. Quản "
                    "lý muốn đào tạo lại ca đó. Việc gì nên làm trước? Hãy suy nghĩ.",
        "a_script": "Đi và xem. Đến trạm, cầm sản phẩm hỏng, và kiểm tra sự thật. Khác biệt giữa các ca là "
                    "tín hiệu, không phải bằng chứng.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
