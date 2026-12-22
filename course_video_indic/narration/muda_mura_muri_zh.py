"""muda_mura_muri in Chinese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Chinese neural female voice (zh-CN-XiaoxiaoNeural).

  bash tools/build_hindi.sh muda_mura_muri_zh --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "mm_zh"
NAME = "muda_mura_muri_zh"
LANG = "zh"
VOICE = "zh-CN-XiaoxiaoNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Chinese script for the voice. Longest first.
SPOKEN = {
    "Next Inspection": "下工序检查",
    "Poka Yoke": "防错",
    "TIMWOODS": "TIMWOODS",
    "Heijunka": "均衡化",
    "Gemba": "现场",
    "CCTV": "CCTV",
    "SMED": "快速换模",
    "TAKT": "节拍",
    "Muda": "穆达",
    "Mura": "穆拉",
    "Muri": "穆里",
    "TPM": "TPM",
    "WIP": "WIP",
    "3M": "3M",
    "5S": "5S",
    "M": "M",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "现在是六点钟。 离下班还有一小时， 桑杰的线还差四十台摄像头。 大家都在赶工。 错误在测试处越积越多。 第二天又会重演。 是不是很眼熟？ 在这节课里， 你会学习精益的3M， "
    "也就是Muda、 Mura和Muri。 你会看到浪费、 不均衡和过载， 如何互相助长。 我们跟着桑杰， 他是监控摄像头线的产线主管， 看他如何打破这个循环。"
)
OUTRO_SCRIPT = (
    "所以要记住三件事。 Muda是浪费， Mura是不均衡， Muri是过载。 它们互相助长， 所以要一起改善。 目标是稳定的流动， 而不是让人干得更快。 这周的行动是这样的。 "
    "带一个产品走一遍你的线， 每个M各标出一个例子。 完成这节课， 你做得很好。 下一课你会学习下工序检查， 保护你后面的工序。"
)

# One story thread: Sanjay's CCTV camera assembly line. Big work-order releases,
# WIP waves before test, walking for parts, end-of-shift rush and overtime.
# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "Meet the 3M",
        "points": [("Muda: waste — no value for the customer", "Muda就是浪费"),
                   ("Mura: unevenness — load swings up and down", "Mura就是不均衡"),
                   ("Muri: overburden — beyond safe capacity", "Muri就是过载")],
        "example": "Sanjay's line, in one hour: operators wait for kits (Muda), output swings (Mura), then "
                   "everyone rushes (Muri).",
        "example_cue": "在桑杰的线上",
        "script": "核心思路是这样的。 精益要找出顺畅流动的三个敌人。 Muda就是浪费， 是不为客户增值的工作。 Mura就是不均衡， 负荷忽高忽低。 Muri就是过载， 要求人或机器， "
                  "付出超过安全极限的能力。 在桑杰的线上， 一小时内三者都能看到。 操作员等配套料， 产量忽高忽低， 然后大家都赶工。 那么你应该先对付哪一个？",
    },
    {
        "key": "p02", "num": 2, "title": "How the 3M Connect",
        "points": [("You can't fix them one at a time", "你没法一个一个地解决它们"),
                   ("Mura creates Muri, Muri creates Muda", "不均衡常常造成过载"),
                   ("Chase only the waste and it comes back", "如果你只追着浪费跑")],
        "example": "Monday's huge batch (Mura) → operators and tester rushed (Muri) → defects, rework, "
                   "overtime (Muda).",
        "example_cue": "桑杰的计划员在周一早上",
        "script": "意外的是， 你没法一个一个地解决它们。 不均衡常常造成过载， 过载又造成浪费。 桑杰的计划员在周一早上， 下达了一个超大批次。 这就是Mura。 为了赶上， 操作员匆忙作业， "
                  "测试机一刻不停。 这就是Muri。 接着来了缺陷， 返工和加班。 这就是Muda。 如果你只追着浪费跑， 它会马上回来。 所以我们逐一细看， 先从浪费开始。",
    },
    {
        "key": "p03", "num": 3, "title": "Muda: The Value Test",
        "points": [("Does it change the product the customer needs?", "这一步是否以客户需要的方式"),
                   ("Is it done right the first time?", "是否第一次就做对了"),
                   ("Would the customer pay for it?", "客户是否乐意为它付钱"),
                   ("If not — challenge it", "如果答案是否")],
        "example": "Fitting the lens adds value. Walking to fetch labels, waiting for a kit and testing "
                   "twice do not.",
        "example_cue": "在桑杰的线上装镜头是增值的",
        "script": "怎么识别浪费？ 用一个简单的价值测试。 这一步是否以客户需要的方式， 改变了产品？ 是否第一次就做对了？ 客户是否乐意为它付钱？ 如果答案是否， 就挑战它。 "
                  "在桑杰的线上装镜头是增值的。 走去拿标签就不是。 等配套料， 或者把摄像头测两次， 也都不是。 但没通过测试的步骤， 你都能去掉吗？",
    },
    {
        "key": "p04", "num": 4, "title": "Necessary vs Pure Waste",
        "points": [("Type 1: needed today — simplify it", "有些步骤不增值"),
                   ("Type 2: pure waste — remove it", "第二类是纯粹的浪费"),
                   ("Never call a person waste", "永远不要把人叫做浪费")],
        "example": "Type 1: a required safety check. Type 2: typing the same serial into two systems.",
        "example_cue": "必需的安全检查就是一个例子",
        "script": "并不总是能。 有些步骤不增值， 但你今天仍然需要。 必需的安全检查就是一个例子。 这叫第一类浪费。 要简化它， 或者重新设计， 让它不再需要。 第二类是纯粹的浪费， "
                  "比如把同一个序列号输进两个系统。 直接去掉它。 还有一条你必须遵守的规则。 永远不要把人叫做浪费。 浪费存在于流程中。 你的任务是让工作更轻松也更安全。 那么浪费长什么样？",
    },
    {
        "key": "p05", "num": 5, "title": "The 8 Wastes: TIMWOODS",
        "points": [("Transport · Inventory · Motion · Waiting", "运输和库存"),
                   ("Overproduction · Over-processing", "过量生产和过度加工"),
                   ("Defects · unused Skills", "还有缺陷和未被利用的技能"),
                   ("Waste walk: follow one product", "桑杰做了一次浪费巡查")],
        "example": "Sanjay's waste walk: 3 kit waits in 2 hours, long walks for labels, a wall of WIP before "
                   "test.",
        "example_cue": "两小时里三次等配套料",
        "script": "用一个词记住八大浪费： TIMWOODS。 运输和库存， 动作和等待。 过量生产和过度加工。 还有缺陷和未被利用的技能。 桑杰做了一次浪费巡查。 他跟着一台摄像头， "
                  "从配套走到包装， 记下看到的一切。 两小时里三次等配套料。 为拿标签走很远的路。 测试前还有一大堆在制品。 这八种里， 你会在自己线上最先发现哪一种？",
    },
    {
        "key": "p06", "num": 6, "title": "Mura: Unevenness",
        "points": [("Big batches, then nothing", "大批次一来"),
                   ("物料来得断断续续", "物料来得断断续续"),
                   ("Same job, different methods", "两个操作员用不同方法"),
                   ("Averages hide the peaks and valleys", "平均值看起来不错")],
        "example": "Sanjay's hourly board: 60, then 105, then 70. The average looks fine; the line doesn't.",
        "example_cue": "看看桑杰的每小时产量板",
        "script": "现在说说Mura。 它是需求， 工作量或流动上的不均衡。 大批次一来， 然后又什么都没有。 物料来得断断续续。 两个操作员用不同方法， 做同一件工作。 看看桑杰的每小时产量板。 "
                  "先是六十， 然后一百零五， 然后七十。 平均值看起来不错。 但你的线不是活在平均值里。 它活在那些高峰和低谷里。 而高峰会给某个人施加压力。 你觉得是谁来买单？",
    },
    {
        "key": "p07", "num": 7, "title": "Muri: Overburden",
        "points": [("People: lifting, reaches, alarms, too little training", "对人来说是搬重物"),
                   ("Machines: past rated load, skipped maintenance", "对机器来说是超过额定负荷运行"),
                   ("Leads to fatigue, errors, breakdowns", "Muri会导致疲劳")],
        "example": "An operator reaches above shoulder height 120 times an hour; the tester runs through "
                   "every break.",
        "example_cue": "桑杰的一位操作员",
        "script": "人和机器来买单。 这就是Muri， 负担过重。 对人来说是搬重物， 别扭的伸手， 太多的警报， 或者培训太少。 对机器来说是超过额定负荷运行， 还有为了产量跳过保养。 "
                  "桑杰的一位操作员， 每小时要把手伸过肩膀一百二十次。 测试机连休息时间也不停。 Muri会导致疲劳， 错误和故障。 那么三者是怎么叠加的？",
    },
    {
        "key": "p08", "num": 8, "title": "When All Three Collide",
        "points": [("4 hours of demand in one release", "四小时的需求"),
                   ("Stations built ahead — WIP piled up", "前面的工位提前生产"),
                   ("Test became the bottleneck", "测试成了瓶颈"),
                   ("Overtime, rushing, defects, rework", "主管们加人又加班")],
        "example": "Looked like 'low test capacity'. Really: uneven release (Mura) + rushing (Muri) + rework "
                   "(Muda).",
        "example_cue": "看起来像是测试产能问题",
        "script": "周一发生了这样的事。 四小时的需求， 一次性下达。 前面的工位提前生产， 在制品堆了起来。 测试成了瓶颈。 主管们加人又加班。 操作员匆忙作业， 缺陷上升， "
                  "返工让测试负荷更重。 看起来像是测试产能问题。 但在这个故事里， 你能看到全部三个M。 那么怎样在自己的线上找到它们？",
    },
    {
        "key": "p09", "num": 9, "title": "Finding 3M at the Gemba",
        "points": [("Watch before you change anything", "在改变任何东西之前先观察"),
                   ("Record times, waits, walks, WIP, rework", "记录周期时间"),
                   ("Ask operators what's hard", "然后问操作员"),
                   ("Check the data before choosing a fix", "然后先核对数据")],
        "example": "Sanjay tagged each finding Muda, Mura or Muri. A 20-minute kit wait got two tags: waste "
                   "and unevenness.",
        "example_cue": "桑杰给每个发现贴标签",
        "script": "先到现场去， 在改变任何东西之前先观察。 选一个产品族， 跟着它走。 记录周期时间， 等待和走动， 以及在制品和返工。 然后问操作员， 什么让工作困难， 不均衡或不安全。 "
                  "他们通常知道。 桑杰给每个发现贴标签， Muda、 Mura或Muri。 有些得了两个标签。 二十分钟的等料， 既是浪费也是不均衡。 然后先核对数据， 再选择改进方法。",
    },
    {
        "key": "p10", "num": 10, "title": "Tools to Remove Muda",
        "points": [("5S: less searching and walking", "5S减少寻找和走动"),
                   ("Standard work: the best, safest method", "标准作业定下最好"),
                   ("Poka Yoke: stop errors at the source", "防错从源头阻止错误"),
                   ("SMED and TPM: changeovers, reliability", "快速换模缩短换型时间"),
                   ("Root cause analysis: no repeat defects", "根本原因分析能阻止缺陷重复出现"),
                   ("Don't automate a waste", "不要把浪费自动化")],
        "example": "Labels and screws moved to racks at each station: walking dropped from 40 m to 8 m.",
        "example_cue": "桑杰把标签和螺丝",
        "script": "我们开始去除浪费。 5S减少寻找和走动。 标准作业定下最好， 最安全的方法。 防错从源头阻止错误。 快速换模缩短换型时间， TPM让设备保持可靠。 "
                  "根本原因分析能阻止缺陷重复出现。 桑杰把标签和螺丝， 移到每个工位的料架上。 走动从四十米降到八米。 不过有一个提醒。 不要把浪费自动化。 那只会让它更快。",
    },
    {
        "key": "p11", "num": 11, "title": "Tools to Level Mura",
        "points": [("Heijunka: level volume and mix", "均衡化同时平衡产量和品种"),
                   ("TAKT links your pace to demand", "节拍时间把你的节奏和客户需求连起来"),
                   ("Release every pitch, not in waves", "所以他现在按每个节距下达工作"),
                   ("Pull and first-in, first-out lanes", "拉动信号和先进先出通道")],
        "example": "TAKT = 27,000 s ÷ 450 cameras = one camera every 60 seconds.",
        "example_cue": "桑杰的班次有两万七千秒工作时间",
        "script": "接下来要让流动平顺。 均衡化同时平衡产量和品种。 节拍时间把你的节奏和客户需求连起来。 桑杰的班次有两万七千秒工作时间。 客户需要四百五十台摄像头。 也就是每六十秒一台。 "
                  "所以他现在按每个节距下达工作， 而不是一波一波。 拉动信号和先进先出通道， 让它保持稳定。 节拍是节奏， 不是鞭子。 那么你怎样保护员工？",
    },
    {
        "key": "p12", "num": 12, "title": "Tools to Relieve Muri",
        "points": [("Balance each station to TAKT", "让每个工位平衡到节拍"),
                   ("Reaches and lifts in a safe zone", "把伸手和搬举保持在安全区内"),
                   ("Fixtures where hands hold parts", "加上夹具和治具"),
                   ("Respect machine limits and maintenance", "尊重机器的极限")],
        "example": "A fixture now holds the camera during screwing; the high bin moved down into easy reach.",
        "example_cue": "桑杰加了一个夹具",
        "script": "设计工作， 让它适合人和机器。 让每个工位平衡到节拍， 用真实的周期时间。 把伸手和搬举保持在安全区内。 加上夹具和治具， 用在手扶零件的地方。 尊重机器的极限， "
                  "绝不为保产量跳过保养。 桑杰加了一个夹具， 在拧螺丝时固定摄像头。 高处的料盒移到了好拿的位置。 永远不要按百分之百的利用率做计划。 那么怎样把这一切结合起来？",
    },
    {
        "key": "p13", "num": 13, "title": "An 8-Step 3M Method",
        "points": [("Define, then observe at the gemba", "先定义问题"),
                   ("Classify into the three Ms", "把看到的归入三类"),
                   ("Measure a baseline, find root causes", "先测量基线"),
                   ("Test small changes with PDCA", "小规模测试改变"),
                   ("Standardize, keep auditing", "一个改变有效")],
        "example": "Sanjay's baseline: hourly output swinging widely, 2.5 hours of overtime a day.",
        "example_cue": "桑杰的基线很清楚",
        "script": "用一个简单的八步法。 先定义问题， 再到现场观察。 把看到的归入三类， 也就是三个M。 先测量基线， 再找出根本原因。 小规模测试改变， 用计划执行检查处置的循环。 "
                  "一个改变有效， 就把它定为新标准， 并持续审核。 桑杰的基线很清楚。 每小时产量波动很大， 加班每天两个半小时。 现在来看他的结果。",
    },
    {
        "key": "p14", "num": 14, "title": "Case Study: CCTV Line",
        "points": [("Smaller, steady releases + first-in, first-out lane", "更小更稳定的下达"),
                   ("Parts and labels at the point of use", "零件和标签放在使用点"),
                   ("Release matched to test capacity", "按测试产能下达工作"),
                   ("Hourly board, problems raised early", "还有一块每小时产量板")],
        "example": "After 6 weeks: hourly swing almost gone, overtime close to zero, first pass yield up to "
                   "98%.",
        "example_cue": "六周之后",
        "script": "桑杰改了这些。 更小更稳定的下达， 测试前设一条先进先出通道。 零件和标签放在使用点。 按测试产能下达工作。 还有一块每小时产量板， 让问题早点提出， 不用等到六点。 "
                  "六周之后， 每小时的波动几乎消失。 加班降到接近零。 一次合格率升到百分之九十八。 注意他没有要求任何人干得更快。 那么你怎样证明它能持续？",
    },
    {
        "key": "p15", "num": 15, "title": "KPIs & Sustaining",
        "points": [("Flow: lead time, WIP", "对于流动"),
                   ("Mura: hourly output range", "对于Mura"),
                   ("Quality: FPY, rework", "对于质量"),
                   ("Muri: overtime, ergonomic risk", "对于Muri")],
        "example": "Units per hour up, but quality down and overtime up? You've only moved the loss.",
        "example_cue": "如果每小时产量上升",
        "script": "三个M都要衡量， 不只是产量。 对于流动， 跟踪交付周期和在制品。 对于Mura， 跟踪每小时产量的极差， 不只看平均值。 对于质量， 跟踪一次合格率和返工。 对于Muri， "
                  "关注加班和人机工程风险。 永远不要只追一个数字。 如果每小时产量上升， 但质量下降， 加班增加， 你只是把损失挪了个地方。 每周都要在现场持续复盘。",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Muda", "sub": "Waste: waiting for kits", "icon": "trash", "tone": "bad"},
        {"label": "Mura", "sub": "Unevenness: output swings", "icon": "wave", "tone": "bad"},
        {"label": "Muri", "sub": "Overburden: everyone rushes", "icon": "weight", "tone": "bad"}]},
    "p02": {"type": "flow", "items": [
        {"label": "Mura", "sub": "A huge Monday batch", "icon": "wave", "tone": "bad", "with": 1},
        {"label": "Muri", "sub": "Rushing; the tester never rests", "icon": "weight", "tone": "bad", "with": "example"},
        {"label": "Muda", "sub": "Defects, rework, overtime", "icon": "trash", "tone": "bad", "with": "example"}]},
    "p03": {"type": "versus", "items": [
        {"label": "Walking for labels", "sub": "No value (nor waiting, testing twice)", "icon": "walk", "with": "example"},
        {"label": "Fitting the lens", "sub": "Adds value", "icon": "camera", "with": "example"}]},
    "p04": {"type": "icons", "items": [
        {"label": "Type 1: simplify", "sub": "A required safety check", "icon": "shield"},
        {"label": "Type 2: remove", "sub": "One serial typed twice", "icon": "cross", "tone": "bad"},
        {"label": "People are never waste", "sub": "Waste lives in the process", "icon": "person", "tone": "good"}]},
    "p05": {"type": "steps", "items": [
        {"label": "Transport", "sub": "T", "with": 0}, {"label": "Inventory", "sub": "I", "with": 0},
        {"label": "Motion", "sub": "M", "with": 0}, {"label": "Waiting", "sub": "W", "with": 0},
        {"label": "Overproduction", "sub": "O", "with": 1}, {"label": "Over-processing", "sub": "O", "with": 1},
        {"label": "Defects", "sub": "D", "with": 2}, {"label": "Unused skills", "sub": "S", "with": 2}]},
    "p06": {"type": "bars", "label": "Average", "note": "looks fine, hides the swings", "unit": "Sanjay's hourly board: cameras per hour", "items": [
        {"label": "Hour 1", "value": 60, "with": "example"},
        {"label": "Hour 2", "value": 105, "tone": "bad", "with": "example"},
        {"label": "Hour 3", "value": 70, "with": "example"}]},
    "p07": {"type": "icons", "items": [
        {"label": "People", "sub": "Lifting, reaches, alarms", "icon": "person", "tone": "bad", "with": 0},
        {"label": "Machines", "sub": "Past rated load", "icon": "gear", "tone": "bad", "with": 1}],
        "then": {"type": "stat", "value": 120, "icon": "hand", "label": "reaches above shoulder height",
                 "unit": "every hour, for one operator", "with": "example"}},
    "p08": {"type": "flow", "items": [
        {"label": "4 hours of demand at once", "icon": "wave", "tone": "bad"},
        {"label": "WIP piles up", "icon": "stack", "tone": "bad"},
        {"label": "Test becomes the bottleneck", "icon": "test", "tone": "bad"},
        {"label": "Overtime, rushing, rework", "icon": "clock", "tone": "bad"}]},
    "p09": {"type": "icons", "items": [
        {"label": "Watch first", "icon": "search"}, {"label": "Record it", "icon": "clipboard"},
        {"label": "Ask operators", "icon": "person"}, {"label": "Check the data", "icon": "chartUp"}]},
    "p10": {"type": "icons", "items": [
        {"label": "5S", "icon": "tray", "with": 0}, {"label": "Standard work", "icon": "clipboard", "with": 1},
        {"label": "Poka Yoke", "icon": "key", "with": 2}, {"label": "SMED + TPM", "icon": "wrench", "with": 3},
        {"label": "Root cause", "icon": "search", "with": 4}],
        "then": {"type": "compare", "before": {"label": "Before", "value": 40}, "after": {"label": "After", "value": 8},
                 "suffix": " m", "unit": "walking per camera", "note": "80% less walking", "with": "example"}},
    "p11": {"type": "icons", "items": [
        {"label": "Heijunka", "sub": "Level volume and mix", "icon": "sequence", "with": 0},
        {"label": "TAKT", "sub": "Pace set by demand", "icon": "clock", "with": 1}],
        "then": {"type": "stat", "value": 60, "suffix": " s", "icon": "camera", "label": "one camera every 60 seconds",
                 "unit": "27,000 s of work time ÷ 450 cameras", "with": "example"}},
    "p12": {"type": "icons", "items": [
        {"label": "Balance to TAKT", "icon": "scale"}, {"label": "Safe reach zone", "icon": "person"},
        {"label": "Fixtures and jigs", "icon": "wrench"}, {"label": "Machine limits", "icon": "gear"}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Hands hold the camera", "sub": "High bin above the shoulder", "icon": "hand"},
            {"label": "A fixture holds it", "sub": "Bin moved into easy reach", "icon": "wrench"}]}},
    "p13": {"type": "steps", "items": [
        {"label": "Define", "with": 0}, {"label": "Observe", "with": 0}, {"label": "Classify 3M", "with": 1},
        {"label": "Measure", "with": 2}, {"label": "Find causes", "with": 2}, {"label": "Test (PDCA)", "with": 3},
        {"label": "Standardize", "with": 4}, {"label": "Audit", "with": 4}]},
    "p14": {"type": "flow", "items": [
        {"label": "Small, steady releases", "icon": "sequence", "tone": "good"},
        {"label": "Parts at point of use", "icon": "tray", "tone": "good"},
        {"label": "Release = test capacity", "icon": "test", "tone": "good"},
        {"label": "Hourly board", "icon": "chartUp", "tone": "good"}],
        "then": {"type": "stat", "value": 98, "suffix": "%", "icon": "check", "label": "first pass yield after 6 weeks",
                 "unit": "Overtime close to zero. Nobody worked faster.", "with": "example"}},
    "p15": {"type": "icons", "items": [
        {"label": "Flow", "sub": "Lead time, WIP", "icon": "clock"},
        {"label": "Mura", "sub": "Hourly range", "icon": "wave"},
        {"label": "Quality", "sub": "FPY, rework", "icon": "check"},
        {"label": "Muri", "sub": "Overtime, ergonomics", "icon": "weight"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p07",
        "question": "Hourly output on a line reads 60, 105, 70, 110. Which M does this show most clearly?",
        "options": ["Muda — waste", "Mura — unevenness", "Muri — overburden"],
        "correct": 1,
        "explanation": "Output swinging hour to hour is Mura: unevenness in load and flow. Left alone, it "
                       "usually creates Muri (rushing) and then Muda (defects, overtime).",
        "q_script": "快速检查。 一条线的每小时产量一直在波动， 在六十到一百一十之间。 这最清楚地体现了哪个M？ 给自己几秒钟。",
        "a_script": "是Mura， 也就是负荷不均。 负荷每小时都在波动。 放任不管， 它通常会导致赶工， 然后产生浪费。",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "A supervisor hits the daily plan by adding two hours of overtime every day. What should "
                    "the team do FIRST?",
        "options": ["Ask operators to work faster", "Add more overtime to build a buffer",
                    "Observe the flow and find the Mura and Muri behind the shortfall",
                    "Buy another tester"],
        "correct": 2,
        "explanation": "Overtime hides the problem. Go to the gemba and find the unevenness and overburden "
                       "causing the loss, then level and rebalance. Speed-ups, buffers or new machines just move "
                       "the loss.",
        "q_script": "再来一题， 这次是个场景。 一位主管每天靠加班两小时来完成计划。 团队首先应该做什么？ 好好想一想。",
        "a_script": "先去观察流动。 找出产量缺口背后的不均衡和过载， 然后做均衡和再平衡。 加班只会掩盖问题。",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
