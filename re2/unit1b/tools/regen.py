# -*- coding: utf-8 -*-
"""Regenerate weak single-word clips at slower speed with sentence-final period."""
import json, os, subprocess
import soundfile as sf
from kokoro_onnx import Kokoro

APP = os.path.expanduser("~/workspace/lumistone-apps/re2/unit1b")
OUT = os.path.join(APP, "assets/audio")
MODELS = os.path.expanduser("~/workspace/sm2_demo/models")
kokoro = Kokoro(os.path.join(MODELS, "kokoro-v1.0.onnx"),
                os.path.join(MODELS, "voices-v1.0.bin"))

REGEN = {"w_crop": "crop.", "w_species": "species.", "w_affect": "affect.",
         "w_feed": "feed.", "w_quality": "quality."}
for cid, text in REGEN.items():
    samples, sr = kokoro.create(text, voice="af_heart", speed=0.75, lang="en-us")
    wav = os.path.join(OUT, cid + ".wav")
    sf.write(wav, samples, sr)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", wav,
                    "-af", "adelay=180|180,apad=pad_dur=0.25",
                    "-ar", "24000", "-ac", "1", "-b:a", "48k",
                    os.path.join(OUT, cid + ".mp3")], check=True)
    os.remove(wav)
    print("regen", cid, flush=True)
print("done")
