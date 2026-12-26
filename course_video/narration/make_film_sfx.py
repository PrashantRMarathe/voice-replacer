"""All the sounds a film lesson uses besides make_music.py and make_demo_sfx.py (made with numpy, royalty-free) -> public/audio/sfx/

  chapter.mp3 a chapter card: soft swell + rising three-note chime (2.4 s)    theme.mp3  opening / ending signature (6.5 s)
  metal.mp3   something small and metallic lands (1.4 s)                      roll.mp3   a heavy machine passing: low rumble that swells (7 s)
  hush.mp3    a soft, low chord for the quiet moments (8 s)

Quiet by design. In a scene keep long sounds at volume 0.09-0.13, about 10 dB under the voice."""
import subprocess, wave
from pathlib import Path
import numpy as np
SR = 44100; OUT = Path(__file__).resolve().parent.parent / "public" / "audio" / "sfx"; OUT.mkdir(parents=True, exist_ok=True)
rng = np.random.default_rng(4590); t_ = lambda d: np.arange(int(SR * d)) / SR

def save(name, x, peak):
    wav = OUT / f"{name}.wav"; x = x / np.max(np.abs(x)) * peak
    with wave.open(str(wav), "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype(np.int16).tobytes())
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(wav), "-b:a", "160k", str(OUT / f"{name}.mp3")], check=True); wav.unlink()

def bell(f, d, decay): t = t_(d); return (np.sin(2 * np.pi * f * t) + .35 * np.sin(4 * np.pi * f * t) + .12 * np.sin(2 * np.pi * f * 3.01 * t)) * np.exp(-t / decay) * np.minimum(1, t / .006)
def pad(fs, d, attack, release): t = t_(d); return sum(np.sin(2 * np.pi * f * t) + .2 * np.sin(4 * np.pi * f * t) for f in fs) * np.clip(np.minimum(1, t / attack) * np.minimum(1, (d - t) / release), 0, 1)
def place(buf, x, at): i = int(SR * at); buf[i:i + len(x)] += x[: max(0, len(buf) - i)]

x = np.zeros(int(SR * 2.4)); place(x, .5 * pad((261.63, 392.0), 2.3, .6, 1.2), 0)
for k, f in enumerate((523.25, 659.25, 783.99)): place(x, bell(f, 1.6, .45), .25 + k * .16)
save("chapter", x, .42)
x = np.zeros(int(SR * 6.5))
for k, c in enumerate([(261.63, 329.63, 392.0), (220.0, 261.63, 329.63), (174.61, 220.0, 261.63), (196.0, 246.94, 293.66)]): place(x, .45 * pad(c, 2.0, .25, .8), k * 1.5)
for k, f in enumerate((783.99, 659.25, 698.46, 783.99, 1046.5)): place(x, .6 * bell(f, 1.4, .4), .1 + k * 1.2)
save("theme", x, .45)
# metal: uneven partials of a thin bar, with a tiny second bounce
t = t_(1.4); ring = sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t / d) for f, a, d in ((1180, 1, .30), (2760, .6, .18), (4310, .35, .10), (6120, .2, .06))) * np.minimum(1, t / .002)
i = int(.17 * SR); hit = ring.copy(); hit[i:] += .45 * ring[:-i]; save("metal", hit, .4)
# roll: low filtered noise, swelling
t = t_(7.0); s = np.fft.rfft(rng.standard_normal(len(t))); fr = np.fft.rfftfreq(len(t), 1 / SR); s *= (fr > 40) * np.exp(-fr / 150) * (fr < 900)
save("roll", np.fft.irfft(s, len(t)) * np.clip(t / 4.5, 0, 1) ** 1.6 * np.clip((7 - t) / 1.6, 0, 1), .5)
t = t_(8.0); save("hush", sum(np.sin(2 * np.pi * f * t) + .15 * np.sin(4 * np.pi * f * t) for f in (110, 164.81, 220, 261.63)) * np.clip(t / 2, 0, 1) * np.clip((8 - t) / 3, 0, 1), .35)
print("chapter, theme, metal, roll, hush ->", OUT)
