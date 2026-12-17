# -*- coding: utf-8 -*-
"""Generate TTS clips for RE2 Unit 4A app (Kokoro af_heart, padded).
Spoken forms for years/DNA/parentheses; app displays printed forms."""
import json, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import soundfile as sf
from kokoro_onnx import Kokoro
from build_app import WORDS, EXAMPLES

APP = os.path.expanduser("~/workspace/lumistone-apps/re2/unit4a")
OUT = os.path.join(APP, "assets/audio")
os.makedirs(OUT, exist_ok=True)
MODELS = os.path.expanduser("~/workspace/sm2_demo/models")
kokoro = Kokoro(os.path.join(MODELS, "kokoro-v1.0.onnx"),
                os.path.join(MODELS, "voices-v1.0.bin"))
VOICE = "af_heart"
SPEED = 0.85

SENT = {'a1': 'The Tower of Pisa. Machu Picchu. The Taj Mahal.', 'a2': 'You probably know them as famous UNESCO World Heritage sites, structures and monuments of great cultural value.', 'a3': 'But what about the Mediterranean diet? The Beijing opera? Or the art of pizza-making in Naples?', 'a4': 'What do these have in common?', 'b1': 'Traditions like these are known as intangible cultural heritage.', 'b2': 'In contrast to UNESCO World Heritage sites, intangible heritage does not include buildings like palaces and temples.', 'b3': "Instead, it includes traditional art forms, such as music, dance, and craft-making, living traditions that are an important part of a place's culture.", 'c1': 'UNESCO began to identify cultural traditions in two thousand eight.', 'c2': "Among the first on their list were the Puppet Theater of Sicily and Mexico's Day of the Dead festival.", 'c3': 'By two thousand seventeen, UNESCO had approved more than three hundred diverse practices.', 'c4': 'These include cultural events like the Chinese Dragon Boat Festival; performing arts including Spanish flamenco; martial arts such as Brazilian capoeira and Korean Taekkyeon; and handicrafts like Japanese washi paper-making.', 'd1': 'In two thousand ten, UNESCO also began to include important regional cuisines, starting with French and Mexican food.', 'd2': 'Several other types of food and drink have since been added, such as Korean kimchi and Croatian gingerbread.', 'd3': 'Arabic coffee was included in two thousand fifteen.', 'd4': 'The sharing of coffee has been an important aspect of Arab hospitality for centuries, according to UNESCO, and is a symbol of generosity.', 'e1': 'Cultural rituals are an important part of the UNESCO list.', 'e2': 'An example is the Tlemcen wedding ritual in Algeria.', 'e3': "The ritual begins in the bride's parents' home, where friends and female relatives help the bride prepare for the ceremony.", 'e4': 'The bride is first dressed in a golden silk dress.', 'e5': 'Symbolic henna designs are applied to her hands.', 'e6': 'Before leaving the house for the ceremony, her face is wrapped in a golden silk veil.', 'e7': 'Later, during the wedding feast, the bride removes her veil, ready to be married.', 'e8': "The tradition has passed from one generation to the next, and marks the community's cultural identity.", 'f1': 'Some of the cultural items on the list are dying out and in need of protection.', 'f2': 'An example is Al Sadu, traditional weaving in the United Arab Emirates.', 'f3': 'The tradition was once widely practiced by communities of desert Bedouin women.', 'f4': 'However, many Bedouin have now moved to cities, and so the practice has begun to disappear.', 'f5': 'Today, Al Sadu is mostly practiced by older women whose numbers are declining.', 'g1': "The main goal of UNESCO is to promote peace through respect for the world's varied cultures and common humanity.", 'g2': 'It hopes that by bringing attention to cultural traditions such as Al Sadu, they will be more likely to survive.', 'g3': 'Cultural traditions are important to fight for, says Cecile Duvelle of UNESCO.', 'g4': 'The more globalized the world becomes, she says, the more important it is not to lose these traditional roots.'}
CLIPS = {f"s_{k}": v for k, v in SENT.items()}
WORD_SPOKEN = {"wrap": "wrapped in a veil", "approve": "approved", "site": "heritage site", "craft": "craft making", "henna": "henna designs", "kimchi": "Korean kimchi", "veil": "golden silk veil", "festival": "Dragon Boat Festival",
 "martial": "martial arts", "handicraft": "traditional handicraft", "regional": "regional cuisine",
 "feast": "wedding feast", "root": "traditional root"}  # carrier phrases: isolated forms misheard by whisper
WORD_SPEED = {}
TARGET_RMS_DB = -20.5
for k in WORDS:
    CLIPS[f"w_{k}"] = WORD_SPOKEN.get(k, k)
for k, v in EXAMPLES.items():
    CLIPS[f"x_{k}"] = v
CLIPS.update({
 "title": "Reading Explorer 2. Unit 4 A. Living Treasures.",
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
