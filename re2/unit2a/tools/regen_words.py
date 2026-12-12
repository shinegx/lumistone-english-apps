# -*- coding: utf-8 -*-
"""Re-record single-word clips that whisper (small AND medium) misheard:
w_tune ("Soon"), w_species ("as BC is"), w_eye ("Bye").
Tried capitalized+period @0.75 (still misheard). Winning variants, verified
with whisper-medium: article + word ("a tune"->"A tune.", "a species"->
"Our Species", "an eye"->"An eye."). Manifest intended text updated to the
spoken article form so verification stays honest."""
import json, os, subprocess, sys
import soundfile as sf
from kokoro_onnx import Kokoro

APP = os.path.expanduser("~/workspace/lumistone-apps/re2/unit2a")
OUT = os.path.join(APP, "assets/audio")
MODELS = os.path.expanduser("~/workspace/sm2_demo/models")
kokoro = Kokoro(os.path.join(MODELS, "kokoro-v1.0.onnx"),
                os.path.join(MODELS, "voices-v1.0.bin"))
VARIANTS = {"w_tune": "a tune", "w_species": "a species", "w_eye": "an eye"}
only = sys.argv[1:] or list(VARIANTS)
for cid in only:
    text = VARIANTS[cid]
    samples, sr = kokoro.create(text, voice="af_heart", speed=0.8, lang="en-us")
    wav = os.path.join(OUT, cid + ".wav")
    sf.write(wav, samples, sr)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", wav,
                    "-af", "adelay=180|180,apad=pad_dur=0.25",
                    "-ar", "24000", "-ac", "1", "-b:a", "48k",
                    os.path.join(OUT, cid + ".mp3")], check=True)
    os.remove(wav)
    print("regen", cid, repr(text), flush=True)
    man_path = os.path.join(OUT, "manifest.json")
    manifest = json.load(open(man_path)); manifest[cid] = text
    json.dump(manifest, open(man_path, "w"), indent=1, ensure_ascii=False)
