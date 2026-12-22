"""root_cause in Vietnamese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Vietnamese neural female voice (vi-VN-HoaiMyNeural).

  bash tools/build_hindi.sh root_cause_vi --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "rc_vi"
NAME = "root_cause_vi"
LANG = "vi"
VOICE = "vi-VN-HoaiMyNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Vietnamese script for the voice. Longest first.
SPOKEN = {
    "Root Cause Analysis": "rút cốt a-na-li-xít",
    "Skill Training Matrix": "xờ-kiu tờ-rây-ninh mây-tríc",
    "Poka Yoke": "Pô-ca Dô-kê",
    "Ishikawa": "I-si-ca-oa",
    "Pareto": "Pa-rê-tô",
    "5W2H": "năm vê-kép hai hát",
    "QRQC": "quy e-rờ quy xê",
    "FMEA": "ép em-mờ e a",
    "RCA": "e-rờ xê a",
    "DOE": "đê ô e",
    "MES": "em-mờ e ét",
    "SOP": "ét ô pê",
    "SKU": "ét ca u",
    "AOI": "a ô i",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Ba mươi sáu camera hỏng kiểm tra lấy nét trong một buổi sáng. Trong một giờ, ba người có "
    "ba câu trả lời khác nhau. Đồ gá. Ống kính. Máy kiểm tra. Ai đúng? Trong bài này, bạn sẽ "
    "học Root Cause Analysis. Bạn sẽ biết cách đi từ triệu chứng đến nguyên nhân chứng minh "
    "được, và chặn nó hẳn. Cùng theo chân Lakshmi, kỹ sư chất lượng ở nhà máy camera, khi cô "
    "tìm ra."
)
OUTRO_SCRIPT = (
    "Vậy, ba điều cần nhớ. Xác định vấn đề rõ ràng, và bảo vệ khách hàng trước. Coi mọi "
    "nguyên nhân là giả thuyết cho đến khi phép thử chứng minh. Và sửa cả lý do nó xảy ra, "
    "lẫn lý do nó lọt ra. Đây là việc của bạn tuần này. Chọn một vấn đề đã đóng, và xem "
    "nguyên nhân gốc của nó có từng được thử thật không. Làm tốt lắm khi hoàn thành bài này. "
    "Tiếp theo, bạn sẽ học Skill Training Matrix."
)

# One story thread: Lakshmi's network-camera plant. Line 3: 36 of 1,200 units fail
# focus after the 10:00 changeover (3.0% vs 0.5% baseline); Line 2 has no failures.
# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What RCA Is",
        "points": [("Symptom: what you observe", "Triệu chứng là"),
                   ("Mechanism: how it happened", "Cơ chế là"),
                   ("Root cause: controllable, with evidence", "Nguyên nhân gốc là")],
        "example": "Blurry image = the symptom. A wrong spacer might be the cause — not confirmed until it's "
                   "tested.",
        "example_cue": "Trên chuyền của Lakshmi",
        "script": "Đây là ý chính. Root Cause Analysis là điều tra dựa trên bằng chứng về lý do sự việc "
                  "sai. Nó tách ba thứ. Triệu chứng là điều bạn thấy. Cơ chế là cách nó xảy ra. Nguyên nhân "
                  "gốc là điều kiện bạn kiểm soát được, có bằng chứng. Trên chuyền của Lakshmi, ảnh mờ là "
                  "triệu chứng. Miếng đệm sai có thể là nguyên nhân. Nhưng chưa gì được xác nhận cho đến "
                  "khi thử. Nó nằm ở đâu?",
    },
    {
        "key": "p02", "num": 2, "title": "RCA in the Quality System",
        "points": [("Detect a deviation", "Đầu tiên, bạn phát hiện"),
                   ("Contain to protect the customer", "Rồi bạn khoanh vùng"),
                   ("Investigate with real data", "Tiếp theo, bạn điều tra"),
                   ("Correct, then verify over time", "Bạn khắc phục các nguyên nhân")],
        "example": "A successful sort protects the customer — it doesn't prove the cause is gone.",
        "example_cue": "Sàng lọc thành công",
        "script": "RCA là một mắt xích trong vòng kín. Đầu tiên, bạn phát hiện sai lệch. Rồi bạn khoanh "
                  "vùng nó, bảo vệ khách hàng. Tiếp theo, bạn điều tra bằng dữ liệu thật. Bạn khắc phục các "
                  "nguyên nhân đã xác minh, và kiểm chứng kết quả lâu dài. Nó đi cùng QRQC, FMEA, kế hoạch "
                  "kiểm soát và Poka Yoke. Đây là điểm then chốt. Sàng lọc thành công bảo vệ khách hàng. "
                  "Nhưng nó có chứng minh nguyên nhân đã hết? Hoàn toàn không.",
    },
    {
        "key": "p03", "num": 3, "title": "Define: 5W2H & Is / Is Not",
        "points": [("Sharp, measurable problem", "bắt đầu bằng một vấn đề rõ ràng"),
                   ("5W2H captures the facts", "Dùng 5W2H"),
                   ("Is / Is Not: where it occurs, and doesn't", "gọi là Là, Không phải")],
        "example": "Line 3: 36 of 1,200 cameras failed focus after the 10:00 changeover. Line 2, another "
                   "fixture: none.",
        "example_cue": "Lakshmi mô tả rất rõ",
        "script": "Mỗi RCA tốt bắt đầu bằng một vấn đề rõ ràng, đo được. Dùng 5W2H để ghi lại dữ kiện. Rồi "
                  "thêm một phép so sánh mạnh, gọi là Là, Không phải. Vấn đề xảy ra ở đâu, và không xảy ra "
                  "ở đâu? Lakshmi mô tả rất rõ. Ở chuyền số ba, ba mươi sáu trên một nghìn hai trăm camera "
                  "hỏng lấy nét. Nó bắt đầu sau lần chuyển đổi lúc mười giờ. Chuyền số hai, dùng đồ gá "
                  "khác, không có lỗi nào. Phép so sánh đó cho bạn biết gì?",
    },
    {
        "key": "p04", "num": 4, "title": "Evidence & Traceability",
        "points": [("Gather evidence before changing settings", "thu thập bằng chứng"),
                   ("Keep failed and known-good samples", "Giữ lại hàng lỗi"),
                   ("Pull MES records, test logs, alarms", "Lấy dữ liệu MES"),
                   ("Record every recent change", "Ghi mọi thay đổi gần đây"),
                   ("Check gauge calibration", "Và xác nhận dụng cụ đo")],
        "example": "Lakshmi bagged ten failed and ten good cameras before anyone touched the fixture.",
        "example_cue": "Lakshmi cất mười",
        "script": "Nó chỉ vào lần chuyển đổi. Nhưng trước hết, thu thập bằng chứng, trước khi ai đổi thông "
                  "số. Giữ lại hàng lỗi và mẫu tốt đã biết. Lấy dữ liệu MES, nhật ký kiểm tra và cảnh báo "
                  "máy. Ghi mọi thay đổi gần đây, về dụng cụ, phần mềm máy, công thức và lô vật liệu. Và "
                  "xác nhận dụng cụ đo đã hiệu chuẩn trước khi tin chênh lệch nhỏ. Lakshmi cất mười camera "
                  "lỗi và mười camera tốt. Kỹ sư khác có lặp lại kết quả từ bằng chứng của bạn được không?",
    },
    {
        "key": "p05", "num": 5, "title": "Pareto: Pick Your Battle",
        "points": [("Rank by count, cost or risk", "Xếp hạng các loại lỗi"),
                   ("Sort and add the running %", "Sắp xếp chúng"),
                   ("Split the top one by shift, station, supplier", "Rồi tách loại đứng đầu"),
                   ("Severe risks jump the queue", "Rủi ro an toàn")],
        "example": "Wrong PCB 40 · missing screw 25 · focus 20 · label 10 · other 5 → top three = 85%.",
        "example_cue": "Trên chuyền của Lakshmi, ba",
        "script": "Khi gặp nhiều vấn đề, Pareto giúp bạn chọn. Xếp hạng các loại lỗi theo số lượng, chi phí "
                  "hoặc rủi ro. Sắp xếp chúng, và cộng dồn phần trăm. Thường vài nguyên nhân gây ra phần "
                  "lớn tổn thất. Trên chuyền của Lakshmi, ba loại lỗi chiếm tám mươi lăm phần trăm. Rồi "
                  "tách loại đứng đầu theo ca, trạm hoặc nhà cung cấp. Nhưng lưu ý. Rủi ro an toàn hay "
                  "khách hàng nghiêm trọng luôn được ưu tiên, dù xếp hạng nào. Vậy đào sâu thế nào?",
    },
    {
        "key": "p06", "num": 6, "title": "5 Why: Test the Chain",
        "points": [("Five isn't a rule", "Năm lần không phải quy tắc"),
                   ("Evidence for every link", "Mỗi mắt xích cần bằng chứng"),
                   ("Branch when there's more than one cause", "Rẽ nhánh khi"),
                   ("Never stop at 'operator error'", "Đừng bao giờ dừng ở lỗi người vận hành")],
        "example": "Missing screw → cycle finished without confirming it → torque signal not linked to MES.",
        "example_cue": "Lấy ví dụ thiếu vít",
        "script": "Dùng năm tại sao, nhưng coi nó là chuỗi nhận định cần kiểm tra. Năm lần không phải quy "
                  "tắc. Mỗi mắt xích cần bằng chứng. Rẽ nhánh khi có hơn một nguyên nhân. Đừng bao giờ dừng "
                  "ở lỗi người vận hành, hay thiếu đào tạo. Hỏi điều gì trong thiết kế công việc đã cho "
                  "phép nó. Lấy ví dụ thiếu vít. Trạm cho chu kỳ kết thúc mà không xác nhận vít. Tại sao? "
                  "Tín hiệu lực siết chưa nối với MES. Câu chuyện hợp lý chưa phải bằng chứng. Bạn đã xem "
                  "nhật ký chưa?",
    },
    {
        "key": "p07", "num": 7, "title": "Fishbone & the 6M",
        "points": [("Fishbone = Ishikawa diagram", "Biểu đồ xương cá, hay Ishikawa"),
                   ("People · machine · method", "Con người, máy, phương pháp"),
                   ("Material · measurement · environment", "vật liệu, đo lường và môi trường"),
                   ("It doesn't prove which cause is true", "Xương cá không chứng minh")],
        "example": "Lakshmi's fishbone: fixture wear, wrong recipe, lens tolerance, tester repeatability, "
                   "handling, heat.",
        "example_cue": "Nhóm của Lakshmi đã điền vào",
        "script": "Biểu đồ xương cá, hay Ishikawa, sắp xếp ý tưởng của bạn. Nó có sáu nhánh. Con người, "
                  "máy, phương pháp, vật liệu, đo lường và môi trường. Nhóm của Lakshmi đã điền vào. Đồ gá "
                  "mòn, công thức sai, dung sai ống kính, độ lặp máy kiểm tra, thao tác, và nhiệt. Danh "
                  "sách nghi vấn rất tốt. Nhưng đây là điểm then chốt. Xương cá không chứng minh nguyên "
                  "nhân nào đúng. Với mỗi nhánh, bạn viết phép thử để xác nhận hay loại bỏ nó. Điều gì đã "
                  "thay đổi?",
    },
    {
        "key": "p08", "num": 8, "title": "Change Analysis & Fault Trees",
        "points": [("Change analysis: failing vs last stable", "Đó là phân tích thay đổi"),
                   ("Fault tree: work back with AND / OR", "dùng cây lỗi"),
                   ("Together ≠ cause", "Hai việc xảy ra cùng lúc")],
        "example": "No picture escapes only if the firmware is wrong AND the interlock is missing.",
        "example_cue": "Đầu ghi hình lọt ra",
        "script": "Đó là phân tích thay đổi. Bạn so sánh tình trạng lỗi với tình trạng ổn định gần nhất, và "
                  "liệt kê mọi thay đổi ở giữa. Với vấn đề phức tạp, dùng cây lỗi. Nó đi ngược từ sự cố, "
                  "theo kiểu và, hoặc. Đầu ghi hình lọt ra mà không có hình chỉ khi phần mềm sai, và thiếu "
                  "khóa liên động. Nhưng cẩn thận. Hai việc xảy ra cùng lúc không có nghĩa việc này gây ra "
                  "việc kia. Vậy chứng minh thế nào?",
    },
    {
        "key": "p09", "num": 9, "title": "Test Your Hypothesis",
        "points": [("Write a prediction", "Viết ra một dự đoán"),
                   ("One factor at a time, or a DOE", "Đổi từng yếu tố một"),
                   ("Enough samples, repeated", "Dùng đủ mẫu"),
                   ("Check the gauge first", "cô kiểm tra dụng cụ đo trước")],
        "example": "Approved vs suspect spacers, with the same camera, recipe and room.",
        "example_cue": "Lakshmi so sánh miếng đệm đạt",
        "script": "Viết ra một dự đoán. Nếu miếng đệm sai, lỗi lấy nét sẽ tăng. Rồi thử nó. Đổi từng yếu tố "
                  "một, hoặc dùng thí nghiệm có kế hoạch, gọi là DOE, khi các yếu tố tương tác. Dùng đủ "
                  "mẫu, và lặp lại phép thử. Lakshmi so sánh miếng đệm đạt và miếng đệm nghi vấn, cùng "
                  "camera, công thức và phòng. Và cô kiểm tra dụng cụ đo trước. Nếu phép đo dao động nhiều, "
                  "cả chênh lệch thật cũng bị che. Sẵn sàng khắc phục chưa?",
    },
    {
        "key": "p10", "num": 10, "title": "Contain vs Correct vs Prevent",
        "points": [("Contain: protect the customer now", "Ngăn chặn bảo vệ"),
                   ("Correct: remove the verified cause", "Hành động khắc phục loại bỏ"),
                   ("Prevent: spread to similar lines", "Và hành động phòng ngừa"),
                   ("Fix the escape cause too", "Sửa cả nguyên nhân lọt lỗi")],
        "example": "Wrong board: scan the held stock → add an MES match → copy it to other variants.",
        "example_cue": "Với bo mạch sai",
        "script": "Tách riêng ba hành động. Ngăn chặn bảo vệ khách hàng ngay bây giờ. Hành động khắc phục "
                  "loại bỏ nguyên nhân đã xác minh. Và hành động phòng ngừa lan bài học sang chuyền tương "
                  "tự. Sửa cả nguyên nhân lọt lỗi, bằng khóa liên động hay kiểm tra có mặt. Với bo mạch "
                  "sai, bạn quét hàng đang giữ. Rồi thêm đối chiếu MES, và áp dụng cho các biến thể khác. "
                  "Một quy tắc. Đừng bao giờ thả hàng giữ chỉ vì đã đặt bản sửa. Làm sao để nó bền?",
    },
    {
        "key": "p11", "num": 11, "title": "Link to FMEA & Poka Yoke",
        "points": [("Link each cause to a failure mode", "Gắn mỗi nguyên nhân đã xác nhận"),
                   ("Update the control plan", "Cập nhật kế hoạch kiểm soát"),
                   ("Validate Poka Yoke: good, bad, borderline", "Xác nhận mọi Poka Yoke"),
                   ("Update SOP, training, audits", "Rồi cập nhật SOP")],
        "example": "Ask: does the new control prevent the error, detect it, or only make it visible?",
        "example_cue": "Biện pháp mới ngăn lỗi",
        "script": "Đưa điều đã học trở lại hệ thống. Gắn mỗi nguyên nhân đã xác nhận với một dạng lỗi trong "
                  "FMEA, và đánh giá lại rủi ro. Cập nhật kế hoạch kiểm soát, với phương pháp, cách phản "
                  "ứng và người phụ trách. Xác nhận mọi Poka Yoke bằng mẫu tốt, mẫu lỗi và mẫu biên. Rồi "
                  "cập nhật SOP, đào tạo và câu hỏi đánh giá. Tự hỏi một câu. Biện pháp mới ngăn lỗi, phát "
                  "hiện lỗi, hay chỉ làm lỗi dễ thấy?",
    },
    {
        "key": "p12", "num": 12, "title": "RCA Metrics",
        "points": [("Don't count closed forms as success", "Đừng nhận thành công"),
                   ("Defect rate ≠ first pass yield", "Theo dõi tỷ lệ lỗi"),
                   ("Track repeats after closure", "Theo dõi tần suất"),
                   ("Cost and payback", "Nó tốn bao nhiêu")],
        "example": "60 → 12 defects per 20,000: an 80% cut. ₹90,000 control saving ₹15,000/month = 6-month "
                   "payback.",
        "example_cue": "Biện pháp giảm tám mươi",
        "script": "Đo cả chất lượng các cuộc điều tra, lẫn tác động kinh doanh. Đừng nhận thành công chỉ vì "
                  "đã đóng một biểu mẫu. Theo dõi tỷ lệ lỗi, và tỷ lệ đạt lần đầu, nhưng đừng lẫn chúng. "
                  "Theo dõi tần suất vấn đề quay lại sau khi đóng. Biện pháp giảm tám mươi phần trăm lỗi "
                  "nghe rất hay. Nó tốn bao nhiêu, và bao lâu thì hoàn vốn? Biện pháp của Lakshmi hoàn vốn "
                  "sau sáu tháng. Giờ là toàn bộ trường hợp của cô.",
    },
    {
        "key": "p13", "num": 13, "title": "Case Study: Focus Failure",
        "points": [("Held every camera since the last good first-off", "Lakshmi giữ lại mọi camera"),
                   ("Four suspects: spacer, recipe, seating, tester", "Nhóm cô liệt kê bốn"),
                   ("Measured, compared logs, cross-over test", "Họ đo miếng đệm"),
                   ("Keyed spacer + fixture scan linked to recipe", "Cách sửa là miếng đệm có khóa")],
        "example": "Swapping spacers moved the failures. Swapping testers didn't. That was the proof.",
        "example_cue": "Đổi miếng đệm thì lỗi",
        "script": "Lakshmi giữ lại mọi camera kể từ sản phẩm đầu tiên được duyệt gần nhất. Nhóm cô liệt kê "
                  "bốn nghi vấn. Độ dày miếng đệm, công thức không khớp, lắp ống kính, và máy kiểm tra bị "
                  "trôi. Họ đo miếng đệm, so nhật ký, và chạy phép thử hoán đổi. Đổi miếng đệm thì lỗi "
                  "chuyển theo. Đổi máy kiểm tra thì không. Giờ họ có bằng chứng. Cách sửa là miếng đệm có "
                  "khóa định vị, và quét đồ gá gắn với công thức. Bạn sẽ cần bằng chứng gì?",
    },
    {
        "key": "p14", "num": 14, "title": "Two More Cases: SMT & Label",
        "points": [("Board line: wrong component placed", "Ở chuyền bo mạch"),
                   ("Fix: feeder interlock against the BOM", "Cách sửa là khóa liên động"),
                   ("Packing: carton label ≠ device", "Ở khâu đóng gói"),
                   ("Fix: box can't close until all match", "Cách sửa đó chặn")],
        "example": "Both fixes were challenge-tested before closure.",
        "example_cue": "Cả hai cách sửa",
        "script": "Hai trường hợp ngắn hơn cho thấy cùng quy luật. Ở chuyền bo mạch, một linh kiện sai đã "
                  "được gắn. Nhóm so sánh danh mục vật tư, cài đặt bộ cấp liệu, mã vạch cuộn linh kiện và "
                  "ảnh AOI. Cách sửa là khóa liên động bộ cấp liệu theo danh mục. Ở khâu đóng gói, nhãn "
                  "thùng không khớp thiết bị. Cách sửa đó chặn đóng thùng cho đến khi số sê-ri, SKU và nhãn "
                  "đều khớp. Cả hai cách sửa đều được thử thách. Bạn chứng minh được đã tìm thấy mọi sản "
                  "phẩm nghi vấn không?",
    },
    {
        "key": "p15", "num": 15, "title": "90-Day Deployment",
        "points": [("Days 1–30: triggers, roles, forms, pilots", "Trong ba mươi ngày đầu"),
                   ("Days 31–60: train, investigate", "Trong ba mươi ngày tiếp"),
                   ("Days 61–90: audit, update FMEA, expand", "Trong ba mươi ngày cuối"),
                   ("Closure: reconciled, verified, tested", "Trước khi đóng vấn đề")],
        "example": "Make RCA a routine, not a one-time workshop.",
        "example_cue": "Biến RCA thành nếp",
        "script": "Biến RCA thành nếp, không phải hội thảo một lần. Trong ba mươi ngày đầu, định rõ điều "
                  "kiện kích hoạt, vai trò, biểu mẫu và khu thí điểm. Trong ba mươi ngày tiếp, đào tạo "
                  "nhóm, chạy điều tra thật. Trong ba mươi ngày cuối, đánh giá kết quả, cập nhật FMEA, kế "
                  "hoạch kiểm soát, rồi mở rộng. Trước khi đóng vấn đề, kiểm tra. Đã đối soát ngăn chặn "
                  "chưa? Nguyên nhân đã xác minh, hành động đã thử chưa? Chứng minh nguyên nhân, rồi phòng "
                  "ngừa.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "flow", "items": [
        {"label": "Symptom", "sub": "A blurry image", "icon": "camera", "tone": "bad"},
        {"label": "Mechanism", "sub": "How it happened", "icon": "gear"},
        {"label": "Root cause", "sub": "A wrong spacer? Test it first", "icon": "search"}]},
    "p02": {"type": "flow", "items": [
        {"label": "Detect", "icon": "sensor"}, {"label": "Contain", "icon": "lock"},
        {"label": "Investigate with data", "icon": "search"},
        {"label": "Correct, verify over time", "icon": "check", "tone": "good"}]},
    "p03": {"type": "compare", "before": {"label": "Line 3", "value": 36}, "after": {"label": "Line 2", "value": 0},
            "unit": "focus failures after the changeover (Line 2 has another fixture)",
            "note": "Is / Is Not points at the fixture", "with": "example"},
    "p04": {"type": "icons", "items": [
        {"label": "Evidence first", "icon": "search"}, {"label": "Failed + good samples", "icon": "box"},
        {"label": "Logs and alarms", "icon": "clipboard"}, {"label": "Recent changes", "icon": "sequence"},
        {"label": "Calibration", "icon": "scale"}]},
    "p05": {"type": "bars", "label": "", "note": "Top three = 85% of defects", "items": [
        {"label": "Wrong PCB", "value": 40, "tone": "bad", "with": "example"},
        {"label": "Missing screw", "value": 25, "tone": "bad", "with": "example"},
        {"label": "Focus", "value": 20, "tone": "bad", "with": "example"},
        {"label": "Label", "value": 10, "with": "example"},
        {"label": "Other", "value": 5, "with": "example"}]},
    "p06": {"type": "icons", "items": [
        {"label": "Five isn't a rule", "icon": "count"}, {"label": "Evidence per link", "icon": "search"},
        {"label": "Branch when needed", "icon": "sequence"}, {"label": "Never 'operator error'", "icon": "cross", "tone": "bad"}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "A missing screw", "icon": "screw", "tone": "bad", "with": "example"},
            {"label": "Why? The cycle finished anyway", "icon": "sequence", "with": "example"},
            {"label": "Why? Torque not linked to MES", "icon": "chip", "with": "example"}]}},
    "p07": {"type": "icons", "items": [
        {"label": "People", "sub": "Handling", "icon": "person", "with": 1},
        {"label": "Machine", "sub": "Fixture wear", "icon": "gear", "with": 1},
        {"label": "Method", "sub": "Wrong recipe", "icon": "clipboard", "with": 1},
        {"label": "Material", "sub": "Lens tolerance", "icon": "box", "with": 2},
        {"label": "Measurement", "sub": "Tester repeatability", "icon": "scale", "with": 2},
        {"label": "Environment", "sub": "Heat", "icon": "wave", "with": 2}]},
    "p08": {"type": "icons", "items": [
        {"label": "Change analysis", "sub": "Failing vs last stable", "icon": "sequence", "with": 0},
        {"label": "Fault tree", "sub": "AND / OR, worked backward", "icon": "gear", "with": 1}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Firmware is wrong", "icon": "chip", "tone": "bad", "with": "example"},
            {"label": "AND the interlock is missing", "icon": "lock", "tone": "bad", "with": "example"},
            {"label": "A no-picture unit escapes", "icon": "box", "tone": "bad", "with": "example"}]}},
    "p09": {"type": "icons", "items": [
        {"label": "Write a prediction", "icon": "clipboard"}, {"label": "One factor, or a DOE", "icon": "gear"},
        {"label": "Enough samples", "icon": "stack"}, {"label": "Check the gauge", "icon": "scale"}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Suspect spacer", "sub": "Same camera, recipe, room", "icon": "shape"},
            {"label": "Approved spacer", "sub": "Same camera, recipe, room", "icon": "shape"}]}},
    "p10": {"type": "flow", "items": [
        {"label": "Contain", "sub": "Scan the held stock", "icon": "lock"},
        {"label": "Correct", "sub": "Add an MES match", "icon": "barcode"},
        {"label": "Prevent", "sub": "Copy it to other variants", "icon": "sequence", "tone": "good"}]},
    "p11": {"type": "icons", "items": [
        {"label": "FMEA", "icon": "clipboard"}, {"label": "Control plan", "icon": "shield"},
        {"label": "Validate Poka Yoke", "icon": "test"}, {"label": "SOP, training, audits", "icon": "person"}],
        "then": {"type": "ladder", "top": "BEST", "bottom": "WEAKEST", "with": "example", "items": [
            {"label": "Prevents the error", "icon": "key", "with": "example"},
            {"label": "Detects it", "icon": "sensor", "with": "example"},
            {"label": "Only makes it visible", "icon": "search", "with": "example"}]}},
    "p12": {"type": "icons", "items": [
        {"label": "Closed form ≠ success", "icon": "cross", "tone": "bad"},
        {"label": "Defect rate vs FPY", "icon": "chartUp"},
        {"label": "Repeats after closure", "icon": "sequence"}, {"label": "Cost and payback", "icon": "calendar"}],
        "then": {"type": "compare", "before": {"label": "Before", "value": 60}, "after": {"label": "After", "value": 12},
                 "unit": "defects per 20,000 cameras", "note": "80% fewer, 6-month payback", "with": "example"}},
    "p13": {"type": "flow", "items": [
        {"label": "Hold since the last good first-off", "icon": "lock"},
        {"label": "Four suspects listed", "icon": "search"},
        {"label": "Cross-over test", "sub": "Spacers moved it; testers didn't", "icon": "test"},
        {"label": "Keyed spacer + fixture scan", "icon": "key", "tone": "good"}]},
    "p14": {"type": "icons", "items": [
        {"label": "Wrong component", "sub": "Board line", "icon": "chip", "tone": "bad"},
        {"label": "Feeder interlock", "sub": "Checked against the BOM", "icon": "lock", "tone": "good"},
        {"label": "Label ≠ device", "sub": "Packing", "icon": "label", "tone": "bad"},
        {"label": "Box can't close", "sub": "Until all three match", "icon": "box", "tone": "good"}]},
    "p15": {"type": "timeline", "items": [
        {"label": "Triggers, roles, forms, pilots", "sub": "Days 1–30", "icon": "clipboard", "with": 0},
        {"label": "Train, run real investigations", "sub": "31–60", "icon": "person", "with": 1},
        {"label": "Audit, update FMEA, expand", "sub": "61–90", "icon": "chartUp", "with": 2}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p07",
        "question": "A team's fishbone diagram lists six possible causes. What does it prove?",
        "options": ["The biggest branch is the root cause", "Nothing yet — each cause must be tested",
                    "All six causes are true"],
        "correct": 1,
        "explanation": "A fishbone organizes hypotheses. It proves nothing until each candidate is confirmed or "
                       "rejected by a test.",
        "q_script": "Kiểm tra nhanh. Xương cá của một nhóm ghi sáu nguyên nhân có thể. Nó chứng minh gì? Nghĩ "
                    "vài giây nhé.",
        "a_script": "Chưa gì. Xương cá là danh sách giả thuyết. Mỗi giả thuyết phải được thử trước khi gọi là "
                    "nguyên nhân.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "A wrong-PCB defect is found. The new MES interlock has been ordered but isn't installed. "
                    "Can the held WIP be released?",
        "options": ["Yes — the fix is on its way", "No — release only after screening and authorized disposition",
                    "Yes, if the operator is retrained", "Yes, if the next shift is told"],
        "correct": 1,
        "explanation": "Ordering a fix doesn't protect the customer. Held stock is released only after it's "
                       "screened and dispositioned through the Quality process.",
        "q_script": "Thêm một câu, lần này là tình huống. Phát hiện lỗi bo mạch sai. Khóa liên động mới đã "
                    "được đặt, nhưng chưa lắp. Có thả hàng đang giữ được không? Suy nghĩ nhé.",
        "a_script": "Không. Chỉ thả sau khi sàng lọc, và có quyết định được phép. Đặt bản sửa không bảo vệ "
                    "khách hàng.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
