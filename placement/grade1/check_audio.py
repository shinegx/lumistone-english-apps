import os, json, subprocess
import numpy as np
from faster_whisper import WhisperModel
BASE=os.path.expanduser("~/workspace/lumistone-apps/placement/grade1/assets/audio")
man=json.load(open(os.path.join(BASE,"manifest.json")))
m=WhisperModel("base.en",device="cpu",compute_type="int8")
for cid,text in man.items():
    p=os.path.join(BASE,cid+".mp3")
    dur=float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",p]))
    br=int(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=bit_rate","-of","csv=p=0",p]))
    raw=subprocess.check_output(["ffmpeg","-v","error","-i",p,"-ar","16000","-ac","1","-f","f32le","-"])
    audio=np.frombuffer(raw,dtype=np.float32)
    segs,_=m.transcribe(audio,language="en")
    got=" ".join(s.text for s in segs).strip()
    print(f"{cid}: expect={text!r} heard={got!r} dur={dur:.2f}s br={br//1000}kbps")
