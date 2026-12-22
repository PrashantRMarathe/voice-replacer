"""elimination_of_waste in Chinese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Chinese neural female voice (zh-CN-XiaoxiaoNeural).

  bash tools/build_hindi.sh elimination_of_waste_zh --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "ew_zh"
NAME = "elimination_of_waste_zh"
LANG = "zh"
VOICE = "zh-CN-XiaoxiaoNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Chinese script for the voice. Longest first.
SPOKEN = {
    "Elimination of Waste": "消除浪费",
    "TIMWOODS": "TIMWOODS",
    "Pareto": "帕累托",
    "Gemba": "现场",
    "Muda": "浪费",
    "ECRS": "ECRS",
    "FMEA": "FMEA",
    "SOP": "SOP",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "每个月， 一千五百台条形音箱返工。 每台修理要花四十二卢比。 从来没人算过总账。 是不是很眼熟？ 这节课， 你会学习消除浪费。 你会看到如何发现客户不愿付钱的工作， "
    "去除它的原因， 并证明收益。 我们跟着迪帕克， 他是条形音箱线的生产经理。"
)
OUTRO_SCRIPT = (
    "所以， 记住三件事。 浪费是客户不愿付钱的任何东西， 但安全和质量检查绝不是。 在现场用事实去找， 而不是靠意见。 去除原因， 再证明收益并保持住。 这是你本周的行动。 "
    "在线上走三十分钟， 把三种浪费作为事实写下来。 完成这节课， 很棒。 接下来， 你会学习FMEA， 失效模式与影响分析。"
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Waste Really Is",
        "points": [("Uses resources, adds no customer value", "浪费是指任何活动"),
                   ("Not one-time cost cutting", "消除它不是一次性的降本运动"),
                   ("Remove the cause, prevent it returning", "去除它的根本原因")],
        "example": "Deepak's line: 1,500 soundbars reworked every month.",
        "example_cue": "在迪帕克的线上",
        "script": "先从定义开始。 浪费是指任何活动， 占用了时间、 空间、 材料或精力， 却没有为客户增加价值。 消除它不是一次性的降本运动。 你要找到浪费， 去除它的根本原因， 防止它再回来。 "
                  "在迪帕克的线上， 每月有一千五百台条形音箱返工。 那么， 怎么判断什么是价值， 什么是浪费？",
    },
    {
        "key": "p02", "num": 2, "title": "The Value Test",
        "points": [("Changes the product", "它改变了产品"),
                   ("The customer would pay for it", "客户愿意为这个改变付钱"),
                   ("Done right, the first time", "而且一次就做对"),
                   ("Else: necessary, or pure waste", "其余的")],
        "example": "Fitting the speaker: value. Re-fitting it after a rattle: pure waste.",
        "example_cue": "安装扬声器是价值",
        "script": "用一个简单的价值测试。 一项活动只有三点都成立， 才增加价值。 它改变了产品。 客户愿意为这个改变付钱。 而且一次就做对。 其余的， 要么是必要的， 比如法规检查， "
                  "要么是纯浪费。 安装扬声器是价值。 异响后重新安装， 就是纯浪费。 你一天中有多少工作能通过这个测试？",
    },
    {
        "key": "p03", "num": 3, "title": "Why It Matters",
        "points": [("Faster flow, shorter lead time", "工作流动更快"),
                   ("Fewer defects and less rework", "缺陷更少"),
                   ("Capacity released, no new spend", "你能释放人员"),
                   ("Ideas from the people doing the work", "员工也能用上自己的点子")],
        "example": "Deepak's target: free capacity for a new model, without adding a shift.",
        "example_cue": "迪帕克需要空间做新款条形音箱",
        "script": "为什么要做？ 因为浪费藏住了你的产能。 去掉它， 工作流动更快， 交付周期就缩短。 缺陷更少， 返工和退货就更少。 你能释放人员、 设备、 空间和资金， 无需新投资。 "
                  "员工也能用上自己的点子。 迪帕克需要空间做新款条形音箱， 又不想加班次。 你的富余产能会从哪里来？",
    },
    {
        "key": "p04", "num": 4, "title": "Three Guardrails",
        "points": [("Safety and quality checks aren't waste", "安全或质量检查"),
                   ("Don't push waste onto someone else", "不要把浪费推给别的班次"),
                   ("People are never the waste", "而且人永远不是浪费")],
        "example": "The final audio test stays. It protects the customer.",
        "example_cue": "在迪帕克的线上",
        "script": "开始削减前， 先守住三条底线。 安全或质量检查， 绝不能叫浪费， 除非风险评审批准。 不要把浪费推给别的班次、 供应商或客户。 转移不等于消除。 而且人永远不是浪费。 "
                  "没用上的技能才是。 在迪帕克的线上， 最终音频测试保留。 它保护每一位客户。 那么， 你要找哪些浪费？",
    },
    {
        "key": "p05", "num": 5, "title": "The Eight Wastes",
        "points": [("Transport, inventory, motion, waiting", "搬运、 库存"),
                   ("Overproduction, overprocessing", "然后是过量生产"),
                   ("Defects, unused skills", "最后是缺陷和未用技能")],
        "example": "Remember them as TIMWOODS.",
        "example_cue": "记作TIMWOODS",
        "script": "精益把浪费分成八类。 你会在Muda那一课再见到它们。 搬运、 库存、 动作和等待。 然后是过量生产， 和过度加工， 也就是做得比客户需要的多。 最后是缺陷和未用技能。 "
                  "记作TIMWOODS。 每一种都藏在每条线上， 包括你的线。 真正的本事不是叫出名字。 而是在自己的线上看见它们。 那么， 怎么看？",
    },
    {
        "key": "p06", "num": 6, "title": "The Waste Walk",
        "points": [("Go to the gemba during normal work", "在正常生产时去现场"),
                   ("Record facts, never blame", "记录事实"),
                   ("Where, what, how long, how often", "记下在哪里发生")],
        "example": "Fact: “Four operators waited 12 minutes for missing grilles.” Opinion: “Stores is always "
                   "late.”",
        "example_cue": "比较这两句",
        "script": "做一次浪费巡查。 在正常生产时去现场， 不是在参观时。 记录事实， 绝不责怪个人。 记下在哪里发生、 什么产品、 多久、 多频繁。 观察人、 零件和单据。 比较这两句。 "
                  "四名操作员等缺失的网罩， 等了十二分钟。 或者， 仓库总是迟到。 只有第一句告诉你该看哪里， 问题有多大。 你真正能解决的是哪一个？",
    },
    {
        "key": "p07", "num": 7, "title": "What Deepak Found",
        "points": [("Waiting for late kits", "操作员等待迟到的配套件"),
                   ("Reaching and walking for tools", "每个周期都要伸手"),
                   ("A duplicate barcode scan", "扫同一个条码两次"),
                   ("Rework: buzzing soundbars", "但最大的是返工")],
        "example": "Rework was the biggest: 1,500 buzzing soundbars a month.",
        "example_cue": "但最大的是返工",
        "script": "一小时内， 迪帕克的团队写满了一页。 操作员等待迟到的配套件。 每个周期都要伸手、 走动去拿螺丝刀。 包装在两个不同系统里， 扫同一个条码两次。 但最大的是返工。 "
                  "每月一千五百台条形音箱， 嗡声测试不合格， 送回维修台。 怎么衡量有多少时间真正有价值？",
    },
    {
        "key": "p08", "num": 8, "title": "Measure the Flow",
        "points": [("Flow efficiency = value time ÷ lead time", "流动效率"),
                   ("18 min of value in 240 min", "真正改变它的只有十八分钟"),
                   ("Only 7.5% of the time adds value", "流动效率就是百分之七点五")],
        "example": "A soundbar spends 4 hours in the plant. Only 18 minutes change it.",
        "example_cue": "一台条形音箱在迪帕克的工厂里待四个小时",
        "script": "给它一个数字。 流动效率， 等于增值时间除以总交付周期。 一台条形音箱在迪帕克的工厂里待四个小时。 真正改变它的只有十八分钟。 流动效率就是百分之七点五。 其余都是等待、 "
                  "移动、 检查或修理。 别慌。 刚开始这很正常。 但你先攻哪种浪费？",
    },
    {
        "key": "p09", "num": 9, "title": "Find the Root Cause",
        "points": [("Pareto: pick the biggest loss", "用帕累托图"),
                   ("Ask why, with evidence", "然后用证据问为什么"),
                   ("Fix the cause, not the symptom", "治本， 不治标")],
        "example": "Root cause: no fixed route for the speaker wire, so it touched the cone.",
        "example_cue": "线没有固定走向",
        "script": "用帕累托图， 先挑最大的损失。 对迪帕克来说， 就是返工。 然后用证据问为什么。 音箱为什么嗡嗡响？ 一根扬声器线碰到了纸盆。 为什么？ 线没有固定走向， "
                  "每个操作员放法都不同。 这是流程原因， 不是谁粗心。 治本， 不治标。 那么， 你会选什么对策？",
    },
    {
        "key": "p10", "num": 10, "title": "Countermeasures: ECRS",
        "points": [("Eliminate the unnecessary", "取消不需要的"),
                   ("Combine tasks or checks", "合并该放在一起的任务或检查"),
                   ("Rearrange sequence or layout", "重排顺序或布局"),
                   ("Simplify what's left", "简化剩下的")],
        "example": "A wire-routing clip, kit carts at the line, one scan instead of two.",
        "example_cue": "迪帕克的团队选了三项改变",
        "script": "想想ECRS。 取消不需要的。 合并该放在一起的任务或检查。 重排顺序或布局。 简化剩下的， 并且可视化。 迪帕克的团队选了三项改变。 一个小卡扣， 让扬声器线只能一种走法。 "
                  "配套车每小时送到线上。 包装只扫一次， 而不是两次。 每一项各对应ECRS的哪个字母？",
    },
    {
        "key": "p11", "num": 11, "title": "The Cost of Defects",
        "points": [("Internal: scrap, rework, retest", "内部失败意味着报废"),
                   ("External: returns, warranty, freight", "外部失败意味着退货"),
                   ("Every repair hides more waste", "每次维修还藏着更多浪费")],
        "example": "Rework: ₹42 per soundbar, 1,500 a month.",
        "example_cue": "迪帕克线上每次返工花四十二卢比",
        "script": "缺陷是最贵的浪费。 内部失败意味着报废、 返工、 重测和停线。 外部失败意味着退货、 保修索赔和紧急运输。 每次维修还藏着更多浪费， 比如搬运、 等待和单据。 "
                  "一台嗡嗡响的音箱要拆开、 重新走线、 重测， 再登记一次。 迪帕克线上每次返工花四十二卢比。 每月一千五百台， 加起来很快。 那么卡扣管用吗？",
    },
    {
        "key": "p12", "num": 12, "title": "The Results",
        "points": [("Rework: 1,500 down to 300 a month", "返工从每月一千五百台"),
                   ("First pass yield up to 99%", "一次合格率升到百分之九十九"),
                   ("Reaching for tools: 22 s down to 13 s", "每个周期拿工具从二十二秒")],
        "example": "Same people, same shift. Room for the new model.",
        "example_cue": "同样的人",
        "script": "管用， 经过四周试行。 返工从每月一千五百台， 降到三百台。 一次合格率升到百分之九十九。 有了配套车和手边的工具， 每个周期拿工具从二十二秒， 降到十三秒。 同样的人， "
                  "同样的班次， 现在有空间做新款了。 但它值多少钱？",
    },
    {
        "key": "p13", "num": 13, "title": "Proving the Money",
        "points": [("Savings = avoided cost − cost of the fix", "节省额"),
                   ("Separate hard savings from capacity", "硬节省要和释放的产能分开算"),
                   ("Finance confirms the numbers", "数字要由财务确认")],
        "example": "1,200 fewer reworks × ₹42 × 12 months ≈ ₹6 lakh. Minus ₹1.2 lakh for the fix: ≈ ₹4.8 "
                   "lakh net.",
        "example_cue": "每月少返工一千二百台",
        "script": "节省额， 等于避免的成本减去改善的花费。 每月少返工一千二百台， 每台四十二卢比， 算一年。 大约六十万卢比。 卡扣、 推车和系统改动， 大约花了十二万。 "
                  "所以第一年净收益约四十八万。 硬节省要和释放的产能分开算。 数字要由财务确认。 怎样让它保持下去？",
    },
    {
        "key": "p14", "num": 14, "title": "Make It Stick",
        "points": [("Update SOP, layout, training", "更新SOP"),
                   ("Daily board: target, actual, gap, action", "每日看板显示目标"),
                   ("Audit at 7, 30 and 90 days", "在第七")],
        "example": "Deepak's day-30 audit: one shift had stopped using the clip. Fixed the same day.",
        "example_cue": "第三十天",
        "script": "让新方法成为常态。 更新SOP、 布局和培训。 每日看板显示目标、 实际、 差距和行动， 并有负责人。 在第七、 第三十和第九十天审核， 因为偏离是悄无声息的。 第三十天， "
                  "有一个班次不再用卡扣了。 迪帕克的团队发现了， 当天就纠正了。 你的审核能抓到吗？",
    },
    {
        "key": "p15", "num": 15, "title": "Your 30-Day Plan",
        "points": [("Days 1–7: pick a product, walk, map", "第一周"),
                   ("Days 8–18: Pareto, root cause, pilot", "接下来十一天"),
                   ("Days 19–30: measure, standardize, audit", "最后十二天")],
        "example": "Then share it: other lines copy what worked, after checking it fits.",
        "example_cue": "然后分享",
        "script": "这是一个现在就能开始的三十天计划。 第一周， 选一个产品族， 走现场， 画出流程。 接下来十一天， 用帕累托图， 找根本原因， 做个小试点。 最后十二天， 衡量结果， "
                  "更新标准， 并审核。 然后分享， 让其他线复制有效的做法。 你会先走哪个产品？",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "No customer value", "icon": "trash", "tone": "bad", "with": 0},
        {"label": "Not one-off cuts", "icon": "calendar", "with": 1},
        {"label": "Remove the cause", "icon": "key", "tone": "good", "with": 2}],
        "then": {"type": "stat", "value": 1500, "icon": "wave", "label": "soundbars reworked every month",
                 "unit": "Deepak's line", "with": "example"}},
    "p02": {"type": "steps", "items": [
        {"label": "Changes the product", "with": 0},
        {"label": "Customer would pay", "with": 1},
        {"label": "Right first time", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Re-fit after a rattle", "sub": "Pure waste", "icon": "wrench", "tone": "bad", "with": "example"},
            {"label": "Fit the speaker", "sub": "Value", "icon": "wave", "tone": "good", "with": "example"}]}},
    "p03": {"type": "icons", "items": [
        {"label": "Faster flow", "icon": "chartDown", "with": 0},
        {"label": "Fewer defects", "icon": "check", "with": 1},
        {"label": "Capacity freed", "icon": "box", "with": 2},
        {"label": "People's ideas", "icon": "person", "tone": "good", "with": 3}]},
    "p04": {"type": "icons", "items": [
        {"label": "Keep safety & quality checks", "icon": "shield", "tone": "good", "with": 0},
        {"label": "Don't shift waste", "icon": "sequence", "with": 1},
        {"label": "People aren't waste", "icon": "person", "with": 2}]},
    "p05": {"type": "icons", "items": [
        {"label": "Transport", "icon": "sequence", "with": 0},
        {"label": "Inventory", "icon": "stack", "with": 0},
        {"label": "Motion", "icon": "walk", "with": 0},
        {"label": "Waiting", "icon": "clock", "with": 0},
        {"label": "Overproduction", "icon": "box", "with": 1},
        {"label": "Overprocessing", "icon": "gear", "with": 1},
        {"label": "Defects", "icon": "cross", "with": 2},
        {"label": "Unused skills", "icon": "person", "with": 2}]},
    "p06": {"type": "flow", "items": [
        {"label": "Normal production", "icon": "walk", "with": 0},
        {"label": "Facts, no blame", "icon": "clipboard", "with": 1},
        {"label": "Where · how long · how often", "icon": "clock", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "“Stores is always late”", "sub": "Opinion", "icon": "cross", "tone": "bad", "with": "example"},
            {"label": "“4 waited 12 min for grilles”", "sub": "Fact", "icon": "check", "tone": "good", "with": "example"}]}},
    "p07": {"type": "icons", "items": [
        {"label": "Late kits", "icon": "clock", "tone": "bad", "with": 0},
        {"label": "Reaching for tools", "icon": "walk", "tone": "bad", "with": 1},
        {"label": "Double scan", "icon": "barcode", "tone": "bad", "with": 2},
        {"label": "Buzzing soundbars", "icon": "wave", "tone": "bad", "with": 3}]},
    "p08": {"type": "compare", "before": {"label": "Lead time", "value": 240}, "after": {"label": "Value-added", "value": 18},
            "unit": "minutes per soundbar", "note": "Flow efficiency 7.5%", "with": 1},
    "p09": {"type": "steps", "items": [
        {"label": "Soundbars buzz", "with": 1},
        {"label": "Wire touches the cone", "with": 1},
        {"label": "No fixed wire route", "with": "example"}]},
    "p10": {"type": "steps", "items": [
        {"label": "Eliminate", "with": 0}, {"label": "Combine", "with": 1},
        {"label": "Rearrange", "with": 2}, {"label": "Simplify", "with": 3}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Wire-routing clip", "icon": "shape", "tone": "good", "with": "example"},
            {"label": "Hourly kit carts", "icon": "box", "with": "example"},
            {"label": "One scan, not two", "icon": "barcode", "with": "example"}]}},
    "p11": {"type": "icons", "items": [
        {"label": "Internal", "sub": "Scrap, rework, retest", "icon": "trash", "tone": "bad", "with": 0},
        {"label": "External", "sub": "Returns, warranty", "icon": "box", "tone": "bad", "with": 1},
        {"label": "Hidden", "sub": "Handling, waiting, paperwork", "icon": "clock", "tone": "bad", "with": 2}],
        "then": {"type": "stat", "value": 42, "prefix": "₹", "icon": "wrench", "label": "per rework",
                 "unit": "1,500 reworks a month", "with": "example"}},
    "p12": {"type": "compare", "before": {"label": "Before", "value": 1500}, "after": {"label": "After", "value": 300},
            "unit": "soundbars reworked a month", "note": "FPY 99% · tool reach 22 s → 13 s", "with": 0},
    "p13": {"type": "stat", "value": 4.8, "decimals": 1, "prefix": "₹", "suffix": " lakh", "icon": "chartUp",
            "label": "net benefit, first year", "unit": "₹6 lakh avoided − ₹1.2 lakh for the fix", "with": "example"},
    "p14": {"type": "timeline", "items": [
        {"label": "Standard updated", "sub": "Day 0", "icon": "clipboard", "with": 0},
        {"label": "Audit", "sub": "Day 7", "icon": "search", "with": 2},
        {"label": "Drift caught", "sub": "Day 30", "icon": "warning", "with": "example"},
        {"label": "Audit", "sub": "Day 90", "icon": "check", "tone": "good", "with": 2}]},
    "p15": {"type": "timeline", "items": [
        {"label": "Walk and map", "sub": "Days 1–7", "icon": "walk", "with": 0},
        {"label": "Cause and pilot", "sub": "Days 8–18", "icon": "search", "with": 1},
        {"label": "Prove and hold", "sub": "Days 19–30", "icon": "check", "tone": "good", "with": 2}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "A product spends 300 minutes in the plant, but only 30 minutes change it. What is the "
                    "flow efficiency?",
        "options": ["10%", "30%", "90%"],
        "correct": 0,
        "explanation": "Flow efficiency = value-added time ÷ total lead time = 30 ÷ 300 = 10%. The other 90% is "
                       "waiting, moving, checking or fixing.",
        "q_script": "快速检查。 一个产品在工厂里待三百分钟。 真正改变它的只有三十分钟。 流动效率是多少？ 想几秒钟。",
        "a_script": "是百分之十。 用增值时间除以总交付周期。 其余都是等待、 移动、 检查或修理。",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "To cut cycle time, a team proposes removing the final audio test. What should happen?",
        "options": ["Remove it: tests don't change the product",
                    "Keep it unless a risk review approves, and cut the defects it catches",
                    "Move the test to the customer's site"],
        "correct": 1,
        "explanation": "Required quality checks aren't waste to cut on a whim. Keep the test unless a risk "
                       "review approves a change, and attack the defects behind it. Moving it to the customer "
                       "only shifts the waste.",
        "q_script": "再来一题， 这次是个场景。 为了缩短周期时间， 一个团队想取消最终音频测试。 应该怎么做？ 想一想。",
        "a_script": "保留测试， 除非风险评审批准更改。 然后去攻克它查出的缺陷。 把它转给客户， 只是转移浪费。",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
