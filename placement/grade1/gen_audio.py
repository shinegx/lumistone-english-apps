# -*- coding: utf-8 -*-
import os, subprocess, json
import soundfile as sf
from kokoro_onnx import Kokoro
BASE=os.path.expanduser("~/workspace/lumistone-apps/placement/grade1")
OUT=os.path.join(BASE,"assets/audio"); os.makedirs(OUT,exist_ok=True)
k=Kokoro(os.path.expanduser("~/workspace/sm2_demo/models/kokoro-v1.0.onnx"),
         os.path.expanduser("~/workspace/sm2_demo/models/voices-v1.0.bin"))
# id: (text, speed) single words capitalized+period speed .95 per house rule
CLIPS={
 "w_cat":("Cat.",0.95),"w_dog":("Dog.",0.95),"w_apple":("Apple.",0.95),
 "w_banana":("Banana.",0.95),"w_book":("Book.",0.95),"w_fish":("Fish.",0.95),
 "w_sun":("Sun.",0.95),"w_pig":("Pig.",0.95),"w_egg":("Egg.",0.95),"w_ten":("Ten.",0.95),
 "w_bird":("Bird.",0.95),"w_milk":("Milk.",0.95),
 "s_hello":("Hello! Nice to meet you.",0.9),
 "s_apples":("I like apples.",0.9),
 "s_cat":("I see a cat.",0.9),
}
for cid,(text,speed) in CLIPS.items():
    samples,sr=k.create(text,voice="af_heart",speed=speed,lang="en-us")
    wav=os.path.join(OUT,cid+".wav"); sf.write(wav,samples,sr)
    mp3=os.path.join(OUT,cid+".mp3")
    subprocess.run(["ffmpeg","-y","-v","error","-i",wav,"-ar","24000","-ac","1","-b:a","128k",mp3],check=True)
    os.remove(wav); print(cid,os.path.getsize(mp3))
json.dump({k:v[0] for k,v in CLIPS.items()},open(os.path.join(OUT,"manifest.json"),"w"),indent=1)
print("TOTAL",len(CLIPS))
