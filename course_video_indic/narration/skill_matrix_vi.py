"""skill_matrix in Vietnamese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Vietnamese neural female voice (vi-VN-HoaiMyNeural).

  bash tools/build_hindi.sh skill_matrix_vi --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "sk_vi"
NAME = "skill_matrix_vi"
LANG = "vi"
VOICE = "vi-VN-HoaiMyNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Vietnamese script for the voice. Longest first.
SPOKEN = {
    "Skill Training Matrix": "xờ-kiu tờ-rây-ninh mây-tríc",
    "One Point Lesson": "oan poi lét-xần",
    "Dojo": "Đô-giô",
    "TAKT": "tắc",
    "SOP": "ét ô pê",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Sáng thứ Hai. Bala gọi báo ốm. Anh là người duy nhất chỉnh được tiêu cự ống kính. Đến "
    "mười giờ, cả cụm camera đã dừng. Nghe quen không? Trong bài này, bạn sẽ học Skill "
    "Training Matrix. Bạn sẽ thấy ai thật sự làm được việc gì, thiếu ở đâu, và cách lấp chỗ "
    "thiếu. Cùng theo chân Vikram, trưởng cụm, khi anh lập ma trận cho nhóm mình."
)
OUTRO_SCRIPT = (
    "Vậy, ba điều cần nhớ. Ma trận kỹ năng cho thấy năng lực đã chứng minh, không phải chuyên "
    "cần. Đếm người dự phòng đủ chuẩn cho mọi việc then chốt, ở mọi ca. Và giữ nó luôn sống, "
    "với bằng chứng sau mỗi mức đánh giá. Việc của bạn tuần này. Liệt kê ba trạm then chốt "
    "nhất, và đếm người đủ chuẩn cho mỗi trạm. Làm tốt lắm khi hoàn thành bài này. Tiếp theo, "
    "bạn sẽ học thời gian TAKT, nhịp của chuyền."
)

# One story thread: Vikram's network-camera cell. Operators Asha, Bala, Chitra,
# Deepa; skills ESD, PCB assembly, lens focus, test, packing; L0-L4, L3 = qualified.
# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What a Skill Matrix Is",
        "points": [("Who can do which job, and how well", "ai làm được việc gì"),
                   ("The proven level for each person", "Nó cho thấy cấp độ đã chứng minh"),
                   ("The gaps", "Và nó cho thấy chỗ thiếu"),
                   ("Not an attendance sheet", "Nó không phải bảng chấm công")],
        "example": "Vikram's cell: board assembly, lens focus, test and packing — with approved backups for "
                   "each.",
        "example_cue": "Cụm của Vikram có",
        "script": "Đây là ý chính. Skill Training Matrix là bản ghi trực quan ai làm được việc gì, và giỏi "
                  "đến đâu. Nó cho thấy cấp độ đã chứng minh của từng người, ở từng công đoạn. Và nó cho "
                  "thấy chỗ thiếu. Nó không phải bảng chấm công, hay danh sách khóa học. Cụm của Vikram có "
                  "lắp bo mạch, chỉnh tiêu cự, kiểm tra và đóng gói. Ma trận cho thấy người dự phòng đã "
                  "duyệt cho từng việc. Vì sao điều đó quan trọng với chuyền của bạn?",
    },
    {
        "key": "p02", "num": 2, "title": "Why It Matters",
        "points": [("Plan staffing, cover absences, balance", "Giám sát dùng nó"),
                   ("Confirm competence on critical steps", "Chất lượng dùng nó"),
                   ("A clear path to grow", "Và mọi người thấy")],
        "example": "Skilled at feeder setup ≠ authorized to release a program. Two different skills.",
        "example_cue": "Kỹ thuật viên có thể giỏi",
        "script": "Vì nó nối con người với kết quả. Giám sát dùng nó để xếp người, bù vắng mặt và cân bằng "
                  "chuyền. Chất lượng dùng nó để xác nhận ai đủ năng lực ở bước then chốt. Và mọi người "
                  "thấy rõ đường phát triển. Có một điểm tinh tế. Kỹ thuật viên có thể giỏi cài bộ cấp linh "
                  "kiện, nhưng chưa được phép phát hành chương trình. Đó là hai kỹ năng khác nhau. Ba trạm "
                  "nào thiệt hại nhất nếu chuyên gia duy nhất vắng mặt?",
    },
    {
        "key": "p03", "num": 3, "title": "Matrix Structure",
        "points": [("Rows: people", "Người nằm ở các hàng"),
                   ("Columns: skills", "Kỹ năng nằm ở các cột"),
                   ("Each cell: level + last assessed", "Mỗi ô ghi"),
                   ("Each skill linked to its SOP", "Mỗi kỹ năng gắn"),
                   ("Don't lump tasks into one skill", "Đừng bao giờ gộp")],
        "example": "Production keeps it current; trainers assess; Quality validates the critical skills.",
        "example_cue": "Sản xuất cập nhật ma trận",
        "script": "Bố cục rất đơn giản. Người nằm ở các hàng. Kỹ năng nằm ở các cột. Mỗi ô ghi cấp độ của "
                  "người đó, và lần đánh giá gần nhất. Mỗi kỹ năng gắn với SOP của nó, và mức độ quan "
                  "trọng. Sản xuất cập nhật ma trận. Người đào tạo đánh giá, và Chất lượng xác nhận kỹ năng "
                  "then chốt. Và đây là một quy tắc. Đừng bao giờ gộp nhiều việc khác nhau thành một kỹ "
                  "năng, chỉ để bảng trông đầy. Vậy các cấp độ nghĩa là gì?",
    },
    {
        "key": "p04", "num": 4, "title": "Proficiency Levels L0–L4",
        "points": [("L0 not trained", "Cấp không là"),
                   ("L1 understands safety and sequence", "Cấp một là"),
                   ("L2 works under supervision", "Cấp hai là"),
                   ("L3 qualified to work alone", "Cấp ba là"),
                   ("L4 trains others, troubleshoots", "Cấp bốn là")],
        "example": "A level isn't a permit: machine and safety authorization are recorded separately.",
        "example_cue": "Nhưng cấp độ không phải giấy phép",
        "script": "Dùng thang năm cấp. Cấp không là chưa được đào tạo. Cấp một là bạn hiểu an toàn, trình "
                  "tự và rủi ro chính. Cấp hai là bạn làm được khi có giám sát. Cấp ba là bạn đủ chuẩn làm "
                  "một mình, trong thời gian chu kỳ và giới hạn chất lượng. Cấp bốn là bạn đào tạo được "
                  "người khác và xử lý sự cố. Nhưng cấp độ không phải giấy phép. Quyền vận hành máy và an "
                  "toàn được ghi riêng. Kỹ năng nào ưu tiên trước?",
    },
    {
        "key": "p05", "num": 5, "title": "Find the Critical Skills",
        "points": [("Map every step and its SOP", "Liệt kê mọi bước"),
                   ("Flag safety, quality, customer impact", "Rồi đánh dấu kỹ năng"),
                   ("Rate impact, difficulty, backups", "Chấm điểm tác động"),
                   ("Minimum qualified headcount per shift", "đặt số người đủ chuẩn tối thiểu")],
        "example": "Vikram's cell: lens focus and firmware flashing rank highest; carton handling ranks "
                   "lower.",
        "example_cue": "Ở cụm của Vikram",
        "script": "Bắt đầu từ sơ đồ quy trình. Liệt kê mọi bước, và SOP quy định bước đó. Rồi đánh dấu kỹ "
                  "năng mà một lỗi sẽ ảnh hưởng an toàn, chất lượng hay khách hàng. Chấm điểm tác động, độ "
                  "khó học, và số người dự phòng. Ở cụm của Vikram, chỉnh tiêu cự và nạp phần mềm xếp cao "
                  "nhất. Cài sai ở đó sẽ đến tay khách hàng. Xử lý thùng giấy xếp thấp hơn. Với mỗi kỹ năng "
                  "then chốt, đặt số người đủ chuẩn tối thiểu mỗi ca.",
    },
    {
        "key": "p06", "num": 6, "title": "Assessing Real Skill",
        "points": [("Brief theory check", "Kiểm tra lý thuyết ngắn gọn"),
                   ("Watch real cycles + one abnormal situation", "Xem vài chu kỳ thật"),
                   ("Record date, assessor, results", "Ghi ngày")],
        "example": "A test operator passed the theory but kept missing failed serial scans — she stays at "
                   "level two.",
        "example_cue": "Một nhân viên kiểm tra của Vikram",
        "script": "Vậy làm sao biết ai đó thật sự ở cấp ba? Bạn kiểm tra việc họ thực sự làm được. Kiểm tra "
                  "lý thuyết ngắn gọn, rồi quan sát thực hành. Xem vài chu kỳ thật, và ít nhất một tình "
                  "huống bất thường. Ghi ngày, người đánh giá và kết quả. Một nhân viên kiểm tra của Vikram "
                  "qua lý thuyết dễ dàng. Nhưng cô cứ bỏ sót lỗi quét số sê-ri. Nên tạm thời cô vẫn ở cấp "
                  "hai. Khi nào nên đánh giá lại?",
    },
    {
        "key": "p07", "num": 7, "title": "Training Needs & Gaps",
        "points": [("Reassess after absence or changes", "Đánh giá lại sau"),
                   ("Need = required level − proven level", "Nhu cầu là khoảng cách"),
                   ("Count qualified people vs positions", "Đếm người đủ chuẩn"),
                   ("Find single points of failure", "Hãy tìm kỹ các điểm")],
        "example": "Vikram's shift needs 4 qualified firmware operators and has 2: a gap of 2.",
        "example_cue": "Ca của Vikram cần",
        "script": "Đánh giá lại sau khi vắng lâu, thay đổi quy trình hoặc lỗi lặp lại. Rồi xác định nhu cầu "
                  "đào tạo. Nhu cầu là khoảng cách giữa cấp bạn cần và cấp đã chứng minh. Đếm người đủ "
                  "chuẩn so với các vị trí phải lấp. Ca của Vikram cần bốn người nạp phần mềm đủ chuẩn. Anh "
                  "có hai. Thiếu hai người. Hãy tìm kỹ các điểm chỉ dựa vào một người, như Bala ở chỉnh "
                  "tiêu cự. Lấp khoảng cách thế nào?",
    },
    {
        "key": "p08", "num": 8, "title": "Training Methods",
        "points": [("Structured on-the-job training", "kèm cặp tại chỗ có cấu trúc"),
                   ("Independent assessor checks the result", "Một người đánh giá độc lập"),
                   ("Dojo: safe practice off the line", "Dojo là"),
                   ("One Point Lessons for key points", "One Point Lesson củng cố")],
        "example": "Vikram's packing Dojo uses wrong labels and missing accessories on purpose.",
        "example_cue": "Dojo đóng gói của Vikram",
        "script": "Đào tạo người bằng kèm cặp tại chỗ có cấu trúc. Người đào tạo chuẩn bị, làm mẫu đúng "
                  "nhịp chuẩn, rồi người học thực hành có phản hồi. Một người đánh giá độc lập kiểm tra kết "
                  "quả. Dojo là khu đào tạo ngoài chuyền, nơi mọi người tập an toàn. Dojo đóng gói của "
                  "Vikram cố ý dùng nhãn sai và thiếu phụ kiện. One Point Lesson củng cố từng điểm chính. "
                  "Và nhớ dạy cách phản ứng với sự cố, không chỉ các bước bình thường.",
    },
    {
        "key": "p09", "num": 9, "title": "The 90-Day Training Plan",
        "points": [("Days 1–30: map, define levels, assess", "Trong ba mươi ngày đầu"),
                   ("Days 31–60: train the critical gaps", "Trong ba mươi ngày tiếp"),
                   ("Days 61–90: certify backups, scale up", "Trong ba mươi ngày cuối")],
        "example": "Vikram's first priority: get a second lens focus expert qualified.",
        "example_cue": "Ưu tiên đầu tiên của Vikram",
        "script": "Mỗi kế hoạch đào tạo cần người phụ trách, ngày và kết quả rõ ràng. Đây là bản chín mươi "
                  "ngày. Trong ba mươi ngày đầu, lập bản đồ kỹ năng, định nghĩa cấp độ, và đánh giá hiện "
                  "trạng. Trong ba mươi ngày tiếp, đào tạo chỗ thiếu then chốt, và xác nhận người lên cấp "
                  "ba. Trong ba mươi ngày cuối, chứng nhận người dự phòng và mở rộng. Ưu tiên đầu tiên của "
                  "Vikram rất rõ. Có thêm chuyên gia chỉnh tiêu cự thứ hai đủ chuẩn. Còn của bạn?",
    },
    {
        "key": "p10", "num": 10, "title": "Matrix KPIs",
        "points": [("Độ bao phủ đủ chuẩn", "Độ bao phủ đủ chuẩn hỏi"),
                   ("Mức đạt kỹ năng", "Mức đạt kỹ năng theo dõi"),
                   ("Tỷ lệ đào tạo chéo", "Tỷ lệ đào tạo chéo đếm"),
                   ("chứng nhận hết hạn", "đếm chứng nhận hết hạn")],
        "example": "18 of 24 critical positions covered = 75%. Calculate it per shift.",
        "example_cue": "Vikram có mười tám",
        "script": "Đo sức chống chịu thật, không phải giờ đào tạo. Độ bao phủ đủ chuẩn hỏi bao nhiêu vị trí "
                  "bắt buộc đã có người đủ chuẩn. Mức đạt kỹ năng theo dõi các nâng cấp theo kế hoạch đã "
                  "xác nhận. Tỷ lệ đào tạo chéo đếm người đủ chuẩn từ hai việc trở lên. Và đếm chứng nhận "
                  "hết hạn. Vikram có mười tám trên hai mươi bốn vị trí then chốt được bao phủ. Tức là bảy "
                  "mươi lăm phần trăm. Hãy tính theo từng ca, vì một người không thể đứng hai trạm cùng "
                  "lúc.",
    },
    {
        "key": "p11", "num": 11, "title": "Worked Example: Vikram's Cell",
        "points": [("Asha: board assembly L4", "Asha đạt cấp bốn"),
                   ("Chitra now joins Bala: lens focus L3", "Chitra giờ đã cùng"),
                   ("Chitra, Deepa: test L3+", "Chitra và Deepa đủ chuẩn"),
                   ("Next priority: another focus backup", "Vậy ưu tiên đào tạo tiếp theo")],
        "example": "Focus + test at once: Bala on focus, Deepa on test. Chitra can't do both.",
        "example_cue": "Vậy ai đứng tiêu cự",
        "script": "Đây là ma trận của Vikram sau chín mươi ngày. Asha đạt cấp bốn ở lắp bo mạch. Chitra giờ "
                  "đã cùng Bala đạt cấp ba ở chỉnh tiêu cự. Chitra và Deepa đủ chuẩn ở kiểm tra. Vậy ai "
                  "đứng tiêu cự và kiểm tra cùng lúc? Bala ở tiêu cự, Deepa ở kiểm tra. Chitra không thể "
                  "làm cả hai cùng lúc. Nếu Bala vắng, Chitra phải chuyển sang tiêu cự. Vậy ưu tiên đào tạo "
                  "tiếp theo là gì? Thêm một người dự phòng chỉnh tiêu cự.",
    },
    {
        "key": "p12", "num": 12, "title": "Link to Quality & Safety",
        "points": [("Level + authorization + SOP training", "khi ba điều"),
                   ("Each skill tied to its SOP revision", "Gắn mỗi kỹ năng"),
                   ("Process change → reassess", "Khi quy trình thay đổi"),
                   ("Training never replaces process design", "đào tạo không bao giờ thay")],
        "example": "Vikram's firmware technician was L3 on the old recipe — the new one changed critical "
                   "steps, so he was reassessed.",
        "example_cue": "Kỹ thuật viên nạp phần mềm của Vikram",
        "script": "Ma trận kỹ năng là một hàng rào chất lượng. Một người chỉ nên làm một mình ở bước then "
                  "chốt khi ba điều còn hiệu lực. Cấp độ, quyền vận hành, và đào tạo SOP của họ. Gắn mỗi kỹ "
                  "năng với phiên bản SOP. Khi quy trình thay đổi, hãy đánh giá lại. Kỹ thuật viên nạp phần "
                  "mềm của Vikram ở cấp ba với công thức cũ. Công thức mới đổi các bước then chốt, nên anh "
                  "được đánh giá lại. Và nhớ rằng, đào tạo không bao giờ thay được thiết kế quy trình tốt. "
                  "Phần mềm có giúp được không?",
    },
    {
        "key": "p13", "num": 13, "title": "Digital Matrix & Visual Board",
        "points": [("Unique codes for people and skills", "Dùng mã riêng"),
                   ("Audit trail of every change", "lưu vết mọi thay đổi"),
                   ("Reminders for expiring qualifications", "Đặt nhắc nhở"),
                   ("No self-approval of critical skills", "Đừng để ai tự duyệt")],
        "example": "Vikram's dashboard warns him when an authorization is about to expire.",
        "example_cue": "Bảng điều khiển của Vikram",
        "script": "Có, nếu dữ liệu đáng tin. Ma trận số liên kết đánh giá, phiên bản SOP và kế hoạch ca. "
                  "Dùng mã riêng cho người và kỹ năng, và lưu vết mọi thay đổi. Đặt nhắc nhở cho chứng nhận "
                  "sắp hết hạn. Đừng để ai tự duyệt kỹ năng then chốt của chính mình. Bảng điều khiển của "
                  "Vikram cảnh báo khi một quyền sắp hết hạn. Và đây là một câu hỏi đánh giá. Bạn có đưa ra "
                  "được bằng chứng cho mọi mức cấp ba không?",
    },
    {
        "key": "p14", "num": 14, "title": "Governance & Review",
        "points": [("Daily: qualified staffing at start-up", "Mỗi ngày"),
                   ("Weekly: gaps, cross-training, overdue", "Mỗi tuần"),
                   ("Monthly: coverage, people leaving", "Mỗi tháng"),
                   ("Quarterly: assessor consistency", "Mỗi quý")],
        "example": "Seniority and attendance don't equal qualification.",
        "example_cue": "Thâm niên và chuyên cần",
        "script": "Giữ ma trận sống bằng nhịp rà soát đều đặn. Mỗi ngày, kiểm tra các trạm then chốt có "
                  "người đủ chuẩn khi khởi động. Mỗi tuần, xem chỗ thiếu, đào tạo chéo và đánh giá quá hạn. "
                  "Mỗi tháng, xem độ bao phủ và rủi ro nghỉ việc. Mỗi quý, kiểm tra người đánh giá chấm có "
                  "nhất quán. Và cập nhật cấp độ khi năng lực thật sự thay đổi, không theo lịch. Thâm niên "
                  "và chuyên cần không bằng đủ chuẩn. Sẵn sàng lập ma trận của bạn chưa?",
    },
    {
        "key": "p15", "num": 15, "title": "Templates & Audit",
        "points": [("Matrix: skill, SOP rev, level, expiry", "Ma trận ghi"),
                   ("Assessment form: theory, cycles, safety", "Phiếu đánh giá"),
                   ("A training plan for each gap", "Mỗi chỗ thiếu có"),
                   ("Audit cells against real work", "Rồi rà soát nó")],
        "example": "Another supervisor should see who is qualified today, at a glance.",
        "example_cue": "Một giám sát khác",
        "script": "Dùng biểu mẫu có kiểm soát cho ma trận. Ma trận ghi từng người, kỹ năng, phiên bản SOP, "
                  "cấp độ, ngày đánh giá và ngày hết hạn. Phiếu đánh giá ghi lý thuyết, chu kỳ quan sát, "
                  "kiểm tra an toàn và kết quả. Mỗi chỗ thiếu có một kế hoạch đào tạo. Rồi rà soát nó. Chọn "
                  "vài ô, và đối chiếu bằng chứng với công việc thật tại xưởng. Một giám sát khác phải thấy "
                  "ngay ai đủ chuẩn hôm nay. Đây là hệ thống kiểm soát sống, không phải đồ trang trí.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Who does which job", "icon": "person"}, {"label": "Proven level", "icon": "check"},
        {"label": "The gaps", "icon": "warning", "tone": "bad"},
        {"label": "Not attendance", "icon": "cross", "tone": "bad"}]},
    "p02": {"type": "icons", "items": [
        {"label": "Staffing, absences", "icon": "calendar"},
        {"label": "Competence on critical steps", "icon": "shield"},
        {"label": "A path to grow", "icon": "chartUp", "tone": "good"}]},
    "p03": {"type": "matrix", "cols": ["Lens", "Fasten", "Test", "Pack"], "note": "Illustration: each cell is a proven level", "items": [
        {"label": "Person A", "cells": [3, 4, 2, None], "with": 0},
        {"label": "Person B", "cells": [1, 3, 3, 2], "with": 1},
        {"label": "Person C", "cells": [None, 2, 4, 3], "with": 2}]},
    "p04": {"type": "steps", "items": [
        {"label": "Not trained", "sub": "L0"}, {"label": "Understands", "sub": "L1"},
        {"label": "Supervised", "sub": "L2"}, {"label": "Works alone", "sub": "L3"},
        {"label": "Trains others", "sub": "L4"}]},
    "p05": {"type": "flow", "items": [
        {"label": "Map every step + SOP", "icon": "clipboard"},
        {"label": "Flag safety, quality, customer", "icon": "warning"},
        {"label": "Rate impact, difficulty, backups", "icon": "scale"},
        {"label": "Minimum qualified per shift", "icon": "person", "tone": "good"}],
        "then": {"type": "icons", "with": "example", "items": [
            {"label": "Lens focus", "sub": "Highest risk", "icon": "camera", "tone": "bad", "with": "example"},
            {"label": "Firmware flashing", "sub": "Highest risk", "icon": "chip", "tone": "bad", "with": "example"},
            {"label": "Carton handling", "sub": "Lower", "icon": "box", "with": "example"}]}},
    "p06": {"type": "icons", "items": [
        {"label": "Brief theory check", "icon": "clipboard", "with": 0},
        {"label": "Real cycles + one abnormal", "icon": "search", "with": 1},
        {"label": "Date, assessor, result", "icon": "calendar", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Theory: passed", "icon": "clipboard", "tone": "good", "with": "example"},
            {"label": "Real work: missed failed scans", "icon": "search", "tone": "bad", "with": "example"},
            {"label": "She stays at level 2", "icon": "person", "with": "example"}]}},
    "p07": {"type": "icons", "items": [
        {"label": "Reassess after changes", "icon": "sequence", "with": 0},
        {"label": "Need = required − proven", "icon": "count", "with": 1}],
        "then": {"type": "bars", "label": "", "note": "A gap of 2", "unit": "qualified firmware operators per shift", "with": "example", "items": [
            {"label": "Needed", "value": 4, "with": "example"},
            {"label": "Have", "value": 2, "tone": "bad", "with": "example"}]}},
    "p08": {"type": "icons", "items": [
        {"label": "On-the-job training", "icon": "person"}, {"label": "Independent assessor", "icon": "shield"},
        {"label": "Dojo", "sub": "Safe practice off the line", "icon": "tray"}, {"label": "One Point Lesson", "icon": "clipboard"}]},
    "p09": {"type": "timeline", "items": [
        {"label": "Map skills, define levels, assess", "sub": "Days 1–30", "icon": "clipboard"},
        {"label": "Train the critical gaps", "sub": "31–60", "icon": "person"},
        {"label": "Certify backups, scale up", "sub": "61–90", "icon": "check"}]},
    "p10": {"type": "icons", "items": [
        {"label": "Qualification coverage", "icon": "count"}, {"label": "Skill attainment", "icon": "chartUp"},
        {"label": "Cross-training rate", "icon": "sequence"}, {"label": "Expired qualifications", "icon": "clock", "tone": "bad"}],
        "then": {"type": "stat", "value": 75, "suffix": "%", "icon": "person", "label": "of critical positions covered",
                 "unit": "18 of 24: calculate it per shift", "with": "example"}},
    "p11": {"type": "matrix", "cols": ["Board", "Focus", "Test"], "note": "After 90 days. Focus + test at once: Bala and Deepa. Next: another focus backup.", "items": [
        {"label": "Asha", "cells": [4, None, None], "with": 0},
        {"label": "Bala", "cells": [None, 3, None], "with": 1},
        {"label": "Chitra", "cells": [None, 3, 3], "with": 1},
        {"label": "Deepa", "cells": [None, None, 3], "with": 2}]},
    "p12": {"type": "icons", "items": [
        {"label": "Level", "icon": "person", "with": 0}, {"label": "Authorization", "icon": "key", "with": 0},
        {"label": "SOP training", "icon": "clipboard", "with": 0},
        {"label": "Process change: reassess", "icon": "sequence", "with": 2}]},
    "p13": {"type": "icons", "items": [
        {"label": "Unique codes", "icon": "barcode"}, {"label": "Audit trail", "icon": "sequence"},
        {"label": "Expiry reminders", "icon": "clock"}, {"label": "No self-approval", "icon": "cross", "tone": "bad"}]},
    "p14": {"type": "timeline", "items": [
        {"label": "Qualified staffing at start-up", "sub": "Daily", "icon": "person"},
        {"label": "Gaps, cross-training, overdue", "sub": "Weekly", "icon": "calendar"},
        {"label": "Coverage, people leaving", "sub": "Monthly", "icon": "chartUp"},
        {"label": "Assessor consistency", "sub": "Quarterly", "icon": "scale"}]},
    "p15": {"type": "doc", "items": [
        {"label": "Skill matrix · Cell 2 · Rev C", "icon": "label", "with": 0},
        {"label": "Skill · SOP rev · level · expiry", "icon": "clipboard", "with": 0},
        {"label": "Assessment: theory, cycles, safety", "icon": "test", "with": 1},
        {"label": "A training plan for each gap", "icon": "calendar", "with": 2},
        {"label": "Audited against real work", "icon": "search", "with": 3}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p07",
        "question": "An operator has finished the training course but hasn't been assessed yet. Can they be "
                    "counted as L3?",
        "options": ["Yes — the course is complete", "No — L3 needs demonstrated, assessed performance",
                    "Yes, if they've worked there a long time"],
        "correct": 1,
        "explanation": "Attendance and seniority aren't competence. Level 3 means independent performance proven "
                       "by an assessment with evidence.",
        "q_script": "Kiểm tra nhanh. Một công nhân đã học xong khóa đào tạo, nhưng chưa được đánh giá. Có thể "
                    "tính họ là cấp ba không? Hãy nghĩ vài giây.",
        "a_script": "Không. Cấp ba cần năng lực đã được đánh giá và chứng minh. Đi học một khóa không giống "
                    "với đủ chuẩn.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "Only one person on the shift is qualified on lens focus, and output depends on it. What "
                    "should the cell leader do FIRST?",
        "options": ["Train everyone on every skill", "Qualify a backup for lens focus as the top priority",
                    "Ask the expert never to take leave", "Train low-risk skills first because they're quicker"],
        "correct": 1,
        "explanation": "A single-point dependency on a critical skill is the biggest risk. Prioritize qualifying "
                       "a backup there, then widen cross-training.",
        "q_script": "Thêm một câu, lần này là tình huống. Chỉ một người trong ca đủ chuẩn chỉnh tiêu cự, và "
                    "cả cụm phụ thuộc vào đó. Trưởng cụm nên làm gì trước tiên? Hãy suy nghĩ.",
        "a_script": "Trước hết, cho người dự phòng đủ chuẩn chỉnh tiêu cự. Chỉ một người ở kỹ năng then chốt "
                    "là rủi ro lớn nhất. Rồi mở rộng đào tạo chéo.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
