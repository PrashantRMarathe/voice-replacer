"""Other languages for a film lesson (../course_video/docs/FILM_LESSON_GUIDE.md): one picture, one voice track + subtitles per language.
  python tools/film_dub.py <id> src                      the English spoken lines -> out/<id>_tr/bl_src.txt  ("key|text")
  python tools/film_dub.py <id> check  <lang ...>        every line there, terms have a voice form, same number of sentences as the English
  python tools/film_dub.py <id> voice  <lang ...> [-w3]  female edge-tts voice, 3 clips at a time; unchanged clips are kept
  python tools/film_dub.py <id> fit    <lang ...>        only the report: how fast each clip must be read (limit 1.14)
  python tools/film_dub.py <id> track  <lang ...>        line the sentences up with the English, mix over music + effects, -14 LUFS
  python tools/film_dub.py <id> pack   [lang ...]        one mp4: clean picture + English + these languages (default: all that exist)
  python tools/film_dub.py <id> publish                  copy the mp4 and the separate tracks to Drive FFIQ_indic/final/dub/ (or FFIQ_DUB_DIR)

Translations: out/<id>_tr/bl_<lang>.txt, rules docs/FILM_DUB_RULES.md. Optional out/<id>_tr/voice_forms.json: {"ja": {"DC-10": "..."}}
= how the voice says a word the subtitle keeps in Latin letters ("zh": {"DC": ""} = the voice reads it by itself).
How a track is made: each clip is cut in the pauses between its sentences; a sentence starts when the English one starts, or straight
after the one before it if the language is longer. Short languages are read up to 7% slower, long ones faster, never above 1.14."""
import asyncio, json, os, re, shutil, subprocess, sys, threading, time, wave
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import bl_dub as b   # language list, voices, term tables, subtitle lines (made for Basic Lean, shared)

SR, GAP, TOP = 48000, 0.30, 1.14
ORDER = "en hi ta te mr kn bn ml es fr de ar zh pt id ur ru ja vi sw arz".split()
ISO = dict(en="eng", hi="hin", ta="tam", te="tel", mr="mar", kn="kan", bn="ben", ml="mal", es="spa", fr="fra", de="deu", ar="ara", zh="zho", pt="por", id="ind", ur="urd", ru="rus", ja="jpn", vi="vie", sw="swa", arz="arz")
LOCK = threading.Lock()


def setup(i):
    global ID, OUT, WORDS
    ID, OUT = i, b.EN / "out" / i; cfg = json.loads((b.EN / f"src/lessons/{i}/film.json").read_text(encoding="utf-8"))
    b.COMP, b.TR, b.CLIPS = cfg["comp"], b.ROOT / f"out/{i}_tr", b.ROOT / f"out/{i}_dub"; b.TR.mkdir(parents=True, exist_ok=True); (b.ROOT / "out/tmp").mkdir(parents=True, exist_ok=True)
    b.DRIVE = Path(os.environ.get("FFIQ_DUB_DIR", str(b.DRIVE)))
    WORDS = json.loads((b.EN / f"src/captions/{i}/words.json").read_text(encoding="utf-8")); plan = json.loads((OUT / "plan.json").read_text())
    r = lambda n: json.loads((b.EN / f"src/lessons/{i}/{n}").read_text(encoding="utf-8")); starts = {c["key"]: (x["start"] + c["from"]) / 30 for x in plan["blocks"] for c in x["clips"]}
    b.english = lambda: (r("timings.json"), r("content.json")["pages"], r("quizzes.json")["quizzes"]); b.clip_starts = lambda: (starts, plan["total"] / 30)
    b.SCRIPT = json.loads((b.EN / f"out/{cfg['module']}.json").read_text(encoding="utf-8")); f = b.TR / "voice_forms.json"
    for l, t in (json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}).items(): b.EXTRA.setdefault(l, {}).update({k: v or k for k, v in t.items()}); OWN.update({(l, k) for k, v in t.items() if not v})
OWN = set()   # (language, word): the voice reads these Latin letters by itself


def src():
    keys = list(b.clip_starts()[0]); assert set(keys) == set(b.SCRIPT), set(keys) ^ set(b.SCRIPT)
    (b.TR / "bl_src.txt").write_text("".join(f"{k}|{' '.join(b.SCRIPT[k].split())}\n" for k in keys), encoding="utf-8"); print(len(keys), "lines ->", b.TR / "bl_src.txt")


