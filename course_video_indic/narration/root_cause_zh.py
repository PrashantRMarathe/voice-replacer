"""root_cause in Chinese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Chinese neural female voice (zh-CN-XiaoxiaoNeural).

  bash tools/build_hindi.sh root_cause_zh --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "rc_zh"
NAME = "root_cause_zh"
LANG = "zh"
VOICE = "zh-CN-XiaoxiaoNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Chinese script for the voice. Longest first.
SPOKEN = {
    "Root Cause Analysis": "根本原因分析",
    "Skill Training Matrix": "技能培训矩阵",
    "Poka Yoke": "防错",
    "Ishikawa": "石川",
    "Pareto": "帕累托",
    "5W2H": "5W2H",
    "QRQC": "QRQC",
    "FMEA": "FMEA",
    "RCA": "RCA",
    "DOE": "DOE",
    "MES": "MES",
    "SOP": "SOP",
    "SKU": "SKU",
    "AOI": "AOI",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "一个上午， 三十六台相机没通过对焦测试。 不到一小时， 三个人给出了三种答案。 夹具问题。 镜头问题。 测试仪问题。 谁是对的？ 这节课你会学习根本原因分析。 你会看到， "
    "如何从症状找到能证明的原因， 并彻底杜绝它。 我们跟着拉克希米， 她是相机厂的质量工程师， 看她如何找到答案。"
)
OUTRO_SCRIPT = (
    "所以记住三件事。 清晰地定义问题， 并先保护你的客户。 在测试证明之前， 把每个原因都当作假设。 既要解决为什么发生， 也要解决为什么流出。 这是你本周的行动。 "
    "选一个已关闭的问题， 看看它的根本原因是否真的测试过。 完成这节课， 你做得很好。 下一课你会学习技能培训矩阵。"
)

# One story thread: Lakshmi's network-camera plant. Line 3: 36 of 1,200 units fail
# focus after the 10:00 changeover (3.0% vs 0.5% baseline); Line 2 has no failures.
# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What RCA Is",
        "points": [("Symptom: what you observe", "症状是你观察到的现象"),
                   ("Mechanism: how it happened", "机理是问题如何发生"),
                   ("Root cause: controllable, with evidence", "根本原因是你能控制的条件")],
        "example": "Blurry image = the symptom. A wrong spacer might be the cause — not confirmed until it's "
                   "tested.",
        "example_cue": "在拉克希米的线上",
        "script": "核心思路是这样的。 根本原因分析， 是基于证据， 调查问题为什么发生。 它把三样东西分开。 症状是你观察到的现象。 机理是问题如何发生。 根本原因是你能控制的条件， "
                  "并有证据支持。 在拉克希米的线上， 图像模糊是症状。 垫片用错可能是原因。 但没经过测试， 什么都不算确认。 它处在什么位置？",
    },
    {
        "key": "p02", "num": 2, "title": "RCA in the Quality System",
        "points": [("Detect a deviation", "首先你要发现偏差"),
                   ("Contain to protect the customer", "然后遏制它"),
                   ("Investigate with real data", "接着用真实数据调查"),
                   ("Correct, then verify over time", "纠正已验证的原因")],
        "example": "A successful sort protects the customer — it doesn't prove the cause is gone.",
        "example_cue": "成功的全检挑选能保护客户",
        "script": "RCA是闭环中的一环。 首先你要发现偏差。 然后遏制它， 保护你的客户。 接着用真实数据调查。 纠正已验证的原因， 并长期验证结果。 它与QRQC、 FMEA、 "
                  "控制计划和防错并行。 还有一个关键点。 成功的全检挑选能保护客户。 但这能证明原因消除了吗？ 完全不能。",
    },
    {
        "key": "p03", "num": 3, "title": "Define: 5W2H & Is / Is Not",
        "points": [("Sharp, measurable problem", "都始于一个清晰可衡量的问题"),
                   ("5W2H captures the facts", "用5W2H记录事实"),
                   ("Is / Is Not: where it occurs, and doesn't", "叫做是与不是")],
        "example": "Line 3: 36 of 1,200 cameras failed focus after the 10:00 changeover. Line 2, another "
                   "fixture: none.",
        "example_cue": "拉克希米的问题描述很清楚",
        "script": "每个好的RCA， 都始于一个清晰可衡量的问题。 用5W2H记录事实。 再加上一个有力的对比， 叫做是与不是。 问题在哪里出现， 又在哪里没出现？ 拉克希米的问题描述很清楚。 "
                  "在三号线， 一千二百台相机中， 有三十六台对焦不合格。 它从十点的换型后开始。 二号线用的是另一种夹具， 一台都没有。 这个对比告诉你什么？",
    },
    {
        "key": "p04", "num": 4, "title": "Evidence & Traceability",
        "points": [("Gather evidence before changing settings", "但先收集证据"),
                   ("Keep failed and known-good samples", "保留不良品和已知良品样本"),
                   ("Pull MES records, test logs, alarms", "调出MES记录"),
                   ("Record every recent change", "记录最近的每一项变更"),
                   ("Check gauge calibration", "先确认量具已校准")],
        "example": "Lakshmi bagged ten failed and ten good cameras before anyone touched the fixture.",
        "example_cue": "拉克希米封存了十台不良和十台良品",
        "script": "它指向了换型。 但先收集证据， 在任何人改设置之前。 保留不良品和已知良品样本。 调出MES记录、 测试日志和设备报警。 记录最近的每一项变更， 包括工装和固件， "
                  "配方和物料批次。 在相信细小差异之前， 先确认量具已校准。 拉克希米封存了十台不良和十台良品。 别的工程师， 能根据你的证据重复你的发现吗？",
    },
    {
        "key": "p05", "num": 5, "title": "Pareto: Pick Your Battle",
        "points": [("Rank by count, cost or risk", "把缺陷类型按数量"),
                   ("Sort and add the running %", "把它们排好序"),
                   ("Split the top one by shift, station, supplier", "然后把第一名按班次工位或供应商拆开"),
                   ("Severe risks jump the queue", "严重的安全或客户风险")],
        "example": "Wrong PCB 40 · missing screw 25 · focus 20 · label 10 · other 5 → top three = 85%.",
        "example_cue": "在拉克希米的线上",
        "script": "面对很多问题时， 帕累托帮你做选择。 把缺陷类型按数量、 成本或风险排名。 把它们排好序， 再累加百分比。 往往少数原因造成大部分损失。 在拉克希米的线上， "
                  "三类缺陷占了百分之八十五。 然后把第一名按班次工位或供应商拆开。 但有一个警告。 严重的安全或客户风险， 不管排第几， 都要优先处理。 那么怎么深入挖掘？",
    },
    {
        "key": "p06", "num": 6, "title": "5 Why: Test the Chain",
        "points": [("Five isn't a rule", "五次不是规定"),
                   ("Evidence for every link", "每一环都需要证据"),
                   ("Branch when there's more than one cause", "有多个原因时就分支"),
                   ("Never stop at 'operator error'", "绝不要停在操作员失误")],
        "example": "Missing screw → cycle finished without confirming it → torque signal not linked to MES.",
        "example_cue": "举个漏装螺丝的例子",
        "script": "可以连问五次为什么， 但把它当成一串要核实的论断。 五次不是规定。 每一环都需要证据。 有多个原因时就分支。 绝不要停在操作员失误， 或缺乏培训上。 要问工作设计中， "
                  "是什么允许它发生。 举个漏装螺丝的例子。 工位没确认螺丝， 就让循环完成了。 这是为什么？ 扭矩信号没有接入MES。 说得通的故事不是证据。 你查过日志了吗？",
    },
    {
        "key": "p07", "num": 7, "title": "Fishbone & the 6M",
        "points": [("Fishbone = Ishikawa diagram", "鱼骨图也叫石川图"),
                   ("People · machine · method", "包括人员、 机器和方法"),
                   ("Material · measurement · environment", "还有物料、 测量和环境"),
                   ("It doesn't prove which cause is true", "鱼骨图证明不了哪个原因是真的")],
        "example": "Lakshmi's fishbone: fixture wear, wrong recipe, lens tolerance, tester repeatability, "
                   "handling, heat.",
        "example_cue": "拉克希米的团队把它填好了",
        "script": "鱼骨图也叫石川图， 用来整理你的想法。 它有六根主骨。 包括人员、 机器和方法， 还有物料、 测量和环境。 拉克希米的团队把它填好了。 夹具磨损、 配方错误、 镜头公差、 "
                  "测试仪重复性、 搬运和高温。 这是一份很好的嫌疑清单。 但关键点在这里。 鱼骨图证明不了哪个原因是真的。 对每一根骨， 你都要写出能证实或排除它的测试。 什么发生了变化？",
    },
    {
        "key": "p08", "num": 8, "title": "Change Analysis & Fault Trees",
        "points": [("Change analysis: failing vs last stable", "这就是变更分析"),
                   ("Fault tree: work back with AND / OR", "就用故障树分析"),
                   ("Together ≠ cause", "两件事同时发生")],
        "example": "No picture escapes only if the firmware is wrong AND the interlock is missing.",
        "example_cue": "录像机无图像却流到客户手里",
        "script": "这就是变更分析。 你把失效状态和最后一次稳定状态对比， 列出中间的每一项变更。 对于复杂问题， 就用故障树分析。 它从失效倒推， 使用与或逻辑。 录像机无图像却流到客户手里， "
                  "前提是固件错误， 并且缺少联锁。 但要小心。 两件事同时发生， 不代表一个导致了另一个。 那么怎么证明呢？",
    },
    {
        "key": "p09", "num": 9, "title": "Test Your Hypothesis",
        "points": [("Write a prediction", "先写下一个预测"),
                   ("One factor at a time, or a DOE", "一次只改变一个因素"),
                   ("Enough samples, repeated", "用足够的样本"),
                   ("Check the gauge first", "而且她先检查了量具")],
        "example": "Approved vs suspect spacers, with the same camera, recipe and room.",
        "example_cue": "拉克希米对比了合格垫片和可疑垫片",
        "script": "先写下一个预测。 如果垫片有问题， 对焦不良就应该增加。 然后去测试。 一次只改变一个因素， 或者在因素相互影响时， 使用计划好的实验， 叫做DOE。 用足够的样本， "
                  "并重复试验。 拉克希米对比了合格垫片和可疑垫片， 用的是同一台相机， 同一配方和同一房间。 而且她先检查了量具。 如果测量本身波动很大， 真实的差异也会被掩盖。 "
                  "准备好看对策了吗？",
    },
    {
        "key": "p10", "num": 10, "title": "Contain vs Correct vs Prevent",
        "points": [("Contain: protect the customer now", "遏制措施现在保护你的客户"),
                   ("Correct: remove the verified cause", "纠正措施消除已验证的原因"),
                   ("Prevent: spread to similar lines", "而预防措施把经验推广到类似的线"),
                   ("Fix the escape cause too", "流出原因也要解决")],
        "example": "Wrong board: scan the held stock → add an MES match → copy it to other variants.",
        "example_cue": "对于装错的电路板",
        "script": "把三种措施分开。 遏制措施现在保护你的客户。 纠正措施消除已验证的原因。 而预防措施把经验推广到类似的线。 流出原因也要解决， 用联锁或在位检测。 对于装错的电路板， "
                  "你要扫描隔离的库存。 然后加上MES匹配， 并复制到其他型号。 一条规则。 绝不能因为已经下单整改， 就放行隔离的库存。 怎样让效果持久？",
    },
    {
        "key": "p11", "num": 11, "title": "Link to FMEA & Poka Yoke",
        "points": [("Link each cause to a failure mode", "把每个已确认的原因"),
                   ("Update the control plan", "更新控制计划"),
                   ("Validate Poka Yoke: good, bad, borderline", "验证每个Poka"),
                   ("Update SOP, training, audits", "然后更新SOP")],
        "example": "Ask: does the new control prevent the error, detect it, or only make it visible?",
        "example_cue": "新的控制是预防错误",
        "script": "把学到的东西反馈到体系里。 把每个已确认的原因， 关联到FMEA里的失效模式， 并重新评估风险。 更新控制计划， 写明方法、 反应和负责人。 用已知良品、 已知不良品和临界品， "
                  "验证每个Poka Yoke。 然后更新SOP， 培训和审核问题。 问自己一个问题。 新的控制是预防错误， 检出错误， 还是只让它变得可见？",
    },
    {
        "key": "p12", "num": 12, "title": "RCA Metrics",
        "points": [("Don't count closed forms as success", "不要因为表格关闭了"),
                   ("Defect rate ≠ first pass yield", "跟踪缺陷率和一次合格率"),
                   ("Track repeats after closure", "跟踪问题关闭后的复发频率"),
                   ("Cost and payback", "它要花多少钱")],
        "example": "60 → 12 defects per 20,000: an 80% cut. ₹90,000 control saving ₹15,000/month = 6-month "
                   "payback.",
        "example_cue": "一个能减少百分之八十缺陷的控制",
        "script": "既要衡量调查的质量， 也要衡量它们的业务影响。 不要因为表格关闭了， 就宣布成功。 跟踪缺陷率和一次合格率， 但千万别把两者混淆。 跟踪问题关闭后的复发频率。 "
                  "一个能减少百分之八十缺陷的控制， 听起来很棒。 它要花多少钱， 多快能回本？ 拉克希米的六个月就回本了。 现在来看她的完整案例。",
    },
    {
        "key": "p13", "num": 13, "title": "Case Study: Focus Failure",
        "points": [("Held every camera since the last good first-off", "拉克希米隔离了每一台相机"),
                   ("Four suspects: spacer, recipe, seating, tester", "她的团队列出四个嫌疑"),
                   ("Measured, compared logs, cross-over test", "他们测量了垫片"),
                   ("Keyed spacer + fixture scan linked to recipe", "对策是带定位键的垫片")],
        "example": "Swapping spacers moved the failures. Swapping testers didn't. That was the proof.",
        "example_cue": "互换垫片后不良跟着走",
        "script": "拉克希米隔离了每一台相机， 从上次验证合格的首件算起。 她的团队列出四个嫌疑。 垫片厚度、 配方不匹配、 镜头安装和测试仪漂移。 他们测量了垫片， 对比了日志， "
                  "并做了交叉互换测试。 互换垫片后不良跟着走。 互换测试仪却没有变化。 现在他们有了证据。 对策是带定位键的垫片， 以及与配方联动的夹具扫描。 你会需要哪些证据？",
    },
    {
        "key": "p14", "num": 14, "title": "Two More Cases: SMT & Label",
        "points": [("Board line: wrong component placed", "在电路板线上"),
                   ("Fix: feeder interlock against the BOM", "对策是按物料表做供料器联锁"),
                   ("Packing: carton label ≠ device", "在包装环节"),
                   ("Fix: box can't close until all match", "那个对策让箱子无法封箱")],
        "example": "Both fixes were challenge-tested before closure.",
        "example_cue": "两个对策都做了挑战测试",
        "script": "还有两个更短的案例， 规律相同。 在电路板线上， 贴错了一个元件。 团队对比了物料表、 供料器设置、 料盘条码和AOI图像。 对策是按物料表做供料器联锁。 在包装环节， "
                  "箱子标签和设备不符。 那个对策让箱子无法封箱， 直到序列号、 SKU和标签全部一致。 两个对策都做了挑战测试。 你能证明每台可疑产品都找到了吗？",
    },
    {
        "key": "p15", "num": 15, "title": "90-Day Deployment",
        "points": [("Days 1–30: triggers, roles, forms, pilots", "在前三十天"),
                   ("Days 31–60: train, investigate", "在接下来的三十天"),
                   ("Days 61–90: audit, update FMEA, expand", "在最后三十天"),
                   ("Closure: reconciled, verified, tested", "关闭任何问题之前")],
        "example": "Make RCA a routine, not a one-time workshop.",
        "example_cue": "让RCA成为日常工作",
        "script": "让RCA成为日常工作， 而不是一次性的研讨会。 在前三十天， 确定触发条件和角色， 表格和试点区域。 在接下来的三十天， 培训团队， 开展真实的调查。 在最后三十天， "
                  "审核结果， 更新FMEA和控制计划， 然后推广。 关闭任何问题之前， 先检查一遍。 遏制数量对得上吗？ 原因验证了吗， 措施测试了吗？ 证明原因， 然后预防它。",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "flow", "items": [
        {"label": "Symptom", "sub": "A blurry image", "icon": "camera", "tone": "bad"},
        {"label": "Mechanism", "sub": "How it happened", "icon": "gear"},
        {"label": "Root cause", "sub": "A wrong spacer? Test it first", "icon": "search"}]},
    "p02": {"type": "flow", "items": [
        {"label": "Detect", "icon": "sensor"}, {"label": "Contain", "icon": "lock"},
        {"label": "Investigate with data", "icon": "search"},
        {"label": "Correct, verify over time", "icon": "check", "tone": "good"}]},
    "p03": {"type": "compare", "before": {"label": "Line 3", "value": 36}, "after": {"label": "Line 2", "value": 0},
            "unit": "focus failures after the changeover (Line 2 has another fixture)",
            "note": "Is / Is Not points at the fixture", "with": "example"},
    "p04": {"type": "icons", "items": [
        {"label": "Evidence first", "icon": "search"}, {"label": "Failed + good samples", "icon": "box"},
        {"label": "Logs and alarms", "icon": "clipboard"}, {"label": "Recent changes", "icon": "sequence"},
        {"label": "Calibration", "icon": "scale"}]},
    "p05": {"type": "bars", "label": "", "note": "Top three = 85% of defects", "items": [
        {"label": "Wrong PCB", "value": 40, "tone": "bad", "with": "example"},
        {"label": "Missing screw", "value": 25, "tone": "bad", "with": "example"},
        {"label": "Focus", "value": 20, "tone": "bad", "with": "example"},
        {"label": "Label", "value": 10, "with": "example"},
        {"label": "Other", "value": 5, "with": "example"}]},
    "p06": {"type": "icons", "items": [
        {"label": "Five isn't a rule", "icon": "count"}, {"label": "Evidence per link", "icon": "search"},
        {"label": "Branch when needed", "icon": "sequence"}, {"label": "Never 'operator error'", "icon": "cross", "tone": "bad"}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "A missing screw", "icon": "screw", "tone": "bad", "with": "example"},
            {"label": "Why? The cycle finished anyway", "icon": "sequence", "with": "example"},
            {"label": "Why? Torque not linked to MES", "icon": "chip", "with": "example"}]}},
    "p07": {"type": "icons", "items": [
        {"label": "People", "sub": "Handling", "icon": "person", "with": 1},
        {"label": "Machine", "sub": "Fixture wear", "icon": "gear", "with": 1},
        {"label": "Method", "sub": "Wrong recipe", "icon": "clipboard", "with": 1},
        {"label": "Material", "sub": "Lens tolerance", "icon": "box", "with": 2},
        {"label": "Measurement", "sub": "Tester repeatability", "icon": "scale", "with": 2},
        {"label": "Environment", "sub": "Heat", "icon": "wave", "with": 2}]},
    "p08": {"type": "icons", "items": [
        {"label": "Change analysis", "sub": "Failing vs last stable", "icon": "sequence", "with": 0},
        {"label": "Fault tree", "sub": "AND / OR, worked backward", "icon": "gear", "with": 1}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Firmware is wrong", "icon": "chip", "tone": "bad", "with": "example"},
            {"label": "AND the interlock is missing", "icon": "lock", "tone": "bad", "with": "example"},
            {"label": "A no-picture unit escapes", "icon": "box", "tone": "bad", "with": "example"}]}},
    "p09": {"type": "icons", "items": [
        {"label": "Write a prediction", "icon": "clipboard"}, {"label": "One factor, or a DOE", "icon": "gear"},
        {"label": "Enough samples", "icon": "stack"}, {"label": "Check the gauge", "icon": "scale"}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Suspect spacer", "sub": "Same camera, recipe, room", "icon": "shape"},
            {"label": "Approved spacer", "sub": "Same camera, recipe, room", "icon": "shape"}]}},
    "p10": {"type": "flow", "items": [
        {"label": "Contain", "sub": "Scan the held stock", "icon": "lock"},
        {"label": "Correct", "sub": "Add an MES match", "icon": "barcode"},
        {"label": "Prevent", "sub": "Copy it to other variants", "icon": "sequence", "tone": "good"}]},
    "p11": {"type": "icons", "items": [
        {"label": "FMEA", "icon": "clipboard"}, {"label": "Control plan", "icon": "shield"},
        {"label": "Validate Poka Yoke", "icon": "test"}, {"label": "SOP, training, audits", "icon": "person"}],
        "then": {"type": "ladder", "top": "BEST", "bottom": "WEAKEST", "with": "example", "items": [
            {"label": "Prevents the error", "icon": "key", "with": "example"},
            {"label": "Detects it", "icon": "sensor", "with": "example"},
            {"label": "Only makes it visible", "icon": "search", "with": "example"}]}},
    "p12": {"type": "icons", "items": [
        {"label": "Closed form ≠ success", "icon": "cross", "tone": "bad"},
        {"label": "Defect rate vs FPY", "icon": "chartUp"},
        {"label": "Repeats after closure", "icon": "sequence"}, {"label": "Cost and payback", "icon": "calendar"}],
        "then": {"type": "compare", "before": {"label": "Before", "value": 60}, "after": {"label": "After", "value": 12},
                 "unit": "defects per 20,000 cameras", "note": "80% fewer, 6-month payback", "with": "example"}},
    "p13": {"type": "flow", "items": [
        {"label": "Hold since the last good first-off", "icon": "lock"},
        {"label": "Four suspects listed", "icon": "search"},
        {"label": "Cross-over test", "sub": "Spacers moved it; testers didn't", "icon": "test"},
        {"label": "Keyed spacer + fixture scan", "icon": "key", "tone": "good"}]},
    "p14": {"type": "icons", "items": [
        {"label": "Wrong component", "sub": "Board line", "icon": "chip", "tone": "bad"},
        {"label": "Feeder interlock", "sub": "Checked against the BOM", "icon": "lock", "tone": "good"},
        {"label": "Label ≠ device", "sub": "Packing", "icon": "label", "tone": "bad"},
        {"label": "Box can't close", "sub": "Until all three match", "icon": "box", "tone": "good"}]},
    "p15": {"type": "timeline", "items": [
        {"label": "Triggers, roles, forms, pilots", "sub": "Days 1–30", "icon": "clipboard", "with": 0},
        {"label": "Train, run real investigations", "sub": "31–60", "icon": "person", "with": 1},
        {"label": "Audit, update FMEA, expand", "sub": "61–90", "icon": "chartUp", "with": 2}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p07",
        "question": "A team's fishbone diagram lists six possible causes. What does it prove?",
        "options": ["The biggest branch is the root cause", "Nothing yet — each cause must be tested",
                    "All six causes are true"],
        "correct": 1,
        "explanation": "A fishbone organizes hypotheses. It proves nothing until each candidate is confirmed or "
                       "rejected by a test.",
        "q_script": "快速检查。 一个团队的鱼骨图列出了六个可能原因。 它证明了什么？ 给你几秒钟。",
        "a_script": "还什么都没证明。 鱼骨图是一份假设清单。 每一个都必须先测试， 才能称为原因。",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "A wrong-PCB defect is found. The new MES interlock has been ordered but isn't installed. "
                    "Can the held WIP be released?",
        "options": ["Yes — the fix is on its way", "No — release only after screening and authorized disposition",
                    "Yes, if the operator is retrained", "Yes, if the next shift is told"],
        "correct": 1,
        "explanation": "Ordering a fix doesn't protect the customer. Held stock is released only after it's "
                       "screened and dispositioned through the Quality process.",
        "q_script": "再来一题， 这次是个情景。 发现了一个装错电路板的缺陷。 新的联锁已经下单， 但还没安装。 隔离的库存能放行吗？ 想一想。",
        "a_script": "不能放行。 只有在筛选之后， 并经过授权决定， 才能放行。 下单整改并不能保护你的客户。",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
