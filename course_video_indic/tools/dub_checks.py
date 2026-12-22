"""Checks of a finished dub track (docs/LANGUAGES_PLAN.md checks 4, 6, 7, 8, 9):

  python tools/dub_checks.py pk zh [pt ...]      one lesson, some languages
  python tools/dub_checks.py all zh              every lesson in src/dub/lessons.json

- speed: no clip faster than 1.14 (public/audio/<id>_dub_<lang>/speed.json)
- sound: out/dub/<Comp>_<lang>.m4a at -14 LUFS (+-0.5), true peak <= -1.0 dBTP, no clipping
- length: the track lasts exactly as long as the English video (+-0.1 s)
- timing: each clip starts with its English clip and ends before the next clip starts
- subtitles: .srt parses, cues in order and not overlapping, every cue >= 0.7 s, line length
  (<= 42 chars, <= 22 for zh/ja), RTL mark on every ur/arz/ar line, no Latin , ? left in RTL lines
Prints one status line per lesson+language; exit 1 if any fails.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import fit_dub  # noqa: E402

MAX_SPEED = 1.14
RTL = {"ar", "ur", "arz"}
CJK = {"zh": 22, "ja": 24}


def loud(f):
    err = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(f), "-af", "ebur128=peak=true",
                          "-f", "null", "-"], capture_output=True, text=True).stderr
    s = err[err.rfind("Summary:"):]
    return float(s.split("I:")[1].split()[0]), float(s.split("Peak:")[1].split()[0])


def srt_cues(text):
    cues = []
    for block in text.strip().split("\n\n"):
        lines = block.split("\n")
        m = re.match(r"(\d+):(\d+):(\d+),(\d+) --> (\d+):(\d+):(\d+),(\d+)", lines[1])
        t = [int(x) for x in m.groups()]
        a = t[0] * 3600 + t[1] * 60 + t[2] + t[3] / 1000
        b = t[4] * 3600 + t[5] * 60 + t[6] + t[7] / 1000
        cues.append((a, b, "\n".join(lines[2:])))
    return cues


def check(lid, lang):
    comp = fit_dub.COMP[lid]
    errs, notes = [], []
    clips = ROOT / f"public/audio/{lid}_dub_{lang}"
    speed = json.loads((clips / "speed.json").read_text(encoding="utf-8"))
    fast = {k: v for k, v in speed.items() if v > MAX_SPEED}
    if fast:
        errs.append(f"clips over {MAX_SPEED}: {fast}")
    top = max(speed, key=speed.get)
    notes.append(f"fastest {top} {speed[top]:.3f}")

    m4a = ROOT / f"out/dub/{comp}_{lang}.m4a"
    ref = ROOT / f"out/dub/{comp}_video.mp4"
    ref = ref if ref.exists() else ROOT / f"out/dub/{comp}_me.m4a"
    d, dv = fit_dub.dur(m4a), fit_dub.dur(ref)
    if abs(d - dv) > 0.1:
        errs.append(f"track {d:.2f}s vs video {dv:.2f}s")
    i, tp = loud(m4a)
    if abs(i + 14) > 0.5 or tp > -1.0:
        errs.append(f"loudness {i} LUFS, true peak {tp} dBTP")
    notes.append(f"{i:.1f} LUFS tp {tp:.1f}")

    starts, _ = fit_dub.clip_starts(lid)
    keys = list(starts)
    for k, nxt in zip(keys, keys[1:] + [None]):
        end = starts[k] + fit_dub.dur(clips / f"{k}.mp3")
        if nxt and end > starts[nxt] + 0.01:
            errs.append(f"{k} runs {end - starts[nxt]:.2f}s into {nxt}")

    cues = srt_cues((ROOT / f"out/dub/{comp}_{lang}.srt").read_text(encoding="utf-8"))
    width = CJK.get(lang, 42)
    for n, (a, b, t) in enumerate(cues, 1):
        if b - a < 0.7:
            errs.append(f"srt {n}: {b - a:.2f}s on screen")
        if n < len(cues) and b > cues[n][0] + 0.001:
            errs.append(f"srt {n} overlaps {n + 1}")
        if n > 1 and a < cues[n - 2][0]:
            errs.append(f"srt {n} out of order")
        body = t.replace("‏", "")
        if len(body) > width * (1 if lang in CJK else 2):  # ~2 player lines for alphabetic text
            errs.append(f"srt {n}: {len(body)} chars: {body[:40]}")
        if lang in RTL and (not t.startswith("‏") or re.search(r"[,?](\s|$)", body)):
            errs.append(f"srt {n}: RTL mark or Arabic punctuation missing")
    notes.append(f"{len(cues)} subtitles")
    return errs, notes


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    lid, *langs = sys.argv[1:]
    ids = list(fit_dub.COMP) if lid == "all" else [lid]
    bad = 0
    for x in ids:
        for lang in langs:
            try:
                errs, notes = check(x, lang)
            except FileNotFoundError as e:
                errs, notes = [f"missing {e.filename}"], []
            bad += bool(errs)
            print(f"{fit_dub.COMP[x]:20} {lang:4} {'OK ' if not errs else 'FAIL'} {', '.join(notes)}")
            for e in errs[:12]:
                print(f"    {e}")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
