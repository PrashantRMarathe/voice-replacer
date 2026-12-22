"""Whisper check of every English Basic Lean clip (F5 voice) against its script; prints term words heard."""
import difflib, json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import bl_dub
from faster_whisper import WhisperModel
ROOT = Path(__file__).resolve().parent.parent
SRC = dict(l.split("|", 1) for l in (ROOT / "out/bl_tr/bl_src.txt").read_text(encoding="utf-8").splitlines() if "|" in l)
TERMS = ["takt", "5s", "five s", "kanban", "muda", "mura", "muri", "kaizen", "poka", "yoke", "gemba", "jidoka",
         "hansei", "yokoten", "ohno", "toyota", "six sigma", "tim woods", "heijunka", "andon", "smed", "it "]
norm = lambda s: re.sub(r"[^a-z0-9 ]", "", s.lower())
m = WhisperModel("small.en", device="cpu", compute_type="int8")
out = {}
for k, said in SRC.items():
    segs, _ = m.transcribe(str(ROOT.parent / f"course_video/public/audio/bl/{k}.mp3"), beam_size=1, initial_prompt="Lean, TAKT, 5S, Kanban, Muda, Mura, Muri, Kaizen, Poka Yoke, Hansei, Yokoten, Taiichi Ohno.")
    heard = " ".join(s.text for s in segs)
    sc = difflib.SequenceMatcher(None, norm(said), norm(heard)).ratio()
    miss = [t for t in TERMS if t in norm(said) + " " and t not in norm(heard) + " "]
    out[k] = {"score": round(sc, 3), "miss": miss, "said": said, "heard": heard}
    print(f"{k} {sc:.2f} {miss}", flush=True)
(ROOT / "out/whisper/bl_en.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
