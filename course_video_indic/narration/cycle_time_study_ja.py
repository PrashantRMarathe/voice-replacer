"""cycle_time_study in Japanese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Japanese neural female voice (ja-JP-NanamiNeural).

  bash tools/build_hindi.sh cycle_time_study_ja --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "ct_ja"
NAME = "cycle_time_study_ja"
LANG = "ja"
VOICE = "ja-JP-NanamiNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Japanese script for the voice. Longest first.
SPOKEN = {
    "Cycle Time Study": "サイクルタイム分析",
    "Design Thinking": "デザイン思考",
    "Gemba": "現場",
    "TAKT": "タクト",
    "ECRS": "ECRS",
    "UPH": "UPH",
    "FPY": "FPY",
    "SOP": "SOP",
    "ESD": "ESD",
    "A": "A",
    "C": "C",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "報告では、 どの工程も二十四秒より速いはずでした。 なのにモニターラインは、 毎シフト、 時間あたりの目標に届きません。 では、 誰の数字が間違っていたのでしょう？ "
    "よくある話ですね。 このレッスンでは、 サイクルタイム分析を学びます。 工程を正しく測り、 本当のボトルネックを見つけ、 人を急がせずに直す方法です。 "
    "モニター組立ラインの生産技術者、 イムランを追います。"
)
OUTRO_SCRIPT = (
    "では、 覚えておきたい三つのことです。 まず境界を決めること。 でないと数字は比べられません。 平均だけでなく、 ばらつきを見ること。 そしてボトルネックでは方法を直し、 "
    "品質確認を飛ばさないこと。 今週の行動として、 一つの工程で十回のサイクルを測り、 最長のものをタクトと比べてください。 レッスン完了、 お疲れさまでした。 "
    "次はデザイン思考を学びます。"
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Cycle Time Is",
        "points": [("Time between completed units", "次の完成までの時間です"),
                   ("At a defined boundary", "自分で決めた境界で"),
                   ("Under stated conditions", "明示した条件のもとで測ります")],
        "example": "The report said station C took 21 seconds. Imran's stopwatch said 28.",
        "example_cue": "報告では",
        "script": "まず、 はっきり定義しましょう。 サイクルタイムとは、 一台の完成から、 次の完成までの時間です。 自分で決めた境界で、 明示した条件のもとで測ります。 簡単そうですよね？ "
                  "でも、 そうではありません。 報告では、 表示検査工程は二十一秒でした。 イムランはストップウォッチを手にその場に立ち、 二十八秒と測りました。 どちらの数字も正直です。 "
                  "では、 なぜ両方とも正しいのでしょう？",
    },
    {
        "key": "p02", "num": 2, "title": "Boundaries Matter",
        "points": [("Manual time: hands-on work", "手作業時間は"),
                   ("Machine time: test, dispense, cure", "機械時間は"),
                   ("Station cycle: the real repeat interval", "工程サイクルは"),
                   ("Same boundary, or no comparison", "二つのチームの境界が違えば")],
        "example": "21 seconds came from old standard times. 28 seconds was the real unit-to-unit interval.",
        "example_cue": "報告は古い標準時間を使い",
        "script": "測ったものが違うからです。 手作業時間は、 締め付けや接続など、 手で行う作業です。 機械時間は、 検査や硬化など、 自動の時間です。 工程サイクルは、 重なりも含めた、 "
                  "実際の繰り返し間隔です。 単純に足すことはできません。 報告は古い標準時間を使い、 やり直しも待ちも入っていませんでした。 イムランは、 完成したモニター一台から、 "
                  "次の一台までを測りました。 二つのチームの境界が違えば、 数字は比べられません。 では、 お客様にとって大事なのはどの数字でしょう？",
    },
    {
        "key": "p03", "num": 3, "title": "Cycle Time vs TAKT, Lead Time, UPH",
        "points": [("Cycle time: how often you finish one", "サイクルタイムは"),
                   ("TAKT: the pace demand needs", "タクトは"),
                   ("Lead time: order to finish, with waiting", "リードタイムは"),
                   ("UPH: good units per hour", "UPHは")],
        "example": "Imran's line: TAKT 24 seconds, so it needs 150 monitors an hour.",
        "example_cue": "イムランのラインでは",
        "script": "四つの指標は似ていますが、 答える問いが違います。 サイクルタイムは、 どれくらいの間隔で一つ仕上がるか。 タクトは、 需要に必要なペースは何か。 リードタイムは、 "
                  "待ちも含めた、 注文から完成までの全行程です。 サイクルが秒単位でも、 何日にもなります。 UPHは、 一時間あたりの良品数です。 イムランのラインでは、 "
                  "タクトは二十四秒です。 一時間に百五十台です。 あなたはどれを追っていますか？",
    },
    {
        "key": "p04", "num": 4, "title": "Comparing With TAKT",
        "points": [("Above TAKT: a capacity shortfall", "サイクルタイムがタクトより長ければ"),
                   ("Equal to TAKT: no headroom", "同じなら"),
                   ("Below TAKT: headroom, don't overproduce", "短ければ")],
        "example": "Station C at 28 seconds sits 4 seconds above a 24-second TAKT.",
        "example_cue": "イムランの表示検査工程は",
        "script": "次に、 サイクルをタクトと比べます。 サイクルタイムがタクトより長ければ、 その工程は追いつけません。 能力不足です。 同じなら、 小さなトラブルや停止の余裕がありません。 "
                  "短ければ、 余裕があります。 でも、 それを作りすぎに使ってはいけません。 イムランの表示検査工程は、 二十八秒でした。 毎回のサイクルで、 タクトより四秒長いのです。 では、 "
                  "信頼できる分析はどう行うのでしょう？",
    },
    {
        "key": "p05", "num": 5, "title": "Preparing the Study",
        "points": [("A clear purpose and station", "工程を選びます"),
                   ("Record the conditions", "条件を書き留めます"),
                   ("Normal cycles only, delays logged", "立ち上げ、 段取り替え、 手直しは"),
                   ("Explain it to the operator", "そして作業者に")],
        "example": "Imran's goal: measure station C's repeat interval to check capacity against TAKT.",
        "example_cue": "イムランの目的は一文でした",
        "script": "良い分析は、 目的から始まります。 工程を選びます。 ボトルネックと疑われる工程や、 ばらつきの大きい工程です。 条件を書き留めます。 機種、 作業者、 シフト、 "
                  "そして工具です。 立ち上げ、 段取り替え、 手直しは、 通常のサイクルと分けます。 そして作業者に、 来た理由を伝えます。 調べるのは工程で、 人を評価するのではありません。 "
                  "イムランの目的は一文でした。 工程Cをタクトと比べること。 作業を分解する準備はいいですか？",
    },
    {
        "key": "p06", "num": 6, "title": "Breaking Down the Elements",
        "points": [("Split work into visible elements", "目で見える小さな要素に分けます"),
                   ("Clear start and finish for each", "各要素には"),
                   ("Waiting recorded separately", "手作業の時間と分けて記録します"),
                   ("Never cut quality or safety checks", "必要な品質や安全の確認は")],
        "example": "Station C: load 4 s, scan label 3 s, display test 13 s, serial label 4 s, unload 3 s, "
                   "waiting 1 s.",
        "example_cue": "六つに分けました",
        "script": "作業を、 目で見える小さな要素に分けます。 各要素には、 はっきりした始まりと終わりが必要です。 二重に数えないためです。 待ちは、 手作業の時間と分けて記録します。 "
                  "そして各ステップを、 付加価値、 必要な作業、 純粋なムダに分けます。 必要な品質や安全の確認は、 決して外しません。 イムランは工程Cを、 六つに分けました。 投入、 "
                  "ラベルのスキャン、 表示検査、 シリアルラベル、 取り出し、 そして少しの待ちです。 あなたなら、 まずどこを見ますか？",
    },
    {
        "key": "p07", "num": 7, "title": "The Stopwatch Sheet",
        "points": [("Time repeated cycles, not one", "続けて何回も測ります"),
                   ("Average: 28 s. Range: 26 to 32 s", "平均は二十八秒でした"),
                   ("Log every abnormal cycle", "異常なサイクルは")],
        "example": "The longest cycle: 32 seconds, when the label scan failed twice.",
        "example_cue": "最長のサイクルは",
        "script": "見た目の良いサイクル一回を、 信じてはいけません。 続けて何回も測ります。 イムランは十回測りました。 平均は二十八秒でした。 でも、 "
                  "ばらつきは二十六秒から三十二秒まででした。 異常なサイクルは、 数字だけでなく理由も記録します。 最長のサイクルは、 ラベルのスキャンが二回失敗した時でした。 平均だけなら、 "
                  "それは隠れていたでしょう。 あなたの最長サイクルは、 何を隠していますか？",
    },
    {
        "key": "p08", "num": 8, "title": "Calculating Capacity",
        "points": [("Hourly output = 3,600 ÷ cycle time", "時間あたりの出来高は"),
                   ("Station C: about 129 an hour", "二十八秒なら"),
                   ("Stations needed = work content ÷ TAKT", "必要な工程数は")],
        "example": "Demand needs 150 an hour. Station C makes about 129. That's the gap.",
        "example_cue": "需要は百五十台です",
        "script": "次に、 時間を能力に変えます。 時間あたりの出来高は、 一時間の秒数を、 サイクルタイムで割ったものです。 二十八秒なら、 工程Cは一時間に約百二十九台です。 "
                  "需要は百五十台です。 これが差です。 はっきりした数字です。 必要な工程数は、 総作業量をタクトで割り、 切り上げて求めます。 前提はすべて明示します。 あなたの計画は、 "
                  "休憩を除いた正味時間を使っていますか？",
    },
    {
        "key": "p09", "num": 9, "title": "Variation Matters",
        "points": [("Averages hide long cycles", "待ち行列を生む長いサイクルを隠します"),
                   ("Plot cycles in time order", "サイクルを時間の順に描きます"),
                   ("Never delete long cycles to look good", "平均を良くするために"),
                   ("Report spread and % over TAKT", "典型的な時間")],
        "example": "Station C: 3 of 10 cycles ran 30 seconds or more.",
        "example_cue": "工程Cでは",
        "script": "ここに落とし穴があります。 二つの工程の平均が同じでも、 動きはまったく違うことがあります。 平均は、 待ち行列を生む長いサイクルを隠します。 だから、 "
                  "サイクルを時間の順に描きます。 まとめる前に、 機種とシフトで分けます。 平均を良くするために、 長いサイクルを消してはいけません。 代わりに調べます。 典型的な時間、 "
                  "ばらつき、 タクトを超える頻度を報告します。 工程Cでは、 十回中三回が三十秒以上でした。 よくある話ですね。",
    },
    {
        "key": "p10", "num": 10, "title": "Finding the Bottleneck",
        "points": [("The slowest station sets the pace", "最も遅い工程がペースを決めます"),
                   ("Look for queues before, idle after", "その前に待ち行列ができ"),
                   ("Fix the constraint first", "まず制約を直します")],
        "example": "Stations A 19 s, B 22 s, C 28 s, D 21 s. Station C caps the line.",
        "example_cue": "イムランは四つの工程すべてを測りました",
        "script": "ラインを本当に制約しているのはどの工程でしょう？ ふつうは、 最も遅い工程がペースを決めます。 その前に待ち行列ができ、 その後で人が待っていないか見ます。 "
                  "イムランは四つの工程すべてを測りました。 スタンドとカバー、 基板の取り付け、 表示検査、 梱包です。 タクトを超えたのは、 表示検査だけでした。 まず制約を直します。 "
                  "ほかを速くしても、 仕掛品が増えるだけです。 なぜ工程Cは遅かったのでしょう？",
    },
    {
        "key": "p11", "num": 11, "title": "Why Is It Slow?",
        "points": [("Go and see: the real station", "イムランは現場に行き"),
                   ("Method, design, machine or waiting?", "遅い工程の原因は"),
                   ("Check retries, alarms and timestamps", "スキャンのやり直し")],
        "example": "Label scan retries, and a serial label applied at the test station itself.",
        "example_cue": "二つのことが見つかりました",
        "script": "イムランは現場に行き、 実際の工程を見ました。 遅い工程の原因は、 方法、 設計、 遅い機械、 あるいは単なる待ちのこともあります。 それぞれ直し方が違います。 "
                  "スキャンのやり直し、 アラームコード、 検査の時刻記録を確認しました。 二つのことが見つかりました。 ラベルが斜めに付いていて、 スキャナーがよく読み損ねていました。 "
                  "そして作業者は、 サイクルの中で、 その場でシリアルラベルも貼っていました。 あなたなら何を試しますか？",
    },
    {
        "key": "p12", "num": 12, "title": "Improve the Method",
        "points": [("Eliminate, Combine, Rearrange, Simplify", "ECRSで考えます"),
                   ("Simple, low-cost fixes first", "バーコード確認など"),
                   ("Never skip tests to save time", "トルク確認")],
        "example": "A label guide straightens every label. The scanner reads first time.",
        "example_cue": "イムランは小さなラベルガイドを付けました",
        "script": "誰かに速く動くよう頼む前に、 方法を直します。 ECRSで考えます。 排除、 結合、 入れ替え、 簡素化です。 次に、 ガイド、 フィーダー、 バーコード確認など、 "
                  "簡単で安い対策を見ます。 でも、 検査、 トルク確認、 ESD対策を飛ばして、 サイクルを縮めてはいけません。 それは改良ではありません。 "
                  "イムランは小さなラベルガイドを付けました。 今はどのラベルもまっすぐで、 スキャナーは一回で読みます。 シリアルラベルはどうでしょう？",
    },
    {
        "key": "p13", "num": 13, "title": "Rebalancing the Line",
        "points": [("Move work to stations with spare time", "余裕のある工程へ作業を移します"),
                   ("Keep sequence, skills and checks", "新しい工程での順序"),
                   ("No new walking or ergonomic risk", "不良のリスクを増やさないようにします")],
        "example": "Serial label moved to station A: A 23 s, C 23 s. Every station now sits below TAKT.",
        "example_cue": "イムランはシリアルラベルを",
        "script": "次に、 ラインのバランスを取り直します。 余裕のある工程へ作業を移します。 ただし、 安全な場合だけです。 新しい工程での順序、 工具、 技能、 確認をチェックします。 "
                  "そして、 歩行、 負担、 不良のリスクを増やさないようにします。 イムランはシリアルラベルを、 工程Aに移しました。 工程Aは二十三秒になりました。 "
                  "工程Cも二十三秒に下がりました。 今はどの工程もタクトより短いです。 これで終わりでしょうか？",
    },
    {
        "key": "p14", "num": 14, "title": "Prove It, Then Standardize",
        "points": [("Trial across shifts and models", "シフトと機種をまたいで試行します"),
                   ("Compare spread, FPY and output", "平均だけでなく"),
                   ("Update standard work and train", "標準作業を更新し"),
                   ("Escalate drift fast", "ずれをすぐ捕まえるよう")],
        "example": "Trigger: 3 cycles in a row over TAKT means the team leader checks the station.",
        "example_cue": "イムランのトリガーはシンプルでした",
        "script": "まだです。 速い朝一回では、 何も証明できません。 シフトと機種をまたいで試行します。 平均だけでなく、 ばらつき、 直行率、 出来高を比べます。 品質が保たれたら、 "
                  "標準作業を更新し、 全シフトを教育します。 ずれをすぐ捕まえるよう、 トリガーを決めます。 イムランのトリガーはシンプルでした。 三回続けてタクトを超えたら、 "
                  "班長が工程を確認します。 あなたの工程は、 誰が確認しますか？",
    },
    {
        "key": "p15", "num": 15, "title": "Your 30-Day Plan",
        "points": [("Week 1: define and baseline", "第一週は"),
                   ("Week 2: find the bottleneck", "第二週は"),
                   ("Week 3: trial one countermeasure", "第三週は"),
                   ("Week 4: verify, standardize, train", "第四週は")],
        "example": "Imran's line now meets 150 monitors an hour, with first pass yield unchanged.",
        "example_cue": "イムランのラインは今",
        "script": "さあ、 あなたの番です。 簡単な三十日計画です。 第一週は、 一つの工程の境界を決め、 十回以上のサイクルを測ります。 第二週は、 ボトルネックとその原因を見つけます。 "
                  "第三週は、 対策を一つ試します。 第四週は、 検証し、 SOPを更新し、 教育します。 イムランのラインは今、 一時間に百五十台を達成し、 直行率も変わりませんでした。 "
                  "あなたはどの工程から測りますか？",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Unit to unit", "icon": "sequence", "with": 0},
        {"label": "Defined boundary", "icon": "pin", "with": 1},
        {"label": "Stated conditions", "icon": "clipboard", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "21 s", "sub": "The report", "icon": "clipboard", "with": "example"},
            {"label": "28 s", "sub": "Imran's stopwatch", "icon": "clock", "with": "example"}]}},
    "p02": {"type": "icons", "items": [
        {"label": "Manual", "sub": "Hands-on work", "icon": "hand", "with": 0},
        {"label": "Machine", "sub": "Test, dispense, cure", "icon": "gear", "with": 1},
        {"label": "Station cycle", "sub": "Real repeat interval", "icon": "clock", "tone": "good", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Old standard times", "sub": "21 seconds", "icon": "clipboard", "with": "example"},
            {"label": "Unit to unit", "sub": "28 seconds", "icon": "sequence", "tone": "good", "with": "example"}]}},
    "p03": {"type": "icons", "items": [
        {"label": "Cycle time", "sub": "How often you finish", "icon": "clock", "with": 0},
        {"label": "TAKT", "sub": "Pace demand needs", "icon": "wave", "with": 1},
        {"label": "Lead time", "sub": "Order to finish", "icon": "calendar", "with": 2},
        {"label": "UPH", "sub": "Good units per hour", "icon": "count", "with": 3}],
        "then": {"type": "stat", "value": 150, "icon": "count", "label": "monitors an hour needed",
                 "unit": "TAKT 24 seconds", "with": "example"}},
    "p04": {"type": "ladder", "top": "SHORTFALL", "bottom": "HEADROOM", "items": [
        {"label": "Above TAKT", "icon": "warning", "tone": "bad", "with": 0},
        {"label": "Equal to TAKT", "icon": "scale", "with": 1},
        {"label": "Below TAKT", "icon": "check", "tone": "good", "with": 2}],
        "then": {"type": "bars", "label": "TAKT", "value": 24, "suffix": " s", "with": "example", "items": [
            {"label": "Station C", "value": 28, "tone": "bad", "with": "example"}]}},
    "p05": {"type": "flow", "items": [
        {"label": "Purpose and station", "icon": "pin", "with": 0},
        {"label": "Conditions", "icon": "clipboard", "with": 1},
        {"label": "Normal cycles only", "icon": "clock", "with": 2},
        {"label": "Explain to operator", "icon": "person", "tone": "good", "with": 3}]},
    "p06": {"type": "bars", "label": "", "note": "Station C elements: 28 s in total", "with": "example", "items": [
        {"label": "Load", "value": 4, "with": "example"},
        {"label": "Scan", "value": 3, "with": "example"},
        {"label": "Test", "value": 13, "with": "example"},
        {"label": "Serial label", "value": 4, "with": "example"},
        {"label": "Unload", "value": 3, "with": "example"},
        {"label": "Wait", "value": 1, "tone": "bad", "with": "example"}]},
    "p07": {"type": "bars", "label": "", "note": "Ten cycles timed at station C (seconds)", "items": [
        {"label": "Fastest", "value": 26, "tone": "good", "with": 1},
        {"label": "Average", "value": 28, "with": 1},
        {"label": "Slowest", "value": 32, "tone": "bad", "with": "example"}]},
    "p08": {"type": "compare", "before": {"label": "Station C", "value": 129}, "after": {"label": "Demand", "value": 150},
            "unit": "monitors an hour", "note": "3,600 ÷ 28 ≈ 129", "with": 1},
    "p09": {"type": "icons", "items": [
        {"label": "Averages hide", "icon": "search", "tone": "bad", "with": 0},
        {"label": "Time order", "icon": "chartUp", "with": 1},
        {"label": "Keep long cycles", "icon": "lock", "with": 2},
        {"label": "Spread, % over TAKT", "icon": "scale", "with": 3}],
        "then": {"type": "stat", "value": 3, "suffix": " / 10", "icon": "clock", "label": "cycles at 30 seconds or more",
                 "unit": "station C", "with": "example"}},
    "p10": {"type": "bars", "label": "TAKT", "value": 24, "suffix": " s", "with": "example", "items": [
        {"label": "A", "value": 19, "with": "example"},
        {"label": "B", "value": 22, "with": "example"},
        {"label": "C", "value": 28, "tone": "bad", "with": "example"},
        {"label": "D", "value": 21, "with": "example"}]},
    "p11": {"type": "icons", "items": [
        {"label": "Method", "icon": "clipboard", "with": 1},
        {"label": "Design", "icon": "shape", "with": 1},
        {"label": "Machine", "icon": "gear", "with": 1},
        {"label": "Waiting", "icon": "clock", "with": 1}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Labels at an angle", "icon": "label", "tone": "bad", "with": "example"},
            {"label": "Scan retries", "icon": "barcode", "tone": "bad", "with": "example"},
            {"label": "Serial label inside the cycle", "icon": "sticker", "tone": "bad", "with": "example"}]}},
    "p12": {"type": "steps", "items": [
        {"label": "Eliminate", "with": 0}, {"label": "Combine", "with": 0},
        {"label": "Rearrange", "with": 0}, {"label": "Simplify", "with": 0}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Before", "sub": "Labels at an angle, scan retries", "icon": "barcode", "tone": "bad", "with": "example"},
            {"label": "Label guide", "sub": "Reads first time", "icon": "check", "tone": "good", "with": "example"}]}},
    "p13": {"type": "bars", "label": "TAKT", "value": 24, "suffix": " s", "with": "example", "items": [
        {"label": "A", "value": 23, "with": "example"},
        {"label": "B", "value": 22, "with": "example"},
        {"label": "C", "value": 23, "tone": "good", "with": "example"},
        {"label": "D", "value": 21, "with": "example"}]},
    "p14": {"type": "flow", "items": [
        {"label": "Trial: shifts, models", "icon": "calendar", "with": 0},
        {"label": "Spread, FPY, output", "icon": "chartUp", "with": 1},
        {"label": "Standard work, training", "icon": "clipboard", "with": 2},
        {"label": "Trigger: 3 over TAKT", "icon": "warning", "tone": "good", "with": "example"}]},
    "p15": {"type": "timeline", "items": [
        {"label": "Define and baseline", "sub": "Week 1", "icon": "clock", "with": 0},
        {"label": "Bottleneck", "sub": "Week 2", "icon": "search", "with": 1},
        {"label": "Trial", "sub": "Week 3", "icon": "wrench", "with": 2},
        {"label": "Standardize", "sub": "Week 4", "icon": "check", "tone": "good", "with": 3}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "A station's cycle time is 30 seconds. What is its theoretical output per hour?",
        "options": ["90 units", "120 units", "180 units"],
        "correct": 1,
        "explanation": "Hourly output = 3,600 ÷ cycle time = 3,600 ÷ 30 = 120 units an hour, before any losses.",
        "q_script": "確認です。 ある工程のサイクルタイムは三十秒です。 理論上の時間あたり出来高は？ 少し考えてください。",
        "a_script": "百二十台です。 一時間の秒数をサイクルタイムで割ります。 これはロスを含まない数字です。",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "After a change, a station's cycle time drops from 28 to 22 seconds, but first pass yield "
                    "falls. What now?",
        "options": ["Standardize it: the station is faster",
                    "Hold the change and find why quality dropped",
                    "Add a final inspector to catch the defects"],
        "correct": 1,
        "explanation": "A faster cycle that makes more defects isn't an improvement. Hold the change, find why "
                       "yield fell, and only standardize once quality holds.",
        "q_script": "もう一問、 今度は場面です。 変更の後、 ある工程が六秒速くなりました。 でも、 直行率が下がりました。 チームはどうすべきでしょう？ 考えてみてください。",
        "a_script": "変更を保留し、 品質が下がった理由を調べます。 不良を増やす速いサイクルは、 まったく改良ではありません。",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