def check(lang):
    keep = {w for l, w in OWN if l == lang}; old = b.LATIN_WORD
    if keep: b.LATIN_WORD = re.compile(rf"(?<![A-Za-z])(?!(?:{'|'.join(map(re.escape, keep))})(?![A-Za-z]))[A-Za-z][A-Za-z0-9\-]*")
    ok = b.check(lang); b.LATIN_WORD = old; tr = b.read(lang)
    d = [(k, len(english_sentences(k)[0]), len(b.split_sentences(tr[k], lang))) for k in tr if k in WORDS]; d = [x for x in d if x[1] != x[2]]
    print(f"  sentences: {'same as the English in every line' if not d else f'{len(d)} lines differ (key, English, here): {d[:8]}'}"); return ok


# ---------- voice ----------
def say(text, vname, f, tries, wait):
    for a in range(tries):
        try:
            s = asyncio.run(asyncio.wait_for(b._voice(text, vname, f), 60))
            if f.exists() and f.stat().st_size > 0 and s: return s
        except Exception: pass
        time.sleep(wait * (a + 1))


def by_sentence(text, lang, vname, raw):
    """The service refuses some sentences at random: each one alone, many tries, joined with a 0.45 s pause."""
    parts, sents, t = [], [], 0.0
    for i, s in enumerate(b.split_sentences(text, lang)):
        f, w = raw.with_name(f"{raw.stem}_{i}.mp3"), raw.with_name(f"{raw.stem}_{i}.wav")
        if not say(b.voice_text(s, lang), vname, f, 14, 1.5): return None, s
        b.ff("-i", str(f), "-af", "silenceremove=start_periods=1:start_threshold=-50dB,areverse,silenceremove=start_periods=1:start_threshold=-50dB,areverse,apad=pad_dur=0.45", "-ar", "24000", "-ac", "1", str(w)); f.unlink()
        d = b.dur(w); sents.append((round(t, 3), round(t + d - .45, 3))); t += d; parts.append(w)
    lst = raw.with_suffix(".txt"); lst.write_text("".join(f"file '{w.as_posix()}'\n" for w in parts), encoding="utf-8")
    b.ff("-f", "concat", "-safe", "0", "-i", str(lst), "-c:a", "libmp3lame", "-b:a", "160k", str(raw))
    for w in parts + [lst]: w.unlink()
    return sents, None


def record(job):
    lang, k, text, d, meta = job; raw = b.ROOT / f"out/tmp/film_{ID}_{lang}_{k}.mp3"; vname = b.LANGS[lang][1]
    sents = say(b.voice_text(text, lang), vname, raw, 1 if lang in ("vi", "ur") else 3, 6)
    if not sents:
        sents, bad = by_sentence(text, lang, vname, raw); print(f"  {lang} {k}: {'refused: ' + bad if bad else 'by sentence'}", flush=True)
        if bad: return k
    b.ff("-i", str(raw), "-af", "loudnorm=I=-29:TP=-2:LRA=11", "-ar", "48000", "-c:a", "libmp3lame", "-b:a", "160k", str(d / f"{k}.mp3")); raw.unlink()
    with LOCK: meta[k] = {"text": text, "sents": sents}; (d / "sentences.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")


def voice(lang, workers):
    if not check(lang): return False
    t0 = time.time(); d = b.CLIPS / lang; d.mkdir(parents=True, exist_ok=True); tr = b.read(lang); f = d / "sentences.json"; meta = json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}
    todo = [k for k in b.clip_starts()[0] if not ((d / f"{k}.mp3").exists() and (d / f"{k}.mp3").stat().st_size > 0 and meta.get(k, {}).get("text") == tr[k])]
    with ThreadPoolExecutor(workers) as ex: bad = [r for r in ex.map(record, [(lang, k, tr[k], d, meta) for k in todo]) if r]
    print(f"{lang}: {len(todo)} recorded, missing {bad or 'none'}, {time.time() - t0:.0f} s", flush=True); return not bad


# ---------- track ----------
def english_sentences(k):
    out, new = [], True
    for w in WORDS[k]:
        if new: out.append(w["s"])
        new = bool(re.search(r"[.!?][\"”’']?$", w["w"]))
    return out, WORDS[k][-1]["e"]

