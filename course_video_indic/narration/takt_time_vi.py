"""takt_time in Vietnamese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Vietnamese neural female voice (vi-VN-HoaiMyNeural).

  bash tools/build_hindi.sh takt_time_vi --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "tt_vi"
NAME = "takt_time_vi"
LANG = "vi"
VOICE = "vi-VN-HoaiMyNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Vietnamese script for the voice. Longest first.
SPOKEN = {
    "Uniform Production": "diu-ni-phom pờ-rô-đắc-sần",
    "Yamazumi": "Da-ma-zu-mi",
    "Heijunka": "Hây-dzun-ca",
    "Kanban": "Can-ban",
    "SMED": "ét-mét",
    "TAKT": "tắc",
    "UPPH": "u pê pê hát",
    "UPH": "u pê hát",
    "WIP": "vê-kép i pê",
    "SOP": "ét ô pê",
    "A": "a",
    "B": "bê",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Mọi máy trên chuyền máy ảnh của Rohan đều trông bận rộn. Các trạm đầu chạy hết tốc lực. "
    "Vậy mà khâu xuất hàng vẫn lỡ xe tải. Chuyền bận rộn sao vẫn trễ? Trong bài này, bạn sẽ "
    "học TAKT time, nhịp do khách hàng đặt ra. Bạn sẽ biết cách tính đúng, và dùng nó để cân "
    "bằng, bố trí người và vận hành chuyền. Cùng theo chân Rohan, kỹ sư kế hoạch ở một nhà "
    "máy máy ảnh."
)
OUTRO_SCRIPT = (
    "Vậy, ba điều cần nhớ. TAKT là thời gian khả dụng ròng chia cho nhu cầu khách hàng. Đó là "
    "nhịp bạn cần, không phải thời gian một trạm thật sự làm. Và hãy tính tổn thất thật, như "
    "dừng máy và tỷ lệ đạt, không phải tốc độ lý thuyết. Việc của bạn tuần này. Tính TAKT cho "
    "một chuyền của bạn, và so với trạm chậm nhất. Bạn đã làm rất tốt khi hoàn thành bài này. "
    "Tiếp theo, bạn sẽ học Uniform Production."
)

# One story thread: Rohan's network-camera plant. 7,200 good cameras/day, 1,200 net
# minutes/day over three shifts -> TAKT 10 s; final test 18 s per unit is the constraint.
# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What TAKT Time Is",
        "points": [("Takt: German for beat, or rhythm", "TAKT đến từ"),
                   ("The pace that meets customer demand", "Đó là nhịp"),
                   ("TAKT = net available time ÷ demand", "Chia thời gian khả dụng ròng")],
        "example": "420 net minutes ÷ 840 cameras = one camera every 30 seconds.",
        "example_cue": "Giả sử một ca có",
        "script": "Đây là ý chính. TAKT đến từ tiếng Đức, nghĩa là nhịp, hay tiết tấu. Đó là nhịp bạn phải "
                  "làm xong sản phẩm để đáp ứng nhu cầu khách hàng. Công thức rất đơn giản. Chia thời gian "
                  "khả dụng ròng cho nhu cầu. Giả sử một ca có bốn trăm hai mươi phút. Khách cần tám trăm "
                  "bốn mươi máy ảnh. Vậy là cứ ba mươi giây một máy ảnh. Đó có phải thời gian công nhân "
                  "thật sự làm không? Không.",
    },
    {
        "key": "p02", "num": 2, "title": "Why TAKT Matters",
        "points": [("Links your customer to the shop floor", "TAKT nối khách hàng"),
                   ("No shared pace → overproduction, WIP", "Không có nhịp chung"),
                   ("Plan staffing, balance work, pace materials", "TAKT giúp bạn lập kế hoạch")],
        "example": "Rohan's assembly built 1,000 cameras ahead of test. Utilization looked great; the trucks "
                   "still left late.",
        "example_cue": "Khâu lắp ráp làm trước",
        "script": "TAKT nối khách hàng với xưởng. Không có nhịp chung, các trạm đầu sản xuất thừa, và WIP "
                  "chất đống. Thiếu hụt bị che giấu, và xuất hàng thành cuộc chạy đua. Đó chính là chuyện "
                  "của Rohan. Khâu lắp ráp làm trước một nghìn máy ảnh so với khâu kiểm tra. Hiệu suất sử "
                  "dụng trông rất tốt. Nhưng xe tải vẫn đi trễ. TAKT giúp bạn lập kế hoạch nhân sự, cân "
                  "bằng việc, và điều nhịp vật tư. Nhưng trước hết, bạn cần đúng số liệu. Bắt đầu từ đâu?",
    },
    {
        "key": "p03", "num": 3, "title": "Net Available Time",
        "points": [("Start with shift length", "Lấy độ dài ca"),
                   ("Subtract planned breaks, meetings, cleaning", "Rồi trừ giờ nghỉ"),
                   ("Don't subtract random downtime here", "đừng trừ thời gian dừng máy ngẫu nhiên"),
                   ("Write down your assumptions", "ghi lại các giả định")],
        "example": "480 min shift − breaks − a short meeting = 420 net minutes.",
        "example_cue": "Một ca tám giờ",
        "script": "Bắt đầu với thời gian khả dụng ròng. Lấy độ dài ca. Rồi trừ giờ nghỉ, họp và vệ sinh "
                  "theo kế hoạch. Một ca tám giờ là bốn trăm tám mươi phút. Trừ giờ nghỉ và một cuộc họp "
                  "ngắn, bạn còn bốn trăm hai mươi. Nhưng đừng trừ thời gian dừng máy ngẫu nhiên ở đây. Đó "
                  "là tổn thất bạn xử lý khi kiểm tra năng lực. Hãy nhất quán, và ghi lại các giả định. Còn "
                  "nửa kia của công thức thì sao?",
    },
    {
        "key": "p04", "num": 4, "title": "Customer Demand",
        "points": [("Demand and time: same period", "Nhu cầu phải cùng kỳ"),
                   ("Good units needed, not units started", "Dùng số hàng đạt"),
                   ("Mixed models: check each one", "Trên chuyền nhiều mẫu"),
                   ("Recalculate when demand or shifts change", "tính lại mỗi khi")],
        "example": "Daily demand with one shift's time = nonsense.",
        "example_cue": "Trộn nhu cầu ngày",
        "script": "Nhu cầu phải cùng kỳ với thời gian của bạn. Nếu dùng nhu cầu theo ngày, hãy dùng thời "
                  "gian ròng theo ngày. Trộn nhu cầu ngày với thời gian một ca thì vô nghĩa. Dùng số hàng "
                  "đạt khách cần, không phải số bạn đưa vào làm. Trên chuyền nhiều mẫu, TAKT chung chỉ là "
                  "định hướng. Nhưng mỗi mẫu vẫn cần kiểm tra năng lực riêng. Và tính lại mỗi khi nhu cầu "
                  "hay ca thay đổi. Vậy TAKT khác thời gian chu kỳ thế nào?",
    },
    {
        "key": "p05", "num": 5, "title": "TAKT vs Cycle vs Lead Time",
        "points": [("TAKT: the pace you need", "TAKT là nhịp bạn cần"),
                   ("Cycle time: what a station takes", "Thời gian chu kỳ là"),
                   ("Lead time: the whole journey", "Thời gian dẫn là"),
                   ("Cycle > TAKT = can't keep up", "Nếu thời gian chu kỳ")],
        "example": "One of Rohan's lines: final test 38 s vs TAKT 30 s. It needed improvement, or a second "
                   "tester.",
        "example_cue": "Trên một chuyền của Rohan",
        "script": "Đây là nhầm lẫn phổ biến nhất. TAKT là nhịp bạn cần. Thời gian chu kỳ là thời gian một "
                  "trạm thật sự làm, đo tại xưởng. Thời gian dẫn là cả hành trình, gồm chờ và di chuyển. "
                  "Nếu thời gian chu kỳ dài hơn TAKT, trạm đó không theo kịp. Trên một chuyền của Rohan, "
                  "kiểm tra cuối mất ba mươi tám giây, so với TAKT ba mươi. Nó cần cải tiến, hoặc thêm "
                  "người kiểm tra. Luôn xác định điểm đầu và điểm cuối trước.",
    },
    {
        "key": "p06", "num": 6, "title": "Pitch, UPH and UPPH",
        "points": [("UPH: the hourly rate you need", "Sản phẩm mỗi giờ"),
                   ("Pitch: time to fill one pack", "Pitch là"),
                   ("UPPH: good output per person-hour", "UPPH đo"),
                   ("Theory isn't output", "lý thuyết không phải sản lượng")],
        "example": "TAKT 24 s → 150 units an hour. Pack of 20 → a pitch of 8 minutes.",
        "example_cue": "Với TAKT hai mươi bốn giây",
        "script": "TAKT gắn với vài con số hữu ích khác. Sản phẩm mỗi giờ, hay UPH, là tốc độ mỗi giờ bạn "
                  "cần. Pitch là thời gian làm đầy một kiện chuẩn. Với TAKT hai mươi bốn giây, bạn cần một "
                  "trăm năm mươi sản phẩm mỗi giờ. Kiện hai mươi cái cho pitch tám phút. UPPH đo sản lượng "
                  "đạt trên mỗi giờ công. Nhưng nhớ, lý thuyết không phải sản lượng. Sản lượng thật tùy vào "
                  "thời gian chạy máy và tỷ lệ đạt. Vậy cân bằng việc thế nào?",
    },
    {
        "key": "p07", "num": 7, "title": "Balancing with Yamazumi",
        "points": [("Time each work element", "Chia mỗi việc"),
                   ("Stack each operator's work as a bar", "Xếp việc của từng công nhân"),
                   ("Draw the TAKT line across", "Rồi kẻ đường TAKT"),
                   ("Move or redesign within safety & skill", "Vậy bạn chuyển hoặc thiết kế lại")],
        "example": "TAKT 40 s: Operator A has 52 s of work, Operator B only 25 s.",
        "example_cue": "Ở một cụm của Rohan",
        "script": "Bạn dùng biểu đồ Yamazumi. Chia mỗi việc thành các bước lặp lại, và bấm giờ. Xếp việc "
                  "của từng công nhân thành một cột. Rồi kẻ đường TAKT ngang qua. Cột nào vượt đường là quá "
                  "tải. Ở một cụm của Rohan, TAKT là bốn mươi giây. Công nhân A có năm mươi hai giây việc. "
                  "Công nhân B chỉ có hai mươi lăm. Vậy bạn chuyển hoặc thiết kế lại việc, trong giới hạn "
                  "an toàn và kỹ năng. Bạn cần bao nhiêu người?",
    },
    {
        "key": "p08", "num": 8, "title": "Minimum Operators",
        "points": [("Work content ÷ TAKT, round up", "Chia tổng thời gian thao tác thủ công"),
                   ("A starting point only", "coi đó là điểm khởi đầu"),
                   ("Use a stable time study", "Dùng nghiên cứu thời gian ổn định")],
        "example": "310 s of work ÷ 40 s TAKT = 7.75 → at least 8 operators.",
        "example_cue": "Cụm của Rohan có",
        "script": "Đây là cách ước tính nhanh. Chia tổng thời gian thao tác thủ công cho TAKT, rồi làm tròn "
                  "lên. Cụm của Rohan có ba trăm mười giây việc mỗi máy ảnh. Với TAKT bốn mươi, ra bảy phẩy "
                  "bảy lăm. Vậy bạn cần ít nhất tám công nhân. Nhưng hãy coi đó là điểm khởi đầu. Đi lại, "
                  "cấp hàng, kiểm tra chất lượng và tay nghề đều quan trọng. Dùng nghiên cứu thời gian ổn "
                  "định, không phải một chu kỳ tốt nhất. Điều gì giới hạn sản lượng?",
    },
    {
        "key": "p09", "num": 9, "title": "Bottlenecks & Parallel Stations",
        "points": [("The bottleneck limits good output", "Đó là bước giới hạn"),
                   ("Capacity = 3,600 ÷ cycle time", "Năng lực mỗi giờ của một trạm"),
                   ("Apply uptime and first pass yield", "Tính thời gian chạy máy"),
                   ("Evidence before buying a machine", "Xem bằng chứng")],
        "example": "Two testers at 50 s = 144 attempts an hour → about 127 good units after uptime and "
                   "yield.",
        "example_cue": "Hai máy kiểm tra, mỗi máy năm mươi",
        "script": "Là điểm nghẽn. Đó là bước giới hạn sản lượng đạt của bạn. Năng lực mỗi giờ của một trạm "
                  "là ba nghìn sáu trăm giây, chia cho thời gian chu kỳ. Hai máy kiểm tra, mỗi máy năm mươi "
                  "giây, cho một trăm bốn mươi bốn lượt mỗi giờ. Nhưng máy có lúc dừng, và có hàng hỏng. "
                  "Tính thời gian chạy máy và tỷ lệ đạt ngay lần đầu, bạn có khoảng một trăm hai mươi bảy "
                  "sản phẩm đạt. Xem bằng chứng trước khi mua thêm máy. Còn nhiều mẫu thì sao?",
    },
    {
        "key": "p10", "num": 10, "title": "Mixed Models & Heijunka",
        "points": [("One TAKT doesn't fit every model", "Một TAKT chung"),
                   ("Check each model's station times", "Vậy hãy kiểm tra thời gian từng trạm"),
                   ("Heijunka: level volume and mix", "Dùng Heijunka"),
                   ("SMED: cut changeover losses", "dùng SMED")],
        "example": "60% Model A, 40% Model B with a longer test: schedule all the Bs together and test "
                   "drowns.",
        "example_cue": "Giả sử sáu mươi phần trăm",
        "script": "Một TAKT chung không đảm bảo mọi mẫu đều vừa. Giả sử sáu mươi phần trăm nhu cầu của "
                  "Rohan là mẫu A, và bốn mươi phần trăm là mẫu B. Mẫu B cần kiểm tra lâu hơn. Nếu kế hoạch "
                  "xếp mọi mẫu B cùng lúc, khâu kiểm tra ngập việc, dù số trung bình trông ổn. Vậy hãy kiểm "
                  "tra thời gian từng trạm của mỗi mẫu. Dùng Heijunka để san bằng sản lượng và cơ cấu. Và "
                  "dùng SMED để giảm tổn thất chuyển đổi. Còn vật tư thì sao?",
    },
    {
        "key": "p11", "num": 11, "title": "Material Flow & Kanban",
        "points": [("TAKT sets the material rhythm", "TAKT cũng đặt nhịp"),
                   ("Kanban: lead time, container size", "Số lượng Kanban"),
                   ("WIP limits between processes", "Đặt giới hạn WIP"),
                   ("Don't release work just to stay busy", "Đừng tung lệnh sản xuất mới")],
        "example": "TAKT 30 s, tote of 40 → lasts 20 minutes; replenishment must beat that.",
        "example_cue": "Với TAKT ba mươi giây",
        "script": "TAKT cũng đặt nhịp cho vật tư. Với TAKT ba mươi giây, một thùng bốn mươi linh kiện dùng "
                  "được hai mươi phút. Nên hàng phải về trước khi hết, có dự phòng cho dao động. Số lượng "
                  "Kanban còn tùy thời gian dẫn và cỡ thùng. Đặt giới hạn WIP giữa các công đoạn. Và đây là "
                  "quy tắc cứng. Đừng tung lệnh sản xuất mới chỉ để mọi trạm bận. Vậy vận hành một ngày thế "
                  "nào?",
    },
    {
        "key": "p12", "num": 12, "title": "Hourly Plan vs Actual",
        "points": [("Planned = net seconds ÷ TAKT", "Số kế hoạch bằng"),
                   ("Compare actual with plan", "Giả sử bạn làm được"),
                   ("Record why: downtime, rejects, material", "Giờ hãy ghi lý do"),
                   ("Don't blame operator speed", "Đừng đổ mọi thiếu hụt")],
        "example": "TAKT 30 s → 120 planned an hour. Made 108 = 90%, a gap of 12.",
        "example_cue": "Với TAKT ba mươi giây",
        "script": "Dùng bảng kế hoạch so với thực tế theo giờ. Số kế hoạch bằng số giây ròng trong giờ, "
                  "chia cho TAKT. Với TAKT ba mươi giây, bạn lên kế hoạch một trăm hai mươi máy ảnh đạt. "
                  "Giả sử bạn làm được một trăm lẻ tám. Là chín mươi phần trăm, thiếu mười hai. Giờ hãy ghi "
                  "lý do. Dừng máy, hàng hỏng, vật tư, hay nhân sự. Đừng đổ mọi thiếu hụt cho tốc độ công "
                  "nhân. Sẵn sàng xem trọn tình huống của Rohan chưa?",
    },
    {
        "key": "p13", "num": 13, "title": "Case Study: Camera Plant",
        "points": [("7,200 good cameras a day, 1,200 net min", "Nhà máy của Rohan phải giao"),
                   ("TAKT = 10 seconds", "Vậy TAKT là mười giây"),
                   ("Test takes 18 s — the constraint", "Nhưng kiểm tra mất"),
                   ("Two testers ≈ 353 good/hour vs 360", "Hai máy kiểm tra cho")],
        "example": "2 testers = 400 attempts/hour on paper → ≈ 353 good with real uptime and yield. Target: "
                   "360.",
        "example_cue": "Với thời gian chạy máy",
        "script": "Nhà máy của Rohan phải giao bảy nghìn hai trăm máy ảnh đạt mỗi ngày. Có một nghìn hai "
                  "trăm phút ròng, qua ba ca. Vậy TAKT là mười giây. Trạm ống kính và lắp ráp nhanh hơn "
                  "thế. Nhưng kiểm tra mất mười tám giây. Hai máy kiểm tra cho bốn trăm lượt mỗi giờ trên "
                  "giấy. Với thời gian chạy máy và tỷ lệ đạt thật, còn khoảng ba trăm năm mươi ba sản phẩm "
                  "đạt. Mục tiêu là ba trăm sáu mươi. Bạn sẽ làm gì?",
    },
    {
        "key": "p14", "num": 14, "title": "Common Mistakes",
        "points": [("DO use approved demand & net time", "Hãy dùng nhu cầu đã duyệt"),
                   ("DO update TAKT when things change", "Hãy cập nhật TAKT"),
                   ("DON'T confuse it with cycle time", "Đừng nhầm nó"),
                   ("DON'T skip tests, steps or breaks", "đừng bao giờ chạy theo tốc độ bằng cách bỏ kiểm tra, bước SOP")],
        "example": "Rohan improved tester uptime and trimmed the test cycle before buying a third tester.",
        "example_cue": "Rohan tăng thời gian chạy máy",
        "script": "Rohan tăng thời gian chạy máy kiểm tra, và rút ngắn chu kỳ kiểm tra, trước khi mua máy "
                  "thứ ba. Giờ, hãy tránh lỗi thường gặp. Hãy dùng nhu cầu đã duyệt và đúng thời gian ròng. "
                  "Hãy cập nhật TAKT khi nhu cầu hay ca thay đổi. Đừng nhầm nó với thời gian chu kỳ. Đừng "
                  "dùng tổng giờ ca. Và đừng bao giờ chạy theo tốc độ bằng cách bỏ kiểm tra, bước SOP hay "
                  "giờ nghỉ. Trưởng nhóm có giải thích được số liệu sau TAKT trên bảng không?",
    },
    {
        "key": "p15", "num": 15, "title": "90-Day Roadmap",
        "points": [("Days 1–30: demand, net time, cycle times", "Trong ba mươi ngày đầu"),
                   ("Days 31–60: Yamazumi, hourly boards", "Ba mươi ngày tiếp"),
                   ("Days 61–90: verify output & yield, scale", "Ba mươi ngày cuối"),
                   ("Aim: reliable good output", "Hãy nhớ mục tiêu")],
        "example": "Reliable good output at the customer's pace — not keeping every station busy.",
        "example_cue": "Đó là sản lượng đạt ổn định",
        "script": "Bắt đầu với một chuyền tiêu biểu trong nhà máy. Trong ba mươi ngày đầu, thu thập nhu "
                  "cầu, thời gian ròng và thời gian chu kỳ thật, và vẽ mức cân bằng hiện tại. Ba mươi ngày "
                  "tiếp, thử Yamazumi, công việc chuẩn và bảng theo giờ. Xử lý điểm nghẽn. Ba mươi ngày "
                  "cuối, xác nhận sản lượng và tỷ lệ đạt, đào tạo người dự phòng, rồi mở rộng. Hãy nhớ mục "
                  "tiêu. Đó là sản lượng đạt ổn định theo nhịp khách hàng. Không phải giữ mọi trạm bận.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Takt = beat", "icon": "wave", "with": 0}, {"label": "The pace demand sets", "icon": "clock", "with": 1},
        {"label": "Net time ÷ demand", "icon": "count", "with": 2}],
        "then": {"type": "stat", "value": 30, "suffix": " s", "icon": "camera", "label": "one camera every 30 seconds",
                 "unit": "420 net minutes ÷ 840 cameras", "with": "example"}},
    "p02": {"type": "versus", "items": [
        {"label": "1,000 built ahead of test", "sub": "Busy stations, late trucks", "icon": "stack", "with": "example"},
        {"label": "One shared pace", "sub": "Staffing, balance, materials", "icon": "clock", "with": 2}]},
    "p03": {"type": "flow", "items": [
        {"label": "480 min shift", "icon": "clock", "with": 0},
        {"label": "− breaks, meeting, cleaning", "icon": "calendar", "with": 1},
        {"label": "= 420 net minutes", "sub": "Random downtime is not taken off here", "icon": "check", "tone": "good", "with": "example"}]},
    "p04": {"type": "versus", "items": [
        {"label": "Daily demand ÷ one shift", "sub": "Gives nonsense", "icon": "cross", "with": "example"},
        {"label": "Same period for both", "sub": "Good units, not units started", "icon": "calendar", "with": 0}]},
    "p05": {"type": "icons", "items": [
        {"label": "TAKT", "sub": "The pace you need", "icon": "clock", "with": 0},
        {"label": "Cycle time", "sub": "What a station takes", "icon": "gear", "with": 1},
        {"label": "Lead time", "sub": "The whole journey", "icon": "sequence", "with": 2}],
        "then": {"type": "bars", "label": "", "note": "Test can't keep up: improve it, or add a tester", "unit": "seconds per camera", "with": "example", "items": [
            {"label": "TAKT", "value": 30, "tone": "good", "with": "example"},
            {"label": "Final test", "value": 38, "tone": "bad", "with": "example"}]}},
    "p06": {"type": "icons", "items": [
        {"label": "UPH", "sub": "Hourly rate needed", "icon": "chartUp", "with": 0},
        {"label": "Pitch", "sub": "Time to fill a pack", "icon": "box", "with": 1},
        {"label": "UPPH", "sub": "Good output per person-hour", "icon": "person", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "TAKT 24 s", "icon": "clock", "with": "example"},
            {"label": "= 150 units an hour", "icon": "chartUp", "with": "example"},
            {"label": "Pack of 20 = pitch of 8 min", "icon": "box", "tone": "good", "with": "example"}]}},
    "p07": {"type": "icons", "items": [
        {"label": "Time each element", "icon": "clock"}, {"label": "Stack each operator", "icon": "stack"},
        {"label": "Draw the TAKT line", "icon": "sequence"}, {"label": "Move work, safely", "icon": "person"}],
        "then": {"type": "bars", "label": "TAKT", "value": 40, "suffix": " s", "note": "A is overloaded", "unit": "seconds of work per operator", "with": "example", "items": [
            {"label": "Operator A", "value": 52, "tone": "bad", "with": "example"},
            {"label": "Operator B", "value": 25, "with": "example"}]}},
    "p08": {"type": "icons", "items": [
        {"label": "Work ÷ TAKT, round up", "icon": "count", "with": 0},
        {"label": "A starting point", "icon": "sequence", "with": 1},
        {"label": "Stable time study", "icon": "clock", "with": 2}],
        "then": {"type": "stat", "value": 8, "icon": "person", "label": "operators, at least",
                 "unit": "310 s of work ÷ 40 s TAKT = 7.75, rounded up", "with": "example"}},
    "p09": {"type": "icons", "items": [
        {"label": "The bottleneck", "icon": "warning", "tone": "bad"}, {"label": "3,600 ÷ cycle time", "icon": "count"},
        {"label": "Uptime × yield", "icon": "chartUp"}, {"label": "Evidence first", "icon": "search"}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "2 testers at 50 s", "icon": "test", "with": "example"},
            {"label": "144 attempts an hour", "icon": "count", "with": "example"},
            {"label": "≈ 127 good after uptime, yield", "icon": "check", "tone": "good", "with": "example"}]}},
    "p10": {"type": "versus", "items": [
        {"label": "All the Bs together", "sub": "Test drowns", "icon": "stack", "with": "example"},
        {"label": "Level the mix", "sub": "Heijunka + SMED", "icon": "sequence", "with": 2}]},
    "p11": {"type": "stat", "value": 20, "suffix": " min", "icon": "box", "label": "a tote of 40 parts lasts",
            "unit": "at a 30 s TAKT: replenishment must beat it", "with": "example"},
    "p12": {"type": "bars", "label": "", "note": "90%: a gap of 12. Record why.", "unit": "good cameras in one hour, TAKT 30 s", "items": [
        {"label": "Planned", "value": 120, "with": "example"},
        {"label": "Made", "value": 108, "tone": "bad", "with": "example"}]},
    "p13": {"type": "stat", "value": 10, "suffix": " s", "icon": "clock", "label": "TAKT for 7,200 good cameras a day",
            "unit": "1,200 net minutes ÷ 7,200 cameras", "with": 1,
            "then": {"type": "bars", "label": "Target", "value": 360, "unit": "good cameras an hour, two testers", "with": 3, "items": [
                {"label": "On paper", "value": 400, "with": 3},
                {"label": "Real", "value": 353, "tone": "bad", "with": 3}]}},
    "p14": {"type": "icons", "items": [
        {"label": "Approved demand + net time", "icon": "check", "tone": "good"},
        {"label": "Update when things change", "icon": "sequence", "tone": "good"},
        {"label": "Not cycle time", "icon": "cross", "tone": "bad"},
        {"label": "Never skip tests or breaks", "icon": "warning", "tone": "bad"}]},
    "p15": {"type": "timeline", "items": [
        {"label": "Demand, net time, cycle times", "sub": "Days 1–30", "icon": "clipboard", "with": 0},
        {"label": "Yamazumi, hourly boards", "sub": "31–60", "icon": "stack", "with": 1},
        {"label": "Verify output and yield, scale", "sub": "61–90", "icon": "chartUp", "with": 2}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "A shift has 25,200 net seconds and the customer needs 840 units. What is the TAKT time?",
        "options": ["20 seconds", "30 seconds", "40 seconds"],
        "correct": 1,
        "explanation": "TAKT = net available time ÷ demand = 25,200 ÷ 840 = 30 seconds per unit.",
        "q_script": "Kiểm tra nhanh. Một ca có hai mươi lăm nghìn hai trăm giây ròng. Khách cần tám trăm bốn "
                    "mươi sản phẩm. TAKT time là bao nhiêu? Hãy nghĩ vài giây.",
        "a_script": "Là ba mươi giây. TAKT là thời gian khả dụng ròng chia cho nhu cầu. Vậy cứ ba mươi giây "
                    "một sản phẩm.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "Final test takes 38 s per unit, but TAKT is 30 s. A manager says: \"Tell the testers to "
                    "go faster.\" What should the team do FIRST?",
        "options": ["Skip part of the test to save time", "Analyze the test station's losses and capacity",
                    "Build extra stock upstream", "Recalculate TAKT using gross shift time"],
        "correct": 1,
        "explanation": "A cycle time above TAKT is a capacity problem. Study the station's losses, cycle and "
                       "uptime, then improve or add verified capacity. Skipping tests or hiding it with stock "
                       "creates new problems.",
        "q_script": "Thêm một câu, lần này là tình huống. Kiểm tra cuối mất ba mươi tám giây, nhưng TAKT là "
                    "ba mươi. Một quản lý nói, bảo người kiểm tra làm nhanh lên. Nhóm nên làm gì trước? Hãy "
                    "suy nghĩ.",
        "a_script": "Phân tích trạm kiểm tra trước. Xem tổn thất, chu kỳ và thời gian chạy máy, rồi cải tiến, "
                    "hoặc thêm năng lực đã kiểm chứng. Bỏ kiểm tra hay làm tồn kho chỉ tạo vấn đề mới.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
