# -*- coding: utf-8 -*-
"""Generate TTS clips for RE2 Unit 1A app (Kokoro af_heart, padded to avoid clipping)."""
import json, os, subprocess, sys
import soundfile as sf
from kokoro_onnx import Kokoro

APP = os.path.expanduser("~/workspace/lumistone-apps/re2/unit1a")
OUT = os.path.join(APP, "assets/audio")
os.makedirs(OUT, exist_ok=True)
MODELS = os.path.expanduser("~/workspace/sm2_demo/models")
kokoro = Kokoro(os.path.join(MODELS, "kokoro-v1.0.onnx"),
                os.path.join(MODELS, "voices-v1.0.bin"))
VOICE = "af_heart"
SPEED = 0.85

CLIPS = {}
# --- passage sentences (verbatim, RE2 3rd ed Unit 1A) ---
SENT = {
 "a1": "Many scientists believe our love of sugar may actually be an addiction.",
 "a2": "When we eat or drink sugary foods, the sugar enters our blood and affects the parts of our brain that make us feel good.",
 "a3": "Then the good feeling goes away, leaving us wanting more.",
 "a4": "All tasty foods do this, but sugar has a particularly strong effect.",
 "a5": "In this way, it is in fact an addictive drug, one that doctors recommend we all cut down on.",
 "b1": "It seems like every time I study an illness and trace a path to the first cause, I find my way back to sugar, says scientist Richard Johnson.",
 "b2": "One-third of adults worldwide have high blood pressure, and up to 347 million have diabetes.",
 "b3": "Why? Sugar, we believe, is one of the culprits, if not the major culprit, says Johnson.",
 "c1": "Our bodies are designed to survive on very little sugar.",
 "c2": "Early humans often had very little food, so our bodies learned to be very efficient in storing sugar as fat.",
 "c3": "In this way, we had energy stored for when there was no food.",
 "c4": "But today, most people have more than enough.",
 "c5": "So the very thing that once saved us may now be killing us.",
 "d1": "So what is the solution?",
 "d2": "It's obvious that we need to eat less sugar.",
 "d3": "The trouble is, in today's world, it's extremely difficult to avoid.",
 "d4": "From breakfast cereals to after-dinner desserts, our foods are increasingly filled with it.",
 "d5": "Some manufacturers even use sugar to replace taste in foods that are advertised as low in fat.",
 "d6": "So while the foods appear to be healthier, large amounts of sugar are often added.",
 "e1": "But some people are fighting back against sugar and trying to create a healthier environment.",
 "e2": "Many schools are replacing sugary desserts with healthier options, like fruit.",
 "e3": "Other schools are trying to encourage exercise by building facilities like walking tracks so students and others in the community can exercise.",
 "e4": "The battle has not yet been lost.",
}
for k, v in SENT.items():
    CLIPS[f"s_{k}"] = v

# --- target words ---
WORDS = {
 "addiction": "addiction", "addictive": "addictive", "affect": "affect",
 "particularly": "particularly", "recommend": "recommend",
 "cutdown": "cut down on", "illness": "illness", "culprit": "culprit",
 "survive": "survive", "efficient": "efficient", "store": "store",
 "obvious": "obvious", "avoid": "avoid", "manufacturer": "manufacturer",
 "advertise": "advertise", "replace": "replace", "encourage": "encourage",
 "facilities": "facilities", "battle": "battle", "environment": "environment",
 "sugar": "sugar", "dessert": "dessert", "cereal": "cereal",
 "diabetes": "diabetes", "community": "community", "trace": "trace",
}
for k, v in WORDS.items():
    CLIPS[f"w_{k}"] = v

# --- word example sentences (new, simple) ---
EX = {
 "addiction": "His addiction to games is a problem.",
 "addictive": "This sweet drink is addictive.",
 "affect": "Too much sugar can affect your teeth.",
 "particularly": "I particularly like strawberries.",
 "recommend": "Doctors recommend drinking more water.",
 "cutdown": "You should cut down on cola.",
 "illness": "She stayed home because of illness.",
 "culprit": "Sugar is the culprit behind many illnesses.",
 "survive": "Plants need water to survive.",
 "efficient": "This machine is very efficient.",
 "store": "Bears store fat for winter.",
 "obvious": "It is obvious that he is tired.",
 "avoid": "Try to avoid junk food.",
 "manufacturer": "The manufacturer makes this cereal.",
 "advertise": "They advertise the drink on TV.",
 "replace": "Replace soda with water.",
 "encourage": "Teachers encourage students to read.",
 "facilities": "The school has good sports facilities.",
 "battle": "The battle against sugar continues.",
 "environment": "We must protect the environment.",
}
for k, v in EX.items():
    CLIPS[f"x_{k}"] = v

CLIPS.update({
 "title": "Reading Explorer 2. Unit 1 A. Sweet Love.",
 "fb_great": "Great job!", "fb_yes": "Yes! That's right!",
 "fb_try": "Try again!", "fb_done": "Great job! You did it!",
 "q_sugar": "How much sugar is in this food?",
 "q_main": "What is the main idea?",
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
    # pad 0.18s head + 0.25s tail silence so no word sounds clipped/short
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", wav,
                    "-af", "adelay=180|180,apad=pad_dur=0.25",
                    "-ar", "24000", "-ac", "1", "-b:a", "48k", mp3], check=True)
    os.remove(wav)
    print("done", cid, os.path.getsize(mp3), flush=True)
print("ALL", len(CLIPS))
