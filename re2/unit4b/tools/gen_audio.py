# -*- coding: utf-8 -*-
"""Generate TTS clips for RE2 Unit 4B app (Kokoro af_heart, padded).
Spoken forms for years/DNA/parentheses; app displays printed forms."""
import json, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import soundfile as sf
from kokoro_onnx import Kokoro
from build_app import WORDS, EXAMPLES

APP = os.path.expanduser("~/workspace/lumistone-apps/re2/unit4b")
OUT = os.path.join(APP, "assets/audio")
os.makedirs(OUT, exist_ok=True)
MODELS = os.path.expanduser("~/workspace/sm2_demo/models")
kokoro = Kokoro(os.path.join(MODELS, "kokoro-v1.0.onnx"),
                os.path.join(MODELS, "voices-v1.0.bin"))
VOICE = "af_heart"
SPEED = 0.9
WORD_SPEED_VAL = 0.95

SENT = {'a1': 'According to legend, in the fifth century, an Indian master taught some monks at the Shaolin Temple a series of exercises, or forms, inspired by the movements of animals.', 'a2': 'These forms became the basis for the style of fighting known as kung fu.', 'a3': 'Over sixteen centuries, the monks have used kung fu for self-defense and in war.', 'a4': 'With it, they have won many battles against their enemies.', 'b1': 'In Deng-feng today, ten kilometers, six miles, from the Shaolin Temple, there are over sixty martial arts schools with more than fifty thousand students.', 'b2': 'They come to the schools for a variety of reasons.', 'b3': 'Some hope to become movie stars.', 'b4': 'Others come to learn skills that will ensure good jobs in the military or police force.', 'b5': 'A few are sent by their parents to learn self-control and hard work.', 'c1': 'Master Hu Zheng-sheng teaches at a small school in Deng-feng.', 'c2': 'Recently, he was offered an important role in a kung fu movie.', 'c3': 'It would have been good publicity for his school.', 'c4': 'However, he did not accept.', 'c5': "He doesn't agree with how kung fu is often shown in movies.", 'c6': 'He feels they show too much violence.', 'c7': 'Unlike many large schools, which teach acrobatics and kickboxing, Hu teaches his students traditional kung fu forms.', 'c8': 'He teaches them the way his master, a Shaolin legend, taught him.', 'c9': 'But attracting new students to this style of kung fu has become a problem.', 'c10': 'Hu is afraid his art will soon die out.', 'c11': 'He has to remind his students that kung fu was designed for fighting, not to entertain.', 'd1': "Hu's students sleep in unheated rooms and train outside no matter what the temperature.", 'd2': "They hit trees with their bare hands and take turns sitting on each other's shoulders to build leg strength.", 'd3': 'Why such hardship?', 'd4': 'To master kung fu, they must learn respect, and how to eat bitterness, a Mandarin expression meaning to endure suffering.', 'e1': 'Master Hu is in a difficult position.', 'e2': 'For old traditions to survive, the young must learn.', 'e3': 'Gradually, he has begun offering a few courses in kickboxing and the acrobatic kung fu forms, hoping to attract new students.', 'e4': "Then, maybe, he'll be able to convince them to learn Shaolin kung fu the traditional way."}
CLIPS = {f"s_{k}": v for k, v in SENT.items()}
WORD_SPOKEN = {"martial": "Martial arts.", "role": "Important role.", "bare": "Bare hands."}  # carrier phrases: isolated forms misheard by whisper (Marshall/Roll/Bear)
WORD_SPEED = {}
TARGET_RMS_DB = -20.5
for k in WORDS:
    CLIPS[f"w_{k}"] = WORD_SPOKEN.get(k, k.capitalize() + ".")
for k, v in EXAMPLES.items():
    CLIPS[f"x_{k}"] = v
CLIPS.update({
 "title": "Reading Explorer 2. Unit 4 B. The Changing Face of Kung Fu.",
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
    sp = WORD_SPEED.get(cid[2:], WORD_SPEED_VAL) if cid.startswith("w_") else SPEED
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
