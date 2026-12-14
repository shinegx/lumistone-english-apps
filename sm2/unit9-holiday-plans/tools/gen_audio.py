# -*- coding: utf-8 -*-
"""Generate all TTS clips for SM2 Unit 9 app (Kokoro af_heart @0.85, padded)."""
import json, os, subprocess, sys
import numpy as np
import soundfile as sf
from kokoro_onnx import Kokoro
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content import build_clips

APP = os.path.expanduser("~/workspace/lumistone-apps/sm2/unit9-holiday-plans")
OUT = os.path.join(APP, "assets/audio")
os.makedirs(OUT, exist_ok=True)
MODELS = os.path.expanduser("~/workspace/sm2_demo/models")
kokoro = Kokoro(os.path.join(MODELS, "kokoro-v1.0.onnx"),
                os.path.join(MODELS, "voices-v1.0.bin"))
VOICE = "af_heart"
SPEED = 0.85

CLIPS = build_clips()
only = sys.argv[1:] or None
done = 0
for cid, text in CLIPS.items():
    if only and cid not in only:
        continue
    mp3 = os.path.join(OUT, cid + ".mp3")
    if os.path.exists(mp3) and os.path.getsize(mp3) > 1000 and not only:
        continue
    samples, sr = kokoro.create(text, voice=VOICE, speed=SPEED, lang="en-us")
    # pad 0.15s silence both ends to avoid clipped heads/tails
    pad = np.zeros(int(sr * 0.15), dtype=samples.dtype)
    samples = np.concatenate([pad, samples, pad])
    wav = os.path.join(OUT, cid + ".wav")
    sf.write(wav, samples, sr)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", wav, "-ar", "24000", "-ac", "1",
                    "-b:a", "96k", mp3], check=True)
    os.remove(wav)
    done += 1
    print("done", cid, os.path.getsize(mp3), flush=True)
with open(os.path.join(OUT, "manifest.json"), "w") as f:
    json.dump(CLIPS, f, indent=1, ensure_ascii=False)
print("TOTAL clips:", len(CLIPS), "generated now:", done)
