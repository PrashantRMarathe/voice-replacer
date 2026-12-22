"""Basic Lean (English id bl) language dub tracks: voice + subtitles over the English video.

Basic Lean has its own scenes, so it does not go through the per-language lesson modules or
make_dub.py. Only the spoken text is translated (from the English), one line per clip.

  python tools/bl_dub.py src                    English spoken lines -> out/bl_tr/bl_src.txt ("key|text")
  python tools/bl_dub.py check  <lang>          check out/bl_tr/bl_<lang>.txt (every key, terms voiced)
  python tools/bl_dub.py voice  <lang>          edge-tts each clip (female voice), level to -29 LUFS
  python tools/bl_dub.py track  <lang>          fit to the English timing, mix over music+effects,
                                                -14 LUFS, subtitles -> out/dub/BasicLean_<lang>.m4a/.srt
  python tools/bl_dub.py publish <lang>         copy to final/dub/ and Drive FFIQ_indic/final/dub/
  python tools/bl_dub.py all <lang>             check + voice + track + publish

English data is read (never written) from ../course_video. The music + effects bed is
out/dub/BasicLean_me.m4a: the English BasicLeanME composition (voice off, sound on), audio only.
English terms stay in Latin letters in the translation (subtitles show them as in the video);
the voice says them through TERMS[lang] (tools/lesson_terms*.py) or, for Hindi, the SPOKEN
tables of the *_hi lesson modules plus HI_EXTRA below.
"""
import asyncio
import glob
import importlib
import json
import math
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EN = ROOT.parent / "course_video"
sys.path.insert(0, str(ROOT / "narration"))
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(EN / "narration"))
import pronounce  # noqa: E402
from lesson_terms import TERMS  # noqa: E402
from translate_lesson import LANGS  # noqa: E402

FPS, PAD, QUIZ_LEAD, SPILL = 30, 2.2, 1.2, 1.0
COMP = "BasicLean"
TR = ROOT / "out/bl_tr"
OUT = ROOT / "out/dub"
CLIPS = ROOT / "out/bl_dub"
DRIVE = Path("G:/My Drive/FFIQ_indic/final/dub")
LANGS = {"hi": ("Hindi", "hi-IN-SwaraNeural"), **LANGS}
# Vietnamese: the only female voice (HoaiMy) refuses many lines; the user chose the male voice (11 Dec 2026)
# The user (11 Dec 2026): stay female; sentences the voice refuses may be left silent (subtitle still shows).
SKIP_OK = {"vi"}
RTL = {"ar", "ur", "arz"}
CJK = {"zh": 18, "ja": 22}
ENDS = ("।", ".", "?", "!", "؟", "۔", "。", "！", "？")
# Basic Lean terms the older lesson tables may not have (voice forms)
HI_EXTRA = {"TAKT": "टैक्ट", "TIM WOODS": "टिम वुड्स", "Tim Woods": "टिम वुड्स", "Hansei": "हान-से",
            "Yokoten": "योको-टेन", "Taiichi Ohno": "ताइची ओनो", "U-shape": "यू-शेप", "IT": "आई-टी"}
EXTRA = {}  # lang -> {term: voice form}, filled in as languages need them


def terms(lang):
    if lang == "hi":
        t = {}
        for f in glob.glob(str(ROOT / "narration/*_hi.py")):
            src = Path(f).read_text(encoding="utf-8")
            m = re.search(r"^SPOKEN = (\{.*?^\})", src, re.S | re.M)
            if m:
                try:
                    t.update(eval(m.group(1), {}))
                except Exception:
                    pass
        t.update(HI_EXTRA)
    else:
        t = dict(TERMS.get(lang, {}))
    t.update(EXTRA.get(lang, {}))
    return t


def english():
    d = EN / "src/lessons/bl"
    t = json.loads((d / "timings.json").read_text(encoding="utf-8"))
    pages = json.loads((d / "content.json").read_text(encoding="utf-8"))["pages"]
    quizzes = json.loads((d / "quizzes.json").read_text(encoding="utf-8"))["quizzes"]
    return t, pages, quizzes


def clip_starts():
    t, pages, quizzes = english()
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
    return out, start / FPS


def ff(*args):
    subprocess.run(["ffmpeg", "-v", "error", "-y", *args], check=True)


def dur(f):
    return float(subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)]))


def integrated(f):
    err = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(f), "-af", "ebur128", "-f", "null", "-"],
                         capture_output=True, text=True, encoding="utf-8", errors="replace").stderr
    return float(err[err.rfind("Summary:"):].split("I:")[1].split()[0])


