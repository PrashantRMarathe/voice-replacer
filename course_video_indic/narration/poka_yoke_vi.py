"""poka_yoke in Vietnamese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Vietnamese neural female voice (vi-VN-HoaiMyNeural).

  bash tools/build_hindi.sh poka_yoke_vi --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "pk_vi"
NAME = "poka_yoke_vi"
LANG = "vi"
VOICE = "vi-VN-HoaiMyNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Vietnamese script for the voice. Longest first.
SPOKEN = {
    "Shigeo Shingo": "Si-ghê-ô Sin-gô",
    "Poka Yokes": "Pô-ca Dô-kê",
    "Poka Yoke": "Pô-ca Dô-kê",
    "Pareto": "Pa-rê-tô",
    "QRQC": "quy e-rờ quy xê",
    "FMEA": "ép em-mờ e a",
    "NVR": "en-nờ vê e-rờ",
    "MES": "em-mờ e ét",
    "SOP": "ét ô pê",
    "PPM": "pê pê em-mờ",
    "SMT": "ét em-mờ tê",
    "BOM": "bê ô em-mờ",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Mười tám đầu ghi hình xuất xưởng mà thiếu một con vít. Người vận hành có tay nghề và cẩn "
    "thận. Nhưng vẫn là con người. Nghe quen không? Trong bài này, bạn sẽ học Poka Yoke, tức "
    "chống sai lỗi. Bạn sẽ thấy cách thiết kế quy trình để thao tác sai không thể xảy ra, "
    "hoặc bị phát hiện ngay. Cùng theo chân Divya, kỹ sư quy trình trên chuyền lắp ráp NVR, "
    "khi cô làm cho chất lượng không còn phụ thuộc vào trí nhớ."
)
OUTRO_SCRIPT = (
    "Vậy, có ba điều cần nhớ. Lỗi có thể dự đoán, nên hãy thiết kế để loại bỏ chúng. Ưu tiên "
    "ngăn ngừa hơn phát hiện, và phát hiện hơn cảnh báo. Và kiểm chứng mọi thiết bị bằng mẫu "
    "lỗi, để chắc nó vẫn hoạt động. Việc của bạn tuần này: tìm một khâu kiểm tra trên chuyền "
    "đang dựa vào trí nhớ, và phác thảo một Poka Yoke cho nó. Bạn đã hoàn thành bài học rất "
    "tốt. Tiếp theo, bạn sẽ học QRQC, kiểm soát chất lượng phản ứng nhanh."
)

# Each page: title, 2-5 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Poka Yoke Is",
        "points": [("Japanese for mistake-proofing", "Poka Yoke là tiếng Nhật"),
                   ("Don't rely on memory", "Đừng trông chờ ai đó"),
                   ("Wrong action impossible, or seen instantly", "Hãy thiết kế quy trình")],
        "example": "Divya replaced a 'check orientation' sticker with a keyed connector. A sticker warns. A "
                   "key prevents.",
        "example_cue": "Dây chuyền của Divya có dán nhãn",
        "script": "Đây là ý tưởng cốt lõi. Poka Yoke là tiếng Nhật, nghĩa là chống sai lỗi. Đừng trông chờ "
                  "ai đó nhớ làm đúng. Hãy thiết kế quy trình sao cho thao tác sai không thể xảy ra, hoặc "
                  "lộ ra ngay. Dây chuyền của Divya có dán nhãn: kiểm tra chiều đầu nối. Cô thay bằng đầu "
                  "nối có gờ định vị, chỉ cắm được một chiều. Nhãn chỉ cảnh báo. Gờ định vị thì ngăn lỗi. "
                  "Vậy ý tưởng này từ đâu ra?",
    },
    {
        "key": "p02", "num": 2, "title": "Error vs Defect",
        "points": [("From the Toyota Production System", "Poka Yoke ra đời"),
                   ("Error: the wrong action", "Lỗi thao tác là hành động sai"),
                   ("Defect: the bad product that follows", "Khuyết tật là sản phẩm hỏng"),
                   ("Stop the error before it's a defect", "Hãy chặn lỗi thao tác")],
        "example": "End-of-line inspection finds problems after the labor and parts are spent.",
        "example_cue": "Kiểm tra cuối chuyền chỉ phát hiện",
        "script": "Poka Yoke ra đời trong Hệ thống Sản xuất Toyota, nhờ kỹ sư Shigeo Shingo. Phát hiện then "
                  "chốt của ông rất đơn giản. Lỗi thao tác và khuyết tật là khác nhau. Lỗi thao tác là hành "
                  "động sai, như cắm ngược đầu nối. Khuyết tật là sản phẩm hỏng sinh ra sau đó. Hãy chặn "
                  "lỗi thao tác trước khi nó thành khuyết tật. Kiểm tra cuối chuyền chỉ phát hiện vấn đề "
                  "khi đã tốn công và vật tư. Sao phải đợi lâu vậy?",
    },
    {
        "key": "p03", "num": 3, "title": "The Control Hierarchy",
        "points": [("1 Eliminate: asymmetric locating pins", "Tốt nhất, loại bỏ"),
                   ("2 Prevent: barcode interlock", "Kế đến, ngăn"),
                   ("3 Detect and stop: missing-screw sensor", "Rồi phát hiện và dừng"),
                   ("4 Warn: an alarm", "Yếu hơn nữa"),
                   ("5 Inspect later — weakest", "Yếu nhất, kiểm tra sau")],
        "example": "Choose controls by how reliably they stop errors — not by how easy they are to install.",
        "example_cue": "Hãy chọn biện pháp theo mức độ",
        "script": "Không phải biện pháp nào cũng mạnh như nhau. Đây là thứ tự độ mạnh. Tốt nhất, loại bỏ "
                  "khả năng gây lỗi, bằng chốt định vị bất đối xứng. Kế đến, ngăn thao tác sai, như khóa "
                  "liên động mã vạch. Rồi phát hiện và dừng, như cảm biến báo thiếu vít. Yếu hơn nữa là còi "
                  "cảnh báo. Yếu nhất, kiểm tra sau. Hãy chọn biện pháp theo mức độ chặn lỗi tin cậy, không "
                  "phải vì dễ lắp đặt. Khâu kiểm tra của bạn đang ở mức nào?",
    },
    {
        "key": "p04", "num": 4, "title": "Engineering Rules",
        "points": [("A positive pass signal, not 'no alarm'", "Thứ nhất, tìm"),
                   ("Fail safe on power or sensor loss", "Thứ hai, thiết bị phải an toàn khi hỏng"),
                   ("Bypass: rare, logged, time-limited", "Thứ ba, việc bỏ qua"),
                   ("Test it with wrong conditions", "Thứ tư, đừng bao giờ khẳng định")],
        "example": "Divya pulled the sensor cable during a trial. The fixture stayed locked.",
        "example_cue": "Divya rút cáp cảm biến",
        "script": "Hãy theo bốn nguyên tắc kỹ thuật. Thứ nhất, tìm tín hiệu đạt rõ ràng, không chỉ là không "
                  "có báo động. Thứ hai, thiết bị phải an toàn khi hỏng. Mất điện hay mất cảm biến thì "
                  "dừng. Thứ ba, việc bỏ qua thiết bị phải hiếm, có ghi nhận và giới hạn thời gian. Thứ tư, "
                  "đừng bao giờ khẳng định nó hoạt động khi chưa thử với điều kiện sai. Divya rút cáp cảm "
                  "biến khi chạy thử. Đồ gá vẫn khóa. Vậy có những loại Poka Yoke nào?",
    },
    {
        "key": "p05", "num": 5, "title": "Three Methods",
        "points": [("Contact: shape, size, position", "Phương pháp tiếp xúc"),
                   ("Fixed value: the right count", "Phương pháp giá trị cố định"),
                   ("Motion step: the right sequence", "Phương pháp bước thao tác")],
        "example": "Orientation problem → contact. Missing part → fixed value. Scan, program, test, label in "
                   "order → motion step.",
        "example_cue": "Gặp vấn đề lắp sai chiều",
        "script": "Có ba phương pháp kinh điển. Phương pháp tiếp xúc dùng hình dạng, kích thước hoặc vị trí "
                  "để phân biệt đúng sai. Đồ gá bất đối xứng là một ví dụ. Phương pháp giá trị cố định kiểm "
                  "tra số lượng, như bộ đếm yêu cầu đủ sáu con vít. Phương pháp bước thao tác kiểm tra "
                  "trình tự. Quét, nạp chương trình, kiểm tra, rồi dán nhãn, đúng thứ tự. Mỗi cách đều có "
                  "thể ngăn hoặc phát hiện. Gặp vấn đề lắp sai chiều? Dùng tiếp xúc. Thiếu linh kiện? Dùng "
                  "giá trị cố định.",
    },
    {
        "key": "p06", "num": 6, "title": "Human Error Is Predictable",
        "points": [("Human errors are predictable", "Lỗi do con người có thể dự đoán"),
                   ("Skip, wrong part, reversed, out of order", "Người ta bỏ sót bước"),
                   ("Ask what made it possible, not who", "Vậy hãy hỏi điều gì")],
        "example": "Wrong firmware → similar recipe names → model chosen by hand → MES scan not linked to "
                   "the programmer.",
        "example_cue": "Divya truy ra lỗi nạp sai firmware",
        "script": "Lỗi do con người có thể dự đoán, nên hãy coi đó là rủi ro của hệ thống. Người ta bỏ sót "
                  "bước, lấy nhầm linh kiện, lắp ngược, hay làm sai thứ tự. Họ nhập sai thông số, hoặc nhầm "
                  "nhãn. Vậy hãy hỏi điều gì khiến lỗi xảy ra được, chứ không phải ai gây ra. Divya truy ra "
                  "lỗi nạp sai firmware là do các công thức có tên gần giống nhau. Model được chọn bằng "
                  "tay. Bước quét MES không liên kết với máy nạp. Bạn đã thấy cách khắc phục chưa?",
    },
    {
        "key": "p07", "num": 7, "title": "An 8-Step Design Method",
        "points": [("Define, observe, measure, find the cause", "Xác định khuyết tật"),
                   ("Choose the simplest robust idea", "Chọn ý tưởng đơn giản"),
                   ("Prototype and challenge with bad parts", "Làm mẫu thử"),
                   ("Update the SOP, train, monitor", "Rồi cập nhật SOP")],
        "example": "Agree success before installing: wrong parts rejected, good parts pass, pace still "
                   "holds.",
        "example_cue": "Trước khi lắp đặt bất cứ thứ gì",
        "script": "Hãy lập nhóm liên phòng ban và làm theo tám bước. Xác định khuyết tật. Quan sát thao tác "
                  "thực tế, tìm chỗ lỗi xảy ra. Đo hiện trạng, tìm nguyên nhân. Chọn ý tưởng đơn giản mà "
                  "chắc chắn nhất. Làm mẫu thử, rồi kiểm chứng bằng hàng tốt và hàng lỗi. Rồi cập nhật SOP, "
                  "đào tạo, và tiếp tục theo dõi. Trước khi lắp đặt bất cứ thứ gì, hãy thống nhất thế nào "
                  "là thành công. Hàng sai bị loại, hàng tốt được cho qua, và nhịp sản xuất vẫn giữ được.",
    },
    {
        "key": "p08", "num": 8, "title": "Assembly Applications",
        "points": [("Torque signal linked to the work order", "Cô liên kết tín hiệu lực siết"),
                   ("Fixture releases only when every screw is good", "Đồ gá chỉ nhả"),
                   ("Keyed connectors, gasket sensor", "Cô cũng thêm đầu nối")],
        "example": "Missing screws: 18 in 10,000 → 1 in 10,000, about 94% fewer.",
        "example_cue": "Thiếu vít giảm từ",
        "script": "Giờ hãy đến chuyền lắp ráp của Divya. Thiếu vít là vấn đề lớn nhất. Cô liên kết tín hiệu "
                  "lực siết của máy vặn vít với lệnh sản xuất. Đồ gá chỉ nhả khi mọi con vít đều đạt. Khay "
                  "nam châm không chứng minh được điều đó. Thiếu vít giảm từ mười tám trên mười nghìn xuống "
                  "còn một. Tức là giảm khoảng chín mươi tư phần trăm. Cô cũng thêm đầu nối có gờ định vị, "
                  "và cảm biến gioăng trước khi đóng vỏ. Còn bo mạch bên trong thì sao?",
    },
    {
        "key": "p09", "num": 9, "title": "SMT and Test Applications",
        "points": [("Every feeder reel scanned against the BOM", "Vì vậy hãy quét mọi cuộn feeder"),
                   ("Program version checked before start", "Kiểm tra phiên bản chương trình"),
                   ("Serial bound to model, firmware, pass record", "Ở công đoạn test, gắn mỗi"),
                   ("Network drop must never 'pass'", "Và đảm bảo mất mạng")],
        "example": "Divya's tester can't print a label without a pass record for that serial.",
        "example_cue": "Máy test của Divya không in được",
        "script": "Ở chuyền bo mạch, cài đặt sai có thể tạo ra hàng nghìn sản phẩm lỗi rất nhanh. Vì vậy "
                  "hãy quét mọi cuộn feeder đối chiếu với định mức vật tư. Kiểm tra phiên bản chương trình "
                  "trước khi máy chạy. Ở công đoạn test, gắn mỗi số serial với model, firmware và kết quả "
                  "đạt. Máy test của Divya không in được nhãn nếu thiếu kết quả đó. Và đảm bảo mất mạng "
                  "không bao giờ tạo ra kết quả đạt giả. Bạn đã thử máy của mình như vậy chưa?",
    },
    {
        "key": "p10", "num": 10, "title": "Packing and Dispatch",
        "points": [("Serial scan + carton label match", "Vì vậy hãy quét serial"),
                   ("Accessories counted before closing", "đếm phụ kiện"),
                   ("Weight checks have blind spots", "Kiểm tra cân nặng có ích"),
                   ("Barcodes can be defeated", "mã vạch không tự động")],
        "example": "A wrong adapter weighed the same as the right one — a shaped kit tray caught it.",
        "example_cue": "Divya phát hiện một adapter sai",
        "script": "Một sản phẩm hoàn hảo vẫn có thể thành khiếu nại ở khâu đóng gói. Vì vậy hãy quét "
                  "serial, khớp với nhãn thùng, và đếm phụ kiện trước khi đóng hộp. Kiểm tra cân nặng có "
                  "ích, nhưng có điểm mù. Divya phát hiện một adapter sai nặng y như adapter đúng. Khay "
                  "định hình đã bắt được lỗi đó. Và nhớ rằng, mã vạch không tự động chống được sai lỗi. "
                  "Nhãn trùng và thao tác bỏ qua thủ công có thể vô hiệu hóa nó. Vậy mọi giải pháp đều phải "
                  "đắt tiền sao?",
    },
    {
        "key": "p11", "num": 11, "title": "Low-Cost & Safe",
        "points": [("Simple: pins, guides, switches, trays", "Chốt, thanh dẫn hướng, công tắc hành trình"),
                   ("Never create a pinch point", "Thiết bị không bao giờ được"),
                   ("Quality sensors aren't safety systems", "một cảm biến chất lượng thông thường"),
                   ("Plan cleaning and calibration", "Hãy lên kế hoạch vệ sinh")],
        "example": "Divya's best device cost ₹1,200: two pins that stop the rear panel going on upside down.",
        "example_cue": "Thiết bị tốt nhất của Divya tốn",
        "script": "Không hề. Nhiều Poka Yokes tốt nhất lại rất đơn giản. Chốt, thanh dẫn hướng, công tắc "
                  "hành trình, khay đếm và dưỡng go, no-go. Thiết bị tốt nhất của Divya tốn một nghìn hai "
                  "trăm rupee. Hai cái chốt ngăn lắp ngược tấm mặt sau. Nhưng an toàn là trên hết. Thiết bị "
                  "không bao giờ được tạo ra điểm kẹp tay. Và một cảm biến chất lượng thông thường không "
                  "phải hệ thống an toàn. Hãy lên kế hoạch vệ sinh và hiệu chuẩn nó nữa. Vậy làm sao để duy "
                  "trì lâu dài?",
    },
    {
        "key": "p12", "num": 12, "title": "FMEA, Control Plan & Audits",
        "points": [("FMEA: link to the failure mode", "Trong FMEA"),
                   ("Control plan: method and reaction", "Trong kế hoạch kiểm soát"),
                   ("Standard work: pass signal, who resets", "Trong tiêu chuẩn công việc"),
                   ("Audit with a known bad sample", "Đưa vào một mẫu lỗi đã biết")],
        "example": "Divya feeds every device a known bad sample, every shift.",
        "example_cue": "Divya làm việc đó mỗi ca",
        "script": "Hãy đưa mọi thiết bị vào hệ thống chất lượng. Trong FMEA, liên kết nó với dạng lỗi mà nó "
                  "kiểm soát. Trong kế hoạch kiểm soát, ghi phương pháp và cách xử lý. Trong tiêu chuẩn "
                  "công việc, chỉ rõ thế nào là đạt, và ai được đặt lại thiết bị. Rồi đánh giá nó. Đừng chỉ "
                  "kiểm tra xem thiết bị có ở đó không. Đưa vào một mẫu lỗi đã biết, và xác nhận thiết bị "
                  "loại nó ra. Divya làm việc đó mỗi ca. Đo lợi ích thế nào đây?",
    },
    {
        "key": "p13", "num": 13, "title": "KPIs & Savings",
        "points": [("Defect PPM and escapes down", "PPM lỗi"),
                   ("First pass yield up", "Tỷ lệ đạt ngay lần đầu phải tăng"),
                   ("Watch false rejects", "Và theo dõi loại nhầm")],
        "example": "60,000 units/month, defects cut from 0.8% to 0.2% ≈ ₹65,000 saved a month, minus running "
                   "cost.",
        "example_cue": "Dây chuyền của Divya làm",
        "script": "Hãy đo kết quả, và tình trạng của thiết bị. PPM lỗi và lỗi lọt đến khách hàng phải giảm. "
                  "Tỷ lệ đạt ngay lần đầu phải tăng. Và theo dõi loại nhầm. Cảm biến cứ loại nhầm hàng tốt "
                  "sẽ khiến người ta bỏ qua nó. Dây chuyền của Divya làm sáu mươi nghìn sản phẩm mỗi tháng. "
                  "Giảm lỗi từ gần một phần trăm xuống còn một phần tư mức đó tiết kiệm khoảng sáu mươi lăm "
                  "nghìn rupee mỗi tháng. Rồi trừ đi chi phí vận hành.",
    },
    {
        "key": "p14", "num": 14, "title": "90-Day Roadmap",
        "points": [("Weeks 1–2: top failure modes + baseline", "Trong hai tuần đầu"),
                   ("Weeks 3–4: design options, agree logic", "Trong hai tuần tiếp theo"),
                   ("Month 2: pilot one station", "Trong tháng thứ hai"),
                   ("Month 3: document, train, copy", "Trong tháng cuối")],
        "example": "Test every wrong condition you know during the pilot.",
        "example_cue": "thử mọi điều kiện sai",
        "script": "Đây là kế hoạch chín mươi ngày đơn giản. Trong hai tuần đầu, chọn các dạng lỗi hàng đầu "
                  "từ Pareto và FMEA, rồi lập mức nền. Trong hai tuần tiếp theo, thiết kế phương án và "
                  "thống nhất logic. Trong tháng thứ hai, chạy thử ở một trạm, và thử mọi điều kiện sai bạn "
                  "biết. Trong tháng cuối, cập nhật tài liệu, đào tạo, rồi nhân rộng sang các chuyền khác. "
                  "Ai phụ trách từng phần?",
    },
    {
        "key": "p15", "num": 15, "title": "Release Checklist",
        "points": [("Failure mode clear, with a baseline", "Dạng lỗi đã rõ chưa"),
                   ("Safety and ergonomics reviewed", "Đã xem xét an toàn"),
                   ("Bad samples tested on every model", "Đã thử với mẫu lỗi"),
                   ("Power loss, offline, bypass handled", "Có xử lý được mất điện")],
        "example": "Production owns the station. Engineering designs it. Quality challenge-tests it.",
        "example_cue": "Sản xuất phụ trách trạm",
        "script": "Sản xuất phụ trách trạm. Kỹ thuật thiết kế, còn Chất lượng kiểm chứng. Trước khi đưa "
                  "thiết bị vào dùng, hãy rà danh sách kiểm tra cuối. Dạng lỗi đã rõ chưa, có mức nền chưa? "
                  "Đã xem xét an toàn và công thái học chưa? Đã thử với mẫu lỗi trên mọi model chưa? Có xử "
                  "lý được mất điện, chế độ offline và bỏ qua không? Poka Yoke tốt nhất khiến thao tác đúng "
                  "trở nên tự nhiên, và thao tác sai là không thể.",
    },
]

# The picture beside each page's boxes (same layouts and icons as English, Vietnamese
# labels). Items appear with their box: `with` = box index or "example".
VISUALS = {
    "p01": {"type": "versus", "items": [
        {"label": "A sticker warns", "sub": "'Check orientation'", "icon": "sticker", "with": "example"},
        {"label": "A key prevents", "sub": "Fits only one way", "icon": "key", "with": "example"}]},
    "p02": {"type": "flow", "stop": {"after": 0, "label": "STOP HERE", "with": 3}, "items": [
        {"label": "Error", "sub": "The wrong action", "icon": "hand", "tone": "bad", "with": 1},
        {"label": "Defect", "sub": "The bad product", "icon": "cross", "tone": "bad", "with": 2},
        {"label": "Found at end of line", "sub": "Labor and parts already spent", "icon": "search", "tone": "bad", "with": "example"}]},
    "p03": {"type": "ladder", "items": [
        {"label": "Eliminate", "icon": "pin"}, {"label": "Prevent", "icon": "barcode"},
        {"label": "Detect and stop", "icon": "sensor"}, {"label": "Warn", "icon": "warning"},
        {"label": "Inspect later", "icon": "search"}]},
    "p04": {"type": "icons", "items": [
        {"label": "Positive pass", "icon": "check"}, {"label": "Fail safe", "icon": "power"},
        {"label": "Bypass logged", "icon": "lock"}, {"label": "Test wrong cases", "icon": "test"}]},
    "p05": {"type": "icons", "items": [
        {"label": "Contact", "sub": "Shape, size, position", "icon": "shape"},
        {"label": "Fixed value", "sub": "The right count", "icon": "count"},
        {"label": "Motion step", "sub": "The right order", "icon": "sequence"}]},
    "p06": {"type": "flow", "items": [
        {"label": "Similar recipe names", "icon": "sticker", "tone": "bad", "with": 2},
        {"label": "Model chosen by hand", "icon": "hand", "tone": "bad", "with": 2},
        {"label": "Wrong firmware", "icon": "chip", "tone": "bad", "with": 2},
        {"label": "Fix: link the MES scan", "sub": "to the programmer", "icon": "barcode", "tone": "good", "with": "example"}]},
    "p07": {"type": "steps", "items": [
        {"label": "Define", "with": 0}, {"label": "Observe", "with": 0},
        {"label": "Measure", "with": 0}, {"label": "Find the cause", "with": 0},
        {"label": "Choose an idea", "with": 1}, {"label": "Prototype", "with": 2},
        {"label": "Challenge it", "with": 2}, {"label": "Standardize", "with": 3}]},
    "p08": {"type": "assembly", "label": "Divya's NVR line: the fixture counts every screw",
            "then": {"type": "compare", "before": {"label": "Before", "value": 18}, "after": {"label": "After", "value": 1},
                     "unit": "missing screws per 10,000 units", "note": "about 94% fewer"}},
    "p09": {"type": "flow", "stop": {"after": 2, "label": "NO PASS, NO LABEL", "with": "example"}, "items": [
        {"label": "Reel scanned vs BOM", "icon": "barcode", "with": 0},
        {"label": "Program version checked", "icon": "chip", "with": 1},
        {"label": "Pass record per serial", "icon": "test", "with": 2},
        {"label": "Label prints", "icon": "label", "tone": "good", "with": "example"}]},
    "p10": {"type": "versus", "items": [
        {"label": "Weight check", "sub": "Wrong adapter, same weight", "icon": "scale", "with": "example"},
        {"label": "Shaped kit tray", "sub": "Wrong adapter can't fit", "icon": "tray", "with": "example"}]},
    "p11": {"type": "stat", "value": 1200, "prefix": "₹", "icon": "pin", "label": "Two locating pins",
            "unit": "No more rear panels fitted upside down"},
    "p12": {"type": "flow", "items": [
        {"label": "FMEA", "sub": "The failure mode", "icon": "clipboard"},
        {"label": "Control plan", "sub": "Method and reaction", "icon": "shield"},
        {"label": "Standard work", "sub": "Pass signal, who resets", "icon": "person"},
        {"label": "Audit", "sub": "A known bad sample", "icon": "test", "tone": "good"}]},
    "p13": {"type": "compare", "before": {"label": "Before", "value": 0.8}, "after": {"label": "After", "value": 0.2},
            "suffix": "%", "decimals": 1, "unit": "defect rate, 60,000 units a month", "note": "≈ ₹65,000 saved a month"},
    "p14": {"type": "timeline", "items": [
        {"label": "Failure modes + baseline", "sub": "W1–2", "span": 2, "icon": "search"},
        {"label": "Design options, agree logic", "sub": "W3–4", "span": 2, "icon": "gear"},
        {"label": "Pilot one station", "sub": "Month 2", "span": 4, "icon": "test"},
        {"label": "Document, train, copy", "sub": "Month 3", "span": 4, "icon": "clipboard"}]},
    "p15": {"type": "icons", "items": [
        {"label": "Production", "sub": "Owns the station", "icon": "person", "with": "example"},
        {"label": "Engineering", "sub": "Designs it", "icon": "gear", "with": "example"},
        {"label": "Quality", "sub": "Challenge-tests it", "icon": "shield", "with": "example"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "A fixture won't release until it counts all six screws. Which Poka Yoke method is this?",
        "options": ["Contact method", "Fixed-value method", "Motion-step method"],
        "correct": 1,
        "explanation": "It confirms the correct count, so it's the fixed-value method. Contact checks shape or "
                       "position; motion-step checks sequence.",
        "q_script": "Kiểm tra nhanh nhé. Một đồ gá không nhả cho đến khi đếm đủ sáu con vít. Đó là phương "
                    "pháp Poka Yoke nào? Nghĩ vài giây nhé.",
        "a_script": "Đó là phương pháp giá trị cố định. Nó xác nhận đúng số lượng. Tiếp xúc kiểm tra hình "
                    "dạng, bước thao tác kiểm tra trình tự.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "A new gasket sensor rejects so many good units that operators start bypassing it. What "
                    "should the team do FIRST?",
        "options": ["Remove the sensor", "Discipline the operators",
                    "Control the bypass and fix the false rejects with verified samples",
                    "Add a reminder sign"],
        "correct": 2,
        "explanation": "False rejects invite bypass. Lock down the bypass, then improve positioning, lighting or "
                       "thresholds using known good and bad samples, and track the false-reject rate.",
        "q_script": "Thêm một câu nữa, lần này là tình huống. Một cảm biến gioăng mới loại nhầm quá nhiều "
                    "hàng tốt, khiến người vận hành bắt đầu bỏ qua nó. Nhóm nên làm gì trước tiên? Hãy suy "
                    "nghĩ nhé.",
        "a_script": "Kiểm soát việc bỏ qua, rồi xử lý loại nhầm. Cải thiện cài đặt cảm biến, dùng mẫu tốt và "
                    "mẫu lỗi đã biết. Loại nhầm sẽ khiến người ta bỏ qua thiết bị.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
