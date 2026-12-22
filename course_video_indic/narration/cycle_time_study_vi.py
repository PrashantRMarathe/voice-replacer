"""cycle_time_study in Vietnamese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Vietnamese neural female voice (vi-VN-HoaiMyNeural).

  bash tools/build_hindi.sh cycle_time_study_vi --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "ct_vi"
NAME = "cycle_time_study_vi"
LANG = "vi"
VOICE = "vi-VN-HoaiMyNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Vietnamese script for the voice. Longest first.
SPOKEN = {
    "Cycle Time Study": "sai-cồ thai xờ-ta-đi",
    "Design Thinking": "đi-zai thinh-kinh",
    "Gemba": "Ghem-ba",
    "TAKT": "tắc",
    "ECRS": "e xê e-rờ ét",
    "UPH": "u pê hát",
    "FPY": "ép pê i-dài",
    "SOP": "ét ô pê",
    "ESD": "e ét đê",
    "A": "a",
    "C": "xê",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Báo cáo nói mọi trạm đều nhanh hơn hai mươi bốn giây. Vậy mà chuyền màn hình vẫn trượt "
    "mục tiêu mỗi giờ, ca này qua ca khác. Vậy số liệu của ai sai? Nghe quen không? Trong bài "
    "này, bạn sẽ học Cycle Time Study. Bạn sẽ biết cách bấm giờ một trạm đúng cách, tìm điểm "
    "nghẽn thật, và sửa nó mà không ép người làm nhanh hơn. Cùng theo chân Imran, kỹ sư quy "
    "trình trên chuyền lắp ráp màn hình."
)
OUTRO_SCRIPT = (
    "Vậy, ba điều cần nhớ. Xác định ranh giới trước, nếu không số liệu không so được. Nhìn độ "
    "dao động, không chỉ trung bình. Và sửa phương pháp tại điểm nghẽn, đừng bao giờ bỏ kiểm "
    "tra chất lượng. Hành động tuần này của bạn. Bấm giờ mười chu kỳ tại một trạm, và so chu "
    "kỳ dài nhất với TAKT. Bạn đã làm rất tốt khi hoàn thành bài này. Tiếp theo, bạn sẽ học "
    "Design Thinking."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Cycle Time Is",
        "points": [("Time between completed units", "khoảng thời gian giữa"),
                   ("At a defined boundary", "tại ranh giới bạn xác định"),
                   ("Under stated conditions", "trong điều kiện bạn nêu rõ")],
        "example": "The report said station C took 21 seconds. Imran's stopwatch said 28.",
        "example_cue": "Báo cáo nói",
        "script": "Hãy bắt đầu với định nghĩa rõ ràng. Thời gian chu kỳ là khoảng thời gian giữa hai sản "
                  "phẩm hoàn thành liên tiếp. Nó được đo tại ranh giới bạn xác định, trong điều kiện bạn "
                  "nêu rõ. Nghe đơn giản nhỉ? Nhưng không phải vậy. Báo cáo nói trạm kiểm tra hiển thị mất "
                  "hai mươi mốt giây. Imran đứng đó với đồng hồ bấm giờ, và đo được hai mươi tám. Cả hai số "
                  "đều trung thực. Vậy sao cả hai cùng đúng?",
    },
    {
        "key": "p02", "num": 2, "title": "Boundaries Matter",
        "points": [("Manual time: hands-on work", "Thời gian thủ công là"),
                   ("Machine time: test, dispense, cure", "Thời gian máy là"),
                   ("Station cycle: the real repeat interval", "Chu kỳ trạm"),
                   ("Same boundary, or no comparison", "Nếu hai nhóm")],
        "example": "21 seconds came from old standard times. 28 seconds was the real unit-to-unit interval.",
        "example_cue": "Báo cáo dùng",
        "script": "Vì họ đo những thứ khác nhau. Thời gian thủ công là việc bằng tay, như vặn vít và đấu "
                  "nối. Thời gian máy là tự động, như kiểm tra hay sấy keo. Chu kỳ trạm là khoảng lặp lại "
                  "thật, tính cả phần chồng lấn. Bạn không thể cộng chúng lại. Báo cáo dùng thời gian chuẩn "
                  "cũ, không tính làm lại hay chờ đợi. Imran bấm giờ từ màn hình xong này đến cái kế tiếp. "
                  "Nếu hai nhóm dùng ranh giới khác nhau, số liệu không so được. Vậy số nào quan trọng với "
                  "khách hàng?",
    },
    {
        "key": "p03", "num": 3, "title": "Cycle Time vs TAKT, Lead Time, UPH",
        "points": [("Cycle time: how often you finish one", "Thời gian chu kỳ hỏi"),
                   ("TAKT: the pace demand needs", "TAKT hỏi"),
                   ("Lead time: order to finish, with waiting", "Thời gian đáp ứng là"),
                   ("UPH: good units per hour", "UPH đếm")],
        "example": "Imran's line: TAKT 24 seconds, so it needs 150 monitors an hour.",
        "example_cue": "Trên chuyền của Imran",
        "script": "Bốn chỉ số nghe giống nhau, nhưng trả lời câu hỏi khác nhau. Thời gian chu kỳ hỏi, bao "
                  "lâu xong một cái? TAKT hỏi, nhu cầu cần nhịp nào? Thời gian đáp ứng là cả hành trình, từ "
                  "đơn hàng đến hoàn tất, tính cả chờ đợi. Có thể mất nhiều ngày, dù chu kỳ chỉ vài giây. "
                  "UPH đếm sản phẩm đạt mỗi giờ. Trên chuyền của Imran, TAKT là hai mươi bốn giây. Tức một "
                  "trăm năm mươi màn hình mỗi giờ. Bạn theo dõi chỉ số nào?",
    },
    {
        "key": "p04", "num": 4, "title": "Comparing With TAKT",
        "points": [("Above TAKT: a capacity shortfall", "Nếu thời gian chu kỳ cao hơn"),
                   ("Equal to TAKT: no headroom", "Nếu bằng nhau"),
                   ("Below TAKT: headroom, don't overproduce", "Nếu thấp hơn")],
        "example": "Station C at 28 seconds sits 4 seconds above a 24-second TAKT.",
        "example_cue": "Trạm kiểm tra hiển thị của Imran",
        "script": "Giờ hãy so chu kỳ với TAKT. Nếu thời gian chu kỳ cao hơn TAKT, trạm đó không theo kịp. "
                  "Bạn bị thiếu năng lực. Nếu bằng nhau, bạn không còn chỗ cho trục trặc hay dừng máy. Nếu "
                  "thấp hơn, bạn có dư địa. Nhưng đừng dùng nó để sản xuất thừa. Trạm kiểm tra hiển thị của "
                  "Imran ở mức hai mươi tám giây. Cao hơn TAKT bốn giây, mỗi chu kỳ. Vậy làm sao có nghiên "
                  "cứu đáng tin?",
    },
    {
        "key": "p05", "num": 5, "title": "Preparing the Study",
        "points": [("A clear purpose and station", "Chọn trạm"),
                   ("Record the conditions", "Ghi lại điều kiện"),
                   ("Normal cycles only, delays logged", "Tách khởi động"),
                   ("Explain it to the operator", "Và nói cho người vận hành")],
        "example": "Imran's goal: measure station C's repeat interval to check capacity against TAKT.",
        "example_cue": "Mục tiêu của Imran",
        "script": "Nghiên cứu tốt bắt đầu bằng mục đích. Chọn trạm, có thể là nơi nghi là điểm nghẽn, hoặc "
                  "trạm dao động nhiều. Ghi lại điều kiện. Tức là mẫu, người vận hành, ca và dụng cụ. Tách "
                  "khởi động, chuyển đổi và làm lại khỏi chu kỳ bình thường. Và nói cho người vận hành biết "
                  "vì sao bạn ở đó. Bạn nghiên cứu quy trình, không đánh giá họ. Mục tiêu của Imran chỉ một "
                  "câu. Kiểm tra trạm C so với TAKT. Sẵn sàng chia nhỏ công việc chưa?",
    },
    {
        "key": "p06", "num": 6, "title": "Breaking Down the Elements",
        "points": [("Split work into visible elements", "Chia việc"),
                   ("Clear start and finish for each", "Mỗi bước cần"),
                   ("Waiting recorded separately", "Ghi thời gian chờ riêng"),
                   ("Never cut quality or safety checks", "Đừng bao giờ bỏ")],
        "example": "Station C: load 4 s, scan label 3 s, display test 13 s, serial label 4 s, unload 3 s, "
                   "waiting 1 s.",
        "example_cue": "Imran chia trạm C",
        "script": "Chia việc thành các bước nhỏ bạn thật sự nhìn thấy. Mỗi bước cần điểm đầu và điểm cuối "
                  "rõ, để không đếm hai lần. Ghi thời gian chờ riêng với thời gian thao tác. Rồi xếp mỗi "
                  "bước là tạo giá trị, cần thiết, hay lãng phí. Đừng bao giờ bỏ một bước kiểm tra chất "
                  "lượng hay an toàn bắt buộc. Imran chia trạm C thành sáu phần. Nạp hàng, quét nhãn, kiểm "
                  "tra hiển thị, dán nhãn số sê-ri, dỡ hàng, và chút chờ đợi. Bạn sẽ nhìn vào đâu trước?",
    },
    {
        "key": "p07", "num": 7, "title": "The Stopwatch Sheet",
        "points": [("Time repeated cycles, not one", "bấm giờ nhiều chu kỳ"),
                   ("Average: 28 s. Range: 26 to 32 s", "Trung bình là"),
                   ("Log every abnormal cycle", "Ghi mọi chu kỳ bất thường")],
        "example": "The longest cycle: 32 seconds, when the label scan failed twice.",
        "example_cue": "Chu kỳ dài nhất",
        "script": "Đừng tin một chu kỳ trông đẹp. Hãy bấm giờ nhiều chu kỳ liên tiếp. Imran bấm mười. Trung "
                  "bình là hai mươi tám giây. Nhưng dao động từ hai mươi sáu đến tận ba mươi hai. Ghi mọi "
                  "chu kỳ bất thường, kèm lý do, không chỉ con số. Chu kỳ dài nhất xảy ra khi quét nhãn lỗi "
                  "hai lần. Chỉ nhìn trung bình sẽ che mất điều đó. Chu kỳ dài nhất của bạn đang che giấu "
                  "gì?",
    },
    {
        "key": "p08", "num": 8, "title": "Calculating Capacity",
        "points": [("Hourly output = 3,600 ÷ cycle time", "Sản lượng mỗi giờ là"),
                   ("Station C: about 129 an hour", "Ở hai mươi tám giây"),
                   ("Stations needed = work content ÷ TAKT", "Để biết cần bao nhiêu")],
        "example": "Demand needs 150 an hour. Station C makes about 129. That's the gap.",
        "example_cue": "Nhu cầu cần",
        "script": "Giờ đổi thời gian thành năng lực. Sản lượng mỗi giờ là số giây trong một giờ, chia cho "
                  "thời gian chu kỳ. Ở hai mươi tám giây, trạm C làm khoảng một trăm hai mươi chín màn hình "
                  "mỗi giờ. Nhu cầu cần một trăm năm mươi. Đó là khoảng cách, bằng con số rõ ràng. Để biết "
                  "cần bao nhiêu trạm, lấy tổng nội dung công việc chia cho TAKT, rồi làm tròn lên. Nêu rõ "
                  "mọi giả định. Kế hoạch của bạn có dùng thời gian thực, sau giờ nghỉ không?",
    },
    {
        "key": "p09", "num": 9, "title": "Variation Matters",
        "points": [("Averages hide long cycles", "Số trung bình che giấu"),
                   ("Plot cycles in time order", "hãy vẽ chu kỳ"),
                   ("Never delete long cycles to look good", "Đừng bao giờ xóa"),
                   ("Report spread and % over TAKT", "Báo cáo thời gian điển hình")],
        "example": "Station C: 3 of 10 cycles ran 30 seconds or more.",
        "example_cue": "Ở trạm C",
        "script": "Đây là một cái bẫy. Hai trạm có thể cùng trung bình, nhưng hoạt động rất khác. Số trung "
                  "bình che giấu chu kỳ dài gây ùn hàng. Nên hãy vẽ chu kỳ theo thứ tự thời gian. Tách theo "
                  "mẫu và ca trước khi gộp. Đừng bao giờ xóa chu kỳ dài chỉ để đẹp số trung bình. Hãy điều "
                  "tra chúng. Báo cáo thời gian điển hình, độ dao động, và tần suất vượt TAKT. Ở trạm C, ba "
                  "trên mười chu kỳ mất ba mươi giây trở lên. Nghe quen không?",
    },
    {
        "key": "p10", "num": 10, "title": "Finding the Bottleneck",
        "points": [("The slowest station sets the pace", "Trạm chậm nhất"),
                   ("Look for queues before, idle after", "Hãy tìm hàng ùn"),
                   ("Fix the constraint first", "Hãy sửa điểm nghẽn trước")],
        "example": "Stations A 19 s, B 22 s, C 28 s, D 21 s. Station C caps the line.",
        "example_cue": "Imran bấm giờ cả bốn",
        "script": "Vậy trạm nào thật sự giới hạn chuyền của bạn? Trạm chậm nhất thường quyết định nhịp. Hãy "
                  "tìm hàng ùn trước nó, và người phải chờ sau nó. Imran bấm giờ cả bốn trạm. Lắp chân đế "
                  "và vỏ, lắp bo mạch, kiểm tra hiển thị và đóng gói. Chỉ kiểm tra hiển thị vượt TAKT. Hãy "
                  "sửa điểm nghẽn trước. Tăng tốc trạm khác chỉ làm dồn thêm hàng dở dang. Vậy vì sao trạm "
                  "C chậm?",
    },
    {
        "key": "p11", "num": 11, "title": "Why Is It Slow?",
        "points": [("Go and see: the real station", "Imran xuống Gemba"),
                   ("Method, design, machine or waiting?", "Trạm chậm có thể"),
                   ("Check retries, alarms and timestamps", "Anh kiểm tra")],
        "example": "Label scan retries, and a serial label applied at the test station itself.",
        "example_cue": "Anh tìm ra hai điều",
        "script": "Imran xuống Gemba, và quan sát trạm thật. Trạm chậm có thể do phương pháp, do thiết kế, "
                  "do máy chậm, hoặc chỉ là chờ đợi. Mỗi loại cần cách sửa khác. Anh kiểm tra số lần quét "
                  "lại, mã báo động và mốc thời gian kiểm tra. Anh tìm ra hai điều. Nhãn dán bị nghiêng, "
                  "nên máy quét hay trượt. Và người vận hành còn dán nhãn số sê-ri, ngay tại đó, trong chu "
                  "kỳ. Bạn sẽ thử gì?",
    },
    {
        "key": "p12", "num": 12, "title": "Improve the Method",
        "points": [("Eliminate, Combine, Rearrange, Simplify", "Hãy nghĩ đến ECRS"),
                   ("Simple, low-cost fixes first", "Rồi xem"),
                   ("Never skip tests to save time", "Nhưng đừng bao giờ rút chu kỳ")],
        "example": "A label guide straightens every label. The scanner reads first time.",
        "example_cue": "Imran thêm",
        "script": "Sửa phương pháp trước khi bảo ai làm nhanh hơn. Hãy nghĩ đến ECRS. Loại bỏ, kết hợp, sắp "
                  "xếp lại và đơn giản hóa. Rồi xem các cách sửa đơn giản, rẻ, như thanh dẫn, bộ cấp liệu "
                  "và kiểm tra mã vạch. Nhưng đừng bao giờ rút chu kỳ bằng cách bỏ kiểm tra, kiểm tra lực "
                  "siết hay kiểm soát ESD. Đó không phải cải tiến. Imran thêm một thanh dẫn nhãn nhỏ. Giờ "
                  "mọi nhãn đều thẳng, và máy quét đọc ngay lần đầu. Còn nhãn số sê-ri thì sao?",
    },
    {
        "key": "p13", "num": 13, "title": "Rebalancing the Line",
        "points": [("Move work to stations with spare time", "Chuyển việc sang"),
                   ("Keep sequence, skills and checks", "Kiểm tra trình tự"),
                   ("No new walking or ergonomic risk", "Và đảm bảo")],
        "example": "Serial label moved to station A: A 23 s, C 23 s. Every station now sits below TAKT.",
        "example_cue": "Imran chuyển nhãn số sê-ri",
        "script": "Tiếp theo, cân bằng lại chuyền. Chuyển việc sang trạm còn dư thời gian, nhưng chỉ khi an "
                  "toàn. Kiểm tra trình tự, dụng cụ, kỹ năng và bước kiểm tra ở trạm mới. Và đảm bảo không "
                  "thêm đi lại, mỏi mệt hay rủi ro lỗi. Imran chuyển nhãn số sê-ri sang trạm A. Trạm A lên "
                  "hai mươi ba giây. Trạm C giảm còn hai mươi ba. Giờ mọi trạm đều dưới TAKT. Câu chuyện "
                  "kết thúc ở đây chưa?",
    },
    {
        "key": "p14", "num": 14, "title": "Prove It, Then Standardize",
        "points": [("Trial across shifts and models", "Chạy thử"),
                   ("Compare spread, FPY and output", "So độ dao động"),
                   ("Update standard work and train", "cập nhật công việc chuẩn"),
                   ("Escalate drift fast", "Đặt một ngưỡng báo")],
        "example": "Trigger: 3 cycles in a row over TAKT means the team leader checks the station.",
        "example_cue": "Ngưỡng báo của Imran",
        "script": "Chưa đâu. Một buổi sáng nhanh chưa chứng minh gì. Chạy thử qua các ca và các mẫu. So độ "
                  "dao động, tỷ lệ đạt lần đầu và sản lượng, không chỉ trung bình. Nếu chất lượng giữ vững, "
                  "cập nhật công việc chuẩn và đào tạo mọi ca. Đặt một ngưỡng báo, để bắt sai lệch sớm. "
                  "Ngưỡng báo của Imran rất đơn giản. Ba chu kỳ liên tiếp vượt TAKT, tổ trưởng sẽ kiểm tra "
                  "trạm. Ai sẽ kiểm tra trạm của bạn?",
    },
    {
        "key": "p15", "num": 15, "title": "Your 30-Day Plan",
        "points": [("Week 1: define and baseline", "Tuần một"),
                   ("Week 2: find the bottleneck", "Tuần hai"),
                   ("Week 3: trial one countermeasure", "Tuần ba"),
                   ("Week 4: verify, standardize, train", "Tuần bốn")],
        "example": "Imran's line now meets 150 monitors an hour, with first pass yield unchanged.",
        "example_cue": "Chuyền của Imran giờ",
        "script": "Giờ đến lượt bạn. Đây là kế hoạch ba mươi ngày đơn giản. Tuần một, xác định ranh giới "
                  "một trạm, và bấm giờ ít nhất mười chu kỳ. Tuần hai, tìm điểm nghẽn và nguyên nhân. Tuần "
                  "ba, thử một biện pháp đối phó. Tuần bốn, xác minh, cập nhật SOP, và đào tạo. Chuyền của "
                  "Imran giờ đạt một trăm năm mươi mỗi giờ, và tỷ lệ đạt lần đầu không đổi. Bạn sẽ bấm giờ "
                  "trạm nào trước?",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Unit to unit", "icon": "sequence", "with": 0},
        {"label": "Defined boundary", "icon": "pin", "with": 1},
        {"label": "Stated conditions", "icon": "clipboard", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "21 s", "sub": "The report", "icon": "clipboard", "with": "example"},
            {"label": "28 s", "sub": "Imran's stopwatch", "icon": "clock", "with": "example"}]}},
    "p02": {"type": "icons", "items": [
        {"label": "Manual", "sub": "Hands-on work", "icon": "hand", "with": 0},
        {"label": "Machine", "sub": "Test, dispense, cure", "icon": "gear", "with": 1},
        {"label": "Station cycle", "sub": "Real repeat interval", "icon": "clock", "tone": "good", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Old standard times", "sub": "21 seconds", "icon": "clipboard", "with": "example"},
            {"label": "Unit to unit", "sub": "28 seconds", "icon": "sequence", "tone": "good", "with": "example"}]}},
    "p03": {"type": "icons", "items": [
        {"label": "Cycle time", "sub": "How often you finish", "icon": "clock", "with": 0},
        {"label": "TAKT", "sub": "Pace demand needs", "icon": "wave", "with": 1},
        {"label": "Lead time", "sub": "Order to finish", "icon": "calendar", "with": 2},
        {"label": "UPH", "sub": "Good units per hour", "icon": "count", "with": 3}],
        "then": {"type": "stat", "value": 150, "icon": "count", "label": "monitors an hour needed",
                 "unit": "TAKT 24 seconds", "with": "example"}},
    "p04": {"type": "ladder", "top": "SHORTFALL", "bottom": "HEADROOM", "items": [
        {"label": "Above TAKT", "icon": "warning", "tone": "bad", "with": 0},
        {"label": "Equal to TAKT", "icon": "scale", "with": 1},
        {"label": "Below TAKT", "icon": "check", "tone": "good", "with": 2}],
        "then": {"type": "bars", "label": "TAKT", "value": 24, "suffix": " s", "with": "example", "items": [
            {"label": "Station C", "value": 28, "tone": "bad", "with": "example"}]}},
    "p05": {"type": "flow", "items": [
        {"label": "Purpose and station", "icon": "pin", "with": 0},
        {"label": "Conditions", "icon": "clipboard", "with": 1},
        {"label": "Normal cycles only", "icon": "clock", "with": 2},
        {"label": "Explain to operator", "icon": "person", "tone": "good", "with": 3}]},
    "p06": {"type": "bars", "label": "", "note": "Station C elements: 28 s in total", "with": "example", "items": [
        {"label": "Load", "value": 4, "with": "example"},
        {"label": "Scan", "value": 3, "with": "example"},
        {"label": "Test", "value": 13, "with": "example"},
        {"label": "Serial label", "value": 4, "with": "example"},
        {"label": "Unload", "value": 3, "with": "example"},
        {"label": "Wait", "value": 1, "tone": "bad", "with": "example"}]},
    "p07": {"type": "bars", "label": "", "note": "Ten cycles timed at station C (seconds)", "items": [
        {"label": "Fastest", "value": 26, "tone": "good", "with": 1},
        {"label": "Average", "value": 28, "with": 1},
        {"label": "Slowest", "value": 32, "tone": "bad", "with": "example"}]},
    "p08": {"type": "compare", "before": {"label": "Station C", "value": 129}, "after": {"label": "Demand", "value": 150},
            "unit": "monitors an hour", "note": "3,600 ÷ 28 ≈ 129", "with": 1},
    "p09": {"type": "icons", "items": [
        {"label": "Averages hide", "icon": "search", "tone": "bad", "with": 0},
        {"label": "Time order", "icon": "chartUp", "with": 1},
        {"label": "Keep long cycles", "icon": "lock", "with": 2},
        {"label": "Spread, % over TAKT", "icon": "scale", "with": 3}],
        "then": {"type": "stat", "value": 3, "suffix": " / 10", "icon": "clock", "label": "cycles at 30 seconds or more",
                 "unit": "station C", "with": "example"}},
    "p10": {"type": "bars", "label": "TAKT", "value": 24, "suffix": " s", "with": "example", "items": [
        {"label": "A", "value": 19, "with": "example"},
        {"label": "B", "value": 22, "with": "example"},
        {"label": "C", "value": 28, "tone": "bad", "with": "example"},
        {"label": "D", "value": 21, "with": "example"}]},
    "p11": {"type": "icons", "items": [
        {"label": "Method", "icon": "clipboard", "with": 1},
        {"label": "Design", "icon": "shape", "with": 1},
        {"label": "Machine", "icon": "gear", "with": 1},
        {"label": "Waiting", "icon": "clock", "with": 1}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Labels at an angle", "icon": "label", "tone": "bad", "with": "example"},
            {"label": "Scan retries", "icon": "barcode", "tone": "bad", "with": "example"},
            {"label": "Serial label inside the cycle", "icon": "sticker", "tone": "bad", "with": "example"}]}},
    "p12": {"type": "steps", "items": [
        {"label": "Eliminate", "with": 0}, {"label": "Combine", "with": 0},
        {"label": "Rearrange", "with": 0}, {"label": "Simplify", "with": 0}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Before", "sub": "Labels at an angle, scan retries", "icon": "barcode", "tone": "bad", "with": "example"},
            {"label": "Label guide", "sub": "Reads first time", "icon": "check", "tone": "good", "with": "example"}]}},
    "p13": {"type": "bars", "label": "TAKT", "value": 24, "suffix": " s", "with": "example", "items": [
        {"label": "A", "value": 23, "with": "example"},
        {"label": "B", "value": 22, "with": "example"},
        {"label": "C", "value": 23, "tone": "good", "with": "example"},
        {"label": "D", "value": 21, "with": "example"}]},
    "p14": {"type": "flow", "items": [
        {"label": "Trial: shifts, models", "icon": "calendar", "with": 0},
        {"label": "Spread, FPY, output", "icon": "chartUp", "with": 1},
        {"label": "Standard work, training", "icon": "clipboard", "with": 2},
        {"label": "Trigger: 3 over TAKT", "icon": "warning", "tone": "good", "with": "example"}]},
    "p15": {"type": "timeline", "items": [
        {"label": "Define and baseline", "sub": "Week 1", "icon": "clock", "with": 0},
        {"label": "Bottleneck", "sub": "Week 2", "icon": "search", "with": 1},
        {"label": "Trial", "sub": "Week 3", "icon": "wrench", "with": 2},
        {"label": "Standardize", "sub": "Week 4", "icon": "check", "tone": "good", "with": 3}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "A station's cycle time is 30 seconds. What is its theoretical output per hour?",
        "options": ["90 units", "120 units", "180 units"],
        "correct": 1,
        "explanation": "Hourly output = 3,600 ÷ cycle time = 3,600 ÷ 30 = 120 units an hour, before any losses.",
        "q_script": "Kiểm tra nhanh. Thời gian chu kỳ của một trạm là ba mươi giây. Sản lượng lý thuyết mỗi "
                    "giờ là bao nhiêu? Hãy nghĩ vài giây.",
        "a_script": "Là một trăm hai mươi. Chia số giây trong một giờ cho thời gian chu kỳ, và nhớ, đó là "
                    "trước mọi tổn thất.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "After a change, a station's cycle time drops from 28 to 22 seconds, but first pass yield "
                    "falls. What now?",
        "options": ["Standardize it: the station is faster",
                    "Hold the change and find why quality dropped",
                    "Add a final inspector to catch the defects"],
        "correct": 1,
        "explanation": "A faster cycle that makes more defects isn't an improvement. Hold the change, find why "
                       "yield fell, and only standardize once quality holds.",
        "q_script": "Thêm một câu nữa, lần này là tình huống. Sau một thay đổi, trạm nhanh hơn sáu giây. "
                    "Nhưng tỷ lệ đạt lần đầu giảm. Nhóm nên làm gì? Hãy suy nghĩ.",
        "a_script": "Tạm dừng thay đổi, và tìm hiểu vì sao chất lượng giảm. Chu kỳ nhanh hơn mà tạo thêm lỗi "
                    "thì không phải cải tiến.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
