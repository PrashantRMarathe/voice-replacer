"""muda_mura_muri in Japanese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Japanese neural female voice (ja-JP-NanamiNeural).

  bash tools/build_hindi.sh muda_mura_muri_ja --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "mm_ja"
NAME = "muda_mura_muri_ja"
LANG = "ja"
VOICE = "ja-JP-NanamiNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Japanese script for the voice. Longest first.
SPOKEN = {
    "Next Inspection": "次工程検査",
    "Poka Yoke": "ポカヨケ",
    "TIMWOODS": "ティムウッズ",
    "Heijunka": "平準化",
    "Gemba": "現場",
    "CCTV": "CCTV",
    "SMED": "シングル段取り",
    "TAKT": "タクト",
    "Muda": "ムダ",
    "Mura": "ムラ",
    "Muri": "ムリ",
    "TPM": "TPM",
    "WIP": "WIP",
    "3M": "3M",
    "5S": "5S",
    "M": "M",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "六時です。 シフト終了まで一時間、 サンジェイのラインは、 監視カメラ四十台の遅れです。 皆が急いでいます。 検査工程でミスが積み上がります。 明日も同じことが起きます。 "
    "よくある話ですね。 このレッスンでは、 リーンの3M、 ムダ・ムラ・ムリを学びます。 三つが互いを強め合う仕組みを見ます。 監視カメララインの監督者、 サンジェイが、 "
    "その悪循環を断つ様子を追います。"
)
OUTRO_SCRIPT = (
    "覚えておくことは三つです。 ムダは浪費、 ムラはばらつき、 ムリは過負荷です。 互いを生み合うので、 まとめて改善します。 目標は安定した流れです。 "
    "人が速く働くことではありません。 今週のアクションです。 製品一つを、 ラインで最初から最後まで追い、 Mごとに一つずつ、 例に札を付けます。 このレッスン、 "
    "お疲れさまでした。 次は次工程検査を学びます。 自分の後の工程を守る方法です。"
)

# One story thread: Sanjay's CCTV camera assembly line. Big work-order releases,
# WIP waves before test, walking for parts, end-of-shift rush and overtime.
# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "Meet the 3M",
        "points": [("Muda: waste — no value for the customer", "ムダは浪費"),
                   ("Mura: unevenness — load swings up and down", "ムラはばらつき"),
                   ("Muri: overburden — beyond safe capacity", "ムリは過負荷")],
        "example": "Sanjay's line, in one hour: operators wait for kits (Muda), output swings (Mura), then "
                   "everyone rushes (Muri).",
        "example_cue": "サンジェイのラインでは",
        "script": "核心はこうです。 リーンは、 良い流れの三つの敵を探します。 ムダは浪費、 お客様に価値を生まない作業です。 ムラはばらつき、 上下に揺れる負荷です。 ムリは過負荷、 "
                  "人や設備に、 安全な限度以上を求めることです。 サンジェイのラインでは、 一時間で三つすべてが見えます。 作業者は部品キットを待ち、 出来高は揺れ、 そして皆が急ぎます。 "
                  "どれから先に攻めるべきでしょう？",
    },
    {
        "key": "p02", "num": 2, "title": "How the 3M Connect",
        "points": [("You can't fix them one at a time", "一つずつは直せません"),
                   ("Mura creates Muri, Muri creates Muda", "ムラはよくムリを生み"),
                   ("Chase only the waste and it comes back", "ムダだけを追えば")],
        "example": "Monday's huge batch (Mura) → operators and tester rushed (Muri) → defects, rework, "
                   "overtime (Muda).",
        "example_cue": "サンジェイの計画担当は",
        "script": "意外な点があります。 一つずつは直せません。 ムラはよくムリを生み、 ムリはムダを生みます。 サンジェイの計画担当は、 月曜の朝に大ロットを出しました。 それがムラです。 "
                  "遅れを取り戻そうと、 作業者は急ぎ、 検査機は休みなく動きました。 それがムリです。 そして不良と手直しと残業が出ました。 それがムダです。 ムダだけを追えば、 "
                  "すぐに戻ってきます。 では一つずつ、 ムダから詳しく見ましょう。",
    },
    {
        "key": "p03", "num": 3, "title": "Muda: The Value Test",
        "points": [("Does it change the product the customer needs?", "この工程は"),
                   ("Is it done right the first time?", "最初から正しくできていますか"),
                   ("Would the customer pay for it?", "お客様は喜んでお金を払いますか"),
                   ("If not — challenge it", "答えがノーなら")],
        "example": "Fitting the lens adds value. Walking to fetch labels, waiting for a kit and testing "
                   "twice do not.",
        "example_cue": "サンジェイのラインでは",
        "script": "ムダはどう見つけるのでしょう？ 簡単な価値テストを使います。 この工程は、 お客様が必要とする形に製品を変えますか？ 最初から正しくできていますか？ "
                  "お客様は喜んでお金を払いますか？ 答えがノーなら、 疑ってください。 サンジェイのラインでは、 レンズ取り付けは価値を生みます。 ラベルを取りに歩くのは違います。 "
                  "キット待ちも、 カメラの二度検査も同じです。 でもテストに落ちた工程は、 全部なくせるでしょうか？",
    },
    {
        "key": "p04", "num": 4, "title": "Necessary vs Pure Waste",
        "points": [("Type 1: needed today — simplify it", "価値を生まなくても"),
                   ("Type 2: pure waste — remove it", "第二種は純粋なムダです"),
                   ("Never call a person waste", "人をムダと呼んではいけません")],
        "example": "Type 1: a required safety check. Type 2: typing the same serial into two systems.",
        "example_cue": "必須の安全確認がその例です",
        "script": "いつもではありません。 価値を生まなくても、 今は必要な工程もあります。 必須の安全確認がその例です。 これが第一種のムダです。 簡素化するか、 不要になる設計にします。 "
                  "第二種は純粋なムダです。 同じ番号を、 二つのシステムに打つような作業です。 なくします。 そして守るべきルールです。 人をムダと呼んではいけません。 ムダは工程にあります。 "
                  "仕事を楽に、 安全にするのが役目です。 ではムダはどんな姿でしょう？",
    },
    {
        "key": "p05", "num": 5, "title": "The 8 Wastes: TIMWOODS",
        "points": [("Transport · Inventory · Motion · Waiting", "運搬・在庫・動作・手待ち"),
                   ("Overproduction · Over-processing", "つくりすぎと加工しすぎ"),
                   ("Defects · unused Skills", "不良と活かされない能力"),
                   ("Waste walk: follow one product", "サンジェイはムダを探して歩きました")],
        "example": "Sanjay's waste walk: 3 kit waits in 2 hours, long walks for labels, a wall of WIP before "
                   "test.",
        "example_cue": "二時間でキット待ちが三回",
        "script": "八つのムダは、 一語で覚えます。 ティムウッズです。 運搬・在庫・動作・手待ち。 つくりすぎと加工しすぎ。 不良と活かされない能力。 サンジェイはムダを探して歩きました。 "
                  "カメラ一台を、 キット準備から梱包まで追い、 見たことを書き留めました。 二時間でキット待ちが三回。 ラベルを取りに長い歩行。 そして検査前に、 仕掛品の壁。 "
                  "あなたのラインで最初に見つかるのは、 八つのうちどれでしょう？",
    },
    {
        "key": "p06", "num": 6, "title": "Mura: Unevenness",
        "points": [("Big batches, then nothing", "大ロットが来て"),
                   ("材料は来たり来なかったり", "材料は来たり来なかったり"),
                   ("Same job, different methods", "二人の作業者が"),
                   ("Averages hide the peaks and valleys", "平均は問題なく見えます")],
        "example": "Sanjay's hourly board: 60, then 105, then 70. The average looks fine; the line doesn't.",
        "example_cue": "サンジェイの時間別ボードを見てください",
        "script": "次はムラです。 需要や負荷、 流れのばらつきです。 大ロットが来て、 その後は何もない。 材料は来たり来なかったり。 二人の作業者が、 同じ仕事を違うやり方でします。 "
                  "サンジェイの時間別ボードを見てください。 六十から百五、 そして七十。 平均は問題なく見えます。 でもラインは平均では動きません。 山と谷で動いています。 そして山は、 "
                  "誰かに負担をかけます。 誰が払うと思いますか？",
    },
    {
        "key": "p07", "num": 7, "title": "Muri: Overburden",
        "points": [("People: lifting, reaches, alarms, too little training", "人にとっては"),
                   ("Machines: past rated load, skipped maintenance", "設備にとっては"),
                   ("Leads to fatigue, errors, breakdowns", "ムリは疲労やミス")],
        "example": "An operator reaches above shoulder height 120 times an hour; the tester runs through "
                   "every break.",
        "example_cue": "サンジェイの作業者の一人は",
        "script": "払うのは人と設備です。 それがムリ、 過負荷です。 人にとっては、 重い物の持ち上げ、 無理な姿勢、 多すぎる警報、 足りない訓練です。 設備にとっては、 定格を超えた運転、 "
                  "出来高のための保全の省略です。 サンジェイの作業者の一人は、 一時間に百二十回、 肩より上に手を伸ばします。 検査機は休憩中も止まりません。 ムリは疲労やミス、 "
                  "故障につながります。 三つはどう結びつくのでしょう？",
    },
    {
        "key": "p08", "num": 8, "title": "When All Three Collide",
        "points": [("4 hours of demand in one release", "四時間分の需要が"),
                   ("Stations built ahead — WIP piled up", "前の工程は先に作り"),
                   ("Test became the bottleneck", "検査がボトルネックになりました"),
                   ("Overtime, rushing, defects, rework", "監督者は人と残業を足しました")],
        "example": "Looked like 'low test capacity'. Really: uneven release (Mura) + rushing (Muri) + rework "
                   "(Muda).",
        "example_cue": "検査能力の問題に見えました",
        "script": "月曜に起きたことです。 四時間分の需要が、 一度に出されました。 前の工程は先に作り、 仕掛品が積み上がりました。 検査がボトルネックになりました。 "
                  "監督者は人と残業を足しました。 作業者は急ぎ、 不良が増え、 手直しで検査はさらに詰まりました。 検査能力の問題に見えました。 でもこの話には、 三つのMがすべてあります。 "
                  "自分のラインではどう見つけますか？",
    },
    {
        "key": "p09", "num": 9, "title": "Finding 3M at the Gemba",
        "points": [("Watch before you change anything", "何かを変える前に観察します"),
                   ("Record times, waits, walks, WIP, rework", "サイクルタイムを記録します"),
                   ("Ask operators what's hard", "それから作業者に聞きます"),
                   ("Check the data before choosing a fix", "そしてデータを確かめてから")],
        "example": "Sanjay tagged each finding Muda, Mura or Muri. A 20-minute kit wait got two tags: waste "
                   "and unevenness.",
        "example_cue": "サンジェイは見つけたことすべてに",
        "script": "現場に行き、 何かを変える前に観察します。 製品群を一つ追います。 サイクルタイムを記録します。 手待ちや歩行、 仕掛品や手直しも。 それから作業者に聞きます。 "
                  "きつく不安定で危険な作業は何か。 たいてい知っています。 サンジェイは見つけたことすべてに、 ムダ・ムラ・ムリの札を付けました。 札が二つのものもあります。 "
                  "二十分のキット待ちは、 ムダでもムラでもあります。 そしてデータを確かめてから、 対策を選びます。",
    },
    {
        "key": "p10", "num": 10, "title": "Tools to Remove Muda",
        "points": [("5S: less searching and walking", "5Sは探す手間と歩行を減らします"),
                   ("Standard work: the best, safest method", "標準作業は"),
                   ("Poka Yoke: stop errors at the source", "ポカヨケは"),
                   ("SMED and TPM: changeovers, reliability", "シングル段取りは"),
                   ("Root cause analysis: no repeat defects", "根本原因分析は"),
                   ("Don't automate a waste", "ムダを自動化してはいけません")],
        "example": "Labels and screws moved to racks at each station: walking dropped from 40 m to 8 m.",
        "example_cue": "サンジェイはラベルとネジを",
        "script": "ムダ取りを始めます。 5Sは探す手間と歩行を減らします。 標準作業は、 最善で安全な方法を決めます。 ポカヨケは、 ミスを発生源で止めます。 シングル段取りは、 "
                  "段取り時間を減らし、 TPMは設備の信頼性を保ちます。 根本原因分析は、 再発を止めます。 サンジェイはラベルとネジを、 各工程の棚に移しました。 "
                  "歩行は四十メートルから八メートルに。 ただし注意です。 ムダを自動化してはいけません。 速くなるだけです。",
    },
    {
        "key": "p11", "num": 11, "title": "Tools to Level Mura",
        "points": [("Heijunka: level volume and mix", "平準化は"),
                   ("TAKT links your pace to demand", "タクトタイムは"),
                   ("Release every pitch, not in waves", "ピッチごとに仕事を出します"),
                   ("Pull and first-in, first-out lanes", "後工程引きの合図と")],
        "example": "TAKT = 27,000 s ÷ 450 cameras = one camera every 60 seconds.",
        "example_cue": "サンジェイのシフトの稼働時間は",
        "script": "次は流れを平らにします。 平準化は、 量と品種の両方をならします。 タクトタイムは、 ペースを顧客需要に結びつけます。 サンジェイのシフトの稼働時間は、 二万七千秒です。 "
                  "お客様の必要数は、 カメラ四百五十台。 つまり六十秒に一台です。 だから今は、 波ではなく、 ピッチごとに仕事を出します。 後工程引きの合図と、 先入れ先出しレーンが、 "
                  "流れを安定させます。 タクトはリズムであって、 ムチではありません。 では人をどう守るのでしょう？",
    },
    {
        "key": "p12", "num": 12, "title": "Tools to Relieve Muri",
        "points": [("Balance each station to TAKT", "各工程をタクトに合わせます"),
                   ("Reaches and lifts in a safe zone", "手を伸ばす範囲と持ち上げは"),
                   ("Fixtures where hands hold parts", "治具を付けます"),
                   ("Respect machine limits and maintenance", "設備の限界を守り")],
        "example": "A fixture now holds the camera during screwing; the high bin moved down into easy reach.",
        "example_cue": "サンジェイはネジ締め中に",
        "script": "仕事を人と設備に合わせて設計します。 各工程をタクトに合わせます。 実際のサイクルタイムを使います。 手を伸ばす範囲と持ち上げは、 安全な範囲に収めます。 "
                  "手で部品を押さえている所には、 治具を付けます。 設備の限界を守り、 出来高のために保全を省かないこと。 サンジェイはネジ締め中に、 カメラを押さえる治具を付けました。 "
                  "高い位置の部品箱は、 手の届く所に下げました。 稼働率百パーセントの計画は禁物です。 では全体をどうまとめますか？",
    },
    {
        "key": "p13", "num": 13, "title": "An 8-Step 3M Method",
        "points": [("Define, then observe at the gemba", "問題を定義し"),
                   ("Classify into the three Ms", "見たものを"),
                   ("Measure a baseline, find root causes", "基準値を測り"),
                   ("Test small changes with PDCA", "小さな変更を"),
                   ("Standardize, keep auditing", "うまくいったら新しい標準にし")],
        "example": "Sanjay's baseline: hourly output swinging widely, 2.5 hours of overtime a day.",
        "example_cue": "サンジェイの基準は明確でした",
        "script": "シンプルな八ステップの手法を使います。 問題を定義し、 現場で観察します。 見たものを、 三つのMに分類します。 基準値を測り、 根本原因を見つけます。 小さな変更を、 "
                  "計画・実行・評価・改善で試します。 うまくいったら新しい標準にし、 監査を続けます。 サンジェイの基準は明確でした。 時間ごとの出来高は大きく揺れ、 残業は一日二時間半でした。 "
                  "では彼の結果を見ましょう。",
    },
    {
        "key": "p14", "num": 14, "title": "Case Study: CCTV Line",
        "points": [("Smaller, steady releases + first-in, first-out lane", "小さく安定した投入と"),
                   ("Parts and labels at the point of use", "部品とラベルは使う場所に"),
                   ("Release matched to test capacity", "検査能力に合わせた仕事の投入"),
                   ("Hourly board, problems raised early", "そして時間別ボードで")],
        "example": "After 6 weeks: hourly swing almost gone, overtime close to zero, first pass yield up to "
                   "98%.",
        "example_cue": "六週間後",
        "script": "サンジェイが変えたことです。 小さく安定した投入と、 検査前の先入れ先出しレーン。 部品とラベルは使う場所に。 検査能力に合わせた仕事の投入。 そして時間別ボードで、 "
                  "問題を六時ではなく早めに上げます。 六週間後、 時間ごとの揺れはほぼ消えました。 残業はほぼゼロに。 直行率は九十八パーセントに上がりました。 "
                  "彼は誰にも速く働けとは言っていません。 では続くことをどう証明しますか？",
    },
    {
        "key": "p15", "num": 15, "title": "KPIs & Sustaining",
        "points": [("Flow: lead time, WIP", "流れには"),
                   ("Mura: hourly output range", "ムラには"),
                   ("Quality: FPY, rework", "品質には"),
                   ("Muri: overtime, ergonomic risk", "ムリには")],
        "example": "Units per hour up, but quality down and overtime up? You've only moved the loss.",
        "example_cue": "時間当たり台数が上がっても",
        "script": "出来高だけでなく、 三つのMすべてを測ります。 流れには、 リードタイムと仕掛品を追います。 ムラには、 平均だけでなく、 時間ごとの出来高の幅を追います。 品質には、 "
                  "直行率と手直しを追います。 ムリには、 残業と人間工学的リスクを見ます。 そして一つの数字だけを追わないこと。 時間当たり台数が上がっても、 品質が落ち、 残業が増えたら、 "
                  "損失を移しただけです。 毎週現場で見直し続けてください。",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Muda", "sub": "Waste: waiting for kits", "icon": "trash", "tone": "bad"},
        {"label": "Mura", "sub": "Unevenness: output swings", "icon": "wave", "tone": "bad"},
        {"label": "Muri", "sub": "Overburden: everyone rushes", "icon": "weight", "tone": "bad"}]},
    "p02": {"type": "flow", "items": [
        {"label": "Mura", "sub": "A huge Monday batch", "icon": "wave", "tone": "bad", "with": 1},
        {"label": "Muri", "sub": "Rushing; the tester never rests", "icon": "weight", "tone": "bad", "with": "example"},
        {"label": "Muda", "sub": "Defects, rework, overtime", "icon": "trash", "tone": "bad", "with": "example"}]},
    "p03": {"type": "versus", "items": [
        {"label": "Walking for labels", "sub": "No value (nor waiting, testing twice)", "icon": "walk", "with": "example"},
        {"label": "Fitting the lens", "sub": "Adds value", "icon": "camera", "with": "example"}]},
    "p04": {"type": "icons", "items": [
        {"label": "Type 1: simplify", "sub": "A required safety check", "icon": "shield"},
        {"label": "Type 2: remove", "sub": "One serial typed twice", "icon": "cross", "tone": "bad"},
        {"label": "People are never waste", "sub": "Waste lives in the process", "icon": "person", "tone": "good"}]},
    "p05": {"type": "steps", "items": [
        {"label": "Transport", "sub": "T", "with": 0}, {"label": "Inventory", "sub": "I", "with": 0},
        {"label": "Motion", "sub": "M", "with": 0}, {"label": "Waiting", "sub": "W", "with": 0},
        {"label": "Overproduction", "sub": "O", "with": 1}, {"label": "Over-processing", "sub": "O", "with": 1},
        {"label": "Defects", "sub": "D", "with": 2}, {"label": "Unused skills", "sub": "S", "with": 2}]},
    "p06": {"type": "bars", "label": "Average", "note": "looks fine, hides the swings", "unit": "Sanjay's hourly board: cameras per hour", "items": [
        {"label": "Hour 1", "value": 60, "with": "example"},
        {"label": "Hour 2", "value": 105, "tone": "bad", "with": "example"},
        {"label": "Hour 3", "value": 70, "with": "example"}]},
    "p07": {"type": "icons", "items": [
        {"label": "People", "sub": "Lifting, reaches, alarms", "icon": "person", "tone": "bad", "with": 0},
        {"label": "Machines", "sub": "Past rated load", "icon": "gear", "tone": "bad", "with": 1}],
        "then": {"type": "stat", "value": 120, "icon": "hand", "label": "reaches above shoulder height",
                 "unit": "every hour, for one operator", "with": "example"}},
    "p08": {"type": "flow", "items": [
        {"label": "4 hours of demand at once", "icon": "wave", "tone": "bad"},
        {"label": "WIP piles up", "icon": "stack", "tone": "bad"},
        {"label": "Test becomes the bottleneck", "icon": "test", "tone": "bad"},
        {"label": "Overtime, rushing, rework", "icon": "clock", "tone": "bad"}]},
    "p09": {"type": "icons", "items": [
        {"label": "Watch first", "icon": "search"}, {"label": "Record it", "icon": "clipboard"},
        {"label": "Ask operators", "icon": "person"}, {"label": "Check the data", "icon": "chartUp"}]},
    "p10": {"type": "icons", "items": [
        {"label": "5S", "icon": "tray", "with": 0}, {"label": "Standard work", "icon": "clipboard", "with": 1},
        {"label": "Poka Yoke", "icon": "key", "with": 2}, {"label": "SMED + TPM", "icon": "wrench", "with": 3},
        {"label": "Root cause", "icon": "search", "with": 4}],
        "then": {"type": "compare", "before": {"label": "Before", "value": 40}, "after": {"label": "After", "value": 8},
                 "suffix": " m", "unit": "walking per camera", "note": "80% less walking", "with": "example"}},
    "p11": {"type": "icons", "items": [
        {"label": "Heijunka", "sub": "Level volume and mix", "icon": "sequence", "with": 0},
        {"label": "TAKT", "sub": "Pace set by demand", "icon": "clock", "with": 1}],
        "then": {"type": "stat", "value": 60, "suffix": " s", "icon": "camera", "label": "one camera every 60 seconds",
                 "unit": "27,000 s of work time ÷ 450 cameras", "with": "example"}},
    "p12": {"type": "icons", "items": [
        {"label": "Balance to TAKT", "icon": "scale"}, {"label": "Safe reach zone", "icon": "person"},
        {"label": "Fixtures and jigs", "icon": "wrench"}, {"label": "Machine limits", "icon": "gear"}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Hands hold the camera", "sub": "High bin above the shoulder", "icon": "hand"},
            {"label": "A fixture holds it", "sub": "Bin moved into easy reach", "icon": "wrench"}]}},
    "p13": {"type": "steps", "items": [
        {"label": "Define", "with": 0}, {"label": "Observe", "with": 0}, {"label": "Classify 3M", "with": 1},
        {"label": "Measure", "with": 2}, {"label": "Find causes", "with": 2}, {"label": "Test (PDCA)", "with": 3},
        {"label": "Standardize", "with": 4}, {"label": "Audit", "with": 4}]},
    "p14": {"type": "flow", "items": [
        {"label": "Small, steady releases", "icon": "sequence", "tone": "good"},
        {"label": "Parts at point of use", "icon": "tray", "tone": "good"},
        {"label": "Release = test capacity", "icon": "test", "tone": "good"},
        {"label": "Hourly board", "icon": "chartUp", "tone": "good"}],
        "then": {"type": "stat", "value": 98, "suffix": "%", "icon": "check", "label": "first pass yield after 6 weeks",
                 "unit": "Overtime close to zero. Nobody worked faster.", "with": "example"}},
    "p15": {"type": "icons", "items": [
        {"label": "Flow", "sub": "Lead time, WIP", "icon": "clock"},
        {"label": "Mura", "sub": "Hourly range", "icon": "wave"},
        {"label": "Quality", "sub": "FPY, rework", "icon": "check"},
        {"label": "Muri", "sub": "Overtime, ergonomics", "icon": "weight"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p07",
        "question": "Hourly output on a line reads 60, 105, 70, 110. Which M does this show most clearly?",
        "options": ["Muda — waste", "Mura — unevenness", "Muri — overburden"],
        "correct": 1,
        "explanation": "Output swinging hour to hour is Mura: unevenness in load and flow. Left alone, it "
                       "usually creates Muri (rushing) and then Muda (defects, overtime).",
        "q_script": "簡単なチェックです。 あるラインの時間ごとの出来高が、 六十から百十の間で揺れ続けています。 それが最もよく示すのはどのMでしょう？ 少し考えてみてください。",
        "a_script": "答えはムラ、 ばらつきです。 負荷が時間ごとに揺れています。 放っておくと、 たいてい急ぎが生まれ、 次にムダが生まれます。",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "A supervisor hits the daily plan by adding two hours of overtime every day. What should "
                    "the team do FIRST?",
        "options": ["Ask operators to work faster", "Add more overtime to build a buffer",
                    "Observe the flow and find the Mura and Muri behind the shortfall",
                    "Buy another tester"],
        "correct": 2,
        "explanation": "Overtime hides the problem. Go to the gemba and find the unevenness and overburden "
                       "causing the loss, then level and rebalance. Speed-ups, buffers or new machines just move "
                       "the loss.",
        "q_script": "もう一問、 今度は事例です。 ある監督者は、 毎日二時間の残業で計画を達成しています。 チームはまず何をすべきでしょう？ 考えてみてください。",
        "a_script": "まず流れを観察しに行きます。 不足の裏にあるムラとムリを見つけ、 負荷をならし、 配分し直します。 残業は問題を隠すだけです。",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
