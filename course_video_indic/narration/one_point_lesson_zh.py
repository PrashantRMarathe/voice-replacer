"""one_point_lesson in Chinese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Chinese neural female voice (zh-CN-XiaoxiaoNeural).

  bash tools/build_hindi.sh one_point_lesson_zh --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "op_zh"
NAME = "one_point_lesson_zh"
LANG = "zh"
VOICE = "zh-CN-XiaoxiaoNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Chinese script for the voice. Longest first.
SPOKEN = {
    "One Point Lesson": "单点课程",
    "Poka Yoke": "防错",
    "Kaizen": "改善",
    "Gemba": "现场",
    "OPL": "OPL",
    "SOP": "SOP",
    "PCB": "PCB",
    "AOI": "AOI",
    "ESD": "ESD",
    "TPM": "TPM",
    "5S": "5S",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "上夜班时， 一名新操作员把连接器装反了， 结果把它弄裂了。 白班知道这个窍门。 可没人分享过。 是不是很眼熟？ 在这节课里， 你会学习单点课程。 它用一页图文， 把一件事教好， "
    "就在工位旁边。 我们跟着拉维， 他是录像机线的班组主管， 看他如何做出第一批课程。"
)
OUTRO_SCRIPT = (
    "记住这三件事。 一个主题， 一个清楚的要点， 加上有力的图片。 在现场教， 并通过观察工作来确认。 还要受控管理， 让它始终符合现行标准。 这周的行动是这样的。 "
    "挑一个反复出现的错误， 为它起草一份单点课程。 你完成了这节课， 做得很好。 下一课你会学习防错。"
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What a One Point Lesson Is",
        "points": [("One thing, on one page", "一页只教一件事"),
                   ("Short: learned in minutes", "它很简短"),
                   ("Visual: good and bad examples", "它很直观"),
                   ("Taught at the workplace", "而且就在工作岗位上教")],
        "example": "Ravi's first OPL, connector insertion: the right grip, the wrong grip, and the click to "
                   "listen for.",
        "example_cue": "拉维的第一课讲连接器插入",
        "script": "核心思路是这样的。 单点课程， 简称OPL， 一页只教一件事。 它很简短， 几分钟就能学会。 它很直观， 有照片和清楚的正反例子。 而且就在工作岗位上教。 "
                  "拉维的第一课讲连接器插入。 一张正确握法的照片， 一张错误握法的， 还有要听的咔嗒声。 你觉得它绝不该取代什么？",
    },
    {
        "key": "p02", "num": 2, "title": "What an OPL Is Not",
        "points": [("Never replaces your SOP", "OPL绝不取代你的SOP"),
                   ("No big topic squeezed onto one page", "它也不会把大题目"),
                   ("Reinforces one critical point", "它强化一个关键点")],
        "example": "Ravi's connector lesson sits beside the SOP and points to the exact step it supports.",
        "example_cue": "拉维的连接器课程",
        "script": "OPL绝不取代你的SOP。 它不是作业指导书， 不是完整规范， 也不是资格认证。 它也不会把大题目， 硬塞进拥挤的一页。 它强化一个关键点， 让人记住。 拉维的连接器课程， "
                  "就贴在SOP旁边。 它指向所支持的那一步。 所以标准始终是主文件， OPL让它深入人心。 为什么这值得花功夫？",
    },
    {
        "key": "p03", "num": 3, "title": "Why OPLs Pay Off",
        "points": [("Closes skill gaps between shifts", "OPL能缩小人与人"),
                   ("New people learn faster", "新人学得更快"),
                   ("Lessons from defects shared quickly", "缺陷和故障的教训"),
                   ("Skilled operators become trainers", "熟练的操作员成为讲师")],
        "example": "Night shift cracked 14 connectors a week; day shift cracked 2. Same SOP, different "
                   "know-how.",
        "example_cue": "拉维的夜班每周弄裂十四个连接器",
        "script": "OPL能缩小人与人、 班与班之间的技能差距。 拉维的夜班每周弄裂十四个连接器。 白班只有两个。 同样的SOP， 却是不同的诀窍。 单点课程几分钟就能传开这些诀窍。 "
                  "新人学得更快。 缺陷和故障的教训， 能很快分享出去。 熟练的操作员成为讲师， 培养真正的主人翁意识。 回报体现在质量、 安全和成本上。 那你能做哪些类型？",
    },
    {
        "key": "p04", "num": 4, "title": "Types of OPL",
        "points": [("Basic knowledge, e.g. ESD handling", "基础知识类课程"),
                   ("Problem: defect, cause and fix", "问题类课程"),
                   ("Improvement: a better method from Kaizen", "改良类课程"),
                   ("Safety · Quality · Maintenance", "还有安全")],
        "example": "Ravi's cracked-connector lesson is a problem type.",
        "example_cue": "拉维的连接器开裂课属于问题类",
        "script": "常见的有六种类型。 基础知识类课程， 教人人必须知道的事， 比如ESD防护。 问题类课程， 讲解一个缺陷、 它的原因和对策。 改良类课程， 分享改善中得出的更好方法。 "
                  "还有安全、 质量和保养类课程。 拉维的连接器开裂课属于问题类。 各厂叫法可能不同。 规则不变。 只讲一个清楚的要点。 那什么时候该做一个？",
    },
    {
        "key": "p05", "num": 5, "title": "When to Create One",
        "points": [("A repeat defect just solved", "一个反复出现的缺陷刚被解决"),
                   ("New product, machine or jig", "来了新产品"),
                   ("A step keeps being misunderstood", "SOP里某一步总被误解"),
                   ("A near miss or a skilled person's trick", "一次险情暴露出漏洞")],
        "example": "Ravi's trigger: the cause of the cracked connectors was found — now the fix had to reach "
                   "every shift.",
        "example_cue": "对拉维来说",
        "script": "当一小点知识能改变行为时， 就做一个。 一个反复出现的缺陷刚被解决。 来了新产品， 新设备或新夹具。 SOP里某一步总被误解。 一次险情暴露出漏洞。 "
                  "或者某位老师傅有个别人不知道的窍门。 对拉维来说， 时机很明确。 连接器开裂的原因找到了。 现在对策必须传到每个班次。 页面上放什么？",
    },
    {
        "key": "p06", "num": 6, "title": "Structure of a Good OPL",
        "points": [("Number, title, revision, date", "先写编号"),
                   ("Why it matters + the one key point", "然后说明为什么重要"),
                   ("Visuals, steps, caution", "加上图片和简单步骤"),
                   ("Owner, approval, training record", "最后写负责人")],
        "example": "The page should make sense at a glance — could your newest operator read it in a minute?",
        "example_cue": "页面要一眼就能看懂",
        "script": "每份OPL都用同样的版式， 大家就知道看哪里。 先写编号、 简短标题、 版本和日期。 然后说明为什么重要， 写出那一个关键点。 加上图片和简单步骤。 有风险的地方加上注意事项。 "
                  "最后写负责人、 批准和培训记录。 页面要一眼就能看懂。 你最新的操作员能在一分钟内看懂你的吗？",
    },
    {
        "key": "p07", "num": 7, "title": "How to Prepare It",
        "points": [("Define one learning objective", "先确定一个学习目标"),
                   ("Go to the gemba, verify the standard", "然后去现场"),
                   ("Simple words, real photos, good vs bad", "接着用操作员的大白话写出来"),
                   ("Check, then approve", "再请质量或工程部门审核并批准")],
        "example": "Ravi photographed the real connector, at the real station.",
        "example_cue": "拉维在真实工位上",
        "script": "先确定一个学习目标。 然后去现场， 观察真实的工作。 核实批准的标准和根本原因。 接着用操作员的大白话写出来。 加上真实照片、 箭头和正反例子。 用标准模板起草。 "
                  "再请质量或工程部门审核并批准。 拉维在真实工位上， 拍下了真实的连接器。 那怎样让图片发挥作用？",
    },
    {
        "key": "p08", "num": 8, "title": "Visual Communication",
        "points": [("Real photos, arrows on the exact spot", "用真实照片"),
                   ("Good and bad side by side", "把正确和错误并排放"),
                   ("Large text, plenty of space", "文字要大"),
                   ("Never use color as the only signal", "永远不要只用颜色来区分")],
        "example": "Ravi's OPL shows a tick, a cross, and the words good and not good.",
        "example_cue": "拉维加了一个勾和一个叉",
        "script": "图片是OPL的核心。 学员一句话还没读， 就该看懂要点。 用真实照片， 在准确位置画上箭头和圆圈。 把正确和错误并排放。 文字要大， 留白要足。 避免长段落和行话。 "
                  "永远不要只用颜色来区分。 拉维加了一个勾和一个叉， 还写上了好与不好。 那到底该怎么教？",
    },
    {
        "key": "p09", "num": 9, "title": "Delivering at the Gemba",
        "points": [("Explain why it matters", "讲清为什么重要"),
                   ("Show, demonstrate, compare", "展示真实零件"),
                   ("Ask questions, let them try", "问几个简短的问题"),
                   ("A signature alone proves nothing", "光有签名证明不了什么")],
        "example": "Ravi teaches each lesson in 5 minutes at shift start, then watches every operator do it.",
        "example_cue": "拉维每节课在班前用五分钟教完",
        "script": "在工作发生的地方教。 从质量或安全的角度， 讲清为什么重要。 展示真实零件。 先慢慢示范， 再对比正确和错误。 问几个简短的问题， 确认是否理解。 让学员自己试， "
                  "当场纠正错误。 拉维每节课在班前用五分钟教完。 然后看每位操作员亲手做。 光有签名证明不了什么。 OPL还能在哪些地方帮忙？",
    },
    {
        "key": "p10", "num": 10, "title": "OPLs for Box Build & Quality",
        "points": [("Boards: AOI false call vs real defect", "在电路板工序"),
                   ("Assembly: screw sequence, connector locking", "在装配工序"),
                   ("Test: firmware version check", "在测试工序"),
                   ("Packing: label and accessory checks", "在包装工序")],
        "example": "Wrong PCB prevention: where to read the board number, how to match the model, what to do "
                   "on a mismatch.",
        "example_cue": "拉维的下一课",
        "script": "几乎每道工序都有好的OPL主题。 在电路板工序， 教大家分辨AOI误报和真缺陷。 在装配工序， 教螺丝顺序和连接器锁扣。 在测试工序， 教固件版本核对。 在包装工序， "
                  "教标签和配件核对。 拉维的下一课， 是防止装错PCB。 在哪里读板号， 怎样核对型号， 不匹配时怎么办。 哪个主题对你最有帮助？",
    },
    {
        "key": "p11", "num": 11, "title": "OPLs and Other Lean Tools",
        "points": [("After a Kaizen: the new method", "改善之后"),
                   ("After a Poka Yoke: what its alarm means", "装上防错装置后"),
                   ("5S standards and machine care", "它教5S标准"),
                   ("Lessons from root cause analysis", "它分享根本原因的分析经验")],
        "example": "New fixture → an OPL on how to load it, and what the red light means.",
        "example_cue": "拉维的团队装了一个新夹具",
        "script": "OPL帮助其他精益工具在车间落地。 改善之后， 用OPL教新方法。 装上防错装置后， 它讲解装置怎么工作， 警报代表什么。 它教5S标准， 以及TPM的基本设备保养。 "
                  "它分享根本原因的分析经验。 拉维的团队装了一个新夹具。 他们的OPL教怎么装料， 以及红灯代表什么。 可怎样让OPL保持正确？",
    },
    {
        "key": "p12", "num": 12, "title": "Control and Revisions",
        "points": [("Number, owner, approver", "给它唯一编号"),
                   ("Linked to the SOP it supports", "把它和所支持的SOP关联起来"),
                   ("Reviewed whenever anything changes", "每当产品"),
                   ("Old copies removed from the line", "并把旧版从产线上撤掉")],
        "example": "When the connector supplier changed, Ravi revised the lesson and pulled every old copy.",
        "example_cue": "拉维的连接器供应商更换后",
        "script": "OPL虽然简短， 却是受控文件。 给它唯一编号、 负责人和批准人。 把它和所支持的SOP关联起来。 每当产品、 工艺或标准变化时， 都要复审。 并把旧版从产线上撤掉。 "
                  "拉维的连接器供应商更换后， 他修订了课程， 收回了每一份旧版。 这是黄金法则。 OPL绝不能与现行标准冲突。 那效果怎么样？",
    },
    {
        "key": "p13", "num": 13, "title": "Measuring Effectiveness",
        "points": [("Changed behavior is the result", "行为改变了才是"),
                   ("Check knowledge with questions", "所以用几个问题考考知识"),
                   ("Watch the method days later", "过几天之后"),
                   ("Track the targeted defect", "并跟踪你针对的那个缺陷")],
        "example": "Night shift: 14 cracked connectors a week → 1 a week, six weeks after the lesson.",
        "example_cue": "拉维的夜班曾每周弄裂十四个连接器",
        "script": "这才是真正的考验。 完成培训不是结果。 行为改变了才是。 所以用几个问题考考知识。 过几天之后， 再去现场看做法。 并跟踪你针对的那个缺陷。 拉维的夜班曾每周弄裂十四个连接器。 "
                  "课程六周后， 只裂了一个。 如果问题还在， 别只是重新培训。 也要看看标准和流程。 该避免哪些错误？",
    },
    {
        "key": "p14", "num": 14, "title": "Common Mistakes",
        "points": [("Too much content → split it", "一页内容太多"),
                   ("Text only → add real photos", "只有文字"),
                   ("Signature only → demonstrate and observe", "只靠签名培训"),
                   ("Old version on the wall → revision control", "墙上还贴着旧版")],
        "example": "Ravi's first draft covered four topics. He split it into four lessons.",
        "example_cue": "拉维的初稿讲了四个主题",
        "script": "注意几个典型错误。 一页内容太多？ 那就拆开。 只有文字， 没有图片？ 加真实照片。 只靠签名培训？ 要做示范、 提问和观察。 墙上还贴着旧版？ 用版本控制。 没确认是否有效？ "
                  "跟踪缺陷。 永远不要用OPL去责怪人。 拉维的初稿讲了四个主题。 他把它拆成了四节课。 准备好推广你的了吗？",
    },
    {
        "key": "p15", "num": 15, "title": "Roadmap & Creator Checklist",
        "points": [("Plan template, numbering, approval", "先规划模板"),
                   ("Pilot on the biggest defects or risks", "试点几节课"),
                   ("Train the trainers, use at the gemba", "培训主管和熟练操作员来讲课"),
                   ("Measure the effect, build a library", "衡量效果")],
        "example": "Before release, ask: Is it correct? Is the point obvious?",
        "example_cue": "发布任何一课之前",
        "script": "分几个简单阶段推广。 先规划模板、 编号和审批流程。 试点几节课， 针对最大的缺陷或安全风险。 培训主管和熟练操作员来讲课。 然后在班组会和现场使用。 衡量效果， "
                  "建立受控的课程库。 发布任何一课之前， 先问问自己。 内容正确吗？ 要点一目了然吗？ 把一个要点教好， 并保持更新。",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "One thing", "icon": "check"}, {"label": "Minutes to learn", "icon": "clock"},
        {"label": "Visual", "icon": "camera"}, {"label": "At the workplace", "icon": "wrench"}]},
    "p02": {"type": "versus", "items": [
        {"label": "Replacing the SOP", "sub": "or cramming a big topic", "icon": "cross", "with": 0},
        {"label": "Beside the SOP", "sub": "Points to the exact step", "icon": "clipboard", "with": 2}]},
    "p03": {"type": "compare", "before": {"label": "Night shift", "value": 14}, "after": {"label": "Day shift", "value": 2},
            "unit": "cracked connectors a week", "note": "Same SOP, different know-how", "with": "example"},
    "p04": {"type": "icons", "items": [
        {"label": "Basic knowledge", "icon": "chip", "with": 0}, {"label": "Problem", "icon": "warning", "with": 1},
        {"label": "Improvement", "icon": "chartUp", "with": 2}, {"label": "Safety", "icon": "shield", "with": 3},
        {"label": "Quality", "icon": "check", "with": 3}, {"label": "Maintenance", "icon": "wrench", "with": 3}]},
    "p05": {"type": "icons", "items": [
        {"label": "Repeat defect solved", "icon": "check"}, {"label": "New product or jig", "icon": "box"},
        {"label": "Misunderstood step", "icon": "search"}, {"label": "Near miss, or a trick", "icon": "warning"}]},
    "p06": {"type": "doc", "items": [
        {"label": "OPL-012 · Connector insertion · Rev B", "icon": "label", "with": 0},
        {"label": "Key point: push until it clicks", "icon": "key", "with": 1},
        {"label": "", "icon": "goodbad", "with": 2},
        {"label": "Caution: never force it", "icon": "warning", "with": 2},
        {"label": "Owner · approved · trained", "icon": "person", "with": 3}]},
    "p07": {"type": "flow", "items": [
        {"label": "One learning objective", "icon": "search"},
        {"label": "Go to the gemba", "sub": "Verify the standard", "icon": "walk"},
        {"label": "Simple words, real photos", "icon": "camera"},
        {"label": "Check, then approve", "icon": "check", "tone": "good"}]},
    "p08": {"type": "icons", "items": [
        {"label": "Real photos, arrows", "icon": "camera", "with": 0},
        {"label": "Good and bad side by side", "icon": "shape", "with": 1},
        {"label": "Large text, space", "icon": "label", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Color only", "sub": "Not everyone sees it", "icon": "warning"},
            {"label": "Tick, cross + words", "sub": "Good / not good", "icon": "check"}]}},
    "p09": {"type": "flow", "items": [
        {"label": "Explain why it matters", "icon": "person"},
        {"label": "Show, demonstrate, compare", "icon": "camera"},
        {"label": "Ask, then let them try", "icon": "hand"},
        {"label": "A signature proves nothing", "icon": "cross", "tone": "bad"}]},
    "p10": {"type": "flow", "items": [
        {"label": "Boards", "sub": "AOI false call vs real defect", "icon": "chip"},
        {"label": "Assembly", "sub": "Screw sequence, connector locking", "icon": "screw"},
        {"label": "Test", "sub": "Firmware version check", "icon": "test"},
        {"label": "Packing", "sub": "Label and accessories", "icon": "label"}]},
    "p11": {"type": "icons", "items": [
        {"label": "Kaizen", "icon": "chartUp"}, {"label": "Poka Yoke", "icon": "key"},
        {"label": "5S + TPM", "icon": "tray"}, {"label": "Root cause", "icon": "search"}]},
    "p12": {"type": "flow", "items": [
        {"label": "Number, owner, approver", "icon": "label"},
        {"label": "Linked to its SOP", "icon": "clipboard"},
        {"label": "Reviewed on every change", "icon": "sequence"},
        {"label": "Old copies removed", "icon": "trash", "tone": "good"}]},
    "p13": {"type": "icons", "items": [
        {"label": "Changed behavior", "icon": "person", "with": 0},
        {"label": "A few questions", "icon": "search", "with": 1},
        {"label": "Watch, days later", "icon": "clock", "with": 2}],
        "then": {"type": "compare", "before": {"label": "Before", "value": 14}, "after": {"label": "6 weeks after", "value": 1},
                 "unit": "cracked connectors a week, night shift", "note": "The lesson changed behavior", "with": "example"}},
    "p14": {"type": "icons", "items": [
        {"label": "Too much?", "sub": "Split it", "icon": "stack"},
        {"label": "Text only?", "sub": "Add real photos", "icon": "camera"},
        {"label": "Signature only?", "sub": "Observe the work", "icon": "hand"},
        {"label": "Old version?", "sub": "Revision control", "icon": "sequence"}]},
    "p15": {"type": "steps", "items": [
        {"label": "Template + numbering", "with": 0}, {"label": "Pilot on big defects", "with": 1},
        {"label": "Train the trainers", "with": 2}, {"label": "Use at the gemba", "with": 2},
        {"label": "Measure the effect", "with": 3}, {"label": "Build a library", "with": 3}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "A draft OPL covers connector insertion, screw torque, label checks and ESD on one page. "
                    "What's the problem?",
        "options": ["It needs more text", "It has too many points — split it into separate OPLs",
                    "It should be in color only"],
        "correct": 1,
        "explanation": "An OPL teaches ONE point. Four topics on one page dilute the message — make four focused "
                       "OPLs instead.",
        "q_script": "快速测试。 一份课程草稿， 把连接器插入、 螺丝扭矩、 标签核对和ESD， 都放在一页上。 问题出在哪？ 想几秒钟。",
        "a_script": "要点太多了。 单点课程只教一件事。 把它拆成四节聚焦的课程。",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "Everyone signed the OPL two weeks ago, but the same defect is back. What should the "
                    "supervisor do FIRST?",
        "options": ["Make everyone sign it again", "Observe the work and check the standard, method and lesson",
                    "Blame the operators who signed", "Remove the OPL from the line"],
        "correct": 1,
        "explanation": "Signatures don't prove learning. Go and observe: is the method followed, is the standard "
                       "right, is the OPL clear? Then fix the cause.",
        "q_script": "再来一题， 这次是个情景题。 两周前大家都签了字， 可同样的缺陷又出现了。 主管首先该做什么？ 好好想一想。",
        "a_script": "去观察实际工作。 核对方法、 标准和课程本身。 签名证明不了学会了， 所以要找出真正的原因。",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