def load(mp3, tempo=1.0):
    af = ["-af", f"atempo={tempo:.4f}"] if abs(tempo - 1) > .001 else []
    return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(mp3), *af, "-ar", str(SR), "-ac", "1", "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32)

def env(x): n = len(x) // 480; return np.sqrt((x[:n * 480].reshape(n, 480) ** 2).mean(1) + 1e-12)   # 10 ms loudness steps

def pieces(x, marks):
    """[(first loud step, last loud step, cut before, cut after)] of each spoken sentence"""
    e = env(x); loud = e > 10 ** (-47 / 20); cuts = [0]
    for (_, end), (st, _) in zip(marks, marks[1:]):
        lo, hi = max(int((end - .12) * 100), cuts[-1] + 5), min(int((st + .18) * 100), len(e) - 1)
        if hi <= lo + 1: lo, hi = max(int(st * 100) - 8, cuts[-1] + 1), min(int(st * 100) + 8, len(e) - 1)
        w = np.convolve(e[lo:hi], np.ones(5) / 5, "same"); cuts.append(lo + int(w.argmin()))
    cuts.append(len(e)); out = []
    for a, z in zip(cuts, cuts[1:]): i = np.flatnonzero(loud[a:z]); out.append((a + i[0], a + i[-1] + 1, a, z) if len(i) else None)
    return out

def split_joined(x, marks, sents):
    """The voice sometimes gives one time mark for two or three sentences: find which, and cut them at the longest pause near the expected place"""
    n, m = len(sents), len(marks)
    if m >= n: return marks
    c = np.cumsum([0] + [len(s) + 4 for s in sents]); d = [z - a for a, z in marks]; rate = c[-1] / sum(d); best = {(0, 0): (0.0, None)}
    for j in range(m):
        for i in range(j + 1, n - (m - j - 1) + 1):
            o = [(best[(j, h)][0] + abs(np.log((c[i] - c[h]) / d[j] / rate)) ** 2 * (c[i] - c[h]), h) for h in range(j, i) if (j, h) in best]
            if o: best[(j + 1, i)] = min(o)
    i, groups = n, []
    for j in range(m, 0, -1): h = best[(j, i)][1]; groups.append((h, i)); i = h
    e = env(x); quiet = np.convolve(e < 10 ** (-42 / 20), np.ones(3) / 3, "same") > .9; out = []
    for (a, z), (h, i) in zip(marks, groups[::-1]):
        runs, s = [], None
        for q in range(int(a * 100) + 20, min(int(z * 100) - 20, len(e))):
            if quiet[q] and s is None: s = q
            if s is not None and (not quiet[q]): runs.append((s / 100, q / 100)); s = None
        at = a
        for g in range(h + 1, i):
            want = a + (z - a) * (c[g] - c[h]) / (c[i] - c[h]); near = [u for u in runs if u[0] > at + .3 and u[1] - u[0] >= .1]
            if not near: break
            u = max(near, key=lambda u: min(u[1] - u[0], .7) - .3 * abs((u[0] + u[1]) / 2 - want)); out.append((at, u[0])); at = u[1]
        out.append((at, z))
    return out

def targets(k, n, marks):
    en, end = english_sentences(k)
    if len(en) == n: return en
    f = [(m[0] - marks[0][0]) / (marks[-1][1] - marks[0][0]) for m in marks]   # another count: nearest English start by share of the clip
    t = [en[int(np.argmin([abs((s - en[0]) / (end - en[0]) - x) for s in en]))] for x in f]; return [max(t[:i + 1]) for i in range(n)]

def place(P, T, r):
    pos, last = [], None
    for p, t in zip(P, T):
        s = t if last is None else max(t, last + GAP); pos.append(s); last = s + (.5 if p is None else (p[1] - p[0]) / 100 / r)
    return pos, last

def fit(lang, k, meta, room, sound):
    x = load(b.CLIPS / lang / f"{k}.mp3"); marks = split_joined(x, meta[k]["sents"], b.split_sentences(meta[k]["text"], lang)); P = pieces(x, marks); T = targets(k, len(P), marks); en, end = english_sentences(k)
    talk = sum((p[1] - p[0]) / 100 for p in P if p); r = min(1.0, max(.93, talk / max(end - en[0] - GAP * 2 * (len(en) - 1), .5)))
    while True:
        pos, last = place(P, T, r); late = max(p - t for p, t in zip(pos, T))
        if r >= 1.3 or (last <= room and (late <= 1.0 or r >= 1.12)): break
        r += .01
    r = float(r); return P, [float(p) for p in pos], float(late), r, load(b.CLIPS / lang / f"{k}.mp3", r) if sound else None

