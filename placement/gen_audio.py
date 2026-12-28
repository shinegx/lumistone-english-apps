# -*- coding: utf-8 -*-
import os, subprocess, json, sys
import soundfile as sf
from kokoro_onnx import Kokoro
G=sys.argv[1]
BASE=os.path.expanduser(f"~/workspace/lumistone-apps/placement/grade{G}")
OUT=os.path.join(BASE,"assets/audio"); os.makedirs(OUT,exist_ok=True)
CLIPS=json.load(open(os.path.join(BASE,"clips.json")))
k=Kokoro(os.path.expanduser("~/workspace/sm2_demo/models/kokoro-v1.0.onnx"),
         os.path.expanduser("~/workspace/sm2_demo/models/voices-v1.0.bin"))
for cid,(text,speed) in CLIPS.items():
    samples,sr=k.create(text,voice="af_heart",speed=speed,lang="en-us")
    wav=os.path.join(OUT,cid+".wav"); sf.write(wav,samples,sr)
    mp3=os.path.join(OUT,cid+".mp3")
    subprocess.run(["ffmpeg","-y","-v","error","-i",wav,"-ar","24000","-ac","1","-b:a","128k",mp3],check=True)
    os.remove(wav); print(cid,os.path.getsize(mp3))
json.dump({k:v[0] for k,v in CLIPS.items()},open(os.path.join(OUT,"manifest.json"),"w"),indent=1)
print("TOTAL",len(CLIPS))
