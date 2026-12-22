"""zero_defects in Chinese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Chinese neural female voice (zh-CN-XiaoxiaoNeural).

  bash tools/build_hindi.sh zero_defects_zh --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "zd_zh"
NAME = "zero_defects_zh"
LANG = "zh"
VOICE = "zh-CN-XiaoxiaoNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Chinese script for the voice. Longest first.
SPOKEN = {
    "Zero Defects": "零缺陷",
    "Poka Yoke": "防错",
    "Crosby": "克劳士比",
    "Jidoka": "自働化",
    "Andon": "安灯",
    "PFMEA": "PFMEA",
    "DPMO": "DPMO",
    "Cpk": "Cpk",
    "PPM": "PPM",
    "FPY": "FPY",
    "SOP": "SOP",
    "SKU": "SKU",
    "Cp": "Cp",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "一个连接器， 没有插到位。 它通过了每一道目检。 结果四百部手机返工。 是不是很眼熟？ 在这节课里， 你会学习零缺陷。 你会看到如何诚实地衡量质量， "
    "以及如何让这类错误不可能发生。 我们跟着普丽娅， 她是手机装配线的线体工程师， 看她怎么做到。"
)
OUTRO_SCRIPT = (
    "记住三件事。 预防缺陷， 而不只是检查缺陷。 诚实地衡量， 定义要清晰。 出了问题时， 修正系统， 而不是责怪人。 这周你的行动是， 在线上挑一个反复出现的缺陷， "
    "问问怎样让它不可能发生。 恭喜你完成这节课， 也完成了从头到尾的整套课程。 现在就去你的线上做一项改进吧。"
)

# Each page: title, 2-5 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "Meaning & Philosophy",
        "points": [("Every defect is preventable", "零缺陷把每个缺陷都看作可以预防的"),
                   ("Right the first time", "你的目标是每件产品第一次就做对"),
                   ("Design and control the process", "靠好好设计和控制过程"),
                   ("A discipline, not a promise", "这是一种纪律")],
        "example": "Priya's line: a station now confirms the connector is seated before electrical test.",
        "example_cue": "在普丽娅的线上",
        "script": "核心思路是这样的。 零缺陷把每个缺陷都看作可以预防的， 而不是做生意的正常成本。 你的目标是每件产品第一次就做对。 那该怎么做？ 靠好好设计和控制过程。 这是一种纪律， "
                  "而不是保证永远不出错。 在普丽娅的线上， 现在有一个工位， 在电测前确认连接器已插到位。 那么这个想法从哪里来？",
    },
    {
        "key": "p02", "num": 2, "title": "History & Business Value",
        "points": [("Crosby, 1960s: quality = meeting requirements", "菲利普·克劳士比"),
                   ("Lean adds built-in quality & mistake-proofing", "现代精益又加上内建质量"),
                   ("Fix the system, not the person", "你要修正系统"),
                   ("Leaders remove barriers; operators stop & react", "领导者清除障碍")],
        "example": "To win leaders' support, you need to show the money.",
        "example_cue": "但要赢得这种支持",
        "script": "菲利普·克劳士比， 在二十世纪六十年代让零缺陷出名。 他的定义很简单。 质量就是满足明确定义的要求。 现代精益又加上内建质量、 标准作业和防呆措施。 关键的转变在这里。 "
                  "出现缺陷时， 你要修正系统， 而不是责怪个人。 领导者清除障碍， 并信任操作员停线和响应。 但要赢得这种支持， 你得把这笔账算清楚。",
    },
    {
        "key": "p03", "num": 3, "title": "Cost of Poor Quality",
        "points": [("Internal failure: scrap, rework, retest", "内部失败包括报废"),
                   ("External failure: warranty, returns", "外部失败包括保修索赔和退货"),
                   ("Hidden: delays, handling, lost capacity", "然后是隐性成本"),
                   ("Prevention costs far less", "预防的成本要低得多")],
        "example": "Priya's line: 400 reworked phones = ₹32,000 of direct rework — before a single late "
                   "shipment.",
        "example_cue": "上个月普丽娅的线返工了四百部手机",
        "script": "劣质成本比你想的更高。 内部失败包括报废、 返工和重测。 外部失败包括保修索赔和退货。 然后是隐性成本， 比如延误、 额外搬运和产能损失。 上个月普丽娅的线返工了四百部手机。 "
                  "光直接返工就是三万二千卢比， 这还没算任何一次延迟发货。 预防的成本要低得多。 那么怎样衡量质量在哪里流失？",
    },
    {
        "key": "p04", "num": 4, "title": "FTR, FPY & RTY",
        "points": [("First Time Right: no correction at all", "一次做对"),
                   ("First Pass Yield: pass a step first time", "一次通过率"),
                   ("Rolled Throughput Yield: multiply every step", "滚动产出率")],
        "example": "Three stages at 98% each give only about 94% together.",
        "example_cue": "三道工序各百分之九十八",
        "script": "先从三个良率指标开始。 一次做对， 指完全不需要纠正就满足要求。 一次通过率， 是第一次就通过某工序的产品比例。 滚动产出率， 是把每道工序的良率相乘。 陷阱在这里。 "
                  "三道工序各百分之九十八， 听起来很好。 合在一起， 只有大约百分之九十四。 你线上哪道工序在悄悄拉低总数？",
    },
    {
        "key": "p05", "num": 5, "title": "PPM, DPMO & Targets",
        "points": [("PPM: defective units per million", "PPM统计每百万件中的不良品数"),
                   ("DPMO: defects per million opportunities", "DPMO统计每百万次机会中的缺陷数"),
                   ("Report sample size and scope", "一定要报告样本量和范围"),
                   ("Never compare PPM with DPMO", "而且绝对不要")],
        "example": "Priya found 25 bad phones in 50,000 = 500 PPM.",
        "example_cue": "普丽娅在五万部手机中发现二十五部不良",
        "script": "缺陷率需要精确的分母。 PPM统计每百万件中的不良品数。 DPMO统计每百万次机会中的缺陷数。 所以你必须先定义每件产品上的机会。 普丽娅在五万部手机中发现二十五部不良。 "
                  "也就是五百PPM。 一定要报告样本量和范围。 而且绝对不要， 拿PPM和DPMO作比较。 那怎样才能根本不让缺陷产生？",
    },
    {
        "key": "p06", "num": 6, "title": "Quality at Source",
        "points": [("Every operation owns its output", "意味着每道工序对自己的产出负责"),
                   ("Next station = your customer", "把下一工位当作你的客户"),
                   ("Check inputs and setup, follow the SOP", "先检查输入和设置"),
                   ("Wrong? Stop, segregate, escalate", "如果看起来不对")],
        "example": "Set-top box line: operators check the thermal pad and screw torque before a unit moves "
                   "on.",
        "example_cue": "在隔壁的机顶盒线上",
        "script": "源头质量， 意味着每道工序对自己的产出负责。 把下一工位当作你的客户。 先检查输入和设置， 再按现行SOP操作。 如果看起来不对， 就停线隔离并上报。 不要往下传。 "
                  "在隔壁的机顶盒线上， 操作员在产品流出前检查导热垫和螺丝扭矩。 后面的检验救不了不稳定的过程。 但如果人还是会失误呢？",
    },
    {
        "key": "p07", "num": 7, "title": "Poka Yoke",
        "points": [("Poka Yoke = mistake-proofing", "它的意思是防止出错"),
                   ("Make errors impossible, or catch them", "形状设计"),
                   ("Prevention beats a warning label", "预防胜过警示标签"),
                   ("Challenge with good & bad samples", "每个装置每个班次都要用好坏样件验证")],
        "example": "Priya's battery-connector fixture only fits one way; the phone can't move on until the "
                   "check is recorded.",
        "example_cue": "普丽娅加了一个电池连接器夹具",
        "script": "这就是防错的用武之地。 它的意思是防止出错。 形状设计、 互锁和传感器， 要么让错误不可能发生， 要么立刻发现它。 预防胜过警示标签， 因为警示要靠记忆。 "
                  "普丽娅加了一个电池连接器夹具， 只能单向装入。 检查没有记录， 手机就不能流到下一步。 每个装置每个班次都要用好坏样件验证。 那如果还是出了问题呢？",
    },
    {
        "key": "p08", "num": 8, "title": "Jidoka, Andon & Response",
        "points": [("Jidoka: the process stops itself", "自働化的意思是"),
                   ("Andon makes the problem visible", "安灯信号让问题可见"),
                   ("Clear stop criteria, a named owner", "你需要清晰的停止标准"),
                   ("Restart only when the cause is controlled", "只有原因受控后才重新开机")],
        "example": "An audio tester flags repeated channel imbalance: the line stops and suspect units are "
                   "held.",
        "example_cue": "想象一台音频测试仪",
        "script": "自働化的意思是， 过程发现异常后自己停下来。 安灯信号让问题可见， 让对的人快速响应。 你需要清晰的停止标准， 每次安灯呼叫都要有指定负责人。 想象一台音频测试仪， "
                  "反复报出声道不平衡。 产线停下， 可疑产品被扣留。 检查夹具， 只有原因受控后才重新开机。 停下来不是失败。 隐藏问题才是。",
    },
    {
        "key": "p09", "num": 9, "title": "Standard Work & Audits",
        "points": [("Standard work: best, safest method", "靠标准作业"),
                   ("Verify the first unit after changeover", "每次换型后都要验证首件"),
                   ("Layered audits confirm controls", "然后用分层过程审核"),
                   ("Audit controls, not paperwork", "审核控制")],
        "example": "Firmware release needs the approved image, a recipe match and a checksum.",
        "example_cue": "在一个固件工位",
        "script": "那怎样让好结果保持稳定？ 靠标准作业。 那是当前最好、 最安全的方法， 包括检查、 设定和可追溯性。 让它保持可见， 每次换型后都要验证首件。 然后用分层过程审核， "
                  "确认关键控制仍然有效。 审核控制， 而不是文件。 在一个固件工位， 放行需要批准的镜像、 配方匹配和校验和。 但过程本身有多稳定？",
    },
    {
        "key": "p10", "num": 10, "title": "SPC & Process Capability",
        "points": [("SPC: normal variation vs real signals", "它把正常波动和需要行动的真实信号区分开"),
                   ("Cp: spread vs specification", "Cp把过程的分布宽度和规格相比较"),
                   ("Cpk: also checks centering", "Cpk还检查过程是否居中"),
                   ("Only with a stable process & calibrated gauge", "两者只有在过程稳定")],
        "example": "Screw torque on Priya's line: tight, centered variation gives Cpk ≈ 1.33. That's "
                   "capable.",
        "example_cue": "以普丽娅线上的螺丝扭矩为例",
        "script": "统计过程控制能回答这个问题。 它把正常波动和需要行动的真实信号区分开。 Cp把过程的分布宽度和规格相比较。 Cpk还检查过程是否居中。 两者只有在过程稳定、 "
                  "量具校准时才有意义。 以普丽娅线上的螺丝扭矩为例。 波动小而且居中时， Cpk大约是一点三三。 这就说明过程有能力。 但怎样提前看到风险？",
    },
    {
        "key": "p11", "num": 11, "title": "PFMEA & Control Plans",
        "points": [("PFMEA: how each step can fail, and why", "它问每一步会怎样失效及其原因"),
                   ("Control Plan turns it into real checks", "然后控制计划把它变成真正的检查"),
                   ("Method · frequency · owner · reaction", "每项检查都有方法和频次"),
                   ("Update both after real failures", "每当真实故障给你上一课")],
        "example": "Missing insulation pad can cause a short → presence interlock + stop-and-hold rule.",
        "example_cue": "在音频设备上",
        "script": "你要用过程失效模式分析。 它问每一步会怎样失效及其原因， 以及靠什么预防或发现。 然后控制计划把它变成真正的检查。 每项检查都有方法和频次， 有负责人和反应措施。 "
                  "在音频设备上， 缺少绝缘垫可能造成短路。 所以失效模式分析引出在位检测互锁， 以及明确的停线扣留规则。 每当真实故障给你上一课， 就同时更新两者。",
    },
    {
        "key": "p12", "num": 12, "title": "Root Cause Analysis",
        "points": [("Define the problem precisely", "首先要精确定义问题"),
                   ("Contain suspect stock first", "先围堵可疑库存"),
                   ("Facts, five whys, controlled tests", "然后用事实"),
                   ("Why did it happen? Why wasn't it stopped?", "你的对策必须回答两个问题")],
        "example": "Priya's team traced their charging failures to loose connector seating.",
        "example_cue": "普丽娅的团队把充电失败",
        "script": "只要你挖得够深， 失败就会给你上课。 根本原因分析， 首先要精确定义问题。 先围堵可疑库存。 然后用事实、 五个为什么和受控试验， 绝不靠假设。 你的对策必须回答两个问题。 "
                  "缺陷为什么会发生？ 我们的控制为什么没拦住它？ 普丽娅的团队把充电失败， 追溯到连接器插接松动。 我们看看他们接下来做了什么。",
    },
    {
        "key": "p13", "num": 13, "title": "Case Study: Mobile Phone",
        "points": [("1,200 of 40,000 failed: 3%", "四万部手机中"),
                   ("Data split by lot, fixture, station, shift", "团队按连接器批次和夹具"),
                   ("Keyed fixture + automatic seating check", "于是他们试用了带防误键的夹具"),
                   ("FMEA and SOP updated", "他们更新了失效模式分析")],
        "example": "Failures fell to 0.5% — an 83% reduction.",
        "example_cue": "失败率降到百分之零点五",
        "script": "来看普丽娅的案例。 四万部手机中， 有一千二百部首次充电测试失败。 失败率是百分之三。 团队按连接器批次和夹具， 以及工位和班次拆分数据。 规律指向了夹具。 "
                  "于是他们试用了带防误键的夹具， 并自动检查插接到位。 失败率降到百分之零点五。 降幅是百分之八十三。 是什么让它保持下去？ 他们更新了失效模式分析， 也更新了SOP。",
    },
    {
        "key": "p14", "num": 14, "title": "Set-Top Box & Audio",
        "points": [("Same thinking, tailored controls", "你只需调整控制措施"),
                   ("Set-top box: firmware matched to SKU", "所以要核对固件"),
                   ("Audio: keyed connectors, golden units", "防误键连接器和金样件检查能解决这些"),
                   ("Packing: serial matched to carton", "在包装环节")],
        "example": "Set-top box: firmware, power, labels. Audio: polarity, sealing, channel balance.",
        "example_cue": "机顶盒的缺陷常涉及固件",
        "script": "同样的思路适用于每个产品系列。 你只需调整控制措施。 机顶盒的缺陷常涉及固件、 电源和标签。 所以要核对固件， 让它和SKU匹配， 并阻止错误烧录。 "
                  "音频设备的问题在于扬声器极性、 密封和声道平衡。 防误键连接器和金样件检查能解决这些。 在包装环节， 系统把每个序列号和它的纸箱匹配。 你线上会先保护什么？",
    },
    {
        "key": "p15", "num": 15, "title": "KPIs & 90-Day Roadmap",
        "points": [("Lagging: FPY, PPM, cost of poor quality", "关注滞后结果"),
                   ("Leading: challenge tests, audit scores", "也要关注领先控制"),
                   ("Days 1–30: baseline and contain", "头三十天"),
                   ("Days 31–60: root causes, pilot Poka Yoke", "接下来三十天"),
                   ("Days 61–90: verify gains, deploy everywhere", "最后三十天")],
        "example": "Last 30 days: verify the gains and deploy them on every line.",
        "example_cue": "最后三十天",
        "script": "最后要把它纳入日常管理。 关注滞后结果， 比如FPY、 PPM和劣质成本。 也要关注领先控制， 比如互锁挑战测试和审核分数。 这是一个简单的九十天计划。 头三十天， "
                  "建立基线并围堵。 接下来三十天， 找根本原因， 试点防错。 最后三十天， 验证成果， 并推广到每条线。",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Every defect preventable", "icon": "shield", "with": 0},
        {"label": "Right the first time", "icon": "check", "tone": "good", "with": 1},
        {"label": "Design the process", "icon": "gear", "with": 2},
        {"label": "A discipline", "icon": "clipboard", "with": 3}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Connector seated?", "icon": "sensor", "with": "example"},
            {"label": "Then electrical test", "icon": "test", "tone": "good", "with": "example"}]}},
    "p02": {"type": "timeline", "items": [
        {"label": "Quality = meeting requirements", "sub": "Crosby, 1960s", "icon": "clipboard", "with": 0},
        {"label": "Built-in quality, mistake-proofing", "sub": "Modern Lean", "icon": "key", "with": 1},
        {"label": "Fix the system, not the person", "sub": "Today", "icon": "gear", "with": 2}]},
    "p03": {"type": "icons", "items": [
        {"label": "Internal", "sub": "Scrap, rework, retest", "icon": "trash", "tone": "bad", "with": 0},
        {"label": "External", "sub": "Warranty, returns", "icon": "box", "tone": "bad", "with": 1},
        {"label": "Hidden", "sub": "Delays, handling, capacity", "icon": "clock", "tone": "bad", "with": 2}],
        "then": {"type": "stat", "value": 32000, "prefix": "₹", "icon": "wrench", "label": "of direct rework",
                 "unit": "400 phones reworked in one month", "with": "example"}},
    "p04": {"type": "icons", "items": [
        {"label": "First Time Right", "sub": "No correction at all", "icon": "check", "with": 0},
        {"label": "First Pass Yield", "sub": "Pass a step first time", "icon": "test", "with": 1},
        {"label": "Rolled Throughput Yield", "sub": "Multiply every step", "icon": "sequence", "with": 2}],
        "then": {"type": "bars", "label": "", "note": "98% × 98% × 98% ≈ 94%", "suffix": "%", "with": "example", "items": [
            {"label": "Stage 1", "value": 98, "with": "example"},
            {"label": "Stage 2", "value": 98, "with": "example"},
            {"label": "Stage 3", "value": 98, "with": "example"},
            {"label": "Together", "value": 94, "tone": "bad", "with": "example"}]}},
    "p05": {"type": "versus", "items": [
        {"label": "PPM", "sub": "Defective units per million", "icon": "count", "with": 0},
        {"label": "DPMO", "sub": "Defects per million opportunities", "icon": "search", "with": 1}],
        "then": {"type": "stat", "value": 500, "suffix": " PPM", "icon": "count", "label": "25 bad phones in 50,000",
                 "unit": "Always report sample size and scope", "with": "example"}},
    "p06": {"type": "flow", "items": [
        {"label": "Own your output", "icon": "hand", "with": 0},
        {"label": "Next station = customer", "icon": "person", "with": 1},
        {"label": "Inputs, setup, SOP", "icon": "clipboard", "with": 2},
        {"label": "Stop, segregate, escalate", "icon": "warning", "tone": "bad", "with": 3}]},
    "p07": {"type": "ladder", "top": "STRONGEST", "bottom": "WEAKEST", "items": [
        {"label": "Make it impossible", "icon": "key", "with": 1},
        {"label": "Catch it instantly", "icon": "sensor", "with": 1},
        {"label": "Warning label", "icon": "warning", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Fixture fits one way", "icon": "shape", "with": "example"},
            {"label": "Check recorded", "icon": "clipboard", "with": "example"},
            {"label": "Only then the phone moves on", "icon": "check", "tone": "good", "with": "example"}]}},
    "p08": {"type": "flow", "items": [
        {"label": "Abnormality detected", "sub": "Jidoka", "icon": "sensor", "with": 0},
        {"label": "Andon: make it visible", "icon": "warning", "with": 1},
        {"label": "Stop, hold suspects", "icon": "lock", "tone": "bad", "with": "example"},
        {"label": "Restart when controlled", "icon": "check", "tone": "good", "with": 3}]},
    "p09": {"type": "doc", "items": [
        {"label": "Standard work · Firmware station", "icon": "label", "with": 0},
        {"label": "First unit verified after changeover", "icon": "check", "with": 1},
        {"label": "Approved image + recipe match", "icon": "chip", "with": "example"},
        {"label": "Checksum before release", "icon": "lock", "with": "example"},
        {"label": "Layered audit: controls, not paperwork", "icon": "search", "with": 3}]},
    "p10": {"type": "icons", "items": [
        {"label": "Noise vs real signal", "icon": "wave", "with": 0},
        {"label": "Cp: spread vs spec", "icon": "scale", "with": 1},
        {"label": "Cpk: centered too", "icon": "pin", "with": 2},
        {"label": "Stable process, calibrated gauge", "icon": "gear", "with": 3}],
        "then": {"type": "stat", "value": 1.33, "decimals": 2, "icon": "screw", "label": "Cpk on screw torque",
                 "unit": "Tight, centered variation: capable", "with": "example"}},
    "p11": {"type": "flow", "items": [
        {"label": "PFMEA: how it can fail", "icon": "search", "with": 0},
        {"label": "Control Plan: real checks", "icon": "clipboard", "with": 1},
        {"label": "Method · frequency · owner · reaction", "icon": "person", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Missing insulation pad", "sub": "Can cause a short", "icon": "warning", "tone": "bad", "with": "example"},
            {"label": "Presence interlock", "icon": "sensor", "with": "example"},
            {"label": "Stop-and-hold rule", "icon": "lock", "tone": "good", "with": "example"}]}},
    "p12": {"type": "flow", "items": [
        {"label": "Define precisely", "icon": "clipboard", "with": 0},
        {"label": "Contain suspect stock", "icon": "lock", "with": 1},
        {"label": "Facts, five whys, tests", "icon": "test", "with": 2},
        {"label": "Why made? Why not stopped?", "icon": "search", "tone": "good", "with": 3}]},
    "p13": {"type": "stat", "value": 3, "suffix": "%", "icon": "power", "label": "failed the first charging test",
            "unit": "1,200 of 40,000 phones", "with": 0,
            "then": {"type": "compare", "before": {"label": "Before", "value": 3}, "after": {"label": "After", "value": 0.5},
                     "decimals": 1, "suffix": "%", "unit": "phones failing the first charging test",
                     "note": "An 83% reduction", "with": "example"}},
    "p14": {"type": "icons", "items": [
        {"label": "Set-top box", "sub": "Firmware matched to SKU", "icon": "chip", "with": 1},
        {"label": "Audio", "sub": "Keyed connectors, golden units", "icon": "wave", "with": 2},
        {"label": "Packing", "sub": "Serial matched to carton", "icon": "barcode", "with": 3}]},
    "p15": {"type": "timeline", "items": [
        {"label": "Baseline and contain", "sub": "Days 1–30", "icon": "lock", "with": 2},
        {"label": "Root causes, pilot Poka Yoke", "sub": "31–60", "icon": "search", "with": 3},
        {"label": "Verify gains, deploy everywhere", "sub": "61–90", "icon": "chartUp", "with": 4}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "970 of 1,000 units pass the first test with no rework. What is the First Pass Yield?",
        "options": ["3%", "97%", "9.7 per unit"],
        "correct": 1,
        "explanation": "FPY = first-pass accepted ÷ total = 970 ÷ 1,000 = 97%. It counts only the units that "
                       "passed the first time, with no rework.",
        "q_script": "快速检查一下。 一千件产品中有九百七十件首次测试通过， 没有返工。 一次通过率是多少？ 给自己几秒钟。",
        "a_script": "是百分之九十七。 一次通过率只算第一次就通过的产品， 再除以总数。",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "An audio line finds reversed speaker polarity on 30 units this shift. What should the "
                    "team do FIRST?",
        "options": ["Retrain the operator and carry on", "Stop, contain suspect units, then find the root cause",
                    "Add a warning label to the speaker", "Increase final inspection"],
        "correct": 1,
        "explanation": "Contain first: stop and hold suspect units back to the last good point. Then find the "
                       "root cause and prevent it, e.g. with a keyed polarity connector. Blame, labels and extra "
                       "inspection don't stop it recurring.",
        "q_script": "再来一题， 这次是个情景题。 一条音频线本班发现三十台扬声器极性接反。 团队首先该做什么？ 好好想一想。",
        "a_script": "先停下来， 围堵可疑产品。 然后找到根本原因并加以预防， 比如用防误键的极性连接器。 责怪个人、 贴标签和加检验， 都挡不住它再次出现。",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
