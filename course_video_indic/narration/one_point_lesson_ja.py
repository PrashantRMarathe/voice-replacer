"""one_point_lesson in Japanese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Japanese neural female voice (ja-JP-NanamiNeural).

  bash tools/build_hindi.sh one_point_lesson_ja --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "op_ja"
NAME = "one_point_lesson_ja"
LANG = "ja"
VOICE = "ja-JP-NanamiNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Japanese script for the voice. Longest first.
SPOKEN = {
    "One Point Lesson": "ワンポイントレッスン",
    "Poka Yoke": "ポカヨケ",
    "Kaizen": "改善",
    "Gemba": "現場",
    "OPL": "OPL",
    "SOP": "SOP",
    "PCB": "PCB",
    "AOI": "AOI",
    "ESD": "ESD",
    "TPM": "TPM",
    "5S": "5S",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "夜勤です。 新人がコネクタを逆向きに差し込み、 割ってしまいました。 日勤はコツを知っていました。 でも誰も共有していませんでした。 よくある話ですね。 このレッスンでは、 "
    "ワンポイントレッスンを学びます。 一枚の図解で、 一つのことを、 作業場でしっかり教える方法です。 ビデオレコーダーラインのシフト監督者、 ラヴィが、 "
    "最初のレッスンを作る様子を追います。"
)
OUTRO_SCRIPT = (
    "覚えておくことは三つです。 テーマは一つ、 要点も一つ、 そして強い図です。 現場で教え、 作業を見て確認します。 そして管理し、 常に現行の標準と合わせます。 "
    "今週の行動です。 繰り返すミスを一つ選び、 ワンポイントレッスンを下書きしましょう。 このレッスンの完了、 お疲れさまでした。 次はポカヨケ、 ミス防止を学びます。"
)

# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What a One Point Lesson Is",
        "points": [("One thing, on one page", "一枚で一つのことを教えます"),
                   ("Short: learned in minutes", "短いので"),
                   ("Visual: good and bad examples", "目で見てわかり"),
                   ("Taught at the workplace", "そして職場で直接教えます")],
        "example": "Ravi's first OPL, connector insertion: the right grip, the wrong grip, and the click to "
                   "listen for.",
        "example_cue": "ラヴィの最初のレッスンは",
        "script": "基本の考え方です。 ワンポイントレッスン、 つまりOPLは、 一枚で一つのことを教えます。 短いので、 数分で学べます。 目で見てわかり、 写真と良い例・悪い例があります。 "
                  "そして職場で直接教えます。 ラヴィの最初のレッスンは、 コネクタの差し込みでした。 正しい持ち方の写真、 間違った持ち方の写真、 そして聞くべきカチッという音。 "
                  "OPLが代わりにしてはいけないものは、 何でしょう？",
    },
    {
        "key": "p02", "num": 2, "title": "What an OPL Is Not",
        "points": [("Never replaces your SOP", "OPLはSOPの代わりになりません"),
                   ("No big topic squeezed onto one page", "大きなテーマを一枚に詰め込みもしません"),
                   ("Reinforces one critical point", "重要な一点を強めて")],
        "example": "Ravi's connector lesson sits beside the SOP and points to the exact step it supports.",
        "example_cue": "ラヴィのコネクタのレッスンは",
        "script": "OPLはSOPの代わりになりません。 作業指示書でも、 完全な仕様書でも、 資格認定でもありません。 大きなテーマを一枚に詰め込みもしません。 重要な一点を強めて、 "
                  "記憶に残すものです。 ラヴィのコネクタのレッスンは、 SOPのすぐ横にあります。 支える手順を正確に示します。 標準が基本で、 OPLがそれを定着させます。 "
                  "なぜその手間をかける価値が、 あるのでしょう？",
    },
    {
        "key": "p03", "num": 3, "title": "Why OPLs Pay Off",
        "points": [("Closes skill gaps between shifts", "OPLは人やシフト間の技能差を埋めます"),
                   ("New people learn faster", "新人は早く覚えます"),
                   ("Lessons from defects shared quickly", "不良や故障の教訓も"),
                   ("Skilled operators become trainers", "熟練作業者は講師になり")],
        "example": "Night shift cracked 14 connectors a week; day shift cracked 2. Same SOP, different "
                   "know-how.",
        "example_cue": "ラヴィの夜勤は",
        "script": "OPLは人やシフト間の技能差を埋めます。 ラヴィの夜勤は、 週に十四個のコネクタを割っていました。 日勤は二個です。 同じSOPでも、 ノウハウが違ったのです。 "
                  "ワンポイントレッスンなら、 数分でノウハウを広げられます。 新人は早く覚えます。 不良や故障の教訓も、 すぐ共有されます。 熟練作業者は講師になり、 "
                  "本当の当事者意識が育ちます。 効果は品質と安全とコストに表れます。 では作れる種類は何でしょう？",
    },
    {
        "key": "p04", "num": 4, "title": "Types of OPL",
        "points": [("Basic knowledge, e.g. ESD handling", "基礎知識のレッスンは"),
                   ("Problem: defect, cause and fix", "問題レッスンは"),
                   ("Improvement: a better method from Kaizen", "改良レッスンは"),
                   ("Safety · Quality · Maintenance", "さらに安全・品質・保全の")],
        "example": "Ravi's cracked-connector lesson is a problem type.",
        "example_cue": "ラヴィのコネクタ割れのレッスンは",
        "script": "よくある種類は六つです。 基礎知識のレッスンは、 ESDの扱いなど、 全員が知るべきことを教えます。 問題レッスンは、 不良と原因と対策を説明します。 改良レッスンは、 "
                  "改善で得たより良い方法を共有します。 さらに安全・品質・保全の、 レッスンもあります。 ラヴィのコネクタ割れのレッスンは、 問題型です。 呼び方は職場で違っても、 "
                  "ルールは同じです。 はっきりした一点です。 いつ作るべきでしょう？",
    },
    {
        "key": "p05", "num": 5, "title": "When to Create One",
        "points": [("A repeat defect just solved", "繰り返す不良が解決したとき"),
                   ("New product, machine or jig", "新しい製品や設備や治具が来たとき"),
                   ("A step keeps being misunderstood", "SOPの手順が"),
                   ("A near miss or a skilled person's trick", "ヒヤリハットで")],
        "example": "Ravi's trigger: the cause of the cracked connectors was found — now the fix had to reach "
                   "every shift.",
        "example_cue": "ラヴィの場合",
        "script": "小さな知識で行動が変わるときに作ります。 繰り返す不良が解決したとき。 新しい製品や設備や治具が来たとき。 SOPの手順が、 何度も誤解されるとき。 ヒヤリハットで、 "
                  "抜けが見つかったとき。 熟練者だけが、 コツを知っているとき。 ラヴィの場合、 きっかけは明確でした。 コネクタ割れの原因がわかったのです。 次は対策を、 "
                  "全シフトに届ける番です。 ページには何を載せるのでしょう？",
    },
    {
        "key": "p06", "num": 6, "title": "Structure of a Good OPL",
        "points": [("Number, title, revision, date", "まず番号"),
                   ("Why it matters + the one key point", "次になぜ重要かを書き"),
                   ("Visuals, steps, caution", "図と簡単な手順を加えます"),
                   ("Owner, approval, training record", "最後に担当者と承認者")],
        "example": "The page should make sense at a glance — could your newest operator read it in a minute?",
        "example_cue": "ページは",
        "script": "OPLはどれも同じ形式なので、 見る場所がすぐわかります。 まず番号、 短い題名、 改訂版と日付です。 次になぜ重要かを書き、 要点を一つ示します。 図と簡単な手順を加えます。 "
                  "危険がある所には注意を入れます。 最後に担当者と承認者、 教育記録を書きます。 ページは、 ひと目でわかるべきです。 一番新しい作業者が、 一分で読めますか？",
    },
    {
        "key": "p07", "num": 7, "title": "How to Prepare It",
        "points": [("Define one learning objective", "まず学ぶ目標を一つ決めます"),
                   ("Go to the gemba, verify the standard", "次に現場へ行き"),
                   ("Simple words, real photos, good vs bad", "続いて作業者が使う"),
                   ("Check, then approve", "次に品質部門か技術部門に")],
        "example": "Ravi photographed the real connector, at the real station.",
        "example_cue": "ラヴィは実際の工程で",
        "script": "まず学ぶ目標を一つ決めます。 次に現場へ行き、 実際の作業を見ます。 承認済みの標準と、 根本原因を確認します。 続いて作業者が使う、 簡単な言葉にします。 本物の写真と矢印、 "
                  "良い例と悪い例を加えます。 標準の様式で下書きします。 次に品質部門か技術部門に、 確認と承認をもらいます。 ラヴィは実際の工程で、 本物のコネクタを撮りました。 "
                  "図を効かせるには、 どうするのでしょう？",
    },
    {
        "key": "p08", "num": 8, "title": "Visual Communication",
        "points": [("Real photos, arrows on the exact spot", "本物の写真に"),
                   ("Good and bad side by side", "良い例と悪い例を並べます"),
                   ("Large text, plenty of space", "大きな文字と"),
                   ("Never use color as the only signal", "そして色だけで")],
        "example": "Ravi's OPL shows a tick, a cross, and the words good and not good.",
        "example_cue": "ラヴィは丸とバツに",
        "script": "図はOPLの中心です。 学ぶ人が、 一文も読まずに要点をつかめるべきです。 本物の写真に、 矢印や丸で場所を示します。 良い例と悪い例を並べます。 大きな文字と、 "
                  "十分な余白を使います。 長い文章や専門用語は避けます。 そして色だけで、 区別させてはいけません。 ラヴィは丸とバツに、 「良い」「不良」の文字を加えました。 では実際に、 "
                  "どう教えるのでしょう？",
    },
    {
        "key": "p09", "num": 9, "title": "Delivering at the Gemba",
        "points": [("Explain why it matters", "なぜ重要かを説明します"),
                   ("Show, demonstrate, compare", "本物の部品を見せます"),
                   ("Ask questions, let them try", "短い質問で"),
                   ("A signature alone proves nothing", "サインだけでは")],
        "example": "Ravi teaches each lesson in 5 minutes at shift start, then watches every operator do it.",
        "example_cue": "ラヴィは毎回",
        "script": "仕事の場所で教えます。 品質や安全の面から、 なぜ重要かを説明します。 本物の部品を見せます。 ゆっくり実演し、 良い例と悪い例を比べます。 短い質問で、 理解を確かめます。 "
                  "本人にやらせて、 その場で間違いを直します。 ラヴィは毎回、 シフト開始時に五分で教えます。 そして全員の作業を見届けます。 サインだけでは、 何の証明にもなりません。 "
                  "OPLは、 ほかにどこで役立つでしょう？",
    },
    {
        "key": "p10", "num": 10, "title": "OPLs for Box Build & Quality",
        "points": [("Boards: AOI false call vs real defect", "基板では"),
                   ("Assembly: screw sequence, connector locking", "組立では"),
                   ("Test: firmware version check", "検査では"),
                   ("Packing: label and accessory checks", "梱包では")],
        "example": "Wrong PCB prevention: where to read the board number, how to match the model, what to do "
                   "on a mismatch.",
        "example_cue": "ラヴィの次のレッスンは",
        "script": "ほぼすべての工程に、 良いOPLのテーマがあります。 基板では、 AOIの誤判定と本当の不良の、 見分け方を教えます。 組立では、 ねじの順番とコネクタのロックです。 "
                  "検査では、 ファームウェアの版の確認です。 梱包では、 ラベルと付属品の確認です。 ラヴィの次のレッスンは、 PCB取り違え防止でした。 基板番号を読む場所、 機種の合わせ方、 "
                  "不一致のときの対応です。 あなたに一番役立つテーマは何ですか？",
    },
    {
        "key": "p11", "num": 11, "title": "OPLs and Other Lean Tools",
        "points": [("After a Kaizen: the new method", "改善の後"),
                   ("After a Poka Yoke: what its alarm means", "ポカヨケを入れたら"),
                   ("5S standards and machine care", "5Sの標準や"),
                   ("Lessons from root cause analysis", "根本原因の分析で得た")],
        "example": "New fixture → an OPL on how to load it, and what the red light means.",
        "example_cue": "ラヴィのチームは",
        "script": "OPLは、 他のリーン手法を職場で生かします。 改善の後、 OPLが新しい方法を教えます。 ポカヨケを入れたら、 仕組みと、 アラームの意味を説明します。 5Sの標準や、 "
                  "TPMの基本的な設備手入れも教えます。 根本原因の分析で得た、 教訓も共有します。 ラヴィのチームは、 新しい治具を入れました。 そのOPLは、 セットの仕方と、 "
                  "赤ランプの意味を教えました。 OPLを正しく保つには、 どうすればよいでしょう？",
    },
    {
        "key": "p12", "num": 12, "title": "Control and Revisions",
        "points": [("Number, owner, approver", "固有の番号と担当者と"),
                   ("Linked to the SOP it supports", "支えるSOPとひも付けます"),
                   ("Reviewed whenever anything changes", "変わるたびに見直します"),
                   ("Old copies removed from the line", "そしてラインから古い版を撤去します")],
        "example": "When the connector supplier changed, Ravi revised the lesson and pulled every old copy.",
        "example_cue": "ラヴィのコネクタの仕入先が変わったとき",
        "script": "OPLは短くても、 管理文書です。 固有の番号と担当者と、 承認者をつけます。 支えるSOPとひも付けます。 製品や工程や標準が、 変わるたびに見直します。 "
                  "そしてラインから古い版を撤去します。 ラヴィのコネクタの仕入先が変わったとき、 彼はレッスンを改訂し、 古い版をすべて回収しました。 大事なルールです。 OPLは、 "
                  "現行の標準と、 決して矛盾してはいけません。 効果はあったのでしょうか？",
    },
    {
        "key": "p13", "num": 13, "title": "Measuring Effectiveness",
        "points": [("Changed behavior is the result", "行動が変わることが成果です"),
                   ("Check knowledge with questions", "知識を確かめます"),
                   ("Watch the method days later", "数日後に現場で"),
                   ("Track the targeted defect", "そして狙った不良を追跡します")],
        "example": "Night shift: 14 cracked connectors a week → 1 a week, six weeks after the lesson.",
        "example_cue": "ラヴィの夜勤は",
        "script": "これが本当の試験です。 教育の完了は、 成果ではありません。 行動が変わることが成果です。 質問をいくつかして、 知識を確かめます。 数日後に現場で、 やり方を見ます。 "
                  "そして狙った不良を追跡します。 ラヴィの夜勤は、 週に十四個割っていました。 レッスンの六週間後、 一個になりました。 問題が続くなら、 再教育だけではいけません。 "
                  "標準と工程も見直します。 どんなミスを避けるべきでしょう？",
    },
    {
        "key": "p14", "num": 14, "title": "Common Mistakes",
        "points": [("Too much content → split it", "一枚に内容が多すぎる"),
                   ("Text only → add real photos", "文字だけで写真がない"),
                   ("Signature only → demonstrate and observe", "サインだけの教育"),
                   ("Old version on the wall → revision control", "古い版がまだ壁にある")],
        "example": "Ravi's first draft covered four topics. He split it into four lessons.",
        "example_cue": "ラヴィの最初の下書きは",
        "script": "よくあるミスです。 一枚に内容が多すぎる？ 分けます。 文字だけで写真がない？ 写真を加えます。 サインだけの教育？ 実演、 質問、 観察です。 古い版がまだ壁にある？ "
                  "改訂管理です。 効果の確認がない？ 不良を追跡します。 OPLで人を責めてはいけません。 ラヴィの最初の下書きは、 四つのテーマでした。 四つに分けました。 準備はいいですか？",
    },
    {
        "key": "p15", "num": 15, "title": "Roadmap & Creator Checklist",
        "points": [("Plan template, numbering, approval", "様式と番号付けと"),
                   ("Pilot on the biggest defects or risks", "試しに数件を"),
                   ("Train the trainers, use at the gemba", "監督者と熟練作業者を"),
                   ("Measure the effect, build a library", "効果を測り")],
        "example": "Before release, ask: Is it correct? Is the point obvious?",
        "example_cue": "公開する前に",
        "script": "簡単な段階で展開します。 様式と番号付けと、 承認の流れを計画します。 試しに数件を、 大きな不良や安全リスクで作ります。 監督者と熟練作業者を、 教える人に育てます。 "
                  "そしてシフト会議と現場で使います。 効果を測り、 管理されたライブラリを作ります。 公開する前に、 自問しましょう。 正しいですか？ 要点は明らかですか？ "
                  "一つの点をしっかり教え、 常に最新に保ちましょう。",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "One thing", "icon": "check"}, {"label": "Minutes to learn", "icon": "clock"},
        {"label": "Visual", "icon": "camera"}, {"label": "At the workplace", "icon": "wrench"}]},
    "p02": {"type": "versus", "items": [
        {"label": "Replacing the SOP", "sub": "or cramming a big topic", "icon": "cross", "with": 0},
        {"label": "Beside the SOP", "sub": "Points to the exact step", "icon": "clipboard", "with": 2}]},
    "p03": {"type": "compare", "before": {"label": "Night shift", "value": 14}, "after": {"label": "Day shift", "value": 2},
            "unit": "cracked connectors a week", "note": "Same SOP, different know-how", "with": "example"},
    "p04": {"type": "icons", "items": [
        {"label": "Basic knowledge", "icon": "chip", "with": 0}, {"label": "Problem", "icon": "warning", "with": 1},
        {"label": "Improvement", "icon": "chartUp", "with": 2}, {"label": "Safety", "icon": "shield", "with": 3},
        {"label": "Quality", "icon": "check", "with": 3}, {"label": "Maintenance", "icon": "wrench", "with": 3}]},
    "p05": {"type": "icons", "items": [
        {"label": "Repeat defect solved", "icon": "check"}, {"label": "New product or jig", "icon": "box"},
        {"label": "Misunderstood step", "icon": "search"}, {"label": "Near miss, or a trick", "icon": "warning"}]},
    "p06": {"type": "doc", "items": [
        {"label": "OPL-012 · Connector insertion · Rev B", "icon": "label", "with": 0},
        {"label": "Key point: push until it clicks", "icon": "key", "with": 1},
        {"label": "", "icon": "goodbad", "with": 2},
        {"label": "Caution: never force it", "icon": "warning", "with": 2},
        {"label": "Owner · approved · trained", "icon": "person", "with": 3}]},
    "p07": {"type": "flow", "items": [
        {"label": "One learning objective", "icon": "search"},
        {"label": "Go to the gemba", "sub": "Verify the standard", "icon": "walk"},
        {"label": "Simple words, real photos", "icon": "camera"},
        {"label": "Check, then approve", "icon": "check", "tone": "good"}]},
    "p08": {"type": "icons", "items": [
        {"label": "Real photos, arrows", "icon": "camera", "with": 0},
        {"label": "Good and bad side by side", "icon": "shape", "with": 1},
        {"label": "Large text, space", "icon": "label", "with": 2}],
        "then": {"type": "versus", "with": "example", "items": [
            {"label": "Color only", "sub": "Not everyone sees it", "icon": "warning"},
            {"label": "Tick, cross + words", "sub": "Good / not good", "icon": "check"}]}},
    "p09": {"type": "flow", "items": [
        {"label": "Explain why it matters", "icon": "person"},
        {"label": "Show, demonstrate, compare", "icon": "camera"},
        {"label": "Ask, then let them try", "icon": "hand"},
        {"label": "A signature proves nothing", "icon": "cross", "tone": "bad"}]},
    "p10": {"type": "flow", "items": [
        {"label": "Boards", "sub": "AOI false call vs real defect", "icon": "chip"},
        {"label": "Assembly", "sub": "Screw sequence, connector locking", "icon": "screw"},
        {"label": "Test", "sub": "Firmware version check", "icon": "test"},
        {"label": "Packing", "sub": "Label and accessories", "icon": "label"}]},
    "p11": {"type": "icons", "items": [
        {"label": "Kaizen", "icon": "chartUp"}, {"label": "Poka Yoke", "icon": "key"},
        {"label": "5S + TPM", "icon": "tray"}, {"label": "Root cause", "icon": "search"}]},
    "p12": {"type": "flow", "items": [
        {"label": "Number, owner, approver", "icon": "label"},
        {"label": "Linked to its SOP", "icon": "clipboard"},
        {"label": "Reviewed on every change", "icon": "sequence"},
        {"label": "Old copies removed", "icon": "trash", "tone": "good"}]},
    "p13": {"type": "icons", "items": [
        {"label": "Changed behavior", "icon": "person", "with": 0},
        {"label": "A few questions", "icon": "search", "with": 1},
        {"label": "Watch, days later", "icon": "clock", "with": 2}],
        "then": {"type": "compare", "before": {"label": "Before", "value": 14}, "after": {"label": "6 weeks after", "value": 1},
                 "unit": "cracked connectors a week, night shift", "note": "The lesson changed behavior", "with": "example"}},
    "p14": {"type": "icons", "items": [
        {"label": "Too much?", "sub": "Split it", "icon": "stack"},
        {"label": "Text only?", "sub": "Add real photos", "icon": "camera"},
        {"label": "Signature only?", "sub": "Observe the work", "icon": "hand"},
        {"label": "Old version?", "sub": "Revision control", "icon": "sequence"}]},
    "p15": {"type": "steps", "items": [
        {"label": "Template + numbering", "with": 0}, {"label": "Pilot on big defects", "with": 1},
        {"label": "Train the trainers", "with": 2}, {"label": "Use at the gemba", "with": 2},
        {"label": "Measure the effect", "with": 3}, {"label": "Build a library", "with": 3}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p08",
        "question": "A draft OPL covers connector insertion, screw torque, label checks and ESD on one page. "
                    "What's the problem?",
        "options": ["It needs more text", "It has too many points — split it into separate OPLs",
                    "It should be in color only"],
        "correct": 1,
        "explanation": "An OPL teaches ONE point. Four topics on one page dilute the message — make four focused "
                       "OPLs instead.",
        "q_script": "確認です。 下書きのレッスンが、 コネクタの差し込み、 ねじトルク、 ラベル確認とESDを、 全部一枚に載せています。 何が問題でしょう？ 数秒考えてください。",
        "a_script": "要点が多すぎます。 ワンポイントレッスンは、 一つのことを教えます。 四つのレッスンに分けましょう。",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "Everyone signed the OPL two weeks ago, but the same defect is back. What should the "
                    "supervisor do FIRST?",
        "options": ["Make everyone sign it again", "Observe the work and check the standard, method and lesson",
                    "Blame the operators who signed", "Remove the OPL from the line"],
        "correct": 1,
        "explanation": "Signatures don't prove learning. Go and observe: is the method followed, is the standard "
                       "right, is the OPL clear? Then fix the cause.",
        "q_script": "もう一問、 今度は場面です。 全員が二週間前に、 サインしたのに、 同じ不良が戻ってきました。 監督者は、 まず何をすべきでしょう？ 考えてみてください。",
        "a_script": "まず作業を見に行きます。 やり方と標準と、 レッスン自体を確認します。 サインは学んだ証明にならないので、 本当の原因を探します。",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
