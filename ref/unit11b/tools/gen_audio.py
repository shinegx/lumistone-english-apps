# -*- coding: utf-8 -*-
"""REF Unit 11B audio: Kokoro af_heart, 96kbps, active-RMS -20.5dBFS,
peak ceiling -1.5dBFS. Single words: Capitalized + period at speed 0.95.
Manifest keeps display text; SPOKEN respells numbers/proper names for TTS (ichthyosaur raw: Kokoro
pronounces it correctly, Whisper-verified; respelling was worse)."""
import json, os, shutil, subprocess, sys
import numpy as np
import soundfile as sf
from kokoro_onnx import Kokoro
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_app as B

APP = os.path.expanduser("~/workspace/lumistone-apps/ref/unit11b")
OUT = os.path.join(APP, "assets/audio"); os.makedirs(OUT, exist_ok=True)
MODELS = os.path.expanduser("~/workspace/sm2_demo/models")
kokoro = Kokoro(os.path.join(MODELS, "kokoro-v1.0.onnx"),
                os.path.join(MODELS, "voices-v1.0.bin"))
TARGET_RMS_DB = -20.5; PEAK_CEIL = 10 ** (-1.5 / 20)

SPOKEN = [("240 million", "two hundred forty million"),
          ("200 million", "two hundred million"),
          ("90 million", "ninety million"), ("65 million", "sixty-five million"),
          ("50 feet", "fifty feet"), ("“", ""), ("”", ""),
          ("Shonisaurus", "show-nih-sore-us"),
          ("Mosasaurus", "moh-zuh-sore-us"),
          ("plesiosaurs", "plee-zee-oh-sores"),
          ("plesiosaur", "plee-zee-oh-sore"),
          ("Plesiosaurs", "plee-zee-oh-sores"),
          ("mosasaurs", "moh-zuh-sores"), ("mosasaur", "moh-zuh-sore"),
          ("Mosasaurs", "moh-zuh-sores")]
def spoken(t):
    for a, b in SPOKEN: t = t.replace(a, b)
    return t

CLIPS = {}
for tag, sents in B.PARAS:
    CLIPS[f"p_{tag.lower()}"] = " ".join(t for _, t in sents)
    for sid, t in sents: CLIPS[sid] = t
for lemma in sorted({v[0] for v in B.WORDS.values()}):
    CLIPS["w_" + lemma.replace(" ", "_")] = lemma
for w, _, _ in B.CARDS:
    CLIPS.setdefault("w_" + w.replace(" ", "_"), w)
    CLIPS["x_" + w.replace(" ", "_")] = B.EXAMPLES[w]
CLIPS.update({"title": "Reading Explorer Foundations. Unit 11 B. Monsters of the Deep.",
              "fb_yes": "Yes! That's right!", "fb_try": "Try again!",
              "fb_done": "Great job! You did it!"})

def active_rms(x, sr):
    fr = sr // 50; nf = len(x) // fr
    if nf == 0: return float(np.sqrt(np.mean(x ** 2)))
    frames = x[:nf * fr].reshape(nf, fr)
    fr_rms = np.sqrt(np.mean(frames ** 2, axis=1))
    active = frames[fr_rms > 10 ** (-45 / 20)]
    if active.size == 0: return float(np.sqrt(np.mean(x ** 2)))
    return float(np.sqrt(np.mean(active ** 2)))

only = set(sys.argv[1:]) or None
cache = {}; report = {}
for cid, text in CLIPS.items():
    if only and cid not in only: continue
    if os.path.exists(os.path.join(OUT, cid + ".mp3")): continue
    speed = 0.80 if cid.startswith("p_") else (0.95 if cid.startswith("w_") else 0.85)
    key = (text, speed); mp3 = os.path.join(OUT, cid + ".mp3")
    if key in cache:
        shutil.copyfile(cache[key], mp3); report[cid] = {"text": text, "copied": True}; continue
    tts = spoken(text)
    if cid.startswith("w_"): tts = tts[:1].upper() + tts[1:] + "."
    samples, sr = kokoro.create(tts, voice="af_heart", speed=speed, lang="en-us")
    x = samples.astype(np.float64)
    gain = 10 ** (TARGET_RMS_DB / 20) / max(active_rms(x, sr), 1e-9)
    peak = np.max(np.abs(x)) * gain
    if peak > PEAK_CEIL: gain *= PEAK_CEIL / peak
    x = x * gain
    pad = np.zeros(int(sr * 0.18)); x = np.concatenate([pad, x, pad])
    wav = os.path.join(OUT, cid + ".wav"); sf.write(wav, x.astype(np.float32), sr)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", wav, "-ar", "24000",
                    "-ac", "1", "-b:a", "96k", mp3], check=True)
    os.remove(wav); cache[key] = mp3
    report[cid] = {"text": text, "tts": tts, "speed": speed, "gain_db": round(float(20*np.log10(gain)), 2)}
    print("done", cid, flush=True)
json.dump(CLIPS, open(os.path.join(OUT, "manifest.json"), "w"), indent=1, ensure_ascii=False) if not only else None
json.dump(report, open(os.path.join(APP, "tools/gen_report.json"), "w"), indent=1, ensure_ascii=False)
print("TOTAL", len(CLIPS))
