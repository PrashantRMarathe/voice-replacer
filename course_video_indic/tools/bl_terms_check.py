"""Whisper check of the English-term clips in every Basic Lean dub language.
Transcribes clips that carry Lean terms (TAKT, 5S, Kanban, Muda, Kaizen, Poka Yoke ...) and scores
them against the text the voice was given. Low score = a term (or line) the voice got wrong.
  python tools/bl_terms_check.py [lang ...]   -> out/whisper/bl_terms.json
"""
import difflib, json, re, sys, unicodedata
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import bl_dub
from faster_whisper import WhisperModel

ROOT = Path(__file__).resolve().parent.parent
KEYS = ["p09", "p16", "p18", "p22", "p26", "d1", "m1"]
WL = {"arz": "ar"}
PROMPT = {"zh": "以下是普通话培训课程，使用简体中文。", "ja": "以下は日本語の研修です。"}
LANGS = sys.argv[1:] or ["hi", "ta", "te", "mr", "kn", "bn", "ml", "es", "fr", "de", "ar", "zh", "pt",
                         "id", "ur", "ru", "ja", "vi", "sw", "arz"]


def norm(s):
    s = unicodedata.normalize("NFKC", s).lower()
    return "".join(ch for ch in s if ch.isalnum())


m = WhisperModel("small", device="cpu", compute_type="int8")
out = {}
for lang in LANGS:
    tr = bl_dub.read(lang)
    for k in KEYS:
        mp3 = bl_dub.CLIPS / lang / f"{k}.mp3"
        if not mp3.exists():
            continue
        segs, _ = m.transcribe(str(mp3), language=WL.get(lang, lang), initial_prompt=PROMPT.get(lang), beam_size=1)
        heard = " ".join(s.text for s in segs)
        said = bl_dub.voice_text(tr[k], lang)
        sc = difflib.SequenceMatcher(None, norm(said), norm(heard)).ratio()
        out[f"{lang} {k}"] = {"score": round(sc, 3), "said": said, "heard": heard}
        print(f"{lang} {k} {sc:.2f}", flush=True)
(ROOT / "out/whisper").mkdir(parents=True, exist_ok=True)
(ROOT / "out/whisper/bl_terms.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
