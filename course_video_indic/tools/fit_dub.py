"""Dub pilot: one English video, each language as its own audio track (like a dubbed film).

  python tools/fit_dub.py fit   zd te       # fit the language's clips to the English timings
  python tools/fit_dub.py track zd te       # that language's audio track (.m4a) + subtitles (.srt)
  python tools/fit_dub.py pack  zd hi te    # one mp4: video + every track + every subtitle -> final/dub/
  python tools/fit_dub.py all   zd hi te    # fit + track for each language, then pack

fit: public/audio/<id>_<lang>/<clip>.mp3 (the normal voiced lesson) -> public/audio/<id>_dub_<lang>/,
     end silence trimmed, sped up (atempo) only when longer than the English clip + 1 s
     (the scene holds 2.2 s after each clip, so 1 s of spill still leaves a pause).
track: needs out/dub/<Comp>_video.mp4 (src/dub/index.tsx <Comp>DubVideo: English video, music +
     effects, no voice). Places each clip where the English one starts (same maths as
     src/lessons/plan.ts), mixes it over the music/effects, normalises to -14 LUFS, and writes
     <lang>.srt from the lesson's caption words.
pack: video + all tracks + soft subtitles in one mp4 (players switch language), copied with the
     separate .m4a/.srt files to final/dub/ and Drive FFIQ_indic/final/dub/.
"""
import json
import re
import math
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FPS = 30
PAD, QUIZ_LEAD = 2.2, 1.2          # src/lessons/plan.ts
SPILL = 1.0
COMP = json.loads((ROOT / "src/dub/lessons.json").read_text(encoding="utf-8"))
DRIVE = Path("G:/My Drive/FFIQ_indic/final/dub")
LANG3 = {"te": "tel", "hi": "hin", "ta": "tam", "mr": "mar", "kn": "kan", "bn": "ben", "ml": "mal", "es": "spa", "fr": "fra", "de": "deu", "ar": "ara",
         "zh": "zho", "pt": "por", "id": "ind", "ur": "urd", "ru": "rus", "ja": "jpn", "vi": "vie", "sw": "swa", "arz": "arz"}
ENDS = ("।", ".", "?", "!", "؟", "。", "！", "？")  # ؟ = Arabic question mark; 。！？ Chinese/Japanese
RTL = {"ar", "ur", "arz"}  # subtitle lines start with a right-to-left mark (U+200F), so players lay them out RTL
# Chinese/Japanese: each caption "word" is a clause (the script has a space after every 。，、);
# a subtitle line joins clauses without spaces, up to CJK_LINE characters
CJK = {"zh": 18, "ja": 22}
TWO_PASS = {"zh", "pt", "id", "ur", "ru", "ja", "vi", "sw", "arz"}  # exact -14 LUFS (see track)


def dur(f):
    return float(subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)]))


def integrated(f):
    """Integrated loudness (LUFS) of a file."""
    err = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(f), "-af", "ebur128", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    return float(err[err.rfind("Summary:"):].split("I:")[1].split()[0])


def ff(*args):
    subprocess.run(["ffmpeg", "-v", "error", "-y", *args], check=True)


def english(lid):
    d = ROOT / "src/dub" / lid
    return (json.loads((d / "timings.json").read_text(encoding="utf-8")),
            json.loads((d / "content.json").read_text(encoding="utf-8"))["pages"],
            json.loads((d / "quizzes.json").read_text(encoding="utf-8"))["quizzes"])


def clip_starts(lid):
    """Absolute start (s) of every narration clip, as planLesson lays them out."""
    t, pages, quizzes = english(lid)
    frames = lambda s: math.ceil(s * FPS - 1e-9)
    seq = [("intro", None)]
    for p in pages:
        seq.append((p["key"], None))
        seq += [(q["key"], q) for q in quizzes if q["after"] == p["key"]]
    seq.append(("outro", None))
    start, out = 0, {}
    for key, q in seq:
        if q is None:
            out[key] = start / FPS
            start += frames(t[key] + PAD)
        else:
            think = q.get("think") or max(4, math.ceil(t[f"{key}_q"]))
            reveal = round((QUIZ_LEAD + think) * FPS)
            out[f"{key}_q"] = start / FPS
            out[f"{key}_a"] = (start + reveal) / FPS
            start += reveal + frames(t[f"{key}_a"] + PAD)
    return out, start


