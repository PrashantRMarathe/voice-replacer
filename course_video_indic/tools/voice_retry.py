"""Voice the MISSING clips of lessons with per-clip retries, before tools/voice_lessons.sh.

edge-tts sometimes returns no audio for a request that works a moment later (ur-PK-UzmaNeural
fails about half the time, 28 Nov 2026). lesson_lib voices a whole lesson and stops at the first
failure; this tries each clip up to 12 times with a short wait. voice_lessons.sh then finds every
clip present and only levels + caption-syncs (import_clones re-times the words from the audio).

  python tools/voice_retry.py poka_yoke_ur [more modules]
"""
import asyncio
import importlib
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "narration"))
import lesson_lib  # noqa: E402


async def voice(text, voice, mp3):
    import edge_tts
    data = bytearray()
    async for c in edge_tts.Communicate(text, voice, rate=lesson_lib.RATE).stream():
        if c["type"] == "audio":
            data += c["data"]
    if len(data) < 2000:
        raise RuntimeError("no audio")
    mp3.write_bytes(bytes(data))


def main():
    bad = 0
    for name in sys.argv[1:]:
        mod = importlib.import_module(name)
        audio = ROOT / "public/audio" / mod.ID
        audio.mkdir(parents=True, exist_ok=True)
        for key, text in lesson_lib.scenes(mod):
            mp3 = audio / f"{key}.mp3"
            if mp3.exists() and mp3.stat().st_size > 0:
                continue
            for attempt in range(1, 13):
                try:
                    asyncio.run(asyncio.wait_for(voice(lesson_lib.say(mod, text), mod.VOICE, mp3), 120))
                    break
                except Exception as e:  # noqa: BLE001 (service hiccup: try again)
                    mp3.unlink(missing_ok=True)
                    time.sleep(min(2 * attempt, 10))
            else:
                bad += 1
                print(f"FAILED {name} {key}")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
