"""uniform_production in Vietnamese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Vietnamese neural female voice (vi-VN-HoaiMyNeural).

  bash tools/build_hindi.sh uniform_production_vi --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "up_vi"
NAME = "uniform_production_vi"
LANG = "vi"
VOICE = "vi-VN-HoaiMyNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Vietnamese script for the voice. Longest first.
SPOKEN = {
    "Heijunka": "Hây-dzun-ca",
    "Kanban": "Can-ban",
    "Mura": "Mu-ra",
    "Muri": "Mu-ri",
    "Muda": "Mu-đa",
    "TAKT": "tắc",
    "EPEI": "e pê e i",
    "SMED": "ét-mét",
    "WIP": "vê-kép i pê",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Thứ Hai, ba nghìn điện thoại. Thứ Ba, gần như không có gì. Đến thứ Tư, bàn kiểm tra ngập "
    "việc và tiền tăng ca cứ tăng. Nghe quen không? Trong bài này, bạn sẽ học sản xuất đều. "
    "Bạn sẽ biết cách san bằng sản lượng và cơ cấu, để chuyền chạy một nhịp ổn định mà chuyền "
    "giữ được. Cùng theo chân Kavya, người lập kế hoạch sản xuất ở một nhà máy điện tử, khi "
    "cô làm dịu một lịch rất gập ghềnh."
)
OUTRO_SCRIPT = (
    "Vậy, ba điều cần nhớ. San bằng cả sản lượng lẫn cơ cấu, để khớp nhu cầu thực. Kiểm tra "
    "điểm nghẽn và chuyển đổi trước khi tin một mẫu. Và làm kế hoạch dễ thấy, với quy tắc rõ "
    "khi có thay đổi. Đây là việc của bạn tuần này. Tìm một sản phẩm bạn làm theo lô lớn, và "
    "phác một mẫu nhỏ hơn, lặp lại. Làm tốt lắm khi hoàn thành bài này. Tiếp theo, bạn sẽ lập "
    "bản đồ toàn bộ dòng giá trị."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "Sản xuất đều nghĩa là",
        "points": [("Leveling — Heijunka", "Sản xuất đều nghĩa là san bằng"),
                   ("Smooth volume and mix", "Bạn làm đều cả"),
                   ("A steady release pattern", "Đơn hàng thất thường"),
                   ("Match real demand, not equal amounts", "Nhưng san bằng không")],
        "example": "Kavya's plant builds phones, boxes and audio devices — in small, repeating sequences, "
                   "not all phones first.",
        "example_cue": "Nhà máy của Kavya",
        "script": "Đây là ý chính. Sản xuất đều nghĩa là san bằng. Lean gọi là Heijunka. Bạn làm đều cả sản "
                  "lượng lẫn cơ cấu sản phẩm, trong một khoảng thời gian định sẵn. Đơn hàng thất thường "
                  "thành nhịp phát lệnh ổn định mà chuyền làm được. Nhưng san bằng không có nghĩa là làm "
                  "mọi thứ bằng nhau. Mà là khớp cơ cấu và nhịp với nhu cầu thực. Nhà máy của Kavya làm "
                  "điện thoại, đầu thu truyền hình và thiết bị âm thanh. Thay vì làm hết điện thoại trước, "
                  "cô lên các chuỗi nhỏ lặp lại. Vì sao điều đó quan trọng?",
    },
    {
        "key": "p02", "num": 2, "title": "Why Leveling Matters",
        "points": [("Demand never arrives evenly", "Nhu cầu hầu như"),
                   ("Chasing spikes: overtime, stock, shaky quality", "Nếu chạy theo mọi đợt tăng vọt"),
                   ("Leveling smooths within a planning window", "San bằng làm đều việc phát lệnh"),
                   ("You still need some buffer", "bạn vẫn cần chút tồn đệm")],
        "example": "A big phone order landed on Monday. Kavya spread it across the week, as the delivery "
                   "date allowed.",
        "example_cue": "Tuần trước, một đơn điện thoại lớn",
        "script": "Nhu cầu hầu như không bao giờ đến đều. Nếu chạy theo mọi đợt tăng vọt, bạn sẽ bị tăng "
                  "ca, thành phẩm chất đống, nhà cung cấp bị hối thúc, và chất lượng chập chờn. San bằng "
                  "làm đều việc phát lệnh trong một khung kế hoạch đã thống nhất. Nó không xoá được biến "
                  "động nhu cầu, và bạn vẫn cần chút tồn đệm. Tuần trước, một đơn điện thoại lớn đến vào "
                  "thứ Hai. Kavya không làm hết trong ngày đó. Cô chia ra cả tuần, vì ngày giao hàng cho "
                  "phép. Vậy chính xác thì điều gì hỏng khi việc không đều?",
    },
    {
        "key": "p03", "num": 3, "title": "Mura, Muri & Muda",
        "points": [("Mura: unevenness", "Mura là không đều"),
                   ("Muri: overburden", "Muri là quá tải"),
                   ("Muda: waste", "Muda là lãng phí")],
        "example": "Tester handles ~2,000 units a day; assembly released over 3,000 for test in one day — a "
                   "queue piled up.",
        "example_cue": "Máy kiểm tra chức năng của Kavya",
        "script": "Lean nêu ba vấn đề liên quan nhau. Mura là không đều. Muri là quá tải. Muda là lãng phí. "
                  "Chúng nối với nhau thế này. Phát lệnh không đều tạo ra đỉnh. Đỉnh làm quá tải người và "
                  "máy. Và quá tải sinh ra lỗi, chờ đợi và tồn kho thừa. Máy kiểm tra chức năng của Kavya "
                  "xử lý khoảng hai nghìn sản phẩm mỗi ngày. Tháng trước, lắp ráp đẩy hơn ba nghìn sang "
                  "kiểm tra trong một ngày. Lắp ráp đạt kế hoạch, nhưng hàng chờ dồn ở khâu kiểm tra. Bạn "
                  "có thấy chuỗi đó trên chuyền mình không?",
    },
    {
        "key": "p04", "num": 4, "title": "Volume Leveling",
        "points": [("Spread output across a horizon", "San bằng sản lượng trải"),
                   ("Net demand = demand + end stock − stock", "Trước hết, tính nhu cầu ròng"),
                   ("Divide by production days", "Rồi chia cho số ngày sản xuất"),
                   ("Check materials, yield, uptime, staff", "Hãy kiểm tra vật tư")],
        "example": "30,000 units of net need over 5 days = a steady 6,000 good units a day.",
        "example_cue": "Nhu cầu ròng tuần này của Kavya",
        "script": "Bắt đầu với sản lượng. San bằng sản lượng trải đầu ra kế hoạch trên một khoảng hợp lý. "
                  "Trước hết, tính nhu cầu ròng. Đó là nhu cầu khách hàng, cộng tồn kho muốn có cuối kỳ, "
                  "trừ tồn kho dùng được đang có. Rồi chia cho số ngày sản xuất. Nhu cầu ròng tuần này của "
                  "Kavya là ba mươi nghìn sản phẩm, trong năm ngày. Tức là đều đặn sáu nghìn sản phẩm đạt "
                  "mỗi ngày. Nhưng chuyền có thật sự giữ được không? Hãy kiểm tra vật tư, tỷ lệ đạt, thời "
                  "gian chạy máy và nhân lực trước.",
    },
    {
        "key": "p05", "num": 5, "title": "Mix Leveling",
        "points": [("Small repeating patterns that follow demand", "San bằng cơ cấu lặp"),
                   ("Ratio from demand", "Tức là tỷ lệ ba, hai, một"),
                   ("Check changeovers, fixtures, parts", "Bạn phải kiểm tra chuyển đổi")],
        "example": "3,000 phones, 2,000 boxes, 1,000 audio → 3 : 2 : 1 → Phone–Box–Phone–Audio–Box–Phone.",
        "example_cue": "Kavya cần ba nghìn",
        "script": "Giờ đến cơ cấu. San bằng cơ cấu lặp các sản phẩm theo mẫu nhỏ bám theo nhu cầu, thay vì "
                  "mỗi loại một lô lớn. Kavya cần ba nghìn điện thoại, hai nghìn đầu thu và một nghìn thiết "
                  "bị âm thanh. Tức là tỷ lệ ba, hai, một. Vậy một mẫu sáu sản phẩm có thể là điện thoại, "
                  "đầu thu, điện thoại, âm thanh, đầu thu, điện thoại. Nhưng có một điểm vướng. Mẫu đẹp "
                  "trên giấy chưa chắc làm được. Bạn phải kiểm tra chuyển đổi, đồ gá và linh kiện trước. "
                  "Vậy mẫu nên chạy nhanh cỡ nào?",
    },
    {
        "key": "p06", "num": 6, "title": "TAKT Time & Pitch",
        "points": [("TAKT: the pace the customer demands", "TAKT là nhịp"),
                   ("Net time ÷ good units required", "Chia thời gian khả dụng ròng"),
                   ("Pitch: time to release one batch", "Chu kỳ phát lệnh là thời gian"),
                   ("Average TAKT ≠ every model keeps up", "TAKT trung bình không")],
        "example": "A unit every 4.2 seconds → a 100-unit pitch of 7 minutes.",
        "example_cue": "Ca của Kavya cần",
        "script": "Đó là lúc TAKT xuất hiện. TAKT là nhịp khách hàng đòi hỏi. Chia thời gian khả dụng ròng "
                  "cho số sản phẩm đạt cần làm. Rồi san bằng đặt thứ tự phát lệnh thực tế theo nhịp đó. Chu "
                  "kỳ phát lệnh là thời gian phát một lô, thường là một trăm sản phẩm. Ca của Kavya cần một "
                  "sản phẩm mỗi bốn phẩy hai giây. Vậy chu kỳ cho một trăm sản phẩm là bảy phút. Nhưng cẩn "
                  "thận. TAKT trung bình không chứng minh mọi dòng máy đều theo kịp. Bạn đưa kế hoạch xuống "
                  "xưởng thế nào?",
    },
    {
        "key": "p07", "num": 7, "title": "The Leveling Box",
        "points": [("A visual schedule", "Đó là lịch trực quan"),
                   ("Time slots across, products down", "Các khung giờ chạy"),
                   ("Cards: what to release, how many", "Thẻ trong mỗi ô"),
                   ("Misses and shortages visible", "Ô bị lỡ")],
        "example": "Every 30 minutes Kavya's board releases the next lot; kits are prepared in that order.",
        "example_cue": "Cứ ba mươi phút",
        "script": "Bằng hộp san bằng. Đó là lịch trực quan. Các khung giờ chạy theo cột, còn sản phẩm chạy "
                  "theo hàng. Thẻ trong mỗi ô cho biết phát gì, và bao nhiêu. Cứ ba mươi phút, bảng của "
                  "Kavya phát lô kế tiếp. Bộ linh kiện được chuẩn bị theo thứ tự đó, không theo sự tiện. Ô "
                  "bị lỡ và thiếu hụt hiện rõ chỉ trong nháy mắt. Đây là bài kiểm tra nhanh cho chuyền bạn. "
                  "Công nhân có thấy lần phát kế tiếp, và cần gọi ai, mà không phải hỏi không?",
    },
    {
        "key": "p08", "num": 8, "title": "EPEI & Changeover",
        "points": [("Small patterns = more changeovers", "Mẫu nhỏ nghĩa là"),
                   ("EPEI: every part every interval", "EPEI đo"),
                   ("SMED: setup outside stopped time", "Vì thế SMED rất quan trọng")],
        "example": "6 daily changeovers: 20 → 8 minutes = 72 minutes back every day.",
        "example_cue": "Sáu lần chuyển đổi mỗi ngày của Kavya",
        "script": "Mẫu nhỏ nghĩa là nhiều lần chuyển đổi hơn. EPEI đo tần suất bạn làm mỗi mã hàng. Nó "
                  "nghĩa là mọi mã hàng mỗi chu kỳ. Kavya làm mỗi họ sản phẩm một lần mỗi ngày, nên EPEI "
                  "của cô là một ngày. Làm hai lần một ca thì nhanh hơn, nhưng gấp đôi số lần chuyển đổi. "
                  "Vì thế SMED rất quan trọng. Bạn đưa việc cài đặt ra ngoài thời gian dừng máy. Sáu lần "
                  "chuyển đổi mỗi ngày của Kavya giảm từ hai mươi phút xuống tám. Tức là lấy lại bảy mươi "
                  "hai phút mỗi ngày. Chuyền của bạn mất thời gian ở đâu?",
    },
    {
        "key": "p09", "num": 9, "title": "Bottlenecks & Mixed Models",
        "points": [("Leveling can't beat a capacity limit", "San bằng không vượt qua"),
                   ("Load stations from the actual mix", "Bạn cần tính tải mỗi trạm"),
                   ("Don't block the slowest model", "Và nếu cô xếp")],
        "example": "40% of units need a 12-second test = about 340 tests/hour vs one tester's ~300. Add a "
                   "second tester.",
        "example_cue": "Bốn mươi phần trăm sản phẩm",
        "script": "Một sự thật khó nghe. San bằng không vượt qua được giới hạn năng lực thật. Bạn cần tính "
                  "tải mỗi trạm theo cơ cấu thực, không theo trung bình. Kavya xem khu kiểm tra. Bốn mươi "
                  "phần trăm sản phẩm cần bài kiểm tra mười hai giây. Tức là khoảng ba trăm bốn mươi lần "
                  "kiểm tra mỗi giờ. Một máy kiểm tra cho khoảng ba trăm, chưa tính tổn thất. Nên cô cần "
                  "máy thứ hai, dù trình tự thế nào. Và nếu cô xếp dòng máy chậm nhất thành một khối dài, "
                  "máy kiểm tra sẽ ngập. Bạn có biết dòng máy chậm nhất của mình không?",
    },
    {
        "key": "p10", "num": 10, "title": "Kanban & WIP Control",
        "points": [("Kanban: what to replenish, when", "Tín hiệu Kanban báo"),
                   ("Standard containers, first-in, first-out lanes", "Thùng chuẩn"),
                   ("WIP limits stop overproduction", "Giới hạn WIP ngăn"),
                   ("Kitting matched to pitch and mix", "Hãy khớp nhịp soạn")],
        "example": "A set-top box kit was short — the team logged it and followed the approved reschedule "
                   "rule.",
        "example_cue": "Thứ Ba tuần trước",
        "script": "Lịch san bằng cần vật tư ổn định. Tín hiệu Kanban báo kho cần bổ sung gì, và khi nào. "
                  "Thùng chuẩn và làn vào trước, ra trước giúp chuyền không bị đói. Giới hạn WIP ngăn khâu "
                  "trước sản xuất thừa. Hãy khớp nhịp soạn linh kiện với chu kỳ phát lệnh và cơ cấu. Thứ Ba "
                  "tuần trước, bộ linh kiện đầu thu bị thiếu. Nhóm của Kavya không lặng lẽ thay linh kiện "
                  "khác. Họ ghi lại, và làm theo quy tắc đổi lịch đã duyệt. Nhóm bạn sẽ làm gì?",
    },
    {
        "key": "p11", "num": 11, "title": "Handling Demand Changes",
        "points": [("A frozen near-term window", "Nên bạn cần một tầm kế hoạch"),
                   ("Floor rescheduling causes chaos", "Đổi lịch liên tục"),
                   ("Decide who approves changes", "Hãy quyết định ai được duyệt")],
        "example": "500 audio devices wanted early: Kavya checked due dates, stock, parts and test capacity "
                   "first.",
        "example_cue": "Một sáng, khách hàng",
        "script": "Nhu cầu vẫn sẽ thay đổi. Nên bạn cần một tầm kế hoạch, và một khung ngắn hạn được đóng "
                  "băng hoặc kiểm soát chặt. Đổi lịch liên tục trên xưởng gây hỗn loạn. Hãy quyết định ai "
                  "được duyệt thay đổi trình tự, và vì sao. Một sáng, khách hàng xin năm trăm thiết bị âm "
                  "thanh sớm. Kavya không chỉ chen hàng. Cô kiểm tra ngày giao, thành phẩm, linh kiện và "
                  "năng lực kiểm tra trước. Rồi cô đổi các ô phát lệnh kế tiếp. Ai duyệt thay đổi trên "
                  "chuyền bạn?",
    },
    {
        "key": "p12", "num": 12, "title": "Leveling KPIs",
        "points": [("Track output and stability together", "Theo dõi đầu ra và độ ổn định"),
                   ("Tuân thủ lịch", "Tuân thủ lịch so việc"),
                   ("WIP days", "Số ngày WIP"),
                   ("Plus FPY, downtime, overtime", "Thêm cả tỷ lệ đạt lần đầu")],
        "example": "95% of scheduled units done. 12,000 units of WIP = 2 days of output.",
        "example_cue": "Chuyền của Kavya hoàn thành",
        "script": "Làm sao biết san bằng đang hiệu quả? Theo dõi đầu ra và độ ổn định cùng lúc. Tuân thủ "
                  "lịch so việc đã xong với việc đã lên kế hoạch. Chuyền của Kavya hoàn thành chín mươi lăm "
                  "phần trăm số sản phẩm theo lịch. Số ngày WIP cho thấy việc chờ bao lâu. Mười hai nghìn "
                  "sản phẩm WIP của cô bằng hai ngày đầu ra. Thêm cả tỷ lệ đạt lần đầu, thời gian dừng máy "
                  "và tăng ca. Nếu không, bạn có thể tăng tuân thủ mà âm thầm làm hại chất lượng. Nhóm bạn "
                  "xem những số liệu nào mỗi ngày?",
    },
    {
        "key": "p13", "num": 13, "title": "Case Study: Shared Line",
        "points": [("Mix 3 : 2 : 1, TAKT 4.2 s", "Cơ cấu là ba"),
                   ("60-unit pattern: 30 · 20 · 10", "Cô thử mẫu sáu mươi"),
                   ("Check routing, tooling, test limits", "Nhưng trước hết cô kiểm tra"),
                   ("Faster changeovers, no shortcuts", "Cô đẩy nhanh chuyển đổi")],
        "example": "One pattern about every four minutes in theory — but her setups were too slow for that "
                   "pace.",
        "example_cue": "Theo lý thuyết, cứ khoảng bốn phút",
        "script": "Cùng ghép lại trên chuyền dùng chung của Kavya. Cơ cấu là ba, hai, một. TAKT trung bình "
                  "là bốn phẩy hai giây. Cô thử mẫu sáu mươi sản phẩm. Ba mươi điện thoại, hai mươi đầu thu "
                  "và mười thiết bị âm thanh. Theo lý thuyết, cứ khoảng bốn phút là một mẫu. Nhưng trước "
                  "hết cô kiểm tra lộ trình, dụng cụ dùng chung và giới hạn kiểm tra của từng sản phẩm. "
                  "Thời gian cài đặt hóa ra quá chậm cho nhịp đó. Vậy cô đã làm gì? Cô đẩy nhanh chuyển "
                  "đổi, thay vì ép đi tắt không an toàn. Bạn có làm vậy không?",
    },
    {
        "key": "p14", "num": 14, "title": "Common Mistakes",
        "points": [("San bằng theo thời gian gộp", "San bằng theo thời gian gộp"),
                   ("Equal quantities for an unequal mix", "Ép số lượng bằng nhau"),
                   ("More output than the line can make", "Xếp lịch nhiều sản phẩm đạt"),
                   ("Skipping first-off checks to catch up", "đừng bao giờ bỏ kiểm tra sản phẩm đầu")],
        "example": "Firmware testers down while the board called for boxes: more WIP only moves the "
                   "bottleneck. Escalate.",
        "example_cue": "Một hôm, bảng của Kavya",
        "script": "Kế hoạch có thể trông đều trên giấy mà xưởng vẫn hỗn loạn. Hãy cảnh giác các lỗi này. "
                  "San bằng theo thời gian gộp, bỏ qua giờ nghỉ và tổn thất. Ép số lượng bằng nhau khi cơ "
                  "cấu của khách không bằng nhau. Xếp lịch nhiều sản phẩm đạt hơn mức chuyền thật sự làm "
                  "được. Một hôm, bảng của Kavya yêu cầu đầu thu, nhưng máy kiểm tra phần mềm bị hỏng. Phát "
                  "thêm việc chỉ dời điểm nghẽn đi chỗ khác. Nên cô báo lên và cập nhật kế hoạch. Và đừng "
                  "bao giờ bỏ kiểm tra sản phẩm đầu để đuổi kịp.",
    },
    {
        "key": "p15", "num": 15, "title": "90-Day Roadmap",
        "points": [("One family, one horizon", "Bắt đầu nhỏ"),
                   ("Days 1–30: demand, mix, TAKT, setups", "Trong ba mươi ngày đầu"),
                   ("Days 31–60: pilot board, kitting, changeovers", "Trong ba mươi ngày tiếp"),
                   ("Days 61–90: verify, standardize, expand", "Trong ba mươi ngày cuối")],
        "example": "Planning sets releases, Production builds, Engineering checks capacity, Quality protects "
                   "controls, Materials keeps kits ready.",
        "example_cue": "Kế hoạch đặt lệnh phát",
        "script": "Bắt đầu nhỏ, với một họ sản phẩm và một tầm kế hoạch. Trong ba mươi ngày đầu, lập bản đồ "
                  "nhu cầu, cơ cấu, TAKT, điểm nghẽn và cài đặt. Trong ba mươi ngày tiếp, thử bảng san "
                  "bằng, nhịp soạn linh kiện và chuyển đổi nhanh hơn. Trong ba mươi ngày cuối, xác nhận tỷ "
                  "lệ đạt, tuân thủ và giao hàng. Rồi chuẩn hóa và mở rộng. Giao cho mọi người vai trò rõ "
                  "ràng. Kế hoạch đặt lệnh phát, Sản xuất lắp ráp, Kỹ thuật kiểm tra năng lực. Chất lượng "
                  "giữ các kiểm soát, Vật tư giữ bộ linh kiện sẵn sàng. Ai sẽ phụ trách thí điểm của bạn?",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "versus", "items": [
        {"label": "All phones first", "sub": "Then boxes, then audio", "icon": "stack", "with": 1},
        {"label": "Small repeating sequences", "sub": "Matched to real demand", "icon": "sequence", "with": "example"}]},
    "p02": {"type": "icons", "items": [
        {"label": "Demand is uneven", "icon": "wave"}, {"label": "Chasing spikes", "sub": "Overtime, stock", "icon": "clock", "tone": "bad"},
        {"label": "Level the releases", "icon": "sequence"}, {"label": "Some buffer", "icon": "box"}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Build it all Monday", "sub": "Overtime, rushed test", "icon": "stack"},
            {"label": "Spread across the week", "sub": "Due date allowed it", "icon": "calendar"}]}},
    "p03": {"type": "flow", "items": [
        {"label": "Mura", "sub": "Uneven releases make peaks", "icon": "wave", "tone": "bad", "with": 0},
        {"label": "Muri", "sub": "Peaks overload people, machines", "icon": "weight", "tone": "bad", "with": 1},
        {"label": "Muda", "sub": "Defects, waiting, inventory", "icon": "trash", "tone": "bad", "with": 2}],
        "then": {"type": "bars", "label": "", "note": "A queue piles up at test", "unit": "units in one day", "with": "example", "items": [
            {"label": "Tester can do", "value": 2000, "tone": "good", "with": "example"},
            {"label": "Released", "value": 3200, "tone": "bad", "with": "example"}]}},
    "p04": {"type": "icons", "items": [
        {"label": "A sensible horizon", "icon": "calendar"}, {"label": "Net demand", "icon": "count"},
        {"label": "÷ production days", "icon": "sequence"}, {"label": "Check it can hold", "icon": "search"}],
        "then": {"type": "stat", "value": 6000, "icon": "chartUp", "label": "good units a day, every day",
                 "unit": "30,000 units of net need ÷ 5 days", "with": "example"}},
    "p05": {"type": "steps", "items": [
        {"label": "Phone", "sub": "P", "with": "example"}, {"label": "Box", "sub": "B", "with": "example"},
        {"label": "Phone", "sub": "P", "with": "example"}, {"label": "Audio", "sub": "A", "with": "example"},
        {"label": "Box", "sub": "B", "with": "example"}, {"label": "Phone", "sub": "P", "with": "example"}]},
    "p06": {"type": "icons", "items": [
        {"label": "TAKT", "sub": "The customer's pace", "icon": "clock", "with": 0},
        {"label": "Net time ÷ good units", "icon": "count", "with": 1},
        {"label": "Pitch", "sub": "Time to release one batch", "icon": "box", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "One unit every 4.2 s", "icon": "clock", "with": "example"},
            {"label": "× a 100-unit batch", "icon": "box", "with": "example"},
            {"label": "= a 7-minute pitch", "icon": "check", "tone": "good", "with": "example"}]}},
    "p07": {"type": "doc", "items": [
        {"label": "Leveling box · shared line", "icon": "calendar", "with": 0},
        {"label": "08:00  Phone · Box · Phone", "icon": "sequence", "with": 1},
        {"label": "08:30  Audio · Box · Phone", "icon": "sequence", "with": 1},
        {"label": "09:00  Next lot: kits ready", "icon": "box", "with": 2},
        {"label": "Missed slot? Visible at once", "icon": "warning", "with": 3}]},
    "p08": {"type": "icons", "items": [
        {"label": "More changeovers", "icon": "sequence", "with": 0},
        {"label": "EPEI", "sub": "Every part every interval", "icon": "calendar", "with": 1},
        {"label": "SMED", "sub": "Setup outside stopped time", "icon": "wrench", "with": 2}],
        "then": {"type": "compare", "before": {"label": "Before", "value": 20}, "after": {"label": "After SMED", "value": 8},
                 "suffix": " min", "unit": "per changeover, six a day", "note": "72 minutes back every day", "with": "example"}},
    "p09": {"type": "bars", "label": "One tester", "value": 300, "note": "short even before losses: add a second tester", "unit": "tests an hour (40% of units need a 12 s test)", "items": [
        {"label": "Tests needed", "value": 343, "tone": "bad", "with": "example"}]},
    "p10": {"type": "icons", "items": [
        {"label": "Kanban signals", "icon": "label"}, {"label": "FIFO lanes", "icon": "sequence"},
        {"label": "WIP limits", "icon": "stack"}, {"label": "Kitting to the pitch", "icon": "tray"}]},
    "p11": {"type": "icons", "items": [
        {"label": "A frozen window", "icon": "lock", "with": 0},
        {"label": "Floor rescheduling", "sub": "Causes chaos", "icon": "warning", "tone": "bad", "with": 1},
        {"label": "Who approves", "icon": "person", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "500 audio wanted early", "icon": "box", "with": "example"},
            {"label": "Check dates, stock, parts, test", "icon": "search", "with": "example"},
            {"label": "Then change the next slots", "icon": "sequence", "tone": "good", "with": "example"}]}},
    "p12": {"type": "icons", "items": [
        {"label": "Output + stability", "icon": "chartUp"}, {"label": "Schedule adherence", "icon": "check"},
        {"label": "WIP days", "icon": "clock"}, {"label": "FPY, downtime, overtime", "icon": "shield"}],
        "then": {"type": "stat", "value": 95, "suffix": "%", "icon": "check", "label": "of scheduled units completed",
                 "unit": "12,000 units of WIP = 2 days of output", "with": "example"}},
    "p13": {"type": "stat", "value": 4.2, "decimals": 1, "suffix": " s", "icon": "clock", "label": "average TAKT, mix 3 : 2 : 1",
            "unit": "phones : set-top boxes : audio", "with": 0,
            "then": {"type": "bars", "label": "", "note": "One pattern about every 4 minutes", "unit": "units in a 60-unit pattern", "with": 1, "items": [
                {"label": "Phones", "value": 30, "with": 1}, {"label": "Boxes", "value": 20, "with": 1},
                {"label": "Audio", "value": 10, "with": 1}]}},
    "p14": {"type": "icons", "items": [
        {"label": "Gross time", "icon": "clock", "tone": "bad"}, {"label": "Equal quantities", "icon": "scale", "tone": "bad"},
        {"label": "Over-planning", "icon": "stack", "tone": "bad"}, {"label": "Skipping first-off", "icon": "warning", "tone": "bad"}]},
    "p15": {"type": "timeline", "items": [
        {"label": "Demand, mix, TAKT, setups", "sub": "Days 1–30", "icon": "clipboard", "with": 1},
        {"label": "Pilot board, kitting, changeovers", "sub": "31–60", "icon": "calendar", "with": 2},
        {"label": "Verify, standardize, expand", "sub": "61–90", "icon": "chartUp", "with": 3}],
        "then": {"type": "icons", "with": "example", "items": [
            {"label": "Planning", "icon": "calendar", "with": "example"}, {"label": "Production", "icon": "wrench", "with": "example"},
            {"label": "Engineering", "icon": "gear", "with": "example"}, {"label": "Quality", "icon": "shield", "with": "example"},
            {"label": "Materials", "icon": "box", "with": "example"}]}},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p06",
        "question": "Kavya needs 3,000 phones, 2,000 boxes and 1,000 audio devices. Which sequence is "
                    "mix-leveled?",
        "options": ["All phones, then all boxes, then all audio", "Phone–Box–Phone–Audio–Box–Phone, repeated",
                    "One of each product, in turn"],
        "correct": 1,
        "explanation": "The repeating pattern follows the 3 : 2 : 1 demand ratio. Big batches create peaks; "
                       "equal quantities ignore the real mix.",
        "q_script": "Kiểm tra nhanh. Kavya cần ba nghìn điện thoại, hai nghìn đầu thu và một nghìn thiết bị "
                    "âm thanh. Trình tự nào được san bằng cơ cấu? Hãy nghĩ vài giây.",
        "a_script": "Mẫu lặp. Điện thoại, đầu thu, điện thoại, âm thanh, đầu thu, điện thoại. Nó theo tỷ lệ "
                    "nhu cầu. Số lượng bằng nhau bỏ qua cơ cấu thực.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "A customer suddenly wants 500 audio devices early. What should Kavya do FIRST?",
        "options": ["Insert them in the very next slot", "Check due dates, stock, parts and test capacity, then change the slots",
                    "Refuse — the schedule is frozen", "Add overtime and build them all today"],
        "correct": 1,
        "explanation": "Check the impact first, then change the next release slots using the agreed rules. "
                       "Jumping the queue blindly, or refusing outright, both cause trouble.",
        "q_script": "Thêm một câu, lần này là tình huống. Khách hàng bất ngờ muốn năm trăm thiết bị âm thanh "
                    "sớm. Kavya nên làm gì trước? Hãy suy nghĩ.",
        "a_script": "Kiểm tra tác động trước. Ngày giao, thành phẩm, linh kiện và năng lực kiểm tra. Rồi đổi "
                    "các ô phát lệnh kế tiếp, theo quy tắc đã thống nhất. Chen hàng mù quáng, hay từ chối "
                    "thẳng, đều gây rắc rối.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
