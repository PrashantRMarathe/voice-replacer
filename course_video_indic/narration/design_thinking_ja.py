"""design_thinking in Japanese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Japanese neural female voice (ja-JP-NanamiNeural).

  bash tools/build_hindi.sh design_thinking_ja --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "dt_ja"
NAME = "design_thinking_ja"
LANG = "ja"
VOICE = "ja-JP-NanamiNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Japanese script for the voice. Longest first.
SPOKEN = {
    "Elimination of Waste": "ムダ取り",
    "Design Thinking": "デザイン思考",
    "Poka Yoke": "ポカヨケ",
    "SCAMPER": "スキャンパー",
    "Kaizen": "改善",
    "Gemba": "現場",
    "TAKT": "タクト",
    "A3": "A3",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "梱包ラインは、 目標を外し続けていました。 間違ったラベルが、 すり抜け続けていました。 最初の案は、 高価な速いプリンターでした。 梱包作業者には、 "
    "誰も聞いていませんでした。 よくある話ですね。 このレッスンではデザイン思考を学びます。 作業する人を理解し、 正しい問題を解き、 安く試す方法を見ます。 "
    "医療機器工場の改善エンジニア、 プージャを追います。"
)
OUTRO_SCRIPT = (
    "覚えておくことは三つです。 作業する人から始め、 決める前に見ること。 解決策を隠さずにニーズを定義すること。 小さく試し、 結果を測り、 本当に使われているかも見ること。 "
    "今週の行動です。 つらい作業を一つ、 十サイクル見て、 それをする三人と話しましょう。 このレッスン、 お疲れさまでした。 次はムダ取りを学びます。"
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Design Thinking Is",
        "points": [("Start with the people in the process", "工程にいる人から始める問題解決の方法です"),
                   ("Empathize, define, ideate", "実際の作業を見て"),
                   ("Prototype and test, then repeat", "そして小さく試作し")],
        "example": "Pooja's packing station: infusion pumps, labels, and packers nobody had asked.",
        "example_cue": "プージャの課題は",
        "script": "デザイン思考は、 工程にいる人から始める問題解決の方法です。 作業する人、 支える人、 受け取る人です。 実際の作業を見て、 共感します。 本当のニーズを定義し、 "
                  "多くの案を出します。 そして小さく試作し、 テストし、 学びます。 それを繰り返します。 プージャの課題は、 輸液ポンプの梱包ステーションでした。 "
                  "ではリーンとどう合うのでしょう？",
    },
    {
        "key": "p02", "num": 2, "title": "Design Thinking and Lean",
        "points": [("It doesn't replace Lean tools", "A3や改善、 ポカヨケの代わりではありません"),
                   ("It finds the right problem first", "どれかを選ぶ前に"),
                   ("People adopt what they help design", "人は自分が設計に関わったものを使います")],
        "example": "Last year's new packing method lasted two weeks. The packers went back to the old way.",
        "example_cue": "昨年の新しい梱包方法は",
        "script": "A3や改善、 ポカヨケの代わりではありません。 どれかを選ぶ前に、 正しい問題を見つける助けです。 リーンはムダを取ります。 デザイン思考は、 "
                  "変化が本当の人と作業に合うようにします。 さらに利点があります。 人は自分が設計に関わったものを使います。 昨年の新しい梱包方法は、 二週間しか続きませんでした。 作業者は、 "
                  "黙って元のやり方に戻りました。 なぜだと思いますか？",
    },
    {
        "key": "p03", "num": 3, "title": "Working Principles",
        "points": [("Observe without assuming", "答えを知っていると思い込まずに見ること"),
                   ("Separate facts from opinions", "事実を意見から分け"),
                   ("Prototype small before big changes", "工程全体を変える前に"),
                   ("Measure results and acceptance", "結果を測り")],
        "example": "Pooja's rule: “Show me” before “tell me”.",
        "example_cue": "プージャのルールはシンプルでした",
        "script": "いくつかの原則が、 あなたを正直に保ちます。 答えを知っていると思い込まずに見ること。 事実を意見から分け、 解決案からも分けること。 作業者と支援チームを、 "
                  "ユーザーとして扱うこと。 工程全体を変える前に、 小さく試すこと。 結果を測り、 人が本当に変化を受け入れたかも測ること。 プージャのルールはシンプルでした。 話す前に見せて。 "
                  "どれを一番よく飛ばしますか？",
    },
    {
        "key": "p04", "num": 4, "title": "What It Prevents",
        "points": [("Automating a broken process", "壊れた工程を自動化すること"),
                   ("Fixing only the visible symptom", "見える症状だけを直すこと"),
                   ("Solutions people can't follow", "忙しいシフトで守れない解決策を"),
                   ("Big spending before testing", "そして仮説を一つも試さずに大金を使うこと")],
        "example": "The faster printer: a big spend, on a problem nobody had checked.",
        "example_cue": "速いプリンターは",
        "script": "なぜやるのか？ 高くつく失敗を防ぐからです。 よく分かっていない、 壊れた工程を自動化すること。 見える症状だけを直すこと。 忙しいシフトで守れない解決策を、 押しつけること。 "
                  "そして仮説を一つも試さずに大金を使うこと。 速いプリンターは、 まさにその例です。 誰も確かめていない問題への大きな出費です。 ではどんなステップを踏むのでしょう？",
    },
    {
        "key": "p05", "num": 5, "title": "Five Stages, One Loop",
        "points": [("Empathize · Define · Ideate", "共感では"),
                   ("Prototype · Test", "試作では"),
                   ("Desirable, feasible, viable", "良い答えは"),
                   ("Move on with evidence, not meetings", "証拠をもって次の段階へ進みます")],
        "example": "Pooja's gate: no ideas until she had real observations and a baseline.",
        "example_cue": "プージャは関門を一つ決めました",
        "script": "段階は五つで、 戻ってもよいです。 共感では、 ユーザーの体験を問います。 定義では、 最重要の問題を問います。 発想では、 何が解決できるかを問います。 試作では、 "
                  "どう動くかを問います。 テストでは、 価値を生むかを問います。 良い答えは、 望まれて、 実現でき、 続くものです。 会議の終わりではなく、 証拠をもって次の段階へ進みます。 "
                  "プージャは関門を一つ決めました。 観察なしに案なし。 見に行きましょう。",
    },
    {
        "key": "p06", "num": 6, "title": "Empathize at the Gemba",
        "points": [("Observe across shifts", "何サイクルも見ます"),
                   ("Interview after you observe", "作業を見た後で"),
                   ("Shadow one role end to end", "一人の作業を最後まで追い"),
                   ("Empathy map: say, think, do, feel", "共感マップで")],
        "example": "Pooja watched ten cycles on each shift, then spoke with five packers.",
        "example_cue": "プージャは",
        "script": "共感は現場から始まります。 通常と忙しいシフトで、 何サイクルも見ます。 作業を見た後で、 開いた質問をします。 一人の作業を最後まで追い、 引き継ぎを見ます。 共感マップで、 "
                  "全部を整理できます。 何を言い考え、 何をし感じているか？ プージャは、 各シフトで十サイクルを見ました。 それから、 作業者五人と話しました。 彼女は何を見たと思いますか？",
    },
    {
        "key": "p07", "num": 7, "title": "What Pooja Saw",
        "points": [("Walking to fetch labels", "ラベルを取るたびに"),
                   ("Two look-alike labels side by side", "ほぼ同じに見えるラベル二種が"),
                   ("Waiting for the printer", "そしてプリンターが時々止まり")],
        "example": "“I'm not slow. I'm searching.” A packer, on the night shift.",
        "example_cue": "ある作業者の言葉が全てでした",
        "script": "作業者が遅いのではありません。 作業者は、 ラベルを取るたびに、 共用の棚まで歩いていました。 ほぼ同じに見えるラベル二種が、 並んでいました。 そしてプリンターが時々止まり、 "
                  "待っていました。 ある作業者の言葉が全てでした。 遅いんじゃない。 探しているんです。 何がないか気づきましたか？ 誰も責めていません。 これは人ではなく、 "
                  "作業についての事実です。 これを解く価値のある問題にどう変えますか？",
    },
    {
        "key": "p08", "num": 8, "title": "Define the Need",
        "points": [("User · need · insight", "ユーザーとニーズ"),
                   ("No solution inside the statement", "解決策は書きません"),
                   ("A baseline you can measure", "基準値も加えます")],
        "example": "Packers need the right label at hand, because look-alike labels and walking cause "
                   "errors. Now: 52 s vs 45 s TAKT, 12 errors per 1,000.",
        "example_cue": "プージャは一文を書きました",
        "script": "次にニーズを定義します。 良い文は、 ユーザーとニーズ、 気づきを示します。 解決策は書きません。 プージャは一文を書きました。 似たラベルと歩行が間違いを生むので、 "
                  "作業者には、 正しいラベルが手元に必要です。 基準値も加えます。 ステーションは五十二秒、 タクトは四十五秒でした。 そして千台に十二台、 ラベル間違いがありました。 "
                  "その文のどこかに、 プリンターはありますか？",
    },
    {
        "key": "p09", "num": 9, "title": "Ideate: Go Wide First",
        "points": [("Brainwrite before you discuss", "ブレインライティングでは"),
                   ("Ask “How might we…?”", "どうすればできるかと問い"),
                   ("SCAMPER and the waste lens", "スキャンパーを試すか")],
        "example": "Pooja's team: 23 ideas in 30 minutes, from packers, quality and stores.",
        "example_cue": "プージャのチームは",
        "script": "選ぶ前に、 広げましょう。 ブレインライティングでは、 話し合う前に、 全員が一人で案を書きます。 そうすれば、 声の大きい人が勝ちません。 どうすればできるかと問い、 "
                  "制約をチャンスに変えます。 スキャンパーを試すか、 八つのムダで見直します。 プージャのチームは、 三十分で案を二十三個書きました。 作業者と品質、 倉庫が皆参加しました。 "
                  "どうやって一つを選びますか？",
    },
    {
        "key": "p10", "num": 10, "title": "Select With a Scorecard",
        "points": [("Weight each criterion", "各基準に重みを付けます"),
                   ("Rate each concept, add the scores", "どの案も"),
                   ("Safety and quality are gates", "でも安全と品質は")],
        "example": "Label slots + scan check: 4.15. New printer at the station: 4.10.",
        "example_cue": "上位二つは接戦でした",
        "script": "シンプルな採点表を使います。 品質や受け入れ、 効果や実現性、 コストなど、 各基準に重みを付けます。 どの案も、 一から五で評価します。 掛けて足します。 でも安全と品質は、 "
                  "ただの点数ではありません。 関門です。 一つ落ちれば、 その案は外れます。 上位二つは接戦でした。 型式別ラベル枠とスキャン確認、 そしてステーションの新プリンター。 "
                  "わずかに枠が勝ちました。 まず何を試しますか？",
    },
    {
        "key": "p11", "num": 11, "title": "Prototype Small and Cheap",
        "points": [("Paper, cardboard or tape first", "紙や段ボール"),
                   ("One station before the line", "一つのステーションで試します"),
                   ("Hours, not months", "良い試作は")],
        "example": "Cardboard label slots, one per model, taped beside the packer.",
        "example_cue": "プージャの最初の試作は段ボールでした",
        "script": "できるだけ安く、 案を形にします。 紙や段ボール、 床のテープから始めます。 ライン全体の前に、 一つのステーションで試します。 良い試作は、 月ではなく時間で測ります。 "
                  "プージャの最初の試作は段ボールでした。 型式ごとのラベル枠を、 作業者のすぐ横に貼り、 スキャナーを手元に。 費用はほぼゼロ。 でも効いたかどうか、 どう分かるのでしょう？",
    },
    {
        "key": "p12", "num": 12, "title": "Plan the Test",
        "points": [("A clear hypothesis", "仮説を書きます"),
                   ("Scope, metrics and comparison", "範囲と指標"),
                   ("A decision rule agreed up front", "判断ルールを先に合意します")],
        "example": "Hypothesis: label slots + scan check bring cycle time inside TAKT and cut label errors "
                   "by at least 75%.",
        "example_cue": "プージャの仮説は明確でした",
        "script": "始める前に、 テストを計画します。 仮説を書きます。 これを変えれば、 こうなるはず。 範囲と指標、 比べる対象を決めます。 判断ルールを先に合意します。 "
                  "採用か修正か中止かです。 プージャの仮説は明確でした。 枠とスキャン確認で、 サイクルタイムがタクト内に入る。 そしてラベル間違いが、 四分の三以上減る。 "
                  "どうなったと思いますか？",
    },
    {
        "key": "p13", "num": 13, "title": "The Results",
        "points": [("Cycle time: 52 s down to 44 s", "サイクルタイムは"),
                   ("Good pumps per shift: 500 up to 610", "シフトあたりの良品ポンプは"),
                   ("Label errors: 12 down to 2 per 1,000", "ラベル間違いは"),
                   ("Walking: 4 m down to 1.2 m", "歩行は半分以上減りました")],
        "example": "18 of 20 packers used the new method: 90% adoption.",
        "example_cue": "そして作業者二十人中十八人が",
        "script": "試行はほぼ成功でした。 サイクルタイムは、 五十二秒から四十四秒に下がりました。 これでタクト内です。 シフトあたりの良品ポンプは、 五百台から六百十台に増えました。 "
                  "ラベル間違いは、 千台あたり十二から二に減りました。 歩行は半分以上減りました。 そして作業者二十人中十八人が、 新方法を使いました。 九十パーセントです。 "
                  "ではプージャは明日展開すべきでしょうか？",
    },
    {
        "key": "p14", "num": 14, "title": "Adapt Before You Roll Out",
        "points": [("Not 100% adoption? Find out why", "作業者二人が方法を守りませんでした"),
                   ("Simplify the hard step, test again", "その手順を簡単にし"),
                   ("Check other factors didn't cause it", "そして楽な型式構成や増員など")],
        "example": "The two packers were left-handed. The slots were on the right. Mirror the layout.",
        "example_cue": "二人は左利きで",
        "script": "まだです。 作業者二人が方法を守りませんでした。 そこで理由を聞きました。 二人は左利きで、 枠が右側にあったのです。 彼女は配置を左右反転して、 その手順を簡単にし、 "
                  "再テストしました。 そして楽な型式構成や増員など、 他の要因が改善を生んでいないか確認します。 標準化はその後です。 成功をどう測りますか？",
    },
    {
        "key": "p15", "num": 15, "title": "Measure, Standardize, Start",
        "points": [("Outcome, process, adoption, balance", "成果とプロセス"),
                   ("Standardize, train, review at 30/60/90", "それから標準化し"),
                   ("Start tomorrow: 10 cycles, 3 people", "明日から始めましょう")],
        "example": "Pooja's 90-day review: errors held at 2 per 1,000, adoption at 100%.",
        "example_cue": "九十日後も",
        "script": "成果とプロセス、 定着とバランスを測ります。 安全やコストなど、 他が悪化していないか？ それから標準化し、 全シフトを教育し、 三十日と六十日、 九十日で見直します。 "
                  "九十日後も、 プージャの間違いは千台あたり二のままで、 全作業者が方法を使っていました。 明日から始めましょう。 つらい作業を一つ、 十サイクル見て、 三人と話し、 "
                  "ニーズを一つ書きます。",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "steps", "items": [
        {"label": "Empathize", "with": 1}, {"label": "Define", "with": 1},
        {"label": "Ideate", "with": 1}, {"label": "Prototype", "with": 2},
        {"label": "Test", "with": 2}]},
    "p02": {"type": "icons", "items": [
        {"label": "Lean tools stay", "icon": "wrench", "with": 0},
        {"label": "Right problem first", "icon": "search", "with": 1},
        {"label": "Owned by the users", "icon": "hand", "tone": "good", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Imposed method", "sub": "Gone in two weeks", "icon": "cross", "tone": "bad", "with": "example"},
            {"label": "Co-designed method", "sub": "People keep it", "icon": "check", "tone": "good", "with": "example"}]}},
    "p03": {"type": "icons", "items": [
        {"label": "Observe", "icon": "search", "with": 0},
        {"label": "Facts first", "icon": "clipboard", "with": 1},
        {"label": "Small trials", "icon": "shape", "with": 2},
        {"label": "Acceptance", "icon": "person", "tone": "good", "with": 3}]},
    "p04": {"type": "icons", "items": [
        {"label": "Automating a mess", "icon": "gear", "tone": "bad", "with": 0},
        {"label": "Symptom only", "icon": "warning", "tone": "bad", "with": 1},
        {"label": "Can't be followed", "icon": "cross", "tone": "bad", "with": 2},
        {"label": "Big spend, no test", "icon": "trash", "tone": "bad", "with": 3}]},
    "p05": {"type": "steps", "items": [
        {"label": "Empathize", "with": 0}, {"label": "Define", "with": 0},
        {"label": "Ideate", "with": 0}, {"label": "Prototype", "with": 1},
        {"label": "Test", "with": 1}],
        "then": {"type": "icons", "with": 2, "items": [
            {"label": "Desirable", "sub": "Users need it", "icon": "person", "with": 2},
            {"label": "Feasible", "sub": "We can do it", "icon": "wrench", "with": 2},
            {"label": "Viable", "sub": "Worth the cost", "icon": "scale", "tone": "good", "with": 2}]}},
    "p06": {"type": "icons", "items": [
        {"label": "Observe", "icon": "search", "with": 0},
        {"label": "Interview", "icon": "person", "with": 1},
        {"label": "Shadow", "icon": "walk", "with": 2},
        {"label": "Say · think · do · feel", "icon": "clipboard", "with": 3}]},
    "p07": {"type": "flow", "items": [
        {"label": "Walk to the rack", "icon": "walk", "tone": "bad", "with": 0},
        {"label": "Look-alike labels", "icon": "label", "tone": "bad", "with": 1},
        {"label": "Wait for the printer", "icon": "clock", "tone": "bad", "with": 2}]},
    "p08": {"type": "doc", "items": [
        {"label": "User: the packers", "icon": "person", "with": 0},
        {"label": "Need: the right label at hand", "icon": "label", "with": "example"},
        {"label": "Insight: look-alikes and walking", "icon": "search", "with": "example"},
        {"label": "Baseline: 52 s vs 45 s, 12 per 1,000", "icon": "chartUp", "with": 2}]},
    "p09": {"type": "icons", "items": [
        {"label": "Brainwriting", "icon": "clipboard", "with": 0},
        {"label": "How might we…?", "icon": "key", "with": 1},
        {"label": "SCAMPER, 8 wastes", "icon": "search", "with": 2}],
        "then": {"type": "stat", "value": 23, "icon": "key", "label": "ideas in 30 minutes",
                 "unit": "packers, quality and stores", "with": "example"}},
    "p10": {"type": "versus", "items": [
        {"label": "New printer", "sub": "Score 4.10 of 5", "icon": "cross", "tone": "bad", "with": "example"},
        {"label": "Label slots + scan check", "sub": "Score 4.15 of 5", "icon": "check", "tone": "good", "with": "example"}]},
    "p11": {"type": "ladder", "top": "CHEAPEST", "bottom": "BIGGEST", "items": [
        {"label": "Paper, cardboard, tape", "icon": "shape", "with": 0},
        {"label": "One-station pilot", "icon": "pin", "with": 1},
        {"label": "Line trial", "icon": "sequence", "with": 1}],
        "then": {"type": "stat", "value": 1, "suffix": " slot per model", "icon": "label", "label": "cardboard, taped by the packer",
                 "unit": "scanner within reach", "with": "example"}},
    "p12": {"type": "flow", "items": [
        {"label": "Hypothesis", "icon": "key", "with": 0},
        {"label": "Scope and metrics", "icon": "clipboard", "with": 1},
        {"label": "Adopt · adapt · stop", "icon": "scale", "tone": "good", "with": 2}]},
    "p13": {"type": "compare", "before": {"label": "Before", "value": 12}, "after": {"label": "Trial", "value": 2},
            "unit": "label errors per 1,000 pumps", "note": "Cycle 52 s → 44 s · 500 → 610 good pumps", "with": 2,
            "then": {"type": "stat", "value": 90, "suffix": "%", "icon": "person", "label": "adoption",
                     "unit": "18 of 20 packers", "with": "example"}},
    "p14": {"type": "flow", "items": [
        {"label": "Ask why", "icon": "person", "with": 0},
        {"label": "Mirror the layout", "icon": "shape", "with": 1},
        {"label": "Check the model mix", "icon": "search", "with": 2},
        {"label": "Then standardize", "icon": "check", "tone": "good", "with": 2}]},
    "p15": {"type": "timeline", "items": [
        {"label": "Standardize, train", "sub": "Day 0", "icon": "clipboard", "with": 1},
        {"label": "Review", "sub": "30 · 60", "icon": "search", "with": 1},
        {"label": "Errors held at 2", "sub": "90 days", "icon": "check", "tone": "good", "with": "example"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "Which is the best Design Thinking challenge statement?",
        "options": ["We need a faster label printer at packing",
                    "Packers need the right label at hand, because look-alike labels and walking cause errors",
                    "Packers must be more careful with labels"],
        "correct": 1,
        "explanation": "It names the user, the need and the insight, without choosing a solution or blaming "
                       "anyone. The others are a solution and a blame.",
        "q_script": "確認です。 最も良い課題文はどれでしょう？ 数秒考えてください。",
        "a_script": "二番目です。 ユーザーとニーズ、 気づきを示しています。 最初は既に解決策で、 最後はただの非難です。",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "A pilot cuts cycle time, but only 6 of 10 operators use the new method. What next?",
        "options": ["Roll it out: the numbers improved",
                    "Ask the other four why, simplify, and test again",
                    "Make it mandatory and audit daily"],
        "correct": 1,
        "explanation": "Low adoption is evidence too. Find out what makes the method hard for those users, "
                       "improve it, and re-test before you standardize.",
        "q_script": "もう一問、 場面です。 試行でサイクルタイムが減りました。 でも新方法を使う作業者は、 十人中六人だけです。 チームはどうすべきでしょう？ 考えてみましょう。",
        "a_script": "残りの四人に理由を聞き、 難しい部分を簡単にし、 再テストします。 低い定着率も証拠です。 他の結果と同じように扱います。",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
