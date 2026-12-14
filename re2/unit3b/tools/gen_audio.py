# -*- coding: utf-8 -*-
"""Generate TTS clips for RE2 Unit 3B app (Kokoro af_heart, padded).
Spoken forms for years/DNA/parentheses; app displays printed forms."""
import json, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import soundfile as sf
from kokoro_onnx import Kokoro
from build_app import WORDS, EXAMPLES

APP = os.path.expanduser("~/workspace/lumistone-apps/re2/unit3b")
OUT = os.path.join(APP, "assets/audio")
os.makedirs(OUT, exist_ok=True)
MODELS = os.path.expanduser("~/workspace/sm2_demo/models")
kokoro = Kokoro(os.path.join(MODELS, "kokoro-v1.0.onnx"),
                os.path.join(MODELS, "voices-v1.0.bin"))
VOICE = "af_heart"
SPEED = 0.85

SENT = {'a1': 'In nineteen ninety-one, high in the mountains of Europe, hikers made a shocking discovery: a dead man partly frozen in the ice.', 'a2': 'The police investigation soon became a scientific one.', 'a3': 'Carbon dating indicated that the man died over five thousand three hundred years ago.', 'a4': 'Today, he is known as the Iceman and nicknamed Oetzi for the Oetztal Alps where he was found.', 'a5': 'Kept in perfect condition by the ice, he is the oldest complete human body found on Earth.', 'b1': 'Scientists believe Oetzi was an important person in his society.', 'b2': 'Examinations of his teeth and skull tell us that he was not a young man.', 'b3': 'His arms were not the arms of a laborer.', 'b4': 'The things he carried also tell us about who he was.', 'b5': 'His knife was made of stone, but he carried a copper ax.', 'b6': "This was a valuable tool in Oetzi's time and implies that he was a wealthy man.", 'b7': 'He may have been a local leader.', 'b8': 'A fire-starting kit was discovered with him, so we know he could make fire.', 'b9': 'And the food he ate and carried enabled scientists to know exactly where in Italy he lived, a village down in the valley.', 'c1': 'But why did Oetzi die in such a high and icy place?', 'c2': 'There have been many theories.', 'c3': 'Some said he was a lost shepherd.', 'c4': 'Others thought he was killed in a religious ceremony.', 'c5': 'But these ideas were highly debatable.', 'd1': "Over the years, tiny scientific discoveries have led to great changes in our understanding of Oetzi's story.", 'd2': 'Once, the story was that he fled up there and walked around in the snow and probably died of exposure, said scientist Klaus Oeggl.', 'd3': "Now it's all changed. It's more like a crime scene.", 'e1': 'In fact, the newest scientific information indicates Oetzi was cruelly murdered.', 'e2': "In June two thousand one, an X-ray of the body showed a small dark shape beneath Oetzi's left shoulder.", 'e3': 'It was the stone head of an arrow that had hit him from behind.', 'e4': 'CT scans showed that this caused an injury that killed him very quickly.', 'f1': "Then, in two thousand three, an Australian scientist discovered the blood of four other people on Oetzi's clothes.", 'f2': 'Was Oetzi killed in a bloody fight?', 'f3': "It isn't likely, as Oetzi's other injuries, on his hand and head, had already started to close.", 'f4': 'This may mean there had been a fight, but it happened much earlier.', 'g1': 'Perhaps Oetzi was being chased when he died?', 'g2': 'In two thousand ten, scientists took the mummy out of the cold and examined him again.', 'g3': 'They discovered that just before his death, he had a big meal of bread and goat meat.', 'g4': 'Would someone being chased stop to eat a large meal?', 'g5': "The scientists don't think so.", 'g6': 'More likely, he was attacked while resting.', 'g7': 'He may have thought he had escaped and was safe.', 'g8': 'Today, the research continues, proving some theories false while opening the door to others.', 'g9': 'Oetzi, it seems, has more to tell us about his life and the time in which he lived.'}
CLIPS = {f"s_{k}": v for k, v in SENT.items()}
WORD_SPOKEN = {"chased": "being chased", "laborer": "the laborer", "ax": "copper ax"}  # carrier phrases: isolated forms misheard by whisper
WORD_SPEED = {"cruelly": 1.0, "valuable": 1.0}
TARGET_RMS_DB = -20.5
for k in WORDS:
    CLIPS[f"w_{k}"] = WORD_SPOKEN.get(k, k)
for k, v in EXAMPLES.items():
    CLIPS[f"x_{k}"] = v
CLIPS.update({
 "title": "Reading Explorer 2. Unit 3 B. Who Killed the Ice Man?",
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
    if os.path.exists(mp3) and os.path.getsize(mp3) > 1000 and not only:
        continue
    sp = WORD_SPEED.get(cid[2:], SPEED) if cid.startswith("w_") else SPEED
    samples, sr = kokoro.create(text, voice=VOICE, speed=sp, lang="en-us")
    x = np.asarray(samples, dtype=np.float64)
    x = np.concatenate([np.zeros(int(sr*0.18)), x, np.zeros(int(sr*0.25))])
    def arms(y):
        n = int(sr*0.02); fr = y[:len(y)//n*n].reshape(-1, n)
        r = np.sqrt(np.mean(fr**2, axis=1)); act = fr[r > 10**(-45/20)]
        return float(np.sqrt(np.mean(act**2))) if act.size else 0.0
    gain = 10**(TARGET_RMS_DB/20) / max(arms(x), 1e-9)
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
    print("done", cid, os.path.getsize(mp3), "rms", round(float(20*np.log10(arms(x))),2), flush=True)
print("ALL", len(CLIPS), "manifest", len(manifest))
