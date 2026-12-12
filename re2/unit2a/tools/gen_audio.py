# -*- coding: utf-8 -*-
"""Generate TTS clips for RE2 Unit 2A app (Kokoro af_heart, padded).
Spoken forms for numbers/quotes; app displays printed forms."""
import json, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import soundfile as sf
from kokoro_onnx import Kokoro
from build_app import WORDS, EXAMPLES

APP = os.path.expanduser("~/workspace/lumistone-apps/re2/unit2a")
OUT = os.path.join(APP, "assets/audio")
os.makedirs(OUT, exist_ok=True)
MODELS = os.path.expanduser("~/workspace/sm2_demo/models")
kokoro = Kokoro(os.path.join(MODELS, "kokoro-v1.0.onnx"),
                os.path.join(MODELS, "voices-v1.0.bin"))
VOICE = "af_heart"
SPEED = 0.85

SENT = {
 "a1": "Herman Melville, the writer of the famous whale story Moby Dick, once wrote that humpback whales were the most lighthearted of all the whales.",
 "a2": "A favorite of whale watchers everywhere, they often swim in ocean areas close to land and are active at the surface.",
 "a3": "They can often be seen breaching, or rising out of the water, and then coming down with a great splash.",
 "a4": "Humpbacks are intelligent animals, and can be seen working together to hunt schools of small fish.",
 "a5": "And, if you listen closely, you might even hear one singing.",
 "b1": "Marine biologist Jim Darling has studied the songs of humpback whales for more than twenty-five years.",
 "b2": "While recording whale songs on a boat near Hawaii, he invited author Douglas Chadwick to experience diving with a humpback.",
 "b3": "In the water, Chadwick heard the whale's songs in a way he had never heard them before.",
 "b4": "Suddenly, I no longer heard the whale's voice in my ears, he said.",
 "b5": "I felt it inside my head and bones.",
 "c1": "When swimming with the whale, Chadwick could see that it was aware of him, but not worried by his presence.",
 "c2": "The thirteen-meter-long giant looked him over curiously, but never harmed him.",
 "c3": "The whale then swam under the boat.",
 "c4": "It pointed its head down to the ocean floor and, with flippers extended out to its sides, began to sing.",
 "c5": "Up in the boat, Darling recorded the whale's song.",
 "c6": "Humpback whale songs can be long and complex, sometimes lasting for thirty minutes or more.",
 "c7": "They are perhaps the longest songs sung by any animal.",
 "d1": "Darling says that only male humpbacks sing, but for unknown reasons.",
 "d2": "One idea is that they sing to attract females.",
 "d3": "However, when a group of scientists played recordings of whale songs in the ocean, female whales did not respond.",
 "d4": "Another idea is that male humpbacks use their songs to let other males know they are in the area.",
 "e1": "Researchers have also found that humpback whale songs are different in different parts of the world, perhaps like whale national anthems.",
 "e2": "They may also be like hit tunes on the radio, changing over time, from one year to the next, or even over a single breeding season.",
 "f1": "There is still so much the scientists don't know, and years of study lie ahead for whale researchers like Jim Darling.",
 "f2": "Why do I do it? he wonders aloud.",
 "f3": "Human beings like puzzles. I want to know.",
 "g1": "Another member of the research team, photographer Flip Nicklin, recalls a special moment he had while interacting with a humpback.",
 "g2": "While he was snorkeling some distance from the huge animal, it approached him until it was just a few meters away.",
 "g3": "It then gently carried Nicklin toward its eye with a flipper, as if examining him.",
 "g4": "Apparently, the desire to understand a different species goes both ways.",
}
CLIPS = {f"s_{k}": v for k, v in SENT.items()}
for k in WORDS:
    CLIPS[f"w_{k}"] = k
for k, v in EXAMPLES.items():
    CLIPS[f"x_{k}"] = v
CLIPS.update({
 "title": "Reading Explorer 2. Unit 2 A. Song of the Humpback.",
 "fb_great": "Great job!", "fb_yes": "Yes! That's right!",
 "fb_try": "Try again!", "fb_done": "Great job! You did it!",
})
# merge into manifest (paragraph clips added by gen_audio_extra.py)
man_path = os.path.join(OUT, "manifest.json")
manifest = json.load(open(man_path)) if os.path.exists(man_path) else {}
manifest.update(CLIPS)
json.dump(manifest, open(man_path, "w"), indent=1, ensure_ascii=False)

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
print("ALL", len(CLIPS), "manifest", len(manifest))
