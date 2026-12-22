"""value_stream in Vietnamese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Vietnamese neural female voice (vi-VN-HoaiMyNeural).

  bash tools/build_hindi.sh value_stream_vi --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "vs_vi"
NAME = "value_stream_vi"
LANG = "vi"
VOICE = "vi-VN-HoaiMyNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Vietnamese script for the voice. Longest first.
SPOKEN = {
    "Value Stream Mapping": "va-liu xờ-trim mép-pinh",
    "Why-Why": "quai quai",
    "Pareto": "Pa-rê-tô",
    "Kanban": "Can-ban",
    "Kaizen": "Cai-zen",
    "Gemba": "Ghem-ba",
    "TAKT": "tắc",
    "WIP": "vê-kép i pê",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Một đầu thu truyền hình mất mười lăm phút để lắp ráp và kiểm thử. Vậy mà mất gần bốn "
    "ngày mới đến tay khách hàng. Thời gian đó đi đâu? Trong bài này, bạn sẽ học Value Stream "
    "Mapping. Bạn sẽ biết cách vẽ dòng chảy thật của vật liệu và thông tin. Rồi bạn tìm ra "
    "chỗ chờ đợi, và thiết kế trạng thái tương lai tốt hơn. Cùng theo chân Rahul, kỹ sư cải "
    "tiến, khi anh lập bản đồ chuyền đầu thu ở nhà máy."
)
OUTRO_SCRIPT = (
    "Vậy, ba điều cần nhớ. Vẽ dòng chảy thật, cả vật liệu lẫn thông tin. Phần lớn thời gian "
    "dẫn nằm ở chờ đợi, không phải ở công việc. Và thiết kế trạng thái tương lai bạn chứng "
    "minh được, trước khi cắt tồn kho. Việc của bạn tuần này. Đi ngược một họ sản phẩm từ "
    "khâu xuất hàng, và đếm mọi đống hàng bạn đi qua. Bạn đã làm rất tốt khi hoàn thành bài "
    "này. Tiếp theo, bạn sẽ học phân tích Why-Why, để tìm nguyên nhân thật."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What a VSM Shows",
        "points": [("One product family, order to delivery", "cho thấy cả hành trình"),
                   ("Material and the information driving it", "Nó gồm vật liệu"),
                   ("Value-added work, waiting, inventory", "Nó cho thấy việc tạo giá trị"),
                   ("A shared picture of reality", "Đó là bức tranh chung")],
        "example": "Rahul follows a set-top box from incoming boards to dispatch — including planning "
                   "signals and warehouse release.",
        "example_cue": "Rahul theo một đầu thu",
        "script": "Đây là ý chính. Bản đồ chuỗi giá trị cho thấy cả hành trình của một họ sản phẩm, từ đơn "
                  "hàng đến giao hàng. Nó gồm vật liệu, và thông tin điều khiển vật liệu. Nó cho thấy việc "
                  "tạo giá trị, chờ đợi, đống tồn kho và tín hiệu chậm. Đó là bức tranh chung về thực tế, "
                  "không phải lưu đồ trang trí. Rahul theo một đầu thu từ bo mạch nhập vào đến xuất hàng. "
                  "Anh tính cả tín hiệu kế hoạch và lệnh xuất kho, không chỉ chuyền. Vậy với bạn, đâu là "
                  "giá trị?",
    },
    {
        "key": "p02", "num": 2, "title": "Value, Flow & Waste",
        "points": [("Value: what the customer would pay for", "Giá trị là thứ khách hàng"),
                   ("Needed today, but no value", "Có việc không tạo giá trị"),
                   ("Pure waste: waiting, transport, rework", "Rồi có lãng phí thuần túy")],
        "example": "Rahul's box: 15 minutes built and tested vs 2 days waiting for material release.",
        "example_cue": "Đầu thu của Rahul",
        "script": "Giá trị là thứ khách hàng sẵn lòng trả tiền. Nó thay đổi hình dạng, độ khớp hay chức "
                  "năng sản phẩm, đúng ngay lần đầu. Có việc không tạo giá trị nhưng hôm nay vẫn cần, như "
                  "kiểm tra bắt buộc. Rồi có lãng phí thuần túy, như chờ đợi, vận chuyển và làm lại. Đầu "
                  "thu của Rahul mất mười lăm phút để lắp ráp và kiểm thử. Nó mất hai ngày chờ lệnh xuất "
                  "vật liệu. Bạn sẽ xử lý cái nào trước? Vài giây lắp ráp, hay vài ngày chờ đợi?",
    },
    {
        "key": "p03", "num": 3, "title": "Product Families & Scope",
        "points": [("Don't map everything at once", "Đừng lập bản đồ mọi thứ"),
                   ("Family: same steps and equipment", "Họ sản phẩm là"),
                   ("Products × processes grid", "Hãy lập một bảng đơn giản"),
                   ("Group products that share a route", "Rồi gom các sản phẩm")],
        "example": "Phones and audio devices share packing but test very differently — so they get separate "
                   "maps.",
        "example_cue": "Rahul thấy điện thoại",
        "script": "Đừng lập bản đồ mọi thứ cùng lúc. Họ sản phẩm là nhóm sản phẩm đi qua gần như cùng các "
                  "bước và thiết bị. Trộn sản phẩm không liên quan sẽ che giấu biến động, và số trung bình "
                  "bắt đầu nói dối. Hãy lập một bảng đơn giản, sản phẩm theo cột dọc, quy trình theo hàng "
                  "ngang. Rồi gom các sản phẩm cùng lộ trình. Rahul thấy điện thoại và thiết bị âm thanh "
                  "chung khâu đóng gói, nhưng kiểm thử rất khác. Nên chúng có bản đồ riêng. Bạn sẽ chọn họ "
                  "nào trước?",
    },
    {
        "key": "p04", "num": 4, "title": "Symbols & Conventions",
        "points": [("Factory icons: customer and supplier", "Biểu tượng nhà máy chỉ"),
                   ("Process boxes + data boxes", "Hộp quy trình chỉ"),
                   ("Triangles: inventory waiting", "Tam giác chỉ"),
                   ("Material vs information arrows", "Mũi tên đậm mang")],
        "example": "Kaizen bursts mark ideas; a timeline splits processing from waiting. Always add a "
                   "legend.",
        "example_cue": "Ngôi sao Kaizen đánh dấu",
        "script": "Bản đồ chuỗi giá trị dùng một ngôn ngữ hình ảnh đơn giản. Biểu tượng nhà máy chỉ khách "
                  "hàng và nhà cung cấp. Hộp quy trình chỉ các công đoạn, bên dưới có hộp dữ liệu ghi thời "
                  "gian chu kỳ, chuyển đổi, thời gian chạy và tỷ lệ đạt. Tam giác chỉ tồn kho đang chờ. Mũi "
                  "tên đậm mang vật liệu, mũi tên mảnh mang thông tin. Ngôi sao Kaizen đánh dấu ý tưởng cải "
                  "tiến. Dòng thời gian bên dưới tách gia công khỏi chờ đợi. Ký hiệu mỗi công ty mỗi khác, "
                  "nên luôn thêm chú thích. Sẵn sàng thu thập dữ liệu thật chưa?",
    },
    {
        "key": "p05", "num": 5, "title": "Gemba Walk & Data",
        "points": [("Start at the gemba", "Lập bản đồ bắt đầu tại Gemba"),
                   ("Walk from dispatch back to supplier", "Đi ngược từ khâu xuất hàng"),
                   ("Time real cycles yourself", "Tự bấm giờ chu kỳ thật"),
                   ("Count WIP at every buffer", "Đếm WIP")],
        "example": "Rahul's system showed one number for test WIP, his physical count another. He reconciled "
                   "them before any math.",
        "example_cue": "Hệ thống của Rahul",
        "script": "Lập bản đồ bắt đầu tại Gemba, nơi công việc thật sự diễn ra. Đi ngược từ khâu xuất hàng "
                  "về phía nhà cung cấp. Bạn sẽ thấy hàng chờ thật, và vật liệu được kéo hay bị đẩy. Tự bấm "
                  "giờ chu kỳ thật, nhiều lần, thay vì tin thời gian chuẩn. Đếm WIP ở mọi vùng đệm. Hệ "
                  "thống của Rahul ghi một con số WIP ở khâu kiểm thử. Đếm thực tế lại ra số khác. Anh đối "
                  "chiếu trước khi tính toán gì. Tiếp theo, khách hàng cần bạn chạy nhanh đến mức nào?",
    },
    {
        "key": "p06", "num": 6, "title": "Customer Demand & TAKT",
        "points": [("TAKT: the pace your customer needs", "TAKT đặt ra nhịp"),
                   ("Net time ÷ good units, same period", "Chia thời gian khả dụng ròng"),
                   ("Compare every station against it", "Giờ so sánh mọi trạm")],
        "example": "1,200 good boxes in one shift → TAKT 21 seconds, about 170 an hour. A 24-second station "
                   "can't keep up alone.",
        "example_cue": "Chuyền của Rahul chạy",
        "script": "TAKT đặt ra nhịp khách hàng cần. Chia thời gian khả dụng ròng cho số sản phẩm đạt được "
                  "yêu cầu, trong cùng một khoảng. Thời gian ròng trừ đi giờ nghỉ và dừng máy theo kế "
                  "hoạch. Chuyền của Rahul chạy một ca, và cần một nghìn hai trăm đầu thu đạt mỗi ngày. Vậy "
                  "TAKT là hai mươi mốt giây một chiếc, hay khoảng một trăm bảy mươi chiếc mỗi giờ. Giờ so "
                  "sánh mọi trạm với nó. Một trạm chạy hai mươi bốn giây. Với bạn, điều đó nghĩa là gì? Nó "
                  "không theo kịp, trừ khi có trạm thứ hai chạy song song.",
    },
    {
        "key": "p07", "num": 7, "title": "The Current-State Map",
        "points": [("Demand on the right, work upstream", "Đặt nhu cầu khách hàng"),
                   ("Data under each box", "Thêm dữ liệu"),
                   ("Draw the information flow", "Rồi vẽ dòng thông tin"),
                   ("Check it with your operators", "Cuối cùng, hỏi người vận hành")],
        "example": "Planning released weekly batches; test could only handle a daily rate — boxes piled up "
                   "in between.",
        "example_cue": "Bản đồ của Rahul",
        "script": "Giờ hãy vẽ trạng thái hiện tại. Đặt nhu cầu khách hàng bên phải, rồi đi ngược lên qua "
                  "từng quy trình và vùng đệm. Thêm dữ liệu dưới mỗi hộp. Rồi vẽ dòng thông tin. Dự báo, "
                  "lịch hằng ngày, lệnh sản xuất và tín hiệu Kanban. Bản đồ của Rahul lộ ra một chỗ lệch. "
                  "Kế hoạch giao lô hằng tuần cho lắp ráp, nhưng kiểm thử chỉ theo được nhịp hằng ngày. Nên "
                  "đầu thu bán thành phẩm dồn đống ở giữa. Cuối cùng, hỏi người vận hành. Các mũi tên có "
                  "khớp một ngày bình thường không?",
    },
    {
        "key": "p08", "num": 8, "title": "Lead Time & Inventory",
        "points": [("Timeline: working vs waiting", "Dòng thời gian tách"),
                   ("Waiting = buffer ÷ daily demand", "Để ước tính thời gian chờ"),
                   ("Value-added ratio: a signal, not proof", "Phần nhỏ xíu đó")],
        "example": "Three buffers at 1,200 a day = 3.5 days of waiting vs 15 minutes of processing.",
        "example_cue": "Rahul có ba vùng đệm",
        "script": "Dòng thời gian tách thời gian làm việc khỏi thời gian chờ. Để ước tính thời gian chờ, "
                  "chia tồn kho ở mỗi vùng đệm cho nhu cầu hằng ngày. Rahul có ba vùng đệm, nhu cầu một "
                  "nghìn hai trăm mỗi ngày. Cộng lại, chúng chứa ba ngày rưỡi chờ đợi. Gia công thực tế chỉ "
                  "cộng lại mười lăm phút. Bạn thấy khoảng cách chưa? Phần nhỏ xíu đó là tỷ lệ tạo giá trị. "
                  "Hãy coi đó là tín hiệu, không phải bằng chứng mọi chờ đợi đều xóa được. Vậy sao tồn kho "
                  "lại nằm đó?",
    },
    {
        "key": "p09", "num": 9, "title": "Constraints & Causes",
        "points": [("A map shows where, not why", "Bản đồ cho bạn biết"),
                   ("Long queues, expediting, rework loops", "Tìm hàng chờ dài"),
                   ("Dig deeper: Pareto, five whys, fishbone", "Rồi đào sâu")],
        "example": "2,000 boxes waiting at test: too few testers, downtime, firmware or batch releases? "
                   "Check before buying.",
        "example_cue": "Rahul thấy hai nghìn",
        "script": "Bản đồ cho bạn biết nhìn ở đâu, không phải vì sao. Tìm hàng chờ dài, giục hàng thường "
                  "xuyên và vòng làm lại. Rồi đào sâu bằng biểu đồ Pareto, năm câu hỏi tại sao, hoặc xương "
                  "cá. Rahul thấy hai nghìn đầu thu chờ ở khâu kiểm thử. Do thiếu máy kiểm thử? Do dừng "
                  "máy? Do phần mềm nhúng chưa ổn định? Hay do xuất lô lớn? Mỗi nguyên nhân cần cách sửa "
                  "khác. Nên anh kiểm tra dữ liệu trước khi ai mua máy kiểm thử mới. Bạn sẽ kiểm tra gì "
                  "trước?",
    },
    {
        "key": "p10", "num": 10, "title": "Future State: Flow & Pull",
        "points": [("Continuous flow at or below TAKT", "Dùng dòng chảy liên tục"),
                   ("Capped first-in, first-out lanes", "dùng làn vào trước ra trước"),
                   ("Supermarket with pull signals", "dùng siêu thị"),
                   ("One pacemaker process", "Rồi chọn một khâu điều nhịp")],
        "example": "Rahul's design: assembly and packing share a capped lane; boards are pulled from a "
                   "supermarket.",
        "example_cue": "Trong thiết kế của Rahul",
        "script": "Giờ hãy thiết kế trạng thái tương lai. Nó phải tốt hơn, và cũng thực tế. Dùng dòng chảy "
                  "liên tục ở chỗ các bước chạy bằng hoặc dưới TAKT. Chỗ không được, dùng làn vào trước ra "
                  "trước có giới hạn cứng. Chỗ dòng chảy không nối được, dùng siêu thị với tín hiệu kéo. "
                  "Rồi chọn một khâu điều nhịp, quy trình duy nhất bạn lên lịch. Trong thiết kế của Rahul, "
                  "lắp ráp và đóng gói chung một làn có giới hạn. Bo mạch được kéo từ siêu thị. Chuyền của "
                  "bạn có thể chảy ở đâu?",
    },
    {
        "key": "p11", "num": 11, "title": "Pitch, Kanban & Refill",
        "points": [("Pitch = TAKT × pack quantity", "Nhịp kiện là"),
                   ("Kanban size: lead time and demand", "Cỡ Kanban phụ thuộc"),
                   ("Prove replenishment before cutting stock", "Chứng minh bổ sung chạy tốt")],
        "example": "Packs of 20 → a 7-minute pitch. A kit lasts 6 minutes but a refill takes 12: more kits, "
                   "or a faster refill.",
        "example_cue": "Mỗi kiện của Rahul",
        "script": "San bằng giúp tín hiệu kéo dễ đoán. Nhịp kiện là nhịp để chuyển một kiện chuẩn. Nó bằng "
                  "TAKT nhân số lượng mỗi kiện. Mỗi kiện của Rahul chứa hai mươi đầu thu, nên nhịp kiện là "
                  "bảy phút. Cỡ Kanban phụ thuộc thời gian bổ sung và nhu cầu. Một bộ linh kiện dùng sáu "
                  "phút, nhưng bổ sung mất mười hai phút. Nên anh cần thêm bộ, hoặc bổ sung nhanh hơn. Đây "
                  "là quy tắc cho bạn. Chứng minh bổ sung chạy tốt trước khi cắt tồn kho. Sẵn sàng xem cả "
                  "tình huống chưa?",
    },
    {
        "key": "p12", "num": 12, "title": "Worked Case Study",
        "points": [("1,200 boxes a day; 4,200 waiting", "Nhu cầu là một nghìn hai trăm"),
                   ("3.5 days of queue time", "Đó là ba ngày rưỡi"),
                   ("Future state: buffers halved", "Trạng thái tương lai giảm một nửa"),
                   ("Validate capacity, material, quality first", "Năng lực kiểm thử")],
        "example": "Queue time falls to under two days — a 50% cut. But he doesn't flip the switch yet.",
        "example_cue": "Thời gian chờ giảm",
        "script": "Tình huống của Rahul, với số liệu đào tạo. Nhu cầu là một nghìn hai trăm đầu thu mỗi "
                  "ngày. Hôm nay, bốn nghìn hai trăm sản phẩm chờ ở ba vùng đệm. Đó là ba ngày rưỡi thời "
                  "gian chờ. Trạng thái tương lai giảm một nửa mỗi vùng đệm, còn hai nghìn một trăm. Thời "
                  "gian chờ giảm xuống dưới hai ngày. Tức là giảm năm mươi phần trăm. Nhưng anh chưa đổi "
                  "ngay. Năng lực kiểm thử, giao vật liệu và kiểm soát chất lượng có chịu được vùng đệm nhỏ "
                  "hơn không? Bạn sẽ kiểm tra thế nào?",
    },
    {
        "key": "p13", "num": 13, "title": "KPIs & Real Benefits",
        "points": [("Measure the whole flow", "Đo cả dòng chảy"),
                   ("Lead time, WIP, delivery, FPY", "Theo dõi thời gian dẫn, WIP"),
                   ("Baseline, then verify for weeks", "Đặt mức nền"),
                   ("Watch for stock that just moved", "Coi chừng tồn kho")],
        "example": "Lower WIP frees about ₹31 lakh of inventory — cash released once, not profit every year.",
        "example_cue": "WIP thấp hơn của Rahul",
        "script": "Đo cả dòng chảy, không chỉ tốc độ trạm. Theo dõi thời gian dẫn, WIP, giao hàng đúng hạn "
                  "và tỷ lệ đạt lần đầu. Đặt mức nền, rồi xác minh qua vài tuần tiêu biểu. Coi chừng tồn "
                  "kho chỉ chuyển sang chỗ khác. Đây là một cái bẫy tiền. WIP thấp hơn của Rahul giải phóng "
                  "khoảng ba mươi mốt lakh rupee tồn kho. Đó là tiền mặt giải phóng một lần. Không phải lợi "
                  "nhuận ba mươi mốt lakh mỗi năm. Phòng tài chính của bạn có nhận ra khác biệt không? Hãy "
                  "báo cáo trung thực.",
    },
    {
        "key": "p14", "num": 14, "title": "Governance & 90 Days",
        "points": [("Every function has a role", "Cải tiến chuỗi giá trị cần"),
                   ("Days 1–30: pick family, map current", "Trong ba mươi ngày đầu"),
                   ("Days 31–60: design future, pilot pull", "Ba mươi ngày tiếp"),
                   ("Days 61–90: stabilize, audit, scale", "Ba mươi ngày cuối")],
        "example": "Rahul fixed the test bottleneck before cutting its buffer — otherwise the line starves.",
        "example_cue": "Rahul sửa nút thắt",
        "script": "Cải tiến chuỗi giá trị cần mọi bộ phận. Kế hoạch lo logic lịch. Sản xuất lo dòng chảy, "
                  "Chất lượng lo kiểm soát, Vật tư lo bổ sung. Ban quản lý gỡ bỏ rào cản. Trong ba mươi "
                  "ngày đầu, chọn họ sản phẩm và vẽ trạng thái hiện tại. Ba mươi ngày tiếp, thiết kế trạng "
                  "thái tương lai và thử nghiệm thay đổi kéo. Ba mươi ngày cuối, ổn định, đánh giá và nhân "
                  "rộng. Rahul sửa nút thắt ở khâu kiểm thử trước khi cắt vùng đệm. Nếu không, chuyền sẽ "
                  "đói hàng. Thử nghiệm đầu tiên của bạn là gì?",
    },
    {
        "key": "p15", "num": 15, "title": "Do's, Don'ts & Template",
        "points": [("Update when demand or routing changes", "Cập nhật khi"),
                   ("Map real flow, involve operators", "Vậy hãy vẽ dòng chảy thật"),
                   ("Cycle time ≠ lead time", "đừng nhầm thời gian chu kỳ"),
                   ("Check capacity before removing buffers", "đừng bỏ vùng đệm")],
        "example": "A map with only process boxes isn't a value stream map. It's just a flowchart.",
        "example_cue": "Bản đồ chỉ có hộp quy trình",
        "script": "Bản đồ tốt là công cụ quyết định sống. Cập nhật khi nhu cầu, lộ trình hoặc ràng buộc lớn "
                  "thay đổi. Vậy hãy vẽ dòng chảy thật, đơn vị nhất quán, và mời người vận hành tham gia. "
                  "Hãy thể hiện đường làm lại và tín hiệu kế hoạch. Nhưng đừng nhầm thời gian chu kỳ với "
                  "thời gian dẫn. Đừng gọi tiền giải phóng một lần là khoản tiết kiệm hằng năm. Và đừng bỏ "
                  "vùng đệm trước khi kiểm tra năng lực và bổ sung. Bản đồ chỉ có hộp quy trình thì không "
                  "phải bản đồ chuỗi giá trị. Đó chỉ là lưu đồ.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "One product family", "icon": "box"}, {"label": "Material + information", "icon": "sequence"},
        {"label": "Work vs waiting", "icon": "clock"}, {"label": "A shared picture", "icon": "person"}]},
    "p02": {"type": "versus", "items": [
        {"label": "2 days waiting", "sub": "for material release", "icon": "clock", "with": "example"},
        {"label": "15 minutes of real work", "sub": "built and tested", "icon": "wrench", "with": "example"}]},
    "p03": {"type": "matrix", "prefix": "check", "cols": ["Assembly", "Phone test", "Audio test", "Packing"],
            "note": "Same packing, different test: separate maps", "items": [
        {"label": "Phones", "cells": [3, 3, None, 3], "with": 2},
        {"label": "Audio", "cells": [3, None, 3, 3], "with": 3}]},
    "p04": {"type": "icons", "items": [
        {"label": "Customer, supplier", "icon": "box"}, {"label": "Process + data boxes", "icon": "clipboard"},
        {"label": "Triangles: inventory", "icon": "stack"}, {"label": "Material vs information", "icon": "sequence"}]},
    "p05": {"type": "flow", "items": [
        {"label": "Go to the gemba", "icon": "walk"},
        {"label": "Walk back from dispatch", "icon": "sequence"},
        {"label": "Time real cycles", "icon": "clock"},
        {"label": "Count every buffer", "sub": "Reconcile with the system", "icon": "count", "tone": "good"}]},
    "p06": {"type": "icons", "items": [
        {"label": "TAKT", "sub": "The customer's pace", "icon": "clock", "with": 0},
        {"label": "Net time ÷ good units", "icon": "count", "with": 1},
        {"label": "Compare every station", "icon": "scale", "with": 2}],
        "then": {"type": "bars", "label": "TAKT", "value": 21, "suffix": " s", "note": "can't keep up alone",
                 "unit": "1,200 good boxes a shift ≈ 170 an hour", "with": "example", "items": [
            {"label": "One station", "value": 24, "tone": "bad", "with": "example"}]}},
    "p07": {"type": "flow", "items": [
        {"label": "Planning: weekly batches", "icon": "calendar", "with": "example"},
        {"label": "Boxes pile up", "sub": "Semi-finished, waiting", "icon": "stack", "tone": "bad", "with": "example"},
        {"label": "Test: a daily rate", "icon": "test", "with": "example"}]},
    "p08": {"type": "icons", "items": [
        {"label": "Working vs waiting", "icon": "clock", "with": 0},
        {"label": "Buffer ÷ daily demand", "icon": "count", "with": 1},
        {"label": "Value-added ratio", "sub": "A signal, not proof", "icon": "search", "with": 2}],
        "then": {"type": "stat", "value": 3.5, "decimals": 1, "suffix": " days", "icon": "clock", "label": "of waiting",
                 "unit": "vs just 15 minutes of processing", "with": "example"}},
    "p09": {"type": "flow", "items": [
        {"label": "A map shows where, not why", "icon": "search", "with": 0},
        {"label": "Queues, expediting, rework", "icon": "stack", "with": 1},
        {"label": "Pareto, five whys, fishbone", "icon": "gear", "with": 2}],
        "then": {"type": "icons", "with": "example", "items": [
            {"label": "Too few testers?", "icon": "test", "with": "example"},
            {"label": "Downtime?", "icon": "clock", "with": "example"},
            {"label": "Firmware?", "icon": "chip", "with": "example"},
            {"label": "Batch releases?", "icon": "stack", "with": "example"}]}},
    "p10": {"type": "flow", "items": [
        {"label": "Boards pulled from a supermarket", "icon": "tray"},
        {"label": "Assembly", "icon": "wrench"},
        {"label": "A capped FIFO lane", "icon": "sequence"},
        {"label": "Packing: the pacemaker", "icon": "box", "tone": "good"}]},
    "p11": {"type": "icons", "items": [
        {"label": "Pitch = TAKT × pack", "icon": "count", "with": 0},
        {"label": "Kanban size", "icon": "label", "with": 1},
        {"label": "Prove the refill", "icon": "check", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Packs of 20: a 7-minute pitch", "icon": "box", "with": "example"},
            {"label": "A kit lasts 6 min; a refill takes 12", "icon": "clock", "tone": "bad", "with": "example"},
            {"label": "More kits, or a faster refill", "icon": "check", "tone": "good", "with": "example"}]}},
    "p12": {"type": "stat", "value": 3.5, "decimals": 1, "suffix": " days", "icon": "clock", "label": "of queue time today",
            "unit": "4,200 units waiting ÷ 1,200 a day", "with": 1,
            "then": {"type": "compare", "before": {"label": "Today", "value": 4200}, "after": {"label": "Future state", "value": 2100},
                     "unit": "units waiting across three buffers", "note": "Queue time cut by half (planned)", "with": 2}},
    "p13": {"type": "icons", "items": [
        {"label": "The whole flow", "icon": "sequence"}, {"label": "Lead time, WIP, delivery, FPY", "icon": "chartUp"},
        {"label": "Baseline, then weeks", "icon": "calendar"}, {"label": "Stock that just moved", "icon": "stack", "tone": "bad"}],
        "then": {"type": "stat", "value": 31, "prefix": "₹", "suffix": " lakh", "icon": "box", "label": "of inventory freed",
                 "unit": "Cash released once: not profit every year", "with": "example"}},
    "p14": {"type": "timeline", "items": [
        {"label": "Pick the family, map current", "sub": "Days 1–30", "icon": "search", "with": 1},
        {"label": "Design future, pilot pull", "sub": "31–60", "icon": "sequence", "with": 2},
        {"label": "Stabilize, audit, scale", "sub": "61–90", "icon": "chartUp", "with": 3}]},
    "p15": {"type": "icons", "items": [
        {"label": "Update when things change", "icon": "sequence", "tone": "good"},
        {"label": "Real flow, with operators", "icon": "person", "tone": "good"},
        {"label": "Cycle ≠ lead time", "icon": "cross", "tone": "bad"},
        {"label": "Capacity before cutting buffers", "icon": "warning", "tone": "bad"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "A buffer holds 2,400 units and demand is 1,200 a day. How many days of inventory is "
                    "that?",
        "options": ["Half a day", "2 days", "1,200 days"],
        "correct": 1,
        "explanation": "Inventory days = units waiting ÷ daily demand = 2,400 ÷ 1,200 = 2 days.",
        "q_script": "Kiểm tra nhanh. Một vùng đệm chứa hai nghìn bốn trăm sản phẩm, nhu cầu là một nghìn hai "
                    "trăm mỗi ngày. Đó là bao nhiêu ngày tồn kho? Hãy nghĩ vài giây.",
        "a_script": "Hai ngày. Chia số sản phẩm đang chờ cho nhu cầu hằng ngày. Vùng đệm chứa đúng hai ngày "
                    "sản lượng.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "Rahul finds 2,000 boxes waiting at test. What should the team do FIRST?",
        "options": ["Buy another tester right away", "Confirm the cause: capacity, downtime, firmware or batch release",
                    "Cut the buffer in half to force flow"],
        "correct": 1,
        "explanation": "A map shows where to look, not why. Confirm the mechanism first; buying a tester or "
                       "cutting the buffer blindly may fix nothing, or starve the line.",
        "q_script": "Thêm một câu, lần này là tình huống. Rahul thấy hai nghìn đầu thu chờ ở khâu kiểm thử. "
                    "Nhóm nên làm gì trước? Hãy suy nghĩ.",
        "a_script": "Xác nhận nguyên nhân trước. Có thể do năng lực, dừng máy, phần mềm nhúng, hoặc xuất lô "
                    "lớn. Mua máy kiểm thử hay cắt vùng đệm mù quáng có thể chẳng sửa được gì, hoặc làm "
                    "chuyền đói hàng.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
