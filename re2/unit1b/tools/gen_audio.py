# -*- coding: utf-8 -*-
"""Generate TTS clips for RE2 Unit 1B app (Kokoro af_heart, padded to avoid clipping).
Sentence texts use spoken number forms (eighteen forty-five etc.) so TTS and
whisper verification align; the app displays the printed forms (1845 etc.)."""
import json, os, subprocess, sys
import soundfile as sf
from kokoro_onnx import Kokoro

APP = os.path.expanduser("~/workspace/lumistone-apps/re2/unit1b")
OUT = os.path.join(APP, "assets/audio")
os.makedirs(OUT, exist_ok=True)
MODELS = os.path.expanduser("~/workspace/sm2_demo/models")
kokoro = Kokoro(os.path.join(MODELS, "kokoro-v1.0.onnx"),
                os.path.join(MODELS, "voices-v1.0.bin"))
VOICE = "af_heart"
SPEED = 0.85

CLIPS = {}
# --- passage sentences (spoken forms) ---
SENT = {
 "a1": "In eighteen forty-five, a deadly disease struck the farms of Ireland, killing all the Lumper potato plants.",
 "a2": "The death of a single crop species might not seem so important.",
 "a3": "But in Ireland, in eighteen forty-five, people depended almost solely on the potato for food.",
 "a4": "The death of one species caused a terrible famine.",
 "a5": "Now, some scientists are worried that such a famine could happen again, but on a much wider scale.",
 "b1": "Over the centuries, farmers have discovered thousands of different species of food crops.",
 "b2": "Each species has special qualities.",
 "b3": "Some can be grown in very hot or cold climates.",
 "b4": "Others are not affected by certain diseases.",
 "b5": "However, you won't find many of these species in your local supermarket.",
 "b6": "To feed the seven billion people on Earth, most farmers today are growing only species of plants that are easy to produce in large numbers.",
 "b7": "Meanwhile, thousands of other species are becoming extinct.",
 "c1": "For example, in the Philippines, there were once thousands of varieties of rice; now fewer than one hundred are grown there.",
 "c2": "In China, ninety percent of the wheat varieties grown just a century ago have disappeared.",
 "c3": "Experts believe that over the past century, we have allowed more than half of the world's food varieties to disappear.",
 "d1": "One solution to this problem is to collect and preserve the seeds of as many different plant varieties as we can before they disappear.",
 "d2": "This idea was first suggested by Russian scientist Nikolay Vavilov.",
 "d3": "In the nineteen twenties and nineteen thirties, he collected around four hundred thousand seeds from five continents.",
 "d4": "More recently, others have continued the work he began.",
 "d5": "There are now around one thousand seven hundred seed banks in countries around the world.",
 "d6": "The Svalbard Global Seed Vault, which preserves almost one million seed samples, has one of the largest collections.",
 "e1": "In the U.S. state of Iowa, Diane Ott Whealy and her husband founded Heritage Farm, a place where people can store and trade seeds.",
 "e2": "Initially, Ott Whealy wanted to preserve historic plant varieties, like the seeds her great-grandfather brought to the United States more than one hundred years ago from Germany.",
 "e3": "But the people at Heritage Farm don't just store the seeds; they plant them.",
 "e4": "By doing this, they are reintroducing foods into the marketplace that haven't been grown for years.",
 "e5": "These food species are not just special in terms of appearance or flavor.",
 "e6": "They also offer farmers food solutions for the future, from the past.",
}
for k, v in SENT.items():
    CLIPS[f"s_{k}"] = v

# --- all tappable words (keys match build_app.py WORDS) ---
WORDS = [
 "continent", "crop", "flavor", "historic", "produce", "quality", "scale",
 "seed", "suggest", "variety", "species", "famine", "extinct", "preserve",
 "disappear", "disease", "depend", "century", "collect", "solution",
 "discover", "grow", "local", "expert", "offer", "special", "trade",
 "store", "recently", "continue", "deadly", "strike", "kill", "potato",
 "plant", "death", "single", "solely", "scientist", "worry", "climate",
 "affect", "supermarket", "feed", "billion", "meanwhile", "rice", "wheat",
 "allow", "bank", "country", "sample", "collection", "found", "initially",
 "bring", "reintroduce", "marketplace", "appearance", "term", "future",
 "past", "begin",
]
for k in WORDS:
    CLIPS[f"w_{k}"] = k

# --- word example sentences (new, simple; CORE 20) ---
EX = {
 "continent": "Asia is the largest continent.",
 "crop": "Wheat is an important crop.",
 "flavor": "This soup has a strong flavor.",
 "historic": "We visited a historic town.",
 "produce": "This farm produces fresh vegetables.",
 "quality": "Good seeds have special qualities.",
 "scale": "The problem is on a large scale.",
 "seed": "Plant the seed in spring.",
 "suggest": "I suggest we save these seeds.",
 "variety": "The shop sells a wide variety of fruits.",
 "species": "This species of bird is rare.",
 "famine": "The famine lasted two years.",
 "extinct": "Dinosaurs are extinct.",
 "preserve": "We must preserve old seeds.",
 "disappear": "Many varieties may disappear.",
 "disease": "A disease killed the plants.",
 "depend": "Plants depend on water.",
 "century": "A century has one hundred years.",
 "collect": "He collects seeds from many countries.",
 "solution": "Saving seeds is one solution.",
}
for k, v in EX.items():
    CLIPS[f"x_{k}"] = v

CLIPS.update({
 "title": "Reading Explorer 2. Unit 1 B. Food for the Future.",
 "fb_great": "Great job!", "fb_yes": "Yes! That's right!",
 "fb_try": "Try again!", "fb_done": "Great job! You did it!",
 "q_num": "What is the number?",
 "q_purpose": "What is the purpose of this paragraph?",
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
