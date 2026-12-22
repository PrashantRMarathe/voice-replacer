"""burn_down_chart in Japanese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Japanese neural female voice (ja-JP-NanamiNeural).

  bash tools/build_hindi.sh burn_down_chart_ja --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "bd_ja"
NAME = "burn_down_chart_ja"
LANG = "ja"
VOICE = "ja-JP-NanamiNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Japanese script for the voice. Longest first.
SPOKEN = {
    "Cycle Time Study": "サイクルタイム分析",
    "Burn Down Chart": "バーンダウンチャート",
    "Kaizen": "改善",
    "RF": "RF",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "先月、 トラックは、 ルーター八十台を積み残して出発しました。 金曜の午後まで、 誰も気づきませんでした。 よくある話ですね。 このレッスンでは、 "
    "バーンダウンチャートを学びます。 残りの仕事を追う方法です。 遅れに五日目ではなく二日目で気づき、 間に合うように挽回します。 ワイファイ・ルーターラインの生産監督者、 "
    "スネハが、 二度と起こさないようにする様子を追います。"
)
OUTRO_SCRIPT = (
    "では、 覚えておきたい三つのこと。 まず理想線を描き、 見栄えのために描き直さないこと。 本当に完了した良品だけを数えること。 そして線が理想より上に出たら、 その日のうちに、 "
    "担当者を決めて行動すること。 今週の行動です。 期限のある仕事を一つ選び、 明日のシフトの前に、 そのバーンダウン図を描いてください。 レッスン修了、 お疲れさまでした。 "
    "次は、 サイクルタイム分析を学びます。"
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What a Burn-Down Shows",
        "points": [("Work left vs time available", "残りの仕事量を"),
                   ("Up: work remaining. Across: time", "縦軸は残りの仕事です"),
                   ("The line falls toward zero", "線はゼロに向かって下がるはずです")],
        "example": "Sneha's chart: a whiteboard beside the line, visible to every shift.",
        "example_cue": "スネハは自分の図を",
        "script": "考え方はこうです。 バーンダウン図は、 残りの仕事量を、 使える時間と比べて示します。 縦軸は残りの仕事です。 横軸は時間です。 チームが仕事を終えるたびに、 "
                  "線はゼロに向かって下がるはずです。 それだけです。 シンプルですが強力です。 スネハは自分の図を、 ラインの横のホワイトボードに描きます。 どのシフトも見られるように。 "
                  "なぜリーンは、 こんなシンプルな図を好むのでしょう？",
    },
    {
        "key": "p02", "num": 2, "title": "Why Lean Uses It",
        "points": [("A target becomes a visible path", "目標を、 目に見える道筋に変えるからです"),
                   ("See a gap while it's small", "ギャップが小さいうちに見えます"),
                   ("Focus on the constraint", "人を集中できます")],
        "example": "Last month: only a due date. The gap showed up on Friday afternoon.",
        "example_cue": "先月、 スネハには納期しかありませんでした",
        "script": "目標を、 目に見える道筋に変えるからです。 納期だけでは、 過ぎるまで何もわかりません。 バーンダウンなら、 計画どおりかが毎日わかります。 ギャップが小さいうちに見えます。 "
                  "そして、 完了を止めている一つの制約に、 人を集中できます。 先月、 スネハには納期しかありませんでした。 ギャップに気づいたのは金曜でした。 あと二日あれば、 "
                  "あなたにとってどれほどの価値でしょう？",
    },
    {
        "key": "p03", "num": 3, "title": "What It's For",
        "points": [("Remaining work visible to everyone", "残りの仕事を、 計画担当だけでなく、 チーム全員に見えるようにします"),
                   ("Actual progress vs required pace", "実際の進み具合を、 必要なペースと比べます"),
                   ("Catch delays early", "遅れを早く見つけます"),
                   ("Recovery backed by facts", "そして挽回策を、 感覚ではなく事実で支えます")],
        "example": "The goal: every planned unit reaches zero by the due date.",
        "example_cue": "目標はシンプルです",
        "script": "バーンダウンは、 実際に何をしてくれるのでしょう？ 残りの仕事を、 計画担当だけでなく、 チーム全員に見えるようにします。 実際の進み具合を、 必要なペースと比べます。 "
                  "挽回がまだ安いうちに、 遅れを早く見つけます。 そして挽回策を、 感覚ではなく事実で支えます。 目標はシンプルです。 計画した全数を、 納期までにゼロにすることです。 "
                  "図に何があるか見てみましょう。",
    },
    {
        "key": "p04", "num": 4, "title": "The Five Elements",
        "points": [("Axes: work remaining, time", "縦軸は残りの仕事で"),
                   ("Ideal line: the pace you need", "理想線は必要なペースです"),
                   ("Actual line: what really happened", "実績線は実際に起きたことです"),
                   ("Gap: actual minus ideal", "そしてギャップは")],
        "example": "Sneha tracks routers still waiting to finish, day by day.",
        "example_cue": "スネハは、 未完了のルーターを毎日追います",
        "script": "バーンダウンには五つの要素があります。 縦軸は残りの仕事で、 台数、 不良、 処置、 時間で表します。 横軸は時間で、 シフト、 日、 週で表します。 "
                  "理想線は必要なペースです。 実績線は実際に起きたことです。 そしてギャップは、 その二本の差です。 スネハは、 未完了のルーターを毎日追います。 あなたのラインでは、 "
                  "何を数えますか？",
    },
    {
        "key": "p05", "num": 5, "title": "Sneha's Challenge",
        "points": [("1,000 routers in work in progress", "ルーター千台が仕掛品で止まっています"),
                   ("5 working days to the truck", "トラックは五稼働日後に出ます"),
                   ("Remaining = planned − completed", "残りの仕事は")],
        "example": "Day 0: nothing completed, 1,000 routers remaining.",
        "example_cue": "ゼロ日目は何も終わっていないので",
        "script": "今月のスネハの課題です。 ルーター千台が仕掛品で止まっています。 まだ最終テストと梱包が必要で、 数えるのは良品だけです。 トラックは五稼働日後に出ます。 計算はシンプルです。 "
                  "残りの仕事は、 計画総量から、 これまでの完了数を引いたものです。 ゼロ日目は何も終わっていないので、 千台すべてが残っています。 毎日必要なペースはわかりますか？",
    },
    {
        "key": "p06", "num": 6, "title": "The Ideal Burn Rate",
        "points": [("Rate = total work ÷ periods", "仕事の総量を期間の数で割ったものです"),
                   ("1,000 ÷ 5 = 200 a day", "一日二百台です"),
                   ("Draw it first, never redraw it", "作業前に描き")],
        "example": "Ideal line: 1,000 → 800 → 600 → 400 → 200 → 0",
        "example_cue": "理想線は、 五つの等しい段階でゼロまで下がります",
        "script": "理想の消化ペースは、 仕事の総量を期間の数で割ったものです。 スネハの場合、 千台を五日で。 一日二百台です。 理想線は、 五つの等しい段階でゼロまで下がります。 "
                  "その直線が計画です。 作業前に描き、 見栄えのために描き直さないこと。 計画を動かせば、 ギャップが隠れます。 では、 二日後に何が起きたでしょう？",
    },
    {
        "key": "p07", "num": 7, "title": "Day Two: Finding the Gap",
        "points": [("Completed: 320", "チームは三百二十台を完了しました"),
                   ("Remaining: 680. Ideal: 600", "残りは六百八十台です"),
                   ("Gap: 80 behind plan", "ギャップは計画より八十台の遅れです"),
                   ("Three days to recover, quality intact", "品質で手を抜かずに、 三日で挽回します")],
        "example": "Spotted on Tuesday, not Friday.",
        "example_cue": "しかも金曜ではなく、 火曜にわかっています",
        "script": "二日目の終わりに、 スネハは図を更新します。 チームは三百二十台を完了しました。 残りは六百八十台です。 でも理想線では、 残りは六百台のはずです。 "
                  "ギャップは計画より八十台の遅れです。 大惨事でしょうか？ いいえ、 でも信号です。 品質で手を抜かずに、 三日で挽回します。 しかも金曜ではなく、 火曜にわかっています。",
    },
    {
        "key": "p08", "num": 8, "title": "Reading the Lines",
        "points": [("Above ideal: behind. Find the constraint", "実績線が理想線より上なら"),
                   ("Below ideal: ahead. Confirm quality", "下なら、 先行しています"),
                   ("Ahead with bad units isn't ahead", "不良品で先行しても、 先行ではありません")],
        "example": "Sneha's line sits above the ideal. What's stopping routers from finishing?",
        "example_cue": "スネハの線は上でした",
        "script": "では、 線はどう読むのでしょう？ 実績線が理想線より上なら、 計画より仕事が残っています。 制約を見つけ、 挽回策を決めます。 下なら、 先行しています。 結構ですが、 "
                  "品質を確認し、 ペースを保ちます。 不良品で先行しても、 先行ではありません。 スネハの線は上でした。 だから問いはシンプルです。 何がルーターの完了を止めているのか？ "
                  "あなたなら、 まず何を確認しますか？",
    },
    {
        "key": "p09", "num": 9, "title": "Flat Lines & Reaching Zero",
        "points": [("Flat line: nothing closed", "平らな線は、 何も完了していないということです"),
                   ("Check stoppage, owner, data", "だから、 停止、 担当者、 データを確認します"),
                   ("At zero: verify, then close", "では、 線がゼロに届いたら？")],
        "example": "Wednesday: Sneha's line went flat for a whole shift.",
        "example_cue": "水曜日、 スネハの線は一シフトの間、 平らでした",
        "script": "大事なパターンがあと二つあります。 平らな線は、 何も完了していないということです。 作業が止まったか、 誰も図を更新していないか。 両方のこともあります。 だから、 停止、 "
                  "担当者、 データを確認します。 では、 線がゼロに届いたら？ 喜ぶだけではいけません。 全数が受入基準を満たすか確認し、 正式に完了します。 水曜日、 "
                  "スネハの線は一シフトの間、 平らでした。 なぜだと思いますか？",
    },
    {
        "key": "p10", "num": 10, "title": "The Daily Review",
        "points": [("Update and compare", "更新。 完了数を記録し、 残りを計算し直します"),
                   ("Explain the main cause", "悪いギャップの主な原因を説明します"),
                   ("Act: an owner and a due time", "実行。 担当者と期限を決めます"),
                   ("Confirm at the next update", "次の更新で、 線が戻り始めたか確認します")],
        "example": "Sneha runs the review in 10 minutes, at the start of every shift.",
        "example_cue": "スネハは毎シフトの始めに、 十分でこれを行います",
        "script": "答えの前に、 気づくための習慣です。 図は、 毎日同じ方法で見直して初めて役立ちます。 更新。 完了数を記録し、 残りを計算し直します。 実績と理想を比べます。 "
                  "悪いギャップの主な原因を説明します。 実行。 担当者と期限を決めます。 次の更新で、 線が戻り始めたか確認します。 スネハは毎シフトの始めに、 十分でこれを行います。 "
                  "あなたはどうですか？",
    },
    {
        "key": "p11", "num": 11, "title": "Sneha's Recovery",
        "points": [("Constraint: one RF tester down", "RFテスト装置が一台、 校正で止まっていました"),
                   ("Second tester, priority staffing", "技術者が二台目のテスターを稼働させ"),
                   ("One named owner updates the chart", "決まった時刻に図を更新する、 担当者を一人決めました")],
        "example": "Friday: zero routers remaining, a few hours before the truck.",
        "example_cue": "金曜には、 トラックの数時間前に、 線がゼロに届きました",
        "script": "水曜の平らな線の意味はこうです。 RFテスト装置が一台、 校正で止まっていました。 その前にルーターがたまりました。 そして誰も図を更新しませんでした。 "
                  "担当が決まっていなかったからです。 スネハは両方を直しました。 技術者が二台目のテスターを稼働させ、 テストに優先して人を配置しました。 決まった時刻に図を更新する、 "
                  "担当者を一人決めました。 金曜には、 トラックの数時間前に、 線がゼロに届きました。 ほかにどこで使えるでしょう？",
    },
    {
        "key": "p12", "num": 12, "title": "Where to Use It",
        "points": [("A clear start, a clear finish, a deadline", "開始量、 明確な終わり、 期限がある仕事なら"),
                   ("Production: work in progress, recovery", "段取り替えの前に仕掛品をなくす"),
                   ("Quality: critical defects to zero", "出荷前に重大な不良をすべて解決する"),
                   ("Maintenance and kaizen actions", "レビューの前に、 保全の処置や改善タスクを終える")],
        "example": "Sneha's quality team now burns down open defects to zero before shipment.",
        "example_cue": "スネハの品質チームは今、 未解決の不良もバーンダウンしています",
        "script": "バーンダウンは生産だけのものではありません。 開始量、 明確な終わり、 期限がある仕事なら、 いつでも使えます。 段取り替えの前に仕掛品をなくす。 "
                  "出荷締切の前に不足を挽回する。 出荷前に重大な不良をすべて解決する。 レビューの前に、 保全の処置や改善タスクを終える。 スネハの品質チームは今、 "
                  "未解決の不良もバーンダウンしています。 今週、 あなたの現場で期限があるものは？",
    },
    {
        "key": "p13", "num": 13, "title": "Honest Data",
        "points": [("One unit, a frozen starting quantity", "最後まで一つの単位で測ります"),
                   ("Define “complete” before you start", "何をもって完了とするか、 正確に決めます"),
                   ("Count only good output", "そして品質を満たす出来高だけを数えます")],
        "example": "Routers waiting for retest: not counted as complete.",
        "example_cue": "木曜日、 スネハのチームは、 再テスト待ちのルーターを数えたがりました",
        "script": "図の正直さは、 データ次第です。 最後まで一つの単位で測ります。 承認された範囲変更がない限り、 開始量は固定します。 何をもって完了とするか、 正確に決めます。 "
                  "そして品質を満たす出来高だけを数えます。 木曜日、 スネハのチームは、 再テスト待ちのルーターを数えたがりました。 答えはノーです。 半分済んだものは完了ではなく、 "
                  "不合格品も完了ではありません。 あなたなら数えましたか？",
    },
    {
        "key": "p14", "num": 14, "title": "Common Mistakes",
        "points": [("Changing the starting quantity", "開始量を変えると、 元のギャップが隠れます"),
                   ("Late or irregular updates", "更新が遅いと"),
                   ("Counting partial or rejected units", "途中の仕事や不合格品を数えると"),
                   ("A chart with no actions", "そして処置のない図は、 ただの報告書です")],
        "example": "Sneha logs approved scope changes in a separate box beside her chart.",
        "example_cue": "スネハは承認された範囲変更を、 図の横の別枠に記録します",
        "script": "よくある間違いに注意しましょう。 開始量を変えると、 元のギャップが隠れます。 更新が遅いと、 遅れが大きくなってから、 対応することになります。 "
                  "途中の仕事や不合格品を数えると、 進み具合が実際より良く見えます。 そして処置のない図は、 ただの報告書です。 スネハは承認された範囲変更を、 図の横の別枠に記録します。 "
                  "元のギャップは見えたままです。 見たことがある間違いはどれですか？",
    },
    {
        "key": "p15", "num": 15, "title": "Strengths, Limits & Checklist",
        "points": [("Simple, fast, an early warning", "バーンダウンはシンプルで、 すぐ読め、 納期の前に警告してくれます"),
                   ("Won't find the root cause by itself", "でも、 それだけでは根本原因は説明できません"),
                   ("Define, confirm, calculate, name an owner", "チェックリストです"),
                   ("Update, act, close only at zero", "そして更新し、 実行し、 ゼロになって初めて完了する")],
        "example": "Sneha pins this checklist beside every new chart.",
        "example_cue": "スネハは新しい図の横に、 必ずこのチェックリストを貼ります",
        "script": "では、 評価はどうでしょう？ バーンダウンはシンプルで、 すぐ読め、 納期の前に警告してくれます。 でも、 それだけでは根本原因は説明できません。 そして、 "
                  "正直でタイムリーな更新が必要です。 チェックリストです。 仕事と、 完了の意味を決める。 開始量と日付を確認する。 理想のペースを計算し、 担当者を決める。 そして更新し、 "
                  "実行し、 ゼロになって初めて完了する。 スネハは新しい図の横に、 必ずこのチェックリストを貼ります。",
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
        "q_script": "確認です。 八百台を四日で片付ける必要があります。 二日後、 三百四十台が完了しました。 チームの状況は？ 少し考えてください。",
        "a_script": "六十台遅れています。 残りは四百台のはずが、 四百六十台残っています。 実績線が理想線より上です。",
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
        "q_script": "もう一問、 今度は事例です。 不良のバーンダウンが二日間、 平らなままです。 チームはまず何を確認すべきでしょう？ 考えてみてください。",
        "a_script": "作業が止まったか、 誰が担当か、 データを誰かが更新したかを確認します。 理想線を描き直しても、 ギャップが隠れるだけです。",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
