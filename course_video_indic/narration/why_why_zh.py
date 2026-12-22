"""why_why in Chinese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Chinese neural female voice (zh-CN-XiaoxiaoNeural).

  bash tools/build_hindi.sh why_why_zh --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "ww_zh"
NAME = "why_why_zh"
LANG = "zh"
VOICE = "zh-CN-XiaoxiaoNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Chinese script for the voice. Longest first.
SPOKEN = {
    "X-Matrix": "X矩阵",
    "Why-Why": "为什么-为什么",
    "Pareto": "帕累托",
    "Gemba": "现场",
    "5W2H": "5W2H",
    "FMEA": "FMEA",
    "HDMI": "HDMI",
    "SOP": "SOP",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "二十一台手机在终测时充电失败。 第一个答案来得很快。 操作员失误。 两天后又发生了。 是不是很眼熟？ 这节课你会学习为什么-为什么分析， 也常叫五个为什么。 "
    "你会看到如何越过简单的答案， 找到能证明并能控制的原因。 我们跟着妮哈， 她是手机线的质量工程师， 看她怎么做到。"
)
OUTRO_SCRIPT = (
    "所以记住三件事。 从清晰的问题开始， 先保护你的客户。 每个为什么都要有证据支撑， 验证之后才叫根本原因。 既要解决它怎么发生， 也要解决它为什么流出。 这是你本周的行动。 "
    "选一个重复出现的缺陷， 写出它的5W2H陈述。 完成这节课， 你做得很好。 接下来你会学习X矩阵， 把战略和行动连起来。"
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Why-Why Is",
        "points": [("Ask why, again and again, with facts", "为什么-为什么分析就是"),
                   ("Five isn't a rule", "但五次并不是规定"),
                   ("Stop at a cause you can prove & control", "找到能证明并能控制的原因时")],
        "example": "Charging failure is the symptom: connector seating, board damage, fixture contact or "
                   "tester setup could cause it.",
        "example_cue": "在妮哈的线上",
        "script": "核心思路是这样的。 为什么-为什么分析就是， 一次又一次追问问题为什么发生， 每个答案背后都有事实。 它常被叫做五个为什么， 但五次并不是规定。 找到能证明并能控制的原因时， "
                  "你就停下。 在妮哈的线上， 充电失败是症状。 可能是连接器没插到位， 可能是电路板损坏， 也可能是夹具接触或测试仪设置。 在验证之前， 这些都不是根本原因。 "
                  "那么它和其他工具怎么配合？",
    },
    {
        "key": "p02", "num": 2, "title": "Why-Why & Root Cause Analysis",
        "points": [("One tool inside root cause analysis", "为什么-为什么是根本原因分析的一种工具"),
                   ("Go to the real place, see the real product", "要去真实的现场"),
                   ("What evidence supports this why?", "什么证据支持这个为什么"),
                   ("Human action is a clue, not the answer", "把人的行为当作线索")],
        "example": "Missing screws on an audio line: 'operator forgot' wasn't enough — the team checked the "
                   "feeder and sequence.",
        "example_cue": "音响线上螺丝漏装时",
        "script": "为什么-为什么是根本原因分析的一种工具。 鱼骨图和帕累托图， 还有试验， 都和它并用。 它最适合清楚的因果链。 要去真实的现场， 看真实的产品。 每一步都要问， "
                  "什么证据支持这个为什么。 把人的行为当作线索， 而不是最终答案。 音响线上螺丝漏装时， 光说操作员忘了是不够的。 团队检查了送料器和装配顺序。 那么从哪里开始？",
    },
    {
        "key": "p03", "num": 3, "title": "Step 1: Define with 5W2H",
        "points": [("A sharp problem statement", "先写一个清晰的问题陈述"),
                   ("5W2H: what, where, when, how found, how many", "用5W2H"),
                   ("Include the last known good", "还要写上最后的良好状态")],
        "example": "Line 2: 21 of 700 phones (3%) failed charging after the 11:00 fixture change; the shift "
                   "before ran under 0.5%.",
        "example_cue": "在二号线",
        "script": "先写一个清晰的问题陈述。 模糊的问题， 只会得到模糊的答案。 用5W2H。 写清什么失败了， 在哪里何时发生， 怎么发现的， 数量多少。 还要写上最后的良好状态。 "
                  "这是妮哈的陈述。 在二号线， 七百台手机里有二十一台充电失败。 也就是百分之三， 就在十一点更换夹具之后。 上一个班次还不到百分之零点五。 你看这已经说明了很多。 "
                  "那已经做好的手机怎么办？",
    },
    {
        "key": "p04", "num": 4, "title": "Step 2: Contain First",
        "points": [("Protect your customer first", "先保护你的客户"),
                   ("Find the last known good point", "找到最后的良好时间点"),
                   ("Hold stock physically and in the system", "把这些库存实物隔离"),
                   ("Reconcile every unit", "然后核对每一台")],
        "example": "Sorting 100% protects the customer — it doesn't prove you've removed the cause.",
        "example_cue": "百分之百全检能保护客户",
        "script": "分析之前， 先保护你的客户。 遏制措施在调查期间限制风险。 找到最后的良好时间点， 以及之后生产的每个序列号或批次。 把这些库存实物隔离， 系统里也要锁定。 然后核对每一台。 "
                  "分清已筛选和失败的， 返工和放行的， 还有待定的。 妮哈扣住了换夹具后生产的所有手机。 但这里有个陷阱。 百分之百全检能保护客户。 却不能证明你已经消除了原因。 "
                  "那么下一步是什么？",
    },
    {
        "key": "p05", "num": 5, "title": "Step 3: Facts at the Gemba",
        "points": [("Compare failed vs known-good units", "去现场把失败品和良品对比"),
                   ("Check settings, fixtures, versions, lots", "检查设置和夹具"),
                   ("Preserve evidence before adjusting", "在任何人调整之前"),
                   ("Saw · source · might mean", "记三栏内容")],
        "example": "Neha photographed and labeled each failed phone by serial, then pulled the tester and "
                   "maintenance logs.",
        "example_cue": "妮哈给每台失败的手机拍照",
        "script": "分析的好坏， 取决于你的证据。 去现场把失败品和良品对比。 检查设置和夹具， 校准和软件版本， 还有供应商批次。 在任何人调整之前， 先保全证据。 妮哈给每台失败的手机拍照， "
                  "并按序列号贴标签。 然后她调出测试仪日志和维修记录。 记三栏内容。 你看到了什么， 来自哪里， 可能意味着什么。 现在你可以开始问为什么了。",
    },
    {
        "key": "p06", "num": 6, "title": "Step 4: Build the Chain",
        "points": [("Start from the observed event", "把观察到的事件写在最上面"),
                   ("Each arrow is a claim you can check", "每个箭头都是一个必须能核实的说法"),
                   ("Facts, not 'carelessness'", "用具体事实"),
                   ("Branch when causes combine", "就把链条分支")],
        "example": "Wrong carton label → old print job → software allowed it → printer not linked to the "
                   "scanned product.",
        "example_cue": "一张错误的纸箱标签",
        "script": "把观察到的事件写在最上面。 问它为什么发生。 再问那个条件为什么存在。 每个箭头都是一个必须能核实的说法。 问缺陷为什么发生， 绝不问该怪谁。 用具体事实， "
                  "不要用粗心这样的标签。 看一个包装的例子。 一张错误的纸箱标签， 追溯到一个旧的打印任务。 软件允许了它， 因为打印机没有和扫描的产品关联。 只要有多个原因共同作用， "
                  "就把链条分支。",
    },
    {
        "key": "p07", "num": 7, "title": "Occurrence, Escape & System",
        "points": [("Occurrence: how the defect was made", "发生原因解释缺陷是怎么产生的"),
                   ("Escape: why nobody caught it", "流出原因解释为什么没人发现它"),
                   ("System: why controls missed the risk", "系统原因解释"),
                   ("Each needs its own fix", "每个原因都需要自己的对策")],
        "example": "Fixture allows partial battery seating (occurrence); final test missed intermittent "
                   "contact (escape).",
        "example_cue": "在妮哈的线上",
        "script": "完整的分析通常不止一条链。 发生原因解释缺陷是怎么产生的。 流出原因解释为什么没人发现它。 系统原因解释， 你的控制为什么一开始就漏掉了风险。 在妮哈的线上， "
                  "夹具可能让电池只插进一半。 这是发生原因。 终测没有检查间歇接触。 这是流出原因。 每个原因都需要自己的对策。 但如果可能的原因很多呢？",
    },
    {
        "key": "p08", "num": 8, "title": "Fishbone & Pareto",
        "points": [("Fishbone: 6 cause groups", "鱼骨图把想法分为人机料法环测六类"),
                   ("Pareto: rank by frequency", "帕累托图按发生频率给缺陷排序"),
                   ("Rare safety risks still matter", "但罕见的安全风险"),
                   ("A fishbone is guesses, not proof", "记住鱼骨图是一份猜测清单")],
        "example": "Neha's top two defect types made up 65% of the total — that's where she focused first.",
        "example_cue": "妮哈的前两类缺陷",
        "script": "可能的原因很多时， 先放宽范围。 鱼骨图把想法分为人机料法环测六类。 帕累托图按发生频率给缺陷排序。 妮哈的前两类缺陷， 占总数的百分之六十五。 她就先从那里入手。 "
                  "但罕见的安全风险， 即使数量少也很重要。 记住鱼骨图是一份猜测清单， 不是证据。 那么怎样证明一个原因？",
    },
    {
        "key": "p09", "num": 9, "title": "Prove the Cause",
        "points": [("Predict what should change", "试验之前"),
                   ("Keep other factors fixed", "其他因素保持不变"),
                   ("Test good and bad, across shifts", "好条件和坏条件都要测")],
        "example": "Good vs worn fixture pins, with the same parts: the failures followed the worn pins.",
        "example_cue": "妮哈怀疑是一根磨损的夹具针",
        "script": "逻辑链还不够。 你必须验证它。 试验之前， 先写下如果原因成立， 什么应该改变。 其他因素保持不变， 比如材料批次和程序版本。 好条件和坏条件都要测， 而且跨班次。 "
                  "妮哈怀疑是一根磨损的夹具针。 她用同样的零件， 试了好针和磨损针。 失败跟着磨损针走。 什么能证明她错了？ 失败一直跟着好针。",
    },
    {
        "key": "p10", "num": 10, "title": "Corrective Action & Poka Yoke",
        "points": [("Fix the cause, not the symptom", "现在要解决原因"),
                   ("Engineered prevention beats reminders", "工程化的预防胜过提醒"),
                   ("Fix occurrence + independent escape check", "解决发生原因"),
                   ("Update FMEA, SOP, training", "然后更新FMEA")],
        "example": "Wrong audio labels: the printer now needs a matching serial scan first. Retraining "
                   "relies on memory.",
        "example_cue": "音响设备贴错标签的问题",
        "script": "现在要解决原因， 而不只是症状。 工程化的预防胜过提醒。 比如防呆夹具， 条码互锁和到位传感器。 解决发生原因， 再为流出加一道独立检查。 然后更新FMEA， "
                  "还有SOP和培训。 音响设备贴错标签的问题， 现在打印机要先扫到匹配的序列号。 为什么重新培训通常是弱对策？ 因为它靠记忆， 而记忆会出错。 你怎么知道对策有效？",
    },
    {
        "key": "p11", "num": 11, "title": "Verify & Close",
        "points": [("Finished ≠ proven", "完成行动"),
                   ("Challenge: good, bad, boundary samples", "挑战新的控制"),
                   ("Watch recurrence and yield", "观察复发和一次合格率"),
                   ("No new downtime or false rejects", "确认没有带来新的停机或误判")],
        "example": "Neha's closure rule: zero repeats over 10 production days, challenge tests passed, every "
                   "suspect unit accounted for.",
        "example_cue": "妮哈和工厂定了一条关闭规则",
        "script": "完成行动， 不等于证明它有效。 用良品和不良品， 还有边界样品， 挑战新的控制。 在不同班次、 机型和换型中， 观察复发和一次合格率。 确认没有带来新的停机或误判。 "
                  "妮哈和工厂定了一条关闭规则。 连续十个生产日零复发， 挑战测试通过， 每台可疑品都有着落。 你的工厂应该定自己的规则。 然后由质量部门签字确认。",
    },
    {
        "key": "p12", "num": 12, "title": "Why-Why KPIs",
        "points": [("Measure speed and results", "速度和结果都要衡量"),
                   ("Leading: fast containment, verified actions", "领先指标包括快速遏制和已验证的行动"),
                   ("Lagging: defect rate, recurrence", "滞后指标包括缺陷率和复发"),
                   ("Keep definitions stable", "定义要保持稳定")],
        "example": "50 → 15 defects = a 70% drop. ₹1.2 lakh cost, ₹30,000 saved a month = 4-month payback.",
        "example_cue": "妮哈的缺陷从五十降到十五",
        "script": "速度和结果都要衡量。 领先指标包括快速遏制和已验证的行动。 滞后指标包括缺陷率和复发。 定义要保持稳定， 别让人靠改定义来改善数字。 在同样的产量下， "
                  "妮哈的缺陷从五十降到十五。 降幅是百分之七十。 她的对策花了十二万卢比， 每月节省三万。 所以四个月就回本。 你的团队现在跟踪哪些指标？",
    },
    {
        "key": "p13", "num": 13, "title": "Case Study: Charging Failure",
        "points": [("Phone or tester? Test that first", "故障在手机里"),
                   ("Retested on a second tester: still failed", "她把失败的手机放到第二台测试仪上重测"),
                   ("Worn pin on the assembly fixture", "电池连接器只插进一半"),
                   ("Fix: new pins, life limits, setup check", "她的对策是换新针")],
        "example": "The failed phones failed again on a second tester: the phones really were faulty.",
        "example_cue": "结果还是失败",
        "script": "来看妮哈的案例是怎么拼起来的。 故障在手机里， 还是在测试仪上？ 她把失败的手机放到第二台测试仪上重测。 结果还是失败， 说明手机确实有问题。 原因链是这样的。 "
                  "电池连接器只插进一半， 因为新装配夹具上的弹簧针磨损了， 没把它完全压到位。 磨损是因为， 没有规定更换周期。 她的对策是换新针、 设定寿命上限， 再加一道设置检查。 "
                  "你会先检查测试仪吗？",
    },
    {
        "key": "p14", "num": 14, "title": "Set-Top Box & Audio",
        "points": [("Different products, different evidence", "不同的产品需要不同的证据"),
                   ("Set-top box: HDMI soldering, firmware, tester", "机顶盒没有画面时"),
                   ("Audio: trace kit, packing sequence, scans", "音响设备缺遥控器时"),
                   ("Deploy proven fixes to similar lines", "对策一旦被证明有效")],
        "example": "Missing remote: the kit skipped it, then the carton closed without a remote scan.",
        "example_cue": "套件漏了遥控器",
        "script": "不同的产品需要不同的证据。 机顶盒没有画面时， 你会检查HDMI焊接、 固件和测试仪设置。 还会问下线显示检查为什么漏掉了它。 音响设备缺遥控器时， 你会追查套件、 "
                  "包装顺序和扫描记录。 套件漏了遥控器。 然后纸箱没扫遥控器就封了。 对策一旦被证明有效， 也推广到类似的产线。 准备好看推行计划了吗？",
    },
    {
        "key": "p15", "num": 15, "title": "90-Day Deployment",
        "points": [("Pilot line + a few facilitators", "先选一条高风险的试点线"),
                   ("Days 1–30: triggers, roles, templates", "前三十天"),
                   ("Days 31–60: investigate, test hypotheses", "接下来三十天"),
                   ("Days 61–90: challenge, update, spread", "最后三十天")],
        "example": "Audit for real samples and verified links — not neat forms.",
        "example_cue": "审核要看真实样品和已验证的因果",
        "script": "把为什么-为什么变成日常管理的一部分。 先选一条高风险的试点线， 培养几名引导员。 前三十天， 定义触发条件、 角色和模板。 接下来三十天， 做真实的调查， 验证你的假设。 "
                  "最后三十天， 挑战测试对策， 更新控制， 推广经验。 审核要看真实样品和已验证的因果， 而不是整齐的表格。 记住要一直问为什么， 直到能证明原因。 然后让它不可能再发生。",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "flow", "items": [
        {"label": "Why?", "sub": "Backed by a fact", "icon": "search", "with": 0},
        {"label": "Why again?", "sub": "Five isn't a rule", "icon": "count", "with": 1},
        {"label": "A cause you can prove & control", "icon": "key", "tone": "good", "with": 2}],
        "then": {"type": "icons", "with": "example", "items": [
            {"label": "Connector seating", "icon": "pin", "with": "example"},
            {"label": "Board damage", "icon": "chip", "with": "example"},
            {"label": "Fixture contact", "icon": "wrench", "with": "example"},
            {"label": "Tester setup", "icon": "test", "with": "example"}]}},
    "p02": {"type": "icons", "items": [
        {"label": "Why-Why", "sub": "One tool of many", "icon": "search", "tone": "good", "with": 0},
        {"label": "Real place, real product", "icon": "walk", "with": 1},
        {"label": "Evidence for every why", "icon": "clipboard", "with": 2},
        {"label": "People are a clue", "icon": "person", "with": 3}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Operator forgot", "sub": "Not enough", "icon": "person", "with": "example"},
            {"label": "Check the feeder and sequence", "sub": "Facts", "icon": "search", "with": "example"}]}},
    "p03": {"type": "doc", "items": [
        {"label": "Problem statement · Line 2", "icon": "label", "with": 0},
        {"label": "What: charging failure at final test", "icon": "power", "with": 1},
        {"label": "When: after the 11:00 fixture change", "icon": "clock", "with": 1},
        {"label": "How many: 21 of 700 phones (3%)", "icon": "count", "with": 1},
        {"label": "Last known good: under 0.5%", "icon": "check", "with": 2}]},
    "p04": {"type": "flow", "items": [
        {"label": "Protect the customer", "icon": "shield", "with": 0},
        {"label": "Find the last known good", "icon": "search", "with": 1},
        {"label": "Hold stock: floor and system", "icon": "lock", "with": 2},
        {"label": "Reconcile every unit", "icon": "count", "tone": "good", "with": 3}]},
    "p05": {"type": "icons", "items": [
        {"label": "Failed vs known-good", "icon": "scale", "with": 0},
        {"label": "Settings, versions, lots", "icon": "gear", "with": 1},
        {"label": "Preserve the evidence", "icon": "camera", "with": 2},
        {"label": "Saw · source · meaning", "icon": "clipboard", "with": 3}]},
    "p06": {"type": "icons", "items": [
        {"label": "Start from the event", "icon": "search", "with": 0},
        {"label": "Each arrow: a claim to check", "icon": "check", "with": 1},
        {"label": "Facts, not labels", "icon": "cross", "tone": "bad", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Wrong carton label", "icon": "label", "tone": "bad", "with": "example"},
            {"label": "Old print job", "icon": "sequence", "with": "example"},
            {"label": "Software allowed it", "icon": "chip", "with": "example"},
            {"label": "Printer not linked to the scan", "icon": "barcode", "tone": "good", "with": "example"}]}},
    "p07": {"type": "icons", "items": [
        {"label": "Occurrence", "sub": "How it was made", "icon": "wrench", "with": 0},
        {"label": "Escape", "sub": "Why nobody caught it", "icon": "search", "with": 1},
        {"label": "System", "sub": "Why controls missed it", "icon": "gear", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Fixture allows partial seating", "sub": "Occurrence", "icon": "pin", "tone": "bad", "with": "example"},
            {"label": "Final test misses intermittent contact", "sub": "Escape", "icon": "test", "tone": "bad", "with": "example"},
            {"label": "A fix for each", "icon": "check", "tone": "good", "with": 3}]}},
    "p08": {"type": "icons", "items": [
        {"label": "Fishbone: 6 groups", "icon": "gear", "with": 0},
        {"label": "Pareto: rank by count", "icon": "chartUp", "with": 1},
        {"label": "Rare safety risks", "icon": "warning", "tone": "bad", "with": 2},
        {"label": "Guesses, not proof", "icon": "search", "with": 3}],
        "then": {"type": "bars", "label": "", "note": "Top two = 65% of defects", "with": "example", "items": [
            {"label": "Type 1", "value": 40, "tone": "bad", "with": "example"},
            {"label": "Type 2", "value": 25, "tone": "bad", "with": "example"},
            {"label": "Type 3", "value": 15, "with": "example"},
            {"label": "Type 4", "value": 12, "with": "example"},
            {"label": "Other", "value": 8, "with": "example"}]}},
    "p09": {"type": "steps", "items": [
        {"label": "Predict the change", "with": 0}, {"label": "Fix other factors", "with": 1},
        {"label": "Test good and bad", "with": 2}, {"label": "Across shifts", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Worn pins", "sub": "Failures followed", "icon": "pin", "with": "example"},
            {"label": "Good pins", "sub": "Same parts passed", "icon": "check", "with": "example"}]}},
    "p10": {"type": "ladder", "top": "STRONGEST", "bottom": "WEAKEST", "items": [
        {"label": "Keyed fixture, interlock", "icon": "key", "with": 1},
        {"label": "Presence sensor", "icon": "sensor", "with": 1},
        {"label": "Independent escape check", "icon": "search", "with": 2},
        {"label": "Retraining, reminders", "icon": "warning", "tone": "bad", "with": "example"}]},
    "p11": {"type": "icons", "items": [
        {"label": "Known-good", "icon": "check", "tone": "good", "with": 1},
        {"label": "Known-bad", "icon": "cross", "tone": "bad", "with": 1},
        {"label": "Boundary samples", "icon": "scale", "with": 1},
        {"label": "Recurrence and yield", "icon": "chartUp", "with": 2}],
        "then": {"type": "doc", "with": "example", "items": [
            {"label": "Closure rule · Line 2", "icon": "label", "with": "example"},
            {"label": "Zero repeats in 10 production days", "icon": "calendar", "with": "example"},
            {"label": "Challenge tests passed", "icon": "test", "with": "example"},
            {"label": "Every suspect unit accounted for", "icon": "count", "with": "example"},
            {"label": "Quality signs it off", "icon": "person", "with": "example"}]}},
    "p12": {"type": "icons", "items": [
        {"label": "Speed and results", "icon": "clock", "with": 0},
        {"label": "Leading: fast containment", "icon": "shield", "with": 1},
        {"label": "Lagging: defects, repeats", "icon": "chartDown", "with": 2},
        {"label": "Stable definitions", "icon": "scale", "with": 3}],
        "then": {"type": "compare", "before": {"label": "Before", "value": 50}, "after": {"label": "After", "value": 15},
                 "unit": "charging defects, same volume", "note": "A 70% drop · 4-month payback", "with": "example"}},
    "p13": {"type": "flow", "items": [
        {"label": "Phone or tester?", "icon": "search", "with": 0},
        {"label": "Second tester: still failed", "icon": "test", "with": 1},
        {"label": "Worn assembly-fixture pin, no replacement interval", "icon": "pin", "tone": "bad", "with": 2},
        {"label": "New pins, life limits, setup check", "icon": "check", "tone": "good", "with": 3}]},
    "p14": {"type": "icons", "items": [
        {"label": "Set-top box", "sub": "HDMI, firmware, tester", "icon": "chip", "with": 1},
        {"label": "Audio device", "sub": "Kit, sequence, scans", "icon": "wave", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Kit skipped the remote", "icon": "tray", "tone": "bad", "with": "example"},
            {"label": "Carton closed, no remote scan", "icon": "box", "tone": "bad", "with": "example"},
            {"label": "Spread the proven fix", "icon": "sequence", "tone": "good", "with": 3}]}},
    "p15": {"type": "timeline", "items": [
        {"label": "Triggers, roles, templates", "sub": "Days 1–30", "icon": "clipboard", "with": 1},
        {"label": "Investigate, test hypotheses", "sub": "31–60", "icon": "search", "with": 2},
        {"label": "Challenge, update, spread", "sub": "61–90", "icon": "chartUp", "with": 3}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p07",
        "question": "Final test didn't detect a half-seated battery connector. What kind of cause is that?",
        "options": ["Occurrence cause", "Escape cause", "System cause"],
        "correct": 1,
        "explanation": "The defect was made earlier (occurrence). The escape cause explains why the detection "
                       "barrier — here, final test — didn't catch it.",
        "q_script": "快速检查。 终测没有发现电池连接器只插进一半。 这属于哪种原因？ 想几秒钟。",
        "a_script": "这是流出原因。 缺陷在更早的时候就产生了。 流出原因解释了我们的检查为什么没发现它。",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "30 cartons got wrong labels and someone says “operator error”. What should the team do "
                    "FIRST?",
        "options": ["Retrain the operator and close it", "Contain suspect cartons, then ask why the process allowed it",
                    "Put a reminder sign at packing"],
        "correct": 1,
        "explanation": "Contain first, then find why the process allowed a wrong label at all. Retraining or a "
                       "sign relies on memory, so it rarely stops a repeat.",
        "q_script": "再来一题， 这是个情景题。 三十个纸箱贴错了标签， 有人说是操作员失误。 团队首先该做什么？ 好好想一想。",
        "a_script": "先遏制可疑的纸箱。 然后问流程为什么会允许贴错标签。 重新培训或贴告示靠的是记忆， 很少能防止再发生。",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
