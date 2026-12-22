"""yamazumi in Chinese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Chinese neural female voice (zh-CN-XiaoxiaoNeural).

  bash tools/build_hindi.sh yamazumi_zh --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "yz_zh"
NAME = "yamazumi_zh"
LANG = "zh"
VOICE = "zh-CN-XiaoxiaoNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Chinese script for the voice. Longest first.
SPOKEN = {
    "Zero Defects": "零缺陷",
    "Yamazumi": "山积图",
    "Heijunka": "均衡化",
    "Gemba": "现场",
    "TAKT": "节拍",
    "ECRS": "ECRS",
    "SMED": "快速换模",
    "ESD": "ESD",
    "SOP": "SOP",
    "A": "A",
    "B": "B",
    "C": "C",
    "D": "D",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "每天下午， 米拉的机顶盒单元都会落后。 三名操作员在等， 一个人却埋在螺丝堆里。 没有人偷懒。 只是工作堆得不均匀。 在这节课里， 你会学习山积图， 一种简单的图表， "
    "清楚显示工作堆在哪里。 你还会看到， 米拉如何用真实数据， 重新平衡她的生产线。"
)
OUTRO_SCRIPT = (
    "有三件事要记住。 测量真实工作， 而不是最理想情况。 把它和节拍对比， 看看哪里堆积。 谨慎地重新平衡， 绝不牺牲安全或质量。 本周的行动是， 给你线上的一个工位计时， "
    "并对照节拍画出它的柱子。 完成这节课， 你做得很棒。 下一课你会学习零缺陷， 这是课程的最后一课。"
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Yamazumi Is",
        "points": [("A stacked bar chart of work per station", "它是每个工位工作的堆积柱状图"),
                   ("Japanese: 'piling up'", "这个日语词的意思是堆积"),
                   ("Each bar: one operator's tasks", "每根柱子堆叠一名操作员的任务"),
                   ("Above the TAKT line = can't keep up", "任何高于这条线的柱子")],
        "example": "Meera's set-top box cell: four operators, four stacked bars, one TAKT line.",
        "example_cue": "这是米拉的单元",
        "script": "那么什么是山积图？ 它是每个工位工作的堆积柱状图。 这个日语词的意思是堆积。 每根柱子堆叠一名操作员的任务， 以秒为单位。 一条水平线标出节拍时间， 也就是客户需要的节奏。 "
                  "任何高于这条线的柱子， 都跟不上。 它把你的时间研究变成一场平衡讨论。 这是米拉的单元， 有四名操作员。 你已经看出问题了吗？",
    },
    {
        "key": "p02", "num": 2, "title": "Purpose & Benefits",
        "points": [("Imbalance, waiting, overload at a glance", "你一眼就能看到不平衡"),
                   ("Objective basis for staffing", "它给你安排人员的客观依据"),
                   ("Shows where cross-training helps", "它还显示哪里适合交叉培训"),
                   ("Never replaces engineering checks", "但山积图永远不能取代工程检查")],
        "example": "One operator waits while another fights a long screw-fastening job — moving one small "
                   "task could smooth the flow.",
        "example_cue": "在米拉的单元里",
        "script": "何必费这个事？ 因为这张图让问题变得可见。 你一眼就能看到不平衡， 等待和超负荷。 它给你安排人员的客观依据， 而不是凭感觉。 它还显示哪里适合交叉培训。 在米拉的单元里， "
                  "一名操作员在等， 另一名却在拼命拧长螺丝。 挪动一个小任务， 就能让流动更顺。 但山积图永远不能取代工程检查。 首先你需要了解三个关键时间。",
    },
    {
        "key": "p03", "num": 3, "title": "TAKT, Cycle & Work Content",
        "points": [("TAKT: net time ÷ good units needed", "它等于净可用时间"),
                   ("Cycle time: how often a unit leaves", "周期时间是指"),
                   ("Work content: sum of manual tasks", "作业内容是一个产品上手工任务的总和"),
                   ("Keep machine time separate", "机器时间要单独算")],
        "example": "420 net minutes ÷ 840 units = TAKT of 30 seconds. Station B needs 35.",
        "example_cue": "米拉有四百二十分钟净时间",
        "script": "第一个是节拍时间。 它等于净可用时间， 除以客户需要的良品数。 周期时间是指， 一个产品实际离开工位的频率。 作业内容是一个产品上手工任务的总和。 机器时间要单独算。 "
                  "米拉有四百二十分钟净时间。 需求是八百四十件。 所以节拍是三十秒。 她的B工位需要三十五秒。 单靠它能跟上吗？",
    },
    {
        "key": "p04", "num": 4, "title": "Chart Structure",
        "points": [("One bar per operator or station", "每名操作员或每个工位画一根竖柱"),
                   ("Seconds up the side, TAKT line across", "纵轴表示秒数"),
                   ("Each block = a task, in order", "每个彩色方块是一项任务"),
                   ("Colors show task types, not scores", "颜色表示任务类型")],
        "example": "Station A stacks to 22 seconds; Station B reaches 35, well above the line.",
        "example_cue": "在米拉的图里",
        "script": "现在我们来画图。 每名操作员或每个工位画一根竖柱。 纵轴表示秒数。 一条水平线标出节拍。 每个彩色方块是一项任务， 按标准作业顺序堆叠。 颜色表示任务类型， 绝不表示绩效分数。 "
                  "每根柱子都要标明样本和班次。 在米拉的图里， A工位堆到二十二秒。 B工位达到三十五秒， 远高于那条线。 那这些数字从哪里来？",
    },
    {
        "key": "p05", "num": 5, "title": "Reliable Time Study",
        "points": [("Define where each task starts and ends", "明确每项任务从哪里开始"),
                   ("Many cycles, across shifts", "要观察多个周期"),
                   ("Capture walking, stops, changeovers", "走动和小停机也要记录"),
                   ("Separate machine from manual time", "把机器时间和手工操作分开")],
        "example": "Firmware flashing runs while the operator fastens screws, so Meera times each element "
                   "separately.",
        "example_cue": "在米拉的单元里",
        "script": "它们来自现场的真实观察。 图表的好坏取决于数据。 明确每项任务从哪里开始， 在哪里结束。 要观察多个周期， 跨越不同班次， 而不只是最快的一次。 走动和小停机也要记录， "
                  "还有换型。 把机器时间和手工操作分开。 在米拉的单元里， 操作员拧螺丝时， 固件烧录同时在运行。 所以她把每个要素分开计时。 你会发现哪些类型的工作？",
    },
    {
        "key": "p06", "num": 6, "title": "Classifying the Work",
        "points": [("Value-added: what the customer wants", "增值工作按客户想要的方式改变产品"),
                   ("Necessary non-value-added: checks, traceability", "必要的非增值工作"),
                   ("Waste: searching, walking, waiting", "浪费就是寻找"),
                   ("ECRS — but keep quality & safety checks", "挑战每一步")],
        "example": "Meera's operator walks 5 seconds to fetch screws. Point-of-use bins remove that waste.",
        "example_cue": "米拉的操作员走五秒去拿螺丝",
        "script": "你会发现三类工作。 增值工作按客户想要的方式改变产品。 必要的非增值工作， 包括必需的检查和追溯。 浪费就是寻找、 走动和等待。 用ECRS， 挑战每一步， 也就是取消与合并， "
                  "重排与简化。 但绝不能去掉必需的质量或安全检查。 米拉的操作员走五秒去拿螺丝。 使用点料盒就能消除这项浪费。 现在你可以画出现状了。",
    },
    {
        "key": "p07", "num": 7, "title": "Building Current State",
        "points": [("Approved demand → TAKT", "从批准的需求开始"),
                   ("One bar per station, TAKT line drawn", "每个工位画一根柱子"),
                   ("Check the chart against reality", "然后到生产线上走一走"),
                   ("A short bar ≠ spare capacity", "短柱子并不能证明你有富余产能")],
        "example": "TAKT 30 s: A = 22, B = 35, C = 27, D = 20. B is 5 seconds over — the first priority.",
        "example_cue": "这是米拉的现状",
        "script": "从批准的需求开始， 算出节拍。 每个工位画一根柱子， 堆好每项任务， 再画出节拍线。 然后到生产线上走一走， 对照实际检查图表。 这是米拉的现状。 A工位二十二秒， "
                  "B工位三十五秒。 C工位二十七秒， D工位二十秒。 B工位超出节拍五秒。 这是她的首要任务。 还要记住， 短柱子并不能证明你有富余产能。",
    },
    {
        "key": "p08", "num": 8, "title": "Line Balancing",
        "points": [("Move tasks or improve methods", "平衡就是移动可行的任务"),
                   ("Not perfectly equal bars", "目标不是让柱子完全一样高"),
                   ("Respect layout, sequence, skills, checks", "你必须尊重布局和任务顺序"),
                   ("Try ECRS before adding people", "加人之前")],
        "example": "A 5-second labeling task moves from B to D: B = 30, D = 25. Then pilot and re-measure.",
        "example_cue": "米拉找到一项五秒的贴标任务",
        "script": "平衡就是移动可行的任务， 或改进方法， 让每个工位都能跟上节奏。 目标不是让柱子完全一样高。 你必须尊重布局和任务顺序， 还有工装与技能， 以及质量检查。 加人之前， "
                  "先试试ECRS。 米拉找到一项五秒的贴标任务， 它不依赖B的其他工作。 她把它移到D工位。 B降到三十秒， D升到二十五秒。 然后她试运行并重新测量。",
    },
    {
        "key": "p09", "num": 9, "title": "Manpower & Efficiency",
        "points": [("Manual work ÷ TAKT, round up", "把手工作业加起来"),
                   ("Balance efficiency: work vs capacity", "平衡效率把分配的工作"),
                   ("A planning floor, not a promise", "把它当作计划下限"),
                   ("Prove output before cutting people", "绝不要提前裁减操作员")],
        "example": "104 seconds of work at a 30-second TAKT = 4 operators; efficiency about 87%.",
        "example_cue": "米拉的单元有一百零四秒的工作",
        "script": "你到底需要多少人？ 把手工作业加起来， 除以节拍， 再向上取整。 米拉的单元有一百零四秒的工作。 按三十秒的节拍， 就是四名操作员。 平衡效率把分配的工作， 和配置的产能对比。 "
                  "她的大约是百分之八十七。 把它当作计划下限， 而不是承诺。 绝不要提前裁减操作员， 除非已证明能安全稳定地产出良品。",
    },
    {
        "key": "p10", "num": 10, "title": "Bottlenecks & Machines",
        "points": [("Not every long bar is an operator bottleneck", "不是每根长柱子都是操作员瓶颈"),
                   ("Shared machines need their own check", "机器可以在人工作时运行"),
                   ("Split manual, automatic, loading, waiting", "把手工时间"),
                   ("Adjust for uptime, changeovers, yield", "再按开动率")],
        "example": "Two audio testers: 160 units/hour on paper — about 140 good ones in reality.",
        "example_cue": "看屏幕上音响线的两台测试机",
        "script": "这里有个常见错误。 不是每根长柱子都是操作员瓶颈。 机器可以在人工作时运行， 所以共用设备要单独核算产能。 把手工时间、 自动周期、 上下料和等待分开。 再按开动率、 "
                  "换型和一次合格率调整。 看屏幕上音响线的两台测试机。 在纸面上， 它们每小时能处理一百六十件。 但实际上， 大约只有一百四十件良品。 你会提前考虑到这一点吗？",
    },
    {
        "key": "p11", "num": 11, "title": "Mixed-Model Lines",
        "points": [("One chart can hide trouble", "那一张图就可能掩盖问题"),
                   ("Model-specific bars, worst case", "所以要按型号画柱子"),
                   ("Flexible, qualified staff", "安排灵活且合格的人员"),
                   ("Heijunka and SMED smooth the mix", "再用均衡化和快速换模来平顺混线")],
        "example": "Averages 27 s across the mix, but 42 s on the audio model — a long batch piles up work "
                   "fast.",
        "example_cue": "某个工位按混合平均是二十七秒",
        "script": "如果你的线生产多种型号呢？ 那一张图就可能掩盖问题。 某个工位按混合平均是二十七秒。 但在音响型号上， 它需要四十二秒。 连续生产一大批这种型号， 工作很快就会堆积。 "
                  "所以要按型号画柱子， 并检查最坏情况。 安排灵活且合格的人员。 再用均衡化和快速换模来平顺混线。 那怎么知道新的平衡真的有效？",
    },
    {
        "key": "p12", "num": 12, "title": "KPIs & Verification",
        "points": [("A balanced chart is a hypothesis", "平衡后的图只是一个假设"),
                   ("Leading: standard-work adherence", "关注领先指标"),
                   ("Lagging: good output, defects, UPPH", "也关注滞后指标"),
                   ("Check ergonomics with operators", "都要和操作员一起检查人机工程")],
        "example": "Plan attainment counts good units against the plan; first-pass yield counts units "
                   "passing first time.",
        "example_cue": "计划达成率把良品数和计划对比",
        "script": "平衡后的图只是一个假设。 你要用结果来证明。 关注领先指标， 比如标准作业遵守率。 也关注滞后指标， 比如良品产出、 缺陷和人均小时产量。 定义要保持一致。 屏幕上有两个指标， "
                  "看起来相似但含义不同。 计划达成率把良品数和计划对比。 一次合格率统计首次就通过的产品。 任何改动之后， 都要和操作员一起检查人机工程。",
    },
    {
        "key": "p13", "num": 13, "title": "Case: Set-Top Box Cell",
        "points": [("Before: B capped output near 103/hour", "改动前B工位把单元产能"),
                   ("After: B down to 30 seconds", "试运行之后"),
                   ("About 116 good/hour vs 120 theoretical", "产出升到每小时约一百一十六件良品"),
                   ("Done only after two stable weeks", "她在稳定运行两周后才宣布完成")],
        "example": "Short of 120 is normal: uptime and yield always cost something.",
        "example_cue": "这很正常",
        "script": "我们看看米拉的改动效果如何。 改动前B工位把单元产能， 限制在每小时约一百零三件。 试运行之后， B工位降到三十秒。 产出升到每小时约一百一十六件良品。 "
                  "比理论上的一百二十件少一些。 这很正常， 因为开动率和良率总会有损耗。 她在稳定运行两周后才宣布完成。 接下来你会检查什么？",
    },
    {
        "key": "p14", "num": 14, "title": "Do's & Don'ts",
        "points": [("Measure real work, keep data current", "测量真实工作"),
                   ("Involve operators, Quality, Engineering", "让操作员"),
                   ("Protect safety, ESD, testing, traceability", "保护安全和ESD"),
                   ("No best-case times, no headcount cutting", "不要用最理想的周期时间")],
        "example": "Removing a barcode check looks like 6 seconds saved. It's not a balance — it's a "
                   "traceability risk.",
        "example_cue": "去掉条码检查",
        "script": "几条硬规则。 测量真实工作， 并保持数据最新。 让操作员、 质量和工程部门参与。 保护安全和ESD， 还有测试与追溯。 不要用最理想的周期时间。 也不要把山积图变成裁员工具， "
                  "否则大家就不再分享真实数据。 这里有个陷阱。 去掉条码检查， 看起来省了六秒。 这不是平衡。 这是追溯风险。 你的团队能发现吗？",
    },
    {
        "key": "p15", "num": 15, "title": "90-Day Roadmap",
        "points": [("Days 1–30: pilot line, time studies, baseline", "在前三十天"),
                   ("Days 31–60: ECRS, rebalance, qualify", "在接下来的三十天"),
                   ("Days 61–90: verify, update SOPs, expand", "在最后三十天"),
                   ("Keep charts current", "然后要让图表随时保持最新")],
        "example": "An out-of-date chart is worse than no chart at all.",
        "example_cue": "过时的图表比没有图表更糟",
        "script": "准备开始了吗？ 这是一个九十天计划。 在前三十天， 选一条试点线， 收集需求和时间研究， 建立基准图。 在接下来的三十天， 开展ECRS研讨会， 重新平衡并认证操作员。 "
                  "在最后三十天， 验证良率和产出， 更新SOP， 推广到类似的线。 然后要让图表随时保持最新， 每当需求或产品组合变化， 或人员变动时都要更新。 过时的图表比没有图表更糟。",
    },
]

# The picture beside each page's boxes (same layout as the English lesson). Station bars use the
# current state from p07 (TAKT 30 s).
CURRENT = [("A", 22, None), ("B", 35, "bad"), ("C", 27, None), ("D", 20, None)]


def takt_bars(stations, note, unit, with_="example"):
    return {"type": "bars", "label": "TAKT", "value": 30, "suffix": " s", "note": note, "unit": unit,
            "with": with_, "items": [{"label": f"工位 {s}", "value": v, "tone": t, "with": with_}
                                     for s, v, t in stations]}


VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "-", "icon": "stack", "with": 0},
        {"label": "-", "icon": "box", "with": 1},
        {"label": "-", "icon": "person", "with": 2},
        {"label": "TAKT", "icon": "warning", "tone": "bad", "with": 3}],
        "then": takt_bars(CURRENT, "B", "-")},
    "p02": {"type": "icons", "items": [
        {"label": "-", "icon": "search", "with": 0},
        {"label": "-", "icon": "person", "with": 1},
        {"label": "-", "icon": "sequence", "with": 2},
        {"label": "-", "icon": "wrench", "tone": "bad", "with": 3}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "-", "sub": "-", "icon": "screw", "with": "example"},
            {"label": "-", "sub": "-", "icon": "sequence", "with": "example"}]}},
    "p03": {"type": "icons", "items": [
        {"label": "TAKT", "sub": "-", "icon": "clock", "with": 0},
        {"label": "-", "sub": "-", "icon": "sequence", "with": 1},
        {"label": "-", "sub": "-", "icon": "hand", "with": 2},
        {"label": "-", "sub": "-", "icon": "gear", "with": 3}],
        "then": {"type": "stat", "value": 30, "suffix": " s", "icon": "clock", "label": "TAKT",
                 "unit": "420 840", "with": "example"}},
    "p04": takt_bars([("A", 22, None), ("B", 35, "bad")], "B",
                     "TAKT", with_=0),
    "p05": {"type": "flow", "items": [
        {"label": "-", "icon": "pin", "with": 0},
        {"label": "-", "icon": "clock", "with": 1},
        {"label": "-", "icon": "walk", "with": 2},
        {"label": "-", "icon": "gear", "tone": "good", "with": 3}]},
    "p06": {"type": "icons", "items": [
        {"label": "-", "icon": "check", "tone": "good", "with": 0},
        {"label": "-", "icon": "shield", "with": 1},
        {"label": "-", "icon": "cross", "tone": "bad", "with": 2},
        {"label": "ECRS", "icon": "wrench", "with": 3}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "s 5", "sub": "-", "icon": "walk", "with": "example"},
            {"label": "-", "sub": "-", "icon": "tray", "with": "example"}]}},
    "p07": takt_bars(CURRENT, "B s 5", "-"),
    "p08": {"type": "icons", "items": [
        {"label": "-", "icon": "sequence", "with": 0},
        {"label": "-", "icon": "scale", "with": 1},
        {"label": "-", "icon": "clipboard", "with": 2},
        {"label": "ECRS", "icon": "person", "with": 3}],
        "then": takt_bars([("A", 22, None), ("B", 30, "good"), ("C", 27, None), ("D", 25, None)],
                          "s B D 5", "-")},
    "p09": {"type": "stat", "value": 4, "suffix": "-", "icon": "person", "label": "s s TAKT 104 30",
            "unit": "87", "with": "example"},
    "p10": {"type": "icons", "items": [
        {"label": "-", "icon": "person", "with": 0},
        {"label": "-", "icon": "gear", "with": 1},
        {"label": "-", "icon": "clock", "with": 2},
        {"label": "-", "icon": "chartDown", "with": 3}],
        "then": {"type": "compare", "before": {"label": "-", "value": 160}, "after": {"label": "-", "value": 140},
                 "unit": "-", "note": "-", "with": "example"}},
    "p11": {"type": "bars", "label": "TAKT", "value": 30, "suffix": " s", "note": "-",
            "unit": "-", "with": "example", "items": [
        {"label": "-", "value": 27, "with": "example"},
        {"label": "-", "value": 42, "tone": "bad", "with": "example"}]},
    "p12": {"type": "icons", "items": [
        {"label": "-", "icon": "test", "with": 0},
        {"label": "-", "icon": "clipboard", "with": 1},
        {"label": "UPPH", "icon": "chartUp", "with": 2},
        {"label": "-", "icon": "person", "with": 3}]},
    "p13": {"type": "compare", "before": {"label": "-", "value": 103}, "after": {"label": "-", "value": 116},
            "unit": "120", "note": "-", "with": 2},
    "p14": {"type": "icons", "items": [
        {"label": "-", "icon": "clock", "tone": "good", "with": 0},
        {"label": "-", "icon": "person", "tone": "good", "with": 1},
        {"label": "ESD", "icon": "shield", "tone": "good", "with": 2},
        {"label": "-", "icon": "cross", "tone": "bad", "with": 3}]},
    "p15": {"type": "timeline", "items": [
        {"label": "-", "sub": "1 30", "icon": "clock", "with": 0},
        {"label": "ECRS", "sub": "31–60", "icon": "sequence", "with": 1},
        {"label": "SOP", "sub": "61–90", "icon": "chartUp", "with": 2}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "Station 4 runs 33 s against a 30-second TAKT; Station 1 runs 22 s. What should you try "
                    "first?",
        "options": ["Ask station 4's operator to work faster",
                    "Move a feasible task from station 4 to station 1, or improve its method, then pilot and "
                    "re-measure",
                    "Remove a quality check at station 4",
                    "Change the TAKT to 33 seconds"],
        "correct": 1,
        "explanation": "Balancing moves feasible work or improves the method. Pushing people, dropping checks or "
                       "redefining TAKT hides the problem instead of fixing it.",
        "q_script": "快速检查， 这是一个情景题。 四号工位用时三十三秒， 节拍是三十秒。 一号工位用时二十二秒。 你应该先试什么？ 花几秒想一想。",
        "a_script": "找一项可行的任务， 从四号工位移到一号工位， 或改进它的方法。 然后试运行并重新测量。 逼迫员工或取消检查， 都不是平衡。",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "420 net minutes serve demand of 840 good units. What is the TAKT time?",
        "options": ["20 seconds per unit",
                    "30 seconds per unit",
                    "2 seconds per unit",
                    "60 seconds per unit"],
        "correct": 1,
        "explanation": "TAKT = net time ÷ demand = 420 × 60 ÷ 840 = 30 seconds per unit.",
        "q_script": "再来一题。 你的线有四百二十分钟净时间。 需求是八百四十件良品。 你的节拍时间是多少？ 好好想一想。",
        "a_script": "每件三十秒。 把分钟换算成秒， 再除以需求。",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
