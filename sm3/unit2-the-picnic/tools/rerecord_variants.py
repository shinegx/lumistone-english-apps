# -*- coding: utf-8 -*-
"""Generate re-record variants for clips that failed transcription check.
For each unique failing TEXT (identical text = identical recording, copied
to every clip id with that text), generate speed/punctuation variants with
the same loudness recipe as regen_all.py, into /tmp/sm3u2variants/.
Selection happens in verify_variants.py (transcription + RMS band)."""
import json, os, subprocess, sys
import numpy as np
import soundfile as sf
from kokoro_onnx import Kokoro

APP = os.path.expanduser("~/workspace/lumistone-apps/sm3/unit2-the-picnic")
OUT = "/tmp/sm3u2variants"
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
    if cid.startswith("_"):
        continue
    if not v["pass"]:
        fails.setdefault(v["intended"], []).append(cid)
# also force re-record of loudness-outlier sentences (peak-capped, active
# RMS < -21.1 dBFS in noise_metrics.json) even though they passed
# transcription; pick a variant whose RMS lands in band and still passes.
LOUDNESS_OUTLIERS = ["The golden apple tree is on top of the mountain.",
                     "There is some apple juice.",
                     "Story Time. The golden apple.",
                     "There is some cheese and there are some rolls.",
                     "Are there blank oranges?"]
manifest = json.load(open(os.path.join(APP, "assets/audio/manifest.json")))
for text in LOUDNESS_OUTLIERS:
    if text not in fails:
        fails[text] = [c for c, t in manifest.items() if t == text]
# targeted TTS respellings (displayed text unchanged) for hard texts
RESPELL = {
    "a": [("A.", 0.85), ("a!", 0.76)],
    "an": [("An.", 0.85), ("an!", 0.76)],
    "any": [("Any.", 0.85), ("Any!", 0.76)],
    "some": [("Some.", 0.85), ("sum.", 0.85)],
    "are": [("Are.", 0.85), ("ar.", 0.85)],
    "we": [("We.", 0.85), ("wee.", 0.85)],
    "Shall": [("Shall.", 0.85), ("shall!", 0.76)],
    "cheese": [("Cheese.", 0.85), ("cheese!", 0.76)],
    "soup": [("Soup.", 0.85), ("soup!", 0.76)],
    "salad": [("Salad.", 0.85)],
    "lemonade": [("Lemonade.", 0.85)],
    "egg": [("Egg.", 0.85)],
    "eat": [("Eat.", 0.85), ("eet.", 0.85)],
    "fish": [("Fish.", 0.85), ("fish!", 0.76)],
    "six": [("Six.", 0.85), ("sicks.", 0.85)],
    "five": [("Five.", 0.85)],
    "carry": [("Carry.", 0.85)],
    "makes": [("Makes.", 0.85)],
    "Ill.": [("Ill!", 0.85), ("ill.", 0.76)],
    "Horax and Zelda.": [("Horax, and Zelda.", 0.85)],
    "Some cheese.": [("Some cheese!", 0.85)],
    "Some soup.": [("Some soup!", 0.85)],
    "There are some rolls.": [("There are some rolls!", 0.85)],
    "There are six rolls.": [("There are six rolls!", 0.85)],
    "There aren't blank rolls.": [("There aren't blank rolls!", 0.85)],
}
print("unique failing/outlier texts:", len(fails))

index = []
for ti, (text, ids) in enumerate(sorted(fails.items())):
    variants = [(text, 0.70), (text, 0.92)]
    if text[-1] not in ".!?":
        variants.append((text + ".", 0.85))
        variants.append((text[0].upper() + text[1:] + "!", 0.85))
    else:
        variants.append((text, 0.76))
        variants.append((text, 1.0))
    variants += RESPELL.get(text, [])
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
