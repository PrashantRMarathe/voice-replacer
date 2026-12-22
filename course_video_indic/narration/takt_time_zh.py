"""takt_time in Chinese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Chinese neural female voice (zh-CN-XiaoxiaoNeural).

  bash tools/build_hindi.sh takt_time_zh --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "tt_zh"
NAME = "takt_time_zh"
LANG = "zh"
VOICE = "zh-CN-XiaoxiaoNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Chinese script for the voice. Longest first.
SPOKEN = {
    "Uniform Production": "均衡生产",
    "Yamazumi": "山积图",
    "Heijunka": "均衡化",
    "Kanban": "看板",
    "SMED": "快速换模",
    "TAKT": "节拍",
    "UPPH": "UPPH",
    "UPH": "UPH",
    "WIP": "WIP",
    "SOP": "SOP",
    "A": "A",
    "B": "B",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "罗翰的相机线上， 每台机器看起来都很忙。 上游工位都在拼命赶。 可发货还是一直赶不上卡车。 忙碌的产线， 怎么还会延误？ 这节课你会学习节拍时间， 也就是客户定下的节奏。 "
    "你会看到如何正确计算它， 并用它来平衡产线、 配置人员和运行产线。 我们跟着罗翰， 他是一家相机厂的计划工程师。"
)
OUTRO_SCRIPT = (
    "那么记住三点。 节拍是净可用时间除以客户需求。 它是你需要的节奏， 不是工位实际用的时间。 还要按实际损失来计划， 比如停机和良率， 而不是理论速度。 这周你的行动是： "
    "为你的一条产线计算节拍， 并和你最慢的工位对比。 完成这节课， 你做得很好。 下一课你会学习均衡生产。"
)

# One story thread: Rohan's network-camera plant. 7,200 good cameras/day, 1,200 net
# minutes/day over three shifts -> TAKT 10 s; final test 18 s per unit is the constraint.
# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What TAKT Time Is",
        "points": [("Takt: German for beat, or rhythm", "节拍一词来自德语"),
                   ("The pace that meets customer demand", "它是你必须达到的完成速度"),
                   ("TAKT = net available time ÷ demand", "用净可用时间除以需求")],
        "example": "420 net minutes ÷ 840 cameras = one camera every 30 seconds.",
        "example_cue": "假设一个班次有四百二十分钟",
        "script": "核心思路是这样的。 节拍一词来自德语， 意思是拍子或节奏。 它是你必须达到的完成速度， 这样才能满足客户需求。 公式很简单。 用净可用时间除以需求。 "
                  "假设一个班次有四百二十分钟。 客户需要八百四十台相机。 那就是每三十秒一台相机。 这是操作员实际用的时间吗？ 当然不是。",
    },
    {
        "key": "p02", "num": 2, "title": "Why TAKT Matters",
        "points": [("Links your customer to the shop floor", "节拍把你的客户和车间连接起来"),
                   ("No shared pace → overproduction, WIP", "没有共同的节奏"),
                   ("Plan staffing, balance work, pace materials", "节拍帮你规划人员")],
        "example": "Rohan's assembly built 1,000 cameras ahead of test. Utilization looked great; the trucks "
                   "still left late.",
        "example_cue": "他的装配在测试前积压了一千台相机",
        "script": "节拍把你的客户和车间连接起来。 没有共同的节奏， 前道工位就会过量生产， 在制品越堆越多。 缺料被掩盖， 发货变成一场混乱。 罗翰遇到的正是这种情况。 "
                  "他的装配在测试前积压了一千台相机。 利用率看起来很好。 可卡车还是晚走了。 节拍帮你规划人员、 平衡工作、 控制物料节奏。 但首先你需要正确的数字。 从哪里开始？",
    },
    {
        "key": "p03", "num": 3, "title": "Net Available Time",
        "points": [("Start with shift length", "取你的班次时长"),
                   ("Subtract planned breaks, meetings, cleaning", "再减去计划休息"),
                   ("Don't subtract random downtime here", "但这里不要减去随机停机"),
                   ("Write down your assumptions", "并写下你的假设")],
        "example": "480 min shift − breaks − a short meeting = 420 net minutes.",
        "example_cue": "八小时的班次是四百八十分钟",
        "script": "先从净可用时间开始。 取你的班次时长。 再减去计划休息、 会议和计划清洁。 八小时的班次是四百八十分钟。 扣掉休息和一个短会， 就剩四百二十分钟。 但这里不要减去随机停机。 "
                  "那是你核查产能时再处理的损失。 保持一致， 并写下你的假设。 那公式的另一半呢？",
    },
    {
        "key": "p04", "num": 4, "title": "Customer Demand",
        "points": [("Demand and time: same period", "需求必须和你的时间覆盖同一个周期"),
                   ("Good units needed, not units started", "要用客户需要的良品数"),
                   ("Mixed models: check each one", "在混流产线上"),
                   ("Recalculate when demand or shifts change", "就要重新计算")],
        "example": "Daily demand with one shift's time = nonsense.",
        "example_cue": "把每日需求和一个班次的时间混用",
        "script": "需求必须和你的时间覆盖同一个周期。 如果用每日需求， 也要用每日净时间。 把每日需求和一个班次的时间混用， 得出的结果毫无意义。 要用客户需要的良品数， 而不是你投入的数量。 "
                  "在混流产线上， 总节拍只是一个参考。 但每个型号仍需单独核查产能。 需求或班次一变， 就要重新计算。 那么节拍和周期时间有什么不同？",
    },
    {
        "key": "p05", "num": 5, "title": "TAKT vs Cycle vs Lead Time",
        "points": [("TAKT: the pace you need", "节拍是你需要的节奏"),
                   ("Cycle time: what a station takes", "周期时间是一个工位实际用的时间"),
                   ("Lead time: the whole journey", "前置时间是整个过程"),
                   ("Cycle > TAKT = can't keep up", "如果周期时间比节拍长")],
        "example": "One of Rohan's lines: final test 38 s vs TAKT 30 s. It needed improvement, or a second "
                   "tester.",
        "example_cue": "在罗翰的一条线上",
        "script": "这是最常见的混淆。 节拍是你需要的节奏。 周期时间是一个工位实际用的时间， 在车间实测。 前置时间是整个过程， 包括等待和搬运。 如果周期时间比节拍长， 这个工位就跟不上。 "
                  "在罗翰的一条线上， 终测要三十八秒， 而节拍是三十秒。 它需要改进， 或者加第二台测试机。 一定要先定义起点和终点。",
    },
    {
        "key": "p06", "num": 6, "title": "Pitch, UPH and UPPH",
        "points": [("UPH: the hourly rate you need", "每小时产量"),
                   ("Pitch: time to fill one pack", "节距是装满一个标准包装的时间"),
                   ("UPPH: good output per person-hour", "UPPH衡量每人每小时的良品产出"),
                   ("Theory isn't output", "理论不等于产出")],
        "example": "TAKT 24 s → 150 units an hour. Pack of 20 → a pitch of 8 minutes.",
        "example_cue": "节拍是二十四秒时",
        "script": "节拍还和几个有用的数字相关。 每小时产量， 也就是UPH， 是你需要的小时产出。 节距是装满一个标准包装的时间。 节拍是二十四秒时， 你每小时需要一百五十台。 二十台一包， "
                  "节距就是八分钟。 UPPH衡量每人每小时的良品产出。 但要记住， 理论不等于产出。 实际产出取决于开动率和良率。 那么怎么平衡工作？",
    },
    {
        "key": "p07", "num": 7, "title": "Balancing with Yamazumi",
        "points": [("Time each work element", "把每项作业拆成可重复的作业要素"),
                   ("Stack each operator's work as a bar", "把每个操作员的工作堆成一根柱子"),
                   ("Draw the TAKT line across", "再画出节拍线"),
                   ("Move or redesign within safety & skill", "所以你要调整或重新设计任务")],
        "example": "TAKT 40 s: Operator A has 52 s of work, Operator B only 25 s.",
        "example_cue": "在罗翰的一个单元里",
        "script": "你要用山积图。 把每项作业拆成可重复的作业要素， 并逐一计时。 把每个操作员的工作堆成一根柱子。 再画出节拍线。 任何超出这条线的柱子， 都是超负荷。 在罗翰的一个单元里， "
                  "节拍是四十秒。 操作员A有五十二秒的工作。 操作员B只有二十五秒。 所以你要调整或重新设计任务， 但要在安全和技能允许的范围内。 需要多少人呢？",
    },
    {
        "key": "p08", "num": 8, "title": "Minimum Operators",
        "points": [("Work content ÷ TAKT, round up", "用总的手工作业量除以节拍"),
                   ("A starting point only", "但只把它当作起点"),
                   ("Use a stable time study", "要用稳定的时间研究")],
        "example": "310 s of work ÷ 40 s TAKT = 7.75 → at least 8 operators.",
        "example_cue": "罗翰的单元每台相机有三百一十秒的工作",
        "script": "这里有个快速估算。 用总的手工作业量除以节拍， 再向上取整。 罗翰的单元每台相机有三百一十秒的工作。 节拍是四十秒， 结果是七点七五。 所以你至少需要八名操作员。 "
                  "但只把它当作起点。 走动和补料、 质量检查， 还有技能水平都有影响。 要用稳定的时间研究， 而不是一次最好的周期。 什么在限制你的产出？",
    },
    {
        "key": "p09", "num": 9, "title": "Bottlenecks & Parallel Stations",
        "points": [("The bottleneck limits good output", "它是限制你良品产出的那一步"),
                   ("Capacity = 3,600 ÷ cycle time", "一个工位每小时的产能"),
                   ("Apply uptime and first pass yield", "算上开动率和一次合格率"),
                   ("Evidence before buying a machine", "先核对证据")],
        "example": "Two testers at 50 s = 144 attempts an hour → about 127 good units after uptime and "
                   "yield.",
        "example_cue": "两台测试机",
        "script": "答案是瓶颈。 它是限制你良品产出的那一步。 一个工位每小时的产能， 是三千六百秒除以它的周期时间。 两台测试机， 每台五十秒， 每小时能测一百四十四次。 但测试机会停， "
                  "有些产品会不合格。 算上开动率和一次合格率， 大约是一百二十七台良品。 买新机器之前， 先核对证据。 混流型号又怎样呢？",
    },
    {
        "key": "p10", "num": 10, "title": "Mixed Models & Heijunka",
        "points": [("One TAKT doesn't fit every model", "单一的节拍"),
                   ("Check each model's station times", "所以要核查每个型号的工位时间"),
                   ("Heijunka: level volume and mix", "用均衡化来平衡产量和品种"),
                   ("SMED: cut changeover losses", "再用快速换模减少换型损失")],
        "example": "60% Model A, 40% Model B with a longer test: schedule all the Bs together and test "
                   "drowns.",
        "example_cue": "假设罗翰的需求中",
        "script": "单一的节拍， 并不能保证每个型号都适合。 假设罗翰的需求中， 百分之六十是型号A， 百分之四十是型号B。 型号B需要更长的测试。 如果计划把所有型号B排在一起， "
                  "测试就会被压垮， 尽管平均值看起来没问题。 所以要核查每个型号的工位时间。 用均衡化来平衡产量和品种。 再用快速换模减少换型损失。 那物料呢？",
    },
    {
        "key": "p11", "num": 11, "title": "Material Flow & Kanban",
        "points": [("TAKT sets the material rhythm", "节拍也决定了物料的节奏"),
                   ("Kanban: lead time, container size", "看板数量还取决于前置时间和容器大小"),
                   ("WIP limits between processes", "在工序之间设定在制品上限"),
                   ("Don't release work just to stay busy", "不要只为了让每个工位都忙")],
        "example": "TAKT 30 s, tote of 40 → lasts 20 minutes; replenishment must beat that.",
        "example_cue": "节拍是三十秒时",
        "script": "节拍也决定了物料的节奏。 节拍是三十秒时， 一箱四十个零件能用二十分钟。 所以补料必须在用完之前到达， 并留出一些应对波动的余量。 看板数量还取决于前置时间和容器大小。 "
                  "在工序之间设定在制品上限。 还有一条硬性规定。 不要只为了让每个工位都忙， 就下达新工单。 那么一天该怎么运行？",
    },
    {
        "key": "p12", "num": 12, "title": "Hourly Plan vs Actual",
        "points": [("Planned = net seconds ÷ TAKT", "计划产量等于这一小时的净秒数"),
                   ("Compare actual with plan", "假设你做了一百零八台"),
                   ("Record why: downtime, rejects, material", "现在记录原因"),
                   ("Don't blame operator speed", "不要把每次短缺都归咎于操作员速度")],
        "example": "TAKT 30 s → 120 planned an hour. Made 108 = 90%, a gap of 12.",
        "example_cue": "节拍是三十秒时",
        "script": "用每小时的计划与实际对比板。 计划产量等于这一小时的净秒数， 除以节拍。 节拍是三十秒时， 你计划一百二十台良品相机。 假设你做了一百零八台。 那就是百分之九十， 差了十二台。 "
                  "现在记录原因。 是停机还是不良， 是物料还是人员。 不要把每次短缺都归咎于操作员速度。 准备好看罗翰的完整案例了吗？",
    },
    {
        "key": "p13", "num": 13, "title": "Case Study: Camera Plant",
        "points": [("7,200 good cameras a day, 1,200 net min", "罗翰的工厂每天必须出货"),
                   ("TAKT = 10 seconds", "所以节拍是十秒"),
                   ("Test takes 18 s — the constraint", "但测试要十八秒"),
                   ("Two testers ≈ 353 good/hour vs 360", "两台测试机")],
        "example": "2 testers = 400 attempts/hour on paper → ≈ 353 good with real uptime and yield. Target: "
                   "360.",
        "example_cue": "算上实际开动率和良率",
        "script": "罗翰的工厂每天必须出货， 共七千二百台良品相机。 三个班次共有一千二百分钟净时间。 所以节拍是十秒。 镜头和装配工位都比这快。 但测试要十八秒。 两台测试机， "
                  "纸面上每小时能测四百次。 算上实际开动率和良率， 大约是三百五十三台良品。 目标是三百六十台。 你会怎么做？",
    },
    {
        "key": "p14", "num": 14, "title": "Common Mistakes",
        "points": [("DO use approved demand & net time", "要用已批准的需求和正确的净时间"),
                   ("DO update TAKT when things change", "要更新节拍"),
                   ("DON'T confuse it with cycle time", "不要把它和周期时间混淆"),
                   ("DON'T skip tests, steps or breaks", "也绝不要为了速度跳过SOP步骤")],
        "example": "Rohan improved tester uptime and trimmed the test cycle before buying a third tester.",
        "example_cue": "罗翰提高了测试机开动率",
        "script": "罗翰提高了测试机开动率， 缩短了测试周期， 然后才考虑买第三台测试机。 现在注意常见错误。 要用已批准的需求和正确的净时间。 要更新节拍， 只要需求或班次有变。 "
                  "不要把它和周期时间混淆。 不要用毛班次工时。 也绝不要为了速度跳过SOP步骤、 测试或休息。 你的主管们能解释白板上节拍背后的数字吗？",
    },
    {
        "key": "p15", "num": 15, "title": "90-Day Roadmap",
        "points": [("Days 1–30: demand, net time, cycle times", "在头三十天"),
                   ("Days 31–60: Yamazumi, hourly boards", "在接下来的三十天"),
                   ("Days 61–90: verify output & yield, scale", "在最后三十天"),
                   ("Aim: reliable good output", "记住目标")],
        "example": "Reliable good output at the customer's pace — not keeping every station busy.",
        "example_cue": "那就是按客户的节奏",
        "script": "先从你厂里一条有代表性的产线开始。 在头三十天， 收集需求、 净时间和实际周期时间， 并画出当前的平衡状态。 在接下来的三十天， 试点山积图、 标准作业和每小时计划板。 "
                  "攻克瓶颈。 在最后三十天， 验证产出和良率， 培养后备人员， 然后再推广。 记住目标。 那就是按客户的节奏， 稳定地产出良品。 而不是让每个工位都忙着。",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Takt = beat", "icon": "wave", "with": 0}, {"label": "The pace demand sets", "icon": "clock", "with": 1},
        {"label": "Net time ÷ demand", "icon": "count", "with": 2}],
        "then": {"type": "stat", "value": 30, "suffix": " s", "icon": "camera", "label": "one camera every 30 seconds",
                 "unit": "420 net minutes ÷ 840 cameras", "with": "example"}},
    "p02": {"type": "versus", "items": [
        {"label": "1,000 built ahead of test", "sub": "Busy stations, late trucks", "icon": "stack", "with": "example"},
        {"label": "One shared pace", "sub": "Staffing, balance, materials", "icon": "clock", "with": 2}]},
    "p03": {"type": "flow", "items": [
        {"label": "480 min shift", "icon": "clock", "with": 0},
        {"label": "− breaks, meeting, cleaning", "icon": "calendar", "with": 1},
        {"label": "= 420 net minutes", "sub": "Random downtime is not taken off here", "icon": "check", "tone": "good", "with": "example"}]},
    "p04": {"type": "versus", "items": [
        {"label": "Daily demand ÷ one shift", "sub": "Gives nonsense", "icon": "cross", "with": "example"},
        {"label": "Same period for both", "sub": "Good units, not units started", "icon": "calendar", "with": 0}]},
    "p05": {"type": "icons", "items": [
        {"label": "TAKT", "sub": "The pace you need", "icon": "clock", "with": 0},
        {"label": "Cycle time", "sub": "What a station takes", "icon": "gear", "with": 1},
        {"label": "Lead time", "sub": "The whole journey", "icon": "sequence", "with": 2}],
        "then": {"type": "bars", "label": "", "note": "Test can't keep up: improve it, or add a tester", "unit": "seconds per camera", "with": "example", "items": [
            {"label": "TAKT", "value": 30, "tone": "good", "with": "example"},
            {"label": "Final test", "value": 38, "tone": "bad", "with": "example"}]}},
    "p06": {"type": "icons", "items": [
        {"label": "UPH", "sub": "Hourly rate needed", "icon": "chartUp", "with": 0},
        {"label": "Pitch", "sub": "Time to fill a pack", "icon": "box", "with": 1},
        {"label": "UPPH", "sub": "Good output per person-hour", "icon": "person", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "TAKT 24 s", "icon": "clock", "with": "example"},
            {"label": "= 150 units an hour", "icon": "chartUp", "with": "example"},
            {"label": "Pack of 20 = pitch of 8 min", "icon": "box", "tone": "good", "with": "example"}]}},
    "p07": {"type": "icons", "items": [
        {"label": "Time each element", "icon": "clock"}, {"label": "Stack each operator", "icon": "stack"},
        {"label": "Draw the TAKT line", "icon": "sequence"}, {"label": "Move work, safely", "icon": "person"}],
        "then": {"type": "bars", "label": "TAKT", "value": 40, "suffix": " s", "note": "A is overloaded", "unit": "seconds of work per operator", "with": "example", "items": [
            {"label": "Operator A", "value": 52, "tone": "bad", "with": "example"},
            {"label": "Operator B", "value": 25, "with": "example"}]}},
    "p08": {"type": "icons", "items": [
        {"label": "Work ÷ TAKT, round up", "icon": "count", "with": 0},
        {"label": "A starting point", "icon": "sequence", "with": 1},
        {"label": "Stable time study", "icon": "clock", "with": 2}],
        "then": {"type": "stat", "value": 8, "icon": "person", "label": "operators, at least",
                 "unit": "310 s of work ÷ 40 s TAKT = 7.75, rounded up", "with": "example"}},
    "p09": {"type": "icons", "items": [
        {"label": "The bottleneck", "icon": "warning", "tone": "bad"}, {"label": "3,600 ÷ cycle time", "icon": "count"},
        {"label": "Uptime × yield", "icon": "chartUp"}, {"label": "Evidence first", "icon": "search"}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "2 testers at 50 s", "icon": "test", "with": "example"},
            {"label": "144 attempts an hour", "icon": "count", "with": "example"},
            {"label": "≈ 127 good after uptime, yield", "icon": "check", "tone": "good", "with": "example"}]}},
    "p10": {"type": "versus", "items": [
        {"label": "All the Bs together", "sub": "Test drowns", "icon": "stack", "with": "example"},
        {"label": "Level the mix", "sub": "Heijunka + SMED", "icon": "sequence", "with": 2}]},
    "p11": {"type": "stat", "value": 20, "suffix": " min", "icon": "box", "label": "a tote of 40 parts lasts",
            "unit": "at a 30 s TAKT: replenishment must beat it", "with": "example"},
    "p12": {"type": "bars", "label": "", "note": "90%: a gap of 12. Record why.", "unit": "good cameras in one hour, TAKT 30 s", "items": [
        {"label": "Planned", "value": 120, "with": "example"},
        {"label": "Made", "value": 108, "tone": "bad", "with": "example"}]},
    "p13": {"type": "stat", "value": 10, "suffix": " s", "icon": "clock", "label": "TAKT for 7,200 good cameras a day",
            "unit": "1,200 net minutes ÷ 7,200 cameras", "with": 1,
            "then": {"type": "bars", "label": "Target", "value": 360, "unit": "good cameras an hour, two testers", "with": 3, "items": [
                {"label": "On paper", "value": 400, "with": 3},
                {"label": "Real", "value": 353, "tone": "bad", "with": 3}]}},
    "p14": {"type": "icons", "items": [
        {"label": "Approved demand + net time", "icon": "check", "tone": "good"},
        {"label": "Update when things change", "icon": "sequence", "tone": "good"},
        {"label": "Not cycle time", "icon": "cross", "tone": "bad"},
        {"label": "Never skip tests or breaks", "icon": "warning", "tone": "bad"}]},
    "p15": {"type": "timeline", "items": [
        {"label": "Demand, net time, cycle times", "sub": "Days 1–30", "icon": "clipboard", "with": 0},
        {"label": "Yamazumi, hourly boards", "sub": "31–60", "icon": "stack", "with": 1},
        {"label": "Verify output and yield, scale", "sub": "61–90", "icon": "chartUp", "with": 2}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "A shift has 25,200 net seconds and the customer needs 840 units. What is the TAKT time?",
        "options": ["20 seconds", "30 seconds", "40 seconds"],
        "correct": 1,
        "explanation": "TAKT = net available time ÷ demand = 25,200 ÷ 840 = 30 seconds per unit.",
        "q_script": "快速检查。 一个班次有两万五千二百秒净时间。 客户需要八百四十台。 节拍时间是多少？ 想几秒钟。",
        "a_script": "是三十秒。 节拍就是净可用时间除以需求。 所以每三十秒一台。",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "Final test takes 38 s per unit, but TAKT is 30 s. A manager says: \"Tell the testers to "
                    "go faster.\" What should the team do FIRST?",
        "options": ["Skip part of the test to save time", "Analyze the test station's losses and capacity",
                    "Build extra stock upstream", "Recalculate TAKT using gross shift time"],
        "correct": 1,
        "explanation": "A cycle time above TAKT is a capacity problem. Study the station's losses, cycle and "
                       "uptime, then improve or add verified capacity. Skipping tests or hiding it with stock "
                       "creates new problems.",
        "q_script": "再来一题， 这次是个场景。 终测要三十八秒， 但节拍是三十秒。 一位经理说， 让测试员快点。 团队首先应该做什么？ 好好想一想。",
        "a_script": "先分析测试工位。 研究它的损失、 周期和开动率， 然后改进它， 或者增加经过验证的产能。 跳过测试或囤积库存， 只会制造新问题。",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
