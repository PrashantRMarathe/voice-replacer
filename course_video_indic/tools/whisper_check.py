"""Speech-recognition check (docs/LANGUAGES_PLAN.md check 5): every voiced clip of a lesson is
transcribed with faster-whisper and compared with what the voice was given (the module's say()
text). A clip whose transcript drifts from the script fails.

  python tools/whisper_check.py poka_yoke_zh [more modules] [--model small] [--min 0.80]
  python tools/whisper_check.py --track out/dub/PokaYoke_zh.m4a poka_yoke_zh     # check 10: final mix

Score = character similarity (difflib) of the normalised texts: lower case, no punctuation or
spaces, digits kept. Clips under --min are printed with both texts; the report is written to
out/whisper/<module>.json. Exit 1 if any clip fails.
"""
import argparse
import difflib
import importlib
import json
import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "narration"))
import lesson_lib  # noqa: E402

WLANG = {"arz": "ar"}  # Whisper's code for the voice's language
# Whisper often writes Mandarin in Traditional characters: a Simplified prompt keeps it Simplified
PROMPT = {"zh": "以下是普通话培训课程，使用简体中文。", "ja": "以下は日本語の研修です。"}
HAN_DIGIT = str.maketrans("0123456789", "〇一二三四五六七八九")


def norm(t, lang=""):
    t = unicodedata.normalize("NFKC", t).lower()
    if lang in ("zh", "ja"):
        t = re.sub(r"(?<!\d)\d(?!\d)", lambda m: m.group().translate(HAN_DIGIT), t)
    t = re.sub(r"[ً-ٰٟ]", "", t)  # Arabic-script short vowels: Whisper leaves them out
    t = t.replace("ـ", "")
    t = re.sub(r"[أإآٱ]", "ا", t).replace("ى", "ي").replace("ة", "ه").replace("ک", "ك").replace("ی", "ي")
    t = t.replace("ё", "е")
    return re.sub(r"[\W_]+", "", t)


def score(a, b, lang=""):
    return difflib.SequenceMatcher(None, norm(a, lang), norm(b, lang), autojunk=False).ratio()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("modules", nargs="+")
    ap.add_argument("--model", default="small")
    ap.add_argument("--min", type=float, default=0.80)
    ap.add_argument("--track")
    ap.add_argument("--only", help="comma-separated clip keys")
    a = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    from faster_whisper import WhisperModel
    model = WhisperModel(a.model, device="cpu", compute_type="int8")
    bad = 0
    for name in a.modules:
        mod = importlib.import_module(name)
        lang = WLANG.get(mod.LANG, mod.LANG)
        clips = [(k, lesson_lib.say(mod, t)) for k, t in lesson_lib.scenes(mod)]
        if a.track:
            segs, _ = model.transcribe(a.track, language=lang, beam_size=5, vad_filter=True,
                                           initial_prompt=PROMPT.get(lang))
            heard = " ".join(s.text for s in segs)
            s = score(" ".join(t for _, t in clips), heard, lang)
            print(f"{name} final track {Path(a.track).name}: score {s:.3f}")
            bad += s < a.min
            continue
        if a.only:
            clips = [c for c in clips if c[0] in a.only.split(",")]
        audio = ROOT / "public/audio" / mod.ID
        rep = {}
        for k, said in clips:
            segs, _ = model.transcribe(str(audio / f"{k}.mp3"), language=lang, beam_size=5,
                                       condition_on_previous_text=False, initial_prompt=PROMPT.get(lang))
            heard = " ".join(s.text for s in segs).strip()
            s = score(said, heard, lang)
            rep[k] = {"score": round(s, 3), "said": said, "heard": heard}
            flag = "" if s >= a.min else "  << FAIL"
            print(f"{name} {k:9} {s:.3f}{flag}")
            if flag:
                bad += 1
                print(f"     script: {said}\n     heard:  {heard}")
        out = ROOT / "out/whisper"
        out.mkdir(parents=True, exist_ok=True)
        (out / f"{name}.json").write_text(json.dumps(rep, ensure_ascii=False, indent=1), encoding="utf-8")
        ok = sum(v["score"] >= a.min for v in rep.values())
        print(f"== {name}: {ok}/{len(rep)} clips pass (min {a.min}), mean {sum(v['score'] for v in rep.values()) / max(1, len(rep)):.3f}")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
