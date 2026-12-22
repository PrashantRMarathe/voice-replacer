"""jidoka in Vietnamese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Vietnamese neural female voice (vi-VN-HoaiMyNeural).

  bash tools/build_hindi.sh jidoka_vi --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "jd_vi"
NAME = "jidoka_vi"
LANG = "vi"
VOICE = "vi-VN-HoaiMyNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Vietnamese script for the voice. Longest first.
SPOKEN = {
    "Sakichi Toyoda": "Xa-ki-chi Tô-dô-đa",
    "Poka Yoke": "Pô-ca Dô-kê",
    "Jidoka": "Dzi-đô-ca",
    "Kaizen": "Cai-zen",
    "Andon": "An-đôn",
    "PFMEA": "pê ép em-mờ e a",
    "SOP": "ét ô pê",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Máy tra keo chạy êm suốt đêm. Nhưng vòi phun bị tắc một nửa. Sáng ra, một trăm bốn mươi "
    "máy theo dõi bệnh nhân có đường keo mỏng. Nghe quen không? Bài này, bạn sẽ học Jidoka, "
    "tự động hóa có trí tuệ con người. Bạn sẽ thấy cách để quy trình tự phát hiện lỗi, tự "
    "dừng và gọi trợ giúp, trước khi lỗi chồng chất. Cùng theo chân Anjali, kỹ sư quy trình "
    "trên chuyền máy theo dõi bệnh nhân."
)
OUTRO_SCRIPT = (
    "Vậy, ba điều cần nhớ. Định nghĩa bình thường trước, để quy trình biết bất thường là gì. "
    "Phát hiện, dừng và giữ lại tại nguồn, không bao giờ chuyển lỗi đi. Và coi mỗi lần dừng "
    "là bài học, sửa nguyên nhân gốc để không lặp lại. Việc của bạn tuần này. Chọn một quy "
    "trình tự động, và ghi ra điều gì nên khiến nó dừng. Bạn đã hoàn thành bài học rất tốt. "
    "Tiếp theo, bạn sẽ học Kaizen."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Jidoka Is",
        "points": [("Detect an abnormality", "tự phát hiện bất thường"),
                   ("Stop or contain", "dừng hoặc giữ việc lại"),
                   ("Correct, then prevent", "Rồi con người sửa")],
        "example": "Anjali's dispenser seals the front bezel of every patient monitor.",
        "example_cue": "Thử thách của Anjali",
        "script": "Jidoka thường được gọi là tự động hóa có trí tuệ con người. Đó là quy trình tự phát hiện "
                  "bất thường. Nó dừng hoặc giữ việc lại, để lỗi không đi tiếp. Rồi con người sửa, và ngăn "
                  "nó lặp lại. Thử thách của Anjali là máy tra keo. Nó dán viền mặt trước của mỗi máy theo "
                  "dõi bệnh nhân. Vậy thêm Jidoka thì thay đổi gì?",
    },
    {
        "key": "p02", "num": 2, "title": "Without and With Jidoka",
        "points": [("Defects travel vs caught at source", "Không có Jidoka, lỗi"),
                   ("Hesitation vs clear stop rules", "Mọi người ngại dừng"),
                   ("Inspection vs built-in quality", "chất lượng dựa vào")],
        "example": "Without it: 140 thin seals, found at leak test the next morning.",
        "example_cue": "Không có nó",
        "script": "Không có Jidoka, lỗi có thể đi qua nhiều trạm trước khi ai đó thấy. Mọi người ngại dừng, "
                  "vì không ai nói họ được dừng. Phân loại thành thói quen, và chất lượng dựa vào kiểm tra "
                  "cuối. Có Jidoka, lỗi bị bắt gần nguồn. Quy tắc dừng rõ ràng, và chất lượng nằm trong quy "
                  "trình. Không có nó, sáng hôm sau Anjali thấy một trăm bốn mươi đường keo mỏng. Ý tưởng "
                  "này bắt đầu từ đâu?",
    },
    {
        "key": "p03", "num": 3, "title": "Where It Came From",
        "points": [("Sakichi Toyoda's automatic loom", "Nó bắt nguồn từ máy dệt tự động của Sakichi Toyoda"),
                   ("It stopped when a thread broke", "Máy tự dừng"),
                   ("One of the two pillars of TPS", "hai trụ cột")],
        "example": "Just-in-Time moves material well. Jidoka makes sure it doesn't move defects well.",
        "example_cue": "Mối liên hệ là đây",
        "script": "Nó bắt nguồn từ máy dệt tự động của Sakichi Toyoda. Điểm hay không phải tốc độ. Máy tự "
                  "dừng mỗi khi đứt sợi, thay vì dệt vải hỏng. Ý tưởng đó thành một trong hai trụ cột của "
                  "Hệ thống sản xuất Toyota. Mối liên hệ là đây. Sản xuất đúng lúc chuyển vật tư hiệu quả. "
                  "Jidoka đảm bảo bạn không chuyển lỗi một cách hiệu quả. Vậy có bớt người không?",
    },
    {
        "key": "p04", "num": 4, "title": "People Still Matter",
        "points": [("Machines watch, people think", "Máy lo việc canh"),
                   ("One person can run several machines", "một người trông được"),
                   ("Judgment, repair, improvement", "dành cho phán đoán")],
        "example": "Anjali's operator used to stare at the bead all shift. Now she runs two stations.",
        "example_cue": "công nhân của Anjali",
        "script": "Không. Jidoka không loại bỏ con người. Máy lo việc canh, người lo việc nghĩ. Vì máy báo "
                  "khi cần giúp, một người trông được nhiều máy. Thời gian của họ dành cho phán đoán, sửa "
                  "chữa, tiêu chuẩn và cải tiến. Trước đây, công nhân của Anjali nhìn đường keo cả ca. Giờ "
                  "cô chạy hai trạm, và giải quyết vấn đề. Chu trình vận hành ra sao?",
    },
    {
        "key": "p05", "num": 5, "title": "Step 1: Detect",
        "points": [("Define normal first", "định nghĩa bình thường"),
                   ("Then sense the deviation", "nhận biết khi"),
                   ("Sensors, checks, tests, monitors", "Cảm biến, camera")],
        "example": "Normal bead: 2.0 to 2.4 mm wide, no gaps.",
        "example_cue": "Với Anjali",
        "script": "Chu trình có bốn bước. Phát hiện, dừng, sửa và ngăn ngừa. Phát hiện cần một điều trước. "
                  "Bạn phải định nghĩa bình thường. Bạn chỉ nhận ra bất thường khi biết thế nào là tốt. Rồi "
                  "bạn nhận biết khi quy trình lệch khỏi đó. Cảm biến, camera, phép thử, giám sát lực siết "
                  "và công nhân kiểm tra đều làm được. Với Anjali, bình thường là đường keo rộng hai đến "
                  "hai phẩy bốn mi li mét, không hở. Tiếp theo là gì?",
    },
    {
        "key": "p06", "num": 6, "title": "Steps 2 to 4: Stop, Correct, Prevent",
        "points": [("Stop or contain to match the risk", "Dừng hoặc giữ lại"),
                   ("Correct: restore the standard", "Sửa là khôi phục"),
                   ("Prevent: remove the root cause", "Ngăn ngừa là loại bỏ")],
        "example": "Correcting isn't the same as preventing. A cleaned nozzle can block again.",
        "example_cue": "Nhớ điều này",
        "script": "Dừng hoặc giữ lại, tùy theo mức rủi ro. Có thể là dừng máy, khóa trạm, giữ sản phẩm, "
                  "hoặc chặn giao dịch. Sửa là khôi phục tiêu chuẩn đã duyệt, và tìm sản phẩm bị ảnh hưởng. "
                  "Ngăn ngừa là loại bỏ nguyên nhân gốc, và cập nhật tiêu chuẩn. Nhớ điều này. Sửa không "
                  "phải là ngăn ngừa. Vòi đã lau vẫn có thể tắc ngày mai. Vậy khác gì tự động hóa?",
    },
    {
        "key": "p07", "num": 7, "title": "Jidoka vs Plain Automation",
        "points": [("Automation does the work", "Tự động hóa thường"),
                   ("Jidoka also judges the work", "Jidoka thêm"),
                   ("Fast machines make fast defects", "Máy nhanh tạo lỗi")],
        "example": "Anjali's dispenser: fully automatic, but blind. It kept dispensing all night.",
        "example_cue": "Máy tra keo của Anjali",
        "script": "Tự động hóa thường chỉ làm việc. Jidoka thêm phán đoán về công việc. Máy thường cứ chạy, "
                  "trừ khi bị kẹt. Máy Jidoka dừng khi thấy bất thường đã định nghĩa, và gọi người. Và đây "
                  "là mối nguy. Máy nhanh tạo lỗi cũng nhanh. Máy tra keo của Anjali tự động hoàn toàn, "
                  "nhưng mù. Nó tra đường keo mỏng suốt đêm. Nguyên tắc nào nên dẫn đường?",
    },
    {
        "key": "p08", "num": 8, "title": "Core Principles",
        "points": [("No defect forward", "Không chuyển lỗi đi tiếp"),
                   ("No abnormality hidden", "Không giấu bất thường"),
                   ("No repeat accepted without action", "Không chấp nhận lỗi lặp lại")],
        "example": "Three questions: what's normal? How do we detect a deviation? What happens next?",
        "example_cue": "Hỏi ba câu",
        "script": "Nhớ ba quy tắc ngắn. Không chuyển lỗi đi tiếp. Không giấu bất thường. Không chấp nhận "
                  "lỗi lặp lại mà không hành động. Dùng máy phát hiện và người phán đoán cùng nhau. Và đừng "
                  "bao giờ chạy lại mà không học được gì. Mỗi lần dừng nên làm quy trình mạnh hơn một chút. "
                  "Hỏi ba câu cho mọi quy trình. Bình thường là gì? Ta phát hiện sai lệch thế nào? Và chính "
                  "xác điều gì xảy ra sau đó? Bạn trả lời được cho chuyền mình không?",
    },
    {
        "key": "p09", "num": 9, "title": "Andon",
        "points": [("Green: normal", "Xanh là"),
                   ("Yellow: help needed", "Vàng là"),
                   ("Red: stop, contain, escalate", "Đỏ là")],
        "example": "Anjali's rule: the team leader answers a yellow within two minutes.",
        "example_cue": "Trên chuyền của Anjali",
        "script": "Andon làm vấn đề hiện rõ, bằng đèn, âm thanh hoặc màn hình. Xanh là bình thường, cứ làm "
                  "theo tiêu chuẩn. Vàng là cần giúp, trưởng nhóm đến ngay. Đỏ là bất thường nghiêm trọng. "
                  "Dừng an toàn, giữ lại, và báo lên. Rồi tìm sản phẩm tốt cuối cùng. Trên chuyền của "
                  "Anjali, trưởng nhóm phản hồi mọi đèn vàng trong hai phút. Chuyền của bạn được giúp nhanh "
                  "cỡ nào?",
    },
    {
        "key": "p10", "num": 10, "title": "An Andon Culture",
        "points": [("A call is useful information", "Một lần gọi Andon thật"),
                   ("Never punish a stop", "Đừng bao giờ phạt"),
                   ("Calls may rise at first", "số lần gọi thường tăng")],
        "example": "Andon calls doubled in month one, then halved by month three.",
        "example_cue": "Trên chuyền của Anjali",
        "script": "Andon chỉ hiệu quả khi mọi người tin nó. Một lần gọi Andon thật là thông tin hữu ích, "
                  "không phải phiền toái. Đừng bao giờ phạt việc dừng, kẻo người ta giấu vấn đề để giữ sản "
                  "lượng. Và hãy chờ điều bất ngờ. Khi vấn đề hiện rõ, số lần gọi thường tăng lúc đầu. Trên "
                  "chuyền của Anjali, lần gọi Andon tăng gấp đôi tháng đầu. Đến tháng thứ ba, giảm một nửa, "
                  "vì nguyên nhân được sửa. Nhóm bạn có gọi không?",
    },
    {
        "key": "p11", "num": 11, "title": "Strongest Controls First",
        "points": [("Eliminate, or prevent by design", "Trước hết, loại bỏ"),
                   ("Detect and stop immediately", "Kế đến, phát hiện"),
                   ("Warnings and inspection last", "Cảnh báo đứng sau")],
        "example": "Good poka yoke: simple, close to the source, hard to bypass, easy to challenge-test.",
        "example_cue": "Một Poka Yoke tốt",
        "script": "Dùng biện pháp mạnh nhất có thể. Trước hết, loại bỏ khả năng sai, hoặc ngăn nó bằng "
                  "thiết kế. Kế đến, phát hiện lỗi và dừng ngay. Cảnh báo đứng sau đó, và kiểm tra ở công "
                  "đoạn sau chỉ là lớp phòng thủ thêm. Một Poka Yoke tốt thì đơn giản, gần nguồn, và khó "
                  "lách. Và dễ thử mỗi ca. Vậy Anjali đã làm gì?",
    },
    {
        "key": "p12", "num": 12, "title": "Anjali's Jidoka Station",
        "points": [("A sensor measures every bead", "đo từng đường keo"),
                   ("Out of limits: dispenser stops", "máy tra keo dừng"),
                   ("Andon, and hold to the last good unit", "Andon gọi")],
        "example": "First real stop: one monitor affected, not 140.",
        "example_cue": "Lần dừng thật đầu tiên",
        "script": "Cô thêm cảm biến hình ảnh đo từng đường keo, ngay sau khi tra. Nếu độ rộng ra ngoài giới "
                  "hạn, máy tra keo dừng, và sản phẩm bị giữ. Andon gọi trưởng nhóm. Mọi thứ từ sản phẩm "
                  "tốt cuối cùng đều được kiểm. Lần dừng thật đầu tiên đến sau hai tuần. Chỉ một máy bị ảnh "
                  "hưởng, không phải một trăm bốn mươi. Nhưng vì sao vòi bị tắc?",
    },
    {
        "key": "p13", "num": 13, "title": "Root Cause After the Stop",
        "points": [("Stopping reveals; analysis improves", "Dừng làm lộ ra"),
                   ("Ask why, with evidence", "Vì sao vòi tắc"),
                   ("Fix it, then standardize", "Nên cô thêm")],
        "example": "Adhesive cured in the nozzle during breaks. No purge step in the standard.",
        "example_cue": "Keo đông cứng",
        "script": "Dừng làm lộ ra vấn đề. Phân tích nguyên nhân gốc biến nó thành cải tiến. Vì sao vòi tắc? "
                  "Keo đông cứng bên trong lúc nghỉ. Vì sao? Không có bước xả sau khi tạm dừng. Vì sao? "
                  "Tiêu chuẩn chưa hề tính đến giờ nghỉ. Nên cô thêm bước xả tự động sau mỗi lần dừng, và "
                  "một bộ giám sát áp suất. PFMEA và SOP cũng được cập nhật. Bạn đo thành công thế nào?",
    },
    {
        "key": "p14", "num": 14, "title": "Measure the Right Things",
        "points": [("First pass yield and escapes", "Theo dõi tỷ lệ đạt lần đầu"),
                   ("thời gian phản hồi Andon", "thời gian phản hồi Andon"),
                   ("Repeat abnormalities", "bất thường lặp lại")],
        "example": "First pass yield: 97.5% → 99.0%. Escapes: zero in 90 days.",
        "example_cue": "Kết quả của Anjali",
        "script": "Đo phản hồi và tái diễn, không chỉ số lần dừng. Theo dõi tỷ lệ đạt lần đầu, và lỗi lọt "
                  "đến khách hàng. Theo dõi thời gian phản hồi Andon, từ lúc gọi đến khi có người giúp. Và "
                  "theo dõi bất thường lặp lại. Chúng phải giảm dần. Kết quả của Anjali rất rõ. Tỷ lệ đạt "
                  "lần đầu tăng một phẩy năm điểm, lên chín mươi chín phần trăm. Không đường keo lỗi nào "
                  "lọt ra trong chín mươi ngày. Ai làm nên tất cả?",
    },
    {
        "key": "p15", "num": 15, "title": "Roles and Your Roadmap",
        "points": [("Operators detect, call and stop", "Công nhân phát hiện"),
                   ("Leaders respond and restore", "Trưởng nhóm phản hồi"),
                   ("A 30-60-90 day rollout", "Triển khai trong")],
        "example": "Days 0–30: define abnormal. 31–60: detect and train. 61–90: fix top repeats.",
        "example_cue": "Ba mươi ngày đầu",
        "script": "Ai cũng có vai trò. Công nhân phát hiện, gọi, dừng và báo sự thật. Trưởng nhóm phản hồi "
                  "nhanh, và khôi phục tiêu chuẩn. Bảo trì giữ cảm biến và khóa liên động hoạt động, còn "
                  "quản lý bảo vệ quyền được dừng. Triển khai trong chín mươi ngày. Ba mươi ngày đầu, định "
                  "nghĩa bất thường và chọn điểm thí điểm. Rồi xây dựng phát hiện và đào tạo. Cuối cùng, "
                  "sửa nguyên nhân lặp lại chính. Bạn bắt đầu từ đâu?",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "flow", "items": [
        {"label": "Detect", "icon": "sensor", "with": 0},
        {"label": "Stop", "icon": "lock", "with": 1},
        {"label": "Correct", "icon": "wrench", "with": 2},
        {"label": "Prevent", "icon": "shield", "tone": "good", "with": 2}]},
    "p02": {"type": "versus", "items": [
        {"label": "Without Jidoka", "sub": "Defects travel, found later", "icon": "cross", "tone": "bad", "with": 0},
        {"label": "With Jidoka", "sub": "Caught at the source", "icon": "check", "tone": "good", "with": 2}],
        "then": {"type": "stat", "value": 140, "icon": "warning", "label": "thin seals by morning",
                 "unit": "found at leak test", "with": "example"}},
    "p03": {"type": "timeline", "items": [
        {"label": "Loom stops on a broken thread", "sub": "Early 1900s", "icon": "gear", "with": 0},
        {"label": "Pillar of TPS", "sub": "TPS", "icon": "stack", "with": 2},
        {"label": "No defects moved on", "sub": "Today", "icon": "shield", "tone": "good", "with": "example"}]},
    "p04": {"type": "versus", "items": [
        {"label": "Watching one machine", "sub": "All shift", "icon": "search", "tone": "bad", "with": 0},
        {"label": "Running two stations", "sub": "And solving problems", "icon": "person", "tone": "good", "with": "example"}]},
    "p05": {"type": "icons", "items": [
        {"label": "Define normal", "icon": "clipboard", "with": 0},
        {"label": "Sense the drift", "icon": "sensor", "with": 1},
        {"label": "Tests, monitors", "icon": "test", "with": 2}],
        "then": {"type": "stat", "value": 2.0, "decimals": 1, "suffix": "–2.4 mm", "icon": "pin", "label": "normal bead width",
                 "unit": "no gaps", "with": "example"}},
    "p06": {"type": "steps", "items": [
        {"label": "Stop or contain", "with": 0},
        {"label": "Correct", "with": 1},
        {"label": "Prevent", "with": 2}]},
    "p07": {"type": "versus", "items": [
        {"label": "Plain automation", "sub": "Kept dispensing all night", "icon": "gear", "tone": "bad", "with": 0},
        {"label": "Jidoka", "sub": "Stops and calls", "icon": "sensor", "tone": "good", "with": 1}]},
    "p08": {"type": "icons", "items": [
        {"label": "No defect forward", "icon": "lock", "with": 0},
        {"label": "No abnormality hidden", "icon": "search", "with": 1},
        {"label": "No repeat without action", "icon": "key", "tone": "good", "with": 2}]},
    "p09": {"type": "icons", "items": [
        {"label": "Green: normal", "sub": "Keep to standard", "icon": "check", "tone": "good", "with": 0},
        {"label": "Yellow: help", "sub": "Leader comes fast", "icon": "person", "with": 1},
        {"label": "Red: stop", "sub": "Contain, escalate", "icon": "warning", "tone": "bad", "with": 2}]},
    "p10": {"type": "bars", "label": "", "note": "Andon calls per week", "with": 2, "items": [
        {"label": "Before", "value": 10, "with": 2},
        {"label": "Month 1", "value": 20, "with": "example"},
        {"label": "Month 3", "value": 10, "tone": "good", "with": "example"}]},
    "p11": {"type": "ladder", "top": "STRONGEST", "bottom": "WEAKEST", "items": [
        {"label": "Eliminate or prevent", "icon": "shape", "with": 0},
        {"label": "Detect and stop", "icon": "sensor", "with": 1},
        {"label": "Warn", "icon": "warning", "with": 2},
        {"label": "Inspect later", "icon": "search", "with": 2}]},
    "p12": {"type": "flow", "items": [
        {"label": "Sensor checks every bead", "icon": "sensor", "with": 0},
        {"label": "Dispenser stops", "icon": "lock", "with": 1},
        {"label": "Andon, hold to last good", "icon": "warning", "with": 2}],
        "then": {"type": "compare", "before": {"label": "Before", "value": 140}, "after": {"label": "With Jidoka", "value": 1},
                 "unit": "monitors affected per nozzle problem", "with": "example"}},
    "p13": {"type": "steps", "items": [
        {"label": "Nozzle blocked", "with": 1},
        {"label": "Adhesive cured in breaks", "with": "example"},
        {"label": "No purge step", "with": "example"},
        {"label": "Auto-purge + pressure monitor", "with": 2}]},
    "p14": {"type": "compare", "before": {"label": "Before", "value": 97.5}, "after": {"label": "After", "value": 99.0},
            "decimals": 1, "suffix": "%", "unit": "first pass yield", "note": "Zero escapes in 90 days", "with": "example"},
    "p15": {"type": "timeline", "items": [
        {"label": "Define abnormal, pilot", "sub": "Days 0–30", "icon": "clipboard", "with": 2},
        {"label": "Detect, train", "sub": "31–60", "icon": "sensor", "with": 2},
        {"label": "Fix top repeats", "sub": "61–90", "icon": "check", "tone": "good", "with": 2}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "What makes Jidoka different from ordinary automation?",
        "options": ["It runs faster",
                    "It detects a defined abnormality, stops, and calls a person",
                    "It needs no people at all"],
        "correct": 1,
        "explanation": "Automation does the work; Jidoka also judges it. It stops on a defined abnormality and "
                       "signals for human help, so defects don't multiply.",
        "q_script": "Kiểm tra nhanh. Điều gì làm Jidoka khác tự động hóa thông thường? Dành vài giây nhé.",
        "a_script": "Là đáp án thứ hai. Nó phát hiện bất thường đã định nghĩa, tự dừng, và gọi người. Nên lỗi "
                    "không nhân lên.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "An operator sees an abnormal seal, but the line is behind target. What should she do?",
        "options": ["Keep going and report it at the end of the shift",
                    "Call Andon and hold the unit, as the stop rules say",
                    "Fix it quietly herself and carry on"],
        "correct": 1,
        "explanation": "No defect forward, no abnormality hidden. Calling Andon and holding the unit protects "
                       "the customer, even when output is behind.",
        "q_script": "Thêm một câu, lần này là tình huống. Công nhân thấy đường keo bất thường, nhưng chuyền "
                    "đang chậm mục tiêu. Cô nên làm gì? Thử nghĩ xem.",
        "a_script": "Gọi Andon, và giữ sản phẩm lại, đúng như quy tắc dừng. Không chuyển lỗi đi tiếp, không "
                    "giấu bất thường, kể cả khi sản lượng đang chậm.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
