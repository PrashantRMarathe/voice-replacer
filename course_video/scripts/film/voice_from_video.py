"""The single voice clips of an older lesson are not in git. Not on this computer and not on Drive either? Cut them out of its
voice-only video (out/<Lesson>Dub.mp4, no music), at the places where the finished video says the same words.
  python scripts/film/voice_from_video.py <id> <voice-only.mp4> <finished.mp4> [clip ...]     needs out/<id>/plan.json (plan.mjs)
-> public/audio/<audio folder of film.json>/<clip>.mp3 ; clips that are already there are only checked."""
import json, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np
R = Path(__file__).resolve().parents[2]; I, DUB, FINAL, *only = sys.argv[1:]; SR = 8000; LOOK = 8   # seconds around the planned place
C = json.loads((R / f"src/lessons/{I}/film.json").read_text()); D = C.get("data", I); A = R / "public/audio" / C.get("audio", D); A.mkdir(parents=True, exist_ok=True)
T = json.loads((R / f"src/lessons/{D}/timings.json").read_text()); P = json.loads((R / f"out/{I}/plan.json").read_text())
pcm = lambda f, a=0., d=600.: np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{a:.4f}", "-t", f"{d:.3f}", "-i", str(f), "-map", "0:a:0", "-af", "highpass=f=300:p=2", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32)
def place(whole, part):   # where in `whole` is `part`, and how alike are they
    n = len(whole) + len(part); c = np.fft.irfft(np.fft.rfft(whole, n) * np.conj(np.fft.rfft(part, n)), n)[:max(1, len(whole) - len(part) + 1)]; i = int(c.argmax()); w = whole[i:i + len(part)]
    return i / SR, float(c[i] / np.sqrt((w ** 2).sum() * (part[:len(w)] ** 2).sum() + 1e-12))
def one(x):
    k, st = x; f = A / f"{k}.mp3"; d = T[k]; said = pcm(FINAL, st, d); new = not f.exists()
    if new:
        a = max(0., st - LOOK); at, m = place(pcm(DUB, a, d + 2 * LOOK), said)
        if m < .5: return k, f"NOT FOUND (match {m:.2f}): the lesson was voiced again after this video. Take the clip from Drive FFIQ_voice/output/", False
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{a + at:.4f}", "-t", f"{d:.3f}", "-i", DUB, "-map", "0:a:0", "-ac", "1", "-b:a", "192k", str(f)], check=True)
    v = pcm(f); at, m = place(np.r_[np.zeros(SR // 2, np.float32), pcm(FINAL, st, len(v) / SR + .5)], v[: int(d * SR)]); off = at - .5; ok = abs(off) < .02 and m > .5
    return k, f"{'cut' if new else 'there'}, {off:+.3f} s, match {m:.2f}" + ("" if ok else "  <-- LISTEN"), ok
clips = [(c["key"], (b["start"] + c["from"]) / 30) for b in P["blocks"] for c in b["clips"] if not only or c["key"] in only]
with ThreadPoolExecutor(4) as p: r = list(p.map(one, clips))
for k, t, _ in r: print(f"{k:9s} {t}")
bad = [k for k, _, ok in r if not ok]; print(len(r), "clips,", "ALL FIT" if not bad else f"look at {bad}"); sys.exit(bool(bad))
