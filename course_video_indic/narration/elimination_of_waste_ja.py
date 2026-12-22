"""elimination_of_waste in Japanese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Japanese neural female voice (ja-JP-NanamiNeural).

  bash tools/build_hindi.sh elimination_of_waste_ja --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "ew_ja"
NAME = "elimination_of_waste_ja"
LANG = "ja"
VOICE = "ja-JP-NanamiNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Japanese script for the voice. Longest first.
SPOKEN = {
    "Elimination of Waste": "ムダ取り",
    "TIMWOODS": "ティムウッズ",
    "Pareto": "パレート",
    "Gemba": "現場",
    "Muda": "ムダ",
    "ECRS": "ECRS",
    "FMEA": "FMEA",
    "SOP": "SOP",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "毎月、 千五百台のサウンドバーが、 手直しに戻っていました。 修理は一台四十二ルピー。 誰も合計していませんでした。 よくある話ですね。 このレッスンでは、 "
    "ムダ取りを学びます。 お客様がお金を払わない仕事を見つけ、 原因を取り除き、 効果を証明する方法です。 サウンドバーラインの製造課長、 ディーパックを追います。"
)
OUTRO_SCRIPT = (
    "では、 覚えておく三つのこと。 ムダとは、 お客様が払わないもの。 ただし安全や品質の検査は別です。 意見ではなく、 現場で事実から見つけます。 原因を取り除き、 "
    "効果を証明し、 維持します。 今週の行動です。 三十分ラインを歩き、 三つのムダを事実で書き出しましょう。 このレッスン、 お疲れさまでした。 次は、 FMEA、 "
    "故障モード影響解析を学びます。"
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What Waste Really Is",
        "points": [("Uses resources, adds no customer value", "ムダとは"),
                   ("Not one-time cost cutting", "ムダ取りは"),
                   ("Remove the cause, prevent it returning", "真の原因を取り除き")],
        "example": "Deepak's line: 1,500 soundbars reworked every month.",
        "example_cue": "ディーパックのラインでは",
        "script": "まず定義です。 ムダとは、 時間、 場所、 材料、 労力を使うのに、 お客様に価値を生まない活動です。 ムダ取りは、 一度きりのコスト削減ではありません。 ムダを見つけ、 "
                  "真の原因を取り除き、 再発を防ぎます。 ディーパックのラインでは、 毎月千五百台が手直しでした。 では、 価値とムダをどう見分けるのでしょう？",
    },
    {
        "key": "p02", "num": 2, "title": "The Value Test",
        "points": [("Changes the product", "製品を変えること"),
                   ("The customer would pay for it", "お客様がその変化にお金を払うこと"),
                   ("Done right, the first time", "一回で正しくできること"),
                   ("Else: necessary, or pure waste", "それ以外は")],
        "example": "Fitting the speaker: value. Re-fitting it after a rattle: pure waste.",
        "example_cue": "スピーカーの取付けは価値です",
        "script": "簡単な価値テストを使います。 価値があるのは、 三つが揃うときだけです。 製品を変えること。 お客様がその変化にお金を払うこと。 そして、 一回で正しくできること。 "
                  "それ以外は、 法定検査のような必要な作業か、 純粋なムダです。 スピーカーの取付けは価値です。 異音後の付け直しは純粋なムダです。 あなたの一日の何割が合格しますか？",
    },
    {
        "key": "p03", "num": 3, "title": "Why It Matters",
        "points": [("Faster flow, shorter lead time", "仕事が速く流れ"),
                   ("Fewer defects and less rework", "不良が減れば"),
                   ("Capacity released, no new spend", "新たな投資なしで"),
                   ("Ideas from the people doing the work", "人が自分のアイデアを使えます")],
        "example": "Deepak's target: free capacity for a new model, without adding a shift.",
        "example_cue": "ディーパックは",
        "script": "なぜ必要か。 ムダが能力を隠すからです。 取り除けば、 仕事が速く流れ、 リードタイムが縮みます。 不良が減れば、 手直しも返品も減ります。 新たな投資なしで、 人、 機械、 "
                  "場所、 お金が空きます。 そして、 人が自分のアイデアを使えます。 ディーパックは、 シフトを増やさずに、 新モデルの余地が必要でした。 あなたの余力は、 "
                  "どこから生まれますか？",
    },
    {
        "key": "p04", "num": 4, "title": "Three Guardrails",
        "points": [("Safety and quality checks aren't waste", "リスク審査の承認なしに"),
                   ("Don't push waste onto someone else", "ムダを他のシフト"),
                   ("People are never the waste", "人は決してムダではありません")],
        "example": "The final audio test stays. It protects the customer.",
        "example_cue": "ディーパックのラインでは",
        "script": "削る前に、 三つの約束です。 リスク審査の承認なしに、 安全や品質の検査をムダと呼ばないこと。 ムダを他のシフト、 仕入先、 お客様に押し付けないこと。 移すのは、 "
                  "取り除くことではありません。 そして、 人は決してムダではありません。 ムダなのは使われない技能です。 ディーパックのラインでは、 最終音響テストは残します。 "
                  "全てのお客様を守るからです。 では、 どのムダを探すのでしょう？",
    },
    {
        "key": "p05", "num": 5, "title": "The Eight Wastes",
        "points": [("Transport, inventory, motion, waiting", "運搬、 在庫、 動作、 手待ち"),
                   ("Overproduction, overprocessing", "次に作りすぎと"),
                   ("Defects, unused skills", "不良と")],
        "example": "Remember them as TIMWOODS.",
        "example_cue": "ティムウッズと覚えましょう",
        "script": "リーンでは、 ムダを八種類に分けます。 ムダのレッスンでまた出会います。 運搬、 在庫、 動作、 手待ち。 次に作りすぎと、 加工しすぎ、 つまりお客様の必要以上の作業です。 "
                  "最後に、 不良と、 使われない技能。 ティムウッズと覚えましょう。 どれも、 あなたのラインを含め、 どこかに隠れています。 本当の技は、 名前を言うことではありません。 "
                  "自分のラインで見えることです。 では、 どう見るのでしょう？",
    },
    {
        "key": "p06", "num": 6, "title": "The Waste Walk",
        "points": [("Go to the gemba during normal work", "普段の生産中に現場へ行きます"),
                   ("Record facts, never blame", "事実を書き"),
                   ("Where, what, how long, how often", "どこで")],
        "example": "Fact: “Four operators waited 12 minutes for missing grilles.” Opinion: “Stores is always "
                   "late.”",
        "example_cue": "この二つを比べてください",
        "script": "ムダ歩きをしましょう。 視察の時ではなく、 普段の生産中に現場へ行きます。 事実を書き、 人を責めないこと。 どこで、 どの製品で、 何分、 何回かを記録します。 人、 部品、 "
                  "書類を見ます。 この二つを比べてください。 作業者四人が、 欠品のグリルを十二分待った。 または、 倉庫はいつも遅い。 前者だけが、 どこを見るかと、 その大きさを教えます。 "
                  "実際に直せるのはどちらですか？",
    },
    {
        "key": "p07", "num": 7, "title": "What Deepak Found",
        "points": [("Waiting for late kits", "作業者は"),
                   ("Reaching and walking for tools", "ドライバーに手を伸ばし"),
                   ("A duplicate barcode scan", "同じバーコードを"),
                   ("Rework: buzzing soundbars", "でも最大のものは手直しでした")],
        "example": "Rework was the biggest: 1,500 buzzing soundbars a month.",
        "example_cue": "でも最大のものは手直しでした",
        "script": "一時間で、 ディーパックのチームは、 一ページを埋めました。 作業者は、 遅れて届くキットを待っていました。 毎サイクル、 ドライバーに手を伸ばし、 歩いていました。 "
                  "梱包では、 同じバーコードを、 二つのシステムで二回読んでいました。 でも最大のものは手直しでした。 毎月千五百台がビビり音テストに落ち、 修理台へ戻りました。 "
                  "本当に価値のある時間は、 どう測るのでしょう？",
    },
    {
        "key": "p08", "num": 8, "title": "Measure the Flow",
        "points": [("Flow efficiency = value time ÷ lead time", "流れ効率は"),
                   ("18 min of value in 240 min", "そのうち十八分だけ"),
                   ("Only 7.5% of the time adds value", "流れ効率は七・五パーセントです")],
        "example": "A soundbar spends 4 hours in the plant. Only 18 minutes change it.",
        "example_cue": "サウンドバーは",
        "script": "数字にしましょう。 流れ効率は、 付加価値時間を、 総リードタイムで割ったものです。 サウンドバーは、 工場内に四時間います。 実際に変わるのは、 そのうち十八分だけ。 "
                  "流れ効率は七・五パーセントです。 残りは、 待ち、 移動、 確認、 修理です。 慌てないで。 最初は普通です。 では、 どのムダから攻めますか？",
    },
    {
        "key": "p09", "num": 9, "title": "Find the Root Cause",
        "points": [("Pareto: pick the biggest loss", "パレートを使い"),
                   ("Ask why, with evidence", "証拠でなぜを問います"),
                   ("Fix the cause, not the symptom", "原因を直します")],
        "example": "Root cause: no fixed route for the speaker wire, so it touched the cone.",
        "example_cue": "線の決まった経路がなく",
        "script": "パレートを使い、 最大の損失から選びます。 ディーパックの場合は手直しでした。 次に、 証拠でなぜを問います。 なぜビビり音が？ スピーカー線がコーンに触れていた。 なぜ？ "
                  "線の決まった経路がなく、 作業者ごとに置き方が違った。 それは工程の原因で、 不注意な人ではありません。 症状ではなく、 原因を直します。 では、 どの対策を選びますか？",
    },
    {
        "key": "p10", "num": 10, "title": "Countermeasures: ECRS",
        "points": [("Eliminate the unnecessary", "不要なものを排除"),
                   ("Combine tasks or checks", "一緒にすべき作業や検査を結合"),
                   ("Rearrange sequence or layout", "順序やレイアウトを入替え"),
                   ("Simplify what's left", "残りを簡素化し")],
        "example": "A wire-routing clip, kit carts at the line, one scan instead of two.",
        "example_cue": "ディーパックのチームは",
        "script": "ECRSで考えます。 不要なものを排除。 一緒にすべき作業や検査を結合。 順序やレイアウトを入替え。 残りを簡素化し、 目で見えるように。 ディーパックのチームは、 "
                  "三つの変更を選びました。 スピーカー線を一方向にだけ通す、 小さなクリップ。 毎時ラインへ届くキット台車。 梱包のスキャンを二回から一回に。 それぞれ、 "
                  "ECRSのどれでしょう？",
    },
    {
        "key": "p11", "num": 11, "title": "The Cost of Defects",
        "points": [("Internal: scrap, rework, retest", "内部の失敗は"),
                   ("External: returns, warranty, freight", "外部の失敗は"),
                   ("Every repair hides more waste", "そして修理のたびに")],
        "example": "Rework: ₹42 per soundbar, 1,500 a month.",
        "example_cue": "手直し一回が四十二ルピー",
        "script": "不良は最も高くつくムダです。 内部の失敗は、 廃棄、 手直し、 再検査、 ライン停止です。 外部の失敗は、 返品、 保証請求、 緊急輸送です。 そして修理のたびに、 運搬、 "
                  "手待ち、 書類というムダが隠れます。 ビビり音の製品は、 開けて、 線を直し、 再検査し、 再記録されました。 ディーパックのラインでは、 手直し一回が四十二ルピー。 "
                  "月千五百台で、 すぐに膨らみます。 では、 クリップは効いたのでしょうか？",
    },
    {
        "key": "p12", "num": 12, "title": "The Results",
        "points": [("Rework: 1,500 down to 300 a month", "手直しは"),
                   ("First pass yield up to 99%", "直行率は九十九パーセントに上がりました"),
                   ("Reaching for tools: 22 s down to 13 s", "工具を取る時間は")],
        "example": "Same people, same shift. Room for the new model.",
        "example_cue": "同じ人",
        "script": "効きました。 四週間の試行の後です。 手直しは、 月千五百台から三百台に減りました。 直行率は九十九パーセントに上がりました。 キット台車と手元の工具で、 工具を取る時間は、 "
                  "一サイクル二十二秒から十三秒に減りました。 同じ人、 同じシフトで、 新モデルの余地もできました。 では、 お金にするといくらでしょう？",
    },
    {
        "key": "p13", "num": 13, "title": "Proving the Money",
        "points": [("Savings = avoided cost − cost of the fix", "節約額は"),
                   ("Separate hard savings from capacity", "確かな節約と"),
                   ("Finance confirms the numbers", "数字は経理が確認すべきです")],
        "example": "1,200 fewer reworks × ₹42 × 12 months ≈ ₹6 lakh. Minus ₹1.2 lakh for the fix: ≈ ₹4.8 "
                   "lakh net.",
        "example_cue": "月千二百件の手直し減",
        "script": "節約額は、 避けたコストから、 対策費を引いたものです。 月千二百件の手直し減、 一件四十二ルピー、 一年分。 約六ラークルピーです。 クリップ、 台車、 システム変更で、 "
                  "約一・二ラーク。 初年度の純効果は約四・八ラークです。 確かな節約と、 空いた能力は分けましょう。 数字は経理が確認すべきです。 どう定着させるのでしょう？",
    },
    {
        "key": "p14", "num": 14, "title": "Make It Stick",
        "points": [("Update SOP, layout, training", "SOPとレイアウトと教育を更新します"),
                   ("Daily board: target, actual, gap, action", "毎日のボードに"),
                   ("Audit at 7, 30 and 90 days", "九十日で監査します")],
        "example": "Deepak's day-30 audit: one shift had stopped using the clip. Fixed the same day.",
        "example_cue": "三十日目",
        "script": "新しいやり方を、 普通のやり方にします。 SOPとレイアウトと教育を更新します。 毎日のボードに、 目標、 実績、 差、 対策と担当者を示します。 七日、 三十日、 "
                  "九十日で監査します。 ずれは静かに進むからです。 三十日目、 一つのシフトが、 クリップを使わなくなっていました。 ディーパックのチームが見つけ、 その日に直しました。 "
                  "あなたの監査なら、 気づけたでしょうか？",
    },
    {
        "key": "p15", "num": 15, "title": "Your 30-Day Plan",
        "points": [("Days 1–7: pick a product, walk, map", "最初の一週間で"),
                   ("Days 8–18: Pareto, root cause, pilot", "次の十一日で"),
                   ("Days 19–30: measure, standardize, audit", "最後の十二日で")],
        "example": "Then share it: other lines copy what worked, after checking it fits.",
        "example_cue": "そして共有し",
        "script": "今日から始められる三十日計画です。 最初の一週間で、 製品群を一つ選び、 現場を歩き、 流れを描きます。 次の十一日で、 パレートを使い、 真の原因を見つけ、 "
                  "小さな試行をします。 最後の十二日で、 結果を測り、 標準を更新し、 監査します。 そして共有し、 他のラインがまねできるように。 最初に歩くのは、 どの製品ですか？",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "No customer value", "icon": "trash", "tone": "bad", "with": 0},
        {"label": "Not one-off cuts", "icon": "calendar", "with": 1},
        {"label": "Remove the cause", "icon": "key", "tone": "good", "with": 2}],
        "then": {"type": "stat", "value": 1500, "icon": "wave", "label": "soundbars reworked every month",
                 "unit": "Deepak's line", "with": "example"}},
    "p02": {"type": "steps", "items": [
        {"label": "Changes the product", "with": 0},
        {"label": "Customer would pay", "with": 1},
        {"label": "Right first time", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Re-fit after a rattle", "sub": "Pure waste", "icon": "wrench", "tone": "bad", "with": "example"},
            {"label": "Fit the speaker", "sub": "Value", "icon": "wave", "tone": "good", "with": "example"}]}},
    "p03": {"type": "icons", "items": [
        {"label": "Faster flow", "icon": "chartDown", "with": 0},
        {"label": "Fewer defects", "icon": "check", "with": 1},
        {"label": "Capacity freed", "icon": "box", "with": 2},
        {"label": "People's ideas", "icon": "person", "tone": "good", "with": 3}]},
    "p04": {"type": "icons", "items": [
        {"label": "Keep safety & quality checks", "icon": "shield", "tone": "good", "with": 0},
        {"label": "Don't shift waste", "icon": "sequence", "with": 1},
        {"label": "People aren't waste", "icon": "person", "with": 2}]},
    "p05": {"type": "icons", "items": [
        {"label": "Transport", "icon": "sequence", "with": 0},
        {"label": "Inventory", "icon": "stack", "with": 0},
        {"label": "Motion", "icon": "walk", "with": 0},
        {"label": "Waiting", "icon": "clock", "with": 0},
        {"label": "Overproduction", "icon": "box", "with": 1},
        {"label": "Overprocessing", "icon": "gear", "with": 1},
        {"label": "Defects", "icon": "cross", "with": 2},
        {"label": "Unused skills", "icon": "person", "with": 2}]},
    "p06": {"type": "flow", "items": [
        {"label": "Normal production", "icon": "walk", "with": 0},
        {"label": "Facts, no blame", "icon": "clipboard", "with": 1},
        {"label": "Where · how long · how often", "icon": "clock", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "“Stores is always late”", "sub": "Opinion", "icon": "cross", "tone": "bad", "with": "example"},
            {"label": "“4 waited 12 min for grilles”", "sub": "Fact", "icon": "check", "tone": "good", "with": "example"}]}},
    "p07": {"type": "icons", "items": [
        {"label": "Late kits", "icon": "clock", "tone": "bad", "with": 0},
        {"label": "Reaching for tools", "icon": "walk", "tone": "bad", "with": 1},
        {"label": "Double scan", "icon": "barcode", "tone": "bad", "with": 2},
        {"label": "Buzzing soundbars", "icon": "wave", "tone": "bad", "with": 3}]},
    "p08": {"type": "compare", "before": {"label": "Lead time", "value": 240}, "after": {"label": "Value-added", "value": 18},
            "unit": "minutes per soundbar", "note": "Flow efficiency 7.5%", "with": 1},
    "p09": {"type": "steps", "items": [
        {"label": "Soundbars buzz", "with": 1},
        {"label": "Wire touches the cone", "with": 1},
        {"label": "No fixed wire route", "with": "example"}]},
    "p10": {"type": "steps", "items": [
        {"label": "Eliminate", "with": 0}, {"label": "Combine", "with": 1},
        {"label": "Rearrange", "with": 2}, {"label": "Simplify", "with": 3}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Wire-routing clip", "icon": "shape", "tone": "good", "with": "example"},
            {"label": "Hourly kit carts", "icon": "box", "with": "example"},
            {"label": "One scan, not two", "icon": "barcode", "with": "example"}]}},
    "p11": {"type": "icons", "items": [
        {"label": "Internal", "sub": "Scrap, rework, retest", "icon": "trash", "tone": "bad", "with": 0},
        {"label": "External", "sub": "Returns, warranty", "icon": "box", "tone": "bad", "with": 1},
        {"label": "Hidden", "sub": "Handling, waiting, paperwork", "icon": "clock", "tone": "bad", "with": 2}],
        "then": {"type": "stat", "value": 42, "prefix": "₹", "icon": "wrench", "label": "per rework",
                 "unit": "1,500 reworks a month", "with": "example"}},
    "p12": {"type": "compare", "before": {"label": "Before", "value": 1500}, "after": {"label": "After", "value": 300},
            "unit": "soundbars reworked a month", "note": "FPY 99% · tool reach 22 s → 13 s", "with": 0},
    "p13": {"type": "stat", "value": 4.8, "decimals": 1, "prefix": "₹", "suffix": " lakh", "icon": "chartUp",
            "label": "net benefit, first year", "unit": "₹6 lakh avoided − ₹1.2 lakh for the fix", "with": "example"},
    "p14": {"type": "timeline", "items": [
        {"label": "Standard updated", "sub": "Day 0", "icon": "clipboard", "with": 0},
        {"label": "Audit", "sub": "Day 7", "icon": "search", "with": 2},
        {"label": "Drift caught", "sub": "Day 30", "icon": "warning", "with": "example"},
        {"label": "Audit", "sub": "Day 90", "icon": "check", "tone": "good", "with": 2}]},
    "p15": {"type": "timeline", "items": [
        {"label": "Walk and map", "sub": "Days 1–7", "icon": "walk", "with": 0},
        {"label": "Cause and pilot", "sub": "Days 8–18", "icon": "search", "with": 1},
        {"label": "Prove and hold", "sub": "Days 19–30", "icon": "check", "tone": "good", "with": 2}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "A product spends 300 minutes in the plant, but only 30 minutes change it. What is the "
                    "flow efficiency?",
        "options": ["10%", "30%", "90%"],
        "correct": 0,
        "explanation": "Flow efficiency = value-added time ÷ total lead time = 30 ÷ 300 = 10%. The other 90% is "
                       "waiting, moving, checking or fixing.",
        "q_script": "確認です。 製品が工場に三百分います。 実際に変わるのは三十分だけ。 流れ効率は？ 少し考えてください。",
        "a_script": "十パーセントです。 付加価値時間を、 総リードタイムで割ります。 残りは、 待ち、 移動、 確認、 修理です。",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "To cut cycle time, a team proposes removing the final audio test. What should happen?",
        "options": ["Remove it: tests don't change the product",
                    "Keep it unless a risk review approves, and cut the defects it catches",
                    "Move the test to the customer's site"],
        "correct": 1,
        "explanation": "Required quality checks aren't waste to cut on a whim. Keep the test unless a risk "
                       "review approves a change, and attack the defects behind it. Moving it to the customer "
                       "only shifts the waste.",
        "q_script": "もう一問、 場面の問題です。 サイクルタイム短縮のため、 チームが、 最終音響テストを外したいと言います。 どうすべきでしょう？ 考えてみてください。",
        "a_script": "リスク審査が変更を承認しない限り、 テストは残します。 そして、 テストが見つける不良を攻めます。 お客様に移しても、 ムダが移るだけです。",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
