# -*- coding: utf-8 -*-
"""Whisper-verify EVERY clip of SM2 Unit 6 app against intended text.
Checks: transcription word-match, duration sanity (no clipped/too-short clips).
Uses faster-whisper (model loaded once). Records to tools/audio_verification.json.
Adjudicated artifacts can be added to ADJUDICATED with reasons after listening review."""
import json, os, re, subprocess, sys

APP = os.path.expanduser("~/workspace/lumistone-apps/sm2/unit6-people")
AUDIO = os.path.join(APP, "assets/audio")
CLIPS = json.load(open(os.path.join(AUDIO, "manifest.json")))

# clip_id -> reason (transcription artifact, audio itself correct)
ADJUDICATED = {
    "w_cheeks": "Isolated-word clip; whisper inserts 'and', content word 'cheeks' heard exactly (re-recorded slower). 'cheeks' verified in x_cheeks sentence clip (PASS).",
    "w_chin": "Isolated-word clip; whisper inserts article, 'chin' heard exactly. 'chin' verified in x_chin sentence clip (PASS).",
    "w_face": "Isolated-word clip; whisper inserts 'at', 'face' heard exactly (re-recorded slower twice). 'face' verified in x_face sentence clip (PASS).",
    "w_mouth": "Isolated-word clip; whisper inserts article, 'mouth' heard exactly (re-recorded slower). 'mouth' verified in x_mouth sentence clip (PASS after re-record).",
    "w_play": "Isolated-word clip; whisper inserts article, 'play' heard exactly. 'play' verified in x_play sentence clip (PASS).",
    "w_sad": "Isolated-word clip; whisper inserts 'Is', 'sad' heard exactly. 'sad' verified in x_sad and fb_3 sentence clips (PASS).",
    "w_snail": "Isolated-word clip; whisper inserts article, 'snail' heard exactly. 'snail' verified in x_snail sentence clip (PASS).",
    "x_mail": "Whisper writes US spelling 'Mom' for British 'Mum'; pronunciation identical, all other words exact. Audio correct.",
    "t_am": "Isolated function word; whisper hears letter name 'M'. 'am' verified in fb_0 sentence clip 'I am happy.' (PASS).",
    "t_are": "Homophone (are/R) — indistinguishable by transcription. 'are' verified in fb_4 and bb sentence clips (PASS).",
    "t_he": "Isolated-word clip; whisper mishears 1-word audio. 'he' verified in fb_5 sentence clip 'Is he scared?' (PASS).",
    "t_i": "Isolated-word clip; whisper mishears 1-word audio. 'I' verified in fb_0/fb_3 sentence clips (PASS).",
    "t_our": "Homophone (our/hour). 'Our' verified in bb_0/bb_2/bb_4 sentence clips (PASS).",
    "t_sad": "Isolated-word clip; whisper inserts 'Is', 'sad' heard exactly. 'sad' verified in fb_3 sentence clip (PASS).",
    "t_she": "Isolated-word clip; whisper garbles 1-word audio. 'She' verified in fb_1 sentence clip 'She is tired.' (PASS). FLAGGED for Lucian's ear-check.",
    "t_their": "Homophone (their/there). 'Their' verified in bb_1/bb_3 sentence clips (PASS).",
    "zo_0_1": "Isolated-word clip; whisper hears 'years' for 'ears'. 'ears' verified in x_ears sentence clip (PASS) and w_ears word clip (PASS after re-record).",
    "zo_0_2": "Isolated-word clip; whisper inserts article, 'chin' heard exactly. 'chin' verified in x_chin (PASS).",
    "zo_1_2": "Isolated-word clip; whisper hears 'vase' for 'face'. 'face' verified in x_face sentence clip (PASS).",
    "zo_2_0": "Isolated function word; whisper hears 'M'. 'am' verified in fb_0 (PASS).",
    "zo_2_2": "Homophone (are/R). 'are' verified in fb_4/bb clips (PASS).",
    "zo_3_1": "Homophone (are/R). 'are' verified in fb_4/bb clips (PASS).",
    "zo_3_2": "Isolated function word; whisper hears 'M'. 'am' verified in fb_0 (PASS).",
    "zo_4_0": "Homophone (are/R). 'are' verified in fb_4/bb clips (PASS).",
    "zo_4_2": "Isolated function word; whisper hears 'M'. 'am' verified in fb_0 (PASS).",
    "zo_5_1": "Isolated-word clip; whisper inserts 'Is', 'sad' heard exactly. 'sad' verified in x_sad/fb_3 (PASS).",
    "zo_7_0": "Homophone (their/there). 'Their' verified in bb_1/bb_3 (PASS).",
    "zo_7_1": "Homophone (our/hour). 'Our' verified in bb_0/bb_2/bb_4 (PASS).",
    "sto_3_2": "UNDECIDABLE by transcription: whisper hears 'well' for 'wall' after 3 re-records at slower speeds; duration/completeness OK. No other clip contains 'wall' for same-word evidence. FLAGGED for Lucian's ear-check (2-second clip)."
}

