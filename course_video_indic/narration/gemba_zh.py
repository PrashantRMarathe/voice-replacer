"""gemba in Chinese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Chinese neural female voice (zh-CN-XiaoxiaoNeural).

  bash tools/build_hindi.sh gemba_zh --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "gb_zh"
NAME = "gemba_zh"
LANG = "zh"
VOICE = "zh-CN-XiaoxiaoNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Chinese script for the voice. Longest first.
SPOKEN = {
    "Genbutsu": "现物",
    "Genjitsu": "现实",
    "Hancho": "班长",
    "Gemba": "现场",
    "PPE": "PPE",
    "ESD": "ESD",
    "3G": "3G",
    "G": "G",
    "A": "A",
    "B": "B",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "仪表板说， B班太粗心。 音频测试不合格的耳机， 是A班的两倍。 计划很简单， 重新培训B班。 可没人看过一只坏耳机。 是不是很眼熟？ 这节课， 你会学习现场， "
    "以及背后的3G。 你会学会去真实的地方， 查看真实的东西， 核对真实的事实。 我们跟着马诺杰， 他是无线耳机线的生产主管。"
)
OUTRO_SCRIPT = (
    "那么， 记住三件事。 去真实的地方， 看真实的周期， 再做决定。 拿起真实的东西， 和好的对比。 用数量、 时间和分母， 核对真实的事实。 本周的行动是这样的。 "
    "选一个反复出现的问题， 做一次三十分钟的3G巡视。 完成这节课， 干得好。 接下来， 你会学习班长， 车间里的领导力。"
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "Go and See",
        "points": [("Gemba: the real place", "现场是指真实的地方"),
                   ("Genbutsu: the real thing", "现物是指真实的东西"),
                   ("Genjitsu: the real facts", "现实是指真实的事实")],
        "example": "Manoj's rule: no decision on shift B until he'd held a failed earbud.",
        "example_cue": "马诺杰定了一条规矩",
        "script": "精益有个简单的习惯。 先去看， 再决定。 它来自三个日语词， 常叫作3G。 现场是指真实的地方， 工作发生的地方。 现物是指真实的东西， 比如坏的零件。 现实是指真实的事实。 "
                  "马诺杰定了一条规矩。 没亲手拿过坏耳机， 就不对B班下结论。 为什么这很重要？",
    },
    {
        "key": "p02", "num": 2, "title": "Why Reports Aren't Enough",
        "points": [("Dashboards show symptoms", "仪表板显示症状"),
                   ("Reports hide the context", "报告会掩盖顺序"),
                   ("Facts stop the blame", "事实能停止指责")],
        "example": "The dashboard showed shift B's failures. It didn't show why.",
        "example_cue": "马诺杰的仪表板",
        "script": "因为报告只讲了一部分。 仪表板显示症状， 不显示原因。 报告会掩盖顺序、 变通做法和背景。 一个零件、 夹具或工位， 常常能给出表格给不了的证据。 事实能停止指责， "
                  "也省下修错地方的钱。 马诺杰的仪表板， 显示B班不合格更多。 却说不出原因。 那么， 从哪里开始？",
    },
    {
        "key": "p03", "num": 3, "title": "3G in One View",
        "points": [("Where did it happen?", "现场问"),
                   ("What exactly was affected?", "现物问"),
                   ("What actually occurred?", "现实问")],
        "example": "Line 2 · audio test · left earbud · 22 of 1,100 on shift B",
        "example_cue": "对马诺杰来说",
        "script": "把每个G当成一个问题。 现场问， 在哪里发生的？ 哪条线、 哪个工位、 哪一步。 现物问， 具体影响了什么？ 哪台产品、 哪个零件、 哪个工具。 现实问， 实际发生了什么？ "
                  "时间、 数量和测量值。 对马诺杰来说， 是二号线、 音频测试、 左耳机。 B班一千一百只里， 有二十二只不合格。 那我们去那个地方看看。",
    },
    {
        "key": "p04", "num": 4, "title": "Gemba: The Real Place",
        "points": [("Have a clear question", "先带着一个明确的问题"),
                   ("Tell the area owner, wear the PPE", "告诉区域负责人你要来"),
                   ("Watch several full cycles", "观察几个完整周期"),
                   ("Compare with the standard", "把看到的和批准的标准作业对比")],
        "example": "Manoj's question: what's different at audio test on shift B?",
        "example_cue": "马诺杰的问题很短",
        "script": "先带着一个明确的问题， 和目标工序。 告诉区域负责人你要来， 遵守劳保用品和ESD规定。 观察几个完整周期， 不要干扰。 把看到的和批准的标准作业对比。 然后问中立的问题， "
                  "记下每个差距的时间和地点。 马诺杰的问题很短。 B班的音频测试有什么不同？ 在那里该怎么做？",
    },
    {
        "key": "p05", "num": 5, "title": "Gemba Manners",
        "points": [("去现场不是突击检查", "也不是找人背锅"),
                   ("Listen before suggesting", "先听"),
                   ("Never judge from one cycle", "也绝不要只看一个周期就下结论")],
        "example": "Manoj stayed through a full shift B hour, and asked: “What makes this job hard?”",
        "example_cue": "马诺杰在B班待了整整一小时",
        "script": "去现场不是突击检查， 也不是找人背锅。 先听， 再提建议。 不要打断关键工作。 也绝不要只看一个周期就下结论， 因为一个周期会误导你。 马诺杰在B班待了整整一小时。 "
                  "他只问了一个问题。 这份工作哪里最难？ 答案让他很意外。 那么， 你该拿起什么？",
    },
    {
        "key": "p06", "num": 6, "title": "Genbutsu: The Real Thing",
        "points": [("The failed unit, the part, the tool", "也就是坏的产品"),
                   ("Record model, lot, time, station", "先记下型号"),
                   ("Compare bad with good", "把坏的和好的并排放")],
        "example": "Failed left earbuds: dull, grainy solder on the speaker wire. Good ones: bright and "
                   "smooth.",
        "example_cue": "马诺杰把坏的左耳机和好的对比",
        "script": "拿起真实的东西。 也就是坏的产品、 零部件、 夹具或工具。 碰它之前， 先记下型号、 批次、 时间和工位。 检查时不要破坏证据。 把坏的和好的并排放， 在同样的光线下对比。 "
                  "马诺杰把坏的左耳机和好的对比。 坏的焊点发暗， 表面粗糙。 这可能是什么原因？",
    },
    {
        "key": "p07", "num": 7, "title": "Safety Comes First",
        "points": [("Never bypass an interlock", "绝不能为了看实物"),
                   ("Lockout before opening equipment", "先上锁挂牌"),
                   ("ESD handling for electronics", "处理电子件时")],
        "example": "Manoj asked the technician to cool and lock out the iron before checking it.",
        "example_cue": "马诺杰请技术员先让焊台冷却",
        "script": "有条规矩比好奇心更重要。 绝不能为了看实物， 绕过联锁， 或打开带电设备。 先上锁挂牌， 让有资质的人来做。 处理电子件时， 要做ESD防护， 否则调查时会制造新缺陷。 "
                  "马诺杰请技术员先让焊台冷却、 上锁， 再去检查。 安全的证据才是好证据。 那么， 事实呢？",
    },
    {
        "key": "p08", "num": 8, "title": "Genjitsu: The Real Facts",
        "points": [("Facts, not opinions", "用事实代替观点"),
                   ("用带分母的数量", "和可信的时间记录"),
                   ("A signal isn't proof", "是值得调查的信号")],
        "example": "Shift B: 22 of 1,100 (2.0%). Shift A: 9 of 1,050 (0.9%).",
        "example_cue": "B班一千一百只里有二十二只不合格",
        "script": "用事实代替观点。 测试很慢， 是观点。 测试时间中位数从四十六秒升到六十一秒， 是事实。 用带分母的数量， 和可信的时间记录。 B班一千一百只里有二十二只不合格。 "
                  "A班大约一千只里有九只。 这个差异， 是值得调查的信号。 可这能证明是B班造成的吗？",
    },
    {
        "key": "p09", "num": 9, "title": "One Connected Investigation",
        "points": [("Define and contain first", "先用数字定义问题"),
                   ("Place, thing, facts, together", "然后一起去那个地方"),
                   ("Test causes before fixing", "先验证可能的原因")],
        "example": "Manoj held suspect earbuds from shift B before anything else.",
        "example_cue": "马诺杰先扣住了",
        "script": "不能。 所以要把3G当成一个连贯的调查， 不是三个勾选框。 先用数字定义问题， 先保护客户。 然后一起去那个地方， 查实物， 收集事实。 在做永久改变之前， 先验证可能的原因。 "
                  "马诺杰先扣住了， B班所有可疑耳机。 然后回到工位。 那个地方让他看到了什么？",
    },
    {
        "key": "p10", "num": 10, "title": "What the Place Showed",
        "points": [("Same people, same method", "按同样的方法做"),
                   ("A different soldering tip", "后来马诺杰仔细看了烙铁头"),
                   ("Changed on Monday night", "它是周一晚上换的")],
        "example": "Shift B's iron had a smaller tip from the spares crib. Not the standard one.",
        "example_cue": "来自备件库",
        "script": "一开始， 看不出问题。 按同样的方法做， B班和A班一样， 一步不差。 后来马诺杰仔细看了烙铁头。 它比A班工位上的小。 它是周一晚上换的。 来自备件库， 不是标准烙铁头。 "
                  "更小的烙铁头， 会让焊点更弱吗？ 你会怎么查清楚？",
    },
    {
        "key": "p11", "num": 11, "title": "What the Facts Showed",
        "points": [("Failures by station and time", "马诺杰按工位、 时间和批次"),
                   ("Started right after the tip change", "它们从换烙铁头后的那个班开始"),
                   ("A controlled trial confirmed it", "然后， 工程部批准了一次对照试验")],
        "example": "Trial: standard tip 1 failure in 300. Smaller tip: 7 in 300.",
        "example_cue": "用标准烙铁头， 三百只里有一只不合格",
        "script": "马诺杰按工位、 时间和批次， 标出每次不合格。 它们从换烙铁头后的那个班开始， 而且只在那一个工位。 然后， 工程部批准了一次对照试验， 测试两种烙铁头。 用标准烙铁头， "
                  "三百只里有一只不合格。 用小烙铁头， 有七只。 小烙铁头给焊点的热量不够。 那么， B班真的粗心吗？",
    },
    {
        "key": "p12", "num": 12, "title": "3G Feeds Root Cause",
        "points": [("Every why backed by evidence", "每个为什么"),
                   ("Never end at “operator error”", "绝不要停在操作员失误"),
                   ("Ask what made the error possible", "是什么工序条件让失误成为可能")],
        "example": "Root cause: the spares crib stocked the wrong tip, and the standard didn't name it.",
        "example_cue": "马诺杰的最后一个为什么很清楚",
        "script": "不是。 3G给根因工具提供真实证据。 用五个为什么时， 每个为什么， 都要有你看到或测到的东西支撑。 绝不要停在操作员失误， 或多加培训。 要问， "
                  "是什么工序条件让失误成为可能。 马诺杰的最后一个为什么很清楚。 备件库放错了烙铁头， 标准也没写烙铁头型号。 那他改了什么？",
    },
    {
        "key": "p13", "num": 13, "title": "Fix and Verify",
        "points": [("Correct tip, named on the standard", "标准里写明了烙铁头型号"),
                   ("Tip check at every shift start", "班前检查加上了烙铁头检查"),
                   ("Verified over five shifts", "然后他用五个完整班次验证结果")],
        "example": "Shift B: 20 per 1,000 down to 8 per 1,000, level with shift A.",
        "example_cue": "B班的不合格从每千只二十只降到八只",
        "script": "改进很简单。 标准里写明了烙铁头型号， 备件库只放正确的那种。 班前检查加上了烙铁头检查。 然后他用五个完整班次验证结果， 而不是一个好的小时。 "
                  "B班的不合格从每千只二十只降到八只， 和A班持平。 B班也根本不需要重新培训。 怎样把它变成每天的习惯？",
    },
    {
        "key": "p14", "num": 14, "title": "The 30-Minute Gemba Walk",
        "points": [("Purpose and safety first", "先回顾安全、 差距和目的"),
                   ("Observe, then check the thing and data", "然后在工作点观察工序十分钟"),
                   ("Agree containment and an owner", "商定遏制措施")],
        "example": "Manoj's question at every stop: “What's the standard, and what's actually happening?”",
        "example_cue": "马诺杰最爱问的问题很简单",
        "script": "把它变成标准作业。 在三十分钟的巡视里， 先回顾安全、 差距和目的。 然后在工作点观察工序十分钟。 检查受影响的物品， 核对关键数据。 请团队找原因， 商定遏制措施， "
                  "指定负责人和日期。 马诺杰最爱问的问题很简单。 标准是什么， 实际在发生什么？ 你会问什么？",
    },
    {
        "key": "p15", "num": 15, "title": "Mistakes to Avoid",
        "points": [("Managing from the dashboard", "只靠仪表板管理"),
                   ("Treating one sample as the truth", "把一个样本当成真相"),
                   ("Closing after training", "培训后就关闭问题")],
        "example": "Manoj now spends his first 30 minutes of every shift at the gemba.",
        "example_cue": "马诺杰现在每个班的前三十分钟",
        "script": "注意几个常见错误。 只靠仪表板管理。 只靠访谈， 不拿零件。 把一个样本当成真相。 调查中改设置， 毁掉证据。 培训后就关闭问题， 不检查它是否停止。 "
                  "马诺杰现在每个班的前三十分钟， 都在现场。 你也能做到吗？",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Gemba", "sub": "Real place", "icon": "walk", "with": 0},
        {"label": "Genbutsu", "sub": "Real thing", "icon": "wave", "with": 1},
        {"label": "Genjitsu", "sub": "Real facts", "icon": "search", "with": 2}]},
    "p02": {"type": "versus", "items": [
        {"label": "Dashboard", "sub": "Shows symptoms", "icon": "chartUp", "with": 0},
        {"label": "The real place", "sub": "Shows causes", "icon": "walk", "tone": "good", "with": 2}]},
    "p03": {"type": "flow", "items": [
        {"label": "Where?", "sub": "Line 2, audio test", "icon": "pin", "with": 0},
        {"label": "What?", "sub": "Left earbud", "icon": "wave", "with": 1},
        {"label": "What occurred?", "sub": "22 of 1,100", "icon": "count", "with": 2}]},
    "p04": {"type": "steps", "items": [
        {"label": "Clear question", "with": 0}, {"label": "Owner, PPE, ESD", "with": 1},
        {"label": "Watch full cycles", "with": 2}, {"label": "Compare with standard", "with": 3}]},
    "p05": {"type": "versus", "items": [
        {"label": "Surprise inspection", "sub": "Hunting for blame", "icon": "cross", "tone": "bad", "with": 0},
        {"label": "Respectful visit", "sub": "“What makes this hard?”", "icon": "person", "tone": "good", "with": "example"}]},
    "p06": {"type": "versus", "items": [
        {"label": "Failed earbud", "sub": "Dull, grainy joint", "icon": "cross", "tone": "bad", "with": "example"},
        {"label": "Good earbud", "sub": "Bright, smooth joint", "icon": "check", "tone": "good", "with": "example"}]},
    "p07": {"type": "icons", "items": [
        {"label": "No bypassed interlocks", "icon": "lock", "with": 0},
        {"label": "Lockout first", "icon": "key", "with": 1},
        {"label": "ESD protection", "icon": "shield", "tone": "good", "with": 2}]},
    "p08": {"type": "bars", "label": "", "note": "Failures per 1,000 earbuds: a signal, not proof", "with": "example", "items": [
        {"label": "Shift A", "value": 9, "with": "example"},
        {"label": "Shift B", "value": 20, "tone": "bad", "with": "example"}]},
    "p09": {"type": "steps", "items": [
        {"label": "Define and contain", "with": 0},
        {"label": "Place", "with": 1}, {"label": "Thing", "with": 1}, {"label": "Facts", "with": 1},
        {"label": "Test causes", "with": 2}]},
    "p10": {"type": "versus", "items": [
        {"label": "Shift B tip", "sub": "Smaller, from the spares crib", "icon": "wrench", "tone": "bad", "with": 1},
        {"label": "Standard tip", "sub": "Shift A", "icon": "check", "tone": "good", "with": 1}]},
    "p11": {"type": "bars", "label": "", "note": "Controlled trial: failures in 300 earbuds", "with": "example", "items": [
        {"label": "Standard tip", "value": 1, "tone": "good", "with": "example"},
        {"label": "Smaller tip", "value": 7, "tone": "bad", "with": "example"}]},
    "p12": {"type": "steps", "items": [
        {"label": "Weak solder joints", "with": 0},
        {"label": "Smaller tip, too little heat", "with": 0},
        {"label": "Wrong tip in the spares crib", "with": "example"},
        {"label": "Tip type not on the standard", "with": "example"}]},
    "p13": {"type": "compare", "before": {"label": "Before", "value": 20}, "after": {"label": "After", "value": 8},
            "unit": "failures per 1,000 earbuds, shift B", "note": "Level with shift A, verified over 5 shifts", "with": "example"},
    "p14": {"type": "timeline", "items": [
        {"label": "Safety, gap, purpose", "sub": "0–5", "icon": "shield", "with": 0, "span": 5},
        {"label": "Observe", "sub": "5–15", "icon": "walk", "with": 1, "span": 10},
        {"label": "Thing and data", "sub": "15–22", "icon": "search", "with": 1, "span": 7},
        {"label": "Causes, owner", "sub": "22–30", "icon": "person", "tone": "good", "with": 2, "span": 8}]},
    "p15": {"type": "icons", "items": [
        {"label": "Dashboard only", "icon": "chartUp", "tone": "bad", "with": 0},
        {"label": "One sample", "icon": "count", "tone": "bad", "with": 1},
        {"label": "Closed after training", "icon": "clipboard", "tone": "bad", "with": 2}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "Which statement is a real fact (Genjitsu)?",
        "options": ["“Shift B is always careless.”",
                    "“The supplier caused it.”",
                    "“18 of 24 failures came from lot B.”"],
        "correct": 2,
        "explanation": "A fact has counts, a denominator and a scope you can check. The others are opinions, and "
                       "the supplier claim is still unproven.",
        "q_script": "快速检查。 下面哪句话是真正的事实？ 花几秒想想。",
        "a_script": "是最后一句。 它有数量、 分母和可核对的范围。 另外两句只是观点。",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "The dashboard shows one shift with twice the defects. The manager wants to retrain that "
                    "shift. What first?",
        "options": ["Retrain them today: the data is clear",
                    "Go to the station, hold the failed units, and check the facts",
                    "Swap the two shifts' operators"],
        "correct": 1,
        "explanation": "A difference between shifts is a signal, not proof. Go and see: the real place, the real "
                       "thing and the real facts, before you decide on any fix.",
        "q_script": "再来一题， 这次是个场景。 仪表板显示， 一个班的缺陷是另一个班的两倍。 经理想重新培训那个班。 首先该做什么？ 想一想。",
        "a_script": "去看。 去工位， 拿起坏的产品， 核对事实。 班次之间的差异是信号， 不是证据。",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
