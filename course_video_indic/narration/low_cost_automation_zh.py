"""low_cost_automation in Chinese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Chinese neural female voice (zh-CN-XiaoxiaoNeural).

  bash tools/build_hindi.sh low_cost_automation_zh --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "lc_zh"
NAME = "low_cost_automation_zh"
LANG = "zh"
VOICE = "zh-CN-XiaoxiaoNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Chinese script for the voice. Longest first.
SPOKEN = {
    "Low Cost Automation": "低成本自动化",
    "Gemba": "现场",
    "Muda": "浪费",
    "Mura": "不均衡",
    "Muri": "过载",
    "ECRS": "ECRS",
    "LCA": "LCA",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "高拉夫的产线上， 每个音箱网罩都靠橡胶锤敲进去。 每人每小时敲四百下。 手腕酸痛， 网罩松了， 测试时还会异响。 是不是很眼熟？ 这节课你会学习低成本自动化。 "
    "你会看到简单安全的装置， 如何消除重复劳动和差错， 不用买整条机器人线。 我们跟着高拉夫， 他是蓝牙音箱线的工艺工程师。"
)
OUTRO_SCRIPT = (
    "记住三件事。 首先要简化， 绝不把无用功自动化。 选能完成工作的最简单安全方案， 安全是第一道关。 证明真实收益， 然后像其他机器一样维护它。 本周行动： "
    "在你的线上找一个重复动作， 问问能不能先取消， 再自动化。 这节课完成得很棒。 下一课你会学习浪费、 不均衡和过载。"
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Low Cost Automation Is",
        "points": [("Simple, reliable, economical devices", "指使用简单可靠又经济的装置"),
                   ("Remove repetitive work and errors", "用它们消除重复劳动"),
                   ("No full automation needed", "而且不必直接上全自动线")],
        "example": "Gaurav's target: grille seating, done by hand with a rubber mallet.",
        "example_cue": "高拉夫的目标是装网罩",
        "script": "低成本自动化， 也就是LCA， 指使用简单可靠又经济的装置。 用它们消除重复劳动， 防止差错， 提高安全。 而且不必直接上全自动线。 比如夹具和导向件， 传感器和小气缸。 "
                  "高拉夫的目标是装网罩， 现在还靠手拿橡胶锤。 指导LCA的理念有哪些？",
    },
    {
        "key": "p02", "num": 2, "title": "The Core Philosophy",
        "points": [("Automate the need, not the complexity", "自动化的是需求"),
                   ("Simplify before automating", "先简化再自动化"),
                   ("Keep people in the loop", "让人留在流程里"),
                   ("Measure it, maintain it", "还要衡量收益")],
        "example": "A fancy robot was quoted at ₹18 lakh. Gaurav asked: what does the job really need?",
        "example_cue": "一台机器人报价一百八十万卢比",
        "script": "好的LCA有几条理念。 自动化的是需求， 不是复杂度。 从问题出发， 从所需的功能出发。 先简化再自动化。 让人留在流程里， 异常才看得见。 还要衡量收益， 并持续维护。 "
                  "一台机器人报价一百八十万卢比。 高拉夫只问了一个问题。 这项工作真正需要什么？",
    },
    {
        "key": "p03", "num": 3, "title": "When LCA Makes Sense",
        "points": [("Frequent, repetitive motions", "动作每个循环都重复"),
                   ("Ergonomic or safety risk", "工作伤害人"),
                   ("Steps missed or done the wrong way", "步骤会漏掉、 做反或放错"),
                   ("Bottleneck, but no case for a robot", "还有存在瓶颈")],
        "example": "Grille seating: every cycle, wrist strain, and uneven seating. All four boxes ticked.",
        "example_cue": "装网罩每一条都符合",
        "script": "这些情况适合LCA： 动作每个循环都重复， 一班做很多次。 工作伤害人， 或带来安全风险。 步骤会漏掉、 做反或放错。 还有存在瓶颈， 但全自动化不值这个钱。 "
                  "产量不确定的产品也适合。 装网罩每一条都符合。 但低成本绝不能意味着什么？",
    },
    {
        "key": "p04", "num": 4, "title": "Low Cost, Never Low Safety",
        "points": [("Safety is the first design gate", "安全是第一道设计关"),
                   ("Guards, stops, risk assessment", "防护罩和急停按钮， 风险评估和电气标准"),
                   ("A normal sensor isn't a safety device", "普通传感器或控制器")],
        "example": "Gaurav's rule: no device runs until the safety team signs the risk assessment.",
        "example_cue": "高拉夫的规定很简单",
        "script": "低成本绝不能意味着低安全， 或差的工程。 安全是第一道设计关， 先于成本和速度。 防护罩和急停按钮， 风险评估和电气标准， 全都照样适用。 还要记住， 普通传感器或控制器， "
                  "不会自动成为安全装置。 高拉夫的规定很简单。 安全团队签了风险评估， 装置才能运行。 LCA有哪些类型？",
    },
    {
        "key": "p05", "num": 5, "title": "Levels of LCA",
        "points": [("Mechanical: gravity, springs, guides", "机械辅助用重力和弹簧， 杠杆和导向件"),
                   ("Pneumatic: clamps, presses, grippers", "气动辅助用小气缸来夹紧或压入"),
                   ("Sensors and simple controls", "传感器检测有无、 位置或顺序"),
                   ("Pick the lowest level that works", "选能安全满足需求的最低层级")],
        "example": "Manual → assisted → semi-automatic → automatic.",
        "example_cue": "想象一架梯子",
        "script": "分为几个层级。 机械辅助用重力和弹簧， 杠杆和导向件， 完全不用动力。 气动辅助用小气缸来夹紧或压入。 传感器检测有无、 位置或顺序， 简单控制来执行步骤。 想象一架梯子， "
                  "从手动到全自动。 选能安全满足需求的最低层级。 从哪里开始？",
    },
    {
        "key": "p06", "num": 6, "title": "The LCA Method",
        "points": [("Observe and measure", "观察真实的作业"),
                   ("Simplify, then define the function", "然后简化它"),
                   ("Concept, risk review, prototype", "接着画出构想"),
                   ("Validate, standardize, replicate", "最后验证并标准化")],
        "example": "Gaurav's baseline: 28 s cycle, 18 loose grilles per 1,000 speakers.",
        "example_cue": "高拉夫的基准是二十八秒一个循环",
        "script": "按清晰的方法来做。 观察真实的作业， 测量时间和动作， 缺陷和风险。 然后简化它， 明确装置必须完成什么功能。 接着画出构想， 评审风险， 做出样机。 最后验证并标准化， "
                  "在合适的地方复制。 高拉夫的基准是二十八秒一个循环， 每一千个有十八个网罩松动。 第一步是什么？",
    },
    {
        "key": "p07", "num": 7, "title": "ECRS Before Automation",
        "points": [("Eliminate, combine, rearrange, simplify", "取消合并"),
                   ("Only then automate", "然后才把剩下的自动化"),
                   ("Automated waste is still waste", "因为自动化的无用功")],
        "example": "Gaurav eliminated a separate tap-test step: the new press would confirm seating itself.",
        "example_cue": "高拉夫先找到一个要取消的步骤",
        "script": "先用ECRS来简化。 取消合并， 重排简化。 然后才把剩下的自动化。 为什么呢？ 因为自动化的无用功， 还是无用功。 只是更快更贵， 以后更难改。 "
                  "高拉夫先找到一个要取消的步骤。 操作工每个网罩都再敲一遍， 只为检查。 设计好的压机， 自己就能确认到位。 他在现场看到了什么？",
    },
    {
        "key": "p08", "num": 8, "title": "Gaurav's Opportunity",
        "points": [("Repeated motion every cycle", "他在现场看到每个循环同样的动作"),
                   ("Uneven force, uneven seating", "每个操作工用力不均"),
                   ("Wrist strain, every shift", "操作工就反映手腕劳损")],
        "example": "Loose grilles: 18 per 1,000 speakers, all found at the rattle test.",
        "example_cue": "网罩松动率是每一千台十八个",
        "script": "他在现场看到每个循环同样的动作。 拿起锤子， 绕网罩敲一圈检查， 再放下锤子。 每个操作工用力不均， 所以装配深浅不一。 有些网罩松动， 测试时异响。 到了班中， "
                  "操作工就反映手腕劳损。 网罩松动率是每一千台十八个。 你会选哪种技术？",
    },
    {
        "key": "p09", "num": 9, "title": "Choose Simple Technology",
        "points": [("Match technology to the function", "按功能来选"),
                   ("Fewest parts, standard parts", "零件尽量少"),
                   ("Easy to clean, adjust and fix", "要便于清洁、 调整和维修")],
        "example": "Gaurav's choice: a small air cylinder, a locating nest and one presence sensor.",
        "example_cue": "高拉夫选了一个小气缸",
        "script": "按功能来选， 而不是看起来先进。 考虑精度和周期时间， 环境以及谁来维护。 零件尽量少， 尽量用标准件。 要便于清洁、 调整和维修。 状态还要一眼就能看清。 "
                  "高拉夫选了一个小气缸、 一个定位座和一个在位传感器。 怎样让它安全？",
    },
    {
        "key": "p10", "num": 10, "title": "Design It Safe",
        "points": [("Find pinch points and stored energy", "找出夹手点和挤压点"),
                   ("Guards and two-hand start", "加防护罩"),
                   ("Safe stop, safe restart", "停机或断气后")],
        "example": "A two-hand start keeps both hands out of the press zone. Air pressure releases on stop.",
        "example_cue": "高拉夫的压机用双手启动",
        "script": "找出夹手点和挤压点， 运动部件和残余气压。 加防护罩， 用让手远离危险的启动方式。 停机或断气后， 装置必须回到安全状态， 不能自行重启。 高拉夫的压机用双手启动， "
                  "两只手都在外面。 任何停机都会释放气压。 你现在的工装能通过吗？",
    },
    {
        "key": "p11", "num": 11, "title": "Gaurav's Press",
        "points": [("Nest locates the speaker", "定位座每次都把音箱放在同一位置"),
                   ("Sensor confirms the grille is present", "传感器确认网罩在位"),
                   ("Controlled force, OK or not-OK lamp", "然后气缸用受控的力压入")],
        "example": "No grille, no press. Wrong position, no press. Seated: green lamp.",
        "example_cue": "没有网罩就不压",
        "script": "来看他做了什么。 定位座每次都把音箱放在同一位置。 传感器确认网罩在位、 位置正确。 然后气缸用受控的力压入， 指示灯显示合格或不合格。 没有网罩就不压。 位置不对也不压。 "
                  "装到位就亮绿灯。 操作工只管上下料， 其余交给压机。 快了多少？",
    },
    {
        "key": "p12", "num": 12, "title": "Count the Real Gain",
        "points": [("Cycle time: 28 s down to 22 s", "周期时间从二十八秒降到二十二秒"),
                   ("Theoretical output: about 35 more an hour", "理论上每小时多出约三十五台音箱"),
                   ("Include stops and recovery", "要算上上下料和小停机")],
        "example": "Real-world check: two short jams a shift, one minute each. The gain held.",
        "example_cue": "高拉夫实测了两周的真实生产",
        "script": "周期时间从二十八秒降到二十二秒。 理论上每小时多出约三十五台音箱。 但别只信理论。 工位快却老停机， 会拖慢整条线。 要算上上下料和小停机， 卡料和故障恢复。 "
                  "高拉夫实测了两周的真实生产。 每班有两次短暂卡料， 每次约一分钟。 收益保住了。 但这笔钱花得值吗？",
    },
    {
        "key": "p13", "num": 13, "title": "Cost and Payback",
        "points": [("Total cost of ownership", "算总拥有成本"),
                   ("Net benefit, validated", "只算能验证的收益"),
                   ("Payback = investment ÷ monthly benefit", "回收期等于投资")],
        "example": "₹1.2 lakh invested ÷ ₹30,000 net benefit a month = 4-month payback.",
        "example_cue": "高拉夫的压机花了十二万卢比",
        "script": "算总拥有成本。 包括设计零件和安装， 培训用气， 备件和维护。 只算能验证的收益， 比如返工减少、 人工时间腾出来。 回收期等于投资， 除以每月净收益。 "
                  "高拉夫的压机花了十二万卢比。 每月节省三万。 四个月就回本。 怎样让它一直运转？",
    },
    {
        "key": "p14", "num": 14, "title": "Validate and Maintain",
        "points": [("Trial all models and shifts", "先在各型号、 各班次试运行"),
                   ("Preventive maintenance and spares", "给它做维护计划"),
                   ("Clear fault codes and recovery", "写清楚故障代码")],
        "example": "Loose grilles: 18 → 2 per 1,000. Wrist complaints: none in 60 days.",
        "example_cue": "网罩松动从每千台十八个降到两个",
        "script": "先在各型号、 各班次试运行， 再说完成。 检查安全质量和速度， 还有可靠性， 以及操作工排除故障有多容易。 给它做维护计划， 备好关键备件， 定期检查传感器。 写清楚故障代码， "
                  "让技术员快速修好。 网罩松动从每千台十八个降到两个。 六十天里没有手腕投诉。 该避免哪些错误？",
    },
    {
        "key": "p15", "num": 15, "title": "Mistakes and Your Next Step",
        "points": [("Automating a process you don't understand", "把没搞懂的流程自动化"),
                   ("Choosing technology first", "没定义问题就先选技术"),
                   ("Forgetting maintenance and spares", "忘了维护、 备件和故障恢复")],
        "example": "Gaurav's press now runs on three lines, copied after checking each one fits.",
        "example_cue": "高拉夫的压机现已用在三条线上",
        "script": "注意常见错误。 把没搞懂的流程自动化。 没定义问题就先选技术。 忘了维护、 备件和故障恢复。 宣称从没验证过的理论节省。 不听操作工的意见。 事后也不更新标准。 "
                  "高拉夫的压机现已用在三条线上， 每条都先确认适合才复制。 你会先看哪项重复作业？",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Simple devices", "icon": "gear", "with": 0},
        {"label": "Less repetition, fewer errors", "icon": "check", "with": 1},
        {"label": "No full robot line", "icon": "scale", "tone": "good", "with": 2}],
        "then": {"type": "stat", "value": 400, "icon": "hand", "label": "mallet taps an hour",
                 "unit": "per operator", "with": "example"}},
    "p02": {"type": "icons", "items": [
        {"label": "Need, not complexity", "icon": "key", "with": 0},
        {"label": "Simplify first", "icon": "shape", "with": 1},
        {"label": "People in the loop", "icon": "person", "with": 2},
        {"label": "Measure, maintain", "icon": "wrench", "tone": "good", "with": 3}]},
    "p03": {"type": "icons", "items": [
        {"label": "Repetitive", "icon": "sequence", "with": 0},
        {"label": "Ergonomic risk", "icon": "warning", "with": 1},
        {"label": "Missed steps", "icon": "cross", "with": 2},
        {"label": "Bottleneck", "icon": "clock", "with": 3}]},
    "p04": {"type": "flow", "items": [
        {"label": "Safety gate first", "icon": "shield", "tone": "good", "with": 0},
        {"label": "Guards, e-stops, risk review", "icon": "lock", "with": 1},
        {"label": "Signed before it runs", "icon": "clipboard", "with": "example"}]},
    "p05": {"type": "ladder", "top": "AUTOMATIC", "bottom": "MANUAL", "items": [
        {"label": "Sensors and simple controls", "icon": "sensor", "with": 2},
        {"label": "Pneumatic assist", "icon": "gear", "with": 1},
        {"label": "Mechanical assist", "icon": "shape", "with": 0},
        {"label": "Manual", "icon": "hand", "with": 3}]},
    "p06": {"type": "steps", "items": [
        {"label": "Observe, measure", "with": 0}, {"label": "Simplify, define", "with": 1},
        {"label": "Concept, risk, prototype", "with": 2}, {"label": "Validate, standardize, copy", "with": 3}]},
    "p07": {"type": "steps", "items": [
        {"label": "Eliminate", "with": 0}, {"label": "Combine", "with": 0},
        {"label": "Rearrange", "with": 0}, {"label": "Simplify", "with": 0},
        {"label": "Then automate", "with": 1}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Re-tap every grille", "sub": "Eliminated", "icon": "cross", "tone": "bad", "with": "example"},
            {"label": "Press confirms seating", "sub": "Built in", "icon": "check", "tone": "good", "with": "example"}]}},
    "p08": {"type": "flow", "items": [
        {"label": "Same motion every cycle", "icon": "hand", "tone": "bad", "with": 0},
        {"label": "Uneven force", "icon": "scale", "tone": "bad", "with": 1},
        {"label": "Wrist strain", "icon": "warning", "tone": "bad", "with": 2}],
        "then": {"type": "stat", "value": 18, "icon": "wave", "label": "loose grilles per 1,000",
                 "unit": "found at the rattle test", "with": "example"}},
    "p09": {"type": "icons", "items": [
        {"label": "Air cylinder", "icon": "gear", "with": "example"},
        {"label": "Locating nest", "icon": "shape", "with": "example"},
        {"label": "Presence sensor", "icon": "sensor", "with": "example"}]},
    "p10": {"type": "icons", "items": [
        {"label": "Pinch points", "icon": "warning", "tone": "bad", "with": 0},
        {"label": "Two-hand start", "icon": "hand", "with": 1},
        {"label": "Air released on stop", "icon": "lock", "tone": "good", "with": 2}]},
    "p11": {"type": "flow", "items": [
        {"label": "Nest locates", "icon": "shape", "with": 0},
        {"label": "Sensor confirms", "icon": "sensor", "with": 1},
        {"label": "Controlled press", "icon": "gear", "with": 2},
        {"label": "Green: seated", "icon": "check", "tone": "good", "with": "example"}]},
    "p12": {"type": "compare", "before": {"label": "Mallet", "value": 28}, "after": {"label": "Press", "value": 22},
            "suffix": " s", "unit": "cycle time per speaker", "note": "About 35 more an hour, in theory", "with": 0},
    "p13": {"type": "bars", "label": "", "note": "Savings so far, ₹ thousand: paid back in month 4", "with": "example", "items": [
        {"label": "Month 1", "value": 30, "with": "example"},
        {"label": "Month 2", "value": 60, "with": "example"},
        {"label": "Month 3", "value": 90, "with": "example"},
        {"label": "Month 4", "value": 120, "tone": "good", "with": "example"}]},
    "p14": {"type": "compare", "before": {"label": "Mallet", "value": 18}, "after": {"label": "Press", "value": 2},
            "unit": "loose grilles per 1,000 speakers", "note": "No wrist complaints in 60 days", "with": "example"},
    "p15": {"type": "icons", "items": [
        {"label": "Automating the unknown", "icon": "cross", "tone": "bad", "with": 0},
        {"label": "Technology first", "icon": "gear", "tone": "bad", "with": 1},
        {"label": "No spares, no PM", "icon": "wrench", "tone": "bad", "with": 2},
        {"label": "Copied to 3 lines", "icon": "check", "tone": "good", "with": "example"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "Before adding any automation to a manual step, what should you do first?",
        "options": ["Buy the fastest machine available",
                    "Simplify it with ECRS, and eliminate waste",
                    "Ask operators to work faster"],
        "correct": 1,
        "explanation": "Simplify first: eliminate, combine, rearrange and simplify. Automated waste is still "
                       "waste, just faster and harder to change.",
        "q_script": "快速检查。 把手工步骤自动化之前， 你应该先做什么？ 想几秒钟。",
        "a_script": "先用ECRS简化， 消除无用功。 自动化的无用功还是无用功， 只是更快也更难改。",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "A new LCA station saves 6 seconds on paper, but jams ten times a shift. What should the "
                    "team do?",
        "options": ["Roll it out: the cycle time is better",
                    "Measure real output with the stops, and fix reliability first",
                    "Remove the sensor so it jams less"],
        "correct": 1,
        "explanation": "Theoretical cycle time isn't real capacity. Include jams and recovery, fix reliability, "
                       "and only then roll it out. Removing a sensor would weaken quality control.",
        "q_script": "再来一题， 这次是个场景。 新工位在纸面上省了六秒。 但它每班卡料十次。 团队该怎么做？ 好好想一想。",
        "a_script": "测量真实产出， 包括停机， 先解决可靠性。 理论不等于产能， 拆掉传感器只会削弱质量。",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