def lines(lang, k, meta, pos, P, r):
    s = b.split_sentences(meta[k]["text"], lang); out = []
    if len(s) != len(P):   # the voice joined two sentences: share the text out by length
        tot, acc, g = sum(map(len, s)), 0, [[] for _ in P]; w = np.cumsum([0] + [(p[1] - p[0]) if p else 1 for p in P]); w = w / w[-1]
        for q in s: g[min(len(P) - 1, int(np.searchsorted(w, (acc + len(q) / 2) / tot) - 1))].append(q); acc += len(q)
        s = [" ".join(q) for q in g]
    for q, a, p in zip(s, pos, P):
        if not q: continue
        L = b.lines_of(q, lang); tot = sum(map(len, L)) or 1; d = ((p[1] - p[0]) / 100 / r) if p else 1; acc = 0
        for ln in L:
            t0 = a + d * acc / tot; acc += len(ln); t1 = a + d * acc / tot
            if lang in b.RTL: ln = "\u200f" + re.sub(r",(?=\s|$)", "،", ln).replace("?", "؟")
            out.append((t0, max(t1 + .25, t0 + 1), ln))
    return out

def read_wav(f):   # ffmpeg writes 24-bit wav in a form Python's own wave module can't open
    return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-ar", str(SR), "-ac", "2", "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2)

