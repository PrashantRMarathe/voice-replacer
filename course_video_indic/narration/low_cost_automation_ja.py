"""low_cost_automation in Japanese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Japanese neural female voice (ja-JP-NanamiNeural).

  bash tools/build_hindi.sh low_cost_automation_ja --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "lc_ja"
NAME = "low_cost_automation_ja"
LANG = "ja"
VOICE = "ja-JP-NanamiNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Japanese script for the voice. Longest first.
SPOKEN = {
    "Low Cost Automation": "ローコストオートメーション",
    "Gemba": "現場",
    "Muda": "ムダ",
    "Mura": "ムラ",
    "Muri": "ムリ",
    "ECRS": "ECRS",
    "LCA": "LCA",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "ガウラヴのラインではスピーカーのグリルを、 ゴムハンマーではめていました。 作業者一人につき、 一時間に四百回たたきます。 手首は痛み、 緩いグリルは、 "
    "検査でカタカタ鳴りました。 よくある話ですね。 このレッスンでは、 ローコストオートメーションを学びます。 簡単で安全な装置で、 繰り返し作業とミスをなくす方法です。 "
    "ロボットラインは買いません。 ブルートゥーススピーカーラインの、 工程技術者ガウラヴを追います。"
)
OUTRO_SCRIPT = (
    "では覚えておく三つです。 まず単純化し、 ムダは決して自動化しないこと。 安全を最初の関門とし、 役目を果たす、 一番簡単で安全な方法を選ぶこと。 そして実際の効果を証明し、 "
    "他の機械と同じく維持すること。 今週の行動です。 ラインの繰り返し動作を一つ探し、 自動化の前に、 なくせないか考えてください。 レッスン完了、 お疲れさまでした。 "
    "次はムダ・ムラ・ムリを学びます。"
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Low Cost Automation Is",
        "points": [("Simple, reliable, economical devices", "簡単で確実"),
                   ("Remove repetitive work and errors", "繰り返し作業をなくし"),
                   ("No full automation needed", "しかもいきなり全自動ラインにはしません")],
        "example": "Gaurav's target: grille seating, done by hand with a rubber mallet.",
        "example_cue": "ガウラヴの狙いは",
        "script": "ローコストオートメーション、 つまりLCAは、 簡単で確実、 経済的な装置を使うことです。 繰り返し作業をなくし、 ミスを防ぎ、 安全を高めます。 "
                  "しかもいきなり全自動ラインにはしません。 例えばクランプ・ガイド・センサー、 小さなエアシリンダーです。 ガウラヴの狙いは、 グリルのはめ込みでした。 まだ手作業で、 "
                  "ゴムハンマーを使っていました。 LCAを導く考え方は？",
    },
    {
        "key": "p02", "num": 2, "title": "The Core Philosophy",
        "points": [("Automate the need, not the complexity", "必要を自動化します"),
                   ("Simplify before automating", "自動化の前に"),
                   ("Keep people in the loop", "人を関わらせ"),
                   ("Measure it, maintain it", "そして効果を測り")],
        "example": "A fancy robot was quoted at ₹18 lakh. Gaurav asked: what does the job really need?",
        "example_cue": "ロボットの見積もりは",
        "script": "良いLCAには、 いくつかの考え方があります。 複雑さではなく、 必要を自動化します。 問題と必要な機能から始めます。 自動化の前に、 まず単純化します。 人を関わらせ、 "
                  "異常を見えるようにします。 そして効果を測り、 維持します。 ロボットの見積もりは、 十八ラクルピーでした。 ガウラヴは一つ問いました。 この作業に、 本当に必要なものは？",
    },
    {
        "key": "p03", "num": 3, "title": "When LCA Makes Sense",
        "points": [("Frequent, repetitive motions", "動作が毎サイクル"),
                   ("Ergonomic or safety risk", "作業が人を痛めるとき"),
                   ("Steps missed or done the wrong way", "工程の抜け・逆順・置き間違いが起きるとき"),
                   ("Bottleneck, but no case for a robot", "そしてボトルネックがあるのに")],
        "example": "Grille seating: every cycle, wrist strain, and uneven seating. All four boxes ticked.",
        "example_cue": "グリルのはめ込みは",
        "script": "LCAが合うのは、 動作が毎サイクル、 シフトに何度も繰り返されるときです。 作業が人を痛めるとき、 安全リスクがあるとき。 工程の抜け・逆順・置き間違いが起きるとき。 "
                  "そしてボトルネックがあるのに、 全自動化は割に合わないときです。 生産量が読めない製品にも向きます。 グリルのはめ込みは、 全部当てはまりました。 では低コストが、 "
                  "決して意味してはならないことは？",
    },
    {
        "key": "p04", "num": 4, "title": "Low Cost, Never Low Safety",
        "points": [("Safety is the first design gate", "最初の関門です"),
                   ("Guards, stops, risk assessment", "ガードや非常停止・リスク評価・電気規格は"),
                   ("A normal sensor isn't a safety device", "そして普通のセンサーや制御器は")],
        "example": "Gaurav's rule: no device runs until the safety team signs the risk assessment.",
        "example_cue": "ガウラヴのルールは簡単でした",
        "script": "低コストは、 安全の軽視や、 雑な設計ではありません。 安全はコストや速さより先の、 最初の関門です。 ガードや非常停止・リスク評価・電気規格は、 どれも必要です。 "
                  "そして普通のセンサーや制御器は、 自動的に安全装置にはなりません。 ガウラヴのルールは簡単でした。 安全チームがリスク評価に署名するまで、 装置は動かしません。 "
                  "LCAにはどんな種類が？",
    },
    {
        "key": "p05", "num": 5, "title": "Levels of LCA",
        "points": [("Mechanical: gravity, springs, guides", "機械式の補助は"),
                   ("Pneumatic: clamps, presses, grippers", "空圧式の補助は"),
                   ("Sensors and simple controls", "センサーは有無・位置・順序を検知し"),
                   ("Pick the lowest level that works", "一番低い段を選びます")],
        "example": "Manual → assisted → semi-automatic → automatic.",
        "example_cue": "はしごだと考えてください",
        "script": "いくつかの段階があります。 機械式の補助は、 重力・ばね・てこ・ガイドを使い、 動力は不要です。 空圧式の補助は、 小さなエアシリンダーで、 固定したり押したりします。 "
                  "センサーは有無・位置・順序を検知し、 簡単な制御が手順を進めます。 手動から全自動までの、 はしごだと考えてください。 必要を安全に満たす、 一番低い段を選びます。 "
                  "どこから始めますか？",
    },
    {
        "key": "p06", "num": 6, "title": "The LCA Method",
        "points": [("Observe and measure", "実際の作業を観察し"),
                   ("Simplify, then define the function", "次に単純化し"),
                   ("Concept, risk review, prototype", "そして構想を描き"),
                   ("Validate, standardize, replicate", "最後に検証し")],
        "example": "Gaurav's baseline: 28 s cycle, 18 loose grilles per 1,000 speakers.",
        "example_cue": "ガウラヴの基準値は",
        "script": "明確な手順に従います。 実際の作業を観察し、 時間・動作・不良・リスクを測ります。 次に単純化し、 装置がすべき機能を、 正確に決めます。 そして構想を描き、 リスクを確認し、 "
                  "試作します。 最後に検証し、 標準化し、 合う所に展開します。 ガウラヴの基準値は、 サイクル二十八秒、 緩いグリルは千台に十八台でした。 最初にすることは？",
    },
    {
        "key": "p07", "num": 7, "title": "ECRS Before Automation",
        "points": [("Eliminate, combine, rearrange, simplify", "排除・結合・入替え・簡素化です"),
                   ("Only then automate", "自動化するのは"),
                   ("Automated waste is still waste", "自動化したムダも")],
        "example": "Gaurav eliminated a separate tap-test step: the new press would confirm seating itself.",
        "example_cue": "ガウラヴは",
        "script": "まずECRSで単純化します。 排除・結合・入替え・簡素化です。 自動化するのは、 その後に残ったものだけです。 なぜでしょう？ 自動化したムダも、 ムダだからです。 "
                  "速く高く後で変えにくくなるだけです。 ガウラヴは、 まず排除できる工程を見つけました。 作業者は、 確認のためだけに、 全グリルを再びたたいていました。 良いプレスなら、 "
                  "はめ込みを自ら確認できます。 現場で彼は何を見たでしょう？",
    },
    {
        "key": "p08", "num": 8, "title": "Gaurav's Opportunity",
        "points": [("Repeated motion every cycle", "毎サイクル同じ動作を見ました"),
                   ("Uneven force, uneven seating", "力加減は作業者ごとにばらつき"),
                   ("Wrist strain, every shift", "シフトの半ばに手首の痛みを訴えました")],
        "example": "Loose grilles: 18 per 1,000 speakers, all found at the rattle test.",
        "example_cue": "緩いグリルは",
        "script": "現場で彼は、 毎サイクル同じ動作を見ました。 ハンマーを取り、 周りをたたいて確認し、 ハンマーを置きます。 力加減は作業者ごとにばらつき、 はめ込みも不揃いでした。 "
                  "緩いグリルは、 検査でカタカタ鳴りました。 作業者は、 シフトの半ばに手首の痛みを訴えました。 緩いグリルは、 スピーカー千台に十八台でした。 どの技術を選びますか？",
    },
    {
        "key": "p09", "num": 9, "title": "Choose Simple Technology",
        "points": [("Match technology to the function", "機能で選びます"),
                   ("Fewest parts, standard parts", "部品は最少に"),
                   ("Easy to clean, adjust and fix", "清掃・調整・修理を簡単にします")],
        "example": "Gaurav's choice: a small air cylinder, a locating nest and one presence sensor.",
        "example_cue": "ガウラヴが選んだのは",
        "script": "見た目の先進性ではなく、 機能で選びます。 精度・サイクルタイム・環境、 保全する人を考えます。 部品は最少に、 できれば標準品を使います。 清掃・調整・修理を簡単にします。 "
                  "そして状態が、 一目で分かるようにします。 ガウラヴが選んだのは、 小さなエアシリンダー、 位置決め治具、 センサー一つでした。 それをどう安全にしますか？",
    },
    {
        "key": "p10", "num": 10, "title": "Design It Safe",
        "points": [("Find pinch points and stored energy", "挟まれ・押しつぶし・可動部"),
                   ("Guards and two-hand start", "ガードを付け"),
                   ("Safe stop, safe restart", "停止や空気切れの後は")],
        "example": "A two-hand start keeps both hands out of the press zone. Air pressure releases on stop.",
        "example_cue": "ガウラヴのプレスは両手起動で",
        "script": "挟まれ・押しつぶし・可動部、 残圧の危険を探します。 ガードを付け、 手が危険から離れる起動方法にします。 停止や空気切れの後は、 安全な状態に戻り、 "
                  "勝手に再起動してはいけません。 ガウラヴのプレスは両手起動で、 両手とも離れています。 停止すれば、 空気圧は抜けます。 あなたの治具は、 この試験に合格しますか？",
    },
    {
        "key": "p11", "num": 11, "title": "Gaurav's Press",
        "points": [("Nest locates the speaker", "治具がスピーカーを"),
                   ("Sensor confirms the grille is present", "センサーがグリルの有無と"),
                   ("Controlled force, OK or not-OK lamp", "決まった力で押し")],
        "example": "No grille, no press. Wrong position, no press. Seated: green lamp.",
        "example_cue": "グリルなし",
        "script": "彼が作ったものはこうです。 治具がスピーカーを、 毎回同じ位置に置きます。 センサーがグリルの有無と、 位置を確認します。 次にシリンダーが、 決まった力で押し、 "
                  "ランプが良否を示します。 グリルなし、 プレスなし。 位置違い、 プレスなし。 正しくはまれば、 緑のランプ。 作業者は置いて取るだけ、 残りはプレスがします。 "
                  "どれだけ速くなったでしょう？",
    },
    {
        "key": "p12", "num": 12, "title": "Count the Real Gain",
        "points": [("Cycle time: 28 s down to 22 s", "サイクルタイムは"),
                   ("Theoretical output: about 35 more an hour", "理論上一時間に約三十五台多く作れます"),
                   ("Include stops and recovery", "投入・取出し・チョコ停・詰まり")],
        "example": "Real-world check: two short jams a shift, one minute each. The gain held.",
        "example_cue": "ガウラヴは",
        "script": "サイクルタイムは、 二十八秒から二十二秒に下がりました。 理論上一時間に約三十五台多く作れます。 でも理論だけを信じてはいけません。 止まってばかりの速い工程は、 "
                  "ライン全体を遅くします。 投入・取出し・チョコ停・詰まり、 異常からの復旧も含めます。 ガウラヴは、 二週間の実生産を測りました。 短い詰まりは、 シフトに二回、 "
                  "各一分ほどでした。 効果は続きました。 でも費用に見合ったでしょうか？",
    },
    {
        "key": "p13", "num": 13, "title": "Cost and Payback",
        "points": [("Total cost of ownership", "総保有コストを数えます"),
                   ("Net benefit, validated", "検証できるものだけを数えます"),
                   ("Payback = investment ÷ monthly benefit", "回収期間は")],
        "example": "₹1.2 lakh invested ÷ ₹30,000 net benefit a month = 4-month payback.",
        "example_cue": "ガウラヴのプレスは",
        "script": "総保有コストを数えます。 設計・部品・設置・教育、 空気・予備品・保全です。 効果は手直しの減少や、 空いた工数など、 検証できるものだけを数えます。 回収期間は、 投資額を、 "
                  "月の純効果で割ったものです。 ガウラヴのプレスは、 一・二ラクルピーでした。 月に三万ルピー節約しました。 回収は四か月です。 どう動かし続けますか？",
    },
    {
        "key": "p14", "num": 14, "title": "Validate and Maintain",
        "points": [("Trial all models and shifts", "機種とシフトをまたいで試します"),
                   ("Preventive maintenance and spares", "保全計画"),
                   ("Clear fault codes and recovery", "分かりやすい異常コードで")],
        "example": "Loose grilles: 18 → 2 per 1,000. Wrist complaints: none in 60 days.",
        "example_cue": "緩いグリルは",
        "script": "完成と言う前に、 機種とシフトをまたいで試します。 安全・品質・速さ・信頼性、 異常からの戻しやすさを確認します。 保全計画、 重要予備品、 センサー点検を用意します。 "
                  "分かりやすい異常コードで、 技術者がすぐ直せるようにします。 緩いグリルは、 千台に十八台から二台に減りました。 六十日間、 手首の苦情はありません。 避けるべきミスは？",
    },
    {
        "key": "p15", "num": 15, "title": "Mistakes and Your Next Step",
        "points": [("Automating a process you don't understand", "理解していない工程を"),
                   ("Choosing technology first", "技術を選ぶこと"),
                   ("Forgetting maintenance and spares", "保全・予備品・復旧を忘れること")],
        "example": "Gaurav's press now runs on three lines, copied after checking each one fits.",
        "example_cue": "ガウラヴのプレスは今",
        "script": "よくあるミスに注意します。 理解していない工程を、 自動化すること。 問題を決める前に、 技術を選ぶこと。 保全・予備品・復旧を忘れること。 検証していない、 "
                  "理論上の節約を言うこと。 作業者の声を無視すること。 そして後で標準を更新しないこと。 ガウラヴのプレスは今、 三つのラインで動いています。 合うと確かめてから展開しました。 "
                  "最初に見る繰り返し作業は、 どれですか？",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Simple devices", "icon": "gear", "with": 0},
        {"label": "Less repetition, fewer errors", "icon": "check", "with": 1},
        {"label": "No full robot line", "icon": "scale", "tone": "good", "with": 2}],
        "then": {"type": "stat", "value": 400, "icon": "hand", "label": "mallet taps an hour",
                 "unit": "per operator", "with": "example"}},
    "p02": {"type": "icons", "items": [
        {"label": "Need, not complexity", "icon": "key", "with": 0},
        {"label": "Simplify first", "icon": "shape", "with": 1},
        {"label": "People in the loop", "icon": "person", "with": 2},
        {"label": "Measure, maintain", "icon": "wrench", "tone": "good", "with": 3}]},
    "p03": {"type": "icons", "items": [
        {"label": "Repetitive", "icon": "sequence", "with": 0},
        {"label": "Ergonomic risk", "icon": "warning", "with": 1},
        {"label": "Missed steps", "icon": "cross", "with": 2},
        {"label": "Bottleneck", "icon": "clock", "with": 3}]},
    "p04": {"type": "flow", "items": [
        {"label": "Safety gate first", "icon": "shield", "tone": "good", "with": 0},
        {"label": "Guards, e-stops, risk review", "icon": "lock", "with": 1},
        {"label": "Signed before it runs", "icon": "clipboard", "with": "example"}]},
    "p05": {"type": "ladder", "top": "AUTOMATIC", "bottom": "MANUAL", "items": [
        {"label": "Sensors and simple controls", "icon": "sensor", "with": 2},
        {"label": "Pneumatic assist", "icon": "gear", "with": 1},
        {"label": "Mechanical assist", "icon": "shape", "with": 0},
        {"label": "Manual", "icon": "hand", "with": 3}]},
    "p06": {"type": "steps", "items": [
        {"label": "Observe, measure", "with": 0}, {"label": "Simplify, define", "with": 1},
        {"label": "Concept, risk, prototype", "with": 2}, {"label": "Validate, standardize, copy", "with": 3}]},
    "p07": {"type": "steps", "items": [
        {"label": "Eliminate", "with": 0}, {"label": "Combine", "with": 0},
        {"label": "Rearrange", "with": 0}, {"label": "Simplify", "with": 0},
        {"label": "Then automate", "with": 1}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Re-tap every grille", "sub": "Eliminated", "icon": "cross", "tone": "bad", "with": "example"},
            {"label": "Press confirms seating", "sub": "Built in", "icon": "check", "tone": "good", "with": "example"}]}},
    "p08": {"type": "flow", "items": [
        {"label": "Same motion every cycle", "icon": "hand", "tone": "bad", "with": 0},
        {"label": "Uneven force", "icon": "scale", "tone": "bad", "with": 1},
        {"label": "Wrist strain", "icon": "warning", "tone": "bad", "with": 2}],
        "then": {"type": "stat", "value": 18, "icon": "wave", "label": "loose grilles per 1,000",
                 "unit": "found at the rattle test", "with": "example"}},
    "p09": {"type": "icons", "items": [
        {"label": "Air cylinder", "icon": "gear", "with": "example"},
        {"label": "Locating nest", "icon": "shape", "with": "example"},
        {"label": "Presence sensor", "icon": "sensor", "with": "example"}]},
    "p10": {"type": "icons", "items": [
        {"label": "Pinch points", "icon": "warning", "tone": "bad", "with": 0},
        {"label": "Two-hand start", "icon": "hand", "with": 1},
        {"label": "Air released on stop", "icon": "lock", "tone": "good", "with": 2}]},
    "p11": {"type": "flow", "items": [
        {"label": "Nest locates", "icon": "shape", "with": 0},
        {"label": "Sensor confirms", "icon": "sensor", "with": 1},
        {"label": "Controlled press", "icon": "gear", "with": 2},
        {"label": "Green: seated", "icon": "check", "tone": "good", "with": "example"}]},
    "p12": {"type": "compare", "before": {"label": "Mallet", "value": 28}, "after": {"label": "Press", "value": 22},
            "suffix": " s", "unit": "cycle time per speaker", "note": "About 35 more an hour, in theory", "with": 0},
    "p13": {"type": "bars", "label": "", "note": "Savings so far, ₹ thousand: paid back in month 4", "with": "example", "items": [
        {"label": "Month 1", "value": 30, "with": "example"},
        {"label": "Month 2", "value": 60, "with": "example"},
        {"label": "Month 3", "value": 90, "with": "example"},
        {"label": "Month 4", "value": 120, "tone": "good", "with": "example"}]},
    "p14": {"type": "compare", "before": {"label": "Mallet", "value": 18}, "after": {"label": "Press", "value": 2},
            "unit": "loose grilles per 1,000 speakers", "note": "No wrist complaints in 60 days", "with": "example"},
    "p15": {"type": "icons", "items": [
        {"label": "Automating the unknown", "icon": "cross", "tone": "bad", "with": 0},
        {"label": "Technology first", "icon": "gear", "tone": "bad", "with": 1},
        {"label": "No spares, no PM", "icon": "wrench", "tone": "bad", "with": 2},
        {"label": "Copied to 3 lines", "icon": "check", "tone": "good", "with": "example"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "Before adding any automation to a manual step, what should you do first?",
        "options": ["Buy the fastest machine available",
                    "Simplify it with ECRS, and eliminate waste",
                    "Ask operators to work faster"],
        "correct": 1,
        "explanation": "Simplify first: eliminate, combine, rearrange and simplify. Automated waste is still "
                       "waste, just faster and harder to change.",
        "q_script": "確認です。 手作業を自動化する前に、 まず何をすべきでしょう？ 少し考えてください。",
        "a_script": "ECRSで単純化し、 ムダをなくします。 自動化したムダもムダです。 速く変えにくくなるだけです。",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "A new LCA station saves 6 seconds on paper, but jams ten times a shift. What should the "
                    "team do?",
        "options": ["Roll it out: the cycle time is better",
                    "Measure real output with the stops, and fix reliability first",
                    "Remove the sensor so it jams less"],
        "correct": 1,
        "explanation": "Theoretical cycle time isn't real capacity. Include jams and recovery, fix reliability, "
                       "and only then roll it out. Removing a sensor would weaken quality control.",
        "q_script": "もう一問、 今度は事例です。 新しい工程は、 計算上六秒短縮します。 でもシフトに十回詰まります。 チームはどうすべきでしょう？ 考えてみてください。",
        "a_script": "停止も含めて実際の出来高を測り、 まず信頼性を直します。 理論は能力ではありません。 センサーを外せば、 品質が弱まるだけです。",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
