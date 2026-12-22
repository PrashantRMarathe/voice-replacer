"""next_inspection in Japanese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Japanese neural female voice (ja-JP-NanamiNeural).

  bash tools/build_hindi.sh next_inspection_ja --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "ni_ja"
NAME = "next_inspection_ja"
LANG = "ja"
VOICE = "ja-JP-NanamiNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Japanese script for the voice. Longest first.
SPOKEN = {
    "One Point Lesson": "ワンポイントレッスン",
    "Next Inspection": "次工程検査",
    "Poka Yoke": "ポカヨケ",
    "Pareto": "パレート",
    "Jidoka": "自働化",
    "Andon": "アンドン",
    "FMEA": "FMEA",
    "CTQ": "CTQ",
    "SOP": "SOP",
    "SMT": "SMT",
    "PCB": "PCB",
    "MSA": "MSA",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "第三工程で、 コネクターが一つ緩んでいました。 誰も気づきません。 さらに四つの工程と、 最終検査、 梱包を通りました。 そしてお客様が、 箱を開けたのです。 "
    "よくある話ですね。 このレッスンでは、 次工程検査を学びます。 どの工程も次の工程を守り、 不良を発生源で止める方法です。 防犯カメララインの品質技術者、 "
    "アニタの取り組みを追います。"
)
OUTRO_SCRIPT = (
    "覚えておくことは三つです。 不良を作らない、 流さない、 受け取らない。 重要ポイントは、 できるだけ早い場所で確認し、 素早く対応します。 そして管理を、 "
    "予防に向けて上流へ移し続けます。 今週のアクションです。 ラインの引き渡しを一つ選び、 次工程がそこに何を求めるか、 書き出してください。 このレッスンの完了、 "
    "お疲れさまでした。 次はワンポイントレッスンを学びます。"
)

# One story thread: Anita's security-camera line. Assembly -> firmware -> test ->
# packing. Loose connectors and wrong labels were escaping downstream.
# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Next Inspection Is",
        "points": [("Each process protects the next one", "各工程が次の工程を守ることです"),
                   ("Confirm critical points before hand-off", "仕事を渡す前に"),
                   ("不良を作らない", "不良を作らない"),
                   ("Don't pass a defect", "不良を流さない"),
                   ("Don't accept a defect", "不良を受け取らない")],
        "example": "Anita's housing station now checks the connector lock first.",
        "example_cue": "アニタのラインでは",
        "script": "基本の考え方です。 次工程検査とは、 各工程が次の工程を守ることです。 仕事を渡す前に、 重要ポイントを確認します。 受け取る側も、 不良を黙って受け入れません。 "
                  "すぐに差し戻します。 ルールは三つです。 不良を作らない。 不良を流さない。 不良を受け取らない。 アニタのラインでは、 ハウジング工程が、 "
                  "まずコネクターのロックを確認します。 なぜこれほど大切なのでしょう？",
    },
    {
        "key": "p02", "num": 2, "title": "Why Catch It Early",
        "points": [("Defects cost more at every step", "不良は先へ進むほど"),
                   ("Early detection = fast feedback", "早期発見は"),
                   ("More inspection ≠ quality", "検査を増やしても")],
        "example": "Loose connector: seconds to fix at assembly → open, repair, retest after test → a return "
                   "at the customer.",
        "example_cue": "組立なら、 緩んだコネクターは数秒で直せます",
        "script": "不良は先へ進むほど、 高くつきます。 組立なら、 緩んだコネクターは数秒で直せます。 試験の後なら、 ハウジングを開け、 修理して再試験です。 お客様のもとでは、 返品になり、 "
                  "評判も傷つきます。 早期発見は、 素早いフィードバックにもなります。 原因がまだ新しく、 見つけやすいのです。 ただし注意があります。 検査を増やしても、 品質は生まれません。 "
                  "どこで確認すべきでしょう？",
    },
    {
        "key": "p03", "num": 3, "title": "Three Levels of Inspection",
        "points": [("Source: check the condition first", "源流検査は"),
                   ("Self: check your own output", "自主検査は"),
                   ("Next process: check before accepting", "後工程検査は")],
        "example": "Anita's line: a sensor checks orientation, the assembler confirms the lock, the tester "
                   "confirms the model.",
        "example_cue": "アニタのラインでは",
        "script": "レベルは三つです。 源流検査は、 不良を生む条件を、 起きる前に確認します。 自主検査は、 自分の出来ばえを、 作ったその場で確認することです。 後工程検査は、 受け取る側が、 "
                  "受け入れる前に確認することです。 アニタのラインでは、 センサーが向きを確認します。 組立者がロックを確認し、 試験者が機種を確認します。 最も強いレベルは？ "
                  "発生源に一番近いものです。",
    },
    {
        "key": "p04", "num": 4, "title": "The Next Process Is My Customer",
        "points": [("The next process is your customer", "次工程はお客様です"),
                   ("Right product, quantity, quality, label, timing", "必要なのは正しい製品"),
                   ("Never knowingly pass an abnormal unit", "異常品を知りながら流してはいけません"),
                   ("Raise it through Andon", "代わりにアンドンで知らせます")],
        "example": "Anita's assemblers asked the firmware team: what do you need from us?",
        "example_cue": "アニタの組立者たちは",
        "script": "引き渡しを、 販売だと考えてください。 次工程はお客様です。 必要なのは正しい製品、 正しい数量と品質、 正しいラベルとタイミングです。 だからSOPを守り、 "
                  "重要ポイントを確認します。 異常品を知りながら流してはいけません。 代わりにアンドンで知らせます。 アニタの組立者たちは、 ファームウェアチームに、 こう聞いただけです。 "
                  "私たちに何を求めますか？ 次工程に、 この質問をしたことは？",
    },
    {
        "key": "p05", "num": 5, "title": "Leaders Make It Real",
        "points": [("Leaders back anyone who stops for quality", "リーダーは品質で止めた人を支えるべきです"),
                   ("Respond quickly when called", "呼ばれたらすぐ対応すべきです"),
                   ("Record defects to learn, never to blame", "不良は学ぶために記録し")],
        "example": "An operator stopped Anita's line for a cracked lens — her manager thanked her in front "
                   "of the team.",
        "example_cue": "作業者がレンズの割れで",
        "script": "次工程検査の成否を決めるのは、 リーダーです。 問題があっても動かし続けろと迫られれば、 確認は形だけになります。 リーダーは品質で止めた人を支えるべきです。 "
                  "呼ばれたらすぐ対応すべきです。 不良は学ぶために記録し、 決して責めるためではありません。 作業者がレンズの割れで、 アニタのラインを止めたとき、 上司はチームの前で、 "
                  "作業者に感謝しました。 あなたのラインなら、 どうなるでしょう？",
    },
    {
        "key": "p06", "num": 6, "title": "Choosing What to Inspect",
        "points": [("Choose checks by risk", "だからリスクで選びます"),
                   ("Customer CTQ: function, safety, fit", "お客様が感じるものから始めます"),
                   ("FMEA and repeat escapes", "次にFMEAと"),
                   ("Where can a wrong part or label slip in?", "間違った部品や設定")],
        "example": "Anita chose four: connector lock, firmware version, housing seal and label.",
        "example_cue": "アニタが選んだのは四つです",
        "script": "すべてを同じ丁寧さで、 確認することはできません。 だからリスクで選びます。 お客様が感じるものから始めます。 機能や安全性、 はめ合いなどの、 CTQポイントです。 "
                  "次にFMEAと、 流出し続ける不良を見ます。 間違った部品や設定、 ラベルの、 混入箇所を考えます。 アニタが選んだのは四つです。 コネクターのロック、 "
                  "ファームウェアのバージョン、 ハウジングのシール、 ラベルです。 高いリスクには、 目視より予防を選びます。 良いゲートの作り方は？",
    },
    {
        "key": "p07", "num": 7, "title": "Designing an Inspection Gate",
        "points": [("Define good and bad, with samples", "まず良品と不良品の姿を決めます"),
                   ("Choose the method", "次に方法を選びます"),
                   ("Set how often you check", "確認の頻度を決めます"),
                   ("Decide the reaction in advance", "そして対応は")],
        "example": "Anita's seal gate: boundary samples on the bench and a red bin for rejects.",
        "example_cue": "アニタのシールゲートには",
        "script": "良いゲートは速くて明確で、 飛ばしにくいものです。 まず良品と不良品の姿を決めます。 できれば限度見本も使います。 次に方法を選びます。 ゲージやセンサー、 スキャン、 "
                  "目視確認です。 確認の頻度を決めます。 そして対応は、 不良が出る前に決めておきます。 アニタのシールゲートには、 作業台に見本があり、 不良品用の赤い箱もあります。 "
                  "ゲートが何かを見つけたら、 どうなるでしょう？",
    },
    {
        "key": "p08", "num": 8, "title": "The Reaction Plan",
        "points": [("Stop or signal with Andon", "アンドンで止めるか"),
                   ("Identify defect, model, serial", "不良の内容と機種"),
                   ("Contain back to the last good unit", "最後の良品まで遡って全数を封じ込めます"),
                   ("Correct, verify, prevent", "工程を直し")],
        "example": "Wrong firmware at test: every unit since the last good check was held.",
        "example_cue": "アニタの試験者が",
        "script": "対応は素早く、 順番どおりに行います。 アンドンで止めるか、 知らせます。 不良の内容と機種、 シリアルを特定します。 最後の良品まで遡って全数を封じ込めます。 工程を直し、 "
                  "再開前に最初の良品を確認します。 そして真因を見つけ、 再発を防ぎます。 アニタの試験者が、 ファームウェアの誤りを見つけたとき、 最後の良い確認以降の全数を、 "
                  "保留にしました。 あいまいな計画は、 遅れと在庫の混在を招きます。",
    },
    {
        "key": "p09", "num": 9, "title": "Lean Tools That Help",
        "points": [("Poka Yoke stops the wrong part or step", "ポカヨケは"),
                   ("Jidoka and Andon stop and call help", "自働化とアンドンは"),
                   ("Standard work makes good and bad obvious", "標準作業と目で見る基準は"),
                   ("FMEA defines risks, audits check controls", "FMEAはリスクを定め")],
        "example": "Anita swapped a visual label check for a scan match — now the wrong label can't print.",
        "example_cue": "アニタは目視のラベル確認を",
        "script": "次工程検査は、 他のリーン手法と組むと最も効果的です。 ポカヨケは、 間違った部品や作業を、 そもそも起こさせません。 自働化とアンドンは、 ラインを止めて助けを呼びます。 "
                  "標準作業と目で見る基準は、 良し悪しを一目で示します。 FMEAはリスクを定め、 監査で管理策の実施を確かめます。 アニタは目視のラベル確認を、 スキャン照合に替えました。 "
                  "今では誤ったラベルは、 印刷できません。 ほかにどこで使えるでしょう？",
    },
    {
        "key": "p10", "num": 10, "title": "Electronics Examples",
        "points": [("SMT: optical inspection, verified feeders", "SMTでは"),
                   ("Assembly: barcode for the PCB, screw counter", "組立では"),
                   ("Firmware: version interlock", "ファームウェアでは"),
                   ("Packing: weight check and scans", "梱包では")],
        "example": "Each check sits right after the step it protects. Final inspection is the last safety "
                   "net.",
        "example_cue": "各確認は守る工程のすぐ後にあります",
        "script": "ラインを歩いてみましょう。 SMTでは、 自動光学検査が基板を確認し、 フィーダーも検証します。 組立では、 バーコードで正しいPCBを確認し、 "
                  "カウンターでネジを全数確認します。 ファームウェアでは、 インターロックが、 出荷前にバージョンを確認します。 梱包では、 重量チェックとスキャンで、 "
                  "付属品の欠品を見つけます。 パターンに気づきましたか？ 各確認は守る工程のすぐ後にあります。 最終検査は？ 最後の安全網であり、 品質の仕組みではありません。",
    },
    {
        "key": "p11", "num": 11, "title": "Quality at the Source",
        "points": [("Upstream builds to standard", "前工程は標準どおりに作ります"),
                   ("Downstream accepts only good output", "後工程は良品だけを受け入れます"),
                   ("Problems go back to the station that made them", "問題はすぐに"),
                   ("Beware the inspection trap", "検査の落とし穴に注意しましょう")],
        "example": "Anita's line once had an inspector after every station. She moved three into prevention "
                   "projects.",
        "example_cue": "アニタのラインも以前はそうでした",
        "script": "次工程検査は、 源流での品質づくりを支えます。 前工程は標準どおりに作ります。 後工程は良品だけを受け入れます。 問題はすぐに、 それを作った工程へ戻され、 原因が直されます。 "
                  "検査の落とし穴に注意しましょう。 各工程の後に検査員を置くと、 費用がかさみ、 弱い工程が隠れます。 アニタのラインも以前はそうでした。 彼女は検査員三人を、 "
                  "予防プロジェクトに移しました。 残った確認は、 信頼できますか？",
    },
    {
        "key": "p12", "num": 12, "title": "Can You Trust the Check?",
        "points": [("False accepts let defects escape", "誤って合格させると"),
                   ("False rejects invite bypassing", "誤って不合格にすると"),
                   ("Clear definitions, photos, boundary samples", "だから不良を明確に定義します"),
                   ("Train the checkers", "確認する人を訓練します"),
                   ("Calibrate gauges, run MSA", "ゲージを校正し"),
                   ("Control lighting and viewing distance", "照明と見る距離を管理します")],
        "example": "Anita's two inspectors disagreed on one seal in five. Better samples fixed it.",
        "example_cue": "アニタの検査員二人は",
        "script": "確認は信頼できてこそ役立ちます。 誤って合格させると、 不良が流出します。 誤って不合格にすると、 余計な手直しが生まれ、 人は確認を飛ばし始めます。 "
                  "だから不良を明確に定義します。 写真と限度見本を使います。 確認する人を訓練します。 ゲージを校正し、 MSAと呼ぶ測定の検証を行います。 照明と見る距離を管理します。 "
                  "アニタの検査員二人は、 シール五つに一つで判定が割れました。 より良い見本で解決しました。 成果はどう測るのでしょう？",
    },
    {
        "key": "p13", "num": 13, "title": "KPIs for Next Inspection",
        "points": [("First pass yield up", "直行率は上がるべきです"),
                   ("Escape rate down", "流出率は下がるべきです"),
                   ("Rework, repeat defects, response time", "手直し率と繰り返し不良を見ます"),
                   ("False calls tracked", "そして誤判定を追い")],
        "example": "Yield rising while inspection effort falls = you're winning.",
        "example_cue": "直行率が上がり",
        "script": "バランスのとれた指標を追います。 直行率は上がるべきです。 流出率は下がるべきです。 流出率とは、 もっと早く見つけるべきだった、 後工程で見つかった不良の割合です。 "
                  "手直し率と繰り返し不良を見ます。 検出の対応時間を、 信号から封じ込めまで測ります。 そして誤判定を追い、 確認の信頼性を確かめます。 直行率が上がり、 検査の手間が減れば、 "
                  "あなたの勝ちです。 アニタの結果を見ましょうか？",
    },
    {
        "key": "p14", "num": 14, "title": "Case Study: Camera Line",
        "points": [("Hand-off checks at 4 risk points", "引き渡し確認を"),
                   ("Reaction plan posted at each gate", "各ゲートに対応計画を掲示しました"),
                   ("Seal and label checks became interlocks", "シールとラベルの確認は"),
                   ("Weekly escape review with the source", "そして毎週")],
        "example": "After 8 weeks: escapes 18 → 3 a week, rework more than halved, first pass yield 98.5%.",
        "example_cue": "八週間後には",
        "script": "アニタが行ったことです。 引き渡し確認を、 四つのリスク箇所に置きました。 各ゲートに対応計画を掲示しました。 シールとラベルの確認は、 インターロックになりました。 "
                  "そして毎週、 流出の一つ一つを、 作った工程と振り返りました。 八週間後には、 流出は週十八件から三件に減りました。 手直しは半分以上減りました。 直行率は、 "
                  "九十八点五パーセントまで上昇しました。 あなたならどう展開しますか？",
    },
    {
        "key": "p15", "num": 15, "title": "Roadmap & Daily Checklist",
        "points": [("Select by risk and Pareto, map the flow", "パレートとリスクで製品を一つ選びます"),
                   ("Design checks with reaction plans", "源流検査と自主検査"),
                   ("Pilot one line, compare before / after", "一つのラインで試行し"),
                   ("Standardize SOP, FMEA, training", "それからSOP")],
        "example": "Daily questions: Are the criteria visible? Can your operators explain the reaction plan?",
        "example_cue": "毎日簡単な質問をしましょう",
        "script": "一歩ずつ展開します。 パレートとリスクで製品を一つ選びます。 流れを描き、 重要ポイントを洗い出します。 源流検査と自主検査、 後工程検査を、 対応計画つきで設計します。 "
                  "一つのラインで試行し、 導入前後を比べます。 それからSOP、 FMEA、 教育を標準化します。 毎日簡単な質問をしましょう。 基準は見えていますか？ "
                  "作業者は対応計画を説明できますか？ いつも次の工程を守りましょう。",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Don't make", "sub": "a defect", "icon": "wrench", "with": 2},
        {"label": "Don't pass", "sub": "a defect", "icon": "lock", "with": 3},
        {"label": "Don't accept", "sub": "a defect", "icon": "shield", "with": 4}]},
    "p02": {"type": "flow", "items": [
        {"label": "At assembly", "sub": "Seconds to fix", "icon": "wrench", "tone": "good", "with": "example"},
        {"label": "After test", "sub": "Open, repair, retest", "icon": "test", "with": "example"},
        {"label": "At the customer", "sub": "A return, and a hit to your name", "icon": "box", "tone": "bad", "with": "example"}]},
    "p03": {"type": "ladder", "top": "STRONGEST: CLOSEST TO THE SOURCE", "bottom": "LAST LINE OF DEFENSE", "items": [
        {"label": "Source", "icon": "sensor"}, {"label": "Self", "icon": "hand"},
        {"label": "Next process", "icon": "search"}]},
    "p04": {"type": "flow", "items": [
        {"label": "Your station", "sub": "Follow the SOP", "icon": "wrench", "with": 0},
        {"label": "Check the critical points", "sub": "Product, quantity, label, timing", "icon": "check", "with": 1},
        {"label": "Next process", "sub": "Your customer", "icon": "person", "tone": "good", "with": 2}]},
    "p05": {"type": "icons", "items": [
        {"label": "Back the stop", "icon": "shield"}, {"label": "Respond fast", "icon": "clock"},
        {"label": "Learn, never blame", "icon": "person", "tone": "good"}]},
    "p06": {"type": "icons", "items": [
        {"label": "Customer CTQ", "sub": "Function, safety, fit", "icon": "person", "with": 1},
        {"label": "FMEA + escapes", "sub": "What keeps getting out", "icon": "clipboard", "with": 2},
        {"label": "Slip-in points", "sub": "Wrong part, setting, label", "icon": "label", "with": 3}],
        "then": {"type": "icons", "with": "example", "items": [
            {"label": "Connector lock", "icon": "lock", "with": "example"},
            {"label": "Firmware version", "icon": "chip", "with": "example"},
            {"label": "Housing seal", "icon": "shield", "with": "example"},
            {"label": "Label", "icon": "label", "with": "example"}]}},
    "p07": {"type": "icons", "items": [
        {"label": "Good vs bad samples", "icon": "shape"}, {"label": "The method", "icon": "sensor"},
        {"label": "How often", "icon": "clock"}, {"label": "The reaction", "icon": "warning"}]},
    "p08": {"type": "flow", "items": [
        {"label": "Stop: Andon", "icon": "warning", "tone": "bad"},
        {"label": "Identify", "sub": "Defect, model, serial", "icon": "search"},
        {"label": "Contain", "sub": "Back to the last good unit", "icon": "lock"},
        {"label": "Correct, verify, prevent", "icon": "check", "tone": "good"}]},
    "p09": {"type": "icons", "items": [
        {"label": "Poka Yoke", "icon": "key"}, {"label": "Jidoka + Andon", "icon": "warning"},
        {"label": "Standard work", "icon": "clipboard"}, {"label": "FMEA + audits", "icon": "shield"}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Visual label check", "sub": "Easy to miss", "icon": "search"},
            {"label": "Scan match", "sub": "The wrong label can't print", "icon": "barcode"}]}},
    "p10": {"type": "flow", "items": [
        {"label": "SMT", "sub": "Optical inspection, verified feeders", "icon": "chip"},
        {"label": "Assembly", "sub": "PCB barcode, screw counter", "icon": "barcode"},
        {"label": "Firmware", "sub": "Version interlock", "icon": "lock"},
        {"label": "Packing", "sub": "Weight check and scans", "icon": "scale"}]},
    "p11": {"type": "flow", "items": [
        {"label": "Upstream builds to standard", "icon": "wrench", "with": 0},
        {"label": "Downstream accepts only good", "icon": "check", "with": 1},
        {"label": "Problems go back to the source", "icon": "sequence", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "An inspector after every station", "sub": "Costly; hides weak processes", "icon": "person"},
            {"label": "3 moved to prevention", "sub": "Quality at the source", "icon": "shield"}]}},
    "p12": {"type": "icons", "items": [
        {"label": "False accept", "icon": "cross", "tone": "bad"}, {"label": "False reject", "icon": "warning", "tone": "bad"},
        {"label": "Clear definitions", "icon": "clipboard"}, {"label": "Trained checkers", "icon": "person"},
        {"label": "Calibrate, MSA", "icon": "gear"}, {"label": "Lighting", "icon": "sensor"}],
        "then": {"type": "stat", "value": 5, "prefix": "1 / ", "icon": "search", "label": "seals the two inspectors disagreed on",
                 "unit": "Better boundary samples fixed it", "with": "example"}},
    "p13": {"type": "icons", "items": [
        {"label": "First pass yield", "sub": "Up", "icon": "chartUp", "tone": "good"},
        {"label": "Escape rate", "sub": "Down", "icon": "chartDown", "tone": "good"},
        {"label": "Rework, response time", "icon": "clock"},
        {"label": "False calls", "icon": "warning"}]},
    "p14": {"type": "flow", "items": [
        {"label": "Checks at 4 risk points", "icon": "search", "tone": "good"},
        {"label": "Reaction plan at each gate", "icon": "clipboard", "tone": "good"},
        {"label": "Seal + label interlocks", "icon": "lock", "tone": "good"},
        {"label": "Weekly escape review", "icon": "calendar", "tone": "good"}],
        "then": {"type": "compare", "before": {"label": "Before", "value": 18}, "after": {"label": "After 8 weeks", "value": 3},
                 "unit": "escapes a week", "note": "First pass yield 98.5%", "with": "example"}},
    "p15": {"type": "steps", "items": [
        {"label": "Select by risk", "with": 0}, {"label": "Map the flow", "with": 0},
        {"label": "Design checks", "with": 1}, {"label": "Pilot one line", "with": 2},
        {"label": "Standardize", "with": 3}, {"label": "Ask daily", "with": "example"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "A sensor stops the wrong connector orientation before the part is fitted. Which level of "
                    "inspection is this?",
        "options": ["Source inspection", "Self inspection", "Next-process inspection"],
        "correct": 0,
        "explanation": "It checks the condition that would create the defect, before it happens. That is source "
                       "inspection — the strongest level.",
        "q_script": "ちょっと確認です。 センサーが、 部品を付ける前に、 コネクターの向き違いを止めます。 これはどのレベルの検査でしょう？ 少し考えてみてください。",
        "a_script": "源流検査です。 不良が起きる前に、 その条件を確認します。 最も強いレベルです。",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "Test keeps finding the same loose connector from assembly, so a manager adds an "
                    "inspector after assembly. What's the better move?",
        "options": ["Add a second inspector to be safe", "Keep the inspector and also fix the cause at assembly",
                    "Remove all checks to save cost", "Ask test to stop reporting it"],
        "correct": 1,
        "explanation": "An extra inspector can contain the risk for now, but a repeat defect means the process "
                       "must be fixed at the source — then the temporary check can be removed.",
        "q_script": "もう一問、 事例です。 試験では、 組立からの同じコネクターの緩みが、 何度も見つかります。 管理者が、 組立の後に検査員を加えます。 より良い手は？ 考えてみてください。",
        "a_script": "確認は当面残しつつ、 組立で原因を直します。 繰り返す不良は、 源流で工程を良くすべきというサインです。 そうすれば、 追加の確認は外せます。",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
