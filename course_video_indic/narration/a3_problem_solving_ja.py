"""a3_problem_solving in Japanese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Japanese neural female voice (ja-JP-NanamiNeural).

  bash tools/build_hindi.sh a3_problem_solving_ja --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "a3_ja"
NAME = "a3_problem_solving_ja"
LANG = "ja"
VOICE = "ja-JP-NanamiNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Japanese script for the voice. Longest first.
SPOKEN = {
    "Burn Down Chart": "バーンダウンチャート",
    "Five Whys": "なぜなぜ",
    "Ishikawa": "石川",
    "Genbutsu": "現物",
    "Genjitsu": "現実",
    "Pareto": "パレート",
    "Gemba": "現場",
    "PDCA": "PDCA",
    "MES": "MES",
    "SOP": "SOP",
    "A3": "A3",
    "3G": "3G",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "四週間で、 五百七十六台のサーバーが、 初回起動テストに不合格でした。 最初の対策案は？ 検査員を二人増やす。 よくある話ですね。 このレッスンでは、 A3問題解決を学びます。 "
    "本当のギャップから実証済みの対策まで、 問題のストーリー全体を一枚で伝える方法です。 サーバー組立ラインの、 テスト技術者カルティクが、 初めてのA3を書く様子を追います。"
)
OUTRO_SCRIPT = (
    "では、 覚えておくことを三つ。 測れるギャップから始めます。 原因や解決策からではありません。 現場に行って見て、 すべての原因を証拠で証明します。 そして、 "
    "試行で証明されたことだけを標準化します。 今週のアクションです。 繰り返す問題を一つ選び、 その問題記述をA3用紙に書いてください。 レッスン完了、 お疲れさまでした。 次は、 "
    "バーンダウンチャートで、 作業の進みを時間で追う方法を学びます。"
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What an A3 Is",
        "points": [("Named after the A3 paper size", "A3という名前は"),
                   ("The whole problem story on one page", "問題のストーリー全体を"),
                   ("Define, find causes, test, sustain", "問題を定義し"),
                   ("Visual, and built as a team", "目で見てわかり")],
        "example": "Karthik's report said “operators are careless”. His manager handed back one blank A3 "
                   "sheet.",
        "example_cue": "報告書には",
        "script": "A3という名前は、 用紙のサイズから来ています。 問題のストーリー全体を、 一枚で伝えます。 問題を定義し、 本当の原因を見つけ、 対策を試し、 成果を維持します。 "
                  "目で見てわかり、 チームで作ります。 カルティクの最初のA3はこうでした。 報告書には、 作業者の不注意とありました。 上司はそれを、 白紙のA3用紙一枚と一緒に返しました。 "
                  "では、 本当の問題とは何でしょう？",
    },
    {
        "key": "p02", "num": 2, "title": "Problems Are Gaps",
        "points": [("A problem is a measurable gap", "問題とはギャップです"),
                   ("Don't jump from complaint to solution", "A3は"),
                   ("A gap can be measured and investigated", "ギャップは測れます")],
        "example": "“Operators are careless” is blame. “Boot failures rose to 4.8%” is a gap.",
        "example_cue": "二つの言い方を比べましょう",
        "script": "大事な考え方です。 問題とはギャップです。 今起きていることと、 必要な標準との差です。 A3は、 不満からいきなり解決策に飛ぶのを防ぎます。 二つの言い方を比べましょう。 "
                  "作業者が不注意だ、 は責任追及です。 起動不良が四・八パーセントに増えた。 これがギャップです。 ギャップは測れます。 調べることもできます。 あなたの現場では、 "
                  "どちらをよく聞きますか？",
    },
    {
        "key": "p03", "num": 3, "title": "Where A3 Fits: PDCA",
        "points": [("Problems that keep coming back", "繰り返し起きる問題に使います"),
                   ("Problems teams must solve together", "生産、 品質、 技術が一緒に解決すべき時に"),
                   ("Built on Plan · Do · Check · Act", "そして根本では、 PDCAに沿っています")],
        "example": "Karthik's boot failures: repeated, costly and cross-functional.",
        "example_cue": "カルティクの起動不良はぴったりです",
        "script": "A3はどこで使うのでしょう？ 繰り返し起きる問題に使います。 再発する不良、 設備停止、 欠品、 生産未達などが良い候補です。 生産、 品質、 技術が一緒に解決すべき時に、 "
                  "力を発揮します。 そして根本では、 PDCAに沿っています。 計画し、 小さく試行します。 結果を目標と比べて確認します。 そして標準化するか、 考え直して処置します。 "
                  "カルティクの起動不良はぴったりです。 では、 用紙には何を書きますか？",
    },
    {
        "key": "p04", "num": 4, "title": "Anatomy of an A3",
        "points": [("Left: background, current condition, target", "左側は"),
                   ("Root-cause analysis: why the gap exists", "根本原因分析は"),
                   ("Right: countermeasures, plan, follow-up", "右側は行動です"),
                   ("Each panel answers one question", "各欄が一つの問いに答えます")],
        "example": "Karthik's sheet: seven panels, one page, read left to right.",
        "example_cue": "カルティクの用紙は七つの欄で",
        "script": "用紙を思い浮かべてください。 左側は、 これまでの経緯です。 背景は、 なぜ今重要か。 現状は、 実際に何が起きているか。 目標は、 いつまでにどんな結果か。 根本原因分析は、 "
                  "なぜギャップがあるかを説明します。 右側は行動です。 対策、 計画、 フォローアップです。 各欄が一つの問いに答えます。 カルティクの用紙は七つの欄で、 左から右に読みます。 "
                  "それぞれの問いを言えますか？",
    },
    {
        "key": "p05", "num": 5, "title": "The Problem Statement",
        "points": [("Name the gap, never a cause", "良い問題記述は、 ギャップを示しますが"),
                   ("Line · product · period · measure", "ライン、 製品、 期間、 指標を示します"),
                   ("Clear denominator, same definitions", "分母は一つに明確にし"),
                   ("No blame, no solution", "責任追及も")],
        "example": "Line 2, last month: 4.8% of 12,000 servers failed first boot test, vs a 1.5% reference.",
        "example_cue": "カルティクの記述です",
        "script": "次は、 一番難しい欄です。 良い問題記述は、 ギャップを示しますが、 原因は決めつけません。 ライン、 製品、 期間、 指標を示します。 分母は一つに明確にし、 "
                  "定義をそろえます。 カルティクの記述です。 過去一か月、 ライン二の初回起動テスト不良は、 平均四・八パーセント。 基準は一・五で、 サーバー一万二千台分です。 何がないか、 "
                  "気づきましたか？ 責任追及も、 解決策もありません。",
    },
    {
        "key": "p06", "num": 6, "title": "Go and See: the 3G",
        "points": [("Gemba: the real place", "現場は本当の場所"),
                   ("Genbutsu: the real things", "現物は本当のもの"),
                   ("Genjitsu: the real facts", "現実は本当の事実")],
        "example": "7 of 10 failed servers at the bench: a memory module sitting slightly raised.",
        "example_cue": "カルティクは不良サーバー十台を",
        "script": "表計算を開く前に、 現場に行って見ます。 リーンでは3Gと呼びます。 現場は本当の場所。 テストステーションに立ちます。 現物は本当のもの。 不良サーバー、 治具、 "
                  "テストログです。 現実は本当の事実。 自分で確かめます。 カルティクは不良サーバー十台を、 作業台に並べました。 そのうち七台で、 メモリーモジュールが少し浮いていました。 "
                  "報告書でそれがわかったでしょうか？",
    },
    {
        "key": "p07", "num": 7, "title": "Data You Can Trust",
        "points": [("One clear definition", "良いデータは、 明確な定義から始まります"),
                   ("Count unique units: retests can't hide failures", "なぜ固有？"),
                   ("Check timestamps, serials, calibration", "タイムスタンプは正しく"),
                   ("Line log matches the MES", "テスターは校正済みか")],
        "example": "First-pass failure rate = unique servers failing their first valid test ÷ unique servers "
                   "tested.",
        "example_cue": "初回不良率は",
        "script": "良いデータは、 明確な定義から始まります。 カルティクのルールはシンプルでした。 初回不良率は、 最初の有効テストで不合格の固有サーバー数を、 "
                  "テストした固有サーバー数で割ったものです。 なぜ固有？ 再テストで不良が隠れたり、 一台を二回数えたりするからです。 次にデータ自体を確認します。 タイムスタンプは正しく、 "
                  "シリアル番号はすべて固有か？ テスターは校正済みか？ ラインの記録はMESと一致するか？ それで初めて、 グラフを信頼できます。",
    },
    {
        "key": "p08", "num": 8, "title": "Seeing the Gap",
        "points": [("Weekly trend: rising every week", "カルティクの週次推移は"),
                   ("About 400 extra failures", "四百台近く多いのです"),
                   ("Pareto: sort failures by mode", "次にパレート図で")],
        "example": "Memory not detected: 288 of 576 failures, half of the total.",
        "example_cue": "メモリー未検出が半分でした",
        "script": "グラフは何を示したでしょう？ カルティクの週次推移は、 毎週上がっていました。 四週目には、 五・五パーセントに達しました。 基準の率なら、 不良は約百八十台のはず。 "
                  "実際は五百七十六台。 四百台近く多いのです。 次にパレート図で、 不良モードごとに分けました。 メモリー未検出が半分でした。 ギャップは明確ですが、 原因の証明にはなりません。 "
                  "どこから始めますか？",
    },
    {
        "key": "p09", "num": 9, "title": "Target & Scope",
        "points": [("Target: 2% or less within 6 weeks", "カルティクの目標は明確でした"),
                   ("Guardrails: test time, retests, escapes", "歯止め指標も加えます"),
                   ("Scope: what's in, what's out", "次に範囲を決めます")],
        "example": "Out of scope: loosening the test limits to look better.",
        "example_cue": "テスト基準を緩めるのは対象外",
        "script": "次は、 実際に検証できる目標を決めます。 カルティクの目標は明確でした。 ライン二の初回起動テスト不良を、 六週間以内に二パーセント以下にする。 歯止め指標も加えます。 "
                  "テスト時間、 再テスト率、 流出不良などです。 ずるをして勝つのを防ぎます。 次に範囲を決めます。 ライン二のメモリー不良は対象。 テスト基準を緩めるのは対象外。 なぜ大事か、 "
                  "わかりますか？",
    },
    {
        "key": "p10", "num": 10, "title": "Exploring Causes: Ishikawa",
        "points": [("Think broadly first", "まず、 石川ダイアグラムで幅広く考えます"),
                   ("Six M's: people, machine, method…", "考えられる原因を"),
                   ("Every branch is a guess until checked", "どの枝も")],
        "example": "Is insertion trained? Has the chassis changed? Does latching vary by lot?",
        "example_cue": "カルティクのチームは",
        "script": "では、 なぜギャップがあるのでしょう？ まず、 石川ダイアグラムで幅広く考えます。 考えられる原因を、 六つのエムに分けます。 人、 機械、 方法、 材料、 測定、 環境です。 "
                  "カルティクのチームは、 それぞれで問いかけました。 挿入方法は教育されているか？ シャーシは変わったか？ モジュールの固定はロットで違うか？ でも注意してください。 どの枝も、 "
                  "確かめるまでは推測です。 では、 どう絞り込みますか？",
    },
    {
        "key": "p11", "num": 11, "title": "Root Cause: Five Whys",
        "points": [("Ask why, step by step", "次に、 なぜなぜで深掘りします"),
                   ("End at a process cause you can fix", "これは直せる工程の原因です"),
                   ("A chain isn't proof: test it", "でも、 連鎖は証明ではありません")],
        "example": "Root cause: work instructions weren't reviewed when the chassis changed.",
        "example_cue": "シャーシ変更時に、 作業指示書を見直さなかった",
        "script": "次に、 なぜなぜで深掘りします。 なぜサーバーが起動テストに落ちた？ メモリーモジュールが奥まで入っていなかった。 なぜ？ モジュールが下がり切る前に、 ラッチが閉じた。 "
                  "なぜ？ 新しいシャーシで、 まっすぐ押す余裕が減った。 なぜ方法を変えなかった？ シャーシ変更時に、 作業指示書を見直さなかった。 これは直せる工程の原因です。 でも、 "
                  "連鎖は証明ではありません。 カルティクが斜めに押すと、 毎回不良が出ました。",
    },
    {
        "key": "p12", "num": 12, "title": "Countermeasures & Containment",
        "points": [("Break the verified cause", "次は、 原因を断つ対策を選びます"),
                   ("Judge: effect, risk, cost, sustain", "それぞれを"),
                   ("Contain now, fix for good", "その間に、 封じ込めます")],
        "example": "Insertion guide · latch check · work-instruction review on every chassis change",
        "example_cue": "カルティクのチームは三つ選びました",
        "script": "次は、 原因を断つ対策を選びます。 カルティクのチームは三つ選びました。 モジュールをまっすぐ保つ挿入ガイド。 サーバーが工程を出る前のラッチ確認。 そして、 "
                  "シャーシ変更ごとの作業指示書の見直しです。 それぞれを、 効果、 リスク、 コスト、 維持しやすさで判断します。 その間に、 封じ込めます。 疑わしいサーバーは保留し、 "
                  "再確認しました。 封じ込めはお客様を守りますが、 対策ではありません。",
    },
    {
        "key": "p13", "num": 13, "title": "Plan & Owners",
        "points": [("One owner, a due date, evidence", "計画では、 行動ごとに担当者一人"),
                   ("Weeks 1–2: confirm cause, pilot", "テスト技術が一週目に原因を確認します"),
                   ("Weeks 3–4: update SOP, train every shift", "保全と生産が"),
                   ("Weeks 5–6: verify the results", "品質が五週目と六週目に結果を検証します")],
        "example": "Stuck? Escalate with the exact blocker and the decision you need.",
        "example_cue": "行き詰まったら？",
        "script": "担当者のいない行動は、 まず実行されません。 計画では、 行動ごとに担当者一人、 期限、 証拠を決めます。 テスト技術が一週目に原因を確認します。 "
                  "工程技術が二週目に挿入ガイドを試行します。 保全と生産が、 四週目までにSOPを更新し、 全シフトを教育します。 品質が五週目と六週目に結果を検証します。 行き詰まったら？ "
                  "具体的な障害を示して、 上に相談します。 では、 効果はどうやってわかりますか？",
    },
    {
        "key": "p14", "num": 14, "title": "Pilot & Check",
        "points": [("Same product mix as the baseline", "基準と同じ製品構成で試しました"),
                   ("4.8% down to 1.6%: target met", "不良は一・六パーセントに下がりました"),
                   ("Guardrails checked too", "でも、 歯止め指標も確認しました"),
                   ("Missed? Revisit the cause, not the target", "もし違えば")],
        "example": "Pilot: 48 failures in 3,000 servers = 1.6%.",
        "example_cue": "カルティクは三千台のサーバーで",
        "script": "試行は実験で、 発表ではありません。 カルティクは三千台のサーバーで、 基準と同じ製品構成で試しました。 不良は一・六パーセントに下がりました。 目標達成です。 でも、 "
                  "歯止め指標も確認しました。 テスト時間は安定し、 他の不良モードも増えませんでした。 全シフトで続いたか？ はい。 もし違えば、 原因を見直します。 "
                  "黙って目標を変えてはいけません。",
    },
    {
        "key": "p15", "num": 15, "title": "Sustain & Your 30-Day A3",
        "points": [("Update SOP, checklist, training", "SOP、 チェックリスト、 教育を更新します"),
                   ("Shift-start check; review at 30/60/90 days", "毎シフトの開始時にラッチ確認を加え"),
                   ("Copy only to lines that truly match", "他のラインへの展開は"),
                   ("Your own A3 in 30 days", "さあ、 あなたの番です")],
        "example": "Days 1–5: one real problem, baseline at the gemba. Day 20: causes and pilot. Day 30: "
                   "present your A3.",
        "example_cue": "最初の五日で",
        "script": "最後に、 新しいやり方を普段のやり方にします。 SOP、 チェックリスト、 教育を更新します。 毎シフトの開始時にラッチ確認を加え、 三十日、 六十日、 "
                  "九十日で推移を見直します。 他のラインへの展開は、 本当に条件が同じか確認してから。 さあ、 あなたの番です。 最初の五日で、 本当の問題を一つ選び、 "
                  "現場で基準値を確認します。 二十日目までに、 原因を検証し、 試行します。 三十日目までに、 A3を発表します。",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "A3 paper size", "icon": "label", "with": 0},
        {"label": "One-page story", "icon": "clipboard", "with": 1},
        {"label": "Causes, tests, results", "icon": "search", "with": 2},
        {"label": "Built as a team", "icon": "person", "with": 3}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "“Operators are careless”", "sub": "Karthik's first report", "icon": "cross", "tone": "bad", "with": "example"},
            {"label": "One blank A3 sheet", "sub": "His manager's answer", "icon": "clipboard", "tone": "good", "with": "example"}]}},
    "p02": {"type": "versus", "items": [
        {"label": "Blame", "sub": "“Operators are careless”", "icon": "person", "tone": "bad", "with": "example"},
        {"label": "Gap", "sub": "Boot failures up to 4.8%", "icon": "chartUp", "tone": "good", "with": "example"}]},
    "p03": {"type": "icons", "items": [
        {"label": "Repeated defects", "icon": "warning", "with": 0},
        {"label": "Downtime, shortages", "icon": "clock", "with": 0},
        {"label": "Cross-functional", "icon": "person", "with": 1}],
        "then": {"type": "flow", "with": 2, "items": [
            {"label": "Plan", "icon": "clipboard", "with": 2},
            {"label": "Do", "sub": "Small pilot", "icon": "wrench", "with": 2},
            {"label": "Check", "sub": "Against target", "icon": "search", "with": 2},
            {"label": "Act", "sub": "Standardize", "icon": "check", "tone": "good", "with": 2}]}},
    "p04": {"type": "doc", "items": [
        {"label": "Background · why now", "icon": "label", "with": 0},
        {"label": "Current condition · target", "icon": "chartUp", "with": 0},
        {"label": "Root cause · why the gap", "icon": "search", "with": 1},
        {"label": "Countermeasures · plan", "icon": "wrench", "with": 2},
        {"label": "Follow-up · did it work?", "icon": "check", "with": 2}]},
    "p05": {"type": "versus", "items": [
        {"label": "Weak", "sub": "“Quality is poor everywhere”", "icon": "cross", "tone": "bad", "with": 0},
        {"label": "Precise", "sub": "Line 2 · last month · 4.8% vs 1.5%", "icon": "check", "tone": "good", "with": "example"}]},
    "p06": {"type": "icons", "items": [
        {"label": "Gemba", "sub": "Real place", "icon": "walk", "with": 0},
        {"label": "Genbutsu", "sub": "Real things", "icon": "chip", "with": 1},
        {"label": "Genjitsu", "sub": "Real facts", "icon": "search", "with": 2}],
        "then": {"type": "stat", "value": 7, "suffix": " / 10", "icon": "chip", "label": "failed servers on the bench",
                 "unit": "a memory module sitting slightly raised", "with": "example"}},
    "p07": {"type": "flow", "items": [
        {"label": "Clear definition", "icon": "clipboard", "with": 0},
        {"label": "Unique servers", "icon": "count", "with": 1},
        {"label": "Timestamps, serials", "icon": "barcode", "with": 2},
        {"label": "Log matches MES", "icon": "check", "tone": "good", "with": 3}]},
    "p08": {"type": "bars", "label": "", "note": "First boot-test failures per 1,000 servers, by week", "items": [
        {"label": "W1", "value": 41, "with": 0},
        {"label": "W2", "value": 46, "with": 0},
        {"label": "W3", "value": 50, "with": 0},
        {"label": "W4", "value": 55, "tone": "bad", "with": 0}],
        "then": {"type": "bars", "label": "", "note": "Failure modes: 576 first-pass failures", "with": 2, "items": [
            {"label": "Memory", "value": 288, "tone": "bad", "with": 2},
            {"label": "Fan", "value": 144, "with": 2},
            {"label": "Network", "value": 86, "with": 2},
            {"label": "Other", "value": 58, "with": 2}]}},
    "p09": {"type": "icons", "items": [
        {"label": "Target", "sub": "≤ 2% in 6 weeks", "icon": "pin", "tone": "good", "with": 0},
        {"label": "Guardrails", "sub": "Test time, retests, escapes", "icon": "shield", "with": 1}],
        "then": {"type": "versus", "with": 2, "items": [
            {"label": "Out of scope", "sub": "Loosening test limits", "icon": "cross", "tone": "bad", "with": 2},
            {"label": "In scope", "sub": "Memory failures, Line 2", "icon": "check", "tone": "good", "with": 2}]}},
    "p10": {"type": "icons", "items": [
        {"label": "People", "icon": "person", "with": 1},
        {"label": "Machine", "icon": "gear", "with": 1},
        {"label": "Method", "icon": "clipboard", "with": 1},
        {"label": "Material", "icon": "box", "with": 1},
        {"label": "Measurement", "icon": "scale", "with": 1},
        {"label": "Environment", "icon": "wave", "with": 1}]},
    "p11": {"type": "steps", "items": [
        {"label": "Module not fully seated", "with": 0},
        {"label": "Latch closed too early", "with": 0},
        {"label": "Less room in new chassis", "with": 0},
        {"label": "Instructions not reviewed", "with": "example"}],
        "then": {"type": "stat", "value": 100, "suffix": "%", "icon": "test", "label": "fault reproduced",
                 "unit": "pressing modules at an angle", "with": 2}},
    "p12": {"type": "flow", "items": [
        {"label": "Insertion guide", "icon": "shape", "with": "example"},
        {"label": "Latch check", "icon": "sensor", "with": "example"},
        {"label": "Review on chassis change", "icon": "clipboard", "tone": "good", "with": "example"}],
        "then": {"type": "flow", "with": 2, "items": [
            {"label": "Containment", "sub": "Protects the customer now", "icon": "lock", "with": 2},
            {"label": "Countermeasure", "sub": "Removes the cause for good", "icon": "key", "tone": "good", "with": 2}]}},
    "p13": {"type": "timeline", "items": [
        {"label": "Confirm cause, pilot", "sub": "Weeks 1–2", "icon": "test", "with": 1},
        {"label": "Update SOP, train", "sub": "Weeks 3–4", "icon": "clipboard", "with": 2},
        {"label": "Verify results", "sub": "Weeks 5–6", "icon": "check", "tone": "good", "with": 3}]},
    "p14": {"type": "compare", "before": {"label": "Baseline", "value": 4.8}, "after": {"label": "Pilot", "value": 1.6},
            "decimals": 1, "suffix": "%", "unit": "servers failing first boot test",
            "note": "Target ≤ 2%: met", "with": 1},
    "p15": {"type": "timeline", "items": [
        {"label": "One real problem, baseline", "sub": "Days 1–5", "icon": "walk", "with": "example"},
        {"label": "Causes and pilot", "sub": "By day 20", "icon": "search", "with": "example"},
        {"label": "Present your A3", "sub": "Day 30", "icon": "clipboard", "tone": "good", "with": "example"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "Which is the best A3 problem statement?",
        "options": ["Operators are careless when fitting memory",
                    "Line 2 first boot-test failures averaged 4.8% vs 1.5% over 4 weeks",
                    "We need two more inspectors at test"],
        "correct": 1,
        "explanation": "It names the line, period and measure, with a reference, and claims no cause. The others "
                       "are a blame and a solution.",
        "q_script": "確認です。 A3の問題記述として、 一番良いのはどれですか？ 少し考えてください。",
        "a_script": "二番目です。 ライン、 期間、 指標を示し、 原因を決めつけていません。 他は、 責任追及と解決策です。",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "Karthik's pilot meets the target, but the retest rate doubles. What should he do?",
        "options": ["Standardize anyway: the target is met",
                    "Investigate the guardrail before standardizing",
                    "Raise the target to 3% to be safe"],
        "correct": 1,
        "explanation": "A guardrail moved, so the change may be hiding failures in retests instead of removing "
                       "them. Understand it before you standardize.",
        "q_script": "もう一問、 今度は場面です。 カルティクの試行は目標を達成しましたが、 再テスト率が倍になりました。 どうすべきでしょう？ 考えてみてください。",
        "a_script": "標準化する前に調べます。 歯止め指標が動いたので、 対策は不良をなくすのではなく、 隠しているのかもしれません。",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
