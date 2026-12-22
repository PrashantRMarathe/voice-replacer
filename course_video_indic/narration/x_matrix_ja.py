"""x_matrix in Japanese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Japanese neural female voice (ja-JP-NanamiNeural).

  bash tools/build_hindi.sh x_matrix_ja --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "xm_ja"
NAME = "x_matrix_ja"
LANG = "ja"
VOICE = "ja-JP-NanamiNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Japanese script for the voice. Longest first.
SPOKEN = {
    "Hoshin Kanri": "方針管理",
    "X-Matrix": "Xマトリックス",
    "Yamazumi": "山積み",
    "Kaizen": "改善",
    "RACI": "レイシー",
    "KPI": "KPI",
    "BOM": "BOM",
    "SMED": "シングル段取り",
    "IT": "IT",
    "Plan": "計画",
    "Check": "評価",
    "Act": "改善",
    "Do": "実行",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "改善プロジェクトが四十件。 どのチームも忙しい。 それでも納期は、 四半期ごとに遅れました。 よくある話ですね。 このレッスンでは、 Xマトリックスを学びます。 "
    "方針管理の核となる、 一枚の表です。 少数の大きな目標を、 プロジェクトと数字に結びつけます。 電子機器工場の製造部長、 アルジュンが、 案件を絞り込む様子を追います。"
)
OUTRO_SCRIPT = (
    "覚えておくことは三つです。 願望リストではなく、 本当の優先事項を少数選ぶ。 すべての目標を、 プロジェクト・KPI・担当者一人に結ぶ。 表だけでなく数字が動くよう、 "
    "正直に見直す。 今週の行動です。 自分の職場の目標を一つ、 活動ではなく成果として書きましょう。 このレッスン、 お疲れさまでした。 次はラインの作業を均等にする、 "
    "山積みを学びます。"
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "X-Matrix & Hoshin Kanri",
        "points": [("Your whole strategy on one page", "戦略全体を一枚にまとめます"),
                   ("Objectives → goals → projects → targets → owners", "長期の目標"),
                   ("A short list of real actions", "その役目は"),
                   ("Not a chart for the wall", "壁に飾るカラフルな図ではありません")],
        "example": "Arjun wants reliable delivery and fewer defects. Can he trace that goal to work on the "
                   "floor?",
        "example_cue": "アルジュンの願いは",
        "script": "考え方はこうです。 Xマトリックスは、 戦略全体を一枚にまとめます。 長期の目標、 今年の目標、 改善プロジェクト、 測れる目標値、 担当者を結びます。 その役目は、 "
                  "戦略を実際の行動リストに変えることです。 壁に飾るカラフルな図ではありません。 アルジュンの願いは、 確実な納期と不良の削減です。 その目標を、 "
                  "現場の仕事までたどれるでしょうか？ まず手法の由来を見ましょう。",
    },
    {
        "key": "p02", "num": 2, "title": "Origins & Alignment",
        "points": [("Hoshin Kanri: direction management", "おおよそ、 方向の管理という意味です"),
                   ("Aligns direction with daily work", "目指す方向と、 毎日の行動をそろえます"),
                   ("Limit priorities to what you can resource", "優先事項は、 資源を割ける数に絞りましょう"),
                   ("Two-way, not top-down", "対話は一方通行でなく、 双方向にします")],
        "example": "Arjun's site ran dozens of local Kaizens — only a few truly helped customer delivery.",
        "example_cue": "工場では、 改善を何十件も進めていました",
        "script": "方針管理は、 日本の手法です。 おおよそ、 方向の管理という意味です。 目指す方向と、 毎日の行動をそろえます。 Xマトリックスは、 その整合を描いた図です。 "
                  "アルジュンが見つけた落とし穴です。 工場では、 改善を何十件も進めていました。 顧客の納期に効いたのは、 ほんの数件でした。 優先事項は、 資源を割ける数に絞りましょう。 "
                  "対話は一方通行でなく、 双方向にします。 では表には、 何を書くのでしょう？",
    },
    {
        "key": "p03", "num": 3, "title": "Four Core Quadrants",
        "points": [("Breakthrough objectives: 3–5 years", "一つ目は、 三年から五年先の突破目標"),
                   ("Annual objectives: this year", "二つ目は、 今年必要な年間目標"),
                   ("Improvement projects", "三つ目は、 成果を変える改善プロジェクト"),
                   ("KPIs and targets: the proof", "四つ目は、 効果を示すKPIと目標値です")],
        "example": "Arjun's chain runs from world-class quality down to one yield target.",
        "example_cue": "アルジュンのつながりは",
        "script": "Xマトリックスには、 つながった四つの部分があります。 一つ目は、 三年から五年先の突破目標。 二つ目は、 今年必要な年間目標。 三つ目は、 成果を変える改善プロジェクト。 "
                  "四つ目は、 効果を示すKPIと目標値です。 担当者は、 責任の表に並びます。 型は様々なので、 必ず凡例を付けます。 アルジュンのつながりは、 世界一の品質から、 "
                  "一つの歩留まり目標まで続きます。 上から始めましょう。",
    },
    {
        "key": "p04", "num": 4, "title": "Breakthrough Objectives",
        "points": [("A few big outcomes: 3 to 5", "三つから五つ選び"),
                   ("Result, horizon, today's baseline", "結果・期間・現在の基準値を書きます"),
                   ("Check for goals that fight", "速さと安全のように")],
        "example": "Arjun's outcome: cut customer returns by two thirds, while output grows.",
        "example_cue": "アルジュンは、 明確な成果を一つ書きました",
        "script": "突破目標は、 日々の改善を超える、 少数の大きな成果です。 三つから五つ選び、 願望リストにしません。 結果・期間・現在の基準値を書きます。 速さと安全のように、 "
                  "ぶつかる目標がないか確認します。 アルジュンは、 明確な成果を一つ書きました。 生産を増やしつつ、 顧客の返品を三分の二減らす。 活動ではなく、 結果です。 "
                  "測ることができます。 では今年の分に、 どう分けるのでしょう？",
    },
    {
        "key": "p05", "num": 5, "title": "Annual Objectives",
        "points": [("Measurable results for this year", "年間目標は、 その方向を、 今年測れる結果に変えます"),
                   ("Baseline, target, period, data source", "基準値・目標・期間・データ元を決めます"),
                   ("Catchball: test feasibility together", "次はキャッチボールです")],
        "example": "Year one: part of the returns drop, agreed after studying field failures.",
        "example_cue": "一年目にアルジュンが目指すのは",
        "script": "年間目標は、 その方向を、 今年測れる結果に変えます。 切りのいい数字を配るだけではいけません。 基準値・目標・期間・データ元を決めます。 リストは短くします。 "
                  "次はキャッチボールです。 目標が本当に実現できるか、 チームとやり取りして確かめます。 一年目にアルジュンが目指すのは、 減少の一部だけです。 "
                  "チームは市場不良を調べてから合意しました。 どのプロジェクトで達成しますか？",
    },
    {
        "key": "p06", "num": 6, "title": "Improvement Projects",
        "points": [("Problem, scope, owner, milestones, check", "良いものには"),
                   ("More inspection rarely = breakthrough", "検査を増やしても"),
                   ("Choose on evidence: impact vs effort", "根拠で選び")],
        "example": "A barcode-to-BOM interlock blocks wrong components — success claimed only when tests and "
                   "defect data agree.",
        "example_cue": "アルジュンの電話機ラインでは",
        "script": "プロジェクトは、 年間目標を動かす変化です。 良いものには、 問題・範囲・担当者・節目、 そして検証方法があります。 よくある間違いがあります。 検査を増やしても、 "
                  "突破はまず生まれません。 根拠で選び、 効果を手間・費用・リスクと比べます。 アルジュンの電話機ラインでは、 バーコードと部品表の連動で、 誤部品を止めます。 成功と言うのは、 "
                  "試験と不良データが一致した時だけです。 効果はどう確かめますか？",
    },
    {
        "key": "p07", "num": 7, "title": "Leading & Lagging KPIs",
        "points": [("Lagging: results already got", "遅行指標は、 すでに出た結果を測ります"),
                   ("Leading: conditions that predict them", "先行指標は、 結果を予測する条件を測ります"),
                   ("Define denominator and data source", "それぞれの分母とデータ元を決めます"),
                   ("Don't reward redefined numbers", "決して評価しません")],
        "example": "On Arjun's line, 98% of units pass first time.",
        "example_cue": "アルジュンのラインでは",
        "script": "そこでKPIです。 遅行指標は、 すでに出た結果を測ります。 直行率・返品・納期遵守率などです。 先行指標は、 結果を予測する条件を測ります。 監査・段取り確認・教育などです。 "
                  "両方必要です。 それぞれの分母とデータ元を決めます。 定義を変えただけで良くなった数字は、 決して評価しません。 アルジュンのラインでは、 九十八パーセントが一回で合格します。 "
                  "各プロジェクトは、 各数字にどれほど効くのでしょう？",
    },
    {
        "key": "p08", "num": 8, "title": "Correlation Strength",
        "points": [("Symbols show link strength", "マトリックスは記号で"),
                   ("Agree the legend first", "まず凡例を決めます"),
                   ("Score the link, not importance", "結びつきを採点します"),
                   ("Look for gaps and over-claims", "次に抜けを探します")],
        "example": "Arjun's fixture interlock strongly cuts wrong parts — and barely touches energy use.",
        "example_cue": "アルジュンの治具連動は",
        "script": "マトリックスは記号で、 二つの項目の結びつきの強さを示します。 黒丸は強、 白丸は中が多いです。 共通の決まりはないので、 まず凡例を決めます。 項目の重要さではなく、 "
                  "結びつきを採点します。 次に抜けを探します。 プロジェクトのない年間目標はありますか？ 何にでも効くと言うプロジェクトは？ アルジュンの治具連動は、 誤部品を強く減らします。 "
                  "エネルギーにはほぼ効きません。 では実行を、 確かめるのは誰でしょう？",
    },
    {
        "key": "p09", "num": 9, "title": "Ownership & Catchball",
        "points": [("One accountable owner each", "各目標とプロジェクトに"),
                   ("Name supporting teams", "支援チームも明記します"),
                   ("RACI: responsible, accountable, consulted, informed", "実行責任・説明責任・相談先・報告先は誰か"),
                   ("Owner needs budget and authority", "責任者に")],
        "example": "Set-top box test automation: Engineering, Production, Quality and IT help — one project "
                   "leader stays accountable.",
        "example_cue": "アルジュンのセットトップボックス",
        "script": "担当があいまいだと、 目標は失敗します。 各目標とプロジェクトに、 責任者を一人決めます。 支援チームも明記します。 これがレイシーの考え方です。 "
                  "実行責任・説明責任・相談先・報告先は誰か？ 責任者に、 障害を取り除く、 予算と権限があるか確かめます。 アルジュンのセットトップボックス、 試験の自動化では、 "
                  "技術・製造・品質・ITが協力します。 でも責任者は一人のリーダーです。 止まったら、 誰に聞くか分かります。",
    },
    {
        "key": "p10", "num": 10, "title": "Construction Workshop",
        "points": [("Gather evidence first", "ワークショップの前に"),
                   ("Scope, baseline, objectives, outcomes", "範囲と基準値を決めます"),
                   ("High-impact projects, each with a KPI", "効果の大きいプロジェクトを選び"),
                   ("Score links, assign owners, set reviews", "最後は結びつきを採点し")],
        "example": "In Arjun's workshop, three departments linked projects to one delivery target.",
        "example_cue": "アルジュンのワークショップでは",
        "script": "戦略から実際の仕事へと、 表を作ります。 ワークショップの前に、 顧客・実績・能力・コストの根拠を集めます。 そして一歩ずつ進めます。 範囲と基準値を決めます。 "
                  "少数の突破目標を選びます。 今年の成果を決めます。 効果の大きいプロジェクトを選び、 それぞれにKPIを付けます。 最後は結びつきを採点し、 担当を決め、 "
                  "見直しの間隔を決めます。 アルジュンのワークショップでは、 三部門が、 一つの納期目標につなげました。 完成形は？",
    },
    {
        "key": "p11", "num": 11, "title": "Worked Example",
        "points": [("Delivery 90% → 98%", "今年の納期遵守率は"),
                   ("First-pass yield → 99%", "直行率は九十九パーセントまで上げます"),
                   ("Changeover 50 → 20 minutes", "段取り替えは五十分から二十分へ"),
                   ("Planning, Quality, Engineering own one each", "納期は計画、 歩留まりは品質")],
        "example": "Projects: a readiness dashboard, a barcode interlock and a SMED pilot.",
        "example_cue": "プロジェクトは、 準備ダッシュボード",
        "script": "アルジュンの完成した表です。 数字は研修用の仮定です。 突破目標は、 確実な納期、 不良の予防、 柔軟な能力です。 今年の納期遵守率は、 九十から九十八パーセントへ。 "
                  "直行率は九十九パーセントまで上げます。 段取り替えは五十分から二十分へ。 プロジェクトは、 準備ダッシュボード、 バーコード連動、 シングル段取りの試行です。 納期は計画、 "
                  "歩留まりは品質、 段取りは技術が持ちます。 つながりが見えますか？",
    },
    {
        "key": "p12", "num": 12, "title": "Review Cadence — PDCA",
        "points": [("A living tool: Plan, Do, Check, Act", "Plan, Do, Check"),
                   ("Daily / weekly: exceptions, milestones", "毎日と毎週は"),
                   ("Monthly: KPI trends and risks", "毎月の見直しでは"),
                   ("Quarterly: still supports strategy?", "四半期ごとに")],
        "example": "Yield stalled even after training — so Arjun checked whether the process control really "
                   "changed.",
        "example_cue": "教育を終えても",
        "script": "Xマトリックスは、 ポスターではなく生きた道具です。 計画・実行・評価・改善の流れで見直します。 結果を目標と比べ、 差の原因を探し、 調整します。 毎日と毎週は、 "
                  "例外と節目を追います。 毎月の見直しでは、 KPIの傾向とリスクを見ます。 四半期ごとに、 各プロジェクトが戦略に役立つか問います。 アルジュンの学びです。 教育を終えても、 "
                  "歩留まりは停滞しました。 工程管理が本当に変わったか確認しました。 避けるべき落とし穴は？",
    },
    {
        "key": "p13", "num": 13, "title": "Do's & Don'ts",
        "points": [("A few measurable outcomes, clear owners", "だから明確な担当者と"),
                   ("Check causal links and resources", "因果のつながりと"),
                   ("Not everything 'strongly linked'", "でも全プロジェクトを"),
                   ("Finished project ≠ delivered benefit", "完了したプロジェクトを")],
        "example": "One project was marked complete, yet complaints held steady.",
        "example_cue": "アルジュンの案件は完了扱いでも",
        "script": "この表は、 すぐに死んだ書類になります。 目標が多すぎ、 言葉があいまいで、 結びつきが未確認だとそうなります。 だから明確な担当者と、 測れる成果を少数に保ちます。 "
                  "因果のつながりと、 裏付けの資源を確かめます。 でも全プロジェクトを、 全KPIに強く結ぶのはやめます。 完了したプロジェクトを、 効果と見なさないこと。 "
                  "基準値をこっそり書き換えないこと。 アルジュンの案件は完了扱いでも、 苦情は減りませんでした。 本当の価値をどう証明しますか？",
    },
    {
        "key": "p14", "num": 14, "title": "Cost–Benefit Math",
        "points": [("On-time delivery = on time ÷ total due", "納期遵守率は"),
                   ("Relative drop = drop ÷ old rate", "相対削減は"),
                   ("Payback = investment ÷ monthly savings", "回収期間は")],
        "example": "Defects 2% → 1.2% sounds small — it's a 40% relative drop. The interlock pays back in 6 "
                   "months.",
        "example_cue": "不良が二パーセントから一点二へ",
        "script": "効果の数字は、 式がそろわないと信頼されません。 納期遵守率は、 期限内の出荷を、 期限の総数で割ります。 相対削減は、 減少分を元の率で割ります。 回収期間は、 "
                  "投資を確認済みの月の節約で割ります。 よくある落とし穴です。 不良が二パーセントから一点二へ。 小さく聞こえます。 実は四十パーセントの相対削減です。 "
                  "アルジュンの連動は六か月で回収します。 では明日から、 どう始めますか？",
    },
    {
        "key": "p15", "num": 15, "title": "90-Day Roadmap",
        "points": [("Days 1–30: baselines, draft matrix", "最初の三十日で"),
                   ("Days 31–60: catchball, projects, owners", "次の三十日で"),
                   ("Days 61–90: check links, review, audit", "最後の三十日で")],
        "example": "What outcome? Which target? Which project? Which KPI? Who owns the result?",
        "example_cue": "大事な成果は何か",
        "script": "試行から始め、 広げる前に見直しの習慣を作ります。 最初の三十日で、 基準値を集め、 表の案を作ります。 次の三十日で、 キャッチボールをし、 プロジェクトを承認し、 "
                  "担当を決めます。 最後の三十日で、 結びつきと差を見直し、 結果を監査します。 そして五つの質問です。 大事な成果は何か？ それを支える目標は？ 工程を変えるプロジェクトは？ "
                  "証明するKPIは？ 結果の責任者は？",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "flow", "items": [
        {"label": "Long-term objectives", "icon": "chartUp", "with": 1},
        {"label": "This year's goals", "icon": "calendar", "with": 1},
        {"label": "Improvement projects", "icon": "wrench", "with": 1},
        {"label": "Targets and owners", "icon": "person", "tone": "good", "with": 2}]},
    "p02": {"type": "icons", "items": [
        {"label": "Direction management", "icon": "sequence", "with": 0},
        {"label": "Strategy meets daily work", "icon": "calendar", "with": 1}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Dozens of local Kaizens", "sub": "Few helped delivery", "icon": "stack", "with": "example"},
            {"label": "A few resourced priorities", "sub": "Two-way, not top-down", "icon": "key", "with": 2}]}},
    "p03": {"type": "icons", "items": [
        {"label": "Breakthrough", "sub": "3–5 years", "icon": "chartUp", "with": 0},
        {"label": "Annual", "sub": "This year", "icon": "calendar", "with": 1},
        {"label": "Projects", "sub": "The work", "icon": "wrench", "with": 2},
        {"label": "KPIs & targets", "sub": "The proof", "icon": "check", "tone": "good", "with": 3}]},
    "p04": {"type": "icons", "items": [
        {"label": "3 to 5 big outcomes", "icon": "key", "with": 0},
        {"label": "Result, horizon, baseline", "icon": "clipboard", "with": 1},
        {"label": "Goals that fight", "sub": "Speed vs safety", "icon": "scale", "tone": "bad", "with": 2}],
        "then": {"type": "stat", "value": 2, "suffix": "/3", "icon": "chartDown", "label": "fewer customer returns",
                 "unit": "While output grows: a result, not an activity", "with": "example"}},
    "p05": {"type": "doc", "items": [
        {"label": "Annual objective · Year 1", "icon": "label", "with": 0},
        {"label": "Baseline · target · period", "icon": "clipboard", "with": 1},
        {"label": "Data source named", "icon": "search", "with": 1},
        {"label": "Catchball: is it feasible?", "icon": "sequence", "with": 2},
        {"label": "Agreed from field failures", "icon": "check", "with": "example"}]},
    "p06": {"type": "icons", "items": [
        {"label": "Problem, scope, owner", "icon": "clipboard", "with": 0},
        {"label": "More inspection", "sub": "Rarely a breakthrough", "icon": "search", "tone": "bad", "with": 1},
        {"label": "Impact vs effort", "icon": "scale", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Scan the part barcode", "icon": "barcode", "with": "example"},
            {"label": "Check against the BOM", "icon": "clipboard", "with": "example"},
            {"label": "Wrong part? Blocked", "icon": "lock", "tone": "good", "with": "example"}]}},
    "p07": {"type": "versus", "items": [
        {"label": "Lagging", "sub": "Yield, returns, delivery", "icon": "chartUp", "with": 0},
        {"label": "Leading", "sub": "Audits, setups, training", "icon": "search", "with": 1}],
        "then": {"type": "stat", "value": 98, "suffix": "%", "icon": "check", "label": "pass first time",
                 "unit": "First-pass yield on Arjun's line", "with": "example"}},
    "p08": {"type": "matrix", "prefix": "check", "cols": ["Wrong parts", "Yield", "Energy"],
            "note": "Score the link, not the importance", "items": [
        {"label": "Interlock", "cells": [3, 3, None], "with": "example"},
        {"label": "SMED pilot", "cells": [None, None, 3], "with": "example"}]},
    "p09": {"type": "icons", "items": [
        {"label": "Responsible", "icon": "wrench", "with": 2},
        {"label": "Accountable", "sub": "One owner", "icon": "person", "tone": "good", "with": 0},
        {"label": "Consulted", "icon": "search", "with": 2},
        {"label": "Informed", "icon": "clipboard", "with": 2}]},
    "p10": {"type": "steps", "items": [
        {"label": "Evidence", "with": 0}, {"label": "Scope, baseline", "with": 1},
        {"label": "Objectives", "with": 1}, {"label": "Projects + KPI", "with": 2},
        {"label": "Links, owners", "with": 3}, {"label": "Review rhythm", "with": 3}]},
    "p11": {"type": "compare", "before": {"label": "Today", "value": 90}, "after": {"label": "This year", "value": 98},
            "suffix": "%", "unit": "on-time delivery", "note": "Planning owns it", "with": 0,
            "then": {"type": "icons", "with": "example", "items": [
                {"label": "Readiness dashboard", "sub": "Delivery", "icon": "chartUp", "with": "example"},
                {"label": "Barcode interlock", "sub": "Yield to 99%", "icon": "barcode", "with": "example"},
                {"label": "SMED pilot", "sub": "Changeover 50 → 20 min", "icon": "clock", "with": "example"}]}},
    "p12": {"type": "timeline", "items": [
        {"label": "Exceptions, milestones", "sub": "Daily / weekly", "icon": "calendar", "with": 1},
        {"label": "KPI trends, risks", "sub": "Monthly", "icon": "chartUp", "with": 2},
        {"label": "Still on strategy?", "sub": "Quarterly", "icon": "search", "with": 3}]},
    "p13": {"type": "icons", "items": [
        {"label": "Few outcomes, clear owners", "icon": "person", "tone": "good", "with": 0},
        {"label": "Check links + resources", "icon": "check", "tone": "good", "with": 1},
        {"label": "Everything 'strong'", "icon": "cross", "tone": "bad", "with": 2},
        {"label": "Finished ≠ delivered", "icon": "warning", "tone": "bad", "with": 3}]},
    "p14": {"type": "compare", "before": {"label": "Before", "value": 2}, "after": {"label": "After", "value": 1.2},
            "decimals": 1, "suffix": "%", "unit": "defect rate", "note": "A 40% relative drop · 6-month payback", "with": "example"},
    "p15": {"type": "timeline", "items": [
        {"label": "Baselines, draft matrix", "sub": "Days 1–30", "icon": "clipboard", "with": 0},
        {"label": "Catchball, projects, owners", "sub": "31–60", "icon": "person", "with": 1},
        {"label": "Check links, review, audit", "sub": "61–90", "icon": "search", "with": 2}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "Which of these belongs in the KPIs / targets dimension, not the breakthrough objectives?",
        "options": ["Become world-class in product quality", "Raise first-pass yield to 99% this year", "Delight every customer"],
        "correct": 1,
        "explanation": "A target is measurable, with a number and a date. The others are directional objectives, "
                       "not measures.",
        "q_script": "簡単な確認です。 突破目標ではなく、 KPIと目標値の欄に入るのは、 どれでしょう？ 少し考えてください。",
        "a_script": "今年は直行率を九十九パーセントに上げる。 目標値には数字と期日があります。 他の二つは方向で、 尺度ではありません。",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "A plant's annual on-time delivery goal has no project linked to it. What should the team "
                    "do FIRST?",
        "options": ["Mark a strong link to the nearest project", "Find or launch a project that can move delivery — or rethink the goal",
                    "Leave it; the KPI will improve on its own"],
        "correct": 1,
        "explanation": "A goal with no supporting project is a gap. Close it with real work, or revise the goal; "
                       "never fill the box with a link that has no mechanism.",
        "q_script": "もう一問、 今度は事例です。 ある工場の年間納期目標に、 プロジェクトがありません。 チームはまず何をすべきでしょう？ 考えてみてください。",
        "a_script": "納期を本当に動かせる、 プロジェクトを探すか始める。 または目標を見直します。 仕組みのない線を引いても、 抜けを隠すだけです。",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
