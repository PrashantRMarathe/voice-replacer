"""qrqc in Chinese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Chinese neural female voice (zh-CN-XiaoxiaoNeural).

  bash tools/build_hindi.sh qrqc_zh --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "qr_zh"
NAME = "qrqc_zh"
LANG = "zh"
VOICE = "zh-CN-XiaoxiaoNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Chinese script for the voice. Longest first.
SPOKEN = {
    "Root Cause Analysis": "根本原因分析",
    "QRQC": "QRQC",
    "FMEA": "FMEA",
    "5W2H": "5W2H",
    "MES": "MES",
    "SKU": "SKU",
    "SOP": "SOP",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "十点钟。 摄像头开始对焦测试失败。 有人重置了测试仪， 产线继续运行。 到中午， 整整一个班次的可疑摄像头， 正运往仓库。 是不是很眼熟？ 这节课， 你会学习QRQC， "
    "也就是快速反应质量控制。 你会看到如何在几分钟内反应， 保护客户， 同时找到真正原因。 我们跟着法尔汉， 他是一家摄像头工厂的质量主管。"
)
OUTRO_SCRIPT = (
    "那么， 记住三件事。 反应要快， 但要有证据。 先围堵， 并核对每一个可疑单元。 只有对策在真实生产中被证明有效， 才能关闭问题。 这周你的行动是这样的。 针对一个关键缺陷， "
    "写下你反应计划的前三十分钟。 完成这节课， 做得很好。 接下来， 你会深入学习根本原因分析。"
)

# Each page: title, 2-5 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What QRQC Is",
        "points": [("Detect it and make it visible", "你发现问题"),
                   ("Contain it to protect the customer", "你围堵它"),
                   ("Find the cause with facts, prove the fix", "然后用事实找到原因"),
                   ("Speed never replaces evidence", "速度很重要")],
        "example": "Line 4: QRQC starts by isolating the work order — not by resetting the tester.",
        "example_cue": "在法尔汉的四号线",
        "script": "核心思路是这样的。 QRQC就是快速反应质量控制。 它是应对问题的一套严谨方法。 你发现问题， 让它可见。 你围堵它， 保护你的客户。 然后用事实找到原因， 并证明对策有效。 "
                  "速度很重要， 但永远不能代替证据。 在法尔汉的四号线， QRQC从隔离工单开始。 而不是重置测试仪。 那么， 这个方法背后是什么？",
    },
    {
        "key": "p02", "num": 2, "title": "Core Principles",
        "points": [("Real place, real parts", "去真实的地方"),
                   ("Verified facts, never blame", "用核实过的事实"),
                   ("React at once to customer or safety risk", "立即应对任何客户或安全风险"),
                   ("Containment ≠ permanent fix", "还要把临时围堵和永久对策分开")],
        "example": "Farhan's huddle starts with the failed camera on the table, next to its records.",
        "example_cue": "法尔汉的碰头会",
        "script": "QRQC起源于汽车供应商的质量管理。 它基于几条原则。 去真实的地方， 看真实的零件。 用核实过的事实， 绝不用观点或指责。 立即应对任何客户或安全风险。 "
                  "还要把临时围堵和永久对策分开。 法尔汉的碰头会， 从桌上那台失败的摄像头开始， 旁边放着它的记录。 你会在桌上放什么？",
    },
    {
        "key": "p03", "num": 3, "title": "Three Escalation Levels",
        "points": [("Level 1: line or shift reacts", "在第一级"),
                   ("Level 2: cross-functional team", "在第二级"),
                   ("Level 3: plant leaders, customer", "在第三级"),
                   ("Escalate at once: safety, repeat escape", "要立即升级")],
        "example": "Your site sets the escalation timings, based on risk.",
        "example_cue": "你的工厂根据风险设定时限",
        "script": "好的QRQC体系有三个层级。 在第一级， 产线或班次发现问题， 停线或隔离， 并记录证据。 在第二级， 跨部门团队调查并行动。 在第三级， 工厂领导增加资源， 或与客户沟通。 "
                  "遇到安全问题或重复流出， 要立即升级。 你的工厂根据风险设定时限。 那么， 最初几分钟会发生什么？",
    },
    {
        "key": "p04", "num": 4, "title": "The First 30 Minutes",
        "points": [("0–5 min: detect, find station & lot, isolate", "前五分钟内"),
                   ("Then: tell lead & Quality, keep samples", "接着通知班组长和质量部"),
                   ("Then: find the last known good point", "然后找到最后一个已知良好点"),
                   ("By 30 min: quarantine, record, assign", "到三十分钟时")],
        "example": "Never restart a critical process on a verbal okay.",
        "example_cue": "关键工序决不能凭口头同意重启",
        "script": "最初半小时定下基调。 前五分钟内， 发现问题， 找到工位和批次， 停止或隔离流动。 接着通知班组长和质量部， 保留失败和合格的样品。 然后找到最后一个已知良好点。 "
                  "到三十分钟时， 隔离可疑库存， 记录数量和责任人。 关键工序决不能凭口头同意重启。 你的第一个电话会打给谁？",
    },
    {
        "key": "p05", "num": 5, "title": "5W2H: Define the Problem",
        "points": [("What, where, when, who", "什么失效了"),
                   ("How detected, how many", "怎么发现的"),
                   ("Confirmed rejects vs suspect population", "把确认的不良品和可疑批次分开")],
        "example": "Line 4: 24 of 800 cameras failed focus between 10:00 and noon, right after a lens "
                   "fixture changeover.",
        "example_cue": "在四号线",
        "script": "清晰的问题描述， 让你不去追错方向。 用5W2H。 什么失效了， 在哪里， 什么时候发生， 谁看到的， 怎么发现的， 数量多少。 把确认的不良品和可疑批次分开。 "
                  "这是法尔汉的描述。 在四号线， 那天上午八百台摄像头中， 有二十四台对焦失败。 问题就在镜头夹具换型之后开始。 注意， 这已经指向了某处。 不过先说， 可疑产品怎么办？",
    },
    {
        "key": "p06", "num": 6, "title": "Containment & Reconciliation",
        "points": [("Find the suspect scope", "找出可疑范围"),
                   ("Hold it: physically and in the system", "把这些库存扣住"),
                   ("Screen based on risk", "根据风险进行筛查"),
                   ("Reconcile every unit", "然后核对每一个单元")],
        "example": "2,000 suspect cameras: screened good + failed + waiting must add up exactly. No unit may "
                   "disappear.",
        "example_cue": "法尔汉有两千台可疑摄像头",
        "script": "围堵是屏障， 不是治疗。 按序列号、 工单和班次， 找出可疑范围。 把这些库存扣住， 实物和系统里都要扣。 根据风险进行筛查。 然后核对每一个单元。 法尔汉有两千台可疑摄像头。 "
                  "大多数筛查合格， 有些不合格， 其余还在等待。 数字必须完全对得上。 没有一个单元可以凭空消失。 那么， 团队在哪里跟踪这一切？",
    },
    {
        "key": "p07", "num": 7, "title": "The QRQC Board & Huddle",
        "points": [("Risk, containment, cause, action, owner, date", "每个问题都显示风险"),
                   ("Red open · amber verifying · green proven", "红色表示未关闭"),
                   ("Bring real samples and trend charts", "带上真实样品和趋势图"),
                   ("Nothing 'done' without proof", "还要警惕开会走过场")],
        "example": "Farhan's 15-minute huddle: new problems, then containment, then actions and escalations.",
        "example_cue": "法尔汉每个班次都在管理板前",
        "script": "QRQC管理板是你的控制中心。 每个问题都显示风险、 围堵、 原因、 行动、 责任人和截止日期。 红色表示未关闭， 黄色表示验证中， 绿色只用于已证明的关闭。 "
                  "法尔汉每个班次都在管理板前， 开十五分钟的碰头会。 先看新问题， 再看围堵， 然后是行动和升级。 带上真实样品和趋势图。 还要警惕开会走过场。 有没有什么事没有证据就标成完成？",
    },
    {
        "key": "p08", "num": 8, "title": "Root Cause with Evidence",
        "points": [("Five whys = a hypothesis, not proof", "五个为什么的链条只是假设"),
                   ("Reproduce the failure safely", "安全地重现故障"),
                   ("Brainstorm across the 6M", "头脑风暴可能的原因"),
                   ("Happened · escaped · system allowed", "要找三个原因")],
        "example": "A fishbone alone isn't enough: each competing idea has to be tested.",
        "example_cue": "然后验证互相竞争的想法",
        "script": "现在， 用证据找出根本原因。 五个为什么的链条只是假设， 不是证明。 可以的话， 安全地重现故障。 从人员、 设备、 方法、 材料、 测量和环境中， 头脑风暴可能的原因。 "
                  "然后验证互相竞争的想法。 要找三个原因。 为什么发生， 为什么流出， 系统里什么让两者都成了可能。 你能看出为什么光靠鱼骨图不够吗？",
    },
    {
        "key": "p09", "num": 9, "title": "Corrective Action & Change Control",
        "points": [("Fix how it happened and how it escaped", "既要处理它怎么发生"),
                   ("Engineered controls over reminders", "优先用工程控制"),
                   ("Check cycle time, safety, false rejects", "检查对周期时间"),
                   ("Update FMEA, SOP, training", "然后更新FMEA")],
        "example": "A verbal 'check the fixture' became a scan: each fixture linked to its approved recipe.",
        "example_cue": "在法尔汉的线上",
        "script": "现在， 逐一解决每个已验证的原因。 既要处理它怎么发生， 也要处理它怎么流出。 优先用工程控制， 比如带定位键的夹具和扫码互锁， 而不是提醒。 检查对周期时间、 "
                  "安全和误判的影响。 然后更新FMEA、 SOP和培训。 在法尔汉的线上， 检查夹具的口头指令， 变成了扫码。 现在每个夹具， 都和它批准的配方关联。 那么， 什么时候可以关闭？",
    },
    {
        "key": "p10", "num": 10, "title": "Closure Criteria",
        "points": [("Installed ≠ proven", "装上对策"),
                   ("Challenge: good, bad, borderline parts", "就用已知良品"),
                   ("Across shifts, models, changeovers", "在不同班次"),
                   ("Every suspect unit decided, then sign-off", "确保每个可疑单元都有处置决定")],
        "example": "Farhan's rule: ten production days with no repeat before the board turns green.",
        "example_cue": "法尔汉等了十个生产日",
        "script": "陷阱在这里。 装上对策， 不等于证明了它有效。 要关闭， 就用已知良品、 已知不良品和临界品去挑战它。 在不同班次、 型号和换型中检查它。 在设定期间内， 跟踪复发和良率。 "
                  "确保每个可疑单元都有处置决定。 然后由质量部和责任人签字确认。 法尔汉等了十个生产日， 没有复发。 直到那时， 管理板才变绿。 这一切你怎么衡量？",
    },
    {
        "key": "p11", "num": 11, "title": "QRQC KPIs",
        "points": [("Response time: detection → containment", "响应时间"),
                   ("Containment coverage %", "围堵覆盖率"),
                   ("First pass yield and defect rate", "跟踪一次合格率和缺陷率"),
                   ("On-time action closure", "还要衡量行动的按时关闭率")],
        "example": "95% of suspect units found = not done: 5% are still out there.",
        "example_cue": "如果你找到了百分之九十五的可疑单元",
        "script": "用一组平衡的指标。 响应时间， 从发现到第一次有效围堵。 围堵覆盖率， 是已追踪到的可疑单元的比例。 跟踪一次合格率和缺陷率。 还要衡量行动的按时关闭率。 有个细节要注意。 "
                  "如果你找到了百分之九十五的可疑单元， 事情还没完。 还有百分之五在外面。 准备好看法尔汉的案例了吗？",
    },
    {
        "key": "p12", "num": 12, "title": "Case Study: Focus Failure",
        "points": [("24 of 800 fail focus vs < 0.5% normal", "换型之后"),
                   ("Hold work order + output since last good setup", "法尔汉扣住了这个工单"),
                   ("Compare fixture, recipe, focus trend", "团队对比了夹具记录"),
                   ("Test the recipe hypothesis", "他们的假设是对焦配方错了")],
        "example": "The wrong focus recipe reproduced the failure on controlled samples. Only then was it "
                   "called the cause.",
        "example_cue": "于是他们在受控样品上测试",
        "script": "完整经过是这样的。 换型之后， 八百台摄像头中， 有二十四台对焦失败。 正常比率不到百分之零点五。 法尔汉扣住了这个工单， 以及上次良好设置以来的所有产品。 "
                  "团队对比了夹具记录、 配方版本和对焦趋势。 他们的假设是对焦配方错了。 于是他们在受控样品上测试， 结果重现了故障。 直到那时， 他们才认定这是原因。 你的团队会等吗？",
    },
    {
        "key": "p13", "num": 13, "title": "Case Study: Label Mismatch",
        "points": [("Carton label ≠ device inside", "一个录像机纸箱"),
                   ("Hold the pallet, match every serial", "团队扣住了托盘"),
                   ("Trace scans and printer jobs", "然后追查扫码和打印任务"),
                   ("Force serial-to-SKU match, log bypasses", "所以对策是")],
        "example": "Root cause: the MES match was switched off during a printer fault, and nobody logged it.",
        "example_cue": "序列号匹配在打印机故障时被关掉了",
        "script": "再看第二个案例， 来自包装。 一个录像机纸箱， 印错了SKU。 里面的产品完全正常。 但客户还是会收到错的货。 团队扣住了托盘， 把每个序列号和标签逐一核对。 "
                  "然后追查扫码和打印任务。 在MES系统里， 序列号匹配在打印机故障时被关掉了。 没人记录。 所以对策是， 打印前强制序列号与SKU匹配， 并记录每一次绕过。 你会查到那里吗？",
    },
    {
        "key": "p14", "num": 14, "title": "90-Day Deployment",
        "points": [("Pilot one high-risk area first", "先选一个高风险试点区域"),
                   ("Days 1–30: triggers, levels, board", "前三十天"),
                   ("Days 31–60: train leaders, run huddles", "接下来三十天"),
                   ("Days 61–90: audit, link to FMEA, expand", "最后三十天")],
        "example": "Roll out QRQC like an operating system, not a standalone form.",
        "example_cue": "像推行操作系统一样推行QRQC",
        "script": "现在， 像推行操作系统一样推行QRQC， 而不是当成一张独立表格。 先选一个高风险试点区域， 在那里把方法做稳定。 前三十天， 设定触发条件、 层级和管理板。 接下来三十天， "
                  "培训产线主管， 开展碰头会。 最后三十天， 审核行动， 把它们和FMEA关联， 再推广到其他产线。 谁负责什么？",
    },
    {
        "key": "p15", "num": 15, "title": "The Issue Record & Roles",
        "points": [("Plant head sponsors", "厂长担任发起人"),
                   ("Quality owns the method", "质量部负责方法"),
                   ("Production owns the reaction", "生产部负责即时反应"),
                   ("Engineering owns the technical fixes", "工程部负责技术对策"),
                   ("One record for every issue", "每个问题只保留一份记录")],
        "example": "The test: could someone rebuild the whole event from your record alone?",
        "example_cue": "别人能重建整个事件吗",
        "script": "厂长担任发起人。 质量部负责方法。 生产部负责即时反应。 工程部负责技术对策。 每个问题只保留一份记录。 里面有问题、 照片和可疑时间窗。 里面有围堵和核对、 原因、 "
                  "行动和证据。 检验标准是这样的。 只凭你的记录， 别人能重建整个事件吗？ 快速反应， 但一定要用证据关闭。",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "flow", "items": [
        {"label": "Detect, make it visible", "icon": "sensor", "with": 0},
        {"label": "Contain: protect the customer", "icon": "lock", "with": 1},
        {"label": "Cause with facts, prove the fix", "icon": "search", "tone": "good", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Reset the tester", "sub": "and run on", "icon": "power"},
            {"label": "Isolate the work order", "sub": "QRQC starts here", "icon": "lock"}]}},
    "p02": {"type": "icons", "items": [
        {"label": "Real place, real parts", "icon": "walk"}, {"label": "Facts, never blame", "icon": "search"},
        {"label": "React at once", "icon": "warning"}, {"label": "Containment is not the fix", "icon": "lock"}]},
    "p03": {"type": "flow", "items": [
        {"label": "Level 1: line or shift", "sub": "Stop, segregate, log", "icon": "person", "with": 0},
        {"label": "Level 2: cross-functional team", "sub": "Investigate and act", "icon": "gear", "with": 1},
        {"label": "Level 3: plant leaders", "sub": "Resources, the customer", "icon": "shield", "with": 2}]},
    "p04": {"type": "timeline", "items": [
        {"label": "Detect, find station and lot, isolate", "sub": "0–5", "span": 5, "icon": "sensor"},
        {"label": "Tell the lead and Quality, keep samples", "sub": "Next", "span": 8, "icon": "person"},
        {"label": "Find the last known good point", "sub": "Then", "span": 7, "icon": "search"},
        {"label": "Quarantine, record, assign", "sub": "By 30", "span": 10, "icon": "lock"}]},
    "p05": {"type": "icons", "items": [
        {"label": "What, where, when, who", "icon": "search", "with": 0},
        {"label": "How detected, how many", "icon": "count", "with": 1},
        {"label": "Rejects vs suspects", "icon": "stack", "with": 2}],
        "then": {"type": "stat", "value": 24, "suffix": " / 800", "icon": "camera", "label": "cameras failed focus",
                 "unit": "10:00 to noon, right after a lens fixture changeover", "with": "example"}},
    "p06": {"type": "icons", "items": [
        {"label": "Find the scope", "icon": "search"}, {"label": "Hold it", "icon": "lock"},
        {"label": "Screen by risk", "icon": "test"}, {"label": "Reconcile", "icon": "count"}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "2,000 suspect cameras", "icon": "stack", "with": "example"},
            {"label": "Good + failed + waiting", "icon": "count", "with": "example"},
            {"label": "= 2,000: none missing", "icon": "check", "tone": "good", "with": "example"}]}},
    "p07": {"type": "icons", "items": [
        {"label": "Open", "icon": "warning", "tone": "bad", "with": 1},
        {"label": "Verifying", "icon": "clock", "with": 1},
        {"label": "Proven", "sub": "Only then: green", "icon": "check", "tone": "good", "with": 1}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "New problems", "icon": "warning", "with": "example"},
            {"label": "Containment", "icon": "lock", "with": "example"},
            {"label": "Actions, escalations", "icon": "sequence", "with": "example"}]}},
    "p08": {"type": "icons", "items": [
        {"label": "People", "icon": "person", "with": 2}, {"label": "Machine", "icon": "gear", "with": 2},
        {"label": "Method", "icon": "clipboard", "with": 2}, {"label": "Material", "icon": "box", "with": 2},
        {"label": "Measurement", "icon": "scale", "with": 2}, {"label": "Environment", "icon": "wave", "with": 2}]},
    "p09": {"type": "icons", "items": [
        {"label": "Happened + escaped", "icon": "search"}, {"label": "Engineered controls", "icon": "key"},
        {"label": "Cycle time, safety", "icon": "clock"}, {"label": "FMEA, SOP, training", "icon": "clipboard"}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "“Check the fixture”", "sub": "A verbal reminder", "icon": "person"},
            {"label": "Fixture scan", "sub": "Linked to its approved recipe", "icon": "barcode"}]}},
    "p10": {"type": "icons", "items": [
        {"label": "Installed is not proven", "icon": "cross", "tone": "bad"}, {"label": "Challenge it", "icon": "test"},
        {"label": "Across shifts, models", "icon": "sequence"}, {"label": "Every unit decided", "icon": "check"}],
        "then": {"type": "stat", "value": 10, "suffix": " days", "icon": "calendar", "label": "of production with no repeat",
                 "unit": "before the board turns green", "with": "example"}},
    "p11": {"type": "icons", "items": [
        {"label": "Response time", "icon": "clock"}, {"label": "Containment coverage", "icon": "count"},
        {"label": "Yield, defect rate", "icon": "chartUp"}, {"label": "On-time closure", "icon": "calendar"}],
        "then": {"type": "stat", "value": 5, "suffix": "%", "icon": "warning", "label": "of suspect units still out there",
                 "unit": "Finding 95% is not done", "with": "example"}},
    "p12": {"type": "flow", "items": [
        {"label": "24 of 800 fail focus", "sub": "Normal: under 0.5%", "icon": "camera", "tone": "bad", "with": 0},
        {"label": "Hold since the last good setup", "icon": "lock", "with": 1},
        {"label": "Compare fixture, recipe, trend", "icon": "search", "with": 2},
        {"label": "Wrong recipe reproduced it", "sub": "Only then: the cause", "icon": "test", "tone": "good", "with": "example"}]},
    "p13": {"type": "flow", "items": [
        {"label": "Carton label ≠ device", "icon": "label", "tone": "bad", "with": 0},
        {"label": "Hold the pallet, match serials", "icon": "lock", "with": 1},
        {"label": "MES match switched off", "sub": "During a printer fault, not logged", "icon": "warning", "tone": "bad", "with": "example"},
        {"label": "Forced serial-to-SKU match", "sub": "Every bypass logged", "icon": "barcode", "tone": "good", "with": 3}]},
    "p14": {"type": "timeline", "items": [
        {"label": "Triggers, levels, board", "sub": "Days 1–30", "icon": "clipboard", "with": 1},
        {"label": "Train leaders, run huddles", "sub": "31–60", "icon": "person", "with": 2},
        {"label": "Audit, link to FMEA, expand", "sub": "61–90", "icon": "chartUp", "with": 3}]},
    "p15": {"type": "icons", "items": [
        {"label": "Plant head", "sub": "Sponsors", "icon": "person"}, {"label": "Quality", "sub": "The method", "icon": "shield"},
        {"label": "Production", "sub": "The reaction", "icon": "wrench"}, {"label": "Engineering", "sub": "The fixes", "icon": "gear"},
        {"label": "One record", "sub": "Every issue", "icon": "clipboard"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p07",
        "question": "1,900 of 2,000 suspect units have been found and screened. Is containment complete?",
        "options": ["Yes — 95% is good enough", "No — 100 suspect units are still unaccounted for",
                    "Yes, if the fix is installed"],
        "correct": 1,
        "explanation": "Containment coverage of 95% means 5% of the suspect population is still out there. "
                       "Containment is complete only when every unit is accounted for.",
        "q_script": "快速检查。 两千台可疑单元中， 已经找到并筛查了一千九百台。 围堵完成了吗？ 花几秒想一想。",
        "a_script": "没有。 还有一百台可疑单元下落不明。 只有每一台都找到， 围堵才算完成。",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "Focus failures jump at test right after a fixture changeover. The tester is reset and "
                    "passes. What should happen FIRST?",
        "options": ["Keep running — the tester passed", "Isolate units since the last good setup and record the evidence",
                    "Change the fixture back and say nothing", "Wait for the end-of-day meeting"],
        "correct": 1,
        "explanation": "Protect the customer first: hold everything since the last verified setup, keep samples "
                       "and records, then investigate. Resetting the tester hides the abnormality.",
        "q_script": "再来一题， 这次是个场景。 夹具换型后， 对焦失败突然增多。 有人重置了测试仪， 结果通过了。 首先应该做什么？ 想一想。",
        "a_script": "隔离上次良好设置以来的每一台， 并记录证据。 然后再调查。 重置测试仪只会掩盖问题。",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
