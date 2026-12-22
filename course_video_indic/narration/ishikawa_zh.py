"""ishikawa in Chinese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Chinese neural female voice (zh-CN-XiaoxiaoNeural).

  bash tools/build_hindi.sh ishikawa_zh --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "ik_zh"
NAME = "ishikawa_zh"
LANG = "zh"
VOICE = "zh-CN-XiaoxiaoNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Chinese script for the voice. Longest first.
SPOKEN = {
    "Kaoru Ishikawa": "石川馨",
    "Ishikawa": "石川",
    "Pareto": "帕累托",
    "Jidoka": "自働化",
    "Gemba": "现场",
    "PFMEA": "PFMEA",
    "SOP": "SOP",
    "ESD": "ESD",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "交换机线上的端口测试不良， 一周内涨了六倍。 第一次会议开了两个小时。 最后只做了一个决定。 买一台新测试仪。 是不是很眼熟？ 这节课， 你会学习石川图， 也叫鱼骨图。 "
    "你会看到如何广泛查找原因， 然后在花一卢比之前， 先证明真正的原因。 我们跟着尼基尔， 他是网络交换机线的质量工程师。"
)
OUTRO_SCRIPT = (
    "那么， 记住三件事。 鱼头放一个清晰、 可测量的结果。 用六大要素广泛查找， 不指责。 每根骨都只是猜测， 直到证据证明它。 这周的行动是这样的。 "
    "为一个反复出现的问题画鱼骨图， 选出你要先验证的三个原因。 完成这节课， 做得很好。 下一课， 你会学习自働化。"
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What a Fishbone Is",
        "points": [("One problem at the head", "鱼头放一个问题"),
                   ("Possible causes on the bones", "所有可能的原因"),
                   ("A team thinking tool", "这是团队工具")],
        "example": "Nikhil's problem: network switches failing the port-link test.",
        "example_cue": "尼基尔的问题是",
        "script": "石川图看起来像一副鱼骨。 鱼头放一个问题。 所有可能的原因， 沿着鱼骨分出去， 按大类归好。 这是团队工具， 大家能在一页上看到整个查找。 它防止你抓住第一个想法就跑。 "
                  "尼基尔的问题是， 交换机端口连接测试不合格。 这个工具是从哪里来的？",
    },
    {
        "key": "p02", "num": 2, "title": "Origins, and Its Limits",
        "points": [("Kaoru Ishikawa, quality pioneer", "它由日本质量专家石川馨推广"),
                   ("One of seven basic quality tools", "它是七大基本质量工具之一"),
                   ("Shows possible causes, proves nothing", "却不证明任何一个")],
        "example": "Buying a new tester was a guess. The fishbone would make it one guess among many.",
        "example_cue": "买新测试仪只是一个猜测",
        "script": "它由日本质量专家石川馨推广。 它是七大基本质量工具之一。 但关键在这里。 它显示可能的原因， 却不证明任何一个。 证明要靠后面的观察、 测量和试验。 买新测试仪只是一个猜测。 "
                  "鱼骨图会让它成为众多猜测之一。 那么， 这条鱼长什么样？",
    },
    {
        "key": "p03", "num": 3, "title": "Anatomy of the Fish",
        "points": [("Head: the effect", "鱼头是结果"),
                   ("Spine and major bones: cause families", "鱼脊把一切连到鱼头"),
                   ("Minor bones: specific causes", "小骨放具体的可能原因")],
        "example": "Write a cause as “suspected” until it's proven.",
        "example_cue": "尼基尔的规则很简单",
        "script": "从左往右看。 鱼头是结果， 就是你要解决的问题。 鱼脊把一切连到鱼头。 大骨是原因大类， 比如机器或方法。 小骨放具体的可能原因， 更细的骨再往深挖。 尼基尔的规则很简单。 "
                  "每个原因都只是嫌疑， 直到被证明。 鱼头写什么？",
    },
    {
        "key": "p04", "num": 4, "title": "A Sharp Effect",
        "points": [("What, where, when, how much", "说清楚什么在失效"),
                   ("A baseline and a denominator", "加上基准"),
                   ("One defect mode at a time", "一次只看一种缺陷模式")],
        "example": "“Port-link failures on switch Line 3 rose from 5 to 32 per 1,000 this week.”",
        "example_cue": "尼基尔写了一句话",
        "script": "鱼头模糊， 整条鱼就模糊。 质量不好， 对谁都没用。 说清楚什么在失效， 在哪里， 什么时候， 有多少。 加上基准， 和明确的分母。 一次只看一种缺陷模式。 尼基尔写了一句话。 "
                  "本周三号交换机线的端口连接不良， 从千分之五升到千分之三十二。 你看， 这清楚多少？",
    },
    {
        "key": "p05", "num": 5, "title": "The 6M: People, Machine, Method",
        "points": [("People: skill, workload, handover", "包括技能"),
                   ("Machine: wear, settings, maintenance", "机器包括夹具磨损"),
                   ("Method: sequence, SOP, changeover", "方法包括顺序")],
        "example": "Use the families as prompts, not rigid boxes.",
        "example_cue": "把它们当提示",
        "script": "多数团队用六个大类， 叫做六大要素。 人， 包括技能、 培训、 工作量和交接。 机器包括夹具磨损、 设定、 维护和软件。 方法包括顺序、 SOP、 换型和开机检查。 "
                  "对每个大类， 问团队一个问题。 这能解释我们的结果吗？ 把它们当提示， 不是死板的格子。 一个原因可能涉及两个大类。 另外三个要素呢？",
    },
    {
        "key": "p06", "num": 6, "title": "Material, Measurement, Environment",
        "points": [("Material: supplier, lot, handling", "材料包括供应商差异"),
                   ("Measurement: gauges, test limits, false rejects", "测量包括量具"),
                   ("Environment: ESD, humidity, dust, heat", "环境")],
        "example": "Measurement is the one teams forget. Is the tester itself telling the truth?",
        "example_cue": "测量是团队最常忘的",
        "script": "材料包括供应商差异、 错批次和搬运损坏。 测量包括量具、 测试限值、 校准和误判。 环境， 包括ESD、 湿度、 灰尘、 光线和温度。 测量是团队最常忘的。 "
                  "测试仪本身说的是真话吗？ 记住这个问题。 一个磨损的测试夹具， 能整天判好产品不合格。 动手画之前， 该收集什么？",
    },
    {
        "key": "p07", "num": 7, "title": "Collect Evidence First",
        "points": [("A Pareto of defect types", "先做缺陷类型的帕累托图"),
                   ("Split by shift, lot, station, tester", "按班次"),
                   ("Compare good units with bad", "把好产品和坏产品")],
        "example": "Failures clustered on two of the four test stations.",
        "example_cue": "尼基尔第一次拆分",
        "script": "带一些数据进会议室。 先做缺陷类型的帕累托图， 从最大的那个下手。 按班次、 批次、 工位和测试仪拆分数据。 把好产品和坏产品， 并排对比。 尼基尔第一次拆分， 结果出人意料。 "
                  "大多数不良， 只来自四个测试工位中的两个。 光凭这一点， 你会怀疑什么？",
    },
    {
        "key": "p08", "num": 8, "title": "Build It: Eight Steps",
        "points": [("Define the effect, gather the team", "定义结果"),
                   ("Draw the bones, brainstorm, no blame", "画出鱼头"),
                   ("Ask why, merge, prioritize", "问为什么会这样"),
                   ("Assign owners to test causes", "为每个原因指定负责人去验证")],
        "example": "Nikhil's team: production, quality, test, maintenance and stores.",
        "example_cue": "尼基尔的团队有生产",
        "script": "分八步来做。 定义结果， 组建跨部门团队。 画出鱼头、 鱼脊和大类。 头脑风暴找原因， 不争论， 不指责。 问为什么会这样， 往深里挖。 合并重复项， 用数据排优先级。 "
                  "为每个原因指定负责人去验证。 尼基尔的团队有生产、 质量、 测试、 维修和仓库的人。 为什么要叫仓库？",
    },
    {
        "key": "p09", "num": 9, "title": "Nikhil's Fishbone",
        "points": [("Machine: press-fit height drift", "机器这根骨上"),
                   ("Measurement: worn test cables", "测量这根骨上"),
                   ("Material, method, people, environment", "其他骨上有新的端口供应商批次")],
        "example": "Twenty-three possible causes in forty minutes.",
        "example_cue": "四十分钟里",
        "script": "因为材料问题常常从仓库开始。 看看团队发现了什么。 机器这根骨上， 有一台压接工具， 限位高度可能漂移。 测量这根骨上， 有环回测试线， 已经插拔了几千次。 "
                  "其他骨上有新的端口供应商批次、 缺少的插入检查、 临时班组和ESD记录。 四十分钟里， 他们列出了二十三个可能原因。 你先验证哪个？",
    },
    {
        "key": "p10", "num": 10, "title": "Fishbone, Then Five Whys",
        "points": [("Fishbone goes wide", "鱼骨图往宽里找"),
                   ("Five whys goes deep", "五个为什么往深里挖"),
                   ("Never stop at operator error", "永远不要停在操作失误上")],
        "example": "Why worn cables? No change limit. Why? Cables weren't in the maintenance plan.",
        "example_cue": "拿测试线来说",
        "script": "两个工具一起用。 鱼骨图往宽里找， 找出候选原因。 五个为什么往深里挖， 沿一条选定的路径。 拿测试线来说。 为什么磨损了？ 没人更换。 为什么？ 它们不在任何维护计划里。 "
                  "永远不要停在操作失误上。 要问是什么让失误有机会发生。 但一条有说服力的链条， 仍然不是证据。 怎么证明一个原因？",
    },
    {
        "key": "p11", "num": 11, "title": "Prove It: The Evidence Ladder",
        "points": [("Observe it at the gemba", "在现场观察实际状况"),
                   ("Trace and measure", "把不良追溯到批次"),
                   ("Experiment, then replicate", "做受控试验")],
        "example": "Votes don't count. A single good trial isn't proof either.",
        "example_cue": "投票不算证据",
        "script": "沿着证据阶梯往上走。 在现场观察实际状况。 把不良追溯到批次、 班次、 工位和设备。 用校准过的工具测量。 做受控试验， 一次只改一个因素。 然后重复， 证明问题真的消失了。 "
                  "投票不算证据。 单次成功的试验也不算证明。 那么， 尼基尔证明了什么？",
    },
    {
        "key": "p12", "num": 12, "title": "Two Causes, Both Real",
        "points": [("Worn cables: false failures", "新测试线立刻消除了误判"),
                   ("Press height drift: real failures", "因为压接限位漂移了"),
                   ("Causes can coexist", "两个原因")],
        "example": "Retest with new cables: 6 of 10 'failed' switches passed. The other 4 had shallow ports.",
        "example_cue": "他用全新的测试线",
        "script": "他用全新的测试线， 重测了十台不合格的交换机。 其中六台通过了。 新测试线立刻消除了误判。 另外四台是真的不良。 它们的端口插得太浅， 因为压接限位漂移了。 两个原因， "
                  "都是真的， 同时存在。 这种情况比你想的更常见。 只修一个， 问题还剩一半。 买新测试仪， 哪个也解决不了。 那么， 你会采取什么行动？",
    },
    {
        "key": "p13", "num": 13, "title": "Strong Corrective Actions",
        "points": [("Design it out before retraining", "先从设计上消除原因"),
                   ("Locks, interlocks, counters", "用锁"),
                   ("Update SOP, PFMEA, control plan", "然后一起更新SOP")],
        "example": "Cable insertion counter with a change limit. Press height check and lock at every shift "
                   "start.",
        "example_cue": "尼基尔的团队给每根测试线加了插拔计数器",
        "script": "先从设计上消除原因， 再靠提醒或再培训。 用锁、 互锁、 计数器和夹具。 然后一起更新SOP、 PFMEA、 控制计划和培训。 尼基尔的团队给每根测试线加了插拔计数器， "
                  "设定更换上限。 每个班次开始时， 检查并锁定压接高度。 你怎么知道它有效？",
    },
    {
        "key": "p14", "num": 14, "title": "Prove It Worked",
        "points": [("Set the target before you start", "在改变之前定好目标"),
                   ("A fixed window and sample size", "确定固定的时间窗口和样本量"),
                   ("32 → 4 per 1,000, held for 30 days", "不良从千分之三十二降到千分之四")],
        "example": "Zero false failures from worn cables, over 30 production days.",
        "example_cue": "没有一次误判来自磨损的测试线",
        "script": "在改变之前定好目标， 不要看到结果才定。 确定固定的时间窗口和样本量。 尼基尔选了三十个生产日。 他还用一根磨损的测试线去考验计数器， 证明它能阻止使用。 "
                  "不良从千分之三十二降到千分之四， 并保持住了。 没有一次误判来自磨损的测试线。 测试仪预算放回了抽屉。 你该避免哪些错误？",
    },
    {
        "key": "p15", "num": 15, "title": "Mistakes and Best Practices",
        "points": [("Vague effects and mixed defects", "结果模糊"),
                   ("Missing functions in the room", "漏掉维修"),
                   ("No validation after the session", "头脑风暴后就停了")],
        "example": "Keep rejected causes on the chart, with the evidence that ruled them out.",
        "example_cue": "把被排除的原因留在图上",
        "script": "注意几个常见错误。 结果模糊， 或几种缺陷混在一起。 漏掉维修、 测试或仓库。 写操作工粗心， 而不去看系统。 头脑风暴后就停了， 没有验证， 也没有负责人。 "
                  "把被排除的原因留在图上， 附上排除它们的证据。 下一个团队会感谢你。 你见过哪种错误？",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "flow", "items": [
        {"label": "Possible causes", "icon": "search", "with": 1},
        {"label": "Cause families", "icon": "stack", "with": 1},
        {"label": "The problem", "sub": "At the head", "icon": "warning", "tone": "bad", "with": 0}]},
    "p02": {"type": "versus", "items": [
        {"label": "Proof", "sub": "Not from the fishbone", "icon": "cross", "tone": "bad", "with": 2},
        {"label": "Possible causes", "sub": "What it shows", "icon": "search", "tone": "good", "with": 2}]},
    "p03": {"type": "icons", "items": [
        {"label": "Head", "sub": "The effect", "icon": "warning", "with": 0},
        {"label": "Major bones", "sub": "Cause families", "icon": "stack", "with": 1},
        {"label": "Minor bones", "sub": "Specific causes", "icon": "search", "with": 2}]},
    "p04": {"type": "versus", "items": [
        {"label": "“Quality is bad”", "sub": "Vague", "icon": "cross", "tone": "bad", "with": 0},
        {"label": "5 → 32 per 1,000", "sub": "Line 3, port-link, this week", "icon": "check", "tone": "good", "with": "example"}]},
    "p05": {"type": "icons", "items": [
        {"label": "People", "icon": "person", "with": 0},
        {"label": "Machine", "icon": "gear", "with": 1},
        {"label": "Method", "icon": "clipboard", "with": 2}]},
    "p06": {"type": "icons", "items": [
        {"label": "Material", "icon": "box", "with": 0},
        {"label": "Measurement", "icon": "scale", "tone": "bad", "with": 1},
        {"label": "Environment", "icon": "wave", "with": 2}]},
    "p07": {"type": "bars", "label": "", "note": "Port-link failures by test station", "with": "example", "items": [
        {"label": "T1", "value": 14, "tone": "bad", "with": "example"},
        {"label": "T2", "value": 3, "with": "example"},
        {"label": "T3", "value": 12, "tone": "bad", "with": "example"},
        {"label": "T4", "value": 3, "with": "example"}]},
    "p08": {"type": "steps", "items": [
        {"label": "Define, team", "with": 0}, {"label": "Draw, brainstorm", "with": 1},
        {"label": "Why? Merge, rank", "with": 2}, {"label": "Owners test", "with": 3}]},
    "p09": {"type": "icons", "items": [
        {"label": "Machine", "sub": "Press height drift", "icon": "gear", "with": 0},
        {"label": "Measurement", "sub": "Worn test cables", "icon": "scale", "with": 1},
        {"label": "Material", "sub": "New port lot", "icon": "box", "with": 2},
        {"label": "Method", "sub": "No engagement check", "icon": "clipboard", "with": 2},
        {"label": "People", "sub": "Temporary crew", "icon": "person", "with": 2},
        {"label": "Environment", "sub": "ESD records", "icon": "wave", "with": 2}],
        "then": {"type": "stat", "value": 23, "icon": "search", "label": "possible causes in 40 minutes",
                 "unit": "every one still a guess", "with": "example"}},
    "p10": {"type": "steps", "items": [
        {"label": "Cables worn", "with": "example"},
        {"label": "Never replaced", "with": "example"},
        {"label": "Not in the maintenance plan", "with": "example"}]},
    "p11": {"type": "ladder", "top": "STRONGEST", "bottom": "WEAKEST", "items": [
        {"label": "Replicate", "icon": "check", "with": 2},
        {"label": "Experiment", "icon": "test", "with": 2},
        {"label": "Trace and measure", "icon": "scale", "with": 1},
        {"label": "Observe", "icon": "search", "with": 0}]},
    "p12": {"type": "bars", "label": "", "note": "10 failed switches retested with new cables: 6 passed, 4 had shallow ports", "with": "example", "items": [
        {"label": "False fails", "value": 6, "with": "example"},
        {"label": "Real fails", "value": 4, "tone": "bad", "with": "example"}]},
    "p13": {"type": "flow", "items": [
        {"label": "Cable insertion counter", "icon": "count", "with": "example"},
        {"label": "Press height lock", "icon": "lock", "with": "example"},
        {"label": "SOP, PFMEA, control plan", "icon": "clipboard", "tone": "good", "with": 2}]},
    "p14": {"type": "compare", "before": {"label": "Before", "value": 32}, "after": {"label": "After", "value": 4},
            "unit": "port-link failures per 1,000 switches", "note": "Held for 30 production days", "with": 2},
    "p15": {"type": "icons", "items": [
        {"label": "Vague effect", "icon": "warning", "tone": "bad", "with": 0},
        {"label": "Missing functions", "icon": "person", "tone": "bad", "with": 1},
        {"label": "No validation", "icon": "cross", "tone": "bad", "with": 2},
        {"label": "Keep rejected causes", "icon": "clipboard", "tone": "good", "with": "example"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "Which is the best effect to put at the head of a fishbone?",
        "options": ["“Quality problems on the switch line”",
                    "“Port-link failures on Line 3 rose from 5 to 32 per 1,000 this week”",
                    "“The tester is bad”"],
        "correct": 1,
        "explanation": "A good head names one defect, the place, the period and the size, with a baseline. “The "
                       "tester is bad” is already a cause.",
        "q_script": "快速检查。 下面哪一个， 最适合放在鱼骨图的鱼头？ 给你几秒钟。",
        "a_script": "是第二个。 它说明了一种缺陷、 地点、 时间段和大小。 最后一个已经是原因了。",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "After brainstorming, the team votes “operator carelessness” as the top cause. What next?",
        "options": ["Retrain the operators: the team agreed",
                    "Ask what made the error possible, and test causes with evidence",
                    "Add a warning sign at the station"],
        "correct": 1,
        "explanation": "A vote isn't evidence, and carelessness isn't a controllable cause. Ask which process "
                       "condition made the error possible, then prove it.",
        "q_script": "再来一题， 这是个场景题。 头脑风暴后， 团队投票认为操作工粗心是首要原因。 接下来该怎么做？ 想一想。",
        "a_script": "问是什么让失误有机会发生， 再用证据验证每个原因。 投票不是证据， 粗心也不是你能控制的原因。",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
