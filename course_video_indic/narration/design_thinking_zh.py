"""design_thinking in Chinese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Chinese neural female voice (zh-CN-XiaoxiaoNeural).

  bash tools/build_hindi.sh design_thinking_zh --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "dt_zh"
NAME = "design_thinking_zh"
LANG = "zh"
VOICE = "zh-CN-XiaoxiaoNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Chinese script for the voice. Longest first.
SPOKEN = {
    "Elimination of Waste": "消除浪费",
    "Design Thinking": "设计思维",
    "Poka Yoke": "防错",
    "SCAMPER": "奔驰法",
    "Kaizen": "改善",
    "Gemba": "现场",
    "TAKT": "节拍",
    "A3": "A3",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "包装线总是达不到目标。 错误的标签一再漏出去。 第一个想法是买更快的打印机， 要花很多钱。 没人问过包装工。 是不是很眼熟？ 这节课， 你会学习设计思维。 "
    "你会看到如何理解做事的人， 解决对的问题， 低成本地验证想法。 我们跟着普佳， 她是一家医疗器械厂的改进工程师。"
)
OUTRO_SCRIPT = (
    "那么， 记住三件事。 从做事的人开始， 先观察再决定。 定义需求， 别把方案藏在里面。 小规模测试， 既衡量结果， 也看人们是否真的在用。 这周的行动是： "
    "观察一项痛苦工作的十个循环， 和做这项工作的三个人谈谈。 完成这节课， 做得很好。 下一课， 你会学习消除浪费。"
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Design Thinking Is",
        "points": [("Start with the people in the process", "从流程中的人开始"),
                   ("Empathize, define, ideate", "你要共情"),
                   ("Prototype and test, then repeat", "然后做一个小原型")],
        "example": "Pooja's packing station: infusion pumps, labels, and packers nobody had asked.",
        "example_cue": "普佳的挑战是输液泵包装工位",
        "script": "设计思维是一种解决问题的方法， 从流程中的人开始。 就是做事的人， 支持的人， 或接收的人。 你要共情， 去观察真实的工作。 你要定义真正的需求， 再构思多种方案。 "
                  "然后做一个小原型， 测试， 学习。 然后重复。 普佳的挑战是输液泵包装工位。 那么， 它和精益怎么配合？",
    },
    {
        "key": "p02", "num": 2, "title": "Design Thinking and Lean",
        "points": [("It doesn't replace Lean tools", "它不取代A3"),
                   ("It finds the right problem first", "它帮你先找到对的问题"),
                   ("People adopt what they help design", "人们会接受自己参与设计的东西")],
        "example": "Last year's new packing method lasted two weeks. The packers went back to the old way.",
        "example_cue": "去年",
        "script": "它不取代A3、 改善或防错。 它帮你先找到对的问题， 再选其中一个工具。 精益消除浪费。 设计思维确保改变适合真实的人和工作。 还有一个好处。 人们会接受自己参与设计的东西。 "
                  "去年， 一种新包装方法只坚持了两周。 然后包装工悄悄回到了老办法。 你觉得为什么会这样？",
    },
    {
        "key": "p03", "num": 3, "title": "Working Principles",
        "points": [("Observe without assuming", "别假设你已知道答案"),
                   ("Separate facts from opinions", "把事实和观点分开"),
                   ("Prototype small before big changes", "先小规模试"),
                   ("Measure results and acceptance", "既衡量结果")],
        "example": "Pooja's rule: “Show me” before “tell me”.",
        "example_cue": "普佳的规则很简单",
        "script": "几条原则让你保持客观。 观察时， 别假设你已知道答案。 把事实和观点分开， 也和方案分开。 把操作工和支持团队当作你的用户。 先小规模试， 再改整个流程。 既衡量结果， "
                  "也看人们是否真正接受。 普佳的规则很简单。 先给我看， 再跟我说。 这些里面， 你最常跳过哪一条？",
    },
    {
        "key": "p04", "num": 4, "title": "What It Prevents",
        "points": [("Automating a broken process", "把一个没搞懂的坏流程自动化"),
                   ("Fixing only the visible symptom", "只修看得见的症状"),
                   ("Solutions people can't follow", "硬推一个忙碌班次里没法执行的方案"),
                   ("Big spending before testing", "就大笔花钱")],
        "example": "The faster printer: a big spend, on a problem nobody had checked.",
        "example_cue": "更快的打印机就是典型例子",
        "script": "何必费这个劲？ 因为它能避免一些昂贵的错误。 把一个没搞懂的坏流程自动化。 只修看得见的症状。 硬推一个忙碌班次里没法执行的方案。 还没验证任何假设， 就大笔花钱。 "
                  "更快的打印机就是典型例子。 一大笔钱， 花在没人核实过的问题上。 那么， 你要走哪些步骤？",
    },
    {
        "key": "p05", "num": 5, "title": "Five Stages, One Loop",
        "points": [("Empathize · Define · Ideate", "共情问用户经历了什么"),
                   ("Prototype · Test", "原型问它会怎么运作"),
                   ("Desirable, feasible, viable", "好答案要可取、 可行、 划算"),
                   ("Move on with evidence, not meetings", "凭证据进入下一阶段")],
        "example": "Pooja's gate: no ideas until she had real observations and a baseline.",
        "example_cue": "普佳设了一道关卡",
        "script": "共有五个阶段， 而且可以回头。 共情问用户经历了什么。 定义问哪个问题最重要。 构思问什么能解决它。 原型问它会怎么运作。 测试问它是否创造价值。 好答案要可取、 可行、 "
                  "划算。 凭证据进入下一阶段， 而不是因为开完会。 普佳设了一道关卡。 没有观察， 就没有想法。 准备好去观察了吗？",
    },
    {
        "key": "p06", "num": 6, "title": "Empathize at the Gemba",
        "points": [("Observe across shifts", "观察几个循环"),
                   ("Interview after you observe", "再问开放式问题"),
                   ("Shadow one role end to end", "跟着一个人走完整个工作"),
                   ("Empathy map: say, think, do, feel", "共情图帮你把这些理清")],
        "example": "Pooja watched ten cycles on each shift, then spoke with five packers.",
        "example_cue": "普佳每个班次观察了十个循环",
        "script": "共情从现场开始。 观察几个循环， 正常班和忙碌班都要看。 看过工作后， 再问开放式问题。 跟着一个人走完整个工作， 看清交接。 共情图帮你把这些理清。 他们说什么， 想什么， "
                  "做什么， 感受如何？ 普佳每个班次观察了十个循环。 然后和五名包装工谈了话。 你觉得她看到了什么？",
    },
    {
        "key": "p07", "num": 7, "title": "What Pooja Saw",
        "points": [("Walking to fetch labels", "包装工每次都要走到共用料架取标签"),
                   ("Two look-alike labels side by side", "两种几乎一样的标签"),
                   ("Waiting for the printer", "打印机有时还会停")],
        "example": "“I'm not slow. I'm searching.” A packer, on the night shift.",
        "example_cue": "一位包装工说得很准",
        "script": "不是包装工慢。 包装工每次都要走到共用料架取标签。 两种几乎一样的标签， 并排放着。 打印机有时还会停， 他们只能等。 一位包装工说得很准。 我不慢。 我是在找。 "
                  "注意少了什么吗？ 没人责怪任何人。 这些是关于工作的事实， 不是关于人。 你会怎样把它们变成值得解决的问题？",
    },
    {
        "key": "p08", "num": 8, "title": "Define the Need",
        "points": [("User · need · insight", "好的陈述包括用户、 需求和洞察"),
                   ("No solution inside the statement", "它不写出方案"),
                   ("A baseline you can measure", "再加上基线")],
        "example": "Packers need the right label at hand, because look-alike labels and walking cause "
                   "errors. Now: 52 s vs 45 s TAKT, 12 errors per 1,000.",
        "example_cue": "普佳写了一句话",
        "script": "现在来定义需求。 好的陈述包括用户、 需求和洞察。 它不写出方案。 普佳写了一句话。 包装工需要把对的标签放在手边， 因为相似标签和走动会导致错误。 再加上基线。 "
                  "工位用时五十二秒， 节拍是四十五秒。 每一千台泵， 有十二台标签出错。 你能在这句话里找到打印机吗？",
    },
    {
        "key": "p09", "num": 9, "title": "Ideate: Go Wide First",
        "points": [("Brainwrite before you discuss", "脑力书写"),
                   ("Ask “How might we…?”", "问“我们可以怎样”的问题"),
                   ("SCAMPER and the waste lens", "试试奔驰法")],
        "example": "Pooja's team: 23 ideas in 30 minutes, from packers, quality and stores.",
        "example_cue": "普佳的团队三十分钟写出二十三个想法",
        "script": "选择之前， 先把思路打开。 脑力书写， 就是每人先独自写想法， 再一起讨论。 这样， 嗓门最大的人不会赢。 问“我们可以怎样”的问题， 把限制变成机会。 试试奔驰法， "
                  "或从八大浪费入手。 普佳的团队三十分钟写出二十三个想法。 包装工、 质量和仓库都参与了。 怎么只挑一个呢？",
    },
    {
        "key": "p10", "num": 10, "title": "Select With a Scorecard",
        "points": [("Weight each criterion", "给每个标准加权"),
                   ("Rate each concept, add the scores", "每个方案打一到五分"),
                   ("Safety and quality are gates", "但安全和质量不只是分数")],
        "example": "Label slots + scan check: 4.15. New printer at the station: 4.10.",
        "example_cue": "前两名很接近",
        "script": "用一张简单的评分表。 给每个标准加权， 比如质量、 用户接受度、 影响、 可行性和成本。 每个方案打一到五分。 相乘再相加。 但安全和质量不只是分数。 它们是关卡。 "
                  "有一项不过， 想法就出局。 前两名很接近。 按型号分的标签槽加扫描检查， 和工位上的新打印机。 标签槽险胜。 你会先测试什么？",
    },
    {
        "key": "p11", "num": 11, "title": "Prototype Small and Cheap",
        "points": [("Paper, cardboard or tape first", "先用纸、 纸板"),
                   ("One station before the line", "先试一个工位"),
                   ("Hours, not months", "好原型用小时来衡量")],
        "example": "Cardboard label slots, one per model, taped beside the packer.",
        "example_cue": "普佳的第一个原型是纸板做的",
        "script": "把想法做出来， 越便宜越好。 先用纸、 纸板， 或地上贴胶带。 先试一个工位， 再试整条线。 好原型用小时来衡量， 不是用月。 普佳的第一个原型是纸板做的。 "
                  "每个型号一个标签槽， 贴在包装工旁边， 扫描枪就在手边。 几乎没花钱。 但她怎么知道有没有用？",
    },
    {
        "key": "p12", "num": 12, "title": "Plan the Test",
        "points": [("A clear hypothesis", "写一个假设"),
                   ("Scope, metrics and comparison", "定好范围、 指标"),
                   ("A decision rule agreed up front", "事先约定决策规则")],
        "example": "Hypothesis: label slots + scan check bring cycle time inside TAKT and cut label errors "
                   "by at least 75%.",
        "example_cue": "普佳的假设很清楚",
        "script": "测试开始前， 先做计划。 写一个假设。 如果改这个， 我们预计会那样。 定好范围、 指标， 以及和什么对比。 事先约定决策规则。 采用、 调整， 或停止。 普佳的假设很清楚。 "
                  "标签槽加扫描检查， 会让周期时间进入节拍以内。 标签错误至少减少四分之三。 你觉得结果如何？",
    },
    {
        "key": "p13", "num": 13, "title": "The Results",
        "points": [("Cycle time: 52 s down to 44 s", "周期时间从五十二秒降到四十四秒"),
                   ("Good pumps per shift: 500 up to 610", "每班合格泵从五百台升到六百一十台"),
                   ("Label errors: 12 down to 2 per 1,000", "标签错误从每千台十二台降到两台"),
                   ("Walking: 4 m down to 1.2 m", "走动减少了一半以上")],
        "example": "18 of 20 packers used the new method: 90% adoption.",
        "example_cue": "二十名包装工里",
        "script": "试验基本成功。 周期时间从五十二秒降到四十四秒。 现在在节拍以内了。 每班合格泵从五百台升到六百一十台。 标签错误从每千台十二台降到两台。 走动减少了一半以上。 "
                  "二十名包装工里， 有十八名用了新方法。 也就是百分之九十。 那么， 普佳该明天就推广吗？",
    },
    {
        "key": "p14", "num": 14, "title": "Adapt Before You Roll Out",
        "points": [("Not 100% adoption? Find out why", "有两名包装工没按新方法做"),
                   ("Simplify the hard step, test again", "她用镜像布局简化了那一步"),
                   ("Check other factors didn't cause it", "还要确认收益不是别的因素造成的")],
        "example": "The two packers were left-handed. The slots were on the right. Mirror the layout.",
        "example_cue": "原来他们是左撇子",
        "script": "还不行。 有两名包装工没按新方法做。 她就去问原因。 原来他们是左撇子， 而标签槽在右边。 她用镜像布局简化了那一步， 再测一次。 还要确认收益不是别的因素造成的， "
                  "比如型号组合更容易， 或多了人手。 之后才标准化。 你会怎样衡量成功？",
    },
    {
        "key": "p15", "num": 15, "title": "Measure, Standardize, Start",
        "points": [("Outcome, process, adoption, balance", "衡量结果、 过程、 接受度和平衡"),
                   ("Standardize, train, review at 30/60/90", "然后标准化"),
                   ("Start tomorrow: 10 cycles, 3 people", "明天就开始")],
        "example": "Pooja's 90-day review: errors held at 2 per 1,000, adoption at 100%.",
        "example_cue": "九十天时",
        "script": "衡量结果、 过程、 接受度和平衡。 有没有别的变差， 比如安全或成本？ 然后标准化， 培训每个班次， 在三十、 六十和九十天复查。 九十天时， 普佳的错误保持在每千台两台， "
                  "每名包装工都用了新方法。 明天就开始。 观察一项痛苦工作的十个循环， 和三个人谈谈， 写下一个需求。",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "steps", "items": [
        {"label": "Empathize", "with": 1}, {"label": "Define", "with": 1},
        {"label": "Ideate", "with": 1}, {"label": "Prototype", "with": 2},
        {"label": "Test", "with": 2}]},
    "p02": {"type": "icons", "items": [
        {"label": "Lean tools stay", "icon": "wrench", "with": 0},
        {"label": "Right problem first", "icon": "search", "with": 1},
        {"label": "Owned by the users", "icon": "hand", "tone": "good", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Imposed method", "sub": "Gone in two weeks", "icon": "cross", "tone": "bad", "with": "example"},
            {"label": "Co-designed method", "sub": "People keep it", "icon": "check", "tone": "good", "with": "example"}]}},
    "p03": {"type": "icons", "items": [
        {"label": "Observe", "icon": "search", "with": 0},
        {"label": "Facts first", "icon": "clipboard", "with": 1},
        {"label": "Small trials", "icon": "shape", "with": 2},
        {"label": "Acceptance", "icon": "person", "tone": "good", "with": 3}]},
    "p04": {"type": "icons", "items": [
        {"label": "Automating a mess", "icon": "gear", "tone": "bad", "with": 0},
        {"label": "Symptom only", "icon": "warning", "tone": "bad", "with": 1},
        {"label": "Can't be followed", "icon": "cross", "tone": "bad", "with": 2},
        {"label": "Big spend, no test", "icon": "trash", "tone": "bad", "with": 3}]},
    "p05": {"type": "steps", "items": [
        {"label": "Empathize", "with": 0}, {"label": "Define", "with": 0},
        {"label": "Ideate", "with": 0}, {"label": "Prototype", "with": 1},
        {"label": "Test", "with": 1}],
        "then": {"type": "icons", "with": 2, "items": [
            {"label": "Desirable", "sub": "Users need it", "icon": "person", "with": 2},
            {"label": "Feasible", "sub": "We can do it", "icon": "wrench", "with": 2},
            {"label": "Viable", "sub": "Worth the cost", "icon": "scale", "tone": "good", "with": 2}]}},
    "p06": {"type": "icons", "items": [
        {"label": "Observe", "icon": "search", "with": 0},
        {"label": "Interview", "icon": "person", "with": 1},
        {"label": "Shadow", "icon": "walk", "with": 2},
        {"label": "Say · think · do · feel", "icon": "clipboard", "with": 3}]},
    "p07": {"type": "flow", "items": [
        {"label": "Walk to the rack", "icon": "walk", "tone": "bad", "with": 0},
        {"label": "Look-alike labels", "icon": "label", "tone": "bad", "with": 1},
        {"label": "Wait for the printer", "icon": "clock", "tone": "bad", "with": 2}]},
    "p08": {"type": "doc", "items": [
        {"label": "User: the packers", "icon": "person", "with": 0},
        {"label": "Need: the right label at hand", "icon": "label", "with": "example"},
        {"label": "Insight: look-alikes and walking", "icon": "search", "with": "example"},
        {"label": "Baseline: 52 s vs 45 s, 12 per 1,000", "icon": "chartUp", "with": 2}]},
    "p09": {"type": "icons", "items": [
        {"label": "Brainwriting", "icon": "clipboard", "with": 0},
        {"label": "How might we…?", "icon": "key", "with": 1},
        {"label": "SCAMPER, 8 wastes", "icon": "search", "with": 2}],
        "then": {"type": "stat", "value": 23, "icon": "key", "label": "ideas in 30 minutes",
                 "unit": "packers, quality and stores", "with": "example"}},
    "p10": {"type": "versus", "items": [
        {"label": "New printer", "sub": "Score 4.10 of 5", "icon": "cross", "tone": "bad", "with": "example"},
        {"label": "Label slots + scan check", "sub": "Score 4.15 of 5", "icon": "check", "tone": "good", "with": "example"}]},
    "p11": {"type": "ladder", "top": "CHEAPEST", "bottom": "BIGGEST", "items": [
        {"label": "Paper, cardboard, tape", "icon": "shape", "with": 0},
        {"label": "One-station pilot", "icon": "pin", "with": 1},
        {"label": "Line trial", "icon": "sequence", "with": 1}],
        "then": {"type": "stat", "value": 1, "suffix": " slot per model", "icon": "label", "label": "cardboard, taped by the packer",
                 "unit": "scanner within reach", "with": "example"}},
    "p12": {"type": "flow", "items": [
        {"label": "Hypothesis", "icon": "key", "with": 0},
        {"label": "Scope and metrics", "icon": "clipboard", "with": 1},
        {"label": "Adopt · adapt · stop", "icon": "scale", "tone": "good", "with": 2}]},
    "p13": {"type": "compare", "before": {"label": "Before", "value": 12}, "after": {"label": "Trial", "value": 2},
            "unit": "label errors per 1,000 pumps", "note": "Cycle 52 s → 44 s · 500 → 610 good pumps", "with": 2,
            "then": {"type": "stat", "value": 90, "suffix": "%", "icon": "person", "label": "adoption",
                     "unit": "18 of 20 packers", "with": "example"}},
    "p14": {"type": "flow", "items": [
        {"label": "Ask why", "icon": "person", "with": 0},
        {"label": "Mirror the layout", "icon": "shape", "with": 1},
        {"label": "Check the model mix", "icon": "search", "with": 2},
        {"label": "Then standardize", "icon": "check", "tone": "good", "with": 2}]},
    "p15": {"type": "timeline", "items": [
        {"label": "Standardize, train", "sub": "Day 0", "icon": "clipboard", "with": 1},
        {"label": "Review", "sub": "30 · 60", "icon": "search", "with": 1},
        {"label": "Errors held at 2", "sub": "90 days", "icon": "check", "tone": "good", "with": "example"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "Which is the best Design Thinking challenge statement?",
        "options": ["We need a faster label printer at packing",
                    "Packers need the right label at hand, because look-alike labels and walking cause errors",
                    "Packers must be more careful with labels"],
        "correct": 1,
        "explanation": "It names the user, the need and the insight, without choosing a solution or blaming "
                       "anyone. The others are a solution and a blame.",
        "q_script": "快速检查。 哪一个是最好的挑战陈述？ 想几秒钟。",
        "a_script": "是第二个。 它写出了用户、 需求和洞察。 第一个已经是方案了， 最后一个只是在责怪。",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "A pilot cuts cycle time, but only 6 of 10 operators use the new method. What next?",
        "options": ["Roll it out: the numbers improved",
                    "Ask the other four why, simplify, and test again",
                    "Make it mandatory and audit daily"],
        "correct": 1,
        "explanation": "Low adoption is evidence too. Find out what makes the method hard for those users, "
                       "improve it, and re-test before you standardize.",
        "q_script": "再来一题， 这次是个情景。 一次试点缩短了周期时间。 但十名操作工里只有六名用新方法。 团队该怎么做？ 想一想。",
        "a_script": "问另外四个人原因， 简化难的部分， 再测一次。 接受度低也是证据， 要像其他结果一样对待。",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
