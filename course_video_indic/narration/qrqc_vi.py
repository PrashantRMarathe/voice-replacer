"""qrqc in Vietnamese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Vietnamese neural female voice (vi-VN-HoaiMyNeural).

  bash tools/build_hindi.sh qrqc_vi --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "qr_vi"
NAME = "qrqc_vi"
LANG = "vi"
VOICE = "vi-VN-HoaiMyNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Vietnamese script for the voice. Longest first.
SPOKEN = {
    "Root Cause Analysis": "rút cốt a-na-li-xít",
    "QRQC": "quy e-rờ quy xê",
    "FMEA": "ép em-mờ e a",
    "5W2H": "năm vê-kép hai hát",
    "MES": "em-mờ e ét",
    "SKU": "ét ca u",
    "SOP": "ét ô pê",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Mười giờ. Máy ảnh bắt đầu trượt bài kiểm tra lấy nét. Có người đặt lại máy kiểm tra, và "
    "chuyền chạy tiếp. Đến trưa, cả một ca máy ảnh nghi lỗi đang về kho. Nghe quen không? "
    "Trong bài này, bạn sẽ học QRQC, kiểm soát chất lượng phản ứng nhanh. Bạn sẽ thấy cách "
    "phản ứng trong vài phút, bảo vệ khách hàng, mà vẫn tìm ra nguyên nhân thật. Cùng theo "
    "chân Farhan, trưởng nhóm chất lượng ở nhà máy máy ảnh."
)
OUTRO_SCRIPT = (
    "Vậy, ba điều cần nhớ. Phản ứng nhanh, nhưng có bằng chứng. Ngăn chặn trước, và đối chiếu "
    "từng sản phẩm nghi lỗi. Và chỉ đóng vấn đề khi cách sửa đã được chứng minh trong sản "
    "xuất thật. Việc của bạn tuần này. Viết ra ba mươi phút đầu trong kế hoạch phản ứng cho "
    "một lỗi nghiêm trọng. Làm tốt lắm khi hoàn thành bài này. Tiếp theo, bạn sẽ đi sâu vào "
    "Root Cause Analysis."
)

# Each page: title, 2-5 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What QRQC Is",
        "points": [("Detect it and make it visible", "Bạn phát hiện"),
                   ("Contain it to protect the customer", "Bạn ngăn chặn nó"),
                   ("Find the cause with facts, prove the fix", "Rồi bạn tìm nguyên nhân"),
                   ("Speed never replaces evidence", "Tốc độ quan trọng")],
        "example": "Line 4: QRQC starts by isolating the work order — not by resetting the tester.",
        "example_cue": "Ở Chuyền bốn của Farhan",
        "script": "Đây là ý chính. QRQC là kiểm soát chất lượng phản ứng nhanh. Đó là cách phản ứng có kỷ "
                  "luật với vấn đề. Bạn phát hiện và làm nó hiện rõ. Bạn ngăn chặn nó, để bảo vệ khách "
                  "hàng. Rồi bạn tìm nguyên nhân bằng dữ kiện, và chứng minh cách sửa hiệu quả. Tốc độ quan "
                  "trọng, nhưng không thay thế bằng chứng. Ở Chuyền bốn của Farhan, QRQC bắt đầu bằng cách "
                  "cách ly lệnh sản xuất. Không phải đặt lại máy kiểm tra. Vậy điều gì đứng sau cách làm "
                  "này?",
    },
    {
        "key": "p02", "num": 2, "title": "Core Principles",
        "points": [("Real place, real parts", "Đến tận nơi"),
                   ("Verified facts, never blame", "Dùng dữ kiện đã kiểm chứng"),
                   ("React at once to customer or safety risk", "Phản ứng ngay"),
                   ("Containment ≠ permanent fix", "Và tách ngăn chặn tạm thời")],
        "example": "Farhan's huddle starts with the failed camera on the table, next to its records.",
        "example_cue": "Buổi họp nhanh của Farhan",
        "script": "QRQC ra đời trong ngành cung ứng ô tô. Nó dựa trên vài nguyên tắc. Đến tận nơi, và xem "
                  "linh kiện thật. Dùng dữ kiện đã kiểm chứng, không ý kiến hay đổ lỗi. Phản ứng ngay với "
                  "mọi rủi ro cho khách hàng hay an toàn. Và tách ngăn chặn tạm thời khỏi cách sửa lâu dài. "
                  "Buổi họp nhanh của Farhan bắt đầu với máy ảnh lỗi trên bàn, cạnh hồ sơ của nó. Bạn sẽ "
                  "đặt gì lên bàn?",
    },
    {
        "key": "p03", "num": 3, "title": "Three Escalation Levels",
        "points": [("Level 1: line or shift reacts", "Ở cấp một"),
                   ("Level 2: cross-functional team", "Ở cấp hai"),
                   ("Level 3: plant leaders, customer", "Ở cấp ba"),
                   ("Escalate at once: safety, repeat escape", "Báo lên ngay")],
        "example": "Your site sets the escalation timings, based on risk.",
        "example_cue": "Nhà máy của bạn đặt thời hạn",
        "script": "Một hệ thống QRQC tốt có ba cấp. Ở cấp một, chuyền hoặc ca phát hiện vấn đề, dừng hoặc "
                  "tách riêng, và ghi bằng chứng. Ở cấp hai, một nhóm liên phòng ban điều tra và hành động. "
                  "Ở cấp ba, lãnh đạo nhà máy thêm nguồn lực, hoặc làm việc với khách hàng. Báo lên ngay "
                  "khi có rủi ro an toàn, hoặc lỗi lọt lặp lại. Nhà máy của bạn đặt thời hạn, theo rủi ro. "
                  "Vậy những phút đầu diễn ra thế nào?",
    },
    {
        "key": "p04", "num": 4, "title": "The First 30 Minutes",
        "points": [("0–5 min: detect, find station & lot, isolate", "Trong năm phút đầu"),
                   ("Then: tell lead & Quality, keep samples", "Tiếp theo, báo trưởng ca"),
                   ("Then: find the last known good point", "Rồi tìm điểm tốt cuối cùng"),
                   ("By 30 min: quarantine, record, assign", "Trước ba mươi phút")],
        "example": "Never restart a critical process on a verbal okay.",
        "example_cue": "đừng bao giờ chạy lại quy trình quan trọng",
        "script": "Nửa giờ đầu định hướng mọi việc. Trong năm phút đầu, phát hiện, tìm trạm và lô, rồi dừng "
                  "hoặc cách ly dòng chảy. Tiếp theo, báo trưởng ca và bộ phận Chất lượng, giữ lại mẫu lỗi "
                  "và mẫu tốt. Rồi tìm điểm tốt cuối cùng. Trước ba mươi phút, cách ly hàng nghi lỗi, ghi "
                  "số lượng và người phụ trách. Và đừng bao giờ chạy lại quy trình quan trọng chỉ vì một "
                  "lời đồng ý miệng. Cuộc gọi đầu tiên của bạn là gì?",
    },
    {
        "key": "p05", "num": 5, "title": "5W2H: Define the Problem",
        "points": [("What, where, when, who", "Cái gì hỏng, ở đâu"),
                   ("How detected, how many", "phát hiện thế nào"),
                   ("Confirmed rejects vs suspect population", "Tách hàng lỗi đã xác nhận")],
        "example": "Line 4: 24 of 800 cameras failed focus between 10:00 and noon, right after a lens "
                   "fixture changeover.",
        "example_cue": "Ở Chuyền bốn, hai mươi bốn",
        "script": "Mô tả vấn đề sắc bén giúp bạn không đuổi theo sai hướng. Dùng 5W2H. Cái gì hỏng, ở đâu, "
                  "khi nào, ai thấy, phát hiện thế nào, và bao nhiêu. Tách hàng lỗi đã xác nhận khỏi nhóm "
                  "nghi lỗi. Đây là mô tả của Farhan. Ở Chuyền bốn, hai mươi bốn trên tám trăm máy ảnh lỗi "
                  "lấy nét sáng hôm đó. Lỗi bắt đầu ngay sau khi đổi đồ gá ống kính. Thấy chưa, nó đã chỉ "
                  "về một hướng. Nhưng trước hết, hàng nghi lỗi thì sao?",
    },
    {
        "key": "p06", "num": 6, "title": "Containment & Reconciliation",
        "points": [("Find the suspect scope", "Xác định phạm vi nghi lỗi"),
                   ("Hold it: physically and in the system", "Giữ hàng đó lại"),
                   ("Screen based on risk", "Sàng lọc theo rủi ro"),
                   ("Reconcile every unit", "Rồi đối chiếu từng sản phẩm")],
        "example": "2,000 suspect cameras: screened good + failed + waiting must add up exactly. No unit may "
                   "disappear.",
        "example_cue": "Farhan có hai nghìn",
        "script": "Ngăn chặn là rào chắn, không phải cách chữa. Xác định phạm vi nghi lỗi theo số sê-ri, "
                  "lệnh sản xuất và ca. Giữ hàng đó lại, cả thực tế lẫn trên hệ thống. Sàng lọc theo rủi "
                  "ro. Rồi đối chiếu từng sản phẩm. Farhan có hai nghìn máy ảnh nghi lỗi. Phần lớn đạt, một "
                  "số lỗi, số còn lại vẫn chờ. Các con số phải khớp chính xác. Không sản phẩm nào được biến "
                  "mất. Vậy nhóm theo dõi tất cả ở đâu?",
    },
    {
        "key": "p07", "num": 7, "title": "The QRQC Board & Huddle",
        "points": [("Risk, containment, cause, action, owner, date", "Mỗi vấn đề ghi"),
                   ("Red open · amber verifying · green proven", "Dùng màu đỏ cho đang mở"),
                   ("Bring real samples and trend charts", "Mang mẫu thật"),
                   ("Nothing 'done' without proof", "coi chừng họp cho có")],
        "example": "Farhan's 15-minute huddle: new problems, then containment, then actions and escalations.",
        "example_cue": "Farhan họp nhanh mười lăm phút",
        "script": "Bảng QRQC là trung tâm điều khiển của bạn. Mỗi vấn đề ghi rủi ro, ngăn chặn, nguyên "
                  "nhân, hành động, người phụ trách và hạn chót. Dùng màu đỏ cho đang mở, vàng cho đang "
                  "kiểm chứng, và xanh chỉ khi đóng đã chứng minh. Farhan họp nhanh mười lăm phút tại bảng "
                  "mỗi ca. Vấn đề mới trước, rồi ngăn chặn, rồi hành động và báo cáo lên. Mang mẫu thật và "
                  "biểu đồ xu hướng. Và coi chừng họp cho có. Có gì ghi xong mà không có bằng chứng không?",
    },
    {
        "key": "p08", "num": 8, "title": "Root Cause with Evidence",
        "points": [("Five whys = a hypothesis, not proof", "Chuỗi năm câu hỏi tại sao"),
                   ("Reproduce the failure safely", "Tái tạo lỗi"),
                   ("Brainstorm across the 6M", "Động não nguyên nhân về"),
                   ("Happened · escaped · system allowed", "Tìm ba nguyên nhân")],
        "example": "A fishbone alone isn't enough: each competing idea has to be tested.",
        "example_cue": "Rồi kiểm tra các giả thuyết",
        "script": "Giờ hãy tìm nguyên nhân gốc, bằng bằng chứng. Chuỗi năm câu hỏi tại sao là giả thuyết, "
                  "chưa phải bằng chứng. Tái tạo lỗi một cách an toàn nếu được. Động não nguyên nhân về con "
                  "người, máy, phương pháp, vật liệu, đo lường và môi trường. Rồi kiểm tra các giả thuyết. "
                  "Tìm ba nguyên nhân. Vì sao nó xảy ra, vì sao nó lọt, và hệ thống nào cho phép cả hai. "
                  "Bạn thấy vì sao chỉ biểu đồ xương cá là chưa đủ?",
    },
    {
        "key": "p09", "num": 9, "title": "Corrective Action & Change Control",
        "points": [("Fix how it happened and how it escaped", "Xử lý cả"),
                   ("Engineered controls over reminders", "Ưu tiên kiểm soát kỹ thuật"),
                   ("Check cycle time, safety, false rejects", "Kiểm tra ảnh hưởng"),
                   ("Update FMEA, SOP, training", "Rồi cập nhật FMEA")],
        "example": "A verbal 'check the fixture' became a scan: each fixture linked to its approved recipe.",
        "example_cue": "Ở chuyền của Farhan",
        "script": "Giờ hãy sửa từng nguyên nhân đã kiểm chứng. Xử lý cả việc nó xảy ra, lẫn việc nó lọt. Ưu "
                  "tiên kiểm soát kỹ thuật, như đồ gá có khóa và khóa liên động quét mã, hơn lời nhắc. Kiểm "
                  "tra ảnh hưởng đến thời gian chu kỳ, an toàn và loại nhầm. Rồi cập nhật FMEA, SOP và đào "
                  "tạo. Ở chuyền của Farhan, lời dặn kiểm tra đồ gá đã thành bước quét mã. Mỗi đồ gá giờ "
                  "gắn với công thức đã duyệt. Vậy khi nào bạn được đóng?",
    },
    {
        "key": "p10", "num": 10, "title": "Closure Criteria",
        "points": [("Installed ≠ proven", "Lắp cách sửa"),
                   ("Challenge: good, bad, borderline parts", "hãy thử nó với mẫu tốt"),
                   ("Across shifts, models, changeovers", "Kiểm tra qua các ca"),
                   ("Every suspect unit decided, then sign-off", "Bảo đảm mọi sản phẩm nghi lỗi")],
        "example": "Farhan's rule: ten production days with no repeat before the board turns green.",
        "example_cue": "Farhan chờ mười",
        "script": "Đây là cái bẫy. Lắp cách sửa không giống chứng minh nó. Để đóng, hãy thử nó với mẫu tốt, "
                  "mẫu xấu và mẫu sát ngưỡng. Kiểm tra qua các ca, các mẫu máy và các lần chuyển đổi. Theo "
                  "dõi tái diễn và tỷ lệ đạt trong một thời gian định sẵn. Bảo đảm mọi sản phẩm nghi lỗi "
                  "đều có quyết định. Rồi Chất lượng và người phụ trách ký duyệt. Farhan chờ mười ngày sản "
                  "xuất không tái diễn. Chỉ khi đó bảng mới chuyển xanh. Bạn đo tất cả bằng cách nào?",
    },
    {
        "key": "p11", "num": 11, "title": "QRQC KPIs",
        "points": [("Response time: detection → containment", "Thời gian phản ứng tính"),
                   ("Containment coverage %", "Độ phủ ngăn chặn là"),
                   ("First pass yield and defect rate", "Theo dõi tỷ lệ đạt lần đầu"),
                   ("On-time action closure", "đo việc đóng hành động đúng hạn")],
        "example": "95% of suspect units found = not done: 5% are still out there.",
        "example_cue": "Nếu bạn tìm được",
        "script": "Dùng một bộ chỉ số cân bằng. Thời gian phản ứng tính từ lúc phát hiện đến lần ngăn chặn "
                  "hiệu quả đầu tiên. Độ phủ ngăn chặn là tỷ lệ hàng nghi lỗi bạn đã kiểm soát. Theo dõi tỷ "
                  "lệ đạt lần đầu và tỷ lệ lỗi. Và đo việc đóng hành động đúng hạn. Đây là điểm tinh tế. "
                  "Nếu bạn tìm được chín mươi lăm phần trăm hàng nghi lỗi, bạn chưa xong. Năm phần trăm vẫn "
                  "ở ngoài kia. Sẵn sàng cho tình huống của Farhan chưa?",
    },
    {
        "key": "p12", "num": 12, "title": "Case Study: Focus Failure",
        "points": [("24 of 800 fail focus vs < 0.5% normal", "Sau lần chuyển đổi"),
                   ("Hold work order + output since last good setup", "Farhan giữ lệnh sản xuất"),
                   ("Compare fixture, recipe, focus trend", "Nhóm so sánh"),
                   ("Test the recipe hypothesis", "Giả thuyết là")],
        "example": "The wrong focus recipe reproduced the failure on controlled samples. Only then was it "
                   "called the cause.",
        "example_cue": "Nên họ thử",
        "script": "Đây là toàn bộ câu chuyện. Sau lần chuyển đổi, hai mươi bốn trên tám trăm máy ảnh lỗi "
                  "lấy nét. Tỷ lệ thường là dưới nửa phần trăm. Farhan giữ lệnh sản xuất, và mọi thứ từ lần "
                  "cài đặt tốt cuối. Nhóm so sánh hồ sơ đồ gá, phiên bản công thức và xu hướng lấy nét. Giả "
                  "thuyết là sai công thức lấy nét. Nên họ thử trên mẫu có kiểm soát, và lỗi tái hiện. Chỉ "
                  "khi đó họ mới gọi nó là nguyên nhân. Nhóm của bạn có chờ không?",
    },
    {
        "key": "p13", "num": 13, "title": "Case Study: Label Mismatch",
        "points": [("Carton label ≠ device inside", "Một thùng đầu ghi hình"),
                   ("Hold the pallet, match every serial", "Nhóm giữ pallet lại"),
                   ("Trace scans and printer jobs", "Rồi họ truy vết"),
                   ("Force serial-to-SKU match, log bypasses", "Nên cách sửa bắt khớp")],
        "example": "Root cause: the MES match was switched off during a printer fault, and nobody logged it.",
        "example_cue": "Phần khớp trên MES đã bị",
        "script": "Đây là tình huống thứ hai, từ khâu đóng gói. Một thùng đầu ghi hình ghi sai SKU. Sản "
                  "phẩm bên trong chạy hoàn hảo. Nhưng khách hàng vẫn nhận sai hàng. Nhóm giữ pallet lại, "
                  "và khớp từng số sê-ri với nhãn. Rồi họ truy vết các lần quét và lệnh in. Phần khớp trên "
                  "MES đã bị tắt khi máy in lỗi. Không ai ghi lại. Nên cách sửa bắt khớp sê-ri với SKU "
                  "trước khi in, và ghi mọi lần bỏ qua. Bạn có tìm ở đó không?",
    },
    {
        "key": "p14", "num": 14, "title": "90-Day Deployment",
        "points": [("Pilot one high-risk area first", "Bắt đầu với một khu thí điểm rủi ro cao"),
                   ("Days 1–30: triggers, levels, board", "Trong ba mươi ngày đầu"),
                   ("Days 31–60: train leaders, run huddles", "Ba mươi ngày tiếp"),
                   ("Days 61–90: audit, link to FMEA, expand", "Ba mươi ngày cuối")],
        "example": "Roll out QRQC like an operating system, not a standalone form.",
        "example_cue": "triển khai QRQC như một hệ điều hành",
        "script": "Giờ, triển khai QRQC như một hệ điều hành, không phải một biểu mẫu riêng lẻ. Bắt đầu với "
                  "một khu thí điểm rủi ro cao, và làm phương pháp ổn định ở đó. Trong ba mươi ngày đầu, "
                  "đặt điểm kích hoạt, các cấp và bảng. Ba mươi ngày tiếp, đào tạo trưởng chuyền và chạy "
                  "họp nhanh. Ba mươi ngày cuối, đánh giá hành động, liên kết với FMEA, và mở rộng sang "
                  "chuyền khác. Ai phụ trách gì?",
    },
    {
        "key": "p15", "num": 15, "title": "The Issue Record & Roles",
        "points": [("Plant head sponsors", "Giám đốc nhà máy bảo trợ"),
                   ("Quality owns the method", "Chất lượng sở hữu phương pháp"),
                   ("Production owns the reaction", "Sản xuất lo"),
                   ("Engineering owns the technical fixes", "Và Kỹ thuật lo"),
                   ("One record for every issue", "Giữ một hồ sơ")],
        "example": "The test: could someone rebuild the whole event from your record alone?",
        "example_cue": "Ai đó có dựng lại",
        "script": "Giám đốc nhà máy bảo trợ. Chất lượng sở hữu phương pháp. Sản xuất lo phản ứng tức thì. "
                  "Và Kỹ thuật lo cách sửa kỹ thuật. Giữ một hồ sơ cho mỗi vấn đề. Nó chứa vấn đề, ảnh và "
                  "khoảng nghi lỗi. Nó chứa ngăn chặn và đối chiếu, nguyên nhân, hành động và bằng chứng. "
                  "Đây là phép thử. Ai đó có dựng lại toàn bộ sự việc chỉ từ hồ sơ của bạn không? Phản ứng "
                  "nhanh, nhưng luôn đóng bằng bằng chứng.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "flow", "items": [
        {"label": "Detect, make it visible", "icon": "sensor", "with": 0},
        {"label": "Contain: protect the customer", "icon": "lock", "with": 1},
        {"label": "Cause with facts, prove the fix", "icon": "search", "tone": "good", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Reset the tester", "sub": "and run on", "icon": "power"},
            {"label": "Isolate the work order", "sub": "QRQC starts here", "icon": "lock"}]}},
    "p02": {"type": "icons", "items": [
        {"label": "Real place, real parts", "icon": "walk"}, {"label": "Facts, never blame", "icon": "search"},
        {"label": "React at once", "icon": "warning"}, {"label": "Containment is not the fix", "icon": "lock"}]},
    "p03": {"type": "flow", "items": [
        {"label": "Level 1: line or shift", "sub": "Stop, segregate, log", "icon": "person", "with": 0},
        {"label": "Level 2: cross-functional team", "sub": "Investigate and act", "icon": "gear", "with": 1},
        {"label": "Level 3: plant leaders", "sub": "Resources, the customer", "icon": "shield", "with": 2}]},
    "p04": {"type": "timeline", "items": [
        {"label": "Detect, find station and lot, isolate", "sub": "0–5", "span": 5, "icon": "sensor"},
        {"label": "Tell the lead and Quality, keep samples", "sub": "Next", "span": 8, "icon": "person"},
        {"label": "Find the last known good point", "sub": "Then", "span": 7, "icon": "search"},
        {"label": "Quarantine, record, assign", "sub": "By 30", "span": 10, "icon": "lock"}]},
    "p05": {"type": "icons", "items": [
        {"label": "What, where, when, who", "icon": "search", "with": 0},
        {"label": "How detected, how many", "icon": "count", "with": 1},
        {"label": "Rejects vs suspects", "icon": "stack", "with": 2}],
        "then": {"type": "stat", "value": 24, "suffix": " / 800", "icon": "camera", "label": "cameras failed focus",
                 "unit": "10:00 to noon, right after a lens fixture changeover", "with": "example"}},
    "p06": {"type": "icons", "items": [
        {"label": "Find the scope", "icon": "search"}, {"label": "Hold it", "icon": "lock"},
        {"label": "Screen by risk", "icon": "test"}, {"label": "Reconcile", "icon": "count"}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "2,000 suspect cameras", "icon": "stack", "with": "example"},
            {"label": "Good + failed + waiting", "icon": "count", "with": "example"},
            {"label": "= 2,000: none missing", "icon": "check", "tone": "good", "with": "example"}]}},
    "p07": {"type": "icons", "items": [
        {"label": "Open", "icon": "warning", "tone": "bad", "with": 1},
        {"label": "Verifying", "icon": "clock", "with": 1},
        {"label": "Proven", "sub": "Only then: green", "icon": "check", "tone": "good", "with": 1}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "New problems", "icon": "warning", "with": "example"},
            {"label": "Containment", "icon": "lock", "with": "example"},
            {"label": "Actions, escalations", "icon": "sequence", "with": "example"}]}},
    "p08": {"type": "icons", "items": [
        {"label": "People", "icon": "person", "with": 2}, {"label": "Machine", "icon": "gear", "with": 2},
        {"label": "Method", "icon": "clipboard", "with": 2}, {"label": "Material", "icon": "box", "with": 2},
        {"label": "Measurement", "icon": "scale", "with": 2}, {"label": "Environment", "icon": "wave", "with": 2}]},
    "p09": {"type": "icons", "items": [
        {"label": "Happened + escaped", "icon": "search"}, {"label": "Engineered controls", "icon": "key"},
        {"label": "Cycle time, safety", "icon": "clock"}, {"label": "FMEA, SOP, training", "icon": "clipboard"}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "“Check the fixture”", "sub": "A verbal reminder", "icon": "person"},
            {"label": "Fixture scan", "sub": "Linked to its approved recipe", "icon": "barcode"}]}},
    "p10": {"type": "icons", "items": [
        {"label": "Installed is not proven", "icon": "cross", "tone": "bad"}, {"label": "Challenge it", "icon": "test"},
        {"label": "Across shifts, models", "icon": "sequence"}, {"label": "Every unit decided", "icon": "check"}],
        "then": {"type": "stat", "value": 10, "suffix": " days", "icon": "calendar", "label": "of production with no repeat",
                 "unit": "before the board turns green", "with": "example"}},
    "p11": {"type": "icons", "items": [
        {"label": "Response time", "icon": "clock"}, {"label": "Containment coverage", "icon": "count"},
        {"label": "Yield, defect rate", "icon": "chartUp"}, {"label": "On-time closure", "icon": "calendar"}],
        "then": {"type": "stat", "value": 5, "suffix": "%", "icon": "warning", "label": "of suspect units still out there",
                 "unit": "Finding 95% is not done", "with": "example"}},
    "p12": {"type": "flow", "items": [
        {"label": "24 of 800 fail focus", "sub": "Normal: under 0.5%", "icon": "camera", "tone": "bad", "with": 0},
        {"label": "Hold since the last good setup", "icon": "lock", "with": 1},
        {"label": "Compare fixture, recipe, trend", "icon": "search", "with": 2},
        {"label": "Wrong recipe reproduced it", "sub": "Only then: the cause", "icon": "test", "tone": "good", "with": "example"}]},
    "p13": {"type": "flow", "items": [
        {"label": "Carton label ≠ device", "icon": "label", "tone": "bad", "with": 0},
        {"label": "Hold the pallet, match serials", "icon": "lock", "with": 1},
        {"label": "MES match switched off", "sub": "During a printer fault, not logged", "icon": "warning", "tone": "bad", "with": "example"},
        {"label": "Forced serial-to-SKU match", "sub": "Every bypass logged", "icon": "barcode", "tone": "good", "with": 3}]},
    "p14": {"type": "timeline", "items": [
        {"label": "Triggers, levels, board", "sub": "Days 1–30", "icon": "clipboard", "with": 1},
        {"label": "Train leaders, run huddles", "sub": "31–60", "icon": "person", "with": 2},
        {"label": "Audit, link to FMEA, expand", "sub": "61–90", "icon": "chartUp", "with": 3}]},
    "p15": {"type": "icons", "items": [
        {"label": "Plant head", "sub": "Sponsors", "icon": "person"}, {"label": "Quality", "sub": "The method", "icon": "shield"},
        {"label": "Production", "sub": "The reaction", "icon": "wrench"}, {"label": "Engineering", "sub": "The fixes", "icon": "gear"},
        {"label": "One record", "sub": "Every issue", "icon": "clipboard"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p07",
        "question": "1,900 of 2,000 suspect units have been found and screened. Is containment complete?",
        "options": ["Yes — 95% is good enough", "No — 100 suspect units are still unaccounted for",
                    "Yes, if the fix is installed"],
        "correct": 1,
        "explanation": "Containment coverage of 95% means 5% of the suspect population is still out there. "
                       "Containment is complete only when every unit is accounted for.",
        "q_script": "Kiểm tra nhanh. Một nghìn chín trăm trên hai nghìn hàng nghi lỗi đã được tìm và sàng "
                    "lọc. Ngăn chặn đã xong chưa? Dành vài giây nhé.",
        "a_script": "Chưa. Một trăm hàng nghi lỗi vẫn chưa rõ ở đâu. Ngăn chặn chỉ xong khi tìm thấy mọi sản "
                    "phẩm.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "Focus failures jump at test right after a fixture changeover. The tester is reset and "
                    "passes. What should happen FIRST?",
        "options": ["Keep running — the tester passed", "Isolate units since the last good setup and record the evidence",
                    "Change the fixture back and say nothing", "Wait for the end-of-day meeting"],
        "correct": 1,
        "explanation": "Protect the customer first: hold everything since the last verified setup, keep samples "
                       "and records, then investigate. Resetting the tester hides the abnormality.",
        "q_script": "Thêm một câu, lần này là tình huống. Lỗi lấy nét tăng vọt ngay sau khi đổi đồ gá. Có "
                    "người đặt lại máy kiểm tra, và nó đạt. Việc gì phải làm trước? Nghĩ thử xem.",
        "a_script": "Cách ly mọi sản phẩm từ lần cài đặt tốt cuối, và ghi bằng chứng. Rồi điều tra. Đặt lại "
                    "máy kiểm tra chỉ che giấu vấn đề.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
