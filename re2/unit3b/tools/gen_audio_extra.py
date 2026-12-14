# -*- coding: utf-8 -*-
"""Extra clips: full-paragraph shadowing audio @0.80 (spoken year forms).
Paragraph text = join of spoken sentences from gen_audio.py SENT."""
import json, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import soundfile as sf
from kokoro_onnx import Kokoro

# import SENT without running generation: parse gen_audio.py source
import ast
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "gen_audio.py")).read()
tree = ast.parse(src)
SENT = None
for node in tree.body:
    if isinstance(node, ast.Assign) and node.targets[0].id == "SENT":
        SENT = ast.literal_eval(node.value)
assert SENT and len(SENT) == 39, SENT

APP = os.path.expanduser("~/workspace/lumistone-apps/re2/unit3b")
OUT = os.path.join(APP, "assets/audio")
MODELS = os.path.expanduser("~/workspace/sm2_demo/models")
kokoro = Kokoro(os.path.join(MODELS, "kokoro-v1.0.onnx"),
                os.path.join(MODELS, "voices-v1.0.bin"))
VOICE = "af_heart"

PARA = {}
for p in "abcdefg":
    PARA[f"p_{p}"] = " ".join(v for k, v in SENT.items() if k.startswith(p))

man_path = os.path.join(OUT, "manifest.json")
manifest = json.load(open(man_path)) if os.path.exists(man_path) else {}

def make(cid, text, speed):
    mp3 = os.path.join(OUT, cid + ".mp3")
    if os.path.exists(mp3) and os.path.getsize(mp3) > 1000 and not FORCE:
        return
    samples, sr = kokoro.create(text, voice=VOICE, speed=speed, lang="en-us")
    x = np.asarray(samples, dtype=np.float64)
    x = np.concatenate([np.zeros(int(sr*0.18)), x, np.zeros(int(sr*0.25))])
    def arms(y):
        n = int(sr*0.02); fr = y[:len(y)//n*n].reshape(-1, n)
        r = np.sqrt(np.mean(fr**2, axis=1)); act = fr[r > 10**(-45/20)]
        return float(np.sqrt(np.mean(act**2))) if act.size else 0.0
    gain = 10**(-20.5/20) / max(arms(x), 1e-9)
    x = x * gain
    ceiling0 = 10**(-1.5/20)
    for _ in range(4):
        if np.max(np.abs(x)) <= ceiling0: break
        x = ceiling0 * np.tanh(x / ceiling0)  # gentle peak limiting
        x = x * (10**(-20.5/20) / max(arms(x), 1e-9))
    x = np.clip(x, -1, 1)
    wav = os.path.join(OUT, cid + ".wav")
    sf.write(wav, x, sr)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", wav,
                    "-ar", "24000", "-ac", "1", "-b:a", "96k", mp3], check=True)
    os.remove(wav)
    print("done", cid, os.path.getsize(mp3), flush=True)

only = sys.argv[1:] or None
FORCE = bool(only)
for cid, text in PARA.items():
    manifest[cid] = text
    if only and cid not in only:
        continue
    make(cid, text, 0.80)

json.dump(manifest, open(man_path, "w"), indent=1, ensure_ascii=False)
print("MANIFEST", len(manifest))
