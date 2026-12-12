# -*- coding: utf-8 -*-
"""Generate TTS clips for RE2 Unit 3A app (Kokoro af_heart, padded).
Spoken forms for years/DNA/parentheses; app displays printed forms."""
import json, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import soundfile as sf
from kokoro_onnx import Kokoro
from build_app import WORDS, EXAMPLES

APP = os.path.expanduser("~/workspace/lumistone-apps/re2/unit3a")
OUT = os.path.join(APP, "assets/audio")
os.makedirs(OUT, exist_ok=True)
MODELS = os.path.expanduser("~/workspace/sm2_demo/models")
kokoro = Kokoro(os.path.join(MODELS, "kokoro-v1.0.onnx"),
                os.path.join(MODELS, "voices-v1.0.bin"))
VOICE = "af_heart"
SPEED = 0.85

SENT = {
 "a1": "King Tutankhamen was still a teenager when he died around thirteen twenty-two B C.",
 "a2": "He ruled Egypt for ten years, the last king of a powerful family that had ruled the country for centuries.",
 "a3": "After his death, the body of King Tut, as Tutankhamen is usually known today, was placed in a gold-filled tomb.",
 "a4": "There, he lay forgotten until the tomb's discovery in nineteen twenty-two.",
 "a5": "Although we know a lot about his life, the reason for King Tut's death at such a young age has remained a mystery, with murder the most extreme possibility.",
 "a6": "Now, improved X-ray technology and DNA testing are offering new clues into the life and death of the boy-king.",
 "b1": "When British archeologist Howard Carter opened King Tut's tomb, it was full of gold and other amazing items.",
 "b2": "Carter spent months carefully recording the treasures.",
 "b3": "When he and his team attempted to remove King Tut's mummy, they found that it had become attached to its solid gold coffin.",
 "b4": "Unfortunately, they caused a great deal of damage to the mummy while removing it.",
 "c1": "In nineteen sixty-eight, archeologists conducted an examination of King Tut's mummy using simple X-ray technology.",
 "c2": "Three important discoveries led to various theories about his death.",
 "c3": "The X-rays showed that bones in Tut's chest were missing.",
 "c4": "Some guessed the damage was caused by a war injury or an accident.",
 "c5": "There was a small hole in the back of the skull, and pieces of bone inside it, causing many to believe that Tut was killed by a blow to the back of the head.",
 "c6": "Was he murdered by people wanting to take control of Egypt?",
 "c7": "A serious fracture was discovered on Tut's left leg.",
 "c8": "Tut had been hurt a few hours before his death.",
 "c9": "Could an infection from the injury have killed Tut?",
 "d1": "In two thousand five, scientists under the direction of Egyptian archeologist Zahi Hawass used new and more effective X-ray technology to study the mummy.",
 "d2": "They discovered that the damage to Tut's chest was caused by Howard Carter, and the hole in Tut's skull was made when embalmers were preparing the body for burial.",
 "d3": "While this ruled out one theory, that of murder, it still doesn't tell us exactly how he died.",
 "e1": "Then, in two thousand eight, Hawass and his team analyzed Tut's DNA.",
 "e2": "They found that he suffered from flat feet as well as a bone disease.",
 "e3": "This would have made it difficult for him to walk.",
 "e4": "When they analyzed the DNA of the mummies in other tombs nearby, they made some shocking discoveries.",
 "e5": "They found Tut's father and mother, who had similar DNA, were actually brother and sister.",
 "e6": "The DNA they passed on to Tut may have left him highly vulnerable to disease, such as malaria.",
 "e7": "Did an infection that started in his fractured leg, added to the bone disease, cause his death?",
 "e8": "No one knows for sure.",
 "e9": "But Hawass and his team hope they will someday have an answer to this age-old mystery.",
 "f1": "The tomb of Tutankhamen was found hidden in the Valley of the Kings.",
 "f2": "Although some of its outer rooms were robbed in ancient times, the tomb itself was not opened.",
 "f3": "Inside were walls decorated with colorful paintings and nine layers of wood, stone, and gold, protecting the body of the king.",
 "f4": "To reach King Tut's mummy, Carter and his team had to remove four huge boxes, or shrines.",
 "f5": "Each shrine was made from heavy wood and covered with golden pictures of Egyptian gods.",
 "f6": "Carter's team discovered a beautifully painted box called a sarcophagus, carved from a single piece of stone.",
 "f7": "Inside it were three mummy-shaped coffins, one inside the other.",
 "f8": "In the last coffin, made of solid gold, lay the body of the boy-king, his head and shoulders covered in a stunning gold mask.",
}
CLIPS = {f"s_{k}": v for k, v in SENT.items()}
WORD_SPOKEN = {"dna": "DNA", "take_control": "take control of",
               "chest": "my chest", "embalmer": "an embalmer"}  # carrier phrase: isolated word misheard by whisper
WORD_SPEED = {"tomb": 1.0}  # isolated "tomb" @0.85 misheard; @1.0 clear
for k in WORDS:
    CLIPS[f"w_{k}"] = WORD_SPOKEN.get(k, k)
for k, v in EXAMPLES.items():
    CLIPS[f"x_{k}"] = v
CLIPS.update({
 "title": "Reading Explorer 2. Unit 3 A. Was King Tut Murdered?",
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
    sp = WORD_SPEED.get(cid[2:], SPEED) if cid.startswith("w_") else SPEED
    samples, sr = kokoro.create(text, voice=VOICE, speed=sp, lang="en-us")
    wav = os.path.join(OUT, cid + ".wav")
    sf.write(wav, samples, sr)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", wav,
                    "-af", "adelay=180|180,apad=pad_dur=0.25",
                    "-ar", "24000", "-ac", "1", "-b:a", "48k", mp3], check=True)
    os.remove(wav)
    print("done", cid, os.path.getsize(mp3), flush=True)
print("ALL", len(CLIPS), "manifest", len(manifest))