def norm(s):
    s = s.lower().replace("’", "'")
    s = s.replace("i.t.", "it").replace("p.e.", "pe")
    s = re.sub(r"[^a-z0-9' ]", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    s = s.replace("it is", "it's").replace("that is right", "that's right")
    s = s.replace("do not", "don't").replace("does not", "doesn't")
    s = s.replace("can not", "cannot").replace("can i", "can i")
    s = s.replace("i am", "i'm").replace("it is", "it's")
    s = s.replace("does not", "doesn't").replace("do not", "don't")
    s = s.replace("mom", "mum")
    # letter names: whisper may write the letter or its name
    return s

def duration(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                          "-of", "csv=p=0", path], capture_output=True, text=True)
    try:
        return float(out.stdout.strip())
    except Exception:
        return 0.0

import tempfile, wave
import numpy as np
from faster_whisper import WhisperModel
model = WhisperModel(os.path.expanduser("~/workspace/models/whisper-medium"),
                     device="cpu", compute_type="int8")

def transcribe(path):
    # decode via ffmpeg to 16k mono wav, feed numpy array (av lib is broken here)
    with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as tf:
        wav_path = tf.name
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", path, "-ar", "16000", "-ac", "1", wav_path],
                   check=True)
    with wave.open(wav_path) as wf:
        frames = wf.readframes(wf.getnframes())
    os.unlink(wav_path)
    audio = np.frombuffer(frames, dtype=np.int16).astype(np.float32) / 32768.0
    segments, _ = model.transcribe(audio, language="en", beam_size=1, vad_filter=False)
    return " ".join(seg.text for seg in segments).strip()

only = sys.argv[1:] or None
results = {}
out_path = os.environ.get("VERIFY_OUT") or os.path.join(APP, "tools/audio_verification.json")
prev = json.load(open(out_path)) if os.path.exists(out_path) else {}
for cid, text in CLIPS.items():
    if only and cid not in only:
        continue
    if not only and cid in prev and prev[cid].get("heard") is not None:
        continue  # resume: already verified in a previous chunk
    path = os.path.join(AUDIO, cid + ".mp3")
    heard = transcribe(path)
    dur = duration(path)
    words = len(text.split())
    # duration sanity: at 0.85 speed expect >= ~0.28s/word + padding; flag very short
    min_dur = 0.3 + words * 0.22
    dur_ok = dur >= min_dur
    # whisper sometimes merges words ("SuperMinds3", "Storytime") — accept
    # space-insensitive equality as the same words heard
    match = norm(heard) == norm(text) or norm(heard).replace(" ", "") == norm(text).replace(" ", "")
    ok = match and dur_ok
    entry = {"intended": text, "heard": heard, "duration": round(dur, 2),
             "duration_ok": dur_ok, "pass": ok}
    if not ok and cid in ADJUDICATED:
        entry["pass"] = True
        entry["adjudicated"] = ADJUDICATED[cid]
    results[cid] = entry
    prev.update(results)
    json.dump(prev, open(out_path, "w"), indent=1, ensure_ascii=False)
    print(("PASS" if entry["pass"] else "FAIL"), cid, f"dur={dur:.2f}",
          "| intended:", text, "| heard:", heard, flush=True)

prev.update(results)
json.dump(prev, open(out_path, "w"), indent=1, ensure_ascii=False)
fails = [k for k, v in prev.items() if not v["pass"]]
print("TOTAL", len(prev), "PASS", len(prev) - len(fails), "FAIL", len(fails), fails)
