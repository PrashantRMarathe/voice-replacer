"""gemba in Japanese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Japanese neural female voice (ja-JP-NanamiNeural).

  bash tools/build_hindi.sh gemba_ja --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "gb_ja"
NAME = "gemba_ja"
LANG = "ja"
VOICE = "ja-JP-NanamiNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Japanese script for the voice. Longest first.
SPOKEN = {
    "Genbutsu": "現物",
    "Genjitsu": "現実",
    "Hancho": "班長",
    "Gemba": "現場",
    "PPE": "PPE",
    "ESD": "ESD",
    "3G": "3G",
    "G": "G",
    "A": "A",
    "B": "B",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "ダッシュボードでは、 Bシフトが不注意だとされました。 音響テストの不合格が、 Aシフトの二倍だったのです。 計画は単純でした。 Bシフトの再教育です。 不良のイヤホンを、 "
    "誰も一つも見ていません。 よくある話ですね。 このレッスンでは、 現場と、 その裏にある3Gを学びます。 現場へ行き、 現物を見て、 現実を確かめる方法です。 "
    "ワイヤレスイヤホンラインの生産監督者、 マノジを追います。"
)
OUTRO_SCRIPT = (
    "では、 覚えておくことは三つです。 現場へ行き、 決める前に、 実際のサイクルを見ます。 実物を手に取り、 良品と比べます。 そして件数、 時間、 分母で、 現実を確かめます。 "
    "今週の行動です。 繰り返す問題を一つ選び、 三十分の3G訪問をしてください。 レッスン完了、 お疲れさまでした。 次は、 班長、 現場のリーダーシップを学びます。"
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "Go and See",
        "points": [("Gemba: the real place", "現場とは"),
                   ("Genbutsu: the real thing", "現物とは"),
                   ("Genjitsu: the real facts", "現実とは")],
        "example": "Manoj's rule: no decision on shift B until he'd held a failed earbud.",
        "example_cue": "マノジはルールを一つ決めました",
        "script": "リーンには、 シンプルな習慣があります。 決める前に、 行って見ることです。 三つの日本語で、 3Gと呼びます。 現場とは、 実際の場所、 仕事が起きる所です。 現物とは、 "
                  "不良部品のような実物です。 現実とは、 実際の事実です。 マノジはルールを一つ決めました。 不良イヤホンを手に取るまで、 Bシフトの件は決めないことです。 "
                  "なぜ大切なのでしょう？",
    },
    {
        "key": "p02", "num": 2, "title": "Why Reports Aren't Enough",
        "points": [("Dashboards show symptoms", "ダッシュボードが示すのは"),
                   ("Reports hide the context", "報告書は、 順序や回避策"),
                   ("Facts stop the blame", "そして事実は")],
        "example": "The dashboard showed shift B's failures. It didn't show why.",
        "example_cue": "マノジのダッシュボードは",
        "script": "報告書は、 話の一部しか伝えないからです。 ダッシュボードが示すのは、 原因ではなく症状です。 報告書は、 順序や回避策、 状況を隠します。 部品や治具、 作業台は、 "
                  "表にない証拠を示します。 そして事実は、 責任追及と、 誤った対策のムダを止めます。 マノジのダッシュボードは、 Bシフトの不良が多いと示しました。 理由は示せません。 では、 "
                  "どこから始めますか？",
    },
    {
        "key": "p03", "num": 3, "title": "3G in One View",
        "points": [("Where did it happen?", "現場は問います"),
                   ("What exactly was affected?", "現物は問います"),
                   ("What actually occurred?", "現実は問います")],
        "example": "Line 2 · audio test · left earbud · 22 of 1,100 on shift B",
        "example_cue": "マノジの場合",
        "script": "それぞれのGを、 質問と考えましょう。 現場は問います、 どこで起きたか？ ライン、 工程、 作業です。 現物は問います、 何が影響を受けたか？ 製品、 部品、 工具です。 "
                  "現実は問います、 実際に何が起きたか？ 時間、 件数、 測定値です。 マノジの場合、 第二ライン、 音響テスト、 左のイヤホンでした。 Bシフトで、 "
                  "千百個中二十二個の不良です。 では、 場所へ行きましょう。",
    },
    {
        "key": "p04", "num": 4, "title": "Gemba: The Real Place",
        "points": [("Have a clear question", "明確な質問と"),
                   ("Tell the area owner, wear the PPE", "エリアの責任者に行くと伝え"),
                   ("Watch several full cycles", "何サイクルか"),
                   ("Compare with the standard", "見たことを")],
        "example": "Manoj's question: what's different at audio test on shift B?",
        "example_cue": "マノジの質問は短いものでした",
        "script": "明確な質問と、 対象工程から始めます。 エリアの責任者に行くと伝え、 保護具とESDのルールを守ります。 何サイクルか、 邪魔せずに通して観察します。 見たことを、 "
                  "承認された標準作業と比べます。 そして中立的に質問し、 ずれは時間と場所とともに記録します。 マノジの質問は短いものでした。 Bシフトの音響テストで、 何が違うのか？ "
                  "現場では、 どう振る舞うべきでしょう？",
    },
    {
        "key": "p05", "num": 5, "title": "Gemba Manners",
        "points": [("抜き打ち検査でも", "抜き打ち検査でも"),
                   ("Listen before suggesting", "提案する前に"),
                   ("Never judge from one cycle", "一サイクルだけで判断しないこと")],
        "example": "Manoj stayed through a full shift B hour, and asked: “What makes this job hard?”",
        "example_cue": "マノジはBシフトに",
        "script": "現場訪問は、 抜き打ち検査でも、 犯人探しでもありません。 提案する前に、 聞きましょう。 重要な作業を邪魔しないこと。 一サイクルだけで判断しないこと。 "
                  "誤解のもとになります。 マノジはBシフトに、 丸一時間いました。 質問は一つです。 この仕事の、 何が大変ですか？ 答えに、 彼は驚きました。 では、 "
                  "手に取るべきものは何でしょう？",
    },
    {
        "key": "p06", "num": 6, "title": "Genbutsu: The Real Thing",
        "points": [("The failed unit, the part, the tool", "不良品、 部品、 治具、 工具のことです"),
                   ("Record model, lot, time, station", "機種、 ロット、 時間、 工程を記録します"),
                   ("Compare bad with good", "不良品と良品を")],
        "example": "Failed left earbuds: dull, grainy solder on the speaker wire. Good ones: bright and "
                   "smooth.",
        "example_cue": "マノジは、 不良の左イヤホンを良品と比べました",
        "script": "実物を手に取ります。 不良品、 部品、 治具、 工具のことです。 触る前に、 機種、 ロット、 時間、 工程を記録します。 証拠を変えずに調べます。 不良品と良品を、 "
                  "同じ光の下で並べて比べます。 マノジは、 不良の左イヤホンを良品と比べました。 不良のはんだ付けは、 くすんでざらついていました。 原因は何でしょう？",
    },
    {
        "key": "p07", "num": 7, "title": "Safety Comes First",
        "points": [("Never bypass an interlock", "インターロックを外したり"),
                   ("Lockout before opening equipment", "まずロックアウトし"),
                   ("ESD handling for electronics", "電子部品は")],
        "example": "Manoj asked the technician to cool and lock out the iron before checking it.",
        "example_cue": "マノジは技術者に",
        "script": "好奇心より大事なルールがあります。 見るためだけに、 インターロックを外したり、 通電中の設備を開けたりしないこと。 まずロックアウトし、 資格のある人に任せます。 "
                  "電子部品は、 ESD対策をして扱います。 調査中に、 新たな不良を作らないためです。 マノジは技術者に、 はんだ台を冷まし、 ロックアウトしてもらいました。 安全な証拠が、 "
                  "良い証拠です。 では、 事実はどうでしょう？",
    },
    {
        "key": "p08", "num": 8, "title": "Genjitsu: The Real Facts",
        "points": [("Facts, not opinions", "意見を事実に置き換えます"),
                   ("分母のある件数と", "分母のある件数と"),
                   ("A signal isn't proof", "調べるべきサインです")],
        "example": "Shift B: 22 of 1,100 (2.0%). Shift A: 9 of 1,050 (0.9%).",
        "example_cue": "Bシフトは",
        "script": "意見を事実に置き換えます。 テストが遅い、 は意見です。 テスト時間の中央値が、 四十六秒から六十一秒に増えた、 は事実です。 分母のある件数と、 信頼できる時刻を使います。 "
                  "Bシフトは、 千百個中二十二個の不良。 Aシフトは、 約千個中九個。 この差は、 調べるべきサインです。 でも、 Bシフトが原因だという証拠でしょうか？",
    },
    {
        "key": "p09", "num": 9, "title": "One Connected Investigation",
        "points": [("Define and contain first", "問題を数字で定義し"),
                   ("Place, thing, facts, together", "そして場所へ行き"),
                   ("Test causes before fixing", "考えられる原因を試します")],
        "example": "Manoj held suspect earbuds from shift B before anything else.",
        "example_cue": "マノジはまず",
        "script": "いいえ。 3Gは、 三つのチェック欄ではなく、 一つのつながった調査として使います。 問題を数字で定義し、 まずお客様を守ります。 そして場所へ行き、 物を調べ、 "
                  "事実を集めます。 一緒にです。 恒久的に変える前に、 考えられる原因を試します。 マノジはまず、 Bシフトの疑わしい品を止めました。 そして工程に戻りました。 場所は、 "
                  "何を示したでしょう？",
    },
    {
        "key": "p10", "num": 10, "title": "What the Place Showed",
        "points": [("Same people, same method", "同じ方法に一歩ずつ従っていました"),
                   ("A different soldering tip", "はんだごての先をよく見ました"),
                   ("Changed on Monday night", "月曜の夜に交換されていました")],
        "example": "Shift B's iron had a smaller tip from the spares crib. Not the standard one.",
        "example_cue": "予備品置き場から来た",
        "script": "最初は、 何もおかしく見えませんでした。 Bシフトは、 Aシフトと、 同じ方法に一歩ずつ従っていました。 そこでマノジは、 はんだごての先をよく見ました。 "
                  "Aシフトの工程のものより、 小さかったのです。 月曜の夜に交換されていました。 予備品置き場から来た、 標準外の品でした。 小さいと、 接合が弱くなるのか？ どう確かめますか？",
    },
    {
        "key": "p11", "num": 11, "title": "What the Facts Showed",
        "points": [("Failures by station and time", "マノジは全ての不良を"),
                   ("Started right after the tip change", "こて先交換後のシフトから"),
                   ("A controlled trial confirmed it", "技術部門が承認した管理試験で")],
        "example": "Trial: standard tip 1 failure in 300. Smaller tip: 7 in 300.",
        "example_cue": "標準のこて先では",
        "script": "マノジは全ての不良を、 工程、 時間、 ロット別に整理しました。 不良は、 こて先交換後のシフトから、 その工程だけでした。 次に、 技術部門が承認した管理試験で、 "
                  "両方のこて先を試しました。 標準のこて先では、 三百個中一個の不良。 小さいこて先では、 七個でした。 小さいこて先では、 熱が足りなかったのです。 Bシフトは、 "
                  "不注意だったのでしょうか？",
    },
    {
        "key": "p12", "num": 12, "title": "3G Feeds Root Cause",
        "points": [("Every why backed by evidence", "どのなぜも"),
                   ("Never end at “operator error”", "作業者のミスや"),
                   ("Ask what made the error possible", "どんな工程の条件が")],
        "example": "Root cause: the spares crib stocked the wrong tip, and the standard didn't name it.",
        "example_cue": "マノジの最後のなぜは",
        "script": "いいえ。 3Gは、 根本原因の手法に、 本物の証拠を与えます。 なぜなぜでは、 どのなぜも、 見たか測った事実で裏付けます。 作業者のミスや、 再教育で終えないこと。 "
                  "どんな工程の条件が、 ミスを可能にしたかを問います。 マノジの最後のなぜは、 明確でした。 置き場に違うこて先があり、 標準に種類の指定がなかったのです。 では、 "
                  "彼は何を変えたのでしょう？",
    },
    {
        "key": "p13", "num": 13, "title": "Fix and Verify",
        "points": [("Correct tip, named on the standard", "標準にこて先の種類を明記し"),
                   ("Tip check at every shift start", "こて先の確認を"),
                   ("Verified over five shifts", "五シフト通して結果を確かめました")],
        "example": "Shift B: 20 per 1,000 down to 8 per 1,000, level with shift A.",
        "example_cue": "Bシフトの不良は",
        "script": "対策は単純でした。 標準にこて先の種類を明記し、 置き場には正しい品だけを置きました。 こて先の確認を、 始業点検に加えました。 そして一時間でなく、 "
                  "五シフト通して結果を確かめました。 Bシフトの不良は、 千個中二十から八に下がり、 Aシフトと並びました。 Bシフトの再教育は、 不要でした。 これを、 毎日の習慣にするには？",
    },
    {
        "key": "p14", "num": 14, "title": "The 30-Minute Gemba Walk",
        "points": [("Purpose and safety first", "まず安全、 ギャップ、 目的を確認します"),
                   ("Observe, then check the thing and data", "工程を観察します"),
                   ("Agree containment and an owner", "封じ込めを決め")],
        "example": "Manoj's question at every stop: “What's the standard, and what's actually happening?”",
        "example_cue": "マノジの好きな質問は単純です",
        "script": "標準作業にしましょう。 三十分の巡回で、 まず安全、 ギャップ、 目的を確認します。 次に、 作業の場で十分間、 工程を観察します。 対象品を調べ、 主なデータを確かめます。 "
                  "チームに原因を聞き、 封じ込めを決め、 担当者と期日を決めます。 マノジの好きな質問は単純です。 標準は何か、 実際には何が起きているか？ あなたなら、 何を聞きますか？",
    },
    {
        "key": "p15", "num": 15, "title": "Mistakes to Avoid",
        "points": [("Managing from the dashboard", "ダッシュボードだけで管理する"),
                   ("Treating one sample as the truth", "一つのサンプルを真実とみなす"),
                   ("Closing after training", "教育しただけで")],
        "example": "Manoj now spends his first 30 minutes of every shift at the gemba.",
        "example_cue": "マノジは今",
        "script": "よくある間違いに注意しましょう。 ダッシュボードだけで管理する。 部品を持たず、 聞き取りに頼る。 一つのサンプルを真実とみなす。 調査中に設定を変え、 証拠を壊す。 "
                  "教育しただけで、 止まったか確かめずに問題を閉じる。 マノジは今、 毎シフト最初の三十分を、 現場で過ごします。 あなたにもできますか？",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Gemba", "sub": "Real place", "icon": "walk", "with": 0},
        {"label": "Genbutsu", "sub": "Real thing", "icon": "wave", "with": 1},
        {"label": "Genjitsu", "sub": "Real facts", "icon": "search", "with": 2}]},
    "p02": {"type": "versus", "items": [
        {"label": "Dashboard", "sub": "Shows symptoms", "icon": "chartUp", "with": 0},
        {"label": "The real place", "sub": "Shows causes", "icon": "walk", "tone": "good", "with": 2}]},
    "p03": {"type": "flow", "items": [
        {"label": "Where?", "sub": "Line 2, audio test", "icon": "pin", "with": 0},
        {"label": "What?", "sub": "Left earbud", "icon": "wave", "with": 1},
        {"label": "What occurred?", "sub": "22 of 1,100", "icon": "count", "with": 2}]},
    "p04": {"type": "steps", "items": [
        {"label": "Clear question", "with": 0}, {"label": "Owner, PPE, ESD", "with": 1},
        {"label": "Watch full cycles", "with": 2}, {"label": "Compare with standard", "with": 3}]},
    "p05": {"type": "versus", "items": [
        {"label": "Surprise inspection", "sub": "Hunting for blame", "icon": "cross", "tone": "bad", "with": 0},
        {"label": "Respectful visit", "sub": "“What makes this hard?”", "icon": "person", "tone": "good", "with": "example"}]},
    "p06": {"type": "versus", "items": [
        {"label": "Failed earbud", "sub": "Dull, grainy joint", "icon": "cross", "tone": "bad", "with": "example"},
        {"label": "Good earbud", "sub": "Bright, smooth joint", "icon": "check", "tone": "good", "with": "example"}]},
    "p07": {"type": "icons", "items": [
        {"label": "No bypassed interlocks", "icon": "lock", "with": 0},
        {"label": "Lockout first", "icon": "key", "with": 1},
        {"label": "ESD protection", "icon": "shield", "tone": "good", "with": 2}]},
    "p08": {"type": "bars", "label": "", "note": "Failures per 1,000 earbuds: a signal, not proof", "with": "example", "items": [
        {"label": "Shift A", "value": 9, "with": "example"},
        {"label": "Shift B", "value": 20, "tone": "bad", "with": "example"}]},
    "p09": {"type": "steps", "items": [
        {"label": "Define and contain", "with": 0},
        {"label": "Place", "with": 1}, {"label": "Thing", "with": 1}, {"label": "Facts", "with": 1},
        {"label": "Test causes", "with": 2}]},
    "p10": {"type": "versus", "items": [
        {"label": "Shift B tip", "sub": "Smaller, from the spares crib", "icon": "wrench", "tone": "bad", "with": 1},
        {"label": "Standard tip", "sub": "Shift A", "icon": "check", "tone": "good", "with": 1}]},
    "p11": {"type": "bars", "label": "", "note": "Controlled trial: failures in 300 earbuds", "with": "example", "items": [
        {"label": "Standard tip", "value": 1, "tone": "good", "with": "example"},
        {"label": "Smaller tip", "value": 7, "tone": "bad", "with": "example"}]},
    "p12": {"type": "steps", "items": [
        {"label": "Weak solder joints", "with": 0},
        {"label": "Smaller tip, too little heat", "with": 0},
        {"label": "Wrong tip in the spares crib", "with": "example"},
        {"label": "Tip type not on the standard", "with": "example"}]},
    "p13": {"type": "compare", "before": {"label": "Before", "value": 20}, "after": {"label": "After", "value": 8},
            "unit": "failures per 1,000 earbuds, shift B", "note": "Level with shift A, verified over 5 shifts", "with": "example"},
    "p14": {"type": "timeline", "items": [
        {"label": "Safety, gap, purpose", "sub": "0–5", "icon": "shield", "with": 0, "span": 5},
        {"label": "Observe", "sub": "5–15", "icon": "walk", "with": 1, "span": 10},
        {"label": "Thing and data", "sub": "15–22", "icon": "search", "with": 1, "span": 7},
        {"label": "Causes, owner", "sub": "22–30", "icon": "person", "tone": "good", "with": 2, "span": 8}]},
    "p15": {"type": "icons", "items": [
        {"label": "Dashboard only", "icon": "chartUp", "tone": "bad", "with": 0},
        {"label": "One sample", "icon": "count", "tone": "bad", "with": 1},
        {"label": "Closed after training", "icon": "clipboard", "tone": "bad", "with": 2}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "Which statement is a real fact (Genjitsu)?",
        "options": ["“Shift B is always careless.”",
                    "“The supplier caused it.”",
                    "“18 of 24 failures came from lot B.”"],
        "correct": 2,
        "explanation": "A fact has counts, a denominator and a scope you can check. The others are opinions, and "
                       "the supplier claim is still unproven.",
        "q_script": "確認です。 本当の事実は、 どれでしょう？ 少し考えてください。",
        "a_script": "最後のものです。 件数、 分母、 確かめられる範囲があります。 他の二つは、 ただの意見です。",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "The dashboard shows one shift with twice the defects. The manager wants to retrain that "
                    "shift. What first?",
        "options": ["Retrain them today: the data is clear",
                    "Go to the station, hold the failed units, and check the facts",
                    "Swap the two shifts' operators"],
        "correct": 1,
        "explanation": "A difference between shifts is a signal, not proof. Go and see: the real place, the real "
                       "thing and the real facts, before you decide on any fix.",
        "q_script": "もう一問、 今度は場面です。 ダッシュボードで、 あるシフトの不良が二倍です。 上司は、 そのシフトの再教育を望んでいます。 まず何をすべきでしょう？ 考えてみてください。",
        "a_script": "行って見ることです。 工程へ行き、 不良品を手に取り、 事実を確かめます。 シフト間の差は、 サインで、 証拠ではありません。",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
