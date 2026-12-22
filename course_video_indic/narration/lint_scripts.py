"""Script lint: checks every page lesson's narration against the style guide
(docs/PLAYBOOK.md §4b). Run by `npm run check`; style issues are warnings, so
they never block a render.

  python narration/lint_scripts.py              all lessons, summary + details
  python narration/lint_scripts.py zero_defects  one lesson
  python narration/lint_scripts.py --strict      exit 1 on any issue
"""
import importlib
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

MAX_SENT_WORDS = 20
MAX_SENT_WORDS_INDIC = 26  # Hindi etc. spell postpositions as separate words
LATIN_LANGS = {"es", "fr", "de", "pt", "id", "vi", "sw"}  # Latin-script translations: every word is Latin
# Chinese/Japanese voices spell Latin acronyms (SOP, KPI) themselves, as their engineers say them
ACRONYM_VOICE = {"zh", "ja"}
INDIC = re.compile("[ऀ-ॣ०-෿]")  # any Indian script (danda excluded)
PAGE_WORDS = (60, 90)          # guide target is 65-80
MAX_FOR_EXAMPLE = 3
MAX_NUMBER_WORDS = 5
NUMBER = re.compile(
    r"^(\d[\d,.]*%?|zero|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|"
    r"thirteen|fourteen|fifteen|sixteen|seventeen|eighteen|nineteen|twenty|thirty|forty|"
    r"fifty|sixty|seventy|eighty|ninety|hundred|thousand|million|percent|point|half)$", re.I)
YOU = re.compile(r"\byou(r|rs|'ll|'re|'ve)?\b", re.I)


def sentences(text):
    return [s for s in re.split(r"(?<=[.!?।。！？])\s+", text.strip()) if s]  # । = danda; 。！？ zh/ja


def number_words(sentence):
    n = 0
    for w in re.findall(r"[\w,.%'-]+", sentence):
        n += sum(1 for part in w.strip(".,").split("-") if NUMBER.match(part))
    return n


def lint(mod):
    issues = []
    add = lambda where, msg: issues.append(f"{where}: {msg}")
    # A translated lesson (LANG = "hi", ...) skips the English-only style rules.
    en = getattr(mod, "LANG", "en") == "en"

    if en and re.match(r"\s*welcome to (this|the|our) lesson", mod.INTRO_SCRIPT, re.I):
        add("intro", 'opens with "Welcome to this lesson" (start with a hook)')

    clips = [("intro", mod.INTRO_SCRIPT), ("outro", mod.OUTRO_SCRIPT)]
    clips += [(p["key"], p["script"]) for p in mod.PAGES]
    for q in mod.QUIZZES:
        clips += [(f"{q['key']}_q", q["q_script"]), (f"{q['key']}_a", q["a_script"])]

    # What the voice will actually read: after the lesson's say() fixes. Any
    # ALL-CAPS word still there has an unconfirmed pronunciation -> ask the user.
    spoken = mod.say if hasattr(mod, "say") else (lambda t: t)
    # also terms mixing digits and capitals ("A3", "5W2H"), which the voice may misread
    latin_lang = getattr(mod, "LANG", "en") in LATIN_LANGS
    if latin_lang:
        # Latin-script mode: English terms are Latin like every other word, so instead flag
        # any acronym / letter-digit term say() left (the voice would guess it: add it to
        # SPOKEN) and any Indian script left over from the Hindi scaffold
        if unclear_terms := sorted({w for _, t in clips for w in
                                    re.findall(r"\b[A-Z]{2,}\b|\b(?=\w*\d)(?=\w*[A-Z])\w+\b", spoken(t))}):
            add("lesson", f"English term left for the voice to guess: {', '.join(unclear_terms)} (add it to SPOKEN)")
        if left := sorted({k for k, t in clips if INDIC.search(t)}):
            add("lesson", f"Indian script left in: {', '.join(left)}")
    elif not en:
        # the Indian-language voice reads its own script only: every English
        # term needs a native-script form in say() (captions keep the English)
        import pronounce  # words the user chose to hear in English letters
        latin = sorted({w for _, t in clips for w in re.findall(r"[A-Za-z][A-Za-z'-]*", spoken(t))}
                       - pronounce.LATIN_OK.get(mod.LANG, set()))
        if mod.LANG in ACRONYM_VOICE:
            latin = [w for w in latin if not re.fullmatch(r"[A-Z0-9-]+|Cpk?", w)]
        if latin:
            add("lesson", f"English left in the spoken text: {', '.join(latin)} (add it to say())")
    unclear = sorted({w for _, t in clips
                      for w in re.findall(r"\b[A-Z]{2,}\b|\b(?=\w*\d)(?=\w*[A-Z])\w+\b", spoken(t))})
    if en and unclear:
        add("lesson", f"ask the user how to pronounce: {', '.join(unclear)} "
                      "(then spell it out, e.g. 'P-P-M', or add it to say())")

    for key, text in clips:
        for s in sentences(text):
            words, cap = len(s.split()), MAX_SENT_WORDS if en else MAX_SENT_WORDS_INDIC
            if words > cap:
                add(key, f"{words}-word sentence (max {cap}): \"{' '.join(s.split()[:8])}...\"")
            if en and number_words(s) > MAX_NUMBER_WORDS:
                add(key, f"number-heavy sentence ({number_words(s)} number words); let the screen show the math")

    # On-screen boxes must match the voice: each point's cue is a phrase the
    # narration really says, in spoken order, and so is the example's cue.
    from lesson_lib import cue_index
    for p in mod.PAGES:
        points = p.get("points", [])
        if not 2 <= len(points) <= 6:
            add(p["key"], f"{len(points)} points (use 2-6, each one spoken in the script)")
        try:
            at = [cue_index(p["script"], c) for _, c in points]
            if at != sorted(at):
                add(p["key"], "points are not in the order the narration says them")
            cue_index(p["script"], p.get("example_cue", ""))
        except ValueError as e:
            add(p["key"], str(e))

    if not en:
        return issues
    for p in mod.PAGES:
        words = len(p["script"].split())
        if not PAGE_WORDS[0] <= words <= PAGE_WORDS[1]:
            add(p["key"], f"{words} words (aim 65-80)")
        if not YOU.search(p["script"]) and "?" not in p["script"]:
            add(p["key"], 'no "you"/"your" and no question; talk to the learner')

    fe = sum(len(re.findall(r"\bfor example\b", t, re.I)) for _, t in clips)
    if fe > MAX_FOR_EXAMPLE:
        add("lesson", f'"For example" used {fe} times (max {MAX_FOR_EXAMPLE}); vary the rhythm')
    return issues


def lesson_modules():
    for f in sorted(HERE.glob("*.py")):
        src = f.read_text(encoding="utf-8")
        if "lesson_lib.main(sys.modules" in src and re.search(r"^PAGES = ", src, re.M):
            yield f.stem


def main():
    sys.stdout.reconfigure(encoding="utf-8")  # Hindi on a cp1252 console
    args =[a for a in sys.argv[1:] if not a.startswith("--")]
    names = args or list(lesson_modules())
    total = 0
    for name in names:
        issues = lint(importlib.import_module(name))
        total += len(issues)
        print(f"script  {name:16} {'OK' if not issues else f'{len(issues)} style issue(s)'}")
        for i in issues:
            print(f"  style {i}")
    if total and "--strict" in sys.argv:
        sys.exit(1)


if __name__ == "__main__":
    main()