def track(lang, sound=True):
    t, _, _ = b.english(); starts, total = b.clip_starts(); meta = json.loads((b.CLIPS / lang / "sentences.json").read_text(encoding="utf-8")); tr = b.read(lang)
    old = [k for k in starts if meta.get(k, {}).get("text") != tr[k]]
    if old: print(f"{lang}: record these first (`voice {lang}`): {old}"); return False
    with ThreadPoolExecutor(6) as ex: done = list(ex.map(lambda k: fit(lang, k, meta, t[k] + b.SPILL, sound), starts))
    speed = {k: round(d[3], 3) for k, d in zip(starts, done)}; lates = {k: round(d[2], 2) for k, d in zip(starts, done)}; bad = [k for k, v in speed.items() if v > TOP]; top = lambda d: sorted(d.items(), key=lambda v: -v[1])[:4]
    (b.CLIPS / lang / "speed.json").write_text(json.dumps(speed, indent=1), encoding="utf-8")
    print(f"{lang}: speed {min(speed.values()):.2f}-{max(speed.values()):.2f} (fastest {top(speed)}), seconds behind the English {top(lates)}" + (f" | TOO FAST, shorten the text and record again: {bad}" if bad else ""), flush=True)
    if not sound or bad: return not bad
    voice_, cues = np.zeros(int(total * SR) + SR, np.float32), []
    for k, (P, pos, _, r, x) in zip(starts, done):
        cues += [(starts[k] + a, starts[k] + z, s) for a, z, s in lines(lang, k, meta, pos, P, r)]
        for p, s in zip(P, pos):
            if p is None: continue
            a, z = max(p[2], p[0] - 8), min(p[3], p[1] + 25)   # keep a little breath before and the natural tail after
            seg = x[int(a * 480 / r):int(z * 480 / r)].copy(); n = min(240, len(seg) // 2); seg[:n] *= np.linspace(0, 1, n); m = min(960, len(seg) // 2); seg[-m:] *= np.linspace(1, 0, m)
            at = int((starts[k] + s) * SR) - int((p[0] - a) * 480 / r); seg = seg[max(0, -at):]; at = max(0, at); seg = seg[:len(voice_) - at]; voice_[at:at + len(seg)] += seg
    cues.sort(); cues = [(a, min(z, cues[i + 1][0]) if i + 1 < len(cues) else z, s) for i, (a, z, s) in enumerate(cues)]; b.OUT.mkdir(parents=True, exist_ok=True)
    (b.OUT / f"{b.COMP}_{lang}.srt").write_text("".join(f"{i}\n{b.srt_time(a)} --> {b.srt_time(z)}\n{s}\n\n" for i, (a, z, s) in enumerate(cues, 1)), encoding="utf-8")
    bed = read_wav(OUT / "bed.wav"); m = bed + voice_[:len(bed), None]; assert np.abs(m).max() < 1, "mix clips"; wav = b.ROOT / f"out/tmp/film_{ID}_{lang}.wav"
    with wave.open(str(wav), "wb") as w: w.setnchannels(m.shape[1]); w.setsampwidth(2); w.setframerate(SR); w.writeframes((m * 32767).astype("<i2").tobytes())
    dst = b.OUT / f"{b.COMP}_{lang}.m4a"; gain = -14 - b.integrated(wav) + .15
    for _ in range(3):
        b.ff("-i", str(wav), "-af", f"volume={gain:.2f}dB,aresample=192000,alimiter=limit=0.75:level=false:attack=1:release=60,aresample=48000", "-ar", "48000", "-c:a", "aac", "-b:a", "192k", str(dst)); got = b.integrated(dst)
        if abs(got + 14) <= .15: break
        gain += -14 - got
    wav.unlink(); print(f"  {dst.name}: {got:.1f} LUFS, {b.dur(dst):.1f} s of {total:.1f} s, {len(cues)} subtitles", flush=True); return abs(got + 14) <= .5 and abs(b.dur(dst) - total) < .2


def pack(langs):
    b.ff("-i", str(OUT / "sound_master.wav"), "-c:a", "aac", "-b:a", "192k", str(b.OUT / f"{b.COMP}_en.m4a")); shutil.copy2(OUT / f"{b.COMP}_en.srt", b.OUT)
    has = lambda l: (b.OUT / f"{b.COMP}_{l}.m4a").exists() and (b.OUT / f"{b.COMP}_{l}.srt").exists(); L = ["en"] + [l for l in ORDER[1:] if (l in langs if langs else has(l))]; assert all(map(has, L)), [l for l in L if not has(l)]
    f = b.ROOT / f"final/dub/{b.COMP}.mp4"; f.parent.mkdir(parents=True, exist_ok=True); ins, maps, meta = ["-i", str(OUT / "picture.mp4")], ["-map", "0:v"], []
    for t, (ext, st) in enumerate(((".m4a", "a"), (".srt", "s"))):
        for j, l in enumerate(L): ins += ["-i", str(b.OUT / f"{b.COMP}_{l}{ext}")]; maps += ["-map", f"{1 + t * len(L) + j}:{st}"]; meta += [f"-metadata:s:{st}:{j}", f"language={ISO[l]}"]
    b.ff(*ins, *maps, "-c:v", "copy", "-c:a", "copy", "-c:s", "mov_text", *meta, "-disposition:a", "0", "-disposition:a:0", "default", "-disposition:s", "0", "-movflags", "+faststart", str(f))
    n = subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type", "-of", "csv=p=0", str(f)], text=True).split(); a, s = n.count("audio"), n.count("subtitle")
    print(f"{f}: {a} voices, {s} subtitles ({' '.join(L)}), {f.stat().st_size / 1e6:.0f} MB; not in it: {[l for l in ORDER if l not in L] or 'none'}"); return a == s == len(L)


def publish():
    b.DRIVE.mkdir(parents=True, exist_ok=True); F = [b.ROOT / f"final/dub/{b.COMP}.mp4"] + [x for l in ORDER for x in (b.OUT / f"{b.COMP}_{l}.m4a", b.OUT / f"{b.COMP}_{l}.srt") if x.exists()]
    for f in F: shutil.copy2(f, b.DRIVE / f.name); assert (b.DRIVE / f.name).stat().st_size == f.stat().st_size, f.name
    print(len(F), "files ->", b.DRIVE); return True


if __name__ == "__main__":
    if len(sys.argv) < 3: sys.exit(__doc__)
    sys.stdout.reconfigure(encoding="utf-8", errors="replace"); i, cmd, *rest = sys.argv[1:]; w = next((int(x[2:]) for x in rest if x.startswith("-w")), 3); langs = [x for x in rest if not x.startswith("-")]; setup(i)
    if cmd == "src": src(); sys.exit(0)
    if cmd in ("pack", "publish"): sys.exit(not (pack(langs) if cmd == "pack" else publish()))
    f = {"check": check, "voice": lambda l: voice(l, w), "fit": lambda l: track(l, False), "track": track}.get(cmd) or sys.exit(__doc__)
    sys.exit(not all([f(l) for l in (langs or sys.exit("name a language"))]))
