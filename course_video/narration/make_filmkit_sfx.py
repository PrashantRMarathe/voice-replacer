"""Soft sounds for the film kit (src/lessons/filmkit): belt, screwdriver, gate, latch, paper, coins ... -> public/audio/sfx/pk_*.mp3
Made with numpy, so nobody else has rights to them.   python narration/make_filmkit_sfx.py"""
import subprocess
import wave
from pathlib import Path

import numpy as np

SR = 44100
OUT = Path(__file__).resolve().parent.parent / "public" / "audio" / "sfx"
rng = np.random.default_rng(1961)
LEVEL = 0.5   # the cloned voice is recorded softly (about -30 LUFS): at full level these sounds would cover it
T = lambda d: np.arange(int(SR * d)) / SR


def band(d, lo, hi):
    n = int(SR * d); s = np.fft.rfft(rng.standard_normal(n)); f = np.fft.rfftfreq(n, 1 / SR)
    s *= 1 / (1 + (lo / np.maximum(f, 1)) ** 4) / (1 + (f / hi) ** 4)
    x = np.fft.irfft(s, n); return x / np.abs(x).max()


def save(name, x, peak):
    k = int(0.004 * SR); x = x.copy(); x[:k] *= np.linspace(0, 1, k); x[-k * 8:] *= np.linspace(1, 0, k * 8)
    x = x / np.abs(x).max() * peak * LEVEL; w = OUT / f"pk_{name}.wav"
    with wave.open(str(w), "wb") as h:
        h.setnchannels(1); h.setsampwidth(2); h.setframerate(SR); h.writeframes((x * 32767).astype(np.int16).tobytes())
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(w), "-b:a", "160k", str(w.with_suffix(".mp3"))], check=True); w.unlink()


t = T(5.0); save("belt", (band(5, 60, 260) + 0.12 * band(5, 900, 2200) * (0.5 + 0.5 * np.sin(2 * np.pi * 5 * t))) * np.clip(t / 0.8, 0, 1) * np.clip((5 - t) / 1.4, 0, 1), 0.5)
t = T(0.45); ph = 2 * np.pi * np.cumsum(170 + 210 * np.clip(t / 0.1, 0, 1) - 130 * np.clip((t - 0.28) / 0.1, 0, 1)) / SR
save("whirr", (np.sin(ph) + 0.4 * np.sin(2 * ph) + 0.25 * np.sin(5 * ph) + 0.22 * band(0.45, 800, 3000)) * np.clip(t / 0.03, 0, 1) * np.clip((0.4 - t) / 0.08, 0, 1), 0.5)
t = T(2.0); save("low", (np.sin(2 * np.pi * 73.4 * t) + 0.7 * np.sin(2 * np.pi * 110 * t) + 0.35 * np.sin(2 * np.pi * 116.5 * t)) * np.clip(t / 0.05, 0, 1) * np.exp(-t / 0.7), 0.6)
t = T(0.6); save("clunk", np.sin(2 * np.pi * (120 * t + 9 * (1 - np.exp(-t / 0.02)))) * np.exp(-t / 0.09) + 0.5 * band(0.6, 300, 1800) * np.exp(-t / 0.025), 0.75)
t = T(0.8); g = 0.5 * band(0.8, 200, 1500) * np.exp(-((t - 0.1) / 0.09) ** 2); h = t - 0.2
save("gate", g + (h > 0) * (np.sin(2 * np.pi * 98 * h) * np.exp(-np.maximum(h, 0) / 0.12) + 0.3 * np.sin(2 * np.pi * 640 * h) * np.exp(-np.maximum(h, 0) / 0.06)), 0.65)
t = T(0.5); save("paper", band(0.5, 1200, 5200) * (np.exp(-((t - 0.08) / 0.05) ** 2) + 0.6 * np.exp(-((t - 0.24) / 0.09) ** 2)), 0.4)
t = T(0.75); z = band(0.75, 900, 6000) * (rng.random(len(t) // 400 + 1).repeat(400)[: len(t)] > 0.45)
save("zap", (0.7 * z + 0.5 * np.sign(np.sin(2 * np.pi * 100 * t)) * band(0.75, 200, 2500)) * np.exp(-t / 0.2), 0.5)
t = T(1.3); save("latch", sum(a * (t > d) * np.sin(2 * np.pi * f * np.maximum(t - d, 0)) * np.exp(-np.maximum(t - d, 0) / 0.32) for f, d, a in ((523.25, 0.03, 0.8), (783.99, 0.13, 0.8), (1046.5, 0.23, 0.5))) + 0.5 * band(1.3, 300, 1500) * np.exp(-t / 0.018), 0.5)
t = T(0.3); save("blip", (np.sin(2 * np.pi * 880 * t) + 0.3 * np.sin(2 * np.pi * 1760 * t)) * np.exp(-t / 0.07), 0.45)
t = T(2.4); x = np.zeros(len(t))
for i in range(18):
    d = 0.09 * i + 0.03; u = np.maximum(t - d, 0); x += (t > d) * np.sin(2 * np.pi * [1046.5, 1174.7, 1318.5, 1568, 1760][(i * 3) % 5] * u) * np.exp(-u / 0.22)
save("shimmer", x, 0.4)
t = T(1.05); y = band(1.05, 300, 3500) * (0.5 + 0.5 * np.sin(2 * np.pi * np.cumsum(14 + 26 * t) / SR)) + 0.35 * np.sin(2 * np.pi * np.cumsum(300 + 900 * t) / SR); save("rewind", y * np.sin(np.pi * t / 1.05) ** 1.2, 0.45)
t = T(0.85); x = np.zeros(len(t))
for i in range(6):
    d = 0.1 * i + 0.01; u = np.maximum(t - d, 0); x += (t > d) * (np.sin(2 * np.pi * (2100 + 90 * i) * u) + 0.5 * np.sin(2 * np.pi * (3350 + 70 * i) * u)) * np.exp(-u / 0.05)
save("coins", x, 0.4)
print("12 sounds written")
