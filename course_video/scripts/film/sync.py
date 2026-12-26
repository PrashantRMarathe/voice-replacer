"""A remake must speak at exactly the same moments as the old video: then its captions and all other languages still fit.
  python scripts/film/sync.py <id> <old video.mp4> [new video.mp4]        compares the voice page by page"""
import json, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np
R = Path(__file__).resolve().parents[2]; I, OLD, *new = sys.argv[1:]; SR = 8000
NEW = new[0] if new else str(R / "out" / f"{json.loads((R / f'src/lessons/{I}/film.json').read_text())['comp']}.mp4")
B = [(b["key"], b["start"], b["dur"]) for b in json.loads((R / f"out/{I}/plan.json").read_text())["blocks"]]
# the music is louder in some places than in others: without the low tones only the voice counts
pcm = lambda f, s, d: np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", str(s), "-t", str(d), "-i", f, "-vn", "-af", "highpass=f=300:p=2,highpass=f=300:p=2", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32)
def one(b):
    k, s, n = b; d = min(20, n / 30 - 1); x, y = pcm(NEW, s / 30 + .5, d), pcm(OLD, s / 30 + .5, d); m = min(len(x), len(y)); x, y = x[:m] - x[:m].mean(), y[:m] - y[:m].mean()
    c = np.fft.irfft(np.fft.rfft(x, 2 * m) * np.conj(np.fft.rfft(y, 2 * m)), 2 * m); i = int(c.argmax()); return k, (i - 2 * m if i > m else i) / SR, float(c.max() / np.sqrt((x ** 2).sum() * (y ** 2).sum()))
with ThreadPoolExecutor(4) as p: r = list(p.map(one, B))
bad = [x for x in r if abs(x[1]) > .02 or x[2] < .5]
for k, o, m in r: print(f"{k:7s} {o:+.3f} s  match {m:.2f}", "  <-- LOOK" if (k, o, m) in bad else "")
print("SAME MOMENTS" if not bad else "NOT THE SAME"); sys.exit(bool(bad))
