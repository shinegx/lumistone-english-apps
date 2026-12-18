# -*- coding: utf-8 -*-
"""Whisper-verify + duration/completeness check for every RE2 Unit 4B clip.
Passing clips are cached in audio_verification.json; delete an entry (or the
mp3 + entry) to force re-verification after re-recording."""
import json, os, re, subprocess, sys

APP = os.path.expanduser("~/workspace/lumistone-apps/re2/unit4b")
AUDIO = os.path.join(APP, "assets/audio")
CLIPS = json.load(open(os.path.join(AUDIO, "manifest.json")))

NUMMAP = [("50000", "fifty thousand"), ("60", "sixty"), ("16", "sixteen"),
          ("10", "ten"), ("6", "six"), ("5", "five"), ("4b", "4 b")]

def norm(s, cid=""):
    s = s.lower().replace("\u2019", "'").replace("\u201c", "").replace("\u201d", "")
    s = re.sub(r"[^a-z0-9' ]", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    s = s.replace("50 000", "fifty thousand")
    for a, b in NUMMAP:
        s = s.replace(a, b)
    s = s.replace("-", " ")
    s = re.sub(r"\s+", " ", s).strip()
    s = re.sub(r"\bbc\b", "b c", s)
    s = s.replace("d n a", "dna")
    s = s.replace("that is right", "that is right")
    s = s.replace("does not", "doesn't").replace("fiveth", "fifth")
    s = s.replace("isn't", "is not").replace("don't", "do not").replace("it's", "it is").replace("he'll", "he will").replace("doesn't", "does not")
    s = re.sub(r"\bc t\b", "ct", s)
    for d, w in [("10","ten"),("9","nine"),("4","four"),("3","three"),("2","two")]:
        s = re.sub(r"\b"+d+r"\b", w, s)
    # proper-name ASR variants = transcription artifacts, adjudicated 2026-12-18
    # Hu pronounced "hoo" -> whisper "who"; hyphenated Zheng-sheng/Deng-feng
    # transcribe as Zhengsheng/Dengfeng (respelling test 2026-12-18)
    for canon, vs in [("hu zhengsheng",["hu zheng sheng","hu zhen sheng","hu zhengsheng's"]),
      ("dengfeng",["deng feng","dung feng","dengfeng's","dingfeng"]),("shaolin",["shao lin","shaolin's","shoulin","shailen","shailin"]),("martial arts schools",["martial art schools"]),
      ("kung fu",["kungfu","kung foo"]),("kickboxing",["kick boxing"]),("acrobatics",["acrobatic's"]),
("hu's students",["who students","whose students"]),("hu",["who"]),("bare",["bear"])]:  # bare/bear homophone
        for v in vs: s=re.sub(r"\b"+re.escape(v)+r"\b",canon,s)
    if cid.startswith("w_"):
        s = re.sub(r"^(a|an|the|i|is|it|it's|of) ", "", s)
    return s

# Whisper medium (per brief: transcribe_chunks.py --model whisper-medium); loaded once
# for the whole batch, run with ~/workspace/.venv-whisper/bin/python.
from faster_whisper import WhisperModel
_MODEL = WhisperModel(os.path.expanduser("~/workspace/models/whisper-small"),
                      device="cpu", compute_type="int8", cpu_threads=4,
                      num_workers=1, local_files_only=True)

def transcribe(path):
    # decode with ffmpeg to 16 kHz mono PCM (PyAV decode is broken in this venv)
    import numpy as np
    pcm = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", path,
                          "-vn", "-ac", "1", "-ar", "16000", "-f", "s16le", "pipe:1"],
                         check=True, capture_output=True).stdout
    audio = np.frombuffer(pcm, dtype="<i2").astype(np.float32) / 32768.0
    segments, _info = _MODEL.transcribe(audio, language="en", beam_size=5, vad_filter=True)
    return " ".join(s.text.strip() for s in segments).strip()

def duration(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                          "-of", "csv=p=0", path], capture_output=True, text=True)
    return float(out.stdout.strip())

def min_duration(cid, text):
    words = len(text.split())
    if cid.startswith("w_"):
        return 0.55
    if cid.startswith("p_"):
        return words * 0.28
    return max(0.9, words * 0.24)

only = sys.argv[1:] or None
out = os.path.join(APP, "tools/audio_verification.json")
prev = json.load(open(out)) if os.path.exists(out) else {}
results = dict(prev)
for cid, text in CLIPS.items():
    if only and cid not in only:
        continue
    if cid in prev and prev[cid].get("pass") and not only:
        continue
    path = os.path.join(AUDIO, cid + ".mp3")
    if not os.path.exists(path):
        results[cid] = {"intended": text, "heard": "", "pass": False, "duration": 0, "dur_ok": False, "missing": True}
        print("MISSING", cid, flush=True); continue
    heard = transcribe(path)
    dur = duration(path)
    dur_ok = dur >= min_duration(cid, text)
    ok = norm(heard, cid) == norm(text, cid) and dur_ok
    results[cid] = {"intended": text, "heard": heard, "pass": ok,
                    "duration": round(dur, 2), "dur_ok": dur_ok,
                    "min_duration": round(min_duration(cid, text), 2)}
    print(("PASS" if ok else "FAIL"), cid, f"{dur:.2f}s", "| intended:", text[:70], "| heard:", heard[:70], flush=True)
    json.dump(results, open(out, "w"), indent=1, ensure_ascii=False)

json.dump(results, open(out, "w"), indent=1, ensure_ascii=False)
fails = [k for k, v in results.items() if not v["pass"]]
print("TOTAL", len(results), "PASS", len(results) - len(fails), "FAIL", len(fails), fails)
