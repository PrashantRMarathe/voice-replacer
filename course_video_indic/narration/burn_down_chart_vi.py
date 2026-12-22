"""burn_down_chart in Vietnamese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Vietnamese neural female voice (vi-VN-HoaiMyNeural).

  bash tools/build_hindi.sh burn_down_chart_vi --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "bd_vi"
NAME = "burn_down_chart_vi"
LANG = "vi"
VOICE = "vi-VN-HoaiMyNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Vietnamese script for the voice. Longest first.
SPOKEN = {
    "Cycle Time Study": "sai-cồ thai xờ-ta-đi",
    "Burn Down Chart": "bơn đao chát",
    "Kaizen": "Cai-zen",
    "RF": "e-rờ ép",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Tháng trước, xe tải đi mà thiếu tám mươi bộ định tuyến. Không ai thấy trước, cho đến "
    "chiều thứ Sáu. Nghe quen không? Trong bài này, bạn sẽ học Burn Down Chart. Bạn sẽ biết "
    "cách theo dõi việc còn lại. Bạn sẽ phát hiện chậm trễ vào ngày thứ hai, không phải ngày "
    "thứ năm, và kịp phục hồi. Cùng theo chân Sneha, giám sát sản xuất trên chuyền bộ định "
    "tuyến không dây, khi cô đảm bảo chuyện này không lặp lại."
)
OUTRO_SCRIPT = (
    "Vậy, có ba điều cần nhớ. Vẽ đường lý tưởng trước, và đừng bao giờ vẽ lại cho đẹp. Chỉ "
    "tính việc thật sự xong và đạt. Và khi đường vượt lên trên lý tưởng, hãy hành động ngay "
    "hôm đó, có người phụ trách. Đây là việc của bạn tuần này. Chọn một việc có hạn chót, và "
    "vẽ biểu đồ giảm dần cho nó trước ca ngày mai. Bạn đã làm rất tốt khi hoàn thành bài này. "
    "Tiếp theo, bạn sẽ học Cycle Time Study."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What a Burn-Down Shows",
        "points": [("Work left vs time available", "còn bao nhiêu việc"),
                   ("Up: work remaining. Across: time", "Trục dọc"),
                   ("The line falls toward zero", "đường sẽ giảm dần")],
        "example": "Sneha's chart: a whiteboard beside the line, visible to every shift.",
        "example_cue": "Sneha vẽ biểu đồ",
        "script": "Đây là ý chính. Biểu đồ giảm dần cho thấy còn bao nhiêu việc, so với thời gian bạn có. "
                  "Trục dọc là việc còn lại. Trục ngang là thời gian. Khi nhóm hoàn thành việc, đường sẽ "
                  "giảm dần về không. Chỉ vậy thôi. Đơn giản, nhưng mạnh mẽ. Sneha vẽ biểu đồ trên bảng "
                  "trắng cạnh chuyền, để mọi ca đều thấy. Vậy vì sao Lean yêu một biểu đồ đơn giản như vậy?",
    },
    {
        "key": "p02", "num": 2, "title": "Why Lean Uses It",
        "points": [("A target becomes a visible path", "biến mục tiêu thành con đường"),
                   ("See a gap while it's small", "Bạn thấy khoảng cách"),
                   ("Focus on the constraint", "dồn người")],
        "example": "Last month: only a due date. The gap showed up on Friday afternoon.",
        "example_cue": "Tháng trước, Sneha",
        "script": "Vì nó biến mục tiêu thành con đường bạn nhìn thấy. Chỉ có hạn chót thì chẳng nói gì, cho "
                  "đến khi trễ. Biểu đồ giảm dần cho bạn biết mỗi ngày có đúng tiến độ không. Bạn thấy "
                  "khoảng cách khi nó còn nhỏ. Và bạn dồn người vào đúng điểm nghẽn đang cản việc hoàn tất. "
                  "Tháng trước, Sneha chỉ có hạn chót. Cô phát hiện khoảng cách vào thứ Sáu. Hai ngày thêm "
                  "đáng giá bao nhiêu với bạn?",
    },
    {
        "key": "p03", "num": 3, "title": "What It's For",
        "points": [("Remaining work visible to everyone", "cho cả nhóm thấy việc còn lại"),
                   ("Actual progress vs required pace", "Nó so tiến độ thực"),
                   ("Catch delays early", "Nó bắt chậm trễ sớm"),
                   ("Recovery backed by facts", "dựa hành động phục hồi")],
        "example": "The goal: every planned unit reaches zero by the due date.",
        "example_cue": "Mục tiêu rất đơn giản",
        "script": "Vậy biểu đồ giảm dần thật sự giúp gì cho bạn? Nó cho cả nhóm thấy việc còn lại, không "
                  "chỉ người lập kế hoạch. Nó so tiến độ thực với nhịp bạn cần. Nó bắt chậm trễ sớm, khi "
                  "phục hồi còn rẻ. Và nó dựa hành động phục hồi trên dữ liệu, không phải cảm tính. Mục "
                  "tiêu rất đơn giản. Mọi đơn vị theo kế hoạch về không trước hạn chót. Cùng xem trên biểu "
                  "đồ có gì.",
    },
    {
        "key": "p04", "num": 4, "title": "The Five Elements",
        "points": [("Axes: work remaining, time", "Trục dọc"),
                   ("Ideal line: the pace you need", "Đường lý tưởng"),
                   ("Actual line: what really happened", "Đường thực tế"),
                   ("Gap: actual minus ideal", "khoảng cách là")],
        "example": "Sneha tracks routers still waiting to finish, day by day.",
        "example_cue": "Sneha theo dõi",
        "script": "Biểu đồ giảm dần có năm phần. Trục dọc là việc còn lại, tính bằng sản phẩm, lỗi, hành "
                  "động hoặc giờ. Trục ngang là thời gian, tính bằng ca, ngày hoặc tuần. Đường lý tưởng là "
                  "nhịp bạn cần. Đường thực tế là điều đã thật sự xảy ra. Và khoảng cách là độ chênh giữa "
                  "hai đường. Sneha theo dõi số bộ định tuyến chưa xong, từng ngày. Trên chuyền của bạn, "
                  "bạn sẽ đếm đơn vị nào?",
    },
    {
        "key": "p05", "num": 5, "title": "Sneha's Challenge",
        "points": [("1,000 routers in work in progress", "Một nghìn bộ định tuyến"),
                   ("5 working days to the truck", "Xe tải rời đi"),
                   ("Remaining = planned − completed", "Việc còn lại bằng")],
        "example": "Day 0: nothing completed, 1,000 routers remaining.",
        "example_cue": "Ngày số không",
        "script": "Đây là thử thách tháng này của Sneha. Một nghìn bộ định tuyến đang kẹt ở bán thành phẩm. "
                  "Chúng còn cần kiểm tra cuối và đóng gói, và chỉ tính hàng đạt. Xe tải rời đi sau năm "
                  "ngày làm việc. Phép tính bắt đầu đơn giản. Việc còn lại bằng tổng việc theo kế hoạch, "
                  "trừ phần đã xong. Ngày số không, chưa xong gì, nên còn cả một nghìn. Bạn đoán được mỗi "
                  "ngày cô cần nhịp bao nhiêu không?",
    },
    {
        "key": "p06", "num": 6, "title": "The Ideal Burn Rate",
        "points": [("Rate = total work ÷ periods", "tổng việc chia"),
                   ("1,000 ÷ 5 = 200 a day", "Hai trăm mỗi ngày"),
                   ("Draw it first, never redraw it", "Hãy vẽ nó trước")],
        "example": "Ideal line: 1,000 → 800 → 600 → 400 → 200 → 0",
        "example_cue": "Nên đường lý tưởng",
        "script": "Tốc độ giảm lý tưởng là tổng việc chia cho số kỳ bạn có. Với Sneha, là một nghìn bộ định "
                  "tuyến trong năm ngày. Hai trăm mỗi ngày. Nên đường lý tưởng giảm về không qua năm bước "
                  "bằng nhau. Đường thẳng đó là kế hoạch. Hãy vẽ nó trước khi bắt đầu, và đừng bao giờ vẽ "
                  "lại cho đẹp. Nếu dời kế hoạch, bạn giấu khoảng cách. Vậy sau hai ngày thì sao?",
    },
    {
        "key": "p07", "num": 7, "title": "Day Two: Finding the Gap",
        "points": [("Completed: 320", "Nhóm cô đã hoàn thành"),
                   ("Remaining: 680. Ideal: 600", "Vậy còn sáu trăm tám mươi"),
                   ("Gap: 80 behind plan", "Khoảng cách là"),
                   ("Three days to recover, quality intact", "Cô có ba ngày")],
        "example": "Spotted on Tuesday, not Friday.",
        "example_cue": "cô biết từ thứ Ba",
        "script": "Cuối ngày thứ hai, Sneha cập nhật biểu đồ. Nhóm cô đã hoàn thành ba trăm hai mươi bộ "
                  "định tuyến. Vậy còn sáu trăm tám mươi. Nhưng đường lý tưởng nói chỉ nên còn sáu trăm. "
                  "Khoảng cách là chậm tám mươi bộ so với kế hoạch. Có phải thảm họa không? Không, nhưng đó "
                  "là tín hiệu. Cô có ba ngày để bù lại, mà không cắt bớt chất lượng. Và cô biết từ thứ Ba, "
                  "không phải thứ Sáu.",
    },
    {
        "key": "p08", "num": 8, "title": "Reading the Lines",
        "points": [("Above ideal: behind. Find the constraint", "đường thực tế nằm trên"),
                   ("Below ideal: ahead. Confirm quality", "Nếu nằm dưới"),
                   ("Ahead with bad units isn't ahead", "Vượt mà hàng lỗi")],
        "example": "Sneha's line sits above the ideal. What's stopping routers from finishing?",
        "example_cue": "Đường của Sneha nằm trên",
        "script": "Vậy đọc các đường thế nào? Nếu đường thực tế nằm trên đường lý tưởng, việc còn lại nhiều "
                  "hơn kế hoạch. Tìm điểm nghẽn, và giao hành động phục hồi. Nếu nằm dưới, bạn đang vượt. "
                  "Tốt, nhưng hãy xác nhận chất lượng, và giữ nhịp. Vượt mà hàng lỗi thì không phải vượt. "
                  "Đường của Sneha nằm trên. Nên câu hỏi rất đơn giản. Điều gì cản bộ định tuyến hoàn "
                  "thành? Bạn sẽ kiểm tra gì trước?",
    },
    {
        "key": "p09", "num": 9, "title": "Flat Lines & Reaching Zero",
        "points": [("Flat line: nothing closed", "Đường nằm ngang nghĩa là"),
                   ("Check stoppage, owner, data", "Vậy hãy kiểm tra có dừng máy"),
                   ("At zero: verify, then close", "khi đường về không")],
        "example": "Wednesday: Sneha's line went flat for a whole shift.",
        "example_cue": "Thứ Tư",
        "script": "Thêm hai dạng nữa cần biết. Đường nằm ngang nghĩa là không có gì hoàn tất. Hoặc việc đã "
                  "dừng, hoặc không ai cập nhật biểu đồ. Đôi khi cả hai. Vậy hãy kiểm tra có dừng máy "
                  "không, kiểm tra người phụ trách, và kiểm tra dữ liệu. Còn khi đường về không? Đừng chỉ "
                  "ăn mừng. Xác nhận mọi đơn vị đạt tiêu chí chấp nhận, rồi chính thức đóng lại. Thứ Tư, "
                  "đường của Sneha nằm ngang cả một ca. Bạn đoán vì sao không?",
    },
    {
        "key": "p10", "num": 10, "title": "The Daily Review",
        "points": [("Update and compare", "Cập nhật, bằng cách ghi"),
                   ("Explain the main cause", "Giải thích nguyên nhân chính"),
                   ("Act: an owner and a due time", "Hành động, có người phụ trách"),
                   ("Confirm at the next update", "Rồi xác nhận")],
        "example": "Sneha runs the review in 10 minutes, at the start of every shift.",
        "example_cue": "Sneha làm việc này",
        "script": "Trước khi biết, đây là thói quen giúp phát hiện điều đó. Biểu đồ chỉ có ích nếu bạn xem "
                  "nó cùng một cách mỗi ngày. Cập nhật, bằng cách ghi phần đã xong và tính lại phần còn "
                  "lại. So thực tế với lý tưởng. Giải thích nguyên nhân chính của khoảng cách xấu. Hành "
                  "động, có người phụ trách và giờ hạn. Rồi xác nhận, ở lần cập nhật sau, rằng đường đang "
                  "quay về. Sneha làm việc này trong mười phút, đầu mỗi ca. Bạn làm được không?",
    },
    {
        "key": "p11", "num": 11, "title": "Sneha's Recovery",
        "points": [("Constraint: one RF tester down", "Một trạm kiểm tra RF"),
                   ("Second tester, priority staffing", "Một kỹ thuật viên đưa"),
                   ("One named owner updates the chart", "Cô giao một người")],
        "example": "Friday: zero routers remaining, a few hours before the truck.",
        "example_cue": "Đến thứ Sáu",
        "script": "Vậy đây là ý nghĩa của đường nằm ngang hôm thứ Tư. Một trạm kiểm tra RF đã dừng để hiệu "
                  "chuẩn. Bộ định tuyến dồn ứ trước trạm. Và không ai cập nhật biểu đồ, vì không ai được "
                  "giao. Sneha sửa cả hai. Một kỹ thuật viên đưa máy kiểm tra thứ hai vào chạy, và khâu "
                  "kiểm tra được ưu tiên người. Cô giao một người cập nhật biểu đồ vào giờ cố định. Đến thứ "
                  "Sáu, đường chạm không, vài giờ trước khi xe tải đi. Bạn còn dùng được cách này ở đâu?",
    },
    {
        "key": "p12", "num": 12, "title": "Where to Use It",
        "points": [("A clear start, a clear finish, a deadline", "khi việc có số lượng đầu"),
                   ("Production: work in progress, recovery", "Dọn bán thành phẩm"),
                   ("Quality: critical defects to zero", "Đóng mọi lỗi nghiêm trọng"),
                   ("Maintenance and kaizen actions", "Hoàn tất việc bảo trì")],
        "example": "Sneha's quality team now burns down open defects to zero before shipment.",
        "example_cue": "Nhóm chất lượng của Sneha",
        "script": "Biểu đồ giảm dần không chỉ dành cho sản xuất. Hãy dùng khi việc có số lượng đầu rõ ràng, "
                  "điểm kết thúc rõ ràng, và hạn chót. Dọn bán thành phẩm trước khi chuyển đổi. Bù phần "
                  "thiếu trước giờ chốt xuất hàng. Đóng mọi lỗi nghiêm trọng trước khi giao. Hoàn tất việc "
                  "bảo trì còn mở, hoặc việc Kaizen, trước buổi xem xét. Nhóm chất lượng của Sneha giờ cũng "
                  "dùng biểu đồ giảm dần cho lỗi còn mở. Tuần này, ở xưởng bạn, việc gì có hạn chót?",
    },
    {
        "key": "p13", "num": 13, "title": "Honest Data",
        "points": [("One unit, a frozen starting quantity", "Dùng một đơn vị"),
                   ("Define “complete” before you start", "Định nghĩa rõ khi nào"),
                   ("Count only good output", "chỉ tính sản phẩm")],
        "example": "Routers waiting for retest: not counted as complete.",
        "example_cue": "Thứ Năm",
        "script": "Biểu đồ chỉ trung thực khi dữ liệu trung thực. Dùng một đơn vị đo xuyên suốt. Cố định số "
                  "lượng ban đầu, trừ khi thay đổi phạm vi được duyệt. Định nghĩa rõ khi nào được tính là "
                  "xong. Và chỉ tính sản phẩm đạt chất lượng. Thứ Năm, nhóm Sneha muốn tính cả bộ định "
                  "tuyến chờ kiểm tra lại. Cô nói không. Làm dở chưa phải xong, và hàng hỏng cũng chưa "
                  "xong. Bạn có tính chúng không?",
    },
    {
        "key": "p14", "num": 14, "title": "Common Mistakes",
        "points": [("Changing the starting quantity", "Đổi số lượng ban đầu"),
                   ("Late or irregular updates", "Cập nhật muộn"),
                   ("Counting partial or rejected units", "Tính việc làm dở"),
                   ("A chart with no actions", "biểu đồ không có hành động")],
        "example": "Sneha logs approved scope changes in a separate box beside her chart.",
        "example_cue": "Sneha ghi các thay đổi",
        "script": "Hãy cẩn thận vài lỗi thường gặp. Đổi số lượng ban đầu sẽ giấu khoảng cách gốc. Cập nhật "
                  "muộn nghĩa là bạn phản ứng khi chậm trễ đã lớn. Tính việc làm dở, hay hàng bị loại, "
                  "khiến tiến độ trông tốt hơn thực tế. Và biểu đồ không có hành động chỉ là một bản báo "
                  "cáo. Sneha ghi các thay đổi phạm vi đã duyệt vào một ô riêng cạnh biểu đồ. Khoảng cách "
                  "gốc vẫn hiện rõ. Bạn từng gặp lỗi nào?",
    },
    {
        "key": "p15", "num": 15, "title": "Strengths, Limits & Checklist",
        "points": [("Simple, fast, an early warning", "Biểu đồ giảm dần đơn giản"),
                   ("Won't find the root cause by itself", "tự nó không giải thích"),
                   ("Define, confirm, calculate, name an owner", "danh sách kiểm tra của bạn"),
                   ("Update, act, close only at zero", "Rồi cập nhật")],
        "example": "Sneha pins this checklist beside every new chart.",
        "example_cue": "Sneha ghim danh sách",
        "script": "Vậy kết luận là gì? Biểu đồ giảm dần đơn giản, đọc nhanh, và cảnh báo bạn trước hạn "
                  "chót. Nhưng tự nó không giải thích nguyên nhân gốc. Và nó cần cập nhật trung thực, đúng "
                  "lúc. Đây là danh sách kiểm tra của bạn. Xác định công việc, và thế nào là xong. Xác nhận "
                  "số lượng ban đầu và ngày hạn. Tính nhịp lý tưởng, và giao người phụ trách. Rồi cập nhật, "
                  "hành động, và chỉ đóng khi về không. Sneha ghim danh sách này cạnh mỗi biểu đồ mới.",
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
        "q_script": "Kiểm tra nhanh. Tám trăm sản phẩm phải xong trong bốn ngày. Sau ngày thứ hai, đã xong ba "
                    "trăm bốn mươi. Nhóm đang ở đâu? Hãy nghĩ vài giây.",
        "a_script": "Họ chậm sáu mươi sản phẩm. Lẽ ra còn bốn trăm, nhưng vẫn còn bốn trăm sáu mươi. Đường "
                    "thực tế nằm trên đường lý tưởng.",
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
        "q_script": "Thêm một câu, lần này là tình huống. Biểu đồ giảm dần của lỗi nằm ngang đã hai ngày. "
                    "Nhóm nên kiểm tra gì trước? Hãy suy nghĩ.",
        "a_script": "Kiểm tra việc có dừng không, ai phụ trách, và có ai cập nhật dữ liệu không. Vẽ lại đường "
                    "lý tưởng chỉ giấu khoảng cách.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
