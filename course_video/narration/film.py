"""Voice and sound of a film lesson (docs/FILM_LESSON_GUIDE.md).   python narration/film.py <id> <command>

  check             script style, words, expected length
  temp [key ...]    temporary female edge-tts voice, 4 clips at a time: only to time and draw the scenes
  queue [--all]     the texts -> Drive FFIQ_voice/input/ (then the user clicks Run all in Colab); later only the changed ones
  import [--check]  Colab is done: check the cloned voice (F5, approved voice clip, pace), import it, new timing
  mix [--bed]       voice + music + effects -> out/<id>/sound.wav ; --bed = no voice -> bed.wav (under other languages)
  master            sound.wav -> sound_master.wav at -14 LUFS

<id> is the folder in src/lessons/ with a film.json: {"id", "comp", "module"}. FFIQ_VOICE_DIR = another Drive folder.
Also in film.json: "data" = a remake, it takes texts, voice and timing of that lesson (only mix and master work then);
"audio" = its voice folder in public/audio/, if that is not "data"; "dip": true = effects go 8 dB under the voice while it speaks."""
import asyncio, importlib, json, os, re, shutil, subprocess, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib as L

R = L.ROOT; SR = 48000; FPS = 30
DRIVE = Path(os.environ.get("FFIQ_VOICE_DIR", "G:/My Drive/FFIQ_voice"))
TEMP_VOICE = "en-US-AvaNeural"   # every voice in the course is female


def replan(i):
    subprocess.run(["node", "--disable-warning=MODULE_TYPELESS_PACKAGE_JSON", "scripts/film/plan.mjs", i], cwd=R, check=False)


def check(M, O):
    import lint_scripts
    issues = lint_scripts.lint(M); words = {k: len(t.split()) for k, t in L.scenes(M)}; n = sum(words.values())
    for x in issues: print("  style", x)
    think = sum(max(4, words[f"{q['key']}_q"] / 2.6) + 1.2 for q in M.QUIZZES)
    print(f"{len(words)} clips, {n} words, about {(n / 126 * 60 + think * .3 + 2.2 * len(words)) / 60:.1f} min in the cloned voice, {len(issues)} style remark(s)")


# ---------- voice ----------
def temp(M, O, keys):
    if (O / "voice.txt").exists() and "--force" not in keys:
        sys.exit("The cloned voice is already in place: `temp --force` would replace it with the temporary one.")
    L.VOICE = TEMP_VOICE; texts = dict(L.scenes(M)); keys = [k for k in keys if k != "--force"] or list(texts)
    audio, _, _ = L.paths(M); tmp = O / "temp_voice"; tmp.mkdir(parents=True, exist_ok=True)

    async def one(k, sem):
        async with sem:
            for a in range(4):
                try:
                    w = await L._voice(M, k, texts[k], tmp / f"{k}.mp3")
                    if (tmp / f"{k}.mp3").stat().st_size > 5000: return k, w
                except Exception as e: print("retry", k, e)
                await asyncio.sleep(2 + 3 * a)
            sys.exit(f"no audio for {k}")

    async def every():
        sem = asyncio.Semaphore(4); return dict(await asyncio.gather(*(one(k, sem) for k in keys)))
    got = asyncio.run(every()); words = L.load_words(M)
    for k in keys:
        src, dst = tmp / f"{k}.mp3", audio / f"{k}.mp3"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-af", f"volume={L.match_gain(src)}dB", "-ar", "44100", "-b:a", "192k", str(dst)], check=True)
        words[k] = got[k] if len(got[k]) == len(texts[k].split()) else L.aligned_word_times(texts[k], dst)
    L.write_outputs(M, words); (O / "voice.txt").unlink(missing_ok=True); replan(M.ID)


def spoken(M): return {k: L.say(M, t) for k, t in L.scenes(M)}
def stored(f): return json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}
def store(f, d): f.write_text(json.dumps(d, indent=2, ensure_ascii=False), encoding="utf-8")


def queue(M, O, everything):
    """The first time all clips. After an import only the clips whose text changed."""
    want, voiced = spoken(M), stored(O / "voiced.json"); part = want if everything or not voiced else {k: v for k, v in want.items() if voiced.get(k) != v}
    if not part: sys.exit("Nothing to clone: the voice already says exactly this script (--all = clone everything again).")
    store(L.OUT / f"{M.NAME}.json", want); store(O / "queued.json", part); dst = DRIVE / "input" / f"{M.NAME}.json"; store(dst, part)
    print(f"{len(part)} of {len(want)} clips queued -> {dst}", "" if len(part) == len(want) else list(part), "\nNow the user opens colab_clone_drive.ipynb and clicks Run all.")


