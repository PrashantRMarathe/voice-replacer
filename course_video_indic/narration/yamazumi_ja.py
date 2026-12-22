"""yamazumi in Japanese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Japanese neural female voice (ja-JP-NanamiNeural).

  bash tools/build_hindi.sh yamazumi_ja --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "yz_ja"
NAME = "yamazumi_ja"
LANG = "ja"
VOICE = "ja-JP-NanamiNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Japanese script for the voice. Longest first.
SPOKEN = {
    "Zero Defects": "ゼロディフェクト",
    "Yamazumi": "山積み",
    "Heijunka": "平準化",
    "Gemba": "現場",
    "TAKT": "タクト",
    "ECRS": "ECRS",
    "SMED": "シングル段取り",
    "ESD": "ESD",
    "SOP": "SOP",
    "A": "A",
    "B": "B",
    "C": "C",
    "D": "D",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "ミーラのセットトップボックスのセルは、 毎日午後に遅れます。 三人が待ち、 一人はねじ締めに追われています。 怠けている人はいません。 積み方が偏っているだけです。 "
    "このレッスンでは、 山積みを学びます。 仕事の溜まる場所を示す、 シンプルな図です。 ミーラが実データで、 ラインを再配分する様子も見ます。"
)
OUTRO_SCRIPT = (
    "覚えておきたいことは三つです。 最良時ではなく、 実際の作業を測ること。 タクトに対して積み上げ、 溜まる場所を見ること。 そして慎重に再配分し、 "
    "安全や品質を犠牲にしないこと。 今週の行動です。 自分のラインの一つの工程を測り、 タクトと比べた棒を描いてください。 よく頑張りました。 次は最後のレッスン、 "
    "ゼロディフェクトを学びます。"
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Yamazumi Is",
        "points": [("A stacked bar chart of work per station", "各工程の作業を積み上げた"),
                   ("Japanese: 'piling up'", "この言葉は"),
                   ("Each bar: one operator's tasks", "各棒には作業者一人の作業を"),
                   ("Above the TAKT line = can't keep up", "線を超える棒は")],
        "example": "Meera's set-top box cell: four operators, four stacked bars, one TAKT line.",
        "example_cue": "これがミーラのセルで",
        "script": "では山積みとは、 何でしょう？ 各工程の作業を積み上げた、 棒グラフです。 この言葉は、 積み上げるという意味です。 各棒には作業者一人の作業を、 秒で積みます。 "
                  "横線はタクトタイム、 お客様が必要とするペースです。 線を超える棒は、 追いつけません。 時間観測を、 バランス調整の対話に変えます。 これがミーラのセルで、 "
                  "作業者は四人です。 もう問題が見えますか？",
    },
    {
        "key": "p02", "num": 2, "title": "Purpose & Benefits",
        "points": [("Imbalance, waiting, overload at a glance", "偏りや待ちや過負荷が"),
                   ("Objective basis for staffing", "人員配置の"),
                   ("Shows where cross-training helps", "多能工化が役立つ場所も"),
                   ("Never replaces engineering checks", "ただし山積みは")],
        "example": "One operator waits while another fights a long screw-fastening job — moving one small "
                   "task could smooth the flow.",
        "example_cue": "ミーラのセルでは",
        "script": "なぜ使うのでしょう？ 図で問題が見えるからです。 偏りや待ちや過負荷が、 一目でわかります。 人員配置の、 客観的な根拠になります。 勘ではありません。 "
                  "多能工化が役立つ場所も、 わかります。 ミーラのセルでは、 一人が待つ間に、 別の一人が長いねじ締めと格闘しています。 小さな作業を一つ動かせば、 流れが整うかもしれません。 "
                  "ただし山積みは、 技術検討の代わりにはなりません。 最初に必要なのは、 三つの重要な時間です。",
    },
    {
        "key": "p03", "num": 3, "title": "TAKT, Cycle & Work Content",
        "points": [("TAKT: net time ÷ good units needed", "正味の稼働時間を"),
                   ("Cycle time: how often a unit leaves", "サイクルタイムは"),
                   ("Work content: sum of manual tasks", "作業内容は"),
                   ("Keep machine time separate", "機械時間は分けておきます")],
        "example": "420 net minutes ÷ 840 units = TAKT of 30 seconds. Station B needs 35.",
        "example_cue": "ミーラの正味時間は四百二十分です",
        "script": "まずタクトタイムです。 正味の稼働時間を、 お客様が必要な良品数で割ったものです。 サイクルタイムは、 実際に一台が工程を出る間隔です。 作業内容は、 "
                  "一台分の手作業の合計です。 機械時間は分けておきます。 ミーラの正味時間は四百二十分です。 需要は八百四十台です。 タクトは三十秒です。 B工程は三十五秒かかります。 "
                  "一人で追いつけるでしょうか？",
    },
    {
        "key": "p04", "num": 4, "title": "Chart Structure",
        "points": [("One bar per operator or station", "作業者または工程ごとに"),
                   ("Seconds up the side, TAKT line across", "縦軸は秒です"),
                   ("Each block = a task, in order", "色付きの各ブロックが作業で"),
                   ("Colors show task types, not scores", "色は作業の種類を示し")],
        "example": "Station A stacks to 22 seconds; Station B reaches 35, well above the line.",
        "example_cue": "ミーラの図では",
        "script": "それでは図を作りましょう。 作業者または工程ごとに、 縦の棒を一本描きます。 縦軸は秒です。 横線がタクトです。 色付きの各ブロックが作業で、 標準作業の順に積みます。 "
                  "色は作業の種類を示し、 成績評価ではありません。 どの棒にも、 サンプルとシフトを書きます。 ミーラの図では、 A工程は二十二秒です。 B工程は三十五秒で、 "
                  "線を大きく超えます。 この数字は、 どこから来るのでしょう？",
    },
    {
        "key": "p05", "num": 5, "title": "Reliable Time Study",
        "points": [("Define where each task starts and ends", "各作業の始まりと終わりを"),
                   ("Many cycles, across shifts", "何サイクルも観察します"),
                   ("Capture walking, stops, changeovers", "歩行やチョコ停"),
                   ("Separate machine from manual time", "機械時間と手作業は")],
        "example": "Firmware flashing runs while the operator fastens screws, so Meera times each element "
                   "separately.",
        "example_cue": "ミーラのセルでは",
        "script": "現場での実際の観察からです。 図の質は、 データの質で決まります。 各作業の始まりと終わりを、 決めておきます。 一番速い回だけでなく、 シフトをまたいで、 "
                  "何サイクルも観察します。 歩行やチョコ停、 段取り替えも記録します。 機械時間と手作業は、 分けて測ります。 ミーラのセルでは、 作業者がねじを締める間に、 "
                  "ファームウェア書き込みが進みます。 だから要素ごとに、 別々に測ります。 どんな種類の作業が、 見つかるでしょう？",
    },
    {
        "key": "p06", "num": 6, "title": "Classifying the Work",
        "points": [("Value-added: what the customer wants", "付加価値作業は"),
                   ("Necessary non-value-added: checks, traceability", "必要な非付加価値作業は"),
                   ("Waste: searching, walking, waiting", "ムダとは探すことや"),
                   ("ECRS — but keep quality & safety checks", "全ての手順を")],
        "example": "Meera's operator walks 5 seconds to fetch screws. Point-of-use bins remove that waste.",
        "example_cue": "ミーラの作業者は",
        "script": "作業には三種類あります。 付加価値作業は、 お客様の望む形に製品を変えます。 必要な非付加価値作業は、 求められる検査やトレーサビリティです。 ムダとは探すことや、 歩くこと、 "
                  "待つことです。 全ての手順を、 ECRSで問い直します。 排除と結合、 入れ替えと簡素化です。 ただし必要な品質や安全の確認は、 決して外しません。 ミーラの作業者は、 "
                  "ねじを取りに五秒歩きます。 使う場所に部品箱を置けば、 そのムダが消えます。 これで現状の図を作れます。",
    },
    {
        "key": "p07", "num": 7, "title": "Building Current State",
        "points": [("Approved demand → TAKT", "承認された需要から始め"),
                   ("One bar per station, TAKT line drawn", "工程ごとに棒を作り"),
                   ("Check the chart against reality", "そして職場を歩き"),
                   ("A short bar ≠ spare capacity", "なお短い棒は")],
        "example": "TAKT 30 s: A = 22, B = 35, C = 27, D = 20. B is 5 seconds over — the first priority.",
        "example_cue": "これがミーラの現状です",
        "script": "承認された需要から始め、 タクトを計算します。 工程ごとに棒を作り、 作業を積み、 タクト線を引きます。 そして職場を歩き、 図と実態を照らし合わせます。 "
                  "これがミーラの現状です。 A工程は二十二秒、 Bは三十五秒です。 Cは二十七秒、 Dは二十秒です。 B工程はタクトを五秒超えています。 これが最優先です。 なお短い棒は、 "
                  "余力がある証拠になりません。",
    },
    {
        "key": "p08", "num": 8, "title": "Line Balancing",
        "points": [("Move tasks or improve methods", "バランス調整とは"),
                   ("Not perfectly equal bars", "棒を完全にそろえるのが"),
                   ("Respect layout, sequence, skills, checks", "レイアウトや作業順序"),
                   ("Try ECRS before adding people", "人を増やす前に")],
        "example": "A 5-second labeling task moves from B to D: B = 30, D = 25. Then pilot and re-measure.",
        "example_cue": "ミーラが見つけたのは",
        "script": "バランス調整とは、 できる作業を移すか、 やり方を見直して、 どの工程もペースを保つことです。 棒を完全にそろえるのが、 目標ではありません。 レイアウトや作業順序、 "
                  "治具やスキル、 品質確認を守ります。 人を増やす前に、 ECRSを試します。 ミーラが見つけたのは、 Bの他の作業に依存しない、 五秒のラベル貼りです。 "
                  "それをD工程に移します。 Bは三十秒に下がり、 Dは二十五秒に上がります。 そして試行し、 測り直します。",
    },
    {
        "key": "p09", "num": 9, "title": "Manpower & Efficiency",
        "points": [("Manual work ÷ TAKT, round up", "手作業を合計し"),
                   ("Balance efficiency: work vs capacity", "バランス効率は"),
                   ("A planning floor, not a promise", "これは計画上の下限で"),
                   ("Prove output before cutting people", "人員削減は")],
        "example": "104 seconds of work at a 30-second TAKT = 4 operators; efficiency about 87%.",
        "example_cue": "ミーラのセルの作業は",
        "script": "本当に必要な人数は、 何人でしょう？ 手作業を合計し、 タクトで割り、 切り上げます。 ミーラのセルの作業は、 百四秒です。 タクト三十秒なら、 作業者は四人です。 "
                  "バランス効率は、 割り当てた作業と人員の能力を比べます。 ミーラは約八十七パーセントです。 これは計画上の下限で、 約束ではありません。 人員削減は、 良品が安全に、 "
                  "安定して出ると証明されてからです。",
    },
    {
        "key": "p10", "num": 10, "title": "Bottlenecks & Machines",
        "points": [("Not every long bar is an operator bottleneck", "長い棒が全て"),
                   ("Shared machines need their own check", "機械は人の作業中も動くので"),
                   ("Split manual, automatic, loading, waiting", "手作業と自動サイクル"),
                   ("Adjust for uptime, changeovers, yield", "そして稼働率や段取り替え")],
        "example": "Two audio testers: 160 units/hour on paper — about 140 good ones in reality.",
        "example_cue": "画面のオーディオラインの",
        "script": "よくある間違いです。 長い棒が全て、 作業者のボトルネックとは限りません。 機械は人の作業中も動くので、 共有設備は、 別に能力確認が必要です。 手作業と自動サイクル、 "
                  "ワークの着脱、 待ちを分けます。 そして稼働率や段取り替え、 直行率で補正します。 画面のオーディオラインの、 二台の試験機を見てください。 計算上は一時間に百六十台です。 "
                  "実際の良品は、 約百四十台です。 それを見込んでいましたか？",
    },
    {
        "key": "p11", "num": 11, "title": "Mixed-Model Lines",
        "points": [("One chart can hide trouble", "一枚の図では"),
                   ("Model-specific bars, worst case", "だから機種別の棒を使い"),
                   ("Flexible, qualified staff", "柔軟で資格のある人員を"),
                   ("Heijunka and SMED smooth the mix", "そして平準化と段取り短縮で")],
        "example": "Averages 27 s across the mix, but 42 s on the audio model — a long batch piles up work "
                   "fast.",
        "example_cue": "ある工程は",
        "script": "複数機種を作るラインなら？ 一枚の図では、 問題が隠れがちです。 ある工程は、 機種平均で二十七秒かもしれません。 でもオーディオ機種では、 四十二秒必要です。 "
                  "その機種を長くまとめて流すと、 仕事がすぐ溜まります。 だから機種別の棒を使い、 最悪のケースを確認します。 柔軟で資格のある人員を、 計画します。 "
                  "そして平準化と段取り短縮で、 機種の偏りをならします。 新しいバランスが効いたかは、 どうわかるでしょう？",
    },
    {
        "key": "p12", "num": 12, "title": "KPIs & Verification",
        "points": [("A balanced chart is a hypothesis", "バランスの取れた図は"),
                   ("Leading: standard-work adherence", "先行指標を見ます"),
                   ("Lagging: good output, defects, UPPH", "遅行指標も見ます"),
                   ("Check ergonomics with operators", "作業者と人間工学面を確認します")],
        "example": "Plan attainment counts good units against the plan; first-pass yield counts units "
                   "passing first time.",
        "example_cue": "計画達成率は",
        "script": "バランスの取れた図は、 仮説にすぎません。 結果で証明します。 先行指標を見ます。 標準作業の順守などです。 遅行指標も見ます。 良品数や不良、 人時あたりの台数です。 "
                  "定義はいつも同じにします。 画面の二つの指標は、 似ていても意味が違います。 計画達成率は、 計画に対する良品数です。 直行率は、 一回で合格した台数です。 そして変更後は、 "
                  "作業者と人間工学面を確認します。",
    },
    {
        "key": "p13", "num": 13, "title": "Case: Set-Top Box Cell",
        "points": [("Before: B capped output near 103/hour", "変更前はB工程が"),
                   ("After: B down to 30 seconds", "試行の後"),
                   ("About 116 good/hour vs 120 theoretical", "出来高は増えて"),
                   ("Done only after two stable weeks", "完了としたのは")],
        "example": "Short of 120 is normal: uptime and yield always cost something.",
        "example_cue": "それが普通です",
        "script": "ミーラの変更の結果を見ましょう。 変更前はB工程が、 セルを一時間約百三台に抑えていました。 試行の後、 B工程は三十秒に下がりました。 出来高は増えて、 "
                  "良品で一時間約百十六台です。 理論値の百二十台には届きません。 それが普通です。 稼働率と歩留まりで、 必ずロスが出るからです。 完了としたのは、 二週間安定してからです。 "
                  "次は何を確認しますか？",
    },
    {
        "key": "p14", "num": 14, "title": "Do's & Don'ts",
        "points": [("Measure real work, keep data current", "実際の作業を測り"),
                   ("Involve operators, Quality, Engineering", "作業者と品質"),
                   ("Protect safety, ESD, testing, traceability", "安全とESD"),
                   ("No best-case times, no headcount cutting", "最良のサイクルタイムは使いません")],
        "example": "Removing a barcode check looks like 6 seconds saved. It's not a balance — it's a "
                   "traceability risk.",
        "example_cue": "バーコード検査をなくすと",
        "script": "鉄則があります。 実際の作業を測り、 データを最新に保ちます。 作業者と品質、 技術部門を巻き込みます。 安全とESD、 試験とトレーサビリティを守ります。 "
                  "最良のサイクルタイムは使いません。 山積みを、 人員削減の道具にしないこと。 本当のデータが出なくなります。 落とし穴があります。 バーコード検査をなくすと、 "
                  "六秒の削減に見えます。 それはバランスではなく、 トレーサビリティのリスクです。 チームは気づけますか？",
    },
    {
        "key": "p15", "num": 15, "title": "90-Day Roadmap",
        "points": [("Days 1–30: pilot line, time studies, baseline", "最初の三十日で"),
                   ("Days 31–60: ECRS, rebalance, qualify", "次の三十日で"),
                   ("Days 61–90: verify, update SOPs, expand", "最後の三十日で"),
                   ("Keep charts current", "その後も")],
        "example": "An out-of-date chart is worse than no chart at all.",
        "example_cue": "古い図は図がないより",
        "script": "始める準備はいいですか？ 九十日計画です。 最初の三十日で、 パイロットラインを一つ選び、 需要と時間観測を集め、 基準の図を作ります。 次の三十日で、 "
                  "ECRSワークショップを開き、 再配分と作業者の認定をします。 最後の三十日で、 良品率と出来高を確かめ、 SOPを更新し、 似たラインに広げます。 その後も、 需要や機種、 "
                  "人員が変わるたびに、 図を更新します。 古い図は図がないより、 悪いのです。",
    },
]

# The picture beside each page's boxes (same layout as the English lesson). Station bars use the
# current state from p07 (TAKT 30 s).
CURRENT = [("A", 22, None), ("B", 35, "bad"), ("C", 27, None), ("D", 20, None)]


def takt_bars(stations, note, unit, with_="example"):
    return {"type": "bars", "label": "TAKT", "value": 30, "suffix": " s", "note": note, "unit": unit,
            "with": with_, "items": [{"label": f"工程 {s}", "value": v, "tone": t, "with": with_}
                                     for s, v, t in stations]}


VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "-", "icon": "stack", "with": 0},
        {"label": "-", "icon": "box", "with": 1},
        {"label": "-", "icon": "person", "with": 2},
        {"label": "TAKT", "icon": "warning", "tone": "bad", "with": 3}],
        "then": takt_bars(CURRENT, "B", "-")},
    "p02": {"type": "icons", "items": [
        {"label": "-", "icon": "search", "with": 0},
        {"label": "-", "icon": "person", "with": 1},
        {"label": "-", "icon": "sequence", "with": 2},
        {"label": "-", "icon": "wrench", "tone": "bad", "with": 3}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "-", "sub": "-", "icon": "screw", "with": "example"},
            {"label": "-", "sub": "-", "icon": "sequence", "with": "example"}]}},
    "p03": {"type": "icons", "items": [
        {"label": "TAKT", "sub": "-", "icon": "clock", "with": 0},
        {"label": "-", "sub": "-", "icon": "sequence", "with": 1},
        {"label": "-", "sub": "-", "icon": "hand", "with": 2},
        {"label": "-", "sub": "-", "icon": "gear", "with": 3}],
        "then": {"type": "stat", "value": 30, "suffix": " s", "icon": "clock", "label": "TAKT",
                 "unit": "420 840", "with": "example"}},
    "p04": takt_bars([("A", 22, None), ("B", 35, "bad")], "B",
                     "TAKT", with_=0),
    "p05": {"type": "flow", "items": [
        {"label": "-", "icon": "pin", "with": 0},
        {"label": "-", "icon": "clock", "with": 1},
        {"label": "-", "icon": "walk", "with": 2},
        {"label": "-", "icon": "gear", "tone": "good", "with": 3}]},
    "p06": {"type": "icons", "items": [
        {"label": "-", "icon": "check", "tone": "good", "with": 0},
        {"label": "-", "icon": "shield", "with": 1},
        {"label": "-", "icon": "cross", "tone": "bad", "with": 2},
        {"label": "ECRS", "icon": "wrench", "with": 3}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "s 5", "sub": "-", "icon": "walk", "with": "example"},
            {"label": "-", "sub": "-", "icon": "tray", "with": "example"}]}},
    "p07": takt_bars(CURRENT, "B s 5", "-"),
    "p08": {"type": "icons", "items": [
        {"label": "-", "icon": "sequence", "with": 0},
        {"label": "-", "icon": "scale", "with": 1},
        {"label": "-", "icon": "clipboard", "with": 2},
        {"label": "ECRS", "icon": "person", "with": 3}],
        "then": takt_bars([("A", 22, None), ("B", 30, "good"), ("C", 27, None), ("D", 25, None)],
                          "s B D 5", "-")},
    "p09": {"type": "stat", "value": 4, "suffix": "-", "icon": "person", "label": "s s TAKT 104 30",
            "unit": "87", "with": "example"},
    "p10": {"type": "icons", "items": [
        {"label": "-", "icon": "person", "with": 0},
        {"label": "-", "icon": "gear", "with": 1},
        {"label": "-", "icon": "clock", "with": 2},
        {"label": "-", "icon": "chartDown", "with": 3}],
        "then": {"type": "compare", "before": {"label": "-", "value": 160}, "after": {"label": "-", "value": 140},
                 "unit": "-", "note": "-", "with": "example"}},
    "p11": {"type": "bars", "label": "TAKT", "value": 30, "suffix": " s", "note": "-",
            "unit": "-", "with": "example", "items": [
        {"label": "-", "value": 27, "with": "example"},
        {"label": "-", "value": 42, "tone": "bad", "with": "example"}]},
    "p12": {"type": "icons", "items": [
        {"label": "-", "icon": "test", "with": 0},
        {"label": "-", "icon": "clipboard", "with": 1},
        {"label": "UPPH", "icon": "chartUp", "with": 2},
        {"label": "-", "icon": "person", "with": 3}]},
    "p13": {"type": "compare", "before": {"label": "-", "value": 103}, "after": {"label": "-", "value": 116},
            "unit": "120", "note": "-", "with": 2},
    "p14": {"type": "icons", "items": [
        {"label": "-", "icon": "clock", "tone": "good", "with": 0},
        {"label": "-", "icon": "person", "tone": "good", "with": 1},
        {"label": "ESD", "icon": "shield", "tone": "good", "with": 2},
        {"label": "-", "icon": "cross", "tone": "bad", "with": 3}]},
    "p15": {"type": "timeline", "items": [
        {"label": "-", "sub": "1 30", "icon": "clock", "with": 0},
        {"label": "ECRS", "sub": "31–60", "icon": "sequence", "with": 1},
        {"label": "SOP", "sub": "61–90", "icon": "chartUp", "with": 2}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "Station 4 runs 33 s against a 30-second TAKT; Station 1 runs 22 s. What should you try "
                    "first?",
        "options": ["Ask station 4's operator to work faster",
                    "Move a feasible task from station 4 to station 1, or improve its method, then pilot and "
                    "re-measure",
                    "Remove a quality check at station 4",
                    "Change the TAKT to 33 seconds"],
        "correct": 1,
        "explanation": "Balancing moves feasible work or improves the method. Pushing people, dropping checks or "
                       "redefining TAKT hides the problem instead of fixing it.",
        "q_script": "シナリオで確認しましょう。 四番目の工程は、 タクト三十秒に対して三十三秒です。 一番目の工程は二十二秒です。 まず何を試しますか？ 少し考えてみてください。",
        "a_script": "四番目から一番目の工程へ、 移せる作業を探すか、 方法を見直します。 それから試行し、 測り直します。 人を急がせたり、 検査を省くのは、 バランス調整ではありません。",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "420 net minutes serve demand of 840 good units. What is the TAKT time?",
        "options": ["20 seconds per unit",
                    "30 seconds per unit",
                    "2 seconds per unit",
                    "60 seconds per unit"],
        "correct": 1,
        "explanation": "TAKT = net time ÷ demand = 420 × 60 ÷ 840 = 30 seconds per unit.",
        "q_script": "もう一問です。 正味の時間は四百二十分です。 需要は良品で八百四十台です。 タクトタイムは、 何秒でしょう？ 考えてみてください。",
        "a_script": "答えは一台あたり、 三十秒です。 まず分を秒に直し、 それを需要で割ります。",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
