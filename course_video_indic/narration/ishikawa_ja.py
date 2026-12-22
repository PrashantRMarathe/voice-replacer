"""ishikawa in Japanese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Japanese neural female voice (ja-JP-NanamiNeural).

  bash tools/build_hindi.sh ishikawa_ja --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "ik_ja"
NAME = "ishikawa_ja"
LANG = "ja"
VOICE = "ja-JP-NanamiNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Japanese script for the voice. Longest first.
SPOKEN = {
    "Kaoru Ishikawa": "石川馨",
    "Ishikawa": "石川",
    "Pareto": "パレート",
    "Jidoka": "自働化",
    "Gemba": "現場",
    "PFMEA": "PFMEA",
    "SOP": "SOP",
    "ESD": "ESD",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "スイッチラインのポート試験不良が、 一週間で六倍に増えました。 最初の会議は二時間。 決まったのは一つだけ。 新しい試験機を買うことです。 よくある話ですね。 "
    "このレッスンでは、 石川ダイアグラム、 別名フィッシュボーンを学びます。 原因を広く探し、 お金を使う前に、 本当の原因を証明する方法です。 ネットワークスイッチラインの、 "
    "品質エンジニア、 ニキルを追います。"
)
OUTRO_SCRIPT = (
    "では覚えておく三つのことです。 頭には鋭く測れる結果を置きます。 六つのエム全体を、 非難せずに広く探します。 そして証拠が証明するまで、 どの骨も推測として扱います。 "
    "今週のアクションです。 繰り返す問題を一つ選んで、 フィッシュボーンを描き、 最初に検証する原因を三つ選びます。 このレッスン、 よく頑張りました。 次は自働化を学びます。"
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What a Fishbone Is",
        "points": [("One problem at the head", "頭に問題を一つ置きます"),
                   ("Possible causes on the bones", "考えられる原因はすべて骨から分かれ"),
                   ("A team thinking tool", "チームの道具なので")],
        "example": "Nikhil's problem: network switches failing the port-link test.",
        "example_cue": "ニキルの問題は",
        "script": "石川ダイアグラムは、 魚の骨のような形です。 頭に問題を一つ置きます。 考えられる原因はすべて骨から分かれ、 グループに分けます。 チームの道具なので、 "
                  "全員が探索の全体を一枚で見られます。 最初の思いつきに飛びつくのを防ぎます。 ニキルの問題は、 スイッチのポートリンク試験の不良でした。 この道具はどこから来たのでしょう？",
    },
    {
        "key": "p02", "num": 2, "title": "Origins, and Its Limits",
        "points": [("Kaoru Ishikawa, quality pioneer", "日本の品質の専門家"),
                   ("One of seven basic quality tools", "品質管理の七つ道具の一つです"),
                   ("Shows possible causes, proves nothing", "どれも証明しません")],
        "example": "Buying a new tester was a guess. The fishbone would make it one guess among many.",
        "example_cue": "新しい試験機の購入は",
        "script": "日本の品質の専門家、 石川馨が広めました。 品質管理の七つ道具の一つです。 でも大事な点があります。 考えられる原因を示すだけで、 どれも証明しません。 証明は後で、 "
                  "観察・測定・試行から得ます。 新しい試験機の購入は、 ただの推測でした。 フィッシュボーンなら、 それも多くの推測の一つになります。 では魚はどんな形でしょう？",
    },
    {
        "key": "p03", "num": 3, "title": "Anatomy of the Fish",
        "points": [("Head: the effect", "頭は結果"),
                   ("Spine and major bones: cause families", "背骨がすべてを頭につなぎます"),
                   ("Minor bones: specific causes", "小骨には具体的な原因が入り")],
        "example": "Write a cause as “suspected” until it's proven.",
        "example_cue": "ニキルのルールは簡単です",
        "script": "左から右へ読みます。 頭は結果、 解決したい問題です。 背骨がすべてを頭につなぎます。 大骨は原因のグループで、 機械や方法などです。 小骨には具体的な原因が入り、 "
                  "さらに細い骨で深く掘ります。 ニキルのルールは簡単です。 証明されるまで、 どの原因も容疑者です。 頭には何を書くのでしょう？",
    },
    {
        "key": "p04", "num": 4, "title": "A Sharp Effect",
        "points": [("What, where, when, how much", "何が・どこで・いつ・どれだけ不良か"),
                   ("A baseline and a denominator", "基準値と"),
                   ("One defect mode at a time", "一度に一つの不良モードに絞ります")],
        "example": "“Port-link failures on switch Line 3 rose from 5 to 32 per 1,000 this week.”",
        "example_cue": "ニキルは一文を書きました",
        "script": "あいまいな頭は、 あいまいな魚になります。 品質が悪い、 では役に立ちません。 何が・どこで・いつ・どれだけ不良か、 書きます。 基準値と、 明確な分母を加えます。 "
                  "一度に一つの不良モードに絞ります。 ニキルは一文を書きました。 三号スイッチラインのポートリンク不良が、 今週は千台あたり五から三十二に増えた。 ずっと鋭いのがわかりますね？",
    },
    {
        "key": "p05", "num": 5, "title": "The 6M: People, Machine, Method",
        "points": [("People: skill, workload, handover", "人の骨は"),
                   ("Machine: wear, settings, maintenance", "機械の骨は"),
                   ("Method: sequence, SOP, changeover", "方法の骨は")],
        "example": "Use the families as prompts, not rigid boxes.",
        "example_cue": "ヒントとして使います",
        "script": "多くのチームは、 六つのエムという六つのグループを使います。 人の骨は、 技能・訓練・負荷・引き継ぎです。 機械の骨は、 治具の摩耗・設定・保全・ソフトです。 方法の骨は、 "
                  "手順・SOP・段取り替え・準備確認です。 グループごとに、 チームに一つ聞きます。 これで結果を説明できるか？ 型ではなく、 ヒントとして使います。 "
                  "一つの原因が二つにまたがることもあります。 残りの三つは？",
    },
    {
        "key": "p06", "num": 6, "title": "Material, Measurement, Environment",
        "points": [("Material: supplier, lot, handling", "材料の骨は"),
                   ("Measurement: gauges, test limits, false rejects", "測定の骨は"),
                   ("Environment: ESD, humidity, dust, heat", "環境の骨は")],
        "example": "Measurement is the one teams forget. Is the tester itself telling the truth?",
        "example_cue": "測定は最も忘れられがちです",
        "script": "材料の骨は、 仕入先のばらつき、 ロット違い・運搬時の損傷です。 測定の骨は、 ゲージ・試験規格・校正・誤判定です。 環境の骨は、 ESD・湿度・ほこり・光・熱です。 "
                  "測定は最も忘れられがちです。 試験機自体は正しいでしょうか？ この問いを覚えておきましょう。 摩耗した治具は、 良品を一日中不良にします。 描く前に、 何を集めるべきでしょう？",
    },
    {
        "key": "p07", "num": 7, "title": "Collect Evidence First",
        "points": [("A Pareto of defect types", "まず不良の種類のパレート図で"),
                   ("Split by shift, lot, station, tester", "シフト・ロット・工程・試験機で層別します"),
                   ("Compare good units with bad", "良品と不良品を並べて比べます")],
        "example": "Failures clustered on two of the four test stations.",
        "example_cue": "ニキルの最初の層別は意外でした",
        "script": "データを持ち込みましょう。 まず不良の種類のパレート図で、 最大のものに取り組みます。 データを、 シフト・ロット・工程・試験機で層別します。 良品と不良品を並べて比べます。 "
                  "ニキルの最初の層別は意外でした。 不良の大半が、 四つの試験工程のうち、 二つだけから出ていました。 それだけで、 何を疑いますか？",
    },
    {
        "key": "p08", "num": 8, "title": "Build It: Eight Steps",
        "points": [("Define the effect, gather the team", "結果を定め"),
                   ("Draw the bones, brainstorm, no blame", "頭と背骨とグループを描きます"),
                   ("Ask why, merge, prioritize", "なぜ起こりうるかを問い"),
                   ("Assign owners to test causes", "各原因の検証に担当者を決めます")],
        "example": "Nikhil's team: production, quality, test, maintenance and stores.",
        "example_cue": "ニキルのチームは",
        "script": "八つの手順で作ります。 結果を定め、 部門横断のチームを集めます。 頭と背骨とグループを描きます。 議論も非難もせず、 原因を出し合います。 なぜ起こりうるかを問い、 "
                  "深く掘ります。 重複をまとめ、 データで優先順位を付けます。 各原因の検証に担当者を決めます。 ニキルのチームは、 製造・品質・試験・保全・倉庫の混成でした。 なぜ倉庫も？",
    },
    {
        "key": "p09", "num": 9, "title": "Nikhil's Fishbone",
        "points": [("Machine: press-fit height drift", "機械の骨には"),
                   ("Measurement: worn test cables", "測定の骨には"),
                   ("Material, method, people, environment", "他の骨には")],
        "example": "Twenty-three possible causes in forty minutes.",
        "example_cue": "四十分で",
        "script": "材料の問題は、 倉庫から始まることが多いからです。 チームが見つけたのはこれです。 機械の骨には、 止め高さがずれうる圧入工具。 測定の骨には、 何千回も抜き差しされた、 "
                  "折り返し試験ケーブル。 他の骨には、 新しいポート部品のロット、 嵌合確認の抜け、 臨時の作業者、 ESD記録。 四十分で、 考えられる原因は二十三個。 どれから検証しますか？",
    },
    {
        "key": "p10", "num": 10, "title": "Fishbone, Then Five Whys",
        "points": [("Fishbone goes wide", "フィッシュボーンは広く探します"),
                   ("Five whys goes deep", "なぜなぜは深く"),
                   ("Never stop at operator error", "作業者のミスで止めてはいけません")],
        "example": "Why worn cables? No change limit. Why? Cables weren't in the maintenance plan.",
        "example_cue": "試験ケーブルの例です",
        "script": "二つの道具を併用します。 フィッシュボーンは広く探します。 なぜなぜは深く、 選んだ一本を掘ります。 試験ケーブルの例です。 なぜ摩耗した？ 誰も交換しなかった。 "
                  "なぜでしょう？ 保全計画になかった。 作業者のミスで止めてはいけません。 何がミスを許したかを問います。 もっともらしい連鎖でも、 証明ではありません。 "
                  "原因はどう証明しますか？",
    },
    {
        "key": "p11", "num": 11, "title": "Prove It: The Evidence Ladder",
        "points": [("Observe it at the gemba", "現場で状態を観察します"),
                   ("Trace and measure", "ロット・シフト・工程・設備までたどります"),
                   ("Experiment, then replicate", "一度に一つの要因だけ変えて")],
        "example": "Votes don't count. A single good trial isn't proof either.",
        "example_cue": "多数決は証拠になりません",
        "script": "証拠のはしごを登ります。 現場で状態を観察します。 不良の出どころを、 ロット・シフト・工程・設備までたどります。 校正済みの道具で測ります。 一度に一つの要因だけ変えて、 "
                  "管理された実験をします。 そして再現し、 結果が本当に消えることを示します。 多数決は証拠になりません。 一回の良い試行も証明ではありません。 "
                  "ではニキルは何を証明したのでしょう？",
    },
    {
        "key": "p12", "num": 12, "title": "Two Causes, Both Real",
        "points": [("Worn cables: false failures", "新しいケーブルで"),
                   ("Press height drift: real failures", "圧入の止めがずれて"),
                   ("Causes can coexist", "原因は二つ")],
        "example": "Retest with new cables: 6 of 10 'failed' switches passed. The other 4 had shallow ports.",
        "example_cue": "不良だったスイッチ十台を",
        "script": "不良だったスイッチ十台を、 新品のケーブルで再試験しました。 六台が合格。 新しいケーブルで、 誤った不良はすぐ減りました。 残りの四台は本当の不良でした。 "
                  "圧入の止めがずれて、 ポートが浅く入っていたのです。 原因は二つ、 どちらも本物で、 同時です。 思うよりよくあることです。 片方だけ直しても、 問題は半分残ります。 "
                  "新しい試験機では、 どちらも直りませんでした。 ではどんな対策をとりますか？",
    },
    {
        "key": "p13", "num": 13, "title": "Strong Corrective Actions",
        "points": [("Design it out before retraining", "原因を設計でなくします"),
                   ("Locks, interlocks, counters", "ロックやインターロック"),
                   ("Update SOP, PFMEA, control plan", "そしてSOP")],
        "example": "Cable insertion counter with a change limit. Press height check and lock at every shift "
                   "start.",
        "example_cue": "ニキルのチームは",
        "script": "注意喚起や再教育に頼る前に、 原因を設計でなくします。 ロックやインターロック、 カウンター、 治具を使います。 そしてSOP、 PFMEA、 管理計画、 "
                  "教育を一緒に更新します。 ニキルのチームは、 全試験ケーブルに、 抜き差しカウンターと交換上限を付けました。 圧入高さは、 毎シフト開始時に確認し、 固定しました。 "
                  "効いたとどうわかるでしょう？",
    },
    {
        "key": "p14", "num": 14, "title": "Prove It Worked",
        "points": [("Set the target before you start", "目標は結果を見た後ではなく"),
                   ("A fixed window and sample size", "期間とサンプル数を固定します"),
                   ("32 → 4 per 1,000, held for 30 days", "不良は千台あたり三十二から四に減り")],
        "example": "Zero false failures from worn cables, over 30 production days.",
        "example_cue": "摩耗ケーブルによる誤った不良は",
        "script": "目標は結果を見た後ではなく、 変更の前に決めます。 期間とサンプル数を固定します。 ニキルは生産三十日を選びました。 摩耗したケーブルでカウンターを試し、 "
                  "使用を止めることも証明しました。 不良は千台あたり三十二から四に減り、 そのまま続きました。 摩耗ケーブルによる誤った不良は、 一件もありません。 試験機の予算は、 "
                  "引き出しに戻りました。 どんな失敗を避けるべきでしょう？",
    },
    {
        "key": "p15", "num": 15, "title": "Mistakes and Best Practices",
        "points": [("Vague effects and mixed defects", "あいまいな結果"),
                   ("Missing functions in the room", "保全・試験・倉庫を外すこと"),
                   ("No validation after the session", "出し合いで終わり")],
        "example": "Keep rejected causes on the chart, with the evidence that ruled them out.",
        "example_cue": "却下した原因も",
        "script": "よくある失敗に気をつけます。 あいまいな結果、 複数の不良の混在。 保全・試験・倉庫を外すこと。 仕組みを見ずに、 作業者の不注意と書くこと。 出し合いで終わり、 "
                  "検証も担当者もないこと。 却下した原因も、 除外した証拠と一緒に図に残します。 次のチームが感謝します。 どの失敗を見たことがありますか？",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "flow", "items": [
        {"label": "Possible causes", "icon": "search", "with": 1},
        {"label": "Cause families", "icon": "stack", "with": 1},
        {"label": "The problem", "sub": "At the head", "icon": "warning", "tone": "bad", "with": 0}]},
    "p02": {"type": "versus", "items": [
        {"label": "Proof", "sub": "Not from the fishbone", "icon": "cross", "tone": "bad", "with": 2},
        {"label": "Possible causes", "sub": "What it shows", "icon": "search", "tone": "good", "with": 2}]},
    "p03": {"type": "icons", "items": [
        {"label": "Head", "sub": "The effect", "icon": "warning", "with": 0},
        {"label": "Major bones", "sub": "Cause families", "icon": "stack", "with": 1},
        {"label": "Minor bones", "sub": "Specific causes", "icon": "search", "with": 2}]},
    "p04": {"type": "versus", "items": [
        {"label": "“Quality is bad”", "sub": "Vague", "icon": "cross", "tone": "bad", "with": 0},
        {"label": "5 → 32 per 1,000", "sub": "Line 3, port-link, this week", "icon": "check", "tone": "good", "with": "example"}]},
    "p05": {"type": "icons", "items": [
        {"label": "People", "icon": "person", "with": 0},
        {"label": "Machine", "icon": "gear", "with": 1},
        {"label": "Method", "icon": "clipboard", "with": 2}]},
    "p06": {"type": "icons", "items": [
        {"label": "Material", "icon": "box", "with": 0},
        {"label": "Measurement", "icon": "scale", "tone": "bad", "with": 1},
        {"label": "Environment", "icon": "wave", "with": 2}]},
    "p07": {"type": "bars", "label": "", "note": "Port-link failures by test station", "with": "example", "items": [
        {"label": "T1", "value": 14, "tone": "bad", "with": "example"},
        {"label": "T2", "value": 3, "with": "example"},
        {"label": "T3", "value": 12, "tone": "bad", "with": "example"},
        {"label": "T4", "value": 3, "with": "example"}]},
    "p08": {"type": "steps", "items": [
        {"label": "Define, team", "with": 0}, {"label": "Draw, brainstorm", "with": 1},
        {"label": "Why? Merge, rank", "with": 2}, {"label": "Owners test", "with": 3}]},
    "p09": {"type": "icons", "items": [
        {"label": "Machine", "sub": "Press height drift", "icon": "gear", "with": 0},
        {"label": "Measurement", "sub": "Worn test cables", "icon": "scale", "with": 1},
        {"label": "Material", "sub": "New port lot", "icon": "box", "with": 2},
        {"label": "Method", "sub": "No engagement check", "icon": "clipboard", "with": 2},
        {"label": "People", "sub": "Temporary crew", "icon": "person", "with": 2},
        {"label": "Environment", "sub": "ESD records", "icon": "wave", "with": 2}],
        "then": {"type": "stat", "value": 23, "icon": "search", "label": "possible causes in 40 minutes",
                 "unit": "every one still a guess", "with": "example"}},
    "p10": {"type": "steps", "items": [
        {"label": "Cables worn", "with": "example"},
        {"label": "Never replaced", "with": "example"},
        {"label": "Not in the maintenance plan", "with": "example"}]},
    "p11": {"type": "ladder", "top": "STRONGEST", "bottom": "WEAKEST", "items": [
        {"label": "Replicate", "icon": "check", "with": 2},
        {"label": "Experiment", "icon": "test", "with": 2},
        {"label": "Trace and measure", "icon": "scale", "with": 1},
        {"label": "Observe", "icon": "search", "with": 0}]},
    "p12": {"type": "bars", "label": "", "note": "10 failed switches retested with new cables: 6 passed, 4 had shallow ports", "with": "example", "items": [
        {"label": "False fails", "value": 6, "with": "example"},
        {"label": "Real fails", "value": 4, "tone": "bad", "with": "example"}]},
    "p13": {"type": "flow", "items": [
        {"label": "Cable insertion counter", "icon": "count", "with": "example"},
        {"label": "Press height lock", "icon": "lock", "with": "example"},
        {"label": "SOP, PFMEA, control plan", "icon": "clipboard", "tone": "good", "with": 2}]},
    "p14": {"type": "compare", "before": {"label": "Before", "value": 32}, "after": {"label": "After", "value": 4},
            "unit": "port-link failures per 1,000 switches", "note": "Held for 30 production days", "with": 2},
    "p15": {"type": "icons", "items": [
        {"label": "Vague effect", "icon": "warning", "tone": "bad", "with": 0},
        {"label": "Missing functions", "icon": "person", "tone": "bad", "with": 1},
        {"label": "No validation", "icon": "cross", "tone": "bad", "with": 2},
        {"label": "Keep rejected causes", "icon": "clipboard", "tone": "good", "with": "example"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "Which is the best effect to put at the head of a fishbone?",
        "options": ["“Quality problems on the switch line”",
                    "“Port-link failures on Line 3 rose from 5 to 32 per 1,000 this week”",
                    "“The tester is bad”"],
        "correct": 1,
        "explanation": "A good head names one defect, the place, the period and the size, with a baseline. “The "
                       "tester is bad” is already a cause.",
        "q_script": "確認です。 フィッシュボーンの頭に置く結果として、 最も良いのはどれでしょう？ 少し考えてください。",
        "a_script": "二番目です。 一つの不良と、 場所・期間・大きさを示します。 最後のものは、 すでに原因です。",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "After brainstorming, the team votes “operator carelessness” as the top cause. What next?",
        "options": ["Retrain the operators: the team agreed",
                    "Ask what made the error possible, and test causes with evidence",
                    "Add a warning sign at the station"],
        "correct": 1,
        "explanation": "A vote isn't evidence, and carelessness isn't a controllable cause. Ask which process "
                       "condition made the error possible, then prove it.",
        "q_script": "もう一問、 今度は事例です。 出し合いの後、 チームは、 作業者の不注意を一番の原因に選びました。 次に何をすべきでしょう？ 考えてみてください。",
        "a_script": "何がミスを可能にしたかを問い、 各原因を証拠で検証します。 多数決は証明ではなく、 不注意は管理できる原因ではありません。",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
