"""zero_defects in Japanese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Japanese neural female voice (ja-JP-NanamiNeural).

  bash tools/build_hindi.sh zero_defects_ja --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "zd_ja"
NAME = "zero_defects_ja"
LANG = "ja"
VOICE = "ja-JP-NanamiNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Japanese script for the voice. Longest first.
SPOKEN = {
    "Zero Defects": "ゼロディフェクト",
    "Poka Yoke": "ポカヨケ",
    "Crosby": "クロスビー",
    "Jidoka": "自働化",
    "Andon": "アンドン",
    "PFMEA": "PFMEA",
    "DPMO": "DPMO",
    "Cpk": "Cpk",
    "PPM": "PPM",
    "FPY": "FPY",
    "SOP": "SOP",
    "SKU": "SKU",
    "Cp": "Cp",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "コネクター一つが、 きちんと挿さっていませんでした。 目視検査はすべて通りました。 電話機四百台が、 手直しで戻ってきました。 よくある話ですね。 このレッスンでは、 "
    "ゼロディフェクトを学びます。 品質を正直に測る方法と、 そうしたミスを起こせなくする方法です。 携帯電話組立ラインのライン技術者、 プリヤの取り組みを追います。"
)
OUTRO_SCRIPT = (
    "覚えておきたいことは三つです。 不良は検査するだけでなく、 予防します。 明確な定義で、 正直に測ります。 そして不良が起きたら、 人ではなく仕組みを直します。 "
    "今週のアクションです。 ラインで繰り返す不良を一つ選び、 どうすれば起こせなくなるか考えてください。 このレッスンと、 エーからゼットまでの全コースの修了、 お疲れさまでした。 "
    "さっそくラインで一つ良くしてみましょう。"
)

# Each page: title, 2-5 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "Meaning & Philosophy",
        "points": [("Every defect is preventable", "すべての不良を防げるものと考えます"),
                   ("Right the first time", "最初から正しく作ることを目指します"),
                   ("Design and control the process", "工程をよく設計し"),
                   ("A discipline, not a promise", "これは規律であって")],
        "example": "Priya's line: a station now confirms the connector is seated before electrical test.",
        "example_cue": "プリヤのラインでは",
        "script": "核となる考え方です。 ゼロディフェクトは、 すべての不良を防げるものと考えます。 通常のコストとは見なしません。 各製品を、 最初から正しく作ることを目指します。 どうやって？ "
                  "工程をよく設計し、 管理することで。 これは規律であって、 何も起きない約束ではありません。 プリヤのラインでは、 電気テストの前に、 "
                  "コネクターの挿入を確認する工程があります。 この考えはどこから来たのでしょう？",
    },
    {
        "key": "p02", "num": 2, "title": "History & Business Value",
        "points": [("Crosby, 1960s: quality = meeting requirements", "フィリップ・クロスビーが"),
                   ("Lean adds built-in quality & mistake-proofing", "現代のリーンは"),
                   ("Fix the system, not the person", "人を責めずに仕組みを直します"),
                   ("Leaders remove barriers; operators stop & react", "リーダーは障害を取り除き")],
        "example": "To win leaders' support, you need to show the money.",
        "example_cue": "ただしその支持を得るには",
        "script": "フィリップ・クロスビーが、 ゼロディフェクトを、 千九百六十年代に広めました。 定義はシンプルです。 品質とは、 明確な要求事項を満たすことです。 現代のリーンは、 "
                  "品質の作り込み、 標準作業、 ミス防止を加えます。 ここが大事な転換です。 不良が起きたら、 人を責めずに仕組みを直します。 リーダーは障害を取り除き、 "
                  "作業者は止めて対応することを任されます。 ただしその支持を得るには、 お金で示す必要があります。",
    },
    {
        "key": "p03", "num": 3, "title": "Cost of Poor Quality",
        "points": [("Internal failure: scrap, rework, retest", "内部失敗には"),
                   ("External failure: warranty, returns", "外部失敗には"),
                   ("Hidden: delays, handling, lost capacity", "さらに隠れたコストもあります"),
                   ("Prevention costs far less", "予防の方がずっと安く済みます")],
        "example": "Priya's line: 400 reworked phones = ₹32,000 of direct rework — before a single late "
                   "shipment.",
        "example_cue": "先月プリヤのラインは",
        "script": "品質の悪さは、 思った以上にコストがかかります。 内部失敗には、 廃棄・手直し・再テストがあります。 外部失敗には、 保証請求と返品があります。 さらに隠れたコストもあります。 "
                  "遅れ・余分な運搬・能力の損失です。 先月プリヤのラインは、 電話機四百台を手直ししました。 直接の手直し費だけで三万二千ルピーです。 出荷遅れが出る前の話です。 "
                  "予防の方がずっと安く済みます。 品質がどこで失われるか、 どう測るのでしょう？",
    },
    {
        "key": "p04", "num": 4, "title": "FTR, FPY & RTY",
        "points": [("First Time Right: no correction at all", "一発良品とは"),
                   ("First Pass Yield: pass a step first time", "直行率とは"),
                   ("Rolled Throughput Yield: multiply every step", "総合直行率は")],
        "example": "Three stages at 98% each give only about 94% together.",
        "example_cue": "九十八パーセントの工程が三つ",
        "script": "まずは三つの歩留まり指標です。 一発良品とは、 一切の手直しなしで要求を満たすことです。 直行率とは、 工程を一回で通過した製品の割合です。 総合直行率は、 "
                  "全工程の歩留まりを掛け合わせます。 ここが落とし穴です。 九十八パーセントの工程が三つ、 良さそうに見えます。 合わせると、 約九十四パーセントにしかなりません。 "
                  "あなたのラインで、 知らぬ間に全体を下げている工程は？",
    },
    {
        "key": "p05", "num": 5, "title": "PPM, DPMO & Targets",
        "points": [("PPM: defective units per million", "PPMとは"),
                   ("DPMO: defects per million opportunities", "DPMOとは"),
                   ("Report sample size and scope", "必ずサンプル数と範囲を報告します"),
                   ("Never compare PPM with DPMO", "決して比べないこと")],
        "example": "Priya found 25 bad phones in 50,000 = 500 PPM.",
        "example_cue": "プリヤが見つけた不良は",
        "script": "不良率には、 正確な分母が必要です。 PPMとは、 百万個あたりの不良品数です。 DPMOとは、 百万機会あたりの不良数です。 だから先に、 各製品の機会を定義します。 "
                  "プリヤが見つけた不良は、 五万台中二十五台。 五百PPMです。 必ずサンプル数と範囲を報告します。 PPMとDPMOは、 決して比べないこと。 そもそも不良を作らないには？",
    },
    {
        "key": "p06", "num": 6, "title": "Quality at Source",
        "points": [("Every operation owns its output", "各工程が自分の出力に責任を持つことです"),
                   ("Next station = your customer", "次の工程をお客様と考えます"),
                   ("Check inputs and setup, follow the SOP", "まず入力と段取りを確認し"),
                   ("Wrong? Stop, segregate, escalate", "おかしいと思ったら")],
        "example": "Set-top box line: operators check the thermal pad and screw torque before a unit moves "
                   "on.",
        "example_cue": "隣のセットトップボックスラインでは",
        "script": "源流での品質とは、 各工程が自分の出力に責任を持つことです。 次の工程をお客様と考えます。 まず入力と段取りを確認し、 最新のSOPに従います。 おかしいと思ったら、 "
                  "止めて隔離し、 上に報告します。 次に流さないこと。 隣のセットトップボックスラインでは、 作業者が放熱パッドとねじトルクを確認し、 製品を次へ送ります。 後の検査では、 "
                  "不安定な工程は救えません。 それでも人がミスをしたら？",
    },
    {
        "key": "p07", "num": 7, "title": "Poka Yoke",
        "points": [("Poka Yoke = mistake-proofing", "ミス防止という意味です"),
                   ("Make errors impossible, or catch them", "形状・インターロック・センサーで"),
                   ("Prevention beats a warning label", "警告ラベルより予防が勝ります"),
                   ("Challenge with good & bad samples", "各装置を良品と不良品で")],
        "example": "Priya's battery-connector fixture only fits one way; the phone can't move on until the "
                   "check is recorded.",
        "example_cue": "プリヤが加えたのは",
        "script": "そこでポカヨケの出番です。 ミス防止という意味です。 形状・インターロック・センサーで、 ミスを不可能にするか、 すぐに検出します。 警告ラベルより予防が勝ります。 "
                  "警告は記憶に頼るからです。 プリヤが加えたのは、 一方向にしか入らない、 電池コネクター治具です。 確認が記録されるまで、 電話機は次へ進めません。 各装置を良品と不良品で、 "
                  "毎シフト試験します。 それでも問題が起きたら、 どうなるでしょう？",
    },
    {
        "key": "p08", "num": 8, "title": "Jidoka, Andon & Response",
        "points": [("Jidoka: the process stops itself", "自働化とは"),
                   ("Andon makes the problem visible", "アンドンの信号で問題が見え"),
                   ("Clear stop criteria, a named owner", "明確な停止基準と"),
                   ("Restart only when the cause is controlled", "原因を抑えて初めて再開します")],
        "example": "An audio tester flags repeated channel imbalance: the line stops and suspect units are "
                   "held.",
        "example_cue": "音響テスターが",
        "script": "自働化とは、 工程が異常を検知して自ら止まることです。 アンドンの信号で問題が見え、 適任者がすぐ対応します。 明確な停止基準と、 アンドン呼び出しごとの担当者が必要です。 "
                  "音響テスターが、 チャンネル不均衡を何度も検出したとします。 ラインは止まり、 疑わしい製品は保留されます。 治具を点検し、 原因を抑えて初めて再開します。 "
                  "止めるのは失敗ではありません。 問題を隠すことが失敗です。",
    },
    {
        "key": "p09", "num": 9, "title": "Standard Work & Audits",
        "points": [("Standard work: best, safest method", "標準作業によってです"),
                   ("Verify the first unit after changeover", "初品を確認します"),
                   ("Layered audits confirm controls", "そして階層別工程監査で"),
                   ("Audit controls, not paperwork", "管理そのものを監査します")],
        "example": "Firmware release needs the approved image, a recipe match and a checksum.",
        "example_cue": "ファームウェア工程では",
        "script": "良い結果をどう安定させるでしょう？ 標準作業によってです。 点検・設定・トレーサビリティを含む、 今の最善で最も安全な方法です。 見える所に置き、 段取り替えのたびに、 "
                  "初品を確認します。 そして階層別工程監査で、 重要な管理が機能しているか確かめます。 管理そのものを監査します。 書類ではありません。 ファームウェア工程では、 "
                  "リリースに承認済みイメージ、 レシピの一致とチェックサムが必要です。 工程自体の安定度はどうでしょう？",
    },
    {
        "key": "p10", "num": 10, "title": "SPC & Process Capability",
        "points": [("SPC: normal variation vs real signals", "通常のばらつきと"),
                   ("Cp: spread vs specification", "Cpは工程のばらつきを"),
                   ("Cpk: also checks centering", "Cpkは中心にあるかも確認します"),
                   ("Only with a stable process & calibrated gauge", "どちらも意味を持つのは")],
        "example": "Screw torque on Priya's line: tight, centered variation gives Cpk ≈ 1.33. That's "
                   "capable.",
        "example_cue": "例えばプリヤのラインのねじトルクです",
        "script": "統計的工程管理が、 それに答えます。 通常のばらつきと、 対処が必要な本当の信号を分けます。 Cpは工程のばらつきを、 規格と比べます。 Cpkは中心にあるかも確認します。 "
                  "どちらも意味を持つのは、 工程が安定し、 ゲージが校正済みのときだけです。 例えばプリヤのラインのねじトルクです。 ばらつきが小さく中心にあれば、 "
                  "Cpkは約一点三三になります。 能力は十分です。 リスクを事前にどう見抜くでしょう？",
    },
    {
        "key": "p11", "num": 11, "title": "PFMEA & Control Plans",
        "points": [("PFMEA: how each step can fail, and why", "各工程がどう失敗するか"),
                   ("Control Plan turns it into real checks", "次に管理計画が"),
                   ("Method · frequency · owner · reaction", "各点検には方法と頻度"),
                   ("Update both after real failures", "両方を更新しましょう")],
        "example": "Missing insulation pad can cause a short → presence interlock + stop-and-hold rule.",
        "example_cue": "音響機器では",
        "script": "工程エフエムイーエーを使います。 各工程がどう失敗するか、 なぜ起きるか、 何が防ぎ、 検出するかを問います。 次に管理計画が、 それを実際の点検に変えます。 "
                  "各点検には方法と頻度、 担当者と対応を決めます。 音響機器では、 絶縁パッドが欠けるとショートします。 そこでエフエムイーエーから、 有無検知インターロックと、 "
                  "明確な停止・保留ルールが生まれます。 実際の不良から学ぶたびに、 両方を更新しましょう。",
    },
    {
        "key": "p12", "num": 12, "title": "Root Cause Analysis",
        "points": [("Define the problem precisely", "問題の正確な定義から始まります"),
                   ("Contain suspect stock first", "まず疑わしい在庫を封じ込めます"),
                   ("Facts, five whys, controlled tests", "次に事実となぜなぜ"),
                   ("Why did it happen? Why wasn't it stopped?", "対策は二つの問いに答える必要があります")],
        "example": "Priya's team traced their charging failures to loose connector seating.",
        "example_cue": "プリヤのチームは",
        "script": "正しく掘り下げれば、 不良は教えてくれます。 根本原因分析は、 問題の正確な定義から始まります。 まず疑わしい在庫を封じ込めます。 次に事実となぜなぜ、 "
                  "管理された試験を使います。 推測は使いません。 対策は二つの問いに答える必要があります。 なぜ不良が起きたのか？ なぜ管理で止められなかったのか？ プリヤのチームは、 "
                  "充電不良の原因を、 コネクター挿入の緩みと突き止めました。 次の手を見てみましょう。",
    },
    {
        "key": "p13", "num": 13, "title": "Case Study: Mobile Phone",
        "points": [("1,200 of 40,000 failed: 3%", "四万台中千二百台が"),
                   ("Data split by lot, fixture, station, shift", "チームはデータを分けました"),
                   ("Keyed fixture + automatic seating check", "そこで試したのは"),
                   ("FMEA and SOP updated", "エフエムイーエーを更新し")],
        "example": "Failures fell to 0.5% — an 83% reduction.",
        "example_cue": "不良は〇・五パーセントに減りました",
        "script": "プリヤの事例です。 四万台中千二百台が、 最初の充電テストで不良になりました。 不良率は三パーセントです。 チームはデータを分けました。 "
                  "コネクターロット・治具・工程・シフト別です。 傾向は治具を示しました。 そこで試したのは、 キー付き治具と自動挿入チェックです。 不良は〇・五パーセントに減りました。 "
                  "八十三パーセントの削減です。 定着の決め手は何でしょう？ エフエムイーエーを更新し、 SOPも改めました。",
    },
    {
        "key": "p14", "num": 14, "title": "Set-Top Box & Audio",
        "points": [("Same thinking, tailored controls", "管理を合わせるだけです"),
                   ("Set-top box: firmware matched to SKU", "だからファームウェアを"),
                   ("Audio: keyed connectors, golden units", "キー付きコネクターと基準品チェックで"),
                   ("Packing: serial matched to carton", "梱包では")],
        "example": "Set-top box: firmware, power, labels. Audio: polarity, sealing, channel balance.",
        "example_cue": "セットトップボックスの不良は",
        "script": "同じ考え方は、 どの製品群にも使えます。 管理を合わせるだけです。 セットトップボックスの不良は、 ファームウェア・電源・ラベルが多いです。 だからファームウェアを、 "
                  "SKUに合わせ、 誤書き込みを防ぎます。 音響機器の不良は、 スピーカー極性・密閉・チャンネルバランスです。 キー付きコネクターと基準品チェックで、 防ぎます。 梱包では、 "
                  "システムが各シリアルを箱と照合します。 あなたのラインでは、 まず何を守りますか？",
    },
    {
        "key": "p15", "num": 15, "title": "KPIs & 90-Day Roadmap",
        "points": [("Lagging: FPY, PPM, cost of poor quality", "結果指標を見ましょう"),
                   ("Leading: challenge tests, audit scores", "先行する管理指標も見ます"),
                   ("Days 1–30: baseline and contain", "最初の三十日で"),
                   ("Days 31–60: root causes, pilot Poka Yoke", "次の三十日で"),
                   ("Days 61–90: verify gains, deploy everywhere", "最後の三十日で")],
        "example": "Last 30 days: verify the gains and deploy them on every line.",
        "example_cue": "最後の三十日で",
        "script": "最後に日々の管理に組み込みます。 結果指標を見ましょう。 FPY・PPM・品質不良コストなどです。 先行する管理指標も見ます。 インターロック試験や監査点数です。 "
                  "簡単な九十日計画です。 最初の三十日で、 現状把握と封じ込めです。 次の三十日で、 根本原因を探し、 ポカヨケを試行します。 最後の三十日で、 効果を確認し、 "
                  "全ラインに展開します。",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Every defect preventable", "icon": "shield", "with": 0},
        {"label": "Right the first time", "icon": "check", "tone": "good", "with": 1},
        {"label": "Design the process", "icon": "gear", "with": 2},
        {"label": "A discipline", "icon": "clipboard", "with": 3}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Connector seated?", "icon": "sensor", "with": "example"},
            {"label": "Then electrical test", "icon": "test", "tone": "good", "with": "example"}]}},
    "p02": {"type": "timeline", "items": [
        {"label": "Quality = meeting requirements", "sub": "Crosby, 1960s", "icon": "clipboard", "with": 0},
        {"label": "Built-in quality, mistake-proofing", "sub": "Modern Lean", "icon": "key", "with": 1},
        {"label": "Fix the system, not the person", "sub": "Today", "icon": "gear", "with": 2}]},
    "p03": {"type": "icons", "items": [
        {"label": "Internal", "sub": "Scrap, rework, retest", "icon": "trash", "tone": "bad", "with": 0},
        {"label": "External", "sub": "Warranty, returns", "icon": "box", "tone": "bad", "with": 1},
        {"label": "Hidden", "sub": "Delays, handling, capacity", "icon": "clock", "tone": "bad", "with": 2}],
        "then": {"type": "stat", "value": 32000, "prefix": "₹", "icon": "wrench", "label": "of direct rework",
                 "unit": "400 phones reworked in one month", "with": "example"}},
    "p04": {"type": "icons", "items": [
        {"label": "First Time Right", "sub": "No correction at all", "icon": "check", "with": 0},
        {"label": "First Pass Yield", "sub": "Pass a step first time", "icon": "test", "with": 1},
        {"label": "Rolled Throughput Yield", "sub": "Multiply every step", "icon": "sequence", "with": 2}],
        "then": {"type": "bars", "label": "", "note": "98% × 98% × 98% ≈ 94%", "suffix": "%", "with": "example", "items": [
            {"label": "Stage 1", "value": 98, "with": "example"},
            {"label": "Stage 2", "value": 98, "with": "example"},
            {"label": "Stage 3", "value": 98, "with": "example"},
            {"label": "Together", "value": 94, "tone": "bad", "with": "example"}]}},
    "p05": {"type": "versus", "items": [
        {"label": "PPM", "sub": "Defective units per million", "icon": "count", "with": 0},
        {"label": "DPMO", "sub": "Defects per million opportunities", "icon": "search", "with": 1}],
        "then": {"type": "stat", "value": 500, "suffix": " PPM", "icon": "count", "label": "25 bad phones in 50,000",
                 "unit": "Always report sample size and scope", "with": "example"}},
    "p06": {"type": "flow", "items": [
        {"label": "Own your output", "icon": "hand", "with": 0},
        {"label": "Next station = customer", "icon": "person", "with": 1},
        {"label": "Inputs, setup, SOP", "icon": "clipboard", "with": 2},
        {"label": "Stop, segregate, escalate", "icon": "warning", "tone": "bad", "with": 3}]},
    "p07": {"type": "ladder", "top": "STRONGEST", "bottom": "WEAKEST", "items": [
        {"label": "Make it impossible", "icon": "key", "with": 1},
        {"label": "Catch it instantly", "icon": "sensor", "with": 1},
        {"label": "Warning label", "icon": "warning", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Fixture fits one way", "icon": "shape", "with": "example"},
            {"label": "Check recorded", "icon": "clipboard", "with": "example"},
            {"label": "Only then the phone moves on", "icon": "check", "tone": "good", "with": "example"}]}},
    "p08": {"type": "flow", "items": [
        {"label": "Abnormality detected", "sub": "Jidoka", "icon": "sensor", "with": 0},
        {"label": "Andon: make it visible", "icon": "warning", "with": 1},
        {"label": "Stop, hold suspects", "icon": "lock", "tone": "bad", "with": "example"},
        {"label": "Restart when controlled", "icon": "check", "tone": "good", "with": 3}]},
    "p09": {"type": "doc", "items": [
        {"label": "Standard work · Firmware station", "icon": "label", "with": 0},
        {"label": "First unit verified after changeover", "icon": "check", "with": 1},
        {"label": "Approved image + recipe match", "icon": "chip", "with": "example"},
        {"label": "Checksum before release", "icon": "lock", "with": "example"},
        {"label": "Layered audit: controls, not paperwork", "icon": "search", "with": 3}]},
    "p10": {"type": "icons", "items": [
        {"label": "Noise vs real signal", "icon": "wave", "with": 0},
        {"label": "Cp: spread vs spec", "icon": "scale", "with": 1},
        {"label": "Cpk: centered too", "icon": "pin", "with": 2},
        {"label": "Stable process, calibrated gauge", "icon": "gear", "with": 3}],
        "then": {"type": "stat", "value": 1.33, "decimals": 2, "icon": "screw", "label": "Cpk on screw torque",
                 "unit": "Tight, centered variation: capable", "with": "example"}},
    "p11": {"type": "flow", "items": [
        {"label": "PFMEA: how it can fail", "icon": "search", "with": 0},
        {"label": "Control Plan: real checks", "icon": "clipboard", "with": 1},
        {"label": "Method · frequency · owner · reaction", "icon": "person", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Missing insulation pad", "sub": "Can cause a short", "icon": "warning", "tone": "bad", "with": "example"},
            {"label": "Presence interlock", "icon": "sensor", "with": "example"},
            {"label": "Stop-and-hold rule", "icon": "lock", "tone": "good", "with": "example"}]}},
    "p12": {"type": "flow", "items": [
        {"label": "Define precisely", "icon": "clipboard", "with": 0},
        {"label": "Contain suspect stock", "icon": "lock", "with": 1},
        {"label": "Facts, five whys, tests", "icon": "test", "with": 2},
        {"label": "Why made? Why not stopped?", "icon": "search", "tone": "good", "with": 3}]},
    "p13": {"type": "stat", "value": 3, "suffix": "%", "icon": "power", "label": "failed the first charging test",
            "unit": "1,200 of 40,000 phones", "with": 0,
            "then": {"type": "compare", "before": {"label": "Before", "value": 3}, "after": {"label": "After", "value": 0.5},
                     "decimals": 1, "suffix": "%", "unit": "phones failing the first charging test",
                     "note": "An 83% reduction", "with": "example"}},
    "p14": {"type": "icons", "items": [
        {"label": "Set-top box", "sub": "Firmware matched to SKU", "icon": "chip", "with": 1},
        {"label": "Audio", "sub": "Keyed connectors, golden units", "icon": "wave", "with": 2},
        {"label": "Packing", "sub": "Serial matched to carton", "icon": "barcode", "with": 3}]},
    "p15": {"type": "timeline", "items": [
        {"label": "Baseline and contain", "sub": "Days 1–30", "icon": "lock", "with": 2},
        {"label": "Root causes, pilot Poka Yoke", "sub": "31–60", "icon": "search", "with": 3},
        {"label": "Verify gains, deploy everywhere", "sub": "61–90", "icon": "chartUp", "with": 4}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "970 of 1,000 units pass the first test with no rework. What is the First Pass Yield?",
        "options": ["3%", "97%", "9.7 per unit"],
        "correct": 1,
        "explanation": "FPY = first-pass accepted ÷ total = 970 ÷ 1,000 = 97%. It counts only the units that "
                       "passed the first time, with no rework.",
        "q_script": "確認問題です。 千台中九百七十台が、 手直しなしで最初のテストに合格しました。 直行率は？ 少し考えてください。",
        "a_script": "九十七パーセントです。 直行率は、 最初に合格した台数だけを、 全数で割ります。",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "An audio line finds reversed speaker polarity on 30 units this shift. What should the "
                    "team do FIRST?",
        "options": ["Retrain the operator and carry on", "Stop, contain suspect units, then find the root cause",
                    "Add a warning label to the speaker", "Increase final inspection"],
        "correct": 1,
        "explanation": "Contain first: stop and hold suspect units back to the last good point. Then find the "
                       "root cause and prevent it, e.g. with a keyed polarity connector. Blame, labels and extra "
                       "inspection don't stop it recurring.",
        "q_script": "もう一問、 場面問題です。 音響ラインで、 スピーカーの逆極性が、 このシフトで三十台見つかりました。 チームがまずすべきことは？ 考えてみてください。",
        "a_script": "まず止めて、 疑わしい製品を封じ込めます。 次に根本原因を見つけ、 例えばキー付き極性コネクターで防ぎます。 非難・ラベル・追加検査では、 再発は止まりません。",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
