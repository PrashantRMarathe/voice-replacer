"""elimination_of_waste in Vietnamese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Vietnamese neural female voice (vi-VN-HoaiMyNeural).

  bash tools/build_hindi.sh elimination_of_waste_vi --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "ew_vi"
NAME = "elimination_of_waste_vi"
LANG = "vi"
VOICE = "vi-VN-HoaiMyNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Vietnamese script for the voice. Longest first.
SPOKEN = {
    "Elimination of Waste": "i-li-mi-nây-sần ộp guết",
    "TIMWOODS": "tim-gút",
    "Pareto": "Pa-rê-tô",
    "Gemba": "Ghem-ba",
    "Muda": "Mu-đa",
    "ECRS": "e xê e-rờ ét",
    "FMEA": "ép em-mờ e a",
    "SOP": "ét ô pê",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Mỗi tháng, một nghìn năm trăm loa thanh phải làm lại. Mỗi chiếc tốn bốn mươi hai rupi để "
    "sửa. Chưa ai cộng lại cả. Nghe quen không? Trong bài này, bạn sẽ học Elimination of "
    "Waste. Bạn sẽ biết cách tìm việc khách không trả tiền, loại bỏ nguyên nhân, và chứng "
    "minh kết quả. Cùng theo chân Deepak, quản lý sản xuất trên chuyền loa thanh."
)
OUTRO_SCRIPT = (
    "Vậy, nhớ ba điều. Lãng phí là mọi thứ khách không trả tiền, nhưng không bao giờ là kiểm "
    "tra an toàn hay chất lượng. Tìm nó bằng sự thật tại Gemba, không bằng ý kiến. Và bỏ "
    "nguyên nhân, rồi chứng minh kết quả và giữ vững. Việc của bạn tuần này. Đi chuyền ba "
    "mươi phút, và ghi ba lãng phí dưới dạng sự thật. Làm tốt lắm khi hoàn thành bài này. "
    "Tiếp theo, bạn sẽ học FMEA, phân tích dạng lỗi và tác động."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Waste Really Is",
        "points": [("Uses resources, adds no customer value", "Lãng phí là mọi hoạt động"),
                   ("Not one-time cost cutting", "không phải đợt cắt giảm một lần"),
                   ("Remove the cause, prevent it returning", "bỏ nguyên nhân gốc")],
        "example": "Deepak's line: 1,500 soundbars reworked every month.",
        "example_cue": "Trên chuyền của Deepak",
        "script": "Bắt đầu với định nghĩa. Lãng phí là mọi hoạt động tốn thời gian, chỗ, vật tư hay công "
                  "sức, mà không tạo giá trị cho khách. Loại bỏ nó không phải đợt cắt giảm một lần. Bạn tìm "
                  "lãng phí, bỏ nguyên nhân gốc, và chặn nó quay lại. Trên chuyền của Deepak, mỗi tháng một "
                  "nghìn năm trăm loa thanh phải làm lại. Vậy sao biết đâu là giá trị, đâu là lãng phí?",
    },
    {
        "key": "p02", "num": 2, "title": "The Value Test",
        "points": [("Changes the product", "Nó thay đổi sản phẩm"),
                   ("The customer would pay for it", "Khách sẵn sàng trả tiền"),
                   ("Done right, the first time", "làm đúng ngay lần đầu"),
                   ("Else: necessary, or pure waste", "Còn lại là việc cần thiết")],
        "example": "Fitting the speaker: value. Re-fitting it after a rattle: pure waste.",
        "example_cue": "Lắp loa là giá trị",
        "script": "Dùng phép thử giá trị đơn giản. Một việc chỉ tạo giá trị khi đủ ba điều. Nó thay đổi sản "
                  "phẩm. Khách sẵn sàng trả tiền cho thay đổi đó. Và nó làm đúng ngay lần đầu. Còn lại là "
                  "việc cần thiết, như kiểm tra pháp lý, hoặc lãng phí thuần. Lắp loa là giá trị. Lắp lại "
                  "vì kêu rè là lãng phí. Bao nhiêu việc trong ngày của bạn qua được phép thử?",
    },
    {
        "key": "p03", "num": 3, "title": "Why It Matters",
        "points": [("Faster flow, shorter lead time", "việc chảy nhanh hơn"),
                   ("Fewer defects and less rework", "Ít lỗi hơn"),
                   ("Capacity released, no new spend", "Bạn giải phóng người"),
                   ("Ideas from the people doing the work", "mọi người được dùng")],
        "example": "Deepak's target: free capacity for a new model, without adding a shift.",
        "example_cue": "Deepak cần chỗ",
        "script": "Sao phải bận tâm? Vì lãng phí che giấu năng lực. Bỏ nó đi, việc chảy nhanh hơn, thời "
                  "gian chờ giảm. Ít lỗi hơn là ít làm lại, ít hàng trả về. Bạn giải phóng người, máy, mặt "
                  "bằng và tiền, không cần đầu tư mới. Và mọi người được dùng ý tưởng của mình. Deepak cần "
                  "chỗ cho mẫu loa mới, mà không thêm ca. Năng lực dư của bạn sẽ đến từ đâu?",
    },
    {
        "key": "p04", "num": 4, "title": "Three Guardrails",
        "points": [("Safety and quality checks aren't waste", "Đừng bao giờ gọi kiểm tra an toàn"),
                   ("Don't push waste onto someone else", "Đừng đẩy lãng phí"),
                   ("People are never the waste", "con người không bao giờ")],
        "example": "The final audio test stays. It protects the customer.",
        "example_cue": "Trên chuyền của Deepak",
        "script": "Trước khi cắt, có ba giới hạn. Đừng bao giờ gọi kiểm tra an toàn hay chất lượng là lãng "
                  "phí, trừ khi đánh giá rủi ro duyệt. Đừng đẩy lãng phí sang ca khác, nhà cung cấp hay "
                  "khách. Chuyển đi không phải là loại bỏ. Và con người không bao giờ là lãng phí. Kỹ năng "
                  "bỏ phí mới là. Trên chuyền của Deepak, bài thử âm thanh cuối vẫn giữ. Nó bảo vệ mọi "
                  "khách hàng. Vậy tìm những lãng phí nào?",
    },
    {
        "key": "p05", "num": 5, "title": "The Eight Wastes",
        "points": [("Transport, inventory, motion, waiting", "Vận chuyển, tồn kho"),
                   ("Overproduction, overprocessing", "sản xuất thừa"),
                   ("Defects, unused skills", "lỗi và kỹ năng bỏ phí")],
        "example": "Remember them as TIMWOODS.",
        "example_cue": "Hãy nhớ là TIMWOODS",
        "script": "Lean chia lãng phí thành tám loại. Bạn sẽ gặp lại trong bài Muda. Vận chuyển, tồn kho, "
                  "thao tác và chờ đợi. Rồi sản xuất thừa, và gia công thừa, tức làm nhiều hơn khách cần. "
                  "Cuối cùng, lỗi và kỹ năng bỏ phí. Hãy nhớ là TIMWOODS. Loại nào cũng nấp trên mọi "
                  "chuyền, cả chuyền của bạn. Kỹ năng thật không phải gọi tên. Mà là thấy chúng trên chuyền "
                  "của mình. Vậy nhìn thế nào?",
    },
    {
        "key": "p06", "num": 6, "title": "The Waste Walk",
        "points": [("Go to the gemba during normal work", "Xuống Gemba"),
                   ("Record facts, never blame", "Ghi lại sự thật"),
                   ("Where, what, how long, how often", "Ghi nơi xảy ra")],
        "example": "Fact: “Four operators waited 12 minutes for missing grilles.” Opinion: “Stores is always "
                   "late.”",
        "example_cue": "So sánh hai câu này",
        "script": "Hãy đi tìm lãng phí. Xuống Gemba lúc sản xuất bình thường, không phải lúc có khách thăm. "
                  "Ghi lại sự thật, và đừng đổ lỗi cho ai. Ghi nơi xảy ra, sản phẩm nào, bao lâu, bao "
                  "thường xuyên. Quan sát người, linh kiện và giấy tờ. So sánh hai câu này. Bốn công nhân "
                  "chờ mười hai phút vì thiếu lưới loa. Hoặc, kho lúc nào cũng trễ. Chỉ câu đầu cho biết "
                  "nhìn ở đâu, và lớn cỡ nào. Bạn sửa được câu nào?",
    },
    {
        "key": "p07", "num": 7, "title": "What Deepak Found",
        "points": [("Waiting for late kits", "Công nhân chờ"),
                   ("Reaching and walking for tools", "với tay và đi lấy"),
                   ("A duplicate barcode scan", "cùng mã vạch"),
                   ("Rework: buzzing soundbars", "lớn nhất")],
        "example": "Rework was the biggest: 1,500 buzzing soundbars a month.",
        "example_cue": "lớn nhất",
        "script": "Trong một giờ, nhóm Deepak ghi kín một trang. Công nhân chờ bộ linh kiện đến trễ. Họ với "
                  "tay và đi lấy tua vít mỗi chu kỳ. Khâu đóng gói quét cùng mã vạch hai lần, trên hai hệ "
                  "thống. Nhưng lớn nhất là làm lại. Mỗi tháng một nghìn năm trăm loa thanh trượt bài thử "
                  "rè, và quay về bàn sửa. Làm sao đo bao nhiêu thời gian thật sự là giá trị?",
    },
    {
        "key": "p08", "num": 8, "title": "Measure the Flow",
        "points": [("Flow efficiency = value time ÷ lead time", "Hiệu suất dòng chảy là"),
                   ("18 min of value in 240 min", "mười tám phút"),
                   ("Only 7.5% of the time adds value", "bảy phẩy năm")],
        "example": "A soundbar spends 4 hours in the plant. Only 18 minutes change it.",
        "example_cue": "Một loa thanh ở",
        "script": "Hãy gắn một con số. Hiệu suất dòng chảy là thời gian tạo giá trị, chia cho tổng thời "
                  "gian chờ. Một loa thanh ở trong nhà máy Deepak bốn giờ. Chỉ mười tám phút thật sự thay "
                  "đổi nó. Đó là hiệu suất dòng chảy bảy phẩy năm phần trăm. Còn lại là chờ, di chuyển, "
                  "kiểm tra hay sửa. Đừng hoảng. Lúc đầu vậy là bình thường. Nhưng nên tấn công lãng phí "
                  "nào trước?",
    },
    {
        "key": "p09", "num": 9, "title": "Find the Root Cause",
        "points": [("Pareto: pick the biggest loss", "Dùng biểu đồ Pareto"),
                   ("Ask why, with evidence", "Rồi hỏi tại sao"),
                   ("Fix the cause, not the symptom", "Sửa nguyên nhân")],
        "example": "Root cause: no fixed route for the speaker wire, so it touched the cone.",
        "example_cue": "Dây không có",
        "script": "Dùng biểu đồ Pareto, chọn tổn thất lớn nhất trước. Với Deepak, đó là làm lại. Rồi hỏi "
                  "tại sao, có bằng chứng. Sao loa thanh kêu rè? Dây loa chạm màng loa. Tại sao? Dây không "
                  "có đường cố định, nên mỗi người đặt một kiểu. Đó là lỗi quy trình, không phải người cẩu "
                  "thả. Sửa nguyên nhân, không sửa triệu chứng. Vậy bạn chọn biện pháp nào?",
    },
    {
        "key": "p10", "num": 10, "title": "Countermeasures: ECRS",
        "points": [("Eliminate the unnecessary", "Loại bỏ việc"),
                   ("Combine tasks or checks", "Gộp việc"),
                   ("Rearrange sequence or layout", "Sắp xếp lại"),
                   ("Simplify what's left", "Đơn giản hóa")],
        "example": "A wire-routing clip, kit carts at the line, one scan instead of two.",
        "example_cue": "Nhóm Deepak chọn",
        "script": "Hãy nghĩ ECRS. Loại bỏ việc không cần. Gộp việc hay kiểm tra nên đi cùng nhau. Sắp xếp "
                  "lại trình tự hay bố trí. Đơn giản hóa phần còn lại, và làm cho dễ nhìn. Nhóm Deepak chọn "
                  "ba thay đổi. Một kẹp nhỏ để dây loa chỉ đi một đường. Xe linh kiện đưa đến chuyền mỗi "
                  "giờ. Và quét một lần khi đóng gói thay vì hai. Mỗi thay đổi ứng với chữ nào của ECRS?",
    },
    {
        "key": "p11", "num": 11, "title": "The Cost of Defects",
        "points": [("Internal: scrap, rework, retest", "Lỗi nội bộ"),
                   ("External: returns, warranty, freight", "Lỗi bên ngoài"),
                   ("Every repair hides more waste", "mỗi lần sửa")],
        "example": "Rework: ₹42 per soundbar, 1,500 a month.",
        "example_cue": "Mỗi lần làm lại",
        "script": "Lỗi là lãng phí đắt nhất. Lỗi nội bộ là phế phẩm, làm lại, thử lại và dừng chuyền. Lỗi "
                  "bên ngoài là hàng trả về, khiếu nại bảo hành và vận chuyển gấp. Và mỗi lần sửa giấu thêm "
                  "lãng phí, như bốc dỡ, chờ và giấy tờ. Loa rè bị mở ra, đi lại dây, thử lại và ghi sổ lần "
                  "nữa. Mỗi lần làm lại trên chuyền Deepak tốn bốn mươi hai rupi. Một nghìn năm trăm lần "
                  "mỗi tháng, cộng lại rất nhanh. Vậy kẹp có hiệu quả không?",
    },
    {
        "key": "p12", "num": 12, "title": "The Results",
        "points": [("Rework: 1,500 down to 300 a month", "Làm lại giảm"),
                   ("First pass yield up to 99%", "Tỷ lệ đạt ngay lần đầu"),
                   ("Reaching for tools: 22 s down to 13 s", "với lấy dụng cụ")],
        "example": "Same people, same shift. Room for the new model.",
        "example_cue": "Cùng người",
        "script": "Có, sau bốn tuần thử. Làm lại giảm từ một nghìn năm trăm xuống ba trăm loa thanh mỗi "
                  "tháng. Tỷ lệ đạt ngay lần đầu lên chín mươi chín phần trăm. Có xe linh kiện và dụng cụ "
                  "trong tầm tay, thời gian với lấy dụng cụ giảm từ hai mươi hai giây xuống mười ba giây "
                  "mỗi chu kỳ. Cùng người, cùng ca, giờ có chỗ cho mẫu mới. Nhưng đáng bao nhiêu tiền?",
    },
    {
        "key": "p13", "num": 13, "title": "Proving the Money",
        "points": [("Savings = avoided cost − cost of the fix", "Tiết kiệm là"),
                   ("Separate hard savings from capacity", "Tách tiết kiệm thật"),
                   ("Finance confirms the numbers", "bộ phận Tài chính nên xác nhận")],
        "example": "1,200 fewer reworks × ₹42 × 12 months ≈ ₹6 lakh. Minus ₹1.2 lakh for the fix: ≈ ₹4.8 "
                   "lakh net.",
        "example_cue": "Bớt một nghìn hai trăm",
        "script": "Tiết kiệm là chi phí bạn tránh được, trừ chi phí sửa. Bớt một nghìn hai trăm lần làm lại "
                  "mỗi tháng, mỗi lần bốn mươi hai rupi, trong một năm. Khoảng sáu lakh rupi. Kẹp, xe và "
                  "đổi hệ thống tốn khoảng một phẩy hai lakh. Vậy lợi ích ròng năm đầu khoảng bốn phẩy tám "
                  "lakh. Tách tiết kiệm thật khỏi năng lực được giải phóng. Và bộ phận Tài chính nên xác "
                  "nhận số liệu. Làm sao giữ được lâu?",
    },
    {
        "key": "p14", "num": 14, "title": "Make It Stick",
        "points": [("Update SOP, layout, training", "Cập nhật SOP"),
                   ("Daily board: target, actual, gap, action", "Bảng hằng ngày"),
                   ("Audit at 7, 30 and 90 days", "Đánh giá ở ngày bảy")],
        "example": "Deepak's day-30 audit: one shift had stopped using the clip. Fixed the same day.",
        "example_cue": "Ngày ba mươi",
        "script": "Biến cách mới thành cách thường ngày. Cập nhật SOP, bố trí và đào tạo. Bảng hằng ngày "
                  "ghi mục tiêu, thực tế, chênh lệch và hành động, có người phụ trách. Đánh giá ở ngày bảy, "
                  "ba mươi và chín mươi, vì sai lệch đến lặng lẽ. Ngày ba mươi, một ca đã bỏ dùng kẹp. Nhóm "
                  "Deepak phát hiện, và sửa ngay trong ngày. Đánh giá của bạn có bắt được không?",
    },
    {
        "key": "p15", "num": 15, "title": "Your 30-Day Plan",
        "points": [("Days 1–7: pick a product, walk, map", "Tuần đầu"),
                   ("Days 8–18: Pareto, root cause, pilot", "Mười một ngày tiếp theo"),
                   ("Days 19–30: measure, standardize, audit", "Mười hai ngày cuối")],
        "example": "Then share it: other lines copy what worked, after checking it fits.",
        "example_cue": "Rồi chia sẻ",
        "script": "Đây là kế hoạch ba mươi ngày bạn bắt đầu được ngay. Tuần đầu, chọn một dòng sản phẩm, đi "
                  "Gemba, và vẽ dòng chảy. Mười một ngày tiếp theo, dùng Pareto, tìm nguyên nhân gốc, và "
                  "chạy thử nhỏ. Mười hai ngày cuối, đo kết quả, cập nhật tiêu chuẩn, và đánh giá. Rồi chia "
                  "sẻ, để chuyền khác làm theo điều hiệu quả. Bạn sẽ đi xem sản phẩm nào trước?",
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
        "q_script": "Kiểm tra nhanh. Một sản phẩm ở trong nhà máy ba trăm phút. Chỉ ba mươi phút thật sự thay "
                    "đổi nó. Hiệu suất dòng chảy là bao nhiêu? Bạn nghĩ vài giây nhé.",
        "a_script": "Là mười phần trăm. Chia thời gian tạo giá trị cho tổng thời gian chờ. Còn lại là chờ, di "
                    "chuyển, kiểm tra hay sửa.",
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
        "q_script": "Thêm một câu, lần này là tình huống. Để giảm thời gian chu kỳ, một nhóm muốn bỏ bài thử "
                    "âm thanh cuối. Nên làm gì? Bạn nghĩ xem.",
        "a_script": "Giữ bài thử, trừ khi đánh giá rủi ro duyệt thay đổi. Rồi tấn công các lỗi nó bắt được. "
                    "Chuyển sang khách chỉ là dời lãng phí.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
