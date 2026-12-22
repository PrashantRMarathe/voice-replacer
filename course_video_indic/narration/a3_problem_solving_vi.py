"""a3_problem_solving in Vietnamese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Vietnamese neural female voice (vi-VN-HoaiMyNeural).

  bash tools/build_hindi.sh a3_problem_solving_vi --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "a3_vi"
NAME = "a3_problem_solving_vi"
LANG = "vi"
VOICE = "vi-VN-HoaiMyNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Vietnamese script for the voice. Longest first.
SPOKEN = {
    "Burn Down Chart": "bơn đao chát",
    "Five Whys": "phai quai",
    "Ishikawa": "I-si-ca-oa",
    "Genbutsu": "Ghen-bút-xư",
    "Genjitsu": "Ghen-dzít-xư",
    "Pareto": "Pa-rê-tô",
    "Gemba": "Ghem-ba",
    "PDCA": "pê đê xê a",
    "MES": "em-mờ e ét",
    "SOP": "ét ô pê",
    "A3": "a ba",
    "3G": "ba giê",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Năm trăm bảy mươi sáu máy chủ hỏng lần khởi động đầu trong bốn tuần. Cách sửa đầu tiên "
    "được đề xuất? Thêm hai người kiểm tra. Nghe quen không? Trong bài này, bạn sẽ học giải "
    "quyết vấn đề bằng A3. Bạn sẽ thấy cách kể trọn câu chuyện vấn đề trên một trang, từ "
    "khoảng cách thực tế đến giải pháp đã kiểm chứng. Cùng theo chân Karthik, kỹ sư kiểm thử "
    "trên chuyền lắp ráp máy chủ, khi anh viết bản A3 đầu tiên."
)
OUTRO_SCRIPT = (
    "Vậy, có ba điều cần nhớ. Bắt đầu từ khoảng cách đo được, không bao giờ từ nguyên nhân "
    "hay giải pháp. Đến tận nơi xem, và chứng minh mọi nguyên nhân bằng bằng chứng. Và chỉ "
    "chuẩn hóa điều mà chạy thử thật sự chứng minh. Việc của bạn tuần này: chọn một vấn đề "
    "lặp lại, và viết câu vấn đề lên một tờ A3. Bạn đã hoàn thành bài học rất tốt. Tiếp theo, "
    "bạn sẽ học Burn Down Chart, theo dõi công việc theo thời gian."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What an A3 Is",
        "points": [("Named after the A3 paper size", "A3 được đặt tên"),
                   ("The whole problem story on one page", "Nó kể trọn câu chuyện"),
                   ("Define, find causes, test, sustain", "Bạn xác định vấn đề"),
                   ("Visual, and built as a team", "Nó trực quan")],
        "example": "Karthik's report said “operators are careless”. His manager handed back one blank A3 "
                   "sheet.",
        "example_cue": "Báo cáo của anh ghi",
        "script": "A3 được đặt tên theo một khổ giấy. Nó kể trọn câu chuyện vấn đề trên một trang. Bạn xác "
                  "định vấn đề, tìm nguyên nhân thật, thử giải pháp và duy trì kết quả. Nó trực quan, và "
                  "bạn làm cùng cả nhóm. Đây là lần đầu Karthik gặp A3. Báo cáo của anh ghi: người vận hành "
                  "bất cẩn. Quản lý trả lại, kèm một tờ A3 trắng. Vậy thế nào mới thật sự là vấn đề?",
    },
    {
        "key": "p02", "num": 2, "title": "Problems Are Gaps",
        "points": [("A problem is a measurable gap", "Vấn đề là một khoảng cách"),
                   ("Don't jump from complaint to solution", "A3 giúp bạn không nhảy thẳng"),
                   ("A gap can be measured and investigated", "Bạn đo được khoảng cách")],
        "example": "“Operators are careless” is blame. “Boot failures rose to 4.8%” is a gap.",
        "example_cue": "Hãy so sánh hai câu",
        "script": "Đây là ý chính. Vấn đề là một khoảng cách, giữa thực tế và tiêu chuẩn bạn cần. A3 giúp "
                  "bạn không nhảy thẳng từ lời phàn nàn sang giải pháp. Hãy so sánh hai câu. Người vận hành "
                  "bất cẩn là đổ lỗi. Lỗi khởi động tăng lên bốn phẩy tám phần trăm. Đó là khoảng cách. Bạn "
                  "đo được khoảng cách. Bạn cũng điều tra được nó. Trên chuyền của bạn, loại câu nào bạn "
                  "hay nghe nhất?",
    },
    {
        "key": "p03", "num": 3, "title": "Where A3 Fits: PDCA",
        "points": [("Problems that keep coming back", "Dùng cho vấn đề"),
                   ("Problems teams must solve together", "Nó phát huy khi"),
                   ("Built on Plan · Do · Check · Act", "nó theo PDCA")],
        "example": "Karthik's boot failures: repeated, costly and cross-functional.",
        "example_cue": "Lỗi khởi động của Karthik",
        "script": "A3 dùng khi nào? Dùng cho vấn đề cứ lặp lại. Lỗi lặp lại, dừng máy, thiếu hàng và hụt "
                  "sản lượng là ví dụ tốt. Nó phát huy khi Sản xuất, Chất lượng và Kỹ thuật phải cùng giải "
                  "quyết. Và bên dưới, nó theo PDCA. Bạn lập kế hoạch, rồi chạy thử nhỏ. Bạn đối chiếu kết "
                  "quả với mục tiêu. Rồi hành động, bằng chuẩn hóa hoặc nghĩ lại. Lỗi khởi động của Karthik "
                  "rất phù hợp. Vậy tờ giấy gồm những gì?",
    },
    {
        "key": "p04", "num": 4, "title": "Anatomy of an A3",
        "points": [("Left: background, current condition, target", "Bên trái"),
                   ("Root-cause analysis: why the gap exists", "Phân tích nguyên nhân gốc giải thích"),
                   ("Right: countermeasures, plan, follow-up", "Bên phải"),
                   ("Each panel answers one question", "Mỗi ô trả lời")],
        "example": "Karthik's sheet: seven panels, one page, read left to right.",
        "example_cue": "Tờ của Karthik có",
        "script": "Hãy hình dung tờ giấy. Bên trái kể câu chuyện đến hiện tại. Bối cảnh nói vì sao nó quan "
                  "trọng lúc này. Hiện trạng cho thấy điều thật sự đang xảy ra. Mục tiêu nói kết quả gì, "
                  "đến khi nào. Phân tích nguyên nhân gốc giải thích vì sao có khoảng cách. Bên phải chuyển "
                  "sang hành động, với biện pháp, kế hoạch và theo dõi. Mỗi ô trả lời một câu hỏi. Tờ của "
                  "Karthik có bảy ô, đọc từ trái sang phải. Bạn có nêu được câu hỏi của từng ô?",
    },
    {
        "key": "p05", "num": 5, "title": "The Problem Statement",
        "points": [("Name the gap, never a cause", "nêu khoảng cách"),
                   ("Line · product · period · measure", "Nêu chuyền"),
                   ("Clear denominator, same definitions", "Dùng một mẫu số rõ ràng"),
                   ("No blame, no solution", "Không đổ lỗi")],
        "example": "Line 2, last month: 4.8% of 12,000 servers failed first boot test, vs a 1.5% reference.",
        "example_cue": "Đây là bản của Karthik",
        "script": "Giờ đến ô khó viết đúng nhất. Một câu vấn đề tốt nêu khoảng cách, nhưng không bao giờ "
                  "khẳng định nguyên nhân. Nêu chuyền, sản phẩm, khoảng thời gian và thước đo. Dùng một mẫu "
                  "số rõ ràng và cùng định nghĩa. Đây là bản của Karthik. Tháng qua trên Chuyền Hai, lỗi "
                  "kiểm tra khởi động lần đầu trung bình bốn phẩy tám phần trăm. Mức tham chiếu là một phẩy "
                  "năm, trên mười hai nghìn máy chủ. Thấy thiếu gì không? Không đổ lỗi, và không có giải "
                  "pháp.",
    },
    {
        "key": "p06", "num": 6, "title": "Go and See: the 3G",
        "points": [("Gemba: the real place", "Gemba là nơi thật"),
                   ("Genbutsu: the real things", "Genbutsu là"),
                   ("Genjitsu: the real facts", "Genjitsu là")],
        "example": "7 of 10 failed servers at the bench: a memory module sitting slightly raised.",
        "example_cue": "Karthik đưa mười",
        "script": "Trước khi mở bảng tính, hãy đến tận nơi xem. Lean gọi là 3G. Gemba là nơi thật, nên bạn "
                  "đứng tại trạm kiểm thử. Genbutsu là vật thật, như máy chủ hỏng, đồ gá và nhật ký kiểm "
                  "thử. Genjitsu là sự thật, do chính bạn kiểm tra. Karthik đưa mười máy chủ hỏng lên bàn. "
                  "Trong bảy máy, một thanh bộ nhớ hơi bị kênh lên. Liệu báo cáo có cho anh thấy điều đó?",
    },
    {
        "key": "p07", "num": 7, "title": "Data You Can Trust",
        "points": [("One clear definition", "bắt đầu từ định nghĩa rõ ràng"),
                   ("Count unique units: retests can't hide failures", "Sao phải riêng biệt?"),
                   ("Check timestamps, serials, calibration", "Dấu thời gian có đúng"),
                   ("Line log matches the MES", "Nhật ký chuyền có khớp")],
        "example": "First-pass failure rate = unique servers failing their first valid test ÷ unique servers "
                   "tested.",
        "example_cue": "Tỷ lệ lỗi lần đầu là",
        "script": "Dữ liệu tốt bắt đầu từ định nghĩa rõ ràng. Quy tắc của Karthik rất đơn giản. Tỷ lệ lỗi "
                  "lần đầu là số máy chủ riêng biệt hỏng ở lần kiểm thử hợp lệ đầu tiên, chia cho số máy "
                  "chủ riêng biệt đã kiểm thử. Sao phải riêng biệt? Vì kiểm thử lại có thể che lỗi, hoặc "
                  "đếm một máy hai lần. Rồi kiểm tra chính dữ liệu. Dấu thời gian có đúng, số sê-ri có duy "
                  "nhất? Máy kiểm thử đã hiệu chuẩn chưa? Nhật ký chuyền có khớp MES? Chỉ khi đó mới tin "
                  "được biểu đồ.",
    },
    {
        "key": "p08", "num": 8, "title": "Seeing the Gap",
        "points": [("Weekly trend: rising every week", "Xu hướng hằng tuần"),
                   ("About 400 extra failures", "Tức là dư gần bốn trăm"),
                   ("Pareto: sort failures by mode", "Rồi biểu đồ Pareto")],
        "example": "Memory not detected: 288 of 576 failures, half of the total.",
        "example_cue": "Không nhận bộ nhớ",
        "script": "Vậy biểu đồ cho thấy gì? Xu hướng hằng tuần của Karthik tăng đều mỗi tuần. Đến tuần bốn, "
                  "nó lên năm phẩy năm phần trăm. Theo mức tham chiếu, bạn sẽ chỉ có khoảng một trăm tám "
                  "mươi lỗi. Anh có tới năm trăm bảy mươi sáu. Tức là dư gần bốn trăm. Rồi biểu đồ Pareto "
                  "chia chúng theo dạng lỗi. Không nhận bộ nhớ chiếm một nửa. Khoảng cách đã rõ, nhưng chưa "
                  "chứng minh nguyên nhân. Bạn sẽ bắt đầu từ đâu?",
    },
    {
        "key": "p09", "num": 9, "title": "Target & Scope",
        "points": [("Target: 2% or less within 6 weeks", "Mục tiêu của Karthik rất rõ"),
                   ("Guardrails: test time, retests, escapes", "Thêm chỉ số bảo vệ"),
                   ("Scope: what's in, what's out", "Rồi chốt phạm vi")],
        "example": "Out of scope: loosening the test limits to look better.",
        "example_cue": "Nới giới hạn kiểm thử",
        "script": "Tiếp theo, đặt mục tiêu kiểm chứng được. Mục tiêu của Karthik rất rõ. Giảm lỗi kiểm tra "
                  "khởi động lần đầu ở Chuyền Hai xuống hai phần trăm hoặc thấp hơn, trong sáu tuần. Thêm "
                  "chỉ số bảo vệ, như thời gian kiểm thử, tỷ lệ kiểm lại và lỗi lọt ra ngoài. Chúng giúp "
                  "bạn không thắng bằng gian lận. Rồi chốt phạm vi. Lỗi bộ nhớ ở Chuyền Hai thì nằm trong. "
                  "Nới giới hạn kiểm thử thì nằm ngoài. Bạn thấy vì sao điều đó quan trọng chứ?",
    },
    {
        "key": "p10", "num": 10, "title": "Exploring Causes: Ishikawa",
        "points": [("Think broadly first", "nghĩ rộng"),
                   ("Six M's: people, machine, method…", "Nó xếp các nguyên nhân"),
                   ("Every branch is a guess until checked", "Mỗi nhánh chỉ là")],
        "example": "Is insertion trained? Has the chassis changed? Does latching vary by lot?",
        "example_cue": "Nhóm của Karthik đặt câu hỏi",
        "script": "Giờ, vì sao có khoảng cách? Trước hết, nghĩ rộng với biểu đồ Ishikawa. Nó xếp các nguyên "
                  "nhân có thể vào sáu M. Con người, máy móc, phương pháp, vật liệu, đo lường và môi "
                  "trường. Nhóm của Karthik đặt câu hỏi cho từng nhóm. Cách cắm đã được đào tạo chưa? Vỏ "
                  "máy có thay đổi không? Chốt giữ có khác nhau theo lô? Nhưng hãy cẩn thận. Mỗi nhánh chỉ "
                  "là phỏng đoán cho đến khi kiểm tra. Vậy thu hẹp thế nào?",
    },
    {
        "key": "p11", "num": 11, "title": "Root Cause: Five Whys",
        "points": [("Ask why, step by step", "đi sâu với Five Whys"),
                   ("End at a process cause you can fix", "Đó là nguyên nhân quy trình"),
                   ("A chain isn't proof: test it", "Nhưng chuỗi lý do")],
        "example": "Root cause: work instructions weren't reviewed when the chassis changed.",
        "example_cue": "Hướng dẫn công việc không được rà soát",
        "script": "Rồi đi sâu với Five Whys. Sao máy chủ hỏng kiểm tra khởi động? Một thanh bộ nhớ chưa cắm "
                  "hết. Tại sao? Chốt đóng trước khi thanh xuống hẳn. Tại sao? Vỏ máy mới ít chỗ để ấn "
                  "thẳng. Sao phương pháp không đổi? Hướng dẫn công việc không được rà soát khi đổi vỏ máy. "
                  "Đó là nguyên nhân quy trình bạn sửa được. Nhưng chuỗi lý do chưa phải bằng chứng. "
                  "Karthik ấn thanh bộ nhớ nghiêng, và lỗi xuất hiện mọi lần.",
    },
    {
        "key": "p12", "num": 12, "title": "Countermeasures & Containment",
        "points": [("Break the verified cause", "phá vỡ nguyên nhân"),
                   ("Judge: effect, risk, cost, sustain", "Đánh giá từng cái"),
                   ("Contain now, fix for good", "Trong lúc đó, khoanh vùng")],
        "example": "Insertion guide · latch check · work-instruction review on every chassis change",
        "example_cue": "Nhóm của Karthik chọn ba",
        "script": "Giờ chọn biện pháp phá vỡ nguyên nhân. Nhóm của Karthik chọn ba. Dẫn hướng giữ thanh bộ "
                  "nhớ thẳng khi cắm. Kiểm tra chốt trước khi máy rời trạm. Và rà soát hướng dẫn công việc "
                  "mỗi lần đổi vỏ máy. Đánh giá từng cái theo hiệu quả, rủi ro, chi phí và độ dễ duy trì. "
                  "Trong lúc đó, khoanh vùng. Máy nghi ngờ được giữ lại và kiểm tra lại. Khoanh vùng bảo vệ "
                  "khách hàng, nhưng chưa phải là sửa lỗi.",
    },
    {
        "key": "p13", "num": 13, "title": "Plan & Owners",
        "points": [("One owner, a due date, evidence", "kế hoạch ghi một người phụ trách"),
                   ("Weeks 1–2: confirm cause, pilot", "Kỹ thuật kiểm thử xác nhận"),
                   ("Weeks 3–4: update SOP, train every shift", "Bảo trì và sản xuất"),
                   ("Weeks 5–6: verify the results", "Chất lượng xác nhận")],
        "example": "Stuck? Escalate with the exact blocker and the decision you need.",
        "example_cue": "Bị vướng?",
        "script": "Việc không có người phụ trách hiếm khi được làm. Nên kế hoạch ghi một người phụ trách, "
                  "hạn chót và bằng chứng cho từng việc. Kỹ thuật kiểm thử xác nhận nguyên nhân trong tuần "
                  "một. Kỹ thuật quy trình chạy thử dẫn hướng trong tuần hai. Bảo trì và sản xuất cập nhật "
                  "SOP và đào tạo mọi ca trước tuần bốn. Chất lượng xác nhận kết quả trong tuần năm và sáu. "
                  "Bị vướng? Báo lên kèm đúng điểm vướng. Vậy sao biết nó hiệu quả?",
    },
    {
        "key": "p14", "num": 14, "title": "Pilot & Check",
        "points": [("Same product mix as the baseline", "cùng cơ cấu sản phẩm"),
                   ("4.8% down to 1.6%: target met", "Lỗi giảm"),
                   ("Guardrails checked too", "anh cũng kiểm tra chỉ số bảo vệ"),
                   ("Missed? Revisit the cause, not the target", "Nếu không")],
        "example": "Pilot: 48 failures in 3,000 servers = 1.6%.",
        "example_cue": "Karthik chạy trên",
        "script": "Chạy thử là một thí nghiệm, không phải thông báo. Karthik chạy trên ba nghìn máy chủ, "
                  "cùng cơ cấu sản phẩm như mức nền. Lỗi giảm còn một phẩy sáu phần trăm. Đạt mục tiêu. "
                  "Nhưng anh cũng kiểm tra chỉ số bảo vệ. Thời gian kiểm thử ổn định, và không dạng lỗi nào "
                  "tăng. Có giữ được ở mọi ca không? Có. Nếu không, bạn xem lại nguyên nhân, đừng bao giờ "
                  "lặng lẽ đổi mục tiêu.",
    },
    {
        "key": "p15", "num": 15, "title": "Sustain & Your 30-Day A3",
        "points": [("Update SOP, checklist, training", "Cập nhật SOP"),
                   ("Shift-start check; review at 30/60/90 days", "Thêm kiểm tra chốt"),
                   ("Copy only to lines that truly match", "Chỉ nhân rộng sang chuyền khác"),
                   ("Your own A3 in 30 days", "Giờ đến lượt bạn")],
        "example": "Days 1–5: one real problem, baseline at the gemba. Day 20: causes and pilot. Day 30: "
                   "present your A3.",
        "example_cue": "Trong năm ngày đầu",
        "script": "Cuối cùng, biến cách mới thành cách bình thường. Cập nhật SOP, danh sách kiểm tra và đào "
                  "tạo. Thêm kiểm tra chốt mỗi đầu ca, và xem xu hướng ở ngày ba mươi, sáu mươi và chín "
                  "mươi. Chỉ nhân rộng sang chuyền khác sau khi kiểm tra chúng thật sự giống. Giờ đến lượt "
                  "bạn. Trong năm ngày đầu, chọn một vấn đề thật và kiểm tra mức nền tại Gemba. Đến ngày "
                  "hai mươi, xác minh nguyên nhân và chạy thử. Đến ngày ba mươi, trình bày A3 của bạn.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "A3 paper size", "icon": "label", "with": 0},
        {"label": "One-page story", "icon": "clipboard", "with": 1},
        {"label": "Causes, tests, results", "icon": "search", "with": 2},
        {"label": "Built as a team", "icon": "person", "with": 3}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "“Operators are careless”", "sub": "Karthik's first report", "icon": "cross", "tone": "bad", "with": "example"},
            {"label": "One blank A3 sheet", "sub": "His manager's answer", "icon": "clipboard", "tone": "good", "with": "example"}]}},
    "p02": {"type": "versus", "items": [
        {"label": "Blame", "sub": "“Operators are careless”", "icon": "person", "tone": "bad", "with": "example"},
        {"label": "Gap", "sub": "Boot failures up to 4.8%", "icon": "chartUp", "tone": "good", "with": "example"}]},
    "p03": {"type": "icons", "items": [
        {"label": "Repeated defects", "icon": "warning", "with": 0},
        {"label": "Downtime, shortages", "icon": "clock", "with": 0},
        {"label": "Cross-functional", "icon": "person", "with": 1}],
        "then": {"type": "flow", "with": 2, "items": [
            {"label": "Plan", "icon": "clipboard", "with": 2},
            {"label": "Do", "sub": "Small pilot", "icon": "wrench", "with": 2},
            {"label": "Check", "sub": "Against target", "icon": "search", "with": 2},
            {"label": "Act", "sub": "Standardize", "icon": "check", "tone": "good", "with": 2}]}},
    "p04": {"type": "doc", "items": [
        {"label": "Background · why now", "icon": "label", "with": 0},
        {"label": "Current condition · target", "icon": "chartUp", "with": 0},
        {"label": "Root cause · why the gap", "icon": "search", "with": 1},
        {"label": "Countermeasures · plan", "icon": "wrench", "with": 2},
        {"label": "Follow-up · did it work?", "icon": "check", "with": 2}]},
    "p05": {"type": "versus", "items": [
        {"label": "Weak", "sub": "“Quality is poor everywhere”", "icon": "cross", "tone": "bad", "with": 0},
        {"label": "Precise", "sub": "Line 2 · last month · 4.8% vs 1.5%", "icon": "check", "tone": "good", "with": "example"}]},
    "p06": {"type": "icons", "items": [
        {"label": "Gemba", "sub": "Real place", "icon": "walk", "with": 0},
        {"label": "Genbutsu", "sub": "Real things", "icon": "chip", "with": 1},
        {"label": "Genjitsu", "sub": "Real facts", "icon": "search", "with": 2}],
        "then": {"type": "stat", "value": 7, "suffix": " / 10", "icon": "chip", "label": "failed servers on the bench",
                 "unit": "a memory module sitting slightly raised", "with": "example"}},
    "p07": {"type": "flow", "items": [
        {"label": "Clear definition", "icon": "clipboard", "with": 0},
        {"label": "Unique servers", "icon": "count", "with": 1},
        {"label": "Timestamps, serials", "icon": "barcode", "with": 2},
        {"label": "Log matches MES", "icon": "check", "tone": "good", "with": 3}]},
    "p08": {"type": "bars", "label": "", "note": "First boot-test failures per 1,000 servers, by week", "items": [
        {"label": "W1", "value": 41, "with": 0},
        {"label": "W2", "value": 46, "with": 0},
        {"label": "W3", "value": 50, "with": 0},
        {"label": "W4", "value": 55, "tone": "bad", "with": 0}],
        "then": {"type": "bars", "label": "", "note": "Failure modes: 576 first-pass failures", "with": 2, "items": [
            {"label": "Memory", "value": 288, "tone": "bad", "with": 2},
            {"label": "Fan", "value": 144, "with": 2},
            {"label": "Network", "value": 86, "with": 2},
            {"label": "Other", "value": 58, "with": 2}]}},
    "p09": {"type": "icons", "items": [
        {"label": "Target", "sub": "≤ 2% in 6 weeks", "icon": "pin", "tone": "good", "with": 0},
        {"label": "Guardrails", "sub": "Test time, retests, escapes", "icon": "shield", "with": 1}],
        "then": {"type": "versus", "with": 2, "items": [
            {"label": "Out of scope", "sub": "Loosening test limits", "icon": "cross", "tone": "bad", "with": 2},
            {"label": "In scope", "sub": "Memory failures, Line 2", "icon": "check", "tone": "good", "with": 2}]}},
    "p10": {"type": "icons", "items": [
        {"label": "People", "icon": "person", "with": 1},
        {"label": "Machine", "icon": "gear", "with": 1},
        {"label": "Method", "icon": "clipboard", "with": 1},
        {"label": "Material", "icon": "box", "with": 1},
        {"label": "Measurement", "icon": "scale", "with": 1},
        {"label": "Environment", "icon": "wave", "with": 1}]},
    "p11": {"type": "steps", "items": [
        {"label": "Module not fully seated", "with": 0},
        {"label": "Latch closed too early", "with": 0},
        {"label": "Less room in new chassis", "with": 0},
        {"label": "Instructions not reviewed", "with": "example"}],
        "then": {"type": "stat", "value": 100, "suffix": "%", "icon": "test", "label": "fault reproduced",
                 "unit": "pressing modules at an angle", "with": 2}},
    "p12": {"type": "flow", "items": [
        {"label": "Insertion guide", "icon": "shape", "with": "example"},
        {"label": "Latch check", "icon": "sensor", "with": "example"},
        {"label": "Review on chassis change", "icon": "clipboard", "tone": "good", "with": "example"}],
        "then": {"type": "flow", "with": 2, "items": [
            {"label": "Containment", "sub": "Protects the customer now", "icon": "lock", "with": 2},
            {"label": "Countermeasure", "sub": "Removes the cause for good", "icon": "key", "tone": "good", "with": 2}]}},
    "p13": {"type": "timeline", "items": [
        {"label": "Confirm cause, pilot", "sub": "Weeks 1–2", "icon": "test", "with": 1},
        {"label": "Update SOP, train", "sub": "Weeks 3–4", "icon": "clipboard", "with": 2},
        {"label": "Verify results", "sub": "Weeks 5–6", "icon": "check", "tone": "good", "with": 3}]},
    "p14": {"type": "compare", "before": {"label": "Baseline", "value": 4.8}, "after": {"label": "Pilot", "value": 1.6},
            "decimals": 1, "suffix": "%", "unit": "servers failing first boot test",
            "note": "Target ≤ 2%: met", "with": 1},
    "p15": {"type": "timeline", "items": [
        {"label": "One real problem, baseline", "sub": "Days 1–5", "icon": "walk", "with": "example"},
        {"label": "Causes and pilot", "sub": "By day 20", "icon": "search", "with": "example"},
        {"label": "Present your A3", "sub": "Day 30", "icon": "clipboard", "tone": "good", "with": "example"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "Which is the best A3 problem statement?",
        "options": ["Operators are careless when fitting memory",
                    "Line 2 first boot-test failures averaged 4.8% vs 1.5% over 4 weeks",
                    "We need two more inspectors at test"],
        "correct": 1,
        "explanation": "It names the line, period and measure, with a reference, and claims no cause. The others "
                       "are a blame and a solution.",
        "q_script": "Kiểm tra nhanh. Câu nào là câu vấn đề A3 tốt nhất? Hãy nghĩ vài giây.",
        "a_script": "Là câu thứ hai. Nó nêu chuyền, khoảng thời gian và thước đo, và không khẳng định nguyên "
                    "nhân. Các câu kia là đổ lỗi và giải pháp.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "Karthik's pilot meets the target, but the retest rate doubles. What should he do?",
        "options": ["Standardize anyway: the target is met",
                    "Investigate the guardrail before standardizing",
                    "Raise the target to 3% to be safe"],
        "correct": 1,
        "explanation": "A guardrail moved, so the change may be hiding failures in retests instead of removing "
                       "them. Understand it before you standardize.",
        "q_script": "Thêm một câu, lần này là tình huống. Chạy thử của Karthik đạt mục tiêu, nhưng tỷ lệ kiểm "
                    "lại tăng gấp đôi. Anh nên làm gì? Hãy suy nghĩ.",
        "a_script": "Điều tra trước khi chuẩn hóa. Một chỉ số bảo vệ đã thay đổi, nên giải pháp có thể đang "
                    "che lỗi, chứ không loại bỏ nó.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
