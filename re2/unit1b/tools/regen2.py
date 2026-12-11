# -*- coding: utf-8 -*-
"""Try TTS variants for stubborn words; keep the first whisper-verified one."""
import os, re, subprocess, tempfile
import soundfile as sf
from kokoro_onnx import Kokoro

APP = os.path.expanduser("~/workspace/lumistone-apps/re2/unit1b")
OUT = os.path.join(APP, "assets/audio")
MODELS = os.path.expanduser("~/workspace/sm2_demo/models")
kokoro = Kokoro(os.path.join(MODELS, "kokoro-v1.0.onnx"),
                os.path.join(MODELS, "voices-v1.0.bin"))

def transcribe(path):
    with tempfile.TemporaryDirectory() as td:
        subprocess.run([os.path.expanduser("~/workspace/.venv-whisper/bin/python"),
                        "/opt/muse/assets/audio/transcribe_chunks.py",
                        "--input", path, "--model", os.path.expanduser("~/workspace/models/whisper-medium"),
                        "--output-dir", td, "--language", "en"],
                       check=True, capture_output=True, text=True)
        txt = open(os.path.join(td, "transcript.txt")).read()
        txt = re.sub(r"\[[^\]]*\]", " ", txt)
        return re.sub(r"[^a-z ]", " ", txt.lower()).strip()

def make(cid, text, speed):
    samples, sr = kokoro.create(text, voice="af_heart", speed=speed, lang="en-us")
    wav = os.path.join(OUT, cid + ".wav")
    sf.write(wav, samples, sr)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", wav,
                    "-af", "adelay=180|180,apad=pad_dur=0.25",
                    "-ar", "24000", "-ac", "1", "-b:a", "48k",
                    os.path.join(OUT, cid + ".mp3")], check=True)
    os.remove(wav)

VARIANTS = {
 "w_species": [("Species.", 0.9), ("species", 0.7), ("Species", 1.0), ("spee-sheez.", 0.85)],
 "w_affect": [("Affect.", 0.9), ("affect", 0.7), ("Affect", 1.0), ("uh-fect.", 0.85)],
 "w_feed": [("Feed.", 0.9), ("feed", 0.7), ("Feed", 1.0), ("feeed.", 0.85)],
}
TARGET = {"w_species": "species", "w_affect": "affect", "w_feed": "feed"}
for cid, variants in VARIANTS.items():
    ok = False
    for text, speed in variants:
        make(cid, text, speed)
        heard = transcribe(os.path.join(OUT, cid + ".mp3"))
        print(cid, repr(text), speed, "->", repr(heard), flush=True)
        if heard.replace("a ", "", 1).strip() == TARGET[cid] or heard == TARGET[cid]:
            print(cid, "OK with", repr(text), speed, flush=True)
            ok = True
            break
    if not ok:
        print(cid, "NO VARIANT PASSED - keeping last", flush=True)
print("done")
