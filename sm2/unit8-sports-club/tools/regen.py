# -*- coding: utf-8 -*-
"""Re-record specific clips at a slower, clearer pace."""
import json, os, subprocess, sys
import numpy as np
import soundfile as sf
from kokoro_onnx import Kokoro
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content import build_clips

APP = os.path.expanduser("~/workspace/lumistone-apps/sm2/unit8-sports-club")
OUT = os.path.join(APP, "assets/audio")
MODELS = os.path.expanduser("~/workspace/sm2_demo/models")
kokoro = Kokoro(os.path.join(MODELS, "kokoro-v1.0.onnx"),
                os.path.join(MODELS, "voices-v1.0.bin"))
CLIPS = build_clips()
SPEED = float(os.environ.get("REGEN_SPEED", "0.76"))
for cid in sys.argv[1:]:
    text = CLIPS[cid]
    samples, sr = kokoro.create(text, voice="af_heart", speed=SPEED, lang="en-us")
    pad = np.zeros(int(sr * 0.2), dtype=samples.dtype)
    samples = np.concatenate([pad, samples, pad])
    wav = os.path.join(OUT, cid + ".wav")
    sf.write(wav, samples, sr)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", wav, "-ar", "24000", "-ac", "1",
                    "-b:a", "48k", os.path.join(OUT, cid + ".mp3")], check=True)
    os.remove(wav)
    print("regen", cid, repr(text), flush=True)
with open(os.path.join(OUT, "manifest.json"), "w") as f:
    json.dump(CLIPS, f, indent=1, ensure_ascii=False)
print("manifest updated:", len(CLIPS))
