"""jidoka in Chinese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Chinese neural female voice (zh-CN-XiaoxiaoNeural).

  bash tools/build_hindi.sh jidoka_zh --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "jd_zh"
NAME = "jidoka_zh"
LANG = "zh"
VOICE = "zh-CN-XiaoxiaoNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Chinese script for the voice. Longest first.
SPOKEN = {
    "Sakichi Toyoda": "丰田佐吉",
    "Poka Yoke": "防错",
    "Jidoka": "自働化",
    "Kaizen": "改善",
    "Andon": "安灯",
    "PFMEA": "PFMEA",
    "SOP": "SOP",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "点胶机整夜运行正常。 只是它的喷嘴堵了一半。 到了早上， 一百四十台病人监护仪密封太薄。 是不是很眼熟？ 这节课你会学习自働化， 即带人的智慧的自动化。 "
    "你会看到如何让过程发现问题， 自己停下， 并呼叫帮助， 赶在缺陷堆积之前。 我们跟着安佳莉， 她是病人监护仪线的工艺工程师。"
)
OUTRO_SCRIPT = (
    "要记住三件事。 首先定义正常， 让过程知道异常是什么样。 在源头发现、 停止和隔离， 绝不把缺陷传下去。 把每次停止当作一课， 解决根本原因， 让它不再重复。 "
    "本周的行动是这样。 挑一个自动过程， 写下什么情况应该让它停下。 完成这节课， 做得很好。 接下来你会学习改善。"
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Jidoka Is",
        "points": [("Detect an abnormality", "它指的是过程能自己发现异常状况"),
                   ("Stop or contain", "它会停止或隔离工作"),
                   ("Correct, then prevent", "然后由人来纠正")],
        "example": "Anjali's dispenser seals the front bezel of every patient monitor.",
        "example_cue": "安佳莉的难题是一台点胶机",
        "script": "自働化常被称为带人的智慧的自动化。 它指的是过程能自己发现异常状况。 它会停止或隔离工作， 让缺陷不再流出。 然后由人来纠正， 并防止再次发生。 安佳莉的难题是一台点胶机。 "
                  "它负责密封每台监护仪的前框。 那么加上自働化， 会有什么不同？",
    },
    {
        "key": "p02", "num": 2, "title": "Without and With Jidoka",
        "points": [("Defects travel vs caught at source", "没有自働化"),
                   ("Hesitation vs clear stop rules", "人们不敢停线"),
                   ("Inspection vs built-in quality", "质量全靠最终检验")],
        "example": "Without it: 140 thin seals, found at leak test the next morning.",
        "example_cue": "没有它的时候",
        "script": "没有自働化， 缺陷可能流过许多工位才被发现。 人们不敢停线， 因为没人说过可以停。 挑拣成了常态， 质量全靠最终检验。 有了自働化， 问题在源头附近就被抓住。 停线规则清楚， "
                  "质量内建在过程中。 没有它的时候， 安佳莉第二天早上发现了一百四十个薄密封。 这个想法从哪里开始的？",
    },
    {
        "key": "p03", "num": 3, "title": "Where It Came From",
        "points": [("Sakichi Toyoda's automatic loom", "这要追溯到丰田佐吉的自动织布机"),
                   ("It stopped when a thread broke", "织布机就会自己停下"),
                   ("One of the two pillars of TPS", "这个想法成了丰田生产方式的两大支柱之一")],
        "example": "Just-in-Time moves material well. Jidoka makes sure it doesn't move defects well.",
        "example_cue": "关键联系在这里",
        "script": "这要追溯到丰田佐吉的自动织布机。 巧妙之处不在速度。 只要断了一根线， 织布机就会自己停下， 而不是继续织出坏布。 这个想法成了丰田生产方式的两大支柱之一。 关键联系在这里。 "
                  "准时化让物料高效流动。 自働化确保你不会高效地流动缺陷。 这是不是意味着人更少？",
    },
    {
        "key": "p04", "num": 4, "title": "People Still Matter",
        "points": [("Machines watch, people think", "机器负责盯着"),
                   ("One person can run several machines", "一个人就能照看好几台机器"),
                   ("Judgment, repair, improvement", "他们的时间用于判断和维修")],
        "example": "Anjali's operator used to stare at the bead all shift. Now she runs two stations.",
        "example_cue": "安佳莉的操作员以前整个班都盯着胶条",
        "script": "不是这样。 自働化并不减少人。 机器负责盯着， 人负责思考。 因为机器需要帮助时会发出信号， 一个人就能照看好几台机器。 他们的时间用于判断和维修， 以及标准和改进。 "
                  "安佳莉的操作员以前整个班都盯着胶条。 现在她管两个工位， 还负责解决问题。 循环是怎么运转的？",
    },
    {
        "key": "p05", "num": 5, "title": "Step 1: Detect",
        "points": [("Define normal first", "你必须定义正常"),
                   ("Then sense the deviation", "然后感知过程何时偏离正常"),
                   ("Sensors, checks, tests, monitors", "传感器和视觉")],
        "example": "Normal bead: 2.0 to 2.4 mm wide, no gaps.",
        "example_cue": "对安佳莉来说",
        "script": "这个循环有四步。 四步是发现和停止， 以及纠正和预防。 发现之前先要做一件事。 你必须定义正常。 不知道好的样子， 就无法感知异常。 然后感知过程何时偏离正常。 传感器和视觉， "
                  "测试和扭矩监控， 还有操作员检查， 都能做到。 对安佳莉来说， 正常是胶条宽二到二点四毫米， 没有断缝。 下一步是什么？",
    },
    {
        "key": "p06", "num": 6, "title": "Steps 2 to 4: Stop, Correct, Prevent",
        "points": [("Stop or contain to match the risk", "停止或隔离"),
                   ("Correct: restore the standard", "纠正是指恢复批准的标准"),
                   ("Prevent: remove the root cause", "预防是指消除根本原因")],
        "example": "Correcting isn't the same as preventing. A cleaned nozzle can block again.",
        "example_cue": "记住这一点",
        "script": "停止或隔离， 方式要和风险相称。 可能是机器停机， 工位锁定， 扣住一台产品， 或者冻结一笔交易。 纠正是指恢复批准的标准， 并找出受影响的产品。 预防是指消除根本原因， "
                  "并更新标准。 记住这一点。 纠正不等于预防。 清洗过的喷嘴， 明天还会再堵。 那么这和自动化有什么区别？",
    },
    {
        "key": "p07", "num": 7, "title": "Jidoka vs Plain Automation",
        "points": [("Automation does the work", "单纯的自动化只负责干活"),
                   ("Jidoka also judges the work", "自働化加上了对工作的判断"),
                   ("Fast machines make fast defects", "快的机器")],
        "example": "Anjali's dispenser: fully automatic, but blind. It kept dispensing all night.",
        "example_cue": "安佳莉的点胶机全自动",
        "script": "单纯的自动化只负责干活。 自働化加上了对工作的判断。 普通机器一直运转， 除非出现物理卡死。 自働化机器看到定义好的异常就停下， 并呼叫人。 危险就在这里。 快的机器， "
                  "造缺陷也快。 安佳莉的点胶机全自动， 却是瞎的。 它整夜都在点出薄胶条。 该用什么原则指导你？",
    },
    {
        "key": "p08", "num": 8, "title": "Core Principles",
        "points": [("No defect forward", "不让缺陷往前流"),
                   ("No abnormality hidden", "不隐藏任何异常"),
                   ("No repeat accepted without action", "重复问题不采取行动就不接受")],
        "example": "Three questions: what's normal? How do we detect a deviation? What happens next?",
        "example_cue": "问三个问题",
        "script": "记住三条简短规则。 不让缺陷往前流。 不隐藏任何异常。 重复问题不采取行动就不接受。 把机器检测和人的判断结合起来。 重启前一定要学到点东西。 每次停止都要让过程更强一点。 "
                  "对任何过程， 问三个问题。 什么是正常？ 怎样发现偏差？ 发现之后， 具体会发生什么？ 你能为你的产线回答吗？",
    },
    {
        "key": "p09", "num": 9, "title": "Andon",
        "points": [("Green: normal", "绿色表示正常"),
                   ("Yellow: help needed", "黄色表示需要帮助"),
                   ("Red: stop, contain, escalate", "红色表示严重异常")],
        "example": "Anjali's rule: the team leader answers a yellow within two minutes.",
        "example_cue": "在安佳莉的线上",
        "script": "安灯用灯光、 声音或屏幕让问题可见。 绿色表示正常， 继续按标准工作。 黄色表示需要帮助， 班组长会马上赶来。 红色表示严重异常。 安全停下， 隔离并上报。 "
                  "然后找到最后一台确认合格的产品。 在安佳莉的线上， 班组长两分钟内回应任何黄灯。 帮助多快能到你的产线？",
    },
    {
        "key": "p10", "num": 10, "title": "An Andon Culture",
        "points": [("A call is useful information", "真正的安灯呼叫是有用的信息"),
                   ("Never punish a stop", "绝不要惩罚停线"),
                   ("Calls may rise at first", "呼叫一开始往往会增加")],
        "example": "Andon calls doubled in month one, then halved by month three.",
        "example_cue": "在安佳莉的线上",
        "script": "安灯只有在大家信任时才有用。 真正的安灯呼叫是有用的信息， 不是麻烦。 绝不要惩罚停线， 否则大家会为了保产量而隐藏问题。 还要预料到意外。 问题变得可见时， "
                  "呼叫一开始往往会增加。 在安佳莉的线上， 第一个月安灯呼叫翻了一倍。 到第三个月， 减少了一半， 因为原因正在被解决。 你的团队会呼叫吗？",
    },
    {
        "key": "p11", "num": 11, "title": "Strongest Controls First",
        "points": [("Eliminate, or prevent by design", "首先消除出错的机会"),
                   ("Detect and stop immediately", "其次检测错误"),
                   ("Warnings and inspection last", "再往后才是警告")],
        "example": "Good poka yoke: simple, close to the source, hard to bypass, easy to challenge-test.",
        "example_cue": "好的Poka",
        "script": "尽量用最强的控制手段。 首先消除出错的机会， 或通过设计来预防。 其次检测错误， 并立即停止。 再往后才是警告， 下游检验只作为额外防线。 好的Poka Yoke简单， "
                  "靠近源头， 而且难以绕过。 每个班次都容易做挑战测试。 那么安佳莉做了什么？",
    },
    {
        "key": "p12", "num": 12, "title": "Anjali's Jidoka Station",
        "points": [("A sensor measures every bead", "在点胶后立刻测量每条胶条"),
                   ("Out of limits: dispenser stops", "点胶机就停下"),
                   ("Andon, and hold to the last good unit", "安灯呼叫班组长")],
        "example": "First real stop: one monitor affected, not 140.",
        "example_cue": "它第一次真正停机是在两周后",
        "script": "她加了一个视觉传感器， 在点胶后立刻测量每条胶条。 如果宽度超出界限， 点胶机就停下， 产品被扣住。 安灯呼叫班组长。 自上一台合格品以来的所有产品都要检查。 "
                  "它第一次真正停机是在两周后。 受影响的只有一台监护仪， 而不是一百四十台。 可是喷嘴为什么会堵？",
    },
    {
        "key": "p13", "num": 13, "title": "Root Cause After the Stop",
        "points": [("Stopping reveals; analysis improves", "停止能暴露问题"),
                   ("Ask why, with evidence", "喷嘴为什么会堵"),
                   ("Fix it, then standardize", "所以她加了暂停后的自动清洗")],
        "example": "Adhesive cured in the nozzle during breaks. No purge step in the standard.",
        "example_cue": "休息时胶水在里面固化了",
        "script": "停止能暴露问题。 根本原因分析把它变成改进。 喷嘴为什么会堵？ 休息时胶水在里面固化了。 这又是为什么？ 暂停后没有清洗步骤。 那又是为什么？ 标准从没覆盖休息时间。 "
                  "所以她加了暂停后的自动清洗， 还有一个压力监控。 PFMEA和SOP也都更新了。 你会怎样衡量成功？",
    },
    {
        "key": "p14", "num": 14, "title": "Measure the Right Things",
        "points": [("First pass yield and escapes", "关注一次合格率"),
                   ("跟踪安灯响应时间", "跟踪安灯响应时间"),
                   ("Repeat abnormalities", "还要关注重复异常")],
        "example": "First pass yield: 97.5% → 99.0%. Escapes: zero in 90 days.",
        "example_cue": "安佳莉的结果很清楚",
        "script": "要衡量响应和复发， 而不只是停止次数。 关注一次合格率， 以及流出到客户的缺陷。 跟踪安灯响应时间， 从呼叫到帮助到达。 还要关注重复异常。 它们应该随时间减少。 "
                  "安佳莉的结果很清楚。 一次合格率提高了一点五个百分点， 达到百分之九十九。 九十天里， 没有一个密封流出。 是谁让这一切运转起来？",
    },
    {
        "key": "p15", "num": 15, "title": "Roles and Your Roadmap",
        "points": [("Operators detect, call and stop", "操作员负责发现和呼叫"),
                   ("Leaders respond and restore", "班组长快速响应"),
                   ("A 30-60-90 day rollout", "用九十天推广")],
        "example": "Days 0–30: define abnormal. 31–60: detect and train. 61–90: fix top repeats.",
        "example_cue": "在前三十天",
        "script": "每个人都有角色。 操作员负责发现和呼叫， 也负责停线和提供事实。 班组长快速响应， 并恢复标准。 维修让传感器和互锁保持有效， 管理层保护停线的权利。 用九十天推广。 "
                  "在前三十天， 定义异常并选一个试点。 然后建立检测并培训。 最后解决最主要的重复原因。 你会从哪里开始？",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "flow", "items": [
        {"label": "Detect", "icon": "sensor", "with": 0},
        {"label": "Stop", "icon": "lock", "with": 1},
        {"label": "Correct", "icon": "wrench", "with": 2},
        {"label": "Prevent", "icon": "shield", "tone": "good", "with": 2}]},
    "p02": {"type": "versus", "items": [
        {"label": "Without Jidoka", "sub": "Defects travel, found later", "icon": "cross", "tone": "bad", "with": 0},
        {"label": "With Jidoka", "sub": "Caught at the source", "icon": "check", "tone": "good", "with": 2}],
        "then": {"type": "stat", "value": 140, "icon": "warning", "label": "thin seals by morning",
                 "unit": "found at leak test", "with": "example"}},
    "p03": {"type": "timeline", "items": [
        {"label": "Loom stops on a broken thread", "sub": "Early 1900s", "icon": "gear", "with": 0},
        {"label": "Pillar of TPS", "sub": "TPS", "icon": "stack", "with": 2},
        {"label": "No defects moved on", "sub": "Today", "icon": "shield", "tone": "good", "with": "example"}]},
    "p04": {"type": "versus", "items": [
        {"label": "Watching one machine", "sub": "All shift", "icon": "search", "tone": "bad", "with": 0},
        {"label": "Running two stations", "sub": "And solving problems", "icon": "person", "tone": "good", "with": "example"}]},
    "p05": {"type": "icons", "items": [
        {"label": "Define normal", "icon": "clipboard", "with": 0},
        {"label": "Sense the drift", "icon": "sensor", "with": 1},
        {"label": "Tests, monitors", "icon": "test", "with": 2}],
        "then": {"type": "stat", "value": 2.0, "decimals": 1, "suffix": "–2.4 mm", "icon": "pin", "label": "normal bead width",
                 "unit": "no gaps", "with": "example"}},
    "p06": {"type": "steps", "items": [
        {"label": "Stop or contain", "with": 0},
        {"label": "Correct", "with": 1},
        {"label": "Prevent", "with": 2}]},
    "p07": {"type": "versus", "items": [
        {"label": "Plain automation", "sub": "Kept dispensing all night", "icon": "gear", "tone": "bad", "with": 0},
        {"label": "Jidoka", "sub": "Stops and calls", "icon": "sensor", "tone": "good", "with": 1}]},
    "p08": {"type": "icons", "items": [
        {"label": "No defect forward", "icon": "lock", "with": 0},
        {"label": "No abnormality hidden", "icon": "search", "with": 1},
        {"label": "No repeat without action", "icon": "key", "tone": "good", "with": 2}]},
    "p09": {"type": "icons", "items": [
        {"label": "Green: normal", "sub": "Keep to standard", "icon": "check", "tone": "good", "with": 0},
        {"label": "Yellow: help", "sub": "Leader comes fast", "icon": "person", "with": 1},
        {"label": "Red: stop", "sub": "Contain, escalate", "icon": "warning", "tone": "bad", "with": 2}]},
    "p10": {"type": "bars", "label": "", "note": "Andon calls per week", "with": 2, "items": [
        {"label": "Before", "value": 10, "with": 2},
        {"label": "Month 1", "value": 20, "with": "example"},
        {"label": "Month 3", "value": 10, "tone": "good", "with": "example"}]},
    "p11": {"type": "ladder", "top": "STRONGEST", "bottom": "WEAKEST", "items": [
        {"label": "Eliminate or prevent", "icon": "shape", "with": 0},
        {"label": "Detect and stop", "icon": "sensor", "with": 1},
        {"label": "Warn", "icon": "warning", "with": 2},
        {"label": "Inspect later", "icon": "search", "with": 2}]},
    "p12": {"type": "flow", "items": [
        {"label": "Sensor checks every bead", "icon": "sensor", "with": 0},
        {"label": "Dispenser stops", "icon": "lock", "with": 1},
        {"label": "Andon, hold to last good", "icon": "warning", "with": 2}],
        "then": {"type": "compare", "before": {"label": "Before", "value": 140}, "after": {"label": "With Jidoka", "value": 1},
                 "unit": "monitors affected per nozzle problem", "with": "example"}},
    "p13": {"type": "steps", "items": [
        {"label": "Nozzle blocked", "with": 1},
        {"label": "Adhesive cured in breaks", "with": "example"},
        {"label": "No purge step", "with": "example"},
        {"label": "Auto-purge + pressure monitor", "with": 2}]},
    "p14": {"type": "compare", "before": {"label": "Before", "value": 97.5}, "after": {"label": "After", "value": 99.0},
            "decimals": 1, "suffix": "%", "unit": "first pass yield", "note": "Zero escapes in 90 days", "with": "example"},
    "p15": {"type": "timeline", "items": [
        {"label": "Define abnormal, pilot", "sub": "Days 0–30", "icon": "clipboard", "with": 2},
        {"label": "Detect, train", "sub": "31–60", "icon": "sensor", "with": 2},
        {"label": "Fix top repeats", "sub": "61–90", "icon": "check", "tone": "good", "with": 2}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "What makes Jidoka different from ordinary automation?",
        "options": ["It runs faster",
                    "It detects a defined abnormality, stops, and calls a person",
                    "It needs no people at all"],
        "correct": 1,
        "explanation": "Automation does the work; Jidoka also judges it. It stops on a defined abnormality and "
                       "signals for human help, so defects don't multiply.",
        "q_script": "快速检查。 自働化和普通自动化有什么不同？ 花几秒想一想。",
        "a_script": "是第二个。 它能发现定义好的异常， 自己停下， 并呼叫人。 所以缺陷不会成倍增加。",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "An operator sees an abnormal seal, but the line is behind target. What should she do?",
        "options": ["Keep going and report it at the end of the shift",
                    "Call Andon and hold the unit, as the stop rules say",
                    "Fix it quietly herself and carry on"],
        "correct": 1,
        "explanation": "No defect forward, no abnormality hidden. Calling Andon and holding the unit protects "
                       "the customer, even when output is behind.",
        "q_script": "再来一题， 这次是个场景。 操作员看到一个异常密封， 但产线落后于目标。 她该怎么做？ 好好想一想。",
        "a_script": "按停线规则， 呼叫安灯并扣住产品。 不让缺陷往前流， 也不隐藏异常， 即使产量落后。",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
