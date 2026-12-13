# -*- coding: utf-8 -*-
"""Whisper-verify re-record variants in /tmp/u8variants (shardable).
Usage: verify_variants.py <shard> <nshards>. Writes results_<shard>.json.
Match rule identical to verify_audio.py norm()."""
import json, os, re, subprocess, sys, tempfile, wave
import numpy as np
from faster_whisper import WhisperModel

OUT = "/tmp/u8variants"
index = json.load(open(os.path.join(OUT, "index.json")))
shard, nsh = int(sys.argv[1]), int(sys.argv[2])
mine = index[shard::nsh]

def norm(s):
    s = s.lower().replace("’", "'")
    s = s.replace("i.t.", "it").replace("p.e.", "pe")
    s = re.sub(r"[^a-z0-9' ]", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    s = s.replace("it is", "it's").replace("that is right", "that's right")
    s = s.replace("do not", "don't").replace("does not", "doesn't")
    s = s.replace("can not", "cannot")
    s = s.replace("i am", "i'm")
    s = s.replace("mom", "mum")
    s = re.sub(r"\btire\b", "tyre", s)
    s = s.replace("i would", "i'd")
    return s

model = WhisperModel(os.path.expanduser("~/workspace/models/whisper-medium"),
                     device="cpu", compute_type="int8")

def transcribe(path):
    with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as tf:
        wav_path = tf.name
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", path, "-ar", "16000",
                    "-ac", "1", wav_path], check=True)
    with wave.open(wav_path) as wf:
        frames = wf.readframes(wf.getnframes())
    os.unlink(wav_path)
    audio = np.frombuffer(frames, dtype=np.int16).astype(np.float32) / 32768.0
    segments, _ = model.transcribe(audio, language="en", beam_size=1,
                                   vad_filter=False)
    return " ".join(seg.text for seg in segments).strip()

results = []
for v in mine:
    heard = transcribe(os.path.join(OUT, v["file"]))
    match = norm(heard) == norm(v["intended"]) or \
        norm(heard).replace(" ", "") == norm(v["intended"]).replace(" ", "")
    r = dict(v, heard=heard, match=bool(match))
    results.append(r)
    print(("PASS" if match else "FAIL"), v["file"], repr(v["intended"]),
          "tts", repr(v["tts_text"]), v["speed"], "| heard:", heard, flush=True)
json.dump(results, open(os.path.join(OUT, f"results_{shard}.json"), "w"),
          indent=1, ensure_ascii=False)
print("shard", shard, "pass", sum(r["match"] for r in results), "/", len(results))
