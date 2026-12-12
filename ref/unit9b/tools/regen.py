# -*- coding: utf-8 -*-
"""Re-record flagged isolated-word clips at slower speed."""
import os, subprocess
import soundfile as sf
from kokoro_onnx import Kokoro
APP = os.path.expanduser("~/workspace/lumistone-apps/ref/unit9b")
OUT = os.path.join(APP, "assets/audio")
MODELS = os.path.expanduser("~/workspace/sm2_demo/models")
kokoro = Kokoro(os.path.join(MODELS, "kokoro-v1.0.onnx"), os.path.join(MODELS, "voices-v1.0.bin"))
for cid, text in [("w_air","air"),("w_inner","inner"),("w_wood","wood")]:
    samples, sr = kokoro.create(text, voice="af_heart", speed=0.7, lang="en-us")
    wav = os.path.join(OUT, cid + ".wav"); sf.write(wav, samples, sr)
    subprocess.run(["ffmpeg","-y","-v","error","-i",wav,"-af","adelay=180|180,apad=pad_dur=0.25",
                    "-ar","24000","-ac","1","-b:a","48k",os.path.join(OUT,cid+".mp3")],check=True)
    os.remove(wav); print("regen",cid)
