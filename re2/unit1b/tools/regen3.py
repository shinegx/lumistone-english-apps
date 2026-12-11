# -*- coding: utf-8 -*-
"""Rebuild p_a by concatenating per-sentence synthesis @0.80 (Kokoro dropped
'terrible' in whole-paragraph synthesis). Also try phoneme-input for w_affect."""
import os, re, subprocess, tempfile
import soundfile as sf
from kokoro_onnx import Kokoro

APP = os.path.expanduser("~/workspace/lumistone-apps/re2/unit1b")
OUT = os.path.join(APP, "assets/audio")
MODELS = os.path.expanduser("~/workspace/sm2_demo/models")
kokoro = Kokoro(os.path.join(MODELS, "kokoro-v1.0.onnx"),
                os.path.join(MODELS, "voices-v1.0.bin"))

SENTS_A = [
 "In eighteen forty-five, a deadly disease struck the farms of Ireland, killing all the Lumper potato plants.",
 "The death of a single crop species might not seem so important.",
 "But in Ireland, in eighteen forty-five, people depended almost solely on the potato for food.",
 "The death of one species caused a terrible famine.",
 "Now, some scientists are worried that such a famine could happen again, but on a much wider scale.",
]
wavs = []
for i, s in enumerate(SENTS_A):
    samples, sr = kokoro.create(s, voice="af_heart", speed=0.80, lang="en-us")
    w = os.path.join(OUT, f"_pa{i}.wav")
    sf.write(w, samples, sr)
    wavs.append(w)
# silence gap 0.3s
gap = os.path.join(OUT, "_gap.wav")
subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i",
                "anullsrc=r=24000:cl=mono", "-t", "0.3", gap], check=True)
lst = os.path.join(OUT, "_concat.txt")
with open(lst, "w") as f:
    for i, w in enumerate(wavs):
        f.write(f"file '{w}'\n")
        if i < len(wavs) - 1:
            f.write(f"file '{gap}'\n")
subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0",
                "-i", lst, "-af", "adelay=180|180,apad=pad_dur=0.25",
                "-ar", "24000", "-ac", "1", "-b:a", "48k",
                os.path.join(OUT, "p_a.mp3")], check=True)
for w in wavs + [gap, lst]:
    os.remove(w)
print("p_a rebuilt", os.path.getsize(os.path.join(OUT, "p_a.mp3")), flush=True)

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

# w_affect via phoneme input (verb stress: uh-FEKT with clear schwa onset)
try:
    samples, sr = kokoro.create("əfˈɛkt", voice="af_heart", speed=0.85, lang="en-us", is_phonemes=True)
    wav = os.path.join(OUT, "w_affect.wav")
    sf.write(wav, samples, sr)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", wav,
                    "-af", "adelay=180|180,apad=pad_dur=0.25",
                    "-ar", "24000", "-ac", "1", "-b:a", "48k",
                    os.path.join(OUT, "w_affect.mp3")], check=True)
    os.remove(wav)
    print("w_affect phoneme ->", repr(transcribe(os.path.join(OUT, "w_affect.mp3"))), flush=True)
except Exception as e:
    print("phoneme mode failed:", e, flush=True)
print("done")
