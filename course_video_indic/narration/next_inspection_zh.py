"""next_inspection in Chinese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Chinese neural female voice (zh-CN-XiaoxiaoNeural).

  bash tools/build_hindi.sh next_inspection_zh --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "ni_zh"
NAME = "next_inspection_zh"
LANG = "zh"
VOICE = "zh-CN-XiaoxiaoNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Chinese script for the voice. Longest first.
SPOKEN = {
    "One Point Lesson": "单点课程",
    "Next Inspection": "下工序检查",
    "Poka Yoke": "防错",
    "Pareto": "帕累托",
    "Jidoka": "自働化",
    "Andon": "安灯",
    "FMEA": "FMEA",
    "CTQ": "CTQ",
    "SOP": "SOP",
    "SMT": "SMT",
    "PCB": "PCB",
    "MSA": "MSA",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "在第三站， 一个连接器松了。 没有人发现。 它又经过了四个工位， 最终测试和包装。 后来客户打开了箱子。 是不是很眼熟？ 在这节课里， 你会学习下工序检查。 "
    "你会看到每道工序如何保护下一道， 在缺陷产生的地方就抓住它。 我们跟着安妮塔， 她是安防摄像头线的质量工程师， 看她如何做到这一点。"
)
OUTRO_SCRIPT = (
    "那么要记住三件事。 不制造缺陷， 不传递缺陷， 也不接受缺陷。 在尽可能早的地方检查关键点， 并快速反应。 还要把控制不断往上游移， 走向预防。 这周的行动是这样的。 "
    "在你的线上挑一个交接点， 写下下道工序需要它提供什么。 完成这节课， 做得很好。 下一课你会学习单点课程。"
)

# One story thread: Anita's security-camera line. Assembly -> firmware -> test ->
# packing. Loose connectors and wrong labels were escaping downstream.
# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Next Inspection Is",
        "points": [("Each process protects the next one", "每道工序都保护下一道"),
                   ("Confirm critical points before hand-off", "交出工作之前"),
                   ("不制造缺陷", "不制造缺陷"),
                   ("Don't pass a defect", "不传递缺陷"),
                   ("Don't accept a defect", "不接受缺陷")],
        "example": "Anita's housing station now checks the connector lock first.",
        "example_cue": "在安妮塔的线上",
        "script": "核心思路是这样的。 下工序检查的意思是， 每道工序都保护下一道。 交出工作之前， 你要确认关键点。 接收的工位也不会默默接受缺陷。 它会直接退回。 三条规则概括了一切。 "
                  "不制造缺陷。 不传递缺陷。 不接受缺陷。 在安妮塔的线上， 外壳工位现在先检查连接器锁扣。 那这为什么如此重要？",
    },
    {
        "key": "p02", "num": 2, "title": "Why Catch It Early",
        "points": [("Defects cost more at every step", "缺陷每往下走一步"),
                   ("Early detection = fast feedback", "及早发现还能带来快速反馈"),
                   ("More inspection ≠ quality", "更多的检查")],
        "example": "Loose connector: seconds to fix at assembly → open, repair, retest after test → a return "
                   "at the customer.",
        "example_cue": "在装配环节",
        "script": "缺陷每往下走一步， 代价就更高。 在装配环节， 松动的连接器几秒就能修好。 测试之后， 就要打开外壳， 维修并重新测试。 到了客户那里， 就是退货， 还会损害你的名声。 "
                  "及早发现还能带来快速反馈。 原因还很新鲜， 所以很容易找到。 但要提醒一句。 更多的检查， 并不能创造质量。 检查应该放在哪里？",
    },
    {
        "key": "p03", "num": 3, "title": "Three Levels of Inspection",
        "points": [("Source: check the condition first", "源头检查"),
                   ("Self: check your own output", "自主检查是指"),
                   ("Next process: check before accepting", "下道工序检查是指")],
        "example": "Anita's line: a sensor checks orientation, the assembler confirms the lock, the tester "
                   "confirms the model.",
        "example_cue": "在安妮塔的线上",
        "script": "一共有三个层级。 源头检查， 检查可能产生缺陷的条件， 在缺陷发生之前。 自主检查是指， 你检查自己的产出， 就在你做出它的地方。 下道工序检查是指， 接收工位在接受前先检查。 "
                  "在安妮塔的线上， 传感器检查方向。 装配工确认锁扣。 测试员确认型号。 哪个层级最强？ 最接近源头的那个。",
    },
    {
        "key": "p04", "num": 4, "title": "The Next Process Is My Customer",
        "points": [("The next process is your customer", "下道工序就是你的客户"),
                   ("Right product, quantity, quality, label, timing", "它需要正确的产品"),
                   ("Never knowingly pass an abnormal unit", "绝不明知异常还往下传"),
                   ("Raise it through Andon", "要通过安灯上报")],
        "example": "Anita's assemblers asked the firmware team: what do you need from us?",
        "example_cue": "安妮塔的装配工只是问了固件团队",
        "script": "把每次交接都看成一次销售。 下道工序就是你的客户。 它需要正确的产品， 正确的数量和质量， 还有正确的标签和时间。 所以要遵守SOP， 确认你的关键点。 绝不明知异常还往下传。 "
                  "要通过安灯上报。 安妮塔的装配工只是问了固件团队， 你们需要我们提供什么？ 你问过你的下道工序这个问题吗？",
    },
    {
        "key": "p05", "num": 5, "title": "Leaders Make It Real",
        "points": [("Leaders back anyone who stops for quality", "领导必须支持为质量停线的人"),
                   ("Respond quickly when called", "他们必须快速响应呼叫"),
                   ("Record defects to learn, never to blame", "而且缺陷必须记录下来")],
        "example": "An operator stopped Anita's line for a cracked lens — her manager thanked her in front "
                   "of the team.",
        "example_cue": "有位操作员因为镜头裂了",
        "script": "决定下工序检查成败的， 是你的领导。 如果出了问题， 大家还被逼着继续生产， 检查就会变成走过场。 领导必须支持为质量停线的人。 他们必须快速响应呼叫。 而且缺陷必须记录下来， "
                  "用来学习， 绝不用来责备。 有位操作员因为镜头裂了， 让安妮塔的线停下， 她的经理当着团队的面感谢了她。 在你的线上会怎样？",
    },
    {
        "key": "p06", "num": 6, "title": "Choosing What to Inspect",
        "points": [("Choose checks by risk", "所以要按风险来选"),
                   ("Customer CTQ: function, safety, fit", "先从客户能感受到的开始"),
                   ("FMEA and repeat escapes", "然后看你的FMEA"),
                   ("Where can a wrong part or label slip in?", "问问哪里可能混进错件")],
        "example": "Anita chose four: connector lock, firmware version, housing seal and label.",
        "example_cue": "安妮塔选了四个",
        "script": "你不可能样样都同样仔细地查。 所以要按风险来选。 先从客户能感受到的开始， 比如功能、 安全和装配。 这些就是你的CTQ点。 然后看你的FMEA， 还有一再流出的缺陷。 "
                  "问问哪里可能混进错件、 错设置或错标签。 安妮塔选了四个， 连接器锁扣、 固件版本、 外壳密封和标签。 高风险的点， 优先用预防代替目视检查。 怎样建好一道关卡？",
    },
    {
        "key": "p07", "num": 7, "title": "Designing an Inspection Gate",
        "points": [("Define good and bad, with samples", "首先要定义好坏的样子"),
                   ("Choose the method", "然后选方法"),
                   ("Set how often you check", "设定检查的频率"),
                   ("Decide the reaction in advance", "还要提前定好反应方式")],
        "example": "Anita's seal gate: boundary samples on the bench and a red bin for rejects.",
        "example_cue": "安妮塔的密封关卡",
        "script": "好的关卡要快速清晰， 而且很难跳过。 首先要定义好坏的样子， 能做的话， 配上界限样品。 然后选方法， 比如量具或传感器， 扫描或目视检查。 设定检查的频率。 "
                  "还要提前定好反应方式， 在缺陷出现之前。 安妮塔的密封关卡， 工作台上有样品， 还有放不良品的红箱。 关卡发现问题时会怎样？",
    },
    {
        "key": "p08", "num": 8, "title": "The Reaction Plan",
        "points": [("Stop or signal with Andon", "停线或用安灯发出信号"),
                   ("Identify defect, model, serial", "识别缺陷"),
                   ("Contain back to the last good unit", "把每一台都隔离"),
                   ("Correct, verify, prevent", "纠正工序")],
        "example": "Wrong firmware at test: every unit since the last good check was held.",
        "example_cue": "安妮塔的测试员发现固件错了时",
        "script": "你要快速、 按顺序反应。 停线或用安灯发出信号。 识别缺陷、 型号和序列号。 把每一台都隔离， 一直追溯到最后一台确认良好的。 纠正工序， 重启前先确认第一台良品。 "
                  "然后找出根本原因， 防止它再发生。 安妮塔的测试员发现固件错了时， 自上次良好检查以来的每一台都被扣下。 计划含糊， 就意味着延误和混料。",
    },
    {
        "key": "p09", "num": 9, "title": "Lean Tools That Help",
        "points": [("Poka Yoke stops the wrong part or step", "防错让错件或错步骤"),
                   ("Jidoka and Andon stop and call help", "自働化和安灯会停线并呼叫帮助"),
                   ("Standard work makes good and bad obvious", "标准作业和目视标准"),
                   ("FMEA defines risks, audits check controls", "你的FMEA定义风险")],
        "example": "Anita swapped a visual label check for a scan match — now the wrong label can't print.",
        "example_cue": "安妮塔把目视检查标签",
        "script": "下工序检查和其他精益工具配合， 效果最好。 防错让错件或错步骤， 根本不会发生。 自働化和安灯会停线并呼叫帮助。 标准作业和目视标准， 让好坏一目了然。 你的FMEA定义风险， "
                  "审核则检查控制是否真的在用。 安妮塔把目视检查标签， 换成了扫描比对。 现在错的标签根本打印不出来。 这个办法还能用在哪里？",
    },
    {
        "key": "p10", "num": 10, "title": "Electronics Examples",
        "points": [("SMT: optical inspection, verified feeders", "在SMT工序"),
                   ("Assembly: barcode for the PCB, screw counter", "在装配工序"),
                   ("Firmware: version interlock", "在固件工序"),
                   ("Packing: weight check and scans", "在包装工序")],
        "example": "Each check sits right after the step it protects. Final inspection is the last safety "
                   "net.",
        "example_cue": "每道检查都紧跟在它保护的步骤之后",
        "script": "我们走一遍产线吧。 在SMT工序， 自动光学检测会检查电路板， 还会核对供料器。 在装配工序， 条码确认PCB正确， 计数器确认每颗螺丝。 在固件工序， 放行前有互锁检查版本。 "
                  "在包装工序， 称重和扫描能发现缺少的配件。 注意这个规律。 每道检查都紧跟在它保护的步骤之后。 那最终检验呢？ 它是你最后的安全网， 而不是你的质量体系。",
    },
    {
        "key": "p11", "num": 11, "title": "Quality at the Source",
        "points": [("Upstream builds to standard", "上游按标准生产"),
                   ("Downstream accepts only good output", "下游只接收良品"),
                   ("Problems go back to the station that made them", "任何问题都直接退回到出问题的工位"),
                   ("Beware the inspection trap", "现在要小心检查陷阱")],
        "example": "Anita's line once had an inspector after every station. She moved three into prevention "
                   "projects.",
        "example_cue": "安妮塔的线以前就是这样",
        "script": "下工序检查支持源头质量。 上游按标准生产。 下游只接收良品。 任何问题都直接退回到出问题的工位， 并把原因解决掉。 现在要小心检查陷阱。 在每个工位后都加检验员， 成本很高， "
                  "还会掩盖薄弱的工序。 安妮塔的线以前就是这样。 她把三名检验员， 调去做预防项目。 剩下的检查， 你能信得过吗？",
    },
    {
        "key": "p12", "num": 12, "title": "Can You Trust the Check?",
        "points": [("False accepts let defects escape", "误判合格会让缺陷流出"),
                   ("False rejects invite bypassing", "误判不合格会造成不必要的返工"),
                   ("Clear definitions, photos, boundary samples", "所以要清楚定义缺陷"),
                   ("Train the checkers", "培训做检查的人"),
                   ("Calibrate gauges, run MSA", "校准量具"),
                   ("Control lighting and viewing distance", "控制照明和观察距离")],
        "example": "Anita's two inspectors disagreed on one seal in five. Better samples fixed it.",
        "example_cue": "安妮塔的两名检验员",
        "script": "检查只有可信才有用。 误判合格会让缺陷流出。 误判不合格会造成不必要的返工， 大家就开始绕过检查。 所以要清楚定义缺陷， 配上照片和界限样品。 培训做检查的人。 校准量具， "
                  "做一次测量研究， 也就是MSA。 控制照明和观察距离。 安妮塔的两名检验员， 每五个密封件就有一个判断不一致。 更好的样品解决了这个问题。 怎样衡量成功呢？",
    },
    {
        "key": "p13", "num": 13, "title": "KPIs for Next Inspection",
        "points": [("First pass yield up", "一次合格率应该上升"),
                   ("Escape rate down", "流出率应该下降"),
                   ("Rework, repeat defects, response time", "关注返工率和重复缺陷"),
                   ("False calls tracked", "还要跟踪误判")],
        "example": "Yield rising while inspection effort falls = you're winning.",
        "example_cue": "如果合格率上升",
        "script": "要跟踪一组均衡的指标。 一次合格率应该上升。 流出率应该下降。 也就是本该更早发现， 却在下游才发现的缺陷。 关注返工率和重复缺陷。 测量检出响应时间， 从发出信号到完成隔离。 "
                  "还要跟踪误判， 这样你就知道检查是否可靠。 如果合格率上升， 检查工作量却下降， 你就赢了。 想看看安妮塔的成果吗？",
    },
    {
        "key": "p14", "num": 14, "title": "Case Study: Camera Line",
        "points": [("Hand-off checks at 4 risk points", "她在四个风险点设了交接检查"),
                   ("Reaction plan posted at each gate", "每道关卡都张贴了反应计划"),
                   ("Seal and label checks became interlocks", "密封和标签检查变成了互锁"),
                   ("Weekly escape review with the source", "而且每周")],
        "example": "After 8 weeks: escapes 18 → 3 a week, rework more than halved, first pass yield 98.5%.",
        "example_cue": "八周之后",
        "script": "安妮塔是这样做的。 她在四个风险点设了交接检查。 每道关卡都张贴了反应计划。 密封和标签检查变成了互锁。 而且每周， 她都和出问题的工位一起， 复盘每一次流出。 八周之后， "
                  "流出从每周十八次降到三次。 返工减少了一半以上。 一次合格率升到了百分之九十八点五。 你会怎样推广？",
    },
    {
        "key": "p15", "num": 15, "title": "Roadmap & Daily Checklist",
        "points": [("Select by risk and Pareto, map the flow", "用风险和帕累托选定一个产品"),
                   ("Design checks with reaction plans", "设计源头"),
                   ("Pilot one line, compare before / after", "先在一条线上试点"),
                   ("Standardize SOP, FMEA, training", "然后把SOP")],
        "example": "Daily questions: Are the criteria visible? Can your operators explain the reaction plan?",
        "example_cue": "每天问一些简单的问题",
        "script": "一步一步来推广。 用风险和帕累托选定一个产品。 画出流程， 列出关键点。 设计源头、 自主和下道工序检查， 并配上反应计划。 先在一条线上试点， 比较前后效果。 然后把SOP、 "
                  "FMEA和培训标准化。 每天问一些简单的问题。 标准看得见吗？ 你的操作员能讲清反应计划吗？ 每一次都要保护下道工序。",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Don't make", "sub": "a defect", "icon": "wrench", "with": 2},
        {"label": "Don't pass", "sub": "a defect", "icon": "lock", "with": 3},
        {"label": "Don't accept", "sub": "a defect", "icon": "shield", "with": 4}]},
    "p02": {"type": "flow", "items": [
        {"label": "At assembly", "sub": "Seconds to fix", "icon": "wrench", "tone": "good", "with": "example"},
        {"label": "After test", "sub": "Open, repair, retest", "icon": "test", "with": "example"},
        {"label": "At the customer", "sub": "A return, and a hit to your name", "icon": "box", "tone": "bad", "with": "example"}]},
    "p03": {"type": "ladder", "top": "STRONGEST: CLOSEST TO THE SOURCE", "bottom": "LAST LINE OF DEFENSE", "items": [
        {"label": "Source", "icon": "sensor"}, {"label": "Self", "icon": "hand"},
        {"label": "Next process", "icon": "search"}]},
    "p04": {"type": "flow", "items": [
        {"label": "Your station", "sub": "Follow the SOP", "icon": "wrench", "with": 0},
        {"label": "Check the critical points", "sub": "Product, quantity, label, timing", "icon": "check", "with": 1},
        {"label": "Next process", "sub": "Your customer", "icon": "person", "tone": "good", "with": 2}]},
    "p05": {"type": "icons", "items": [
        {"label": "Back the stop", "icon": "shield"}, {"label": "Respond fast", "icon": "clock"},
        {"label": "Learn, never blame", "icon": "person", "tone": "good"}]},
    "p06": {"type": "icons", "items": [
        {"label": "Customer CTQ", "sub": "Function, safety, fit", "icon": "person", "with": 1},
        {"label": "FMEA + escapes", "sub": "What keeps getting out", "icon": "clipboard", "with": 2},
        {"label": "Slip-in points", "sub": "Wrong part, setting, label", "icon": "label", "with": 3}],
        "then": {"type": "icons", "with": "example", "items": [
            {"label": "Connector lock", "icon": "lock", "with": "example"},
            {"label": "Firmware version", "icon": "chip", "with": "example"},
            {"label": "Housing seal", "icon": "shield", "with": "example"},
            {"label": "Label", "icon": "label", "with": "example"}]}},
    "p07": {"type": "icons", "items": [
        {"label": "Good vs bad samples", "icon": "shape"}, {"label": "The method", "icon": "sensor"},
        {"label": "How often", "icon": "clock"}, {"label": "The reaction", "icon": "warning"}]},
    "p08": {"type": "flow", "items": [
        {"label": "Stop: Andon", "icon": "warning", "tone": "bad"},
        {"label": "Identify", "sub": "Defect, model, serial", "icon": "search"},
        {"label": "Contain", "sub": "Back to the last good unit", "icon": "lock"},
        {"label": "Correct, verify, prevent", "icon": "check", "tone": "good"}]},
    "p09": {"type": "icons", "items": [
        {"label": "Poka Yoke", "icon": "key"}, {"label": "Jidoka + Andon", "icon": "warning"},
        {"label": "Standard work", "icon": "clipboard"}, {"label": "FMEA + audits", "icon": "shield"}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Visual label check", "sub": "Easy to miss", "icon": "search"},
            {"label": "Scan match", "sub": "The wrong label can't print", "icon": "barcode"}]}},
    "p10": {"type": "flow", "items": [
        {"label": "SMT", "sub": "Optical inspection, verified feeders", "icon": "chip"},
        {"label": "Assembly", "sub": "PCB barcode, screw counter", "icon": "barcode"},
        {"label": "Firmware", "sub": "Version interlock", "icon": "lock"},
        {"label": "Packing", "sub": "Weight check and scans", "icon": "scale"}]},
    "p11": {"type": "flow", "items": [
        {"label": "Upstream builds to standard", "icon": "wrench", "with": 0},
        {"label": "Downstream accepts only good", "icon": "check", "with": 1},
        {"label": "Problems go back to the source", "icon": "sequence", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "An inspector after every station", "sub": "Costly; hides weak processes", "icon": "person"},
            {"label": "3 moved to prevention", "sub": "Quality at the source", "icon": "shield"}]}},
    "p12": {"type": "icons", "items": [
        {"label": "False accept", "icon": "cross", "tone": "bad"}, {"label": "False reject", "icon": "warning", "tone": "bad"},
        {"label": "Clear definitions", "icon": "clipboard"}, {"label": "Trained checkers", "icon": "person"},
        {"label": "Calibrate, MSA", "icon": "gear"}, {"label": "Lighting", "icon": "sensor"}],
        "then": {"type": "stat", "value": 5, "prefix": "1 / ", "icon": "search", "label": "seals the two inspectors disagreed on",
                 "unit": "Better boundary samples fixed it", "with": "example"}},
    "p13": {"type": "icons", "items": [
        {"label": "First pass yield", "sub": "Up", "icon": "chartUp", "tone": "good"},
        {"label": "Escape rate", "sub": "Down", "icon": "chartDown", "tone": "good"},
        {"label": "Rework, response time", "icon": "clock"},
        {"label": "False calls", "icon": "warning"}]},
    "p14": {"type": "flow", "items": [
        {"label": "Checks at 4 risk points", "icon": "search", "tone": "good"},
        {"label": "Reaction plan at each gate", "icon": "clipboard", "tone": "good"},
        {"label": "Seal + label interlocks", "icon": "lock", "tone": "good"},
        {"label": "Weekly escape review", "icon": "calendar", "tone": "good"}],
        "then": {"type": "compare", "before": {"label": "Before", "value": 18}, "after": {"label": "After 8 weeks", "value": 3},
                 "unit": "escapes a week", "note": "First pass yield 98.5%", "with": "example"}},
    "p15": {"type": "steps", "items": [
        {"label": "Select by risk", "with": 0}, {"label": "Map the flow", "with": 0},
        {"label": "Design checks", "with": 1}, {"label": "Pilot one line", "with": 2},
        {"label": "Standardize", "with": 3}, {"label": "Ask daily", "with": "example"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "A sensor stops the wrong connector orientation before the part is fitted. Which level of "
                    "inspection is this?",
        "options": ["Source inspection", "Self inspection", "Next-process inspection"],
        "correct": 0,
        "explanation": "It checks the condition that would create the defect, before it happens. That is source "
                       "inspection — the strongest level.",
        "q_script": "快速测验一下。 传感器在零件装上之前， 就挡住了方向错误的连接器。 这是哪一级检查？ 给你几秒钟。",
        "a_script": "是源头检查。 它在缺陷可能发生之前， 就检查条件。 这是最强的层级。",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "Test keeps finding the same loose connector from assembly, so a manager adds an "
                    "inspector after assembly. What's the better move?",
        "options": ["Add a second inspector to be safe", "Keep the inspector and also fix the cause at assembly",
                    "Remove all checks to save cost", "Ask test to stop reporting it"],
        "correct": 1,
        "explanation": "An extra inspector can contain the risk for now, but a repeat defect means the process "
                       "must be fixed at the source — then the temporary check can be removed.",
        "q_script": "再来一题， 这次是个场景。 测试一再发现装配来的同一个松动连接器。 经理在装配后加了一名检验员。 更好的做法是什么？ 好好想一想。",
        "a_script": "检查先保留， 但要在装配处解决原因。 重复缺陷说明， 工序需要在源头改进。 之后额外的检查就能撤掉。",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
