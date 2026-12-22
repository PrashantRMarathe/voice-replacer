"""poka_yoke in Chinese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Chinese neural female voice (zh-CN-XiaoxiaoNeural).

  bash tools/build_hindi.sh poka_yoke_zh --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "pk_zh"
NAME = "poka_yoke_zh"
LANG = "zh"
VOICE = "zh-CN-XiaoxiaoNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Chinese script for the voice. Longest first.
SPOKEN = {
    "Shigeo Shingo": "新乡重夫",
    "Poka Yokes": "防错",
    "Poka Yoke": "防错",
    "Pareto": "帕累托",
    "QRQC": "QRQC",
    "FMEA": "FMEA",
    "NVR": "NVR",
    "MES": "MES",
    "SOP": "SOP",
    "PPM": "PPM",
    "SMT": "SMT",
    "BOM": "BOM",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "十八台录像机出货时少了一颗螺丝。 操作员技术好， 也很细心。 她只是普通人。 是不是很眼熟？ 这节课， 你会学习防错。 你会看到如何设计流程， 让错误动作做不出来， "
    "或马上被发现。 我们跟着迪薇娅， 她是NVR装配线的工艺工程师， 看她如何让质量不再靠记忆。"
)
OUTRO_SCRIPT = (
    "好， 记住三点。 差错可以预测， 所以要从设计上消除。 预防优于检测， 检测优于报警。 每个装置都要用坏样件挑战， 确认它仍然有效。 本周的行动是： "
    "在你的产线上找一项靠记忆的检查， 为它画一个防错草图。 完成这节课， 干得好！ 下一课， 你将学习QRQC， 快速响应质量控制。"
)

# Each page: title, 2-5 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Poka Yoke Is",
        "points": [("Japanese for mistake-proofing", "防错的概念源自日语"),
                   ("Don't rely on memory", "别指望人记得做对"),
                   ("Wrong action impossible, or seen instantly", "要这样设计流程")],
        "example": "Divya replaced a 'check orientation' sticker with a keyed connector. A sticker warns. A "
                   "key prevents.",
        "example_cue": "迪薇娅的产线上贴过一张标签",
        "script": "核心思路是这样的。 防错的概念源自日语， 就是防止失误。 别指望人记得做对。 要这样设计流程： 错误动作做不出来， 或者马上暴露。 迪薇娅的产线上贴过一张标签， "
                  "写着要检查接头方向。 她换成了防呆接头， 只能单向插入。 标签只能提醒。 防呆才能杜绝。 那这个想法从哪来的？",
    },
    {
        "key": "p02", "num": 2, "title": "Error vs Defect",
        "points": [("From the Toyota Production System", "防错起源于丰田生产方式"),
                   ("Error: the wrong action", "差错是错误动作"),
                   ("Defect: the bad product that follows", "缺陷是随之产生的不良品"),
                   ("Stop the error before it's a defect", "要在差错变成缺陷前阻止它")],
        "example": "End-of-line inspection finds problems after the labor and parts are spent.",
        "example_cue": "线尾检验发现问题时",
        "script": "防错起源于丰田生产方式， 由工程师新乡重夫推广。 他的关键洞见很简单。 差错和缺陷不一样。 差错是错误动作， 比如把接头插反。 缺陷是随之产生的不良品。 "
                  "要在差错变成缺陷前阻止它。 线尾检验发现问题时， 工时和零件已经投进去了。 为什么要等那么久？",
    },
    {
        "key": "p03", "num": 3, "title": "The Control Hierarchy",
        "points": [("1 Eliminate: asymmetric locating pins", "最好， 消除出错机会"),
                   ("2 Prevent: barcode interlock", "其次， 防止错误动作"),
                   ("3 Detect and stop: missing-screw sensor", "再次， 检测并停止"),
                   ("4 Warn: an alarm", "再弱一些"),
                   ("5 Inspect later — weakest", "最弱的， 是事后检验")],
        "example": "Choose controls by how reliably they stop errors — not by how easy they are to install.",
        "example_cue": "选控制手段， 要看它拦住错误有多可靠",
        "script": "控制手段并不都一样。 强弱顺序是这样的。 最好， 消除出错机会， 比如用不对称定位销。 其次， 防止错误动作， 比如条码互锁。 再次， 检测并停止， 比如传感器发现漏装螺丝。 "
                  "再弱一些， 是报警提示。 最弱的， 是事后检验。 选控制手段， 要看它拦住错误有多可靠， 而不是安装多方便。 你现在的检查在哪一级？",
    },
    {
        "key": "p04", "num": 4, "title": "Engineering Rules",
        "points": [("A positive pass signal, not 'no alarm'", "第一， 要看到明确的合格信号"),
                   ("Fail safe on power or sensor loss", "第二， 控制必须失效安全"),
                   ("Bypass: rare, logged, time-limited", "第三， 任何旁路都要少用"),
                   ("Test it with wrong conditions", "第四， 没用错误条件测过")],
        "example": "Divya pulled the sensor cable during a trial. The fixture stayed locked.",
        "example_cue": "迪薇娅在试验中拔掉了传感器线",
        "script": "遵循四条工程规则。 第一， 要看到明确的合格信号， 不只是没有报警。 第二， 控制必须失效安全。 断电或传感器失灵， 就停下。 第三， 任何旁路都要少用、 有记录、 限时。 "
                  "第四， 没用错误条件测过， 就别说它有效。 迪薇娅在试验中拔掉了传感器线。 夹具依然锁着。 那防错有哪些类型呢？",
    },
    {
        "key": "p05", "num": 5, "title": "Three Methods",
        "points": [("Contact: shape, size, position", "接触法"),
                   ("Fixed value: the right count", "定值法检查数量"),
                   ("Motion step: the right sequence", "动作步骤法检查顺序")],
        "example": "Orientation problem → contact. Missing part → fixed value. Scan, program, test, label in "
                   "order → motion step.",
        "example_cue": "方向有问题",
        "script": "有三种经典方法。 接触法， 用形状、 尺寸或位置区分对错。 不对称定位座就是一例。 定值法检查数量， 比如计数器要数够六颗螺丝。 动作步骤法检查顺序。 扫码、 烧录、 测试， "
                  "再贴标签， 按这个顺序。 每种都可以预防或检测。 方向有问题？ 用接触法。 缺零件？ 用定值法。",
    },
    {
        "key": "p06", "num": 6, "title": "Human Error Is Predictable",
        "points": [("Human errors are predictable", "人为差错是可预测的"),
                   ("Skip, wrong part, reversed, out of order", "人会漏步骤"),
                   ("Ask what made it possible, not who", "所以要问是什么让差错成为可能")],
        "example": "Wrong firmware → similar recipe names → model chosen by hand → MES scan not linked to "
                   "the programmer.",
        "example_cue": "迪薇娅追查发现， 固件烧错是因为配方名字相似",
        "script": "人为差错是可预测的， 所以要当作系统风险。 人会漏步骤、 拿错零件、 装反， 或者顺序做错。 会设错参数， 或者弄混标签。 所以要问是什么让差错成为可能， 而不是谁犯的错。 "
                  "迪薇娅追查发现， 固件烧错是因为配方名字相似。 机型靠人工选择。 MES扫码没和烧录器关联。 你看出解决办法了吗？",
    },
    {
        "key": "p07", "num": 7, "title": "An 8-Step Design Method",
        "points": [("Define, observe, measure, find the cause", "定义缺陷"),
                   ("Choose the simplest robust idea", "选最简单又可靠的方案"),
                   ("Prototype and challenge with bad parts", "做出样件"),
                   ("Update the SOP, train, monitor", "然后更新SOP")],
        "example": "Agree success before installing: wrong parts rejected, good parts pass, pace still "
                   "holds.",
        "example_cue": "安装任何东西之前",
        "script": "组建跨部门团队， 分八步来做。 定义缺陷。 观察真实作业， 找出差错发生在哪里。 测量基线， 找到原因。 选最简单又可靠的方案。 做出样件， 用好件和坏件去挑战它。 "
                  "然后更新SOP， 做培训， 持续监控。 安装任何东西之前， 先说好怎样才算成功。 错件被拒， 好件通过， 节拍也不受影响。",
    },
    {
        "key": "p08", "num": 8, "title": "Assembly Applications",
        "points": [("Torque signal linked to the work order", "她把电批的扭矩信号和工单关联起来"),
                   ("Fixture releases only when every screw is good", "夹具只在每颗螺丝都合格时才松开"),
                   ("Keyed connectors, gasket sensor", "她还加了防呆接头")],
        "example": "Missing screws: 18 in 10,000 → 1 in 10,000, about 94% fewer.",
        "example_cue": "漏装螺丝从每万台十八台降到一台",
        "script": "现在去迪薇娅的装配线看看。 漏装螺丝是最大的问题。 她把电批的扭矩信号和工单关联起来。 夹具只在每颗螺丝都合格时才松开。 磁性托盘证明不了这一点。 "
                  "漏装螺丝从每万台十八台降到一台。 大约减少了百分之九十四。 她还加了防呆接头， 合盖前加了密封圈传感器。 那里面的电路板呢？",
    },
    {
        "key": "p09", "num": 9, "title": "SMT and Test Applications",
        "points": [("Every feeder reel scanned against the BOM", "所以每个料盘都要对照物料清单扫码"),
                   ("Program version checked before start", "先核对程序版本"),
                   ("Serial bound to model, firmware, pass record", "测试时， 把每个序列号和机型、 固件、 合格记录绑定"),
                   ("Network drop must never 'pass'", "还要确保网络断开时")],
        "example": "Divya's tester can't print a label without a pass record for that serial.",
        "example_cue": "迪薇娅的测试机",
        "script": "在贴片线上， 参数一设错， 很快就会产生上千个缺陷。 所以每个料盘都要对照物料清单扫码。 先核对程序版本， 再启动机器。 测试时， 把每个序列号和机型、 固件、 合格记录绑定。 "
                  "迪薇娅的测试机， 没有这条记录就打不出标签。 还要确保网络断开时， 绝不会产生假合格。 你的系统这样测过吗？",
    },
    {
        "key": "p10", "num": 10, "title": "Packing and Dispatch",
        "points": [("Serial scan + carton label match", "所以要扫序列号"),
                   ("Accessories counted before closing", "封箱前清点配件"),
                   ("Weight checks have blind spots", "称重检查有用"),
                   ("Barcodes can be defeated", "条码本身并非万无一失")],
        "example": "A wrong adapter weighed the same as the right one — a shaped kit tray caught it.",
        "example_cue": "迪薇娅发现一个错的适配器",
        "script": "一件完美的产品， 到了包装环节还是可能变成客诉。 所以要扫序列号， 核对箱标， 封箱前清点配件。 称重检查有用， 但有盲区。 迪薇娅发现一个错的适配器， 重量和对的一样。 "
                  "最后靠仿形配件盘拦了下来。 还要记住， 条码本身并非万无一失。 重复标签和手动强制放行， 都能让它失效。 那每个措施都得花大钱吗？",
    },
    {
        "key": "p11", "num": 11, "title": "Low-Cost & Safe",
        "points": [("Simple: pins, guides, switches, trays", "定位销、 导向件、 限位开关"),
                   ("Never create a pinch point", "装置绝不能有夹手风险"),
                   ("Quality sensors aren't safety systems", "普通的质量传感器也不是安全系统"),
                   ("Plan cleaning and calibration", "还要规划好清洁和校准")],
        "example": "Divya's best device cost ₹1,200: two pins that stop the rear panel going on upside down.",
        "example_cue": "迪薇娅最好的装置只花了一千二百卢比",
        "script": "完全不用。 很多最好的防错装置都很简单。 定位销、 导向件、 限位开关、 计数托盘， 还有通止规。 迪薇娅最好的装置只花了一千二百卢比。 两根销子， 防止后面板装反。 "
                  "但安全永远第一。 装置绝不能有夹手风险。 普通的质量传感器也不是安全系统。 还要规划好清洁和校准。 那怎样让它长期坚持下去？",
    },
    {
        "key": "p12", "num": 12, "title": "FMEA, Control Plan & Audits",
        "points": [("FMEA: link to the failure mode", "在FMEA里"),
                   ("Control plan: method and reaction", "在控制计划里"),
                   ("Standard work: pass signal, who resets", "在标准作业里"),
                   ("Audit with a known bad sample", "给它一个已知坏样件")],
        "example": "Divya feeds every device a known bad sample, every shift.",
        "example_cue": "迪薇娅每班都这么做",
        "script": "把每个装置纳入质量体系。 在FMEA里， 把它和所控制的失效模式关联。 在控制计划里， 写明方法和反应措施。 在标准作业里， 说明合格是什么样， 谁能复位装置。 然后审核它。 "
                  "不只是检查装置在不在。 给它一个已知坏样件， 确认它能拒收。 迪薇娅每班都这么做。 收益怎么衡量？",
    },
    {
        "key": "p13", "num": 13, "title": "KPIs & Savings",
        "points": [("Defect PPM and escapes down", "缺陷PPM和客户流出应该下降"),
                   ("First pass yield up", "一次合格率应该上升"),
                   ("Watch false rejects", "还要盯住误判拒收")],
        "example": "60,000 units/month, defects cut from 0.8% to 0.2% ≈ ₹65,000 saved a month, minus running "
                   "cost.",
        "example_cue": "迪薇娅的产线每月生产六万台",
        "script": "既要衡量结果， 也要看装置的健康状况。 缺陷PPM和客户流出应该下降。 一次合格率应该上升。 还要盯住误判拒收。 传感器老是拒收好件， 大家就会想绕过它。 "
                  "迪薇娅的产线每月生产六万台。 把缺陷从将近百分之一降到它的四分之一， 每月节省约六万五千卢比。 然后扣掉运行成本。",
    },
    {
        "key": "p14", "num": 14, "title": "90-Day Roadmap",
        "points": [("Weeks 1–2: top failure modes + baseline", "头两周"),
                   ("Weeks 3–4: design options, agree logic", "接下来两周"),
                   ("Month 2: pilot one station", "第二个月"),
                   ("Month 3: document, train, copy", "最后一个月")],
        "example": "Test every wrong condition you know during the pilot.",
        "example_cue": "测试你知道的每种错误条件",
        "script": "这是一个简单的九十天计划。 头两周， 用帕累托和FMEA， 选出主要失效模式， 建立基线。 接下来两周， 设计方案， 商定逻辑。 第二个月， 在一个工位试点， "
                  "测试你知道的每种错误条件。 最后一个月， 更新文件， 培训人员， 再推广到其他产线。 每一部分由谁负责？",
    },
    {
        "key": "p15", "num": 15, "title": "Release Checklist",
        "points": [("Failure mode clear, with a baseline", "失效模式清楚吗"),
                   ("Safety and ergonomics reviewed", "安全和人机工程评审过吗"),
                   ("Bad samples tested on every model", "每个机型都用坏样件测试过吗"),
                   ("Power loss, offline, bypass handled", "能应对断电、 离线模式和旁路吗")],
        "example": "Production owns the station. Engineering designs it. Quality challenge-tests it.",
        "example_cue": "生产负责工位",
        "script": "生产负责工位。 工程负责设计， 质量负责挑战测试。 放行任何装置前， 先过一遍最终检查表。 失效模式清楚吗， 有基线吗？ 安全和人机工程评审过吗？ 每个机型都用坏样件测试过吗？ "
                  "能应对断电、 离线模式和旁路吗？ 最好的防错， 让正确动作顺理成章， 让错误动作无法发生。",
    },
]

# The picture beside each page's boxes (same layouts and icons as English, Chinese
# labels). Items appear with their box: `with` = box index or "example".
VISUALS = {
    "p01": {"type": "versus", "items": [
        {"label": "A sticker warns", "sub": "'Check orientation'", "icon": "sticker", "with": "example"},
        {"label": "A key prevents", "sub": "Fits only one way", "icon": "key", "with": "example"}]},
    "p02": {"type": "flow", "stop": {"after": 0, "label": "STOP HERE", "with": 3}, "items": [
        {"label": "Error", "sub": "The wrong action", "icon": "hand", "tone": "bad", "with": 1},
        {"label": "Defect", "sub": "The bad product", "icon": "cross", "tone": "bad", "with": 2},
        {"label": "Found at end of line", "sub": "Labor and parts already spent", "icon": "search", "tone": "bad", "with": "example"}]},
    "p03": {"type": "ladder", "items": [
        {"label": "Eliminate", "icon": "pin"}, {"label": "Prevent", "icon": "barcode"},
        {"label": "Detect and stop", "icon": "sensor"}, {"label": "Warn", "icon": "warning"},
        {"label": "Inspect later", "icon": "search"}]},
    "p04": {"type": "icons", "items": [
        {"label": "Positive pass", "icon": "check"}, {"label": "Fail safe", "icon": "power"},
        {"label": "Bypass logged", "icon": "lock"}, {"label": "Test wrong cases", "icon": "test"}]},
    "p05": {"type": "icons", "items": [
        {"label": "Contact", "sub": "Shape, size, position", "icon": "shape"},
        {"label": "Fixed value", "sub": "The right count", "icon": "count"},
        {"label": "Motion step", "sub": "The right order", "icon": "sequence"}]},
    "p06": {"type": "flow", "items": [
        {"label": "Similar recipe names", "icon": "sticker", "tone": "bad", "with": 2},
        {"label": "Model chosen by hand", "icon": "hand", "tone": "bad", "with": 2},
        {"label": "Wrong firmware", "icon": "chip", "tone": "bad", "with": 2},
        {"label": "Fix: link the MES scan", "sub": "to the programmer", "icon": "barcode", "tone": "good", "with": "example"}]},
    "p07": {"type": "steps", "items": [
        {"label": "Define", "with": 0}, {"label": "Observe", "with": 0},
        {"label": "Measure", "with": 0}, {"label": "Find the cause", "with": 0},
        {"label": "Choose an idea", "with": 1}, {"label": "Prototype", "with": 2},
        {"label": "Challenge it", "with": 2}, {"label": "Standardize", "with": 3}]},
    "p08": {"type": "assembly", "label": "Divya's NVR line: the fixture counts every screw",
            "then": {"type": "compare", "before": {"label": "Before", "value": 18}, "after": {"label": "After", "value": 1},
                     "unit": "missing screws per 10,000 units", "note": "about 94% fewer"}},
    "p09": {"type": "flow", "stop": {"after": 2, "label": "NO PASS, NO LABEL", "with": "example"}, "items": [
        {"label": "Reel scanned vs BOM", "icon": "barcode", "with": 0},
        {"label": "Program version checked", "icon": "chip", "with": 1},
        {"label": "Pass record per serial", "icon": "test", "with": 2},
        {"label": "Label prints", "icon": "label", "tone": "good", "with": "example"}]},
    "p10": {"type": "versus", "items": [
        {"label": "Weight check", "sub": "Wrong adapter, same weight", "icon": "scale", "with": "example"},
        {"label": "Shaped kit tray", "sub": "Wrong adapter can't fit", "icon": "tray", "with": "example"}]},
    "p11": {"type": "stat", "value": 1200, "prefix": "₹", "icon": "pin", "label": "Two locating pins",
            "unit": "No more rear panels fitted upside down"},
    "p12": {"type": "flow", "items": [
        {"label": "FMEA", "sub": "The failure mode", "icon": "clipboard"},
        {"label": "Control plan", "sub": "Method and reaction", "icon": "shield"},
        {"label": "Standard work", "sub": "Pass signal, who resets", "icon": "person"},
        {"label": "Audit", "sub": "A known bad sample", "icon": "test", "tone": "good"}]},
    "p13": {"type": "compare", "before": {"label": "Before", "value": 0.8}, "after": {"label": "After", "value": 0.2},
            "suffix": "%", "decimals": 1, "unit": "defect rate, 60,000 units a month", "note": "≈ ₹65,000 saved a month"},
    "p14": {"type": "timeline", "items": [
        {"label": "Failure modes + baseline", "sub": "W1–2", "span": 2, "icon": "search"},
        {"label": "Design options, agree logic", "sub": "W3–4", "span": 2, "icon": "gear"},
        {"label": "Pilot one station", "sub": "Month 2", "span": 4, "icon": "test"},
        {"label": "Document, train, copy", "sub": "Month 3", "span": 4, "icon": "clipboard"}]},
    "p15": {"type": "icons", "items": [
        {"label": "Production", "sub": "Owns the station", "icon": "person", "with": "example"},
        {"label": "Engineering", "sub": "Designs it", "icon": "gear", "with": "example"},
        {"label": "Quality", "sub": "Challenge-tests it", "icon": "shield", "with": "example"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "A fixture won't release until it counts all six screws. Which Poka Yoke method is this?",
        "options": ["Contact method", "Fixed-value method", "Motion-step method"],
        "correct": 1,
        "explanation": "It confirms the correct count, so it's the fixed-value method. Contact checks shape or "
                       "position; motion-step checks sequence.",
        "q_script": "快速检查。 夹具要数够六颗螺丝才会松开。 这是哪种防错方法？ 花几秒钟想想。",
        "a_script": "是定值法。 它确认的是数量正确。 接触法检查形状， 动作步骤法检查顺序。",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "A new gasket sensor rejects so many good units that operators start bypassing it. What "
                    "should the team do FIRST?",
        "options": ["Remove the sensor", "Discipline the operators",
                    "Control the bypass and fix the false rejects with verified samples",
                    "Add a reminder sign"],
        "correct": 2,
        "explanation": "False rejects invite bypass. Lock down the bypass, then improve positioning, lighting or "
                       "thresholds using known good and bad samples, and track the false-reject rate.",
        "q_script": "再来一题， 这次是情景题。 新的密封圈传感器误判拒收太多好件， 操作员开始绕过它。 团队首先该做什么？ 想一想。",
        "a_script": "先管控旁路， 再解决误判拒收。 用已知的好坏样件， 改进传感器设置。 误判拒收会让人想绕过装置。",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
