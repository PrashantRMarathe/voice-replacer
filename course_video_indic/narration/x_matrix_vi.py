"""x_matrix in Vietnamese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Vietnamese neural female voice (vi-VN-HoaiMyNeural).

  bash tools/build_hindi.sh x_matrix_vi --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "xm_vi"
NAME = "x_matrix_vi"
LANG = "vi"
VOICE = "vi-VN-HoaiMyNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Vietnamese script for the voice. Longest first.
SPOKEN = {
    "Hoshin Kanri": "Hô-sin Can-ri",
    "X-Matrix": "ích mây-tríc",
    "Yamazumi": "Da-ma-zu-mi",
    "Kaizen": "Cai-zen",
    "RACI": "rây-xi",
    "KPI": "ca pê i",
    "BOM": "bê ô em-mờ",
    "SMED": "ét-mét",
    "IT": "i tê",
    "Plan": "pờ-len",
    "Check": "chéc",
    "Act": "ác",
    "Do": "đu",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Bốn mươi dự án cải tiến. Nhóm nào cũng bận. Vậy mà giao hàng vẫn trễ, quý này qua quý "
    "khác. Nghe quen không? Trong bài này, bạn sẽ học X-Matrix, trái tim một trang của Hoshin "
    "Kanri. Bạn sẽ biết cách nối vài mục tiêu lớn với các dự án và con số chứng minh chúng. "
    "Cùng theo chân Arjun, trưởng vận hành một nhà máy điện tử, khi anh biến danh mục dự án "
    "bận rộn thành danh mục tập trung."
)
OUTRO_SCRIPT = (
    "Vậy, nhớ ba điều. Chọn vài ưu tiên thật, không phải danh sách ước muốn. Nối mỗi mục tiêu "
    "với một dự án, một KPI, và một người phụ trách. Và xem xét trung thực, vì con số phải "
    "thay đổi, không chỉ biểu đồ. Việc của bạn tuần này. Viết một mục tiêu cho khu vực của "
    "bạn dưới dạng kết quả, không phải hoạt động. Làm tốt lắm khi hoàn thành bài này. Tiếp "
    "theo, bạn sẽ học Yamazumi, cân bằng công việc trên chuyền."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "X-Matrix & Hoshin Kanri",
        "points": [("Your whole strategy on one page", "đặt toàn bộ chiến lược"),
                   ("Objectives → goals → projects → targets → owners", "Nó nối mục tiêu dài hạn"),
                   ("A short list of real actions", "Việc của nó là biến"),
                   ("Not a chart for the wall", "Nó không phải biểu đồ màu mè")],
        "example": "Arjun wants reliable delivery and fewer defects. Can he trace that goal to work on the "
                   "floor?",
        "example_cue": "Arjun muốn giao hàng ổn định",
        "script": "Đây là ý chính. X-Matrix đặt toàn bộ chiến lược lên một trang. Nó nối mục tiêu dài hạn, "
                  "mục tiêu năm nay, dự án cải tiến, chỉ tiêu đo được, và người phụ trách. Việc của nó là "
                  "biến chiến lược thành vài hành động thật. Nó không phải biểu đồ màu mè để treo tường. "
                  "Arjun muốn giao hàng ổn định và ít lỗi hơn. Liệu anh có lần theo mục tiêu đó tới tận "
                  "việc dưới xưởng không? Trước hết, phương pháp này từ đâu ra?",
    },
    {
        "key": "p02", "num": 2, "title": "Origins & Alignment",
        "points": [("Hoshin Kanri: direction management", "Tạm hiểu là"),
                   ("Aligns direction with daily work", "Nó gắn hướng bạn đi"),
                   ("Limit priorities to what you can resource", "Vậy hãy giới hạn ưu tiên"),
                   ("Two-way, not top-down", "Và giữ trao đổi")],
        "example": "Arjun's site ran dozens of local Kaizens — only a few truly helped customer delivery.",
        "example_cue": "Nhà máy anh chạy hàng chục",
        "script": "Hoshin Kanri là cách làm của Nhật. Tạm hiểu là quản lý định hướng. Nó gắn hướng bạn đi "
                  "với việc bạn làm mỗi ngày. X-Matrix chỉ là hình ảnh của sự gắn kết đó. Đây là cái bẫy "
                  "Arjun gặp. Nhà máy anh chạy hàng chục dự án Kaizen nhỏ. Chỉ vài dự án thật sự giúp giao "
                  "hàng cho khách. Vậy hãy giới hạn ưu tiên theo nguồn lực bạn có. Và giữ trao đổi hai "
                  "chiều, không chỉ từ trên xuống. Vậy trên trang có gì?",
    },
    {
        "key": "p03", "num": 3, "title": "Four Core Quadrants",
        "points": [("Breakthrough objectives: 3–5 years", "Một, mục tiêu đột phá"),
                   ("Annual objectives: this year", "Hai, mục tiêu năm"),
                   ("Improvement projects", "Ba, dự án cải tiến"),
                   ("KPIs and targets: the proof", "Bốn, KPI và chỉ tiêu")],
        "example": "Arjun's chain runs from world-class quality down to one yield target.",
        "example_cue": "Chuỗi của Arjun",
        "script": "Một X-Matrix thường có bốn phần nối nhau. Một, mục tiêu đột phá, ba đến năm năm tới. "
                  "Hai, mục tiêu năm, tiến độ cần đạt năm nay. Ba, dự án cải tiến, việc làm thay đổi kết "
                  "quả. Bốn, KPI và chỉ tiêu, bằng chứng là nó hiệu quả. Người phụ trách nằm bên cạnh, "
                  "trong bảng trách nhiệm. Bố cục tùy mẫu, nên luôn thêm chú thích. Chuỗi của Arjun đi từ "
                  "chất lượng đẳng cấp thế giới xuống một chỉ tiêu tỷ lệ đạt. Bắt đầu từ trên cùng.",
    },
    {
        "key": "p04", "num": 4, "title": "Breakthrough Objectives",
        "points": [("A few big outcomes: 3 to 5", "Chọn ba đến năm"),
                   ("Result, horizon, today's baseline", "Nêu kết quả"),
                   ("Check for goals that fight", "Và kiểm tra các mục tiêu")],
        "example": "Arjun's outcome: cut customer returns by two thirds, while output grows.",
        "example_cue": "Arjun viết một kết quả rõ ràng",
        "script": "Mục tiêu đột phá nêu vài kết quả lớn, vượt trên cải tiến hằng ngày. Chọn ba đến năm, "
                  "không phải danh sách ước muốn. Nêu kết quả, thời hạn, và mức hiện tại. Và kiểm tra các "
                  "mục tiêu mâu thuẫn, như tốc độ với an toàn. Arjun viết một kết quả rõ ràng. Giảm hai "
                  "phần ba hàng bị khách trả lại, trong khi sản lượng tăng. Để ý, đó là kết quả, không phải "
                  "hoạt động. Bạn đo được. Vậy chia nó cho năm nay thế nào?",
    },
    {
        "key": "p05", "num": 5, "title": "Annual Objectives",
        "points": [("Measurable results for this year", "Mục tiêu năm biến"),
                   ("Baseline, target, period, data source", "Xác định mức gốc"),
                   ("Catchball: test feasibility together", "Rồi bàn bạc qua lại")],
        "example": "Year one: part of the returns drop, agreed after studying field failures.",
        "example_cue": "Năm đầu",
        "script": "Mục tiêu năm biến định hướng đó thành kết quả đo được trong năm nay. Đừng chỉ giao những "
                  "con số phần trăm tròn. Xác định mức gốc, mục tiêu, thời gian, và nguồn dữ liệu. Giữ danh "
                  "sách ngắn. Rồi bàn bạc qua lại. Đó là lúc các nhóm thử xem mục tiêu có thật sự khả thi. "
                  "Năm đầu, Arjun nhắm một phần mức giảm, chưa phải toàn bộ. Các nhóm đồng ý sau khi xem "
                  "lỗi ngoài thị trường. Vậy dự án nào đưa bạn tới đó?",
    },
    {
        "key": "p06", "num": 6, "title": "Improvement Projects",
        "points": [("Problem, scope, owner, milestones, check", "Dự án tốt có"),
                   ("More inspection rarely = breakthrough", "Thêm kiểm tra"),
                   ("Choose on evidence: impact vs effort", "Chọn dự án dựa trên bằng chứng")],
        "example": "A barcode-to-BOM interlock blocks wrong components — success claimed only when tests and "
                   "defect data agree.",
        "example_cue": "Trên chuyền điện thoại của Arjun",
        "script": "Dự án là những thay đổi giúp đạt chỉ tiêu năm. Dự án tốt có mô tả vấn đề, phạm vi, người "
                  "phụ trách, mốc thời gian, và cách kiểm chứng kết quả. Đây là lỗi thường gặp. Thêm kiểm "
                  "tra hiếm khi tạo đột phá. Chọn dự án dựa trên bằng chứng, cân tác động với công sức, chi "
                  "phí, và rủi ro. Trên chuyền điện thoại của Arjun, khóa liên động mã vạch với BOM chặn "
                  "linh kiện sai. Nhưng anh chỉ báo thành công khi thử nghiệm và dữ liệu lỗi khớp nhau. Làm "
                  "sao biết nó hiệu quả?",
    },
    {
        "key": "p07", "num": 7, "title": "Leading & Lagging KPIs",
        "points": [("Lagging: results already got", "Chỉ số trễ đo"),
                   ("Leading: conditions that predict them", "Chỉ số sớm đo"),
                   ("Define denominator and data source", "Xác định mẫu số"),
                   ("Don't reward redefined numbers", "Và đừng bao giờ thưởng")],
        "example": "On Arjun's line, 98% of units pass first time.",
        "example_cue": "Trên chuyền của Arjun",
        "script": "Đó là việc của KPI. Chỉ số trễ đo kết quả đã có, như tỷ lệ đạt lần đầu, hàng trả lại, và "
                  "giao đúng hạn. Chỉ số sớm đo các điều kiện dự báo chúng, như đánh giá, kiểm tra cài đặt, "
                  "và đào tạo. Bạn cần cả hai. Xác định mẫu số và nguồn dữ liệu của từng chỉ số. Và đừng "
                  "bao giờ thưởng một con số chỉ tốt lên vì ai đó đổi định nghĩa. Trên chuyền của Arjun, "
                  "chín mươi tám phần trăm sản phẩm đạt ngay lần đầu. Nhưng mỗi dự án tác động mạnh tới "
                  "đâu?",
    },
    {
        "key": "p08", "num": 8, "title": "Correlation Strength",
        "points": [("Symbols show link strength", "Ma trận dùng ký hiệu"),
                   ("Agree the legend first", "thống nhất chú thích trước"),
                   ("Score the link, not importance", "Chấm điểm mối liên kết"),
                   ("Look for gaps and over-claims", "Rồi tìm chỗ trống")],
        "example": "Arjun's fixture interlock strongly cuts wrong parts — and barely touches energy use.",
        "example_cue": "Khóa liên động đồ gá của Arjun",
        "script": "Ma trận dùng ký hiệu để cho thấy hai mục liên kết mạnh tới đâu. Thường thì chấm tròn đặc "
                  "là mạnh, vòng tròn rỗng là vừa. Không có quy ước chung, nên hãy thống nhất chú thích "
                  "trước. Chấm điểm mối liên kết, không phải cảm giác mục đó quan trọng. Rồi tìm chỗ trống. "
                  "Có mục tiêu năm nào không có dự án đứng sau? Có dự án nào nhận là giúp mọi thứ? Khóa "
                  "liên động đồ gá của Arjun giảm mạnh lỗi lắp sai linh kiện. Nó hầu như không ảnh hưởng "
                  "điện năng. Vậy ai đảm bảo việc được làm?",
    },
    {
        "key": "p09", "num": 9, "title": "Ownership & Catchball",
        "points": [("One accountable owner each", "Mỗi mục tiêu và dự án"),
                   ("Name supporting teams", "Nêu tên cả các nhóm hỗ trợ"),
                   ("RACI: responsible, accountable, consulted, informed", "Ai thực hiện"),
                   ("Owner needs budget and authority", "Bảo đảm người phụ trách")],
        "example": "Set-top box test automation: Engineering, Production, Quality and IT help — one project "
                   "leader stays accountable.",
        "example_cue": "Ở dự án tự động hóa kiểm tra",
        "script": "Mục tiêu thất bại khi trách nhiệm mơ hồ. Mỗi mục tiêu và dự án cần một người chịu trách "
                  "nhiệm. Nêu tên cả các nhóm hỗ trợ. Đó là ý tưởng của RACI. Ai thực hiện, ai chịu trách "
                  "nhiệm, ai được hỏi ý kiến, và ai được thông báo? Bảo đảm người phụ trách có ngân sách và "
                  "quyền để gỡ rào cản. Ở dự án tự động hóa kiểm tra đầu thu truyền hình của Arjun, Kỹ "
                  "thuật, Sản xuất, Chất lượng, và IT đều giúp. Nhưng một trưởng dự án chịu trách nhiệm. "
                  "Nếu dự án chững lại, bạn biết hỏi ai.",
    },
    {
        "key": "p10", "num": 10, "title": "Construction Workshop",
        "points": [("Gather evidence first", "Trước buổi hội thảo"),
                   ("Scope, baseline, objectives, outcomes", "Thống nhất phạm vi"),
                   ("High-impact projects, each with a KPI", "Chọn dự án tác động cao"),
                   ("Score links, assign owners, set reviews", "Cuối cùng, chấm điểm liên kết")],
        "example": "In Arjun's workshop, three departments linked projects to one delivery target.",
        "example_cue": "Ở hội thảo của Arjun",
        "script": "Xây ma trận từ chiến lược xuống việc thật. Trước buổi hội thảo, thu thập bằng chứng về "
                  "khách hàng, hiệu suất, năng lực, và chi phí. Rồi làm từng bước. Thống nhất phạm vi và "
                  "mức gốc. Chọn vài mục tiêu đột phá. Xác định kết quả năm nay. Chọn dự án tác động cao, "
                  "mỗi dự án một KPI. Cuối cùng, chấm điểm liên kết, giao người phụ trách, và đặt nhịp xem "
                  "xét. Ở hội thảo của Arjun, ba phòng ban nối dự án với một chỉ tiêu giao hàng. Ma trận "
                  "hoàn chỉnh của bạn trông thế nào?",
    },
    {
        "key": "p11", "num": 11, "title": "Worked Example",
        "points": [("Delivery 90% → 98%", "giao đúng hạn tăng"),
                   ("First-pass yield → 99%", "Tỷ lệ đạt lần đầu lên"),
                   ("Changeover 50 → 20 minutes", "Thời gian chuyển đổi giảm"),
                   ("Planning, Quality, Engineering own one each", "Kế hoạch lo giao hàng")],
        "example": "Projects: a readiness dashboard, a barcode interlock and a SMED pilot.",
        "example_cue": "Các dự án là",
        "script": "Đây là ma trận hoàn chỉnh của Arjun. Các con số là giả định để học. Đột phá của anh là "
                  "giao hàng ổn định, ngăn ngừa lỗi, và năng lực linh hoạt. Năm nay, giao đúng hạn tăng từ "
                  "chín mươi lên chín mươi tám phần trăm. Tỷ lệ đạt lần đầu lên chín mươi chín. Thời gian "
                  "chuyển đổi giảm từ năm mươi phút xuống hai mươi. Các dự án là bảng theo dõi sẵn sàng, "
                  "khóa liên động mã vạch, và thí điểm SMED. Kế hoạch lo giao hàng, Chất lượng lo tỷ lệ "
                  "đạt, Kỹ thuật lo chuyển đổi. Bạn thấy từng đường nối chưa?",
    },
    {
        "key": "p12", "num": 12, "title": "Review Cadence — PDCA",
        "points": [("A living tool: Plan, Do, Check, Act", "Plan, Do, Check"),
                   ("Daily / weekly: exceptions, milestones", "Hằng ngày và hằng tuần"),
                   ("Monthly: KPI trends and risks", "Hằng tháng, xem"),
                   ("Quarterly: still supports strategy?", "Hằng quý, hỏi")],
        "example": "Yield stalled even after training — so Arjun checked whether the process control really "
                   "changed.",
        "example_cue": "Tỷ lệ đạt chững lại",
        "script": "X-Matrix là công cụ sống, không phải tấm áp phích. Xem xét nó theo Plan, Do, Check, Act. "
                  "So kết quả với mục tiêu, tìm nguyên nhân khoảng cách, rồi điều chỉnh. Hằng ngày và hằng "
                  "tuần, theo dõi ngoại lệ và các mốc. Hằng tháng, xem xu hướng KPI và rủi ro. Hằng quý, "
                  "hỏi mỗi dự án còn hỗ trợ chiến lược không. Đây là bài học của Arjun. Tỷ lệ đạt chững lại "
                  "dù đã đào tạo xong. Nên anh kiểm tra việc kiểm soát quy trình có thật sự thay đổi không. "
                  "Cần tránh những bẫy nào?",
    },
    {
        "key": "p13", "num": 13, "title": "Do's & Don'ts",
        "points": [("A few measurable outcomes, clear owners", "Vậy hãy giữ vài"),
                   ("Check causal links and resources", "Hãy kiểm tra các liên kết"),
                   ("Not everything 'strongly linked'", "đừng đánh dấu mọi dự án"),
                   ("Finished project ≠ delivered benefit", "Đừng coi dự án xong")],
        "example": "One project was marked complete, yet complaints held steady.",
        "example_cue": "Một dự án của Arjun",
        "script": "Ma trận rất nhanh thành giấy tờ chết. Quá nhiều mục tiêu, từ ngữ mơ hồ, liên kết không "
                  "kiểm tra sẽ gây ra điều đó. Vậy hãy giữ vài kết quả đo được, có người phụ trách rõ. Hãy "
                  "kiểm tra các liên kết nhân quả và nguồn lực đứng sau. Nhưng đừng đánh dấu mọi dự án liên "
                  "kết mạnh với mọi KPI. Đừng coi dự án xong là lợi ích đã có. Và đừng bao giờ lặng lẽ sửa "
                  "mức gốc. Một dự án của Arjun được đánh dấu hoàn thành, mà khiếu nại vẫn vậy. Bạn chứng "
                  "minh giá trị thật thế nào?",
    },
    {
        "key": "p14", "num": 14, "title": "Cost–Benefit Math",
        "points": [("On-time delivery = on time ÷ total due", "Giao đúng hạn là"),
                   ("Relative drop = drop ÷ old rate", "Mức giảm tương đối là"),
                   ("Payback = investment ÷ monthly savings", "Thời gian hoàn vốn là")],
        "example": "Defects 2% → 1.2% sounds small — it's a 40% relative drop. The interlock pays back in 6 "
                   "months.",
        "example_cue": "Lỗi giảm từ hai",
        "script": "Lợi ích cần công thức thống nhất, không thì chẳng ai tin. Giao đúng hạn là số lô giao "
                  "đúng hạn chia tổng lô đến hạn. Mức giảm tương đối là phần giảm chia cho tỷ lệ cũ. Thời "
                  "gian hoàn vốn là vốn đầu tư chia khoản tiết kiệm hằng tháng đã xác minh. Đây là cái bẫy "
                  "bạn sẽ gặp. Lỗi giảm từ hai phần trăm xuống một phẩy hai nghe có vẻ nhỏ. Thật ra đó là "
                  "mức giảm tương đối bốn mươi phần trăm. Và khóa liên động của Arjun hoàn vốn trong sáu "
                  "tháng. Vậy ngày mai bắt đầu thế nào?",
    },
    {
        "key": "p15", "num": 15, "title": "90-Day Roadmap",
        "points": [("Days 1–30: baselines, draft matrix", "Ba mươi ngày đầu"),
                   ("Days 31–60: catchball, projects, owners", "Ba mươi ngày tiếp"),
                   ("Days 61–90: check links, review, audit", "Ba mươi ngày cuối")],
        "example": "What outcome? Which target? Which project? Which KPI? Who owns the result?",
        "example_cue": "Kết quả nào quan trọng",
        "script": "Bắt đầu bằng thí điểm, và tạo thói quen xem xét trước khi mở rộng khắp nơi. Ba mươi ngày "
                  "đầu, thu thập mức gốc và lập bản nháp ma trận. Ba mươi ngày tiếp, bàn bạc mục tiêu với "
                  "các nhóm, duyệt dự án, và giao người phụ trách. Ba mươi ngày cuối, kiểm tra liên kết, "
                  "xem xét khoảng trống, và đánh giá kết quả. Rồi hỏi năm câu. Kết quả nào quan trọng? Chỉ "
                  "tiêu nào hỗ trợ nó? Dự án nào thay đổi quy trình? KPI nào chứng minh? Và ai chịu trách "
                  "nhiệm kết quả?",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "flow", "items": [
        {"label": "Long-term objectives", "icon": "chartUp", "with": 1},
        {"label": "This year's goals", "icon": "calendar", "with": 1},
        {"label": "Improvement projects", "icon": "wrench", "with": 1},
        {"label": "Targets and owners", "icon": "person", "tone": "good", "with": 2}]},
    "p02": {"type": "icons", "items": [
        {"label": "Direction management", "icon": "sequence", "with": 0},
        {"label": "Strategy meets daily work", "icon": "calendar", "with": 1}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Dozens of local Kaizens", "sub": "Few helped delivery", "icon": "stack", "with": "example"},
            {"label": "A few resourced priorities", "sub": "Two-way, not top-down", "icon": "key", "with": 2}]}},
    "p03": {"type": "icons", "items": [
        {"label": "Breakthrough", "sub": "3–5 years", "icon": "chartUp", "with": 0},
        {"label": "Annual", "sub": "This year", "icon": "calendar", "with": 1},
        {"label": "Projects", "sub": "The work", "icon": "wrench", "with": 2},
        {"label": "KPIs & targets", "sub": "The proof", "icon": "check", "tone": "good", "with": 3}]},
    "p04": {"type": "icons", "items": [
        {"label": "3 to 5 big outcomes", "icon": "key", "with": 0},
        {"label": "Result, horizon, baseline", "icon": "clipboard", "with": 1},
        {"label": "Goals that fight", "sub": "Speed vs safety", "icon": "scale", "tone": "bad", "with": 2}],
        "then": {"type": "stat", "value": 2, "suffix": "/3", "icon": "chartDown", "label": "fewer customer returns",
                 "unit": "While output grows: a result, not an activity", "with": "example"}},
    "p05": {"type": "doc", "items": [
        {"label": "Annual objective · Year 1", "icon": "label", "with": 0},
        {"label": "Baseline · target · period", "icon": "clipboard", "with": 1},
        {"label": "Data source named", "icon": "search", "with": 1},
        {"label": "Catchball: is it feasible?", "icon": "sequence", "with": 2},
        {"label": "Agreed from field failures", "icon": "check", "with": "example"}]},
    "p06": {"type": "icons", "items": [
        {"label": "Problem, scope, owner", "icon": "clipboard", "with": 0},
        {"label": "More inspection", "sub": "Rarely a breakthrough", "icon": "search", "tone": "bad", "with": 1},
        {"label": "Impact vs effort", "icon": "scale", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Scan the part barcode", "icon": "barcode", "with": "example"},
            {"label": "Check against the BOM", "icon": "clipboard", "with": "example"},
            {"label": "Wrong part? Blocked", "icon": "lock", "tone": "good", "with": "example"}]}},
    "p07": {"type": "versus", "items": [
        {"label": "Lagging", "sub": "Yield, returns, delivery", "icon": "chartUp", "with": 0},
        {"label": "Leading", "sub": "Audits, setups, training", "icon": "search", "with": 1}],
        "then": {"type": "stat", "value": 98, "suffix": "%", "icon": "check", "label": "pass first time",
                 "unit": "First-pass yield on Arjun's line", "with": "example"}},
    "p08": {"type": "matrix", "prefix": "check", "cols": ["Wrong parts", "Yield", "Energy"],
            "note": "Score the link, not the importance", "items": [
        {"label": "Interlock", "cells": [3, 3, None], "with": "example"},
        {"label": "SMED pilot", "cells": [None, None, 3], "with": "example"}]},
    "p09": {"type": "icons", "items": [
        {"label": "Responsible", "icon": "wrench", "with": 2},
        {"label": "Accountable", "sub": "One owner", "icon": "person", "tone": "good", "with": 0},
        {"label": "Consulted", "icon": "search", "with": 2},
        {"label": "Informed", "icon": "clipboard", "with": 2}]},
    "p10": {"type": "steps", "items": [
        {"label": "Evidence", "with": 0}, {"label": "Scope, baseline", "with": 1},
        {"label": "Objectives", "with": 1}, {"label": "Projects + KPI", "with": 2},
        {"label": "Links, owners", "with": 3}, {"label": "Review rhythm", "with": 3}]},
    "p11": {"type": "compare", "before": {"label": "Today", "value": 90}, "after": {"label": "This year", "value": 98},
            "suffix": "%", "unit": "on-time delivery", "note": "Planning owns it", "with": 0,
            "then": {"type": "icons", "with": "example", "items": [
                {"label": "Readiness dashboard", "sub": "Delivery", "icon": "chartUp", "with": "example"},
                {"label": "Barcode interlock", "sub": "Yield to 99%", "icon": "barcode", "with": "example"},
                {"label": "SMED pilot", "sub": "Changeover 50 → 20 min", "icon": "clock", "with": "example"}]}},
    "p12": {"type": "timeline", "items": [
        {"label": "Exceptions, milestones", "sub": "Daily / weekly", "icon": "calendar", "with": 1},
        {"label": "KPI trends, risks", "sub": "Monthly", "icon": "chartUp", "with": 2},
        {"label": "Still on strategy?", "sub": "Quarterly", "icon": "search", "with": 3}]},
    "p13": {"type": "icons", "items": [
        {"label": "Few outcomes, clear owners", "icon": "person", "tone": "good", "with": 0},
        {"label": "Check links + resources", "icon": "check", "tone": "good", "with": 1},
        {"label": "Everything 'strong'", "icon": "cross", "tone": "bad", "with": 2},
        {"label": "Finished ≠ delivered", "icon": "warning", "tone": "bad", "with": 3}]},
    "p14": {"type": "compare", "before": {"label": "Before", "value": 2}, "after": {"label": "After", "value": 1.2},
            "decimals": 1, "suffix": "%", "unit": "defect rate", "note": "A 40% relative drop · 6-month payback", "with": "example"},
    "p15": {"type": "timeline", "items": [
        {"label": "Baselines, draft matrix", "sub": "Days 1–30", "icon": "clipboard", "with": 0},
        {"label": "Catchball, projects, owners", "sub": "31–60", "icon": "person", "with": 1},
        {"label": "Check links, review, audit", "sub": "61–90", "icon": "search", "with": 2}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "Which of these belongs in the KPIs / targets dimension, not the breakthrough objectives?",
        "options": ["Become world-class in product quality", "Raise first-pass yield to 99% this year", "Delight every customer"],
        "correct": 1,
        "explanation": "A target is measurable, with a number and a date. The others are directional objectives, "
                       "not measures.",
        "q_script": "Kiểm tra nhanh. Mục nào thuộc về KPI và chỉ tiêu, chứ không phải mục tiêu đột phá? Dành "
                    "vài giây nhé.",
        "a_script": "Nâng tỷ lệ đạt lần đầu lên chín mươi chín phần trăm năm nay. Chỉ tiêu có con số và thời "
                    "hạn. Hai mục kia là hướng đi, không phải thước đo.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "A plant's annual on-time delivery goal has no project linked to it. What should the team "
                    "do FIRST?",
        "options": ["Mark a strong link to the nearest project", "Find or launch a project that can move delivery — or rethink the goal",
                    "Leave it; the KPI will improve on its own"],
        "correct": 1,
        "explanation": "A goal with no supporting project is a gap. Close it with real work, or revise the goal; "
                       "never fill the box with a link that has no mechanism.",
        "q_script": "Thêm một câu, lần này là tình huống. Mục tiêu giao hàng năm của một nhà máy không có dự "
                    "án nào liên kết. Nhóm nên làm gì trước? Hãy nghĩ xem.",
        "a_script": "Tìm hoặc mở dự án thật sự cải thiện được giao hàng, hoặc xem lại mục tiêu. Vẽ liên kết "
                    "không có cơ chế thật chỉ che giấu khoảng trống.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
