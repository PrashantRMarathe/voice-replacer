"""fmea in Chinese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Chinese neural female voice (zh-CN-XiaoxiaoNeural).

  bash tools/build_hindi.sh fmea_zh --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "fm_zh"
NAME = "fmea_zh"
LANG = "zh"
VOICE = "zh-CN-XiaoxiaoNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Chinese script for the voice. Longest first.
SPOKEN = {
    "Gemba": "现场",
    "FMEA": "FMEA",
    "RPN": "RPN",
    "SOP": "SOP",
    "5G": "5G",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "六台户外无线电设备从安装点退回， 里面全是水。 其中两台， 密封垫缺失。 另外四台， 密封垫扭曲了。 每一台都通过了终检。 是不是很眼熟？ 这节课， 你会学习FMEA， "
    "也就是失效模式与影响分析。 你会看到如何在风险到达客户前找到它， 并先处理最大的风险。 我们跟着阿莎， 她是一家通信工厂的质量工程师。"
)
OUTRO_SCRIPT = (
    "好， 记住三件事。 建立清晰的链条， 从影响到失效模式， 再到你能控制的原因。 用证据打分， 绝不让数字代替判断。 优先预防， 并在重新打分前证明有效。 这是你本周的行动。 "
    "选一个关键步骤， 和团队写出它的失效链。 完成这节课， 做得很好。 接下来， 你会学习现场， 也就是真实的地方。"
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What FMEA Is",
        "points": [("How could it fail, and why?", "它问产品或过程可能怎样失效"),
                   ("What would the effect be?", "它问影响会是什么"),
                   ("Act before it reaches the customer", "然后你行动")],
        "example": "Asha's target: the housing gasket on an outdoor 5G small cell.",
        "example_cue": "阿莎的目标",
        "script": "FMEA是一种团队方法， 在失效发生前先思考。 它问产品或过程可能怎样失效， 为什么。 它问影响会是什么， 你现在有哪些控制。 然后你行动， 在失效到达客户之前。 "
                  "这是内建质量， 不是检验。 阿莎的目标， 是户外5G小基站的外壳密封垫。 那么， 你需要哪些词？",
    },
    {
        "key": "p02", "num": 2, "title": "The Key Words",
        "points": [("Failure mode: how it fails", "失效模式是要求怎样没达到"),
                   ("Effect: what the customer suffers", "影响是对下道工序或客户的后果"),
                   ("Cause: why it could happen", "原因是它为什么会发生"),
                   ("Control and action", "控制用来预防原因或探测失效")],
        "example": "Mode: gasket twisted. Effect: water inside. Cause: no seating check.",
        "example_cue": "对阿莎来说",
        "script": "学五个词。 失效模式是要求怎样没达到。 影响是对下道工序或客户的后果。 原因是它为什么会发生。 控制用来预防原因或探测失效。 行动则降低风险。 对阿莎来说， 模式是密封垫扭曲。 "
                  "影响是进水。 你能猜出原因吗？",
    },
    {
        "key": "p03", "num": 3, "title": "Types of FMEA",
        "points": [("System and design FMEA", "系统和设计层面"),
                   ("Process FMEA: manufacturing steps", "过程FMEA看你的制造步骤"),
                   ("Clear start and end boundaries", "划清边界")],
        "example": "Asha's scope: from gasket pick-up to the sealed, tested housing.",
        "example_cue": "阿莎的范围",
        "script": "类型有几种。 系统和设计层面， FMEA看产品及部件如何配合。 设备FMEA看设备。 过程FMEA看你的制造步骤， 多数精益团队用它。 划清边界， 工作才可控。 阿莎的范围， "
                  "从拿起密封垫， 到密封并测试好的外壳。 什么时候该做一个？",
    },
    {
        "key": "p04", "num": 4, "title": "When to Start or Update",
        "points": [("New product or process", "新产品或新过程"),
                   ("Any change: material, tool, layout", "任何变更后都要更新"),
                   ("After a complaint or escape", "客户投诉后也要更新")],
        "example": "Asha updated hers the day the six wet radios came back.",
        "example_cue": "阿莎在湿设备退回当天",
        "script": "新产品或新过程， 就要开始做一个。 任何变更后都要更新。 包括材料、 设备、 软件、 工装、 布局或方法。 客户投诉后也要更新， 或者发现某个控制失效时。 两年前的FMEA， "
                  "描述的是一个已不存在的工厂。 阿莎在湿设备退回当天， 就更新了她的。 谁来做？",
    },
    {
        "key": "p05", "num": 5, "title": "The Team and the Inputs",
        "points": [("A cross-functional team", "请来生产"),
                   ("加上资深操作工", "他们懂实际工作"),
                   ("Flow chart, data, work instructions", "输入资料也要带上"),
                   ("Visit the gemba before scoring", "先去现场")],
        "example": "At the gemba, Asha saw two gasket sizes sharing one bin.",
        "example_cue": "在现场时",
        "script": "请来生产、 工程、 质量、 维修和测试人员。 加上资深操作工， 他们懂实际工作。 输入资料也要带上。 过程流程图、 缺陷数据、 作业指导书和经验教训。 然后在打分前， "
                  "先去现场。 对比书面方法和实际情况。 在现场时， 阿莎看到两种尺寸的密封垫， 放在同一个料盒里。 你会记下什么？",
    },
    {
        "key": "p06", "num": 6, "title": "The Seven Steps",
        "points": [("Plan, structure, function", "规划范围"),
                   ("Failure analysis", "然后分析失效"),
                   ("Risk analysis", "评估风险"),
                   ("Optimize and document", "最后采取行动")],
        "example": "Asha's team: one requirement and one failure chain at a time.",
        "example_cue": "阿莎的团队一次只做一个要求",
        "script": "方法有七步。 规划范围， 梳理结构， 写出每步必须达到什么。 然后分析失效， 评估风险。 最后采取行动， 记录改了什么。 一条简单规则， 让会议不失控。 "
                  "阿莎的团队一次只做一个要求， 一条失效链。 那么， 好的要求是什么样？",
    },
    {
        "key": "p07", "num": 7, "title": "Write Clear Functions",
        "points": [("An action verb plus a requirement", "每个功能写成动词"),
                   ("Measurable, not vague", "要可测量")],
        "example": "Weak: “Fit gasket.” Strong: “Place the correct gasket fully in the groove, with no twist "
                   "or damage.”",
        "example_cue": "对比一下",
        "script": "每个功能写成动词， 加上一个可检查的要求。 要可测量， 不要含糊。 正确装配什么也没说明。 对比一下。 装密封垫。 或者， 把正确的密封垫完全装进槽里， 不扭曲， 无损伤。 "
                  "第二种准确告诉你它会怎样失效。 缺失、 尺寸错、 没装到位， 或扭曲。 你能这样改写自己的一个步骤吗？",
    },
    {
        "key": "p08", "num": 8, "title": "The Failure Chain",
        "points": [("Effect: water ingress, field failure", "影响是进水"),
                   ("Mode: gasket missing or twisted", "失效模式是密封垫缺失或扭曲"),
                   ("Cause: something you can control", "原因必须是你真正能控制的")],
        "example": "Cause: two gasket sizes in one bin, and no check that it's seated.",
        "example_cue": "阿莎找到的原因很具体",
        "script": "现在把链条连起来。 影响是进水， 设备在电线杆上失效。 失效模式是密封垫缺失或扭曲。 原因必须是你真正能控制的。 绝不要写粗心或人为失误。 阿莎找到的原因很具体。 "
                  "两种尺寸的密封垫共用一个料盒。 也没有检查密封垫是否装到位。 现在你可以设计对策了。 但先处理哪个风险？",
    },
    {
        "key": "p09", "num": 9, "title": "Severity, Occurrence, Detection",
        "points": [("Severity: how bad the effect is", "严重度评影响有多糟"),
                   ("Occurrence: how often the cause happens", "频度评原因多常发生"),
                   ("Detection: how likely we catch it", "探测度评你在流出前抓住它的可能性"),
                   ("Every score needs evidence", "每个分数都要有数据支撑")],
        "example": "Gasket risk: Severity 8, Occurrence 5, Detection 6.",
        "example_cue": "阿莎的团队打分",
        "script": "你要评三项， 通常从一到十。 严重度评影响有多糟。 频度评原因多常发生， 按现有预防措施。 探测度评你在流出前抓住它的可能性。 这里， 十表示你很可能抓不住。 "
                  "每个分数都要有数据支撑， 不靠感觉。 阿莎的团队打分， 密封垫分别是八， 五和六。 加起来是多少？",
    },
    {
        "key": "p10", "num": 10, "title": "风险优先数",
        "points": [("RPN = Severity × Occurrence × Detection", "就是把三个分数相乘"),
                   ("8 × 5 × 6 = 240", "等于二百四十"),
                   ("A guide, not a verdict", "但只把它当参考")],
        "example": "Gasket RPN: 240, the highest on Asha's sheet.",
        "example_cue": "这是阿莎表上最高的数",
        "script": "风险优先数， 就是把三个分数相乘。 密封垫是八乘五乘六。 等于二百四十。 这是阿莎表上最高的数。 但只把它当参考， 不是结论。 不同的分数， 可能得出相同的RPN。 "
                  "团队也可能想微调分数， 好过限值。 那么， 你还应该看什么？",
    },
    {
        "key": "p11", "num": 11, "title": "Severity Comes First",
        "points": [("High severity needs action anyway", "严重度高就要行动"),
                   ("High, medium, low action priority", "很多团队现在用行动优先级"),
                   ("Ask: is prevention or detection weak?", "并且总要问")],
        "example": "A safety risk with RPN 90 can matter more than a cosmetic one at 200.",
        "example_cue": "安全风险得九十分",
        "script": "先看严重度。 严重度高就要行动， 即使RPN看起来中等。 很多团队现在用行动优先级， 分高中低三级。 高就要行动， 或正式说明为什么不能。 并且总要问， 哪个控制弱， "
                  "预防还是探测。 安全风险得九十分， 可能比外观问题得二百分更重要。 你同意吗？",
    },
    {
        "key": "p12", "num": 12, "title": "Prevention vs Detection",
        "points": [("Prevention: stop the cause happening", "预防控制阻止原因发生"),
                   ("Detection: catch it before release", "探测控制在放行前抓住失效"),
                   ("Automatic beats human judgment", "自动几乎总是胜过人的判断")],
        "example": "Asha's only control: a final visual check. Detection, and a weak one.",
        "example_cue": "阿莎唯一的控制是最终目视检查",
        "script": "要清楚你有哪种控制。 预防控制阻止原因发生， 比如带键位的零件或配方锁定。 探测控制在放行前抓住失效， 比如传感器或测试。 问一问每个控制是否检查每一件， 能否被绕过。 "
                  "自动几乎总是胜过人的判断。 阿莎唯一的控制是最终目视检查。 属于探测， 而且很弱。 你会加什么？",
    },
    {
        "key": "p13", "num": 13, "title": "Choose Strong Actions",
        "points": [("Eliminate the cause", "首先要消除原因"),
                   ("Prevent it: lock, key, interlock", "其次要预防它"),
                   ("Improve detection", "再用自动检查改进探测"),
                   ("Training and checklists last", "培训和检查表放最后")],
        "example": "Asha's actions: one gasket per keyed tray, a groove fixture, a presence sensor and a "
                   "leak test.",
        "example_cue": "阿莎选了单一尺寸的键位托盘",
        "script": "有些行动比别的更强。 首先要消除原因， 能的话从设计上。 其次要预防它， 用锁、 键位或联锁。 然后减少波动。 再用自动检查改进探测。 培训和检查表放最后， "
                  "在没有更强办法时才用。 阿莎选了单一尺寸的键位托盘、 槽口夹具、 在位传感器和泄漏测试。 有效吗？",
    },
    {
        "key": "p14", "num": 14, "title": "Verify, Then Rescore",
        "points": [("Prove it under real conditions", "先证明它在真实条件下有效"),
                   ("Severity stays 8: same effect", "严重度仍是八"),
                   ("Occurrence 5 → 2, Detection 6 → 2", "频度降到二"),
                   ("RPN 240 → 32", "RPN从二百四十降到三十二")],
        "example": "Proof first: the sensor caught every bad sample in a 500-unit trial.",
        "example_cue": "阿莎的证据来自五百件试产",
        "script": "不要只因买了传感器就重新打分。 先证明它在真实条件下有效。 阿莎的证据来自五百件试产。 传感器抓住了每个不良样品。 严重度仍是八， 因为进水还是一样糟。 频度降到二， "
                  "探测度也降到二。 RPN从二百四十降到三十二。 工作结束了吗？",
    },
    {
        "key": "p15", "num": 15, "title": "Keep It Alive",
        "points": [("Update control plan, SOP, training", "更新控制计划和SOP"),
                   ("Review high risks every week", "每周评审未关闭的高风险"),
                   ("Copy lessons to similar products", "把学到的复制到类似产品上")],
        "example": "Asha's team copied the keyed tray to two other outdoor units.",
        "example_cue": "阿莎的团队把键位托盘",
        "script": "还没有。 FMEA是活文件， 不是填完就归档的表。 更新控制计划和SOP， 以及培训和审核。 每周评审未关闭的高风险， 任何投诉后评审整张表。 把学到的复制到类似产品上。 "
                  "阿莎的团队把键位托盘， 用到另外两款户外设备上。 从那以后， 再没有进水的设备退回。 你会从哪里开始？",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "flow", "items": [
        {"label": "How could it fail?", "icon": "search", "with": 0},
        {"label": "What's the effect?", "icon": "warning", "with": 1},
        {"label": "Act first", "icon": "shield", "tone": "good", "with": 2}]},
    "p02": {"type": "icons", "items": [
        {"label": "Failure mode", "sub": "How it fails", "icon": "cross", "with": 0},
        {"label": "Effect", "sub": "What it causes", "icon": "warning", "with": 1},
        {"label": "Cause", "sub": "Why it happens", "icon": "search", "with": 2},
        {"label": "Control, action", "sub": "What stops it", "icon": "shield", "tone": "good", "with": 3}]},
    "p03": {"type": "icons", "items": [
        {"label": "System", "icon": "stack", "with": 0},
        {"label": "Design", "icon": "shape", "with": 0},
        {"label": "Process", "icon": "sequence", "tone": "good", "with": 1},
        {"label": "Boundaries", "icon": "pin", "with": 2}]},
    "p04": {"type": "icons", "items": [
        {"label": "New product or process", "icon": "box", "with": 0},
        {"label": "Any change", "icon": "gear", "with": 1},
        {"label": "Complaint or escape", "icon": "warning", "tone": "bad", "with": 2}]},
    "p05": {"type": "icons", "items": [
        {"label": "Cross-functional", "icon": "person", "with": 0},
        {"label": "Operators", "icon": "hand", "with": 1},
        {"label": "Data and flow", "icon": "clipboard", "with": 2},
        {"label": "Gemba first", "icon": "walk", "tone": "good", "with": 3}]},
    "p06": {"type": "steps", "items": [
        {"label": "Plan", "with": 0}, {"label": "Structure", "with": 0},
        {"label": "Function", "with": 0}, {"label": "Failure", "with": 1},
        {"label": "Risk", "with": 2}, {"label": "Optimize", "with": 3},
        {"label": "Document", "with": 3}]},
    "p07": {"type": "versus", "items": [
        {"label": "“Fit gasket”", "sub": "Vague", "icon": "cross", "tone": "bad", "with": "example"},
        {"label": "“Correct gasket, fully seated, no twist”", "sub": "Measurable", "icon": "check", "tone": "good", "with": "example"}]},
    "p08": {"type": "flow", "items": [
        {"label": "Effect", "sub": "Water ingress", "icon": "warning", "tone": "bad", "with": 0},
        {"label": "Failure mode", "sub": "Missing or twisted", "icon": "cross", "tone": "bad", "with": 1},
        {"label": "Cause", "sub": "Mixed bin, no seating check", "icon": "search", "with": "example"}]},
    "p09": {"type": "bars", "label": "", "note": "Severity · Occurrence · Detection, 1 to 10", "with": "example", "items": [
        {"label": "Sev.", "value": 8, "tone": "bad", "with": "example"},
        {"label": "Occ.", "value": 5, "with": "example"},
        {"label": "Det.", "value": 6, "with": "example"}]},
    "p10": {"type": "stat", "value": 240, "icon": "warning", "label": "RPN for the gasket",
            "unit": "8 × 5 × 6", "with": 1},
    "p11": {"type": "ladder", "top": "HIGH", "bottom": "LOW", "items": [
        {"label": "Act, or justify why not", "icon": "warning", "tone": "bad", "with": 1},
        {"label": "Review and improve", "icon": "search", "with": 1},
        {"label": "Maintain and monitor", "icon": "check", "tone": "good", "with": 1}]},
    "p12": {"type": "versus", "items": [
        {"label": "Detection", "sub": "Final visual check", "icon": "search", "with": 1},
        {"label": "Prevention", "sub": "Stop the cause", "icon": "key", "tone": "good", "with": 0}]},
    "p13": {"type": "ladder", "top": "STRONGEST", "bottom": "WEAKEST", "items": [
        {"label": "Eliminate by design", "icon": "shape", "with": 0},
        {"label": "Prevent: key, lock", "icon": "key", "with": 1},
        {"label": "Detect automatically", "icon": "sensor", "with": 2},
        {"label": "Train, checklist", "icon": "clipboard", "with": 3}]},
    "p14": {"type": "compare", "before": {"label": "Before", "value": 240}, "after": {"label": "After", "value": 32},
            "unit": "RPN for the gasket", "note": "Occurrence 5 → 2 · Detection 6 → 2", "with": 3},
    "p15": {"type": "flow", "items": [
        {"label": "Control plan, SOP", "icon": "clipboard", "with": 0},
        {"label": "Weekly risk review", "icon": "calendar", "with": 1},
        {"label": "Copy to similar units", "icon": "sequence", "tone": "good", "with": 2}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "Which is a useful FMEA cause?",
        "options": ["Operator carelessness",
                    "Two gasket sizes share one bin at the station",
                    "Water gets inside the radio"],
        "correct": 1,
        "explanation": "A useful cause is a specific condition you can control. Carelessness is blame, and water "
                       "inside is the effect.",
        "q_script": "快速检查。 对FMEA来说， 哪个是有用的原因？ 想几秒钟。",
        "a_script": "是第二个。 它是一个你能控制的具体条件。 粗心只是指责， 进水则是影响。",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "After adding a sensor and a leak test, the team wants to cut Severity from 8 to 4. Is "
                    "that right?",
        "options": ["Yes: the risk is lower now",
                    "No: Severity changes only if the effect changes",
                    "Yes, if the RPN stays under 100"],
        "correct": 1,
        "explanation": "Severity rates the effect. Water inside a radio is just as bad as before. The new "
                       "controls lower Occurrence and Detection, not Severity.",
        "q_script": "再来一题， 这次是个场景。 加了传感器和泄漏测试后， 团队想把严重度从八降到四。 对吗？ 想一想。",
        "a_script": "不对。 严重度评的是影响， 进水和以前一样糟。 新的控制降低的是频度和探测度。",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
