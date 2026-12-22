"""qrqc in Japanese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Japanese neural female voice (ja-JP-NanamiNeural).

  bash tools/build_hindi.sh qrqc_ja --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "qr_ja"
NAME = "qrqc_ja"
LANG = "ja"
VOICE = "ja-JP-NanamiNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Japanese script for the voice. Longest first.
SPOKEN = {
    "Root Cause Analysis": "根本原因分析",
    "QRQC": "QRQC",
    "FMEA": "FMEA",
    "5W2H": "5W2H",
    "MES": "MES",
    "SKU": "SKU",
    "SOP": "SOP",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "十時です。 カメラのピント検査で不良が出始めます。 誰かがテスターをリセットし、 ラインは続行します。 昼には一シフト分の疑わしいカメラが、 倉庫へ向かいます。 "
    "よくある話ですね。 このレッスンでは、 QRQC、 迅速対応品質管理を学びます。 数分で対応し、 お客様を守り、 真の原因も探す方法です。 カメラ工場の品質リーダー、 "
    "ファルハンを追います。"
)
OUTRO_SCRIPT = (
    "覚えておくことは三つです。 素早く対応し、 でも証拠に基づくこと。 まず封じ込め、 疑わしい品をすべて照合すること。 そして実生産で対策が証明されたときだけ、 完了にすること。 "
    "今週の行動です。 重大な不良一つで、 最初の三十分の対応計画を、 書き出しましょう。 このレッスンの完了、 お疲れさまでした。 次は根本原因分析を、 さらに深く学びます。"
)

# Each page: title, 2-5 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What QRQC Is",
        "points": [("Detect it and make it visible", "まず検出し"),
                   ("Contain it to protect the customer", "次に封じ込めて"),
                   ("Find the cause with facts, prove the fix", "そして事実で原因を見つけ"),
                   ("Speed never replaces evidence", "スピードは大切ですが")],
        "example": "Line 4: QRQC starts by isolating the work order — not by resetting the tester.",
        "example_cue": "ファルハンの四号ラインでは",
        "script": "基本の考え方です。 QRQCは、 迅速対応品質管理の略です。 規律ある問題対応の方法です。 まず検出し、 見える化します。 次に封じ込めて、 お客様を守ります。 "
                  "そして事実で原因を見つけ、 対策を証明します。 スピードは大切ですが、 証拠に代わりません。 ファルハンの四号ラインでは、 QRQCは作業指示の隔離から始まります。 "
                  "リセットからではありません。 その背景は何でしょう？",
    },
    {
        "key": "p02", "num": 2, "title": "Core Principles",
        "points": [("Real place, real parts", "現地に行き"),
                   ("Verified facts, never blame", "確かな事実を使うこと"),
                   ("React at once to customer or safety risk", "すぐ対応すること"),
                   ("Containment ≠ permanent fix", "そして一時的な封じ込めと")],
        "example": "Farhan's huddle starts with the failed camera on the table, next to its records.",
        "example_cue": "ファルハンの打ち合わせは",
        "script": "QRQCは、 自動車部品業界で生まれました。 基本の原則があります。 現地に行き、 実物を見ること。 意見や責めではなく、 確かな事実を使うこと。 お客様や安全のリスクには、 "
                  "すぐ対応すること。 そして一時的な封じ込めと、 恒久対策を分けること。 ファルハンの打ち合わせは、 机の不良カメラと記録から始まります。 あなたなら何を置きますか？",
    },
    {
        "key": "p03", "num": 3, "title": "Three Escalation Levels",
        "points": [("Level 1: line or shift reacts", "レベル一では"),
                   ("Level 2: cross-functional team", "レベル二では"),
                   ("Level 3: plant leaders, customer", "レベル三では"),
                   ("Escalate at once: safety, repeat escape", "すぐにエスカレーションします")],
        "example": "Your site sets the escalation timings, based on risk.",
        "example_cue": "時間の目安は",
        "script": "良いQRQCは三段階です。 レベル一では、 ラインやシフトが検出し、 止めるか分けて、 証拠を記録します。 レベル二では、 部門横断チームが調査し、 対策します。 "
                  "レベル三では、 工場幹部が資源を足すか、 お客様と話します。 安全や再流出なら、 すぐにエスカレーションします。 時間の目安は、 各拠点がリスクで決めます。 では最初の数分は、 "
                  "何をしますか？",
    },
    {
        "key": "p04", "num": 4, "title": "The First 30 Minutes",
        "points": [("0–5 min: detect, find station & lot, isolate", "最初の五分で検出し"),
                   ("Then: tell lead & Quality, keep samples", "次にシフトリーダーと品質部門に伝え"),
                   ("Then: find the last known good point", "それから最後の良品の時点を探します"),
                   ("By 30 min: quarantine, record, assign", "三十分までに")],
        "example": "Never restart a critical process on a verbal okay.",
        "example_cue": "口頭の了解で再開してはいけません",
        "script": "最初の三十分が肝心です。 最初の五分で検出し、 工程とロットを特定し、 流れを止めるか隔離します。 次にシフトリーダーと品質部門に伝え、 不良品と良品のサンプルを残します。 "
                  "それから最後の良品の時点を探します。 三十分までに、 疑わしい在庫を隔離し、 数量と担当者を記録します。 重要工程は、 口頭の了解で再開してはいけません。 "
                  "最初に誰へ連絡しますか？",
    },
    {
        "key": "p05", "num": 5, "title": "5W2H: Define the Problem",
        "points": [("What, where, when, who", "何がどこでいつ失敗し"),
                   ("How detected, how many", "どう検出され"),
                   ("Confirmed rejects vs suspect population", "確定した不良と")],
        "example": "Line 4: 24 of 800 cameras failed focus between 10:00 and noon, right after a lens "
                   "fixture changeover.",
        "example_cue": "四号ラインでは",
        "script": "鋭い問題記述で、 的外れを防ぎます。 5W2Hを使います。 何がどこでいつ失敗し、 誰が見て、 どう検出され、 何個なのか。 確定した不良と、 疑わしい母集団を分けます。 "
                  "ファルハンの記述です。 四号ラインでは、 その朝カメラ八百台中二十四台が、 ピント不良でした。 レンズ治具の切り替え直後からです。 もう手がかりが見えますね。 でもまず、 "
                  "疑わしい品はどうするのでしょう？",
    },
    {
        "key": "p06", "num": 6, "title": "Containment & Reconciliation",
        "points": [("Find the suspect scope", "疑わしい範囲を特定します"),
                   ("Hold it: physically and in the system", "その在庫を"),
                   ("Screen based on risk", "リスクに応じて選別します"),
                   ("Reconcile every unit", "そして全数を照合します")],
        "example": "2,000 suspect cameras: screened good + failed + waiting must add up exactly. No unit may "
                   "disappear.",
        "example_cue": "ファルハンの疑わしいカメラは",
        "script": "封じ込めは防壁で、 治療ではありません。 シリアル、 作業指示、 シフトで、 疑わしい範囲を特定します。 その在庫を、 現品とシステムで保留します。 リスクに応じて選別します。 "
                  "そして全数を照合します。 ファルハンの疑わしいカメラは、 二千台でした。 大半は良品、 一部は不良、 残りは未選別でした。 数は正確な一致が必要です。 "
                  "一台も消えてはいけません。 これをどこで管理しますか？",
    },
    {
        "key": "p07", "num": 7, "title": "The QRQC Board & Huddle",
        "points": [("Risk, containment, cause, action, owner, date", "各問題には"),
                   ("Red open · amber verifying · green proven", "未完了は赤"),
                   ("Bring real samples and trend charts", "実物のサンプルと傾向グラフを持参します"),
                   ("Nothing 'done' without proof", "そして会議の芝居に注意します")],
        "example": "Farhan's 15-minute huddle: new problems, then containment, then actions and escalations.",
        "example_cue": "ファルハンは毎シフト",
        "script": "QRQCボードは管制塔です。 各問題には、 リスクと封じ込め、 原因と対策、 担当と期限を示します。 未完了は赤、 検証中は黄、 緑は完了証明後だけです。 "
                  "ファルハンは毎シフト、 ボード前で十五分の打ち合わせをします。 新しい問題、 封じ込め、 対策とエスカレーションの順です。 実物のサンプルと傾向グラフを持参します。 "
                  "そして会議の芝居に注意します。 証拠なしの完了はありませんか？",
    },
    {
        "key": "p08", "num": 8, "title": "Root Cause with Evidence",
        "points": [("Five whys = a hypothesis, not proof", "五回のなぜの連鎖は仮説で"),
                   ("Reproduce the failure safely", "できれば安全に不良を再現します"),
                   ("Brainstorm across the 6M", "幅広く原因を出し合います"),
                   ("Happened · escaped · system allowed", "三つの原因を探します")],
        "example": "A fishbone alone isn't enough: each competing idea has to be tested.",
        "example_cue": "競合する仮説を検証します",
        "script": "次は証拠で根本原因を探します。 五回のなぜの連鎖は仮説で、 証明ではありません。 できれば安全に不良を再現します。 幅広く原因を出し合います。 人と機械、 方法と材料、 "
                  "測定と環境です。 競合する仮説を検証します。 三つの原因を探します。 なぜ起きたか、 なぜ流出したか、 両方を許した仕組みです。 特性要因図だけでは、 "
                  "なぜ足りないかわかりますか？",
    },
    {
        "key": "p09", "num": 9, "title": "Corrective Action & Change Control",
        "points": [("Fix how it happened and how it escaped", "発生と流出の両方に取り組みます"),
                   ("Engineered controls over reminders", "設計による対策を選びます"),
                   ("Check cycle time, safety, false rejects", "誤判定への影響を確認します"),
                   ("Update FMEA, SOP, training", "そしてFMEAを更新し")],
        "example": "A verbal 'check the fixture' became a scan: each fixture linked to its approved recipe.",
        "example_cue": "ファルハンのラインでは",
        "script": "確認した原因を、 一つずつ直します。 発生と流出の両方に取り組みます。 注意喚起より、 キー付き治具やスキャン連動など、 設計による対策を選びます。 サイクルタイムと安全、 "
                  "誤判定への影響を確認します。 そしてFMEAを更新し、 SOPと教育も直します。 ファルハンのラインでは、 治具確認の口頭指示が、 スキャンになりました。 今は各治具が、 "
                  "承認レシピに紐づいています。 いつ完了できますか？",
    },
    {
        "key": "p10", "num": 10, "title": "Closure Criteria",
        "points": [("Installed ≠ proven", "対策の導入は"),
                   ("Challenge: good, bad, borderline parts", "既知の良品と不良品"),
                   ("Across shifts, models, changeovers", "シフトや機種"),
                   ("Every suspect unit decided, then sign-off", "疑わしい品すべてに")],
        "example": "Farhan's rule: ten production days with no repeat before the board turns green.",
        "example_cue": "ファルハンは",
        "script": "ここが落とし穴です。 対策の導入は、 証明とは違います。 完了には、 既知の良品と不良品、 境界品で試します。 シフトや機種、 切り替えをまたいで確認します。 一定期間、 "
                  "再発と歩留まりを追います。 疑わしい品すべてに、 判定を出します。 そして品質部門と担当者が承認します。 ファルハンは、 再発なしで生産十日を待ちます。 その時初めて、 "
                  "ボードが緑になります。 これをどう測りますか？",
    },
    {
        "key": "p11", "num": 11, "title": "QRQC KPIs",
        "points": [("Response time: detection → containment", "応答時間は"),
                   ("Containment coverage %", "封じ込め率は"),
                   ("First pass yield and defect rate", "初回合格率と不良率を追います"),
                   ("On-time action closure", "そして対策の期限内完了を測ります")],
        "example": "95% of suspect units found = not done: 5% are still out there.",
        "example_cue": "疑わしい品の九十五パーセントを見つけても",
        "script": "バランスの取れた指標を使います。 応答時間は、 検出から最初の有効な封じ込めまでです。 封じ込め率は、 把握できた疑わしい品の割合です。 初回合格率と不良率を追います。 "
                  "そして対策の期限内完了を測ります。 ここで微妙な点です。 疑わしい品の九十五パーセントを見つけても、 終わりではありません。 五パーセントはまだ外にあります。 "
                  "ファルハンの事例に進みますか？",
    },
    {
        "key": "p12", "num": 12, "title": "Case Study: Focus Failure",
        "points": [("24 of 800 fail focus vs < 0.5% normal", "切り替え後"),
                   ("Hold work order + output since last good setup", "ファルハンは作業指示と"),
                   ("Compare fixture, recipe, focus trend", "チームは治具記録"),
                   ("Test the recipe hypothesis", "チームの仮説は")],
        "example": "The wrong focus recipe reproduced the failure on controlled samples. Only then was it "
                   "called the cause.",
        "example_cue": "そこで管理サンプルで試すと",
        "script": "全体の流れです。 切り替え後、 カメラ八百台中二十四台が、 ピント不良でした。 通常の率は半パーセント未満でした。 ファルハンは作業指示と、 "
                  "最後の良い設定以降の全数を保留しました。 チームは治具記録、 レシピの版、 ピントの傾向を比べました。 チームの仮説は、 ピントレシピの間違いでした。 "
                  "そこで管理サンプルで試すと、 不良が再現しました。 それで初めて、 原因と認めました。 あなたのチームは、 待てたでしょうか？",
    },
    {
        "key": "p13", "num": 13, "title": "Case Study: Label Mismatch",
        "points": [("Carton label ≠ device inside", "ビデオレコーダーの箱に"),
                   ("Hold the pallet, match every serial", "チームはパレットを保留し"),
                   ("Trace scans and printer jobs", "それから"),
                   ("Force serial-to-SKU match, log bypasses", "そこで対策として")],
        "example": "Root cause: the MES match was switched off during a printer fault, and nobody logged it.",
        "example_cue": "プリンター故障中に",
        "script": "二つ目は梱包の事例です。 ビデオレコーダーの箱に、 違うSKUが出ていました。 中身は正常でした。 でもお客様には違う品が届きます。 チームはパレットを保留し、 "
                  "全シリアルをラベルと照合しました。 それから、 スキャンと印刷履歴を追いました。 プリンター故障中に、 MES照合が切られていたのです。 記録もありませんでした。 "
                  "そこで対策として、 印刷前にシリアルとSKUの照合を必須にし、 迂回も全て記録します。 そこまで調べますか？",
    },
    {
        "key": "p14", "num": 14, "title": "90-Day Deployment",
        "points": [("Pilot one high-risk area first", "まず高リスクの一区域で試行し"),
                   ("Days 1–30: triggers, levels, board", "最初の三十日で"),
                   ("Days 31–60: train leaders, run huddles", "次の三十日で"),
                   ("Days 61–90: audit, link to FMEA, expand", "最後の三十日で")],
        "example": "Roll out QRQC like an operating system, not a standalone form.",
        "example_cue": "QRQCは単独の書式ではなく",
        "script": "QRQCは単独の書式ではなく、 運用の仕組みとして展開します。 まず高リスクの一区域で試行し、 方法を安定させます。 最初の三十日で、 トリガーとレベル、 ボードを決めます。 "
                  "次の三十日で、 ライン長を教育し、 打ち合わせを始めます。 最後の三十日で、 対策を監査し、 FMEAと結びつけ、 他ラインへ広げます。 誰が何を担当しますか？",
    },
    {
        "key": "p15", "num": 15, "title": "The Issue Record & Roles",
        "points": [("Plant head sponsors", "工場長がスポンサーです"),
                   ("Quality owns the method", "品質部門が方法を担当します"),
                   ("Production owns the reaction", "生産は初期対応を担当します"),
                   ("Engineering owns the technical fixes", "技術部門は技術的な対策を担当します"),
                   ("One record for every issue", "問題ごとに記録を一つにします")],
        "example": "The test: could someone rebuild the whole event from your record alone?",
        "example_cue": "誰かが事象全体を再現できますか",
        "script": "工場長がスポンサーです。 品質部門が方法を担当します。 生産は初期対応を担当します。 技術部門は技術的な対策を担当します。 問題ごとに記録を一つにします。 そこには問題と写真、 "
                  "疑わしい期間が入ります。 封じ込めと照合、 原因と対策、 そして証拠も入ります。 ここでテストです。 この記録だけで、 誰かが事象全体を再現できますか？ 素早く対応し、 "
                  "必ず証拠で完了させましょう。",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "flow", "items": [
        {"label": "Detect, make it visible", "icon": "sensor", "with": 0},
        {"label": "Contain: protect the customer", "icon": "lock", "with": 1},
        {"label": "Cause with facts, prove the fix", "icon": "search", "tone": "good", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Reset the tester", "sub": "and run on", "icon": "power"},
            {"label": "Isolate the work order", "sub": "QRQC starts here", "icon": "lock"}]}},
    "p02": {"type": "icons", "items": [
        {"label": "Real place, real parts", "icon": "walk"}, {"label": "Facts, never blame", "icon": "search"},
        {"label": "React at once", "icon": "warning"}, {"label": "Containment is not the fix", "icon": "lock"}]},
    "p03": {"type": "flow", "items": [
        {"label": "Level 1: line or shift", "sub": "Stop, segregate, log", "icon": "person", "with": 0},
        {"label": "Level 2: cross-functional team", "sub": "Investigate and act", "icon": "gear", "with": 1},
        {"label": "Level 3: plant leaders", "sub": "Resources, the customer", "icon": "shield", "with": 2}]},
    "p04": {"type": "timeline", "items": [
        {"label": "Detect, find station and lot, isolate", "sub": "0–5", "span": 5, "icon": "sensor"},
        {"label": "Tell the lead and Quality, keep samples", "sub": "Next", "span": 8, "icon": "person"},
        {"label": "Find the last known good point", "sub": "Then", "span": 7, "icon": "search"},
        {"label": "Quarantine, record, assign", "sub": "By 30", "span": 10, "icon": "lock"}]},
    "p05": {"type": "icons", "items": [
        {"label": "What, where, when, who", "icon": "search", "with": 0},
        {"label": "How detected, how many", "icon": "count", "with": 1},
        {"label": "Rejects vs suspects", "icon": "stack", "with": 2}],
        "then": {"type": "stat", "value": 24, "suffix": " / 800", "icon": "camera", "label": "cameras failed focus",
                 "unit": "10:00 to noon, right after a lens fixture changeover", "with": "example"}},
    "p06": {"type": "icons", "items": [
        {"label": "Find the scope", "icon": "search"}, {"label": "Hold it", "icon": "lock"},
        {"label": "Screen by risk", "icon": "test"}, {"label": "Reconcile", "icon": "count"}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "2,000 suspect cameras", "icon": "stack", "with": "example"},
            {"label": "Good + failed + waiting", "icon": "count", "with": "example"},
            {"label": "= 2,000: none missing", "icon": "check", "tone": "good", "with": "example"}]}},
    "p07": {"type": "icons", "items": [
        {"label": "Open", "icon": "warning", "tone": "bad", "with": 1},
        {"label": "Verifying", "icon": "clock", "with": 1},
        {"label": "Proven", "sub": "Only then: green", "icon": "check", "tone": "good", "with": 1}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "New problems", "icon": "warning", "with": "example"},
            {"label": "Containment", "icon": "lock", "with": "example"},
            {"label": "Actions, escalations", "icon": "sequence", "with": "example"}]}},
    "p08": {"type": "icons", "items": [
        {"label": "People", "icon": "person", "with": 2}, {"label": "Machine", "icon": "gear", "with": 2},
        {"label": "Method", "icon": "clipboard", "with": 2}, {"label": "Material", "icon": "box", "with": 2},
        {"label": "Measurement", "icon": "scale", "with": 2}, {"label": "Environment", "icon": "wave", "with": 2}]},
    "p09": {"type": "icons", "items": [
        {"label": "Happened + escaped", "icon": "search"}, {"label": "Engineered controls", "icon": "key"},
        {"label": "Cycle time, safety", "icon": "clock"}, {"label": "FMEA, SOP, training", "icon": "clipboard"}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "“Check the fixture”", "sub": "A verbal reminder", "icon": "person"},
            {"label": "Fixture scan", "sub": "Linked to its approved recipe", "icon": "barcode"}]}},
    "p10": {"type": "icons", "items": [
        {"label": "Installed is not proven", "icon": "cross", "tone": "bad"}, {"label": "Challenge it", "icon": "test"},
        {"label": "Across shifts, models", "icon": "sequence"}, {"label": "Every unit decided", "icon": "check"}],
        "then": {"type": "stat", "value": 10, "suffix": " days", "icon": "calendar", "label": "of production with no repeat",
                 "unit": "before the board turns green", "with": "example"}},
    "p11": {"type": "icons", "items": [
        {"label": "Response time", "icon": "clock"}, {"label": "Containment coverage", "icon": "count"},
        {"label": "Yield, defect rate", "icon": "chartUp"}, {"label": "On-time closure", "icon": "calendar"}],
        "then": {"type": "stat", "value": 5, "suffix": "%", "icon": "warning", "label": "of suspect units still out there",
                 "unit": "Finding 95% is not done", "with": "example"}},
    "p12": {"type": "flow", "items": [
        {"label": "24 of 800 fail focus", "sub": "Normal: under 0.5%", "icon": "camera", "tone": "bad", "with": 0},
        {"label": "Hold since the last good setup", "icon": "lock", "with": 1},
        {"label": "Compare fixture, recipe, trend", "icon": "search", "with": 2},
        {"label": "Wrong recipe reproduced it", "sub": "Only then: the cause", "icon": "test", "tone": "good", "with": "example"}]},
    "p13": {"type": "flow", "items": [
        {"label": "Carton label ≠ device", "icon": "label", "tone": "bad", "with": 0},
        {"label": "Hold the pallet, match serials", "icon": "lock", "with": 1},
        {"label": "MES match switched off", "sub": "During a printer fault, not logged", "icon": "warning", "tone": "bad", "with": "example"},
        {"label": "Forced serial-to-SKU match", "sub": "Every bypass logged", "icon": "barcode", "tone": "good", "with": 3}]},
    "p14": {"type": "timeline", "items": [
        {"label": "Triggers, levels, board", "sub": "Days 1–30", "icon": "clipboard", "with": 1},
        {"label": "Train leaders, run huddles", "sub": "31–60", "icon": "person", "with": 2},
        {"label": "Audit, link to FMEA, expand", "sub": "61–90", "icon": "chartUp", "with": 3}]},
    "p15": {"type": "icons", "items": [
        {"label": "Plant head", "sub": "Sponsors", "icon": "person"}, {"label": "Quality", "sub": "The method", "icon": "shield"},
        {"label": "Production", "sub": "The reaction", "icon": "wrench"}, {"label": "Engineering", "sub": "The fixes", "icon": "gear"},
        {"label": "One record", "sub": "Every issue", "icon": "clipboard"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p07",
        "question": "1,900 of 2,000 suspect units have been found and screened. Is containment complete?",
        "options": ["Yes — 95% is good enough", "No — 100 suspect units are still unaccounted for",
                    "Yes, if the fix is installed"],
        "correct": 1,
        "explanation": "Containment coverage of 95% means 5% of the suspect population is still out there. "
                       "Containment is complete only when every unit is accounted for.",
        "q_script": "クイックチェックです。 疑わしい二千台のうち、 千九百台が見つかり、 選別されました。 封じ込めは完了ですか？ 数秒考えてください。",
        "a_script": "違います。 疑わしい百台が、 まだ把握できていません。 全台が見つかって初めて、 封じ込めは完了です。",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "Focus failures jump at test right after a fixture changeover. The tester is reset and "
                    "passes. What should happen FIRST?",
        "options": ["Keep running — the tester passed", "Isolate units since the last good setup and record the evidence",
                    "Change the fixture back and say nothing", "Wait for the end-of-day meeting"],
        "correct": 1,
        "explanation": "Protect the customer first: hold everything since the last verified setup, keep samples "
                       "and records, then investigate. Resetting the tester hides the abnormality.",
        "q_script": "もう一問、 場面問題です。 治具の切り替え直後に、 ピント不良が急増します。 テスターをリセットすると、 合格します。 まず何をすべきでしょう？ 考えてみてください。",
        "a_script": "最後の良い設定以降の全数を隔離し、 証拠を記録します。 それから調査します。 テスターのリセットは、 問題を隠すだけです。",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
