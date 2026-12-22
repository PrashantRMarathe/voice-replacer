"""skill_matrix in Japanese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Japanese neural female voice (ja-JP-NanamiNeural).

  bash tools/build_hindi.sh skill_matrix_ja --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "sk_ja"
NAME = "skill_matrix_ja"
LANG = "ja"
VOICE = "ja-JP-NanamiNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Japanese script for the voice. Longest first.
SPOKEN = {
    "Skill Training Matrix": "スキルマトリックス",
    "One Point Lesson": "ワンポイントレッスン",
    "Dojo": "道場",
    "TAKT": "タクト",
    "SOP": "SOP",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "月曜の朝、 バラが病欠の連絡をします。 レンズのピント調整ができるのは、 彼だけです。 十時には、 カメラセル全体が止まります。 よくある話ですね。 このレッスンでは、 "
    "スキルマトリックスを学びます。 誰が本当にどの仕事をできるか、 どこにギャップがあるか、 その埋め方がわかります。 セルリーダーのヴィクラムが、 "
    "チームの表を作る様子を追います。"
)
OUTRO_SCRIPT = (
    "覚えておきたい三つのことです。 スキル表が示すのは、 出席ではなく、 実証された能力です。 重要な仕事すべてで、 シフトごとに、 有資格の代役を数えること。 "
    "そしてすべての評価に証拠をつけ、 表を生かし続けること。 今週の行動です。 最も重要な持ち場を三つ挙げ、 それぞれの有資格者を数えてください。 レッスン修了、 "
    "お疲れさまでした。 次はラインのリズム、 タクトタイムを学びます。"
)

# One story thread: Vikram's network-camera cell. Operators Asha, Bala, Chitra,
# Deepa; skills ESD, PCB assembly, lens focus, test, packing; L0-L4, L3 = qualified.
# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What a Skill Matrix Is",
        "points": [("Who can do which job, and how well", "誰がどの仕事を"),
                   ("The proven level for each person", "実証済みのレベルを示します"),
                   ("The gaps", "そしてギャップも示します"),
                   ("Not an attendance sheet", "出勤表でも")],
        "example": "Vikram's cell: board assembly, lens focus, test and packing — with approved backups for "
                   "each.",
        "example_cue": "ヴィクラムのセルには",
        "script": "基本の考え方です。 スキルマトリックスは、 誰がどの仕事を、 どれだけできるかを示す、 目で見る記録です。 各人の作業ごとに、 実証済みのレベルを示します。 "
                  "そしてギャップも示します。 出勤表でも、 研修の一覧でもありません。 ヴィクラムのセルには、 基板組立とピント調整、 テストと梱包があります。 彼の表は、 "
                  "それぞれの承認済みの代役を示します。 なぜそれが、 ラインで大事なのでしょう？",
    },
    {
        "key": "p02", "num": 2, "title": "Why It Matters",
        "points": [("Plan staffing, cover absences, balance", "監督者は"),
                   ("Confirm competence on critical steps", "品質部門は"),
                   ("A clear path to grow", "そして人は")],
        "example": "Skilled at feeder setup ≠ authorized to release a program. Two different skills.",
        "example_cue": "技術者は",
        "script": "人と成果を結びつけるからです。 監督者は、 人員計画や欠勤のカバー、 ラインのバランス調整に使います。 品質部門は、 重要工程で誰が有能かの確認に使います。 そして人は、 "
                  "成長の道筋がはっきり見えます。 細かい点です。 技術者は、 フィーダー設定が得意でも、 プログラムを出す権限が、 ないことがあります。 これは別々の二つのスキルです。 "
                  "唯一の専門家が休んだら、 一番困る三つの工程はどれですか？",
    },
    {
        "key": "p03", "num": 3, "title": "Matrix Structure",
        "points": [("Rows: people", "行には人が入ります"),
                   ("Columns: skills", "列にはスキルが入ります"),
                   ("Each cell: level + last assessed", "各マスには"),
                   ("Each skill linked to its SOP", "各スキルは"),
                   ("Don't lump tasks into one skill", "違う作業を一つのスキルにまとめないこと")],
        "example": "Production keeps it current; trainers assess; Quality validates the critical skills.",
        "example_cue": "マトリックスの更新は生産部門です",
        "script": "配置はシンプルです。 行には人が入ります。 列にはスキルが入ります。 各マスには、 その人のレベルと、 最後の評価日を示します。 各スキルは、 SOPにつながり、 "
                  "重要度を示します。 マトリックスの更新は生産部門です。 トレーナーが評価し、 品質部門が重要スキルを検証します。 そしてルールです。 表が埋まって見えるように、 "
                  "違う作業を一つのスキルにまとめないこと。 レベルの意味は何でしょう？",
    },
    {
        "key": "p04", "num": 4, "title": "Proficiency Levels L0–L4",
        "points": [("L0 not trained", "レベルゼロは"),
                   ("L1 understands safety and sequence", "レベル一は"),
                   ("L2 works under supervision", "レベル二は"),
                   ("L3 qualified to work alone", "レベル三は"),
                   ("L4 trains others, troubleshoots", "レベル四は")],
        "example": "A level isn't a permit: machine and safety authorization are recorded separately.",
        "example_cue": "でもレベルは許可証ではありません",
        "script": "五段階の尺度を使います。 レベルゼロは、 未訓練です。 レベル一は、 安全と手順、 主なリスクを理解した状態です。 レベル二は、 監督の下でできる状態です。 レベル三は、 "
                  "サイクルタイムと品質の範囲内で、 一人で作業できる資格がある状態です。 レベル四は、 人に教え、 問題を解決できる状態です。 でもレベルは許可証ではありません。 "
                  "機械と安全の認可は、 別に記録します。 どのスキルから始めるでしょう？",
    },
    {
        "key": "p05", "num": 5, "title": "Find the Critical Skills",
        "points": [("Map every step and its SOP", "すべての工程と"),
                   ("Flag safety, quality, customer impact", "それから"),
                   ("Rate impact, difficulty, backups", "影響度と習得の難しさ"),
                   ("Minimum qualified headcount per shift", "シフトあたりの最低有資格人数を決めます")],
        "example": "Vikram's cell: lens focus and firmware flashing rank highest; carton handling ranks "
                   "lower.",
        "example_cue": "ヴィクラムのセルでは",
        "script": "まず工程図から始めます。 すべての工程と、 それを定めるSOPを書き出します。 それから、 ミスが安全や品質、 お客様に響くスキルに印をつけます。 影響度と習得の難しさ、 "
                  "代役の数を評価します。 ヴィクラムのセルでは、 ピント調整と、 ファームウェア書き込みが最上位です。 そこで設定を誤ると、 お客様に届きます。 箱の取り扱いは下位です。 "
                  "重要スキルごとに、 シフトあたりの最低有資格人数を決めます。",
    },
    {
        "key": "p06", "num": 6, "title": "Assessing Real Skill",
        "points": [("Brief theory check", "理論は手短に確認し"),
                   ("Watch real cycles + one abnormal situation", "実際のサイクルを何回か"),
                   ("Record date, assessor, results", "日付と評価者")],
        "example": "A test operator passed the theory but kept missing failed serial scans — she stays at "
                   "level two.",
        "example_cue": "ヴィクラムのテスト作業者の一人は",
        "script": "本当にレベル三だと、 どうしてわかるでしょう？ 実際にできることをテストします。 理論は手短に確認し、 実作業を観察します。 実際のサイクルを何回か、 "
                  "異常な状況も一回以上見ます。 日付と評価者、 結果を記録します。 ヴィクラムのテスト作業者の一人は、 理論は楽に合格しました。 でもシリアルスキャンの不合格を、 "
                  "見逃し続けました。 だから今は、 レベル二のままです。 再評価はいつすべきでしょう？",
    },
    {
        "key": "p07", "num": 7, "title": "Training Needs & Gaps",
        "points": [("Reassess after absence or changes", "再評価は"),
                   ("Need = required level − proven level", "ニーズとは"),
                   ("Count qualified people vs positions", "有資格者の数を"),
                   ("Find single points of failure", "ピント調整のバラのような")],
        "example": "Vikram's shift needs 4 qualified firmware operators and has 2: a gap of 2.",
        "example_cue": "ヴィクラムのシフトには",
        "script": "再評価は、 長期の休みや工程変更、 不良が続いた後に行います。 それから訓練ニーズを出します。 ニーズとは、 必要なレベルと、 実証済みのレベルの差です。 有資格者の数を、 "
                  "埋めるべき持ち場と比べます。 ヴィクラムのシフトには、 ファームウェアの有資格者が、 四人必要です。 いるのは二人。 ギャップは二人です。 ピント調整のバラのような、 "
                  "一人だけに頼る箇所をしっかり探します。 ギャップはどう埋めるのでしょう？",
    },
    {
        "key": "p08", "num": 8, "title": "Training Methods",
        "points": [("Structured on-the-job training", "構造化された職場内訓練で"),
                   ("Independent assessor checks the result", "独立した評価者が結果を確認します"),
                   ("Dojo: safe practice off the line", "道場とは"),
                   ("One Point Lessons for key points", "ワンポイントレッスンで")],
        "example": "Vikram's packing Dojo uses wrong labels and missing accessories on purpose.",
        "example_cue": "ヴィクラムの梱包道場では",
        "script": "構造化された職場内訓練で、 人を育てます。 トレーナーが準備し、 標準の速さで実演し、 学ぶ人がフィードバックを受けて練習します。 独立した評価者が結果を確認します。 "
                  "道場とは、 ラインの外の訓練場で、 安全に練習できる場所です。 ヴィクラムの梱包道場では、 わざと間違ったラベルや、 付属品の欠品を使います。 ワンポイントレッスンで、 "
                  "一つの要点を強化します。 そして通常の手順だけでなく、 問題への対応も教えましょう。",
    },
    {
        "key": "p09", "num": 9, "title": "The 90-Day Training Plan",
        "points": [("Days 1–30: map, define levels, assess", "最初の三十日で"),
                   ("Days 31–60: train the critical gaps", "次の三十日で"),
                   ("Days 61–90: certify backups, scale up", "最後の三十日で")],
        "example": "Vikram's first priority: get a second lens focus expert qualified.",
        "example_cue": "ヴィクラムの最優先は明らかでした",
        "script": "訓練計画には、 担当者と日付、 明確な結果が必要です。 九十日の例です。 最初の三十日で、 スキルを洗い出し、 レベルを決め、 現状を評価します。 次の三十日で、 "
                  "重要なギャップを訓練し、 レベル三に上がる人を検証します。 最後の三十日で、 代役を認定し、 規模を広げます。 ヴィクラムの最優先は明らかでした。 ピント調整の専門家を、 "
                  "もう一人資格認定すること。 あなたの最優先は？",
    },
    {
        "key": "p10", "num": 10, "title": "Matrix KPIs",
        "points": [("資格カバー率は", "資格カバー率は、 必要な持ち場のうち"),
                   ("スキル達成率は", "スキル達成率は、 計画した昇格のうち"),
                   ("多能工化率は", "多能工化率は、 二つ以上の仕事の有資格者を数えます"),
                   ("期限切れの資格も", "期限切れの資格も、 数えておきます")],
        "example": "18 of 24 critical positions covered = 75%. Calculate it per shift.",
        "example_cue": "ヴィクラムは",
        "script": "訓練時間ではなく、 本当の対応力を測ります。 資格カバー率は、 必要な持ち場のうち、 有資格者がいる数を見ます。 スキル達成率は、 計画した昇格のうち、 "
                  "検証済みのものを追います。 多能工化率は、 二つ以上の仕事の有資格者を数えます。 期限切れの資格も、 数えておきます。 ヴィクラムは、 重要な持ち場二十四のうち、 "
                  "十八をカバーしています。 七十五パーセントです。 シフトごとに計算します。 一人で二つの持ち場を、 同時には担えないからです。",
    },
    {
        "key": "p11", "num": 11, "title": "Worked Example: Vikram's Cell",
        "points": [("Asha: board assembly L4", "アシャは基板組立でレベル四です"),
                   ("Chitra now joins Bala: lens focus L3", "チトラも今では"),
                   ("Chitra, Deepa: test L3+", "チトラとディーパは"),
                   ("Next priority: another focus backup", "次の訓練の優先は？")],
        "example": "Focus + test at once: Bala on focus, Deepa on test. Chitra can't do both.",
        "example_cue": "ピントとテストを",
        "script": "九十日後の、 ヴィクラムの表です。 アシャは基板組立でレベル四です。 チトラも今では、 バラと同じく、 ピント調整のレベル三です。 チトラとディーパは、 テストの有資格者です。 "
                  "ピントとテストを、 同時に担うのは誰でしょう？ バラがピント、 ディーパがテストです。 チトラは両方を同時にはできません。 バラが休めば、 チトラがピントに回ります。 "
                  "次の訓練の優先は？ ピントの代役をもう一人です。",
    },
    {
        "key": "p12", "num": 12, "title": "Link to Quality & Safety",
        "points": [("Level + authorization + SOP training", "三つが最新の時だけです"),
                   ("Each skill tied to its SOP revision", "各スキルを"),
                   ("Process change → reassess", "工程が変われば"),
                   ("Training never replaces process design", "訓練は決して")],
        "example": "Vikram's firmware technician was L3 on the old recipe — the new one changed critical "
                   "steps, so he was reassessed.",
        "example_cue": "ヴィクラムのファームウェア技術者は",
        "script": "スキル表は、 品質の安全装置です。 重要工程で一人で作業してよいのは、 三つが最新の時だけです。 レベルと認可、 そしてSOP訓練です。 各スキルを、 "
                  "SOPの改訂版に結びつけます。 工程が変われば、 再評価します。 ヴィクラムのファームウェア技術者は、 旧レシピでレベル三でした。 新レシピで重要工程が変わったので、 "
                  "再評価されました。 訓練は決して、 良い工程設計の代わりになりません。 ソフトウェアは役立つでしょうか？",
    },
    {
        "key": "p13", "num": 13, "title": "Digital Matrix & Visual Board",
        "points": [("Unique codes for people and skills", "人とスキルには固有のコードを使い"),
                   ("Audit trail of every change", "変更はすべて監査記録に残します"),
                   ("Reminders for expiring qualifications", "期限が近い資格には"),
                   ("No self-approval of critical skills", "自分の重要スキルを")],
        "example": "Vikram's dashboard warns him when an authorization is about to expire.",
        "example_cue": "ヴィクラムのダッシュボードは",
        "script": "データが確かなら、 役立ちます。 デジタルのマトリックスは、 評価とSOP改訂、 シフト計画を結びつけます。 人とスキルには固有のコードを使い、 "
                  "変更はすべて監査記録に残します。 期限が近い資格には、 通知を設定します。 自分の重要スキルを、 自分で承認させてはいけません。 ヴィクラムのダッシュボードは、 "
                  "認可の期限が近づくと警告します。 そして監査の質問です。 どのレベル三の評価にも、 証拠を示せますか？",
    },
    {
        "key": "p14", "num": 14, "title": "Governance & Review",
        "points": [("Daily: qualified staffing at start-up", "毎日始業時に"),
                   ("Weekly: gaps, cross-training, overdue", "毎週の見直しでは"),
                   ("Monthly: coverage, people leaving", "毎月の見直しでは"),
                   ("Quarterly: assessor consistency", "四半期ごとに")],
        "example": "Seniority and attendance don't equal qualification.",
        "example_cue": "勤続年数や出勤は",
        "script": "決まった見直しのリズムで、 マトリックスを生かし続けます。 毎日始業時に、 重要な持ち場に有資格者がいるか確認します。 毎週の見直しでは、 ギャップ、 多能工化、 "
                  "遅れた評価を見ます。 毎月の見直しでは、 カバー率と離職のリスクを見ます。 四半期ごとに、 評価者の採点がぶれないか確認します。 そしてレベルは、 暦ではなく、 "
                  "能力が本当に変わった時に更新します。 勤続年数や出勤は、 資格と同じではありません。 自分の表を作る準備はいいですか？",
    },
    {
        "key": "p15", "num": 15, "title": "Templates & Audit",
        "points": [("Matrix: skill, SOP rev, level, expiry", "マトリックスには"),
                   ("Assessment form: theory, cycles, safety", "評価票には"),
                   ("A training plan for each gap", "ギャップごとに訓練計画を作ります"),
                   ("Audit cells against real work", "そして監査します")],
        "example": "Another supervisor should see who is qualified today, at a glance.",
        "example_cue": "別の監督者が",
        "script": "管理されたテンプレートを使いましょう。 マトリックスには、 人とスキル、 SOP改訂とレベル、 評価日と期限を記録します。 評価票には、 理論と観察サイクル、 "
                  "安全確認と結果を記録します。 ギャップごとに訓練計画を作ります。 そして監査します。 いくつかのマスを選び、 証拠を実際の作業と照らし合わせます。 別の監督者が、 "
                  "今日誰が有資格か、 一目でわかるようにします。 これは飾りではなく、 生きた管理の仕組みです。",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Who does which job", "icon": "person"}, {"label": "Proven level", "icon": "check"},
        {"label": "The gaps", "icon": "warning", "tone": "bad"},
        {"label": "Not attendance", "icon": "cross", "tone": "bad"}]},
    "p02": {"type": "icons", "items": [
        {"label": "Staffing, absences", "icon": "calendar"},
        {"label": "Competence on critical steps", "icon": "shield"},
        {"label": "A path to grow", "icon": "chartUp", "tone": "good"}]},
    "p03": {"type": "matrix", "cols": ["Lens", "Fasten", "Test", "Pack"], "note": "Illustration: each cell is a proven level", "items": [
        {"label": "Person A", "cells": [3, 4, 2, None], "with": 0},
        {"label": "Person B", "cells": [1, 3, 3, 2], "with": 1},
        {"label": "Person C", "cells": [None, 2, 4, 3], "with": 2}]},
    "p04": {"type": "steps", "items": [
        {"label": "Not trained", "sub": "L0"}, {"label": "Understands", "sub": "L1"},
        {"label": "Supervised", "sub": "L2"}, {"label": "Works alone", "sub": "L3"},
        {"label": "Trains others", "sub": "L4"}]},
    "p05": {"type": "flow", "items": [
        {"label": "Map every step + SOP", "icon": "clipboard"},
        {"label": "Flag safety, quality, customer", "icon": "warning"},
        {"label": "Rate impact, difficulty, backups", "icon": "scale"},
        {"label": "Minimum qualified per shift", "icon": "person", "tone": "good"}],
        "then": {"type": "icons", "with": "example", "items": [
            {"label": "Lens focus", "sub": "Highest risk", "icon": "camera", "tone": "bad", "with": "example"},
            {"label": "Firmware flashing", "sub": "Highest risk", "icon": "chip", "tone": "bad", "with": "example"},
            {"label": "Carton handling", "sub": "Lower", "icon": "box", "with": "example"}]}},
    "p06": {"type": "icons", "items": [
        {"label": "Brief theory check", "icon": "clipboard", "with": 0},
        {"label": "Real cycles + one abnormal", "icon": "search", "with": 1},
        {"label": "Date, assessor, result", "icon": "calendar", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Theory: passed", "icon": "clipboard", "tone": "good", "with": "example"},
            {"label": "Real work: missed failed scans", "icon": "search", "tone": "bad", "with": "example"},
            {"label": "She stays at level 2", "icon": "person", "with": "example"}]}},
    "p07": {"type": "icons", "items": [
        {"label": "Reassess after changes", "icon": "sequence", "with": 0},
        {"label": "Need = required − proven", "icon": "count", "with": 1}],
        "then": {"type": "bars", "label": "", "note": "A gap of 2", "unit": "qualified firmware operators per shift", "with": "example", "items": [
            {"label": "Needed", "value": 4, "with": "example"},
            {"label": "Have", "value": 2, "tone": "bad", "with": "example"}]}},
    "p08": {"type": "icons", "items": [
        {"label": "On-the-job training", "icon": "person"}, {"label": "Independent assessor", "icon": "shield"},
        {"label": "Dojo", "sub": "Safe practice off the line", "icon": "tray"}, {"label": "One Point Lesson", "icon": "clipboard"}]},
    "p09": {"type": "timeline", "items": [
        {"label": "Map skills, define levels, assess", "sub": "Days 1–30", "icon": "clipboard"},
        {"label": "Train the critical gaps", "sub": "31–60", "icon": "person"},
        {"label": "Certify backups, scale up", "sub": "61–90", "icon": "check"}]},
    "p10": {"type": "icons", "items": [
        {"label": "Qualification coverage", "icon": "count"}, {"label": "Skill attainment", "icon": "chartUp"},
        {"label": "Cross-training rate", "icon": "sequence"}, {"label": "Expired qualifications", "icon": "clock", "tone": "bad"}],
        "then": {"type": "stat", "value": 75, "suffix": "%", "icon": "person", "label": "of critical positions covered",
                 "unit": "18 of 24: calculate it per shift", "with": "example"}},
    "p11": {"type": "matrix", "cols": ["Board", "Focus", "Test"], "note": "After 90 days. Focus + test at once: Bala and Deepa. Next: another focus backup.", "items": [
        {"label": "Asha", "cells": [4, None, None], "with": 0},
        {"label": "Bala", "cells": [None, 3, None], "with": 1},
        {"label": "Chitra", "cells": [None, 3, 3], "with": 1},
        {"label": "Deepa", "cells": [None, None, 3], "with": 2}]},
    "p12": {"type": "icons", "items": [
        {"label": "Level", "icon": "person", "with": 0}, {"label": "Authorization", "icon": "key", "with": 0},
        {"label": "SOP training", "icon": "clipboard", "with": 0},
        {"label": "Process change: reassess", "icon": "sequence", "with": 2}]},
    "p13": {"type": "icons", "items": [
        {"label": "Unique codes", "icon": "barcode"}, {"label": "Audit trail", "icon": "sequence"},
        {"label": "Expiry reminders", "icon": "clock"}, {"label": "No self-approval", "icon": "cross", "tone": "bad"}]},
    "p14": {"type": "timeline", "items": [
        {"label": "Qualified staffing at start-up", "sub": "Daily", "icon": "person"},
        {"label": "Gaps, cross-training, overdue", "sub": "Weekly", "icon": "calendar"},
        {"label": "Coverage, people leaving", "sub": "Monthly", "icon": "chartUp"},
        {"label": "Assessor consistency", "sub": "Quarterly", "icon": "scale"}]},
    "p15": {"type": "doc", "items": [
        {"label": "Skill matrix · Cell 2 · Rev C", "icon": "label", "with": 0},
        {"label": "Skill · SOP rev · level · expiry", "icon": "clipboard", "with": 0},
        {"label": "Assessment: theory, cycles, safety", "icon": "test", "with": 1},
        {"label": "A training plan for each gap", "icon": "calendar", "with": 2},
        {"label": "Audited against real work", "icon": "search", "with": 3}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p07",
        "question": "An operator has finished the training course but hasn't been assessed yet. Can they be "
                    "counted as L3?",
        "options": ["Yes — the course is complete", "No — L3 needs demonstrated, assessed performance",
                    "Yes, if they've worked there a long time"],
        "correct": 1,
        "explanation": "Attendance and seniority aren't competence. Level 3 means independent performance proven "
                       "by an assessment with evidence.",
        "q_script": "確認です。 訓練コースを終えた作業者が、 まだ評価を受けていません。 レベル三と数えられるでしょうか？ 少し考えてください。",
        "a_script": "数えられません。 レベル三には、 評価で実証された実力が必要です。 コースに出ただけでは、 資格があるとは言えません。",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "Only one person on the shift is qualified on lens focus, and output depends on it. What "
                    "should the cell leader do FIRST?",
        "options": ["Train everyone on every skill", "Qualify a backup for lens focus as the top priority",
                    "Ask the expert never to take leave", "Train low-risk skills first because they're quicker"],
        "correct": 1,
        "explanation": "A single-point dependency on a critical skill is the biggest risk. Prioritize qualifying "
                       "a backup there, then widen cross-training.",
        "q_script": "もう一問、 今度は事例です。 シフトでピント調整の有資格者は一人だけで、 セル全体がそれに頼っています。 セルリーダーはまず何をすべきでしょう？ 考えてみてください。",
        "a_script": "まずピント調整の代役を、 資格認定します。 重要スキルで一人だけに頼るのが、 最大のリスクです。 それから多能工化を広げます。",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
