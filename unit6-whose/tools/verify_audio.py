# -*- coding: utf-8 -*-
"""Whisper-verify every TTS clip of the Unit 6 app against intended text."""
import json, os, re, subprocess, sys, tempfile

APP = os.path.expanduser("~/workspace/lumistone-apps/unit6-whose")
AUDIO = os.path.join(APP, "assets/audio")
CLIPS = json.load(open(os.path.join(AUDIO, "manifest.json")))

def norm(s):
    s = s.lower().replace("’", "'")
    s = re.sub(r"[^a-z0-9' ]", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    s = s.replace("it is", "it's").replace("that is right", "that's right")
    s = s.replace("is not", "isn't")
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

only = sys.argv[1:] or None
results = {}
for cid, text in CLIPS.items():
    if only and cid not in only:
        continue
    heard = transcribe(os.path.join(AUDIO, cid + ".mp3"))
    ok = norm(heard) == norm(text)
    results[cid] = {"intended": text, "heard": heard, "pass": ok}
    print(("PASS" if ok else "FAIL"), cid, "| intended:", text, "| heard:", heard, flush=True)

out = os.path.join(APP, "tools/audio_verification.json")
prev = json.load(open(out)) if os.path.exists(out) else {}
prev.update(results)
json.dump(prev, open(out, "w"), indent=1, ensure_ascii=False)
fails = [k for k, v in prev.items() if not v["pass"]]
print("TOTAL", len(prev), "PASS", len(prev) - len(fails), "FAIL", len(fails), fails)
