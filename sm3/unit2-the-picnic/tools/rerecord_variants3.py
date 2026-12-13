# -*- coding: utf-8 -*-
"""Round-3 variants: direct phoneme input (is_phonemes=True) with primary
stress for texts still without a strict pass after rounds 1-2.
Phonemizer check: makes=mˈeɪks, an=æn, some=sˌʌm, shall=ʃˈæl, soup=sˈuːp,
we=wiː, rolls=roles=ɹˈoʊlz (true homophone).
Output /tmp/sm3u2variants3/; verify with VAR_DIR=/tmp/sm3u2variants3."""
import json, os, subprocess
import numpy as np
import soundfile as sf
from kokoro_onnx import Kokoro

APP = os.path.expanduser("~/workspace/lumistone-apps/sm3/unit2-the-picnic")
OUT = "/tmp/sm3u2variants3"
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

def render(phonemes, speed, mp3):
    samples, sr = kokoro.create(phonemes, voice="af_heart", speed=speed,
                                lang="en-us", is_phonemes=True)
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
ROUND3 = {
    "an": [("ˈæn", 0.85), ("ˈæn.", 0.85), ("ˈæn", 1.0)],
    "makes": [("mˈeɪks.", 0.85), ("mˈeɪks", 1.0), ("mˌeɪks.", 0.85)],
    "some": [("sˈʌm", 0.85), ("sˈʌm.", 0.85), ("sˈʌm", 1.0)],
    "Shall": [("ʃˈæl.", 0.85), ("ʃˈæl", 1.0)],
    "soup": [("sˈuːp.", 0.85), ("sˈuːp", 1.0)],
    "we": [("wˈiː", 0.85), ("wˈiː.", 0.85), ("wˈiː", 1.0)],
}
index = []
for ti, (text, variants) in enumerate(sorted(ROUND3.items())):
    ids = [c for c, t in manifest.items() if t == text]
    for vi, (ph, speed) in enumerate(variants):
        name = f"{ti:02d}_{vi}.mp3"
        rms_db, peak_db = render(ph, speed, os.path.join(OUT, name))
        index.append({"file": name, "intended": text, "ids": ids,
                      "tts_text": "phonemes:" + ph, "speed": speed,
                      "active_rms_db": rms_db, "peak_db": peak_db})
        print(name, repr(text), ph, speed, "rms", rms_db, flush=True)
json.dump(index, open(os.path.join(OUT, "index.json"), "w"), indent=1,
          ensure_ascii=False)
print("TOTAL variants", len(index))
