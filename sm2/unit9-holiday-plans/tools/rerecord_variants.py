# -*- coding: utf-8 -*-
"""Generate re-record variants for clips that failed transcription check.
For each unique failing TEXT (identical text = identical recording, copied
to every clip id with that text), generate speed/punctuation variants with
the same loudness recipe as regen_all.py, into /tmp/u9variants/.
Selection happens in verify_variants.py (transcription + RMS band)."""
import json, os, subprocess, sys
import numpy as np
import soundfile as sf
from kokoro_onnx import Kokoro

APP = os.path.expanduser("~/workspace/lumistone-apps/sm2/unit9-holiday-plans")
OUT = "/tmp/u9variants"
os.makedirs(OUT, exist_ok=True)
MODELS = os.path.expanduser("~/workspace/sm2_demo/models")
kokoro = Kokoro(os.path.join(MODELS, "kokoro-v1.0.onnx"),
                os.path.join(MODELS, "voices-v1.0.bin"))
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

def render(text, speed, mp3):
    samples, sr = kokoro.create(text, voice="af_heart", speed=speed, lang="en-us")
    x = samples.astype(np.float64)
    rms = active_rms(x, sr)
    gain = 10 ** (TARGET_RMS_DB / 20) / max(rms, 1e-9)
    peak = np.max(np.abs(x)) * gain
    if peak > PEAK_CEIL:
        gain *= PEAK_CEIL / peak
    x = x * gain
    pad = np.zeros(int(sr * 0.18))
    x = np.concatenate([pad, x, pad])
    wav = mp3.replace(".mp3", ".wav")
    sf.write(wav, x.astype(np.float32), sr)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", wav, "-ar", "24000",
                    "-ac", "1", "-b:a", "96k", mp3], check=True)
    os.remove(wav)
    return round(float(20 * np.log10(active_rms(x, sr))), 2), \
        round(float(20 * np.log10(np.max(np.abs(x)))), 2)

# unique failing texts from merged verification
ver = json.load(open(os.path.join(APP, "tools/audio_verification.json")))
fails = {}
for cid, v in ver.items():
    if not v["pass"]:
        fails.setdefault(v["intended"], []).append(cid)
# also force re-record of loudness outliers even if they had passed
for _t, _ids in [("Alone.", ["sto_5_1"]),
                 ("What does everyone have?", ["stq_0"])]:
    fails.setdefault(_t, _ids)
print("unique failing texts:", len(fails))

index = []
for ti, (text, ids) in enumerate(sorted(fails.items())):
    variants = [(text, 0.70), (text, 0.92)]
    if text[-1] not in ".!?":
        variants.append((text + ".", 0.85))
        variants.append((text[0].upper() + text[1:] + "!", 0.85))
    else:
        variants.append((text, 0.76))
        variants.append((text, 1.0))
    for vi, (ttext, speed) in enumerate(variants):
        name = f"{ti:02d}_{vi}.mp3"
        rms_db, peak_db = render(ttext, speed, os.path.join(OUT, name))
        index.append({"file": name, "intended": text, "ids": ids,
                      "tts_text": ttext, "speed": speed,
                      "active_rms_db": rms_db, "peak_db": peak_db})
        print(name, repr(text), "tts", repr(ttext), speed,
              "rms", rms_db, "peak", peak_db, flush=True)
json.dump(index, open(os.path.join(OUT, "index.json"), "w"), indent=1,
          ensure_ascii=False)
print("TOTAL variants", len(index))
