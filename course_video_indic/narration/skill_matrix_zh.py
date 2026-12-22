"""skill_matrix in Chinese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Chinese neural female voice (zh-CN-XiaoxiaoNeural).

  bash tools/build_hindi.sh skill_matrix_zh --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "sk_zh"
NAME = "skill_matrix_zh"
LANG = "zh"
VOICE = "zh-CN-XiaoxiaoNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Chinese script for the voice. Longest first.
SPOKEN = {
    "Skill Training Matrix": "技能培训矩阵",
    "One Point Lesson": "单点课程",
    "Dojo": "道场",
    "TAKT": "节拍",
    "SOP": "SOP",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "周一早上， 巴拉请了病假。 他是唯一会调镜头对焦的人。 到了十点， 整个摄像头单元都停了。 是不是很眼熟？ 这节课， 你会学习技能培训矩阵。 你会看到谁真正能做哪项工作， "
    "差距在哪里， 以及如何补上。 我们跟着维克拉姆， 一位单元组长， 看他如何为团队建一张矩阵。"
)
OUTRO_SCRIPT = (
    "那么， 记住三点。 技能矩阵显示的是实际能力， 不是出勤。 每项关键工作， 每个班次， 都要统计合格替补。 还要让它保持鲜活， 每个评定背后都有证据。 这是你本周的行动。 "
    "列出三个最关键的工位， 统计每个工位的合格人数。 完成这节课， 做得很好。 接下来， 你会学习节拍时间， 也就是产线的节奏。"
)

# One story thread: Vikram's network-camera cell. Operators Asha, Bala, Chitra,
# Deepa; skills ESD, PCB assembly, lens focus, test, packing; L0-L4, L3 = qualified.
# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What a Skill Matrix Is",
        "points": [("Who can do which job, and how well", "记录谁能做哪项工作"),
                   ("The proven level for each person", "它显示每个人在每道工序上的验证等级"),
                   ("The gaps", "它也显示差距"),
                   ("Not an attendance sheet", "它不是考勤表")],
        "example": "Vikram's cell: board assembly, lens focus, test and packing — with approved backups for "
                   "each.",
        "example_cue": "维克拉姆的单元有板卡组装",
        "script": "核心思路是这样的。 技能培训矩阵是一份可视化记录， 记录谁能做哪项工作， 做得多好。 它显示每个人在每道工序上的验证等级。 它也显示差距。 它不是考勤表， 也不是课程清单。 "
                  "维克拉姆的单元有板卡组装、 镜头对焦、 测试和包装。 他的矩阵显示每项工作的认可替补。 为什么这在你的产线上这么重要？",
    },
    {
        "key": "p02", "num": 2, "title": "Why It Matters",
        "points": [("Plan staffing, cover absences, balance", "主管用它来安排人手"),
                   ("Confirm competence on critical steps", "质量部门用它确认"),
                   ("A clear path to grow", "员工也能看到清晰的成长路径")],
        "example": "Skilled at feeder setup ≠ authorized to release a program. Two different skills.",
        "example_cue": "技术员可能擅长供料器设置",
        "script": "因为它把你的人和你的结果联系起来。 主管用它来安排人手、 顶替缺勤、 平衡产线。 质量部门用它确认， 谁能胜任关键步骤。 员工也能看到清晰的成长路径。 这里有个细节。 "
                  "技术员可能擅长供料器设置， 却无权放行程序。 这是两种不同的技能。 如果唯一的专家缺勤， 哪三个工位受影响最大？",
    },
    {
        "key": "p03", "num": 3, "title": "Matrix Structure",
        "points": [("Rows: people", "人员放在行里"),
                   ("Columns: skills", "技能放在列里"),
                   ("Each cell: level + last assessed", "每个格子显示此人的等级"),
                   ("Each skill linked to its SOP", "每项技能都标明关键程度"),
                   ("Don't lump tasks into one skill", "不要把不同任务合成一项技能")],
        "example": "Production keeps it current; trainers assess; Quality validates the critical skills.",
        "example_cue": "生产部门负责更新矩阵",
        "script": "布局很简单。 人员放在行里。 技能放在列里。 每个格子显示此人的等级， 以及上次评估的时间。 每项技能都标明关键程度， 并链接到它的SOP。 生产部门负责更新矩阵。 "
                  "培训师评估， 质量部门验证关键技能。 还有一条规则。 不要把不同任务合成一项技能， 只为了让表看起来满。 那么， 各个等级是什么意思？",
    },
    {
        "key": "p04", "num": 4, "title": "Proficiency Levels L0–L4",
        "points": [("L0 not trained", "零级表示未经培训"),
                   ("L1 understands safety and sequence", "一级表示你了解安全"),
                   ("L2 works under supervision", "二级表示你能在监督下操作"),
                   ("L3 qualified to work alone", "三级表示你有资格独立工作"),
                   ("L4 trains others, troubleshoots", "四级表示你能培训他人并排除故障")],
        "example": "A level isn't a permit: machine and safety authorization are recorded separately.",
        "example_cue": "但等级不是许可证",
        "script": "使用五级评分。 零级表示未经培训。 一级表示你了解安全、 顺序和主要风险。 二级表示你能在监督下操作。 三级表示你有资格独立工作， 并达到周期时间和质量要求。 "
                  "四级表示你能培训他人并排除故障。 但等级不是许可证。 设备和安全授权要单独记录。 哪些技能优先？",
    },
    {
        "key": "p05", "num": 5, "title": "Find the Critical Skills",
        "points": [("Map every step and its SOP", "列出每个步骤"),
                   ("Flag safety, quality, customer impact", "然后标出高风险技能"),
                   ("Rate impact, difficulty, backups", "评估影响程度"),
                   ("Minimum qualified headcount per shift", "都要设定每班最少的合格人数")],
        "example": "Vikram's cell: lens focus and firmware flashing rank highest; carton handling ranks "
                   "lower.",
        "example_cue": "在维克拉姆的单元",
        "script": "从你的流程图开始。 列出每个步骤， 以及规定它的SOP。 然后标出高风险技能， 一旦出错， 会影响安全、 质量或客户。 评估影响程度、 学习难度， 以及你有几个替补。 "
                  "在维克拉姆的单元， 镜头对焦和固件烧录排名最高。 那里设置错了， 就会流到客户手里。 纸箱搬运排名较低。 每项关键技能， 都要设定每班最少的合格人数。",
    },
    {
        "key": "p06", "num": 6, "title": "Assessing Real Skill",
        "points": [("Brief theory check", "理论简单考一下"),
                   ("Watch real cycles + one abnormal situation", "观察几个真实周期"),
                   ("Record date, assessor, results", "记录日期")],
        "example": "A test operator passed the theory but kept missing failed serial scans — she stays at "
                   "level two.",
        "example_cue": "维克拉姆的一位测试操作员",
        "script": "那么， 你怎么知道一个人真的到了三级？ 要测试他实际能做什么。 理论简单考一下， 然后观察实际操作。 观察几个真实周期， 至少包括一次异常情况。 记录日期、 评估人和结果。 "
                  "维克拉姆的一位测试操作员， 轻松通过了理论。 但她总是漏掉失败的序列号扫描。 所以她暂时还在二级。 什么时候该重新评估？",
    },
    {
        "key": "p07", "num": 7, "title": "Training Needs & Gaps",
        "points": [("Reassess after absence or changes", "遇到长期缺勤"),
                   ("Need = required level − proven level", "需求就是要求等级和已验证等级之间的差距"),
                   ("Count qualified people vs positions", "把合格人数和必须填补的岗位对比"),
                   ("Find single points of failure", "仔细找出单点故障")],
        "example": "Vikram's shift needs 4 qualified firmware operators and has 2: a gap of 2.",
        "example_cue": "维克拉姆的班次需要四名合格的固件操作员",
        "script": "遇到长期缺勤、 工艺变更或反复缺陷， 要重新评估。 然后算出你的培训需求。 需求就是要求等级和已验证等级之间的差距。 把合格人数和必须填补的岗位对比。 "
                  "维克拉姆的班次需要四名合格的固件操作员。 他只有两名。 差距是两名。 仔细找出单点故障， 比如镜头对焦上的巴拉。 怎么补上差距？",
    },
    {
        "key": "p08", "num": 8, "title": "Training Methods",
        "points": [("Structured on-the-job training", "用结构化的岗位培训来培养员工"),
                   ("Independent assessor checks the result", "由独立评估人核查结果"),
                   ("Dojo: safe practice off the line", "道场是产线外的培训区"),
                   ("One Point Lessons for key points", "单点课程强化单个要点")],
        "example": "Vikram's packing Dojo uses wrong labels and missing accessories on purpose.",
        "example_cue": "维克拉姆的包装道场",
        "script": "用结构化的岗位培训来培养员工。 培训师先做准备， 按标准速度示范， 然后学员练习并得到反馈。 由独立评估人核查结果。 道场是产线外的培训区， 员工可以在那里安全练习。 "
                  "维克拉姆的包装道场， 故意放了错误标签和缺失配件。 单点课程强化单个要点。 还要记得教人如何应对问题， 而不只是正常步骤。",
    },
    {
        "key": "p09", "num": 9, "title": "The 90-Day Training Plan",
        "points": [("Days 1–30: map, define levels, assess", "前三十天"),
                   ("Days 31–60: train the critical gaps", "接下来三十天"),
                   ("Days 61–90: certify backups, scale up", "最后三十天")],
        "example": "Vikram's first priority: get a second lens focus expert qualified.",
        "example_cue": "维克拉姆的首要任务很明显",
        "script": "每个培训计划都需要负责人、 日期和明确的结果。 这里是一个九十天的版本。 前三十天， 梳理技能， 定义等级， 评估现状。 接下来三十天， 培训关键差距， 确认升到三级的人。 "
                  "最后三十天， 认证替补， 扩大规模。 维克拉姆的首要任务很明显。 再培养一名合格的镜头对焦专家。 你的会是什么？",
    },
    {
        "key": "p10", "num": 10, "title": "Matrix KPIs",
        "points": [("资格覆盖率", "看多少必需岗位有合格人员"),
                   ("技能达成率", "跟踪已验证的计划升级"),
                   ("交叉培训率", "统计能做两项以上工作的人数"),
                   ("过期的资格", "还要统计")],
        "example": "18 of 24 critical positions covered = 75%. Calculate it per shift.",
        "example_cue": "维克拉姆的二十四个关键岗位中",
        "script": "衡量真实的抗风险能力， 而不是培训时数。 资格覆盖率， 看多少必需岗位有合格人员。 技能达成率， 跟踪已验证的计划升级。 交叉培训率， 统计能做两项以上工作的人数。 还要统计， "
                  "过期的资格。 维克拉姆的二十四个关键岗位中， 有十八个已覆盖。 也就是百分之七十五。 要按班次计算， 因为一个人不能同时顶两个工位。",
    },
    {
        "key": "p11", "num": 11, "title": "Worked Example: Vikram's Cell",
        "points": [("Asha: board assembly L4", "阿莎在板卡组装上是四级"),
                   ("Chitra now joins Bala: lens focus L3", "奇特拉现在和巴拉一样"),
                   ("Chitra, Deepa: test L3+", "奇特拉和迪帕都有测试资格"),
                   ("Next priority: another focus backup", "那下一个培训重点是什么")],
        "example": "Focus + test at once: Bala on focus, Deepa on test. Chitra can't do both.",
        "example_cue": "谁能同时负责对焦和测试",
        "script": "这是九十天后维克拉姆的矩阵。 阿莎在板卡组装上是四级。 奇特拉现在和巴拉一样， 镜头对焦达到三级。 奇特拉和迪帕都有测试资格。 那么， 谁能同时负责对焦和测试？ 巴拉做对焦， "
                  "迪帕做测试。 奇特拉不能同时做两样。 如果巴拉缺勤， 奇特拉必须转去对焦。 那下一个培训重点是什么？ 再培养一名镜头对焦替补。",
    },
    {
        "key": "p12", "num": 12, "title": "Link to Quality & Safety",
        "points": [("Level + authorization + SOP training", "只有三件事都有效时"),
                   ("Each skill tied to its SOP revision", "把每项技能"),
                   ("Process change → reassess", "工艺变更时"),
                   ("Training never replaces process design", "培训永远代替不了良好的流程设计")],
        "example": "Vikram's firmware technician was L3 on the old recipe — the new one changed critical "
                   "steps, so he was reassessed.",
        "example_cue": "维克拉姆的固件技术员",
        "script": "技能矩阵是一道质量保障。 只有三件事都有效时， 才能让人独自做关键步骤。 他们的等级、 授权和SOP培训。 把每项技能， 挂钩到它的SOP版本。 工艺变更时， 要重新评估。 "
                  "维克拉姆的固件技术员， 在旧配方上是三级。 新配方改了关键步骤， 所以他被重新评估。 还要记住， 培训永远代替不了良好的流程设计。 软件能帮忙吗？",
    },
    {
        "key": "p13", "num": 13, "title": "Digital Matrix & Visual Board",
        "points": [("Unique codes for people and skills", "人员和技能都用唯一编码"),
                   ("Audit trail of every change", "每次变更都要留审计记录"),
                   ("Reminders for expiring qualifications", "为即将过期的资格设置提醒"),
                   ("No self-approval of critical skills", "决不能让人批准自己的关键技能")],
        "example": "Vikram's dashboard warns him when an authorization is about to expire.",
        "example_cue": "维克拉姆的仪表盘",
        "script": "可以， 前提是数据可信。 数字化矩阵把评估、 SOP版本和班次计划连在一起。 人员和技能都用唯一编码， 每次变更都要留审计记录。 为即将过期的资格设置提醒。 "
                  "决不能让人批准自己的关键技能。 维克拉姆的仪表盘， 会在授权快到期时提醒他。 还有一个审核问题。 任何一个三级评定， 你能拿出背后的证据吗？",
    },
    {
        "key": "p14", "num": 14, "title": "Governance & Review",
        "points": [("Daily: qualified staffing at start-up", "每天开工时"),
                   ("Weekly: gaps, cross-training, overdue", "每周要评审差距"),
                   ("Monthly: coverage, people leaving", "每月看覆盖率和人员流失风险"),
                   ("Quarterly: assessor consistency", "每季度核实评估人打分是否一致")],
        "example": "Seniority and attendance don't equal qualification.",
        "example_cue": "资历和出勤",
        "script": "用稳定的评审节奏， 让矩阵保持鲜活。 每天开工时， 确认关键工位由合格人员值守。 每周要评审差距、 交叉培训和逾期评估。 每月看覆盖率和人员流失风险。 "
                  "每季度核实评估人打分是否一致。 能力真正变化时再更新等级， 而不是按日历。 资历和出勤， 不等于资格。 准备好建你的矩阵了吗？",
    },
    {
        "key": "p15", "num": 15, "title": "Templates & Audit",
        "points": [("Matrix: skill, SOP rev, level, expiry", "矩阵记录每个人"),
                   ("Assessment form: theory, cycles, safety", "评估表记录理论"),
                   ("A training plan for each gap", "每个差距都要有培训计划"),
                   ("Audit cells against real work", "然后审核它")],
        "example": "Another supervisor should see who is qualified today, at a glance.",
        "example_cue": "另一位主管应该一眼就看出",
        "script": "你的矩阵要用受控模板。 矩阵记录每个人、 技能、 SOP版本、 等级、 评估日期和到期日。 评估表记录理论、 观察的周期、 安全核查和结果。 每个差距都要有培训计划。 "
                  "然后审核它。 挑几个格子， 对照车间里的实际工作核实证据。 另一位主管应该一眼就看出， 今天谁有资格。 它是一套活的控制系统， 不是装饰。",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Who does which job", "icon": "person"}, {"label": "Proven level", "icon": "check"},
        {"label": "The gaps", "icon": "warning", "tone": "bad"},
        {"label": "Not attendance", "icon": "cross", "tone": "bad"}]},
    "p02": {"type": "icons", "items": [
        {"label": "Staffing, absences", "icon": "calendar"},
        {"label": "Competence on critical steps", "icon": "shield"},
        {"label": "A path to grow", "icon": "chartUp", "tone": "good"}]},
    "p03": {"type": "matrix", "cols": ["Lens", "Fasten", "Test", "Pack"], "note": "Illustration: each cell is a proven level", "items": [
        {"label": "Person A", "cells": [3, 4, 2, None], "with": 0},
        {"label": "Person B", "cells": [1, 3, 3, 2], "with": 1},
        {"label": "Person C", "cells": [None, 2, 4, 3], "with": 2}]},
    "p04": {"type": "steps", "items": [
        {"label": "Not trained", "sub": "L0"}, {"label": "Understands", "sub": "L1"},
        {"label": "Supervised", "sub": "L2"}, {"label": "Works alone", "sub": "L3"},
        {"label": "Trains others", "sub": "L4"}]},
    "p05": {"type": "flow", "items": [
        {"label": "Map every step + SOP", "icon": "clipboard"},
        {"label": "Flag safety, quality, customer", "icon": "warning"},
        {"label": "Rate impact, difficulty, backups", "icon": "scale"},
        {"label": "Minimum qualified per shift", "icon": "person", "tone": "good"}],
        "then": {"type": "icons", "with": "example", "items": [
            {"label": "Lens focus", "sub": "Highest risk", "icon": "camera", "tone": "bad", "with": "example"},
            {"label": "Firmware flashing", "sub": "Highest risk", "icon": "chip", "tone": "bad", "with": "example"},
            {"label": "Carton handling", "sub": "Lower", "icon": "box", "with": "example"}]}},
    "p06": {"type": "icons", "items": [
        {"label": "Brief theory check", "icon": "clipboard", "with": 0},
        {"label": "Real cycles + one abnormal", "icon": "search", "with": 1},
        {"label": "Date, assessor, result", "icon": "calendar", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Theory: passed", "icon": "clipboard", "tone": "good", "with": "example"},
            {"label": "Real work: missed failed scans", "icon": "search", "tone": "bad", "with": "example"},
            {"label": "She stays at level 2", "icon": "person", "with": "example"}]}},
    "p07": {"type": "icons", "items": [
        {"label": "Reassess after changes", "icon": "sequence", "with": 0},
        {"label": "Need = required − proven", "icon": "count", "with": 1}],
        "then": {"type": "bars", "label": "", "note": "A gap of 2", "unit": "qualified firmware operators per shift", "with": "example", "items": [
            {"label": "Needed", "value": 4, "with": "example"},
            {"label": "Have", "value": 2, "tone": "bad", "with": "example"}]}},
    "p08": {"type": "icons", "items": [
        {"label": "On-the-job training", "icon": "person"}, {"label": "Independent assessor", "icon": "shield"},
        {"label": "Dojo", "sub": "Safe practice off the line", "icon": "tray"}, {"label": "One Point Lesson", "icon": "clipboard"}]},
    "p09": {"type": "timeline", "items": [
        {"label": "Map skills, define levels, assess", "sub": "Days 1–30", "icon": "clipboard"},
        {"label": "Train the critical gaps", "sub": "31–60", "icon": "person"},
        {"label": "Certify backups, scale up", "sub": "61–90", "icon": "check"}]},
    "p10": {"type": "icons", "items": [
        {"label": "Qualification coverage", "icon": "count"}, {"label": "Skill attainment", "icon": "chartUp"},
        {"label": "Cross-training rate", "icon": "sequence"}, {"label": "Expired qualifications", "icon": "clock", "tone": "bad"}],
        "then": {"type": "stat", "value": 75, "suffix": "%", "icon": "person", "label": "of critical positions covered",
                 "unit": "18 of 24: calculate it per shift", "with": "example"}},
    "p11": {"type": "matrix", "cols": ["Board", "Focus", "Test"], "note": "After 90 days. Focus + test at once: Bala and Deepa. Next: another focus backup.", "items": [
        {"label": "Asha", "cells": [4, None, None], "with": 0},
        {"label": "Bala", "cells": [None, 3, None], "with": 1},
        {"label": "Chitra", "cells": [None, 3, 3], "with": 1},
        {"label": "Deepa", "cells": [None, None, 3], "with": 2}]},
    "p12": {"type": "icons", "items": [
        {"label": "Level", "icon": "person", "with": 0}, {"label": "Authorization", "icon": "key", "with": 0},
        {"label": "SOP training", "icon": "clipboard", "with": 0},
        {"label": "Process change: reassess", "icon": "sequence", "with": 2}]},
    "p13": {"type": "icons", "items": [
        {"label": "Unique codes", "icon": "barcode"}, {"label": "Audit trail", "icon": "sequence"},
        {"label": "Expiry reminders", "icon": "clock"}, {"label": "No self-approval", "icon": "cross", "tone": "bad"}]},
    "p14": {"type": "timeline", "items": [
        {"label": "Qualified staffing at start-up", "sub": "Daily", "icon": "person"},
        {"label": "Gaps, cross-training, overdue", "sub": "Weekly", "icon": "calendar"},
        {"label": "Coverage, people leaving", "sub": "Monthly", "icon": "chartUp"},
        {"label": "Assessor consistency", "sub": "Quarterly", "icon": "scale"}]},
    "p15": {"type": "doc", "items": [
        {"label": "Skill matrix · Cell 2 · Rev C", "icon": "label", "with": 0},
        {"label": "Skill · SOP rev · level · expiry", "icon": "clipboard", "with": 0},
        {"label": "Assessment: theory, cycles, safety", "icon": "test", "with": 1},
        {"label": "A training plan for each gap", "icon": "calendar", "with": 2},
        {"label": "Audited against real work", "icon": "search", "with": 3}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p07",
        "question": "An operator has finished the training course but hasn't been assessed yet. Can they be "
                    "counted as L3?",
        "options": ["Yes — the course is complete", "No — L3 needs demonstrated, assessed performance",
                    "Yes, if they've worked there a long time"],
        "correct": 1,
        "explanation": "Attendance and seniority aren't competence. Level 3 means independent performance proven "
                       "by an assessment with evidence.",
        "q_script": "小测验。 一名操作员完成了培训课程， 但还没有评估。 能算作三级吗？ 想几秒钟。",
        "a_script": "不能。 三级需要经过评估和验证的表现。 上过课， 不等于有资格。",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "Only one person on the shift is qualified on lens focus, and output depends on it. What "
                    "should the cell leader do FIRST?",
        "options": ["Train everyone on every skill", "Qualify a backup for lens focus as the top priority",
                    "Ask the expert never to take leave", "Train low-risk skills first because they're quicker"],
        "correct": 1,
        "explanation": "A single-point dependency on a critical skill is the biggest risk. Prioritize qualifying "
                       "a backup there, then widen cross-training.",
        "q_script": "再来一题， 这次是个场景。 班上只有一个人有镜头对焦资格， 整个单元都靠它。 单元组长首先该做什么？ 想一想。",
        "a_script": "先让一名替补取得镜头对焦资格。 关键技能上的单点故障， 是最大的风险。 然后扩大交叉培训。",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
