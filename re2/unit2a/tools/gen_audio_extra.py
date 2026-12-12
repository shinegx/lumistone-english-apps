# -*- coding: utf-8 -*-
"""Extra clips: full-paragraph shadowing audio @0.80 (spoken number forms).
Paragraph text = join of spoken sentences from gen_audio.py SENT."""
import json, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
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
assert SENT and len(SENT) == 30, SENT

APP = os.path.expanduser("~/workspace/lumistone-apps/re2/unit2a")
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
    if os.path.exists(mp3) and os.path.getsize(mp3) > 1000:
        return
    samples, sr = kokoro.create(text, voice=VOICE, speed=speed, lang="en-us")
    wav = os.path.join(OUT, cid + ".wav")
    sf.write(wav, samples, sr)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", wav,
                    "-af", "adelay=180|180,apad=pad_dur=0.25",
                    "-ar", "24000", "-ac", "1", "-b:a", "48k", mp3], check=True)
    os.remove(wav)
    print("done", cid, os.path.getsize(mp3), flush=True)

only = sys.argv[1:] or None
for cid, text in PARA.items():
    manifest[cid] = text
    if only and cid not in only:
        continue
    make(cid, text, 0.80)

json.dump(manifest, open(man_path, "w"), indent=1, ensure_ascii=False)
print("MANIFEST", len(manifest))
