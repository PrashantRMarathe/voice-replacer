"""Copy finished world-language dub tracks to Drive FFIQ_indic/final/dub/ (no packing).

  python tools/publish_dub.py zh pk [a3 ...]      some lessons
  python tools/publish_dub.py zh all

Only the 9 world languages (27 Nov 2026) can be published here, so the first 11 tracks
(hi te ta mr kn bn ml es fr de ar) on Drive are never touched. A lesson is copied only after
tools/dub_checks.py passes for it.
"""
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import fit_dub  # noqa: E402

WORLD = {"zh", "pt", "id", "ur", "ru", "ja", "vi", "sw", "arz"}


def main():
    lang, *ids = sys.argv[1:]
    if lang not in WORLD:
        sys.exit(f"{lang} is not a world language: refusing to touch its Drive files")
    ids = list(fit_dub.COMP) if ids == ["all"] else ids
    fit_dub.DRIVE.mkdir(parents=True, exist_ok=True)
    for lid in ids:
        comp = fit_dub.COMP[lid]
        r = subprocess.run([sys.executable, str(ROOT / "tools/dub_checks.py"), lid, lang], capture_output=True, text=True,
                           encoding="utf-8")
        if r.returncode:
            print(f"NOT copied {comp}_{lang}: checks fail\n{r.stdout}")
            continue
        for ext in (".m4a", ".srt"):
            shutil.copy2(ROOT / f"out/dub/{comp}_{lang}{ext}", fit_dub.DRIVE / f"{comp}_{lang}{ext}")
        print(f"Drive: {comp}_{lang}.m4a + .srt")


if __name__ == "__main__":
    main()
