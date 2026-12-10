# -*- coding: utf-8 -*-
"""Regenerate specific clips with alternate voice/speed, then re-verify them.
Usage: regen.py <voice> <speed> <clip_id> [clip_id...]"""
import json, os, subprocess, sys
import soundfile as sf
from kokoro_onnx import Kokoro

APP = os.path.expanduser("~/workspace/lumistone-apps/unit6-whose")
OUT = os.path.join(APP, "assets/audio")
CLIPS = json.load(open(os.path.join(OUT, "manifest.json")))
MODELS = os.path.expanduser("~/workspace/sm2_demo/models")
kokoro = Kokoro(os.path.join(MODELS, "kokoro-v1.0.onnx"),
                os.path.join(MODELS, "voices-v1.0.bin"))
voice, speed = sys.argv[1], float(sys.argv[2])
for cid in sys.argv[3:]:
    text = CLIPS[cid]
    samples, sr = kokoro.create(text, voice=voice, speed=speed, lang="en-us")
    wav = os.path.join(OUT, cid + ".wav")
    sf.write(wav, samples, sr)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", wav, "-ar", "24000", "-ac", "1",
                    "-b:a", "48k", os.path.join(OUT, cid + ".mp3")], check=True)
    os.remove(wav)
    print("regen", cid, voice, speed, flush=True)
