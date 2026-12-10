# -*- coding: utf-8 -*-
"""Whisper-verify + duration/completeness check for every RE2 Unit 1A clip."""
import json, os, re, subprocess, sys, tempfile

APP = os.path.expanduser("~/workspace/lumistone-apps/re2/unit1a")
AUDIO = os.path.join(APP, "assets/audio")
CLIPS = json.load(open(os.path.join(AUDIO, "manifest.json")))

def norm(s):
    s = s.lower().replace("\u2019", "'").replace("\u201c", "").replace("\u201d", "")
    s = re.sub(r"[^a-z0-9' ]", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    s = s.replace("it is", "it's").replace("that is right", "that's right")
    s = s.replace("one third", "one-third").replace("347", "347")
    return s

def transcribe(path):
    with tempfile.TemporaryDirectory() as td:
        subprocess.run([os.path.expanduser("~/workspace/.venv-whisper/bin/python"),
                        "/opt/muse/assets/audio/transcribe_chunks.py",
                        "--input", path, "--model", os.path.expanduser("~/workspace/models/whisper-medium"),
                        "--output-dir", td, "--language", "en"],
                       check=True, capture_output=True, text=True)
        txt = open(os.path.join(td, "transcript.txt")).read()
        txt = re.sub(r"\[[^\]]*\]", " ", txt)
        return txt.strip()

def duration(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                          "-of", "csv=p=0", path], capture_output=True, text=True)
    return float(out.stdout.strip())

def min_duration(cid, text):
    words = len(text.split())
    if cid.startswith("w_"):
        return 0.55  # single word fully articulated + padding
    if cid.startswith("p_"):
        return words * 0.28
    return max(0.9, words * 0.24)

only = sys.argv[1:] or None
results = {}
for cid, text in CLIPS.items():
    if only and cid not in only:
        continue
    path = os.path.join(AUDIO, cid + ".mp3")
    if not os.path.exists(path):
        results[cid] = {"intended": text, "heard": "", "pass": False, "duration": 0, "dur_ok": False, "missing": True}
        print("MISSING", cid, flush=True); continue
    heard = transcribe(path)
    dur = duration(path)
    dur_ok = dur >= min_duration(cid, text)
    ok = norm(heard) == norm(text) and dur_ok
    results[cid] = {"intended": text, "heard": heard, "pass": ok,
                    "duration": round(dur, 2), "dur_ok": dur_ok,
                    "min_duration": round(min_duration(cid, text), 2)}
    print(("PASS" if ok else "FAIL"), cid, f"{dur:.2f}s", "| intended:", text[:60], "| heard:", heard[:60], flush=True)

out = os.path.join(APP, "tools/audio_verification.json")
prev = json.load(open(out)) if os.path.exists(out) else {}
prev.update(results)
json.dump(prev, open(out, "w"), indent=1, ensure_ascii=False)
fails = [k for k, v in prev.items() if not v["pass"]]
print("TOTAL", len(prev), "PASS", len(prev) - len(fails), "FAIL", len(fails), fails)
