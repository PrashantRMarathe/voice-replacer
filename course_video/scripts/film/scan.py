"""Reads out/<id>/scan (scan.mjs): moments with (almost) nothing drawn in the picture area, as page @frame.   python scripts/film/scan.py <id>
Only upright edges count: a floor line or a horizon is not a drawing. Pages listed in film.json "wide" are measured over the full width."""
import collections, glob, json, os, re, sys
import numpy as np
from PIL import Image
i = sys.argv[1]; wide = set(json.load(open(f"src/lessons/{i}/film.json")).get("wide", [])) | {"intro", "outro"}; r = collections.defaultdict(list)
for p in sorted(glob.glob(f"out/{i}/scan/*.jpg")):
    k, n = re.match(r"(\w+?)_(\d+)", os.path.basename(p)).groups(); x = np.asarray(Image.open(p).convert("L")).astype(int); h, w = x.shape
    a = x[int(h * (0.12 if k in wide else 0.17)):int(h * 0.97), 0 if k in wide else int(w * 0.36):]
    r[k].append((int(n), int((np.abs(np.diff(a, axis=1)) > 22).sum())))
bad = 0
for k, v in r.items():
    low = [(n, e) for n, e in v if e < 90]
    if low: bad += 1; print(k, " ".join(f"@{n}({e})" for n, e in low))
print(sum(map(len, r.values())), "stills,", bad, "pages with an empty moment (look at them: sheets.mjs <id> p05@110)")
