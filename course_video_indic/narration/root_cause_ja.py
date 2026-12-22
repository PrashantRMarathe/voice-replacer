"""root_cause in Japanese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Japanese neural female voice (ja-JP-NanamiNeural).

  bash tools/build_hindi.sh root_cause_ja --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "rc_ja"
NAME = "root_cause_ja"
LANG = "ja"
VOICE = "ja-JP-NanamiNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Japanese script for the voice. Longest first.
SPOKEN = {
    "Root Cause Analysis": "根本原因分析",
    "Skill Training Matrix": "スキルマトリックス",
    "Poka Yoke": "ポカヨケ",
    "Ishikawa": "石川",
    "Pareto": "パレート",
    "5W2H": "5W2H",
    "QRQC": "QRQC",
    "FMEA": "FMEA",
    "RCA": "RCA",
    "DOE": "DOE",
    "MES": "MES",
    "SOP": "SOP",
    "SKU": "SKU",
    "AOI": "AOI",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "ある朝カメラ三十六台が、 ピント検査で不良になりました。 一時間のうちに、 三人が三つの違う答えを出します。 治具のせい、 レンズのせい、 テスターのせい。 "
    "誰が正しいのでしょう？ このレッスンでは、 根本原因分析を学びます。 症状から証明できる原因へ進み、 再発を止める方法です。 カメラ工場の品質エンジニア、 "
    "ラクシュミが答えを見つける様子を追います。"
)
OUTRO_SCRIPT = (
    "覚えておくことは三つです。 問題を明確に定義し、 まずお客様を守ること。 どの原因も、 試験で証明されるまで仮説として扱うこと。 そして起きた理由と、 "
    "流出した理由の両方を直すこと。 今週の課題です。 解決済みの問題を一つ選び、 その根本原因が実際に試験されたか、 確かめてください。 このレッスンの修了、 お疲れさまでした。 "
    "次はスキルマトリックスを学びます。"
)

# One story thread: Lakshmi's network-camera plant. Line 3: 36 of 1,200 units fail
# focus after the 10:00 changeover (3.0% vs 0.5% baseline); Line 2 has no failures.
# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What RCA Is",
        "points": [("Symptom: what you observe", "症状とは"),
                   ("Mechanism: how it happened", "メカニズムとは"),
                   ("Root cause: controllable, with evidence", "根本原因とは")],
        "example": "Blurry image = the symptom. A wrong spacer might be the cause — not confirmed until it's "
                   "tested.",
        "example_cue": "ラクシュミのラインでは",
        "script": "基本の考え方です。 根本原因分析は、 何が悪かったのかを、 証拠で調べる方法です。 三つを分けます。 症状とは、 見えるものです。 メカニズムとは、 起きた仕組みです。 "
                  "根本原因とは、 管理できる条件で、 証拠があるものです。 ラクシュミのラインでは、 ぼやけた画像が症状です。 違うスペーサーが原因かもしれません。 でも試すまでは、 "
                  "何も確定しません。 これはどこに位置づくのでしょう？",
    },
    {
        "key": "p02", "num": 2, "title": "RCA in the Quality System",
        "points": [("Detect a deviation", "最初にずれを検出します"),
                   ("Contain to protect the customer", "次に封じ込めて"),
                   ("Investigate with real data", "続いて実データで調べます"),
                   ("Correct, then verify over time", "確かめた原因を直し")],
        "example": "A successful sort protects the customer — it doesn't prove the cause is gone.",
        "example_cue": "選別がうまくいけば",
        "script": "RCAは、 閉じたループの一部です。 最初にずれを検出します。 次に封じ込めて、 お客様を守ります。 続いて実データで調べます。 確かめた原因を直し、 結果を長く検証します。 "
                  "QRQC、 FMEA、 管理計画、 ポカヨケと並ぶものです。 そして大事な点です。 選別がうまくいけば、 お客様は守れます。 でも原因が消えた証明になりますか？ "
                  "まったくなりません。",
    },
    {
        "key": "p03", "num": 3, "title": "Define: 5W2H & Is / Is Not",
        "points": [("Sharp, measurable problem", "明確で測れる問題から始まります"),
                   ("5W2H captures the facts", "5W2Hで事実を集めます"),
                   ("Is / Is Not: where it occurs, and doesn't", "さらにある・ないという")],
        "example": "Line 3: 36 of 1,200 cameras failed focus after the 10:00 changeover. Line 2, another "
                   "fixture: none.",
        "example_cue": "ラクシュミの問題記述は明確でした",
        "script": "良いRCAは、 明確で測れる問題から始まります。 5W2Hで事実を集めます。 さらにある・ないという、 強力な比較を加えます。 問題はどこで起き、 どこで起きないか？ "
                  "ラクシュミの問題記述は明確でした。 三号ラインで、 千二百台中三十六台が、 ピント不良でした。 十時の切り替え後に始まりました。 別の治具の二号ラインは、 ゼロでした。 "
                  "この比較から何がわかりますか？",
    },
    {
        "key": "p04", "num": 4, "title": "Evidence & Traceability",
        "points": [("Gather evidence before changing settings", "まず証拠を集めます"),
                   ("Keep failed and known-good samples", "不良品と良品サンプルを"),
                   ("Pull MES records, test logs, alarms", "MESの記録"),
                   ("Record every recent change", "最近の変更をすべて記録します"),
                   ("Check gauge calibration", "そして小さな差を信じる前に")],
        "example": "Lakshmi bagged ten failed and ten good cameras before anyone touched the fixture.",
        "example_cue": "ラクシュミは不良十台と",
        "script": "切り替えを指しています。 でも設定を誰かが変える前に、 まず証拠を集めます。 不良品と良品サンプルを、 保管します。 MESの記録、 テストログ、 設備アラームを取り出します。 "
                  "最近の変更をすべて記録します。 治具やファームウェア、 レシピや材料ロットです。 そして小さな差を信じる前に、 測定器の校正を確かめます。 ラクシュミは不良十台と、 "
                  "良品十台を袋に入れました。 他のエンジニアが、 あなたの証拠から同じ結果を出せますか？",
    },
    {
        "key": "p05", "num": 5, "title": "Pareto: Pick Your Battle",
        "points": [("Rank by count, cost or risk", "不良の種類を"),
                   ("Sort and add the running %", "並べ替えて"),
                   ("Split the top one by shift, station, supplier", "次に一位を"),
                   ("Severe risks jump the queue", "重大な安全や顧客リスクは")],
        "example": "Wrong PCB 40 · missing screw 25 · focus 20 · label 10 · other 5 → top three = 85%.",
        "example_cue": "ラクシュミのラインでは",
        "script": "問題が多いときは、 パレートが選ぶ助けになります。 不良の種類を、 件数やコスト、 リスクで順位付けします。 並べ替えて、 累積の割合を出します。 多くの場合、 "
                  "少数の原因が損失の大半です。 ラクシュミのラインでは、 三種類の不良が八十五パーセントでした。 次に一位を、 シフトや工程、 仕入先で分けます。 ただし注意が一つ。 "
                  "重大な安全や顧客リスクは、 順位に関係なく先です。 ではどう掘り下げますか？",
    },
    {
        "key": "p06", "num": 6, "title": "5 Why: Test the Chain",
        "points": [("Five isn't a rule", "五回は決まりではありません"),
                   ("Evidence for every link", "各つながりに証拠が必要です"),
                   ("Branch when there's more than one cause", "原因が複数なら"),
                   ("Never stop at 'operator error'", "作業者のミスや訓練不足で")],
        "example": "Missing screw → cycle finished without confirming it → torque signal not linked to MES.",
        "example_cue": "ねじの欠品を例にします",
        "script": "五回のなぜは、 確かめるべき主張の連鎖です。 五回は決まりではありません。 各つながりに証拠が必要です。 原因が複数なら、 枝分かれさせます。 作業者のミスや訓練不足で、 "
                  "止めてはいけません。 作業設計の何が許したのかを問います。 ねじの欠品を例にします。 その工程では、 ねじ未確認でもサイクルが終わりました。 なぜでしょう？ "
                  "トルク信号がMESと未連携でした。 もっともらしい話は、 証明ではありません。 ログは見ましたか？",
    },
    {
        "key": "p07", "num": 7, "title": "Fishbone & the 6M",
        "points": [("Fishbone = Ishikawa diagram", "魚の骨図、 つまり石川図は"),
                   ("People · machine · method", "人と機械と方法"),
                   ("Material · measurement · environment", "材料と測定と環境です"),
                   ("It doesn't prove which cause is true", "魚の骨図では")],
        "example": "Lakshmi's fishbone: fixture wear, wrong recipe, lens tolerance, tester repeatability, "
                   "handling, heat.",
        "example_cue": "ラクシュミのチームが書き込みました",
        "script": "魚の骨図、 つまり石川図は、 考えを整理します。 枝は六本です。 人と機械と方法、 材料と測定と環境です。 ラクシュミのチームが書き込みました。 治具の摩耗、 間違ったレシピ、 "
                  "レンズ公差、 テスターの再現性、 取り扱い、 そして熱です。 容疑者のよいリストです。 でも大事な点があります。 魚の骨図では、 本当の原因は証明できません。 枝ごとに、 "
                  "それを確かめるか否定する、 テストを書きます。 何が変わったのでしょう？",
    },
    {
        "key": "p08", "num": 8, "title": "Change Analysis & Fault Trees",
        "points": [("Change analysis: failing vs last stable", "それが変化点分析です"),
                   ("Fault tree: work back with AND / OR", "フォールトツリーを使います"),
                   ("Together ≠ cause", "二つが同時に起きても")],
        "example": "No picture escapes only if the firmware is wrong AND the interlock is missing.",
        "example_cue": "映像なしのビデオレコーダーが",
        "script": "それが変化点分析です。 不良の条件を、 最後に安定していた条件と比べ、 その間の変化をすべて挙げます。 複雑な問題には、 フォールトツリーを使います。 不良から逆にたどり、 "
                  "かつ・またはの論理で考えます。 映像なしのビデオレコーダーが、 流出するのは、 ファームウェアが違い、 かつインターロックがないときだけです。 でも注意です。 "
                  "二つが同時に起きても、 一方が原因とは限りません。 ではどう証明しますか？",
    },
    {
        "key": "p09", "num": 9, "title": "Test Your Hypothesis",
        "points": [("Write a prediction", "予測を書きます"),
                   ("One factor at a time, or a DOE", "一度に一つの要因を変えるか"),
                   ("Enough samples, repeated", "十分なサンプルを使い"),
                   ("Check the gauge first", "そしてまず測定器を確かめました")],
        "example": "Approved vs suspect spacers, with the same camera, recipe and room.",
        "example_cue": "ラクシュミは承認品と",
        "script": "予測を書きます。 スペーサーが違うなら、 ピント不良は増えるはずです。 そして試します。 一度に一つの要因を変えるか、 要因が影響し合うなら、 DOEという実験計画を使います。 "
                  "十分なサンプルを使い、 試験を繰り返します。 ラクシュミは承認品と、 疑わしいスペーサーを、 同じカメラとレシピと部屋で、 比べました。 そしてまず測定器を確かめました。 "
                  "測定のばらつきが大きいと、 本当の差も隠れます。 対策の準備はいいですか？",
    },
    {
        "key": "p10", "num": 10, "title": "Contain vs Correct vs Prevent",
        "points": [("Contain: protect the customer now", "封じ込めは今"),
                   ("Correct: remove the verified cause", "是正対策は"),
                   ("Prevent: spread to similar lines", "そして予防対策は"),
                   ("Fix the escape cause too", "流出の原因も直します")],
        "example": "Wrong board: scan the held stock → add an MES match → copy it to other variants.",
        "example_cue": "基板の間違いなら",
        "script": "三つの対策を分けます。 封じ込めは今、 お客様を守ります。 是正対策は、 確かめた原因を取り除きます。 そして予防対策は、 教訓を似たラインに広げます。 流出の原因も直します。 "
                  "インターロックや有無検知を使います。 基板の間違いなら、 保留在庫をスキャンします。 次にMES照合を加え、 他の機種にも展開します。 ルールが一つ。 対策を発注しただけで、 "
                  "保留在庫を出してはいけません。 どう定着させますか？",
    },
    {
        "key": "p11", "num": 11, "title": "Link to FMEA & Poka Yoke",
        "points": [("Link each cause to a failure mode", "確かめた原因はそれぞれ"),
                   ("Update the control plan", "管理計画を更新し"),
                   ("Validate Poka Yoke: good, bad, borderline", "どのPoka"),
                   ("Update SOP, training, audits", "次にSOPと訓練")],
        "example": "Ask: does the new control prevent the error, detect it, or only make it visible?",
        "example_cue": "新しい管理は",
        "script": "学んだことを、 仕組みに戻します。 確かめた原因はそれぞれ、 FMEAの故障モードに結びつけ、 リスクを見直します。 管理計画を更新し、 方法と対応と担当者を入れます。 "
                  "どのPoka Yokeも、 良品と不良品、 境界品を使って検証します。 次にSOPと訓練、 監査の質問を更新します。 自分に問いかけてください。 新しい管理は、 "
                  "ミスを防ぐのか、 検出するのか、 見えるだけなのか？",
    },
    {
        "key": "p12", "num": 12, "title": "RCA Metrics",
        "points": [("Don't count closed forms as success", "書式を閉じただけで"),
                   ("Defect rate ≠ first pass yield", "不良率と直行率を追いますが"),
                   ("Track repeats after closure", "再発の頻度も追います"),
                   ("Cost and payback", "費用はいくらで")],
        "example": "60 → 12 defects per 20,000: an 80% cut. ₹90,000 control saving ₹15,000/month = 6-month "
                   "payback.",
        "example_cue": "不良を八十パーセント減らす管理は",
        "script": "調査の質と、 ビジネス効果の両方を測ります。 書式を閉じただけで、 成功と言わないでください。 不良率と直行率を追いますが、 混同しないこと。 クローズ後の、 "
                  "再発の頻度も追います。 不良を八十パーセント減らす管理は、 すばらしく聞こえます。 費用はいくらで、 どれだけ早く回収できますか？ ラクシュミの対策は、 "
                  "六か月で回収できました。 では事例の全体を見ましょう。",
    },
    {
        "key": "p13", "num": 13, "title": "Case Study: Focus Failure",
        "points": [("Held every camera since the last good first-off", "ラクシュミは全カメラを保留しました"),
                   ("Four suspects: spacer, recipe, seating, tester", "チームは四つの容疑を挙げました"),
                   ("Measured, compared logs, cross-over test", "スペーサーを測り"),
                   ("Keyed spacer + fixture scan linked to recipe", "対策はキー付きスペーサーと")],
        "example": "Swapping spacers moved the failures. Swapping testers didn't. That was the proof.",
        "example_cue": "スペーサーを替えると",
        "script": "最後に検証した初品以降、 ラクシュミは全カメラを保留しました。 チームは四つの容疑を挙げました。 スペーサーの厚さ、 レシピの不一致、 レンズの着座、 テスターのドリフトです。 "
                  "スペーサーを測り、 ログを比べ、 入れ替え試験をしました。 スペーサーを替えると、 不良が移りました。 テスターを替えても移りません。 これで証明できました。 "
                  "対策はキー付きスペーサーと、 レシピ連動の治具スキャンです。 どんな証拠が必要だったでしょう？",
    },
    {
        "key": "p14", "num": 14, "title": "Two More Cases: SMT & Label",
        "points": [("Board line: wrong component placed", "基板ラインでは"),
                   ("Fix: feeder interlock against the BOM", "対策は部品リストと照合する"),
                   ("Packing: carton label ≠ device", "梱包では"),
                   ("Fix: box can't close until all match", "その対策では")],
        "example": "Both fixes were challenge-tested before closure.",
        "example_cue": "どちらの対策も",
        "script": "短い二つの事例も、 同じ型です。 基板ラインでは、 違う部品が実装されました。 チームは部品リスト、 フィーダー設定、 リールバーコード、 AOI画像を比べました。 "
                  "対策は部品リストと照合する、 フィーダーのインターロックです。 梱包では、 箱のラベルが製品と違いました。 その対策では、 シリアルとSKUとラベルが、 "
                  "一致するまで箱を閉じられません。 どちらの対策も、 チャレンジ試験済みです。 疑わしい品を、 全部見つけたと証明できますか？",
    },
    {
        "key": "p15", "num": 15, "title": "90-Day Deployment",
        "points": [("Days 1–30: triggers, roles, forms, pilots", "最初の三十日で"),
                   ("Days 31–60: train, investigate", "次の三十日で"),
                   ("Days 61–90: audit, update FMEA, expand", "最後の三十日で"),
                   ("Closure: reconciled, verified, tested", "問題を閉じる前に")],
        "example": "Make RCA a routine, not a one-time workshop.",
        "example_cue": "RCAを一回きりの研修でなく",
        "script": "RCAを一回きりの研修でなく、 習慣にします。 最初の三十日で、 トリガーと役割、 書式と試行エリアを決めます。 次の三十日で、 チームを訓練し、 実際の調査を行います。 "
                  "最後の三十日で、 結果を監査し、 FMEAと管理計画を更新して、 広げます。 問題を閉じる前に、 見直してください。 封じ込めの数は合っていますか？ 原因は検証され、 "
                  "対策は試験済みですか？ 原因を証明し、 そして防ぎましょう。",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "flow", "items": [
        {"label": "Symptom", "sub": "A blurry image", "icon": "camera", "tone": "bad"},
        {"label": "Mechanism", "sub": "How it happened", "icon": "gear"},
        {"label": "Root cause", "sub": "A wrong spacer? Test it first", "icon": "search"}]},
    "p02": {"type": "flow", "items": [
        {"label": "Detect", "icon": "sensor"}, {"label": "Contain", "icon": "lock"},
        {"label": "Investigate with data", "icon": "search"},
        {"label": "Correct, verify over time", "icon": "check", "tone": "good"}]},
    "p03": {"type": "compare", "before": {"label": "Line 3", "value": 36}, "after": {"label": "Line 2", "value": 0},
            "unit": "focus failures after the changeover (Line 2 has another fixture)",
            "note": "Is / Is Not points at the fixture", "with": "example"},
    "p04": {"type": "icons", "items": [
        {"label": "Evidence first", "icon": "search"}, {"label": "Failed + good samples", "icon": "box"},
        {"label": "Logs and alarms", "icon": "clipboard"}, {"label": "Recent changes", "icon": "sequence"},
        {"label": "Calibration", "icon": "scale"}]},
    "p05": {"type": "bars", "label": "", "note": "Top three = 85% of defects", "items": [
        {"label": "Wrong PCB", "value": 40, "tone": "bad", "with": "example"},
        {"label": "Missing screw", "value": 25, "tone": "bad", "with": "example"},
        {"label": "Focus", "value": 20, "tone": "bad", "with": "example"},
        {"label": "Label", "value": 10, "with": "example"},
        {"label": "Other", "value": 5, "with": "example"}]},
    "p06": {"type": "icons", "items": [
        {"label": "Five isn't a rule", "icon": "count"}, {"label": "Evidence per link", "icon": "search"},
        {"label": "Branch when needed", "icon": "sequence"}, {"label": "Never 'operator error'", "icon": "cross", "tone": "bad"}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "A missing screw", "icon": "screw", "tone": "bad", "with": "example"},
            {"label": "Why? The cycle finished anyway", "icon": "sequence", "with": "example"},
            {"label": "Why? Torque not linked to MES", "icon": "chip", "with": "example"}]}},
    "p07": {"type": "icons", "items": [
        {"label": "People", "sub": "Handling", "icon": "person", "with": 1},
        {"label": "Machine", "sub": "Fixture wear", "icon": "gear", "with": 1},
        {"label": "Method", "sub": "Wrong recipe", "icon": "clipboard", "with": 1},
        {"label": "Material", "sub": "Lens tolerance", "icon": "box", "with": 2},
        {"label": "Measurement", "sub": "Tester repeatability", "icon": "scale", "with": 2},
        {"label": "Environment", "sub": "Heat", "icon": "wave", "with": 2}]},
    "p08": {"type": "icons", "items": [
        {"label": "Change analysis", "sub": "Failing vs last stable", "icon": "sequence", "with": 0},
        {"label": "Fault tree", "sub": "AND / OR, worked backward", "icon": "gear", "with": 1}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Firmware is wrong", "icon": "chip", "tone": "bad", "with": "example"},
            {"label": "AND the interlock is missing", "icon": "lock", "tone": "bad", "with": "example"},
            {"label": "A no-picture unit escapes", "icon": "box", "tone": "bad", "with": "example"}]}},
    "p09": {"type": "icons", "items": [
        {"label": "Write a prediction", "icon": "clipboard"}, {"label": "One factor, or a DOE", "icon": "gear"},
        {"label": "Enough samples", "icon": "stack"}, {"label": "Check the gauge", "icon": "scale"}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Suspect spacer", "sub": "Same camera, recipe, room", "icon": "shape"},
            {"label": "Approved spacer", "sub": "Same camera, recipe, room", "icon": "shape"}]}},
    "p10": {"type": "flow", "items": [
        {"label": "Contain", "sub": "Scan the held stock", "icon": "lock"},
        {"label": "Correct", "sub": "Add an MES match", "icon": "barcode"},
        {"label": "Prevent", "sub": "Copy it to other variants", "icon": "sequence", "tone": "good"}]},
    "p11": {"type": "icons", "items": [
        {"label": "FMEA", "icon": "clipboard"}, {"label": "Control plan", "icon": "shield"},
        {"label": "Validate Poka Yoke", "icon": "test"}, {"label": "SOP, training, audits", "icon": "person"}],
        "then": {"type": "ladder", "top": "BEST", "bottom": "WEAKEST", "with": "example", "items": [
            {"label": "Prevents the error", "icon": "key", "with": "example"},
            {"label": "Detects it", "icon": "sensor", "with": "example"},
            {"label": "Only makes it visible", "icon": "search", "with": "example"}]}},
    "p12": {"type": "icons", "items": [
        {"label": "Closed form ≠ success", "icon": "cross", "tone": "bad"},
        {"label": "Defect rate vs FPY", "icon": "chartUp"},
        {"label": "Repeats after closure", "icon": "sequence"}, {"label": "Cost and payback", "icon": "calendar"}],
        "then": {"type": "compare", "before": {"label": "Before", "value": 60}, "after": {"label": "After", "value": 12},
                 "unit": "defects per 20,000 cameras", "note": "80% fewer, 6-month payback", "with": "example"}},
    "p13": {"type": "flow", "items": [
        {"label": "Hold since the last good first-off", "icon": "lock"},
        {"label": "Four suspects listed", "icon": "search"},
        {"label": "Cross-over test", "sub": "Spacers moved it; testers didn't", "icon": "test"},
        {"label": "Keyed spacer + fixture scan", "icon": "key", "tone": "good"}]},
    "p14": {"type": "icons", "items": [
        {"label": "Wrong component", "sub": "Board line", "icon": "chip", "tone": "bad"},
        {"label": "Feeder interlock", "sub": "Checked against the BOM", "icon": "lock", "tone": "good"},
        {"label": "Label ≠ device", "sub": "Packing", "icon": "label", "tone": "bad"},
        {"label": "Box can't close", "sub": "Until all three match", "icon": "box", "tone": "good"}]},
    "p15": {"type": "timeline", "items": [
        {"label": "Triggers, roles, forms, pilots", "sub": "Days 1–30", "icon": "clipboard", "with": 0},
        {"label": "Train, run real investigations", "sub": "31–60", "icon": "person", "with": 1},
        {"label": "Audit, update FMEA, expand", "sub": "61–90", "icon": "chartUp", "with": 2}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p07",
        "question": "A team's fishbone diagram lists six possible causes. What does it prove?",
        "options": ["The biggest branch is the root cause", "Nothing yet — each cause must be tested",
                    "All six causes are true"],
        "correct": 1,
        "explanation": "A fishbone organizes hypotheses. It proves nothing until each candidate is confirmed or "
                       "rejected by a test.",
        "q_script": "クイズです。 チームの魚の骨図に、 原因候補が六つあります。 何が証明されますか？ 少し考えましょう。",
        "a_script": "まだ何も証明されません。 魚の骨図は、 仮説のリストです。 原因と呼ぶ前に、 一つずつ試すべきです。",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "A wrong-PCB defect is found. The new MES interlock has been ordered but isn't installed. "
                    "Can the held WIP be released?",
        "options": ["Yes — the fix is on its way", "No — release only after screening and authorized disposition",
                    "Yes, if the operator is retrained", "Yes, if the next shift is told"],
        "correct": 1,
        "explanation": "Ordering a fix doesn't protect the customer. Held stock is released only after it's "
                       "screened and dispositioned through the Quality process.",
        "q_script": "もう一問、 今度は場面です。 基板間違いの不良が見つかりました。 新しいインターロックは発注済みですが、 未設置です。 保留在庫を出荷できますか？ 考えてみてください。",
        "a_script": "出荷できません。 選別と正式な判断の後にだけ、 出荷します。 対策の発注では、 お客様は守れません。",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