def import_voice(M, O, only_check):
    import watch_drive as w
    b = DRIVE / "output" / M.NAME; want = spoken(M); part = stored(O / "queued.json") or want
    if (b / "_ERROR.json").exists(): sys.exit("Colab error: " + (b / "_ERROR.json").read_text()[:500])
    if not (b / "_DONE.json").exists(): sys.exit(f"not finished yet: no {b / '_DONE.json'}")
    if (DRIVE / "input" / f"{M.NAME}.json").exists(): sys.exit("the queued texts are still in input/: Colab has not finished this round")
    done = json.loads((b / "_DONE.json").read_text()); assert set(done.get("keys", part)) == set(part), "output/ holds another round than the one queued last: wait for Drive to sync"
    old = [k for k in part if part[k] != want.get(k)]; assert not old, ("the script changed after it was queued: queue again", old)
    every, L.scenes = L.scenes, lambda m: [(k, t) for k, t in every(m) if k in part]   # the gate looks at this round's clips
    if not any(re.fullmatch(r"p\d+", k) for k in part): w.brightness = lambda paths: 0  # it is measured on pages
    bad = w.quality_gate(b, M, done)
    pace = sorted((len(t.split()) / L.dur(b / f"{k}.wav") * 60, k) for k, t in L.scenes(M) if (b / f"{k}.wav").exists()); L.scenes = every
    print(len(part), "clips; slowest", [(k, round(v)) for v, k in pace[:4]], "fastest", [(k, round(v)) for v, k in pace[-4:]], "words a minute")
    print("PROBLEMS:" if bad else "voice OK", *bad, sep="\n  ")
    if bad or only_check: sys.exit(1 if bad else 0)
    L.import_clones(M, b); (O / "voice.txt").write_text(f"cloned voice from {b}\n"); store(O / "voiced.json", want); replan(M.ID)


