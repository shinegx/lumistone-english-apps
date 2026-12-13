# -*- coding: utf-8 -*-
"""Round-2 re-record variants for texts with no strict transcription pass
in round 1 (tools/rerecord_variants.py). Wider speeds + respellings.
Output /tmp/sm3u2variants2/ with index.json; verify via verify_variants.py
with VAR_DIR=/tmp/sm3u2variants2."""
import json, os, subprocess
import numpy as np
import soundfile as sf
from kokoro_onnx import Kokoro

APP = os.path.expanduser("~/workspace/lumistone-apps/sm3/unit2-the-picnic")
OUT = "/tmp/sm3u2variants2"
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

manifest = json.load(open(os.path.join(APP, "assets/audio/manifest.json")))
# intended text -> [(tts_text, speed), ...]
ROUND2 = {
    "an": [("ann.", 0.85), ("Anne.", 0.85), ("an,", 0.85),
           ("an", 0.6), ("an", 1.0), ("an", 1.1)],
    "cheese": [("cheez.", 0.85), ("cheese,", 0.85),
               ("cheese", 0.6), ("cheese", 1.0), ("cheese", 1.1)],
    "fish": [("ffish.", 0.85), ("fish,", 0.85),
             ("fish", 0.6), ("fish", 1.0), ("fish", 1.1)],
    "makes": [("mayks.", 0.85), ("makes,", 0.85),
              ("makes", 0.6), ("makes", 1.0), ("makes", 1.1)],
    "some": [("some,", 0.85), ("summ.", 0.85),
             ("some", 0.6), ("some", 1.0), ("some", 1.1)],
    "Shall": [("shal.", 0.85), ("Shall,", 0.85),
              ("Shall", 0.6), ("Shall", 1.0), ("Shall", 1.1)],
    "are": [("arr.", 0.85), ("are,", 0.85),
            ("are", 0.6), ("are", 1.0), ("are", 1.1)],
    "we": [("we,", 0.85), ("we", 0.6), ("we", 1.0), ("we", 1.1)],
    "eat": [("eat,", 0.85), ("eat", 0.6), ("eat", 1.0), ("eat", 1.1)],
    "soup": [("soup,", 0.85), ("soup", 0.6), ("soup", 1.0), ("soup", 1.1)],
    "lemonade": [("lemonade,", 0.85), ("lemonade", 0.6),
                 ("lemonade", 1.0), ("lemonade", 1.1)],
    "There are some rolls.": [("There are some rollz.", 0.85),
                              ("There are some rolls.", 1.1)],
    "There are six rolls.": [("There are six rollz.", 0.85),
                             ("There are six rolls.", 1.1)],
    "There aren't blank rolls.": [("There aren't blank rollz.", 0.85),
                                  ("There aren't blank rolls.", 1.1)],
}

index = []
for ti, (text, variants) in enumerate(sorted(ROUND2.items())):
    ids = [c for c, t in manifest.items() if t == text]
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
