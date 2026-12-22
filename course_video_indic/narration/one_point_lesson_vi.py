"""one_point_lesson in Vietnamese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Vietnamese neural female voice (vi-VN-HoaiMyNeural).

  bash tools/build_hindi.sh one_point_lesson_vi --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "op_vi"
NAME = "one_point_lesson_vi"
LANG = "vi"
VOICE = "vi-VN-HoaiMyNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Vietnamese script for the voice. Longest first.
SPOKEN = {
    "One Point Lesson": "oan poi lét-xần",
    "Poka Yoke": "Pô-ca Dô-kê",
    "Kaizen": "Cai-zen",
    "Gemba": "Ghem-ba",
    "OPL": "ô pê e-lờ",
    "SOP": "ét ô pê",
    "PCB": "pê xê bê",
    "AOI": "a ô i",
    "ESD": "e ét đê",
    "TPM": "tê pê em-mờ",
    "5S": "năm ét",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Ca đêm. Một công nhân mới lắp đầu nối sai chiều, và làm nứt nó. Ca ngày biết mẹo. Nhưng "
    "không ai chia sẻ. Nghe quen không? Trong bài này, bạn sẽ học One Point Lesson. Đó là "
    "cách dạy một điều thật tốt, trên một trang, bằng hình, ngay tại trạm làm việc. Cùng theo "
    "chân Ravi, giám sát ca trên chuyền đầu ghi hình, khi anh làm những bài đầu tiên."
)
OUTRO_SCRIPT = (
    "Vậy, ba điều cần nhớ. Một chủ đề, một điểm rõ, và hình ảnh mạnh. Dạy tại Gemba, và xác "
    "nhận bằng cách quan sát công việc. Và kiểm soát nó, để luôn khớp tiêu chuẩn hiện hành. "
    "Việc của bạn tuần này. Chọn một lỗi cứ lặp lại, và soạn một One Point Lesson cho nó. Làm "
    "tốt lắm khi hoàn thành bài này. Tiếp theo, bạn sẽ học Poka Yoke, chống sai lỗi."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What a One Point Lesson Is",
        "points": [("One thing, on one page", "dạy một điều trên một"),
                   ("Short: learned in minutes", "Nó ngắn"),
                   ("Visual: good and bad examples", "Nó trực quan"),
                   ("Taught at the workplace", "được dạy ngay tại nơi làm việc")],
        "example": "Ravi's first OPL, connector insertion: the right grip, the wrong grip, and the click to "
                   "listen for.",
        "example_cue": "Ravi làm bài đầu tiên",
        "script": "Đây là ý chính. One Point Lesson, hay OPL, dạy một điều trên một trang. Nó ngắn, nên bạn "
                  "học trong vài phút. Nó trực quan, có ảnh và ví dụ đúng, sai rõ ràng. Và nó được dạy ngay "
                  "tại nơi làm việc. Ravi làm bài đầu tiên về cắm đầu nối. Một ảnh cách cầm đúng, một ảnh "
                  "cách cầm sai, và tiếng tách cần nghe. Theo bạn, nó không được thay cho điều gì?",
    },
    {
        "key": "p02", "num": 2, "title": "What an OPL Is Not",
        "points": [("Never replaces your SOP", "OPL không bao giờ thay SOP"),
                   ("No big topic squeezed onto one page", "Nó cũng không nhồi"),
                   ("Reinforces one critical point", "nó củng cố một điểm then chốt")],
        "example": "Ravi's connector lesson sits beside the SOP and points to the exact step it supports.",
        "example_cue": "Bài về đầu nối của Ravi",
        "script": "OPL không bao giờ thay SOP của bạn. Nó không phải hướng dẫn công việc, thông số đầy đủ, "
                  "hay chứng nhận. Nó cũng không nhồi một chủ đề lớn vào một trang chật kín. Thay vào đó, "
                  "nó củng cố một điểm then chốt, để mọi người nhớ. Bài về đầu nối của Ravi đặt ngay cạnh "
                  "SOP. Nó chỉ đúng bước mà nó hỗ trợ. Vậy tiêu chuẩn vẫn là gốc, và OPL giúp ghi nhớ. Vì "
                  "sao đáng bỏ công?",
    },
    {
        "key": "p03", "num": 3, "title": "Why OPLs Pay Off",
        "points": [("Closes skill gaps between shifts", "OPL lấp khoảng cách kỹ năng"),
                   ("New people learn faster", "Người mới học nhanh hơn"),
                   ("Lessons from defects shared quickly", "Bài học từ lỗi"),
                   ("Skilled operators become trainers", "thợ giỏi")],
        "example": "Night shift cracked 14 connectors a week; day shift cracked 2. Same SOP, different "
                   "know-how.",
        "example_cue": "Ca đêm của Ravi làm nứt",
        "script": "OPL lấp khoảng cách kỹ năng giữa người và ca. Ca đêm của Ravi làm nứt mười bốn đầu nối "
                  "mỗi tuần. Ca ngày làm nứt hai. Cùng SOP, nhưng khác bí quyết. One Point Lesson lan tỏa "
                  "bí quyết đó trong vài phút. Người mới học nhanh hơn. Bài học từ lỗi và hỏng máy được "
                  "chia sẻ nhanh. Và thợ giỏi trở thành người dạy, tạo ý thức làm chủ thật sự. Lợi ích thấy "
                  "rõ ở chất lượng, an toàn và chi phí. Vậy bạn làm được những loại nào?",
    },
    {
        "key": "p04", "num": 4, "title": "Types of OPL",
        "points": [("Basic knowledge, e.g. ESD handling", "Bài kiến thức cơ bản"),
                   ("Problem: defect, cause and fix", "Bài vấn đề"),
                   ("Improvement: a better method from Kaizen", "Bài cải tiến"),
                   ("Safety · Quality · Maintenance", "Rồi có bài an toàn")],
        "example": "Ravi's cracked-connector lesson is a problem type.",
        "example_cue": "Bài đầu nối bị nứt của Ravi",
        "script": "Có sáu loại phổ biến. Bài kiến thức cơ bản dạy điều ai cũng phải biết, như xử lý ESD. "
                  "Bài vấn đề giải thích một lỗi, nguyên nhân và cách khắc phục. Bài cải tiến chia sẻ cách "
                  "làm tốt hơn từ Kaizen. Rồi có bài an toàn, chất lượng và bảo trì. Bài đầu nối bị nứt của "
                  "Ravi là loại vấn đề. Tên gọi có thể khác ở nơi bạn. Quy tắc thì không. Một điểm rõ ràng. "
                  "Vậy khi nào nên làm?",
    },
    {
        "key": "p05", "num": 5, "title": "When to Create One",
        "points": [("A repeat defect just solved", "Một lỗi lặp lại vừa"),
                   ("New product, machine or jig", "Có sản phẩm"),
                   ("A step keeps being misunderstood", "Một bước trong SOP"),
                   ("A near miss or a skilled person's trick", "Một sự cố suýt xảy ra")],
        "example": "Ravi's trigger: the cause of the cracked connectors was found — now the fix had to reach "
                   "every shift.",
        "example_cue": "Với Ravi, lý do",
        "script": "Hãy làm khi một mẩu kiến thức nhỏ có thể đổi cách làm. Một lỗi lặp lại vừa được giải "
                  "quyết. Có sản phẩm, máy hay đồ gá mới. Một bước trong SOP cứ bị hiểu sai. Một sự cố suýt "
                  "xảy ra lộ ra lỗ hổng. Hoặc một người giỏi biết mẹo mà không ai biết. Với Ravi, lý do rất "
                  "rõ. Đã tìm ra nguyên nhân đầu nối bị nứt. Giờ cách khắc phục phải đến mọi ca. Trên trang "
                  "có gì?",
    },
    {
        "key": "p06", "num": 6, "title": "Structure of a Good OPL",
        "points": [("Number, title, revision, date", "Bắt đầu bằng số hiệu"),
                   ("Why it matters + the one key point", "Rồi nói vì sao nó quan trọng"),
                   ("Visuals, steps, caution", "Thêm hình ảnh"),
                   ("Owner, approval, training record", "Kết thúc bằng người phụ trách")],
        "example": "The page should make sense at a glance — could your newest operator read it in a minute?",
        "example_cue": "Trang phải hiểu được",
        "script": "Mọi OPL theo cùng một bố cục, để mọi người biết nhìn vào đâu. Bắt đầu bằng số hiệu, tiêu "
                  "đề ngắn, phiên bản và ngày. Rồi nói vì sao nó quan trọng, và nêu một điểm chính. Thêm "
                  "hình ảnh và các bước đơn giản. Ghi cảnh báo nếu có rủi ro. Kết thúc bằng người phụ "
                  "trách, người duyệt và hồ sơ đào tạo. Trang phải hiểu được chỉ trong một cái nhìn. Công "
                  "nhân mới nhất đọc trang của bạn trong một phút được không?",
    },
    {
        "key": "p07", "num": 7, "title": "How to Prepare It",
        "points": [("Define one learning objective", "một mục tiêu học tập"),
                   ("Go to the gemba, verify the standard", "Rồi đến Gemba"),
                   ("Simple words, real photos, good vs bad", "Tiếp theo, viết"),
                   ("Check, then approve", "Rồi nhờ Chất lượng")],
        "example": "Ravi photographed the real connector, at the real station.",
        "example_cue": "Ravi chụp",
        "script": "Bắt đầu bằng một mục tiêu học tập. Rồi đến Gemba, xem công việc thật. Kiểm tra tiêu "
                  "chuẩn đã duyệt và nguyên nhân gốc. Tiếp theo, viết bằng lời đơn giản mà công nhân dùng. "
                  "Thêm ảnh thật, mũi tên và ví dụ đúng, sai. Soạn trên mẫu chuẩn. Rồi nhờ Chất lượng hoặc "
                  "Kỹ thuật kiểm tra và duyệt. Ravi chụp đầu nối thật, tại trạm thật. Vậy làm sao để hình "
                  "ảnh hiệu quả?",
    },
    {
        "key": "p08", "num": 8, "title": "Visual Communication",
        "points": [("Real photos, arrows on the exact spot", "Dùng ảnh thật"),
                   ("Good and bad side by side", "Đặt đúng và sai"),
                   ("Large text, plenty of space", "Dùng chữ to"),
                   ("Never use color as the only signal", "đừng bao giờ chỉ dùng màu")],
        "example": "Ravi's OPL shows a tick, a cross, and the words good and not good.",
        "example_cue": "Ravi thêm dấu tích",
        "script": "Hình ảnh là trái tim của OPL. Người học phải hiểu ý trước khi đọc câu nào. Dùng ảnh "
                  "thật, có mũi tên và vòng tròn đúng chỗ. Đặt đúng và sai cạnh nhau. Dùng chữ to và nhiều "
                  "khoảng trống. Tránh đoạn văn dài và thuật ngữ khó. Và đừng bao giờ chỉ dùng màu để báo "
                  "hiệu. Ravi thêm dấu tích, dấu chéo, và chữ đạt, không đạt. Vậy bạn thật sự dạy thế nào?",
    },
    {
        "key": "p09", "num": 9, "title": "Delivering at the Gemba",
        "points": [("Explain why it matters", "Giải thích vì sao nó quan trọng"),
                   ("Show, demonstrate, compare", "Cho xem chi tiết thật"),
                   ("Ask questions, let them try", "Hỏi câu ngắn"),
                   ("A signature alone proves nothing", "Chỉ một chữ ký")],
        "example": "Ravi teaches each lesson in 5 minutes at shift start, then watches every operator do it.",
        "example_cue": "Ravi dạy mỗi bài",
        "script": "Dạy ngay nơi làm việc. Giải thích vì sao nó quan trọng, về chất lượng hay an toàn. Cho "
                  "xem chi tiết thật. Làm mẫu chậm, rồi so sánh đúng và sai. Hỏi câu ngắn để kiểm tra hiểu "
                  "bài. Cho người học làm thử, và sửa lỗi ngay tại chỗ. Ravi dạy mỗi bài trong năm phút đầu "
                  "ca. Rồi anh quan sát từng công nhân làm. Chỉ một chữ ký thì chẳng chứng minh gì. OPL còn "
                  "giúp ở đâu nữa?",
    },
    {
        "key": "p10", "num": 10, "title": "OPLs for Box Build & Quality",
        "points": [("Boards: AOI false call vs real defect", "Ở khâu bo mạch"),
                   ("Assembly: screw sequence, connector locking", "Ở lắp ráp"),
                   ("Test: firmware version check", "Ở kiểm tra"),
                   ("Packing: label and accessory checks", "Ở đóng gói")],
        "example": "Wrong PCB prevention: where to read the board number, how to match the model, what to do "
                   "on a mismatch.",
        "example_cue": "Bài tiếp theo của Ravi",
        "script": "Hầu như quy trình nào cũng có chủ đề OPL tốt. Ở khâu bo mạch, dạy cách phân biệt báo lỗi "
                  "giả của AOI với lỗi thật. Ở lắp ráp, dạy thứ tự vặn vít và khóa đầu nối. Ở kiểm tra, dạy "
                  "kiểm phiên bản firmware. Ở đóng gói, dạy kiểm nhãn và phụ kiện. Bài tiếp theo của Ravi "
                  "là chống lắp sai PCB. Đọc số bo ở đâu, khớp mẫu thế nào, và làm gì khi không khớp. Chủ "
                  "đề nào giúp bạn nhất?",
    },
    {
        "key": "p11", "num": 11, "title": "OPLs and Other Lean Tools",
        "points": [("After a Kaizen: the new method", "Sau một Kaizen"),
                   ("After a Poka Yoke: what its alarm means", "Khi lắp Poka Yoke"),
                   ("5S standards and machine care", "Nó dạy tiêu chuẩn 5S"),
                   ("Lessons from root cause analysis", "Nó chia sẻ bài học")],
        "example": "New fixture → an OPL on how to load it, and what the red light means.",
        "example_cue": "Nhóm của Ravi lắp",
        "script": "OPL giúp các công cụ Lean khác chạy tốt tại xưởng. Sau một Kaizen, OPL dạy cách làm mới. "
                  "Khi lắp Poka Yoke, nó giải thích thiết bị hoạt động ra sao, và cảnh báo nghĩa là gì. Nó "
                  "dạy tiêu chuẩn 5S, và chăm sóc máy cơ bản cho TPM. Nó chia sẻ bài học từ phân tích "
                  "nguyên nhân gốc. Nhóm của Ravi lắp đồ gá mới. OPL của họ dạy cách nạp hàng, và đèn đỏ "
                  "nghĩa là gì. Nhưng làm sao giữ OPL luôn đúng?",
    },
    {
        "key": "p12", "num": 12, "title": "Control and Revisions",
        "points": [("Number, owner, approver", "cho nó số hiệu riêng"),
                   ("Linked to the SOP it supports", "Liên kết nó với SOP"),
                   ("Reviewed whenever anything changes", "Xem lại mỗi khi"),
                   ("Old copies removed from the line", "Và thu hồi bản cũ")],
        "example": "When the connector supplier changed, Ravi revised the lesson and pulled every old copy.",
        "example_cue": "Khi nhà cung cấp đầu nối",
        "script": "OPL là tài liệu được kiểm soát, dù nó ngắn. Hãy cho nó số hiệu riêng, người phụ trách và "
                  "người duyệt. Liên kết nó với SOP mà nó hỗ trợ. Xem lại mỗi khi sản phẩm, quy trình hay "
                  "tiêu chuẩn thay đổi. Và thu hồi bản cũ khỏi chuyền. Khi nhà cung cấp đầu nối đổi, Ravi "
                  "sửa bài, và thu hết bản cũ. Đây là quy tắc vàng. OPL không bao giờ được mâu thuẫn với "
                  "tiêu chuẩn hiện hành. Vậy nó có hiệu quả không?",
    },
    {
        "key": "p13", "num": 13, "title": "Measuring Effectiveness",
        "points": [("Changed behavior is the result", "Thay đổi cách làm mới là kết quả"),
                   ("Check knowledge with questions", "Vậy hãy kiểm tra kiến thức"),
                   ("Watch the method days later", "Rồi quan sát cách làm"),
                   ("Track the targeted defect", "Và theo dõi lỗi")],
        "example": "Night shift: 14 cracked connectors a week → 1 a week, six weeks after the lesson.",
        "example_cue": "Ca đêm của Ravi làm nứt",
        "script": "Đây là phép thử thật. Học xong không phải là kết quả. Thay đổi cách làm mới là kết quả. "
                  "Vậy hãy kiểm tra kiến thức bằng vài câu hỏi. Rồi quan sát cách làm tại Gemba, vài ngày "
                  "sau. Và theo dõi lỗi bạn nhắm tới. Ca đêm của Ravi làm nứt mười bốn đầu nối mỗi tuần. "
                  "Sáu tuần sau bài học, họ làm nứt một. Nếu vấn đề còn, đừng chỉ đào tạo lại. Hãy xem cả "
                  "tiêu chuẩn và quy trình. Nên tránh những lỗi nào?",
    },
    {
        "key": "p14", "num": 14, "title": "Common Mistakes",
        "points": [("Too much content → split it", "Quá nhiều nội dung"),
                   ("Text only → add real photos", "Chỉ có chữ"),
                   ("Signature only → demonstrate and observe", "Đào tạo chỉ bằng chữ ký"),
                   ("Old version on the wall → revision control", "Bản cũ")],
        "example": "Ravi's first draft covered four topics. He split it into four lessons.",
        "example_cue": "Bản nháp đầu của Ravi",
        "script": "Hãy cẩn thận vài lỗi kinh điển. Quá nhiều nội dung trên một trang? Tách ra. Chỉ có chữ, "
                  "không có hình? Thêm ảnh thật. Đào tạo chỉ bằng chữ ký? Làm mẫu, đặt câu hỏi và quan sát. "
                  "Bản cũ vẫn treo trên tường? Kiểm soát phiên bản. Không kiểm tra hiệu quả? Theo dõi lỗi. "
                  "Và đừng bao giờ dùng OPL để đổ lỗi. Bản nháp đầu của Ravi có bốn chủ đề. Anh tách thành "
                  "bốn bài. Sẵn sàng triển khai chưa?",
    },
    {
        "key": "p15", "num": 15, "title": "Roadmap & Creator Checklist",
        "points": [("Plan template, numbering, approval", "Lên mẫu"),
                   ("Pilot on the biggest defects or risks", "Thử vài bài"),
                   ("Train the trainers, use at the gemba", "Đào tạo giám sát"),
                   ("Measure the effect, build a library", "Đo hiệu quả")],
        "example": "Before release, ask: Is it correct? Is the point obvious?",
        "example_cue": "Trước khi ban hành bài nào",
        "script": "Triển khai theo từng giai đoạn đơn giản. Lên mẫu, cách đánh số và quy trình duyệt. Thử "
                  "vài bài cho lỗi lớn nhất hoặc rủi ro an toàn. Đào tạo giám sát và thợ giỏi để dạy lại. "
                  "Rồi dùng trong họp đầu ca và tại Gemba. Đo hiệu quả, và xây thư viện có kiểm soát. Trước "
                  "khi ban hành bài nào, hãy tự hỏi. Nó có đúng không? Điểm chính có rõ không? Dạy tốt một "
                  "điểm, và luôn cập nhật.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "One thing", "icon": "check"}, {"label": "Minutes to learn", "icon": "clock"},
        {"label": "Visual", "icon": "camera"}, {"label": "At the workplace", "icon": "wrench"}]},
    "p02": {"type": "versus", "items": [
        {"label": "Replacing the SOP", "sub": "or cramming a big topic", "icon": "cross", "with": 0},
        {"label": "Beside the SOP", "sub": "Points to the exact step", "icon": "clipboard", "with": 2}]},
    "p03": {"type": "compare", "before": {"label": "Night shift", "value": 14}, "after": {"label": "Day shift", "value": 2},
            "unit": "cracked connectors a week", "note": "Same SOP, different know-how", "with": "example"},
    "p04": {"type": "icons", "items": [
        {"label": "Basic knowledge", "icon": "chip", "with": 0}, {"label": "Problem", "icon": "warning", "with": 1},
        {"label": "Improvement", "icon": "chartUp", "with": 2}, {"label": "Safety", "icon": "shield", "with": 3},
        {"label": "Quality", "icon": "check", "with": 3}, {"label": "Maintenance", "icon": "wrench", "with": 3}]},
    "p05": {"type": "icons", "items": [
        {"label": "Repeat defect solved", "icon": "check"}, {"label": "New product or jig", "icon": "box"},
        {"label": "Misunderstood step", "icon": "search"}, {"label": "Near miss, or a trick", "icon": "warning"}]},
    "p06": {"type": "doc", "items": [
        {"label": "OPL-012 · Connector insertion · Rev B", "icon": "label", "with": 0},
        {"label": "Key point: push until it clicks", "icon": "key", "with": 1},
        {"label": "", "icon": "goodbad", "with": 2},
        {"label": "Caution: never force it", "icon": "warning", "with": 2},
        {"label": "Owner · approved · trained", "icon": "person", "with": 3}]},
    "p07": {"type": "flow", "items": [
        {"label": "One learning objective", "icon": "search"},
        {"label": "Go to the gemba", "sub": "Verify the standard", "icon": "walk"},
        {"label": "Simple words, real photos", "icon": "camera"},
        {"label": "Check, then approve", "icon": "check", "tone": "good"}]},
    "p08": {"type": "icons", "items": [
        {"label": "Real photos, arrows", "icon": "camera", "with": 0},
        {"label": "Good and bad side by side", "icon": "shape", "with": 1},
        {"label": "Large text, space", "icon": "label", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Color only", "sub": "Not everyone sees it", "icon": "warning"},
            {"label": "Tick, cross + words", "sub": "Good / not good", "icon": "check"}]}},
    "p09": {"type": "flow", "items": [
        {"label": "Explain why it matters", "icon": "person"},
        {"label": "Show, demonstrate, compare", "icon": "camera"},
        {"label": "Ask, then let them try", "icon": "hand"},
        {"label": "A signature proves nothing", "icon": "cross", "tone": "bad"}]},
    "p10": {"type": "flow", "items": [
        {"label": "Boards", "sub": "AOI false call vs real defect", "icon": "chip"},
        {"label": "Assembly", "sub": "Screw sequence, connector locking", "icon": "screw"},
        {"label": "Test", "sub": "Firmware version check", "icon": "test"},
        {"label": "Packing", "sub": "Label and accessories", "icon": "label"}]},
    "p11": {"type": "icons", "items": [
        {"label": "Kaizen", "icon": "chartUp"}, {"label": "Poka Yoke", "icon": "key"},
        {"label": "5S + TPM", "icon": "tray"}, {"label": "Root cause", "icon": "search"}]},
    "p12": {"type": "flow", "items": [
        {"label": "Number, owner, approver", "icon": "label"},
        {"label": "Linked to its SOP", "icon": "clipboard"},
        {"label": "Reviewed on every change", "icon": "sequence"},
        {"label": "Old copies removed", "icon": "trash", "tone": "good"}]},
    "p13": {"type": "icons", "items": [
        {"label": "Changed behavior", "icon": "person", "with": 0},
        {"label": "A few questions", "icon": "search", "with": 1},
        {"label": "Watch, days later", "icon": "clock", "with": 2}],
        "then": {"type": "compare", "before": {"label": "Before", "value": 14}, "after": {"label": "6 weeks after", "value": 1},
                 "unit": "cracked connectors a week, night shift", "note": "The lesson changed behavior", "with": "example"}},
    "p14": {"type": "icons", "items": [
        {"label": "Too much?", "sub": "Split it", "icon": "stack"},
        {"label": "Text only?", "sub": "Add real photos", "icon": "camera"},
        {"label": "Signature only?", "sub": "Observe the work", "icon": "hand"},
        {"label": "Old version?", "sub": "Revision control", "icon": "sequence"}]},
    "p15": {"type": "steps", "items": [
        {"label": "Template + numbering", "with": 0}, {"label": "Pilot on big defects", "with": 1},
        {"label": "Train the trainers", "with": 2}, {"label": "Use at the gemba", "with": 2},
        {"label": "Measure the effect", "with": 3}, {"label": "Build a library", "with": 3}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "A draft OPL covers connector insertion, screw torque, label checks and ESD on one page. "
                    "What's the problem?",
        "options": ["It needs more text", "It has too many points — split it into separate OPLs",
                    "It should be in color only"],
        "correct": 1,
        "explanation": "An OPL teaches ONE point. Four topics on one page dilute the message — make four focused "
                       "OPLs instead.",
        "q_script": "Kiểm tra nhanh. Một bản nháp gồm cắm đầu nối, lực vặn vít, kiểm nhãn và ESD, tất cả trên "
                    "một trang. Vấn đề là gì? Hãy nghĩ vài giây.",
        "a_script": "Nó có quá nhiều điểm. One Point Lesson dạy một điều. Hãy tách thành bốn bài tập trung.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "Everyone signed the OPL two weeks ago, but the same defect is back. What should the "
                    "supervisor do FIRST?",
        "options": ["Make everyone sign it again", "Observe the work and check the standard, method and lesson",
                    "Blame the operators who signed", "Remove the OPL from the line"],
        "correct": 1,
        "explanation": "Signatures don't prove learning. Go and observe: is the method followed, is the standard "
                       "right, is the OPL clear? Then fix the cause.",
        "q_script": "Thêm một câu, lần này là tình huống. Mọi người đã ký bài học hai tuần trước, nhưng lỗi "
                    "cũ quay lại. Giám sát nên làm gì trước? Hãy suy nghĩ.",
        "a_script": "Đến quan sát công việc. Kiểm tra cách làm, tiêu chuẩn và chính bài học. Chữ ký không "
                    "chứng minh đã học, nên hãy tìm nguyên nhân thật.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
