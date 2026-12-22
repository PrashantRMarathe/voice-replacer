"""burn_down_chart in Chinese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Chinese neural female voice (zh-CN-XiaoxiaoNeural).

  bash tools/build_hindi.sh burn_down_chart_zh --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "bd_zh"
NAME = "burn_down_chart_zh"
LANG = "zh"
VOICE = "zh-CN-XiaoxiaoNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Chinese script for the voice. Longest first.
SPOKEN = {
    "Cycle Time Study": "周期时间研究",
    "Burn Down Chart": "燃尽图",
    "Kaizen": "改善",
    "RF": "RF",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "上个月， 卡车开走时少了八十台路由器。 谁也没料到， 直到周五下午。 是不是很眼熟？ 这节课， 你会学习燃尽图。 你会看到如何跟踪剩余的工作。 你会在第二天， "
    "而不是第五天发现延误， 并及时补回。 我们跟着斯内哈， 她是无线路由器线的生产主管， 看她如何确保这种事不再发生。"
)
OUTRO_SCRIPT = (
    "所以， 记住三件事。 先画理想线， 绝不为了好看重画。 只计入真正完成的良品。 当线升到理想线上方， 当天就行动， 并指定负责人。 这是你本周的行动。 选一项有截止期限的工作， "
    "在明天开班前， 画出它的燃尽曲线。 完成这节课， 你做得很好。 下一课， 你会学习周期时间研究。"
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What a Burn-Down Shows",
        "points": [("Work left vs time available", "燃尽曲线显示还剩多少工作"),
                   ("Up: work remaining. Across: time", "纵轴是剩余工作量"),
                   ("The line falls toward zero", "线就应该往零下降")],
        "example": "Sneha's chart: a whiteboard beside the line, visible to every shift.",
        "example_cue": "斯内哈把图画在线边的白板上",
        "script": "思路是这样的。 燃尽曲线显示还剩多少工作， 对比你手上的时间。 纵轴是剩余工作量。 横轴是时间。 团队每完成一些工作， 线就应该往零下降。 就这么简单。 简单， 但很有力。 "
                  "斯内哈把图画在线边的白板上， 每个班次都能看到。 那么， 精益为什么喜欢这么简单的图？",
    },
    {
        "key": "p02", "num": 2, "title": "Why Lean Uses It",
        "points": [("A target becomes a visible path", "因为它把目标变成一条看得见的路径"),
                   ("See a gap while it's small", "差距还小的时候"),
                   ("Focus on the constraint", "你还能把人力集中在")],
        "example": "Last month: only a due date. The gap showed up on Friday afternoon.",
        "example_cue": "上个月",
        "script": "因为它把目标变成一条看得见的路径。 只有交期， 什么也说明不了， 直到错过。 燃尽曲线每天告诉你， 是否在正轨上。 差距还小的时候， 你就能看到。 你还能把人力集中在， "
                  "阻碍完成的那个约束上。 上个月， 斯内哈只有一个交期。 她周五才发现差距。 多出两天， 对你来说值多少？",
    },
    {
        "key": "p03", "num": 3, "title": "What It's For",
        "points": [("Remaining work visible to everyone", "它让剩余工作对整个团队可见"),
                   ("Actual progress vs required pace", "它把实际进度和所需节奏对比"),
                   ("Catch delays early", "它及早发现延误"),
                   ("Recovery backed by facts", "它用事实支撑补救行动")],
        "example": "The goal: every planned unit reaches zero by the due date.",
        "example_cue": "目标很简单",
        "script": "那么， 燃尽曲线到底能帮你做什么？ 它让剩余工作对整个团队可见， 而不只是计划员。 它把实际进度和所需节奏对比。 它及早发现延误， 趁补救成本还低。 它用事实支撑补救行动， "
                  "而不是感觉。 目标很简单。 每一个计划单位， 在交期前归零。 我们看看图上有什么。",
    },
    {
        "key": "p04", "num": 4, "title": "The Five Elements",
        "points": [("Axes: work remaining, time", "纵轴是剩余工作量"),
                   ("Ideal line: the pace you need", "理想线是你需要的节奏"),
                   ("Actual line: what really happened", "实际线是真实发生的情况"),
                   ("Gap: actual minus ideal", "差距就是两条线之间的距离")],
        "example": "Sneha tracks routers still waiting to finish, day by day.",
        "example_cue": "斯内哈逐日跟踪",
        "script": "燃尽曲线有五个部分。 纵轴是剩余工作量， 单位可以是台数、 缺陷、 行动或小时。 横轴是时间， 按班次、 天或周。 理想线是你需要的节奏。 实际线是真实发生的情况。 "
                  "差距就是两条线之间的距离。 斯内哈逐日跟踪， 还没完成的路由器。 你的线上会数哪种单位？",
    },
    {
        "key": "p05", "num": 5, "title": "Sneha's Challenge",
        "points": [("1,000 routers in work in progress", "一千台路由器卡在在制品里"),
                   ("5 working days to the truck", "卡车五个工作日后出发"),
                   ("Remaining = planned − completed", "剩余工作")],
        "example": "Day 0: nothing completed, 1,000 routers remaining.",
        "example_cue": "第零天",
        "script": "这是斯内哈本月的挑战。 一千台路由器卡在在制品里。 它们还要做终测和包装， 只有良品才算数。 卡车五个工作日后出发。 计算从简单开始。 剩余工作， 等于计划总工作， "
                  "减去目前已完成的。 第零天， 什么都没做， 一千台全都剩着。 你猜她每天需要什么节奏？",
    },
    {
        "key": "p06", "num": 6, "title": "The Ideal Burn Rate",
        "points": [("Rate = total work ÷ periods", "等于总工作量除以可用的周期数"),
                   ("1,000 ÷ 5 = 200 a day", "每天两百台"),
                   ("Draw it first, never redraw it", "开工前画好")],
        "example": "Ideal line: 1,000 → 800 → 600 → 400 → 200 → 0",
        "example_cue": "所以她的理想线",
        "script": "理想燃尽速度， 等于总工作量除以可用的周期数。 对斯内哈来说， 就是一千台路由器分五天。 每天两百台。 所以她的理想线， 分五个相等的台阶降到零。 这条直线就是她的计划。 "
                  "开工前画好， 绝不为了好看重画。 挪动计划， 就藏住了差距。 那么， 两天后发生了什么？",
    },
    {
        "key": "p07", "num": 7, "title": "Day Two: Finding the Gap",
        "points": [("Completed: 320", "她的团队完成了三百二十台路由器"),
                   ("Remaining: 680. Ideal: 600", "所以还剩六百八十台"),
                   ("Gap: 80 behind plan", "差距是落后计划八十台"),
                   ("Three days to recover, quality intact", "她有三天时间补回来")],
        "example": "Spotted on Tuesday, not Friday.",
        "example_cue": "而且她周二就知道了",
        "script": "第二天结束时， 斯内哈更新了图。 她的团队完成了三百二十台路由器。 所以还剩六百八十台。 但理想线说应该剩六百台。 差距是落后计划八十台。 这是灾难吗？ 不是， 但这是个信号。 "
                  "她有三天时间补回来， 不能在质量上偷工减料。 而且她周二就知道了， 不是周五。",
    },
    {
        "key": "p08", "num": 8, "title": "Reading the Lines",
        "points": [("Above ideal: behind. Find the constraint", "如果实际线在理想线上方"),
                   ("Below ideal: ahead. Confirm quality", "如果在下方"),
                   ("Ahead with bad units isn't ahead", "用不良品换来的超前")],
        "example": "Sneha's line sits above the ideal. What's stopping routers from finishing?",
        "example_cue": "斯内哈的线在上方",
        "script": "那么， 怎么读这些线？ 如果实际线在理想线上方， 剩余工作就比计划多。 找出约束， 安排一个补救行动。 如果在下方， 说明你超前了。 很好， 但要确认质量， 并保持节奏。 "
                  "用不良品换来的超前， 根本不算超前。 斯内哈的线在上方。 所以她的问题很简单。 是什么卡住了路由器的完成？ 你会先查什么？",
    },
    {
        "key": "p09", "num": 9, "title": "Flat Lines & Reaching Zero",
        "points": [("Flat line: nothing closed", "平线表示什么都没完成"),
                   ("Check stoppage, owner, data", "所以查停机"),
                   ("At zero: verify, then close", "那线到零的时候呢")],
        "example": "Wednesday: Sneha's line went flat for a whole shift.",
        "example_cue": "周三",
        "script": "还有两种情况很重要。 平线表示什么都没完成。 要么工作停了， 要么没人更新图。 有时两者都有。 所以查停机， 查负责人， 查数据。 那线到零的时候呢？ 别光庆祝。 "
                  "确认每一台都符合验收标准， 再正式关闭。 周三， 斯内哈的线整整一个班都是平的。 你猜为什么？",
    },
    {
        "key": "p10", "num": 10, "title": "The Daily Review",
        "points": [("Update and compare", "更新"),
                   ("Explain the main cause", "说明任何不良差距的主要原因"),
                   ("Act: an owner and a due time", "行动"),
                   ("Confirm at the next update", "然后在下次更新时")],
        "example": "Sneha runs the review in 10 minutes, at the start of every shift.",
        "example_cue": "斯内哈每个班开始时",
        "script": "揭晓之前， 先看能发现它的习惯。 图要有用， 就得每天用同样的方式检讨。 更新， 记录已完成的， 重算剩余的。 对比实际和理想。 说明任何不良差距的主要原因。 行动， "
                  "要有负责人和完成时间。 然后在下次更新时， 确认线正在回弯。 斯内哈每个班开始时， 用十分钟做完这些。 你能做到吗？",
    },
    {
        "key": "p11", "num": 11, "title": "Sneha's Recovery",
        "points": [("Constraint: one RF tester down", "一台RF测试站停机校准"),
                   ("Second tester, priority staffing", "一名技术员让第二台测试仪上线"),
                   ("One named owner updates the chart", "她指定一名负责人")],
        "example": "Friday: zero routers remaining, a few hours before the truck.",
        "example_cue": "到周五",
        "script": "周三的平线原来是这样。 一台RF测试站停机校准。 路由器在它前面堆积。 也没人更新图， 因为没指定谁来更新。 斯内哈两件事都解决了。 一名技术员让第二台测试仪上线， "
                  "测试工位优先配人。 她指定一名负责人， 在固定时间更新图。 到周五， 线在卡车出发前几小时触到了零。 你还能用在哪里？",
    },
    {
        "key": "p12", "num": 12, "title": "Where to Use It",
        "points": [("A clear start, a clear finish, a deadline", "只要工作有明确的起始数量"),
                   ("Production: work in progress, recovery", "换型前清掉在制品"),
                   ("Quality: critical defects to zero", "出货前关闭所有严重缺陷"),
                   ("Maintenance and kaizen actions", "评审前完成未关闭的维修行动")],
        "example": "Sneha's quality team now burns down open defects to zero before shipment.",
        "example_cue": "斯内哈的质量团队",
        "script": "燃尽曲线不只用于生产。 只要工作有明确的起始数量， 明确的终点， 和截止期限， 就能用。 换型前清掉在制品。 发运截止前补回欠产。 出货前关闭所有严重缺陷。 "
                  "评审前完成未关闭的维修行动， 或改善任务。 斯内哈的质量团队， 现在也用它来消减未关闭缺陷。 这周你的现场， 有什么事有截止期限？",
    },
    {
        "key": "p13", "num": 13, "title": "Honest Data",
        "points": [("One unit, a frozen starting quantity", "全程使用同一个计量单位"),
                   ("Define “complete” before you start", "明确定义什么才算完成"),
                   ("Count only good output", "只计入符合质量的产出")],
        "example": "Routers waiting for retest: not counted as complete.",
        "example_cue": "周四",
        "script": "图的真实程度， 取决于数据。 全程使用同一个计量单位。 冻结起始数量， 除非范围变更获批。 明确定义什么才算完成。 只计入符合质量的产出。 周四， "
                  "斯内哈的团队想把等待复测的路由器算进去。 她说不行。 做了一半不算完成， 不合格品也不算。 你会把它们算进去吗？",
    },
    {
        "key": "p14", "num": 14, "title": "Common Mistakes",
        "points": [("Changing the starting quantity", "改动起始数量"),
                   ("Late or irregular updates", "更新太晚"),
                   ("Counting partial or rejected units", "把部分完成或被拒收的计入"),
                   ("A chart with no actions", "没有行动的图")],
        "example": "Sneha logs approved scope changes in a separate box beside her chart.",
        "example_cue": "斯内哈把获批的范围变更",
        "script": "注意几个常见错误。 改动起始数量， 会藏住原来的差距。 更新太晚， 意味着延误扩大后你才反应。 把部分完成或被拒收的计入， 会让进度看起来比实际好。 没有行动的图， "
                  "只是一份报告。 斯内哈把获批的范围变更， 记在图旁边单独的框里。 原来的差距一直看得见。 你见过哪种错误？",
    },
    {
        "key": "p15", "num": 15, "title": "Strengths, Limits & Checklist",
        "points": [("Simple, fast, an early warning", "燃尽曲线简单"),
                   ("Won't find the root cause by itself", "但它本身解释不了根本原因"),
                   ("Define, confirm, calculate, name an owner", "所以这是你的检查清单"),
                   ("Update, act, close only at zero", "然后更新")],
        "example": "Sneha pins this checklist beside every new chart.",
        "example_cue": "斯内哈在每张新图旁边",
        "script": "那么， 结论是什么？ 燃尽曲线简单， 读起来快， 还能在交期前提醒你。 但它本身解释不了根本原因。 而且它依赖诚实、 及时的更新。 所以这是你的检查清单。 定义工作， "
                  "以及什么算完成。 确认起始数量和日期。 算出理想速度， 指定负责人。 然后更新、 行动， 只在归零时关闭。 斯内哈在每张新图旁边， 都贴上这份清单。",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Work left", "icon": "stack", "with": 0},
        {"label": "Time available", "icon": "clock", "with": 1},
        {"label": "Falls to zero", "icon": "chartDown", "tone": "good", "with": 2}]},
    "p02": {"type": "versus", "items": [
        {"label": "Only a due date", "sub": "Gap found on Friday", "icon": "calendar", "tone": "bad", "with": "example"},
        {"label": "A burn-down", "sub": "Gap seen while it's small", "icon": "chartDown", "tone": "good", "with": 1}]},
    "p03": {"type": "icons", "items": [
        {"label": "Visible to all", "icon": "search", "with": 0},
        {"label": "Actual vs pace", "icon": "scale", "with": 1},
        {"label": "Early warning", "icon": "warning", "with": 2},
        {"label": "Facts, not feelings", "icon": "clipboard", "with": 3}]},
    "p04": {"type": "icons", "items": [
        {"label": "Work remaining", "sub": "Vertical axis", "icon": "stack", "with": 0},
        {"label": "Time", "sub": "Horizontal axis", "icon": "calendar", "with": 0},
        {"label": "Ideal line", "icon": "chartDown", "with": 1},
        {"label": "Actual line", "icon": "pin", "with": 2},
        {"label": "Gap", "icon": "scale", "tone": "bad", "with": 3}]},
    "p05": {"type": "stat", "value": 1000, "icon": "box", "label": "routers in work in progress",
            "unit": "5 working days to the truck", "with": 0},
    "p06": {"type": "bars", "label": "", "note": "Ideal line: 200 fewer routers each day", "with": "example", "items": [
        {"label": "Day 0", "value": 1000, "with": "example"},
        {"label": "Day 1", "value": 800, "with": "example"},
        {"label": "Day 2", "value": 600, "with": "example"},
        {"label": "Day 3", "value": 400, "with": "example"},
        {"label": "Day 4", "value": 200, "with": "example"},
        {"label": "Day 5", "value": 0, "tone": "good", "with": "example"}]},
    "p07": {"type": "bars", "label": "", "note": "Routers remaining, end of day 2: 80 behind plan", "items": [
        {"label": "Ideal", "value": 600, "tone": "good", "with": 1},
        {"label": "Actual", "value": 680, "tone": "bad", "with": 1}]},
    "p08": {"type": "versus", "items": [
        {"label": "Above ideal", "sub": "Behind: find the constraint", "icon": "chartUp", "tone": "bad", "with": 0},
        {"label": "Below ideal", "sub": "Ahead: confirm quality", "icon": "chartDown", "tone": "good", "with": 1}]},
    "p09": {"type": "flow", "items": [
        {"label": "Flat line", "sub": "Nothing closed", "icon": "warning", "tone": "bad", "with": 0},
        {"label": "Stoppage? Owner? Data?", "icon": "search", "with": 1},
        {"label": "At zero: verify, close", "icon": "check", "tone": "good", "with": 2}]},
    "p10": {"type": "steps", "items": [
        {"label": "Update", "with": 0}, {"label": "Compare", "with": 0},
        {"label": "Explain", "with": 1}, {"label": "Act", "with": 2},
        {"label": "Confirm", "with": 3}]},
    "p11": {"type": "flow", "items": [
        {"label": "RF tester down", "icon": "test", "tone": "bad", "with": 0},
        {"label": "Second tester online", "icon": "wrench", "with": 1},
        {"label": "One chart owner", "icon": "person", "with": 2}],
        "then": {"type": "stat", "value": 0, "icon": "check", "label": "routers remaining on Friday",
                 "unit": "a few hours before the truck", "with": "example"}},
    "p12": {"type": "icons", "items": [
        {"label": "Work in progress", "icon": "box", "with": 1},
        {"label": "Shortfall recovery", "icon": "chartUp", "with": 1},
        {"label": "Critical defects", "icon": "warning", "with": 2},
        {"label": "Maintenance, kaizen", "icon": "wrench", "with": 3}]},
    "p13": {"type": "icons", "items": [
        {"label": "One unit, frozen start", "icon": "lock", "with": 0},
        {"label": "“Complete” defined", "icon": "clipboard", "with": 1},
        {"label": "Good output only", "icon": "check", "tone": "good", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Waiting for retest", "sub": "Not complete", "icon": "cross", "tone": "bad", "with": "example"},
            {"label": "Passed and packed", "sub": "Counts", "icon": "check", "tone": "good", "with": "example"}]}},
    "p14": {"type": "icons", "items": [
        {"label": "Moved start quantity", "icon": "stack", "tone": "bad", "with": 0},
        {"label": "Late updates", "icon": "clock", "tone": "bad", "with": 1},
        {"label": "Partial or rejected", "icon": "trash", "tone": "bad", "with": 2},
        {"label": "No actions", "icon": "cross", "tone": "bad", "with": 3}]},
    "p15": {"type": "doc", "items": [
        {"label": "Define the work and “complete”", "icon": "clipboard", "with": 2},
        {"label": "Confirm start quantity and date", "icon": "calendar", "with": 2},
        {"label": "Ideal rate, one owner", "icon": "person", "with": 2},
        {"label": "Update, act, close only at zero", "icon": "check", "with": 3}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "800 units must be cleared in 4 days. After day 2, 340 are done. Where is the team?",
        "options": ["60 units ahead of plan", "60 units behind plan", "Exactly on plan"],
        "correct": 1,
        "explanation": "Ideal remaining at day 2 = 800 − 2 × 200 = 400. Actual remaining = 800 − 340 = 460. 460 "
                       "− 400 = 60 behind plan.",
        "q_script": "快速检查。 八百个单位必须在四天内清完。 第二天结束后， 完成了三百四十个。 团队现在处于什么位置？ 给你几秒钟。",
        "a_script": "他们落后六十个单位。 应该剩四百个， 但实际还剩四百六十个。 实际线在理想线上方。",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "A defect burn-down has been flat for two days. What should the team check first?",
        "options": ["Nothing: a flat line means things are stable",
                    "Whether work stopped, who owns it, and whether the data was updated",
                    "Redraw the ideal line to match reality"],
        "correct": 1,
        "explanation": "A flat line means nothing closed. Check for a stoppage, the owner and the data. "
                       "Redrawing the ideal line only hides the gap.",
        "q_script": "再来一题， 这次是个情景。 一张缺陷燃尽曲线已经平了两天。 团队应该先查什么？ 想一想。",
        "a_script": "查工作是否停了， 谁负责， 有没有人更新数据。 重画理想线只会藏住差距。",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
