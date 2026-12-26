"""Checks on the finished video (parts run at the same time).   python scripts/film/qc.py <id> [file.mp4]
length, black or frozen stretches, one-frame flashes, silences, loudness, every voice clip starts on time.
One frame every 8 s -> out/<id>/qc/qc_N.jpg"""
import json, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor as Pool
from pathlib import Path
import numpy as np
R = Path(__file__).resolve().parents[2]; I = sys.argv[1]; CFG = json.loads((R / f"src/lessons/{I}/film.json").read_text()); VOICE = R / "public/audio" / CFG.get("audio", CFG.get("data", I)); O = R / "out" / I; (O / "qc").mkdir(parents=True, exist_ok=True)
V = sys.argv[2] if len(sys.argv) > 2 else str(R / f"out/{CFG['comp']}.mp4")
P = json.loads((O / "plan.json").read_text()); T = P["total"]; D = T / 30; N = 6; ok = True
ff = lambda *a: subprocess.run(["ffmpeg", "-hide_banner", "-nostats", *a], capture_output=True, text=True, errors="replace").stderr
raw = lambda *a: subprocess.run(["ffmpeg", "-v", "error", *a, "-"], capture_output=True, check=True).stdout
pcm = lambda f: np.frombuffer(raw("-i", str(f), "-ac", "1", "-ar", "8000", "-f", "f32le"), np.float32)
def say(good, *m):
    global ok; ok &= bool(good); print("ok  " if good else "BAD ", *m, flush=True)
where = lambda t: next((b["key"] for b in P["blocks"] if b["start"] <= t * 30 < b["start"] + b["dur"]), "?")
clock = lambda t: f"{int(t) // 60}:{int(t) % 60:02d}"
def look(i):   # one sixth of the picture: black, frozen, overview
    a = D * i / N
    e = ff("-ss", f"{a:.2f}", "-t", f"{D / N + 4:.2f}", "-i", V, "-an", "-filter_complex", "[0]split[x][y];[x]scale=480:-1,blackdetect=d=0.3:pix_th=0.05:pic_th=0.995,freezedetect=n=-68dB:d=4,nullsink;[y]fps=1/8,scale=400:-1,tile=6x8[o]", "-map", "[o]", "-frames:v", "1", "-q:v", "3", "-y", str(O / f"qc/qc_{i}.jpg"))
    return [("black", a + float(m[0]), float(m[1])) for m in re.findall(r"black_start:([\d.]+).*?black_duration:([\d.]+)", e)] + [("still", a + float(m), 0) for m in re.findall(r"freeze_start: ([\d.]+)", e)]
def flash(i):  # frame n differs a lot from n-1 and n+1, which look alike
    a, b = max(0, T * i // N - 2), min(T, T * (i + 1) // N + 2)
    f = np.frombuffer(raw("-ss", f"{a / 30:.4f}", "-i", V, "-frames:v", str(b - a), "-an", "-vf", "scale=96:54:flags=area,format=gray", "-f", "rawvideo"), np.uint8).reshape(-1, 54, 96).astype(np.int16)
    d1 = np.abs(f[1:] - f[:-1]).mean((1, 2)); d2 = np.abs(f[2:] - f[:-2]).mean((1, 2)); m = np.minimum(d1[:-1], d1[1:])
    return len(f), [a + int(n) + 1 for n in np.where((m > 1.2) & (d2 < .4 * m))[0]]
def sound():
    e = ff("-i", V, "-vn", "-af", "silencedetect=n=-50dB:d=1.5,ebur128=peak=true:framelog=quiet", "-f", "null", "-")
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", e)[-1]), float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", e)[-1]), re.findall(r"silence_start: ([\d.]+)", e)
def clip(c):   # where does this clip really play?
    st = c[1] / 30; ref = pcm(VOICE / f"{c[0]}.mp3")[: 8000 * 6]; mix = full[int((st - 0.5) * 8000) if st > 0.5 else 0:][: len(ref) + 8000]
    k = len(ref) + len(mix); x = np.fft.irfft(np.fft.rfft(mix, k) * np.conj(np.fft.rfft(ref, k)), k)[: 8001]
    return c[0], (int(np.argmax(np.abs(x))) / 8000 - min(st, 0.5)) * 1000
full = pcm(V); clips = [(c["key"], b["start"] + c["from"]) for b in P["blocks"] for c in b["clips"]]
with Pool(6) as p:
    s = p.submit(sound); A = [p.submit(look, i) for i in range(N)]; F = [p.submit(flash, i) for i in range(N)]; off = list(p.map(clip, clips))
    say(abs(len(full) / 8000 - D) < 0.1, f"length {len(full) / 8000:.2f} s, planned {D:.2f}")
    bad = [(k, round(o)) for k, o in off if abs(o) > 40]; say(not bad, len(off), "voice clips, worst offset", round(max(abs(o) for _, o in off)), "ms", bad[:8])
    i, pk, sil = s.result(); say(abs(i + 14) <= 0.5 and pk <= -0.8, f"{i} LUFS, true peak {pk}"); say(not sil, "silences", sil[:10])
    f = [x for a in A for x in a.result()]; bl = [(clock(t), d, where(t)) for k, t, d in f if k == "black"]; say(not bl, "black stretches", bl[:10])
    g = [x.result() for x in F]; fl = sorted({n for x in g for n in x[1]}); say(not fl and sum(x[0] for x in g) >= T, "one-frame flashes", [(clock(n / 30), where(n / 30)) for n in fl[:10]])
    print("info  stands still over 4 s:", [(clock(t), where(t)) for k, t, _ in f if k == "still"][:40])
print("ALL GOOD" if ok else "LOOK AT THE BAD LINES"); sys.exit(not ok)
