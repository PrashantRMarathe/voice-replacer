"""muda_mura_muri in Vietnamese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Vietnamese neural female voice (vi-VN-HoaiMyNeural).

  bash tools/build_hindi.sh muda_mura_muri_vi --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "mm_vi"
NAME = "muda_mura_muri_vi"
LANG = "vi"
VOICE = "vi-VN-HoaiMyNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Vietnamese script for the voice. Longest first.
SPOKEN = {
    "Next Inspection": "nếch in-xpéc-sần",
    "Poka Yoke": "Pô-ca Dô-kê",
    "TIMWOODS": "tim-gút",
    "Heijunka": "Hây-dzun-ca",
    "Gemba": "Ghem-ba",
    "CCTV": "xê xê tê vê",
    "SMED": "ét-mét",
    "TAKT": "tắc",
    "Muda": "Mu-đa",
    "Mura": "Mu-ra",
    "Muri": "Mu-ri",
    "TPM": "tê pê em-mờ",
    "WIP": "vê-kép i pê",
    "3M": "ba em-mờ",
    "5S": "năm ét",
    "M": "em-mờ",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Sáu giờ. Còn một tiếng nữa là hết ca, mà chuyền của Sanjay chậm bốn mươi camera. Ai cũng "
    "vội. Lỗi dồn lại ở khâu kiểm tra. Ngày mai, lại y như vậy. Nghe quen không? Trong bài "
    "này, bạn sẽ học 3M của Lean: Muda, Mura và Muri. Bạn sẽ thấy lãng phí, không đều và quá "
    "tải nuôi nhau ra sao. Cùng theo chân Sanjay, giám sát chuyền camera CCTV, khi anh phá vỡ "
    "vòng lặp đó."
)
OUTRO_SCRIPT = (
    "Vậy, ba điều cần nhớ. Muda là lãng phí, Mura là không đều, và Muri là quá tải. Chúng "
    "nuôi nhau, nên hãy cải tiến cùng lúc. Và mục tiêu là dòng chảy ổn định, không phải người "
    "làm nhanh hơn. Đây là việc của bạn tuần này. Theo một sản phẩm qua chuyền của bạn, và "
    "gắn nhãn một ví dụ cho mỗi chữ M. Làm tốt lắm khi hoàn thành bài này. Tiếp theo, bạn sẽ "
    "học Next Inspection, bảo vệ công đoạn sau bạn."
)

# One story thread: Sanjay's CCTV camera assembly line. Big work-order releases,
# WIP waves before test, walking for parts, end-of-shift rush and overtime.
# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "Meet the 3M",
        "points": [("Muda: waste — no value for the customer", "Muda là lãng phí"),
                   ("Mura: unevenness — load swings up and down", "Mura là không đều"),
                   ("Muri: overburden — beyond safe capacity", "Muri là quá tải")],
        "example": "Sanjay's line, in one hour: operators wait for kits (Muda), output swings (Mura), then "
                   "everyone rushes (Muri).",
        "example_cue": "Trên chuyền của Sanjay",
        "script": "Đây là ý chính. Lean tìm ba kẻ thù của dòng chảy tốt. Muda là lãng phí, việc không tạo "
                  "giá trị cho khách hàng. Mura là không đều, tải lúc lên lúc xuống. Muri là quá tải, đòi "
                  "người hay máy làm quá sức an toàn. Trên chuyền của Sanjay, bạn thấy cả ba trong một giờ. "
                  "Công nhân chờ bộ linh kiện, sản lượng dao động, rồi ai cũng vội. Vậy bạn nên xử lý cái "
                  "nào trước?",
    },
    {
        "key": "p02", "num": 2, "title": "How the 3M Connect",
        "points": [("You can't fix them one at a time", "Bạn không thể sửa"),
                   ("Mura creates Muri, Muri creates Muda", "Mura thường sinh ra Muri"),
                   ("Chase only the waste and it comes back", "Nếu chỉ đuổi theo")],
        "example": "Monday's huge batch (Mura) → operators and tester rushed (Muri) → defects, rework, "
                   "overtime (Muda).",
        "example_cue": "Người lập kế hoạch của Sanjay",
        "script": "Điều bất ngờ là đây. Bạn không thể sửa từng cái một. Mura thường sinh ra Muri, và Muri "
                  "sinh ra Muda. Người lập kế hoạch của Sanjay tung ra một lô rất lớn sáng thứ Hai. Đó là "
                  "Mura. Để đuổi kịp, công nhân làm vội, máy kiểm tra không nghỉ. Đó là Muri. Rồi đến lỗi, "
                  "làm lại và tăng ca. Đó là Muda. Nếu chỉ đuổi theo lãng phí, nó sẽ quay lại ngay. Vậy hãy "
                  "xem kỹ từng cái, bắt đầu với lãng phí.",
    },
    {
        "key": "p03", "num": 3, "title": "Muda: The Value Test",
        "points": [("Does it change the product the customer needs?", "Bước này có thay đổi"),
                   ("Is it done right the first time?", "Có làm đúng ngay lần đầu"),
                   ("Would the customer pay for it?", "Khách hàng có vui lòng"),
                   ("If not — challenge it", "Nếu không, hãy đặt câu hỏi")],
        "example": "Fitting the lens adds value. Walking to fetch labels, waiting for a kit and testing "
                   "twice do not.",
        "example_cue": "Trên chuyền của Sanjay, lắp ống kính",
        "script": "Làm sao nhận ra lãng phí? Dùng một phép thử giá trị đơn giản. Bước này có thay đổi sản "
                  "phẩm theo cách khách hàng cần không? Có làm đúng ngay lần đầu không? Khách hàng có vui "
                  "lòng trả tiền cho nó không? Nếu không, hãy đặt câu hỏi. Trên chuyền của Sanjay, lắp ống "
                  "kính tạo giá trị. Đi lấy nhãn thì không. Chờ bộ linh kiện, hay kiểm tra camera hai lần "
                  "cũng không. Nhưng bạn có bỏ được mọi bước không qua phép thử không?",
    },
    {
        "key": "p04", "num": 4, "title": "Necessary vs Pure Waste",
        "points": [("Type 1: needed today — simplify it", "Có bước không tạo giá trị"),
                   ("Type 2: pure waste — remove it", "Loại hai là lãng phí thuần túy"),
                   ("Never call a person waste", "Đừng bao giờ gọi một người là lãng phí")],
        "example": "Type 1: a required safety check. Type 2: typing the same serial into two systems.",
        "example_cue": "Một bước kiểm tra an toàn bắt buộc",
        "script": "Không hẳn. Có bước không tạo giá trị, nhưng hôm nay vẫn cần. Một bước kiểm tra an toàn "
                  "bắt buộc là ví dụ. Đó là lãng phí loại một. Hãy đơn giản hóa, hoặc thiết kế lại để bỏ "
                  "nó. Loại hai là lãng phí thuần túy, như gõ một số sê-ri vào hai hệ thống. Hãy bỏ nó. Và "
                  "đây là quy tắc phải giữ. Đừng bao giờ gọi một người là lãng phí. Lãng phí nằm trong quy "
                  "trình. Việc của bạn là làm việc dễ hơn, an toàn hơn. Vậy lãng phí trông ra sao?",
    },
    {
        "key": "p05", "num": 5, "title": "The 8 Wastes: TIMWOODS",
        "points": [("Transport · Inventory · Motion · Waiting", "Vận chuyển, tồn kho"),
                   ("Overproduction · Over-processing", "Sản xuất thừa và gia công thừa"),
                   ("Defects · unused Skills", "Lỗi, và kỹ năng không được dùng"),
                   ("Waste walk: follow one product", "Sanjay đi một vòng tìm lãng phí")],
        "example": "Sanjay's waste walk: 3 kit waits in 2 hours, long walks for labels, a wall of WIP before "
                   "test.",
        "example_cue": "Ba lần chờ linh kiện",
        "script": "Hãy nhớ tám lãng phí bằng một từ, TIMWOODS. Vận chuyển, tồn kho, thao tác và chờ đợi. "
                  "Sản xuất thừa và gia công thừa. Lỗi, và kỹ năng không được dùng. Sanjay đi một vòng tìm "
                  "lãng phí. Anh theo một camera từ khâu soạn linh kiện đến đóng gói, và ghi lại những gì "
                  "thấy. Ba lần chờ linh kiện trong hai giờ. Đi xa để lấy nhãn. Và một bức tường WIP trước "
                  "khâu kiểm tra. Trên chuyền của bạn, bạn sẽ thấy loại nào trước?",
    },
    {
        "key": "p06", "num": 6, "title": "Mura: Unevenness",
        "points": [("Big batches, then nothing", "Lô lớn ập đến"),
                   ("Vật tư về lúc có lúc không", "Vật tư về"),
                   ("Same job, different methods", "Hai công nhân làm"),
                   ("Averages hide the peaks and valleys", "Con số trung bình trông ổn")],
        "example": "Sanjay's hourly board: 60, then 105, then 70. The average looks fine; the line doesn't.",
        "example_cue": "Hãy nhìn bảng theo giờ của Sanjay",
        "script": "Giờ đến Mura. Đó là sự không đều về nhu cầu, khối lượng hay dòng chảy. Lô lớn ập đến, "
                  "rồi không có gì. Vật tư về lúc có lúc không. Hai công nhân làm cùng việc theo hai cách. "
                  "Hãy nhìn bảng theo giờ của Sanjay. Sáu mươi, rồi một trăm lẻ năm, rồi bảy mươi. Con số "
                  "trung bình trông ổn. Nhưng chuyền của bạn không sống bằng trung bình. Nó sống trong "
                  "những đỉnh và đáy đó. Và đỉnh đè áp lực lên ai đó. Bạn nghĩ ai phải trả giá?",
    },
    {
        "key": "p07", "num": 7, "title": "Muri: Overburden",
        "points": [("People: lifting, reaches, alarms, too little training", "Với con người, đó là mang vác nặng"),
                   ("Machines: past rated load, skipped maintenance", "Với máy móc, đó là chạy"),
                   ("Leads to fatigue, errors, breakdowns", "Muri dẫn đến mệt mỏi")],
        "example": "An operator reaches above shoulder height 120 times an hour; the tester runs through "
                   "every break.",
        "example_cue": "Một nữ công nhân của Sanjay",
        "script": "Con người và máy móc trả giá. Đó là Muri, quá tải. Với con người, đó là mang vác nặng, "
                  "với tay sai tư thế, quá nhiều báo động, hoặc đào tạo quá ít. Với máy móc, đó là chạy quá "
                  "tải định mức, và bỏ bảo trì để đạt sản lượng. Một nữ công nhân của Sanjay với tay quá "
                  "vai một trăm hai mươi lần mỗi giờ. Và máy kiểm tra chạy xuyên mọi giờ nghỉ. Muri dẫn đến "
                  "mệt mỏi, sai sót và hỏng hóc. Vậy ba thứ kết hợp ra sao?",
    },
    {
        "key": "p08", "num": 8, "title": "When All Three Collide",
        "points": [("4 hours of demand in one release", "Nhu cầu của bốn giờ"),
                   ("Stations built ahead — WIP piled up", "Các trạm đầu làm trước"),
                   ("Test became the bottleneck", "Khâu kiểm tra thành điểm nghẽn"),
                   ("Overtime, rushing, defects, rework", "Giám sát thêm người")],
        "example": "Looked like 'low test capacity'. Really: uneven release (Mura) + rushing (Muri) + rework "
                   "(Muda).",
        "example_cue": "Trông như vấn đề năng lực kiểm tra",
        "script": "Đây là chuyện xảy ra hôm thứ Hai. Nhu cầu của bốn giờ đến trong một lần tung lệnh. Các "
                  "trạm đầu làm trước, và WIP chất đống. Khâu kiểm tra thành điểm nghẽn. Giám sát thêm "
                  "người và tăng ca. Công nhân làm vội, lỗi tăng, và làm lại càng dồn thêm lên khâu kiểm "
                  "tra. Trông như vấn đề năng lực kiểm tra. Nhưng bạn thấy cả ba chữ M trong câu chuyện đó. "
                  "Vậy làm sao tìm chúng trên chuyền của bạn?",
    },
    {
        "key": "p09", "num": 9, "title": "Finding 3M at the Gemba",
        "points": [("Watch before you change anything", "quan sát trước khi thay đổi"),
                   ("Record times, waits, walks, WIP, rework", "Ghi thời gian chu kỳ"),
                   ("Ask operators what's hard", "Rồi hỏi công nhân"),
                   ("Check the data before choosing a fix", "Rồi kiểm tra dữ liệu")],
        "example": "Sanjay tagged each finding Muda, Mura or Muri. A 20-minute kit wait got two tags: waste "
                   "and unevenness.",
        "example_cue": "Sanjay gắn nhãn mỗi phát hiện",
        "script": "Hãy đến Gemba, và quan sát trước khi thay đổi gì. Chọn một họ sản phẩm, và theo nó. Ghi "
                  "thời gian chu kỳ, chờ đợi, đi lại, WIP và làm lại. Rồi hỏi công nhân điều gì làm việc "
                  "khó, không đều hay mất an toàn. Họ thường biết. Sanjay gắn nhãn mỗi phát hiện là Muda, "
                  "Mura hay Muri. Có cái được hai nhãn. Chờ linh kiện hai mươi phút vừa là lãng phí vừa là "
                  "không đều. Rồi kiểm tra dữ liệu trước khi chọn cách sửa.",
    },
    {
        "key": "p10", "num": 10, "title": "Tools to Remove Muda",
        "points": [("5S: less searching and walking", "5S giảm"),
                   ("Standard work: the best, safest method", "Công việc chuẩn đặt ra"),
                   ("Poka Yoke: stop errors at the source", "Poka Yoke chặn lỗi"),
                   ("SMED and TPM: changeovers, reliability", "SMED giảm thời gian chuyển đổi"),
                   ("Root cause analysis: no repeat defects", "Phân tích nguyên nhân gốc chặn"),
                   ("Don't automate a waste", "Đừng tự động hóa lãng phí")],
        "example": "Labels and screws moved to racks at each station: walking dropped from 40 m to 8 m.",
        "example_cue": "Sanjay dời nhãn",
        "script": "Hãy bắt đầu loại bỏ lãng phí. 5S giảm tìm kiếm và đi lại. Công việc chuẩn đặt ra cách "
                  "tốt nhất, an toàn nhất. Poka Yoke chặn lỗi ngay tại nguồn. SMED giảm thời gian chuyển "
                  "đổi, và TPM giữ máy chạy ổn định. Phân tích nguyên nhân gốc chặn lỗi lặp lại. Sanjay dời "
                  "nhãn và ốc vít lên kệ ở từng trạm. Đi lại giảm từ bốn mươi mét xuống tám. Nhưng có một "
                  "lưu ý. Đừng tự động hóa lãng phí. Bạn chỉ làm nó nhanh hơn.",
    },
    {
        "key": "p11", "num": 11, "title": "Tools to Level Mura",
        "points": [("Heijunka: level volume and mix", "Heijunka cân bằng"),
                   ("TAKT links your pace to demand", "TAKT time gắn nhịp"),
                   ("Release every pitch, not in waves", "tung việc theo từng nhịp"),
                   ("Pull and first-in, first-out lanes", "Tín hiệu kéo")],
        "example": "TAKT = 27,000 s ÷ 450 cameras = one camera every 60 seconds.",
        "example_cue": "Ca của Sanjay có",
        "script": "Tiếp theo, làm dòng chảy đều. Heijunka cân bằng cả sản lượng lẫn chủng loại. TAKT time "
                  "gắn nhịp của bạn với nhu cầu khách hàng. Ca của Sanjay có hai mươi bảy nghìn giây làm "
                  "việc. Khách hàng cần bốn trăm năm mươi camera. Tức là một camera mỗi sáu mươi giây. Nên "
                  "giờ anh tung việc theo từng nhịp, không theo đợt. Tín hiệu kéo và làn vào trước ra trước "
                  "giữ nó ổn định. TAKT là nhịp điệu, không phải roi vọt. Vậy làm sao bảo vệ người của bạn?",
    },
    {
        "key": "p12", "num": 12, "title": "Tools to Relieve Muri",
        "points": [("Balance each station to TAKT", "Cân bằng mỗi trạm"),
                   ("Reaches and lifts in a safe zone", "Giữ tầm với"),
                   ("Fixtures where hands hold parts", "Thêm đồ gá"),
                   ("Respect machine limits and maintenance", "Tôn trọng giới hạn của máy")],
        "example": "A fixture now holds the camera during screwing; the high bin moved down into easy reach.",
        "example_cue": "Sanjay thêm đồ gá",
        "script": "Thiết kế công việc vừa với người và máy. Cân bằng mỗi trạm theo TAKT, dùng thời gian chu "
                  "kỳ thực. Giữ tầm với và mang vác trong vùng an toàn. Thêm đồ gá ở nơi tay đang phải giữ "
                  "chi tiết. Tôn trọng giới hạn của máy, và đừng bỏ bảo trì để giữ sản lượng. Sanjay thêm "
                  "đồ gá giữ camera khi bắt vít. Thùng trên cao được hạ xuống tầm dễ với. Đừng bao giờ lên "
                  "kế hoạch dùng hết một trăm phần trăm. Vậy làm sao ghép tất cả lại?",
    },
    {
        "key": "p13", "num": 13, "title": "An 8-Step 3M Method",
        "points": [("Define, then observe at the gemba", "Xác định vấn đề"),
                   ("Classify into the three Ms", "Xếp những gì bạn thấy"),
                   ("Measure a baseline, find root causes", "Đo mức ban đầu"),
                   ("Test small changes with PDCA", "Thử thay đổi nhỏ"),
                   ("Standardize, keep auditing", "Khi thay đổi hiệu quả")],
        "example": "Sanjay's baseline: hourly output swinging widely, 2.5 hours of overtime a day.",
        "example_cue": "Mức ban đầu của Sanjay rất rõ",
        "script": "Dùng một phương pháp tám bước đơn giản. Xác định vấn đề, rồi quan sát tại Gemba. Xếp "
                  "những gì bạn thấy vào ba chữ M. Đo mức ban đầu, rồi tìm nguyên nhân gốc. Thử thay đổi "
                  "nhỏ với Lập kế hoạch, Thực hiện, Kiểm tra, Hành động. Khi thay đổi hiệu quả, biến nó "
                  "thành chuẩn mới, và tiếp tục đánh giá. Mức ban đầu của Sanjay rất rõ. Sản lượng mỗi giờ "
                  "dao động mạnh, và tăng ca hai tiếng rưỡi mỗi ngày. Giờ hãy xem kết quả của anh.",
    },
    {
        "key": "p14", "num": 14, "title": "Case Study: CCTV Line",
        "points": [("Smaller, steady releases + first-in, first-out lane", "Tung lệnh nhỏ hơn, đều hơn"),
                   ("Parts and labels at the point of use", "Linh kiện và nhãn"),
                   ("Release matched to test capacity", "Việc được tung ra khớp"),
                   ("Hourly board, problems raised early", "Và một bảng theo giờ")],
        "example": "After 6 weeks: hourly swing almost gone, overtime close to zero, first pass yield up to "
                   "98%.",
        "example_cue": "Sau sáu tuần",
        "script": "Đây là những gì Sanjay đã đổi. Tung lệnh nhỏ hơn, đều hơn, với một làn vào trước ra "
                  "trước trước khâu kiểm tra. Linh kiện và nhãn đặt tại nơi dùng. Việc được tung ra khớp "
                  "với năng lực kiểm tra. Và một bảng theo giờ, để vấn đề được nêu sớm, không phải lúc sáu "
                  "giờ. Sau sáu tuần, dao động theo giờ gần như biến mất. Tăng ca giảm gần về không. Tỷ lệ "
                  "đạt ngay lần đầu lên chín mươi tám phần trăm. Để ý là anh không bắt ai làm nhanh hơn. "
                  "Vậy làm sao chứng minh nó bền vững?",
    },
    {
        "key": "p15", "num": 15, "title": "KPIs & Sustaining",
        "points": [("Flow: lead time, WIP", "Với dòng chảy"),
                   ("Mura: hourly output range", "Với Mura"),
                   ("Quality: FPY, rework", "Với chất lượng"),
                   ("Muri: overtime, ergonomic risk", "Với Muri")],
        "example": "Units per hour up, but quality down and overtime up? You've only moved the loss.",
        "example_cue": "Nếu sản phẩm mỗi giờ",
        "script": "Đo cả ba chữ M, không chỉ sản lượng. Với dòng chảy, theo dõi thời gian sản xuất và WIP. "
                  "Với Mura, theo dõi biên độ sản lượng mỗi giờ, không chỉ trung bình. Với chất lượng, theo "
                  "dõi tỷ lệ đạt ngay lần đầu và làm lại. Với Muri, để ý tăng ca và rủi ro tư thế. Đừng chỉ "
                  "đuổi một con số. Nếu sản phẩm mỗi giờ tăng, nhưng chất lượng giảm và tăng ca tăng, bạn "
                  "chỉ dời chỗ tổn thất. Hãy xem lại tại Gemba, mỗi tuần.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Muda", "sub": "Waste: waiting for kits", "icon": "trash", "tone": "bad"},
        {"label": "Mura", "sub": "Unevenness: output swings", "icon": "wave", "tone": "bad"},
        {"label": "Muri", "sub": "Overburden: everyone rushes", "icon": "weight", "tone": "bad"}]},
    "p02": {"type": "flow", "items": [
        {"label": "Mura", "sub": "A huge Monday batch", "icon": "wave", "tone": "bad", "with": 1},
        {"label": "Muri", "sub": "Rushing; the tester never rests", "icon": "weight", "tone": "bad", "with": "example"},
        {"label": "Muda", "sub": "Defects, rework, overtime", "icon": "trash", "tone": "bad", "with": "example"}]},
    "p03": {"type": "versus", "items": [
        {"label": "Walking for labels", "sub": "No value (nor waiting, testing twice)", "icon": "walk", "with": "example"},
        {"label": "Fitting the lens", "sub": "Adds value", "icon": "camera", "with": "example"}]},
    "p04": {"type": "icons", "items": [
        {"label": "Type 1: simplify", "sub": "A required safety check", "icon": "shield"},
        {"label": "Type 2: remove", "sub": "One serial typed twice", "icon": "cross", "tone": "bad"},
        {"label": "People are never waste", "sub": "Waste lives in the process", "icon": "person", "tone": "good"}]},
    "p05": {"type": "steps", "items": [
        {"label": "Transport", "sub": "T", "with": 0}, {"label": "Inventory", "sub": "I", "with": 0},
        {"label": "Motion", "sub": "M", "with": 0}, {"label": "Waiting", "sub": "W", "with": 0},
        {"label": "Overproduction", "sub": "O", "with": 1}, {"label": "Over-processing", "sub": "O", "with": 1},
        {"label": "Defects", "sub": "D", "with": 2}, {"label": "Unused skills", "sub": "S", "with": 2}]},
    "p06": {"type": "bars", "label": "Average", "note": "looks fine, hides the swings", "unit": "Sanjay's hourly board: cameras per hour", "items": [
        {"label": "Hour 1", "value": 60, "with": "example"},
        {"label": "Hour 2", "value": 105, "tone": "bad", "with": "example"},
        {"label": "Hour 3", "value": 70, "with": "example"}]},
    "p07": {"type": "icons", "items": [
        {"label": "People", "sub": "Lifting, reaches, alarms", "icon": "person", "tone": "bad", "with": 0},
        {"label": "Machines", "sub": "Past rated load", "icon": "gear", "tone": "bad", "with": 1}],
        "then": {"type": "stat", "value": 120, "icon": "hand", "label": "reaches above shoulder height",
                 "unit": "every hour, for one operator", "with": "example"}},
    "p08": {"type": "flow", "items": [
        {"label": "4 hours of demand at once", "icon": "wave", "tone": "bad"},
        {"label": "WIP piles up", "icon": "stack", "tone": "bad"},
        {"label": "Test becomes the bottleneck", "icon": "test", "tone": "bad"},
        {"label": "Overtime, rushing, rework", "icon": "clock", "tone": "bad"}]},
    "p09": {"type": "icons", "items": [
        {"label": "Watch first", "icon": "search"}, {"label": "Record it", "icon": "clipboard"},
        {"label": "Ask operators", "icon": "person"}, {"label": "Check the data", "icon": "chartUp"}]},
    "p10": {"type": "icons", "items": [
        {"label": "5S", "icon": "tray", "with": 0}, {"label": "Standard work", "icon": "clipboard", "with": 1},
        {"label": "Poka Yoke", "icon": "key", "with": 2}, {"label": "SMED + TPM", "icon": "wrench", "with": 3},
        {"label": "Root cause", "icon": "search", "with": 4}],
        "then": {"type": "compare", "before": {"label": "Before", "value": 40}, "after": {"label": "After", "value": 8},
                 "suffix": " m", "unit": "walking per camera", "note": "80% less walking", "with": "example"}},
    "p11": {"type": "icons", "items": [
        {"label": "Heijunka", "sub": "Level volume and mix", "icon": "sequence", "with": 0},
        {"label": "TAKT", "sub": "Pace set by demand", "icon": "clock", "with": 1}],
        "then": {"type": "stat", "value": 60, "suffix": " s", "icon": "camera", "label": "one camera every 60 seconds",
                 "unit": "27,000 s of work time ÷ 450 cameras", "with": "example"}},
    "p12": {"type": "icons", "items": [
        {"label": "Balance to TAKT", "icon": "scale"}, {"label": "Safe reach zone", "icon": "person"},
        {"label": "Fixtures and jigs", "icon": "wrench"}, {"label": "Machine limits", "icon": "gear"}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Hands hold the camera", "sub": "High bin above the shoulder", "icon": "hand"},
            {"label": "A fixture holds it", "sub": "Bin moved into easy reach", "icon": "wrench"}]}},
    "p13": {"type": "steps", "items": [
        {"label": "Define", "with": 0}, {"label": "Observe", "with": 0}, {"label": "Classify 3M", "with": 1},
        {"label": "Measure", "with": 2}, {"label": "Find causes", "with": 2}, {"label": "Test (PDCA)", "with": 3},
        {"label": "Standardize", "with": 4}, {"label": "Audit", "with": 4}]},
    "p14": {"type": "flow", "items": [
        {"label": "Small, steady releases", "icon": "sequence", "tone": "good"},
        {"label": "Parts at point of use", "icon": "tray", "tone": "good"},
        {"label": "Release = test capacity", "icon": "test", "tone": "good"},
        {"label": "Hourly board", "icon": "chartUp", "tone": "good"}],
        "then": {"type": "stat", "value": 98, "suffix": "%", "icon": "check", "label": "first pass yield after 6 weeks",
                 "unit": "Overtime close to zero. Nobody worked faster.", "with": "example"}},
    "p15": {"type": "icons", "items": [
        {"label": "Flow", "sub": "Lead time, WIP", "icon": "clock"},
        {"label": "Mura", "sub": "Hourly range", "icon": "wave"},
        {"label": "Quality", "sub": "FPY, rework", "icon": "check"},
        {"label": "Muri", "sub": "Overtime, ergonomics", "icon": "weight"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p07",
        "question": "Hourly output on a line reads 60, 105, 70, 110. Which M does this show most clearly?",
        "options": ["Muda — waste", "Mura — unevenness", "Muri — overburden"],
        "correct": 1,
        "explanation": "Output swinging hour to hour is Mura: unevenness in load and flow. Left alone, it "
                       "usually creates Muri (rushing) and then Muda (defects, overtime).",
        "q_script": "Kiểm tra nhanh. Sản lượng mỗi giờ của một chuyền cứ dao động, từ sáu mươi đến một trăm "
                    "mười. Chữ M nào thể hiện rõ nhất? Hãy nghĩ vài giây.",
        "a_script": "Đó là Mura, không đều. Tải dao động từ giờ này sang giờ khác. Nếu để yên, nó thường gây "
                    "làm vội, rồi lãng phí.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "A supervisor hits the daily plan by adding two hours of overtime every day. What should "
                    "the team do FIRST?",
        "options": ["Ask operators to work faster", "Add more overtime to build a buffer",
                    "Observe the flow and find the Mura and Muri behind the shortfall",
                    "Buy another tester"],
        "correct": 2,
        "explanation": "Overtime hides the problem. Go to the gemba and find the unevenness and overburden "
                       "causing the loss, then level and rebalance. Speed-ups, buffers or new machines just move "
                       "the loss.",
        "q_script": "Thêm một câu, lần này là tình huống. Một giám sát đạt kế hoạch mỗi ngày nhờ tăng ca thêm "
                    "hai tiếng. Nhóm nên làm gì trước? Hãy nghĩ xem.",
        "a_script": "Hãy đi quan sát dòng chảy trước. Tìm sự không đều và quá tải đằng sau phần thiếu hụt, "
                    "rồi san đều và cân bằng lại. Tăng ca chỉ che giấu vấn đề.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
