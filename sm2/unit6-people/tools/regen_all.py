# -*- coding: utf-8 -*-
"""Full re-record of every clip (2026-12-12 noise complaint rework).
Kokoro af_heart; slower pace for previously-flagged isolated words;
loudness-normalized active RMS to -20.5 dBFS with -1.5 dBFS peak ceiling;
encoded 96 kbps MP3 (was 48 kbps — sibilant words sounded gritty).
Identical (text, speed) pairs generated once and copied for consistency."""
import json, os, shutil, subprocess, sys
import numpy as np
import soundfile as sf
from kokoro_onnx import Kokoro
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content import build_clips

APP = os.path.expanduser("~/workspace/lumistone-apps/sm2/unit6-people")
OUT = os.path.join(APP, "assets/audio")
MODELS = os.path.expanduser("~/workspace/sm2_demo/models")
kokoro = Kokoro(os.path.join(MODELS, "kokoro-v1.0.onnx"),
                os.path.join(MODELS, "voices-v1.0.bin"))
CLIPS = build_clips()

# isolated words previously adjudicated/flagged: slower, clearer pace
SLOW = {"w_cheeks", "w_chin", "w_face", "w_mouth", "w_play", "w_sad", "w_snail",
        "t_am", "t_are", "t_he", "t_i", "t_our", "t_sad", "t_she", "t_their",
        "zo_0_1", "zo_0_2", "zo_1_2", "zo_2_0", "zo_2_2", "zo_3_1", "zo_3_2",
        "zo_4_0", "zo_4_2", "zo_5_1", "zo_7_0", "zo_7_1", "sto_3_2"}
TARGET_RMS_DB = -20.5
PEAK_CEIL = 10 ** (-1.5 / 20)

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

cache = {}  # (text, speed) -> mp3 path of first generated
report = {}
for cid, text in CLIPS.items():
    speed = 0.76 if cid in SLOW else 0.85
    key = (text, speed)
    mp3 = os.path.join(OUT, cid + ".mp3")
    if key in cache:
        shutil.copyfile(cache[key], mp3)
        report[cid] = {"text": text, "speed": speed, "copied_from": cache[key].split("/")[-1]}
        print("copy", cid, flush=True)
        continue
    samples, sr = kokoro.create(text, voice="af_heart", speed=speed, lang="en-us")
    x = samples.astype(np.float64)
    # loudness normalize on active RMS, peak ceiling
    rms = active_rms(x, sr)
    gain = 10 ** (TARGET_RMS_DB / 20) / max(rms, 1e-9)
    peak = np.max(np.abs(x)) * gain
    if peak > PEAK_CEIL:
        gain *= PEAK_CEIL / peak
    x = x * gain
    pad = np.zeros(int(sr * 0.18))
    x = np.concatenate([pad, x, pad])
    wav = os.path.join(OUT, cid + ".wav")
    sf.write(wav, x.astype(np.float32), sr)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", wav, "-ar", "24000",
                    "-ac", "1", "-b:a", "96k", mp3], check=True)
    os.remove(wav)
    cache[key] = mp3
    report[cid] = {"text": text, "speed": speed,
                   "gain_db": round(float(20 * np.log10(gain)), 2)}
    print("done", cid, "speed", speed, "gain %.2fdB" % (20 * np.log10(gain)), flush=True)

with open(os.path.join(OUT, "manifest.json"), "w") as f:
    json.dump(CLIPS, f, indent=1, ensure_ascii=False)
with open(os.path.join(APP, "tools/regen_all_report.json"), "w") as f:
    json.dump(report, f, indent=1, ensure_ascii=False)
print("TOTAL", len(CLIPS), "unique generated", len(cache))
