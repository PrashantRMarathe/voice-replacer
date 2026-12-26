"""Sudden jumps, frozen or dark moments, page by page: a hand or a box that moves in ONE frame is seen by every viewer.
  python scripts/film/jumps.py <id> [page ...]        reads out/<id>/picture.mp4 (render.sh <id> join)
-> out/<id>/qc/<page>_jumps.jpg (before, at, after each jump) and <page>_sheet.jpg (24 moments). Look at them.
Lamps that blink, counters and screens that switch are found too: that is fine. Hands, heads, boxes and the camera may not jump."""
import json, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
R = Path(__file__).resolve().parents[2]; I = sys.argv[1]; O = R / "out" / I; (O / "qc").mkdir(parents=True, exist_ok=True); W, H = 320, 180
B = {b["key"]: (b["start"], b["dur"]) for b in json.loads((O / "plan.json").read_text())["blocks"]}

def one(k):
    s, n = B[k]; raw = subprocess.run(["ffmpeg", "-v", "error", "-threads", "2", "-ss", f"{max(0, s - .5) / 30:.4f}", "-i", str(O / "picture.mp4"), "-frames:v", str(n), "-vf", f"scale={W}:{H},format=rgb24", "-f", "rawvideo", "-"], capture_output=True).stdout
    c = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3); g = c.mean(3, dtype=np.float32); d = np.abs(np.diff(g, axis=0)); m = d.mean((1, 2)); b = d.reshape(len(d), 18, 10, 32, 10).mean((2, 4)).max((1, 2)); out = []
    for i in range(3, len(m) - 3):   # this step against its neighbours: over the whole picture, and in the 10x10 square that changes most
        near = lambda x: float(np.median(np.r_[x[i - 3:i], x[i + 1:i + 4]]))
        if m[i] > 2.2 * near(m) + .5 or b[i] > 2.6 * near(b) + 34: out.append(i + 1)
    still = []; run = 0
    for i, v in enumerate(m):
        run = run + 1 if v < .004 else 0
        if run == 30: still.append(i - 29)
    pic = lambda j: Image.fromarray(c[min(max(j, 0), len(c) - 1)])
    if out:
        s2 = Image.new("RGB", (W * 3, H * len(out[:12])))
        for r, x in enumerate(out[:12]):
            for q in range(3): s2.paste(pic(x - 1 + q), (q * W, r * H))
            ImageDraw.Draw(s2).text((4, r * H + 4), f"{k} @{x}", fill=(255, 255, 0))
        s2.save(O / f"qc/{k}_jumps.jpg", quality=80)
    s2 = Image.new("RGB", (W * 6, H * 4))
    for i in range(24): s2.paste(pic(int((i + .5) * len(c) / 24)), (i % 6 * W, i // 6 * H))
    s2.save(O / f"qc/{k}_sheet.jpg", quality=82); dark = [int(i) for i in np.flatnonzero(g[14:-14].mean((1, 2)) < 6)][:4]
    return f"{k}: {len(c)}/{n} frames{'' if len(c) == n else ' WRONG'}; jumps {out or 'none'}; frozen {still or 'none'}; dark {dark or 'none'}"

with ThreadPoolExecutor(3) as p:
    for r in p.map(one, sys.argv[2:] or list(B)): print(r, flush=True)
