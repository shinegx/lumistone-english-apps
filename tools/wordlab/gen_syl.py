import json, os, subprocess, sys
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
BASE=os.path.expanduser('~/workspace/sm2_demo')
kokoro=Kokoro(os.path.join(BASE,'models/kokoro-v1.0.onnx'),os.path.join(BASE,'models/voices-v1.0.bin'))
# usage: gen_syl.py syl.json outdir [speed]
syl=json.load(open(sys.argv[1])); out=sys.argv[2]
speed=float(sys.argv[3]) if len(sys.argv)>3 else 0.85
os.makedirs(out,exist_ok=True)
manifest={}
mpath=os.path.join(out,'syllable_manifest.json')
if os.path.exists(mpath): manifest=json.load(open(mpath))
for word,chunks in syl.items():
    for i,(chunk,ipa) in enumerate(chunks):
        cid=f'syl_{word}_{i}'
        samples,sr=kokoro.create(ipa,voice='af_heart',speed=speed,lang='en-us',is_phonemes=True)
        rms=np.sqrt(np.mean(samples**2)) or 1e-6
        target=10**(-23/20)
        gain=min(target/rms, 0.89/(np.max(np.abs(samples)) or 1e-6))
        samples=np.clip(samples*gain,-0.99,0.99)
        wav=f'/tmp/{cid}.wav'; sf.write(wav,samples,sr)
        mp3=os.path.join(out,cid+'.mp3')
        subprocess.run(['ffmpeg','-y','-v','error','-i',wav,'-ar','24000','-ac','1','-b:a','96k',mp3],check=True)
        os.remove(wav)
        manifest[cid]={'word':word,'chunk':chunk,'ipa':ipa,'duration':round(len(samples)/sr,2)}
        print(cid,chunk,ipa,manifest[cid]['duration'])
json.dump(manifest,open(mpath,'w'),indent=1,ensure_ascii=False)
print('TOTAL',len(manifest))
