"""kaizen in Japanese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Japanese neural female voice (ja-JP-NanamiNeural).

  bash tools/build_hindi.sh kaizen_ja --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "kz_ja"
NAME = "kaizen_ja"
LANG = "ja"
VOICE = "ja-JP-NanamiNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Japanese script for the voice. Longest first.
SPOKEN = {
    "Low Cost Automation": "ローコストオートメーション",
    "Kaizen": "改善",
    "Gemba": "現場",
    "Check": "評価",
    "Plan": "計画",
    "PDCA": "PDCA",
    "SDCA": "SDCA",
    "ECRS": "ECRS",
    "TAKT": "タクト",
    "SOP": "SOP",
    "Act": "改善",
    "Do": "実行",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "スレシュのラインでは、 モニターを毎回二度ひっくり返していました。 一度伏せて、 また表に戻すのです。 誰も理由を聞きません。 ずっとそうしてきたからです。 よくある話ですね。 "
    "このレッスンでは、 カイゼン、 つまり継続的な向上を学びます。 作業する人たちが試した小さな変更が、 大きな成果になる様子を見ます。 モニター組立のラインリーダー、 "
    "スレシュを追います。"
)
OUTRO_SCRIPT = (
    "では覚えることを三つ。 カイゼンは日々の習慣で、 一度きりの行事ではありません。 小さく試し、 正直に測り、 ほかが悪化していないか確かめます。 そして成果はすべて標準化し、 "
    "次の出発点にします。 今週の行動です。 作業者一人に、 仕事の難しさを聞き、 小さな対策を一つ試してください。 レッスン完了、 お疲れさまでした。 "
    "次はローコストオートメーションを学びます。"
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Kaizen Means",
        "points": [("Change for the better", "より良く変えることです"),
                   ("Many small, disciplined changes", "多くの小さな変更による継続的な向上です"),
                   ("Made by the people closest to the work", "変更するのは")],
        "example": "Suresh's line: two flips of every monitor, every unit, every shift.",
        "example_cue": "スレシュのラインでは",
        "script": "カイゼンは日本語で、 より良く変えることです。 工場では、 多くの小さな変更による継続的な向上です。 変更するのは、 仕事に一番近い人たちです。 しかも毎日です。 "
                  "年に一度の大プロジェクトではありません。 スレシュのラインでは、 どのシフトでも、 モニターを二度返していました。 重い持ち上げが、 週に数千回です。 "
                  "では何があればカイゼンと言えるでしょう？",
    },
    {
        "key": "p02", "num": 2, "title": "What Makes It Kaizen",
        "points": [("Continuous and people-driven", "継続的であることです"),
                   ("Starts at the gemba", "現場から始め"),
                   ("Low cost first, backed by data", "まず低コストの案を試し"),
                   ("Ends in a new standard", "最後は新しい標準")],
        "example": "Each improved standard is the baseline for the next Kaizen.",
        "example_cue": "そしてその新しい基準から",
        "script": "特徴がいくつかあります。 継続的であることです。 技術者だけでなく、 人が進めます。 現場から始め、 実際に見たものを使います。 まず低コストの案を試し、 "
                  "結果をデータで確かめます。 最後は新しい標準、 今わかる最良の方法です。 そしてその新しい基準から、 サイクルがまた始まります。 どんな考え方が必要でしょう？",
    },
    {
        "key": "p03", "num": 3, "title": "The Kaizen Mindset",
        "points": [("Every process can improve", "どのプロセスも良くできます"),
                   ("Problems are for learning, not blame", "問題は学ぶ機会で"),
                   ("Creativity before capital", "資金より知恵を使うこと")],
        "example": "“We've always flipped it” is exactly the sentence Kaizen questions.",
        "example_cue": "「ずっとこうしてきた」",
        "script": "まず信念があります。 どのプロセスも良くできます。 良いプロセスでもです。 問題は学ぶ機会で、 人を責める理由ではありません。 決める前に、 現地で見ること。 "
                  "資金より知恵を使うこと。 テープの目印が、 新しい機械に勝つこともよくあります。 「ずっとこうしてきた」、 これこそカイゼンが問う言葉です。 最近ラインで聞いたのはいつですか？",
    },
    {
        "key": "p04", "num": 4, "title": "Types of Kaizen",
        "points": [("Daily Kaizen: minutes to days", "日々のカイゼンは"),
                   ("Point Kaizen: one specific loss", "ポイントカイゼンは"),
                   ("Kaizen event: three to five days", "カイゼンイベントは"),
                   ("System Kaizen: end-to-end flow", "システムカイゼンは")],
        "example": "The double flip: a point Kaizen, owned by Suresh's own team.",
        "example_cue": "二度返しはポイントカイゼンで",
        "script": "カイゼンには大きさがあります。 日々のカイゼンは、 小さく身近です。 工具を近くに置くなどです。 ポイントカイゼンは、 一つのロスを数時間か数日で狙います。 "
                  "カイゼンイベントは、 部門横断のチームで三日から五日行います。 システムカイゼンは、 部門間の流れを数週間で直します。 二度返しはポイントカイゼンで、 "
                  "スレシュのチームが担当しました。 一番の悩みには、 どれが合うでしょう？",
    },
    {
        "key": "p05", "num": 5, "title": "Kaizen Runs on PDCA",
        "points": [("Plan: observe, define, find the cause", "計画とは"),
                   ("Do: a small, safe trial", "実行とは"),
                   ("Check: compare with the baseline", "評価とは"),
                   ("Act: standardize, or learn and repeat", "処置とは")],
        "example": "SDCA holds the standard. PDCA improves it.",
        "example_cue": "その対となるもの",
        "script": "どのカイゼンもPDCAに従います。 計画とは、 観察して差を定め、 原因を探すことです。 実行とは、 小さく安全な試行です。 評価とは、 結果を基準や目標と比べることです。 "
                  "処置とは、 標準化するか、 学んでまた試すことです。 その対となるもの、 SDCAは標準を保ちます。 強いチームは両方を使い分けます。 PDCAがなければ、 "
                  "案はただの未検証の変更です。 どこから始めますか？",
    },
    {
        "key": "p06", "num": 6, "title": "See It at the Gemba",
        "points": [("Watch the work as it really is", "実際の作業を見ます"),
                   ("Count walking, reaching, flipping", "歩行・手伸ばし・探索・持ち上げを数えます"),
                   ("Ask what makes the job hard", "作業者に聞きます")],
        "example": "Flip face down to fit the stand, flip face up to test. Two lifts of a 6 kg monitor.",
        "example_cue": "スレシュのチームはすぐ気づきました",
        "script": "もちろん、 現場からです。 SOPどおりではなく、 実際の作業を見ます。 歩行・手伸ばし・探索・持ち上げを数えます。 何が仕事を大変にしているか、 作業者に聞きます。 "
                  "スレシュのチームはすぐ気づきました。 台を付けるため、 モニターを一度伏せます。 検査のため、 また表に戻します。 六キロのモニターを、 毎回二回持ち上げるのです。 "
                  "何を書き留めますか？",
    },
    {
        "key": "p07", "num": 7, "title": "Define the Problem",
        "points": [("Symptom, then the facts", "まず症状からです"),
                   ("Measure the loss", "ロスを測り"),
                   ("A target with a deadline", "期限付きの目標を決め")],
        "example": "Cycle 38 s vs 35 s TAKT. 2 flips per unit. 15 panel scratches per 1,000.",
        "example_cue": "スレシュの事実は明確でした",
        "script": "まず症状からです。 ラインは毎時の目標に届きませんでした。 次に事実を集めます。 ロスを測り、 事実と意見を分けます。 スレシュの事実は明確でした。 サイクルタイムは三十八秒、 "
                  "タクトは三十五秒です。 返すたびに傷のリスクがあり、 千枚中十五枚に傷がありました。 期限付きの目標を決め、 解決策は入れません。 何を目指しますか？",
    },
    {
        "key": "p08", "num": 8, "title": "Generate Ideas",
        "points": [("Ask the operators first", "まず作業者に聞きます"),
                   ("Use ECRS", "ECRSを使います"),
                   ("Look at other lines", "他のラインや")],
        "example": "Leela, an operator: “Why not fit the stand while the monitor's still in its tray?”",
        "example_cue": "夜勤の作業者",
        "script": "次は案を出します。 たくさん出しましょう。 まず作業者に聞きます。 何がこの仕事を難しくしているか。 どうすれば一工程減らせるか。 ECRSを使います。 "
                  "排除・結合・入替・簡素化です。 他のラインや、 他の業界も見ます。 夜勤の作業者、 リーラが一番の案を出しました。 トレーの中で伏せたまま、 台を付けたらどうか。 なぜ誰も、 "
                  "彼女に聞かなかったのでしょう？",
    },
    {
        "key": "p09", "num": 9, "title": "Choose the Idea",
        "points": [("Safety and quality are gates", "安全と品質は関門です"),
                   ("Score impact, ease, cost, speed", "次に効果・容易さ・コスト・速さを"),
                   ("It must fix a verified cause", "その案は")],
        "example": "Leela's idea: high on impact, ease and cost. It won.",
        "example_cue": "リーラの案は",
        "script": "簡単な採点表で選びます。 安全と品質は関門です。 通らなければ、 点数に関係なく不採用です。 次に効果・容易さ・コスト・速さを、 合意した重みで採点します。 その案は、 "
                  "確かめた原因に対応していること。 誰でも従えるほど簡単であること。 リーラの案は、 効果・容易さ・コストで高得点でした。 楽に勝ちました。 どう試しますか？",
    },
    {
        "key": "p10", "num": 10, "title": "Trial It Small",
        "points": [("A hypothesis and a scope", "仮説を書きます"),
                   ("Same measures as the baseline", "基準と同じ方法で測ります"),
                   ("Watch the people, not just the numbers", "作業者を見ます")],
        "example": "One station, one shift: re-sequenced steps and a foam pad in the tray. Cost: almost "
                   "nothing.",
        "example_cue": "スレシュの試行は",
        "script": "まず小さく安全に。 仮説を書きます。 トレーの中で台を付ければ、 二度の返しはなくなる。 範囲は一工程、 一シフトです。 基準と同じ方法で測ります。 数字だけでなく、 "
                  "作業者を見ます。 スレシュの試行は、 一工程で一シフト行いました。 作業順を変え、 トレーに緩衝材を敷きました。 費用はほぼゼロです。 どうなったでしょう？",
    },
    {
        "key": "p11", "num": 11, "title": "Check the Results",
        "points": [("Cycle time: 38 s down to 33 s", "サイクルタイムは三十三秒に下がり"),
                   ("Flips per unit: 2 down to 0", "二度の返しは消えました"),
                   ("Scratches: 15 down to 3 per 1,000", "傷は千枚中十五枚から三枚に減りました"),
                   ("Nothing else got worse", "ほかが悪化していないかも確かめました")],
        "example": "Balanced rule: the target improves, and safety, quality and delivery don't suffer.",
        "example_cue": "これがバランスの原則です",
        "script": "サイクルタイムは三十三秒に下がり、 タクト内に入りました。 二度の返しは消えました。 傷は千枚中十五枚から三枚に減りました。 ほかが悪化していないかも確かめました。 "
                  "検査結果・安全・次工程も問題なしです。 作業者は昼には、 腰が楽だと言いました。 これがバランスの原則です。 一つの数字を良くして、 別の数字を悪くするのは、 "
                  "カイゼンではありません。 では続くとどうしてわかるでしょう？",
    },
    {
        "key": "p12", "num": 12, "title": "Measure Honestly",
        "points": [("Same definitions, before and after", "前後で同じ定義を使います"),
                   ("Count good output, not gross", "良品を数えます"),
                   ("Check again at 30, 60, 90 days", "再確認します")],
        "example": "Day 30: still 33 s. Day 90: still 33 s, and 3 scratches per 1,000.",
        "example_cue": "スレシュは三十日と九十日に確認しました",
        "script": "正直に測ります。 前後で同じ定義を使います。 総生産ではなく、 良品を数えます。 割合だけでなく、 実際の変化を示します。 楽な機種構成など、 別の要因でないかも確かめます。 "
                  "さらに三十日・六十日・九十日で、 再確認します。 スレシュは三十日と九十日に確認しました。 まだ三十三秒です。 何で定着させますか？",
    },
    {
        "key": "p13", "num": 13, "title": "Standardize the Gain",
        "points": [("Update the SOP and standard work", "SOPと標準作業を更新します"),
                   ("Train everyone, remove the old way", "全作業者を訓練し"),
                   ("Name an owner and audit it", "責任者を決め")],
        "example": "The old flip instructions were removed from every station the same week.",
        "example_cue": "スレシュは同じ週に",
        "script": "カイゼンは、 標準になるまで終わりません。 SOPと標準作業を更新します。 全作業者を訓練し、 理解を確かめます。 古い方法はなくし、 誰も戻らないようにします。 "
                  "責任者を決め、 監査します。 スレシュは同じ週に、 古い返しの指示を全工程から外しました。 新しい方法が基準になりました。 そしてその基準から、 次のカイゼンが始まります。 "
                  "案を出し続けるには？",
    },
    {
        "key": "p14", "num": 14, "title": "Make It a Habit",
        "points": [("A visible idea board", "見える案ボードで"),
                   ("Quick replies to every idea", "どの案にも一週間以内に返事をします"),
                   ("Recognize the people", "人をたたえます")],
        "example": "Suresh's team: 40 ideas in 3 months, 27 tested, 19 standardized.",
        "example_cue": "三か月で",
        "script": "カイゼンを毎日の習慣にします。 見える案ボードで、 案が大事だと伝わります。 答えがノーでも、 どの案にも一週間以内に返事をします。 節約額だけでなく、 人をたたえます。 "
                  "そして毎週、 案の流れを見直します。 三か月で、 スレシュのチームは四十の案を出しました。 二十七を試し、 十九を標準化しました。 あなたのラインではどうなるでしょう？",
    },
    {
        "key": "p15", "num": 15, "title": "Start Tomorrow",
        "points": [("Pick one recurring pain", "ラインで繰り返す悩みを一つ選びます"),
                   ("Watch ten cycles, talk to the team", "十サイクル見て"),
                   ("Test the smallest safe fix", "次に最小で安全な対策を試します")],
        "example": "Kaizen = small improvements × disciplined repetition × ownership.",
        "example_cue": "小さな向上を",
        "script": "明日からの始め方です。 ラインで繰り返す悩みを一つ選びます。 十サイクル見て、 ロスを測ります。 作業する人と話し、 測れる目標を一つ決めます。 "
                  "次に最小で安全な対策を試します。 うまくいけば標準化します。 小さな向上を、 規律を持って、 担う人が繰り返す。 それで普通のラインが、 優れたラインになります。 "
                  "まず誰に聞きますか？",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Change for the better", "icon": "chartUp", "with": 0},
        {"label": "Small steps", "icon": "sequence", "with": 1},
        {"label": "By the team", "icon": "person", "tone": "good", "with": 2}],
        "then": {"type": "stat", "value": 2, "icon": "weight", "label": "flips of every monitor",
                 "unit": "every unit, every shift", "with": "example"}},
    "p02": {"type": "icons", "items": [
        {"label": "Continuous", "icon": "sequence", "with": 0},
        {"label": "Gemba-based", "icon": "walk", "with": 1},
        {"label": "Low cost, data", "icon": "scale", "with": 2},
        {"label": "New standard", "icon": "clipboard", "tone": "good", "with": 3}]},
    "p03": {"type": "versus", "items": [
        {"label": "“We've always done it”", "sub": "Accept the loss", "icon": "cross", "tone": "bad", "with": "example"},
        {"label": "“Every process can improve”", "sub": "Kaizen", "icon": "check", "tone": "good", "with": 0}]},
    "p04": {"type": "ladder", "top": "BIGGEST", "bottom": "SMALLEST", "items": [
        {"label": "System Kaizen", "sub": "Weeks", "icon": "stack", "with": 3},
        {"label": "Kaizen event", "sub": "3–5 days", "icon": "calendar", "with": 2},
        {"label": "Point Kaizen", "sub": "Hours to days", "icon": "pin", "with": 1},
        {"label": "Daily Kaizen", "sub": "Minutes", "icon": "hand", "with": 0}]},
    "p05": {"type": "flow", "items": [
        {"label": "Plan", "icon": "clipboard", "with": 0},
        {"label": "Do", "icon": "wrench", "with": 1},
        {"label": "Check", "icon": "search", "with": 2},
        {"label": "Act", "icon": "check", "tone": "good", "with": 3}]},
    "p06": {"type": "flow", "items": [
        {"label": "Face down: fit stand", "icon": "weight", "tone": "bad", "with": "example"},
        {"label": "Face up: test", "icon": "weight", "tone": "bad", "with": "example"},
        {"label": "Two 6 kg lifts", "icon": "warning", "tone": "bad", "with": "example"}]},
    "p07": {"type": "bars", "label": "TAKT", "value": 35, "suffix": " s", "with": "example", "items": [
        {"label": "Cycle time", "value": 38, "tone": "bad", "with": "example"}]},
    "p08": {"type": "icons", "items": [
        {"label": "Ask operators", "icon": "person", "with": 0},
        {"label": "ECRS", "icon": "key", "with": 1},
        {"label": "Other lines", "icon": "search", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Flip twice", "sub": "Today", "icon": "weight", "tone": "bad", "with": "example"},
            {"label": "Fit stand in the tray", "sub": "Leela's idea", "icon": "check", "tone": "good", "with": "example"}]}},
    "p09": {"type": "icons", "with": "example", "items": [
        {"label": "Robot arm", "sub": "Score 2.4", "icon": "gear", "with": "example"},
        {"label": "Lifting aid", "sub": "Score 3.6", "icon": "weight", "with": "example"},
        {"label": "Leela's idea", "sub": "Score 4.7 of 5", "icon": "check", "tone": "good", "with": "example"}]},
    "p10": {"type": "doc", "items": [
        {"label": "Hypothesis: both flips disappear", "icon": "key", "with": 0},
        {"label": "Scope: one station, one shift", "icon": "pin", "with": 0},
        {"label": "Same measures as baseline", "icon": "scale", "with": 1},
        {"label": "Foam pad + new sequence", "icon": "shape", "with": "example"}]},
    "p11": {"type": "compare", "before": {"label": "Before", "value": 15}, "after": {"label": "Trial", "value": 3},
            "unit": "panel scratches per 1,000 monitors", "note": "Cycle 38 s → 33 s · flips 2 → 0", "with": 2},
    "p12": {"type": "timeline", "items": [
        {"label": "Baseline", "sub": "Before", "icon": "clipboard", "with": 0},
        {"label": "Still 33 s", "sub": "Day 30", "icon": "check", "with": "example"},
        {"label": "Still 33 s", "sub": "Day 90", "icon": "check", "tone": "good", "with": "example"}]},
    "p13": {"type": "flow", "items": [
        {"label": "Update SOP", "icon": "clipboard", "with": 0},
        {"label": "Train, remove old way", "icon": "person", "with": 1},
        {"label": "Owner and audit", "icon": "search", "tone": "good", "with": 2}]},
    "p14": {"type": "bars", "label": "", "note": "Suresh's team, first three months", "with": "example", "items": [
        {"label": "Ideas", "value": 40, "with": "example"},
        {"label": "Tested", "value": 27, "with": "example"},
        {"label": "Standardized", "value": 19, "tone": "good", "with": "example"}]},
    "p15": {"type": "steps", "items": [
        {"label": "One recurring pain", "with": 0},
        {"label": "Ten cycles, talk to the team", "with": 1},
        {"label": "Smallest safe fix", "with": 2},
        {"label": "Standardize", "with": "example"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "Which is the best Kaizen problem statement?",
        "options": ["“We need a robot arm on the monitor line”",
                    "“Cycle time is 38 s vs a 35 s TAKT, with 2 flips per unit; reach 35 s in 4 weeks”",
                    "“Operators are too slow”"],
        "correct": 1,
        "explanation": "A good statement has the measured gap, the observed loss and a target with a deadline, "
                       "without naming a solution or blaming people.",
        "q_script": "確認です。 カイゼンの問題記述として、 一番良いのはどれでしょう？ 少し考えてください。",
        "a_script": "二番目です。 測った差、 観察したロス、 期限付きの目標があります。 ほかは解決策と、 人を責める内容です。",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "A trial cuts cycle time by 4 seconds, but operators report shoulder strain. What now?",
        "options": ["Standardize it: the target improved",
                    "Treat it as not yet successful: adapt the method and re-test",
                    "Rotate operators every hour and keep it"],
        "correct": 1,
        "explanation": "The balanced rule: a Kaizen succeeds only if safety, quality and people don't suffer. "
                       "Strain means the method needs changing before it becomes the standard.",
        "q_script": "もう一問、 今度は場面です。 試行でサイクルタイムが四秒減りました。 でも作業者は肩の痛みを訴えています。 チームはどうすべきでしょう？ 考えてみてください。",
        "a_script": "まだ成功ではありません。 方法を変えて、 もう一度試します。 カイゼンは、 安全と人を犠牲にしないときだけ成立します。",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
