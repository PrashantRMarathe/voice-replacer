"""kaizen in Chinese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Chinese neural female voice (zh-CN-XiaoxiaoNeural).

  bash tools/build_hindi.sh kaizen_zh --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "kz_zh"
NAME = "kaizen_zh"
LANG = "zh"
VOICE = "zh-CN-XiaoxiaoNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Chinese script for the voice. Longest first.
SPOKEN = {
    "Low Cost Automation": "低成本自动化",
    "Kaizen": "改善",
    "Gemba": "现场",
    "Check": "检查",
    "Plan": "计划",
    "PDCA": "PDCA",
    "SDCA": "SDCA",
    "ECRS": "ECRS",
    "TAKT": "节拍",
    "SOP": "SOP",
    "Act": "处置",
    "Do": "执行",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "苏雷什的线上， 每台显示器都要翻两次。 先翻成屏幕朝下， 再翻回朝上。 没人问为什么。 一直都是这么做的。 是不是很眼熟？ 这节课你会学习改善， 也就是持续提升。 你会看到， "
    "由做事的人提出的小而经过验证的变化， 如何积累成大成果。 我们跟着苏雷什， 他是显示器装配线的线长。"
)
OUTRO_SCRIPT = (
    "所以记住三点。 改善是每天的习惯， 不是一次性活动。 小步试验， 老实测量， 确认其他方面没有变差。 把每个成果都标准化， 让它成为下一次的起点。 这周的行动是这样的。 "
    "问一位操作员什么让他的工作变难， 再试一个小办法。 完成这节课， 你做得很棒。 接下来你会学习低成本自动化。"
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Kaizen Means",
        "points": [("Change for the better", "意思是变得更好"),
                   ("Many small, disciplined changes", "它指通过很多小变化来持续提升"),
                   ("Made by the people closest to the work", "这些变化由离工作最近的人提出")],
        "example": "Suresh's line: two flips of every monitor, every unit, every shift.",
        "example_cue": "在苏雷什的线上",
        "script": "改善是个日语词， 意思是变得更好。 在工厂里， 它指通过很多小变化来持续提升。 这些变化由离工作最近的人提出， 每天都在做。 不是一年一次的大项目。 在苏雷什的线上， "
                  "每个班次， 每台显示器都翻两次。 一周就是几千次重物搬举。 那么什么样的提升才算改善？",
    },
    {
        "key": "p02", "num": 2, "title": "What Makes It Kaizen",
        "points": [("Continuous and people-driven", "它是持续的"),
                   ("Starts at the gemba", "它从现场开始"),
                   ("Low cost first, backed by data", "它先试低成本的点子"),
                   ("Ends in a new standard", "最后形成新标准")],
        "example": "Each improved standard is the baseline for the next Kaizen.",
        "example_cue": "然后从新的基准",
        "script": "有几点让它与众不同。 它是持续的， 由人人推动， 而不只靠工程师。 它从现场开始， 从你亲眼看到的开始。 它先试低成本的点子， 再用数据检验结果。 最后形成新标准， "
                  "也就是你今天所知的最佳方法。 然后从新的基准， 再开始新一轮循环。 这需要什么样的心态？",
    },
    {
        "key": "p03", "num": 3, "title": "The Kaizen Mindset",
        "points": [("Every process can improve", "每个流程都能变好"),
                   ("Problems are for learning, not blame", "问题是学习的机会"),
                   ("Creativity before capital", "还要先用创意")],
        "example": "“We've always flipped it” is exactly the sentence Kaizen questions.",
        "example_cue": "我们一直都这么做",
        "script": "它始于一个信念。 每个流程都能变好， 好的流程也一样。 问题是学习的机会， 不是怪罪别人的理由。 先去现地看， 再做决定。 还要先用创意， 再花资金。 一条胶带标记， "
                  "往往胜过一台新机器。 我们一直都这么做， 正是改善要质疑的话。 你上次在线上听到这句话， 是什么时候？",
    },
    {
        "key": "p04", "num": 4, "title": "Types of Kaizen",
        "points": [("Daily Kaizen: minutes to days", "日常改善小而局部"),
                   ("Point Kaizen: one specific loss", "重点改善针对一项具体损失"),
                   ("Kaizen event: three to five days", "改善活动把跨部门团队召集起来"),
                   ("System Kaizen: end-to-end flow", "系统改善用几周时间")],
        "example": "The double flip: a point Kaizen, owned by Suresh's own team.",
        "example_cue": "两次翻转属于重点改善",
        "script": "改善有不同的规模。 日常改善小而局部， 比如把工具放近一点。 重点改善针对一项具体损失， 用几小时或几天。 改善活动把跨部门团队召集起来， 干三到五天。 系统改善用几周时间， "
                  "理顺跨部门的流动。 两次翻转属于重点改善， 由苏雷什自己的团队负责。 哪种规模适合你最大的痛点？",
    },
    {
        "key": "p05", "num": 5, "title": "Kaizen Runs on PDCA",
        "points": [("Plan: observe, define, find the cause", "计划就是观察"),
                   ("Do: a small, safe trial", "执行就是做一次小而安全的试验"),
                   ("Check: compare with the baseline", "检查就是把结果与基准和目标对比"),
                   ("Act: standardize, or learn and repeat", "处置就是把它标准化")],
        "example": "SDCA holds the standard. PDCA improves it.",
        "example_cue": "它的孪生兄弟",
        "script": "每个改善都遵循PDCA。 计划就是观察、 找出差距、 找到原因。 执行就是做一次小而安全的试验。 检查就是把结果与基准和目标对比。 处置就是把它标准化， 或者总结经验再试。 "
                  "它的孪生兄弟， 是守住标准的SDCA。 强的团队在两者之间切换。 没有PDCA， 点子只是未经验证的改动。 你从哪里开始？",
    },
    {
        "key": "p06", "num": 6, "title": "See It at the Gemba",
        "points": [("Watch the work as it really is", "看工作真实的样子"),
                   ("Count walking, reaching, flipping", "数一数走动和伸手"),
                   ("Ask what makes the job hard", "问操作员")],
        "example": "Flip face down to fit the stand, flip face up to test. Two lifts of a 6 kg monitor.",
        "example_cue": "苏雷什的团队马上就看到了",
        "script": "当然是在现场。 看工作真实的样子， 而不是SOP写的样子。 数一数走动和伸手， 寻找和搬举。 问操作员， 什么让工作变难。 苏雷什的团队马上就看到了。 每台显示器先朝下放， "
                  "好装支架， 再翻回朝上做测试。 一台六公斤的显示器， 每次搬两回。 你会记下什么？",
    },
    {
        "key": "p07", "num": 7, "title": "Define the Problem",
        "points": [("Symptom, then the facts", "先从症状开始"),
                   ("Measure the loss", "测量损失"),
                   ("A target with a deadline", "设一个带期限的目标")],
        "example": "Cycle 38 s vs 35 s TAKT. 2 flips per unit. 15 panel scratches per 1,000.",
        "example_cue": "苏雷什的事实很清楚",
        "script": "先从症状开始。 线上没达到每小时目标。 然后收集事实。 测量损失， 把事实和意见分开。 苏雷什的事实很清楚。 周期时间是三十八秒， 而节拍是三十五秒。 每次翻转都可能刮花屏幕， "
                  "每一千块面板有十五块被刮花。 设一个带期限的目标， 先别写解决方案。 你会定什么目标？",
    },
    {
        "key": "p08", "num": 8, "title": "Generate Ideas",
        "points": [("Ask the operators first", "先问操作员"),
                   ("Use ECRS", "用ECRS"),
                   ("Look at other lines", "也看看别的线")],
        "example": "Leela, an operator: “Why not fit the stand while the monitor's still in its tray?”",
        "example_cue": "夜班操作员莉拉",
        "script": "现在开始想点子， 越多越好。 先问操作员。 这项工作难在哪里？ 怎样能去掉一步？ 用ECRS， 就是取消与合并、 重排与简化。 也看看别的线， 还有别的行业。 夜班操作员莉拉， "
                  "想出了最好的点子。 为什么不在显示器还朝下躺在托盘里时， 就装上支架？ 为什么以前没人问过她？",
    },
    {
        "key": "p09", "num": 9, "title": "Choose the Idea",
        "points": [("Safety and quality are gates", "安全和质量是门槛"),
                   ("Score impact, ease, cost, speed", "然后按商定的权重"),
                   ("It must fix a verified cause", "点子还必须针对已验证的原因")],
        "example": "Leela's idea: high on impact, ease and cost. It won.",
        "example_cue": "莉拉的点子在影响大小",
        "script": "用一张简单的评分表来选。 安全和质量是门槛。 不过关的点子就淘汰， 分数再高也没用。 然后按商定的权重， 从影响大小、 难易程度、 成本和速度打分。 "
                  "点子还必须针对已验证的原因。 它要简单到人人都能照做。 莉拉的点子在影响大小、 难易程度和成本上得分很高。 轻松胜出。 该怎么试？",
    },
    {
        "key": "p10", "num": 10, "title": "Trial It Small",
        "points": [("A hypothesis and a scope", "写一个假设"),
                   ("Same measures as the baseline", "用测量基准的同样方法来测量"),
                   ("Watch the people, not just the numbers", "观察操作员")],
        "example": "One station, one shift: re-sequenced steps and a foam pad in the tray. Cost: almost "
                   "nothing.",
        "example_cue": "苏雷什的试验在一个工位上做了一个班次",
        "script": "先小而安全地试。 写一个假设。 如果在托盘里装支架， 两次翻转都没了。 定好范围， 一个工位， 一个班次。 用测量基准的同样方法来测量。 观察操作员， 不只看数字。 "
                  "苏雷什的试验在一个工位上做了一个班次。 用了调整后的工序， 托盘里加了泡沫垫。 几乎没花钱。 结果怎样？",
    },
    {
        "key": "p11", "num": 11, "title": "Check the Results",
        "points": [("Cycle time: 38 s down to 33 s", "周期时间降到三十三秒"),
                   ("Flips per unit: 2 down to 0", "两次翻转都没了"),
                   ("Scratches: 15 down to 3 per 1,000", "刮花从每千块十五块降到三块"),
                   ("Nothing else got worse", "其他方面没有变差")],
        "example": "Balanced rule: the target improves, and safety, quality and delivery don't suffer.",
        "example_cue": "这就是平衡原则",
        "script": "周期时间降到三十三秒， 进入了节拍以内。 两次翻转都没了。 刮花从每千块十五块降到三块。 团队还确认， 其他方面没有变差。 测试结果、 安全和下一工位都没问题。 操作员说， "
                  "到午饭时腰背就感觉轻松了。 这就是平衡原则。 提高一个数字， 却伤了另一个， 不叫改善。 但你怎么知道它能持久？",
    },
    {
        "key": "p12", "num": 12, "title": "Measure Honestly",
        "points": [("Same definitions, before and after", "前后用同样的定义"),
                   ("Count good output, not gross", "数良品产量"),
                   ("Check again at 30, 60, 90 days", "然后在第三十")],
        "example": "Day 30: still 33 s. Day 90: still 33 s, and 3 scratches per 1,000.",
        "example_cue": "苏雷什在第三十天查了",
        "script": "老实地测量。 前后用同样的定义。 数良品产量， 不数总产量。 展示实际的变化， 不只给百分比。 还要确认不是别的因素造成的， 比如更容易的机型组合。 然后在第三十、 "
                  "六十和九十天再查一次。 苏雷什在第三十天查了， 第九十天又查了。 还是三十三秒。 靠什么把它固定下来？",
    },
    {
        "key": "p13", "num": 13, "title": "Standardize the Gain",
        "points": [("Update the SOP and standard work", "更新SOP和标准作业"),
                   ("Train everyone, remove the old way", "培训每位操作员"),
                   ("Name an owner and audit it", "指定负责人")],
        "example": "The old flip instructions were removed from every station the same week.",
        "example_cue": "苏雷什就从每个工位撤掉了旧的翻转说明",
        "script": "改善不变成标准， 就不算完成。 更新SOP和标准作业。 培训每位操作员， 并确认他们理解了。 去掉旧方法， 免得有人走回老路。 指定负责人， 并定期审核。 同一周内， "
                  "苏雷什就从每个工位撤掉了旧的翻转说明。 新方法成了基准。 而下一个改善， 就从这个基准开始。 怎样让点子源源不断？",
    },
    {
        "key": "p14", "num": 14, "title": "Make It a Habit",
        "points": [("A visible idea board", "一块看得见的点子板"),
                   ("Quick replies to every idea", "每个点子一周内都要回复"),
                   ("Recognize the people", "表彰的是人")],
        "example": "Suresh's team: 40 ideas in 3 months, 27 tested, 19 standardized.",
        "example_cue": "三个月里",
        "script": "让改善成为每天的习惯。 一块看得见的点子板， 让大家看到自己的点子有分量。 每个点子一周内都要回复， 哪怕答案是不。 表彰的是人， 不只是节省的钱。 还要每周回顾点子进展。 "
                  "三个月里， 苏雷什的团队记录了四十个点子。 试了二十七个， 标准化了十九个。 你的线上会怎样？",
    },
    {
        "key": "p15", "num": 15, "title": "Start Tomorrow",
        "points": [("Pick one recurring pain", "挑一个反复出现的痛点"),
                   ("Watch ten cycles, talk to the team", "观察十个循环"),
                   ("Test the smallest safe fix", "然后试一个最小")],
        "example": "Kaizen = small improvements × disciplined repetition × ownership.",
        "example_cue": "小的提升",
        "script": "明天就这样开始。 在你的线上， 挑一个反复出现的痛点。 观察十个循环， 测量损失。 和做事的人聊聊， 定一个可衡量的目标。 然后试一个最小、 最安全的办法。 有效就把它标准化。 "
                  "小的提升， 有纪律地重复， 由负责的人来做。 普通的线就是这样变优秀的。 你会先问谁？",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Change for the better", "icon": "chartUp", "with": 0},
        {"label": "Small steps", "icon": "sequence", "with": 1},
        {"label": "By the team", "icon": "person", "tone": "good", "with": 2}],
        "then": {"type": "stat", "value": 2, "icon": "weight", "label": "flips of every monitor",
                 "unit": "every unit, every shift", "with": "example"}},
    "p02": {"type": "icons", "items": [
        {"label": "Continuous", "icon": "sequence", "with": 0},
        {"label": "Gemba-based", "icon": "walk", "with": 1},
        {"label": "Low cost, data", "icon": "scale", "with": 2},
        {"label": "New standard", "icon": "clipboard", "tone": "good", "with": 3}]},
    "p03": {"type": "versus", "items": [
        {"label": "“We've always done it”", "sub": "Accept the loss", "icon": "cross", "tone": "bad", "with": "example"},
        {"label": "“Every process can improve”", "sub": "Kaizen", "icon": "check", "tone": "good", "with": 0}]},
    "p04": {"type": "ladder", "top": "BIGGEST", "bottom": "SMALLEST", "items": [
        {"label": "System Kaizen", "sub": "Weeks", "icon": "stack", "with": 3},
        {"label": "Kaizen event", "sub": "3–5 days", "icon": "calendar", "with": 2},
        {"label": "Point Kaizen", "sub": "Hours to days", "icon": "pin", "with": 1},
        {"label": "Daily Kaizen", "sub": "Minutes", "icon": "hand", "with": 0}]},
    "p05": {"type": "flow", "items": [
        {"label": "Plan", "icon": "clipboard", "with": 0},
        {"label": "Do", "icon": "wrench", "with": 1},
        {"label": "Check", "icon": "search", "with": 2},
        {"label": "Act", "icon": "check", "tone": "good", "with": 3}]},
    "p06": {"type": "flow", "items": [
        {"label": "Face down: fit stand", "icon": "weight", "tone": "bad", "with": "example"},
        {"label": "Face up: test", "icon": "weight", "tone": "bad", "with": "example"},
        {"label": "Two 6 kg lifts", "icon": "warning", "tone": "bad", "with": "example"}]},
    "p07": {"type": "bars", "label": "TAKT", "value": 35, "suffix": " s", "with": "example", "items": [
        {"label": "Cycle time", "value": 38, "tone": "bad", "with": "example"}]},
    "p08": {"type": "icons", "items": [
        {"label": "Ask operators", "icon": "person", "with": 0},
        {"label": "ECRS", "icon": "key", "with": 1},
        {"label": "Other lines", "icon": "search", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Flip twice", "sub": "Today", "icon": "weight", "tone": "bad", "with": "example"},
            {"label": "Fit stand in the tray", "sub": "Leela's idea", "icon": "check", "tone": "good", "with": "example"}]}},
    "p09": {"type": "icons", "with": "example", "items": [
        {"label": "Robot arm", "sub": "Score 2.4", "icon": "gear", "with": "example"},
        {"label": "Lifting aid", "sub": "Score 3.6", "icon": "weight", "with": "example"},
        {"label": "Leela's idea", "sub": "Score 4.7 of 5", "icon": "check", "tone": "good", "with": "example"}]},
    "p10": {"type": "doc", "items": [
        {"label": "Hypothesis: both flips disappear", "icon": "key", "with": 0},
        {"label": "Scope: one station, one shift", "icon": "pin", "with": 0},
        {"label": "Same measures as baseline", "icon": "scale", "with": 1},
        {"label": "Foam pad + new sequence", "icon": "shape", "with": "example"}]},
    "p11": {"type": "compare", "before": {"label": "Before", "value": 15}, "after": {"label": "Trial", "value": 3},
            "unit": "panel scratches per 1,000 monitors", "note": "Cycle 38 s → 33 s · flips 2 → 0", "with": 2},
    "p12": {"type": "timeline", "items": [
        {"label": "Baseline", "sub": "Before", "icon": "clipboard", "with": 0},
        {"label": "Still 33 s", "sub": "Day 30", "icon": "check", "with": "example"},
        {"label": "Still 33 s", "sub": "Day 90", "icon": "check", "tone": "good", "with": "example"}]},
    "p13": {"type": "flow", "items": [
        {"label": "Update SOP", "icon": "clipboard", "with": 0},
        {"label": "Train, remove old way", "icon": "person", "with": 1},
        {"label": "Owner and audit", "icon": "search", "tone": "good", "with": 2}]},
    "p14": {"type": "bars", "label": "", "note": "Suresh's team, first three months", "with": "example", "items": [
        {"label": "Ideas", "value": 40, "with": "example"},
        {"label": "Tested", "value": 27, "with": "example"},
        {"label": "Standardized", "value": 19, "tone": "good", "with": "example"}]},
    "p15": {"type": "steps", "items": [
        {"label": "One recurring pain", "with": 0},
        {"label": "Ten cycles, talk to the team", "with": 1},
        {"label": "Smallest safe fix", "with": 2},
        {"label": "Standardize", "with": "example"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "Which is the best Kaizen problem statement?",
        "options": ["“We need a robot arm on the monitor line”",
                    "“Cycle time is 38 s vs a 35 s TAKT, with 2 flips per unit; reach 35 s in 4 weeks”",
                    "“Operators are too slow”"],
        "correct": 1,
        "explanation": "A good statement has the measured gap, the observed loss and a target with a deadline, "
                       "without naming a solution or blaming people.",
        "q_script": "快速测验。 下面哪一个， 是最好的改善问题描述？ 花几秒好好想一想。",
        "a_script": "是第二个。 它有测量出的差距， 观察到的损失， 和带期限的目标。 其他两个， 一个是解决方案， 一个是怪罪别人。",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "A trial cuts cycle time by 4 seconds, but operators report shoulder strain. What now?",
        "options": ["Standardize it: the target improved",
                    "Treat it as not yet successful: adapt the method and re-test",
                    "Rotate operators every hour and keep it"],
        "correct": 1,
        "explanation": "The balanced rule: a Kaizen succeeds only if safety, quality and people don't suffer. "
                       "Strain means the method needs changing before it becomes the standard.",
        "q_script": "再来一题， 这次是个情景。 一次试验让周期时间缩短了四秒。 但操作员反映肩膀劳损。 团队该怎么做？ 好好想一想。",
        "a_script": "还不算成功。 调整方法， 再试一次。 只有安全和人不为成果买单， 改善才算数。",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
