"""takt_time in Japanese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Japanese neural female voice (ja-JP-NanamiNeural).

  bash tools/build_hindi.sh takt_time_ja --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "tt_ja"
NAME = "takt_time_ja"
LANG = "ja"
VOICE = "ja-JP-NanamiNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Japanese script for the voice. Longest first.
SPOKEN = {
    "Uniform Production": "平準化生産",
    "Yamazumi": "山積み",
    "Heijunka": "平準化",
    "Kanban": "かんばん",
    "SMED": "シングル段取り",
    "TAKT": "タクト",
    "UPPH": "UPPH",
    "UPH": "UPH",
    "WIP": "WIP",
    "SOP": "SOP",
    "A": "A",
    "B": "B",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "ローハンのカメララインでは、 どの設備も忙しそうでした。 前工程はフル稼働です。 なのに出荷は、 トラックに遅れます。 忙しいのに、 なぜ遅れるのでしょう？ 今回は、 "
    "タクトタイムを学びます。 お客様が決めるリズムです。 正しい計算と、 バランス、 人員配置、 ライン運営への使い方を見ます。 カメラ工場の計画担当技術者、 ローハンを追います。"
)
OUTRO_SCRIPT = (
    "覚えておきたいことは三つです。 タクトは、 正味の稼働時間を、 顧客需要で割ったものです。 工程が実際にかかる時間ではなく、 必要なペースです。 理論上の速さではなく、 "
    "停止や歩留まりなど、 実際のロスを見込みます。 今週の行動です。 自分のラインの一つでタクトを計算し、 一番遅い工程と比べてください。 よく頑張りました。 "
    "次は平準化生産を学びます。"
)

# One story thread: Rohan's network-camera plant. 7,200 good cameras/day, 1,200 net
# minutes/day over three shifts -> TAKT 10 s; final test 18 s per unit is the constraint.
# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What TAKT Time Is",
        "points": [("Takt: German for beat, or rhythm", "タクトは"),
                   ("The pace that meets customer demand", "製品を仕上げるペースです"),
                   ("TAKT = net available time ÷ demand", "正味の稼働時間を")],
        "example": "420 net minutes ÷ 840 cameras = one camera every 30 seconds.",
        "example_cue": "たとえば一シフトが",
        "script": "基本の考え方です。 タクトは、 ドイツ語で拍子やリズムという意味です。 お客様の需要に合わせて、 製品を仕上げるペースです。 式は簡単です。 正味の稼働時間を、 "
                  "需要で割ります。 たとえば一シフトが、 四百二十分だとします。 お客様は、 カメラが八百四十台必要です。 つまり三十秒に一台です。 これは作業者が、 "
                  "実際にかかる時間でしょうか？ 違います。",
    },
    {
        "key": "p02", "num": 2, "title": "Why TAKT Matters",
        "points": [("Links your customer to the shop floor", "タクトはお客様とラインをつなぎます"),
                   ("No shared pace → overproduction, WIP", "共通のペースがないと"),
                   ("Plan staffing, balance work, pace materials", "タクトがあれば")],
        "example": "Rohan's assembly built 1,000 cameras ahead of test. Utilization looked great; the trucks "
                   "still left late.",
        "example_cue": "彼の組立工程は",
        "script": "タクトはお客様とラインをつなぎます。 共通のペースがないと、 前の工程が作りすぎて、 仕掛品がたまります。 欠品は隠れ、 出荷は大慌てです。 ローハンもまさにそうでした。 "
                  "彼の組立工程は、 検査より千台も先に作りました。 稼働率は見事でした。 でもトラックは遅れて出ました。 タクトがあれば、 人員と作業のバランス、 材料のペースを決められます。 "
                  "でもまず、 正しい数字が必要です。 どこから始めますか？",
    },
    {
        "key": "p03", "num": 3, "title": "Net Available Time",
        "points": [("Start with shift length", "シフトの長さを取ります"),
                   ("Subtract planned breaks, meetings, cleaning", "そこから予定の休憩や会議"),
                   ("Don't subtract random downtime here", "ただし突発の停止は"),
                   ("Write down your assumptions", "前提を書き残しましょう")],
        "example": "480 min shift − breaks − a short meeting = 420 net minutes.",
        "example_cue": "八時間シフトは",
        "script": "まず正味の稼働時間です。 シフトの長さを取ります。 そこから予定の休憩や会議、 清掃を引きます。 八時間シフトは、 四百八十分です。 休憩と短い会議を引くと、 四百二十分です。 "
                  "ただし突発の停止は、 ここでは引きません。 それは能力を見るときのロスです。 一貫性を保ち、 前提を書き残しましょう。 式のもう半分は？",
    },
    {
        "key": "p04", "num": 4, "title": "Customer Demand",
        "points": [("Demand and time: same period", "需要の期間は"),
                   ("Good units needed, not units started", "お客様が必要な良品数を使います"),
                   ("Mixed models: check each one", "混流ラインでは"),
                   ("Recalculate when demand or shifts change", "必ず計算し直します")],
        "example": "Daily demand with one shift's time = nonsense.",
        "example_cue": "一日の需要と一シフトの時間を混ぜると",
        "script": "需要の期間は、 時間と合わせます。 一日の需要なら、 正味時間も一日分です。 一日の需要と一シフトの時間を混ぜると、 意味のない数字になります。 投入数ではなく、 "
                  "お客様が必要な良品数を使います。 混流ラインでは、 全体のタクトは目安です。 それでも機種ごとに、 能力を見る必要があります。 需要やシフトが変わったら、 必ず計算し直します。 "
                  "ではタクトとサイクルタイムは、 どう違うのでしょう？",
    },
    {
        "key": "p05", "num": 5, "title": "TAKT vs Cycle vs Lead Time",
        "points": [("TAKT: the pace you need", "タクトは必要なペースです"),
                   ("Cycle time: what a station takes", "サイクルタイムは"),
                   ("Lead time: the whole journey", "リードタイムは"),
                   ("Cycle > TAKT = can't keep up", "サイクルタイムが")],
        "example": "One of Rohan's lines: final test 38 s vs TAKT 30 s. It needed improvement, or a second "
                   "tester.",
        "example_cue": "ローハンのあるラインでは",
        "script": "一番多い混同です。 タクトは必要なペースです。 サイクルタイムは、 その工程が実際にかかる時間で、 ラインで測ります。 リードタイムは、 待ちや移動を含む全体です。 "
                  "サイクルタイムが、 タクトより長いと、 その工程は追いつけません。 ローハンのあるラインでは、 最終検査が三十八秒、 タクトは三十秒でした。 能力向上か、 "
                  "二台目の検査機が必要でした。 始点と終点を必ず先に決めましょう。",
    },
    {
        "key": "p06", "num": 6, "title": "Pitch, UPH and UPPH",
        "points": [("UPH: the hourly rate you need", "時間当たりの台数"),
                   ("Pitch: time to fill one pack", "ピッチは"),
                   ("UPPH: good output per person-hour", "UPPHは"),
                   ("Theory isn't output", "でも理論は")],
        "example": "TAKT 24 s → 150 units an hour. Pack of 20 → a pitch of 8 minutes.",
        "example_cue": "タクトが二十四秒なら",
        "script": "タクトは他の数字ともつながります。 時間当たりの台数、 UPHは、 一時間に必要な数です。 ピッチは、 標準の箱一つ分を作る時間です。 タクトが二十四秒なら、 "
                  "一時間に百五十台必要です。 二十個入りなら、 八分のピッチです。 UPPHは、 一人一時間当たりの良品数です。 でも理論は、 出来高ではありません。 実際の出来高は、 "
                  "稼働率と歩留まりで決まります。 では作業のバランスは、 どう取りますか？",
    },
    {
        "key": "p07", "num": 7, "title": "Balancing with Yamazumi",
        "points": [("Time each work element", "各作業を"),
                   ("Stack each operator's work as a bar", "作業者ごとの作業を"),
                   ("Draw the TAKT line across", "そこにタクトの線を引きます"),
                   ("Move or redesign within safety & skill", "そこで安全とスキルの範囲で")],
        "example": "TAKT 40 s: Operator A has 52 s of work, Operator B only 25 s.",
        "example_cue": "ローハンのあるセルでは",
        "script": "山積み表を使います。 各作業を、 繰り返す作業要素に分け、 時間を測ります。 作業者ごとの作業を、 棒として積み上げます。 そこにタクトの線を引きます。 線を超える棒は、 "
                  "負荷オーバーです。 ローハンのあるセルでは、 タクトは四十秒でした。 作業者Aは五十二秒、 Bは二十五秒だけでした。 そこで安全とスキルの範囲で、 作業を移すか、 "
                  "設計し直します。 何人必要でしょう？",
    },
    {
        "key": "p08", "num": 8, "title": "Minimum Operators",
        "points": [("Work content ÷ TAKT, round up", "手作業の総時間を"),
                   ("A starting point only", "ただしこれは出発点です"),
                   ("Use a stable time study", "安定した時間研究を使います")],
        "example": "310 s of work ÷ 40 s TAKT = 7.75 → at least 8 operators.",
        "example_cue": "ローハンのセルは",
        "script": "簡単な見積もりです。 手作業の総時間を、 タクトで割り、 切り上げます。 ローハンのセルは、 カメラ一台に三百十秒の作業でした。 タクトが四十秒なら、 七点七五です。 "
                  "つまり最低八人必要です。 ただしこれは出発点です。 歩行や補充、 品質検査やスキルも影響します。 最良の一回ではなく、 安定した時間研究を使います。 出来高を制限するものは？",
    },
    {
        "key": "p09", "num": 9, "title": "Bottlenecks & Parallel Stations",
        "points": [("The bottleneck limits good output", "良品の出来高を制限する工程です"),
                   ("Capacity = 3,600 ÷ cycle time", "一工程の時間当たり能力は"),
                   ("Apply uptime and first pass yield", "稼働率と直行率を掛けると"),
                   ("Evidence before buying a machine", "設備を買い足す前に")],
        "example": "Two testers at 50 s = 144 attempts an hour → about 127 good units after uptime and "
                   "yield.",
        "example_cue": "五十秒の検査機が二台なら",
        "script": "ボトルネックです。 良品の出来高を制限する工程です。 一工程の時間当たり能力は、 三千六百秒を、 サイクルタイムで割った値です。 五十秒の検査機が二台なら、 "
                  "一時間に百四十四回の試験です。 でも検査機は止まり、 不良も出ます。 稼働率と直行率を掛けると、 良品は約百二十七台です。 設備を買い足す前に、 根拠を調べましょう。 "
                  "混流の場合は？",
    },
    {
        "key": "p10", "num": 10, "title": "Mixed Models & Heijunka",
        "points": [("One TAKT doesn't fit every model", "タクトが一つでも"),
                   ("Check each model's station times", "そこで機種ごとの工程時間を見ます"),
                   ("Heijunka: level volume and mix", "平準化で"),
                   ("SMED: cut changeover losses", "そしてSMEDで")],
        "example": "60% Model A, 40% Model B with a longer test: schedule all the Bs together and test "
                   "drowns.",
        "example_cue": "たとえばローハンの需要は",
        "script": "タクトが一つでも、 全機種が収まるとは限りません。 たとえばローハンの需要は、 六十パーセントが機種A、 四十パーセントが機種Bです。 機種Bは検査が長くかかります。 "
                  "予定でBを全部まとめると、 平均は良くても検査があふれます。 そこで機種ごとの工程時間を見ます。 平準化で、 量と組み合わせをならします。 そしてSMEDで、 "
                  "切り替えロスを減らします。 材料はどうでしょう？",
    },
    {
        "key": "p11", "num": 11, "title": "Material Flow & Kanban",
        "points": [("TAKT sets the material rhythm", "タクトは材料のリズムも決めます"),
                   ("Kanban: lead time, container size", "かんばんの数量も"),
                   ("WIP limits between processes", "工程間に仕掛品の上限を決めます"),
                   ("Don't release work just to stay busy", "新しい作業指示を出さないこと")],
        "example": "TAKT 30 s, tote of 40 → lasts 20 minutes; replenishment must beat that.",
        "example_cue": "タクトが三十秒なら",
        "script": "タクトは材料のリズムも決めます。 タクトが三十秒なら、 四十個入りの箱は二十分もちます。 だから補充は、 なくなる前に届く必要があり、 ばらつきへの余裕も要ります。 "
                  "かんばんの数量も、 リードタイムと容器の大きさで決まります。 工程間に仕掛品の上限を決めます。 そして厳しいルールです。 全工程を忙しくするためだけに、 "
                  "新しい作業指示を出さないこと。 では一日を、 どう回しますか？",
    },
    {
        "key": "p12", "num": 12, "title": "Hourly Plan vs Actual",
        "points": [("Planned = net seconds ÷ TAKT", "予定数は"),
                   ("Compare actual with plan", "百八台作ったとします"),
                   ("Record why: downtime, rejects, material", "次に理由を記録します"),
                   ("Don't blame operator speed", "不足をすべて")],
        "example": "TAKT 30 s → 120 planned an hour. Made 108 = 90%, a gap of 12.",
        "example_cue": "タクトが三十秒なら",
        "script": "時間ごとの予定と実績のボードを使います。 予定数は、 その一時間の正味秒数を、 タクトで割った数です。 タクトが三十秒なら、 良品カメラ百二十台の予定です。 "
                  "百八台作ったとします。 九十パーセントで、 差は十二台です。 次に理由を記録します。 停止か不良か、 材料か人員かです。 不足をすべて、 作業者の速さのせいにしないこと。 "
                  "ローハンの事例を通しで見ましょうか？",
    },
    {
        "key": "p13", "num": 13, "title": "Case Study: Camera Plant",
        "points": [("7,200 good cameras a day, 1,200 net min", "ローハンの工場は"),
                   ("TAKT = 10 seconds", "つまりタクトは十秒です"),
                   ("Test takes 18 s — the constraint", "でも検査は十八秒かかります"),
                   ("Two testers ≈ 353 good/hour vs 360", "検査機二台で")],
        "example": "2 testers = 400 attempts/hour on paper → ≈ 353 good with real uptime and yield. Target: "
                   "360.",
        "example_cue": "実際の稼働率と歩留まりでは",
        "script": "ローハンの工場は、 一日に良品カメラ、 七千二百台の出荷が必要です。 三シフトで、 正味千二百分です。 つまりタクトは十秒です。 レンズと組立の工程は、 それより速いです。 "
                  "でも検査は十八秒かかります。 検査機二台で、 計算上は一時間に四百回です。 実際の稼働率と歩留まりでは、 良品は約三百五十三台です。 目標は三百六十です。 "
                  "あなたならどうしますか？",
    },
    {
        "key": "p14", "num": 14, "title": "Common Mistakes",
        "points": [("DO use approved demand & net time", "承認された需要と"),
                   ("DO update TAKT when things change", "タクトを更新すること"),
                   ("DON'T confuse it with cycle time", "サイクルタイムと混同しないこと"),
                   ("DON'T skip tests, steps or breaks", "検査やSOPの手順")],
        "example": "Rohan improved tester uptime and trimmed the test cycle before buying a third tester.",
        "example_cue": "ローハンは三台目の検査機を買う前に",
        "script": "ローハンは三台目の検査機を買う前に、 稼働率を上げ、 検査サイクルを縮めました。 よくある注意点です。 承認された需要と、 正しい正味時間を使うこと。 "
                  "需要やシフトが変わったら、 タクトを更新すること。 サイクルタイムと混同しないこと。 総シフト時間を使わないこと。 検査やSOPの手順、 休憩を飛ばして、 "
                  "速さを追うのは厳禁です。 リーダーは、 ボードのタクトの根拠を説明できますか？",
    },
    {
        "key": "p15", "num": 15, "title": "90-Day Roadmap",
        "points": [("Days 1–30: demand, net time, cycle times", "最初の三十日で"),
                   ("Days 31–60: Yamazumi, hourly boards", "次の三十日で"),
                   ("Days 61–90: verify output & yield, scale", "最後の三十日で"),
                   ("Aim: reliable good output", "目標を忘れずに")],
        "example": "Reliable good output at the customer's pace — not keeping every station busy.",
        "example_cue": "お客様のペースで",
        "script": "まず代表的なラインを一つ選びます。 最初の三十日で、 需要と正味時間、 実際のサイクルタイムを集め、 今のバランスを描きます。 次の三十日で、 山積み表、 標準作業、 "
                  "時間別ボードを試します。 ボトルネックに取り組みます。 最後の三十日で、 出来高と歩留まりを検証し、 代役を育て、 展開します。 目標を忘れずに。 "
                  "全工程を忙しくするのではなく、 お客様のペースで、 良品を確実に出すことです。",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Takt = beat", "icon": "wave", "with": 0}, {"label": "The pace demand sets", "icon": "clock", "with": 1},
        {"label": "Net time ÷ demand", "icon": "count", "with": 2}],
        "then": {"type": "stat", "value": 30, "suffix": " s", "icon": "camera", "label": "one camera every 30 seconds",
                 "unit": "420 net minutes ÷ 840 cameras", "with": "example"}},
    "p02": {"type": "versus", "items": [
        {"label": "1,000 built ahead of test", "sub": "Busy stations, late trucks", "icon": "stack", "with": "example"},
        {"label": "One shared pace", "sub": "Staffing, balance, materials", "icon": "clock", "with": 2}]},
    "p03": {"type": "flow", "items": [
        {"label": "480 min shift", "icon": "clock", "with": 0},
        {"label": "− breaks, meeting, cleaning", "icon": "calendar", "with": 1},
        {"label": "= 420 net minutes", "sub": "Random downtime is not taken off here", "icon": "check", "tone": "good", "with": "example"}]},
    "p04": {"type": "versus", "items": [
        {"label": "Daily demand ÷ one shift", "sub": "Gives nonsense", "icon": "cross", "with": "example"},
        {"label": "Same period for both", "sub": "Good units, not units started", "icon": "calendar", "with": 0}]},
    "p05": {"type": "icons", "items": [
        {"label": "TAKT", "sub": "The pace you need", "icon": "clock", "with": 0},
        {"label": "Cycle time", "sub": "What a station takes", "icon": "gear", "with": 1},
        {"label": "Lead time", "sub": "The whole journey", "icon": "sequence", "with": 2}],
        "then": {"type": "bars", "label": "", "note": "Test can't keep up: improve it, or add a tester", "unit": "seconds per camera", "with": "example", "items": [
            {"label": "TAKT", "value": 30, "tone": "good", "with": "example"},
            {"label": "Final test", "value": 38, "tone": "bad", "with": "example"}]}},
    "p06": {"type": "icons", "items": [
        {"label": "UPH", "sub": "Hourly rate needed", "icon": "chartUp", "with": 0},
        {"label": "Pitch", "sub": "Time to fill a pack", "icon": "box", "with": 1},
        {"label": "UPPH", "sub": "Good output per person-hour", "icon": "person", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "TAKT 24 s", "icon": "clock", "with": "example"},
            {"label": "= 150 units an hour", "icon": "chartUp", "with": "example"},
            {"label": "Pack of 20 = pitch of 8 min", "icon": "box", "tone": "good", "with": "example"}]}},
    "p07": {"type": "icons", "items": [
        {"label": "Time each element", "icon": "clock"}, {"label": "Stack each operator", "icon": "stack"},
        {"label": "Draw the TAKT line", "icon": "sequence"}, {"label": "Move work, safely", "icon": "person"}],
        "then": {"type": "bars", "label": "TAKT", "value": 40, "suffix": " s", "note": "A is overloaded", "unit": "seconds of work per operator", "with": "example", "items": [
            {"label": "Operator A", "value": 52, "tone": "bad", "with": "example"},
            {"label": "Operator B", "value": 25, "with": "example"}]}},
    "p08": {"type": "icons", "items": [
        {"label": "Work ÷ TAKT, round up", "icon": "count", "with": 0},
        {"label": "A starting point", "icon": "sequence", "with": 1},
        {"label": "Stable time study", "icon": "clock", "with": 2}],
        "then": {"type": "stat", "value": 8, "icon": "person", "label": "operators, at least",
                 "unit": "310 s of work ÷ 40 s TAKT = 7.75, rounded up", "with": "example"}},
    "p09": {"type": "icons", "items": [
        {"label": "The bottleneck", "icon": "warning", "tone": "bad"}, {"label": "3,600 ÷ cycle time", "icon": "count"},
        {"label": "Uptime × yield", "icon": "chartUp"}, {"label": "Evidence first", "icon": "search"}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "2 testers at 50 s", "icon": "test", "with": "example"},
            {"label": "144 attempts an hour", "icon": "count", "with": "example"},
            {"label": "≈ 127 good after uptime, yield", "icon": "check", "tone": "good", "with": "example"}]}},
    "p10": {"type": "versus", "items": [
        {"label": "All the Bs together", "sub": "Test drowns", "icon": "stack", "with": "example"},
        {"label": "Level the mix", "sub": "Heijunka + SMED", "icon": "sequence", "with": 2}]},
    "p11": {"type": "stat", "value": 20, "suffix": " min", "icon": "box", "label": "a tote of 40 parts lasts",
            "unit": "at a 30 s TAKT: replenishment must beat it", "with": "example"},
    "p12": {"type": "bars", "label": "", "note": "90%: a gap of 12. Record why.", "unit": "good cameras in one hour, TAKT 30 s", "items": [
        {"label": "Planned", "value": 120, "with": "example"},
        {"label": "Made", "value": 108, "tone": "bad", "with": "example"}]},
    "p13": {"type": "stat", "value": 10, "suffix": " s", "icon": "clock", "label": "TAKT for 7,200 good cameras a day",
            "unit": "1,200 net minutes ÷ 7,200 cameras", "with": 1,
            "then": {"type": "bars", "label": "Target", "value": 360, "unit": "good cameras an hour, two testers", "with": 3, "items": [
                {"label": "On paper", "value": 400, "with": 3},
                {"label": "Real", "value": 353, "tone": "bad", "with": 3}]}},
    "p14": {"type": "icons", "items": [
        {"label": "Approved demand + net time", "icon": "check", "tone": "good"},
        {"label": "Update when things change", "icon": "sequence", "tone": "good"},
        {"label": "Not cycle time", "icon": "cross", "tone": "bad"},
        {"label": "Never skip tests or breaks", "icon": "warning", "tone": "bad"}]},
    "p15": {"type": "timeline", "items": [
        {"label": "Demand, net time, cycle times", "sub": "Days 1–30", "icon": "clipboard", "with": 0},
        {"label": "Yamazumi, hourly boards", "sub": "31–60", "icon": "stack", "with": 1},
        {"label": "Verify output and yield, scale", "sub": "61–90", "icon": "chartUp", "with": 2}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "A shift has 25,200 net seconds and the customer needs 840 units. What is the TAKT time?",
        "options": ["20 seconds", "30 seconds", "40 seconds"],
        "correct": 1,
        "explanation": "TAKT = net available time ÷ demand = 25,200 ÷ 840 = 30 seconds per unit.",
        "q_script": "クイズです。 正味時間が二万五千二百秒のシフトです。 お客様の需要は八百四十台です。 タクトタイムは？ 少し考えてください。",
        "a_script": "三十秒です。 タクトは、 正味の稼働時間を需要で割ったものです。 つまり三十秒に一台です。",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "Final test takes 38 s per unit, but TAKT is 30 s. A manager says: \"Tell the testers to "
                    "go faster.\" What should the team do FIRST?",
        "options": ["Skip part of the test to save time", "Analyze the test station's losses and capacity",
                    "Build extra stock upstream", "Recalculate TAKT using gross shift time"],
        "correct": 1,
        "explanation": "A cycle time above TAKT is a capacity problem. Study the station's losses, cycle and "
                       "uptime, then improve or add verified capacity. Skipping tests or hiding it with stock "
                       "creates new problems.",
        "q_script": "もう一問、 場面の問題です。 最終検査は三十八秒、 でもタクトは三十秒です。 管理者は、 検査員を急がせろと言います。 チームはまず何をすべきでしょう？ 考えてみましょう。",
        "a_script": "まず検査工程を分析します。 ロスとサイクル、 稼働率を調べ、 改良するか、 実証済みの能力を足します。 検査の省略や在庫づくりは、 新たな問題を生むだけです。",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
