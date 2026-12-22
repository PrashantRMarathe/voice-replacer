"""why_why in Vietnamese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Vietnamese neural female voice (vi-VN-HoaiMyNeural).

  bash tools/build_hindi.sh why_why_vi --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "ww_vi"
NAME = "why_why_vi"
LANG = "vi"
VOICE = "vi-VN-HoaiMyNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Vietnamese script for the voice. Longest first.
SPOKEN = {
    "X-Matrix": "ích mây-tríc",
    "Why-Why": "quai quai",
    "Pareto": "Pa-rê-tô",
    "Gemba": "Ghem-ba",
    "5W2H": "năm vê-kép hai hát",
    "FMEA": "ép em-mờ e a",
    "HDMI": "hát đê em-mờ i",
    "SOP": "ét ô pê",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Hai mươi mốt điện thoại lỗi sạc ở khâu kiểm tra cuối. Câu trả lời đầu tiên đến ngay. Lỗi "
    "công nhân. Hai ngày sau, lỗi lặp lại. Nghe quen không? Trong bài này, bạn sẽ học phân "
    "tích Why-Why, thường gọi là năm câu hỏi tại sao. Bạn sẽ thấy cách vượt qua câu trả lời "
    "dễ dãi, tới nguyên nhân bạn chứng minh và kiểm soát được. Cùng theo chân Neha, kỹ sư "
    "chất lượng chuyền điện thoại, khi cô làm đúng điều đó."
)
OUTRO_SCRIPT = (
    "Vậy, ba điều cần nhớ. Bắt đầu bằng vấn đề sắc nét, và bảo vệ khách hàng trước. Mỗi câu "
    "vì sao phải có bằng chứng, và kiểm chứng trước khi gọi là nguyên nhân gốc. Và sửa cả "
    "cách nó xảy ra, lẫn vì sao nó lọt lưới. Việc của bạn tuần này. Chọn một lỗi lặp lại, và "
    "viết mô tả 5W2H cho nó. Làm tốt lắm khi hoàn thành bài này. Tiếp theo, bạn sẽ học "
    "X-Matrix, liên kết chiến lược với hành động."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Why-Why Is",
        "points": [("Ask why, again and again, with facts", "Phân tích Why-Why là"),
                   ("Five isn't a rule", "nhưng con số năm không phải quy tắc"),
                   ("Stop at a cause you can prove & control", "Bạn dừng khi")],
        "example": "Charging failure is the symptom: connector seating, board damage, fixture contact or "
                   "tester setup could cause it.",
        "example_cue": "Trên chuyền của Neha",
        "script": "Đây là ý chính. Phân tích Why-Why là hỏi vì sao vấn đề xảy ra, hỏi đi hỏi lại, với dữ "
                  "kiện cho mỗi câu trả lời. Thường gọi là năm câu tại sao, nhưng con số năm không phải quy "
                  "tắc. Bạn dừng khi tới nguyên nhân bạn chứng minh và kiểm soát được. Trên chuyền của "
                  "Neha, lỗi sạc là triệu chứng. Có thể do đầu nối lắp chưa khít, bo mạch hỏng, tiếp xúc đồ "
                  "gá, hoặc cài đặt máy kiểm tra. Chưa cái nào là nguyên nhân gốc khi chưa kiểm chứng. Vậy "
                  "nó hợp với công cụ khác thế nào?",
    },
    {
        "key": "p02", "num": 2, "title": "Why-Why & Root Cause Analysis",
        "points": [("One tool inside root cause analysis", "Why-Why là một công cụ"),
                   ("Go to the real place, see the real product", "Hãy đến nơi thực tế"),
                   ("What evidence supports this why?", "hãy hỏi bằng chứng nào"),
                   ("Human action is a clue, not the answer", "Và coi hành động của con người")],
        "example": "Missing screws on an audio line: 'operator forgot' wasn't enough — the team checked the "
                   "feeder and sequence.",
        "example_cue": "Khi thiếu ốc vít",
        "script": "Why-Why là một công cụ trong phân tích nguyên nhân gốc. Biểu đồ xương cá, biểu đồ "
                  "Pareto, và thử nghiệm đi cùng nó. Nó hợp nhất với chuỗi nhân quả rõ ràng. Hãy đến nơi "
                  "thực tế, và xem sản phẩm thực tế. Ở mỗi bước, hãy hỏi bằng chứng nào ủng hộ câu vì sao "
                  "này. Và coi hành động của con người là manh mối, không phải câu trả lời cuối. Khi thiếu "
                  "ốc vít trên chuyền thiết bị âm thanh, nói công nhân quên là chưa đủ. Nhóm đã kiểm tra bộ "
                  "cấp vít và trình tự. Vậy bắt đầu từ đâu?",
    },
    {
        "key": "p03", "num": 3, "title": "Step 1: Define with 5W2H",
        "points": [("A sharp problem statement", "Hãy bắt đầu bằng một mô tả vấn đề sắc nét"),
                   ("5W2H: what, where, when, how found, how many", "Dùng 5W2H"),
                   ("Include the last known good", "Ghi cả điều kiện tốt gần nhất")],
        "example": "Line 2: 21 of 700 phones (3%) failed charging after the 11:00 fixture change; the shift "
                   "before ran under 0.5%.",
        "example_cue": "Trên Chuyền hai",
        "script": "Hãy bắt đầu bằng một mô tả vấn đề sắc nét. Vấn đề mơ hồ thì nhận câu trả lời mơ hồ. Dùng "
                  "5W2H. Cái gì lỗi, ở đâu, khi nào, phát hiện ra sao, và bao nhiêu. Ghi cả điều kiện tốt "
                  "gần nhất đã biết. Đây là mô tả của Neha. Trên Chuyền hai, hai mươi mốt trong bảy trăm "
                  "điện thoại lỗi sạc. Tức ba phần trăm, ngay sau khi đổi đồ gá lúc mười một giờ. Ca trước "
                  "chạy dưới nửa phần trăm. Để ý xem điều đó đã cho bạn biết bao nhiêu. Còn những điện "
                  "thoại đã làm xong thì sao?",
    },
    {
        "key": "p04", "num": 4, "title": "Step 2: Contain First",
        "points": [("Protect your customer first", "hãy bảo vệ khách hàng"),
                   ("Find the last known good point", "Tìm điểm tốt gần nhất"),
                   ("Hold stock physically and in the system", "Giữ hàng đó lại"),
                   ("Reconcile every unit", "Rồi đối chiếu từng sản phẩm")],
        "example": "Sorting 100% protects the customer — it doesn't prove you've removed the cause.",
        "example_cue": "Phân loại một trăm phần trăm",
        "script": "Trước khi phân tích, hãy bảo vệ khách hàng. Ngăn chặn giúp hạn chế rủi ro trong lúc điều "
                  "tra. Tìm điểm tốt gần nhất đã biết, và mọi số sê-ri hay lô làm từ đó. Giữ hàng đó lại, "
                  "cả thực tế lẫn trên hệ thống. Rồi đối chiếu từng sản phẩm. Đã sàng lọc, lỗi, sửa lại, "
                  "xuất đi, hay đang chờ. Neha giữ mọi điện thoại làm từ lúc đổi đồ gá. Nhưng có một cái "
                  "bẫy. Phân loại một trăm phần trăm bảo vệ khách hàng. Nó không chứng minh bạn đã loại bỏ "
                  "nguyên nhân. Vậy bước tiếp theo là gì?",
    },
    {
        "key": "p05", "num": 5, "title": "Step 3: Facts at the Gemba",
        "points": [("Compare failed vs known-good units", "so sánh sản phẩm lỗi"),
                   ("Check settings, fixtures, versions, lots", "Kiểm tra cài đặt"),
                   ("Preserve evidence before adjusting", "Giữ nguyên bằng chứng"),
                   ("Saw · source · might mean", "Ghi ba cột")],
        "example": "Neha photographed and labeled each failed phone by serial, then pulled the tester and "
                   "maintenance logs.",
        "example_cue": "Neha chụp ảnh",
        "script": "Phân tích chỉ tốt bằng bằng chứng của bạn. Hãy đến Gemba, và so sánh sản phẩm lỗi với "
                  "sản phẩm tốt. Kiểm tra cài đặt, đồ gá, hiệu chuẩn, phiên bản phần mềm, và lô nhà cung "
                  "cấp. Giữ nguyên bằng chứng trước khi ai chỉnh gì. Neha chụp ảnh và dán nhãn từng điện "
                  "thoại lỗi theo số sê-ri. Rồi cô lấy nhật ký máy kiểm tra và hồ sơ bảo trì. Ghi ba cột. "
                  "Bạn thấy gì, nó từ đâu ra, và nó có thể nghĩa là gì. Giờ bạn đã sẵn sàng hỏi vì sao.",
    },
    {
        "key": "p06", "num": 6, "title": "Step 4: Build the Chain",
        "points": [("Start from the observed event", "Viết sự việc quan sát được"),
                   ("Each arrow is a claim you can check", "Mỗi mũi tên là một khẳng định"),
                   ("Facts, not 'carelessness'", "Dùng dữ kiện cụ thể"),
                   ("Branch when causes combine", "Hãy rẽ nhánh chuỗi")],
        "example": "Wrong carton label → old print job → software allowed it → printer not linked to the "
                   "scanned product.",
        "example_cue": "Nhãn thùng sai",
        "script": "Viết sự việc quan sát được ở trên cùng. Hỏi vì sao nó xảy ra. Rồi hỏi vì sao điều kiện "
                  "đó tồn tại. Mỗi mũi tên là một khẳng định bạn phải kiểm tra được. Hỏi vì sao lỗi xảy ra, "
                  "đừng hỏi ai có lỗi. Dùng dữ kiện cụ thể, không dùng nhãn như cẩu thả. Đây là ví dụ ở "
                  "khâu đóng gói. Nhãn thùng sai bắt nguồn từ một lệnh in cũ. Phần mềm cho phép điều đó, vì "
                  "máy in không liên kết với sản phẩm đã quét. Hãy rẽ nhánh chuỗi khi có hơn một nguyên "
                  "nhân góp phần.",
    },
    {
        "key": "p07", "num": 7, "title": "Occurrence, Escape & System",
        "points": [("Occurrence: how the defect was made", "Nguyên nhân phát sinh"),
                   ("Escape: why nobody caught it", "Nguyên nhân lọt lưới"),
                   ("System: why controls missed the risk", "Và nguyên nhân hệ thống"),
                   ("Each needs its own fix", "Mỗi cái cần")],
        "example": "Fixture allows partial battery seating (occurrence); final test missed intermittent "
                   "contact (escape).",
        "example_cue": "Trên chuyền của Neha",
        "script": "Một phân tích đầy đủ thường có hơn một chuỗi. Nguyên nhân phát sinh giải thích lỗi được "
                  "tạo ra thế nào. Nguyên nhân lọt lưới giải thích vì sao không ai phát hiện. Và nguyên "
                  "nhân hệ thống giải thích vì sao kiểm soát của bạn bỏ sót rủi ro ngay từ đầu. Trên chuyền "
                  "của Neha, đồ gá có thể để pin lắp chưa khít. Đó là phát sinh. Kiểm tra cuối không kiểm "
                  "tra tiếp xúc chập chờn. Đó là lọt lưới. Mỗi cái cần cách khắc phục riêng. Nhưng nếu có "
                  "nhiều nguyên nhân khả dĩ thì sao?",
    },
    {
        "key": "p08", "num": 8, "title": "Fishbone & Pareto",
        "points": [("Fishbone: 6 cause groups", "Biểu đồ xương cá nhóm"),
                   ("Pareto: rank by frequency", "Biểu đồ Pareto xếp hạng"),
                   ("Rare safety risks still matter", "Nhưng rủi ro an toàn hiếm gặp"),
                   ("A fishbone is guesses, not proof", "xương cá là danh sách")],
        "example": "Neha's top two defect types made up 65% of the total — that's where she focused first.",
        "example_cue": "Hai loại lỗi hàng đầu",
        "script": "Khi có nhiều nguyên nhân khả dĩ, hãy mở rộng trước. Biểu đồ xương cá nhóm ý tưởng theo "
                  "con người, máy móc, phương pháp, vật liệu, đo lường, và môi trường. Biểu đồ Pareto xếp "
                  "hạng lỗi theo tần suất. Hai loại lỗi hàng đầu của Neha chiếm sáu mươi lăm phần trăm tổng "
                  "số. Cô tập trung vào đó trước. Nhưng rủi ro an toàn hiếm gặp vẫn quan trọng, dù số lượng "
                  "thấp. Và nhớ rằng, xương cá là danh sách phỏng đoán, không phải bằng chứng. Vậy chứng "
                  "minh nguyên nhân thế nào?",
    },
    {
        "key": "p09", "num": 9, "title": "Prove the Cause",
        "points": [("Predict what should change", "Trước khi thử nghiệm"),
                   ("Keep other factors fixed", "Giữ cố định các yếu tố khác"),
                   ("Test good and bad, across shifts", "Thử cả điều kiện tốt và xấu")],
        "example": "Good vs worn fixture pins, with the same parts: the failures followed the worn pins.",
        "example_cue": "Neha nghi",
        "script": "Chuỗi lô-gic là chưa đủ. Bạn phải kiểm chứng nó. Trước khi thử nghiệm, ghi lại điều gì "
                  "sẽ thay đổi nếu nguyên nhân là đúng. Giữ cố định các yếu tố khác, như lô vật liệu và "
                  "phiên bản chương trình. Thử cả điều kiện tốt và xấu, qua các ca. Neha nghi một chốt đồ "
                  "gá bị mòn. Cô thử chốt tốt và chốt mòn, với cùng linh kiện. Lỗi đi theo chốt mòn. Điều "
                  "gì sẽ chứng minh cô sai? Lỗi vẫn xảy ra với chốt tốt.",
    },
    {
        "key": "p10", "num": 10, "title": "Corrective Action & Poka Yoke",
        "points": [("Fix the cause, not the symptom", "Giờ hãy sửa nguyên nhân"),
                   ("Engineered prevention beats reminders", "Phòng ngừa bằng kỹ thuật"),
                   ("Fix occurrence + independent escape check", "Sửa phần phát sinh"),
                   ("Update FMEA, SOP, training", "Rồi cập nhật FMEA")],
        "example": "Wrong audio labels: the printer now needs a matching serial scan first. Retraining "
                   "relies on memory.",
        "example_cue": "Với nhãn sai",
        "script": "Giờ hãy sửa nguyên nhân, không chỉ triệu chứng. Phòng ngừa bằng kỹ thuật tốt hơn lời "
                  "nhắc. Như đồ gá có chốt định vị, khóa liên động mã vạch, và cảm biến hiện diện. Sửa phần "
                  "phát sinh, và thêm một kiểm tra độc lập cho phần lọt lưới. Rồi cập nhật FMEA, SOP, và "
                  "đào tạo. Với nhãn sai trên thiết bị âm thanh, máy in giờ cần quét đúng số sê-ri trước. "
                  "Vì sao đào tạo lại thường là cách sửa yếu? Vì nó dựa vào trí nhớ, mà trí nhớ thì sai "
                  "sót. Làm sao biết cách sửa đã hiệu quả?",
    },
    {
        "key": "p11", "num": 11, "title": "Verify & Close",
        "points": [("Finished ≠ proven", "Hoàn thành hành động"),
                   ("Challenge: good, bad, boundary samples", "Thử thách kiểm soát mới"),
                   ("Watch recurrence and yield", "Theo dõi tái diễn"),
                   ("No new downtime or false rejects", "Kiểm tra bạn không gây")],
        "example": "Neha's closure rule: zero repeats over 10 production days, challenge tests passed, every "
                   "suspect unit accounted for.",
        "example_cue": "Neha đặt quy tắc đóng",
        "script": "Hoàn thành hành động không có nghĩa là chứng minh nó hiệu quả. Thử thách kiểm soát mới "
                  "bằng mẫu tốt, mẫu xấu, và mẫu biên. Theo dõi tái diễn và tỷ lệ đạt lần đầu qua các ca, "
                  "các mẫu, và các lần chuyển đổi. Kiểm tra bạn không gây thêm dừng máy hay loại bỏ nhầm. "
                  "Neha đặt quy tắc đóng cùng nhà máy. Không lặp lại trong mười ngày sản xuất, đạt các phép "
                  "thử, và mọi sản phẩm nghi ngờ đều được kiểm đếm. Nhà máy bạn nên tự đặt quy tắc. Rồi bộ "
                  "phận Chất lượng ký duyệt.",
    },
    {
        "key": "p12", "num": 12, "title": "Why-Why KPIs",
        "points": [("Measure speed and results", "Đo cả tốc độ"),
                   ("Leading: fast containment, verified actions", "Chỉ số dẫn dắt"),
                   ("Lagging: defect rate, recurrence", "Chỉ số kết quả"),
                   ("Keep definitions stable", "Giữ định nghĩa ổn định")],
        "example": "50 → 15 defects = a 70% drop. ₹1.2 lakh cost, ₹30,000 saved a month = 4-month payback.",
        "example_cue": "Lỗi của Neha giảm",
        "script": "Đo cả tốc độ lẫn kết quả. Chỉ số dẫn dắt gồm ngăn chặn nhanh và hành động đã kiểm chứng. "
                  "Chỉ số kết quả gồm tỷ lệ lỗi và tái diễn. Giữ định nghĩa ổn định, để không ai cải thiện "
                  "con số bằng cách đổi nó. Lỗi của Neha giảm từ năm mươi xuống mười lăm, cùng sản lượng. "
                  "Tức giảm bảy mươi phần trăm. Cách sửa tốn một trăm hai mươi nghìn rupi, và tiết kiệm ba "
                  "mươi nghìn mỗi tháng. Vậy hoàn vốn trong bốn tháng. Nhóm bạn đang theo dõi chỉ số nào?",
    },
    {
        "key": "p13", "num": 13, "title": "Case Study: Charging Failure",
        "points": [("Phone or tester? Test that first", "Lỗi nằm ở điện thoại"),
                   ("Retested on a second tester: still failed", "Cô kiểm tra lại điện thoại lỗi"),
                   ("Worn pin on the assembly fixture", "Đầu nối pin chỉ cắm"),
                   ("Fix: new pins, life limits, setup check", "Cách sửa là")],
        "example": "The failed phones failed again on a second tester: the phones really were faulty.",
        "example_cue": "Chúng vẫn lỗi",
        "script": "Đây là cách vụ của Neha được làm rõ. Lỗi nằm ở điện thoại, hay ở máy kiểm tra? Cô kiểm "
                  "tra lại điện thoại lỗi trên máy kiểm tra thứ hai. Chúng vẫn lỗi, nên điện thoại thật sự "
                  "có lỗi. Chuỗi diễn ra thế này. Đầu nối pin chỉ cắm được một nửa, vì chốt lò xo mòn trên "
                  "đồ gá lắp ráp mới không ấn nó vào hết. Nó mòn vì chưa có chu kỳ thay thế. Cách sửa là "
                  "chốt mới, giới hạn tuổi thọ, và kiểm tra khi cài đặt. Bạn có kiểm tra máy kiểm tra trước "
                  "không?",
    },
    {
        "key": "p14", "num": 14, "title": "Set-Top Box & Audio",
        "points": [("Different products, different evidence", "Mỗi sản phẩm cần"),
                   ("Set-top box: HDMI soldering, firmware, tester", "Với đầu thu truyền hình"),
                   ("Audio: trace kit, packing sequence, scans", "Với thiết bị âm thanh"),
                   ("Deploy proven fixes to similar lines", "Khi cách sửa đã được chứng minh")],
        "example": "Missing remote: the kit skipped it, then the carton closed without a remote scan.",
        "example_cue": "Bộ linh kiện thiếu điều khiển",
        "script": "Mỗi sản phẩm cần bằng chứng khác nhau. Với đầu thu truyền hình mất hình, bạn kiểm tra "
                  "mối hàn HDMI, phần mềm nhúng, và cài đặt máy kiểm tra. Và hỏi vì sao kiểm tra hiển thị "
                  "cuối chuyền bỏ sót. Với thiết bị âm thanh thiếu điều khiển, bạn truy bộ linh kiện, trình "
                  "tự đóng gói, và các lần quét. Bộ linh kiện thiếu điều khiển. Rồi thùng đóng mà không "
                  "quét điều khiển. Khi cách sửa đã được chứng minh, hãy áp dụng cho chuyền tương tự. Sẵn "
                  "sàng cho kế hoạch triển khai chưa?",
    },
    {
        "key": "p15", "num": 15, "title": "90-Day Deployment",
        "points": [("Pilot line + a few facilitators", "Bắt đầu với một chuyền thí điểm"),
                   ("Days 1–30: triggers, roles, templates", "Trong ba mươi ngày đầu"),
                   ("Days 31–60: investigate, test hypotheses", "Ba mươi ngày tiếp"),
                   ("Days 61–90: challenge, update, spread", "Ba mươi ngày cuối")],
        "example": "Audit for real samples and verified links — not neat forms.",
        "example_cue": "Đánh giá bằng mẫu thật",
        "script": "Hãy đưa Why-Why vào quản lý hằng ngày. Bắt đầu với một chuyền thí điểm rủi ro cao, và "
                  "đào tạo vài người điều phối. Trong ba mươi ngày đầu, xác định điểm kích hoạt, vai trò, "
                  "và biểu mẫu. Ba mươi ngày tiếp, điều tra thật và kiểm chứng giả thuyết. Ba mươi ngày "
                  "cuối, thử thách cách sửa, cập nhật kiểm soát, và lan tỏa bài học. Đánh giá bằng mẫu thật "
                  "và liên kết đã kiểm chứng, không phải biểu mẫu đẹp. Hãy nhớ, hỏi vì sao đến khi chứng "
                  "minh được nguyên nhân. Rồi khiến nó không thể lặp lại.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "flow", "items": [
        {"label": "Why?", "sub": "Backed by a fact", "icon": "search", "with": 0},
        {"label": "Why again?", "sub": "Five isn't a rule", "icon": "count", "with": 1},
        {"label": "A cause you can prove & control", "icon": "key", "tone": "good", "with": 2}],
        "then": {"type": "icons", "with": "example", "items": [
            {"label": "Connector seating", "icon": "pin", "with": "example"},
            {"label": "Board damage", "icon": "chip", "with": "example"},
            {"label": "Fixture contact", "icon": "wrench", "with": "example"},
            {"label": "Tester setup", "icon": "test", "with": "example"}]}},
    "p02": {"type": "icons", "items": [
        {"label": "Why-Why", "sub": "One tool of many", "icon": "search", "tone": "good", "with": 0},
        {"label": "Real place, real product", "icon": "walk", "with": 1},
        {"label": "Evidence for every why", "icon": "clipboard", "with": 2},
        {"label": "People are a clue", "icon": "person", "with": 3}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Operator forgot", "sub": "Not enough", "icon": "person", "with": "example"},
            {"label": "Check the feeder and sequence", "sub": "Facts", "icon": "search", "with": "example"}]}},
    "p03": {"type": "doc", "items": [
        {"label": "Problem statement · Line 2", "icon": "label", "with": 0},
        {"label": "What: charging failure at final test", "icon": "power", "with": 1},
        {"label": "When: after the 11:00 fixture change", "icon": "clock", "with": 1},
        {"label": "How many: 21 of 700 phones (3%)", "icon": "count", "with": 1},
        {"label": "Last known good: under 0.5%", "icon": "check", "with": 2}]},
    "p04": {"type": "flow", "items": [
        {"label": "Protect the customer", "icon": "shield", "with": 0},
        {"label": "Find the last known good", "icon": "search", "with": 1},
        {"label": "Hold stock: floor and system", "icon": "lock", "with": 2},
        {"label": "Reconcile every unit", "icon": "count", "tone": "good", "with": 3}]},
    "p05": {"type": "icons", "items": [
        {"label": "Failed vs known-good", "icon": "scale", "with": 0},
        {"label": "Settings, versions, lots", "icon": "gear", "with": 1},
        {"label": "Preserve the evidence", "icon": "camera", "with": 2},
        {"label": "Saw · source · meaning", "icon": "clipboard", "with": 3}]},
    "p06": {"type": "icons", "items": [
        {"label": "Start from the event", "icon": "search", "with": 0},
        {"label": "Each arrow: a claim to check", "icon": "check", "with": 1},
        {"label": "Facts, not labels", "icon": "cross", "tone": "bad", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Wrong carton label", "icon": "label", "tone": "bad", "with": "example"},
            {"label": "Old print job", "icon": "sequence", "with": "example"},
            {"label": "Software allowed it", "icon": "chip", "with": "example"},
            {"label": "Printer not linked to the scan", "icon": "barcode", "tone": "good", "with": "example"}]}},
    "p07": {"type": "icons", "items": [
        {"label": "Occurrence", "sub": "How it was made", "icon": "wrench", "with": 0},
        {"label": "Escape", "sub": "Why nobody caught it", "icon": "search", "with": 1},
        {"label": "System", "sub": "Why controls missed it", "icon": "gear", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Fixture allows partial seating", "sub": "Occurrence", "icon": "pin", "tone": "bad", "with": "example"},
            {"label": "Final test misses intermittent contact", "sub": "Escape", "icon": "test", "tone": "bad", "with": "example"},
            {"label": "A fix for each", "icon": "check", "tone": "good", "with": 3}]}},
    "p08": {"type": "icons", "items": [
        {"label": "Fishbone: 6 groups", "icon": "gear", "with": 0},
        {"label": "Pareto: rank by count", "icon": "chartUp", "with": 1},
        {"label": "Rare safety risks", "icon": "warning", "tone": "bad", "with": 2},
        {"label": "Guesses, not proof", "icon": "search", "with": 3}],
        "then": {"type": "bars", "label": "", "note": "Top two = 65% of defects", "with": "example", "items": [
            {"label": "Type 1", "value": 40, "tone": "bad", "with": "example"},
            {"label": "Type 2", "value": 25, "tone": "bad", "with": "example"},
            {"label": "Type 3", "value": 15, "with": "example"},
            {"label": "Type 4", "value": 12, "with": "example"},
            {"label": "Other", "value": 8, "with": "example"}]}},
    "p09": {"type": "steps", "items": [
        {"label": "Predict the change", "with": 0}, {"label": "Fix other factors", "with": 1},
        {"label": "Test good and bad", "with": 2}, {"label": "Across shifts", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Worn pins", "sub": "Failures followed", "icon": "pin", "with": "example"},
            {"label": "Good pins", "sub": "Same parts passed", "icon": "check", "with": "example"}]}},
    "p10": {"type": "ladder", "top": "STRONGEST", "bottom": "WEAKEST", "items": [
        {"label": "Keyed fixture, interlock", "icon": "key", "with": 1},
        {"label": "Presence sensor", "icon": "sensor", "with": 1},
        {"label": "Independent escape check", "icon": "search", "with": 2},
        {"label": "Retraining, reminders", "icon": "warning", "tone": "bad", "with": "example"}]},
    "p11": {"type": "icons", "items": [
        {"label": "Known-good", "icon": "check", "tone": "good", "with": 1},
        {"label": "Known-bad", "icon": "cross", "tone": "bad", "with": 1},
        {"label": "Boundary samples", "icon": "scale", "with": 1},
        {"label": "Recurrence and yield", "icon": "chartUp", "with": 2}],
        "then": {"type": "doc", "with": "example", "items": [
            {"label": "Closure rule · Line 2", "icon": "label", "with": "example"},
            {"label": "Zero repeats in 10 production days", "icon": "calendar", "with": "example"},
            {"label": "Challenge tests passed", "icon": "test", "with": "example"},
            {"label": "Every suspect unit accounted for", "icon": "count", "with": "example"},
            {"label": "Quality signs it off", "icon": "person", "with": "example"}]}},
    "p12": {"type": "icons", "items": [
        {"label": "Speed and results", "icon": "clock", "with": 0},
        {"label": "Leading: fast containment", "icon": "shield", "with": 1},
        {"label": "Lagging: defects, repeats", "icon": "chartDown", "with": 2},
        {"label": "Stable definitions", "icon": "scale", "with": 3}],
        "then": {"type": "compare", "before": {"label": "Before", "value": 50}, "after": {"label": "After", "value": 15},
                 "unit": "charging defects, same volume", "note": "A 70% drop · 4-month payback", "with": "example"}},
    "p13": {"type": "flow", "items": [
        {"label": "Phone or tester?", "icon": "search", "with": 0},
        {"label": "Second tester: still failed", "icon": "test", "with": 1},
        {"label": "Worn assembly-fixture pin, no replacement interval", "icon": "pin", "tone": "bad", "with": 2},
        {"label": "New pins, life limits, setup check", "icon": "check", "tone": "good", "with": 3}]},
    "p14": {"type": "icons", "items": [
        {"label": "Set-top box", "sub": "HDMI, firmware, tester", "icon": "chip", "with": 1},
        {"label": "Audio device", "sub": "Kit, sequence, scans", "icon": "wave", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Kit skipped the remote", "icon": "tray", "tone": "bad", "with": "example"},
            {"label": "Carton closed, no remote scan", "icon": "box", "tone": "bad", "with": "example"},
            {"label": "Spread the proven fix", "icon": "sequence", "tone": "good", "with": 3}]}},
    "p15": {"type": "timeline", "items": [
        {"label": "Triggers, roles, templates", "sub": "Days 1–30", "icon": "clipboard", "with": 1},
        {"label": "Investigate, test hypotheses", "sub": "31–60", "icon": "search", "with": 2},
        {"label": "Challenge, update, spread", "sub": "61–90", "icon": "chartUp", "with": 3}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p07",
        "question": "Final test didn't detect a half-seated battery connector. What kind of cause is that?",
        "options": ["Occurrence cause", "Escape cause", "System cause"],
        "correct": 1,
        "explanation": "The defect was made earlier (occurrence). The escape cause explains why the detection "
                       "barrier — here, final test — didn't catch it.",
        "q_script": "Kiểm tra nhanh. Kiểm tra cuối không phát hiện đầu nối pin cắm một nửa. Đó là loại nguyên "
                    "nhân gì? Hãy nghĩ vài giây.",
        "a_script": "Đó là nguyên nhân lọt lưới. Lỗi đã sinh ra trước đó. Lọt lưới giải thích vì sao kiểm tra "
                    "không bắt được.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "30 cartons got wrong labels and someone says “operator error”. What should the team do "
                    "FIRST?",
        "options": ["Retrain the operator and close it", "Contain suspect cartons, then ask why the process allowed it",
                    "Put a reminder sign at packing"],
        "correct": 1,
        "explanation": "Contain first, then find why the process allowed a wrong label at all. Retraining or a "
                       "sign relies on memory, so it rarely stops a repeat.",
        "q_script": "Thêm một câu, lần này là tình huống. Ba mươi thùng bị dán nhãn sai, và có người nói lỗi "
                    "công nhân. Nhóm nên làm gì trước? Hãy nghĩ xem.",
        "a_script": "Hãy ngăn chặn các thùng nghi ngờ trước. Rồi hỏi vì sao quy trình lại cho phép nhãn sai. "
                    "Đào tạo lại hay biển báo dựa vào trí nhớ, nên hiếm khi ngăn lặp lại.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
