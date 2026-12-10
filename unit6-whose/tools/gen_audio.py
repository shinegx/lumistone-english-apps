# -*- coding: utf-8 -*-
"""Generate all TTS clips for Super Minds 2 Unit 6 app with Kokoro (af_heart)."""
import json, os, subprocess, sys
import soundfile as sf
from kokoro_onnx import Kokoro

APP = os.path.expanduser("~/workspace/lumistone-apps/unit6-whose")
OUT = os.path.join(APP, "assets/audio")
os.makedirs(OUT, exist_ok=True)
MODELS = os.path.expanduser("~/workspace/sm2_demo/models")
kokoro = Kokoro(os.path.join(MODELS, "kokoro-v1.0.onnx"),
                os.path.join(MODELS, "voices-v1.0.bin"))
VOICE = "af_heart"
SPEED = 0.85  # gentle pace for Grade 3

CLIPS = {}
# --- single words ---
WORDS = {
    "bed": "bed", "lamp": "lamp", "wardrobe": "wardrobe", "desk": "desk",
    "chair": "chair", "book": "book", "bag": "bag", "clock": "clock",
    "mirror": "mirror", "toybox": "toy box", "bedside": "bedside table",
    "ball": "ball", "bottle": "bottle", "cup": "cup", "key": "key",
    "spoon": "spoon", "toycar": "toy car", "window": "window",
    "bookshelf": "bookshelf", "poster": "poster",
    "wood": "wood", "metal": "metal", "plastic": "plastic",
    "glass": "glass", "paper": "paper",
    "whose": "whose", "is": "is", "this": "this", "it": "it",
    "hers": "hers", "his": "his", "yes": "yes", "no": "no",
    "isnt": "isn't", "your": "your", "what": "what", "made": "made",
    "of": "of", "mine": "mine", "yours": "yours",
}
for k, v in WORDS.items():
    CLIPS[f"w_{k}"] = v

CLIPS.update({
    # --- title / modes / feedback ---
    "title": "Super Minds 2, Unit 6. Whose is it?",
    "mode_detective": "Whose Detective. Find the owner!",
    "mode_sort": "Materials Sort. Tap the right material!",
    "mode_builder": "Sentence Builder. Build the sentence!",
    "mode_listen": "Listen and Tap. Listen and tap the picture!",
    "fb_great": "Great job!",
    "fb_well": "Well done!",
    "fb_yes": "Yes! That's right!",
    "fb_try": "Try again!",
    "fb_done": "Great job! You did it!",
    # --- questions ---
    "q_whose": "Whose is this?",
    "q_madeof": "What is it made of?",
    # --- detective clues ---
    "c_red": "It is red.",
    "c_round": "It is round.",
    "c_green": "It is green.",
    "c_blue": "It is blue.",
    "c_silver": "It is silver.",
    "c_glass": "It is made of glass.",
    "c_plastic": "It is made of plastic.",
    "c_paper": "It is made of paper.",
    "c_wood": "It is made of wood.",
    "c_metal": "It is made of metal.",
    "c_read": "You read it.",
    "c_eat": "You eat with it.",
    "c_putbooks": "You put books in it.",
    # --- detective answers ---
    "a_tom": "Yes! It's Tom's. It's his.",
    "a_mia": "Yes! It's Mia's. It's hers.",
    "a_ben": "Yes! It's Ben's. It's his.",
    "no_tom": "No, it isn't Tom's. Try again!",
    "no_mia": "No, it isn't Mia's. Try again!",
    "no_ben": "No, it isn't Ben's. Try again!",
    # --- materials sort sentences ---
    "s_chair": "The chair is made of wood.",
    "s_book": "The book is made of paper.",
    "s_key": "The key is made of metal.",
    "s_cup": "The cup is made of glass.",
    "s_bottle": "The bottle is made of plastic.",
    "s_desk": "The desk is made of wood.",
    "s_spoon": "The spoon is made of metal.",
    "s_mirror": "The mirror is made of glass.",
    "s_poster": "The poster is made of paper.",
    "s_toybox": "The toy box is made of plastic.",
    # --- sentence builder ---
    "b_q1": "Whose bag is this?",
    "b_a1": "It is hers.",
    "b_q2": "Whose book is this?",
    "b_a2": "It is his.",
    "b_q3": "Is this your cup?",
    "b_a3": "Yes, it is.",
    "b_q4": "Is this your key?",
    "b_a4": "No, it isn't.",
    "b_a5": "It is made of wood.",
    "b_a6": "It is made of glass.",
    # --- listen & tap ---
    "l_clockq": "Is this your clock?",
    "y_bed": "Yes! It's a bed.",
    "y_mirror": "Yes! It's a mirror.",
    "y_wardrobe": "Yes! It's a wardrobe.",
    "y_lamp": "Yes! It's a lamp.",
    "y_chair": "Yes! The chair is made of wood.",
    "y_bag": "Yes! It's a bag.",
    "y_mirror_s": "Yes! The mirror is made of glass.",
    "y_clock": "Yes! It's a clock.",
})

only = sys.argv[1:] or None
done = 0
for cid, text in CLIPS.items():
    if only and cid not in only:
        continue
    mp3 = os.path.join(OUT, cid + ".mp3")
    if os.path.exists(mp3) and os.path.getsize(mp3) > 1000:
        continue
    samples, sr = kokoro.create(text, voice=VOICE, speed=SPEED, lang="en-us")
    wav = os.path.join(OUT, cid + ".wav")
    sf.write(wav, samples, sr)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", wav, "-ar", "24000", "-ac", "1",
                    "-b:a", "48k", mp3], check=True)
    os.remove(wav)
    done += 1
    print("done", cid, os.path.getsize(mp3), flush=True)
with open(os.path.join(OUT, "manifest.json"), "w") as f:
    json.dump(CLIPS, f, indent=1, ensure_ascii=False)
print("TOTAL clips:", len(CLIPS), "generated now:", done)
