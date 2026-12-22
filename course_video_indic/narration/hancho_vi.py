"""hancho in Vietnamese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Vietnamese neural female voice (vi-VN-HoaiMyNeural).

  bash tools/build_hindi.sh hancho_vi --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "hc_vi"
NAME = "hancho_vi"
LANG = "vi"
VOICE = "vi-VN-HoaiMyNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Vietnamese script for the voice. Longest first.
SPOKEN = {
    "Ishikawa": "I-si-ca-oa",
    "Hancho": "Han-chô",
    "Gemba": "Ghem-ba",
    "TAKT": "tắc",
    "SOP": "ét ô pê",
    "LED": "lét",
    "TV": "tê vê",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Tháng trước, chuyền thiếu hai mươi TV mỗi giờ, suốt cả ca. Không ai biết cho đến báo cáo "
    "sáng hôm sau. Lúc đó, tổn thất đã thành chuyện cũ. Nghe quen không? Bài này giúp bạn học "
    "Hancho, cách lãnh đạo ngay tại xưởng. Bạn sẽ thấy tổ trưởng phát hiện chênh lệch trong "
    "giờ đầu. Và sửa nó trước khi hết ca. Ta sẽ theo chân Sunita, Hancho mới trên chuyền TV "
    "LED."
)
OUTRO_SCRIPT = (
    "Vậy, nhớ ba điều. Lãnh đạo từ Gemba, so tiêu chuẩn với thực tế. Làm mọi chênh lệch hiện "
    "rõ, mỗi giờ, và phản ứng ngay trong ca. Và phát triển con người, để chuyền không phụ "
    "thuộc vào bạn. Hành động tuần này: viết công việc chuẩn của lãnh đạo cho một ca. Bạn làm "
    "rất tốt khi hoàn thành bài này. Tiếp theo, bạn sẽ học sơ đồ Ishikawa."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What a Hancho Is",
        "points": [("Japanese for team leader", "là tiếng Nhật"),
                   ("A leadership system, not a tool", "Đó không phải công cụ"),
                   ("Leads where the value is made", "một người dẫn dắt")],
        "example": "Sunita: twelve operators, one LED TV line, every shift's results.",
        "example_cue": "Sunita phụ trách chuyền TV LED",
        "script": "Hancho là tiếng Nhật, nghĩa là tổ trưởng, hay người lãnh đạo tuyến đầu. Đó không phải "
                  "công cụ để điền. Đó là hệ thống lãnh đạo, xoay quanh một người dẫn dắt ngay nơi tạo ra "
                  "giá trị. Gần người vận hành, gần quy trình, gần vấn đề. Sunita phụ trách chuyền TV LED "
                  "với mười hai người vận hành. Cô chịu trách nhiệm kết quả mỗi ca. Vậy Hancho suy nghĩ thế "
                  "nào?",
    },
    {
        "key": "p02", "num": 2, "title": "The Hancho Mindset",
        "points": [("What's the standard? What's actual?", "Tiêu chuẩn là gì"),
                   ("Where's the gap, and why?", "Chênh lệch ở đâu"),
                   ("Act now, then stop it repeating", "Làm gì ngay bây giờ")],
        "example": "Sunita keeps these questions on a card in her pocket.",
        "example_cue": "Sunita giữ",
        "script": "Hancho luôn hỏi cùng các câu. Tiêu chuẩn là gì? Thực tế đang ra sao? Chênh lệch ở đâu, "
                  "do đâu? Làm gì ngay bây giờ, và đổi gì để không lặp lại? Không câu nào đổ lỗi. Chỉ có "
                  "tiêu chuẩn, thực tế, chênh lệch và hành động. Sunita giữ các câu này trên thẻ nhỏ trong "
                  "túi. Vì sao chuyền cần vai trò này?",
    },
    {
        "key": "p03", "num": 3, "title": "Why Lines Need a Hancho",
        "points": [("Small gaps grow when leaders are far away", "Khi lãnh đạo xa"),
                   ("Faster response, clear ownership", "Có Hancho là"),
                   ("Daily kaizen, not just projects", "Cải tiến diễn ra")],
        "example": "Last month: a 20-TV-an-hour gap, found the next morning.",
        "example_cue": "Nhớ chênh lệch",
        "script": "Khi lãnh đạo xa quy trình, lỗi nhỏ lớn dần. Đồ gá lỏng thành dừng máy. Vài lỗi thành "
                  "khiếu nại của khách. Có Hancho là phản ứng nhanh hơn, trách nhiệm rõ mỗi ca. Tiêu chuẩn "
                  "được tuân thủ, vì có người kiểm tra. Cải tiến diễn ra mỗi ngày, không chỉ trong dự án "
                  "đặc biệt. Nhớ chênh lệch tháng trước, sáng hôm sau mới thấy? Vậy Hancho phụ trách gì?",
    },
    {
        "key": "p04", "num": 4, "title": "What a Hancho Owns",
        "points": [("Safety and quality", "An toàn trước tiên"),
                   ("Delivery and cost", "Giao hàng là"),
                   ("People and the process", "Rồi con người")],
        "example": "Sunita's rule: solve it, call support, or escalate. Know which.",
        "example_cue": "Sunita học thêm",
        "script": "Hancho phụ trách sáu mảng. An toàn trước tiên, rồi chất lượng, giữ tiêu chuẩn và cô lập "
                  "lỗi. Giao hàng là theo dõi kế hoạch với thực tế, mỗi giờ. Chi phí là giảm phế phẩm, làm "
                  "lại và dừng máy. Rồi con người và quy trình, qua đào tạo, công việc chuẩn và sẵn sàng "
                  "của chuyền. Sunita học thêm một điều. Biết khi nào tự xử lý, khi nào gọi hỗ trợ, khi nào "
                  "báo cấp trên. Ngày của cô bắt đầu thế nào?",
    },
    {
        "key": "p05", "num": 5, "title": "Before the Shift Starts",
        "points": [("Pre-shift readiness check", "Đầu tiên, sự sẵn sàng"),
                   ("A short team briefing", "Rồi họp nhanh"),
                   ("Start-up and first-piece checks", "Rồi kiểm tra khởi động")],
        "example": "Today's briefing: a model change to the 43-inch TV at 10 o'clock.",
        "example_cue": "Buổi họp hôm nay",
        "script": "Ngày của Sunita bắt đầu trước chuyền. Đầu tiên, sự sẵn sàng. Người, vật tư, máy, dụng cụ "
                  "và tài liệu đã sẵn chưa? Rồi họp nhanh. Mục tiêu, cảnh báo chất lượng, điểm an toàn, và "
                  "bài học ca trước. Rồi kiểm tra khởi động, gồm cả sản phẩm đầu tiên. Buổi họp hôm nay có "
                  "một điểm lớn. Đổi sang mẫu TV bốn mươi ba inch lúc mười giờ. Khi chuyền chạy thì sao?",
    },
    {
        "key": "p06", "num": 6, "title": "During and After the Shift",
        "points": [("Hourly plan vs actual", "Mỗi giờ"),
                   ("React to every abnormality", "Cô phản ứng"),
                   ("Coach at the process", "Cô kèm"),
                   ("A factual handover", "Cuối ca")],
        "example": "Handover note: open issues, WIP, quality status, actions and owners.",
        "example_cue": "Bàn giao gồm",
        "script": "Mỗi giờ, cô so kế hoạch với thực tế. Sản lượng, tỷ lệ đạt lần đầu, dừng máy và hàng dở "
                  "dang. Cô phản ứng với mọi bất thường, và ghi lại. Cô kèm người vận hành tại công đoạn, "
                  "không phải phòng họp. Cuối ca, cô bàn giao ca sau bằng dữ kiện, không bằng trí nhớ. Bàn "
                  "giao gồm vấn đề còn mở, tình trạng chất lượng, hành động và người phụ trách. Cô dành "
                  "nhiều thời gian nhất ở đâu?",
    },
    {
        "key": "p07", "num": 7, "title": "Leading at the Gemba",
        "points": [("Watch the real process and product", "Cô quan sát"),
                   ("Talk with the operator", "Cô trò chuyện"),
                   ("Ask questions, don't just give answers", "cô hỏi để rèn tư duy")],
        "example": "“What should be happening? What's actually happening? What changed?”",
        "example_cue": "Ba câu cô thích",
        "script": "Tại Gemba, không phải bàn giấy. Cô quan sát quy trình thật và sản phẩm thật. Cô trò "
                  "chuyện với người làm việc đó. Cô so cách làm thực tế với tiêu chuẩn. Và cô hỏi để rèn tư "
                  "duy, thay vì đưa sẵn mọi đáp án. Ba câu cô thích rất đơn giản. Lẽ ra phải thế nào? Thực "
                  "tế thế nào? Và cái gì đã thay đổi? Bạn sẽ hỏi câu nào trước?",
    },
    {
        "key": "p08", "num": 8, "title": "Leader Standard Work",
        "points": [("Checks by frequency", "liệt kê các lần kiểm tra"),
                   ("Sequence, cycle time, quality points", "Cô kiểm tra"),
                   ("Latest SOP at every station", "SOP mới nhất")],
        "example": "Sunita's list: start of shift, every hour, every model change, end of shift.",
        "example_cue": "Danh sách chạy",
        "script": "Hancho cũng cần công việc chuẩn. Công việc chuẩn của lãnh đạo liệt kê các lần kiểm tra "
                  "theo tần suất. Cô kiểm tra trình tự, thời gian chu kỳ so với TAKT, và điểm chất lượng. "
                  "Cô kiểm tra dụng cụ và đồ gá đúng chưa. SOP mới nhất phải có ở mọi trạm, và được hiểu. "
                  "Danh sách chạy đầu ca, mỗi giờ, mỗi lần đổi mẫu, và cuối ca. Danh sách của bạn có gì?",
    },
    {
        "key": "p09", "num": 9, "title": "Visual Management",
        "points": [("Plan vs actual, every hour", "Kế hoạch so với thực tế"),
                   ("Quality, downtime, open actions", "Tỷ lệ đạt lần đầu"),
                   ("See, react, record, follow up", "Mỗi số đỏ")],
        "example": "10 to 11 a.m.: plan 120 TVs, actual 98. Red.",
        "example_cue": "Mười một giờ",
        "script": "Làm chuyền dễ đọc trong nháy mắt. Kế hoạch so với thực tế, mỗi giờ. Tỷ lệ đạt lần đầu, "
                  "lỗi chính, lý do dừng máy, và hành động mở có người phụ trách. Nhưng bảng không phải đồ "
                  "trang trí. Mỗi số đỏ phải kéo theo phản ứng. Thấy, phản ứng, ghi lại, theo dõi. Mười một "
                  "giờ, bảng của Sunita chuyển đỏ. Kế hoạch, một trăm hai mươi TV. Thực tế, chín mươi tám. "
                  "Cô nên làm gì trước?",
    },
    {
        "key": "p10", "num": 10, "title": "Abnormality Response",
        "points": [("Detect, contain, call", "Phát hiện chênh lệch"),
                   ("Correct and confirm", "Sửa quy trình"),
                   ("Prevent and share", "Rồi phòng ngừa")],
        "example": "Level 1: team fixes it. Level 2: call support. Level 3: escalate to management.",
        "example_cue": "Có ba cấp",
        "script": "Làm theo quy trình phản ứng rõ ràng. Phát hiện chênh lệch, cô lập để bảo vệ khách, và "
                  "gọi đúng hỗ trợ. Sửa quy trình, và xác nhận đầu ra đã tốt lại. Rồi phòng ngừa, và chia "
                  "sẻ bài học. Có ba cấp. Cấp một, tổ tự sửa. Cấp hai, gọi chất lượng, kỹ thuật hoặc bảo "
                  "trì. Cấp ba, rủi ro an toàn hay khách hàng, báo ngay. Sunita ở cấp nào?",
    },
    {
        "key": "p11", "num": 11, "title": "Sunita's Red Hour",
        "points": [("Output: 98 against 120 an hour", "Sản lượng giảm"),
                   ("First pass yield: 98.5% to 95.8%", "Tỷ lệ đạt lần đầu"),
                   ("Work piling up before test", "Hàng ùn lại")],
        "example": "It started right after the 10 o'clock model change.",
        "example_cue": "Tất cả bắt đầu",
        "script": "Đây là điều cô thấy. Sản lượng giảm còn chín mươi tám TV mỗi giờ, so với kế hoạch một "
                  "trăm hai mươi. Tỷ lệ đạt lần đầu giảm gần ba điểm. Hàng ùn lại trước trạm kiểm tra. Ba "
                  "con số, đều đi sai hướng. Tất cả bắt đầu ngay sau lần đổi mẫu lúc mười giờ. Bạn có đến "
                  "trạm kiểm tra trước không?",
    },
    {
        "key": "p12", "num": 12, "title": "Contain, Then Go and See",
        "points": [("Hold the suspect TVs", "cô giữ lại"),
                   ("Find the bottleneck station", "tìm ra điểm nghẽn"),
                   ("Compare method with standard", "Cô so cách làm")],
        "example": "Station 6: on the new model, the panel cable took a new path, and operators bent it by "
                   "hand.",
        "example_cue": "Ở trạm sáu",
        "script": "Chưa đâu. Trước hết, cô giữ lại mọi TV nghi ngờ từ mười giờ. Khách được bảo vệ. Rồi cô "
                  "đi dọc chuyền, và tìm ra điểm nghẽn trước trạm kiểm tra. Cô so cách làm với tiêu chuẩn ở "
                  "từng trạm. Ở trạm sáu, cáp màn hình của mẫu mới đi đường khác. Đồ gá vẫn dẫn theo đường "
                  "cũ. Nên người vận hành bẻ cáp bằng tay, và vài sợi cắm không chặt. Đây là cấp một?",
    },
    {
        "key": "p13", "num": 13, "title": "Call, Correct, Confirm",
        "points": [("Level 2: call engineering", "Cô gọi kỹ thuật"),
                   ("Correct the fixture, update the SOP", "chỉnh lại thanh dẫn cáp"),
                   ("Confirm over several cycles", "xác nhận qua")],
        "example": "By 1 p.m.: 120 TVs an hour, first pass yield 98.6%.",
        "example_cue": "Đến một giờ",
        "script": "Đó là cấp hai. Cô gọi kỹ thuật, kèm dữ kiện, ảnh và các sản phẩm lỗi. Kỹ thuật chỉnh lại "
                  "thanh dẫn cáp cho mẫu mới, và SOP được cập nhật. Sunita xác nhận qua nhiều chu kỳ, không "
                  "chỉ một TV tốt. Đến một giờ, chuyền lại đạt một trăm hai mươi mỗi giờ. Tỷ lệ đạt lần đầu "
                  "là chín mươi tám phẩy sáu. Ai đảm bảo mọi ca đều biết?",
    },
    {
        "key": "p14", "num": 14, "title": "Building People",
        "points": [("Explain, show, practice, verify", "Giải thích, làm mẫu"),
                   ("Certify critical skills", "Chứng nhận kỹ năng"),
                   ("Cross-train for cover", "Đào tạo chéo")],
        "example": "Sunita trained two operators on the new cable routing before the night shift.",
        "example_cue": "Sunita đào tạo",
        "script": "Hancho xây năng lực, không tạo sự phụ thuộc. Dùng nhịp đào tạo đơn giản. Giải thích, làm "
                  "mẫu, cho thực hành, rồi kiểm tra. Chứng nhận kỹ năng then chốt trước khi ai làm một "
                  "mình. Đào tạo chéo, để một người vắng không dừng chuyền. Và kèm cách giải quyết vấn đề, "
                  "không chỉ công việc. Sunita đào tạo hai người về đường đi cáp mới, trước ca đêm. Chuyền "
                  "của bạn chạy được khi vắng bạn không?",
    },
    {
        "key": "p15", "num": 15, "title": "Measure It, Then Start",
        "points": [("KPIs hourly, daily, weekly", "Xem sản lượng"),
                   ("Audit to coach, not to blame", "Đánh giá để kèm cặp"),
                   ("A 30-day plan", "Đây là kế hoạch ba mươi ngày")],
        "example": "Week 1 roles · week 2 hourly board · week 3 skills · week 4 audit and review.",
        "example_cue": "Đây là kế hoạch ba mươi ngày",
        "script": "Đo cả kết quả lẫn kỷ luật. Xem sản lượng và dừng máy mỗi giờ, chất lượng mỗi ngày, kỹ "
                  "năng và Kaizen mỗi tuần. Số xanh mà thiếu kỷ luật sẽ không bền. Đánh giá để kèm cặp, "
                  "không phải để bắt lỗi. Đây là kế hoạch ba mươi ngày. Tuần một, xác định vai trò và công "
                  "việc chuẩn của lãnh đạo. Tuần hai, dùng bảng theo giờ. Tuần ba, kỹ năng và kèm cặp. Tuần "
                  "bốn, đánh giá và xem xét. Bạn bắt đầu tuần nào?",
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
        "q_script": "Kiểm tra nhanh. Việc chính của Hancho là gì? Nghĩ vài giây nhé.",
        "a_script": "Đáp án thứ hai. Lãnh đạo tại Gemba. Giữ tiêu chuẩn, phản ứng với chênh lệch, và phát "
                    "triển con người.",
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
        "q_script": "Thêm một câu, lần này là tình huống. Bảng theo giờ chuyển đỏ, và sản phẩm nghi ngờ có "
                    "thể có rủi ro an toàn. Đây là cấp phản ứng nào? Hãy nghĩ nhé.",
        "a_script": "Đó là cấp ba. Cô lập sản phẩm, và báo ngay cho quản lý. Rủi ro an toàn không bao giờ "
                    "chờ.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
