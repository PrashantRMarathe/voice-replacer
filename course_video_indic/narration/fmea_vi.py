"""fmea in Vietnamese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Vietnamese neural female voice (vi-VN-HoaiMyNeural).

  bash tools/build_hindi.sh fmea_vi --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "fm_vi"
NAME = "fmea_vi"
LANG = "vi"
VOICE = "vi-VN-HoaiMyNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Vietnamese script for the voice. Longest first.
SPOKEN = {
    "Gemba": "Ghem-ba",
    "FMEA": "ép em-mờ e a",
    "RPN": "e-rờ pê en-nờ",
    "SOP": "ét ô pê",
    "5G": "năm giê",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Sáu bộ phát sóng ngoài trời bị trả về, đầy nước. Hai bộ thiếu gioăng. Bốn bộ gioăng bị "
    "xoắn. Tất cả đều đã qua kiểm tra cuối. Nghe quen không? Trong bài này, bạn học FMEA, "
    "phân tích dạng lỗi và tác động. Bạn sẽ biết cách tìm rủi ro trước khi tới khách hàng. Và "
    "xử lý rủi ro lớn nhất trước. Cùng theo chân Asha, kỹ sư chất lượng ở nhà máy viễn thông."
)
OUTRO_SCRIPT = (
    "Vậy, ba điều cần nhớ. Xây chuỗi rõ ràng, từ tác động đến dạng lỗi đến nguyên nhân bạn "
    "kiểm soát được. Chấm điểm bằng bằng chứng, và đừng để con số thay phán đoán. Ưu tiên "
    "phòng ngừa, rồi chứng minh nó chạy trước khi chấm lại. Đây là việc của bạn tuần này. "
    "Chọn một bước quan trọng, và cùng nhóm viết chuỗi lỗi của nó. Làm tốt lắm. Tiếp theo, "
    "bạn sẽ học Gemba, nơi thực tế."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What FMEA Is",
        "points": [("How could it fail, and why?", "Nó hỏi sản phẩm"),
                   ("What would the effect be?", "tác động là gì"),
                   ("Act before it reaches the customer", "Rồi bạn hành động")],
        "example": "Asha's target: the housing gasket on an outdoor 5G small cell.",
        "example_cue": "Mục tiêu của Asha",
        "script": "FMEA là cách cả nhóm suy nghĩ trước khi lỗi xảy ra. Nó hỏi sản phẩm hay quy trình có thể "
                  "hỏng ra sao, và vì sao. Nó hỏi tác động là gì, và hôm nay có kiểm soát gì. Rồi bạn hành "
                  "động, trước khi lỗi tới khách hàng. Đó là chất lượng từ gốc, không phải kiểm tra. Mục "
                  "tiêu của Asha là gioăng vỏ trạm 5G nhỏ ngoài trời. Vậy bạn cần những từ nào?",
    },
    {
        "key": "p02", "num": 2, "title": "The Key Words",
        "points": [("Failure mode: how it fails", "Dạng lỗi là"),
                   ("Effect: what the customer suffers", "Tác động là điều"),
                   ("Cause: why it could happen", "Nguyên nhân là"),
                   ("Control and action", "Kiểm soát ngăn")],
        "example": "Mode: gasket twisted. Effect: water inside. Cause: no seating check.",
        "example_cue": "Với Asha",
        "script": "Hãy học năm từ. Dạng lỗi là cách yêu cầu bị hỏng. Tác động là điều xảy ra với công đoạn "
                  "sau, hoặc khách hàng. Nguyên nhân là vì sao nó có thể xảy ra. Kiểm soát ngăn nguyên "
                  "nhân, hoặc phát hiện lỗi. Và hành động giảm rủi ro. Với Asha, dạng lỗi là gioăng bị "
                  "xoắn. Tác động là nước vào trong. Bạn đoán được nguyên nhân không?",
    },
    {
        "key": "p03", "num": 3, "title": "Types of FMEA",
        "points": [("System and design FMEA", "hệ thống và thiết kế"),
                   ("Process FMEA: manufacturing steps", "FMEA quy trình"),
                   ("Clear start and end boundaries", "đặt phạm vi rõ ràng")],
        "example": "Asha's scope: from gasket pick-up to the sealed, tested housing.",
        "example_cue": "Phạm vi của Asha",
        "script": "Có vài loại. FMEA hệ thống và thiết kế xem sản phẩm và cách các bộ phận phối hợp. FMEA "
                  "máy móc xem thiết bị. FMEA quy trình xem các bước sản xuất, loại mà đa số nhóm Lean "
                  "dùng. Hãy đặt phạm vi rõ ràng, để việc dễ quản lý. Phạm vi của Asha từ lúc lấy gioăng, "
                  "đến vỏ đã kín và đã thử. Khi nào nên lập?",
    },
    {
        "key": "p04", "num": 4, "title": "When to Start or Update",
        "points": [("New product or process", "sản phẩm mới"),
                   ("Any change: material, tool, layout", "mọi thay đổi"),
                   ("After a complaint or escape", "sau khiếu nại")],
        "example": "Asha updated hers the day the six wet radios came back.",
        "example_cue": "Asha cập nhật",
        "script": "Hãy lập khi có sản phẩm mới hay quy trình mới. Cập nhật sau mọi thay đổi. Gồm vật liệu, "
                  "thiết bị, phần mềm, dụng cụ, bố trí hay phương pháp. Và cập nhật sau khiếu nại, hoặc khi "
                  "thấy một kiểm soát không hiệu quả. Một FMEA hai năm tuổi mô tả nhà máy không còn tồn "
                  "tại. Asha cập nhật ngay ngày bộ phát ướt bị trả về. Ai lập nó?",
    },
    {
        "key": "p05", "num": 5, "title": "The Team and the Inputs",
        "points": [("A cross-functional team", "Mời sản xuất"),
                   ("công nhân lâu năm", "hiểu việc thật"),
                   ("Flow chart, data, work instructions", "Mang theo dữ liệu"),
                   ("Visit the gemba before scoring", "xuống Gemba")],
        "example": "At the gemba, Asha saw two gasket sizes sharing one bin.",
        "example_cue": "Tại Gemba",
        "script": "Mời sản xuất, kỹ thuật, chất lượng, bảo trì và thử nghiệm. Có cả công nhân lâu năm hiểu "
                  "việc thật. Mang theo dữ liệu đầu vào. Lưu đồ quy trình, dữ liệu lỗi, hướng dẫn công việc "
                  "và bài học cũ. Rồi xuống Gemba trước khi chấm điểm. So cách viết với việc thật. Tại "
                  "Gemba, Asha thấy hai cỡ gioăng chung một thùng. Bạn sẽ ghi gì?",
    },
    {
        "key": "p06", "num": 6, "title": "The Seven Steps",
        "points": [("Plan, structure, function", "Lập phạm vi"),
                   ("Failure analysis", "phân tích lỗi"),
                   ("Risk analysis", "đánh giá rủi ro"),
                   ("Optimize and document", "hành động, và ghi")],
        "example": "Asha's team: one requirement and one failure chain at a time.",
        "example_cue": "Nhóm của Asha",
        "script": "Phương pháp có bảy bước. Lập phạm vi, vẽ cấu trúc, và ghi mỗi bước phải đạt gì. Rồi phân "
                  "tích lỗi, và đánh giá rủi ro. Cuối cùng, hành động, và ghi lại thay đổi. Một quy tắc đơn "
                  "giản giữ cuộc họp gọn. Nhóm của Asha làm từng yêu cầu và từng chuỗi lỗi một. Vậy yêu cầu "
                  "tốt trông thế nào?",
    },
    {
        "key": "p07", "num": 7, "title": "Write Clear Functions",
        "points": [("An action verb plus a requirement", "động từ, cộng"),
                   ("Measurable, not vague", "đo được")],
        "example": "Weak: “Fit gasket.” Strong: “Place the correct gasket fully in the groove, with no twist "
                   "or damage.”",
        "example_cue": "So sánh nhé",
        "script": "Viết mỗi chức năng là động từ, cộng yêu cầu kiểm tra được. Phải đo được, không mơ hồ. "
                  "Lắp đúng thì chẳng nói gì. So sánh nhé. Lắp gioăng. Hoặc, đặt đúng gioăng hết vào rãnh, "
                  "không xoắn, không hỏng. Câu thứ hai nói rõ nó hỏng thế nào. Thiếu, sai cỡ, chưa vào "
                  "rãnh, hoặc xoắn. Bạn viết lại một bước của mình như vậy được không?",
    },
    {
        "key": "p08", "num": 8, "title": "The Failure Chain",
        "points": [("Effect: water ingress, field failure", "Tác động là nước"),
                   ("Mode: gasket missing or twisted", "Dạng lỗi là gioăng"),
                   ("Cause: something you can control", "Nguyên nhân phải")],
        "example": "Cause: two gasket sizes in one bin, and no check that it's seated.",
        "example_cue": "Nguyên nhân của Asha",
        "script": "Giờ nối chuỗi. Tác động là nước vào, và bộ phát hỏng trên cột. Dạng lỗi là gioăng bị "
                  "thiếu, hoặc xoắn. Nguyên nhân phải là điều bạn kiểm soát được. Đừng bao giờ ghi bất cẩn "
                  "hay lỗi con người. Nguyên nhân của Asha rất cụ thể. Hai cỡ gioăng chung một thùng. Và "
                  "không gì kiểm tra gioăng đã vào rãnh. Giờ bạn thiết kế cách sửa. Nhưng rủi ro nào trước?",
    },
    {
        "key": "p09", "num": 9, "title": "Severity, Occurrence, Detection",
        "points": [("Severity: how bad the effect is", "Mức nghiêm trọng chấm"),
                   ("Occurrence: how often the cause happens", "Mức xảy ra chấm"),
                   ("Detection: how likely we catch it", "Mức phát hiện chấm"),
                   ("Every score needs evidence", "Mọi điểm phải có dữ liệu")],
        "example": "Gasket risk: Severity 8, Occurrence 5, Detection 6.",
        "example_cue": "Nhóm Asha chấm",
        "script": "Bạn chấm ba điểm, thường từ một đến mười. Mức nghiêm trọng chấm tác động tệ đến đâu. Mức "
                  "xảy ra chấm nguyên nhân xảy ra thường thế nào, với phòng ngừa hiện tại. Mức phát hiện "
                  "chấm khả năng bắt được trước khi lọt ra. Ở đây, mười nghĩa là khó bắt được. Mọi điểm "
                  "phải có dữ liệu, không theo cảm tính. Nhóm Asha chấm gioăng tám, năm và sáu. Tổng lại là "
                  "bao nhiêu?",
    },
    {
        "key": "p10", "num": 10, "title": "Chỉ số ưu tiên rủi ro",
        "points": [("RPN = Severity × Occurrence × Detection", "Chỉ số ưu tiên rủi ro nhân"),
                   ("8 × 5 × 6 = 240", "Là hai trăm"),
                   ("A guide, not a verdict", "Nhưng hãy xem nó")],
        "example": "Gasket RPN: 240, the highest on Asha's sheet.",
        "example_cue": "Đó là số cao nhất",
        "script": "Chỉ số ưu tiên rủi ro nhân ba điểm với nhau. Với gioăng, tám nhân năm nhân sáu. Là hai "
                  "trăm bốn mươi. Đó là số cao nhất trên bảng của Asha. Nhưng hãy xem nó là gợi ý, không "
                  "phải phán quyết. Điểm khác nhau có thể cho cùng RPN. Và nhóm có thể muốn chỉnh điểm cho "
                  "qua ngưỡng. Vậy bạn cần xem thêm gì?",
    },
    {
        "key": "p11", "num": 11, "title": "Severity Comes First",
        "points": [("High severity needs action anyway", "Mức nghiêm trọng cao"),
                   ("High, medium, low action priority", "Nhiều nhóm giờ dùng"),
                   ("Ask: is prevention or detection weak?", "Và luôn hỏi")],
        "example": "A safety risk with RPN 90 can matter more than a cosmetic one at 200.",
        "example_cue": "Rủi ro an toàn",
        "script": "Hãy xem mức nghiêm trọng trước. Mức nghiêm trọng cao cần hành động, dù RPN trông vừa "
                  "phải. Nhiều nhóm giờ dùng mức ưu tiên hành động, cao, vừa hoặc thấp. Cao nghĩa là hành "
                  "động, hoặc giải thích chính thức vì sao không thể. Và luôn hỏi kiểm soát nào yếu, phòng "
                  "ngừa hay phát hiện. Rủi ro an toàn chín mươi điểm có thể quan trọng hơn lỗi ngoại quan "
                  "hai trăm điểm. Bạn đồng ý không?",
    },
    {
        "key": "p12", "num": 12, "title": "Prevention vs Detection",
        "points": [("Prevention: stop the cause happening", "Kiểm soát phòng ngừa"),
                   ("Detection: catch it before release", "Kiểm soát phát hiện"),
                   ("Automatic beats human judgment", "Tự động hơn")],
        "example": "Asha's only control: a final visual check. Detection, and a weak one.",
        "example_cue": "Asha chỉ có",
        "script": "Hãy biết loại kiểm soát bạn có. Kiểm soát phòng ngừa chặn nguyên nhân, như chi tiết có "
                  "khóa định vị hay khóa công thức. Kiểm soát phát hiện bắt lỗi trước khi xuất, như cảm "
                  "biến hay phép thử. Hỏi xem mỗi cái có kiểm mọi sản phẩm không, và có bị bỏ qua được "
                  "không. Tự động hơn phán đoán người, gần như luôn luôn. Asha chỉ có kiểm tra bằng mắt "
                  "cuối cùng. Là phát hiện, và yếu. Bạn sẽ thêm gì?",
    },
    {
        "key": "p13", "num": 13, "title": "Choose Strong Actions",
        "points": [("Eliminate the cause", "Trước hết, loại bỏ"),
                   ("Prevent it: lock, key, interlock", "Tiếp theo, ngăn"),
                   ("Improve detection", "Rồi tăng phát hiện"),
                   ("Training and checklists last", "Đào tạo và danh sách kiểm tra")],
        "example": "Asha's actions: one gasket per keyed tray, a groove fixture, a presence sensor and a "
                   "leak test.",
        "example_cue": "Asha chọn",
        "script": "Có hành động mạnh hơn hành động khác. Trước hết, loại bỏ nguyên nhân bằng thiết kế, nếu "
                  "được. Tiếp theo, ngăn nó, bằng khóa, chốt hay liên động. Rồi giảm biến động. Rồi tăng "
                  "phát hiện bằng kiểm tra tự động. Đào tạo và danh sách kiểm tra là cuối cùng, khi không "
                  "có gì mạnh hơn. Asha chọn khay định vị một cỡ gioăng, đồ gá rãnh, cảm biến có mặt, và "
                  "thử rò. Có hiệu quả không?",
    },
    {
        "key": "p14", "num": 14, "title": "Verify, Then Rescore",
        "points": [("Prove it under real conditions", "chứng minh nó chạy"),
                   ("Severity stays 8: same effect", "Mức nghiêm trọng vẫn"),
                   ("Occurrence 5 → 2, Detection 6 → 2", "Mức xảy ra giảm"),
                   ("RPN 240 → 32", "RPN giảm")],
        "example": "Proof first: the sensor caught every bad sample in a 500-unit trial.",
        "example_cue": "Bằng chứng của Asha",
        "script": "Đừng chấm lại chỉ vì mua cảm biến. Hãy chứng minh nó chạy trong điều kiện thật trước. "
                  "Bằng chứng của Asha từ đợt thử năm trăm sản phẩm. Cảm biến bắt mọi mẫu lỗi. Mức nghiêm "
                  "trọng vẫn là tám, vì nước vào trong vẫn tệ như cũ. Mức xảy ra giảm còn hai, và mức phát "
                  "hiện còn hai. RPN giảm từ hai trăm bốn mươi xuống ba mươi hai. Xong việc chưa?",
    },
    {
        "key": "p15", "num": 15, "title": "Keep It Alive",
        "points": [("Update control plan, SOP, training", "Cập nhật kế hoạch kiểm soát, SOP"),
                   ("Review high risks every week", "Xem các rủi ro cao"),
                   ("Copy lessons to similar products", "Áp dụng bài học")],
        "example": "Asha's team copied the keyed tray to two other outdoor units.",
        "example_cue": "Nhóm Asha áp dụng",
        "script": "Chưa hẳn. FMEA là tài liệu sống, không phải mẫu để cất. Cập nhật kế hoạch kiểm soát, "
                  "SOP, đào tạo và đánh giá. Xem các rủi ro cao còn mở mỗi tuần, và cả bảng sau mọi khiếu "
                  "nại. Áp dụng bài học cho sản phẩm tương tự. Nhóm Asha áp dụng khay định vị cho hai bộ "
                  "ngoài trời khác. Từ đó không còn bộ phát ướt nào bị trả về. Bạn sẽ bắt đầu ở đâu?",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "flow", "items": [
        {"label": "How could it fail?", "icon": "search", "with": 0},
        {"label": "What's the effect?", "icon": "warning", "with": 1},
        {"label": "Act first", "icon": "shield", "tone": "good", "with": 2}]},
    "p02": {"type": "icons", "items": [
        {"label": "Failure mode", "sub": "How it fails", "icon": "cross", "with": 0},
        {"label": "Effect", "sub": "What it causes", "icon": "warning", "with": 1},
        {"label": "Cause", "sub": "Why it happens", "icon": "search", "with": 2},
        {"label": "Control, action", "sub": "What stops it", "icon": "shield", "tone": "good", "with": 3}]},
    "p03": {"type": "icons", "items": [
        {"label": "System", "icon": "stack", "with": 0},
        {"label": "Design", "icon": "shape", "with": 0},
        {"label": "Process", "icon": "sequence", "tone": "good", "with": 1},
        {"label": "Boundaries", "icon": "pin", "with": 2}]},
    "p04": {"type": "icons", "items": [
        {"label": "New product or process", "icon": "box", "with": 0},
        {"label": "Any change", "icon": "gear", "with": 1},
        {"label": "Complaint or escape", "icon": "warning", "tone": "bad", "with": 2}]},
    "p05": {"type": "icons", "items": [
        {"label": "Cross-functional", "icon": "person", "with": 0},
        {"label": "Operators", "icon": "hand", "with": 1},
        {"label": "Data and flow", "icon": "clipboard", "with": 2},
        {"label": "Gemba first", "icon": "walk", "tone": "good", "with": 3}]},
    "p06": {"type": "steps", "items": [
        {"label": "Plan", "with": 0}, {"label": "Structure", "with": 0},
        {"label": "Function", "with": 0}, {"label": "Failure", "with": 1},
        {"label": "Risk", "with": 2}, {"label": "Optimize", "with": 3},
        {"label": "Document", "with": 3}]},
    "p07": {"type": "versus", "items": [
        {"label": "“Fit gasket”", "sub": "Vague", "icon": "cross", "tone": "bad", "with": "example"},
        {"label": "“Correct gasket, fully seated, no twist”", "sub": "Measurable", "icon": "check", "tone": "good", "with": "example"}]},
    "p08": {"type": "flow", "items": [
        {"label": "Effect", "sub": "Water ingress", "icon": "warning", "tone": "bad", "with": 0},
        {"label": "Failure mode", "sub": "Missing or twisted", "icon": "cross", "tone": "bad", "with": 1},
        {"label": "Cause", "sub": "Mixed bin, no seating check", "icon": "search", "with": "example"}]},
    "p09": {"type": "bars", "label": "", "note": "Severity · Occurrence · Detection, 1 to 10", "with": "example", "items": [
        {"label": "Sev.", "value": 8, "tone": "bad", "with": "example"},
        {"label": "Occ.", "value": 5, "with": "example"},
        {"label": "Det.", "value": 6, "with": "example"}]},
    "p10": {"type": "stat", "value": 240, "icon": "warning", "label": "RPN for the gasket",
            "unit": "8 × 5 × 6", "with": 1},
    "p11": {"type": "ladder", "top": "HIGH", "bottom": "LOW", "items": [
        {"label": "Act, or justify why not", "icon": "warning", "tone": "bad", "with": 1},
        {"label": "Review and improve", "icon": "search", "with": 1},
        {"label": "Maintain and monitor", "icon": "check", "tone": "good", "with": 1}]},
    "p12": {"type": "versus", "items": [
        {"label": "Detection", "sub": "Final visual check", "icon": "search", "with": 1},
        {"label": "Prevention", "sub": "Stop the cause", "icon": "key", "tone": "good", "with": 0}]},
    "p13": {"type": "ladder", "top": "STRONGEST", "bottom": "WEAKEST", "items": [
        {"label": "Eliminate by design", "icon": "shape", "with": 0},
        {"label": "Prevent: key, lock", "icon": "key", "with": 1},
        {"label": "Detect automatically", "icon": "sensor", "with": 2},
        {"label": "Train, checklist", "icon": "clipboard", "with": 3}]},
    "p14": {"type": "compare", "before": {"label": "Before", "value": 240}, "after": {"label": "After", "value": 32},
            "unit": "RPN for the gasket", "note": "Occurrence 5 → 2 · Detection 6 → 2", "with": 3},
    "p15": {"type": "flow", "items": [
        {"label": "Control plan, SOP", "icon": "clipboard", "with": 0},
        {"label": "Weekly risk review", "icon": "calendar", "with": 1},
        {"label": "Copy to similar units", "icon": "sequence", "tone": "good", "with": 2}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "Which is a useful FMEA cause?",
        "options": ["Operator carelessness",
                    "Two gasket sizes share one bin at the station",
                    "Water gets inside the radio"],
        "correct": 1,
        "explanation": "A useful cause is a specific condition you can control. Carelessness is blame, and water "
                       "inside is the effect.",
        "q_script": "Kiểm tra nhanh. Cái nào là nguyên nhân hữu ích cho FMEA? Dành vài giây nhé.",
        "a_script": "Là cái thứ hai. Đó là điều kiện cụ thể bạn kiểm soát được. Bất cẩn chỉ là đổ lỗi, còn "
                    "nước vào trong là tác động.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "After adding a sensor and a leak test, the team wants to cut Severity from 8 to 4. Is "
                    "that right?",
        "options": ["Yes: the risk is lower now",
                    "No: Severity changes only if the effect changes",
                    "Yes, if the RPN stays under 100"],
        "correct": 1,
        "explanation": "Severity rates the effect. Water inside a radio is just as bad as before. The new "
                       "controls lower Occurrence and Detection, not Severity.",
        "q_script": "Thêm một câu, lần này là tình huống. Sau khi thêm cảm biến và thử rò, nhóm muốn giảm mức "
                    "nghiêm trọng từ tám xuống bốn. Đúng không? Hãy nghĩ xem.",
        "a_script": "Không. Mức nghiêm trọng chấm tác động, và nước vào trong vẫn tệ như cũ. Kiểm soát mới "
                    "giảm mức xảy ra và mức phát hiện.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
