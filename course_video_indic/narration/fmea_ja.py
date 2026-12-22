"""fmea in Japanese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Japanese neural female voice (ja-JP-NanamiNeural).

  bash tools/build_hindi.sh fmea_ja --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "fm_ja"
NAME = "fmea_ja"
LANG = "ja"
VOICE = "ja-JP-NanamiNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Japanese script for the voice. Longest first.
SPOKEN = {
    "Gemba": "現場",
    "FMEA": "FMEA",
    "RPN": "RPN",
    "SOP": "SOP",
    "5G": "5G",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "屋外無線機が六台、 水だらけで戻ってきました。 二台はガスケットが無く、 四台はねじれていました。 全数が最終検査に合格していました。 よくある話ですね。 このレッスンでは、 "
    "FMEA、 故障モード影響解析を学びます。 リスクが顧客に届く前に見つけ、 大きいものから手を打つ方法です。 通信工場の品質技術者、 アシャを追います。"
)
OUTRO_SCRIPT = (
    "では、 覚えることは三つです。 影響から故障モード、 管理できる原因まで、 はっきりした連鎖を作ること。 証拠で点数を付け、 数字に判断を任せないこと。 予防を優先し、 "
    "効くと証明してから点数を直すこと。 今週の行動です。 重要な手順を一つ選び、 チームで故障の連鎖を書いてください。 お疲れさまでした。 次は、 本当の場所、 現場を学びます。"
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What FMEA Is",
        "points": [("How could it fail, and why?", "製品や工程がどう故障しうるか"),
                   ("What would the effect be?", "影響は何か"),
                   ("Act before it reaches the customer", "そして")],
        "example": "Asha's target: the housing gasket on an outdoor 5G small cell.",
        "example_cue": "アシャの対象は",
        "script": "FMEAは、 故障が起きる前に考える、 チームの手法です。 製品や工程がどう故障しうるか、 なぜかを問います。 影響は何か、 今の管理は何かを問います。 そして、 "
                  "故障が顧客に届く前に手を打ちます。 検査ではなく、 作り込む品質です。 アシャの対象は、 屋外5G小型基地局のガスケットでした。 では、 どんな言葉が必要でしょう？",
    },
    {
        "key": "p02", "num": 2, "title": "The Key Words",
        "points": [("Failure mode: how it fails", "故障モードは"),
                   ("Effect: what the customer suffers", "影響は、 次工程や顧客に起きることです"),
                   ("Cause: why it could happen", "原因は、 なぜ起きうるかです"),
                   ("Control and action", "管理は")],
        "example": "Mode: gasket twisted. Effect: water inside. Cause: no seating check.",
        "example_cue": "アシャの場合",
        "script": "五つの言葉を覚えます。 故障モードは、 要求が満たされない形です。 影響は、 次工程や顧客に起きることです。 原因は、 なぜ起きうるかです。 管理は、 原因を防ぐか、 "
                  "故障を見つけます。 対策はリスクを下げます。 アシャの場合、 モードはガスケットのねじれ。 影響は内部への浸水でした。 原因は何だと思いますか？",
    },
    {
        "key": "p03", "num": 3, "title": "Types of FMEA",
        "points": [("System and design FMEA", "システムと設計"),
                   ("Process FMEA: manufacturing steps", "工程FMEAは製造の手順を見ます"),
                   ("Clear start and end boundaries", "範囲をはっきり決めて")],
        "example": "Asha's scope: from gasket pick-up to the sealed, tested housing.",
        "example_cue": "アシャの範囲は",
        "script": "種類がいくつかあります。 システムと設計、 これらのFMEAは、 製品と部品の連携を見ます。 設備FMEAは機械を見ます。 工程FMEAは製造の手順を見ます。 "
                  "リーンのチームが一番使うものです。 範囲をはっきり決めて、 扱える大きさに保ちます。 アシャの範囲は、 ガスケットを取る所から、 密閉・試験済みの筐体までです。 "
                  "いつ作るべきでしょう？",
    },
    {
        "key": "p04", "num": 4, "title": "When to Start or Update",
        "points": [("New product or process", "新製品や新工程で作り始めます"),
                   ("Any change: material, tool, layout", "変更のたびに更新します"),
                   ("After a complaint or escape", "苦情の後や")],
        "example": "Asha updated hers the day the six wet radios came back.",
        "example_cue": "アシャは",
        "script": "新製品や新工程で作り始めます。 変更のたびに更新します。 材料、 設備、 ソフト、 治工具、 レイアウト、 方法も含みます。 苦情の後や、 管理が効かないと分かった時も、 "
                  "更新します。 二年前のFMEAは、 もう無い工場の話です。 アシャは、 濡れた無線機が戻った日に更新しました。 誰が作るのでしょう？",
    },
    {
        "key": "p05", "num": 5, "title": "The Team and the Inputs",
        "points": [("A cross-functional team", "生産、 技術、 品質、 保全、 試験の人を集めます"),
                   ("実際の仕事を知る", "経験ある作業者も入れます"),
                   ("Flow chart, data, work instructions", "資料も集めます"),
                   ("Visit the gemba before scoring", "点数を付ける前に")],
        "example": "At the gemba, Asha saw two gasket sizes sharing one bin.",
        "example_cue": "現場でアシャは",
        "script": "生産、 技術、 品質、 保全、 試験の人を集めます。 実際の仕事を知る、 経験ある作業者も入れます。 資料も集めます。 工程フロー、 不良データ、 作業指示、 過去の教訓です。 "
                  "点数を付ける前に、 現場へ行きます。 書かれた方法と実際を比べます。 現場でアシャは、 一つの箱に、 二サイズのガスケットを見ました。 あなたなら何を書きますか？",
    },
    {
        "key": "p06", "num": 6, "title": "The Seven Steps",
        "points": [("Plan, structure, function", "範囲を計画し"),
                   ("Failure analysis", "次に故障を分析し"),
                   ("Risk analysis", "リスクを評価します"),
                   ("Optimize and document", "最後に対策を打ち")],
        "example": "Asha's team: one requirement and one failure chain at a time.",
        "example_cue": "アシャのチームは",
        "script": "手順は七つです。 範囲を計画し、 構造を描き、 各手順の目的を書きます。 次に故障を分析し、 リスクを評価します。 最後に対策を打ち、 変更を記録します。 "
                  "簡単なルールで会議が荒れません。 アシャのチームは、 要求と故障の連鎖を、 一つずつ扱いました。 良い要求とは、 どんなものでしょう？",
    },
    {
        "key": "p07", "num": 7, "title": "Write Clear Functions",
        "points": [("An action verb plus a requirement", "動詞と確認できる要求で書きます"),
                   ("Measurable, not vague", "測れるように")],
        "example": "Weak: “Fit gasket.” Strong: “Place the correct gasket fully in the groove, with no twist "
                   "or damage.”",
        "example_cue": "比べてみましょう",
        "script": "各機能を、 動詞と確認できる要求で書きます。 あいまいにせず、 測れるように。 正しく組み立てる、 では何も伝わりません。 比べてみましょう。 ガスケットを付ける。 または、 "
                  "正しいガスケットを、 ねじれや傷なく溝に完全に入れる。 後者は、 どう故障しうるかがはっきりします。 欠品、 サイズ違い、 未着座、 ねじれです。 自分の手順を一つ、 "
                  "そう書き直せますか？",
    },
    {
        "key": "p08", "num": 8, "title": "The Failure Chain",
        "points": [("Effect: water ingress, field failure", "影響は浸水と"),
                   ("Mode: gasket missing or twisted", "故障モードは"),
                   ("Cause: something you can control", "原因は")],
        "example": "Cause: two gasket sizes in one bin, and no check that it's seated.",
        "example_cue": "アシャの原因は具体的でした",
        "script": "では連鎖をつなぎます。 影響は浸水と、 柱の上での無線機の故障です。 故障モードは、 ガスケットの欠品かねじれです。 原因は、 実際に管理できるものにします。 "
                  "不注意や人為ミスとは書きません。 アシャの原因は具体的でした。 二サイズが一つの箱にあった。 着座を確認するものが無かった。 これで対策が設計できます。 では、 "
                  "どのリスクが先でしょう？",
    },
    {
        "key": "p09", "num": 9, "title": "Severity, Occurrence, Detection",
        "points": [("Severity: how bad the effect is", "影響度は"),
                   ("Occurrence: how often the cause happens", "発生度は"),
                   ("Detection: how likely we catch it", "検出度は"),
                   ("Every score needs evidence", "点数は感覚でなくデータで裏付けます")],
        "example": "Gasket risk: Severity 8, Occurrence 5, Detection 6.",
        "example_cue": "アシャのチームは",
        "script": "三つを、 普通は一から十で評価します。 影響度は、 影響の重さです。 発生度は、 今の予防で原因がどれだけ起きるかです。 検出度は、 流出前に見つけられる見込みです。 "
                  "ここで十は、 まず見つからないという意味です。 点数は感覚でなくデータで裏付けます。 アシャのチームは、 八、 五、 六と付けました。 合計するとどうなるでしょう？",
    },
    {
        "key": "p10", "num": 10, "title": "リスク優先数は",
        "points": [("RPN = Severity × Occurrence × Detection", "リスク優先数は"),
                   ("8 × 5 × 6 = 240", "二百四十です"),
                   ("A guide, not a verdict", "判決ではなく目安として扱います")],
        "example": "Gasket RPN: 240, the highest on Asha's sheet.",
        "example_cue": "アシャの表で一番高い数でした",
        "script": "リスク優先数は、 三つの点数を掛け合わせます。 ガスケットなら、 八掛ける五掛ける六。 二百四十です。 アシャの表で一番高い数でした。 でも、 判決ではなく目安として扱います。 "
                  "違う点数でも、 同じRPNになりえます。 基準を越えようと、 点数をいじりたくなることもあります。 では、 他に何を見るべきでしょう？",
    },
    {
        "key": "p11", "num": 11, "title": "Severity Comes First",
        "points": [("High severity needs action anyway", "影響度が高ければ"),
                   ("High, medium, low action priority", "今は多くのチームが"),
                   ("Ask: is prevention or detection weak?", "そして")],
        "example": "A safety risk with RPN 90 can matter more than a cosmetic one at 200.",
        "example_cue": "九十の安全リスクは",
        "script": "まず影響度を見ます。 影響度が高ければ、 RPNが中程度でも対策が要ります。 今は多くのチームが、 高・中・低の対策優先度を使います。 高なら対策するか、 "
                  "できない理由を正式に説明します。 そして、 予防と検出のどちらの管理が弱いか、 必ず問います。 九十の安全リスクは、 二百の外観リスクより重いこともあります。 そう思いますか？",
    },
    {
        "key": "p12", "num": 12, "title": "Prevention vs Detection",
        "points": [("Prevention: stop the cause happening", "予防管理は"),
                   ("Detection: catch it before release", "検出管理は"),
                   ("Automatic beats human judgment", "そして自動は")],
        "example": "Asha's only control: a final visual check. Detection, and a weak one.",
        "example_cue": "アシャの管理は",
        "script": "管理の種類を知りましょう。 予防管理は、 原因の発生を止めます。 形状で合わせる部品や、 レシピのロックです。 検出管理は、 出荷前に故障を捕まえます。 センサーや試験です。 "
                  "全数を見ているか、 迂回できないかを問います。 そして自動は、 ほぼ必ず人の判断に勝ります。 アシャの管理は、 最終目視だけでした。 検出で、 しかも弱いものです。 "
                  "何を加えますか？",
    },
    {
        "key": "p13", "num": 13, "title": "Choose Strong Actions",
        "points": [("Eliminate the cause", "まず"),
                   ("Prevent it: lock, key, interlock", "次に"),
                   ("Improve detection", "それから"),
                   ("Training and checklists last", "教育やチェックリストは")],
        "example": "Asha's actions: one gasket per keyed tray, a groove fixture, a presence sensor and a "
                   "leak test.",
        "example_cue": "アシャは",
        "script": "対策には強さの差があります。 まず、 できれば設計で原因をなくします。 次に、 ロックやキー、 インターロックで防ぎます。 次にばらつきを減らします。 それから、 "
                  "自動チェックで検出を高めます。 教育やチェックリストは、 他に手が無い時の最後です。 アシャは、 一サイズ専用の形状トレイ、 溝治具、 有無センサー、 漏れ試験を選びました。 "
                  "効いたでしょうか？",
    },
    {
        "key": "p14", "num": 14, "title": "Verify, Then Rescore",
        "points": [("Prove it under real conditions", "まず実条件で効くと証明します"),
                   ("Severity stays 8: same effect", "影響度は八のまま"),
                   ("Occurrence 5 → 2, Detection 6 → 2", "発生度は二に"),
                   ("RPN 240 → 32", "RPNは二百四十から三十二に下がりました")],
        "example": "Proof first: the sensor caught every bad sample in a 500-unit trial.",
        "example_cue": "アシャの証明は",
        "script": "センサーを買っただけで、 点数を付け直さないこと。 まず実条件で効くと証明します。 アシャの証明は、 五百台の試行でした。 センサーは不良サンプルを全部捕まえました。 "
                  "影響度は八のまま。 浸水の重さは変わらないからです。 発生度は二に、 検出度も二に下がりました。 RPNは二百四十から三十二に下がりました。 これで終わりでしょうか？",
    },
    {
        "key": "p15", "num": 15, "title": "Keep It Alive",
        "points": [("Update control plan, SOP, training", "管理計画、 SOP"),
                   ("Review high risks every week", "未解決の高リスクは毎週"),
                   ("Copy lessons to similar products", "学んだことを似た製品に広げます")],
        "example": "Asha's team copied the keyed tray to two other outdoor units.",
        "example_cue": "アシャのチームは",
        "script": "まだです。 FMEAは、 提出する書類ではなく、 生きた文書です。 管理計画、 SOP、 教育、 監査を更新します。 未解決の高リスクは毎週、 苦情の後は表全体を見直します。 "
                  "学んだことを似た製品に広げます。 アシャのチームは、 形状トレイを他の屋外機二機種に広げました。 以来、 濡れた無線機は戻っていません。 あなたはどこから始めますか？",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "flow", "items": [
        {"label": "How could it fail?", "icon": "search", "with": 0},
        {"label": "What's the effect?", "icon": "warning", "with": 1},
        {"label": "Act first", "icon": "shield", "tone": "good", "with": 2}]},
    "p02": {"type": "icons", "items": [
        {"label": "Failure mode", "sub": "How it fails", "icon": "cross", "with": 0},
        {"label": "Effect", "sub": "What it causes", "icon": "warning", "with": 1},
        {"label": "Cause", "sub": "Why it happens", "icon": "search", "with": 2},
        {"label": "Control, action", "sub": "What stops it", "icon": "shield", "tone": "good", "with": 3}]},
    "p03": {"type": "icons", "items": [
        {"label": "System", "icon": "stack", "with": 0},
        {"label": "Design", "icon": "shape", "with": 0},
        {"label": "Process", "icon": "sequence", "tone": "good", "with": 1},
        {"label": "Boundaries", "icon": "pin", "with": 2}]},
    "p04": {"type": "icons", "items": [
        {"label": "New product or process", "icon": "box", "with": 0},
        {"label": "Any change", "icon": "gear", "with": 1},
        {"label": "Complaint or escape", "icon": "warning", "tone": "bad", "with": 2}]},
    "p05": {"type": "icons", "items": [
        {"label": "Cross-functional", "icon": "person", "with": 0},
        {"label": "Operators", "icon": "hand", "with": 1},
        {"label": "Data and flow", "icon": "clipboard", "with": 2},
        {"label": "Gemba first", "icon": "walk", "tone": "good", "with": 3}]},
    "p06": {"type": "steps", "items": [
        {"label": "Plan", "with": 0}, {"label": "Structure", "with": 0},
        {"label": "Function", "with": 0}, {"label": "Failure", "with": 1},
        {"label": "Risk", "with": 2}, {"label": "Optimize", "with": 3},
        {"label": "Document", "with": 3}]},
    "p07": {"type": "versus", "items": [
        {"label": "“Fit gasket”", "sub": "Vague", "icon": "cross", "tone": "bad", "with": "example"},
        {"label": "“Correct gasket, fully seated, no twist”", "sub": "Measurable", "icon": "check", "tone": "good", "with": "example"}]},
    "p08": {"type": "flow", "items": [
        {"label": "Effect", "sub": "Water ingress", "icon": "warning", "tone": "bad", "with": 0},
        {"label": "Failure mode", "sub": "Missing or twisted", "icon": "cross", "tone": "bad", "with": 1},
        {"label": "Cause", "sub": "Mixed bin, no seating check", "icon": "search", "with": "example"}]},
    "p09": {"type": "bars", "label": "", "note": "Severity · Occurrence · Detection, 1 to 10", "with": "example", "items": [
        {"label": "Sev.", "value": 8, "tone": "bad", "with": "example"},
        {"label": "Occ.", "value": 5, "with": "example"},
        {"label": "Det.", "value": 6, "with": "example"}]},
    "p10": {"type": "stat", "value": 240, "icon": "warning", "label": "RPN for the gasket",
            "unit": "8 × 5 × 6", "with": 1},
    "p11": {"type": "ladder", "top": "HIGH", "bottom": "LOW", "items": [
        {"label": "Act, or justify why not", "icon": "warning", "tone": "bad", "with": 1},
        {"label": "Review and improve", "icon": "search", "with": 1},
        {"label": "Maintain and monitor", "icon": "check", "tone": "good", "with": 1}]},
    "p12": {"type": "versus", "items": [
        {"label": "Detection", "sub": "Final visual check", "icon": "search", "with": 1},
        {"label": "Prevention", "sub": "Stop the cause", "icon": "key", "tone": "good", "with": 0}]},
    "p13": {"type": "ladder", "top": "STRONGEST", "bottom": "WEAKEST", "items": [
        {"label": "Eliminate by design", "icon": "shape", "with": 0},
        {"label": "Prevent: key, lock", "icon": "key", "with": 1},
        {"label": "Detect automatically", "icon": "sensor", "with": 2},
        {"label": "Train, checklist", "icon": "clipboard", "with": 3}]},
    "p14": {"type": "compare", "before": {"label": "Before", "value": 240}, "after": {"label": "After", "value": 32},
            "unit": "RPN for the gasket", "note": "Occurrence 5 → 2 · Detection 6 → 2", "with": 3},
    "p15": {"type": "flow", "items": [
        {"label": "Control plan, SOP", "icon": "clipboard", "with": 0},
        {"label": "Weekly risk review", "icon": "calendar", "with": 1},
        {"label": "Copy to similar units", "icon": "sequence", "tone": "good", "with": 2}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "Which is a useful FMEA cause?",
        "options": ["Operator carelessness",
                    "Two gasket sizes share one bin at the station",
                    "Water gets inside the radio"],
        "correct": 1,
        "explanation": "A useful cause is a specific condition you can control. Carelessness is blame, and water "
                       "inside is the effect.",
        "q_script": "確認です。 FMEAで役に立つ原因はどれでしょう？ 少し考えてください。",
        "a_script": "二つ目です。 管理できる具体的な状態だからです。 不注意はただの責め、 内部への浸水は影響です。",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "After adding a sensor and a leak test, the team wants to cut Severity from 8 to 4. Is "
                    "that right?",
        "options": ["Yes: the risk is lower now",
                    "No: Severity changes only if the effect changes",
                    "Yes, if the RPN stays under 100"],
        "correct": 1,
        "explanation": "Severity rates the effect. Water inside a radio is just as bad as before. The new "
                       "controls lower Occurrence and Detection, not Severity.",
        "q_script": "もう一問、 今度は場面です。 センサーと漏れ試験を加えた後、 チームは、 影響度を八から四にしたいと考えました。 正しいでしょうか？ 考えてみてください。",
        "a_script": "いいえ。 影響度は影響の評価で、 浸水の重さは前と同じです。 新しい管理で下がるのは、 発生度と検出度です。",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
