# -*- coding: utf-8 -*-
"""Record every clip for SM3 Unit 6 (Unit 7 final recipe).
Kokoro af_heart; slower pace for flagged/predicted-hard isolated words;
loudness-normalized active RMS to -20.5 dBFS with -1.5 dBFS peak ceiling;
encoded 96 kbps MP3 (was 48 kbps — sibilant words sounded gritty).
Identical (text, speed) pairs generated once and copied for consistency."""
import json, os, re, shutil, subprocess, sys
import numpy as np
import soundfile as sf
from kokoro_onnx import Kokoro
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content import build_clips

APP = os.path.expanduser("~/workspace/lumistone-apps/sm3/unit6-gadgets")
OUT = os.path.join(APP, "assets/audio")
MODELS = os.path.expanduser("~/workspace/sm2_demo/models")
kokoro = Kokoro(os.path.join(MODELS, "kokoro-v1.0.onnx"),
                os.path.join(MODELS, "voices-v1.0.bin"))
CLIPS = build_clips()

# Single-word clips are spoken Capitalized with a full stop (e.g. 'Anchor.')
# at the commissioned 0.95 speed; sentences also 0.95.
SLOW_TEXTS = set()  # 0.95 standard for every clip (commissioned)
# TTS-input respelling only; displayed/manifest text unchanged.
TTS_OVERRIDES = {"zq_9": "Which word has the letters A I?",
                 # regen_failed.py verified variants (displayed text unchanged)
                 "t_cd": "C D.", "t_it": "It is a gadget.",
                 "t_all": "All of them.", "t_cheapest": "the cheapest.",
                 "zo_7_1": "the cheapest.", "zo_8_0": "the cheapest.",
                 "t_smallest": "the smallest.", "zo_3_1": "the smallest.",
                 "zo_5_0": "the smallest.", "t_than": "More than.",
                 "zo_4_2": "expensive-er.", "zo_7_2": "It is cheap.",
                 "zo_8_2": "It is cheap."}  # stq_0 installed at speed 0.85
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

only = set(sys.argv[1:]) or None
cache = {}  # (text, speed) -> mp3 path of first generated
report = {}
for cid, text in CLIPS.items():
    if only and cid not in only:
        continue
    tts_text = TTS_OVERRIDES.get(cid, text)
    if " " not in tts_text.strip() and not re.search(r"[.!?]$", tts_text.strip()):
        tts_text = tts_text.strip().capitalize() + "."
    speed = 0.95
    key = (tts_text, speed)
    mp3 = os.path.join(OUT, cid + ".mp3")
    if os.path.exists(mp3) and os.path.getsize(mp3) > 1000:
        cache.setdefault(key, mp3)
        report[cid] = {"text": text, "tts_text": tts_text, "speed": speed, "resumed": True}
        print("skip", cid, flush=True)
        continue
    if key in cache:
        shutil.copyfile(cache[key], mp3)
        report[cid] = {"text": text, "tts_text": tts_text, "speed": speed, "copied_from": cache[key].split("/")[-1]}
        print("copy", cid, flush=True)
        continue
    samples, sr = kokoro.create(tts_text, voice="af_heart", speed=speed, lang="en-us")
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
    report[cid] = {"text": text, "tts_text": tts_text, "speed": speed,
                   "gain_db": round(float(20 * np.log10(gain)), 2)}
    print("done", cid, "speed", speed, "gain %.2fdB" % (20 * np.log10(gain)), flush=True)

with open(os.path.join(OUT, "manifest.json"), "w") as f:
    json.dump(CLIPS, f, indent=1, ensure_ascii=False)
with open(os.environ.get("GEN_REPORT") or os.path.join(APP, "tools/regen_all_report.json"), "w") as f:
    json.dump(report, f, indent=1, ensure_ascii=False)
print("TOTAL", len(CLIPS), "unique generated", len(cache))
