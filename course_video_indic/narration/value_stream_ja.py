"""value_stream in Japanese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Japanese neural female voice (ja-JP-NanamiNeural).

  bash tools/build_hindi.sh value_stream_ja --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "vs_ja"
NAME = "value_stream_ja"
LANG = "ja"
VOICE = "ja-JP-NanamiNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Japanese script for the voice. Longest first.
SPOKEN = {
    "Value Stream Mapping": "バリューストリームマッピング",
    "Why-Why": "なぜなぜ",
    "Pareto": "パレート",
    "Kanban": "かんばん",
    "Kaizen": "改善",
    "Gemba": "現場",
    "TAKT": "タクト",
    "WIP": "WIP",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "セットトップボックスは、 組立と検査で十五分です。 なのにお客様に届くまで、 四日近くかかります。 その時間は、 どこへ消えるのでしょう？ このレッスンでは、 "
    "バリューストリームマッピングを学びます。 モノと情報の実際の流れを、 描く方法です。 そして待ちを見つけ、 より良い将来の姿を設計します。 改良担当エンジニアのラフルが、 "
    "工場のボックス生産ラインを、 図にする様子を追います。"
)
OUTRO_SCRIPT = (
    "それでは、 覚えておく三つのことです。 モノと情報の、 実際の流れを描くこと。 リードタイムの多くは、 作業でなく待ちに隠れています。 そして在庫を減らす前に、 "
    "証明できる将来の姿を設計すること。 今週の課題です。 一つの製品群を、 出荷からさかのぼって歩き、 途中の在庫の山を全部数えましょう。 よく頑張りました。 次のレッスンでは、 "
    "なぜなぜ分析で、 本当の原因を探します。"
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What a VSM Shows",
        "points": [("One product family, order to delivery", "一つの製品群の全行程を示します"),
                   ("Material and the information driving it", "対象はモノと"),
                   ("Value-added work, waiting, inventory", "付加価値のある作業や待ち時間"),
                   ("A shared picture of reality", "実態を共有する図です")],
        "example": "Rahul follows a set-top box from incoming boards to dispatch — including planning "
                   "signals and warehouse release.",
        "example_cue": "ラフルはボックスを",
        "script": "基本の考え方です。 バリューストリームマップは、 一つの製品群の全行程を示します。 お客様の注文から、 納品までの道のりです。 対象はモノと、 それを動かす情報です。 "
                  "付加価値のある作業や待ち時間、 在庫の山、 遅い指示も示します。 実態を共有する図です。 飾りの流れ図ではありません。 ラフルはボックスを、 基板の受入から出荷まで追います。 "
                  "ラインだけでなく、 生産指示と倉庫の出庫も含めます。 あなたにとっての価値とは、 何でしょう？",
    },
    {
        "key": "p02", "num": 2, "title": "Value, Flow & Waste",
        "points": [("Value: what the customer would pay for", "お客様が喜んでお金を払うものです"),
                   ("Needed today, but no value", "価値を生まない作業でも"),
                   ("Pure waste: waiting, transport, rework", "そして純粋な浪費です")],
        "example": "Rahul's box: 15 minutes built and tested vs 2 days waiting for material release.",
        "example_cue": "ラフルのボックスは",
        "script": "価値とは、 お客様が喜んでお金を払うものです。 形やはめ合い、 製品の機能を、 一回で正しく変えるものです。 価値を生まない作業でも、 今は必要なものがあります。 "
                  "必須の検査などです。 そして純粋な浪費です。 待ちや運搬、 手直しなどがそうです。 ラフルのボックスは、 組立と検査に十五分。 材料の出庫待ちに、 二日かかります。 "
                  "まずどちらを攻めますか？ 組立の数秒か、 待ちの数日か？",
    },
    {
        "key": "p03", "num": 3, "title": "Product Families & Scope",
        "points": [("Don't map everything at once", "全部を一度に描かないでください"),
                   ("Family: same steps and equipment", "製品群とは"),
                   ("Products × processes grid", "簡単な表を作りましょう"),
                   ("Group products that share a route", "そして同じ経路の製品を")],
        "example": "Phones and audio devices share packing but test very differently — so they get separate "
                   "maps.",
        "example_cue": "ラフルが気づいたのは",
        "script": "全部を一度に描かないでください。 製品群とは、 ほぼ同じ工程と設備を通る、 品目のまとまりです。 無関係な製品を混ぜると、 ばらつきが隠れ、 平均がうそをつきます。 "
                  "簡単な表を作りましょう。 縦に製品、 横に工程です。 そして同じ経路の製品を、 まとめます。 ラフルが気づいたのは、 スマホと音響機器は、 梱包は同じでも、 "
                  "検査が大きく違うことです。 だから別々のマップにします。 あなたなら、 どの製品群から描きますか？",
    },
    {
        "key": "p04", "num": 4, "title": "Symbols & Conventions",
        "points": [("Factory icons: customer and supplier", "工場の記号は"),
                   ("Process boxes + data boxes", "工程の箱は作業を示し"),
                   ("Triangles: inventory waiting", "三角の記号は"),
                   ("Material vs information arrows", "実線の矢印はモノを")],
        "example": "Kaizen bursts mark ideas; a timeline splits processing from waiting. Always add a "
                   "legend.",
        "example_cue": "改善の爆発マークは",
        "script": "バリューストリームマップは、 簡単な図の言葉を使います。 工場の記号は、 お客様と仕入先です。 工程の箱は作業を示し、 下のデータ箱に、 サイクルタイム、 切り替え時間、 "
                  "稼働率と歩留まりを書きます。 三角の記号は、 待っている在庫です。 実線の矢印はモノを、 細い矢印は情報を運びます。 改善の爆発マークは、 アイデアの場所を示します。 "
                  "下の時間軸で、 加工と待ちを分けます。 記号は会社で違うので、 必ず凡例を付けましょう。 実際のデータを、 集めましょうか？",
    },
    {
        "key": "p05", "num": 5, "title": "Gemba Walk & Data",
        "points": [("Start at the gemba", "マップ作りは現場から"),
                   ("Walk from dispatch back to supplier", "出荷から仕入先へ"),
                   ("Time real cycles yourself", "実際のサイクルを"),
                   ("Count WIP at every buffer", "各バッファの仕掛品を数えます")],
        "example": "Rahul's system showed one number for test WIP, his physical count another. He reconciled "
                   "them before any math.",
        "example_cue": "ラフルのシステムでは",
        "script": "マップ作りは現場から、 仕事が実際に起きる場所からです。 出荷から仕入先へ、 さかのぼって歩きます。 本当の列や、 材料が引かれるか、 押されるかが見えます。 "
                  "実際のサイクルを、 自分で何度も測ります。 標準時間は信じません。 各バッファの仕掛品を数えます。 ラフルのシステムでは、 検査の仕掛品は一つの数字。 実際に数えると、 "
                  "別の数字でした。 計算の前に、 両方を合わせました。 では次に、 お客様が求める速さを見ます。",
    },
    {
        "key": "p06", "num": 6, "title": "Customer Demand & TAKT",
        "points": [("TAKT: the pace your customer needs", "タクトが決めるのは"),
                   ("Net time ÷ good units, same period", "正味の稼働時間を"),
                   ("Compare every station against it", "次に全工程を")],
        "example": "1,200 good boxes in one shift → TAKT 21 seconds, about 170 an hour. A 24-second station "
                   "can't keep up alone.",
        "example_cue": "ラフルのラインは一直で",
        "script": "タクトが決めるのは、 お客様が必要とする生産のペースです。 同じ期間で、 正味の稼働時間を、 必要な良品数で割ります。 正味の時間には、 計画した休憩や停止は含めません。 "
                  "ラフルのラインは一直で、 一日に良品千二百台が必要です。 するとタクトは一台二十一秒、 一時間に約百七十台です。 次に全工程を、 このタクトと比べます。 ある一つの工程は、 "
                  "二十四秒かかります。 これは何を意味しますか？ 二台目を並列に置かない限り、 この工程は追いつけません。",
    },
    {
        "key": "p07", "num": 7, "title": "The Current-State Map",
        "points": [("Demand on the right, work upstream", "右にお客様の需要を置き"),
                   ("Data under each box", "各箱の下に"),
                   ("Draw the information flow", "次に情報の流れを描きます"),
                   ("Check it with your operators", "最後に作業者に聞きます")],
        "example": "Planning released weekly batches; test could only handle a daily rate — boxes piled up "
                   "in between.",
        "example_cue": "ラフルのマップで",
        "script": "次に現状を描きます。 右にお客様の需要を置き、 そこから上流へ、 各工程とバッファを描きます。 各箱の下に、 データを書きます。 次に情報の流れを描きます。 "
                  "需要予測や日々の日程、 作業指示、 そしてかんばんの合図です。 ラフルのマップで、 ずれが見えました。 生産管理は組立に、 週単位でまとめて流します。 でも検査は、 "
                  "一日分しかこなせません。 だから半製品が、 間にたまりました。 最後に作業者に聞きます。 その矢印は、 普段の一日と合っていますか？",
    },
    {
        "key": "p08", "num": 8, "title": "Lead Time & Inventory",
        "points": [("Timeline: working vs waiting", "時間軸で分けるのは"),
                   ("Waiting = buffer ÷ daily demand", "待ちを見積もるには"),
                   ("Value-added ratio: a signal, not proof", "そのわずかな割合が")],
        "example": "Three buffers at 1,200 a day = 3.5 days of waiting vs 15 minutes of processing.",
        "example_cue": "ラフルのバッファは三つ",
        "script": "時間軸で分けるのは、 作業時間と待ち時間です。 待ちを見積もるには、 各バッファの在庫を、 一日の需要で割ります。 ラフルのバッファは三つ、 需要は一日千二百台です。 "
                  "合わせて、 三日半の待ちです。 実際の加工は、 わずか十五分です。 この差が見えますか？ そのわずかな割合が、 付加価値比率です。 これは合図です。 "
                  "待ちが全部消せる証拠ではありません。 それでは、 なぜ在庫がそこにあるのでしょう？",
    },
    {
        "key": "p09", "num": 9, "title": "Constraints & Causes",
        "points": [("A map shows where, not why", "マップは見る場所を教えますが"),
                   ("Long queues, expediting, rework loops", "長い列や頻繁な特急"),
                   ("Dig deeper: Pareto, five whys, fishbone", "パレート図")],
        "example": "2,000 boxes waiting at test: too few testers, downtime, firmware or batch releases? "
                   "Check before buying.",
        "example_cue": "ラフルは検査前に",
        "script": "マップは見る場所を教えますが、 原因は教えません。 長い列や頻繁な特急、 手直しの繰り返しを探します。 パレート図、 なぜを五回、 特性要因図で深掘りします。 "
                  "ラフルは検査前に、 二千台の待ちを見つけました。 検査員の不足？ 設備の停止？ ファームウェアの不安定？ それとも大きなまとめ出庫？ 対策は別々です。 "
                  "だから新しい検査機を買う前に、 データを調べました。 あなたなら、 まず何を調べますか？",
    },
    {
        "key": "p10", "num": 10, "title": "Future State: Flow & Pull",
        "points": [("Continuous flow at or below TAKT", "連続の流れにします"),
                   ("Capped first-in, first-out lanes", "上限付きの先入れ先出しレーンです"),
                   ("Supermarket with pull signals", "スーパーマーケットを使います"),
                   ("One pacemaker process", "そしてペースメーカーを一つ選びます")],
        "example": "Rahul's design: assembly and packing share a capped lane; boards are pulled from a "
                   "supermarket.",
        "example_cue": "ラフルの設計では",
        "script": "次に将来の姿を設計します。 より良く、 かつ実現できる姿です。 タクト以下で動ける工程は、 連続の流れにします。 できない所は、 上限付きの先入れ先出しレーンです。 "
                  "まったくつなげない所は、 引き取りの合図で、 スーパーマーケットを使います。 そしてペースメーカーを一つ選びます。 日程を組む唯一の工程です。 ラフルの設計では、 "
                  "組立と梱包が、 上限付きレーンを共有し、 基板はスーパーマーケットから引きます。 あなたのラインは、 どこで流せますか？",
    },
    {
        "key": "p11", "num": 11, "title": "Pitch, Kanban & Refill",
        "points": [("Pitch = TAKT × pack quantity", "ピッチとは"),
                   ("Kanban size: lead time and demand", "かんばんの枚数は"),
                   ("Prove replenishment before cutting stock", "補充が回ることを証明します")],
        "example": "Packs of 20 → a 7-minute pitch. A kit lasts 6 minutes but a refill takes 12: more kits, "
                   "or a faster refill.",
        "example_cue": "ラフルの箱は二十台入りなので",
        "script": "ならすことで、 引き取りの合図が予測できます。 ピッチとは、 標準の一箱を動かすリズムです。 タクトに、 箱の入り数を掛けたものです。 ラフルの箱は二十台入りなので、 "
                  "ピッチは七分です。 かんばんの枚数は、 補充のリードタイムと需要で決まります。 一つのキットは六分もちますが、 補充には十二分かかります。 だからキットを増やすか、 "
                  "補充を速めます。 あなたへのルールです。 在庫を減らす前に、 補充が回ることを証明します。 事例全体に進みましょうか？",
    },
    {
        "key": "p12", "num": 12, "title": "Worked Case Study",
        "points": [("1,200 boxes a day; 4,200 waiting", "需要は一日千二百台です"),
                   ("3.5 days of queue time", "三日半の待ち時間です"),
                   ("Future state: buffers halved", "将来の姿では"),
                   ("Validate capacity, material, quality first", "検査の能力や")],
        "example": "Queue time falls to under two days — a 50% cut. But he doesn't flip the switch yet.",
        "example_cue": "待ち時間は二日未満になります",
        "script": "ラフルの事例を見ましょう。 数字は研修用です。 需要は一日千二百台です。 今は四千二百台が、 三つのバッファで待っています。 三日半の待ち時間です。 将来の姿では、 "
                  "各バッファを半分にし、 二千百台にします。 待ち時間は二日未満になります。 五十パーセントの削減です。 ただしラフルは、 まだ切り替えません。 検査の能力や、 材料の納入、 "
                  "品質管理は、 少ないバッファで回りますか？ あなたなら、 どう調べますか？",
    },
    {
        "key": "p13", "num": 13, "title": "KPIs & Real Benefits",
        "points": [("Measure the whole flow", "流れ全体を測ります"),
                   ("Lead time, WIP, delivery, FPY", "追うのはリードタイムと仕掛品"),
                   ("Baseline, then verify for weeks", "基準を決め"),
                   ("Watch for stock that just moved", "在庫が別の場所に")],
        "example": "Lower WIP frees about ₹31 lakh of inventory — cash released once, not profit every year.",
        "example_cue": "ラフルの仕掛品削減で",
        "script": "工程の速さだけでなく、 流れ全体を測ります。 追うのはリードタイムと仕掛品、 納期遵守と直行率です。 基準を決め、 代表的な数週間で検証します。 在庫が別の場所に、 "
                  "移っただけでないか注意します。 ここにお金のわながあります。 ラフルの仕掛品削減で、 約三十一ラークルピーの在庫が浮きます。 それは一度きりの現金です。 "
                  "毎年三十一ラークの利益ではありません。 経理はその違いに気づきますか？ 正直に報告しましょう。",
    },
    {
        "key": "p14", "num": 14, "title": "Governance & 90 Days",
        "points": [("Every function has a role", "バリューストリームの改良には"),
                   ("Days 1–30: pick family, map current", "最初の三十日で"),
                   ("Days 31–60: design future, pilot pull", "次の三十日で"),
                   ("Days 61–90: stabilize, audit, scale", "最後の三十日で")],
        "example": "Rahul fixed the test bottleneck before cutting its buffer — otherwise the line starves.",
        "example_cue": "検査のボトルネックを直しました",
        "script": "バリューストリームの改良には、 全部門が必要です。 生産管理は日程の決め方、 製造は流れ、 品質は管理、 資材は補充を担います。 経営は障害を取り除きます。 最初の三十日で、 "
                  "製品群を選び、 現状を描きます。 次の三十日で、 将来の姿を設計し、 引き取りを試行します。 最後の三十日で、 安定させて監査し、 横に広げます。 ラフルは、 "
                  "バッファを減らす前に、 検査のボトルネックを直しました。 そうしないと、 ラインが材料切れで止まります。 あなたの最初の試行は何ですか？",
    },
    {
        "key": "p15", "num": 15, "title": "Do's, Don'ts & Template",
        "points": [("Update when demand or routing changes", "更新するのは"),
                   ("Map real flow, involve operators", "だから実際の流れを"),
                   ("Cycle time ≠ lead time", "でもサイクルタイムと"),
                   ("Check capacity before removing buffers", "バッファを外さないこと")],
        "example": "A map with only process boxes isn't a value stream map. It's just a flowchart.",
        "example_cue": "工程の箱だけのマップは",
        "script": "良いマップは、 生きた判断の道具です。 更新するのは、 需要や経路、 大きな制約が変わった時です。 だから実際の流れを、 そろえた単位で描き、 作業者を巻き込みます。 "
                  "手直しの経路と、 生産指示も示します。 でもサイクルタイムと、 リードタイムを混同しないこと。 一度きりの現金を、 年間の節約と呼ばないこと。 そして能力と補充を調べる前に、 "
                  "バッファを外さないこと。 工程の箱だけのマップは、 バリューストリームマップではありません。 ただの流れ図です。",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "One product family", "icon": "box"}, {"label": "Material + information", "icon": "sequence"},
        {"label": "Work vs waiting", "icon": "clock"}, {"label": "A shared picture", "icon": "person"}]},
    "p02": {"type": "versus", "items": [
        {"label": "2 days waiting", "sub": "for material release", "icon": "clock", "with": "example"},
        {"label": "15 minutes of real work", "sub": "built and tested", "icon": "wrench", "with": "example"}]},
    "p03": {"type": "matrix", "prefix": "check", "cols": ["Assembly", "Phone test", "Audio test", "Packing"],
            "note": "Same packing, different test: separate maps", "items": [
        {"label": "Phones", "cells": [3, 3, None, 3], "with": 2},
        {"label": "Audio", "cells": [3, None, 3, 3], "with": 3}]},
    "p04": {"type": "icons", "items": [
        {"label": "Customer, supplier", "icon": "box"}, {"label": "Process + data boxes", "icon": "clipboard"},
        {"label": "Triangles: inventory", "icon": "stack"}, {"label": "Material vs information", "icon": "sequence"}]},
    "p05": {"type": "flow", "items": [
        {"label": "Go to the gemba", "icon": "walk"},
        {"label": "Walk back from dispatch", "icon": "sequence"},
        {"label": "Time real cycles", "icon": "clock"},
        {"label": "Count every buffer", "sub": "Reconcile with the system", "icon": "count", "tone": "good"}]},
    "p06": {"type": "icons", "items": [
        {"label": "TAKT", "sub": "The customer's pace", "icon": "clock", "with": 0},
        {"label": "Net time ÷ good units", "icon": "count", "with": 1},
        {"label": "Compare every station", "icon": "scale", "with": 2}],
        "then": {"type": "bars", "label": "TAKT", "value": 21, "suffix": " s", "note": "can't keep up alone",
                 "unit": "1,200 good boxes a shift ≈ 170 an hour", "with": "example", "items": [
            {"label": "One station", "value": 24, "tone": "bad", "with": "example"}]}},
    "p07": {"type": "flow", "items": [
        {"label": "Planning: weekly batches", "icon": "calendar", "with": "example"},
        {"label": "Boxes pile up", "sub": "Semi-finished, waiting", "icon": "stack", "tone": "bad", "with": "example"},
        {"label": "Test: a daily rate", "icon": "test", "with": "example"}]},
    "p08": {"type": "icons", "items": [
        {"label": "Working vs waiting", "icon": "clock", "with": 0},
        {"label": "Buffer ÷ daily demand", "icon": "count", "with": 1},
        {"label": "Value-added ratio", "sub": "A signal, not proof", "icon": "search", "with": 2}],
        "then": {"type": "stat", "value": 3.5, "decimals": 1, "suffix": " days", "icon": "clock", "label": "of waiting",
                 "unit": "vs just 15 minutes of processing", "with": "example"}},
    "p09": {"type": "flow", "items": [
        {"label": "A map shows where, not why", "icon": "search", "with": 0},
        {"label": "Queues, expediting, rework", "icon": "stack", "with": 1},
        {"label": "Pareto, five whys, fishbone", "icon": "gear", "with": 2}],
        "then": {"type": "icons", "with": "example", "items": [
            {"label": "Too few testers?", "icon": "test", "with": "example"},
            {"label": "Downtime?", "icon": "clock", "with": "example"},
            {"label": "Firmware?", "icon": "chip", "with": "example"},
            {"label": "Batch releases?", "icon": "stack", "with": "example"}]}},
    "p10": {"type": "flow", "items": [
        {"label": "Boards pulled from a supermarket", "icon": "tray"},
        {"label": "Assembly", "icon": "wrench"},
        {"label": "A capped FIFO lane", "icon": "sequence"},
        {"label": "Packing: the pacemaker", "icon": "box", "tone": "good"}]},
    "p11": {"type": "icons", "items": [
        {"label": "Pitch = TAKT × pack", "icon": "count", "with": 0},
        {"label": "Kanban size", "icon": "label", "with": 1},
        {"label": "Prove the refill", "icon": "check", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Packs of 20: a 7-minute pitch", "icon": "box", "with": "example"},
            {"label": "A kit lasts 6 min; a refill takes 12", "icon": "clock", "tone": "bad", "with": "example"},
            {"label": "More kits, or a faster refill", "icon": "check", "tone": "good", "with": "example"}]}},
    "p12": {"type": "stat", "value": 3.5, "decimals": 1, "suffix": " days", "icon": "clock", "label": "of queue time today",
            "unit": "4,200 units waiting ÷ 1,200 a day", "with": 1,
            "then": {"type": "compare", "before": {"label": "Today", "value": 4200}, "after": {"label": "Future state", "value": 2100},
                     "unit": "units waiting across three buffers", "note": "Queue time cut by half (planned)", "with": 2}},
    "p13": {"type": "icons", "items": [
        {"label": "The whole flow", "icon": "sequence"}, {"label": "Lead time, WIP, delivery, FPY", "icon": "chartUp"},
        {"label": "Baseline, then weeks", "icon": "calendar"}, {"label": "Stock that just moved", "icon": "stack", "tone": "bad"}],
        "then": {"type": "stat", "value": 31, "prefix": "₹", "suffix": " lakh", "icon": "box", "label": "of inventory freed",
                 "unit": "Cash released once: not profit every year", "with": "example"}},
    "p14": {"type": "timeline", "items": [
        {"label": "Pick the family, map current", "sub": "Days 1–30", "icon": "search", "with": 1},
        {"label": "Design future, pilot pull", "sub": "31–60", "icon": "sequence", "with": 2},
        {"label": "Stabilize, audit, scale", "sub": "61–90", "icon": "chartUp", "with": 3}]},
    "p15": {"type": "icons", "items": [
        {"label": "Update when things change", "icon": "sequence", "tone": "good"},
        {"label": "Real flow, with operators", "icon": "person", "tone": "good"},
        {"label": "Cycle ≠ lead time", "icon": "cross", "tone": "bad"},
        {"label": "Capacity before cutting buffers", "icon": "warning", "tone": "bad"}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "A buffer holds 2,400 units and demand is 1,200 a day. How many days of inventory is "
                    "that?",
        "options": ["Half a day", "2 days", "1,200 days"],
        "correct": 1,
        "explanation": "Inventory days = units waiting ÷ daily demand = 2,400 ÷ 1,200 = 2 days.",
        "q_script": "ここでクイズです。 あるバッファに二千四百台があり、 需要は一日千二百台です。 在庫は何日分になるでしょう？ 少し考えてみてください。",
        "a_script": "答えは二日です。 待っている台数を、 一日の需要で割ります。 ちょうど二日分の生産量です。",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "Rahul finds 2,000 boxes waiting at test. What should the team do FIRST?",
        "options": ["Buy another tester right away", "Confirm the cause: capacity, downtime, firmware or batch release",
                    "Cut the buffer in half to force flow"],
        "correct": 1,
        "explanation": "A map shows where to look, not why. Confirm the mechanism first; buying a tester or "
                       "cutting the buffer blindly may fix nothing, or starve the line.",
        "q_script": "もう一問、 場面の問題です。 ラフルは検査前に、 二千台の待ちを見つけます。 チームが最初にすべきことは？ 考えてみてください。",
        "a_script": "まず原因確認です。 能力不足、 設備停止、 ファームウェア、 大きなまとめ出庫かもしれません。 やみくもな検査機購入や、 バッファ削減では、 直らないか、 ラインが止まります。",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
