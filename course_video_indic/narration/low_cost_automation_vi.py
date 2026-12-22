"""low_cost_automation in Vietnamese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Vietnamese neural female voice (vi-VN-HoaiMyNeural).

  bash tools/build_hindi.sh low_cost_automation_vi --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "lc_vi"
NAME = "low_cost_automation_vi"
LANG = "vi"
VOICE = "vi-VN-HoaiMyNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Vietnamese script for the voice. Longest first.
SPOKEN = {
    "Low Cost Automation": "lâu cốt o-tô-mây-sần",
    "Gemba": "Ghem-ba",
    "Muda": "Mu-đa",
    "Mura": "Mu-ra",
    "Muri": "Mu-ri",
    "ECRS": "e xê e-rờ ét",
    "LCA": "e-lờ xê a",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Trên dây chuyền của Gaurav, mọi lưới loa đều được gõ bằng búa cao su. Bốn trăm lần gõ "
    "mỗi giờ, mỗi công nhân. Đau cổ tay, lưới lỏng kêu lạch cạch khi kiểm tra. Quen không? "
    "Bài này dạy bạn Low Cost Automation. Bạn sẽ thấy thiết bị đơn giản, an toàn bỏ được việc "
    "lặp lại và lỗi, mà không cần mua cả dây chuyền robot. Ta theo chân Gaurav, kỹ sư quy "
    "trình dây chuyền loa Bluetooth."
)
OUTRO_SCRIPT = (
    "Vậy, nhớ ba điều. Đơn giản hóa trước, đừng tự động hóa lãng phí. Chọn giải pháp an toàn "
    "đơn giản nhất làm được việc, an toàn là cửa đầu tiên. Và chứng minh lợi ích thật, rồi "
    "bảo trì như mọi máy khác. Việc của bạn tuần này. Tìm một động tác lặp lại trên dây "
    "chuyền, và hỏi xem có loại bỏ được trước khi tự động không. Làm tốt lắm. Tiếp theo, bạn "
    "sẽ học Muda, Mura và Muri."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Low Cost Automation Is",
        "points": [("Simple, reliable, economical devices", "đơn giản, tin cậy"),
                   ("Remove repetitive work and errors", "để bỏ việc lặp lại"),
                   ("No full automation needed", "Mà không nhảy ngay")],
        "example": "Gaurav's target: grille seating, done by hand with a rubber mallet.",
        "example_cue": "Mục tiêu của Gaurav",
        "script": "Low Cost Automation, hay LCA, là dùng thiết bị đơn giản, tin cậy và tiết kiệm. Bạn dùng "
                  "chúng để bỏ việc lặp lại, ngăn lỗi và tăng an toàn. Mà không nhảy ngay sang dây chuyền "
                  "tự động hoàn toàn. Như kẹp, thanh dẫn, cảm biến và xi lanh khí nhỏ. Mục tiêu của Gaurav "
                  "là lắp lưới, vẫn làm tay bằng búa cao su. Ý tưởng nào dẫn dắt LCA?",
    },
    {
        "key": "p02", "num": 2, "title": "The Core Philosophy",
        "points": [("Automate the need, not the complexity", "Tự động hóa nhu cầu"),
                   ("Simplify before automating", "Đơn giản hóa trước"),
                   ("Keep people in the loop", "Giữ con người"),
                   ("Measure it, maintain it", "Và đo lợi ích")],
        "example": "A fancy robot was quoted at ₹18 lakh. Gaurav asked: what does the job really need?",
        "example_cue": "Một robot được báo giá",
        "script": "Vài ý tưởng dẫn dắt mọi LCA tốt. Tự động hóa nhu cầu, không phải sự phức tạp. Bắt đầu từ "
                  "vấn đề và chức năng cần có. Đơn giản hóa trước khi tự động. Giữ con người trong vòng, để "
                  "bất thường luôn dễ thấy. Và đo lợi ích, rồi duy trì nó. Một robot được báo giá mười tám "
                  "lakh rupee. Gaurav hỏi một câu. Việc này thật sự cần gì?",
    },
    {
        "key": "p03", "num": 3, "title": "When LCA Makes Sense",
        "points": [("Frequent, repetitive motions", "lặp lại mỗi chu kỳ"),
                   ("Ergonomic or safety risk", "làm đau người"),
                   ("Steps missed or done the wrong way", "các bước bị bỏ sót"),
                   ("Bottleneck, but no case for a robot", "có điểm nghẽn")],
        "example": "Grille seating: every cycle, wrist strain, and uneven seating. All four boxes ticked.",
        "example_cue": "Lắp lưới khớp",
        "script": "LCA hợp lý khi một động tác lặp lại mỗi chu kỳ, nhiều lần mỗi ca. Khi công việc làm đau "
                  "người, hay gây rủi ro an toàn. Khi các bước bị bỏ sót, đảo ngược hay đặt sai. Và khi có "
                  "điểm nghẽn, nhưng tự động hoàn toàn không đáng tiền. Nó cũng hợp với sản phẩm có sản "
                  "lượng bất định. Lắp lưới khớp mọi điều kiện. Nhưng chi phí thấp không bao giờ được là "
                  "gì?",
    },
    {
        "key": "p04", "num": 4, "title": "Low Cost, Never Low Safety",
        "points": [("Safety is the first design gate", "An toàn là cửa"),
                   ("Guards, stops, risk assessment", "Che chắn, dừng khẩn cấp"),
                   ("A normal sensor isn't a safety device", "cảm biến hay bộ điều khiển thường")],
        "example": "Gaurav's rule: no device runs until the safety team signs the risk assessment.",
        "example_cue": "Quy tắc của Gaurav",
        "script": "Chi phí thấp không bao giờ được là an toàn kém, hay kỹ thuật tồi. An toàn là cửa thiết "
                  "kế đầu tiên, trước chi phí hay tốc độ. Che chắn, dừng khẩn cấp, đánh giá rủi ro và tiêu "
                  "chuẩn điện vẫn áp dụng. Nhớ rằng, cảm biến hay bộ điều khiển thường không tự là thiết bị "
                  "an toàn. Quy tắc của Gaurav rất đơn giản. Không thiết bị nào chạy khi đội an toàn chưa "
                  "ký đánh giá rủi ro. Có những loại LCA nào?",
    },
    {
        "key": "p05", "num": 5, "title": "Levels of LCA",
        "points": [("Mechanical: gravity, springs, guides", "Trợ lực cơ khí"),
                   ("Pneumatic: clamps, presses, grippers", "Trợ lực khí nén"),
                   ("Sensors and simple controls", "Cảm biến phát hiện"),
                   ("Pick the lowest level that works", "Chọn cấp thấp nhất")],
        "example": "Manual → assisted → semi-automatic → automatic.",
        "example_cue": "một cái thang",
        "script": "Có nhiều cấp độ. Trợ lực cơ khí dùng trọng lực, lò xo, đòn bẩy và thanh dẫn, không cần "
                  "điện. Trợ lực khí nén dùng xi lanh khí nhỏ để kẹp hoặc ép. Cảm biến phát hiện có mặt, vị "
                  "trí hay trình tự, và điều khiển đơn giản chạy các bước. Hãy nghĩ tới một cái thang, từ "
                  "thủ công đến tự động hoàn toàn. Chọn cấp thấp nhất đáp ứng nhu cầu an toàn. Bắt đầu từ "
                  "đâu?",
    },
    {
        "key": "p06", "num": 6, "title": "The LCA Method",
        "points": [("Observe and measure", "Quan sát công việc thật"),
                   ("Simplify, then define the function", "Rồi đơn giản hóa"),
                   ("Concept, risk review, prototype", "phác thảo ý tưởng"),
                   ("Validate, standardize, replicate", "xác nhận, chuẩn hóa")],
        "example": "Gaurav's baseline: 28 s cycle, 18 loose grilles per 1,000 speakers.",
        "example_cue": "Mốc ban đầu của Gaurav",
        "script": "Theo một phương pháp rõ ràng. Quan sát công việc thật, đo thời gian, động tác, lỗi và "
                  "rủi ro. Rồi đơn giản hóa, và xác định đúng chức năng thiết bị phải làm. Tiếp theo, phác "
                  "thảo ý tưởng, xem xét rủi ro, làm mẫu thử. Cuối cùng, xác nhận, chuẩn hóa, và nhân rộng "
                  "nơi phù hợp. Mốc ban đầu của Gaurav là chu kỳ hai mươi tám giây, và mười tám lưới lỏng "
                  "trên một nghìn. Việc gì trước?",
    },
    {
        "key": "p07", "num": 7, "title": "ECRS Before Automation",
        "points": [("Eliminate, combine, rearrange, simplify", "Loại bỏ, kết hợp"),
                   ("Only then automate", "Chỉ sau đó"),
                   ("Automated waste is still waste", "lãng phí được tự động")],
        "example": "Gaurav eliminated a separate tap-test step: the new press would confirm seating itself.",
        "example_cue": "Gaurav thấy",
        "script": "Đơn giản hóa trước, bằng ECRS. Loại bỏ, kết hợp, sắp xếp lại và đơn giản hóa. Chỉ sau đó "
                  "mới tự động phần còn lại. Vì sao? Vì lãng phí được tự động vẫn là lãng phí. Chỉ nhanh "
                  "hơn, đắt hơn, và khó đổi hơn. Gaurav thấy một bước cần loại bỏ trước tiên. Công nhân gõ "
                  "lại mọi lưới, chỉ để kiểm tra. Máy ép thiết kế tốt tự xác nhận được. Anh thấy gì ở "
                  "Gemba?",
    },
    {
        "key": "p08", "num": 8, "title": "Gaurav's Opportunity",
        "points": [("Repeated motion every cycle", "cùng một động tác"),
                   ("Uneven force, uneven seating", "lực khác nhau"),
                   ("Wrist strain, every shift", "đau cổ tay")],
        "example": "Loose grilles: 18 per 1,000 speakers, all found at the rattle test.",
        "example_cue": "Lưới lỏng ở mức",
        "script": "Tại Gemba, anh thấy cùng một động tác, mỗi chu kỳ. Cầm búa, gõ quanh lưới, kiểm tra, đặt "
                  "búa xuống. Mỗi người gõ lực khác nhau, nên độ khít không đều. Có lưới bị lỏng, kêu lạch "
                  "cạch khi kiểm tra. Công nhân báo đau cổ tay vào giữa ca. Lưới lỏng ở mức mười tám trên "
                  "một nghìn loa. Bạn sẽ chọn công nghệ nào?",
    },
    {
        "key": "p09", "num": 9, "title": "Choose Simple Technology",
        "points": [("Match technology to the function", "Chọn theo chức năng"),
                   ("Fewest parts, standard parts", "Dùng ít chi tiết nhất"),
                   ("Easy to clean, adjust and fix", "Làm cho dễ vệ sinh")],
        "example": "Gaurav's choice: a small air cylinder, a locating nest and one presence sensor.",
        "example_cue": "Gaurav chọn",
        "script": "Chọn theo chức năng, không phải vì trông hiện đại. Nghĩ về độ chính xác, thời gian chu "
                  "kỳ, môi trường, và ai sẽ bảo trì. Dùng ít chi tiết nhất, và chi tiết tiêu chuẩn khi có "
                  "thể. Làm cho dễ vệ sinh, chỉnh và sửa. Và trạng thái phải nhìn là thấy. Gaurav chọn một "
                  "xi lanh khí nhỏ, một ổ định vị và một cảm biến. Làm sao cho an toàn?",
    },
    {
        "key": "p10", "num": 10, "title": "Design It Safe",
        "points": [("Find pinch points and stored energy", "Tìm điểm kẹp tay"),
                   ("Guards and two-hand start", "Thêm che chắn"),
                   ("Safe stop, safe restart", "Sau khi dừng")],
        "example": "A two-hand start keeps both hands out of the press zone. Air pressure releases on stop.",
        "example_cue": "Máy ép của Gaurav",
        "script": "Tìm điểm kẹp tay, điểm đè, bộ phận chuyển động, và khí nén tích trữ. Thêm che chắn, và "
                  "cách khởi động giữ tay xa nguy hiểm. Sau khi dừng hay mất khí, thiết bị phải về trạng "
                  "thái an toàn, không tự chạy lại. Máy ép của Gaurav khởi động bằng hai tay, nên cả hai "
                  "tay đều tránh xa. Khí nén xả khi dừng. Đồ gá hiện tại của bạn có qua được không?",
    },
    {
        "key": "p11", "num": 11, "title": "Gaurav's Press",
        "points": [("Nest locates the speaker", "Ổ định vị giữ"),
                   ("Sensor confirms the grille is present", "Cảm biến xác nhận"),
                   ("Controlled force, OK or not-OK lamp", "lực kiểm soát")],
        "example": "No grille, no press. Wrong position, no press. Seated: green lamp.",
        "example_cue": "Không lưới",
        "script": "Đây là thứ anh làm. Ổ định vị giữ loa đúng một kiểu mọi lần. Cảm biến xác nhận lưới có "
                  "mặt và đúng vị trí. Rồi xi lanh ép với lực kiểm soát, và đèn báo đạt hay không đạt. "
                  "Không lưới, không ép. Sai vị trí, không ép. Lắp đúng, đèn xanh. Công nhân chỉ đặt vào và "
                  "lấy ra, máy ép làm phần còn lại. Nhanh hơn bao nhiêu?",
    },
    {
        "key": "p12", "num": 12, "title": "Count the Real Gain",
        "points": [("Cycle time: 28 s down to 22 s", "Thời gian chu kỳ giảm"),
                   ("Theoretical output: about 35 more an hour", "khoảng ba mươi lăm"),
                   ("Include stops and recovery", "Tính cả đặt vào")],
        "example": "Real-world check: two short jams a shift, one minute each. The gain held.",
        "example_cue": "Gaurav đo",
        "script": "Thời gian chu kỳ giảm từ hai mươi tám giây xuống hai mươi hai. Theo lý thuyết, thêm "
                  "khoảng ba mươi lăm loa mỗi giờ. Nhưng đừng chỉ tin lý thuyết. Một trạm nhanh mà hay dừng "
                  "có thể làm chậm cả dây chuyền. Tính cả đặt vào, lấy ra, dừng nhỏ, kẹt và khôi phục lỗi. "
                  "Gaurav đo sản xuất thật trong hai tuần. Mỗi ca kẹt ngắn hai lần, khoảng một phút mỗi "
                  "lần. Lợi ích vẫn giữ. Nhưng có đáng tiền không?",
    },
    {
        "key": "p13", "num": 13, "title": "Cost and Payback",
        "points": [("Total cost of ownership", "Tính tổng chi phí"),
                   ("Net benefit, validated", "Chỉ tính lợi ích"),
                   ("Payback = investment ÷ monthly benefit", "Thời gian hoàn vốn")],
        "example": "₹1.2 lakh invested ÷ ₹30,000 net benefit a month = 4-month payback.",
        "example_cue": "Máy ép của Gaurav tốn",
        "script": "Tính tổng chi phí sở hữu. Gồm thiết kế, chi tiết, lắp đặt, đào tạo, khí nén, phụ tùng và "
                  "bảo trì. Chỉ tính lợi ích xác nhận được, như ít làm lại và giải phóng giờ công. Thời "
                  "gian hoàn vốn bằng vốn đầu tư chia lợi ích ròng mỗi tháng. Máy ép của Gaurav tốn một "
                  "phẩy hai lakh rupee. Tiết kiệm ba mươi nghìn mỗi tháng. Hoàn vốn bốn tháng. Giữ nó chạy "
                  "thế nào?",
    },
    {
        "key": "p14", "num": 14, "title": "Validate and Maintain",
        "points": [("Trial all models and shifts", "Chạy thử"),
                   ("Preventive maintenance and spares", "Lập kế hoạch bảo trì"),
                   ("Clear fault codes and recovery", "Viết mã lỗi")],
        "example": "Loose grilles: 18 → 2 per 1,000. Wrist complaints: none in 60 days.",
        "example_cue": "Lưới lỏng giảm",
        "script": "Chạy thử qua các mẫu và các ca, trước khi coi là xong. Kiểm tra an toàn, chất lượng, tốc "
                  "độ, độ tin cậy và công nhân xử lý lỗi dễ thế nào. Lập kế hoạch bảo trì, phụ tùng quan "
                  "trọng, và kiểm tra cảm biến. Viết mã lỗi rõ ràng, để kỹ thuật viên sửa nhanh. Lưới lỏng "
                  "giảm từ mười tám xuống hai trên một nghìn. Không ai kêu đau cổ tay trong sáu mươi ngày. "
                  "Cần tránh lỗi gì?",
    },
    {
        "key": "p15", "num": 15, "title": "Mistakes and Your Next Step",
        "points": [("Automating a process you don't understand", "Tự động hóa quy trình"),
                   ("Choosing technology first", "Chọn công nghệ"),
                   ("Forgetting maintenance and spares", "Quên bảo trì")],
        "example": "Gaurav's press now runs on three lines, copied after checking each one fits.",
        "example_cue": "Máy ép của Gaurav nay",
        "script": "Coi chừng các lỗi thường gặp. Tự động hóa quy trình bạn chưa hiểu. Chọn công nghệ trước "
                  "khi xác định vấn đề. Quên bảo trì, phụ tùng và khôi phục lỗi. Báo tiết kiệm lý thuyết "
                  "chưa xác nhận. Bỏ qua ý kiến công nhân. Và không cập nhật tiêu chuẩn sau đó. Máy ép của "
                  "Gaurav nay chạy trên ba dây chuyền, chỉ nhân rộng sau khi kiểm tra từng nơi. Bạn sẽ xem "
                  "việc lặp lại nào trước?",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Simple devices", "icon": "gear", "with": 0},
        {"label": "Less repetition, fewer errors", "icon": "check", "with": 1},
        {"label": "No full robot line", "icon": "scale", "tone": "good", "with": 2}],
        "then": {"type": "stat", "value": 400, "icon": "hand", "label": "mallet taps an hour",
                 "unit": "per operator", "with": "example"}},
    "p02": {"type": "icons", "items": [
        {"label": "Need, not complexity", "icon": "key", "with": 0},
        {"label": "Simplify first", "icon": "shape", "with": 1},
        {"label": "People in the loop", "icon": "person", "with": 2},
        {"label": "Measure, maintain", "icon": "wrench", "tone": "good", "with": 3}]},
    "p03": {"type": "icons", "items": [
        {"label": "Repetitive", "icon": "sequence", "with": 0},
        {"label": "Ergonomic risk", "icon": "warning", "with": 1},
        {"label": "Missed steps", "icon": "cross", "with": 2},
        {"label": "Bottleneck", "icon": "clock", "with": 3}]},
    "p04": {"type": "flow", "items": [
        {"label": "Safety gate first", "icon": "shield", "tone": "good", "with": 0},
        {"label": "Guards, e-stops, risk review", "icon": "lock", "with": 1},
        {"label": "Signed before it runs", "icon": "clipboard", "with": "example"}]},
    "p05": {"type": "ladder", "top": "AUTOMATIC", "bottom": "MANUAL", "items": [
        {"label": "Sensors and simple controls", "icon": "sensor", "with": 2},
        {"label": "Pneumatic assist", "icon": "gear", "with": 1},
        {"label": "Mechanical assist", "icon": "shape", "with": 0},
        {"label": "Manual", "icon": "hand", "with": 3}]},
    "p06": {"type": "steps", "items": [
        {"label": "Observe, measure", "with": 0}, {"label": "Simplify, define", "with": 1},
        {"label": "Concept, risk, prototype", "with": 2}, {"label": "Validate, standardize, copy", "with": 3}]},
    "p07": {"type": "steps", "items": [
        {"label": "Eliminate", "with": 0}, {"label": "Combine", "with": 0},
        {"label": "Rearrange", "with": 0}, {"label": "Simplify", "with": 0},
        {"label": "Then automate", "with": 1}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Re-tap every grille", "sub": "Eliminated", "icon": "cross", "tone": "bad", "with": "example"},
            {"label": "Press confirms seating", "sub": "Built in", "icon": "check", "tone": "good", "with": "example"}]}},
    "p08": {"type": "flow", "items": [
        {"label": "Same motion every cycle", "icon": "hand", "tone": "bad", "with": 0},
        {"label": "Uneven force", "icon": "scale", "tone": "bad", "with": 1},
        {"label": "Wrist strain", "icon": "warning", "tone": "bad", "with": 2}],
        "then": {"type": "stat", "value": 18, "icon": "wave", "label": "loose grilles per 1,000",
                 "unit": "found at the rattle test", "with": "example"}},
    "p09": {"type": "icons", "items": [
        {"label": "Air cylinder", "icon": "gear", "with": "example"},
        {"label": "Locating nest", "icon": "shape", "with": "example"},
        {"label": "Presence sensor", "icon": "sensor", "with": "example"}]},
    "p10": {"type": "icons", "items": [
        {"label": "Pinch points", "icon": "warning", "tone": "bad", "with": 0},
        {"label": "Two-hand start", "icon": "hand", "with": 1},
        {"label": "Air released on stop", "icon": "lock", "tone": "good", "with": 2}]},
    "p11": {"type": "flow", "items": [
        {"label": "Nest locates", "icon": "shape", "with": 0},
        {"label": "Sensor confirms", "icon": "sensor", "with": 1},
        {"label": "Controlled press", "icon": "gear", "with": 2},
        {"label": "Green: seated", "icon": "check", "tone": "good", "with": "example"}]},
    "p12": {"type": "compare", "before": {"label": "Mallet", "value": 28}, "after": {"label": "Press", "value": 22},
            "suffix": " s", "unit": "cycle time per speaker", "note": "About 35 more an hour, in theory", "with": 0},
    "p13": {"type": "bars", "label": "", "note": "Savings so far, ₹ thousand: paid back in month 4", "with": "example", "items": [
        {"label": "Month 1", "value": 30, "with": "example"},
        {"label": "Month 2", "value": 60, "with": "example"},
        {"label": "Month 3", "value": 90, "with": "example"},
        {"label": "Month 4", "value": 120, "tone": "good", "with": "example"}]},
    "p14": {"type": "compare", "before": {"label": "Mallet", "value": 18}, "after": {"label": "Press", "value": 2},
            "unit": "loose grilles per 1,000 speakers", "note": "No wrist complaints in 60 days", "with": "example"},
    "p15": {"type": "icons", "items": [
        {"label": "Automating the unknown", "icon": "cross", "tone": "bad", "with": 0},
        {"label": "Technology first", "icon": "gear", "tone": "bad", "with": 1},
        {"label": "No spares, no PM", "icon": "wrench", "tone": "bad", "with": 2},
        {"label": "Copied to 3 lines", "icon": "check", "tone": "good", "with": "example"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "Before adding any automation to a manual step, what should you do first?",
        "options": ["Buy the fastest machine available",
                    "Simplify it with ECRS, and eliminate waste",
                    "Ask operators to work faster"],
        "correct": 1,
        "explanation": "Simplify first: eliminate, combine, rearrange and simplify. Automated waste is still "
                       "waste, just faster and harder to change.",
        "q_script": "Kiểm tra nhanh. Trước khi tự động một bước thủ công, bạn nên làm gì trước? Nghĩ vài giây "
                    "nhé.",
        "a_script": "Đơn giản hóa bằng ECRS, và loại bỏ lãng phí. Lãng phí được tự động vẫn là lãng phí, chỉ "
                    "nhanh hơn và khó đổi hơn.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "A new LCA station saves 6 seconds on paper, but jams ten times a shift. What should the "
                    "team do?",
        "options": ["Roll it out: the cycle time is better",
                    "Measure real output with the stops, and fix reliability first",
                    "Remove the sensor so it jams less"],
        "correct": 1,
        "explanation": "Theoretical cycle time isn't real capacity. Include jams and recovery, fix reliability, "
                       "and only then roll it out. Removing a sensor would weaken quality control.",
        "q_script": "Thêm một câu, lần này là tình huống. Một trạm mới tiết kiệm sáu giây trên giấy. Nhưng nó "
                    "kẹt mười lần mỗi ca. Đội nên làm gì? Hãy nghĩ nhé.",
        "a_script": "Đo sản lượng thật, tính cả lúc dừng, và sửa độ tin cậy trước. Lý thuyết không phải năng "
                    "lực, và bỏ cảm biến chỉ làm giảm chất lượng.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
