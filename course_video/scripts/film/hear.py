"""Speech recognition listens to every English clip and compares it with the script (skipped, repeated or misread words, long gaps).
  ../.venv/Scripts/python.exe scripts/film/hear.py <id> [key ...]        needs: pip install faster-whisper
Small differences (17 / seventeen, names) are the recogniser's: listen to a clip only if whole words are missing or doubled."""
import difflib, json, re, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
R = Path(__file__).resolve().parents[2]
WORDS = lambda t: re.findall(r"[a-z0-9']+", t.lower().replace("’", "'").replace("-", " "))

def part(a):
    folder, keys, texts, names = a
    from faster_whisper import WhisperModel
    m = WhisperModel("small", device="cpu", compute_type="int8", cpu_threads=3); out = []
    def listen(k, **how):
        ws = [w for s in m.transcribe(str(R / f"public/audio/{folder}/{k}.mp3"), language="en", word_timestamps=True, condition_on_previous_text=False, **how)[0] for w in s.words]
        a, b = WORDS(texts[k]), WORDS(" ".join(w.word.strip() for w in ws)); q = difflib.SequenceMatcher(None, a, b, autojunk=False)
        d = [(" ".join(a[p:q_]), " ".join(b[r:u])) for o, p, q_, r, u in q.get_opcodes() if o != "equal"]
        return round(q.ratio(), 3), d, [(round(x.end, 1), round(y.start - x.end, 2)) for x, y in zip(ws, ws[1:]) if y.start - x.end > 1.3]
    for k in keys:
        r = listen(k, beam_size=3, initial_prompt=names or None)
        if r[0] < .93 or any(abs(len(x.split()) - len(y.split())) > 2 for x, y in r[1]): r = max(r, listen(k, beam_size=5))   # it sometimes skips a sentence that is there: listen again
        out.append((k, *r)); print(k, r[0], r[1], "gaps" if r[2] else "", r[2] or "", flush=True)
    return out

if __name__ == "__main__":
    i, *keys = sys.argv[1:]; cfg = json.loads((R / f"src/lessons/{i}/film.json").read_text(encoding="utf-8")); T = json.loads((R / f"out/{cfg['module']}.json").read_text(encoding="utf-8")); keys = keys or list(T); n = min(3, len(keys))
    with ProcessPoolExecutor(n) as p: r = [x for y in p.map(part, [(cfg.get("audio", cfg.get("data", i)), keys[j::n], T, cfg.get("names", "")) for j in range(n)]) for x in y]
    low = sorted((x[1], x[0]) for x in r if x[1] < .93); print(len(r), "clips, average match", round(sum(x[1] for x in r) / len(r), 3), "| read these again:", low or "none")
