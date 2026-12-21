# -*- coding: utf-8 -*-
"""Generate all TTS clips for SM2 Unit 2 app (Kokoro af_heart @0.95, padded; single-word clips Capitalized + full stop via content.clip_text)."""
import json, os, shutil, subprocess, sys
import numpy as np
import soundfile as sf
from kokoro_onnx import Kokoro
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content import build_clips

APP = os.path.expanduser("~/workspace/lumistone-apps/sm2/unit2-the-zoo")
OUT = os.path.join(APP, "assets/audio")
os.makedirs(OUT, exist_ok=True)
MODELS = os.path.expanduser("~/workspace/sm2_demo/models")
kokoro = Kokoro(os.path.join(MODELS, "kokoro-v1.0.onnx"),
                os.path.join(MODELS, "voices-v1.0.bin"))
VOICE = "af_heart"
SPEED = 0.95

CLIPS = build_clips()
only = sys.argv[1:] or None
done = 0
# identical text + voice + speed => reuse the first generated file
# byte-for-byte instead of re-synthesizing (196 unique texts / 243 clips)
first_of_text = {}
for cid, text in CLIPS.items():
    first_of_text.setdefault(text, cid)
for cid, text in CLIPS.items():
    if only and cid not in only:
        continue
    mp3 = os.path.join(OUT, cid + ".mp3")
    if os.path.exists(mp3) and os.path.getsize(mp3) > 1000 and not only:
        continue
    src = os.path.join(OUT, first_of_text[text] + ".mp3")
    if not only and src != mp3 and os.path.exists(src) and os.path.getsize(src) > 1000:
        shutil.copyfile(src, mp3)
        done += 1
        print("copied", cid, "from", first_of_text[text], flush=True)
        continue
    # Whisper-verified re-record overrides (2026-12-18): isolated function
    # words the plain text render mispronounces / Whisper cannot hear.
    # kind: text+speed | phonemes | carrier sentence cropped to N seconds.
    OVERRIDES = {
        # Whisper-verified re-record overrides (2026-12-20): weak final
        # NOTE final w_lion/t_emma cropped from x_lion/lb_5 sentence clips
        # and sto_0_1/sto_4_2/t_she cropped from carrier sentences
        # ("I see a fish." / "He and she.", af_heart 0.9) by word
        # timestamps; isolated renders of these words failed Whisper.
        # -s / weak function words the plain 0.95 render loses.
        "x_monkey": ("text", "The monkey likes bananas.", 0.85),
        "lb_0": ("text", "The monkey likes bananas.", 0.85),
        "x_panda": ("text", "The panda likes bamboo.", 0.85),
        "st_0_2": ("text", "The monkeys like bananas.", 0.85),
        "st_2_0": ("text", "The zoo keeper looks for the baby zebra.", 0.9),
        "w_lion": ("text", "Lion!", 0.9),
        "w_grassland": ("text", "Grassland!", 0.9),
        "t_emma": ("text", "Emma!", 0.9),
        "t_he": ("text", "He.", 0.8),
        "t_she": ("phonemes", "\u0283\u02d0i\u02d0", 0.9),
        "sto_0_1": ("phonemes", "f\u02d0\u026a\u0283", 0.9),
        "sto_4_2": ("phonemes", "f\u02d0\u026a\u0283", 0.9),
        "zo_11_2": ("text", "Books.", 0.8),
        "w_pie": ("text", "Pie.", 0.8),
        "zo_8_0": ("text", "Pie.", 0.8),
        "w_tie": ("text", "Tie.", 0.8),
    }
    if cid in OVERRIDES:
        kind, payload, arg = OVERRIDES[cid]
        if kind == "phonemes":
            samples, sr = kokoro.create(payload, voice=VOICE, speed=arg,
                                        lang="en-us", is_phonemes=True)
            pad_s = 0.15
        elif kind == "carrier":
            samples, sr = kokoro.create(payload, voice=VOICE, speed=SPEED,
                                        lang="en-us")
            samples = samples[:int(arg * sr)]
            pad_s = 0.25
        else:
            samples, sr = kokoro.create(payload, voice=VOICE, speed=arg,
                                        lang="en-us")
            pad_s = 0.15
    else:
        samples, sr = kokoro.create(text, voice=VOICE, speed=SPEED, lang="en-us")
        pad_s = 0.15
    # pad silence both ends to avoid clipped heads/tails
    pad = np.zeros(int(sr * pad_s), dtype=samples.dtype)
    samples = np.concatenate([pad, samples, pad])
    wav = os.path.join(OUT, cid + ".wav")
    sf.write(wav, samples, sr)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", wav, "-ar", "24000", "-ac", "1",
                    "-b:a", "96k", mp3], check=True)
    os.remove(wav)
    done += 1
    print("done", cid, os.path.getsize(mp3), flush=True)
with open(os.path.join(OUT, "manifest.json"), "w") as f:
    json.dump(CLIPS, f, indent=1, ensure_ascii=False)
print("TOTAL clips:", len(CLIPS), "generated now:", done)