# ---------- source ----------
def src():
    import basic_lean as m
    lines = {"intro": m.INTRO_SCRIPT, "outro": m.OUTRO_SCRIPT}
    for p in m.PAGES:
        lines[p["key"]] = p["script"]
    for q in m.QUIZZES:
        lines[q["key"] + "_q"] = q["q_script"]
        lines[q["key"] + "_a"] = q["a_script"]
    order = list(clip_starts()[0])
    TR.mkdir(parents=True, exist_ok=True)
    txt = "".join(f"{k}|{' '.join(lines[k].split())}\n" for k in order)
    (TR / "bl_src.txt").write_text(txt, encoding="utf-8")
    print(f"{len(order)} lines, {sum(len(v.split()) for v in lines.values())} words -> out/bl_tr/bl_src.txt")


def read(lang):
    out = {}
    for ln in (TR / f"bl_{lang}.txt").read_text(encoding="utf-8").splitlines():
        if "|" in ln:
            k, v = ln.split("|", 1)
            out[k.strip()] = v.strip()
    return out


LATIN_WORD = re.compile(r"[A-Za-z][A-Za-z0-9\-]*")
LATIN_SCRIPT = {"es", "fr", "de", "pt", "id", "vi", "sw"}


def with_terms(text, lang):
    t = terms(lang)
    for en in sorted(t, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", t[en], text)
    return text


def voice_text(text, lang):
    return pronounce.fix(with_terms(text, lang), lang)


def check(lang):
    want = list(clip_starts()[0])
    tr = read(lang)
    problems = [f"missing {k}" for k in want if not tr.get(k)]
    problems += [f"extra key {k}" for k in tr if k not in want]
    if lang not in LATIN_SCRIPT:
        left = {}
        for k in want:
            for w in LATIN_WORD.findall(with_terms(tr.get(k, ""), lang)):
                left.setdefault(w, []).append(k)
        problems += [f"no voice form for '{w}' ({', '.join(ks[:4])})" for w, ks in sorted(left.items())]
    for p in problems:
        print("  " + p)
    print(f"check {lang}: {'OK' if not problems else f'{len(problems)} problem(s)'}")
    return not problems


# ---------- voice ----------
async def _voice(text, vname, mp3):
    import edge_tts
    sents = []
    comm = edge_tts.Communicate(text, vname, boundary="SentenceBoundary")
    with open(mp3, "wb") as f:
        async for c in comm.stream():
            if c["type"] == "audio":
                f.write(c["data"])
            elif c["type"] == "SentenceBoundary":
                sents.append((c["offset"] / 1e7, (c["offset"] + c["duration"]) / 1e7))
    return sents


def _voice_by_sentence(text, vname, raw, key):
    """Whole clip first; if refused, each sentence alone. A refused sentence becomes 1 s of silence."""
    for attempt in range(2):
        try:
            sents = asyncio.run(_voice(text, vname, raw))
            if raw.exists() and raw.stat().st_size > 0:
                return sents
        except Exception:
            pass
    parts, files, sents, t, skipped = split_sentences(text, ""), [], [], 0.0, 0
    for i, p in enumerate(parts):
        part = raw.with_name(f"{raw.stem}_{i}.wav")
        ok = False
        for attempt in range(3):
            tmp = raw.with_name(f"{raw.stem}_{i}.mp3")
            try:
                asyncio.run(_voice(p, vname, tmp))
                ok = tmp.exists() and tmp.stat().st_size > 0
            except Exception:
                ok = False
            if ok:
                ff("-i", str(tmp), "-ar", "24000", "-ac", "1", str(part))
                tmp.unlink()
                break
        if not ok:
            ff("-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono", "-t", "1", str(part))
            skipped += 1
        d = dur(part)
        sents.append((t, t + d))
        t += d
        files.append(part)
    lst = raw.with_suffix(".txt")
    lst.write_text("".join(f"file '{p.as_posix()}'\n" for p in files), encoding="utf-8")
    ff("-f", "concat", "-safe", "0", "-i", str(lst), "-c:a", "libmp3lame", "-b:a", "160k", str(raw))
    for p in files + [lst]:
        p.unlink()
    print(f"  {key}: by sentence, {skipped}/{len(parts)} silent")
    return sents


def voice(lang, force=False):
    d = CLIPS / lang
    d.mkdir(parents=True, exist_ok=True)
    tr, vname = read(lang), LANGS[lang][1]
    meta_f = d / "sentences.json"
    meta = json.loads(meta_f.read_text(encoding="utf-8")) if meta_f.exists() else {}
    for k in clip_starts()[0]:
        mp3 = d / f"{k}.mp3"
        if mp3.exists() and mp3.stat().st_size > 0 and k in meta and meta[k]["text"] == tr[k] and not force:
            continue
        raw = ROOT / f"out/tmp/bl_{lang}_{k}.mp3"
        raw.parent.mkdir(parents=True, exist_ok=True)
        import time
        if lang in SKIP_OK:
            sents = _voice_by_sentence(voice_text(tr[k], lang), vname, raw, k)
        else:
          for attempt in range(8):
            try:
                sents = asyncio.run(_voice(voice_text(tr[k], lang), vname, raw))
                if raw.exists() and raw.stat().st_size > 0:
                    break
            except Exception as e:  # socket timeouts / "no audio received" when throttled
                print(f"  {k}: retry {attempt + 1} ({e.__class__.__name__})")
            time.sleep(30 * (attempt + 1))
          else:
            raise SystemExit(f"{lang} {k}: no audio after 8 tries")
        ff("-i", str(raw), "-af", "loudnorm=I=-29:TP=-2:LRA=11", "-ar", "48000", "-c:a", "libmp3lame", "-b:a", "160k", str(mp3))
        raw.unlink()
        meta[k] = {"text": tr[k], "sents": sents}
        meta_f.write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"  voiced {k} {dur(mp3):.1f}s")
    print(f"voice {lang}: done")


