"""yamazumi in Vietnamese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Vietnamese neural female voice (vi-VN-HoaiMyNeural).

  bash tools/build_hindi.sh yamazumi_vi --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "yz_vi"
NAME = "yamazumi_vi"
LANG = "vi"
VOICE = "vi-VN-HoaiMyNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Vietnamese script for the voice. Longest first.
SPOKEN = {
    "Zero Defects": "zia-rô đi-phéc",
    "Yamazumi": "Da-ma-zu-mi",
    "Heijunka": "Hây-dzun-ca",
    "Gemba": "Ghem-ba",
    "TAKT": "tắc",
    "ECRS": "e xê e-rờ ét",
    "SMED": "ét-mét",
    "ESD": "e ét đê",
    "SOP": "ét ô pê",
    "A": "a",
    "B": "bê",
    "C": "xê",
    "D": "đê",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Chiều nào tổ lắp đầu thu truyền hình của Meera cũng bị chậm. Ba công nhân phải chờ, "
    "trong khi một người ngập trong ốc vít. Không ai lười cả. Chỉ là công việc bị chất không "
    "đều. Trong bài này, bạn sẽ học Yamazumi, một biểu đồ đơn giản cho thấy chính xác việc "
    "dồn ở đâu. Và bạn sẽ thấy Meera cân bằng lại chuyền bằng dữ liệu thật."
)
OUTRO_SCRIPT = (
    "Vậy, có ba điều cần nhớ. Đo việc thật, không phải trường hợp tốt nhất. Chồng nó so với "
    "TAKT để thấy việc dồn ở đâu. Và cân bằng lại cẩn thận, không bao giờ đánh đổi an toàn "
    "hay chất lượng. Việc của bạn tuần này: bấm giờ một trạm trên chuyền, và vẽ cột của nó so "
    "với TAKT. Bạn đã làm rất tốt khi hoàn thành bài này. Tiếp theo, bạn sẽ học Zero Defects, "
    "bài cuối của khóa học."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Yamazumi Is",
        "points": [("A stacked bar chart of work per station", "Đó là biểu đồ cột chồng"),
                   ("Japanese: 'piling up'", "Từ tiếng Nhật này"),
                   ("Each bar: one operator's tasks", "Mỗi cột chồng"),
                   ("Above the TAKT line = can't keep up", "Cột nào vượt trên")],
        "example": "Meera's set-top box cell: four operators, four stacked bars, one TAKT line.",
        "example_cue": "Đây là tổ của Meera",
        "script": "Vậy Yamazumi là gì? Đó là biểu đồ cột chồng của công việc ở mỗi trạm. Từ tiếng Nhật này "
                  "nghĩa là chất đống. Mỗi cột chồng các việc của một công nhân, tính bằng giây. Một đường "
                  "ngang đánh dấu thời gian TAKT, nhịp khách hàng cần. Cột nào vượt trên đường đó sẽ không "
                  "theo kịp. Nó biến các nghiên cứu thời gian thành buổi trao đổi về cân bằng. Đây là tổ "
                  "của Meera, với bốn công nhân. Bạn đã thấy vấn đề chưa?",
    },
    {
        "key": "p02", "num": 2, "title": "Purpose & Benefits",
        "points": [("Imbalance, waiting, overload at a glance", "Bạn thấy mất cân bằng"),
                   ("Objective basis for staffing", "Nó cho bạn cơ sở khách quan"),
                   ("Shows where cross-training helps", "Nó cũng cho thấy chỗ nào"),
                   ("Never replaces engineering checks", "Nhưng Yamazumi không bao giờ thay thế")],
        "example": "One operator waits while another fights a long screw-fastening job — moving one small "
                   "task could smooth the flow.",
        "example_cue": "Ở tổ của Meera",
        "script": "Sao phải làm vậy? Vì biểu đồ làm vấn đề hiện rõ. Bạn thấy mất cân bằng, chờ đợi và quá "
                  "tải ngay lập tức. Nó cho bạn cơ sở khách quan để bố trí người, không theo cảm tính. Nó "
                  "cũng cho thấy chỗ nào nên đào tạo chéo. Ở tổ của Meera, một người chờ trong khi người "
                  "khác vật lộn với khâu bắt vít lâu. Chuyển một việc nhỏ có thể làm dòng chảy êm hơn. "
                  "Nhưng Yamazumi không bao giờ thay thế kiểm tra kỹ thuật. Trước hết, bạn cần ba thời gian "
                  "chính.",
    },
    {
        "key": "p03", "num": 3, "title": "TAKT, Cycle & Work Content",
        "points": [("TAKT: net time ÷ good units needed", "Đó là thời gian khả dụng ròng"),
                   ("Cycle time: how often a unit leaves", "Thời gian chu kỳ là"),
                   ("Work content: sum of manual tasks", "Nội dung công việc là"),
                   ("Keep machine time separate", "Hãy tách riêng thời gian máy")],
        "example": "420 net minutes ÷ 840 units = TAKT of 30 seconds. Station B needs 35.",
        "example_cue": "Meera có bốn trăm",
        "script": "Đầu tiên là thời gian TAKT. Đó là thời gian khả dụng ròng chia cho số sản phẩm đạt khách "
                  "hàng cần. Thời gian chu kỳ là khoảng cách giữa hai sản phẩm thực sự rời trạm. Nội dung "
                  "công việc là tổng các việc thủ công trên một sản phẩm. Hãy tách riêng thời gian máy. "
                  "Meera có bốn trăm hai mươi phút ròng. Nhu cầu là tám trăm bốn mươi sản phẩm. Vậy TAKT là "
                  "ba mươi giây. Trạm B của cô cần ba mươi lăm. Một mình nó có theo kịp không?",
    },
    {
        "key": "p04", "num": 4, "title": "Chart Structure",
        "points": [("One bar per operator or station", "Bạn vẽ một cột đứng"),
                   ("Seconds up the side, TAKT line across", "Trục dọc"),
                   ("Each block = a task, in order", "Mỗi khối màu"),
                   ("Colors show task types, not scores", "Màu chỉ loại việc")],
        "example": "Station A stacks to 22 seconds; Station B reaches 35, well above the line.",
        "example_cue": "Trên biểu đồ của Meera",
        "script": "Giờ hãy dựng biểu đồ. Bạn vẽ một cột đứng cho mỗi công nhân hoặc trạm. Trục dọc là số "
                  "giây. Một đường ngang đánh dấu TAKT. Mỗi khối màu là một việc, xếp chồng theo thứ tự "
                  "công việc chuẩn. Màu chỉ loại việc, không bao giờ là điểm hiệu suất. Ghi mẫu đo và ca "
                  "cho mỗi cột. Trên biểu đồ của Meera, trạm A chồng tới hai mươi hai giây. Trạm B lên tới "
                  "ba mươi lăm, vượt xa đường. Vậy các con số này từ đâu ra?",
    },
    {
        "key": "p05", "num": 5, "title": "Reliable Time Study",
        "points": [("Define where each task starts and ends", "Xác định mỗi việc"),
                   ("Many cycles, across shifts", "Quan sát nhiều chu kỳ"),
                   ("Capture walking, stops, changeovers", "Ghi cả việc đi lại"),
                   ("Separate machine from manual time", "Tách thời gian máy")],
        "example": "Firmware flashing runs while the operator fastens screws, so Meera times each element "
                   "separately.",
        "example_cue": "Ở tổ của Meera",
        "script": "Chúng đến từ quan sát thực tế tại Gemba. Biểu đồ chỉ tốt bằng dữ liệu của nó. Xác định "
                  "mỗi việc bắt đầu và kết thúc ở đâu. Quan sát nhiều chu kỳ, qua các ca, không chỉ lần "
                  "nhanh nhất. Ghi cả việc đi lại, dừng ngắn và chuyển đổi. Tách thời gian máy khỏi thao "
                  "tác tay. Ở tổ của Meera, máy nạp phần mềm chạy trong khi công nhân bắt vít. Nên cô bấm "
                  "giờ từng bước riêng. Bạn sẽ thấy những loại công việc nào?",
    },
    {
        "key": "p06", "num": 6, "title": "Classifying the Work",
        "points": [("Value-added: what the customer wants", "Việc tạo giá trị thay đổi"),
                   ("Necessary non-value-added: checks, traceability", "Việc cần thiết nhưng không tạo giá trị"),
                   ("Waste: searching, walking, waiting", "Lãng phí là tìm kiếm"),
                   ("ECRS — but keep quality & safety checks", "Hãy thử thách mỗi bước")],
        "example": "Meera's operator walks 5 seconds to fetch screws. Point-of-use bins remove that waste.",
        "example_cue": "Công nhân của Meera đi",
        "script": "Bạn sẽ thấy ba loại công việc. Việc tạo giá trị thay đổi sản phẩm theo cách khách hàng "
                  "muốn. Việc cần thiết nhưng không tạo giá trị gồm kiểm tra bắt buộc và truy xuất. Lãng "
                  "phí là tìm kiếm, đi lại và chờ đợi. Hãy thử thách mỗi bước bằng ECRS: loại bỏ, kết hợp, "
                  "sắp xếp lại, đơn giản hóa. Nhưng đừng bỏ kiểm tra chất lượng hay an toàn bắt buộc. Công "
                  "nhân của Meera đi năm giây để lấy ốc vít. Thùng đặt tại chỗ dùng loại bỏ lãng phí đó. "
                  "Giờ bạn có thể vẽ trạng thái hiện tại.",
    },
    {
        "key": "p07", "num": 7, "title": "Building Current State",
        "points": [("Approved demand → TAKT", "Bắt đầu với nhu cầu đã duyệt"),
                   ("One bar per station, TAKT line drawn", "Dựng một cột cho mỗi trạm"),
                   ("Check the chart against reality", "Rồi đi xuống xưởng"),
                   ("A short bar ≠ spare capacity", "cột ngắn không chứng minh")],
        "example": "TAKT 30 s: A = 22, B = 35, C = 27, D = 20. B is 5 seconds over — the first priority.",
        "example_cue": "Đây là trạng thái hiện tại của Meera",
        "script": "Bắt đầu với nhu cầu đã duyệt, và tính TAKT. Dựng một cột cho mỗi trạm, chồng từng việc, "
                  "và vẽ đường TAKT. Rồi đi xuống xưởng và đối chiếu biểu đồ với thực tế. Đây là trạng thái "
                  "hiện tại của Meera. Trạm A chạy hai mươi hai giây, và B chạy ba mươi lăm. C chạy hai "
                  "mươi bảy, và D chạy hai mươi. Trạm B vượt TAKT năm giây. Đó là ưu tiên đầu tiên của cô. "
                  "Và nhớ rằng, cột ngắn không chứng minh bạn còn dư năng lực.",
    },
    {
        "key": "p08", "num": 8, "title": "Line Balancing",
        "points": [("Move tasks or improve methods", "Cân bằng là chuyển"),
                   ("Not perfectly equal bars", "Mục tiêu không phải là các cột bằng nhau"),
                   ("Respect layout, sequence, skills, checks", "Bạn phải tôn trọng bố trí"),
                   ("Try ECRS before adding people", "Thử ECRS")],
        "example": "A 5-second labeling task moves from B to D: B = 30, D = 25. Then pilot and re-measure.",
        "example_cue": "Meera tìm ra việc dán nhãn năm giây",
        "script": "Cân bằng là chuyển các việc khả thi, hoặc cải tiến phương pháp, để mọi trạm giữ được "
                  "nhịp. Mục tiêu không phải là các cột bằng nhau hoàn toàn. Bạn phải tôn trọng bố trí, "
                  "trình tự việc, đồ gá, kỹ năng và kiểm tra chất lượng. Thử ECRS trước khi thêm người. "
                  "Meera tìm ra việc dán nhãn năm giây không phụ thuộc việc khác của B. Cô chuyển nó sang "
                  "trạm D. B giảm còn ba mươi, và D tăng lên hai mươi lăm. Rồi cô chạy thử và đo lại.",
    },
    {
        "key": "p09", "num": 9, "title": "Manpower & Efficiency",
        "points": [("Manual work ÷ TAKT, round up", "Cộng tổng việc thủ công"),
                   ("Balance efficiency: work vs capacity", "Hiệu suất cân bằng so"),
                   ("A planning floor, not a promise", "Hãy coi đây là mức sàn"),
                   ("Prove output before cutting people", "Đừng bao giờ cắt người")],
        "example": "104 seconds of work at a 30-second TAKT = 4 operators; efficiency about 87%.",
        "example_cue": "Tổ của Meera có một trăm",
        "script": "Bạn thật sự cần bao nhiêu người? Cộng tổng việc thủ công, chia cho TAKT, rồi làm tròn "
                  "lên. Tổ của Meera có một trăm lẻ bốn giây công việc. Với TAKT ba mươi giây, đó là bốn "
                  "công nhân. Hiệu suất cân bằng so việc được giao với năng lực của số người bố trí. Của cô "
                  "khoảng tám mươi bảy phần trăm. Hãy coi đây là mức sàn để lập kế hoạch, không phải lời "
                  "hứa. Đừng bao giờ cắt người trước khi sản lượng đạt được chứng minh, an toàn và ổn định.",
    },
    {
        "key": "p10", "num": 10, "title": "Bottlenecks & Machines",
        "points": [("Not every long bar is an operator bottleneck", "Không phải cột dài nào"),
                   ("Shared machines need their own check", "Máy có thể chạy"),
                   ("Split manual, automatic, loading, waiting", "Tách thời gian tay"),
                   ("Adjust for uptime, changeovers, yield", "Rồi điều chỉnh theo thời gian hoạt động")],
        "example": "Two audio testers: 160 units/hour on paper — about 140 good ones in reality.",
        "example_cue": "Hãy xem hai máy kiểm tra của chuyền âm thanh",
        "script": "Đây là một lỗi thường gặp. Không phải cột dài nào cũng là điểm nghẽn của người. Máy có "
                  "thể chạy khi người làm việc, nên thiết bị dùng chung cần kiểm tra năng lực riêng. Tách "
                  "thời gian tay, chu kỳ tự động, nạp liệu và chờ. Rồi điều chỉnh theo thời gian hoạt động, "
                  "chuyển đổi và tỷ lệ đạt lần đầu. Hãy xem hai máy kiểm tra của chuyền âm thanh trên màn "
                  "hình. Trên giấy, chúng xử lý một trăm sáu mươi sản phẩm một giờ. Thực tế, chỉ khoảng một "
                  "trăm bốn mươi cái đạt. Bạn có tính trước không?",
    },
    {
        "key": "p11", "num": 11, "title": "Mixed-Model Lines",
        "points": [("One chart can hide trouble", "Khi đó một biểu đồ có thể che giấu"),
                   ("Model-specific bars, worst case", "Vậy hãy dùng cột riêng cho từng mẫu"),
                   ("Flexible, qualified staff", "Bố trí nhân sự linh hoạt, đủ năng lực"),
                   ("Heijunka and SMED smooth the mix", "Và dùng Heijunka")],
        "example": "Averages 27 s across the mix, but 42 s on the audio model — a long batch piles up work "
                   "fast.",
        "example_cue": "Một trạm có thể trung bình",
        "script": "Nếu chuyền của bạn làm nhiều mẫu thì sao? Khi đó một biểu đồ có thể che giấu vấn đề. Một "
                  "trạm có thể trung bình hai mươi bảy giây trên cả cơ cấu. Nhưng với mẫu âm thanh, nó cần "
                  "bốn mươi hai. Chạy một lô dài mẫu đó, việc dồn rất nhanh. Vậy hãy dùng cột riêng cho "
                  "từng mẫu, và kiểm tra trường hợp xấu nhất. Bố trí nhân sự linh hoạt, đủ năng lực. Và "
                  "dùng Heijunka và SMED để làm đều cơ cấu. Vậy sao biết cân bằng mới thật sự hiệu quả?",
    },
    {
        "key": "p12", "num": 12, "title": "KPIs & Verification",
        "points": [("A balanced chart is a hypothesis", "Biểu đồ cân bằng chỉ là"),
                   ("Leading: standard-work adherence", "Theo dõi chỉ số dẫn dắt"),
                   ("Lagging: good output, defects, UPPH", "Theo dõi chỉ số kết quả"),
                   ("Check ergonomics with operators", "kiểm tra công thái học")],
        "example": "Plan attainment counts good units against the plan; first-pass yield counts units "
                   "passing first time.",
        "example_cue": "Tỷ lệ đạt kế hoạch đếm",
        "script": "Biểu đồ cân bằng chỉ là một giả thuyết. Bạn chứng minh nó bằng kết quả. Theo dõi chỉ số "
                  "dẫn dắt, như việc tuân thủ công việc chuẩn. Theo dõi chỉ số kết quả, như sản lượng đạt, "
                  "lỗi và sản phẩm trên mỗi giờ công. Giữ định nghĩa nhất quán. Trên màn hình, hai chỉ số "
                  "trông giống nhau nhưng nghĩa khác nhau. Tỷ lệ đạt kế hoạch đếm sản phẩm đạt so với kế "
                  "hoạch. Tỷ lệ đạt lần đầu đếm sản phẩm qua ngay lần đầu. Và sau mỗi thay đổi, hãy kiểm "
                  "tra công thái học cùng công nhân.",
    },
    {
        "key": "p13", "num": 13, "title": "Case: Set-Top Box Cell",
        "points": [("Before: B capped output near 103/hour", "Trước đây, trạm B giới hạn"),
                   ("After: B down to 30 seconds", "Sau khi chạy thử"),
                   ("About 116 good/hour vs 120 theoretical", "Sản lượng tăng lên"),
                   ("Done only after two stable weeks", "Cô chỉ coi là xong")],
        "example": "Short of 120 is normal: uptime and yield always cost something.",
        "example_cue": "Và điều đó bình thường",
        "script": "Cùng xem thay đổi của Meera ra sao. Trước đây, trạm B giới hạn tổ ở khoảng một trăm lẻ "
                  "ba sản phẩm một giờ. Sau khi chạy thử, trạm B giảm còn ba mươi giây. Sản lượng tăng lên "
                  "khoảng một trăm mười sáu sản phẩm đạt một giờ. Vẫn thấp hơn mức lý thuyết một trăm hai "
                  "mươi. Và điều đó bình thường, vì thời gian hoạt động và tỷ lệ đạt luôn tốn một phần. Cô "
                  "chỉ coi là xong sau hai tuần ổn định. Bạn sẽ kiểm tra gì tiếp theo?",
    },
    {
        "key": "p14", "num": 14, "title": "Do's & Don'ts",
        "points": [("Measure real work, keep data current", "Đo việc thật"),
                   ("Involve operators, Quality, Engineering", "Mời công nhân"),
                   ("Protect safety, ESD, testing, traceability", "Bảo vệ an toàn, ESD"),
                   ("No best-case times, no headcount cutting", "Đừng dùng thời gian chu kỳ tốt nhất")],
        "example": "Removing a barcode check looks like 6 seconds saved. It's not a balance — it's a "
                   "traceability risk.",
        "example_cue": "Bỏ bước kiểm tra mã vạch",
        "script": "Vài quy tắc cứng. Đo việc thật, và giữ dữ liệu luôn mới. Mời công nhân, Chất lượng và Kỹ "
                  "thuật tham gia. Bảo vệ an toàn, ESD, kiểm tra và truy xuất nguồn gốc. Đừng dùng thời "
                  "gian chu kỳ tốt nhất. Và đừng biến Yamazumi thành công cụ cắt giảm người, kẻo mọi người "
                  "ngừng chia sẻ dữ liệu thật. Đây là một cái bẫy. Bỏ bước kiểm tra mã vạch trông như tiết "
                  "kiệm sáu giây. Đó không phải cân bằng. Đó là rủi ro truy xuất. Nhóm bạn có nhận ra "
                  "không?",
    },
    {
        "key": "p15", "num": 15, "title": "90-Day Roadmap",
        "points": [("Days 1–30: pilot line, time studies, baseline", "Trong ba mươi ngày đầu"),
                   ("Days 31–60: ECRS, rebalance, qualify", "Trong ba mươi ngày tiếp"),
                   ("Days 61–90: verify, update SOPs, expand", "Trong ba mươi ngày cuối"),
                   ("Keep charts current", "Rồi giữ biểu đồ luôn mới")],
        "example": "An out-of-date chart is worse than no chart at all.",
        "example_cue": "Biểu đồ lỗi thời",
        "script": "Sẵn sàng chưa? Đây là kế hoạch chín mươi ngày. Trong ba mươi ngày đầu, chọn một chuyền "
                  "thí điểm, thu thập nhu cầu và nghiên cứu thời gian, dựng biểu đồ ban đầu. Trong ba mươi "
                  "ngày tiếp, tổ chức hội thảo ECRS, cân bằng lại và chứng nhận công nhân. Trong ba mươi "
                  "ngày cuối, xác nhận tỷ lệ đạt và sản lượng, cập nhật SOP, mở rộng sang các chuyền tương "
                  "tự. Rồi giữ biểu đồ luôn mới khi nhu cầu, cơ cấu hay nhân sự thay đổi. Biểu đồ lỗi thời "
                  "còn tệ hơn không có.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson). Station bars use the
# current state from p07 (TAKT 30 s).
CURRENT = [("A", 22, None), ("B", 35, "bad"), ("C", 27, None), ("D", 20, None)]


def takt_bars(stations, note, unit, with_="example"):
    return {"type": "bars", "label": "TAKT", "value": 30, "suffix": " s", "note": note, "unit": unit,
            "with": with_, "items": [{"label": f"trạm {s}", "value": v, "tone": t, "with": with_}
                                     for s, v, t in stations]}


VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "-", "icon": "stack", "with": 0},
        {"label": "-", "icon": "box", "with": 1},
        {"label": "-", "icon": "person", "with": 2},
        {"label": "TAKT", "icon": "warning", "tone": "bad", "with": 3}],
        "then": takt_bars(CURRENT, "B", "-")},
    "p02": {"type": "icons", "items": [
        {"label": "-", "icon": "search", "with": 0},
        {"label": "-", "icon": "person", "with": 1},
        {"label": "-", "icon": "sequence", "with": 2},
        {"label": "-", "icon": "wrench", "tone": "bad", "with": 3}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "-", "sub": "-", "icon": "screw", "with": "example"},
            {"label": "-", "sub": "-", "icon": "sequence", "with": "example"}]}},
    "p03": {"type": "icons", "items": [
        {"label": "TAKT", "sub": "-", "icon": "clock", "with": 0},
        {"label": "-", "sub": "-", "icon": "sequence", "with": 1},
        {"label": "-", "sub": "-", "icon": "hand", "with": 2},
        {"label": "-", "sub": "-", "icon": "gear", "with": 3}],
        "then": {"type": "stat", "value": 30, "suffix": " s", "icon": "clock", "label": "TAKT",
                 "unit": "420 840", "with": "example"}},
    "p04": takt_bars([("A", 22, None), ("B", 35, "bad")], "B",
                     "TAKT", with_=0),
    "p05": {"type": "flow", "items": [
        {"label": "-", "icon": "pin", "with": 0},
        {"label": "-", "icon": "clock", "with": 1},
        {"label": "-", "icon": "walk", "with": 2},
        {"label": "-", "icon": "gear", "tone": "good", "with": 3}]},
    "p06": {"type": "icons", "items": [
        {"label": "-", "icon": "check", "tone": "good", "with": 0},
        {"label": "-", "icon": "shield", "with": 1},
        {"label": "-", "icon": "cross", "tone": "bad", "with": 2},
        {"label": "ECRS", "icon": "wrench", "with": 3}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "s 5", "sub": "-", "icon": "walk", "with": "example"},
            {"label": "-", "sub": "-", "icon": "tray", "with": "example"}]}},
    "p07": takt_bars(CURRENT, "B s 5", "-"),
    "p08": {"type": "icons", "items": [
        {"label": "-", "icon": "sequence", "with": 0},
        {"label": "-", "icon": "scale", "with": 1},
        {"label": "-", "icon": "clipboard", "with": 2},
        {"label": "ECRS", "icon": "person", "with": 3}],
        "then": takt_bars([("A", 22, None), ("B", 30, "good"), ("C", 27, None), ("D", 25, None)],
                          "s B D 5", "-")},
    "p09": {"type": "stat", "value": 4, "suffix": "-", "icon": "person", "label": "s s TAKT 104 30",
            "unit": "87", "with": "example"},
    "p10": {"type": "icons", "items": [
        {"label": "-", "icon": "person", "with": 0},
        {"label": "-", "icon": "gear", "with": 1},
        {"label": "-", "icon": "clock", "with": 2},
        {"label": "-", "icon": "chartDown", "with": 3}],
        "then": {"type": "compare", "before": {"label": "-", "value": 160}, "after": {"label": "-", "value": 140},
                 "unit": "-", "note": "-", "with": "example"}},
    "p11": {"type": "bars", "label": "TAKT", "value": 30, "suffix": " s", "note": "-",
            "unit": "-", "with": "example", "items": [
        {"label": "-", "value": 27, "with": "example"},
        {"label": "-", "value": 42, "tone": "bad", "with": "example"}]},
    "p12": {"type": "icons", "items": [
        {"label": "-", "icon": "test", "with": 0},
        {"label": "-", "icon": "clipboard", "with": 1},
        {"label": "UPPH", "icon": "chartUp", "with": 2},
        {"label": "-", "icon": "person", "with": 3}]},
    "p13": {"type": "compare", "before": {"label": "-", "value": 103}, "after": {"label": "-", "value": 116},
            "unit": "120", "note": "-", "with": 2},
    "p14": {"type": "icons", "items": [
        {"label": "-", "icon": "clock", "tone": "good", "with": 0},
        {"label": "-", "icon": "person", "tone": "good", "with": 1},
        {"label": "ESD", "icon": "shield", "tone": "good", "with": 2},
        {"label": "-", "icon": "cross", "tone": "bad", "with": 3}]},
    "p15": {"type": "timeline", "items": [
        {"label": "-", "sub": "1 30", "icon": "clock", "with": 0},
        {"label": "ECRS", "sub": "31–60", "icon": "sequence", "with": 1},
        {"label": "SOP", "sub": "61–90", "icon": "chartUp", "with": 2}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "Station 4 runs 33 s against a 30-second TAKT; Station 1 runs 22 s. What should you try "
                    "first?",
        "options": ["Ask station 4's operator to work faster",
                    "Move a feasible task from station 4 to station 1, or improve its method, then pilot and "
                    "re-measure",
                    "Remove a quality check at station 4",
                    "Change the TAKT to 33 seconds"],
        "correct": 1,
        "explanation": "Balancing moves feasible work or improves the method. Pushing people, dropping checks or "
                       "redefining TAKT hides the problem instead of fixing it.",
        "q_script": "Kiểm tra nhanh, đây là tình huống. Trạm bốn chạy ba mươi ba giây so với TAKT ba mươi "
                    "giây. Trạm một chạy hai mươi hai. Bạn nên thử gì trước? Hãy nghĩ vài giây.",
        "a_script": "Tìm một việc khả thi để chuyển từ trạm bốn sang trạm một, hoặc cải tiến phương pháp. Rồi "
                    "chạy thử và đo lại. Ép người làm nhanh hay bỏ kiểm tra không phải là cân bằng.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "420 net minutes serve demand of 840 good units. What is the TAKT time?",
        "options": ["20 seconds per unit",
                    "30 seconds per unit",
                    "2 seconds per unit",
                    "60 seconds per unit"],
        "correct": 1,
        "explanation": "TAKT = net time ÷ demand = 420 × 60 ÷ 840 = 30 seconds per unit.",
        "q_script": "Thêm một câu. Chuyền của bạn có bốn trăm hai mươi phút ròng. Nhu cầu là tám trăm bốn "
                    "mươi sản phẩm đạt. Thời gian TAKT là bao nhiêu? Hãy suy nghĩ.",
        "a_script": "Là ba mươi giây mỗi sản phẩm. Đổi phút ra giây, rồi chia cho nhu cầu.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