# ---------- sound ----------
def mix(M, O, bed, cfg):
    """The renderer lists every sound (scripts/list_sounds.mjs) in seconds; letting it mix them takes over 1.5 h for 40 minutes."""
    import numpy as np
    plan = json.loads((O / "plan.json").read_text()); total = plan["total"]; ev = {}; pre = f"{cfg.get('audio', M.ID)}/"
    files = sorted(O.glob("sounds_*.json")); assert files, "no sounds_*.json: render.sh <id> sound"
    for f in files:
        d = json.loads(f.read_text()); assert d["frames"] == total, (f.name, d["frames"], total); every = d.get("every", 20)
        for s in d["sounds"]:
            e = ev.setdefault((s["file"], s["start"]), dict(s)); e["last"] = max(e["last"], s["last"]); e["volume"] = max(e["volume"], s["volume"])
    want = {(f"{pre}{c['key']}.mp3", b["start"] + c["from"]) for b in plan["blocks"] for c in b["clips"]}; have = {k for k in ev if k[0].startswith(pre)}
    assert have == want, ("voice clips differ from the plan: bundle again?", sorted(want ^ have)[:6])
    starts = [b["start"] for b in plan["blocks"]] + [total]; cache = {}

    def load(f):
        if f not in cache:
            raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(R / "public/audio" / f), "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"], capture_output=True, check=True).stdout
            cache[f] = np.frombuffer(raw, np.float32).reshape(-1, 2)
        return cache[f]
    n = total * SR // FPS; out = np.zeros((n, 2), np.float32); vo = np.zeros((n, 2), np.float32); voice = 0; dip = cfg.get("dip"); fx = np.zeros((n, 2), np.float32) if dip else out
    # looping music is listed once per loop: lay it down ONCE (else it stacks up louder than the voice). It fades in over ~6 s, so each repeat starts 6 s early
    m = load("music.mp3"); b = np.zeros((n, 2), np.float32)
    for i in range(0, n, len(m) - 6 * SR): k = min(len(m), n - i); b[i:i + k] += m[:k]
    t = np.arange(n, dtype=np.float64) * FPS / SR
    out += b * (0.07 * np.interp(t, [0, 60, total - 90, total], [0, 1, 1, 0]))[:, None].astype(np.float32); del t, b
    for (f, st), e in sorted(ev.items(), key=lambda x: x[0][1]):
        if f == "music.mp3" or (bed and not dip and f.startswith(pre)): continue
        a = load(f); i = st * SR // FPS; end = min(x for x in starts if x > st); lim = min(len(a), n - i, (end - st) * SR // FPS)
        if f.startswith(pre):
            assert lim > len(a) - SR // 10, ("voice clip cut", f); voice += 1; cache.pop(f); vo[i:i + lim] += a[:lim] * e["volume"]; continue   # mp3 files end with a little padding
        lim = min(lim, (e["last"] - st + every) * SR // FPS)   # it stops where its scene stops it
        seg = a[:lim] * e["volume"]
        if lim < len(a): k = min(lim, int(0.08 * SR)); seg[-k:] *= np.linspace(1, 0, k, dtype=np.float32)[:, None]
        fx[i:i + lim] += seg
    if dip:   # an effect that comes close to the voice goes down to 8 dB under it, smoothly, per 0.2 s (also in bed.wav: the other languages speak at the same moments)
        w = SR // 5; q = n // w; lv = lambda x: 10 * np.log10((x[:q * w].reshape(-1, w * 2) ** 2).mean(1) + 1e-12); V, X = lv(vo), lv(fx)
        cut = np.where(V > np.percentile(V, 90) - 12, np.clip(X - V + 8, 0, 12), 0); p = np.pad(cut, 1); cut = np.maximum(np.maximum(p[:-2], p[2:]) * .7, cut)
        fx *= (10 ** (-np.interp(np.arange(n), (np.arange(q) + .5) * w, cut) / 20))[:, None].astype(np.float32); out += fx; print(f"effects dipped under the voice for {(cut > .5).sum() / 5:.0f} s")
    if not bed:   # is the voice clearly on top, on every page?
        w = SR * 2 // 5; db = lambda x: 10 * np.log10((x[:n // w * w].reshape(-1, w * 2) ** 2).mean(1) + 1e-12); V, B = db(vo), db(out); on = V > np.percentile(V, 90) - 12
        low = [(b["key"], round(float(d), 1)) for b in plan["blocks"] for s in [slice(b["start"] * SR // FPS // w, (b["start"] + b["dur"]) * SR // FPS // w)] if on[s].any() and (d := np.median((V - B)[s][on[s]])) < 5]
        print(f"voice over background: middle {np.median((V - B)[on]):.1f} dB, quietest tenth {np.percentile((V - B)[on], 10):.1f} dB"); assert not low, ("background too loud on", low)
        out += vo
    peak = float(np.abs(out).max()); print(f"{len(ev)} sounds, {voice} voice clips, peak {peak:.3f}, {n / SR:.2f} s"); assert peak < 1 and voice == (0 if bed and not dip else len(want))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ac", "2", "-ar", str(SR), "-i", "-", "-c:a", "pcm_s24le", str(O / ("bed.wav" if bed else "sound.wav"))], input=out.tobytes(), check=True)


def measure(f):
    e = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(f), "-af", "ebur128=peak=true:framelog=quiet", "-f", "null", "-"], capture_output=True, text=True).stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", e)[-1]), float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", e)[-1])


def master(M, O):
    """One steady gain and a peak limiter. Never loudnorm on a mix: it pumps the quiet music up and down."""
    raw, _ = measure(O / "sound.wav"); gain = -14 - raw
    for _ in range(3):   # the limiter takes a little loudness away: correct for it
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(O / "sound.wav"), "-af", f"volume={gain:.2f}dB,aresample=192000,alimiter=limit=0.84:attack=5:release=60:level=disabled,aresample=48000", "-c:a", "pcm_s24le", str(O / "sound_master.wav")], check=True)
        got, peak = measure(O / "sound_master.wav")
        if abs(got + 14) <= 0.2: break
        gain += -14 - got
    print(f"raw {raw} LUFS, gain {gain:+.2f} dB -> {got} LUFS, true peak {peak} dBFS"); assert abs(got + 14) <= 0.4 and peak <= -1


if __name__ == "__main__":
    if len(sys.argv) < 3: sys.exit(__doc__)
    i, cmd, *rest = sys.argv[1:]; cfg = json.loads((R / f"src/lessons/{i}/film.json").read_text(encoding="utf-8"))
    M = importlib.import_module(cfg["module"]); assert M.ID == cfg.get("data", i), (M.ID, i); O = R / "out" / i; O.mkdir(parents=True, exist_ok=True)
    if "data" in cfg and cmd in ("temp", "queue", "import"): sys.exit(f"{i} is a remake: its voice is the voice of {cfg['data']}. Make or import it there.")
    if cmd == "check": check(M, O)
    elif cmd == "temp": temp(M, O, rest)
    elif cmd == "queue": queue(M, O, "--all" in rest)
    elif cmd == "import": import_voice(M, O, "--check" in rest)
    elif cmd == "mix": mix(M, O, "--bed" in rest, cfg)
    elif cmd == "master": master(M, O)
    else: sys.exit(__doc__)