# ---------- fit + track ----------
def split_sentences(text, lang):
    parts = re.findall(r".+?(?:[.!?।۔؟。！？](?=\s|$)|$)", text.strip())
    parts = [p.strip() for p in parts if p.strip()]
    return parts


def lines_of(sentence, lang):
    """A sentence broken into subtitle lines (<= ~84 chars, CJK by characters)."""
    if lang in CJK:
        s, n = sentence.replace(" ", ""), CJK[lang]
        k = max(1, math.ceil(len(s) / n))
        size = math.ceil(len(s) / k)
        return [s[i:i + size] for i in range(0, len(s), size)]
    words = sentence.split()
    k = max(1, math.ceil(len(sentence) / 84))
    size = math.ceil(len(words) / k)
    return [" ".join(words[i:i + size]) for i in range(0, len(words), size)]


def srt_time(s):
    ms = round(s * 1000)
    return f"{ms // 3600000:02}:{ms // 60000 % 60:02}:{ms // 1000 % 60:02},{ms % 1000:03}"


def track(lang):
    t, _, _ = english()
    starts, total = clip_starts()
    me = OUT / f"{COMP}_me.m4a"
    assert abs(dur(me) - total) < 0.5, f"music bed {dur(me):.1f}s, timeline {total:.1f}s"
    d = CLIPS / lang
    fitd = d / "fit"
    fitd.mkdir(exist_ok=True)
    meta = json.loads((d / "sentences.json").read_text(encoding="utf-8"))
    speed, cues = {}, []
    for k in starts:
        tmp = ROOT / f"out/tmp/bl_fit_{lang}.wav"
        ff("-i", str(d / f"{k}.mp3"), "-af",
           "areverse,silenceremove=start_periods=1:start_threshold=-50dB,areverse", str(tmp))
        try:
            dur(tmp)
        except ValueError:  # all silent (every sentence refused): keep it as is
            ff("-i", str(d / f"{k}.mp3"), str(tmp))
            print(f"  {k}: silent clip")
        r = max(1.0, dur(tmp) / (t[k] + SPILL))
        ff("-i", str(tmp), "-af", f"atempo={r:.4f}", "-c:a", "libmp3lame", "-b:a", "160k", str(fitd / f"{k}.mp3"))
        speed[k] = round(r, 4)
        length = dur(fitd / f"{k}.mp3")
        # subtitles: each sentence timed by the voice's sentence boundaries (else by length)
        sents = split_sentences(meta[k]["text"], lang)
        bounds = meta[k]["sents"]
        if len(bounds) == len(sents) and bounds:
            spans = [(a / r, b / r) for a, b in bounds]
        else:
            tot = sum(len(s) for s in sents) or 1
            acc, spans = 0.0, []
            for s in sents:
                a = acc / tot * length
                acc += len(s)
                spans.append((a, acc / tot * length))
        for s, (a, b) in zip(sents, spans):
            parts = lines_of(s, lang)
            tot = sum(len(p) for p in parts) or 1
            acc = 0.0
            for p in parts:
                pa = a + (b - a) * acc / tot
                acc += len(p)
                pb = a + (b - a) * acc / tot
                if lang in RTL:
                    p = "\u200f" + re.sub(r",(?=\s|$)", "،", p).replace("?", "؟")
                    if lang == "ur":
                        p = re.sub(r"(?<!\d)\.(?=\s|$)", "۔", p)
                cues.append((starts[k] + pa, starts[k] + max(pb, pa + 1.0), p))
    (d / "speed.json").write_text(json.dumps(speed, indent=1), encoding="utf-8")
    cues.sort()
    srt = "".join(f"{i}\n{srt_time(a)} --> {srt_time(min(b, cues[i][0] if i < len(cues) else b))}\n{txt}\n\n"
                  for i, (a, b, txt) in enumerate(cues, 1))
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"{COMP}_{lang}.srt").write_text(srt, encoding="utf-8")

    # mix in groups (an ffmpeg graph with 76 inputs is fine, but keep the command short on Windows)
    keys = list(starts)
    voice_wav = ROOT / f"out/tmp/bl_voice_{lang}.wav"
    groups, gfiles = [keys[i:i + 20] for i in range(0, len(keys), 20)], []
    for gi, g in enumerate(groups):
        inputs, chains = [], []
        for i, k in enumerate(g):
            inputs += ["-i", str(fitd / f"{k}.mp3")]
            ms = round(starts[k] * 1000)
            chains.append(f"[{i}:a]aresample=48000,adelay={ms}|{ms}[v{i}]")
        gf = ROOT / f"out/tmp/bl_voice_{lang}_{gi}.wav"
        ff(*inputs, "-filter_complex", ";".join(chains) + ";" + "".join(f"[v{i}]" for i in range(len(g)))
           + f"amix=inputs={len(g)}:normalize=0[a]", "-map", "[a]", "-ar", "48000", str(gf))
        gfiles.append(gf)
    ins = sum((["-i", str(g)] for g in gfiles), [])
    ff(*ins, "-filter_complex", "".join(f"[{i}:a]" for i in range(len(gfiles)))
       + f"amix=inputs={len(gfiles)}:normalize=0:duration=longest[a]", "-map", "[a]", "-ar", "48000", str(voice_wav))
    for g in gfiles:
        g.unlink()
    wav = ROOT / f"out/tmp/bl_mix_{lang}.wav"
    ff("-i", str(me), "-i", str(voice_wav), "-filter_complex",
       "[0:a]aresample=48000[me];[1:a]aresample=48000[vo];[me][vo]amix=inputs=2:normalize=0:duration=first[a]",
       "-map", "[a]", "-ar", "48000", str(wav))
    voice_wav.unlink()
    dst = OUT / f"{COMP}_{lang}.m4a"
    gain = -14 - integrated(wav)
    for _ in range(3):
        ff("-i", str(wav), "-af", f"volume={gain:.2f}dB,aresample=192000,"
           "alimiter=limit=0.75:level=false:attack=1:release=60,aresample=48000",
           "-ar", "48000", "-c:a", "aac", "-b:a", "192k", str(dst))
        got = integrated(dst)
        if abs(got + 14) <= 0.15:
            break
        gain += -14 - got
    wav.unlink()
    fast = sorted(speed.items(), key=lambda x: -x[1])[:3]
    print(f"track {lang}: {dst.name} {got:.1f} LUFS, {len(cues)} subtitles; fastest "
          + ", ".join(f"{k} {v:.2f}" for k, v in fast))
    return speed


def publish(lang):
    final = ROOT / "final/dub"
    final.mkdir(parents=True, exist_ok=True)
    DRIVE.mkdir(parents=True, exist_ok=True)
    for ext in (".m4a", ".srt"):
        f = OUT / f"{COMP}_{lang}{ext}"
        shutil.copy2(f, final / f.name)
        shutil.copy2(f, DRIVE / f.name)
    print(f"publish {lang}: final/dub + Drive FFIQ_indic/final/dub ({COMP}_{lang}.m4a/.srt)")


if __name__ == "__main__":
    cmd, *rest = sys.argv[1:]
    if cmd == "src":
        src()
    elif cmd == "check":
        sys.exit(0 if check(rest[0]) else 1)
    elif cmd == "voice":
        voice(rest[0], force="--force" in rest)
    elif cmd == "track":
        track(rest[0])
    elif cmd == "publish":
        publish(rest[0])
    elif cmd == "all":
        if not check(rest[0]):
            sys.exit(1)
        voice(rest[0])
        track(rest[0])
        publish(rest[0])
