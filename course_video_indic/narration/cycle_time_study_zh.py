"""cycle_time_study in Chinese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Chinese neural female voice (zh-CN-XiaoxiaoNeural).

  bash tools/build_hindi.sh cycle_time_study_zh --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "ct_zh"
NAME = "cycle_time_study_zh"
LANG = "zh"
VOICE = "zh-CN-XiaoxiaoNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Chinese script for the voice. Longest first.
SPOKEN = {
    "Cycle Time Study": "周期时间研究",
    "Design Thinking": "设计思维",
    "Gemba": "现场",
    "TAKT": "节拍",
    "ECRS": "ECRS",
    "UPH": "UPH",
    "FPY": "FPY",
    "SOP": "SOP",
    "ESD": "ESD",
    "A": "A",
    "C": "C",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "报告说每个工位都快于二十四秒。 可显示器线还是完不成每小时目标， 一个班接一个班。 那到底是谁的数字错了？ 是不是很眼熟？ 这节课， 你会学习周期时间研究。 "
    "你会看到如何正确测一个工位， 找到真正的瓶颈， 不靠催人加快就能解决。 我们跟着伊姆兰， 他是显示器装配线的工艺工程师。"
)
OUTRO_SCRIPT = (
    "那么， 记住三件事。 先划定边界， 否则数字没法比较。 要看波动， 不只是平均数。 在瓶颈处改进方法， 绝不能跳过质量检查。 这周你的行动是这样的。 在一个工位测十个周期， "
    "把最长的那个和节拍比较。 完成这节课， 你做得很好。 接下来， 你会学习设计思维。"
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Cycle Time Is",
        "points": [("Time between completed units", "相邻两个完成品之间的时间"),
                   ("At a defined boundary", "在你划定的边界上测量"),
                   ("Under stated conditions", "在你说明的条件下测量")],
        "example": "The report said station C took 21 seconds. Imran's stopwatch said 28.",
        "example_cue": "报告说显示测试工位",
        "script": "先给一个清楚的定义。 周期时间是指， 相邻两个完成品之间的时间。 在你划定的边界上测量， 在你说明的条件下测量。 听起来简单， 对吧？ 其实并不简单。 报告说显示测试工位， "
                  "用时二十一秒。 伊姆兰拿着秒表站在那里， 测出来是二十八秒。 两个数字都是真实的。 怎么会都对呢？",
    },
    {
        "key": "p02", "num": 2, "title": "Boundaries Matter",
        "points": [("Manual time: hands-on work", "手工时间是动手的工作"),
                   ("Machine time: test, dispense, cure", "机器时间是自动的"),
                   ("Station cycle: the real repeat interval", "工位周期是真实的重复间隔"),
                   ("Same boundary, or no comparison", "如果两个团队边界不同")],
        "example": "21 seconds came from old standard times. 28 seconds was the real unit-to-unit interval.",
        "example_cue": "报告用的是旧的标准工时",
        "script": "因为他们测的东西不同。 手工时间是动手的工作， 比如紧固和连接。 机器时间是自动的， 比如测试或固化。 工位周期是真实的重复间隔， 包含重叠部分。 你不能简单相加。 "
                  "报告用的是旧的标准工时， 没算重试和等待。 伊姆兰测的是， 从一台完成到下一台。 如果两个团队边界不同， 数字就没法比较。 那么， 哪个数字对客户最重要？",
    },
    {
        "key": "p03", "num": 3, "title": "Cycle Time vs TAKT, Lead Time, UPH",
        "points": [("Cycle time: how often you finish one", "周期时间问"),
                   ("TAKT: the pace demand needs", "节拍问"),
                   ("Lead time: order to finish, with waiting", "交付周期是整个过程"),
                   ("UPH: good units per hour", "UPH计算每小时良品数")],
        "example": "Imran's line: TAKT 24 seconds, so it needs 150 monitors an hour.",
        "example_cue": "在伊姆兰的线上",
        "script": "四个指标听着相似， 回答的问题却不同。 周期时间问， 多久完成一个？ 节拍问， 需求要什么速度？ 交付周期是整个过程， 从下单到完成， 包括等待。 它可能是几天， "
                  "哪怕周期只有几秒。 UPH计算每小时良品数。 在伊姆兰的线上， 节拍是二十四秒。 也就是每小时一百五十台。 你跟踪的是哪一个？",
    },
    {
        "key": "p04", "num": 4, "title": "Comparing With TAKT",
        "points": [("Above TAKT: a capacity shortfall", "如果周期时间高于节拍"),
                   ("Equal to TAKT: no headroom", "如果正好相等"),
                   ("Below TAKT: headroom, don't overproduce", "如果低于节拍")],
        "example": "Station C at 28 seconds sits 4 seconds above a 24-second TAKT.",
        "example_cue": "伊姆兰的显示测试工位",
        "script": "现在拿周期和节拍比较。 如果周期时间高于节拍， 这个工位就跟不上。 你的产能不够。 如果正好相等， 就没有任何余地， 应对小故障或停机。 如果低于节拍， 你就有余量。 "
                  "但别拿它去过量生产。 伊姆兰的显示测试工位， 是二十八秒。 比节拍高四秒， 每个周期都是。 那么， 怎样做一次可信的研究？",
    },
    {
        "key": "p05", "num": 5, "title": "Preparing the Study",
        "points": [("A clear purpose and station", "选定工位"),
                   ("Record the conditions", "写下条件"),
                   ("Normal cycles only, delays logged", "把开机、 换型和返工"),
                   ("Explain it to the operator", "还要告诉操作员你来的原因")],
        "example": "Imran's goal: measure station C's repeat interval to check capacity against TAKT.",
        "example_cue": "伊姆兰的目标只有一句话",
        "script": "好的研究从目的开始。 选定工位， 可以是疑似瓶颈， 或波动很大的工位。 写下条件。 也就是型号、 操作员、 班次和工具。 把开机、 换型和返工， 和正常周期分开。 "
                  "还要告诉操作员你来的原因。 你研究的是过程， 不是评判他们。 伊姆兰的目标只有一句话。 对照节拍检查C工位。 准备好拆分工作了吗？",
    },
    {
        "key": "p06", "num": 6, "title": "Breaking Down the Elements",
        "points": [("Split work into visible elements", "把工作拆成看得见的小要素"),
                   ("Clear start and finish for each", "每个要素都要有清楚的起点和终点"),
                   ("Waiting recorded separately", "等待要和作业时间分开记录"),
                   ("Never cut quality or safety checks", "千万别去掉必需的质量或安全检查")],
        "example": "Station C: load 4 s, scan label 3 s, display test 13 s, serial label 4 s, unload 3 s, "
                   "waiting 1 s.",
        "example_cue": "分成了六个部分",
        "script": "把工作拆成看得见的小要素。 每个要素都要有清楚的起点和终点， 这样就不会重复计算。 等待要和作业时间分开记录。 再把每一步分成增值、 必要或纯浪费。 "
                  "千万别去掉必需的质量或安全检查。 伊姆兰把C工位， 分成了六个部分。 上料、 扫标签、 显示测试、 贴序列号标签、 下料， 还有一点等待。 你会先看哪里？",
    },
    {
        "key": "p07", "num": 7, "title": "The Stopwatch Sheet",
        "points": [("Time repeated cycles, not one", "要连续测很多个周期"),
                   ("Average: 28 s. Range: 26 to 32 s", "平均是二十八秒"),
                   ("Log every abnormal cycle", "每个异常周期都要记录原因")],
        "example": "The longest cycle: 32 seconds, when the label scan failed twice.",
        "example_cue": "最长的那个周期",
        "script": "别相信一个看着不错的周期。 要连续测很多个周期。 伊姆兰测了十个。 平均是二十八秒。 但范围从二十六秒， 一直到三十二秒。 每个异常周期都要记录原因， 不只是数字。 "
                  "最长的那个周期， 是标签扫描失败了两次。 只看平均数， 就会把它藏起来。 你最长的周期藏着什么？",
    },
    {
        "key": "p08", "num": 8, "title": "Calculating Capacity",
        "points": [("Hourly output = 3,600 ÷ cycle time", "每小时产量等于"),
                   ("Station C: about 129 an hour", "在二十八秒时"),
                   ("Stations needed = work content ÷ TAKT", "要算需要几个工位")],
        "example": "Demand needs 150 an hour. Station C makes about 129. That's the gap.",
        "example_cue": "需求是一百五十台",
        "script": "现在把时间换算成产能。 每小时产量等于， 一小时的秒数除以周期时间。 在二十八秒时， C工位每小时大约做一百二十九台。 需求是一百五十台。 这就是差距， 一目了然。 "
                  "要算需要几个工位， 用总作业内容除以节拍， 再向上取整。 说明每一个假设。 你的计划用的是扣除休息后的净时间吗？",
    },
    {
        "key": "p09", "num": 9, "title": "Variation Matters",
        "points": [("Averages hide long cycles", "平均数会掩盖造成排队的长周期"),
                   ("Plot cycles in time order", "按时间顺序画出周期"),
                   ("Never delete long cycles to look good", "千万别为了好看的平均数删掉长周期"),
                   ("Report spread and % over TAKT", "报告典型时间、 波动范围")],
        "example": "Station C: 3 of 10 cycles ran 30 seconds or more.",
        "example_cue": "在C工位",
        "script": "这里有个陷阱。 两个工位平均数可以一样， 表现却差很多。 平均数会掩盖造成排队的长周期。 所以， 按时间顺序画出周期。 合并之前， 先按型号和班次分开。 "
                  "千万别为了好看的平均数删掉长周期。 要去调查它们。 报告典型时间、 波动范围， 以及超过节拍的频率。 在C工位， 十个周期里有三个， 达到三十秒或更长。 是不是很眼熟？",
    },
    {
        "key": "p10", "num": 10, "title": "Finding the Bottleneck",
        "points": [("The slowest station sets the pace", "最慢的工位通常决定节奏"),
                   ("Look for queues before, idle after", "看它前面有没有排队"),
                   ("Fix the constraint first", "先解决约束")],
        "example": "Stations A 19 s, B 22 s, C 28 s, D 21 s. Station C caps the line.",
        "example_cue": "伊姆兰测了全部四个工位",
        "script": "那么， 到底哪个工位限制了你的线？ 最慢的工位通常决定节奏。 看它前面有没有排队， 后面有没有人在等。 伊姆兰测了全部四个工位。 底座和后盖、 装主板、 显示测试和包装。 "
                  "只有显示测试高于节拍。 先解决约束。 加快其他任何工位， 只会堆积更多在制品。 那么， C工位为什么慢？",
    },
    {
        "key": "p11", "num": 11, "title": "Why Is It Slow?",
        "points": [("Go and see: the real station", "伊姆兰去了现场"),
                   ("Method, design, machine or waiting?", "工位慢， 可能是方法问题"),
                   ("Check retries, alarms and timestamps", "他查看了扫描重试")],
        "example": "Label scan retries, and a serial label applied at the test station itself.",
        "example_cue": "他发现了两件事",
        "script": "伊姆兰去了现场， 观察真实的工位。 工位慢， 可能是方法问题、 设计问题、 机器慢， 或者只是在等待。 每种都要不同的对策。 他查看了扫描重试、 报警代码和测试时间戳。 "
                  "他发现了两件事。 标签贴歪了， 扫描器经常读不到。 而且操作员还要贴序列号标签， 就在那里， 在周期之内。 你会怎么做？",
    },
    {
        "key": "p12", "num": 12, "title": "Improve the Method",
        "points": [("Eliminate, Combine, Rearrange, Simplify", "想想ECRS"),
                   ("Simple, low-cost fixes first", "再看简单的低成本对策"),
                   ("Never skip tests to save time", "但千万不要靠跳过测试")],
        "example": "A label guide straightens every label. The scanner reads first time.",
        "example_cue": "伊姆兰加了一个小小的标签导向",
        "script": "先改方法， 再要求别人加快。 想想ECRS。 取消、 合并、 重排和简化。 再看简单的低成本对策， 比如导向、 送料器和条码检查。 但千万不要靠跳过测试、 "
                  "扭矩检查或ESD控制来缩短周期。 那不是改进。 伊姆兰加了一个小小的标签导向。 现在每张标签都是正的， 扫描器一次就能读到。 那序列号标签呢？",
    },
    {
        "key": "p13", "num": 13, "title": "Rebalancing the Line",
        "points": [("Move work to stations with spare time", "把工作移到有空闲时间的工位"),
                   ("Keep sequence, skills and checks", "检查新工位的顺序"),
                   ("No new walking or ergonomic risk", "还要确保不增加走动")],
        "example": "Serial label moved to station A: A 23 s, C 23 s. Every station now sits below TAKT.",
        "example_cue": "伊姆兰把序列号标签",
        "script": "接下来， 重新平衡生产线。 把工作移到有空闲时间的工位， 但必须安全。 检查新工位的顺序、 工具、 技能和检查项。 还要确保不增加走动、 劳累或缺陷风险。 伊姆兰把序列号标签， "
                  "移到了A工位。 A工位变成二十三秒。 C工位降到二十三秒。 现在每个工位都低于节拍。 故事就这样结束了吗？",
    },
    {
        "key": "p14", "num": 14, "title": "Prove It, Then Standardize",
        "points": [("Trial across shifts and models", "在不同班次和型号上试运行"),
                   ("Compare spread, FPY and output", "比较波动、 一次合格率和产量"),
                   ("Update standard work and train", "就更新标准作业"),
                   ("Escalate drift fast", "设一个触发点")],
        "example": "Trigger: 3 cycles in a row over TAKT means the team leader checks the station.",
        "example_cue": "伊姆兰的触发点很简单",
        "script": "还没有。 一个顺利的上午， 什么也证明不了。 在不同班次和型号上试运行。 比较波动、 一次合格率和产量， 不只是平均数。 如果质量稳定， 就更新标准作业， 培训每个班次。 "
                  "设一个触发点， 偏移就能很快被发现。 伊姆兰的触发点很简单。 连续三个周期超过节拍， 班长就去检查工位。 谁来检查你的工位？",
    },
    {
        "key": "p15", "num": 15, "title": "Your 30-Day Plan",
        "points": [("Week 1: define and baseline", "第一周"),
                   ("Week 2: find the bottleneck", "第二周"),
                   ("Week 3: trial one countermeasure", "第三周"),
                   ("Week 4: verify, standardize, train", "第四周")],
        "example": "Imran's line now meets 150 monitors an hour, with first pass yield unchanged.",
        "example_cue": "伊姆兰的线现在达到每小时一百五十台",
        "script": "现在轮到你了。 这是一个简单的三十天计划。 第一周， 划定一个工位的边界， 至少测十个周期。 第二周， 找到瓶颈和原因。 第三周， 试行一项对策。 第四周， 验证效果， "
                  "更新SOP， 并培训。 伊姆兰的线现在达到每小时一百五十台， 一次合格率也没有下降。 你会先测哪个工位？",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Unit to unit", "icon": "sequence", "with": 0},
        {"label": "Defined boundary", "icon": "pin", "with": 1},
        {"label": "Stated conditions", "icon": "clipboard", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "21 s", "sub": "The report", "icon": "clipboard", "with": "example"},
            {"label": "28 s", "sub": "Imran's stopwatch", "icon": "clock", "with": "example"}]}},
    "p02": {"type": "icons", "items": [
        {"label": "Manual", "sub": "Hands-on work", "icon": "hand", "with": 0},
        {"label": "Machine", "sub": "Test, dispense, cure", "icon": "gear", "with": 1},
        {"label": "Station cycle", "sub": "Real repeat interval", "icon": "clock", "tone": "good", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Old standard times", "sub": "21 seconds", "icon": "clipboard", "with": "example"},
            {"label": "Unit to unit", "sub": "28 seconds", "icon": "sequence", "tone": "good", "with": "example"}]}},
    "p03": {"type": "icons", "items": [
        {"label": "Cycle time", "sub": "How often you finish", "icon": "clock", "with": 0},
        {"label": "TAKT", "sub": "Pace demand needs", "icon": "wave", "with": 1},
        {"label": "Lead time", "sub": "Order to finish", "icon": "calendar", "with": 2},
        {"label": "UPH", "sub": "Good units per hour", "icon": "count", "with": 3}],
        "then": {"type": "stat", "value": 150, "icon": "count", "label": "monitors an hour needed",
                 "unit": "TAKT 24 seconds", "with": "example"}},
    "p04": {"type": "ladder", "top": "SHORTFALL", "bottom": "HEADROOM", "items": [
        {"label": "Above TAKT", "icon": "warning", "tone": "bad", "with": 0},
        {"label": "Equal to TAKT", "icon": "scale", "with": 1},
        {"label": "Below TAKT", "icon": "check", "tone": "good", "with": 2}],
        "then": {"type": "bars", "label": "TAKT", "value": 24, "suffix": " s", "with": "example", "items": [
            {"label": "Station C", "value": 28, "tone": "bad", "with": "example"}]}},
    "p05": {"type": "flow", "items": [
        {"label": "Purpose and station", "icon": "pin", "with": 0},
        {"label": "Conditions", "icon": "clipboard", "with": 1},
        {"label": "Normal cycles only", "icon": "clock", "with": 2},
        {"label": "Explain to operator", "icon": "person", "tone": "good", "with": 3}]},
    "p06": {"type": "bars", "label": "", "note": "Station C elements: 28 s in total", "with": "example", "items": [
        {"label": "Load", "value": 4, "with": "example"},
        {"label": "Scan", "value": 3, "with": "example"},
        {"label": "Test", "value": 13, "with": "example"},
        {"label": "Serial label", "value": 4, "with": "example"},
        {"label": "Unload", "value": 3, "with": "example"},
        {"label": "Wait", "value": 1, "tone": "bad", "with": "example"}]},
    "p07": {"type": "bars", "label": "", "note": "Ten cycles timed at station C (seconds)", "items": [
        {"label": "Fastest", "value": 26, "tone": "good", "with": 1},
        {"label": "Average", "value": 28, "with": 1},
        {"label": "Slowest", "value": 32, "tone": "bad", "with": "example"}]},
    "p08": {"type": "compare", "before": {"label": "Station C", "value": 129}, "after": {"label": "Demand", "value": 150},
            "unit": "monitors an hour", "note": "3,600 ÷ 28 ≈ 129", "with": 1},
    "p09": {"type": "icons", "items": [
        {"label": "Averages hide", "icon": "search", "tone": "bad", "with": 0},
        {"label": "Time order", "icon": "chartUp", "with": 1},
        {"label": "Keep long cycles", "icon": "lock", "with": 2},
        {"label": "Spread, % over TAKT", "icon": "scale", "with": 3}],
        "then": {"type": "stat", "value": 3, "suffix": " / 10", "icon": "clock", "label": "cycles at 30 seconds or more",
                 "unit": "station C", "with": "example"}},
    "p10": {"type": "bars", "label": "TAKT", "value": 24, "suffix": " s", "with": "example", "items": [
        {"label": "A", "value": 19, "with": "example"},
        {"label": "B", "value": 22, "with": "example"},
        {"label": "C", "value": 28, "tone": "bad", "with": "example"},
        {"label": "D", "value": 21, "with": "example"}]},
    "p11": {"type": "icons", "items": [
        {"label": "Method", "icon": "clipboard", "with": 1},
        {"label": "Design", "icon": "shape", "with": 1},
        {"label": "Machine", "icon": "gear", "with": 1},
        {"label": "Waiting", "icon": "clock", "with": 1}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Labels at an angle", "icon": "label", "tone": "bad", "with": "example"},
            {"label": "Scan retries", "icon": "barcode", "tone": "bad", "with": "example"},
            {"label": "Serial label inside the cycle", "icon": "sticker", "tone": "bad", "with": "example"}]}},
    "p12": {"type": "steps", "items": [
        {"label": "Eliminate", "with": 0}, {"label": "Combine", "with": 0},
        {"label": "Rearrange", "with": 0}, {"label": "Simplify", "with": 0}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Before", "sub": "Labels at an angle, scan retries", "icon": "barcode", "tone": "bad", "with": "example"},
            {"label": "Label guide", "sub": "Reads first time", "icon": "check", "tone": "good", "with": "example"}]}},
    "p13": {"type": "bars", "label": "TAKT", "value": 24, "suffix": " s", "with": "example", "items": [
        {"label": "A", "value": 23, "with": "example"},
        {"label": "B", "value": 22, "with": "example"},
        {"label": "C", "value": 23, "tone": "good", "with": "example"},
        {"label": "D", "value": 21, "with": "example"}]},
    "p14": {"type": "flow", "items": [
        {"label": "Trial: shifts, models", "icon": "calendar", "with": 0},
        {"label": "Spread, FPY, output", "icon": "chartUp", "with": 1},
        {"label": "Standard work, training", "icon": "clipboard", "with": 2},
        {"label": "Trigger: 3 over TAKT", "icon": "warning", "tone": "good", "with": "example"}]},
    "p15": {"type": "timeline", "items": [
        {"label": "Define and baseline", "sub": "Week 1", "icon": "clock", "with": 0},
        {"label": "Bottleneck", "sub": "Week 2", "icon": "search", "with": 1},
        {"label": "Trial", "sub": "Week 3", "icon": "wrench", "with": 2},
        {"label": "Standardize", "sub": "Week 4", "icon": "check", "tone": "good", "with": 3}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "A station's cycle time is 30 seconds. What is its theoretical output per hour?",
        "options": ["90 units", "120 units", "180 units"],
        "correct": 1,
        "explanation": "Hourly output = 3,600 ÷ cycle time = 3,600 ÷ 30 = 120 units an hour, before any losses.",
        "q_script": "快速检查。 一个工位的周期时间是三十秒。 它每小时的理论产量是多少？ 想几秒钟。",
        "a_script": "答案是一百二十台。 用一小时的秒数除以周期时间， 记住， 这还没算任何损失。",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "After a change, a station's cycle time drops from 28 to 22 seconds, but first pass yield "
                    "falls. What now?",
        "options": ["Standardize it: the station is faster",
                    "Hold the change and find why quality dropped",
                    "Add a final inspector to catch the defects"],
        "correct": 1,
        "explanation": "A faster cycle that makes more defects isn't an improvement. Hold the change, find why "
                       "yield fell, and only standardize once quality holds.",
        "q_script": "再来一题， 这次是个情景。 一次改动后， 某个工位快了六秒。 但一次合格率下降了。 团队该怎么做？ 想一想。",
        "a_script": "先暂停这个改动， 找出质量下降的原因。 周期更快， 缺陷更多， 根本不算改进。",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
