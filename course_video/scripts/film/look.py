"""Large pictures from the finished video, 3 of every page (early, middle, just before the end) -> out/<id>/qc/look_N.jpg, 4x5 on a sheet.
Look at every sheet: text over text, a label touching the edge, a face covered.   python scripts/film/look.py <id> [file.mp4]"""
import io, json, subprocess, sys
from concurrent.futures import ThreadPoolExecutor as Pool
from pathlib import Path
from PIL import Image, ImageDraw
R = Path(__file__).resolve().parents[2]; I = sys.argv[1]; O = R / "out" / I; (O / "qc").mkdir(parents=True, exist_ok=True)
V = sys.argv[2] if len(sys.argv) > 2 else str(R / f"out/{json.loads((R / f'src/lessons/{I}/film.json').read_text())['comp']}.mp4")
F = [(b["key"], int(b["start"] + b["dur"] * f)) for b in json.loads((O / "plan.json").read_text())["blocks"] for f in ((.3, .62, .95) if b["dur"] > 300 else (.6,))]
def one(x):
    k, n = x; im = Image.open(io.BytesIO(subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{n / 30:.3f}", "-i", V, "-frames:v", "1", "-vf", "scale=600:-1", "-c:v", "bmp", "-f", "image2pipe", "-"], capture_output=True, check=True).stdout)).convert("RGB")
    d = ImageDraw.Draw(im); t = f"{k} {n // 1800}:{n // 30 % 60:02d}"; d.rectangle((520, 318, 600, 338), fill="black"); d.text((526, 322), t, fill="yellow"); return im
with Pool(6) as p: ims = list(p.map(one, F))
for s in range(0, len(ims), 20):
    M = Image.new("RGB", (2412, 5 * 342), "white")
    for j, im in enumerate(ims[s:s + 20]): M.paste(im, (j % 4 * 604, j // 4 * 342))
    M.save(O / f"qc/look_{s // 20}.jpg", quality=88)
print(len(F), "pictures on", -(-len(ims) // 20), "sheets ->", O / "qc")
