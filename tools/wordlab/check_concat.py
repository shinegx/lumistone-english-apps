"""Concat vowel-bearing syllable clips with 0.8s silence, one whisper pass (base.en).
Usage: check_concat.py <audiodir> <syl.json> <label>"""
import json, os, subprocess as sp, sys
import numpy as np
from faster_whisper import WhisperModel
audiodir, sylfile, label = sys.argv[1], sys.argv[2], sys.argv[3]
syl=json.load(open(sylfile))
VOW=set('aeiouæɑɔəɚɛɪʊʌ')
items=[]
for word,chunks in syl.items():
    for i,(chunk,ipa) in enumerate(chunks):
        if any(c in VOW for c in ipa):
            items.append((word,chunk,ipa,os.path.join(audiodir,f'syl_{word}_{i}.mp3')))
sr=16000; gap=np.zeros(int(sr*0.8),dtype=np.float32)
parts=[]; spans=[]; t=0.0
for word,chunk,ipa,p in items:
    raw=sp.run(['ffmpeg','-v','error','-i',p,'-ar',str(sr),'-ac','1','-f','f32le','-'],capture_output=True).stdout
    a=np.frombuffer(raw,dtype=np.float32)
    spans.append((t,t+len(a)/sr)); parts.append(a); parts.append(gap); t+=(len(a)+len(gap))/sr
audio=np.concatenate(parts)
print(label,'clips',len(items),'audio sec',round(t),flush=True)
model=WhisperModel('base.en',device='cpu',compute_type='int8')
segs,info=model.transcribe(audio,language='en',beam_size=5,word_timestamps=True,
                           vad_filter=False,condition_on_previous_text=False)
words=[]
for s in segs:
    for w in (s.words or []): words.append((w.start,w.end,w.word.strip()))
for (word,chunk,ipa,p),(a,b) in zip(items,spans):
    heard=' '.join(w for ws,we,w in words if ws<b+0.35 and we>a-0.1)
    print(f'{word:16s} {chunk:8s} /{ipa}/  heard: {heard!r}')
