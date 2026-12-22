"""design_thinking in Vietnamese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Vietnamese neural female voice (vi-VN-HoaiMyNeural).

  bash tools/build_hindi.sh design_thinking_vi --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "dt_vi"
NAME = "design_thinking_vi"
LANG = "vi"
VOICE = "vi-VN-HoaiMyNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Vietnamese script for the voice. Longest first.
SPOKEN = {
    "Elimination of Waste": "i-li-mi-nây-sần ộp guết",
    "Design Thinking": "đi-zai thinh-kinh",
    "Poka Yoke": "Pô-ca Dô-kê",
    "SCAMPER": "xờ-cam-pơ",
    "Kaizen": "Cai-zen",
    "Gemba": "Ghem-ba",
    "TAKT": "tắc",
    "A3": "a ba",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Chuyền đóng gói liên tục trượt mục tiêu. Nhãn sai cứ lọt qua. Ý đầu tiên là mua máy in "
    "nhanh hơn, rất tốn tiền. Không ai hỏi người đóng gói. Nghe quen không? Trong bài này, "
    "bạn sẽ học Design Thinking. Bạn sẽ biết cách hiểu người làm việc, giải đúng vấn đề và "
    "thử ý tưởng với chi phí thấp. Cùng theo chân Pooja, kỹ sư cải tiến ở nhà máy thiết bị y "
    "tế."
)
OUTRO_SCRIPT = (
    "Vậy, ba điều cần nhớ. Bắt đầu từ người làm việc, và quan sát trước khi quyết định. Xác "
    "định nhu cầu mà không giấu giải pháp bên trong. Và thử nhỏ, đo cả kết quả lẫn việc mọi "
    "người có thật sự dùng. Hành động của bạn tuần này. Xem mười chu kỳ của một việc khó, và "
    "nói chuyện với ba người làm việc đó. Làm tốt lắm khi hoàn thành bài này. Tiếp theo, bạn "
    "sẽ học Elimination of Waste."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Design Thinking Is",
        "points": [("Start with the people in the process", "bắt đầu từ con người"),
                   ("Empathize, define, ideate", "Bạn thấu cảm"),
                   ("Prototype and test, then repeat", "Rồi bạn làm mẫu thử")],
        "example": "Pooja's packing station: infusion pumps, labels, and packers nobody had asked.",
        "example_cue": "Thử thách của Pooja",
        "script": "Design Thinking là cách giải quyết vấn đề bắt đầu từ con người trong quy trình. Người "
                  "làm việc, hỗ trợ, hay nhận kết quả. Bạn thấu cảm, bằng cách quan sát công việc thật. Bạn "
                  "xác định nhu cầu thật, và nghĩ ra nhiều phương án. Rồi bạn làm mẫu thử nhỏ, thử nghiệm "
                  "và rút ra bài học. Và lặp lại. Thử thách của Pooja là trạm đóng gói bơm truyền dịch. Vậy "
                  "nó hợp với Lean thế nào?",
    },
    {
        "key": "p02", "num": 2, "title": "Design Thinking and Lean",
        "points": [("It doesn't replace Lean tools", "Nó không thay thế A3"),
                   ("It finds the right problem first", "Nó giúp bạn tìm"),
                   ("People adopt what they help design", "Mọi người dùng")],
        "example": "Last year's new packing method lasted two weeks. The packers went back to the old way.",
        "example_cue": "Năm ngoái",
        "script": "Nó không thay thế A3, Kaizen hay Poka Yoke. Nó giúp bạn tìm đúng vấn đề trước khi chọn "
                  "công cụ. Lean loại bỏ lãng phí. Design Thinking đảm bảo thay đổi hợp với người thật và "
                  "việc thật. Và đây là điểm cộng. Mọi người dùng thứ họ góp tay thiết kế. Năm ngoái, một "
                  "cách đóng gói mới chỉ trụ được hai tuần. Rồi người đóng gói lặng lẽ quay về cách cũ. "
                  "Theo bạn vì sao?",
    },
    {
        "key": "p03", "num": 3, "title": "Working Principles",
        "points": [("Observe without assuming", "Quan sát mà không cho rằng"),
                   ("Separate facts from opinions", "Tách sự thật"),
                   ("Prototype small before big changes", "Thử ý tưởng nhỏ"),
                   ("Measure results and acceptance", "Đo cả kết quả")],
        "example": "Pooja's rule: “Show me” before “tell me”.",
        "example_cue": "Quy tắc của Pooja",
        "script": "Vài nguyên tắc giúp bạn trung thực. Quan sát mà không cho rằng mình đã biết đáp án. Tách "
                  "sự thật khỏi ý kiến, và khỏi giải pháp đề xuất. Xem công nhân và nhóm hỗ trợ là người "
                  "dùng của bạn. Thử ý tưởng nhỏ, trước khi đổi cả quy trình. Đo cả kết quả, và việc mọi "
                  "người có thật sự chấp nhận thay đổi. Quy tắc của Pooja rất đơn giản. Cho tôi xem, trước "
                  "khi kể. Bạn hay bỏ qua điều nào nhất?",
    },
    {
        "key": "p04", "num": 4, "title": "What It Prevents",
        "points": [("Automating a broken process", "Tự động hóa một quy trình lỗi"),
                   ("Fixing only the visible symptom", "Chỉ sửa"),
                   ("Solutions people can't follow", "Ép một giải pháp"),
                   ("Big spending before testing", "Và chi lớn")],
        "example": "The faster printer: a big spend, on a problem nobody had checked.",
        "example_cue": "Máy in nhanh hơn",
        "script": "Sao phải làm vậy? Vì nó tránh được những sai lầm đắt giá. Tự động hóa một quy trình lỗi "
                  "mà bạn chưa hiểu rõ. Chỉ sửa triệu chứng nhìn thấy. Ép một giải pháp mà người ta không "
                  "theo được khi ca bận. Và chi lớn, trước khi thử một giả định nào. Máy in nhanh hơn là ví "
                  "dụ điển hình. Chi lớn, cho một vấn đề chưa ai kiểm tra. Vậy bạn sẽ theo những bước nào?",
    },
    {
        "key": "p05", "num": 5, "title": "Five Stages, One Loop",
        "points": [("Empathize · Define · Ideate", "Thấu cảm hỏi"),
                   ("Prototype · Test", "Làm mẫu thử hỏi"),
                   ("Desirable, feasible, viable", "Câu trả lời tốt là"),
                   ("Move on with evidence, not meetings", "Sang giai đoạn sau")],
        "example": "Pooja's gate: no ideas until she had real observations and a baseline.",
        "example_cue": "Pooja đặt một cửa chặn",
        "script": "Có năm giai đoạn, và bạn có thể quay lại. Thấu cảm hỏi người dùng trải qua gì. Xác định "
                  "hỏi vấn đề nào quan trọng nhất. Lên ý tưởng hỏi điều gì giải được nó. Làm mẫu thử hỏi nó "
                  "chạy ra sao. Thử nghiệm hỏi nó có tạo giá trị không. Câu trả lời tốt là đáng muốn, khả "
                  "thi và bền vững. Sang giai đoạn sau khi có bằng chứng, không phải vì họp xong. Pooja đặt "
                  "một cửa chặn. Không ý tưởng nếu chưa quan sát. Sẵn sàng quan sát chưa?",
    },
    {
        "key": "p06", "num": 6, "title": "Empathize at the Gemba",
        "points": [("Observe across shifts", "Xem nhiều chu kỳ"),
                   ("Interview after you observe", "Rồi hỏi câu hỏi mở"),
                   ("Shadow one role end to end", "Đi theo một người"),
                   ("Empathy map: say, think, do, feel", "Bản đồ thấu cảm")],
        "example": "Pooja watched ten cycles on each shift, then spoke with five packers.",
        "example_cue": "Pooja xem",
        "script": "Thấu cảm bắt đầu tại Gemba. Xem nhiều chu kỳ, ở ca thường và ca bận. Rồi hỏi câu hỏi mở, "
                  "sau khi đã thấy công việc. Đi theo một người suốt cả công việc, để thấy các lần bàn "
                  "giao. Bản đồ thấu cảm giúp bạn sắp xếp tất cả. Họ nói, nghĩ, làm và cảm thấy gì? Pooja "
                  "xem mười chu kỳ mỗi ca. Rồi cô nói chuyện với năm người đóng gói. Theo bạn cô thấy gì?",
    },
    {
        "key": "p07", "num": 7, "title": "What Pooja Saw",
        "points": [("Walking to fetch labels", "Họ đi bộ"),
                   ("Two look-alike labels side by side", "Hai nhãn trông"),
                   ("Waiting for the printer", "máy in đôi khi")],
        "example": "“I'm not slow. I'm searching.” A packer, on the night shift.",
        "example_cue": "Một người đóng gói nói",
        "script": "Không phải người đóng gói chậm. Họ đi bộ tới một giá chung để lấy từng nhãn. Hai nhãn "
                  "trông gần như giống nhau nằm cạnh nhau. Và máy in đôi khi dừng, nên họ phải chờ. Một "
                  "người đóng gói nói rất đúng. Tôi không chậm. Tôi đang tìm. Thấy điều gì thiếu không? "
                  "Không ai đổ lỗi cho ai. Đây là sự thật về công việc, không phải về con người. Bạn biến "
                  "chúng thành vấn đề đáng giải thế nào?",
    },
    {
        "key": "p08", "num": 8, "title": "Define the Need",
        "points": [("User · need · insight", "người dùng, nhu cầu"),
                   ("No solution inside the statement", "Nó không nêu"),
                   ("A baseline you can measure", "Thêm số liệu gốc")],
        "example": "Packers need the right label at hand, because look-alike labels and walking cause "
                   "errors. Now: 52 s vs 45 s TAKT, 12 errors per 1,000.",
        "example_cue": "Pooja viết",
        "script": "Giờ xác định nhu cầu. Một câu tốt nêu người dùng, nhu cầu và nhận định. Nó không nêu "
                  "giải pháp. Pooja viết một câu. Người đóng gói cần đúng nhãn ngay trong tầm tay, vì nhãn "
                  "giống nhau và việc đi lại gây lỗi. Thêm số liệu gốc. Trạm mất năm mươi hai giây, so với "
                  "TAKT bốn mươi lăm. Và mười hai bơm trên mỗi nghìn bị lỗi nhãn. Bạn có thấy máy in ở đâu "
                  "trong câu đó không?",
    },
    {
        "key": "p09", "num": 9, "title": "Ideate: Go Wide First",
        "points": [("Brainwrite before you discuss", "Viết ý tưởng"),
                   ("Ask “How might we…?”", "làm sao ta có thể"),
                   ("SCAMPER and the waste lens", "Thử SCAMPER")],
        "example": "Pooja's team: 23 ideas in 30 minutes, from packers, quality and stores.",
        "example_cue": "Nhóm của Pooja",
        "script": "Giờ hãy mở rộng, trước khi chọn. Viết ý tưởng nghĩa là mỗi người tự viết ý, trước khi "
                  "nhóm thảo luận. Như vậy, người nói to nhất không thắng. Hỏi câu làm sao ta có thể, để "
                  "biến giới hạn thành cơ hội. Thử SCAMPER, hoặc xét tám loại lãng phí. Nhóm của Pooja viết "
                  "hai mươi ba ý trong ba mươi phút. Đóng gói, chất lượng và kho đều tham gia. Làm sao chỉ "
                  "chọn một?",
    },
    {
        "key": "p10", "num": 10, "title": "Select With a Scorecard",
        "points": [("Weight each criterion", "Đặt trọng số"),
                   ("Rate each concept, add the scores", "Chấm mỗi phương án"),
                   ("Safety and quality are gates", "an toàn và chất lượng")],
        "example": "Label slots + scan check: 4.15. New printer at the station: 4.10.",
        "example_cue": "Hai ý đầu",
        "script": "Dùng một bảng điểm đơn giản. Đặt trọng số cho từng tiêu chí, như chất lượng, sự chấp "
                  "nhận, tác động, khả thi và chi phí. Chấm mỗi phương án, từ một đến năm. Nhân rồi cộng. "
                  "Nhưng an toàn và chất lượng không chỉ là điểm. Chúng là cửa chặn. Trượt một cái, ý tưởng "
                  "bị loại. Hai ý đầu rất sát nhau. Khay nhãn theo từng mẫu có quét kiểm tra, và máy in mới "
                  "tại trạm. Khay nhãn thắng, sát nút. Bạn sẽ thử gì trước?",
    },
    {
        "key": "p11", "num": 11, "title": "Prototype Small and Cheap",
        "points": [("Paper, cardboard or tape first", "Bắt đầu bằng giấy"),
                   ("One station before the line", "Thử một trạm"),
                   ("Hours, not months", "tính bằng giờ")],
        "example": "Cardboard label slots, one per model, taped beside the packer.",
        "example_cue": "Mẫu thử đầu của Pooja",
        "script": "Biến ý tưởng thành thật, càng rẻ càng tốt. Bắt đầu bằng giấy, bìa cứng hay băng dính "
                  "trên sàn. Thử một trạm trước cả chuyền. Mẫu thử tốt tính bằng giờ, không phải tháng. Mẫu "
                  "thử đầu của Pooja làm bằng bìa cứng. Mỗi mẫu một khay nhãn, dán ngay cạnh người đóng "
                  "gói, máy quét trong tầm tay. Gần như không tốn gì. Nhưng làm sao cô biết nó hiệu quả?",
    },
    {
        "key": "p12", "num": 12, "title": "Plan the Test",
        "points": [("A clear hypothesis", "Viết một giả thuyết"),
                   ("Scope, metrics and comparison", "Đặt phạm vi"),
                   ("A decision rule agreed up front", "Thống nhất quy tắc quyết định")],
        "example": "Hypothesis: label slots + scan check bring cycle time inside TAKT and cut label errors "
                   "by at least 75%.",
        "example_cue": "Giả thuyết của Pooja",
        "script": "Lên kế hoạch thử trước khi bắt đầu. Viết một giả thuyết. Nếu ta đổi điều này, ta mong "
                  "điều kia. Đặt phạm vi, thước đo, và mốc so sánh. Thống nhất quy tắc quyết định từ đầu. "
                  "Áp dụng, điều chỉnh hay dừng. Giả thuyết của Pooja rất rõ. Khay nhãn và quét kiểm tra sẽ "
                  "đưa thời gian chu kỳ vào trong TAKT. Và lỗi nhãn giảm ít nhất ba phần tư. Theo bạn "
                  "chuyện gì đã xảy ra?",
    },
    {
        "key": "p13", "num": 13, "title": "The Results",
        "points": [("Cycle time: 52 s down to 44 s", "Thời gian chu kỳ giảm"),
                   ("Good pumps per shift: 500 up to 610", "Bơm đạt mỗi ca"),
                   ("Label errors: 12 down to 2 per 1,000", "Lỗi nhãn giảm"),
                   ("Walking: 4 m down to 1.2 m", "Đi lại giảm")],
        "example": "18 of 20 packers used the new method: 90% adoption.",
        "example_cue": "mười tám trên hai mươi",
        "script": "Thử nghiệm thành công, phần lớn. Thời gian chu kỳ giảm từ năm mươi hai xuống bốn mươi "
                  "bốn giây. Giờ đã nằm trong TAKT. Bơm đạt mỗi ca tăng từ năm trăm lên sáu trăm mười. Lỗi "
                  "nhãn giảm từ mười hai xuống hai trên một nghìn. Đi lại giảm hơn một nửa. Và mười tám "
                  "trên hai mươi người đóng gói dùng cách mới. Tức là chín mươi phần trăm. Vậy Pooja có nên "
                  "triển khai ngay ngày mai?",
    },
    {
        "key": "p14", "num": 14, "title": "Adapt Before You Roll Out",
        "points": [("Not 100% adoption? Find out why", "Hai người đóng gói"),
                   ("Simplify the hard step, test again", "đơn giản hóa bước đó"),
                   ("Check other factors didn't cause it", "Và kiểm tra rằng")],
        "example": "The two packers were left-handed. The slots were on the right. Mirror the layout.",
        "example_cue": "Hóa ra",
        "script": "Chưa đâu. Hai người đóng gói không làm theo. Nên cô hỏi họ vì sao. Hóa ra họ thuận tay "
                  "trái, mà khay lại ở bên phải. Cô đơn giản hóa bước đó, bằng bố trí đối xứng, rồi thử "
                  "lại. Và kiểm tra rằng yếu tố khác không tạo ra kết quả, như mẫu dễ hơn hay thêm người. "
                  "Chỉ khi đó mới chuẩn hóa. Bạn sẽ đo thành công thế nào?",
    },
    {
        "key": "p15", "num": 15, "title": "Measure, Standardize, Start",
        "points": [("Outcome, process, adoption, balance", "Đo kết quả"),
                   ("Standardize, train, review at 30/60/90", "Rồi chuẩn hóa"),
                   ("Start tomorrow: 10 cycles, 3 people", "Bắt đầu từ ngày mai")],
        "example": "Pooja's 90-day review: errors held at 2 per 1,000, adoption at 100%.",
        "example_cue": "Sau chín mươi ngày",
        "script": "Đo kết quả, quy trình, mức áp dụng và sự cân bằng. Có gì tệ đi không, như an toàn hay "
                  "chi phí? Rồi chuẩn hóa, đào tạo mọi ca, và xem lại sau ba mươi, sáu mươi và chín mươi "
                  "ngày. Sau chín mươi ngày, lỗi của Pooja giữ ở hai trên một nghìn, và mọi người đều dùng "
                  "cách mới. Bắt đầu từ ngày mai. Xem mười chu kỳ của một việc khó, nói chuyện với ba "
                  "người, và viết một nhu cầu.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "steps", "items": [
        {"label": "Empathize", "with": 1}, {"label": "Define", "with": 1},
        {"label": "Ideate", "with": 1}, {"label": "Prototype", "with": 2},
        {"label": "Test", "with": 2}]},
    "p02": {"type": "icons", "items": [
        {"label": "Lean tools stay", "icon": "wrench", "with": 0},
        {"label": "Right problem first", "icon": "search", "with": 1},
        {"label": "Owned by the users", "icon": "hand", "tone": "good", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Imposed method", "sub": "Gone in two weeks", "icon": "cross", "tone": "bad", "with": "example"},
            {"label": "Co-designed method", "sub": "People keep it", "icon": "check", "tone": "good", "with": "example"}]}},
    "p03": {"type": "icons", "items": [
        {"label": "Observe", "icon": "search", "with": 0},
        {"label": "Facts first", "icon": "clipboard", "with": 1},
        {"label": "Small trials", "icon": "shape", "with": 2},
        {"label": "Acceptance", "icon": "person", "tone": "good", "with": 3}]},
    "p04": {"type": "icons", "items": [
        {"label": "Automating a mess", "icon": "gear", "tone": "bad", "with": 0},
        {"label": "Symptom only", "icon": "warning", "tone": "bad", "with": 1},
        {"label": "Can't be followed", "icon": "cross", "tone": "bad", "with": 2},
        {"label": "Big spend, no test", "icon": "trash", "tone": "bad", "with": 3}]},
    "p05": {"type": "steps", "items": [
        {"label": "Empathize", "with": 0}, {"label": "Define", "with": 0},
        {"label": "Ideate", "with": 0}, {"label": "Prototype", "with": 1},
        {"label": "Test", "with": 1}],
        "then": {"type": "icons", "with": 2, "items": [
            {"label": "Desirable", "sub": "Users need it", "icon": "person", "with": 2},
            {"label": "Feasible", "sub": "We can do it", "icon": "wrench", "with": 2},
            {"label": "Viable", "sub": "Worth the cost", "icon": "scale", "tone": "good", "with": 2}]}},
    "p06": {"type": "icons", "items": [
        {"label": "Observe", "icon": "search", "with": 0},
        {"label": "Interview", "icon": "person", "with": 1},
        {"label": "Shadow", "icon": "walk", "with": 2},
        {"label": "Say · think · do · feel", "icon": "clipboard", "with": 3}]},
    "p07": {"type": "flow", "items": [
        {"label": "Walk to the rack", "icon": "walk", "tone": "bad", "with": 0},
        {"label": "Look-alike labels", "icon": "label", "tone": "bad", "with": 1},
        {"label": "Wait for the printer", "icon": "clock", "tone": "bad", "with": 2}]},
    "p08": {"type": "doc", "items": [
        {"label": "User: the packers", "icon": "person", "with": 0},
        {"label": "Need: the right label at hand", "icon": "label", "with": "example"},
        {"label": "Insight: look-alikes and walking", "icon": "search", "with": "example"},
        {"label": "Baseline: 52 s vs 45 s, 12 per 1,000", "icon": "chartUp", "with": 2}]},
    "p09": {"type": "icons", "items": [
        {"label": "Brainwriting", "icon": "clipboard", "with": 0},
        {"label": "How might we…?", "icon": "key", "with": 1},
        {"label": "SCAMPER, 8 wastes", "icon": "search", "with": 2}],
        "then": {"type": "stat", "value": 23, "icon": "key", "label": "ideas in 30 minutes",
                 "unit": "packers, quality and stores", "with": "example"}},
    "p10": {"type": "versus", "items": [
        {"label": "New printer", "sub": "Score 4.10 of 5", "icon": "cross", "tone": "bad", "with": "example"},
        {"label": "Label slots + scan check", "sub": "Score 4.15 of 5", "icon": "check", "tone": "good", "with": "example"}]},
    "p11": {"type": "ladder", "top": "CHEAPEST", "bottom": "BIGGEST", "items": [
        {"label": "Paper, cardboard, tape", "icon": "shape", "with": 0},
        {"label": "One-station pilot", "icon": "pin", "with": 1},
        {"label": "Line trial", "icon": "sequence", "with": 1}],
        "then": {"type": "stat", "value": 1, "suffix": " slot per model", "icon": "label", "label": "cardboard, taped by the packer",
                 "unit": "scanner within reach", "with": "example"}},
    "p12": {"type": "flow", "items": [
        {"label": "Hypothesis", "icon": "key", "with": 0},
        {"label": "Scope and metrics", "icon": "clipboard", "with": 1},
        {"label": "Adopt · adapt · stop", "icon": "scale", "tone": "good", "with": 2}]},
    "p13": {"type": "compare", "before": {"label": "Before", "value": 12}, "after": {"label": "Trial", "value": 2},
            "unit": "label errors per 1,000 pumps", "note": "Cycle 52 s → 44 s · 500 → 610 good pumps", "with": 2,
            "then": {"type": "stat", "value": 90, "suffix": "%", "icon": "person", "label": "adoption",
                     "unit": "18 of 20 packers", "with": "example"}},
    "p14": {"type": "flow", "items": [
        {"label": "Ask why", "icon": "person", "with": 0},
        {"label": "Mirror the layout", "icon": "shape", "with": 1},
        {"label": "Check the model mix", "icon": "search", "with": 2},
        {"label": "Then standardize", "icon": "check", "tone": "good", "with": 2}]},
    "p15": {"type": "timeline", "items": [
        {"label": "Standardize, train", "sub": "Day 0", "icon": "clipboard", "with": 1},
        {"label": "Review", "sub": "30 · 60", "icon": "search", "with": 1},
        {"label": "Errors held at 2", "sub": "90 days", "icon": "check", "tone": "good", "with": "example"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "Which is the best Design Thinking challenge statement?",
        "options": ["We need a faster label printer at packing",
                    "Packers need the right label at hand, because look-alike labels and walking cause errors",
                    "Packers must be more careful with labels"],
        "correct": 1,
        "explanation": "It names the user, the need and the insight, without choosing a solution or blaming "
                       "anyone. The others are a solution and a blame.",
        "q_script": "Kiểm tra nhanh. Câu nào là phát biểu thử thách tốt nhất? Dành vài giây nhé.",
        "a_script": "Là câu thứ hai. Nó nêu người dùng, nhu cầu và nhận định. Câu đầu đã là giải pháp, còn "
                    "câu cuối chỉ là đổ lỗi.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "A pilot cuts cycle time, but only 6 of 10 operators use the new method. What next?",
        "options": ["Roll it out: the numbers improved",
                    "Ask the other four why, simplify, and test again",
                    "Make it mandatory and audit daily"],
        "correct": 1,
        "explanation": "Low adoption is evidence too. Find out what makes the method hard for those users, "
                       "improve it, and re-test before you standardize.",
        "q_script": "Thêm một câu tình huống. Một thử nghiệm giảm thời gian chu kỳ. Nhưng chỉ sáu trên mười "
                    "công nhân dùng cách mới. Nhóm nên làm gì? Suy nghĩ một chút.",
        "a_script": "Hỏi bốn người kia vì sao, đơn giản hóa phần khó, rồi thử lại. Áp dụng thấp cũng là bằng "
                    "chứng, nên xem nó như mọi kết quả khác.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
