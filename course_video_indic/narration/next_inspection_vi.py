"""next_inspection in Vietnamese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Vietnamese neural female voice (vi-VN-HoaiMyNeural).

  bash tools/build_hindi.sh next_inspection_vi --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "ni_vi"
NAME = "next_inspection_vi"
LANG = "vi"
VOICE = "vi-VN-HoaiMyNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Vietnamese script for the voice. Longest first.
SPOKEN = {
    "One Point Lesson": "oan poi lét-xần",
    "Next Inspection": "nếch in-xpéc-sần",
    "Poka Yoke": "Pô-ca Dô-kê",
    "Pareto": "Pa-rê-tô",
    "Jidoka": "Dzi-đô-ca",
    "Andon": "An-đôn",
    "FMEA": "ép em-mờ e a",
    "CTQ": "xê tê quy",
    "SOP": "ét ô pê",
    "SMT": "ét em-mờ tê",
    "PCB": "pê xê bê",
    "MSA": "em-mờ ét a",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Một đầu nối bị lỏng ở trạm số ba. Không ai để ý. Nó đi qua thêm bốn trạm, kiểm tra cuối "
    "và đóng gói. Rồi khách hàng mở hộp. Nghe quen không? Trong bài này, bạn sẽ học Next "
    "Inspection. Bạn sẽ thấy mỗi công đoạn bảo vệ công đoạn sau ra sao, và bắt lỗi ngay nơi "
    "nó phát sinh. Cùng theo chân Anita, kỹ sư chất lượng trên chuyền camera an ninh, khi cô "
    "làm đúng điều đó."
)
OUTRO_SCRIPT = (
    "Vậy, có ba điều cần nhớ. Không tạo, không chuyển, và không nhận lỗi. Kiểm tra điểm trọng "
    "yếu ở nơi sớm nhất có thể, và phản ứng nhanh. Và tiếp tục đưa kiểm soát lên công đoạn "
    "trước, hướng tới phòng ngừa. Việc của bạn tuần này. Chọn một lần bàn giao trên chuyền, "
    "và ghi lại công đoạn sau cần gì từ nó. Làm tốt lắm khi hoàn thành bài này. Tiếp theo, "
    "bạn sẽ học One Point Lesson."
)

# One story thread: Anita's security-camera line. Assembly -> firmware -> test ->
# packing. Loose connectors and wrong labels were escaping downstream.
# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Next Inspection Is",
        "points": [("Each process protects the next one", "mỗi công đoạn bảo vệ"),
                   ("Confirm critical points before hand-off", "Trước khi bạn chuyển việc"),
                   ("Không tạo ra lỗi", "Không tạo ra lỗi"),
                   ("Don't pass a defect", "Không chuyển lỗi đi"),
                   ("Don't accept a defect", "Không nhận lỗi")],
        "example": "Anita's housing station now checks the connector lock first.",
        "example_cue": "Trên chuyền của Anita",
        "script": "Đây là ý chính. Next Inspection nghĩa là mỗi công đoạn bảo vệ công đoạn sau. Trước khi "
                  "bạn chuyển việc đi, hãy xác nhận các điểm trọng yếu. Và trạm nhận không lặng lẽ chấp "
                  "nhận lỗi. Trạm trả lỗi về ngay. Ba quy tắc tóm gọn. Không tạo ra lỗi. Không chuyển lỗi "
                  "đi. Không nhận lỗi. Trên chuyền của Anita, trạm lắp vỏ giờ kiểm tra khóa đầu nối trước "
                  "tiên. Vậy vì sao điều này quan trọng vậy?",
    },
    {
        "key": "p02", "num": 2, "title": "Why Catch It Early",
        "points": [("Defects cost more at every step", "Lỗi càng đi xa"),
                   ("Early detection = fast feedback", "Phát hiện sớm còn"),
                   ("More inspection ≠ quality", "Kiểm tra nhiều hơn")],
        "example": "Loose connector: seconds to fix at assembly → open, repair, retest after test → a return "
                   "at the customer.",
        "example_cue": "Ở khâu lắp ráp",
        "script": "Lỗi càng đi xa, càng tốn kém hơn ở mỗi bước. Ở khâu lắp ráp, đầu nối lỏng sửa mất vài "
                  "giây. Sau kiểm tra, bạn phải mở vỏ, sửa và kiểm tra lại. Đến tay khách hàng, đó là hàng "
                  "trả về, và mất uy tín. Phát hiện sớm còn cho phản hồi nhanh. Nguyên nhân còn mới, nên dễ "
                  "tìm. Nhưng có một lưu ý. Kiểm tra nhiều hơn không tạo ra chất lượng. Vậy nên kiểm tra ở "
                  "đâu?",
    },
    {
        "key": "p03", "num": 3, "title": "Three Levels of Inspection",
        "points": [("Source: check the condition first", "Kiểm tra tại nguồn"),
                   ("Self: check your own output", "Tự kiểm tra là"),
                   ("Next process: check before accepting", "Kiểm tra công đoạn sau là")],
        "example": "Anita's line: a sensor checks orientation, the assembler confirms the lock, the tester "
                   "confirms the model.",
        "example_cue": "Trên chuyền của Anita",
        "script": "Có ba cấp độ. Kiểm tra tại nguồn xét điều kiện có thể gây lỗi, trước khi lỗi xảy ra. Tự "
                  "kiểm tra là bạn kiểm tra sản phẩm của mình, ngay nơi làm ra. Kiểm tra công đoạn sau là "
                  "trạm nhận kiểm tra trước khi chấp nhận. Trên chuyền của Anita, cảm biến kiểm tra hướng "
                  "lắp. Người lắp ráp xác nhận khóa. Và người kiểm tra xác nhận mã hàng. Cấp nào mạnh nhất? "
                  "Cấp gần nguồn nhất.",
    },
    {
        "key": "p04", "num": 4, "title": "The Next Process Is My Customer",
        "points": [("The next process is your customer", "Công đoạn sau là khách hàng của bạn"),
                   ("Right product, quantity, quality, label, timing", "Họ cần đúng sản phẩm"),
                   ("Never knowingly pass an abnormal unit", "Đừng bao giờ cố ý chuyển"),
                   ("Raise it through Andon", "Hãy báo qua Andon")],
        "example": "Anita's assemblers asked the firmware team: what do you need from us?",
        "example_cue": "Đội lắp ráp của Anita",
        "script": "Hãy xem mỗi lần bàn giao như một lần bán hàng. Công đoạn sau là khách hàng của bạn. Họ "
                  "cần đúng sản phẩm, đúng số lượng và chất lượng, đúng nhãn và đúng lúc. Vậy hãy làm theo "
                  "SOP, và xác nhận các điểm trọng yếu. Đừng bao giờ cố ý chuyển đi hàng bất thường. Hãy "
                  "báo qua Andon. Đội lắp ráp của Anita đã hỏi nhóm phần mềm, các bạn cần gì từ chúng tôi? "
                  "Bạn đã từng hỏi công đoạn sau câu đó chưa?",
    },
    {
        "key": "p05", "num": 5, "title": "Leaders Make It Real",
        "points": [("Leaders back anyone who stops for quality", "Lãnh đạo phải ủng hộ"),
                   ("Respond quickly when called", "Họ phải phản hồi"),
                   ("Record defects to learn, never to blame", "Và lỗi phải được ghi lại")],
        "example": "An operator stopped Anita's line for a cracked lens — her manager thanked her in front "
                   "of the team.",
        "example_cue": "Khi một công nhân dừng",
        "script": "Đây là điều quyết định Next Inspection thành hay bại. Người lãnh đạo của bạn. Nếu mọi "
                  "người bị ép chạy tiếp dù có sự cố, kiểm tra chỉ còn là đánh dấu cho có. Lãnh đạo phải "
                  "ủng hộ bất kỳ ai dừng lại vì chất lượng. Họ phải phản hồi nhanh khi được gọi. Và lỗi "
                  "phải được ghi lại để học hỏi, không bao giờ để đổ lỗi. Khi một công nhân dừng chuyền của "
                  "Anita vì ống kính nứt, quản lý đã cảm ơn chị ấy trước cả nhóm. Chuyền của bạn thì sao?",
    },
    {
        "key": "p06", "num": 6, "title": "Choosing What to Inspect",
        "points": [("Choose checks by risk", "Vậy hãy chọn theo rủi ro"),
                   ("Customer CTQ: function, safety, fit", "Bắt đầu với điều khách hàng"),
                   ("FMEA and repeat escapes", "Rồi xem FMEA"),
                   ("Where can a wrong part or label slip in?", "Hỏi xem linh kiện")],
        "example": "Anita chose four: connector lock, firmware version, housing seal and label.",
        "example_cue": "Anita chọn bốn",
        "script": "Bạn không thể kiểm tra mọi thứ kỹ như nhau. Vậy hãy chọn theo rủi ro. Bắt đầu với điều "
                  "khách hàng cảm nhận, như chức năng, an toàn và độ khớp. Đó là các điểm CTQ. Rồi xem FMEA "
                  "của bạn, và các lỗi cứ lọt ra ngoài. Hỏi xem linh kiện, thông số hay nhãn sai có thể lọt "
                  "vào ở đâu. Anita chọn bốn điểm, khóa đầu nối, phiên bản phần mềm, gioăng vỏ và nhãn. Với "
                  "rủi ro cao, ưu tiên phòng ngừa hơn kiểm tra bằng mắt. Vậy làm sao xây cổng kiểm tra tốt?",
    },
    {
        "key": "p07", "num": 7, "title": "Designing an Inspection Gate",
        "points": [("Define good and bad, with samples", "Trước hết, xác định"),
                   ("Choose the method", "Rồi chọn phương pháp"),
                   ("Set how often you check", "Đặt tần suất kiểm tra"),
                   ("Decide the reaction in advance", "Và quyết định cách phản ứng")],
        "example": "Anita's seal gate: boundary samples on the bench and a red bin for rejects.",
        "example_cue": "Cổng kiểm gioăng của Anita",
        "script": "Cổng kiểm tra tốt phải nhanh, rõ ràng và khó bỏ qua. Trước hết, xác định thế nào là tốt "
                  "và xấu, có mẫu giới hạn nếu được. Rồi chọn phương pháp, dưỡng đo, cảm biến, quét mã hoặc "
                  "kiểm tra bằng mắt. Đặt tần suất kiểm tra. Và quyết định cách phản ứng trước khi lỗi xuất "
                  "hiện. Cổng kiểm gioăng của Anita có mẫu trên bàn, và một thùng đỏ cho hàng loại. Vậy khi "
                  "cổng phát hiện vấn đề thì sao?",
    },
    {
        "key": "p08", "num": 8, "title": "The Reaction Plan",
        "points": [("Stop or signal with Andon", "Dừng hoặc báo bằng Andon"),
                   ("Identify defect, model, serial", "Xác định lỗi"),
                   ("Contain back to the last good unit", "Cô lập mọi sản phẩm"),
                   ("Correct, verify, prevent", "Sửa quy trình")],
        "example": "Wrong firmware at test: every unit since the last good check was held.",
        "example_cue": "Khi khâu kiểm tra của Anita",
        "script": "Bạn phản ứng nhanh và theo thứ tự. Dừng hoặc báo bằng Andon. Xác định lỗi, mã hàng và số "
                  "sê-ri. Cô lập mọi sản phẩm, về tới sản phẩm tốt gần nhất. Sửa quy trình, và xác nhận sản "
                  "phẩm tốt đầu tiên trước khi chạy lại. Rồi tìm nguyên nhân gốc, và ngăn nó quay lại. Khi "
                  "khâu kiểm tra của Anita thấy sai phần mềm, mọi sản phẩm từ lần kiểm tốt gần nhất đều bị "
                  "giữ lại. Kế hoạch mơ hồ là chậm trễ và hàng lẫn lộn.",
    },
    {
        "key": "p09", "num": 9, "title": "Lean Tools That Help",
        "points": [("Poka Yoke stops the wrong part or step", "Poka Yoke ngăn"),
                   ("Jidoka and Andon stop and call help", "Jidoka và Andon"),
                   ("Standard work makes good and bad obvious", "Công việc chuẩn và tiêu chuẩn"),
                   ("FMEA defines risks, audits check controls", "FMEA của bạn xác định")],
        "example": "Anita swapped a visual label check for a scan match — now the wrong label can't print.",
        "example_cue": "Anita đã thay kiểm tra",
        "script": "Next Inspection hiệu quả nhất khi đi cùng các công cụ Lean khác. Poka Yoke ngăn linh "
                  "kiện hay bước sai xảy ra ngay từ đầu. Jidoka và Andon dừng chuyền và gọi hỗ trợ. Công "
                  "việc chuẩn và tiêu chuẩn trực quan làm rõ tốt và xấu. FMEA của bạn xác định rủi ro, và "
                  "đánh giá xác nhận biện pháp kiểm soát thật sự được dùng. Anita đã thay kiểm tra nhãn "
                  "bằng mắt bằng quét mã đối chiếu. Giờ nhãn sai không thể in ra. Còn chỗ nào dùng được "
                  "nữa?",
    },
    {
        "key": "p10", "num": 10, "title": "Electronics Examples",
        "points": [("SMT: optical inspection, verified feeders", "Ở SMT"),
                   ("Assembly: barcode for the PCB, screw counter", "Ở khâu lắp ráp"),
                   ("Firmware: version interlock", "Ở khâu nạp phần mềm"),
                   ("Packing: weight check and scans", "Ở khâu đóng gói")],
        "example": "Each check sits right after the step it protects. Final inspection is the last safety "
                   "net.",
        "example_cue": "Mỗi điểm kiểm tra nằm ngay sau",
        "script": "Cùng đi dọc chuyền. Ở SMT, kiểm tra quang học tự động soát bo mạch, và bộ cấp linh kiện "
                  "được xác minh. Ở khâu lắp ráp, mã vạch xác nhận đúng PCB, và bộ đếm xác nhận đủ từng con "
                  "vít. Ở khâu nạp phần mềm, khóa liên động kiểm tra phiên bản trước khi xuất. Ở khâu đóng "
                  "gói, cân và quét mã bắt phụ kiện bị thiếu. Hãy để ý quy luật. Mỗi điểm kiểm tra nằm ngay "
                  "sau bước nó bảo vệ. Còn kiểm tra cuối? Đó là lưới an toàn cuối cùng, không phải hệ thống "
                  "chất lượng.",
    },
    {
        "key": "p11", "num": 11, "title": "Quality at the Source",
        "points": [("Upstream builds to standard", "Công đoạn trước làm đúng"),
                   ("Downstream accepts only good output", "Công đoạn sau chỉ nhận"),
                   ("Problems go back to the station that made them", "Mọi vấn đề được trả thẳng"),
                   ("Beware the inspection trap", "hãy cẩn thận với bẫy kiểm tra")],
        "example": "Anita's line once had an inspector after every station. She moved three into prevention "
                   "projects.",
        "example_cue": "Chuyền của Anita từng",
        "script": "Next Inspection hỗ trợ chất lượng tại nguồn. Công đoạn trước làm đúng tiêu chuẩn. Công "
                  "đoạn sau chỉ nhận hàng tốt. Mọi vấn đề được trả thẳng về trạm đã gây ra, và nguyên nhân "
                  "được khắc phục. Giờ, hãy cẩn thận với bẫy kiểm tra. Thêm người kiểm tra sau mỗi trạm rất "
                  "tốn kém, và che giấu quy trình yếu. Chuyền của Anita từng làm vậy. Cô đã chuyển ba người "
                  "kiểm tra sang dự án phòng ngừa. Bạn có tin được các điểm kiểm tra còn lại không?",
    },
    {
        "key": "p12", "num": 12, "title": "Can You Trust the Check?",
        "points": [("False accepts let defects escape", "Chấp nhận nhầm"),
                   ("False rejects invite bypassing", "Loại bỏ nhầm"),
                   ("Clear definitions, photos, boundary samples", "Vậy hãy định nghĩa lỗi"),
                   ("Train the checkers", "Đào tạo người kiểm tra"),
                   ("Calibrate gauges, run MSA", "Hiệu chuẩn dưỡng đo"),
                   ("Control lighting and viewing distance", "Kiểm soát ánh sáng")],
        "example": "Anita's two inspectors disagreed on one seal in five. Better samples fixed it.",
        "example_cue": "Hai người kiểm tra của Anita",
        "script": "Điểm kiểm tra chỉ có ích khi bạn tin được nó. Chấp nhận nhầm để lỗi lọt qua. Loại bỏ "
                  "nhầm gây làm lại vô ích, và mọi người bắt đầu bỏ qua bước kiểm. Vậy hãy định nghĩa lỗi "
                  "rõ ràng, có ảnh và mẫu giới hạn. Đào tạo người kiểm tra. Hiệu chuẩn dưỡng đo, và làm "
                  "nghiên cứu hệ thống đo, gọi là MSA. Kiểm soát ánh sáng và khoảng cách nhìn. Hai người "
                  "kiểm tra của Anita bất đồng một trên năm gioăng. Mẫu tốt hơn đã giải quyết. Vậy đo thành "
                  "công thế nào?",
    },
    {
        "key": "p13", "num": 13, "title": "KPIs for Next Inspection",
        "points": [("First pass yield up", "Tỷ lệ đạt lần đầu phải tăng"),
                   ("Escape rate down", "Tỷ lệ lọt lỗi phải giảm"),
                   ("Rework, repeat defects, response time", "Theo dõi tỷ lệ làm lại"),
                   ("False calls tracked", "Và theo dõi báo động giả")],
        "example": "Yield rising while inspection effort falls = you're winning.",
        "example_cue": "Nếu tỷ lệ đạt tăng",
        "script": "Hãy theo dõi một bộ chỉ số cân bằng. Tỷ lệ đạt lần đầu phải tăng. Tỷ lệ lọt lỗi phải "
                  "giảm. Đó là lỗi thấy ở công đoạn sau, đáng lẽ phải bắt sớm hơn. Theo dõi tỷ lệ làm lại "
                  "và lỗi lặp lại. Đo thời gian phản ứng, từ tín hiệu đến khi cô lập. Và theo dõi báo động "
                  "giả, để biết điểm kiểm tra đáng tin. Nếu tỷ lệ đạt tăng khi công kiểm tra giảm, bạn đang "
                  "thắng. Sẵn sàng xem kết quả của Anita chưa?",
    },
    {
        "key": "p14", "num": 14, "title": "Case Study: Camera Line",
        "points": [("Hand-off checks at 4 risk points", "Cô đặt điểm kiểm tra bàn giao"),
                   ("Reaction plan posted at each gate", "Mỗi cổng có"),
                   ("Seal and label checks became interlocks", "Kiểm tra gioăng và nhãn"),
                   ("Weekly escape review with the source", "Và mỗi tuần")],
        "example": "After 8 weeks: escapes 18 → 3 a week, rework more than halved, first pass yield 98.5%.",
        "example_cue": "Sau tám tuần",
        "script": "Đây là điều Anita đã làm. Cô đặt điểm kiểm tra bàn giao tại bốn điểm rủi ro. Mỗi cổng có "
                  "kế hoạch phản ứng được dán lên. Kiểm tra gioăng và nhãn trở thành khóa liên động. Và mỗi "
                  "tuần, cô xem lại từng lỗi lọt cùng trạm đã gây ra. Sau tám tuần, lỗi lọt giảm từ mười "
                  "tám xuống ba mỗi tuần. Làm lại giảm hơn một nửa. Tỷ lệ đạt lần đầu tăng lên chín mươi "
                  "tám phẩy năm phần trăm. Bạn sẽ triển khai thế nào?",
    },
    {
        "key": "p15", "num": 15, "title": "Roadmap & Daily Checklist",
        "points": [("Select by risk and Pareto, map the flow", "Chọn một sản phẩm dựa trên rủi ro và Pareto"),
                   ("Design checks with reaction plans", "Thiết kế kiểm tra tại nguồn"),
                   ("Pilot one line, compare before / after", "Chạy thử trên một chuyền"),
                   ("Standardize SOP, FMEA, training", "Rồi chuẩn hóa SOP")],
        "example": "Daily questions: Are the criteria visible? Can your operators explain the reaction plan?",
        "example_cue": "Mỗi ngày, hãy hỏi câu đơn giản",
        "script": "Triển khai từng bước. Chọn một sản phẩm dựa trên rủi ro và Pareto. Vẽ dòng chảy, và liệt "
                  "kê các điểm trọng yếu. Thiết kế kiểm tra tại nguồn, tự kiểm tra và kiểm tra công đoạn "
                  "sau, kèm kế hoạch phản ứng. Chạy thử trên một chuyền, và so sánh trước và sau. Rồi chuẩn "
                  "hóa SOP, FMEA và đào tạo. Mỗi ngày, hãy hỏi câu đơn giản. Tiêu chí có dễ thấy không? "
                  "Công nhân có giải thích được kế hoạch phản ứng không? Hãy luôn bảo vệ công đoạn sau.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Don't make", "sub": "a defect", "icon": "wrench", "with": 2},
        {"label": "Don't pass", "sub": "a defect", "icon": "lock", "with": 3},
        {"label": "Don't accept", "sub": "a defect", "icon": "shield", "with": 4}]},
    "p02": {"type": "flow", "items": [
        {"label": "At assembly", "sub": "Seconds to fix", "icon": "wrench", "tone": "good", "with": "example"},
        {"label": "After test", "sub": "Open, repair, retest", "icon": "test", "with": "example"},
        {"label": "At the customer", "sub": "A return, and a hit to your name", "icon": "box", "tone": "bad", "with": "example"}]},
    "p03": {"type": "ladder", "top": "STRONGEST: CLOSEST TO THE SOURCE", "bottom": "LAST LINE OF DEFENSE", "items": [
        {"label": "Source", "icon": "sensor"}, {"label": "Self", "icon": "hand"},
        {"label": "Next process", "icon": "search"}]},
    "p04": {"type": "flow", "items": [
        {"label": "Your station", "sub": "Follow the SOP", "icon": "wrench", "with": 0},
        {"label": "Check the critical points", "sub": "Product, quantity, label, timing", "icon": "check", "with": 1},
        {"label": "Next process", "sub": "Your customer", "icon": "person", "tone": "good", "with": 2}]},
    "p05": {"type": "icons", "items": [
        {"label": "Back the stop", "icon": "shield"}, {"label": "Respond fast", "icon": "clock"},
        {"label": "Learn, never blame", "icon": "person", "tone": "good"}]},
    "p06": {"type": "icons", "items": [
        {"label": "Customer CTQ", "sub": "Function, safety, fit", "icon": "person", "with": 1},
        {"label": "FMEA + escapes", "sub": "What keeps getting out", "icon": "clipboard", "with": 2},
        {"label": "Slip-in points", "sub": "Wrong part, setting, label", "icon": "label", "with": 3}],
        "then": {"type": "icons", "with": "example", "items": [
            {"label": "Connector lock", "icon": "lock", "with": "example"},
            {"label": "Firmware version", "icon": "chip", "with": "example"},
            {"label": "Housing seal", "icon": "shield", "with": "example"},
            {"label": "Label", "icon": "label", "with": "example"}]}},
    "p07": {"type": "icons", "items": [
        {"label": "Good vs bad samples", "icon": "shape"}, {"label": "The method", "icon": "sensor"},
        {"label": "How often", "icon": "clock"}, {"label": "The reaction", "icon": "warning"}]},
    "p08": {"type": "flow", "items": [
        {"label": "Stop: Andon", "icon": "warning", "tone": "bad"},
        {"label": "Identify", "sub": "Defect, model, serial", "icon": "search"},
        {"label": "Contain", "sub": "Back to the last good unit", "icon": "lock"},
        {"label": "Correct, verify, prevent", "icon": "check", "tone": "good"}]},
    "p09": {"type": "icons", "items": [
        {"label": "Poka Yoke", "icon": "key"}, {"label": "Jidoka + Andon", "icon": "warning"},
        {"label": "Standard work", "icon": "clipboard"}, {"label": "FMEA + audits", "icon": "shield"}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Visual label check", "sub": "Easy to miss", "icon": "search"},
            {"label": "Scan match", "sub": "The wrong label can't print", "icon": "barcode"}]}},
    "p10": {"type": "flow", "items": [
        {"label": "SMT", "sub": "Optical inspection, verified feeders", "icon": "chip"},
        {"label": "Assembly", "sub": "PCB barcode, screw counter", "icon": "barcode"},
        {"label": "Firmware", "sub": "Version interlock", "icon": "lock"},
        {"label": "Packing", "sub": "Weight check and scans", "icon": "scale"}]},
    "p11": {"type": "flow", "items": [
        {"label": "Upstream builds to standard", "icon": "wrench", "with": 0},
        {"label": "Downstream accepts only good", "icon": "check", "with": 1},
        {"label": "Problems go back to the source", "icon": "sequence", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "An inspector after every station", "sub": "Costly; hides weak processes", "icon": "person"},
            {"label": "3 moved to prevention", "sub": "Quality at the source", "icon": "shield"}]}},
    "p12": {"type": "icons", "items": [
        {"label": "False accept", "icon": "cross", "tone": "bad"}, {"label": "False reject", "icon": "warning", "tone": "bad"},
        {"label": "Clear definitions", "icon": "clipboard"}, {"label": "Trained checkers", "icon": "person"},
        {"label": "Calibrate, MSA", "icon": "gear"}, {"label": "Lighting", "icon": "sensor"}],
        "then": {"type": "stat", "value": 5, "prefix": "1 / ", "icon": "search", "label": "seals the two inspectors disagreed on",
                 "unit": "Better boundary samples fixed it", "with": "example"}},
    "p13": {"type": "icons", "items": [
        {"label": "First pass yield", "sub": "Up", "icon": "chartUp", "tone": "good"},
        {"label": "Escape rate", "sub": "Down", "icon": "chartDown", "tone": "good"},
        {"label": "Rework, response time", "icon": "clock"},
        {"label": "False calls", "icon": "warning"}]},
    "p14": {"type": "flow", "items": [
        {"label": "Checks at 4 risk points", "icon": "search", "tone": "good"},
        {"label": "Reaction plan at each gate", "icon": "clipboard", "tone": "good"},
        {"label": "Seal + label interlocks", "icon": "lock", "tone": "good"},
        {"label": "Weekly escape review", "icon": "calendar", "tone": "good"}],
        "then": {"type": "compare", "before": {"label": "Before", "value": 18}, "after": {"label": "After 8 weeks", "value": 3},
                 "unit": "escapes a week", "note": "First pass yield 98.5%", "with": "example"}},
    "p15": {"type": "steps", "items": [
        {"label": "Select by risk", "with": 0}, {"label": "Map the flow", "with": 0},
        {"label": "Design checks", "with": 1}, {"label": "Pilot one line", "with": 2},
        {"label": "Standardize", "with": 3}, {"label": "Ask daily", "with": "example"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "A sensor stops the wrong connector orientation before the part is fitted. Which level of "
                    "inspection is this?",
        "options": ["Source inspection", "Self inspection", "Next-process inspection"],
        "correct": 0,
        "explanation": "It checks the condition that would create the defect, before it happens. That is source "
                       "inspection — the strongest level.",
        "q_script": "Kiểm tra nhanh. Một cảm biến chặn hướng đầu nối sai trước khi linh kiện được lắp. Đó là "
                    "cấp kiểm tra nào? Dành vài giây nhé.",
        "a_script": "Đó là kiểm tra tại nguồn. Nó kiểm tra điều kiện trước khi lỗi có thể xảy ra. Đó là cấp "
                    "mạnh nhất.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "Test keeps finding the same loose connector from assembly, so a manager adds an "
                    "inspector after assembly. What's the better move?",
        "options": ["Add a second inspector to be safe", "Keep the inspector and also fix the cause at assembly",
                    "Remove all checks to save cost", "Ask test to stop reporting it"],
        "correct": 1,
        "explanation": "An extra inspector can contain the risk for now, but a repeat defect means the process "
                       "must be fixed at the source — then the temporary check can be removed.",
        "q_script": "Thêm một câu, lần này là tình huống. Khâu kiểm tra cứ thấy cùng một đầu nối lỏng từ lắp "
                    "ráp. Quản lý thêm người kiểm tra sau lắp ráp. Cách nào tốt hơn? Hãy suy nghĩ.",
        "a_script": "Tạm giữ bước kiểm tra, nhưng sửa nguyên nhân ở khâu lắp ráp. Lỗi lặp lại nghĩa là quy "
                    "trình cần cải tiến tại nguồn. Rồi có thể bỏ bước kiểm tra thêm.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
