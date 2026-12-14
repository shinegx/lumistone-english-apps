# -*- coding: utf-8 -*-
"""Batch transcription verification for SM2 Unit 9 clips.

Per-clip whisper-medium calls are prohibitively slow when sibling agents
share the CPU (each short clip still costs a 30s mel window). This joins
all clips with 1.2s silence separators into one stream, transcribes once
with word timestamps and condition_on_previous_text=False (no decoder
context carried between clips), then assigns heard words back to each
clip interval. Every clip is still checked word-for-word against its
intended text + duration sanity. Fails and isolated homophones are then
re-checked individually with verify_audio.py.
"""
import json, os, re, subprocess, sys, tempfile, wave
import numpy as np

APP = os.path.expanduser("~/workspace/lumistone-apps/sm2/unit9-holiday-plans")
AUDIO = os.path.join(APP, "assets/audio")
CLIPS = json.load(open(os.path.join(AUDIO, "manifest.json")))
METRICS = json.load(open(os.path.join(APP, "tools/noise_metrics.json")))
SIL = 1.2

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

ids = list(CLIPS)
# decode each clip with PyAV to 16k mono float, join with silence in numpy
import av
def decode16k(path):
    container = av.open(path)
    stream = container.streams.audio[0]
    resampler = av.AudioResampler(format="s16", layout="mono", rate=16000)
    chunks = []
    for frame in container.decode(stream):
        for out in resampler.resample(frame):
            chunks.append(out.to_ndarray().reshape(-1))
    for out in resampler.resample(None):
        chunks.append(out.to_ndarray().reshape(-1))
    container.close()
    if not chunks:
        return np.zeros(0, dtype=np.float32)
    return np.concatenate(chunks).astype(np.float32) / 32768.0

out_path = os.path.join(APP, "tools/audio_verification.json")
prev = json.load(open(out_path)) if os.path.exists(out_path) else {}
results = dict(prev)
todo = [cid for cid in ids
        if not (cid in prev and prev[cid].get("method") in ("individual", "batch"))]
print("todo", len(todo), "already", len(ids) - len(todo), flush=True)

from faster_whisper import WhisperModel
model = WhisperModel(os.path.expanduser("~/workspace/models/whisper-medium"),
                     device="cpu", compute_type="int8", cpu_threads=2)
silence = np.zeros(int(SIL * 16000), dtype=np.float32)
CHUNK = 36
for ci in range(0, len(todo), CHUNK):
    chunk = todo[ci:ci + CHUNK]
    parts, intervals, t = [], [], 0.0
    for cid in chunk:
        x = decode16k(os.path.join(AUDIO, cid + ".mp3"))
        intervals.append((cid, t, t + len(x) / 16000))
        t += len(x) / 16000 + SIL
        parts.append(x); parts.append(silence)
    audio = np.concatenate(parts)
    print(f"chunk {ci // CHUNK} clips {len(chunk)} seconds {len(audio)/16000:.0f}",
          flush=True)
    segments, _ = model.transcribe(audio, language="en", beam_size=1,
                                   vad_filter=False, word_timestamps=True,
                                   condition_on_previous_text=False)
    words = []
    for seg in segments:
        for w in (seg.words or []):
            if w.word.strip():
                words.append((w.start, w.end, w.word))
    for cid, start, end in intervals:
        heard_words = [w for (ws, we, w) in words
                       if start - 0.3 <= (ws + we) / 2 < end + SIL / 2]
        heard = re.sub(r"\s+", " ", "".join(heard_words).strip())
        text = CLIPS[cid]
        dur = METRICS[cid]["duration"]
        dur_ok = dur >= 0.3 + len(text.split()) * 0.22
        match = (norm(heard) == norm(text)
                 or norm(heard).replace(" ", "") == norm(text).replace(" ", ""))
        entry = {"intended": text, "heard": heard, "duration": round(dur, 2),
                 "duration_ok": dur_ok, "pass": bool(match and dur_ok),
                 "method": "batch"}
        results[cid] = entry
        print(("PASS" if entry["pass"] else "FAIL"), cid,
              "| intended:", text, "| heard:", heard, flush=True)
    json.dump(results, open(out_path, "w"), indent=1, ensure_ascii=False)
    print("checkpoint", len(results), flush=True)

fails = [k for k, v in results.items() if not v["pass"]]
print("TOTAL", len(results), "PASS", len(results) - len(fails),
      "FAIL", len(fails), fails)
