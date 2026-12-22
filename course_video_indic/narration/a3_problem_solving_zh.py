"""a3_problem_solving in Chinese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Chinese neural female voice (zh-CN-XiaoxiaoNeural).

  bash tools/build_hindi.sh a3_problem_solving_zh --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "a3_zh"
NAME = "a3_problem_solving_zh"
LANG = "zh"
VOICE = "zh-CN-XiaoxiaoNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Chinese script for the voice. Longest first.
SPOKEN = {
    "Burn Down Chart": "燃尽图",
    "Five Whys": "五个为什么",
    "Ishikawa": "石川",
    "Genbutsu": "现物",
    "Genjitsu": "现实",
    "Pareto": "帕累托",
    "Gemba": "现场",
    "PDCA": "PDCA",
    "MES": "MES",
    "SOP": "SOP",
    "A3": "A3",
    "3G": "3G",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "四周内， 有五百七十六台服务器首次开机测试失败。 第一个提出的办法？ 再加两名检验员。 是不是很眼熟？ 这节课， 你会学习A3问题解决。 你会看到如何在一页纸上讲清整个问题， "
    "从真实差距到验证过的对策。 我们跟着卡尔蒂克， 他是服务器装配线的测试工程师， 看他写第一份A3。"
)
OUTRO_SCRIPT = (
    "所以， 记住三点。 从可测量的差距开始， 绝不从原因或方案开始。 去现场看， 每个原因都要用证据证明。 只把试点真正证明的东西标准化。 这是你本周的行动。 "
    "选一个反复出现的问题， 在A3纸上写出问题描述。 完成这节课， 做得很好。 下一课， 你会学习燃尽图， 按时间跟踪工作进度。"
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What an A3 Is",
        "points": [("Named after the A3 paper size", "A3得名于一种纸张尺寸"),
                   ("The whole problem story on one page", "它在一页纸上讲清整个问题"),
                   ("Define, find causes, test, sustain", "你要定义问题"),
                   ("Visual, and built as a team", "它是可视化的")],
        "example": "Karthik's report said “operators are careless”. His manager handed back one blank A3 "
                   "sheet.",
        "example_cue": "他的报告写着操作员粗心",
        "script": "A3得名于一种纸张尺寸。 它在一页纸上讲清整个问题。 你要定义问题， 找出真正原因， 试验对策， 并固化成果。 它是可视化的， 要团队一起完成。 "
                  "卡尔蒂克第一次接触A3是这样的。 他的报告写着操作员粗心。 经理把报告退回， 附上一张空白A3纸。 那么， 什么才算真正的问题？",
    },
    {
        "key": "p02", "num": 2, "title": "Problems Are Gaps",
        "points": [("A problem is a measurable gap", "问题就是差距"),
                   ("Don't jump from complaint to solution", "A3让你不再从抱怨直接跳到方案"),
                   ("A gap can be measured and investigated", "差距可以测量")],
        "example": "“Operators are careless” is blame. “Boot failures rose to 4.8%” is a gap.",
        "example_cue": "比较两句话",
        "script": "关键思路是这样的。 问题就是差距， 是实际情况和所需标准之间的差距。 A3让你不再从抱怨直接跳到方案。 比较两句话。 操作员粗心， 这是指责。 开机失败率升到百分之四点八。 "
                  "这才是差距。 差距可以测量。 也可以调查。 你的现场最常听到哪一种？",
    },
    {
        "key": "p03", "num": 3, "title": "Where A3 Fits: PDCA",
        "points": [("Problems that keep coming back", "用于反复出现的问题"),
                   ("Problems teams must solve together", "生产、 质量和工程要一起解决问题时"),
                   ("Built on Plan · Do · Check · Act", "它的底层遵循PDCA")],
        "example": "Karthik's boot failures: repeated, costly and cross-functional.",
        "example_cue": "卡尔蒂克的开机失败正好适合",
        "script": "A3用在哪里？ 用于反复出现的问题。 重复缺陷、 停机、 缺料和产量未达标， 都很适合。 生产、 质量和工程要一起解决问题时， 它最有用。 它的底层遵循PDCA。 先计划， "
                  "再做小范围试点。 对照目标检查结果。 然后行动， 标准化或重新思考。 卡尔蒂克的开机失败正好适合。 那你的纸上要写什么？",
    },
    {
        "key": "p04", "num": 4, "title": "Anatomy of an A3",
        "points": [("Left: background, current condition, target", "左边讲问题的来龙去脉"),
                   ("Root-cause analysis: why the gap exists", "根本原因分析解释差距为何存在"),
                   ("Right: countermeasures, plan, follow-up", "右边转向行动"),
                   ("Each panel answers one question", "每个栏目回答一个问题")],
        "example": "Karthik's sheet: seven panels, one page, read left to right.",
        "example_cue": "卡尔蒂克的纸上有七个栏目",
        "script": "想象这张纸。 左边讲问题的来龙去脉。 背景说明为什么现在重要。 现状显示实际发生了什么。 目标说明要什么结果， 何时达成。 根本原因分析解释差距为何存在。 右边转向行动， "
                  "包括对策、 计划和跟进。 每个栏目回答一个问题。 卡尔蒂克的纸上有七个栏目， 从左往右读。 你能说出每栏背后的问题吗？",
    },
    {
        "key": "p05", "num": 5, "title": "The Problem Statement",
        "points": [("Name the gap, never a cause", "好的问题描述要点明差距"),
                   ("Line · product · period · measure", "写明产线、 产品、 时间段和指标"),
                   ("Clear denominator, same definitions", "用一个清楚的分母和统一的定义"),
                   ("No blame, no solution", "没有指责， 也没有方案")],
        "example": "Line 2, last month: 4.8% of 12,000 servers failed first boot test, vs a 1.5% reference.",
        "example_cue": "这是卡尔蒂克的版本",
        "script": "现在， 讲最难写好的一栏。 好的问题描述要点明差距， 但绝不断言原因。 写明产线、 产品、 时间段和指标。 用一个清楚的分母和统一的定义。 这是卡尔蒂克的版本。 过去一个月， "
                  "二号线首次开机测试失败率平均百分之四点八。 基准是百分之一点五， 共一万二千台服务器。 注意少了什么吗？ 没有指责， 也没有方案。",
    },
    {
        "key": "p06", "num": 6, "title": "Go and See: the 3G",
        "points": [("Gemba: the real place", "现场是真实的地方"),
                   ("Genbutsu: the real things", "现物是真实的东西"),
                   ("Genjitsu: the real facts", "现实是真实的事实")],
        "example": "7 of 10 failed servers at the bench: a memory module sitting slightly raised.",
        "example_cue": "卡尔蒂克把十台失败的服务器搬上工作台",
        "script": "打开表格之前， 先去现场看。 精益称之为3G。 现场是真实的地方， 所以你要站到测试工位。 现物是真实的东西， 比如失败的服务器、 夹具和测试记录。 现实是真实的事实， "
                  "要亲自核实。 卡尔蒂克把十台失败的服务器搬上工作台。 其中七台， 内存条都微微翘起。 报告能让他看到这一点吗？",
    },
    {
        "key": "p07", "num": 7, "title": "Data You Can Trust",
        "points": [("One clear definition", "好数据从清楚的定义开始"),
                   ("Count unique units: retests can't hide failures", "为什么不重复计？"),
                   ("Check timestamps, serials, calibration", "时间戳对吗"),
                   ("Line log matches the MES", "产线记录")],
        "example": "First-pass failure rate = unique servers failing their first valid test ÷ unique servers "
                   "tested.",
        "example_cue": "一次通过失败率",
        "script": "好数据从清楚的定义开始。 卡尔蒂克的规则很简单。 一次通过失败率， 等于首次有效测试失败的服务器台数， 除以测试的服务器台数， 都不重复计。 为什么不重复计？ "
                  "因为复测会掩盖失败， 或把一台算两次。 然后检查数据本身。 时间戳对吗， 每个序列号都唯一吗？ 测试仪校准了吗？ 产线记录， 和MES一致吗？ 这样才能信任你的图表。",
    },
    {
        "key": "p08", "num": 8, "title": "Seeing the Gap",
        "points": [("Weekly trend: rising every week", "卡尔蒂克的每周趋势， 每周都在上升"),
                   ("About 400 extra failures", "多了近四百台"),
                   ("Pareto: sort failures by mode", "然后用帕累托图按失效模式分类")],
        "example": "Memory not detected: 288 of 576 failures, half of the total.",
        "example_cue": "内存未识别占了一半",
        "script": "图表显示了什么？ 卡尔蒂克的每周趋势， 每周都在上升。 到第四周， 达到百分之五点五。 按基准率， 大约应有一百八十台失败。 他却有五百七十六台。 多了近四百台。 "
                  "然后用帕累托图按失效模式分类。 内存未识别占了一半。 差距很清楚， 但这不能证明原因。 你会从哪里入手？",
    },
    {
        "key": "p09", "num": 9, "title": "Target & Scope",
        "points": [("Target: 2% or less within 6 weeks", "卡尔蒂克的目标很清楚"),
                   ("Guardrails: test time, retests, escapes", "还要加护栏指标"),
                   ("Scope: what's in, what's out", "然后确定范围")],
        "example": "Out of scope: loosening the test limits to look better.",
        "example_cue": "放宽测试限值不在范围内",
        "script": "接下来， 设定一个真能检验的目标。 卡尔蒂克的目标很清楚。 六周内， 把二号线首次开机测试失败率， 降到不超过百分之二。 还要加护栏指标， 比如测试时间、 复测率和漏出缺陷。 "
                  "确保你不是靠作弊达标。 然后确定范围。 二号线的内存故障在范围内。 放宽测试限值不在范围内。 你明白这为什么重要吗？",
    },
    {
        "key": "p10", "num": 10, "title": "Exploring Causes: Ishikawa",
        "points": [("Think broadly first", "用石川图广泛思考"),
                   ("Six M's: people, machine, method…", "它把可能原因分成六类"),
                   ("Every branch is a guess until checked", "每个分支在验证前都只是猜测")],
        "example": "Is insertion trained? Has the chassis changed? Does latching vary by lot?",
        "example_cue": "卡尔蒂克的团队在每一类里提问",
        "script": "那么， 差距为什么存在？ 首先， 用石川图广泛思考。 它把可能原因分成六类。 人、 机、 法、 料、 测、 环。 卡尔蒂克的团队在每一类里提问。 插装方法培训了吗？ "
                  "机箱变了吗？ 内存卡扣是否因批次而不同？ 但要小心。 每个分支在验证前都只是猜测。 那怎么缩小范围？",
    },
    {
        "key": "p11", "num": 11, "title": "Root Cause: Five Whys",
        "points": [("Ask why, step by step", "然后用五个为什么深挖"),
                   ("End at a process cause you can fix", "这是能解决的流程原因"),
                   ("A chain isn't proof: test it", "但因果链不等于证据")],
        "example": "Root cause: work instructions weren't reviewed when the chassis changed.",
        "example_cue": "换机箱时没有评审作业指导书",
        "script": "然后用五个为什么深挖。 服务器为什么开机测试失败？ 内存条没有插到位。 为什么？ 内存条没压到底， 卡扣就合上了。 为什么？ 新机箱留的空间小， 不好垂直按压。 "
                  "为什么方法没改？ 换机箱时没有评审作业指导书。 这是能解决的流程原因。 但因果链不等于证据。 卡尔蒂克斜着按内存条， 每次都出现故障。",
    },
    {
        "key": "p12", "num": 12, "title": "Countermeasures & Containment",
        "points": [("Break the verified cause", "选择能切断原因的对策"),
                   ("Judge: effect, risk, cost, sustain", "每项都按效果"),
                   ("Contain now, fix for good", "同时， 要做围堵")],
        "example": "Insertion guide · latch check · work-instruction review on every chassis change",
        "example_cue": "卡尔蒂克的团队选了三个",
        "script": "现在， 选择能切断原因的对策。 卡尔蒂克的团队选了三个。 一个插装导向件， 让内存条保持垂直。 服务器离开工位前检查卡扣。 每次换机箱都评审作业指导书。 每项都按效果、 风险、 "
                  "成本和维持难度来评估。 同时， 要做围堵。 可疑服务器被扣留复检。 围堵保护客户， 但它不是对策。",
    },
    {
        "key": "p13", "num": 13, "title": "Plan & Owners",
        "points": [("One owner, a due date, evidence", "所以计划要为每项行动写明一个负责人"),
                   ("Weeks 1–2: confirm cause, pilot", "测试工程在第一周确认原因"),
                   ("Weeks 3–4: update SOP, train every shift", "维修和生产要在第四周前"),
                   ("Weeks 5–6: verify the results", "质量部在第五、 六周验证结果")],
        "example": "Stuck? Escalate with the exact blocker and the decision you need.",
        "example_cue": "卡住了？",
        "script": "没有负责人的行动， 很少能落实。 所以计划要为每项行动写明一个负责人、 截止日期和证据。 测试工程在第一周确认原因。 工艺工程在第二周试点插装导向件。 维修和生产要在第四周前， "
                  "更新SOP， 培训每个班次。 质量部在第五、 六周验证结果。 卡住了？ 带着具体障碍上报。 那怎么知道它有效？",
    },
    {
        "key": "p14", "num": 14, "title": "Pilot & Check",
        "points": [("Same product mix as the baseline", "产品组合和基准相同"),
                   ("4.8% down to 1.6%: target met", "失败率降到百分之一点六"),
                   ("Guardrails checked too", "但他也检查了护栏指标"),
                   ("Missed? Revisit the cause, not the target", "如果没有")],
        "example": "Pilot: 48 failures in 3,000 servers = 1.6%.",
        "example_cue": "卡尔蒂克在三千台服务器上试点",
        "script": "试点是实验， 不是宣布。 卡尔蒂克在三千台服务器上试点， 产品组合和基准相同。 失败率降到百分之一点六。 目标达成。 但他也检查了护栏指标。 测试时间稳定， "
                  "其他失效模式也没增加。 每个班次都保持住了吗？ 是的。 如果没有， 你要重新分析原因， 绝不悄悄修改目标。",
    },
    {
        "key": "p15", "num": 15, "title": "Sustain & Your 30-Day A3",
        "points": [("Update SOP, checklist, training", "更新SOP"),
                   ("Shift-start check; review at 30/60/90 days", "每班开始时检查卡扣"),
                   ("Copy only to lines that truly match", "确认其他产线确实相同后"),
                   ("Your own A3 in 30 days", "现在轮到你了")],
        "example": "Days 1–5: one real problem, baseline at the gemba. Day 20: causes and pilot. Day 30: "
                   "present your A3.",
        "example_cue": "前五天",
        "script": "最后， 让新做法成为常规做法。 更新SOP、 检查表和培训。 每班开始时检查卡扣， 在第三十、 六十和九十天回顾趋势。 确认其他产线确实相同后， 才能推广。 现在轮到你了。 "
                  "前五天， 选一个真实问题， 到现场核实基准。 第二十天前， 验证原因并试点。 第三十天前， 汇报你的A3。",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "A3 paper size", "icon": "label", "with": 0},
        {"label": "One-page story", "icon": "clipboard", "with": 1},
        {"label": "Causes, tests, results", "icon": "search", "with": 2},
        {"label": "Built as a team", "icon": "person", "with": 3}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "“Operators are careless”", "sub": "Karthik's first report", "icon": "cross", "tone": "bad", "with": "example"},
            {"label": "One blank A3 sheet", "sub": "His manager's answer", "icon": "clipboard", "tone": "good", "with": "example"}]}},
    "p02": {"type": "versus", "items": [
        {"label": "Blame", "sub": "“Operators are careless”", "icon": "person", "tone": "bad", "with": "example"},
        {"label": "Gap", "sub": "Boot failures up to 4.8%", "icon": "chartUp", "tone": "good", "with": "example"}]},
    "p03": {"type": "icons", "items": [
        {"label": "Repeated defects", "icon": "warning", "with": 0},
        {"label": "Downtime, shortages", "icon": "clock", "with": 0},
        {"label": "Cross-functional", "icon": "person", "with": 1}],
        "then": {"type": "flow", "with": 2, "items": [
            {"label": "Plan", "icon": "clipboard", "with": 2},
            {"label": "Do", "sub": "Small pilot", "icon": "wrench", "with": 2},
            {"label": "Check", "sub": "Against target", "icon": "search", "with": 2},
            {"label": "Act", "sub": "Standardize", "icon": "check", "tone": "good", "with": 2}]}},
    "p04": {"type": "doc", "items": [
        {"label": "Background · why now", "icon": "label", "with": 0},
        {"label": "Current condition · target", "icon": "chartUp", "with": 0},
        {"label": "Root cause · why the gap", "icon": "search", "with": 1},
        {"label": "Countermeasures · plan", "icon": "wrench", "with": 2},
        {"label": "Follow-up · did it work?", "icon": "check", "with": 2}]},
    "p05": {"type": "versus", "items": [
        {"label": "Weak", "sub": "“Quality is poor everywhere”", "icon": "cross", "tone": "bad", "with": 0},
        {"label": "Precise", "sub": "Line 2 · last month · 4.8% vs 1.5%", "icon": "check", "tone": "good", "with": "example"}]},
    "p06": {"type": "icons", "items": [
        {"label": "Gemba", "sub": "Real place", "icon": "walk", "with": 0},
        {"label": "Genbutsu", "sub": "Real things", "icon": "chip", "with": 1},
        {"label": "Genjitsu", "sub": "Real facts", "icon": "search", "with": 2}],
        "then": {"type": "stat", "value": 7, "suffix": " / 10", "icon": "chip", "label": "failed servers on the bench",
                 "unit": "a memory module sitting slightly raised", "with": "example"}},
    "p07": {"type": "flow", "items": [
        {"label": "Clear definition", "icon": "clipboard", "with": 0},
        {"label": "Unique servers", "icon": "count", "with": 1},
        {"label": "Timestamps, serials", "icon": "barcode", "with": 2},
        {"label": "Log matches MES", "icon": "check", "tone": "good", "with": 3}]},
    "p08": {"type": "bars", "label": "", "note": "First boot-test failures per 1,000 servers, by week", "items": [
        {"label": "W1", "value": 41, "with": 0},
        {"label": "W2", "value": 46, "with": 0},
        {"label": "W3", "value": 50, "with": 0},
        {"label": "W4", "value": 55, "tone": "bad", "with": 0}],
        "then": {"type": "bars", "label": "", "note": "Failure modes: 576 first-pass failures", "with": 2, "items": [
            {"label": "Memory", "value": 288, "tone": "bad", "with": 2},
            {"label": "Fan", "value": 144, "with": 2},
            {"label": "Network", "value": 86, "with": 2},
            {"label": "Other", "value": 58, "with": 2}]}},
    "p09": {"type": "icons", "items": [
        {"label": "Target", "sub": "≤ 2% in 6 weeks", "icon": "pin", "tone": "good", "with": 0},
        {"label": "Guardrails", "sub": "Test time, retests, escapes", "icon": "shield", "with": 1}],
        "then": {"type": "versus", "with": 2, "items": [
            {"label": "Out of scope", "sub": "Loosening test limits", "icon": "cross", "tone": "bad", "with": 2},
            {"label": "In scope", "sub": "Memory failures, Line 2", "icon": "check", "tone": "good", "with": 2}]}},
    "p10": {"type": "icons", "items": [
        {"label": "People", "icon": "person", "with": 1},
        {"label": "Machine", "icon": "gear", "with": 1},
        {"label": "Method", "icon": "clipboard", "with": 1},
        {"label": "Material", "icon": "box", "with": 1},
        {"label": "Measurement", "icon": "scale", "with": 1},
        {"label": "Environment", "icon": "wave", "with": 1}]},
    "p11": {"type": "steps", "items": [
        {"label": "Module not fully seated", "with": 0},
        {"label": "Latch closed too early", "with": 0},
        {"label": "Less room in new chassis", "with": 0},
        {"label": "Instructions not reviewed", "with": "example"}],
        "then": {"type": "stat", "value": 100, "suffix": "%", "icon": "test", "label": "fault reproduced",
                 "unit": "pressing modules at an angle", "with": 2}},
    "p12": {"type": "flow", "items": [
        {"label": "Insertion guide", "icon": "shape", "with": "example"},
        {"label": "Latch check", "icon": "sensor", "with": "example"},
        {"label": "Review on chassis change", "icon": "clipboard", "tone": "good", "with": "example"}],
        "then": {"type": "flow", "with": 2, "items": [
            {"label": "Containment", "sub": "Protects the customer now", "icon": "lock", "with": 2},
            {"label": "Countermeasure", "sub": "Removes the cause for good", "icon": "key", "tone": "good", "with": 2}]}},
    "p13": {"type": "timeline", "items": [
        {"label": "Confirm cause, pilot", "sub": "Weeks 1–2", "icon": "test", "with": 1},
        {"label": "Update SOP, train", "sub": "Weeks 3–4", "icon": "clipboard", "with": 2},
        {"label": "Verify results", "sub": "Weeks 5–6", "icon": "check", "tone": "good", "with": 3}]},
    "p14": {"type": "compare", "before": {"label": "Baseline", "value": 4.8}, "after": {"label": "Pilot", "value": 1.6},
            "decimals": 1, "suffix": "%", "unit": "servers failing first boot test",
            "note": "Target ≤ 2%: met", "with": 1},
    "p15": {"type": "timeline", "items": [
        {"label": "One real problem, baseline", "sub": "Days 1–5", "icon": "walk", "with": "example"},
        {"label": "Causes and pilot", "sub": "By day 20", "icon": "search", "with": "example"},
        {"label": "Present your A3", "sub": "Day 30", "icon": "clipboard", "tone": "good", "with": "example"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "Which is the best A3 problem statement?",
        "options": ["Operators are careless when fitting memory",
                    "Line 2 first boot-test failures averaged 4.8% vs 1.5% over 4 weeks",
                    "We need two more inspectors at test"],
        "correct": 1,
        "explanation": "It names the line, period and measure, with a reference, and claims no cause. The others "
                       "are a blame and a solution.",
        "q_script": "快速检查。 下面哪一个是最好的A3问题描述？ 想几秒钟。",
        "a_script": "是第二个。 它写明了产线、 时间段和指标， 也没有断言原因。 其他两个， 一个是指责， 一个是方案。",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "Karthik's pilot meets the target, but the retest rate doubles. What should he do?",
        "options": ["Standardize anyway: the target is met",
                    "Investigate the guardrail before standardizing",
                    "Raise the target to 3% to be safe"],
        "correct": 1,
        "explanation": "A guardrail moved, so the change may be hiding failures in retests instead of removing "
                       "them. Understand it before you standardize.",
        "q_script": "再来一题， 这次是个情景。 卡尔蒂克的试点达到了目标， 但复测率翻了一倍。 他该怎么办？ 想一想。",
        "a_script": "先调查， 再标准化。 护栏指标变了， 所以对策可能在掩盖失败， 而不是消除失败。",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