def fit(lid, lang):
    t, _, _ = english(lid)
    src, dst = ROOT / f"public/audio/{lid}_{lang}", ROOT / f"public/audio/{lid}_dub_{lang}"
    dst.mkdir(parents=True, exist_ok=True)
    tmp = ROOT / f"out/tmp/fit_{lid}_{lang}.wav"  # per lesson+language: runs can go in parallel
    speed = {}
    for k, e in t.items():
        ff("-i", str(src / f"{k}.mp3"), "-af",
           "areverse,silenceremove=start_periods=1:start_threshold=-50dB,areverse", str(tmp))
        r = max(1.0, dur(tmp) / (e + SPILL))
        ff("-i", str(tmp), "-af", f"atempo={r:.4f}", "-c:a", "libmp3lame", "-b:a", "128k", str(dst / f"{k}.mp3"))
        speed[k] = round(r, 4)
        print(f"{k:8} speed {r:.3f}  {dur(dst / f'{k}.mp3'):5.1f}s (English {e:.1f}s)")
    (dst / "speed.json").write_text(json.dumps(speed, indent=1), encoding="utf-8")


def srt_time(s):
    ms = round(s * 1000)
    return f"{ms // 3600000:02}:{ms // 60000 % 60:02}:{ms // 1000 % 60:02},{ms % 1000:03}"


def subtitles(lid, lang, starts, speed):
    """Sentence lines from the lesson's own caption words, moved to the dub timing."""
    words = json.loads((ROOT / f"src/captions/{lid}_{lang}/words.json").read_text(encoding="utf-8"))
    cues = []
    for k, ws in words.items():
        if k not in starts:
            continue
        line = []
        for i, w in enumerate(ws):
            line.append(w)
            if lang in CJK:
                nxt = ws[i + 1]["w"] if i + 1 < len(ws) else ""
                full = len("".join(x["w"] for x in line)) + len(nxt) > CJK[lang]
                done = w["w"].endswith(ENDS) or full or i == len(ws) - 1
            elif lang in TWO_PASS:
                # new languages: break at 8 words, but never leave a 1-3 word tail of the sentence
                # alone on the next line (up to 11 words then); else split long sentences evenly
                left, tail = 0, 0
                for x in ws[i + 1:]:
                    left += 1
                    tail += len(x["w"]) + 1
                    if x["w"].endswith(ENDS):
                        break
                fits = left <= 3 and len(line) + left <= 11 and len(" ".join(x["w"] for x in line)) + tail <= 84
                done = w["w"].endswith(ENDS) or i == len(ws) - 1 or (len(line) >= 8 and not fits)
            else:
                done = w["w"].endswith(ENDS) or len(line) >= 8 or i == len(ws) - 1
            if done:
                a = starts[k] + line[0]["s"] / speed[k]
                b = starts[k] + line[-1]["e"] / speed[k]
                if lang in CJK:  # clauses join without spaces; a Latin word keeps its spaces
                    txt = re.sub(r"(?<=[^\x00-\x7f]) (?=[^\x00-\x7f])", "", " ".join(x["w"] for x in line))
                    txt = re.sub("[，、；：]$", "", txt)  # a line-final comma reads oddly on screen
                else:
                    txt = " ".join(x["w"] for x in line)
                if lang in RTL:  # the script uses , and ? (caption sync splits on them): show ، and ؟
                    txt = "‏" + re.sub(r",(?=\s|$)", "،", txt).replace("?", "؟")
                    if lang == "ur":  # Urdu full stop
                        txt = re.sub(r"(?<!\d)\.(?=\s|$)", "۔", txt)
                cues.append((a, max(b, a + 1.0), txt))
                line = []
    cues.sort()
    return "".join(f"{i}\n{srt_time(a)} --> {srt_time(min(b, cues[i][0] if i < len(cues) else b))}\n{txt}\n\n"
                   for i, (a, b, txt) in enumerate(cues, 1))


