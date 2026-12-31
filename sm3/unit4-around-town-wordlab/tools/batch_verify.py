# -*- coding: utf-8 -*-
"""Batch Whisper verification: concatenate every clip with 0.8s silence
gaps, transcribe once with word timestamps (whisper-medium, en), assign
words to clips by midpoint, and compare each clip's heard text against its
intended text with the same normalisation as verify_audio.py. Clips that
fail in batch are re-checked individually with verify_audio.py (per-clip
Whisper) before any adjudication. Writes tools/audio_verification.json
in the same format; existing per-clip entries are preserved and marked
method=per-clip, batch entries method=batch."""
import json, os, re, subprocess, sys, tempfile, wave
import numpy as np

APP = os.path.expanduser("~/workspace/lumistone-apps/sm3/unit4-around-town")
AUDIO = os.path.join(APP, "assets/audio")
CLIPS = json.load(open(os.path.join(AUDIO, "manifest.json")))
SPOKEN = {"zq_7": "Which word has the A R sound?"}
GAP = 0.8
SR = 16000

def norm(s):
    s = s.lower().replace("’", "'")
    s = re.sub(r"[^a-z0-9' ]", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    s = s.replace("it is", "it's").replace("that is right", "that's right")
    s = s.replace("do not", "don't").replace("does not", "doesn't")
    s = s.replace("can not", "cannot").replace("i am", "i'm")
    s = s.replace("mom", "mum")
    s = s.replace("center", "centre").replace("cafe", "caf")
    s = re.sub(r"\btire\b", "tyre", s)
    s = s.replace("i would", "i'd")
    s = s.replace("is not", "isn't").replace("are not", "aren't")
    s = s.replace("did not", "didn't").replace("what is", "what's")
    for d, w in [("0", "zero"), ("1", "one"), ("2", "two"), ("3", "three"),
                 ("4", "four"), ("5", "five"), ("6", "six"), ("7", "seven"),
                 ("8", "eight"), ("9", "nine")]:
        s = re.sub(r"\b" + d + r"\b", w, s)
    for name, letter in [("bee", "b"), ("see", "c"), ("dee", "d"), ("gee", "g"),
                         ("eye", "i"), ("jay", "j"), ("kay", "k"), ("queue", "q"),
                         ("are", "r"), ("tee", "t"), ("you", "u"), ("why", "y")]:
        s = s.replace("letter " + name, "letter " + letter)
    return s

def decode16k(path):
    out = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ar", str(SR),
                          "-ac", "1", "-f", "s16le", "-"],
                         capture_output=True, check=True)
    return np.frombuffer(out.stdout, dtype=np.int16)

def ffprobe(path, entries):
    return subprocess.run(["ffprobe", "-v", "error", "-show_entries", entries,
                           "-of", "csv=p=0", path],
                          capture_output=True, text=True).stdout.strip()

only = sys.argv[1:] or None
ids = [c for c in CLIPS if not only or c in only]
_out0 = os.path.join(APP, "tools/audio_verification.json")
if not only and os.path.exists(_out0):
    _prev0 = json.load(open(_out0))
    ids = [c for c in ids if c not in _prev0]
    print("resume: skipping recorded clips, remaining", len(ids), flush=True)
from faster_whisper import WhisperModel
model = WhisperModel(os.path.expanduser("~/workspace/models/whisper-medium"),
                     device="cpu", compute_type="int8", cpu_threads=1)
out_path = os.path.join(APP, "tools/audio_verification.json")
prev = json.load(open(out_path)) if os.path.exists(out_path) else {}
prev.pop("_summary", None)

def save():
    entries = {k: v for k, v in prev.items() if not k.startswith("_")}
    fails = [k for k, v in entries.items() if not v["pass"]]
    prev["_summary"] = {"total": len(entries),
                        "pass": len(entries) - len(fails),
                        "fail": len(fails), "fails": fails,
                        "adjudicated": sorted(k for k, v in entries.items()
                                               if "adjudicated" in v)}
    json.dump(prev, open(out_path, "w"), indent=1, ensure_ascii=False)
    return entries, fails

# transcribe in chunks of 20 clips, saving after each chunk (OOM-safe resume)
CHUNK = 5
for ci in range(0, len(ids), CHUNK):
    chunk = ids[ci:ci + CHUNK]
    parts, bounds, cursor = [], {}, 0.0
    gap = np.zeros(int(SR * GAP), dtype=np.int16)
    for cid in chunk:
        x = decode16k(os.path.join(AUDIO, cid + ".mp3"))
        bounds[cid] = (cursor, cursor + len(x) / SR)
        parts.append(x); parts.append(gap)
        cursor += len(x) / SR + GAP
    audio = np.concatenate(parts).astype(np.float32) / 32768.0
    print("chunk", ci // CHUNK + 1, "clips", len(chunk),
          "joined seconds", round(len(audio) / SR, 1), flush=True)
    segments, _ = model.transcribe(audio, language="en", beam_size=1,
                                   vad_filter=False, word_timestamps=True)
    words = []
    for seg in segments:
        for w in seg.words or []:
            words.append(((w.start + w.end) / 2, w.word.strip()))
    del audio, parts
    for cid in chunk:
        start, end = bounds[cid]
        heard = " ".join(w for mid, w in words
                         if start - 0.25 <= mid <= end + 0.25)
        text = SPOKEN.get(cid, CLIPS[cid])
        path = os.path.join(AUDIO, cid + ".mp3")
        dur = float(ffprobe(path, "format=duration") or 0)
        dur_ok = dur >= 0.3 + len(text.split()) * 0.22
        match = norm(heard) == norm(text) or \
            norm(heard).replace(" ", "") == norm(text).replace(" ", "")
        br = ffprobe(path, "stream=bit_rate")
        entry = {"intended": text, "heard": heard, "duration": round(dur, 2),
                 "duration_ok": dur_ok,
                 "bitrate_kbps": round(int(br) / 1000) if br.isdigit() else None,
                 "pass": bool(match and dur_ok), "method": "batch"}
        if cid in SPOKEN:
            entry["displayed"] = CLIPS[cid]
        old = prev.get(cid)
        if old and old.get("pass") and old.get("method") != "batch":
            old.setdefault("method", "per-clip")
            continue
        prev[cid] = entry
        print(("PASS" if entry["pass"] else "FAIL"), cid,
              "| intended:", text, "| heard:", heard, flush=True)
    del words
    save()
    print("chunk done + saved", ci // CHUNK + 1, flush=True)

entries, fails = save()
print("TOTAL", len(entries), "PASS", len(entries) - len(fails),
      "FAIL", len(fails), fails)
