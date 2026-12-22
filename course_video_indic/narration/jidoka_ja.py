"""jidoka in Japanese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Japanese neural female voice (ja-JP-NanamiNeural).

  bash tools/build_hindi.sh jidoka_ja --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "jd_ja"
NAME = "jidoka_ja"
LANG = "ja"
VOICE = "ja-JP-NanamiNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Japanese script for the voice. Longest first.
SPOKEN = {
    "Sakichi Toyoda": "豊田佐吉",
    "Poka Yoke": "ポカヨケ",
    "Jidoka": "自働化",
    "Kaizen": "改善",
    "Andon": "アンドン",
    "PFMEA": "PFMEA",
    "SOP": "SOP",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "ディスペンサーは、 一晩中正常に動きました。 ただノズルが半分詰まっていました。 朝までに、 患者モニター百四十台の、 シールが薄くなっていました。 よくある話ですね。 "
    "このレッスンでは自働化を学びます。 人の知恵をつけた自動化です。 工程が問題を見つけ、 自ら止まり、 助けを呼ぶ方法を学びます。 不良がたまる前にです。 患者モニターラインの、 "
    "工程技術者アンジャリを追います。"
)
OUTRO_SCRIPT = (
    "では覚えることは三つです。 まず正常を定義し、 工程が異常を見分けられるように。 発生源で検知・停止・封じ込めをし、 不良を流さないこと。 そして停止を学びとし、 "
    "根本原因を直して、 再発させないこと。 今週の行動です。 自動の工程を一つ選び、 何で止めるべきか書き出してください。 レッスン完了、 お疲れさまでした。 次は改善を学びます。"
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Jidoka Is",
        "points": [("Detect an abnormality", "工程が自ら、 異常を検知することです"),
                   ("Stop or contain", "作業を止めるか封じ込め"),
                   ("Correct, then prevent", "次に人が直し")],
        "example": "Anjali's dispenser seals the front bezel of every patient monitor.",
        "example_cue": "アンジャリの課題は",
        "script": "自働化は、 人の知恵をつけた自動化と呼ばれます。 工程が自ら、 異常を検知することです。 作業を止めるか封じ込め、 不良を先に流しません。 次に人が直し、 再発を防ぎます。 "
                  "アンジャリの課題は、 接着剤ディスペンサーでした。 全モニターの、 前面ベゼルを封止します。 自働化を加えると、 何が変わるでしょう？",
    },
    {
        "key": "p02", "num": 2, "title": "Without and With Jidoka",
        "points": [("Defects travel vs caught at source", "自働化がないと"),
                   ("Hesitation vs clear stop rules", "人は止めるのをためらいます"),
                   ("Inspection vs built-in quality", "品質は最終検査頼みです")],
        "example": "Without it: 140 thin seals, found at leak test the next morning.",
        "example_cue": "それがなく",
        "script": "自働化がないと、 不良は気づかれずに、 多くの工程を流れます。 止めていいと誰も言わないので、 人は止めるのをためらいます。 選別が日常になり、 品質は最終検査頼みです。 "
                  "自働化があれば、 発生源の近くで捕まえます。 停止ルールは明確で、 品質は工程で作り込まれます。 それがなく、 アンジャリは翌朝、 薄いシールを百四十台見つけました。 "
                  "この考えは、 どこから始まったのでしょう？",
    },
    {
        "key": "p03", "num": 3, "title": "Where It Came From",
        "points": [("Sakichi Toyoda's automatic loom", "始まりは、 豊田佐吉の自動織機です"),
                   ("It stopped when a thread broke", "織機は自ら止まりました"),
                   ("One of the two pillars of TPS", "二本柱の一つになりました")],
        "example": "Just-in-Time moves material well. Jidoka makes sure it doesn't move defects well.",
        "example_cue": "つながりはこうです",
        "script": "始まりは、 豊田佐吉の自動織機です。 すごいのは、 速さではありません。 糸が切れるたびに、 織機は自ら止まりました。 不良の布を織らずにです。 この考えは、 "
                  "トヨタ生産方式の、 二本柱の一つになりました。 つながりはこうです。 ジャストインタイムは、 材料を効率よく運びます。 自働化は、 不良を効率よく運ばないようにします。 "
                  "では人は減るのでしょうか？",
    },
    {
        "key": "p04", "num": 4, "title": "People Still Matter",
        "points": [("Machines watch, people think", "見張るのは機械"),
                   ("One person can run several machines", "一人で何台も見られます"),
                   ("Judgment, repair, improvement", "人の時間は")],
        "example": "Anjali's operator used to stare at the bead all shift. Now she runs two stations.",
        "example_cue": "アンジャリの作業者は",
        "script": "いいえ自働化は人を減らしません。 見張るのは機械、 考えるのは人です。 機械が助けを知らせるので、 一人で何台も見られます。 人の時間は、 判断・修理・標準・改善に使います。 "
                  "アンジャリの作業者は、 一日中接着剤を見つめていました。 今は二つの工程を担当し、 問題を解決します。 サイクルはどう回るのでしょう？",
    },
    {
        "key": "p05", "num": 5, "title": "Step 1: Detect",
        "points": [("Define normal first", "正常を定義することです"),
                   ("Then sense the deviation", "次に工程がそこから外れたら検知します"),
                   ("Sensors, checks, tests, monitors", "センサー・画像・テスト")],
        "example": "Normal bead: 2.0 to 2.4 mm wide, no gaps.",
        "example_cue": "アンジャリの正常は",
        "script": "サイクルは四つのステップです。 検知・停止・修正・予防です。 検知には、 まず一つ必要です。 正常を定義することです。 良い状態を知らないと、 異常はわかりません。 "
                  "次に工程がそこから外れたら検知します。 センサー・画像・テスト、 トルク監視・作業者の確認で、 できます。 アンジャリの正常は、 幅二から二点四ミリの、 途切れのない線でした。 "
                  "次は何でしょう？",
    },
    {
        "key": "p06", "num": 6, "title": "Steps 2 to 4: Stop, Correct, Prevent",
        "points": [("Stop or contain to match the risk", "リスクに合わせて、 止めるか封じ込めます"),
                   ("Correct: restore the standard", "修正とは"),
                   ("Prevent: remove the root cause", "予防とは")],
        "example": "Correcting isn't the same as preventing. A cleaned nozzle can block again.",
        "example_cue": "覚えてください",
        "script": "リスクに合わせて、 止めるか封じ込めます。 機械停止、 工程ロック、 製品の保留、 取引の停止などです。 修正とは、 承認済みの標準に戻し、 影響した製品を見つけることです。 "
                  "予防とは、 根本原因を取り除き、 標準を更新することです。 覚えてください。 修正は予防ではありません。 掃除したノズルも、 明日また詰まります。 "
                  "では自動化とどう違うのでしょう？",
    },
    {
        "key": "p07", "num": 7, "title": "Jidoka vs Plain Automation",
        "points": [("Automation does the work", "ただの自動化は"),
                   ("Jidoka also judges the work", "自働化は、 作業への判断を加えます"),
                   ("Fast machines make fast defects", "速い機械は")],
        "example": "Anjali's dispenser: fully automatic, but blind. It kept dispensing all night.",
        "example_cue": "アンジャリのディスペンサーは",
        "script": "ただの自動化は、 作業をします。 自働化は、 作業への判断を加えます。 普通の機械は、 物理的に詰まらない限り、 動き続けます。 自働化の機械は、 決めた異常を見ると止まり、 "
                  "人を呼びます。 ここに危険があります。 速い機械は、 不良も速く作ります。 アンジャリのディスペンサーは、 全自動でしたが、 目がありませんでした。 "
                  "一晩中細い線を出し続けました。 どんな原則に従うべきでしょう？",
    },
    {
        "key": "p08", "num": 8, "title": "Core Principles",
        "points": [("No defect forward", "不良を次に流さない"),
                   ("No abnormality hidden", "異常を隠さない"),
                   ("No repeat accepted without action", "再発を対策なしで受け入れない")],
        "example": "Three questions: what's normal? How do we detect a deviation? What happens next?",
        "example_cue": "どの工程にも、 三つの質問をします",
        "script": "短いルールを三つ覚えてください。 不良を次に流さない。 異常を隠さない。 再発を対策なしで受け入れない。 機械の検知と、 人の判断を組み合わせます。 "
                  "学ばずに再開してはいけません。 止まるたびに、 工程は少し強くなるべきです。 どの工程にも、 三つの質問をします。 正常とは何か？ ずれをどう検知するか？ 検知後に、 "
                  "正確に何が起きるか？ あなたのラインでは答えられますか？",
    },
    {
        "key": "p09", "num": 9, "title": "Andon",
        "points": [("Green: normal", "緑は正常"),
                   ("Yellow: help needed", "黄色は助けが必要"),
                   ("Red: stop, contain, escalate", "赤は重大な異常です")],
        "example": "Anjali's rule: the team leader answers a yellow within two minutes.",
        "example_cue": "アンジャリのラインでは",
        "script": "アンドンは、 光・音・画面で問題を見えるようにします。 緑は正常、 標準どおり作業を続けます。 黄色は助けが必要、 リーダーがすぐ来ます。 赤は重大な異常です。 安全に止め、 "
                  "封じ込め、 上に報告します。 最後の良品を見つけます。 アンジャリのラインでは、 黄色に二分以内に、 班のリーダーが応えます。 あなたのラインでは、 どれだけ速いですか？",
    },
    {
        "key": "p10", "num": 10, "title": "An Andon Culture",
        "points": [("A call is useful information", "本物のアンドンの呼び出しは"),
                   ("Never punish a stop", "停止を罰してはいけません"),
                   ("Calls may rise at first", "最初は呼び出しが増えます")],
        "example": "Andon calls doubled in month one, then halved by month three.",
        "example_cue": "アンジャリのラインでは",
        "script": "アンドンは、 信頼されて初めて機能します。 本物のアンドンの呼び出しは、 迷惑ではなく役立つ情報です。 停止を罰してはいけません。 人は生産を守るために、 問題を隠します。 "
                  "そして驚くことがあります。 問題が見えると、 最初は呼び出しが増えます。 アンジャリのラインでは、 最初の月に、 アンドンの呼び出しが倍増しました。 三か月目には半減しました。 "
                  "原因が直されたからです。 あなたのチームは呼びますか？",
    },
    {
        "key": "p11", "num": 11, "title": "Strongest Controls First",
        "points": [("Eliminate, or prevent by design", "まずミスの機会をなくすか"),
                   ("Detect and stop immediately", "次にミスを検知し"),
                   ("Warnings and inspection last", "警告はその後で")],
        "example": "Good poka yoke: simple, close to the source, hard to bypass, easy to challenge-test.",
        "example_cue": "良いPoka",
        "script": "できる限り強い対策を使います。 まずミスの機会をなくすか、 設計で防ぎます。 次にミスを検知し、 すぐ止めます。 警告はその後で、 後工程の検査は、 追加の守りにすぎません。 "
                  "良いPoka Yokeは、 シンプルで、 発生源に近く、 回避しにくいものです。 毎シフト、 試験しやすいことも大事です。 ではアンジャリは何を作ったのでしょう？",
    },
    {
        "key": "p12", "num": 12, "title": "Anjali's Jidoka Station",
        "points": [("A sensor measures every bead", "全ての線を測る"),
                   ("Out of limits: dispenser stops", "ディスペンサーが止まり"),
                   ("Andon, and hold to the last good unit", "アンドンが、 班のリーダーを呼びます")],
        "example": "First real stop: one monitor affected, not 140.",
        "example_cue": "最初の本当の停止は",
        "script": "塗布の直後に、 全ての線を測る、 画像センサーを付けました。 幅が限度を外れると、 ディスペンサーが止まり、 製品は保留されます。 アンドンが、 班のリーダーを呼びます。 "
                  "最後の良品以降は、 全て確認します。 最初の本当の停止は、 二週間後でした。 影響は一台だけ、 百四十台ではありません。 でもなぜノズルは詰まったのでしょう？",
    },
    {
        "key": "p13", "num": 13, "title": "Root Cause After the Stop",
        "points": [("Stopping reveals; analysis improves", "止めることで、 問題が見えます"),
                   ("Ask why, with evidence", "なぜノズルが詰まったか"),
                   ("Fix it, then standardize", "そこで停止後の自動パージと、 圧力監視を加えました")],
        "example": "Adhesive cured in the nozzle during breaks. No purge step in the standard.",
        "example_cue": "休憩中に、 中で接着剤が固まりました",
        "script": "止めることで、 問題が見えます。 根本原因分析が、 それを改善に変えます。 なぜノズルが詰まったか？ 休憩中に、 中で接着剤が固まりました。 なぜでしょう？ "
                  "停止後のパージがなかったからです。 なぜでしょう？ 標準が休憩を扱っていませんでした。 そこで停止後の自動パージと、 圧力監視を加えました。 PFMEAとSOPも更新しました。 "
                  "成功はどう測りますか？",
    },
    {
        "key": "p14", "num": 14, "title": "Measure the Right Things",
        "points": [("First pass yield and escapes", "直行率と、 顧客への流出を見ます"),
                   ("アンドンの対応時間を追います", "アンドンの対応時間を追います"),
                   ("Repeat abnormalities", "再発する異常も見ます")],
        "example": "First pass yield: 97.5% → 99.0%. Escapes: zero in 90 days.",
        "example_cue": "アンジャリの結果は明確でした",
        "script": "停止の数だけでなく、 対応と再発を測ります。 直行率と、 顧客への流出を見ます。 アンドンの対応時間を追います。 呼び出しから、 助けが来るまでです。 再発する異常も見ます。 "
                  "時間とともに減るはずです。 アンジャリの結果は明確でした。 直行率は一・五ポイント上がり、 九十九パーセントに。 九十日間、 流出はゼロでした。 誰がこれを支えるのでしょう？",
    },
    {
        "key": "p15", "num": 15, "title": "Roles and Your Roadmap",
        "points": [("Operators detect, call and stop", "作業者は検知・呼び出し・停止をし"),
                   ("Leaders respond and restore", "リーダーは素早く対応し"),
                   ("A 30-60-90 day rollout", "九十日で展開します")],
        "example": "Days 0–30: define abnormal. 31–60: detect and train. 61–90: fix top repeats.",
        "example_cue": "最初の三十日で",
        "script": "全員に役割があります。 作業者は検知・呼び出し・停止をし、 事実を伝えます。 リーダーは素早く対応し、 標準を戻します。 保全はセンサーとインターロックを保ち、 "
                  "経営は止める権利を守ります。 九十日で展開します。 最初の三十日で、 異常を定義し、 試行を選びます。 次に検知を作り、 教育します。 最後に上位の再発原因を直します。 "
                  "どこから始めますか？",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "flow", "items": [
        {"label": "Detect", "icon": "sensor", "with": 0},
        {"label": "Stop", "icon": "lock", "with": 1},
        {"label": "Correct", "icon": "wrench", "with": 2},
        {"label": "Prevent", "icon": "shield", "tone": "good", "with": 2}]},
    "p02": {"type": "versus", "items": [
        {"label": "Without Jidoka", "sub": "Defects travel, found later", "icon": "cross", "tone": "bad", "with": 0},
        {"label": "With Jidoka", "sub": "Caught at the source", "icon": "check", "tone": "good", "with": 2}],
        "then": {"type": "stat", "value": 140, "icon": "warning", "label": "thin seals by morning",
                 "unit": "found at leak test", "with": "example"}},
    "p03": {"type": "timeline", "items": [
        {"label": "Loom stops on a broken thread", "sub": "Early 1900s", "icon": "gear", "with": 0},
        {"label": "Pillar of TPS", "sub": "TPS", "icon": "stack", "with": 2},
        {"label": "No defects moved on", "sub": "Today", "icon": "shield", "tone": "good", "with": "example"}]},
    "p04": {"type": "versus", "items": [
        {"label": "Watching one machine", "sub": "All shift", "icon": "search", "tone": "bad", "with": 0},
        {"label": "Running two stations", "sub": "And solving problems", "icon": "person", "tone": "good", "with": "example"}]},
    "p05": {"type": "icons", "items": [
        {"label": "Define normal", "icon": "clipboard", "with": 0},
        {"label": "Sense the drift", "icon": "sensor", "with": 1},
        {"label": "Tests, monitors", "icon": "test", "with": 2}],
        "then": {"type": "stat", "value": 2.0, "decimals": 1, "suffix": "–2.4 mm", "icon": "pin", "label": "normal bead width",
                 "unit": "no gaps", "with": "example"}},
    "p06": {"type": "steps", "items": [
        {"label": "Stop or contain", "with": 0},
        {"label": "Correct", "with": 1},
        {"label": "Prevent", "with": 2}]},
    "p07": {"type": "versus", "items": [
        {"label": "Plain automation", "sub": "Kept dispensing all night", "icon": "gear", "tone": "bad", "with": 0},
        {"label": "Jidoka", "sub": "Stops and calls", "icon": "sensor", "tone": "good", "with": 1}]},
    "p08": {"type": "icons", "items": [
        {"label": "No defect forward", "icon": "lock", "with": 0},
        {"label": "No abnormality hidden", "icon": "search", "with": 1},
        {"label": "No repeat without action", "icon": "key", "tone": "good", "with": 2}]},
    "p09": {"type": "icons", "items": [
        {"label": "Green: normal", "sub": "Keep to standard", "icon": "check", "tone": "good", "with": 0},
        {"label": "Yellow: help", "sub": "Leader comes fast", "icon": "person", "with": 1},
        {"label": "Red: stop", "sub": "Contain, escalate", "icon": "warning", "tone": "bad", "with": 2}]},
    "p10": {"type": "bars", "label": "", "note": "Andon calls per week", "with": 2, "items": [
        {"label": "Before", "value": 10, "with": 2},
        {"label": "Month 1", "value": 20, "with": "example"},
        {"label": "Month 3", "value": 10, "tone": "good", "with": "example"}]},
    "p11": {"type": "ladder", "top": "STRONGEST", "bottom": "WEAKEST", "items": [
        {"label": "Eliminate or prevent", "icon": "shape", "with": 0},
        {"label": "Detect and stop", "icon": "sensor", "with": 1},
        {"label": "Warn", "icon": "warning", "with": 2},
        {"label": "Inspect later", "icon": "search", "with": 2}]},
    "p12": {"type": "flow", "items": [
        {"label": "Sensor checks every bead", "icon": "sensor", "with": 0},
        {"label": "Dispenser stops", "icon": "lock", "with": 1},
        {"label": "Andon, hold to last good", "icon": "warning", "with": 2}],
        "then": {"type": "compare", "before": {"label": "Before", "value": 140}, "after": {"label": "With Jidoka", "value": 1},
                 "unit": "monitors affected per nozzle problem", "with": "example"}},
    "p13": {"type": "steps", "items": [
        {"label": "Nozzle blocked", "with": 1},
        {"label": "Adhesive cured in breaks", "with": "example"},
        {"label": "No purge step", "with": "example"},
        {"label": "Auto-purge + pressure monitor", "with": 2}]},
    "p14": {"type": "compare", "before": {"label": "Before", "value": 97.5}, "after": {"label": "After", "value": 99.0},
            "decimals": 1, "suffix": "%", "unit": "first pass yield", "note": "Zero escapes in 90 days", "with": "example"},
    "p15": {"type": "timeline", "items": [
        {"label": "Define abnormal, pilot", "sub": "Days 0–30", "icon": "clipboard", "with": 2},
        {"label": "Detect, train", "sub": "31–60", "icon": "sensor", "with": 2},
        {"label": "Fix top repeats", "sub": "61–90", "icon": "check", "tone": "good", "with": 2}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "What makes Jidoka different from ordinary automation?",
        "options": ["It runs faster",
                    "It detects a defined abnormality, stops, and calls a person",
                    "It needs no people at all"],
        "correct": 1,
        "explanation": "Automation does the work; Jidoka also judges it. It stops on a defined abnormality and "
                       "signals for human help, so defects don't multiply.",
        "q_script": "確認です。 自働化は、 普通の自動化と、 何が違うでしょう？ 少し考えてください。",
        "a_script": "二番目です。 決めた異常を検知し、 自ら止まり、 人を呼びます。 だから不良が増えません。",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "An operator sees an abnormal seal, but the line is behind target. What should she do?",
        "options": ["Keep going and report it at the end of the shift",
                    "Call Andon and hold the unit, as the stop rules say",
                    "Fix it quietly herself and carry on"],
        "correct": 1,
        "explanation": "No defect forward, no abnormality hidden. Calling Andon and holding the unit protects "
                       "the customer, even when output is behind.",
        "q_script": "もう一問、 場面の問題です。 作業者が、 異常なシールを見つけました。 でもラインは目標より遅れています。 どうすべきでしょう？ 考えてみてください。",
        "a_script": "停止ルールのとおり、 アンドンを呼び、 製品を保留します。 生産が遅れていても、 不良を次に流さず、 異常を隠しません。",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
