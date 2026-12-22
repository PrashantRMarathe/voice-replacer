"""uniform_production in Chinese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Chinese neural female voice (zh-CN-XiaoxiaoNeural).

  bash tools/build_hindi.sh uniform_production_zh --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "up_zh"
NAME = "uniform_production_zh"
LANG = "zh"
VOICE = "zh-CN-XiaoxiaoNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Chinese script for the voice. Longest first.
SPOKEN = {
    "Heijunka": "均衡化",
    "Kanban": "看板",
    "Mura": "穆拉",
    "Muri": "穆里",
    "Muda": "穆达",
    "TAKT": "节拍",
    "EPEI": "EPEI",
    "SMED": "快速换模",
    "WIP": "WIP",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "周一要做三千部手机。 周二几乎没活。 到了周三， 测试台被淹没， 加班费不断上涨。 是不是很眼熟？ 在这节课里， 你会学习均衡生产。 你会看到如何均衡数量和品种， "
    "让产线保持真能守住的稳定节奏。 我们跟着卡维娅， 她是一家电子厂的生产计划员， 看她如何稳住一份起伏很大的排程。"
)
OUTRO_SCRIPT = (
    "有三点要记住。 均衡数量和品种， 以匹配真实需求。 相信一个模式之前， 先核对瓶颈和换型。 还要让排程看得见， 并定好变化时的清晰规则。 这是你本周的行动。 "
    "找一种你大批量生产的产品， 画出一个更小的重复模式。 这节课你完成得很棒。 接下来你会绘制整条价值流。"
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "均衡生产的核心思路是这样的",
        "points": [("Leveling — Heijunka", "均衡生产就是均衡排产"),
                   ("Smooth volume and mix", "你要在固定周期内"),
                   ("A steady release pattern", "零散的订单"),
                   ("Match real demand, not equal amounts", "但均衡并不是每样都做一样多")],
        "example": "Kavya's plant builds phones, boxes and audio devices — in small, repeating sequences, "
                   "not all phones first.",
        "example_cue": "卡维娅的工厂生产手机",
        "script": "均衡生产的核心思路是这样的。 均衡生产就是均衡排产。 精益称之为均衡化。 你要在固定周期内， 把生产的数量和品种都抹平。 零散的订单， 会变成稳定的放行模式， 产线真能跟上。 "
                  "但均衡并不是每样都做一样多， 而是让品种和速度匹配真实需求。 卡维娅的工厂生产手机， 机顶盒和音频设备。 她不是先把手机全做完， 而是安排小批量的重复顺序。 这为什么重要？",
    },
    {
        "key": "p02", "num": 2, "title": "Why Leveling Matters",
        "points": [("Demand never arrives evenly", "需求几乎从来不会均匀到来"),
                   ("Chasing spikes: overtime, stock, shaky quality", "如果你追着每个高峰跑"),
                   ("Leveling smooths within a planning window", "均衡能在约定的排产窗口内"),
                   ("You still need some buffer", "你仍然需要一些缓冲")],
        "example": "A big phone order landed on Monday. Kavya spread it across the week, as the delivery "
                   "date allowed.",
        "example_cue": "上周有一笔手机大单",
        "script": "需求几乎从来不会均匀到来。 如果你追着每个高峰跑， 就会带来加班和成品堆积， 还有被催急的供应商和不稳的质量。 均衡能在约定的排产窗口内， 把放行抹平。 它不会消除需求波动， "
                  "你仍然需要一些缓冲。 上周有一笔手机大单， 在周一下达。 卡维娅没有当天全部做完。 她把它分摊到整周， 因为交期允许这样做。 那么工作忙闲不均时， 到底哪里会出问题？",
    },
    {
        "key": "p03", "num": 3, "title": "Mura, Muri & Muda",
        "points": [("Mura: unevenness", "不均衡就是起伏不定"),
                   ("Muri: overburden", "过载就是负担过重"),
                   ("Muda: waste", "浪费就是白白的损失")],
        "example": "Tester handles ~2,000 units a day; assembly released over 3,000 for test in one day — a "
                   "queue piled up.",
        "example_cue": "卡维娅的功能测试台",
        "script": "精益说有三个相连的问题。 不均衡就是起伏不定。 过载就是负担过重。 浪费就是白白的损失。 它们是这样连起来的。 放行不均会造成高峰。 高峰会压垮人员和机器。 "
                  "而超负荷会带来缺陷， 等待和多余库存。 卡维娅的功能测试台， 每天大约处理两千台。 上个月有一天， 装配送测了三千多台。 装配完成了任务， 测试那里却排起了长队。 "
                  "你能在自己产线上看出这条链吗？",
    },
    {
        "key": "p04", "num": 4, "title": "Volume Leveling",
        "points": [("Spread output across a horizon", "数量均衡会把目标产量"),
                   ("Net demand = demand + end stock − stock", "首先要算出净需求"),
                   ("Divide by production days", "然后除以可用的生产天数"),
                   ("Check materials, yield, uptime, staff", "先核对物料和良率")],
        "example": "30,000 units of net need over 5 days = a steady 6,000 good units a day.",
        "example_cue": "卡维娅本周的净需求",
        "script": "先从数量开始。 数量均衡会把目标产量， 分摊到合理的周期里。 首先要算出净需求。 也就是客户需求， 加上你想留的期末库存， 减去手头可用的库存。 然后除以可用的生产天数。 "
                  "卡维娅本周的净需求， 是五天三万台。 也就是每天稳定六千台良品。 但你的产线真能守住吗？ 先核对物料和良率， 还有开机率和人手。",
    },
    {
        "key": "p05", "num": 5, "title": "Mix Leveling",
        "points": [("Small repeating patterns that follow demand", "品种均衡就是按需求"),
                   ("Ratio from demand", "也就是三比二比一"),
                   ("Check changeovers, fixtures, parts", "你必须先核对换型")],
        "example": "3,000 phones, 2,000 boxes, 1,000 audio → 3 : 2 : 1 → Phone–Box–Phone–Audio–Box–Phone.",
        "example_cue": "卡维娅需要三千部手机",
        "script": "再看品种。 品种均衡就是按需求， 用小的模式重复各种产品， 而不是每样一大批。 卡维娅需要三千部手机， 两千台机顶盒和一千台音频设备。 也就是三比二比一。 "
                  "所以六台一轮的顺序可以是， 手机接机顶盒再接手机， 然后音频接机顶盒再接手机。 但要注意一点。 纸上整齐的模式， 不一定就能做出来。 你必须先核对换型， 还有夹具和零件。 "
                  "那么这个模式该跑多快？",
    },
    {
        "key": "p06", "num": 6, "title": "TAKT Time & Pitch",
        "points": [("TAKT: the pace the customer demands", "节拍就是客户需要的节奏"),
                   ("Net time ÷ good units required", "用净可用时间"),
                   ("Pitch: time to release one batch", "节距是放行一批的时间"),
                   ("Average TAKT ≠ every model keeps up", "平均节拍并不能证明")],
        "example": "A unit every 4.2 seconds → a 100-unit pitch of 7 minutes.",
        "example_cue": "卡维娅这个班次",
        "script": "这就要用到节拍。 节拍就是客户需要的节奏。 用净可用时间， 除以需要的良品数。 均衡再按这个节奏， 定出实际的放行顺序。 节距是放行一批的时间， 通常是一百台。 "
                  "卡维娅这个班次， 每四点二秒需要一台。 所以一百台的节距是七分钟。 但要小心。 平均节拍并不能证明， 每个型号都跟得上。 怎么把排程展示给车间？",
    },
    {
        "key": "p07", "num": 7, "title": "The Leveling Box",
        "points": [("A visual schedule", "它是一份可视化的排程"),
                   ("Time slots across, products down", "时间段横排在各列"),
                   ("Cards: what to release, how many", "每个格子里的卡片"),
                   ("Misses and shortages visible", "漏掉的时段和缺料")],
        "example": "Every 30 minutes Kavya's board releases the next lot; kits are prepared in that order.",
        "example_cue": "每隔三十分钟",
        "script": "用均衡箱。 它是一份可视化的排程。 时间段横排在各列， 产品竖排在各行。 每个格子里的卡片， 显示要放行什么， 以及放行多少。 每隔三十分钟， 卡维娅的箱子就放行下一批。 "
                  "备料按这个顺序准备， 而不是图方便。 漏掉的时段和缺料， 一眼就能看出来。 给你的产线做个小测试。 操作员不问任何人， 能否看到下一次放行， 以及该找谁？",
    },
    {
        "key": "p08", "num": 8, "title": "EPEI & Changeover",
        "points": [("Small patterns = more changeovers", "小模式意味着更多换型"),
                   ("EPEI: every part every interval", "EPEI衡量的是"),
                   ("SMED: setup outside stopped time", "所以快速换模很重要")],
        "example": "6 daily changeovers: 20 → 8 minutes = 72 minutes back every day.",
        "example_cue": "卡维娅每天六次换型",
        "script": "小模式意味着更多换型。 EPEI衡量的是， 你多久把每种零件都做一遍。 它的意思是每个零件每个间隔。 卡维娅每天做一遍每个系列， 所以她的EPEI是一天。 每班做两遍反应更快， "
                  "但换型次数也翻倍。 所以快速换模很重要。 你把准备工作移到停机时间之外。 卡维娅每天六次换型， 从二十分钟降到八分钟。 每天就省回七十二分钟。 你的产线在哪里丢时间？",
    },
    {
        "key": "p09", "num": 9, "title": "Bottlenecks & Mixed Models",
        "points": [("Leveling can't beat a capacity limit", "均衡无法突破真正的产能极限"),
                   ("Load stations from the actual mix", "你要按实际品种给每个工位加负荷"),
                   ("Don't block the slowest model", "而如果她把最慢的型号")],
        "example": "40% of units need a 12-second test = about 340 tests/hour vs one tester's ~300. Add a "
                   "second tester.",
        "example_cue": "百分之四十的产品",
        "script": "有个残酷的事实。 均衡无法突破真正的产能极限。 你要按实际品种给每个工位加负荷， 而不是按平均。 卡维娅查看了测试区。 百分之四十的产品， 需要十二秒的测试。 "
                  "也就是每小时大约三百四十次。 一台测试机大约只能做三百次， 这还没算损失。 所以不管顺序怎样， 她都需要第二台测试机。 而如果她把最慢的型号， 排成一个长批次， "
                  "测试机就会被淹没。 你知道你最慢的型号吗？",
    },
    {
        "key": "p10", "num": 10, "title": "Kanban & WIP Control",
        "points": [("Kanban: what to replenish, when", "看板信号告诉仓库"),
                   ("Standard containers, first-in, first-out lanes", "标准容器和先进先出通道"),
                   ("WIP limits stop overproduction", "在制品上限防止上游过量生产"),
                   ("Kitting matched to pitch and mix", "让备料节奏匹配节距和品种")],
        "example": "A set-top box kit was short — the team logged it and followed the approved reschedule "
                   "rule.",
        "example_cue": "上周二有一套机顶盒套件缺料",
        "script": "均衡的排程需要稳定的物料。 看板信号告诉仓库， 该补什么和什么时候补。 标准容器和先进先出通道， 能防止产线断料。 在制品上限防止上游过量生产。 让备料节奏匹配节距和品种。 "
                  "上周二有一套机顶盒套件缺料。 卡维娅的团队没有悄悄换上别的零件。 他们做了记录， 并按批准的改排规则处理。 你的团队会怎么做？",
    },
    {
        "key": "p11", "num": 11, "title": "Handling Demand Changes",
        "points": [("A frozen near-term window", "所以你需要一个排产周期"),
                   ("Floor rescheduling causes chaos", "在车间不停改排会造成混乱"),
                   ("Decide who approves changes", "要定好谁能批准顺序变更")],
        "example": "500 audio devices wanted early: Kavya checked due dates, stock, parts and test capacity "
                   "first.",
        "example_cue": "有天早上一位客户",
        "script": "需求还是会变。 所以你需要一个排产周期， 还要一个冻结或严格管控的近期窗口。 在车间不停改排会造成混乱。 要定好谁能批准顺序变更， 以及为什么。 有天早上一位客户， "
                  "要求提前五百台音频设备。 卡维娅没有直接插队。 她先核对了交期和成品库存， 还有零部件和测试产能。 然后才调整下一批放行时段。 你的产线上谁来批准变更？",
    },
    {
        "key": "p12", "num": 12, "title": "Leveling KPIs",
        "points": [("Track output and stability together", "要同时跟踪产出和稳定性"),
                   ("看排程达成率", "它比较完成量和排定量"),
                   ("WIP days", "在制品天数显示工作等多久"),
                   ("Plus FPY, downtime, overtime", "还要加上一次合格率")],
        "example": "95% of scheduled units done. 12,000 units of WIP = 2 days of output.",
        "example_cue": "卡维娅的产线",
        "script": "怎么知道均衡有没有效果？ 要同时跟踪产出和稳定性。 看排程达成率。 它比较完成量和排定量。 卡维娅的产线， 完成了百分之九十五的排定数量。 在制品天数显示工作等多久。 "
                  "她一万二千台的在制品， 等于两天的产出。 还要加上一次合格率， 停机时间和加班。 否则达成率提高了， 质量却悄悄变差。 你的团队每天看哪些数字？",
    },
    {
        "key": "p13", "num": 13, "title": "Case Study: Shared Line",
        "points": [("Mix 3 : 2 : 1, TAKT 4.2 s", "品种比是三比二比一"),
                   ("60-unit pattern: 30 · 20 · 10", "她试了一个六十台的模式"),
                   ("Check routing, tooling, test limits", "但她先核对了工艺路线"),
                   ("Faster changeovers, no shortcuts", "她加快了换型")],
        "example": "One pattern about every four minutes in theory — but her setups were too slow for that "
                   "pace.",
        "example_cue": "理论上大约每四分钟一轮",
        "script": "我们在卡维娅的共用产线上把这些串起来。 品种比是三比二比一。 平均节拍是四点二秒。 她试了一个六十台的模式。 三十部手机， 二十台机顶盒， 和十台音频设备。 "
                  "理论上大约每四分钟一轮。 但她先核对了工艺路线， 共用工装和每种产品的测试极限。 结果她的换型太慢， 跟不上这个节奏。 那她怎么做的？ 她加快了换型， 而不是硬走不安全的捷径。 "
                  "你会这样做吗？",
    },
    {
        "key": "p14", "num": 14, "title": "Common Mistakes",
        "points": [("按毛时间做均衡", "按毛时间做均衡"),
                   ("Equal quantities for an unequal mix", "硬要各品种数量相等"),
                   ("More output than the line can make", "排的良品产出超过产线真实能力"),
                   ("Skipping first-off checks to catch up", "也绝不要为赶进度跳过首件检验")],
        "example": "Firmware testers down while the board called for boxes: more WIP only moves the "
                   "bottleneck. Escalate.",
        "example_cue": "有一天卡维娅的排程板",
        "script": "纸上的排程看起来很均衡， 车间却可能一团乱。 要注意这些错误。 按毛时间做均衡， 忽略休息和损失。 硬要各品种数量相等， 而客户的品种并不均等。 排的良品产出超过产线真实能力。 "
                  "有一天卡维娅的排程板， 要做机顶盒， 但固件测试机停了。 再多放行只会转移瓶颈。 所以她上报并更新了排程。 也绝不要为赶进度跳过首件检验。",
    },
    {
        "key": "p15", "num": 15, "title": "90-Day Roadmap",
        "points": [("One family, one horizon", "先从小处做起"),
                   ("Days 1–30: demand, mix, TAKT, setups", "在前三十天"),
                   ("Days 31–60: pilot board, kitting, changeovers", "接下来三十天"),
                   ("Days 61–90: verify, standardize, expand", "最后三十天")],
        "example": "Planning sets releases, Production builds, Engineering checks capacity, Quality protects "
                   "controls, Materials keeps kits ready.",
        "example_cue": "排产部门定放行",
        "script": "先从小处做起， 选一个产品系列和一个排产周期。 在前三十天， 摸清需求和品种， 再摸清节拍和瓶颈以及换型。 接下来三十天， 试点均衡板和备料节奏， 以及更快的换型。 "
                  "最后三十天， 验证良率和达成率以及交付。 然后标准化并推广。 给每个人明确角色。 排产部门定放行， 生产部门负责制造， 工程部门核对产能。 质量部门守住管控， "
                  "物料部门备好套件。 谁来负责你的试点？",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "versus", "items": [
        {"label": "All phones first", "sub": "Then boxes, then audio", "icon": "stack", "with": 1},
        {"label": "Small repeating sequences", "sub": "Matched to real demand", "icon": "sequence", "with": "example"}]},
    "p02": {"type": "icons", "items": [
        {"label": "Demand is uneven", "icon": "wave"}, {"label": "Chasing spikes", "sub": "Overtime, stock", "icon": "clock", "tone": "bad"},
        {"label": "Level the releases", "icon": "sequence"}, {"label": "Some buffer", "icon": "box"}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Build it all Monday", "sub": "Overtime, rushed test", "icon": "stack"},
            {"label": "Spread across the week", "sub": "Due date allowed it", "icon": "calendar"}]}},
    "p03": {"type": "flow", "items": [
        {"label": "Mura", "sub": "Uneven releases make peaks", "icon": "wave", "tone": "bad", "with": 0},
        {"label": "Muri", "sub": "Peaks overload people, machines", "icon": "weight", "tone": "bad", "with": 1},
        {"label": "Muda", "sub": "Defects, waiting, inventory", "icon": "trash", "tone": "bad", "with": 2}],
        "then": {"type": "bars", "label": "", "note": "A queue piles up at test", "unit": "units in one day", "with": "example", "items": [
            {"label": "Tester can do", "value": 2000, "tone": "good", "with": "example"},
            {"label": "Released", "value": 3200, "tone": "bad", "with": "example"}]}},
    "p04": {"type": "icons", "items": [
        {"label": "A sensible horizon", "icon": "calendar"}, {"label": "Net demand", "icon": "count"},
        {"label": "÷ production days", "icon": "sequence"}, {"label": "Check it can hold", "icon": "search"}],
        "then": {"type": "stat", "value": 6000, "icon": "chartUp", "label": "good units a day, every day",
                 "unit": "30,000 units of net need ÷ 5 days", "with": "example"}},
    "p05": {"type": "steps", "items": [
        {"label": "Phone", "sub": "P", "with": "example"}, {"label": "Box", "sub": "B", "with": "example"},
        {"label": "Phone", "sub": "P", "with": "example"}, {"label": "Audio", "sub": "A", "with": "example"},
        {"label": "Box", "sub": "B", "with": "example"}, {"label": "Phone", "sub": "P", "with": "example"}]},
    "p06": {"type": "icons", "items": [
        {"label": "TAKT", "sub": "The customer's pace", "icon": "clock", "with": 0},
        {"label": "Net time ÷ good units", "icon": "count", "with": 1},
        {"label": "Pitch", "sub": "Time to release one batch", "icon": "box", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "One unit every 4.2 s", "icon": "clock", "with": "example"},
            {"label": "× a 100-unit batch", "icon": "box", "with": "example"},
            {"label": "= a 7-minute pitch", "icon": "check", "tone": "good", "with": "example"}]}},
    "p07": {"type": "doc", "items": [
        {"label": "Leveling box · shared line", "icon": "calendar", "with": 0},
        {"label": "08:00  Phone · Box · Phone", "icon": "sequence", "with": 1},
        {"label": "08:30  Audio · Box · Phone", "icon": "sequence", "with": 1},
        {"label": "09:00  Next lot: kits ready", "icon": "box", "with": 2},
        {"label": "Missed slot? Visible at once", "icon": "warning", "with": 3}]},
    "p08": {"type": "icons", "items": [
        {"label": "More changeovers", "icon": "sequence", "with": 0},
        {"label": "EPEI", "sub": "Every part every interval", "icon": "calendar", "with": 1},
        {"label": "SMED", "sub": "Setup outside stopped time", "icon": "wrench", "with": 2}],
        "then": {"type": "compare", "before": {"label": "Before", "value": 20}, "after": {"label": "After SMED", "value": 8},
                 "suffix": " min", "unit": "per changeover, six a day", "note": "72 minutes back every day", "with": "example"}},
    "p09": {"type": "bars", "label": "One tester", "value": 300, "note": "short even before losses: add a second tester", "unit": "tests an hour (40% of units need a 12 s test)", "items": [
        {"label": "Tests needed", "value": 343, "tone": "bad", "with": "example"}]},
    "p10": {"type": "icons", "items": [
        {"label": "Kanban signals", "icon": "label"}, {"label": "FIFO lanes", "icon": "sequence"},
        {"label": "WIP limits", "icon": "stack"}, {"label": "Kitting to the pitch", "icon": "tray"}]},
    "p11": {"type": "icons", "items": [
        {"label": "A frozen window", "icon": "lock", "with": 0},
        {"label": "Floor rescheduling", "sub": "Causes chaos", "icon": "warning", "tone": "bad", "with": 1},
        {"label": "Who approves", "icon": "person", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "500 audio wanted early", "icon": "box", "with": "example"},
            {"label": "Check dates, stock, parts, test", "icon": "search", "with": "example"},
            {"label": "Then change the next slots", "icon": "sequence", "tone": "good", "with": "example"}]}},
    "p12": {"type": "icons", "items": [
        {"label": "Output + stability", "icon": "chartUp"}, {"label": "Schedule adherence", "icon": "check"},
        {"label": "WIP days", "icon": "clock"}, {"label": "FPY, downtime, overtime", "icon": "shield"}],
        "then": {"type": "stat", "value": 95, "suffix": "%", "icon": "check", "label": "of scheduled units completed",
                 "unit": "12,000 units of WIP = 2 days of output", "with": "example"}},
    "p13": {"type": "stat", "value": 4.2, "decimals": 1, "suffix": " s", "icon": "clock", "label": "average TAKT, mix 3 : 2 : 1",
            "unit": "phones : set-top boxes : audio", "with": 0,
            "then": {"type": "bars", "label": "", "note": "One pattern about every 4 minutes", "unit": "units in a 60-unit pattern", "with": 1, "items": [
                {"label": "Phones", "value": 30, "with": 1}, {"label": "Boxes", "value": 20, "with": 1},
                {"label": "Audio", "value": 10, "with": 1}]}},
    "p14": {"type": "icons", "items": [
        {"label": "Gross time", "icon": "clock", "tone": "bad"}, {"label": "Equal quantities", "icon": "scale", "tone": "bad"},
        {"label": "Over-planning", "icon": "stack", "tone": "bad"}, {"label": "Skipping first-off", "icon": "warning", "tone": "bad"}]},
    "p15": {"type": "timeline", "items": [
        {"label": "Demand, mix, TAKT, setups", "sub": "Days 1–30", "icon": "clipboard", "with": 1},
        {"label": "Pilot board, kitting, changeovers", "sub": "31–60", "icon": "calendar", "with": 2},
        {"label": "Verify, standardize, expand", "sub": "61–90", "icon": "chartUp", "with": 3}],
        "then": {"type": "icons", "with": "example", "items": [
            {"label": "Planning", "icon": "calendar", "with": "example"}, {"label": "Production", "icon": "wrench", "with": "example"},
            {"label": "Engineering", "icon": "gear", "with": "example"}, {"label": "Quality", "icon": "shield", "with": "example"},
            {"label": "Materials", "icon": "box", "with": "example"}]}},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p06",
        "question": "Kavya needs 3,000 phones, 2,000 boxes and 1,000 audio devices. Which sequence is "
                    "mix-leveled?",
        "options": ["All phones, then all boxes, then all audio", "Phone–Box–Phone–Audio–Box–Phone, repeated",
                    "One of each product, in turn"],
        "correct": 1,
        "explanation": "The repeating pattern follows the 3 : 2 : 1 demand ratio. Big batches create peaks; "
                       "equal quantities ignore the real mix.",
        "q_script": "快速测一下。 卡维娅需要三千部手机， 两千台机顶盒和一千台音频设备。 哪种顺序是品种均衡的？ 给你几秒钟想想。",
        "a_script": "是重复的模式。 手机接机顶盒再接手机， 然后音频接机顶盒再接手机。 它符合需求比例。 数量相等就忽略了真实品种。",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "A customer suddenly wants 500 audio devices early. What should Kavya do FIRST?",
        "options": ["Insert them in the very next slot", "Check due dates, stock, parts and test capacity, then change the slots",
                    "Refuse — the schedule is frozen", "Add overtime and build them all today"],
        "correct": 1,
        "explanation": "Check the impact first, then change the next release slots using the agreed rules. "
                       "Jumping the queue blindly, or refusing outright, both cause trouble.",
        "q_script": "再来一题， 这次是个情景题。 客户突然要提前五百台音频设备。 卡维娅首先该做什么？ 先想一想吧。",
        "a_script": "先核对影响。 交期和成品库存， 零部件和测试产能。 然后按约定的规则， 调整下一批放行时段。 盲目插队或一口回绝， 都会带来麻烦。",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
