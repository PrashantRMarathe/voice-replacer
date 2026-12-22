"""hancho in Chinese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Chinese neural female voice (zh-CN-XiaoxiaoNeural).

  bash tools/build_hindi.sh hancho_zh --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "hc_zh"
NAME = "hancho_zh"
LANG = "zh"
VOICE = "zh-CN-XiaoxiaoNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Chinese script for the voice. Longest first.
SPOKEN = {
    "Ishikawa": "石川",
    "Hancho": "班长",
    "Gemba": "现场",
    "TAKT": "节拍",
    "SOP": "SOP",
    "LED": "LED",
    "TV": "电视",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "上个月， 生产线整整一个班次， 每小时少做二十台电视。 直到第二天早上的报表， 才有人发现。 那时， 损失已成定局。 是不是很眼熟？ 这节课， 你会学习班长， "
    "也就是现场一线的领导力。 你会看到班长如何在第一个小时发现差距， 并在下班前解决。 我们跟着苏妮塔， 她是LED电视线的新班长。"
)
OUTRO_SCRIPT = (
    "所以， 记住三件事。 在现场带队， 对比标准和实际发生的情况。 让每个差距都看得见， 每小时一次， 当班就反应。 培养你的人， 让生产线不依赖你。 本周的行动是这样的。 "
    "为一个班次， 写出你自己的领导者标准作业。 完成这节课， 干得好。 下一课， 你会学习石川图。"
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What a Hancho Is",
        "points": [("Japanese for team leader", "班长在日语里指班组长"),
                   ("A leadership system, not a tool", "它不是一张要填的表格"),
                   ("Leads where the value is made", "在创造价值的地方带队")],
        "example": "Sunita: twelve operators, one LED TV line, every shift's results.",
        "example_cue": "苏妮塔在LED电视线上",
        "script": "班长在日语里指班组长， 也就是一线领导。 它不是一张要填的表格。 它是一套领导体系， 围绕一个人， 在创造价值的地方带队。 贴近操作员， 贴近流程， 贴近问题。 "
                  "苏妮塔在LED电视线上， 带领十二名操作员。 她对每个班次的结果负责。 那么， 班长怎么思考？",
    },
    {
        "key": "p02", "num": 2, "title": "The Hancho Mindset",
        "points": [("What's the standard? What's actual?", "标准是什么"),
                   ("Where's the gap, and why?", "差距在哪里"),
                   ("Act now, then stop it repeating", "现在该做什么")],
        "example": "Sunita keeps these questions on a card in her pocket.",
        "example_cue": "苏妮塔把这些问题写在小卡片上",
        "script": "班长每次都问同样的问题。 标准是什么？ 实际发生了什么？ 差距在哪里， 原因是什么？ 现在该做什么， 又要改变什么， 才能不再发生？ 注意， 这些问题里没有责怪。 只有标准、 "
                  "实际、 差距和行动。 苏妮塔把这些问题写在小卡片上， 放在口袋里。 生产线为什么需要这个角色？",
    },
    {
        "key": "p03", "num": 3, "title": "Why Lines Need a Hancho",
        "points": [("Small gaps grow when leaders are far away", "领导离流程太远"),
                   ("Faster response, clear ownership", "有了班长"),
                   ("Daily kaizen, not just projects", "改善每天都在发生")],
        "example": "Last month: a 20-TV-an-hour gap, found the next morning.",
        "example_cue": "还记得上个月",
        "script": "领导离流程太远， 小差距就会变大。 一个松动的夹具， 变成停机。 几个缺陷， 变成客户投诉。 有了班长， 反应更快， 每个班次都有明确的负责人。 标准会被遵守， 因为有人检查。 "
                  "改善每天都在发生， 不只在专项里。 还记得上个月， 第二天早上才发现的差距吗？ 班长到底负责什么？",
    },
    {
        "key": "p04", "num": 4, "title": "What a Hancho Owns",
        "points": [("Safety and quality", "安全第一"),
                   ("Delivery and cost", "交付"),
                   ("People and the process", "还有人员和流程")],
        "example": "Sunita's rule: solve it, call support, or escalate. Know which.",
        "example_cue": "苏妮塔还学到一点",
        "script": "班长负责六个方面。 安全第一， 然后是质量， 守住标准， 围堵缺陷。 交付， 就是每小时跟踪计划和实际。 成本， 就是减少报废、 返工和停机。 还有人员和流程， 靠培训、 "
                  "标准作业和开线准备。 苏妮塔还学到一点。 知道何时自己解决， 何时找支援， 何时上报。 她的一天怎么开始？",
    },
    {
        "key": "p05", "num": 5, "title": "Before the Shift Starts",
        "points": [("Pre-shift readiness check", "首先， 准备"),
                   ("A short team briefing", "然后是简短的班前会"),
                   ("Start-up and first-piece checks", "接着是开线检查")],
        "example": "Today's briefing: a model change to the 43-inch TV at 10 o'clock.",
        "example_cue": "今天的班前会有个重点",
        "script": "苏妮塔的一天， 在开线之前就开始了。 首先， 准备。 人员、 物料、 设备、 工具和文件， 都准备好了吗？ 然后是简短的班前会。 目标、 质量警示、 安全要点， "
                  "还有上个班次的经验。 接着是开线检查， 包括首件。 今天的班前会有个重点。 十点要换型， 改做四十三英寸电视。 开线以后会怎样？",
    },
    {
        "key": "p06", "num": 6, "title": "During and After the Shift",
        "points": [("Hourly plan vs actual", "每个小时"),
                   ("React to every abnormality", "她对每个异常都做出反应"),
                   ("Coach at the process", "她在工位上辅导操作员"),
                   ("A factual handover", "最后")],
        "example": "Handover note: open issues, WIP, quality status, actions and owners.",
        "example_cue": "交接内容包括未结问题",
        "script": "每个小时， 她都对比计划和实际。 产量、 一次合格率、 停机和在制品。 她对每个异常都做出反应， 并记录下来。 她在工位上辅导操作员， 而不是在会议室。 最后， "
                  "她用事实而不是记忆， 交接给下个班次。 交接内容包括未结问题、 质量状态、 行动和负责人。 她大部分时间在哪里？",
    },
    {
        "key": "p07", "num": 7, "title": "Leading at the Gemba",
        "points": [("Watch the real process and product", "她观察真实的流程和真实的产品"),
                   ("Talk with the operator", "她和干活的操作员交谈"),
                   ("Ask questions, don't just give answers", "她提问来启发思考")],
        "example": "“What should be happening? What's actually happening? What changed?”",
        "example_cue": "她最爱的三个问题很简单",
        "script": "在现场， 不在办公桌前。 她观察真实的流程和真实的产品。 她和干活的操作员交谈。 她对比实际方法和标准。 她提问来启发思考， 而不是给出每个答案。 她最爱的三个问题很简单。 "
                  "应该发生什么？ 实际发生了什么？ 什么变了？ 你会先问哪个？",
    },
    {
        "key": "p08", "num": 8, "title": "Leader Standard Work",
        "points": [("Checks by frequency", "按频次列出她的检查项"),
                   ("Sequence, cycle time, quality points", "她检查作业顺序"),
                   ("Latest SOP at every station", "每个工位都要有最新的SOP")],
        "example": "Sunita's list: start of shift, every hour, every model change, end of shift.",
        "example_cue": "她的清单在班初",
        "script": "班长也需要标准作业。 领导者标准作业， 按频次列出她的检查项。 她检查作业顺序， 对比周期时间和节拍， 还有质量要点。 她检查工具和夹具是否正确。 每个工位都要有最新的SOP， "
                  "并且被理解。 她的清单在班初、 每小时、 每次换型和班末执行。 你的清单会包括什么？",
    },
    {
        "key": "p09", "num": 9, "title": "Visual Management",
        "points": [("Plan vs actual, every hour", "每小时的计划对实际"),
                   ("Quality, downtime, open actions", "一次合格率"),
                   ("See, react, record, follow up", "每个红色数字都必须引发反应")],
        "example": "10 to 11 a.m.: plan 120 TVs, actual 98. Red.",
        "example_cue": "十一点",
        "script": "让生产线一眼就能看懂。 每小时的计划对实际。 一次合格率、 主要缺陷、 停机原因， 还有带负责人的未结行动。 但看板不是装饰。 每个红色数字都必须引发反应。 看到、 反应、 "
                  "记录、 跟进。 十一点， 苏妮塔的看板变红了。 计划， 一百二十台电视。 实际， 九十八台。 她应该先做什么？",
    },
    {
        "key": "p10", "num": 10, "title": "Abnormality Response",
        "points": [("Detect, contain, call", "发现差距"),
                   ("Correct and confirm", "纠正流程"),
                   ("Prevent and share", "然后预防")],
        "example": "Level 1: team fixes it. Level 2: call support. Level 3: escalate to management.",
        "example_cue": "响应分三级",
        "script": "按清晰的流程响应。 发现差距， 围堵它来保护客户， 并找对支援。 纠正流程， 确认产出重新合格。 然后预防， 分享经验。 响应分三级。 一级， 班组自己解决。 二级， 找质量、 "
                  "工程或维修。 三级， 涉及安全或客户风险， 立即上报。 苏妮塔的是哪一级？",
    },
    {
        "key": "p11", "num": 11, "title": "Sunita's Red Hour",
        "points": [("Output: 98 against 120 an hour", "产量降到每小时九十八台电视"),
                   ("First pass yield: 98.5% to 95.8%", "一次合格率掉了将近三个点"),
                   ("Work piling up before test", "测试工位前的在制品越堆越多")],
        "example": "It started right after the 10 o'clock model change.",
        "example_cue": "一切都从十点换型之后开始",
        "script": "她看到的是这样的。 产量降到每小时九十八台电视， 而计划是一百二十台。 一次合格率掉了将近三个点。 测试工位前的在制品越堆越多。 三个数字， 都在往坏的方向走。 "
                  "一切都从十点换型之后开始。 你会先去测试工位吗？",
    },
    {
        "key": "p12", "num": 12, "title": "Contain, Then Go and See",
        "points": [("Hold the suspect TVs", "她扣住了十点以来所有可疑的电视"),
                   ("Find the bottleneck station", "在测试前找到了瓶颈"),
                   ("Compare method with standard", "她在每个工位对比方法和标准")],
        "example": "Station 6: on the new model, the panel cable took a new path, and operators bent it by "
                   "hand.",
        "example_cue": "在六号工位",
        "script": "还不行。 首先， 她扣住了十点以来所有可疑的电视。 客户受到保护。 然后她走线， 在测试前找到了瓶颈。 她在每个工位对比方法和标准。 在六号工位， 新机型的屏线走向不同。 "
                  "夹具还按旧走向引导。 所以操作员用手弯线， 有些没插到位。 这是一级吗？",
    },
    {
        "key": "p13", "num": 13, "title": "Call, Correct, Confirm",
        "points": [("Level 2: call engineering", "找来工程"),
                   ("Correct the fixture, update the SOP", "工程为新机型调整了线缆导向"),
                   ("Confirm over several cycles", "苏妮塔用多个周期确认")],
        "example": "By 1 p.m.: 120 TVs an hour, first pass yield 98.6%.",
        "example_cue": "到一点",
        "script": "是二级。 她带着事实、 照片和不良品， 找来工程。 工程为新机型调整了线缆导向， 并更新了SOP。 苏妮塔用多个周期确认， 而不只是一台好电视。 到一点， "
                  "生产线恢复到每小时一百二十台。 一次合格率九十八点六。 谁确保每个班次都知道？",
    },
    {
        "key": "p14", "num": 14, "title": "Building People",
        "points": [("Explain, show, practice, verify", "讲解、 示范"),
                   ("Certify critical skills", "关键技能先认证"),
                   ("Cross-train for cover", "交叉培训")],
        "example": "Sunita trained two operators on the new cable routing before the night shift.",
        "example_cue": "苏妮塔在夜班开始前",
        "script": "班长培养能力， 而不是依赖。 用简单的培训节奏。 讲解、 示范、 让他们练习， 再验证。 关键技能先认证， 才能独立上岗。 交叉培训， 一个人缺勤也停不了线。 "
                  "还要辅导解决问题， 不只是教干活。 苏妮塔在夜班开始前， 培训了两名操作员新的走线方法。 没有你， 你的线能运转吗？",
    },
    {
        "key": "p15", "num": 15, "title": "Measure It, Then Start",
        "points": [("KPIs hourly, daily, weekly", "产量和停机每小时看"),
                   ("Audit to coach, not to blame", "审核是为了辅导团队"),
                   ("A 30-day plan", "这是一个三十天计划")],
        "example": "Week 1 roles · week 2 hourly board · week 3 skills · week 4 audit and review.",
        "example_cue": "这是一个三十天计划",
        "script": "既看结果， 也看纪律。 产量和停机每小时看， 质量每天看， 技能和改善每周看。 没有纪律的绿色数字， 不会持久。 审核是为了辅导团队， 不是为了抓人。 这是一个三十天计划。 "
                  "第一周， 明确角色和领导者标准作业。 第二周， 启用小时看板。 第三周， 技能和辅导。 第四周， 审核和回顾。 你从哪一周开始？",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Team leader", "sub": "班長", "icon": "person", "with": 0},
        {"label": "A system", "icon": "gear", "with": 1},
        {"label": "At the gemba", "icon": "walk", "tone": "good", "with": 2}]},
    "p02": {"type": "steps", "items": [
        {"label": "Standard?", "with": 0}, {"label": "Actual?", "with": 0},
        {"label": "Gap and cause?", "with": 1}, {"label": "Act and prevent", "with": 2}]},
    "p03": {"type": "versus", "items": [
        {"label": "Leader far away", "sub": "Gap found next morning", "icon": "clock", "tone": "bad", "with": 0},
        {"label": "Hancho on the line", "sub": "Gap found this hour", "icon": "person", "tone": "good", "with": 1}]},
    "p04": {"type": "icons", "items": [
        {"label": "Safety", "icon": "shield", "with": 0},
        {"label": "Quality", "icon": "check", "with": 0},
        {"label": "Delivery", "icon": "calendar", "with": 1},
        {"label": "Cost", "icon": "scale", "with": 1},
        {"label": "People", "icon": "person", "with": 2},
        {"label": "Process", "icon": "clipboard", "with": 2}]},
    "p05": {"type": "flow", "items": [
        {"label": "Readiness", "sub": "People, material, tools", "icon": "clipboard", "with": 0},
        {"label": "Briefing", "sub": "Target, alerts, learning", "icon": "person", "with": 1},
        {"label": "Start-up checks", "sub": "First piece", "icon": "check", "tone": "good", "with": 2}]},
    "p06": {"type": "timeline", "items": [
        {"label": "Plan vs actual", "sub": "Hourly", "icon": "clock", "with": 0},
        {"label": "React, coach", "sub": "All shift", "icon": "hand", "with": 1},
        {"label": "Handover", "sub": "End of shift", "icon": "clipboard", "tone": "good", "with": 3}]},
    "p07": {"type": "icons", "items": [
        {"label": "Watch", "icon": "search", "with": 0},
        {"label": "Talk", "icon": "person", "with": 1},
        {"label": "Ask, don't tell", "icon": "key", "tone": "good", "with": 2}]},
    "p08": {"type": "doc", "items": [
        {"label": "Start of shift: readiness", "icon": "calendar", "with": "example"},
        {"label": "Hourly: plan vs actual", "icon": "clock", "with": "example"},
        {"label": "Model change: first piece", "icon": "check", "with": "example"},
        {"label": "End of shift: handover", "icon": "clipboard", "with": "example"}]},
    "p09": {"type": "bars", "label": "", "note": "10–11 a.m.: plan vs actual", "with": "example", "items": [
        {"label": "Plan", "value": 120, "tone": "good", "with": "example"},
        {"label": "Actual", "value": 98, "tone": "bad", "with": "example"}]},
    "p10": {"type": "ladder", "top": "LEVEL 3", "bottom": "LEVEL 1", "items": [
        {"label": "Safety or customer risk: escalate now", "icon": "warning", "tone": "bad", "with": "example"},
        {"label": "Call support functions", "icon": "person", "with": "example"},
        {"label": "Team restores the standard", "icon": "hand", "tone": "good", "with": "example"}]},
    "p11": {"type": "icons", "items": [
        {"label": "98 vs 120 an hour", "icon": "chartDown", "tone": "bad", "with": 0},
        {"label": "FPY 98.5% → 95.8%", "icon": "test", "tone": "bad", "with": 1},
        {"label": "WIP before test", "icon": "stack", "tone": "bad", "with": 2}]},
    "p12": {"type": "flow", "items": [
        {"label": "Hold suspect TVs", "icon": "lock", "with": 0},
        {"label": "Find the bottleneck", "icon": "search", "with": 1},
        {"label": "Station 6: cable path changed", "icon": "wrench", "tone": "bad", "with": "example"}]},
    "p13": {"type": "compare", "before": {"label": "11 a.m.", "value": 98}, "after": {"label": "1 p.m.", "value": 120},
            "unit": "TVs an hour", "note": "First pass yield back to 98.6%", "with": "example"},
    "p14": {"type": "steps", "items": [
        {"label": "Explain", "with": 0}, {"label": "Demonstrate", "with": 0},
        {"label": "Practice", "with": 0}, {"label": "Verify", "with": 1}]},
    "p15": {"type": "timeline", "items": [
        {"label": "Roles, leader standard work", "sub": "Week 1", "icon": "clipboard", "with": 2},
        {"label": "Hourly board", "sub": "Week 2", "icon": "chartUp", "with": 2},
        {"label": "Skills, coaching", "sub": "Week 3", "icon": "person", "with": 2},
        {"label": "Audit, review", "sub": "Week 4", "icon": "check", "tone": "good", "with": 2}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "A Hancho's job is mainly to…",
        "options": ["Fill in the shift report at the end of the day",
                    "Lead at the gemba: keep the standard, react to gaps, develop people",
                    "Do the hardest station personally, every shift"],
        "correct": 1,
        "explanation": "A Hancho leads where the value is made: protecting the standard, responding to "
                       "abnormalities fast and building the team's capability. Reports and covering stations "
                       "aren't the core of the role.",
        "q_script": "快速检查。 班长的主要工作是什么？ 想几秒钟。",
        "a_script": "是第二个。 在现场带队。 守住标准， 对差距做出反应， 培养你的人。",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "The hourly board turns red and suspect units may have a safety risk. Which response "
                    "level?",
        "options": ["Level 1: the team fixes it quietly",
                    "Level 2: call maintenance when they're free",
                    "Level 3: contain and escalate to management immediately"],
        "correct": 2,
        "explanation": "Safety or customer risk is level 3: contain the units and escalate immediately. Don't "
                       "wait to see if the team can handle it.",
        "q_script": "再来一题， 这次是个场景。 小时看板变红了， 可疑产品可能有安全风险。 这是哪一级响应？ 想一想。",
        "a_script": "是三级。 围堵这些产品， 立即上报管理层。 安全风险从不等人。",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
