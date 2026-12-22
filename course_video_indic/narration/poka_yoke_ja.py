"""poka_yoke in Japanese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Japanese neural female voice (ja-JP-NanamiNeural).

  bash tools/build_hindi.sh poka_yoke_ja --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "pk_ja"
NAME = "poka_yoke_ja"
LANG = "ja"
VOICE = "ja-JP-NanamiNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Japanese script for the voice. Longest first.
SPOKEN = {
    "Shigeo Shingo": "新郷重夫",
    "Poka Yokes": "ポカヨケ",
    "Poka Yoke": "ポカヨケ",
    "Pareto": "パレート",
    "QRQC": "QRQC",
    "FMEA": "FMEA",
    "NVR": "NVR",
    "MES": "MES",
    "SOP": "SOP",
    "PPM": "PPM",
    "SMT": "SMT",
    "BOM": "BOM",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "ビデオレコーダー十八台が、 ネジが欠けたまま出荷されました。 作業者は熟練していて、 慎重でした。 ただ、 人間だったのです。 よくある話ですね。 このレッスンでは、 "
    "ポカヨケ、 つまりミス防止を学びます。 間違った動作ができない、 またはすぐ見つかる工程の作り方です。 NVR組立ラインの工程技術者ディヴィヤが、 "
    "品質から記憶頼みをなくす様子を追います。"
)
OUTRO_SCRIPT = (
    "では、 覚えておくことは三つです。 ミスは予測できるので、 設計でなくします。 検出より防止、 警告より検出を選びます。 そして、 全装置を不良サンプルで試し、 "
    "まだ効くことを確かめます。 今週のアクションです。 記憶に頼っているチェックを、 ラインで一つ見つけ、 そのポカヨケを描いてみましょう。 このレッスン、 お疲れさまでした。 "
    "次は、 QRQC、 迅速対応品質管理を学びます。"
)

# Each page: title, 2-5 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Poka Yoke Is",
        "points": [("Japanese for mistake-proofing", "ポカヨケとは"),
                   ("Don't rely on memory", "人の記憶に頼ってはいけません"),
                   ("Wrong action impossible, or seen instantly", "工程の設計で")],
        "example": "Divya replaced a 'check orientation' sticker with a keyed connector. A sticker warns. A "
                   "key prevents.",
        "example_cue": "ディヴィヤのラインには",
        "script": "基本の考え方です。 ポカヨケとは、 ミス防止のことです。 人の記憶に頼ってはいけません。 工程の設計で、 間違った動作を起こさない、 またはすぐわかるようにします。 "
                  "ディヴィヤのラインには、 コネクターの向きを確認、 というシールがありました。 それを、 キー付きコネクターに替えました。 一方向にしか入りません。 シールは警告するだけ。 "
                  "キーは防ぎます。 では、 この考えはどこから来たのでしょう？",
    },
    {
        "key": "p02", "num": 2, "title": "Error vs Defect",
        "points": [("From the Toyota Production System", "ポカヨケは"),
                   ("Error: the wrong action", "ミスは間違った動作"),
                   ("Defect: the bad product that follows", "不良は"),
                   ("Stop the error before it's a defect", "ミスが不良になる前に止めます")],
        "example": "End-of-line inspection finds problems after the labor and parts are spent.",
        "example_cue": "最終検査で見つかるのは",
        "script": "ポカヨケは、 トヨタ生産方式の中で、 技術者の新郷重夫が育てました。 彼の気づきはシンプルで、 ミスと不良を分けて考えることです。 ミスは間違った動作、 "
                  "たとえばコネクターの逆差しです。 不良は、 その結果できる悪い製品です。 ミスが不良になる前に止めます。 最終検査で見つかるのは、 工数と部品を使った後です。 "
                  "そこまで待つ必要がありますか？",
    },
    {
        "key": "p03", "num": 3, "title": "The Control Hierarchy",
        "points": [("1 Eliminate: asymmetric locating pins", "最善は"),
                   ("2 Prevent: barcode interlock", "次は"),
                   ("3 Detect and stop: missing-screw sensor", "検出して止めること"),
                   ("4 Warn: an alarm", "さらに弱いのが"),
                   ("5 Inspect later — weakest", "最も弱いのは")],
        "example": "Choose controls by how reliably they stop errors — not by how easy they are to install.",
        "example_cue": "対策は",
        "script": "対策の強さは同じではありません。 強い順です。 最善は、 ミスの機会をなくすこと。 非対称の位置決めピンなどです。 次は、 間違った動作を防ぐこと。 "
                  "バーコードのインターロックなどです。 検出して止めること。 ネジ欠品検出センサーなどです。 さらに弱いのが、 警報です。 最も弱いのは、 後の検査です。 対策は、 "
                  "設置の手軽さでなく、 ミスを確実に止めるかで選びます。 今のチェックは、 どのレベルですか？",
    },
    {
        "key": "p04", "num": 4, "title": "Engineering Rules",
        "points": [("A positive pass signal, not 'no alarm'", "一つ目"),
                   ("Fail safe on power or sensor loss", "二つ目、 対策はフェイルセーフにします"),
                   ("Bypass: rare, logged, time-limited", "三つ目"),
                   ("Test it with wrong conditions", "四つ目")],
        "example": "Divya pulled the sensor cable during a trial. The fixture stayed locked.",
        "example_cue": "ディヴィヤは試験中に",
        "script": "技術上のルールは四つです。 一つ目、 警報がないことではなく、 合格の信号を確認します。 二つ目、 対策はフェイルセーフにします。 電源やセンサーが失われたら、 止まります。 "
                  "三つ目、 バイパスはまれにし、 記録し、 時間を限ります。 四つ目、 間違った条件で試すまで、 効くと言ってはいけません。 ディヴィヤは試験中に、 "
                  "センサーのケーブルを抜きました。 治具はロックされたままでした。 では、 ポカヨケにはどんな種類がありますか？",
    },
    {
        "key": "p05", "num": 5, "title": "Three Methods",
        "points": [("Contact: shape, size, position", "接触式は"),
                   ("Fixed value: the right count", "定数式は"),
                   ("Motion step: the right sequence", "動作ステップ式は")],
        "example": "Orientation problem → contact. Missing part → fixed value. Scan, program, test, label in "
                   "order → motion step.",
        "example_cue": "向きの問題なら",
        "script": "代表的な方法は三つです。 接触式は、 形や大きさ、 位置で正誤を見分けます。 非対称の受け治具がその例です。 定数式は、 数を確認します。 "
                  "ネジ六本すべてが必要なカウンターなどです。 動作ステップ式は、 順序を確認します。 スキャン、 書き込み、 テスト、 ラベル貼り、 この順番です。 "
                  "どれも防止にも検出にも使えます。 向きの問題なら、 接触式。 部品の欠品なら、 定数式です。",
    },
    {
        "key": "p06", "num": 6, "title": "Human Error Is Predictable",
        "points": [("Human errors are predictable", "ヒューマンエラーは予測できます"),
                   ("Skip, wrong part, reversed, out of order", "人は工程を飛ばし"),
                   ("Ask what made it possible, not who", "問うべきは")],
        "example": "Wrong firmware → similar recipe names → model chosen by hand → MES scan not linked to "
                   "the programmer.",
        "example_cue": "ディヴィヤは",
        "script": "ヒューマンエラーは予測できます。 だから、 システムのリスクとして扱います。 人は工程を飛ばし、 部品を取り違え、 逆に付け、 順番を間違えます。 設定を誤入力し、 "
                  "ラベルを混同します。 問うべきは、 誰がではなく、 何がミスを可能にしたかです。 ディヴィヤは、 ファームウェアの誤りを、 似た名前のレシピまでたどりました。 "
                  "機種は手で選んでいました。 MESのスキャンが、 書き込み機とつながっていなかったのです。 もう対策がわかりますか？",
    },
    {
        "key": "p07", "num": 7, "title": "An 8-Step Design Method",
        "points": [("Define, observe, measure, find the cause", "不良を定義します"),
                   ("Choose the simplest robust idea", "最もシンプルで確実な案を選びます"),
                   ("Prototype and challenge with bad parts", "試作品を作り"),
                   ("Update the SOP, train, monitor", "そしてSOPを更新し")],
        "example": "Agree success before installing: wrong parts rejected, good parts pass, pace still "
                   "holds.",
        "example_cue": "何かを設置する前に",
        "script": "部門横断のチームで、 八つのステップで進めます。 不良を定義します。 実際の作業を観察し、 どこでミスが起きるか見つけます。 現状を測り、 原因を見つけます。 "
                  "最もシンプルで確実な案を選びます。 試作品を作り、 良品と不良品で試します。 そしてSOPを更新し、 教育し、 監視を続けます。 何かを設置する前に、 成功の姿を合意します。 "
                  "誤った部品ははじかれ、 良品は通り、 作業ペースも保てることです。",
    },
    {
        "key": "p08", "num": 8, "title": "Assembly Applications",
        "points": [("Torque signal linked to the work order", "彼女は"),
                   ("Fixture releases only when every screw is good", "治具は"),
                   ("Keyed connectors, gasket sensor", "キー付きコネクターも追加し")],
        "example": "Missing screws: 18 in 10,000 → 1 in 10,000, about 94% fewer.",
        "example_cue": "ネジ欠品は、 一万台あたり十八台から一台に減りました",
        "script": "では、 ディヴィヤの組立ラインを見ましょう。 最大の問題はネジ欠品でした。 彼女は、 ドライバーのトルク信号を、 作業指示に紐づけました。 治具は、 "
                  "全ネジが良好な結果のときだけ解除されます。 マグネットトレイでは、 証明できませんでした。 ネジ欠品は、 一万台あたり十八台から一台に減りました。 "
                  "約九十四パーセントの削減です。 キー付きコネクターも追加し、 閉じる前のガスケットセンサーも付けました。 中の基板はどうでしょう？",
    },
    {
        "key": "p09", "num": 9, "title": "SMT and Test Applications",
        "points": [("Every feeder reel scanned against the BOM", "だから、 フィーダーのリールはすべて"),
                   ("Program version checked before start", "プログラムのバージョンは"),
                   ("Serial bound to model, firmware, pass record", "テストでは"),
                   ("Network drop must never 'pass'", "そして、 ネットワークが切れても")],
        "example": "Divya's tester can't print a label without a pass record for that serial.",
        "example_cue": "ディヴィヤのテスターは",
        "script": "基板ラインでは、 設定の誤りで、 何千もの不良がすぐに出ます。 だから、 フィーダーのリールはすべて、 部品表とスキャン照合します。 プログラムのバージョンは、 "
                  "機械が動く前に確認します。 テストでは、 各シリアル番号を、 機種、 ファームウェア、 合格記録と紐づけます。 ディヴィヤのテスターは、 "
                  "その記録がないとラベルを印刷できません。 そして、 ネットワークが切れても、 誤った合格が出ないようにします。 皆さんのラインは、 そう試しましたか？",
    },
    {
        "key": "p10", "num": 10, "title": "Packing and Dispatch",
        "points": [("Serial scan + carton label match", "だから、 シリアルをスキャンし"),
                   ("Accessories counted before closing", "付属品を数えます"),
                   ("Weight checks have blind spots", "重量チェックは役立ちますが"),
                   ("Barcodes can be defeated", "バーコードは、 自動でミス防止になるわけではありません")],
        "example": "A wrong adapter weighed the same as the right one — a shaped kit tray caught it.",
        "example_cue": "ディヴィヤは、 正しいものと同じ重さの",
        "script": "完璧な製品でも、 梱包で苦情になることがあります。 だから、 シリアルをスキャンし、 箱のラベルと照合し、 箱を閉じる前に、 付属品を数えます。 重量チェックは役立ちますが、 "
                  "死角があります。 ディヴィヤは、 正しいものと同じ重さの、 違うアダプターを見つけました。 代わりに見つけたのは、 形を合わせたキットトレイでした。 また、 バーコードは、 "
                  "自動でミス防止になるわけではありません。 重複ラベルや手動の上書きで、 無効になります。 対策は、 必ず高くつくのでしょうか？",
    },
    {
        "key": "p11", "num": 11, "title": "Low-Cost & Safe",
        "points": [("Simple: pins, guides, switches, trays", "ピン、 ガイド、 リミットスイッチ"),
                   ("Never create a pinch point", "装置で、 挟まれ箇所を作ってはいけません"),
                   ("Quality sensors aren't safety systems", "普通の品質センサーは"),
                   ("Plan cleaning and calibration", "清掃と校正の計画も立てます")],
        "example": "Divya's best device cost ₹1,200: two pins that stop the rear panel going on upside down.",
        "example_cue": "ディヴィヤの最高の装置は",
        "script": "そんなことはありません。 最高のポカヨケの多くはシンプルです。 ピン、 ガイド、 リミットスイッチ、 カウントトレイ、 限界ゲージ。 ディヴィヤの最高の装置は、 "
                  "千二百ルピーでした。 背面パネルの上下逆の取付を防ぐピン二本です。 ただし安全第一です。 装置で、 挟まれ箇所を作ってはいけません。 普通の品質センサーは、 "
                  "安全装置ではありません。 清掃と校正の計画も立てます。 では、 どう定着させますか？",
    },
    {
        "key": "p12", "num": 12, "title": "FMEA, Control Plan & Audits",
        "points": [("FMEA: link to the failure mode", "FMEAでは"),
                   ("Control plan: method and reaction", "管理計画書には"),
                   ("Standard work: pass signal, who resets", "標準作業では"),
                   ("Audit with a known bad sample", "既知の不良サンプルを流し")],
        "example": "Divya feeds every device a known bad sample, every shift.",
        "example_cue": "ディヴィヤは毎シフトそうしています",
        "script": "すべての装置を、 品質システムに組み込みます。 FMEAでは、 対策する故障モードと紐づけます。 管理計画書には、 方法と処置を書きます。 標準作業では、 合格の状態と、 "
                  "誰が装置をリセットできるかを示します。 そして監査します。 装置があるかを見るだけでは不十分です。 既知の不良サンプルを流し、 はじくことを確認します。 "
                  "ディヴィヤは毎シフトそうしています。 効果はどう測りますか？",
    },
    {
        "key": "p13", "num": 13, "title": "KPIs & Savings",
        "points": [("Defect PPM and escapes down", "不良PPMと顧客流出は下がるはずです"),
                   ("First pass yield up", "直行率は上がるはずです"),
                   ("Watch false rejects", "そして誤判定に注意します")],
        "example": "60,000 units/month, defects cut from 0.8% to 0.2% ≈ ₹65,000 saved a month, minus running "
                   "cost.",
        "example_cue": "ディヴィヤのラインは",
        "script": "結果と、 装置の健全性の両方を測ります。 不良PPMと顧客流出は下がるはずです。 直行率は上がるはずです。 そして誤判定に注意します。 良品をはじき続けるセンサーは、 "
                  "バイパスを招きます。 ディヴィヤのラインは、 月六万台を生産します。 不良を一パーセント近くから、 その四分の一に減らすと、 月約六万五千ルピーの節約です。 "
                  "そこから運用コストを引きます。",
    },
    {
        "key": "p14", "num": 14, "title": "90-Day Roadmap",
        "points": [("Weeks 1–2: top failure modes + baseline", "最初の二週間で"),
                   ("Weeks 3–4: design options, agree logic", "次の二週間で"),
                   ("Month 2: pilot one station", "二か月目は"),
                   ("Month 3: document, train, copy", "最後の月に")],
        "example": "Test every wrong condition you know during the pilot.",
        "example_cue": "知っている誤条件をすべて試します",
        "script": "シンプルな九十日計画です。 最初の二週間で、 パレートとFMEAから、 主な故障モードを選び、 基準値を決めます。 次の二週間で、 案を設計し、 ロジックを合意します。 "
                  "二か月目は、 一つの工程で試行し、 知っている誤条件をすべて試します。 最後の月に、 文書を更新し、 教育して、 他のラインに横展開します。 それぞれ、 誰が担当しますか？",
    },
    {
        "key": "p15", "num": 15, "title": "Release Checklist",
        "points": [("Failure mode clear, with a baseline", "故障モードは明確で"),
                   ("Safety and ergonomics reviewed", "安全と人間工学は確認しましたか"),
                   ("Bad samples tested on every model", "不良サンプルで、 全機種を試験しましたか"),
                   ("Power loss, offline, bypass handled", "停電、 オフライン、 バイパスに対応できますか")],
        "example": "Production owns the station. Engineering designs it. Quality challenge-tests it.",
        "example_cue": "ステーションは製造部門の担当です",
        "script": "ステーションは製造部門の担当です。 技術部門が設計し、 品質部門が試験で検証します。 装置を出す前に、 最終チェックリストで確認します。 故障モードは明確で、 "
                  "基準値はありますか？ 安全と人間工学は確認しましたか？ 不良サンプルで、 全機種を試験しましたか？ 停電、 オフライン、 バイパスに対応できますか？ 最高のポカヨケは、 "
                  "正しい動作を自然にし、 間違いを不可能にします。",
    },
]

# The picture beside each page's boxes (same layouts and icons as English, Japanese
# labels). Items appear with their box: `with` = box index or "example".
VISUALS = {
    "p01": {"type": "versus", "items": [
        {"label": "A sticker warns", "sub": "'Check orientation'", "icon": "sticker", "with": "example"},
        {"label": "A key prevents", "sub": "Fits only one way", "icon": "key", "with": "example"}]},
    "p02": {"type": "flow", "stop": {"after": 0, "label": "STOP HERE", "with": 3}, "items": [
        {"label": "Error", "sub": "The wrong action", "icon": "hand", "tone": "bad", "with": 1},
        {"label": "Defect", "sub": "The bad product", "icon": "cross", "tone": "bad", "with": 2},
        {"label": "Found at end of line", "sub": "Labor and parts already spent", "icon": "search", "tone": "bad", "with": "example"}]},
    "p03": {"type": "ladder", "items": [
        {"label": "Eliminate", "icon": "pin"}, {"label": "Prevent", "icon": "barcode"},
        {"label": "Detect and stop", "icon": "sensor"}, {"label": "Warn", "icon": "warning"},
        {"label": "Inspect later", "icon": "search"}]},
    "p04": {"type": "icons", "items": [
        {"label": "Positive pass", "icon": "check"}, {"label": "Fail safe", "icon": "power"},
        {"label": "Bypass logged", "icon": "lock"}, {"label": "Test wrong cases", "icon": "test"}]},
    "p05": {"type": "icons", "items": [
        {"label": "Contact", "sub": "Shape, size, position", "icon": "shape"},
        {"label": "Fixed value", "sub": "The right count", "icon": "count"},
        {"label": "Motion step", "sub": "The right order", "icon": "sequence"}]},
    "p06": {"type": "flow", "items": [
        {"label": "Similar recipe names", "icon": "sticker", "tone": "bad", "with": 2},
        {"label": "Model chosen by hand", "icon": "hand", "tone": "bad", "with": 2},
        {"label": "Wrong firmware", "icon": "chip", "tone": "bad", "with": 2},
        {"label": "Fix: link the MES scan", "sub": "to the programmer", "icon": "barcode", "tone": "good", "with": "example"}]},
    "p07": {"type": "steps", "items": [
        {"label": "Define", "with": 0}, {"label": "Observe", "with": 0},
        {"label": "Measure", "with": 0}, {"label": "Find the cause", "with": 0},
        {"label": "Choose an idea", "with": 1}, {"label": "Prototype", "with": 2},
        {"label": "Challenge it", "with": 2}, {"label": "Standardize", "with": 3}]},
    "p08": {"type": "assembly", "label": "Divya's NVR line: the fixture counts every screw",
            "then": {"type": "compare", "before": {"label": "Before", "value": 18}, "after": {"label": "After", "value": 1},
                     "unit": "missing screws per 10,000 units", "note": "about 94% fewer"}},
    "p09": {"type": "flow", "stop": {"after": 2, "label": "NO PASS, NO LABEL", "with": "example"}, "items": [
        {"label": "Reel scanned vs BOM", "icon": "barcode", "with": 0},
        {"label": "Program version checked", "icon": "chip", "with": 1},
        {"label": "Pass record per serial", "icon": "test", "with": 2},
        {"label": "Label prints", "icon": "label", "tone": "good", "with": "example"}]},
    "p10": {"type": "versus", "items": [
        {"label": "Weight check", "sub": "Wrong adapter, same weight", "icon": "scale", "with": "example"},
        {"label": "Shaped kit tray", "sub": "Wrong adapter can't fit", "icon": "tray", "with": "example"}]},
    "p11": {"type": "stat", "value": 1200, "prefix": "₹", "icon": "pin", "label": "Two locating pins",
            "unit": "No more rear panels fitted upside down"},
    "p12": {"type": "flow", "items": [
        {"label": "FMEA", "sub": "The failure mode", "icon": "clipboard"},
        {"label": "Control plan", "sub": "Method and reaction", "icon": "shield"},
        {"label": "Standard work", "sub": "Pass signal, who resets", "icon": "person"},
        {"label": "Audit", "sub": "A known bad sample", "icon": "test", "tone": "good"}]},
    "p13": {"type": "compare", "before": {"label": "Before", "value": 0.8}, "after": {"label": "After", "value": 0.2},
            "suffix": "%", "decimals": 1, "unit": "defect rate, 60,000 units a month", "note": "≈ ₹65,000 saved a month"},
    "p14": {"type": "timeline", "items": [
        {"label": "Failure modes + baseline", "sub": "W1–2", "span": 2, "icon": "search"},
        {"label": "Design options, agree logic", "sub": "W3–4", "span": 2, "icon": "gear"},
        {"label": "Pilot one station", "sub": "Month 2", "span": 4, "icon": "test"},
        {"label": "Document, train, copy", "sub": "Month 3", "span": 4, "icon": "clipboard"}]},
    "p15": {"type": "icons", "items": [
        {"label": "Production", "sub": "Owns the station", "icon": "person", "with": "example"},
        {"label": "Engineering", "sub": "Designs it", "icon": "gear", "with": "example"},
        {"label": "Quality", "sub": "Challenge-tests it", "icon": "shield", "with": "example"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "A fixture won't release until it counts all six screws. Which Poka Yoke method is this?",
        "options": ["Contact method", "Fixed-value method", "Motion-step method"],
        "correct": 1,
        "explanation": "It confirms the correct count, so it's the fixed-value method. Contact checks shape or "
                       "position; motion-step checks sequence.",
        "q_script": "確認です。 治具は、 ネジ六本すべてを数えるまで解除されません。 これはどのポカヨケの方法ですか？ 少し考えてください。",
        "a_script": "定数式です。 正しい数を確認します。 接触式は形を、 動作ステップ式は順序を確認します。",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "A new gasket sensor rejects so many good units that operators start bypassing it. What "
                    "should the team do FIRST?",
        "options": ["Remove the sensor", "Discipline the operators",
                    "Control the bypass and fix the false rejects with verified samples",
                    "Add a reminder sign"],
        "correct": 2,
        "explanation": "False rejects invite bypass. Lock down the bypass, then improve positioning, lighting or "
                       "thresholds using known good and bad samples, and track the false-reject rate.",
        "q_script": "もう一問、 今度は事例です。 新しいガスケットセンサーが、 良品を多くはじくので、 作業者がバイパスし始めました。 チームはまず何をすべきでしょう？ 考えてみてください。",
        "a_script": "まずバイパスを管理し、 次に誤判定を直します。 既知の良品・不良品サンプルで、 センサー設定を改善します。 誤判定は、 装置のバイパスを招きます。",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
