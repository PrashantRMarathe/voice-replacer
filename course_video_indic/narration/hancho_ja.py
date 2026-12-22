"""hancho in Japanese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Japanese neural female voice (ja-JP-NanamiNeural).

  bash tools/build_hindi.sh hancho_ja --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "hc_ja"
NAME = "hancho_ja"
LANG = "ja"
VOICE = "ja-JP-NanamiNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Japanese script for the voice. Longest first.
SPOKEN = {
    "Ishikawa": "石川",
    "Hancho": "班長",
    "Gemba": "現場",
    "TAKT": "タクト",
    "SOP": "SOP",
    "LED": "LED",
    "TV": "テレビ",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "先月、 ラインは一時間にテレビ二十台足りないまま、 丸一シフト動きました。 翌朝の報告まで、 誰も気づきませんでした。 その時には、 もう手遅れです。 よくある話ですね。 "
    "このレッスンでは、 班長を学びます。 現場で直接行うリーダーシップです。 チームリーダーが最初の一時間で差に気づき、 シフト中に直す様子を見ます。 "
    "LEDテレビラインの新しい班長、 スニタを追います。"
)
OUTRO_SCRIPT = (
    "では、 覚えておきたいことを三つ。 現場から率い、 標準と実際を比べること。 毎時、 すべての差を見える化し、 そのシフト中に対応すること。 そして人を育て、 "
    "ラインがあなたに頼らないようにすること。 今週のアクションです。 一シフト分の、 自分のリーダー標準作業を書いてください。 このレッスン、 お疲れさまでした。 次は、 "
    "石川ダイアグラムを学びます。"
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What a Hancho Is",
        "points": [("Japanese for team leader", "日本語でチームリーダーのことです"),
                   ("A leadership system, not a tool", "記入するツールではありません"),
                   ("Leads where the value is made", "価値が生まれる場所で直接率いる")],
        "example": "Sunita: twelve operators, one LED TV line, every shift's results.",
        "example_cue": "LEDテレビラインで十二人を率います",
        "script": "班長とは、 日本語でチームリーダーのことです。 記入するツールではありません。 リーダーシップの仕組みです。 価値が生まれる場所で直接率いる、 一人の人が中心です。 "
                  "作業者に近く、 工程に近く、 問題に近い。 スニタは、 LEDテレビラインで十二人を率います。 毎シフトの結果に責任を持ちます。 では、 班長はどう考えるのでしょう？",
    },
    {
        "key": "p02", "num": 2, "title": "The Hancho Mindset",
        "points": [("What's the standard? What's actual?", "標準は何か？"),
                   ("Where's the gap, and why?", "差はどこで"),
                   ("Act now, then stop it repeating", "今すぐ何をし")],
        "example": "Sunita keeps these questions on a card in her pocket.",
        "example_cue": "スニタはこの質問を",
        "script": "班長は、 いつも同じ質問をします。 標準は何か？ 実際は何が起きているか？ 差はどこで、 原因は何か？ 今すぐ何をし、 二度と起きないよう何を変えるか？ どの質問にも、 "
                  "責める言葉はありません。 標準、 実際、 差、 行動だけです。 スニタはこの質問を、 小さなカードにしてポケットに入れています。 なぜラインにこの役割が必要なのでしょう？",
    },
    {
        "key": "p03", "num": 3, "title": "Why Lines Need a Hancho",
        "points": [("Small gaps grow when leaders are far away", "リーダーが工程から遠いと"),
                   ("Faster response, clear ownership", "班長がいれば"),
                   ("Daily kaizen, not just projects", "改善も特別なプロジェクトだけでなく")],
        "example": "Last month: a 20-TV-an-hour gap, found the next morning.",
        "example_cue": "翌朝に見つかった先月の差を覚えていますか？",
        "script": "リーダーが工程から遠いと、 小さな差が大きくなります。 治具のゆるみが停止になります。 少しの不良が客先クレームになります。 班長がいれば、 対応が速く、 "
                  "どのシフトも責任がはっきりします。 誰かが確認するので、 標準が守られます。 改善も特別なプロジェクトだけでなく、 毎日起こります。 翌朝に見つかった先月の差を覚えていますか？ "
                  "班長は何に責任を持つのでしょう？",
    },
    {
        "key": "p04", "num": 4, "title": "What a Hancho Owns",
        "points": [("Safety and quality", "まず安全"),
                   ("Delivery and cost", "納期は"),
                   ("People and the process", "そして人と工程です")],
        "example": "Sunita's rule: solve it, call support, or escalate. Know which.",
        "example_cue": "スニタはもう一つ学びました",
        "script": "班長は六つの分野に責任を持ちます。 まず安全、 次に品質です。 標準を守り、 不良を封じ込めます。 納期は、 計画と実績を毎時追うことです。 コストは、 スクラップ、 手直し、 "
                  "停止を減らすことです。 そして人と工程です。 教育、 標準作業、 ラインの準備を通して行います。 スニタはもう一つ学びました。 自分で解決するか、 支援を呼ぶか、 "
                  "上に上げるか、 見極めることです。 一日はどう始まるでしょう？",
    },
    {
        "key": "p05", "num": 5, "title": "Before the Shift Starts",
        "points": [("Pre-shift readiness check", "まず準備です"),
                   ("A short team briefing", "次に短い朝礼です"),
                   ("Start-up and first-piece checks", "次に立ち上げ点検です")],
        "example": "Today's briefing: a model change to the 43-inch TV at 10 o'clock.",
        "example_cue": "今日の朝礼の大事な点は一つ",
        "script": "スニタの一日は、 ラインより先に始まります。 まず準備です。 人、 材料、 設備、 工具、 書類はそろっていますか？ 次に短い朝礼です。 目標、 品質の注意、 安全のポイント、 "
                  "前のシフトの学び。 次に立ち上げ点検です。 初品も含みます。 今日の朝礼の大事な点は一つ。 十時に、 四十三インチのテレビへ機種切り替えです。 ラインが動き出すと、 "
                  "何が起こるでしょう？",
    },
    {
        "key": "p06", "num": 6, "title": "During and After the Shift",
        "points": [("Hourly plan vs actual", "毎時"),
                   ("React to every abnormality", "異常にはすべて対応し"),
                   ("Coach at the process", "作業者の指導は"),
                   ("A factual handover", "最後に")],
        "example": "Handover note: open issues, WIP, quality status, actions and owners.",
        "example_cue": "引き継ぎには",
        "script": "毎時、 計画と実績を比べます。 出来高、 直行率、 停止、 仕掛品です。 異常にはすべて対応し、 記録します。 作業者の指導は、 会議室ではなく工程で行います。 最後に、 "
                  "記憶ではなく事実で次のシフトに引き継ぎます。 引き継ぎには、 未解決の問題、 品質状況、 対策と担当者が入ります。 一番長くいる場所はどこでしょう？",
    },
    {
        "key": "p07", "num": 7, "title": "Leading at the Gemba",
        "points": [("Watch the real process and product", "本当の工程と"),
                   ("Talk with the operator", "作業をする作業者と話します"),
                   ("Ask questions, don't just give answers", "考える力を育てる質問をします")],
        "example": "“What should be happening? What's actually happening? What changed?”",
        "example_cue": "好きな質問は三つ",
        "script": "机ではなく、 現場です。 本当の工程と、 本当の製品を見ます。 作業をする作業者と話します。 実際のやり方を標準と比べます。 答えを全部渡すのではなく、 "
                  "考える力を育てる質問をします。 好きな質問は三つ、 簡単です。 本来どうあるべきか？ 実際は何が起きているか？ 何が変わったか？ あなたなら、 どれを先に聞きますか？",
    },
    {
        "key": "p08", "num": 8, "title": "Leader Standard Work",
        "points": [("Checks by frequency", "確認項目を頻度ごとに並べます"),
                   ("Sequence, cycle time, quality points", "工具と治具が正しいかも確認します"),
                   ("Latest SOP at every station", "そして最新のSOPが全工程にあり")],
        "example": "Sunita's list: start of shift, every hour, every model change, end of shift.",
        "example_cue": "リストは",
        "script": "班長にも標準作業が必要です。 リーダー標準作業は、 確認項目を頻度ごとに並べます。 作業順序、 サイクルタイムとタクト、 品質ポイントを確認します。 "
                  "工具と治具が正しいかも確認します。 そして最新のSOPが全工程にあり、 理解されていること。 リストは、 シフト開始、 毎時、 機種切り替えごと、 終わりに行います。 "
                  "あなたのリストには何が入りますか？",
    },
    {
        "key": "p09", "num": 9, "title": "Visual Management",
        "points": [("Plan vs actual, every hour", "毎時の計画と実績"),
                   ("Quality, downtime, open actions", "直行率"),
                   ("See, react, record, follow up", "赤い数字には")],
        "example": "10 to 11 a.m.: plan 120 TVs, actual 98. Red.",
        "example_cue": "十一時",
        "script": "ラインを一目でわかるようにします。 毎時の計画と実績。 直行率、 主な不良、 停止の理由、 担当者つきの未解決対策。 でもボードは飾りではありません。 赤い数字には、 "
                  "必ず対応が必要です。 見て、 対応し、 記録し、 フォローします。 十一時、 スニタのボードが赤になりました。 計画はテレビ百二十台。 実績は九十八台。 "
                  "まず何をすべきでしょう？",
    },
    {
        "key": "p10", "num": 10, "title": "Abnormality Response",
        "points": [("Detect, contain, call", "差を見つけ"),
                   ("Correct and confirm", "工程を直し"),
                   ("Prevent and share", "そして再発を防ぎ")],
        "example": "Level 1: team fixes it. Level 2: call support. Level 3: escalate to management.",
        "example_cue": "レベルは三つです",
        "script": "はっきりした対応の流れに従います。 差を見つけ、 封じ込めてお客様を守り、 適切な支援を呼びます。 工程を直し、 出来高が良くなったか確認します。 そして再発を防ぎ、 "
                  "学びを共有します。 レベルは三つです。 レベル一は、 チームで直します。 レベル二は、 品質、 技術、 保全を呼びます。 レベル三は、 安全か客先のリスクです。 "
                  "すぐ上に上げます。 スニタはどのレベルでしょう？",
    },
    {
        "key": "p11", "num": 11, "title": "Sunita's Red Hour",
        "points": [("Output: 98 against 120 an hour", "出来高は計画の百二十台に対し"),
                   ("First pass yield: 98.5% to 95.8%", "直行率は"),
                   ("Work piling up before test", "そして検査工程の前に")],
        "example": "It started right after the 10 o'clock model change.",
        "example_cue": "すべて十時の機種切り替えの直後からです",
        "script": "彼女が見たのはこうです。 出来高は計画の百二十台に対し、 一時間にテレビ九十八台に落ちていました。 直行率は、 ほぼ三ポイント下がっていました。 そして検査工程の前に、 "
                  "仕掛品がたまっていました。 三つの数字が、 すべて悪い方へ。 すべて十時の機種切り替えの直後からです。 あなたなら、 まず検査工程へ行きますか？",
    },
    {
        "key": "p12", "num": 12, "title": "Contain, Then Go and See",
        "points": [("Hold the suspect TVs", "十時以降の疑わしいテレビを全部止めました"),
                   ("Find the bottleneck station", "検査前のボトルネックを見つけました"),
                   ("Compare method with standard", "やり方を標準と比べました")],
        "example": "Station 6: on the new model, the panel cable took a new path, and operators bent it by "
                   "hand.",
        "example_cue": "六番工程では",
        "script": "まだです。 まず、 十時以降の疑わしいテレビを全部止めました。 お客様は守られました。 次にラインを歩き、 検査前のボトルネックを見つけました。 各工程で、 "
                  "やり方を標準と比べました。 六番工程では、 新機種のパネルケーブルは通し方が違いました。 治具は古い通し方のままです。 作業者が手で曲げ、 はまらないものもありました。 "
                  "これはレベル一でしょうか？",
    },
    {
        "key": "p13", "num": 13, "title": "Call, Correct, Confirm",
        "points": [("Level 2: call engineering", "技術を呼びました"),
                   ("Correct the fixture, update the SOP", "技術は新機種用にケーブルガイドを調整し"),
                   ("Confirm over several cycles", "数サイクルで確認しました")],
        "example": "By 1 p.m.: 120 TVs an hour, first pass yield 98.6%.",
        "example_cue": "一時には",
        "script": "レベル二でした。 事実、 写真、 不良品を持って、 技術を呼びました。 技術は新機種用にケーブルガイドを調整し、 SOPも更新されました。 スニタは良品のテレビ一台でなく、 "
                  "数サイクルで確認しました。 一時には、 ラインは一時間百二十台に戻りました。 直行率は九十八点六です。 全シフトに伝わるようにしたのは誰でしょう？",
    },
    {
        "key": "p14", "num": 14, "title": "Building People",
        "points": [("Explain, show, practice, verify", "説明し"),
                   ("Certify critical skills", "重要な技能を認定します"),
                   ("Cross-train for cover", "多能工化で")],
        "example": "Sunita trained two operators on the new cable routing before the night shift.",
        "example_cue": "スニタは夜勤の前に",
        "script": "班長は、 頼られるのではなく、 力を育てます。 簡単な教育のリズムを使います。 説明し、 見せ、 練習させ、 確認します。 一人で作業する前に、 重要な技能を認定します。 "
                  "多能工化で、 一人の欠勤でもラインを止めません。 仕事だけでなく、 問題解決も指導します。 スニタは夜勤の前に、 二人に新しいケーブルの通し方を教えました。 "
                  "あなたがいなくても、 ラインは回りますか？",
    },
    {
        "key": "p15", "num": 15, "title": "Measure It, Then Start",
        "points": [("KPIs hourly, daily, weekly", "出来高と停止は毎時"),
                   ("Audit to coach, not to blame", "監査は人を責めるためでなく"),
                   ("A 30-day plan", "三十日の計画です")],
        "example": "Week 1 roles · week 2 hourly board · week 3 skills · week 4 audit and review.",
        "example_cue": "三十日の計画です",
        "script": "結果と規律の両方を測ります。 出来高と停止は毎時、 品質は毎日、 技能と改善は毎週見ます。 規律のない緑の数字は続きません。 監査は人を責めるためでなく、 指導のためです。 "
                  "三十日の計画です。 一週目、 役割とリーダー標準作業を決めます。 二週目、 毎時ボードを始めます。 三週目、 技能と指導。 四週目、 監査と振り返り。 どの週から始めますか？",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Team leader", "sub": "班長", "icon": "person", "with": 0},
        {"label": "A system", "icon": "gear", "with": 1},
        {"label": "At the gemba", "icon": "walk", "tone": "good", "with": 2}]},
    "p02": {"type": "steps", "items": [
        {"label": "Standard?", "with": 0}, {"label": "Actual?", "with": 0},
        {"label": "Gap and cause?", "with": 1}, {"label": "Act and prevent", "with": 2}]},
    "p03": {"type": "versus", "items": [
        {"label": "Leader far away", "sub": "Gap found next morning", "icon": "clock", "tone": "bad", "with": 0},
        {"label": "Hancho on the line", "sub": "Gap found this hour", "icon": "person", "tone": "good", "with": 1}]},
    "p04": {"type": "icons", "items": [
        {"label": "Safety", "icon": "shield", "with": 0},
        {"label": "Quality", "icon": "check", "with": 0},
        {"label": "Delivery", "icon": "calendar", "with": 1},
        {"label": "Cost", "icon": "scale", "with": 1},
        {"label": "People", "icon": "person", "with": 2},
        {"label": "Process", "icon": "clipboard", "with": 2}]},
    "p05": {"type": "flow", "items": [
        {"label": "Readiness", "sub": "People, material, tools", "icon": "clipboard", "with": 0},
        {"label": "Briefing", "sub": "Target, alerts, learning", "icon": "person", "with": 1},
        {"label": "Start-up checks", "sub": "First piece", "icon": "check", "tone": "good", "with": 2}]},
    "p06": {"type": "timeline", "items": [
        {"label": "Plan vs actual", "sub": "Hourly", "icon": "clock", "with": 0},
        {"label": "React, coach", "sub": "All shift", "icon": "hand", "with": 1},
        {"label": "Handover", "sub": "End of shift", "icon": "clipboard", "tone": "good", "with": 3}]},
    "p07": {"type": "icons", "items": [
        {"label": "Watch", "icon": "search", "with": 0},
        {"label": "Talk", "icon": "person", "with": 1},
        {"label": "Ask, don't tell", "icon": "key", "tone": "good", "with": 2}]},
    "p08": {"type": "doc", "items": [
        {"label": "Start of shift: readiness", "icon": "calendar", "with": "example"},
        {"label": "Hourly: plan vs actual", "icon": "clock", "with": "example"},
        {"label": "Model change: first piece", "icon": "check", "with": "example"},
        {"label": "End of shift: handover", "icon": "clipboard", "with": "example"}]},
    "p09": {"type": "bars", "label": "", "note": "10–11 a.m.: plan vs actual", "with": "example", "items": [
        {"label": "Plan", "value": 120, "tone": "good", "with": "example"},
        {"label": "Actual", "value": 98, "tone": "bad", "with": "example"}]},
    "p10": {"type": "ladder", "top": "LEVEL 3", "bottom": "LEVEL 1", "items": [
        {"label": "Safety or customer risk: escalate now", "icon": "warning", "tone": "bad", "with": "example"},
        {"label": "Call support functions", "icon": "person", "with": "example"},
        {"label": "Team restores the standard", "icon": "hand", "tone": "good", "with": "example"}]},
    "p11": {"type": "icons", "items": [
        {"label": "98 vs 120 an hour", "icon": "chartDown", "tone": "bad", "with": 0},
        {"label": "FPY 98.5% → 95.8%", "icon": "test", "tone": "bad", "with": 1},
        {"label": "WIP before test", "icon": "stack", "tone": "bad", "with": 2}]},
    "p12": {"type": "flow", "items": [
        {"label": "Hold suspect TVs", "icon": "lock", "with": 0},
        {"label": "Find the bottleneck", "icon": "search", "with": 1},
        {"label": "Station 6: cable path changed", "icon": "wrench", "tone": "bad", "with": "example"}]},
    "p13": {"type": "compare", "before": {"label": "11 a.m.", "value": 98}, "after": {"label": "1 p.m.", "value": 120},
            "unit": "TVs an hour", "note": "First pass yield back to 98.6%", "with": "example"},
    "p14": {"type": "steps", "items": [
        {"label": "Explain", "with": 0}, {"label": "Demonstrate", "with": 0},
        {"label": "Practice", "with": 0}, {"label": "Verify", "with": 1}]},
    "p15": {"type": "timeline", "items": [
        {"label": "Roles, leader standard work", "sub": "Week 1", "icon": "clipboard", "with": 2},
        {"label": "Hourly board", "sub": "Week 2", "icon": "chartUp", "with": 2},
        {"label": "Skills, coaching", "sub": "Week 3", "icon": "person", "with": 2},
        {"label": "Audit, review", "sub": "Week 4", "icon": "check", "tone": "good", "with": 2}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "A Hancho's job is mainly to…",
        "options": ["Fill in the shift report at the end of the day",
                    "Lead at the gemba: keep the standard, react to gaps, develop people",
                    "Do the hardest station personally, every shift"],
        "correct": 1,
        "explanation": "A Hancho leads where the value is made: protecting the standard, responding to "
                       "abnormalities fast and building the team's capability. Reports and covering stations "
                       "aren't the core of the role.",
        "q_script": "確認です。 班長の主な仕事は何でしょう？ 少し考えてください。",
        "a_script": "二番目です。 現場で率いること。 標準を守り、 差に対応し、 人を育てます。",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "The hourly board turns red and suspect units may have a safety risk. Which response "
                    "level?",
        "options": ["Level 1: the team fixes it quietly",
                    "Level 2: call maintenance when they're free",
                    "Level 3: contain and escalate to management immediately"],
        "correct": 2,
        "explanation": "Safety or customer risk is level 3: contain the units and escalate immediately. Don't "
                       "wait to see if the team can handle it.",
        "q_script": "もう一問、 今度は場面です。 毎時ボードが赤になり、 疑わしい品に安全リスクがあるかもしれません。 対応レベルはどれでしょう？ 考えてみてください。",
        "a_script": "レベル三です。 品を封じ込め、 すぐ経営層に上げます。 安全リスクは待ちません。",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
