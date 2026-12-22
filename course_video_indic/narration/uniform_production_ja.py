"""uniform_production in Japanese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Japanese neural female voice (ja-JP-NanamiNeural).

  bash tools/build_hindi.sh uniform_production_ja --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "up_ja"
NAME = "uniform_production_ja"
LANG = "ja"
VOICE = "ja-JP-NanamiNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Japanese script for the voice. Longest first.
SPOKEN = {
    "Heijunka": "平準化",
    "Kanban": "かんばん",
    "Mura": "ムラ",
    "Muri": "ムリ",
    "Muda": "ムダ",
    "TAKT": "タクト",
    "EPEI": "EPEI",
    "SMED": "シングル段取り",
    "WIP": "WIP",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "月曜日には、 スマホが三千台。 火曜日は、 ほとんどゼロ。 水曜日には検査台があふれ、 残業代がどんどん増えていきます。 よくある話ですね。 このレッスンでは、 "
    "平準化生産を学びます。 量と品種構成をならして、 ラインが本当に守れる、 一定のペースで動かす方法です。 電子機器工場の生産計画担当、 カヴィヤが、 大きく揺れる計画を、 "
    "落ち着かせる様子を追います。"
)
OUTRO_SCRIPT = (
    "覚えておくことは三つです。 実際の需要に合わせて、 量と構成の両方をならすこと。 パターンを信じる前に、 ボトルネックと切り替えを確認すること。 そして計画を見える化し、 "
    "変更時のルールをはっきりさせること。 今週のアクションです。 大きなロットで作っている製品を一つ選び、 小さな繰り返しパターンを描きましょう。 このレッスン、 "
    "お疲れさまでした。 次はバリューストリーム全体を描きます。"
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "基本の考え方です",
        "points": [("Leveling — Heijunka", "平準化生産とは"),
                   ("Smooth volume and mix", "一定の期間で"),
                   ("A steady release pattern", "不規則な注文が"),
                   ("Match real demand, not equal amounts", "でもならすとは")],
        "example": "Kavya's plant builds phones, boxes and audio devices — in small, repeating sequences, "
                   "not all phones first.",
        "example_cue": "カヴィヤの工場は",
        "script": "基本の考え方です。 平準化生産とは、 ならすことです。 リーンでは平準化と呼びます。 一定の期間で、 作る量と品種構成の両方を、 ならします。 不規則な注文が、 "
                  "ラインが守れる、 一定の投入パターンになります。 でもならすとは、 全部を同じ数だけ作ることではありません。 構成とペースを、 実際の需要に合わせることです。 "
                  "カヴィヤの工場は、 スマホとセットトップボックス、 オーディオ機器を作ります。 スマホを先にまとめず、 小さな繰り返しの順序を組みます。 なぜそれが大事なのでしょう？",
    },
    {
        "key": "p02", "num": 2, "title": "Why Leveling Matters",
        "points": [("Demand never arrives evenly", "需要がそろって来ることは"),
                   ("Chasing spikes: overtime, stock, shaky quality", "山のたびに追いかけると"),
                   ("Leveling smooths within a planning window", "ならすことで"),
                   ("You still need some buffer", "在庫の余裕も")],
        "example": "A big phone order landed on Monday. Kavya spread it across the week, as the delivery "
                   "date allowed.",
        "example_cue": "先週は大きなスマホの注文が",
        "script": "需要がそろって来ることは、 ほぼありません。 山のたびに追いかけると、 残業や完成品の山、 仕入先への急な依頼、 品質の揺れが起きます。 ならすことで、 "
                  "合意した計画期間の中で、 投入を平らにします。 需要の波は消えませんし、 在庫の余裕も、 ある程度必要です。 先週は大きなスマホの注文が、 月曜に入りました。 カヴィヤは、 "
                  "その日に全部は作りませんでした。 納期に余裕があったので、 一週間に分けたのです。 では仕事が不均一だと、 何がまずいのでしょう？",
    },
    {
        "key": "p03", "num": 3, "title": "Mura, Muri & Muda",
        "points": [("Mura: unevenness", "ムラとは不均一です"),
                   ("Muri: overburden", "ムリとは過負荷です"),
                   ("Muda: waste", "ムダとは浪費です")],
        "example": "Tester handles ~2,000 units a day; assembly released over 3,000 for test in one day — a "
                   "queue piled up.",
        "example_cue": "カヴィヤの機能検査機は",
        "script": "リーンでは、 つながった三つの問題を挙げます。 ムラとは不均一です。 ムリとは過負荷です。 ムダとは浪費です。 つながりはこうです。 不均一な投入が、 山を生みます。 "
                  "山は人と設備に、 負担をかけます。 その負担が、 不良や待ちや、 余分な在庫を生みます。 カヴィヤの機能検査機は、 一日約二千台をこなします。 先月は組立が一日で、 "
                  "三千台以上を検査に回しました。 組立は計画を達成しましたが、 検査に列ができました。 あなたのラインにも、 この連鎖がありますか？",
    },
    {
        "key": "p04", "num": 4, "title": "Volume Leveling",
        "points": [("Spread output across a horizon", "量の平準化は"),
                   ("Net demand = demand + end stock − stock", "最初に正味の需要を出します"),
                   ("Divide by production days", "次に生産日数で割ります"),
                   ("Check materials, yield, uptime, staff", "まず材料と歩留まり")],
        "example": "30,000 units of net need over 5 days = a steady 6,000 good units a day.",
        "example_cue": "カヴィヤの今週の正味の必要数は",
        "script": "まずは量です。 量の平準化は、 計画した生産量を、 適切な期間に分けます。 最初に正味の需要を出します。 顧客の需要に、 期末に残したい在庫を足し、 "
                  "使える手持ち在庫を引きます。 次に生産日数で割ります。 カヴィヤの今週の正味の必要数は、 五日で三万台です。 一日に良品六千台を、 安定して作る計算です。 でもラインは本当に、 "
                  "それを守れますか？ まず材料と歩留まり、 稼働率と人員を確認しましょう。",
    },
    {
        "key": "p05", "num": 5, "title": "Mix Leveling",
        "points": [("Small repeating patterns that follow demand", "構成の平準化では"),
                   ("Ratio from demand", "比率は三対二対一です"),
                   ("Check changeovers, fixtures, parts", "先に切り替えと治具")],
        "example": "3,000 phones, 2,000 boxes, 1,000 audio → 3 : 2 : 1 → Phone–Box–Phone–Audio–Box–Phone.",
        "example_cue": "カヴィヤに必要なのは",
        "script": "次は品種構成です。 構成の平準化では、 製品ごとの大きなロットではなく、 需要に沿った小さなパターンを繰り返します。 カヴィヤに必要なのは、 スマホ三千台、 ボックス二千台、 "
                  "オーディオ機器千台です。 比率は三対二対一です。 六台のパターンなら、 スマホ・ボックス・スマホ、 オーディオ・ボックス・スマホです。 でも落とし穴があります。 "
                  "紙の上できれいでも、 そのまま作れるとは限りません。 先に切り替えと治具、 部品を確認します。 パターンは、 どの速さで回しますか？",
    },
    {
        "key": "p06", "num": 6, "title": "TAKT Time & Pitch",
        "points": [("TAKT: the pace the customer demands", "タクトはお客様が求めるペースです"),
                   ("Net time ÷ good units required", "正味の稼働時間を"),
                   ("Pitch: time to release one batch", "ピッチとは一回分を投入する時間で"),
                   ("Average TAKT ≠ every model keeps up", "平均のタクトは")],
        "example": "A unit every 4.2 seconds → a 100-unit pitch of 7 minutes.",
        "example_cue": "カヴィヤのシフトでは",
        "script": "そこでタクトの出番です。 タクトはお客様が求めるペースです。 正味の稼働時間を、 必要な良品数で割ります。 平準化は、 そのペースでの実際の投入順を決めます。 "
                  "ピッチとは一回分を投入する時間で、 よく百台です。 カヴィヤのシフトでは、 四点二秒に一台が必要です。 なので百台のピッチは、 七分です。 でも注意です。 平均のタクトは、 "
                  "全機種が追いつける証拠にはなりません。 計画をラインに、 どう見せますか？",
    },
    {
        "key": "p07", "num": 7, "title": "The Leveling Box",
        "points": [("A visual schedule", "目で見る日程表です"),
                   ("Time slots across, products down", "列には時間枠"),
                   ("Cards: what to release, how many", "各枠のカードが"),
                   ("Misses and shortages visible", "抜けた枠や欠品は")],
        "example": "Every 30 minutes Kavya's board releases the next lot; kits are prepared in that order.",
        "example_cue": "三十分ごとに",
        "script": "平準化ボックスを使います。 目で見る日程表です。 列には時間枠、 行には製品が並びます。 各枠のカードが、 何をいくつ投入するかを示します。 三十分ごとに、 "
                  "カヴィヤのボードが次のロットを出します。 キットは都合ではなく、 その順番で準備します。 抜けた枠や欠品は、 一目でわかります。 あなたのラインで試してみましょう。 "
                  "作業者は誰にも聞かずに、 次の投入と、 連絡先がわかりますか？",
    },
    {
        "key": "p08", "num": 8, "title": "EPEI & Changeover",
        "points": [("Small patterns = more changeovers", "小さなパターンは"),
                   ("EPEI: every part every interval", "EPEIは全品目を作る頻度を測ります"),
                   ("SMED: setup outside stopped time", "だからシングル段取りが大事です")],
        "example": "6 daily changeovers: 20 → 8 minutes = 72 minutes back every day.",
        "example_cue": "カヴィヤの一日六回の切り替えは",
        "script": "小さなパターンは、 切り替えが増えます。 EPEIは全品目を作る頻度を測ります。 全品目を、 一定間隔ごとに、 という意味です。 カヴィヤは各製品群を一日一回作るので、 "
                  "EPEIは一日です。 シフトに二回なら反応は速いですが、 切り替えは倍になります。 だからシングル段取りが大事です。 準備作業を、 停止時間の外に移します。 "
                  "カヴィヤの一日六回の切り替えは、 二十分から八分に減りました。 毎日七十二分が戻ります。 あなたのラインは、 どこで時間を失っていますか？",
    },
    {
        "key": "p09", "num": 9, "title": "Bottlenecks & Mixed Models",
        "points": [("Leveling can't beat a capacity limit", "平準化では"),
                   ("Load stations from the actual mix", "各工程の負荷は"),
                   ("Don't block the slowest model", "しかも最も遅い機種を")],
        "example": "40% of units need a 12-second test = about 340 tests/hour vs one tester's ~300. Add a "
                   "second tester.",
        "example_cue": "製品の四十パーセントは",
        "script": "厳しい話をします。 平準化では、 本当の能力の限界は越えられません。 各工程の負荷は、 平均ではなく実際の構成で見ます。 カヴィヤは検査エリアを確認しました。 "
                  "製品の四十パーセントは、 十二秒の検査が必要です。 一時間に約三百四十回の検査です。 検査機一台では、 ロス前でも約三百回です。 だから順番に関係なく、 二台目が必要です。 "
                  "しかも最も遅い機種を、 長いひと塊で組むと、 検査機はあふれます。 一番遅い機種を、 知っていますか？",
    },
    {
        "key": "p10", "num": 10, "title": "Kanban & WIP Control",
        "points": [("Kanban: what to replenish, when", "かんばんの合図が倉庫に"),
                   ("Standard containers, first-in, first-out lanes", "標準容器と先入れ先出しのレーンが"),
                   ("WIP limits stop overproduction", "仕掛品の上限が"),
                   ("Kitting matched to pitch and mix", "キット準備のリズムを")],
        "example": "A set-top box kit was short — the team logged it and followed the approved reschedule "
                   "rule.",
        "example_cue": "先週の火曜",
        "script": "平準化計画には、 安定した材料が必要です。 かんばんの合図が倉庫に、 何をいつ補充するかを伝えます。 標準容器と先入れ先出しのレーンが、 ラインの欠品を防ぎます。 "
                  "仕掛品の上限が、 前工程の作りすぎを止めます。 キット準備のリズムを、 ピッチと構成に合わせます。 先週の火曜、 ボックスのキットが不足しました。 カヴィヤのチームは、 "
                  "黙って別の部品に替えませんでした。 記録して、 承認された再計画のルールに従いました。 あなたのチームなら、 どうしますか？",
    },
    {
        "key": "p11", "num": 11, "title": "Handling Demand Changes",
        "points": [("A frozen near-term window", "だから計画期間と"),
                   ("Floor rescheduling causes chaos", "ライン上での頻繁な計画変更は"),
                   ("Decide who approves changes", "誰が順番の変更を承認できるか")],
        "example": "500 audio devices wanted early: Kavya checked due dates, stock, parts and test capacity "
                   "first.",
        "example_cue": "ある朝お客様が",
        "script": "需要はそれでも変わります。 だから計画期間と、 凍結するか厳しく管理する、 直近の枠が必要です。 ライン上での頻繁な計画変更は、 混乱を招きます。 "
                  "誰が順番の変更を承認できるか、 その理由も決めましょう。 ある朝お客様が、 オーディオ機器五百台の前倒しを求めました。 カヴィヤは、 すぐに割り込ませはしませんでした。 "
                  "まず納期と完成品在庫、 部品と検査能力を確認しました。 それから次の投入枠を変えました。 あなたのラインでは、 誰が変更を承認しますか？",
    },
    {
        "key": "p12", "num": 12, "title": "Leveling KPIs",
        "points": [("Track output and stability together", "生産量と安定性を"),
                   ("計画遵守率は", "完了した数と"),
                   ("WIP days", "仕掛品日数は"),
                   ("Plus FPY, downtime, overtime", "直行率と停止時間")],
        "example": "95% of scheduled units done. 12,000 units of WIP = 2 days of output.",
        "example_cue": "カヴィヤのラインは",
        "script": "平準化が効いているかは、 どうわかるでしょう？ 生産量と安定性を、 一緒に追います。 計画遵守率は、 完了した数と、 計画した数を比べます。 カヴィヤのラインは、 "
                  "計画数の九十五パーセントを終えました。 仕掛品日数は、 仕事が待つ長さを示します。 彼女の仕掛品一万二千台は、 生産二日分です。 直行率と停止時間、 残業も加えましょう。 "
                  "でないと遵守率は上がっても、 品質が静かに落ちるかもしれません。 あなたのチームは、 毎日どの数字を見ていますか？",
    },
    {
        "key": "p13", "num": 13, "title": "Case Study: Shared Line",
        "points": [("Mix 3 : 2 : 1, TAKT 4.2 s", "構成は三対二対一です"),
                   ("60-unit pattern: 30 · 20 · 10", "彼女は六十台のパターンを試します"),
                   ("Check routing, tooling, test limits", "でも先に工程順と共用治具"),
                   ("Faster changeovers, no shortcuts", "切り替えを速くしたのです")],
        "example": "One pattern about every four minutes in theory — but her setups were too slow for that "
                   "pace.",
        "example_cue": "理論上は約四分ごとに一パターンです",
        "script": "カヴィヤの共用ラインで、 まとめてみましょう。 構成は三対二対一です。 平均タクトは四点二秒です。 彼女は六十台のパターンを試します。 スマホ三十台、 ボックス二十台、 "
                  "オーディオ機器十台です。 理論上は約四分ごとに一パターンです。 でも先に工程順と共用治具、 製品ごとの検査限界を確認します。 ところが切り替えが、 そのペースには遅すぎました。 "
                  "彼女はどうしたでしょう？ 危ない近道を強いず、 切り替えを速くしたのです。 あなたなら？",
    },
    {
        "key": "p14", "num": 14, "title": "Common Mistakes",
        "points": [("総時間で平準化し", "総時間で平準化し"),
                   ("Equal quantities for an unequal mix", "お客様の構成が均等でないのに"),
                   ("More output than the line can make", "作れる以上の良品を"),
                   ("Skipping first-off checks to catch up", "初品確認を飛ばさないこと")],
        "example": "Firmware testers down while the board called for boxes: more WIP only moves the "
                   "bottleneck. Escalate.",
        "example_cue": "ある日カヴィヤのボードが",
        "script": "紙の上では平らでも、 ラインは混乱したままのことがあります。 次の間違いに注意しましょう。 総時間で平準化し、 休憩やロスを無視すること。 お客様の構成が均等でないのに、 "
                  "同じ数を強いること。 作れる以上の良品を、 計画すること。 ある日カヴィヤのボードが、 セットトップボックスを指示しました。 でもファームウェア検査機が、 止まっていました。 "
                  "仕事を増やしても、 ボトルネックが移るだけです。 彼女は報告を上げ、 計画を更新しました。 そして挽回のために、 初品確認を飛ばさないこと。",
    },
    {
        "key": "p15", "num": 15, "title": "90-Day Roadmap",
        "points": [("One family, one horizon", "小さく始めましょう"),
                   ("Days 1–30: demand, mix, TAKT, setups", "最初の三十日で"),
                   ("Days 31–60: pilot board, kitting, changeovers", "次の三十日で"),
                   ("Days 61–90: verify, standardize, expand", "最後の三十日で")],
        "example": "Planning sets releases, Production builds, Engineering checks capacity, Quality protects "
                   "controls, Materials keeps kits ready.",
        "example_cue": "計画は投入を決め",
        "script": "小さく始めましょう。 製品群一つと、 計画期間一つからです。 最初の三十日で、 需要と構成とタクト、 ボトルネックと切り替えを把握します。 次の三十日で、 "
                  "平準化ボードとキットのリズム、 速い切り替えを試します。 最後の三十日で、 歩留まりと遵守率、 納期を確認します。 それから標準化して広げます。 全員に明確な役割を。 "
                  "計画は投入を決め、 生産は作り、 技術は能力を確認します。 品質は管理を守り、 資材はキットを用意します。 あなたのパイロットは、 誰が担当しますか？",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "versus", "items": [
        {"label": "All phones first", "sub": "Then boxes, then audio", "icon": "stack", "with": 1},
        {"label": "Small repeating sequences", "sub": "Matched to real demand", "icon": "sequence", "with": "example"}]},
    "p02": {"type": "icons", "items": [
        {"label": "Demand is uneven", "icon": "wave"}, {"label": "Chasing spikes", "sub": "Overtime, stock", "icon": "clock", "tone": "bad"},
        {"label": "Level the releases", "icon": "sequence"}, {"label": "Some buffer", "icon": "box"}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Build it all Monday", "sub": "Overtime, rushed test", "icon": "stack"},
            {"label": "Spread across the week", "sub": "Due date allowed it", "icon": "calendar"}]}},
    "p03": {"type": "flow", "items": [
        {"label": "Mura", "sub": "Uneven releases make peaks", "icon": "wave", "tone": "bad", "with": 0},
        {"label": "Muri", "sub": "Peaks overload people, machines", "icon": "weight", "tone": "bad", "with": 1},
        {"label": "Muda", "sub": "Defects, waiting, inventory", "icon": "trash", "tone": "bad", "with": 2}],
        "then": {"type": "bars", "label": "", "note": "A queue piles up at test", "unit": "units in one day", "with": "example", "items": [
            {"label": "Tester can do", "value": 2000, "tone": "good", "with": "example"},
            {"label": "Released", "value": 3200, "tone": "bad", "with": "example"}]}},
    "p04": {"type": "icons", "items": [
        {"label": "A sensible horizon", "icon": "calendar"}, {"label": "Net demand", "icon": "count"},
        {"label": "÷ production days", "icon": "sequence"}, {"label": "Check it can hold", "icon": "search"}],
        "then": {"type": "stat", "value": 6000, "icon": "chartUp", "label": "good units a day, every day",
                 "unit": "30,000 units of net need ÷ 5 days", "with": "example"}},
    "p05": {"type": "steps", "items": [
        {"label": "Phone", "sub": "P", "with": "example"}, {"label": "Box", "sub": "B", "with": "example"},
        {"label": "Phone", "sub": "P", "with": "example"}, {"label": "Audio", "sub": "A", "with": "example"},
        {"label": "Box", "sub": "B", "with": "example"}, {"label": "Phone", "sub": "P", "with": "example"}]},
    "p06": {"type": "icons", "items": [
        {"label": "TAKT", "sub": "The customer's pace", "icon": "clock", "with": 0},
        {"label": "Net time ÷ good units", "icon": "count", "with": 1},
        {"label": "Pitch", "sub": "Time to release one batch", "icon": "box", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "One unit every 4.2 s", "icon": "clock", "with": "example"},
            {"label": "× a 100-unit batch", "icon": "box", "with": "example"},
            {"label": "= a 7-minute pitch", "icon": "check", "tone": "good", "with": "example"}]}},
    "p07": {"type": "doc", "items": [
        {"label": "Leveling box · shared line", "icon": "calendar", "with": 0},
        {"label": "08:00  Phone · Box · Phone", "icon": "sequence", "with": 1},
        {"label": "08:30  Audio · Box · Phone", "icon": "sequence", "with": 1},
        {"label": "09:00  Next lot: kits ready", "icon": "box", "with": 2},
        {"label": "Missed slot? Visible at once", "icon": "warning", "with": 3}]},
    "p08": {"type": "icons", "items": [
        {"label": "More changeovers", "icon": "sequence", "with": 0},
        {"label": "EPEI", "sub": "Every part every interval", "icon": "calendar", "with": 1},
        {"label": "SMED", "sub": "Setup outside stopped time", "icon": "wrench", "with": 2}],
        "then": {"type": "compare", "before": {"label": "Before", "value": 20}, "after": {"label": "After SMED", "value": 8},
                 "suffix": " min", "unit": "per changeover, six a day", "note": "72 minutes back every day", "with": "example"}},
    "p09": {"type": "bars", "label": "One tester", "value": 300, "note": "short even before losses: add a second tester", "unit": "tests an hour (40% of units need a 12 s test)", "items": [
        {"label": "Tests needed", "value": 343, "tone": "bad", "with": "example"}]},
    "p10": {"type": "icons", "items": [
        {"label": "Kanban signals", "icon": "label"}, {"label": "FIFO lanes", "icon": "sequence"},
        {"label": "WIP limits", "icon": "stack"}, {"label": "Kitting to the pitch", "icon": "tray"}]},
    "p11": {"type": "icons", "items": [
        {"label": "A frozen window", "icon": "lock", "with": 0},
        {"label": "Floor rescheduling", "sub": "Causes chaos", "icon": "warning", "tone": "bad", "with": 1},
        {"label": "Who approves", "icon": "person", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "500 audio wanted early", "icon": "box", "with": "example"},
            {"label": "Check dates, stock, parts, test", "icon": "search", "with": "example"},
            {"label": "Then change the next slots", "icon": "sequence", "tone": "good", "with": "example"}]}},
    "p12": {"type": "icons", "items": [
        {"label": "Output + stability", "icon": "chartUp"}, {"label": "Schedule adherence", "icon": "check"},
        {"label": "WIP days", "icon": "clock"}, {"label": "FPY, downtime, overtime", "icon": "shield"}],
        "then": {"type": "stat", "value": 95, "suffix": "%", "icon": "check", "label": "of scheduled units completed",
                 "unit": "12,000 units of WIP = 2 days of output", "with": "example"}},
    "p13": {"type": "stat", "value": 4.2, "decimals": 1, "suffix": " s", "icon": "clock", "label": "average TAKT, mix 3 : 2 : 1",
            "unit": "phones : set-top boxes : audio", "with": 0,
            "then": {"type": "bars", "label": "", "note": "One pattern about every 4 minutes", "unit": "units in a 60-unit pattern", "with": 1, "items": [
                {"label": "Phones", "value": 30, "with": 1}, {"label": "Boxes", "value": 20, "with": 1},
                {"label": "Audio", "value": 10, "with": 1}]}},
    "p14": {"type": "icons", "items": [
        {"label": "Gross time", "icon": "clock", "tone": "bad"}, {"label": "Equal quantities", "icon": "scale", "tone": "bad"},
        {"label": "Over-planning", "icon": "stack", "tone": "bad"}, {"label": "Skipping first-off", "icon": "warning", "tone": "bad"}]},
    "p15": {"type": "timeline", "items": [
        {"label": "Demand, mix, TAKT, setups", "sub": "Days 1–30", "icon": "clipboard", "with": 1},
        {"label": "Pilot board, kitting, changeovers", "sub": "31–60", "icon": "calendar", "with": 2},
        {"label": "Verify, standardize, expand", "sub": "61–90", "icon": "chartUp", "with": 3}],
        "then": {"type": "icons", "with": "example", "items": [
            {"label": "Planning", "icon": "calendar", "with": "example"}, {"label": "Production", "icon": "wrench", "with": "example"},
            {"label": "Engineering", "icon": "gear", "with": "example"}, {"label": "Quality", "icon": "shield", "with": "example"},
            {"label": "Materials", "icon": "box", "with": "example"}]}},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p06",
        "question": "Kavya needs 3,000 phones, 2,000 boxes and 1,000 audio devices. Which sequence is "
                    "mix-leveled?",
        "options": ["All phones, then all boxes, then all audio", "Phone–Box–Phone–Audio–Box–Phone, repeated",
                    "One of each product, in turn"],
        "correct": 1,
        "explanation": "The repeating pattern follows the 3 : 2 : 1 demand ratio. Big batches create peaks; "
                       "equal quantities ignore the real mix.",
        "q_script": "確認です。 カヴィヤに必要なのは、 スマホ三千台、 ボックス二千台、 オーディオ機器千台です。 構成を平準化した順番は？ 少し考えてみましょう。",
        "a_script": "繰り返しパターンです。 スマホ・ボックス・スマホ、 オーディオ・ボックス・スマホ。 需要の比率どおり。 同数では、 実需を無視します。",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "A customer suddenly wants 500 audio devices early. What should Kavya do FIRST?",
        "options": ["Insert them in the very next slot", "Check due dates, stock, parts and test capacity, then change the slots",
                    "Refuse — the schedule is frozen", "Add overtime and build them all today"],
        "correct": 1,
        "explanation": "Check the impact first, then change the next release slots using the agreed rules. "
                       "Jumping the queue blindly, or refusing outright, both cause trouble.",
        "q_script": "もう一問、 状況問題です。 お客様が急に、 オーディオ機器五百台の前倒しを求めます。 カヴィヤがまずすべきことは？ 考えてみましょう。",
        "a_script": "まず影響を確認します。 納期と完成品在庫、 部品と検査能力です。 それから合意したルールで、 次の投入枠を変えます。 やみくもな割り込みも、 きっぱり断るのも、 "
                    "どちらも問題を起こします。",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
