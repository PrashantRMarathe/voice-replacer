"""value_stream in Chinese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Chinese neural female voice (zh-CN-XiaoxiaoNeural).

  bash tools/build_hindi.sh value_stream_zh --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "vs_zh"
NAME = "value_stream_zh"
LANG = "zh"
VOICE = "zh-CN-XiaoxiaoNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Chinese script for the voice. Longest first.
SPOKEN = {
    "Value Stream Mapping": "价值流图",
    "Why-Why": "为什么-为什么",
    "Pareto": "帕累托",
    "Kanban": "看板",
    "Kaizen": "改善",
    "Gemba": "现场",
    "TAKT": "节拍",
    "WIP": "WIP",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "一台机顶盒， 组装和测试只要十五分钟。 可它要将近四天， 才能送到客户手里。 这些时间都去哪了？ 在这节课里， 你会学习价值流图。 你会看到如何画出物料和信息的真实流动。 "
    "然后找出等待， 设计更好的未来状态。 我们跟着拉胡尔， 一名优化工程师， 看他如何为工厂的机顶盒线绘图。"
)
OUTRO_SCRIPT = (
    "记住这三件事。 画出真实的流动， 包括物料和信息。 你的前置时间大多藏在等待里， 而不是工作里。 设计一个能验证的未来状态， 然后才削减库存。 这是你本周的行动。 "
    "选一个产品族， 从发货处倒着走， 数一数经过的每一堆库存。 完成这节课， 你做得很好。 下一课你会学习为什么-为什么分析， 找出真正的原因。"
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What a VSM Shows",
        "points": [("One product family, order to delivery", "价值流图展示一个产品族的完整旅程"),
                   ("Material and the information driving it", "它包括物料"),
                   ("Value-added work, waiting, inventory", "它显示增值工作和等待"),
                   ("A shared picture of reality", "它是一张共同的现实图景")],
        "example": "Rahul follows a set-top box from incoming boards to dispatch — including planning "
                   "signals and warehouse release.",
        "example_cue": "拉胡尔跟着一台机顶盒",
        "script": "核心思路是这样的。 价值流图展示一个产品族的完整旅程， 从客户下单到交付。 它包括物料， 也包括驱动物料的信息。 它显示增值工作和等待， 成堆的库存和缓慢的信号。 "
                  "它是一张共同的现实图景， 不是装饰性的流程图。 拉胡尔跟着一台机顶盒， 从来料电路板一直到发货。 他把排产信号和仓库放料都画进去， 不只是产线。 那么对你来说， 什么才算价值？",
    },
    {
        "key": "p02", "num": 2, "title": "Value, Flow & Waste",
        "points": [("Value: what the customer would pay for", "价值就是客户乐意付钱的东西"),
                   ("Needed today, but no value", "有些工作不增值"),
                   ("Pure waste: waiting, transport, rework", "然后是纯粹的浪费")],
        "example": "Rahul's box: 15 minutes built and tested vs 2 days waiting for material release.",
        "example_cue": "拉胡尔的机顶盒",
        "script": "价值就是客户乐意付钱的东西。 它改变产品的形状、 配合或功能， 而且一次做对。 有些工作不增值， 但今天仍然需要， 比如强制检验。 然后是纯粹的浪费， 比如等待、 搬运和返工。 "
                  "拉胡尔的机顶盒， 组装和测试只花十五分钟。 它却要等两天， 等物料放行。 你会先攻哪个？ 几秒钟的装配， 还是几天的等待？",
    },
    {
        "key": "p03", "num": 3, "title": "Product Families & Scope",
        "points": [("Don't map everything at once", "别一次画所有东西"),
                   ("Family: same steps and equipment", "产品族是一组物品"),
                   ("Products × processes grid", "画一个简单的表格"),
                   ("Group products that share a route", "然后把走同一路线的产品归组")],
        "example": "Phones and audio devices share packing but test very differently — so they get separate "
                   "maps.",
        "example_cue": "拉胡尔发现",
        "script": "别一次画所有东西。 产品族是一组物品， 大多走相同的工序和设备。 把无关的产品混在一起， 会掩盖波动， 平均值就开始说谎。 画一个简单的表格， 产品列在左边， 工序列在顶部。 "
                  "然后把走同一路线的产品归组。 拉胡尔发现， 手机和音响设备共用包装， 但测试差别很大。 所以它们各画各的图。 你会先画哪个产品族？",
    },
    {
        "key": "p04", "num": 4, "title": "Symbols & Conventions",
        "points": [("Factory icons: customer and supplier", "工厂图标代表客户和供应商"),
                   ("Process boxes + data boxes", "工序框代表各项作业"),
                   ("Triangles: inventory waiting", "三角形代表等待的库存"),
                   ("Material vs information arrows", "实线箭头传递物料")],
        "example": "Kaizen bursts mark ideas; a timeline splits processing from waiting. Always add a "
                   "legend.",
        "example_cue": "改善爆炸点标出改进机会",
        "script": "价值流图用一套简单的图形语言。 工厂图标代表客户和供应商。 工序框代表各项作业， 下面的数据框写周期时间和换型， 以及开动率和良率。 三角形代表等待的库存。 实线箭头传递物料， "
                  "细箭头传递信息。 改善爆炸点标出改进机会。 底部的时间线， 把加工和等待分开。 各公司符号不同， 所以一定要加图例。 准备好收集真实数据了吗？",
    },
    {
        "key": "p05", "num": 5, "title": "Gemba Walk & Data",
        "points": [("Start at the gemba", "绘图从现场开始"),
                   ("Walk from dispatch back to supplier", "从发货处往回"),
                   ("Time real cycles yourself", "亲自给真实周期计时"),
                   ("Count WIP at every buffer", "数一数每个缓冲区的在制品")],
        "example": "Rahul's system showed one number for test WIP, his physical count another. He reconciled "
                   "them before any math.",
        "example_cue": "拉胡尔的系统显示一个测试在制品数",
        "script": "绘图从现场开始， 也就是实际干活的地方。 从发货处往回， 一直走到供应商。 你会看到真实的排队， 以及物料是拉动还是推动。 亲自给真实周期计时， 多测几次， 别信标准工时。 "
                  "数一数每个缓冲区的在制品。 拉胡尔的系统显示一个测试在制品数。 实物盘点却是另一个。 他先把两者对上， 再做计算。 接下来看看， 客户需要你多快？",
    },
    {
        "key": "p06", "num": 6, "title": "Customer Demand & TAKT",
        "points": [("TAKT: the pace your customer needs", "节拍决定客户需要的节奏"),
                   ("Net time ÷ good units, same period", "用净可用时间"),
                   ("Compare every station against it", "现在把每个工位和它对比")],
        "example": "1,200 good boxes in one shift → TAKT 21 seconds, about 170 an hour. A 24-second station "
                   "can't keep up alone.",
        "example_cue": "拉胡尔的线开一个班",
        "script": "节拍决定客户需要的节奏。 用净可用时间， 除以同一时段内要求的良品数。 净时间不含计划内的休息和停机。 拉胡尔的线开一个班， 每天需要一千二百台良品机顶盒。 "
                  "这样节拍是每台二十一秒， 或每小时约一百七十台。 现在把每个工位和它对比。 有一个工位要二十四秒。 这对你意味着什么？ 它跟不上， 除非再开一个工位并行。",
    },
    {
        "key": "p07", "num": 7, "title": "The Current-State Map",
        "points": [("Demand on the right, work upstream", "把客户需求放在右边"),
                   ("Data under each box", "在每个框下面加上数据"),
                   ("Draw the information flow", "然后画信息流"),
                   ("Check it with your operators", "最后问问你的操作员")],
        "example": "Planning released weekly batches; test could only handle a daily rate — boxes piled up "
                   "in between.",
        "example_cue": "拉胡尔的图暴露了一个错配",
        "script": "现在画现状图。 把客户需求放在右边， 再逐个工序和缓冲区往上游画。 在每个框下面加上数据。 然后画信息流。 包括预测和日计划， 工单和看板信号。 拉胡尔的图暴露了一个错配。 "
                  "排产部门每周批量放料给装配， 但测试只能按日处理。 所以半成品机顶盒在中间堆积。 最后问问你的操作员。 箭头和平常的一天对得上吗？",
    },
    {
        "key": "p08", "num": 8, "title": "Lead Time & Inventory",
        "points": [("Timeline: working vs waiting", "时间线把工作时间和等待时间分开"),
                   ("Waiting = buffer ÷ daily demand", "估算等待时"),
                   ("Value-added ratio: a signal, not proof", "那一点点占比")],
        "example": "Three buffers at 1,200 a day = 3.5 days of waiting vs 15 minutes of processing.",
        "example_cue": "拉胡尔有三个缓冲区",
        "script": "时间线把工作时间和等待时间分开。 估算等待时， 用每个缓冲区的库存除以日需求。 拉胡尔有三个缓冲区， 需求是每天一千二百台。 三个加起来共有三天半的等待。 "
                  "实际加工总共只有十五分钟。 看到差距了吗？ 那一点点占比， 就是增值比。 把它当作信号， 而不是证明所有等待都能消失。 那这些库存为什么在那里？",
    },
    {
        "key": "p09", "num": 9, "title": "Constraints & Causes",
        "points": [("A map shows where, not why", "图告诉你该看哪里"),
                   ("Long queues, expediting, rework loops", "找长队列和频繁催货"),
                   ("Dig deeper: Pareto, five whys, fishbone", "再用帕累托图")],
        "example": "2,000 boxes waiting at test: too few testers, downtime, firmware or batch releases? "
                   "Check before buying.",
        "example_cue": "拉胡尔发现",
        "script": "图告诉你该看哪里， 而不是为什么发生。 找长队列和频繁催货， 还有返工循环。 再用帕累托图， 五问法或鱼骨图深入挖。 拉胡尔发现， 两千台机顶盒在测试前等待。 是测试仪太少吗？ "
                  "还是停机？ 固件不稳定？ 还是大批量放料？ 每种原因都要不同的解决办法。 所以在有人买新测试仪之前， 他先查了数据。 你会先查什么？",
    },
    {
        "key": "p10", "num": 10, "title": "Future State: Flow & Pull",
        "points": [("Continuous flow at or below TAKT", "就用连续流"),
                   ("Capped first-in, first-out lanes", "用一条有硬上限的先进先出通道"),
                   ("Supermarket with pull signals", "用超市加拉动信号"),
                   ("One pacemaker process", "然后选一个定拍工序")],
        "example": "Rahul's design: assembly and packing share a capped lane; boards are pulled from a "
                   "supermarket.",
        "example_cue": "在拉胡尔的设计里",
        "script": "现在设计未来状态。 它必须更好， 也要现实。 只要工序周期不超过节拍， 就用连续流。 做不到的地方， 用一条有硬上限的先进先出通道。 完全连不上流的地方， 用超市加拉动信号。 "
                  "然后选一个定拍工序， 也就是你唯一排产的那个工序。 在拉胡尔的设计里， 装配和包装共用一条限量通道。 电路板从超市拉动。 你的线哪里能流动起来？",
    },
    {
        "key": "p11", "num": 11, "title": "Pitch, Kanban & Refill",
        "points": [("Pitch = TAKT × pack quantity", "节距就是搬运一个标准包装的节奏"),
                   ("Kanban size: lead time and demand", "看板数量取决于补货提前期和需求"),
                   ("Prove replenishment before cutting stock", "先证明补货可行")],
        "example": "Packs of 20 → a 7-minute pitch. A kit lasts 6 minutes but a refill takes 12: more kits, "
                   "or a faster refill.",
        "example_cue": "拉胡尔每个包装装二十台",
        "script": "把生产拉平， 拉动信号就变得可预测。 节距就是搬运一个标准包装的节奏。 它等于节拍乘以包装数量。 拉胡尔每个包装装二十台， 所以节距是七分钟。 看板数量取决于补货提前期和需求。 "
                  "一套料能用六分钟， 但补一次要十二分钟。 所以他需要更多套料， 或更快的补货。 给你一条规则。 削减库存之前， 先证明补货可行。 准备好看完整案例了吗？",
    },
    {
        "key": "p12", "num": 12, "title": "Worked Case Study",
        "points": [("1,200 boxes a day; 4,200 waiting", "需求是每天一千二百台"),
                   ("3.5 days of queue time", "这就是三天半的排队时间"),
                   ("Future state: buffers halved", "他的未来状态把每个缓冲区减半"),
                   ("Validate capacity, material, quality first", "测试产能和物料配送")],
        "example": "Queue time falls to under two days — a 50% cut. But he doesn't flip the switch yet.",
        "example_cue": "排队时间降到两天以内",
        "script": "这是拉胡尔的案例， 数字仅供培训。 需求是每天一千二百台。 现在有四千二百台， 在三个缓冲区里等待。 这就是三天半的排队时间。 他的未来状态把每个缓冲区减半， 降到两千一百台。 "
                  "排队时间降到两天以内。 降幅是百分之五十。 但他还不急着切换。 测试产能和物料配送， 还有质量控制， 能承受更少的缓冲吗？ 你会怎么核实？",
    },
    {
        "key": "p13", "num": 13, "title": "KPIs & Real Benefits",
        "points": [("Measure the whole flow", "衡量整个流动"),
                   ("Lead time, WIP, delivery, FPY", "跟踪前置时间和在制品"),
                   ("Baseline, then verify for weeks", "先定基线"),
                   ("Watch for stock that just moved", "留意那些只是挪了地方的库存")],
        "example": "Lower WIP frees about ₹31 lakh of inventory — cash released once, not profit every year.",
        "example_cue": "拉胡尔降低在制品",
        "script": "衡量整个流动， 而不只是工位速度。 跟踪前置时间和在制品， 还有准时交付和一次合格率。 先定基线， 再用几个有代表性的星期来验证。 留意那些只是挪了地方的库存。 "
                  "这里有个金钱陷阱。 拉胡尔降低在制品， 释放了约三百一十万卢比的库存。 这是一次性释放的现金。 不是每年三百一十万的利润。 你的财务团队能分清吗？ 要如实汇报。",
    },
    {
        "key": "p14", "num": 14, "title": "Governance & 90 Days",
        "points": [("Every function has a role", "价值流优化需要每个职能参与"),
                   ("Days 1–30: pick family, map current", "头三十天"),
                   ("Days 31–60: design future, pilot pull", "接下来三十天"),
                   ("Days 61–90: stabilize, audit, scale", "最后三十天")],
        "example": "Rahul fixed the test bottleneck before cutting its buffer — otherwise the line starves.",
        "example_cue": "拉胡尔先解决了测试瓶颈",
        "script": "价值流优化需要每个职能参与。 排产部门负责排程逻辑。 生产负责流动， 质量负责控制， 物料负责补货。 管理层负责扫清障碍。 头三十天， 选定产品族， 画出现状图。 "
                  "接下来三十天， 设计未来状态， 试点拉动改变。 最后三十天， 稳定审核并推广。 拉胡尔先解决了测试瓶颈， 再削减它的缓冲。 否则产线会断料。 你的第一个试点会是什么？",
    },
    {
        "key": "p15", "num": 15, "title": "Do's, Don'ts & Template",
        "points": [("Update when demand or routing changes", "就更新它"),
                   ("Map real flow, involve operators", "所以要画真实的流动"),
                   ("Cycle time ≠ lead time", "但别把周期时间和前置时间混为一谈"),
                   ("Check capacity before removing buffers", "别拆掉缓冲")],
        "example": "A map with only process boxes isn't a value stream map. It's just a flowchart.",
        "example_cue": "只有工序框的图",
        "script": "好的地图是活的决策工具。 当需求和路线改变， 或主要约束变化时， 就更新它。 所以要画真实的流动， 用一致的单位， 让操作员参与。 要画出返工路径和排产信号。 "
                  "但别把周期时间和前置时间混为一谈。 不要把一次性释放的现金， 叫做年度节约。 在核实产能和补货之前， 别拆掉缓冲。 只有工序框的图， 不是价值流图。 它只是一张流程图。",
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
        "q_script": "快速测一下。 一个缓冲区有两千四百台， 需求是每天一千二百台。 这是几天的库存？ 给你几秒钟。",
        "a_script": "答案是两天。 用等待的数量除以日需求。 这个缓冲区正好是两天的产出。",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "Rahul finds 2,000 boxes waiting at test. What should the team do FIRST?",
        "options": ["Buy another tester right away", "Confirm the cause: capacity, downtime, firmware or batch release",
                    "Cut the buffer in half to force flow"],
        "correct": 1,
        "explanation": "A map shows where to look, not why. Confirm the mechanism first; buying a tester or "
                       "cutting the buffer blindly may fix nothing, or starve the line.",
        "q_script": "再来一题， 这次是个情景。 拉胡尔发现， 两千台机顶盒在测试前等待。 团队应该先做什么？ 好好想一想。",
        "a_script": "先确认原因。 可能是产能或停机， 也可能是固件或大批量放料。 盲目买测试仪或削减缓冲， 可能什么都解决不了， 还会让产线断料。",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
