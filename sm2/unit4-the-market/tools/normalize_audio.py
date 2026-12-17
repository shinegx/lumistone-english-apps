# -*- coding: utf-8 -*-
"""Loudness-normalize every Unit 4 clip: active RMS to -20.5 dBFS,
-1.5 dBFS peak ceiling (same recipe as Unit 9 regen_all), re-encode 96kbps."""
import json, os, subprocess
import numpy as np

APP = os.path.expanduser("~/workspace/lumistone-apps/sm2/unit4-the-market")
AUDIO = os.path.join(APP, "assets/audio")
CLIPS = json.load(open(os.path.join(AUDIO, "manifest.json")))
TARGET = -20.5
CEIL = 10 ** (-1.5 / 20)
SR = 24000

def active_rms(x, sr):
    fr = sr // 50
    nf = len(x) // fr
    if nf == 0:
        return float(np.sqrt(np.mean(x ** 2)))
    frames = x[:nf * fr].reshape(nf, fr)
    fr_rms = np.sqrt(np.mean(frames ** 2, axis=1))
    active = frames[fr_rms > 10 ** (-45 / 20)]
    if active.size == 0:
        return float(np.sqrt(np.mean(x ** 2)))
    return float(np.sqrt(np.mean(active ** 2)))

report = {}
for cid in CLIPS:
    mp3 = os.path.join(AUDIO, cid + ".mp3")
    out = subprocess.run(["ffmpeg", "-v", "error", "-i", mp3, "-ar", str(SR),
                          "-ac", "1", "-f", "f32le", "-"],
                         capture_output=True, check=True)
    x = np.frombuffer(out.stdout, dtype=np.float32).astype(np.float64)
    rms = active_rms(x, SR)
    gain = 10 ** (TARGET / 20) / max(rms, 1e-9)
    peak = np.max(np.abs(x)) * gain
    capped = False
    if peak > CEIL:
        gain *= CEIL / peak
        capped = True
    x = (x * gain).astype(np.float32)
    tmp = mp3 + ".tmp.mp3"
    p = subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(SR),
                        "-ac", "1", "-i", "-", "-b:a", "96k", tmp],
                       input=x.tobytes(), check=True)
    os.replace(tmp, mp3)
    report[cid] = {"gain_db": round(float(20 * np.log10(gain)), 2), "peak_capped": capped}
json.dump(report, open(os.path.join(APP, "tools/normalize_report.json"), "w"), indent=1)
gains = [v["gain_db"] for v in report.values()]
print("normalized", len(report), "gain range", min(gains), max(gains),
      "peak-capped", sum(v["peak_capped"] for v in report.values()))
