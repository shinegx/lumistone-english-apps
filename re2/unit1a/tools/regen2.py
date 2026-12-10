import json, os, subprocess
import soundfile as sf
from kokoro_onnx import Kokoro
APP = os.path.expanduser("~/workspace/lumistone-apps/re2/unit1a")
OUT = os.path.join(APP, "assets/audio")
M = os.path.expanduser("~/workspace/sm2_demo/models")
k = Kokoro(os.path.join(M, "kokoro-v1.0.onnx"), os.path.join(M, "voices-v1.0.bin"))
# sentence-form text for clearer articulation of weak first syllables
VAR = {"w_affect": "Affect.", "w_encourage": "Encourage.", "w_blood": "Blood.",
       "w_brain": "Brain.", "w_appear": "Appear.", "w_fat": "Fat."}
for cid, text in VAR.items():
    samples, sr = k.create(text, voice="af_heart", speed=0.9, lang="en-us")
    wav = os.path.join(OUT, cid + ".wav"); sf.write(wav, samples, sr)
    subprocess.run(["ffmpeg","-y","-v","error","-i",wav,"-af","adelay=200|200,apad=pad_dur=0.3","-ar","24000","-ac","1","-b:a","48k",os.path.join(OUT,cid+".mp3")], check=True)
    os.remove(wav); print("regen2", cid, flush=True)
