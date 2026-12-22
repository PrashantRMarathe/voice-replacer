"""zero_defects in Vietnamese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Vietnamese neural female voice (vi-VN-HoaiMyNeural).

  bash tools/build_hindi.sh zero_defects_vi --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "zd_vi"
NAME = "zero_defects_vi"
LANG = "vi"
VOICE = "vi-VN-HoaiMyNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Vietnamese script for the voice. Longest first.
SPOKEN = {
    "Zero Defects": "zia-rô đi-phéc",
    "Poka Yoke": "Pô-ca Dô-kê",
    "Crosby": "Cờ-rốt-bi",
    "Jidoka": "Dzi-đô-ca",
    "Andon": "An-đôn",
    "PFMEA": "pê ép em-mờ e a",
    "DPMO": "đê pê em-mờ ô",
    "Cpk": "xê pê ca",
    "PPM": "pê pê em-mờ",
    "FPY": "ép pê i-dài",
    "SOP": "ét ô pê",
    "SKU": "ét ca u",
    "Cp": "xê pê",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Một đầu nối, cắm lệch. Nó qua mọi lần kiểm tra bằng mắt. Rồi bốn trăm điện thoại bị trả "
    "về sửa lại. Nghe quen không? Trong bài này, bạn sẽ học Zero Defects. Bạn sẽ biết cách đo "
    "chất lượng trung thực, và làm cho lỗi như vậy không thể xảy ra. Cùng theo chân Priya, kỹ "
    "sư chuyền lắp ráp điện thoại di động, khi cô làm đúng điều đó."
)
OUTRO_SCRIPT = (
    "Vậy, có ba điều cần nhớ. Phòng ngừa lỗi, đừng chỉ kiểm tra để tìm lỗi. Đo trung thực, "
    "với định nghĩa rõ ràng. Và khi có sự cố, hãy sửa hệ thống, không phải con người. Đây là "
    "việc của bạn tuần này. Chọn một lỗi cứ lặp lại trên chuyền của bạn, và hỏi làm sao để nó "
    "không thể xảy ra. Bạn đã làm rất tốt khi hoàn thành bài này, và cả khóa học, từ A đến Z. "
    "Giờ hãy tạo một cải tiến trên chuyền của bạn."
)

# Each page: title, 2-5 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "Meaning & Philosophy",
        "points": [("Every defect is preventable", "coi mọi lỗi đều phòng được"),
                   ("Right the first time", "Bạn nhắm làm đúng"),
                   ("Design and control the process", "Bằng cách thiết kế và kiểm soát"),
                   ("A discipline, not a promise", "Đây là một kỷ luật")],
        "example": "Priya's line: a station now confirms the connector is seated before electrical test.",
        "example_cue": "Trên chuyền của Priya",
        "script": "Đây là ý chính. Zero Defects coi mọi lỗi đều phòng được, không phải chi phí bình thường "
                  "khi làm ăn. Bạn nhắm làm đúng từng sản phẩm ngay lần đầu. Bằng cách nào? Bằng cách thiết "
                  "kế và kiểm soát quy trình tốt. Đây là một kỷ luật, không phải lời hứa rằng không bao giờ "
                  "có sự cố. Trên chuyền của Priya, một trạm giờ xác nhận đầu nối đã cắm chắc trước khi "
                  "kiểm tra điện. Vậy ý tưởng này từ đâu ra?",
    },
    {
        "key": "p02", "num": 2, "title": "History & Business Value",
        "points": [("Crosby, 1960s: quality = meeting requirements", "Philip Crosby làm"),
                   ("Lean adds built-in quality & mistake-proofing", "Lean hiện đại thêm"),
                   ("Fix the system, not the person", "bạn sửa hệ thống"),
                   ("Leaders remove barriers; operators stop & react", "Lãnh đạo gỡ bỏ rào cản")],
        "example": "To win leaders' support, you need to show the money.",
        "example_cue": "Nhưng để được ủng hộ",
        "script": "Philip Crosby làm Zero Defects nổi tiếng vào những năm sáu mươi của thế kỷ hai mươi. "
                  "Định nghĩa của ông rất đơn giản. Chất lượng là đáp ứng yêu cầu đã xác định rõ. Lean hiện "
                  "đại thêm chất lượng tích hợp, công việc chuẩn và chống sai lỗi. Đây là thay đổi then "
                  "chốt. Khi có lỗi, bạn sửa hệ thống, không đổ lỗi cho người. Lãnh đạo gỡ bỏ rào cản, và "
                  "công nhân được tin để dừng và phản ứng. Nhưng để được ủng hộ, bạn cần cho thấy tiền.",
    },
    {
        "key": "p03", "num": 3, "title": "Cost of Poor Quality",
        "points": [("Internal failure: scrap, rework, retest", "Lỗi nội bộ gồm"),
                   ("External failure: warranty, returns", "Lỗi bên ngoài gồm"),
                   ("Hidden: delays, handling, lost capacity", "Rồi đến chi phí ẩn"),
                   ("Prevention costs far less", "Phòng ngừa tốn ít hơn nhiều")],
        "example": "Priya's line: 400 reworked phones = ₹32,000 of direct rework — before a single late "
                   "shipment.",
        "example_cue": "Tháng trước, chuyền của Priya",
        "script": "Chất lượng kém tốn hơn bạn nghĩ. Lỗi nội bộ gồm phế phẩm, sửa lại và kiểm tra lại. Lỗi "
                  "bên ngoài gồm khiếu nại bảo hành và hàng trả về. Rồi đến chi phí ẩn, như chậm trễ, xử lý "
                  "thêm và mất công suất. Tháng trước, chuyền của Priya sửa lại bốn trăm điện thoại. Đó là "
                  "ba mươi hai nghìn rupee chi phí sửa trực tiếp, chưa kể lô hàng trễ nào. Phòng ngừa tốn "
                  "ít hơn nhiều. Vậy làm sao đo chất lượng mất ở đâu?",
    },
    {
        "key": "p04", "num": 4, "title": "FTR, FPY & RTY",
        "points": [("First Time Right: no correction at all", "Đúng ngay lần đầu nghĩa là"),
                   ("First Pass Yield: pass a step first time", "Tỷ lệ đạt lần đầu là"),
                   ("Rolled Throughput Yield: multiply every step", "Hiệu suất thông suốt tích lũy nhân")],
        "example": "Three stages at 98% each give only about 94% together.",
        "example_cue": "Ba công đoạn, mỗi cái chín mươi tám",
        "script": "Hãy bắt đầu với ba chỉ số tỷ lệ đạt. Đúng ngay lần đầu nghĩa là đạt yêu cầu mà không cần "
                  "sửa gì. Tỷ lệ đạt lần đầu là phần sản phẩm qua một công đoạn ngay lần đầu. Hiệu suất "
                  "thông suốt tích lũy nhân tỷ lệ đạt của mọi công đoạn. Đây là cái bẫy. Ba công đoạn, mỗi "
                  "cái chín mươi tám phần trăm, nghe rất tốt. Gộp lại, chỉ còn khoảng chín mươi tư phần "
                  "trăm. Công đoạn nào trên chuyền bạn âm thầm kéo tổng xuống?",
    },
    {
        "key": "p05", "num": 5, "title": "PPM, DPMO & Targets",
        "points": [("PPM: defective units per million", "PPM đếm"),
                   ("DPMO: defects per million opportunities", "DPMO đếm"),
                   ("Report sample size and scope", "Luôn báo cỡ mẫu"),
                   ("Never compare PPM with DPMO", "Và đừng bao giờ so")],
        "example": "Priya found 25 bad phones in 50,000 = 500 PPM.",
        "example_cue": "Priya tìm thấy hai mươi lăm",
        "script": "Tỷ lệ lỗi cần mẫu số chính xác. PPM đếm số sản phẩm lỗi trên một triệu. DPMO đếm số lỗi "
                  "trên một triệu cơ hội. Nên bạn phải xác định cơ hội trên mỗi sản phẩm trước. Priya tìm "
                  "thấy hai mươi lăm điện thoại lỗi trong năm mươi nghìn. Đó là năm trăm PPM. Luôn báo cỡ "
                  "mẫu và phạm vi. Và đừng bao giờ so PPM với DPMO. Giờ, làm sao để lỗi không bị tạo ra?",
    },
    {
        "key": "p06", "num": 6, "title": "Quality at Source",
        "points": [("Every operation owns its output", "mỗi công đoạn chịu trách nhiệm"),
                   ("Next station = your customer", "Hãy coi trạm kế tiếp"),
                   ("Check inputs and setup, follow the SOP", "Kiểm tra đầu vào"),
                   ("Wrong? Stop, segregate, escalate", "Nếu thấy có gì sai")],
        "example": "Set-top box line: operators check the thermal pad and screw torque before a unit moves "
                   "on.",
        "example_cue": "Ở chuyền đầu thu truyền hình",
        "script": "Chất lượng tại nguồn nghĩa là mỗi công đoạn chịu trách nhiệm đầu ra của mình. Hãy coi "
                  "trạm kế tiếp là khách hàng. Kiểm tra đầu vào và cài đặt trước, rồi làm theo SOP hiện "
                  "hành. Nếu thấy có gì sai, hãy dừng, cách ly và báo lên. Đừng chuyển tiếp. Ở chuyền đầu "
                  "thu truyền hình bên cạnh, công nhân kiểm tra miếng dẫn nhiệt và lực siết vít trước khi "
                  "chuyển đi. Kiểm tra sau không cứu được quy trình bất ổn. Nhưng nếu người vẫn sơ suất?",
    },
    {
        "key": "p07", "num": 7, "title": "Poka Yoke",
        "points": [("Poka Yoke = mistake-proofing", "Nó nghĩa là chống sai lỗi"),
                   ("Make errors impossible, or catch them", "Hình dạng, khóa liên động và cảm biến"),
                   ("Prevention beats a warning label", "Phòng ngừa tốt hơn nhãn cảnh báo"),
                   ("Challenge with good & bad samples", "Thử mỗi thiết bị")],
        "example": "Priya's battery-connector fixture only fits one way; the phone can't move on until the "
                   "check is recorded.",
        "example_cue": "Priya thêm đồ gá",
        "script": "Đó là lúc Poka Yoke vào cuộc. Nó nghĩa là chống sai lỗi. Hình dạng, khóa liên động và "
                  "cảm biến hoặc làm lỗi không thể xảy ra, hoặc bắt lỗi ngay lập tức. Phòng ngừa tốt hơn "
                  "nhãn cảnh báo, vì cảnh báo dựa vào trí nhớ. Priya thêm đồ gá đầu nối pin chỉ lắp được "
                  "một chiều. Điện thoại không đi tiếp được cho đến khi kết quả kiểm tra được ghi. Thử mỗi "
                  "thiết bị bằng mẫu tốt và mẫu lỗi, mỗi ca. Vậy khi vẫn có sự cố thì sao?",
    },
    {
        "key": "p08", "num": 8, "title": "Jidoka, Andon & Response",
        "points": [("Jidoka: the process stops itself", "Jidoka nghĩa là"),
                   ("Andon makes the problem visible", "Tín hiệu Andon"),
                   ("Clear stop criteria, a named owner", "Bạn cần tiêu chí dừng rõ ràng"),
                   ("Restart only when the cause is controlled", "bạn chỉ chạy lại khi")],
        "example": "An audio tester flags repeated channel imbalance: the line stops and suspect units are "
                   "held.",
        "example_cue": "Hãy hình dung máy kiểm tra âm thanh",
        "script": "Jidoka nghĩa là quy trình tự phát hiện bất thường và tự dừng. Tín hiệu Andon làm vấn đề "
                  "hiện rõ, để đúng người phản ứng nhanh. Bạn cần tiêu chí dừng rõ ràng, và một người phụ "
                  "trách cho mỗi lần gọi Andon. Hãy hình dung máy kiểm tra âm thanh liên tục báo lệch kênh. "
                  "Chuyền dừng, và sản phẩm nghi ngờ bị giữ lại. Đồ gá được kiểm tra, và bạn chỉ chạy lại "
                  "khi nguyên nhân đã được kiểm soát. Dừng không phải thất bại. Giấu vấn đề mới là thất "
                  "bại.",
    },
    {
        "key": "p09", "num": 9, "title": "Standard Work & Audits",
        "points": [("Standard work: best, safest method", "Bằng công việc chuẩn"),
                   ("Verify the first unit after changeover", "xác nhận sản phẩm đầu tiên"),
                   ("Layered audits confirm controls", "Rồi đánh giá quy trình nhiều cấp"),
                   ("Audit controls, not paperwork", "Hãy đánh giá kiểm soát")],
        "example": "Firmware release needs the approved image, a recipe match and a checksum.",
        "example_cue": "Ở trạm nạp phần mềm",
        "script": "Giờ, làm sao giữ kết quả tốt ổn định? Bằng công việc chuẩn. Đó là cách tốt và an toàn "
                  "nhất hiện nay, gồm kiểm tra, thông số và truy xuất. Để nó hiện rõ, và xác nhận sản phẩm "
                  "đầu tiên sau mỗi lần chuyển đổi. Rồi đánh giá quy trình nhiều cấp xác nhận kiểm soát "
                  "quan trọng vẫn chạy. Hãy đánh giá kiểm soát, không phải giấy tờ. Ở trạm nạp phần mềm, "
                  "muốn xuất cần bản đã duyệt, đúng công thức và đúng tổng kiểm tra. Nhưng bản thân quy "
                  "trình ổn định đến đâu?",
    },
    {
        "key": "p10", "num": 10, "title": "SPC & Process Capability",
        "points": [("SPC: normal variation vs real signals", "Nó tách dao động bình thường"),
                   ("Cp: spread vs specification", "Cp so"),
                   ("Cpk: also checks centering", "Cpk còn kiểm tra"),
                   ("Only with a stable process & calibrated gauge", "Cả hai chỉ có nghĩa")],
        "example": "Screw torque on Priya's line: tight, centered variation gives Cpk ≈ 1.33. That's "
                   "capable.",
        "example_cue": "Lấy lực siết vít",
        "script": "Kiểm soát quy trình bằng thống kê trả lời câu đó. Nó tách dao động bình thường khỏi tín "
                  "hiệu thật cần hành động. Cp so độ phân tán của quy trình với dung sai. Cpk còn kiểm tra "
                  "quy trình có nằm giữa không. Cả hai chỉ có nghĩa khi quy trình ổn định và dụng cụ đo đã "
                  "hiệu chuẩn. Lấy lực siết vít trên chuyền của Priya. Với dao động hẹp và nằm giữa, Cpk ra "
                  "khoảng một phẩy ba ba. Vậy là đủ năng lực. Nhưng làm sao thấy trước rủi ro?",
    },
    {
        "key": "p11", "num": 11, "title": "PFMEA & Control Plans",
        "points": [("PFMEA: how each step can fail, and why", "Nó hỏi mỗi công đoạn"),
                   ("Control Plan turns it into real checks", "Rồi Kế hoạch kiểm soát"),
                   ("Method · frequency · owner · reaction", "Mỗi kiểm tra có phương pháp"),
                   ("Update both after real failures", "Hãy cập nhật cả hai")],
        "example": "Missing insulation pad can cause a short → presence interlock + stop-and-hold rule.",
        "example_cue": "Ở thiết bị âm thanh",
        "script": "Bạn dùng FMEA quy trình. Nó hỏi mỗi công đoạn hỏng thế nào, vì sao, và gì ngăn hay phát "
                  "hiện nó. Rồi Kế hoạch kiểm soát biến nó thành kiểm tra thực. Mỗi kiểm tra có phương "
                  "pháp, tần suất, người phụ trách và cách phản ứng. Ở thiết bị âm thanh, thiếu miếng cách "
                  "điện có thể gây chập. Nên FMEA dẫn đến khóa liên động phát hiện có mặt, và quy tắc dừng "
                  "và giữ rõ ràng. Hãy cập nhật cả hai mỗi khi sự cố thật dạy bạn điều gì.",
    },
    {
        "key": "p12", "num": 12, "title": "Root Cause Analysis",
        "points": [("Define the problem precisely", "bắt đầu bằng việc xác định"),
                   ("Contain suspect stock first", "cách ly hàng nghi ngờ"),
                   ("Facts, five whys, controlled tests", "Rồi dùng dữ kiện"),
                   ("Why did it happen? Why wasn't it stopped?", "Cách sửa của bạn phải trả lời")],
        "example": "Priya's team traced their charging failures to loose connector seating.",
        "example_cue": "Nhóm của Priya lần ra",
        "script": "Và sự cố sẽ dạy bạn, nếu bạn đào đúng cách. Phân tích nguyên nhân gốc bắt đầu bằng việc "
                  "xác định vấn đề chính xác. Trước hết, cách ly hàng nghi ngờ. Rồi dùng dữ kiện, năm câu "
                  "hỏi tại sao và thử nghiệm có kiểm soát, không dựa vào giả định. Cách sửa của bạn phải "
                  "trả lời hai câu hỏi. Vì sao lỗi xảy ra? Và vì sao kiểm soát của ta không chặn được? Nhóm "
                  "của Priya lần ra lỗi sạc là do đầu nối cắm lỏng. Xem họ làm gì tiếp.",
    },
    {
        "key": "p13", "num": 13, "title": "Case Study: Mobile Phone",
        "points": [("1,200 of 40,000 failed: 3%", "Một nghìn hai trăm trên bốn mươi"),
                   ("Data split by lot, fixture, station, shift", "Nhóm chia dữ liệu"),
                   ("Keyed fixture + automatic seating check", "Nên họ thử"),
                   ("FMEA and SOP updated", "Họ cập nhật FMEA")],
        "example": "Failures fell to 0.5% — an 83% reduction.",
        "example_cue": "Tỷ lệ hỏng giảm còn nửa",
        "script": "Đây là trường hợp của Priya. Một nghìn hai trăm trên bốn mươi nghìn điện thoại hỏng ở "
                  "lần thử sạc đầu. Đó là tỷ lệ hỏng ba phần trăm. Nhóm chia dữ liệu theo lô đầu nối, đồ "
                  "gá, trạm và ca. Quy luật chỉ về đồ gá. Nên họ thử đồ gá có khóa định hướng, kèm kiểm tra "
                  "cắm tự động. Tỷ lệ hỏng giảm còn nửa phần trăm. Tức là giảm tám mươi ba phần trăm. Điều "
                  "gì giữ được kết quả? Họ cập nhật FMEA và SOP.",
    },
    {
        "key": "p14", "num": 14, "title": "Set-Top Box & Audio",
        "points": [("Same thinking, tailored controls", "Bạn chỉ cần điều chỉnh kiểm soát"),
                   ("Set-top box: firmware matched to SKU", "Nên hãy khớp phần mềm"),
                   ("Audio: keyed connectors, golden units", "Đầu nối có khóa và kiểm tra bằng mẫu chuẩn"),
                   ("Packing: serial matched to carton", "Ở khâu đóng gói")],
        "example": "Set-top box: firmware, power, labels. Audio: polarity, sealing, channel balance.",
        "example_cue": "Lỗi đầu thu truyền hình thường",
        "script": "Cùng cách nghĩ này dùng được cho mọi dòng sản phẩm. Bạn chỉ cần điều chỉnh kiểm soát. "
                  "Lỗi đầu thu truyền hình thường liên quan phần mềm, nguồn điện và nhãn. Nên hãy khớp phần "
                  "mềm với SKU, và chặn nạp sai. Thiết bị âm thanh hỏng ở cực tính loa, độ kín và cân bằng "
                  "kênh. Đầu nối có khóa và kiểm tra bằng mẫu chuẩn xử lý được các lỗi đó. Ở khâu đóng gói, "
                  "hệ thống khớp từng số sê-ri với thùng của nó. Bạn sẽ bảo vệ gì trước tiên trên chuyền "
                  "của mình?",
    },
    {
        "key": "p15", "num": 15, "title": "KPIs & 90-Day Roadmap",
        "points": [("Lagging: FPY, PPM, cost of poor quality", "Theo dõi kết quả trễ"),
                   ("Leading: challenge tests, audit scores", "Cũng theo dõi kiểm soát dẫn trước"),
                   ("Days 1–30: baseline and contain", "Trong ba mươi ngày đầu"),
                   ("Days 31–60: root causes, pilot Poka Yoke", "Trong ba mươi ngày tiếp"),
                   ("Days 61–90: verify gains, deploy everywhere", "Trong ba mươi ngày cuối")],
        "example": "Last 30 days: verify the gains and deploy them on every line.",
        "example_cue": "Trong ba mươi ngày cuối",
        "script": "Cuối cùng, hãy đưa nó vào quản lý hằng ngày. Theo dõi kết quả trễ, như FPY, PPM và chi "
                  "phí chất lượng kém. Cũng theo dõi kiểm soát dẫn trước, như thử khóa liên động và điểm "
                  "đánh giá. Đây là kế hoạch chín mươi ngày đơn giản. Trong ba mươi ngày đầu, đo hiện trạng "
                  "và cách ly. Trong ba mươi ngày tiếp, tìm nguyên nhân gốc và thử Poka Yoke. Trong ba mươi "
                  "ngày cuối, xác nhận kết quả và triển khai trên mọi chuyền.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Every defect preventable", "icon": "shield", "with": 0},
        {"label": "Right the first time", "icon": "check", "tone": "good", "with": 1},
        {"label": "Design the process", "icon": "gear", "with": 2},
        {"label": "A discipline", "icon": "clipboard", "with": 3}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Connector seated?", "icon": "sensor", "with": "example"},
            {"label": "Then electrical test", "icon": "test", "tone": "good", "with": "example"}]}},
    "p02": {"type": "timeline", "items": [
        {"label": "Quality = meeting requirements", "sub": "Crosby, 1960s", "icon": "clipboard", "with": 0},
        {"label": "Built-in quality, mistake-proofing", "sub": "Modern Lean", "icon": "key", "with": 1},
        {"label": "Fix the system, not the person", "sub": "Today", "icon": "gear", "with": 2}]},
    "p03": {"type": "icons", "items": [
        {"label": "Internal", "sub": "Scrap, rework, retest", "icon": "trash", "tone": "bad", "with": 0},
        {"label": "External", "sub": "Warranty, returns", "icon": "box", "tone": "bad", "with": 1},
        {"label": "Hidden", "sub": "Delays, handling, capacity", "icon": "clock", "tone": "bad", "with": 2}],
        "then": {"type": "stat", "value": 32000, "prefix": "₹", "icon": "wrench", "label": "of direct rework",
                 "unit": "400 phones reworked in one month", "with": "example"}},
    "p04": {"type": "icons", "items": [
        {"label": "First Time Right", "sub": "No correction at all", "icon": "check", "with": 0},
        {"label": "First Pass Yield", "sub": "Pass a step first time", "icon": "test", "with": 1},
        {"label": "Rolled Throughput Yield", "sub": "Multiply every step", "icon": "sequence", "with": 2}],
        "then": {"type": "bars", "label": "", "note": "98% × 98% × 98% ≈ 94%", "suffix": "%", "with": "example", "items": [
            {"label": "Stage 1", "value": 98, "with": "example"},
            {"label": "Stage 2", "value": 98, "with": "example"},
            {"label": "Stage 3", "value": 98, "with": "example"},
            {"label": "Together", "value": 94, "tone": "bad", "with": "example"}]}},
    "p05": {"type": "versus", "items": [
        {"label": "PPM", "sub": "Defective units per million", "icon": "count", "with": 0},
        {"label": "DPMO", "sub": "Defects per million opportunities", "icon": "search", "with": 1}],
        "then": {"type": "stat", "value": 500, "suffix": " PPM", "icon": "count", "label": "25 bad phones in 50,000",
                 "unit": "Always report sample size and scope", "with": "example"}},
    "p06": {"type": "flow", "items": [
        {"label": "Own your output", "icon": "hand", "with": 0},
        {"label": "Next station = customer", "icon": "person", "with": 1},
        {"label": "Inputs, setup, SOP", "icon": "clipboard", "with": 2},
        {"label": "Stop, segregate, escalate", "icon": "warning", "tone": "bad", "with": 3}]},
    "p07": {"type": "ladder", "top": "STRONGEST", "bottom": "WEAKEST", "items": [
        {"label": "Make it impossible", "icon": "key", "with": 1},
        {"label": "Catch it instantly", "icon": "sensor", "with": 1},
        {"label": "Warning label", "icon": "warning", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Fixture fits one way", "icon": "shape", "with": "example"},
            {"label": "Check recorded", "icon": "clipboard", "with": "example"},
            {"label": "Only then the phone moves on", "icon": "check", "tone": "good", "with": "example"}]}},
    "p08": {"type": "flow", "items": [
        {"label": "Abnormality detected", "sub": "Jidoka", "icon": "sensor", "with": 0},
        {"label": "Andon: make it visible", "icon": "warning", "with": 1},
        {"label": "Stop, hold suspects", "icon": "lock", "tone": "bad", "with": "example"},
        {"label": "Restart when controlled", "icon": "check", "tone": "good", "with": 3}]},
    "p09": {"type": "doc", "items": [
        {"label": "Standard work · Firmware station", "icon": "label", "with": 0},
        {"label": "First unit verified after changeover", "icon": "check", "with": 1},
        {"label": "Approved image + recipe match", "icon": "chip", "with": "example"},
        {"label": "Checksum before release", "icon": "lock", "with": "example"},
        {"label": "Layered audit: controls, not paperwork", "icon": "search", "with": 3}]},
    "p10": {"type": "icons", "items": [
        {"label": "Noise vs real signal", "icon": "wave", "with": 0},
        {"label": "Cp: spread vs spec", "icon": "scale", "with": 1},
        {"label": "Cpk: centered too", "icon": "pin", "with": 2},
        {"label": "Stable process, calibrated gauge", "icon": "gear", "with": 3}],
        "then": {"type": "stat", "value": 1.33, "decimals": 2, "icon": "screw", "label": "Cpk on screw torque",
                 "unit": "Tight, centered variation: capable", "with": "example"}},
    "p11": {"type": "flow", "items": [
        {"label": "PFMEA: how it can fail", "icon": "search", "with": 0},
        {"label": "Control Plan: real checks", "icon": "clipboard", "with": 1},
        {"label": "Method · frequency · owner · reaction", "icon": "person", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Missing insulation pad", "sub": "Can cause a short", "icon": "warning", "tone": "bad", "with": "example"},
            {"label": "Presence interlock", "icon": "sensor", "with": "example"},
            {"label": "Stop-and-hold rule", "icon": "lock", "tone": "good", "with": "example"}]}},
    "p12": {"type": "flow", "items": [
        {"label": "Define precisely", "icon": "clipboard", "with": 0},
        {"label": "Contain suspect stock", "icon": "lock", "with": 1},
        {"label": "Facts, five whys, tests", "icon": "test", "with": 2},
        {"label": "Why made? Why not stopped?", "icon": "search", "tone": "good", "with": 3}]},
    "p13": {"type": "stat", "value": 3, "suffix": "%", "icon": "power", "label": "failed the first charging test",
            "unit": "1,200 of 40,000 phones", "with": 0,
            "then": {"type": "compare", "before": {"label": "Before", "value": 3}, "after": {"label": "After", "value": 0.5},
                     "decimals": 1, "suffix": "%", "unit": "phones failing the first charging test",
                     "note": "An 83% reduction", "with": "example"}},
    "p14": {"type": "icons", "items": [
        {"label": "Set-top box", "sub": "Firmware matched to SKU", "icon": "chip", "with": 1},
        {"label": "Audio", "sub": "Keyed connectors, golden units", "icon": "wave", "with": 2},
        {"label": "Packing", "sub": "Serial matched to carton", "icon": "barcode", "with": 3}]},
    "p15": {"type": "timeline", "items": [
        {"label": "Baseline and contain", "sub": "Days 1–30", "icon": "lock", "with": 2},
        {"label": "Root causes, pilot Poka Yoke", "sub": "31–60", "icon": "search", "with": 3},
        {"label": "Verify gains, deploy everywhere", "sub": "61–90", "icon": "chartUp", "with": 4}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "970 of 1,000 units pass the first test with no rework. What is the First Pass Yield?",
        "options": ["3%", "97%", "9.7 per unit"],
        "correct": 1,
        "explanation": "FPY = first-pass accepted ÷ total = 970 ÷ 1,000 = 97%. It counts only the units that "
                       "passed the first time, with no rework.",
        "q_script": "Kiểm tra nhanh. Chín trăm bảy mươi trên một nghìn sản phẩm qua lần thử đầu, không sửa "
                    "lại. Tỷ lệ đạt lần đầu là bao nhiêu? Hãy nghĩ vài giây.",
        "a_script": "Là chín mươi bảy phần trăm. Tỷ lệ đạt lần đầu chỉ tính sản phẩm đạt ngay lần đầu, chia "
                    "cho tổng số.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "An audio line finds reversed speaker polarity on 30 units this shift. What should the "
                    "team do FIRST?",
        "options": ["Retrain the operator and carry on", "Stop, contain suspect units, then find the root cause",
                    "Add a warning label to the speaker", "Increase final inspection"],
        "correct": 1,
        "explanation": "Contain first: stop and hold suspect units back to the last good point. Then find the "
                       "root cause and prevent it, e.g. with a keyed polarity connector. Blame, labels and extra "
                       "inspection don't stop it recurring.",
        "q_script": "Thêm một câu, lần này là tình huống. Một chuyền âm thanh phát hiện ba mươi sản phẩm bị "
                    "ngược cực loa trong ca này. Nhóm nên làm gì trước? Hãy suy nghĩ.",
        "a_script": "Trước hết, dừng và cách ly sản phẩm nghi ngờ. Rồi tìm nguyên nhân gốc và ngăn nó, ví dụ "
                    "bằng đầu nối cực tính có khóa. Đổ lỗi, dán nhãn hay kiểm tra thêm sẽ không ngăn nó quay "
                    "lại.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
