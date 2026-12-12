# -*- coding: utf-8 -*-
"""Extra clips: full-paragraph shadowing audio @0.80 (spoken number forms)."""
import json, os, subprocess
import soundfile as sf
from kokoro_onnx import Kokoro

APP = os.path.expanduser("~/workspace/lumistone-apps/ref/unit9b")
OUT = os.path.join(APP, "assets/audio")
MODELS = os.path.expanduser("~/workspace/sm2_demo/models")
kokoro = Kokoro(os.path.join(MODELS, "kokoro-v1.0.onnx"),
                os.path.join(MODELS, "voices-v1.0.bin"))
VOICE = "af_heart"

PARA = {
 "p_a": "In fourteen nineteen, a clockmaker named Filippo Brunelleschi started work on a very difficult project. He was building the dome of Florence's main cathedral, the Basilica di Santa Maria del Fiore. For one thousand five hundred years, the world's largest dome belonged to the Pantheon in Rome. Brunelleschi's job was to build one even larger.",
 "p_b": "The building of the cathedral began in twelve ninety-six. By thirteen fifty-nine, much of it was complete, but no one knew how to build its dome. Many builders could build concrete domes. However, the dome in Florence needed to be wider than any dome ever built. A concrete dome would be too heavy and would easily fall. The cathedral, therefore, remained unfinished for many years.",
 "p_c": "Filippo Brunelleschi promised to find a solution. He said he would build two domes, an inner dome made of stone and an outer one made of light bricks. He would use lighter materials as he worked upwards. Strong rings made of stone, wood, and iron would hold everything together.",
 "p_d": "Brunelleschi also had to find a way to lift the materials high into the air. What did he do? He invented a new machine to do the job.",
 "p_e": "Building the dome took sixteen years. Brunelleschi had done something no one else could. However, he left no pictures of his design. So, even today, experts don't fully understand how this incredible structure was built.",
}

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

for cid, text in PARA.items():
    manifest[cid] = text
    make(cid, text, 0.80)

json.dump(manifest, open(man_path, "w"), indent=1, ensure_ascii=False)
print("MANIFEST", len(manifest))
