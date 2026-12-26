"""Gets the single voice clips of an A-Z lesson back (they are not in git). Several recordings of a page can exist; this takes the one
that is really heard in the finished video, by comparing the sound, and puts it at exactly the same moment.
  python scripts/film/voice_clips.py <lesson id, e.g. ww> [--check] [--video finished.mp4] [--from folder-or-voice-only.mp4 ...]
Looks in Drive FFIQ_voice/output/<module>/ and output/_archive/<module>_*/, and in out/<Lesson>Dub.mp4 (voice only) if it is there.
-> public/audio/<lesson id>/<clip>.mp3 ; --check writes nothing. FFIQ_VOICE_DIR = another Drive folder."""
import argparse, json, os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np
R = Path(__file__).resolve().parents[2]; SR = 8000; LOOK = 8; DRIVE = Path(os.environ.get("FFIQ_VOICE_DIR", "G:/My Drive/FFIQ_voice"))
a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); a.add_argument("id"); a.add_argument("--check", action="store_true"); a.add_argument("--video"); a.add_argument("--from", dest="more", nargs="*", default=[]); a = a.parse_args(); I = a.id
COMP = dict(re.findall(r'^\s+(\w+): "(\w+)"', (R / "scripts/lessons.ts").read_text(encoding="utf-8"), re.M))[I]
MOD = next(f.stem for f in sorted((R / "narration").glob("*.py")) if re.search(rf'^ID = "{I}"', f.read_text(encoding="utf-8"), re.M))
FINAL = Path(a.video) if a.video else next((f for f in (DRIVE / f"final/{COMP}.mp4", R / f"out/{COMP}.mp4") if f.exists()), None)
if not FINAL: sys.exit(f"no finished video {COMP}.mp4 on Drive or in out/: give it with --video")
subprocess.run(["node", "--disable-warning=MODULE_TYPELESS_PACKAGE_JSON", "scripts/film/plan.mjs", I], cwd=R, check=True, stdout=subprocess.DEVNULL)
P = json.loads((R / f"out/{I}/plan.json").read_text()); T = json.loads((R / f"src/lessons/{I}/timings.json").read_text())
LONG = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(FINAL)], capture_output=True, text=True, check=True).stdout)
if abs(LONG - P["total"] / 30) > .2: sys.exit(f"{I} {COMP}: {FINAL} is {LONG:.1f} s, the lesson in git is {P['total'] / 30:.1f} s: another version. Give the right video with --video")
a.more = [str(Path(x)) for x in a.more]; SRC = [Path(x) for x in a.more] + [DRIVE / "output" / MOD, *sorted((DRIVE / "output/_archive").glob(f"{MOD}_20*"), reverse=True)]; DUB = [x for x in [*SRC, R / f"out/{COMP}Dub.mp4"] if x.is_file()]; DIRS = [x for x in SRC if x.is_dir()]
def pcm(f, at=0., d=600.): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{max(0, at):.4f}", "-t", f"{d:.3f}", "-i", str(f), "-map", "0:a:0", "-af", "highpass=f=300:p=2", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32)
def place(x, said):   # `x` starts how many seconds after `said`, how alike, how much louder is `said`
    n = len(x) + len(said); c = np.fft.irfft(np.fft.rfft(x, n) * np.conj(np.fft.rfft(said, n)), n); i = int(c.argmax()); i = i - n if i > len(x) else i
    u, v = x[max(0, i):], said[max(0, -i):]; m = min(len(u), len(v)); u, v = u[:m], v[:m]; return i / SR, float(u @ v / np.sqrt((u @ u) * (v @ v) + 1e-12)), float(u @ v / (u @ u + 1e-12))
def one(q):
    k, st = q; d = T[k]; said = pcm(FINAL, st, d); best = (-1.,)
    for f in [x / f"{k}{e}" for x in DIRS for e in (".wav", ".mp3")] + DUB:
        if not f.exists(): continue
        own = f in DUB and str(f) in a.more   # a video given by hand may have other timing: search all of it
        lo = max(0., st - LOOK) if f in DUB and not own else 0.; i, m, g = place(pcm(f, lo, 3600 if own else d + 2 * LOOK), said)
        if m > best[0]: best = (m, f, lo + i, g)
        if m > .93: break
    return (k, d, *best)
clips = [(c["key"], (b["start"] + c["from"]) / 30) for b in P["blocks"] for c in b["clips"]]
with ThreadPoolExecutor(6) as p: found = list(p.map(one, clips))
bad = [x[0] for x in found if x[2] < .7]; gain = 20 * np.log10(np.median([x[5] for x in found if x[2] >= .7]) + 1e-9) if len(bad) < len(found) else 0
AUD = R / "public/audio" / I
def write(x):   # level as in the finished video, but 15.6 dB softer: that is how the course's clips are stored
    k, d, m, f, at, g = x; cut = ["-ss", f"{at:.4f}"] if at > 0 else []; lead = f"adelay={-at * 1000:.1f}:all=1," if at < 0 else ""
    subprocess.run(["ffmpeg", "-v", "error", "-y", *cut, "-i", str(f), "-map", "0:a:0", "-af", f"{lead}volume={20 * np.log10(g) - 15.6:.2f}dB,apad", "-t", f"{d:.3f}", "-ac", "1", "-ar", "44100", "-b:a", "192k", str(AUD / f"{k}.mp3")], check=True)
if not a.check and not bad:
    AUD.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(6) as p: list(p.map(write, found))
if bad: print("no recording like the finished video for:", *[f"{x[0]} (best {x[2]:.2f})" for x in found if x[2] < .7], "\n  voice-only video on another computer? --from <it>")
print(f"{I} {COMP}: {len(found) - len(bad)}/{len(found)} clips, worst match {min(x[2] for x in found):.2f}, from", ", ".join(sorted({x[3].parent.name if x[3].suffix != '.mp4' else x[3].name for x in found if x[2] >= .7})), "| NOTHING WRITTEN" if bad else "| only checked" if a.check else f"-> {AUD}"); sys.exit(bool(bad))
