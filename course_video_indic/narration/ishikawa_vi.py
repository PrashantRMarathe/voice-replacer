"""ishikawa in Vietnamese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Vietnamese neural female voice (vi-VN-HoaiMyNeural).

  bash tools/build_hindi.sh ishikawa_vi --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "ik_vi"
NAME = "ishikawa_vi"
LANG = "vi"
VOICE = "vi-VN-HoaiMyNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Vietnamese script for the voice. Longest first.
SPOKEN = {
    "Kaoru Ishikawa": "Ca-ô-ru I-si-ca-oa",
    "Ishikawa": "I-si-ca-oa",
    "Pareto": "Pa-rê-tô",
    "Jidoka": "Dzi-đô-ca",
    "Gemba": "Ghem-ba",
    "PFMEA": "pê ép em-mờ e a",
    "SOP": "ét ô pê",
    "ESD": "e ét đê",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Lỗi kiểm tra cổng trên chuyền switch tăng sáu lần trong một tuần. Cuộc họp đầu kéo dài "
    "hai giờ. Kết quả chỉ một quyết định. Mua máy kiểm tra mới. Nghe quen không? Trong bài "
    "này, bạn sẽ học biểu đồ Ishikawa, còn gọi là xương cá. Bạn sẽ biết cách tìm nguyên nhân "
    "thật rộng, rồi chứng minh nguyên nhân thật trước khi tiêu một đồng rupi. Cùng theo chân "
    "Nikhil, kỹ sư chất lượng trên chuyền switch mạng."
)
OUTRO_SCRIPT = (
    "Vậy, nhớ ba điều. Bắt đầu với kết quả rõ ràng, đo được ở đầu cá. Tìm rộng qua sáu M, "
    "không đổ lỗi. Và coi mỗi xương là phỏng đoán đến khi có bằng chứng. Việc của bạn tuần "
    "này. Vẽ xương cá cho một vấn đề lặp lại, và chọn ba nguyên nhân sẽ thử trước. Bạn đã "
    "hoàn thành bài học rất tốt. Tiếp theo, bạn sẽ học Jidoka."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What a Fishbone Is",
        "points": [("One problem at the head", "Một vấn đề nằm"),
                   ("Possible causes on the bones", "nguyên nhân có thể"),
                   ("A team thinking tool", "Đây là công cụ nhóm")],
        "example": "Nikhil's problem: network switches failing the port-link test.",
        "example_cue": "Vấn đề của Nikhil",
        "script": "Biểu đồ Ishikawa trông như bộ xương cá. Một vấn đề nằm ở đầu. Mọi nguyên nhân có thể tỏa "
                  "ra theo các xương, chia thành nhóm. Đây là công cụ nhóm, nên ai cũng thấy toàn bộ việc "
                  "tìm kiếm trên một trang. Nó giúp bạn không vội theo ý đầu tiên. Vấn đề của Nikhil là "
                  "switch mạng trượt bài kiểm tra kết nối cổng. Công cụ này từ đâu ra?",
    },
    {
        "key": "p02", "num": 2, "title": "Origins, and Its Limits",
        "points": [("Kaoru Ishikawa, quality pioneer", "Kaoru Ishikawa"),
                   ("One of seven basic quality tools", "bảy công cụ chất lượng cơ bản"),
                   ("Shows possible causes, proves nothing", "không chứng minh")],
        "example": "Buying a new tester was a guess. The fishbone would make it one guess among many.",
        "example_cue": "Mua máy kiểm tra mới",
        "script": "Nó được Kaoru Ishikawa, chuyên gia chất lượng Nhật Bản, phổ biến. Đây là một trong bảy "
                  "công cụ chất lượng cơ bản. Nhưng điều quan trọng là. Nó chỉ ra nguyên nhân có thể, và "
                  "không chứng minh cái nào. Bằng chứng đến sau, từ quan sát, đo lường và thử nghiệm. Mua "
                  "máy kiểm tra mới chỉ là phỏng đoán. Xương cá biến nó thành một phỏng đoán giữa nhiều "
                  "cái. Vậy con cá trông thế nào?",
    },
    {
        "key": "p03", "num": 3, "title": "Anatomy of the Fish",
        "points": [("Head: the effect", "Đầu cá là"),
                   ("Spine and major bones: cause families", "Xương sống nối"),
                   ("Minor bones: specific causes", "Xương nhỏ chứa")],
        "example": "Write a cause as “suspected” until it's proven.",
        "example_cue": "Quy tắc của Nikhil",
        "script": "Đọc từ trái sang phải. Đầu cá là kết quả, vấn đề bạn muốn giải. Xương sống nối mọi thứ "
                  "vào đó. Xương lớn là nhóm nguyên nhân, như máy hay phương pháp. Xương nhỏ chứa nguyên "
                  "nhân cụ thể, xương nhỏ hơn đi sâu hơn nữa. Quy tắc của Nikhil rất đơn giản. Mọi nguyên "
                  "nhân đều bị nghi, đến khi được chứng minh. Đầu cá ghi gì?",
    },
    {
        "key": "p04", "num": 4, "title": "A Sharp Effect",
        "points": [("What, where, when, how much", "Hãy nói cái gì hỏng"),
                   ("A baseline and a denominator", "Thêm mức nền"),
                   ("One defect mode at a time", "Mỗi lần chỉ một")],
        "example": "“Port-link failures on switch Line 3 rose from 5 to 32 per 1,000 this week.”",
        "example_cue": "Nikhil viết",
        "script": "Đầu cá mơ hồ cho con cá mơ hồ. Ghi chất lượng kém chẳng giúp ai. Hãy nói cái gì hỏng, ở "
                  "đâu, khi nào, bao nhiêu. Thêm mức nền, và mẫu số rõ ràng. Mỗi lần chỉ một dạng lỗi. "
                  "Nikhil viết một câu. Lỗi kết nối cổng trên chuyền switch số ba tăng từ năm lên ba mươi "
                  "hai trên một nghìn trong tuần này. Bạn thấy rõ hơn bao nhiêu chưa?",
    },
    {
        "key": "p05", "num": 5, "title": "The 6M: People, Machine, Method",
        "points": [("People: skill, workload, handover", "Con người gồm"),
                   ("Machine: wear, settings, maintenance", "Máy gồm"),
                   ("Method: sequence, SOP, changeover", "Phương pháp gồm")],
        "example": "Use the families as prompts, not rigid boxes.",
        "example_cue": "Dùng chúng để gợi ý",
        "script": "Đa số nhóm dùng sáu nhóm, gọi là sáu M. Con người gồm kỹ năng, đào tạo, khối lượng việc "
                  "và bàn giao. Máy gồm mòn đồ gá, cài đặt, bảo trì và phần mềm. Phương pháp gồm trình tự, "
                  "SOP, chuyển đổi và kiểm tra cài đặt. Với mỗi nhóm, hỏi đội một câu. Cái này có giải "
                  "thích được kết quả không? Dùng chúng để gợi ý, không phải ô cứng nhắc. Một nguyên nhân "
                  "có thể thuộc hai nhóm. Còn ba M kia?",
    },
    {
        "key": "p06", "num": 6, "title": "Material, Measurement, Environment",
        "points": [("Material: supplier, lot, handling", "Vật liệu gồm"),
                   ("Measurement: gauges, test limits, false rejects", "Đo lường gồm"),
                   ("Environment: ESD, humidity, dust, heat", "Môi trường gồm")],
        "example": "Measurement is the one teams forget. Is the tester itself telling the truth?",
        "example_cue": "Đo lường là nhóm",
        "script": "Vật liệu gồm biến động nhà cung cấp, sai lô, và hư hỏng khi vận chuyển. Đo lường gồm "
                  "dụng cụ đo, giới hạn kiểm tra, hiệu chuẩn và loại sai. Môi trường gồm ESD, độ ẩm, bụi, "
                  "ánh sáng và nhiệt. Đo lường là nhóm hay bị quên nhất. Chính máy kiểm tra có nói thật "
                  "không? Hãy nhớ câu hỏi đó. Đồ gá kiểm tra mòn có thể đánh trượt hàng tốt cả ngày. Trước "
                  "khi vẽ, bạn nên thu thập gì?",
    },
    {
        "key": "p07", "num": 7, "title": "Collect Evidence First",
        "points": [("A Pareto of defect types", "biểu đồ Pareto"),
                   ("Split by shift, lot, station, tester", "Tách dữ liệu"),
                   ("Compare good units with bad", "So sánh hàng tốt")],
        "example": "Failures clustered on two of the four test stations.",
        "example_cue": "Lần tách đầu của Nikhil",
        "script": "Mang dữ liệu vào phòng họp. Bắt đầu với biểu đồ Pareto các loại lỗi, để xử lý loại lớn "
                  "nhất. Tách dữ liệu theo ca, lô, trạm và máy kiểm tra. So sánh hàng tốt với hàng lỗi, "
                  "cạnh nhau. Lần tách đầu của Nikhil gây bất ngờ. Phần lớn lỗi đến từ chỉ hai trong bốn "
                  "trạm kiểm tra. Chỉ từ đó, bạn sẽ nghi gì?",
    },
    {
        "key": "p08", "num": 8, "title": "Build It: Eight Steps",
        "points": [("Define the effect, gather the team", "Xác định kết quả"),
                   ("Draw the bones, brainstorm, no blame", "Vẽ đầu"),
                   ("Ask why, merge, prioritize", "Hỏi vì sao điều này"),
                   ("Assign owners to test causes", "Giao người phụ trách")],
        "example": "Nikhil's team: production, quality, test, maintenance and stores.",
        "example_cue": "Nhóm của Nikhil",
        "script": "Làm theo tám bước. Xác định kết quả, và lập nhóm liên phòng ban. Vẽ đầu, xương sống và "
                  "các nhóm. Động não nguyên nhân, không tranh cãi, không đổ lỗi. Hỏi vì sao điều này có "
                  "thể xảy ra, để đi sâu. Gộp trùng lặp, và ưu tiên bằng dữ liệu. Giao người phụ trách thử "
                  "từng nguyên nhân. Nhóm của Nikhil gồm sản xuất, chất lượng, kiểm tra, bảo trì và kho. "
                  "Sao lại có kho?",
    },
    {
        "key": "p09", "num": 9, "title": "Nikhil's Fishbone",
        "points": [("Machine: press-fit height drift", "Máy có"),
                   ("Measurement: worn test cables", "Đo lường có"),
                   ("Material, method, people, environment", "Các xương khác")],
        "example": "Twenty-three possible causes in forty minutes.",
        "example_cue": "Trong bốn mươi phút",
        "script": "Vì lỗi vật liệu thường bắt đầu ở kho. Đây là điều nhóm tìm thấy. Máy có dụng cụ ép có độ "
                  "cao chặn có thể lệch. Đo lường có cáp kiểm tra loopback, đã cắm hàng nghìn lần. Các "
                  "xương khác có lô cổng mới từ nhà cung cấp, thiếu kiểm tra độ cắm, đội tạm thời và hồ sơ "
                  "ESD. Trong bốn mươi phút, họ có hai mươi ba nguyên nhân có thể. Bạn thử cái nào trước?",
    },
    {
        "key": "p10", "num": 10, "title": "Fishbone, Then Five Whys",
        "points": [("Fishbone goes wide", "Xương cá đi rộng"),
                   ("Five whys goes deep", "Năm lần tại sao đi sâu"),
                   ("Never stop at operator error", "đừng bao giờ dừng")],
        "example": "Why worn cables? No change limit. Why? Cables weren't in the maintenance plan.",
        "example_cue": "Lấy cáp kiểm tra",
        "script": "Dùng hai công cụ cùng nhau. Xương cá đi rộng, để tìm ứng viên. Năm lần tại sao đi sâu, "
                  "theo một hướng đã chọn. Lấy cáp kiểm tra. Vì sao chúng mòn? Không ai thay. Vì sao? Chúng "
                  "không có trong kế hoạch bảo trì nào. Và đừng bao giờ dừng ở lỗi người vận hành. Hỏi điều "
                  "gì khiến lỗi có thể xảy ra. Nhưng chuỗi thuyết phục vẫn chưa là bằng chứng. Chứng minh "
                  "nguyên nhân thế nào?",
    },
    {
        "key": "p11", "num": 11, "title": "Prove It: The Evidence Ladder",
        "points": [("Observe it at the gemba", "Quan sát tình trạng tại Gemba"),
                   ("Trace and measure", "Truy lỗi"),
                   ("Experiment, then replicate", "Làm thí nghiệm có kiểm soát")],
        "example": "Votes don't count. A single good trial isn't proof either.",
        "example_cue": "Biểu quyết không phải",
        "script": "Leo thang bằng chứng. Quan sát tình trạng tại Gemba. Truy lỗi về lô, ca, trạm và thiết "
                  "bị. Đo bằng dụng cụ đã hiệu chuẩn. Làm thí nghiệm có kiểm soát, đổi từng yếu tố một. Rồi "
                  "lặp lại, để thấy hiệu ứng thật sự biến mất. Biểu quyết không phải bằng chứng. Một lần "
                  "thử tốt cũng chưa phải. Vậy Nikhil đã chứng minh gì?",
    },
    {
        "key": "p12", "num": 12, "title": "Two Causes, Both Real",
        "points": [("Worn cables: false failures", "Cáp mới cắt"),
                   ("Press height drift: real failures", "điểm chặn máy ép"),
                   ("Causes can coexist", "Hai nguyên nhân")],
        "example": "Retest with new cables: 6 of 10 'failed' switches passed. The other 4 had shallow ports.",
        "example_cue": "Anh kiểm tra lại",
        "script": "Anh kiểm tra lại mười switch lỗi, với cáp mới tinh. Sáu cái đạt. Cáp mới cắt lỗi giả "
                  "ngay lập tức. Bốn cái kia lỗi thật. Cổng của chúng cắm nông, vì điểm chặn máy ép đã "
                  "lệch. Hai nguyên nhân, đều thật, cùng lúc. Chuyện này hay gặp hơn bạn nghĩ. Chỉ sửa một "
                  "thì còn nửa vấn đề. Máy kiểm tra mới chẳng sửa được cái nào. Vậy bạn sẽ làm gì?",
    },
    {
        "key": "p13", "num": 13, "title": "Strong Corrective Actions",
        "points": [("Design it out before retraining", "Loại bỏ nguyên nhân bằng thiết kế"),
                   ("Locks, interlocks, counters", "Dùng khóa"),
                   ("Update SOP, PFMEA, control plan", "cập nhật SOP")],
        "example": "Cable insertion counter with a change limit. Press height check and lock at every shift "
                   "start.",
        "example_cue": "Nhóm của Nikhil gắn",
        "script": "Loại bỏ nguyên nhân bằng thiết kế, trước khi dựa vào nhắc nhở hay đào tạo lại. Dùng "
                  "khóa, khóa liên động, bộ đếm và đồ gá. Rồi cập nhật SOP, PFMEA, kế hoạch kiểm soát và "
                  "đào tạo, cùng lúc. Nhóm của Nikhil gắn bộ đếm lần cắm cho mỗi cáp kiểm tra, có giới hạn "
                  "thay. Độ cao máy ép được kiểm và khóa mỗi đầu ca. Làm sao biết nó hiệu quả?",
    },
    {
        "key": "p14", "num": 14, "title": "Prove It Worked",
        "points": [("Set the target before you start", "Đặt mục tiêu"),
                   ("A fixed window and sample size", "khung thời gian"),
                   ("32 → 4 per 1,000, held for 30 days", "Lỗi giảm")],
        "example": "Zero false failures from worn cables, over 30 production days.",
        "example_cue": "Không một lỗi giả",
        "script": "Đặt mục tiêu trước khi thay đổi, không phải sau khi thấy kết quả. Chọn khung thời gian "
                  "và cỡ mẫu cố định. Nikhil chọn ba mươi ngày sản xuất. Anh còn thử bộ đếm với cáp mòn, để "
                  "chứng minh nó chặn được. Lỗi giảm từ ba mươi hai trên một nghìn xuống bốn, và giữ "
                  "nguyên. Không một lỗi giả nào do cáp mòn. Ngân sách máy kiểm tra quay lại ngăn kéo. Bạn "
                  "nên tránh những sai lầm nào?",
    },
    {
        "key": "p15", "num": 15, "title": "Mistakes and Best Practices",
        "points": [("Vague effects and mixed defects", "Kết quả mơ hồ"),
                   ("Missing functions in the room", "Bỏ sót"),
                   ("No validation after the session", "Dừng sau động não")],
        "example": "Keep rejected causes on the chart, with the evidence that ruled them out.",
        "example_cue": "Giữ nguyên nhân bị loại",
        "script": "Cẩn thận vài sai lầm. Kết quả mơ hồ, hoặc trộn nhiều lỗi. Bỏ sót bảo trì, kiểm tra hay "
                  "kho. Ghi người vận hành cẩu thả thay vì xem hệ thống. Dừng sau động não, không thử, "
                  "không người phụ trách. Giữ nguyên nhân bị loại trên biểu đồ, kèm bằng chứng loại nó. "
                  "Nhóm sau sẽ cảm ơn bạn. Bạn từng thấy sai lầm nào?",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "flow", "items": [
        {"label": "Possible causes", "icon": "search", "with": 1},
        {"label": "Cause families", "icon": "stack", "with": 1},
        {"label": "The problem", "sub": "At the head", "icon": "warning", "tone": "bad", "with": 0}]},
    "p02": {"type": "versus", "items": [
        {"label": "Proof", "sub": "Not from the fishbone", "icon": "cross", "tone": "bad", "with": 2},
        {"label": "Possible causes", "sub": "What it shows", "icon": "search", "tone": "good", "with": 2}]},
    "p03": {"type": "icons", "items": [
        {"label": "Head", "sub": "The effect", "icon": "warning", "with": 0},
        {"label": "Major bones", "sub": "Cause families", "icon": "stack", "with": 1},
        {"label": "Minor bones", "sub": "Specific causes", "icon": "search", "with": 2}]},
    "p04": {"type": "versus", "items": [
        {"label": "“Quality is bad”", "sub": "Vague", "icon": "cross", "tone": "bad", "with": 0},
        {"label": "5 → 32 per 1,000", "sub": "Line 3, port-link, this week", "icon": "check", "tone": "good", "with": "example"}]},
    "p05": {"type": "icons", "items": [
        {"label": "People", "icon": "person", "with": 0},
        {"label": "Machine", "icon": "gear", "with": 1},
        {"label": "Method", "icon": "clipboard", "with": 2}]},
    "p06": {"type": "icons", "items": [
        {"label": "Material", "icon": "box", "with": 0},
        {"label": "Measurement", "icon": "scale", "tone": "bad", "with": 1},
        {"label": "Environment", "icon": "wave", "with": 2}]},
    "p07": {"type": "bars", "label": "", "note": "Port-link failures by test station", "with": "example", "items": [
        {"label": "T1", "value": 14, "tone": "bad", "with": "example"},
        {"label": "T2", "value": 3, "with": "example"},
        {"label": "T3", "value": 12, "tone": "bad", "with": "example"},
        {"label": "T4", "value": 3, "with": "example"}]},
    "p08": {"type": "steps", "items": [
        {"label": "Define, team", "with": 0}, {"label": "Draw, brainstorm", "with": 1},
        {"label": "Why? Merge, rank", "with": 2}, {"label": "Owners test", "with": 3}]},
    "p09": {"type": "icons", "items": [
        {"label": "Machine", "sub": "Press height drift", "icon": "gear", "with": 0},
        {"label": "Measurement", "sub": "Worn test cables", "icon": "scale", "with": 1},
        {"label": "Material", "sub": "New port lot", "icon": "box", "with": 2},
        {"label": "Method", "sub": "No engagement check", "icon": "clipboard", "with": 2},
        {"label": "People", "sub": "Temporary crew", "icon": "person", "with": 2},
        {"label": "Environment", "sub": "ESD records", "icon": "wave", "with": 2}],
        "then": {"type": "stat", "value": 23, "icon": "search", "label": "possible causes in 40 minutes",
                 "unit": "every one still a guess", "with": "example"}},
    "p10": {"type": "steps", "items": [
        {"label": "Cables worn", "with": "example"},
        {"label": "Never replaced", "with": "example"},
        {"label": "Not in the maintenance plan", "with": "example"}]},
    "p11": {"type": "ladder", "top": "STRONGEST", "bottom": "WEAKEST", "items": [
        {"label": "Replicate", "icon": "check", "with": 2},
        {"label": "Experiment", "icon": "test", "with": 2},
        {"label": "Trace and measure", "icon": "scale", "with": 1},
        {"label": "Observe", "icon": "search", "with": 0}]},
    "p12": {"type": "bars", "label": "", "note": "10 failed switches retested with new cables: 6 passed, 4 had shallow ports", "with": "example", "items": [
        {"label": "False fails", "value": 6, "with": "example"},
        {"label": "Real fails", "value": 4, "tone": "bad", "with": "example"}]},
    "p13": {"type": "flow", "items": [
        {"label": "Cable insertion counter", "icon": "count", "with": "example"},
        {"label": "Press height lock", "icon": "lock", "with": "example"},
        {"label": "SOP, PFMEA, control plan", "icon": "clipboard", "tone": "good", "with": 2}]},
    "p14": {"type": "compare", "before": {"label": "Before", "value": 32}, "after": {"label": "After", "value": 4},
            "unit": "port-link failures per 1,000 switches", "note": "Held for 30 production days", "with": 2},
    "p15": {"type": "icons", "items": [
        {"label": "Vague effect", "icon": "warning", "tone": "bad", "with": 0},
        {"label": "Missing functions", "icon": "person", "tone": "bad", "with": 1},
        {"label": "No validation", "icon": "cross", "tone": "bad", "with": 2},
        {"label": "Keep rejected causes", "icon": "clipboard", "tone": "good", "with": "example"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "Which is the best effect to put at the head of a fishbone?",
        "options": ["“Quality problems on the switch line”",
                    "“Port-link failures on Line 3 rose from 5 to 32 per 1,000 this week”",
                    "“The tester is bad”"],
        "correct": 1,
        "explanation": "A good head names one defect, the place, the period and the size, with a baseline. “The "
                       "tester is bad” is already a cause.",
        "q_script": "Kiểm tra nhanh. Đâu là kết quả tốt nhất để đặt ở đầu xương cá? Nghĩ vài giây nhé.",
        "a_script": "Là câu thứ hai. Nó nêu một lỗi, nơi xảy ra, thời gian và mức độ. Câu cuối đã là một "
                    "nguyên nhân.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "After brainstorming, the team votes “operator carelessness” as the top cause. What next?",
        "options": ["Retrain the operators: the team agreed",
                    "Ask what made the error possible, and test causes with evidence",
                    "Add a warning sign at the station"],
        "correct": 1,
        "explanation": "A vote isn't evidence, and carelessness isn't a controllable cause. Ask which process "
                       "condition made the error possible, then prove it.",
        "q_script": "Thêm một câu, lần này là tình huống. Sau động não, nhóm biểu quyết người vận hành cẩu "
                    "thả là nguyên nhân hàng đầu. Tiếp theo nên làm gì? Hãy suy nghĩ.",
        "a_script": "Hỏi điều gì khiến lỗi xảy ra, rồi thử từng nguyên nhân. Biểu quyết không phải bằng "
                    "chứng. Cẩu thả không phải nguyên nhân bạn kiểm soát được.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
