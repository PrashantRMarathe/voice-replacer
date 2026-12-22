"""kaizen in Vietnamese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Vietnamese neural female voice (vi-VN-HoaiMyNeural).

  bash tools/build_hindi.sh kaizen_vi --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "kz_vi"
NAME = "kaizen_vi"
LANG = "vi"
VOICE = "vi-VN-HoaiMyNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Vietnamese script for the voice. Longest first.
SPOKEN = {
    "Low Cost Automation": "lâu cốt o-tô-mây-sần",
    "Kaizen": "Cai-zen",
    "Gemba": "Ghem-ba",
    "Check": "chéc",
    "Plan": "pờ-len",
    "PDCA": "pê đê xê a",
    "SDCA": "ét đê xê a",
    "ECRS": "e xê e-rờ ét",
    "TAKT": "tắc",
    "SOP": "ét ô pê",
    "Act": "ác",
    "Do": "đu",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Trên chuyền của Suresh, mỗi màn hình bị lật hai lần. Úp xuống, rồi lại ngửa lên. Không "
    "ai hỏi tại sao. Xưa nay vẫn làm vậy. Nghe quen không? Trong bài này, bạn sẽ học Kaizen, "
    "cải tiến liên tục. Bạn sẽ thấy những thay đổi nhỏ, đã thử, do chính người làm việc thực "
    "hiện, cộng lại thành kết quả lớn. Cùng theo chân Suresh, trưởng chuyền lắp ráp màn hình."
)
OUTRO_SCRIPT = (
    "Vậy, ba điều cần nhớ. Kaizen là thói quen hằng ngày, không phải sự kiện một lần. Thử "
    "nhỏ, đo trung thực, và kiểm tra không gì xấu đi. Và chuẩn hóa mọi thành quả, để nó thành "
    "điểm khởi đầu cho lần sau. Việc của bạn tuần này. Hỏi một công nhân điều gì làm việc họ "
    "khó, và thử một cách sửa nhỏ. Làm tốt lắm. Tiếp theo, bạn sẽ học Low Cost Automation."
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Kaizen Means",
        "points": [("Change for the better", "thay đổi để tốt hơn"),
                   ("Many small, disciplined changes", "nhiều thay đổi nhỏ"),
                   ("Made by the people closest to the work", "do người gần công việc nhất làm")],
        "example": "Suresh's line: two flips of every monitor, every unit, every shift.",
        "example_cue": "Trên chuyền của Suresh",
        "script": "Kaizen là từ tiếng Nhật, nghĩa là thay đổi để tốt hơn. Trong nhà máy, đó là cải tiến "
                  "liên tục qua nhiều thay đổi nhỏ. Chúng do người gần công việc nhất làm, mỗi ngày. Không "
                  "phải một dự án lớn mỗi năm. Trên chuyền của Suresh, mỗi màn hình bị lật hai lần, mọi ca. "
                  "Đó là hàng nghìn lần nâng nặng mỗi tuần. Vậy điều gì làm nên một Kaizen?",
    },
    {
        "key": "p02", "num": 2, "title": "What Makes It Kaizen",
        "points": [("Continuous and people-driven", "Nó liên tục"),
                   ("Starts at the gemba", "Nó bắt đầu tại Gemba"),
                   ("Low cost first, backed by data", "Nó thử ý tưởng chi phí thấp"),
                   ("Ends in a new standard", "Và nó kết thúc")],
        "example": "Each improved standard is the baseline for the next Kaizen.",
        "example_cue": "Rồi vòng lặp",
        "script": "Vài điều làm nó khác biệt. Nó liên tục, và do mọi người dẫn dắt, không chỉ kỹ sư. Nó bắt "
                  "đầu tại Gemba, với điều bạn thật sự thấy. Nó thử ý tưởng chi phí thấp trước, và kiểm tra "
                  "kết quả bằng dữ liệu. Và nó kết thúc bằng tiêu chuẩn mới, cách tốt nhất bạn biết hôm "
                  "nay. Rồi vòng lặp bắt đầu lại, từ mức nền mới. Cần tư duy gì?",
    },
    {
        "key": "p03", "num": 3, "title": "The Kaizen Mindset",
        "points": [("Every process can improve", "Mọi quy trình đều cải tiến được"),
                   ("Problems are for learning, not blame", "Vấn đề là cơ hội"),
                   ("Creativity before capital", "sáng tạo trước khi dùng vốn")],
        "example": "“We've always flipped it” is exactly the sentence Kaizen questions.",
        "example_cue": "Câu xưa nay vẫn làm vậy",
        "script": "Mọi thứ bắt đầu từ một niềm tin. Mọi quy trình đều cải tiến được, kể cả quy trình tốt. "
                  "Vấn đề là cơ hội học hỏi, không phải lý do đổ lỗi. Hãy đến xem trước khi quyết định. Và "
                  "dùng sáng tạo trước khi dùng vốn. Một vạch băng keo thường hơn máy mới. Câu xưa nay vẫn "
                  "làm vậy chính là điều Kaizen chất vấn. Lần cuối bạn nghe nó trên chuyền là khi nào?",
    },
    {
        "key": "p04", "num": 4, "title": "Types of Kaizen",
        "points": [("Daily Kaizen: minutes to days", "Daily Kaizen"),
                   ("Point Kaizen: one specific loss", "Point Kaizen nhắm"),
                   ("Kaizen event: three to five days", "A Kaizen event"),
                   ("System Kaizen: end-to-end flow", "System Kaizen")],
        "example": "The double flip: a point Kaizen, owned by Suresh's own team.",
        "example_cue": "Việc lật kép",
        "script": "Kaizen có nhiều cỡ. Daily Kaizen nhỏ và tại chỗ, như dời dụng cụ lại gần. Point Kaizen "
                  "nhắm một tổn thất cụ thể, trong vài giờ hay vài ngày. A Kaizen event gom nhóm liên phòng "
                  "ban trong ba đến năm ngày. System Kaizen sửa dòng chảy giữa các phòng ban, qua nhiều "
                  "tuần. Việc lật kép là một Point Kaizen, do chính nhóm Suresh làm. Cỡ nào hợp nỗi đau lớn "
                  "nhất của bạn?",
    },
    {
        "key": "p05", "num": 5, "title": "Kaizen Runs on PDCA",
        "points": [("Plan: observe, define, find the cause", "Plan là"),
                   ("Do: a small, safe trial", "Do là"),
                   ("Check: compare with the baseline", "Check là"),
                   ("Act: standardize, or learn and repeat", "Act là")],
        "example": "SDCA holds the standard. PDCA improves it.",
        "example_cue": "Song sinh của nó",
        "script": "Mọi Kaizen đều theo PDCA. Plan là quan sát, xác định khoảng cách và tìm nguyên nhân. Do "
                  "là thử nhỏ, an toàn. Check là so kết quả với mức nền và mục tiêu. Act là chuẩn hóa, hoặc "
                  "rút bài học rồi thử lại. Song sinh của nó là SDCA, giữ tiêu chuẩn ổn định. Nhóm giỏi "
                  "chuyển qua lại giữa hai vòng. Không có PDCA, ý tưởng chỉ là thay đổi chưa thử. Bắt đầu "
                  "từ đâu?",
    },
    {
        "key": "p06", "num": 6, "title": "See It at the Gemba",
        "points": [("Watch the work as it really is", "Xem công việc"),
                   ("Count walking, reaching, flipping", "Đếm việc đi lại"),
                   ("Ask what makes the job hard", "Hỏi công nhân")],
        "example": "Flip face down to fit the stand, flip face up to test. Two lifts of a 6 kg monitor.",
        "example_cue": "Nhóm Suresh thấy ngay",
        "script": "Tất nhiên là tại Gemba. Xem công việc như nó thật sự diễn ra, không như SOP ghi. Đếm "
                  "việc đi lại, với tay, tìm kiếm và nâng. Hỏi công nhân điều gì làm việc của họ khó. Nhóm "
                  "Suresh thấy ngay. Mỗi màn hình bị úp xuống để lắp chân đế, rồi ngửa lên để kiểm tra. Hai "
                  "lần nâng màn hình sáu ký, mỗi lần. Bạn sẽ ghi lại gì?",
    },
    {
        "key": "p07", "num": 7, "title": "Define the Problem",
        "points": [("Symptom, then the facts", "Bắt đầu từ triệu chứng"),
                   ("Measure the loss", "Đo tổn thất"),
                   ("A target with a deadline", "Đặt mục tiêu")],
        "example": "Cycle 38 s vs 35 s TAKT. 2 flips per unit. 15 panel scratches per 1,000.",
        "example_cue": "Sự thật của Suresh",
        "script": "Bắt đầu từ triệu chứng. Chuyền trượt mục tiêu theo giờ. Rồi thu thập sự thật. Đo tổn "
                  "thất, và tách sự thật khỏi ý kiến. Sự thật của Suresh rất rõ. Cycle time là ba mươi tám "
                  "giây, so với TAKT ba mươi lăm. Mỗi lần lật có thể gây xước, và mười lăm trên một nghìn "
                  "tấm bị xước. Đặt mục tiêu có hạn chót, và chưa nói giải pháp. Bạn sẽ nhắm gì?",
    },
    {
        "key": "p08", "num": 8, "title": "Generate Ideas",
        "points": [("Ask the operators first", "Hỏi công nhân trước"),
                   ("Use ECRS", "Dùng ECRS"),
                   ("Look at other lines", "Nhìn sang chuyền khác")],
        "example": "Leela, an operator: “Why not fit the stand while the monitor's still in its tray?”",
        "example_cue": "Leela, công nhân",
        "script": "Giờ hãy nghĩ ra ý tưởng, thật nhiều. Hỏi công nhân trước. Điều gì làm việc này khó? Điều "
                  "gì bỏ được một bước? Dùng ECRS: loại bỏ, kết hợp, sắp xếp lại, đơn giản hóa. Nhìn sang "
                  "chuyền khác, cả ngành khác. Leela, công nhân ca đêm, có ý hay nhất. Sao không lắp chân "
                  "đế khi màn hình còn úp trong khay? Sao chưa ai hỏi cô?",
    },
    {
        "key": "p09", "num": 9, "title": "Choose the Idea",
        "points": [("Safety and quality are gates", "An toàn và chất lượng"),
                   ("Score impact, ease, cost, speed", "Rồi chấm"),
                   ("It must fix a verified cause", "Ý tưởng phải")],
        "example": "Leela's idea: high on impact, ease and cost. It won.",
        "example_cue": "Ý của Leela",
        "script": "Chọn bằng một bảng điểm đơn giản. An toàn và chất lượng là cửa chặn. Không qua, ý tưởng "
                  "bị loại, dù điểm bao nhiêu. Rồi chấm tác động, độ dễ, chi phí và tốc độ, theo trọng số "
                  "đã thống nhất. Ý tưởng phải xử lý nguyên nhân đã xác minh. Đủ đơn giản để ai cũng làm "
                  "theo. Ý của Leela điểm cao về tác động, độ dễ và chi phí. Thắng dễ dàng. Thử thế nào?",
    },
    {
        "key": "p10", "num": 10, "title": "Trial It Small",
        "points": [("A hypothesis and a scope", "Viết giả thuyết"),
                   ("Same measures as the baseline", "Đo đúng cách"),
                   ("Watch the people, not just the numbers", "Quan sát công nhân")],
        "example": "One station, one shift: re-sequenced steps and a foam pad in the tray. Cost: almost "
                   "nothing.",
        "example_cue": "Suresh thử",
        "script": "Trước hết, nhỏ và an toàn. Viết giả thuyết. Nếu lắp chân đế trong khay, cả hai lần lật "
                  "biến mất. Đặt phạm vi, một trạm và một ca. Đo đúng cách đã đo mức nền. Quan sát công "
                  "nhân, không chỉ con số. Suresh thử trên một trạm, trong một ca. Dùng trình tự mới và "
                  "miếng đệm mút trong khay. Gần như không tốn gì. Kết quả ra sao?",
    },
    {
        "key": "p11", "num": 11, "title": "Check the Results",
        "points": [("Cycle time: 38 s down to 33 s", "Cycle time giảm"),
                   ("Flips per unit: 2 down to 0", "Cả hai lần lật"),
                   ("Scratches: 15 down to 3 per 1,000", "Vết xước giảm"),
                   ("Nothing else got worse", "không có gì xấu đi")],
        "example": "Balanced rule: the target improves, and safety, quality and delivery don't suffer.",
        "example_cue": "Đó là quy tắc cân bằng",
        "script": "Cycle time giảm còn ba mươi ba giây, nay trong TAKT. Cả hai lần lật biến mất. Vết xước "
                  "giảm từ mười lăm xuống ba trên một nghìn. Nhóm kiểm tra không có gì xấu đi. Kết quả kiểm "
                  "tra, an toàn và trạm sau đều ổn. Công nhân nói lưng đỡ hẳn trước giờ trưa. Đó là quy tắc "
                  "cân bằng. Cải thiện một chỉ số mà làm hại chỉ số khác thì không phải Kaizen. Làm sao "
                  "biết nó bền?",
    },
    {
        "key": "p12", "num": 12, "title": "Measure Honestly",
        "points": [("Same definitions, before and after", "Dùng cùng định nghĩa"),
                   ("Count good output, not gross", "Đếm sản lượng đạt"),
                   ("Check again at 30, 60, 90 days", "kiểm tra lại")],
        "example": "Day 30: still 33 s. Day 90: still 33 s, and 3 scratches per 1,000.",
        "example_cue": "Suresh kiểm tra",
        "script": "Đo trung thực. Dùng cùng định nghĩa trước và sau. Đếm sản lượng đạt, không phải tổng sản "
                  "lượng. Cho thấy thay đổi thật, không chỉ phần trăm. Kiểm tra xem có gì khác, như cơ cấu "
                  "model dễ hơn, gây ra không. Rồi kiểm tra lại ở ngày ba mươi, sáu mươi và chín mươi. "
                  "Suresh kiểm tra ngày ba mươi, rồi ngày chín mươi. Vẫn ba mươi ba giây. Điều gì giữ nó "
                  "lại?",
    },
    {
        "key": "p13", "num": 13, "title": "Standardize the Gain",
        "points": [("Update the SOP and standard work", "Cập nhật SOP"),
                   ("Train everyone, remove the old way", "Đào tạo mọi công nhân"),
                   ("Name an owner and audit it", "Chỉ định người phụ trách")],
        "example": "The old flip instructions were removed from every station the same week.",
        "example_cue": "Suresh gỡ",
        "script": "Kaizen chưa xong cho đến khi thành tiêu chuẩn. Cập nhật SOP và công việc chuẩn. Đào tạo "
                  "mọi công nhân, và xác nhận họ hiểu. Bỏ cách cũ, để không ai quay lại. Chỉ định người phụ "
                  "trách, và đánh giá. Suresh gỡ hướng dẫn lật cũ khỏi mọi trạm, ngay tuần đó. Cách mới "
                  "thành mức nền. Và mức nền là nơi Kaizen tiếp theo bắt đầu. Làm sao giữ ý tưởng liên tục?",
    },
    {
        "key": "p14", "num": 14, "title": "Make It a Habit",
        "points": [("A visible idea board", "Bảng ý tưởng dễ thấy"),
                   ("Quick replies to every idea", "Trả lời mọi ý tưởng"),
                   ("Recognize the people", "Ghi nhận")],
        "example": "Suresh's team: 40 ideas in 3 months, 27 tested, 19 standardized.",
        "example_cue": "Trong ba tháng",
        "script": "Biến Kaizen thành thói quen hằng ngày. Bảng ý tưởng dễ thấy giúp mọi người thấy ý của "
                  "mình có giá trị. Trả lời mọi ý tưởng trong một tuần, kể cả khi câu trả lời là không. Ghi "
                  "nhận con người, không chỉ khoản tiết kiệm. Và xem lại các ý tưởng mỗi tuần. Trong ba "
                  "tháng, nhóm Suresh ghi bốn mươi ý tưởng. Thử hai mươi bảy, chuẩn hóa mười chín. Chuyền "
                  "của bạn thì sao?",
    },
    {
        "key": "p15", "num": 15, "title": "Start Tomorrow",
        "points": [("Pick one recurring pain", "Chọn một nỗi đau lặp lại"),
                   ("Watch ten cycles, talk to the team", "Xem mười chu kỳ"),
                   ("Test the smallest safe fix", "thử cách sửa nhỏ nhất")],
        "example": "Kaizen = small improvements × disciplined repetition × ownership.",
        "example_cue": "Cải tiến nhỏ",
        "script": "Đây là cách bắt đầu ngày mai. Chọn một nỗi đau lặp lại trên chuyền. Xem mười chu kỳ, và "
                  "đo tổn thất. Nói chuyện với người làm việc, và đặt một mục tiêu đo được. Rồi thử cách "
                  "sửa nhỏ nhất, an toàn. Nếu hiệu quả, chuẩn hóa nó. Cải tiến nhỏ, lặp lại có kỷ luật, bởi "
                  "người làm chủ chúng. Vậy là chuyền bình thường thành chuyền xuất sắc. Bạn sẽ hỏi ai "
                  "trước?",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Change for the better", "icon": "chartUp", "with": 0},
        {"label": "Small steps", "icon": "sequence", "with": 1},
        {"label": "By the team", "icon": "person", "tone": "good", "with": 2}],
        "then": {"type": "stat", "value": 2, "icon": "weight", "label": "flips of every monitor",
                 "unit": "every unit, every shift", "with": "example"}},
    "p02": {"type": "icons", "items": [
        {"label": "Continuous", "icon": "sequence", "with": 0},
        {"label": "Gemba-based", "icon": "walk", "with": 1},
        {"label": "Low cost, data", "icon": "scale", "with": 2},
        {"label": "New standard", "icon": "clipboard", "tone": "good", "with": 3}]},
    "p03": {"type": "versus", "items": [
        {"label": "“We've always done it”", "sub": "Accept the loss", "icon": "cross", "tone": "bad", "with": "example"},
        {"label": "“Every process can improve”", "sub": "Kaizen", "icon": "check", "tone": "good", "with": 0}]},
    "p04": {"type": "ladder", "top": "BIGGEST", "bottom": "SMALLEST", "items": [
        {"label": "System Kaizen", "sub": "Weeks", "icon": "stack", "with": 3},
        {"label": "Kaizen event", "sub": "3–5 days", "icon": "calendar", "with": 2},
        {"label": "Point Kaizen", "sub": "Hours to days", "icon": "pin", "with": 1},
        {"label": "Daily Kaizen", "sub": "Minutes", "icon": "hand", "with": 0}]},
    "p05": {"type": "flow", "items": [
        {"label": "Plan", "icon": "clipboard", "with": 0},
        {"label": "Do", "icon": "wrench", "with": 1},
        {"label": "Check", "icon": "search", "with": 2},
        {"label": "Act", "icon": "check", "tone": "good", "with": 3}]},
    "p06": {"type": "flow", "items": [
        {"label": "Face down: fit stand", "icon": "weight", "tone": "bad", "with": "example"},
        {"label": "Face up: test", "icon": "weight", "tone": "bad", "with": "example"},
        {"label": "Two 6 kg lifts", "icon": "warning", "tone": "bad", "with": "example"}]},
    "p07": {"type": "bars", "label": "TAKT", "value": 35, "suffix": " s", "with": "example", "items": [
        {"label": "Cycle time", "value": 38, "tone": "bad", "with": "example"}]},
    "p08": {"type": "icons", "items": [
        {"label": "Ask operators", "icon": "person", "with": 0},
        {"label": "ECRS", "icon": "key", "with": 1},
        {"label": "Other lines", "icon": "search", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Flip twice", "sub": "Today", "icon": "weight", "tone": "bad", "with": "example"},
            {"label": "Fit stand in the tray", "sub": "Leela's idea", "icon": "check", "tone": "good", "with": "example"}]}},
    "p09": {"type": "icons", "with": "example", "items": [
        {"label": "Robot arm", "sub": "Score 2.4", "icon": "gear", "with": "example"},
        {"label": "Lifting aid", "sub": "Score 3.6", "icon": "weight", "with": "example"},
        {"label": "Leela's idea", "sub": "Score 4.7 of 5", "icon": "check", "tone": "good", "with": "example"}]},
    "p10": {"type": "doc", "items": [
        {"label": "Hypothesis: both flips disappear", "icon": "key", "with": 0},
        {"label": "Scope: one station, one shift", "icon": "pin", "with": 0},
        {"label": "Same measures as baseline", "icon": "scale", "with": 1},
        {"label": "Foam pad + new sequence", "icon": "shape", "with": "example"}]},
    "p11": {"type": "compare", "before": {"label": "Before", "value": 15}, "after": {"label": "Trial", "value": 3},
            "unit": "panel scratches per 1,000 monitors", "note": "Cycle 38 s → 33 s · flips 2 → 0", "with": 2},
    "p12": {"type": "timeline", "items": [
        {"label": "Baseline", "sub": "Before", "icon": "clipboard", "with": 0},
        {"label": "Still 33 s", "sub": "Day 30", "icon": "check", "with": "example"},
        {"label": "Still 33 s", "sub": "Day 90", "icon": "check", "tone": "good", "with": "example"}]},
    "p13": {"type": "flow", "items": [
        {"label": "Update SOP", "icon": "clipboard", "with": 0},
        {"label": "Train, remove old way", "icon": "person", "with": 1},
        {"label": "Owner and audit", "icon": "search", "tone": "good", "with": 2}]},
    "p14": {"type": "bars", "label": "", "note": "Suresh's team, first three months", "with": "example", "items": [
        {"label": "Ideas", "value": 40, "with": "example"},
        {"label": "Tested", "value": 27, "with": "example"},
        {"label": "Standardized", "value": 19, "tone": "good", "with": "example"}]},
    "p15": {"type": "steps", "items": [
        {"label": "One recurring pain", "with": 0},
        {"label": "Ten cycles, talk to the team", "with": 1},
        {"label": "Smallest safe fix", "with": 2},
        {"label": "Standardize", "with": "example"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "Which is the best Kaizen problem statement?",
        "options": ["“We need a robot arm on the monitor line”",
                    "“Cycle time is 38 s vs a 35 s TAKT, with 2 flips per unit; reach 35 s in 4 weeks”",
                    "“Operators are too slow”"],
        "correct": 1,
        "explanation": "A good statement has the measured gap, the observed loss and a target with a deadline, "
                       "without naming a solution or blaming people.",
        "q_script": "Kiểm tra nhanh. Đâu là cách nêu vấn đề Kaizen tốt nhất? Nghĩ vài giây nhé.",
        "a_script": "Là câu thứ hai. Nó có khoảng cách đo được, tổn thất quan sát được, và mục tiêu có hạn "
                    "chót. Các câu kia là giải pháp và đổ lỗi.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "A trial cuts cycle time by 4 seconds, but operators report shoulder strain. What now?",
        "options": ["Standardize it: the target improved",
                    "Treat it as not yet successful: adapt the method and re-test",
                    "Rotate operators every hour and keep it"],
        "correct": 1,
        "explanation": "The balanced rule: a Kaizen succeeds only if safety, quality and people don't suffer. "
                       "Strain means the method needs changing before it becomes the standard.",
        "q_script": "Thêm một câu, lần này là tình huống. Một lần thử giảm cycle time bốn giây. Nhưng công "
                    "nhân bị đau vai. Nhóm nên làm gì? Nghĩ thử nhé.",
        "a_script": "Chưa thành công đâu. Điều chỉnh cách làm và thử lại. Kaizen chỉ tính khi an toàn và con "
                    "người không phải trả giá.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
