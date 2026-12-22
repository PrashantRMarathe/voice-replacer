"""x_matrix in Chinese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Chinese neural female voice (zh-CN-XiaoxiaoNeural).

  bash tools/build_hindi.sh x_matrix_zh --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "xm_zh"
NAME = "x_matrix_zh"
LANG = "zh"
VOICE = "zh-CN-XiaoxiaoNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Chinese script for the voice. Longest first.
SPOKEN = {
    "Hoshin Kanri": "方针管理",
    "X-Matrix": "X矩阵",
    "Yamazumi": "山积图",
    "Kaizen": "改善",
    "RACI": "RACI",
    "KPI": "KPI",
    "BOM": "BOM",
    "SMED": "快速换模",
    "IT": "IT",
    "Plan": "计划",
    "Check": "检查",
    "Act": "处置",
    "Do": "执行",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "四十个改进项目。 每个团队都很忙。 但交付还是一个季度接一个季度地延误。 是不是很眼熟？ 这节课你会学习X矩阵， 它是方针管理的一页纸核心。 你会看到如何把几个大目标， "
    "和证明它们的项目与数字连起来。 我们跟着阿尔琼， 他是一家电子厂的运营负责人， 看他如何把繁忙的项目组合， 变得重点突出。"
)
OUTRO_SCRIPT = (
    "所以记住三件事。 挑几个真正的优先事项， 不是愿望清单。 把每个目标连到一个项目， 一个KPI和一个负责人。 诚实地评审， 因为要变的是数字， 而不只是图表。 "
    "这周你的行动是这样的。 为你的区域写一个目标， 写成成果， 不是活动。 完成这节课， 你做得很好。 接下来你会学习山积图， 平衡你线上的工作。"
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "X-Matrix & Hoshin Kanri",
        "points": [("Your whole strategy on one page", "X矩阵把你的整个战略放在一页纸上"),
                   ("Objectives → goals → projects → targets → owners", "它连接长期目标"),
                   ("A short list of real actions", "它的任务是把战略"),
                   ("Not a chart for the wall", "它不是挂在墙上的彩色图表")],
        "example": "Arjun wants reliable delivery and fewer defects. Can he trace that goal to work on the "
                   "floor?",
        "example_cue": "阿尔琼想要可靠的交付和更少的缺陷",
        "script": "核心思路是这样的。 X矩阵把你的整个战略放在一页纸上。 它连接长期目标、 今年的目标、 改进项目、 可衡量的指标， 以及背后的负责人。 它的任务是把战略， 变成简短的行动清单。 "
                  "它不是挂在墙上的彩色图表。 阿尔琼想要可靠的交付和更少的缺陷。 他能把这个目标一路追到车间的工作吗？ 首先这个方法从哪里来？",
    },
    {
        "key": "p02", "num": 2, "title": "Origins & Alignment",
        "points": [("Hoshin Kanri: direction management", "大致意思是方向管理"),
                   ("Aligns direction with daily work", "它让你的前进方向"),
                   ("Limit priorities to what you can resource", "所以要把优先事项"),
                   ("Two-way, not top-down", "还要保持双向沟通")],
        "example": "Arjun's site ran dozens of local Kaizens — only a few truly helped customer delivery.",
        "example_cue": "他的工厂做了几十个局部改善",
        "script": "方针管理是一种日本方法。 大致意思是方向管理。 它让你的前进方向， 和每天实际做的事保持一致。 X矩阵就是这种一致的图示。 阿尔琼发现了一个陷阱。 他的工厂做了几十个局部改善。 "
                  "只有少数真正帮到了客户交付。 所以要把优先事项， 限定在你有资源做的范围内。 还要保持双向沟通， 而不是自上而下。 那么这页纸上有什么？",
    },
    {
        "key": "p03", "num": 3, "title": "Four Core Quadrants",
        "points": [("Breakthrough objectives: 3–5 years", "第一是突破性目标"),
                   ("Annual objectives: this year", "第二是年度目标"),
                   ("Improvement projects", "第三是改进项目"),
                   ("KPIs and targets: the proof", "第四是KPI和指标")],
        "example": "Arjun's chain runs from world-class quality down to one yield target.",
        "example_cue": "阿尔琼的链条从世界级质量",
        "script": "典型的X矩阵有四个相互关联的部分。 第一是突破性目标， 着眼三到五年。 第二是年度目标， 即今年需要的进展。 第三是改进项目， 即改变绩效的工作。 第四是KPI和指标， "
                  "用来证明它有效。 负责人列在旁边的职责矩阵里。 版式因模板而异， 所以一定要加图例。 阿尔琼的链条从世界级质量， 一直到一个良率指标。 我们从顶部开始。",
    },
    {
        "key": "p04", "num": 4, "title": "Breakthrough Objectives",
        "points": [("A few big outcomes: 3 to 5", "选三到五个"),
                   ("Result, horizon, today's baseline", "写明结果"),
                   ("Check for goals that fight", "还要留意互相冲突的目标")],
        "example": "Arjun's outcome: cut customer returns by two thirds, while output grows.",
        "example_cue": "阿尔琼写下了一个清晰的成果",
        "script": "突破性目标指的是几个大成果， 超出日常的常规改进。 选三到五个， 不是愿望清单。 写明结果、 时间跨度和当前基线。 还要留意互相冲突的目标， 比如速度和安全。 "
                  "阿尔琼写下了一个清晰的成果。 客户退货减少三分之二， 同时产量增长。 要注意这是结果， 不是活动。 你能衡量它。 那么怎么把它分解到今年？",
    },
    {
        "key": "p05", "num": 5, "title": "Annual Objectives",
        "points": [("Measurable results for this year", "年度目标把这个方向"),
                   ("Baseline, target, period, data source", "要定义基线和目标"),
                   ("Catchball: test feasibility together", "然后用接球法")],
        "example": "Year one: part of the returns drop, agreed after studying field failures.",
        "example_cue": "在第一年里",
        "script": "年度目标把这个方向， 变成今年可衡量的结果。 不要只发下整数百分比。 要定义基线和目标， 周期和数据来源。 清单要短。 然后用接球法。 就是团队来回讨论， "
                  "检验目标是否真的可行。 在第一年里， 阿尔琼只追求部分降幅， 而不是全部。 他的团队研究了售后故障， 才同意了这个目标。 那么哪些项目能帮你实现？",
    },
    {
        "key": "p06", "num": 6, "title": "Improvement Projects",
        "points": [("Problem, scope, owner, milestones, check", "好项目要有问题陈述和范围"),
                   ("More inspection rarely = breakthrough", "增加检验"),
                   ("Choose on evidence: impact vs effort", "要凭证据选项目")],
        "example": "A barcode-to-BOM interlock blocks wrong components — success claimed only when tests and "
                   "defect data agree.",
        "example_cue": "在阿尔琼的手机线上",
        "script": "项目是推动年度目标的变革。 好项目要有问题陈述和范围， 有负责人和里程碑， 还要有验证结果的方法。 这里有个常见错误。 增加检验， 很少能带来突破。 要凭证据选项目， "
                  "权衡影响与投入， 成本和风险。 在阿尔琼的手机线上， 条码对物料清单的互锁， 能挡住错误元件。 但只有测试和缺陷数据一致时， 他才宣布成功。 你怎么知道它有效？",
    },
    {
        "key": "p07", "num": 7, "title": "Leading & Lagging KPIs",
        "points": [("Lagging: results already got", "滞后指标衡量已经得到的结果"),
                   ("Leading: conditions that predict them", "领先指标衡量预示结果的条件"),
                   ("Define denominator and data source", "定义每个指标的分母和数据来源"),
                   ("Don't reward redefined numbers", "并且绝不要奖励这样的数字")],
        "example": "On Arjun's line, 98% of units pass first time.",
        "example_cue": "在阿尔琼的线上",
        "script": "这就是KPI的作用。 滞后指标衡量已经得到的结果， 比如一次合格率， 退货和准时交付。 领先指标衡量预示结果的条件， 比如审核， 换型点检和培训。 两者都需要。 "
                  "定义每个指标的分母和数据来源。 并且绝不要奖励这样的数字， 它变好只因定义被改了。 在阿尔琼的线上， 百分之九十八的产品一次合格。 但每个项目对每个数字的推动有多强？",
    },
    {
        "key": "p08", "num": 8, "title": "Correlation Strength",
        "points": [("Symbols show link strength", "矩阵用符号表示两项之间关联有多强"),
                   ("Agree the legend first", "所以先商定图例"),
                   ("Score the link, not importance", "给关联打分"),
                   ("Look for gaps and over-claims", "然后找缺口")],
        "example": "Arjun's fixture interlock strongly cuts wrong parts — and barely touches energy use.",
        "example_cue": "阿尔琼的夹具互锁",
        "script": "矩阵用符号表示两项之间关联有多强。 通常实心圆表示强， 空心圆表示中等。 没有通用的规范， 所以先商定图例。 给关联打分， 而不是凭这一项感觉多重要。 然后找缺口。 "
                  "有没有年度目标， 背后没有项目？ 有没有项目， 声称什么都能帮？ 阿尔琼的夹具互锁， 大大减少了错件。 它几乎不影响能耗。 那么谁来确保它落实？",
    },
    {
        "key": "p09", "num": 9, "title": "Ownership & Catchball",
        "points": [("One accountable owner each", "给每个目标和项目"),
                   ("Name supporting teams", "也要写明支持团队"),
                   ("RACI: responsible, accountable, consulted, informed", "谁负责做事"),
                   ("Owner needs budget and authority", "确保负责人有预算和权限")],
        "example": "Set-top box test automation: Engineering, Production, Quality and IT help — one project "
                   "leader stays accountable.",
        "example_cue": "在阿尔琼的机顶盒测试自动化项目里",
        "script": "负责人模糊， 目标就会失败。 给每个目标和项目， 指定一个最终负责人。 也要写明支持团队。 这就是RACI背后的思路。 谁负责做事， 谁最终担责， 要咨询谁， 要通知谁？ "
                  "确保负责人有预算和权限， 去扫清障碍。 在阿尔琼的机顶盒测试自动化项目里， 工程部和生产部， 质量部和IT都在帮忙。 但一位项目负责人始终担责。 如果停滞了， 你知道该问谁。",
    },
    {
        "key": "p10", "num": 10, "title": "Construction Workshop",
        "points": [("Gather evidence first", "在研讨会之前"),
                   ("Scope, baseline, objectives, outcomes", "商定范围和基线"),
                   ("High-impact projects, each with a KPI", "挑高影响的项目"),
                   ("Score links, assign owners, set reviews", "最后给关联打分")],
        "example": "In Arjun's workshop, three departments linked projects to one delivery target.",
        "example_cue": "在阿尔琼的研讨会上",
        "script": "矩阵要从战略往下， 搭到实际工作。 在研讨会之前， 先收集客户和绩效， 产能和成本方面的证据。 然后一步一步来。 商定范围和基线。 选几个突破性目标。 定义今年的成果。 "
                  "挑高影响的项目， 给每个配一个KPI。 最后给关联打分， 指派负责人， 设定评审节奏。 在阿尔琼的研讨会上， 三个部门把项目连到同一个交付目标。 你完成的矩阵是什么样？",
    },
    {
        "key": "p11", "num": 11, "title": "Worked Example",
        "points": [("Delivery 90% → 98%", "今年准时交付率"),
                   ("First-pass yield → 99%", "一次合格率升到百分之九十九"),
                   ("Changeover 50 → 20 minutes", "换型时间从五十分钟降到二十分钟"),
                   ("Planning, Quality, Engineering own one each", "排产部负责交付")],
        "example": "Projects: a readiness dashboard, a barcode interlock and a SMED pilot.",
        "example_cue": "项目包括就绪仪表板",
        "script": "这是阿尔琼完成的矩阵。 数字是培训用的假设。 他的突破性目标是可靠交付， 缺陷预防和弹性产能。 今年准时交付率， 从百分之九十提到九十八。 一次合格率升到百分之九十九。 "
                  "换型时间从五十分钟降到二十分钟。 项目包括就绪仪表板、 条码互锁和快速换模试点。 排产部负责交付， 质量部负责良率， 工程部负责换型。 你能看清每一条目标链吗？",
    },
    {
        "key": "p12", "num": 12, "title": "Review Cadence — PDCA",
        "points": [("A living tool: Plan, Do, Check, Act", "Plan, Do, Check"),
                   ("Daily / weekly: exceptions, milestones", "每天和每周"),
                   ("Monthly: KPI trends and risks", "每月要评审"),
                   ("Quarterly: still supports strategy?", "每季度要问一问")],
        "example": "Yield stalled even after training — so Arjun checked whether the process control really "
                   "changed.",
        "example_cue": "良率停滞了",
        "script": "X矩阵是活的工具， 不是海报。 用计划和执行， 检查和处置的循环来评审它。 对比结果和指标， 找出差距原因， 然后加以调整。 每天和每周， 跟踪异常和里程碑。 每月要评审， "
                  "KPI趋势和风险。 每季度要问一问， 每个项目是否仍支持战略。 来看阿尔琼的教训。 良率停滞了， 即使培训已经完成。 所以他去核实， 过程控制是否真的变了。 你该避开哪些陷阱？",
    },
    {
        "key": "p13", "num": 13, "title": "Do's & Don'ts",
        "points": [("A few measurable outcomes, clear owners", "所以要保留几个可衡量的成果"),
                   ("Check causal links and resources", "要核实因果关联"),
                   ("Not everything 'strongly linked'", "但别把每个项目"),
                   ("Finished project ≠ delivered benefit", "不要把完成的项目")],
        "example": "One project was marked complete, yet complaints held steady.",
        "example_cue": "阿尔琼有个项目标记为完成",
        "script": "矩阵很快就会变成死文件。 目标太多、 用词含糊、 关联没核实， 都会这样。 所以要保留几个可衡量的成果， 配上明确的负责人。 要核实因果关联， 和背后的资源。 但别把每个项目， "
                  "都标成和每个KPI强关联。 不要把完成的项目， 当成已实现的收益。 也绝不要悄悄改写基线。 阿尔琼有个项目标记为完成， 投诉却没变。 你怎么证明真正的价值？",
    },
    {
        "key": "p14", "num": 14, "title": "Cost–Benefit Math",
        "points": [("On-time delivery = on time ÷ total due", "准时交付率"),
                   ("Relative drop = drop ÷ old rate", "相对降幅"),
                   ("Payback = investment ÷ monthly savings", "投资回收期")],
        "example": "Defects 2% → 1.2% sounds small — it's a 40% relative drop. The interlock pays back in 6 "
                   "months.",
        "example_cue": "缺陷从百分之二降到百分之一点二",
        "script": "收益要用一致的公式， 否则没人会信。 准时交付率， 是准时发货数除以应交总数。 相对降幅， 是降低量除以原来的比率。 投资回收期， 是投资除以核实过的每月节省。 "
                  "你会遇到这样一个陷阱。 缺陷从百分之二降到百分之一点二， 听起来不多。 其实是相对下降百分之四十。 阿尔琼的互锁六个月就能回本。 那么明天怎么开始？",
    },
    {
        "key": "p15", "num": 15, "title": "90-Day Roadmap",
        "points": [("Days 1–30: baselines, draft matrix", "在最初的三十天里"),
                   ("Days 31–60: catchball, projects, owners", "在接下来的三十天里"),
                   ("Days 61–90: check links, review, audit", "在最后的三十天里")],
        "example": "What outcome? Which target? Which project? Which KPI? Who owns the result?",
        "example_cue": "什么成果重要",
        "script": "先做试点， 在推广到各处之前， 养成评审习惯。 在最初的三十天里， 收集基线并起草矩阵。 在接下来的三十天里， 开展接球法， 批准项目并指派负责人。 在最后的三十天里， "
                  "核实关联， 评审差距， 并审核结果。 然后问你的五个问题。 什么成果重要？ 哪个指标支撑它？ 哪个项目改变流程？ 哪个KPI证明它？ 还有谁对结果负责？",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "flow", "items": [
        {"label": "Long-term objectives", "icon": "chartUp", "with": 1},
        {"label": "This year's goals", "icon": "calendar", "with": 1},
        {"label": "Improvement projects", "icon": "wrench", "with": 1},
        {"label": "Targets and owners", "icon": "person", "tone": "good", "with": 2}]},
    "p02": {"type": "icons", "items": [
        {"label": "Direction management", "icon": "sequence", "with": 0},
        {"label": "Strategy meets daily work", "icon": "calendar", "with": 1}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Dozens of local Kaizens", "sub": "Few helped delivery", "icon": "stack", "with": "example"},
            {"label": "A few resourced priorities", "sub": "Two-way, not top-down", "icon": "key", "with": 2}]}},
    "p03": {"type": "icons", "items": [
        {"label": "Breakthrough", "sub": "3–5 years", "icon": "chartUp", "with": 0},
        {"label": "Annual", "sub": "This year", "icon": "calendar", "with": 1},
        {"label": "Projects", "sub": "The work", "icon": "wrench", "with": 2},
        {"label": "KPIs & targets", "sub": "The proof", "icon": "check", "tone": "good", "with": 3}]},
    "p04": {"type": "icons", "items": [
        {"label": "3 to 5 big outcomes", "icon": "key", "with": 0},
        {"label": "Result, horizon, baseline", "icon": "clipboard", "with": 1},
        {"label": "Goals that fight", "sub": "Speed vs safety", "icon": "scale", "tone": "bad", "with": 2}],
        "then": {"type": "stat", "value": 2, "suffix": "/3", "icon": "chartDown", "label": "fewer customer returns",
                 "unit": "While output grows: a result, not an activity", "with": "example"}},
    "p05": {"type": "doc", "items": [
        {"label": "Annual objective · Year 1", "icon": "label", "with": 0},
        {"label": "Baseline · target · period", "icon": "clipboard", "with": 1},
        {"label": "Data source named", "icon": "search", "with": 1},
        {"label": "Catchball: is it feasible?", "icon": "sequence", "with": 2},
        {"label": "Agreed from field failures", "icon": "check", "with": "example"}]},
    "p06": {"type": "icons", "items": [
        {"label": "Problem, scope, owner", "icon": "clipboard", "with": 0},
        {"label": "More inspection", "sub": "Rarely a breakthrough", "icon": "search", "tone": "bad", "with": 1},
        {"label": "Impact vs effort", "icon": "scale", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Scan the part barcode", "icon": "barcode", "with": "example"},
            {"label": "Check against the BOM", "icon": "clipboard", "with": "example"},
            {"label": "Wrong part? Blocked", "icon": "lock", "tone": "good", "with": "example"}]}},
    "p07": {"type": "versus", "items": [
        {"label": "Lagging", "sub": "Yield, returns, delivery", "icon": "chartUp", "with": 0},
        {"label": "Leading", "sub": "Audits, setups, training", "icon": "search", "with": 1}],
        "then": {"type": "stat", "value": 98, "suffix": "%", "icon": "check", "label": "pass first time",
                 "unit": "First-pass yield on Arjun's line", "with": "example"}},
    "p08": {"type": "matrix", "prefix": "check", "cols": ["Wrong parts", "Yield", "Energy"],
            "note": "Score the link, not the importance", "items": [
        {"label": "Interlock", "cells": [3, 3, None], "with": "example"},
        {"label": "SMED pilot", "cells": [None, None, 3], "with": "example"}]},
    "p09": {"type": "icons", "items": [
        {"label": "Responsible", "icon": "wrench", "with": 2},
        {"label": "Accountable", "sub": "One owner", "icon": "person", "tone": "good", "with": 0},
        {"label": "Consulted", "icon": "search", "with": 2},
        {"label": "Informed", "icon": "clipboard", "with": 2}]},
    "p10": {"type": "steps", "items": [
        {"label": "Evidence", "with": 0}, {"label": "Scope, baseline", "with": 1},
        {"label": "Objectives", "with": 1}, {"label": "Projects + KPI", "with": 2},
        {"label": "Links, owners", "with": 3}, {"label": "Review rhythm", "with": 3}]},
    "p11": {"type": "compare", "before": {"label": "Today", "value": 90}, "after": {"label": "This year", "value": 98},
            "suffix": "%", "unit": "on-time delivery", "note": "Planning owns it", "with": 0,
            "then": {"type": "icons", "with": "example", "items": [
                {"label": "Readiness dashboard", "sub": "Delivery", "icon": "chartUp", "with": "example"},
                {"label": "Barcode interlock", "sub": "Yield to 99%", "icon": "barcode", "with": "example"},
                {"label": "SMED pilot", "sub": "Changeover 50 → 20 min", "icon": "clock", "with": "example"}]}},
    "p12": {"type": "timeline", "items": [
        {"label": "Exceptions, milestones", "sub": "Daily / weekly", "icon": "calendar", "with": 1},
        {"label": "KPI trends, risks", "sub": "Monthly", "icon": "chartUp", "with": 2},
        {"label": "Still on strategy?", "sub": "Quarterly", "icon": "search", "with": 3}]},
    "p13": {"type": "icons", "items": [
        {"label": "Few outcomes, clear owners", "icon": "person", "tone": "good", "with": 0},
        {"label": "Check links + resources", "icon": "check", "tone": "good", "with": 1},
        {"label": "Everything 'strong'", "icon": "cross", "tone": "bad", "with": 2},
        {"label": "Finished ≠ delivered", "icon": "warning", "tone": "bad", "with": 3}]},
    "p14": {"type": "compare", "before": {"label": "Before", "value": 2}, "after": {"label": "After", "value": 1.2},
            "decimals": 1, "suffix": "%", "unit": "defect rate", "note": "A 40% relative drop · 6-month payback", "with": "example"},
    "p15": {"type": "timeline", "items": [
        {"label": "Baselines, draft matrix", "sub": "Days 1–30", "icon": "clipboard", "with": 0},
        {"label": "Catchball, projects, owners", "sub": "31–60", "icon": "person", "with": 1},
        {"label": "Check links, review, audit", "sub": "61–90", "icon": "search", "with": 2}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "Which of these belongs in the KPIs / targets dimension, not the breakthrough objectives?",
        "options": ["Become world-class in product quality", "Raise first-pass yield to 99% this year", "Delight every customer"],
        "correct": 1,
        "explanation": "A target is measurable, with a number and a date. The others are directional objectives, "
                       "not measures.",
        "q_script": "快速测一下。 下面哪一项属于KPI和指标， 而不是突破性目标？ 给你几秒钟。",
        "a_script": "今年把一次合格率提高到百分之九十九。 指标带有数字和日期。 另外两个是方向， 不是衡量标准。",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "A plant's annual on-time delivery goal has no project linked to it. What should the team "
                    "do FIRST?",
        "options": ["Mark a strong link to the nearest project", "Find or launch a project that can move delivery — or rethink the goal",
                    "Leave it; the KPI will improve on its own"],
        "correct": 1,
        "explanation": "A goal with no supporting project is a gap. Close it with real work, or revise the goal; "
                       "never fill the box with a link that has no mechanism.",
        "q_script": "再来一题， 这次是个情景。 一家工厂的年度交付目标， 没有任何项目关联。 团队首先该做什么？ 好好想一想。",
        "a_script": "找到或启动一个真正能推动交付的项目， 或者重新考虑这个目标。 没有真实机制却画一条连线， 只会掩盖缺口。",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
