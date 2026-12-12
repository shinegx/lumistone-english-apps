# -*- coding: utf-8 -*-
"""Generate TTS clips for REF Unit 9B app (Kokoro af_heart, padded).
Sentence texts use spoken number forms; app displays printed forms."""
import json, os, subprocess, sys
import soundfile as sf
from kokoro_onnx import Kokoro

APP = os.path.expanduser("~/workspace/lumistone-apps/ref/unit9b")
OUT = os.path.join(APP, "assets/audio")
os.makedirs(OUT, exist_ok=True)
MODELS = os.path.expanduser("~/workspace/sm2_demo/models")
kokoro = Kokoro(os.path.join(MODELS, "kokoro-v1.0.onnx"),
                os.path.join(MODELS, "voices-v1.0.bin"))
VOICE = "af_heart"
SPEED = 0.85

CLIPS = {}
SENT = {
 "a1": "In fourteen nineteen, a clockmaker named Filippo Brunelleschi started work on a very difficult project.",
 "a2": "He was building the dome of Florence's main cathedral, the Basilica di Santa Maria del Fiore.",
 "a3": "For one thousand five hundred years, the world's largest dome belonged to the Pantheon in Rome.",
 "a4": "Brunelleschi's job was to build one even larger.",
 "b1": "The building of the cathedral began in twelve ninety-six.",
 "b2": "By thirteen fifty-nine, much of it was complete, but no one knew how to build its dome.",
 "b3": "Many builders could build concrete domes.",
 "b4": "However, the dome in Florence needed to be wider than any dome ever built.",
 "b5": "A concrete dome would be too heavy and would easily fall.",
 "b6": "The cathedral, therefore, remained unfinished for many years.",
 "c1": "Filippo Brunelleschi promised to find a solution.",
 "c2": "He said he would build two domes, an inner dome made of stone and an outer one made of light bricks.",
 "c3": "He would use lighter materials as he worked upwards.",
 "c4": "Strong rings made of stone, wood, and iron would hold everything together.",
 "d1": "Brunelleschi also had to find a way to lift the materials high into the air.",
 "d2": "What did he do?",
 "d3": "He invented a new machine to do the job.",
 "e1": "Building the dome took sixteen years.",
 "e2": "Brunelleschi had done something no one else could.",
 "e3": "However, he left no pictures of his design.",
 "e4": "So, even today, experts don't fully understand how this incredible structure was built.",
}
for k, v in SENT.items():
    CLIPS[f"s_{k}"] = v

WORDS = [
 "design", "incredible", "invent", "lift", "light", "remain", "solution",
 "wide", "cathedral", "concrete", "brick", "dome", "complete", "inner",
 "outer", "material", "ring", "iron", "machine", "expert", "structure",
 "heavy", "project", "together", "clockmaker", "main", "belong", "even",
 "builder", "easily", "unfinished", "upwards", "also", "way", "fully",
 "job", "picture", "difficult", "stone", "wood", "air", "large", "promise",
]
for k in WORDS:
    CLIPS[f"w_{k}"] = k

EX = {
 "design": "He left no pictures of his design.",
 "incredible": "It is an incredible building.",
 "invent": "He invented a new machine.",
 "lift": "The machine can lift heavy stones.",
 "light": "These bricks are light.",
 "remain": "The building remained unfinished.",
 "solution": "We must find a solution.",
 "wide": "The river is very wide.",
 "cathedral": "The cathedral is big and beautiful.",
 "concrete": "Concrete is hard, like stone.",
 "brick": "The wall is made of bricks.",
 "dome": "The dome is very large.",
 "complete": "The work is now complete.",
 "inner": "The inner dome is made of stone.",
 "outer": "The outer dome is made of light bricks.",
 "material": "Stone is a strong material.",
 "ring": "Strong rings hold it together.",
 "machine": "The machine lifts materials into the air.",
}
for k, v in EX.items():
    CLIPS[f"x_{k}"] = v

CLIPS.update({
 "title": "Reading Explorer Foundations. Unit 9 B. The Great Dome of Florence.",
 "fb_great": "Great job!", "fb_yes": "Yes! That's right!",
 "fb_try": "Try again!", "fb_done": "Great job! You did it!",
})

json.dump(CLIPS, open(os.path.join(OUT, "manifest.json"), "w"), indent=1, ensure_ascii=False)

only = sys.argv[1:] or None
for cid, text in CLIPS.items():
    if only and cid not in only:
        continue
    mp3 = os.path.join(OUT, cid + ".mp3")
    if os.path.exists(mp3) and os.path.getsize(mp3) > 1000:
        continue
    samples, sr = kokoro.create(text, voice=VOICE, speed=SPEED, lang="en-us")
    wav = os.path.join(OUT, cid + ".wav")
    sf.write(wav, samples, sr)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", wav,
                    "-af", "adelay=180|180,apad=pad_dur=0.25",
                    "-ar", "24000", "-ac", "1", "-b:a", "48k", mp3], check=True)
    os.remove(wav)
    print("done", cid, os.path.getsize(mp3), flush=True)
print("ALL", len(CLIPS))
