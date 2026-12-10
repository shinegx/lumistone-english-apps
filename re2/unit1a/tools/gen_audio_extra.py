# -*- coding: utf-8 -*-
"""Extra clips: full-paragraph shadowing audio + every target word in passage."""
import json, os, subprocess, sys
import soundfile as sf
from kokoro_onnx import Kokoro

APP = os.path.expanduser("~/workspace/lumistone-apps/re2/unit1a")
OUT = os.path.join(APP, "assets/audio")
MODELS = os.path.expanduser("~/workspace/sm2_demo/models")
kokoro = Kokoro(os.path.join(MODELS, "kokoro-v1.0.onnx"),
                os.path.join(MODELS, "voices-v1.0.bin"))
VOICE = "af_heart"

PARA = {
 "p_a": "Many scientists believe our love of sugar may actually be an addiction. When we eat or drink sugary foods, the sugar enters our blood and affects the parts of our brain that make us feel good. Then the good feeling goes away, leaving us wanting more. All tasty foods do this, but sugar has a particularly strong effect. In this way, it is in fact an addictive drug, one that doctors recommend we all cut down on.",
 "p_b": "It seems like every time I study an illness and trace a path to the first cause, I find my way back to sugar, says scientist Richard Johnson. One-third of adults worldwide have high blood pressure, and up to 347 million have diabetes. Why? Sugar, we believe, is one of the culprits, if not the major culprit, says Johnson.",
 "p_c": "Our bodies are designed to survive on very little sugar. Early humans often had very little food, so our bodies learned to be very efficient in storing sugar as fat. In this way, we had energy stored for when there was no food. But today, most people have more than enough. So the very thing that once saved us may now be killing us.",
 "p_d": "So what is the solution? It's obvious that we need to eat less sugar. The trouble is, in today's world, it's extremely difficult to avoid. From breakfast cereals to after-dinner desserts, our foods are increasingly filled with it. Some manufacturers even use sugar to replace taste in foods that are advertised as low in fat. So while the foods appear to be healthier, large amounts of sugar are often added.",
 "p_e": "But some people are fighting back against sugar and trying to create a healthier environment. Many schools are replacing sugary desserts with healthier options, like fruit. Other schools are trying to encourage exercise by building facilities like walking tracks so students and others in the community can exercise. The battle has not yet been lost.",
}

WORDS2 = {
 "drug": "drug", "tasty": "tasty", "effect": "effect", "blood": "blood",
 "brain": "brain", "solution": "solution", "trouble": "trouble",
 "extremely": "extremely", "increasingly": "increasingly",
 "appear": "appear", "amount": "amount", "designed": "designed",
 "healthy": "healthy", "exercise": "exercise", "option": "option",
 "adult": "adult", "worldwide": "worldwide", "major": "major",
 "actually": "actually", "enter": "enter", "feeling": "feeling",
 "energy": "energy", "human": "human", "scientist": "scientist",
 "cause": "cause", "create": "create", "fight": "fight",
 "track": "track", "fat": "fat", "fill": "filled", "taste": "taste",
 "enough": "enough", "save": "saved", "kill": "killing",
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
    make(cid, text, 0.80)  # slower, shadowing pace
for k, v in WORDS2.items():
    manifest[f"w_{k}"] = v
    make(f"w_{k}", v, 0.85)

json.dump(manifest, open(man_path, "w"), indent=1, ensure_ascii=False)
print("MANIFEST", len(manifest))