def track(lid, lang):
    comp = COMP[lid]
    out = ROOT / "out/dub"
    video = out / f"{comp}_video.mp4"
    if not video.exists():  # music + effects stem only (scripts/render_me.sh), same audio
        video = out / f"{comp}_me.m4a"
    clips = ROOT / f"public/audio/{lid}_dub_{lang}"
    speed = json.loads((clips / "speed.json").read_text(encoding="utf-8"))
    starts, total = clip_starts(lid)
    vlen = dur(video)
    assert abs(vlen - total / FPS) < 0.5, f"video {vlen:.1f}s, timeline {total / FPS:.1f}s"

    # voice stem: every clip delayed to its English start
    keys = list(starts)
    inputs, chains = [], []
    for i, k in enumerate(keys, 1):
        inputs += ["-i", str(clips / f"{k}.mp3")]
        ms = round(starts[k] * 1000)
        chains.append(f"[{i}:a]aresample=48000,adelay={ms}|{ms}[v{i}]")
    vo = "".join(f"[v{i}]" for i in range(1, len(keys) + 1))
    mix = ";".join(chains) + f";{vo}amix=inputs={len(keys)}:normalize=0[voice];"         "[0:a]aresample=48000[me];[me][voice]amix=inputs=2:normalize=0:duration=first"
    dst = out / f"{comp}_{lang}.m4a"
    if lang in TWO_PASS:
        # one-pass loudnorm lands 0.7-1.4 LU under -14 on a whole lesson (the first 11 tracks
        # measure -14.7 to -15.4): measure the mix first, then normalise it to the target
        wav = ROOT / f"out/tmp/mix_{lid}_{lang}.wav"
        ff("-i", str(video), *inputs, "-filter_complex", mix + "[a]", "-map", "[a]", "-ar", "48000", str(wav))
        # linear loudnorm stops short when a peak would pass -1.5 dBTP, so: exact gain to -14 LUFS,
        # a fast limiter (-2 dBFS) for the few music/effect peaks, then one correction pass
        gain = -14 - integrated(wav)
        for _ in range(3):
            # limiter at 4x the sample rate, so it also catches the peaks between samples (true peak)
            ff("-i", str(wav), "-af", f"volume={gain:.2f}dB,aresample=192000,"
               "alimiter=limit=0.75:level=false:attack=1:release=60,aresample=48000",
               "-ar", "48000", "-c:a", "aac", "-b:a", "192k", str(dst))
            got = integrated(dst)
            if abs(got + 14) <= 0.15:
                break
            gain += -14 - got
        wav.unlink()
    else:  # the first 11 languages, as they were made
        ff("-i", str(video), *inputs, "-filter_complex", mix + ",loudnorm=I=-14:TP=-1.5:LRA=11[a]", "-map", "[a]",
           "-ar", "48000", "-c:a", "aac", "-b:a", "192k", str(dst))
    (out / f"{comp}_{lang}.srt").write_text(subtitles(lid, lang, starts, speed), encoding="utf-8")
    print(f"{comp}_{lang}.m4a + .srt")


def pack(lid, langs):
    comp = COMP[lid]
    out = ROOT / "out/dub"
    final = ROOT / "final/dub"
    final.mkdir(parents=True, exist_ok=True)
    args, maps, meta = ["-i", str(out / f"{comp}_video.mp4")], ["-map", "0:v"], []
    for n, lang in enumerate(langs):
        args += ["-i", str(out / f"{comp}_{lang}.m4a")]
    for n, lang in enumerate(langs):
        args += ["-i", str(out / f"{comp}_{lang}.srt")]
    for n, lang in enumerate(langs):
        code = LANG3.get(lang, lang)
        maps += ["-map", f"{1 + n}:a"]
        meta += [f"-metadata:s:a:{n}", f"language={code}", f"-metadata:s:s:{n}", f"language={code}"]
    for n in range(len(langs)):
        maps += ["-map", f"{1 + len(langs) + n}:s"]
    dst = final / f"{comp}.mp4"
    ff(*args, *maps, "-c:v", "copy", "-c:a", "copy", "-c:s", "mov_text", *meta,
       "-disposition:a:0", "default", "-disposition:s:0", "0", str(dst))
    files = [dst] + [out / f"{comp}_{lang}{ext}" for lang in langs for ext in (".m4a", ".srt")]
    DRIVE.mkdir(parents=True, exist_ok=True)
    for f in files:
        shutil.copy2(f, final / f.name) if f.parent != final else None
        shutil.copy2(f, DRIVE / f.name)
    print(f"wrote final/dub/{comp}.mp4 ({dst.stat().st_size / 1e6:.0f} MB, tracks {' '.join(langs)}) + Drive")


if __name__ == "__main__":
    cmd, lid, *langs = sys.argv[1:]
    if cmd == "fit":
        fit(lid, langs[0])
    elif cmd == "track":
        track(lid, langs[0])
    elif cmd == "srt":  # subtitles only, from the fitted clips (no new mix)
        sp = json.loads((ROOT / f"public/audio/{lid}_dub_{langs[0]}/speed.json").read_text(encoding="utf-8"))
        (ROOT / f"out/dub/{COMP[lid]}_{langs[0]}.srt").write_text(
            subtitles(lid, langs[0], clip_starts(lid)[0], sp), encoding="utf-8")
        print(f"{COMP[lid]}_{langs[0]}.srt")
    elif cmd == "pack":
        pack(lid, langs)
    elif cmd == "all":
        for lang in langs:
            fit(lid, lang)
            track(lid, lang)
        pack(lid, langs)
