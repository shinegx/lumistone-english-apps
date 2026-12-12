# -*- coding: utf-8 -*-
"""Whisper-verify + duration/completeness check for every RE2 Unit 2A clip.
Uses faster-whisper (whisper-small; medium was ~1 clip/min under parallel-unit CPU contention — fails get medium re-check, see report) via ~/workspace/.venv-whisper, loading the
model ONCE for all clips (1B template reloaded per clip via transcribe_chunks;
same model/venv, batch loading only). Re-execs itself with the venv python.
Passing clips cached in audio_verification.json; pass clip ids to force."""
import json, os, re, subprocess, sys

VENV_PY = os.path.expanduser("~/workspace/.venv-whisper/bin/python")
if ".venv-whisper" not in sys.prefix:
    os.execv(VENV_PY, [VENV_PY, os.path.abspath(__file__)] + sys.argv[1:])

APP = os.path.expanduser("~/workspace/lumistone-apps/re2/unit2a")
AUDIO = os.path.join(APP, "assets/audio")
CLIPS = json.load(open(os.path.join(AUDIO, "manifest.json")))

NUMMAP = [("25", "twenty five"), ("13", "thirteen"), ("30", "thirty"), ("2a", "2 a")]

def norm(s, cid=""):
    s = s.lower().replace("\u2019", "'").replace("\u201c", "").replace("\u201d", "")
    s = re.sub(r"[^a-z0-9' ]", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    for a, b in NUMMAP:
        s = s.replace(a, b)
    s = s.replace("-", " ")
    s = re.sub(r"\s+", " ", s).strip()
    s = s.replace("light hearted", "lighthearted")  # whisper hyphenates
    s = s.replace("it is", "it's").replace("that is right", "that's right")
    if cid.startswith("w_"):
        s = re.sub(r"^(a|an|i|the) ", "", s)
    return s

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
todo = [cid for cid in CLIPS
        if (not only or cid in only) and not (not only and prev.get(cid, {}).get("pass"))]
print("todo", len(todo), "cached-pass", len(CLIPS) - len(todo), flush=True)

model = None
np = None
if todo:
    import numpy as np
    from faster_whisper import WhisperModel
    model = WhisperModel(os.path.expanduser("~/workspace/models/whisper-small"),
                         device="cpu", compute_type="int8", cpu_threads=2,
                         num_workers=1, local_files_only=True)

def transcribe(path):
    # ffmpeg-decode to 16k mono PCM (faster-whisper's PyAV path is broken here)
    pcm = subprocess.run(["/usr/bin/ffmpeg", "-nostdin", "-v", "error", "-threads", "1",
                          "-i", path, "-vn", "-ac", "1", "-ar", "16000",
                          "-f", "s16le", "pipe:1"], check=True, capture_output=True).stdout
    audio = np.frombuffer(pcm, dtype="<i2").astype(np.float32) / 32768.0
    segments, _info = model.transcribe(audio, language="en", beam_size=1, condition_on_previous_text=False)
    return " ".join(seg.text.strip() for seg in segments).strip()

for cid in todo:
    text = CLIPS[cid]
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
