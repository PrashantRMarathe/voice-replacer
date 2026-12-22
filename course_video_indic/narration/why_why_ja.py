"""why_why in Japanese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Japanese neural female voice (ja-JP-NanamiNeural).

  bash tools/build_hindi.sh why_why_ja --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "ww_ja"
NAME = "why_why_ja"
LANG = "ja"
VOICE = "ja-JP-NanamiNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Japanese script for the voice. Longest first.
SPOKEN = {
    "X-Matrix": "Xマトリックス",
    "Why-Why": "なぜなぜ",
    "Pareto": "パレート",
    "Gemba": "現場",
    "5W2H": "5W2H",
    "FMEA": "FMEA",
    "HDMI": "HDMI",
    "SOP": "SOP",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "最終検査で、 スマホ二十一台が充電不良になりました。 すぐに出た答えは、 作業者のミスです。 二日後にまた起きました。 よくある話ですね。 このレッスンでは、 "
    "なぜなぜ分析を学びます。 五つのなぜとも呼ばれます。 簡単な答えの先を掘り、 証明して管理できる原因に、 たどり着く方法です。 携帯電話ラインの品質エンジニア、 "
    "ネハの取り組みを追います。"
)
OUTRO_SCRIPT = (
    "覚えておくことは三つです。 明確な問題から始め、 まずお客様を守ります。 すべてのなぜを証拠で支え、 根本原因と呼ぶ前に検証します。 そして発生と流出の、 "
    "両方の理由を直します。 今週の課題です。 繰り返す不良を一つ選び、 5W2Hで記述してください。 レッスン完了、 お疲れさまでした。 次はXマトリックスです。 "
    "戦略を行動につなげます。"
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Why-Why Is",
        "points": [("Ask why, again and again, with facts", "なぜなぜ分析とは"),
                   ("Five isn't a rule", "五回は決まりではありません"),
                   ("Stop at a cause you can prove & control", "証明して管理できる原因に着いたら")],
        "example": "Charging failure is the symptom: connector seating, board damage, fixture contact or "
                   "tester setup could cause it.",
        "example_cue": "ネハのラインでは",
        "script": "基本の考え方です。 なぜなぜ分析とは、 問題がなぜ起きたかを、 繰り返し問うことです。 答えごとに事実が要ります。 五つのなぜとも呼ばれますが、 五回は決まりではありません。 "
                  "証明して管理できる原因に着いたら、 そこで止めます。 ネハのラインでは、 充電不良は症状です。 考えられる原因は、 コネクタのはまり、 基板の損傷、 治具の接触、 "
                  "テスターの設定です。 どれも検証するまでは、 根本原因ではありません。 では他の手法とは、 どう合うのでしょう？",
    },
    {
        "key": "p02", "num": 2, "title": "Why-Why & Root Cause Analysis",
        "points": [("One tool inside root cause analysis", "なぜなぜは、 根本原因分析の中の一つの手法です"),
                   ("Go to the real place, see the real product", "実際の場所に行き"),
                   ("What evidence supports this why?", "このなぜを支える証拠は何かを問います"),
                   ("Human action is a clue, not the answer", "人の行動は手がかりであり")],
        "example": "Missing screws on an audio line: 'operator forgot' wasn't enough — the team checked the "
                   "feeder and sequence.",
        "example_cue": "オーディオラインでネジが抜けたとき",
        "script": "なぜなぜは、 根本原因分析の中の一つの手法です。 特性要因図、 パレート図、 実験と並んで使います。 原因と結果の、 はっきりした連鎖に最適です。 実際の場所に行き、 "
                  "実際の製品を見ます。 各段階で、 このなぜを支える証拠は何かを問います。 人の行動は手がかりであり、 最終的な答えではありません。 オーディオラインでネジが抜けたとき、 "
                  "作業者の忘れでは不十分でした。 チームはフィーダーと順序を調べました。 では何から始めましょう？",
    },
    {
        "key": "p03", "num": 3, "title": "Step 1: Define with 5W2H",
        "points": [("A sharp problem statement", "明確な問題記述から始めます"),
                   ("5W2H: what, where, when, how found, how many", "5W2Hを使います"),
                   ("Include the last known good", "最後に正常だった状態も入れます")],
        "example": "Line 2: 21 of 700 phones (3%) failed charging after the 11:00 fixture change; the shift "
                   "before ran under 0.5%.",
        "example_cue": "ライン二で",
        "script": "明確な問題記述から始めます。 あいまいな問題には、 あいまいな答えしか出ません。 5W2Hを使います。 何がどこでいつ不良になり、 どう見つかり、 何台かです。 "
                  "最後に正常だった状態も入れます。 ネハの記述はこうです。 ライン二で、 七百台中二十一台が充電不良でした。 三パーセントで、 十一時の治具交換の直後です。 前のシフトは、 "
                  "半パーセント未満でした。 これだけで、 多くがわかりますね。 では既に作ったスマホは、 どうしますか？",
    },
    {
        "key": "p04", "num": 4, "title": "Step 2: Contain First",
        "points": [("Protect your customer first", "お客様を守ります"),
                   ("Find the last known good point", "最後に正常だった時点と"),
                   ("Hold stock physically and in the system", "その在庫を"),
                   ("Reconcile every unit", "次に全台の数を合わせます")],
        "example": "Sorting 100% protects the customer — it doesn't prove you've removed the cause.",
        "example_cue": "百パーセント選別で",
        "script": "分析の前に、 お客様を守ります。 封じ込めは、 調査中のリスクを抑えます。 最後に正常だった時点と、 それ以降のシリアルやロットを、 すべて特定します。 その在庫を、 "
                  "物理的にもシステム上でも保留します。 次に全台の数を合わせます。 選別済みや不良品、 手直しや出荷済み、 保留中に分けます。 ネハは治具交換以降の、 全台を保留しました。 "
                  "ただしここに落とし穴があります。 百パーセント選別で、 お客様は守れます。 でも原因を除いた、 証明にはなりません。 では次は何でしょう？",
    },
    {
        "key": "p05", "num": 5, "title": "Step 3: Facts at the Gemba",
        "points": [("Compare failed vs known-good units", "不良品と正常品を比べます"),
                   ("Check settings, fixtures, versions, lots", "設定や治具"),
                   ("Preserve evidence before adjusting", "証拠を保全します"),
                   ("Saw · source · might mean", "三つの欄を作ります")],
        "example": "Neha photographed and labeled each failed phone by serial, then pulled the tester and "
                   "maintenance logs.",
        "example_cue": "ネハは不良品を一台ずつ撮影し",
        "script": "分析の質は、 証拠の質で決まります。 現場に行き、 不良品と正常品を比べます。 設定や治具、 校正やソフトの版、 仕入先ロットを調べます。 誰かが何かを調整する前に、 "
                  "証拠を保全します。 ネハは不良品を一台ずつ撮影し、 シリアル番号でラベルを付けました。 次にテスターのログと、 保全記録を集めました。 三つの欄を作ります。 見たこと、 "
                  "その出どころ、 考えられる意味です。 準備ができました。 なぜを問いましょう。",
    },
    {
        "key": "p06", "num": 6, "title": "Step 4: Build the Chain",
        "points": [("Start from the observed event", "観察した事象を"),
                   ("Each arrow is a claim you can check", "各矢印は"),
                   ("Facts, not 'carelessness'", "具体的な事実を使います"),
                   ("Branch when causes combine", "連鎖を枝分かれさせます")],
        "example": "Wrong carton label → old print job → software allowed it → printer not linked to the "
                   "scanned product.",
        "example_cue": "間違った箱ラベルは",
        "script": "観察した事象を、 一番上に書きます。 それがなぜ起きたかを問います。 次にその状態が、 なぜあったかを問います。 各矢印は、 検証できる主張でなければなりません。 "
                  "誰のせいかではなく、 なぜ不良が出たかを問います。 不注意などのレッテルでなく、 具体的な事実を使います。 梱包の例です。 間違った箱ラベルは、 古い印刷データが原因でした。 "
                  "プリンターが、 スキャンした製品と連動しておらず、 ソフトが許したのです。 原因が複数あるときは、 連鎖を枝分かれさせます。",
    },
    {
        "key": "p07", "num": 7, "title": "Occurrence, Escape & System",
        "points": [("Occurrence: how the defect was made", "発生原因は"),
                   ("Escape: why nobody caught it", "流出原因は"),
                   ("System: why controls missed the risk", "そして仕組みの原因は"),
                   ("Each needs its own fix", "それぞれに対策が要ります")],
        "example": "Fixture allows partial battery seating (occurrence); final test missed intermittent "
                   "contact (escape).",
        "example_cue": "ネハのラインでは",
        "script": "完全な分析には、 通常二つ以上の連鎖があります。 発生原因は、 不良がどう作られたかを説明します。 流出原因は、 なぜ誰も見つけなかったかを説明します。 そして仕組みの原因は、 "
                  "そもそも管理がなぜリスクを見逃したかです。 ネハのラインでは、 治具で電池が半差しになり得ました。 これが発生です。 最終検査は、 断続的な接触を見ていませんでした。 "
                  "これが流出です。 それぞれに対策が要ります。 では原因の候補が、 多いときは？",
    },
    {
        "key": "p08", "num": 8, "title": "Fishbone & Pareto",
        "points": [("Fishbone: 6 cause groups", "特性要因図は"),
                   ("Pareto: rank by frequency", "パレート図は"),
                   ("Rare safety risks still matter", "ただしまれな安全リスクは"),
                   ("A fishbone is guesses, not proof", "特性要因図は推測のリストで")],
        "example": "Neha's top two defect types made up 65% of the total — that's where she focused first.",
        "example_cue": "ネハの上位二つの不良は",
        "script": "原因が多いときは、 広く始めます。 特性要因図は、 人・機械・方法・材料・測定・環境で、 アイデアを分類します。 パレート図は、 不良を発生頻度で並べます。 "
                  "ネハの上位二つの不良は、 全体の六十五パーセントでした。 そこにまず集中しました。 ただしまれな安全リスクは、 件数が少なくても重要です。 忘れないでください。 "
                  "特性要因図は推測のリストで、 証拠ではありません。 では原因は、 どう証明しますか？",
    },
    {
        "key": "p09", "num": 9, "title": "Prove the Cause",
        "points": [("Predict what should change", "試験の前に"),
                   ("Keep other factors fixed", "他の要因は固定します"),
                   ("Test good and bad, across shifts", "良い条件と悪い条件を")],
        "example": "Good vs worn fixture pins, with the same parts: the failures followed the worn pins.",
        "example_cue": "ネハは治具ピンの摩耗を疑いました",
        "script": "論理的な連鎖だけでは不十分です。 検証が必要です。 試験の前に、 原因が正しければ何が変わるかを書きます。 材料ロットやプログラムの版など、 他の要因は固定します。 "
                  "良い条件と悪い条件を、 シフトをまたいで試します。 ネハは治具ピンの摩耗を疑いました。 同じ部品で、 良いピンと摩耗ピンを試しました。 不良は摩耗ピンについて回りました。 "
                  "何が起きれば、 彼女は間違っていたでしょう？ 良いピンで不良が続くことです。",
    },
    {
        "key": "p10", "num": 10, "title": "Corrective Action & Poka Yoke",
        "points": [("Fix the cause, not the symptom", "次は症状でなく"),
                   ("Engineered prevention beats reminders", "注意喚起より"),
                   ("Fix occurrence + independent escape check", "発生を直し"),
                   ("Update FMEA, SOP, training", "そしてFMEA")],
        "example": "Wrong audio labels: the printer now needs a matching serial scan first. Retraining "
                   "relies on memory.",
        "example_cue": "オーディオ機器のラベル間違いでは",
        "script": "次は症状でなく、 原因を直します。 注意喚起より、 設計で防ぐ方が強いです。 キー付き治具、 バーコードのインターロック、 有無センサーなどです。 発生を直し、 "
                  "流出には独立した検査を加えます。 そしてFMEA、 SOPと教育を更新します。 オーディオ機器のラベル間違いでは、 今はプリンターが先に、 "
                  "一致するシリアルのスキャンを求めます。 なぜ再教育は弱い対策なのでしょう？ 記憶に頼り、 記憶は失敗するからです。 対策が効いたと、 どうわかりますか？",
    },
    {
        "key": "p11", "num": 11, "title": "Verify & Close",
        "points": [("Finished ≠ proven", "対策を終えることと"),
                   ("Challenge: good, bad, boundary samples", "新しい管理を"),
                   ("Watch recurrence and yield", "再発と直行率を"),
                   ("No new downtime or false rejects", "新たな停止や")],
        "example": "Neha's closure rule: zero repeats over 10 production days, challenge tests passed, every "
                   "suspect unit accounted for.",
        "example_cue": "ネハは工場と",
        "script": "対策を終えることと、 効くと証明することは別です。 新しい管理を、 正常品・不良品・境界品で試します。 再発と直行率を、 シフト・機種・段取り替えをまたいで見ます。 "
                  "新たな停止や、 誤った不合格を生んでいないか確かめます。 ネハは工場と、 完了の基準を決めました。 十稼働日で再発ゼロ、 確認試験に合格、 疑わしい全台の把握です。 "
                  "工場ごとに、 独自の基準を決めてください。 最後に品質部門が承認します。",
    },
    {
        "key": "p12", "num": 12, "title": "Why-Why KPIs",
        "points": [("Measure speed and results", "速さと結果の両方を測ります"),
                   ("Leading: fast containment, verified actions", "先行指標は"),
                   ("Lagging: defect rate, recurrence", "遅行指標は"),
                   ("Keep definitions stable", "定義は変えません")],
        "example": "50 → 15 defects = a 70% drop. ₹1.2 lakh cost, ₹30,000 saved a month = 4-month payback.",
        "example_cue": "ネハの不良は",
        "script": "速さと結果の両方を測ります。 先行指標は、 素早い封じ込めや検証済みの対策です。 遅行指標は、 不良率や再発です。 定義は変えません。 数字を定義の変更で、 "
                  "良く見せないためです。 ネハの不良は、 同じ生産量で五十から十五に減りました。 七十パーセントの削減です。 対策費は十二万ルピーで、 月に三万ルピーを節約します。 "
                  "四か月で元が取れます。 あなたのチームは今、 どれを追っていますか？",
    },
    {
        "key": "p13", "num": 13, "title": "Case Study: Charging Failure",
        "points": [("Phone or tester? Test that first", "不良はスマホか"),
                   ("Retested on a second tester: still failed", "故障品を別のテスターで再検査しました"),
                   ("Worn pin on the assembly fixture", "電池コネクタが半差しでした"),
                   ("Fix: new pins, life limits, setup check", "対策は新しいピン")],
        "example": "The failed phones failed again on a second tester: the phones really were faulty.",
        "example_cue": "そこでも不良で",
        "script": "ネハの事例のまとめです。 不良はスマホか、 テスターか？ 故障品を別のテスターで再検査しました。 そこでも不良で、 スマホが本当に不良でした。 連鎖はこうです。 "
                  "電池コネクタが半差しでした。 新しい組立治具のばねピンが摩耗し、 奥まで押し込めなかったからです。 摩耗したのは、 交換周期がなかったためです。 対策は新しいピン、 寿命管理、 "
                  "段取り時の点検です。 あなたなら、 先にテスターを調べましたか？",
    },
    {
        "key": "p14", "num": 14, "title": "Set-Top Box & Audio",
        "points": [("Different products, different evidence", "製品が違えば"),
                   ("Set-top box: HDMI soldering, firmware, tester", "画面が映らないセットトップボックスなら"),
                   ("Audio: trace kit, packing sequence, scans", "リモコンが欠けたオーディオ機器なら"),
                   ("Deploy proven fixes to similar lines", "対策が証明されたら")],
        "example": "Missing remote: the kit skipped it, then the carton closed without a remote scan.",
        "example_cue": "キットからリモコンが抜け",
        "script": "製品が違えば、 必要な証拠も違います。 画面が映らないセットトップボックスなら、 HDMIのはんだ、 ファームウェア、 テスター設定を調べます。 そしてライン末の表示検査が、 "
                  "なぜ見逃したかを問います。 リモコンが欠けたオーディオ機器なら、 キットや梱包順序、 スキャンを追います。 キットからリモコンが抜け、 リモコンのスキャンなしで、 "
                  "箱が閉じられました。 対策が証明されたら、 似たラインにも展開します。 展開計画の準備はいいですか？",
    },
    {
        "key": "p15", "num": 15, "title": "90-Day Deployment",
        "points": [("Pilot line + a few facilitators", "リスクの高いパイロットラインを一つ選び"),
                   ("Days 1–30: triggers, roles, templates", "最初の三十日で"),
                   ("Days 31–60: investigate, test hypotheses", "次の三十日で"),
                   ("Days 61–90: challenge, update, spread", "最後の三十日で")],
        "example": "Audit for real samples and verified links — not neat forms.",
        "example_cue": "きれいな書式でなく",
        "script": "なぜなぜを、 日常管理の一部にします。 リスクの高いパイロットラインを一つ選び、 数人の推進役を育てます。 最初の三十日で、 発動条件・役割・様式を決めます。 次の三十日で、 "
                  "実際の調査を行い、 仮説を検証します。 最後の三十日で、 対策を確認試験し、 管理を更新し、 学びを広げます。 きれいな書式でなく、 実物のサンプルと、 "
                  "検証された関係を監査します。 証明できるまで、 なぜを問いましょう。 そして再発しない仕組みにします。",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "flow", "items": [
        {"label": "Why?", "sub": "Backed by a fact", "icon": "search", "with": 0},
        {"label": "Why again?", "sub": "Five isn't a rule", "icon": "count", "with": 1},
        {"label": "A cause you can prove & control", "icon": "key", "tone": "good", "with": 2}],
        "then": {"type": "icons", "with": "example", "items": [
            {"label": "Connector seating", "icon": "pin", "with": "example"},
            {"label": "Board damage", "icon": "chip", "with": "example"},
            {"label": "Fixture contact", "icon": "wrench", "with": "example"},
            {"label": "Tester setup", "icon": "test", "with": "example"}]}},
    "p02": {"type": "icons", "items": [
        {"label": "Why-Why", "sub": "One tool of many", "icon": "search", "tone": "good", "with": 0},
        {"label": "Real place, real product", "icon": "walk", "with": 1},
        {"label": "Evidence for every why", "icon": "clipboard", "with": 2},
        {"label": "People are a clue", "icon": "person", "with": 3}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Operator forgot", "sub": "Not enough", "icon": "person", "with": "example"},
            {"label": "Check the feeder and sequence", "sub": "Facts", "icon": "search", "with": "example"}]}},
    "p03": {"type": "doc", "items": [
        {"label": "Problem statement · Line 2", "icon": "label", "with": 0},
        {"label": "What: charging failure at final test", "icon": "power", "with": 1},
        {"label": "When: after the 11:00 fixture change", "icon": "clock", "with": 1},
        {"label": "How many: 21 of 700 phones (3%)", "icon": "count", "with": 1},
        {"label": "Last known good: under 0.5%", "icon": "check", "with": 2}]},
    "p04": {"type": "flow", "items": [
        {"label": "Protect the customer", "icon": "shield", "with": 0},
        {"label": "Find the last known good", "icon": "search", "with": 1},
        {"label": "Hold stock: floor and system", "icon": "lock", "with": 2},
        {"label": "Reconcile every unit", "icon": "count", "tone": "good", "with": 3}]},
    "p05": {"type": "icons", "items": [
        {"label": "Failed vs known-good", "icon": "scale", "with": 0},
        {"label": "Settings, versions, lots", "icon": "gear", "with": 1},
        {"label": "Preserve the evidence", "icon": "camera", "with": 2},
        {"label": "Saw · source · meaning", "icon": "clipboard", "with": 3}]},
    "p06": {"type": "icons", "items": [
        {"label": "Start from the event", "icon": "search", "with": 0},
        {"label": "Each arrow: a claim to check", "icon": "check", "with": 1},
        {"label": "Facts, not labels", "icon": "cross", "tone": "bad", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Wrong carton label", "icon": "label", "tone": "bad", "with": "example"},
            {"label": "Old print job", "icon": "sequence", "with": "example"},
            {"label": "Software allowed it", "icon": "chip", "with": "example"},
            {"label": "Printer not linked to the scan", "icon": "barcode", "tone": "good", "with": "example"}]}},
    "p07": {"type": "icons", "items": [
        {"label": "Occurrence", "sub": "How it was made", "icon": "wrench", "with": 0},
        {"label": "Escape", "sub": "Why nobody caught it", "icon": "search", "with": 1},
        {"label": "System", "sub": "Why controls missed it", "icon": "gear", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Fixture allows partial seating", "sub": "Occurrence", "icon": "pin", "tone": "bad", "with": "example"},
            {"label": "Final test misses intermittent contact", "sub": "Escape", "icon": "test", "tone": "bad", "with": "example"},
            {"label": "A fix for each", "icon": "check", "tone": "good", "with": 3}]}},
    "p08": {"type": "icons", "items": [
        {"label": "Fishbone: 6 groups", "icon": "gear", "with": 0},
        {"label": "Pareto: rank by count", "icon": "chartUp", "with": 1},
        {"label": "Rare safety risks", "icon": "warning", "tone": "bad", "with": 2},
        {"label": "Guesses, not proof", "icon": "search", "with": 3}],
        "then": {"type": "bars", "label": "", "note": "Top two = 65% of defects", "with": "example", "items": [
            {"label": "Type 1", "value": 40, "tone": "bad", "with": "example"},
            {"label": "Type 2", "value": 25, "tone": "bad", "with": "example"},
            {"label": "Type 3", "value": 15, "with": "example"},
            {"label": "Type 4", "value": 12, "with": "example"},
            {"label": "Other", "value": 8, "with": "example"}]}},
    "p09": {"type": "steps", "items": [
        {"label": "Predict the change", "with": 0}, {"label": "Fix other factors", "with": 1},
        {"label": "Test good and bad", "with": 2}, {"label": "Across shifts", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Worn pins", "sub": "Failures followed", "icon": "pin", "with": "example"},
            {"label": "Good pins", "sub": "Same parts passed", "icon": "check", "with": "example"}]}},
    "p10": {"type": "ladder", "top": "STRONGEST", "bottom": "WEAKEST", "items": [
        {"label": "Keyed fixture, interlock", "icon": "key", "with": 1},
        {"label": "Presence sensor", "icon": "sensor", "with": 1},
        {"label": "Independent escape check", "icon": "search", "with": 2},
        {"label": "Retraining, reminders", "icon": "warning", "tone": "bad", "with": "example"}]},
    "p11": {"type": "icons", "items": [
        {"label": "Known-good", "icon": "check", "tone": "good", "with": 1},
        {"label": "Known-bad", "icon": "cross", "tone": "bad", "with": 1},
        {"label": "Boundary samples", "icon": "scale", "with": 1},
        {"label": "Recurrence and yield", "icon": "chartUp", "with": 2}],
        "then": {"type": "doc", "with": "example", "items": [
            {"label": "Closure rule · Line 2", "icon": "label", "with": "example"},
            {"label": "Zero repeats in 10 production days", "icon": "calendar", "with": "example"},
            {"label": "Challenge tests passed", "icon": "test", "with": "example"},
            {"label": "Every suspect unit accounted for", "icon": "count", "with": "example"},
            {"label": "Quality signs it off", "icon": "person", "with": "example"}]}},
    "p12": {"type": "icons", "items": [
        {"label": "Speed and results", "icon": "clock", "with": 0},
        {"label": "Leading: fast containment", "icon": "shield", "with": 1},
        {"label": "Lagging: defects, repeats", "icon": "chartDown", "with": 2},
        {"label": "Stable definitions", "icon": "scale", "with": 3}],
        "then": {"type": "compare", "before": {"label": "Before", "value": 50}, "after": {"label": "After", "value": 15},
                 "unit": "charging defects, same volume", "note": "A 70% drop · 4-month payback", "with": "example"}},
    "p13": {"type": "flow", "items": [
        {"label": "Phone or tester?", "icon": "search", "with": 0},
        {"label": "Second tester: still failed", "icon": "test", "with": 1},
        {"label": "Worn assembly-fixture pin, no replacement interval", "icon": "pin", "tone": "bad", "with": 2},
        {"label": "New pins, life limits, setup check", "icon": "check", "tone": "good", "with": 3}]},
    "p14": {"type": "icons", "items": [
        {"label": "Set-top box", "sub": "HDMI, firmware, tester", "icon": "chip", "with": 1},
        {"label": "Audio device", "sub": "Kit, sequence, scans", "icon": "wave", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Kit skipped the remote", "icon": "tray", "tone": "bad", "with": "example"},
            {"label": "Carton closed, no remote scan", "icon": "box", "tone": "bad", "with": "example"},
            {"label": "Spread the proven fix", "icon": "sequence", "tone": "good", "with": 3}]}},
    "p15": {"type": "timeline", "items": [
        {"label": "Triggers, roles, templates", "sub": "Days 1–30", "icon": "clipboard", "with": 1},
        {"label": "Investigate, test hypotheses", "sub": "31–60", "icon": "search", "with": 2},
        {"label": "Challenge, update, spread", "sub": "61–90", "icon": "chartUp", "with": 3}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p07",
        "question": "Final test didn't detect a half-seated battery connector. What kind of cause is that?",
        "options": ["Occurrence cause", "Escape cause", "System cause"],
        "correct": 1,
        "explanation": "The defect was made earlier (occurrence). The escape cause explains why the detection "
                       "barrier — here, final test — didn't catch it.",
        "q_script": "クイズです。 最終検査で、 電池コネクタの半差しを見逃しました。 これは何の原因でしょう？ 少し考えてください。",
        "a_script": "流出原因です。 不良はもっと前に作られました。 流出とは、 検査で見逃した理由です。",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "30 cartons got wrong labels and someone says “operator error”. What should the team do "
                    "FIRST?",
        "options": ["Retrain the operator and close it", "Contain suspect cartons, then ask why the process allowed it",
                    "Put a reminder sign at packing"],
        "correct": 1,
        "explanation": "Contain first, then find why the process allowed a wrong label at all. Retraining or a "
                       "sign relies on memory, so it rarely stops a repeat.",
        "q_script": "もう一問、 今度は事例です。 三十箱に間違ったラベルが付き、 誰かが作業者のミスだと言います。 チームはまず何をすべきでしょう？ 考えてください。",
        "a_script": "まず疑わしい箱を封じ込めます。 次になぜ工程が、 間違ったラベルを許したかを問います。 再教育や掲示は記憶に頼るので、 再発はほとんど防げません。",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
